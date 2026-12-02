# Validasi Otomatis Gelombang 7 — Tim A: Islahi QS 79 al-Nazi'at (2026-12-02)

**Selesai — proposal-only.** Tidak ada berkas lain yang diubah, tidak ada edit
prototipe, tanpa push GitHub, tanpa email, tanpa Agent37, tanpa penambahan daftar
ILL, tanpa menyentuh kerja main chat, tanpa menyentuh model yang sudah diputuskan.

**Hasil utama: berkas Islahi QS 79 DITEMUKAN dan "Analysis of the Discourse"-nya
DIBACA PENUH — 1 usulan putusan bernomor sementara (A1).** Ini menutup celah
Gelombang 6 Tim D §4 ("QS 79 al-Nazi'at — Islahi BELUM terverifikasi"): dua
pencarian web Tim D tidak menemukan berkasnya, tetapi daftar berkas item
archive.org lewat metadata API menunjukkan berkas itu ada — di **dua** item
sekaligus (`tadabbur_eng` dan `42SurahShura`, pindaian PDF yang sama). Bila
usulan A1 disetujui apa adanya: hero 123 → **124** (1 model sekuensial baru,
tanpa pusat); tidak ada model DRAF lama yang naik status; tidak ada model yang
dihapus.

| Usulan | Objek | Rekomendasi |
|---|---|---|
| **A1** (nomor §9A akhir ditetapkan koordinator, mulai 146) | QS 79 al-Nazi'at — model sekuensial Islahi (6 bagian) | **MASUK model baru** `naziatIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |

Penomoran: §9A berakhir di butir 145 (keempat model Islahi Gelombang 6,
DISETUJUI pengguna 2026-12-02 09:10 PST, sudah DITERAPKAN lapisan data);
usulan di sini memakai nomor SEMENTARA A1 sesuai brief koordinator
(koordinator menetapkan nomor §9A akhir, mulai 146).

## 0. Cara membaca laporan ini

- **"Dibaca penuh"** di sini berarti: teks sumber dibuka langsung lewat fetch
  teks dan bagian "Analysis of the Discourse"-nya dibaca sampai rentang tiap
  bagian terverifikasi (bukan hanya cuplikan pencarian). Berkas Islahi QS 79
  dibaca penuh dari **dua salinan independen** (dua item archive.org) dan
  keduanya cocok.
- **Model sekuensial ≠ model cincin.** Usulan A1 adalah pembagian bagian-bagian
  berurutan menurut Islahi (*Tadabbur-i Qur'an*, terj. Inggris Saleem, via
  archive.org — edisi yang sama dengan yang sudah dipakai lab untuk QS 51 dan
  untuk QS 57/77/78/80). Tidak ada klaim pusat, tidak ada pasangan cermin;
  `pivotIndex: -1`.
- **Preseden label TERVALIDASI (atribusi) untuk model sekuensial:** Farahi QS 51
  (tujuh bagian, TERVALIDASI atribusi); Neuwirth QS 38 (tripartit, TERVALIDASI
  atribusi); kerangka tujuh kelompok + 41 pasangan Islahi (TERVALIDASI atribusi
  edisi Inggris); §9A 142–145 (empat model sekuensial Islahi QS 57/77/78/80,
  TERVALIDASI atribusi, sudah live). "TERVALIDASI" di sini berarti atribusi
  terverifikasi dari primer yang dibaca langsung, BUKAN kebenaran skema. Bila
  pengguna menilai satu saksi tafsir belum cukup untuk entri model baru, usulan
  yang sama dapat masuk sebagai DRAF — alternatif itu dicatat di usulan.
- **K4 dijaga:** usulan ini tidak bersandar pada Heavenly Order / AyahGuide /
  QuranClub saja — saksinya primer Islahi yang dibaca langsung. Tidak ada
  sumber sekunder yang dipakai sebagai saksi penentu.

---

## 1. Berkas DITEMUKAN — lewat daftar berkas metadata API, bukan tebakan URL

