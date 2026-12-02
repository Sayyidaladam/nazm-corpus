# Dossier QS 4 An-Nisa' 4:151–155

**Rentang:** 4:151–155 (5 ayat) · **Juz:** 6 · **Surah:** An-Nisa' (4)
**Tanggal kerja:** 2 Desember 2026 · **Status:** SELESAI (dossier) — crosscheck BELUM DIKIRIM

## §1 Pendahuluan

Rentang ini melanjutkan blok Yahudi 4:150–152 dan membuka daftar kejahatan Bani Israil: ayat 151 (penutup kalimat 150 — merekalah orang-orang kafir yang sebenarnya, dengan siksaan yang menghinakan), 152 (orang-orang yang beriman kepada Allah dan SEMUA rasul tanpa membeda-bedakan menerima pahala mereka), 153 (Ahli Kitab meminta kitab diturunkan dari langit; mereka pernah meminta yang lebih besar — melihat Allah terang-terangan — lalu disambar petir; kemudian menyembah anak sapi sesudah bayyinat; dimaafkan; Musa diberi kekuasaan yang nyata), 154 (gunung diangkat ke atas mereka karena perjanjian; masuklah pintu gerbang sambil bersujud; jangan melanggar hari Sabat; janji yang kokoh), 155 (laknat atas mereka karena melanggar perjanjian, kufur terhadap ayat-ayat Allah, membunuh para nabi tanpa hak, dan berkata "hati kami tertutup" — padahal Allah telah mengunci hati mereka karena kekufuran mereka; hanya sedikit yang beriman). **Rentang ini adalah rentang pertama yang kehilangan Mishbah 154–155 sepenuhnya**: `mishbah2.txt` BERAKHIR di tengah AYAT 153 (D-5330, sudah dikunci di dossier 4:11–15) — blok 153 hanya tersedia terpotong (3.791 kar proper), dan 154–155 tidak ada di sumber lokal sama sekali. F-334 karena itu tidak dapat diukur untuk 154–155 dan hanya teramati parsial (0) untuk 153 — **F-334 tetap 95**. Hamka + Tahlili + Wajiz + Jalalayn + Mokhtasar dikerjakan penuh.

**Ringkasan angka rentang ini:**

| Ukuran | Nilai |
|---|---|
| Token (NTOK) | 8 / 17 / 37 / 19 / 22 = **103** |
| Karakter Arab (Tanzil) | 88 / 169 / 349 / 177 / 218 = **1.001** |
| Akar berbeda | 52 (57 lema; 4 akar berlema ganda) |
| Akar BARU | **1** (ṭ-b-ʿ) |
| Total akar lab | **646** (636 TERVALIDASI, 10 DRAF) — naik 1 |
| Lokus DRAF | **5** (ʾ-l-h ×5) |
| Saksi ẓarf BARU | **152** (*bayna* 4:152:7); bebas berikutnya **153** |
| Waqf | 6 (ۚ ×5, ۗ ×1); kumulatif total **937**; Surah 4 s.d. 4:155 = **231** |
| Mushaf | halaman 102 (151–154) → **103 BARU** (155); rukuk 82 (151–152) → **83 BARU** (153–155); hizb **11**; rubʿ **41**; juz **6** |
| F-334 | **95** (tetap; 153 observasi parsial 0 — tidak dihitung; 154–155 tidak dapat diukur) |
| D-1472 | **389/389** strong (384 + 5; normalizer diperluas D-7237 diterapkan) |
| D-1503 | **tidak berubah** (98/773, 97/772) |
| Bimas | **gagal ke-71**; lubang **340 ayat** (3:16–200 + 4:1–155) |
| Bayna.co | MATI (404; md5 BERBEDA lagi) |
| Nomor D | **D-7243–D-7293** (51 butir); berikutnya **D-7294** |

## §2 Metode

Sama seperti rentang lalu (dossier 4:146–150), dengan penekanan:

- **Teks Arab HANYA dari** `hidden_files/tanzil/quran-uthmani-txt2.txt`, diverifikasi SHA-256 byte-per-byte per ayat; salinan warisan tidak dipercaya, tidak ada transkripsi tangan. Berkas Tanzil SHA-256: `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (COCOK).
- **NTOK** dihitung sendiri dari Tanzil dan disilang QC v4 SEBELUM fetch QAC. QAC Leeds `wordmorphology.jsp` per lokus (103/103, bad = []), mentah disimpan di `qac-4-151-155/`, diparse ke `morph-rows-4-151-155.json`.
- **Terjemahan:** Kemenag 2019 + Saheeh International. Bimas dibaca langsung dan bukti gagalnya disimpan (403 terus). Quran.com resource 33 (R33) adalah redaksi ketiga, bukan Bimas 2019 — §3.5 diberi label DRAF. Transliterasi SKB 1987.
- **Tafsir** Hamka/Quraish Shihab/Kemenag diringkas dengan kata sendiri; uraian tafsir kosong TIDAK diisi dari tafsir lain. Status TERVALIDASI/DRAF per akar. Saksi ẓarf per-lokus (preseden B2). Asbab TAHAN DRAF bila belum terverifikasi dari sumber primer. Qiraat selain Hafs DRAF tanpa tabel varian (pola grep mencakup "membaca" selain "dibaca"). Akar baru diverifikasi 0-hit pola eksak `| akar |` atas seluruh berkas .md di hidden_files (841 berkas).
- **F-334** metode TERKUNCI (sensitif-tanda-baca, atas blok Mishbah UTUH termasuk terjemahan dan komentar — jangan hitung ulang rentang lalu). Blok 153 yang TERPOTONG bukan blok utuh, sehingga tidak dapat diukur menurut metode terkunci; observasi parsialnya dicatat tetapi TIDAK dihitung. **Folio Mishbah** pakai rantai ff sebagai angka kerja DRAF; konflik D-6200 tidak dicoba diperbaiki. **Normalisasi AQC** U+0621→U+0654 hanya per-lokus, tidak pernah global (D-5839/D-6039). Prosedur strip AQC: strip U+06ED + U+06E2; difflib autojunk=False.
- **Koordinat Hamka** dilaporkan NORM + RAW; NORM = len(norm(raw[:off])) dengan norm = collapse whitespace (re.sub(r'-\s*\n\s*','',s) lalu re.sub(r'\s+',' ',s) lalu strip). Berkas `hamka02.txt` TIDAK pernah dire-OCR. Sebelum menyimpulkan batas manual/ketiadaan tag, periksa (a) varian garbled, (b) tag "(ayat NNN)" sebagai jangkar alternatif, (c) tag TERBELAH BARIS.
- **Konvensi batas Hamka D-7165 (putusan koordinator, WAJIB):** batas segmen = tag_end+1, yaitu posisi pertama SETELAH tag jangkar + titik penutupnya — BUKAN awal tag.
- **D-1472 normalizer DIPERLUAS (putusan koordinator D-7237):** kupas koma penutup (`,`) di samping `.?! " ' ’` dan spasi. Dipakai mulai rentang ini; D-1472 lama 383/384 sudah terkoreksi menjadi 384/384 oleh putusan itu.
- Perintah verifikasi exit-code-safe (`grep -c ... || true`, `diff ... || true` bila perbedaan diharapkan); nilai dari hitungan/output, bukan exit code.

## §3 Teks dan terjemahan

### §3.1 Teks Arab (Tanzil) + transliterasi SKB 1987

**4:151** — NTOK 8 (9 − 1 − 0); 88 kar; SHA-256 `0cf262d460aadffe2f32e8cfc1474c031c3a63be9c59afd792af4c9db82b6f52`.

> أُو۟لَٰٓئِكَ هُمُ ٱلْكَٰفِرُونَ حَقًّا ۚ وَأَعْتَدْنَا لِلْكَٰفِرِينَ عَذَابًا مُّهِينًا

*ulāika humu l-kāfirūna ḥaqqan wa-aʿtadnā lil'kāfirīna ʿadhāban muhīnan*

**4:152** — NTOK 17 (18 − 1 − 0); 169 kar; SHA-256 `45e2d3dc6d9cdb7c4fb3bf0461a4bf643de3afa1a556ef804060f5137cd8c4c2`.

> وَٱلَّذِينَ ءَامَنُوا۟ بِٱللَّهِ وَرُسُلِهِۦ وَلَمْ يُفَرِّقُوا۟ بَيْنَ أَحَدٍ مِّنْهُمْ أُو۟لَٰٓئِكَ سَوْفَ يُؤْتِيهِمْ أُجُورَهُمْ ۗ وَكَانَ ٱللَّهُ غَفُورًا رَّحِيمًا

*wa-alladhīna āmanū bil-lahi warusulihi walam yufarriqū bayna aḥadin min'hum ulāika sawfa yu'tīhim ujūrahum wakāna l-lahu ghafūran raḥīman*

**4:153** — NTOK 37 (40 − 3 − 0); 349 kar; SHA-256 `e15fa920ac3956b0f0ae4f02586f587a3a6471d9a129fc645ff283975a82b7f2`.

> يَسْـَٔلُكَ أَهْلُ ٱلْكِتَٰبِ أَن تُنَزِّلَ عَلَيْهِمْ كِتَٰبًا مِّنَ ٱلسَّمَآءِ ۚ فَقَدْ سَأَلُوا۟ مُوسَىٰٓ أَكْبَرَ مِن ذَٰلِكَ فَقَالُوٓا۟ أَرِنَا ٱللَّهَ جَهْرَةً فَأَخَذَتْهُمُ ٱلصَّٰعِقَةُ بِظُلْمِهِمْ ۚ ثُمَّ ٱتَّخَذُوا۟ ٱلْعِجْلَ مِنۢ بَعْدِ مَا جَآءَتْهُمُ ٱلْبَيِّنَٰتُ فَعَفَوْنَا عَن ذَٰلِكَ ۚ وَءَاتَيْنَا مُوسَىٰ سُلْطَٰنًا مُّبِينًا

*yasaluka ahlu l-kitābi an tunazzila ʿalayhim kitāban mina l-samāi faqad sa-alū mūsā akbara min dhālika faqālū arinā l-laha jahratan fa-akhadhathumu l-ṣāʿiqatu biẓul'mihim thumma ittakhadhū l-ʿij'la min baʿdi mā jāathumu l-bayinātu faʿafawnā ʿan dhālika waātaynā mūsā sul'ṭānan mubīnan*

**4:154** — NTOK 19 (19 − 0 − 0); 177 kar; SHA-256 `624e7f979924893901b60abe1ebef1a3fdfdcfdb1aa2577f213d249ea67773a1`.

> وَرَفَعْنَا فَوْقَهُمُ ٱلطُّورَ بِمِيثَٰقِهِمْ وَقُلْنَا لَهُمُ ٱدْخُلُوا۟ ٱلْبَابَ سُجَّدًا وَقُلْنَا لَهُمْ لَا تَعْدُوا۟ فِى ٱلسَّبْتِ وَأَخَذْنَا مِنْهُم مِّيثَٰقًا غَلِيظًا

*warafaʿnā fawqahumu l-ṭūra bimīthāqihim waqul'nā lahumu ud'khulū l-bāba sujjadan waqul'nā lahum lā taʿdū fī l-sabti wa-akhadhnā min'hum mīthāqan ghalīẓan*

**4:155** — NTOK 22 (23 − 1 − 0); 218 kar; SHA-256 `3a49bbf798a92845bd57038ae0ee4af0c5459cf259c47ceac136739994481662`.

> فَبِمَا نَقْضِهِم مِّيثَٰقَهُمْ وَكُفْرِهِم بِـَٔايَٰتِ ٱللَّهِ وَقَتْلِهِمُ ٱلْأَنۢبِيَآءَ بِغَيْرِ حَقٍّ وَقَوْلِهِمْ قُلُوبُنَا غُلْفٌۢ ۚ بَلْ طَبَعَ ٱللَّهُ عَلَيْهَا بِكُفْرِهِمْ فَلَا يُؤْمِنُونَ إِلَّا قَلِيلًا

*fabimā naqḍihim mīthāqahum wakuf'rihim biāyāti l-lahi waqatlihimu l-anbiyāa bighayri ḥaqqin waqawlihim qulūbunā ghul'fun bal ṭabaʿa l-lahu ʿalayhā bikuf'rihim falā yu'minūna illā qalīlan*

**Kumulatif:** Surah 4 s.d. 4:155 = **3.334 token** (3.231 + 103); Juz 6 s.d. 4:155 = **153** (50 + 103); total lab = **12.931 + 29 kata Fatihah** (12.828 + 103). Total karakter Arab rentang ini 1.001 kar.

