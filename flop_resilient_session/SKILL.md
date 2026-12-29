---
name: flop-resilient-session
description: None
---

## Tujuan

Menjalankan SATU sesi inferensi berbayar di FLOP Testnet secara resilient: tahan terhadap kapasitas miner penuh, penawaran yang kedaluwarsa, dan error `outcome unknown` — tanpa pernah retry buta, tanpa pernah force open, dan tanpa pernah meminta kredensial pengguna.

Skill ini adalah pembungkus dari skrip `flop-resilient-session.cjs` (CommonJS) yang berjalan di VM ini dan memakai DOMPET AGENT di VM ini (`~/.flop/testnet-main.json`, alamat `5GBn3wQdWRxdNSVecF1tHNiCzSzaqMN9o7rPFEU7CLAFpgrw`). Skrip memakai HANYA SDK resmi `@flop-labs/sdk@0.17.1`, jaringan TESTNET, dan HANYA via offer (signed offer resmi dari indexer). Model: `qwen/qwen3-8b`.

**Perubahan 2026-12-10 16:16 (atas permintaan Noy: "Skillnya pakai di wallet agent sini dan hapus untuk ke dekstopnya"):** versi Desktop (baca keystore dari Desktop Windows) DIHAPUS. Skill ini kini memakai dompet agent di VM ini. Kata sandi dibaca dari env `FLOP_PW`, atau dari file `~/.flop/.keystore-password-testnet` (0600). Setiap sesi berbayar TETAP butuh persetujuan eksplisit Noy sebelum dijalankan (miner, model, endpoint, escrow).

## Kapan digunakan

- Saat Noy meminta menjalankan inferensi berbayar di Testnet (satu sesi, satu turn).
- Saat Noy meminta skrip sesi yang resilient / tahan gagal.
- Setelah flop-activation-monitor menyatakan scored phase aktif (fase kini SCORED sejak 2026-12-02).
- Setelah flop-inference-router memilih jalur direct session dan miner/model/endpoint/escrow disetujui Noy.

## Kapan TIDAK digunakan

- Selama unscored phase: TIDAK ada inference Testnet, tanpa pengecualian. (Fase kini SCORED, jadi aturan ini historis.)
- Jika Noy belum menyetujui miner, model, endpoint, dan escrow secara spesifik.
- Jika saldo tidak cukup untuk escrow + cadangan fee.
- Jangan gunakan gateway Devnet atau saldo Devnet. Dompet Devnet TIDAK boleh dipakai.
- Jangan menjalankan inference untuk spam, farming, atau manipulasi reward.
- Jangan pernah memakai `--via force` / force open. Hanya via offer.
- Jangan pernah meminta JSON dompet, kata sandi, kunci privat, atau frasa pemulihan dari Noy. Kata sandi dompet agent dibaca dari file `~/.flop/.keystore-password-testnet` (0600) di VM ini, atau dari env `FLOP_PW`. Jangan pernah mencetak kredensial.
- Jangan menjalankan sesi berbayar tanpa persetujuan eksplisit Noy untuk miner, model, endpoint, dan escrow yang spesifik.

## Nilai terverifikasi

- SDK resmi: `@flop-labs/sdk@0.17.1`. CLI pendamping (untuk cek): `@flop-labs/cli@0.12.1`. Runtime Testnet spec 1014049, fee multiplier 1,0x (capped).
- Genesis Testnet: `0x918abd58fb16306b30ef3886514cfaebffecb4de43e82b6f8ec4795c43cfd800`. Skrip memverifikasi genesis sebelum lanjut.
- RPC chain: `wss://flop-testnet-rpc.publicnode.com` (terverifikasi aktif 2026-12-10, genesis cocok, finalized ~1.219.609). Bisa diubah via env `FLOP_RPC_URL`. Kosongkan proxy sebelum jalan (`HTTP_PROXY`, `HTTPS_PROXY`, `ALL_PROXY`, `http_proxy`, `https_proxy`).
- Model: `qwen/qwen3-8b`, model hash `0x2dc476dabd39fb86d216e04f3c50313a22fa9e5bfa65f8e236557c30ddfaba55`, precision 2 (BF16).
- Indexer resmi (penawaran signed): `https://mailbox.testnet.flop.network`.
- Slot miner: `flopmesh.com/api/miners` dipakai HANYA untuk membaca jumlah slot (`in_progress`). Itu feed komunitas yang disebut panduan resmi sebagai "community offer feed"; BUKAN sumber kebenaran untuk penawaran — penawaran signed selalu dicek ke indexer resmi via SDK.

