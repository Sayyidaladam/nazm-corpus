# Validasi Otomatis Gelombang 10 — Tim F: Payload Terjemahan 33 Model Islahi Gelombang 9 + Daftar Koreksi 2 Model

**Tanggal:** 2026-12-02 · **Status: proposal-only** (tidak ada edit prototipe, tanpa push GitHub, tanpa email, tanpa Agent37, tanpa butir §9A — penomoran di tangan koordinator sintesis).
**Workspace:** `~/workspace/goals/qur-an-corpus-lab/hidden_files/`
**Baseline:** hero 200, hijau 135, DRAF 63, §9A terakhir 222.
**Tugas:** isi `trans` 33 model Islahi Gelombang 9 yang kosong + daftar koreksi 2 model Gelombang 9 yang sudah terisi (`maarijIslahi`, `alaIslahi`).

## §0. Ringkasan eksekutif

- **33/33 model terisi penuh: 301 segmen, 3.176 ayat** — 0 segmen tidak terisi (§7).
- **Koreksi aritmetik terhadap brief (penting, lihat §1):** angka "310 segmen / 3.239 ayat" di brief adalah total **35 model** Gelombang 9 (§0 sintesis Gelombang 9), bukan 33 model. 33 model Tim F = **301 segmen / 3.176 ayat**; ditambah `maarijIslahi` (4 segmen / 44 ayat) + `alaIslahi` (5 segmen / 19 ayat) = **310 / 3.239** — cocok persis dengan §0 Gelombang 9. Tidak ada segmen yang hilang; jumlah per model di brief (6, 28, 12, …) bila dijumlahkan sendiri = 301.
- **Acuan (SHA terverifikasi, §2 laporan Tim A):** ID Kemenag 2019 `terjemahan-kemenag2019-per-ayat.txt` SHA-256 `a580c35ae8196a765e50ce634b7da2ef017955cc511bcdb735b6e8132c643f7a`; EN Saheeh `terjemahan-saheeh-per-ayat.txt` SHA-256 `84ba3ca605427b0c40b4d6238f81a227ee712dc0f3b8a8e88626bcca7f41a8f0`; masing-masing 6.236 ayat, urutan Tanzil.
- **Normalisasi: 9 instans** — semuanya artefak berkas Tanzil en.sahih yang diizinkan (§3): `Allah 's` → `Allah's` ×8, `al- Masjid` → `al-Masjid` ×1. Kelas ketiga (spasi hilang sebelum kutip buka) = **0 instans** di seluruh berkas EN (pindaian 6.236 baris).
- **Daftar koreksi: 18/18 pasangan segmen-bahasa menyimpang** dari acuan verbatim — `maarijIslahi` 8/8, `alaIslahi` 10/10 (§5–§6). Tidak satu pun segmen live yang identik dengan acuan. Temuan terbesar: live `maarijIslahi` 70:19–35 (ID) **menghilangkan isi 70:29–31** (penjagaan kemaluan, pengecualian istri/hamba sahaya, "tidak tercela", pelampau batas).
- **Silang rentang: NIHIL selisih** — rentang live = inventaris koordinator = tabel master §2 Gelombang 9 untuk ke-33 model; dipakai rentang live.
- **Verifikasi (§4):** round-trip per surah 33/33 lolos; byte-identitas 33/33 (baris berubah hanya trans + modelNote); `node --check` lolos; evaluasi Node atas 301 segmen sama persis dengan teks yang dimaksud.
- **Tidak dilakukan (sesuai tugas):** edit prototipe, push GitHub, email, Agent37, butir §9A, cacat tombol UI Islahi (§9A 142), kerja main chat / portal geometryqu.

## §1. Koreksi aritmetik: 310 vs 301 segmen

Brief menulis "Total 310 segmen" dan "segmen terisi 310 (33 model)" serta "total ayat tercakup = 3.239". Penjumlahan jumlah per model yang tercantum di brief itu sendiri menghasilkan **301**, bukan 310:

6+28+12+20+16+12+13+7+15+16+3+9+12+12+5+9+7+5+5+8+7+6+8+7+7+12+6+7+3+5+3+6+4 = **301**.

Angka 310 / 3.239 adalah total **35 model** Gelombang 9 (§0 sintesis: "310 segmen, 3.239 ayat"). Selisihnya tepat 2 model yang sudah terisi dan menjadi objek daftar koreksi ronde ini:

| Model | Segmen | Ayat |
|---|---|---|
| 33 model Tim F (payload) | 301 | 3.176 |
| `maarijIslahi` (sudah terisi — daftar koreksi) | 4 | 44 |
| `alaIslahi` (sudah terisi — daftar koreksi) | 5 | 19 |
| **Total 35 model Gelombang 9** | **310** | **3.239** |

Jadi: **301/301 segmen target terisi (33/33 model)** dan total 35 model = 310/3.239 cocok dengan §0 Gelombang 9. Tidak ada segmen target yang terlewat; ekspektasi "33/33 terisi" tercapai.

## §2. Tabel per model — segmen terisi, acuan, normalisasi, berkas payload

Acuan semua model: ID Kemenag 2019 (SHA `a580c35a…43f7a`) + EN Saheeh International, Tanzil en.sahih (SHA `84ba3ca6…f41a8f0`). `trans.ar` tetap `""` di semua segmen. Sitasi mengikuti konvensi live: `"…" (A–B)` untuk rentang, `"…" (A)` untuk ayat tunggal (mis. `13:1–1` → `(1)`, `8:19` → `(19)`).

| §9A | Kunci | QS | Segmen terisi | Ayat | Normalisasi | Berkas payload |
|---|---|---|---|---|---|---|
| 188 | `baqarahIslahi` | 2 | 6/6 | 286 | 3 instans (§3) | `payload-w10-trans-baqarahIslahi.txt` |
| 189 | `anamIslahi` | 6 | 28/28 | 165 | — | `payload-w10-trans-anamIslahi.txt` |
| 190 | `arafIslahi` | 7 | 12/12 | 206 | 1 instans (§3) | `payload-w10-trans-arafIslahi.txt` |
| 191 | `anfalIslahi` | 8 | 20/20 | 75 | 1 instans (§3) | `payload-w10-trans-anfalIslahi.txt` |
| 192 | `yunusIslahi` | 10 | 16/16 | 109 | — | `payload-w10-trans-yunusIslahi.txt` |
| 193 | `hudIslahi` | 11 | 12/12 | 123 | 2 instans (§3) | `payload-w10-trans-hudIslahi.txt` |
| 194 | `radIslahi` | 13 | 13/13 | 43 | — | `payload-w10-trans-radIslahi.txt` |
| 195 | `ibrahimIslahi` | 14 | 7/7 | 52 | — | `payload-w10-trans-ibrahimIslahi.txt` |
| 196 | `nahlIslahi` | 16 | 15/15 | 128 | — | `payload-w10-trans-nahlIslahi.txt` |
| 197 | `israIslahi` | 17 | 16/16 | 111 | — | `payload-w10-trans-israIslahi.txt` |
| 198 | `tahaIslahi` | 20 | 3/3 | 135 | — | `payload-w10-trans-tahaIslahi.txt` |
| 199 | `anbiyaIslahi` | 21 | 9/9 | 112 | — | `payload-w10-trans-anbiyaIslahi.txt` |
| 200 | `hajjIslahi` | 22 | 12/12 | 78 | — | `payload-w10-trans-hajjIslahi.txt` |
| 201 | `nurIslahi` | 24 | 12/12 | 64 | 1 instans (§3) | `payload-w10-trans-nurIslahi.txt` |
| 202 | `furqanIslahi` | 25 | 5/5 | 77 | — | `payload-w10-trans-furqanIslahi.txt` |
| 203 | `shuaraIslahi` | 26 | 9/9 | 227 | — | `payload-w10-trans-shuaraIslahi.txt` |
| 204 | `namlIslahi` | 27 | 7/7 | 93 | — | `payload-w10-trans-namlIslahi.txt` |
| 205 | `rumIslahi` | 30 | 5/5 | 60 | 1 instans (§3) | `payload-w10-trans-rumIslahi.txt` |
| 206 | `luqmanIslahi` | 31 | 5/5 | 34 | — | `payload-w10-trans-luqmanIslahi.txt` |
| 207 | `fatirIslahi` | 35 | 8/8 | 45 | — | `payload-w10-trans-fatirIslahi.txt` |
| 208 | `yasinIslahi` | 36 | 7/7 | 83 | — | `payload-w10-trans-yasinIslahi.txt` |
| 209 | `saffatIslahi` | 37 | 6/6 | 182 | — | `payload-w10-trans-saffatIslahi.txt` |
| 210 | `sadIslahi` | 38 | 8/8 | 88 | — | `payload-w10-trans-sadIslahi.txt` |
| 211 | `zumarIslahi` | 39 | 7/7 | 75 | — | `payload-w10-trans-zumarIslahi.txt` |
| 212 | `ghafirIslahi` | 40 | 7/7 | 85 | — | `payload-w10-trans-ghafirIslahi.txt` |
| 213 | `fussilatIslahi` | 41 | 12/12 | 54 | — | `payload-w10-trans-fussilatIslahi.txt` |
| 214 | `shuraIslahi` | 42 | 6/6 | 53 | — | `payload-w10-trans-shuraIslahi.txt` |
| 215 | `qafIslahi` | 50 | 7/7 | 45 | — | `payload-w10-trans-qafIslahi.txt` |
| 216 | `turIslahi` | 52 | 3/3 | 49 | — | `payload-w10-trans-turIslahi.txt` |
| 217 | `najmIslahi` | 53 | 5/5 | 62 | — | `payload-w10-trans-najmIslahi.txt` |
| 218 | `qamarIslahi` | 54 | 3/3 | 55 | — | `payload-w10-trans-qamarIslahi.txt` |
| 219 | `waqiahIslahi` | 56 | 6/6 | 96 | — | `payload-w10-trans-waqiahIslahi.txt` |
| 222 | `ghashiyahIslahi` | 88 | 4/4 | 26 | — | `payload-w10-trans-ghashiyahIslahi.txt` |

