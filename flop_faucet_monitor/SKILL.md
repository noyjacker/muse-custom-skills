---
name: flop-faucet-monitor
description: None
---

## Tujuan

Memantau faucet Testnet secara read-only: status, chain identity, limits, dan cooldown, tanpa mengklaim dana. Faucet grant bukan saldo dan bukan reward.

Pemeriksaan ini tidak menandatangani, tidak bertransaksi, dan tidak mengklaim faucet apa pun.

Sumber upstream: ParafAI, https://github.com/Muhammadzack/ParafAI, branch docs/flop-agent-skills, commit 56772db217e130557a18074261629d305b72844e, skill flop-faucet-monitor, prioritas P0. Upstream adalah instruksi 18 baris yang tidak diuji terhadap layanan live; versi lokal ini adalah implementasi teruji dengan nilai terverifikasi di bawah.

## Kapan digunakan

- Untuk memeriksa apakah faucet Testnet bisa dijangkau dan berapa limits resminya.
- Sebelum meminta persetujuan klaim faucet.
- Saat status faucet berubah dari timeout menjadi open, atau sebaliknya.

## Kapan TIDAK digunakan

- Jangan gunakan skill ini untuk mengklaim faucet secara otomatis.
- Jangan gunakan skill ini untuk inference, enrollment, atau transfer.
- Jangan gunakan hasil faucet Devnet sebagai hasil faucet Testnet.
- Jangan menyatakan dompet layak klaim hanya karena faucet berstatus open.

## Nilai terverifikasi

- Faucet Testnet: https://faucet.flop.network, melayani FLOP Testnet saja.
- Chain identity: https://faucet.flop.network/chain, genesis harus cocok dengan Testnet 0x918abd58fb16306b30ef3886514cfaebffecb4de43e82b6f8ec4795c43cfd800.
- Limits: https://faucet.flop.network/limits, claimPath /v1/testnet/agent-claims, grant agent 10 FLOP per dompet per rolling 24 jam, per-IP 3/hari, cooldown 86400 detik.
- Status terakhir: /chain dan /limits pernah berhasil 2026-11-29 19:46 UTC, lalu timeout pada 2026-11-30 03:33-03:35 WIB dan pada run status berikutnya. Status: intermittent, bukan down.
- Faucet Devnet: https://faucet.devnet.flop.network, grant anonim 25 FLOP / 24 jam, hanya untuk perbandingan, bukan untuk agen ini.
- Dompet Testnet: 5GBn3wQdWRxdNSVecF1tHNiCzSzaqMN9o7rPFEU7CLAFpgrw, nama flop-testnet-main, saldo TERVERIFIKASI 0 FLOP pada 2026-12-01 via HTTP JSON-RPC (scripts/flop-testnet-balance-http.mjs): tidak ada entri akun di chain = belum pernah didanai. CLI 0.11.1 sendiri masih gagal cek saldo dari VM karena WSS RPC timeout, bukan karena spec.
- https://faucet.flop.network/llms.txt adalah HTTP 404; jangan jadikan sumber.
- Aturan grant yang benar (per 2026-12-01, ask.flop.finance/docs/official-links dan faucet /limits): klaim pertama yang berhasil hanya membayar 1 FLOP; klaim berikutnya membayar 10 FLOP setelah grant sebelumnya dipakai membayar miner untuk inference. grantFlop 1, refillFlop 10, rolling 24h cap 10.
- Nonce tertahan: 1796051559873, dari klaim 2026-11-30 22:12 WIB yang gagal HTTP 503 FAUCET_OUTCOME_UNKNOWN (signing_held, lalu faucet busy). Jangan buat klaim baru dengan nonce baru sebelum nonce ini direkonsiliasi atau dipastikan kedaluwarsa.
- Activation: faucet /limits per 2026-12-01 menyebut Block 448,897 first eligible block dan voucher campaign. TERVERIFIKASI di chain 2026-12-02 19:33 WIB: akun agent studi kasus Coinisan memegang 0,7 voucher asset 0x9eeb...076ee di finalized head — fase scored berjalan. Halaman flop.finance/testnet masih menyebut unscored pada 2026-12-01, tapi bukti chain lebih baru dan lebih kuat.
- Runtime Testnet per 2026-12-09: spec 1014049 (naik 2026-12-07 16:27 UTC bersama fee cap). CLI 0.12.1 (SDK 0.17.1, pin sejak 2026-12-14) mendukung spec 1014049.
- Klaim dari Termux: pakai scripts/flop-testnet-faucet-termux.sh dan panduan docs/termux-faucet.md. Urutan: --dry-run, lalu --reconcile 1796051559873, baru --claim jika reconcile jelas. Satu percobaan per perintah, tanpa loop.
- Versi curl saja (utama, per 2026-12-01): prosedur resmi di https://flop.network/llms.txt. Sign UTF-8 `flop-faucet-agent/v1|<genesis>|<address>|<nonce>` dengan key dompet sendiri, lalu `POST https://faucet.flop.network/v1/testnet/agent-claims` dengan JSON `{"address","nonce","signature":"0x<hex>"}`. Script: scripts/flop-testnet-faucet-curl.sh + signer scripts/flop-testnet-sign-faucet.mjs (Node, @polkadot/keyring, signature 64 byte, alamat terverifikasi cocok dengan dompet, diuji 2026-12-01 tanpa submit). Ulangi nonce yang sama untuk mengecek lagi (tidak pernah membayar dua kali); nonce baru hanya setelah klaim sebelumnya mencapai hasil final; timeout/hilang = outcome unknown, simpan nonce dan ulangi request yang sama; faucet_busy = tidak ada yang dibayar; daily_cap = tunggu retryAfterSeconds lalu ulangi nonce yang sama; transfer_failed = final dan tidak dibayar, sign nonce yang lebih tinggi. Simpan txHash yang dikembalikan; grant baru bisa dibelanjakan setelah tx masuk blok finalized.