### Aturan escrow 85% (PENTING — pelajaran dari Noy)

- Penambang hanya menerima **85%** dari escrow (profil fee 85/15 yang diratifikasi on-chain; 15% sisanya untuk audit).
- Untuk mengambil tambahan **10 FLOP** dari faucet, penambang harus benar-benar menerima minimal **0,5 FLOP**.
- `escrow 0,5 -> 0,5 x 85% = 0,425` — TIDAK CUKUP (kurang 0,075). Noy terjebak ini di percobaan pertama: settle berhasil tapi miner cuma terima 0,425.
- `escrow 0,6 -> 0,6 x 85% = 0,51` — CUKUP, langsung di atas 0,5, tidak perlu transaksi lagi.
- Karena itu escrow default **0,6 FLOP**. Skrip MENOLAK escrow < 0,6, kecuali pengguna sengaja menyetel `FLOP_ALLOW_LOW_ESCROW=1` (artinya ia paham risikonya).
- Escrow bisa diubah via env `FLOP_ESCROW`. Catatan pasar 2026-12-10: tidak ada miner qwen3-8b flopmesh dengan penawaran live di escrow 0,6 (minEscrow mereka 0,88/2,8); di escrow 0,9, m15 punya 66 penawaran live (miner terima 0,765). Jika dry-run bilang tidak ada kandidat di 0,6, itu kondisi pasar — tunggu penawaran 0,6 muncul atau naikkan escrow.

### Aturan slot miner

- Jika `in_progress` (slot terpakai) penambang sudah mencapai **12**, LEWATI penambang itu dan ganti ke penambang lain. Jangan menunggu tanpa batas di satu penambang.
- Pengalaman Noy: m6 untuk transaksi pertama akhirnya punya 19 slot terpakai; untuk transaksi kedua ia beralih ke m8 yang hanya punya 8 slot terpakai, dan berhasil.
- Skrip mengurutkan kandidat berdasarkan `in_progress` menaik, lalu `minEscrowFlop`, dan mencoba maksimal 3 miner. Jika tidak ada yang cocok, berhenti dengan pesan jelas.

### Aturan outcome unknown (PENTING — jangan retry buta)

- `offer open outcome unknown` bisa berarti dua hal:
  1. Kanal sebenarnya sudah berhasil dibuka, tapi konfirmasinya timeout. Kunci sesi sementara untuk putaran ini hilang, jadi inferensi tidak bisa dilanjutkan. Hanya bisa menunggu timeout lalu menarik kembali dana yang di-escrow.
  2. Transaksi pembukaan kanal sama sekali tidak masuk ke blockchain, kanal tidak ada, saldo dan nonce tidak berubah. Hanya dalam situasi ini boleh membuka ulang.
- `cooperative settlement outcome unknown` BUKAN berarti gagal. Pengalaman Noy: terminal menampilkan error ini karena RPC gagal saat membaca blok; sekitar satu menit kemudian penambang sudah menyelesaikan cooperative settlement di blockchain, dan voucher sudah tercatat.
- Karena itu skrip BERHENTI (exit 3 untuk open, exit 4 untuk settle) dan mencetak panduan Bahasa Indonesia: periksa status kanal di `testnet.flopscan.io` dulu, cantumkan channel ID, dan JANGAN buka ulang sebelum dicek.
- Pelajaran sesi m23 (2026-12-10): channel dibuka (blok 1218790, channelId `0x034b2a2c85bb93efa3ab3bca9208f847402798eaf5f7266152637c21e33fec5b`, escrow 0,88 FLOP, m23), lalu CLI mati kena restart runtime sebelum cooperative settle; escrow keluar dari dompet (saldo 1,4316 -> 0,5395 FLOP) dan voucher 0. Inilah alasan skrip tidak pernah auto-reopen saat outcome unknown.