**Jumlah: 301/301 segmen terisi, 3.176 ayat, 9 instans normalisasi, 33 berkas payload.**

Kalimat terjemahan di `modelNote` diganti di **3 locale** pada ke-33 model (kalimat lama per tim — Tim A: "TERJEMAHAN: KOSONG — …"; Tim B: "Terjemahan masih kosong: …"; Tim C: "TERJEMAHAN: kosong — …"; Tim D id/en: "TERJEMAHAN: masih kosong — …", ar: "الترجمة ما زالت فارغة: …" — semuanya diganti dengan kalimat baru di bawah, sisanya byte-identik):

- ID: "TERJEMAHAN: diiris verbatim per-ayat dari terjemahan Kemenag 2019 (PDF resmi Pustaka Lajnah, LPMQ) dan Saheeh International (Tanzil en.sahih) — terverifikasi terhadap acuan per-ayat Gelombang 10[; normalisasi N instans artefak berkas Tanzil en.sahih]."
- EN: "TRANSLATION: sliced verbatim per verse from the Kemenag 2019 translation (official Pustaka Lajnah PDF, LPMQ) and Saheeh International (Tanzil en.sahih) — verified against the Wave 10 per-verse references[; normalisation of N Tanzil en.sahih file artefacts]."
- AR: "الترجمة: مقتطعة حرفيًا آيةً آيةً من ترجمة Kemenag 2019 (ملف PDF الرسمي من Pustaka Lajnah، LPMQ) وSaheeh International (Tanzil en.sahih) — وقد تحقّق منها مقابل مراجع الآيات في الموجة 10[؛ مع تطبيع N مواضع من شوائب ملف Tanzil en.sahih]." (rumusan AR sama dengan yang dipakai Tim E untuk konsistensi antar-tim.)

## §3. Normalisasi — 9 instans (hanya 3 artefak yang diizinkan)

Setiap instans dicatat di bawah dengan ref ayat. Tidak ada normalisasi lain yang diterapkan; teks ID dipakai verbatim tanpa normalisasi apa pun.

### 3.1 `Allah 's` → `Allah's` — 8 instans (pindaian berkas EN: 10× se-korpus; 2 sisanya di luar 33 model ini: 5:21 — wilayah Tim E; 9:103 — QS 9 bukan Gelombang 9)

| # | Ayat | Segmen payload |
|---|---|---|
|  | 2:104 | baqarahIslahi 2:40–121 |
|  | 2:274 | baqarahIslahi 2:243–283 |
|  | 7:73 | arafIslahi 7:59–93 |
|  | 8:67 | anfalIslahi 8:67–69 |
|  | 11:64 | hudIslahi 11:61–68 |
|  | 11:83 | hudIslahi 11:69–83 |
|  | 24:53 | nurIslahi 24:47–54 |
|  | 30:56 | rumIslahi 30:46–60 |

### 3.2 `al- Masjid` → `al-Masjid` — 1 instans (pindaian berkas EN: hanya 1× se-korpus)

| Ayat | Segmen payload |
|---|---|
| 2:149 | baqarahIslahi 2:122–162 |

### 3.3 Spasi hilang sebelum tanda kutip buka — 0 instans

Pola `huruf"HurufKapital` dipindai di seluruh 6.236 baris berkas EN: **0 cocok**. Catatan: 2:131 yang disebut laporan Tim A (§4.3) sebagai contoh kuirk ini — `'he said"I'` — ternyata di berkas acuan durable sudah tertulis dengan spasi (`he said "I have submitted…"`); tidak ada yang perlu dinormalisasi. Model yang memuat normalisasi: `baqarahIslahi` (3), `hudIslahi` (2), `arafIslahi` (1), `anfalIslahi` (1), `nurIslahi` (1), `rumIslahi` (1). 27 model lainnya: 0 instans — kalimat modelNote-nya tanpa klausa normalisasi.

## §4. Verifikasi

Perintah exit-code-safe (grep/diff exit 1 pada nol cocok adalah verifikasi yang BERHASIL; dinilai dari hitungan/output).

### 4.1 Round-trip per surah — 33/33 LOLOS

Untuk tiap model: gabungan teks per-ayat acuan untuk semua segmen (tanpa kutip/sitasi) sama persis dengan ayat acuan surah itu — partisi tanpa kehilangan, kontigu dari ayat 1 s.d. ayat terakhir surah. Diperiksa dua arah: (a) tiap segmen payload (sesudah lepas kutip kurva + sitasi, dan sesudah normalisasi EN) == gabungan ayat acuan rentangnya; (b) gabungan seluruh segmen model == seluruh ayat acuan surah (ID mentah; EN ternormalisasi). Semua 301 segmen lolos di kedua bahasa; total ayat 3.176.

### 4.2 Byte-identitas payload vs blok live — 33/33 LOLOS

Diff baris-per-baris payload vs blok live: baris yang berubah **hanya** baris segmen (`trans:{…}`) dan 1 baris `modelNote:` per model — tepat `nSeg + 1` baris berubah per model (mis. baqarahIslahi 7 = 6 trans + 1 modelNote; anamIslahi 29 = 28 + 1). Tidak ada perubahan lain di blok mana pun. Setiap berkas payload berisi blok model utuh saja (pola `payload-prototipe-alaIslahi-2026-12-02.txt`), berakhir `},`.

### 4.3 `node --check` + evaluasi Node — LOLOS

Ke-33 blok payload digabung ke satu literal objek JS dan diperiksa: `node --check` lolos; evaluasi Node atas **301 segmen** menghasilkan nilai `trans.id`/`trans.en` yang sama persis (string-per-string) dengan teks yang dimaksud skrip Python — tidak ada galat escaping JS (tanda kutip lurus di dalam teks di-escape `"` mengikuti konvensi live; kutip kurva dipakai literal). Catatan perbaikan selama kerja: draf pertama payload tertulis dengan koma ganda di akhir blok (`},,`) karena skrip menambahkan `,` ke blok yang sudah berakhir `},`; diperbaiki (blok ditulis apa adanya + baris baru) dan diverifikasi ulang — berkas final berakhir `},` seperti contoh alaIslahi.

