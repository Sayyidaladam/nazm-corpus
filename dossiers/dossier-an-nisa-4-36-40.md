# Dossier An-Nisa' QS 4:36–40

**Rentang:** QS 4:36–40 (5 ayat) · **Tanggal kerja:** 2 Desember 2026 · **Tim dossier:** rentang 4:36–40 (lanjutan Surah 4)
**Berkas sumber:** `hidden_files/tanzil/quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — COCOK) · QAC Leeds (`wordmorphology.jsp`, 95/95 halaman) · Quran.com API v4 · Bayna.co (MATI — 404) · `hamka02.txt` · `mishbah2.txt` + `mishbah2_pdftotext.txt` · surahquran/qurano (equran TIDAK TERSEDIA untuk Surah 4)
**Nomor D rentang ini:** D-5757–D-5826 · **Nomor D berikutnya:** D-5827 · **Saksi ẓarf bebas berikutnya:** 121 (TIDAK ADA saksi baru pada rentang ini)

## §1. Pendahuluan

Dossier ini melanjutkan Surah An-Nisa' (QS 4:36–40) setelah dossier 4:31–35 DIKUNCI koordinator (D-5689–D-5756). Keadaan awal yang diwariskan: nomor D berikutnya D-5757; saksi ẓarf bebas berikutnya 121; Surah 4 s.d. 4:35 = 893 token; Juz 5 s.d. 4:35 = 291; total lab 10.490 + 29 kata Fatihah; total akar lab 593 (583 TERVALIDASI, 10 DRAF); D-1472 269/269 strong; D-1503 98/773, 97/772; E8 (ujaran malaikat 3:47 tanpa tutup) tetap TERBUKA; Bimas gagal ke-47, lubang 220 ayat (3:16–200 + 4:1–35); Bayna.co MATI (404); D-48 tetap KONFLIK; F-334 = 19; Mishbah KELOMPOK V (AYAT 29–35) berakhir 4:35, KELOMPOK VI (AYAT 36–43) DIBUKA 4:36; kelas ʾ-l-h: ikuti QAC tokenline (PN untuk bentuk telanjang), catat selisih dengan preseden "?" sebagai DRAF (pola D-5332) tanpa mengubah rentang lalu; celah Mishbah 4:154–176 tidak ada di sumber lokal (D-5330).

**Pelajaran dari rentang lalu — diterapkan di sini.** NTOK dihitung sendiri dari Tanzil secara programatis (102 token spasi − 7 tanda waqf mandiri − 0 basmalah = 95), lalu disilang dengan jumlah kata QC v4 per ayat (32/15/18/15/15 kata murni — COCOK 5/5), BARU kemudian fetch QAC `wordmorphology.jsp` per lokus (95/95, bad = []). Nomor ayat di semua URL skrip fetch diperiksa SEBELUM dijalankan (insiden D-5567); saat adaptasi, nama berkas keluaran Bimas sempat masih 4-31 dan diperbaiki ke 4-36 SEBELUM fetch — nyaris menimpa berkas rentang lalu. Adaptasi `parse-qac` sempat gagal dua kali karena `range(31,36)` tanpa spasi dan `('31',...)` tidak terganti — sudah diperbaiki sebelum fetch.

**Kekhususan rentang ini.** Ayat 36–40 adalah gugus ihsan: perintah menyembah Allah semata dan berbuat baik kepada sepuluh golongan (ibu-bapa, karib kerabat, anak yatim, orang miskin, tetangga dekat, tetangga jauh, teman sejawat, ibnu sabil, hamba sahaya) serta celaan atas sombong dan membanggakan diri (4:36); celaan atas orang bakhil yang menyuruh orang lain bakhil dan menyembunyikan karunia Allah (4:37); celaan atas orang yang berinfak karena riya' dan tidak beriman kepada Allah dan hari akhir, yang menjadikan setan sebagai teman (4:38); pertanyaan retoris — apa ruginya mereka jika beriman dan berinfak? (4:39); penegasan Allah tidak menzalimi seberat zarah pun, melipatgandakan kebajikan dan memberi pahala besar dari sisi-Nya (4:40). Ayat 4:36 terpanjang (32 token); ayat 4:37, 4:39, dan 4:40 terpendek (15 token). **ADA klaim asbab formal kali ini** (§5.8) — Mishbah 4:37 (masa turunnya ayat) dan identifikasi Jalalayn 4:37 (orang-orang Yahudi); semuanya TAHAN DRAF sampai terverifikasi dari sumber asbab primer.

**Kekhususan sumber pada rentang ini.** (1) **Halaman 85 DIBUKA 4:38; rubʿ 34 DIBUKA 4:36** (4:36–37 halaman 84, 4:38–40 halaman 85; rukuk 67, hizb 9, juz 5 berlanjut; QC + AQC sepakat 5/5). (2) **Prosedur strip AQC dua-codepoint GAGAL untuk pertama kalinya** — strip-U+06ED + U+06E2 hanya 3/5 (4:36, 4:37, 4:40) setelah lima rentang 5/5 berturut-turut; penyebabnya: AQC menulis *al-ākhir* dengan hamzah mandiri U+0621 sedangkan Tanzil dengan tatweel + U+0654 (4:38 kata #11, 4:39 kata #7); dengan normalisasi U+0621→U+0654 + strip 06ED+06E2+tatweel → 5/5 (D-5769). (3) **Pola Shihab VARIAN LEMAH** — catatan bernomor "( 1)" muncul kembali, tetapi hanya di 4:38 (×2: penanda + catatan kaki *riyā'*); rasio Shihab vs R33 1,26–2,27× (D-5814). (4) **F-334 naik 19 → 20** — 4:39 menyumbang SATU 8-gram bersama Wajiz vs Mishbah ("mereka beriman kepada Allah dan hari Kemudian dan"); 4:36–38, 4:40 = 0. (5) **Celah sumber Mishbah D-5735 TIDAK berlanjut ke rentang ini** — blok 36–40 lengkap dan berkesinambungan di sumber lokal; segmen pdftotext 449–450 yang kosong (folio 436–437) adalah kegagalan ekstraksi, bukan celah isi (D-5803). (6) **Terjemahan Mishbah 4:36–40 SEMUA ADA** (tr36 375 / tr37 228 / tr38 253 / tr39 205 / tr40 199 kar) — berbeda dari rentang lalu yang tr35-nya hilang. (7) **Derau Hamka terbesar rentang ini di segmen 4:39** — blok kutipan-maju ayat 40–42 + sampah OCR berat, 865 kar (span eksak rel 5515–6380). (8) **"Jibril" ×3 di Tahlili 4:36** (kutipan hadis Bukhari dari Ibnu Umar tentang tetangga, bukan ujaran malaikat); **"malaikat" ×1 di Mishbah 38** (qarīn generik — bisa manusia, setan, jin, bahkan malaikat); E8 tetap TERBUKA. (9) **EMPAT akar baru** — j-w-r, f-kh-r, q-r-n, th-q-l; total akar lab menjadi 597. (10) Tidak ada saksi ẓarf baru — *ladunhu* 4:40:13 adalah N berakar (l-d-n) → berkonten, BUKAN saksi; saksi bebas berikutnya tetap 121.

**Hitungan ayat surah.** Standar mushaf: An-Nisa' **176 ayat** (sudah dicatat di dossier 4:1–5; Hamka menulis "177 ayat" di muqaddimah — dicatat apa adanya, BUKAN putusan lab; pada rentang ini "177 ayat" 0× di wilayah, 1× di seluruh berkas pada offset 925117).

**Celah sumber yang diketahui.** `mishbah2.txt` BERAKHIR di tengah 4:153 — Mishbah 4:154–176 TIDAK ADA di sumber lokal (D-5330; bukan rentang ini, dicatat ulang untuk kelengkapan).

**Batas mushaf (QC + AQC sepakat 5/5):** 4:36–37 halaman **84**, 4:38–40 halaman **85**; rukuk 67, hizb 9, rubʿ **34**, juz 5 berlanjut.

Rentang 4:36–40 adalah gugus ihsan: ayat 36 memerintahkan sembahlah Allah dan janganlah kamu mempersekutukan-Nya dengan sesuatu apa pun, dan berbuat baiklah kepada kedua orang tua, karib-kerabat, anak-anak yatim, orang-orang miskin, tetangga dekat dan tetangga jauh, teman sejawat, ibnu sabil, dan hamba sahaya yang kamu miliki — sungguh, Allah tidak menyukai orang yang sombong dan membanggakan diri; ayat 37 menyatakan (yaitu) orang yang kikir, dan menyuruh orang lain berbuat kikir, dan menyembunyikan karunia yang telah diberikan Allah kepadanya — Kami telah menyediakan untuk orang-orang kafir azab yang menghinakan; ayat 38 menyatakan dan (juga) orang-orang yang menginfakkan hartanya karena riya' kepada orang lain (ingin dilihat dan dipuji), dan orang-orang yang tidak beriman kepada Allah dan kepada hari kemudian — barang siapa menjadikan setan sebagai temannya, maka (ketahuilah) dia (setan itu) adalah teman yang sangat jahat; ayat 39 bertanya dan apa (keberatan) bagi mereka jika mereka beriman kepada Allah dan hari kemudian dan menginfakkan sebagian rezeki yang telah diberikan Allah kepadanya — dan Allah Maha Mengetahui keadaan mereka; ayat 40 menegaskan sungguh, Allah tidak akan menzalimi seseorang walaupun sebesar zarah, dan jika ada kebajikan (sekecil zarah), niscaya Allah akan melipatgandakannya dan memberikan pahala yang besar dari sisi-Nya.

---

## §2. Ringkasan eksekutif

- **Token: 32/15/18/15/15 = 95 (dihitung sendiri dari Tanzil; tidak ada angka warisan).** Kumulatif: Surah 4 s.d. 4:40 = **988** (893 + 95); Juz 5 s.d. 4:40 = **386** (291 + 95); Juz 4 FINAL tetap **2.606**; total lab = **10.585 + 29 kata Fatihah** (10.490 + 95). Ayat terpanjang 4:36 (32 token); terpendek 4:37, 4:39, 4:40 (15 token). Kar per ayat 317/159/173/142/119 = 910.
- **Akar baru: 4 — j-w-r (*jār* 4:36:13), f-kh-r (*fakhūr* 4:36:32), q-r-n (*qarīn* 4:38:16), th-q-l (*mithqāl* 4:40:5)** (0-hit pola eksak `| j-w-r |`, `| f-kh-r |`, `| q-r-n |`, `| th-q-l |` atas 725 berkas `.md` di `hidden_files`). **Total akar lab menjadi 597 (587 TERVALIDASI, 10 DRAF).**
- **Komposisi: 70 berkonten (59 TERVALIDASI + 11 DRAF) + 25 fungsi = 95.** Per ayat: 4:36 — 24 (22 T + 2 D) + 8; 4:37 — 12 (10 T + 2 D) + 3; 4:38 — 13 (10 T + 3 D) + 5; 4:39 — 10 (7 T + 3 D) + 5; 4:40 — 11 (10 T + 1 D) + 4. Lokus DRAF 11: ʾ-l-h ×8 (4:36:2, 4:36:26, 4:37:9, 4:38:8, 4:39:5, 4:39:11, 4:39:13, 4:40:2), n-w-s ×2 (4:37:4, 4:38:5), sh-ṭ-n ×1 (4:38:14). **48 akar berbeda, 51 lema** (3 akar berlema ganda).
- **Ẓarf: TIDAK ADA saksi baru** — saksi bebas berikutnya tetap **121**. *ladunhu* 4:40:13 adalah N berakar (l-d-n) → berkonten, BUKAN saksi; *dhī* 4:36:14 adalah N tanpa akar (kasus pertama kelas N tanpa akar di lab Surah 4) → fungsi.
- **Batas mushaf: BARU — halaman 85 dibuka 4:38; rubʿ 34 dibuka 4:36** (QC + AQC sepakat 5/5); 4:36–37 masih halaman 84, rukuk 67, hizb 9, juz 5.
- **Bimas GAGAL ke-48** (API 403, 34 byte; shell situs 4.999 byte, md5 identik dengan rentang lalu). Lubang kini **225 ayat (3:16–200 + 4:1–40)**. Terjemahan 2019 / Latin / catatan kaki / waqf 4:36–40 TIDAK TERSEDIA — tidak diisi dari R33.
- **Bayna.co MATI untuk rentang ini** — `bayna.co/quran/4/36` mengembalikan 404 (5.418 byte); morfologi bersandar pada QAC + Quran.com API v4 saja; tidak ada klaim "Bayna sepakat" yang dapat dibuat.
- **Tafsir: Hamka 5 segmen untuk 5 ayat** (proper 37.824 kar — segmen 4:36 terpanjang 21.728 kar; derau terbesar blok kutipan-maju 40–42 di 4:39, 865 kar); **Mishbah 5 blok untuk 5 ayat** (proper 20.698 kar, komentar 19.438 kar; KELOMPOK VI (AYAT 36–43) DIBUKA di 4:36; **terjemahan ayat 36, 37, 38, 39, 40 SEMUA ADA** — tr36 375 / tr37 228 / tr38 253 / tr39 205 / tr40 199 kar).
- **Celah sumber Mishbah D-5735 TIDAK berlanjut (temuan baru, D-5803):** komentar AYAT 36–40 lengkap dan berkesinambungan di sumber lokal (txt) — tidak ada kalimat terputus di blok 36; frasa-frasa segmen pdftotext 451/452 (folio 438–439) ditemukan di txt blok 36; segmen pdftotext 449–450 yang kosong (folio 436–437) adalah kegagalan ekstraksi — ada 48 segmen kosong di seluruh berkas pdftotext, pola umum, bukan celah isi.
- **Asbab: ADA klaim formal kali ini (§5.8)** — Mishbah 4:37 ("dari segi masa turunnya ayat" — menyembunyikan pengetahuan = kecaman terhadap orang-orang Yahudi), Jalalayn 4:37 (pelaku = orang-orang Yahudi); **semua TAHAN DRAF**; D-4646 TIDAK DISENTUH.
- **F-334: NAIK 19 → 20** (4:39 = 1 — 8-gram bersama Wajiz vs Mishbah "mereka beriman kepada Allah dan hari Kemudian dan"; 4:36–38, 4:40 = 0). Ringkas = Wajiz verbatim 5/5 identik (hanya artefak spasi/tanda baca + OCR "menyuka i" di 4:36); tidak ada dump XML qurano pada rentang ini.
- **D-1472 = 274/274 strong** (269+5; kelima ayat COCOK, selisih +1 "." penutup di Muntakhab). **Pola Shihab VARIAN LEMAH (temuan DRAF):** catatan bernomor "( 1)" muncul kembali tetapi hanya di 4:38 (×2: penanda *riyā'* + catatan kaki); rasio Shihab vs R33 1,26–2,27× — 4:37 tertinggi (2,27×) karena R33-nya sangat pendek (199 kar).
- **E8 tetap TERBUKA** s.d. 4:40 ("malaikat" ×1 di Mishbah 38 — qarīn generik, bukan ujaran malaikat; "Jibril" ×3 di Tahlili 4:36 — kutipan hadis Bukhari tentang tetangga, bukan ujaran malaikat).
- **Equran TIDAK TERSEDIA untuk Surah 4** — `equran-tafsir-3.json` hanya memuat Surah 3 (200 entri); tidak ada `equran-tafsir-4.json` di lab. Tahlili hanya dari surahquran (24.003 kar; **Arab 2.707 kar** — 2.581/0/0/0/126).
- **Qiraat (DRAF, tanpa tabel varian):** Jalalayn 4:40 mencatat dua qiraat — *taku* "menurut satu qiraat dengan baris di depan sehingga merupakan tammah" dan *yuḍāʿifuhā* "menurut satu qiraat tanpa tasydid sehingga menjadi yudhaa'ifuha". Jalalayn 4:36–4:39, Mishbah, dan Hamka rentang ini tidak mencatat qiraat.
- **D-1503 TIDAK BERUBAH** (98/773 strip-۞; 97/772 keep-۞); kelima ayat grup ukuran 1. Frasa unik 98 (39 ×2-kata + 59 ×3-kata); frasa maksimal unik 4+ = 5 (kelima ayat utuh).

---

## §3. Teks dan terjemahan

### §3.1 Teks Arab (Tanzil, verbatim programatis)

| Ayat | Token | Kar | SHA-256 (Tanzil) |
|---|---|---|---|
| 4:36 | 32 | 317 | `e64eb2fd1a203d6aa05ba8b9252c380139b64fbfa05e170043a886dacdaf0932` |
| 4:37 | 15 | 159 | `98b5e7e0e3bba046071f1e06f425e6620454557e8222ccd48e39a883a2015448` |
| 4:38 | 18 | 173 | `05cfff825ce04d8f852c70a6bf63544a2c71ec5583c060952be5d9a6a97bf104` |
| 4:39 | 15 | 142 | `7e12a4e08007496da1800a4906f27b53a8144e0fcf1359eb991410902721e9ec` |
| 4:40 | 15 | 119 | `e932a3fc12b77f3bbb2cb7f8dfa2736e39e3922013e1b75243de45cb824639c5` |

SHA-256 dihitung atas teks ayat Tanzil (bukan baris penuh beserta prefix `4|36|`). Tidak ada basmalah pada rentang ini (basmalah hanya di baris 4:1).

**4:36** — ۞ وَٱعْبُدُوا۟ ٱللَّهَ وَلَا تُشْرِكُوا۟ بِهِۦ شَيْـًٔا ۖ وَبِٱلْوَٰلِدَيْنِ إِحْسَٰنًا وَبِذِى ٱلْقُرْبَىٰ وَٱلْيَتَٰمَىٰ وَٱلْمَسَٰكِينِ وَٱلْجَارِ ذِى ٱلْقُرْبَىٰ وَٱلْجَارِ ٱلْجُنُبِ وَٱلصَّاحِبِ بِٱلْجَنۢبِ وَٱبْنِ ٱلسَّبِيلِ وَمَا مَلَكَتْ أَيْمَٰنُكُمْ ۗ إِنَّ ٱللَّهَ لَا يُحِبُّ مَن كَانَ مُخْتَالًا فَخُورًا

*Transliterasi (SKB 1987):* waʿbudū llāha walā tushrikū bihi shayan wabil-wālidayni iḥsānan wabidhī lqurbā wal-yatāmā wal-masākīni wal-jāri dhī lqurbā wal-jāri ljunubi wal-ṣāḥibi bil-janbi wa-ibni lsabīli wamā malakat aymānukum inna llāha lā yuḥibbu man kāna mukhtālan fakhūran.

**4:37** — ٱلَّذِينَ يَبْخَلُونَ وَيَأْمُرُونَ ٱلنَّاسَ بِٱلْبُخْلِ وَيَكْتُمُونَ مَآ ءَاتَىٰهُمُ ٱللَّهُ مِن فَضْلِهِۦ ۗ وَأَعْتَدْنَا لِلْكَٰفِرِينَ عَذَابًا مُّهِينًا

*Transliterasi:* alladhīna yabkhalūna wayamurūna n-nāsa bil-bukhli wayaktumūna mā ātāhumu llāhu min faḍlihi wa-aʿtadnā lilkāfirīna ʿadhāban muhīnan.

**4:38** — وَٱلَّذِينَ يُنفِقُونَ أَمْوَٰلَهُمْ رِئَآءَ ٱلنَّاسِ وَلَا يُؤْمِنُونَ بِٱللَّهِ وَلَا بِٱلْيَوْمِ ٱلْـَٔاخِرِ ۗ وَمَن يَكُنِ ٱلشَّيْطَٰنُ لَهُۥ قَرِينًا فَسَآءَ قَرِينًا

*Transliterasi:* wa-alladhīna yunfiqūna amwālahum riāa n-nāsi walā yuʾminūna billāhi walā bil-yawmi lākhiri waman yakuni sh-shayṭānu lahu qarīnan fasāa qarīnan.

**4:39** — وَمَاذَا عَلَيْهِمْ لَوْ ءَامَنُوا۟ بِٱللَّهِ وَٱلْيَوْمِ ٱلْـَٔاخِرِ وَأَنفَقُوا۟ مِمَّا رَزَقَهُمُ ٱللَّهُ ۚ وَكَانَ ٱللَّهُ بِهِمْ عَلِيمًا

*Transliterasi:* wamādhā ʿalayhim law āmanū billāhi wal-yawmi lākhiri wa-anfaqū mimmā razaqahumu llāhu wakāna llāhu bihim ʿalīman.

**4:40** — إِنَّ ٱللَّهَ لَا يَظْلِمُ مِثْقَالَ ذَرَّةٍ ۖ وَإِن تَكُ حَسَنَةً يُضَٰعِفْهَا وَيُؤْتِ مِن لَّدُنْهُ أَجْرًا عَظِيمًا

*Transliterasi:* inna llāha lā yaẓlimu mithqāla dharratin wa-in taku ḥasanatan yuḍāʿifhā wayuʾti min ladunhu ajran ʿaẓīman.

**Hitungan token.** Per ayat 32/15/18/15/15 = **95**. Kumulatif: Surah 4 s.d. 4:40 = 893 + 95 = **988**; Juz 5 s.d. 4:40 = 291 + 95 = **386** (4:24–35 = 291, diverifikasi); Juz 4 FINAL tetap **2.606**; total lab = 10.490 + 95 = **10.585 + 29 kata Fatihah**. Pemeriksaan naif: 102 token spasi (4:36 = 35; 4:37 = 16; 4:38 = 19; 4:39 = 16; 4:40 = 16) − 7 tanda waqf mandiri − 0 basmalah = 95 ✓. Kar per ayat: 317/159/173/142/119 = 910.

**Hitungan codepoint rentang ini** (dari berkas Tanzil, programatis, atas baris penuh): syaddah 22, dagger-alif 13, waslah 31, maddah 3, sukun 50, U+06DF 4, fathatan 12, dammatan 0, kasratan 1, U+06E2 1, U+06E5 1, U+06E6 2, U+06E7 0, U+06ED 0, U+0654 3, tatweel 3. **Tidak ada codepoint baru** vs Surah 2. Tatweel Tanzil 3× pada rentang ini (4:36 #6 *shayan*; 4:38 #11 *l-ākhiri*; 4:39 #7 *l-ākhiri*).

**Tanda waqf mandiri rentang ini: 7** — 4:36: ۞ di awal (sebelum kata #1), ۖ sesudah kata #6, ۗ sesudah kata #24; 4:37: ۗ sesudah kata #11; 4:38: ۗ sesudah kata #11; 4:39: ۚ sesudah kata #11; 4:40: ۖ sesudah kata #6. **Kumulatif mushaf s.d. 4:40 = 791** (ۛ 4 / ۖ 240 / ۗ 213 / ۚ 291 / ۙ 6 / ۞ 32 / ۘ 5); Surah 4 saja s.d. 4:40 = 85 (ۖ 16 / ۚ 51 / ۗ 15 / ۞ 3).

**Transliterasi SKB 1987 (D-5772).** Diturunkan dari tokenline QAC dengan aturan yang sama seperti §3.1 dossier 4:21–25 (didokumentasikan di `translit-4-36-40.py`, diverifikasi 95/95 kata, tanpa apostrof QAC tersisa): apostrof QAC menandai sukun dan digugurkan, KECUALI bila sukun itu pada hamzah → ʾ (*yuʾminūna*, *wayuʾti*; preseden lab *yuʾtiyahu* 3:79:5, *yuʾminūna* 2:88:10); *bil-lahi* → *billāhi* (preseden 4:6:36, "wakafā billāhi ḥasīban"); *l-shayṭānu* → *sh-shayṭānu* (syamsiah, analogi *r-rijālu*); *l-nāsa/l-nāsi* → *n-nāsa/n-nāsi*; qamariah l- tanpa hubung (*lqurbā*, *ljunubi*, *lsabīli*, *lākhiri*); *bi* + artikel kekal berhubung (*bil-janbi*, *bil-yawmi*, *bil-bukhli*).

### §3.2 Posisi codepoint per kata (nomor lokus QAC)

| Ayat | Codepoint | Kata (lokus QAC) | Jumlah |
|---|---|---|---|
| 4:36 | waslah | #1 *wa-uʿ'budū*, #2 *l-laha*, #7 *wabil-wālidayni*, #10 *l-qur'bā*, #11 *wal-yatāmā*, #12 *wal-masākīni*, #13 *wal-jāri*, #15 *l-qur'bā*, #16 *wal-jāri*, #17 *l-junubi*, #18 *wal-ṣāḥibi*, #19 *bil-janbi*, #20 *wa-ib'ni*, #21 *l-sabīli*, #26 *l-laha* | 15 |
| 4:36 | sukun | #1 *wa-uʿ'budū*, #4 *tush'rikū*, #6 *shayan*, #7 *wabil-wālidayni* ×2, #8 *iḥ'sānan*, #10 *l-qur'bā* ×2, #11 *wal-yatāmā*, #12 *wal-masākīni*, #13 *wal-jāri*, #15 *l-qur'bā* ×2, #16 *wal-jāri*, #17 *l-junubi*, #19 *bil-janbi*, #20 *wa-ib'ni*, #23 *malakat*, #24 *aymānukum* ×2, #31 *mukh'tālan* | 21 |
| 4:36 | U+06DF | #1 *wa-uʿ'budū*, #4 *tush'rikū* | 2 |
| 4:36 | syaddah | #2 *l-laha*, #18 *wal-ṣāḥibi*, #21 *l-sabīli*, #25 *inna*, #26 *l-laha*, #28 *yuḥibbu* | 6 |
| 4:36 | U+06E6 | #5 *bihi* | 1 |
| 4:36 | fathatan | #6 *shayan*, #8 *iḥ'sānan*, #31 *mukh'tālan*, #32 *fakhūran* | 4 |
| 4:36 | U+0654 | #6 *shayan* | 1 |
| 4:36 | tatweel | #6 *shayan* | 1 |
| 4:36 | dagger-alif | #7 *wabil-wālidayni*, #8 *iḥ'sānan*, #10 *l-qur'bā*, #11 *wal-yatāmā* ×2, #12 *wal-masākīni*, #15 *l-qur'bā*, #24 *aymānukum* | 8 |
| 4:36 | U+06E2 | #19 *bil-janbi* | 1 |
| 4:37 | syaddah | #1 *alladhīna*, #4 *l-nāsa*, #9 *l-lahu*, #15 *muhīnan* | 4 |
| 4:37 | waslah | #1 *alladhīna*, #4 *l-nāsa*, #5 *bil-bukh'li*, #9 *l-lahu* | 4 |
| 4:37 | sukun | #2 *yabkhalūna*, #3 *wayamurūna*, #5 *bil-bukh'li* ×2, #6 *wayaktumūna*, #11 *faḍlihi*, #12 *wa-aʿtadnā* ×2, #13 *lil'kāfirīna* | 9 |
| 4:37 | maddah | #7 *mā* | 1 |
| 4:37 | dagger-alif | #8 *ātāhumu*, #13 *lil'kāfirīna* | 2 |
| 4:37 | U+06E6 | #11 *faḍlihi* | 1 |
| 4:37 | fathatan | #14 *ʿadhāban*, #15 *muhīnan* | 2 |
| 4:38 | syaddah | #1 *wa-alladhīna*, #5 *l-nāsi*, #8 *bil-lahi*, #14 *l-shayṭānu* | 4 |
| 4:38 | waslah | #1 *wa-alladhīna*, #5 *l-nāsi*, #8 *bil-lahi*, #10 *bil-yawmi*, #11 *l-ākhiri*, #14 *l-shayṭānu* | 6 |
| 4:38 | dagger-alif | #3 *amwālahum*, #14 *l-shayṭānu* | 2 |
| 4:38 | sukun | #3 *amwālahum* ×2, #7 *yu'minūna*, #10 *bil-yawmi* ×2, #11 *l-ākhiri*, #14 *l-shayṭānu* | 7 |
| 4:38 | maddah | #4 *riāa*, #17 *fasāa* | 2 |
| 4:38 | U+0654 | #11 *l-ākhiri* | 1 |
| 4:38 | tatweel | #11 *l-ākhiri* | 1 |
| 4:38 | U+06E5 | #15 *lahu* | 1 |
| 4:38 | fathatan | #16 *qarīnan*, #18 *qarīnan* | 2 |
| 4:39 | sukun | #2 *ʿalayhim* ×2, #3 *law*, #6 *wal-yawmi* ×2, #7 *l-ākhiri*, #14 *bihim* | 7 |
| 4:39 | U+06DF | #4 *āmanū*, #8 *wa-anfaqū* | 2 |
| 4:39 | syaddah | #5 *bil-lahi*, #9 *mimmā*, #11 *l-lahu*, #13 *l-lahu* | 4 |
| 4:39 | waslah | #5 *bil-lahi*, #6 *wal-yawmi*, #7 *l-ākhiri*, #11 *l-lahu*, #13 *l-lahu* | 5 |
| 4:39 | U+0654 | #7 *l-ākhiri* | 1 |
| 4:39 | tatweel | #7 *l-ākhiri* | 1 |
| 4:39 | fathatan | #15 *ʿalīman* | 1 |
| 4:40 | syaddah | #1 *inna*, #2 *l-laha*, #6 *dharratin*, #13 *ladun'hu* | 4 |
| 4:40 | waslah | #2 *l-laha* | 1 |
| 4:40 | sukun | #4 *yaẓlimu*, #5 *mith'qāla*, #10 *yuḍāʿif'hā*, #11 *wayu'ti*, #13 *ladun'hu*, #14 *ajran* | 6 |
| 4:40 | kasratan | #6 *dharratin* | 1 |
| 4:40 | fathatan | #9 *ḥasanatan*, #14 *ajran*, #15 *ʿaẓīman* | 3 |
| 4:40 | dagger-alif | #10 *yuḍāʿif'hā* | 1 |
| 4:36 | waqf mandiri | ۞ sebelum #1, ۖ sesudah #6, ۗ sesudah #24 | 3 |
| 4:37 | waqf mandiri | ۗ sesudah #11 | 1 |
| 4:38 | waqf mandiri | ۗ sesudah #11 | 1 |
| 4:39 | waqf mandiri | ۚ sesudah #11 | 1 |
| 4:40 | waqf mandiri | ۖ sesudah #6 | 1 |

### §3.3 Bimas (Kemenag 2019)

**Bimas GAGAL ke-48 (DRAF).** API 403, 34 byte: `{"code":403,"message":"Forbidden"}` (`bimas-4-36-webapi-verses.json`, `bimas-4-36-webapi-quran.json`); shell situs 4.999 byte (`bimas-4-36-attempt.json`, `bimas-quran-4-36-attempt.json`, `bimas-site-4-attempt-36-40.html` — ketiganya md5 `1caa43f0912bba57f94bc772dec7c13a`, **identik** dengan shell rentang lalu `bimas-4-31-attempt.json`). Terjemahan 2019 / Latin / catatan kaki / waqf 4:36–40 TIDAK TERSEDIA — tidak diisi dari R33. Lubang kini **225 ayat (3:16–200 + 4:1–40)**.

### §3.4 Saheeh (Quran.com API v4, translation 20)

Panjang teks Saheeh (karakter): 4:36 = 335; 4:37 = 179; 4:38 = 183; 4:39 = 166; 4:40 = 159. **Total 1.022 kar.** Catatan kaki `<sup>`: 1/0/0/0/0 = 1 (4:36 — `196112`).

- **4:36:** Worship Allāh and associate nothing with Him, and to parents do good, and to relatives, orphans, the needy, the near neighbor, the neighbor farther away, the companion at your side,<sup foot_note=196112>1</sup> the traveler, and those whom your right hands possess. Indeed, Allāh does not like those who are self-deluding and boastful,
- **4:37:** Who are stingy and enjoin upon [other] people stinginess and conceal what Allāh has given them of His bounty - and We have prepared for the disbelievers a humiliating punishment -
- **4:38:** And [also] those who spend of their wealth to be seen by the people and believe not in Allāh nor in the Last Day. And he to whom Satan is a companion - then evil is he as a companion.
- **4:39:** And what [harm would come] upon them if they believed in Allāh and the Last Day and spent out of what Allāh provided for them? And Allāh is ever, about them, Knowing.
- **4:40:** Indeed, Allāh does not do injustice, [even] as much as an atom's weight; while if there is a good deed, He multiplies it and gives from Himself a great reward.

### §3.5 Kemenag R33 vs pra-2019 (AlQuranCloud id.indonesian)

Panjang teks R33 (karakter): 4:36 = 403; 4:37 = 199; 4:38 = 296; 4:39 = 195; 4:40 = 224. **Total 1.317 kar.** Catatan kaki `<sup>`: 2/0/0/0/1 = 3 (4:36 — `135144`, `135145`; 4:40 — `135146`). Panjang pra-2019 (AQC-id): 355/218/270/212/196 = **1.251 kar** (tanpa `<sup>`).

**Selisih yang perlu dicatat (D-5766).** Tidak ada pembalikan makna seperti D-5560 (4:25) pada rentang ini; lima selisih terjemahan dicatat: (a) Pada 4:38, R33 menulis "menginfakkan hartanya karena riya` kepada orang lain (ingin dilihat dan dipuji)", sementara pra-2019 menulis "menafkahkan harta-harta mereka karena riya kepada manusia" — "menginfakkan" vs "menafkahkan", "hartanya" vs "harta-harta mereka", plus penjelasan kurung "(ingin dilihat dan dipuji)" yang hanya ada di R33; penutupnya pun berbeda: "dia (setan itu) adalah teman yang sangat jahat" vs "syaitan itu adalah teman yang seburuk-buruknya" ("setan" vs "syaitan"). (b) Pada 4:39, R33 menulis "Dan apa (keberatan) bagi mereka", sementara pra-2019 menulis "Apakah kemudharatannya bagi mereka" — struktur pertanyaan diubah; "menginfakkan sebagian rezeki ... kepadanya" vs "menafkahkan sebahagian rezeki ... kepada mereka". (c) Pada 4:40, R33 menulis "Sungguh, Allah tidak akan menzalimi seseorang walaupun sebesar zarah", sementara pra-2019 menulis "Sesungguhnya Allah tidak menganiaya seseorang walaupun sebesar zarrah" — "menzalimi" vs "menganiaya", "zarah" vs "zarrah"; R33 menambah kurung "(sekecil zarah)" dan menulis "melipatgandakannya" (satu kata) vs "melipat gandakannya" (dua kata). (d) Pada 4:36, R33 menulis "Dan sembahlah Allah" (dengan "Dan" pembuka) vs pra-2019 "Sembahlah Allah"; "kedua orang tua" vs "dua orang ibu-bapa"; "hamba sahaya yang kamu miliki" vs "hamba sahayamu"; "orang yang sombong dan membanggakan diri" vs "orang-orang yang sombong dan membangga-banggakan diri". (e) Pada 4:37, R33 menulis "orang yang kikir" (tunggal) vs pra-2019 "orang-orang yang kikir"; "azab yang menghinakan" vs "siksa yang menghinakan"; "Kami telah menyediakan" vs "Dan Kami telah menyediakan". Selisih lain seluruhnya stilistik (pilihan kata, tanda baca, ejaan: "sebagian" vs "sebahagian", "Sungguh" vs "Sesungguhnya").

