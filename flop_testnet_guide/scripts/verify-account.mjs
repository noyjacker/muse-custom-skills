// Read-only: accepts public identifiers, never loads a wallet or signs.
import { connectFlopApi } from '@flop-labs/sdk';

const GENESIS = '0x918abd58fb16306b30ef3886514cfaebffecb4de43e82b6f8ec4795c43cfd800';
const RPC = 'wss://testnet.flop.network';
const VOUCHER = '0x9eeb574d95c5fec6786b691f65a4b78ca519c5241883113a15418f44f7f076ee';
const [agent, channel] = process.argv.slice(2);
if (!agent || !/^[1-9A-HJ-NP-Za-km-z]{45,50}$/.test(agent) ||
    (channel && !/^0x[0-9a-fA-F]{64}$/.test(channel)) ||
    process.argv.length > 4) {
  console.error('Usage: npm run verify -- PUBLIC_SS58 [PUBLIC_CHANNEL_ID]');
  process.exit(2);
}

function decimal(raw) {
  const n = BigInt(raw);
  const whole = n / 10n ** 18n;
  const frac = (n % (10n ** 18n)).toString().padStart(18, '0').replace(/0+$/, '');
  return whole.toString() + (frac ? '.' + frac : '');
}

let api;
const deadline = setTimeout(() => {
  console.error('Read-only verification deadline exceeded; no transaction submitted.');
  process.exit(2);
}, 60_000);
try {
  api = await connectFlopApi(RPC, undefined, {
    expectedGenesisHash: GENESIS, timeoutMs: 20_000
  });
  if (api.genesisHash.toHex() !== GENESIS) throw new Error('Genesis mismatch');
  if (api.registry.chainDecimals[0] !== 18) throw new Error('Unexpected chain decimals');
  const head = await api.rpc.chain.getFinalizedHead();
  const at = await api.at(head);
  const [header, account, voucher, state, health] = await Promise.all([
    api.rpc.chain.getHeader(head),
    at.query.system.account(agent),
    at.query.assets.account(VOUCHER, agent),
    channel ? at.query.computeChannel.channels(channel) : Promise.resolve(null),
    api.rpc.system.health()
  ]);
  const timestamp = BigInt((await at.query.timestamp.now()).toString());
  const age = BigInt(Date.now()) - timestamp;
  if (health.isSyncing.isTrue || health.peers.toNumber() === 0 ||
      age > 180000n || age < -30000n) {
    throw new Error('RPC finalized head is not fresh and healthy');
  }
  const free = account.data.free.toString();
  const amount = voucher.isSome ? voucher.unwrap().balance.toString() : '0';
  console.log(JSON.stringify({
    network: 'testnet', genesis: GENESIS,
    runtime: at.runtimeVersion.specVersion.toNumber(),
    finalizedBlock: header.number.toString(),
    finalizedHash: head.toHex(),
    finalizedTimestamp: new Date(Number(timestamp)).toISOString(),
    agent, freeRaw: free, freeFLOP: decimal(free),
    reservedRaw: account.data.reserved.toString(),
    agentVoucherRaw: amount, agentVoucher: decimal(amount),
    channel: state?.toJSON() ?? null,
    notice: 'Finalized snapshot only. Independently match historical settlement and issuance events before attributing a voucher delta.'
  }, null, 2));
} catch (error) {
  console.error('UNVERIFIED:', error instanceof Error ? error.message : 'Read failed');
  process.exitCode = 2;
} finally {
  clearTimeout(deadline);
  if (api) await api.disconnect();
}
