# Dossier QS 4 An-Nisa' 4:166–170

**Rentang:** 4:166–170 (5 ayat) · **Juz:** 6 · **Surah:** An-Nisa' (4)
**Tanggal kerja:** 2 Desember 2026 · **Status:** SELESAI (dossier) — crosscheck BELUM DIKIRIM

## §1 Pendahuluan

Rentang ini menutup rangkaian bantahan terhadap Bani Israil dari 4:155–165: ayat 166 (sekalipun mereka ingkar, Allah menjadi saksi atas apa yang diturunkan kepadamu, dan malaikat pun menyaksikan — cukuplah Allah sebagai saksi), 167 (orang-orang yang kafir dan menghalang-halangi manusia dari jalan Allah sungguh telah sesat sejauh-jauhnya), 168 (orang-orang yang kafir dan zalim tidak akan diampuni Allah dan tidak akan ditunjuki jalan), 169 (kecuali jalan Jahanam, mereka kekal di dalamnya selama-lamanya — yang demikian itu mudah bagi Allah), 170 (seruan kepada seluruh manusia: Rasul telah datang membawa kebenaran dari Tuhanmu, maka berimanlah — itulah yang lebih baik bagimu; jika kamu kafir, milik Allah-lah apa yang di langit dan di bumi; Allah Maha Mengetahui lagi Mahabijaksana). **Rentang ini adalah rentang ketiga yang sepenuhnya tanpa Mishbah**: `mishbah2.txt` BERAKHIR di tengah AYAT 153 (D-5330) — tidak ada satu pun blok Mishbah untuk 166–170 di sumber lokal. F-334 karena itu **tidak terukur** untuk rentang ini — **F-334 tetap 95, BUKAN +0**. Hamka + Tahlili + Wajiz + Jalalayn + Mokhtasar dikerjakan penuh. Segmen Hamka 169 (tafsir ayat 171) adalah yang terpanjang di rentang ini — 22.023 kar RAW / 21.593 kar NORM — termasuk esai panjang tentang *ghuluw* (berlebih-lebihan), Trinitas, dan kisah kelahiran ajaib di Cianjur April 1956. Segmen Hamka 168 (tafsir ayat 170) mengandung blok kutipan-maju matn 171–173 (1.879 kar) dengan garbled OCR 516 kar di dalamnya. Tahlili dan Wajiz 168–169 adalah satu blok gabungan yang disajikan identik di kedua halaman surahquran.

**Ringkasan angka rentang ini:**

| Ukuran | Nilai |
|---|---|
| Token (NTOK) | 13 / 11 / 12 / 11 / 23 = **70** |
| Karakter Arab (Tanzil) | 136 / 89 / 105 / 92 / 210 = **632** |
| Akar berbeda | 29 (32 lema; 3 akar berlema ganda) |
| Akar BARU | **1** (ṭ-r-q) |
| Total akar lab | **649** (639 TERVALIDASI, 10 DRAF) — naik 1 |
| Lokus DRAF | **8** (ʾ-l-h ×7, n-w-s ×1) |
| Saksi ẓarf BARU | **TIDAK ADA**; bebas berikutnya tetap **153** |
| Waqf | 6 (ۖ ×2, ۚ ×4); kumulatif total **956**; Surah 4 s.d. 4:170 = **250** |
| Mushaf | halaman **104**, rukuk **84**, hizb **11**, rubʿ **42**, juz **6** (semua tetap) |
| F-334 | **95** (tetap; TIDAK TERUKUR untuk rentang ini — bukan +0) |
| D-1472 | **404/404** strong (399 + 5; normalizer diperluas D-7237 diterapkan) |
| D-1503 | **tidak berubah** (98/773, 97/772) |
| Bimas | **gagal ke-74**; lubang **355 ayat** (3:16–200 + 4:1–170) |
| Bayna.co | MATI (404; md5 BERBEDA lagi) |
| Nomor D | **D-7393–D-7440** (48 butir); berikutnya **D-7441** |

## §2 Metode

Sama seperti rentang lalu (dossier 4:161–165), dengan penekanan:

- **Teks Arab HANYA dari** `hidden_files/tanzil/quran-uthmani-txt2.txt`, diverifikasi SHA-256 byte-per-byte per ayat; salinan warisan tidak dipercaya, tidak ada transkripsi tangan. Berkas Tanzil SHA-256: `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (COCOK).
- **NTOK** dihitung sendiri dari Tanzil dan disilang QC v4 SEBELUM fetch QAC. QAC Leeds `wordmorphology.jsp` per lokus (70/70, bad = []), mentah disimpan di `qac-4-166-170/`, diparse ke `morph-rows-4-166-170.json`.
- **Terjemahan:** Kemenag 2019 + Saheeh International. Bimas dibaca langsung dan bukti gagalnya disimpan (403 terus). Quran.com resource 33 (R33) adalah redaksi ketiga, bukan Bimas 2019 — §3.5 diberi label DRAF. Transliterasi SKB 1987.
- **Tafsir** Hamka/Quraish Shihab/Kemenag diringkas dengan kata sendiri; uraian tafsir kosong TIDAK diisi dari tafsir lain. Status TERVALIDASI/DRAF per akar. Saksi ẓarf per-lokus (preseden B2). Asbab TAHAN DRAF bila belum terverifikasi dari sumber primer. Qiraat selain Hafs DRAF tanpa tabel varian (pola grep mencakup "membaca" selain "dibaca"). Akar baru diverifikasi 0-hit pola eksak `| akar |` atas seluruh berkas .md di hidden_files (856 berkas).
- **F-334** metode TERKUNCI (sensitif-tanda-baca, atas blok Mishbah UTUH termasuk terjemahan dan komentar — jangan hitung ulang rentang lalu). Tidak ada blok Mishbah untuk rentang ini, sehingga F-334 tidak dapat diukur; dicatat "tidak terukur", BUKAN +0. **Folio Mishbah** pakai rantai ff sebagai angka kerja DRAF; konflik D-6200 tidak dicoba diperbaiki. **Normalisasi AQC** U+0621→U+0654 hanya per-lokus, tidak pernah global (D-5839/D-6039). Prosedur strip AQC: strip U+06ED + U+06E2; difflib autojunk=False.
- **Koordinat Hamka** dilaporkan NORM + RAW; NORM = len(norm(raw[:off])) dengan norm = collapse whitespace (re.sub(r'-\s*\n\s*','',s) lalu re.sub(r'\s+',' ',s) lalu strip). Berkas `hamka02.txt` TIDAK pernah dire-OCR. Sebelum menyimpulkan batas manual/ketiadaan tag, periksa (a) varian garbled, (b) tag "(ayat NNN)" sebagai jangkar alternatif, (c) tag TERBELAH BARIS.
- **Konvensi batas Hamka D-7165 (putusan koordinator, WAJIB):** batas segmen = tag_end+1, yaitu posisi pertama SETELAH tag jangkar + titik penutupnya — BUKAN awal tag.
- **D-1472 normalizer DIPERLUAS (putusan koordinator D-7237):** kupas koma penutup (`,`) di samping `.?! " ' ’` dan spasi.
- Perintah verifikasi exit-code-safe (`grep -c ... || true`, `diff ... || true` bila perbedaan diharapkan); nilai dari hitungan/output, bukan exit code.

## §3 Teks dan terjemahan

### §3.1 Teks Arab (Tanzil) + transliterasi SKB 1987

**4:166** — NTOK 13 (13 − 0 − 0); 136 kar; SHA-256 `c391b5612421f1d1744d605a0dffcf0b45982f52e09e4287fa9c2c61fb024d03`.

> لَّٰكِنِ ٱللَّهُ يَشْهَدُ بِمَآ أَنزَلَ إِلَيْكَ ۖ أَنزَلَهُۥ بِعِلْمِهِۦ ۖ وَٱلْمَلَٰٓئِكَةُ يَشْهَدُونَ ۚ وَكَفَىٰ بِٱللَّهِ شَهِيدًا

*lākini l-lahu yashhadu bimā anzala ilayka anzalahu biʿil'mihi wal-malāikatu yashhadūna wakafā bil-lahi shahīdan*

**4:167** — NTOK 11 (11 − 0 − 0); 89 kar; SHA-256 `6f817b827183c883a6584296e2f6a433ca90593a4749299069ac165ff94d420a`.

> إِنَّ ٱلَّذِينَ كَفَرُوا۟ وَصَدُّوا۟ عَن سَبِيلِ ٱللَّهِ قَدْ ضَلُّوا۟ ضَلَٰلًۢا بَعِيدًا

*inna alladhīna kafarū waṣaddū ʿan sabīli l-lahi qad ḍallū ḍalālan baʿīdan*

**4:168** — NTOK 12 (12 − 0 − 0); 105 kar; SHA-256 `855ca25919b014e67071b99c77b24a4d7034974a08b0dea73de3d74c1828e703`.

> إِنَّ ٱلَّذِينَ كَفَرُوا۟ وَظَلَمُوا۟ لَمْ يَكُنِ ٱللَّهُ لِيَغْفِرَ لَهُمْ وَلَا لِيَهْدِيَهُمْ طَرِيقًا

*inna alladhīna kafarū waẓalamū lam yakuni l-lahu liyaghfira lahum walā liyahdiyahum ṭarīqan*

**4:169** — NTOK 11 (11 − 0 − 0); 92 kar; SHA-256 `52c989afa99c58fbd969a2be7063877f480f1859844295380ac1631457dfe28b`.

> إِلَّا طَرِيقَ جَهَنَّمَ خَٰلِدِينَ فِيهَآ أَبَدًا ۚ وَكَانَ ذَٰلِكَ عَلَى ٱللَّهِ يَسِيرًا

*illā ṭarīqa jahannama khālidīna fīhā abadan wakāna dhālika ʿalā l-lahi yasīran*

**4:170** — NTOK 23 (23 − 0 − 0); 210 kar; SHA-256 `7703df8bb37cf5636775b34f2272ef393f14f881eda950595e166d747bc31d5b`.

> يَٰٓأَيُّهَا ٱلنَّاسُ قَدْ جَآءَكُمُ ٱلرَّسُولُ بِٱلْحَقِّ مِن رَّبِّكُمْ فَـَٔامِنُوا۟ خَيْرًا لَّكُمْ ۚ وَإِن تَكْفُرُوا۟ فَإِنَّ لِلَّهِ مَا فِى ٱلسَّمَٰوَٰتِ وَٱلْأَرْضِ ۚ وَكَانَ ٱللَّهُ عَلِيمًا حَكِيمًا

*yāayyuhā l-nāsu qad jāakumu l-rasūlu bil-ḥaqi min rabbikum faāminū khayran lakum wa-in takfurū fa-inna lillahi mā fī l-samāwāti wal-arḍi wakāna l-lahu ʿalīman ḥakīman*