**Transliterasi:** 0 divergensi vs bentuk token QAC di luar hifen/apostrof/hamzah/ā-Allāh. Koreksi terhadap keluaran mentah skrip `translit-4-151-155.py`: skrip menghasilkan `ūlāʾika` untuk 151:1 dan 152:10 — dipakai bentuk QAC *ulāika*; skrip menghasilkan `lil-kāfirīna` untuk 151:6 — dipakai *lil'kāfirīna*; skrip menghasilkan `minhum` untuk 152:9 dan 154:17 — dipakai *min'hum*; skrip menghasilkan `yuʾtīhim` untuk 152:12 — dipakai *yu'tīhim*; skrip menghasilkan `llāhu/llāha/llāhi` — dipakai *l-lahu/l-laha/l-lahi* (preseden 131:30); skrip menghasilkan `yasʾluka` untuk 153:1 — dipakai *yasaluka*; skrip menghasilkan `lsamāʾi` untuk 153:9 — dipakai *l-samāi*; skrip menghasilkan `saʾalū` untuk 153:11 — dipakai *sa-alū*; skrip menghasilkan `lṣāʿiqatu` untuk 153:21 — dipakai *l-ṣāʿiqatu*; skrip menghasilkan `biẓulmihim` untuk 153:22 — dipakai *biẓul'mihim*; skrip menghasilkan `l-ʿijla` untuk 153:25 — dipakai *l-ʿij'la*; skrip menghasilkan `jāʾathumu` untuk 153:29 — dipakai *jāathumu*; skrip menghasilkan `sulṭānan` untuk 153:36 — dipakai *sul'ṭānan*; skrip menghasilkan `lṭūra` untuk 154:3 — dipakai *l-ṭūra*; skrip menghasilkan `waqulnā` untuk 154:5/10 — dipakai *waqul'nā*; skrip menghasilkan `idkhulū` untuk 154:7 — dipakai *ud'khulū*; skrip menghasilkan `lsabti` untuk 154:15 — dipakai *l-sabti*; skrip menghasilkan `wakufrihim` untuk 155:4 — dipakai *wakuf'rihim*; skrip menghasilkan `lanbiyāʾa` untuk 155:8 — dipakai *l-anbiyāa*; skrip menghasilkan `ghulfun` untuk 155:13 — dipakai *ghul'fun*; skrip menghasilkan `bikufrihim` untuk 155:18 — dipakai *bikuf'rihim*; skrip menghasilkan `yuʾminūna` untuk 155:20 — dipakai *yu'minūna*. (D-7243–D-7249)

**Waqf rentang ini:** 6 tanda — ۚ ×5 (151:4, 153:9, 153:22, 153:31, 155:13), ۗ ×1 (152:13). Kumulatif total s.d. 4:155 = **937** (ۛ 4 / ۖ 277 / ۗ 234 / ۚ 371 / ۙ 6 / ۞ 39 / ۘ 6); Surah 4 saja s.d. 4:155 = **231** (225 + 6). Tidak ada codepoint baru vs Surah 2. (D-7250)

### §3.2 Codepoint per kata (Tanzil)

| Ayat | syaddah | dagger-alif | waslah | maddah | sukun | U+06DF | fathatan | kasratan | dammatan | U+06E2 | U+06E6 | U+0654 | tatweel | U+0621 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4:151 | 2 | 3 | 1 | 1 | 4 | 1 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4:152 | 6 | 1 | 3 | 1 | 8 | 3 | 2 | 1 | 0 | 0 | 1 | 0 | 0 | 1 |
| 4:153 | 9 | 9 | 7 | 4 | 19 | 3 | 4 | 0 | 0 | 1 | 0 | 1 | 1 | 3 |
| 4:154 | 4 | 2 | 4 | 0 | 12 | 2 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4:155 | 5 | 2 | 3 | 1 | 14 | 0 | 1 | 1 | 1 | 2 | 0 | 1 | 1 | 1 |
| **Total** | **26** | **17** | **18** | **7** | **57** | **9** | **13** | **2** | **1** | **3** | **1** | **2** | **2** | **5** |

Rincian per kata (lokus QAC) — 4:151: kata 1 dagger-alif×1 maddah×1 U+06DF×1; 3 dagger-alif×1 waslah×1 sukun×1; 4 syaddah×1 fathatan×1; 5 sukun×2; 6 dagger-alif×1 sukun×1; 7 fathatan×1; 8 syaddah×1 fathatan×1. — 4:152: kata 1 syaddah×1 waslah×1; 2 U+06DF×1 U+0621×1; 3 syaddah×1 waslah×1; 4 U+06E6×1; 5 sukun×1; 6 syaddah×1 U+06DF×1; 7 sukun×1; 8 kasratan×1; 9 syaddah×1 sukun×2; 10 dagger-alif×1 maddah×1 U+06DF×1; 11 sukun×1; 12 sukun×2; 13 sukun×1; 15 syaddah×1 waslah×1; 16 fathatan×1; 17 syaddah×1 fathatan×1. — 4:153: kata 1 sukun×1 U+0654×1 tatweel×1; 2 sukun×1; 3 dagger-alif×1 waslah×1 sukun×1; 5 syaddah×1; 6 sukun×2; 7 dagger-alif×1 fathatan×1; 8 syaddah×1; 9 syaddah×1 waslah×1 maddah×1 U+0621×1; 10 sukun×1; 11 U+06DF×1; 12 dagger-alif×1 maddah×1; 13 sukun×1; 15 dagger-alif×1; 16 maddah×1 U+06DF×1; 18 syaddah×1 waslah×1; 19 sukun×1 fathatan×1; 20 sukun×1; 21 syaddah×1 dagger-alif×1 waslah×1; 22 sukun×2; 23 syaddah×1; 24 syaddah×1 waslah×1 U+06DF×1; 25 waslah×1 sukun×2; 26 U+06E2×1; 27 sukun×1; 29 maddah×1 sukun×1 U+0621×1; 30 syaddah×1 dagger-alif×1 waslah×1 sukun×1; 31 sukun×1; 33 dagger-alif×1; 34 sukun×1 U+0621×1; 35 dagger-alif×1; 36 dagger-alif×1 sukun×1 fathatan×1; 37 syaddah×1 fathatan×1. — 4:154: kata 1 sukun×1; 2 sukun×1; 3 syaddah×1 waslah×1; 4 dagger-alif×1 sukun×1; 5 sukun×1; 7 waslah×1 sukun×1 U+06DF×1; 8 waslah×1 sukun×1; 9 syaddah×1 fathatan×1; 10 sukun×1; 11 sukun×1; 13 sukun×1 U+06DF×1; 15 syaddah×1 waslah×1 sukun×1; 16 sukun×1; 17 sukun×1; 18 syaddah×1 dagger-alif×1 fathatan×1; 19 fathatan×1. — 4:155: kata 2 sukun×1; 3 syaddah×1 dagger-alif×1 sukun×1; 4 sukun×1; 5 dagger-alif×1 U+0654×1 tatweel×1; 6 syaddah×1 waslah×1; 7 sukun×1; 8 waslah×1 maddah×1 sukun×1 U+06E2×1 U+0621×1; 9 sukun×1; 10 syaddah×1 kasratan×1; 11 sukun×2; 13 sukun×1 dammatan×1 U+06E2×1; 14 sukun×1; 16 syaddah×1 waslah×1; 17 sukun×1; 18 sukun×2; 20 sukun×1; 21 syaddah×1; 22 fathatan×1. (D-7251)

Catatan: dua tatweel Tanzil di rentang ini adalah 153:1 *yasaluka* (يَسْـَٔلُكَ) dan 155:5 *biāyāti* (بِـَٔايَٰتِ) — keduanya pada hamzah sesudah alif. Rentang lalu (146–150) tatweel Tanzil 0.

### §3.3 Bimas (Kemenag 2019) — GAGAL ke-71

Bimas **gagal ke-71**. API masih 403 (34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — identik dengan rentang-rentang lalu); shell situs/api-v1 4.999 byte (md5 `1caa43f0912bba57f94bc772dec7c13a` — identik). Bukti disimpan: `bimas-4-151-webapi-verses.json`, `bimas-4-151-webapi-quran.json`, `bimas-4-151-attempt.json`, `bimas-quran-4-151-attempt.json`, `bimas-site-4-attempt-151-155.html`. **Lubang kini 340 ayat** (3:16–200 + 4:1–155; 335 + 5). Terjemahan Kemenag 2019 untuk rentang ini tetap TIDAK dapat dibaca dari sumber primernya; §3.5 memakai R33 sebagai redaksi ketiga dan diberi label DRAF. (D-7252)

Bayna.co **MATI**: 404, 5.419 byte, md5 `c5f029581765c1a7a99448a51ef4e53b` — BERBEDA lagi dari rentang lalu (`38e981bbc172129d12abc6668e08677d` pada 4:146–150). Bukti: `bayna-4-151-155.html`. (D-7253)

### §3.4 Saheeh International (Quran.com API v4, translation 20)

Mentah **1.236 kar**; bersih sesudah strip `<sup>` **1.178 kar** (102 / 180 / 360 / 217 / 319). `<sup>` 2 (keduanya 4:155, foot_note 196157 dan 196156).

**4:151** (102 kar): "Those are the disbelievers, truly. And We have prepared for the disbelievers a humiliating punishment."

**4:152** (180 kar): "But they who believe in Allāh and His messengers and do not discriminate between any of them - to those He is going to give their rewards. And ever is Allāh Forgiving and Merciful."

**4:153** (360 kar): "The People of the Scripture ask you to bring down to them a book from the heaven. But they had asked of Moses [even] greater than that and said, \"Show us Allāh outright,\" so the thunderbolt struck them for their wrongdoing. Then they took the calf [for worship] after clear evidences had come to them, and We pardoned that. And We gave Moses a clear authority."

**4:154** (217 kar): "And We raised over them the mount for [refusal of] their covenant; and We said to them, \"Enter the gate bowing humbly\"; and We said to them, \"Do not transgress on the sabbath\"; and We took from them a solemn covenant."

**4:155** (319 kar bersih; mentah 377): "And [We cursed them] for their breaking of the covenant and their disbelief in the signs of Allāh and their killing of the prophets without right and their saying, \"Our hearts are wrapped\" [i.e., sealed against reception]. Rather, Allāh has sealed them because of their disbelief, so they believe not, except for a few." (D-7254)

Catatan: Saheeh 155 memakai sisipan "[We cursed them]" (dengan sup foot_note) — predikat yang dihilangkan dari matn Arab (elipsis *fa-bi-mā…* tanpa jawab yang dinyatakan) — dicatat apa adanya, bukan kesalahan.

### §3.5 Kemenag 2019 vs pra-2019 — DRAF

**§3.5 ini DRAF.** Bimas gagal (lihat §3.3), sehingga terjemahan Kemenag 2019 TIDAK dapat dibaca dari sumber primernya. Yang dibandingkan di sini adalah Quran.com resource 33 (R33, redaksi ketiga) dengan terjemahan pra-2019 (AlQuranCloud `id.indonesian`). R33 BUKAN Bimas 2019.

**R33:** mentah **1.610 kar** (113 / 209 / 506 / 371 / 411); bersih sesudah strip `<sup>` **1.523 kar** (113 / 209 / 477 / 342 / 382). `<sup>` 3 (153×1 foot_note 135191; 154×1 foot_note 135192; 155×1 foot_note 135193).

**Pra-2019:** **1.591 kar** (132 / 217 / 469 / 368 / 405).

**Rasio difflib** R33 vs pra-2019 (kata-per-kata, autojunk=False): **0,6452 / 0,6552 / 0,6818 / 0,6735 / 0,5825**.

**Teks R33 (bersih):**

**4:151** (113 kar): "merekalah orang-orang kafir yang sebenarnya. Dan Kami sediakan untuk orang-orang kafir itu azab yang menghinakan."

**4:152** (209 kar): "Adapun orang-orang yang beriman kepada Allah dan Rasul-rasul-Nya dan tidak membeda-bedakan di antara mereka (para Rasul), kelak Allah akan memberikan pahala kepada mereka. Allah Maha Pengampun, Maha Penyayang."

**4:153** (477 kar): "(Orang-orang) Ahli Kitab meminta kepadamu (Muhammad) agar engkau menurunkan suatu Kitab dari langit kepada mereka. Sesungguhnya mereka telah meminta kepada Musa yang lebih besar dari itu. Mereka berkata, \"Perlihatkanlah Allah kepada kami secara nyata.\" Maka mereka disambar petir karena kezalimannya. Kemudian mereka menyembah anak sapi, setelah mereka melihat bukti-bukti yang nyata, namun demikian Kami maafkan mereka, dan telah Kami berikan kepada Musa kekuasaan yang nyata."

**4:154** (342 kar): "Dan Kami angkat gunung (Sinai) di atas mereka untuk (menguatkan) perjanjian mereka. Dan Kami perintahkan kepada mereka, \"Masukilah pintu gerbang (Baitulmaqdis) itu sambil bersujud,\" dan Kami perintahkan (pula), kepada mereka, \"Janganlah kamu melanggar peraturan mengenai hari Sabat. Dan Kami telah mengambil dari mereka perjanjian yang kokoh."

**4:155** (382 kar): "Maka (Kami hukum mereka), karena mereka melanggar perjanjian itu, dan karena kekafiran mereka terhadap keterangan-keterangan Allah, serta karena mereka telah membunuh Nabi-nabi tanpa hak (alasan yang benar) dan karena mereka mengatakan, \"Hati kami tertutup.\" Sebenarnya, Allah telah mengunci hati mereka karena kekafirannya, karena itu hanya sebagian kecil dari mereka yang beriman,"

**Teks pra-2019:**

**4:151** (132 kar): "merekalah orang-orang yang kafir sebenar-benarnya. Kami telah menyediakan untuk orang-orang yang kafir itu siksaan yang menghinakan."

