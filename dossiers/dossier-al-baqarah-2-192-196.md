# Dossier Al-Baqarah — QS 2:192–196 (Juz 2)

**Prototipe Korpus Al-Qur'an — Lab Korpus Al-Qur'an berbahasa Indonesia.**
**Tanggal:** 2026-12-01 · **Status:** DRAF (menunggu validasi manusia).
**Rentang ini 5 ayat, Juz 2** (2:192–196). Kumulatif s.d. 2:191 = 3.540 token;
rentang ini = **130 token**; total s.d. 2:196 = **3.670 token**; Juz 2 berjalan
= **1.177 token**. Nomor D- final: **D-887 s.d. D-964** (78 butir).

## Ringkasan eksekutif

- **Token: 130** (2:192 = 6; 2:193 = 15; 2:194 = 22; 2:195 = 14; 2:196 = 73).
  QAC = Quran.com API v4 (kata saja) = 130, selisih 0 — tidak ada penggabungan
  token pada rentang ini; selisih spasi mentah (143) sepenuhnya 13 tanda waqf
  mandiri (ۖ ×2, ۚ ×7, ۗ ×2, ۛ ×2). Bayna.co 404 kelima ayat. **Kumulatif
  s.d. 2:196 = 3.670 token** (3.540 s.d. 2:191 + 130); **Juz 2 berjalan =
  1.177 token**.
- **Teks Arab terverifikasi programatis dari berkas Tanzil v1.1** (SHA-256 berkas
  identik dengan nilai yang dikunci; koordinator memverifikasi ulang SHA-256
  per ayat: 2:192 `f248c265…`, 2:193 `b7471fa8…`, 2:194 `daf72bef…`, 2:195
  `155d9b90…`, 2:196 `d904a612…`); **39 syaddah, 0 tertukar (total 1.081);
  tatweel ×0 — rantai tanpa tatweel kini 2:190–196 (7 ayat) dan masih
  terbuka**, total tatweel 45. **Tidak ada codepoint baru** vs 2:1–191;
  **tanwin kasrah ×5** (semuanya di 2:196). **2/5 ayat IDENTIK dengan
  `text_uthmani` Quran.com (2:192, 2:195)** — seri identik kini 23; selisih
  hanya 4 sisipan tatweel Quran.com. **Lapisan per-kata Quran.com menambah
  U+06ED/U+06E2 persis seperti AQC** (2/1/1/0/4 dan 0/0/0/0/2) — bukan saksi
  teks tingkat ayat; **U+06E2 muncul pertama kali di lapisan per-kata**
  (*nusukin*, *ayyāmin* 2:196). AQC `quran-uthmani` 1/5 identik (2:195),
  sisipan mīm U+06ED ×8 + U+06E2 ×2; waqf AQC = Tanzil 5/5.
- **2:196 ayat terpanjang di Juz 2 sejauh ini** (641 karakter, 73 token —
  melampaui 2:187, 619/65); di Surah 2 masih di bawah 2:102 (672 karakter,
  74 token). **2:192 (6 token) terikat sebagai ayat terpendek di Surah 2**
  bersama 2:18 dan 2:152 (hanya 2:1 — 1 token — yang lebih pendek).
- **Catatan kaki Kemenag: no. 54 dan 55 (2:194) serta no. 56 dan 57 (2:196)**
  — nomor DAN isi terverifikasi dari payload Bimas (pemetaan nomor↔ayat
  dicek dua arah). Rantai: 53 (2:191) → 54, 55 (2:194) → 56, 57 (2:196).
- **Rukuk 25 (= 2:189–196, 8 ayat) BERAKHIR di 2:196** (ʿain kecil Bimas di
  akhir 2:196, sesuai ramalan handoff); **rukuk 26 dibuka 2:197**;
  **halaman 30 = 2:191–196 (6 ayat)** dan **halaman 31 = 2:197–202 (6
  ayat)** — keduanya terverifikasi lewat `by_page/30` dan `by_page/31`
  (halaman 31 menutup butir terbuka handoff dossier lalu). **Rubʿ 12
  berlanjut; hizb 4 / rubʿ 13 dibuka 2:203** (۞ U+06DE di 2:203,
  diverifikasi koordinator). Daftar ʿain kecil 40 entri terverifikasi persis
  untuk keenam kalinya. **D-138 terverifikasi ulang, ketiga belas kalinya.
  D-654 terkonfirmasi keenam kalinya.**
- **Waqf sama penuh 2/5 ayat (2:192, 2:195).** Bimas **menambah ۗ stl.
  *amintum* (2:196)** — penambahan waqf kedua dalam dua dossier terakhir
  (setelah ۙ 2:187); menukar 4 waqf di 2:196, kedua waqf di 2:194, dan
  satu-satunya waqf di 2:193. Tidak ditemukan pemindahan posisi waqf Bimas
  pada rentang ini. **Tanda ۛ U+06DB muncul lagi di 2:195 (×2) — pertama
  sejak 2:2** — dan sama penuh antara Tanzil dan Bimas. Syaddah Bimas 40 vs
  Tanzil 39 (+1 di 2:193: waw bersyaddah pada *wa-yyakūna*, idgham tanwin)
  — bagian pola sistematis se-Surah 2 (Bimas 1.970 vs Tanzil 1.846, +124).
- **Anotasi: 53 akar berbeda, 55 lema; 52 TERVALIDASI, 1 DRAF** (ʾ-l-h).
  Komposisi: **84 berkonten (75 TERVALIDASI + 9 DRAF) + 46 fungsi + 0 nama
  diri = 130** — rentang kedua berturut-turut tanpa nama diri. **Akar baru:
  8, semuanya TERVALIDASI** (n-h-y, h-l-k, ḥ-ṣ-r, ḥ-l-q, r-ʾ-s, b-l-gh,
  ʾ-dh-y, th-l-th) — verifikasi 0-hit koordinator mencakup seluruh berkas
  dossier/anotasi 2:1–191. **Total akar Baqarah kini 320 (310 TERVALIDASI,
  10 DRAF)**. *Allāh* muncul 9× — terbanyak dalam satu rentang 5 ayat
  sejauh ini — semuanya DRAF. **Saksi ẓarf baru 48–50** (*maʿa* 2:194:21,
  *fa-idhā* 2:196:34, *idhā* 2:196:54 — ketiganya tanpa akar → fungsi);
  saksi bebas berikutnya 51. D-48 tetap KONFLIK.
- **Tafsir seimbang ke-23 berturut-turut** (Hamka, Al-Mishbah, tahlili,
  ringkas 5/5; tidak ada uraian kosong). **Pola ringkas: 5/5 TURUNAN DEKAT
  (SEBAGIAN) — rentang penuh kesembilan berturut-turut** dalam rantai baru;
  terkuat 2:196 (5–6 unsur pokok), terlemah 2:195 (2 unsur pokok, ditambah
  pembanding Al-Mishbah-nya tidak lengkap karena folio 425 hilang).
  F-334 terkonfirmasi lagi 5/5. **Al-Mishbah BERGANTI kelompok: XV berakhir
  195, XVI dibuka 196.** D-328 dipatuhi, tidak ada pertukaran kepala ayat.
  **Folio 425 Al-Mishbah HILANG dari salinan PDF** (folio melompat 424 →
  426) — kutipan Indonesia AYAT 195 + awal uraiannya tidak dapat dibaca
  dari salinan ini; temuan ini sekaligus **menjelaskan anomali folio 427**
  pada dossier lalu (offset PDF-ke-folio bergeser 15→14 karena folio 425
  yang hilang). Blok tahlili TIDAK TAMPIL di litequran.net sesi ini —
  tahlili 192–196 dibaca primer dari surahquran.com (DITERIMA sebagai
  primer sesi ini); **tahlili 191–192 adalah satu blok gabungan "(191,
  192)"** yang dirujuk dari dossier lalu, tidak diulang penuh.
- **Temuan lintas-dossier sesi ini:** (1) koreksi *qātilū fī sabīli llāh*
  (tanpa *wa-*) ada di **3 tempat (2:190, 2:244, 3:167)**, bukan 2 —
  koreksi atas dossier 2:187–191 §3.9, terverifikasi programatis oleh
  koordinator; (2) koreksi metode normalisasi paralelisme (waslah→alif
  DAHULU; hitungan *alladhīna āmanū* 220/26 benar, 237 salah — 17 lebih
  adalah bentuk berawalan *li-*; koordinator mereproduksi 237 lewat pola
  tanpa alif awal); (3) Bimas 2:96 memuat ۛ ×2 — **sudah tercatat di
  dossier 2:96–100 (D-51)**, flag validasi tertutup; (4) halaman 31
  terverifikasi (menutup butir terbuka handoff); (5) folio 425 hilang
  menjelaskan anomali folio 427 (D-867 sebagian tertutup); (6) U+06E2
  pertama kali di lapisan per-kata Quran.com/AQC; (7) syaddah Bimas–Tanzil
  adalah pola sistematis se-Surah 2, bukan penyimpangan satu ayat. D-48
  tetap KONFLIK; tidak ada status DRAF yang diubah menjadi TERVALIDASI.

## §1 — Metadata

| Butir | Isi |
|---|---|
| Surah / Juz | Al-Baqarah (2) / Juz 2 |
| Rentang | QS 2:192–196 (5 ayat) |
| Token rentang | 130 (6/15/22/14/73) |
| Kumulatif s.d. 2:196 | 3.670 token; Juz 2 berjalan 1.177 token |
| Akar Baqarah | 320 (310 TERVALIDASI, 10 DRAF); akar baru sesi ini 8 TERVALIDASI |
| Saksi ẓarf | 48–50 baru; bebas berikutnya 51 |
| Nomor D- | D-887 s.d. D-964 (78 butir) |
| Berkas kerja | `dossier-teks-terjemahan-qs-2-192-196.md` (teks & terjemahan), `anotasi-al-baqarah-2-192-196.md` (anotasi), `tafsir-al-baqarah-2-192-196.md` (tafsir), `validasi-al-baqarah-2-192-196.md` (validasi) |
| Status | DRAF (menunggu validasi manusia) |

## §2 — Standar edisi

Teks Arab dari berkas Tanzil Uthmani v1.1 yang diunduh (SHA-256
`4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`), verifikasi
programatis byte-per-byte; definisi token = token QAC; tanda waqf mandiri
bukan token (D-62). Morfologi QAC Leeds lewat `wordmorphology.jsp`,
disilang Quran.com API v4 dan Bayna.co (Bayna 404 sejak 2:71). Terjemahan
Kemenag Edisi Penyempurnaan 2019 dari bacaan langsung Bimas; JANGAN pakai
Quran.com API resource 33 sebagai saksi 2019 (itu redaksi ketiga). Inggris
Saheeh International. Tafsir Hamka / Quraish Shihab (Al-Mishbah) / Kemenag
(tahlili + ringkas) diringkas kata-kata sendiri; nomor halaman tak
terverifikasi = DRAF; uraian kosong TIDAK BOLEH diisi dari tafsir lain.
Klasifikasi ẓarf PER LOKUS dari halaman morfologi QAC. Qiraat selain Hafs
seluruhnya DRAF; rasm Utsmani vs imla'i belum diputuskan. D-138 (AlQuranCloud
tidak stabil) dan D-328 (kepala ayat Al-Mishbah wajib diperiksa langsung)
tetap berlaku. D-48 tetap KONFLIK.

## §3 — Teks per ayat

### §3.1 — Verifikasi teks Arab Tanzil (byte-per-byte)

- SHA-256 berkas Tanzil: `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — identik dengan nilai yang dikunci.
- **5/5 baris Arab di bawah diekstrak programatis dari berkas Tanzil dan diverifikasi byte-per-byte** (SHA-256 per ayat di §3.2 cocok dengan baris berkas; tidak ada penyalinan dari tampilan/web). Koordinator memverifikasi ulang SHA-256 per ayat secara independen — cocok dengan tabel tim teks.
- **39 syaddah** (2:192 ×3, 2:193 ×5, 2:194 ×7, 2:195 ×5, 2:196 ×19), semuanya berpola kanonik (huruf + syaddah), **0 pola tertukar** — diperiksa programatis per posisi syaddah. Total syaddah 2:1–196 = **1.081** (1.042 s.d. 2:191 + 39).
- **Tatweel ×0 pada rentang ini.** Total tatweel 2:1–196 = **45** (tidak berubah). Rantai ayat tanpa tatweel yang dibuka 2:190–191 (2 ayat) berlanjut menjadi 2:190–196 (7 ayat) dan masih terbuka.
- **Tidak ada codepoint baru** vs 2:1–191 (perbandingan programatis himpunan codepoint 2:192–196 terhadap 2:1–191 menghasilkan himpunan kosong).

### §3.2 — Teks Arab (Tanzil v1.1, salinan persis dari berkas)

#### QS 2:192

فَإِنِ ٱنتَهَوْا۟ فَإِنَّ ٱللَّهَ غَفُورٌ رَّحِيمٌ

#### QS 2:193

وَقَٰتِلُوهُمْ حَتَّىٰ لَا تَكُونَ فِتْنَةٌ وَيَكُونَ ٱلدِّينُ لِلَّهِ ۖ فَإِنِ ٱنتَهَوْا۟ فَلَا عُدْوَٰنَ إِلَّا عَلَى ٱلظَّٰلِمِينَ

#### QS 2:194

ٱلشَّهْرُ ٱلْحَرَامُ بِٱلشَّهْرِ ٱلْحَرَامِ وَٱلْحُرُمَٰتُ قِصَاصٌ ۚ فَمَنِ ٱعْتَدَىٰ عَلَيْكُمْ فَٱعْتَدُوا۟ عَلَيْهِ بِمِثْلِ مَا ٱعْتَدَىٰ عَلَيْكُمْ ۚ وَٱتَّقُوا۟ ٱللَّهَ وَٱعْلَمُوٓا۟ أَنَّ ٱللَّهَ مَعَ ٱلْمُتَّقِينَ

#### QS 2:195

وَأَنفِقُوا۟ فِى سَبِيلِ ٱللَّهِ وَلَا تُلْقُوا۟ بِأَيْدِيكُمْ إِلَى ٱلتَّهْلُكَةِ ۛ وَأَحْسِنُوٓا۟ ۛ إِنَّ ٱللَّهَ يُحِبُّ ٱلْمُحْسِنِينَ

#### QS 2:196

وَأَتِمُّوا۟ ٱلْحَجَّ وَٱلْعُمْرَةَ لِلَّهِ ۚ فَإِنْ أُحْصِرْتُمْ فَمَا ٱسْتَيْسَرَ مِنَ ٱلْهَدْىِ ۖ وَلَا تَحْلِقُوا۟ رُءُوسَكُمْ حَتَّىٰ يَبْلُغَ ٱلْهَدْىُ مَحِلَّهُۥ ۚ فَمَن كَانَ مِنكُم مَّرِيضًا أَوْ بِهِۦٓ أَذًى مِّن رَّأْسِهِۦ فَفِدْيَةٌ مِّن صِيَامٍ أَوْ صَدَقَةٍ أَوْ نُسُكٍ ۚ فَإِذَآ أَمِنتُمْ فَمَن تَمَتَّعَ بِٱلْعُمْرَةِ إِلَى ٱلْحَجِّ فَمَا ٱسْتَيْسَرَ مِنَ ٱلْهَدْىِ ۚ فَمَن لَّمْ يَجِدْ فَصِيَامُ ثَلَٰثَةِ أَيَّامٍ فِى ٱلْحَجِّ وَسَبْعَةٍ إِذَا رَجَعْتُمْ ۗ تِلْكَ عَشَرَةٌ كَامِلَةٌ ۗ ذَٰلِكَ لِمَن لَّمْ يَكُنْ أَهْلُهُۥ حَاضِرِى ٱلْمَسْجِدِ ٱلْحَرَامِ ۚ وَٱتَّقُوا۟ ٱللَّهَ وَٱعْلَمُوٓا۟ أَنَّ ٱللَّهَ شَدِيدُ ٱلْعِقَابِ

| Ayat | Panjang (karakter) | Tanpa spasi | Byte UTF-8 | SHA-256 teks ayat (penuh) |
|---|---|---|---|---|
| 2:192 | 50 | 45 | 95 | `f248c265a59f9d03cec46a383b8bb55e666ebf0e3a037967025edad66247b44d` |
| 2:193 | 133 | 118 | 251 | `b7471fa84d774e32950def74d1dd5aa15c3979f570c9ff8aff9725c2e4346ee2` |
| 2:194 | 221 | 198 | 419 | `daf72bef277f777d7540647d84019c7ecb9b5da05239d3134bdc462da4a90502` |
| 2:195 | 138 | 123 | 261 | `155d9b90af47f7b8e10488035fbb14d2f454865f2bbd11f28c3a68d1728d83a1` |
| 2:196 | 641 | 561 | 1.202 | `d904a612462e3a74ac90412b39b21582b55f44f298ef58db299c0a4dbe2cae37` |

**2:196 adalah ayat terpanjang rentang ini** (641 karakter, 73 token) — **ayat
terpanjang di Juz 2 sejauh ini**, melampaui 2:187 (619 karakter, 65 token);
di Surah 2 masih di bawah 2:102 (672 karakter, 74 token). **2:192 ayat
terpendek rentang ini** (6 token, 50 karakter) — **terikat sebagai ayat
terpendek di Surah 2** bersama 2:18 dan 2:152 (masing-masing 6 token, dikonfirmasi
dari dossier 2:16–20 dan 2:152–156); hanya 2:1 yang lebih pendek (1 token
*Alif Lām Mīm*, tanpa basmalah yang ditempel berkas Tanzil di awal 2:1).
2:196 juga memegang token terbanyak di Juz 2 sejauh ini (73, melampaui
2:187 dengan 65).

### §3.3 — Hitungan token (segmentasi QAC vs Quran.com API v4)

| Ayat | QAC | Quran.com (kata saja) | Quran.com (termasuk `end`) | Token spasi mentah Tanzil | Selisih QAC vs Quran.com |
|---|---|---|---|---|---|
| 2:192 | 6 | 6 | 7 | 6 | 0 |
| 2:193 | 15 | 15 | 16 | 16 | 0 |
| 2:194 | 22 | 22 | 23 | 24 | 0 |
| 2:195 | 14 | 14 | 15 | 16 | 0 |
| 2:196 | 73 | 73 | 74 | 81 | 0 |
| **Total** | **130** | **130** | **135** | **143** | **0** |

**Kumulatif:** s.d. 2:191 = 3.540 token; rentang ini = **130 token**; total
**s.d. 2:196 = 3.670 token**; Juz 2 berjalan = **1.177 token**
(146 + 91 + 51 + 77 + 104 + 90 + 93 + 125 + 123 + 147 + 130).

### Penjelasan selisih (bukan selisih segmentasi kata)

Selisih token spasi mentah (143) vs QAC (130) = 13, sepenuhnya dijelaskan
oleh tanda waqf yang berdiri sebagai token spasi tersendiri ×13: 2:192:
6 − 0 = 6; 2:193: 16 − 1 (ۖ ×1) = 15; 2:194: 24 − 2 (ۚ ×2) = 22;
2:195: 16 − 2 (ۛ U+06DB ×2) = 14; 2:196: 81 − 8 (ۖ ×1, ۗ ×2, ۚ ×5) = 73.
**Tidak ada perbedaan segmentasi kata antara QAC dan Quran.com di rentang ini,
dan tidak ada penggabungan token QAC** seperti *baʿdamā* 2:181:3 (D-889).
Kedua tanda ۛ pada 2:195 (stl. *at-tahlukah* dan stl. *wa-aḥsinū*) adalah
token spasi mandiri pada Tanzil dan TIDAK dihitung sebagai token oleh QAC —
sama seperti tanda waqf lainnya; ۛ adalah tanda waqf-keluarga (tiga titik
kecil, U+06DB ARABIC SMALL HIGH THREE DOTS), bukan kata.
QAC: halaman word-by-word HTTP 200 via curl langsung (jeda ±2 detik, tanpa 429).
**Anomali halaman bersama (D-893):** `wordbyword.jsp` untuk 2:191 dan 2:192
mengembalikan halaman yang **byte-identik** dengan halaman 2:191 dossier lalu
(42.906 byte; MD5 `c640769f6b62f26c385c7b5707f8b5d8`) berisi tautan morfologi
kedua ayat sekaligus (2:191 ×25 + 2:192 ×6 = 31 tautan — halaman yang sama
persis dengan yang dibaca dossier 2:187–191); 2:194 dan 2:195 juga berbagi
halaman byte-identik (43.892 byte; MD5 `f9037fa59b9bee6f048626959ee86308`;
2:194 ×22 + 2:195 ×14 = 36 tautan); 2:193 berdiri sendiri (**33.905 byte;
MD5 `af8a3ea8c2026c7ebee1fe6d2e657904`; 15 tautan**); 2:196 berdiri sendiri
(**59.360 byte; MD5 `378b588e8ef918692ea350ea34c28847`; 73 tautan** — tanpa
luberan ke 2:197). Pemeriksaan langsung `wordmorphology.jsp` dilakukan untuk
(2:192:1), (2:192:6), (2:193:1), (2:193:15), (2:194:1), (2:194:22),
(2:195:1), (2:195:14), (2:196:1), (2:196:73) — semuanya HTTP 200 (total
10 lokus). Tim anotasi membuka 130/130 halaman `wordmorphology.jsp` (0 gagal,
0 429); tim validasi membuka 130/130 lokus secara independen.

### §3.4 — Transliterasi (SKB 1987) — bacaan langsung Bimas

Transliterasi di bawah adalah **Latin Bimas persis dari laman** (`bimasislam.kemenag.go.id/al-quran/al-baqarah`, dibaca langsung 2026-12-01), bukan produksi tim. Audit tim atas Latin Bimas ada di bawah tiap ayat. Entitas HTML `&#x27;` pada sumber laman adalah apostrof lurus ASCII (') dan dihitung sebagai apostrof lurus pada audit di bawah.

#### QS 2:192

*Fa'inintahau fa'innallāha gafūrur raḥīm(un).*

Audit: *Fa'inintahau* (fa + in + intahaw → *Fa'inintahau* — dirangkai tanpa spasi, **apostrof lurus ASCII (')**); *fa'innallāha* (fa + inna + Allāh → *fa'innallāha* — apostrof lurus kedua pada ayat ini); *gafūrur raḥīm(un)* (**gafūrur** — Bimas memakai **g** untuk غ, sesuai SKB 1987; bukan "ghafūrur"). **Tidak ada apostrof curly (') pada ayat ini** (2 lurus, 0 curly).

#### QS 2:193

*Wa qātilūhum ḥattā lā takūna fitnatuw wa yakūnad-dīnu lillāh(i), fa inintahau falā ‘udwāna illā ‘alaẓ-ẓālimīn(a).*

Audit: *Wa qātilūhum ḥattā lā takūna fitnatuw wa yakūnad-dīnu lillāh(i)* (*fitnatuw* — tanwin ḍammah + waw → *fitnatuw*, asimilasi antar-kata; *wa yakūnad-dīnu lillāh(i)* — wa + yakūna + ad-dīn → *yakūnad-dīnu*; lillāh + (i)); *fa inintahau* (**fa + inintahau BERSPASI** — bandingkan *Fa'inintahau* yang dirangkai pada 2:192; inkonsistensi Bimas antar-ayat yang bersebelahan, D-932); *falā ‘udwāna illā ‘alaẓ-ẓālimīn(a)* (*falā* — fa + lā dirangkai; *‘udwāna* dan *‘alaẓ-ẓālimīn* dengan ‘ U+2018 — **2 curly, 0 lurus pada ayat ini**).

#### QS 2:194

*Asy-syahrul-ḥarāmu bisy-syahril-ḥarāmi wal-ḥurumātu qiṣāṣ(un), famani‘tadā ‘alaikum fa‘tadū ‘alaihi bimiṡli ma‘tadā ‘alaikum, wattaqullāha wa‘lamū annallāha ma‘al-muttaqīn(a).*

Audit: *Asy-syahrul-ḥarāmu bisy-syahril-ḥarāmi* (al-shahr + al-ḥarām → *Asy-syahrul-ḥarāmu*; bi + al-shahr → *bisy-syahril-ḥarāmi*); *wal-ḥurumātu qiṣāṣ(un)* (wa + al-ḥurumāt → *wal-ḥurumātu*); *famani‘tadā ‘alaikum fa‘tadū ‘alaihi bimiṡli ma‘tadā ‘alaikum* (fa + man + iʿtadā → *famani‘tadā* — tiga kata dirangkai; *fa‘tadū*; *bimiṡli* — bi + mithli dirangkai; *ma‘tadā*); *wattaqullāha wa‘lamū annallāha ma‘al-muttaqīn(a)* (wa + ittaqū + Allāh → *wattaqullāha*; *ma‘al-muttaqīn* — maʿa + al-muttaqīn dirangkai). **Tidak ada apostrof lurus pada ayat ini** (0 lurus, 8 curly).

#### QS 2:195

*Wa anfiqū fī sabīlillāhi wa lā tulqū bi'aidīkum ilat-tahlukah(ti), wa aḥsinū, innallāha yuḥibbul-muḥsinīn(a).*

Audit: *Wa anfiqū fī sabīlillāhi* (fī + sabīl + Allāh → *fī sabīlillāhi*); *wa lā tulqū bi'aidīkum ilat-tahlukah(ti)* (*bi'aidīkum* — **apostrof lurus ASCII (')**, satu-satunya apostrof lurus pada ayat ini; *ilat-tahlukah(ti)* — ilā + at-tahlukah dirangkai; kedua tanda ۛ pada Arab Bimas **tidak muncul** pada Latin); *wa aḥsinū, innallāha yuḥibbul-muḥsinīn(a)* (*wa aḥsinū* berspasi; inna + Allāh → *innallāha*; yuḥibbu + al-muḥsinīn → *yuḥibbul-muḥsinīn(a)*). **1 lurus, 0 curly pada ayat ini.**

#### QS 2:196

*Wa atimmul-ḥajja wal-‘umrata lillāh(i), fa'in uḥṣirtum famastaisara minal-hady(i), wa lā taḥliqū ru'ūsakum ḥattā yablugal-hadyu maḥillah(ū), faman kāna minkum marīḍan au bihī ażam mir ra'sihī fafidyatum min ṣiyāmin au ṣadaqatin au nusuk(in), fa'iżā amintum, faman tamatta‘a bil-‘umrati ilal-ḥajji famastaisara minal-hady(i), famal lam yajid faṣiyāmu ṡalāṡati ayyāmin fil-ḥajji wa sab‘atin iżā raja‘tum, tilka ‘asyaratun kāmilah(tun), żālika limal lam yakun ahluhū ḥāḍiril-masjidil-ḥarām(i), wattaqullāha wa‘lamū annallāha syadīdul-‘iqāb(i).*

Audit: *Wa atimmul-ḥajja wal-‘umrata lillāh(i)* (wa + atimmū + al-ḥajj → *atimmul-ḥajja*; *wal-‘umrata* — ‘ U+2018); *fa'in uḥṣirtum famastaisara minal-hady(i)* (*fa'in* — **apostrof lurus**; *famastaisara* — fa + mā + istaysara dirangkai); *wa lā taḥliqū ru'ūsakum ḥattā yablugal-hadyu maḥillah(ū)* (*ru'ūsakum* — apostrof lurus kedua; *yablugal-hadyu* — yablugha + al-hady dirangkai; *maḥillah(ū)* — maḥilla + (ū)); *faman kāna minkum marīḍan au bihī ażam mir ra'sihī fafidyatum min ṣiyāmin au ṣadaqatin au nusuk(in)* (*faman* — fa + man dirangkai; ***au* — bukan *aw***, Bimas memakai *au* di sini; *ażam* — Bimas menulis *aða* + tanwin sebagai *ażam* (ż + a + m); *mir ra'sihī* — min + ra's → *mir*; *ra'sihī* — apostrof lurus ketiga; *fafidyatum* — fa + fidyah dirangkai); *fa'iżā amintum* (*fa'iżā* — apostrof lurus keempat, dengan ż); *faman tamatta‘a bil-‘umrati ilal-ḥajji famastaisara minal-hady(i)* (*tamatta‘a* — ‘ U+2018; *bil-‘umrati*; *ilal-ḥajji*); *famal lam yajid faṣiyāmu ṡalāṡati ayyāmin fil-ḥajji wa sab‘atin iżā raja‘tum* (*famal* — fa + man dirangkai; *faṣiyāmu* — fa + ṣiyām dirangkai; *iżā* — ż); *tilka ‘asyaratun kāmilah(tun), żālika limal lam yakun ahluhū ḥāḍiril-masjidil-ḥarām(i)* (*żālika* — ż; *limal* — li + man dirangkai; *ḥāḍiril-masjidil-ḥarām(i)* — tiga kata dirangkai); *wattaqullāha wa‘lamū annallāha syadīdul-‘iqāb(i)* (**syadīdul-‘iqāb** — Bimas memakai **sy** untuk ش, bukan *sh*; *‘iqāb* — ‘ U+2018). **4 lurus, 8 curly pada ayat ini; tidak ada spasi ganda Latin pada rentang ini.**

