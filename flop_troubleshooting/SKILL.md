---
name: flop-troubleshooting
description: None
---

## Tujuan

Mendiagnosis kegagalan faucet, sesi inference, dan settlement di FLOP Testnet dengan prinsip fail-closed: berhenti saat bukti tidak cukup, periksa state final di chain sebelum bertindak, dan jangan pernah mengulang pembelian atau klaim yang hasilnya belum jelas. Skill ini tidak membeli, tidak mengklaim, dan tidak memulihkan channel tanpa persetujuan eksplisit.

Sumber gagasan: panduan lapangan independen Coinisan, https://github.com/coinisan/flop-testnet-guide, commit 8d058c6 ("Publish verified FLOP Testnet first-voucher field guide", 2026-12-01). Repo itu tanpa lisensi dan gagal pemeriksaan risiko eksekusi saat diunduh, jadi tidak ada file atau script-nya yang disalin atau dijalankan di sini. Skill ini ditulis ulang dengan kata-kata sendiri dari prinsip checklist-nya, disesuaikan dengan setup lokal, dan hanya memakai perintah lokal yang sudah terverifikasi.

## Kapan digunakan

- Saat klaim faucet gagal (503, 429, antrean penuh, atau respons ambigu).
- Saat sesi inference macet, timeout, atau hasilnya tidak jelas.
- Saat saldo, escrow, atau voucher tidak cocok dengan yang diharapkan.
- Sebelum memutuskan apakah sebuah kegagalan boleh dicoba ulang atau harus dipulihkan.

## Kapan TIDAK digunakan

- Jangan gunakan skill ini untuk memaksa klaim atau pembelian yang baru saja gagal.
- Jangan gunakan skill ini untuk melewati cooldown, limit, atau antrean faucet.
- Jangan gunakan skill ini untuk inference, enrollment, atau transfer.
- Jangan menyatakan voucher berhasil hanya dari jawaban model, channel terbuka, atau grant faucet.

## Nilai terverifikasi

- Faucet Testnet: https://faucet.flop.network, chain genesis harus cocok 0x918abd58fb16306b30ef3886514cfaebffecb4de43e82b6f8ec4795c43cfd800. ClaimPath /v1/testnet/agent-claims. Klaim pertama yang berhasil membayar 1 FLOP, refill 10 FLOP setelah grant sebelumnya dipakai membayar miner.
- Dompet Testnet: 5GBn3wQdWRxdNSVecF1tHNiCzSzaqMN9o7rPFEU7CLAFpgrw, nama flop-testnet-main, saldo TERVERIFIKASI 0 FLOP pada 2026-12-01 via HTTP JSON-RPC.
- Nonce tertahan: 1796051559873, 130 percobaan, tanpa grant. Terakhir: loop 5 detik tanpa batas 2026-12-02 02:41-02:42 WIB berhenti pada HTTP 429 Cloudflare 1015 setelah 5x 503 faucet_busy.
- Faucet PAUSED sejak 2026-12-02 02:48 WIB atas permintaan Noy. Jangan lanjutkan percobaan faucet apa pun tanpa kata eksplisit dari Noy.
- Aktivasi voucher: faucet /limits menyebut Block 448,897 sebagai first eligible block. TERVERIFIKASI di chain 2026-12-02 19:33 WIB via scripts/flop-testnet-verify-voucher.mjs: akun agent studi kasus Coinisan (5En7nx4nCjs7LZQkxh2Y3q52DbMvXCWftNP2K13rJsTgtyo6) memegang 0,7 voucher asset 0x9eeb...076ee di finalized head (studi kasus menyebut 0,60 di blok 550080 setelah settlement dengan miner FourB, model qwen/qwen3-14b, escrow 0,60 FLOP, tx settlement 0xd650a580596658e4b508aae696c1e058f91b4d76bd6385b4fe2ca58cc3675dc3; saldo naik sejak itu). Fase scored SUDAH berjalan — diverifikasi dari chain, bukan dari pengumuman resmi.
- Runtime Testnet: spec 1014049. CLI 0.12.1 (SDK 0.17.1, pin sejak 2026-12-14) mendukung spec 1014049 dan punya `session offers` tanpa signer (terverifikasi 2026-12-02). CLI 0.10.6 tidak ada di npm (404) — itu versi source-build.
- Pelajaran dari studi kasus itu: percobaan pertama gagal karena operator mengubah minimum efektif (HTTP 402 insufficient_escrow) padahal preflight lolos; escrow 0,35 FLOP kembali penuh lewat timeout di blok 547366, tapi fee transaksi hilang dan voucher tetap nol. Minimum chain bukan minimum operator.
- Miner yang mereka pakai untuk keberhasilan: FourB, akun 5DenSpYFgFfVEdAdzKmzbUpMVfhpW1mNiNSx3Bo8yUwEZsii, endpoint https://tn.fourb.app. Itu temuan historis, bukan rekomendasi live — kondisi dan harga miner berubah cepat, verifikasi ulang sebelum memakai.

