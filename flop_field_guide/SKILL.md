---
name: flop-field-guide
description: None
---

## Tujuan

Membawa satu inference Testnet nyata dari funding sampai voucher yang terverifikasi di chain, dengan mengikuti jejak studi kasus independen yang sudah berhasil — tanpa meniru harga, izin, atau miner-nya secara buta. Setiap langkah memverifikasi ulang kondisi live sebelum uang bergerak.

Sumber gagasan: panduan lapangan independen Coinisan, https://github.com/coinisan/flop-testnet-guide, commit 8d058c6 (2026-12-01). Repo itu tanpa lisensi dan gagal pemeriksaan risiko eksekusi saat diunduh, jadi tidak ada file atau script-nya yang disalin atau dijalankan di sini. Skill ini ditulis ulang dengan kata-kata sendiri dari prinsip panduannya, disesuaikan dengan setup lokal, dan hanya memakai perintah lokal yang sudah terverifikasi.

## Kapan digunakan

- Saat akan membeli inference Testnet pertama (atau berikutnya) dengan dana sendiri.
- Saat mencari dan menyaring miner independen sebelum belanja.
- Saat memverifikasi hasil sesi dan saldo voucher setelah settlement.
- Saat memeriksa kelayakan refill faucet setelah spend yang memenuhi syarat.

## Kapan TIDAK digunakan

- Jangan gunakan skill ini untuk membeli tanpa persetujuan eksplisit Noy untuk miner, model, endpoint, dan jumlah escrow yang tepat.
- Jangan gunakan skill ini untuk force-open otomatis sebagai fallback. Force-open hanya dengan syarat operator yang divalidasi independen.
- Jangan gunakan skill ini untuk menyewa GPU — voucher Agent tidak butuh GPU sendiri.
- Jangan gunakan skill ini untuk mengklaim voucher atau airdrop.
- Jangan gunakan harga, izin, atau miner dari studi kasus sebagai penawaran yang masih berlaku.

## Nilai terverifikasi

