# Dossier QS 4 An-Nisa' 4:146–150

**Rentang:** 4:146–150 (5 ayat) · **Juz:** 5 (146–147) → 6 (148–150) · **Surah:** An-Nisa' (4)
**Tanggal kerja:** 2 Desember 2026 · **Status:** SELESAI (dossier) — crosscheck BELUM DIKIRIM

## §1 Pendahuluan

Rentang ini menutup blok munafik 4:136–145 dan membuka blok baru: ayat 146 (tawbah munafik — empat syarat: tawbah, *iṣlāḥ*, berpegang teguh, ikhlas — disambut bersama mukminin), 147 (apa gunanya Allah mengazab orang yang bersyukur dan beriman), 148 (Allah tidak suka *jahr as-sū'* — penyebaran kata buruk secara terang-terangan — kecuali oleh yang teraniaya), 149 (menyatakan/menyembunyikan kebaikan, memaafkan kejahatan), 150 (orang yang kafir kepada Allah dan rasul-rasul-Nya dan mengambil jalan tengah). **Juz 6 dimulai di 4:148** — mushaf standar dan Hamka sepakat; KELOMPOK XVII Mishbah juga dimulai di 148. Rentang ini adalah rentang pertama sejak celah D-7093 yang **sebagian lolos dari celah**: Mishbah 146–147 tetap TIDAK ADA, tetapi Mishbah 148, 149, dan 150–151 ADA — sehingga F-334 dapat diukur lagi untuk pertama kalinya (90 → 95). Hamka + Tahlili + Wajiz + Jalalayn + Mokhtasar dikerjakan penuh.

**Ringkasan angka rentang ini:**

| Ukuran | Nilai |
|---|---|
| Token (NTOK) | 18 / 11 / 14 / 14 / 22 = **79** |
| Karakter Arab (Tanzil) | 189 / 99 / 113 / 102 / 211 = **714** |
| Akar berbeda | 34 (38 lema; 4 akar berlema ganda) |
| Akar BARU | **0** |
| Total akar lab | **645** (635 TERVALIDASI, 10 DRAF) — tidak berubah |
| Lokus DRAF | **10** (ʾ-l-h ×10) |
| Saksi ẓarf BARU | **150** (*bayna* 4:150:9), **151** (*bayna* 4:150:20); bebas berikutnya **152** |
| Waqf | 4 (ۖ ×1, ۚ ×2, ۞ ×1); kumulatif total **931**; Surah 4 s.d. 4:150 = **225** |
| Mushaf | halaman **101** (146–147) → **102 BARU** (148–150); rukuk **82**; hizb 10 → **11 BARU**; rubʿ 40 → **41 BARU**; juz 5 → **6 BARU** mulai 4:148 |
| F-334 | **95** (90 + 5: 148→1, 149→4, 150→0; 146–147 tidak dapat diukur) |
| D-1472 | **383/384** strong (379+4; 150 tidak strong — selisih hanya koma penutup Muntakhab) |
| D-1503 | **tidak berubah** (98/773, 97/772) |
| Bimas | **gagal ke-70**; lubang **335 ayat** (3:16–200 + 4:1–150) |
| Bayna.co | MATI (404; md5 BERBEDA lagi) |
| Nomor D | **D-7182–D-7242** (61 butir); berikutnya **D-7243** |

## §2 Metode

Sama seperti rentang lalu (dossier 4:141–145), dengan penekanan:

- **Teks Arab HANYA dari** `hidden_files/tanzil/quran-uthmani-txt2.txt`, diverifikasi SHA-256 byte-per-byte per ayat; salinan warisan tidak dipercaya, tidak ada transkripsi tangan. Berkas Tanzil SHA-256: `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (COCOK).
- **NTOK** dihitung sendiri dari Tanzil dan disilang QC v4 SEBELUM fetch QAC. QAC Leeds `wordmorphology.jsp` per lokus (79/79, bad = []), mentah disimpan di `qac-4-146-150/`, diparse ke `morph-rows-4-146-150.json`.
- **Terjemahan:** Kemenag 2019 + Saheeh International. Bimas dibaca langsung dan bukti gagalnya disimpan (403 terus). Quran.com resource 33 (R33) adalah redaksi ketiga, bukan Bimas 2019 — §3.5 diberi label DRAF. Transliterasi SKB 1987.
- **Tafsir** Hamka/Quraish Shihab/Kemenag diringkas dengan kata sendiri; uraian tafsir kosong TIDAK diisi dari tafsir lain. Status TERVALIDASI/DRAF per akar. Saksi ẓarf per-lokus (preseden B2). Asbab TAHAN DRAF bila belum terverifikasi dari sumber primer. Qiraat selain Hafs DRAF tanpa tabel varian (pola grep mencakup "membaca" selain "dibaca"). Akar baru diverifikasi 0-hit pola eksak `| akar |` atas seluruh berkas .md di hidden_files (831 berkas).
- **F-334** metode TERKUNCI (sensitif-tanda-baca, atas blok Mishbah UTUH termasuk terjemahan dan komentar — jangan hitung ulang rentang lalu). **Folio Mishbah** pakai rantai ff sebagai angka kerja DRAF; konflik D-6200 tidak dicoba diperbaiki. **Normalisasi AQC** U+0621→U+0654 hanya per-lokus, tidak pernah global (D-5839/D-6039). Prosedur strip AQC: strip U+06ED + U+06E2; difflib autojunk=False.
- **Koordinat Hamka** dilaporkan NORM + RAW; NORM = len(norm(raw[:off])) dengan norm = collapse whitespace (re.sub(r'-\s*\n\s*','',s) lalu re.sub(r'\s+',' ',s) lalu strip). Berkas `hamka02.txt` TIDAK pernah dire-OCR. Sebelum menyimpulkan batas manual/ketiadaan tag, periksa (a) varian garbled, (b) tag "(ayat NNN)" sebagai jangkar alternatif, (c) tag TERBELAH BARIS.
- **Konvensi batas Hamka D-7165 (putusan koordinator, WAJIB):** batas segmen = tag_end+1, yaitu posisi pertama SETELAH tag jangkar + titik penutupnya — BUKAN awal tag. Diterapkan untuk semua batas di rentang ini.
- Perintah verifikasi exit-code-safe (`grep -c ... || true`, `diff ... || true` bila perbedaan diharapkan); nilai dari hitungan/output, bukan exit code.

## §3 Teks dan terjemahan

### §3.1 Teks Arab (Tanzil) + transliterasi SKB 1987

**4:146** — NTOK 18 (19 segmen − 1 waqf mandiri − 0 basmalah); 189 kar; SHA-256 `a001fe5853dc0474a857016eb4b2360721727b7ff5fa67be4eae331376400081`.

> إِلَّا ٱلَّذِينَ تَابُوا۟ وَأَصْلَحُوا۟ وَٱعْتَصَمُوا۟ بِٱللَّهِ وَأَخْلَصُوا۟ دِينَهُمْ لِلَّهِ فَأُو۟لَٰٓئِكَ مَعَ ٱلْمُؤْمِنِينَ ۖ وَسَوْفَ يُؤْتِ ٱللَّهُ ٱلْمُؤْمِنِينَ أَجْرًا عَظِيمًا

*illā alladhīna tābū wa-aṣlaḥū wa-iʿ'taṣamū bil-lahi wa-akhlaṣū dīnahum lillahi fa-ulāika maʿa l-mu'minīna wasawfa yu'ti l-lahu l-mu'minīna ajran ʿaẓīman*

**4:147** — NTOK 11 (12 − 1 − 0); 99 kar; SHA-256 `937629fc4e3dcd2fa32b173e7414546908d535cb0e1b85f2d972f6a81205002d`.

> مَّا يَفْعَلُ ٱللَّهُ بِعَذَابِكُمْ إِن شَكَرْتُمْ وَءَامَنتُمْ ۚ وَكَانَ ٱللَّهُ شَاكِرًا عَلِيمًا

*mā yafʿalu l-lahu biʿadhābikum in shakartum waāmantum wakāna l-lahu shākiran ʿalīman*

**4:148** — NTOK 14 (16 − 2 − 0; ۞ di awal ayat dihitung sebagai segmen mandiri); 113 kar; SHA-256 `f4735ccbf4b45473bae55a442d283e263cd9d0e940468b737a42d789fd2edef4`.

> ۞ لَّا يُحِبُّ ٱللَّهُ ٱلْجَهْرَ بِٱلسُّوٓءِ مِنَ ٱلْقَوْلِ إِلَّا مَن ظُلِمَ ۚ وَكَانَ ٱللَّهُ سَمِيعًا عَلِيمًا

*lā yuḥibbu l-lahu l-jahra bil-sūi mina l-qawli illā man ẓulima wakāna l-lahu samīʿan ʿalīman*

**4:149** — NTOK 14 (14 − 0 − 0); 102 kar; SHA-256 `6ba3c46151bd457e629afb95c4dec5b3fb68a757db91c8417675e3fa7258cf36`.

> إِن تُبْدُوا۟ خَيْرًا أَوْ تُخْفُوهُ أَوْ تَعْفُوا۟ عَن سُوٓءٍ فَإِنَّ ٱللَّهَ كَانَ عَفُوًّا قَدِيرًا

*in tub'dū khayran aw tukh'fūhu aw taʿfū ʿan sūin fa-inna l-laha kāna ʿafuwwan qadīran*

**4:150** — NTOK 22 (22 − 0 − 0); 211 kar; SHA-256 `25574c4fe522d7c4546de65e545e43a02d0b664c812660b729c6848b2a492e00`.

> إِنَّ ٱلَّذِينَ يَكْفُرُونَ بِٱللَّهِ وَرُسُلِهِۦ وَيُرِيدُونَ أَن يُفَرِّقُوا۟ بَيْنَ ٱللَّهِ وَرُسُلِهِۦ وَيَقُولُونَ نُؤْمِنُ بِبَعْضٍ وَنَكْفُرُ بِبَعْضٍ وَيُرِيدُونَ أَن يَتَّخِذُوا۟ بَيْنَ ذَٰلِكَ سَبِيلًا

*inna alladhīna yakfurūna bil-lahi warusulihi wayurīdūna an yufarriqū bayna l-lahi warusulihi wayaqūlūna nu'minu bibaʿḍin wanakfuru bibaʿḍin wayurīdūna an yattakhidhū bayna dhālika sabīlan*

**Kumulatif:** Surah 4 s.d. 4:150 = **3.231 token** (3.152 + 79); Juz 5 s.d. 4:147 = **2.579** (2.550 + 29); Juz 6 s.d. 4:150 = **50** (14 + 14 + 22); total lab = **12.828 + 29 kata Fatihah** (12.749 + 79). Total karakter Arab rentang ini 714 kar.

**Transliterasi:** 0 divergensi vs bentuk token QAC di luar hifen/apostrof/hamzah/ā-Allāh. Koreksi terhadap keluaran mentah skrip `translit-4-146-150.py`: skrip menghasilkan `wa-ʿtaṣamū` untuk 146:5 — dipakai bentuk QAC *wa-iʿ'taṣamū*; skrip menghasilkan `fa-ūlāʾika` untuk 146:10 — dipakai *fa-ulāika*; skrip menghasilkan `yuʾti` untuk 146:14 — dipakai *yu'ti*; skrip menghasilkan `llāhu/llāhi` — dipakai *l-lahu/l-lahi* (preseden 131:30); skrip menghasilkan `bil-sūʾi` untuk 148:5 — dipakai *bil-sūi*; skrip menghasilkan `tubdū/tukhfūhu/sūʾin` untuk 149:2/5/9 — dipakai *tub'dū/tukh'fūhu/sūin*; skrip menghasilkan `nuʾminu` untuk 150:13 — dipakai *nu'minu*; skrip menghasilkan `lillāhi` untuk 146:9 — dipakai *lillahi*. (D-7182–D-7188)

**Waqf rentang ini:** 4 tanda — ۖ ×1 (146:11), ۚ ×2 (147:7, 148:9), ۞ ×1 (148 awal). Kumulatif total s.d. 4:150 = **931** (ۛ 4 / ۖ 277 / ۗ 233 / ۚ 366 / ۙ 6 / ۞ 39 / ۘ 6); Surah 4 saja s.d. 4:150 = **225** (221 + 4). Tidak ada codepoint baru vs Surah 2. (D-7189)

### §3.2 Codepoint per kata (Tanzil)

| Ayat | syaddah | dagger-alif | waslah | maddah | sukun | U+06DF | fathatan | kasratan | U+06E6 | U+0621 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4:146 | 5 | 1 | 6 | 1 | 11 | 5 | 2 | 0 | 0 | 0 |
| 4:147 | 3 | 0 | 2 | 0 | 5 | 0 | 2 | 0 | 0 | 1 |
| 4:148 | 6 | 0 | 5 | 1 | 4 | 0 | 2 | 0 | 0 | 1 |
| 4:149 | 3 | 0 | 1 | 1 | 6 | 2 | 3 | 1 | 0 | 1 |
| 4:150 | 6 | 1 | 3 | 0 | 7 | 2 | 1 | 2 | 2 | 0 |
| **Total** | **23** | **2** | **17** | **3** | **33** | **9** | **10** | **3** | **2** | **3** |

Rincian per kata (lokus QAC) — 4:146: kata 1 syaddah×1; 2 syaddah×1 waslah×1; 3 U+06DF×1; 4 sukun×1 U+06DF×1; 5 waslah×1 sukun×1 U+06DF×1; 6 syaddah×1 waslah×1; 7 sukun×1 U+06DF×1; 8 sukun×1; 9 syaddah×1; 10 dagger-alif×1 maddah×1 U+06DF×1; 12 waslah×1 sukun×2; 13 sukun×1; 14 sukun×1; 15 syaddah×1 waslah×1; 16 waslah×1 sukun×2; 17 sukun×1 fathatan×1; 18 fathatan×1. — 4:147: kata 1 syaddah×1; 2 sukun×1; 3 syaddah×1 waslah×1; 4 sukun×1; 6 sukun×2; 7 sukun×1 U+0621×1; 9 syaddah×1 waslah×1; 10 fathatan×1; 11 fathatan×1. — 4:148: kata 1 syaddah×1; 2 syaddah×1; 3 syaddah×1 waslah×1; 4 waslah×1 sukun×2; 5 syaddah×1 waslah×1 maddah×1 U+0621×1; 7 waslah×1 sukun×2; 8 syaddah×1; 12 syaddah×1 waslah×1; 13 fathatan×1; 14 fathatan×1. — 4:149: kata 2 sukun×1 U+06DF×1; 3 sukun×1 fathatan×1; 4 sukun×1; 5 sukun×1; 6 sukun×1; 7 sukun×1 U+06DF×1; 9 maddah×1 kasratan×1 U+0621×1; 10 syaddah×1; 11 syaddah×1 waslah×1; 13 syaddah×1 fathatan×1; 14 fathatan×1. — 4:150: kata 1 syaddah×1; 2 syaddah×1 waslah×1; 3 sukun×1; 4 syaddah×1 waslah×1; 5 U+06E6×1; 8 syaddah×1 U+06DF×1; 9 sukun×1; 10 syaddah×1 waslah×1; 11 U+06E6×1; 13 sukun×1; 14 sukun×1 kasratan×1; 15 sukun×1; 16 sukun×1 kasratan×1; 19 syaddah×1 U+06DF×1; 20 sukun×1; 21 dagger-alif×1; 22 fathatan×1. (D-7190)

### §3.3 Bimas (Kemenag 2019) — GAGAL ke-70

Bimas **gagal ke-70**. API masih 403 (34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — identik dengan rentang-rentang lalu); shell situs/api-v1 4.999 byte (md5 `1caa43f0912bba57f94bc772dec7c13a` — identik). Bukti disimpan: `bimas-4-146-webapi-verses.json`, `bimas-4-146-webapi-quran.json`, `bimas-4-146-attempt.json`, `bimas-quran-4-146-attempt.json`, `bimas-site-4-attempt-146-150.html`. **Lubang kini 335 ayat** (3:16–200 + 4:1–150; 330 + 5). Terjemahan Kemenag 2019 untuk rentang ini tetap TIDAK dapat dibaca dari sumber primernya; §3.5 memakai R33 sebagai redaksi ketiga dan diberi label DRAF. (D-7191)

Bayna.co **MATI**: 404, 5.419 byte, md5 `38e981bbc172129d12abc6668e08677d` — BERBEDA lagi dari rentang lalu (`af56f6dc67253cc42bd9da24ff8e645c` pada 4:141–145). Bukti: `bayna-4-146-150.html`. (D-7192)

### §3.4 Saheeh International (Quran.com API v4, translation 20)

Mentah **846 kar**; bersih sesudah strip `<sup>` **788 kar** (208 / 135 / 121 / 117 / 207). `<sup>` 2 (4:147, foot_note 196154; 4:149, foot_note 196155).

**4:146** (208 kar): "Except for those who repent, correct themselves, hold fast to Allāh, and are sincere in their religion for Allāh, for those will be with the believers. And Allāh is going to give the believers a great reward."

**4:147** (135 kar): "What would Allāh do with [i.e., gain from] your punishment if you are grateful and believe? And ever is Allāh Appreciative and Knowing."

**4:148** (121 kar): "Allāh does not like the public mention of evil except by one who has been wronged. And ever is Allāh Hearing and Knowing."

**4:149** (117 kar): "If [instead] you show [some] good or conceal it or pardon an offense - indeed, Allāh is ever Pardoning and Competent."

**4:150** (207 kar): "Indeed, those who disbelieve in Allāh and His messengers and wish to discriminate between Allāh and His messengers and say, \"We believe in some and disbelieve in others,\" and wish to adopt a way in between -" (D-7193)

Catatan: Saheeh 150 berakhir dengan strip (kalimat bersambung ke ayat berikut) — dicatat apa adanya, bukan kesalahan; sama seperti 142 dan 145 pada rentang lalu.

### §3.5 Kemenag 2019 vs pra-2019 — DRAF

**§3.5 ini DRAF.** Bimas gagal (lihat §3.3), sehingga terjemahan Kemenag 2019 TIDAK dapat dibaca dari sumber primernya. Yang dibandingkan di sini adalah Quran.com resource 33 (R33, redaksi ketiga) dengan terjemahan pra-2019 (AlQuranCloud `id.indonesian`). R33 BUKAN Bimas 2019.

**R33:** mentah **1.118 kar** (324 / 134 / 180 / 148 / 332); bersih sesudah strip `<sup>` **1.002 kar** (295 / 105 / 151 / 148 / 303). `<sup>` 4 (146×1 foot_note 135187; 147×1 foot_note 135188; 148×1 foot_note 135189; 150×1 foot_note 135190).

**Pra-2019:** **1.082 kar** (291 / 118 / 155 / 157 / 361).

**Rasio difflib** R33 vs pra-2019 (kata-per-kata, autojunk=False): **0,7317 / 0,7500 / 0,7442 / 0,6154 / 0,6506**.

**Teks R33 (bersih):**

**4:146** (295 kar): "kecuali orang-orang yang bertobat dan memperbaiki diri dan berpegang teguh pada (agama) Allah dan dengan tulus ikhlas (menjalankan) agama mereka karena Allah. Maka mereka itu bersama-sama orang-orang yang beriman dan kelak Allah akan memberikan pahala yang besar kepada orang-orang yang beriman."

**4:147** (105 kar): "Allah tidak akan menyiksamu, jika kamu bersyukur dan beriman. Dan Allah Maha Mensyukuri, Maha Mengetahui."

**4:148** (151 kar): "Allah tidak menyukai perkataan buruk, (yang diucapkan) secara terus terang kecuali oleh orang yang dizalimi. Dan Allah Maha Mendengar, Maha Mengetahui."

**4:149** (148 kar): "Jika kamu menyatakan sesuatu kebajikan, menyembunyikannya atau memaafkan sesuatu kesalahan (orang lain), maka sungguh, Allah Maha Pemaaf, Mahakuasa."

**4:150** (303 kar): "Sesungguhnya orang-orang yang ingkar kepada Allah dan Rasul-rasul-Nya, dan bermaksud membeda-bedakan antara (keimanan kepada) Allah dan Rasul-rasul-Nya, dengan mengatakan, \"Kami beriman kepada sebagian dan kami mengingkari sebagian (yang lain),\" serta bermaksud mengambil jalan tengah (iman atau kafir),"

**Teks pra-2019:**

**4:146** (291 kar): "Kecuali orang-orang yang taubat dan mengadakan perbaikan dan berpegang teguh pada (agama) Allah dan tulus ikhlas (mengerjakan) agama mereka karena Allah. Maka mereka itu adalah bersama-sama orang yang beriman dan kelak Allah akan memberikan kepada orang-orang yang beriman pahala yang besar."

**4:147** (118 kar): "Mengapa Allah akan menyiksamu, jika kamu bersyukur dan beriman? Dan Allah adalah Maha Mensyukuri lagi Maha Mengetahui."

**4:148** (155 kar): "Allah tidak menyukai ucapan buruk, (yang diucapkan) dengan terus terang kecuali oleh orang yang dianiaya. Allah adalah Maha Mendengar lagi Maha Mengetahui."

**4:149** (157 kar): "Jika kamu melahirkan sesuatu kebaikan atau menyembunyikan atau memaafkan sesuatu kesalahan (orang lain), maka sesungguhnya Allah Maha Pemaaf lagi Maha Kuasa."

**4:150** (361 kar): "Sesungguhnya orang-orang yang kafir kepada Allah dan rasul-rasul-Nya, dan bermaksud memperbedakan antara (keimanan kepada) Allah dan rasul-rasul-Nya, dengan mengatakan: \"Kami beriman kepada yang sebahagian dan kami kafir terhadap sebahagian (yang lain)\", serta bermaksud (dengan perkataan itu) mengambil jalan (tengah) di antara yang demikian (iman atau kafir),"

**Perbedaan pokok R33 vs pra-2019 per ayat:**

- **146:** R33 "bertobat dan memperbaiki diri" vs pra "taubat dan mengadakan perbaikan"; R33 "dengan tulus ikhlas (menjalankan)" vs pra "tulus ikhlas (mengerjakan)"; R33 "Maka mereka itu bersama-sama orang-orang yang beriman" vs pra "Maka mereka itu adalah bersama-sama orang yang beriman".
- **147:** R33 kalimat berita "Allah tidak akan menyiksamu, jika kamu bersyukur dan beriman" vs pra kalimat tanya "Mengapa Allah akan menyiksamu, jika kamu bersyukur dan beriman?"; R33 "Maha Mensyukuri, Maha Mengetahui" vs pra "Maha Mensyukuri lagi Maha Mengetahui".
- **148:** R33 "perkataan buruk" vs pra "ucapan buruk"; R33 "orang yang dizalimi" vs pra "orang yang dianiaya"; R33 "Dan Allah Maha Mendengar, Maha Mengetahui" vs pra "Allah adalah Maha Mendengar lagi Maha Mengetahui".
- **149:** R33 "menyatakan sesuatu kebajikan" vs pra "melahirkan sesuatu kebaikan"; R33 "maka sungguh, Allah Maha Pemaaf, Mahakuasa" vs pra "maka sesungguhnya Allah Maha Pemaaf lagi Maha Kuasa".
- **150:** R33 "orang-orang yang ingkar" vs pra "orang-orang yang kafir"; R33 "membeda-bedakan" vs pra "memperbedakan"; R33 "Kami beriman kepada sebagian dan kami mengingkari sebagian (yang lain)" vs pra "Kami beriman kepada yang sebahagian dan kami kafir terhadap sebahagian (yang lain)"; R33 "mengambil jalan tengah (iman atau kafir)" vs pra "mengambil jalan (tengah) di antara yang demikian (iman atau kafir)".

**Tanda akhir ayat R33 vs pra-2019:** 146 "." vs "." (sama); 147 "." vs "." (sama); 148 "." vs "." (sama); 149 "." vs "." (sama); **150 "," vs "," (sama — keduanya berakhir koma, kalimat bersambung ke 151)**. Tidak ada perbedaan tanda akhir ayat di rentang ini; verifikasi akhir terhadap cetak Kemenag 2019 menunggu Bimas hidup kembali. (D-7194–D-7198)

### §3.6 QC v4 + AQC + batas mushaf

**QC v4** (Quran.com `text_uthmani` vs Tanzil, kata-per-kata): kata murni **COCOK 5/5**; strict **4/5** (hanya 146 berbeda — tatweel); **5/5 sesudah strip tatweel**. Tatweel QC total **1** vs Tanzil 0 — 146 kata 10 (*fa-ulāika*). (D-7199)

**AQC** (AlQuranCloud `quran-uthmani` vs Tanzil — dipakai HANYA sebagai pembanding ortografi, bukan sumber Arab): U+06ED total **3 vs Tanzil 0**; U+06E2 **3 vs 0**; U+06E6 **2=2**; tatweel 0=0; U+0621 **3=3**; U+0654 0=0; U+06DF 9=9. **Strip-U+06ED saja 3/5** (146, 147, 148); **strip-06ED+06E2 5/5** (+tatweel 5/5). Residu pasca-strip: **kosong 5/5**. Tidak ada normalisasi per-lokus yang diperlukan. (D-7200)

**Ilustrasi kelima belas aturan D-5839/D-6039:** normalisasi satu-arah U+0621→U+0654 pada sisi AQC saja secara GLOBAL akan MERUSAK 3 lokus yang kedua sumbernya sudah sepakat pada U+0621: 147:7 *waāmantum*, 148:5 *bil-sūi*, 149:9 *sūin*. (Catatan teknis: skrip analisis melaporkan lokus rusak 148 sebagai "kata 6" pada indeks split AQC — itu lokus QAC 148:5, karena split AQC menghitung ۞ awal ayat sebagai kata tersendiri.) Normalisasi hanya per-lokus, tidak pernah global. (D-7201)

**Batas mushaf** (QC + AQC sepakat **5/5**): halaman **101** (146–147), **halaman 102 BARU** (148–150); rukuk **82** (kelima ayat); hizb **10** (146–147) → **hizb 11 BARU** (148–150); rubʿ **40** (146–147) → **rubʿ 41 BARU** (148–150); juz **5** (146–147) → **juz 6 BARU mulai 4:148**. (D-7202)

## §4 Morfologi (QAC Leeds, 79/79)

QAC Leeds `wordmorphology.jsp` per lokus: **79/79 diambil, bad = []**. Komposisi: **58 berkonten (48 TERVALIDASI + 10 DRAF) + 21 fungsi = 79**. Per ayat: 146 — 13 (10T+3D) + 5; 147 — 9 (7T+2D) + 2; 148 — 10 (8T+2D) + 4; 149 — 9 (8T+1D) + 5; 150 — 17 (15T+2D) + 5. **0 mismatch fungsi-vs-akar; 0 mismatch kata-vs-tokenline** (sesudah menetapkan kata 146:5 pada bentuk tokenline QAC `wa-iʿ'taṣamū` — apostrof sesudah ʿ). (D-7203)

**34 akar berbeda; 38 lema; 4 akar berlema ganda:** ʾ-m-n (*muʾmin* / *ʾāmana*), sh-k-r (*shakara* / *shākir*), q-w-l (*qawl* / *qāla*), ʿ-f-w (*ʿafuww* / *ʿafā*). (D-7204)

**0 akar baru.** Semua 34 akar sudah muncul dengan pola eksak `| akar |` di 831 berkas .md di hidden_files (0-hit: []). **Total akar lab tetap 645 (635 TERVALIDASI, 10 DRAF).** (D-7205)

**Lokus DRAF (10, semua ʾ-l-h):** 146:6, 146:9, 146:15, 147:3, 147:9, 148:3, 148:12, 149:11, 150:4, 150:10. (D-7206)

**Dua saksi ẓarf baru** (nomor baru per lokus, preseden B2): **saksi 150 = *bayna* 4:150:9** (LOC, b-y-n); **saksi 151 = *bayna* 4:150:20** (LOC, b-y-n). Bebas berikutnya **152**. (D-7207–D-7208)

**Bukan saksi:** *maʿa* 146:11 (LOC tanpa akar QAC — fungsi; preseden *maʿakum* 4:141:13, *maʿahum* 4:140:17); *wasawfa* 146:13 (REM fungsi); *fa-inna* 149:10 (RSLT fungsi); *fa-ulāika* 146:10 (REM fungsi). (D-7209)

**Lema tanpa preseden di tabel lalu** (dipakai bentuk QAC): *abdā* (149:2), *akhfā* (149:5), *akhlaṣa* (146:7), *farraqa* (150:8), *iʿtaṣama* (146:5), *jahr* (148:4), *shakara* (147:6), *shākir* (147:10). Preseden yang sudah terverifikasi: *tāba* 4:16:6; *aṣlaḥa* 4:128:13; *dīn* 4:125:3; *ātā* 4:2:1; *ajr* 4:114:25; *ʿaẓīm* 4:13:18; *faʿala* 4:114:18; *ʿadhāb* 4:102:61; *ʿalīm* 4:104:21 (kelas N di sana); *aḥabba* 4:107:10; *sūʾ* 4:110:3; *ẓalama* 4:110:5; *qawl* 4:108:16; *samīʿ* 4:134:13; *qadīr* 4:133:12 (kelas N di sana); *khayr* 4:114:2; *baʿḍ* 4:19:14 (kelas P di sana); *rasūl* 4:13:7; *ʿafuww* 4:43:47; *arāda* 4:88:8 dan 4:144:11; *yu'ti* → *ātā* (bentuk IV). (D-7210)

**Catatan kelas *fa-ulāika* (146:10):** kelas REM (tag pertama QAC). Tabel lalu tidak konsisten: REM (4:17:13, 4:99:1), RSLT (4:69:5, 4:124:11), SUP (4:97:23). Dipakai REM di sini mengikuti preseden terdekat; keputusan penyeragaman ke depan diminta di §9.2. (D-7211)

**Kelas:** berkonten V 24, PN 10, N 18, ADJ 4, LOC 2; fungsi EXP 2, REL 3, REM 2, LOC 1, INTG 1, COND 2, NEG 1, P 2, CONJ 2, RSLT 1, ACC 1, SUB 2, DEM 1. (D-7212)

### Tabel morfologi per lokus

| Lokus | Kata | Lema | Akar | Kelas | Status |
|---|---|---|---|---|---|
| 146:1 | illā | — | — | EXP | fungsi |
| 146:2 | alladhīna | — | — | REL | fungsi |
| 146:3 | tābū | tāba | t-w-b | V | TERVALIDASI |
| 146:4 | wa-aṣlaḥū | aṣlaḥa | ṣ-l-ḥ | V | TERVALIDASI |
| 146:5 | wa-iʿ'taṣamū | iʿtaṣama | ʿ-ṣ-m | V | TERVALIDASI |
| 146:6 | bil-lahi | Allāh | ʾ-l-h | PN | DRAF |
| 146:7 | wa-akhlaṣū | akhlaṣa | kh-l-ṣ | V | TERVALIDASI |
| 146:8 | dīnahum | dīn | d-y-n | N | TERVALIDASI |
| 146:9 | lillahi | Allāh | ʾ-l-h | PN | DRAF |
| 146:10 | fa-ulāika | — | — | REM | fungsi |
| 146:11 | maʿa | — | — | LOC | fungsi |
| 146:12 | l-mu'minīna | muʾmin | ʾ-m-n | N | TERVALIDASI |
| 146:13 | wasawfa | — | — | REM | fungsi |
| 146:14 | yu'ti | ātā | ʾ-t-y | V | TERVALIDASI |
| 146:15 | l-lahu | Allāh | ʾ-l-h | PN | DRAF |
| 146:16 | l-mu'minīna | muʾmin | ʾ-m-n | N | TERVALIDASI |
| 146:17 | ajran | ajr | ʾ-j-r | N | TERVALIDASI |
| 146:18 | ʿaẓīman | ʿaẓīm | ʿ-ẓ-m | ADJ | TERVALIDASI |
| 147:1 | mā | — | — | INTG | fungsi |
| 147:2 | yafʿalu | faʿala | f-ʿ-l | V | TERVALIDASI |
| 147:3 | l-lahu | Allāh | ʾ-l-h | PN | DRAF |
| 147:4 | biʿadhābikum | ʿadhāb | ʿ-dh-b | N | TERVALIDASI |
| 147:5 | in | — | — | COND | fungsi |
| 147:6 | shakartum | shakara | sh-k-r | V | TERVALIDASI |
| 147:7 | waāmantum | ʾāmana | ʾ-m-n | V | TERVALIDASI |
| 147:8 | wakāna | kāna | k-w-n | V | TERVALIDASI |
| 147:9 | l-lahu | Allāh | ʾ-l-h | PN | DRAF |
| 147:10 | shākiran | shākir | sh-k-r | N | TERVALIDASI |
| 147:11 | ʿalīman | ʿalīm | ʿ-l-m | ADJ | TERVALIDASI |
| 148:1 | lā | — | — | NEG | fungsi |
| 148:2 | yuḥibbu | aḥabba | ḥ-b-b | V | TERVALIDASI |
| 148:3 | l-lahu | Allāh | ʾ-l-h | PN | DRAF |
| 148:4 | l-jahra | jahr | j-h-r | N | TERVALIDASI |
| 148:5 | bil-sūi | sūʾ | s-w-ʾ | N | TERVALIDASI |
| 148:6 | mina | — | — | P | fungsi |
| 148:7 | l-qawli | qawl | q-w-l | N | TERVALIDASI |
| 148:8 | illā | — | — | EXP | fungsi |
| 148:9 | man | — | — | REL | fungsi |
| 148:10 | ẓulima | ẓalama | ẓ-l-m | V | TERVALIDASI |
| 148:11 | wakāna | kāna | k-w-n | V | TERVALIDASI |
| 148:12 | l-lahu | Allāh | ʾ-l-h | PN | DRAF |
| 148:13 | samīʿan | samīʿ | s-m-ʿ | N | TERVALIDASI |
| 148:14 | ʿalīman | ʿalīm | ʿ-l-m | ADJ | TERVALIDASI |
| 149:1 | in | — | — | COND | fungsi |
| 149:2 | tub'dū | abdā | b-d-w | V | TERVALIDASI |
| 149:3 | khayran | khayr | kh-y-r | N | TERVALIDASI |
| 149:4 | aw | — | — | CONJ | fungsi |
| 149:5 | tukh'fūhu | akhfā | kh-f-y | V | TERVALIDASI |
| 149:6 | aw | — | — | CONJ | fungsi |
| 149:7 | taʿfū | ʿafā | ʿ-f-w | V | TERVALIDASI |
| 149:8 | ʿan | — | — | P | fungsi |
| 149:9 | sūin | sūʾ | s-w-ʾ | N | TERVALIDASI |
| 149:10 | fa-inna | — | — | RSLT | fungsi |
| 149:11 | l-laha | Allāh | ʾ-l-h | PN | DRAF |
| 149:12 | kāna | kāna | k-w-n | V | TERVALIDASI |
| 149:13 | ʿafuwwan | ʿafuww | ʿ-f-w | N | TERVALIDASI |
| 149:14 | qadīran | qadīr | q-d-r | ADJ | TERVALIDASI |
| 150:1 | inna | — | — | ACC | fungsi |
| 150:2 | alladhīna | — | — | REL | fungsi |
| 150:3 | yakfurūna | kafara | k-f-r | V | TERVALIDASI |
| 150:4 | bil-lahi | Allāh | ʾ-l-h | PN | DRAF |
| 150:5 | warusulihi | rasūl | r-s-l | N | TERVALIDASI |
| 150:6 | wayurīdūna | arāda | r-w-d | V | TERVALIDASI |
| 150:7 | an | — | — | SUB | fungsi |
| 150:8 | yufarriqū | farraqa | f-r-q | V | TERVALIDASI |
| 150:9 | bayna | bayna | b-y-n | LOC | TERVALIDASI (saksi 150) |
| 150:10 | l-lahi | Allāh | ʾ-l-h | PN | DRAF |
| 150:11 | warusulihi | rasūl | r-s-l | N | TERVALIDASI |
| 150:12 | wayaqūlūna | qāla | q-w-l | V | TERVALIDASI |
| 150:13 | nu'minu | ʾāmana | ʾ-m-n | V | TERVALIDASI |
| 150:14 | bibaʿḍin | baʿḍ | b-ʿ-ḍ | N | TERVALIDASI |
| 150:15 | wanakfuru | kafara | k-f-r | V | TERVALIDASI |
| 150:16 | bibaʿḍin | baʿḍ | b-ʿ-ḍ | N | TERVALIDASI |
| 150:17 | wayurīdūna | arāda | r-w-d | V | TERVALIDASI |
| 150:18 | an | — | — | SUB | fungsi |
| 150:19 | yattakhidhū | ittakhadha | ʾ-kh-dh | V | TERVALIDASI |
| 150:20 | bayna | bayna | b-y-n | LOC | TERVALIDASI (saksi 151) |
| 150:21 | dhālika | — | — | DEM | fungsi |
| 150:22 | sabīlan | sabīl | s-b-l | N | TERVALIDASI |

Tabel JSON lengkap: `morph-table-4-146-150.json` (79 baris); baris mentah: `morph-rows-4-146-150.json`.

## §5 Perbandingan tafsir

### §5.1 Hamka (Tafsir Al-Azhar, hamka02.txt; len raw 2.399.280, len norm 2.341.705 — TIDAK berubah)

Konvensi batas D-7165 dipakai untuk semua batas (tag_end+1). Artefak 1-kar tetap ada (iris NORM 1 kar lebih panjang daripada norm(iris RAW) pada kelima segmen — perbedaan spasi awal, seperti rentang lalu). Ekor = matn ayat berikut + tag "(pangkal ayat N+1)." — matn ayat berikut BUKAN bagian tafsir segmennya.

**Segmen 146 (tafsir ayat 148)** — RAW (2135914, 2141905) / NORM (2084262, 2090134); proper RAW 5.832 / NORM 5.713 kar; ekor 129 RAW / 128 norm; header 30: "Surat An-Nisa' (Ayat 148) 1493". (D-7213)

Isi (ringkasan kata sendiri): Allah tidak suka penyebaran kata buruk/kotor/cabul — yang disukai kata sopan yang tidak menyinggung perasaan dan tidak merusak akhlak. Banyak kata yang maknanya dimaklumi tapi tidak boleh diucapkan terus-terang; di situlah batas kesopanan. Al-Qur'an sendiri memilih kata sopan: hubungan suami-isteri, najis, dan buang air disebut "kembali dari kakus" (al-ghā'iṭ). Kisah Zainuddin Labay El-Yunusi: mendirikan Diniyah School Padang Panjang 1916, kesulitan memilih buku Fiqh untuk anak-anak (haid, nifas, mandi junub) lalu mengarang sendiri, dan memisah Diniyah Puteri pimpinan saudarinya Rahmah El-Yunusiyah. Teguran halus dalam pendidikan: ibu marah jangan memaki. Pengecualian bagi yang teraniaya — sekadar perlu, di muka hakim (kaedah *irtikābu akhaff aḍ-ḍararayn* — memilih mudarat yang lebih ringan / dilemma; sidang tertutup). Larangan mencakup suratkhabar, reklame, iklan yang membangkitkan rangsangan. Penutup: Allah Mendengar lagi Mengetahui — banyak kata kotor alamat batin kotor. Ali bin Abi Thalib dua kali melepaskan musuh karena aurat tersingkap (perang Uhud; perang Shiffin melawan Amr bin Ash). Imam Ahmad bin Hanbal dipenjarakan dan dipukuli cemeti di zaman al-Ma'mun/al-Mu'tashim karena menolak "Qur'an makhluk" — doanya hanya agar auratnya tidak terbuka.