Tim D Gelombang 6 (§4 laporan Kelas C) melakukan 2 pencarian web dan tidak
menemukan berkas "Analysis of the Discourse" Islahi QS 79. Ronde ini memakai
rute yang diperintahkan brief: **daftar berkas item archive.org lewat metadata
API** (`https://archive.org/metadata/<identifier>`), bukan tebakan URL dan
bukan pencarian web semata.

### 1.1 Item `tadabbur_eng` — ADA

- Metadata dibuka langsung 2026-12-02
  (`https://archive.org/metadata/tadabbur_eng`, 2.182 baris fetch).
- Entri berkas (ditemukan lewat pencarian "Nazi" di dalam metadata):
  - `"79 Surah Nazi'at.pdf"`, source original, size 2.970.274,
    md5 `d21612286536bc203362039099aa0945`,
    sha1 `12ccd8de21b4029a16857aa96ec3792a42535756`, format Text PDF.
  - `"79 Surah Nazi'at_djvu.txt"`, derivative DjVuTXT, size 42.629,
    md5 `6832e09a4565918808d95a63b568bf24`.
  - Turunan lain: `_chocr.html.gz`, `_djvu.xml`, `_hocr.html`, `_jp2.zip`
    (18 halaman), `_page_numbers.json`, `_scandata.xml`.
- Berkas teks dibuka langsung:
  `https://dn720001.ca.archive.org/0/items/tadabbur_eng/79%20Surah%20Nazi%27at_djvu.txt`
  (2.065 baris fetch) — pola URL yang sama dengan QS 78 Gelombang 6
  (`78%20Surah%20Naba_djvu.txt`), tetapi nama berkasnya **diambil dari daftar
  metadata**, bukan ditebak.

### 1.2 Item `42SurahShura` — ADA (salinan kedua, pindaian yang sama)

- Metadata dibuka langsung 2026-12-02
  (`https://archive.org/metadata/42SurahShura`, 1.433 baris fetch).
- Entri berkas (pencarian "Nazi" di dalam metadata):
  - `"79 Surah Nazi'at.pdf"`, source original, size 2.970.274,
    md5 `d21612286536bc203362039099aa0945` — **md5 identik** dengan PDF di
    `tadabbur_eng`: pindaian sumber yang sama, dicerminkan di dua item.
  - `"79 Surah Nazi'at_djvu.txt"`, derivative DjVuTXT, size 40.788,
    md5 `3a4894574d55ff874e4ab9798ad08cf2` (md5 txt berbeda — run OCR
    berbeda atas PDF yang sama; isinya cocok, lihat §2).
- Berkas teks dibuka langsung:
  `https://archive.org/stream/42SurahShura/79%20Surah%20Nazi%27at_djvu.txt`
  (1.304 baris fetch) — pola URL yang sama dengan QS 80 Gelombang 6.

### 1.3 Item `islahi_tadabbur_al_quran` — ADA (item ketiga, tidak dipakai)

- Metadata dibuka langsung 2026-12-02
  (`https://archive.org/metadata/islahi_tadabbur_al_quran`, 121 baris fetch):
  item ini **ada** — unggahan yang lebih baru, tersusun per volume, bukan
  per surah: `_vol_1_sura_01_through_02` … `_vol_8_sura_52_through_72`,
  `_vol_9_sura_73_through_114` (PDF 61.226.832 byte,
  md5 `dc94c332da8d014c504c12f290c05e12`; djvu.txt 1.186.313 byte,
  md5 `21382a731d35d64bace2e100185f59c9`).
- QS 79 berada di dalam `_vol_9_sura_73_through_114`. Volume ini **tidak
  dibuka** — tidak diperlukan, karena berkas per-surah QS 79 sudah dibaca penuh
  dari dua item di atas. Dicatat di sini sebagai rute cadangan ketiga bila
  suatu saat diperlukan verifikasi silang jilid.

### 1.4 Pencarian web pelengkap (kueri berbeda dari Tim D)

- Kueri 2026-12-02: `Islahi Tadabbur-i Quran Surah Nazi'at "Analysis of the
  Discourse" archive.org`.