### 4.4 Silang rentang live vs inventaris vs §2 — NIHIL selisih

Rentang tiap segmen dibaca dari blok live model itu sendiri, lalu dicocokkan dengan `w10-inventaris-trans-target.json` dan tabel master §2 sintesis Gelombang 9: **0 selisih pada ke-33 model** — dipakai rentang live. Perhatian notasi: live menulis ayat tunggal sebagai rentang (`13:1–1`, `13:17–17`, `13:26–26`, `8:19` ditulis `8:19`) — sama dengan inventaris; sitasi trans memakai bentuk tunggal `(1)`, `(17)`, `(26)`, `(19)` mengikuti konvensi live (41 sitasi tunggal se-prototipe).

### 4.5 Yang TIDAK dipakai sebagai acuan (sesuai brief)

Model live se-surah (`baqarah`, `anfal`, `rad`, `nur`, `qaf`, `sad`, `tur`, `najm`, `qamar`, `waqiah`, `ghashiyah`) TIDAK dipakai — isinya ringkasan, bukan terjemahan; pengirisan murni dari berkas acuan per-ayat. Dossier korpus utama QS 2 TIDAK dipakai (bacaan Bimas, §4.2 laporan Tim A). Quran.com resource 33 / Tanzil id.indonesian, Quran.com resource 20, Bimas, dan string live TIDAK dipakai sebagai acuan terjemahan.

## §5. Daftar koreksi — `maarijIslahi` (QS 70, §9A 220)

Model Gelombang 9 yang SUDAH terisi trans di live (diiris dari model linear DRAF `maarij` — rentang identik). Dibandingkan tiap segmen terisi vs acuan verbatim (ID Kemenag 2019, EN Saheeh ternormalisasi — di QS 70 tidak ada instans normalisasi, jadi acuan mentah = acuan ternormalisasi). **8/8 pasangan segmen-bahasa menyimpang; 0 cocok persis.** Rasio kata = difflib kata (autojunk=False); rasio isi = kata sesudah buang semua tanda baca + huruf kecil (metode §6 laporan Tim A). Koreksi live itu sendiri adalah usulan §9A terpisah di sintesis — blok live TIDAK diubah di sini.

### 5.A — 70:1–7 (ID)

- **Rasio kata:** 0.585 · **Rasio isi:** 0.756 · **Klasifikasi:** kata/frasa berbeda, kata hilang di live, kata tambah di live
- **LIVE:** Seorang penanya meminta — dengan nada mengejek — azab yang pasti terjadi, azab bagi orang-orang kafir yang tidak dapat ditolak oleh siapa pun; azab itu dari Allah, Pemilik tempat-tempat naik. Para malaikat dan Ruh naik kepada-Nya dalam sehari yang kadarnya lima puluh ribu tahun. Maka bersabarlah dengan kesabaran yang baik. Sesungguhnya mereka memandang (azab) itu jauh, sedangkan Kami memandangnya dekat.
- **ACUAN:** Seseorang (dengan nada mengejek) meminta (didatangkan) azab yang pasti akan terjadi bagi orang-orang kafir. Tidak seorang pun yang dapat menolaknya (azab) dari Allah, Pemilik tempat-tempat (untuk) naik. Para malaikat dan Rūḥ (Jibril) naik (menghadap) kepada-Nya dalam sehari yang kadarnya lima puluh ribu tahun. Maka, bersabarlah dengan kesabaran yang baik. Sesungguhnya mereka memandangnya (siksaan itu) jauh (mustahil terjadi), sedangkan Kami memandangnya dekat (pasti terjadi).
- **Fragmen berbeda (live vs acuan):**
  - [replace] live: “Seorang penanya” ‖ acuan: “Seseorang (dengan nada mengejek)”
  - [replace] live: “— dengan nada mengejek —” ‖ acuan: “(didatangkan)”
  - [replace] live: “terjadi, azab” ‖ acuan: “akan terjadi”
  - [replace] live: “kafir” ‖ acuan: “kafir. Tidak seorang pun”
  - [delete] live: “tidak” ‖ acuan: “”
  - [replace] live: “ditolak oleh siapa pun; azab itu” ‖ acuan: “menolaknya (azab)”
  - [insert] live: “” ‖ acuan: “(untuk)”
  - [replace] live: “Ruh” ‖ acuan: “Rūḥ (Jibril)”
  - [insert] live: “” ‖ acuan: “(menghadap)”
  - [replace] live: “Maka” ‖ acuan: “Maka,”
  - [replace] live: “memandang (azab) itu jauh,” ‖ acuan: “memandangnya (siksaan itu) jauh (mustahil terjadi),”
  - [replace] live: “dekat.” ‖ acuan: “dekat (pasti terjadi).”

### 5.A — 70:1–7 (EN)

- **Rasio kata:** 0.837 · **Rasio isi:** 0.891 · **Klasifikasi:** kata/frasa berbeda, glosa [..]
- **LIVE:** A supplicant asked for a punishment bound to happen, for the disbelievers, which none can avert — from Allah, owner of the ways of ascent. The angels and the Spirit will ascend to Him during a Day the extent of which is fifty thousand years. So be patient with gracious patience. Indeed, they see it [as] distant, but We see it [as] near.
- **ACUAN:** A supplicant asked for a punishment bound to happen To the disbelievers; of it there is no preventer. [It is] from Allah, owner of the ways of ascent. The angels and the Spirit will ascend to Him during a Day the extent of which is fifty thousand years. So be patient with gracious patience. Indeed, they see it [as] distant, But We see it [as] near.
- **Fragmen berbeda (live vs acuan):**
  - [replace] live: “happen, for” ‖ acuan: “happen To”
  - [replace] live: “disbelievers, which none can avert —” ‖ acuan: “disbelievers; of it there is no preventer. [It is]”
  - [replace] live: “but” ‖ acuan: “But”

### 5.B — 70:8–18 (ID)