**Segmen 147 (tafsir ayat 149)** — RAW (2141905, 2155172) / NORM (2090134, 2103075); proper RAW 12.915 / NORM 12.591 kar; ekor 258 RAW / 255 norm; header 94: 1495, 1497, 1499. Footer di dalam proper (tidak dikurangkan, mengikuti preseden): "1494 Tafsir Al-Azhar (Juzu' 6)" RAW 2140886, "1496…" 2146778, "1498…" 2152811. (D-7214)

Isi: kata baik pun harus memilih tempat dan waktu ("mutiara bagi anjing"); kebaikan kadang lebih berfaedah disembunyikan. Memaafkan cacian lebih tinggi — Allah Pemaaf lagi Kuasa; memaafkan bukan karena lemah. Ali vs orang Yahudi yang meludahinya: tidak jadi membunuh karena marah pribadi. Umar bin Abdul Aziz dipanggil "Majnun!" (orang gila) dan membiarkannya sambil tersenyum. Orang Yahudi mengucapkan "Assamu'alaikum" (semoga kematian menimpamu) dijawab hanya "Wa 'alaikum". Hadith Abu Bakar: malaikat membalas makian selagi ia diam; syaitan masuk setelah ia menjawab. Dua orang berlutut di hadapan Allah di hari Kiamat (qisas akhirat; memberi maaf = harga surga). ar-Razi: tali kebaikan ada dua — ikhlas kepada Allah dan budi baik kepada makhluk (memberi manfaat + menolak mudarat). Ibn Kathir: malaikat pemikul Arasy bertasbih memuji luasnya ampunan Allah. Hadith shahih: sedekah tidak mengurangi harta, memaafkan menambah kemuliaan, tawadhu' diangkat martabatnya. Kesimpulan: jangan mengotori diri dengan mulut gatal; memberi maaf = meniru sifat Allah.

