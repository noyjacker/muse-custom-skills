# Teknik — resep efek yang sudah teruji

Resep generik; angka titik awal terbukti enak, bukan hukum. Font, warna,
konten milik brand user. Aturan + menu ringkas di sini; kode/tabel penuh di
file detail (daftar di akhir).

## 1. Tipografi hidup — resep yang berhasil vs yang gagal

Opener A kaku: judul KAPITAL SEMUA, font lebar bobot 800, selalu tengah,
stagger huruf sama, tanpa penekanan/variasi ukuran. Opener B hidup: sentence
case bobot 500, SATU kata kunci per kalimat diberi penekanan, tanda baca
muncul terpisah, ukuran/arah masuk bergantian, sebagian kalimat dekat
objeknya, gelap bergantian terang.

> **Peringatan bentuk.** Pill biru + sparkle di opener B adalah TANDA TANGAN
> proyek itu, bukan aturan. Aturannya hanya: kalimat punya penekanan. Sorotan
> kata SATU cara dan OPSIONAL; bila dipakai BENTUK dipilih di style brief,
> konsisten satu video, tidak wajib tiap kalimat, ORNAMEN opsional dari bentuk
> brand. Dua proyek dengan pill + bintang sama = menyalin kulit.

**Menu penekanan** (pilih satu per video; `tanpa` sah; rasa, kecocokan,
CSS/JS di `techniques-tipografi.md`): `tanpa` (redup → penuh, ukuran, jeda,
ikon/UI di samping kata) · `pill` (blok warna mengembang) · `under` (garis
bawah menggambar) · `marker` (stabilo miring transparan) · `box` (kotak garis
tipis) · `color` (warna kata saja) · `strike` (coret, lalu kata pengganti).

Urutan satu kalimat dengan sorotan: pintu teks masuk → 0,4–0,6 dtk kemudian
sorotan digambar + katanya muncul (`mark`) → tanda baca pop 0,25 dtk
setelahnya, HANYA bila kalimatnya memang bertanda baca. Tanpa sorotan: pintu
teks saja; hapus span sorotan, dan hapus elemen tanda baca bila kalimat tidak
bertanda baca (default judul dan klaim). Hanya teks biasa yang di-split per
huruf; sorotan dan tanda baca punya tween sendiri.

**Aturan keras tipografi (dari kegagalan A):**

1. Sentence case bobot 500–600; KAPITAL SEMUA + 800 + font lebar hanya SATU
   adegan penekanan.
2. Sorotan OPSIONAL, diputuskan di style brief: satu bentuk per video, tidak
   wajib tiap kalimat, berbeda dari proyek sebelumnya, ornamen tidak default.
   Tanpa sorotan, penekanan dari urutan kata, ukuran/bobot, redup → penuh,
   jeda, atau objek di samping kata. Kalimat datar tanpa penekanan ditolak.
3. Dua adegan berturut-turut beda ukuran (sm/md/lg/xl), arah masuk, dan posisi
   (tengah / dekat objek / kiri-atas).
4. Kalimat panjang: dua baris bobot berbeda (500 lalu 600), atau baris kedua
   pop menyusul.
5. Judul/klaim/frase pendek DEFAULT TANPA TITIK (≤ 4 kata/satu baris). Tanda
   baca hanya bila mengubah arti/irama: `?` pertanyaan sungguhan, titik gaya
   dua kalimat pendek yang disengaja, `!` sangat jarang; gaya diputuskan
   sekali di style brief. Bila dipakai, elemen terpisah muncul terakhir —
   jangan menambah titik karena resepnya punya pop.
6. Teks menempel objek (mockup, kartu) di sisinya (`.pos` + left/top), bukan
   dipaksa tengah.

## 1b. Kontras: latar tunduk pada teks

Kegagalan contoh: 96 batang cahaya putih bloom aditif lebih terang dari
judul → huruf kehilangan tepi.

- **Kantong teks**: luminance latar di area teks ≤ 25 % (teks putih) atau
  ≥ 80 % (teks ink); latar ramai diberi `.pocket` radial gelap 55 % →
  transparan di bawah teks, menyala bersama teks.