- Hasil: **tidak ada berkas Islahi QS 79** — yang muncul hanya Maududi
  (*Tafheem*, QS 79), Qutb (*Fi Zilal*, QS 79), dan satu terjemahan lain
  (islamusa.org). Ketiganya **tidak dipakai**: Maududi/Qutb bukan sumber
  struktural lab, dan bukan "Analysis of the Discourse" Islahi.
- Kesimpulan metode: pencarian web memang tidak memunculkan berkas ini —
  itulah sebabnya Tim D tidak menemukannya. Daftar berkas metadata API adalah
  rute yang berhasil.

---

## 2. "Analysis of the Discourse" QS 79 — DIBACA PENUH (dua salinan cocok)

Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
Sūrah Nazi'at — edisi yang sama dengan yang dipakai lab untuk QS 51 dan
QS 57/77/78/80.

### 2.1 Central Theme (tema sentral — konteks, bukan bagian model)

Salinan `tadabbur_eng`, baris 7–45; salinan `42SurahShura`, baris 8–44.
Islahi: peringatan keras kepada para pemimpin Quraisy yang sombong yang
menganggap azab dan Hari Kiamat mustahil; angin dan awan yang menopang
penghidupan mereka akan menjadi instrumen murka Allah. Kalimat kunci:

> *"This surah resembles Sūrah Dhāriyāt and Sūrah Mursalāt as far as its
> preamble and meaning are concerned."*

Ini pernyataan **kemiripan** (pembuka + makna) dengan QS 51 dan QS 77 —
bukan pernyataan "forms a pair". Lihat §4 untuk catatan pasangan.

### 2.2 Enam bagian (rentang + tema, dari teks Islahi langsung)

| # | Rentang | Tema (ringkas, dari teks Islahi) | `tadabbur_eng` | `42SurahShura` |
|---|---|---|---|---|
| 1 | **1–5** | Angin dan awan bersaksi bahwa azab yang dikabarkan Nabi pasti datang; Allah yang memegang kendali angin/awan dapat menjadikannya berkah atau siksa | L52–66 | L48–62 |
| 2 | **6–14** | Gambaran guncangan Hari Kiamat dan nasib para penolaknya | L69–71 | L64–66 |
| 3 | **15–26** | Kisah Musa dan Fir'aun sebagai peringatan bagi Quraisy; Fir'aun menolak karena sombong lalu dibinasakan Allah dengan mudah | L74–116 | L68–86 |
| 4 | **27–33** | Argumen bahwa menciptakan kembali manusia tidak sulit bagi Allah — Dialah yang menciptakan langit-bumi, malam-siang, dan mengatur rezeki | L119–129 | L88–98 |
| 5 | **34–41** | Nasib para pendurhaka pada Hari Kiamat; sebaliknya, kabar gembira bagi yang takut kepada Allah dan menahan hawa nafsu | L132–138 | L100–106 |
| 6 | **42–46** | Nabi dihibur agar tidak risau atas desakan tentang waktu kedatangan Hari Kiamat — waktunya hanya Allah yang tahu; tugas Nabi hanya memberitakannya | L141–157 | L108–124 |

Kutipan kepala tiap bagian (verbatim dari teks, ejaan OCR dipertahankan):

1. *"Verses (1-5): Winds and clouds bear witness that the punishment of which
   the prophet of God is informing them is bound to come."*
2. *"Verses (6-14): A portrayal of the upheaval which will take place on the
   Day of Judgement as well as of what will befall its rejecters."*
3. *"Verses (15-26): A reminder of the relevant parts of the tale of Moses
   (sws) and the Pharaoh for the admonition of the Quraysh."*
4. *"Verses (27-33): An argument is presented that re-creating man is not at
   all difficult for the Almighty: How can it be difficult for Him Who
   created the heavens and the earth, brought forth the night and day and
   arranged for the nourishment of people in such a thorough manner?"*
5. *"Verses (34-41): A mention of the fate of the rebellious and the
   disobedient on the Day of Judgement. In contrast, glad tidings are given
   of the reward that those who remained fearful of the Almighty will receive
   on the day."*
6. *"Verses (42-46): The Prophet (sws) is reassured not to be bothered by
   those who pester him regarding the time of arrival of the Day of
   Judgement and other details of this Day and who call for it in haste."*