- **Rasio kata:** 0.549 · **Rasio isi:** 0.718 · **Klasifikasi:** kata/frasa berbeda, kata tambah di live, klausa hilang di live, kata hilang di live
- **LIVE:** Pada hari ketika langit menjadi seperti cairan tembaga, gunung-gunung seperti bulu (wol) yang beterbangan, dan seorang teman karib tidak (lagi) menanyakan temannya, padahal mereka saling diperlihatkan. Orang yang berdosa ingin menebus dirinya dari azab hari itu dengan anak-anaknya, istrinya, saudaranya, kaum kerabatnya yang melindunginya, dan semua orang di bumi, lalu (tebusan itu) menyelamatkannya. Sekali-kali tidak! Sesungguhnya (neraka) itu api yang bergejolak, yang mengelupaskan kulit kepala, yang memanggil orang yang membelakangi dan berpaling, serta orang yang mengumpulkan (harta) lalu menyimpannya.
- **ACUAN:** (Siksaan itu datang) pada hari (ketika) langit menjadi seperti luluhan perak, gunung-gunung menjadi seperti bulu (yang beterbangan), dan tidak ada seorang pun teman setia yang menanyakan temannya, (padahal) mereka saling melihat. Orang yang berbuat durhaka itu menginginkan sekiranya dia dapat menebus (dirinya) dari azab hari itu dengan anak-anaknya, istrinya, saudaranya, keluarga yang melindunginya (di dunia), dan seluruh orang di bumi. Kemudian, (dia mengharapkan) tebusan itu dapat menyelamatkannya. Sekali-kali tidak! Sesungguhnya ia (neraka) itu adalah api yang bergejolak yang mengelupaskan kulit kepala, yang memanggil orang yang berpaling dan menjauh (dari agama), serta mengumpulkan (harta benda), lalu menyimpannya.
- **Fragmen berbeda (live vs acuan):**
  - [replace] live: “Pada” ‖ acuan: “(Siksaan itu datang) pada”
  - [replace] live: “ketika” ‖ acuan: “(ketika)”
  - [replace] live: “cairan tembaga,” ‖ acuan: “luluhan perak,”
  - [insert] live: “” ‖ acuan: “menjadi”
  - [replace] live: “(wol)” ‖ acuan: “(yang beterbangan), dan tidak ada seorang pun teman setia”
  - [delete] live: “beterbangan, dan seorang teman karib tidak (lagi)” ‖ acuan: “”
  - [replace] live: “padahal” ‖ acuan: “(padahal)”
  - [replace] live: “diperlihatkan.” ‖ acuan: “melihat.”
  - [replace] live: “berdosa ingin” ‖ acuan: “berbuat durhaka itu menginginkan sekiranya dia dapat”
  - [replace] live: “dirinya” ‖ acuan: “(dirinya)”
  - [replace] live: “kaum kerabatnya” ‖ acuan: “keluarga”
  - [replace] live: “melindunginya,” ‖ acuan: “melindunginya (di dunia),”
  - [replace] live: “semua” ‖ acuan: “seluruh”
  - [replace] live: “bumi, lalu (tebusan itu)” ‖ acuan: “bumi. Kemudian, (dia mengharapkan) tebusan itu dapat”
  - [insert] live: “” ‖ acuan: “ia”
  - [insert] live: “” ‖ acuan: “adalah”
  - [replace] live: “bergejolak,” ‖ acuan: “bergejolak”
  - [replace] live: “membelakangi” ‖ acuan: “berpaling”
  - [replace] live: “berpaling,” ‖ acuan: “menjauh (dari agama),”
  - [delete] live: “orang yang” ‖ acuan: “”
  - [replace] live: “(harta)” ‖ acuan: “(harta benda),”

### 5.B — 70:8–18 (EN)

- **Rasio kata:** 0.792 · **Rasio isi:** 0.899 · **Klasifikasi:** kata/frasa berbeda, glosa [..]
- **LIVE:** On the Day the sky will be like murky oil, and the mountains will be like wool, and no friend will ask [anything of] a friend, although they will be shown each other. The criminal will wish that he could be ransomed from the punishment of that Day by his children and his wife and his brother and his nearest kindred who shelter him and whoever is on earth entirely; then it could save him. No! Indeed, it is the Flame [of Hell], a remover of exteriors, calling [to itself] whoever turned away and back, and collected [wealth] and hoarded [it].
- **ACUAN:** On the Day the sky will be like murky oil, And the mountains will be like wool, And no friend will ask [anything of] a friend, They will be shown each other. The criminal will wish that he could be ransomed from the punishment of that Day by his children And his wife and his brother And his nearest kindred who shelter him And whoever is on earth entirely [so] then it could save him. No! Indeed, it is the Flame [of Hell], A remover of exteriors. It invites he who turned his back [on truth] and went away [from obedience] And collected [wealth] and hoarded.
- **Fragmen berbeda (live vs acuan):**
  - [replace] live: “and” ‖ acuan: “And”
  - [replace] live: “and” ‖ acuan: “And”
  - [replace] live: “although they” ‖ acuan: “They”
  - [replace] live: “and” ‖ acuan: “And”
  - [replace] live: “and” ‖ acuan: “And”
  - [replace] live: “and” ‖ acuan: “And”
  - [replace] live: “entirely;” ‖ acuan: “entirely [so]”
  - [replace] live: “a” ‖ acuan: “A”
  - [replace] live: “exteriors, calling [to itself] whoever” ‖ acuan: “exteriors. It invites he who”
  - [insert] live: “” ‖ acuan: “his back [on truth] and went”
  - [replace] live: “and back, and” ‖ acuan: “[from obedience] And”
  - [replace] live: “hoarded [it].” ‖ acuan: “hoarded.”

### 5.C — 70:19–35 (ID)

- **Rasio kata:** 0.413 · **Rasio isi:** 0.522 · **Klasifikasi:** kata/frasa berbeda, kata tambah di live
- **LIVE:** Sungguh, manusia diciptakan bersifat keluh kesah (halūʿ): apabila ditimpa kesusahan ia berkeluh kesah, dan apabila mendapat kebaikan (harta) ia menjadi kikir — kecuali orang-orang yang melaksanakan salat, yang tetap mengerjakan salatnya, yang di dalam hartanya tersedia bagian tertentu bagi orang yang meminta dan orang yang tidak mempunyai apa-apa, yang membenarkan adanya Hari Pembalasan, yang takut terhadap azab Tuhan mereka — sesungguhnya terhadap azab Tuhan mereka tidak ada seorang pun yang merasa aman — yang memelihara kemaluannya, yang memelihara amanat-amanat dan janjinya, yang berpegang teguh pada kesaksiannya, dan yang memelihara salatnya. Mereka itu berada dalam surga (dan) dimuliakan.
- **ACUAN:** Sesungguhnya manusia diciptakan dengan sifat keluh kesah lagi kikir. Apabila ditimpa keburukan (kesusahan), ia berkeluh kesah. Apabila mendapat kebaikan (harta), ia amat kikir, kecuali orang-orang yang mengerjakan salat, yang selalu setia mengerjakan salatnya, yang di dalam hartanya ada bagian tertentu untuk orang (miskin) yang meminta-minta dan orang (miskin) yang menahan diri dari meminta-minta, yang memercayai hari Pembalasan, dan yang takut terhadap azab Tuhannya. Sesungguhnya tidak ada orang yang merasa aman dari azab Tuhan mereka. (Termasuk orang yang selamat dari azab adalah) orang-orang yang menjaga kemaluannya, kecuali terhadap istri-istri mereka atau hamba sahaya yang mereka miliki. Sesungguhnya mereka tidak tercela (karena menggaulinya). Maka, siapa yang mencari (pelampiasan syahwat) selain itu, mereka itulah orang-orang yang melampaui batas. (Termasuk orang yang selamat dari azab adalah) orang-orang yang memelihara amanat dan janji mereka, yang memberikan kesaksiannya (secara benar), dan yang memelihara salatnya. Mereka itu (berada) di surga lagi dimuliakan.
- **Fragmen berbeda (live vs acuan):**
  - [replace] live: “Sungguh,” ‖ acuan: “Sesungguhnya”
  - [replace] live: “bersifat” ‖ acuan: “dengan sifat”
  - [replace] live: “(halūʿ): apabila” ‖ acuan: “lagi kikir. Apabila”
  - [replace] live: “kesusahan” ‖ acuan: “keburukan (kesusahan),”
  - [replace] live: “kesah, dan apabila” ‖ acuan: “kesah. Apabila”
  - [replace] live: “(harta)” ‖ acuan: “(harta),”
  - [replace] live: “menjadi kikir —” ‖ acuan: “amat kikir,”
  - [replace] live: “melaksanakan” ‖ acuan: “mengerjakan”
  - [replace] live: “tetap” ‖ acuan: “selalu setia”
  - [replace] live: “tersedia” ‖ acuan: “ada”
  - [replace] live: “bagi” ‖ acuan: “untuk”
  - [insert] live: “” ‖ acuan: “(miskin)”
  - [replace] live: “meminta” ‖ acuan: “meminta-minta”
  - [insert] live: “” ‖ acuan: “(miskin)”
  - [replace] live: “tidak mempunyai apa-apa,” ‖ acuan: “menahan diri dari meminta-minta,”
  - [replace] live: “membenarkan adanya Hari” ‖ acuan: “memercayai hari”
  - [insert] live: “” ‖ acuan: “dan”
  - [replace] live: “Tuhan mereka — sesungguhnya terhadap azab Tuhan mereka” ‖ acuan: “Tuhannya. Sesungguhnya”
  - [replace] live: “seorang pun” ‖ acuan: “orang”
  - [replace] live: “—” ‖ acuan: “dari azab Tuhan mereka. (Termasuk orang yang selamat dari azab adalah) orang-orang yang menjaga kemaluannya, kecuali terhadap istri-istri mereka atau hamba sahaya yang mereka miliki. Sesungguhnya mereka tidak tercela (karena menggaulinya). Maka, siapa yang mencari (pelampiasan syahwat) selain itu, mereka itulah orang-orang yang melampaui batas. (Termasuk orang yang selamat dari azab adalah) orang-orang”
  - [replace] live: “kemaluannya,” ‖ acuan: “amanat dan janji mereka,”
  - [replace] live: “memelihara amanat-amanat dan janjinya, yang berpegang teguh pada kesaksiannya,” ‖ acuan: “memberikan kesaksiannya (secara benar),”
  - [replace] live: “berada dalam” ‖ acuan: “(berada) di”
  - [replace] live: “(dan)” ‖ acuan: “lagi”

