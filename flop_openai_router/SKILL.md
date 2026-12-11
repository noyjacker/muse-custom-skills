# FLOP OpenAI Router (joachimber/flop-openai-router)

A local OpenAI-compatible HTTP server that routes chat completions **directly to
FLOP Testnet miners** via `@flop-labs/sdk` (`connectFlopApi` + `runDirectSession`)
and settles every session on-chain — no hosted-gateway API key, no gateway
balance floor. Also ships a stdio MCP server. Installed at Noy's order
2026-12-01; studied line-by-line before install (commit `537eeee`, MIT,
v0.1.0).

## Where it lives

- Code: `~/workspace/flop-openai-router/` (git clone, `npm install` done,
  149 packages; deps: `@flop-labs/sdk ^0.14.0`, `@polkadot/api`,
  `@polkadot/keyring`, `@polkadot/util-crypto` — nothing else).
- Router entry: `bin/flop-openai-router.mjs`; core: `src/server.mjs`;
  MCP entry: `bin/flop-mcp-server.mjs`; miner directory: `miners.json`
  (44 configured miners, 6 models, snapshot 2026-11-30).
- Smoke test verified live 2026-12-01: `npm run smoke` → OK, connected to
  `wss://testnet.flop.network`, specVersion 1014042, 6 models listed.
  The smoke test is dry-run: it loads **no** keystores and cannot sign or spend.

## Why it matters for this workspace

- The hosted gateway enforces a ~3.5 FLOP balance floor; this router's direct
  sessions settle with **0.15–0.50 FLOP escrow**, so the faucet's **1 FLOP
  initial agent grant is actually usable** through it.
- Spending through settled sessions is what earns **Agent Vouchers** (scored
  phase since block 448,897) and unlocks the faucet **refill to 10 FLOP**
  (`rolloverRequiresSpend`).
- It survives runtime `setCode` upgrades (persistent WebSocket via
  `connectFlopApi`, genesis hash verified against the SDK network profile),
  unlike the CLI's static spec ceiling that broke at spec 1014042.
- Read-only extras via the public indexer `https://flopmesh.com`:
  `GET /api/vouchers?address=<ss58>` (voucher + free balances),
  `GET /live` (ready miners), `GET /api/session-offers`, `GET /api/miners`.

## Hard rules for this workspace (do not relax)

1. **One wallet only**: `--keystore ~/.flop/keystore/noy-agent.json`. NEVER use
   `--keystore-dir` round-robin — Noy has exactly one FLOP wallet; creating or
   loading others is forbidden.
2. **Password handling**: pass `--password-file ~/.flop/keystore-password`
   (read in-process, trimmed). Never print, log, echo, or copy the password;
   never put it in a command line that lands in logs or chat.
3. **Spend caps always pinned**: the code default is `--max-flop 9.5` (the
   `--help` text misleadingly says 0.25) and the MCP inference tool defaults
   to 9.9. Any real run MUST pin `--max-flop` ≤ **0.5** and keep total daily
   settled spend ≤ **2 FLOP**, inside the budget ledger of the ParafAI agent
   (`~/workspace/flop-testnet/`), with settlement verification and tx hashes
   recorded — the same discipline as the `flop_network` skill. A router
   session is paid inference: it needs the phase gate open (scored since
   block 448,897, recorded 2026-12-01) and, outside the armed
   auto-activation scope, Noy's approval of the exact preview.
4. **Localhost only**: default bind `127.0.0.1:8787` stays. Do not expose the
   port; if it ever must be reachable beyond localhost, set
   `FLOP_ROUTER_API_KEY` first and ask Noy.
5. **Not a daemon, not registered**: do not run it as a background service and
   do not register the MCP server into any client config without Noy's
   explicit order. Do not overwrite the existing Hermes provider.
6. The router never retries after a channel has opened on-chain (duplicate
   escrow protection) — respect that design; do not wrap it in retry loops
   that could double-spend escrow.

## Safe commands

Smoke test (no keys, no spend):

```bash
cd ~/workspace/flop-openai-router && npm run smoke
```

Read-only voucher check (no keys):

```bash
curl -sS "https://flopmesh.com/api/vouchers?address=5DtG4FJTTSLs3oCfLzv5LF3VgFCm3hzhrXzWCW8oaaE9PB7B"
```

Start the router for a bounded session (only when funded and within caps):

```bash
cd ~/workspace/flop-openai-router
node ./bin/flop-openai-router.mjs \
  --keystore ~/.flop/keystore/noy-agent.json \
  --password-file ~/.flop/keystore-password \
  --max-flop 0.5 --reserve-flop 0.15 --via auto \
  --receipts-log ~/workspace/flop-testnet/state/router-sessions.jsonl
# then: curl http://127.0.0.1:8787/v1/chat/completions (OpenAI-shaped body)
# every response carries x_flop {miner, endpoint, wallet, channel, settle_tx,
# cooperative, verified_turns}; receipts append to the log (mode 0600).
```

## MCP server (installed, NOT registered)

`bin/flop-mcp-server.mjs` exposes `flop_check_vouchers` and
`flop_list_live_miners` (read-only, safe) and
`flop_run_verifiable_inference` (**spends**; requires ≥ ~0.97 FLOP free and
its `max_flop` argument must be passed ≤ 0.5 — see rule 3). Env it reads:
`FLOP_KEYSTORE`, `FLOP_KEY_PASSWORD`, `FLOP_INDEXER_URL`, `FLOP_RPC`.