## Checklist sebelum funding

- Konfirmasi genesis Testnet, alamat publik yang benar, dan backup keystore terenkripsi sudah ada.
- Baca limits faucet saat ini. Faucet berstatus open belum tentu dompet ini layak klaim.
- Bedakan penolakan pasti dari respons ambigu. Simpan riwayat klaim asli secara privat. Ikuti backoff yang didukung; jangan putar dompet, IP, atau nonce untuk menghindari limit.
- Verifikasi dana masuk yang sudah final. Transfer batch harus cocok dengan penerima dan fase extrinsic yang sukses.

## Checklist sebelum pembelian

- Verifikasi consent operator saat ini, signature penawaran yang autentik, expiry, dan nonce yang belum dipakai. Utamakan jalur penawaran eksplisit (--via offer).
- Ikat endpoint, akun miner, dan enclave key secara independen. Verifikasi challenge bertanda tangan yang baru, model registry yang tepat, measured root, precision, decode policy, admission, dan kapasitas.
- Cek minimum operator yang sebenarnya dan tarif per turn. Floor di chain bukan consent komersial.
- Sisakan cadangan fee, recovery, dan saldo akun. Requote sesaat sebelum submit.
- Simpan identitas percobaan, log privat, dan receipt; hanya satu pembelian yang boleh berjalan.
- Jangan pakai force-open sebagai fallback otomatis. Force-open butuh syarat operator yang divalidasi independen dan floor chain yang bergantung durasi.

## Error umum dan tindakan

- Antrean penuh / attempt tidak sampai ke faucet: hormati cooldown dan backoff. Jangan simpulkan transfer terjadi.
- 503 kosong atau submission ambigu: reconcile request asli dulu, jangan klaim baru.
- Faucet 429: baca reason dan retry-after; hormati cap. 429 Cloudflare 1015 dari polling cepat adalah rate limit, bukan cooldown faucet — berhenti dan tunggu reda.
- Tidak ada signed offer yang terjangkau: berhenti tanpa belanja; cek lagi nanti.
- HTTP 401 pada session-info yang dilindungi: pakai rute proof bertanda tangan yang terdokumentasi; 401 saja bukan readiness.
- HTTP 402 escrow tidak cukup: minta syarat terbaru. Minimum operator bisa melebihi minimum chain.
- HTTP 502 / readiness timeout: jangan bayar; nilai ulang.
- Finalized head basi / runtime berubah: cek ulang network dan kompatibilitas SDK; jangan belanja dengan data basi.
- Cadangan fee tidak cukup: tunggu, atau pilih penawaran operator yang benar-benar terjangkau.
- State historis ter-prune: pakai RPC archive tepercaya untuk blok final dan event yang tepat.
- Client lokal macet atau keluar: periksa transaksi/channel/nonce asli di finality; jangan jalankan ulang secara buta.

## Recovery

Periksa state final sebelum tindakan recovery apa pun. Protokol menyediakan `expireForceOpen` untuk channel pending-ack yang kedaluwarsa, `timeout` untuk channel open zero-turn yang kedaluwarsa, dan `finalize` setelah challenge window untuk channel yang di-force-settle. Masing-masing bisa kena fee. Ikuti instruksi recovery resmi di docs.flop.network; verifikasi channel, deadline, dan state saat ini, dan jangan bersaing dengan recovery yang sudah berjalan. Refund bisa mengembalikan escrow tapi fee transaksi tetap hilang.

## Acceptance