**Teks R33 lengkap:**

- **4:36:** Dan sembahlah Allah dan janganlah kamu mempersekutukan-Nya dengan sesuatu apa pun. Dan berbuat baiklah kepada kedua orang tua, karib-kerabat, anak-anak yatim, orang-orang miskin, tetangga dekat dan tetangga jauh,<sup foot_note=135144>1</sup> teman sejawat, ibnu sabīl<sup foot_note=135145>2</sup> dan hamba sahaya yang kamu miliki. Sungguh, Allah tidak menyukai orang yang sombong dan membanggakan diri,
- **4:37:** (yaitu) orang yang kikir, dan menyuruh orang lain berbuat kikir, dan menyembunyikan karunia yang telah diberikan Allah kepadanya. Kami telah menyediakan untuk orang-orang kafir azab yang menghinakan.
- **4:38:** Dan (juga) orang-orang yang menginfakkan hartanya karena riya` kepada orang lain (ingin dilihat dan dipuji), dan orang-orang yang tidak beriman kepada Allah dan kepada hari kemudian. Barang siapa menjadikan setan sebagai temannya, maka (ketahuilah) dia (setan itu) adalah teman yang sangat jahat.
- **4:39:** Dan apa (keberatan) bagi mereka jika mereka beriman kepada Allah dan hari kemudian dan menginfakkan sebagian rezeki yang telah diberikan Allah kepadanya? Dan Allah Maha Mengetahui keadaan mereka.
- **4:40:** Sungguh, Allah tidak akan menzalimi seseorang walaupun sebesar zarah,<sup foot_note=135146>1</sup> dan jika ada kebajikan (sekecil zarah), niscaya Allah akan melipatgandakannya dan memberikan pahala yang besar dari sisi-Nya.

**Teks pra-2019 lengkap:**

- **4:36:** Sembahlah Allah dan janganlah kamu mempersekutukan-Nya dengan sesuatupun. Dan berbuat baiklah kepada dua orang ibu-bapa, karib-kerabat, anak-anak yatim, orang-orang miskin, tetangga yang dekat dan tetangga yang jauh, dan teman sejawat, ibnu sabil dan hamba sahayamu. Sesungguhnya Allah tidak menyukai orang-orang yang sombong dan membangga-banggakan diri,
- **4:37:** (yaitu) orang-orang yang kikir, dan menyuruh orang lain berbuat kikir, dan menyembunyikan karunia Allah yang telah diberikan-Nya kepada mereka. Dan Kami telah menyediakan untuk orang-orang kafir siksa yang menghinakan.
- **4:38:** Dan (juga) orang-orang yang menafkahkan harta-harta mereka karena riya kepada manusia, dan orang-orang yang tidak beriman kepada Allah dan kepada hari kemudian. Barangsiapa yang mengambil syaitan itu menjadi temannya, maka syaitan itu adalah teman yang seburuk-buruknya.
- **4:39:** Apakah kemudharatannya bagi mereka, kalau mereka beriman kepada Allah dan hari kemudian dan menafkahkan sebahagian rezeki yang telah diberikan Allah kepada mereka? Dan adalah Allah Maha Mengetahui keadaan mereka.
- **4:40:** Sesungguhnya Allah tidak menganiaya seseorang walaupun sebesar zarrah, dan jika ada kebajikan sebesar zarrah, niscaya Allah akan melipat gandakannya dan memberikan dari sisi-Nya pahala yang besar.

**Selisih R33 vs pra-2019 per ayat (difflib, kata demi kata, teks mentah termasuk `<sup>`):** 4:36 (rasio 0,674) — "Dan sembahlah" vs "Sembahlah"; "dengan sesuatu apa pun" vs "dengan sesuatupun"; "kedua orang tua" vs "dua orang ibu-bapa"; "tetangga dekat dan tetangga jauh" vs "tetangga yang dekat dan tetangga yang jauh"; "hamba sahaya yang kamu miliki" vs "hamba sahayamu"; "orang yang sombong dan membanggakan diri" vs "orang-orang yang sombong dan membangga-banggakan diri"; 4:37 (rasio 0,786) — "orang yang kikir" vs "orang-orang yang kikir"; "karunia yang telah diberikan Allah kepadanya" vs "karunia Allah yang telah diberikan-Nya kepada mereka"; "azab" vs "siksa"; "Kami telah menyediakan" vs "Dan Kami telah menyediakan"; 4:38 (rasio 0,564) — "**menginfakkan hartanya**" vs "**menafkahkan harta-harta mereka**"; "riya`" vs "riya"; "kepada orang lain (ingin dilihat dan dipuji)" vs "kepada manusia"; "**Barang siapa menjadikan setan sebagai**" vs "**Barangsiapa yang mengambil syaitan itu menjadi**"; "(ketahuilah) dia (setan itu)" vs "syaitan itu"; "**sangat jahat**" vs "**seburuk-buruknya**"; 4:39 (rasio 0,702) — "**Dan apa (keberatan)**" vs "**Apakah kemudharatannya**"; "mereka jika" vs "mereka, kalau"; "**menginfakkan sebagian**" vs "**menafkahkan sebahagian**"; "kepadanya?" vs "kepada mereka?"; "Dan Allah" vs "Dan adalah Allah"; 4:40 (rasio 0,604) — "**Sungguh**" vs "**Sesungguhnya**"; "**menzalimi**" vs "**menganiaya**"; "zarah" vs "zarrah"; "**melipatgandakannya**" vs "**melipat gandakannya**"; "memberikan pahala yang besar dari sisi-Nya" vs "memberikan dari sisi-Nya pahala yang besar".

