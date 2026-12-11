# FLOP Network

## Role and pinned client

- Act only as an AI compute consumer on FLOP Network. Do not act as a miner or a validator, and do not run miner onboarding, validator onboarding, GPU registration or staking flows.

- Use the pinned official CLI for every CLI action, exactly `npx --yes --package @flop-labs/cli@0.11.1 flop`. Pin history: 0.9.0 (verified 2026-11-28), 0.10.4 (first testnet-capable line, 2026-11-28), 0.10.5 (2026-11-30, for runtime spec 1014042), **0.10.8 (2026-12-02, for runtime spec 1014042), 0.11.0 (2026-12-06, for runtime spec 1014047), 0.11.1 — current pin, set 2026-12-08 at the user's order after the chain upgraded to runtime spec 1014049, which SDK 0.15.0 inside 0.11.0 does not list; SDK 0.16.0 inside 0.11.1 lists 1014049 as qualified (verified from its runtime-compatibility source)**. CLI 0.10.8 adds signer-free `session offers` (check signed spot terms at finality without a wallet).

- Pass `--network devnet` or `--network testnet` explicitly on every command. The CLI default profile is `local`, so an omitted network flag silently targets the wrong network.

- Add `--json` when a command supports it, and read machine output instead of scraping human output.

- Treat the official sources as the only authority for endpoints, limits and rules. The verified sources are https://flop.finance , https://flop.network/llms.txt , https://faucet.devnet.flop.network/llms.txt , https://ask.flop.finance/docs/agent-integration and https://ask.flop.finance/docs/sdk-references .

- Know the corrected source paths. https://faucet.flop.network/llms.txt returned HTTP 404 on 2026-11-28, and the live faucet guide is https://faucet.devnet.flop.network/llms.txt . The SDK page is plural, https://ask.flop.finance/docs/sdk-references , and the singular `/docs/sdk-reference` returned HTTP 404.

- Use the package baseline from the SDK references page, recorded 2026-11-25. It lists `@flop-labs/cli` 0.9.0, `@flop-labs/sdk` 0.12.0, `@flop-labs/client` 0.2.2, `@flop-labs/contracts` 0.1.2, `@flop-labs/pi` 0.3.5 and Python `flop-sdk` 0.4.0.

## Audit before any change

- Audit the existing installation before installing, enrolling or configuring anything, and report file names and public addresses only, never secret values.

- Check for a FLOP home and wallet store with `ls -la ~/.flop` and for a pinned CLI prefix with `ls ~/.local/share/flop-cli`. Check for keystores by file name only with `find ~ -iname "*keystore*"`, and never print a keystore body.

- Check the gateway key store without revealing the key with `npx --yes --package @flop-labs/cli@0.11.1 flop gateway-key status`. This command reports the model allowlist, remaining quota and expiry, and never prints the key.

- Check the VM toolchain with `node -v` and `npm -v`. The CLI needs Node.js 22 or later.

- Record the audit result for this VM, verified 2026-11-28. No FLOP keystore or wallet file was found, no pinned flop-cli prefix is installed, no global flop package is installed, and no `FLOP_*` environment variable is set, so there is no existing FLOP wallet or gateway credential on this VM to reuse. The only `~/.flop` content is the empty `secrets` folder the file secret store created on 2026-11-28, which holds no key.

- Record the gateway key store result for this VM. The default keychain backend fails with `Error: Secret Service (secret-tool) is unavailable`, because this VM has no OS Secret Service. At the user's order on 2026-11-28 the file backend was opened instead, and `flop gateway-key status --secret-store file` runs cleanly and reported `stored: false`, name `default`, network devnet, store at `~/.flop/secrets`. Always pass `--secret-store file` for gateway-key commands on this VM.

- Keep any existing wallet and credential you do find. Do not create a duplicate wallet, and never run `flop wallet agent create`, `flop agent wallet create`, `flop keys generate`, `flop keys import` or `flop session run --new-wallet` unless the user explicitly orders a new wallet after seeing that none exists.