Bagian "Analysis of the Discourse" berakhir sebelum "Text and Translation"
(`tadabbur_eng` L161; `42SurahShura` L126). **Keenam bagian terverifikasi di
kedua salinan dengan rentang yang sama** — bukan satu salinan saja.

### 2.3 Koroborasi internal: kelompok ayat terjemahan Islahi sendiri

Terjemahan Islahi di dalam berkas yang sama mengelompokkan ayat persis pada
batas-batas di atas (`42SurahShura` L136–212; sama di `tadabbur_eng`
L237–343): 1–5; 6–9 / 10–12 / 13–14 (di dalam 6–14); 15–26; 27–33; 34–41;
42–46. Ini koroborasi internal dari teks yang sama, bukan saksi independen —
dicatat hanya sebagai pengecekan konsistensi, bukan bukti tambahan.

---

## 3. Verifikasi pengubinan (tiling) — 6 bagian menutup QS 79 penuh

- Jumlah ayat QS 79 diverifikasi dari Tanzil, bukan ditebak:
  `hidden_files/tanzil/quran-uthmani-txt2.txt` — **46 baris** berawalan `79|`,
  dari `79|1` sampai `79|46`.
- Panjang bagian: 1–5 = 5; 6–14 = 9; 15–26 = 12; 27–33 = 7; 34–41 = 8;
  42–46 = 5. Jumlah: 5 + 9 + 12 + 7 + 8 + 5 = **46**.
- **Tidak ada celah, tidak ada tumpang tindih.** Enam bagian Islahi mengubin
  QS 79 (46 ayat) penuh.

---

## 4. Catatan pasangan — jujur: QS 79 sendiri TIDAK menyatakan "pair"

- Pencarian kata `pair` di seluruh berkas QS 79 `tadabbur_eng` (2.065 baris):
  **0 hasil**. Islahi QS 79 sendiri tidak menulis "forms a pair".
- Yang ada di QS 79: pernyataan kemiripan dengan QS 51 (Dhāriyāt) dan QS 77
  (Mursalāt) pada pembuka/makna (lihat §2.1) — kemiripan, bukan pasangan.
- Pasangan **79↔80 tetap didukung — dari sisi QS 80**: Islahi QS 80
  menyatakan QS 80 "forms a pair with Surah Nazi'at" (Gelombang 6 §4;
  §9A 145). Usulan A1 tidak menambah klaim pasangan baru; ia hanya mencatat
  bahwa pasangan 79↔80 yang sudah dikenal kini mendapat dukungan dari sisi
  QS 79 juga dalam arti: QS 79 adalah surah yang dipasangkan oleh QS 80,
  dan Central Theme QS 79 menempatkannya dalam kelompok surah sumpah-angin
  yang sama (51, 77).
- Tidak ada klaim pasangan baru yang diusulkan di sini.

---

## 5. Usulan putusan bernomor §9A (proposal-only — menunggu putusan pengguna)

### A1. QS 79 — masuk model sekuensial Islahi (6 bagian), TERVALIDASI (atribusi) — DIAJUKAN Gelombang 7 Tim A