### 5.C — 70:19–35 (EN)

- **Rasio kata:** 0.669 · **Rasio isi:** 0.869 · **Klasifikasi:** kata/frasa berbeda, glosa [..]
- **LIVE:** Indeed, mankind was created anxious: when evil touches him, impatient; and when good touches him, withholding [of it] — except the observers of prayer, those who are constant in their prayer, and those within whose wealth is a known right for the petitioner and the deprived, and those who believe in the Day of Recompense, and those who fear the punishment of their Lord — indeed, the punishment of their Lord is not that from which one is safe — and those who guard their private parts, and those who are to their trusts and promises attentive, and those who are in their testimonies upright, and those who [carefully] maintain their prayer. They will be in gardens, honoured.
- **ACUAN:** Indeed, mankind was created anxious: When evil touches him, impatient, And when good touches him, withholding [of it], Except the observers of prayer - Those who are constant in their prayer And those within whose wealth is a known right For the petitioner and the deprived - And those who believe in the Day of Recompense And those who are fearful of the punishment of their Lord - Indeed, the punishment of their Lord is not that from which one is safe - And those who guard their private parts Except from their wives or those their right hands possess, for indeed, they are not to be blamed - But whoever seeks beyond that, then they are the transgressors - And those who are to their trusts and promises attentive And those who are in their testimonies upright And those who [carefully] maintain their prayer: They will be in gardens, honored.
- **Fragmen berbeda (live vs acuan):**
  - [replace] live: “when” ‖ acuan: “When”
  - [replace] live: “impatient; and” ‖ acuan: “impatient, And”
  - [replace] live: “it] — except” ‖ acuan: “it], Except”
  - [replace] live: “prayer, those” ‖ acuan: “prayer - Those”
  - [replace] live: “prayer, and” ‖ acuan: “prayer And”
  - [replace] live: “for” ‖ acuan: “For”
  - [replace] live: “deprived, and” ‖ acuan: “deprived - And”
  - [replace] live: “Recompense, and” ‖ acuan: “Recompense And”
  - [replace] live: “fear” ‖ acuan: “are fearful of”
  - [replace] live: “— indeed,” ‖ acuan: “- Indeed,”
  - [replace] live: “— and” ‖ acuan: “- And”
  - [replace] live: “parts, and” ‖ acuan: “parts Except from their wives or those their right hands possess, for indeed, they are not to be blamed - But whoever seeks beyond that, then they are the transgressors - And”
  - [replace] live: “attentive, and” ‖ acuan: “attentive And”
  - [replace] live: “upright, and” ‖ acuan: “upright And”
  - [replace] live: “prayer.” ‖ acuan: “prayer:”
  - [replace] live: “honoured.” ‖ acuan: “honored.”

### 5.D — 70:36–44 (ID)

- **Rasio kata:** 0.744 · **Rasio isi:** 0.812 · **Klasifikasi:** kata/frasa berbeda, kata tambah di live, kata hilang di live
- **LIVE:** Maka mengapa orang-orang kafir itu datang bergegas ke arahmu (Muhammad), dari kanan dan dari kiri berkelompok-kelompok? Apakah setiap orang di antara mereka ingin dimasukkan ke dalam surga yang penuh kenikmatan? Sekali-kali tidak! Sesungguhnya Kami menciptakan mereka dari apa yang mereka ketahui. Maka Aku bersumpah demi Tuhan tempat-tempat terbit dan terbenamnya (matahari dan bulan), sesungguhnya Kami Mahakuasa untuk mengganti (mereka) dengan yang lebih baik dari mereka, dan Kami tidak dapat dikalahkan. Maka biarkanlah mereka tenggelam (dalam kesesatan) dan bermain-main sampai mereka menemui hari yang dijanjikan kepada mereka, (yaitu) pada hari mereka keluar dari kubur dengan cepat, seakan-akan mereka pergi dengan segera menuju berhala-berhala (sesembahan mereka), dalam keadaan pandangan mereka tertunduk dan diliputi kehinaan. Itulah hari yang (dahulu) dijanjikan kepada mereka.
- **ACUAN:** Mengapa orang-orang kafir itu bersegera datang ke arahmu (Nabi Muhammad) dari kanan dan dari kiri dengan berkelompok-kelompok? Apakah setiap orang dari mereka (orang-orang kafir itu) ingin dimasukkan ke dalam surga yang penuh kenikmatan? Sekali-kali tidak! Sesungguhnya Kami menciptakan mereka dari apa yang mereka ketahui (air mani). Maka, Aku bersumpah dengan Tuhan yang mengatur tempat-tempat terbit dan terbenamnya (matahari, bulan, dan bintang), sesungguhnya Kami benar-benar Mahakuasa untuk mengganti (mereka) dengan (kaum) yang lebih baik daripada mereka. Kami sekali-kali tidak dapat dikalahkan. Maka, biarkanlah mereka tenggelam (dalam kesesatan) dan bermain-main (di dunia) sampai mereka menjumpai hari yang dijanjikan kepada mereka, (yaitu) pada hari ketika mereka keluar dari kubur dengan cepat seperti ketika mereka pergi dengan segera menuju berhala-berhala (sewaktu di dunia). Pandangan mereka tertunduk (serta) diliputi kehinaan. Itulah hari yang diancamkan kepada mereka.
- **Fragmen berbeda (live vs acuan):**
  - [replace] live: “Maka mengapa” ‖ acuan: “Mengapa”
  - [insert] live: “” ‖ acuan: “bersegera”
  - [delete] live: “bergegas” ‖ acuan: “”
  - [replace] live: “(Muhammad),” ‖ acuan: “(Nabi Muhammad)”
  - [insert] live: “” ‖ acuan: “dengan”
  - [replace] live: “di antara” ‖ acuan: “dari”
  - [insert] live: “” ‖ acuan: “(orang-orang kafir itu)”
  - [replace] live: “ketahui. Maka” ‖ acuan: “ketahui (air mani). Maka,”
  - [replace] live: “demi” ‖ acuan: “dengan”
  - [insert] live: “” ‖ acuan: “yang mengatur”
  - [replace] live: “(matahari” ‖ acuan: “(matahari, bulan,”
  - [replace] live: “bulan),” ‖ acuan: “bintang),”
  - [insert] live: “” ‖ acuan: “benar-benar”
  - [insert] live: “” ‖ acuan: “(kaum)”
  - [replace] live: “dari mereka, dan” ‖ acuan: “daripada mereka.”
  - [insert] live: “” ‖ acuan: “sekali-kali”
  - [replace] live: “Maka” ‖ acuan: “Maka,”
  - [insert] live: “” ‖ acuan: “(di dunia)”
  - [replace] live: “menemui” ‖ acuan: “menjumpai”
  - [insert] live: “” ‖ acuan: “ketika”
  - [replace] live: “cepat, seakan-akan” ‖ acuan: “cepat seperti ketika”
  - [replace] live: “(sesembahan mereka), dalam keadaan pandangan” ‖ acuan: “(sewaktu di dunia). Pandangan”
  - [replace] live: “dan” ‖ acuan: “(serta)”
  - [replace] live: “(dahulu) dijanjikan” ‖ acuan: “diancamkan”