Catatan artefak: blok matn ayat 150–152 yang sangat garbled (kesalahan urutan halaman OCR) muncul di tengah segmen sebelum frasa "Kembali mengenai orang-orang yang kafir!" — bukan bagian tafsir.

**Segmen 148 (tafsir ayat 150)** — RAW (2155172, 2156990) / NORM (2103075, 2104863); proper RAW 1.749 / NORM 1.718 kar; ekor 69 RAW / 69 norm; header 0. (D-7215)

Isi: tiga macam kufur — (1) menolak Allah dan Rasul secara terang (kufur terbesar); (2) percaya Allah lewat akal tetapi menolak wahyu/Rasul — Rasionalisme/Deisme; Aristoteles dengan "Penggerak yang tiada bergerak"; Voltaire (akhir abad 18) sebagai perintis; (3) percaya setengah saja — Yahudi hanya Musa, Nasrani hanya Isa dan menuduh Muhammad nabi palsu — lalu mengambil "jalan tengah" antara iman penuh dan setengah-setengah.

**Segmen 149 (tafsir ayat 151)** — RAW (2156990, 2159100) / NORM (2104863, 2106926); proper RAW 1.899 / NORM 1.854 kar; ekor 211 RAW / 208 norm; header 0. Footer "1500 Tafsir Al-Azhar (Juzu' 6)" ada di kepala segmen (tidak dikurangkan). (D-7216)