> **A1 (nomor §9A akhir ditetapkan koordinator, mulai 146). QS 79
> al-Nazi'at — model sekuensial Islahi (6 bagian) MASUK sebagai model baru
> `naziatIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa pusat
> (DIAJUKAN 2026-12-02; Gelombang 7 Tim A — menunggu putusan pengguna).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah Nazi'at — "Analysis of the Discourse": enam bagian — **dibaca penuh
> 2026-12-02** dari archive.org, dua salinan yang cocok: item `tadabbur_eng`
> (`https://dn720001.ca.archive.org/0/items/tadabbur_eng/79%20Surah%20Nazi%27at_djvu.txt`,
> 2.065 baris) dan item `42SurahShura`
> (`https://archive.org/stream/42SurahShura/79%20Surah%20Nazi%27at_djvu.txt`,
> 1.304 baris) — PDF sumber yang sama (md5
> `d21612286536bc203362039099aa0945` di kedua item); edisi yang sama dengan
> yang dipakai lab untuk QS 51 dan QS 57/77/78/80. Enam bagian:
> (1) 1–5 angin dan awan bersaksi azab pasti datang; (2) 6–14 guncangan Hari
> Kiamat dan nasib penolaknya; (3) 15–26 kisah Musa dan Fir'aun sebagai
> peringatan bagi Quraisy; (4) 27–33 argumen penciptaan kembali manusia tidak
> sulit bagi Allah (langit-bumi, malam-siang, rezeki); (5) 34–41 nasib
> pendurhaka vs kabar gembira bagi yang takut kepada Allah; (6) 42–46 Nabi
> dihibur terkait desakan tentang waktu Hari Kiamat — hanya Allah yang tahu.
> Pengubinan terverifikasi: 5+9+12+7+8+5 = 46 ayat, sama dengan hitungan
> Tanzil (`quran-uthmani-txt2.txt`, 46 baris `79|1`–`79|46`); tanpa celah,
> tanpa tumpang tindih. Model ini **sekuensial (linear)**:
> `pivotIndex: -1`, tanpa klaim pusat dan tanpa pasangan cermin.
> Label TERVALIDASI (atribusi) mengikuti preseden model sekuensial: Farahi
> QS 51 (tujuh bagian) dan Neuwirth QS 38 (tripartit) TERVALIDASI (atribusi),
> kerangka/pasangan Islahi TERVALIDASI (atribusi edisi Inggris), serta
> §9A 142–145 (empat model sekuensial Islahi QS 57/77/78/80) — atribusi di
> sini terverifikasi dari primer yang dibaca langsung (dua salinan), bukan
> kebenaran skema. Catatan pasangan: berkas QS 79 sendiri tidak menulis
> "forms a pair" (0 hasil untuk kata `pair`); pasangan 79↔80 didukung dari
> sisi QS 80 ("forms a pair with Surah Nazi'at", §9A 145) dan Central Theme
> QS 79 menempatkannya bersama QS 51 dan QS 77 (kemiripan pembuka/makna) —
> tidak ada klaim pasangan baru. **Tidak berubah:** usul ILL gabungan
> QS 78–80 tetap menunggu putusan pengguna secara terpisah; model DRAF QS 79
> yang ada tidak berubah; `RING_FOR_SURAH[79]` tidak berubah.
> **Alternatif bila pengguna menilai satu saksi tafsir belum cukup:** model
> yang sama masuk sebagai DRAF (rentang tidak berubah). **Caveat penerapan
> (wajib dibawa, sama seperti §9A 142):** usulan ini hanya lapisan data
> (blok RING_MODELS + entri MODEL_NAMES); tombol pemilih model + kunci i18n
> `btn*Islahi` **belum** ditambahkan — itu cacat UI terbuka dari inspeksi
> 2026-12-02 (inspection_id 6f883dd9-94e7-45a2-b804-0a6398d624b1) atas
> keempat model Islahi 142–145, dan perbaikannya adalah pekerjaan terpisah
> yang memerlukan persetujuan pengguna — **JANGAN disentuh dalam penerapan
> butir ini**. **Caveat lain:** bacaan satu tim (Tim A) atas dua salinan
> digital; cek cetakan final tetap menunggu pengguna. **Verifikasi
> pasca-penerapan (wajib):** kunci `naziatIslahi` 1× (builder wajib
> memverifikasi terhadap artefak live sebelum menerapkan — kunci ini usulan,
> belum diverifikasi terhadap artefak live karena subagen tidak memakai
> artifact tools); 6 segmen dengan rentang di atas; hero 123 → 124 (bila
> hanya butir ini); hijau 58 → 59 (`validatedAttr` 8 → 9); DRAF 63 tidak
> berubah; `RING_FOR_SURAH[79]` tidak berubah. **Status penerapan: BELUM
> DITERAPKAN — proposal-only.**

### Aritmetika hero (dasar: hasil akhir Gelombang 6, standar-korpus.md)