**4:152** (217 kar): "Orang-orang yang beriman kepada Allah dan para rasul-Nya dan tidak membeda-bedakan seorangpun di antara mereka, kelak Allah akan memberikan kepada mereka pahalanya. Dan adalah Allah Maha Pengampun lagi Maha Penyayang."

**4:153** (469 kar): "Ahli Kitab meminta kepadamu agar kamu menurunkan kepada mereka sebuah Kitab dari langit. Maka sesungguhnya mereka telah meminta kepada Musa yang lebih besar dari itu. Mereka berkata: \"Perlihatkanlah Allah kepada kami dengan nyata\". Maka mereka disambar petir karena kezalimannya, dan mereka menyembah anak sapi, sesudah datang kepada mereka bukti-bukti yang nyata, lalu Kami maafkan (mereka) dari yang demikian. Dan telah Kami berikan kepada Musa keterangan yang nyata."

**4:154** (368 kar): "Dan telah Kami angkat ke atas (kepala) mereka bukit Thursina untuk (menerima) perjanjian (yang telah Kami ambil dari) mereka. Dan kami perintahkan kepada mereka: \"Masuklah pintu gerbang itu sambil bersujud\", dan Kami perintahkan (pula) kepada mereka: \"Janganlah kamu melanggar peraturan mengenai hari Sabtu\", dan Kami telah mengambil dari mereka perjanjian yang kokoh."

**4:155** (405 kar): "Maka (Kami lakukan terhadap mereka beberapa tindakan), disebabkan mereka melanggar perjanjian itu, dan karena kekafiran mereka terhadap keterangan-keterangan Allah dan mereka membunuh nabi-nabi tanpa (alasan) yang benar dan mengatakan: \"Hati kami tertutup\". Bahkan, sebenarnya Allah telah mengunci mati hati mereka karena kekafirannya, karena itu mereka tidak beriman kecuali sebahagian kecil dari mereka."

**Perbedaan pokok R33 vs pra-2019 per ayat:**

- **151:** R33 "merekalah orang-orang kafir yang sebenarnya. Dan Kami sediakan" vs pra "merekalah orang-orang yang kafir sebenar-benarnya. Kami telah menyediakan"; R33 "azab yang menghinakan" vs pra "siksaan yang menghinakan".
- **152:** R33 "Adapun orang-orang yang beriman" vs pra "Orang-orang yang beriman"; R33 "di antara mereka (para Rasul), kelak Allah akan memberikan pahala kepada mereka. Allah Maha Pengampun, Maha Penyayang" vs pra "di antara mereka, kelak Allah akan memberikan kepada mereka pahalanya. Dan adalah Allah Maha Pengampun lagi Maha Penyayang".
- **153:** R33 "(Orang-orang) Ahli Kitab meminta kepadamu (Muhammad) agar engkau menurunkan" vs pra "Ahli Kitab meminta kepadamu agar kamu menurunkan"; R33 "setelah mereka melihat bukti-bukti yang nyata, namun demikian Kami maafkan mereka" vs pra "sesudah datang kepada mereka bukti-bukti yang nyata, lalu Kami maafkan (mereka) dari yang demikian"; R33 "kekuasaan yang nyata" vs pra "keterangan yang nyata".
- **154:** R33 "Dan Kami angkat gunung (Sinai) di atas mereka untuk (menguatkan) perjanjian mereka" vs pra "Dan telah Kami angkat ke atas (kepala) mereka bukit Thursina untuk (menerima) perjanjian (yang telah Kami ambil dari) mereka"; R33 "hari Sabat" vs pra "hari Sabtu".
- **155:** R33 "Maka (Kami hukum mereka), karena mereka melanggar perjanjian itu" vs pra "Maka (Kami lakukan terhadap mereka beberapa tindakan), disebabkan mereka melanggar perjanjian itu"; R33 "Sebenarnya, Allah telah mengunci hati mereka karena kekafirannya, karena itu hanya sebagian kecil dari mereka yang beriman," vs pra "Bahkan, sebenarnya Allah telah mengunci mati hati mereka karena kekafirannya, karena itu mereka tidak beriman kecuali sebahagian kecil dari mereka."

**Tanda akhir ayat R33 vs pra-2019:** 151 "." vs "." (sama); 152 "." vs "." (sama); 153 "." vs "." (sama); 154 "." vs "." (sama); **155 "," vs "." (BERBEDA — R33 berakhir koma, kalimat bersambung ke 156; pra-2019 berakhir titik)**. (D-7255–D-7258)

**Catatan teks R33 154:** kutip pembuka kedua (`"Janganlah kamu melanggar peraturan mengenai hari Sabat.`) tidak pernah ditutup sebelum titik akhir ayat — dicatat apa adanya dari berkas Quran.com, bukan kesalahan salin lab.

**§3.5 DRAF.** Verifikasi akhir terhadap cetak Kemenag 2019 menunggu Bimas hidup kembali. (D-7259)

### §3.6 QC v4 + AQC + batas mushaf

**QC v4** (Quran.com `text_uthmani` vs Tanzil, kata-per-kata): kata murni **COCOK 5/5**; strict **0/5** (kelimanya berbeda — tatweel); **5/5 sesudah strip tatweel**. Tatweel QC total **15** vs Tanzil 2 — 151 kata 1 (*ulāika*), 3 (*l-kāfirūna*), 6 (*lil'kāfirīna*); 152 kata 10 (*ulāika*); 153 kata 1 (*yasaluka*), 3 (*l-kitābi*), 7 (*kitāban*), 21 (*l-ṣāʿiqatu*), 30 (*l-bayinātu*), 36 (*sul'ṭānan*); 154 kata 4 (*bimīthāqihim*), 18 (*mīthāqan*); 155 kata 3 (*mīthāqahum*), 5 (*biāyāti* ×2). Tatweel Tanzil hanya 2: 153 kata 1 (*yasaluka*) dan 155 kata 5 (*biāyāti* ×1 dari 2 tatweel QC). (D-7260)

**AQC** (AlQuranCloud `quran-uthmani` vs Tanzil — dipakai HANYA sebagai pembanding ortografi, bukan sumber Arab): U+06ED total **12 vs Tanzil 0**; U+06E2 **5 vs 3**; U+06E6 **1=1**; tatweel 2=2; U+0621 **5=5**; U+0654 2=2; U+06DF 9=9. **Strip-U+06ED saja 3/5** (151, 153, 154); **strip-06ED+06E2 5/5** (+tatweel 5/5). Residu pasca-strip: **kosong 5/5**. Tidak ada normalisasi per-lokus yang diperlukan. (D-7261)

**Ilustrasi kelima belas aturan D-5839/D-6039:** normalisasi satu-arah U+0621→U+0654 pada sisi AQC saja secara GLOBAL akan MERUSAK 5 lokus yang kedua sumbernya sudah sepakat pada U+0621: 152:2 *āmanū*, 153:9 *l-samāi*, 153:31 *jāathumu*, 153:37 *waātaynā*, 155:8 *l-anbiyāa*. Normalisasi hanya per-lokus, tidak pernah global. (D-7262)

**Batas mushaf** (QC + AQC sepakat **5/5**): halaman **102** (151–154), **halaman 103 BARU** (155); rukuk **82** (151–152) → **rukuk 83 BARU** (153–155); hizb **11** (kelima ayat); rubʿ **41** (kelima ayat); juz **6** (kelima ayat). (D-7263)

## §4 Morfologi (QAC Leeds, 103/103)

QAC Leeds `wordmorphology.jsp` per lokus: **103/103 diambil, bad = []**. Komposisi: **73 berkonten (68 TERVALIDASI + 5 DRAF) + 30 fungsi = 103**. Per ayat: 151 — 6 (6T+0D) + 2; 152 — 12 (10T+2D) + 5; 153 — 24 (23T+1D) + 13; 154 — 14 (14T+0D) + 5; 155 — 17 (15T+2D) + 5. **0 mismatch fungsi-vs-akar; 0 mismatch kata-vs-tokenline**. (D-7264)

**52 akar berbeda; 57 lema; 4 akar berlema ganda:** k-f-r (*kāfir* / *kufr*), b-y-n (*bayna* / *bayyina* / *mubīn*), q-w-l (*qāla* / *qawl*), ʾ-kh-dh (*akhadha* / *ittakhadha*). (D-7265)

**1 akar baru: ṭ-b-ʿ** (155:15 *ṭabaʿa*). Semua 51 akar lainnya sudah muncul dengan pola eksak `| akar |` di 841 berkas .md di hidden_files (0-hit: hanya [ṭ-b-ʿ]). **Total akar lab menjadi 646 (636 TERVALIDASI, 10 DRAF)** — naik 1 dari 645. (D-7266)

**Lokus DRAF (5, semua ʾ-l-h):** 152:3, 152:15, 153:18, 155:6, 155:16. (D-7267)

**Satu saksi ẓarf baru** (nomor baru per lokus, preseden B2): **saksi 152 = *bayna* 4:152:7** (LOC, b-y-n). Bebas berikutnya **153**. (D-7268)

**Bukan saksi:** *fawqahumu* 154:2 (LOC, f-w-q — berkonten, BUKAN saksi; preseden *fawqa* 4:11:12 dan 2:212:12); *mūsā* 153:12 dan 153:35 (PN tanpa akar QAC — nama diri, fungsi); *fabimā* 155:1 (CONJ, tanpa akar → fungsi); *faqad* 153:10 (REM, tanpa akar → fungsi); *falā* 155:19 (REM, tanpa akar → fungsi); *sawfa* 152:11 (FUT, tanpa akar → fungsi, preseden 56:5). (D-7269)

**Lema tanpa preseden di tabel lalu** (dipakai bentuk QAC): *aʿtada* (151:5), *samāʾ* (153:9), *akbar* (153:13), *ṣāʿiqa* (153:21), *ʿijl* (153:25), *bayyina* (153:30), *ṭūr* (154:3), *bāb* (154:8), *sājid* (154:9), *naqḍ* (155:2), *qatl* (155:7), *rafaʿa* (154:1), *ʿadā* (154:13), *ṭabaʿa* (155:15), *aghlaf* (155:13 — jamak *ghulfun*, singular *aghlaf*). Preseden yang sudah terverifikasi: *kāfir* 4:101:19; *ḥaqq* 4:122:16; *ʿadhāb* 4:102:61; *muhīn* 4:101:19; *ʾāmana* 4:122:2; *rasūl* 4:150:5; *farraqa* 4:150:8; *bayna* 4:150:9; *aḥad* 4:43:28; *ātā* 4:2:1; *ajr* 4:114:25 (lema *ajr* untuk jamak *ujūr*, preseden 2:24:27); *kāna* 4:1:26; *ghafūr* 4:106:6; *raḥīm* 4:106:7; *saʾala* 4:32:18; *ahl* 4:123:5; *kitāb* 4:103:19; *nazzala* 4:136:9; *arā* 4:105:10; *qāla* 4:5:13; *jahr* 4:148:4; *akhadha* 4:102:11; *ẓulm* 4:10:6; *ittakhadha* 4:150:19; *baʿd* 4:11:50; *jāʾa* 4:62:9; *ʿafā* 4:149:7; *sulṭān* 4:144:16; *mubīn* 4:101:23; *fawq* 4:11:12; *mīthāq* 4:21:10; *dakhala* 4:124:12; *sabt* 4:47:24; *ghalīẓ* 4:21:11; *āyah* 4:140:9 (lema *āyah*); *nabī* 4:69:12; *ghayr* 4:11:12; *qalb* 4:63:7; *qalīl* 4:142:19; *kufr* 4:137:12; *qawl* 4:108:16. (D-7270)

**Catatan kelas partikel (D-7271):** kelas = tag pertama QAC per lokus (aturan D-7211) untuk kata yang seluruhnya partikel: *faqad* 153:10 → **REM** — QAC lokus ini menandai REM (*prefixed resumption particle*), BERBEDA dengan *faqad* di lokus lain yang QAC-nya menandai RSLT (4:116:17, 4:119:18, 4:136:25, 4:80:4, 4:100:23); *falā* 155:19 → **REM** (tag pertama QAC lokus ini; preseden *falā* REM 4:135:23, 4:46:35, 4:65:1, 4:89:8 vs RSLT di lokus lain — variasinya mengikuti tag QAC per lokus); *fabimā* 155:1 → **CONJ** (tag pertama; tanpa preseden *fabimā* di tabel lalu). Untuk kata berkonten berawalan partikel dipakai tag kontennya, mengikuti preseden rentang lalu (*wakāna* → V 4:147:8, 4:148:11; *warusulihi* → N 4:150:5): *wa-aʿtadnā* 151:5 → **V**. Catatan: preseden lama *wa-anzala* 4:113:19 memakai CIRC — inkonsistensi ini dicatat di §9.2 butir 5.

**Kelas:** berkonten V 23, N 39, ADJ 4, PN 5, LOC 2; fungsi DEM 4, PRON 1, REL 2, NEG 1, P 11, FUT 1, SUB 1, REM 2, PN 2, CONJ 2, PRO 1, RET 1, RES 1. (D-7272)

### Tabel morfologi per lokus