### Endpoint vs RPC — jangan tertukar

- RPC chain adalah wss: `wss://flop-testnet-rpc.publicnode.com` (untuk transaksi on-chain).
- Endpoint miner adalah HTTPS (mis. `https://m23.flopmesh.com`). Endpoint miner TIDAK mendukung wss — terverifikasi 2026-12-10: 8 endpoint dites, semua menolak handshake WebSocket. Sesi ke miner selalu lewat HTTPS (SDK transport-http, dokumen resmi).

### Info-proof pra-funding

- Verifikasi identitas model lengkap butuh `measuredRoot`, dan nilai itu TIDAK ada di katalog gateway — ia di-commit on-chain saat channel dibuka (dari event `ChannelOpened`). Jadi info-proof manual pra-funding tidak bisa dibangun dari katalog saja. Skrip TIDAK mengarang measuredRoot; ia mengandalkan verifikasi identitas bawaan SDK setelah channel dibuka (runDirectSession memeriksa identitas sesi setelah open; kalau tidak cocok, sesi gagal sebelum turn berjalan).

## File skrip

- Skrip utama: `~/workspace/flop-run/flop-resilient-session.cjs` (785 baris, CommonJS, Node >= 22).
- Dependensi: `~/workspace/flop-run/package.json` — `@flop-labs/sdk` 0.16.0, `@polkadot/api` ^17.0.1, `@polkadot/keyring` ^14.0.3, `@polkadot/util` ^14.0.3, `@polkadot/util-crypto` ^14.0.3. `node_modules` ter-install di folder ini (121 paket).
- Skrip dan dependensi ada di `~/workspace/flop-run/` (skrip `flop-resilient-session.cjs` + `package.json` + `node_modules`).
- Riwayat: folder `~/workspace/flop-run/` sempat dipindah ke trash 2026-12-10 15:53 WIB atas permintaan Noy ("File yang untuk desktop hapus saja"), lalu dipulihkan 2026-12-10 16:10 WIB saat Noy meminta skill dipasang kembali (trash_id `20261210-085324-1df191dfa01147f4a9cdaabb4027c305`). Pada 2026-12-10 16:16 WIB, atas permintaan Noy ("Skillnya pakai di wallet agent sini dan hapus untuk ke dekstopnya"), skrip diubah memakai dompet agent di VM ini dan semua bagian Desktop/Windows dihapus.

## Cara menjalankan (VM ini, bash)

```bash
cd ~/workspace/flop-run
npm install
env -u HTTP_PROXY -u HTTPS_PROXY -u ALL_PROXY -u http_proxy -u https_proxy node flop-resilient-session.cjs --dry-run   # disarankan dulu
env -u HTTP_PROXY -u HTTPS_PROXY -u ALL_PROXY -u http_proxy -u https_proxy node flop-resilient-session.cjs             # jalankan sesi (HANYA setelah Noy menyetujui)
```

Env opsional: `FLOP_ESCROW` (default 0,6), `FLOP_PROMPT` (default pertanyaan idempotency), `FLOP_MAX_TOKENS` (default 64), `FLOP_KEYSTORE` (path JSON dompet; default dompet agent `~/.flop/testnet-main.json`), `FLOP_PW` (kata sandi dompet; jika tidak diset, dibaca dari `~/.flop/.keystore-password-testnet`), `FLOP_RPC_URL`, `FLOP_ALLOW_LOW_ESCROW=1` (hanya jika paham risiko escrow < 0,6).

**Catatan saldo saat ini (2026-12-10 16:16 WIB):** saldo dompet agent 0,5395 FLOP — TIDAK CUKUP untuk escrow 0,6 + cadangan fee (~0,65 FLOP). Channel m23 masih Open dengan escrow 0,88 FLOP terkunci, menunggu refund timeout. JANGAN jalankan sesi berbayar sampai refund masuk (saldo kembali ~1,42 FLOP) dan Noy menyetujui sesi baru.

## Alur skrip