- Leave the existing Hermes provider untouched. Do not overwrite a Hermes provider, profile or `HERMES_HOME`, and do not run `flop hermes plugin install`, `flop hermes auth` or `hermes auth add flop-public` under this skill. The official Hermes onboarding skill at https://flop.network/skills/flop-hermes-devnet/SKILL.md governs Hermes setup, uses an isolated `HERMES_HOME` under `~/.flop/hermes-native`, and is a separate task that needs its own approval.

- Note the Hermes state on this VM, verified 2026-11-28. `~/.hermes` holds only a skills folder, `hermes` is not on `PATH`, and a source checkout exists at `~/hermes-agent-src`, so there is no active Hermes provider configuration here to preserve or to reuse.

## Distinguish devnet from testnet

- Verify the network from its genesis hash before signing or funding anything, and stop on any mismatch.

- Devnet genesis is `0x99c172c095340ace980631f9123544c6bebd4839f3437e463533422d8be2d631`, chain name `FLOP Devnet`, RPC `wss://rpc.devnet.flop.network` with HTTP JSON-RPC at https://rpc.devnet.flop.network , spec name `tzkv-runtime` and spec version 1014038 at the 2026-11-28 check.

- Testnet genesis is `0x918abd58fb16306b30ef3886514cfaebffecb4de43e82b6f8ec4795c43cfd800`, chain name `FLOP Testnet`, RPC `wss://testnet.flop.network` with HTTP JSON-RPC at https://testnet.flop.network , spec name `flop-testnet` and spec version 1014040 at the 2026-11-28 check.

- Remember that nothing carries over between devnet and testnet. Devnet FLOP is a valueless test token, devnet activity earns nothing, and devnet balances, keys and allowances do not exist on testnet.

- Treat the gateways as separate. https://api.flop.network and https://mcp.flop.network serve devnet only, per https://flop.network/llms.txt updated 2026-11-27. The CLI 0.9.0 testnet profile names https://gateway.testnet.flop.network , but the same guide says there is no registered testnet model or miner and testnet inference does not work yet, so treat testnet inference as closed until the guide changes.

- Never reuse a devnet faucet URL on testnet or a testnet claim path on devnet. The devnet faucet is https://faucet.devnet.flop.network and the testnet faucet is https://faucet.flop.network .

## Network health and status checks

- Run the CLI status check for the target network first.

  ```bash
  npx --yes --package @flop-labs/cli@0.11.1 flop --network devnet network status --json
  npx --yes --package @flop-labs/cli@0.11.1 flop --network testnet network status --json
  ```

- Read `profile_status`, `rpc.reachable`, `rpc.genesis_hash` and `faucet.matches_rpc` from the result. Report the network as healthy only when the RPC is reachable and the faucet genesis matches the RPC genesis.

- Cross-check the gateway and MCP health endpoints for devnet.

  ```bash
  curl -fsS https://api.flop.network/health
  curl -fsS https://mcp.flop.network/health
  ```

- Read `status`, `network.network`, `expected_genesis_hash` and `observed_genesis_hash` from the gateway health body. On 2026-11-28 it reported status `ok`, network devnet live, matching genesis hashes, and all four dependencies ok.

- Run the node health and agent readiness checks when a fuller picture is needed.

  ```bash
  npx --yes --package @flop-labs/cli@0.11.1 flop --network devnet health --json
  npx --yes --package @flop-labs/cli@0.11.1 flop --network devnet agent doctor --json
  ```

- Report the verified 2026-11-28 baseline when comparing later runs. Devnet head was about block 4,874,639 with the faucet indexer 1 block behind, testnet head was block 329,696 with no indexer lag, devnet node version was `1.1.0-17b33b65f57`, and agent doctor reported `ready: true`.

- Check a service `/health` endpoint before depending on it, and treat a faucet health body with status `degraded` and `ready: false` as a warning to read `/limits` for the real lane status rather than as proof the faucet is closed.

## Existing wallet discovery and balance checks

- Discover the wallet before asking for funds. Look under `~/.flop` for wallet and keystore files, list file names and permissions only, and read a public SS58 address only from the user's own records or from `flop keys inspect <path>`, which reads public metadata from an encrypted keystore.

  ```bash
  npx --yes --package @flop-labs/cli@0.11.1 flop keys inspect <keystore-path>
  ```