| Lokus | Kata | Lema | Akar | Kelas | Status |
|---|---|---|---|---|---|
| 151:1 | ulāika | — | — | DEM | fungsi |
| 151:2 | humu | — | — | PRON | fungsi |
| 151:3 | l-kāfirūna | kāfir | k-f-r | N | TERVALIDASI |
| 151:4 | ḥaqqan | ḥaqq | ḥ-q-q | N | TERVALIDASI |
| 151:5 | wa-aʿtadnā | aʿtada | ʿ-t-d | V | TERVALIDASI |
| 151:6 | lil'kāfirīna | kāfir | k-f-r | N | TERVALIDASI |
| 151:7 | ʿadhāban | ʿadhāb | ʿ-dh-b | N | TERVALIDASI |
| 151:8 | muhīnan | muhīn | h-w-n | ADJ | TERVALIDASI |
| 152:1 | wa-alladhīna | — | — | REL | fungsi |
| 152:2 | āmanū | ʾāmana | ʾ-m-n | V | TERVALIDASI |
| 152:3 | bil-lahi | Allāh | ʾ-l-h | PN | DRAF |
| 152:4 | warusulihi | rasūl | r-s-l | N | TERVALIDASI |
| 152:5 | walam | — | — | NEG | fungsi |
| 152:6 | yufarriqū | farraqa | f-r-q | V | TERVALIDASI |
| 152:7 | bayna | bayna | b-y-n | LOC | TERVALIDASI (saksi 152) |
| 152:8 | aḥadin | aḥad | ʾ-ḥ-d | N | TERVALIDASI |
| 152:9 | min'hum | — | — | P | fungsi |
| 152:10 | ulāika | — | — | DEM | fungsi |
| 152:11 | sawfa | — | — | FUT | fungsi |
| 152:12 | yu'tīhim | ātā | ʾ-t-y | V | TERVALIDASI |
| 152:13 | ujūrahum | ajr | ʾ-j-r | N | TERVALIDASI |
| 152:14 | wakāna | kāna | k-w-n | V | TERVALIDASI |
| 152:15 | l-lahu | Allāh | ʾ-l-h | PN | DRAF |
| 152:16 | ghafūran | ghafūr | gh-f-r | N | TERVALIDASI |
| 152:17 | raḥīman | raḥīm | r-ḥ-m | ADJ | TERVALIDASI |
| 153:1 | yasaluka | saʾala | s-ʾ-l | V | TERVALIDASI |
| 153:2 | ahlu | ahl | ʾ-h-l | N | TERVALIDASI |
| 153:3 | l-kitābi | kitāb | k-t-b | N | TERVALIDASI |
| 153:4 | an | — | — | SUB | fungsi |
| 153:5 | tunazzila | nazzala | n-z-l | V | TERVALIDASI |
| 153:6 | ʿalayhim | — | — | P | fungsi |
| 153:7 | kitāban | kitāb | k-t-b | N | TERVALIDASI |
| 153:8 | mina | — | — | P | fungsi |
| 153:9 | l-samāi | samāʾ | s-m-w | N | TERVALIDASI |
| 153:10 | faqad | — | — | REM | fungsi |
| 153:11 | sa-alū | saʾala | s-ʾ-l | V | TERVALIDASI |
| 153:12 | mūsā | — | — | PN | fungsi |
| 153:13 | akbara | akbar | k-b-r | N | TERVALIDASI |
| 153:14 | min | — | — | P | fungsi |
| 153:15 | dhālika | — | — | DEM | fungsi |
| 153:16 | faqālū | qāla | q-w-l | V | TERVALIDASI |
| 153:17 | arinā | arā | r-ʾ-y | V | TERVALIDASI |
| 153:18 | l-laha | Allāh | ʾ-l-h | PN | DRAF |
| 153:19 | jahratan | jahr | j-h-r | N | TERVALIDASI |
| 153:20 | fa-akhadhathumu | akhadha | ʾ-kh-dh | V | TERVALIDASI |
| 153:21 | l-ṣāʿiqatu | ṣāʿiqa | ṣ-ʿ-q | N | TERVALIDASI |
| 153:22 | biẓul'mihim | ẓulm | ẓ-l-m | N | TERVALIDASI |
| 153:23 | thumma | — | — | CONJ | fungsi |
| 153:24 | ittakhadhū | ittakhadha | ʾ-kh-dh | V | TERVALIDASI |
| 153:25 | l-ʿij'la | ʿijl | ʿ-j-l | N | TERVALIDASI |
| 153:26 | min | — | — | P | fungsi |
| 153:27 | baʿdi | baʿd | b-ʿ-d | N | TERVALIDASI |
| 153:28 | mā | — | — | REL | fungsi |
| 153:29 | jāathumu | jāʾa | j-y-ʾ | V | TERVALIDASI |
| 153:30 | l-bayinātu | bayyina | b-y-n | N | TERVALIDASI |
| 153:31 | faʿafawnā | ʿafā | ʿ-f-w | V | TERVALIDASI |
| 153:32 | ʿan | — | — | P | fungsi |
| 153:33 | dhālika | — | — | DEM | fungsi |
| 153:34 | waātaynā | ātā | ʾ-t-y | V | TERVALIDASI |
| 153:35 | mūsā | — | — | PN | fungsi |
| 153:36 | sul'ṭānan | sulṭān | s-l-ṭ | N | TERVALIDASI |
| 153:37 | mubīnan | mubīn | b-y-n | ADJ | TERVALIDASI |
| 154:1 | warafaʿnā | rafaʿa | r-f-ʿ | V | TERVALIDASI |
| 154:2 | fawqahumu | fawq | f-w-q | LOC | TERVALIDASI |
| 154:3 | l-ṭūra | ṭūr | ṭ-w-r | N | TERVALIDASI |
| 154:4 | bimīthāqihim | mīthāq | w-th-q | N | TERVALIDASI |
| 154:5 | waqul'nā | qāla | q-w-l | V | TERVALIDASI |
| 154:6 | lahumu | — | — | P | fungsi |
| 154:7 | ud'khulū | dakhala | d-kh-l | V | TERVALIDASI |
| 154:8 | l-bāba | bāb | b-w-b | N | TERVALIDASI |
| 154:9 | sujjadan | sājid | s-j-d | N | TERVALIDASI |
| 154:10 | waqul'nā | qāla | q-w-l | V | TERVALIDASI |
| 154:11 | lahum | — | — | P | fungsi |
| 154:12 | lā | — | — | PRO | fungsi |
| 154:13 | taʿdū | ʿadā | ʿ-d-w | V | TERVALIDASI |
| 154:14 | fī | — | — | P | fungsi |
| 154:15 | l-sabti | sabt | s-b-t | N | TERVALIDASI |
| 154:16 | wa-akhadhnā | akhadha | ʾ-kh-dh | V | TERVALIDASI |
| 154:17 | min'hum | — | — | P | fungsi |
| 154:18 | mīthāqan | mīthāq | w-th-q | N | TERVALIDASI |
| 154:19 | ghalīẓan | ghalīẓ | gh-l-ẓ | ADJ | TERVALIDASI |
| 155:1 | fabimā | — | — | CONJ | fungsi |
| 155:2 | naqḍihim | naqḍ | n-q-ḍ | N | TERVALIDASI |
| 155:3 | mīthāqahum | mīthāq | w-th-q | N | TERVALIDASI |
| 155:4 | wakuf'rihim | kufr | k-f-r | N | TERVALIDASI |
| 155:5 | biāyāti | āyah | ʾ-y-y | N | TERVALIDASI |
| 155:6 | l-lahi | Allāh | ʾ-l-h | PN | DRAF |
| 155:7 | waqatlihimu | qatl | q-t-l | N | TERVALIDASI |
| 155:8 | l-anbiyāa | nabī | n-b-ʾ | N | TERVALIDASI |
| 155:9 | bighayri | ghayr | gh-y-r | N | TERVALIDASI |
| 155:10 | ḥaqqin | ḥaqq | ḥ-q-q | N | TERVALIDASI |
| 155:11 | waqawlihim | qawl | q-w-l | N | TERVALIDASI |
| 155:12 | qulūbunā | qalb | q-l-b | N | TERVALIDASI |
| 155:13 | ghul'fun | aghlaf | gh-l-f | N | TERVALIDASI |
| 155:14 | bal | — | — | RET | fungsi |
| 155:15 | ṭabaʿa | ṭabaʿa | ṭ-b-ʿ | V | TERVALIDASI |
| 155:16 | l-lahu | Allāh | ʾ-l-h | PN | DRAF |
| 155:17 | ʿalayhā | — | — | P | fungsi |
| 155:18 | bikuf'rihim | kufr | k-f-r | N | TERVALIDASI |
| 155:19 | falā | — | — | REM | fungsi |
| 155:20 | yu'minūna | ʾāmana | ʾ-m-n | V | TERVALIDASI |
| 155:21 | illā | — | — | RES | fungsi |
| 155:22 | qalīlan | qalīl | q-l-l | N | TERVALIDASI |

Tabel JSON lengkap: `morph-table-4-151-155.json` (103 baris); baris mentah: `morph-rows-4-151-155.json`.

## §5 Perbandingan tafsir

### §5.1 Hamka (Tafsir Al-Azhar, hamka02.txt; len raw 2.399.280, len norm 2.341.705 — TIDAK berubah)

Konvensi batas D-7165 dipakai untuk semua batas (tag_end+1). Artefak 1-kar tetap ada (iris NORM 1 kar lebih panjang daripada norm(iris RAW) pada kelima segmen — perbedaan spasi awal, seperti rentang lalu). Ekor = matn ayat berikut + tag "(pangkal ayat N+1)." — matn ayat berikut BUKAN bagian tafsir segmennya. Pengecualian: segmen 153 memakai jangkar "(ayat 156)." (lihat D-7278).

**Segmen 151 (tafsir ayat 153)** — RAW (2168183, 2172006) / NORM (2115673, 2119411); proper RAW 3.700 / NORM 3.615 kar; ekor 93 RAW / 92 norm; header 30: "Surat An-Nisa' (Ayat 153) 1505". Footer "1506 Tafsir Al-Azhar (Juzu' 6)" ada di dalam proper (tidak dikurangkan, mengikuti preseden). (D-7273)

Isi (ringkasan kata sendiri): Yahudi Madinah meminta kitab diturunkan dari langit. Riwayat Ibnu Jarir dari Muhammad bin Ka'ab al-Qurazhy: beberapa orang Yahudi datang kepada Rasulullah dan berkata Musa membawa Luh (batu bertulis) dari Allah, maka Muhammad pun hendaknya membawa luh semacam itu supaya mereka percaya. Permintaan yang lebih besar pernah mereka ajukan kepada Musa — melihat Allah terang-terangan — lalu disambar petir (penjelasannya sudah ada di al-Baqarah). Kemudian mereka menyembah Ijil — emas dari perhiasan perempuan yang ditempa Samiri menjadi anak sapi — sesudah keterangan-keterangan datang berulang kali dari Musa dan Harun. Kesalahan besar itu dimaafkan Tuhan, tetapi maaf itu wajib ditebus dengan hukuman: yang bersalah diperintah bertobat dengan membunuh diri, Samiri dibuang, Ijil dicencang hancur dan dibuang ke laut — semua atas perintah Musa yang diberi kekuasaan nyata. Watak Yahudi: amat keras memegang adat keturunan, tidak suka bercampur kawin dengan darah golongan lain; rasa istimewa itu melekat sampai zaman sekarang, dan karena itu mereka kerapkali dipandang hina oleh golongan lain, terutama di Eropa, yang puncaknya tercapai di zaman Hitler.

**Segmen 152 (tafsir ayat 154)** — RAW (2172006, 2173682) / NORM (2119411, 2121058); proper RAW 1.546 / NORM 1.517 kar; ekor 130 RAW / 129 norm; header 0. (D-7274)

Isi: gunung benar-benar diangkat oleh malaikat sehingga menaungi seluruh kepala mereka, lalu mereka diancam gunung itu akan dihimpitkan kalau tidak mau tunduk (tafsirnya sudah diketahui dari al-Baqarah ayat 63 dan 93). Tafsir lain: gunung yang tinggi senantiasa mengancam kehidupan mereka sebab sewaktu-waktu bisa meletus — dikuatkan oleh ayat 170 dari Surat al-A'raf (diduga salah, lihat D-7280). Masuklah pintu kota dengan hati khusyuk, jangan menyombong — kota itu menurut setengah keterangan adalah Baitulmaqdis, kata yang lain Ariha (Yericho); mana yang benar Allah sajalah yang tahu, sebab di dalam al-Qur'an pun tidak ditentukan nama kota itu. Jangan melanggar hari Sabtu — mereka langgar karena ikan banyak di hari itu. Janji-janji dan perintah-perintah itu dibuka kembali satu demi satu sebagai pengingat atas hal-hal yang sudah diterangkan di al-Baqarah dan tempat lain.

**Segmen 153 (tafsir ayat 155)** — RAW (2173682, 2175533) / NORM (2121058, 2122873); proper RAW 1.701 / NORM 1.666 kar; ekor 116 RAW / 114 norm; header 34: "Surat An-Nisa' (Ayat 154-157) 1507". (D-7275)