- **Elemen latar apa pun**: warna palet sisi GELAP (bukan putih), opacity
  ≤ .35 di kantong, elemen terang terlihat ≤ 40, kecil. Bloom threshold ≥ .5,
  hanya objek (§6).
- **Uji**: frame judul penuh ke grayscale — latar seterang huruf = terlalu
  ramai. Teks disembunyikan, latar harus TENANG, bukan "menarik".
- **Irama gelap–terang** antar adegan lebih kuat dari efek dalam adegan (§7b).

## 2. Motion blur berarah

`filter: blur()` CSS mengabur ke segala arah → terlihat "tidak fokus". Motion
blur yang benar mengabur SEARAH gerak: `feGaussianBlur` SVG dengan
`stdDeviation="x y"` terpisah, sumbu ikut arah gerak, nilai ditween 30→0 saat
masuk dan 0→50 saat keluar. Pasang filter saat tween mulai, LEPAS saat
selesai — elemen yang terus memakai filter SVG dirasterisasi ulang tiap
frame, mahal. Kotak filter dilebarkan (x/y −70 %, width/height 240 %) supaya
ekor blur tidak terpotong. Kode: `techniques-tipografi.md`.

## 3. Kamera: push-through (opsional, termotivasi)

Transisi menu §4c, jatah ±1/video hanya beralasan (§4b). Dorong MASUK ke teks
pergi (makin cepat), cut, tarik MUNDUR dari teks baru lahir oversized;
lompatan scale di cut tak terlihat (frame kosong/tertutup leak) — teknik
filmnya. Titik zoom = POSISI TEKS (hero tengah; teks atas ~50% 22%). Sinkron
WebGL menambah kedalaman, rig DOM membawa rasa "kamera". Kode:
`techniques-kamera-transisi.md`.

## 3b. Ukuran shot — kamera ke elemen (supaya tidak statis)

"Zoom in-out" berarti **pergantian ukuran shot**: kamera mendekat ke satu
elemen yang sedang bercerita, lalu mundur lagi. Napas kamera beberapa persen
(§4b) hampir tidak terlihat — lapisan dasar, bukan jawaban bila video terasa
statis.

**Kosakata shot** (skala dari ukuran elemen, bukan angka tetap): **wide**
(seluruh komposisi; banyak elemen/teks lebar dibaca bersama) · **medium
close-up** (elemen utama + sedikit konteks, target sepertiga–setengah frame) ·
**close-up** (satu elemen/detail mengisi sebagian besar frame; penekanan,
aksi, detail kecil yang harus terbaca).

**Target dan waktu.** Titik fokus = pusat elemen yang *sedang* bercerita (teks
baru, benda tiba, tombol diklik, detail yang disebut kalimat) — kamera
menyambut, bukan mengejar. Shot mengikuti ketukan isi: dekat A → wide saat
komposisi butuh seluruh frame → dekat B; dua shot sama besar berturut-turut
terasa datar. Dua tempo: perpindahan shot ringkas ease in-out, dan push pelan
ease sine saat menahan supaya hold tidak mati. Di titik cut kamera boleh
langsung close-up tanpa tween (adegan lahir dekat lalu mundur; video boleh
dibuka close-up). Penutup ditahan (logo, CTA) tetap push pelan, jangan
membeku. Bolak-balik lebih cepat dari sempat membaca terasa pusing; teks
muncul setelah kamera tiba.

**Rig dan lapisan.** Satu sistem skala per pembungkus: adegan shot tidak
sekaligus men-tween `scale` dunia dari napas/push-through; napas ditumpuk di
penerapan kamera (starter explainer: `look()` = shot, `home()` = wide).
Dunia/latar overscan lebih luas dari frame supaya klem tepi tidak mengunci
shot. Label/caption/UI layar di lapisan HUD di luar rig agar tidak
membesar/terpotong; kamera lokal per babak boleh, getaran impact di pembungkus
terpisah. Periksa potret puncak tiap shot (teks tak terpotong, tepi dunia tak
tersingkap) dan ketajaman raster ≥ skala × ukuran tampil. Kode rig:
`techniques-kamera-transisi.md`.

## 4. Pan 3D menyusur kalimat