**Kumulatif:** Surah 4 s.d. 4:170 = **3.574 token** (3.504 + 70); Juz 6 s.d. 4:170 = **393** (323 + 70); total lab = **13.171 + 29 kata Fatihah** (13.101 + 70). Total karakter Arab rentang ini 632 kar.

**Transliterasi:** 0 divergensi vs bentuk token QAC di luar hifen/apostrof/hamzah/ā-Allāh. Koreksi terhadap keluaran mentah skrip `translit-4-166-170.py`: skrip menghasilkan `llāhu` untuk 166:2 dan 168:7 dan 170:21 — dipakai *l-lahu*; skrip menghasilkan `wal-malāʾikatu` untuk 166:9 — dipakai *wal-malāikatu*; skrip menghasilkan `biʿilmihi` untuk 166:8 — dipakai *biʿil'mihi*; skrip menghasilkan `llāhi` untuk 167:7 dan 169:10 — dipakai *l-lahi*; skrip menghasilkan `lnāsu` untuk 170:2 — dipakai *l-nāsu*; skrip menghasilkan `jāʾakumu` untuk 170:4 — dipakai *jāakumu*; skrip menghasilkan `lrasūlu` untuk 170:5 — dipakai *l-rasūlu*; skrip menghasilkan `bil-ḥaqqi` untuk 170:6 — dipakai *bil-ḥaqi* (bentuk QAC; preseden 105:5); skrip menghasilkan `lillāhi` untuk 170:15 — dipakai *lillahi*; skrip menghasilkan `lsamāwāti` untuk 170:18 — dipakai *l-samāwāti*. (D-7393–D-7399)

**Waqf rentang ini:** 6 tanda — ۖ ×2 (166:6, 166:8), ۚ ×4 (166:10, 169:6, 170:11, 170:19). Kumulatif total s.d. 4:170 = **956** (ۛ 4 / ۖ 280 / ۗ 234 / ۚ 386 / ۙ 6 / ۞ 40 / ۘ 6); Surah 4 saja s.d. 4:170 = **250** (244 + 6). Tidak ada codepoint baru vs Surah 2. (D-7400)

### §3.2 Codepoint per kata (Tanzil)

| Ayat | syaddah | dagger-alif | waslah | maddah | sukun | U+06DF | fathatan | kasratan | dammatan | U+06E2 | U+06E5 | U+06E6 | U+06E7 | U+0654 | tatweel | U+0621 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4:166 | 3 | 3 | 3 | 2 | 5 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 4:167 | 5 | 1 | 2 | 0 | 1 | 3 | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4:168 | 3 | 0 | 2 | 0 | 5 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4:169 | 3 | 2 | 1 | 1 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4:170 | 11 | 3 | 6 | 2 | 8 | 2 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| **Total** | **25** | **9** | **14** | **5** | **19** | **7** | **9** | **0** | **0** | **1** | **1** | **1** | **0** | **1** | **1** | **1** |

Rincian per kata (lokus QAC) — 4:166: kata 1 syaddah×1 dagger-alif×1; 2 syaddah×1 waslah×1; 3 sukun×1; 4 maddah×1; 6 sukun×1; 7 U+06E5×1; 8 sukun×1 U+06E6×1; 9 dagger-alif×1 waslah×1 maddah×1 sukun×1; 10 sukun×1; 11 dagger-alif×1; 12 syaddah×1 waslah×1; 13 fathatan×1. — 4:167: kata 1 syaddah×1; 2 syaddah×1 waslah×1; 3 U+06DF×1; 4 syaddah×1 U+06DF×1; 7 syaddah×1 waslah×1; 8 sukun×1; 9 syaddah×1 U+06DF×1; 10 dagger-alif×1 fathatan×1 U+06E2×1; 11 fathatan×1. — 4:168: kata 1 syaddah×1; 2 syaddah×1 waslah×1; 3 U+06DF×1; 4 U+06DF×1; 5 sukun×1; 7 syaddah×1 waslah×1; 8 sukun×1; 9 sukun×1; 11 sukun×2; 12 fathatan×1. — 4:169: kata 1 syaddah×1; 3 syaddah×1; 4 dagger-alif×1; 5 maddah×1; 6 fathatan×1; 8 dagger-alif×1; 10 syaddah×1 waslah×1; 11 fathatan×1. — 4:170: kata 1 syaddah×1 dagger-alif×1 maddah×1; 2 syaddah×1 waslah×1; 3 sukun×1; 4 maddah×1 U+0621×1; 5 syaddah×1 waslah×1; 6 syaddah×1 waslah×1 sukun×1; 8 syaddah×2 sukun×1; 9 U+06DF×1 U+0654×1 tatweel×1; 10 sukun×1 fathatan×1; 11 syaddah×1 sukun×1; 13 sukun×1 U+06DF×1; 14 syaddah×1; 15 syaddah×1; 18 syaddah×1 dagger-alif×2 waslah×1; 19 waslah×1 sukun×2; 21 syaddah×1 waslah×1; 22 fathatan×1; 23 fathatan×1. (D-7401)

Catatan: rentang ini pertama kalinya *jāakumu* 170:4 memakai U+0621 bersama U+0654 di kata 9 (*faāminū*) — sehingga ilustrasi D-5839/D-6039 HIDUP lagi di sini (lihat D-7412).

### §3.3 Bimas (Kemenag 2019) — GAGAL ke-74

Bimas **gagal ke-74**. API masih 403 (34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — identik dengan rentang-rentang lalu); shell situs/api-v1 4.999 byte (md5 `1caa43f0912bba57f94bc772dec7c13a` — identik). Bukti disimpan: `bimas-4-161-webapi-verses.json`, `bimas-4-161-webapi-quran.json`, `bimas-4-161-attempt.json`, `bimas-quran-4-156-attempt.json`, `bimas-site-4-attempt-166-170.html`. **Lubang kini 355 ayat** (3:16–200 + 4:1–170; 350 + 5). Terjemahan Kemenag 2019 untuk rentang ini tetap TIDAK dapat dibaca dari sumber primernya; §3.5 memakai R33 sebagai redaksi ketiga dan diberi label DRAF. (D-7402)

Bayna.co **MATI**: 404, 5.419 byte, md5 `45004659b92820112cd7af65f239e703` — BERBEDA lagi dari rentang lalu (`662745cf48938e41ed2c3885a512aef4` pada 4:161–165). Bukti: `bayna-4-166-170.html`. (D-7403)

### §3.4 Saheeh International (Quran.com API v4, translation 20)

Mentah **733 kar** (176 / 101 / 127 / 96 / 233); bersih sesudah strip `<sup>` **733 kar** (sama). `<sup>` 0.

**4:166** (176 kar): "But Allāh bears witness to that which He has revealed to you. He has sent it down with His knowledge, and the angels bear witness [as well]. And sufficient is Allāh as Witness."

**4:167** (101 kar): "Indeed, those who disbelieve and avert [people] from the way of Allāh have certainly gone far astray."

**4:168** (127 kar): "Indeed, those who disbelieve and commit wrong [or injustice] - never will Allāh forgive them, nor will He guide them to a path,"

**4:169** (96 kar): "Except the path of Hell; they will abide therein forever. And that, for Allāh, is [always] easy."

**4:170** (233 kar): "O mankind, the Messenger has come to you with the truth from your Lord, so believe; it is better for you. But if you disbelieve - then indeed, to Allāh belongs whatever is in the heavens and earth. And ever is Allāh Knowing and Wise."

Catatan: Saheeh 167 memakai sisipan "[people]", 168 "[or injustice]", 169 "[always]" — sisipan penjelas yang dicatat apa adanya, bukan kesalahan. (D-7404)

### §3.5 Kemenag 2019 vs pra-2019 — DRAF

**§3.5 ini DRAF.** Bimas gagal (lihat §3.3), sehingga terjemahan Kemenag 2019 TIDAK dapat dibaca dari sumber primernya. Yang dibandingkan di sini adalah Quran.com resource 33 (R33, redaksi ketiga) dengan terjemahan pra-2019 (AlQuranCloud `id.indonesian`). R33 BUKAN Bimas 2019.

**R33:** mentah **917 kar** (191 / 129 / 164 / 112 / 321); bersih sesudah strip `<sup>` **917 kar** (sama). `<sup>` 0.

**Pra-2019:** **1.024 kar** (236 / 126 / 169 / 121 / 372).

**Rasio difflib** R33 vs pra-2019 (kata-per-kata, autojunk=False): **0,1818 / 0,8966 / 0,7727 / 0,7429 / 0,6667**.

**Teks R33 (bersih):**

**4:166** (191 kar): "Tetapi Allah menjadi saksi atas (Alquran) yang diturunkan-Nya kepadamu (Muhammad). Dia menurunkannya dengan ilmu-Nya, dan para malaikat pun menyaksikan. Dan cukuplah Allah yang menjadi saksi."

**4:167** (129 kar): "Sesungguhnya orang-orang yang kafir dan menghalang-halangi (orang lain) dari jalan Allah, benar-benar telah sesat sejauh-jauhnya."

**4:168** (164 kar): "Sesungguhnya orang-orang yang kafir dan melakukan kezaliman, Allah tidak akan mengampuni mereka, dan tidak (pula) akan menunjukkan kepada mereka jalan (yang lurus),"

**4:169** (112 kar): "Kecuali jalan ke neraka Jahanam; mereka kekal di dalamnya selama-lamanya. Dan hal itu (sangat) mudah bagi Allah."

**4:170** (321 kar): "Wahai manusia! Sungguh, telah datang Rasul (Muhammad) kepadamu dengan (membawa) kebenaran dari Tuhanmu, maka berimanlah (kepadanya), itu lebih baik bagimu. Dan jika kamu kafir, (itu tidak merugikan Allah sedikit pun) karena sesungguhnya milik Allahlah apa yang di langit dan di bumi. Allah Maha Mengetahui, Mahabijaksana."

**Teks pra-2019:**

**4:166** (236 kar): "(Mereka tidak mau mengakui yang diturunkan kepadamu itu), tetapi Allah mengakui Al Quran yang diturunkan-Nya kepadamu. Allah menurunkannya dengan ilmu-Nya; dan malaikat-malaikat pun menjadi saksi (pula). Cukuplah Allah yang mengakuinya."

**4:167** (126 kar): "Sesungguhnya orang-orang yang kafir dan menghalang-halangi (manusia) dari jalan Allah, benar-benar telah sesat sejauh-jauhnya."

**4:168** (169 kar): "Sesungguhnya orang-orang yang kafir dan melakukan kezaliman, Allah sekali-kali tidak akan mengampuni (dosa) mereka dan tidak (pula) akan menunjukkan jalan kepada mereka,"

**4:169** (121 kar): "kecuali jalan ke neraka Jahannam; mereka kekal di dalamnya selama-lamanya. Dan yang demikian itu adalah mudah bagi Allah."