Isi: meskipun mereka berjanji teguh dan setia, tidak satu pun janji mereka pegang; mereka membunuh nabi-nabi dengan tidak benar — sampai konon berpuluh nabi, puncaknya Zakaria dan Yahya, dua beranak — padahal nabi-nabi itu tidak bersalah sehingga patut dihukum bunuh di hadapan mahkamah; itu semata-mata dari kekufuran Bani Israil. Hati mereka tertutup bukan karena penuh pengajaran baik, melainkan dicap/disegel Allah lantaran kufur, hingga pengajaran baik tidak mau masuk lagi; hanya sedikit yang percaya. Laknat itu berlanjut pada keturunan mereka: ada yang diusir dari Madinah (Bani Nadhir), ada yang dihukum mati karena khianat kepada janji (Bani Quraizhah), sisanya disapu bersih dari Khaibar.

**Segmen 154 (tafsir ayat 156)** — RAW (2175533, 2176886) / NORM (2122873, 2124203); proper RAW 1.251 / NORM 1.228 kar; ekor 102 RAW / 101 norm; header 0. Sub-judul di dalam segmen (bukan header halaman): "Nabi Isa Tidak Mati Disalib" sebelum ekor matn 157. (D-7276)

Isi: mereka tidak mau percaya Maryam mengandung Isa Almasih sebagai kehendak langsung Allah untuk memperlihatkan Maha Kuasa-Nya, karena Isa lahir tanpa perantaraan bapak. Mereka menimpakan tuduhan amat hina kepada Maryam — dalam setengah riwayat, Maryam disebut telah seketiduran dengan tunangannya Yusuf Tukang Kayu (Yusuf an-Najjar) sebelum berkawin; itulah Isa. Itu dusta yang sangat hina: Maryam gadis suci yang diakui Yahudi sezamannya sebagai perawan suci bersih dan shalih sejak kecil; mustahil seorang Rasul besar dilahirkan dalam keadaan hina lalu diutus membawa seruan-seruan suci.

**Segmen 155 (tafsir ayat 157)** — RAW (2176886, 2183478) / NORM (2124203, 2130666); proper RAW 6.494 / NORM 6.364 kar; ekor 64 RAW / 64 norm; header 34: "Surat An-Nisa' (Ayat 157-158) 1509". Footer "1508 Tafsir Al-Azhar (Juzu' 6)" ada di dalam proper (tidak dikurangkan). (D-7277)

Isi: Yahudi membangga bahwa mereka telah membunuh Isa anak Maryam, "Rasul Allah" yang diutus mengembalikan mereka kepada Taurat yang sejati — Isa sendiri dilahirkan Maryam keturunan Bani Israil. Bukan saja Isa, Zakaria dan Yahya pun mereka fitnahkan kepada Romawi hingga terbunuh. Kata "Rasul Allah" dalam ayat ini bukanlah rentetan kata Yahudi, melainkan Tuhan menunjukkan kejahatan mereka: mereka bangga merasa telah membunuh seorang Utusan Allah. Kebanggaan palsu itu dibantah Allah: padahal mereka tidak membunuhnya dan tidak menyalibnya, tetapi disamarkan bagi mereka (*syubbiha*) — diadakan orang lain yang disangka Isa. Penjelasan *syak*, *zhan*, dan *waham* menurut Ilmu Manthig (logika) vs pemakaian bahasa Arab: yang mereka miliki hanya sangka-sangka. Salah satu penyebab sangka itu: keterangan dari penulis-penulis kitab yang mereka namai Injil — Markus, Matius, Lukas, Yahya — yang tidak seorang pun hadir saat kejadian; Injil ditulis lama sesudah Isa meninggalkan dunia dari berita-berita yang didengar orang lain. Injil-injil itu sendiri mengakui murid-murid pun syak terhadap beliau (Matius 26:31; Markus 14:27–31; Lukas 22:31–38; Yahya 13:36–38). Yudas Iscariot menyerahkan Isa dengan ciuman sebagai alamat bagi tentara yang tidak tahu pasti mana Isa. Riwayat-riwayat tentang siapa yang disalib: Ibnu Jarir — rupa Isa disamakan kepada Yahuda (Yudas) sendiri; Sa'id bin Jubair dari Ibnu Abbas — seorang murid muda bersedia menggantikan tempat Isa; riwayat lain — 12 murid ditakdirkan menyerupai Isa belaka. Riwayat-riwayat ini diterima sahabat dan penafsir sesudahnya dari ahlul-kitab yang masuk Islam, di antaranya Wahab bin Munabbih.

**Total Hamka proper: RAW 14.692 / NORM 14.390 kar; halaman ≈1505–1509.** Matn ayat berikut dimulai RAW: 154 di 2171913 ("Dan Kami angkatkan ke atas mereka gunung…"); 155 di 2173552 ("Maka (telah Kami kutuk mereka) lantaran mereka memungkiri janji…"); 156 di 2175417 ("Dan lantaran kekufuran mereka…"); 157 di 2176784 ("Dan kata-kata mereka: Sesungguhnya kami telah membunuh Almasih…"); 158 di 2183414 ("Bahkan dia telah diangkat Allah kepadaNya."). Tag: "(pangkal ayat 154)" 2171987, "(pangkal ayat 155)" 2173663, "(pangkal ayat 157)" 2176867, "(pangkal ayat 158)" 2183459; **"(pangkal ayat 156)" 0× di wilayah rentang** (lihat D-7278); "(ayat 156)." 2175521 (satu-satunya di seluruh berkas). "(ujung ayat 153)" 2170743, "(ujung ayat 154)" 2173310, "(ujung ayat 155)" 2174737, "(ujung ayat 157)" 2181480; **"(ujung ayat 156)" 0× di wilayah rentang** (D-7279); "(ujung ayat 158)" 0×.

**Hitungan kata Hamka:** 'malaikat' 0/1/0/0/0 (segmen 152: "sebuah gunung diangkat oleh malaikat" — generik, bukan E8); 'Jibril' 0; 'membaca' 1 (segmen 155, generik — "setelah membaca keterangan-keterangan dari penulis-penulis kitab yang mereka namai Injil"); 'dibaca' 0; 'qiraat' 0; 'nasakh' 0; '177 ayat' 0 di rentang (1× di seluruh berkas, di muqaddimah surah).

**Rujukan bernomor Hamka: 7** — al-Baqarah ayat 63 dan 93 (2:63, 2:93 — BENAR, keduanya tentang gunung diangkat); ayat 170 Surat al-A'raf (7:170 — DIDUGA SALAH, lihat D-7280); 4 sitasi Injil di segmen 155 (Matius 26:31; Markus 14:27–31; Lukas 22:31–38; Yahya 13:36–38 — dicatat apa adanya, tidak diverifikasi ke teks Injil). Sebutan Ibnu Jarir, Muhammad bin Ka'ab al-Qurazhy, Samiri, Sa'id bin Jubair, Ibnu Abbas, Wahab bin Munabbih tidak bernomor. (D-7280)

### §5.2 Mishbah (mishbah2.txt) — TERPOTONG di tengah AYAT 153 (D-5330)

**AYAT 153 (TERPOTONG)** — blok RAW (1381588, 1385717) — ujung berkas; norm 4.028 kar = kepala garbled 195 + terjemahan 468 + komentar 3.365. Header halaman dikurangkan 42 kar ("Kelompok XVIII ayat 153 Surah an-Nisa' (4)", rel 1415–1457) → **proper 3.791** (terjemahan 468 + komentar 3.323). **Blok ini TERPOTONG di tengah kalimat** ("…tetapi dalam arti") — bukan blok utuh; Mishbah 154–155 TIDAK ADA di sumber lokal. (D-7281–D-7282)

Terjemahan (rel 195–663, 468 kar; "Abi" = OCR untuk "Ahli", "Misa"/"Masa" = OCR untuk "Musa"): "“Abi al-Kitab meminta kepadamu agar engkau menurunkan kepada mereka sebuah kitab dari langit. Maka sesungguhnya mereka telah meminta kepada Misa yang lebih besar dari itu. Mereka berkata, “Perlihatkanlah Allah kepada kami dengan nyata.” Maka mereka disambar petir karena kegaliman mereka, lalu mereka menyembah anak sapi sesudah datang kepada mereka bukti-bukti yang nyata, lalu Kami maafkan dari yang demikian. Dan telah Kami berikan kepada Masa kekuasaan yang nyata."