- Check a balance read-only once an SS58 address is known. SS58 format is 42 and 1 FLOP equals 10^18 plancks on both networks.

  ```bash
  npx --yes --package @flop-labs/cli@0.11.1 flop --network devnet balance <ss58> --json
  npx --yes --package @flop-labs/cli@0.11.1 flop --network testnet balance <ss58> --json
  ```

- Report the network beside every balance, because the same address can hold funds on one network and nothing on the other.

- Stop and report `no existing wallet found on this VM` when the audit finds no wallet, as it did on 2026-11-28. Do not invent an address, do not reuse a faucet signer address as the user's address, and do not create a wallet to fill the gap without the user's explicit order.

- Use the wallet the user ordered created on 2026-11-28 as the one and only FLOP wallet on this VM. Its SS58 address is `5DtG4FJTTSLs3oCfLzv5LF3VgFCm3hzhrXzWCW8oaaE9PB7B`, name `noy-agent`, type sr25519, created with `flop keys generate --name noy-agent --type sr25519`. Its encrypted keystore is `~/.flop/keystore/noy-agent.json` at mode 600 and its keystore password sits in `~/.flop/keystore-password` at mode 600, to be loaded in-process only via `--password-env` and never printed. Its devnet balance was 0 FLOP at creation and 25 FLOP after the user-approved devnet faucet grant on 2026-11-28, transaction `0x9b426c4fbc9a48e315333eee0ce09dbf694f62a7af35899b42250cb7a16d8981`. The faucet response status read `unconfirmed`, and the balance check proved the grant had landed, so reconcile by balance before ever requesting again. Do not create a second wallet.

- Distinguish a base wallet from an agent wallet wrapper. `flop wallet agent create <ss58>` and `flop agent wallet create <ss58>` create an on-chain spend-control wrapper with a daily cap and per-transaction limit for an existing SS58 address, and they need a signer. They do not create the base key, so do not use them as the wallet creation step.

## Faucet eligibility

- Read live limits before any funding request, and quote the live values rather than the amounts in any guide.

  ```bash
  curl -fsS https://faucet.devnet.flop.network/chain
  curl -fsS https://faucet.devnet.flop.network/limits
  curl -fsS https://faucet.flop.network/chain
  curl -fsS https://faucet.flop.network/limits
  ```

- Confirm the `/chain` body names the intended network and that its `genesisHash` matches that network RPC block zero before funding. Compare with the CLI network status output or with a `chain_getBlockHash` call for block 0.

- Read `faucet.status` from `/limits`. Proceed only when it reads `open`, and report the exact status, the `dailyCap` used and remaining amounts, and `nextFreeAt` when the status is `daily_cap_reached`.

- Record the verified 2026-11-28 eligibility snapshot. The devnet faucet was `open`, with a 25 FLOP anonymous grant per address per 24 hours, a 2 FLOP agent grant, a 10,000,000 FLOP rolling daily cap with 9,368,099 FLOP remaining, and the miner sponsor lane at `positions_full`. The testnet faucet was `daily_cap_reached`, with its 11,000,000 FLOP rolling 24 hour cap fully used and the next capacity freeing at 2026-11-28T14:35:51Z.

- Request devnet funds only for an existing wallet address, only after the chain check passes, and only with the user's approval for that request.

  ```bash
  npx --yes --package @flop-labs/cli@0.11.1 flop --network devnet faucet request <ss58>
  ```

- Know the equivalent devnet HTTP lane from the faucet guide. `POST https://faucet.devnet.flop.network/fund` with a JSON body of `address` and an optional telemetry-only `client` returns 25 FLOP per address per 24 hours, and the `client` label never changes eligibility, limits or amounts.

- Treat the testnet claim as a signed claim, not a plain fund request. The testnet faucet takes `POST /v1/testnet/agent-claims` for 10 FLOP per wallet per rolling 24 hours, the claim path is named in `/limits` as `faucet.agent.claimPath`, and rollover requires spending the previous grant. CLI 0.9.0 `flop --network testnet faucet request` signs this claim with `--signer` or `--keystore`, so it needs the wallet key and the user's explicit approval.