**4:170** (372 kar): "Wahai manusia, sesungguhnya telah datang Rasul (Muhammad) itu kepadamu dengan (membawa) kebenaran dari Tuhanmu, maka berimanlah kamu, itulah yang lebih baik bagimu. Dan jika kamu kafir, (maka kekafiran itu tidak merugikan Allah sedikitpun) karena sesungguhnya apa yang di langit dan di bumi itu adalah kepunyaan Allah. Dan adalah Allah Maha Mengetahui lagi Maha Bijaksana."

**Perbedaan pokok R33 vs pra-2019 per ayat:**

- **166:** R33 "Tetapi Allah menjadi saksi atas (Alquran) yang diturunkan-Nya kepadamu (Muhammad)" vs pra "(Mereka tidak mau mengakui yang diturunkan kepadamu itu), tetapi Allah mengakui Al Quran yang diturunkan-Nya kepadamu" — R33 tanpa klausa pembuka, dan "menjadi saksi" vs "mengakui"; R33 "Dan cukuplah Allah yang menjadi saksi" vs pra "Cukuplah Allah yang mengakuinya". Rasio terendah rentang ini (0,1818).
- **167:** R33 "(orang lain)" vs pra "(manusia)" — hampir identik (0,8966).
- **168:** R33 "Allah tidak akan mengampuni mereka, dan tidak (pula) akan menunjukkan kepada mereka jalan (yang lurus)," vs pra "Allah sekali-kali tidak akan mengampuni (dosa) mereka dan tidak (pula) akan menunjukkan jalan kepada mereka,".
- **169:** R33 "Kecuali jalan ke neraka Jahanam; … Dan hal itu (sangat) mudah bagi Allah" vs pra "kecuali jalan ke neraka Jahannam; … Dan yang demikian itu adalah mudah bagi Allah".
- **170:** R33 "Wahai manusia! Sungguh, telah datang Rasul (Muhammad) kepadamu … maka berimanlah (kepadanya), itu lebih baik bagimu" vs pra "Wahai manusia, sesungguhnya telah datang Rasul (Muhammad) itu kepadamu … maka berimanlah kamu, itulah yang lebih baik bagimu"; R33 "(itu tidak merugikan Allah sedikit pun) karena sesungguhnya milik Allahlah apa yang di langit dan di bumi" vs pra "(maka kekafiran itu tidak merugikan Allah sedikitpun) karena sesungguhnya apa yang di langit dan di bumi itu adalah kepunyaan Allah".

**Tanda akhir ayat R33 vs pra-2019:** 166 "." vs "." (sama); 167 "." vs "." (sama); 168 "," vs "," (sama); 169 "." vs "." (sama); 170 "." vs "." (sama). (D-7405–D-7408)

**§3.5 DRAF.** Verifikasi akhir terhadap cetak Kemenag 2019 menunggu Bimas hidup kembali. (D-7409)

### §3.6 QC v4 + AQC + batas mushaf

**QC v4** (Quran.com `text_uthmani` vs Tanzil, kata-per-kata): kata murni **COCOK 5/5**; strict **1/5** (hanya 168); **5/5 sesudah strip tatweel**. Tatweel QC total **7** vs Tanzil 1 — 166 kata 1 (*lākini*), kata 9 (*wal-malāikatu*); 167 kata 10 (*ḍalālan*); 169 kata 4 (*khālidīna*); 170 kata 1 (*yāayyuhā*), kata 9 (*faāminū*), kata 18 (*l-samāwāti*). Tatweel Tanzil: 170 kata 9 (*faāminū*). (D-7410)

**AQC** (AlQuranCloud `quran-uthmani` vs Tanzil — dipakai HANYA sebagai pembanding ortografi, bukan sumber Arab): U+06ED total **4 vs Tanzil 0**; U+06E2 **1 vs 1**; U+06E6 **1 vs 1**; tatweel **1 vs 1**; U+0621 **1 vs 1**; U+0654 **1 vs 1**; U+06DF **7=7**. **Strip-U+06ED saja 5/5** (166, 167, 168, 169, 170); **strip-06ED+06E2 5/5**; **+tatweel 5/5**. Residu pasca-strip: **[] pada kelima ayat**. **Normalisasi per-lokus U+0621→U+0654: 4/5** (170 tidak ikut cocok — lihat D-7412). (D-7411)

**Ilustrasi D-5839/D-6039 — HIDUP lagi di rentang ini:** normalisasi satu-arah U+0621→U+0654 yang diterapkan ke AQC saja akan **MERUSAK 170:4** (*jāakumu*) — kedua sumber sepakat memakai U+0621 di sana (AQC جَآءَكُمُ = TNZ جَآءَكُمُ; hasil norm pada AQC menjadi جَآَٔكُمُ ≠ TNZ); normalisasi kedua sisi sekaligus menyamakan kembali (normBOTH 5/5). Aturan tetap berlaku (hanya per-lokus, tidak pernah global); rentang ini menyediakan ilustrasi hidup keduanya, setelah 163:23 pada rentang lalu. (D-7412)

**Batas mushaf** (QC + AQC sepakat **5/5**): halaman **104** (kelima ayat); rukuk **84** (kelima ayat); hizb **11** (kelima ayat); rubʿ **42** (kelima ayat); juz **6** (kelima ayat). **Tidak ada halaman, rukuk, atau rubʿ baru di rentang ini.** (D-7413)

## §4 Morfologi (QAC Leeds)