### §3.6 Quran.com v4 / AlQuranCloud / Bayna.co / batas mushaf

**QC v4 — jumlah kata.** QC `text_uthmani` per ayat: 32/15/18/15/15 kata murni = **95** — COCOK 5/5 dengan hitungan Tanzil (sebelum fetch QAC). Kata per ayat 4:36–4:40: 32, 15, 18, 15, 15.

**QC v4 — strict vs strip.** `text_uthmani` ketat: **1/5** (hanya 4:39 COCOK; 4:36, 4:37, 4:38, 4:40 berbeda hanya karena tatweel); **5/5 setelah strip tatweel** (U+0640). Total tatweel QC: **9** (4:36 = 5; 4:37 = 1; 4:38 = 2; 4:39 = 1; 4:40 = 1) vs Tanzil: **3**. Posisi tatweel QC: 4:36 #6 *shayan*, #8 *iḥsānan*, #11 *wal-yatāmā*, #12 *wal-masākīni*, #24 *aymānukum*; 4:37 #13 *lil-kāfirīna*; 4:38 #11 *l-ākhiri*, #14 *l-shayṭānu*; 4:39 #7 *l-ākhiri*; 4:40 #10 *yuḍāʿifhā*. (Pola lama: tatweel QC hanya pada kata ber-alif panjang/dagger-alif; pada rentang ini kesembilan tatweel QC duduk pada kata ber-dagger-alif, dan tatweel Tanzil 3× duduk pada kata yang sama dengan tatweel QC.)

**AQC — strict vs strip.** Strict: **0/5.** U+06ED total **9** (3/2/2/0/2); U+06E2 AQC **2** (1/0/0/0/1) vs Tanzil **1** (hanya 4:36); U+06E6 2 = 2; tatweel AQC 1 vs Tanzil 3. **Strip-U+06ED saja: 2/5 (hanya 4:36 dan 4:37 lolos; 4:38, 4:39, 4:40 GAGAL).** **Strip-U+06ED + U+06E2: 3/5 (4:36, 4:37, 4:40).** Strip + tatweel pun tetap 3/5. **Ini KEGAGALAN PERTAMA prosedur strip dua-codepoint setelah lima rentang 5/5 berturut-turut (D-5769).** Penyebabnya terverifikasi di level codepoint: AQC menulis *al-ākhir* sebagai ٱلْءَاخِرِ (hamzah mandiri **U+0621**) sedangkan Tanzil ٱلْـَٔاخِرِ (tatweel U+0640 + **U+0654** hamzah-di-atas) — pada 4:38 kata #11 dan 4:39 kata #7 (AQC juga tanpa tatweel di situ). Dengan normalisasi U+0621→U+0654 + strip 06ED+06E2+tatweel → **5/5**. 4:40: strip-06ED saja GAGAL (karena U+06E2 ×1 di AQC: *dharrah* — AQC menulis ذَرَّةٍۢ dengan ۢ U+06E2, Tanzil tanpa), strip keduanya LULUS.

**Bayna.co MATI (DRAF).** `bayna.co/quran/4/36` → 404, 5.418 byte (`bayna-4-36-40.html`). Tidak ada verifikasi Bayna; morfologi bersandar pada QAC + Quran.com API v4 saja.

**Batas mushaf (QC + AQC sepakat 5/5).** 4:36–37 halaman **84**, **halaman 85 DIBUKA 4:38**; **rubʿ 34 DIBUKA 4:36** (rukuk 67, hizb 9, juz 5 berlanjut). Catatan: `hizbQuarter` AQC adalah nomor rubʿ 1–240, BUKAN nomor hizb 1–60 — perbandingan `rub_el_hizb_number` QC dengan `hizbQuarter` AQC (COCOK 5/5).

---

## §4. Morfologi (QAC Leeds)

### §4.1 Tabel 95 lokus (penomoran kata QAC; lema mengikuti bentuk kata yang tertera, preseden D-4419)

| Lokus | Kata | Lema | Akar | Kelas | Status |
|---|---|---|---|---|---|
| 4:36:1 | wa-uʿ'budū | ʿabada | ʿ-b-d | CONJ | TERVALIDASI |
| 4:36:2 | l-laha | Allāh | ʾ-l-h | PN | DRAF |
| 4:36:3 | walā | — | — | CONJ | fungsi |
| 4:36:4 | tush'rikū | ashraka | sh-r-k | V | TERVALIDASI |
| 4:36:5 | bihi | — | — | P | fungsi |
| 4:36:6 | shayan | shayʾ | sh-y-ʾ | N | TERVALIDASI |
| 4:36:7 | wabil-wālidayni | wālidān | w-l-d | CONJ | TERVALIDASI |
| 4:36:8 | iḥ'sānan | iḥsān | ḥ-s-n | N | TERVALIDASI |
| 4:36:9 | wabidhī | — | — | CONJ | fungsi |
| 4:36:10 | l-qur'bā | qurbā | q-r-b | N | TERVALIDASI |
| 4:36:11 | wal-yatāmā | yatāmā | y-t-m | CONJ | TERVALIDASI |
| 4:36:12 | wal-masākīni | masākīn | s-k-n | CONJ | TERVALIDASI |
| 4:36:13 | wal-jāri | jār | j-w-r | CONJ | TERVALIDASI |
| 4:36:14 | dhī | — | — | N | fungsi |
| 4:36:15 | l-qur'bā | qurbā | q-r-b | N | TERVALIDASI |
| 4:36:16 | wal-jāri | jār | j-w-r | CONJ | TERVALIDASI |
| 4:36:17 | l-junubi | junub | j-n-b | ADJ | TERVALIDASI |
| 4:36:18 | wal-ṣāḥibi | ṣāḥib | ṣ-ḥ-b | CONJ | TERVALIDASI |
| 4:36:19 | bil-janbi | janb | j-n-b | P | TERVALIDASI |
| 4:36:20 | wa-ib'ni | ibn | b-n-y | CONJ | TERVALIDASI |
| 4:36:21 | l-sabīli | sabīl | s-b-l | N | TERVALIDASI |
| 4:36:22 | wamā | — | — | CONJ | fungsi |
| 4:36:23 | malakat | malaka | m-l-k | V | TERVALIDASI |
| 4:36:24 | aymānukum | aymān | y-m-n | N | TERVALIDASI |
| 4:36:25 | inna | — | — | ACC | fungsi |
| 4:36:26 | l-laha | Allāh | ʾ-l-h | PN | DRAF |
| 4:36:27 | lā | — | — | NEG | fungsi |
| 4:36:28 | yuḥibbu | aḥabba | ḥ-b-b | V | TERVALIDASI |
| 4:36:29 | man | — | — | REL | fungsi |
| 4:36:30 | kāna | kāna | k-w-n | V | TERVALIDASI |
| 4:36:31 | mukh'tālan | mukhtāl | kh-y-l | N | TERVALIDASI |
| 4:36:32 | fakhūran | fakhūr | f-kh-r | ADJ | TERVALIDASI |
| 4:37:1 | alladhīna | — | — | REL | fungsi |
| 4:37:2 | yabkhalūna | bakhila | b-kh-l | V | TERVALIDASI |
| 4:37:3 | wayamurūna | amara | ʾ-m-r | CONJ | TERVALIDASI |
| 4:37:4 | l-nāsa | nās | n-w-s | N | DRAF |
| 4:37:5 | bil-bukh'li | bukhl | b-kh-l | P | TERVALIDASI |
| 4:37:6 | wayaktumūna | katama | k-t-m | CONJ | TERVALIDASI |
| 4:37:7 | mā | — | — | REL | fungsi |
| 4:37:8 | ātāhumu | ātā | ʾ-t-y | V | TERVALIDASI |
| 4:37:9 | l-lahu | Allāh | ʾ-l-h | PN | DRAF |
| 4:37:10 | min | — | — | P | fungsi |
| 4:37:11 | faḍlihi | faḍl | f-ḍ-l | N | TERVALIDASI |
| 4:37:12 | wa-aʿtadnā | aʿadda | ʿ-t-d | REM | TERVALIDASI |
| 4:37:13 | lil'kāfirīna | kāfirīn | k-f-r | P | TERVALIDASI |
| 4:37:14 | ʿadhāban | ʿadhāb | ʿ-dh-b | N | TERVALIDASI |
| 4:37:15 | muhīnan | muhīn | h-w-n | ADJ | TERVALIDASI |
| 4:38:1 | wa-alladhīna | — | — | CONJ | fungsi |
| 4:38:2 | yunfiqūna | anfaqa | n-f-q | V | TERVALIDASI |
| 4:38:3 | amwālahum | amwāl | m-w-l | N | TERVALIDASI |
| 4:38:4 | riāa | riāʾ | r-ʾ-y | N | TERVALIDASI |
| 4:38:5 | l-nāsi | nās | n-w-s | N | DRAF |
| 4:38:6 | walā | — | — | CONJ | fungsi |
| 4:38:7 | yu'minūna | āmana | ʾ-m-n | V | TERVALIDASI |
| 4:38:8 | bil-lahi | Allāh | ʾ-l-h | P | DRAF |
| 4:38:9 | walā | — | — | CONJ | fungsi |
| 4:38:10 | bil-yawmi | yawm | y-w-m | P | TERVALIDASI |
| 4:38:11 | l-ākhiri | ākhir | ʾ-kh-r | ADJ | TERVALIDASI |
| 4:38:12 | waman | — | — | REM | fungsi |
| 4:38:13 | yakuni | kāna | k-w-n | V | TERVALIDASI |
| 4:38:14 | l-shayṭānu | shayṭān | sh-ṭ-n | PN | DRAF |
| 4:38:15 | lahu | — | — | P | fungsi |
| 4:38:16 | qarīnan | qarīn | q-r-n | N | TERVALIDASI |
| 4:38:17 | fasāa | sāa | s-w-ʾ | RSLT | TERVALIDASI |
| 4:38:18 | qarīnan | qarīn | q-r-n | N | TERVALIDASI |
| 4:39:1 | wamādhā | — | — | REM | fungsi |
| 4:39:2 | ʿalayhim | — | — | P | fungsi |
| 4:39:3 | law | — | — | COND | fungsi |
| 4:39:4 | āmanū | āmana | ʾ-m-n | V | TERVALIDASI |
| 4:39:5 | bil-lahi | Allāh | ʾ-l-h | P | DRAF |
| 4:39:6 | wal-yawmi | yawm | y-w-m | CONJ | TERVALIDASI |
| 4:39:7 | l-ākhiri | ākhir | ʾ-kh-r | ADJ | TERVALIDASI |
| 4:39:8 | wa-anfaqū | anfaqa | n-f-q | CONJ | TERVALIDASI |
| 4:39:9 | mimmā | — | — | P | fungsi |
| 4:39:10 | razaqahumu | razaqa | r-z-q | V | TERVALIDASI |
| 4:39:11 | l-lahu | Allāh | ʾ-l-h | PN | DRAF |
| 4:39:12 | wakāna | kāna | k-w-n | REM | TERVALIDASI |
| 4:39:13 | l-lahu | Allāh | ʾ-l-h | PN | DRAF |
| 4:39:14 | bihim | — | — | P | fungsi |
| 4:39:15 | ʿalīman | ʿalīm | ʿ-l-m | N | TERVALIDASI |
| 4:40:1 | inna | — | — | ACC | fungsi |
| 4:40:2 | l-laha | Allāh | ʾ-l-h | PN | DRAF |
| 4:40:3 | lā | — | — | NEG | fungsi |
| 4:40:4 | yaẓlimu | ẓalama | ẓ-l-m | V | TERVALIDASI |
| 4:40:5 | mith'qāla | mithqāl | th-q-l | N | TERVALIDASI |
| 4:40:6 | dharratin | dharrah | dh-r-r | N | TERVALIDASI |
| 4:40:7 | wa-in | — | — | REM | fungsi |
| 4:40:8 | taku | kāna | k-w-n | V | TERVALIDASI |
| 4:40:9 | ḥasanatan | ḥasanah | ḥ-s-n | N | TERVALIDASI |
| 4:40:10 | yuḍāʿif'hā | ḍāʿafa | ḍ-ʿ-f | V | TERVALIDASI |
| 4:40:11 | wayu'ti | ātā | ʾ-t-y | CONJ | TERVALIDASI |
| 4:40:12 | min | — | — | P | fungsi |
| 4:40:13 | ladun'hu | ladun | l-d-n | N | TERVALIDASI |
| 4:40:14 | ajran | ajr | ʾ-j-r | N | TERVALIDASI |
| 4:40:15 | ʿaẓīman | ʿaẓīm | ʿ-ẓ-m | ADJ | TERVALIDASI |