Untuk 1 (maks 2) segmen istimewa: satu kalimat LEBIH LEBAR dari frame, kamera
menyusurinya, tiap kata bangun saat dilewati. Kata di DEPAN kamera redup
(~20%) menunggu, kata yang sudah dilewati tetap terang; `rotateY` berayun
(bukan statis) supaya terasa dolly melengkung; kamera WebGL ikut geser searah
untuk paralaks latar. Kode: `techniques-kamera-transisi.md`.

## 4b. Transisi antar adegan — hierarki yang benar

Dua jenis yang terasa murahan: whip translasi (menyingkap gap hitam, terbaca
"pindah halaman") dan spin/yaw/roll kejut (zoom tiba-tiba + blur adalah
bahasa preset editor video, bukan motion design). Urutan yang benar:

1. **Kamera bernapas** (fondasi, selalu): drift zoom `sine.inOut` ±4–5 % per
   adegan, arah bergantian, tanpa lompatan/sentakan. Lapisan dasar saja —
   bukan "zoom in-out" (§3b).
2. **Koreografi beririsan**: elemen lama keluar cepat (`power2.in`, blur
   berarah) SAMBIL baru masuk — irisan waktu yang membuat hidup.
3. **Object wipe**: ornamen/bentuk brand menyapu DEKAT lensa menutup frame
   tepat di cut, diagonal ~1 dtk, arah bergantian. Tween lama menulis properti
   ornamen sama membunuh wipe. Resep: `techniques-kamera-transisi.md`.
4. **Zoom termotivasi**: push-through transisi ±1/video HANYA beralasan
   (menyelam ke layar mockup, lubang logo). Kamera ke area UI diklik adalah
   bahasa demo, tidak dihitung jatah (§8).

Element-driven exit tetap resep bagus: elemen lama terbang MELEWATI lensa
(scale ~2.2 + blur + stagger), kamera cuma menyusul halus tanpa lompatan.

### 4c. Menu transisi — bukan balok persegi yang menyapu

Kegagalan umum: "object wipe" berupa balok warna datar raksasa melintas
miring — aneh, murah, mudah terulang. Opener yang berhasil memakai kedalaman.
Pilih dari menu ini sesuai konteks; sebagai patokan awal dalam satu video
minimal dua jenis dan minimal satu berkedalaman (3D/perspektif), wipe paling
banyak dua kali (tabel cara & rasa: `techniques-kamera-transisi.md`):

1. Push-through 3D (§3) · 2. Kartu/objek berputar masuk dari kedalaman
(`rotateY` −35° → 0) · 3. Objek ber-KETEBALAN melewati lensa (logo
ekstrusi/kartu kaca/tile 3D, 1 → 2,5×, blur berarah) · 4. Sapuan cahaya
(light leak §5), menutup 40–60 % frame di cut · 5. Mask reveal lubang
logo/huruf membesar · 6. Whip blur berarah (120–200 px + blur 18 px, 0,3 dtk,
arah berganti) · 7. Rack focus (lama blur mengecil, baru tajam dari depan) ·
8. Koreografi beririsan tanpa cut (§4b.2) · 9. Ganti latar di balik #1–#5.

Ditolak default: balok datar menyapu penuh, garis tipis menyapu, satu jenis
di semua cut. Wipe hanya objek bermakna berkedalaman. Transisi dibawa objek:
`opener-konsep.md` "Menu transisi yang dibawa benda". Medan warna yang MENJADI
latar berikutnya (logo tetap, berbalik warna di garis medan) bukan balok
dekoratif: boleh ≤2/video.

## 5. Light leak transisi

Bukan garis cahaya menyapu (murahan), tapi bola cahaya lembut merembes dari
tepi, bergantian kiri/kanan, di lapisan PALING ATAS di atas vignette — cahaya
di depan lensa, bukan properti dunia. Warnai sesuai aksen brand. Resep:
`techniques-kamera-transisi.md`.

## 6. Glow yang benar

Pelajaran mahal: **glow di semua judul = teks kusam dan norak**.

- Judul: putih penuh + drop shadow keterbacaan saja
  (`0 4px 28px rgba(0,0,0,.5)`), bukan glow.