### 5.D — 70:36–44 (EN)

- **Rasio kata:** 0.916 · **Rasio isi:** 0.962 · **Klasifikasi:** glosa [..], kata/frasa berbeda
- **LIVE:** So what is [the matter] with those who disbelieve, hastening [from] before you, [O Muhammad], on the right and on the left, in separate groups? Does every person among them aspire to enter a garden of pleasure? No! Indeed, We have created them from that which they know. So I swear by the Lord of [all] risings and settings that indeed We are able to replace them with better than them; and We are not to be outdone. So leave them to converse vainly and amuse themselves until they meet their Day which they are promised — the Day they will emerge from the graves rapidly as if they were, toward an erected idol, hastening, their eyes humbled, humiliation covering them. That is the Day which they had been promised.
- **ACUAN:** So what is [the matter] with those who disbelieve, hastening [from] before you, [O Muhammad], [To sit] on [your] right and [your] left in separate groups? Does every person among them aspire to enter a garden of pleasure? No! Indeed, We have created them from that which they know. So I swear by the Lord of [all] risings and settings that indeed We are able To replace them with better than them; and We are not to be outdone. So leave them to converse vainly and amuse themselves until they meet their Day which they are promised - The Day they will emerge from the graves rapidly as if they were, toward an erected idol, hastening. Their eyes humbled, humiliation will cover them. That is the Day which they had been promised.
- **Fragmen berbeda (live vs acuan):**
  - [insert] live: “” ‖ acuan: “[To sit]”
  - [replace] live: “the” ‖ acuan: “[your]”
  - [replace] live: “on the left,” ‖ acuan: “[your] left”
  - [replace] live: “to” ‖ acuan: “To”
  - [replace] live: “— the” ‖ acuan: “- The”
  - [replace] live: “hastening, their” ‖ acuan: “hastening. Their”
  - [replace] live: “covering” ‖ acuan: “will cover”

**Catatan maarijIslahi:** sisi ID adalah redaksi lain yang sistematis ("Sungguh" vs "Sesungguhnya", "melaksanakan" vs "mengerjakan", "tetap" vs "selalu setia", "tersedia" vs "ada", "bagi" vs "untuk", "membenarkan adanya" vs "memercayai", glosa penjelas "(halūʿ)", "— dengan nada mengejek —" di luar kurung). Temuan terbesar ada di **70:19–35 ID**: live menghilangkan isi **70:29–31** — "(Termasuk orang yang selamat dari azab adalah) orang-orang yang menjaga kemaluannya, kecuali terhadap istri-istri mereka atau hamba sahaya yang mereka miliki. Sesungguhnya mereka tidak tercela (karena menggaulinya). Maka, siapa yang mencari (pelampiasan syahwat) selain itu, mereka itulah orang-orang yang melampaui batas." — lalu melompat ke "yang memelihara kemaluannya" (para frase 70:29–32) dan menghilangkan pula frasa pembuka "(Termasuk orang yang selamat dari azab adalah)" di 70:29 dan 70:32. Sisi EN lebih dekat (rasio isi 0,87–0,96): deviasi dominan adalah hilangnya glosa kurung Saheeh (`[Allah]`, `[O Muhammad]`, `[enter and]`, dsb.) + pilihan kata ("burn in" vs "enter", "greatest" vs "great"). Tag "[Terjemahan ID DRAF — …]" TIDAK ditemukan di string live mana pun (sesuai modelNote: tag tidak disalin) — tetapi status DRAF terjemahannya tetap berlaku karena isinya bukan verbatim acuan.

## §6. Daftar koreksi — `alaIslahi` (QS 87, §9A 221)

Model Gelombang 9 yang SUDAH terisi trans di live (diiris dari `alaCuypers`, yang string-nya terbukti bukan verbatim — §6 laporan Tim A). **10/10 pasangan segmen-bahasa menyimpang; 0 cocok persis.** Rasio dan metode sama dengan §5. Di QS 87 tidak ada instans normalisasi.

### 6.A — 87:1–5 (ID)

- **Rasio kata:** 0.824 · **Rasio isi:** 0.912 · **Klasifikasi:** kata/frasa berbeda
- **LIVE:** Sucikanlah nama Tuhanmu Yang Mahatinggi, yang menciptakan, lalu menyempurnakan (penciptaan-Nya); yang menentukan kadar (masing-masing) dan memberi petunjuk; yang menumbuhkan rerumputan, lalu menjadikannya kering kehitam-hitaman.
- **ACUAN:** Sucikanlah nama Tuhanmu Yang Mahatinggi, yang menciptakan, lalu menyempurnakan (ciptaan-Nya), yang menentukan kadar (masing-masing) dan memberi petunjuk, dan yang menumbuhkan (rerumputan) padang gembala, lalu menjadikannya kering kehitam-hitaman.
- **Fragmen berbeda (live vs acuan):**
  - [replace] live: “(penciptaan-Nya);” ‖ acuan: “(ciptaan-Nya),”
  - [replace] live: “petunjuk;” ‖ acuan: “petunjuk, dan”
  - [replace] live: “rerumputan,” ‖ acuan: “(rerumputan) padang gembala,”

### 6.A — 87:1–5 (EN)