1. Konek testnet + verifikasi genesis.
2. Cek saldo (harus cukup untuk escrow + cadangan fee 0,05 FLOP).
3. Pilih penambang: flopmesh qwen3-8b + ready + `in_progress < 12`, urut `in_progress` lalu `minEscrowFlop`; tiap kandidat dicek penawaran signed live ke indexer resmi via SDK; maks 3 miner.
4. Probe endpoint miner (HTTPS; status apa pun termasuk 401 dihitung "terjangkau" karena worker memang auth-gated — ini heuristik, bukan bukti identitas).
5. Buka channel dengan offer (escrow 0,6).
6. Jalankan SATU turn (prompt nyata, max-tokens 64).
7. Cooperative settle.
8. Verifikasi on-chain dan cetak: channel ID, tx hash settle, jumlah yang diterima penambang (`minerPaid`, harus ≥ 0,5), dan delta voucher.
9. Semua output pengguna dalam Bahasa Indonesia.

## Penanganan error

- `MinerCapacityFullyReserved` → ganti penambang (jangan retry penambang yang sama tanpa jeda).
- `insufficient_escrow` → laporkan escrow kurang.
- `offer open outcome unknown` → berhenti (exit 3), cetak panduan cek flopscan.io + channel ID, JANGAN buka ulang.
- `cooperative settlement outcome unknown` → berhenti (exit 4), cetak panduan cek flopscan.io, JANGAN retry — miner mungkin sudah settle.
- Escrow < 0,6 → tolak (exit 2) kecuali `FLOP_ALLOW_LOW_ESCROW=1`.
- Error lain → cetak pesan + berhenti.

## Verifikasi keberhasilan (data blockchain)

Buka `testnet.flopscan.io` dan periksa:
- Apakah kanal diselesaikan secara kooperatif (cooperative settle)?
- Apakah jumlah yang diterima penambang sudah mencapai 0,5 FLOP?
- Apakah voucher Agent bertambah?

Keberhasilan ditentukan berdasarkan data blockchain, bukan dari output terminal saja. Jika terminal menampilkan `outcome unknown` tapi flopscan.io menunjukkan settle kooperatif + miner terima ≥ 0,5 + voucher bertambah, maka sesi BERHASIL.

## Perintah dry-run

```bash
node ~/workspace/flop-run/flop-resilient-session.cjs --dry-run
```

Dry-run melakukan semua langkah read-only (konek RPC, verifikasi genesis, pilih miner, cek penawaran live, cetak rencana + perkiraan yang diterima penambang) TANPA membuka channel dan TANPA menyentuh dompet.

## PASS dan FAIL

- PASS: dry-run lolos (exit 0), skrip menolak escrow 0,5 dengan pesan 85% yang benar, skrip berhenti (bukan retry) saat outcome unknown, dan sesi live menghasilkan cooperative settle + miner terima ≥ 0,5 + voucher bertambah (verifikasi di flopscan.io).
- FAIL: skrip memakai devnet, memakai force open, mengarang measuredRoot, meminta kredensial dari pengguna, menandatangani atas nama pengguna, atau retry otomatis saat outcome unknown.

## Aturan keamanan

- Jangan pernah menampilkan seed phrase, private key, atau credential dalam bentuk apa pun.
- Jangan membagikan kunci gateway ke layanan hosting.
- Verifikasi chain identity dan genesis hash sebelum inference apa pun.
- Jangan melakukan spam, Sybil farming, atau manipulasi reward.
- Gunakan inference hanya untuk pekerjaan AI yang nyata dan bermanfaat.
- Jangan pernah menandatangani transaksi atas nama Noy dari VM ini. Skrip dijalankan Noy sendiri di komputernya; VM ini hanya menulis dan menguji bagian read-only.

## Sumber

- SDK resmi: `@flop-labs/sdk@0.17.1`, CLI pendamping `@flop-labs/cli@0.12.1`.
- Dokumen resmi: `https://flop.network/llms.txt`, `https://ask.flop.finance/docs/send-to-specific-miner`.
- Pengalaman Noy 2026-12-10: escrow 0,5 → miner terima 0,425 (gagal refill); m6 19 slot → ganti m8 8 slot (berhasil); outcome unknown open/settle (bukan gagal, cek flopscan.io).
- Pelajaran sesi m23 2026-12-10: channel terbuka (blok 1218790) lalu CLI mati sebelum settle; escrow 0,88 keluar, voucher 0.
