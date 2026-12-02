# Validasi Otomatis Gelombang 9 — Tim A: Sapu Pola Islahi "Analysis (of the Discourse / of the Meanings / —)" QS 1, 2, 6, 7, 8, 9 (2026-12-02)

**Selesai — proposal-only.** Tidak ada berkas lain yang diubah, tidak ada edit
prototipe, tanpa push GitHub, tanpa email, tanpa Agent37, tanpa penambahan
daftar ILL, tanpa live browser.

**Hasil utama: 4 usulan putusan sementara (A1–A4) — semuanya model sekuensial
Islahi baru, dari PDF lokal yang dibaca penuh ronde ini — plus 2 surah
TERBLOKIR (QS 1 dan QS 9, §5).** Bila ke-4 usulan disetujui apa adanya: hero
165 → **169** (4 model baru, semuanya sekuensial, tanpa pusat); hijau 100 →
**104** (semuanya TERVALIDASI atribusi; `validatedAttr` 50 → 54); DRAF tetap
63; SEBAGIAN TERVALIDASI tetap 2. Tidak ada model DRAF lama yang naik
status; tidak ada model yang dihapus; tidak ada putusan yang dibalikkan.
Tidak ada koreksi label cetak ronde ini (§6: 0 koreksi rentang; satu
putusan-dalam-putusan EDISI untuk A1, lihat §6 butir 1).

| Usulan | Objek | Rekomendasi |
|---|---|---|
| **A1** | QS 2 al-Baqarah — Islahi (6 bagian) | **MASUK model baru** `baqarahIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat — DENGAN CAVEAT EDISI (§6.1): sumbernya terjemahan Kayani, bukan Saleem |
| **A2** | QS 6 al-An'am — Islahi (28 bagian) | **MASUK model baru** `anamIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **A3** | QS 7 al-A'raf — Islahi (12 bagian) | **MASUK model baru** `arafIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| **A4** | QS 8 al-Anfal — Islahi (20 bagian) | **MASUK model baru** `anfalIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat |
| — | QS 1 al-Fatihah | **TERBLOKIR** (§5.1): Analysis tidak ada di berkas Vol. 1 |
| — | QS 9 at-Tawbah | **TERBLOKIR** (§5.2): surah tidak ada di berkas Vol. 3 |

Penomoran: §9A berakhir di butir 187 (Gelombang 8); usulan di sini memakai
nomor SEMENTARA A1–A4 sesuai brief koordinator (koordinator menetapkan nomor
§9A akhir, mulai 188). Kunci model (`*Islahi`) adalah usulan — builder wajib
memverifikasi terhadap artefak live sebelum menerapkan; bila kunci sudah
terpakai, pakai kunci lain dan catat. Keempat kunci diperiksa ronde ini
terhadap `standar-korpus.md` DAN `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html`:
tidak satu pun sudah dipakai (grep
`fatihahIslahi|baqarahIslahi|anamIslahi|arafIslahi|anfalIslahi|tawbahIslahi`
0 hasil di kedua berkas).

## 0. Cara membaca laporan ini

- **"Dibaca penuh"** di sini berarti: berkas PDF jilid dibuka lewat
  `pdftotext -layout` lokal (Vol. 3) atau dibaca visual dari render halaman
  (Vol. 1, yang tanpa lapis teks) dan bagian analisis tiap surah dibaca sampai
  rentang tiap bagian terverifikasi terhadap jumlah ayat Tanzil (bukan hanya
  cuplikan pencarian). Keempat surah yang diusulkan dibaca dengan cara ini;
  tiap entri §3 mencatat jilid, halaman PDF, halaman cetak, dan jumlah baris
  ekstrak yang dibaca (Vol. 3) atau halaman visual yang dibaca (Vol. 1).