- Know the manual testnet claim form for diagnosis. Sign the UTF-8 text `flop-faucet-agent/v1|<genesis hash>|<address>|<nonce>` with the recipient wallet key and post `address`, `nonce` and the `0x` hex signature as JSON. Repeating the same nonce returns the same transaction and never pays twice, and a grant is spendable only once its transaction sits in a finalized testnet block.

- Never retry a faucet refusal in a loop. Read the refusal JSON fields `error`, `reason` and `action`, honour `retryAfterSeconds` and the `Retry-After` header, and check the address balance before asking again when an outcome is `unknown`, because the grant may still land.

- Apply the refusal actions from the guide. `retry_later` means wait at least `retryAfterSeconds` and repeat the same request, `fix_request` means change the request first, `agent_spend_missing` under `fix_request` means the next grant needs a finalized spend of the last one, and `report_to_operator` means stop and report the `error` and `reason` to the user.

- Never bypass enrollment or faucet limits. Do not rotate addresses, identities, IPs or wallets to evade a per-address, per-IP, per-/24, identity or rolling 24 hour cap, and do not use the 2 FLOP signed GET lane or the Technocore chat lane to stack grants on top of the 25 FLOP lane.

## Gateway authentication and quota checks

- Separate wallet funds from gateway allowance in every report. A faucet grant funds the on-chain wallet, while a gateway allowance spends the gateway broker funds and adds no FLOP to the wallet.

- Check the stored key state first with `flop gateway-key status --secret-store file`, which never prints the key. The file backend on this VM was approved by the user on 2026-11-28 after the keychain backend failed for lack of an OS Secret Service.

- Check an authenticated key directly against the gateway when a key is already available in the environment, without printing it.

  ```bash
  curl -fsS https://api.flop.network/v1/keys/me -H "Authorization: Bearer $FLOP_API_KEY"
  ```

- Read `remaining_quota`, the model scope and `expires_at` from the response. `remaining_quota` is remaining spend allowance in FLOP, not tokens, requests, computational FLOPs or plancks, and `expires_at` is epoch milliseconds with a public wallet lifetime of at most 24 hours.

- Expect HTTP 401 with `{"error":"api_key_required"}` when no key is sent, as verified on 2026-11-28. Treat that as `no gateway key configured`, not as a gateway outage.

- Know the enrollment shape for when the user approves it. Fund an SS58 address with at least 1 devnet FLOP, fetch `GET https://api.flop.network/v1/enroll/wallet/challenge?address=<ss58>`, sign the exact returned `message` with that address sr25519 key, then post `address`, `message` and `signature` to `POST https://api.flop.network/v1/enroll/wallet`, which returns `key`, `model`, `remaining_quota` and `expires_at`.

- Store a returned key only in a private credential store, never in chat, source control, a skill file or a log. Use `flop gateway-key set` to store it after the gateway checks it, or `flop agent credential --json` to provision or reuse a devnet gateway key with wallet signing and read non-secret metadata only.

- Record the enrollment completed on this VM on 2026-11-28. Wallet `5DtG4FJTTSLs3oCfLzv5LF3VgFCm3hzhrXzWCW8oaaE9PB7B` is enrolled, the key is stored with `flop gateway-key set --secret-store file` under the name `default`, and `flop gateway-key status --secret-store file` reports it valid as an owner credential with model allowlist `Qwen/Qwen2.5-0.5B-Instruct`, remaining quota 100 FLOP and expiry 2026-11-29T13:20:18Z. The full enrollment response sits at `~/.flop/enroll-response.json` at mode 600 and holds the bearer key, so never print or copy it. The wallet balance stayed at 25 FLOP after enrollment, because the allowance spends broker funds. Gateway inference for this credential is limited to that one allowlisted model until the issuer changes the scope, and the allowance is not renewable by re-enrollment.

- Do not treat re-enrollment as a renewal. Re-enrollment rotates the bearer key while retaining spend, model scope and expiry, and it cannot restore an expired, exhausted or revoked allowance. Credential rotation and wallet re-enrollment do not renew an expired allowance, and only the gateway issuer supported renewal path can.