70/70 kata dimorfologi (bad = []). Mismatch fungsi-vs-akar: **[]**; mismatch kata-vs-tokenline: **[]** (sesudah koreksi `bil-ḥaqi`, lihat bawah). **45 berkonten (37 TERVALIDASI + 8 DRAF) + 25 fungsi = 70.** Per ayat: 166 — 10 berkonten (8 T + 2 D) + 3 fungsi; 167 — 7 (6 T + 1 D) + 4; 168 — 7 (6 T + 1 D) + 5; 169 — 6 (5 T + 1 D) + 5; 170 — 15 (12 T + 3 D) + 8. **29 akar berbeda; 32 lema; 3 akar berlema ganda** (sh-h-d: *shahida*/*shahīd*; ʿ-l-m: *ʿilm*/*ʿalīm*; ḍ-l-l: *ḍalla*/*ḍalāl*). (D-7414)

**Daftar akar:** b-ʿ-d, gh-f-r, h-d-y, j-y-ʾ, k-f-r, k-f-y, k-w-n, kh-l-d, kh-y-r, m-l-k, n-w-s, n-z-l, r-b-b, r-s-l, s-b-l, s-m-w, sh-h-d, y-s-r, ʾ-b-d, ʾ-l-h, ʾ-m-n, ʾ-r-ḍ, ʿ-l-m, ḍ-l-l, ḥ-k-m, ḥ-q-q, ṣ-d-d, **ṭ-r-q**, ẓ-l-m.

**Daftar lema:** Allāh, abad, anzala, arḍ, baʿīd, ghafara, hadā, jāa, kafara, kafā, khayr, khālid, kāna, malak, nās, rabb, rasūl, sabīl, samāwāt, shahida, shahīd, yasīr, ʾāmana, ʿalīm, ʿilm, ḍalla, ḍalāl, ḥakīm, ḥaqq, ṣadda, **ṭarīq**, ẓalama. (D-7415)

### Tabel per lokus (kata | lema | kelas | status)

| Lokus | Kata | Lema | Kelas | Status |
|---|---|---|---|---|
| 166:1 | lākini | — | AMD | fungsi |
| 166:2 | l-lahu | Allāh | PN | DRAF |
| 166:3 | yashhadu | shahida | V | TERVALIDASI |
| 166:4 | bimā | — | P | fungsi |
| 166:5 | anzala | anzala | V | TERVALIDASI |
| 166:6 | ilayka | — | P | fungsi |
| 166:7 | anzalahu | anzala | V | TERVALIDASI |
| 166:8 | biʿil'mihi | ʿilm | N | TERVALIDASI |
| 166:9 | wal-malāikatu | malak | N | TERVALIDASI |
| 166:10 | yashhadūna | shahida | V | TERVALIDASI |
| 166:11 | wakafā | kafā | V | TERVALIDASI |
| 166:12 | bil-lahi | Allāh | PN | DRAF |
| 166:13 | shahīdan | shahīd | N | TERVALIDASI |
| 167:1 | inna | — | ACC | fungsi |
| 167:2 | alladhīna | — | REL | fungsi |
| 167:3 | kafarū | kafara | V | TERVALIDASI |
| 167:4 | waṣaddū | ṣadda | V | TERVALIDASI |
| 167:5 | ʿan | — | P | fungsi |
| 167:6 | sabīli | sabīl | N | TERVALIDASI |
| 167:7 | l-lahi | Allāh | PN | DRAF |
| 167:8 | qad | — | CERT | fungsi |
| 167:9 | ḍallū | ḍalla | V | TERVALIDASI |
| 167:10 | ḍalālan | ḍalāl | N | TERVALIDASI |
| 167:11 | baʿīdan | baʿīd | ADJ | TERVALIDASI |
| 168:1 | inna | — | ACC | fungsi |
| 168:2 | alladhīna | — | REL | fungsi |
| 168:3 | kafarū | kafara | V | TERVALIDASI |
| 168:4 | waẓalamū | ẓalama | V | TERVALIDASI |
| 168:5 | lam | — | NEG | fungsi |
| 168:6 | yakuni | kāna | V | TERVALIDASI |
| 168:7 | l-lahu | Allāh | PN | DRAF |
| 168:8 | liyaghfira | ghafara | V | TERVALIDASI |
| 168:9 | lahum | — | P | fungsi |
| 168:10 | walā | — | CONJ | fungsi |
| 168:11 | liyahdiyahum | hadā | V | TERVALIDASI |
| 168:12 | ṭarīqan | ṭarīq | N | TERVALIDASI |
| 169:1 | illā | — | EXP | fungsi |
| 169:2 | ṭarīqa | ṭarīq | N | TERVALIDASI |
| 169:3 | jahannama | — | PN | fungsi |
| 169:4 | khālidīna | khālid | N | TERVALIDASI |
| 169:5 | fīhā | — | P | fungsi |
| 169:6 | abadan | abad | T | TERVALIDASI |
| 169:7 | wakāna | kāna | V | TERVALIDASI |
| 169:8 | dhālika | — | DEM | fungsi |
| 169:9 | ʿalā | — | P | fungsi |
| 169:10 | l-lahi | Allāh | PN | DRAF |
| 169:11 | yasīran | yasīr | N | TERVALIDASI |
| 170:1 | yāayyuhā | — | VOC | fungsi |
| 170:2 | l-nāsu | nās | N | DRAF |
| 170:3 | qad | — | CERT | fungsi |
| 170:4 | jāakumu | jāa | V | TERVALIDASI |
| 170:5 | l-rasūlu | rasūl | N | TERVALIDASI |
| 170:6 | bil-ḥaqi | ḥaqq | N | TERVALIDASI |
| 170:7 | min | — | P | fungsi |
| 170:8 | rabbikum | rabb | N | TERVALIDASI |
| 170:9 | faāminū | ʾāmana | V | TERVALIDASI |
| 170:10 | khayran | khayr | ADJ | TERVALIDASI |
| 170:11 | lakum | — | P | fungsi |
| 170:12 | wa-in | — | REM | fungsi |
| 170:13 | takfurū | kafara | V | TERVALIDASI |
| 170:14 | fa-inna | — | RSLT | fungsi |
| 170:15 | lillahi | Allāh | PN | DRAF |
| 170:16 | mā | — | REL | fungsi |
| 170:17 | fī | — | P | fungsi |
| 170:18 | l-samāwāti | samāwāt | N | TERVALIDASI |
| 170:19 | wal-arḍi | arḍ | N | TERVALIDASI |
| 170:20 | wakāna | kāna | V | TERVALIDASI |
| 170:21 | l-lahu | Allāh | PN | DRAF |
| 170:22 | ʿalīman | ʿalīm | N | TERVALIDASI |
| 170:23 | ḥakīman | ḥakīm | ADJ | TERVALIDASI |

### Akar baru

**ṭ-r-q — AKAR BARU.** 0-hit pola eksak `| ṭ-r-q |` atas seluruh 856 berkas .md di hidden_files. Lema *ṭarīq* (N, TERVALIDASI): 168:12 *ṭarīqan*, 169:2 *ṭarīqa*. Total akar lab 648 → **649 (639 TERVALIDASI, 10 DRAF)**. (D-7416)

### Lokus DRAF

**8 lokus DRAF, semuanya DRAF-akar:** 166:2 ʾ-l-h, 166:12 ʾ-l-h, 167:7 ʾ-l-h, 168:7 ʾ-l-h, 169:10 ʾ-l-h, 170:2 n-w-s, 170:15 ʾ-l-h, 170:21 ʾ-l-h (ʾ-l-h ×7, n-w-s ×1). Tidak ada DRAF-bentuk/lema baru di rentang ini (kontras: *qablika* dan *aṣ-ṣalāh* pada 4:161–165). (D-7417)

### Saksi ẓarf

**Saksi ẓarf baru: TIDAK ADA. Bebas berikutnya tetap 153.** Tidak ada lokus LOC di rentang ini; *idh* (D-1509) tidak terpicu. (D-7418)

### Bukan saksi

*abadan* 169:6 (T, lema *abad*) adalah kata berkonten, **bukan saksi** — mengikuti preseden D-7319/D-7320 (T → berkonten, LOC → saksi) dan preseden *baʿda* 165:10. Lema *abad* T sudah TERVALIDASI sebelumnya (57:13, 122:13). (D-7419)

### Lema tanpa preseden dan kelas partikel

**Lema tanpa preseden: ṭarīq.** Lema lain sudah ada preseden di tabel morfologi rentang lalu: *malak* (m-l-k, N; 97:4), *shahida* V (15:11), *shahīd* N (33:19), *ghafara* V (48:4), *ḍalla* V / *ḍalāl* N, *baʿīd* ADJ (60:30), *kafara* V, *ʿilm* N (157:28, 162:4), *ʿalīm* N, *anzala* V, *ṣadda* V (55:7), *ẓalama* V (40:4), *hadā* V (88:12), *kafā* V, *khālid* N, *abad* T (57:13, 122:13), *yasīr* N (30:13), *samāwāt* N TERVALIDASI (126:4, 131:4 — lema *samāwāt*, bukan *samāʾ*), *khayr* ADJ (170:10), *jāa* V (41:3), *ḥaqq* N, *rabb* N, *ʾāmana* V, *arḍ* N, *ḥakīm* ADJ, *nās* N DRAF (§11 A2), *rasūl* N, *sabīl* N, *kāna* V, *Allāh* PN DRAF. (D-7420)

**Kelas partikel dan catatan D-7271:**

- *illā* 169:1 → **EXP** (kelas fungsi EXP sudah ada di lab). *fa-inna* 170:14 → **RSLT** (tag pertama QAC). *wa-in* 170:12 → **REM** (tag pertama QAC). *walā* 168:10 → **CONJ** (tag pertama QAC). *yāayyuhā* 170:1 → **VOC** fungsi (preseden 1:1, 19:1, 29:1, 43:1, 47:1, 59:1, 71:1, 73:13, 94:1, 109:1, 135:1, 136:1, 144:1). *jahannama* 169:3 → **PN** fungsi (nama diri, tanpa akar). *lākini* 166:1 → **AMD** (preseden 162:1, D-7372 butir 5).
- Kata berkonten berawalan partikel memakai kelas konten (aturan D-7271): *wakafā* V 166:11, *waṣaddū* V 167:4, *waẓalamū* V 168:4, *liyaghfira* V 168:8, *liyahdiyahum* V 168:11, *faāminū* V 170:9, *wakāna* V 169:7 dan 170:20, *biʿil'mihi* N 166:8, *wal-malāikatu* N 166:9, *bil-ḥaqi* N 170:6, *wal-arḍi* N 170:19.
- **Koreksi transliterasi 170:6:** jalan pertama skrip menghasilkan *bil-ḥaqqi*, sedangkan tokenline QAC adalah *bil-ḥaqi* (tanpa dobel). Mengikuti preseden 105:5 (bentuk QAC dipakai di transliterasi dan tabel), tabel diubah ke *bil-ḥaqi* dan skrip parse diulang → mismatch kata-vs-tokenline **[]**.
- **Catatan preseden lama:** tabel morfologi rentang lalu memberi *kafā* kelas REM/CONJ (4:6:35, 4:45:4, 4:45:7, 4:50:7), *hadā* kelas CONJ (4:26:5, 4:68:1), dan *ghafara* kelas REM (4:48:8, 4:116:8). Rentang ini memakai V untuk ketiganya sesuai D-7271. Preseden lama adalah inkonsistensi pra-D-7271 (seperti FUT 122:5) — **tidak ditulis ulang surut**; lihat §9.2 butir 2 untuk pertanyaan koordinator. (D-7421)

**Hitungan kelas:** berkonten — V 18, N 16, ADJ 3, PN 7, T 1 (total 45); fungsi — AMD 1, P 9, ACC 2, REL 3, CERT 2, NEG 1, CONJ 1, EXP 1, PN 1, DEM 1, VOC 1, REM 1, RSLT 1 (total 25). (D-7422)

## §5 Tafsir

### §5.1 Hamka (Tafsir Al-Azhar) — penuh, 5 segmen

Total proper: **RAW 37.829 / NORM 36.954 kar**. Halaman ≈1563–1576. Artefak 1 kar tetap ada (iris NORM 1 kar lebih panjang daripada norm(iris RAW) pada kelima segmen — perbedaan spasi di awal, seperti rentang lalu). Footer di dalam proper TIDAK dikurangkan, sesuai preseden (footer "1564" di proper segmen 168; "1567/1568" di dalam blok matn-maju segmen 168; "1570/1572/1574" di proper segmen 169; "1576" di proper segmen 170).

**Segmen 166 — tafsir ayat 168** (D-7423). RAW (2333182, 2334083) / NORM (2277087, 2277966). Total RAW 901 / NORM 878; ekor RAW 49 / NORM 48; header 0; proper RAW 852 / NORM 830. Kepala: "Mereka telah kufur, jiwa mereka telah terpesong dari jalan Allah ke jalan syaitan…". Isi (ringkas): ayat 167 masih ada harapan surut — tetapi kufur yang diikuti aniaya membuat jalan ampunan sukar didapat; doa orang yang dianiaya tidak terhalang dinding apa pun; hadis Shahih "Takutlah kamu akan doa orang yang dianiaya, karena sesungguhnya tidaklah ada di antaranya dengan Tuhan suatu dindingpun" — rujukan hadisnya garbled OCR (40 kar) sebelum kutipan. Ekor: matn 169 "“Kecuali jalan ke jahannam.” (pangkal ayat 169)."

**Segmen 167 — tafsir ayat 169** (D-7424). RAW (2334083, 2336332) / NORM (2277966, 2280168). Total RAW 2.249 / NORM 2.201; ekor RAW 44 / NORM 44; header 34: "Surat An-Nisa' (Ayat 167-170) 1563" (di RAW 2334585, di dalam segmen); proper RAW 2.171 / NORM 2.123. Isi (ringkas): jalan ke Jahanam adalah akibat yang wajar bagi orang yang menuju ke sana — orang yang mengingkarinya menipu diri sendiri; *abadan* dibahas: ar-Raghib al-Isfahani — abad = kekal dalam satu keadaan, tidak berubah dan tidak rusak; sebagian ahli tafsir: kekal lama sekali, bukan tanpa kesudahan; penulis tidak berbonceng (tidak menghukumi); "Dan adalah yang demikian itu atas Allah, sesuatu yang semudah-mudahnya" (ujung ayat 169). Ekor: matn 170 "“Wahai sekalian manusia! (pangkal ayat 170)."

**Segmen 168 — tafsir ayat 170** (D-7425). RAW (2336332, 2347885) / NORM (2280168, 2291382). Total RAW 11.553 / NORM 11.213; ekor RAW 159 / NORM 157; header 30: "(Ayat 170) 1565" (di RAW 2340238); proper RAW 11.364 / NORM 11.026. Isi (ringkas): seruan kepada seluruh manusia yang berakal — siapa saja yang berakal dan telah mengetahui rasul ini wajib tunduk dan taat; *al-Rasūl* dengan alif-lam al-'ahdi adalah Nabi yang ditunggu-tunggu; Ulangan 18:15; Yohanes 1:19–21 (tiga sosok yang ditunggu: Kristus, Eliyas, "Nabi itu"); Muhammad lebih menyerupai Musa daripada Isa; "Kebenaran adalah salah satu dari nama Allah (Al-Haq)"; Yahudi menolak Muhammad karena dengki, bukan karena ketiadaan bukti; Nasrani dengan kitabnya mengakui Nabi itu, tetapi Orientalisme/Missie/Zending menyebar fitnah dan memalsukan sejarah (contoh: "Mahound" dari Tarfagant, cerita Bapa Pendeta); Perang Salib; Yahudi menaklukkan dunia dengan uang; "Dan adalah Allah itu Maha Tahu, lagi Bijaksana" (ujung ayat 170). Segmen ini mengandung **blok kutipan-maju matn 171–173** (1.879 kar) — lihat D-7429. Ekor: matn 171 "“Wahai Ahlul-Kitab! Janganlah kamu berlebih-lebihan pada agama kamu, dan janganlah kamu berkata atas nama Allah kecuali yang sebenarnya. (pangkal ayat 171)."

**Segmen 169 — tafsir ayat 171** (D-7426). RAW (2347885, 2369908) / NORM (2291382, 2312976). Total RAW 22.023 / NORM 21.593; ekor RAW 108 / NORM 107; header 4 × 30 = 120: "(Ayat 171) 1569" (RAW 2349386), "(Ayat 171) 1571" (RAW 2355133), "(Ayat 171) 1573" (RAW 2361219), "(Ayat 172) 1575" (RAW 2367562 — header ayat 172 di dalam tafsir 171); proper RAW 21.795 / NORM 21.366. **Segmen terpanjang di rentang ini** — dan lebih dari 2,7 kali lipat segmen terpanjang rentang lalu (162: 8.130 RAW). Isi (ringkas): teguran *ghuluw* (berlebih-lebihan dalam agama) kepada Ahlul-Kitab, khususnya Nasrani yang menuhankan Isa; sindiran bagi umat Muhammad agar tidak berlebih-lebihan meninggikan Nabi Muhammad; hadis Bukhari dari Umar bin Khathab ("Janganlah kamu angkat-angkat aku…") dan hadis Ahmad bin Hanbal (Hasan bin Musa ← Hammad bin Salamah ← Tsabit al-Bunany ← Anas bin Malik); syair Burdah al-Bushairi; Kejadian 6:6; Isa hanya Rasulullah, *kalimat Kun*, dan Roh — bukan Tuhan, bukan anak Tuhan; Maryam 19:21; Ruhul-Qudus = Jibril (al-Qadr, an-Naba'); Matius 1:18; Lukas 1:35, 1:43 (diduga salah nomor — lihat D-7431), 1:37; "janganlah kamu katakan: Tiga" — tiga oknum satu zat; kutipan Ibnu Katsir (sepuluh orang Nasrani datang, sebelas jawaban); sekte-sekte Nasrani (Nastouriyah, Ya'kubiyah, Malkaniyah); Paus Paulus VI dan gerakan ekumenisme; kisah April 1956 di Cianjur (istri Sanusi, sopir truk, Kampung Kidul Cianjur — bayi perempuan dengan perut membengkak; usia 3 bulan dioperasi dokter Belanda Dr. H.G.R. Held di RS Ludwina, Bunut Sukabumi — rumah sakit Kristen; di dalam perut bayi itu ditemukan anak yang lengkap dengan tangan dan kaki) — dipakai sebagai bantahan terhadap ketuhanan Isa; "Dan cukuplah dengan Allah menjadi Pelindung" (ujung ayat 171). Ekor: matn 172 "“Sekali-kali tidaklah akan merasa malu Almasih itu bahwa dia menjadi hamba dari Allah. (pangkal ayat 172)."

**Segmen 170 — tafsir ayat 172** (D-7427). RAW (2369908, 2371715) / NORM (2312976, 2314742). Total RAW 1.807 / NORM 1.765; ekor RAW 160 / NORM 156; header 0; proper RAW 1.647 / NORM 1.609. Isi (ringkas): Isa dipuji oleh Nabi Muhammad sebagai hamba yang shalih dari Allah; malaikat-malaikat yang telah dihampirkan pun tidak malu beribadat — maka yang malu dan sombong beribadat akan dikumpulkan semuanya kepada-Nya; "Maka Dia akan mengumpulkan mereka kepadaNya, sekaliannya" (ujung ayat 172). Ekor: matn 173 "“Maka adapun orang-orang yang beriman dan beramal yang shalih, (pangkal ayat 173)."

Matn ayat berikut dimulai RAW: matn 169 di 2334034; matn 170 di 2336288; matn 171 di 2347726; matn 172 di 2369800; matn 173 di 2371555.

**Tag-tag di wilayah QS 4 (RAW 2333182–2371715)** (D-7428): "(pangkal ayat 168)" **0×**; "(ujung ayat 168)" **0×** — kedua tag hanya ada di wilayah QS 3 (satu-satunya kemunculan "(ujung ayat 168)" di seluruh berkas adalah RAW 782942, wilayah QS 3); "(pangkal ayat 169)" 1× (2334064); "(ujung ayat 169)" 1× (2335292); "(pangkal ayat 170)" 1× di wilayah ini (2336313; kemunculan ke-2 di seluruh berkas adalah QS 3, RAW 789351); "(ujung ayat 170)" 1× di wilayah ini (2345261; ke-2 adalah QS 3, RAW 789666); "(pangkal ayat 171)" 1× (2347866); "(ujung ayat 171)" 1× (2365868); "(pangkal ayat 172)" 1× di wilayah ini (2369889; ke-2 adalah QS 3, RAW 792022); "(ujung ayat 172)" 1× di wilayah ini (2371096); "(pangkal ayat 173)" 1× di wilayah ini (2371696; ke-2 adalah QS 3, RAW 800937); "(ujung ayat 173)" **0×** di wilayah ini dan di seluruh berkas; "(ayat 168)." 1× (2333171); "(ayat 173)." 1× (2373454 — di luar rentang ini, di dalam tafsir 173). Tidak ditemukan tag terbelah baris untuk 168–172 dalam bentuk belah apa pun (semua cek varian belah 0×). Ketidakadaan "(pangkal ayat 168)" dan "(ujung ayat 168)" di wilayah QS 4 adalah temuan (T8), bukan kekeliruan batas: segmen 165 (rentang lalu) ditutup dengan jangkar alternatif "(ayat 168).", mengikuti preseden D-7379.

**Blok kutipan-maju matn 171–173 + garbled** (D-7429). Segmen 168 (tafsir ayat 170) mengandung blok kutipan-maju matn ayat 171–173: dari "(171) Wahai Ahlul-Kitab!…" (norm rel 9177) sampai ekor (norm rel 11056) = **1.879 kar norm** di dalam proper — mencakup matn ayat 171–173 dan catatan-catatan kaki. Di dalam blok itu terdapat garbled OCR **516 kar**: bentang A 65 kar ("5-72. ag Ee Gg ra kamu berlebih-lebihan pada Y; Kap 3 I y e TPE, ") dan bentang B 451 kar (dari "1567 E -ù Z 7s z - 22 o 9o a e oi ERE A et Puspa Per A Pan Pa 2 mA cat 33 20 Lupa Ya Ks 033 a P5 a jan e Ja úL Yan ten o j Pa # P Pa cap a KÍN Y Pad »3- 24 > -27 SA A za 0 Ie 2203 lgx Szala) Kena pe " sampai "…253 mereka siapapun pelindung, ") — termasuk fragmen footer 1567/1568 dan footer 1568 yang utuh. Per preseden D-7380, blok ini adalah bentang matn-maju di dalam proper, **BUKAN derau**; derau Hamka = 0 (fragmen garbled adalah bagian dari blok matn, dicatat terpisah). Garbled lain di rentang ini: segmen 166 — 40 kar garbled OCR ("biza I 194 19 241. 9 pu ENG SEE EN 3 3) ") sebelum kutipan hadis tentang doa orang yang dianiaya (rujukan hadisnya tidak terbaca); segmen 169 — fragmen garbled kecil: kutipan Arab hadis Bukhari 26 kar ("WAS KN AN, se A, 2g 5 Wiis"), bait Burdah 20 kar ("LCL ELKI d i p aNG s"), dan "Ruhul-@udus"/"Ruhul-@Gudus" (4× — huruf Q terbaca "@").

**Rujukan Hamka BENAR** (D-7430). Qur'an (terverifikasi dari Tanzil): Maryam 19:21 (segmen 169 — "qāla kadhālika qāla rabbuki huwa ʿalayya hayyinun…" = "Yang begitu bagiKu adalah perkara mudah" ✓); internal "(ujung ayat 169)" ✓ ("wa-kāna dhālika ʿalā l-lahi yasīran"); "(ujung ayat 170)" ✓ ("wa-kāna l-lahu ʿalīman ḥakīman"); "(ujung ayat 171)" ✓ ("wa-kafā billāhi wakīlan" — "Dan cukuplah dengan Allah menjadi Pelindung"); "(ujung ayat 172)" ✓ (pengumpulan semua hamba). Alkitab (dikutip/diparafrasa; isi sesuai teks Terjemahan Baru daring — SABDA/bible.com — BUKAN terverifikasi cetak): Ulangan 18:15 ✓; Yohanes 1:19–21 ✓ (19 "Siapakah engkau?", 20 "Aku ini bukanlah Kristus itu", 21 "Engkaukah Eliyas? … Engkaukah Nabi itu? Bukan"); Kejadian 6:6 ✓ ("Tuhan Allah pernah menyesal…"); Matius 1:18 ✓; Lukas 1:35 ✓ ("Roh Kudus akan turun atasmu dan kuasa Allah Yang Mahatinggi akan menaungi engkau"); Lukas 1:37 ✓ ("Sebab bagi Allah tidak ada yang mustahil").

**Rujukan Hamka DIDUGA SALAH NOMOR — Lukas 1:43** (D-7431). Segmen 169: "Dan Lukas menuliskan lagi pada ayat 43, bahwa hampir bersamaan dengan itu, Elisabeth yang selama ini dalam keadaan mandul, dan suaminya Zakariyapun sudah amat tua, diapun telah mengandung pula, dan diri Elisabeth itupun dipenuhi oleh Ruhul-Gudus." Isi yang disebutkan TIDAK ada di Lukas 1:43 — teks TB Lukas 1:43 adalah "Siapakah aku ini sampai ibu Tuhanku datang mengunjungi aku?" (sapaan Elisabeth kepada Maryam — isi berbeda). Isi yang disebutkan Hamka ada di dua tempat: Lukas 1:36 ("Elisabet, sanakmu itu, ia pun sedang mengandung seorang anak laki-laki pada hari tuanya… yang disebut mandul itu") dan Lukas 1:41 ("Elisabet pun penuh dengan Roh Kudus"). Pola D-5958/D-7382 (rujukan diduga salah nomor); verifikasi cetak = butir manusia (pola D-13/D-14). Sumber: hasil pencarian alkitab.sabda.org (Luk 1:8–80 TB) dan bible.com (LUK.1.36–48, LUK.1.40–56), 2026-12-02. Hamka '177 ayat' 0× di wilayah ini (1× di seluruh berkas — kasus muqaddimah Ali 'Imran, bukan di sini).

### §5.2 Mishbah (Quraish Shihab) — TIDAK ADA

**Mishbah TIDAK ADA untuk rentang ini.** `mishbah2.txt` len 1.385.717, berakhir di tengah AYAT 153 (D-5330). Tidak ada satu pun blok Mishbah untuk 166–170 di sumber lokal — bagian ini dicatat **KOSONG / TIDAK ADA**, tidak diisi dari tafsir lain. Hit 'AYAT 166' (1×, posisi 603090), 'AYAT 168' (1×, posisi 610221), 'AYAT 169' (1×, posisi 613053) di `mishbah2.txt` semuanya wilayah QS 3 (Ali 'Imran, konteks "AYAT 166-167", "AYAT 168", "AYAT 169-170"); 'AYAT 167' 0×, 'AYAT 170' 0×. Celah primer Mishbah QS 4:142–147 tetap TERBUKA (tindak lanjut manusia: cari cetakan/PDF lain Mishbah jilid 2, folio 618–625). (D-7432)

**F-334 = 95 (TETAP; TIDAK TERUKUR untuk rentang ini — BUKAN +0).** Tidak ada blok Mishbah yang dapat diukur. (D-7433)

### §5.3 Tafsir Tahlili Kemenag (surahquran)

| Ayat | Kar | Kata | Kar Arab |
|---|---|---|---|
| 4:166 | 1.464 | 203 | 35 |
| 4:167 | 1.494 | 211 | 0 |
| 4:168 | 1.412 | 192 | 0 |
| 4:169 | 1.412 | 192 | 0 |
| 4:170 | 2.492 | 345 | 49 |
| **Total (dengan ganda)** | **8.274** | **1.143** | **84** |
| **Total (tanpa ganda 168/169)** | **6.862** | **951** | **84** |

**TEMUAN — Tahlili 168 = 169 (blok gabungan):** surahquran menyajikan blok Tahlili 168–169 yang sama (1.412 kar) secara identik di kedua halaman ayat — Kemenag memperlakukan 168–169 sebagai satu unit tafsir. Terverifikasi dengan membaca HTML mentah kedua halaman. Per-ayat di atas dilaporkan sebagaimana ter-parse, dan total tanpa hitung-ganda dicatat terpisah (6.862 kar / 951 kata). (D-7434)

Ringkasan isi Tahlili (kata sendiri): 166 — kendati ahli kitab itu tidak mengakuinya, cukuplah Allah menjadi saksi atas kebenaran Al-Qur'an yang diturunkan kepada Muhammad, diturunkan dengan ilmu-Nya, dan para malaikat pun menjadi saksi (merujuk an-Nisa' 4:162 dan al-An'am 6:38); 167 — orang-orang yang kafir dan menghalang-halangi manusia dari jalan Allah telah sesat sejauh-jauhnya, tidak ada yang dapat memberi petunjuk kecuali Allah; 168–169 — orang-orang yang kafir dan menganiaya diri mereka sendiri tidak akan diampuni Allah dan tidak akan ditunjuki jalan (yang lurus) kecuali jalan ke neraka Jahanam, kekal di dalamnya selama-lamanya, dan hal itu mudah bagi Allah; 170 — wahai manusia, sungguh telah datang rasul dengan membawa kebenaran dari Tuhanmu, maka berimanlah — itu lebih baik bagimu; jika kamu kafir, sesungguhnya milik Allah-lah apa yang di langit dan di bumi; Allah Maha Mengetahui lagi Mahabijaksana (merujuk al-Anbiya' 21:107 — Muhammad diutus sebagai rahmat bagi seluruh alam). Rujukan Tahlili 2 BENAR (D-7436): al-An'am 6:38 (166 — "mā farraṭnā fī al-kitābi min shayʾin" ✓), al-Anbiya' 21:107 (170 — "wa-mā arsalnāka illā raḥmatan lil-ʿālamīn" ✓, ayat utuh).

### §5.4 Wajiz (surahquran)

| Ayat | Kar | Kata |
|---|---|---|
| 4:166 | 353 | 47 |
| 4:167 | 243 | 31 |
| 4:168 | 388 | 54 |
| 4:169 | 388 | 54 |
| 4:170 | 574 | 80 |
| **Total (dengan ganda)** | **1.946** | **266** |
| **Total (tanpa ganda 168/169)** | **1.558** | **212** |

Sama seperti Tahlili: Wajiz 168 = 169 (388 kar, blok gabungan yang sama di kedua halaman). (D-7434)

Ringkasan isi Wajiz (kata sendiri): 166 — Allah menjadi saksi atas apa yang diturunkan kepada Muhammad dengan ilmu-Nya; para malaikat pun menyaksikan; cukuplah Allah sebagai saksi; 167 — orang-orang kafir yang menghalangi orang lain dari jalan Allah telah sesat sejauh-jauhnya; 168–169 — orang-orang yang kafir dan zalim tidak akan diampuni dan tidak ditunjuki jalan kecuali jalan ke neraka Jahanam, kekal di dalamnya selama-lamanya, dan yang demikian itu mudah bagi Allah; 170 — wahai manusia, telah datang rasul kepadamu dengan membawa kebenaran dari Tuhanmu, maka berimanlah — itu lebih baik bagimu; jika kamu kafir, milik Allah-lah apa yang di langit dan di bumi; Allah Maha Mengetahui lagi Mahabijaksana.

### §5.5 Jalalayn (surahquran)

| Ayat | Kar | Kata |
|---|---|---|
| 4:166 | 325 | 52 |
| 4:167 | 292 | 42 |
| 4:168 | 283 | 43 |
| 4:169 | 256 | 43 |
| 4:170 | 548 | 89 |
| **Total** | **1.704** | **269** |

Ringkasan isi Jalalayn (kata sendiri): 166 — orang-orang Yahudi itu telah mendustakan apa yang diturunkan kepadamu, tetapi Allah menjadi saksi atas Al-Qur'an yang diturunkan-Nya kepadamu dengan ilmu-Nya; para malaikat pun menjadi saksi; cukuplah Allah sebagai saksi (malaikat disebut 2×); 167 — orang-orang yang kafir dan menghalang-halangi manusia dari jalan Allah telah sesat sejauh-jauhnya; 168 — orang-orang yang kafir dan berbuat zalim tidak akan diampuni Allah dan tidak ditunjuki jalan; 169 — kecuali jalan ke neraka Jahanam, mereka kekal di dalamnya selama-lamanya, dan hal itu mudah bagi Allah; 170 — wahai manusia, telah datang rasul kepadamu dengan membawa kebenaran dari Tuhanmu, maka berimanlah — itu lebih baik bagimu; jika kamu kafir, sesungguhnya milik Allah-lah apa yang di langit dan di bumi; Allah Maha Mengetahui lagi Mahabijaksana. (D-7434)

### §5.6 Mokhtasar (surahquran)

| Ayat | Kar | Kata |
|---|---|---|
| 4:166 | 510 | 74 |
| 4:167 | 133 | 15 |
| 4:168 | 341 | 46 |
| 4:169 | 203 | 30 |
| 4:170 | 862 | 121 |
| **Total** | **2.049** | **286** |

Ringkasan isi Mokhtasar (kata sendiri): 166 — Allah menyaksikan apa yang diturunkan kepada Muhammad, dan para malaikat pun menyaksikan; cukuplah Allah sebagai saksi (malaikat disebut 1×); 167 — orang-orang yang kafir dan menghalang-halangi manusia dari jalan Allah telah sesat sejauh-jauhnya; 168 — orang-orang yang kafir dan zalim tidak akan diampuni Allah dan tidak ditunjuki jalan; 169 — kecuali jalan ke neraka Jahanam, mereka kekal di dalamnya selama-lamanya, dan hal itu mudah bagi Allah; 170 — wahai manusia, telah datang rasul kepadamu dengan membawa kebenaran dari Tuhanmu, maka berimanlah — itu lebih baik bagimu; jika kamu kafir, sesungguhnya milik Allah-lah apa yang di langit dan di bumi; Allah Maha Mengetahui lagi Mahabijaksana. (D-7434)

### §5.7 D-1472 — Terjemahan Shihab vs Muntakhab (surahquran)

**D-1472 = 404/404 strong** (399 + 5). Normalizer diperluas D-7237 diterapkan (kupas koma penutup `,` di samping `.?! " ' ’` dan spasi).

| Ayat | Shihab kar | Muntakhab kar | Kata | Verbatim | Strong-new | Strong-old | Rasio Shihab/R33 |
|---|---|---|---|---|---|---|---|
| 4:166 | 334 | 335 | 45 | False | True | True | 1,7487 |
| 4:167 | 170 | 171 | 22 | False | True | True | 1,3178 |
| 4:168 | 377 | 378 | 49 | False | True | True | 2,2988 |
| 4:169 | 136 | 137 | 21 | False | True | True | 1,2143 |
| 4:170 | 636 | 637 | 92 | False | True | True | 1,9813 |
| **Total** | **1.653** | **1.658** | **229** | | | | |

Shihab total 1.653 kar / 229 kata; Muntakhab total 1.658 kar / 229 kata. Muntakhab +1 kar tiap ayat (titik penutup). "( 1)" 0×. Kelima ayat strong juga di bawah normalizer lama (strong-old True). Rasio Shihab vs R33 dihitung terhadap R33: 334/191 = 1,7487; 170/129 = 1,3178; 377/164 = 2,2988; 136/112 = 1,2143; 636/321 = 1,9813. (D-7437)

### §5.8 Asbab al-Nuzul

**Klaim asbab BARU: 0.** Hanya hit kausal ('sebab' sebagai alasan umum) dan 'diturunkan' = wahyu — bukan klaim asbab: Hamka 167 'sebab' ×1 kausal; Hamka 168 ×7; Hamka 169 ×10; Tahlili/Wajiz/Jalalayn/Shihab/Muntakhab hanya 'diturunkan' (wahyu) dan 'sebab' (kausal). **Klaim asbab Jalalayn 165 untuk 4:166 sudah dicatat di dossier 4:161–165 (D-7390)** — rentang ini hanya MERUJUK, tidak mencatat ulang sebagai temuan baru. (D-7438)

### §5.9 Qiraat

**Catatan varian qiraat: 0.** 0 hit untuk qiraat / kiraah / dibaca / bacaan / membaca / nasakh / menasakh di Hamka dan surahquran (Tahlili, Wajiz, Jalalayn, Mokhtasar, Shihab, Muntakhab). Nasakh: 0 klaim. Kontras dengan rentang lalu (3 catatan varian DRAF, D-7391). (D-7439)

**E8 tetap TERBUKA.** Hit 'malaikat' (substring) di Hamka: 0/0/2/5/6 = **13**; 'Jibril': 0/0/0/4/0 = **4**. ("Malaikat-malaikat" terhitung ganda sebagai substring.) Konteks: segmen 168 — 1 sebutan di dalam blok matn-maju (matn 171–172, "tidak pula Malaikat-malaikat yang telah dihampirkan"); segmen 169 — Ruh/Jibril kepada Maryam dan Elisabeth (Jibril menyampaikan kehendak Tuhan, "Malaikat bersama Roh turun" al-Qadr, "Roh dan Malaikat" an-Naba', "Malaikat Jibril datang kepada kedua perempuan itu"); segmen 170 — malaikat tidak malu beribadat ("Dan tidak pula Malaikat-malaikat yang telah dihampirkan", "Malaikat-malaikat itupun", "bersama dengan Malaikat-malaikat yang telah didekatkan"). Tidak satu pun menyangkut ujaran malaikat di 3:47. Tahlili 166 'malaikat' 1× + 'Jibril' 1× (para malaikat menyaksikan); Jalalayn 166 'malaikat' 2×; Mokhtasar 166 1×; Wajiz 166 1×. Semua bagian tafsir lain 0. (D-7440)

## §6 Temuan

- **T1 — Akar baru ṭ-r-q** (D-7416): 0-hit pola eksak atas 856 berkas .md; lema *ṭarīq* (N, TERVALIDASI): 168:12 *ṭarīqan*, 169:2 *ṭarīqa*. Total akar lab 648 → 649 (639 TERVALIDASI, 10 DRAF).
- **T2 — Blok kutipan-maju matn 171–173 di segmen Hamka 168** (D-7429): 1.879 kar norm di dalam proper (norm rel 9177–11056), termasuk garbled OCR 516 kar (bentang A 65 kar + bentang B 451 kar, termasuk fragmen footer 1567/1568). Per preseden D-7380: matn-maju di dalam proper, BUKAN derau; derau Hamka = 0.
- **T3 — Segmen Hamka 169 terpanjang di rentang ini** (D-7426): RAW 22.023 / NORM 21.593 (proper 21.795 / 21.366) — esai *ghuluw*, Trinitas, dan kisah Cianjur April 1956.
- **T4 — Tahlili/Wajiz 168–169 satu blok gabungan** (D-7434): blok Tahlili 1.412 kar dan Wajiz 388 kar disajikan identik di kedua halaman surahquran; Kemenag memperlakukan 168–169 sebagai satu unit tafsir. Total tanpa hitung-ganda: Tahlili 6.862 kar / 951 kata; Wajiz 1.558 kar / 212 kata.
- **T5 — Hamka Lukas 1:43 diduga salah nomor** (D-7431): isi yang disebutkan ada di Lukas 1:36 + 1:41 (pola D-5958/D-7382); verifikasi cetak = butir manusia.
- **T6 — Ilustrasi hidup D-5839/D-6039 via 170:4** (D-7412): normalisasi satu-arah U+0621→U+0654 akan merusak *jāakumu* (kedua sumber sepakat U+0621); normalisasi kedua sisi menyamakan kembali. Aturan hanya-per-lokus ditegaskan lagi.
- **T7 — Garbled OCR lain** (D-7429): segmen 166 — 40 kar garbled sebelum kutipan hadis tentang doa orang yang dianiaya (rujukan hadis tidak terbaca); segmen 169 — kutipan Arab hadis Bukhari 26 kar, bait Burdah 20 kar, dan "Ruhul-@udus"/"Ruhul-@Gudus" (4×, Q terbaca "@").
- **T8 — "(pangkal ayat 168)" dan "(ujung ayat 168)" tidak ada di wilayah QS 4** (D-7428): kedua tag hanya ada di wilayah QS 3 (RAW 782942 untuk "(ujung ayat 168)"); segmen 165 (rentang lalu) ditutup dengan jangkar alternatif "(ayat 168).", mengikuti preseden D-7379.
- **T9 — Mishbah TIDAK ADA; F-334 tidak terukur; qiraat 0** (D-7432, D-7433, D-7439).
- **T10 — Asbab 0 klaim baru** (D-7438): klaim Jalalayn 165 untuk 4:166 dirujuk ke D-7390, tidak dicatat ulang.

## §7 Qurano ringkas = Wajiz

Rasio ringkas vs Wajiz (difflib): 166: **0,8750** (355 vs 353); 167: **0,9677** (243 vs 243); 168: **0,9455** (390 vs 388); 169: **0,9455** (390 vs 388); 170: **0,9875** (574 vs 574). Perbedaan hanya tanda baca/spasi (contoh: qurano "Al-Qur'an" apostrof lurus vs Wajiz "Al-Qur’an" kurva; jarak koma). **Qurano ringkas = Wajiz**, seperti rentang-rentang lalu. Qurano ringkas 169 juga menduplikasi 168 (390 kar) — konsisten dengan blok gabungan (T4). (D-7435)

## §8 Paralelisme D-1503

**Tidak berubah:** D-1503 strip-rub 98 kelompok / 773 pasangan; keep-rub 97 kelompok / 772 pasangan. Kelima ayat membentuk kelompok ukuran-1 (tidak ada paralel ayat-penuh di rentang ini). Frasa unik per ayat (2-kata / 3-kata): 166: 8 / 9; 167: 1 / 3; 168: 3 / 4; 169: 3 / 4; 170: 4 / 9. Total **19 frasa 2-kata + 29 frasa 3-kata = 48 frasa unik**. Frasa unik 4+ terpanjang = ayat itu sendiri di tiap kasus (166: 13 kata; 167: 11; 168: 12; 169: 11; 170: 23).

**Tautan antar-ayat (dipilih yang bermakna; hitungan = jumlah ayat):**

- **166:** "bimā anzala" (14 ayat); "anzala ilayka" (12); "wakafā bil-lahi" (12 ayat); "bil-lahi shahīdan" (6); "bimā anzala ilayka" (5: 2:4, 4:60, 4:162, 4:166, 13:36); "wakafā bil-lahi shahīdan" ↔ 4:79, 48:28 (3); "ilayka anzalahu" ↔ 2:4 (2); "anzala ilayka anzalahu" ↔ 2:4 (2).
- **167:** "kafarū waṣaddū" (5: 4:167, 16:88, 47:1, 47:32, 47:34); "waṣaddū ʿan sabīli l-lahi" (5, himpunan yang sama); "alladhīna kafarū waṣaddū" (5); "kafarū waṣaddū ʿan" (5); "waṣaddū ʿan sabīli" (5); "l-lahi qad ḍallū" ↔ 6:140 (2); "qad ḍallū" (4); "ḍalālan baʿīdan" (4: 4:60, 4:116, 4:136, 4:167); "inna alladhīna kafarū" (18); "ʿan sabīli l-lahi" (23); "sabīli l-lahi" (65); "ʿan sabīli" (23).
- **168:** "lam yakuni l-lahu" ↔ 4:137 (2); "yakuni l-lahu liyaghfira" ↔ 4:137 (2); "l-lahu liyaghfira lahum" ↔ 4:137 (2); "liyaghfira lahum walā" ↔ 4:137 (2); "lam yakuni" (10 ayat); "yakuni l-lahu" ↔ 4:137 (2); "l-lahu liyaghfira" ↔ 4:137 (2); "liyaghfira lahum" ↔ 4:137 (2); "lahum walā" (4); "walā liyahdiyahum" ↔ 4:137 (2).
- **169:** "jahannama khālidīna" (7); "khālidīna fīhā" (40); "fīhā abadan" (11); "khālidīna fīhā abadan" (11); "jahannama khālidīna fīhā" (7); "wakāna dhālika ʿalā" ↔ 4:30, 33:19, 33:30 (4); "dhālika ʿalā l-lahi" (10); "ʿalā l-lahi yasīran" ↔ 4:30, 33:19, 33:30 (4); "wakāna dhālika" (5); "dhālika ʿalā" (12); "ʿalā l-lahi" (69 ayat); "l-lahi yasīran" (4).
- **170:** "yāayyuhā l-nāsu qad" (4: 4:170, 4:174, 10:57, 10:108); "l-nāsu qad jāakumu" (3: 4:170, 4:174, 10:108); "khayran lakum" ↔ 4:171 (2); "wa-in takfurū fa-inna" ↔ 4:131 (2); "takfurū fa-inna lillahi" ↔ 4:131 (2); "fa-inna lillahi mā" ↔ 4:131 (2); "lillahi mā fī" (11); "mā fī l-samāwāti" (38); "fī l-samāwāti wal-arḍi" (30); "l-samāwāti wal-arḍi wakāna" (3); "wal-arḍi wakāna l-lahu" (3); "wakāna l-lahu ʿalīman" (7); "l-lahu ʿalīman ḥakīman" (6); "yāayyuhā l-nāsu" (20); "l-nāsu qad" (5); "qad jāakumu" (7 ayat); "bil-ḥaqi min" ↔ 40:25 (2); "min rabbikum" (31); "lakum wa-in" (5); "wa-in takfurū" ↔ 4:131 (2); "takfurū fa-inna" (3); "fa-inna lillahi" (3); "lillahi mā" (14); "mā fī" (64); "fī l-samāwāti" (70); "l-samāwāti wal-arḍi" (133); "wal-arḍi wakāna" (3); "wakāna l-lahu" (40); "l-lahu ʿalīman" (7); "ʿalīman ḥakīman" (10).

**Frasa umum (bukan temuan):** "l-samāwāti wal-arḍi" (133 ayat), "alladhīna kafarū" (130 ayat), "inna alladhīna" (84), "ʿalā l-lahi" (72), "fī l-samāwāti" (71), "mā fī" (69), "sabīli l-lahi" (69), "wakāna l-lahu" (40), "khālidīna fīhā" (40), "mā fī l-samāwāti" (39), "min rabbikum" (31), "fī l-samāwāti wal-arḍi" (30), "ʿan sabīli" (24), "yāayyuhā l-nāsu" (20), "inna alladhīna kafarū" (18), "bimā anzala" (16), "lillahi mā" (14), "wakafā bil-lahi" (13), "anzala ilayka" (12), "dhālika ʿalā" (12), "lam yakuni" (11), "fīhā abadan" (11), "lillahi mā fī" (11), "khālidīna fīhā abadan" (11), "ʿalīman ḥakīman" (10), "dhālika ʿalā l-lahi" (10).

## §9 Penutup

Rentang 4:166–170 selesai: 70 token; 1 akar baru (ṭ-r-q, total 649); 8 lokus DRAF; saksi ẓarf 0 baru (bebas 153); F-334 tetap 95 tidak terukur; D-1472 = 404/404; D-1503 tidak berubah; Bimas gagal ke-74 (lubang 355); Bayna mati (md5 berubah lagi); Hamka 5 segmen (proper 37.829 RAW / 36.954 NORM); Mishbah TIDAK ADA; qiraat 0; asbab 0 klaim baru; E8 tetap TERBUKA. Nomor D D-7393–D-7440; berikutnya D-7441.

### §9.1 Putusan koordinator yang diminta (D-7393–D-7440)

| Nomor | Butir | Status diminta |
|---|---|---|
| D-7393–D-7397 | Teks Arab 166–170 (Tanzil, SHA-256 per ayat) | Terima |
| D-7398 | NTOK 13/11/12/11/23 = 70; kumulatif Surah 4 = 3.574; Juz 6 = 393; total lab 13.171 + 29 Fatihah | Terima |
| D-7399 | Transliterasi SKB 1987 (koreksi: l-lahu, l-lahi, l-nāsu, jāakumu, l-rasūlu, bil-ḥaqi, lillahi, l-samāwāti, biʿil'mihi, wal-malāikatu) | Terima |
| D-7400 | Waqf 6 (ۖ ×2, ۚ ×4); kumulatif 956; Surah 4 s.d. 4:170 = 250 | Terima |
| D-7401 | Codepoint per kata (total syaddah 25, dagger-alif 9, waslah 14, maddah 5, sukun 19, U+06DF 7, fathatan 9, U+06E2 1, U+06E5 1, U+06E6 1, U+0654 1, tatweel 1, U+0621 1) | Terima |
| D-7402 | Bimas gagal ke-74; lubang 355 ayat (350 + 5) | Terima |
| D-7403 | Bayna.co mati (404; md5 `45004659b92820112cd7af65f239e703` — berbeda lagi) | Terima |
| D-7404 | Saheeh 733 kar (176/101/127/96/233), 0 `<sup>` | Terima |
| D-7405 | R33 917 kar (191/129/164/112/321), 0 `<sup>` | Terima |
| D-7406 | Pra-2019 1.024 kar (236/126/169/121/372) | Terima |
| D-7407 | Rasio difflib R33 vs pra-2019: 0,1818 / 0,8966 / 0,7727 / 0,7429 / 0,6667 | Terima |
| D-7408 | Tanda akhir R33 vs pra-2019 sama semua (., ., ,, ., .) | Terima |
| D-7409 | §3.5 DRAF (R33 = redaksi ketiga, bukan Bimas 2019; verifikasi akhir menunggu Bimas hidup) | Terima |
| D-7410 | QC v4: kata-murni 5/5; strict 1/5 (hanya 168); 5/5 sesudah strip tatweel (tatweel QC 7 vs Tanzil 1) | Terima |
| D-7411 | AQC: strip-U+06ED saja 5/5; strip-06ED+06E2 5/5; +tatweel 5/5; residu [] semua ayat | Terima |
| D-7412 | Ilustrasi hidup D-5839/D-6039 via 170:4 (norm satu-arah U+0621→U+0654 merusak *jāakumu*; norm kedua sisi 5/5) | Terima |
| D-7413 | Mushaf: halaman 104, rukuk 84, hizb 11, rubʿ 42, juz 6 — tidak ada batas baru | Terima |
| D-7414 | Morfologi 70/70 (45 berkonten: 37 T + 8 D; 25 fungsi); mismatch [] | Terima |
| D-7415 | 29 akar; 32 lema; 3 akar berlema ganda (sh-h-d, ʿ-l-m, ḍ-l-l) | Terima |
| D-7416 | **Akar baru ṭ-r-q** (0-hit `\| ṭ-r-q \|` atas 856 berkas .md); total akar lab 648 → **649** (639 TERVALIDASI, 10 DRAF) | Terima |
| D-7417 | Lokus DRAF 8 (ʾ-l-h ×7, n-w-s ×1); semuanya DRAF-akar | Terima |
| D-7418 | Saksi ẓarf baru: TIDAK ADA; bebas berikutnya tetap 153 | Terima |
| D-7419 | Bukan saksi: *abadan* 169:6 (T berkonten; preseden D-7319/D-7320 dan *baʿda* 165:10) | Terima |
| D-7420 | Lema tanpa preseden: *ṭarīq*; lema lain sudah ada preseden | Terima |
| D-7421 | Kelas partikel: *illā* EXP, *fa-inna* RSLT, *wa-in* REM, *walā* CONJ, *yāayyuhā* VOC, *jahannama* PN fungsi, *lākini* AMD; D-7271 diterapkan (wakafā/liyahdiyahum/liyyaghfira V); *bil-ḥaqi* bentuk QAC (preseden 105:5); preseden lama kafā/hadā/ghafara dicatat sebagai inkonsistensi pra-D-7271 (lihat §9.2 butir 2) | Terima |
| D-7422 | Hitungan kelas: berkonten V 18, N 16, ADJ 3, PN 7, T 1; fungsi P 9, ACC 2, REL 3, CERT 2, NEG 1, CONJ 1, EXP 1, PN 1, DEM 1, VOC 1, REM 1, RSLT 1, AMD 1 | Terima |
| D-7423 | Segmen Hamka 166 (tafsir 168): RAW (2333182, 2334083) / NORM (2277087, 2277966); proper 852 / 830; garbled 40 kar sebelum kutipan hadis | Terima |
| D-7424 | Segmen Hamka 167 (tafsir 169): RAW (2334083, 2336332) / NORM (2277966, 2280168); proper 2.171 / 2.123; header "(Ayat 167-170) 1563" di dalam segmen | Terima |
| D-7425 | Segmen Hamka 168 (tafsir 170): RAW (2336332, 2347885) / NORM (2280168, 2291382); proper 11.364 / 11.026; header "(Ayat 170) 1565" | Terima |
| D-7426 | Segmen Hamka 169 (tafsir 171): RAW (2347885, 2369908) / NORM (2291382, 2312976); proper 21.795 / 21.366; terpanjang di rentang ini; 4 header (termasuk "(Ayat 172) 1575" di dalam tafsir 171) | Terima |
| D-7427 | Segmen Hamka 170 (tafsir 172): RAW (2369908, 2371715) / NORM (2312976, 2314742); proper 1.647 / 1.609 | Terima |
| D-7428 | Tag-tag wilayah QS 4: "(pangkal ayat 168)" 0× dan "(ujung ayat 168)" 0× (hanya QS 3); "(ujung ayat 173)" 0× di seluruh berkas; tag terbelah 0× | Terima |
| D-7429 | Blok kutipan-maju matn 171–173 (1.879 kar) di segmen 168, garbled 516 kar di dalamnya; derau Hamka = 0 (preseden D-7380); garbled 40 kar (166) + fragmen segmen 169 (26 + 20 kar, Ruhul-@ 4×) | Terima |
| D-7430 | Rujukan Hamka BENAR: 19:21; ujung 169/170/171/172; Ulangan 18:15; Yohanes 1:19–21; Kejadian 6:6; Matius 1:18; Lukas 1:35, 1:37 (Alkitab: isi sesuai TB daring, bukan terverifikasi cetak) | Terima |
| D-7431 | **Hamka Lukas 1:43 diduga salah nomor** (untuk 1:36 + 1:41; pola D-5958/D-7382); verifikasi cetak = butir manusia | Terima |
| D-7432 | Mishbah TIDAK ADA (D-5330; hit AYAT 166/168/169 semuanya wilayah QS 3) | Terima |
| D-7433 | F-334 = 95 tetap; TIDAK TERUKUR untuk rentang ini — BUKAN +0 | Terima |
| D-7434 | Panjang tafsir: Tahlili 6.862 kar / 951 kata (tanpa ganda), Wajiz 1.558 / 212, Jalalayn 1.704 / 269, Mokhtasar 2.049 / 286; **Tahlili/Wajiz 168 = 169 blok gabungan** | Terima |
| D-7435 | Qurano ringkas = Wajiz (rasio 0,8750 / 0,9677 / 0,9455 / 0,9455 / 0,9875; selisih hanya tanda baca/spasi) | Terima |
| D-7436 | Tahlili 2 rujukan BENAR: al-An'am 6:38 (166), al-Anbiya' 21:107 (170) | Terima |
| D-7437 | D-1472 = **404/404** strong (399 + 5; normalizer diperluas D-7237; Shihab 1.653 kar / 229 kata; Muntakhab 1.658 kar / 229 kata; +1 kar per ayat) | Terima |
| D-7438 | Asbab: 0 klaim baru; klaim Jalalayn 165 untuk 4:166 dirujuk ke D-7390 (bukan temuan baru) | Terima |
| D-7439 | Qiraat: 0 catatan varian; nasakh 0 klaim | Terima |
| D-7440 | E8 tetap TERBUKA (malaikat Hamka 13 substring: 0/0/2/5/6; Jibril 4; tidak ada yang menyangkut 3:47) | Terima |

### §9.2 Pertanyaan terbuka

1. **Lukas 1:43 (D-7431):** rujukan diduga salah nomor (untuk Lukas 1:36 + 1:41). Verifikasi cetak = butir manusia (pola D-13/D-14). Apakah dicatat di prototipe sebagai "diduga salah nomor" mengikuti pola D-5958/D-7382?
2. **Preseden lama kafā/hadā/ghafara (D-7421):** tabel morfologi rentang lalu memberi *kafā* kelas REM/CONJ, *hadā* kelas CONJ, *ghafara* kelas REM; rentang ini memakai V sesuai D-7271. Apakah ketiganya dibiarkan sebagai inkonsistensi pra-D-7271 yang berdiri apa adanya (seperti FUT 122:5, putusan D-7372 butir 6), atau dicatat sebagai butir backlog bila rentang itu ditinjau ulang?
3. **Garbled 516 kar di blok matn-maju (D-7429):** apakah garbled di dalam blok matn-maju segmen 168 perlu dibersihkan/ditandai khusus dalam prototipe, atau dicatat apa adanya seperti preseden D-7380?
4. **Header "(Ayat 172) 1575" di dalam tafsir 171 (D-7426):** apakah anomali header ini perlu dicatat sebagai temuan tersendiri, atau cukup tercatat dalam koordinat segmen?
5. **Blok gabungan Tahlili/Wajiz 168–169 (D-7434):** apakah prototipe harus menyajikan satu blok tafsir untuk kedua ayat, atau menduplikasi blok yang sama di kedua ayat?
6. **§3.5 DRAF (D-7409):** verifikasi akhir terhadap cetak Kemenag 2019 menunggu Bimas hidup kembali — tidak ada tindak lanjut otomatis.
7. **Butir lama yang tetap terbuka:** E8 (ujaran malaikat 3:47 tanpa tutup) TERBUKA; D-48 KONFLIK; celah primer Mishbah QS 4:142–147 TERBUKA (tindak lanjut manusia: cari cetakan/PDF lain Mishbah jilid 2, folio 618–625).

### §9.3 Serah terima ke 4:171–176

- **Nomor D berikutnya: D-7441.** Saksi ẓarf bebas berikutnya: **153**.
- **Hamka:** segmen 171 (tafsir ayat 173) dimulai **RAW 2371715 / NORM 2314742**. Segmen 170 berakhir RAW 2371715 (batas = "(pangkal ayat 173)." tag_end+1, analog D-7165).
- **Mishbah:** TIDAK ADA (mishbah2.txt berakhir di tengah AYAT 153; D-5330).
- **Mushaf:** halaman 104, rukuk 84, hizb 11, rubʿ 42, Juz 6 berlanjut.
- **Catatan:** header "(Ayat 173) 1577" ada di RAW 2373771 (di dalam tafsir 173); "(ayat 173)." ada di RAW 2373454 (di dalam tafsir 173); "(ujung ayat 173)" 0× di seluruh berkas — periksa varian terbelah untuk rentang berikut. Segmen 168–170 sudah mengutip matn 171–173 di dalam blok matn-maju — tafsir ayat 171–173 tetap dikerjakan dari segmennya masing-masing.
- **Bimas:** gagal ke-74; lubang 355 ayat. **Bayna.co:** mati (404; md5 berubah lagi).

### §9.4 Koreksi atas dossier lalu

Tidak ada koreksi atas isi dossier 4:161–165. Nilai serah terimanya terverifikasi: segmen 166 dimulai RAW 2333182 / NORM 2277087 ✓; Mishbah TIDAK ADA ✓; mushaf halaman 104, rukuk 84, hizb 11, rubʿ 42, Juz 6 berlaku untuk seluruh rentang ini ✓ (tidak ada halaman, rukuk, atau rubʿ baru).