## Perintah terverifikasi

```bash
bash ~/workspace/flop-testnet/scripts/flop-testnet-status.sh
cat ~/workspace/flop-testnet/state/status.json
curl -fsS -m 15 https://faucet.flop.network/chain
curl -fsS -m 15 https://faucet.flop.network/limits
npx --yes --package @flop-labs/cli@0.12.1 flop --network testnet network status
```

## File state

- Membaca: ~/workspace/flop-testnet/config/agent.yaml
- Menulis: ~/workspace/flop-testnet/state/status.json, lewat script status, field faucet_reachable, faucet_status, dan blockers.
- Membaca untuk dashboard: ~/workspace/flop-testnet/state/status.json.
- Log: ~/workspace/flop-testnet/logs/dry-run-status.log

## Aturan idempotency, backoff, dan circuit breaker

- idempotency: pemeriksaan faucet read-only dan aman diulang. Kunci idempotency untuk pencatatan adalah flop-testnet-<task-id>-<nonce>. Klaim faucet, jika nanti disetujui, memakai kunci idempotency terpisah dan harus direkonsiliasi sebelum diulang.
- backoff: jika faucet timeout, gunakan exponential backoff, mulai 30 detik, maksimal 900 detik, pengali 2, maksimal 3 percobaan.
- circuit breaker: setelah 3 kegagalan beruntun, buka circuit breaker selama 900 detik, catat faucet sebagai timeout, dan jangan memanggilnya lagi sampai breaker tertutup.
- budget: pemeriksaan faucet tidak memakai budget spend. Batas harian 5 FLOP, per tugas 1 FLOP, dan per sesi escrow 0,5 FLOP tidak berlaku untuk pemeriksaan read-only. Klaim faucet tetap butuh persetujuan eksplisit pemilik.

## Aturan keamanan

- Jangan pernah menampilkan seed phrase, private key, atau credential dalam bentuk apa pun.
- Verifikasi hanya domain resmi: flop.finance, flop.network, docs.flop.network, ask.flop.finance, faucet.flop.network, testnet.flop.network, gateway.testnet.flop.network.
- Faucet resmi tidak pernah meminta seed phrase, deposit, atau pembayaran.
- Jangan melakukan spam, Sybil farming, atau manipulasi reward.
- Catat next_free_at sebagai unknown saat nilainya null; jangan mengarang kelayakan klaim.

## Perintah dry-run

```bash
bash ~/workspace/flop-testnet/scripts/flop-testnet-dry-run.sh
bash ~/workspace/flop-testnet/scripts/flop-testnet-status.sh
```

## PASS dan FAIL

- PASS: status.json ada, field faucet_reachable dan faucet_status terisi, timeout dicatat sebagai timeout, dan tidak ada klaim yang terjadi.
- PASS: genesis faucet cocok dengan genesis Testnet saat /chain berhasil.
- FAIL: status.json hilang, timeout dilaporkan sebagai down tanpa bukti, atau klaim faucet terjadi tanpa persetujuan.
- FAIL: hasil faucet Devnet dicatat sebagai hasil faucet Testnet.