- Sesudah Gelombang 6: hero **123** model; hijau 58 (50 `validated` +
  8 `validatedAttr`); DRAF 63; SEBAGIAN TERVALIDASI 2.
- Bila A1 disetujui apa adanya: hero 123 → **124**; hijau 58 → **59**
  (`validatedAttr` 8 → 9); DRAF 63; SEBAGIAN 2. Koordinator menyesuaikan
  bila ada putusan lain yang mendarat lebih dulu.

---

## 6. Terblokir — dengan rute (sesudah sapu ini)

| Butir | Status | Rute / bukti |
|---|---|---|
| QS 79 — Islahi "Analysis of the Discourse" | **TERSELESAIKAN oleh usulan A1** (menunggu putusan pengguna) | Ditemukan lewat daftar berkas metadata API; dibaca penuh dua salinan (§1–§2). Celah Gelombang 6 §4 tertutup. |
| QS 78–80 — usul ILL gabungan | Menunggu putusan pengguna | TIDAK diusulkan di sini; tidak ditambahkan ke daftar ILL (§5). |
| Cacat tombol UI Islahi (§9A 142) | Terbuka — perbaikan terpisah | Memerlukan persetujuan pengguna (via `artifact.inspect` dengan `repair_authorized: true`); TIDAK disentuh dalam tugas ini. Usulan A1 membawa caveat yang sama. |

Tidak ada butir baru yang terblokir dari tugas ini. Tidak ada rute berikut
yang masih terbuka untuk QS 79 Islahi — berkasnya sudah ditemukan dan dibaca.

---

## 7. Tindak lanjut (bukan putusan — menunggu putusan pengguna / gelombang berikut)

- Putusan atas usulan A1 (koordinator menetapkan nomor §9A akhir, mulai 146;
  builder memverifikasi kunci `naziatIslahi` terhadap artefak live sebelum
  menerapkan).
- Perbaikan tombol UI Islahi (termasuk `btnNaziatIslahi` bila A1 disetujui)
  tetap menunggu persetujuan pengguna secara terpisah — bukan bagian dari
  usulan ini.
- Pola yang sama (Islahi "Analysis of the Discourse" via daftar berkas
  metadata API archive.org) dapat disapu untuk surah-surah DRAF lain yang
  belum punya model sekuensial — tetapi itu pekerjaan gelombang berikut,
  bukan putusan di sini. Pelajaran metode ronde ini: bila pencarian web
  gagal, periksa daftar berkas item lewat metadata API sebelum menyatakan
  berkas tidak ada.

## 8. Verifikasi & disiplin

- Tidak ada berkas lain yang diubah; tidak ada edit prototipe; tanpa push
  GitHub, email, Agent37, atau penambahan ILL. Putusan pengguna yang sudah
  diputuskan tidak dibalikkan. K4 dijaga (usulan bersandar pada primer Islahi
  yang dibaca langsung, bukan HO/AyahGuide/QuranClub; Maududi/Qutb dari
  pencarian web pelengkap tidak dipakai dan tidak diusulkan).
- Arab: tidak ada kutipan Arab baru yang dimasukkan ke prototipe lewat usulan
  ini (rentang + tema saja); bila builder menambahkan label Arab, sumbernya
  Tanzil, bukan Quran.com; tidak dipakai AlQuranCloud/quran-uthmani.
- Caveat: (i) berkas Islahi dibaca dari archive.org (edisi Inggris Saleem,
  item `tadabbur_eng` / `42SurahShura`) — edisi yang sama dengan yang sudah
  dipakai lab untuk QS 51 dan QS 57/77/78/80; cek cetakan final tetap menunggu
  pengguna; (ii) label TERVALIDASI (atribusi) pada A1 mengikuti preseden model
  sekuensial (§0) — pengguna dapat memilih alternatif DRAF tanpa mengubah
  rentang; (iii) angka hero 123 adalah angka hasil akhir Gelombang 6
  (standar-korpus.md); bila ada putusan lain yang mendarat lebih dulu,
  koordinator menyesuaikan aritmetika hero; (iv) kunci `naziatIslahi` adalah
  usulan dan belum diverifikasi terhadap artefak live.