Isi: kufur = menolak/menampik kebenaran. Yahudi menuduh Isa anak di luar nikah; menolak Muhammad karena iri hati (Rasul bukan dari Bani Israil) padahal mengakui Allah membelah laut. Nasrani menolak Muhammad padahal Isa memberi kabar gembira tentang Penghibur (Paraclet) sesudahnya, dan justru menuhankan Isa. Azab yang menghinakan bagi mereka; satu-satunya jalan keluar: membuka mata dan hati, jangan membatasi diri.

**Segmen 150 (tafsir ayat 152)** — RAW (2159100, 2168183) / NORM (2106926, 2115673); proper RAW 8.993 / NORM 8.656 kar; ekor 60 RAW / 60 norm; header 30: "Surat An-Nisa' (Ayat 152) 1501". (D-7217)

Isi: agama yang benar — Allah Esa, tanpa anak dan tanpa sekutu; umat manusia satu; Rasul-rasul dari Adam/Nuh melalui Ibrahim, Musa, Isa sampai Muhammad satu misi (membimbing dari kegelapan kepada cahaya); syariat boleh berubah, akidah tidak; semua Rasul sama derajatnya — tidak ada yang dituhankan/disembah atau dihina/dibunuh. Eropa: akal vs kekuasaan Gereja, Perang Salib, prasangka a priori. George Bernard Shaw (Eropa akan menerima Islam sebelum habis abad ke-20); Arthur Koestler (dari materialisme Marxis kembali kepada iman); Svetlana, putri Stalin (meninggalkan Uni Soviet sesudah kematian ayahnya mencari agama); H.G. Wells (satu agama kesatuan). Penutup: Allah Pengampun lagi Penyayang — kesalahan Yahudi, Nasrani, bahkan Muslim nominal yang jauh dari hakikat akan diampuni bila kembali kepada agama yang satu.

Catatan artefak: ekor segmen memuat blok matn ayat 153–159 yang sangat garbled sebelum kutipan bersih matn 153 (artefak OCR seperti segmen 145 pada rentang lalu).

**Total Hamka proper: RAW 31.388 / NORM 30.532 kar; halaman ≈1493–1504+.** Matn ayat berikut dimulai RAW: 149 di 2141776 ("Jika kamu memperlihatkan kebaikan…"); 150 di 2154914 ("Sesungguhnya orang-orang yang kufur kepada Allah…"); 151 di 2156921 ("Itulah orang-orang yang sebenar-benarnya kafir."); 152 di 2158889 ("Dan orang-orang yang beriman kepada Allah…"); 153 di 2168123 ("Meminta kepada engkau ahlul-kitab itu."). Tag: "(pangkal ayat 149)" 2141886, "(pangkal ayat 150)" 2155153, "(pangkal ayat 151)" 2156971, "(pangkal ayat 152)" 0× bersih tetapi ADA sebagai varian terbelah baris "(pangkal ayat \n152)" RAW 2159080/2159081 — batas segmen 150 = 2159100 / NORM 2106926 (di NORM newline ter-collapse sehingga tag terhitung 1× bersih) — **D-7219**; "(pangkal ayat 153)" 2168164. "(ujung ayat 148)" 2139704, "(ujung ayat 149)" 2143309, "(ujung ayat 151)" 2158454, "(ujung ayat 152)" 2164128; **"(ujung ayat 150)" 0× di seluruh berkas** (bersih, terbelah baris, maupun varian lain) — **D-7220**.

**Hitungan kata Hamka:** 'malaikat' 0/4/0/0/0 (keempatnya di segmen 147: hadith Abu Bakar ×1, malaikat pemikul Arasy Ibn Kathir ×3 sebutan); 'Jibril' 0; 'membaca' 2 (keduanya segmen 146, generik — "yang membaca dan mendengar al-Quran", "kepada yang melihat atau membaca"); 'dibaca' 0; 'qiraat' 0; 'nasakh' 0; '177 ayat' 0 di rentang (1× di seluruh berkas, di muqaddimah surah).

**Rujukan bernomor Hamka: 0.** Hanya penanda struktural "(ujung/pangkal ayat N)". Sebutan Ibn Kathir, ar-Razi, Voltaire, Shaw, Koestler, Wells, Svetlana tidak bernomor. (D-7221)

### §5.2 Mishbah (mishbah2.txt)

**AYAT 148** — blok RAW (1363109, 1369519), norm 6.277 kar = kepala garbled 58 + terjemahan 158 + komentar 6.061. Header halaman dikurangkan 82 kar (dua rentang 41 kar di rel 1505 dan 4105) → **proper 6.137** (terjemahan 158 + komentar 5.979). Header di dalam komentar: (1505,1546) 'Kelompok XVII ayat 148 Surah an-Nisd\' (4)'; (4105,4146) 'Surah an-Nisa’ (4) Kelompok XVI! ayat 149'. (D-7222)

Terjemahan (rel 58–216, 158 kar): "Allah tidak menyukai terang-terangan dengan keburukan menyangkut ucapan kecuali oleh orang yang dianiaya. Allah adalah Maha Mendengar lagi Maha Mengetahui."

