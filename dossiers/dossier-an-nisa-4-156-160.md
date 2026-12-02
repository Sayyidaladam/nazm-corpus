# Dossier QS 4 An-Nisa' 4:156–160

**Rentang:** 4:156–160 (5 ayat) · **Juz:** 6 · **Surah:** An-Nisa' (4)
**Tanggal kerja:** 2 Desember 2026 · **Status:** SELESAI (dossier) — crosscheck BELUM DIKIRIM

## §1 Pendahuluan

Rentang ini melanjutkan daftar kejahatan Bani Israil dari 4:155: ayat 156 (kekufuran mereka dan tuduhan dusta besar terhadap Maryam — berzina), 157 (klaim bangga mereka telah membunuh al-Masih Isa putra Maryam, Rasul Allah — padahal tidak membunuh dan tidak menyalibnya, tetapi diserupakan bagi mereka; yang berselisih tentang itu hanya mengikuti persangkaan), 158 (Allah mengangkat Isa kepada-Nya; Allah Maha Perkasa lagi Maha Bijaksana), 159 (tidak seorang pun Ahli Kitab melainkan akan beriman kepadanya sebelum matinya; di hari Kiamat Isa menjadi saksi atas mereka), 160 (karena kezaliman Yahudi, Kami haramkan atas mereka makanan-makanan baik yang dahulu dihalalkan, dan karena mereka banyak menghalangi manusia dari jalan Allah). **Rentang ini adalah rentang pertama yang sepenuhnya tanpa Mishbah**: `mishbah2.txt` BERAKHIR di tengah AYAT 153 (D-5330) — tidak ada satu pun blok Mishbah untuk 156–160 di sumber lokal. F-334 karena itu **tidak terukur** untuk rentang ini — **F-334 tetap 95, BUKAN +0**. Hamka + Tahlili + Wajiz + Jalalayn + Mokhtasar dikerjakan penuh. Segmen Hamka 157 (tafsir ayat 159) adalah segmen yang sangat panjang untuk satu ayat: 111.411 kar RAW / 108.302 kar NORM, membentang 19 halaman (1511–1549) — sebuah esai perbandingan Injil–Qur'an tentang salib, termasuk ekskursus panjang tentang naskah-naskah Gua Qumran.

**Ringkasan angka rentang ini:**

| Ukuran | Nilai |
|---|---|
| Token (NTOK) | 6 / 34 / 8 / 14 / 14 = **76** |
| Karakter Arab (Tanzil) | 63 / 277 / 66 / 125 / 128 = **659** |
| Akar berbeda | 36 (36 lema; 0 akar berlema ganda) |
| Akar BARU | **1** (sh-k-k) |
| Total akar lab | **647** (637 TERVALIDASI, 10 DRAF) — naik 1 |
| Lokus DRAF | **5** (ʾ-l-h ×4, y-q-n ×1) |
| Saksi ẓarf BARU | **TIDAK ADA**; bebas berikutnya tetap **153** |
| Waqf | 5 (ۚ ×4, ۖ ×1); kumulatif total **942**; Surah 4 s.d. 4:160 = **236** |
| Mushaf | halaman **103**, rukuk **83**, hizb **11**, rubʿ **41**, juz **6** (kelima ayat; tanpa halaman/rukuk baru) |
| F-334 | **95** (tetap; TIDAK TERUKUR untuk rentang ini — bukan +0) |
| D-1472 | **394/394** strong (389 + 5; normalizer diperluas D-7237 diterapkan) |
| D-1503 | **tidak berubah** (98/773, 97/772) |
| Bimas | **gagal ke-72**; lubang **345 ayat** (3:16–200 + 4:1–160) |
| Bayna.co | MATI (404; md5 BERBEDA lagi) |
| Nomor D | **D-7294–D-7343** (50 butir); berikutnya **D-7344** |

## §2 Metode

Sama seperti rentang lalu (dossier 4:151–155), dengan penekanan:

- **Teks Arab HANYA dari** `hidden_files/tanzil/quran-uthmani-txt2.txt`, diverifikasi SHA-256 byte-per-byte per ayat; salinan warisan tidak dipercaya, tidak ada transkripsi tangan. Berkas Tanzil SHA-256: `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (COCOK).
- **NTOK** dihitung sendiri dari Tanzil dan disilang QC v4 SEBELUM fetch QAC. QAC Leeds `wordmorphology.jsp` per lokus (76/76, bad = []), mentah disimpan di `qac-4-156-160/`, diparse ke `morph-rows-4-156-160.json`.
- **Terjemahan:** Kemenag 2019 + Saheeh International. Bimas dibaca langsung dan bukti gagalnya disimpan (403 terus). Quran.com resource 33 (R33) adalah redaksi ketiga, bukan Bimas 2019 — §3.5 diberi label DRAF. Transliterasi SKB 1987.
- **Tafsir** Hamka/Quraish Shihab/Kemenag diringkas dengan kata sendiri; uraian tafsir kosong TIDAK diisi dari tafsir lain. Status TERVALIDASI/DRAF per akar. Saksi ẓarf per-lokus (preseden B2). Asbab TAHAN DRAF bila belum terverifikasi dari sumber primer. Qiraat selain Hafs DRAF tanpa tabel varian (pola grep mencakup "membaca" selain "dibaca"). Akar baru diverifikasi 0-hit pola eksak `| akar |` atas seluruh berkas .md di hidden_files (845 berkas).
- **F-334** metode TERKUNCI (sensitif-tanda-baca, atas blok Mishbah UTUH termasuk terjemahan dan komentar — jangan hitung ulang rentang lalu). Tidak ada blok Mishbah untuk rentang ini, sehingga F-334 tidak dapat diukur; dicatat "tidak terukur", BUKAN +0. **Folio Mishbah** pakai rantai ff sebagai angka kerja DRAF; konflik D-6200 tidak dicoba diperbaiki. **Normalisasi AQC** U+0621→U+0654 hanya per-lokus, tidak pernah global (D-5839/D-6039). Prosedur strip AQC: strip U+06ED + U+06E2; difflib autojunk=False.
- **Koordinat Hamka** dilaporkan NORM + RAW; NORM = len(norm(raw[:off])) dengan norm = collapse whitespace (re.sub(r'-\s*\n\s*','',s) lalu re.sub(r'\s+',' ',s) lalu strip). Berkas `hamka02.txt` TIDAK pernah dire-OCR. Sebelum menyimpulkan batas manual/ketiadaan tag, periksa (a) varian garbled, (b) tag "(ayat NNN)" sebagai jangkar alternatif, (c) tag TERBELAH BARIS.
- **Konvensi batas Hamka D-7165 (putusan koordinator, WAJIB):** batas segmen = tag_end+1, yaitu posisi pertama SETELAH tag jangkar + titik penutupnya — BUKAN awal tag.
- **D-1472 normalizer DIPERLUAS (putusan koordinator D-7237):** kupas koma penutup (`,`) di samping `.?! " ' ’` dan spasi.
- Perintah verifikasi exit-code-safe (`grep -c ... || true`, `diff ... || true` bila perbedaan diharapkan); nilai dari hitungan/output, bukan exit code.

## §3 Teks dan terjemahan

### §3.1 Teks Arab (Tanzil) + transliterasi SKB 1987

**4:156** — NTOK 6 (6 − 0 − 0); 63 kar; SHA-256 `cc3363b7cb2a70f36d0e81381bdfd48e911e6613e0d22f672a97be6a1345d9d3`.

> وَبِكُفْرِهِمْ وَقَوْلِهِمْ عَلَىٰ مَرْيَمَ بُهْتَٰنًا عَظِيمًا

*wabikuf'rihim waqawlihim ʿalā maryama buh'tānan ʿaẓīman*

**4:157** — NTOK 34 (37 − 3 − 0); 277 kar; SHA-256 `11dd27b7b6799f160ef8f0468c78b7cc32ed45b2357d1e3fe03b2498ff1f632b`.

> وَقَوْلِهِمْ إِنَّا قَتَلْنَا ٱلْمَسِيحَ عِيسَى ٱبْنَ مَرْيَمَ رَسُولَ ٱللَّهِ وَمَا قَتَلُوهُ وَمَا صَلَبُوهُ وَلَٰكِن شُبِّهَ لَهُمْ ۚ وَإِنَّ ٱلَّذِينَ ٱخْتَلَفُوا۟ فِيهِ لَفِى شَكٍّ مِّنْهُ ۚ مَا لَهُم بِهِۦ مِنْ عِلْمٍ إِلَّا ٱتِّبَاعَ ٱلظَّنِّ ۚ وَمَا قَتَلُوهُ يَقِينًۢا

*waqawlihim innā qatalnā l-masīḥa ʿīsā ib'na maryama rasūla l-lahi wamā qatalūhu wamā ṣalabūhu walākin shubbiha lahum wa-inna alladhīna ikh'talafū fīhi lafī shakkin min'hu mā lahum bihi min ʿil'min illā ittibāʿa l-ẓani wamā qatalūhu yaqīnan*

**4:158** — NTOK 8 (9 − 1 − 0); 66 kar; SHA-256 `f77243533ad6cc9e21107b71dc7ac6dc984b418daa6613f51592187395ea3691`.

> بَل رَّفَعَهُ ٱللَّهُ إِلَيْهِ ۚ وَكَانَ ٱللَّهُ عَزِيزًا حَكِيمًا

*bal rafaʿahu l-lahu ilayhi wakāna l-lahu ʿazīzan ḥakīman*

**4:159** — NTOK 14 (15 − 1 − 0); 125 kar; SHA-256 `2d9db68af61d65281367211e233424a07dfb8f01575f65f650d936dc0107585e`.

> وَإِن مِّنْ أَهْلِ ٱلْكِتَٰبِ إِلَّا لَيُؤْمِنَنَّ بِهِۦ قَبْلَ مَوْتِهِۦ ۖ وَيَوْمَ ٱلْقِيَٰمَةِ يَكُونُ عَلَيْهِمْ شَهِيدًا

*wa-in min ahli l-kitābi illā layu'minanna bihi qabla mawtihi wayawma l-qiyāmati yakūnu ʿalayhim shahīdan*

**4:160** — NTOK 14 (14 − 0 − 0); 128 kar; SHA-256 `209b7abe3bf2ea757f24776c4242ec1728627c4e4dbc9be65b84f8ab61edc521`.

> فَبِظُلْمٍ مِّنَ ٱلَّذِينَ هَادُوا۟ حَرَّمْنَا عَلَيْهِمْ طَيِّبَٰتٍ أُحِلَّتْ لَهُمْ وَبِصَدِّهِمْ عَن سَبِيلِ ٱللَّهِ كَثِيرًا

*fabiẓul'min mina alladhīna hādū ḥarramnā ʿalayhim ṭayyibātin uḥillat lahum wabiṣaddihim ʿan sabīli l-lahi kathīran*

**Kumulatif:** Surah 4 s.d. 4:160 = **3.410 token** (3.334 + 76); Juz 6 s.d. 4:160 = **229** (153 + 76); total lab = **13.007 + 29 kata Fatihah** (12.931 + 76). Total karakter Arab rentang ini 659 kar.

**Transliterasi:** 0 divergensi vs bentuk token QAC di luar hifen/apostrof/hamzah/ā-Allāh. Koreksi terhadap keluaran mentah skrip `translit-4-156-160.py`: skrip menghasilkan `wabikufrihim` untuk 156:1 — dipakai *wabikuf'rihim*; skrip menghasilkan `buhtānan` untuk 156:5 — dipakai *buh'tānan*; skrip menghasilkan `ibna` untuk 157:6 — dipakai *ib'na*; skrip menghasilkan `llāhi` untuk 157:9 dan 160:13 — dipakai *l-lahi*; skrip menghasilkan `ikhtalafū` untuk 157:19 — dipakai *ikh'talafū*; skrip menghasilkan `minhu` untuk 157:23 — dipakai *min'hu*; skrip menghasilkan `ʿilmin` untuk 157:28 — dipakai *ʿil'min*; skrip menghasilkan `lẓanni` untuk 157:31 — dipakai *l-ẓani*; skrip menghasilkan `llāhu` untuk 158:3 dan 158:6 — dipakai *l-lahu*; skrip menghasilkan `layuʾminanna` untuk 159:6 — dipakai *layu'minanna*; skrip menghasilkan `fabiẓulmin` untuk 160:1 — dipakai *fabiẓul'min*. (D-7294–D-7300)

**Waqf rentang ini:** 5 tanda — ۚ ×4 (157:16, 157:23, 157:31, 158:4), ۖ ×1 (159:9). Kumulatif total s.d. 4:160 = **942** (ۛ 4 / ۖ 278 / ۗ 234 / ۚ 375 / ۙ 6 / ۞ 39 / ۘ 6); Surah 4 saja s.d. 4:160 = **236** (231 + 5). Tidak ada codepoint baru vs Surah 2. (D-7301)

### §3.2 Codepoint per kata (Tanzil)

| Ayat | syaddah | dagger-alif | waslah | maddah | sukun | U+06DF | fathatan | kasratan | dammatan | U+06E2 | U+06E6 | U+0654 | tatweel | U+0621 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4:156 | 0 | 2 | 0 | 0 | 6 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4:157 | 11 | 1 | 7 | 0 | 11 | 1 | 1 | 2 | 0 | 1 | 1 | 0 | 0 | 0 |
| 4:158 | 3 | 0 | 2 | 0 | 1 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4:159 | 3 | 2 | 2 | 0 | 10 | 0 | 1 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| 4:160 | 7 | 1 | 2 | 0 | 7 | 1 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | **24** | **6** | **13** | **0** | **35** | **2** | **7** | **4** | **0** | **1** | **3** | **0** | **0** | **0** |