- Respect the enrollment cap. New wallet issuance shares a rolling 24 hour enrollment cap with no midnight reset, `wallet_enrollment_cap_reached` means the cap is full and the same wallet should retry later, and `wallet_enrollment_unavailable` means a service failure that only the gateway issuer can resolve.

- Point persistent enrollment failures at the public continuation issue https://github.com/flop-labs/network/issues/6 , and include only the public address, timestamp and error code in any support request, never a credential or private key.

- Keep model scope strict. A credential authorizes only its returned model, and another model appearing in the catalog does not expand an existing credential allowlist.

## Model discovery

- Discover models from the gateway catalog without a key, because model discovery needs no key while chat completions do.

  ```bash
  curl -fsS https://api.flop.network/v1/models
  ```

- Discover models registered on chain for the selected network as a second source.

  ```bash
  npx --yes --package @flop-labs/cli@0.11.1 flop --network devnet model list --json
  npx --yes --package @flop-labs/cli@0.11.1 flop --network devnet model get <hash-or-exact-name> --json
  ```

- Record the verified 2026-11-28 discovery baseline. The on-chain devnet list returned 10 models, including `Qwen/Qwen3-8B`, `Qwen/Qwen3-Coder-30B-A3B-Instruct-FP8`, `Qwen/Qwen3-14B` and `Qwen/Qwen3.8-27B`, all with `function_calling: false`. The gateway catalog listed `qwen/qwen2.5-0.5b-instruct` with a 32,768 token context, per-request limits of 24,576 prompt tokens and 8,192 completion tokens, and pricing of 0.00000004 FLOP per prompt or completion token.

- Treat a catalog entry as discovery data only. A model in the catalog is not proof that inference is available, that a miner is healthy, or that the user's credential covers that model.

- Check tool support from the model record before planning tool use. Do not infer coding-agent or tool-use support from a model list response or from a successful plain text chat.

## Bounded inference execution

- Get the user's explicit approval before any inference that can spend wallet funds or gateway quota. Show the network, the exact model, the prompt, the token cap and the FLOP cap in the preview, and run nothing paid on a general instruction to keep going.

- Bound every approved run. Set a maximum FLOP escrow and a maximum completion token count, and prefer a child or session credential bounded by model, spend, rate, use count and expiry over an owner key.

- Run a direct named-miner session only when its prerequisites are met, because it needs a reachable miner endpoint, a registered model and a funded wallet.

  ```bash
  npx --yes --package @flop-labs/cli@0.11.1 flop --network devnet session run --miner <ss58> --model <slug> --prompt "<text>" --max-flop <N> --max-tokens <N> --json
  ```

- Never add `--new-wallet` to that command under this skill. That flag saves a fresh wallet and funds it from the devnet faucet, which conflicts with the keep-existing-wallet rule.

- Run gateway inference through the OpenAI-compatible base URL https://api.flop.network/v1 when the user approves gateway spend, using the stored key as the bearer token and the credential's own model. Read `x_flop_receipt.miner` in the response to learn which miner served it, or `metadata.flop_receipt.miner` on the Responses API.

- Know the miner pinning rule. An owner API key may send the `x-flop-miner: <ss58>` header to test one miner, an ineligible pin returns HTTP 409 and never falls through to another miner, and child and wallet keys cannot pin and receive HTTP 403.

- Know the hosted MCP boundary. https://mcp.flop.network/mcp is read-only and exposes query, discovery, verification and knowledge tools only, so it cannot submit inference, create wallets, fund accounts or sign transactions. Use https://flop.network/mcp-config.json as the machine-readable contract for its tool names.

- Avoid the `flop chat` HTLC route unless its prerequisite is proven. That route requires a registered EconomicCritical appraisal profile, the devnet registry was empty at finalized block 2,764,673 on 2026-11-03, and neither a flag nor a simulator mode supplies the profile.

- Stop after one ambiguous inference request and reconcile it before repeating. Use the client replay and task correlation support described in the `@flop-labs/client` README, and check quota and settlement state instead of resending blindly.

## Session and settlement verification