Isi: ayat-ayat lalu tentang munafik menimbulkan kebencian, tetapi Allah melarang ucapan buruk yang terang-terangan kecuali oleh yang teraniaya, dalam batas, untuk membela diri/memperingatkan — bukan untuk membuka aib atau menghinakan. *Yuḥibbu* dari Allah berarti tidak merestui (tidak ada pahala, atau ada ancaman). *Al-jahr* = yang nyata bagi mata/telinga. Ucapan adalah tingkat terendah gangguan, sehingga larangannya mengisyaratkan larangan yang lebih berat; hukum positif melarang demi melindungi pendengaran dan moral. Tanpa *min al-qawl* ayat akan melarang semua kejahatan terang-terangan (mis. membuka aurat) — QS. an-Nur [24]: 19. Ayat ini kecaman pendahuluan terhadap Yahudi yang berbicara buruk tentang Isa dan Maryam. Pendapat ulama tentang ucapan buruk: doa kehancuran bagi pelaku, menyebut keburukan yang sebenarnya. Pembalasan harus setimpal — QS. al-Baqarah (2): 194; Imam asy-Syafi'i: persamaan penuh; huruf ba' yang "dibaca bi" pada *bi-mithlihi*. Ucapan buruk ditiru, terutama oleh anak-anak; lebih baik diam dan memaafkan. Ja'far as-Shadiq menasihati Urwin (tiga jawaban: jangan membalas satu kata buruk dengan kata buruk; doakan ampunan bagi yang menghina, benar atau salah; doakan keselamatan bagi yang mendoakan kehancuranmu).

**AYAT 149** — blok (1369519, 1373161), norm 3.552 = kepala 138 + terjemahan 144 + komentar 3.270. Header di dalam komentar 45 kar (rel 2687–2732) → **proper 3.369** (terjemahan 144 + komentar 3.225). Kepala berisi "Kelompok XVI! ayat 149" (XVI! = kesalahan OCR untuk XVII) di dalam kepala garbled; rentang header (87,128) ada di dalam kepala dan sudah termasuk dalam pengecualian kepala — skrip diperbaiki agar hanya mengurangkan header di dalam wilayah komentar. (D-7223)

Terjemahan (rel 138–282, 144 kar; TANPA tanda kutip pembuka; "atan" adalah OCR untuk "atau"; "Maha Kuasa" berspasi): "Jika kamu menyatakan sesuatu kebaikan atau menyembunyikan atan memaafkan sesuatu kesalahan maka sesungguhnya Allah Maha Pemaaf lagi Maha Kuasa."

Isi: ayat lalu memberi izin membalas, bukan anjuran; ayat ini menganjurkan menyatakan kebaikan, menyembunyikannya (hanya Allah yang tahu), atau memaafkan padahal mampu membalas — dengan itu meneladani sifat-sifat Allah yang sempurna. Anjuran, bukan kewajiban, sebab dorongan membalas ada pada setiap jiwa. Tiga jenjang menurut QS. Ali Imran [3]: 134 — menahan amarah (hati seperti bejana air yang ditutup rapat), memaafkan (menghapus bekas luka), berbuat baik kepada yang berbuat salah (QS. Fushshilat [41]: 34, dikutip: "Dan tidaklah sama kebaikan dan kejahatan. Tolaklah (kejahatan itu) dengan cara yang lebih baik…").

**AYAT 150–151 (blok gabung)** — blok (1373161, 1380098), norm 6.784 = kepala 107 + terjemahan 408 + komentar 6.269. Header 131 kar (tiga rentang: rel 1251–1296, 3980–4025, 6499–6540) → **proper 6.546** (terjemahan 408 + komentar 6.138). **AYAT 151 TIDAK punya tag di mishbah2.txt**; tafsirnya ada di dalam blok gabung 150–151 (terjemahan 150+151 digabung, 408 kar); tag pdftotext 'A Y A T 15 0 -15 1' baris 24358. (D-7224, D-7227)

Terjemahan gabung (rel 107–515, 408 kar): "Sesungguhnya orang-orang yang kafir kepada Allah dan rasu-rasul-Nya, dan bermaksud memisahkan antara Allah dan rasul-rasul-Nya, dengan mengatakan: \"Kami beriman kepada yang sebagian dan kami kafir terhadap sebagian\", serta bermaksud mengambil jalan di antara yang demikian itu, merekalah orang-orang yang kafir sebenar-benarnya. Kami telah menyediakan untuk orang-orang yang kafir siksaan yang menghinakan."