- Glow disimpan untuk OBJEK produk yang memang ada di konsep: tile/kartu (rim
  border terang + inner glow naik dari bawah), mockup, ornamen, bar spektrum.
- Elemen realistis (baris app store, tombol) TANPA glow — makin realistis
  elemennya, makin salah glow-nya.
- Bloom WebGL threshold ≥ 0.5. Threshold rendah membuat latar ikut mekar dan
  seluruh frame putih (sudah pernah terjadi).

## 7. Latar Three.js

Lapisan diikat state adegan (resep: `techniques-latar.md`): nebula shader,
debu, grid lantai, ornamen 3D brand, tunnel/rush, bloom, kamera dolly + sway.
Aturan kegagalan: nebula `NormalBlending` JANGAN additive (menumpuk lewat
bloom → putih); grid fade JAUH sebelum horizon (garis bertemu = pita terang
memotong teks), opasitas 0.2–0.6; ornamen material standar + cahaya arah
(basic = flat = PPT), goyang Y sinus ±0.55 rad JANGAN putar penuh (dari
samping jadi garis), satu "hero" melintas saat transisi; tunnel partikel
PENDEK gelap-sedang ≤300 opasitas ≤0.6 (garis panjang putih membunuh kontras).

## 7b. Latar terang & pergantian latar antar adegan

Latar WebGL gelap §7 hanya satu bahasa. Contoh opener yang diterima berganti
mengikuti segmen: gelap untuk masalah → terang untuk solusi → gelap untuk
penekanan → blok warna untuk CTA. Itu CONTOH, bukan templat: terang bisa
gradien lembut dua warna palet, pastel flat dengan blob, blok warna solid,
kertas bertekstur, atau foto dengan gradasi. Resep kertas/gradien + blob:
`techniques-latar.md`.

Kapan berganti: direncanakan di style brief — mood/topik segmen berubah,
brand warna-warni menuntut ritme warna, atau aksi layar mengubahnya (toggle,
benda menutup lensa, ikon memenuhi frame). Bumper/opener satu mood boleh satu
warna, tetapi latar tetap BERGERAK (§7c). Tidak sah: latar tak pernah
dipertimbangkan (gelap karena starter gelap) dan pergantian tanpa pemicu.
Berganti di cut/ketukan, di balik wipe/benda, atau akibat aksi — tak pernah
cross-fade tanpa sebab. Adegan terang: teks ink, kantong gelap mati, vignette
0,3–0,4, bloom WebGL mati.

## 7c. Menu gerak latar — "gerak tiap detik" bukan benda melintas

Kegagalan umum: produk berbeda sama-sama berlatar batang cahaya melesat
samping — cara termurah dipilih, alasan dicari belakangan. Gerak latar dipilih
di style brief dari menu ini, berbeda dari proyek sebelumnya (tabel:
`techniques-latar.md`):

1. Bertekstur + kamera bernapas + satu gerak halus (paling tenang yang sah) ·
2. Gradien besar berpindah/berputar pelan · 3. Blob warna mengambang (drift
±60 px) · 4. Grain/tekstur kertas hidup (offset dari `t`) · 5. Sapuan cahaya
SEKALI per segmen · 6. Bentuk geometris besar berputar pelan, 2 lapis parallax
· 7. Partikel NAIK pelan · 8. Grid/pola bernapas (1.0↔1.04) · 9. Teks hantu
raksasa bergeser · 10. Foto/ilustrasi Ken Burns + parallax · 11. Aliran
horizontal — HANYA tema kecepatan/aliran, sudah dipakai dua proyek berturut →
hindari kecuali cara jelas baru · 12. Medan warna palet bergantian dipicu
benda/aksi/ketukan (brand warna-warni).