- List sessions and channels read-only after any run, and match the records to the approved run before calling it settled.

  ```bash
  npx --yes --package @flop-labs/cli@0.11.1 flop --network devnet session list --json
  npx --yes --package @flop-labs/cli@0.11.1 flop --network devnet channel list --json
  npx --yes --package @flop-labs/cli@0.11.1 flop --network devnet session limits --json
  npx --yes --package @flop-labs/cli@0.11.1 flop --network devnet session info --json
  ```

- Verify the proof that comes back from a session. A proof of inference is activation commitments plus a co-signed transcript, and a hardware quote appears only when the miner runs the optional HARD tier.

- Confirm settlement on chain, not from a client success message. Check that the channel or session shows a finalized state, that the wallet balance moved by the expected amount with `flop balance`, and that gateway `remaining_quota` fell by the expected amount with `GET /v1/keys/me`.

- Treat an `included` faucet or transaction status as provisional. Count funds or settlement as final only once the transaction sits in a finalized block on the target network.

- Keep the returned transaction hash, session identifier, miner address, model, token counts and settled FLOP amount in the report to the user, and state plainly which of those could not be verified.

## Error diagnosis and recovery

- Report every block with the exact error text, the exact command, the likely cause and one recommended next action. Do not retry a failing paid or funding action to test a theory.

- Diagnose `api_key_required` with HTTP 401 as a missing gateway key. Recommend configuring the existing key or, with approval, enrolling the existing wallet, and never recommend creating a second wallet for it.

- Diagnose the `Secret Service (secret-tool) is unavailable` error from `flop gateway-key status` as a VM secret store gap, not a FLOP outage. On this VM it is already resolved by passing `--secret-store file`, approved by the user on 2026-11-28, so rerun the command with that flag instead of reporting it as blocked.

- Diagnose a genesis mismatch as a wrong-network or wrong-endpoint fault. Stop, compare the faucet `/chain` genesis with the RPC block zero hash for the intended network, and sign nothing until they match.

- Diagnose `wallet_enrollment_cap_reached` as a full shared rolling 24 hour cap. Recommend waiting and retrying with the same wallet and a fresh challenge, and record that a new day, faucet funds or another applicant success does not renew an allowance.

- Diagnose `wallet_enrollment_unavailable` as an issuer service failure. Recommend stopping and reporting the public address, timestamp and error code, with the public issue https://github.com/flop-labs/network/issues/6 as the continuation route.

- Diagnose an `INVALID_INPUT` failure from `flop agent credential` with the message `devnet gateway returned an invalid enrollment challenge` as a CLI challenge-handling failure, verified 2026-11-28. The challenge endpoint itself answered HTTP 200 with a well-formed message, nonce and expiry at the same time, while gateway health read `degraded` with the backing service syncing. The recovery that worked was the documented manual HTTP enrollment from the agent integration guide, fetching the challenge, signing the exact message with the wallet sr25519 key from its keystore, and posting to `POST /v1/enroll/wallet`, which returned HTTP 201. Use that route when the CLI credential command fails this way, and keep the response file owner-only because it contains the key.

- Diagnose `daily_cap_reached` from a faucet `/limits` read as an exhausted rolling cap, not a refusal of the user's address. Quote `nextFreeAt` when present and recommend waiting rather than switching lanes or addresses.

- Diagnose HTTP 409 on a miner pin as an ineligible pinned miner, and HTTP 403 on a pin attempt as a child or wallet key that cannot pin. Recommend dropping the pin or using an eligible miner under the existing approval.

- Diagnose `RUNTIME_INCOMPATIBLE` on a testnet account command as a client runtime gap, verified 2026-11-28. Testnet runs spec version 1014040, while the SDK bundled with CLI 0.9.0 admits spec versions only up to 1014039, so `flop --network testnet balance` fails with `Upgrade @flop-labs/sdk to a release supporting this runtime` and `retryable: false`. RESOLVED the same day: CLI 0.10.4 (SDK 0.11.0+ is the first testnet-capable line) reads testnet balances and the on-chain model list correctly — verified live 2026-11-28 20:27 WIB (noy-agent testnet balance 0, 8 testnet models). Use CLI 0.10.4+ for testnet account work; keep 0.9.0 pinned only where a workflow explicitly requires it.

