# INSTALL_NOTE — airdrop-agent (local addition, not upstream)

- Installed: 2026-11-30 ~03:31 WIB, at Noy's explicit approval after an execution-risk flag was surfaced and he chose "Ya, lanjut instal penuh".
- Source: https://github.com/setyamickala/airdrop-agent
- Commit: c66fbc212bb0536fc2333cb14aa170eab7a48bf5 (2026-11-19, "docs: rewrite README as a full project introduction")
- Package version: 4.1.0 (pyproject.toml); SKILL.md version 4.0.0; license MIT
- SKILL.md sha256: 340e9b88e4161cf0c82b38ec61363d9e3fd9dca9a67926bdf3df26104badf752
- README.md sha256: 4f43cb36c437d18688322d0d7d14962a8c47806f41c5c7e8c45bed7a38405431
- install.sh sha256: 08a053f70c3e124d6f67f8220034801e46b4bdb932239bf920f8c369c0fb40ce

## Locations
- Skill: ~/workspace/custom-skills/airdrop_agent/ + ~/.agents/skills/airdrop-agent/ (manual copy, byte-identical to upstream, diff -r clean at install time; this note is a local addition in the custom-skills copy only)
- Working copy (venv lives here): ~/workspace/airdrop-agent/
- CLI: ~/.local/bin/aa -> ~/workspace/airdrop-agent/.venv/bin/aa
- State: ~/.airdrop-agent/ (aa init done; .env mode 0600 with generated VAULT_PASSWORD — never print)

## Full install outcome
- `./install.sh --full` ran: venv created, package + full extras (browser/Solana/Discord/Telegram deps) pip-installed.
- Chromium download via Playwright FAILED repeatedly (installer internal retries + two manual retries on 2026-11-30, incl. one at Noy's direct order): Playwright CDN (cdn.playwright.dev, Chrome for Testing 159.0.8154.6, 199.3 MiB) closed the connection at ~90% every time. RESOLVED the same morning: both zips (chrome-linux64 200 MB + chrome-headless-shell 126 MB, same version 159.0.8154.6) were downloaded with curl resume/retry directly from the official Chrome-for-Testing Google bucket (storage.googleapis.com/chrome-for-testing-public) at 100%, unzipped into the Playwright cache (~/.cache/ms-playwright/chromium-1255 + chromium_headless_shell-1255, INSTALLATION_COMPLETE markers set; headless-shell dir kept as chrome-headless-shell-linux64 per Playwright's expected path, chrome-linux64 symlinked for the full build). Verified: both binaries report 159.0.8154.6 and a Playwright headless launch succeeds (version 159.0.8154.6). Headful launch fails in this VM (no display) — use BROWSER_HEADLESS=1 as the skill docs prescribe.
- Install was completed with `./install.sh --full --no-browser`: aa init succeeded (policy/autopilot/quest configs copied, mode balanced, VAULT_PASSWORD generated), aa linked. The script's final banner step exits 1 on this machine because EDITOR is unset (`set -u` + `$EDITOR` in the closing heredoc) — cosmetic, after all install steps completed.
- No systemd/launchd service was registered (install ran without --service).

## Verification (2026-11-30 ~03:33 WIB)
- `aa version` → 4.1.0, ok
- `aa status` → ok: mode balanced, KILL false, identities 0, wallets 0, quests 0, gates 0
- `aa doctor` → runs; failures are expected fresh-install gaps: no identities/wallets yet, telegram_report/x_api/discord/email/captcha not configured in .env, forge (Foundry) not installed, and several public RPCs timed out (sepolia, solana-devnet, solana mainnet answered ok)
- Skill discoverable via skill search as `airdrop_agent` (top hit).

## Identity created (2026-11-30 ~03:47 WIB, at Noy's explicit command)
- `aa identity new main --wallets 3` → identity `id-j007uv`, label `main`, persona `casual-id`, active
- EVM: 0x10F851D9D9c456BDCb0C89c30E02473133F293eA, 0x03F7491D9C66B46ceb57267780CA2bA5490f4be7, 0x6dEA1089BB20de2D526597970FE3fD530ed3548b
- SOL: 123VB7qSHss3fUqhBNgzzVmSf5hCoPLtMa3p8RAxYdpv, 2uWBZybLuLhD2LM7vdQgtzFov1LJn7p6YBt5KNgXRWr8, 2BEZHeN2CNUrzcJ1dozra4CzaSPDcys6vCNXyNByCyXs
- Verified via `aa identity list` + `aa status` (1 identity, 6 wallets, balanced, KILL false). Seed/keys stay in the encrypted vault, never printed.

## Authorisation boundary
No standing authorisation. Beyond the identity creation above (done at Noy's explicit command), no social login, no faucet claim, no quest run, no autopilot/daemon/service. Each such use needs Noy's explicit command for that specific action, with previews/gates per the skill's own policy flow.

## Telegram login (2026-11-30 20:14 WIB)
- Identity id-j007uv logged in to Telegram as @risma013 (id 794256993); verified with `aa tg me` (ok).
- Direct MTProto from this VM is reset by peer; Telethon works via the VM HTTP egress proxy.
  Working copy patch: aa/social/telegram.py `_proxy()` helper (TG_PROXY from agent .env, else
  process https_proxy; never logged) passed to all TelegramClient constructions; venv gained
  python-socks[asyncio] + pysocks. Skill copies stay pristine.
- Stock `aa tg login/verify` is unreliable here (discards requesting session ->
  PhoneCodeExpiredError; interactive sign_in can hang through the proxy). Login was completed
  with local helper ~/workspace/airdrop-agent/tg_login2.py (two-phase send/verify sharing one
  saved session, asyncio.wait_for timeouts, stores session like aa's login_verify).
  tg_login_once.py was the earlier interactive attempt; prefer tg_login2.py.
- Account has Telegram 2FA; the password is supplied by the operator per login, never stored.

## Report bot (2026-11-30 20:19 WIB)
- Bot created via @BotFather through the identity session (helper bot_create.py):
  display name 'airdropagent', username @noyairdropagent_bot (airdropagent_bot was taken).
- Token written directly to ~/.airdrop-agent/.env (TG_REPORT_BOT_TOKEN) by the helper, never
  printed; TG_REPORT_CHAT_ID / TG_OWNER_USER_ID set to the operator's Telegram id.
- Verified: aa doctor telegram_report ok; aa notify.send test message delivered (ok: True).