### §4.2 Komposisi

**70 berkonten (59 TERVALIDASI + 11 DRAF) + 25 fungsi = 95.** Per ayat: 4:36 — 24 (22 T + 2 D) + 8; 4:37 — 12 (10 T + 2 D) + 3; 4:38 — 13 (10 T + 3 D) + 5; 4:39 — 10 (7 T + 3 D) + 5; 4:40 — 11 (10 T + 1 D) + 4. Lokus DRAF 11: ʾ-l-h ×8 (4:36:2 *l-laha* PN; 4:36:26 *l-laha* PN; 4:37:9 *l-lahu* PN; 4:38:8 *bil-lahi* P; 4:39:5 *bil-lahi* P; 4:39:11 *l-lahu* PN; 4:39:13 *l-lahu* PN; 4:40:2 *l-laha* PN — semua mengikuti QAC tokenline, pola D-5332); n-w-s ×2 (4:37:4 *l-nāsa* N; 4:38:5 *l-nāsi* N — preseden DRAF 4:1:2 dan Baqarah D-06); sh-ṭ-n ×1 (4:38:14 *l-shayṭānu* PN — preseden DRAF Baqarah D-06 + dossier 2:167–171, masuk daftar DRAF kumulatif lab). Semua mengikuti QAC tokenline; selisih dengan preseden dicatat sebagai DRAF untuk putusan penyelarasan di masa depan; angka rentang ini tidak diubah.

**48 akar berbeda, 51 lema.** Tiga akar berlema ganda: ḥ-s-n (*iḥsān*, *ḥasanah*), j-n-b (*janb*, *junub*), b-kh-l (*bakhila*, *bukhl*).

### §4.3 Akar baru (4)

**EMPAT akar baru — j-w-r, f-kh-r, q-r-n, th-q-l** — 0-hit pola eksak `| j-w-r |`, `| f-kh-r |`, `| q-r-n |`, `| th-q-l |` atas seluruh berkas `.md` di `hidden_files` (725 berkas, tidak termasuk berkas kerja rentang ini):

- **j-w-r** — *wal-jāri* 4:36:13 dan 4:36:16, lema *jār* (CONJ). Kata *jār* ini adalah kemunculan PERTAMA akar j-w-r di mushaf menurut urutan mushaf; bentuk *wal-jāri* hanya muncul di 4:36 (×2); bentuk *jār* telanjang hanya muncul di 8:48.
- **f-kh-r** — *fakhūran* 4:36:32, lema *fakhūr* (ADJ). Kata *fakhūran* hanya muncul SATU kali di seluruh mushaf — 4:36:32 (hapaks); akar f-kh-r adalah kemunculan pertama di mushaf pada ayat ini.
- **q-r-n** — *qarīnan* 4:38:16 dan 4:38:18, lema *qarīn* (N). Kata *qarīnan* hanya muncul di 4:38 (×2) di seluruh mushaf; akar q-r-n adalah kemunculan pertama di mushaf pada ayat ini.
- **th-q-l** — *mithqāla* 4:40:5, lema *mithqāl* (N). Kata *mithqāl* muncul 8× di seluruh mushaf, dan 4:40:5 adalah kemunculan PERTAMA-nya menurut urutan mushaf; bentuk *mukhtālan* 4:36:31 hanya muncul di 4:36.

**Total akar lab menjadi 597 (587 TERVALIDASI, 10 DRAF).** Akar-akar kecil yang sudah ada di lab, diverifikasi sebagai entri asli lab (untuk §4.3 rentang ini): kh-y-l 2 hit, l-d-n 4 hit, ʿ-t-d 7 hit, h-w-n 8 hit.

### §4.4 Daftar akar (48 akar berbeda; hitungan lokus rentang ini)

| Akar | Lokus | Lema |
|---|---|---|
| ʾ-l-h | 8 | Allāh |
| k-w-n | 4 | kāna |
| b-kh-l | 2 | bakhila, bukhl |
| j-n-b | 2 | janb, junub |
| j-w-r | 2 | jār |
| n-f-q | 2 | anfaqa |
| n-w-s | 2 | nās |
| q-r-b | 2 | qurbā |
| q-r-n | 2 | qarīn |
| y-w-m | 2 | yawm |
| ʾ-kh-r | 2 | ākhir |
| ʾ-m-n | 2 | āmana |
| ʾ-t-y | 2 | ātā |
| ḥ-s-n | 2 | iḥsān, ḥasanah |
| b-n-y | 1 | ibn |
| dh-r-r | 1 | dharrah |
| f-kh-r | 1 | fakhūr |
| f-ḍ-l | 1 | faḍl |
| h-w-n | 1 | muhīn |
| k-f-r | 1 | kāfirīn |
| k-t-m | 1 | katama |
| kh-y-l | 1 | mukhtāl |
| l-d-n | 1 | ladun |
| m-l-k | 1 | malaka |
| m-w-l | 1 | amwāl |
| r-z-q | 1 | razaqa |
| r-ʾ-y | 1 | riāʾ |
| s-b-l | 1 | sabīl |
| s-k-n | 1 | masākīn |
| s-w-ʾ | 1 | sāa |
| sh-r-k | 1 | ashraka |
| sh-y-ʾ | 1 | shayʾ |
| sh-ṭ-n | 1 | shayṭān |
| th-q-l | 1 | mithqāl |
| w-l-d | 1 | wālidān |
| y-m-n | 1 | aymān |
| y-t-m | 1 | yatāmā |
| ʾ-j-r | 1 | ajr |
| ʾ-m-r | 1 | amara |
| ʿ-b-d | 1 | ʿabada |
| ʿ-dh-b | 1 | ʿadhāb |
| ʿ-l-m | 1 | ʿalīm |
| ʿ-t-d | 1 | aʿadda |
| ʿ-ẓ-m | 1 | ʿaẓīm |
| ḍ-ʿ-f | 1 | ḍāʿafa |
| ḥ-b-b | 1 | aḥabba |
| ṣ-ḥ-b | 1 | ṣāḥib |
| ẓ-l-m | 1 | ẓalama |

### §4.5 Ẓarf — tidak ada saksi baru