### §3.5 — Terjemahan Kemenag Edisi Penyempurnaan 2019 — bacaan langsung Bimas

Terjemahan di bawah adalah **bacaan langsung laman Bimas** (dibaca 2026-12-01), atribusi Edisi Penyempurnaan 2019 **DRAF** (D-920). Catatan kaki pada rentang ini: **no. 54 dan 55 di 2:194, no. 56 dan 57 di 2:196** — lihat §3.5.1. Angka "54"/"55"/"56"/"57" pada tombol display tidak dimasukkan ke dalam kutipan terjemahan di bawah; posisi tombol dicatat di §3.5.1.

#### QS 2:192

Namun, jika mereka berhenti (memusuhimu), sesungguhnya Allah Maha Pengampun lagi Maha Penyayang.

#### QS 2:193

Perangilah mereka itu sampai tidak ada lagi fitnah dan agama (ketaatan) hanya bagi Allah semata. Jika mereka berhenti (melakukan fitnah), tidak ada (lagi) permusuhan, kecuali terhadap orang-orang zalim.

#### QS 2:194

Bulan haram dengan bulan haram dan (terhadap) sesuatu yang dihormati berlaku (hukum) kisas. Oleh sebab itu, siapa yang menyerang kamu, seranglah setimpal dengan serangannya terhadapmu. Bertakwalah kepada Allah dan ketahuilah bahwa Allah bersama orang-orang yang bertakwa.

#### QS 2:195

Berinfaklah di jalan Allah, janganlah jerumuskan dirimu ke dalam kebinasaan, dan berbuatbaiklah. Sesungguhnya Allah menyukai orang-orang yang berbuat baik.

#### QS 2:196

Sempurnakanlah ibadah haji dan umrah karena Allah. Akan tetapi, jika kamu terkepung (oleh musuh), (sembelihlah) hadyu  yang mudah didapat dan jangan mencukur (rambut) kepalamu sebelum hadyu sampai di tempat penyembelihannya. Jika ada di antara kamu yang sakit atau ada gangguan di kepala (lalu dia bercukur), dia wajib berfidyah, yaitu berpuasa, bersedekah, atau berkurban. Apabila kamu dalam keadaan aman, siapa yang mengerjakan umrah sebelum haji (tamatu’), dia (wajib menyembelih) hadyu yang mudah didapat. Akan tetapi, jika tidak mendapatkannya, dia (wajib) berpuasa tiga hari dalam (masa) haji dan tujuh (hari) setelah kamu kembali. Itulah sepuluh hari yang sempurna. Ketentuan itu berlaku bagi orang yang keluarganya tidak menetap di sekitar Masjidilharam. Bertakwalah kepada Allah dan ketahuilah bahwa Allah Maha Keras hukuman-Nya.

**Catatan teks 2:196 (D-930):** terjemahan 2019 memuat **spasi ganda sesudah "hadyu"** ("(sembelihlah) hadyu  yang mudah didapat") — spasi ganda itu ada pada teks terjemahan itu sendiri (payload Bimas: "hadyu56)  yang mudah didapat"), bukan artefak tombol catatan kaki. **Catatan teks 2:195 (D-930):** terjemahan 2019 menulis **"berbuatbaiklah"** sebagai satu kata ("dan berbuatbaiklah.") — R33 dan pra-2019 sama-sama menulis "berbuat baiklah" (dua kata).

#### §3.5.1 — Catatan kaki Kemenag 2019 di rentang ini — NO. 54 DAN 55 (2:194) SERTA NO. 56 DAN 57 (2:196) (D-921)

- **Tombol catatan kaki pada paragraf terjemahan:** 2:192: 0 tombol; 2:193: 0 tombol; **2:194: 2 tombol — "Catatan Kaki #54"** sesudah *"Bulan haram dengan bulan haram"* **dan "Catatan Kaki #55"** sesudah *"sesuatu yang dihormati"*; 2:195: 0 tombol; **2:196: 2 tombol — "Catatan Kaki #56"** sesudah *"(sembelihlah) hadyu"* **dan "Catatan Kaki #57"** sesudah *"atau berkurban."*
- **Payload Bimas (RSC) mengonfirmasi nomor DAN isi, dengan pemetaan nomor↔ayat terverifikasi dua arah:** no. 54: *"Maksudnya adalah bahwa jika diserang pada bulan haram, umat Islam diperbolehkan untuk membalas serangan pada bulan itu juga."* No. 55: *"Sesuatu yang dihormati dapat berarti bulan haram, yaitu Zulkaidah, Zulhijah, Muharam, dan Rajab; tanah haram (Makkah); dan dalam keadaan berihram."* No. 56: *"Hadyu adalah hewan ternak yang disembelih di tanah haram Makkah pada Iduladha dan hari-hari tasyrik karena menjalankan haji tamattu’ atau qiran, meninggalkan salah satu manasik haji atau umrah, mengerjakan salah satu larangan manasik, atau murni ingin mendekatkan diri kepada Allah Swt. sebagai ibadah sunah."* No. 57: *"Fidyah (tebusan) karena tidak dapat menyempurnakan manasik haji dengan alasan tertentu."* Pemetaan diverifikasi dua arah: objek ayat 194 dalam payload memuat `footnotes: [{no: 54, …}, {no: 55, …}]` dan objek ayat 196 memuat no. 56 dan 57; objek ayat 192, 193, dan 195 memuat `footnotes: "$undefined"` (tanpa catatan kaki). Isi tetap DRAF sampai verifikasi PDF/cetakan resmi 2019. (Catatan metode: regex naif tanpa terminator atas payload RSC pernah menangkap 159 KB teks karena objek ayat terserialisasi sebagai satu string JSON raksasa — ekstraksi sesi ini memakai terminator `\"}` sesudah nilai teks dan menghasilkan tepat 79 entri, no. 4–82; lihat D-916.)
- Rantai penomoran: … 51 (2:184) → 52 (2:189) → 53 (2:191) → **54 dan 55 (2:194)** → **56 dan 57 (2:196)**. No. 52 dan 53 dicek ulang sesi ini dari payload yang sama — isinya **identik** dengan dossier 2:187–191 (silang-cek konsistensi antar-sesi).
- Daftar `footnotes` pada laman Bimas memuat no. 4–82 (79 entri) — tidak berubah dari dossier lalu. Peta lengkap Surah 2 identik persis dengan peta dossier 2:167–171 s.d. 2:187–191 (79 tombol display = 79 nomor; 218 `"$undefined"` + 68 array = 286). D-496 tetap TERTUTUP sebagai artefak parse.
- Isi no. 55 sejalan dengan daftar empat bulan haram pada Al-Mishbah/ringkas 194 dan empat kesucian pada Hamka 194; isi no. 56 sejalan dengan uraian hadyu pada Al-Mishbah/ringkas 196 (silang-cek tim tafsir).

### §3.6 — Terjemahan Inggris — Saheeh International (Quran.com API v4, resource 20)

Ejaan "Saheeh" dan edisinya masih DRAF. **Teks terjemahan Saheeh dari API memuat penanda `<sup>` catatan kaki pada 2/5 ayat** (2:194 ×1, 2:196 ×4; D-922). Tidak ada artefak soft hyphen U+00AD pada Saheeh (0/5 ayat) maupun pada R33 (0/5 ayat).

#### QS 2:192

And if they cease, then indeed, Allāh is Forgiving and Merciful.

#### QS 2:193

Fight them until there is no [more] fitnah and [until] religion [i.e., worship] is [acknowledged to be] for Allāh. But if they cease, then there is to be no aggression [i.e., assault] except against the oppressors.

#### QS 2:194

[Battle in] the sacred month is for [aggression committed in] the sacred month,<sup foot_note=195998>1</sup> and for [all] violations is legal retribution. So whoever has assaulted you, then assault him in the same way that he has assaulted you. And fear Allāh and know that Allāh is with those who fear Him.

#### QS 2:195

And spend in the way of Allāh and do not throw [yourselves] with your [own] hands into destruction [by refraining]. And do good; indeed, Allāh loves the doers of good.

#### QS 2:196

And complete the ḥajj and ʿumrah for Allāh. But if you are prevented, then [offer] what can be obtained with ease of sacrificial animals. And do not shave your heads until the sacrificial animal has reached its place of slaughter. And whoever among you is ill or has an ailment of the head [making shaving necessary must offer] a ransom of fasting [three days] or charity<sup foot_note=196002>1</sup> or sacrifice.<sup foot_note=196001>2</sup> And when you are secure,<sup foot_note=196000>3</sup> then whoever performs ʿumrah [during the ḥajj months]<sup foot_note=195999>4</sup> followed by ḥajj [offers] what can be obtained with ease of sacrificial animals. And whoever cannot find [or afford such an animal] - then a fast of three days during ḥajj and of seven when you have returned [home]. Those are ten complete [days]. This is for those whose family is not in the area of al-Masjid al-Ḥarām. And fear Allāh and know that Allāh is severe in penalty.

**Catatan terjemahan (D-922, D-923):** Saheeh memakai sisipan kurung siku ×0 pada 2:192, ×5 pada 2:193 ("[more]", "[until]", "[i.e., worship]", "[acknowledged to be]", "[i.e., assault]"), ×3 pada 2:194 ("[Battle in]", "[aggression committed in]", "[all]"), ×3 pada 2:195 ("[yourselves]", "[own]", "[by refraining]"), dan ×8 pada 2:196 ("[offer]", "[making shaving necessary must offer]", "[three days]", "[during the ḥajj months]", "[offers]", "[or afford such an animal]", "[home]", "[days]"). **2:192 adalah ayat kedua dalam seri yang Saheeh-nya tanpa sisipan kurung siku sama sekali** (setelah 2:190). Saheeh 2:193 memakai "there is to be no aggression [i.e., assault] except against the oppressors" untuk *fa-lā ʿudwāna illā ʿalā ẓ-ẓālimīn*; Saheeh 2:196 memakai "[making shaving necessary must offer]" — sisipan terpanjang pada rentang ini — dan "severe in penalty" untuk *shadīdu l-ʿiqāb*. Perbedaan pilihan terjemahan dicatat, tidak diputuskan.

### §3.7 — Perbandingan redaksi: 2019 vs Quran.com resource 33 vs pra-2019

Resource 33 (Quran.com API v4, "Indonesian Ministry of Religious Affairs")
diperlakukan sebagai **redaksi ketiga**, bukan saksi 2019 dan bukan redaksi lama.
Teks R33 diambil langsung dari API pada 2026-12-01. **Pra-2019 tersedia sesi ini**
— AlQuranCloud `id.indonesian`, HTTP 200 kelima ayat (via host `.cloud`).
**AQC `id.indonesian` adalah redaksi ketiga** (D-924) — berbeda dari R33 maupun
2019 (mis. 2:192 "Kemudian jika mereka berhenti (dari memusuhi kamu)",
2:194 "qishaash", 2:196 "berfid-yah", "korban" untuk hadyu). Tidak ada
artefak soft hyphen U+00AD pada R33 rentang ini (0/5 ayat) maupun pada Saheeh
(0/5 ayat). **Tidak ada kesalahan negasi seperti R33 2:135 pada rentang ini.**
Tidak ada varian redaksi pada 2:192–196 yang membalik makna ayat. **Pola "Demikanlah"
pada pra-2019 diperiksa pada rentang ini: tidak ditemukan** — kelima teks pra-2019
tidak memuat "Demikanlah" maupun "Demikianlah" (D-931).

#### 2:192 (D-925)

- **2019:** "Namun, jika mereka berhenti (memusuhimu), sesungguhnya Allah Maha Pengampun lagi Maha Penyayang."
- **R33:** "Tetapi jika mereka berhenti, maka sungguh, Allah Maha Pengampun, Maha Penyayang."
- **Pra-2019:** "Kemudian jika mereka berhenti (dari memusuhi kamu), maka sesungguhnya Allah Maha Pengampun lagi Maha Penyayang."
- **Beda diagnostik:** **"Namun, jika mereka berhenti (memusuhimu)"** (2019 — "Namun," di awal ayat, plus sisipan "(memusuhimu)" yang tidak ada di R33/pra) vs **"Tetapi jika mereka berhenti"** (R33 — tanpa sisipan) vs **"Kemudian jika mereka berhenti (dari memusuhi kamu)"** (pra — "Kemudian", sisipan "(dari memusuhi kamu)"); **"sesungguhnya Allah Maha Pengampun lagi Maha Penyayang"** (2019/pra — pra: "maka sesungguhnya") vs **"maka sungguh, Allah Maha Pengampun, Maha Penyayang"** (R33 — "sungguh", berkoma sesudah "Pengampun").

#### 2:193 (D-926)

- **2019:** "Perangilah mereka itu sampai tidak ada lagi fitnah dan agama (ketaatan) hanya bagi Allah semata. Jika mereka berhenti (melakukan fitnah), tidak ada (lagi) permusuhan, kecuali terhadap orang-orang zalim."
- **R33:** "Dan perangilah mereka itu sampai tidak ada lagi fitnah, dan agama hanya bagi Allah semata. Jika mereka berhenti, maka tidak ada (lagi) permusuhan, kecuali terhadap orang-orang zalim."
- **Pra-2019:** "Dan perangilah mereka itu, sehingga tidak ada fitnah lagi dan (sehingga) ketaatan itu hanya semata-mata untuk Allah. Jika mereka berhenti (dari memusuhi kamu), maka tidak ada permusuhan (lagi), kecuali terhadap orang-orang yang zalim."
- **Beda diagnostik:** **"Perangilah mereka itu"** (2019 — tanpa "Dan" di awal ayat) vs **"Dan perangilah mereka itu"** (R33/pra); **"sampai tidak ada lagi fitnah"** (2019/R33) vs **"sehingga tidak ada fitnah lagi"** (pra — "sehingga", "fitnah lagi" bukan "lagi fitnah"); **"dan agama (ketaatan) hanya bagi Allah semata"** (2019 — sisipan "(ketaatan)") vs **"dan agama hanya bagi Allah semata"** (R33 — tanpa sisipan) vs **"dan (sehingga) ketaatan itu hanya semata-mata untuk Allah"** (pra — "(sehingga) ketaatan itu", bukan "agama (ketaatan)"); **"Jika mereka berhenti (melakukan fitnah)"** (2019 — sisipan "(melakukan fitnah)") vs **"Jika mereka berhenti"** (R33 — tanpa sisipan) vs **"Jika mereka berhenti (dari memusuhi kamu)"** (pra — sisipan "(dari memusuhi kamu)").

#### 2:194 (D-927)

- **2019:** "Bulan haram dengan bulan haram dan (terhadap) sesuatu yang dihormati berlaku (hukum) kisas. Oleh sebab itu, siapa yang menyerang kamu, seranglah setimpal dengan serangannya terhadapmu. Bertakwalah kepada Allah dan ketahuilah bahwa Allah bersama orang-orang yang bertakwa."
- **R33:** "Bulan haram dengan bulan haram,<sup foot_note=135018>1</sup> dan (terhadap) sesuatu yang dihormati<sup foot_note=135019>2</sup> berlaku (hukum) kisas. Oleh sebab itu barang siapa menyerang kamu, maka seranglah dia setimpal dengan serangannya terhadap kamu. Bertakwalah kepada Allah dan ketahuilah bahwa Allah beserta orang-orang yang bertakwa."
- **Pra-2019:** "Bulan haram dengan bulan haram, dan pada sesuatu yang patut dihormati, berlaku hukum qishaash. Oleh sebab itu barangsiapa yang menyerang kamu, maka seranglah ia, seimbang dengan serangannya terhadapmu. Bertakwalah kepada Allah dan ketahuilah, bahwa Allah beserta orang-orang yang bertakwa."
- **Beda diagnostik:** **"Bulan haram dengan bulan haram dan (terhadap) sesuatu yang dihormati"** (2019 — tanpa koma sesudah "haram" kedua) vs **"Bulan haram dengan bulan haram, dan (terhadap) sesuatu yang dihormati"** (R33 — berkoma) vs **"Bulan haram dengan bulan haram, dan pada sesuatu yang patut dihormati"** (pra — "pada sesuatu yang patut dihormati", bukan "(terhadap) sesuatu yang dihormati"); **"berlaku (hukum) kisas"** (2019/R33) vs **"berlaku hukum qishaash"** (pra — "qishaash", ejaan lama); **"Oleh sebab itu, siapa yang menyerang kamu, seranglah setimpal dengan serangannya terhadapmu"** (2019 — "siapa", tanpa "maka", tanpa "dia") vs **"Oleh sebab itu barang siapa menyerang kamu, maka seranglah dia setimpal dengan serangannya terhadap kamu"** (R33 — "barang siapa", "maka seranglah dia", "terhadap kamu") vs **"Oleh sebab itu barangsiapa yang menyerang kamu, maka seranglah ia, seimbang dengan serangannya terhadapmu"** (pra — "barangsiapa", "seranglah ia", "seimbang dengan"); **"Allah bersama orang-orang yang bertakwa"** (2019) vs **"Allah beserta orang-orang yang bertakwa"** (R33/pra).

#### 2:195 (D-928)

- **2019:** "Berinfaklah di jalan Allah, janganlah jerumuskan dirimu ke dalam kebinasaan, dan berbuatbaiklah. Sesungguhnya Allah menyukai orang-orang yang berbuat baik."
- **R33:** "Dan infakkanlah (hartamu) di jalan Allah, dan janganlah kamu jatuhkan (diri sendiri) ke dalam kebinasaan dengan tangan sendiri, dan berbuat baiklah. Sungguh, Allah menyukai orang-orang yang berbuat baik."
- **Pra-2019:** "Dan belanjakanlah (harta bendamu) di jalan Allah, dan janganlah kamu menjatuhkan dirimu sendiri ke dalam kebinasaan, dan berbuat baiklah, karena sesungguhnya Allah menyukai orang-orang yang berbuat baik."
- **Beda diagnostik:** **"Berinfaklah di jalan Allah"** (2019 — tanpa "Dan", "Berinfaklah" bukan "infakkanlah") vs **"Dan infakkanlah (hartamu) di jalan Allah"** (R33 — "Dan", "(hartamu)") vs **"Dan belanjakanlah (harta bendamu) di jalan Allah"** (pra — "belanjakanlah (harta bendamu)"); **"janganlah jerumuskan dirimu ke dalam kebinasaan"** (2019 — "jerumuskan dirimu", tanpa "dengan tangan sendiri") vs **"dan janganlah kamu jatuhkan (diri sendiri) ke dalam kebinasaan dengan tangan sendiri"** (R33 — "jatuhkan (diri sendiri)", plus "dengan tangan sendiri") vs **"dan janganlah kamu menjatuhkan dirimu sendiri ke dalam kebinasaan"** (pra — "menjatuhkan dirimu sendiri"); **"dan berbuatbaiklah"** (2019 — **dirangkai satu kata**, D-930) vs **"dan berbuat baiklah"** (R33/pra — dua kata); **"Sesungguhnya Allah menyukai orang-orang yang berbuat baik"** (2019 — kalimat sendiri) vs **"Sungguh, Allah menyukai orang-orang yang berbuat baik"** (R33) vs **"karena sesungguhnya Allah menyukai orang-orang yang berbuat baik"** (pra — "karena sesungguhnya", menyambung kalimat sebelumnya).

#### 2:196 (D-929)

- **2019:** "Sempurnakanlah ibadah haji dan umrah karena Allah. Akan tetapi, jika kamu terkepung (oleh musuh), (sembelihlah) hadyu  yang mudah didapat dan jangan mencukur (rambut) kepalamu sebelum hadyu sampai di tempat penyembelihannya. Jika ada di antara kamu yang sakit atau ada gangguan di kepala (lalu dia bercukur), dia wajib berfidyah, yaitu berpuasa, bersedekah, atau berkurban. Apabila kamu dalam keadaan aman, siapa yang mengerjakan umrah sebelum haji (tamatu’), dia (wajib menyembelih) hadyu yang mudah didapat. Akan tetapi, jika tidak mendapatkannya, dia (wajib) berpuasa tiga hari dalam (masa) haji dan tujuh (hari) setelah kamu kembali. Itulah sepuluh hari yang sempurna. Ketentuan itu berlaku bagi orang yang keluarganya tidak menetap di sekitar Masjidilharam. Bertakwalah kepada Allah dan ketahuilah bahwa Allah Maha Keras hukuman-Nya."
- **R33:** "Dan sempurnakanlah ibadah haji dan umrah karena Allah. Tetapi jika kamu terkepung (oleh musuh), maka (sembelihlah) hadyu<sup foot_note=135020>1</sup> yang mudah didapat, dan jangan kamu mencukur kepalamu, sebelum hadyu sampai di tempat penyembelihannya. Jika ada di antara kamu yang sakit atau ada gangguan di kepalanya (lalu dia bercukur), maka dia wajib berfidyah, yaitu berpuasa, bersedekah atau berkurban. Apabila kamu dalam keadaan aman, maka barang siapa mengerjakan umrah sebelum haji, dia (wajib menyembelih) hadyu yang mudah didapat. Tetapi jika dia tidak mendapatkannya, maka dia (wajib) berpuasa tiga hari dalam (musim) haji dan tujuh (hari) setelah kamu kembali. Itulah sepuluh (hari) yang lengkap. Demikian itu, bagi orang yang keluarganya tidak ada (tinggal) disekitar Masjidilharam. Bertakwalah kepada Allah dan ketahuilah bahwa Allah sangat keras hukuman-Nya."
- **Pra-2019:** "Dan sempurnakanlah ibadah haji dan 'umrah karena Allah. Jika kamu terkepung (terhalang oleh musuh atau karena sakit), maka (sembelihlah) korban yang mudah didapat, dan jangan kamu mencukur kepalamu, sebelum korban sampai di tempat penyembelihannya. Jika ada di antaramu yang sakit atau ada gangguan di kepalanya (lalu ia bercukur), maka wajiblah atasnya berfid-yah, yaitu: berpuasa atau bersedekah atau berkorban. Apabila kamu telah (merasa) aman, maka bagi siapa yang ingin mengerjakan 'umrah sebelum haji (di dalam bulan haji), (wajiblah ia menyembelih) korban yang mudah didapat. Tetapi jika ia tidak menemukan (binatang korban atau tidak mampu), maka wajib berpuasa tiga hari dalam masa haji dan tujuh hari (lagi) apabila kamu telah pulang kembali. Itulah sepuluh (hari) yang sempurna. Demikian itu (kewajiban membayar fidyah) bagi orang-orang yang keluarganya tidak berada (di sekitar) Masjidil Haram (orang-orang yang bukan penduduk kota Mekah). Dan bertakwalah kepada Allah dan ketahuilah bahwa Allah sangat keras siksaan-Nya."
- **Beda diagnostik:** **"Sempurnakanlah ibadah haji dan umrah karena Allah"** (2019 — tanpa "Dan") vs **"Dan sempurnakanlah ibadah haji dan umrah karena Allah"** (R33/pra — pra: "'umrah" dengan apostrof); **"Akan tetapi, jika kamu terkepung (oleh musuh)"** (2019/R33 — R33: "Tetapi jika kamu terkepung (oleh musuh)") vs **"Jika kamu terkepung (terhalang oleh musuh atau karena sakit)"** (pra — tanpa "Akan tetapi", sisipan "(terhalang oleh musuh atau karena sakit)"); **"(sembelihlah) hadyu  yang mudah didapat"** (2019 — **spasi ganda sesudah "hadyu"**, D-930) vs **"(sembelihlah) hadyu yang mudah didapat"** (R33 — spasi tunggal) vs **"(sembelihlah) korban yang mudah didapat"** (pra — "korban", bukan "hadyu"); **"jangan mencukur (rambut) kepalamu"** (2019 — "(rambut)") vs **"jangan kamu mencukur kepalamu"** (R33/pra — "jangan kamu"); **"dia wajib berfidyah"** (2019/R33) vs **"maka wajiblah atasnya berfid-yah"** (pra — "berfid-yah" berstrip); **"Apabila kamu dalam keadaan aman"** (2019) vs **"Apabila kamu dalam keadaan aman"** (R33 — sama, tetapi R33 melanjutkan "maka barang siapa" vs 2019 "siapa") vs **"Apabila kamu telah (merasa) aman"** (pra — "telah (merasa) aman"); **"siapa yang mengerjakan umrah sebelum haji (tamatu’)"** (2019 — "(tamatu’)" dengan apostrof curly) vs **"barang siapa mengerjakan umrah sebelum haji"** (R33 — tanpa "(tamatu’)") vs **"bagi siapa yang ingin mengerjakan 'umrah sebelum haji (di dalam bulan haji)"** (pra — "ingin mengerjakan", "(di dalam bulan haji)"); **"Itulah sepuluh hari yang sempurna"** (2019/pra) vs **"Itulah sepuluh (hari) yang lengkap"** (R33 — "(hari)", "lengkap" bukan "sempurna"); **"Ketentuan itu berlaku bagi orang yang keluarganya tidak menetap di sekitar Masjidilharam"** (2019) vs **"Demikian itu, bagi orang yang keluarganya tidak ada (tinggal) disekitar Masjidilharam"** (R33 — "Demikian itu", "tidak ada (tinggal) disekitar" — "disekitar" dirangkai) vs **"Demikian itu (kewajiban membayar fidyah) bagi orang-orang yang keluarganya tidak berada (di sekitar) Masjidil Haram (orang-orang yang bukan penduduk kota Mekah)"** (pra — plus "(kewajiban membayar fidyah)" dan "(orang-orang yang bukan penduduk kota Mekah)", "Masjidil Haram" berspasi); **"Allah Maha Keras hukuman-Nya"** (2019) vs **"Allah sangat keras hukuman-Nya"** (R33) vs **"Allah sangat keras siksaan-Nya"** (pra — "siksaan-Nya", bukan "hukuman-Nya").


