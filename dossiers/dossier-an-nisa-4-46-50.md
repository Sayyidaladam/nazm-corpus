# Dossier An-Nisa' QS 4:46–50

**Rentang:** QS 4:46–50 (5 ayat) · **Tanggal kerja:** 2 Desember 2026 · **Tim dossier:** rentang 4:46–50 (lanjutan Surah 4)
**Berkas sumber:** `hidden_files/tanzil/quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — COCOK) · QAC Leeds (`wordmorphology.jsp`, 110/110 halaman) · Quran.com API v4 · Bayna.co (MATI — 404) · `hamka02.txt` · `mishbah2.txt` + `mishbah2_pdftotext.txt` · surahquran/qurano (equran TIDAK TERSEDIA untuk Surah 4)
**Nomor D rentang ini:** D-5892–D-5961 · **Nomor D berikutnya:** D-5962 · **Saksi ẓarf bebas berikutnya:** 123 (SATU saksi baru pada rentang ini — saksi 122)

## §1. Pendahuluan

Dossier ini melanjutkan Surah An-Nisa' (QS 4:46–50) setelah dossier 4:41–45 DIKUNCI koordinator (D-5827–D-5891). Keadaan awal yang diwariskan: nomor D berikutnya D-5892; saksi ẓarf bebas berikutnya 122; Surah 4 s.d. 4:45 = 1.085 token; Juz 5 s.d. 4:45 = 483; total lab 10.682 + 29 kata Fatihah; total akar lab 602 (592 TERVALIDASI, 10 DRAF); D-1472 279/279 strong; D-1503 98/773, 97/772; E8 (ujaran malaikat 3:47 tanpa tutup) tetap TERBUKA; Bimas gagal ke-49, lubang 230 ayat (3:16–200 + 4:1–45); Bayna.co MATI (404); D-48 tetap KONFLIK; F-334 = 24 (4:45 = 4 delapan-gram dari frasa 11 kata); kelas ʾ-l-h: ikuti QAC tokenline (PN untuk bentuk telanjang), catat selisih dengan preseden "?" sebagai DRAF (pola D-5332) tanpa mengubah rentang lalu; celah Mishbah 4:154–176 tidak ada di sumber lokal (D-5330); celah Mishbah D-5735 (komentar AYAT 34–35) TIDAK berlanjut ke 36–45.

**Pelajaran dari rentang lalu — diterapkan di sini.** NTOK dihitung sendiri dari Tanzil secara programatis (115 token spasi − 5 tanda waqf mandiri − 0 basmalah = 110), lalu disilang dengan jumlah kata QC v4 per ayat (38/28/20/14/10 kata murni — COCOK 5/5), BARU kemudian fetch QAC `wordmorphology.jsp` per lokus (110/110, bad = []). Nomor ayat di semua URL skrip fetch diperiksa SEBELUM dijalankan (insiden D-5567). Teks Arab ditulis programatis dari berkas Tanzil (SHA-256 per ayat diverifikasi ulang) — tidak ada transkripsi tangan. **Koreksi metode pada rentang ini (D-5960):** `difflib.SequenceMatcher` dengan `autojunk=True` (bawaan) memberi rasio PALSU pada teks panjang — 4:46 R33 vs pra-2019 hanya 0,051 padahal kesamaan kata (Jaccard) 0,45 — karena spasi yang sangat sering dianggap "junk" dan memutus blok kecocokan. Semua rasio difflib rentang ini dihitung kata demi kata dengan `autojunk=False` (dan untuk Ringkas vs Wajiz dipakai rasio karakter `autojunk=False` sebagai angka utama, karena rasio kata meremehkan kesamaan akibat pemecahan kata oleh tanda kutip).

**Kekhususan rentang ini.** Ayat 46–47 melanjutkan celaan atas orang-orang Yahudi: mereka mengubah perkataan dari tempat-tempatnya, berkata "kami mendengar dan kami durhakai", "dengarlah, padahal engkau tidak didengar", dan "rāʿinā" dengan memutar lidah dan mencela agama (4:46); seruan kepada Ahlul Kitab agar beriman kepada al-Qur'an sebelum wajah-wajah dihapus dan diputar ke belakang atau mereka dikutuk sebagaimana Ashab as-Sabt (4:47). Ayat 48 adalah ayat tauhid yang paling tegas: Allah tidak mengampuni syirik dan mengampuni dosa selain itu bagi siapa yang Dia kehendaki; siapa yang mempersekutukan Allah telah berbuat dosa yang besar (4:48) — ayat ini diulang hampir utuh di 4:116. Ayat 49–50 mencela orang-orang yang mensucikan diri dan mengada-adakan dusta atas nama Allah (4:49–50). Ayat 4:46 terpanjang (38 token); ayat 4:50 terpendek (10 token). **ADA klaim asbab formal kali ini** (§5.8) — Mishbah 50-52 dan Jalalayn 4:50 (Ka'ab bin Asyraf di Mekah), Tahlili 4:49 (Ibnu Jarir dari Hasan), Jalalayn 4:47 dan Tahlili 4:47 (masuk Islamnya Abdullah bin Salam / Ka'ab al-Ahbar); semuanya TAHAN DRAF. **Ketegangan sumber baru:** kisah Ka'ab bin Asyraf yang sama dilekatkan Jalalayn pada ayat 50, sedangkan uraian Mishbah yang memuat kisah itu duduk dalam blok 50-52 yang komentarnya atas ayat 51–52 — dicatat, tidak diputuskan.

**Kekhususan sumber pada rentang ini.** (1) **Tidak ada batas mushaf baru** — kelima ayat halaman 86, rukuk 68, hizb 9, rubʿ 34, juz 5 (QC + AQC sepakat 5/5). (2) **Prosedur strip AQC dua-codepoint KEMBALI 5/5** — strip-U+06ED saja 4/5 (4:46 gagal — AQC menulis *musmaʿin* 4:46:13 dengan U+06E2 ekstra di samping 3× U+06ED; Tanzil hanya punya U+06E2 di *layyan* 4:46:15); strip-U+06ED + U+06E2 = 5/5. Normalisasi U+0621→U+0654 + strip hanya 2/5 — AQC dan Tanzil SEPAKAT atas U+0621 (4:47 #5 *āminū*; 4:48 #13 *yashāu*; 4:49 #11 *yashāu*), sehingga menormalisasi AQC saja justru MERUSAK kecocokan (D-5839; D-5904). (3) **Pola Shihab VARIAN LEMAH TIDAK berlanjut** — catatan "( 1)" 0× di kelima ayat; rasio Shihab vs R33 0,96–2,48× (D-5949). (4) **F-334 TETAP 24** — 4:46–50 = 0 delapan-gram bersama (metode sensitif-tanda-baca); tetapi dengan tanda baca diabaikan, Wajiz 4:46 berbagi 14 delapan-gram dan 4:47 berbagi 3 dengan Mishbah — Wajiz rentang ini memadatkan Mishbah (D-5943, DRAF). (5) **KELOMPOK VII (AYAT 44–57) BERLANJUT** — bukan dibuka di rentang ini. (6) **Terjemahan Mishbah 4:50 TIDAK ADA di `mishbah2.txt`** — tag AYAT 50, matn, dan tr50 hancur OCR dalam derau awal blok 50-52; tr50 hanya terselamatkan di pdftotext (115 kar, sumber kedua — D-5931). Blok 50-52 adalah satu blok gabungan untuk ayat 50–52; komentarnya atas ayat 51–52, ayat 50 tanpa komentar. (7) **Derau Hamka terbesar rentang ini di segmen 4:46** — blok kutipan-maju ayat 47–50 + sampah OCR, 1.365 kar (span eksak rel 8575–9940); segmen 4:47–50 derau 0. (8) **TIGA akar baru** (ṭ-ʿ-n, ṭ-m-s, f-t-l); total akar lab menjadi 605. (9) **SATU saksi ẓarf baru — saksi 122** (*dūna* 4:48:10, manṣūb — satu-satunya *dūna* manṣūb tanpa *min* dalam lingkup lab; preseden ʿinda saksi 75/76). (10) **Rujukan baru TAHAN DRAF** — Mishbah 4:48 mengutip "(QS. asy-Syura [42]: 34)" untuk kutipan "menenangkan angin" padahal kutipan itu 42:33 (D-5958); rujukan Hamka 4:49 (5:18, 2:80, 2:111) ketiganya TERVALIDASI (D-5959). (11) **Bimas gagal ke-50** — API tetap 403 (34 byte, md5 identik dengan rentang lalu); situs kali ini mengembalikan shell 4.999 byte (200), bukan curl-000 rentang lalu. (12) **Komentar Mishbah 4:49 terpotong di tengah kalimat** ("...atau tidak melalui tolok") — kelanjutannya hilang dalam derau blok 50-52 (D-5961).

**Hitungan ayat surah.** Standar mushaf: An-Nisa' **176 ayat** (sudah dicatat di dossier 4:1–5; Hamka menulis "177 ayat" di muqaddimah — dicatat apa adanya, BUKAN putusan lab; pada rentang ini "177 ayat" 0× di wilayah, 1× di seluruh berkas pada offset 925117).

**Celah sumber yang diketahui.** `mishbah2.txt` BERAKHIR di tengah 4:153 — Mishbah 4:154–176 TIDAK ADA di sumber lokal (D-5330; bukan rentang ini, dicatat ulang untuk kelengkapan).

**Batas mushaf (QC + AQC sepakat 5/5):** kelima ayat halaman **86**, rukuk **68**, hizb **9**, rubʿ **34**, juz **5** — tidak ada batas baru pada rentang ini.

Rentang 4:46–50 adalah: ayat 46 menyatakan (yaitu) di antara orang Yahudi, yang mengubah perkataan dari tempat-tempatnya. Dan mereka berkata, "Kami mendengar, tetapi kami tidak mau menurutinya." Dan (mereka mengatakan pula), "Dengarlah," sedang (engkau Muhammad sebenarnya) tidak mendengar apa pun. Dan (mereka mengatakan), "Rā'inā" dengan memutarbalikkan lidahnya dan mencela agama. Sekiranya mereka mengatakan, "Kami mendengar dan patuh, dan dengarlah, dan perhatikanlah kami," tentulah itu lebih baik bagi mereka dan lebih tepat, tetapi Allah melaknat mereka, karena kekafiran mereka. Mereka tidak beriman kecuali sedikit sekali; ayat 47 menyatakan wahai orang-orang yang telah diberi Kitab! Berimanlah kamu kepada apa yang telah Kami turunkan (Alquran) yang membenarkan Kitab yang ada pada kamu, sebelum Kami mengubah wajah-wajah(mu), lalu Kami putar ke belakang atau Kami laknat mereka sebagaimana Kami melaknat orang-orang (yang berbuat maksiat) pada hari Sabat (sabtu). Dan ketetapan Allah pasti berlaku; ayat 48 menyatakan sesungguhnya Allah tidak akan mengampuni (dosa) karena mempersekutukan-Nya (syirik), dan Dia mengampuni apa (dosa) yang selain (syirik) itu bagi siapa yang Dia kehendaki. Barang siapa mempersekutukan Allah, maka sungguh, dia telah berbuat dosa yang besar; ayat 49 menyatakan tidakkah engkau memperhatikan orang-orang yang menganggap dirinya suci (orang Yahudi dan Nasrani)? Sebenarnya Allah menyucikan siapa yang Dia kehendaki dan mereka tidak dizalimi sedikit pun; ayat 50 menyatakan perhatikanlah, betapa mereka mengada-adakan kebohongan terhadap Allah? Dan cukuplah perbuatan itu menjadi dosa yang nyata (bagi mereka).

---

## §2. Ringkasan eksekutif

- **Token: 38/28/20/14/10 = 110 (dihitung sendiri dari Tanzil; tidak ada angka warisan).** Kumulatif: Surah 4 s.d. 4:50 = **1.195** (1.085 + 110); Juz 5 s.d. 4:50 = **593** (483 + 110); Juz 4 FINAL tetap **2.606**; total lab = **10.792 + 29 kata Fatihah** (10.682 + 110). Ayat terpanjang 4:46 (38 token); terpendek 4:50 (10 token). Kar per ayat 368/256/151/113/85 = 973.
- **Akar baru: 3 — ṭ-ʿ-n (*waṭaʿnan* 4:46:17), ṭ-m-s (*naṭmisa* 4:47:14), f-t-l (*fatīlan* 4:49:14)** (0-hit pola eksak `| ṭ-ʿ-n |`, `| ṭ-m-s |`, `| f-t-l |` atas 734 berkas `.md` di `hidden_files`). **Total akar lab menjadi 605 (595 TERVALIDASI, 10 DRAF).** Ketiganya kemunculan pertama Qur'an-wide (terverifikasi dari Tanzil ternormalisasi dengan penyaringan manual atas positif palsu).
- **Komposisi: 72 berkonten (66 TERVALIDASI + 6 DRAF) + 38 fungsi = 110.** Per ayat: 4:46 — 28 (27 T + 1 D) + 10; 4:47 — 18 (17 T + 1 D) + 10; 4:48 — 11 (9 T + 2 D) + 9; 4:49 — 8 (7 T + 1 D) + 6; 4:50 — 7 (6 T + 1 D) + 3. Lokus DRAF 6: ʾ-l-h ×6 (4:46:33 *l-lahu* PN; 4:47:27 *l-lahi* PN; 4:48:2 *l-laha* PN; 4:48:16 *bil-lahi* P; 4:49:8 *l-lahu* PN; 4:50:5 *l-lahi* PN — semua mengikuti QAC tokenline, pola D-5332). **51 akar berbeda, 52 lema** (1 akar berlema ganda: s-m-ʿ — *samiʿa*, *musmaʿ*).
- **Ẓarf: SATU saksi baru — saksi 122** (*dūna* 4:48:10, LOC berakar d-w-n, manṣūb; preseden ʿinda saksi 75/76). Saksi bebas berikutnya **123**. *maʿakum* 4:47:10 adalah lokus baru saksi 22 (*maʿa* 2:153:9). *kayfa* 4:50:2 = fungsi (INTG) meski QAC HEAD menyebut akar k-y-f — preseden A-2203; satu-satunya mismatch fungsi-vs-akar rentang ini.
- **Batas mushaf: TIDAK ADA yang baru** (kelima ayat halaman 86, rukuk 68, hizb 9, rubʿ 34, juz 5; QC + AQC sepakat 5/5).
- **Bimas GAGAL ke-50** (API 403, 34 byte, md5 identik dengan rentang lalu; situs 200 dengan shell 4.999 byte). Lubang kini **235 ayat (3:16–200 + 4:1–50)**. Terjemahan 2019 / Latin / catatan kaki / waqf 4:46–50 TIDAK TERSEDIA — tidak diisi dari R33.
- **Bayna.co MATI untuk rentang ini** — `bayna.co/quran/4/46` mengembalikan 404 (5.418 byte); morfologi bersandar pada QAC + Quran.com API v4 saja; tidak ada klaim "Bayna sepakat" yang dapat dibuat.
- **Tafsir: Hamka 5 segmen untuk 5 ayat** (proper 28.305 kar — segmen 4:48 terpanjang 9.782 kar; derau terbesar blok kutipan-maju 47–50 di 4:46, 1.365 kar; derau 4:47–50 = 0); **Mishbah 4 blok untuk 5 ayat** (proper 26.427 kar, komentar 24.773 kar; KELOMPOK VII (AYAT 44–57) berlanjut; AYAT 50-52 satu blok gabungan; **terjemahan ayat 46, 47, 48, 49 ADA** — tr46 515 / tr47 342 / tr48 231 / tr49 180 kar; **tr50 TIDAK ADA di mishbah2.txt** — hanya di pdftotext, 115 kar).
- **Asbab: ADA klaim formal kali ini (§5.8)** — Mishbah 50-52 (Huyayy bin Akhthab + Ka'ab bin al-Asyraf ke Mekah), Jalalayn 4:50 (Ka'ab bin Asyraf — ayat 50), Tahlili 4:49 (Ibnu Jarir dari Hasan), Jalalayn 4:47 + Tahlili 4:47 (Abdullah bin Salam / Ka'ab al-Ahbar masuk Islam); **semua TAHAN DRAF**; D-4646 TIDAK DISENTUH. Ketegangan 50-vs-51 (kisah Ka'ab yang sama) dicatat, tidak diputuskan.
- **F-334: TETAP 24** (4:46–50 = 0 delapan-gram bersama, metode sensitif-tanda-baca). Ringkas = Wajiz verbatim 5/5 (difflib karakter autojunk=False 0,9844 / 0,9942 / 0,9992 / 0,9987 / 1,0000; hanya artefak spasi/tanda kutip); tidak ada dump XML qurano pada rentang ini. Catatan DRAF: dengan tanda baca diabaikan, Wajiz 4:46 berbagi 14 dan 4:47 berbagi 3 delapan-gram dengan Mishbah — Wajiz rentang ini memadatkan Mishbah (D-5943).
- **D-1472 = 284/284 strong** (279+5; kelima ayat COCOK, selisih +1 "." penutup di Muntakhab). **Pola Shihab VARIAN LEMAH TIDAK berlanjut:** catatan bernomor "( 1)" 0× di kelima ayat; rasio Shihab vs R33 0,96–2,48×.
- **E8 tetap TERBUKA** s.d. 4:50 ("malaikat" ×1 di Mishbah 48 — "syafaat para nabi, malaikat, atau amal-amal kebajikan", penyebutan generik, BUKAN ujaran malaikat; "Jibril" ×0 di seluruh rentang).


## §3. Teks dan terjemahan

### §3.1 Teks Arab (Tanzil, verbatim programatis)

| Ayat | Token | Kar | SHA-256 (Tanzil) |
|---|---|---|---|
| 4:46 | 38 | 368 | `a645d7cc1a1f55862cf7656fde0666635048a4edcafb8c1717f719ad9bee6a49` |
| 4:47 | 28 | 256 | `78f169f11ee1713d2de8d352913f1be5355c13144e7e0b3a29a4754571ac5d2f` |
| 4:48 | 20 | 151 | `33c5e202e8728755536e98bed1113c649c240f721c11c7b3332c9004b06cdcfe` |
| 4:49 | 14 | 113 | `974f47c02a406457ca0f13f79c24d25627d3b62fd5e0821280136233f2280c36` |
| 4:50 | 10 | 85 | `97c067309bc2cc5e029a31d6a932853c36df3aa76120d17b939e783873e735a4` |

SHA-256 dihitung atas teks ayat Tanzil (bukan baris penuh beserta prefix `4|46|`). Tidak ada basmalah pada rentang ini (basmalah hanya di baris 4:1).

**4:46** — مِّنَ ٱلَّذِينَ هَادُوا۟ يُحَرِّفُونَ ٱلْكَلِمَ عَن مَّوَاضِعِهِۦ وَيَقُولُونَ سَمِعْنَا وَعَصَيْنَا وَٱسْمَعْ غَيْرَ مُسْمَعٍ وَرَٰعِنَا لَيًّۢا بِأَلْسِنَتِهِمْ وَطَعْنًا فِى ٱلدِّينِ ۚ وَلَوْ أَنَّهُمْ قَالُوا۟ سَمِعْنَا وَأَطَعْنَا وَٱسْمَعْ وَٱنظُرْنَا لَكَانَ خَيْرًا لَّهُمْ وَأَقْوَمَ وَلَٰكِن لَّعَنَهُمُ ٱللَّهُ بِكُفْرِهِمْ فَلَا يُؤْمِنُونَ إِلَّا قَلِيلًا

*Transliterasi (SKB 1987):* mina alladhīna hādū yuḥarrifūna lkalima ʿan mawāḍiʿihi wayaqūlūna samiʿnā waʿaṣaynā wa-ismaʿ ghayra musmaʿin warāʿinā layyan bi-alsinatihim waṭaʿnan fī ldīni walaw annahum qālū samiʿnā wa-aṭaʿnā wa-ismaʿ wa-unẓurnā lakāna khayran lahum wa-aqwama walākin laʿanahumu llāhu bikufrihim falā yuʾminūna illā qalīlan.

**4:47** — يَٰٓأَيُّهَا ٱلَّذِينَ أُوتُوا۟ ٱلْكِتَٰبَ ءَامِنُوا۟ بِمَا نَزَّلْنَا مُصَدِّقًا لِّمَا مَعَكُم مِّن قَبْلِ أَن نَّطْمِسَ وُجُوهًا فَنَرُدَّهَا عَلَىٰٓ أَدْبَارِهَآ أَوْ نَلْعَنَهُمْ كَمَا لَعَنَّآ أَصْحَٰبَ ٱلسَّبْتِ ۚ وَكَانَ أَمْرُ ٱللَّهِ مَفْعُولًا

*Transliterasi (SKB 1987):* yāayyuhā alladhīna ūtū lkitāba āminū bimā nazzalnā muṣaddiqan limā maʿakum min qabli an naṭmisa wujūhan fanaruddahā ʿalā adbārihā aw nalʿanahum kamā laʿannā aṣḥāba lsabti wakāna amru llāhi mafʿūlan.

**4:48** — إِنَّ ٱللَّهَ لَا يَغْفِرُ أَن يُشْرَكَ بِهِۦ وَيَغْفِرُ مَا دُونَ ذَٰلِكَ لِمَن يَشَآءُ ۚ وَمَن يُشْرِكْ بِٱللَّهِ فَقَدِ ٱفْتَرَىٰٓ إِثْمًا عَظِيمًا

*Transliterasi (SKB 1987):* inna llāha lā yaghfiru an yushraka bihi wayaghfiru mā dūna dhālika liman yashāu waman yushrik billāhi faqadi iftarā ithman ʿaẓīman.

**4:49** — أَلَمْ تَرَ إِلَى ٱلَّذِينَ يُزَكُّونَ أَنفُسَهُم ۚ بَلِ ٱللَّهُ يُزَكِّى مَن يَشَآءُ وَلَا يُظْلَمُونَ فَتِيلًا

*Transliterasi (SKB 1987):* alam tara ilā alladhīna yuzakkūna anfusahum bali llāhu yuzakkī man yashāu walā yuẓlamūna fatīlan.

**4:50** — ٱنظُرْ كَيْفَ يَفْتَرُونَ عَلَى ٱللَّهِ ٱلْكَذِبَ ۖ وَكَفَىٰ بِهِۦٓ إِثْمًا مُّبِينًا

*Transliterasi (SKB 1987):* unẓur kayfa yaftarūna ʿalā llāhi lkadhiba wakafā bihi ithman mubīnan.

**Hitungan token.** Per ayat 38/28/20/14/10 = **110**. Kumulatif: Surah 4 s.d. 4:50 = 1.085 + 110 = **1.195**; Juz 5 s.d. 4:50 = 483 + 110 = **593** (4:24–45 = 483, diverifikasi); Juz 4 FINAL tetap **2.606**; total lab = 10.682 + 110 = **10.792 + 29 kata Fatihah**. Pemeriksaan naif: 115 token spasi (4:46 = 39; 4:47 = 29; 4:48 = 21; 4:49 = 15; 4:50 = 11) − 5 tanda waqf mandiri − 0 basmalah = 110 ✓. Kar per ayat: 368/256/151/113/85 = 973.

**Hitungan codepoint rentang ini** (dari berkas Tanzil, programatis, atas baris penuh): syaddah 31, dagger-alif 9, waslah 19, maddah 8, sukun 49, U+06DF 4, fathatan 12, dammatan 0, kasratan 1, U+06E2 1, U+06E5 0, U+06E6 3, U+06E7 0, U+06ED 0, U+0654 0, tatweel 0. **Tidak ada codepoint baru** vs Surah 2. Tatweel Tanzil 0× pada rentang ini. U+0621 (hamzah mandiri) 3×: 4:47 #5 *āminū*; 4:48 #13 *yashāu*; 4:49 #11 *yashāu*.

**Tanda waqf mandiri rentang ini: 5** — 4:46: ۚ sesudah kata #19; 4:47: ۚ sesudah kata #24; 4:48: ۚ sesudah kata #13; 4:49: ۚ sesudah kata #6; 4:50: ۖ sesudah kata #6. **Kumulatif mushaf s.d. 4:50 = 799** (ۛ 4 / ۖ 241 / ۗ 214 / ۚ 297 / ۙ 6 / ۞ 32 / ۘ 5); Surah 4 saja s.d. 4:50 = 93 (ۚ 57 / ۖ 17 / ۗ 16 / ۞ 3).

**Transliterasi SKB 1987 (D-5907).** Diturunkan dari tokenline QAC dengan aturan yang sama seperti §3.1 dossier 4:21–25 (didokumentasikan di `translit-4-46-50.py`, diverifikasi 110/110 kata, tanpa apostrof QAC tersisa): apostrof QAC menandai sukun dan digugurkan, KECUALI bila sukun itu pada hamzah → ʾ (*yuʾminūna* 4:46:36; preseden lab *yuʾtiyahu* 3:79:5, *yuʾminūna* 2:88:10); *bil-lahi* → *billāhi* (preseden 4:6:36, "wakafā billāhi ḥasīban"); *yushraka* 4:48:6 dan *yushrik* 4:48:15 tanpa apostrof (pemetaan eksplisit di skrip — apostrof QAC di situ menandai sukun, bukan hamzah); *l-kalima* → *lkalima*, *l-dīni* → *ldīni*, *l-kitāba* → *lkitāba*, *l-sabti* → *lsabti*, *l-kadhiba* → *lkadhiba* (qamariah l- tanpa hubung, seperti *lqurbā*, *ljunubi*, *lsabīli*, *lākhiri*); *l-lahu* → *llāhu*, *l-laha* → *llāha*, *l-lahi* → *llāhi*. Catatan berkas: `translit-4-46-50.out` sempat berisi jejak SyntaxError dari satu kali jalan skrip yang gagal sebelum pemetaan (48,15) ditambahkan; berkas ditulis ulang dari jalan skrip yang berhasil (exit 0, 110/110 kata, 0 apostrof).

### §3.2 Posisi codepoint per kata (nomor lokus QAC)

| Ayat | Codepoint | Kata (lokus QAC) | Jumlah |
|---|---|---|---|
| 4:46 | syaddah | #1 *mina*, #2 *alladhīna*, #4 *yuḥarrifūna*, #7 *mawāḍiʿihi*, #15 *layyan*, #19 *l-dīni*, #21 *annahum*, #29 *lahum*, #32 *laʿanahumu*, #33 *l-lahu*, #37 *illā* | 11 |
| 4:46 | waslah | #2 *alladhīna*, #5 *l-kalima*, #11 *wa-ismaʿ*, #19 *l-dīni*, #25 *wa-ismaʿ*, #26 *wa-unẓurnā*, #33 *l-lahu* | 7 |
| 4:46 | U+06DF | #3 *hādū*, #22 *qālū* | 2 |
| 4:46 | sukun | #5 *l-kalima*, #9 *samiʿnā*, #10 *waʿaṣaynā*, #11 *wa-ismaʿ* ×2, #12 *ghayra*, #13 *musmaʿin*, #16 *bi-alsinatihim* ×2, #17 *waṭaʿnan*, #20 *walaw*, #21 *annahum*, #23 *samiʿnā*, #24 *wa-aṭaʿnā*, #25 *wa-ismaʿ* ×2, #26 *wa-unẓurnā*, #28 *khayran*, #29 *lahum*, #30 *wa-aqwama*, #34 *bikufrihim* ×2, #36 *yuʾminūna* | 23 |
| 4:46 | U+06E6 | #7 *mawāḍiʿihi* | 1 |
| 4:46 | kasratan | #13 *musmaʿin* | 1 |
| 4:46 | dagger-alif | #14 *warāʿinā*, #31 *walākin* | 2 |
| 4:46 | fathatan | #15 *layyan*, #17 *waṭaʿnan*, #28 *khayran*, #38 *qalīlan* | 4 |
| 4:46 | U+06E2 | #15 *layyan* | 1 |
| 4:47 | syaddah | #1 *yāayyuhā*, #2 *alladhīna*, #7 *nazzalnā*, #8 *muṣaddiqan*, #9 *limā*, #11 *min*, #14 *naṭmisa*, #16 *fanaruddahā*, #22 *laʿannā*, #24 *l-sabti*, #27 *l-lahi* | 11 |
| 4:47 | dagger-alif | #1 *yāayyuhā*, #4 *l-kitāba*, #17 *ʿalā*, #23 *aṣḥāba* | 4 |
| 4:47 | maddah | #1 *yāayyuhā*, #17 *ʿalā*, #18 *adbārihā*, #22 *laʿannā* | 4 |
| 4:47 | waslah | #2 *alladhīna*, #4 *l-kitāba*, #24 *l-sabti*, #27 *l-lahi* | 4 |
| 4:47 | U+06DF | #3 *ūtū*, #5 *āminū* | 2 |
| 4:47 | sukun | #4 *l-kitāba*, #7 *nazzalnā*, #12 *qabli*, #14 *naṭmisa*, #18 *adbārihā*, #19 *aw*, #20 *nalʿanahum* ×2, #23 *aṣḥāba*, #24 *l-sabti*, #26 *amru*, #28 *mafʿūlan* | 12 |
| 4:47 | fathatan | #8 *muṣaddiqan*, #15 *wujūhan*, #28 *mafʿūlan* | 3 |
| 4:48 | syaddah | #1 *inna*, #2 *l-laha*, #16 *bil-lahi* | 3 |
| 4:48 | waslah | #2 *l-laha*, #16 *bil-lahi*, #18 *iftarā* | 3 |
| 4:48 | sukun | #4 *yaghfiru*, #6 *yushraka*, #8 *wayaghfiru*, #15 *yushrik* ×2, #18 *iftarā*, #19 *ithman* | 7 |
| 4:48 | U+06E6 | #7 *bihi* | 1 |
| 4:48 | dagger-alif | #11 *dhālika*, #18 *iftarā* | 2 |
| 4:48 | maddah | #13 *yashāu*, #18 *iftarā* | 2 |
| 4:48 | fathatan | #19 *ithman*, #20 *ʿaẓīman* | 2 |
| 4:49 | sukun | #1 *alam*, #13 *yuẓlamūna* | 2 |
| 4:49 | syaddah | #4 *alladhīna*, #5 *yuzakkūna*, #8 *l-lahu*, #9 *yuzakkī* | 4 |
| 4:49 | waslah | #4 *alladhīna*, #8 *l-lahu* | 2 |
| 4:49 | maddah | #11 *yashāu* | 1 |
| 4:49 | fathatan | #14 *fatīlan* | 1 |
| 4:50 | waslah | #1 *unẓur*, #5 *l-lahi*, #6 *l-kadhiba* | 3 |
| 4:50 | sukun | #1 *unẓur*, #2 *kayfa*, #3 *yaftarūna*, #6 *l-kadhiba*, #9 *ithman* | 5 |
| 4:50 | syaddah | #5 *l-lahi*, #10 *mubīnan* | 2 |
| 4:50 | dagger-alif | #7 *wakafā* | 1 |
| 4:50 | maddah | #8 *bihi* | 1 |
| 4:50 | U+06E6 | #8 *bihi* | 1 |
| 4:50 | fathatan | #9 *ithman*, #10 *mubīnan* | 2 |
| 4:46 | waqf mandiri | ۚ sesudah #19 | 1 |
| 4:47 | waqf mandiri | ۚ sesudah #24 | 1 |
| 4:48 | waqf mandiri | ۚ sesudah #13 | 1 |
| 4:49 | waqf mandiri | ۚ sesudah #6 | 1 |
| 4:50 | waqf mandiri | ۖ sesudah #6 | 1 |

### §3.3 Bimas (Kemenag 2019)

**Bimas GAGAL ke-50 (DRAF).** API 403, 34 byte: `{"code":403,"message":"Forbidden"}` (`bimas-4-46-webapi-verses.json`, `bimas-4-46-webapi-quran.json` — md5 `733f2b119fcb5a31e3b9656575ebee4a` untuk keduanya, **identik** dengan rentang lalu); situs `quran.kemenag.go.id` kali ini mengembalikan 200 dengan shell 4.999 byte (`bimas-site-4-attempt-46-50.html`, md5 `1caa43f0912bba57f94bc772dec7c13a` — pola yang sama dengan rentang 4:36–40, bukan curl-000 rentang lalu). Terjemahan 2019 / Latin / catatan kaki / waqf 4:46–50 TIDAK TERSEDIA — tidak diisi dari R33. Lubang kini **235 ayat (3:16–200 + 4:1–50)**. Catatan: dua nama berkas upaya Bimas sempat salah tulis (`bimas-quran-4-41-attempt.json`, `bimas-site-4-attempt-41-45.html`) akibat adaptasi sed; sudah diganti namanya menjadi `bimas-quran-4-46-attempt.json` dan `bimas-site-4-attempt-46-50.html`, dan skrip diperbaiki — tidak ada berkas rentang 4:41–45 yang tertimpa.

### §3.4 Saheeh (Quran.com API v4, translation 20)

Panjang teks Saheeh (karakter): 4:46 = 491; 4:47 = 330; 4:48 = 193; 4:49 = 178; 4:50 = 83. **Total 1.275 kar.** Catatan kaki `<sup>`: 2/1/0/0/0 = 3 (4:46 — `196117`, `196116`; 4:47 — `196118`).

- **4:46:** Among the Jews are those who distort words from their [proper] places [i.e., usages] and say, "We hear and disobey" and "Hear but be not heard" and "Rāʿinā,"<sup foot_note=196117>1</sup> twisting their tongues and defaming the religion. And if they had said [instead], "We hear and obey" and "Wait for us [to understand]," it would have been better for them and more suitable. But Allāh has cursed them for their disbelief, so they believe not, except for a few.<sup foot_note=196116>2</sup>
- **4:47:** O you who were given the Scripture, believe in what We have sent down [to Prophet Muḥammad (ﷺ)], confirming that which is with you, before We obliterate faces and turn them toward their backs or curse them as We cursed the sabbath-breakers.<sup foot_note=196118>1</sup> And ever is the matter [i.e., decree] of Allāh accomplished.
- **4:48:** Indeed, Allāh does not forgive association with Him, but He forgives what is less than that for whom He wills. And he who associates others with Allāh has certainly fabricated a tremendous sin.
- **4:49:** Have you not seen those who claim themselves to be pure? Rather, Allāh purifies whom He wills, and injustice is not done to them, [even] as much as a thread [inside a date seed].
- **4:50:** Look how they invent about Allāh untruth, and sufficient is that as a manifest sin.

### §3.5 Kemenag R33 vs pra-2019 (AlQuranCloud id.indonesian)

Panjang teks R33 (karakter): 4:46 = 706; 4:47 = 389; 4:48 = 255; 4:49 = 190; 4:50 = 136. **Total 1.676 kar.** Catatan kaki `<sup>`: 4/1/0/0/0 = 5 (4:46 — `135148`, `135149`, `135150`, `135151`; 4:47 — `135152`). Panjang pra-2019 (AQC-id): 582/355/235/163/134 = **1.469 kar** (tanpa `<sup>`).

**Selisih yang perlu dicatat (D-5901).** Tidak ada pembalikan makna seperti D-5560 (4:25) pada rentang ini; lima selisih terjemahan dicatat: (a) Pada 4:46, R33 menulis "(Yaitu) di antara orang Yahudi, yang mengubah perkataan dari tempat-tempatnya." sementara pra-2019 menulis "Yaitu orang-orang Yahudi, mereka mengubah perkataan dari tempat-tempatnya. Mereka berkata: ..." — "(Yaitu) di antara orang Yahudi" vs "Yaitu orang-orang Yahudi"; "Dan mereka berkata, ..." vs "Mereka berkata: ..."; "sedang (engkau Muhammad sebenarnya) tidak mendengar apa pun" vs "sedang kamu sebenarnya tidak mendengar apa-apa"; "dengan memutarbalikkan lidahnya" vs "dengan memutar-mutar lidahnya"; "Kami mendengar dan patuh" vs "Kami mendengar dan menurut"; "tetapi Allah melaknat mereka" vs "akan tetapi Allah mengutuk mereka"; penutup "Mereka tidak beriman kecuali sedikit sekali" vs "Mereka tidak beriman kecuali iman yang sangat tipis"; 4 catatan kaki R33 (135148–135151) tidak ada di pra-2019. (b) Pada 4:47, R33 menulis "Wahai orang-orang yang telah diberi Kitab! Berimanlah kamu kepada apa yang telah Kami turunkan (Alquran) yang membenarkan Kitab yang ada pada kamu, sebelum Kami mengubah wajah-wajah(mu), lalu Kami putar ke belakang atau Kami laknat mereka sebagaimana Kami melaknat orang-orang (yang berbuat maksiat) pada hari Sabat (sabtu)." sementara pra-2019 menulis "Hai orang-orang yang telah diberi Al Kitab, berimanlah kamu kepada apa yang telah Kami turunkan (Al Quran) yang membenarkan Kitab yang ada pada kamu sebelum Kami mengubah muka(mu), lalu Kami putarkan ke belakang atau Kami kutuki mereka sebagaimana Kami telah mengutuki orang-orang (yang berbuat maksiat) pada hari Sabtu." — "Wahai" vs "Hai"; "wajah-wajah(mu)" vs "muka(mu)"; "Kami putar" vs "Kami putarkan"; "Kami laknat" vs "Kami kutuki"; "melaknat" vs "telah mengutuki"; "hari Sabat (sabtu)" vs "hari Sabtu"; catatan kaki R33 135152 tidak ada di pra-2019. (c) Pada 4:48, R33 menulis "Sesungguhnya Allah tidak akan mengampuni (dosa) karena mempersekutukan-Nya (syirik), dan Dia mengampuni apa (dosa) yang selain (syirik) itu bagi siapa yang Dia kehendaki." sementara pra-2019 menulis "Sesungguhnya Allah tidak akan mengampuni dosa syirik, dan Dia mengampuni segala dosa yang selain dari (syirik) itu, bagi siapa yang dikehendaki-Nya." — "(dosa) karena mempersekutukan-Nya (syirik)" vs "dosa syirik"; "mengampuni apa (dosa) yang selain (syirik) itu" vs "mengampuni segala dosa yang selain dari (syirik) itu"; "Barang siapa mempersekutukan Allah, maka sungguh, dia telah berbuat dosa yang besar." vs "Barangsiapa yang mempersekutukan Allah, maka sungguh ia telah berbuat dosa yang besar." (d) Pada 4:49, R33 menulis "Tidakkah engkau memperhatikan orang-orang yang menganggap dirinya suci (orang Yahudi dan Nasrani)? Sebenarnya Allah menyucikan siapa yang Dia kehendaki dan mereka tidak dizalimi sedikit pun." sementara pra-2019 menulis "Apakah kamu tidak memperhatikan orang yang menganggap dirinya bersih?. Sebenarnya Allah membersihkan siapa yang dikehendaki-Nya dan mereka tidak aniaya sedikitpun." — "Tidakkah engkau" vs "Apakah kamu"; "orang-orang" vs "orang"; "(orang Yahudi dan Nasrani)" hanya di R33; "menyucikan" vs "membersihkan"; "tidak dizalimi" vs "tidak aniaya"; "sedikit pun" vs "sedikitpun". (e) Pada 4:50, R33 menulis "Perhatikanlah, betapa mereka mengada-adakan kebohongan terhadap Allah? Dan cukuplah perbuatan itu menjadi dosa yang nyata (bagi mereka)." sementara pra-2019 menulis "Perhatikanlah, betapakah mereka mengada-adakan dusta terhadap Allah? Dan cukuplah perbuatan itu menjadi dosa yang nyata (bagi mereka)." — "betapa" vs "betapakah"; "kebohongan" vs "dusta". Selisih lain seluruhnya stilistik (pilihan kata, tanda baca, ejaan).

**Teks R33 lengkap:**

- **4:46:** (Yaitu) di antara orang Yahudi, yang mengubah perkataan dari tempat-tempatnya.<sup foot_note=135148>1</sup> Dan mereka berkata, "Kami mendengar, tetapi kami tidak mau menurutinya." Dan (mereka mengatakan pula), "Dengarlah," sedang (engkau Muhammad sebenarnya) tidak mendengar apa pun."<sup foot_note=135149>2</sup> Dan (mereka mengatakan), "Rā'inā"<sup foot_note=135150>3</sup> dengan memutarbalikkan lidahnya dan mencela agama. Sekiranya mereka mengatakan, "Kami mendengar dan patuh, dan dengarlah, dan perhatikanlah kami," tentulah itu lebih baik bagi mereka dan lebih tepat, tetapi Allah melaknat mereka, karena kekafiran mereka. Mereka tidak beriman kecuali sedikit sekali.<sup foot_note=135151>4</sup>
- **4:47:** Wahai orang-orang yang telah diberi Kitab! Berimanlah kamu kepada apa yang telah Kami turunkan (Alquran) yang membenarkan Kitab yang ada pada kamu, sebelum Kami mengubah wajah-wajah(mu), lalu Kami putar ke belakang <sup foot_note=135152>1</sup> atau Kami laknat mereka sebagaimana Kami melaknat orang-orang (yang berbuat maksiat) pada hari Sabat (sabtu). Dan ketetapan Allah pasti berlaku.
- **4:48:** Sesungguhnya Allah tidak akan mengampuni (dosa) karena mempersekutukan-Nya (syirik), dan Dia mengampuni apa (dosa) yang selain (syirik) itu bagi siapa yang Dia kehendaki. Barang siapa mempersekutukan Allah, maka sungguh, dia telah berbuat dosa yang besar.
- **4:49:** Tidakkah engkau memperhatikan orang-orang yang menganggap dirinya suci (orang Yahudi dan Nasrani)? Sebenarnya Allah menyucikan siapa yang Dia kehendaki dan mereka tidak dizalimi sedikit pun.
- **4:50:** Perhatikanlah, betapa mereka mengada-adakan kebohongan terhadap Allah? Dan cukuplah perbuatan itu menjadi dosa yang nyata (bagi mereka).

**Teks pra-2019 lengkap:**

- **4:46:** Yaitu orang-orang Yahudi, mereka mengubah perkataan dari tempat-tempatnya. Mereka berkata: "Kami mendengar", tetapi kami tidak mau menurutinya. Dan (mereka mengatakan pula): "Dengarlah" sedang kamu sebenarnya tidak mendengar apa-apa. Dan (mereka mengatakan): "Raa'ina", dengan memutar-mutar lidahnya dan mencela agama. Sekiranya mereka mengatakan: "Kami mendengar dan menurut, dan dengarlah, dan perhatikanlah kami", tentulah itu lebih baik bagi mereka dan lebih tepat, akan tetapi Allah mengutuk mereka, karena kekafiran mereka. Mereka tidak beriman kecuali iman yang sangat tipis.
- **4:47:** Hai orang-orang yang telah diberi Al Kitab, berimanlah kamu kepada apa yang telah Kami turunkan (Al Quran) yang membenarkan Kitab yang ada pada kamu sebelum Kami mengubah muka(mu), lalu Kami putarkan ke belakang atau Kami kutuki mereka sebagaimana Kami telah mengutuki orang-orang (yang berbuat maksiat) pada hari Sabtu. Dan ketetapan Allah pasti berlaku.
- **4:48:** Sesungguhnya Allah tidak akan mengampuni dosa syirik, dan Dia mengampuni segala dosa yang selain dari (syirik) itu, bagi siapa yang dikehendaki-Nya. Barangsiapa yang mempersekutukan Allah, maka sungguh ia telah berbuat dosa yang besar.
- **4:49:** Apakah kamu tidak memperhatikan orang yang menganggap dirinya bersih?. Sebenarnya Allah membersihkan siapa yang dikehendaki-Nya dan mereka tidak aniaya sedikitpun.
- **4:50:** Perhatikanlah, betapakah mereka mengada-adakan dusta terhadap Allah? Dan cukuplah perbuatan itu menjadi dosa yang nyata (bagi mereka).

**Selisih R33 vs pra-2019 per ayat (difflib, kata demi kata, teks mentah termasuk `<sup>`, autojunk=False):** 4:46 (rasio 0,6410) — "**(Yaitu) di antara orang Yahudi**" vs "**Yaitu orang-orang Yahudi**"; "**Kami mendengar dan patuh**" vs "**Kami mendengar dan menurut**"; "**tetapi Allah melaknat mereka**" vs "**akan tetapi Allah mengutuk mereka**"; "**Mereka tidak beriman kecuali sedikit sekali**" vs "**Mereka tidak beriman kecuali iman yang sangat tipis**"; 4:47 (rasio 0,7547) — "**Wahai orang-orang yang telah diberi Kitab!**" vs "**Hai orang-orang yang telah diberi Al Kitab,**"; "**wajah-wajah(mu)**" vs "**muka(mu)**"; "**Kami putar ke belakang**" vs "**Kami putarkan ke belakang**"; "**Kami laknat mereka sebagaimana Kami melaknat**" vs "**Kami kutuki mereka sebagaimana Kami telah mengutuki**"; 4:48 (rasio 0,6471) — "**(dosa) karena mempersekutukan-Nya (syirik)**" vs "**dosa syirik**"; "**mengampuni apa (dosa) yang selain (syirik) itu**" vs "**mengampuni segala dosa yang selain dari (syirik) itu**"; "**Barang siapa mempersekutukan Allah, maka sungguh, dia telah berbuat dosa yang besar**" vs "**Barangsiapa yang mempersekutukan Allah, maka sungguh ia telah berbuat dosa yang besar**"; 4:49 (rasio 0,4889) — "**Tidakkah engkau memperhatikan orang-orang yang menganggap dirinya suci (orang Yahudi dan Nasrani)?**" vs "**Apakah kamu tidak memperhatikan orang yang menganggap dirinya bersih?**"; "**menyucikan**" vs "**membersihkan**"; "**tidak dizalimi sedikit pun**" vs "**tidak aniaya sedikitpun**"; 4:50 (rasio 0,8824) — "**betapa mereka mengada-adakan kebohongan**" vs "**betapakah mereka mengada-adakan dusta**".

### §3.6 Quran.com v4 / AlQuranCloud / Bayna.co / batas mushaf

**QC v4 — jumlah kata.** QC `text_uthmani` per ayat: 38/28/20/14/10 kata murni = **110** — COCOK 5/5 dengan hitungan Tanzil (sebelum fetch QAC). Kata per ayat 4:46–4:50: 38, 28, 20, 14, 10.

**QC v4 — strict vs strip.** `text_uthmani` ketat: **3/5** (4:48, 4:49, 4:50 COCOK; 4:46, 4:47 berbeda hanya karena tatweel); **5/5 setelah strip tatweel** (U+0640). Total tatweel QC: **4** (4:46 = 1; 4:47 = 3; 4:48 = 0; 4:49 = 0; 4:50 = 0) vs Tanzil: **0**. Posisi tatweel QC: 4:46 #31 *walākin*; 4:47 #1 *yāayyuhā*, #4 *l-kitāba*, #23 *aṣḥāba*. (Pola lama: tatweel QC hanya pada kata ber-alif panjang/dagger-alif; pada rentang ini keempat tatweel QC duduk pada kata ber-dagger-alif.)

**AQC — strict vs strip.** Strict: **2/5** (4:48, 4:49 COCOK). U+06ED total **6** (3/2/0/0/1) vs Tanzil **0**; U+06E2 AQC **2** (keduanya di 4:46) vs Tanzil **1** (4:46 #15 *layyan*); U+06E6 3 = 3; tatweel AQC 0 vs Tanzil 0. **Strip-U+06ED saja: 4/5 (4:47, 4:48, 4:49, 4:50 lolos; 4:46 GAGAL).** **Strip-U+06ED + U+06E2: 5/5 — prosedur dua-codepoint KEMBALI 5/5.** Penyebab kegagalan strip-06ED saja: AQC menulis *musmaʿin* 4:46:13 dengan ۢ U+06E2 di samping 3× U+06ED di ayat itu, Tanzil tanpa keduanya (Tanzil hanya punya U+06E2 di *layyan* 4:46:15). **Normalisasi U+0621→U+0654 + strip: 2/5 (4:46 dan 4:50 lolos secara vakum — keduanya 0× U+0621 di kedua sumber; 4:47, 4:48, 4:49 GAGAL)** — karena pada rentang ini AQC dan Tanzil SEPAKAT atas hamzah mandiri U+0621 (4:47 #5 *āminū*; 4:48 #13 *yashāu*; 4:49 #11 *yashāu* — U+0621: AQC 0/1/1/1/0, Tanzil 0/1/1/1/0), menormalisasi AQC saja justru memutus kecocokan. Kesimpulan: normalisasi U+0621→U+0654 HANYA sah bila kedua sumber berbeda pada lokus itu (seperti *al-ākhir* rentang lalu); tidak ada lokus berbeda pada rentang ini (D-5904).

**Bayna.co MATI (DRAF).** `bayna.co/quran/4/46` → 404, 5.418 byte (`bayna-4-46-50.html`). Tidak ada verifikasi Bayna; morfologi bersandar pada QAC + Quran.com API v4 saja.

**Batas mushaf (QC + AQC sepakat 5/5).** Kelima ayat halaman **86**, rukuk **68**, hizb **9**, rubʿ **34**, juz **5** — tidak ada batas baru pada rentang ini. Catatan: `hizbQuarter` AQC adalah nomor rubʿ 1–240, BUKAN nomor hizb 1–60 — perbandingan `rub_el_hizb_number` QC dengan `hizbQuarter` AQC (COCOK 5/5).


---

## §4. Morfologi (QAC Leeds)

### §4.1 Tabel 110 lokus (penomoran kata QAC; lema mengikuti bentuk kata yang tertera, preseden D-4419)

| Lokus | Kata | Lema | Akar | Kelas | Status |
|---|---|---|---|---|---|
| 4:46:1 | mina | — |  | P | fungsi |
| 4:46:2 | alladhīna | — |  | REL | fungsi |
| 4:46:3 | hādū | hāda | h-w-d | V | TERVALIDASI |
| 4:46:4 | yuḥarrifūna | ḥarrafa | ḥ-r-f | V | TERVALIDASI |
| 4:46:5 | l-kalima | kalimah | k-l-m | N | TERVALIDASI |
| 4:46:6 | ʿan | — |  | P | fungsi |
| 4:46:7 | mawāḍiʿihi | mawḍiʿ | w-ḍ-ʿ | N | TERVALIDASI |
| 4:46:8 | wayaqūlūna | qāla | q-w-l | CONJ | TERVALIDASI |
| 4:46:9 | samiʿ'nā | samiʿa | s-m-ʿ | V | TERVALIDASI |
| 4:46:10 | waʿaṣaynā | ʿaṣā | ʿ-ṣ-y | CONJ | TERVALIDASI |
| 4:46:11 | wa-is'maʿ | samiʿa | s-m-ʿ | CIRC | TERVALIDASI |
| 4:46:12 | ghayra | ghayr | gh-y-r | N | TERVALIDASI |
| 4:46:13 | mus'maʿin | musmaʿ | s-m-ʿ | N | TERVALIDASI |
| 4:46:14 | warāʿinā | rāʿā | r-ʿ-y | CONJ | TERVALIDASI |
| 4:46:15 | layyan | layy | l-w-y | N | TERVALIDASI |
| 4:46:16 | bi-alsinatihim | lisān | l-s-n | P | TERVALIDASI |
| 4:46:17 | waṭaʿnan | ṭaʿn | ṭ-ʿ-n | CONJ | TERVALIDASI |
| 4:46:18 | fī | — |  | P | fungsi |
| 4:46:19 | l-dīni | dīn | d-y-n | N | TERVALIDASI |
| 4:46:20 | walaw | — |  | REM | fungsi |
| 4:46:21 | annahum | — |  | ACC | fungsi |
| 4:46:22 | qālū | qāla | q-w-l | V | TERVALIDASI |
| 4:46:23 | samiʿ'nā | samiʿa | s-m-ʿ | V | TERVALIDASI |
| 4:46:24 | wa-aṭaʿnā | aṭāʿa | ṭ-w-ʿ | CONJ | TERVALIDASI |
| 4:46:25 | wa-is'maʿ | samiʿa | s-m-ʿ | CIRC | TERVALIDASI |
| 4:46:26 | wa-unẓur'nā | naẓara | n-ẓ-r | CONJ | TERVALIDASI |
| 4:46:27 | lakāna | kāna | k-w-n | EMPH | TERVALIDASI |
| 4:46:28 | khayran | khayr | kh-y-r | N | TERVALIDASI |
| 4:46:29 | lahum | — |  | P | fungsi |
| 4:46:30 | wa-aqwama | aqwam | q-w-m | CONJ | TERVALIDASI |
| 4:46:31 | walākin | — |  | REM | fungsi |
| 4:46:32 | laʿanahumu | laʿana | l-ʿ-n | V | TERVALIDASI |
| 4:46:33 | l-lahu | Allāh | ʾ-l-h | PN | DRAF |
| 4:46:34 | bikuf'rihim | kufr | k-f-r | P | TERVALIDASI |
| 4:46:35 | falā | — |  | REM | fungsi |
| 4:46:36 | yu'minūna | āmana | ʾ-m-n | V | TERVALIDASI |
| 4:46:37 | illā | — |  | EXP | fungsi |
| 4:46:38 | qalīlan | qalīl | q-l-l | N | TERVALIDASI |
| 4:47:1 | yāayyuhā | — |  | VOC | fungsi |
| 4:47:2 | alladhīna | — |  | REL | fungsi |
| 4:47:3 | ūtū | ātā | ʾ-t-y | V | TERVALIDASI |
| 4:47:4 | l-kitāba | kitāb | k-t-b | N | TERVALIDASI |
| 4:47:5 | āminū | āmana | ʾ-m-n | V | TERVALIDASI |
| 4:47:6 | bimā | — |  | P | fungsi |
| 4:47:7 | nazzalnā | nazzala | n-z-l | V | TERVALIDASI |
| 4:47:8 | muṣaddiqan | muṣaddiq | ṣ-d-q | N | TERVALIDASI |
| 4:47:9 | limā | — |  | P | fungsi |
| 4:47:10 | maʿakum | — |  | LOC | fungsi |
| 4:47:11 | min | — |  | P | fungsi |
| 4:47:12 | qabli | qabl | q-b-l | N | TERVALIDASI |
| 4:47:13 | an | — |  | SUB | fungsi |
| 4:47:14 | naṭmisa | ṭamasa | ṭ-m-s | V | TERVALIDASI |
| 4:47:15 | wujūhan | wujūh | w-j-h | N | TERVALIDASI |
| 4:47:16 | fanaruddahā | radda | r-d-d | CAUS | TERVALIDASI |
| 4:47:17 | ʿalā | — |  | P | fungsi |
| 4:47:18 | adbārihā | dabr | d-b-r | N | TERVALIDASI |
| 4:47:19 | aw | — |  | CONJ | fungsi |
| 4:47:20 | nalʿanahum | laʿana | l-ʿ-n | V | TERVALIDASI |
| 4:47:21 | kamā | — |  | P | fungsi |
| 4:47:22 | laʿannā | laʿana | l-ʿ-n | V | TERVALIDASI |
| 4:47:23 | aṣḥāba | ṣāḥib | ṣ-ḥ-b | N | TERVALIDASI |
| 4:47:24 | l-sabti | sabt | s-b-t | N | TERVALIDASI |
| 4:47:25 | wakāna | kāna | k-w-n | REM | TERVALIDASI |
| 4:47:26 | amru | amr | ʾ-m-r | N | TERVALIDASI |
| 4:47:27 | l-lahi | Allāh | ʾ-l-h | PN | DRAF |
| 4:47:28 | mafʿūlan | mafʿūl | f-ʿ-l | N | TERVALIDASI |
| 4:48:1 | inna | — |  | ACC | fungsi |
| 4:48:2 | l-laha | Allāh | ʾ-l-h | PN | DRAF |
| 4:48:3 | lā | — |  | NEG | fungsi |
| 4:48:4 | yaghfiru | ghafara | gh-f-r | V | TERVALIDASI |
| 4:48:5 | an | — |  | SUB | fungsi |
| 4:48:6 | yush'raka | ashraka | sh-r-k | V | TERVALIDASI |
| 4:48:7 | bihi | — |  | P | fungsi |
| 4:48:8 | wayaghfiru | ghafara | gh-f-r | REM | TERVALIDASI |
| 4:48:9 | mā | — |  | REL | fungsi |
| 4:48:10 | dūna | dūn | d-w-n | LOC | TERVALIDASI |
| 4:48:11 | dhālika | — |  | DEM | fungsi |
| 4:48:12 | liman | — |  | P | fungsi |
| 4:48:13 | yashāu | shāa | sh-y-ʾ | V | TERVALIDASI |
| 4:48:14 | waman | — |  | REM | fungsi |
| 4:48:15 | yushrik | ashraka | sh-r-k | V | TERVALIDASI |
| 4:48:16 | bil-lahi | Allāh | ʾ-l-h | P | DRAF |
| 4:48:17 | faqadi | — |  | RSLT | fungsi |
| 4:48:18 | if'tarā | iftarā | f-r-y | V | TERVALIDASI |
| 4:48:19 | ith'man | ithm | ʾ-th-m | N | TERVALIDASI |
| 4:48:20 | ʿaẓīman | ʿaẓīm | ʿ-ẓ-m | ADJ | TERVALIDASI |
| 4:49:1 | alam | — |  | INTG | fungsi |
| 4:49:2 | tara | raʾā | r-ʾ-y | V | TERVALIDASI |
| 4:49:3 | ilā | — |  | P | fungsi |
| 4:49:4 | alladhīna | — |  | REL | fungsi |
| 4:49:5 | yuzakkūna | zakkā | z-k-w | V | TERVALIDASI |
| 4:49:6 | anfusahum | nafs | n-f-s | N | TERVALIDASI |
| 4:49:7 | bali | — |  | INC | fungsi |
| 4:49:8 | l-lahu | Allāh | ʾ-l-h | PN | DRAF |
| 4:49:9 | yuzakkī | zakkā | z-k-w | V | TERVALIDASI |
| 4:49:10 | man | — |  | REL | fungsi |
| 4:49:11 | yashāu | shāa | sh-y-ʾ | V | TERVALIDASI |
| 4:49:12 | walā | — |  | CIRC | fungsi |
| 4:49:13 | yuẓ'lamūna | ẓalama | ẓ-l-m | V | TERVALIDASI |
| 4:49:14 | fatīlan | fatīl | f-t-l | N | TERVALIDASI |
| 4:50:1 | unẓur | naẓara | n-ẓ-r | V | TERVALIDASI |
| 4:50:2 | kayfa | — | k-y-f | INTG | fungsi |
| 4:50:3 | yaftarūna | iftarā | f-r-y | V | TERVALIDASI |
| 4:50:4 | ʿalā | — |  | P | fungsi |
| 4:50:5 | l-lahi | Allāh | ʾ-l-h | PN | DRAF |
| 4:50:6 | l-kadhiba | kadhib | k-dh-b | N | TERVALIDASI |
| 4:50:7 | wakafā | kafā | k-f-y | REM | TERVALIDASI |
| 4:50:8 | bihi | — |  | P | fungsi |
| 4:50:9 | ith'man | ithm | ʾ-th-m | N | TERVALIDASI |
| 4:50:10 | mubīnan | mubīn | b-y-n | ADJ | TERVALIDASI |

### §4.2 Komposisi

**72 berkonten (66 TERVALIDASI + 6 DRAF) + 38 fungsi = 110.** Per ayat: 4:46 — 28 (27 T + 1 D) + 10; 4:47 — 18 (17 T + 1 D) + 10; 4:48 — 11 (9 T + 2 D) + 9; 4:49 — 8 (7 T + 1 D) + 6; 4:50 — 7 (6 T + 1 D) + 3. Lokus DRAF 6: ʾ-l-h ×6 (4:46:33 *l-lahu* PN; 4:47:27 *l-lahi* PN; 4:48:2 *l-laha* PN; 4:48:16 *bil-lahi* P; 4:49:8 *l-lahu* PN; 4:50:5 *l-lahi* PN — semua mengikuti QAC tokenline, pola D-5332). Semua mengikuti QAC tokenline; selisih dengan preseden dicatat sebagai DRAF untuk putusan penyelarasan di masa depan; angka rentang ini tidak diubah.

**51 akar berbeda, 52 lema.** Satu akar berlema ganda: s-m-ʿ (*samiʿa*, *musmaʿ*).

### §4.3 Akar baru (3)

**TIGA akar baru — ṭ-ʿ-n, ṭ-m-s, f-t-l** — 0-hit pola eksak `| ṭ-ʿ-n |`, `| ṭ-m-s |`, `| f-t-l |` atas seluruh berkas `.md` di `hidden_files` (734 berkas, tidak termasuk berkas kerja rentang ini):

- **ṭ-ʿ-n** — *waṭaʿnan* 4:46:17, lema *ṭaʿn* (CONJ). Bentuk *waṭaʿnan* adalah kemunculan pertama akar ṭ-ʿ-n di mushaf — satu-satunya kemunculan lain adalah *waṭaʿanū* 9:12:7. Peringatan: pencarian substring "طعن" di Tanzil ternormalisasi memberi 22 hit, 20 di antaranya positif palsu dari akar ṭ-w-ʿ (*aṭāʿa*: *wa-aṭaʿnā* 2:285:23, *aṭaʿnakum* 4:34:31, *wa-aṭaʿnā* 4:46:24, 5:7:12, 24:47:5, 24:51:15, 33:33:13, 33:66:8, 33:66:10, 33:67:4, *istaṭaʿnā* 9:42:15) dan q-ṭ-ʿ (*qaṭaʿa*: *wa-qaṭaʿnā* 7:72:6, *la-uqaṭṭiʿanna* 7:124:1, *wa-qaṭṭaʿnāhum* 7:160:1, 7:168:1, *wa-qaṭṭaʿna* 12:31:20, *qaṭaʿna* 12:50:17, *fa-la-uqaṭṭiʿanna* 20:71:13, 26:49:15, *la-qaṭaʿnā* 69:46:2). Setelah penyaringan manual, hanya 4:46:17 dan 9:12:7 yang asli ṭ-ʿ-n.
- **ṭ-m-s** — *naṭmisa* 4:47:14, lema *ṭamasa* (V). Bentuk *naṭmisa* adalah kemunculan pertama akar ṭ-m-s di mushaf. Bentuk-bentuk ṭ-m-s yang asli menurut urutan mushaf: *naṭmisa* 4:47, *iṭmis* 10:88:18, *la-ṭamasnā* 36:66:3, *fa-ṭamasnā* 54:37:5, *ṭumisat* 77:8:3 — 5 kemunculan seluruhnya.
- **f-t-l** — *fatīlan* 4:49:14, lema *fatīl* (N). Bentuk *fatīlan* adalah kemunculan pertama akar f-t-l di mushaf. Bentuk-bentuk f-t-l yang asli menurut urutan mushaf: *fatīlan* 4:49, *fatīlan* 4:77:48, *fatīlan* 17:71:15 — 3 kemunculan seluruhnya, semuanya bentuk yang sama. Peringatan: pencarian substring "فتل" memberi 4 hit yang SEMUANYA positif palsu (*fa-talaqqā* 2:37:1, 17:39:14 — akar t-l-q; *fa-tilka* 27:52:1, 28:58:7 — akar dh-l-k) dan TIDAK menangkap *fatīlan* sendiri (huruf *yāʾ* menyela antara *tāʾ* dan *lām*); pola yang benar adalah "فتيل".

**Total akar lab menjadi 605 (595 TERVALIDASI, 10 DRAF).**

**Peringatan metode.** Pencarian substring akar di Tanzil ternormalisasi BERISIK — banyak positif palsu dari akar lain yang berbagi huruf (mis. ṭ-w-ʿ dan q-ṭ-ʿ untuk ṭ-ʿ-n; t-l-q dan dh-l-k untuk f-t-l). Klaim "kemunculan pertama" di atas memakai penyaringan manual atas bentuk-bentuk yang asli, bukan hitungan substring mentah.

### §4.4 Daftar akar (51 akar berbeda; hitungan lokus rentang ini)

| Akar | Lokus | Lema |
|---|---|---|
| ʾ-l-h | 6 | Allāh |
| s-m-ʿ | 5 | musmaʿ, samiʿa |
| l-ʿ-n | 3 | laʿana |
| f-r-y | 2 | iftarā |
| gh-f-r | 2 | ghafara |
| k-w-n | 2 | kāna |
| n-ẓ-r | 2 | naẓara |
| q-w-l | 2 | qāla |
| sh-r-k | 2 | ashraka |
| sh-y-ʾ | 2 | shāa |
| z-k-w | 2 | zakkā |
| ʾ-m-n | 2 | āmana |
| ʾ-th-m | 2 | ithm |
| b-y-n | 1 | mubīn |
| d-b-r | 1 | dabr |
| d-w-n | 1 | dūn |
| d-y-n | 1 | dīn |
| f-t-l | 1 | fatīl |
| f-ʿ-l | 1 | mafʿūl |
| gh-y-r | 1 | ghayr |
| h-w-d | 1 | hāda |
| k-dh-b | 1 | kadhib |
| k-f-r | 1 | kufr |
| k-f-y | 1 | kafā |
| k-l-m | 1 | kalimah |
| k-t-b | 1 | kitāb |
| kh-y-r | 1 | khayr |
| l-s-n | 1 | lisān |
| l-w-y | 1 | layy |
| n-f-s | 1 | nafs |
| n-z-l | 1 | nazzala |
| q-b-l | 1 | qabl |
| q-l-l | 1 | qalīl |
| q-w-m | 1 | aqwam |
| r-d-d | 1 | radda |
| r-ʾ-y | 1 | raʾā |
| r-ʿ-y | 1 | rāʿā |
| s-b-t | 1 | sabt |
| w-j-h | 1 | wujūh |
| w-ḍ-ʿ | 1 | mawḍiʿ |
| ʾ-m-r | 1 | amr |
| ʾ-t-y | 1 | ātā |
| ʿ-ṣ-y | 1 | ʿaṣā |
| ʿ-ẓ-m | 1 | ʿaẓīm |
| ḥ-r-f | 1 | ḥarrafa |
| ṣ-d-q | 1 | muṣaddiq |
| ṣ-ḥ-b | 1 | ṣāḥib |
| ṭ-m-s | 1 | ṭamasa |
| ṭ-w-ʿ | 1 | aṭāʿa |
| ṭ-ʿ-n | 1 | ṭaʿn |
| ẓ-l-m | 1 | ẓalama |

Catatan: QAC HEAD menyebut akar k-y-f untuk *kayfa* 4:50:2, tetapi kata itu diklasifikasikan fungsi (INTG) — preseden A-2203 — sehingga k-y-f tidak masuk daftar 51 akar berkonten di atas (lihat §4.5 dan §4.7).

### §4.5 Ẓarf — SATU saksi baru (saksi 122)

**SATU saksi baru pada rentang ini: *dūna* 4:48:10 → saksi 122. Saksi bebas berikutnya 123.** *dūna* adalah LOC berakar — QAC HEAD menyatakan secara eksplisit "The location adverb's triliteral root is dāl wāw nūn" — → saksi ẓarf bernomor per-lokus (preseden: ʿinda saksi 75/76, LOC berakar → saksi). Akar d-w-n sendiri sudah ada di lab (*dūni* 2:94:11, N berkonten — bukan saksi; bentuk majrūr sesudah *min* tidak pernah dihitung saksi). **Dalam lingkup lab (QS 2–4 s.d. 4:50), 4:48:10 adalah satu-satunya *dūna* manṣūb tanpa *min*** — semua bentuk *dūn* lain dalam lingkup ini adalah majrūr sesudah *min* (*min dūni* 2:23:16, 2:94:11, 2:107:12, 2:165:6, 3:28:7, 3:64:24, 3:79:17; *min dūnikum* 3:118:8). Di luar lingkup lab, *mā dūna dhālika* yang sama muncul lagi di 4:116:10 — pasangan itu dicatat di §8, bukan di sini. **Ketegangan yang dicatat untuk koordinator:** d-w-n sebagai akar sudah ada di lab lewat *dūni* 2:94:11 (N, berkonten, bukan saksi); yang baru pada rentang ini adalah status *saksi* untuk lokus manṣūb 4:48:10 — bukan akarnya. Bila koordinator menolak, saksi 122 batal dan saksi bebas berikutnya tetap 122.

***maʿakum* 4:47:10 — lokus baru saksi 22.** *maʿakum* adalah LOC tanpa akar di HEAD → fungsi, lokus baru dari saksi 22 (*maʿa* 2:153:9) — preseden 3:43:6, 3:53:8, 3:146:5, 3:193:19.

***kayfa* 4:50:2 — fungsi, BUKAN akar (A-2203).** QAC HEAD menyebut akar k-y-f untuk *kayfa*, tetapi kata itu diklasifikasikan fungsi (INTG) — preseden 3:6:6, 2:28:1, 2:260:52. Pola eksak `| k-y-f |` atas berkas `.md` di `hidden_files` 0 hit, tetapi itu tidak menjadikannya akar baru: *kayfa* adalah kata tanya (fungsi), bukan lema berakar; satu-satunya mismatch fungsi-vs-akar rentang ini, sudah didokumentasikan (lihat §4.7).

Tidak ada lokus *idh*/*wa-idh* pada rentang ini — D-1509 tidak terpicu. Tidak ada lokus LOC lain selain 4:47:10 dan 4:48:10.

### §4.6 Catatan lema

- *waṭaʿnan* 4:46:17 — akar baru ṭ-ʿ-n; lema *ṭaʿn* (masdar); CONJ (kelas mengikuti segmen pertama QAC); bentuk 2× (4:46, 9:12).
- *naṭmisa* 4:47:14 — akar baru ṭ-m-s; lema *ṭamasa* (V); bentuk 5× (4:47, 10:88, 36:66, 54:37, 77:8).
- *fatīlan* 4:49:14 — akar baru f-t-l; lema *fatīl* (N); bentuk 3× (4:49, 4:77, 17:71) — ketiganya bentuk yang sama.
- *hādū* 4:46:3 — h-w-d; lema *hāda* (preseden 2:62:5).
- *layyan* 4:46:15 — l-w-y; lema masdar *layy* (lema lab untuk verba *lawā* 3:78:4; masdar *layy* di sini).
- *adbārihā* 4:47:18 — d-b-r; lema *dabr* (preseden 3:111:8).
- *anfusahum* 4:49:6 — n-f-s; lema *nafs* (preseden 2:102:71 "jamak *nafs*"; 3:69:11, 3:117:16).
- *aṣḥāba* 4:47:23 — ṣ-ḥ-b; lema *ṣāḥib* (preseden 2:119:9 "jamak *aṣḥāb*").
- *mawāḍiʿihi* 4:46:7 — w-ḍ-ʿ; lema *mawḍiʿ* (singular; analogi *dabr*/*ṣāḥib*/*nafs*).
- *wujūhan* 4:47:15 — w-j-h; lema jamak *wujūh* dipertahankan (preseden 4:43:42).
- *khayran* 4:46:28 — kh-y-r; lema *khayr* (preseden 4:19:33).
- *dhālika* 4:48:11 — fungsi DEM (preseden morph-table 4:xx).
- *dūna* 4:48:10 — d-w-n; lema *dūn*; LOC; saksi 122 (lihat §4.5).
- *maʿakum* 4:47:10 — LOC tanpa akar → fungsi; lokus saksi 22 (lihat §4.5).
- *kayfa* 4:50:2 — fungsi INTG meski QAC HEAD menyebut akar k-y-f (A-2203; lihat §4.5).
- *samiʿa* / *musmaʿ* — akar berlema ganda satu-satunya rentang ini (s-m-ʿ: verba *samiʿa* 4:46:9, 4:46:23 vs nomina *musmaʿ* 4:46:13).
- *l-lahu* / *l-laha* / *l-lahi* / *bil-lahi* — lihat §4.2 (kelas ʾ-l-h, pola D-5332): *l-lahu* 4:46:33, 4:49:8 PN; *l-lahi* 4:47:27, 4:50:5 PN; *l-laha* 4:48:2 PN; *bil-lahi* 4:48:16 P.

### §4.7 Verifikasi

- QAC `wordmorphology.jsp`: **110/110** halaman terambil, bad = [].
- Mismatch fungsi-vs-akar: **1** — (4:50:2) *kayfa*, 'fungsi tapi QAC berakar', k-y-f — preseden A-2203, didokumentasikan di §4.5/§4.6, bukan kesalahan.
- Komposisi dihitung programatis atas `morph-rows-4-46-50.json` (110 baris; berkonten = berakar, mengikuti konvensi dossier 3:196–200) dan disamakan urutan tabel §4.1 dengan JSON.
- Verifikasi akar baru: pola eksak `| ṭ-ʿ-n |`, `| ṭ-m-s |`, `| f-t-l |` atas 734 berkas `.md` di `hidden_files` (tidak termasuk berkas kerja rentang ini) — ketiganya 0 hit.
- Verifikasi kemunculan pertama/terakhir dari Tanzil ternormalisasi (dengan penyaringan manual atas positif palsu): *waṭaʿnan* 2× (4:46, 9:12 — pertama 4:46); *naṭmisa* 5× (4:47, 10:88, 36:66, 54:37, 77:8 — pertama 4:47); *fatīlan* 3× (4:49, 4:77, 17:71 — pertama 4:49); *dūna* manṣūb tanpa *min* 1× dalam lingkup lab (4:48:10); *maʿa* bentuk *maʿakum* — lokus baru saksi 22.
- Token: 38/28/20/14/10 = 110 (Tanzil programatis; QC v4 kata murni COCOK 5/5 sebelum fetch QAC).


---

## §5. Tafsir

### §5.1 Hamka — Tafsir Al-Azhar

Segmen 4:46–4:50 mengikuti metode dossier 4:1–5 §5.1 (norm − ekor − header − derau = proper). Jumlah tag, ekor, header, dan derau dihitung programatis atas `hamka02.txt` (QS 4:1–176). Segmen 4:46 dimulai tag "(pangkal ayat 46)" (norm 1425645, offset mentah sama dengan segmen 45 dari rentang lalu).

| Ayat | Segmen (norm) | Panjang | Ekor | Header | Derau | Proper |
|---|---|---|---|---|---|---|
| 4:46 | 1425664–1435839 | 10.175 | 235 | 29 | 1.365 | **8.546** |
| 4:47 | 1435858–1438801 | 2.943 | 76 | 0 | 0 | **2.867** |
| 4:48 | 1438820–1448730 | 9.910 | 70 | 58 | 0 | **9.782** |
| 4:49 | 1448749–1453073 | 4.324 | 71 | 32 | 0 | **4.221** |
| 4:50 | 1453092–1456010 | 2.918 | 0 | 29 | 0 | **2.889** |
| **Total** | | **31.270** | **452** | **148** | **1.365** | **28.305** |

Ekor 4:46–49 = kalimat pembuka komentar ayat berikutnya ("Sesudah Tuhan membuka kesalahan orang-orang yang telah diberi kitab itu..." 4:46 → 235 kar; segmen 4:47–49 serupa, 76/70/71 kar). Header yang dikurangkan: 4:46 "(Ayat 46) 1243" 29 kar; 4:48 "(Ayat 48) 1247" + "(Ayat 48) 1249" = 58 kar; 4:49 "(Ayat 49-50) 1251" 32 kar; 4:50 "(Ayat 51) 1253" 29 kar (header segmen 4:50 duduk di awal komentar ayat 51–55 yang dikutip di ujung segmen — preseden dossier 4:1–5). Header "(Ayat 47) 1245" TIDAK dikurangkan sebagai header karena duduk DI DALAM span derau segmen 46 (rel 8575–9940), sudah dihitung dalam derau 1.365 kar, tidak ganda. Segmen 4:47 tidak memiliki header yang dikurangkan. Footer "NNNN Tafsir Al-Azhar (Juzu' 5)" TIDAK dikurangkan (preseden rentang lalu); hitungan footer: 4:47 ×1, 4:49 ×1, lainnya 0. **Halaman ≈1243–1253 (DRAF, inferensi dari header).**

**Derau Hamka 4:46 = 1.365 kar (rel 8575–9940) — koreksi terhadap pengukuran awal (D-5921).** Pengukuran awal (ekor rfind 45 kar, derau 0, proper 10.072) salah karena ujung segmen 46 ternyata mengandung (a) blok matn garbled ayat 47–50 (kutipan-maju) dan (b) kalimat pembuka komentar 4:47. Pengukuran eksak: komentar 4:46 berakhir rel 8575 ("...sebagai Abdullah bin Salam dan kawan-kawannya."); derau = rel 8575–9940, 1.365 kar (dari "cet (47) Wahai orang-orang..." s.d. "...menjadi dosa yang nyata."); ekor = 235 kar ("Sesudah Tuhan membuka kesalahan orang-orang yang telah diberi kitab itu, karena sikap mereka yang tidak jujur, kemudian mereka dihimbau kembali, supaya mereka surut kepada jalan yang benar. “Wahai orang-orang yang telah diberi Kitab!” "); header = 29 kar (hanya "Surat An-Nisa' (Ayat 46) 1243" — header "(Ayat 47) 1245" duduk DI DALAM span derau, dihitung dalam derau, tidak ganda — preseden segmen 4:42 rentang lalu). **Proper 4:46 terkoreksi = 10.175 − 1.365 − 235 − 29 = 8.546** (bukan 10.072). Segmen 47/48/49 ujungnya bersih (ekor = kutipan pembuka ayat berikutnya saja; tidak ada blok matn garbled sebelum ekor). Segmen 48 mengandung dua artefak OCR kecil di tengah kutipan hadis (rel ~8420 dan ~8549) — tidak diukur sebagai derau (preseden 4:27). Segmen 50 berakhir di penanda "(51) (52) (53) (54) (55)" pada offset norm **1456010**, yang membuka kutipan ayat 51–55. Metode ekor rfind-'“' TIDAK berlaku untuk segmen 50: satu-satunya '“' di jendelanya adalah kutipan tengah komentar "(ujung ayat 50)" pada rel 416 — ekor 50 = 0. Tag "(pangkal ayat 51)" TIDAK ADA di mana pun di hamka02.txt (0×) — hilangnya tag ini memaksa penilaian ujung segmen 50 di atas; catat penalarannya (D-5920, D-5921).

**Ringkasan Hamka (kata-kata sendiri):**

**4:46 (8.546 kar) — Tahrif Taurat.** Hamka mengutip Syaikh Rahmatullah al-Hindi (*Izh-harul-Haqq*): tiga macam tahrif — mengubah kata, menambah kata, membuang kata. Contoh Kejadian 36:31-43 (daftar raja Edom sebelum ada raja Israel — mustahil dari Musa, 350 tahun kemudian); Adam Clark (Gen 32–39 sebagai catatan pinggir); Ulangan 3:14 (Yair bin Manase); Horn; Ezra ('Izra/'Uzair) menambah banyak; bukti bahasa Babil (3 generasi/100 tahun tawanan, Cyrus). Pedoman Nabi: "Jangan langsung dibenarkan dan jangan pula didustakan." Tiga sikap Yahudi: "Kami mendengar dan kami durhakai" (sombong; telinga kanan keluar telinga kiri), "Dengarlah! Padahal engkau tidak didengar" (mau benar sendiri), "Raa'ina" (bermuka dua: Arab *ra'iyyah*/*ra'unah* = kacau fikiran; Ibrani = bodoh; analogi Pegon cerek/cirik, kembang/kumbang/kambing). Tandingan: "Kami dengarkan dan kami taati" + *unzhurna* (satu makna). Laknat; "kecuali sedikit" — Bani Quraizhah dimusnahkan, Bani Nadhir diusir, Khaibar dihancurkan; Abdullah bin Salam dan kawan-kawannya menjadi muslim yang baik.

**4:47 (2.867 kar) — Seruan kepada Ahlul Kitab.** Seruan umum kepada Yahudi dan Nashara; al-Qur'an bersetuju dengan Taurat dan Injil yang asli (tauhid). "Hapuskan beberapa muka" = para pemuka agama yang menguasai tafsir — mereka akan "kehilangan muka", tersingkir ke belakang, tidak berpengaruh lagi. "Atau Kami kutuk mereka" — ashab as-Sabt: Jumat petang memasang lukah, Ahad mengambil ikan — menipu Allah; dikutuk menjadi berperangai beruk/monyet (mengejek usaha orang lain padahal sendiri tidak berbuat). "Perintah Allah akan dikerjakan" — ancaman itu pasti terjadi.

**4:48 (9.782 kar) — Tauhid sebagai pokok agama.** Syirik tidak diampuni tanpa taubat sejati; dosa lain dapat diampuni. Hadis "Tidaklah mencuri seorang pencuri, melainkan karena dia musyrik. Tidaklah berzina seorang pezina, melainkan karena dia musyrik"; para sahabat besar dahulu musyrik. Tauhid = merdeka; syirik = budak. Fir'aun; "Dan barangsiapa mempersekutukan..." — dusta dan dosa besar; Jepang/Hirohito. Abul Baqa' — 6 macam syirik: al-Istiqlal (Majusi: Ahuramazda/Ahriman), at-Tab'idh (Nasrani), at-Tagrib (Jahiliyah), at-Taglid (taqlid), al-Asbab (filsuf/naturalis), al-Aghradh (riya'). Empat pertama kufur menurut ijma'; keenam maksiat; kelima perlu perincian (kafir bila sebab berbuat sendiri; fasik bila dengan kuasa Allah). Hadis Anas (zhulm 3 macam — Bazzar), Jabir (dua hal mematikan — Muslim, Abd bin Humaid), Abu Said al-Khudri (Ahmad). Az-Zamakhsyari: syirik diampuni hanya dengan taubat sejati. Nashiruddin: Ahlus Sunnah — syirik tidak diampuni selamanya; dosa lain diampuni bagi yang dikehendaki, tergantung taubat. Subjudul "Jangan Mensucikan Diri" di ujung segmen 48.

**4:49 (4.221 kar) — Celaan atas yang mensucikan diri.** Pertanyaan berisi celaan; klaim Yahudi: al-Maidah 5:18 (anak-anak Allah), al-Baqarah 2:80 (neraka hanya beberapa hari), 2:111 (hanya Yahudi/Nasrani masuk surga) — ketiganya TERVALIDASI dari Tanzil (D-5959). "Bahkan Allah akan mensucikan siapa yang Dia kehendaki" — hanya Allah yang berhak mensucikan; nabi bersih dari dosa besar (dosa kecil diperselisihkan); semakin tinggi iman, semakin curiga pada diri sendiri. Hadis Abu Musa al-Asy'ari (memuji = menghancurkan/memotong leher — Bukhari Muslim), Abu Bakrah, Ma'bad al-Jahni (Ahmad: "Sekali-kali jangan kamu memuji-muji..."), Umar: "Kalau ada orang yang mendabik dada mengatakan dia Islam sejati, tandanya dia masih kafir..."

**4:50 (2.889 kar) — Memuji diri cukup sebagai dosa nyata.** "Pandangilah betapa mereka mengarang-ngarangkan dusta atas nama Allah" — mensucikan diri, mengaku anak-anak Allah yang dikasihi, surga hanya untuk Yahudi/Nasrani, neraka hanya beberapa hari, membanggakan nenek moyang; di sisi Allah semua sama, yang termulia yang paling bertakwa. Memuji diri/mensucikan diri sendiri cukup sebagai dosa nyata; fitrah: ilham tentang kebaikan dan keburukan; analogi khamr/judi (bahaya lebih besar dari manfaat); penyakit itu kini juga di kalangan umat Islam yang mengaku berhak masuk surga tanpa amal; alamat kemunduran agama.

**Rujukan Hamka 4:49 TERVALIDASI (D-5959):** al-Maidah 5:18 ("abnā'u l-lāh" — "nahnu abnā'u l-lāhi wa-aḥibbā'uhu"), al-Baqarah 2:80 ("ayyāman maʿdūdah"), al-Baqarah 2:111 ("lan yadkhula l-jannata") — ketiganya COCOK dengan Tanzil. Tidak ada rujukan silang lain di segmen 4:46–4:50 yang perlu diverifikasi.

### §5.2 Mishbah — Tafsir Al-Mishbah

| Blok | Segmen (mentah) | Panjang norm | Derau awal | Header | Derau tengah | Proper | Terjemahan | Komentar |
|---|---|---|---|---|---|---|---|---|
| AYAT 46 | 1000000–1004655 | 4.549 | 100 | 77 | 75 | **4.297** | 515 | 3.782 |
| AYAT 47 | 1004655–1010459 | 5.664 | 116 | 117 | 9 | **5.422** | 342 | 5.080 |
| AYAT 48 | 1010459–1018256 | 7.632 | 73 | 117 | 0 | **7.442** | 231 | 7.211 |
| AYAT 49 | 1018256–1022739 | 4.389 | 97 | 39 | 0 | **4.253** | 180 | 4.073 |
| AYAT 50-52 | 1022739–1028156 | 5.279 | 134 | 126 | 6 | **5.013** | 386 | 4.627 |
| **Total** | | **27.513** | **520** | **476** | **90** | **26.427** | **1.654** | **24.773** |

**KELOMPOK VII (AYAT 44–57) berlanjut (D-5929).** KELOMPOK VIII (AYAT 58–59) dibuka mentah 1039476/1039494 — KELOMPOK VII berakhir di 4:57. **AYAT 50-52 adalah SATU blok gabungan** — tag 'AYAT 50' TIDAK ADA di `mishbah2.txt` (hancur OCR); blok dibuka daerah garbled (mentah 1022739) diikuti header "Surah an-Nisa' (4) Kelompok VII ayat 51-52" (mentah 1022901; header kedua 'Kelompok VII ayat 51-52 Surah an-Nisa’ (4)' pada rel norm 2717, keduanya 42 kar). `mishbah2_pdftotext.txt` mengonfirmasi blok ini "Kelompok VII ayat 50-52" (seg #483). Tag 'AYAT 51'/'AYAT 52' juga tidak ada di wilayah QS 4 mishbah2.txt. Blok berakhir di 'AYAT 53-55' (1028156). Komentar blok 50-52 adalah komentar atas ayat 51-52; ayat 50 tanpa komentar (lihat §5.2 ringkasan 4:50-52 dan §5.8).

**Folio DRAF (D-5930)** — jangkar '372' segmen #385; folio = 372 + (seg − 385), ±1: AYAT 46 seg #473 → **460**, baris pdftotext ~17802; AYAT 47 seg #475 → **462**, baris ~17882; AYAT 48 seg #478 → **465**, baris ~17979; AYAT 49 seg #481 → **468**, baris ~18104; AYAT 50-52 seg #483 → **470**, baris ~18194 (tag AYAT 50); AYAT 53-55 seg #486 → **473**, baris ~18304. Hitungan pdftotext: 'AYAT 46' 1×, 'AYAT 47' 1×, 'AYAT 48' 2×, 'AYAT 49' 1×, 'AYAT 50' 2×, 'AYAT 51' 1×, 'AYAT 53-55' 1×, 'KELOMPOK VII' 0×, 'KELOMPOK VIII' 2×.

**Terjemahan Mishbah (D-5931).** tr46 515 / tr47 342 / tr48 231 / tr49 180 / tr51 228 + tr52 158 kar. **tr50 TIDAK TERBACA di mishbah2.txt** (tag + matn + tr50 hancur dalam derau awal blok 50-52). pdftotext seg #483 (folio 470), baris ~18194, menyimpan tr50: "Uhatlah, betapakah mereka mengada-adakan dusta terhadap Allah? Dan cukuplah perbuatan itu menjadi dosa yang nyata." ("Uhatlah" = OCR untuk "Lihatlah"; panjang 115 kar dengan ejaan "Lihatlah") — diukur dari pdftotext sebagai sumber kedua, tandai sebagai DRAF; tidak dihitung dalam total terjemahan 1.654 kar di atas (yang hanya menghitung tr46–tr49 + tr51 + tr52 dari mishbah2.txt). tr46 tanpa tanda kutip pembuka; OCR di dalamnya: "Dan Ka" (seharusnya "Dan (mereka mengatakan pula): "Dengarlah""), "Sekiranya mereka Ten" ("mengatakan:"), "ilu" ("itu").

**Derau Mishbah (D-5932).** Derau awal: 46 = 100 (tag + matn rusak s.d. header); 47 = 116; 48 = 73; 49 = 97 (termasuk '<454>'); 50-52 = 134 (tag + matn + tr50 HANCUR OCR). Derau tengah: 46 = 75 (garble sesudah H1 s.d. tr46); 47 = 9 (' $ ' ×3 sesudah tiap header); 48 = 0; 49 = 0; 50-52 = 6 (spasi 1 + ' $ ' 3 + ' 4' 2). Header diukur tangan karena regex skrip melewatkan ejaan OCR "Nisd'": blok 46 = H1 "Surah an-Nisd' (4) Kelompok VII ayat 46" 39 kar (rel 100) + H2 "Kelompok VII ayat 47 Surah an-Nisd (4)" 38 kar (rel 2558, tengah komentar) = 77; blok 47 = 3×39 = 117 (H1 ayat 47 rel 116; H2 ayat 47 rel 2665; H3 ayat 48 rel 5278); blok 48 = 3×39 = 117 (rel 1877, 4553, 7199 — H3 "Kelompok VII ayat 49 Surah an-Nis&’ (4)"); blok 49 = 39 (rel 1783); blok 50-52 = 3×42 = 126 (H1 51-52 rel 134; H2 51-52 rel 2717; H3 53-55 rel 5235).

**Ringkasan Mishbah (kata-kata sendiri):**

**4:46 (komentar 3.782 kar) — Tahrif tiga bentuk.** Ayat menyebut Yahudi secara eksplisit; tahrif menyangkut apa yang berkaitan dengan kenabian Muhammad. Tiga bentuk: (1) mengganti kata (rajam → jilid), (2) tafsir keliru menurut hawa nafsu, (3) bertanya kepada Nabi lalu memutarbalikkan jawabannya saat keluar. Banding al-Maidah 5:41 (*min ba'di mawadi'ihi* — memindah ayat dari tempatnya sehingga ayat berdiri sendiri, lepas konteks). *Isma' ghayra musma'* — idiom hormat Arab ("lakukanlah, tetapi ini bukan perintah") yang dipakai Yahudi untuk menghina/mendoakan tuli. *Ra'ina* — diputar lidah agar terdengar Arab ("perhatikan kami") padahal maksudnya dalam Ibrani makian. Tandingan "Kami dengar dan patuh" + "dengarlah dan perhatikanlah kami". *Qalilan* — iman yang sangat tipis tanpa bekas, atau hanya sedikit yang beriman dan mereka tidak dikutuk.

**4:47 (komentar 5.080 kar) — Ancaman yang bersyarat.** Ancaman ditujukan per orang; "Wahai orang-orang yang telah diberi al-Kitab" — panggilan yang menandai jarak; "berimanlah" secara bertahap. *Nathmisa wujuhan* — harfiah (mata/mulut/hidung dipindah ke belakang; atau wajah dihapus) vs majazi (Ibn Kathir: perumpamaan menolak kebenaran; Fakhruddin ar-Razi: (a) Allah cabut petunjuk, (b) *wujuh* = pemuka — kekuasaan/kemuliaan mereka dicabut — pendapat kedua ini dinilai penulis paling kuat, (c) ancaman sudah terlaksana: Bani Qurayzah dan Bani Nadhir diusir dari Madinah ke Syam, kembali ke arah Arhiya? dan Azri'at — *nathmisa* = menghilangkan kekuasaan di sekitar Arabia). Ancaman bersyarat: seandainya tak seorang pun beriman, hukuman akan jatuh, tetapi karena sebagian beriman maka sanksi tidak dijatuhkan. *Aw nal'anahum* — kutuk seperti babi dan kera. Ashab as-Sabt via al-Baqarah 2:65 (larangan menangkap ikan; menggali kolam di Aylah; "jadilah kamu kera yang hina"); kera = binatang yang auratnya selalu terlihat; babi = tanpa cemburu. Rujukan al-Maidah 5:60.

**4:48 (komentar 7.211 kar) — Akibat perintah ayat 47.** Yahudi merasa sebagai "umat pilihan" Allah pasti mengampuni mereka; menjadikan rabbis sebagai tuhan (at-Taubah 9:31). Syirik tidak diampuni tanpa taubat atau bila berlanjut sampai mati; dosa lain diampuni, besar atau kecil, dimohonkan atau tidak, bagi yang dikehendaki. Fitrah (ar-Rum 30:30; hadis Bukhari tentang fitrah); at-Taubah 9:31 lagi + adh-Dhariyat 51:56. Syirik = pengkhianatan terbesar (analogi: makar terhadap negara, hukuman mati). Pengampunan dosa non-syirik bisa melalui syafaat para nabi, malaikat, atau amal-amal kebajikan seseorang; at-Taubah 9:43 (Nabi diampuni sebelum memohon); asy-Syura 42:33 (kutipan disitasi sebagai [42]:34 — lihat D-5958); Ali 'Imran 3:155. *Wa yaghfiru ma duna dhalika* sebagai syarat/peringatan agar tidak bersandar pada pengampunan. Paralel 4:116 (Thabathaba'i: 4:116 dalam konteks siksa ukhrawi, 4:48 dalam konteks ancaman siksa duniawi).

**4:49 (komentar 4.073 kar — TERPOTONG, D-5961).** Klaim Yahudi ("hanya Yahudi masuk surga", "api hanya menyentuh beberapa hari"); hanya Allah yang berhak memuji/membersihkan. Memuji orang lain secara berlebihan terlarang — hadis "Engkau telah memenggal leher temanmu" (Bukhari via Abu Bakrah); pujian yang layak dibenarkan. *Balillahu yuzakki man yasya'* — dua pesan: (1) bantahan (huruf *bal*), (2) penyucian adalah wewenang Allah. Kemandirian = mempertuhan diri = syirik. Ali 'Imran 3:75 (Yahudi: "Tidak ada dosa bagi kami terhadap orang-orang ummi"). Analogi Hitler/Nazi ("Di atas segala ras"). **Komentar 4:49 BERAKHIR di tengah kalimat** ("...atau tidak melalui tolok") — kelanjutan hilang dalam derau blok 50-52.

**4:50-52 (komentar 4.627 kar — atas ayat 51-52; ayat 50 tanpa komentar).** Lanjutan dari gambaran sebelumnya; perbedaan antara menetapkan hukum dan melaksanakannya (Asy-Sya'rawi via 4:44). Pelanggaran Yahudi melebihi yang sebelumnya — penyembahan berhala bertentangan dengan perintah pertama mereka sendiri (Sepuluh Perintah). Jibt = berhala/dukun/penyihir (al-Biqa'i); thaghut = al-Lata dan al-Uzza, setan, segala berhala. Yahudi tidak hanya sesat tetapi menyesatkan orang lain — mengatakan kepada musyrik Mekah bahwa mereka lebih benar jalannya, demi memenangkan persekutuan melawan Muhammad. Mereka yang dikutuk tidak akan menemukan penolong. Pengulangan "diberi bagian dalam al-Kitab" (setelah 4:44) menekankan bahwa memiliki kitab suci tidak menjamin melaksanakannya. Asbab: Huyayy bin Akhthab dan Ka'ab bin al-Asyraf (lihat §5.8).

**Rujukan Mishbah TERVALIDASI:** 5:41 (*min ba'di mawadi'ihi*) COCOK; 4:116 COCOK; 2:65 COCOK; 5:60 (*al-qiradah wa-l-khanāzīr*) COCOK; 9:31 COCOK; 4:36 COCOK; 3:75 COCOK; 3:155 COCOK; 9:43 COCOK; 30:30 (*fiṭrata l-lāh* — ejaan Uthmani memakai ت, bukan ة) COCOK; 51:56 COCOK — semuanya diverifikasi dari Tanzil ternormalisasi.

**Rujukan Mishbah 4:48 SALAH NOMOR (D-5958, TAHAN DRAF):** Mishbah mengutip "(QS. asy-Syura [42]: 34)" untuk kutipan "Jika Dia menghendaki, Dia akan menenangkan angin, maka jadilah kapal-kapal itu terbenti di permukaan laut…" — kutipan itu adalah **42:33** ("in yasha' yuskini r-rīḥa fa-yaẓlalna rawākida ʿalā ẓahrihi" — COCOK di 42:33); 42:34 isinya berbeda ("aw yūbiqhunna bimā kasabū wa-yaʿfu ʿan kathīr"). Pola yang sama dengan D-5891 (Hamka "(an-Nisa':39)" untuk 4:29).

### §5.3 Tahlili (Kemenag)

Panjang (kar) / kata: 4:46 = 2012/305; 4:47 = 1460/198; 4:48 = 1464/209; 4:49 = 1108/154; 4:50 = 412/54. **Total 6.456 kar / 920 kata.** Arab di Tahlili 0/0/259/0/0 = **259 kar (hanya 4:48 — kutipan 4:48 dan al-Maidah 5:72)**. Rujukan silang terverifikasi: 5:72 COCOK; 2:104 (*rāʿinā*) COCOK.

**Ringkasan Tahlili (kata-kata sendiri):**

**4:46:** Tahrif = memindahkan kalimat dari tempat semula; Yahudi menunggu Isa dan Muhammad dari kalangan mereka. "As-sām" sebagai sapaan, jawaban Nabi "Alaikum". *Rā'inā* = "kebodohan yang sangat" (rujukan tafsir 2:104). Tandingan "Kami dengar dan patuh" + "dengarlah dan perhatikanlah kami".

**4:47:** Yahudi dan Nasrani diperintahkan beriman kepada al-Qur'an; tiga tiang agama: tauhid, jauhi syirik, kuatkan iman dengan amal saleh. *Nathmisa* dipahami sebagian mufasir sebagai membalik muka dari jalan lurus ke jalan sesat. Setelah ayat ini turun, banyak Ahlul Kitab masuk Islam, di antaranya Ka'ab al-Ahbar — klaim historis, TAHAN DRAF (lihat §5.8).

**4:48:** Syirik tidak diampuni kecuali taubat sebelum mati; kutipan Arab ayat 4:48 sendiri + al-Maidah 5:72.

**4:49:** Asbab — Ibnu Jarir dari Hasan (lihat §5.8); peringatan terhadap klaim mensucikan diri; penyucian hanya melalui amal.

**4:50:** Pendek; keheranan atas dusta Yahudi/Nasrani yang menganggap diri suci dan dikasihi Allah.

### §5.4 Wajiz / Ringkas + F-334

Panjang (kar) / kata: Wajiz (surahquran) 866/690/592/390/303 = **2.841 kar / 397 kata**; Ringkas (qurano) 863/692/593/391/303 = **2.842 kar / 400 kata**.

**Ringkas = Wajiz verbatim 5/5 (D-5941).** Selisih semata-mata artefak spasi/tanda kutip (4:46 same-norm False hanya karena spasi/tanda kutip; 4:47/4:48/4:49 False karena spasi; 4:50 same-norm True). Difflib karakter autojunk=False: 0,9844 / 0,9942 / 0,9992 / 0,9987 / 1,0000; difflib kata (strong): 0,8703 / 0,9360 / 0,9822 / 0,9720 / 1,0000 — rasio kata meremehkan karena pemecahan kata oleh tanda kutip (mis. 4:46: 'Yahudi', ',' vs 'Yahudi,').

**F-334 = 24, TETAP (D-5942).** 0 delapan-gram bersama Wajiz vs Mishbah pada kelima ayat, metode sensitif-tanda-baca yang dikunci (4:50 memakai blok gabungan 50-52). Total F-334 tetap **24** (4:45 = 4 delapan-gram dari frasa 11 kata).

**Temuan F-334 lanjutan (D-5943, DRAF):** dengan tanda baca diabaikan, Wajiz berbagi **14 delapan-gram dengan Mishbah pada 4:46** (semuanya jendela tumpang-tindih dari satu run 17 kata: "sekiranya mereka mengatakan kami mendengar dan patuh sebagai ganti dari [perkataan] dan dengarlah dan perhatikanlah kami, tentulah itu lebih baik bagi mereka dan lebih tepat karena tidak menimbulkan kemungkinan keliru akan tetapi itu tidak mereka lakukan sehingga Allah...") dan **3 pada 4:47** ("berimanlah kamu kepada apa yang telah kami turunkan"; "kandungan pokoknya membenarkan kitab yang ada pada kamu"; "yang kandungan pokoknya membenarkan kitab yang ada pada"); 4:48–50 = 0. Penyebab 0 pada metode lab: `grams()` memakai `norm(s).split(' ')` sehingga "turunkan," ≠ "turunkan" — tanda baca memutus gram. Wajiz 4:46–47 jelas memadatkan Mishbah, tetapi F-334 (metode yang dikunci) tetap 24; temuan ini dicatat sebagai observasi DRAF, bukan perubahan F-334. Apakah metrik F-334 sebaiknya memakai gram tak-sensitif-tanda-baca di rentang mendatang adalah pertanyaan untuk koordinator, bukan putusan dossier ini.

**Ringkasan Wajiz (kata-kata sendiri):**

**4:46:** Kebiasaan buruk Yahudi: mengubah kata-kata tentang kenabian Muhammad. "Kami mendengar, tetapi kami tidak mau menurutinya"; "Dengarlah" padahal Muhammad tidak mendengar apa-apa; "ra'ina" dengan memutar lidah untuk menghina agama; tandingan "Kami dengar dan patuh" + "dengarlah dan perhatikanlah kami"; laknat; "kecuali hanya sedikit sekali".

**4:47:** Setelah mengutuk Yahudi, Allah menakut-nakuti mereka dengan siksa yang dirasakan langsung. "Wahai orang-orang yang telah diberi Kitab secara utuh!" — berimanlah kepada al-Qur'an yang membenarkan Taurat yang disampaikan secara utuh oleh Musa; sebelum wajah-wajah diubah dan diputar ke belakang, atau mereka dikembalikan ke jalan kesesatan, atau dilaknat sebagaimana pelanggar hari Sabat; ketetapan Allah pasti berlaku.

**4:48:** Barangkali karena merasa sebagai umat pilihan Allah, Yahudi mengira segala kemaksiatan akan diampuni — mereka diperingatkan dengan keras. Allah tidak pernah mengampuni syirik; mengampuni dosa lain bagi yang dikehendaki; barangsiapa mempersekutukan Allah telah berbuat dosa besar dan menzalimi dirinya sendiri.

**4:49:** Perilaku Yahudi yang aneh — mengaku mendapat petunjuk dan berstatus pilihan padahal membangkang. "Tidakkah engkau memperhatikan orang-orang yang menganggap dirinya suci, yakni orang Yahudi?" Hanya Allah Yang Maha Mengetahui lagi Maha Bijaksana yang berhak mensucikan siapa yang dikehendaki, dan mereka yang disucikan tidak dizalimi sama sekali.

**4:50:** Setelah menjelaskan sifat-sifat buruk Yahudi, Allah mengingatkan kaum muslim agar lebih cermat. "Perhatikanlah dengan seksama, betapa mereka orang-orang Yahudi itu mengada-adakan dusta terhadap Allah! Dan cukuplah perbuatan mengada-ada dengan dusta itu menjadi dosa yang nyata bagi mereka."

### §5.5 Jalalayn / Mokhtasar + qiraat

Panjang (kar) / kata: Jalalayn 1252/910/556/471/478 = **3.667 kar / 556 kata**; Mokhtasar 1575/668/488/383/198 = **3.312 kar / 451 kata**.

**Qiraat: TIDAK ADA catatan qiraat pada rentang ini (D-5946).** Grep "qiraat"/"kiraah"/"dibaca"/"bacaan" di semua teks: Hamka hanya "dibaca" tentang ortografi Pegon (cerek/cirik, kembang/kumbang/kambing) dan "bacaan orang Arab" untuk 'Uzair — bukan bacaan Qur'an; Mishbah 0 hit; teks surahquran 0 hit. Berbeda dengan 4:42 (*tusawwā* pasif/aktif) dan 4:43 (*lāmastum* tanpa alif).

**Ringkasan Jalalayn (kata-kata sendiri):** 4:46 — tahrif tanda/sifat Nabi di Taurat; "dengarlah padahal tidak ada yang akan didengar" = doa semoga tidak mendengar; Ra'ina terlarang karena bermakna makian; "segelintir saja, misalnya Abdullah bin Salam dan para sahabatnya". 4:47 — *nathmisa* = membuang mata/hidung/alis, muka rata dengan tengkuk; kutuk = jadi kera; "Tatkala ayat ini turun, maka masuk Islamlah Abdullah bin Salam" + pendapat ancaman bersyarat + pendapat sebelum kiamat. 4:48 — ampunan → surga tanpa siksa; mukmin disiksa dulu baru surga. 4:49 — *fatilan* = "walau sebesar kulit buah kurma sekalipun". 4:50 — asbab Ka'ab bin Asyraf (lihat §5.8); teks berakhir ":" di sumber surahquran.com, kalimat tampak terpotong di sumber — diverifikasi di HTML mentah, tanda ":" memang ada di sumber.

**Ringkasan Mokhtasar (kata-kata sendiri):**

**4:46:** Orang-orang Yahudi yang jahat mengubah firman Allah dan menakwilkannya dengan takwilan yang tidak sesuai dengan apa yang Allah turunkan. "Kami mendengar ucapanmu, tetapi kami membangkang perintahmu"; "Dengarkanlah apa yang kami katakan, semoga kamu tidak mendengar"; "rā'inā" untuk menyiratkan "perhatikanlah kami" padahal maksudnya *ar-ru'ūnah* (sangat bodoh); mereka bermaksud mengutuk Nabi dan menghina Islam. Tandingan memakai "intaẓirnā" (perlahanlah) — berbeda dari Jalalayn "unzhurna". Laknat; tidak ada iman yang bermanfaat.

**4:47:** Yahudi dan Nasrani: berimanlah kepada apa yang diturunkan kepada Muhammad, kitab yang membenarkan Taurat dan Injil, sebelum wajah-wajah dihapus dan diputar ke belakang, atau mereka dijauhkan dari rahmat Allah sebagaimana pelanggar penangkapan ikan hari Sabat yang diubah menjadi kera. Ketetapan Allah pasti berlaku.

**4:48:** Allah tidak akan mengampuni syirik; mengampuni dosa lain dengan karunia-Nya atau menyiksa dengan keadilan-Nya; barangsiapa mempersekutukan Allah telah berbuat dosa besar yang tidak terampuni bila mati dalam keadaan itu.

**4:49:** "Tidakkah kamu — wahai Rasul — mengetahui perihal orang-orang yang gemar memuji (menganggap suci) diri mereka sendiri dan amal perbuatan mereka?" Hanya Allah yang berhak memuji hamba-Nya, karena Dia mengetahui rahasia hati. Dia tidak akan mengurangi pahala mereka walau sebesar serat biji kurma (*fatīl*).

**4:50:** "Lihatlah — wahai Rasul — bagaimana mereka membuat kebohongan atas nama Allah dengan memuji (menganggap suci) diri mereka sendiri! Dan cukuplah hal itu menjadi dosa yang menunjukkan kesesatan mereka."

### §5.6 "Terjemahan Shihab" vs Tafseer Muntakhab — D-1472

Panjang (kar) / kata: "Terjemahan Shihab" 1748/478/244/429/191 = **3.090 kar / 426 kata**; Muntakhab 1749/479/245/430/192 = **3.095 kar / 426 kata**. Rasio Shihab vs R33: 2,48× / 1,23× / 0,96× / 2,26× / 1,40× → **0,96–2,48×**.

| Ayat | Shihab vs Muntakhab — verbatim | strong |
|---|---|---|
| 4:46 | False | True |
| 4:47 | False | True |
| 4:48 | False | True |
| 4:49 | False | True |
| 4:50 | False | True |

**D-1472 = 284/284 strong** (279 + 5): kelima ayat COCOK setelah normalizer-kuat; selisih verbatim +1 "." penutup di Muntakhab tiap ayat.

**Pola Shihab VARIAN LEMAH TIDAK berlanjut (D-5949).** "( 1)" 0× di kelima ayat "Terjemahan Shihab" rentang ini; rasio vs R33 0,96–2,48×. Klasifikasi: "Terjemahan Shihab" rentang ini adalah **Muntakhab yang sama dengan rentang lalu** (bukan varian lemah) — temuan DRAF bila berlanjut tidak ada; pola tidak berlanjut.

**Isi "Terjemahan Shihab" (parafrasa, kata-kata sendiri — sama dengan Muntakhab):** 4:46 — orang Yahudi yang mengubah perkataan dari tempatnya; "Kami mendengar, tetapi kami tidak mau menurutinya"; "Dengarlah, tetapi kamu tidak mendengar"; "Raa'ina" dengan memutar lidah dan mencela agama; tandingan "Kami mendengar dan patuh, dengarlah, perhatikanlah kami"; laknat; iman yang sangat tipis. 4:47 — "Wahai orang-orang yang telah diberi Kitab! Berimanlah kamu kepada apa yang telah Kami turunkan yang membenarkan Kitab yang ada pada kamu, sebelum Kami mengubah wajah-wajahmu, lalu Kami putar ke belakang, atau Kami laknat mereka sebagaimana Kami melaknat orang-orang (yang berbuat maksiat) pada hari Sabat." 4:48 — Allah tidak mengampuni syirik; mengampuni dosa lain bagi yang dikehendaki; barangsiapa mempersekutukan Allah telah berbuat dosa besar. 4:49 — "Apakah kamu tidak memperhatikan orang yang menganggap dirinya bersih? Sebenarnya Allah membersihkan siapa yang dikehendaki-Nya dan mereka tidak aniaya sedikitpun." 4:50 — "Perhatikanlah, betapakah mereka mengada-adakan dusta terhadap Allah? Dan cukuplah perbuatan itu menjadi dosa yang nyata (bagi mereka)."

### §5.7 E8 — Ujaran malaikat 3:47

**E8 tetap TERBUKA (D-5950).** Hitungan "malaikat" (case-insensitive) / "Jibril" (case-insensitive) per segmen: Hamka 4:46–4:50 = 0/0 di kelima segmen; Mishbah 46 = 0/0, 47 = 0/0, 48 = 1/0, 49 = 0/0, 50-52 = 0/0. Hit 48: "syafaat para nabi, malaikat, atau amal-amal kebajikan seseorang" — penyebutan generik, BUKAN ujaran malaikat. Teks surahquran (Tahlili/Jalalayn/Mokhtasar/Wajiz/Shihab/Muntakhab): "malaikat" 0 dan "Jibril" 0 di semua ayat. Tidak ada ujaran malaikat baru pada rentang ini; ujaran malaikat 3:47 tetap tanpa penutup.

### §5.8 Asbab — semua TAHAN DRAF

**Klaim formal asbab pada rentang ini (D-5951):**

- **Mishbah blok 50-52:** "Terdapat beberapa riwayat tentang sebab turunnya ayat ini, antara lain bahwa dua tokoh Yahudi, Huyaiy Ibn Akhthab dan Ka'ab Ibn al-Asyraf, memimpin rombongan orang Yahudi menuju ke Mekah untuk menjalin kerja sama dengan penduduk Mekah memerangi Nabi Muhammad saw…" + "…Ka'ab menjawab, 'Kamu yang lebih benar jalannya daripada Muhammad dan sahabat-sahabatnya.' Maka turunlah ayat di atas." (pola: 'sebab turun' ×1, 'turunnya ayat' ×1, 'sebab' ×1, 'turunlah ayat' ×1 di blok 50-52). Kisah Ka'ab bin Asyraf ini secara klasik sabab 4:51 — tetapi duduk dalam blok gabungan 50-52, sehingga ayat yang dilekatinya perlu kehati-hatian kata. **TAHAN DRAF.**
- **Jalalayn 4:50:** "Ayat ini diturunkan berkenaan dengan Kaab bin Asyraf dan lain-lainnya dari kalangan ulama Yahudi, yaitu ketika mereka tiba di Mekah dan menyaksikan orang-orang musyrikin yang terbunuh dalam perang Badar, maka mereka membakar kaum [musyrikin…]" — kisah Ka'ab yang sama dilekatkan Jalalayn pada ayat **50**, sedangkan penceritaan Mishbah duduk dalam konteks 51. **Ketegangan untuk dicatat (seperti 4:43): peristiwa sama, atribusi ayat berbeda (50 vs 51)** — JANGAN diputuskan. Teks Jalalayn berakhir ":" di sumber surahquran.com — kalimat tampak terpotong di sumber; diverifikasi di HTML mentah, tanda ":" memang ada di sumber. **TAHAN DRAF.**
- **Tahlili 4:49:** "…seperti tertera pada sebab turunnya ayat di atas…" + "Diriwayatkan oleh Ibnu Jarir dari Hasan, bahwa ayat ini diturunkan mengenai orang-orang Yahudi dan Nasrani yang memuji-muji diri mereka dengan mengatakan bahwa mereka anak Allah dan kesayangan-Nya, tidak akan masuk surga selain orang Yahudi atau Nasrani…" — asbab 4:49. **TAHAN DRAF.**
- **Jalalayn 4:47:** "Tatkala ayat ini turun, maka masuk Islamlah Abdullah bin Salam. Maka ada yang mengatakan bahwa ini merupakan ancaman dengan suatu syarat karena setelah sebagian mereka masuk Islam, maka hukuman itu dibatalkan." — asbab-ish 4:47 (masuk Islamnya Abdullah bin Salam). **TAHAN DRAF.**
- **Tahlili 4:47:** "Setelah turun ayat ini, banyak di antara Ahli Kitab yang masuk Islam karena takut kepada ancaman siksa itu. Di antara mereka itu ialah: Ka'ab Al-Ahbar." — klaim historis, **TAHAN DRAF**. (Dua konversi berbeda dilekatkan pada 4:47 — Abdullah bin Salam vs Ka'ab al-Ahbar — keduanya disajikan sebagai akibat sesudah turunnya ayat, bukan peristiwa yang sama; dicatat, tidak diputuskan.)

**Bukan asbab (penalaran/kronologi/idiom/substring):** Hamka 'sebab' (ci) / 'diturunkan' (ci) / 'turun' (ci) per segmen: 4:46 = 7/1/2; 4:47 = 4/5/6; 4:48 = 14/1/1 (termasuk "Syirik al-Asbab" — terminologi teologis, bukan asbab); 4:49 = 3/0/0; 4:50 = 0/0/0 — semuanya penalaran atau kutipan ayat, bukan riwayat sebab turun. Mishbah 48 'sebab' ×1 adalah kutipan QS 3:155 ("disebabkan sebagian kesalahan…"); 'diturunkan' ×3 di Mishbah 48 tentang perintah ayat 47. Mishbah 49 'sebab' ×4 adalah penalaran ("sebab-sebab hidup", "sebab-sebab pujian"). Jalalayn 4:46 'sebab' ×1 adalah "disebabkan kekafiran mereka". Wajiz/Ringkas 4:47 'sebab' ×1 adalah "Oleh sebab itu" (penalaran). Konteks hit asbab lengkap ada di `analisis-tafsir-4-46-50.out` (baris ASBAB); kutipan penuh Jalalayn 4:50 dan Mishbah 50-52 dibaca dari `surahquran-4-46-50-parsed.json` / `mishbah-4-46-50.txt` (output skrip memotongnya di tengah kalimat).

D-4646 (asbab 3:161) TIDAK DISENTUH.


---

## §6. Tabel putusan (D-5892–D-5961)

| D | Klaim | Status | Bukti |
|---|---|---|---|
| D-5892 | Teks Arab + SHA per ayat | TERVALIDASI | Tanzil; SHA berkas COCOK |
| D-5893 | Token 110 + kumulatif (S4 1.195, J5 593, total 10.792+29) | TERVALIDASI | 38/28/20/14/10 |
| D-5894 | Pemeriksaan naif 115−5−0 | TERVALIDASI | 115 spasi − 5 waqf − 0 basmalah = 110 |
| D-5895 | Codepoint rentang ini | TERVALIDASI | Syaddah 31, dagger 9, waslah 19, maddah 8, sukun 49, U+06DF 4, fathatan 12, dammatan 0, kasratan 1, U+06E2 1, U+06E5 0, U+06E6 3, U+06E7 0, U+06ED 0, U+0654 0, tatweel 0, U+0621 3; tidak ada codepoint baru |
| D-5896 | Waqf (mushaf 799, S4 93) | TERVALIDASI | 5 mandiri; ۚ 4×, ۖ 1× |
| D-5897 | Bimas gagal ke-50, lubang 235 | DRAF | API 403, 34 byte, md5 identik rentang lalu |
| D-5898 | Saheeh 1.275 kar, sup 3 | TERVALIDASI | 491/330/193/178/83 |
| D-5899 | R33 1.676 kar, sup 5 | TERVALIDASI | 706/389/255/190/136 |
| D-5900 | Pra-2019 1.469 kar | TERVALIDASI | 582/355/235/163/134 |
| D-5901 | Selisih R33 vs pra-2019 | TERVALIDASI | Rasio kata 0,6410/0,7547/0,6471/0,4889/0,8824 |
| D-5902 | QC v4 COCOK 5/5, strict 3/5 | TERVALIDASI | Kata murni 38/28/20/14/10 |
| D-5903 | Tatweel QC ×4 | TERVALIDASI | 4:46 #31; 4:47 #1, #4, #23 |
| D-5904 | AQC strip-06ED 4/5, strip keduanya 5/5, normalisasi 2/5 | DRAF | U+06ED 6, U+06E2 2 vs 1; normalisasi hanya sah bila sumber berbeda |
| D-5905 | Bayna.co MATI | DRAF | 404, 5.418 byte |
| D-5906 | Batas mushaf, tidak ada yang baru | TERVALIDASI | H. 86, rukuk 68, hizb 9, rubʿ 34, juz 5 |
| D-5907 | Transliterasi SKB 1987 | TERVALIDASI | 110/110 kata, 0 apostrof |
| D-5908 | QAC 110/110 | TERVALIDASI | bad=[] |
| D-5909 | Komposisi 72+38 | TERVALIDASI | 66 T + 6 D + 38 fungsi |
| D-5910 | Komposisi per ayat | TERVALIDASI | 28/18/11/8/7 berkonten |
| D-5911 | Lokus DRAF 6 (ʾ-l-h) | DRAF | Pola D-5332 |
| D-5912 | Tiga akar baru, total 605 | TERVALIDASI | ṭ-ʿ-n, ṭ-m-s, f-t-l; 0-hit pola eksak |
| D-5913 | 51 akar, 52 lema | TERVALIDASI | s-m-ʿ berlema ganda |
| D-5914 | Ẓarf saksi 122 + lokus saksi 22 + *kayfa* fungsi | TERVALIDASI* | *dūna* 4:48:10; *maʿakum* 4:47:10; A-2203 (* saksi 122 menunggu putusan koordinator, lihat §4.5) |
| D-5915 | Keputusan lema §4.6 | TERVALIDASI | Preseden dicatat per lokus |
| D-5916 | D-1503 tidak berubah | TERVALIDASI | 98/773, 97/772 |
| D-5917 | Verifikasi §4.7 | TERVALIDASI | QAC 110/110; 1 mismatch terdokumentasi |
| D-5918 | Hamka proper per segmen | TERVALIDASI | 8.546/2.867/9.782/4.221/2.889 |
| D-5919 | Hamka total 28.305 | TERVALIDASI | 31.270 − 452 − 148 − 1.365 |
| D-5920 | Hamka halaman ≈1243–1253; tag "(pangkal ayat 51)" 0× | DRAF | Inferensi header |
| D-5921 | Derau Hamka 4:46 = 1.365; segmen 50 berakhir di marker "(51) (52) (53) (54) (55)" | TERVALIDASI | Pengukuran eksak rel 8575–9940 |
| D-5922 | Ringkasan Hamka 4:46 | TERVALIDASI | Tahrif Taurat |
| D-5923 | Ringkasan Hamka 4:47 | TERVALIDASI | Seruan Ahlul Kitab |
| D-5924 | Ringkasan Hamka 4:48 | TERVALIDASI | 6 macam syirik Abul Baqa' |
| D-5925 | Ringkasan Hamka 4:49 | TERVALIDASI | Celaan mensucikan diri |
| D-5926 | Ringkasan Hamka 4:50 | TERVALIDASI | Memuji diri = dosa nyata |
| D-5927 | Mishbah proper per blok | TERVALIDASI | 4.297/5.422/7.442/4.253/5.013 |
| D-5928 | Mishbah total 26.427, komentar 24.773 | TERVALIDASI | 27.513 − 520 − 476 − 90 |
| D-5929 | KELOMPOK VII berlanjut | TERVALIDASI | VIII dibuka 4:58–59 |
| D-5930 | Folio DRAF 460/462/465/468/470 | DRAF | Jangkar seg #385 |
| D-5931 | Terjemahan Mishbah; tr50 TIDAK ADA di mishbah2.txt, pdftotext 115 kar | DRAF | Sumber kedua (pdftotext) |
| D-5932 | Derau Mishbah per blok | TERVALIDASI | Awal 100/116/73/97/134; tengah 75/9/0/0/6 |
| D-5933 | Ringkasan Mishbah 4:46 | TERVALIDASI | Tahrif tiga bentuk |
| D-5934 | Ringkasan Mishbah 4:47 | TERVALIDASI | Ancaman bersyarat |
| D-5935 | Ringkasan Mishbah 4:48 | TERVALIDASI | Akibat perintah 4:47 |
| D-5936 | Ringkasan Mishbah 4:49 | TERVALIDASI | Komentar terpotong (D-5961) |
| D-5937 | Ringkasan Mishbah 4:50-52 | TERVALIDASI | Komentar atas 51-52 |
| D-5938 | Tahlili 6.456 kar, Arab 259 | TERVALIDASI | 2012/1460/1464/1108/412 |
| D-5939 | Ringkasan Tahlili | TERVALIDASI | Per ayat |
| D-5940 | Wajiz 2.841 kar, Ringkas 2.842 kar | TERVALIDASI | 866/690/592/390/303; 863/692/593/391/303 |
| D-5941 | Ringkas = Wajiz verbatim 5/5 | TERVALIDASI | Selisih spasi/tanda kutip |
| D-5942 | F-334 = 24 TETAP | TERVALIDASI | 0 delapan-gram sensitif-tanda-baca |
| D-5943 | Wajiz 4:46–47 memadatkan Mishbah (14+3 delapan-gram tak-sensitif-tanda-baca) | DRAF | Observasi, bukan perubahan F-334 |
| D-5944 | Ringkasan Wajiz | TERVALIDASI | Per ayat |
| D-5945 | Jalalayn 3.667 kar, Mokhtasar 3.312 kar | TERVALIDASI | 1252/910/556/471/478; 1575/668/488/383/198 |
| D-5946 | Qiraat TIDAK ADA | TERVALIDASI | Grep 0 hit relevan |
| D-5947 | Ringkasan Mokhtasar | TERVALIDASI | Per ayat |
| D-5948 | D-1472 = 284/284 | TERVALIDASI | Strong 5/5, +1 "." Muntakhab |
| D-5949 | Pola Shihab VARIAN LEMAH TIDAK berlanjut | TERVALIDASI | "( 1)" 0×; rasio 0,96–2,48× |
| D-5950 | E8 tetap TERBUKA | TERBUKA | "malaikat" ×1 generik di Mishbah 48 |
| D-5951 | Asbab ADA klaim formal, semua TAHAN DRAF; ketegangan 50-vs-51 | TAHAN DRAF | D-4646 tidak disentuh |
| D-5952 | Paralelisme | TERVALIDASI | 108 frasa unik; terkuat 4:48 ↔ 4:116 |
| D-5953 | D-48 tetap KONFLIK | KONFLIK | Tidak berubah |
| D-5954 | D-3902/D-3903 tetap TERBUKA | TERBUKA | Tidak berubah |
| D-5955 | D-4646 tidak disentuh | TERBUKA | Asbab 3:161 |
| D-5956 | Celah Mishbah 4:154–176 (D-5330) dikunci ulang | DRAF | Tidak ada di sumber lokal |
| D-5957 | Equran tidak tersedia untuk Surah 4 | TERVALIDASI | Hanya Surah 3 |
| D-5958 | Rujukan Mishbah 4:48 "[42]:34" padahal kutipan = 42:33 | TAHAN DRAF | Pola D-5891 |
| D-5959 | Rujukan Hamka 4:49 (5:18, 2:80, 2:111) | TERVALIDASI | COCOK Tanzil |
| D-5960 | Difflib autojunk=True memberi rasio palsu | TERVALIDASI | Metode kata + autojunk=False |
| D-5961 | Komentar Mishbah 4:49 terpotong di tengah kalimat | DRAF | Kelanjutan hilang dalam derau blok 50-52 |

## §7. Butir D

- **D-5892** — Teks Arab QS 4:46–50 ditulis programatis dari Tanzil; SHA-256 berkas COCOK; SHA-256 per ayat tercatat di §3.1.
- **D-5893** — Token 38/28/20/14/10 = 110; kumulatif Surah 4 = 1.195, Juz 5 = 593, total lab = 10.792 + 29 kata Fatihah.
- **D-5894** — Pemeriksaan naif: 115 token spasi − 5 tanda waqf mandiri − 0 basmalah = 110.
- **D-5895** — Codepoint rentang ini: syaddah 31, dagger-alif 9, waslah 19, maddah 8, sukun 49, U+06DF 4, fathatan 12, dammatan 0, kasratan 1, U+06E2 1, U+06E5 0, U+06E6 3, U+06E7 0, U+06ED 0, U+0654 0, tatweel 0, U+0621 3. Tidak ada codepoint baru vs Surah 2.
- **D-5896** — Tanda waqf mandiri 5 (4:46 ۚ #19; 4:47 ۚ #24; 4:48 ۚ #13; 4:49 ۚ #6; 4:50 ۖ #6); kumulatif mushaf 799; Surah 4 saja 93.
- **D-5897** — Bimas GAGAL ke-50 (API 403, 34 byte, md5 identik rentang lalu); situs 200 shell 4.999 byte; lubang 235 ayat (3:16–200 + 4:1–50). DRAF.
- **D-5898** — Saheeh (res. 20) 1.275 kar; `<sup>` 3 (4:46: 196117, 196116; 4:47: 196118).
- **D-5899** — R33 (res. 33) 1.676 kar; `<sup>` 5 (4:46: 135148–135151; 4:47: 135152).
- **D-5900** — Pra-2019 (AQC-id) 1.469 kar, tanpa `<sup>`.
- **D-5901** — Selisih R33 vs pra-2019: rasio kata 0,6410/0,7547/0,6471/0,4889/0,8824; lima selisih terjemahan dicatat di §3.5; tidak ada pembalikan makna seperti D-5560.
- **D-5902** — QC v4 jumlah kata 38/28/20/14/10 = 110, COCOK 5/5 dengan Tanzil sebelum fetch QAC; strict 3/5.
- **D-5903** — Tatweel QC ×4 (4:46 #31; 4:47 #1, #4, #23) vs Tanzil 0; 5/5 setelah strip tatweel.
- **D-5904** — AQC: strict 2/5; strip-U+06ED saja 4/5 (4:46 gagal — U+06E2 ekstra pada *musmaʿin*); strip U+06ED+U+06E2 5/5; normalisasi U+0621→U+0654 + strip 2/5 (AQC dan Tanzil SEPAKAT atas U+0621 di 4:47 #5, 4:48 #13, 4:49 #11). DRAF.
- **D-5905** — Bayna.co MATI: `bayna.co/quran/4/46` → 404, 5.418 byte. DRAF.
- **D-5906** — Batas mushaf: kelima ayat halaman 86, rukuk 68, hizb 9, rubʿ 34, juz 5; QC + AQC sepakat 5/5; tidak ada batas baru.
- **D-5907** — Transliterasi SKB 1987: 110/110 kata, 0 apostrof tersisa.
- **D-5908** — QAC `wordmorphology.jsp`: 110/110 halaman, bad=[].
- **D-5909** — Komposisi: 72 berkonten (66 TERVALIDASI + 6 DRAF) + 38 fungsi = 110.
- **D-5910** — Komposisi per ayat: 4:46 28+10; 4:47 18+10; 4:48 11+9; 4:49 8+6; 4:50 7+3.
- **D-5911** — Lokus DRAF 6, semuanya ʾ-l-h (pola D-5332, ikuti QAC tokenline). DRAF.
- **D-5912** — Tiga akar baru: ṭ-ʿ-n (*waṭaʿnan* 4:46:17, pertama, 2×), ṭ-m-s (*naṭmisa* 4:47:14, pertama, 5×), f-t-l (*fatīlan* 4:49:14, pertama, 3×). Total akar lab 605 (595 TERVALIDASI, 10 DRAF).
- **D-5913** — 51 akar berbeda, 52 lema; s-m-ʿ berlema ganda (*samiʿa*, *musmaʿ*).
- **D-5914** — ẓarf: *dūna* 4:48:10 → saksi 122 (LOC berakar d-w-n; satu-satunya *dūna* manṣūb dalam lingkup lab); *maʿakum* 4:47:10 → lokus baru saksi 22; *kayfa* 4:50:2 fungsi (A-2203). Saksi 122 menunggu putusan koordinator (lihat §4.5).
- **D-5915** — Keputusan lema §4.6 (preseden *hādū*→*hāda*, *layyan*→*layy*, *adbārihā*→*dabr*, *anfusahum*→*nafs*, *aṣḥāba*→*ṣāḥib*, *mawāḍiʿihi*→*mawḍiʿ*, *wujūhan*→*wujūh*, *khayran*→*khayr*, *dhālika*→DEM).
- **D-5916** — D-1503 TIDAK BERUBAH: 98/773 strip-۞, 97/772 keep-۞; kelima ayat grup ukuran 1.
- **D-5917** — Verifikasi §4.7: QAC 110/110; 1 mismatch fungsi-vs-akar terdokumentasi (*kayfa*); akar baru 0-hit pola eksak atas 734 berkas `.md`.
- **D-5918** — Hamka proper per segmen: 8.546/2.867/9.782/4.221/2.889.
- **D-5919** — Hamka total proper 28.305 (31.270 − 452 ekor − 148 header − 1.365 derau).
- **D-5920** — Hamka halaman ≈1243–1253 (DRAF, inferensi); tag "(pangkal ayat 51)" 0× di hamka02.txt. DRAF.
- **D-5921** — Derau Hamka 4:46 = 1.365 kar (rel 8575–9940: blok matn garbled 47–50 + pembuka komentar 4:47); segmen 50 berakhir di penanda "(51) (52) (53) (54) (55)" (1456010) karena tag "(pangkal ayat 51)" hilang; ekor 50 = 0.
- **D-5922** — Ringkasan Hamka 4:46: tahrif Taurat (Rahmatullah al-Hindi, tiga macam tahrif, tiga sikap Yahudi).
- **D-5923** — Ringkasan Hamka 4:47: seruan kepada Ahlul Kitab; "hapuskan muka" = pemuka kehilangan muka; ashab as-Sabt.
- **D-5924** — Ringkasan Hamka 4:48: tauhid sebagai pokok agama; 6 macam syirik Abul Baqa'.
- **D-5925** — Ringkasan Hamka 4:49: celaan atas yang mensucikan diri (5:18, 2:80, 2:111).
- **D-5926** — Ringkasan Hamka 4:50: memuji diri cukup sebagai dosa nyata; analogi khamr/judi.
- **D-5927** — Mishbah proper per blok: 4.297/5.422/7.442/4.253/5.013.
- **D-5928** — Mishbah total proper 26.427; terjemahan 1.654; komentar 24.773.
- **D-5929** — KELOMPOK VII (AYAT 44–57) berlanjut; KELOMPOK VIII dibuka 4:58–59.
- **D-5930** — Folio DRAF: 460/462/465/468/470 (AYAT 46/47/48/49/50-52). DRAF.
- **D-5931** — Terjemahan Mishbah: tr46 515 / tr47 342 / tr48 231 / tr49 180 / tr51 228 + tr52 158; tr50 TIDAK TERBACA di mishbah2.txt, terselamatkan di pdftotext (115 kar, "Lihatlah..."). DRAF.
- **D-5932** — Derau Mishbah: awal 100/116/73/97/134; tengah 75/9/0/0/6; header 77/117/117/39/126.
- **D-5933** — Ringkasan Mishbah 4:46: tahrif tiga bentuk; *isma' ghayra musma'*; *ra'ina*.
- **D-5934** — Ringkasan Mishbah 4:47: ancaman bersyarat; *nathmisa wujuhan* (Razi pendapat kedua paling kuat); ashab as-Sabt.
- **D-5935** — Ringkasan Mishbah 4:48: akibat perintah 4:47; syirik = pengkhianatan terbesar; syafaat; paralel 4:116.
- **D-5936** — Ringkasan Mishbah 4:49: klaim Yahudi; hadis "memenggal leher temanmu"; analogi Hitler/Nazi; komentar TERPOTONG (D-5961).
- **D-5937** — Ringkasan Mishbah 4:50-52: komentar atas 51-52 (ayat 50 tanpa komentar); jibt/thaghut; Yahudi menyesatkan musyrik Mekah.
- **D-5938** — Tahlili 6.456 kar / 920 kata; Arab 259 kar (hanya 4:48).
- **D-5939** — Ringkasan Tahlili per ayat (4:46 tahrif; 4:47 tiga tiang agama; 4:48 syirik; 4:49 asbab; 4:50 pendek).
- **D-5940** — Wajiz 2.841 kar / 397 kata; Ringkas 2.842 kar / 400 kata.
- **D-5941** — Ringkas = Wajiz verbatim 5/5; selisih semata-mata artefak spasi/tanda kutip.
- **D-5942** — F-334 = 24, TETAP (0 delapan-gram bersama Wajiz vs Mishbah, metode sensitif-tanda-baca).
- **D-5943** — Wajiz 4:46–47 memadatkan Mishbah: 14 + 3 delapan-gram bila tanda baca diabaikan (satu run 17 kata di 4:46). DRAF — observasi, bukan perubahan F-334.
- **D-5944** — Ringkasan Wajiz per ayat.
- **D-5945** — Jalalayn 3.667 kar / 556 kata; Mokhtasar 3.312 kar / 451 kata.
- **D-5946** — Qiraat: TIDAK ADA catatan qiraat pada rentang ini (grep 0 hit relevan; Hamka "dibaca" hanya ortografi Pegon).
- **D-5947** — Ringkasan Mokhtasar per ayat (4:46 *ar-ru'ūnah*; 4:47 kera; 4:48 syirik; 4:49 *fatīl*; 4:50 pendek).
- **D-5948** — D-1472 = 284/284 strong (279 + 5); kelima ayat COCOK setelah normalizer-kuat; selisih verbatim +1 "." penutup di Muntakhab tiap ayat.
- **D-5949** — Pola Shihab VARIAN LEMAH TIDAK berlanjut: "( 1)" 0×; rasio vs R33 0,96–2,48×.
- **D-5950** — E8 tetap TERBUKA: "malaikat" ×1 generik di Mishbah 48; "Jibril" ×0 di mana-mana.
- **D-5951** — Asbab: klaim formal ADA (Mishbah 50-52 kisah Ka'ab; Jalalayn 4:50 kisah Ka'ab; Tahlili 4:49 Yahudi/Nasrani memuji diri; Jalalayn 4:47 Abdullah bin Salam; Tahlili 4:47 Ka'ab al-Ahbar) — semua TAHAN DRAF; ketegangan atribusi 50-vs-51 dicatat, tidak diputuskan; D-4646 tidak disentuh.
- **D-5952** — Paralelisme: 108 frasa unik (43 dua-kata + 65 tiga-kata); terkuat 4:48 ↔ 4:116 (16 kata pertama identik).
- **D-5953** — D-48 tetap KONFLIK.
- **D-5954** — D-3902/D-3903 tetap TERBUKA.
- **D-5955** — D-4646 (asbab 3:161) tidak disentuh.
- **D-5956** — Celah Mishbah 4:154–176 (D-5330) dikunci ulang: tidak ada di sumber lokal.
- **D-5957** — Equran TIDAK TERSEDIA untuk Surah 4 (hanya Surah 3, 200 entri).
- **D-5958** — Rujukan Mishbah 4:48 "[42]:34" padahal kutipan = 42:33 — TAHAN DRAF (pola D-5891).
- **D-5959** — Rujukan Hamka 4:49 (5:18, 2:80, 2:111) TERVALIDASI dari Tanzil.
- **D-5960** — Difflib `SequenceMatcher` dengan `autojunk=True` (bawaan) memberi rasio PALSU pada teks panjang (4:46 R33 vs pra hanya 0,051 padahal kesamaan kata Jaccard 0,45); semua rasio rentang ini dihitung kata demi kata dengan `autojunk=False`.
- **D-5961** — Komentar Mishbah 4:49 TERPOTONG di tengah kalimat ("...atau tidak melalui tolok"); kelanjutan hilang dalam derau blok 50-52. DRAF.

## §8. Paralelisme

**D-1503 TIDAK BERUBAH: 98/773 strip-۞, 97/772 keep-۞; kelima ayat grup ukuran 1** (tidak ada ayat lain yang berbagi seluruh rangkaian kata dengan ayat rentang ini).

**Frasa unik rentang ini: 108** — 43 dua-kata (4:46 = 18; 4:47 = 14; 4:48 = 3; 4:49 = 4; 4:50 = 4) + 65 tiga-kata (4:46 = 28; 4:47 = 21; 4:48 = 3; 4:49 = 7; 4:50 = 6). Frasa maksimal unik 4+ = kelima ayat utuh (38/28/20/14/10 kata).

**Tautan terkuat: 4:48 ↔ 4:116** — 16 kata pertama identik (*inna l-laha lā yaghfiru an yushraka bihi wayaghfiru mā dūna dhālika liman yashāu waman yushrik bil-lahi* — 4:48:1–16 = 4:116:1–16); 15 jendela 2-kata berurutan dan 14 jendela 3-kata berurutan mencakup run itu; hanya 4:48:17–20 yang berbeda: *faqadi iftarā ithman ʿaẓīman* vs 4:116 *faqadi ḍalla ḍalālan baʿīdan*. (Catatan: *mā dūna dhālika* yang sama di 4:116:10 adalah pasangan dari saksi ẓarf 122 di §4.5 — di luar lingkup lab.)

**Tautan lintas-surah lain:**

- 4:46 ↔ 2:93 — *samiʿnā waʿaṣaynā* (2 ayat); *qālū samiʿnā* (4 ayat: 2:93, 4:46, 8:21, 21:60).
- 4:46 ↔ 2:88 — *laʿanahumu l-lahu bikufrihim* 3-kata (2 ayat); *l-lahu bikufrihim* (2 ayat).
- 4:46 ↔ 4:155 — *bikufrihim falā yu'minūna illā qalīlan* (run 5 kata; 2-kata *bikufrihim falā*, *falā yu'minūna*, *yu'minūna illā* + 3-kata *bikufrihim falā yu'minūna*, *falā yu'minūna illā*, *yu'minūna illā qalīlan* — semuanya 2 ayat).
- 4:46 ↔ 5:13/5:41 — *yuḥarrifūna l-kalima ʿan mawāḍiʿihi* 3-kata (5:13 memakai *ʿan mawāḍiʿihi* seperti 4:46; 5:41 memakai *min ba'di mawadi'ihi* — beda preposisi).
- 4:46 ↔ 2:285/5:7/24:51 — *samiʿnā wa-aṭaʿnā* (4 ayat).
- 4:47 ↔ 2:41 — *muṣaddiqan limā maʿakum* 3-kata (2 ayat).
- 4:47 ↔ 33:37 — *wakāna amru l-lahi mafʿūlan* 3-kata (2 ayat); *l-lahi mafʿūlan* (2 ayat).
- 4:47 ↔ 4:44/4:51 — *alladhīna ūtū l-kitāba* 3-kata (14 ayat, termasuk 4:44, 4:47, 4:51) — rantai pembuka "alam tara" di Surah 4 (lihat 4:49).
- 4:49 ↔ 24:21 — *balillahu yuzakkī man yashāu* (*l-lahu yuzakkī man* dan *yuzakkī man yashāu*, masing-masing 2 ayat).
- 4:49 ↔ 17:71 — *walā yuẓlamūna fatīlan* 3-kata (2 ayat).
- 4:49 ↔ 4:44/4:51/4:60/4:77 — *alam tara ilā alladhīna* (15 ayat *alam tara ilā*; 31 ayat *alam tara*) — rantai pembuka "alam tara" di Surah 4.
- 4:50 ↔ 5:103/10:60/10:69/16:116 — *yaftarūna ʿalā l-lahi l-kadhiba* 3-kata (5 ayat).
- 4:50 ↔ 25:58 — *wakafā bihi* (2 ayat).

**Hitungan umum:** 4:46 (1) *mina alladhīna* — 27 ayat; 4:47 (1) *yāayyuhā alladhīna* — 92 ayat; 4:48 (1) *inna l-laha* — 257 kemunculan / 243 ayat.

## §9. Keputusan koordinator (DIKUNCI)

- Nomor D berikutnya: **D-5962**.
- Saksi ẓarf bebas berikutnya: **123** (saksi 122 = *dūna* 4:48:10, menunggu putusan koordinator — bila ditolak, saksi bebas berikutnya kembali ke 122; lihat §4.5).
- Kumulatif: Surah 4 s.d. 4:50 = **1.195** token; Juz 5 s.d. 4:50 = **593**; total lab = **10.792 + 29 kata Fatihah**; akar lab = **605 (595 TERVALIDASI, 10 DRAF)**; D-1472 = **284/284 strong**; D-1503 tidak berubah (98/773, 97/772); F-334 = **24 tetap**; E8 **TERBUKA**; D-48 **KONFLIK**; Bimas gagal ke-**50**, lubang **235 ayat** (3:16–200 + 4:1–50); Bayna.co **MATI**.
- Serah terima ke 4:51–55: Hamka segmen 50 berakhir offset norm **1456010** di penanda "(51) (52) (53) (54) (55)" (tag "(pangkal ayat 51)" tidak ada); Mishbah AYAT 53-55 dimulai mentah **1028156**, folio DRAF **473**; **KELOMPOK VII (AYAT 44–57) berlanjut** s.d. 4:57; rukuk 68, halaman 86, hizb 9, rubʿ 34, juz 5 berlanjut.
- Pertanyaan terbuka untuk koordinator: (1) terima/tolak *dūna* 4:48:10 sebagai saksi 122; (2) apakah metrik F-334 sebaiknya memakai gram tak-sensitif-tanda-baca di rentang mendatang (D-5943); (3) perumusan tr50 Mishbah — "ADA (pdftotext)" atau "TIDAK ADA (mishbah2.txt)" (D-5931).

### §9.1 Keputusan koordinator atas pertanyaan terbuka (2026-12-02)

1. **TERIMA *dūna* 4:48:10 sebagai saksi 122 (DIKUNCI).** QAC HEAD menyebutnya secara eksplisit "location adverb" berakar d-w-n, manṣūb tanpa *min* — mengikuti preseden ʿinda saksi 75/76 (LOC berakar → saksi bernomor per-lokus). Preseden *fawqa* (LOC berkonten, bukan saksi) tidak menghalangi: *fawqa* pada lokus-lokus itu terikat konstruk (mirip nomina), sedangkan *dūna* 4:48:10 berdiri sebagai adverb murni (*mā dūna dhālika*). Akar d-w-n sudah ada di lab lewat *dūni* 2:94:11 (N majrūr sesudah *min*, berkonten, bukan saksi) — yang baru adalah status saksi untuk lokus manṣūb ini, bukan akarnya. **Saksi bebas berikutnya tetap 123.** D-5914 naik dari TERVALIDASI* menjadi TERVALIDASI.
2. **Metrik F-334 TETAP sensitif-tanda-baca (metode terkunci).** Hitungan tak-sensitif-tanda-baca (Wajiz 4:46 berbagi 14 delapan-gram, 4:47 berbagi 3 dengan Mishbah) dicatat sebagai observasi tambahan D-5943 DRAF saja. Mengubah metrik di tengah rantai akan memutus komparabilitas seri F-334 yang terkunci (18→19→20→24) dan mengharuskan hitung ulang semua rentang — perubahan metode memerlukan putusan metode tersendiri, bukan putusan koordinator rentang. **F-334 = 24 tetap.**
3. **Perumusan tr50 Mishbah DIKUNCI: "TIDAK ADA di mishbah2.txt (tersedia di pdftotext, 115 kar)".** Kesenjangan sumber primer tetap tercatat sebagai celah; saksi sekunder (pdftotext) dicatat berdampingan. Rumusan ini sudah dipakai di §1 butir (6) dossier ini — dikonfirmasi sebagai rumusan baku untuk celah semacam ini.