**TIDAK ADA saksi baru pada rentang ini. Saksi bebas berikutnya tetap 121.** *ladunhu* 4:40:13 adalah N dengan akar QAC (l-d-n) → berkonten, BUKAN saksi. *dhī* 4:36:14 adalah N tanpa akar QAC → fungsi (kasus pertama kelas N tanpa akar di lab Surah 4); *wabidhī* 4:36:9 adalah CONJ tanpa akar → fungsi. Tidak ada lokus *idh*/*wa-idh* — D-1509 tidak terpicu. Tidak ada lokus kelas T tanpa akar pada rentang ini.

### §4.6 Catatan lema

- *jār* 4:36:13, 4:36:16 — akar baru j-w-r; lema mengikuti bentuk kata yang tertera (CONJ, preseden D-4419).
- *fakhūr* 4:36:32 — akar baru f-kh-r; bentuk *fakhūran* hapaks di mushaf.
- *qarīn* 4:38:16, 4:38:18 — akar baru q-r-n; bentuk *qarīnan* hanya di 4:38 (×2).
- *mithqāl* 4:40:5 — akar baru th-q-l; kemunculan pertama *mithqāl* di mushaf (8× total).
- *iḥsān* 4:36:8 / *ḥasanah* 4:40:9 — akar berlema ganda pertama rentang ini (maṣdar bentuk IV vs nomina dari akar ḥ-s-n yang sama).
- *janb* 4:36:19 / *junub* 4:36:17 — akar berlema ganda kedua rentang ini (nomina vs adjektiva dari akar j-n-b yang sama; *l-junubi* = "yang jauh" sebagai ADJ).
- *bakhila* 4:37:2 / *bukhl* 4:37:5 — akar berlema ganda ketiga rentang ini (verba vs maṣdar dari akar b-kh-l yang sama).
- *dhī* 4:36:9 (CONJ) dan 4:36:14 (N) — satu bentuk kata, dua kelas QAC dalam satu ayat; keduanya tanpa akar → fungsi; kasus pertama kelas N tanpa akar di lab Surah 4.
- *l-shayṭānu* 4:38:14 — sh-ṭ-n DRAF (PN); *l-nāsa* 4:37:4 dan *l-nāsi* 4:38:5 — n-w-s DRAF (N).
- *ladunhu* 4:40:13 — l-d-n berakar → N berkonten, BUKAN saksi ẓarf (lihat §4.5).
- *wa-uʿbudū* 4:36:1 — CONJ (kelas mengikuti segmen pertama QAC); *walā* 4:36:3 — CONJ (berbeda dari 4:32:1 REM — QAC sendiri berbeda; ikuti tokenline).
- *l-ākhiri* 4:38:11 dan 4:39:7 — ADJ (bukan N) mengikuti QAC tokenline.
- *fasāa* 4:38:17 — RSLT; *wa-aʿtadnā* 4:37:12 — REM; *lil'kāfirīna* 4:37:13 — P; *yuḍāʿifhā* 4:40:10 — V; *yuḥibbu* 4:36:28 — V.
- *l-lahu* / *l-laha* / *bil-lahi* — lihat §4.2 (kelas ʾ-l-h, pola D-5332).

### §4.7 Verifikasi

- QAC `wordmorphology.jsp`: **95/95** halaman terambil, bad = [].
- Mismatch fungsi-vs-akar: **[]** (0).
- Komposisi dihitung programatis atas `morph-rows-4-36-40.json` (95 baris; berkonten = berakar, mengikuti konvensi dossier 3:196–200) dan disamakan urutan tabel §4.1 dengan JSON; verifikasi fungsi-vs-akar: 0 mismatch.
- Verifikasi akar baru: pola eksak `| j-w-r |`, `| f-kh-r |`, `| q-r-n |`, `| th-q-l |` atas 725 berkas `.md` di `hidden_files` (tidak termasuk berkas kerja rentang ini) — keempatnya 0 hit.
- Verifikasi kemunculan pertama/terakhir dari Tanzil ternormalisasi: *fakhūran* hapaks (hanya 4:36); *qarīnan* hanya 4:38 (×2); *mithqāl* 8×, pertama 4:40; *mukhtālan* hanya 4:36; *wal-jāri* hanya 4:36 (×2), *jār* telanjang hanya 8:48.
- Token: 32/15/18/15/15 = 95 (Tanzil programatis; QC v4 kata murni COCOK 5/5 sebelum fetch QAC).

---

## §5. Tafsir

### §5.1 Tafsir Al-Azhar (Hamka) — 5 segmen untuk 5 ayat (37.824 kar)

Metode ukur: norm − ekor − header − derau = proper. Ekor diukur dari header/footer berikutnya (atau ujung wilayah bila tidak ada); header diukur dari penanda "Tafsir Al-Azhar (Juzu'5)" sampai sebelum teks utama; derau = teks lain (blok kutipan-maju ayat lain, fragmen sampah OCR) yang tidak termasuk komentar ayat ini. Segmen Hamka untuk rentang ini mengikuti preseden batas dossier 4:21–25 (tanda "(pangkal ayat N)" di awal segmen; tag "(pangkal ayat 36)" duduk tepat di ujung segmen 4:35, offset norm 1343355).

**Batas segmen dan tag.** Tag "(pangkal ayat 36)" 1× di wilayah / 2× di seluruh berkas (offset norm 1343355); "(pangkal ayat 37)" 1×/2×; "(pangkal ayat 38)" 1×/2×; "(pangkal ayat 39)" **0× di wilayah** / 1× di seluruh berkas (di wilayah QS 3) — segmen 38 berakhir sesudah penutup kutipan "(ayat 39)." (1372457+11 = 1372468); "(pangkal ayat 40)" 1×/2×; "(pangkal ayat 41)" **0× di wilayah** / 1× di seluruh berkas (di wilayah QS 3) — segmen 40 berakhir sesudah penutup kutipan "(ayat 41)." (1382908+11 = 1382919). Kutipan penutup "(ayat N).": "(ayat 39)" 1×, "(ayat 41)" 1×, lainnya 0× di wilayah. "901 Tafsir Al-Azhar" 0 di seluruh berkas; "177 ayat" 0× di wilayah, 1× di seluruh berkas (muqaddimah, offset 925117).

| Ayat | Offset (norm) | Norm | Ekor | Header | Derau | Proper |
|---|---|---|---|---|---|---|
| 4:36 | 1343374–1365291 | 21.917 | 73 | 116 | 0 | **21.728** |
| 4:37 | 1365310–1369599 | 4.289 | 83 | 32 | 0 | **4.174** |
| 4:38 | 1369618–1372468 | 2.850 | 228 | 0 | 0 | **2.622** |
| 4:39 | 1372468–1379318 | 6.850 | 71 | 29 | 865 | **5.885** |
| 4:40 | 1379337–1382919 | 3.582 | 167 | 0 | 0 | **3.415** |
| **Total** | | | | | | **37.824** |

Halaman ≈1211–1223 (DRAF — inferensi dari header; header "Surat An-Nisa' (Ayat 36) 1211" s.d. "Surat An-Nisa' (Ayat 40-41) 1223"; segmen 4:40 tanpa header).

**Derau.** Segmen 4:39 mengandung derau 865 kar: blok kutipan-maju ayat 40–42 + sampah OCR berat, dari "3»." s.d. "perkataanpun." (span eksak rel 5515–6380 dalam segmen norm 4:39); header "Surat An-Nisa' (Ayat 40-41) 1223" duduk DI DALAM span derau → dihitung dalam derau, tidak ganda (header segmen 39 = 29 saja — situasi baru; pada 4:35 tidak ada header di dalam span derau). Segmen 4:36–4:38 dan 4:40 derau 0; artefak OCR kecil tersebar tidak diukur sebagai derau (preseden 4:27).

**Matn Arab rusak OCR (D-5823).** Di segmen 4:36, matn dua hadis rusak parah secara OCR (hadis Abu Zar tentang hamba sahaya dan hadis wasiat terakhir Nabi "Sembahyang dan hambasahaya kamu!") — dicatat apa adanya; TIDAK dikutip sebagai teks Hamka (pola D-5621/D-5688). Isi hadisnya tertolong oleh terjemahan Indonesia Hamka yang mengikutinya.

**Rujukan yang perlu dicek (D-5824).** Hamka 4:36 merujuk "Surat 13 ar-Ra'ad, ayat 38" untuk ayat tentang tenteramnya hati dengan mengingat Allah — ayat tersebut ialah 13:28; kemungkinan salah ketik/OCR, TAHAN DRAF (perlu cek cetak).

**Ringkasan Hamka (kata-kata sendiri, dari pembacaan segmen).**

- **4:36 — "Dan sembahlah Allah..." (21.728 kar — segmen terpanjang).** Ibadah = kesadaran bahwa engkau 'abdun dan Allah ma'budmu; kalau disadari, segala gerak-gerik hidup jelas tujuannya (ridha Allah) dan segala perbuatan baik — berdagang, bersawah, membelanjai isteri, mendidik anak, menjaga kesihatan — menjadi ibadah; zikir menimbulkan thuma'ninah (ketenteraman hati). Beribadat kepada Tuhan berarti tidak lagi memakan harta anak yatim, membagi waris dengan curang, zalim kepada isteri, nusyuz, atau syiqaq. Syirik = memecah belah tujuan jiwa: tawassul meminta Tuan Guru menjadi perantara (lebih syirik lagi setelah Tuan Guru mati, meminta berkat ke kuburannya), animisme nenek-moyang (mengasapi keris pusaka dengan kemenyan tiap malam Jum'at, "dimandikan" ke sungai tiap Arba'a akhir bulan Shafar), anak pembawa untung/sial (nama anak ditukar!). Kisah Adi bin Hatim (pemuka Nasrani masuk Islam): Rasulullah menerangkan Ahli Kitab mengambil pendeta sebagai Tuhan — bukan menyembah pendeta, melainkan menganggap keputusan pendeta sama kuatnya dengan keputusan Tuhan. Tauhid = hubungan langsung dengan Allah → peraturan yang diturunkan Allah terasa ringan, tidak ada pokrol-pokrolan/helah. Lalu pertalian "ke bawah": ibu-bapa (kedua sesudah taat kepada Allah; jasa tak terbayar uang; doa anak shalih = "pensiun" di alam Barzakh); karib/Ulul-Arham (silaturahmi turun-temurun — di zaman urbanisasi kenalkan anak pada mamak, paman, andung, uncu; "robek-robek bulu ayam, robek buat bertaut lagi"); yatim & miskin (beban keluarga dekat; anak tiri = mahram; Nabi Muhammad pelopor anak yatim terbesar; miskin yang tahu harga diri); tetangga dekat & jauh (seagama vs berlainan agama — sama dihormati; hadis Bukhari-Muslim dari Abu Syuraih; Nabi menyembelih kambing lalu menyuruh hantar daging ke tetangga Yahudi — riwayat Bukhari dari Ibnu Umar); sahabat di samping (bukan isteri — teman sejawat/relasi; hadis menyambung persahabatan ayah; Ghazali, Ihya'); ibnu sabil (musafir menuntut ilmu; juga tetamu — hadis memuliakan tetamu; Rasyid Ridha di al-Manar: anak gelandangan "Kwayongen" termasuk; badan-badan sosial Kristen dipuji); hamba sahaya (cita-cita tertinggi memerdekakan; wasiat terakhir Nabi; hadis Abu Zar — beri makan/pakaian seperti yang biasa kamu pakai; Anas bin Malik 8 tahun jadi khadam tanpa pernah disinggung perasaan; kini: pembantu rumah tangga, bujang, kacung, koki, babu). Penutup: mukhtāl = sombong sikap ("Bumi serasa dilangkahi, langit serasa dipersunting"), fakhūr = sombong kata (membanggakan keturunan, kabilah, suku). Hadis Tsabit bin Qais (at-Thabrani, Ibnu Mardawaihi): takabbur bukan karena kendaraan/ langkah indah, melainkan membantah kebenaran dan memandang rendah orang lain. "Takabbur kepada orang yang takabbur itu adalah sebagai sedekah." Anekdot Sayid Abdulqadir Jailani melayani Wazir/Khalifah yang angkuh.
- **4:37 — "Orang-orang yang bakhil..." (4.174 kar).** Bakhil = bayangan syirik: mencintai harta lebih daripada Tuhan yang mengkurniakannya; mengambil sebanyak-banyaknya, memberi sangat sedikit; kebakhilannya dianjurkan pula kepada orang lain. Menyembunyikan karunia bukan hanya harta: alim yang tidak mau mengajar penduduk desa, doktor yang tidak mau datang tengah malam karena mengantuk lalu orang sakit meninggal — itupun bakhil! Abduh heran: mengapa setengah ahli tafsir membawa celaan bakhil ini kepada orang Yahudi saja, padahal ayat bertali dengan sebelumnya (ibadat dan ihsan kepada ibu-bapa dst.) — "Mengapa seruan yang baik-baik dikatakan buat kita, dan yang buruk dilemparkan ke Yahudi?" Sombong dan angkuh mengandung bakhil; bakhil dengan harta, budi, atau ilmu. Penghinaan pertama di dunia (jenazah diurus orang terpaksa karena menjaga jangan bangkainya busuk), penghinaan lebih besar azab akhirat.
- **4:38 — "Dan orang-orang yang membelanjakan hartabenda mereka karena ingin dilihat orang." (2.622 kar).** Inilah riya': kalau bakhil mempersekutukan Allah dengan harta itu sendiri, riya' mempersatukan manusia dengan Allah — mengeluarkan harta karena ingin dipuji, supaya dikatakan dermawan; memberi "di atas" atau hendak "mengatur" agar orang tunduk, namanya terpampang di atas sekali. Mereka tidak percaya bahwa harta yang tidak dipuji manusia tetap tercatat di sisi Allah dan diganjar di akhirat. Syaitanlah yang membisikkannya — syaitan halus atau kasar — sehingga hatinya "balik belahan", jauh dari Tuhan, yang dicari hanya fulus dan puji. Peringatan: carilah teman dengan hati-hati, terutama kalau harta sudah banyak — teman amat besar pengaruhnya; orang kaya yang lalai shalat jamaah ke langgar/surau/mesjid karena di sana banyak orang miskin, lalu berteman dengan yang sama-sama menghabiskan harta tanpa faedah — teman demikian itupun syaitan yang nyata.
- **4:39 — "Dan akan bagaimanalah atas mereka..." (5.885 kar).** Pertanyaan Tuhan yang mengandung penjelasan: apalah salahnya jika mereka beriman betul-betul, beribadat dan berihsan — tidak rugi, bahkan beruntung dunia-akhirat. Orang riya' mengejar nama terburu-buru; kalau ummat tahu harga diri, tidak lama mereka dihargai orang. Kisah orang kaya-raya yang sakit berat berbulan-bulan di rumah sakit (mobil mahal tak dapat dipakai, rumah indah tak dapat didiami): "Kekayaanku sekarang hanya Iman!" Paul Kruger, jutawan korek api Swedia — di puncak kekayaan tiba-tiba bangkrut lalu menembak dirinya sendiri. Jutawan Jakarta — "kegedangan" bergeler, perusahaan dipegang orang lain, lalu membuka lepau nasi/restoran, tenang, tahajjud, merasa lebih dekat kepada Tuhan. Kembali ke ayat 36: beribadatlah, jangan persekutukan yang lain, berbuat ihsanlah — kekayaan yang lebih dari segala kekayaan ialah rasa diri yang dekat kepada Tuhan dan cinta kasih sesama manusia ("tidak lekang dipanas dan tidak lapuk dihujan").
- **4:40 — "Sesungguhnya Allah tidaklah akan menganiaya, walaupun seberat zarah." (3.415 kar).** Tak usah khawatir kebaikan tidak diganjar — seberat zarahpun manusia tidak dirugikan. Ibnu Abbas: zarah sebesar kepala nyamuk; atau yang melayang-layang lebih halus daripada kapas kelihatan di lobang dinding yang ditembus panas matahari. Sekarang (abad ke-20) tafsiran zarah lebih hebat: atom (A = tidak, Tom = terbagi — tetapi sekarang nyata terbagi; bahasa Arab: Jauhar, Fard, Zarrah) mempunyai tenaga luar biasa — maka "tidak menganiaya seberat zarah" itupun besar. Amal baik diperlipatgandakan: Edison tentang listrik, Marconi tentang radio — pendapat kecil pertama berkembang biak berganda-ganda, pencetus pertama tetap menerima pahala dari bekas penyelidikan orang di belakangnya. *Min ladunhu* = langsung dari sisi-Nya — obat perasaan kecewa bila manusia tidak menghargai jasa/amal: tidak perlu diharapkan penghargaan manusia (takut timbul riya'), tunggu ganjaran langsung dari Tuhan. Tutup segmen dengan kutipan ayat 41 (tiap ummat dibawakan penyaksi, dan engkau sebagai penyaksi untuk mereka).

### §5.2 Tafsir Al-Mishbah (Quraish Shihab) — 5 blok untuk 5 ayat (20.698 kar)

Metode ukur sama dengan §5.1. Terjemahan ayat dipisah dari komentar; panjang terjemahan diukur dari teks terjemahan saja (tanpa judul blok).

| Blok | Offset (mentah) | Norm | Derau awal | Header | Derau tengah | Proper | Terjemahan | Komentar |
|---|---|---|---|---|---|---|---|---|
| 4:36 | 941937–949164 | 7.069 | 166 | 113 | 16 | **6.774** | 375 | 6.399 |
| 4:37 | 949164–952172 | 2.942 | 70 | 38 | 3 | **2.831** | 228 | 2.603 |
| 4:38 | 952172–957314 | 5.013 | 111 | 75 | 29 | **4.798** | 253 | 4.545 |
| 4:39 | 957314–960733 | 3.342 | 108 | 38 | 21 | **3.175** | 205 | 2.970 |
| 4:40 | 960733–964109 | 3.290 | 131 | 38 | 1 | **3.120** | 199 | 2.921 |
| **Total** | | | | | | **20.698** | **1.260** | **19.438** |

**KELOMPOK VI (AYAT 36–43) DIBUKA di 4:36 (D-5794).** Header 'KELOMPOK VI (AYAT 36 - 43)' di 941923 duduk di ekor blok 35 (dihitung dalam derau_tengah blok 35 rentang lalu); blok 36 dimulai pada 'AYAT 36' (941937). Tag 'AYAT 37' TIDAK ADA di wilayah QS 4 (hanya di wilayah QS 3, raw 209013) — blok 37 dimulai pada matn Arab rusak OCR sebelum tr37 (raw 949164). Tag 'AYAT 40' TIDAK ADA di wilayah QS 4 (hanya raw 218889) — blok 40 dimulai pada header 'Surah an-Nisd' (4) Kelompok Vi ayat 40' (raw 960733).

**Terjemahan Mishbah 4:36–40: SEMUA ADA (D-5796).** tr36 "Sembahlah Allah dan janganlah kamu mempersekutukan-Nya dengan sesuatu pun. Dan dengan dua orang ibu-bapak, (persembahkanlah) kebajikan yang sempurna, dengan karib-kerabat, anak-anak yatim, orang-orang miskin, tetangga yang dekat dun jauh, teman sejawat, ibnu sabil, dan hamba sahaya kamu. Sesungguhnya Allah lidak menyukai orang-orang yang sombong membangga-banggakan dirt.”" (375 kar; OCR "dun", "lidak", "dirt" apa adanya); tr37 "Yaitu) yang berlaku kikir dan menyuruh orang lain berbuat kikir, dan menyembunyikan apa yang telah dianugerahkan Allah kepada mereka dari anugerah-Nya. Dan Kami telah menyediakan siksa yang menghinakan untuk orang-orang kafir. ”" (228 kar); tr38 "Dan (juga) orang-orang yang menafkahkan harta-harta mereka karena riya kepada manusia, dan orang-orang yang tidak beriman kepada Allah dan kepada hari Kemudian. Barang siapa yang mengambil setan menjadi temannya, maka setan adalah seburuk-buruk teman.”" (253 kar); tr39 "Apakah ruginya bagi mereka, seandainya mereka beriman kepada Allah dan hari Kemudian dan menafkahkan sebagian rezeki yang telah diberikan Allah kepada mereka? Dan menyangkut mereka Allah Maha Mengetahui.”" (205 kar); tr40 "Sesungguhnya Allah tidak menganiaya seseorang walaupun sebesar dzarrah, dan jika ada kebajikan sebesar dzarrah, niscaya Allah akan melipatgandakannya dan memberikan pahala yang besar dari sisi-Nya.”" (199 kar).

**Folio DRAF (jangkar '372' segmen #385; folio = 372 + (segmen − 385), ±1 seperti rentang lalu):** AYAT 36 seg #447 → **434** (baris pdftotext 16783); AYAT 37 seg #453 → **440** (baris 16953); AYAT 38 seg #454 → **441** (baris 17005); AYAT 39 seg #456 → **443** (baris 17091); AYAT 40 seg #458 → **445** (baris 17149); AYAT 41 seg #459 → **446** (baris 17207). **Segmen pdftotext 449–450 KOSONG (folio 436–437)** — lihat D-5803 (bukan celah isi).

**Derau.** Blok 36: derau_awal 166 (tag + matn Arab rusak OCR s.d. tr36), header 113 (38+37+38), derau_tengah 16 ('435 ' 4 kar + ' i ' 3 kar + ' wi Sp ' 6 kar + ' é ' 3 kar). Blok 37: derau_awal 70 (matn Arab rusak OCR sebelum tr37), header 38, derau_tengah 3 (' f '). Blok 38: derau_awal 111 (tag + matn rusak OCR), header 75 (37 + 38 — header pertama 'Kelompok VI ayat 38 Surahan-Nisd’ (4)' 37 kar), derau_tengah 29 ('443 ' 4 kar + ' Gora & “er 1 at tH é ' 22 kar + ' 5 ' 3 kar). Blok 39: derau_awal 108, header 38, derau_tengah 21 (' é ' 3 kar + ekor ' Surah an-Nisd’ (4)' 18 kar). Blok 40: derau_awal 131 (header 'Kelompok Vi ayat 40' 20 kar + matn rusak OCR s.d. tr40), header 38, derau_tengah 1 (backtick penutup).

**Celah D-5735 TIDAK berlanjut (D-5803).** Berbeda dari rentang lalu, blok 36–40 lengkap dan berkesinambungan di sumber lokal: tidak ada kalimat terputus di blok 36; frasa-frasa segmen pdftotext 451 (folio 438) dan 452 (folio 439) — "merasa senang terhadap kita, dan mencukupi kebutuhan-kebutuhan mereka", "Di atas telah dikemukakan makna tetangga" — ditemukan di txt blok 36 (raw 943526 dst.). Segmen pdftotext 449–450 yang kosong (folio 436–437) adalah kegagalan ekstraksi: ada 48 segmen kosong di seluruh berkas pdftotext (klaster 114–118, 165–168, 201–204, 218–222, 318–319, 390–392, 435–437, 442–445, 449–450, 495–496, 499–501, 525–527, 639–645, 657) — pola umum, bukan celah isi. Ringkasan §5.2 di bawah ini merangkum komentar yang ada; tidak ada bagian yang hilang.

**Ringkasan Mishbah (kata-kata sendiri).**

- **4:36 — "Sembahlah Allah..." (komentar 6.399 kar — blok terpanjang).** Al-Biqa'i menilai ayat ini sebagai penekanan terhadap tuntunan dan bimbingan ayat-ayat yang lalu: cukup banyak nasihat sejak awal surah mengarahkan kepada ketakwaan, keutamaan, dan anjuran meraih kebajikan — diakhiri petunjuk kehidupan rumah tangga yang ditutup dengan penutup yang sangat indah (dua sifat Allah; teks OCR di sini rusak — "Mah al-Alim dan al-Kharr" — dicatat apa adanya, tidak ditebak). Ayat tidak dimulai dengan memanggil orang mukmin — ditujukan kepada semua manusia. Birrul-wālidayn ada batasnya (Abduh via Ridha): kebaktian tidak mengharuskan tercabutnya hak-hak pribadi — anak yang bepergian menuntut ilmu atau bekerja tanpa restu orang tua (yang tidak mengetahui nilai pekerjaan itu) tidak dinilai durhaka; memaksakan pendapat orang tua yang mengandung mudharat bukanlah bagian dari kebaktian. Catatan: teks menyebut kutipan ini "ketika menafsirkan QS. an-Nisa' [4]: 35" — kemungkinan salah ketik/OCR untuk 4:36, TAHAN DRAF (D-5825). Sya'rawi: beda iḥsān vs ma'rūf (QS Luqman 31:15) — ma'rūf untuk orang tua non-Muslim yang memaksa syirik (hati tidak merestui, tetapi kemaslahatan duniawi mereka tetap dijaga); iḥsān untuk orang tua Muslim. Tetangga: sebagian ulama membatasi 40 rumah, sebagian mengembalikan kepada situasi masyarakat; dewasa ini tetangga yang tidak dikenal namanya atau tidak seagama pun wajib mendapat perlakuan baik. Hadis Abu Dzar (Muslim): "apabila engkau memasak daging, perbanyaklah kuahnya, dan berilah tetanggamu." Hadis dhaif tiga tingkatan tetangga (al-Bazzar, Abu asy-Syekh, Abu Nu'aim via Jabir): satu hak (musyrik, bukan kerabat), dua hak (muslim), tiga hak (muslim + kerabat). *Aṣ-ṣāḥib bil-janb*: juga istri, bahkan siapa pun yang selalu menyertai seseorang di rumahnya termasuk pembantu rumah tangga — penekanan karena sementara orang memperlakukan istri/pembantu secara tidak wajar. *Mukhtāl* (dari *khayāl* — tingkah laku diarahkan khayalan, bukan kenyataan; kuda dinamai *khayl* karena jalannya mengesankan keangkuhan) vs *fākhūr* (membanggakan apa yang dimiliki, bahkan yang tidak dimiliki): yang pertama kesombongan yang terlihat dalam tingkah laku, yang kedua kesombongan yang terdengar dari ucapan.
- **4:37 — "Yaitu) yang berlaku kikir..." (komentar 2.603 kar).** Angkuh dan membanggakan diri berkait erat dengan harta dan kedudukan; yang angkuh seringkali kikir karena takut kehilangan. Bentuk mudhari' = terus-menerus: tidak hanya kikir, tetapi terus-menerus menyuruh orang lain berbuat kikir (dengan ucapan menghalangi kedermawanan, atau keteladanan buruk — memberi sangat kecil, bahkan tidak memberi sama sekali) dan terus-menerus menyembunyikan karunia Allah (berkata "Aku tidak memiliki sesuatu" ketika diminta, atau menyembunyikan pengetahuan). Menyembunyikan harta → kecaman terhadap orang-orang munafik; menyembunyikan pengetahuan → kecaman terhadap orang-orang Yahudi — "Ini jika ditinjau dari segi masa turunnya ayat" (asbab, TAHAN DRAF — lihat §5.8). Dari segi redaksi, ayat ini kecaman/ancaman kepada siapa pun yang kikir dan/atau menyembunyikan kebenaran sehingga merugikan orang lain. Al-Biqa'i: *an-nās* memberi kesan yang dapat mereka pengaruhi hanyalah orang kebanyakan/awam yang berpandangan dekat, bukan orang berpandangan jauh yang menganut nilai-nilai luhur.
- **4:38 — "Dan (juga) orang-orang yang menafkahkan..." (komentar 4.545 kar).** Riya': memberi orang kaya yang tidak membutuhkan dan mengabaikan orang miskin — karena mengharap dari si kaya, bukan dari si miskin; mereka tidak percaya pemberian kepada si miskin bermanfaat di hari Kemudian. Dikutip QS al-Ma'un 107:1-3 ("Tahukah engkau orang yang mendustakan hari Kemudian..."). *Syaithān*: dari *syaṭana* (jauh — menjauh dari kebenaran/rahmat) atau *syaṭa* (batil/terbakar); al-Jauhari (w. 1005): semua yang membangkang — jin, manusia, maupun binatang — dinamai syaithan; penulis (dalam *Yang Tersembunyi*): setan juga berarti pelaku/sesuatu yang buruk dan tercela; QS ash-Shaffat 37:65 (mayang pohon neraka seperti kepala setan-setan). Sya'rawi (*asy-Syaithan wa al-Insan*): ada setan jin dan setan manusia — keduanya menyebarluaskan kedurhakaan (QS al-An'am 6:112 — teks menulis "[6]: 12", kemungkinan salah ketik/OCR, TAHAN DRAF — D-5826). *Qarīn*: sesuatu yang selalu menyertai — bisa manusia, setan, jin, bahkan malaikat; teman buruk bagai tukang las (percikan api atau bau tak sedap), teman baik bagai penjual minyak wangi (minyak harum atau aromanya). Setan adalah seburuk-buruk teman karena tidak puas kecuali menjerumuskan manusia. Catatan: bahasan taqdīm *bihim* atas *'alīm* (penutup 4:39 — mendahulukan "menyangkut mereka" menekankan keadaan mereka diketahui Allah dalam segala rinciannya) tercetak di ujung blok 38, sebelum header AYAT 39.
- **4:39 — "Apakah ruginya bagi mereka..." (komentar 2.970 kar).** Yang dituntut bukan sesuatu yang sulit: keimanan adalah fitrah (tinggal diasuh lewat nabi, kitab suci, nalar, dan kalbu); harta bukan milik mereka melainkan anugerah Allah; nafkah yang diperintahkan hanya sebagian, bukan semua. Ayat ini meruntuhkan paham fatalisme: kecaman terhadap orang yang enggan mengikuti tuntunan Ilahi menunjukkan mereka memiliki kemampuan memilah dan memilih — kalau tidak memilikinya tentu tidak wajar dikecam. Argumen timbal-balik: seandainya dia percaya dan ternyata apa yang dipercayainya tidak ada, dia tidak rugi (ketenangan duniawi, dorongan berbuat baik, nama harum); bila percaya dan ternyata ada, dia untung di dunia dan akhirat; bila tidak percaya dan ternyata ada, dia disiksa di hari Kemudian. Yang percaya kepada Allah dan hari Kemudian tidak merugi sedikit pun.
- **4:40 — "Sesungguhnya Allah tidak menganiaya..." (komentar 2.921 kar).** Ayat lalu ditutup dengan "keadaan mereka diketahui Allah" (isyarat ancaman); agar tidak diduga sanksi-Nya tidak sesuai perbuatan, ditegaskan Allah tidak menganiaya walaupun sebesar *dzarrah*. *Dzarrah*: semut merah kecil, telur semut, atau debu beterbangan yang hanya terlihat melalui kaca yang ditembus sinar matahari — itulah yang dipahami masyarakat Arab ketika turunnya al-Qur'an; tetapi al-Biqa'i (dinilai paling tepat): bahasa menggunakannya untuk sesuatu yang terkecil, bahkan yang tidak wujud; ketika atom ditemukan, pakar bahasa Arab menamainya *dzarrah* (unsur terkecil); setelah atom pun dapat dipecah, bagian-bagiannya yang terkecil lebih tepat dinamai *dzarrah*. Pelipatgandaan sampai tujuh ratus kali, bahkan lebih; "pahala yang besar" adalah ganjaran selain pelipatgandaan (penggabungan dengan kata "dan" menunjukkan dua hal berbeda) — al-Biqa'i: pelipatgandaan = kenikmatan jasmani, pahala besar = kenikmatan ruhani. *Min ladunhu* vs *min 'indihi*: *ladunhu* = anugerah bersumber langsung dari-Nya sehingga tidak dapat dijangkau/diketahui cara dan kadarnya oleh manusia.

---

### §5.3 Tafsir Tahlili (surahquran.com; equran TIDAK TERSEDIA)

Equran TIDAK TERSEDIA untuk Surah 4 — `equran-tafsir-3.json` hanya memuat Surah 3 (200 entri); tidak ada `equran-tafsir-4.json` di lab (D-5822). Tahlili hanya dari surahquran.com. Panjang teks (karakter): 4:36 = 17.185; 4:37 = 985; 4:38 = 2.575; 4:39 = 2.208; 4:40 = 1.050. **Total 24.003 kar.** Jumlah kata: 2.391/138/365/316/145 = 3.355. **Arab 2.707 kar** (2.581/0/0/0/126) — kembali ada matn Arab dalam jumlah besar setelah rentang 4:31–35 yang Arab 1.585 kar.

- **4:36 (17.185 kar; Arab 2.581 — tafsir terpanjang rentang ini):** "Mengabdi dan menyembah kepada Allah dinamakan ibadah — ibadah khusus (salat, puasa, zakat, haji) dan ibadah umum (semua pekerjaan baik dalam rangka taat kepada Allah: membantu fakir miskin, memelihara anak yatim, mengajar, menunjukkan jalan, menyingkirkan gangguan di tengah jalan). Syirik bermacam-macam: menyembah berhala sebagai perantara syafaat (Yunus 10:18); Nasrani menuhankan Isa putra Maryam (at-Taubah 9:31); memohon syafaat dengan perantaraan orang suci/keramat (hidup maupun mati), mendatangi kuburannya, bermalam di sana, berwasilah; berdoa kepada batu, pohon, roh nenek moyang, jin, hantu. Hadis Mu'az bin Jabal (Bukhari-Muslim): hak Allah atas hamba (menyembah-Nya, tidak mempersekutukan-Nya) dan hak hamba atas Allah (tidak mengazab yang tidak mempersekutukan-Nya). Berbuat baik kepada ibu-bapa: kewajiban yang diiringi perintah mengabdi kepada Allah (Luqman 31:14, al-Isra' 17:23, Luqman 31:15 — perintah yang bertentangan dengan ajaran Allah boleh tidak dipatuhi, tetapi hubungan baik tetap dijaga; mendoakan keduanya). Rumah tangga aman-damai → kekuatan berbuat baik kepada karib kerabat → masyarakat tolong-menolong → menyantuni yatim dan miskin (didorong perikemanusiaan yang ditumbuhkan iman). Tetangga dekat/jauh: kedekatan rumah, kekerabatan, atau muslim/non-muslim — tetanggalah yang paling dahulu menolong siang-malam. Nabi melayat anak tetangganya yang Yahudi; Ibnu Umar menyembelih kambing dan bertanya "Sudahkah engkau berikan hadiah kepada tetangga kita orang Yahudi itu?" (hadis Jibril — Bukhari dari Ibnu Umar); "Siapa yang beriman kepada Allah dan hari akhir, hendaklah berbuat baik kepada tetangganya" (Bukhari-Muslim, Abu Hurairah); tiga tingkatan tetangga (Jabir — al-Bazzar); "Demi Allah, tidak beriman..." — orang yang kejahatannya tidak membuat aman tetangganya (Bukhari-Muslim, Abu Hurairah); Abu Dzar — perbanyak kuah maraq (Muslim). Teman sejawat: teman perjalanan/belajar/pekerjaan (setia-kawan = lambang ukhuwah). Ibnu sabil: dalam perjalanan bukan maksiat, atau anak yang ditemukan tak diketahui ibu-bapanya (wajib ditolong/dipelihara). Hamba sahaya: memerdekakan (zaman sekarang tidak ada lagi — perbudakan bertentangan dengan HAM; Islam tidak menginginkan perbudakan). Sombong/takabur: hak Allah, bukan hak manusia; hadis "Tidak masuk surga orang yang di dalam hatinya terdapat takabur walaupun sedikit" — "Sifat takabur itu ialah menolak yang benar dan memandang rendah kepada orang lain" (Abu Dawud, Tirmidzi, Ibnu Mas'ud). Semua yang ada pada manusia adalah titipan Allah yang akan diambil kembali berikut nyawa dan tubuhnya."
- **4:37 (985 kar; Arab 0):** "Siapakah orang yang sombong dan takabur itu? Mereka adalah orang-orang yang bakhil — tidak mau berbuat kebaikan dengan harta, tenaga, dan pikiran untuk kemaslahatan sesama; mempengaruhi orang lain agar bakhil; loba dan tamak — biar orang lain melarat asal mereka bermegah-megah. Mereka menyembunyikan karunia Allah, berpura-pura selalu dalam kesempitan dan kekurangan — termasuk manusia yang tidak bersyukur, kafir atas nikmat Allah. Bagi orang kafir, Allah menyediakan siksa yang menghinakan, baik di dunia maupun di akhirat."
- **4:38 (2.575 kar; Arab 0):** "Orang sombong dan takabur menafkahkan hartanya karena ria — ingin dilihat, dibesarkan, dipuji; bukan membayar kewajiban sesama manusia. Hakikatnya sama dengan bakhil, bedanya: bakhil tidak mau sama sekali mengeluarkan harta (loba-tamak mengumpulkan, tidak peduli halal-haram); orang ria kadang mau berbuat baik, bahkan untuk yang tidak baik sekalipun, asal mendapat pujian. Perbuatan seperti itu = tidak percaya kepada Allah dan hari akhirat. Yang mendorongnya hanyalah ajaran setan — maka dia telah menjadi teman dan pengikut setan, teman yang jahat; celakalah akhirnya. Teman berpengaruh besar: orang baik bisa rusak karena teman jahat, dan sebaliknya. Berhati-hatilah mencari teman — seperti pada masa Rasulullah orang Ansar disuruh berhati-hati berteman dengan orang Yahudi, karena mereka mempengaruhi orang mukmin agar jangan mengeluarkan harta dengan alasan nanti bisa jatuh miskin atau sengsara di hari depan."
- **4:39 (2.208 kar; Arab 0):** "Ayat ini pertanyaan yang mengandung peringatan: sudah jelas mereka akan beruntung dan selamat dunia-akhirat bila beriman dan memberikan sebagian rezeki untuk kemaslahatan sesama — mengapa tidak mau sadar dan insaf? Mungkin karena kebodohan, atau hati sudah tertutup menerima kebenaran. Mengharapkan pujian dan balasan manusia mendatangkan kekecewaan dan putus asa — apalagi ditimpa musibah, timbul kegoncangan dan kegelisahan; berapa banyak korban bunuh diri karenanya. Seandainya mereka beriman, tidak ada sifat putus asa: dapat karunia → bersyukur dan menggunakannya untuk yang diridhai; dapat musibah → sabar dan tawakal, musibah dianggap ujian untuk memperkuat iman. Allah mengetahui mana manusia yang ikhlas beramal dan mana yang beramal karena mengharapkan pujian; Allah memberi balasan sesuai niatnya."
- **4:40 (1.050 kar; Arab 126):** "Ayat ini memerintahkan agar orang suka berbuat baik. Setiap kebaikan tidak akan dikurangi Allah pahalanya — mengurangi artinya menganiaya; mustahil Allah bersifat aniaya, sebab Allah Maha Sempurna lagi Maha Pemurah. Pahala berlipat-ganda sampai sepuluh kali lipat atau lebih — QS al-An'am 6:160 ('Barang siapa berbuat kebaikan mendapat balasan sepuluh kali lipat amalnya...'). Itulah tanda Allah Maha Pemurah dan karunia-Nya sangat luas; Dia memberikan pahala berlipat ganda yang disebut dalam ayat ini dengan pahala yang besar."

### §5.4 Wajiz dan Ringkas (Qur'an Kemenag) + F-334

Panjang teks (karakter): Wajiz 876/574/456/530/715 = **3.151 kar**; Ringkas 879/574/458/531/719 = **3.161 kar**. Jumlah kata: Wajiz 118/80/67/74/97 = 436; Ringkas 121/80/69/75/101 = 446.

**Ringkas = Wajiz verbatim 5/5** (difflib rasio 0,9623 / 1,0000 / 0,9559 / 0,9799 / 0,9394; hanya artefak spasi/tanda baca — "menyuka i" (OCR, 4:36 Ringkas), "dia , setan" (4:38), "dari sisi-Nya ." (4:40); 4:37 identik sempurna). **F-334 = 20 (NAIK dari 19; 4:39 = 1, 4:36–38, 4:40 = 0).** 8-gram bersama Wajiz vs Mishbah pada 4:39: "mereka beriman kepada Allah dan hari Kemudian dan" — tepat 8 kata (Wajiz 4:39 "...keberatan bagi mereka jika mereka beriman kepada Allah dan hari Kemudian dan apa kesulitannya..."; Mishbah blok 39 "...seandainya mereka beriman kepada Allah dan hari Kemudian dan menafkahkan sebagian rezeki..."). Tidak ada dump XML Word pada kelima halaman qurano rentang ini (0 hit `LatentStyleCount`/`UnhideWhenUsed`).

**Ringkasan Wajiz (kata-kata sendiri).**

- **4:36 (876 kar):** "Ayat-ayat di atas tentang aturan dan tuntunan kehidupan rumah tangga dan harta waris memerlukan tingkat kesadaran untuk mematuhinya; ayat ini menekankan kesadaran itu dengan menunjukkan perincian tempat tumpuan kesadaran dipraktikkan: sembah Allah Pencipta kamu dan pasangan kamu, jangan persekutukan-Nya; berbuat baik sungguh-sungguh kepada kedua orang tua, karib-kerabat, anak yatim, orang miskin, tetangga dekat dan jauh walaupun nonmuslim, teman sejawat, ibnu sabil (dalam perjalanan bukan maksiat yang kehabisan bekal), dan hamba sahaya. Allah tidak menyukai dan tidak melimpahkan rahmat kepada orang sombong dan membanggakan diri."
- **4:37 (574 kar):** "Ayat lalu ditutup dengan ketidaksenangan Allah kepada orang sombong dan membanggakan diri; mereka itu orang kikir — juga menyuruh orang lain kikir dengan menghalangi infak lewat ucapan dan memberi contoh infak sangat kecil — dan terus-menerus menyembunyikan karunia Allah dengan tidak mau menginfakkannya. Kami telah menyediakan hukuman untuk orang-orang kafir berupa azab yang menghinakan atas kesombongan mereka itu."
- **4:38 (456 kar):** "Termasuk orang sombong dan membanggakan diri: orang yang menginfakkan hartanya karena ria agar dilihat dan dipuji, dan tidak beriman kepada Allah dan hari Kemudian. Barang siapa menjadikan setan sebagai temannya — karena sombong dan membanggakan diri itu sifat setan — ketahuilah setan itu teman yang sangat jahat bagi manusia."
- **4:39 (530 kar):** "Sebenarnya beriman kepada Allah dan hari Kemudian serta menginfakkan sebagian dari karunia Allah yang sangat banyak itu tidaklah berat. Apa keberatan bagi mereka jika beriman, dan apa kesulitannya jika menginfakkan sebagian — bukan seluruhnya — dari rezeki Allah? Sungguh tidak ada kesulitan sedikit pun. Ingatlah Allah Maha Mengetahui segala sesuatu tentang keadaan mereka."
- **4:40 (715 kar):** "Ayat lalu ditutup dengan pernyataan Allah Maha Mengetahui segala sesuatu tentang orang-orang sombong dan membanggakan diri itu. Untuk mengikis kesan Allah menimpakan siksa yang melebihi batas kedurhakaan mereka, ayat ini menegaskan Allah tidak akan berlaku aniaya — walaupun sebesar zarrah (sesuatu yang terkecil dan teringan) — dan jika ada kebajikan walau sekecil zarrah, niscaya Allah melipatgandakannya dan memberikan pahala besar dengan berlipat ganda dari sisi-Nya."

### §5.5 Jalalayn dan Mokhtasar (surahquran.com) + qiraat

Panjang teks (karakter): Jalalayn 850/476/483/475/632 = **2.916 kar**; Mokhtasar 719/577/390/381/421 = **2.488 kar**. Jumlah kata: Jalalayn 133/76/75/72/94 = 450; Mokhtasar 94/76/53/56/56 = 335.

**Qiraat (DRAF, tanpa tabel varian — D-5811).** Jalalayn 4:40 mencatat dua qiraat: *taku* "menurut satu qiraat dengan baris di depan sehingga merupakan tammah" dan *yuḍāʿifuhā* "menurut satu qiraat tanpa tasydid sehingga menjadi yudhaa'ifuha". Jalalayn 4:36–4:39, Mishbah, dan Hamka rentang ini tidak mencatat qiraat.

**Catatan Jalalayn (kata-kata sendiri).** 4:36: tetangga karib = dekat dalam bertetangga atau pertalian darah; tetangga jauh = jauh dalam keduanya; teman sejawat = teman seperjalanan atau satu profesi — "bahkan ada pula yang mengatakan istri"; ibnu sabil = yang kehabisan biaya dalam perjalanan. 4:37: "mereka ini ialah orang-orang Yahudi" (lihat §5.8). 4:38: "misalnya orang-orang munafik dan kafir Mekah". 4:39: 'lau' mashdariah — pertanyaan berarti sanggahan; yang membawa mudarat hanyalah kondisi mereka berada.

**Ringkasan Mokhtasar (kata-kata sendiri).**

- **4:36 (719 kar):** "Sembahlah Allah saja dengan tunduk kepada-Nya, jangan menyembah selain Dia. Berbuat baiklah kepada kedua orangtua (memuliakan dan berbakti), karib kerabat, anak yatim, orang miskin, tetangga yang memiliki hubungan kekerabatan dan yang tidak, sahabat yang menemani kalian, musafir yang kehabisan bekal, dan hamba sahaya kalian. Allah tidak menyukai orang yang suka membanggakan dirinya, sombong kepada sesama, dan gemar menyanjung dirinya secara angkuh."
- **4:37 (577 kar):** "Allah tidak menyukai orang-orang yang enggan menginfakkan sebagian rezeki-Nya, menyuruh orang lain berbuat demikian melalui ucapan dan perbuatan, serta menyembunyikan karunia Allah — rezeki, ilmu, maupun lainnya — sehingga tidak mau menunjukkan perkara yang benar kepada manusia, justru menyembunyikannya dan menunjukkan perkara yang batil. Itu perilaku orang-orang kafir; Kami telah menyiapkan azab yang menghinakan bagi orang-orang kafir."
- **4:38 (390 kar):** "Kami juga menyediakan azab yang menghinakan bagi orang-orang yang menginfakkan hartanya supaya dilihat dan dipuji manusia, tidak beriman kepada Allah dan tidak percaya hari Kiamat. Yang membuat mereka tersesat hanyalah kegemaran mengikuti setan; barangsiapa berteman dan bersahabat dengan setan, maka setan adalah seburuk-buruk sahabat."
- **4:39 (381 kar):** "Apa salahnya jika mereka beriman sungguh-sungguh kepada Allah dan hari Kiamat, dan menginfakkan harta mereka di jalan Allah secara tulus dan ikhlas? Bahkan seluruh kebaikan ada di dalam hal itu. Allah Maha Mengetahui mereka — tidak ada satu pun kondisi mereka yang luput dari pengetahuan-Nya — dan Dia akan memberikan balasan setimpal dengan amal masing-masing."
- **4:40 (421 kar):** "Sesungguhnya Allah Mahaadil. Dia tidak akan menzalimi hamba-hamba-Nya sedikit pun — tidak mengurangi kebajikan walau sekecil semut, tidak menambah keburukan sedikit pun. Apabila kebajikannya sebesar partikel terkecil, Dia akan melipatgandakan ganjarannya berkat kemurahan-Nya; di samping itu Dia akan memberikan pahala yang sangat besar dari sisi-Nya."

### §5.6 "Terjemahan Shihab" vs Tafsir Muntakhab (D-1472 = 274/274 strong)

"Terjemahan Shihab" (surahquran.com) vs Tafsir Muntakhab (perbandingan karakter + difflib, kata demi kata):

| Ayat | Shihab | Muntakhab | Selisih | Hasil |
|---|---|---|---|---|
| 4:36 | 729 | 730 | +1 | **COCOK** |
| 4:37 | 452 | 453 | +1 | **COCOK** |
| 4:38 | 408 | 409 | +1 | **COCOK** |
| 4:39 | 310 | 311 | +1 | **COCOK** |
| 4:40 | 282 | 283 | +1 | **COCOK** |
| **Total** | **2.181** | **2.186** | **+5** | **5/5 strong** |

Selisih +1 di kelima ayat adalah "." penutup di Muntakhab. **D-1472 = 274/274 strong (269 + 5).**

Isi "Terjemahan Shihab" rentang ini (parafrase Muntakhab): 4:36 — beribadah hanya kepada Allah; berbuat baik kepada orangtua tanpa kelalaian, sanak keluarga, anak yatim, orang yang memerlukan bantuan (ketidakmampuan/bencana), tetangga dekat (berkerabat maupun tidak), teman dekat seperjalanan/sepekerjaan/sepergaulan, musafir yang membutuhkan bantuan, budak laki-laki/perempuan; Allah tidak menyukai orang yang menyombongkan diri (tidak berbelas kasih, selalu memuji diri). 4:37 — kikir dengan harta, menjauhi sesama, mengajak orang lain kikir; menganggap kecil karunia Allah (anggapan tanpa manfaat); siksa yang menyakitkan dan merendahkan bagi yang mengingkari nikmat. 4:38 — mengeluarkan harta secara *riyā'* (dengan catatan kaki — lihat di bawah) agar dipuji; tidak beriman kepada Allah dan hari pembalasan karena mengikuti setan. 4:39 — alangkah buruknya mereka; apa yang merugikan mereka kalau beriman dan menginfakkan harta sebagai konsekuensi keimanan dengan niat ikhlas dan penuh pengharapan pahala; Allah Mahatahu persoalan batin dan lahir. 4:40 — Allah tidak akan berbuat curang kepada siapa pun; tidak mengurangi pahala atau menambahkan siksa; melipatgandakan pahala orang baik meskipun sedikit; melimpahkan pemberian yang banyak dengan karunia-Nya.

**Pola Shihab VARIAN LEMAH (temuan DRAF — D-5814).** Berbeda dari rentang lalu (D-5747: tidak ada catatan "( 1)" di ayat mana pun, 0×), pada rentang ini catatan bernomor "( 1)" muncul kembali — tetapi hanya di **4:38** (×2: penanda "riyâ' ( 1 )" di badan teks + catatan kaki "( 1 ) yâ' berarti melakukan sesuatu dengan motif ingin dilihat dan dipuji orang lain, bukan ikhlas karena Allah"); 4:36, 4:37, 4:39, 4:40 = 0×. Rasio Shihab vs R33: 4:36 = 1,81× (729 vs 403); 4:37 = 2,27× (452 vs 199); 4:38 = 1,38× (408 vs 296); 4:39 = 1,59× (310 vs 195); 4:40 = 1,26× (282 vs 224) — 4:37 tertinggi karena R33-nya sangat pendek (199 kar), bukan karena Shihab-nya panjang luar biasa. Klasifikasi: **varian lemah** — penanda catatan bernomor kembali di 1 dari 5 ayat, bukan anomali penuh seperti rentang 4:26–30 dan bukan ketiadaan total seperti rentang 4:31–35.

### §5.7 E8 — tetap TERBUKA

E8 (ujaran malaikat 3:47 tanpa tutup) tetap TERBUKA s.d. 4:40. "malaikat" ×1 — hanya di Mishbah 38 ("Kata qarīn adalah sesuatu yang selalu menyertai seseorang, ia bisa berupa manusia, setan, jin atau bahkan malaikat" — penyebutan generik tentang qarīn, BUKAN ujaran malaikat). "Jibril" ×3 — hanya di Tahlili 4:36 (hadis Bukhari dari Ibnu Umar: "Malaikat Jibril tidak henti-henti menasihati aku, (agar berbuat baik) kepada tetangga, sehingga aku menyangka bahwa Jibril akan memberikan hak waris kepada tetangga" — kutipan hadis yang tertutup, BUKAN ujaran malaikat). "malaikat" ×0 dan "Jibril" ×0 di Hamka 5 segmen, Tahlili 4:37–4:40, Jalalayn/Mokhtasar/Wajiz per ayat, dan Shihab/Muntakhab.

### §5.8 Asbab — ADA klaim formal; semua TAHAN DRAF

Ada klaim asbab formal pada rentang ini. **Semuanya TAHAN DRAF** sampai terverifikasi dari sumber asbab primer (D-5816):

- **Mishbah AYAT 37:** "Namun dapat juga berarti menyembunyikan pengetahuan, dan ketika itu merupakan kecaman terhadap orang-orang Yahudi. Ini jika ditinjau dari segi masa turunnya ayat." — menyembunyikan pengetahuan = kecaman terhadap orang-orang Yahudi, ditinjau dari segi masa turunnya ayat (berbeda dari peninjauan redaksi: kecaman umum kepada siapa pun yang kikir/menyembunyikan kebenaran).
- **Jalalayn 4:37:** "mereka ini ialah orang-orang Yahudi" — identifikasi pelaku (orang-orang yang kikir, menyuruh kikir, dan menyembunyikan karunia) sebagai orang-orang Yahudi; tanpa klaim turun eksplisit, dicatat sebagai asbab-adjacent.

Hit 'sebab'/'turun' lain (penalaran, kronologi, idiom, atau substring — bukan sabab):

- **Hamka** — 'sebab' (ci): 4:36 = 11, 4:37 = 3, 4:38 = 6, 4:39 = 6, 4:40 = 3 (semuanya "sebab itu", "sebab dengan perantaraan kedua beliaulah", "sebab modalnya yang asli tidak habis" — penalaran). 'turun' (ci): 4:36 = 4 ("keturunan Kitab", "peraturan yang diturunkan Allah", "turun-temurun", "membanggakan keturunan" — semuanya BUKAN asbab), 4:37–4:40 = 0. 'diturunkan' (ci): 4:36 = 1 ("peraturan yang diturunkan Allah" — bukan sabab), lainnya 0.
- **Mishbah** — 'turun' 1 di blok 36 ("sebelum turunnya al-Qur'an" — kronologi umum, bukan sabab) dan 1 di blok 40 ("ketika turunnya al-Qur'an" — kronologi umum, bukan sabab); 'sebab' 1 di blok 38 ("Itu sebabnya Allah berfirman..." — penalaran) dan 1 di blok 39 ("sebab kalau mereka tidak memilikinya tentu tidak wajar dikecam" — penalaran); 0 di blok 37 selain frasa asbab di atas.
- **Tahlili** — 'sebab' 4 di 4:36 ("sebab keduanya telah berjasa banyak..." — penalaran) dan 2 di 4:40 ("sebab mengurangi itu artinya menganiaya", "sebab Allah bersifat sempurna" — penalaran); 'turun' 1 di 4:36 ("turun tangan membantu" — idiom); 0 di ayat lain.
- **Wajiz / Ringkas** — 'sebab' = 0 dan 'turun' = 0 di kelima ayat.
- **Shihab / Muntakhab** — 'sebab' = 0 dan 'turun' = 0 di kelima ayat.
- **Jalalayn / Mokhtasar** — 'sebab' = 0 dan 'turun' = 0 di kelima ayat (selain identifikasi Yahudi 4:37 di atas).

D-4646 (asbab 3:161) TIDAK DISENTUH (D-5820).

---

## §6. Tabel putusan (D-5757–D-5826)

| D | Butir | Status |
|---|---|---|
| D-5757 | Teks Arab 4:36–40 programatis dari Tanzil + SHA-256 per ayat (§3.1) | TERVALIDASI |
| D-5758 | Token 32/15/18/15/15 = 95; kumulatif Surah 4 = 988, Juz 5 = 386, total lab = 10.585 + 29 | TERVALIDASI |
| D-5759 | Pemeriksaan naif: 102 spasi − 7 waqf mandiri − 0 basmalah = 95 | TERVALIDASI |
| D-5760 | Codepoint rentang (syaddah 22, dagger-alif 13, waslah 31, maddah 3, sukun 50, U+06DF 4, fathatan 12, dammatan 0, kasratan 1, U+06E2 1, U+06E5 1, U+06E6 2, U+06E7 0, U+06ED 0, U+0654 3, tatweel 3); tidak ada codepoint baru | TERVALIDASI |
| D-5761 | Waqf rentang 7 (۞ 1 / ۖ 2 / ۗ 3 / ۚ 1); kumulatif mushaf s.d. 4:40 = 791; Surah 4 saja = 85 | TERVALIDASI |
| D-5762 | Bimas GAGAL ke-48 (API 403); lubang 225 ayat (3:16–200 + 4:1–40) | DRAF |
| D-5763 | Saheeh 1.022 kar; `<sup>` 1 (4:36 — 196112) | TERVALIDASI |
| D-5764 | R33 1.317 kar; `<sup>` 3 (4:36 — 135144, 135145; 4:40 — 135146) | TERVALIDASI |
| D-5765 | Pra-2019 (AQC-id) 1.251 kar | TERVALIDASI |
| D-5766 | Selisih R33 vs pra-2019: 4:38 "menginfakkan hartanya" vs "menafkahkan harta-harta mereka" + "sangat jahat" vs "seburuk-buruknya"; 4:39 "Dan apa (keberatan)" vs "Apakah kemudharatannya"; 4:40 "menzalimi"/"zarah" vs "menganiaya"/"zarrah"; 4:36 "Dan sembahlah"/"kedua orang tua" vs "Sembahlah"/"dua orang ibu-bapa"; 4:37 "azab" vs "siksa" — dicatat, bukan pembalikan makna seperti D-5560 | TERVALIDASI |
| D-5767 | QC v4 kata murni 32/15/18/15/15 = 95 (COCOK 5/5); strict 1/5; 5/5 setelah strip tatweel | TERVALIDASI |
| D-5768 | Tatweel QC ×9 (4:36 #6, #8, #11, #12, #24; 4:37 #13; 4:38 #11, #14; 4:39 #7; 4:40 #10) vs Tanzil ×3 | TERVALIDASI |
| D-5769 | AQC: U+06ED ×9 + U+06E2 ×2; strip-06ED saja 2/5; strip keduanya 3/5 — KEGAGALAN PERTAMA prosedur strip dua-codepoint; penyebab U+0621 vs U+0654+tatweel pada *al-ākhir* (4:38 #11, 4:39 #7); normalisasi U+0621→U+0654 + strip → 5/5 | DRAF |
| D-5770 | Bayna.co MATI (404, 5.418 byte) | DRAF |
| D-5771 | Batas mushaf: 4:36–37 halaman 84; halaman 85 DIBUKA 4:38; rubʿ 34 DIBUKA 4:36 (QC + AQC sepakat 5/5) | TERVALIDASI |
| D-5772 | Transliterasi SKB 1987 §3.1 (verifikasi 95/95 kata) | TERVALIDASI |
| D-5773 | QAC `wordmorphology.jsp` 95/95, bad = [] | TERVALIDASI |
| D-5774 | Komposisi: 70 berkonten (59 T + 11 D) + 25 fungsi = 95 | TERVALIDASI |
| D-5775 | Komposisi per ayat: 4:36 24+8; 4:37 12+3; 4:38 13+5; 4:39 10+5; 4:40 11+4 | TERVALIDASI |
| D-5776 | Lokus DRAF 11: ʾ-l-h ×8, n-w-s ×2 (4:37:4, 4:38:5), sh-ṭ-n ×1 (4:38:14) | DRAF |
| D-5777 | EMPAT akar baru (j-w-r, f-kh-r, q-r-n, th-q-l); total akar lab 597 (587 T, 10 D) | TERVALIDASI |
| D-5778 | 48 akar berbeda, 51 lema; 3 akar berlema ganda (ḥ-s-n, j-n-b, b-kh-l) | TERVALIDASI |
| D-5779 | Ẓarf: TIDAK ADA saksi baru; saksi bebas berikutnya tetap 121; *ladunhu* 4:40:13 N berakar; *dhī* 4:36:14 N tanpa akar → fungsi | TERVALIDASI |
| D-5780 | Keputusan lema §4.6 (*jār*, *fakhūr*, *qarīn*, *mithqāl*, *iḥsān*/*ḥasanah*, *janb*/*junub*, *bakhila*/*bukhl*, *dhī*, *l-ākhiri* ADJ) | TERVALIDASI |
| D-5781 | D-1503 TIDAK BERUBAH (98/773 strip-۞; 97/772 keep-۞) | TERVALIDASI |
| D-5782 | Verifikasi morfologi §4.7 (mismatch fungsi-vs-akar 0; verifikasi akar baru 0-hit) | TERVALIDASI |
| D-5783 | Hamka proper per segmen: 21.728 / 4.174 / 2.622 / 5.885 / 3.415 | TERVALIDASI |
| D-5784 | Hamka proper total 37.824 kar | TERVALIDASI |
| D-5785 | Hamka halaman ≈1211–1223 (DRAF); tag pangkal ayat; "901 Tafsir Al-Azhar" 0; "177 ayat" 0 di wilayah (1× muqaddimah) | DRAF |
| D-5786 | Derau Hamka: 4:39 = 865 (blok kutipan-maju 40–42 + sampah OCR); 4:36–38, 4:40 = 0 | TERVALIDASI |
| D-5787 | Ringkasan Hamka 4:36 | TERVALIDASI |
| D-5788 | Ringkasan Hamka 4:37 | TERVALIDASI |
| D-5789 | Ringkasan Hamka 4:38 | TERVALIDASI |
| D-5790 | Ringkasan Hamka 4:39 | TERVALIDASI |
| D-5791 | Ringkasan Hamka 4:40 | TERVALIDASI |
| D-5792 | Mishbah proper per blok: 6.774 / 2.831 / 4.798 / 3.175 / 3.120 | TERVALIDASI |
| D-5793 | Mishbah proper total 20.698 kar; komentar 19.438 kar | TERVALIDASI |
| D-5794 | KELOMPOK VI (AYAT 36–43) DIBUKA di 4:36 | TERVALIDASI |
| D-5795 | Folio Mishbah DRAF (36 → 434; 37 → 440; 38 → 441; 39 → 443; 40 → 445; 41 → 446; ±1) | DRAF |
| D-5796 | Terjemahan Mishbah: tr36 375 / tr37 228 / tr38 253 / tr39 205 / tr40 199 — SEMUA ADA | TERVALIDASI |
| D-5797 | Derau Mishbah per blok (36: 166 + 113 + 16; 37: 70 + 38 + 3; 38: 111 + 75 + 29; 39: 108 + 38 + 21; 40: 131 + 38 + 1) | TERVALIDASI |
| D-5798 | Ringkasan Mishbah 4:36 | TERVALIDASI |
| D-5799 | Ringkasan Mishbah 4:37 | TERVALIDASI |
| D-5800 | Ringkasan Mishbah 4:38 | TERVALIDASI |
| D-5801 | Ringkasan Mishbah 4:39 | TERVALIDASI |
| D-5802 | Ringkasan Mishbah 4:40 | TERVALIDASI |
| D-5803 | Celah D-5735 TIDAK berlanjut ke rentang ini (blok 36–40 lengkap; segmen pdftotext 449–450 kosong = kegagalan ekstraksi, bukan celah isi) | DRAF |
| D-5804 | Tahlili 24.003 kar; Arab 2.707 kar | TERVALIDASI |
| D-5805 | Ringkasan Tahlili §5.3 | TERVALIDASI |
| D-5806 | Wajiz 3.151 kar; Ringkas 3.161 kar | TERVALIDASI |
| D-5807 | Ringkas = Wajiz verbatim 5/5 (hanya artefak spasi/tanda baca + OCR "menyuka i"); XML dump 0 | TERVALIDASI |
| D-5808 | F-334 = 20 (4:39 = 1 — 8-gram "mereka beriman kepada Allah dan hari Kemudian dan"; 4:36–38, 4:40 = 0) | TERVALIDASI |
| D-5809 | Ringkasan Wajiz §5.4 | TERVALIDASI |
| D-5810 | Jalalayn 2.916 kar; Mokhtasar 2.488 kar | TERVALIDASI |
| D-5811 | Qiraat DRAF (Jalalayn 4:40: *taku* tammah + *yuḍāʿifuhā* tanpa tasydid) | DRAF |
| D-5812 | Ringkasan Mokhtasar §5.5 | TERVALIDASI |
| D-5813 | D-1472 = 274/274 strong (269+5; selisih +1 "." penutup di Muntakhab) | TERVALIDASI |
| D-5814 | Pola Shihab VARIAN LEMAH (catatan "( 1)" hanya di 4:38; rasio 1,26–2,27×; temuan DRAF) | DRAF |
| D-5815 | E8 tetap TERBUKA s.d. 4:40 ("malaikat" ×1 di Mishbah 38 — qarīn generik; "Jibril" ×3 di Tahlili 4:36 — kutipan hadis) | TERBUKA |
| D-5816 | Asbab: ADA klaim formal (Mishbah 4:37 — masa turunnya ayat; Jalalayn 4:37 — orang-orang Yahudi); semua TAHAN DRAF; D-4646 TIDAK DISENTUH | TERVALIDASI |
| D-5817 | Paralelisme: 98 frasa unik (39 ×2-kata + 59 ×3-kata); maksimal unik 4+ = kelima ayat utuh; D-1503 tidak berubah | TERVALIDASI |
| D-5818 | D-48 tetap KONFLIK | KONFLIK |
| D-5819 | D-3902/D-3903 tetap TERBUKA ("901 Tafsir Al-Azhar" 0 di seluruh berkas) | TERBUKA |
| D-5820 | D-4646 (asbab 3:161) TIDAK DISENTUH | TERVALIDASI |
| D-5821 | Celah Mishbah 4:154–176 (D-5330) dikunci ulang | TERVALIDASI |
| D-5822 | Equran TIDAK TERSEDIA untuk Surah 4 | TERVALIDASI |
| D-5823 | Matn Arab rusak OCR Hamka segmen 4:36 (matn dua hadis) — TIDAK dikutip sebagai teks Hamka | DRAF |
| D-5824 | Rujukan Hamka 4:36 "Surat 13 ar-Ra'ad, ayat 38" (ayat tenteram hati = 13:28) — TAHAN DRAF | DRAF |
| D-5825 | Kutipan Abduh/Ridha di Mishbah 36 menyebut "QS 4:35" — kemungkinan salah ketik/OCR untuk 4:36, TAHAN DRAF | DRAF |
| D-5826 | Rujukan Mishbah 38 "QS al-An'am [6]: 12" (ayat setan manusia/jin = 6:112) — TAHAN DRAF | DRAF |