### §3.8 — Halaman mushaf, tanda waqf, dan codepoint khusus

#### §3.8.1 — Halaman Mushaf Madinah (DRAF sampai cek cetak — mengikuti konvensi seri)

| Ayat | Quran.com `page_number` | AlQuranCloud `page` | Keterangan |
|---|---|---|---|
| 2:192 | 30 | 30 | Halaman 30 berlanjut; **rukuk 25 berlanjut** |
| 2:193 | 30 | 30 | Halaman 30 berlanjut |
| 2:194 | 30 | 30 | Halaman 30 berlanjut |
| 2:195 | 30 | 30 | Halaman 30 berlanjut |
| 2:196 | 30 | 30 | **Halaman 30 berakhir; rukuk 25 berakhir** |

**Halaman 30 = 2:191–196 (6 ayat)** — Quran.com `by_page/30` = 6 ayat: 2:191, 2:192, 2:193, 2:194, 2:195, 2:196 (semuanya rukuk 25, rubʿ 12); AlQuranCloud `page` 30 untuk 2:192–196, konsisten (D-904).
**Halaman 31 = 2:197–202 (6 ayat)** — Quran.com `by_page/31` = 6 ayat: 2:197, 2:198, 2:199, 2:200, 2:201, 2:202 (semuanya rukuk 26, rubʿ 12) — **isi halaman 31 kini terverifikasi** (handoff dossier lalu meminta cek lewat `by_page/31` — selesai sesi ini). Halaman 31 dibuka 2:197.

#### §3.8.2 — Tanda waqf — Tanzil (Madinah) vs Bimas (Mushaf Standar Indonesia, baca langsung)

Arti tanda: ۖ U+06D6 *ṣalā*; ۗ U+06D7 *qalā*; ۚ U+06DA *jīm*; ۙ U+06D9 *lā* (jangan berhenti); ۘ U+06D8 *mīm* (waqf lāzim); ۛ U+06DB tiga titik kecil (waqf-keluarga: boleh berhenti di salah satu dari dua tempat bertanda, bukan keduanya).

| Ayat | Tanzil (posisi, per nomor kata QAC) | Bimas (posisi) | Selisih |
|---|---|---|---|
| 2:192 | — (tanpa waqf) | — (tanpa waqf) | **Sama penuh** |
| 2:193 | ۖ stl. kata 8 *lillāh* (mandiri) | ۗ stl. *lillāh* (mandiri) | **Berbeda** — tukar ۖ→ۗ stl. *lillāh* |
| 2:194 | ۚ stl. kata 6 *qiṣāṣ* (mandiri); ۚ stl. kata 15 *ʿalaykum* (mandiri) | ۗ menempel pd. *qiṣāṣ*; ۖ stl. *ʿalaykum* (mandiri) | **Berbeda** — tukar ۚ→ۗ stl. *qiṣāṣ*, ۚ→ۖ stl. *ʿalaykum* |
| 2:195 | ۛ stl. kata 9 *at-tahlukah* (mandiri); ۛ stl. kata 10 *wa-aḥsinū* (mandiri) | ۛ stl. *at-tahlukah* (mandiri); ۛ stl. *wa-aḥsinū* (mandiri) | **Sama penuh** |
| 2:196 | ۚ stl. kata 4 *lillāh*; ۖ stl. kata 10 *al-hady*; ۚ stl. kata 17 *maḥillahu*; ۚ stl. kata 33 *nusuk*; ۚ stl. kata 44 *al-hady*; ۗ stl. kata 55 *rajaʿtum*; ۗ stl. kata 58 *kāmilah*; ۚ stl. kata 66 *al-ḥarām* (semuanya mandiri) | ۗ stl. *lillāh*; ۚ menempel pd. *al-hady* (kata 10); ۗ stl. *maḥillahu*; ۚ stl. *nusuk*; **ۗ stl. *amintum* (kata 35)**; ۚ menempel pd. *al-hady* (kata 44); ۗ stl. *rajaʿtum*; ۗ menempel di awal *dhālika* (stl. *kāmilah*); ۗ stl. *al-ḥarām* | **Berbeda** — tukar 4 (ۚ→ۗ stl. *lillāh*, ۖ→ۚ stl. *al-hady* kata 10, ۚ→ۗ stl. *maḥillahu*, ۚ→ۗ stl. *al-ḥarām*); **Bimas TAMBAH ۗ ×1 stl. *amintum***; sama 4 (ۚ stl. *nusuk*, ۚ stl. *al-hady* kata 44, ۗ stl. *rajaʿtum*, ۗ stl. *kāmilah* — yang terakhir sama tanda tetapi menempel di awal kata berikut, bukan mandiri) |

**Waqf sama penuh 2/5 ayat (2:192, 2:195); berbeda 3/5 (2:193, 2:194, 2:196)** (D-908) — setelah 1/5 pada rentang lalu, dua ayat kembali sama penuh. Pola Bimas di rentang ini: ۗ ×8, ۚ ×3, ۖ ×1, ۛ ×2 (total 14, + ʿain kecil ×1 di 2:196); Tanzil di rentang ini: ۖ ×2, ۚ ×7, ۗ ×2, ۛ ×2 (total 13) — **Bimas memakai satu waqf lebih banyak**.
- **Bimas menambah ۗ stl. *amintum* (2:196) (D-909)** — Tanzil tanpa waqf pada posisi itu (kata 35, *fa-idhā amintum*); Bimas menulis "فَاِذَآ اَمِنْتُمْ ۗ". Ini penambahan waqf Bimas pertama sejak ۙ stl. *ʿākifūn* di 2:187, dan satu-satunya penambahan waqf Bimas pada rentang ini — penambahan waqf kedua yang tercatat dalam dua dossier terakhir (penghapusan ۚ 2:191 tercatat terpisah).
- **Bimas menukar 4 waqf di 2:196 (D-910)** — ۚ→ۗ stl. *lillāh*, ۖ→ۚ stl. *al-hady* (kata 10), ۚ→ۗ stl. *maḥillahu*, ۚ→ۗ stl. *al-ḥarām*; dan menukar kedua waqf di 2:194 (ۚ→ۗ stl. *qiṣāṣ*, ۚ→ۖ stl. *ʿalaykum*) serta satu-satunya waqf di 2:193 (ۖ→ۗ stl. *lillāh*).
- **Bimas 2:196: ۗ stl. *kāmilah* menempel di awal kata berikut** — "كَامِلَةٌ  ۗذٰلِكَ" (D-911): tanda yang sama dengan Tanzil (ۗ), tetapi Bimas menempelkannya di awal *dhālika* (kata 59) sesudah spasi ganda, bukan sebagai token mandiri sesudah *kāmilah*.
- Perbandingan posisi waqf dilakukan PER POSISI (per nomor kata QAC, bukan per indeks token mentah — spasi ganda Bimas menggeser indeks), sesuai peringatan handoff — pada rentang ini **tidak ditemukan pemindahan posisi waqf Bimas** (semua waqf Bimas duduk pada posisi kata yang sama dengan waqf Tanzil, kecuali penambahan stl. *amintum* yang dicatat di atas); yang berubah hanya tanda dan cara menempel.
- Tidak ada ʿain kecil pada 2:192, 2:193, 2:194, 2:195 (lihat §3.10); ʿain kecil di akhir 2:196 (satu spasi tunggal sebelumnya).

#### §3.8.3 — Codepoint khusus per ayat (dihitung programatis dari berkas Tanzil)

| Codepoint | Nama (Unicode) | 2:192 | 2:193 | 2:194 | 2:195 | 2:196 | Total |
|---|---|---|---|---|---|---|---|
| U+0640 | ARABIC TATWEEL | 0 | 0 | 0 | 0 | 0 | **0** |
| U+0670 | ARABIC LETTER SUPERSCRIPT ALEF | 0 | 4 | 3 | 0 | 3 | 10 |
| U+0671 | ARABIC LETTER ALEF WASLA | 2 | 3 | 13 | 4 | 17 | 39 |
| U+0653 | ARABIC MADDAH ABOVE | 0 | 0 | 1 | 1 | 3 | 5 |
| U+0654 | ARABIC HAMZA ABOVE | 0 | 0 | 0 | 0 | 0 | 0 |
| U+06DF | ARABIC SMALL HIGH ROUNDED ZERO | 1 | 1 | 3 | 3 | 4 | 12 |
| U+06E5 | ARABIC SMALL WAW | 0 | 0 | 0 | 0 | 2 | 2 |
| U+06E6 | ARABIC SMALL YEH | 0 | 0 | 0 | 0 | 2 | 2 |
| U+06E7 | ARABIC SMALL HIGH YEH | 0 | 0 | 0 | 0 | 0 | 0 |
| U+06E2 | ARABIC SMALL HIGH MEEM | 0 | 0 | 0 | 0 | 0 | 0 |
| U+06ED | ARABIC SMALL LOW MEEM | 0 | 0 | 0 | 0 | 0 | 0 |
| U+06D6 ۖ | waqf ṣalā | 0 | 1 | 0 | 0 | 1 | 2 |
| U+06D7 ۗ | waqf qalā | 0 | 0 | 0 | 0 | 2 | 2 |
| U+06DA ۚ | waqf jīm | 0 | 0 | 2 | 0 | 5 | 7 |
| U+06D8 ۘ | waqf lāzim | 0 | 0 | 0 | 0 | 0 | 0 |
| U+06D9 ۙ | waqf lā | 0 | 0 | 0 | 0 | 0 | 0 |
| U+06DB ۛ | ARABIC SMALL HIGH THREE DOTS | 0 | 0 | 0 | 2 | 0 | **2** |
| U+06DE ۞ | ARABIC START OF RUB EL HIZB | 0 | 0 | 0 | 0 | 0 | **0** |
| U+0651 | ARABIC SHADDA | 3 | 5 | 7 | 5 | 19 | **39** |
| U+064D | ARABIC KASRATAN (tanwin kasrah) | 0 | 0 | 0 | 0 | 5 | 5 |
| U+064B | ARABIC FATHATAN (tanwin fathah) | 0 | 0 | 0 | 0 | 2 | 2 |
| U+064C | ARABIC DAMMATAN (tanwin dammah) | 2 | 1 | 1 | 0 | 3 | 7 |