- **Model sekuensial ≠ model cincin.** Ke-4 usulan adalah pembagian
  bagian-bagian berurutan menurut Islahi (*Tadabbur-i Qur'an*); tidak ada klaim
  pusat, tidak ada pasangan cermin; `pivotIndex: -1`.
- **Preseden label TERVALIDASI (atribusi) untuk model sekuensial:** Farahi QS 51
  (tujuh bagian, TERVALIDASI atribusi); Neuwirth QS 38 (tripartit,
  TERVALIDASI atribusi); kerangka tujuh kelompok + 41 pasangan Islahi
  (TERVALIDASI atribusi edisi Inggris); empat model Islahi Gelombang 6
  (§9A 142–145); 34 model Islahi Gelombang 7 (§9A 146–179); 7 model Islahi
  Gelombang 8 (§9A 180–186). "TERVALIDASI" di sini berarti atribusi
  terverifikasi dari primer yang dibaca langsung, BUKAN kebenaran skema. Bila
  pengguna menilai satu saksi tafsir belum cukup untuk entri model baru, tiap
  usulan yang sama dapat masuk sebagai DRAF — alternatif itu dicatat di tiap
  usulan.
- **K4 dijaga:** tidak ada satu pun usulan yang bersandar pada Heavenly Order /
  AyahGuide / QuranClub saja. Tidak ada usulan yang memakai TafsirLab.
- **Caveat tombol UI Islahi (wajib di tiap usulan, lihat §9A 142):** data +
  MODEL_NAMES model Islahi Gelombang 6–8 masuk, TETAPI tombol pemilih model +
  kunci i18n `btn*Islahi` belum ditambahkan sehingga model-model itu belum
  dapat dipilih di UI. Penambahan tombol adalah perbaikan terpisah yang
  memerlukan persetujuan pengguna dan TIDAK dilakukan dalam gelombang ini.
  Ke-4 usulan di sini membawa caveat yang sama: **bila disetujui, yang masuk
  adalah lapisan data saja; tombol = perbaikan terpisah.**
- **Metode baca (dicatat jujur):** Vol. 3 diekstrak dengan `pdftotext -layout`
  (tanpa unduhan baru, tanpa browser) ke `vol3.txt` — satu halaman PDF = satu
  chunk yang dipisahkan `\f` (jumlah `\f` = 511 = jumlah halaman PDF persis),
  sehingga halaman PDF tiap bagian Analysis dapat dipetakan secara eksak.
  Ubin tiap usulan diverifikasi secara programatik terhadap
  `hidden_files/tanzil/quran-uthmani-txt2.txt` (4/4 OK, §7). Silang tambahan:
  judul-judul bagian tafsir ("Section …: Verses (…)" di bawah Analysis)
  dicocokkan dengan label Analysis — hasilnya per surah di §3 (§7). Vol. 1
  TIDAK punya lapis teks di luar Foreword, jadi dibaca visual: halaman PDF
  dirender dengan `pdftoppm` (100 dpi untuk pemetaan, 200 dpi untuk verifikasi
  tiap judul bagian) dan dibaca sebagai gambar — metode "baca-visual" yang
  sama dengan preseden dossier Alsulaimi QS 91 (Gelombang 8, §9A 187).
  Render PNG hanya di `/tmp` (scratch efemeral); sumbernya tetap PDF lokal.
- **Dua temuan berkas yang mengubah peta tugas (dicatat di depan, bukan
  disembunyikan):** (a) Vol. 1 BUKAN edisi Saleem yang dipakai Gelombang 6–8 —
  isinya pindaian terjemahan Inggris lain, *Pondering over the Qur'ān*
  (terj. Kayani), dan hanya memuat cetak hlm. 60–158 (parsial); (b) Vol. 3
  hanya memuat QS 6–8 — QS 9 tidak ada sama sekali di berkas itu (PDF
  hlm. 402–511 kosong: tanpa teks DAN tanpa gambar). Kedua temuan dirinci di
  §2 dan §5; A1 membawa caveat edisi sebagai putusan-dalam-putusan (§6.1).
- **Terjemahan:** status terjemahan tiap usulan TIDAK diverifikasi ronde ini
  (tidak dibaca dari live). Builder yang menerapkan wajib menyatakan jujur di
  `modelNote`: iris dari terjemahan DRAF model yang ada bila tersedia
  (partisi tanpa kehilangan; tetap DRAF Kemenag 2019/Saheeh), atau kosongkan
  (`trans` kosong) bila tidak ada — seperti Gelombang 7–8. QS 6 dan QS 7 tidak
  punya model apa pun, jadi hampir pasti terjemahannya kosong; QS 2 dan QS 8
  punya model yang terjemahannya mungkin dapat diiris (keputusan builder,
  diverifikasi live).

## 1. Penetapan kandidat — status kini per surah

Dasar: `standar-korpus.md` §9A 180–187 (Gelombang 8: hero 165, hijau 100 =
50 `validated` + 50 `validatedAttr`, DRAF 63, SEBAGIAN 2) dan
`RING_FOR_SURAH` artefak live (dibaca ronde ini):
`1:"fatihah", 2:"baqarah", 3:"imran", 4:"nisa", 5:"maidah", 8:"anfal",
9:"taubah", …` — **tidak ada kunci 6 dan tidak ada kunci 7**.

| Surah | Status kini di prototipe | Usulan |
|---|---|---|
| QS 1 al-Fatihah | Model live `fatihah` (TERVALIDASI); RING_FOR_SURAH[1] | — TERBLOKIR (§5.1); model live tidak berubah |
| QS 2 al-Baqarah | Model live `baqarah` (Farrin 2014, 7 bagian, TERVALIDASI); RING_FOR_SURAH[2] | A1 — model baru (tambahan) |
| QS 6 al-An'am | **Belum punya model apa pun** (tidak ada kunci 6 di RING_FOR_SURAH; tidak tercatat di §9A) | A2 — model baru |
| QS 7 al-A'raf | **Belum punya model apa pun** (tidak ada kunci 7 di RING_FOR_SURAH; tidak tercatat di §9A) | A3 — model baru |
| QS 8 al-Anfal | Model live `anfal` (TERVALIDASI); RING_FOR_SURAH[8] | A4 — model baru (tambahan) |
| QS 9 at-Tawbah | Model live `taubah` (TERVALIDASI); RING_FOR_SURAH[9] | — TERBLOKIR (§5.2); model live tidak berubah |

## 2. Daftar berkas (PDF lokal, dibaca ronde ini)

| Jilid | Berkas lokal | Hal. PDF | md5 | Surah yang dibaca |
|---|---|---|---|---|
| Vol. 1 (QS 1–2) | `_vol_1_sura_01_through_02.pdf` | 97 | `c5fb9ef286116c0b40fd72ff356b549d` | QS 2 (visual); QS 1 TERBLOKIR |
| Vol. 3 (QS 6–9) | `_vol_3_sura_06_through_09.pdf` | 511 | `97c26bc3f3240c9caa4dea7f3e4ccfb9` | QS 6, 7, 8; QS 9 TERBLOKIR |

**Vol. 1 — isi sebenarnya (diperiksa dulu sesuai brief, dilaporkan apa
adanya):** berkas 1,6 MB, 97 hlm. PDF. Hanya PDF hlm. 1–7 yang punya lapis
teks: Foreword Islahi (7 hlm., "29th of Ramaḍān 1400 AH / 12th August 1980",
Lahore 9 November 1980). PDF hlm. 8–97 adalah pindaian tanpa lapis teks
(gambar JBIG2 300 dpi, diverifikasi dengan `pdfimages -list`) dari
*Pondering over the Qur'ān* — terjemahan Inggris **Kayani**, BUKAN edisi
Saleem yang dipakai Gelombang 6–8 (judul lari "PONDERING OVER THE QUR'ĀN";
struktur per surah berbeda: "WORD STUDY AND EXPLANATION" + esai, bukan
"Text and Translation" + "Explanation" ala Saleem). Pindaian itu hanya
memuat **cetak hlm. 60–158** (PDF hlm. 8 ≈ cetak 60; PDF hlm. 97 = cetak
158): tafsir basmalah dan QS 1 (cetak 60–88), lalu QS 2 dari halaman judul
(cetak 88) sampai sekitar awal 2:20 (cetak 158). Cetak hlm. 1–59 (termasuk
bagian pembuka QS 1) dan hlm. 159 ke atas (sisa QS 2) TIDAK ada di berkas
ini. Upaya OCR lokal tidak dapat dijalankan: `tesseract` tidak terpasang dan
`apt-get install tesseract-ocr` gagal ("Unable to locate package") — dan
tidak diperlukan, karena baca-visual langsung berhasil untuk QS 2 (§3/A1).
**Vol. 3 — isi sebenarnya:** berkas 100 MB, 511 hlm. PDF, 511 `\f` di
ekstrak `vol3.txt`. Lapis teks hanya sampai PDF hlm. 401 (akhir tafsir QS 8:
"This brings us to an end of the explanation of this sūrah… Lahore, 19
February 1969"). PDF hlm. 402–511 KOSONG: 0 karakter teks (`pdftotext`) DAN
0 gambar (`pdfimages -list -f 402 -l 511` — hanya header, tanpa entri).
Produsen berkas: "PDFill PDF Editor 15.0". Jadi nama berkas
"sura_06_through_09" tidak sesuai isi: QS 9 tidak ada di berkas ini sama
sekali (bukan sekadar tanpa lapis teks — halamannya kosong). QS 6–8
lengkap dalam lapis teks.

Judul bagian analisis bervariasi menurut jilid/surah: "Analysis of Meanings"
(QS 6, 7, 8 — Saleem, Vol. 3); "AN OVERVIEW OF THE CONTENTS OF THE SŪRAH"
(QS 2 — Kayani, Vol. 1). Semuanya bagian yang sama fungsinya (pembagian
wacana Islahi) dan semuanya dikutip apa adanya di tiap entri. Tema tiap
bagian diringkas dalam bahasa Indonesia dari teks Islahi langsung; kutipan
Inggris kunci dicantumkan bila menjadi bukti rentang.

## 3. Usulan per surah (A1–A4) — temuan + bukti + teks usulan putusan

### A1. QS 2 al-Baqarah — 6 bagian, DIBACA PENUH (visual) → usulan (dengan caveat edisi)

- Sumber: Islahi, *Tadabbur-i Qur'an*, terj. Inggris **Kayani**,
  *Pondering over the Qur'ān*, Vol. 1 — "AN OVERVIEW OF THE CONTENTS OF THE
  SŪRAH". PDF hlm. 35–38, cetak hlm. 92–95. Dibaca penuh secara visual:
  pemetaan 100 dpi (PDF hlm. 8–97) lalu verifikasi tiap judul bagian pada
  200 dpi (PDF hlm. 35–38). Kalimat kunci pengantar: "In our view, this
  sūrah, so far as its subject-matter is concerned, contains an introduction,
  four sections and an epilogue."
- Enam bagian: (1) **1–39** Pendahuluan — siapa yang beriman dan siapa yang
  tidak; keraguan dan keberatan penentang; kisah Adam–Setan sebagai cermin
  kontroversi Islam vs para penentangnya; (2) **40–121** Hanya melalui iman
  dan amal — Bani Israil diajak beriman pada Nabi yang ummi; kehormatan
  hanya lewat iman dan amal saleh, bukan nasab; sejarah Yahudi (40–46
  sabar dan salat; 47–63 peringatan; 64–121 rincian sejarah); (3) **122–162**
  Kisah Nabi Ibrahim — pembangunan Ka'bah, doa untuk umat yang tunduk,
  umat pertengahan, kiblat Ka'bah (bukan Bayt al-Maqdis); (4) **163–242**
  Hukum dan perintah — tauhid (163–176), salat dan zakat (177), qisas
  (178–179), wasiat (180–182), puasa (183–187), larangan makan haram/suap
  (188), haji, jihad dan infak (189–218), larangan khamr dan judi, urusan
  anak yatim (219–221), nikah-cerai dan hak perempuan (222–242);
  (5) **243–283** Jihad dan infak di jalan Allah — merebut Ka'bah; riba
  dilarang; adab berinfak dan utang-piutang; (6) **284–286** Penutup —
  tanggung jawab umat Islam sebagai pemegang amanah Kitab yang dulu
  diberikan kepada Ahli Kitab lalu gagal mereka pikul.
- Ubin: 39+82+41+80+41+3 = 286 = total Tanzil QS 2. **OK.**
- Silang tafsir: edisi Kayani tidak memakai judul "Section …: Verses (…)"
  seperti edisi Saleem — silang yang tersedia adalah tafsir ayat-demi-ayat
  yang dimulai tepat setelah Overview (PDF hlm. 39: teks-terjemahan 2:1–5;
  PDF hlm. 40, cetak 98: "WORD STUDY AND EXPLANATION" 2:1 Alif Lām Mīm),
  konsisten dengan Overview sebagai pembuka tafsir surah. Sub-rentang prosa di dalam bagian (2) dan (4)
  dicatat sebagai rincian, BUKAN segmen model: 40–46 + 47–63 + 64–121 = 82
  (mengubin 40–121); 163–176 + 177 + 178–179 + 180–182 + 183–187 + 188 +
  189–218 + 219–221 + 222–242 = 80 (mengubin 163–242 secara angka, tetapi
  "pilgrimage" disebut tanpa rentang eksplisit di antara 188 dan 189–218 —
  dicatat jujur, tidak dipakai sebagai segmen).
- Catatan hubungan: TIDAK ada kalimat pasangan eksplisit ("counterpart")
  untuk QS 2 di bagian yang dibaca. Yang ada hanya kaitan tematik: esai
  Fatihah "RELATIONSHIP WITH SUBSEQUENT SŪRAHS" (cetak hlm. 87): hubungan
  Fatihah→Baqarah seperti "a supplication and the response it evokes"
  (doa "Guide us on the straight way" dijawab "Alif Lām Mīm. This is the
  Book… a guidance"); dan "THE CENTRAL THEME OF THE SŪRAH" (cetak hlm.
  91): "Whereas sūrah al-Fātiḥah refers to belief in Allāh, sūrah
  al-Baqarah underscores the need for belief in prophethood." Keduanya
  dicatat sebagai kaitan tematik, BUKAN klaim pasangan — tidak ada usulan
  perubahan pasangan.
- Status kini: QS 2 punya model live `baqarah` (Farrin 2014, 7 bagian,
  TERVALIDASI). Usulan ini model tambahan, tidak mengubah model itu.
- **Caveat edisi (lihat §6.1):** sumber A1 adalah terjemahan Kayani, bukan
  Saleem. Pembagian 6 bagian ini adalah analisis Islahi sendiri ("In our
  view, this sūrah…"), dibaca penuh dan mengubin — tetapi seluruh model
  Islahi Gelombang 6–8 memakai edisi Saleem. Bila pengguna menolak Kayani
  sebagai saksi atribusi, A1 masuk sebagai DRAF sampai Vol. 1 edisi Saleem
  dibaca (bukan gugur sepenuhnya).

> **A1. QS 2 al-Baqarah — model sekuensial Islahi (6 bagian) MASUK sebagai
> model baru `baqarahIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa
> pusat (DIAJUKAN 2026-12-02; Gelombang 9 Tim A — menunggu putusan pengguna;
> nomor §9A diisi koordinator, mulai 188).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris Kayani
> (*Pondering over the Qur'ān*, Vol. 1) — "AN OVERVIEW OF THE CONTENTS OF
> THE SŪRAH": enam bagian — **dibaca penuh 2026-12-02** secara visual dari
> PDF lokal Vol. 1
> (`hidden_files/islahi-pdfs/_vol_1_sura_01_through_02.pdf`, PDF hlm.
> 35–38, cetak hlm. 92–95; md5 `c5fb9ef286116c0b40fd72ff356b549d`).
> Enam bagian: (1) 1–39 Pendahuluan (siapa beriman/tidak; kisah Adam–Setan);
> (2) 40–121 hanya iman dan amal (Bani Israil; sejarah Yahudi);
> (3) 122–162 kisah Nabi Ibrahim (Ka'bah, umat pertengahan, kiblat);
> (4) 163–242 hukum dan perintah (tauhid, salat, zakat, qisas, wasiat,
> puasa, haji, jihad, nikah); (5) 243–283 jihad dan infak (riba dilarang);
> (6) 284–286 penutup (amanah Kitab beralih ke umat Islam). Model ini
> **sekuensial**: `pivotIndex: -1`, tanpa klaim pusat. Label TERVALIDASI
> (atribusi) mengikuti preseden yang sama dengan Gelombang 6–8 — atribusi
> terverifikasi dari primer yang dibaca langsung, bukan kebenaran skema.
> **Caveat edisi:** sumber ini terjemahan Kayani, bukan Saleem (lihat §6.1);
> bila pengguna menolak Kayani sebagai saksi, butir ini masuk sebagai DRAF
> sampai Vol. 1 edisi Saleem dibaca. **Tidak berubah:** model `baqarah`
> Farrin 2014 yang ada tidak berubah. **Alternatif:** masuk sebagai DRAF
> bila pengguna menilai satu saksi belum cukup. **Caveat tombol/UI:** lihat
> §0 — lapisan data saja; tombol = perbaikan terpisah (§9A 142).
> **Verifikasi pasca-penerapan (wajib):** kunci `baqarahIslahi` 1×; 6 segmen
> dengan rentang di atas; hero 165 → 166 (bila hanya butir ini) / 169
> (bila A1–A4 semua). **Status penerapan: BELUM DITERAPKAN —
> proposal-only.**

### A2. QS 6 al-An'am — 28 bagian, DIBACA PENUH → usulan

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah al-An‘ām —
  Vol. 3, PDF hlm. 2–6, cetak hlm. 2–6. "Analysis of Meanings". Dibaca
  penuh: 206 baris ekstrak (baris 92–297 berkas `vol3.txt`).
- 28 bagian (rentang + tema): (1) **1–5** argumen tauhid dan akhirat; heran
  atas penolakan Quraisy; (2) **6–7** azab atas pendusta rasul; sejarah awal
  Arab; (3) **8–11** mukjizat terbesar pun tak meyakinkan penentang;
  (4) **12–13** segala milik Allah; rahmat mewajibkan Hari Kiamat;
  (5) **14–18** berlepas dari syirik; baik-buruk di tangan Allah;
  (6) **19–24** kesaksian Allah atas tauhid; Ahli Kitab yang benar tahu;
  (7) **25–32** penentang hanya mendengar untuk membantah; penyesalan di
  neraka; (8) **33–39** hiburan bagi Nabi; kesabaran para rasul;
  (9) **40–50** tuntutan tanda azab; umat terdahulu ditimpa musibah;
  (10) **51–55** peringatan hanya bagi yang takut; jangan usir mukmin
  miskin; (11) **56–67** proklamasi berlepas dari syirik; azab di tangan
  Allah; (12) **68–70** abaikan penentang yang mengejek;
  (13) **71–73** jangan sesat setelah petunjuk jelas;
  (14) **74–83** hujah Ibrahim kepada kaumnya; (15) **84–90** para nabi dan
  petunjuk mereka; (16) **91–92** bantahan Yahudi; (17) **93–94** bantahan
  pengaku wahyu palsu; (18) **95–99** tanda tauhid dari alam;
  (19) **100–105** bantahan syirik; (20) **106–108** pegang wahyu; jangan
  caci sesembahan mereka; (21) **109–111** sumpah penentang: mukjizat pun
  takkan membuat mereka beriman; (22) **112–117** setan jin-manusia
  menyesatkan; (23) **118–123** makanan halal; bid'ah haramkan makanan;
  (24) **124–127** bantahan sombong yang menuntut wahyu;
  (25) **128–135** pengakuan sesat di akhirat; peringatan bagi Quraisy;
  (26) **136–144** bantahan praktik musyrik (haramkan tanaman/hewan, kurban
  manusia); (27) **145–154** yang diharamkan dalam agama Ibrahim dan Musa;
  (28) **155–165** penutup: penyampaian kebenaran yang tuntas melalui
  Qur'an.
- Ubin: 5+2+4+2+5+6+8+7+11+5+12+3+3+10+7+2+2+5+6+3+3+6+6+4+8+9+10+11 = 165
  = total Tanzil QS 6. **OK.**
- Silang tafsir: Section 1: 1–11 (= 1–5 + 6–7 + 8–11); II: 12–32
  (= 12–13 + 14–18 + 19–24 + 25–32); "Section II" (sic — seharusnya III):
  33–50 (= 33–39 + 40–50); III: 51–55; IV: 56–67; V: 68–73 (= 68–70 +
  71–73); VI: 74–90 (= 74–83 + 84–90); VII: 91–94 (= 91–92 + 93–94);
  VIII: 95–108 (= 95–99 + 100–105 + 106–108); IX: 109–117 (= 109–111 +
  112–117); X: 118–140 (= 118–123 + 124–127 + 128–135 + 136–140);
  XI: 141–165 (= 141–144 + 145–154 + 155–165). Rentang cocok persis;
  hanya penomoran bagian tafsir yang tergelincir (II tertulis dua kali) dan
  Analysis 136–144 terbelah di batas X|XI (pengelompokan tafsir saja,
  bukan cacat rentang).
- Catatan pasangan: DUA saksi dari sisi QS 6 — tafsir ay. 6: "Details will
  be found in Sūrah al-A‘rāf the next sūrah, which forms its counterpart";
  tafsir ay. ~45: "These details will be found in the next sūrah, which is
  a counterpart of the current one." Ditambah saksi dari sisi QS 7 (lihat
  A3). Mendukung lapisan pasangan 6↔7 yang sudah dikenal (dossier pasangan
  Islahi), bukan usulan baru. Pendahuluan Bab 2 (PDF hlm. 1–2): Bab 2
  terdiri dari empat surah (6, 7, 8, 9) — "all four of these sūrahs are
  arranged in a very meaningful sequence".
- Status kini: QS 6 belum punya model apa pun di prototipe.

> **A2. QS 6 al-An'am — model sekuensial Islahi (28 bagian) MASUK sebagai
> model baru `anamIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa pusat
> (DIAJUKAN 2026-12-02; Gelombang 9 Tim A — menunggu putusan pengguna;
> nomor §9A diisi koordinator, mulai 188).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah al-An‘ām — "Analysis of Meanings": 28 bagian — **dibaca penuh
> 2026-12-02** dari PDF lokal Vol. 3
> (`hidden_files/islahi-pdfs/_vol_3_sura_06_through_09.pdf`, PDF hlm. 2–6,
> cetak hlm. 2–6; md5 `97c26bc3f3240c9caa4dea7f3e4ccfb9`). 28 bagian:
> (1) 1–5 argumen tauhid/akhirat; (2) 6–7 azab pendusta rasul; (3) 8–11
> mukjizat tak meyakinkan; (4) 12–13 milik Allah, rahmat, Kiamat;
> (5) 14–18 berlepas dari syirik; (6) 19–24 kesaksian Allah; (7) 25–32
> penentang membantah; (8) 33–39 hiburan Nabi; (9) 40–50 tuntutan tanda
> azab; (10) 51–55 peringatan bagi yang takut; (11) 56–67 berlepas dari
> syirik; (12) 68–70 abaikan pengejek; (13) 71–73 jangan sesat;
> (14) 74–83 hujah Ibrahim; (15) 84–90 para nabi; (16) 91–92 bantahan
> Yahudi; (17) 93–94 wahyu palsu; (18) 95–99 tanda alam; (19) 100–105
> bantahan syirik; (20) 106–108 pegang wahyu; (21) 109–111 sumpah penentang;
> (22) 112–117 setan menyesatkan; (23) 118–123 makanan halal;
> (24) 124–127 bantahan sombong; (25) 128–135 pengakuan di akhirat;
> (26) 136–144 praktik musyrik; (27) 145–154 yang diharamkan;
> (28) 155–165 penutup (penyampaian tuntas). Model ini **sekuensial**:
> `pivotIndex: -1`, tanpa klaim pusat. Label TERVALIDASI (atribusi)
> mengikuti preseden yang sama dengan A1. Catatan pasangan: Islahi
> menyatakan QS 7 pasangan QS 6 (dua saksi dari sisi QS 6 + satu dari sisi
> QS 7). **Tidak berubah:** tidak ada model QS 6 sebelumnya.
> **Alternatif:** masuk sebagai DRAF bila pengguna menilai satu saksi belum
> cukup. **Caveat tombol/UI:** lihat §0. **Verifikasi pasca-penerapan
> (wajib):** kunci `anamIslahi` 1×; 28 segmen dengan rentang di atas; hero
> 165 → 166 / 169. **Status penerapan: BELUM DITERAPKAN — proposal-only.**

### A3. QS 7 al-A'raf — 12 bagian, DIBACA PENUH → usulan

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah al-A‘rāf —
  Vol. 3, PDF hlm. 160–163, cetak hlm. 1–4. "Analysis of Meanings".
  Dibaca penuh: 143 baris ekstrak (baris 10177–10319 berkas `vol3.txt`,
  termasuk kalimat pengantar "We now present an analysis of the meanings
  of the sūrah so that the whole of it can be viewed at a glance.").
- 12 bagian: (1) **1–9** tugas Nabi: beri peringatan lewat Kitab; timbangan
  amal di Hari Kiamat; (2) **10–25** kekuasaan di bumi karunia Allah; kisah
  Adam–Setan (ancaman menyesatkan keturunan Adam); (3) **26–30** pakaian
  ketakwaan ditanggalkan karena taat pada Setan; tawaf telanjang di
  Baitullah; (4) **31–34** yang halal/haram; ajal kehancuran tiap umat;
  (5) **35–43** janji bagi pengikut rasul; surga vs neraka;
  (6) **44–53** penghuni surga–neraka saling berseru; Ashab al-A'raf;
  (7) **54–58** Allah pencipta-pengatur alam; tanda kebangkitan;
  (8) **59–93** kisah Nuh, Hud, Salih, Lut, Syu'aib — umat yang
  membuat kerusakan dimusnahkan; (9) **94–102** pelajaran dari kisah-kisah
  itu; hati yang terkunci; (10) **103–136** kisah Musa–Fir'aun;
  (11) **137–171** sejarah Bani Israil; kesempatan terakhir;
  (12) **172–206** penutup: perjanjian fitrah; ancaman azab; sabar dan
  zikir.
- Ubin: 9+16+5+4+9+10+5+35+9+34+35+35 = 206 = total Tanzil QS 7. **OK.**
- Silang tafsir: Section I: 1–9; II: 10–25; III: 26–43 (= 26–30 + 31–34 +
  35–43); IV: 44–53; V: 54–58; VI: 59–93; VII: 94–102; "Section VII" (sic
  — seharusnya VIII): 103–171 (= 103–136 + 137–171); VIII: 172–206.
  Rentang cocok persis; hanya penomoran bagian tafsir yang tergelincir
  (VII tertulis dua kali).
- Catatan pasangan: pendahuluan QS 7: "This sūrah is the counterpart of
  Sūrah al-An‘ām, the previous sūrah. The element of warning pervades it
  as opposed to element of preaching in the previous sūrah." — mendukung
  lapisan pasangan 6↔7 yang sudah dikenal, bukan usulan baru.
- Status kini: QS 7 belum punya model apa pun di prototipe.

> **A3. QS 7 al-A'raf — model sekuensial Islahi (12 bagian) MASUK sebagai
> model baru `arafIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa pusat
> (DIAJUKAN 2026-12-02; Gelombang 9 Tim A — menunggu putusan pengguna;
> nomor §9A diisi koordinator, mulai 188).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah al-A‘rāf — "Analysis of Meanings": 12 bagian — **dibaca penuh
> 2026-12-02** dari PDF lokal Vol. 3 (PDF hlm. 160–163, cetak hlm. 1–4;
> md5 `97c26bc3f3240c9caa4dea7f3e4ccfb9`). 12 bagian: (1) 1–9 peringatan
> lewat Kitab, timbangan amal; (2) 10–25 kekuasaan di bumi, Adam–Setan;
> (3) 26–30 pakaian ketakwaan; (4) 31–34 halal/haram, ajal umat;
> (5) 35–43 janji pengikut rasul; (6) 44–53 surga–neraka, Ashab al-A'raf;
> (7) 54–58 pencipta-pengatur alam; (8) 59–93 kisah Nuh–Syu'aib;
> (9) 94–102 pelajaran kisah; (10) 103–136 Musa–Fir'aun;
> (11) 137–171 sejarah Bani Israil; (12) 172–206 penutup (perjanjian
> fitrah, sabar, zikir). Model ini **sekuensial**: `pivotIndex: -1`, tanpa
> klaim pusat. Label TERVALIDASI (atribusi) mengikuti preseden yang sama
> dengan A1. Catatan pasangan: Islahi menyatakan QS 7 pasangan QS 6.
> **Tidak berubah:** tidak ada model QS 7 sebelumnya. **Alternatif:** masuk
> sebagai DRAF bila pengguna menilai satu saksi belum cukup. **Caveat
> tombol/UI:** lihat §0. **Verifikasi pasca-penerapan (wajib):** kunci
> `arafIslahi` 1×; 12 segmen dengan rentang di atas; hero 165 → 166 / 169.
> **Status penerapan: BELUM DITERAPKAN — proposal-only.**

### A4. QS 8 al-Anfal — 20 bagian, DIBACA PENUH → usulan

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris (Saleem), Sūrah al-Anfāl —
  Vol. 3, PDF hlm. 322–326, cetak hlm. 2–6. "Analysis of Meanings".
  Dibaca penuh: 256 baris ekstrak (baris 20441–20696 berkas `vol3.txt`).
- 20 bagian: (1) **1–4** pertanyaan ghanimah; sifat mukmin sejati;
  (2) **5–8** kelemahan saat berangkat ke Badar (takut pasukan Quraisy,
  ingin rampas kafilah); (3) **9–14** pertolongan gaib di Badar (seribu
  malaikat, tidur, hujan); (4) **15–18** jangan lari dari medan perang;
  (5) **19** peringatan langsung bagi Quraisy (satu ayat);
  (6) **20–23** taat kepada Allah dan Rasul; (7) **24–26** dakwah adalah
  kehidupan hati; jangan ragu; (8) **27–29** jangan khianati amanah;
  harta-anak ujian; (9) **30–37** rencana Quraisy gagal; tuntutan azab;
  salat ejekan mereka; (10) **38–40** seruan berhenti bagi kafir; perang
  hingga fitnah berakhir; (11) **41–44** jawaban rinci soal ghanimah;
  skenario Allah di Badar; (12) **45–46** nasihat perang mendatang: ingat
  Allah, taat, sabar; (13) **47–49** jangan seperti musyrik yang sombong;
  Setan lari; (14) **50–54** kekalahan Badar baru cicilan kehinaan; sunah
  Allah atas Fir'aun; (15) **55–62** jangan lunak pada pengkhianat
  perjanjian; perkuat militer; damai bila mereka mau; (16) **63–65**
  penghiburan: sedikit pengikut cukup (20 lawan 200);
  (17) **66** keringanan: kini 1 lawan 2 (satu ayat); (18) **67–69**
  jawaban atas celaan soal tawanan dan rampasan; (19) **70** kabar bagi
  tawanan Badar (satu ayat); (20) **71–75** persaudaraan Muhajirin–Anshar;
  hak berdasarkan iman dan hijrah.
- Ubin: 4+4+6+4+1+4+3+3+8+3+4+2+3+5+8+3+1+3+1+5 = 75 = total Tanzil QS 8.
  **OK.**
- Silang tafsir: Section I: 1–8 (= 1–4 + 5–8); II: 9–19 (= 9–14 + 15–18 +
  19); III: 20–28 (= 20–23 + 24–26 + 27–28); IV: 29–40 (= 29 + 30–37 +
  38–40); V: 41–49 (= 41–44 + 45–46 + 47–49); "Section V" (sic —
  seharusnya VI): 50–58 (= 50–54 + 55–58); VI: 59–66 (= 59–62 + 63–65 +
  66); VII: 67–71 (= 67–69 + 70 + 71); VIII: 72–75 (= 72–75). Rentang
  cocok persis; hanya penomoran bagian tafsir yang tergelincir (V tertulis
  dua kali) dan dua Analysis terbelah di batas tafsir (27–29 di III|IV;
  71–75 di VII|VIII — pengelompokan tafsir saja, bukan cacat rentang).
- Catatan pasangan: tidak ada kalimat pasangan eksplisit di bagian yang
  dibaca (pendahuluan QS 8 — "Theme" — membahas penataan mukmin sebagai
  entitas tersendiri dan persiapan jihad; tidak menyebut "counterpart").
  Tidak diklaim apa pun.
- Status kini: QS 8 punya model live `anfal` (TERVALIDASI). Usulan ini
  model tambahan, tidak mengubah model itu.

> **A4. QS 8 al-Anfal — model sekuensial Islahi (20 bagian) MASUK sebagai
> model baru `anfalIslahi`, TERVALIDASI (atribusi), BUKAN cincin, tanpa
> pusat (DIAJUKAN 2026-12-02; Gelombang 9 Tim A — menunggu putusan pengguna;
> nomor §9A diisi koordinator, mulai 188).**
> Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i Qur'ān*, terj. Inggris (Saleem),
> Sūrah al-Anfāl — "Analysis of Meanings": 20 bagian — **dibaca penuh
> 2026-12-02** dari PDF lokal Vol. 3 (PDF hlm. 322–326, cetak hlm. 2–6;
> md5 `97c26bc3f3240c9caa4dea7f3e4ccfb9`). 20 bagian: (1) 1–4 ghanimah,
> sifat mukmin; (2) 5–8 kelemahan ke Badar; (3) 9–14 pertolongan gaib;
> (4) 15–18 jangan lari; (5) 19 peringatan Quraisy; (6) 20–23 taat;
> (7) 24–26 dakwah adalah kehidupan; (8) 27–29 amanah; (9) 30–37 rencana
> Quraisy gagal; (10) 38–40 seruan berhenti; (11) 41–44 jawaban ghanimah;
> (12) 45–46 nasihat perang; (13) 47–49 jangan sombong; (14) 50–54 cicilan
> kehinaan; (15) 55–62 pengkhianat perjanjian; (16) 63–65 20 lawan 200;
> (17) 66 keringanan 1 lawan 2; (18) 67–69 tawanan dan rampasan;
> (19) 70 kabar tawanan; (20) 71–75 persaudaraan Muhajirin–Anshar. Model
> ini **sekuensial**: `pivotIndex: -1`, tanpa klaim pusat. Label
> TERVALIDASI (atribusi) mengikuti preseden yang sama dengan A1. Catatan
> pasangan: tidak ada kalimat pasangan eksplisit di bagian yang dibaca.
> **Tidak berubah:** model `anfal` yang ada tidak berubah. **Alternatif:**
> masuk sebagai DRAF bila pengguna menilai satu saksi belum cukup.
> **Caveat tombol/UI:** lihat §0. **Verifikasi pasca-penerapan (wajib):**
> kunci `anfalIslahi` 1×; 20 segmen dengan rentang di atas; hero 165 → 166
> / 169. **Status penerapan: BELUM DITERAPKAN — proposal-only.**

## 4. Catatan lain (bukan usulan)

- **QS 8 "Theme": inkonsistensi penomoran bab di sumber.** Pendahuluan QS 8
  (PDF hlm. 321) menulis: "This is the third sūrah of the fourth chapter."
  Ini bertentangan dengan pendahuluan Bab 2 (PDF hlm. 1): "From Sūrah
  al-An‘ām begins Chapter 2, and consists of four sūrahs" — QS 8 adalah
  surah ketiga Bab 2, bukan Bab 4. Kemungkinan salah ketik/terjemah dalam
  edisi Saleem, atau "chapter" di sini memakai penghitungan lain yang tidak
  dijelaskan. Dicatat apa adanya; tidak memengaruhi rentang Analysis QS 8
  (A4) dan tidak butuh putusan.
- **QS 1 — apa yang ADA di berkas Vol. 1 (arsip, bukan usulan):** cetak
  hlm. 60–88 memuat tafsir basmalah ("HISTORICAL BACKGROUND", "A PRAYER"),
  tafsir QS 1 ay. 1–7, lalu esai "AN INTRODUCTION TO THE QUR'ĀN" (cetak
  hlm. 85–87) termasuk "RELATIONSHIP WITH SUBSEQUENT SŪRAHS" (cetak hlm.
  87): Fatihah→Baqarah seperti doa dan jawabannya; "Sūrah Āli ‘Imrān can
  be seen in a similar light… these two lengthy sūrahs are placed
  immediately after sūrah al-Fātiḥah [and] clearly shows that they both
  elucidate the acceptance of the supplication made in al-Fātiḥah."
  Kaitan tematik 1→2 dan 1→3 ini dicatat sebagai konteks — BUKAN klaim
  pasangan, dan tidak dipakai sebagai dasar usulan apa pun ronde ini.
- **QS 2 — cakupan tafsir ayat-demi-ayat di berkas Vol. 1:** tafsir
  "WORD STUDY AND EXPLANATION" QS 2 baru sampai sekitar awal 2:20 pada
  cetak hlm. 158 (akhir berkas). Jadi berkas ini tidak dapat dipakai untuk
  tafsir ayat QS 2 di luar 2:1–~20 — tetapi Overview-nya (A1) lengkap dan
  tidak bergantung pada itu.
- **Cacat kecil yang dicatat jujur (tidak memengaruhi ubin, tidak butuh
  putusan):** penomoran bagian tafsir tergelincir di QS 6 ("Section II" dua
  kali), QS 7 ("Section VII" dua kali), QS 8 ("Section V" dua kali);
  Analysis 136–144 (QS 6), 27–29 dan 71–75 (QS 8) terbelah di batas bagian
  tafsir (pengelompokan kasar tafsir vs Analysis — pola yang sama dengan
  QS 18 Gelombang 8, Analysis 32–49 dipecah dua di tafsir).

## 5. Terblokir — 2 surah

| Surah | Sebab | Rute |
|---|---|---|
| QS 1 al-Fatihah | Analysis tidak ada di berkas Vol. 1: berkas hanya memuat cetak hlm. 60–158; bagian pembuka QS 1 (cetak hlm. <60, tempat Overview/Analysis QS 1 bila ada) tidak ada; di hlm. 60–88 yang ada hanya tafsir basmalah, tafsir ay. 1–7, dan esai — tidak ada pembagian bernomor ayat untuk QS 1 | (a) Vol. 1 edisi Saleem (QS 1–2) berlapis-teks dari item archive.org yang sama, bila ada; atau (b) Vol. 1 Kayani lengkap (cetak hlm. 1–59+) — keduanya butuh berkas baru/unduhan, di luar mandat ronde ini (tanpa browser/unduhan). JANGAN menurunkan rentang dari prosa esai "An introduction to the Qur'ān" — esai itu tidak memberi pembagian ayat. |
| QS 9 at-Tawbah | Surah tidak ada di berkas Vol. 3: isi teks berakhir di akhir QS 8 (PDF hlm. 401); PDF hlm. 402–511 kosong — tanpa teks DAN tanpa gambar (verifikasi ganda `pdftotext` + `pdfimages`) | Vol. 3 lengkap (dengan QS 9) dari item archive.org yang sama, atau Vol. 3 edisi Saleem dari sumber lain — butuh berkas baru/unduhan, di luar mandat ronde ini. JANGAN mengada-ada rentang. |

QS 1 dan QS 9 bukan "tidak diusulkan karena batas brief" — keduanya
TERBLOKIR karena sumbernya tidak memberi pembagian. Model live `fatihah`
dan `taubah` tidak berubah.

## 6. Putusan-dalam-putusan (bagian dari persetujuan batch)

| # | Surah | Soal | Putusan yang diminta |
|---|---|---|---|
| 1 | QS 2 (A1) | **Edisi sumber: Kayani, bukan Saleem.** Seluruh model Islahi Gelombang 6–8 memakai edisi Saleem; A1 memakai *Pondering over the Qur'ān* (terj. Kayani). Pembagiannya adalah analisis Islahi sendiri, dibaca penuh, mengubin 286 — tetapi saksi atripsinya beda penerjemah. | Bila pengguna **menerima Kayani sebagai saksi** atribusi Islahi: A1 masuk TERVALIDASI (atribusi). Bila **menolak**: A1 masuk sebagai **DRAF** sampai Vol. 1 edisi Saleem dibaca (bukan gugur sepenuhnya — rentangnya tetap Islahi, hanya saksinya yang ditahan). |

**Tidak ada koreksi label cetak ronde ini.** Keempat pembagian yang
diusulkan mengubin penuh persis seperti tertulis (QS 2: 6 bagian; QS 6:
28; QS 7: 12; QS 8: 20) — tidak ada label tumpang tindih, duplikat, atau
mustahil seperti "(11-22)" Gelombang 8 atau "(34-67)" Gelombang 7. Yang
ada hanya cacat penomoran bagian tafsir dan pembelahan pengelompokan
(§4) — keduanya tidak memengaruhi ubin dan tidak butuh putusan.

## 7. Verifikasi pengubinan (§7)

Dihitung programatik dari `hidden_files/tanzil/quran-uthmani-txt2.txt`
(jumlah ayat per surah) dan rentang tiap usulan:

| Surah | Segmen | Jumlah ayat (ubin) | Tanzil | Kontigu (tanpa celah/tumpang) |
|---|---|---|---|---|
| QS 2 | 6 | 286 | 286 | OK |
| QS 6 | 28 | 165 | 165 | OK |
| QS 7 | 12 | 206 | 206 | OK |
| QS 8 | 20 | 75 | 75 | OK |
| QS 1 | — | — | 7 | TERBLOKIR (§5.1) |
| QS 9 | — | — | 129 | TERBLOKIR (§5.2) |
| **Total** | **66** | **732** | **732** | **4/4 OK** |

Silang judul bagian tafsir (di bawah tiap Analysis, edisi Saleem) cocok
dengan label Analysis di QS 6, 7, 8 — pengelompokan yang lebih kasar
(beberapa bagian Analysis digabung dalam satu judul tafsir) konsisten di
ketiganya; rincian per surah di §3. QS 2 (edisi Kayani) tidak punya judul
"Section" — silangnya adalah struktur "WORD STUDY AND EXPLANATION" yang
dimulai tepat setelah Overview (lihat §3/A1).

## 8. Dampak angka bila A1–A4 disetujui semua apa adanya

- Hero: 165 → **169 model** (+4, semuanya sekuensial Islahi baru).
- Hijau: 100 → **104** (50 `validated` + 54 `validatedAttr`).
- DRAF: tetap 63. SEBAGIAN TERVALIDASI: tetap 2 (Nur 6/8, Mu'minun 5/8).
- RING_FOR_SURAH: tidak berubah (76 kunci) — tidak ada model cincin baru;
  QS 6 dan QS 7 tetap tanpa kunci RING_FOR_SURAH (model Islahi tambahan
  bukan model utama cincin).
- Model Islahi tanpa tombol UI menjadi 49 (45 dari Gelombang 6–8 + 4 dari
  gelombang ini) — caveat §0 tetap berlaku sampai perbaikan tombol
  disetujui terpisah.
- Tidak ada model lama yang berubah status; tidak ada model yang dihapus.
- **Varian angka bila §6.1 diputus "Kayani tidak diterima":** A1 masuk
  sebagai DRAF — hero tetap 169, hijau 103 (50 + 53), DRAF 64.

## 9. Batasan dan yang tidak dilakukan

- Proposal-only: tidak ada edit prototipe, tanpa push GitHub, tanpa email,
  tanpa Agent37, tanpa penambahan daftar ILL, tanpa akses ulang berkas lain,
  tanpa unduhan baru, tanpa live browser.
- QS 3, 4, 5 (Vol. 2) tidak disentuh — bukan tugas ronde ini.
- QS 1 dan QS 9 dicatat TERBLOKIR (§5) — tidak ada rentang yang diturunkan
  dari prosa dan tidak ada rentang yang diada-adakan.
- QS 2 diusulkan dari edisi Kayani dengan caveat eksplisit (§6.1) — bukan
  disamarkan sebagai edisi Saleem.
- Tidak dipakai: AlQuranCloud/quran-uthmani; tidak ada salinan tatweel dari
  Quran.com; Arab (bila dikutip di laporan ini) tidak dikutip dari sumber
  Arab — semua kutipan di atas adalah terjemahan Inggris Islahi (Saleem /
  Kayani).
- Sumber gratis/legal saja: PDF lokal dari item archive.org
  `islahi_tadabbur_al_quran`, sama dengan yang dipakai Gelombang 6–8;
  tidak ada unduhan baru ronde ini.
- Keterbatasan yang dicatat jujur: (a) status terjemahan tiap usulan tidak
  diverifikasi dari live (§0); (b) QS 2 dibaca visual dari render PNG
  (bukan lapis teks) — judul tiap bagian diverifikasi pada 200 dpi, tetapi
  pembacaan visual tetap satu pembaca tanpa lapis teks yang dapat
  di-`grep`; (c) "status kini" per surah (§1) diambil dari standar-korpus
  §9A + RING_FOR_SURAH live, bukan dari pembacaan penuh artefak live ronde
  ini — builder wajib memverifikasi kunci dan jangkar live sebelum
  menerapkan; (d) Vol. 1 dinyatakan Kayani dari judul lari dan struktur
  isinya — nama penerjemah "Kayani" mengikuti catatan Fase 3 ("Vol. 1
  (Kayani) partial"); halaman judul/prakata penerjemah Vol. 1 tidak ada di
  berkas ini (cetak hlm. <60 hilang), jadi atribusi edisi ini bertumpu pada
  catatan Fase 3 + bukti internal berkas.