Isi: yang dimaksud adalah Ahl al-Kitab (Yahudi dan Nasrani) yang berbicara buruk tentang Maryam dan Isa — mengait kembali ke ayat 148. Allah menghendaki ajaran diterima utuh — tidak memisah antara akidah, syariat, dan akhlak, tidak pula antara perasaan/perilaku, dunia/akhirat. Yahudi kafir bukan hanya kepada Isa dan Muhammad melainkan kepada semua nabi; demikian pula Nasrani — kafir kepada satu nabi = kafir kepada semua, sebab agama adalah satu kesatuan. Huruf wawu pada *wa-yurīdūna an yufarriqū…* menandakan tujuan/penyebab (bukan sekadar himpunan) dan kejahatan mereka yang beraneka. Memisahkan Allah dari rasul-rasul-Nya meruntuhkan pengaturan Allah atas dunia. Salah satu bentuk pemisahan adalah Inkar as-Sunnah (Qur'an saja) — bagaimana mereka shalat/puasa/zakat tanpa penjelasan rasul?

**AYAT 152** — blok (1380098, 1381588), norm 1.449 = kepala 50 + terjemahan 223 + komentar 1.176. Fragmen ekor 'KELOMPOK XVII (' 15 kar (awal header blok berikut) dikecualikan → **proper 1.384** (terjemahan 223 + komentar 1.161). (D-7225)

Terjemahan (rel 50–273, 223 kar): "Orang-orang yang beriman kepada Allah dan para rasul-Nya dan tidak membedabedakan seorang pun di antara mereka, kelak Allah akan memberikan kepada mereka pahala mereka. Dan Allah adalah Maha Pengampun lagi Maha Penyayang."

Isi: kebiasaan Qur'an menggandengkan suatu hal dengan lawannya — sesudah orang kafir, orang mukmin yang beriman kepada Allah dan SEMUA rasul tanpa membeda-bedakan menerima pahala mereka. Allah Maha Pengampun lagi Maha Penyayang; rahmat-Nya di hari Kemudian mencapai orang mukmin, bukan orang kafir (rujuk makna *raḥīm* pada tafsir al-Fatihah — rujukan tanpa nomor, tidak dihitung).

**Kelompok dan folio:** kepala 148 berisi "JUZ VI / KELOMPOK XVII / (AYAT 148 - 152)". KELOMPOK XVII mencakup 148–152. **Diskrepansi (DRAF):** kepala blok 153 di mishbah2.txt berbunyi "KELOMPOK XVII (AYAT 153 - 170)" sedangkan pdftotext baris 24538 berbunyi "Kelompok XVIII ayat 153"; mishbah2.txt TIDAK mengandung "KELOMPOK XVIII" di mana pun (satu-satunya kemunculan frasa itu di raw 1706 adalah daftar isi awal). Pembacaan pdftotext (XVIII) kemungkinan benar karena XVII sudah mencakup 148–152 — dicatat sebagai butir §9.2, bukan diputuskan. (D-7226)

**Folio (rantai ff, DRAF; konflik D-6200 tidak disentuh):** AYAT 148 → **ff 626** (tag pdftotext baris 24188, ff-sebelum 646); AYAT 149 → **ff 629** (baris 24298, ff-sebelum 649); AYAT 150–151 → **ff 631** (tag baris 24358, ff-sebelum 651; header Kelompok baris 24389 juga ff 631; baris 24429 ff 632); AYAT 152 → **ff 634** (baris 24471/24478, ff-sebelum 654); AYAT 153 → **ff 634** (baris 24506, ff-sebelum 654); header Kelompok XVIII baris 24538 ff 636. Seri jangkar (+5): 631/634/636/639/639. Seri marginal (ff+8): 634/637/639/642/642. Baris pdftotext dihitung dengan split('\n'), bukan splitlines(), karena \x0c. (D-7228)

**Hitungan kata Mishbah:** 'malaikat' 0/0/1/0 (150: "para rasul Allah dari jenis malaikat" — wahyu melalui malaikat, generik); 'Jibril' 0; 'membaca' 0/0/1/0 (150: "Di atas Anda membaca … wa yuridhna an yufarrig…" — "Anda membaca di atas", merujuk pada teks, bukan varian); 'dibaca' 1 (148: huruf ba' "yang dibaca bi" pada *bi-mithlihi* — catatan gramatikal, bukan varian qiraat).

### §5.3 Tahlili (Kemenag, surahquran) — panjang dan isi

| Ayat | kar | kata | Isi (ringkasan kata sendiri) |
|---|---|---|---|
| 146 | 1.551 | 209 | Munafik masih diberi kesempatan bertobat selama ajal belum tiba, dengan penyesalan tulus dari hati nurani, lalu: (1) amal saleh menghilangkan noda kemunafikan — jujur berkata dan berbuat, dapat dipercaya, memenuhi janji, ikhlas terhadap Allah dan Rasul-Nya, salat khusyuk dan tekun, sendiri maupun di hadapan orang; (2) berpegang teguh pada ajaran Allah — niat tobat dan amal saleh untuk keridaan Allah, berpegang pada Al-Qur'an, berakhlak mulia, menjalankan perintah dan menjauhi larangan; (3) mengikhlaskan diri — memohon pertolongan hanya kepada-Nya, senang maupun susah. Bila syarat-syarat itu dipenuhi, Allah berjanji memasukkan mereka ke barisan mukminin di hari Kiamat dan memberi pahala seperti pahala mukminin. |
| 147 | 1.168 | 161 | Allah tidak menyiksa seseorang secara semena-mena; munafik disiksa karena perbuatan mereka sendiri — akal, panca indera, dan perasaan tidak dipergunakan sebagaimana mestinya sehingga mereka tidak menerima petunjuk dan jiwa mereka kotor. Pahala sesudah tobat adalah karena kesadaran dan keikhlasan dari hati mereka sendiri dan amal saleh yang didasarkan pada iman yang benar. Allah Maha Pembalas jasa kepada hamba yang bersyukur dan Maha Mengetahui setiap amal — lalu dikutip QS. Ibrāhīm/14:7 dengan teks Arabnya ("la-in shakartum la-azīdannakum wa-la-in kafartum inna ʿadhābī la-shadīd"). |
| 148 | 2.165 | 285 | Allah tidak menyukai hamba-Nya yang melontarkan kata buruk kepada siapa pun; kata buruk menimbulkan permusuhan dan kebencian, dapat menjurus kepada pengingkaran hak dan pertumpahan darah, dan ditiru pendengarnya, terutama bila dilakukan pemimpin. Tidak disukai berarti tidak diridai dan tidak diberi pahala. Yang dianiaya dikecualikan: boleh mengadukan penganiayanya kepada hakim atau orang lain yang dapat menolong, dengan menyebut keburukan-keburukannya. Dua kemungkinan: mengucapkan kata buruk (menimbulkan permusuhan) atau mendiamkan (kezaliman tambah memuncak, keadilan lenyap). Allah mengizinkan pengaduan karena membiarkan penganiayaan lebih buruk akibatnya, sesuai kaedah *irtikāb akhaff aḍ-ḍararayn* (kutipan Arabnya ditampilkan). Pengaduan wajib disampaikan kepada hakim; tanpa maksud menghilangkan kezaliman, ucapan buruk dilarang keras. Allah Maha Mendengar dan Maha Mengetahui setiap ucapan yang zalim maupun yang teraniaya, terutama bila melampaui batas dengan pengaduan dusta, menghasut, dan mengadu domba. |
| 149 | 574 | 77 | Menyatakan perbuatan baik dengan membeberkannya memang baik, bila pelakunya menjaga diri dari ria dan hatinya penuh ikhlas dan iman sehingga menjadi teladan bagi orang lain. Mengerjakan kebaikan secara tersembunyi lebih memelihara kehormatan fakir miskin. Pemberian maaf kepada orang yang berbuat salah termasuk perbuatan yang mendapat balasan dan pahala dari Allah, sebab Allah Maha Pemaaf lagi Mahakuasa. |
| 150 | 1.409 | 197 | Di antara manusia ada yang beriman kepada Allah dan sebagian rasul-Nya seperti Yahudi dan Nasrani. Yahudi: "Kami percaya hanya kepada Musa, tidak percaya kepada Muhammad." Nasrani: "Kami percaya kepada Musa dan Isa, tetapi tidak percaya kepada Muhammad." Kepercayaan seperti itu mencampur-adukkan iman dan kafir, padahal keduanya sangat bertentangan. Seandainya Yahudi sungguh beriman kepada Musa, tentulah beriman pula kepada Muhammad, demikian pula Nasrani kepada Isa — sebab kedatangan Muhammad disebut-sebut dalam Taurat dan Injil, dan Muhammad membenarkan kitab Taurat dan Injil yang asli. Bukti kenabian Muhammad sempurna: beliau seorang yang ummi (tidak pandai membaca dan menulis), dibesarkan dalam masyarakat jahiliah, kepadanya diturunkan Al-Qur'an yang sempurna. Kedua golongan yang membeda-bedakan kepercayaan terhadap sebagian rasul dinyatakan Allah sebagai orang kafir; bagi mereka Allah menyediakan siksaan yang menghinakan. |

**Total Tahlili: 6.867 kar / 929 kata.** Karakter Arab di Tahlili: 146: 0, 147: 102 (kutipan Arab 14:7), 148: 31 (kaedah *irtikāb akhaff aḍ-ḍararayn*), 149: 0, 150: 0. (D-7230)

### §5.4 Wajiz (Kemenag) — panjang dan isi

| Ayat | kar | kata | Isi (ringkasan kata sendiri) |
|---|---|---|---|
| 146 | 848 | 114 | Munafik yang terhindar dari tempat terendah dan terhina dari neraka Jahanam hanyalah yang bertobat — menyesali perbuatan, meninggalkan kemunafikan, memohon ampun, memperbaiki diri dengan meninggalkan dosa dan meningkatkan amal saleh, termasuk salat yang selama ini dilakukan dengan malas dan pamrih — berpegang teguh pada agama Allah dan tulus ikhlas menjalankannya karena Allah. Mereka bersama orang-orang beriman dengan keimanan yang mantap di surga, dan kelak Allah memberi pahala yang besar kepada mukminin dan kepada munafik yang telah bertobat. |
| 147 | 419 | 63 | Apa manfaat yang Allah dapatkan dengan menghukum dan menyiksa kamu, jika kamu bersyukur dan beriman kepada-Nya? Sama sekali tidak ada. Allah selamanya — dahulu, kini, dan masa akan datang — Maha Mensyukuri orang beriman dan beramal saleh dan memberi ganjaran, Maha Mengetahui apa yang mereka lakukan dan yang tersimpan di hati mereka. |
| 148 | 658 | 88 | Pada ayat sebelumnya Allah menerangkan orang-orang munafik dan keburukan sifat mereka. Uraian itu dapat menimbulkan kebencian dan mengundang caci maki dari kalangan kaum muslim. Maka ayat ini memberi tuntunan terkait kata-kata buruk: Allah tidak menyukai perkataan buruk yang diucapkan secara terus terang, kecuali diucapkan secara terpaksa oleh orang yang dizalimi; dalam keadaan itu dibenarkan baginya mengucapkannya dalam batas-batas tertentu. Allah Maha Mendengar ucapan yang baik maupun buruk, rahasia maupun terang-terangan, lagi Maha Mengetahui segala yang diperbuat hamba-Nya. |
| 149 | 305 | 40 | Jika kamu menyatakan suatu kebajikan sehingga diketahui orang lain, atau menyembunyikannya sehingga tidak ada yang mengetahuinya kecuali Allah, atau memaafkan sesuatu kesalahan orang lain padahal engkau mampu membalasnya, maka sungguh Allah akan memaafkan kesalahan kamu, sebab Dia Maha Pemaaf, Mahakuasa. |
| 150 | 723 | 94 | Sesungguhnya orang-orang yang ingkar kepada Allah dan rasul-rasul-Nya, dan bermaksud membeda-bedakan antara keimanan kepada Allah dan rasul-rasul-Nya, seperti Yahudi dan Nasrani, dengan mengatakan, "Kami beriman kepada sebagian, yakni beriman kepada Nabi Musa atau Nabi Isa, dan kami mengingkari sebagian yang lain, tidak beriman kepada Nabi Muhammad", serta dengan ucapannya itu mereka bermaksud mengambil jalan tengah antara iman atau ingkar — merekalah orang-orang yang beriman kepada sebagian rasul Allah dan ingkar kepada sebagian yang lain, orang-orang kafir yang sebenarnya. Kami sediakan untuk orang-orang kafir itu azab yang menghinakan sesuai dengan perbuatannya. |

**Total Wajiz: 2.953 kar / 399 kata.** (D-7230)

### §5.5 Jalalayn — panjang dan isi

| Ayat | kar | kata | Isi (ringkasan kata sendiri) |
|---|---|---|---|
| 146 | 437 | 68 | Kecuali orang-orang yang bertobat dari kemunafikan dan mengadakan perbaikan terhadap amal perbuatan mereka, serta berpegang teguh kepada agama Allah dan mengikhlaskan agama mereka karena Allah — artinya bukan karena riya — maka mereka itu bersama orang-orang beriman, yakni mengenai apa-apa yang akan mereka peroleh; Allah akan memberikan kepada orang beriman itu pahala yang besar di akhirat kelak, yaitu surga. |
| 147 | 317 | 46 | "Mengapa Allah akan menyiksamu, jika kamu bersyukur atas nikmat-Nya dan beriman kepada-Nya?" Pertanyaan ini berarti tidak — maksudnya Allah tidaklah akan menyiksamu. Allah Maha Mensyukuri perbuatan-perbuatan orang beriman dengan memberi mereka pahala, lagi Maha Mengetahui akan makhluk-Nya. |
| 148 | 468 | 71 | Allah tidak menyukai perkataan buruk yang diucapkan secara terus terang dari siapa pun juga — artinya Dia pastilah akan memberinya hukuman — kecuali dari orang yang dianiaya, sehingga apabila dia mengucapkannya secara terus terang, misalnya tentang keaniayaan yang dideritanya sehingga ia mendoakan si pelakunya, maka tidaklah dia akan menerima hukuman dari Allah. Allah Maha Mendengar apa-apa yang diucapkan, lagi Maha Mengetahui apa-apa yang diperbuat. |
| 149 | 293 | 44 | Jika kamu melahirkan atau memperlihatkan suatu kebaikan di antara perbuatan-perbuatan baik, atau menyembunyikannya — artinya melakukannya secara sembunyi-sembunyi — atau memaafkan sesuatu kesalahan atau keaniayaan orang lain, maka sesungguhnya Allah Maha Pemaaf lagi Maha Kuasa. |
| 150 | 461 | 71 | Sesungguhnya orang-orang yang kafir kepada Allah dan rasul-rasul-Nya dan bermaksud akan membeda-bedakan di antara Allah dengan rasul-rasul-Nya — yakni dengan beriman kepada-Nya serta kafir terhadap mereka — serta mengatakan, "Kami beriman kepada sebagian di antara rasul-rasul itu dan kami kafir terhadap yang lain" dari mereka, serta bermaksud hendak mengambil di antara demikian — maksudnya di antara kufur dan iman — jalan yang akan mereka tempuh. |

**Total Jalalayn: 1.976 kar / 300 kata.** (D-7230)

### §5.6 Mokhtasar — panjang dan isi

| Ayat | kar | kata | Isi (ringkasan kata sendiri) |
|---|---|---|---|
| 146 | 427 | 57 | Kecuali orang-orang yang kembali ke jalan Allah dengan bertaubat dari kemunafikan mereka, memperbaiki keyakinan mereka, memegang teguh janji Allah, dan melaksanakan amal perbuatan mereka secara ikhlas kepada Allah tanpa unsur ria. Orang-orang yang memiliki ciri-ciri tersebut akan bergabung bersama orang-orang mukmin di dunia dan Akhirat. Allah akan memberikan pahala yang sangat banyak kepada orang-orang mukmin. |
| 147 | 632 | 83 | Allah tidak akan menghukum kalian jika kalian mau bersyukur dan beriman kepada-Nya. Karena Allah -Ta'ālā- Mahabaik lagi Maha penyayang. Dia hanya menghukum kalian karena dosa-dosa kalian. Maka jikalau kalian memperbaiki amal perbuatan kalian, mensyukuri nikmat-nikmat-Nya, dan beriman kepada-Nya secara lahir dan batin, Dia tidak akan menghukum kalian. Allah Maha Mensyukuri orang yang mau mengakui nikmat-nikmat-Nya, sehingga akan memberi pahala berlimpah kepada mereka atas amalan tersebut, lagi Maha Mengetahui keimanan makhluk-Nya. Dia akan memberikan balasan yang setimpal kepada setiap orang menurut amalnya masing-masing. |
| 148 | 540 | 75 | Allah tidak menyukai ucapan buruk yang disiarkan secara terbuka, bahkan Dia membencinya dan mengancam pelakunya. Akan tetapi orang yang dizalimi boleh mengucapkan kata-kata yang buruk secara terbuka untuk mengadukan orang yang menzaliminya, atau mengutuknya, atau membalasnya dengan ucapan yang serupa. Namun kesabaran dari orang yang dizalimi lebih baik daripada mengeluarkan ucapan yang buruk secara terbuka. Allah Maha Mendengar ucapan kalian lagi Maha Mengetahui niat kalian. Maka hindarilah ucapan yang buruk atau niat yang buruk. |
| 149 | 289 | 39 | Apabila kalian memperlihatkan ucapan atau tindakan yang baik, atau menutupinya, atau memaafkan orang yang berbuat jahat kepada kalian, sesungguhnya Allah Maha Pemaaf lagi Mahakuasa. Maka hendaklah sifat pemaaf itu menjadi bagian dari akhlak kalian, semoga Allah memaafkan kesalahan kalian. |
| 150 | 403 | 54 | Sesungguhnya orang-orang yang ingkar kepada Allah dan ingkar kepada rasul-rasul-Nya, dan hendak membeda-bedakan antara Allah dan rasul-rasul-Nya dengan beriman kepada Allah dan ingkar kepada para rasul-Nya, dan mengatakan, "Kami beriman kepada sebagian para rasul dan ingkar kepada sebagian lainnya", serta hendak mencari jalan tengah antara kafir dan iman yang mereka anggap dapat menyelamatkan mereka. |

**Total Mokhtasar: 2.291 kar / 308 kata.** (D-7230)

### §5.7 D-1472 — Shihab vs Muntakhab

**D-1472 = 383/384 strong** (379 + 146, 147, 148, 149). Per ayat: 146 verbatim False, strong True, 349/350 kar, 49/49 kata; 147 False/True, 332/333, 45/45; 148 False/True, **3.351/3.353, 455/455**; 149 False/True, 335/336, 43/43; 150 False/**False**, 482/483, 66/66. "( 1)" tanpa spasi 0× di mana pun; "( 1)" ber-spasi **2× pada Shihab-148 maupun Muntakhab-148**. (D-7235)

**Shihab total 4.849 kar / 658 kata; Muntakhab 4.855 kar / 658 kata.** Muntakhab +1 kar pada 146, 147, 149 (titik penutup) dan +2 kar pada 148; +1 kar pada 150 (koma penutup).

**Anomali Shihab-148:** bagian "Terjemahan - Muhammad Quraish Shihab" untuk 148 yang ter-parse (3.351 kar / 455 kata) BUKAN terjemahan satu ayat — isinya terjemahan 148 + uraian lanjutan (termasuk penanda catatan kaki "( 1) ( 1)") + ekor yang mengutip terjemahan 149 ("Arti ayat itu berbunyi 'Jika kalian menampakkan atau menyembunyikan kebaikan atau memaafkan suatu kejahatan, sesungguhnya Allah Maha Pengampun dan Maha Kuasa'"). Muntakhab-148 sama panjang/strukturnya (3.353 kar). Bagian itu TIDAK mengandung Shihab-149 verbatim (diperiksa False). Ini artefak pengelompokan halaman surahquran; D-1472 tetap dihitung strong=True untuk 148. (D-7236)

**150 strong=False adalah artefak normalizer:** terverifikasi `sh150 + ',' == mu150` adalah True — SATU-SATUNYA perbedaan adalah koma penutup pada Muntakhab. Normalizer strong yang terkunci mengupas titik penutup `.?! " ' ’` dan spasi, tetapi TIDAK mengupas koma. Kalimat bersambung ke 151, maka koma itu benar — alasan yang sama membuat R33/pra-2019 ayat 150 berakhir ",". Pertanyaan di §9.2: apakah normalizer diperluas untuk mengupas koma penutup (150 menjadi strong, D-1472 menjadi 384/384) atau 150 tetap tidak-strong. (D-7237)

**Rasio panjang Shihab vs R33 bersih** (per preseden 141, "terjemahan bebas yang diperluas"): 349/295 = **1,1831**; 332/105 = **3,1619**; 3351/151 = **22,1921**; 335/148 = **2,2635**; 482/303 = **1,5908**. Rasio 148 yang sangat besar adalah anomali teks panjang di atas, bukan anomali seperti 4:92/4:102. Rasio 147 (3,16) dan 149 (2,26) wajar untuk terjemahan Shihab yang diperluas dengan tafsir singkat; perhatikan R33-147 sangat pendek (105 kar, kalimat berita tanpa "Mengapa…?").

### §5.8 Asbab — 0 klaim

Semua temuan 'sebab' bersifat kausal ("Sebab di sana terletak…", "Sebab itu maka…", "tersebab iri hati", "sebab Dia Maha Pemaaf"). 'diturunkan' ×1 di Hamka 150 ada di dalam blok matn-153 yang garbled (Ahl al-Kitab meminta diturunkannya kitab dari langit) — itu matn ayat 153, BUKAN asbab untuk 4:146–150. 'diturunkan' ×1 di Tahlili 150 bersifat generik ("kepadanya diturunkan Al-Qur'an"). **Tidak ada klaim asbab untuk rentang ini.** (D-7238)

### §5.9 Qiraat / nasakh — 0 / 0

**Qiraat: 0 catatan varian.** Temuan 'membaca' semuanya generik (Hamka 146 ×2; Mishbah 150 ×1 "Di atas Anda membaca…"; Tahlili 150 ×1 "tidak pandai membaca dan menulis" = ummi). 'dibaca' 1× (Mishbah 148, huruf ba' "yang dibaca bi" pada *bi-mithlihi* — catatan gramatikal, bukan varian). Tidak ada tabel varian (qiraat selain Hafs tetap DRAF). **Nasakh: 0 klaim.** (D-7239)

**E8 tetap TERBUKA:** 'malaikat' 4× di Hamka 147 + 1× di Mishbah 150, 'Jibril' 0× di seluruh rentang; tidak ada yang menyangkut ujaran malaikat 3:47. (D-7240)

## §6 Temuan

**Kesepakatan para mufassir:** 146 = empat syarat keluar dari kemunafikan (tobat, perbaikan, berpegang teguh, ikhlas) lalu bergabung bersama mukminin; 147 = Allah tidak memperoleh apa pun dari mengazab orang yang bersyukur dan beriman; 148 = ucapan buruk yang terang-terangan tidak disukai, yang teraniaya dikecualikan dengan balasan setimpal; 149 = menyatakan/menyembunyikan kebaikan dan memaafkan padahal mampu membalas adalah anjuran, meneladani Allah; 150 = membeda-bedakan rasul adalah kekafiran yang sebenarnya. Perbedaan hanya penekanan: Hamka terpanjang dengan kisah-kisah (Ali, Umar bin Abdul Aziz, Abu Bakar, ar-Razi, Ibn Kathir, Voltaire, Shaw, Koestler, Svetlana, Wells); Mishbah terpanjang pada 150–151 (kesatuan agama, Inkar as-Sunnah); Jalalayn tersingkat dan paling harfiah.

**T1 — 4:146 ↔ 2:160:** "tābū wa-aṣlaḥū" (2 kata) dan "alladhīna tābū wa-aṣlaḥū" (3 kata, 2 ayat: 2:160, 4:146); "alladhīna tābū" di 5 ayat (2:160, 3:89, 4:146, 5:34, 24:5). Syarat tobat munafik di 4:146 memakai rumus yang sama dengan tobat di al-Baqarah.

**T2 — 4:146 ↔ 22:78:** "wa-iʿ'taṣamū bil-lahi" hanya di 2 ayat — berpegang teguh kepada Allah sebagai syarat keluar dari kemunafikan.

**T3 — 4:146 ↔ 4:69:** "fa-ulāika maʿa" hanya di 2 ayat (4:69, 4:146); "maʿa l-muʾminīna" hanya di 2 ayat (4:146, 8:19). "Bersama mukminin" di 4:146 bergema dengan janji 4:69 bagi yang taat kepada Allah dan Rasul.

**T4 — 4:148 ↔ 4:134:** "wakāna l-lahu samīʿan" (3 kata, 2 ayat) dan "l-lahu samīʿan" (2 ayat: 4:134, 4:148) — penutup ganda Samīʿan ʿAlīman.

**T5 — 4:148 ↔ 27:11:** "illā man ẓulima" (3 kata, 2 ayat: 4:148, 27:11); "man ẓulima" di 3 ayat (4:148, 18:87, 27:11).

**T6 — 4:149 ↔ 4:43:** "kāna ʿafuwwan" hanya di 2 ayat; "l-laha kāna ʿafuwwan" (3 kata, 2 ayat: 4:43, 4:149) — dua ayat 'ʿAfuwwan dalam Surah 4.

**T7 — 4:149 ↔ 2:271 / 2:284 / 33:54:** "in tub'dū" (3 ayat: 2:271, 4:149, 33:54); "aw tukh'fūhu" (3 ayat: 2:284, 4:149, 33:54).

**T8 — 4:150 ↔ 4:152:** "yufarriqū bayna" hanya di 2 ayat (4:150, 4:152) — pasangan 150–152 di dalam surah yang sama; "bil-lahi warusulihi" di 6 ayat (3:179, 4:150, 4:152, 4:171, 57:19, 57:21).

**T9 — 4:150 ↔ 17:110:** "bayna dhālika sabīlan" (3 kata, 2 ayat); "dhālika sabīlan" (2 ayat: 4:150, 17:110).

**T10 — 4:150 ↔ 3:21:** "alladhīna yakfurūna" hanya di 2 ayat; "an yattakhidhū" hanya di 2 ayat (4:150, 18:102).

**T11 — Juz 6 dimulai 4:148:** mushaf standar (halaman 102, hizb 11, rubʿ 41) dan Hamka (footer "(Juzu' 6)" + Muqaddimah Juz 6 di segmen 145) sepakat — tidak ada varian seperti Juz 4 Hamka (3:92). KELOMPOK XVII Mishbah juga dimulai di 148.

**T12 — F-334 tumbuh lagi sesudah celah:** +5 (148: 1, 149: 4, 150: 0); 146–147 tidak dapat diukur. 8-gram baru 148: "orang-orang munafik dan keburukan sifat mereka. Uraian itu" (pembukaan Wajiz 148 bergema di komentar Mishbah 148, rel 254). 8-gram baru 149: 4 — jendela-jendela tumpang-tindih dari rangkaian 11 kata "sehingga tidak ada yang mengetahuinya kecuali Allah, atau memaafkan sesuatu kesalahan" (Mishbah rel 750–769). **F-334 = 95.** (D-7229)

**T13 — Shihab-148 anomali teks panjang surahquran** (3.351 kar; lihat §5.7) dan kasus koma penutup D-1472 ayat 150.

**T14 — 4:147 ↔ 46:9:** "mā yafʿalu" hanya di 2 ayat.

## §7 Qurano ringkas vs Wajiz

Rasio difflib (autojunk=False): **1,0000 / 0,9764 / 1,0000 / 1,0000 / 0,9579**. Panjang ringkas vs Wajiz: 848=848; 420 vs 419; 658=658; 305=305; 725 vs 723. Perbedaan hanya tanda baca/spasi: 147 "dilakukan," vs "dilakukan,"; 150 tanda kutip lurus '"Kami' vs kurawal '“Kami' ditambah "sebagian," vs "sebagian," dan "Muhammad," vs "Muhammad,". **Ringkas = Wajiz**, seperti rentang-rentang lalu. (D-7231)

## §8 Paralelisme (D-1503)

**D-1503 TIDAK BERUBAH: strip-rub 98 grup / 773 pasangan; keep-rub 97 grup / 772 pasangan.** Kelima ayat membentuk grup ukuran-1 (tidak ada paralel ayat penuh di rentang ini).

Frasa unik per ayat: 146: 9 frasa dua-kata / 14 tiga-kata; 147: 8/9; 148: 7/10; 149: 8/10; 150: 12/18. **Total 44 frasa dua-kata + 61 frasa tiga-kata = 105 frasa unik.** Frasa maksimal 4+ kata per ayat adalah ayat itu sendiri (146: 18 kata; 147: 11; 148: 14; 149: 14; 150: 22).

Tautan frasa ≥2 ayat (lihat §6): "tābū wa-aṣlaḥū" 2 ayat; "wa-iʿ'taṣamū bil-lahi" 2; "fa-ulāika maʿa" 2; "maʿa l-muʾminīna" 2; "wakāna l-lahu samīʿan" 2; "illā man ẓulima" 2; "kāna ʿafuwwan" 2; "in tub'dū" 3; "aw tukh'fūhu" 3; "yufarriqū bayna" 2; "bayna dhālika sabīlan" 2; "alladhīna yakfurūna" 2; "an yattakhidhū" 2; "mā yafʿalu" 2. Frasa umum (bukan temuan): "ajran ʿaẓīman" di 9 ayat; "illā alladhīna" di 20 ayat; "wakāna l-lahu" di 40 ayat; "fa-inna l-laha" di 47 ayat; "inna alladhīna" di 84 ayat. Daftar lengkap di `paralel-4-146-150.out`.

## §9 Penutup

### §9.1 Putusan koordinator yang diminta

| No. | Putusan yang diminta | Bukti |
|---|---|---|
| 1 | Teks Arab 146–150 dari Tanzil, SHA-256 terverifikasi per ayat (D-7182–D-7186). | SHA-256 per ayat di §3.1; berkas Tanzil cocok. |
| 2 | NTOK 18/11/14/14/22 = 79; Surah 4 s.d. 4:150 = 3.231 token; Juz 5 s.d. 4:147 = 2.579; Juz 6 s.d. 4:150 = 50; total lab 12.828 + 29 kata Fatihah (D-7187). | Analisis Tanzil + QC v4. |
| 3 | Transliterasi SKB 1987 dengan koreksi ke bentuk token QAC (D-7188). | 0 divergensi di luar hifen/apostrof/hamzah/ā-Allāh. |
| 4 | Waqf 4; kumulatif 931; Surah 4 = 225 (D-7189). | Hitungan waqf per ayat. |
| 5 | Codepoint totals §3.2 (D-7190). | Analisis codepoint per kata. |
| 6 | Bimas gagal ke-70; lubang 335 ayat (D-7191). | Bukti 403 (md5 identik dengan rentang lalu). |
| 7 | Bayna.co MATI; md5 38e981bb… (D-7192). | `bayna-4-146-150.html`. |
| 8 | Saheeh bersih 788 kar (D-7193). | Quran.com API v4, translation 20. |
| 9 | R33 mentah 1.118 / bersih 1.002 kar; pra-2019 1.082 kar; rasio 0,7317/0,7500/0,7442/0,6154/0,6506 (D-7194–D-7196). | Perbandingan difflib. |
| 10 | Tanda akhir ayat: 146–149 "." vs "."; 150 "," vs "," — sama semua (D-7197). | R33 vs pra-2019. |
| 11 | §3.5 DRAF (D-7198). | Bimas gagal; R33 bukan Bimas 2019. |
| 12 | QC kata murni 5/5; strict 4/5; 5/5 sesudah strip tatweel (tatweel 1, 146 kata 10) (D-7199). | QC v4. |
| 13 | AQC strip-06ED 3/5; strip-06ED+06E2 5/5; residu kosong 5/5 (D-7200). | AQC. |
| 14 | Normalisasi global U+0621→U+0654 akan merusak 3 lokus (147:7, 148:5, 149:9) — tetap per-lokus saja (D-7201). | Ilustrasi D-5839/D-6039. |
| 15 | Mushaf: halaman 101→102 BARU; rukuk 82; hizb 10→11 BARU; rubʿ 40→41 BARU; juz 5→6 BARU mulai 4:148 (D-7202). | QC + AQC sepakat 5/5. |
| 16 | Morfologi 58 berkonten (48T+10D) + 21 fungsi = 79; 0 mismatch (D-7203). | QAC 79/79. |
| 17 | 34 akar; 38 lema; 4 akar berlema ganda (D-7204). | Tabel morfologi. |
| 18 | 0 akar baru; total akar lab tetap 645 (635T, 10D) (D-7205). | Pencarian 0-hit `\| akar \|` atas 831 berkas .md. |
| 19 | Lokus DRAF 10, semua ʾ-l-h (D-7206). | Tabel morfologi. |
| 20 | Saksi ẓarf baru 150 (*bayna* 4:150:9) dan 151 (*bayna* 4:150:20); bebas berikutnya 152 (D-7207–D-7208). | Preseden B2. |
| 21 | Bukan saksi: *maʿa* 146:11; *wasawfa* 146:13; *fa-inna* 149:10; *fa-ulāika* 146:10 (D-7209). | Preseden 4:141:13, 4:140:17. |
| 22 | Lema tanpa preseden: *abdā, akhfā, akhlaṣa, farraqa, iʿtaṣama, jahr, shakara, shākir* (D-7210). | Bentuk QAC. |
| 23 | *fa-ulāika* kelas REM (D-7211). | Preseden 4:17:13, 4:99:1. |
| 24 | Kelas berkonten/fungsi §4 (D-7212). | Tabel morfologi. |
| 25 | Hamka segmen 146–150, proper RAW 31.388 / NORM 30.532 kar (D-7213–D-7218). | Konvensi D-7165. |
| 26 | "(pangkal ayat 152)" varian terbelah baris; batas segmen 150 = 2159100/2106926 (D-7219). | RAW 2159080/2159081. |
| 27 | "(ujung ayat 150)" 0× di seluruh berkas (D-7220). | Pencarian bersih + varian. |
| 28 | Rujukan bernomor Hamka 0 (D-7221). | Segmen dibaca penuh. |
| 29 | Mishbah AYAT 148 proper 6.137 kar (D-7222). | Blok (1363109, 1369519). |
| 30 | Mishbah AYAT 149 proper 3.369 kar; kepala "Kelompok XVI!" = kesalahan OCR untuk XVII (D-7223). | Blok (1369519, 1373161). |
| 31 | Mishbah AYAT 150–151 blok gabung proper 6.546 kar (D-7224). | Blok (1373161, 1380098). |
| 32 | Mishbah AYAT 152 proper 1.384 kar (D-7225). | Blok (1380098, 1381588). |
| 33 | KELOMPOK XVII 148–152; diskrepansi XVII vs XVIII di 153 tetap DRAF (D-7226). | mishbah2.txt vs pdftotext baris 24538. |
| 34 | AYAT 151 tag tidak ada di mishbah2.txt (D-7227). | Tag pdftotext baris 24358. |
| 35 | Folio rantai ff: 148→626, 149→629, 150–151→631, 152→634, 153→634 (D-7228). | pdftotext + rantai ff. |
| 36 | F-334 = 95 (90+5; 146–147 tidak dapat diukur) (D-7229). | Metode terkunci. |
| 37 | Tahlili 6.867 kar / 929 kata; Wajiz 2.953/399; Jalalayn 1.976/300; Mokhtasar 2.291/308 (D-7230). | surahquran. |
| 38 | Qurano ringkas = Wajiz (rasio 1,0000/0,9764/1,0000/1,0000/0,9579) (D-7231). | difflib. |
| 39 | Rujukan Tahlili 1 BENAR (Ibrāhīm/14:7) (D-7232). | Isi terverifikasi vs Tanzil. |
| 40 | Rujukan Mishbah 4 BENAR (QS. an-Nur 24:19; QS. al-Baqarah 2:194; QS. Ali Imran 3:134; QS. Fushshilat 41:34) (D-7233). | Isi terverifikasi vs Tanzil. |
| 41 | Total rujukan rentang 5 BENAR / 0 salah (D-7234). | Hamka 0 + Tahlili 1 + Mishbah 4. |
| 42 | D-1472 = 383/384 strong (D-7235). | Shihab 4.849 kar / 658 kata; Muntakhab 4.855/658. |
| 43 | Anomali Shihab-148 (3.351 kar, artefak halaman surahquran) (D-7236). | "( 1)" ber-spasi 2×; ekor mengutip 149. |
| 44 | 150 strong=False — selisih hanya koma penutup Muntakhab (D-7237). | `sh150 + ',' == mu150` True. |
| 45 | Asbab 0 klaim (D-7238). | Semua 'sebab' kausal. |
| 46 | Qiraat 0 catatan varian; nasakh 0 klaim (D-7239). | 'membaca'/'dibaca' generik. |
| 47 | E8 tetap TERBUKA (D-7240). | 'malaikat' 4× Hamka 147 + 1× Mishbah 150 bukan E8. |
| 48 | Juz 6 dimulai 4:148 — mushaf dan Hamka sepakat (D-7241). | Halaman 102, hizb 11, rubʿ 41. |
| 49 | Celah Mishbah 142–147: 146–147 tetap tanpa Mishbah; 148 tersedia (D-7242). | D-7093. |

### §9.2 Pertanyaan terbuka

1. **0 akar baru; total akar lab tetap 645 (635 TERVALIDASI, 10 DRAF).** Mohon pengesahan.
2. **Dua saksi ẓarf baru 150 dan 151** (*bayna* 4:150:9 dan 4:150:20); bebas berikutnya 152. Mohon pengesahan.
3. **F-334 = 95** (90 + 5: 148→1, 149→4, 150→0; 146–147 tidak dapat diukur — BUKAN +0 terukur). Mohon pengesahan.
4. **D-1472 = 383/384 strong.** Ayat 150 tidak strong hanya karena koma penutup Muntakhab (normalizer strong tidak mengupas koma). Apakah normalizer strong diperluas untuk mengupas koma penutup — 150 menjadi strong dan D-1472 menjadi 384/384 — atau 150 tetap tidak-strong?
5. **Anomali Shihab-148** (3.351 kar, terjemahan + uraian + kutipan 149; "( 1)" ber-spasi 2×) dicatat sebagai artefak pengelompokan halaman surahquran; D-1472 tetap dihitung strong untuk 148. Mohon pengesahan pencatatan ini.
6. **Kelas *fa-ulāika*:** dipakai REM mengikuti preseden 4:17:13 dan 4:99:1, sedangkan tabel lalu memakai RSLT (4:69:5, 4:124:11) dan SUP (4:97:23). Apakah REM dikunci untuk semua kemunculan *fa-ulāika* ke depan, atau inkonsistensi tabel lalu dibiarkan?
7. **KELOMPOK XVII vs XVIII di 153:** mishbah2.txt berbunyi "KELOMPOK XVII (AYAT 153 - 170)" sedangkan pdftotext baris 24538 berbunyi "Kelompok XVIII ayat 153"; mishbah2.txt tidak mengandung "KELOMPOK XVIII" di mana pun. Pembacaan pdftotext (XVIII) kemungkinan benar karena XVII sudah mencakup 148–152. Mohon keputusan manusia/cetak.
8. **Tindak lanjut manusia:** celah Mishbah 142–147 (folio 618–625) tetap terbuka — kini tinggal 146–147 yang tanpa Mishbah di rentang ini (148 tersedia). Cari cetakan/PDF lain Mishbah jilid 2.
9. **Rujukan 5 BENAR / 0 salah** (Tahlili 14:7; Mishbah 24:19, 2:194, 3:134, 41:34; Hamka 0). Mohon pengesahan.
10. **Juz 6:** mushaf dan Hamka sepakat dimulai 4:148 (halaman 102, hizb 11, rubʿ 41). Dicatat sebagai temuan, bukan pertanyaan — mohon pengesahan.

### §9.3 Serah terima ke 4:151–155

- **Nomor D berikutnya: D-7243.** Saksi ẓarf bebas berikutnya: **152**.
- **Hamka:** segmen 151 (tafsir ayat 153) dimulai RAW **2168183** / NORM **2115673** (kepala: 'Yaitu orang-orang Yahudi di Madinah. "Supaya diturunkan kepada mereka sebuah…"'). Segmen 150 berakhir RAW 2168183 (batas = "(pangkal ayat 153)." tag_end+1, konvensi D-7165).
- **Mishbah:** AYAT 153 dibuka mentah **1381588**; folio **ff 634** (jangkar 639, marginal 642); tag pdftotext 'A Y A T 153' baris 24506; header 'Kelompok XVIII ayat 153' baris 24538 (ff 636). AYAT 154–156 **tidak punya tag di mishbah2.txt** — blok 153 mencakup 153–170, seperti blok gabung 150–151; posisi 154 harus dicari lewat isi. AYAT 152 proper 1.384 kar (terjemahan 223 + komentar 1.161).
- **Mushaf:** halaman 102, rukuk 82, hizb 11, rubʿ 41, Juz 6 berlanjut.
- **Keadaan terbuka:** celah Mishbah 142–147 (folio 618–625, tindak lanjut manusia); Bimas gagal ke-70, lubang 335 ayat; Bayna.co mati; E8 TERBUKA; D-48 KONFLIK; F-334 = 95; D-1472 = 383/384; D-1503 tidak berubah (98/773, 97/772).

### §9.4 Catatan koreksi (2026-12-02)

**Koreksi atas §9.3 dossier 4:141–145 (putusan koordinator D-7165):** nilai serah terima dossier lalu untuk awal segmen 146 — RAW 2135895 / NORM 2084242 — SALAH sebesar 19 kar karena memakai AWAL tag jangkar. Nilai yang benar: tag "(pangkal ayat 148)" di RAW 2135895 (18 kar, ujung 2135912, titik 2135913); batas segmen 146 = **RAW 2135914 / NORM 2084262** (isi di 2135914: " Kalau dikatakan Allah tidak suka…", konten "Kalau" mulai 2135915). Dossier ini memakai 2135914/2084262 sebagai awal segmen 146; semua batas segmen di rentang ini mengikuti konvensi yang sama (tag_end+1). Nilai-nilai serah terima lain dari dossier lalu (Mishbah AYAT 148 dibuka 1363109, blok 148–152, folio ff 626, dst.) terverifikasi benar dan tidak berubah.

**Koreksi kedua atas dossier lalu:** dossier 4:141–145 tidak menyebut status tag "(pangkal ayat 152)" — di rentang ini ditemukan bahwa tag itu ADA sebagai varian terbelah baris "(pangkal ayat \n152)" (RAW 2159080/2159081); batas segmen 150 = 2159100 / NORM 2106926 (D-7219).

---

*Berkas kerja: `analisis-4-146-150.py` + `.out`, `translit-4-146-150.py` + `.out`, `analisis-tafsir-4-146-150.py` + `.out`, `paralel-4-146-150.py` + `.out`, `fetch-4-146-150-web.py`, `fetch-4-146-150-qac.py`, `parse-qac-4-146-150.py` + `.out`, `morph-rows-4-146-150.json`, `morph-table-4-146-150.json`, `qac-4-146-150/` (79 berkas), `qc-4-146-150/` (5 berkas), `aqc-4-146.json` … `aqc-4-150.json`, `aqc-id-4-146.json` … `aqc-id-4-150.json`, `surahquran-4-146.html` … `surahquran-4-150.html`, `qurano-4-146.html` … `qurano-4-150.html`, `surahquran-4-146-150-parsed.json`, `hamka-4-146-150.txt`, `mishbah-4-146-150.txt`, `mishbah-4-146-150-segments.json`, `bimas-4-146-webapi-verses.json`, `bimas-4-146-webapi-quran.json`, `bimas-4-146-attempt.json`, `bimas-quran-4-146-attempt.json`, `bimas-site-4-attempt-146-150.html`, `bayna-4-146-150.html`.*
