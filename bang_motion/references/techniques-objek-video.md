# Teknik — detail objek, UI & video

Detail resep untuk `techniques.md` §8 (tile ikon, mockup UI, kamera
interaksi UI), §9 (ketikan & angka deterministik), dan §9b (video sebagai
layer footage). Aturan ringkas ada di dokumen utama; file ini dibuka saat
membangun elemennya. Angka adalah titik awal yang terbukti enak, bukan hukum.

## §8 Tile ikon — spesifikasi

Rounded-square ±210px, rim border aksen terang 2px, inner glow naik dari
bawah (radial di 50% 115%), ikon stroke putih 3.5–4.5 + `drop-shadow`,
label 1–2 kata di bawah. Masuk `back.out(1.9)` stagger 0.15.

## §8 Kamera mengikuti interaksi UI — kode

```js
/* ui = pembungkus seluruh UI + kursor (position:relative; transform-origin:0 0), berada di dalam
   frame ber-overflow:hidden. target = elemen di dalam ui (ui sebagai offsetParent). */
const camTo=(ui,target,at,{s=1.8,dur=.8,fy=.45}={})=>{
  const W=ui.offsetWidth,H=ui.offsetHeight;
  const cx=target.offsetLeft+target.offsetWidth/2, cy=target.offsetTop+target.offsetHeight/2;
  tl.to(ui,{x:W/2-cx*s,y:H*fy-cy*s,scale:s,duration:dur,ease:'power2.inOut'},at);};
const camWide=(ui,at,dur=.9)=>tl.to(ui,{x:0,y:0,scale:1,duration:dur,ease:'power2.inOut'},at);
/* pola: camTo(ui,btn,T-.5) → klik di T → camWide(ui,T+.6) atau camTo(ui,panelBaru,T+.6,{s:1.3}) */
```

Kursor berada DI DALAM `ui` supaya ikut membesar bersama tombolnya. Target
yang bersarang dalam elemen ber-posisi lain: hitung posisinya dengan
menjumlahkan `offsetLeft/Top` sampai `ui`.

## §9 Ketikan & angka hidup (deterministik)

- Ketikan: `tl.fromTo(o,{i:0},{i:n, ease:'none', onUpdate: el.textContent =
  str.slice(0, Math.round(o.i))})` — BUKAN setInterval.
- Uptime/counter: `f(t) = base + (t - tStart)`, format di render loop.
  Elemen angka diberi `font-variant-numeric:tabular-nums` + `min-width`
  supaya lebarnya tidak bergetar saat digit berjalan.
- Sparkline/spektrum: jumlah sinus berbeda frekuensi atas `t` — murah,
  terlihat organik, dan reproducible.

## §9b Video sebagai layer footage — detail

Semua starter sudah membawa helper `clip()`.

Generate lewat MCP Higgsfield bila disetujui (klip jauh lebih mahal daripada
gambar; cek biaya dulu).

**Format**

- MP4 H.264 (`yuv420p`, `+faststart`) atau WebM VP9; tanpa suara (musik/VO
  tetap trek terpisah); 720p–1080p; potong ke bagian yang dipakai supaya
  ringan.

```bash
ffmpeg -i sumber.mov -ss 2 -t 6 -vf "scale=1920:-2" -c:v libx264 -pix_fmt yuv420p -crf 20 -movflags +faststart -an assets/klip.mp4
```

- Deliverable menjadi `index.html` + folder `assets/` berisi klip; sebutkan
  itu ke user.

**Pola pemakaian** (animasikan PEMBUNGKUS, bukan `<video>`-nya)

- Di dalam perangkat: layar laptop/ponsel di opener SaaS; kamera menembus
  ke layar.
- Di dalam wadah: kartu foto, bingkai membulat, lingkaran, huruf raksasa
  (`clip-path`/mask).
- Belahan layar: video di satu sisi, klaim/angka di sisi lain.
- Layar penuh dengan lapisan di atasnya: grade/tint palet (`filter` atau
  lapisan `mix-blend-mode`), vignette, teks di kantong kontras
  (`techniques.md` §1b).
- Waktu: potong `in/out`, `rate` untuk slow/fast motion, `hold` untuk
  freeze frame akhir.
- Transisi masuk/keluar sama seperti elemen lain (wipe benda, kartu
  membesar, match cut).

**API helper** (ada di semua starter, setelah baris `window.OPENER=`)

```html
<div class="clipbox" id="box1"><video id="v1" src="assets/klip.mp4" muted playsinline preload="auto"></video></div>
```
```js
clip($('#v1'), {at:4, in:1.5, out:6, rate:1, hold:false});  // at = detik timeline; in/out = potongan sumber
tl.set('#box1', {autoAlpha:1}, 4);                             // tampilkan pembungkus saat klip mulai
tl.fromTo('#box1', {scale:.8}, {scale:1, duration:1, ease:'power3.out', immediateRender:false}, 4);
```

- Isi video mengikuti jam timeline: saat diputar disinkronkan (koreksi bila
  selisih > 0,2 dtk), saat scrub/pause di-seek tepat. Jangan pakai atribut
  `autoplay`/`loop` dan jangan memanggil `play()` sendiri.
- `OPENER.seekFrame(t)` men-seek timeline DAN menunggu frame klip siap;
  `snap.mjs` dan `export-frames.mjs` memakainya otomatis, dan menunggu
  `OPENER.clipsReady()` sebelum mulai.
- Sembunyikan pembungkus di luar rentang klip (`autoAlpha`) — di luar
  rentang, video dijeda.

Klip besar yang tak terlihat tetap di-decode. Selisih ±1 frame saat diputar
real-time wajar; ekspor tetap presisi frame.