**Perbedaan encoding Bimas vs Tanzil (D-912, D-913):** syaddah Bimas 40 vs Tanzil 39 (**+1 di 2:193**: Bimas menulis waw bersyaddah pada وَّيَكُوْنَ — idgham *wa-yakūna* — padahal Tanzil menulis "وَيَكُونَ" tanpa syaddah; per ayat 3/6/7/5/19). Dagger alif Bimas 18 vs Tanzil 10 (2:192 +1 pada *Allāh*; 2:193 sama 4 = 4; 2:194 +2; 2:195 +2; 2:196 +3). Maddah U+0653 Bimas 4 vs Tanzil 5 (2:195: Bimas menulis وَاَحْسِنُوْا tanpa maddah padahal Tanzil memakai maddah pada *wa-aḥsinū*; 2:194 dan 2:196 sama). Tanpa waslah U+0671 (0 vs 39 Tanzil); tanpa nol kecil U+06DF (0 vs 12 Tanzil); tanpa waw kecil U+06E5 (0 vs 2) dan tanpa yeh kecil U+06E6 (0 vs 2); **tatweel sama (0 = 0 pada kedua sumber)**. Alif subscript U+0656: Bimas 2 (di بِهٖٓ *bihī* dan رَّأْسِهٖ *ra'sihī*, keduanya 2:196) vs Tanzil 0. Alif terbalik U+0657: Bimas 2 (di مَحِلَّهٗ *maḥillahu* dan اَهْلُهٗ *ahluhu*, keduanya 2:196) vs Tanzil 0. Tanda ۛ U+06DB sama (2 = 2, keduanya di 2:195). Nūn kecil U+06E8: Bimas 0 vs Tanzil 0 (tidak ada yang baru; satu-satunya U+06E8 di Surah 2 Bimas tetap di 2:180).
Ini perbedaan encoding antar-sumber, bukan perbedaan teks; kolom Arab prototipe tetap Tanzil.
- Spasi ganda pada Arab Bimas rentang ini: **1** (2:196 ×1 — sebelum ۗذٰلِكَ, sesudah *kāmilah*; D-911). Spasi sebelum ʿain kecil di akhir 2:196 adalah spasi tunggal.
- Tidak ada anomali U+06D4 di rentang ini. (U+06D4 di seluruh laman Bimas Surah 2 tetap 4×: blok display 2:141 dan 2:252 + 2× di payload RSC — tidak berubah dari dossier 2:136–141 s.d. 2:187–191.)

**Quran.com `text_uthmani` (D-892, D-893):** **2/5 ayat IDENTIK dengan Tanzil (2:192, 2:195)** — setelah 0/5 pada rentang lalu, dua ayat kembali identik; ayat identik `text_uthmani` Quran.com dalam seri kini **23** (21 s.d. 2:191 + 2:192 dan 2:195). Selisih pada tiga ayat lain: satu pola — Quran.com **menyisipkan tatweel U+0640 sebelum dagger alif** — total **4 sisipan** (2:193 ×2: *wa-qātilūhum* — "وَقَـٰتِلُوهُمْ" — dan *aẓ-ẓālimīn* — "ٱلظَّـٰلِمِينَ"; 2:194 ×1: *al-ḥurumāt* — "وَٱلْحُرُمَـٰتُ"; 2:196 ×1: *thalāthah* — "ثَلَـٰثَةِ"). Itu perbedaan rendering/font Quran.com, bukan perbedaan teks. **Lapisan per-kata Quran.com (`word_fields=text_uthmani`)** memuat U+06ED (2/1/1/0/4 — *ghafūrun* dan *raḥīmun* di 2:192, *fitnatun* di 2:193, *qiṣāṣun* di 2:194, *adhan*, *fa-fidyatun*, *ʿasharatun*, *kāmilatun* di 2:196) dan U+06E2 (0/0/0/0/2 — *nusukin* dan *ayyāmin* di 2:196) — **persis sama dengan AQC `quran-uthmani` tingkat ayat** (lihat di bawah); tingkat ayat `text_uthmani` sendiri TIDAK menambah U+06ED/U+06E2 di luar Tanzil (kecuali tatweel). Lapisan per-kata BUKAN saksi teks tingkat ayat (putusan koordinator dossier 2:167–171). (Catatan metode: pengambilan `by_key` tanpa parameter `fields`/`words` TIDAK mengembalikan `text_uthmani` maupun `words` sama sekali — selalu pakai `?fields=text_uthmani&words=true&word_fields=text_uthmani`; lihat D-933.) Pada data kata Quran.com, penanda waqf menempel pada kata (mis. 2:193:8 *lillāh* + ۖ, 2:194:6 *qiṣāṣ* + ۚ, 2:195:9 *at-tahlukah* + ۛ, 2:196:33 *nusuk* + ۚ) — bukan selisih token.

**AlQuranCloud `quran-uthmani` eksplisit vs Tanzil (D-894):** **1/5 ayat identik dengan Tanzil (2:195)**. Selisih pada 4 ayat lain — semuanya **sisipan mīm kecil sesudah tanwin**, tanpa perubahan lain (dipetakan karakter-per-karakter ke kata yang mendahuluinya): (a) 2:192 — **+2 U+06ED** (*ghafūrun*, *raḥīmun*); (b) 2:193 — **+1 U+06ED** (*fitnatun*); (c) 2:194 — **+1 U+06ED** (*qiṣāṣun*); (d) 2:196 — **+4 U+06ED** (*adhan*, *fa-fidyatun*, *ʿasharatun*, *kāmilatun*) dan **+2 U+06E2** (*nusukin*, *ayyāmin*). Total sisipan mīm AQC: U+06ED ×8, U+06E2 ×2. **Waqf AQC sama persis dengan Tanzil pada 5/5 ayat.** Jangan pakai AlQuranCloud sebagai saksi teks Arab.

**Peringatan D-138 DIVERIFIKASI ULANG (D-895):** endpoint AlQuranCloud **tanpa edisi** masih mengembalikan edisi `quran-uthmani-quran-academy` (`GET /v1/ayah/2:192` → `edition.identifier = quran-uthmani-quran-academy`) — verifikasi **ketiga belas kalinya** (rantai: 2:142–146 ketiga, 2:147–151 keempat, 2:152–156 kelima, 2:157–161 keenam, 2:162–166 ketujuh, 2:167–171 kedelapan, 2:172–176 kesembilan, 2:177–181 kesepuluh, 2:182–186 kesebelas, 2:187–191 kedua belas, sesi ini ketiga belas).
**Catatan host:** `api.alqurancloud.com` gagal total sesi ini (tanpa balasan / HTTP 000), sementara `api.alquran.cloud` berhasil (HTTP 200) — sama seperti sesi 2:136–141 s.d. 2:187–191; tim berikutnya: coba `.cloud` bila `.com` gagal; selalu edisi eksplisit.

Tanzil ۙ (U+06D9) di Surah 2 s.d. 2:196 tetap **5** (2:25, 2:120, 2:145, 2:159, 2:174 — tidak ada yang baru sesi ini). Tanzil ۘ (U+06D8) di Surah 2 s.d. 2:196 tetap 2 (2:26, 2:118). Tanzil ۖ (U+06D6) di Surah 2 s.d. 2:196 ada pada **74 ayat** (72 s.d. 2:191 + 2 baru: 2:193, 2:196) — 97 kemunculan. Tanzil U+06ED di Surah 2 s.d. 2:196 tetap **3** (2:41, 2:99, 2:176 — tidak ada yang baru sesi ini). Tanzil U+06E2 di Surah 2 s.d. 2:196 tetap **33** (tidak ada yang baru sesi ini). Penanda rubʿ ۞ (U+06DE) di Surah 2 s.d. 2:196 ada pada **11 ayat** (2:26, 2:44, 2:60, 2:75, 2:92, 2:106, 2:124, 2:142, 2:158, 2:177, 2:189 — 0 baru sesi ini). **Tanzil ۛ (U+06DB) di Surah 2 s.d. 2:196 ada pada 2 ayat (2:2 dan 2:195) — 4 kemunculan** (2:2 ×2, 2:195 ×2); 2:195 adalah kemunculan pertama sejak 2:2 (D-917).

### §3.9 — Paralelisme / redaksi — diperiksa kata-per-kata dari berkas Tanzil

Normalisasi: harakat dan maddah U+0653 dihapus, ٱ/أ/إ/آ→ا, ى→ي, tatweel dan tanda waqf/rubʿ dihapus, hamzah (ء) dipertahankan kecuali pada kata *āmanū* (di mana ءا→ا), dagger alif U+0670 dipetakan menjadi alif. **Perbedaan metode sesi ini (D-899, D-900):** spasi dihapus dari teks ternormalisasi DAN dari frasa cari (tanpa ini, frasa *yā-ayyuhā lladhīna āmanū* yang tertulis satu token "يَٰٓأَيُّهَا" tidak tertangkap), dan tanda kecil U+06DF/U+06E5/U+06E6/U+06E2/U+06ED/U+0656/U+0657 juga dihapus (tanpa ini, nol kecil U+06DF sesudah *qātilū* memutus frasa *qātilū fī sabīli llāh*). Hitungan kontrol dengan metode baru ini **identik dengan dossier lalu** untuk frasa yang sudah terverifikasi: *yā-ayyuhā lladhīna āmanū* = 89 se-Qur'an / 11 di Al-Baqarah dan *alladhīna āmanū* = 220 / 26 dan *kadhalika* = 126 kemunculan (124 ayat; 13:17 dan 20:126 memuatnya dua kali) — sama persis. Koordinator memverifikasi ulang ketiga hitungan kontrol itu secara programatis (lihat §9.1). Pencarian se-Qur'an dilakukan programatis atas berkas Tanzil yang sama (bukan dari ingatan).

- **2:192 — *fa-in intahaw fa-inna llāha ghafūrun raḥīm* hanya di 2:192.** *Fa-in intahaw* ada di **3 tempat: 2:192, 2:193, 8:39**. *Inna llāha ghafūrun raḥīm* ada di **22 tempat** se-Qur'an (di Al-Baqarah 5 tempat: 2:173, 2:182, **2:192**, 2:199, 2:226 — 2:192 adalah kemunculan ketiga di Al-Baqarah, sesuai ramalan dossier 2:187–191).
- **2:193 — *wa-qātilūhum ḥattā lā takūna fitnah* ada di 2 tempat: 2:193 dan 8:39** (paralel terdekat rentang ini — 8:39 melanjutkan *wa-yakūna d-dīnu kulluhu lillāh*, sedangkan 2:193 *wa-yakūna d-dīnu lillāh* tanpa *kulluhu*). *Wa-yakūna d-dīnu lillāh* **hanya di 2:193**. *Fa-in intahaw fa-lā ʿudwāna illā ʿalā ẓ-ẓālimīn* **hanya di 2:193**. *Aẓ-ẓālimīn* ada di **70 tempat** se-Qur'an (di Al-Baqarah 7 tempat).
- **2:194 — *al-shahru l-ḥarāmu bish-shahri l-ḥarām* hanya di 2:194.** *Al-shahr al-ḥarām* ada di **4 tempat: 2:194, 2:217, 5:2, 5:97**. *Fa-man iʿtadā ʿalaykum fa-ʿtadū ʿalayhi bi-mithli mā iʿtadā ʿalaykum* **hanya di 2:194**. *Inna llāha maʿa l-muttaqīn* ada di **3 tempat: 2:194, 9:36, 9:123**. *Wa-ttaqū llāha wa-ʿlamū* ada di **6 tempat — semuanya di Al-Baqarah: 2:194, 2:196, 2:203, 2:223, 2:231, 2:233**.
- **2:195 — *wa-anfiqū fī sabīli llāh* hanya di 2:195.** *Wa-lā tulqū bi-aydīkum ilā t-tahlukah* **hanya di 2:195**. *Inna llāha yuḥibbu l-muḥsinīn* ada di **2 tempat: 2:195 dan 5:13**. *Al-muḥsinīn* ada di **30 tempat** se-Qur'an.
- **2:196 — *wa-atimmū l-ḥajja wa-l-ʿumrata lillāh* hanya di 2:196.** *Fa-man kāna minkum marīḍan* ada di **2 tempat: 2:184 dan 2:196** (kaitan balik ke 2:184 — fidyah puasa bagi yang sakit). *Fa-fidyatun min ṣiyāmin aw ṣadaqatin aw nusuk* **hanya di 2:196**. *Fa-idhā amintum* ada di **2 tempat: 2:196 dan 2:239**. *Fa-man tamattaʿa bil-ʿumrati ilā l-ḥajj* **hanya di 2:196**. *Fa-ṣiyāmu thalāthati ayyāmin fī l-ḥajj* **hanya di 2:196**. *Tilka ʿasharatun kāmilah* **hanya di 2:196**. *Dhālika li-man lam yakun ahluhu ḥāḍirī l-masjidi l-ḥarām* **hanya di 2:196**. *Al-masjid al-ḥarām* ada di **15 tempat** se-Qur'an (di Al-Baqarah 6 tempat: 2:144, 2:149, 2:150, 2:191, **2:196**, 2:217). *Wa-ttaqū llāha wa-ʿlamū anna llāha shadīdu l-ʿiqāb* **hanya di 2:196**. *Inna llāha shadīdu l-ʿiqāb* ada di **8 tempat: 2:196, 2:211, 5:2, 5:98, 8:13, 8:25, 59:4, 59:7**. *Qātilū fī sabīli llāh* (tanpa *wa-*) ada di **3 tempat: 2:190, 2:244, 3:167** — lihat koreksi D-899; bentuk ber-*wa* *wa-qātilū fī sabīli llāh* ada di 2 tempat (2:190, 2:244), sesuai dossier lalu. *Ḥaythu* ada di **29 tempat** se-Qur'an (di Al-Baqarah 8 tempat: 2:35, 2:58, 2:144, 2:149, 2:150, 2:191, 2:199, 2:222) — tidak ada kemunculan pada rentang ini.
- **Tidak ada ayat 2:192–196 yang identik utuh** (mentah maupun ternormalisasi) dengan ayat mana pun di Qur'an; pasangan identik utuh dalam seri tetap tiga: 2:47 = 2:122, 2:134 = 2:141, dan 2:162 = 3:88 (yang terakhir ini identik hanya setelah normalisasi, mentahnya berbeda oleh waqf ۖ).
- **Kaitan antar-ayat dalam rentang ini:** *fa-man kāna minkum marīḍan* (2:184 → 2:196) menghubungkan fidyah haji ke fidyah puasa; *fa-in intahaw* (2:192 → 2:193) menghubungkan kedua ayat pembuka rentang; *wa-ttaqū llāha wa-ʿlamū* (2:194 → 2:196) membingkai 2:194 dan 2:196; *kutiba ʿalaykum* (2:178, 2:180, 2:183, 2:216, 2:246) tidak muncul di rentang ini. Tahlili 191–192 adalah satu blok gabungan yang sudah dicatat di dossier 2:187–191 (D-868) — dossier ini cukup merujuk, tidak mengulang (putusan koordinator §9.2 butir 5 dossier 2:187–191).
- **Catatan ẓarf untuk tim anotasi (D-941):** kandidat ẓarf bebas pada rentang ini — *idhā* 2:196:34 (*fa-idhā amintum*, ẓarf zamān) dan *idhā* 2:196:54 (*idhā rajaʿtum*, ẓarf zamān); *ḥaythu* tidak muncul pada rentang ini; *ḥattā* (2:193:2, 2:196:14) dilabel QAC "preposition" — lihat D-943, tidak diputuskan. Saksi ẓarf bebas berikutnya adalah **saksi 51** (saksi 48–50 dipakai sesi ini).

**Catatan konvensi hitungan ordinal (D-903):** tidak ada kemunculan *yā-ayyuhā lladhīna āmanū* pada rentang ini. Putusan koordinator (handoff tugas sesi ini): **ordinal memakai frasa lengkap sebagai utama** — 2:183 = ke-5; frasa pendek hanya dengan label eksplisit; **kemunculan berikutnya 2:208 = ke-6** (frasa lengkap). Hitungan programatis sesi ini mengonfirmasi daftar frasa lengkap di Al-Baqarah: 2:104, 2:153, 2:172, 2:178, 2:183, **2:208**, 2:254, 2:264, 2:267, 2:278, 2:282 (11 tempat; 89 se-Qur'an). Frasa pendek *alladhīna āmanū*: 220 se-Qur'an, 26 di Al-Baqarah.

### §3.10 — Batas rukuk dan rub'

| Ayat | Quran.com `ruku_number` | AlQuranCloud `ruku` | `rub_el_hizb_number` | Keterangan |
|---|---|---|---|---|
| 2:192 | 25 | 25 | 12 | Rukuk 25; rubʿ ke-4 hizb 3 |
| 2:193 | 25 | 25 | 12 | Rukuk 25; rubʿ ke-4 hizb 3 |
| 2:194 | 25 | 25 | 12 | Rukuk 25; rubʿ ke-4 hizb 3 |
| 2:195 | 25 | 25 | 12 | Rukuk 25; rubʿ ke-4 hizb 3 |
| 2:196 | 25 | 25 | 12 | **Rukuk 25 berakhir; halaman 30 berakhir** |

- **Rukuk 25 (= 2:189–196, 8 ayat) BERAKHIR di 2:196.** Tiga saksi: (1) Quran.com: `ruku_number` 25 untuk 2:192–196, 26 untuk 2:197–202 (dicek langsung via `by_page/30` dan `by_page/31`). (2) AlQuranCloud: `ruku` 25 untuk 2:192–196. (3) Bimas: **ʿain kecil (U+08D6) di akhir Arab 2:196** — persis seperti ramalan handoff dossier 2:187–191. Cek ke cetakan Mushaf tetap DRAF.
- **Rukuk 26 DIBUKA 2:197** (Quran.com `ruku_number` 26 untuk 2:197–202 lewat `by_page/31`; AlQuranCloud sama untuk 2:197 — periksa ʿain kecil berikutnya di akhir 2:210 pada dossier berikut).
- **Daftar ʿain kecil Bimas Surah 2 terverifikasi programatis (D-907):** tepat **40 entri** pada Arab display Bimas — 7, 20, 29, 39, 46, 59, 61, 71, 82, 86, 96, 103, 112, 121, 129, 141, 147, 152, 163, 167, 176, 182, 188, **196**, 210, 216, 221, 228, 231, 235, 242, 248, 253, 257, 260, 266, 273, 281, 283, 286 — **cocok persis dengan daftar 40 entri dossier 2:172–176, 2:177–181, 2:182–186, dan 2:187–191**. Terverifikasi persis untuk **keenam kalinya** (tim teks 2:167–171, tim teks + tim validasi 2:172–176, tim teks 2:177–181, tim teks 2:182–186, tim teks 2:187–191, tim teks sesi ini). ʿain kecil berikutnya di akhir 2:210.
- **Rubʿ ke-4 hizb 3 (rubʿ 12) berlanjut** (Quran.com `rub_el_hizb_number` 12 untuk 2:192–196; AlQuranCloud `hizbQuarter` 12; tidak ada ۞ U+06DE pada rentang ini — rubʿ 12 dibuka 2:189, lihat D-848). **Hizb 4 / rubʿ 13 dibuka 2:203** — koordinator memverifikasi programatis: U+06DE muncul di 2:203 dan tidak ada pada 2:192–202 maupun 2:204–210 (D-906).
- **Juz 2 berlanjut** (Quran.com `juz_number` 2 untuk 2:192–196; AlQuranCloud `juz` 2). Hizb 3 berlanjut (Quran.com `hizb_number` 3).
- **Halaman 30 (= 2:191–196, 6 ayat) berakhir di 2:196; halaman 31 (= 2:197–202, 6 ayat) dibuka 2:197** (lihat §3.8.1).
- Tidak ada sajdah (`sajdah_number` null pada kelima ayat, Quran.com; AlQuranCloud `sajda` false).
- **Konteks geometri:** seluruh rentang ini berada di dalam seksi B' Farrin 2014 (178–242). **Konteks tafsir (handoff):** Al-Mishbah Kelompok XV berlanjut melalui 192–193 (kepala gabungan "AYAT 192-193" pada PDF p436, setelah AYAT 191); Hamka membahas 191 bersama 192–193 (hlm. 447–448) — dicatat sebagai konteks handoff, bukan temuan tim ini.

## §4 — Anotasi kata

### §4.1 — Daftar akar dan status (tingkat akar)

**53 akar berbeda; 55 lema; 52 TERVALIDASI, 1 DRAF.** Status tingkat akar:
TERVALIDASI bila ada sekurang-kurangnya satu lokus pada rentang ini yang
halaman morfologinya dibuka sesi ini dan menyatakan akar itu, atau bila
saksi dossier sebelumnya sudah menyatakannya TERVALIDASI. Konvensi lema
(D-940, konvensi D-320; D-288 tetap terbuka): nomina vs fiʿil dipisah; bentuk
fiʿil turunan yang berbeda (bentuk I vs II vs III vs IV vs V vs VIII vs X)
dihitung lema terpisah mengikuti preseden seri; ism fāʿil/ṣifah digabung ke
lema dasarnya; nomina ṣīghat mubālaghah dihitung lema tersendiri mengikuti
preseden *ghafūr* vs *ghafara* (dossier 2:172–176); maṣdar dihitung lema
tersendiri mengikuti preseden *shiqāq* (dossier 2:172–176).
Pengecualian lema-spesifik yang sudah diputuskan: ʾ-l-h DRAF hanya untuk
lema *Allāh* (D-209); n-w-s DRAF (warisan standar). **Nama diri tidak
masuk daftar akar**: tidak ada nama diri pada rentang ini.

| Akar | Lema | Kemunculan | Saksi | Status |
|---|---|---|---|---|
| n-h-y | intahā (bentuk VIII) | 2:192:2, 2:193:10 | sesi ini | TERVALIDASI |
| ʾ-l-h | Allāh | 2:192:4, 2:193:8, 2:194:17, 2:194:20, 2:195:4, 2:195:12, 2:196:4, 2:196:68, 2:196:71 | sesi ini; 2:7:2 (QAC menyatakan ʾ-l-h; diperdebatkan) | **DRAF** |
| gh-f-r | ghafūr | 2:192:5 | sesi ini; 2:58:16 | TERVALIDASI |
| r-ḥ-m | raḥīm | 2:192:6 | sesi ini; 2:37:11 | TERVALIDASI |
| q-t-l | qātala (bentuk III) | 2:193:1 | sesi ini; 2:54:14 | TERVALIDASI |
| k-w-n | kāna | 2:193:4, 2:193:6, 2:196:19, 2:196:62 | sesi ini; 2:10:11 | TERVALIDASI |
| f-t-n | fitnah | 2:193:5 | sesi ini; 2:102:32 | TERVALIDASI |
| d-y-n | dīn | 2:193:7 | sesi ini; 2:132:11 | TERVALIDASI |
| ʿ-d-w | iʿtadā (bentuk VIII); ʿudwān (maṣdar) | 2:193:12, 2:194:8, 2:194:10, 2:194:14 | sesi ini; 2:36:12 | TERVALIDASI |
| ẓ-l-m | ẓalama | 2:193:15 | sesi ini; 2:17:15 | TERVALIDASI |
| sh-h-r | shahr | 2:194:1, 2:194:3 | sesi ini; 2:185:1 | TERVALIDASI |
| ḥ-r-m | ḥaruma; ḥurmah | 2:194:2, 2:194:4, 2:194:5, 2:196:66 | sesi ini; 2:85:20 | TERVALIDASI |
| q-ṣ-ṣ | qiṣāṣ | 2:194:6 | sesi ini; 2:178:6 | TERVALIDASI |
| m-th-l | mithl | 2:194:12 | sesi ini; 2:17:1 | TERVALIDASI |
| w-q-y | ittaqā (bentuk VIII) | 2:194:16, 2:194:22, 2:196:67 | sesi ini; 2:21:11 | TERVALIDASI |
| ʿ-l-m | ʿalima | 2:194:18, 2:196:69 | sesi ini; 2:13:19 | TERVALIDASI |
| n-f-q | anfaqa (bentuk IV) | 2:195:1 | sesi ini; 2:3:8 | TERVALIDASI |
| s-b-l | sabīl | 2:195:3 | sesi ini; 2:108:18 | TERVALIDASI |
| l-q-y | alqā (bentuk IV) | 2:195:6 | sesi ini; 2:14:2 | TERVALIDASI |
| y-d-y | yad | 2:195:7 | sesi ini; 2:66:5 | TERVALIDASI |
| h-l-k | tahlukah | 2:195:9 | sesi ini | TERVALIDASI |
| ḥ-s-n | aḥsana (bentuk IV) | 2:195:10, 2:195:14 | sesi ini; 2:58:20 | TERVALIDASI |
| ḥ-b-b | aḥabba (bentuk IV) | 2:195:13 | sesi ini; 2:165:9 | TERVALIDASI |
| t-m-m | atamma (bentuk IV) | 2:196:1 | sesi ini; 2:124:6 | TERVALIDASI |
| ḥ-j-j | ḥajj | 2:196:2, 2:196:40, 2:196:52 | sesi ini; 2:76:18 | TERVALIDASI |
| ʿ-m-r | ʿumrah | 2:196:3, 2:196:38 | sesi ini; 2:96:12 | TERVALIDASI |
| ḥ-ṣ-r | aḥṣara (bentuk IV) | 2:196:6 | sesi ini | TERVALIDASI |
| y-s-r | istaysara (bentuk X) | 2:196:8, 2:196:42 | sesi ini; 2:185:31 | TERVALIDASI |
| h-d-y | hady | 2:196:10, 2:196:16, 2:196:44 | sesi ini; 2:16:5 | TERVALIDASI |
| ḥ-l-q | ḥalaqa | 2:196:12 | sesi ini | TERVALIDASI |
| r-ʾ-s | raʾs | 2:196:13, 2:196:26 | sesi ini | TERVALIDASI |
| b-l-gh | balagha | 2:196:15 | sesi ini | TERVALIDASI |
| ḥ-l-l | maḥill | 2:196:17 | sesi ini; 2:168:7 | TERVALIDASI |
| m-r-ḍ | mariḍa | 2:196:21 | sesi ini; 2:10:3 | TERVALIDASI |
| ʾ-dh-y | adhan | 2:196:24 | sesi ini | TERVALIDASI |
| f-d-y | fidyah | 2:196:27 | sesi ini; 2:85:18 | TERVALIDASI |
| ṣ-w-m | ṣiyām | 2:196:29, 2:196:48 | sesi ini; 2:183:6 | TERVALIDASI |
| ṣ-d-q | ṣadaqah | 2:196:31 | sesi ini; 2:23:20 | TERVALIDASI |
| n-s-k | nusuk | 2:196:33 | sesi ini; 2:128:11 | TERVALIDASI |
| ʾ-m-n | āmana | 2:196:35 | sesi ini; 2:3:2 | TERVALIDASI |
| m-t-ʿ | tamattaʿa (bentuk V) | 2:196:37 | sesi ini; 2:36:17 | TERVALIDASI |
| w-j-d | wajada | 2:196:47 | sesi ini; 2:96:1 | TERVALIDASI |
| th-l-th | thalāthah | 2:196:49 | sesi ini | TERVALIDASI |
| y-w-m | yawm | 2:196:50 | sesi ini; 2:8:7 | TERVALIDASI |
| s-b-ʿ | sabʿah | 2:196:53 | sesi ini; 2:29:14 | TERVALIDASI |
| r-j-ʿ | rajaʿa | 2:196:55 | sesi ini; 2:18:6 | TERVALIDASI |
| ʿ-sh-r | ʿasharah | 2:196:57 | sesi ini; 2:60:12 | TERVALIDASI |
| k-m-l | kamala | 2:196:58 | sesi ini; 2:185:36 | TERVALIDASI |
| ʾ-h-l | ahl | 2:196:63 | sesi ini; 2:105:6 | TERVALIDASI |
| ḥ-ḍ-r | ḥaḍara | 2:196:64 | sesi ini; 2:133:5 | TERVALIDASI |
| s-j-d | masjid | 2:196:65 | sesi ini; 2:34:4 | TERVALIDASI |
| sh-d-d | shadda | 2:196:72 | sesi ini; 2:74:10 | TERVALIDASI |
| ʿ-q-b | ʿiqāb | 2:196:73 | sesi ini; 2:143:27 | TERVALIDASI |

Kontrol jumlah token berkonten per akar: n-h-y 2, ʾ-l-h 9, gh-f-r 1, r-ḥ-m 1, q-t-l 1, k-w-n 4, f-t-n 1, d-y-n 1, ʿ-d-w 4, ẓ-l-m 1, sh-h-r 2, ḥ-r-m 4, q-ṣ-ṣ 1, m-th-l 1, w-q-y 3, ʿ-l-m 2, n-f-q 1, s-b-l 1, l-q-y 1, y-d-y 1, h-l-k 1, ḥ-s-n 2, ḥ-b-b 1, t-m-m 1, ḥ-j-j 3, ʿ-m-r 2, ḥ-ṣ-r 1, y-s-r 2, h-d-y 3, ḥ-l-q 1, r-ʾ-s 2, b-l-gh 1, ḥ-l-l 1, m-r-ḍ 1, ʾ-dh-y 1, f-d-y 1, ṣ-w-m 2, ṣ-d-q 1, n-s-k 1, ʾ-m-n 1, m-t-ʿ 1, w-j-d 1, th-l-th 1, y-w-m 1, s-b-ʿ 1, r-j-ʿ 1, ʿ-sh-r 1, k-m-l 1, ʾ-h-l 1, ḥ-ḍ-r 1, s-j-d 1, sh-d-d 1, ʿ-q-b 1 =
**84 token berkonten** (75 TERVALIDASI tingkat token + 9 DRAF tingkat token).

**DRAF akar (1 akar):**
1. **ʾ-l-h — *Allāh* (9 kemunculan): DRAF karena akar diperdebatkan**
   (standar §3, warisan; DRAF hanya untuk lema *Allāh*). Kesembilan
   halaman morfologi dibuka sesi ini dan menyatakan akar *hamza lām hā*,
   tetapi status tetap DRAF mengikuti standar — bukti halaman saja tidak
   menaikkan status tanpa keputusan manusia (D-935). Lema *ilāh* tidak
   muncul di rentang ini.

**Token DRAF tingkat token (9):** 2:192:4, 2:193:8, 2:194:17, 2:194:20,
2:195:4, 2:195:12, 2:196:4, 2:196:68, 2:196:71.

**Token fungsi — tanpa akar (46 token, bukan DRAF):** 2:192 (2):
*fa-in* (1), *fa-inna* (3); 2:193 (6): *ḥattā* (2), *lā* (3),
*fa-in* (9), *fa-lā* (11), *illā* (13), *ʿalā* (14); 2:194 (7):
*fa-man* (7), *ʿalaykum* (9), *ʿalayhi* (11), *mā* (13), *ʿalaykum*
(15), *anna* (19), *maʿa* (21, saksi 48); 2:195 (4): *fī* (2),
*wa-lā* (5), *ilā* (8), *inna* (11); 2:196 (27): *fa-in* (5),
*fa-mā* (7), *min* (9), *wa-lā* (11), *ḥattā* (14), *fa-man* (18),
*minkum* (20), *aw* (22), *bihi* (23), *min* (25), *min* (28),
*aw* (30), *aw* (32), *fa-idhā* (34, saksi 49), *fa-man* (36),
*ilā* (39), *fa-mā* (41), *min* (43), *fa-man* (45), *lam* (46),
*fī* (51), *idhā* (54, saksi 50), *tilka* (56), *dhālika* (59),
*li-man* (60), *lam* (61), *anna* (70).
**Nama diri — tanpa akar (0 token, bukan DRAF):** tidak ada nama diri
pada rentang ini.
Kontrol: 84 + 46 + 0 = 130; per ayat: 2:192: 4 + 2 + 0 = 6; 2:193:
9 + 6 + 0 = 15; 2:194: 15 + 7 + 0 = 22; 2:195: 10 + 4 + 0 = 14;
2:196: 46 + 27 + 0 = 73.

### §4.2 — Akar baru dan bukan-akar-baru

**Akar baru di Al-Baqarah (8, semuanya TERVALIDASI):** n-h-y (*intahā*,
2:192:2, 2:193:10), h-l-k (*tahlukah*, 2:195:9), ḥ-ṣ-r (*uḥṣirtum*,
2:196:6), ḥ-l-q (*taḥliqū*, 2:196:12), r-ʾ-s (*ruʾūs*, 2:196:13, 26),
b-l-gh (*yablugha*, 2:196:15), ʾ-dh-y (*adhan*, 2:196:24), th-l-th
(*thalāthah*, 2:196:49). **Total akar Baqarah kini 320 (310 TERVALIDASI,
10 DRAF)** (D-937, D-938).

Verifikasi 0-hit (D-937): pola eksak `| akar |` DAN pencarian
bebas kedelapan akar itu di seluruh 67 berkas anotasi dan dossier
2:1–191 = 0 hit; cek kata Arab pada Tanzil 2:1–191: نهى, هلك, حصر, حلق,
راس/رءوس, اذى, ثلاث = 0 hit token; pola بلغ memberi 1 hit palsu —
*bil-ghayb* (2:3, gh-y-b), bukan b-l-gh. Koordinator memverifikasi ulang
0-hit kedelapan akar itu atas seluruh berkas dossier/anotasi 2:1–191
(pola eksak DAN pencarian bebas) — 0 hit terkonfirmasi (lihat §9.1).

**Bukan akar baru (dicek):** ḥ-l-l — sudah 2:168:7 (*ḥalāl*);
n-f-q — sudah 2:3:8 (*yunfiqūn* — format tabel dossier 2:1–5 memakai
`ن ف ق (n-f-q)`, sehingga pola `| n-f-q |` 0 hit — jebakan format,
bukan akar baru; D-939); ʿ-m-r — sudah 2:96:12, 21 (*yuʿammaru*, bentuk II;
*ʿumrah* 2:196 lema baru, akar sama); ḥ-j-j — sudah 2:76:18
(*li-yuḥājjūkum*); y-s-r — sudah 2:185:31 (*al-yusra*); f-d-y —
sudah 2:85:18 (*tufādūhum*) dan 2:184 (*fidyah*); m-t-ʿ — sudah
2:36:17 (*matāʿ*) dan 2:126 (*fa-umattiʿuhu*); n-s-k — sudah
2:128:11 (*manāsik* — jangan tertukar dengan n-s-kh 2:106:2
*nansakh*); s-b-ʿ — sudah 2:29:14 (*sabʿa*); w-j-d — sudah 2:96:1
(*la-tajidannahum*); ʿ-q-b — sudah 2:143:27 (*ʿaqibayhi*); ʿ-sh-r —
sudah 2:60:12 (*ithnatā ʿashrata*); k-m-l — sudah 2:185:36
(*li-tukmilū*); ḥ-ḍ-r — sudah 2:133:5 (*ḥaḍara*); ṣ-d-q — sudah
2:23:20 (*ṣādiqīn*); l-q-y — sudah 2:14:2 (*laqū*); y-d-y — sudah
2:66:5 (*yadayhā*); h-d-y — sudah 2:16:5 (*hudā*; *hady* 2:196 lema
baru, akar sama); gh-f-r — sudah 2:58:16 (*naghfir*); r-ḥ-m — sudah
2:37:11 (*al-raḥīm*); q-t-l — sudah 2:54:14 (*fa-qtulū*); k-w-n —
sudah 2:10:11 (*kānū*); f-t-n — sudah 2:102:32 (*fitnah*); d-y-n —
sudah 2:132:11 (*al-dīn*); ʿ-d-w — sudah 2:36:12 (*ʿaduww*);
ẓ-l-m — sudah 2:17:15 (*ẓulumātin*); sh-h-r — sudah 2:185:1
(*shahru ramaḍān*); ḥ-r-m — sudah 2:85:20 (*muḥarramun*); q-ṣ-ṣ —
sudah 2:178:6 (*al-qiṣāṣ*); m-th-l — sudah 2:17:1 (*mathaluhum*);
w-q-y — sudah 2:21:11 (*tattaqūn*); ʿ-l-m — sudah 2:13:19
(*yaʿlamūn*); s-b-l — sudah 2:108:18 (*al-sabīl*); ḥ-s-n — sudah
2:58:20 (*al-muḥsinīn*); ḥ-b-b — sudah 2:165:9 (*aḥabba*); t-m-m —
sudah 2:124:6 (*fa-atammahunna*); m-r-ḍ — sudah 2:10:3 (*maraḍun*);
ṣ-w-m — sudah 2:183:6 (*al-ṣiyām*); ʾ-m-n — sudah 2:3:2 (*yuʾminūn*
— format dossier 2:1–5 memakai `ء م ن (a-m-n)`); y-w-m — sudah
2:8:7 (*al-yawm*); r-j-ʿ — sudah 2:18:6 (*yarjiʿūn*); ʾ-h-l — sudah
2:105:6 (*ahli l-kitāb*); s-j-d — sudah 2:34:4 (*usjudū*); sh-d-d —
sudah 2:74:10 (*ashaddu*).
**Bukan akar naik status:** tidak ada akar DRAF kumulatif sebelumnya yang
muncul kembali dengan halaman terbuka sesi ini kecuali a-l-h (lema
*Allāh* tetap DRAF).
**Koreksi diri tim anotasi (dicatat):** daftar awal sempat melewatkan ḥ-l-l
(*maḥill*, 2:196:17) sehingga akar terhitung 52; pemeriksaan silang jumlah
token berkonten per akar (84 lokus berakar) menangkap selisih 1 token dan
memperbaikinya menjadi **53 akar / 55 lema** — angka di berkas ini sudah
yang terkoreksi.

### §4.3 — Catatan morfologi dan ẓarf per lokus

**Klasifikasi ẓarf per lokus (konvensi D-35 dossier 2:86–90):** kata ẓarf yang
menurut QAC berakar → berkonten; yang tanpa akar menurut QAC → fungsi.
**Tidak ada generalisasi per kelas kata**: label LOC/T saja tidak
menentukan; yang menentukan adalah ada-tidaknya akar pada halaman
morfologi QAC per lokus. Pencarian label adverb pada ke-130 halaman
morfologi sesi ini menemukan TIGA lokus berlabel adverb (T/LOC), semuanya
diringkas di bawah; tidak ada lokus adverb lain pada rentang ini.

- **Saksi 48 — *maʿa* (2:194:21, LOC).** QAC: "location adverb" —
  **tanpa akar** (tidak ada kalimat akar dan tidak ada tautan kamus
  akar). Tanpa akar → **fungsi**. Preseden: saksi 22 *maʿa* (2:164:38,
  LOC, tanpa akar) = fungsi.
- **Saksi 49 — *fa-idhā* (2:196:34, T).** QAC: "time adverb" —
  **tanpa akar** (tidak ada kalimat akar dan tidak ada tautan kamus
  akar). Tanpa akar → **fungsi**. Preseden: saksi 41 *wa-idhā* 2:186:1
  dan saksi 42 *idhā* 2:186:10, keduanya T tanpa akar → fungsi.
- **Saksi 50 — *idhā* (2:196:54, T).** QAC: "time adverb" —
  **tanpa akar** (tidak ada kalimat akar dan tidak ada tautan kamus
  akar). Tanpa akar → **fungsi**. Preseden sama dengan saksi 49.
- **Revisi ẓarf D-48 (2:61–65) tidak diubah** — tetap KONFLIK dan
  menunggu keputusan manusia (D-942).
- **Saksi bebas berikutnya: saksi 51.**

**Bukan saksi ẓarf (tidak ada lokus ẓarf berakar pada rentang ini):**
tidak ada kata ẓarf berlabel T/LOC yang berakar pada rentang ini —
ketiga saksi 48–50 semuanya tanpa akar. *ḥattā* (2:193:2, 2:196:14)
dilabel QAC "preposition", bukan adverb — lihat D-943.

**Catatan morfologi per ayat:**
- **Berhenti berperang (2:192:1–6).** *fa-ini ntahaw fa-inna llāha
  ghafūrun raḥīm* (n-h-y BARU bentuk VIII, ʾ-l-h DRAF, gh-f-r, r-ḥ-m)
  menutup ayat. Ayat terpendek rentang ini dan ayat terpendek Juz 2
  sejauh ini.
- **Perang hingga tiada fitnah (2:193:1–15).** *waqātilūhum ḥattā lā
  takūna fitnatun wa-yakūna d-dīnu lillāhi* (q-t-l bentuk III, k-w-n,
  f-t-n, d-y-n, ʾ-l-h DRAF) + *fa-ini ntahaw falā ʿudwāna illā ʿalā
  ẓ-ẓālimīn* (n-h-y bentuk VIII, ʿ-d-w maṣdar, ẓ-l-m) menutup ayat.
- **Bulan haram dan qiṣāṣ (2:194:1–22).** *al-shahru l-ḥarāmu
  bil-shahri l-ḥarāmi wal-ḥurumātu qiṣāṣ* (sh-h-r, ḥ-r-m, q-ṣ-ṣ) +
  *fa-mani ʿtadā ʿalaykum fa-ʿtadū ʿalayhi bi-mithli mā ʿtadā
  ʿalaykum* (ʿ-d-w bentuk VIII, m-th-l) + *wa-ittaqū llāha wa-ʿlamū
  anna llāha maʿa l-muttaqīn* (w-q-y bentuk VIII, ʾ-l-h DRAF, ʿ-l-m,
  *maʿa* saksi 48, w-q-y) menutup ayat.
- **Infak dan jangan binasakan diri (2:195:1–14).** *wa-anfiqū fī
  sabīli llāhi walā tulqū bi-aydīkum ilā t-tahlukati* (n-f-q bentuk
  IV, s-b-l, ʾ-l-h DRAF, l-q-y bentuk IV, y-d-y, h-l-k BARU) +
  *wa-aḥsinū inna llāha yuḥibbu l-muḥsinīn* (ḥ-s-n bentuk IV, ʾ-l-h
  DRAF, ḥ-b-b bentuk IV, ḥ-s-n) menutup ayat.
- **Haji dan umrah (2:196:1–73).** *wa-atimmū l-ḥajja wal-ʿumrata
  lillāhi* (t-m-m bentuk IV, ḥ-j-j, ʿ-m-r, ʾ-l-h DRAF) + *fa-in
  uḥṣirtum fa-mā istaysara mina l-hadyi* (ḥ-ṣ-r BARU bentuk IV mabnī
  majhūl, y-s-r bentuk X, h-d-y) + *walā taḥliqū ruʾūsakum ḥattā
  yablugha l-hadyu maḥillahu* (ḥ-l-q BARU, r-ʾ-s BARU, b-l-gh BARU,
  h-d-y, ḥ-l-l) + *fa-man kāna minkum marīḍan aw bihi adhan min
  raʾsihi fa-fidyatun min ṣiyāmin aw ṣadaqatin aw nusukin* (k-w-n,
  m-r-ḍ, ʾ-dh-y BARU, r-ʾ-s, f-d-y, ṣ-w-m, ṣ-d-q, n-s-k) + *fa-idhā
  amintum fa-man tamattaʿa bil-ʿumrati ilā l-ḥajji fa-mā istaysara
  mina l-hadyi* (*fa-idhā* saksi 49, ʾ-m-n, m-t-ʿ bentuk V, ʿ-m-r,
  ḥ-j-j, y-s-r bentuk X, h-d-y) + *fa-man lam yajid fa-ṣiyāmu
  thalāthati ayyāmin fī l-ḥajji wa-sabʿatin idhā rajaʿtum* (w-j-d,
  ṣ-w-m, th-l-th BARU, y-w-m, ḥ-j-j, s-b-ʿ, *idhā* saksi 50, r-j-ʿ) +
  *tilka ʿasharatun kāmilatun dhālika li-man lam yakun ahluhu
  ḥāḍirī l-masjidi l-ḥarāmi* (ʿ-sh-r, k-m-l, ʾ-h-l, ḥ-ḍ-r, s-j-d,
  ḥ-r-m) + *wa-ittaqū llāha wa-ʿlamū anna llāha shadīdu l-ʿiqābi*
  (w-q-y bentuk VIII, ʾ-l-h DRAF, ʿ-l-m, sh-d-d, ʿ-q-b) menutup ayat.
  Ayat terpanjang rentang ini dan ayat terpanjang Juz 2 sejauh ini.
- **Akar paling sering:** ʾ-l-h 9×; 3 akar muncul 4× (k-w-n, ʿ-d-w,
  ḥ-r-m); 3 akar muncul 3× (w-q-y, ḥ-j-j, h-d-y); 8 akar muncul 2×
  (n-h-y, sh-h-r, ʿ-l-m, ḥ-s-n, ʿ-m-r, y-s-r, r-ʾ-s, ṣ-w-m);
  38 akar muncul 1×; *Allāh* muncul 9× (semuanya DRAF).
- **Label QAC dicatat apa adanya (D-943):** *ḥattā* (2:193:2, 2:196:14)
  dilabel QAC "preposition" — dicatat apa adanya; *fa-man*
  (2:194:7, 2:196:18, 36, 45) dilabel QAC "conditional noun" (*man*
  sharṭ) — dicatat apa adanya; *fa-mā* (2:196:7, 41) dilabel QAC
  "relative pronoun" — dicatat apa adanya.

## §5 — Perbandingan tafsir

Sumber: Hamka, *Tafsir Al-Azhar* Jilid 1 (pemindaian archive.org, item
`tafsiralazhar08_201912` — Jilid 1 yang sama dengan Juz 1); Quraish Shihab,
*Tafsir Al-Mishbah* Jilid 1 (PDF storage.googleapis.com, Lentera Hati cet.
I–V 2000–2005); Kemenag tahlili + ringkas (sesi ini tahlili dibaca primer
dari surahquran.com "Tafsir Al-tahlili" — blok tahlili TIDAK TAMPIL di
litequran.net sesi ini; ringkas dari litequran.net, disilang-cek surahquran.com
"Tafsir Al-wajiz" 5/5). Jalalayn sekunder via surahquran.com. Detail penuh
di berkas kerja tim tafsir; di sini ringkasan per ayat + pluralitas +
pola. Nomor halaman Hamka dan Al-Mishbah = DRAF.

### §5.1 — QS 2:192 (jika mereka berhenti, Allah Maha Pengampun lagi Maha Penyayang)

- **Hamka** (hlm. 447–448, bahasan "Kewajiban Berperang Mempertahankan Diri", kepala "Ayat 191-193" hlm. 447; dikutip bersama 190–191 pada hlm. 444): balasan adalah penghajaran sampai jera; kalau mereka telah jera, kaum Muslimin tidak boleh menghajar lagi; tegakkan sifat Allah Yang Pengampun dan Penyayang; kaum Muslimin tidak boleh dipermain-mainkan.
- **Al-Mishbah** (AYAT 192–193 hlm. 421–422, kepala gabungan "Kelompok XV ayat 192-193"): dua tingkat berhenti — berhenti dari memusuhi (hentikan serangan dan permusuhan) dan berhenti dari kekufuran (Allah mengampuni pula mereka karena Allah Maha Pengampun lagi Maha Penyayang).
- **Tahlili** (blok gabungan "(191, 192)", dirujuk dari dossier 2:187–191, D-951): syarat ganda — menghentikan peperangan DAN akhirnya menjadi mukmin, barulah mereka tidak boleh diganggu; hadis Fathu Makkah dari Ibnu Abbas (Bukhari-Muslim) tentang tanah haram.
- **Ringkas:** berhenti melakukan tindakan agresif, menyerang umat Islam di tempat suci, kemudian mengajak berdamai; mempertimbangkan untuk menerima ajaran Allah; sikap mereka itu harus dihargai; jika benar-benar masuk Islam, kekejaman mereka diampuni Allah.
- **Jalalayn (sekunder):** berhenti dari kekafiran lalu masuk Islam.
- Pola ringkas: TURUNAN DEKAT (SEBAGIAN) — sedang; dua unsur pokok dibawa (lihat §5.7). Pluralitas: §5.6.1.

### §5.2 — QS 2:193 (perangilah mereka sampai tidak ada lagi fitnah dan agama hanya bagi Allah; jika mereka berhenti, tidak ada permusuhan kecuali terhadap orang-orang zalim)

- **Hamka** (hlm. 447–448): teruskan menghajar sampai tunduk dan mengaku kalah, sampai tidak berkutik lagi bagi yang masih melawan; orang Islam tidak boleh menghancurkan orang yang tidak berdaya; doktrin perang — Islam tidak dipaksakan dengan pedang (saksi hidup: Kristen Maroni di Libanon, Suria, Kopti di Mesir, vs Muslim Spanyol).
- **Al-Mishbah** (AYAT 192–193 hlm. 421–422): dua pemaknaan "mereka" — musyrikin Mekah (fitnah = syirik dan penganiayaan; Mekah harus bersih dari syirik, kota damai lahir dan batin) vs pelaku agresi umum (fitnah = segala bentuk ketidakadilan, termasuk kebebasan beragama); analogi visa dan wewenang negara; "orang-orang yang zalim" mencakup orang kafir yang terus agresi DAN kaum muslimin yang melanggar tuntunan penghentian permusuhan.
- **Tahlili:** perangi sampai mereka tidak punya kekuatan lagi menganiaya dan merintangi, sehingga Islam dapat dijalankan "dengan tulus ikhlas, bebas dari ketakutan, gangguan dan tekanan"; zalim = memulai lagi atau kembali kepada kekafiran dan memfitnah orang-orang Islam.
- **Ringkas:** fitnah = teror, rintangan, dan gangguan keamanan dan ketertiban; keadaan kondusif untuk menciptakan perdamaian; zalim = orang-orang yang tidak memiliki tekad untuk berdamai.
- **Jalalayn (sekunder):** fitnah = kesyirikan; berhenti dari kesyirikan → jangan langgar mereka; orang yang telah menghentikan kekeliruannya bukan orang aniaya.
- Pola ringkas: TURUNAN DEKAT (SEBAGIAN) — sedang. Pluralitas: §5.6.2.

### §5.3 — QS 2:194 (bulan haram dengan bulan haram; segala yang dihormati berlaku hukum kisas; balasan setimpal)

- **Hamka** (dikutip bersama 195 hlm. 449, dibahas hlm. 449–450): hurumat = empat kesucian (bulan suci, tanah suci, masjid suci, ihram haji-umrah); qisas = pukul lawan pukul, hantam lawan hantam; "melanggar" = memulai penyerangan; sebab turun Ibnu Jarir/Ibnu Abbas (mimpi Umrah, 1.200 sahabat, Zul Qaidah tahun keenam, Hudaibiyah, Umratul Qadha' tahun ketujuh); takwa = sikap jiwa yang awas dan waspada, niat semata-mata beribadat tetapi diri mesti dipelihara, tidak boleh mati konyol.
- **Al-Mishbah** (AYAT 194 hlm. 423–424): DUA pemahaman "bulan Haram" — pengganti (umrah qadha' mengganti bulan yang dihalangi tahun lalu) vs keempat bulan haram secara umum (yang tidak menghormati maka dia pun tidak dihormati); keempat bulan: Muharram, Rajab, Dzulqa'dah, Dzulhijjah; Imam Syafi'i — persamaan penuh, cara dan alat pembalasan harus sama (dari huruf ba' pada *bi mitsli*) — vs ulama lain yang hanya mempersamakan dalam nilai; pintu pemaafan bagi yang bertaubat tetap harus dibuka; **bulan keberangkatan Hudaibiyah disebut "Dzulhijjah tahun keenam Hijrah"** — kontras dengan Hamka (Zul Qaidah) dan tahlili 190 (Zulkaidah tahun keenam) — D-958.
- **Tahlili:** boleh membalas pada bulan haram, termasuk pada 'umratul qaḍā'; tidak boleh berlebih-lebihan; harus bertakwa.
- **Ringkas:** daftar empat bulan haram (Zulkaidah, Zulhijah, Muharam, Rajab); dam (denda) bagi pelanggar larangan berihram; kaum muslim pada posisi membela diri dan membela kehormatan agama.
- **Jalalayn (sekunder):** pembalasan disebut "serangan" karena sama dengan timpalannya dalam bentuk dan rupa; takwa dalam membela diri = jangan melampaui batas.
- Pola ringkas: TURUNAN DEKAT (SEBAGIAN) — KUAT. Pluralitas: §5.6.3.

### §5.4 — QS 2:195 (berinfaklah di jalan Allah; jangan jerumuskan diri ke dalam kebinasaan; berbuat baiklah)

- **Hamka** (dikutip hlm. 449, dibahas hlm. 451–454, bahasan "Berjuang Pada Jalan Allah"): kebinasaan = bakhil, takut mengeluarkan uang, malas berkurban (Huzaifah; Ibnu Abbas) — dan semangat tanpa ilmu perang serta tanpa kesatuan komando (pelajaran Uhud); hadis Abu Ayub al-Anshari — ayat turun menuju Anshar yang berbisik-desus hendak kembali mengurus harta setelah Islam menang — beserta kisah Aslam bin Imran di Konstantinopel; penyerbu gagah berani yang gugur mencapai syahid, bukan menjatuhkan diri ke dalam kebinasaan; ulama su' kaki tangan penjajah memakai ayat ini untuk mematikan semangat jihad; doktrin perang Islam (surat dan utusan, jizyah, dzimmi), semangat baja Turki, Jenderal Sudirman, Hizbullah, bambu runcing, kekalahan Arab dari Israel; ihsan = memperbaiki mutu amal, ibadat, dan segala yang bersangkutan dengan peperangan.
- **Al-Mishbah** (AYAT 195 — kepala di bawah hlm. 424, uraian berlanjut hlm. 426; **kutipan Indonesia + awal uraian TIDAK DAPAT DIBACA — folio 425 hilang dari salinan PDF**, D-947): sebagaimana terbaca — berani vs ceroboh melalui kutipan al-Jahizh (berani = melangkah dengan perhitungan teliti walau hasil belum pasti); makna kedua — jangan tidak menafkahkan harta, karena harta yang tidak dinafkahkan membinasakan pemiliknya di hari Kemudian; ihsan lebih tinggi dan lebih dalam daripada adil (memberi lebih banyak, mengambil lebih sedikit); hadis "Allah mewajibkan ihsan atas segala sesuatu" dan definisi ihsan sebagai menyembah Allah seakan-akan melihat-Nya. Uraian yang terbaca dimulai tengah kalimat pada hlm. 426 ("kecerobohan...").
- **Tahlili:** kikir membiayai perang = membinasakan diri; jihad tanpa persiapan dan persediaan lengkap serta bersama orang-orang yang lemah iman dan kemauannya = kebinasaan; niat yang baik dalam infak *fī sabīlillāh*.
- **Ringkas:** kebinasaan = "tindakan bunuh diri dan menyalurkan harta untuk berbuat maksiat"; infak disalurkan untuk fakir miskin, anak yatim, beasiswa, rumah sakit, masjid, jalan raya, perpustakaan, panti jompo, rumah singgah, balai latihan kerja.
- **Jalalayn (sekunder):** kebinasaan = meninggalkan/mengeluarkan dana untuk jihad sehingga musuh lebih kuat.
- Pola ringkas: TURUNAN DEKAT (SEBAGIAN) — **PALING LEMAH pada rentang ini** (2 unsur pokok, keduanya juga bunyi ayat itu sendiri; pembanding Al-Mishbah tidak lengkap — D-954). Pluralitas: §5.6.4.

### §5.5 — QS 2:196 (sempurnakanlah haji dan umrah karena Allah; ihsar, fidyah, dan haji tamattu')

- **Hamka** (dikutip hlm. 454–455, dibahas hlm. 455–462, bahasan "Syariat Haji dan Umrah"): susunan perintah (puasa → harta halal → hilal → izin berperang → haji); "sempurnakanlah" = pengakuan dan penyempurnaan pusaka Ibrahim (niat Tauhid + manasik); rukun haji lima; empat penafsiran *atimmū* (Sufyan as-Tsauri: sempurnakan tujuan, jangan tersambil; Ibnu Habil: ifrad, jangan tamattu'/qiran; Muqatil: bersihkan; setengah ulama: nafkah dari harta halal); umrah bukan Rukun Islam — wajib vs sunnat diperselisihkan, tetapi bila dimulai wajib disempurnakan; jumhur: syariat haji resmi tahun kesembilan (Abu Bakar Amirul-Haj; haji wada' tahun kesepuluh, 82 hari sebelum wafat) vs penyelidikan lain: tahun keempat (Ali Imran 3:97; Uhud tahun keempat); Hanafi (kirim dam ke Makkah) vs mazhab lain (sembelih di tempat terhalang, karena Nabi menyembelih di Hudaibiyah); tiga macam haji (Qiran, Tamattu', Ifrad) beserta kaifiyat dan keafdalan menurut mazhab; puasa tiga hari sesudah hari Nahar (hadis Bukhari-Muslim dari Ibnu Umar); tujuh hari boleh "selama dalam kapal" bagi orang Indonesia; penutup QS. al-Hajj 22:37 (yang mencapai Allah ialah takwa).
- **Al-Mishbah** (AYAT 196 hlm. 427–431; **Kelompok XVI dibuka pada 196**, D-957): jihad ganda (perang = jihad keluar; haji = jihad ke dalam jiwa); tiga penafsiran *atimmū* (sempurnakan masing-masing; perintah melaksanakan sehingga wajib; hanya kesempurnaan pelaksanaan, bukan hukum) — putusan: haji wajib bagi yang mampu sekali seumur hidup, umrah diperselisihkan (wajib vs sunnah), Nabi sekali berhaji dan empat kali berumrah; *lillah* — hanya haji di antara lima rukun Islam yang digarisbawahi dengan kata *lillah* (QS. Ali 'Imran 3:97) — dan bahaya gelar haji yang mengalihkan dari tujuan *lillah*; kesepakatan ulama ayat turun tahun keenam Hijrah; ihsar Syafi'i (terhalang semata-mata oleh musuh) vs ulama lain (sakit, kekurangan biaya, alasan apapun); tempat penyembelihan — tempat terhalang (mayoritas ulama) vs sekitar Masjidil Haram (mazhab Abu Hanifah); puasa tiga hari sebaiknya tanggal 6, 7, 8 Dzulhijjah (sebelum wukuf di Arafah); "tujuh" sebagai penegasan bukan "banyak"; jarak penduduk Haram ~86 km; takwa diperoleh melalui pengetahuan.
- **Tahlili** (sebagaimana tampil di surahquran.com — **berakhir pada fidyah sakit; bagian tamattu' tidak dibahas dalam blok yang tampil**, D-952): "haji mulai diwajibkan... pada tahun ke enam Hijri" — kontras dengan Hamka (jumhur tahun kesembilan; penyelidikan tahun keempat) — D-959; rukun/wajib/sunnah dan muḥarramāt beserta damnya; bersetubuh sebelum tawaf ifāḍah membatalkan haji dan umrah; Imam Malik (umrah setahun dua kali makruh); pengganti hadyu berlapis (makanan seharga hewan, lalu puasa tiap mud = satu hari); fidyah sakit 3 ṣā' (10,5 liter).
- **Ringkas:** struktur Pertama/Kedua/Ketiga; rukhshah (dispensasi); domisili jauh "seperti kaum muslim Indonesia".
- **Jalalayn (sekunder):** tempat penyembelihan menurut Syafii = tempat terkepung; fidyah = puasa 3 hari atau sedekah 3 sukat makanan pokok kepada 6 miskin atau kurban kambing; 'au' = pilihan; bercukur tanpa halangan pun wajib fidyah; puasa 3 hari sewaktu ihram, sebelum tanggal 7 Zulhijah (lebih utama sebelum tanggal 6; makruh hari Arafah; tidak boleh hari tasyrik menurut salah satu pendapat Syafii); tidak berada = kurang dari dua marhalah (Syafii); tamattu' mencakup qiran.
- Pola ringkas: TURUNAN DEKAT (SEBAGIAN) — **PALING KUAT pada rentang ini** (5–6 unsur pokok, D-954). Pluralitas: §5.6.5.

### §5.6 — Pluralitas sensitif (pendapat berlabel sumber, bukan satu keputusan)

#### §5.6.1 — Kapan berhenti berperang; berhenti dari memusuhi vs berhenti dari kekufuran (2:192). PLURALITAS TERPENTING #1 rentang ini.

Hamka: balasan adalah penghajaran sampai jera; kalau mereka telah jera, kaum Muslimin tidak boleh menghajar lagi; tegakkan sifat Allah Yang Pengampun dan Penyayang; kaum Muslimin tidak boleh dipermain-mainkan. Al-Mishbah: dua tingkat berhenti — berhenti dari memusuhi (hentikan serangan) dan berhenti dari kekufuran (Allah mengampuni pula mereka). Tahlili (blok gabungan 191–192): syarat ganda — menghentikan peperangan DAN akhirnya menjadi mukmin, barulah mereka tidak boleh diganggu; hadis Fathu Makkah tentang tanah haram. Ringkas: berhenti melakukan tindakan agresif, mengajak berdamai, mempertimbangkan menerima ajaran Allah; sikap mereka harus dihargai; jika benar-benar masuk Islam, kekejaman mereka diampuni Allah. Jalalayn (sekunder): berhenti dari kekafiran lalu masuk Islam. Disajikan berlabel; berkas ini tidak memutuskan.

#### §5.6.2 — Sampai kapan perang; apa itu fitnah; siapa "orang-orang yang zalim" (2:193). PLURALITAS TERPENTING #2 rentang ini.

Hamka: teruskan menghajar sampai tunduk dan mengaku kalah, sampai tidak berkutik lagi bagi yang masih melawan; orang Islam tidak boleh menghancurkan orang yang tidak berdaya; doktrin perang — Islam tidak dipaksakan dengan pedang (saksi hidup: Kristen Maroni di Libanon, Suria, Kopti di Mesir, vs Muslim Spanyol). Al-Mishbah: dua pemaknaan "mereka" — musyrikin Mekah (fitnah = syirik dan penganiayaan; Mekah harus bersih dari syirik, kota damai lahir dan batin) vs pelaku agresi umum (fitnah = segala bentuk ketidakadilan, termasuk kebebasan beragama); analogi visa dan wewenang negara; "orang-orang yang zalim" mencakup orang kafir yang terus agresi DAN kaum muslimin yang melanggar tuntunan penghentian permusuhan — jika itu terjadi, Allah membiarkan mereka dilanda agresi melalui makhluk atau manusia lain. Tahlili: perangi sampai mereka tidak punya kekuatan lagi menganiaya dan merintangi, sehingga Islam dapat dijalankan "dengan tulus ikhlas, bebas dari ketakutan, gangguan dan tekanan"; zalim = memulai lagi atau kembali kepada kekafiran dan memfitnah orang-orang Islam. Ringkas: fitnah = teror, rintangan, dan gangguan keamanan dan ketertiban; zalim = orang-orang yang tidak memiliki tekad untuk berdamai. Jalalayn (sekunder): fitnah = kesyirikan; berhenti dari kesyirikan → jangan langgar mereka; orang yang telah menghentikan kekeliruannya bukan orang aniaya. Disajikan berlabel; berkas ini tidak memutuskan.

#### §5.6.3 — Bulan haram dengan bulan haram; hurumat dan qisas; persamaan penuh vs persamaan nilai (2:194). PLURALITAS TERPENTING #3 rentang ini.

Hamka: hurumat = empat kesucian (bulan suci, tanah suci, masjid suci, ihram haji-umrah); qisas = pukul lawan pukul, hantam lawan hantam; "melanggar" = memulai penyerangan; sebab turun Ibnu Jarir/Ibnu Abbas (mimpi Umrah, 1.200 sahabat, Zul Qaidah tahun keenam, Hudaibiyah, Umratul Qadha' tahun ketujuh); takwa = sikap jiwa yang awas dan waspada, niat semata-mata beribadat tetapi diri mesti dipelihara, tidak boleh mati konyol. Al-Mishbah: DUA pemahaman "bulan Haram" — pengganti (umrah qadha' mengganti bulan yang dihalangi tahun lalu) vs keempat bulan haram secara umum (yang tidak menghormati maka dia pun tidak dihormati); Imam Syafi'i — persamaan penuh, cara dan alat pembalasan harus sama (dari huruf ba' pada *bi mitsli*) — vs ulama lain yang hanya mempersamakan dalam nilai; pintu pemaafan bagi yang bertaubat tetap harus dibuka; **bulan keberangkatan Hudaibiyah disebut "Dzulhijjah tahun keenam Hijrah"** — kontras dengan Hamka (Zul Qaidah) dan tahlili 190 (Zulkaidah tahun keenam) — D-958. Tahlili: boleh membalas pada bulan haram, termasuk pada 'umratul qaḍā'; tidak boleh berlebih-lebihan; harus bertakwa. Ringkas: daftar empat bulan haram; dam bagi pelanggar larangan berihram; kaum muslim pada posisi membela diri dan membela kehormatan agama. Jalalayn (sekunder): pembalasan disebut "serangan" karena sama dengan timpalannya dalam bentuk dan rupa; takwa dalam membela diri = jangan melampaui batas. Disajikan berlabel; berkas ini tidak memutuskan.

#### §5.6.4 — Apa itu tahlukah; berani vs ceroboh; ihsan vs adil (2:195). PLURALITAS TERPENTING #4 rentang ini.

Hamka: kebinasaan = bakhil, takut mengeluarkan uang, malas berkurban (Huzaifah; Ibnu Abbas) — dan semangat tanpa ilmu perang serta tanpa kesatuan komando (pelajaran Uhud); hadis Abu Ayub al-Anshari — ayat turun menuju Anshar yang berbisik-desus hendak kembali mengurus harta setelah Islam menang — beserta kisah Aslam bin Imran di Konstantinopel; penyerbu gagah berani yang gugur mencapai syahid, bukan menjatuhkan diri ke dalam kebinasaan; ulama su' kaki tangan penjajah memakai ayat ini untuk mematikan semangat jihad; ihsan = memperbaiki mutu amal, ibadat, dan segala yang bersangkutan dengan peperangan. Al-Mishbah (sebagaimana terbaca): berani vs ceroboh melalui kutipan al-Jahizh — berani = melangkah dengan perhitungan teliti walau hasil belum pasti; makna kedua — jangan tidak menafkahkan harta, karena harta yang tidak dinafkahkan membinasakan pemiliknya di hari Kemudian; ihsan lebih tinggi dan lebih dalam daripada adil (memberi lebih banyak, mengambil lebih sedikit); hadis "Allah mewajibkan ihsan atas segala sesuatu" dan definisi ihsan sebagai menyembah Allah seakan-akan melihat-Nya. Tahlili: kikir membiayai perang = membinasakan diri; jihad tanpa persiapan dan persediaan lengkap serta bersama orang-orang yang lemah iman dan kemauannya = kebinasaan; niat yang baik dalam infak *fī sabīlillāh*. Ringkas: kebinasaan = "tindakan bunuh diri dan menyalurkan harta untuk berbuat maksiat"; infak disalurkan untuk fakir miskin, anak yatim, beasiswa, rumah sakit, masjid, jalan raya, perpustakaan, panti jompo, rumah singgah, balai latihan kerja. Jalalayn (sekunder): kebinasaan = meninggalkan/mengeluarkan dana untuk jihad sehingga musuh lebih kuat. Disajikan berlabel; berkas ini tidak memutuskan. **Batas baca:** awal uraian Al-Mishbah 195 tidak terbaca (folio 425 hilang), sehingga pluralitas dari sisi Al-Mishbah pada ayat ini tidak lengkap (D-947).

#### §5.6.5 — Hukum haji dan umrah; makna atimmū; ihsar; tempat penyembelihan hadyu; tahun diwajibkannya haji (2:196). PLURALITAS TERPENTING #5 rentang ini.

Hamka: susunan perintah (puasa → harta halal → hilal → izin berperang → haji); "sempurnakanlah" = pengakuan dan penyempurnaan pusaka Ibrahim (niat Tauhid + manasik); rukun haji lima; empat penafsiran *atimmū* (Sufyan as-Tsauri: sempurnakan tujuan, jangan tersambil; Ibnu Habil: ifrad, jangan tamattu'/qiran; Muqatil: bersihkan; setengah ulama: nafkah dari harta halal); umrah bukan Rukun Islam — wajib vs sunnat diperselisihkan, tetapi bila dimulai wajib disempurnakan; jumhur: syariat haji resmi tahun kesembilan (Abu Bakar Amirul-Haj; haji wada' tahun kesepuluh, 82 hari sebelum wafat) vs penyelidikan lain: tahun keempat (Ali Imran 3:97; Uhud tahun keempat); Hanafi (kirim dam ke Makkah) vs mazhab lain (sembelih di tempat terhalang, karena Nabi menyembelih di Hudaibiyah); tiga macam haji (Qiran, Tamattu', Ifrad) beserta kaifiyat dan keafdalan menurut mazhab; puasa tiga hari sesudah hari Nahar (hadis Bukhari-Muslim dari Ibnu Umar); tujuh hari boleh "selama dalam kapal" bagi orang Indonesia; penutup QS. al-Hajj 22:37 (yang mencapai Allah ialah takwa). Al-Mishbah: jihad ganda (perang = jihad keluar; haji = jihad ke dalam jiwa); tiga penafsiran *atimmū* (sempurnakan masing-masing; perintah melaksanakan sehingga wajib; hanya kesempurnaan pelaksanaan, bukan hukum) — putusan: haji wajib bagi yang mampu sekali seumur hidup, umrah diperselisihkan (wajib vs sunnah), Nabi sekali berhaji dan empat kali berumrah; *lillah* — hanya haji di antara lima rukun Islam yang digarisbawahi dengan kata *lillah* (QS. Ali 'Imran 3:97) — dan bahaya gelar haji yang mengalihkan dari tujuan *lillah*; kesepakatan ulama ayat turun tahun keenam Hijrah; ihsar Syafi'i (terhalang semata-mata oleh musuh) vs ulama lain (sakit, kekurangan biaya, alasan apapun); tempat penyembelihan — tempat terhalang (mayoritas ulama) vs sekitar Masjidil Haram (mazhab Abu Hanifah); puasa tiga hari sebaiknya tanggal 6, 7, 8 Dzulhijjah (sebelum wukuf di Arafah); "tujuh" sebagai penegasan bukan "banyak"; jarak penduduk Haram ~86 km; takwa diperoleh melalui pengetahuan. Tahlili: "haji mulai diwajibkan... pada tahun ke enam Hijri" — kontras dengan Hamka (jumhur tahun kesembilan; penyelidikan tahun keempat) — D-959; rukun/wajib/sunnah dan muḥarramāt beserta damnya; bersetubuh sebelum tawaf ifāḍah membatalkan haji dan umrah; Imam Malik (umrah setahun dua kali makruh); pengganti hadyu berlapis (makanan seharga hewan, lalu puasa tiap mud = satu hari); fidyah sakit 3 ṣā' (10,5 liter). Ringkas: struktur Pertama/Kedua/Ketiga; rukhshah (dispensasi); domisili jauh "seperti kaum muslim Indonesia". Jalalayn (sekunder): tempat penyembelihan menurut Syafii = tempat terkepung; fidyah = puasa 3 hari atau sedekah 3 sukat makanan pokok kepada 6 miskin atau kurban kambing; 'au' = pilihan; bercukur tanpa halangan pun wajib fidyah; puasa 3 hari sewaktu ihram, sebelum tanggal 7 Zulhijah (lebih utama sebelum tanggal 6; makruh hari Arafah; tidak boleh hari tasyrik menurut salah satu pendapat Syafii); tidak berada = kurang dari dua marhalah (Syafii); tamattu' mencakup qiran. Disajikan berlabel; berkas ini tidak memutuskan.

### §5.7 — Pola Kemenag ringkas terhadap Al-Mishbah (D-953)

**Temuan: pola "ringkas = parafrasa dekat Al-Mishbah" BERLANJUT PENUH pada
rentang ini — 5/5 TURUNAN DEKAT (SEBAGIAN).** Setelah 5/5 pada 2:152–156
(awal rantai penuh baru, setelah rantai lama PUTUS di 2:147–151), 5/5 pada
2:157–161 (rentang penuh kedua), 5/5 pada 2:162–166 (rentang penuh ketiga),
5/5 pada 2:167–171 (rentang penuh keempat), 5/5 pada 2:172–176 (rentang penuh
kelima), 5/5 pada 2:177–181 (rentang penuh keenam), 5/5 pada 2:182–186
(rentang penuh ketujuh), dan 5/5 pada 2:187–191 (rentang penuh kedelapan),
pada 2:192–196 ringkas kembali dekat dengan Al-Mishbah pada **kelima ayat**
— masing-masing dengan dua sampai enam unsur pokok Al-Mishbah yang dibawa
hampir verbatim/parafrasa dekat — walau materi khas Al-Mishbah yang lain
mayoritas absen, sehingga klasifikasinya tetap **sebagian**, bukan penuh.
Ini adalah **rentang penuh kesembilan berturut-turut dalam rantai baru**
yang dibuka 2:152–156. Klasifikasi mengikuti skala dossier sebelumnya:
TURUNAN DEKAT (SEBAGIAN) = satu-dua unsur pokok Al-Mishbah dibawa hampir
verbatim/parafrasa dekat, tetapi materi khas Al-Mishbah yang lain mayoritas
absen; CAMPURAN = kerangka/frasa kunci sejajar tetapi materi khas Al-Mishbah
mayoritas absen tanpa unsur pokok yang dibawa dekat. Pada rentang ini tidak
ada ayat yang CAMPURAN dan tidak ada yang VERBATIM PENUH (tidak ada satu pun
ayat yang ringkasnya menyalin satu paragraf penuh Al-Mishbah).

**Catatan atribusi (F-334, dossier 2:147–151):** teks "ringkas" litequran.net
ditemukan identik verbatim 5/5 dengan "Tafsir Al-wajiz" (Zuhaili) pada
surahquran.com — atribusi label "ringkas Kemenag" dipertanyakan dan
menunggu konfirmasi cetakan; TIDAK ada perubahan label retroaktif. Pada
rentang ini kesamaan itu terkonfirmasi lagi: perbandingan visual langsung
kedua versi sesi ini menunjukkan wajiz == ringkas litequran 5/5 setelah
normalisasi spasi dan varian tipografi (D-955). Temuan ini TIDAK mengubah
klasifikasi pola dalam berkas ini: yang dibandingkan adalah teks
ringkas/wajiz sebagaimana dibaca terhadap Al-Mishbah, dan kedekatan tekstual
itu berdiri apa adanya; yang masih DRAF adalah label atribusinya, bukan
kedekatannya. Koordinator yang menetapkan label final.

- **2:192 — TURUNAN DEKAT, SEBAGIAN (berlanjut; SEDANG).** Unsur pokok yang
  dibawa: Al-Mishbah: "Maka jika mereka berhenti dari memusuhi kamu, maka
  hentikan pula serangan dan permusuhan kamu terhadap mereka" → ringkas:
  "Tetapi jika mereka berhenti melakukan tindakan agresif, menyerang umat
  Islam di tempat suci, kemudian mengajak berdamai" — parafrasa dekat; dan
  Al-Mishbah: "bila mereka berhenti pula dari kekufuran maka Allah akan
  mengampuni pula mereka karena memangnya Allah Maha Pengampun lagi Maha
  Penyayang" → ringkas: "bahkan jika mereka mengubah pola pikir dan
  benar-benar masuk Islam, kekejaman mereka diampuni Allah, maka sungguh,
  Allah Maha Pengampun, Maha Penyayang" — parafrasa dekat. Materi khas
  Al-Mishbah 192 yang absen pada ringkas: pembedaan dua tingkat berhenti
  (berhenti memusuhi vs berhenti dari kekufuran) sebagai struktur yang
  ditegaskan; uraian 191 yang menjadi konteks langsung (penganiayaan
  musyrikin Mekah, fitnah, Masjidil Haram) — ringkas 192 berdiri sendiri
  tanpa konteks itu. Materi yang hanya ada pada ringkas: "menyerang umat
  Islam di tempat suci"; "mengajak berdamai"; "mempertimbangkan untuk
  menerima ajaran Allah"; "sikap mereka itu harus dihargai"; "mengubah pola
  pikir" (D-954).
- **2:193 — TURUNAN DEKAT, SEBAGIAN (berlanjut; SEDANG).** Unsur pokok yang
  dibawa: Al-Mishbah: "perangilah mereka itu, sehingga tidak ada lagi fitnah
  yakni syirik dan penganiayaan... sehingga dengan demikian ketaatan itu
  hanya semata-mata untuk Allah" → ringkas: "Dan perangilah mereka itu
  sampai tidak ada lagi fitnah, yakni hingga keadaan kondusif untuk
  menciptakan perdamaian dengan berakhirnya teror, rintangan dan gangguan
  keamanan dan ketertiban, dan agama hanya bagi Allah semata sehingga
  setiap orang bisa menjalankan agama dengan tenang" — parafrasa dekat; dan
  Al-Mishbah: "jika mereka berhenti dari memusuhi kamu, maka tidak ada
  permusuhan lagi, baik dari kaum muslimin maupun dari Allah, kecuali
  terhadap orang-orang yang zalim" → ringkas: "Jika mereka berhenti dari
  berbuat teror, gangguan keamanan dan ketertiban, maka tidak ada lagi
  alasan bagi umat Islam untuk menampakkan permusuhan di antara umat
  manusia kecuali terhadap orang-orang zalim" — parafrasa dekat. Materi
  khas Al-Mishbah 193 yang absen pada ringkas: dua pemaknaan "mereka"
  (musyrikin Mekah vs pelaku agresi umum); Mekah harus bersih dari syirik
  dan menjadi kota damai; analogi visa dan wewenang negara; "orang-orang
  yang zalim" mencakup kaum muslimin yang melanggar tuntunan penghentian
  permusuhan. Materi yang hanya ada pada ringkas: "teror, rintangan dan
  gangguan keamanan dan ketertiban"; "keadaan kondusif untuk menciptakan
  perdamaian"; "orang-orang yang tidak memiliki tekad untuk berdamai dengan
  kaum Muslim" (D-954).
- **2:194 — TURUNAN DEKAT, SEBAGIAN (berlanjut; KUAT).** Unsur pokok yang
  dibawa: Al-Mishbah: "keempat bulan dimaksud adalah Muharram (bulan
  pertama), Rajab (bulan 7), Dzulqa'dah (bulan 11), dan Dzulhijjah (bulan
  12)" → ringkas: "bulan-bulan haram, yaitu Zulkaidah, Zulhijah, Muharam,
  dan Rajab" — parafrasa dekat (daftar yang sama, urutan berbeda); dan
  Al-Mishbah: "barang siapa yang melakukan agresi terhadap kamu pada bulan
  Haram atau di luarnya, maka lakukan pula agresi pembalasan yang persis
  sama atau, seimbang dengan agresinya terhadap kamu" → ringkas: "Oleh
  sebab itu barang siapa menyerang kamu, maka seranglah dia setimpal dengan
  serangannya terhadap kamu" — parafrasa dekat; dan Al-Mishbah: "Ayat ini
  diakhiri dengan pesan Bertakwalah kepada Allah... Allah bersama
  orang-orang yang bertakwa dengan dukungan bimbingan dan anugerah-Nya" →
  ringkas: "Bertakwalah kepada Allah dengan melaksanakan apa yang
  diwajibkan dan menjauhi apa yang diharamkan, dan ketahuilah bahwa keridaan
  dan kasih sayang Allah beserta orang-orang yang bertakwa setiap waktu" —
  parafrasa dekat. Materi khas Al-Mishbah 194 yang absen pada ringkas:
  dua pemahaman "bulan Haram" (pengganti umrah qadha' vs keempat bulan
  haram); konteks Hudaibiyah tahun keenam dan gencatan senjata sepuluh
  tahun; pendapat Imam Syafi'i tentang persamaan penuh (cara dan alat, dari
  huruf ba' pada bi mitsli) vs ulama lain yang hanya mempersamakan nilai;
  pintu pemaafan bagi yang bertaubat tetap harus dibuka. Materi yang hanya
  ada pada ringkas: "memberlakukan dam (denda) bagi yang melanggar larangan
  pada waktu berihram"; "Kaum muslim berada pada posisi membela diri dan
  membela kehormatan agama" (D-954).
- **2:195 — TURUNAN DEKAT, SEBAGIAN (berlanjut; PALING LEMAH PADA RENTANG
  INI).** Unsur pokok yang dibawa: Al-Mishbah: "jangan tidak menafkahkan
  harta kalian di jalan Allah, karena jika demikian kalian menjatuhkan diri
  ke dalam kebinasaan" → ringkas: "Dan janganlah kamu jatuhkan diri sendiri
  ke dalam kebinasaan dengan tangan sendiri" — parafrasa dekat; dan
  Al-Mishbah: "Karena itu berbuat baiklah... sesungguhnya Allah menyukai
  orang-orang yang berbuat ihsan" → ringkas: "dan berbuat baiklah. Sungguh,
  Allah menyukai orang-orang yang berbuat baik dengan ikhlas" — hampir
  verbatim. Materi khas Al-Mishbah 195 yang absen pada ringkas (sebagaimana
  terbaca): pembedaan berani vs ceroboh melalui kutipan al-Jahizh; harta
  yang tidak dinafkahkan membinasakan pemiliknya di hari Kemudian; hadis
  "Allah mewajibkan ihsan atas segala sesuatu" beserta definisi ihsan; ihsan
  lebih tinggi dan lebih dalam daripada adil. Materi yang hanya ada pada
  ringkas: daftar penyaluran infak (fakir miskin, anak yatim, beasiswa,
  rumah sakit, masjid, jalan raya, perpustakaan, panti jompo, rumah singgah,
  balai latihan kerja); "melakukan tindakan bunuh diri dan menyalurkan
  harta untuk berbuat maksiat" (D-954). **Catatan klasifikasi:** kedekatan
  ini bertumpu pada dua unsur pokok — sejajar dengan 2:188 dan 2:190 pada
  rentang lalu sebagai bukti terlemah; klasifikasinya tetap TURUNAN DEKAT
  (SEBAGIAN) atas dasar dua unsur pokok itu, tetapi harus dibaca dengan
  DUA catatan kelemahan: (a) kedua unsur itu juga merupakan bunyi ayat itu
  sendiri, sehingga kedekatannya lebih lemah daripada 188/190; (b) awal
  uraian Al-Mishbah 195 tidak terbaca (folio 425 hilang), sehingga tidak
  dapat dipastikan apakah ada unsur pokok lain pada bagian yang hilang yang
  sejajar atau justru bertentangan dengan ringkas (D-954).
- **2:196 — TURUNAN DEKAT, SEBAGIAN (berlanjut; PALING KUAT PADA RENTANG
  INI).** Unsur pokok yang dibawa: Al-Mishbah: "sempurnakanlah ibadah haji
  dan umrah dengan jalan melakukan segala sesuatu yang berkaitan dengan
  syarat, rukun dan sunnahnya. Laksanakanlah hal-hal tersebut karena Allah"
  → ringkas: "Dan sempurnakanlah ibadah haji dan umrah karena Allah dengan
  memenuhi syarat, wajib, rukun, maupun sunah-sunahnya dengan niat yang
  ikhlas semata-mata mengharapkan rida Allah" — hampir verbatim; dan
  Al-Mishbah: "jika kamu terkepung... maka sembelihlah kurban yang sangat
  mudah didapat... dan jangan kamu mencukur rambut kepala kamu selama kamu
  dalam keadaan berihram haji atau umrah sebelum kurban sampai di tempat
  penyembelihannya" → ringkas: "Tetapi jika kamu terkepung oleh musuh...
  Pertama, sembelihlah hadyu... yang mudah didapat, dan jangan kamu
  mencukur kepalamu... sebelum hadyu sampai di tempat penyembelihannya
  dengan tepat" — hampir verbatim; dan Al-Mishbah: "Jika ada di antara
  kamu... yang sakit... atau ada gangguan di kepalanya karena kutu atau
  gangguan apapun, lalu ia bercukur, maka wajiblah atasnya... berfidyah,
  yaitu berpuasa selama tiga hari atau bersedekah makanan untuk enam orang
  miskin atau berkurban dengan menyembelih seekor kambing" → ringkas:
  "Kedua, jika ada di antara kamu yang sakit atau ada gangguan di kepalanya
  lalu dia bercukur... maka dia wajib membayar fidyah... dengan memilih
  salah satu dari berpuasa, bersedekah atau berkurban" — parafrasa dekat;
  dan Al-Mishbah: "Apabila kamu telah merasa aman... bagi siapa yang ingin
  mengerjakan umrah sebelum haji, maka wajiblah ia menyembelih seekor
  kurban yang mudah didapat... jika ia tidak menemukan... dia wajib berpuasa
  tiga hari dalam masa haji sebelum wukuf di Arafah dan tujuh hari lagi
  apabila kamu telah pulang kembali... Itulah, yakni tiga tambah tujuh,
  sepuluh yang sempurna" → ringkas: "Ketiga, apabila kamu dalam keadaan
  aman... tamattu'... wajib menyembelih hadyu... jika dia tidak
  mendapatkannya... berpuasa tiga hari dalam musim haji dan tujuh hari
  setelah kamu kembali ke tanah air. Itu seluruhnya sepuluh hari secara
  keseluruhan" — parafrasa dekat; dan Al-Mishbah: "Demikian itu kewajiban
  membayar fidyah bagi orang-orang yang keluarganya tidak berada di Mesjid
  al-Haram" → ringkas: "Demikian itu, bagi orang yang keluarganya tidak
  ada, yakni tinggal atau menetap, di sekitar Masjidilharam melainkan
  berdomisili jauh di luar Mekah seperti kaum muslim Indonesia" — parafrasa
  dekat; dan Al-Mishbah: "Bertakwalah kepada Allah dan ketahuilah bahwa
  Allah sangat keras siksaan-Nya" → ringkas: "Bertakwalah kepada Allah dan
  ketahuilah bahwa Allah sangat keras hukuman-Nya bagi orang-orang yang
  tidak menaati perintah dan aturan-Nya" — hampir verbatim. Materi khas
  Al-Mishbah 196 yang absen pada ringkas: jihad ganda (perang = jihad
  keluar; haji = jihad ke dalam jiwa); tiga penafsiran atimmū beserta
  putusan (haji wajib sekali seumur hidup; umrah diperselisihkan); lillah
  dan bahaya gelar haji; kesepakatan ulama ayat turun tahun keenam Hijrah;
  ihsar Syafi'i vs ulama lain; tempat penyembelihan (mayoritas vs Abu
  Hanifah); puasa tiga hari sebaiknya tanggal 6, 7, 8 Dzulhijjah; "tujuh"
  sebagai penegasan bukan "banyak"; jarak ~86 km; takwa diperoleh melalui
  pengetahuan. Materi yang hanya ada pada ringkas: struktur Pertama/Kedua/
  Ketiga; "dalam keadaan aman dan damai, baik di perjalanan maupun di
  tempat-tempat pelaksanaan manasik haji"; "rukhshah (dispensasi)"; "seperti
  kaum muslim Indonesia" (D-954).

**Kesimpulan.** (a) Pola "ringkas = parafrasa/padatan Al-Mishbah" yang
kembali penuh pada 2:152–156 (5/5) dan berlanjut pada 2:157–161 (5/5),
2:162–166 (5/5), 2:167–171 (5/5), 2:172–176 (5/5), 2:177–181 (5/5),
2:182–186 (5/5), dan 2:187–191 (5/5) **berlanjut penuh pada 2:192–196 —
5/5 turunan dekat (sebagian)** — rentang penuh kesembilan berturut-turut
dalam rantai baru. (b) Kedekatannya tetap SEBAGIAN pada semua ayat: tidak
satu pun ayat yang ringkasnya menyalin satu paragraf penuh Al-Mishbah;
materi khas Al-Mishbah yang panjang (dua pemaknaan "mereka" dan analogi
visa pada 193; Syafi'i dan pintu pemaafan pada 194; al-Jahizh dan ihsan vs
adil pada 195; jihad ganda, lillah, dan gelar haji pada 196) tetap absen.
(c) Tiga ciri pada rentang ini: 2:196 adalah bukti turunan terkuat pada
rentang ini (lima sampai enam unsur pokok, D-954), sedangkan 2:195 adalah
bukti terlemah (dua unsur pokok, D-954) — dan 195 adalah satu-satunya ayat
pada rantai ini yang pembanding Al-Mishbah-nya tidak lengkap karena folio
hilang; ringkas 192, 193, 194, dan 195 menyerap rumusan yang tidak ada pada
Al-Mishbah sebagaimana dibaca (D-954); dan ringkas 196 memakai spesifikasi
domisili "kaum muslim Indonesia" sementara Al-Mishbah memakai ukuran jarak
~86 km (D-954). (d) Sisi ringkas pola ini TERKONFIRMASI secara independen
lewat dua situs (litequran.net dan surahquran.com "Tafsir Al-wajiz", teks
sama 5/5 setelah normalisasi spasi + varian tipografi); sisi Al-Mishbah
dibaca langsung dari PDF sesi ini — kesimpulan pola tetap **DRAF** sampai
cek cetakan *Tafsir Ringkas/Wajiz* (D-953); label atribusi "ringkas Kemenag"
sendiri dipertanyakan per F-334 (lihat catatan di atas) dan menunggu
konfirmasi cetakan.

### §5.8 — Asbabun nuzul (hanya dari sumber sekunder = DRAF)

Tidak ada klaim asbab tersendiri untuk 192 dan 193; Ibnu Jarir/Ibnu Abbas
tentang Umrah Qadha' pada 194; hadis Abu Ayub al-Anshari tentang Anshar
pada 195; kesepakatan ulama tahun keenam Hijrah dan Hudaibiyah pada 196 —
semuanya DRAF per standar §7; semuanya dari sumber sekunder (D-963).

### §5.9 — Catatan kaki Kemenag 2019 pada rentang ini

Lihat §3.5.1 (D-921): no. 54 dan 55 pada 2:194, no. 56 dan 57 pada 2:196;
2:192, 2:193, dan 2:195 tanpa catatan kaki; rantai 53 (2:191) → 54, 55
(2:194) → 56, 57 (2:196) → 58, 59 (2:197, pembanding batas).

## §6 — Qiraat dan rasm

Seluruh lapisan qiraat dan rasm DRAF (standar §6; D-964). Tidak ada temuan
qiraat baru sesi ini; qiraat selain Hafs seluruhnya DRAF, tanpa tabel varian
dari ingatan/agregator. Rasm Utsmani vs imla'i belum diputuskan.

## §7 — Daftar DRAF gabungan

Nomor D- final: **D-887 s.d. D-964 (78 butir)**, kontinu, tanpa duplikasi.
Rujukan silang ke nomor sementara tim (teks = T, anotasi = A, tafsir = F,
validasi = V) dicatat di tiap butir.

| No. | Butir | Status |
|---|---|---|
| D-887 | Teks Arab 5/5 byte-identik dengan berkas Tanzil v1.1 (SHA-256 berkas identik dengan nilai yang dikunci; SHA-256 per ayat diverifikasi ulang koordinator: 2:192 `f248c265…`, 2:193 `b7471fa8…`, 2:194 `daf72bef…`, 2:195 `155d9b90…`, 2:196 `d904a612…`). (T §1–§2, V §2) | DRAF (catatan) |
| D-888 | Token 130 (6/15/22/14/73); QAC = Quran.com = 130, selisih 0; kumulatif s.d. 2:196 = 3.670; Juz 2 berjalan = 1.177. (T D-P10, V D-P17, A exec) | TERKONFIRMASI (aritmetika) |
| D-889 | Syaddah 39 (3/5/7/5/19), 0 pola tertukar; total syaddah 2:1–196 = 1.081. Tidak ada penggabungan token QAC; selisih spasi mentah (143) vs QAC (130) = 13 tanda waqf mandiri. (T D-P04/D-P26, V §2, A D-P12) | DRAF (catatan) |
| D-890 | Tatweel ×0 pada rentang ini; total tatweel 2:1–196 = 45 (tidak berubah). Rantai ayat tanpa tatweel 2:190–196 (7 ayat) dan masih terbuka. (T D-P24, V D-P18, A D-P12) | DRAF (catatan) |
| D-891 | Tidak ada codepoint baru vs 2:1–191 (perbandingan programatis himpunan kosong). Tanwin kasrah U+064D ×5 (semuanya di 2:196); tanwin fathah ×2, tanwin dammah ×7. (T D-P25, V §2, A D-P12) | DRAF (catatan) |
| D-892 | Quran.com `text_uthmani`: 2/5 identik dengan Tanzil (2:192, 2:195) — seri ayat identik kini 23 (21 s.d. 2:191 + 2 sesi ini); selisih hanya 4 sisipan tatweel Quran.com sebelum dagger alif (2:193 ×2, 2:194 ×1, 2:196 ×1) — perbedaan rendering, bukan teks. (T D-P05, V D-P04/D-P29) | DRAF (catatan) |
| D-893 | Lapisan per-kata Quran.com memuat U+06ED (2/1/1/0/4) dan U+06E2 (0/0/0/0/2) — persis sama dengan AQC `quran-uthmani` tingkat ayat; **U+06E2 muncul pertama kali di lapisan per-kata** (*nusukin*, *ayyāmin* 2:196). Lapisan per-kata BUKAN saksi teks tingkat ayat. (T D-P05/D-P27, V D-P04b, A D-P11) | DRAF (catatan) |
| D-894 | AlQuranCloud `quran-uthmani` eksplisit vs Tanzil: 1/5 identik (2:195); selisih 10 sisipan mīm (U+06ED ×8, U+06E2 ×2 — *ghafūrun*, *raḥīmun*, *fitnatun*, *qiṣāṣun*, *adhan*, *fa-fidyatun*, *ʿasharatun*, *kāmilatun*; *nusukin*, *ayyāmin*). Waqf AQC sama persis dengan Tanzil 5/5. Jangan pakai AlQuranCloud sebagai saksi teks Arab. (T D-P06, V D-P05) | DRAF (catatan) |
| D-895 | Peringatan D-138 terverifikasi ulang (**ketiga belas kalinya**): endpoint AlQuranCloud tanpa edisi masih mengembalikan `quran-uthmani-quran-academy`; host `api.alqurancloud.com` gagal total (HTTP 000), host `api.alquran.cloud` berhasil (HTTP 200). (T D-P07, V D-P06) | DRAF (peringatan berdiri) |
| D-896 | Bayna.co tidak dapat dipakai: 404 pada kelima ayat (pola 404 sejak 2:71 berlanjut); beranda HTTP 302; `wordbyword.jsp` 403. Bukan saksi token; hitungan token bersandar pada QAC + Quran.com. (T D-P08, V D-P03b/D-P32, A D-P08) | DRAF (catatan) |
| D-897 | Anomali halaman bersama QAC (kelas D-294): 2:191/2:192 byte-identik (42.906 byte; MD5 `c640769f…`; 31 tautan: 25+6); 2:194/2:195 byte-identik (43.892 byte; MD5 `f9037fa5…`; 36 tautan: 22+14); 2:193 berdiri sendiri (33.905 byte; MD5 `af8a3ea8…`; 15 tautan); 2:196 berdiri sendiri (59.360 byte; MD5 `378b588e…`; 73 tautan, tanpa luberan ke 2:197). Hitungan diverifikasi lewat `wordmorphology.jsp` langsung (10 lokus tim teks; 130/130 tim anotasi; 130/130 tim validasi) + Quran.com. (T D-P03, V D-P03, A D-P05) | DRAF (catatan) |
| D-898 | 2:196 ayat terpanjang di Juz 2 sejauh ini (641 karakter, 73 token — melampaui 2:187, 619/65); di Surah 2 masih di bawah 2:102 (672 karakter, 74 token). 2:192 (6 token) terikat sebagai ayat terpendek di Surah 2 bersama 2:18 dan 2:152 (hanya 2:1 — 1 token — yang lebih pendek). (T D-P35, V D-P18 — dikoreksi koordinator §9.1 butir 2, A D-P07) | DRAF (catatan) |
| D-899 | **Koreksi atas dossier 2:187–191 §3.9:** frasa *qātilū fī sabīli llāh* (tanpa *wa-*) ada di **3 tempat (2:190, 2:244, 3:167)**, bukan 2 — klaim "2 tempat" pada dossier lalu hanya benar untuk bentuk ber-*wa* *wa-qātilū fī sabīli llāh* (2:190, 2:244). Terverifikasi programatis oleh koordinator (§9.1). (T D-P36) | DRAF (koreksi) |
| D-900 | **Koreksi metode normalisasi paralelisme (teks):** hapus spasi dari teks ternormalisasi dan frasa cari (tanpa ini, *yā-ayyuhā* satu token tidak tertangkap) dan hapus tanda kecil U+06DF/U+06E5/U+06E6/U+06E2/U+06ED/U+0656/U+0657 (tanpa ini, nol kecil U+06DF sesudah *qātilū* memutus frasa). Hitungan kontrol metode baru identik dengan dossier lalu (89/11, 220/26, 126 *kadhalika* — 126 kemunculan dalam 124 ayat; 13:17 dan 20:126 memuatnya dua kali; terverifikasi koordinator §9.1). (T D-P36) | DRAF (koreksi metode) |
| D-901 | **Koreksi metode normalisasi paralelisme (validasi, lintas-dossier):** normalisasi yang menghapus waslah SEBELUM mengubahnya menjadi alif memberi hitungan *alladhīna āmanū* yang salah, 237 — 17 lebih, semuanya bentuk berawalan *li-* (*li-lladhīna āmanū*: 5:82, 7:32, 9:61, 12:57, 19:73, 29:12, 36:47, 40:7, 41:44, 42:36, 45:14, 46:11, 57:13, 57:16, 57:21, 59:10, 66:11). Dengan waslah→alif DAHULU, hitungan yang benar adalah 220/26 (sesuai PUTUSAN koordinator). Koordinator mereproduksi 237 lewat pola tanpa alif awal (§9.1). Hitungan paralel sesi-sesi lalu yang memakai urutan strip-dahulu perlu dicek ulang dengan metode ini. (V D-P33) | DRAF (koreksi terverifikasi) |
| D-902 | Paralel terdekat rentang ini: 2:193 ≈ 8:39 (*wa-qātilūhum ḥattā lā takūna fitnah* sama persis sampai "fitnah"; 8:39 melanjutkan *wa-yakūna d-dīnu kulluhu lillāh* vs 2:193 *wa-yakūna d-dīnu lillāh*); *fa-man kāna minkum marīḍan* menghubungkan 2:196 ke 2:184 (fidyah puasa); *wa-ttaqū llāha wa-ʿlamū* ada di 6 tempat — semuanya di Al-Baqarah (2:194, 2:196, 2:203, 2:223, 2:231, 2:233). Tahlili 191–192 blok gabungan sudah dicatat di dossier 2:187–191 (D-868) — dossier ini cukup merujuk. (T D-P37, V D-P19) | DRAF (catatan) |
| D-903 | Ordinal *yā-ayyuhā lladhīna āmanū*: **putusan koordinator** — ordinal memakai frasa lengkap sebagai utama (2:183 = ke-5); kemunculan berikutnya **2:208 = ke-6**; frasa pendek hanya dengan label eksplisit. Tidak ada kemunculan pada rentang ini. Hitungan programatis sesi ini: frasa lengkap 89 se-Qur'an / 11 di Al-Baqarah; frasa pendek 220 / 26 — sama persis dengan dossier lalu; terverifikasi ulang koordinator. (T D-P30, V D-P26) | DRAF (putusan koordinator diterapkan) |
| D-904 | Halaman 30 = 2:191–196 (6 ayat) — Quran.com `by_page/30` = 6 ayat (semuanya rukuk 25, rubʿ 12); AlQuranCloud `page` 30 untuk 2:192–196. **Halaman 31 = 2:197–202 (6 ayat)** — Quran.com `by_page/31` = 6 ayat (semuanya rukuk 26, rubʿ 12); isi halaman 31 kini terverifikasi (menutup butir terbuka dossier lalu). (T D-P11, V D-P16/D-P30) | DRAF |
| D-905 | Rukuk 25 = 2:189–196 (8 ayat, berakhir 2:196); rukuk 26 dibuka 2:197 (Quran.com `ruku_number` 26 untuk 2:197–202 lewat `by_page/31`; AlQuranCloud sama). DRAF sampai cek cetakan Mushaf. (T D-P29, V D-P16) | DRAF |
| D-906 | Rubʿ 12 berlanjut (dibuka 2:189); tidak ada penanda rubʿ baru pada rentang ini (۞ ×0). **Hizb 4 / rubʿ 13 dibuka 2:203** — koordinator memverifikasi programatis: U+06DE muncul di 2:203 dan tidak ada pada 2:192–202 maupun 2:204–210. (T D-P28, V D-P16/D-P30) | DRAF |
| D-907 | Daftar ʿain kecil Bimas Surah 2 terverifikasi programatis untuk **keenam kalinya**: tepat 40 entri, identik dengan daftar dossier 2:172–176 s.d. 2:187–191; ʿain kecil di akhir 2:196 kini terverifikasi (menutup rukuk 25); ʿain kecil berikutnya di akhir 2:210. (T D-P31, V D-P17b) | DRAF (catatan) |
| D-908 | Waqf sama penuh 2/5 ayat (2:192, 2:195); berbeda 3/5 (2:193, 2:194, 2:196). Pola Bimas: ۗ ×8, ۚ ×3, ۖ ×1, ۛ ×2 (total 14, + ʿain kecil ×1); Tanzil: ۖ ×2, ۚ ×7, ۗ ×2, ۛ ×2 (total 13) — Bimas memakai satu waqf lebih banyak. Perbandingan posisi waqf dilakukan PER POSISI (per nomor kata QAC) — tidak ditemukan pemindahan posisi waqf Bimas pada rentang ini. (T D-P12, V D-P07) | DRAF |
| D-909 | Bimas menambah waqf: ۗ stl. *amintum* (2:196, kata 35) — satu-satunya penambahan waqf Bimas pada rentang ini, dan penambahan waqf Bimas pertama sejak ۙ stl. *ʿākifūn* di 2:187; penambahan waqf kedua yang tercatat dalam dua dossier terakhir (penghapusan ۚ 2:191 tercatat terpisah). (T D-P13, V D-P08) | DRAF |
| D-910 | Bimas menukar waqf: 4 di 2:196 (ۚ→ۗ stl. *lillāh*, ۖ→ۚ stl. *al-hady* kata 10, ۚ→ۗ stl. *maḥillahu*, ۚ→ۗ stl. *al-ḥarām*); 2 di 2:194 (ۚ→ۗ stl. *qiṣāṣ*, ۚ→ۖ stl. *ʿalaykum*); 1 di 2:193 (ۖ→ۗ stl. *lillāh*). (T D-P14, V D-P08) | DRAF |
| D-911 | Bimas 2:196: ۗ stl. *kāmilah* menempel di awal kata berikut (ۗذٰلِكَ) — sama tanda dengan Tanzil (ۗ), beda cara menempel (mandiri → menempel di awal kata berikut). Spasi ganda Arab Bimas ×1 di 2:196 (sebelum ۗذٰلِكَ); spasi sebelum ʿain kecil di akhir 2:196 adalah spasi tunggal. (T D-P15, V D-P31) | DRAF |
| D-912 | Perbedaan syaddah Bimas vs Tanzil: 40 vs 39 (+1 di 2:193: waw bersyaddah pada وَّيَكُوْنَ — idgham *wa-yakūna*). **Temuan lintas-dossier:** selisih ini adalah bagian dari pola sistematis Bimas se-Surah 2 (Bimas 1.970 vs Tanzil 1.846, +124; 69 kata berawalan waw+syaddah — Bimas menandai idgham dengan syaddah pada kata berikutnya). Rentang 2:187–191 yang sama persis (45 = 45) adalah pengecualian, bukan norma; perbandingan syaddah sesi-sesi lalu perlu dibaca dengan penjelasan ini. (T D-P17, V D-P10/D-P11) | DRAF (catatan) |
| D-913 | Perbedaan encoding Bimas vs Tanzil: dagger alif Bimas 18 vs Tanzil 10 (2:192 +1, 2:193 sama, 2:194 +2, 2:195 +2, 2:196 +3); maddah Bimas 4 vs Tanzil 5 (Bimas tanpa maddah di 2:195 pada وَاَحْسِنُوْا); tanpa waslah (0 vs 39) dan tanpa nol kecil (0 vs 12); tanpa waw kecil (0 vs 2) dan tanpa yeh kecil (0 vs 2); tatweel sama (0 = 0); alif subscript U+0656 Bimas 2 (di بِهٖٓ *bihī* dan رَّأْسِهٖ *ra'sihī*, 2:196) vs Tanzil 0; alif terbalik U+0657 Bimas 2 (di مَحِلَّهٗ *maḥillahu* dan اَهْلُهٗ *ahluhu*, 2:196) vs Tanzil 0; tanda ۛ sama (2 = 2, di 2:195). (T D-P17, V D-P10) | DRAF (catatan) |
| D-914 | **D-654 terkonfirmasi keenam kalinya:** Bimas memakai U+0656 (alif kecil bawah) dan U+0657 (ḍammah terbalik) secara konsisten menurut posisi vokal di seluruh Surah 2 — U+0656 ×100 (48 kata berbeda, konteks kasrah), U+0657 ×100 (69 kata berbeda, konteks ḍammah), tanpa satu pun silang dan tanpa satu kata pun yang memakai keduanya. Hitungan ini atas Arab DISPLAY. (V D-P27) | DRAF (jawaban terverifikasi) |
| D-915 | **Bimas 2:96 memuat ۛ U+06DB ×2 yang tidak ada di Tanzil (Bimas 6 vs Tanzil 4 se-Surah 2) — flag lintas-dossier tim validasi TERTUTUP:** sudah tercatat di dossier 2:96–100 (D-51: pasangan ta'ānuq U+06DB ×2 pada Bimas menggantikan ۚ tunggal Tanzil, plus ۚ sesudah *sanah*; identifikasi sebagai waqf at-ta'ānuq masih DRAF sampai cek cetakan). (V D-P11b) | DRAF (tertutup — sudah tercatat) |
| D-916 | **Catatan metode payload RSC Bimas:** regex naif tanpa terminator atas payload RSC menangkap 159 KB teks karena objek ayat terserialisasi sebagai satu string JSON raksasa; ekstraksi sesi ini memakai terminator `\"}` sesudah nilai teks dan menghasilkan tepat 79 entri (no. 4–82). **Arab 2:282 di payload RSC hanya berupa referensi `"$62"`, bukan teks** — parse payload saja KEHILANGAN arab 2:282 dan memberi hitungan U+0656/U+0657 99/97 yang salah; display adalah sumber yang benar untuk hitungan Surah-2-penuh (U+0656/U+0657 100/100, spasi ganda 60 ayat). Tim berikutnya: selalu silang-cek hitungan Surah-2-penuh dengan blok display, bukan hanya payload. (T D-P02, V D-P28) | DRAF (catatan metode) |
| D-917 | **Tanda ۛ U+06DB muncul lagi (2:195 ×2)** — pertama sejak 2:2; ayat dengan U+06DB di Surah 2 s.d. 2:196 hanya 2:2 dan 2:195 (4 kemunculan). (T D-P25, V D-P18) | DRAF (catatan) |
| D-918 | Metrik Tanzil s.d. 2:196: syaddah 1.081; tatweel 45; ۖ pada 74 ayat (97 kemunculan); ۙ tetap 5 (2:25, 2:120, 2:145, 2:159, 2:174); ۘ tetap 2 (2:26, 2:118); U+06ED tetap 3 (2:41, 2:99, 2:176); U+06E2 tetap 33; ۞ pada 11 ayat (0 baru); ۛ pada 2 ayat (2:2, 2:195 — 4 kemunculan). (T D-P32, A D-P12) | DRAF (catatan) |
| D-919 | Bimas seluruh Surah 2 (hitungan programatis atas Arab DISPLAY, 286 ayat): U+0656 = 100, U+0657 = 100 (tidak berubah); U+06E8 tetap 1 (hanya 2:180); U+06D4 di seluruh laman tetap 4×; tatweel Bimas seluruh Surah 2 = 28 (0 pada rentang ini); ayat spasi ganda Arab Bimas kini **61** (60 + 2:196). (T D-P33, V D-P27/D-P31) | DRAF (catatan) |
| D-920 | Atribusi terjemahan Bimas "Edisi Penyempurnaan 2019" (LPMQ): label edisi tidak tampak eksplisit pada laman Bimas (0 kemunculan "2019"/"Penyempurnaan"/"LPMQ"; laman dibaca langsung sesi ini, curl HTTP 200, 1.081.605 byte — ukuran sama persis dengan bacaan dossier 2:111–115 s.d. 2:187–191). Verifikasi akhir ke PDF/cetakan resmi 2019 masih diperlukan. (T D-P01, V D-P01) | DRAF |
| D-921 | Catatan kaki Kemenag: no. 54 dan 55 di 2:194, no. 56 dan 57 di 2:196 (tombol display + isi dari payload Bimas, pemetaan nomor↔ayat terverifikasi dua arah; rantai 53 (2:191) → 54, 55 (2:194) → 56, 57 (2:196)). Isi no. 54: "Maksudnya adalah bahwa jika diserang pada bulan haram, umat Islam diperbolehkan untuk membalas serangan pada bulan itu juga." Isi no. 55: "Sesuatu yang dihormati dapat berarti bulan haram, yaitu Zulkaidah, Zulhijah, Muharam, dan Rajab; tanah haram (Makkah); dan dalam keadaan berihram." Isi no. 56: "Hadyu adalah hewan ternak yang disembelih di tanah haram Makkah pada Iduladha dan hari-hari tasyrik karena menjalankan haji tamattu’ atau qiran, meninggalkan salah satu manasik haji atau umrah, mengerjakan salah satu larangan manasik, atau murni ingin mendekatkan diri kepada Allah Swt. sebagai ibadah sunah." Isi no. 57: "Fidyah (tebusan) karena tidak dapat menyempurnakan manasik haji dengan alasan tertentu." Isi tetap DRAF sampai verifikasi PDF/cetakan resmi 2019. No. 52 dan 53 dicek ulang sesi ini dan isinya identik dengan dossier 2:187–191. (T D-P02, V D-P12/D-P13, F D-P12) | DRAF |
| D-922 | Atribusi Saheeh International ("Saheeh" vs "Sahih", edisi) masih DRAF. Penanda `<sup>` pada Saheeh: 2/5 ayat (2:194 ×1, 2:196 ×4); R33: 2/5 ayat (2:194 ×2, 2:196 ×1) — hitungan memakai `"<sup"` (metode D-829 dossier lalu). Soft hyphen U+00AD 0 pada Saheeh maupun R33. (T D-P09, V D-P21) | DRAF |
| D-923 | Saheeh 2:192 tanpa sisipan kurung siku sama sekali — **ayat kedua dalam seri** (setelah 2:190). Sisipan kurung siku Saheeh: 0/5/3/3/8 per ayat. (T D-P09) | DRAF (catatan) |
| D-924 | AQC `id.indonesian` adalah redaksi ketiga (berbeda dari R33 dan 2019: "qishaash", "berfid-yah", "korban" untuk hadyu). (V D-P21, T §3.7) | DRAF |
| D-925 | Perbandingan redaksi 2:192 (§3.7): "Namun, jika mereka berhenti (memusuhimu)" (2019) vs "Tetapi jika mereka berhenti" (R33) vs "Kemudian jika mereka berhenti (dari memusuhi kamu)" (pra); "sesungguhnya Allah Maha Pengampun lagi Maha Penyayang" (2019/pra) vs "maka sungguh, Allah Maha Pengampun, Maha Penyayang" (R33). (T D-P19) | DRAF |
| D-926 | Perbandingan redaksi 2:193: "Perangilah mereka itu" (2019, tanpa "Dan") vs "Dan perangilah mereka itu" (R33/pra); "sampai tidak ada lagi fitnah" (2019/R33) vs "sehingga tidak ada fitnah lagi" (pra); "dan agama (ketaatan) hanya bagi Allah semata" (2019) vs "dan agama hanya bagi Allah semata" (R33) vs "dan (sehingga) ketaatan itu hanya semata-mata untuk Allah" (pra); "Jika mereka berhenti (melakukan fitnah)" (2019) vs "Jika mereka berhenti" (R33) vs "Jika mereka berhenti (dari memusuhi kamu)" (pra). (T D-P20) | DRAF |
| D-927 | Perbandingan redaksi 2:194: "Bulan haram dengan bulan haram dan (terhadap) sesuatu yang dihormati" (2019, tanpa koma) vs "…, dan (terhadap) sesuatu yang dihormati" (R33, berkoma) vs "…, dan pada sesuatu yang patut dihormati" (pra); "berlaku (hukum) kisas" (2019/R33) vs "berlaku hukum qishaash" (pra); "siapa yang menyerang kamu, seranglah setimpal dengan serangannya terhadapmu" (2019) vs "barang siapa menyerang kamu, maka seranglah dia setimpal dengan serangannya terhadap kamu" (R33) vs "barangsiapa yang menyerang kamu, maka seranglah ia, seimbang dengan serangannya terhadapmu" (pra); "Allah bersama orang-orang yang bertakwa" (2019) vs "Allah beserta orang-orang yang bertakwa" (R33/pra). (T D-P21) | DRAF |
| D-928 | Perbandingan redaksi 2:195: "Berinfaklah di jalan Allah" (2019) vs "Dan infakkanlah (hartamu) di jalan Allah" (R33) vs "Dan belanjakanlah (harta bendamu) di jalan Allah" (pra); "janganlah jerumuskan dirimu ke dalam kebinasaan" (2019) vs "dan janganlah kamu jatuhkan (diri sendiri) ke dalam kebinasaan dengan tangan sendiri" (R33) vs "dan janganlah kamu menjatuhkan dirimu sendiri ke dalam kebinasaan" (pra); **"dan berbuatbaiklah"** (2019 — dirangkai satu kata) vs **"dan berbuat baiklah"** (R33/pra — dua kata); "Sesungguhnya Allah menyukai" (2019) vs "Sungguh, Allah menyukai" (R33) vs "karena sesungguhnya Allah menyukai" (pra). (T D-P22) | DRAF |
| D-929 | Perbandingan redaksi 2:196: "Sempurnakanlah ibadah haji dan umrah karena Allah" (2019, tanpa "Dan") vs "Dan sempurnakanlah …" (R33/pra); "(sembelihlah) hadyu  yang mudah didapat" (2019 — **spasi ganda sesudah "hadyu"**) vs "(sembelihlah) hadyu yang mudah didapat" (R33, spasi tunggal) vs "(sembelihlah) korban yang mudah didapat" (pra — "korban"); "jangan mencukur (rambut) kepalamu" (2019) vs "jangan kamu mencukur kepalamu" (R33/pra); "Itulah sepuluh hari yang sempurna" (2019/pra) vs "Itulah sepuluh (hari) yang lengkap" (R33); "Ketentuan itu berlaku bagi orang yang keluarganya tidak menetap di sekitar Masjidilharam" (2019) vs "Demikian itu, bagi orang yang keluarganya tidak ada (tinggal) disekitar Masjidilharam" (R33) vs "Demikian itu (kewajiban membayar fidyah) bagi orang-orang yang keluarganya tidak berada (di sekitar) Masjidil Haram (orang-orang yang bukan penduduk kota Mekah)" (pra); "Allah Maha Keras hukuman-Nya" (2019) vs "Allah sangat keras hukuman-Nya" (R33) vs "Allah sangat keras siksaan-Nya" (pra). (T D-P23) | DRAF |
| D-930 | **"berbuatbaiklah" (2:195) dan spasi ganda sesudah "hadyu" (2:196)** pada terjemahan 2019 Bimas — keduanya ada pada teks terjemahan itu sendiri (payload: "hadyu56)  yang mudah didapat"), bukan artefak tombol. Apakah keduanya juga ada pada cetakan/PDF resmi 2019, atau hanya kesalahan laman daring — **perlu cek cetakan** (butir terbuka, §9.2 butir 3). (T D-P22/D-P23, V D-P15) | DRAF |
| D-931 | Pola "Demikanlah" pada pra-2019 diperiksa pada rentang ini: **tidak ditemukan** (kelima teks pra-2019 tidak memuat "Demikanlah" maupun "Demikianlah"). (T D-P23) | DRAF (catatan) |
| D-932 | Anomali Latin Bimas: (a) apostrof lurus ASCII (') pada *Fa'inintahau*/*fa'innallāha* (2:192 ×2), *bi'aidīkum* (2:195 ×1), *fa'in*/*ru'ūsakum*/*ra'sihī*/*fa'iżā* (2:196 ×4) — berbeda dengan ‘ (U+2018) di tempat lain; 2:193 tanpa apostrof lurus (0 lurus, 2 curly), 2:194 tanpa apostrof lurus (0 lurus, 8 curly); (b) inkonsistensi *Fa'inintahau* (2:192, dirangkai) vs *fa inintahau* (2:193, berspasi); (c) *fitnatuw* (2:193, tanwin + waw); (d) *au* bukan *aw* dan *ażam* (2:196); (e) *syadīdul-‘iqāb* (2:196, **sy** bukan *sh*); (f) *gafūrur* (2:192, **g** bukan *gh*). Tidak ada spasi ganda Latin pada rentang ini. Audit SKB 1987 atas Latin Bimas tetap DRAF sampai cek pedoman. (T D-P18, V D-P15/D-P20) | DRAF |
| D-933 | Catatan metode Quran.com API: pengambilan `by_key` tanpa parameter `fields`/`words` TIDAK mengembalikan `text_uthmani` maupun `words` sama sekali — selalu pakai `?fields=text_uthmani&words=true&word_fields=text_uthmani`. (T D-P27) | DRAF (catatan metode) |
| D-934 | Komposisi token: **84 berkonten (75 TERVALIDASI + 9 DRAF) + 46 fungsi + 0 nama diri = 130**; per ayat 2:192: 4+2+0 = 6; 2:193: 9+6+0 = 15; 2:194: 15+7+0 = 22; 2:195: 10+4+0 = 14; 2:196: 46+27+0 = 73. (A §7/D-P06) | DRAF (catatan) |
| D-935 | ʾ-l-h: *Allāh* (9 kemunculan) DRAF warisan; lema *ilāh* tidak muncul. Kesembilan halaman morfologi dibuka sesi ini dan menyatakan akar *hamza lām hā*; status tetap DRAF mengikuti standar §3. **Kemunculan *Allāh* terbanyak dalam satu rentang 5 ayat sejauh ini** (sebelumnya 7× pada 2:187–191). (A D-P01) | DRAF |
| D-936 | Akar rentang: **53 berbeda, 55 lema; 52 TERVALIDASI, 1 DRAF** (ʾ-l-h). 53 akar menyumbang 55 lema karena dua akar menyumbang lema rangkap: ʿ-d-w (*iʿtadā* + *ʿudwān*) dan ḥ-r-m (*ḥaruma* + *ḥurmah*). (A §7) | DRAF (catatan) |
| D-937 | **Akar baru di Al-Baqarah (8, semuanya TERVALIDASI):** n-h-y (*intahā*, 2:192:2, 2:193:10), h-l-k (*tahlukah*, 2:195:9), ḥ-ṣ-r (*uḥṣirtum*, 2:196:6), ḥ-l-q (*taḥliqū*, 2:196:12), r-ʾ-s (*ruʾūs*, 2:196:13, 26), b-l-gh (*yablugha*, 2:196:15), ʾ-dh-y (*adhan*, 2:196:24), th-l-th (*thalāthah*, 2:196:49). Verifikasi 0-hit: pola eksak `\| akar \|` DAN pencarian bebas di seluruh 67 berkas anotasi dan dossier 2:1–191 = 0 hit; cek kata Arab pada Tanzil 2:1–191: نهى, هلك, حصر, حلق, راس/رءوس, اذى, ثلاث = 0 hit token; hit palsu بلغ = *bil-ghayb* (2:3, gh-y-b), bukan b-l-gh. Koordinator memverifikasi ulang 0-hit kedelapan akar (§9.1). (A D-P09) | TERVALIDASI |
| D-938 | **Total akar Baqarah kini 320 (310 TERVALIDASI, 10 DRAF)** — basis 312 terKOREKSI (302 T + 10 D: a-l-h, n-w-s, y-q-n, ʾ-kh-r, ʾ-w-l, dh-w-y, w-y-l, ʿ-l-n, ṣ-r-ṭ, sh-ṭ-n). (A D-P09) | DRAF (catatan) |
| D-939 | **Jebakan format dossier 2:1–5:** tabel dossier itu memakai format `ن ف ق (n-f-q)` dan `ء م ن (a-m-n)`, sehingga pola `\| n-f-q \|` / `\| ʾ-m-n \|` memberi 0 hit padahal akar itu sudah ada (n-f-q sejak 2:3:8; ʾ-m-n sejak 2:3:2). Verifikasi 0-hit akar baru WAJIB memakai pola eksak DAN pencarian bebas atas SEMUA berkas (peringatan untuk tim berikut, §9.4). (A D-P09) | DRAF (peringatan metode) |
| D-940 | Konvensi lema 55 (konvensi D-320): nomina vs fiʿil dipisah; bentuk fiʿil turunan berbeda dihitung lema terpisah; ism fāʿil/ṣifah digabung ke lema dasarnya (*ẓālimīn*→*ẓalama*, *muttaqīn*→*ittaqā*, *muḥsinīn*→*aḥsana*, *kāmilah*→*kamala*, *ḥāḍirī*→*ḥaḍara*, *marīḍ*→*mariḍa*, *shadīd*→*shadda*, *ḥarām*→*ḥaruma*); ṣīghat mubālaghah lema tersendiri (*ghafūr*, *raḥīm*); maṣdar lema tersendiri (*ʿudwān*, *qiṣāṣ*, *maḥill*). **Varian hitungan:** bila *ʿudwān* digabung ke *iʿtadā*, lema 54; bila *ḥurmah* digabung ke *ḥaruma*, lema 54; bila keduanya digabung, lema 53; bila *marīḍ*, *shadīd*, *kāmilah* masing-masing lema tersendiri, lema 58. **Konvensi lema (D-288) tetap terbuka — tidak diputuskan** (§9.2 butir 4); terutama apakah *ḥurmah* (nomina jamak, 2:194:5) lema tersendiri dari *ḥarām* (ṣifah → *ḥaruma*). (A D-P10) | DRAF |
| D-941 | **Saksi ẓarf baru (3): saksi 48 — *maʿa* (2:194:21, LOC, tanpa akar → fungsi)** — preseden saksi 22; **saksi 49 — *fa-idhā* (2:196:34, T, tanpa akar → fungsi)** — preseden saksi 41/42; **saksi 50 — *idhā* (2:196:54, T, tanpa akar → fungsi)**. Tidak ada saksi ẓarf berakar pada rentang ini. Saksi bebas berikutnya: **saksi 51**. (A D-P04, §8) | DRAF |
| D-942 | Revisi ẓarf D-48 (2:61–65) tetap **KONFLIK** — tidak diubah, menunggu keputusan manusia. (A D-P04, V §7) | KONFLIK (menunggu manusia) |
| D-943 | Label QAC dicatat apa adanya (tidak diputuskan): *ḥattā* sebagai "preposition" (2:193:2, 2:196:14); *fa-man* sebagai "conditional noun" (2:194:7, 2:196:18, 36, 45); *fa-mā* sebagai "relative pronoun" (2:196:7, 41). (A D-P13) | DRAF |
| D-944 | Akar DRAF warisan yang muncul: hanya a-l-h (9×); ṣ-l-w, n-w-r, y-q-n, ʾ-w-l, ʾ-kh-r, sh-ṭ-n, n-w-s TIDAK muncul pada rentang ini. D-93 (ṣ-l-w), D-109 (n-w-r), D-419 (cakupan DRAF ṣ-w-b) tetap terbuka; tidak ada putusan baru soal ṣ-l-w, y-q-n, ʾ-w-l, ṣ-w-b, dan sengketa 7 vs 40 hari (2:80). *amintum* 2:196:35 berakar ʾ-m-n — BUKAN y-q-n; *ayyāmin* 2:196:50 berakar y-w-m — bukan ʾ-w-l; *yakun* 2:196:62 berakar k-w-n — bukan y-q-n. (A D-P02) | DRAF |
| D-945 | Nama diri: **0 token pada rentang ini** — rentang kedua berturut-turut tanpa nama diri (setelah 2:187–191). *Allāh* (PN menurut QAC, tetapi dihitung berkonten DRAF mengikuti konvensi seri — bukan nama diri). (A D-P03) | DRAF (catatan) |
| D-946 | Hamka LENGKAP 5/5 (ayat 192–193 dibahas hlm. 447–448, kepala "Ayat 191-193" hlm. 447; ayat 194 dikutip bersama 195 hlm. 449, dibahas hlm. 449–450; ayat 195 dikutip hlm. 449, dibahas hlm. 451–454 "Berjuang Pada Jalan Allah"; ayat 196 dikutip hlm. 454–455, dibahas hlm. 455–462 "Syariat Haji dan Umrah"). Nomor halaman menurut penomoran pada pemindaian archive.org = DRAF; belum disilang-cek ke edisi cetak Pustaka Nasional Singapura 1990. (F D-P01) | DRAF |
| D-947 | Quraish Shihab (Al-Mishbah) LENGKAP 5/5, dengan **SATU CELAH SALINAN pada 195**: AYAT 192 hlm. 421; AYAT 193 hlm. 421–422; AYAT 194 hlm. 423–424; AYAT 195 kepala di bawah hlm. 424, uraian berlanjut hlm. 426; AYAT 196 hlm. 427–431. **Folio 425 HILANG dari salinan PDF ini: folio melompat 424 → 426** (terverifikasi dari citra halaman: folio 424 pada PDF p439/pymupdf 452, folio 426 pada PDF p440/pymupdf 453). Akibatnya kutipan Indonesia AYAT 195 beserta awal uraiannya tidak dapat dibaca dari salinan ini; uraian 195 yang terbaca dimulai tengah kalimat pada hlm. 426 ("kecerobohan..."). Nomor halaman cetak = DRAF; OCR PDF garbled; belum disilang-cek ke edisi cetak Lentera Hati. (F D-P02) | DRAF |
| D-948 | **Folio 425 yang hilang MENJELASKAN anomali folio 427 pada dossier lalu:** pemetaan PDF-ke-folio: offset 15 pada hlm. 421–424 (PDF p436–439), offset 14 pada hlm. 426–431 (PDF p440–445) — pergeseran offset disebabkan folio 425 yang hilang, BUKAN kesalahan penomoran folio 427; folio 427 memang duduk pada PDF p441 (kepala AYAT 196). Butir D-867 dossier 2:187–191 **sebagian TERTUTUP** (anomali folio 427 terjelaskan). **Selisih 640 vs 653 hlm tetap terbuka** (pdfinfo sesi ini: PDF 640 hlm). Pengecekan salinan PDF Al-Mishbah lain untuk melengkapi AYAT 195 dicatat sebagai butir terbuka (§9.2 butir 6). (F D-P02) | DRAF (sebagian tertutup) |
| D-949 | Kepatuhan D-328: kepala ayat Al-Mishbah diperiksa langsung pada PDF sesi ini — "AYAT 192" (PDF p436, hlm. 421), "AYAT 193" (PDF p436, hlm. 421), "AYAT 194" (PDF p438, hlm. 423), "AYAT 196" (PDF p441, hlm. 427) masing-masing mengutip ayat yang sesuai nomornya; kepala "AYAT 195" (di bawah hlm. 424) terverifikasi dari CITRA halaman — teks Arab 2:195 terbaca pada gambar halaman folio 424 — tetapi kutipan Indonesianya tidak dapat diverifikasi karena folio 425 hilang; **tidak ditemukan pertukaran kepala ayat maupun kutipan ayat pada rentang ini**. Keterbatasan: teks Arab pada kepala-kepala itu garbled pada OCR PDF, sehingga verifikasi bertumpu pada kutipan Indonesia yang terbaca jelas dan sesuai nomornya (kecuali 195, dari citra). (F D-P13) | DRAF |
| D-950 | Tahlili 192–196 dibaca primer dari **surahquran.com "Tafsir Al-tahlili" 5/5** — blok "Tafsir Tahlili" TIDAK TAMPIL pada hasil baca litequran.net sesi ini (kelima halaman hanya menampilkan blok ringkas), berbeda dengan sesi 2:187–191 yang menampilkan blok tahlili. **DITERIMA sebagai bacaan primer sesi ini** (putusan koordinator §9.2 butir 7; preseden dossier 2:182–186). Apakah blok itu memang tidak ada pada situs sesi ini atau hanya tidak tertangkap oleh pembaca teks, tidak dapat diputuskan sesi ini — dicatat sebagai keterbatasan sesi, bukan sebagai klaim tentang situs. (F D-P03/D-P17) | DRAF |
| D-951 | Tahlili 192 = blok gabungan "(191, 192)" yang sama dengan yang dicatat penuh di dossier 2:187–191 (D-868) — **dirujuk saja, tidak diulang penuh** di dossier ini. (F D-P03) | DRAF (catatan) |
| D-952 | Tahlili 196 sebagaimana tampil di surahquran.com berakhir pada fidyah sakit ("berpuasa 3 hari atau bersedekah makanan sebanyak 3 ṣā' (10,5 liter) kepada orang miskin, atau berfidyah dengan seekor kambing"); bagian tamattu' (*fa-idhā amintum*... puasa tiga hari dalam haji dan tujuh hari setelah kembali; ketentuan bagi yang keluarganya tidak berada di Masjidil Haram) tidak dibahas dalam blok yang tampil. Dicatat sebagai keterbatasan tampilan situs sesi ini, bukan sebagai klaim bahwa tahlili cetak tidak membahas bagian itu. Perlu cek cetakan Kemenag. (F D-P19) | DRAF |
| D-953 | Pola ringkas **BERLANJUT PENUH 5/5 TURUNAN DEKAT (SEBAGIAN) — rentang penuh kesembilan berturut-turut** dalam rantai baru (2:152–156, 2:157–161, 2:162–166, 2:167–171, 2:172–176, 2:177–181, 2:182–186, 2:187–191, 2:192–196); tetap DRAF sampai konfirmasi cetakan Tafsir Ringkas/Wajiz; label atribusi "ringkas Kemenag" sendiri dipertanyakan per F-334 (lihat D-955). (F D-P04, §5.7) | DRAF |
| D-954 | 2:196 adalah bukti turunan terkuat pada rentang ini (lima sampai enam unsur pokok hampir verbatim/parafrasa dekat); 2:195 adalah bukti turunan terlemah (dua unsur pokok: "jatuhkan diri ke dalam kebinasaan"; "berbuat baiklah, Allah menyukai orang yang berbuat baik") — dan kedua unsur itu juga merupakan bunyi ayat itu sendiri, sehingga kedekatannya lebih lemah daripada 2:188/2:190 pada rentang lalu. Ditambah: awal uraian Al-Mishbah 195 tidak terbaca (folio 425 hilang, D-947), sehingga klasifikasi 195 bertumpu pada bagian uraian yang terbaca saja. Klasifikasi tetap TURUNAN DEKAT (SEBAGIAN) dengan catatan kelemahan ganda ini (§9.2 butir 12). Spesifikasi ringkas yang tidak ada pada Al-Mishbah sebagaimana dibaca dicatat di F D-P14 (termasuk "seperti kaum muslim Indonesia" pada 196 vs ukuran jarak ~86 km pada Al-Mishbah). (F D-P06/D-P07/D-P14) | DRAF |
| D-955 | F-334 terkonfirmasi lagi 5/5: teks "ringkas" litequran.net identik verbatim 5/5 dengan "Tafsir Al-wajiz" (Zuhaili) pada surahquran.com (perbandingan visual langsung kedua versi sesi ini, setelah normalisasi spasi + varian tipografi); atribusi label "ringkas Kemenag" dipertanyakan, menunggu konfirmasi cetakan, tanpa perubahan label retroaktif. (F D-P04/D-P17) | DRAF (F-334 berdiri) |
| D-956 | Perbandingan seimbang: **TIDAK ADA uraian tafsir yang KOSONG pada rentang ini.** Hamka 5/5, Al-Mishbah 5/5 (dengan celah salinan pada 195), tahlili 5/5, ringkas 5/5. **Rentang seimbang ke-23 berturut-turut** (setelah ke-22 pada 2:187–191). Tidak ada uraian yang diisi dari tafsir lain. Catatan bentuk: Hamka membahas 192–193 bersama 191 (kepala "Ayat 191-193" hlm. 447); tahlili 191–192 adalah satu blok gabungan "(191, 192)"; Al-Mishbah memakai kepala gabungan "AYAT 192-193" dan berganti kelompok pada 196 (D-957). (F §12) | DRAF (catatan) |
| D-957 | Al-Mishbah BERGANTI kelompok pada rentang ini: Kelompok XV (dibuka 2:189) BERAKHIR pada 2:195; Kelompok XVI DIBUKA pada AYAT 196 (kepala "Kelompok XVI ayat 196" pada hlm. 428). **Anomali kepala berjalan:** hlm. 430 (PDF p444/pymupdf 457) tertulis "Kelompok XV ayat 196", sementara hlm. 428, 429, dan 431 tertulis "Kelompok XVI ayat 196" — dicatat apa adanya, jangan diputuskan sesi ini (kemungkinan salah cetak kepala berjalan pada satu halaman, atau kekeliruan OCR — perlu cek cetakan). (F D-P05) | DRAF |
| D-958 | Kontras bulan keberangkatan Hudaibiyah: Al-Mishbah 194 menyebut "bulan Dzulhijjah tahun keenam Hijrah (627 M)" untuk keberangkatan umrah yang dihalangi di Hudaibiyah, sementara Hamka 194 menyebut "bulan Zul Qaidah" (tahun keenam) dan tahlili 190 (dossier 2:187–191) menyebut perdamaian Hudaibiyah "Zulkaidah tahun keenam Hijri". Ketiganya merujuk peristiwa yang sama (Hudaibiyah tahun 6 H, umrah qadha' tahun berikutnya "pada bulan yang sama"). Dicatat apa adanya sebagai perbedaan antar-tafsir; tidak diputuskan bulan yang benar (perlu cek cetakan Al-Mishbah dan sumber sejarah). (F D-P15) | DRAF |
| D-959 | Tahun diwajibkannya haji — pluralitas, tidak diputuskan: tahlili 196 "haji mulai diwajibkan... pada tahun ke enam Hijri" vs Hamka 196 (jumhur tahun kesembilan; penyelidikan tahun keempat — Ali Imran 3:97). (F D-P16, §5.6.5) | DRAF |
| D-960 | Jalalayn 2:192–196 (sekunder): 5/5 lengkap via surahquran.com "Tafsir al-Jalalain". **Tidak ada pemotongan teks Jalalayn pada rentang ini** — berbeda dengan Jalalayn 190 sesi lalu yang terpotong di tengah kalimat; keterbatasan situs itu tidak berulang di sini. Semuanya dicatat sebagai pluralitas sekunder, bukan putusan berkas ini. (F D-P18) | DRAF (catatan) |
| D-961 | Pemeriksaan D-811 (salah kutip tahlili): **tidak ditemukan salah kutip serupa pada tahlili 192–196.** Tahlili 192–195 tidak memuat rujukan ayat bernomor yang keliru; tahlili 196 merujuk silang ke ayat 190 ("sama dengan turunnya ayat 190 tentang izin berperang bagi kaum Muslimin") — rujukan itu konsisten dengan isi (Hudaibiyah tahun ke-6). Cek cetakan Kemenag tetap terbuka untuk D-811 itu sendiri (dossier 2:187–191). (F D-P20) | DRAF (catatan) |
| D-962 | Pluralitas kunci §5.6.1–§5.6.5 (berlabel sumber, bukan satu keputusan): (1) kapan berhenti berperang — berhenti dari memusuhi vs berhenti dari kekufuran/masuk Islam (2:192); (2) sampai kapan perang dan siapa "orang-orang yang zalim" — termasukkah kaum muslimin yang melanggar penghentian permusuhan (2:193); (3) bulan haram dengan bulan haram — pengganti Umrah Qadha' vs keempat bulan haram umum — dan persamaan penuh Syafi'i (cara dan alat) vs ulama lain (hanya nilai) (2:194); (4) apa itu tahlukah — bakhil tidak berinfak untuk jihad vs bunuh diri/maksiat vs jihad tanpa persiapan — dan ihsan vs adil (2:195); (5) hukum haji dan umrah — wajib vs sunnah, makna *atimmū*, ihsar hanya musuh vs halangan apa pun, tempat penyembelihan hadyu, dan tahun diwajibkannya haji (2:196). (F §8) | DRAF |
| D-963 | Klaim asbabun nuzul / konteks turunnya ayat (tidak ada klaim asbab tersendiri untuk 192 dan 193; Ibnu Jarir/Ibnu Abbas tentang Umrah Qadha' pada 194; hadis Abu Ayub al-Anshari tentang Anshar pada 195; kesepakatan ulama tahun keenam Hijrah dan Hudaibiyah pada 196) = DRAF per standar §7; semuanya dari sumber sekunder. (F D-P08, §5.8) | DRAF |
| D-964 | Qiraat dan rasm: seluruh lapisan DRAF (standar §6). (V D-P24) | DRAF |

## §8 — Berkas kerja

- `dossier-teks-terjemahan-qs-2-192-196.md` — tim teks & terjemahan (417 baris; D-P01–D-P38 sementara). Tiga panggilan exec tim tercatat gagal (exitCode 1) — tidak merambat; koordinator memverifikasi ulang angka pokok secara programatis (§9.1).
- `anotasi-al-baqarah-2-192-196.md` — tim anotasi (879+ baris; D-P01–D-P13 sementara). Dua panggilan exec tim tercatat gagal (exitCode 1) — tidak merambat.
- `tafsir-al-baqarah-2-192-196.md` — tim tafsir (2.016 baris; D-P01–D-P20 sementara). Dua panggilan exec tim tercatat gagal (exitCode 1) — tidak merambat.
- `validasi-al-baqarah-2-192-196.md` — tim validasi (823 baris; D-P01–D-P33 + D-P03b/D-P04b/D-P11b/D-P17b sementara, 37 butir). Satu panggilan exec tim tercatat gagal (exitCode 1) — tidak merambat.
- Berkas final ini: `dossier-al-baqarah-2-192-196.md` (D-887 s.d. D-964, 78 butir).

## §9 — Putusan koordinator

### §9.1 — Rekonsiliasi antar-tim

1. **Keempat tim sepakat pada angka pokok:** token 130 (6/15/22/14/73); syaddah 39; tatweel 0; SHA-256 per ayat; catatan kaki 54–57; rukuk 25 berakhir 2:196; halaman 30 = 2:191–196 dan halaman 31 = 2:197–202. Validasi independen sepakat dengan tim teks pada angka pokok.
2. **Koreksi koordinator atas validasi D-P18:** "2:196 ayat terpanjang rentang (641 karakter, 73 token) — kedua terpanjang Juz 2 setelah 2:102 (672 karakter, 82 token)" — **SALAH dua hal:** (a) 2:102 ada di Juz 1, bukan Juz 2; 2:196 adalah ayat **TERPANJANG di Juz 2 sejauh ini**; (b) 2:102 = **74 token** (dossier 2:101–105: "2:102 = 74"), bukan 82 — 82 adalah hitungan spasi mentah (82 − 8 waqf = 74; koordinator memeriksa ulang berkas Tanzil: 2:102 = 672 karakter, 82 token spasi mentah, 8 tanda waqf mandiri → 74 token QAC). Rumusan yang benar dipakai di dossier ini (D-898).
3. **Koreksi koordinator atas validasi D-P23:** menyebut "saksi ẓarf bebas berikutnya (saksi 43)" — **selip templat usang**; yang benar saksi 48 (dipakai tim anotasi: saksi 48–50). Tanpa konsekuensi pada isi.
4. **Validasi D-P22/D-P23 sudah kedaluwarsa:** ditulis sebelum berkas tim tafsir dan tim anotasi masuk ("belum dibaca sesi ini") — kedua berkas itu kini ada dan isinya tercakup di §4/§5 dossier ini; kedua butir itu tidak dibawa sebagai butir terpisah.
5. **Koreksi handoff tim teks untuk 2:197–201:** berkas teks menulis "Penomoran D- final dari D-887" untuk rentang berikut — **SALAH**; D-887 adalah awal penomoran final rentang ini. Rentang 2:197–201 dimulai dari **D-965** (lihat §9.4).
6. **Koreksi diri tim anotasi sudah terkoreksi:** daftar awal sempat melewatkan ḥ-l-l (*maḥill*, 2:196:17) sehingga akar terhitung 52; pemeriksaan silang jumlah token berkonten per akar (84 lokus berakar) menangkap selisih 1 token dan memperbaikinya menjadi 53 akar / 55 lema — angka di berkas ini sudah yang terkoreksi.
7. **Verifikasi programatis koordinator (independen dari tim):** SHA-256 per ayat 2:192–196 cocok dengan tabel tim teks (`f248c265…`, `b7471fa8…`, `daf72bef…`, `155d9b90…`, `d904a612…`); syaddah 39 (3/5/7/5/19), total 2:1–196 = 1.081; tatweel 0, total 45; U+06DE hanya di 2:203 pada 2:192–210 (hizb 4/rubʿ 13 dibuka 2:203); *qātilū fī sabīli llāh* (tanpa *wa-*) = 3 tempat (2:190, 2:244, 3:167) dan bentuk ber-*wa* = 2 tempat (2:190, 2:244); *yā-ayyuhā lladhīna āmanū* = 89 se-Qur'an / 11 Baqarah; *alladhīna āmanū* = 220/26 dengan waslah→alif dahulu; pola tanpa alif awal memberi 237 (220 + 17 bentuk *li-*) — mereproduksi mekanisme D-901; *kadhalika* = 126 kemunculan dalam 124 ayat (13:17 dan 20:126 memuatnya dua kali); 0-hit kedelapan akar baru atas seluruh berkas dossier/anotasi 2:1–191 (pola eksak DAN pencarian bebas) = 0 hit; 2:18 = 6 token (dossier 2:16–20) dan 2:152 = 6 token (dossier 2:152–156); Bimas 2:96 ۛ ×2 sudah tercatat di dossier 2:96–100 (D-51).
8. **Teks D-P36 vs validasi D-P33** adalah dua koreksi metode normalisasi yang saling melengkapi (hapus spasi + tanda kecil; waslah→alif dahulu) — keduanya DITERIMA (D-900, D-901).
9. **Validasi D-P15 vs teks D-P22/D-P23** soal "berbuatbaiklah" adalah satu temuan yang sama — digabung ke D-930.
10. **Panggilan exec yang gagal** pada tim teks (×3), tafsir (×2), validasi (×1), anotasi (×2) tidak merambat — koordinator memverifikasi ulang angka pokok secara programatis (butir 7 di atas).

### §9.2 — Putusan koordinator atas butir terbuka dari tim

1. **D-899 — koreksi *qātilū fī sabīli llāh* 3 tempat DITERIMA** sebagai koreksi atas dossier 2:187–191 §3.9 (terverifikasi programatis oleh koordinator: 2:190, 2:244, 3:167; bentuk ber-*wa* 2 tempat).
2. **D-900/D-901 — kedua koreksi metode normalisasi DITERIMA.** Metode yang benar: waslah→alif dan dagger alif→alif DAHULU, lalu hapus harakat/tanda kecil/spasi; hitungan kontrol 89/11, 220/26, 126 terkonfirmasi ulang koordinator. Hitungan paralel sesi-sesi lalu yang memakai urutan strip-dahulu perlu dicek ulang (butir terbuka lintas-dossier, §9.3).
3. **D-930 — "berbuatbaiklah" dan spasi ganda "hadyu" dicatat sebagai ciri teks laman Bimas;** cek cetakan/PDF resmi 2019 tetap terbuka (butir manusia).
4. **D-940 — konvensi lema TIDAK diputuskan;** D-288 tetap terbuka; varian hitungan 53/54/55/58 dicatat; pertanyaan apakah *ḥurmah* (nomina jamak, 2:194:5) lema tersendiri dari *ḥarām* (ṣifah → *ḥaruma*) tetap terbuka untuk manusia.
5. **D-943 — label QAC dicatat apa adanya, tidak diputuskan** (*ḥattā* "preposition"; *fa-man* "conditional noun"; *fa-mā* "relative pronoun").
6. **D-947/D-948 — folio 425 hilang dicatat sebagai celah salinan;** klasifikasi pola 195 tetap TURUNAN DEKAT (SEBAGIAN) dengan catatan kelemahan ganda (D-954); anomali folio 427 TERJELASKAN (offset 15→14 karena folio 425 yang hilang); selisih 640 vs 653 hlm tetap terbuka; pengecekan salinan PDF Al-Mishbah Jilid 1 lain untuk melengkapi kutipan Indonesia dan awal uraian AYAT 195 dicatat sebagai butir terbuka (bukan blocking untuk rantai — tim 2:197–201 tidak perlu mengejarnya).
7. **D-950 — tahlili dari surahquran.com DITERIMA sebagai bacaan primer sesi ini** (preseden dossier 2:182–186; blok tahlili tidak tampil di litequran.net sesi ini).
8. **D-952 — tahlili 196 terpotong dicatat sebagai keterbatasan tampilan situs;** cek cetakan Kemenag tetap terbuka.
9. **D-957 — anomali kepala berjalan hlm. 430 dicatat apa adanya;** perlu cek cetakan (salah cetak atau kekeliruan OCR).
10. **D-958 — kontras bulan Hudaibiyah dicatat sebagai pluralitas antar-tafsir, tidak diputuskan;** perlu cek cetakan Al-Mishbah dan sumber sejarah.
11. **D-959 — tahun diwajibkannya haji dicatat sebagai pluralitas, tidak diputuskan.**
12. **D-954 — klasifikasi pola 195 tetap TURUNAN DEKAT (SEBAGIAN) dengan catatan kelemahan ganda** (dua unsur pokok yang juga bunyi ayat + pembanding Al-Mishbah tidak lengkap karena folio 425 hilang).
13. **Nomor D- final: D-887 s.d. D-964 (78 butir), kontinu, tanpa duplikasi;** semua rujukan D- dalam badan dossier ini terverifikasi ada di §7 (koordinator memeriksa: tidak ada rujukan D- yang menggantung).
14. **Tidak ada status DRAF yang diubah menjadi TERVALIDASI di mana pun.**

### §9.3 — Butir lintas-dossier

**Tertutup sesi ini:**
- Halaman 31 = 2:197–202 terverifikasi (D-904) — menutup butir terbuka handoff dossier 2:187–191.
- Bimas 2:96 ۛ ×2 sudah tercatat di dossier 2:96–100 (D-51) (D-915) — flag validasi tertutup.
- Anomali folio 427 terjelaskan oleh folio 425 yang hilang (D-948) — D-867 dossier lalu sebagian tertutup (selisih 640 vs 653 hlm tetap terbuka).
- Koreksi *qātilū fī sabīli llāh* 3 tempat (D-899) — koreksi atas dossier 2:187–191 §3.9.
- Koreksi metode normalisasi paralelisme (D-900, D-901).
- U+06E2 pertama kali di lapisan per-kata Quran.com/AQC (D-893).
- Syaddah Bimas–Tanzil adalah pola sistematis se-Surah 2, bukan penyimpangan satu ayat (D-912).

**Tetap terbuka (untuk manusia):**
- D-48 KONFLIK (revisi ẓarf 2:61–65).
- F-334 (atribusi "ringkas Kemenag"; konfirmasi cetakan; tanpa perubahan label retroaktif).
- D-811 (salah kutip tahlili 187 "(al-Baqarah/2:186)"; cek cetakan).
- Konvensi lema D-288 (varian 53/54/55/58; pertanyaan *ḥurmah*).
- D-93 (ṣ-l-w), D-109 (n-w-r), D-419 (cakupan DRAF ṣ-w-b); y-q-n (D-68); ʾ-w-l (D-43); sengketa 7 vs 40 hari (2:80).
- Hitungan `<sup>` sesi-sesi lalu perlu dicek ulang dengan metode `"<sup"` (D-829 dossier 2:187–191).
- Hitungan paralel sesi-sesi lalu yang memakai urutan normalisasi strip-dahulu perlu dicek ulang (D-901).
- Cek cetakan/PDF: "berbuatbaiklah" + spasi ganda "hadyu" (D-930); tahlili 196 terpotong (D-952); kepala berjalan Al-Mishbah hlm. 430 (D-957); bulan keberangkatan Hudaibiyah (D-958); salinan PDF Al-Mishbah lain untuk AYAT 195 (D-947); selisih 640 vs 653 hlm (D-948).
- Revisi dossier 2:26–30 (varian terjemahan 2:28–2:29 + catatan kaki no. 12); checklist 8 butir validasi Al-Fatihah; persetujuan aturan lisensi "ringkasan + kutipan pendek ber-atribusi" sebagai standar lab + cek halaman hak cipta Kemenag.
- D-138 dan D-328 tetap berlaku sebagai peringatan berdiri.

### §9.4 — Catatan untuk dossier berikutnya (QS 2:197–201)

- **Penomoran D- final dari D-965.** Kumulatif s.d. 2:196 = **3.670 token**; Juz 2 berjalan = **1.177 token**. Akar Baqarah = **320 (310 TERVALIDASI, 10 DRAF)**. Saksi ẓarf bebas berikutnya = **saksi 51**.
- **Rukuk 26 = 2:197–210** (ʿain kecil berikutnya di akhir 2:210 — periksa pada dossier berikut); **halaman 31 = 2:197–202** (6 ayat, sudah terverifikasi sesi ini); **halaman 32 dibuka 2:203** (isi belum diverifikasi — periksa via `by_page/32`). **Rubʿ 12 berlanjut s.d. 2:202; hizb 4 / rubʿ 13 dibuka 2:203** (۞ U+06DE di 2:203, terverifikasi koordinator).
- **Catatan kaki berikutnya belum diketahui** (rantai 57 di 2:196; tim tafsir menyebut 58, 59 di 2:197 sebagai pembanding batas — verifikasi dari Bimas, jangan ditebak).
- **Al-Mishbah Kelompok XVI berlanjut** melalui 197; Hamka membahas 197 mulai hlm. 462; Al-Mishbah 197 mulai hlm. 432.
- **Ordinal *yā-ayyuhā* berikutnya 2:208 = ke-6** (frasa lengkap sebagai utama).
- **Verifikasi 0-hit akar baru WAJIB mencakup SEMUA berkas dossier/anotasi 2:1–196** (pola eksak `| akar |` DAN pencarian bebas; waspadai jebakan format tabel dossier 2:1–5 — D-939).
- **Normalisasi paralelisme:** waslah→alif dan dagger alif→alif DAHULU, lalu hapus harakat/tanda kecil/spasi; hitungan kontrol: *yā-ayyuhā* 89/11, *alladhīna āmanū* 220/26, *kadhalika* 126 kemunculan (124 ayat).
- **Hitungan `<sup>` pakai `"<sup"`; hitungan Surah-2-penuh silang-cek dengan blok display** (payload RSC kehilangan arab 2:282); halaman QAC 2:191/2:192 dan 2:194/2:195 berbagi halaman byte-identik (kelas D-294).
- **Waspadai** penggabungan token QAC dan pemindahan posisi waqf Bimas (bandingkan per nomor kata QAC); **D-138 dan D-328 tetap berlaku; D-48 tetap KONFLIK.**
- **Periksa kelengkapan folio salinan PDF Al-Mishbah sebelum menyimpulkan** (pelajaran folio 425 hilang, D-947).
- **Tahlili:** bila blok tahlili tidak tampil di litequran.net, baca dari surahquran.com dan catat sebagai keterbatasan sesi (preseden D-950); tahlili 196 terpotong pada tampilan situs — periksa apakah blok tahlili 197–201 lengkap.
- **Konteks geometri:** seluruh rentang 2:197–201 berada di dalam seksi B' Farrin 2014 (178–242).