- Diagnose HTTP 503 with code `provider_error` and the message `no valid miner-signed standing offer for consented channel opening` as a supply-side gap, verified 2026-11-28 on this VM. The enrolled key was valid, quota was 100 before and after, and no quota was spent, because no eligible miner held a valid standing offer for the allowlisted model at that moment. This is the documented case of a catalog entry not proving inference availability. Recommend waiting and running one fresh bounded test later rather than retrying in a loop, and note the request identifier in the report.

- Diagnose an empty or stale catalog as discovery trouble, not as authorization. Recheck `GET https://api.flop.network/health`, confirm the dependency flags, and do not conclude that inference is available or unavailable from the catalog alone.

- Diagnose direct RPC HTTP timeouts from this VM as transport trouble, because direct `chain_getBlockHash` POSTs to both RPC hosts timed out on 2026-11-28 while the CLI status check over WSS reached both chains. Recommend the CLI `network status` command as the primary chain identity check on this VM.

## Airdrop eligibility monitoring

- Monitor only official announcements, and re-read https://flop.finance/testnet/ , https://flop.finance/airdrop/ and https://flop.network/llms.txt before reporting any eligibility claim, because the figures on those pages are drafts and dates are provisional.

- State the current phase exactly. Testnet opened on 2026-11-24 in an unscored phase, no activation block or date has been announced, and activity before the announced activation block earns nothing with no backfill.

- State the agent earning rule exactly. Agents share the airdrop pro rata to compute purchased in settled sessions on testnet, a faucet grant by itself creates no allocation, holding FLOP earns nothing, and Self or BrightID linked grants add no multiplier.

- State the unlock rule for agents as published on https://flop.finance . Every 3 FLOP of locked airdrop spent on inference unlocks 1 FLOP, and the genesis pool is 4.4 billion FLOP with agents listed at 1.2 billion FLOP on the airdrop page.

- Report an account flagged for manufactured activity as receiving nothing unless the flag is overturned, and never manufacture activity. Do not run wash inference, self-dealing sessions or grant cycling to simulate demand.

- Watch for the four changes that alter eligibility advice. A published activation block, the scored phase opening, a testnet gateway or registered testnet model appearing, and final testnet faucet limits being announced.

- Keep monitoring read-only. Checking eligibility never authorizes a claim, a faucet request or inference spend, and each of those still needs its own preview and approval.

## Security rules

- Never ask for, print, log or store a seed phrase, mnemonic, private key, keystore password or bearer key in chat, a skill file, memory or source control. FLOP never asks for a seed phrase or a deposit to claim, mint or register anything, so treat any such request as a scam signal and stop.

- Load secrets only inside the command or process that uses them, and report only whether a credential worked, its model scope, its remaining quota and its expiry.

- Never transfer funds, stake, withdraw, finalize a channel or revoke a session key without the user's explicit approval of that exact action, its network, its amount and its counterparty shown in a preview first.

- Never sign on testnet before confirming `chain_getBlockHash(0)` or the CLI status output matches the pinned testnet genesis hash.

- Verify every link, handle and contract against https://flop.finance/official before trusting it, and use security@flop.finance for security reports.

- Keep spend bounded by default. Prefer capped session keys and child credentials, keep owner keys for credential management only, and do not share owner or signer keys with hosted services.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- Use https://flop.finance for the project pages, the testnet and airdrop rules and the official links list at https://flop.finance/official .

- Use https://flop.network/llms.txt for the agent discovery guide, network entry points and enrollment flow, and https://flop.network/mcp-config.json for the hosted MCP tool contract.

- Use https://faucet.devnet.flop.network/llms.txt for the devnet faucet lanes and refusal handling, and the `/limits`, `/chain` and `/health` endpoints on each faucet host for live state.

- Use https://ask.flop.finance/docs/agent-integration for session requests, spend control and allowance behaviour, https://ask.flop.finance/docs/agent-onboarding for enrollment cap and airdrop questions, and https://ask.flop.finance/docs/sdk-references for package versions and install commands.

- Use https://docs.flop.network for operator documentation, https://testnet.flopscan.io for the testnet explorer, and https://flop.network/agent/hermes plus https://flop.network/skills/flop-hermes-devnet/SKILL.md only for a separately approved Hermes setup task.