## §7. Butir D

- **D-5757** — Teks Arab 4:36–40 ditulis programatis dari Tanzil; SHA-256 per ayat §3.1; SHA berkas COCOK.
- **D-5758** — Token 32/15/18/15/15 = 95; kumulatif Surah 4 = 988, Juz 5 = 386, total lab = 10.585 + 29.
- **D-5759** — Pemeriksaan naif 102 − 7 − 0 = 95 (verifikasi silang independen).
- **D-5760** — Codepoint rentang; tidak ada codepoint baru vs Surah 2.
- **D-5761** — Waqf rentang 7; kumulatif mushaf 791; Surah 4 = 85.
- **D-5762** — Bimas gagal ke-48 (API 403; shell md5 identik dengan rentang lalu); lubang 225 ayat.
- **D-5763** — Saheeh 1.022 kar; `<sup>` 1 (4:36 — 196112).
- **D-5764** — R33 1.317 kar; `<sup>` 3 (4:36 — 135144, 135145; 4:40 — 135146).
- **D-5765** — Pra-2019 1.251 kar (AQC-id).
- **D-5766** — Selisih R33 vs pra-2019: 4:38 "menginfakkan hartanya" vs "menafkahkan harta-harta mereka"; 4:39 "Dan apa (keberatan)" vs "Apakah kemudharatannya"; 4:40 "menzalimi"/"zarah" vs "menganiaya"/"zarrah"; 4:36 "Dan sembahlah"/"kedua orang tua" vs "Sembahlah"/"dua orang ibu-bapa"; 4:37 "azab" vs "siksa" — dicatat, bukan pembalikan makna seperti D-5560.
- **D-5767** — QC v4 kata murni 95 COCOK 5/5; strict 1/5; 5/5 setelah strip tatweel.
- **D-5768** — Tatweel QC ×9 vs Tanzil ×3 (4:36 #6, #8, #11, #12, #24; 4:37 #13; 4:38 #11, #14; 4:39 #7; 4:40 #10).
- **D-5769** — AQC U+06ED ×9 + U+06E2 ×2; strip-06ED saja 2/5; strip keduanya 3/5 — KEGAGALAN PERTAMA prosedur strip dua-codepoint; penyebab U+0621 vs U+0654+tatweel pada *al-ākhir* (4:38 #11, 4:39 #7); normalisasi U+0621→U+0654 + strip → 5/5.
- **D-5770** — Bayna.co MATI (404, 5.418 byte); morfologi bersandar pada QAC + Quran.com API v4.
- **D-5771** — Batas mushaf: halaman 85 dibuka 4:38; rubʿ 34 dibuka 4:36 (QC + AQC sepakat 5/5).
- **D-5772** — Transliterasi SKB 1987 §3.1; verifikasi 95/95 kata, 0 apostrof tersisa.
- **D-5773** — QAC 95/95, bad = [].
- **D-5774** — Komposisi 70 berkonten (59 T + 11 D) + 25 fungsi = 95.
- **D-5775** — Komposisi per ayat §4.2.
- **D-5776** — Lokus DRAF 11 (ʾ-l-h ×8, n-w-s ×2, sh-ṭ-n ×1).
- **D-5777** — EMPAT akar baru (j-w-r, f-kh-r, q-r-n, th-q-l); total akar lab 597 (587 T, 10 D).
- **D-5778** — 48 akar berbeda, 51 lema; 3 akar berlema ganda.
- **D-5779** — Ẓarf: tidak ada saksi baru; berikutnya tetap 121; *ladunhu* 4:40:13 N berakar; *dhī* 4:36:14 N tanpa akar → fungsi.
- **D-5780** — Keputusan lema §4.6.
- **D-5781** — D-1503 tidak berubah (98/773 strip-۞; 97/772 keep-۞).
- **D-5782** — Verifikasi morfologi §4.7 (mismatch 0; akar baru 0-hit).
- **D-5783** — Hamka proper per segmen §5.1.
- **D-5784** — Hamka proper total 37.824 kar.
- **D-5785** — Hamka halaman ≈1211–1223 (DRAF); tag pangkal ayat; "901 Tafsir Al-Azhar" 0; "177 ayat" 0 di wilayah.
- **D-5786** — Derau Hamka: 4:39 = 865; 4:36–38, 4:40 = 0.
- **D-5787–D-5791** — Ringkasan Hamka 4:36–4:40 (§5.1).
- **D-5792** — Mishbah proper per blok §5.2.
- **D-5793** — Mishbah proper total 20.698 kar; komentar 19.438 kar.
- **D-5794** — KELOMPOK VI (AYAT 36–43) dibuka di 4:36.
- **D-5795** — Folio Mishbah DRAF (434 / 440 / 441 / 443 / 445 / 446; ±1).
- **D-5796** — Terjemahan Mishbah: tr36 375 / tr37 228 / tr38 253 / tr39 205 / tr40 199 — SEMUA ADA.
- **D-5797** — Derau Mishbah per blok §5.2.
- **D-5798–D-5802** — Ringkasan Mishbah 4:36–4:40 (§5.2).
- **D-5803** — Celah D-5735 TIDAK berlanjut (blok 36–40 lengkap; segmen pdftotext 449–450 kosong = kegagalan ekstraksi).
- **D-5804** — Tahlili 24.003 kar; Arab 2.707 kar.
- **D-5805** — Ringkasan Tahlili §5.3.
- **D-5806** — Wajiz 3.151 kar; Ringkas 3.161 kar.
- **D-5807** — Ringkas = Wajiz verbatim 5/5; XML dump 0.
- **D-5808** — F-334 = 20 (4:39 = 1; 4:36–38, 4:40 = 0).
- **D-5809** — Ringkasan Wajiz §5.4.
- **D-5810** — Jalalayn 2.916 kar; Mokhtasar 2.488 kar.
- **D-5811** — Qiraat DRAF (Jalalayn 4:40 *taku* tammah + *yuḍāʿifuhā* tanpa tasydid).
- **D-5812** — Ringkasan Mokhtasar §5.5.
- **D-5813** — D-1472 = 274/274 strong.
- **D-5814** — Pola Shihab VARIAN LEMAH (catatan "( 1)" hanya di 4:38; rasio 1,26–2,27×; temuan DRAF).
- **D-5815** — E8 tetap TERBUKA s.d. 4:40.
- **D-5816** — Asbab: ada klaim formal; semua TAHAN DRAF; D-4646 tidak disentuh.
- **D-5817** — Paralelisme §8 (98 frasa unik; D-1503 tidak berubah).
- **D-5818** — D-48 tetap KONFLIK.
- **D-5819** — D-3902/D-3903 tetap TERBUKA.
- **D-5820** — D-4646 (asbab 3:161) tidak disentuh.
- **D-5821** — Celah Mishbah 4:154–176 (D-5330) dikunci ulang.
- **D-5822** — Equran tidak tersedia untuk Surah 4.
- **D-5823** — Matn Arab rusak OCR Hamka segmen 4:36 (tidak dikutip sebagai teks Hamka).
- **D-5824** — Rujukan Hamka 4:36 "Surat 13 ar-Ra'ad, ayat 38" (ayat tenteram hati = 13:28) — TAHAN DRAF.
- **D-5825** — Kutipan Abduh/Ridha di Mishbah 36 menyebut "QS 4:35" — kemungkinan salah ketik/OCR untuk 4:36, TAHAN DRAF.
- **D-5826** — Rujukan Mishbah 38 "QS al-An'am [6]: 12" (ayat setan manusia/jin = 6:112) — TAHAN DRAF.

---

## §8. Paralelisme

**D-1503 TIDAK BERUBAH (D-5781):** strip-۞ 98/773; keep-۞ 97/772; kelima ayat grup ukuran 1.

**Frasa unik (2–3 kata): 98** — 4:36 = 13 ×2-kata + 20 ×3-kata; 4:37 = 3 + 5; 4:38 = 9 + 12; 4:39 = 6 + 11; 4:40 = 8 + 11. **Total 39 ×2-kata + 59 ×3-kata = 98.** **Frasa maksimal unik 4+ = 5** — kelima ayat utuh (4:36 = 32 kata; 4:37 = 15; 4:38 = 18; 4:39 = 15; 4:40 = 15).

**Tautan lintas ayat (2–3 kata; daftar lengkap di `paralel-4-36-40.out`).** Yang paling penting: *tushrikū bihi shayan* / *bihi shayan wabil-wālidayni* / *shayan wabil-wālidayni iḥsānan* 4:36 ↔ 6:151 (2 ayat — rangkaian perintah yang sama); *l-qurbā wal-yatāmā wal-masākīni* 4:36 ↔ 2:83, 2:177, 4:8, 8:41, 59:7 (6 ayat — daftar penerima kebaikan); *lā yuḥibbu man kāna* / *yuḥibbu man* 4:36 ↔ 4:107 (2 ayat — penutup yang sama); *alladhīna yabkhalūna wayamurūna l-nāsa bil-bukhli* 4:37 ↔ 57:24 (2 ayat — 4 kata, paralel terkuat rentang ini); *mā ātāhumu l-lahu* 4:37 ↔ 4:54, 9:59 (3 ayat); *l-lahu min faḍlihi* 4:37 ↔ 10 ayat (2:90, 3:170, 3:180, 4:32, 4:37, 4:54, 9:28, 9:59, 24:32, 24:33); *yuʾminūna bil-lahi walā bil-yawmi l-ākhiri* 4:38 ↔ 9:29 (2 ayat — 4 kata, formula "tidak beriman kepada Allah dan hari akhir" yang sama); *riāa l-nāsi walā* 4:38 ↔ 2:264 (2 ayat); *bil-lahi wal-yawmi l-ākhiri* 4:39 ↔ 19 ayat (2:62, 2:126, 2:177, 2:228, 2:232, 2:264, 3:114, 4:39, 4:59, 4:162, 5:69, 9:18, 9:19, 9:44, 9:45, 9:99, 24:2, 58:22, 65:2); *l-laha lā yaẓlimu* 4:40 ↔ 10:44 (2 ayat); *mithqāla dharratin* 4:40 ↔ 10:61, 34:3, 34:22, 99:7, 99:8 (6 ayat); *min ladunhu* 4:40 ↔ 18:2 (2 ayat); *ajran ʿaẓīman* 4:40 ↔ 9 ayat (4:67, 4:74, 4:95, 4:114, 4:146, 4:162, 33:29, 48:10); *inna l-laha* 4:36 ↔ 4:40 (243 ayat); *l-laha lā* 4:36 ↔ 4:40 (63 ayat); *inna l-laha lā* 4:36 ↔ 4:40 (30 ayat); *wakāna l-lahu* 4:39 ↔ 40 ayat. Tautan internal rentang: *inna l-laha* 4:36 ↔ 4:40; *l-laha lā* 4:36 ↔ 4:40; *inna l-laha lā* 4:36 ↔ 4:40; *l-laha kāna* tidak ada pada rentang ini (tidak seperti 4:32–4:35).

---

## §9. Keputusan koordinator (DIKUNCI)

- **Nomor D berikutnya: D-5827.** Rentang ini memakai D-5757–D-5826 (70 nomor).
- **Saksi ẓarf bebas berikutnya: 121** (TIDAK ADA saksi baru pada rentang ini).
- **Kumulatif yang dikunci:** Surah 4 s.d. 4:40 = **988 token**; Juz 4 FINAL = **2.606**; Juz 5 s.d. 4:40 = **386**; total lab = **10.585 + 29 kata Fatihah**; total akar lab = **597 (587 TERVALIDASI, 10 DRAF)**; D-1472 = **274/274 strong**; D-1503 = 98/773, 97/772 (TIDAK BERUBAH); F-334 = **20** (NAIK dari 19); E8 tetap **TERBUKA**; D-48 tetap **KONFLIK**; D-3902/D-3903 tetap **TERBUKA**; Bimas gagal ke-48, lubang **225 ayat (3:16–200 + 4:1–40)**; Bayna.co **MATI** (404).
- **Serah terima ke rentang 4:41–45:** segmen Hamka 4:40 berakhir di offset norm 1382919 sesudah penutup kutipan "(ayat 41)."; Mishbah AYAT 41 dimulai di mentah 964109 (folio DRAF 446); KELOMPOK VI (AYAT 36–43) berlanjut; rukuk 67, halaman 85, hizb 9, rubʿ 34, juz 5 berlanjut.
- **Tidak ada perubahan pada dossier 4:31–35** (D-5689–D-5756 tetap sebagai putusan rentang lalu).
