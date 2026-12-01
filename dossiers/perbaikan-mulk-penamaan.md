# Perbaikan Penamaan Skema Al-Mulk (QS 67) — 2026-11-30

## Masalah yang ditemukan

Ketidakselarasan penamaan di Prototipe Geometri Al-Qur'an (slug
`prototipe-geometri-al-qur-an`, berkas
`~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html`,
model `mulk`, baris 1326 — satu-satunya baris yang diubah):

- **Yang ditampilkan** prototipe sudah benar: hipotesis **6 bagian Heavenly
  Order** — A 1–4, B 5–15, C 16–22, C′ 23–24, B′ 25–27, A′ 28–30 — tanpa
  segmen D. Judul model, `source`, tombol `btnMulk`, dan catatan segmen A
  ("A dibatasi 1–4, bukan 1–5") dan C ("ayat 22 penutup C 16–22, bukan awal
  C′ — koreksi atas versi 7 bagian sebelumnya") sudah konsisten dengan
  skema ini.
- **Yang tidak konsisten** adalah `modelNote` model Mulk: dua keputusan
  validasi 2026-11-30 di dalamnya masih berbicara seolah-olah skema yang
  berlaku adalah skema lama, tanpa kualifikasi — "pada batas B|C 11|12
  (antara segmen B 6–11 dan C 12–15)", "pusat lab tetap D 16–21",
  "C′ lab (22–24)", pasangan C↔C′ (12–15 ↔ 22–24) dan B↔B′ (6–11 ↔
  25–28). Dalam skema HO 6 bagian yang ditampilkan, 11|12 bukan batas
  B|C (melainkan jeda internal di dalam B 5–15), tidak ada segmen D, dan
  C′ adalah 23–24 — jadi label-label itu menyesatkan bila dibaca sebagai
  keterangan atas skema yang ditampilkan.

## Asal label "skema lab 7 segmen"

Label itu **bukan** AyahGuide dan **bukan** Basaere — label itu adalah
**skema lab lama, susunan internal Lab sendiri sebelum diganti Heavenly
Order**, yang terdokumentasi di
`hidden_files/dossier-geometri-yusuf-mulk.md` §3 (tabel pemetaan DRAF
awal) dan dikonfirmasi sebagai skema yang berbeda dari HO di dossier
yang sama §5:

| Skema lab lama (7 segmen, internal Lab, tidak lagi ditampilkan) |
|---|
| A 1–5, B 6–11, C 12–15, **D 16–21 (poros)**, C′ 22–24, B′ 25–28, A′ 29–30 |

Skema yang ditampilkan sekarang (HO 6 bagian) menggantikannya; dossier
sudah mencatat bahwa HO "memakai 6 segmen A-B-C-C′-B′-A′, bukan 7" dan
bahwa dukungan HO justru menolak pemotongan DRAF lama di poros/C′ (ayat
22 masuk poros, bukan C′). Kedua keputusan validasi 2026-11-30 itu
ditulis ketika label-label skema lama masih dipakai, dan teksnya
terbawa apa adanya ke `modelNote` saat model diganti ke HO.

Dua pembagian lain yang kebetulan berbagi rentang 1–5 / 6–11 / 12–15
**tidak** disentuh karena itu rentang milik skema mereka sendiri yang
sudah teratribusi dengan benar: peta 5 poros Basaere (1–5 / 6–11 /
12–15 / 16–22 / 23–30) dan skema AyahGuide (A 1–5, B 6–11, C 12,
D 15–21, C′ 22, B′ 23–27, A′ 28–30).

## Yang diubah (hanya `modelNote` Mulk, ID/EN/AR — 21 penggantian)

1. **Paragraf pembuka "PENYELARASAN PENAMAAN (2026-11-30)"** ditambahkan
   di awal `modelNote` dalam tiga bahasa. Isinya: yang ditampilkan adalah
   hipotesis 6 bagian HO (rentang lengkap, tanpa D); label "skema lab
   7 segmen" pada dua keputusan di bawah merujuk pada skema lab lama
   (rentang lengkap di atas); kedua skema dicatat sebagai **dua skema
   yang berbeda**; skema lama tidak lagi ditampilkan sebagai model, tetapi
   kedua keputusan dipertahankan apa adanya sebagai arsip keputusan —
   bukti level ayatnya (penanda kontras aḍdād pada jeda 11|12; ayat 22
   sebagai perumpamaan atas ayat 21) tidak bergantung pada skema,
   sedangkan label segmen dan pasangan cerminnya merujuk pada skema lama;
   skema lama adalah satu dari tiga skema populer bersaing yang disebut
   di catatan itu (bersama hipotesis 6 bagian ini dan AyahGuide); dan
   catatan segmen C sudah menyatakan hal yang sama.
2. **Kualifikasi sebaris di dalam kedua keputusan** (ID/EN/AR):
   - "pada batas B|C 11|12 (antara segmen B 6–11 dan C 12–15)" →
     "… menurut skema lab lama 7 segmen".
   - "Pasangan cermin C↔C′ … dan B↔B′ … tetap DRAF" → "Pasangan cermin
     skema lab lama 7 segmen — … — tetap DRAF".
   - "pusat lab tetap D 16–21 (DRAF)" → "pusat lab (skema lama
     7 segmen) tetap D 16–21 (DRAF)".
   - "C′ lab (22–24) harus ditulis ulang … / TIDAK ditulis ulang …" →
     "C′ skema lab lama (22–24) …".
   - "yang bertentangan dengan skema lab di semua batas" (tentang
     AyahGuide) → "yang bertentangan dengan hipotesis 6 bagian yang
     ditampilkan di sini di semua batas" — frasa "skema lab" di kalimat
     itu memang merujuk pada skema yang ditampilkan (AyahGuide berbagi
     A 1–5 dan B 6–11 dengan skema lama, jadi "di semua batas" hanya
     benar bila acuannya skema HO yang ditampilkan).