- **Rasio kata:** 0.525 · **Rasio isi:** 0.645 · **Klasifikasi:** kata/frasa berbeda, glosa [..]
- **LIVE:** Glorify the name of your Lord, the Most High, who created and perfected; who determined (each thing's) measure and guided; who brought forth the pasture, then made it dark stubble.
- **ACUAN:** Exalt the name of your Lord, the Most High, Who created and proportioned And who destined and [then] guided And who brings out the pasture And [then] makes it black stubble.
- **Fragmen berbeda (live vs acuan):**
  - [replace] live: “Glorify” ‖ acuan: “Exalt”
  - [replace] live: “who” ‖ acuan: “Who”
  - [replace] live: “perfected;” ‖ acuan: “proportioned And”
  - [replace] live: “determined (each thing's) measure” ‖ acuan: “destined”
  - [replace] live: “guided;” ‖ acuan: “[then] guided And”
  - [replace] live: “brought forth” ‖ acuan: “brings out”
  - [replace] live: “pasture, then made” ‖ acuan: “pasture And [then] makes”
  - [replace] live: “dark” ‖ acuan: “black”

### 6.B — 87:6–8 (ID)

- **Rasio kata:** 0.576 · **Rasio isi:** 0.754 · **Klasifikasi:** kata/frasa berbeda, kata hilang di live
- **LIVE:** Kami akan membacakan (Al-Qur'an) kepadamu (Muhammad), maka kamu tidak akan lupa — kecuali jika Allah menghendaki; sungguh, Dia mengetahui yang terang dan yang tersembunyi. Dan Kami akan memudahkan bagimu ke (jalan) yang mudah
- **ACUAN:** Kami akan membacakan (Al-Qur’an) kepadamu (Nabi Muhammad) sehingga engkau tidak akan lupa, kecuali jika Allah menghendaki. Sesungguhnya Dia mengetahui yang terang dan yang tersembunyi. Kami akan melapangkan bagimu jalan kemudahan (dalam segala urusan).
- **Fragmen berbeda (live vs acuan):**
  - [replace] live: “(Al-Qur'an)” ‖ acuan: “(Al-Qur’an)”
  - [replace] live: “(Muhammad), maka kamu” ‖ acuan: “(Nabi Muhammad) sehingga engkau”
  - [replace] live: “lupa —” ‖ acuan: “lupa,”
  - [replace] live: “menghendaki; sungguh,” ‖ acuan: “menghendaki. Sesungguhnya”
  - [delete] live: “Dan” ‖ acuan: “”
  - [replace] live: “memudahkan” ‖ acuan: “melapangkan”
  - [replace] live: “ke (jalan) yang mudah” ‖ acuan: “jalan kemudahan (dalam segala urusan).”

### 6.B — 87:6–8 (EN)

- **Rasio kata:** 0.647 · **Rasio isi:** 0.794 · **Klasifikasi:** glosa [..], kata/frasa berbeda
- **LIVE:** We will make you recite (the Qur'an), so you will not forget — except as Allah wills; indeed He knows what is manifest and what is hidden. And We will ease you toward ease
- **ACUAN:** We will make you recite, [O Muhammad], and you will not forget, Except what Allah should will. Indeed, He knows what is declared and what is hidden. And We will ease you toward ease.
- **Fragmen berbeda (live vs acuan):**
  - [replace] live: “recite (the Qur'an), so” ‖ acuan: “recite, [O Muhammad], and”
  - [replace] live: “forget — except as” ‖ acuan: “forget, Except what”
  - [replace] live: “wills; indeed” ‖ acuan: “should will. Indeed,”
  - [replace] live: “manifest” ‖ acuan: “declared”
  - [replace] live: “ease” ‖ acuan: “ease.”

### 6.C — 87:9–13 (ID)

- **Rasio kata:** 0.723 · **Rasio isi:** 0.867 · **Klasifikasi:** kata/frasa berbeda, kata tambah di live
- **LIVE:** Maka sampaikanlah peringatan, karena peringatan itu bermanfaat. Orang yang takut (kepada Allah) akan mengambil pelajaran; dan orang yang celaka (kafir) akan menjauhinya — (yaitu) orang yang akan memasuki api yang besar (neraka), kemudian ia tidak mati dan tidak (pula) hidup di sana.
- **ACUAN:** Maka, sampaikanlah peringatan jika peringatan itu bermanfaat. Orang yang takut (kepada Allah) akan mengambil pelajaran, sedangkan orang-orang yang celaka (kafir) akan menjauhinya, (yaitu) orang yang akan memasuki api (neraka) yang besar. Selanjutnya, dia tidak mati dan tidak (pula) hidup di sana.
- **Fragmen berbeda (live vs acuan):**
  - [replace] live: “Maka” ‖ acuan: “Maka,”
  - [replace] live: “peringatan, karena” ‖ acuan: “peringatan jika”
  - [replace] live: “pelajaran; dan orang” ‖ acuan: “pelajaran, sedangkan orang-orang”
  - [replace] live: “menjauhinya —” ‖ acuan: “menjauhinya,”
  - [insert] live: “” ‖ acuan: “(neraka)”
  - [replace] live: “besar (neraka), kemudian ia” ‖ acuan: “besar. Selanjutnya, dia”

### 6.C — 87:9–13 (EN)

- **Rasio kata:** 0.464 · **Rasio isi:** 0.529 · **Klasifikasi:** kata/frasa berbeda, glosa [..], kata tambah di live
- **LIVE:** So remind, for the reminder benefits. The God-fearing will take heed; and the wretched will avoid it — the one who will enter the great Fire, then neither die therein nor live.
- **ACUAN:** So remind, if the reminder should benefit; He who fears [Allah] will be reminded. But the wretched one will avoid it - [He] who will [enter and] burn in the greatest Fire, Neither dying therein nor living.
- **Fragmen berbeda (live vs acuan):**
  - [replace] live: “for” ‖ acuan: “if”
  - [replace] live: “benefits. The God-fearing” ‖ acuan: “should benefit; He who fears [Allah]”
  - [replace] live: “take heed; and” ‖ acuan: “be reminded. But”
  - [insert] live: “” ‖ acuan: “one”
  - [replace] live: “— the one” ‖ acuan: “- [He]”
  - [replace] live: “enter” ‖ acuan: “[enter and] burn in”
  - [replace] live: “great” ‖ acuan: “greatest”
  - [replace] live: “then neither die” ‖ acuan: “Neither dying”
  - [replace] live: “live.” ‖ acuan: “living.”

### 6.D — 87:14–15 (ID)

- **Rasio kata:** 0.733 · **Rasio isi:** 0.8 · **Klasifikasi:** kata/frasa berbeda
- **LIVE:** Sungguh beruntung orang yang menyucikan diri (dengan beriman), dan mengingat nama Tuhannya, lalu ia salat.
- **ACUAN:** Sungguh, beruntung orang yang menyucikan diri (dari kekafiran) dan mengingat nama Tuhannya, lalu dia salat.
- **Fragmen berbeda (live vs acuan):**
  - [replace] live: “Sungguh” ‖ acuan: “Sungguh,”
  - [replace] live: “(dengan beriman),” ‖ acuan: “(dari kekafiran)”
  - [replace] live: “ia” ‖ acuan: “dia”

### 6.D — 87:14–15 (EN)

- **Rasio kata:** 0.424 · **Rasio isi:** 0.606 · **Klasifikasi:** kata/frasa berbeda
- **LIVE:** Successful indeed is the one who purifies himself, and remembers the name of his Lord, then prays.
- **ACUAN:** He has certainly succeeded who purifies himself And mentions the name of his Lord and prays.
- **Fragmen berbeda (live vs acuan):**
  - [replace] live: “Successful indeed is the one” ‖ acuan: “He has certainly succeeded”
  - [replace] live: “himself, and remembers” ‖ acuan: “himself And mentions”
  - [replace] live: “Lord, then” ‖ acuan: “Lord and”

### 6.E — 87:16–19 (ID)

- **Rasio kata:** 0.625 · **Rasio isi:** 0.647 · **Klasifikasi:** kata/frasa berbeda, kata hilang di live
- **LIVE:** Akan tetapi kamu (orang-orang kafir) memilih kehidupan duniawi, padahal kehidupan akhirat itu lebih baik dan lebih kekal. Sungguh, ini (keterangan) terdapat dalam kitab-kitab yang dahulu — (yaitu) kitab-kitab Ibrahim dan Musa
- **ACUAN:** Adapun kamu (orang-orang kafir) mengutamakan kehidupan dunia, padahal kehidupan akhirat itu lebih baik dan lebih kekal. Sesungguhnya (penjelasan) ini terdapat dalam suhuf (lembaran-lembaran) yang terdahulu, (yaitu) suhuf (yang diturunkan kepada) Ibrahim dan Musa.
- **Fragmen berbeda (live vs acuan):**
  - [replace] live: “Akan tetapi” ‖ acuan: “Adapun”
  - [replace] live: “memilih” ‖ acuan: “mengutamakan”
  - [replace] live: “duniawi,” ‖ acuan: “dunia,”
  - [replace] live: “Sungguh,” ‖ acuan: “Sesungguhnya (penjelasan)”
  - [delete] live: “(keterangan)” ‖ acuan: “”
  - [replace] live: “kitab-kitab” ‖ acuan: “suhuf (lembaran-lembaran)”
  - [replace] live: “dahulu —” ‖ acuan: “terdahulu,”
  - [replace] live: “kitab-kitab” ‖ acuan: “suhuf (yang diturunkan kepada)”
  - [replace] live: “Musa” ‖ acuan: “Musa.”

### 6.E — 87:16–19 (EN)

- **Rasio kata:** 0.69 · **Rasio isi:** 0.877 · **Klasifikasi:** kata hilang di live, kata/frasa berbeda
- **LIVE:** But you (disbelievers) prefer the life of this world, while the Hereafter is better and more lasting. Indeed, this is in the former scriptures — the scriptures of Abraham and Moses
- **ACUAN:** But you prefer the worldly life, While the Hereafter is better and more enduring. Indeed, this is in the former scriptures, The scriptures of Abraham and Moses.
- **Fragmen berbeda (live vs acuan):**
  - [delete] live: “(disbelievers)” ‖ acuan: “”
  - [replace] live: “life of this world, while” ‖ acuan: “worldly life, While”
  - [replace] live: “lasting.” ‖ acuan: “enduring.”
  - [replace] live: “scriptures — the” ‖ acuan: “scriptures, The”
  - [replace] live: “Moses” ‖ acuan: “Moses.”

**Catatan alaIslahi:** sesuai dugaan §6 laporan Tim A, deviasi sudah diduga dan kini terukur persis per segmen. Sisi ID (rasio isi 0,65–0,91): redaksi lain — "(penciptaan-Nya)" vs "(ciptaan-Nya)", "yang menumbuhkan rerumputan" vs "dan yang menumbuhkan (rerumputan) padang gembala", "maka kamu tidak akan lupa" vs "sehingga engkau tidak akan lupa", "Sungguh beruntung" vs "Sungguh, beruntunglah" (87:14–15 memakai bentuk redaksi lama tanpa koma), "ke (jalan) yang mudah" vs "jalan kemudahan (dalam segala urusan)". Sisi EN (rasio isi 0,53–0,88): parafrase/halusan Saheeh — "Glorify" vs "Exalt", "perfected" vs "proportioned", "who determined (each thing's) measure" vs "And who destined and [then] guided", "brought forth the pasture" vs "brings out the pasture", "dark stubble" vs "black stubble", "Successful indeed is the one" vs "He has certainly succeeded", hilangnya glosa `[O Muhammad]`, `[Allah]`, `[enter and]`. Segmen 87:9–13 EN paling jauh (rasio isi 0,529). Perbandingan dengan angka spot-check Tim A (§6, segmen 1–8/10–19 `alaCuypers`): rasio alaIslahi hasil belah berada di kisaran yang sama — konsisten, karena sumber irisannya sama.

## §7. Segmen yang TIDAK terisi — NIHIL

Semua 301 segmen target terisi di kedua bahasa (ID + EN); `trans.ar` tetap kosong sesuai konvensi live (bukan kekurangan — terjemahan Arab tidak diiris ronde ini). Tidak ada segmen yang dilewat, tidak ada ayat yang tidak tercakup acuan (acuan mencakup 6.236 ayat; tiap model mengubin penuh surahnya).

## §8. Catatan dan temuan lain

- **QS 38 (sadIslahi):** bagian 4 Islahi (27–29) mencakup ayat yang DRAF di model Neuwirth — tidak relevan untuk terjemahan; trans diisi seperti biasa (8 segmen, 88 ayat, 0 normalisasi).
- **QS 2 (baqarahIslahi):** pengirisan murni dari PDF 2019 (bukan dossier Bimas); 2:149 membawa satu-satunya `al- Masjid` se-korpus; 2:104 dan 2:274 membawa `Allah 's`.
- **Sitasi ayat tunggal:** mengikuti konvensi live — `(A)` bukan `(A–A)` (contoh: radIslahi 13:1–1 → `(1)`; anfalIslahi 8:19 → `(19)`; israIslahi 17:1 → `(1)`).
- **Tanda baca per ayat dipakai verbatim** dari acuan, termasuk titik akhir ayat bila ada dan kutip yang membentang dua ayat (mis. 5:20–21 — bukan wilayah Tim F, dicatat sebagai pola); ayat digabung dengan satu spasi.
- **Berkas kerja skrip (dapat diaudit ulang):** `/tmp/w10-build-F.py` (bangun payload), `/tmp/w10-corr-F.py` (daftar koreksi), `/tmp/w10-verify-F.py` (verifikasi), `/tmp/w10-F-results.json`, `/tmp/w10-F-corrections.json`, `/tmp/w10-F-verify.json`, `/tmp/w10-F-check.js` (gabungan JS untuk `node --check` + evaluasi). Skrip Tim E (`/tmp/w10-build.py`, model maidah/kahf/muminun/qasas) dibaca sebagai rujukan pola saja — tidak diubah, tidak dipakai ulang untuk model Tim F.
- **Berkas payload Tim E** (`payload-w10-trans-maidahIslahi.txt` dkk.) sudah ada di direktori yang sama dan TIDAK disentuh.
- **Tidak dilakukan:** edit prototipe, push GitHub, email, Agent37, butir §9A, cacat tombol UI Islahi (§9A 142), kerja main chat / portal geometryqu.

## Apendiks — Daftar berkas deliverable

- `hidden_files/payload-w10-trans-baqarahIslahi.txt` — 6 segmen, QS 2, 286 ayat
- `hidden_files/payload-w10-trans-anamIslahi.txt` — 28 segmen, QS 6, 165 ayat
- `hidden_files/payload-w10-trans-arafIslahi.txt` — 12 segmen, QS 7, 206 ayat
- `hidden_files/payload-w10-trans-anfalIslahi.txt` — 20 segmen, QS 8, 75 ayat
- `hidden_files/payload-w10-trans-yunusIslahi.txt` — 16 segmen, QS 10, 109 ayat
- `hidden_files/payload-w10-trans-hudIslahi.txt` — 12 segmen, QS 11, 123 ayat
- `hidden_files/payload-w10-trans-radIslahi.txt` — 13 segmen, QS 13, 43 ayat
- `hidden_files/payload-w10-trans-ibrahimIslahi.txt` — 7 segmen, QS 14, 52 ayat
- `hidden_files/payload-w10-trans-nahlIslahi.txt` — 15 segmen, QS 16, 128 ayat
- `hidden_files/payload-w10-trans-israIslahi.txt` — 16 segmen, QS 17, 111 ayat
- `hidden_files/payload-w10-trans-tahaIslahi.txt` — 3 segmen, QS 20, 135 ayat
- `hidden_files/payload-w10-trans-anbiyaIslahi.txt` — 9 segmen, QS 21, 112 ayat
- `hidden_files/payload-w10-trans-hajjIslahi.txt` — 12 segmen, QS 22, 78 ayat
- `hidden_files/payload-w10-trans-nurIslahi.txt` — 12 segmen, QS 24, 64 ayat
- `hidden_files/payload-w10-trans-furqanIslahi.txt` — 5 segmen, QS 25, 77 ayat
- `hidden_files/payload-w10-trans-shuaraIslahi.txt` — 9 segmen, QS 26, 227 ayat
- `hidden_files/payload-w10-trans-namlIslahi.txt` — 7 segmen, QS 27, 93 ayat
- `hidden_files/payload-w10-trans-rumIslahi.txt` — 5 segmen, QS 30, 60 ayat
- `hidden_files/payload-w10-trans-luqmanIslahi.txt` — 5 segmen, QS 31, 34 ayat
- `hidden_files/payload-w10-trans-fatirIslahi.txt` — 8 segmen, QS 35, 45 ayat
- `hidden_files/payload-w10-trans-yasinIslahi.txt` — 7 segmen, QS 36, 83 ayat
- `hidden_files/payload-w10-trans-saffatIslahi.txt` — 6 segmen, QS 37, 182 ayat
- `hidden_files/payload-w10-trans-sadIslahi.txt` — 8 segmen, QS 38, 88 ayat
- `hidden_files/payload-w10-trans-zumarIslahi.txt` — 7 segmen, QS 39, 75 ayat
- `hidden_files/payload-w10-trans-ghafirIslahi.txt` — 7 segmen, QS 40, 85 ayat
- `hidden_files/payload-w10-trans-fussilatIslahi.txt` — 12 segmen, QS 41, 54 ayat
- `hidden_files/payload-w10-trans-shuraIslahi.txt` — 6 segmen, QS 42, 53 ayat
- `hidden_files/payload-w10-trans-qafIslahi.txt` — 7 segmen, QS 50, 45 ayat
- `hidden_files/payload-w10-trans-turIslahi.txt` — 3 segmen, QS 52, 49 ayat
- `hidden_files/payload-w10-trans-najmIslahi.txt` — 5 segmen, QS 53, 62 ayat
- `hidden_files/payload-w10-trans-qamarIslahi.txt` — 3 segmen, QS 54, 55 ayat
- `hidden_files/payload-w10-trans-waqiahIslahi.txt` — 6 segmen, QS 56, 96 ayat
- `hidden_files/payload-w10-trans-ghashiyahIslahi.txt` — 4 segmen, QS 88, 26 ayat
- `hidden_files/validasi-otomatis-gelombang10-tim-F-payload-gel9.md` — laporan ini.