Rincian per kata (lokus QAC) — 4:156: kata 1 sukun×2; 2 sukun×2; 3 dagger-alif×1; 4 sukun×1; 5 dagger-alif×1 sukun×1 fathatan×1; 6 fathatan×1. — 4:157: kata 1 sukun×2; 2 syaddah×1; 3 sukun×1; 4 waslah×1 sukun×1; 6 waslah×1 sukun×1; 7 sukun×1; 9 syaddah×1 waslah×1; 14 dagger-alif×1; 15 syaddah×1; 16 sukun×1; 17 syaddah×1; 18 syaddah×1 waslah×1; 19 waslah×1 sukun×1 U+06DF×1; 22 syaddah×1 kasratan×1; 23 syaddah×1 sukun×1; 26 U+06E6×1; 27 sukun×1; 28 sukun×1 kasratan×1; 29 syaddah×1; 30 syaddah×1 waslah×1; 31 syaddah×2 waslah×1; 34 fathatan×1 U+06E2×1. — 4:158: kata 2 syaddah×1; 3 syaddah×1 waslah×1; 4 sukun×1; 6 syaddah×1 waslah×1; 7 fathatan×1; 8 fathatan×1. — 4:159: kata 2 syaddah×1 sukun×1; 3 sukun×1; 4 dagger-alif×1 waslah×1 sukun×1; 5 syaddah×1; 6 syaddah×1 sukun×1; 7 U+06E6×1; 8 sukun×1; 9 sukun×1 U+06E6×1; 10 sukun×1; 11 dagger-alif×1 waslah×1 sukun×1; 13 sukun×2; 14 fathatan×1. — 4:160: kata 1 sukun×1 kasratan×1; 2 syaddah×1; 3 syaddah×1 waslah×1; 4 U+06DF×1; 5 syaddah×1 sukun×1; 6 sukun×2; 7 syaddah×1 dagger-alif×1 kasratan×1; 8 syaddah×1 sukun×1; 9 sukun×1; 10 syaddah×1 sukun×1; 13 syaddah×1 waslah×1; 14 fathatan×1. (D-7302)

Catatan: rentang ini tidak memiliki maddah, dammatan, U+0654, tatweel, maupun U+0621 sama sekali di Tanzil — dan tidak ada satu pun U+0621 di rentang ini sehingga ilustrasi D-5839/D-6039 vakum (lihat D-7313).

### §3.3 Bimas (Kemenag 2019) — GAGAL ke-72

Bimas **gagal ke-72**. API masih 403 (34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — identik dengan rentang-rentang lalu); shell situs/api-v1 4.999 byte (md5 `1caa43f0912bba57f94bc772dec7c13a` — identik). Bukti disimpan: `bimas-4-156-webapi-verses.json`, `bimas-4-156-webapi-quran.json`, `bimas-4-156-attempt.json`, `bimas-site-4-attempt-156-160.html` (catatan: fetch menimpa berkas bersama `bimas-quran-4-151-attempt.json`; isinya sama: shell 4.999 byte). **Lubang kini 345 ayat** (3:16–200 + 4:1–160; 340 + 5). Terjemahan Kemenag 2019 untuk rentang ini tetap TIDAK dapat dibaca dari sumber primernya; §3.5 memakai R33 sebagai redaksi ketiga dan diberi label DRAF. (D-7303)

Bayna.co **MATI**: 404, 5.419 byte, md5 `03e1f73ba37f723747b03f3407cf36b2` — BERBEDA lagi dari rentang lalu (`c5f029581765c1a7a99448a51ef4e53b` pada 4:151–155). Bukti: `bayna-4-156-160.html`. (D-7304)

### §3.4 Saheeh International (Quran.com API v4, translation 20)

Mentah **992 kar** (115 / 403 / 81 / 216 / 177); bersih sesudah strip `<sup>` **905 kar** (86 / 374 / 81 / 187 / 177). `<sup>` 3 (156 foot_note 196158; 157 foot_note 196159; 159 foot_note 196160).

**4:156** (86 kar): "And [We cursed them] for their disbelief and their saying against Mary a great slander"

**4:157** (374 kar): "And [for] their saying, "Indeed, we have killed the Messiah, Jesus the son of Mary, the messenger of Allāh." And they did not kill him, nor did they crucify him; but [another] was made to resemble him to them. And indeed, those who differ over it are in doubt about it. They have no knowledge of it except the following of assumption. And they did not kill him, for certain."

**4:158** (81 kar): "Rather, Allāh raised him to Himself. And ever is Allāh Exalted in Might and Wise."

**4:159** (187 kar): "And there is none from the People of the Scripture but that he will surely believe in him [i.e., Jesus] before his death. And on the Day of Resurrection he will be against them a witness."

**4:160** (177 kar): "For wrongdoing on the part of the Jews, We made unlawful for them [certain] good foods which had been lawful to them, and for their averting from the way of Allāh many [people],"

Catatan: Saheeh 156 memakai sisipan "[We cursed them]" (dengan sup foot_note) — predikat yang dihilangkan dari matn Arab (elipsis *fa-bi-mā…* tanpa jawab yang dinyatakan) — dicatat apa adanya, bukan kesalahan (sama seperti Saheeh 155). Saheeh 160 berakhir koma ("many [people],") — kalimat bersambung ke 161. (D-7305)

### §3.5 Kemenag 2019 vs pra-2019 — DRAF

**§3.5 ini DRAF.** Bimas gagal (lihat §3.3), sehingga terjemahan Kemenag 2019 TIDAK dapat dibaca dari sumber primernya. Yang dibandingkan di sini adalah Quran.com resource 33 (R33, redaksi ketiga) dengan terjemahan pra-2019 (AlQuranCloud `id.indonesian`). R33 BUKAN Bimas 2019.

**R33:** mentah **1.154 kar** (114 / 551 / 111 / 192 / 186); bersih sesudah strip `<sup>` **1.067 kar** (114 / 522 / 82 / 163 / 186). `<sup>` 3 (157 foot_note 135194; 158 foot_note 135195; 159 foot_note 135196).

**Pra-2019:** **1.134 kar** (108 / 544 / 115 / 164 / 203).

**Rasio difflib** R33 vs pra-2019 (kata-per-kata, autojunk=False): **0,5000 / 0,6197 / 0,4000 / 0,5098 / 0,5098**.

**Teks R33 (bersih):**

**4:156** (114 kar): "dan (Kami hukum juga) karena kekafiran mereka (terhadap Isa), dan tuduhan mereka yang sangat keji terhadap Maryam,"

**4:157** (522 kar): "dan (Kami hukum juga) karena ucapan mereka, "Sesungguhnya kami telah membunuh Al-Masih, Isa putra Maryam, Rasul Allah, padahal mereka tidak membunuhnya dan tidak (pula) menyalibnya, tetapi (yang mereka bunuh adalah) orang yang diserupakan dengan Isa. Sesungguhnya mereka yang berselisih pendapat tentang (pembunuhan) Isa, selalu dalam keragu-raguan tentang siapa yang dibunuh. Mereka benar-benar tidak tahu (siapa sebenarnya yang dibunuh), melainkan mengikuti persangkaan belaka, jadi mereka tidak yakin telah membunuhnya,"

**4:158** (82 kar): "tetapi Allah telah mengangkat Isa kehadirat-Nya. Allah Mahaperkasa, Mahabijaksana."

**4:159** (163 kar): "Tidak ada seorang pun di antara Ahli Kitab yang tidak beriman kepadanya (Isa) menjelang kematiannya. Dan pada hari Kiamat dia (Isa) akan menjadi saksi atas mereka."

**4:160** (186 kar): "Karena kezaliman orang-orang Yahudi, Kami haramkan bagi mereka makanan yang baik-baik yang (dahulu) pernah dihalalkan; dan karena mereka sering menghalangi (orang lain) dari jalan Allah,"

**Teks pra-2019:**

**4:156** (108 kar): "Dan karena kekafiran mereka (terhadap Isa) dan tuduhan mereka terhadap Maryam dengan kedustaan besar (zina),"

**4:157** (544 kar): "dan karena ucapan mereka: "Sesungguhnya kami telah membunuh Al Masih, Isa putra Maryam, Rasul Allah", padahal mereka tidak membunuhnya dan tidak (pula) menyalibnya, tetapi (yang mereka bunuh ialah) orang yang diserupakan dengan Isa bagi mereka. Sesungguhnya orang-orang yang berselisih paham tentang (pembunuhan) Isa, benar-benar dalam keragu-raguan tentang yang dibunuh itu. Mereka tidak mempunyai keyakinan tentang siapa yang dibunuh itu, kecuali mengikuti persangkaan belaka, mereka tidak (pula) yakin bahwa yang mereka bunuh itu adalah Isa."

**4:158** (115 kar): "Tetapi (yang sebenarnya), Allah telah mengangkat Isa kepada-Nya. Dan adalah Allah Maha Perkasa lagi Maha Bijaksana."

**4:159** (164 kar): "Tidak ada seorangpun dari Ahli Kitab, kecuali akan beriman kepadanya (Isa) sebelum kematiannya. Dan di hari kiamat nanti Isa itu akan menjadi saksi terhadap mereka."

**4:160** (203 kar): "Maka disebabkan kezaliman orang-orang Yahudi, kami haramkan atas (memakan makanan) yang baik-baik (yang dahulunya) dihalalkan bagi mereka, dan karena mereka banyak menghalangi (manusia) dari jalan Allah,"

**Perbedaan pokok R33 vs pra-2019 per ayat:**

- **156:** R33 "dan (Kami hukum juga) karena kekafiran mereka (terhadap Isa), dan tuduhan mereka yang sangat keji terhadap Maryam," vs pra "Dan karena kekafiran mereka (terhadap Isa) dan tuduhan mereka terhadap Maryam dengan kedustaan besar (zina),"; R33 memakai "tuduhan … yang sangat keji", pra memakai "kedustaan besar (zina)".
- **157:** R33 "(Kami hukum juga) karena ucapan mereka" vs pra "dan karena ucapan mereka:"; R33 "(yang mereka bunuh adalah) orang yang diserupakan dengan Isa" vs pra "(yang mereka bunuh ialah) orang yang diserupakan dengan Isa bagi mereka"; R33 "selalu dalam keragu-raguan tentang siapa yang dibunuh. Mereka benar-benar tidak tahu (siapa sebenarnya yang dibunuh), melainkan mengikuti persangkaan belaka, jadi mereka tidak yakin telah membunuhnya," vs pra "benar-benar dalam keragu-raguan tentang yang dibunuh itu. Mereka tidak mempunyai keyakinan tentang siapa yang dibunuh itu, kecuali mengikuti persangkaan belaka, mereka tidak (pula) yakin bahwa yang mereka bunuh itu adalah Isa."
- **158:** R33 "tetapi Allah telah mengangkat Isa kehadirat-Nya. Allah Mahaperkasa, Mahabijaksana." vs pra "Tetapi (yang sebenarnya), Allah telah mengangkat Isa kepada-Nya. Dan adalah Allah Maha Perkasa lagi Maha Bijaksana."; R33 "kehadirat-Nya" vs pra "kepada-Nya".
- **159:** R33 "Tidak ada seorang pun di antara Ahli Kitab yang tidak beriman kepadanya (Isa) menjelang kematiannya. Dan pada hari Kiamat dia (Isa) akan menjadi saksi atas mereka." vs pra "Tidak ada seorangpun dari Ahli Kitab, kecuali akan beriman kepadanya (Isa) sebelum kematiannya. Dan di hari kiamat nanti Isa itu akan menjadi saksi terhadap mereka."; R33 "menjelang kematiannya" vs pra "sebelum kematiannya".
- **160:** R33 "Karena kezaliman orang-orang Yahudi, Kami haramkan bagi mereka makanan yang baik-baik yang (dahulu) pernah dihalalkan; dan karena mereka sering menghalangi (orang lain) dari jalan Allah," vs pra "Maka disebabkan kezaliman orang-orang Yahudi, kami haramkan atas (memakan makanan) yang baik-baik (yang dahulunya) dihalalkan bagi mereka, dan karena mereka banyak menghalangi (manusia) dari jalan Allah,".

**Tanda akhir ayat R33 vs pra-2019:** 156 "," vs "," (sama); **157 "," vs "." (BERBEDA — R33 berakhir koma, kalimat bersambung ke 158; pra-2019 berakhir titik)**; 158 "." vs "." (sama); 159 "." vs "." (sama); 160 "," vs "," (sama). (D-7306–D-7309)

**§3.5 DRAF.** Verifikasi akhir terhadap cetak Kemenag 2019 menunggu Bimas hidup kembali. (D-7310)

### §3.6 QC v4 + AQC + batas mushaf