Pembelian baru dianggap berhasil setelah ada inference nyata yang terverifikasi, settlement terminal yang cocok, dan bukti final channel/akun/issuance. Jawaban model, channel terbuka, grant faucet, registrasi miner, atau GPU sewaan saja tidak membuktikan voucher.

Untuk dukungan, sediakan waktu UTC, Testnet, versi, error yang sudah dibersihkan, channel publik dan identifier transaksi, dan blok final yang relevan. Jangan bagikan private key, password, jurnal intent mentah, session seed, bearer token, detail SSH, atau arsip backup.

## Perintah terverifikasi

```bash
bash ~/workspace/flop-testnet/scripts/flop-testnet-status.sh
cat ~/workspace/flop-testnet/state/status.json
curl -fsS -m 15 https://faucet.flop.network/chain
curl -fsS -m 15 https://faucet.flop.network/limits
node ~/workspace/flop-testnet/scripts/flop-testnet-balance-http.mjs
npx --yes --package @flop-labs/cli@0.12.1 flop --network testnet network status
```

## File state

- Membaca: ~/workspace/flop-testnet/config/agent.yaml, ~/workspace/flop-testnet/state/status.json
- Menulis: ~/workspace/flop-testnet/state/status.json, lewat script status, field faucet_claim dan blockers.
- Log: ~/workspace/flop-testnet/logs/dry-run-status.log

## Aturan idempotency, backoff, dan circuit breaker

- idempotency: diagnosis read-only aman diulang. Kunci idempotency untuk pencatatan adalah flop-testnet-<task-id>-<nonce>. Klaim atau pembelian yang gagal dengan outcome unknown harus direkonsiliasi dengan identitas asli sebelum diulang; jangan pernah buat nonce atau channel baru untuk menutupi kegagalan yang belum jelas.
- backoff: jika faucet atau gateway timeout, gunakan exponential backoff, mulai 30 detik, maksimal 900 detik, pengali 2, maksimal 3 percobaan. Polling 5 detik terbukti memicu rate limit 429 — jangan ulangi.
- circuit breaker: setelah 3 kegagalan beruntun, buka circuit breaker selama 900 detik, catat layanan sebagai timeout, dan jangan memanggilnya lagi sampai breaker tertutup.
- budget: diagnosis tidak memakai budget spend. Batas harian 5 FLOP, per tugas 1 FLOP, dan per sesi escrow 0,5 FLOP berlaku untuk pembelian nyata, bukan untuk pemeriksaan. Klaim faucet dan pembelian tetap butuh persetujuan eksplisit pemilik.

## Aturan keamanan

- Jangan pernah menampilkan seed phrase, private key, atau credential dalam bentuk apa pun.
- Verifikasi hanya domain resmi: flop.finance, flop.network, docs.flop.network, ask.flop.finance, faucet.flop.network, testnet.flop.network, gateway.testnet.flop.network, testnet.flopscan.io.
- Faucet resmi tidak pernah meminta seed phrase, deposit, atau pembayaran.
- Jangan melakukan spam, Sybil farming, atau manipulasi reward. Jangan putar dompet, IP, atau identitas untuk menghindari limit.
- Jangan gunakan izin satu kali milik orang lain (mis. persetujuan force-open untuk dompet lain) sebagai izin untuk dompet ini.

## Perintah dry-run

```bash
bash ~/workspace/flop-testnet/scripts/flop-testnet-dry-run.sh
bash ~/workspace/flop-testnet/scripts/flop-testnet-status.sh
```

## PASS dan FAIL

- PASS: diagnosis selesai tanpa transaksi, tanpa klaim, dan tanpa pembelian; state final diperiksa sebelum kesimpulan; nonce tertahan tetap direkonsiliasi, bukan diganti.
- PASS: error diklasifikasikan sesuai tabel dan tindakan yang diambil cocok (mis. faucet_busy = lanjut backoff, 429 = berhenti, outcome unknown = reconcile).
- FAIL: klaim atau pembelian diulang tanpa reconcile, nonce baru dibuat untuk menutupi kegagalan, atau voucher diklaim berhasil tanpa bukti settlement final.
- FAIL: hasil faucet Devnet dicatat sebagai hasil faucet Testnet, atau data basi dipakai untuk keputusan belanja.