## Yang TIDAK diubah (aturan keras dipatuhi)

- **Status:** model Mulk tetap DRAF 0/6 (`mapStatus: "draft"`,
  `pivotIndex: -1`); pusat tetap DIPERSELISIHKAN/DISPUTED dengan empat
  kandidat tercatat (Heavenly Order tanpa D; AyahGuide ring D 15–21;
  QuranReflect 22; AyahGuide waves 12 "quiet center"); batas K2 §9 dan
  keputusan K4/K6 tetap berlaku; tidak ada klaim pusat yang dinaikkan.
- **Rentang segmen, pasangan cermin, dan klaim:** tidak satu pun diubah.
  Segmen yang ditampilkan tetap A 1–4, B 5–15, C 16–22, C′ 23–24,
  B′ 25–27, A′ 28–30. Teks Arab (Tanzil v1.1) dan terjemahan tidak
  disentuh; ID/EN/AR + RTL dipertahankan.
- **Model lain:** tidak disentuh. Di luar blok `mulk`, berkas identik
  byte-per-byte dengan sebelum edit (diverifikasi dengan `diff` terhadap
  cadangan `/tmp/index_mulk_backup.html` — hanya baris 1326 yang
  berubah, yaitu baris `modelNote` Mulk).
- **Tidak ada penghapusan diam-diam:** skema lab lama tidak dihapus —
  ia dicatat eksplisit dengan rentang lengkapnya sebagai skema yang
  berbeda, dan kedua keputusan yang ditulis atasnya dipertahankan
  verbatim kecuali kualifikasi penamaannya.

## Verifikasi

- `diff` cadangan vs hasil edit: hanya 1 baris berubah (baris 1326,
  `modelNote` Mulk); bagian `mulk` di luar `modelNote` (judul, `source`,
  `mapStatus`, `pivotIndex`, keenam segmen + catatan segmen + teks Arab)
  identik; seluruh berkas di luar blok `mulk` identik.
- Hitungan status/rentang sebelum vs sesudah edit identik: DRAF 0/6 ×5,
  DRAFT 0/6 ×5, مسودة 0/6 ×5; keenam `ref` 67:1–4 … 67:28–30 masing-masing
  ×1; DIPERSELISIHKAN ×11; DISPUTED ×12.
- Pemeriksaan ulang hasil edit: semua kemunculan "skema lab" di blok
  Mulk kini berkualifikasi "lama" (ID ×6, EN "old lab scheme", AR
  "مخطط المختبر القديم" ×6); tidak ada lagi "C′ lab (22–24)" atau
  "pusat lab tetap D" tanpa kualifikasi.
- `node --check` pada blok `<script>` yang diekstrak dari `index.html`
  hasil edit: **lolos** (Node v24.22.1). Fragmen Arab yang disentuh
  diperiksa ulang dan identik dengan sebelum edit.

## Catatan terbuka (bukan bagian tugas ini)

- Konsekuensi kondisional di keputusan pusat ("BILA pengguna kelak
  memilih 16–22 … C′ skema lab lama (22–24) harus ditulis ulang menjadi
  23–24 … dan sengketa pusat berkurang dari 4 menjadi 3 kandidat") tetap
  tercatat apa adanya; itu keputusan pengguna (K2), bukan tim — tidak
  dieksekusi di sini.
- Kalimat lama "Sebelumnya batas yang didukung klasik hanyalah 15|16"
  dibiarkan karena 15|16 adalah batas pada kedua skema (lama C|D,
  HO B|C), jadi tidak menyesatkan.