**QC v4** (Quran.com `text_uthmani` vs Tanzil, kata-per-kata): kata murni **COCOK 5/5**; strict **1/5** (hanya 158); **5/5 sesudah strip tatweel**. Tatweel QC total **5** vs Tanzil 0 — 156 kata 5 (*buh'tānan*), 157 kata 14 (*walākin*), 159 kata 4 (*l-kitābi*), 159 kata 11 (*l-qiyāmati*), 160 kata 7 (*ṭayyibātin*). (D-7311)

**AQC** (AlQuranCloud `quran-uthmani` vs Tanzil — dipakai HANYA sebagai pembanding ortografi, bukan sumber Arab): U+06ED total **4 vs Tanzil 0**; U+06E2 **3 vs 1**; U+06E6 **3=3**; tatweel 0=0; U+0621 **0=0**; U+0654 0=0; U+06DF 2=2. **Strip-U+06ED saja 3/5** (156, 158, 159); **strip-06ED+06E2 5/5** (+tatweel 5/5). Residu pasca-strip: **kosong 5/5**. Tidak ada normalisasi per-lokus yang diperlukan. (D-7312)

**Ilustrasi D-5839/D-6039 — VAKUM di rentang ini:** tidak ada satu pun U+0621 di rentang ini pada kedua sumber (0 vs 0), sehingga normalisasi satu-arah U+0621→U+0654 secara global tidak akan merusak lokus apa pun di sini — berbeda dengan rentang 151–155 yang punya 5 lokus sepakat-U+0621 yang akan dirusak. Aturan tetap berlaku (hanya per-lokus, tidak pernah global); rentang ini sekadar tidak menyediakan ilustrasinya. (D-7313)

**Batas mushaf** (QC + AQC sepakat **5/5**): halaman **103** (kelima ayat); rukuk **83** (kelima ayat); hizb **11** (kelima ayat); rubʿ **41** (kelima ayat); juz **6** (kelima ayat). Tidak ada halaman/rukuk baru di rentang ini. (D-7314)

## §4 Morfologi (QAC Leeds, 76/76)

QAC Leeds `wordmorphology.jsp` per lokus: **76/76 diambil, bad = []**. Komposisi: **43 berkonten (38 TERVALIDASI + 5 DRAF) + 33 fungsi = 76**. Per ayat: 156 — 4 (4T+0D) + 2; 157 — 15 (13T+2D) + 19; 158 — 6 (4T+2D) + 2; 159 — 9 (9T+0D) + 5; 160 — 9 (8T+1D) + 5. **0 mismatch fungsi-vs-akar; 0 mismatch kata-vs-tokenline**. (D-7315)

**36 akar berbeda; 36 lema; 0 akar berlema ganda.** (D-7316)

**1 akar baru: sh-k-k** (157:22 *shakkin*). Semua 35 akar lainnya sudah muncul dengan pola eksak `| akar |` di 845 berkas .md di hidden_files (0-hit: hanya [sh-k-k]). **Total akar lab menjadi 647 (637 TERVALIDASI, 10 DRAF)** — naik 1 dari 646. (ṣ-l-b bukan baru: 2 hit di `dossier-an-nisa-4-21-25.md`.) (D-7317)

**Lokus DRAF (5):** 157:9 ʾ-l-h, 157:34 y-q-n, 158:3 ʾ-l-h, 158:6 ʾ-l-h, 160:13 ʾ-l-h (4 ʾ-l-h + 1 y-q-n). (D-7318)

**Saksi ẓarf baru: TIDAK ADA. Bebas berikutnya tetap 153.** (D-7319)

**Bukan saksi:** *qabla* 159:8 (T, q-b-l) — berkonten, BUKAN saksi (preseden *yawma* 4:109:12); *wayawma* 159:10 (T, y-w-m) — berkonten, BUKAN saksi (preseden *yawma* 4:109:12, 4:141:28). Tidak ada lokus LOC di rentang ini. D-1509 tidak terpicu (tidak ada *idh*). (D-7320)

**Lema tanpa preseden di tabel lalu** (dipakai bentuk QAC): *yaqīn* (157:34), *shakk* (157:22), *ṣalaba* (157:13), *shabbaha* (157:15), *ittibāʿ* (157:30), *qiyāma* (159:11). Preseden yang sudah terverifikasi: *buhtān* 4:112:12; *qatala* 4:29:17; *rasūl* 4:13:7; *ʿilm* 3:18:10; *ẓann* 3:154:20; *ikhtalafa* 3:105:5; *ṣadd* 2:217:11; *hāda* 4:46:3; *ḥarrama* 4:23:1; *qabl* (*qablu* 2:108:10, *qabli* 4:47:12); *yawm* 4:109:12, 4:141:28; *shahīd* 4:135:7 (ADJ di sana; di sini N menurut QAC); *ʿazīz* 4:56:19; *ḥakīm* 4:104:22; *kathīr* 4:1:16; *ṭayyib* 4:2:7; *ahl* 4:123:5; *kitāb* 4:103:19; *kāna* 4:1:26; *ʾāmana* 4:122:2; *mawt* 4:15:17; *sabīl* 4:15:22; *ẓulm* 4:153:22; *kufr* 4:137:12; *qawl* 4:1:5. (D-7321)

**Catatan:** q-b-l TERVALIDASI dalam praktik lab (*qablu* 2:108:10, *qabli* 4:47:12) meski standar §3 mendaftar "qablika" di antara akar diperdebatkan — lihat §9.2 butir 5. y-q-n DRAF (§11 A3 TAHAN DRAF; *yūqinūn* 2:118:24 DRAF).

**Catatan kelas partikel (D-7271):** kelas = tag pertama QAC per lokus untuk kata yang seluruhnya partikel: *wamā* REM 157:10 vs CONJ 157:12/32; *illā* EXP 157:29 vs RES 159:5; *wa-in* REM 159:1; *walākin* **SUP** 157:14 — BERBEDA dengan *walākin* REM 4:46:31; variasinya mengikuti tag pertama QAC per lokus (pola *faqad*); *innā* ACC (preseden 4:105:1); *lafī* EMPH 157:21; *wa-inna* REM 157:17. Untuk kata berkonten berawalan partikel dipakai kelas kontennya, mengikuti aturan umum D-7271 (*wakāna* → V): *wabikuf'rihim* N, *waqawlihim* N, *wakāna* V, *fabiẓul'min* N, *wabiṣaddihim* N, *layu'minanna* V. (D-7322)

**Kelas:** berkonten V 13, N 21, ADJ 3, PN 4, T 2; fungsi P 15, PN 4, ACC 1, REM 3, CONJ 2, SUP 1, REL 2, EMPH 1, NEG 1, EXP 1, RET 1, RES 1. (D-7323)

### Tabel morfologi per lokus

| Lokus | Kata | Lema | Akar | Kelas | Status |
|---|---|---|---|---|---|
| 156:1 | wabikuf'rihim | kufr | k-f-r | N | TERVALIDASI |
| 156:2 | waqawlihim | qawl | q-w-l | N | TERVALIDASI |
| 156:3 | ʿalā | — | — | P | fungsi |
| 156:4 | maryama | — | — | PN | fungsi |
| 156:5 | buh'tānan | buhtān | b-h-t | N | TERVALIDASI |
| 156:6 | ʿaẓīman | ʿaẓīm | ʿ-ẓ-m | ADJ | TERVALIDASI |
| 157:1 | waqawlihim | qawl | q-w-l | N | TERVALIDASI |
| 157:2 | innā | — | — | ACC | fungsi |
| 157:3 | qatalnā | qatala | q-t-l | V | TERVALIDASI |
| 157:4 | l-masīḥa | — | — | PN | fungsi |
| 157:5 | ʿīsā | — | — | PN | fungsi |
| 157:6 | ib'na | ibn | b-n-y | N | TERVALIDASI |
| 157:7 | maryama | — | — | PN | fungsi |
| 157:8 | rasūla | rasūl | r-s-l | N | TERVALIDASI |
| 157:9 | l-lahi | Allāh | ʾ-l-h | PN | DRAF |
| 157:10 | wamā | — | — | REM | fungsi |
| 157:11 | qatalūhu | qatala | q-t-l | V | TERVALIDASI |
| 157:12 | wamā | — | — | CONJ | fungsi |
| 157:13 | ṣalabūhu | ṣalaba | ṣ-l-b | V | TERVALIDASI |
| 157:14 | walākin | — | — | SUP | fungsi |
| 157:15 | shubbiha | shabbaha | sh-b-h | V | TERVALIDASI |
| 157:16 | lahum | — | — | P | fungsi |
| 157:17 | wa-inna | — | — | REM | fungsi |
| 157:18 | alladhīna | — | — | REL | fungsi |
| 157:19 | ikh'talafū | ikhtalafa | kh-l-f | V | TERVALIDASI |
| 157:20 | fīhi | — | — | P | fungsi |
| 157:21 | lafī | — | — | EMPH | fungsi |
| 157:22 | shakkin | shakk | sh-k-k | N | TERVALIDASI |
| 157:23 | min'hu | — | — | P | fungsi |
| 157:24 | mā | — | — | NEG | fungsi |
| 157:25 | lahum | — | — | P | fungsi |
| 157:26 | bihi | — | — | P | fungsi |
| 157:27 | min | — | — | P | fungsi |
| 157:28 | ʿil'min | ʿilm | ʿ-l-m | N | TERVALIDASI |
| 157:29 | illā | — | — | EXP | fungsi |
| 157:30 | ittibāʿa | ittibāʿ | t-b-ʿ | N | TERVALIDASI |
| 157:31 | l-ẓani | ẓann | ẓ-n-n | N | TERVALIDASI |
| 157:32 | wamā | — | — | CONJ | fungsi |
| 157:33 | qatalūhu | qatala | q-t-l | V | TERVALIDASI |
| 157:34 | yaqīnan | yaqīn | y-q-n | N | DRAF |
| 158:1 | bal | — | — | RET | fungsi |
| 158:2 | rafaʿahu | rafaʿa | r-f-ʿ | V | TERVALIDASI |
| 158:3 | l-lahu | Allāh | ʾ-l-h | PN | DRAF |
| 158:4 | ilayhi | — | — | P | fungsi |
| 158:5 | wakāna | kāna | k-w-n | V | TERVALIDASI |
| 158:6 | l-lahu | Allāh | ʾ-l-h | PN | DRAF |
| 158:7 | ʿazīzan | ʿazīz | ʿ-z-z | N | TERVALIDASI |
| 158:8 | ḥakīman | ḥakīm | ḥ-k-m | ADJ | TERVALIDASI |
| 159:1 | wa-in | — | — | REM | fungsi |
| 159:2 | min | — | — | P | fungsi |
| 159:3 | ahli | ahl | ʾ-h-l | N | TERVALIDASI |
| 159:4 | l-kitābi | kitāb | k-t-b | N | TERVALIDASI |
| 159:5 | illā | — | — | RES | fungsi |
| 159:6 | layu'minanna | ʾāmana | ʾ-m-n | V | TERVALIDASI |
| 159:7 | bihi | — | — | P | fungsi |
| 159:8 | qabla | qabl | q-b-l | T | TERVALIDASI |
| 159:9 | mawtihi | mawt | m-w-t | N | TERVALIDASI |
| 159:10 | wayawma | yawm | y-w-m | T | TERVALIDASI |
| 159:11 | l-qiyāmati | qiyāma | q-w-m | N | TERVALIDASI |
| 159:12 | yakūnu | kāna | k-w-n | V | TERVALIDASI |
| 159:13 | ʿalayhim | — | — | P | fungsi |
| 159:14 | shahīdan | shahīd | sh-h-d | N | TERVALIDASI |
| 160:1 | fabiẓul'min | ẓulm | ẓ-l-m | N | TERVALIDASI |
| 160:2 | mina | — | — | P | fungsi |
| 160:3 | alladhīna | — | — | REL | fungsi |
| 160:4 | hādū | hāda | h-w-d | V | TERVALIDASI |
| 160:5 | ḥarramnā | ḥarrama | ḥ-r-m | V | TERVALIDASI |
| 160:6 | ʿalayhim | — | — | P | fungsi |
| 160:7 | ṭayyibātin | ṭayyib | ṭ-y-b | N | TERVALIDASI |
| 160:8 | uḥillat | aḥalla | ḥ-l-l | V | TERVALIDASI |
| 160:9 | lahum | — | — | P | fungsi |
| 160:10 | wabiṣaddihim | ṣadd | ṣ-d-d | N | TERVALIDASI |
| 160:11 | ʿan | — | — | P | fungsi |
| 160:12 | sabīli | sabīl | s-b-l | N | TERVALIDASI |
| 160:13 | l-lahi | Allāh | ʾ-l-h | PN | DRAF |
| 160:14 | kathīran | kathīr | k-th-r | ADJ | TERVALIDASI |

Tabel JSON lengkap: `morph-table-4-156-160.json` (76 baris); baris mentah: `morph-rows-4-156-160.json`.

## §5 Perbandingan tafsir

### §5.1 Hamka (Tafsir Al-Azhar, hamka02.txt; len raw 2.399.280, len norm 2.341.705 — TIDAK berubah)

Konvensi batas D-7165 dipakai untuk semua batas (tag_end+1). Artefak 1-kar tetap ada (iris NORM 1 kar lebih panjang daripada norm(iris RAW) pada kelima segmen — perbedaan spasi awal, seperti rentang lalu). Ekor = matn ayat berikut + tag "(pangkal ayat N+1)." — matn ayat berikut BUKAN bagian tafsir segmennya. Pengecualian: segmen 157 dan 160 mengandung blok kutipan-maju matn (160–162, resp. 163–166) DI DALAM proper — lihat D-7330.

**Segmen 156 (tafsir ayat 158)** — RAW (2183478, 2187695) / NORM (2130666, 2134801); proper RAW 4.070 / NORM 3.988 kar; ekor 117 RAW / 116 norm; header 30: "Surat An-Nisa' (Ayat 159) 1511". Footer "1510 Tafsir Al-Azhar (Juzu' 6)" ada di dalam proper (tidak dikurangkan, mengikuti preseden). (D-7324)

Isi (ringkasan kata sendiri): *bal* di sini berarti "bahkan", dipakai sebagai bantahan terhadap persangkaan mereka yang salah, lalu memberikan kepastian bahwasanya Isa Almasih tidak mati di kayu salib — melainkan Allah telah mengangkatnya kepada-Nya. Ayat ini penguat ayat yang telah lalu (Ali Imran 3:55 — tafsirnya sudah diuraikan panjang-lebar di sana). Ibnu Abbas menafsirkan *mutawaffika* dengan "kami matikan engkau"; Ibnu Juraij dengan "kami ambil engkau"; lalu diikuti *rafi'uka* — "kami angkat engkau". Ibnu Jarir menegaskan: "Allah telah mengangkatnya ke sisi-Nya, Allah telah memenuhi kehendak-Nya dengan sempurna terhadap dirinya, Allah membersihkannya daripada kehendak buruk orang-orang yang kafir itu." Setengah penafsir memahami: seketika itu juga Nabi Isa diangkat Allah ke sisi-Nya di langit, dan sekarang dia ada di sana. Setengah lagi memahami: Allah memelihara hamba-Nya yang mulia itu sehingga badannya yang mulia tidak disentuh tangan jahat — "angkat" bukan berarti ke langit, tetapi dia jauh lebih suci daripada akan disentuh tangan orang bermaksud jahat. Penafsir yang memegang penafsiran langit beralasan dengan mi'raj: Nabi Muhammad bertemu Isa bersama anak saudara ibunya, Yahya, di langit kedua. Hamka membantah dengan *reductio*: kalau itu diambil alasan, harus diakui pula Yahya diangkat ke langit dengan roh dan badannya, bahkan segala nabi yang ditemui Nabi di langit yang tujuh — dan tidak ada seorang pun ulama ahli tafsir yang berkata demikian. Penafsiran yang lebih dekat kepada faham kita adalah dari Imam ar-Razi: "Dia telah diangkat Allah kepada-Nya" ialah ke tempat kemuliaan Allah, tempat yang pantas bagi seorang Rasul dan Nabi Allah — sesuai lanjutan ayat "Dan adalah Allah itu, Maha Gagah, lagi Maha Bijaksana": betapapun gagah serdadu yang datang menangkap dan bijaksana musuh Allah, Allah lebih gagah dan lebih bijaksana; ada saja jalan bagi Allah untuk menggagalkan rencana busuk musuh. Kemudian ada beberapa Hadis Ahaad yang mengatakan Nabi Isa akan turun kembali dari langit untuk memecahkan kayu-kayu salib yang dipuja orang Nasrani dan membunuhi babi-babi. Orang yang berpegang bahwa Isa diangkat ke tempat lain (bukan langit) terbagi dua dalam menerima hadis-hadis itu: setengah berpendapat tegas bahwa Hadis Ahaad semacam ini tidak wajib dijadikan akidah, sehingga kalau tidak dipakai atau dibekukan saja tidaklah salah — tidak keluar dari Islam orang yang tidak percaya Isa akan turun sesudah bersemayam di langit beribu-ribu tahun; setengah lagi menerima juga hadis-hadis itu, tetapi dengan pengertian lain — bahwa di akhir zaman ajaran Isa Almasih yang sejati akan tegak kembali (dia bukan Allah, bukan anak Allah, bukan Allah yang menjelma jadi manusia, bukan dia bapak dan dia anak), dan tak ada sesuatu yang dapat menghambatnya, apalagi apabila manusia sudah mau memakai akalnya.

**Segmen 157 (tafsir ayat 159)** — RAW (2187695, 2299106) / NORM (2134801, 2243830); proper RAW 110.681 / NORM 108.302 kar; ekor 160 RAW / 156 norm; header 19×30 = 570: "(Ayat 159)" 1513–1547 + "(Ayat 160) 1549". Footer "15xx Tafsir Al-Azhar (Juzu' 6)" ada di dalam proper (tidak dikurangkan, mengikuti preseden). (D-7325)

Isi (ringkasan kata sendiri): Pembuka — Ahli Kitab akan beriman sebelum mati; kesaksian Isa di hari Kiamat (penutup Surat 5, al-Maidah — tanpa nomor ayat). **"Kepercayaan Terhadap Salib"**: Yahudi memfitnah dan membunuh Zakaria, Yahya, dan Isa; Pilatus; penyelamatan Isa; bila membaca ayat ini orang Islam teringat mukjizat Ibrahim (api), Yunus (ikan paus), dan Muhammad (rumah dikepung pemuda Quraisy — analogi Nasution, 30 September 1965). **"Kepercayaan Kristen Terhadap Salib Almasih"**: salib adalah pokok pertama kepercayaan Kristen, Trinitas yang kedua; dosa waris; Kejadian 6:6 (Allah menyesal menciptakan manusia); 1 Yohanes 2:2; Lukas 24:51; Markus 16:19; kutipan Dr. J. Verkuyl (*Fragmenta Apologetika* hlm. 146), Ds. Zwemmer (*As-Sirr al-'Ajib* hlm. 40), dan doa Kongres Missi Lucknow 1911. **"Pandangan Seorang Muslim Yang Mengerti Agamanya Tentang Kepercayaan Itu"** (butir 1–3): akal; inkarnasi; penebusan yang percuma. **"IV Ajaran Islam Tentang Pembersihan Dosa"** (butir 1–2): tobat Adam — 2:37 BENAR; 7:22 DIDUGA SALAH (untuk 23, lihat D-7331); tidak ada pikulan dosa orang lain. **"V Dari Mana Kepercayaan Tebus Dosa Dengan Salib?"**: paralel pagan (Krisna, Indra, Buddha); Ebionit; Injil Barnaba; Paulus (Galatia 1:6, Korintus 11:13); kitab-kitab Sirah yang dibacakan saat Maulid (Barzanji, ad-Diba'i). **"VI Kesimpulan Tentang Kepercayaan Salib"**: sejarah gereja (Constantin, Milano 311, Theodosius, Priscillian 385, Agustinus, Gelasius 494, Luther 1517, Servetus 1553, Socinus, Unitarian); Injil-injil adalah catatan kisah hidup (sirah), bukan wahyu yang didiktekan. Bukti internal Injil: penangkapan malam hari (Yahya 18:3 dan 18:6 — lalu disebut lagi sebagai 18:16, diduga salah nomor, lihat D-7333); Yudas mirip Isa menurut George Sale; murid-murid lari (Matius 26:56, Markus 14:50); transfigurasi (Lukas 9:28–33); Matius 28:11–15 (uang suap penjaga); Matius 27:62/64; Yahya 20:1–3 (Maria Magdalena); Lukas 8:2, Markus 16:9 (tujuh syaitan); empat kisah kebangkitan yang berbeda (Matius 28 vs Markus 16 vs Lukas 24 vs Yahya 20) — selisih jumlah perempuan, satu malaikat vs seorang pemuda vs dua orang vs dua malaikat; "kesalahan hitung" Lukas; Maria Magdalena mula-mula menyangka penunggu taman (Yahya 20:13/14/19); Yahya 21:25. **"Kematian Yahuda (Yudas) Askhariyuti"**: Matius 27 (gantung diri; 30 keping perak dicampakkan ke Bait Allah; imam-imam membeli tanah tukang periuk = Tanah Darah) vs Petrus, Kisah Rasul 1:16–19 (terjerumus di tanah yang dibelinya sendiri dengan upah kejahatan; terbelah dua, terburai isi perut; Hakal Dama) — kontradiksi yang mustahil keduanya benar; Ruhul Qudus yang menurut kepercayaan Kristen memimpin penulis Injil tak mungkin memberi dua berita berbeda. **"Kesaksian Perjanjian Lama"**: Mazmur 4, 9:12–21, 20, dan 22 — dibaca Hamka sebagai doa/ucapan Yudas, bukan Yesus: Mazmur 4 (doa dikabulkan; Tuhan "mengasingkan seorang kekasih bagi diri-Nya"); Mazmur 9 (orang fasik terjerat oleh perbuatannya sendiri); Mazmur 20 (Tuhan membantu Masih-Nya; musuh rebah — Yahya 18:6); Mazmur 22 ("Ya Allahku, mengapa Engkau meninggalkan daku" — ucapan orang bersalah yang mengaku "seperti cacing" [*duudatun*, ulat hina]; tak masuk akal keluar dari mulut Almasih yang tanpa dosa). Sale: Yudas hampir serupa raut mukanya dengan Yesus (sekte Sirentis dan Karbocratis). **"Ke mana Nabi Isa sesudah itu"**: Musa (Ulangan 34:6 — kubur rahasia di Moab); persembunyian di sekitar Laut Mati/Qumran bersama pengikut setia tauhid; Mirza Ghulam Ahmad/Srinagar (Kashmir — kubur guru Yasaf) — Hamka menegaskan bahwa mengemukakan keterangan ini bukan berarti menyetujui faham Ahmadiyah. **"Naskah Dari Gua Qamran"**: 1941 (pedagang Arab Yordania, gua 9×2×3 m di Gunung Qumran, 40 tempayan, Athanasius Yashue Samuel, bahasa Ibrani); 1949 (PBB, Philippe Lippens, Yordania; Prof. Sukenik); Februari 1956 (gua ke-11); van der Ploeg; Millar Burrows (Yesaya "A", 17 penggal, 54 kolom, 16 meter); Trever, Brownlee, Albright; "anak-anak cahaya vs anak-anak kegelapan"; "Guru Benar" (*Teacher of Righteousness*); Teicher (Guru Benar = Yesus; perusak ajaran = Paulus; Ebionim); Danielou (Ebion = miskin — "Nabi Yahudi"); Dupont-Somme; Essene/Ebion. Penutup: kutip 4:157 — "Tidaklah mereka membunuhnya, dan tidaklah mereka mensalibnya, tetapi disamarkan bagi mereka." Segmen ditutup dengan blok kutipan-maju matn 160–162 (lihat D-7330) dan paragraf "Di ayat-ayat yang telah terdahulu tadi telah disebutkan beberapa sikap zalim dari orang Yahudi…".

**Segmen 158 (tafsir ayat 160)** — RAW (2299106, 2301618) / NORM (2243830, 2246290); proper RAW 2.368 / NORM 2.316 kar; ekor 114 RAW / 113 norm; header 30: "(Ayat 161) 1551". (D-7326)

Isi: banyak makanan yang baik diharamkan Allah memakannya kepada mereka, oleh kezaliman mereka juga. Kezaliman sudah terdapat sejak bermula mereka pindah dari Mesir: di Padang Tih hanya dua makanan saja yang disediakan — Manna dan Salwa; bagaimanapun enaknya, mereka masih mengeluh meminta bawang, timun, kacang, dan bawang putih (sebagaimana tersebut di Surat al-Baqarah), sehingga Musa disuruh menjawab: "Pindahlah ke salah satu kota, di sana akan kamu dapat apa yang kamu kehendaki!" Sejak masa itu nampak perbuatan zalim mereka — memungkiri janji dengan Tuhan, menyembah Ijil, membunuh nabi-nabi — sehingga bilamana bertambah kezaliman mereka, bertambah banyaklah barang yang halal dimakan diharamkan bagi mereka. "Di dalam Surat al-An'am kelak (5 : 147)" — DIDUGA SALAH (untuk 6:146, lihat D-7332): binatang-binatang ternak yang tidak boleh mereka makan, terutama yang kukunya tidak berbelah, sampai dilarang memakan lemak-lemak binatang di bahagian tertentu; dalam kitab Imamat Orang Lewi Fasal 11 terdaftar apa-apa makanan yang tidak boleh mereka makan, baik binatang darat ataupun laut; bagi orang Islam binatang laut halal dimakan, bagi Yahudi banyak yang diharamkan. Di dalam ayat ini tidak ditegaskan mana barang baik yang diharamkan sesudah halal itu — penegasan akan berjumpa kelak pada ayat-ayat lain; yang dipentingkan ialah memberitahu bahwa Tuhan pun dapat menurunkan hukuman yang tepat karena kezaliman, di dunia ini pun sebelum akhirat. Kemudian disebutkan sebab kedua hukuman itu: "Dan dari sebab mereka menghalangi dari jalan Allah sangat sekali" — mereka telah menghalangi diri mereka sendiri dari jalan Allah (tidak mau menempuh jalan itu) dan mengajak serta memberi contoh pula kepada yang lain supaya menuruti langkah mereka yang sesat; lain yang diserukan Nabi Muhammad, lain pula yang mereka perbuat untuk menghalanginya; yang mungkar mereka suruhkan dan yang ma'ruf mereka cegah — sambungan dari tingkah laku mereka kepada Nabi Musa dan nabi-nabi yang lain.

**Segmen 159 (tafsir ayat 161)** — RAW (2301618, 2307758) / NORM (2246290, 2252307); proper RAW 5.864 / NORM 5.743 kar; ekor 246 RAW / 243 norm; header 30: "(Ayat 162) 1553". (D-7327)

Isi: terkenal di atas dunia, sejak zaman dahulu sampai sekarang, bahwa di antara riba dengan Yahudi payah dipisahkan; umumnya perangai mereka bakhil, sempit, dan suka memberi hutang — berapa saja hendak berhutang, mereka sediakan mempiutangi asal diberi bunga (rente). *Saudagar dari Venesia* (Shakespeare) menggambarkan kekejaman itu: janji daging dengan syarat setetes darah pun tidak boleh keluar. Larangan itu tersebut dalam Kitab Suci mereka: Keluaran 22:25 ("Jikalau kamu memberi pinjaman uang kepada ummatku, yaitu kepada orang miskin yang ada di antara kamu, maka jangan kamu menjadi baginya sebagai penagih hutang yang keras dan jangan ambil bunga daripadanya"); Imamat Orang Lewi 25:36–37 (jangan mengambil bunga atau laba yang terlalu; jangan memberikan uang dengan makan bunga, dan makanan jangan diberikan dengan mengambil untung). "Mungkin ayat-ayat inilah ayat larangan Riba yang diturunkan Tuhan kepada mereka dengan perantaraan Nabi Musa" — 'diturunkan' di sini tentang Taurat, BUKAN asbab 4:161. Mengapa mereka seberani itu melanggar hukum Taurat mereka sendiri? Karena dalam kumpulan Taurat itu pula bertemu satu ayat dalam Kitab Ulangan Fasal 23, ayat 20: "Maka daripada orang lain bangsa boleh kamu mengambil bunga, tetapi dari saudaramu tidak boleh kamu mengambil dia" — ayat inilah pegangan orang Yahudi sedunia sampai zaman kini. Baron Rothschild memiutangi pemerintah Inggris zaman Ratu Victoria (Perdana Menterinya waktu itu seorang Yahudi pula, Disraeli) untuk membeli saham Terusan Suez, karena Khedive Ismail telah bangkrut — berkuasalah Inggris atas terusan itu sampai 75 tahun; baru tahun 1956 rakyat Mesir dapat mengusir mereka. Kekuasaan uang Yahudi merata di seluruh negara kapitalis (Wall Street); akhirnya tahun 1949 mereka dapat mendirikan Negara Israel. Hamka meragukan keaslian Ulangan 23:20 — bertentangan dengan Keluaran/Imamat dan dengan sabda nabi-nabi sesudah Musa (Mazmur Daud 15:5; Amsal Sulaiman 28:8; Hezekiel) — dan menyebutnya lagi sebagai "Kitab Ulangan Fasal 25 ; 20" — inkonsistensi internal (lihat D-7333). Ayat yang asli terbakar di zaman Nebukadnezar dan disusun kembali oleh "Izra Imam Besar" (Ezra). "Dan dari sebab mereka makan harta manusia dengan jalan salah" — asal mendapat keuntungan, mudah saja memakan rasywah (uang sogok) untuk mengalahkan orang miskin yang berperkara dengan orang kaya, atau merampas harta orang lemah dengan pengaruh dan kekuasaan. Hukuman pertama di dunia ialah kehinaan mereka — terpencar-pencar di seluruh dunia menjadi kebencian orang; "Dan telah Kami sediakan untuk orang-orang yang kafir dari mereka itu azab yang pedih" — yaitu azab akhirat kelak, sesudah azab dunia sekarang. Meskipun demikian, tidaklah semua orang Yahudi itu jahat — di kalangan mereka pun ada yang jernih fikirannya, dalam ilmunya, dan ada keinsafannya (ayat 162).

**Segmen 160 (tafsir ayat 162)** — RAW (2307758, 2312856) / NORM (2252307, 2257240); proper RAW 4.910 / NORM 4.746 kar; ekor 158 RAW / 156 norm; header 30: "(Ayat 163) 1555". (D-7328)

Isi: di kalangan Yahudi itu sendiri ada yang mendalam ilmunya, yang *raasikhun* — mereka tidak dapat dipengaruhi lagi oleh ketentuan-ketentuan pendeta mereka yang menolak kebenaran kalau tidak sesuai dengan apa yang mereka tentukan. Orang-orang berilmu itu bersama orang-orang beriman (iman sejati yang diikuti amal saleh, bebas dari taqlid dan pangkuan istiadat kolot) segera percaya kepada al-Qur'an yang diturunkan kepada Muhammad, sebagaimana mereka mempercayai Taurat yang diturunkan kepada Musa. "Dan (terutama) lagi orang-orang yang mendirikan sembahyang" — ditekankan kata "utama lagi" dalam arti *wal-muqīmīnaṣ-ṣalāh*, sebab sembahyang adalah akidah yang wajar daripada ilmu dan iman; betapapun dalamnya ilmu dan pengakuan iman, belumlah ada artinya kalau belum mendirikan sembahyang yang khusyuk — akan mengikutlah amal yang lain. "Dan orang-orang yang mengeluarkan zakat" — sebab rapatnya hubungan jiwa kepada Allah dengan khusyuk sembahyang, murahlah tangan berbuat baik, mengeluarkan zakat dan sedekah, sebagaimana dianjurkan segala Rasul sejak Musa dan Isa sampai Muhammad. "Dan orang-orang yang beriman kepada Allah dan Hari Kemudian" — diulang menekankan ini kembali, sebab keduanya tidak boleh terpisah: mudah dengan akal dan ilmu orang percaya akan adanya Allah, tetapi belum tentu langsung percaya kepada Hari Kemudian kalau iman itu belum disempurnakan dengan keterangan para Rasul. "Mereka ini, Kami akan berikan kepada mereka ganjaran yang besar." Menurut riwayat Ibnu Ishaq dan al-Bayhaqi di dalam *Ad-Dala'il* dari Ibnu Abbas, orang Yahudi yang mendapat pujian karena dalam ilmunya disertai iman ialah Abdullah bin Salam beserta temannya Usaid bin Sya'ah dan Tsa'labah bin Sya'ah — Abdullah bin Salam bekas Ahbar (pendeta) yang mengerti selok-belok Taurat dan mempercayai al-Qur'an karena kesanggupan mempertalikan intisari kedua kitab suci itu; orang seperti ini berani membebaskan diri daripada taqlid dan kebekuan berfikir. (Klaim asbab, TAHAN DRAF — lihat D-7341.) Segmen ditutup blok kutipan-maju matn 163–166, sebagiannya garbled OCR (lihat D-7330), lalu paragraf "Sudah diterangkan di ayat-ayat di atas bahwa ada orang-orang Yahudi dan Nasrani hanya mau percaya sebahagian Rasul dan tidak percaya kepada yang lain…".

**Total Hamka proper: RAW 127.893 / NORM 125.095 kar; halaman ≈1510–1555.** Matn ayat berikut dimulai RAW: 157 di 2187578 ("Dan tidak seorangpun dari ahlul-kitab…"); 158 di 2298946 ("Maka dari sebab kezaliman orang-orang Yahudi itu…"); 159 di 2301504 ("Dan dengan sebab mereka makan riba…"); 160 di 2307512 ("Akan tetapi orang-orang yang telah mendalam…"); 161 di 2312698 ("Sesungguhnya telah Kami wahyukan kepada engkau…") — masing-masing = batas segmen berikut dikurangi ekor RAW-nya. Tag: "(pangkal ayat 159)" QS4 di 2187676 (kemunculan lain 721410 wilayah QS 3); "(ujung ayat 159)" 0× bersih di seluruh berkas, 2× TERBELAH BARIS (740482 QS 3 + 2188792 QS 4); "(pangkal ayat 160)" 2299087; "(ujung ayat 160)" 2300989; "(pangkal ayat 161)" 2301599; "(ujung ayat 161)" 0× bersih di wilayah, 1× terbelah baris RAW 2307193; "(pangkal ayat 162)" 2307739; "(ujung ayat 162)" 2309968; "(pangkal ayat 163)" 2312837; "(ujung ayat 163)" 0× di wilayah (767715 QS 3, 2318306 di segmen 161). "(ayat 160)." 0× di seluruh berkas. "(ujung ayat 158)" 1× di seluruh berkas, RAW 2185962, di dalam segmen 156 (penutup kutipan matn 158: "Dan adalah Allah itu, Maha Gagah, lagi Maha Bijaksana."). (D-7329)

**Hitungan kata Hamka:** 'malaikat' 0/18/0/0/2 (segmen 157: semua generik/naratif — malaikat di kubur, malaikat menyelamatkan; segmen 160: 2× di dalam blok garbled matn 166); 'Jibril' 0; 'membaca' 0/12/0/0/0 (segmen 157, semua generik — membaca ayat/riwayat/kitab); 'dibaca' 0/2/0/0/0 (segmen 157, generik — kitab Sirah dibacakan; dibaca riwayat-riwayat Injil); 'bacaan' 0/1/0/0/0 (segmen 157, generik — bacaan al-Quran tidak berubah); 'qiraat' 0; 'nasakh' 0; '177 ayat' 0 di rentang (1× di seluruh berkas, di muqaddimah surah).

**Rujukan bernomor Hamka: 1 BENAR + 4 diduga salah (pola D-5958).** al-Baqarah 37 BENAR (2:37 "fa-talaqqā Ādamu min rabbihi kalimātin"). **al-A'raf 22 DIDUGA SALAH (untuk 23)** — kutipan "Ya Tuhan kami, kami telah menganiaya diri kami sendiri…" adalah 7:23 verbatim (*qālā rabbanā ẓalamnā anfusanā…*); 7:22 tidak mengandung *ẓalamnā* (lihat D-7331). **al-An'am (5 : 147) DIDUGA SALAH (untuk 6:146)** — surah 5 hanya 120 ayat (5:147 tidak ada); isinya (binatang berkuku tidak berbelah + lemak) adalah 6:146, sedangkan 6:147 tentang pendustaan (lihat D-7332). **Kitab Ulangan Fasal 25 ; 20 DIDUGA SALAH (untuk Fasal 23:20)** — ayat yang sama disebut sebagai "Fasal 23, ayat 20" dua kali di segmen yang sama (lihat D-7333). **Yahya/Yohannes Fasal 18:16 DIDUGA SALAH (untuk 18:6)** — peristiwa yang sama ("Akulah Dia", serdadu rebah ke tanah) dikutip di awal segmen yang sama sebagai Yahya 18:3 dan 18:6 (lihat D-7333). Sitasi Injil/Mazmur/Taurat Hamka 157–159 dicatat apa adanya, tidak diverifikasi ke teks Injil (preseden D-7280): Lukas 9:28–33, Yahya 20:13/14/19, Matius 28:11–15, 27:62/64, 26:56; Markus 14:50, 15:34, 16:9/19; Lukas 24:19/51, 23:50, 8:2; Yahya 16:33, 17:3, 18:3/6, 20:1–3/23/30; 1 Yohanes 2:2; Kejadian 6:6; Mazmur 4, 9:12/13/21, 15:5, 20:7–10, 22; Keluaran 22:25; Imamat 11, 25:36–37; Ulangan 23:20, 34:6; Kisah Rasul 1:16–19; Amsal 28:8; Galatia 1:6; Korintus 11:13. Juga "penutup Surat 5, al-Maidah" tanpa nomor ayat.

**Blok kutipan-maju (D-7330):** akhir segmen 157 mengutip blok matn 160–162 ("(160) (161) (162) Maka dari sebab kezaliman orang-orang Yahudi itu…") sebelum paragraf penutupnya; akhir segmen 160 mengutip blok matn 163–166, sebagiannya garbled OCR (~700 kar RAW sebelum header 1555 — fragmen matn 166: "diturunkan-Nya… dengan ilmu-Nya dan malaikat pun menyaksikan… cukuplah Allah menjadi saksi"). Kedua blok ini adalah bentang matn-maju, bagian dari proper, TIDAK diukur sebagai derau (preseden 4:27/4:48); derau Hamka = 0.

### §5.2 Mishbah (mishbah2.txt) — TIDAK ADA (D-5330)

**Mishbah TIDAK ADA untuk rentang ini.** `mishbah2.txt` len 1.385.717, berakhir di tengah AYAT 153. Hit substring 'AYAT 154/155/156/160/161' di mishbah2.txt semuanya wilayah QS 3 (Ali 'Imran) — mis. AYAT 154 @545745, AYAT 155 @553569, AYAT 156 @557044, AYAT 160 @583904, AYAT 161 @585809 — bukan QS 4. 'KELOMPOK XVIII' 1× (header 153). Bagian ini dicatat KOSONG/TIDAK ADA; jangan diisi dari tafsir lain. (D-7334)

**F-334: TIDAK TERUKUR untuk rentang 4:156–160 (tidak ada blok Mishbah; D-5330) — TETAP 95, BUKAN +0.** (D-7335)

### §5.3 Tahlili (Kemenag, surahquran) — panjang dan isi

| Ayat | kar | kata | Isi (ringkasan kata sendiri) |
|---|---|---|---|
| 156 | 1.920 | 284 | Sebab orang Yahudi mendapat kutukan dan kemurkaan Allah: kekafiran mereka terhadap Nabi Isa dan Nabi Muhammad, dan tuduhan mereka terhadap Maryam merupakan kedustaan besar — Maryam melakukan zina dengan seorang bernama Yusuf an-Najjār, sehingga melahirkan Isa putra Maryam. Tuduhan itu sama sekali tidak benar, sebagaimana firman Allah 3:59 ("Sesungguhnya perumpamaan [penciptaan] Isa bagi Allah, seperti [penciptaan] Adam…") — Allah kuasa menciptakan Isa dari seorang ibu tanpa ayah, dan membuktikan kekuasaan-Nya menciptakan manusia dengan empat cara: (1) Adam tanpa ayah dan ibu; (2) Hawa dari unsur yang sama dengan Adam; (3) Isa dari ibu tanpa ayah; (4) yang lain-lain melalui ayah dan ibu. Tuduhan Maryam melahirkan anak haram adalah kedustaan besar; Bibel membantah tuduhan itu — Lukas 3:23 ("menurut anggapan orang, Ia adalah Yusuf, anak Eli") dan Matius 1:18–21 (Maria bertunangan dengan Yusuf, mengandung dari Rohulkudus sebelum hidup sebagai suami isteri; Yusuf yang tulus hendak menceraikannya diam-diam, lalu malaikat Tuhan tampak dalam mimpinya). |
| 157 | 412 | 59 | Sebab-sebab orang Yahudi mendapat kutukan dan kemurkaan Allah: ucapan mereka bahwa mereka telah membunuh Almasih putra Maryam, Rasul Allah — padahal sebenarnya tidak membunuhnya dan tidak pula menyalibnya; yang disalib dan dibunuh itu ialah orang yang diserupakan dengan Isa Almasih, bernama Yudas Iskariot, salah seorang dari 12 orang muridnya. |
| 158 | 1.443 | 208 | Isa diangkat atas perintah Allah dengan badan dan rohnya, dan akan diturunkan kembali di akhir zaman sebagai pembela umat Islam dan penerus syariat Nabi Muhammad pada saat umat Islam berada dalam keadaan lemah setelah datangnya Dajjal — sesuai firman Allah 3:55 ("Wahai Isa! Aku mengambilmu dan mengangkatmu kepada-Ku, serta menyucikanmu dari orang-orang yang kafir…"). Tentang diangkatnya Nabi Isa ada perbedaan pendapat: menurut jumhur ahli tafsir, diangkat dengan jasmani dan rohaninya dalam keadaan hidup sebagai mukjizat — sejak diangkat sampai turun kembali sepenuhnya di tangan Allah; jika manusia biasa saja seperti Aṣḥabul Kahfi bisa tinggal dalam gua tanpa makan dan minum selama 309 tahun, kiranya tidak perlu dianggap aneh bagi seorang nabi untuk tinggal di langit sekian lamanya. Pendapat lain mengatakan Nabi Isa diangkat ke langit sesudah wafat lebih dahulu. |
| 159 | 2.223 | 332 | Dua tafsir "sebelum kematiannya": (a) tidak ada seorang pun Ahli Kitab, Yahudi maupun Nasrani, melainkan akan beriman kepada Nabi Isa dengan iman yang sebenarnya sebelum mereka itu mati — yaitu ketika menghadapi sakaratul maut; Yahudi akan beriman bahwa Isa itu utusan Allah dan roh yang ditiupkan kepada Maryam, Nasrani akan beriman bahwa Isa adalah hamba Allah dan kalimah-Nya, bukan Allah dan bukan anak Allah — tetapi keimanan itu tidak berguna lagi, sebab dinyatakan setelah roh sampai di tenggorokan (kutip 6:158: "Pada hari datangnya sebagian tanda-tanda Tuhanmu tidak berguna lagi iman seseorang yang belum beriman sebelum itu…"); (b) sebagian ulama menafsirkan: tidak ada seorang pun Ahli Kitab melainkan akan beriman kepada Nabi Isa sebelum Nabi Isa wafat — beliau akan diturunkan lagi ke dunia dari langit pada akhir zaman untuk memperbaiki nasib umat Islam setelah dirusak Dajjal; berdasarkan beberapa hadis sahih riwayat al-Bukhārī dan Muslim: Nabi Isa akan turun, memecahkan salib, memusnahkan babi dan segala kekejian; setelah itu dunia mengalami kesuburan, keamanan, dan kesejahteraan yang adil dan merata; ketika itu Ahli Kitab Yahudi dan Nasrani akan beriman semuanya kepada Nabi Isa sebelum wafat, dan setelah wafat beliau dimakamkan di samping makam Nabi Muhammad di Madinah. Turunnya beliau untuk menegakkan syariat Muhammad, sehingga Nabi Muhammad tetap menjadi saksi atas keimanan atau kekafiran Ahli Kitab (kutip 4:41: "Dan bagaimanakah [keadaan orang kafir nanti], jika Kami mendatangkan seorang saksi [Rasul] dari setiap umat dan Kami mendatangkan engkau [Muhammad] sebagai saksi atas mereka"). |
| 160 | 1.389 | 192 | Bilamana Yahudi berbuat dosa atau pelanggaran berat seperti penyembahan terhadap patung anak sapi, lalu mereka bertobat, maka walaupun tobatnya diterima, sebagai akibat pelanggaran itu Allah mengharamkan kepada mereka beberapa makanan yang baik yang dahulunya halal. Mereka tidak mengakui makanan-makanan baik itu diharamkan sebagai akibat dosa-dosanya, bahkan mengatakan makanan-makanan itu telah lebih dahulu diharamkan, yaitu sejak Nabi Nuh, Nabi Ibrahim, dan nabi-nabi kemudian; Allah membantah pengakuan mereka dengan firman-Nya 3:93 ("Semua makanan itu halal bagi Bani Israil, kecuali makanan yang diharamkan oleh Israil [Yakub] atas dirinya sebelum Taurat diturunkan…") dan 6:146 ("Dan kepada orang-orang Yahudi, Kami haramkan semua [hewan] yang berkuku…"). Diharamkan makanan yang baik itu kepada Bani Israil (Imamat vii.23; xi 4–6) karena mereka menghalangi manusia dari jalan Allah, menganjurkan kejahatan dan kemungkaran, melarang berbuat kebajikan, dan menyembunyikan sifat-sifat Nabi Muhammad yang terdapat dalam kitab-kitab mereka. |

**Total Tahlili: 7.387 kar / 1.075 kata.** Karakter Arab di Tahlili: 156: 95 (kutipan 3:59), 157: 0, 158: 100 (kutipan 3:55), 159: 183 (kutipan 6:158 dan 4:41), 160: 179 (kutipan 3:93 dan 6:146) — **total 557 kar**. (D-7336)

### §5.4 Wajiz (Kemenag) — panjang dan isi

| Ayat | kar | kata | Isi (ringkasan kata sendiri) |
|---|---|---|---|
| 156 | 269 | 38 | Kami hukum juga mereka karena kekafiran mereka terhadap Isa — mereka tidak percaya bahwa Isa adalah utusan Allah — dan tuduhan mereka yang sangat keji yang mengandung kedustaan besar terhadap Maryam, yaitu menuduhnya berzina padahal telah dibuktikan kesuciannya. |
| 157 | 959 | 126 | **TEKS GABUNG 157–158 — identik verbatim dengan Wajiz 158** (lihat D-7337). Isinya: Kami hukum juga mereka karena ucapan mereka, "Sesungguhnya kami telah membunuh Al-Masih, Isa putra Maryam," yang mereka ejek dengan menamainya Rasul Allah padahal mereka tidak beriman kepadanya. Mereka mengatakan telah membunuhnya, padahal mereka tidak membunuhnya dan tidak pula menyalibnya, tetapi diserupakan bagi mereka orang yang dibunuh itu dengan Nabi Isa. Sesungguhnya mereka yang berselisih pendapat tentangnya, yakni tentang Nabi Isa, benar-benar dalam keragu-raguan tentang hal itu, yakni pembunuhan itu. Mereka tidak mempunyai sedikit pun pengetahuan menyangkut hal itu dan apa yang mereka katakan kecuali mengikuti persangkaan belaka, dan mereka tidak membunuhnya dengan yakin. Tetapi Allah telah mengangkatnya, Isa, kepada-Nya, yakni mengangkatnya ke tempat yang aman sehingga tidak dapat disentuh oleh musuh-musuhnya. Dan Allah Maha Perkasa, mengalahkan musuh-musuhnya, Maha Bijaksana dalam segala perbuatan-Nya. |
| 158 | 959 | 126 | **TEKS GABUNG 157–158 — identik verbatim dengan Wajiz 157** (lihat D-7337). Isi sama dengan 157 (di atas). |
| 159 | 437 | 65 | Tidak ada seorang pun di antara Ahli Kitab, baik Yahudi maupun Nasrani, yang tidak beriman kepadanya, yakni kepada Nabi Isa bahwa beliau adalah utusan Allah, sebelum kematiannya, yakni sebelum kematian dari Ahli Kitab itu. Dan pada hari Kiamat, dia, Nabi Isa, akan menjadi saksi terhadap mereka bahwa beliau adalah utusan Allah, dan tidak pernah menyampaikan kepada umatnya selain apa yang diperintahkan Allah agar disampaikan kepadanya. |
| 160 | 443 | 59 | Maka disebabkan karena kezaliman orang-orang Yahudi, sebagaimana diterangkan dalam ayat sebelum ini, Kami haramkan kepada mereka makanan yang baik-baik yang dahulu, sebelum mereka berbuat kedurhakaan itu, pernah dihalalkan — antara lain semua binatang yang berkuku sebagaimana disebutkan dalam Surah al-An'am/6:146; dan karena mereka sering menghalangi orang lain dari jalan Allah dengan melarang berbuat baik dan menyuruh kepada yang mungkar. |

**Total Wajiz: 3.067 kar / 414 kata** (termasuk teks gabung 158 yang identik dengan 157; tanpa teks gabung itu: 2.108 kar / 288 kata). (D-7336–D-7337)

### §5.5 Jalalayn — panjang dan isi

| Ayat | kar | kata | Isi (ringkasan kata sendiri) |
|---|---|---|---|
| 156 | 265 | 39 | (Dan karena kekafiran mereka) buat kedua kalinya, yakni terhadap Isa — dan *ba* diulang-ulang menyebutkannya untuk memisah di antaranya dengan tempat mengathafkannya — (dan tuduhan mereka terhadap Maryam berupa kedustaan besar) di mana mereka menuduhnya berbuat zina. |
| 157 | 1.212 | 176 | (Serta karena ucapan mereka) dengan membanggakan diri ("Sesungguhnya kami telah membunuh Almasih Isa putra Maryam utusan Allah") — yakni menurut dugaan dan pengakuan mereka; artinya disebabkan semua itu Kami siksa mereka. Dan Allah berfirman menolak pengakuan mereka telah membunuhnya itu (padahal mereka tidak membunuhnya dan tidak pula menyalibnya tetapi diserupakan bagi mereka dengan Isa) — maksudnya yang mereka bunuh dan salib itu ialah sahabat mereka sendiri yang diserupakan Allah dengan Isa hingga mereka kira Nabi Isa sendiri. (Sesungguhnya orang-orang yang berselisih paham padanya) — maksudnya pada Isa — (sesungguhnya dalam keragu-raguan terhadapnya) — maksudnya terhadap pembunuhan itu; agar terlihat orang yang dibunuh itu, sebagian mereka berkata, "Mukanya seperti muka Isa, tetapi tubuhnya lain, jadi sebenarnya bukan dia!" Dan kata sebagian pula, "Memang dia itu Isa!" (mereka tidak mempunyai terhadapnya) — maksudnya pembunuhan itu — (keyakinan kecuali mengikuti persangkaan belaka) — disebut sebagai *istitsna munqathi'*; artinya mereka hanya mengikuti dugaan-dugaan hasil khayal atau lamunan belaka — (mereka tidak yakin telah membunuh Isa) menjadi hal yang menyangkal pembunuhan Isa itu. |
| 158 | 134 | 20 | (Tetapi Allah telah mengangkatnya kepada-Nya dan Allah Maha Tangguh) dalam kerajaan-Nya (lagi Maha Bijaksana) dalam perbuatan-Nya. |
| 159 | 531 | 89 | (Dan tidak ada di antara Ahli Kitab) seorang pun juga (kecuali akan beriman kepadanya) yakin kepada Isa (sebelum meninggalnya) — artinya sebelum Ahli Kitab itu meninggal di waktu ia melihat malaikat maut, tetapi keimanannya itu sudah tidak berguna lagi; atau sebelum wafatnya Isa, yakni ketika dia turun dekat datangnya hari kiamat sebagaimana tercantum dalam sebuah hadis. (Dan pada hari kiamat itu, ia) — yakni Isa — (akan menjadi saksi terhadap mereka) mengenai apa yang mereka lakukan sewaktu ia diutus kepada mereka dahulu. |
| 160 | 358 | 56 | (Maka karena keaniayaan) — artinya disebabkan keaniayaan — (dari orang-orang Yahudi Kami haramkan atas mereka makanan yang baik-baik yang dihalalkan bagi mereka dulu) — yakni yang tersebut dalam firman-Nya, "Kami haramkan setiap yang berkuku…" sampai akhir ayat — (juga karena mereka menghalangi) manusia (dari jalan Allah) — maksudnya agama-Nya — (banyak). |

**Total Jalalayn: 2.500 kar / 380 kata.** (D-7336)

### §5.6 Mokhtasar — panjang dan isi

| Ayat | kar | kata | Isi (ringkasan kata sendiri) |
|---|---|---|---|
| 156 | 158 | 23 | Dan Kami jauhkan mereka dari rahmat karena kekafiran mereka. Dan juga karena mereka telah menuduh Maryam —'Alaihassalām— berbuat zina atas dasar dusta belaka. |
| 157 | 843 | 113 | Kami juga mengutuk mereka karena ucapan mereka yang bernada bangga padahal dusta belaka, "Sesungguhnya kami telah membunuh Al-Masih Isa putra Maryam, utusan Allah." Sedangkan mereka tidak pernah membunuhnya sebagaimana pengakuan mereka dan tidak pernah menyalibnya. Akan tetapi mereka membunuh dan menyalib seorang laki-laki yang Allah ubah wujudnya menjadi mirip dengan Isa —'Alaihissalām—. Lalu mereka mengira bahwa yang mereka bunuh itu adalah Isa. Orang-orang Yahudi yang mengaku membunuhnya dan orang-orang Nasrani yang menyerahkannya kepada orang-orang Yahudi sama-sama bingung dan bimbang mengenai hal itu. Mereka tidak memiliki pengetahuan yang pasti. Mereka hanya mengikuti prasangka semata. Padahal prasangka itu tidak bisa membuktikan kebenaran sedikit pun. Yang pasti, mereka tidak pernah membunuh Isa dan tidak pernah menyalibnya. |
| 158 | 324 | 40 | Sebenarnya Allah yang telah menyelamatkan Isa dari makar mereka. Allah mengangkat tubuh dan rohnya sekaligus ke sisi-Nya. Sesungguhnya Allah Maha Perkasa dalam kerajaan-Nya, tidak ada seorang pun yang dapat mengalahkan-Nya, lagi Maha Bijaksana dalam mengatur makhluk-Nya, memutuskan keputusan-Nya, dan menetapkan syariat-Nya. |
| 159 | 296 | 44 | Semua ahli kitab —tanpa kecuali— akan beriman kepada Isa —'Alaihissalām— setelah ia turun ke bumi pada akhir zaman dan sebelum kematiannya. Dan pada hari Kiamat kelak Isa —'Alaihissalām— akan menjadi saksi atas amal perbuatan mereka; mana yang sesuai dengan syariat Allah dan mana menyelisihinya. |
| 160 | 446 | 60 | Maka disebabkan oleh kezaliman orang-orang Yahudi, Kami haramkan kepada mereka sebagian makanan enak yang tadinya halal bagi mereka. Maka Kami haramkan kepada mereka setiap binatang yang berkuku. Sedangkan dari sapi dan kambing, Kami haramkan lemaknya bagi mereka. Dan juga disebabkan kebiasaan mereka menghalang-halangi diri mereka sendiri dan orang lain dari jalan Allah, sehingga kebiasaan menghalang-halangi kebaikan itu menjadi watak mereka. |

**Total Mokhtasar: 2.067 kar / 280 kata.** (D-7336)

### §5.7 D-1472 — Shihab vs Muntakhab (normalizer DIPERLUAS D-7237)

**D-1472 = 394/394 strong** (389 + 156, 157, 158, 159, 160). Per ayat: 156 verbatim False, strong True, 94/95 kar, 14/14 kata; 157 False/True, 760/761, 109/109; 158 False/True, 248/249, 32/32; 159 False/True, 405/406, 65/65; 160 False/True, 234/235, 31/31. "( 1)" 0×. (D-7340)

**Shihab total 1.741 kar / 251 kata; Muntakhab 1.746 kar / 251 kata.** Muntakhab +1 kar pada setiap ayat (titik penutup). Kelima ayat juga strong menurut normalizer LAMA (tanpa kupas koma) — tidak ada kasus koma penutup di rentang ini; perluasan D-7237 tidak mengubah hasil rentang ini, hanya diterapkan sebagai normalizer yang berlaku.

**Rasio panjang Shihab vs R33 bersih:** 94/114 = **0,8246**; 760/522 = **1,4559**; 248/82 = **3,0244**; 405/163 = **2,4847**; 234/186 = **1,2581**. Rasio 158 (3,02) wajar: R33 158 hanya 82 kar ("tetapi Allah telah mengangkat Isa kehadirat-Nya…") sedangkan Shihab 248 kar (diperluas dengan penjelasan penyelamatan dari serangan musuh).

### §5.8 Asbab — 1 klaim, TAHAN DRAF

**Klaim 1 — Hamka 160 (DRAF):** riwayat Ibnu Ishaq dan al-Bayhaqi di dalam *Ad-Dala'il* dari Ibnu Abbas — orang Yahudi yang mendapat pujian karena dalam ilmunya disertai iman (4:162) ialah Abdullah bin Salam beserta temannya Usaid bin Sya'ah dan Tsa'labah bin Sya'ah. Ini adalah riwayat identifikasi rujukan ayat (siapa yang dimaksud *al-rāsikhūna fī al-'ilm* di 4:162).

Klaim ini TAHAN DRAF: belum diverifikasi dari sumber asbab primer (al-Wahidi, al-Suyuti, dll.).

**Bukan klaim asbab:** Tahlili 156 "di antara sebab orang Yahudi mendapat kutukan" dan Tahlili 157 "di antara sebab-sebab orang Yahudi mendapat kutukan" — kausal (alasan laknat), bukan sebab turunnya ayat; Hamka 159 'diturunkan' ×3 tentang larangan riba dalam Taurat kepada Musa (bukan asbab 4:161); Hamka 160 'diturunkan' ×3 tentang al-Qur'an kepada Muhammad dan Taurat kepada Musa (bukan asbab 4:162); semua 'sebab' lain bersifat kausal ("Sebab itu datanglah penafsiran…", "sebab penegasan akan berjumpa juga kelak…", "sebab tidak terbayar…"). (D-7341)

### §5.9 Qiraat / nasakh — 0 catatan / 0

**Qiraat: 0 catatan varian.** Hamka 157 'membaca' 12× semuanya generik (membaca ayat, membaca riwayat, membaca al-Fatihah, membaca kitab-kitab Injil, membacanya = buku-buku yang dilarang); 'dibaca' 2× generik (kitab Sirah dibacakan saat Maulid; dibaca riwayat-riwayat Injil); 'bacaan' 1× generik (bacaan al-Quran tidak berubah sejak zaman Nabi). Surahquran 0 hit 'qiraat'/'dibaca'/'bacaan'/'membaca'/'nasakh'. **Nasakh: 0 klaim.** (D-7342)

**E8 tetap TERBUKA:** 'malaikat' 18× di Hamka 157 (semua generik/naratif — malaikat di kubur menurut Matius, malaikat menyelamatkan Isa, "Malaikat telah datang dari tempat yang suci menyelamatkan beliau"), 2× di Hamka 160 (di dalam blok garbled matn 166: "malaikat pun menyaksikan"), 1× di Tahlili 156 (malaikat dalam mimpi Yusuf — kutipan Matius 1:18–21), 1× di Jalalayn 159 ("melihat malaikat maut"); 'Jibril' 0× di seluruh rentang; tidak ada yang menyangkut ujaran malaikat 3:47. (D-7343)

## §6 Temuan (T1–T10)

**T1 — Teks gabung 157–158 (Wajiz).** Wajiz 158 (959 kar) identik verbatim dengan Wajiz 157. Surahquran mengelompokkan 157–158 sebagai satu unit tafsir (158 melengkapi kalimat 157 — penjelasan *bal rafaʿahu* sebagai lanjutan bantahan 157). Panjang 158 BUKAN komentar independen — sudah tercatat di 157. (D-7337)

**T2 — Akar baru sh-k-k (157:22).** Satu akar baru dalam rentang ini (0-hit eksak `| akar |` di 845 berkas .md). Total akar lab 646 → **647** (637 TERVALIDASI, 10 DRAF). (D-7317)

**T3 — Segmen Hamka 157 sepanjang 111.411 kar RAW / 108.302 kar NORM.** Satu segmen untuk satu ayat (159), membentang 19 halaman (1511–1549) dengan 19 header — esai perbandingan Injil–Qur'an tentang salib: doktrin Kristen, bukti internal Injil, kematian Yudas, kesaksian Mazmur, dan ekskursus panjang naskah Gua Qumran (1941/1949/1956). (D-7325)

**T4 — Hamka al-A'raf 22 diduga salah (untuk 23).** Segmen 157: "Di dalam Surat 7 al-A'raf ayat 22 dituliskan bunyi apa yang diajarkan Allah itu, yaitu: 'Ya Tuhan kami, kami telah menganiaya diri kami sendiri…'" — kutipan itu adalah 7:23 verbatim (*qālā rabbanā ẓalamnā anfusanā…*); 7:22 tidak mengandung *ẓalamnā*. Diduga salah cetak/OCR (22 → 23), perlu verifikasi cetak — pola yang sama dengan D-7280 (7:170 untuk 171) dan D-13/D-14. (D-7331)

**T5 — Hamka al-An'am (5 : 147) diduga salah (untuk 6:146); Wajiz 160 memberi rujukan yang benar.** Segmen 158: "Di dalam Surat al-An'am kelak (5 : 147) kita akan berjumpa binatang-binatang ternak yang tidak boleh mereka makan, terutama yang kukunya tidak berbelah, dan sampai mereka dilarang memakan lemak-lemak binatang" — surah 5 hanya 120 ayat (5:147 tidak ada); isinya adalah 6:146, sedangkan 6:147 tentang pendustaan. Wajiz 160 dalam rentang yang sama merujuk "Surah al-An'am/6:146" — koreksi silang internal rentang. (D-7332)

**T6 — Dua inkonsistensi internal Hamka dalam penomoran rujukan.** (a) Segmen 159 menyebut "Kitab Ulangan Fasal 23, ayat 20" dua kali, lalu "Kitab Ulangan Fasal 25 ; 20" satu kali untuk ayat yang sama (larangan bunga dari orang asing) — yang benar Fasal 23. (b) Segmen 157 mengutip peristiwa penangkapan ("Akulah Dia", serdadu rebah) sebagai Yahya 18:3 dan 18:6 di awal segmen, lalu sebagai "Yohannes Fasal 18:16" di bagian Mazmur 20 — 18:16 diduga salah untuk 18:6. Keduanya diduga salah nomor dari konsistensi internal segmen sendiri; teks Injil tidak diverifikasi (preseden D-7280). (D-7333)

**T7 — "(ujung ayat 159)" HANYA terbelah baris.** Tag "(ujung ayat 159)" 0× bersih di seluruh berkas hamka02.txt; 2× terbelah baris (740482 wilayah QS 3 + 2188792 wilayah QS 4, di dalam segmen 157). "(ujung ayat 161)" juga 0× bersih di wilayah, 1× terbelah baris (RAW 2307193, di dalam segmen 159). Pola tag terbelah baris harus selalu diperiksa sebelum menyimpulkan ketiadaan tag. (D-7329)

**T8 — Blok kutipan-maju matn di akhir segmen 157 dan 160.** Segmen 157 mengutip blok matn 160–162 ("(160) (161) (162)…") sebelum paragraf penutupnya; segmen 160 mengutip blok matn 163–166, sebagiannya garbled OCR (~700 kar RAW — fragmen matn 166). Kedua blok adalah bentang matn-maju di dalam proper, BUKAN derau (preseden 4:27/4:48); derau Hamka = 0. (D-7330)

**T9 — R33 157 berakhir koma, pra-2019 berakhir titik.** R33 4:157 berakhir "," (kalimat bersambung ke 158), pra-2019 berakhir "." (D-7309). Ini sekaligus menegaskan putusan D-7237: koma penutup adalah tanda baca penerus kalimat, bukan konten.

**T10 — Mishbah TIDAK ADA untuk seluruh rentang; F-334 tidak terukur.** mishbah2.txt berakhir di tengah AYAT 153; tidak ada blok Mishbah 156–160 di sumber lokal (D-5330). §5.2 dossier ini KOSONG; F-334 tetap 95 dan dicatat "tidak terukur", BUKAN +0 — F-334 praktis beku untuk sisa QS 4 kecuali ditemukan sumber Mishbah lain. (D-7334–D-7335)

## §7 Qurano ringkas vs Wajiz

Rasio difflib (autojunk=False): 156: 0,9610; 157: 0,9490; 158: 0,9490; 159: 0,9545; 160: 0,9500. Panjang ringkas vs Wajiz: 270 vs 269; 962 vs 959; 962 vs 959; 439 vs 437; 445 vs 443. Perbedaan hanya tanda baca/spasi. **Qurano ringkas = Wajiz** — sama seperti rentang-rentang sebelumnya. (Rasio 157 = rasio 158 = 0,9490 — pasangan teks yang sama, unit gabung 157–158.) (D-7338)

## §8 Paralelisme (D-1503) — TIDAK BERUBAH

**D-1503 tetap: strip-rub 98 grup / 773 pasang; keep-rub 97 grup / 772 pasang.** Kelima ayat membentuk grup ukuran 1 (tidak ada paralel ayat penuh dalam rentang ini).

**Frasa unik per ayat (2-kata / 3-kata):** 156: 5 / 4; 157: 14 / 22; 158: 4 / 4; 159: 5 / 9; 160: 6 / 9. **Total 34 frasa 2-kata + 48 frasa 3-kata = 82 frasa unik.** Frasa 4+ kata maksimal adalah ayat itu sendiri (156: 6 kata; 157: 34; 158: 8; 159: 14; 160: 14).

**Tautan antar-ayat:**
- 156 tidak punya tautan ≥2 ayat (semua frasa unik).
- 157 ↔ 4:171 "l-masīḥa ʿīsā ib'na maryama rasūla l-lahi" (rantai 4–5 kata, 2 ayat: 4:157 dan 4:171); "ib'na maryama" (22 ayat); "rasūla l-lahi" (17 ayat); "l-masīḥa ʿīsā" (3 ayat: 3:45, 4:157, 4:171); "maryama rasūla l-lahi" (2 ayat: 4:157, 4:171); "lafī shakkin" (6 ayat); "ʿil'min illā" (2 ayat: 4:157, 16:25); "l-ẓani wamā" (2 ayat: 4:157, 53:23).
- 158 "wakāna l-lahu" (40 ayat); "l-lahu ʿazīzan ḥakīman" (4 ayat: 4:158, 4:165, 48:7, 48:19); "ʿazīzan ḥakīman" (5 ayat).
- 159 "ʿalayhim shahīdan" ↔ 5:117 (2 ayat); "wa-in min ahli" (2 ayat: 3:199, 4:159); "yakūnu ʿalayhim" (2 ayat: 4:109, 4:159); "ahli l-kitābi" (19 ayat); "wayawma l-qiyāmati" (8 ayat).
- 160 ↔ 6:146 "ḥarramnā ʿalayhim" (2 ayat); "hādū ḥarramnā" (3 ayat: 4:160, 6:146, 16:118); "alladhīna hādū ḥarramnā" (3 ayat); "alladhīna hādū" (6 ayat); "mina alladhīna hādū" (2 ayat: 4:46, 4:160); "ʿan sabīli l-lahi" (23 ayat).

Frasa umum (bukan temuan): "ib'na maryama" 22 ayat; "rasūla l-lahi" 17 ayat; "wakāna l-lahu" 40 ayat; "sabīli l-lahi" 65 ayat; "ʿan sabīli" 23 ayat; "mina alladhīna" 27 ayat.

## §9 Penutup

Rentang 4:156–160 selesai penuh: 76 token (6/34/8/14/14), 659 karakter Arab, 1 akar baru (sh-k-k; total 647), 0 saksi ẓarf baru (bebas tetap 153), 5 lokus DRAF (4 ʾ-l-h + 1 y-q-n), D-1472 = 394/394 strong, D-1503 tidak berubah (98/773, 97/772), F-334 tetap 95 (tidak terukur). Hamka: 5 segmen, proper 127.893 RAW / 125.095 NORM kar; segmen 157 sendiri 110.681 RAW / 108.302 NORM kar. Mishbah: TIDAK ADA sama sekali untuk rentang ini (D-5330). Tahlili 6 rujukan Qur'an BENAR (3:59, 3:55, 6:158, 4:41, 3:93, 6:146); Wajiz 1 BENAR (6:146); Hamka 1 BENAR (2:37) + 4 diduga salah nomor (7:22 untuk 23; 5:147 untuk 6:146; Ulangan 25 untuk 23; Yahya 18:16 untuk 18:6) + banyak sitasi Injil/Mazmur belum diverifikasi. Asbab 1 klaim TAHAN DRAF (Abdullah bin Salam dkk., 4:162). Bimas gagal ke-72, lubang 345 ayat; Bayna.co mati. E8 tetap terbuka; D-48 tetap KONFLIK.

### §9.1 Putusan koordinator yang diminta (D-7294–D-7343)

| No | Butir | Rekomendasi lab |
|---|---|---|
| D-7294–7298 | Teks Arab per ayat (SHA) | Terima |
| D-7299 | NTOK/cumulatives (3.410 token Surah 4; Juz 6 = 229; lab 13.007 + 29) | Terima |
| D-7300 | Transliterasi SKB 1987 | Terima |
| D-7301 | Waqf (5; kumulatif 942) | Terima |
| D-7302 | Codepoint (syaddah 24, dagger-alif 6, waslah 13, maddah 0, sukun 35, U+06DF 2, fathatan 7, kasratan 4, dammatan 0, U+06E2 1, U+06E6 3, U+0654 0, tatweel 0, U+0621 0) | Terima |
| D-7303 | Bimas gagal #72, lubang 345 | Catat |
| D-7304 | Bayna.co mati (404; md5 berubah lagi) | Catat |
| D-7305 | Saheeh (raw 992, bersih 905; `<sup>` 3: 156, 157, 159) | Terima |
| D-7306 | R33 raw 1.154 / bersih 1.067; `<sup>` 3 | Terima |
| D-7307 | Pra-2019 1.134 kar | Terima |
| D-7308 | Rasio difflib R33 vs pra-2019 (0,5000 / 0,6197 / 0,4000 / 0,5098 / 0,5098) | Terima |
| D-7309 | Tanda akhir: 157 "," (R33) vs "." (pra-2019) | Terima |
| D-7310 | §3.5 DRAF (terjemahan R33, bukan Kemenag 2019) | Terima |
| D-7311 | QC v4: kata-murni 5/5, strict 1/5, 5/5 sesudah strip tatweel | Terima |
| D-7312 | AQC: strip 06ED+06E2 5/5 | Terima |
| D-7313 | D-5839/D-6039 vakum di rentang ini (tidak ada U+0621 di kedua sumber) | Terima |
| D-7314 | Mushaf: halaman 103, rukuk 83, hizb 11, rubʿ 41, Juz 6 (tanpa halaman/rukuk baru) | Terima |
| D-7315 | Morfologi 43 berkonten + 33 fungsi = 76 | Terima |
| D-7316 | 36 akar, 36 lema, 0 akar berlema ganda | Terima |
| D-7317 | Akar baru sh-k-k; total akar 647 (637 TERVALIDASI, 10 DRAF) | Terima |
| D-7318 | 5 lokus DRAF (4 ʾ-l-h + 1 y-q-n) | Terima |
| D-7319 | Saksi ẓarf baru: TIDAK ADA; bebas tetap 153 | Terima |
| D-7320 | Bukan saksi: *qabla* 159:8, *wayawma* 159:10 (T berkonten) | Terima |
| D-7321 | 6 lema tanpa preseden (bentuk QAC dipakai) | Terima |
| D-7322 | Kelas partikel: *walākin* SUP (vs REM 4:46:31); *wamā* REM vs CONJ; *illā* EXP vs RES; *wa-in* REM; *lafī* EMPH; *innā* ACC | Terima |
| D-7323 | Hitungan kelas (berkonten V 13, N 21, ADJ 3, PN 4, T 2; fungsi 33) | Terima |
| D-7324–7328 | Segmen Hamka 156–160 (koordinat RAW/NORM) | Terima |
| D-7329 | "(ujung ayat 159)" hanya terbelah baris; tag-tag wilayah QS 4 | Terima |
| D-7330 | Blok kutipan-maju 160–162 (segmen 157) dan 163–166 garbled (segmen 160) bukan derau | Terima |
| D-7331 | Hamka: 2:37 BENAR; 7:22 diduga salah (untuk 23) | Terima |
| D-7332 | Hamka: al-An'am (5:147) diduga salah (untuk 6:146); Wajiz 160 memberi 6:146 yang benar | Terima |
| D-7333 | Hamka: Ulangan Fasal 25;20 inkonsisten (untuk 23:20); Yahya 18:16 diduga salah (untuk 18:6) | Terima |
| D-7334 | Mishbah TIDAK ADA untuk rentang ini (D-5330); §5.2 KOSONG | Catat |
| D-7335 | F-334 tetap 95, tidak terukur (bukan +0) | Terima |
| D-7336 | Panjang Tahlili/Wajiz/Jalalayn/Mokhtasar | Terima |
| D-7337 | Wajiz 158 = Wajiz 157 verbatim (teks gabung 157–158) | Terima |
| D-7338 | Qurano ringkas = Wajiz | Terima |
| D-7339 | Tahlili: 6 rujukan Qur'an BENAR (3:59, 3:55, 6:158, 4:41, 3:93, 6:146) | Terima |
| D-7340 | D-1472 = 394/394 strong (normalizer diperluas D-7237) | Terima |
| D-7341 | Asbab 1 klaim (Abdullah bin Salam dkk.) TAHAN DRAF | Terima |
| D-7342 | Qiraat 0 catatan; nasakh 0 | Terima |
| D-7343 | E8 tetap TERBUKA | Catat |

### §9.2 Pertanyaan terbuka

1. **Akar baru sh-k-k** (157:22) — konfirmasi total akar lab 647 (637 TERVALIDASI, 10 DRAF). (D-7317)
2. **Saksi ẓarf: TIDAK ADA yang baru** — *qabla* 159:8 dan *wayawma* 159:10 berkonten, bukan saksi; bebas berikutnya tetap 153. (D-7319–D-7320)
3. **F-334 tetap 95, tidak terukur** — tidak ada blok Mishbah 156–160 di sumber lokal (D-5330). (D-7335)
4. **D-1472 = 394/394** di bawah normalizer diperluas D-7237 — kelima ayat strong juga di bawah normalizer lama. (D-7340)
5. **q-b-l TERVALIDASI dalam praktik lab vs standar §3** — *qablu* 2:108:10 dan *qabli* 4:47:12 sudah TERVALIDASI, tetapi standar §3 mendaftar "qablika" di antara akar diperdebatkan. Apakah q-b-l dikunci TERVALIDASI, atau tetap diperdebatkan? (D-7320)
6. **Kelas *walākin* SUP (157:14) vs REM 4:46:31** — konfirmasi aturan tag-pertama-QAC per lokus (D-7271): variasi kelas partikel yang sama di lokus berbeda mengikuti tag QAC lokusnya. (D-7322)
7. **Hamka 4 rujukan diduga salah nomor** (7:22 untuk 23; 5:147 untuk 6:146; Ulangan Fasal 25 untuk 23; Yahya 18:16 untuk 18:6) — salah cetak/OCR atau memang rujukan Hamka? Perlu verifikasi cetak (pola D-13/D-14). (D-7331–D-7333)
8. **Asbab 1 klaim TAHAN DRAF** (Hamka 160: Abdullah bin Salam beserta Usaid bin Sya'ah dan Tsa'labah bin Sya'ah sebagai rujukan 4:162) — perlu verifikasi sumber asbab primer. (D-7341)
9. **Tahlili 6 rujukan BENAR, 2 dengan varian ejaan** — kutipan 6:158 dan 3:93 di Tahlili memakai alif penuh di tempat Tanzil memakai dagger-alif/maddah (rendering imla'i); isi cocok. Konfirmasi bahwa verifikasi isi sudah cukup untuk status BENAR. (D-7339)
10. **"(ujung ayat 159)" hanya terbelah baris** — tidak ada bentuk bersihnya di seluruh berkas hamka02.txt. Konfirmasi pola tag terbelah sebagai temuan prosedural yang harus selalu diperiksa. (D-7329)
11. **Rujukan: Hamka 1 BENAR / 4 diduga salah; Tahlili 6 BENAR; Wajiz 1 BENAR (6:146); sitasi Injil/Mazmur/Taurat belum diverifikasi** (preseden D-7280: dicatat apa adanya). (D-7331–D-7333, D-7339)

### §9.3 Serah terima ke 4:161–165

- **Nomor D berikutnya: D-7344. Saksi ẓarf bebas berikutnya: 153.**
- **Hamka:** segmen 161 (tafsir ayat 163) dimulai **RAW 2312856 / NORM 2257240**. Segmen 160 berakhir RAW 2312856 (batas = "(pangkal ayat 163)." tag_end+1, konvensi D-7165).
- **Mishbah:** TIDAK ADA (mishbah2.txt berakhir di tengah AYAT 153; D-5330: Mishbah 154–176 tidak ada di sumber lokal — seluruh rentang 4:161–165 juga tidak memiliki Mishbah lokal).
- **Mushaf:** halaman 103, rukuk 83, hizb 11, rubʿ 41, Juz 6 berlanjut.
- **Keadaan terbuka:** Bimas gagal #72, lubang 345 ayat (3:16–200 + 4:1–160); Bayna.co mati (404); E8 TERBUKA; D-48 KONFLIK; F-334 = 95 (tidak terukur); D-1472 = 394/394; D-1503 tidak berubah (98/773, 97/772); celah primer Mishbah QS 4:142–147 (folio 618–625) + 154–176.

### §9.4 Koreksi / klarifikasi atas dossier lalu

**Tidak ada koreksi atas dossier 4:151–155.** Nilai serah terimanya terverifikasi benar: Hamka segmen 156 dimulai RAW 2183478 / NORM 2130666 — terkonfirmasi (segmen 156 dossier ini dimulai tepat di sana); Mishbah TIDAK ADA — terkonfirmasi; mushaf halaman 103 / rukuk 83 / hizb 11 / rubʿ 41 / Juz 6 — terkonfirmasi untuk kelima ayat rentang ini.

**Klarifikasi (bukan koreksi nilai):** pernyataan "(ujung ayat 158) 0×" di dossier 151–155 benar untuk wilayahnya (2168183–2183478). Tag itu muncul 1× di seluruh berkas, di RAW 2185962 — di dalam segmen 156 rentang ini, sebagai penutup kutipan matn 158 ("Dan adalah Allah itu, Maha Gagah, lagi Maha Bijaksana.").