Isi (yang tersedia sebelum berkas berakhir): sesudah Allah menjelaskan apa yang menanti kedua kelompok pada dua ayat terdahulu, ayat ini kembali menguraikan keburukan kelompok yang bermaksud memisahkan Allah dan Rasul-Nya — Ahl al-Kitab (Yahudi) meminta kepada Muhammad agar bermohon kepada Allah menurunkan kitab khusus bagi mereka, kalau perlu dengan menyebut nama mereka (demikian tulis al-Biqa'i), sebuah kitab dari langit yang dibawa para malaikat dan mereka ikut menyaksikannya. Jangan bersedih atau jengkel: mereka telah meminta kepada Musa yang lebih besar dan lebih buruk — melihat Allah dengan mata kepala. Permintaan itu melampaui batas kezaliman dan pertanda kekufuran yang amat jelas; mereka disambar petir, tetapi tetap melampaui batas lalu menyembah anak sapi sesudah bayyinat tentang keesaan Allah. Musa diberi kekuasaan nyata menghadapi para pembangkang — demikian pula Muhammad akan diberi kekuasaan nyata menghadapi Yahudi yang sikapnya terhadap beliau serupa dengan sikap leluhur mereka terhadap Musa. Permintaan itu salah satu bentuk pengingkaran: mereka tidak punya dalih lain menolak isi al-Qur'an, padahal jauh sebelum turunnya ayat ini — pada periode Mekah — al-Qur'an telah berkali-kali menantang siapa pun yang ragu untuk menyusun walau satu surah semacamnya. Seharusnya Yahudi dan Nasrani — yang disifati ayat ini sebagai Ahl al-Kitab — mempercayai al-Qur'an terlebih dahulu dibanding masyarakat Arab, sebab mereka sudah memiliki kitab dan pengalaman mendapatkannya jauh sebelum turunnya al-Qur'an; agaknya itulah rahasia penyebutan kata Ahl al-Kitab. Kata *ṣāʿiqah*/petir, menurut ath-Thabari, dipakai al-Qur'an untuk segala sesuatu yang mengerikan sehingga mengakibatkan bencana bagi yang melihat atau mendengarnya; Ar-Raghib al-Ashfahani merinci maknanya dalam tiga hal: kematian, siksa, dan api. Firman-Nya "Dan telah Kami berikan kepada Musa kekuasaan yang nyata" dipahami sementara ulama bukan dalam arti kekuasaan menjatuhkan sanksi, sebagaimana diisyaratkan di atas, tetapi dalam arti — [TEKS TERPOTONG DI SINI; berkas berakhir].

**Kelompok dan folio:** kepala blok berbunyi "KELOMPOK XVII (AYAT 153 - 170)" sedangkan header halaman DI DALAM komentar berbunyi **"Kelompok XVIII ayat 153"** (rel 1415) — bukti baru yang menguatkan bacaan kerja XVIII (D-7226); pdftotext baris 24538 juga berbunyi "Kelompok XVIII ayat 153". Di dalam teks, tepat sebelum header itu, terdapat angka **"642"** — cocok dengan seri marginal (ff + 8) untuk AYAT 153. Bacaan kerja tetap **XVIII, status DRAF** menunggu verifikasi cetak (D-7283).

**Folio (rantai ff, DRAF; konflik D-6200 tidak disentuh):** AYAT 153 → **ff 634** (tag pdftotext 'A Y A T 153' baris 24506, ff-sebelum 654); header Kelompok XVIII baris 24538 ff 636. Seri jangkar (+5): 639. Seri marginal (ff+8): 642 — terkonfirmasi oleh angka "642" di dalam teks Mishbah itu sendiri. Baris pdftotext dihitung dengan split('\n'), bukan splitlines(), karena \x0c. (D-7284)

**Hitungan kata Mishbah (blok 153 terpotong):** 'malaikat' 1 ("sebuah kitab dari langit yang dibawa oleh para malaikat" — generik, bukan E8); 'Jibril' 0; 'membaca' 0; 'dibaca' 0.

### §5.3 Tahlili (Kemenag, surahquran) — panjang dan isi

| Ayat | kar | kata | Isi (ringkasan kata sendiri) |
|---|---|---|---|
| 151 | 1.409 | 197 | **TEKS GABUNG 150–151 — identik verbatim dengan Tahlili 150 di dossier lalu** (lihat D-7287). Isinya: Yahudi dan Nasrani yang beriman kepada Allah dan sebagian rasul; Yahudi hanya Musa, Nasrani hanya Musa dan Isa, menolak Muhammad; seandainya sungguh beriman kepada Musa/Isa tentulah beriman pula kepada Muhammad, sebab kedatangannya disebut dalam Taurat dan Injil; bukti kenabian Muhammad sempurna (ummi, masyarakat jahiliah, Al-Qur'an yang sempurna); kedua golongan itu dinyatakan kafir dan disediakan siksaan yang menghinakan. |
| 152 | 748 | 100 | Iman kepada Allah dan rasul-rasul-Nya tanpa membeda-bedakan, terutama kepada Nabi terakhir Muhammad saw; Allah mengutus beberapa rasul sejak dahulu dengan petunjuk yang benar dan menutup rangkaian rasul dengan Muhammad yang membawa Al-Qur'an sebagai peraturan agama terakhir yang harus ditaati seluruh umat manusia; yang percaya kepada kerasulannya disediakan pahala besar sesuai iman disertai amal saleh; Allah Maha Pengampun terhadap kesalahan orang yang benar-benar beriman dan Maha Penyayang dengan memberi petunjuk ke jalan lurus melalui rasul-rasul-Nya. |
| 153 | 2.636 | 361 | Riwayat Ibnu Jarir dan Ibnu Juraij: Yahudi berkata kepada Nabi Muhammad, "Kami tidak akan membenarkan ajakanmu kecuali jika kamu membawakan kitab dari Allah kepada Fulan bahwa engkau utusan Allah" — menyebut nama-nama orang dan pendeta Yahudi tertentu; semata-mata untuk membangkang. Mereka meminta kitab dari langit yang menyebutkan Muhammad adalah rasul Allah; Allah menyuruh Nabi bersabar, jangan kaget, sebab mereka pernah meminta kepada Musa yang lebih besar — melihat Allah dengan nyata — yang menunjukkan kebodohan (menyangka Allah bertubuh yang dapat dilihat) dan tabiat mengingkari mukjizat serta tidak membedakan mukjizat nabi dengan keanehan tukang sihir. Permintaan itu tidak patut dilayani sebab mereka tetap tidak akan percaya — dikutip QS. al-An'am/6:7 dengan teks Arabnya ("wa-law nazzalnā ʿalayka kitāban fī qirṭāsin fa-lamasūhu bi-aydīhim la-qāla alladhīna kafarū in hādhā illā siḥrun mubīn"). Mereka yang ingin melihat Allah disambar petir sampai mati, kemudian dihidupkan kembali. Lalu mereka membuat berhala anak sapi yang disembah bersama-sama, padahal sudah datang bukti-bukti nyata seperti tongkat Musa yang membelah laut dan memancarkan air dari batu, serta banyak mukjizat lain yang membuktikan keesaan Allah. Allah masih memberi ampun ketika mereka bertobat sungguh-sungguh, lalu memberi Musa kekuasaan untuk mendudukkan dan mengembalikan mereka ke jalan benar. |
| 154 | 1.781 | 243 | Yahudi mengingkari perjanjian dengan Allah untuk patuh mengamalkan Taurat, maka Allah mengangkat Gunung Sinai ke atas mereka sehingga tampak seperti awan hitam yang akan menimpa mereka; semula mereka enggan menerima perjanjian itu sepenuh hati. Allah memerintahkan mereka memasuki pintu gerbang Baitulmakdis sambil menundukkan kepala dan merendahkan diri sebagai syukur dan memohon ampunan atas kesalahan masa lampau. Lalu memerintahkan jangan melanggar peraturan hari Sabat seperti larangan menangkap ikan; mereka langgar — ramai-ramai menangkap ikan pada hari Sabat dan tidak mau masuk Baitulmakdis. Akibatnya Allah menurunkan siksaan — dikutip QS. al-Baqarah/2:65 dengan teks Arabnya ("wa-laqad ʿalimtum alladhīna ʿtadaw minkum fī al-sabti fa-qulnā lahum kūnū qiradatan khāsiʾīn"). Mereka memasang perangkap pada hari Jumat dan mengambilnya hari Minggu. Allah mengambil perjanjian dari mereka: mengamalkan Taurat sungguh-sungguh, menegakkan hukum Allah, tidak melanggar sedikit pun, tidak menyembunyikan berita kedatangan Isa dan Muhammad; bila masih melanggar, Allah akan menurunkan siksaan yang lebih hebat lagi. |
| 155 | 810 | 112 | Ayat ini menerangkan sebab-sebab turunnya laknat dan kemurkaan Allah kepada Yahudi: melanggar perjanjian yang mereka buat, menghalalkan yang haram dan mengharamkan yang halal, mengingkari ayat-ayat Allah tentang kebenaran kenabian para nabi, membunuh beberapa nabi tanpa alasan yang benar seperti Zakaria dan Yahya, dan berkata hati mereka sudah tertutup sehingga tidak menerima kebenaran. Sebenarnya bukan hanya tertutup — Allah telah mengunci mati hati mereka sebab kekafiran dan perbuatan buruk mereka; akhirnya mereka tidak termasuk orang beriman, kecuali beberapa orang saja seperti Abdullah bin Salam dan kawan-kawannya. |

**Total Tahlili: 7.384 kar / 1.013 kata** (termasuk teks gabung 151 yang identik dengan 150; tanpa teks gabung itu: 5.975 kar / 816 kata). Karakter Arab di Tahlili: 151: 0, 152: 0, 153: 128 (kutipan Arab 6:7), 154: 103 (kutipan Arab 2:65), 155: 0. (D-7286–D-7287)

### §5.4 Wajiz (Kemenag) — panjang dan isi

| Ayat | kar | kata | Isi (ringkasan kata sendiri) |
|---|---|---|---|
| 151 | 723 | 94 | **TEKS GABUNG 150–151 — identik verbatim dengan Wajiz 150 di dossier lalu** (lihat D-7287). Isinya sama dengan Wajiz 150: orang-orang yang ingkar dan membeda-bedakan (Yahudi dan Nasrani) yang berkata beriman kepada Musa atau Isa tetapi ingkar kepada Muhammad, bermaksud mengambil jalan tengah — merekalah orang-orang kafir yang sebenarnya; disediakan azab yang menghinakan sesuai perbuatan mereka. |
| 152 | 398 | 52 | Orang-orang yang beriman dengan sesungguhnya kepada Allah dan rasul-rasul-Nya dan tidak membeda-bedakan seorang pun di antara mereka, kelak Allah memberikan pahala yang besar sesuai amalnya; Allah Maha Pengampun terhadap dosa-dosa hamba-Nya, lagi Maha Penyayang dengan mencurahkan rahmat yang tidak terkira kepada orang-orang beriman. |
| 153 | 1.052 | 140 | Ahli Kitab (Yahudi) meminta kepada Nabi Muhammad agar menurunkan kitab dari langit yang diturunkan khusus kepada mereka; jangan sedih dan jengkel karena permintaan itu — bukan puncak keburukan mereka; mereka pernah meminta kepada Musa yang lebih besar keburukannya: "Perlihatkan Allah kepada kami secara nyata sehingga kami dapat melihat-Nya dengan mata kepala" — maka mereka disambar petir sebagai peringatan Allah karena kezaliman mereka. Mereka tidak berhenti berbuat aniaya dan melampaui batas: menyembah anak sapi sesudah melihat bukti-bukti nyata berupa keterangan dan mukjizat para rasul; namun demikian Kami maafkan mereka dan telah Kami berikan kepada Musa kekuasaan yang nyata untuk menghadapi sikap dan perbuatan Yahudi itu. |
| 154 | 639 | 92 | Kami angkat gunung Sinai sehingga tampak seperti awan di atas kepala mereka untuk menguatkan agar mereka menepati perjanjian; Kami perintahkan mereka memasuki pintu gerbang Baitulmakdis sambil bersujud, dan jangan melanggar peraturan hari Sabat — menjadikan hari Sabat untuk beribadah dan tidak memancing pada hari itu; tetapi mereka mengabaikan perintah itu. Kami telah mengambil perjanjian yang kukuh: mereka akan menaati hukum Allah dalam Taurat. |
| 155 | 815 | 113 | Kami hukum mereka karena melanggar perjanjian — mengabaikan perintah Allah dalam Taurat — dan karena kekafiran terhadap keterangan-keterangan Allah yang disampaikan para utusan, serta karena membunuh nabi-nabi tanpa hak (Zakaria, Yahya, dan lain-lain); dan karena mereka mengatakan "Hati kami tertutup" — maksudnya hati mereka ditutup Allah sehingga merasa tidak berdosa; ucapan itu hanya dijadikan alasan; sebenarnya Allah telah mengunci hati mereka karena kekafiran mereka, karena itu hanya sebagian kecil yang beriman kepada Allah dan para rasul-Nya tanpa membedakan rasul yang satu dengan lainnya. |

**Total Wajiz: 3.627 kar / 491 kata** (termasuk teks gabung 151 yang identik dengan 150; tanpa teks gabung itu: 2.904 kar / 397 kata). (D-7286–D-7287)

### §5.5 Jalalayn — panjang dan isi

| Ayat | kar | kata | Isi (ringkasan kata sendiri) |
|---|---|---|---|
| 151 | 220 | 32 | Merekalah orang-orang yang kafir sebenar-benarnya — *ḥaqqan* adalah mashdar yang memperkuat isi kalimat sebelumnya; dan telah Kami sediakan bagi orang-orang yang kafir itu siksaan yang menghinakan, artinya azab neraka. |
| 152 | 364 | 59 | Orang-orang yang beriman kepada Allah dan para rasul-Nya — artinya semua mereka — dan tidak membeda-bedakan seorang pun di antara mereka, kelak Allah akan memberikan kepada mereka — dengan memakai nun atau ya — pahala mereka, artinya pahala amal perbuatan mereka; dan Allah Maha Pengampun bagi kekasih-kekasih-Nya, lagi Maha Penyayang kepada ahli taat-Nya. |
| 153 | 1.071 | 164 | Ahli Kitab meminta kepadamu, hai Muhammad — maksudnya Yahudi — agar kamu menurunkan kepada mereka kitab dari langit, sekaligus seperti pernah diturunkan-Nya kepada Musa, guna mempersulit permintaan itu; dan sekiranya menurut kamu itu berat — maka sesungguhnya mereka telah pernah meminta — maksudnya nenek moyang mereka — kepada Musa yang lebih besar dari itu: "Perlihatkanlah Allah kepada kami dengan jelas" atau nyata. Maka mereka disambar petir, artinya maut sebagai hukuman bagi mereka disebabkan keaniayaan mereka, yakni meminta barang yang sulit. Kemudian mereka mengambil anak sapi sebagai tuhan sesudah datang bukti-bukti yang nyata, artinya mukjizat-mukjizat atas kekuasaan Allah; maka Kami maafkan mereka dari hal yang demikian dan tidak Kami basmi mereka secara tuntas; dan telah Kami berikan kepada Musa kekuasaan yang nyata, artinya keunggulan yang menakjubkan bagi mereka hingga sewaktu disuruh membunuh diri guna bertobat mereka pun menurutinya dengan patuh. |
| 154 | 739 | 114 | Dan Kami angkat ke atas kepada mereka Thur, nama sebuah bukit, disebabkan perjanjian dengan mereka — maksudnya hendak mengadakan perjanjian agar mereka takut dan bersedia menerimanya; dan kata Kami kepada mereka sementara bukit itu dinaungkan kepada mereka: "Masukilah pintu gerbang itu" — maksudnya pintu gerbang kampung atau negeri — "sambil bersujud" yang menunjukkan ketundukkan; dan Kami wahyukan kepada mereka: "Janganlah kamu melanggar perintah" — menurut suatu qiraat dibaca *taʿaddū* dengan diidgamkan ta aslinya pada dal yang menjadi *taʿtaduu*, artinya melanggar perintah — "pada hari Sabtu" dengan menangkap ikan padanya; dan Kami telah menerima perjanjian erat dari mereka mengenai hal itu tetapi mereka melanggarnya. |
| 155 | 667 | 101 | Maka disebabkan mereka melanggar — *mā* merupakan tambahan; *bā* sababiyah berkaitan dengan yang dibuang, maksudnya: Kami kutuk mereka disebabkan mereka melanggar perjanjian mereka dan karena kekafiran mereka terhadap ayat-ayat Allah dan pembunuhan yang mereka lakukan kepada nabi-nabi tanpa alasan yang benar dan kata mereka kepada Nabi saw: "Hati kami tertutup" — tak dapat mendengar apa yang kamu katakan; bahkan Allah telah mengunci hati mereka itu disebabkan kekafiran mereka hingga tak dapat mendengarkan nasihat dan pelajaran; oleh karena itu mereka tidak beriman kecuali sebagian kecil dari mereka seperti Abdullah bin Salam dan kawan-kawannya. |

**Total Jalalayn: 3.061 kar / 470 kata.** (D-7286)

### §5.6 Mokhtasar — panjang dan isi

| Ayat | kar | kata | Isi (ringkasan kata sendiri) |
|---|---|---|---|
| 151 | 412 | 61 | Orang-orang yang memilih jalan semacam itu adalah orang-orang kafir sejati; sebab orang yang ingkar kepada para rasul atau sebagian rasul dianggap telah ingkar kepada Allah dan para rasul-Nya; dan untuk orang-orang kafir itu Kami telah menyiapkan azab yang menghinakan mereka kelak di hari Kiamat sebagai hukuman atas kesombongan mereka yang menolak beriman kepada Allah dan para rasul-Nya. |
| 152 | 506 | 68 | Dan orang-orang yang percaya kepada Allah dan mengesakan-Nya, tidak menyekutukan-Nya dengan siapa pun, serta percaya kepada semua rasul-Nya, tidak membeda-bedakan antara rasul yang satu dengan lainnya — tidak seperti yang dilakukan orang-orang kafir — mereka itu akan mendapatkan ganjaran yang sangat besar sebagai balasan atas keimanan dan amal saleh mereka yang muncul dari keimanan tersebut; sesungguhnya Allah Maha Pengampun bagi hamba-hamba-Nya yang meminta ampun, lagi Maha Penyayang kepada mereka. |
| 153 | 857 | 119 | Yahudi meminta kepadamu — wahai Rasul — agar kamu menurunkan kepada mereka sebuah kitab suci sekaligus seperti yang terjadi pada Musa, sebagai tanda kebenaranmu; tetapi jangan menganggap itu masalah besar — para pendahulu mereka pernah meminta kepada Musa sesuatu yang lebih besar: agar ia memperlihatkan wujud Allah secara nyata di hadapan mereka; kemudian mereka semua disambar petir sebagai hukuman; lalu Allah menghidupkan mereka kembali; lantas mereka menyembah patung anak sapi selain Allah, sesudah menerima bukti-bukti yang jelas-jelas menunjukkan keesaan dan ketunggalan Allah dalam sifat rububiyyah dan uluhiyyah-Nya; lalu Kami maafkan kesalahan mereka dan Kami berikan kepada Musa sebuah dalil yang nyata bagi kaumnya. |
| 154 | 739 | 106 | Dan Kami pernah mengangkat gunung Tursina ke atas kepala mereka dalam rangka mengambil janji yang kuat atas mereka untuk menakut-nakuti mereka, supaya mereka mau melaksanakan isi perjanjian tersebut; dan setelah gunung itu terangkat, Kami berfirman: "Masuklah kalian ke pintu Baitulmakdis sambil bersujud dengan cara membungkukkan kepala" — kemudian mereka masuk sambil merayap dengan pantat mereka; dan Kami berfirman: "Janganlah kalian melampaui batas dengan berburu ikan pada hari Sabtu" — tetapi mereka tetap saja melampaui batas dan berburu ikan; dan Kami pun mengambil janji yang sangat kuat dari mereka terkait hal itu — tetapi mereka kemudian melanggar perjanjian yang telah ditetapkan atas mereka. |
| 155 | 585 | 83 | Maka Kami jauhkan mereka dari rahmat Kami akibat pelanggaran mereka terhadap perjanjian, kekafiran mereka kepada ayat-ayat Allah, kelancangan mereka membunuh para nabi, dan ucapan mereka kepada Muhammad saw: "Hati kami tertutup sehingga tidak bisa memahami apa yang kamu ucapkan" — padahal masalahnya tidak seperti yang mereka ucapkan; sebenarnya Allah telah mengunci mati hati mereka sehingga tidak ada kebaikan yang bisa masuk ke dalamnya; maka mereka tidak memiliki iman kecuali hanya sedikit yang tidak ada gunanya bagi mereka. |

**Total Mokhtasar: 3.099 kar / 437 kata.** (D-7286)

### §5.7 D-1472 — Shihab vs Muntakhab (normalizer DIPERLUAS D-7237)

**D-1472 = 389/389 strong** (384 + 151, 152, 153, 154, 155). Per ayat: 151 verbatim False, strong True, 184/185 kar, 25/25 kata; 152 False/True, 283/284, 38/38; 153 False/True, 972/973, 132/132; 154 False/True, 426/427, 58/58; 155 False/True, 455/456, 63/63. "( 1)" tanpa spasi 0× di mana pun; "( 1)" ber-spasi 0× di rentang ini. (D-7290)

**Shihab total 2.320 kar / 316 kata; Muntakhab 2.325 kar / 316 kata.** Muntakhab +1 kar pada setiap ayat (titik penutup). Kelima ayat juga strong menurut normalizer LAMA (tanpa kupas koma) — tidak ada kasus koma penutup di rentang ini; perluasan D-7237 tidak mengubah hasil rentang ini, hanya diterapkan sebagai normalizer yang berlaku.

**Rasio panjang Shihab vs R33 bersih:** 184/113 = **1,6283**; 283/209 = **1,3541**; 972/477 = **2,0377**; 426/342 = **1,2456**; 455/382 = **1,1911**. Rasio 153 (2,04) wajar untuk terjemahan Shihab yang diperluas dengan tafsir singkat.

### §5.8 Asbab — 2 klaim, keduanya TAHAN DRAF

**Klaim 1 — Hamka 151 (DRAF):** riwayat Ibnu Jarir dari Muhammad bin Ka'ab al-Qurazhy — beberapa orang Yahudi datang kepada Rasulullah dan berkata Musa membawa Luh (batu bertulis) dari Allah, maka Muhammad pun hendaknya membawa luh semacam itu supaya mereka percaya. Ini adalah riwayat occasion (sebab permintaan kitab dari langit di 4:153).

**Klaim 2 — Tahlili 153 (DRAF):** diriwayatkan Ibnu Jarir dan Ibnu Juraij — Yahudi berkata kepada Nabi Muhammad, "Kami tidak akan membenarkan ajakanmu kecuali jika kamu membawakan kitab dari Allah kepada Fulan bahwa engkau utusan Allah" (menyebut nama-nama orang dan pendeta Yahudi tertentu), semata-mata untuk membangkang.

Keduanya TAHAN DRAF: belum diverifikasi dari sumber asbab primer (al-Wahidi, al-Suyuti, dll.).

**Bukan klaim asbab:** Tahlili 155 "sebab-sebab turunnya laknat dan kemurkaan Allah" — kausal (alasan laknat), bukan sebab turunnya ayat; Mishbah 153 "jauh sebelum turunnya ayat ini — pada periode Mekah" — keterangan kronologis, bukan klaim asbab; Hamka 151 'diturunkan' ×1 ada di dalam matn ayat 153 ("Supaya diturunkan kepada mereka sebuah kitab dari langit"), bukan asbab; semua 'sebab' lain bersifat kausal ("Sebab itu meskipun…", "sebab tidak sesuai dengan hawanafsu mereka", "sebab Nabi Isa sendiri adalah dilahirkan…"). (D-7291)

### §5.9 Qiraat / nasakh — 1 catatan / 0

**Qiraat: 1 catatan varian (DRAF, tanpa tabel varian).** Jalalayn 154: *"menurut suatu qiraat dibaca taʿaddū dengan diidgamkan ta aslinya pada dal yang menjadi taʿtaduu"* — bacaan lain atas *taʿdū* 4:154:13 (*lā taʿdū fī al-sabti*), dengan idgham tā' asal ke dalam dāl. Dicatat sebagai lokus wajib-periksa ke sumber primer qiraat (§6 standar); tidak dibuat tabel varian. Temuan 'membaca' lainnya semuanya generik: Hamka 155 ×1 ("setelah membaca keterangan-keterangan dari penulis-penulis kitab yang mereka namai Injil"); Tahlili 151 ×1 ("tidak pandai membaca dan menulis" = ummi — teks gabung 150). **Nasakh: 0 klaim.** (D-7292)

**E8 tetap TERBUKA:** 'malaikat' 1× di Hamka 152 ("sebuah gunung diangkat oleh malaikat" — generik) + 1× di Mishbah 153 ("sebuah kitab dari langit yang dibawa oleh para malaikat" — generik); 'Jibril' 0× di seluruh rentang; tidak ada yang menyangkut ujaran malaikat 3:47. (D-7293)

## §6 Temuan (T1–T10)

**T1 — Teks gabung 150–151 (Tahlili & Wajiz).** Tahlili 151 (1.409 kar) dan Wajiz 151 (723 kar) identik verbatim dengan Tahlili/Wajiz 150 di dossier lalu. Surahquran mengelompokkan 150–151 sebagai satu unit tafsir (151 melengkapi kalimat 150). Panjang 151 BUKAN komentar independen — sudah tercatat di 150. (D-7287)

**T2 — Jalalayn 154: catatan qiraat *taʿaddū*.** Satu-satunya catatan varian bacaan dalam rentang ini: *taʿdū* (4:154:13) dibaca *taʿaddū* dengan idgham tā' asal ke dalam dāl. DRAF, tanpa tabel varian (§5.9). (D-7292)

**T3 — Akar baru ṭ-b-ʿ (155:15).** Satu akar baru dalam rentang ini (0-hit eksak `| akar |` di 841 berkas .md). Total akar lab 645 → **646** (636 TERVALIDASI, 10 DRAF). (D-7266)

**T4 — Saksi ẓarf baru 152.** *bayna* 4:152:7 (LOC, b-y-n). Bebas berikutnya **153**. (D-7268)

**T5 — Tatweel Tanzil hanya 2, QC 15.** Tanzil hanya di 153:1 (*yasaluka*) dan 155:5 (*biāyāti*) — keduanya pada hamzah sesudah alif. QC v4 (AlQuranCloud uthmani) membawa 15 tatweel (151: kata 1, 3, 6; 152: kata 10; 153: kata 1, 3, 7, 21, 30, 36; 154: kata 4, 18; 155: kata 3, kata 5 ×2). Kata-per-kata 5/5 sesudah strip tatweel; strict 0/5. (D-7260)

**T6 — "Kelompok XVIII ayat 153" tertulis di dalam teks Mishbah.** Header "Kelompok XVIII ayat 153" muncul DI DALAM komentar mishbah2.txt (rel 1415), tepat setelah angka "642" yang cocok dengan seri marginal (ff 634 + 8). Bukti baru yang menguatkan bacaan kerja XVIII (D-7226); status tetap DRAF menunggu verifikasi cetak. (D-7283)

**T7 — "(pangkal ayat 156)" HILANG dari wilayah QS 4 Hamka; jangkar pengganti "(ayat 156).".** Tag "(pangkal ayat 156)" 0× di wilayah rentang (satu-satunya kemunculan di seluruh hamka02.txt adalah di QS 3:156); begitu pula "(ujung ayat 156)" 0× di wilayah rentang. Batas segmen 153/154 dipatok dari "(ayat 156)." (satu-satunya di seluruh berkas, RAW 2175521, tag_end+1 = 2175533) — konvensi D-7165. (D-7278–D-7279)

**T8 — Hamka al-A'raf 170 diduga salah (untuk 171).** Segmen 152: "dikuatkan oleh ayat 170 dari Surat al-A'raf" — tetapi 7:170 tentang berpegang teguh kepada Kitab dan shalat, BUKAN tentang gunung; ayat gunung adalah 7:171 (*wa-idh nataqnā al-jabal fawqahum…*). Diduga salah cetak/OCR (170 → 171), perlu verifikasi cetak — pola yang sama dengan D-13/D-14. (D-7280)

**T9 — R33 155 berakhir koma, pra-2019 berakhir titik.** R33 4:155 berakhir "," (kalimat bersambung ke 156), pra-2019 berakhir "." (D-7258). Ini sekaligus menegaskan putusan D-7237: koma penutup adalah tanda baca penerus kalimat, bukan konten.

**T10 — Mishbah 154–176 TIDAK ADA di sumber lokal.** mishbah2.txt dan pdftotext keduanya berakhir di tengah AYAT 153. Rentang 4:156–160 tidak akan memiliki Mishbah lokal sama sekali (D-5330). Dampak: F-334 tidak dapat diukur untuk 154–155 (D-7285), dan §5.2 rentang berikutnya tidak memiliki Mishbah. (D-7282)

## §7 Qurano ringkas vs Wajiz

Rasio difflib (autojunk=False): 151: 0,9579; 152: 0,9714; 153: 0,9541; 154: 0,9290; 155: 0,9735. Panjang ringkas vs Wajiz: 725 vs 723; 399 vs 398; 1.055 vs 1.052; 638 vs 639; 815 vs 815. Perbedaan hanya tanda baca/spasi. **Qurano ringkas = Wajiz** — sama seperti rentang-rentang sebelumnya. (Rasio 151 = 0,9579 identik dengan 150 — pasangan teks yang sama, unit gabung 150–151.) (D-7288)

## §8 Paralelisme (D-1503) — TIDAK BERUBAH

**D-1503 tetap: strip-rub 98 grup / 773 pasang; keep-rub 97 grup / 772 pasang.** Kelima ayat membentuk grup ukuran 1 (tidak ada paralel ayat penuh dalam rentang ini).

**Frasa unik per ayat (2-kata / 3-kata):** 151: 2 / 4; 152: 7 / 10; 153: 18 / 31; 154: 12 / 15; 155: 7 / 13. **Total 46 frasa 2-kata + 73 frasa 3-kata = 119 frasa unik.** Frasa 4+ kata maksimal adalah ayat itu sendiri (151: 8 kata; 152: 17; 153: 37; 154: 19; 155: 22).

**Tautan antar-ayat (T1–T5 §6):**
- 151 ↔ 5:44 "humu l-kāfirūna" (2 ayat); 151 ↔ 4:37 "wa-aʿtadnā lil'kāfirīna ʿadhāban" (3 kata, 2 ayat); "lil'kāfirīna ʿadhāban muhīnan" (3 ayat: 4:37, 4:102, 4:151).
- 152 ↔ 4:150 "yufarriqū bayna" (hanya 2 ayat); "wa-alladhīna āmanū bil-lahi" (2 ayat: 4:152, 57:19); "bayna aḥadin min'hum" (3 ayat: 2:136, 3:84, 4:152); "bil-lahi warusulihi" (6 ayat).
- 153 ↔ 2:55 "l-laha jahratan" (2); 153 ↔ 51:44 "fa-akhadhathumu l-ṣāʿiqatu" (2); 153 ↔ 7:152 "ittakhadhū l-ʿijla" (2); 153 ↔ 17:2 "waātaynā mūsā" (2); 153 ↔ 9:64 "an tunazzila ʿalayhim" (2); "sulṭānan mubīnan" (3 ayat: 4:91, 4:144, 4:153); "jāathumu l-bayinātu" (3 ayat: 2:213, 2:253, 4:153).
- 154 ↔ 2:58 / 7:161 "l-bāba sujjadan" (3); 154 ↔ 2:65 / 7:163 "fī l-sabti" (3); 154 ↔ 33:7 "wa-akhadhnā min'hum mīthāqan ghalīẓan" (2); "mīthāqan ghalīẓan" (3 ayat: 4:21, 4:154, 33:7).
- 155 ↔ 5:13 "fabimā naqḍihim mīthāqahum" (2); 155 ↔ 3:181 "waqatlihimu l-anbiyāa bighayri" (2); 155 ↔ 2:88 "qulūbunā ghulfun bal" (2); 155 ↔ 4:46 "bikuf'rihim falā yu'minūna illā qalīlan" (2); "ṭabaʿa l-lahu" (3 ayat: 4:155, 16:108, 47:16).

Frasa umum (bukan temuan): "ulāika humu" 20 ayat; "wa-alladhīna āmanū" 35; "wakāna l-lahu" 40; "illā qalīlan" 23; "biāyāti l-lahi" 23; "min baʿdi" 84.

## §9 Penutup

Rentang 4:151–155 selesai penuh: 103 token (8/17/37/19/22), 1.001 karakter Arab, 1 akar baru (ṭ-b-ʿ; total 646), 1 saksi ẓarf baru (152; bebas berikutnya 153), 5 lokus DRAF (semua ʾ-l-h), D-1472 = 389/389 strong, D-1503 tidak berubah (98/773, 97/772), F-334 tetap 95. Hamka: 5 segmen, proper 14.692 RAW / 14.390 NORM kar. Mishbah: hanya AYAT 153 yang tersedia — terpotong di tengah; 154–155 tidak ada di sumber lokal (D-5330). Tahlili 2 rujukan Qur'an BENAR (6:7, 2:65); Hamka 2 BENAR (2:63, 2:93) + 1 diduga salah (7:170 untuk 171) + 4 sitasi Injil belum diverifikasi. Bimas gagal ke-71, lubang 340 ayat; Bayna.co mati. E8 tetap terbuka; D-48 tetap KONFLIK.

### §9.1 Putusan koordinator yang diminta (D-7243–D-7293)

| No | Butir | Rekomendasi lab |
|---|---|---|
| D-7243–7247 | Teks Arab per ayat (SHA) | Terima |
| D-7248 | NTOK/cumulatives (3.334 token Surah 4; Juz 6 = 153; lab 12.931 + 29) | Terima |
| D-7249 | Transliterasi SKB 1987 | Terima |
| D-7250 | Waqf (6; kumulatif 937) | Terima |
| D-7251 | Codepoint (syaddah 26, dagger-alif 17, waslah 18, maddah 7, sukun 57, U+06DF 9, fathatan 13, kasratan 2, dammatan 1, U+06E2 3, U+06E6 1, U+0654 2, tatweel 2, U+0621 5) | Terima |
| D-7252 | Bimas gagal #71, lubang 340 | Catat |
| D-7253 | Bayna.co mati (404; md5 berubah lagi) | Catat |
| D-7254 | Saheeh (raw 1.236, bersih 1.178; `<sup>` 2, keduanya 155) | Terima |
| D-7255 | R33 raw 1.610 / bersih 1.523; `<sup>` 3 | Terima |
| D-7256 | Pra-2019 1.591 kar | Terima |
| D-7257 | Rasio difflib R33 vs pra-2019 (0,6452 / 0,6552 / 0,6818 / 0,6735 / 0,5825) | Terima |
| D-7258 | Tanda akhir: 155 "," (R33) vs "." (pra-2019) | Terima |
| D-7259 | §3.5 DRAF (terjemahan R33, bukan Kemenag 2019) | Terima |
| D-7260 | QC v4: kata-murni 5/5, strict 0/5, 5/5 sesudah strip tatweel | Terima |
| D-7261 | AQC: strip 06ED+06E2 5/5 | Terima |
| D-7262 | Normalisasi global U+0621→U+0654 akan merusak 5 lokus | Terima (jangan diterapkan global) |
| D-7263 | Mushaf: halaman 103 (155), rukuk 83 (153–155), hizb 11, rubʿ 41, Juz 6 | Terima |
| D-7264 | Morfologi 73 berkonten + 30 fungsi = 103 | Terima |
| D-7265 | 52 akar, 57 lema, 4 akar berlema ganda | Terima |
| D-7266 | Akar baru ṭ-b-ʿ; total akar 646 (636 TERVALIDASI, 10 DRAF) | Terima |
| D-7267 | 5 lokus DRAF (semua ʾ-l-h) | Terima |
| D-7268 | Saksi 152 = *bayna* 4:152:7; bebas berikutnya 153 | Terima |
| D-7269 | Bukan saksi: *fawqahumu* 154:2, *mūsā* 153:12/35, *fabimā* 155:1, *faqad* 153:10, *falā* 155:19, *sawfa* 152:11 | Terima |
| D-7270 | 15 lema tanpa preseden (bentuk QAC dipakai) | Terima |
| D-7271 | Kelas partikel: *faqad* REM, *falā* REM, *fabimā* CONJ; *wa-aʿtadnā* V (vs CIRC 4:113:19) | Terima / putuskan inkonsistensi CIRC vs V |
| D-7272 | Hitungan kelas (V 23, N 39, ADJ 4, PN 5, LOC 2; fungsi 30) | Terima |
| D-7273–7277 | Segmen Hamka 151–155 (koordinat RAW/NORM) | Terima |
| D-7278 | "(pangkal ayat 156)" hilang; jangkar pengganti "(ayat 156)." | Terima |
| D-7279 | "(ujung ayat 156)" 0× di wilayah rentang | Terima |
| D-7280 | Hamka: 2:63, 2:93 BENAR; 7:170 diduga salah (untuk 171); 4 sitasi Injil belum diverifikasi | Terima |
| D-7281 | Mishbah 153 terpotong, proper 3.791 | Terima |
| D-7282 | Mishbah 154–155 tidak ada (D-5330) | Catat |
| D-7283 | KELOMPOK XVIII — bukti baru di dalam komentar + "642" marginal; bacaan kerja XVIII tetap DRAF | Terima / putuskan |
| D-7284 | Folio AYAT 153: ff 634 (jangkar 639, marginal 642) | Terima |
| D-7285 | F-334 tetap 95 (observasi parsial 153 tidak dihitung; 154–155 tidak terukur) | Terima |
| D-7286 | Panjang Tahlili/Wajiz/Jalalayn/Mokhtasar | Terima |
| D-7287 | Tahlili/Wajiz 151 = teks gabung 150 (bukan komentar independen) | Terima |
| D-7288 | Qurano ringkas = Wajiz | Terima |
| D-7289 | Tahlili: 2 rujukan Qur'an BENAR (6:7, 2:65) | Terima |
| D-7290 | D-1472 = 389/389 strong (normalizer diperluas D-7237) | Terima |
| D-7291 | Asbab 2 klaim, keduanya TAHAN DRAF | Terima |
| D-7292 | Qiraat: 1 catatan (Jalalayn 154 *taʿaddū*) DRAF tanpa tabel | Terima |
| D-7293 | E8 tetap TERBUKA | Catat |

### §9.2 Pertanyaan terbuka

1. **Akar baru ṭ-b-ʿ** (155:15) — konfirmasi total akar lab 646 (636 TERVALIDASI, 10 DRAF). (D-7266)
2. **Saksi ẓarf 152** (*bayna* 4:152:7) — konfirmasi; bebas berikutnya 153. (D-7268)
3. **F-334 tetap 95** — observasi parsial 153 (0 8-gram bersama) tidak dihitung karena metode terkunci mensyaratkan blok utuh; 154–155 tidak terukur (D-5330). (D-7285)
4. **D-1472 = 389/389** di bawah normalizer diperluas D-7237 — kelima ayat strong juga di bawah normalizer lama. (D-7290)
5. **Kelas partikel & D-7211:** (a) *faqad* 153:10 → REM (QAC lokus ini menandai REM, berbeda dengan RSLT di 4:116:17, 4:119:18, 4:136:25, 4:80:4, 4:100:23) — konfirmasi bahwa kelas mengikuti tag pertama QAC per lokus; (b) *wa-aʿtadnā* 151:5 → V mengikuti preseden *wakāna* (V, 4:147:8, 4:148:11), tetapi preseden lama *wa-anzala* 4:113:19 memakai CIRC — apakah CIRC lama dibiarkan berdiri (seperti D-7211 untuk *fa-ulāika*) atau ada aturan umum untuk kata berkonten berawalan partikel? (D-7271)
6. **Lema *ghulfun* 155:13 → *aghlaf*** (jamak dari *aghlaf*) — konfirmasi; tanpa preseden di tabel lalu. (D-7270)
7. **Hamka al-A'raf 170 diduga salah (untuk 171)** — salah cetak/OCR atau memang rujukan Hamka? Perlu verifikasi cetak (pola D-13/D-14). (D-7280)
8. **Asbab 2 klaim TAHAN DRAF** (Hamka 151; Tahlili 153) — perlu verifikasi sumber asbab primer. (D-7291)
9. **Catatan qiraat Jalalayn 154 (*taʿaddū*) DRAF tanpa tabel** — konfirmasi. (D-7292)
10. **KELOMPOK XVIII vs XVII di 153** — bukti baru: header "Kelompok XVIII ayat 153" tertulis di dalam komentar Mishbah sendiri (rel 1415) dan angka "642" cocok dengan seri marginal. Kunci XVIII, atau tetap DRAF menunggu cetak? (D-7283)
11. **Rujukan: 4 BENAR / 1 diduga salah / 4 sitasi Injil belum diverifikasi** — Hamka 2:63, 2:93 BENAR; Tahlili 6:7, 2:65 BENAR (kutipan Arab terverifikasi vs Tanzil); Hamka 7:170 diduga salah; sitasi Matius 26:31, Markus 14:27–31, Lukas 22:31–38, Yahya 13:36–38 belum diverifikasi. (D-7280, D-7289)
12. **Tahlili/Wajiz 151 = teks gabung 150–151** — pencatatan panjang 151 sebagai teks gabung (bukan komentar independen) dikonfirmasi; rasio Qurano 151 = 0,9579 identik dengan 150 karena pasangan teks yang sama. (D-7287–D-7288)

### §9.3 Serah terima ke 4:156–160

- **Nomor D berikutnya: D-7294. Saksi ẓarf bebas berikutnya: 153.**
- **Hamka:** segmen 156 (tafsir ayat 158) dimulai **RAW 2183478 / NORM 2130666** (kepala: "Kalimat bal di sini, yang berarti bahkan, di sini digunaka…"). Segmen 155 berakhir RAW 2183478 (batas = "(pangkal ayat 158)." tag_end+1, konvensi D-7165).
- **Mishbah:** TIDAK ADA (mishbah2.txt berakhir di tengah AYAT 153; D-5330: Mishbah 154–176 tidak ada di sumber lokal — seluruh rentang 4:156–160 tidak memiliki Mishbah lokal).
- **Mushaf:** halaman 103, rukuk 83, hizb 11, rubʿ 41, Juz 6 berlanjut.
- **Keadaan terbuka:** Bimas gagal #71, lubang 340 ayat (3:16–200 + 4:1–155); Bayna.co mati (404); E8 TERBUKA; D-48 KONFLIK; F-334 = 95; D-1472 = 389/389; D-1503 tidak berubah (98/773, 97/772); celah primer Mishbah QS 4:142–147 (folio 618–625) + 154–176.

### §9.4 Koreksi / klarifikasi atas dossier lalu

**Klarifikasi (bukan koreksi nilai):** §9.3 dossier 4:146–150 menyatakan "AYAT 154–156 TIDAK punya tag di mishbah2.txt — blok 153 mencakup 153–170, seperti blok gabung 150–151; posisi 154 harus dicari lewat isi". Sekarang diketahui berkas **berakhir di tengah AYAT 153** — 154 bukan sekadar tidak bertag, melainkan **tidak ada sama sekali** di sumber lokal (D-5330, sudah terkunci di dossier 4:11–15). Pernyataan lama tetap benar untuk rentang 146–150 (saat itu blok 153 belum diperiksa sampai ujung berkas), tetapi untuk rentang berikutnya yang berlaku adalah: tidak ada Mishbah 154–176 di sumber lokal.

**Nilai serah terima lain dari dossier lalu terverifikasi benar:** Mishbah AYAT 153 dibuka mentah 1381588, folio ff 634 (jangkar 639, marginal 642), tag pdftotext 'A Y A T 153' baris 24506, header 'Kelompok XVIII ayat 153' baris 24538 (ff 636) — semua terkonfirmasi saat penulisan dossier ini. Hamka segmen 151 dimulai RAW 2168183 / NORM 2115673 — terkonfirmasi.