Satu bahasa per opener (dua bila latar berganti), baris "gerak latar" style
brief, terpisah dari "tanda tangan gerak" objek/teks. Berlaku juga WebGL §7
(nebula+napas=#1, debu naik=#7, tunnel=#11). Latar tak pernah diam; pergantian
warna (§7b) boleh di atas bahasa apa pun.

## 7d. Menu permukaan latar — gradien, cahaya, tekstur (jangan flat)

Kantong teks §1b bukan perintah latar flat satu warna; latar diterima kaya
(glow horizon, gradien + blob). Menu (CSS: `techniques-latar.md`): a. glow
horizon, b. duotone diagonal, c. mesh blob terang, d. spotlight + tint, e.
langit berlapis, f. tekstur + tint, g. grainy gradient. Flat satu warna hanya
"poster color-block" (beri grain) dan "flat pop berfoto" (berganti cepat,
selalu terisi objek bergerak). Latar ≥ 2 lapis, warna palet bukan hitam/putih
murni.

**Grainy gradient**: gradien jenuh lembut + butiran halus merata (cetak/
analog, dither anti-banding). Gradien DI BENTUK (lingkaran/lengkung/lubang/
kelopak/konsentris), tepi tajam isi lembut, 2–3 warna berjauhan di dasar
gelap, butiran monokrom seluruh frame, gerak tenang. Encode `-crf 10–12
-tune grain`/bitrate tinggi, periksa MP4 bukan hanya browser; kantong teks
tetap diuji. Kulit, bukan kerangka — konsep dari `opener-konsep.md`. Resep:
`techniques-latar.md`.

## 7e. Menu gaya render objek — satu keluarga per video

Satu keluarga per video, atau dua bila pergantiannya momen (flat berputar
ternyata 3D); campur tanpa alasan = aset stok. Menu (tabel:
`techniques-latar.md`): flat solid, flat + titik warna, soft 3D/clay, glossy
3D, kaca/bola bercahaya, isometrik, logam/marmer realistis, garis neon,
ilustrasi karakter flat. Objek realistis efisien sebagai gambar/video
generator dianimasikan berlapis — jangan paksa Three.js bila jauh di bawah.
Ditulis di style brief, berbeda dari proyek sebelumnya.

## 8. Tile ikon & mockup UI

**Tile ikon** SATU opsi fitur, bukan default (menu `opener-konsep.md`; jumlah
mengikuti fitur, tidak selalu tiga): rounded-square ±210px, rim aksen, inner
glow bawah, ikon stroke putih, label 1–2 kata, `back.out` stagger. Detail:
`techniques-objek-video.md`.

**Mockup UI**: bezel radius besar, layar `overflow:hidden`, isi FONT & WARNA
PRODUK ASLI — dinilai sebagai "aplikasinya". Elemen hidupnya (spektrum, angka,
sparkline) dari sumber data sama dengan latar 3D. Masuk sebagai OBJEK (dari
bawah frame, `rotateY` ±10–24°), bukan kolom layout. Animasi UI app/SaaS
(panel mekar, lencana menyusut, karusel jendela): `opener-konsep.md`.

**Kamera mengikuti interaksi UI** — UI penuh + hanya kursor bergerak =
rekaman layar diam, klik kecil tak terbaca. Bila klik penting, kamera ikut:
(1) dekati 0,3–0,5 dtk sebelum kursor tiba, zoom scale 1,4–2,2 `power2.inOut`
0,6–0,9 dtk, target sedikit di atas tengah; (2) klik terbaca — kursor berhenti
±0,2 dtk, tombol .92 → 1, sorot tipis, kamera nyaris diam; (3) ikuti hasil,
mundur/geser ke panel berubah 0,7–1 dtk tanpa melompat; (4) hanya 1–3 klik
penting per babak, adegan UI tenang boleh tanpa zoom, bolak-balik < ±1,5 dtk
pusing; (5) halus tanpa blur radial, bukan zoom hentak.

Kursor di dalam pembungkus UI supaya ikut membesar bersama tombolnya. Kode
`camTo`/`camWide`: `techniques-objek-video.md`.

## 9. Ketikan & angka hidup (deterministik)

Ketikan hanya untuk teks yang memang diketik di dunia konsep (pesan,
perintah, pencarian yang jadi inti produk) — bukan kotak input di setiap
opener. Semua digerakkan dari `t` timeline, bukan timer: ketikan men-slice
string per tween, counter `f(t) = base + (t - tStart)` diformat di render
loop, sparkline/spektrum jumlah sinus berbeda frekuensi atas `t` — murah,
organik, reproducible. Kode: `techniques-objek-video.md`.

## 9b. Video sebagai layer footage

Klip video menjadi layer footage: dipotong, di-mask, di-grade, dianimasikan
bersama elemen lain. Semua starter membawa `clip()` pengikat jam timeline.

- **Kapan**: gerak nyata sebagai bukti (rekaman layar, pemakaian, proses,
  suasana), satu momen 3–8 dtk — bukan pengganti motion design; teks/angka/
  anotasi/transisi tetap dianimasikan di atas/sekitar klip. Gambar cukup →
  gambar.
- **Sumber** ditanyakan ke user seperti foto: file user prioritas; generate
  hanya bila disetujui + biaya dicek (gambar dulu, lalu image-to-video paling
  konsisten); stok berlisensi. Konteks faktual: klip generate dilabeli
  "ilustrasi/rekonstruksi", wajah orang nyata tidak di-generate.
- **Pola**: animasikan PEMBUNGKUS, bukan `<video>`-nya — dalam perangkat,
  wadah/kartu/huruf raksasa, belahan layar, atau layar penuh ber-grade +
  vignette + teks kantong kontras (§1b); sembunyikan di luar rentang klip.
- **Jaga-jaga**: ≤2–3 klip bersamaan; ekspor lebih lambat (menunggu decoder);
  periksa `snap.mjs` di detik berklip. Deliverable `index.html` + `assets/` —
  sebutkan ke user.

Format, ffmpeg, API `clip()`, dan sinkronisasi: `techniques-objek-video.md`.

## 10. Jebakan

| Gejala | Sebab | Obat |
|---|---|---|
| Seluruh frame putih menyala | bloom threshold rendah + additive layers | threshold ≥.5; latar NormalBlending |
| Elemen muncul mendahului animasinya | selector spesifik mengalahkan `opacity:0` awal | opacity jangan di selector spesifik; GSAP beri nilai akhir |
| Edit JS "tidak ngefek" | cache module browser | server `Cache-Control: no-store` |
| Ornamen 3D jadi garis putih | benda pipih diputar penuh sumbu Y | goyangan sinus, bukan rotasi penuh |
| Ekor blur terpotong kotak | filter region default 110% | x/y -70%, width/height 240% |
| Teks "gelap/kusam" | tumpukan glow menghisap kontras | hapus glow judul, putih penuh |
| Pita terang memotong teks di horizon | garis grid menumpuk di titik temu | fade grid sebelum horizon |
| Scrub menghasilkan gambar beda-beda | ada random/akumulasi di render | lihat daftar larangan determinisme |
| Teks patah/selebar salah saat split | split sebelum font termuat | tunggu `document.fonts.ready` |
| Huruf/pill "flash" sebelum animasi masuk | `autoAlpha:1` lalu `fromTo` mulai beberapa frame kemudian | state awal `.ch`, `.hl-t`, tanda baca = `opacity:0` DI CSS, bukan hanya pembungkus |
| Kartu/teks bergetar lebarnya saat angka berjalan | digit proporsional | `tabular-nums` + `min-width` pada elemen angka |
| Screenshot scrub tertinggal/tidak sinkron | GSAP lazy di tick berikut, kanvas menunggu rAF ter-throttle | `OPENER.seek(t)` = pause + time(t) + ticker.tick() + render(t) |

## Detail Files

- `references/techniques-tipografi.md` — §1 tabel penekanan, CSS/markup/JS
  tipografi, §2 kode motion blur. Buka saat menulis tipografi/blur.
- `references/techniques-kamera-transisi.md` — §3 `camThrough`, §3b rig shot,
  §4 pan 3D, §4b object wipe, §4c tabel transisi, §5 light leak. Buka saat
  menulis kamera/transisi.
- `references/techniques-latar.md` — §7 Three.js, §7b latar terang, §7c/§7d/
  §7e tabel menu + grainy gradient. Buka saat membangun latar/gaya render.
- `references/techniques-objek-video.md` — §8 tile + kamera UI, §9
  ketikan/angka, §9b format/ffmpeg/API `clip()`. Buka saat membangun tile,
  mockup, atau memasang klip.