- Jaringan: Testnet, live, fase SCORED (terverifikasi on-chain 2026-12-02 19:33 WIB). Genesis 0x918abd58fb16306b30ef3886514cfaebffecb4de43e82b6f8ec4795c43cfd800. Runtime spec 1014049. Explorer https://testnet.flopscan.io/. RPC wss://testnet.flop.network (HTTP RPC https://testnet.flop.network bekerja dari VM ini; WSS sering timeout).
- Activation block: 448897 (per faucet /limits; terverifikasi on-chain lewat saldo voucher). Aktivitas sebelum blok itu tidak mendapat voucher, tanpa backfill.
- Dompet Testnet: 5GBn3wQdWRxdNSVecF1tHNiCzSzaqMN9o7rPFEU7CLAFpgrw, nama flop-testnet-main. Saldo TERVERIFIKASI 1,0 FLOP pada 2026-12-02 19:33 WIB (grant pertama masuk, kemungkinan dari klaim Termux Noy; tx hash belum diketahui). 1 FLOP = 10^18 raw units.
- Faucet PAUSED sejak 2026-12-02 02:48 WIB atas permintaan Noy. Jangan klaim lagi tanpa kata eksplisit dari Noy. Aturan refill: klaim pertama 1 FLOP, refill 10 FLOP setelah grant sebelumnya dipakai membayar miner untuk inference yang terfinalisasi; rolling 24 jam per dompet; ada batas IP.
- Voucher asset: 0x9eeb574d95c5fec6786b691f65a4b78ca519c5241883113a15418f44f7f076ee. Verifikasi dengan scripts/flop-testnet-verify-voucher.mjs (Assets.Account read). Akun agent studi kasus memegang 0,7 voucher di finalized head 2026-12-02 (naik dari 0,60 di blok 550080).
- Studi kasus (historis, bukan rekomendasi live): grant 1 FLOP di blok 544347; percobaan pertama gagal (operator no201, HTTP 402 insufficient_escrow karena minimum efektif 3,29 FLOP padahal preflight lolos; escrow 0,35 FLOP kembali penuh lewat timeout blok 547366, fee hilang, voucher nol); percobaan kedua berhasil dengan miner FourB (akun 5DenSpYFgFfVEdAdzKmzbUpMVfhpW1mNiNSx3Bo8yUwEZsii, endpoint https://tn.fourb.app, model qwen/qwen3-14b, escrow 0,60 FLOP, 1200 blok, 128 token, floor chain 0,477 FLOP, fee buka 0,087 FLOP, cadangan recovery 0,10 FLOP), settlement tx 0xd650a580596658e4b508aae696c1e058f91b4d76bd6385b4fe2ca58cc3675dc3, channel 0x26713df86f11042dca7c7c675ac0f788cff99734e983d9aea49c77f25c5ef7f5, 0,60 voucher di blok 550080.
- Miner yang disaring tanpa bayar di studi kasus (temuan historis, bukan rekomendasi): SCFX, SurfAI, Outcrop, FLOPMesh — penawaran muncul-hilang, minimum live melebihi saldo. Kondisi miner berubah cepat; verifikasi ulang selalu.
- Indexer penawaran sesi (publik, tanpa dompet): https://mailbox.testnet.flop.network, endpoint /api/session-offers. Feed komunitas https://flopmesh.com dan https://scfxnodes.com independen, bukan penyedia resmi — URL atau harga di sana bukan bukti identitas atau ketersediaan.
- CLI 0.11.1 mendukung `session run --via offer` dan `session offers` tanpa signer (terverifikasi 2026-12-02). Catatan: CLI 0.10.6 yang disebut README Coinisan dan panduan resmi TIDAK ada di npm (404) — itu versi source-build; pin kini CLI 0.12.1 (SDK 0.17.1, sejak 2026-12-14).

## Workflow

### 1. Pilih jalur Agent

Tidak perlu GPU sendiri: miner independen menyediakan compute. Pakai dompet test-only sr25519 yang sudah ada, verifikasi network dan alamat, dan pastikan backup keystore terenkripsi sudah aman. Jangan pernah bagikan seed, password, keystore, atau credential sesi.

### 2. Funding

Minta grant starter lewat faucet resmi (saat ini PAUSED — tunggu kata Noy). Jika request gagal, tentukan hasil sebenarnya dan hormati cooldown live. Konfirmasi transfer masuk yang sudah final sebelum belanja.

### 3. Cari miner sebelum belanja

Mulai dengan query publik tanpa dompet ke indexer penawaran sesi, dan catat miner, modelHash, minEscrow, expiry, dan endpoint. Verifikasi signature penawaran, genesis, miner, model registry yang tepat, precision, fee profile, SLA, expiry, dan nonce yang belum dipakai. Ikat endpoint HTTPS ke miner dan enclave key secara independen; verifikasi challenge readiness bertanda tangan yang baru, kalibrasi, dan kapasitas di finalized head. Utamakan jalur penawaran eksplisit (--via offer). Jangan pakai force-open otomatis.

### 4. Satu sesi berbayar

Hanya setelah semua cek di atas lolos dan Noy menyetujui miner, model, endpoint, dan escrow yang tepat. Gunakan integer raw units. Sisakan cadangan untuk fee buka, kemungkinan fee recovery, dan minimum saldo. Ingat: `--max-flop` adalah escrow channel dan itulah yang dibayar sesi itu — settlement kooperatif membayar seluruh escrow ke miner dan tidak mengembalikan kapasitas yang tidak terpakai, jadi escrow lebih besar berarti bayaran lebih besar, bukan allowance lebih besar. Fee transaksi tambahan. Satu percobaan berjalan pada satu waktu; simpan identitas percobaan, log privat, dan receipt sebelum pembayaran. Jika terminal macet atau keluar, jangan kirim pembelian duplikat — periksa state channel asli di finality dulu.

### 5. Verifikasi hasil

Jawaban model, channel terbuka, atau submit transaksi saja tidak cukup. Periksa di FLOPScan: saldo voucher Agent, channel Closed dengan transcript commitment, dan settlement yang terfinalisasi dengan payer/miner/channel yang cocok dan delta issuance positif. Verifikasi saldo voucher sendiri dengan scripts/flop-testnet-verify-voucher.mjs.

### 6. Refill dan GPU

Refill normal butuh spend yang memenuhi syarat setelah grant sebelumnya dan batas rolling dompet/IP. HTLC terfinalisasi ke penerima independen bisa memenuhi syarat refill menurut pengamatan, tapi HTLC saja bukan bukti voucher inference. Agent tidak butuh GPU sewaan; sponsorship, registrasi, kalibrasi, dan pendapatan miner adalah proses terpisah dari voucher Agent. Jika menghentikan instance idle, verifikasi backup dan channel terbuka dulu; biaya storage bisa terus jalan.

## Perintah terverifikasi

```bash
bash ~/workspace/flop-testnet/scripts/flop-testnet-status.sh
cat ~/workspace/flop-testnet/state/status.json
node ~/workspace/flop-testnet/scripts/flop-testnet-balance-http.mjs 5GBn3wQdWRxdNSVecF1tHNiCzSzaqMN9o7rPFEU7CLAFpgrw
node ~/workspace/flop-testnet/scripts/flop-testnet-verify-voucher.mjs
curl -fsS -m 15 https://faucet.flop.network/chain
curl -fsS -m 15 https://faucet.flop.network/limits
npx --yes --package @flop-labs/cli@0.12.1 flop --network testnet network status
```

Query penawaran sesi publik (terdokumentasi di panduan, belum dijalankan di sini — jalankan read-only dulu):

```bash
export FLOP_INDEXER_URL=https://mailbox.testnet.flop.network
curl -fsS --max-time 15 "$FLOP_INDEXER_URL/api/session-offers?limit=20"
```

Perintah sesi berbayar — HANYA setelah semua cek lolos dan Noy menyetujui miner, model, endpoint, dan escrow secara eksplisit:

```bash
npx --yes --package @flop-labs/cli@0.12.1 flop --network testnet \
  --keystore ~/.flop/testnet-main.json --password-env FLOP_KEYSTORE_PASSWORD \
  session run --via offer --miner "$MINER" --model "$MODEL" \
  --endpoint "$MINER_ENDPOINT" --max-flop "$ESCROW_FLOP" \
  --max-tokens 64 --prompt 'Explain three ways to make an API request idempotent.' --json
```

## File state

- Membaca: ~/workspace/flop-testnet/config/agent.yaml, ~/workspace/flop-testnet/state/status.json
- Membaca: ~/workspace/flop-testnet/state/ledger.json (hanya spend terverifikasi)
- Menulis: ~/workspace/flop-testnet/state/ledger.json, hanya entri terverifikasi dengan tx hash, miner, model, receipt, dan channel.
- Tidak menulis kunci atau seed ke file mana pun.

## Aturan idempotency, backoff, dan circuit breaker

- idempotency: pencarian miner dan verifikasi read-only aman diulang. Pembelian memakai kunci flop-testnet-<task-id>-<nonce>; satu percobaan berjalan pada satu waktu. Jangan kirim pembelian duplikat setelah timeout — reconcile channel asli dulu.
- backoff: jika indexer, RPC, atau explorer timeout, gunakan exponential backoff, mulai 30 detik, maksimal 900 detik, pengali 2, maksimal 3 percobaan.
- circuit breaker: setelah 3 kegagalan beruntun, buka circuit breaker selama 900 detik, catat layanan sebagai timeout, dan jangan belanja sampai breaker tertutup.
- budget: batas harian 5 FLOP, per tugas 1 FLOP, per sesi escrow 0,5 FLOP. Saldo saat ini 1,0 FLOP — escrow 0,5 FLOP per sesi adalah batas atas, dan fee buka + cadangan recovery harus muat di dalamnya. Pembelian apa pun butuh persetujuan eksplisit Noy.

## Aturan keamanan

- Jangan pernah menampilkan seed phrase, private key, atau credential dalam bentuk apa pun.
- Jangan membuat dompet baru, memutar IP, atau membuat pembayaran sirkular untuk menghindari limit.
- Jangan memakai izin satu kali milik orang lain (mis. persetujuan force-open untuk dompet lain) sebagai izin untuk dompet ini.
- Jangan melakukan spam, Sybil farming, atau manipulasi reward. Satu peserta satu skor, permintaan harus independen dan nyata.
- Jangan menandatangani pembayaran jika receipt tidak terverifikasi.

## Perintah dry-run

```bash
bash ~/workspace/flop-testnet/scripts/flop-testnet-dry-run.sh
bash ~/workspace/flop-testnet/scripts/flop-testnet-status.sh
```

## PASS dan FAIL

- PASS: miner dan penawaran diverifikasi dari sumber live sebelum belanja; satu sesi berbayar punya receipt, miner, channel, dan tx hash settlement yang tercatat; saldo voucher terverifikasi di chain.
- PASS: tidak ada pembelian saat miner tidak terverifikasi, escrow melebihi budget, atau persetujuan Noy belum ada.
- FAIL: pembelian tanpa verifikasi penawaran, tanpa persetujuan, atau dengan harga/izin studi kasus yang dianggap masih berlaku.
- FAIL: sesi dinyatakan berhasil tanpa settlement final, bukti Devnet dicatat sebagai bukti Testnet, atau spend yang sama dihitung dua kali.
