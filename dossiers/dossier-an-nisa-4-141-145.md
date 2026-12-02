# Dossier QS 4 An-Nisa' 4:141–145

**Rentang:** 4:141–145 (5 ayat) · **Juz:** 5 · **Surah:** An-Nisa' (4)
**Tanggal kerja:** 1 Desember 2026 · **Status:** SELESAI (dossier) — crosscheck BELUM DIKIRIM

## §1 Pendahuluan

Rentang ini menutup blok munafik 4:136–145: ayat 141 (orang munafik menunggu-nunggu, berpihak ke mana pun yang menang), 142 (menipu Allah, salat malas dan riya), 143 (terombang-ambing, tidak ke sini tidak ke sana), 144 (larangan menjadikan kafir sebagai pemimpin), 145 (munafik di kerak neraka paling bawah). Rentang ini adalah rentang pertama yang **sepenuhnya terdampak celah primer D-7093**: tafsir Mishbah 142–145 TIDAK ADA di kedua sumber (mishbah2.txt maupun mishbah2_pdftotext.txt); tafsir 141 hanya selamat sebagian. Hamka + Tahlili + Wajiz + Jalalayn + Mokhtasar dikerjakan penuh.

**Ringkasan angka rentang ini:**

| Ukuran | Nilai |
|---|---|
| Token (NTOK) | 36 / 19 / 16 / 17 / 11 = **99** |
| Karakter Arab (Tanzil) | 337 / 179 / 134 / 173 / 90 = **913** |
| Akar berbeda | 36 (40 lema; 4 akar berlema ganda) |
| Akar BARU | **5**: dh-b-dh-b, k-s-l, kh-d-ʿ, s-f-l, ḥ-w-dh |
| Total akar lab | **645** (635 TERVALIDASI, 10 DRAF) |
| Lokus DRAF | **10** (ʾ-l-h ×7, ṣ-l-w ×1, n-w-s ×1, n-w-r ×1) |
| Saksi ẓarf BARU | **148** (*baynakum* 4:141:27), **149** (*bayna* 4:143:2); bebas berikutnya **150** |
| Waqf | 4 (ۚ ×3, ۗ ×1); kumulatif total **927**; Surah 4 s.d. 4:145 = **221** |
| Mushaf | halaman **101** (BARU, kelima ayat); rukuk **82** mulai 4:142 (BARU; 141 masih 81); hizb 10; rubʿ 40; juz 5 |
| F-334 | **90** (TIDAK BERUBAH — bukan +0 terukur; 142–145 tidak dapat diukur) |
| D-1472 | **379/379** strong (374+5) |
| D-1503 | **tidak berubah** (98/773, 97/772) |
| Bimas | **gagal ke-69**; lubang **330 ayat** (3:16–200 + 4:1–145) |
| Bayna.co | MATI (404; md5 BERBEDA lagi) |
| Nomor D | **D-7118–D-7181** (64 butir); berikutnya **D-7182** |

## §2 Metode

Sama seperti rentang lalu (dossier 4:136–140), dengan penekanan:

- **Teks Arab HANYA dari** `hidden_files/tanzil/quran-uthmani-txt2.txt`, diverifikasi SHA-256 byte-per-byte per ayat; salinan warisan tidak dipercaya, tidak ada transkripsi tangan. Berkas Tanzil SHA-256: `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (COCOK).
- **NTOK** dihitung sendiri dari Tanzil dan disilang QC v4 SEBELUM fetch QAC. QAC Leeds `wordmorphology.jsp` per lokus (99/99, bad = []), mentah disimpan di `qac-4-141-145/`, diparse ke `morph-rows-4-141-145.json`.
- **Terjemahan:** Kemenag 2019 + Saheeh International. Bimas dibaca langsung dan bukti gagalnya disimpan (403 terus). Quran.com resource 33 (R33) adalah redaksi ketiga, bukan Bimas 2019 — §3.5 diberi label DRAF. Transliterasi SKB 1987.
- **Tafsir** Hamka/Quraish Shihab/Kemenag diringkas dengan kata sendiri; uraian tafsir kosong TIDAK diisi dari tafsir lain. Status TERVALIDASI/DRAF per akar. Saksi ẓarf per-lokus (preseden B2). Asbab TAHAN DRAF bila belum terverifikasi dari sumber primer. Qiraat selain Hafs DRAF tanpa tabel varian (pola grep mencakup "membaca" selain "dibaca"). Akar baru diverifikasi 0-hit pola eksak `| akar |` atas seluruh berkas .md di hidden_files (826 berkas).
- **F-334** metode TERKUNCI (sensitif-tanda-baca, atas blok Mishbah UTUH termasuk terjemahan dan komentar — jangan hitung ulang rentang lalu). **Folio Mishbah** pakai rantai ff sebagai angka kerja DRAF; konflik D-6200 tidak dicoba diperbaiki. **Normalisasi AQC** U+0621→U+0654 hanya per-lokus, tidak pernah global (D-5839/D-6039). Prosedur strip AQC: strip U+06ED + U+06E2; difflib autojunk=False.
- **Koordinat Hamka** dilaporkan NORM + RAW; NORM = len(norm(raw[:off])) dengan norm = collapse whitespace (re.sub(r'-\s*\n\s*','',s) lalu re.sub(r'\s+',' ',s) lalu strip). Berkas `hamka02.txt` TIDAK pernah dire-OCR. Sebelum menyimpulkan batas manual/ketiadaan tag, periksa (a) varian garbled, (b) tag "(ayat NNN)" sebagai jangkar alternatif, (c) tag TERBELAH BARIS.
- Perintah verifikasi exit-code-safe (`grep -c ... || true`, `diff ... || true` bila perbedaan diharapkan); nilai dari hitungan/output, bukan exit code.

## §3 Teks dan terjemahan

### §3.1 Teks Arab (Tanzil) + transliterasi SKB 1987

**4:141** — NTOK 36 (38 segmen − 2 waqf mandiri − 0 basmalah); 337 kar; SHA-256 `028fa1dd351ed519a717869276de47bd3831fd06f292008d54b26a053537f87a`.

> ٱلَّذِينَ يَتَرَبَّصُونَ بِكُمْ فَإِن كَانَ لَكُمْ فَتْحٌ مِّنَ ٱللَّهِ قَالُوٓا۟ أَلَمْ نَكُن مَّعَكُمْ وَإِن كَانَ لِلْكَٰفِرِينَ نَصِيبٌ قَالُوٓا۟ أَلَمْ نَسْتَحْوِذْ عَلَيْكُمْ وَنَمْنَعْكُم مِّنَ ٱلْمُؤْمِنِينَ ۚ فَٱللَّهُ يَحْكُمُ بَيْنَكُمْ يَوْمَ ٱلْقِيَٰمَةِ ۗ وَلَن يَجْعَلَ ٱللَّهُ لِلْكَٰفِرِينَ عَلَى ٱلْمُؤْمِنِينَ سَبِيلًا

*alladhīna yatarabbaṣūna bikum fa-in kāna lakum fatḥun mina l-lahi qālū alam nakun maʿakum wa-in kāna lil'kāfirīna naṣībun qālū alam nastaḥwidh ʿalaykum wanamnaʿkum mina l-mu'minīna fal-lahu yaḥkumu baynakum yawma l-qiyāmati walan yajʿala l-lahu lil'kāfirīna ʿalā l-mu'minīna sabīlan*

**4:142** — NTOK 19 (19 − 0 − 0); 179 kar; SHA-256 `ec3f5a2f4615e2100a73029eb1bd49d45ccea55a087581054e1c0fbf6388bd8b`.

> إِنَّ ٱلْمُنَٰفِقِينَ يُخَٰدِعُونَ ٱللَّهَ وَهُوَ خَٰدِعُهُمْ وَإِذَا قَامُوٓا۟ إِلَى ٱلصَّلَوٰةِ قَامُوا۟ كُسَالَىٰ يُرَآءُونَ ٱلنَّاسَ وَلَا يَذْكُرُونَ ٱللَّهَ إِلَّا قَلِيلًا

*inna l-munāfiqīna yukhādiʿūna l-laha wahuwa khādiʿuhum wa-idhā qāmū ilā l-ṣalati qāmū kusālā yurāūna l-nāsa walā yadhkurūna l-laha illā qalīlan*

**4:143** — NTOK 16 (17 − 1 − 0); 134 kar; SHA-256 `62648064f461d987e421012744afa529ef8589958d9b974b6cf823c9dfc645bb`.

> مُّذَبْذَبِينَ بَيْنَ ذَٰلِكَ لَآ إِلَىٰ هَٰٓؤُلَآءِ وَلَآ إِلَىٰ هَٰٓؤُلَآءِ ۚ وَمَن يُضْلِلِ ٱللَّهُ فَلَن تَجِدَ لَهُۥ سَبِيلًا

*mudhabdhabīna bayna dhālika lā ilā hāulāi walā ilā hāulāi waman yuḍ'lili l-lahu falan tajida lahu sabīlan*

**4:144** — NTOK 17 (18 − 1 − 0); 173 kar; SHA-256 `c71daf6638869a2d8668db251297f192f133f2b93db076d0f82b3bcfcbc21797`.

> يَٰٓأَيُّهَا ٱلَّذِينَ ءَامَنُوا۟ لَا تَتَّخِذُوا۟ ٱلْكَٰفِرِينَ أَوْلِيَآءَ مِن دُونِ ٱلْمُؤْمِنِينَ ۚ أَتُرِيدُونَ أَن تَجْعَلُوا۟ لِلَّهِ عَلَيْكُمْ سُلْطَٰنًا مُّبِينًا

*yāayyuhā alladhīna āmanū lā tattakhidhū l-kāfirīna awliyāa min dūni l-mu'minīna aturīdūna an tajʿalū lillahi ʿalaykum sul'ṭānan mubīnan*

**4:145** — NTOK 11 (11 − 0 − 0); 90 kar; SHA-256 `7954794c9f38dae77d2deac587a73b598df2da990d4be49240c9a11fff776cba`.

> إِنَّ ٱلْمُنَٰفِقِينَ فِى ٱلدَّرْكِ ٱلْأَسْفَلِ مِنَ ٱلنَّارِ وَلَن تَجِدَ لَهُمْ نَصِيرًا

*inna l-munāfiqīna fī l-darki l-asfali mina l-nāri walan tajida lahum naṣīran*

**Kumulatif:** Surah 4 s.d. 4:145 = **3.152 token** (3.053 + 99); Juz 5 s.d. 4:145 = **2.550** (2.451 + 99); total lab = **12.749 + 29 kata Fatihah** (12.650 + 99). Total karakter Arab rentang ini 913 kar.

**Transliterasi:** 0 divergensi vs bentuk token QAC di luar hifen/apostrof/hamzah/ā-Allāh. Koreksi terhadap keluaran mentah skrip `translit-4-141-145.py` (yang memakai bentuk vokal penuh): skrip menghasilkan `lṣalawāti` untuk 142:10 — dipakai bentuk QAC *l-ṣalati* (preseden *l-ṣalata* 4:101–103); skrip menghasilkan *hāʾulāʾi* untuk 143:6/9 — dipakai bentuk QAC *hāulāi* (preseden tabel 4:51:15, 4:78:31); *llāhi/llāhu* mengikuti preseden 131:30; *yāayyuhā* mengikuti QAC. (D-7118–D-7124)

**Waqf rentang ini:** 4 tanda — ۚ ×3 (141:24, 143:9, 144:9), ۗ ×1 (141:28). Kumulatif total s.d. 4:145 = **927** (ۛ 4 / ۖ 276 / ۗ 233 / ۚ 364 / ۙ 6 / ۞ 38 / ۘ 6); Surah 4 saja s.d. 4:145 = **221** (217 + 4). Tidak ada codepoint baru vs Surah 2. (D-7125)

### §3.2 Codepoint per kata (Tanzil)

| Ayat | syaddah | dagger-alif | waslah | maddah | sukun | U+06DF | fathatan | dammatan | U+06E5 | U+0621 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4:141 | 8 | 3 | 7 | 2 | 25 | 2 | 1 | 2 | 0 | 0 |
| 4:142 | 6 | 5 | 5 | 2 | 3 | 2 | 1 | 0 | 0 | 1 |
| 4:143 | 2 | 5 | 1 | 6 | 3 | 0 | 1 | 0 | 1 | 2 |
| 4:144 | 5 | 3 | 3 | 2 | 8 | 3 | 2 | 0 | 0 | 2 |
| 4:145 | 3 | 1 | 4 | 0 | 5 | 0 | 1 | 0 | 0 | 0 |
| **Total** | **24** | **17** | **20** | **12** | **44** | **7** | **6** | **2** | **1** | **5** |

Rincian per kata (lokus QAC) — 4:141: kata 1 syaddah×1 waslah×1; 2 syaddah×1; 3 sukun×1; 6 sukun×1; 7 sukun×1 dammatan×1; 8 syaddah×1; 9 syaddah×1 waslah×1; 10 maddah×1 U+06DF×1; 11 sukun×1; 13 syaddah×1 sukun×1; 16 dagger-alif×1 sukun×1; 17 dammatan×1; 18 maddah×1 U+06DF×1; 19 sukun×1; 20 sukun×3; 21 sukun×2; 22 sukun×2; 23 syaddah×1; 24 waslah×1 sukun×2; 25 syaddah×1 waslah×1; 26 sukun×1; 27 sukun×2; 28 sukun×1; 29 dagger-alif×1 waslah×1 sukun×1; 31 sukun×1; 32 syaddah×1 waslah×1; 33 dagger-alif×1 sukun×1; 35 waslah×1 sukun×2; 36 fathatan×1. — 4:142: kata 1 syaddah×1; 2 dagger-alif×1 waslah×1 sukun×1; 3 dagger-alif×1; 4 syaddah×1 waslah×1; 6 dagger-alif×1 sukun×1; 8 maddah×1 U+06DF×1; 10 syaddah×1 dagger-alif×1 waslah×1; 11 U+06DF×1; 12 dagger-alif×1; 13 maddah×1 U+0621×1; 14 syaddah×1 waslah×1; 16 sukun×1; 17 syaddah×1 waslah×1; 18 syaddah×1; 19 fathatan×1. — 4:143: kata 1 syaddah×1 sukun×1; 2 sukun×1; 3 dagger-alif×1; 4 maddah×1; 5 dagger-alif×1; 6 dagger-alif×1 maddah×2 U+0621×1; 7 maddah×1; 8 dagger-alif×1; 9 dagger-alif×1 maddah×2 U+0621×1; 11 sukun×1; 12 syaddah×1 waslah×1; 15 U+06E5×1; 16 fathatan×1. — 4:144: kata 1 syaddah×1 dagger-alif×1 maddah×1; 2 syaddah×1 waslah×1; 3 U+06DF×1 U+0621×1; 5 syaddah×1 U+06DF×1; 6 dagger-alif×1 waslah×1 sukun×1; 7 maddah×1 sukun×1 U+0621×1; 10 waslah×1 sukun×2; 13 sukun×1 U+06DF×1; 14 syaddah×1; 15 sukun×2; 16 dagger-alif×1 sukun×1 fathatan×1; 17 syaddah×1 fathatan×1. — 4:145: kata 1 syaddah×1; 2 dagger-alif×1 waslah×1 sukun×1; 4 syaddah×1 waslah×1 sukun×1; 5 waslah×1 sukun×2; 7 syaddah×1 waslah×1; 10 sukun×1; 11 fathatan×1. (D-7126)

### §3.3 Bimas (Kemenag 2019) — GAGAL ke-69

Bimas **gagal ke-69**. API masih 403 (34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — identik dengan rentang-rentang lalu); shell situs/api-v1 4.999 byte (md5 `1caa43f0912bba57f94bc772dec7c13a` — identik). Bukti disimpan: `bimas-4-141-webapi-verses.json`, `bimas-4-141-webapi-quran.json`, `bimas-4-141-attempt.json`, `bimas-quran-4-141-attempt.json`, `bimas-site-4-attempt-141-145.html`. **Lubang kini 330 ayat** (3:16–200 + 4:1–145; 325 + 5). Terjemahan Kemenag 2019 untuk rentang ini tetap TIDAK dapat dibaca dari sumber primernya; §3.5 memakai R33 sebagai redaksi ketiga dan diberi label DRAF. (D-7127)

Bayna.co **MATI**: 404, 5.419 byte, md5 `af56f6dc67253cc42bd9da24ff8e645c` — BERBEDA lagi dari rentang lalu (`4cfd5f4649cb7f6ae12d375fe6c1a9e6` pada 4:136–140). Bukti: `bayna-4-141-145.html`. (D-7128)

### §3.4 Saheeh International (Quran.com API v4, translation 20)

Mentah **1.070 kar**; bersih sesudah strip `<sup>` **1.041 kar** (401 / 203 / 180 / 148 / 109). `<sup>` 1 saja (4:141, foot_note 196153).

**4:141** (401 kar): "Those who wait [and watch] you. Then if you gain a victory from Allāh, they say, \"Were we not with you?\" But if the disbelievers have a success, they say [to them], \"Did we not gain the advantage over you, but we protected you from the believers?\" Allāh will judge between [all of] you on the Day of Resurrection, and never will Allāh give the disbelievers over the believers a way [to overcome them]."

**4:142** (203 kar): "Indeed, the hypocrites [think to] deceive Allāh, but He is deceiving them. And when they stand for prayer, they stand lazily, showing [themselves to] the people and not remembering Allāh except a little,"

**4:143** (180 kar): "Wavering between them, [belonging] neither to these [i.e., the believers] nor to those [i.e., the disbelievers]. And whoever Allāh sends astray - never will you find for him a way."

**4:144** (148 kar): "O you who have believed, do not take the disbelievers as allies instead of the believers. Do you wish to give Allāh against yourselves a clear case?"

**4:145** (109 kar): "Indeed, the hypocrites will be in the lowest depths of the Fire - and never will you find for them a helper -" (D-7129)

Catatan: Saheeh 142 dan 145 berakhir dengan koma/strip (kalimat bersambung ke ayat berikut) — dicatat apa adanya, bukan kesalahan.

### §3.5 Kemenag 2019 vs pra-2019 — DRAF

**§3.5 ini DRAF.** Bimas gagal (lihat §3.3), sehingga terjemahan Kemenag 2019 TIDAK dapat dibaca dari sumber primernya. Yang dibandingkan di sini adalah Quran.com resource 33 (R33, redaksi ketiga) dengan terjemahan pra-2019 (AlQuranCloud `id.indonesian`). R33 BUKAN Bimas 2019.

**R33:** mentah **1.457 kar** (496 / 325 / 281 / 200 / 155); bersih sesudah strip `<sup>` **1.370 kar** (467 / 267 / 281 / 200 / 155). `<sup>` 3 (141×1 foot_note 135184; 142×2 foot_notes 135185, 135186).

**Pra-2019:** **1.465 kar** (557 / 275 / 264 / 199 / 170).

**Rasio difflib** R33 vs pra-2019 (kata-per-kata, autojunk=False): **0,7246 / 0,6133 / 0,7273 / 0,5098 / 0,8182**.

**Teks R33 (bersih):**

**4:141** (467 kar): "(yaitu) orang yang menunggu-nunggu (peristiwa) yang akan terjadi pada dirimu. Apabila kamu mendapat kemenangan dari Allah mereka berkata, \"Bukankah kami (turut berperang) bersama kamu?\" Dan jika orang kafir mendapat bagian mereka berkata, \"Bukankah kami turut memenangkanmu, dan membela kamu dari orang mukmin?\" Maka Allah akan memberi keputusan di antara kamu pada hari Kiamat. Allah tidak akan memberi jalan kepada orang kafir untuk mengalahkan orang-orang beriman."

**4:142** (267 kar): "Sesungguhnya orang munafik itu hendak menipu Allah, tetapi Allahlah yang menipu mereka.  Apabila mereka berdiri untuk salat mereka lakukan dengan malas. Mereka bermaksud riya` (ingin dipuji) di hadapan manusia. Dan mereka tidak mengingat Allah kecuali sedikit sekali." (Perhatikan: spasi ganda "mereka.  Apabila" dan `riya`` dengan backtick — dicatat apa adanya dari sumber.)

**4:143** (281 kar): "Mereka dalam keadaan ragu antara yang demikian (iman atau kafir) tidak termasuk kepada golongan ini (orang beriman) dan tidak (pula) kepada golongan itu (orang kafir). Barang siapa dibiarkan sesat oleh Allah, maka kamu tidak akan mendapatkan jalan (untuk memberi petunjuk) baginya."

**4:144** (200 kar): "Wahai orang-orang yang beriman! Janganlah kamu menjadikan orang-orang kafir sebagai pemimpin selain dari orang-orang mukmin. Apakah kamu ingin memberi alasan yang jelas bagi Allah (untuk menghukummu)?"

**4:145** (155 kar): "Sungguh, orang-orang munafik itu (ditempatkan) pada tingkatan yang paling bawah dari neraka. Dan kamu tidak akan mendapat seorang penolong pun bagi mereka,"

**Teks pra-2019:**

**4:141** (557 kar): "(yaitu) orang-orang yang menunggu-nunggu (peristiwa) yang akan terjadi pada dirimu (hai orang-orang mukmin). Maka jika terjadi bagimu kemenangan dari Allah mereka berkata: \"Bukankah kami (turut berperang) beserta kamu?\" Dan jika orang-orang kafir mendapat keberuntungan (kemenangan) mereka berkata: \"Bukankah kami turut memenangkanmu, dan membela kamu dari orang-orang mukmin?\" Maka Allah akan memberi keputusan di antara kamu di hari kiamat dan Allah sekali-kali tidak akan memberi jalan kepada orang-orang kafir untuk memusnahkan orang-orang yang beriman."

**4:142** (275 kar): "Sesungguhnya orang-orang munafik itu menipu Allah, dan Allah akan membalas tipuan mereka. Dan apabila mereka berdiri untuk shalat mereka berdiri dengan malas. Mereka bermaksud riya (dengan shalat) di hadapan manusia. Dan tidaklah mereka menyebut Allah kecuali sedikit sekali."

**4:143** (264 kar): "Mereka dalam keadaan ragu-ragu antara yang demikian (iman atau kafir): tidak masuk kepada golongan ini (orang-orang beriman) dan tidak (pula) kepada golongan itu (orang-orang kafir), maka kamu sekali-kali tidak akan mendapat jalan (untuk memberi petunjuk) baginya."

**4:144** (199 kar): "Hai orang-orang yang beriman, janganlah kamu mengambil orang-orang kafir menjadi wali dengan meninggalkan orang-orang mukmin. Inginkah kamu mengadakan alasan yang nyata bagi Allah (untuk menyiksamu)?"

**4:145** (170 kar): "Sesungguhnya orang-orang munafik itu (ditempatkan) pada tingkatan yang paling bawah dari neraka. Dan kamu sekali-kali tidak akan mendapat seorang penolongpun bagi mereka."

**Perbedaan pokok R33 vs pra-2019 per ayat:**

- **141:** R33 "(yaitu) orang yang menunggu-nunggu" vs pra "(yaitu) orang-orang yang menunggu-nunggu … (hai orang-orang mukmin)"; R33 "Apabila kamu mendapat kemenangan dari Allah" vs pra "Maka jika terjadi bagimu kemenangan dari Allah"; R33 "bersama kamu" vs pra "beserta kamu"; R33 "jika orang kafir mendapat bagian" vs pra "jika orang-orang kafir mendapat keberuntungan (kemenangan)"; R33 "dari orang mukmin?" vs pra "dari orang-orang mukmin?"; R33 "untuk mengalahkan orang-orang beriman" vs pra "untuk memusnahkan orang-orang yang beriman".
- **142:** R33 "orang munafik itu hendak menipu Allah, tetapi Allahlah yang menipu mereka" vs pra "orang-orang munafik itu menipu Allah, dan Allah akan membalas tipuan mereka"; R33 "mereka lakukan dengan malas" vs pra "mereka berdiri dengan malas"; R33 "riya` (ingin dipuji)" vs pra "riya (dengan shalat)"; R33 "tidak mengingat Allah" vs pra "tidaklah mereka menyebut Allah".
- **143:** R33 "dalam keadaan ragu … tidak termasuk kepada golongan ini" vs pra "dalam keadaan ragu-ragu … tidak masuk kepada golongan ini"; R33 "Barang siapa dibiarkan sesat oleh Allah, maka kamu tidak akan mendapatkan jalan" vs pra "maka kamu sekali-kali tidak akan mendapat jalan".
- **144:** R33 "Janganlah kamu menjadikan orang-orang kafir sebagai pemimpin selain dari orang-orang mukmin. Apakah kamu ingin memberi alasan yang jelas bagi Allah (untuk menghukummu)?" vs pra "janganlah kamu mengambil orang-orang kafir menjadi wali dengan meninggalkan orang-orang mukmin. Inginkah kamu mengadakan alasan yang nyata bagi Allah (untuk menyiksamu)?"
- **145:** R33 "Sungguh, orang-orang munafik itu (ditempatkan)…" vs pra "Sesungguhnya orang-orang munafik itu (ditempatkan)…"; R33 "Dan kamu tidak akan mendapat seorang penolong pun bagi mereka," vs pra "Dan kamu sekali-kali tidak akan mendapat seorang penolongpun bagi mereka."

**Tanda akhir ayat R33 vs pra-2019:** 141 "." vs "." (sama); 142 "." vs "." (sama); 143 "." vs "." (sama); 144 "?" vs "?" (sama); **145 "," vs "." (BEDA — R33 berakhir koma, pra-2019 berakhir titik)**. Ini satu-satunya perbedaan tanda akhir ayat di rentang ini; verifikasi akhir terhadap cetak Kemenag 2019 menunggu Bimas hidup kembali. (D-7130–D-7134)

### §3.6 QC v4 + AQC + batas mushaf

**QC v4** (Quran.com `text_uthmani` vs Tanzil, kata-per-kata): kata murni **COCOK 5/5**; strict **0/5**; **5/5 sesudah strip tatweel**. Tatweel QC total **12** vs Tanzil 0 — 141 ×3 (kata 16, 29, 33: *lil'kāfirīna*, *l-qiyāmati*, *lil'kāfirīna*); 142 ×3 (kata 2, 3, 6: *l-munāfiqīna*, *yukhādiʿūna*, *khādiʿuhum*); 143 ×2 (kata 6, 9: *hāulāi* ×2); 144 ×3 (kata 1, 6, 16: *yāayyuhā*, *l-kāfirīna*, *sul'ṭānan*); 145 ×1 (kata 2: *l-munāfiqīna*). (D-7135)

**AQC** (AlQuranCloud `quran-uthmani` vs Tanzil — dipakai HANYA sebagai pembanding ortografi, bukan sumber Arab): U+06ED total **5 vs Tanzil 0**; U+06E2 0=0; U+06E6 0=0; tatweel 0=0; U+0621 **5=5**; U+0654 0=0; U+06DF 7=7. **Strip-U+06ED saja 5/5** (juga strip-06ED+06E2 5/5, +tatweel 5/5). Residu pasca-strip: **kosong 5/5**. Tidak ada normalisasi per-lokus yang diperlukan. (D-7136)

**Ilustrasi kelima belas aturan D-5839/D-6039:** normalisasi satu-arah U+0621→U+0654 pada sisi AQC saja secara GLOBAL akan MERUSAK 5 lokus yang kedua sumbernya sudah sepakat pada U+0621: 142:13 *yurāʾūna*, 143:6 *hāulāi*, 143:9 *hāulāi*, 144:3 *āmanū*, 144:7 *awliyāʾa*. Normalisasi hanya per-lokus, tidak pernah global. (D-7137)

**Batas mushaf** (QC + AQC sepakat **5/5**): **halaman 101 (kelima ayat — BARU, dari 100)**; rukuk **81** untuk 4:141, **rukuk 82 mulai 4:142 (BARU)**; hizb 10; rubʿ 40; juz 5 berlanjut. (D-7138)

## §4 Morfologi (QAC Leeds)

QAC fetch **99/99** (`wordmorphology.jsp`, bad = []), mentah di `qac-4-141-145/` (99 berkas), diparse ke `morph-rows-4-141-145.json`. Tabel morfologi lengkap di `morph-table-4-141-145.json`.

**Komposisi: 59 berkonten (49 TERVALIDASI + 10 DRAF) + 40 fungsi = 99.** Per ayat: 141 — 23 (20T+3D) + 13; 142 — 13 (9T+4D) + 6; 143 — 6 (5T+1D) + 10; 144 — 11 (10T+1D) + 6; 145 — 6 (5T+1D) + 5. 0 mismatch fungsi-vs-akar; 0 mismatch kata-vs-tokenline. (D-7139)

**36 akar berbeda; 40 lema; 4 akar berlema ganda:** ʾ-m-n (*muʾmin* / *ʾāmana*), b-y-n (*bayna* / *mubīn*), q-w-m (*qiyāmah* / *qāma*), kh-d-ʿ (*khādaʿa* / *khādiʿ*). (D-7140)

| Lokus | Kata (QAC) | Lema | Akar | Kelas | Status |
|---|---|---|---|---|---|
| 4:141:1 | *alladhīna* | — | — | REL | fungsi |
| 4:141:2 | *yatarabbaṣūna* | tarabbaṣa | r-b-ṣ | V | TERVALIDASI |
| 4:141:3 | *bikum* | — | — | P | fungsi |
| 4:141:4 | *fa-in* | — | — | REM | fungsi |
| 4:141:5 | *kāna* | kāna | k-w-n | V | TERVALIDASI |
| 4:141:6 | *lakum* | — | — | P | fungsi |
| 4:141:7 | *fatḥun* | fatḥ | f-t-ḥ | N | TERVALIDASI |
| 4:141:8 | *mina* | — | — | P | fungsi |
| 4:141:9 | *l-lahi* | Allāh | ʾ-l-h | PN | DRAF |
| 4:141:10 | *qālū* | qāla | q-w-l | V | TERVALIDASI |
| 4:141:11 | *alam* | — | — | INTG | fungsi |
| 4:141:12 | *nakun* | kāna | k-w-n | V | TERVALIDASI |
| 4:141:13 | *maʿakum* | — | — | LOC | fungsi |
| 4:141:14 | *wa-in* | — | — | CONJ | fungsi |
| 4:141:15 | *kāna* | kāna | k-w-n | V | TERVALIDASI |
| 4:141:16 | *lil'kāfirīna* | kāfir | k-f-r | P | TERVALIDASI |
| 4:141:17 | *naṣībun* | naṣīb | n-ṣ-b | N | TERVALIDASI |
| 4:141:18 | *qālū* | qāla | q-w-l | V | TERVALIDASI |
| 4:141:19 | *alam* | — | — | INTG | fungsi |
| 4:141:20 | *nastaḥwidh* | istaḥwadha | ḥ-w-dh | V | TERVALIDASI |
| 4:141:21 | *ʿalaykum* | — | — | P | fungsi |
| 4:141:22 | *wanamnaʿkum* | manaʿa | m-n-ʿ | CONJ | TERVALIDASI |
| 4:141:23 | *mina* | — | — | P | fungsi |
| 4:141:24 | *l-mu'minīna* | muʾmin | ʾ-m-n | N | TERVALIDASI |
| 4:141:25 | *fal-lahu* | Allāh | ʾ-l-h | REM | DRAF |
| 4:141:26 | *yaḥkumu* | ḥakama | ḥ-k-m | V | TERVALIDASI |
| 4:141:27 | *baynakum* | bayna | b-y-n | LOC | TERVALIDASI |
| 4:141:28 | *yawma* | yawm | y-w-m | T | TERVALIDASI |
| 4:141:29 | *l-qiyāmati* | qiyāmah | q-w-m | N | TERVALIDASI |
| 4:141:30 | *walan* | — | — | REM | fungsi |
| 4:141:31 | *yajʿala* | jaʿala | j-ʿ-l | V | TERVALIDASI |
| 4:141:32 | *l-lahu* | Allāh | ʾ-l-h | PN | DRAF |
| 4:141:33 | *lil'kāfirīna* | kāfir | k-f-r | P | TERVALIDASI |
| 4:141:34 | *ʿalā* | — | — | P | fungsi |
| 4:141:35 | *l-mu'minīna* | muʾmin | ʾ-m-n | N | TERVALIDASI |
| 4:141:36 | *sabīlan* | sabīl | s-b-l | N | TERVALIDASI |
| 4:142:1 | *inna* | — | — | ACC | fungsi |
| 4:142:2 | *l-munāfiqīna* | munāfiq | n-f-q | N | TERVALIDASI |
| 4:142:3 | *yukhādiʿūna* | khādaʿa | kh-d-ʿ | V | TERVALIDASI |
| 4:142:4 | *l-laha* | Allāh | ʾ-l-h | PN | DRAF |
| 4:142:5 | *wahuwa* | — | — | CIRC | fungsi |
| 4:142:6 | *khādiʿuhum* | khādiʿ | kh-d-ʿ | N | TERVALIDASI |
| 4:142:7 | *wa-idhā* | — | — | REM | fungsi |
| 4:142:8 | *qāmū* | qāma | q-w-m | V | TERVALIDASI |
| 4:142:9 | *ilā* | — | — | P | fungsi |
| 4:142:10 | *l-ṣalati* | aṣ-ṣalāh | ṣ-l-w | N | DRAF |
| 4:142:11 | *qāmū* | qāma | q-w-m | V | TERVALIDASI |
| 4:142:12 | *kusālā* | kaslān | k-s-l | N | TERVALIDASI |
| 4:142:13 | *yurāūna* | rāʾā | r-ʾ-y | V | TERVALIDASI |
| 4:142:14 | *l-nāsa* | nās | n-w-s | N | DRAF |
| 4:142:15 | *walā* | — | — | CONJ | fungsi |
| 4:142:16 | *yadhkurūna* | dhakara | dh-k-r | V | TERVALIDASI |
| 4:142:17 | *l-laha* | Allāh | ʾ-l-h | PN | DRAF |
| 4:142:18 | *illā* | — | — | EXP | fungsi |
| 4:142:19 | *qalīlan* | qalīl | q-l-l | N | TERVALIDASI |
| 4:143:1 | *mudhabdhabīna* | mudhabdhab | dh-b-dh-b | N | TERVALIDASI |
| 4:143:2 | *bayna* | bayna | b-y-n | LOC | TERVALIDASI |
| 4:143:3 | *dhālika* | — | — | DEM | fungsi |
| 4:143:4 | *lā* | — | — | NEG | fungsi |
| 4:143:5 | *ilā* | — | — | P | fungsi |
| 4:143:6 | *hāulāi* | — | — | DEM | fungsi |
| 4:143:7 | *walā* | — | — | CONJ | fungsi |
| 4:143:8 | *ilā* | — | — | P | fungsi |
| 4:143:9 | *hāulāi* | — | — | DEM | fungsi |
| 4:143:10 | *waman* | — | — | REM | fungsi |
| 4:143:11 | *yuḍ'lili* | aḍalla | ḍ-l-l | V | TERVALIDASI |
| 4:143:12 | *l-lahu* | Allāh | ʾ-l-h | PN | DRAF |
| 4:143:13 | *falan* | — | — | RSLT | fungsi |
| 4:143:14 | *tajida* | wajada | w-j-d | V | TERVALIDASI |
| 4:143:15 | *lahu* | — | — | P | fungsi |
| 4:143:16 | *sabīlan* | sabīl | s-b-l | N | TERVALIDASI |
| 4:144:1 | *yāayyuhā* | — | — | VOC | fungsi |
| 4:144:2 | *alladhīna* | — | — | REL | fungsi |
| 4:144:3 | *āmanū* | ʾāmana | ʾ-m-n | V | TERVALIDASI |
| 4:144:4 | *lā* | — | — | PRO | fungsi |
| 4:144:5 | *tattakhidhū* | ittakhadha | ʾ-kh-dh | V | TERVALIDASI |
| 4:144:6 | *l-kāfirīna* | kāfir | k-f-r | N | TERVALIDASI |
| 4:144:7 | *awliyāa* | awliyāʾ | w-l-y | N | TERVALIDASI |
| 4:144:8 | *min* | — | — | P | fungsi |
| 4:144:9 | *dūni* | dūn | d-w-n | N | TERVALIDASI |
| 4:144:10 | *l-mu'minīna* | muʾmin | ʾ-m-n | N | TERVALIDASI |
| 4:144:11 | *aturīdūna* | arāda | r-w-d | INTG | TERVALIDASI |
| 4:144:12 | *an* | — | — | SUB | fungsi |
| 4:144:13 | *tajʿalū* | jaʿala | j-ʿ-l | V | TERVALIDASI |
| 4:144:14 | *lillahi* | Allāh | ʾ-l-h | P | DRAF |
| 4:144:15 | *ʿalaykum* | — | — | P | fungsi |
| 4:144:16 | *sul'ṭānan* | sulṭān | s-l-ṭ | N | TERVALIDASI |
| 4:144:17 | *mubīnan* | mubīn | b-y-n | ADJ | TERVALIDASI |
| 4:145:1 | *inna* | — | — | ACC | fungsi |
| 4:145:2 | *l-munāfiqīna* | munāfiq | n-f-q | N | TERVALIDASI |
| 4:145:3 | *fī* | — | — | P | fungsi |
| 4:145:4 | *l-darki* | dark | d-r-k | N | TERVALIDASI |
| 4:145:5 | *l-asfali* | asfal | s-f-l | ADJ | TERVALIDASI |
| 4:145:6 | *mina* | — | — | P | fungsi |
| 4:145:7 | *l-nāri* | nār | n-w-r | N | DRAF |
| 4:145:8 | *walan* | — | — | REM | fungsi |
| 4:145:9 | *tajida* | wajada | w-j-d | V | TERVALIDASI |
| 4:145:10 | *lahum* | — | — | P | fungsi |
| 4:145:11 | *naṣīran* | naṣīr | n-ṣ-r | N | TERVALIDASI |

**Lima akar BARU** (0-hit pola eksak `| akar |` atas 826 berkas .md di hidden_files):

- **dh-b-dh-b** (D-7141): 143:1 *mudhabdhabīna* → lema *mudhabdhab*. Kasus khusus: QAC menyatakan akar **KUADRILITERAL** (dhāl bā dhāl bā), bukan triliteral — skrip parse hanya menangkap triliteral, sehingga `morph-rows-4-141-145.json` ditambal manual untuk lokus ini dengan verifikasi HEAD langsung. Preseden akar kuadriliteral sebagai berkonten TERVALIDASI: z-ḥ-z-ḥ 2:96:17, b-r-h-n 2:111:15.
- **k-s-l** (D-7142): 142:12 *kusālā* → lema *kaslān*.
- **kh-d-ʿ** (D-7143): 142:3 *yukhādiʿūna* → lema *khādaʿa*; 142:6 *khādiʿuhum* → lema *khādiʿ*.
- **s-f-l** (D-7144): 145:5 *l-asfali* → lema *asfal*.
- **ḥ-w-dh** (D-7145): 141:20 *nastaḥwidh* → lema *istaḥwadha* (bentuk X).

**Total akar lab menjadi 645 (635 TERVALIDASI, 10 DRAF).** (D-7146) Bukan baru (sudah ada hit): r-b-ṣ (14 hit), f-t-ḥ (9), m-n-ʿ (6), d-r-k (4).

**Lokus DRAF (10):** ʾ-l-h ×7 (141:9, 141:25, 141:32, 142:4, 142:17, 143:12, 144:14), ṣ-l-w ×1 (142:10 *l-ṣalati*), n-w-s ×1 (142:14 *l-nāsa*), n-w-r ×1 (145:7 *l-nāri*). (D-7147)

**Dua saksi ẓarf BARU** (nomor baru per lokus, preseden B2):

- **Saksi 148** = *baynakum* **4:141:27** (LOC, b-y-n). (D-7148)
- **Saksi 149** = *bayna* **4:143:2** (LOC, b-y-n; preseden saksi *bayna* 144/145 di dossier 4:126–130). (D-7149)

**Saksi bebas berikutnya: 150.**

**Bukan saksi:** *maʿakum* 141:13 (LOC tanpa akar QAC — preseden *maʿahum* 4:140:17); *yawma* 141:28 (kelas T berkonten, bukan LOC); *wa-idhā* 142:7 (REM, tanpa akar → fungsi, D-1509); *dūni* 144:9 (kelas N berkonten). (D-7150)

**Catatan lema:**

- 142:10 lema ***aṣ-ṣalāh***, DRAF per §11 A11 (preseden 4:101:11, 4:102:6, 4:103:3/13/15). (D-7151) **Inkonsistensi pencatatan lab — bendera di §9.2:** tabel morfologi 4:43:6 dan 4:77:10 memakai lema *ṣalāh* (tanpa *al-*), sedangkan 4:101–103 dan rentang ini memakai *aṣ-ṣalāh*.
- 142:14 *nās* DRAF per §11 A2. (D-7152) **Inkonsistensi pencatatan lab — bendera di §9.2:** `morph-table-4-51-55.json` menandai *l-nāsa* 4:53 dan 4:54 TERVALIDASI, sedangkan §11 A2 menahan *nās* sebagai DRAF dan rentang ini mengikutinya.
- 142:13 *yurāʾūna* → lema *rāʾā* (bentuk III; preseden *tara* → *raʾā*). (D-7153)
- 144:11 *aturīdūna* → lema *arāda* (INTG; preseden persis 4:88:8). (D-7154)
- Preseden lema lain yang diverifikasi dari tabel morfologi lalu: *qiyāmah* (4:109:13), *naṣīb* (4:118:7), *naṣīr* (4:123:20), *ḥakama* (4:105:6), *mubīn* (4:101:23), *sulṭān* (4:91:31), *qāla*, *kāna*, *muʾmin*, *qāma*, *dhakara*, *qalīl*, *wajada*, *jaʿala*, *aḍalla*.

**Kelas berkonten:** V 20, N 23, PN 5, P 3, CONJ 1, REM 1, LOC 2, T 1, INTG 1, ADJ 2. **Kelas fungsi:** REL 2, P 15, REM 5, INTG 2, LOC 1, CONJ 3, ACC 2, CIRC 1, EXP 1, DEM 3, NEG 1, RSLT 1, VOC 1, PRO 1, SUB 1. (D-7155)

## §5 Perbandingan tafsir

### §5.1 Hamka (Tafsir Al-Azhar) — 5 segmen

Berkas `hamka02.txt` tidak berubah (len raw 2.399.280; len norm 2.341.705). Segmen 141–145 = tafsir 143–147.

| Segmen (tafsir) | RAW | NORM | Proper RAW | Proper NORM |
|---|---|---|---|---|
| 141 (tafsir 143) | (2118037, 2119811) | (2066783, 2068522) | 1.639 | 1.606 |
| 142 (tafsir 144) | (2119811, 2121372) | (2068522, 2070051) | 1.472 | 1.441 |
| 143 (tafsir 145) | (2121372, 2123666) | (2070051, 2072299) | 2.223 | 2.177 |
| 144 (tafsir 146) | (2123666, 2127487) | (2072299, 2076043) | 3.738 | 3.662 |
| 145 (tafsir 147) | (2127487, 2135895) | (2076043, 2084242) | 8.312 | 8.104 |
| **Total proper** | | | **17.384** | **16.990** |

Proper = panjang segmen − ekor − header. Ekor (matn ayat berikut + tag): 141 matn 144 RAW 135 / NORM 132 ("Wahai orang-orang yang beriman! Janganlah kamu ambil orang-orang kafir menjadi pemimpin, yang bukan dari orang-orang yang beriman."); 142 matn 145 RAW 89 / NORM 87; 143 matn 146 RAW 41 / NORM 40; 144 matn 147 RAW 83 / NORM 81; 145 matn 148 RAW 66 / NORM 64. Artefak 1 kar (CATAT, bukan koreksi): iris NORM tiap segmen 1 kar LEBIH PANJANG dari norm(iris RAW) — selisih spasi awal, seperti rentang lalu. (D-7156–D-7161)

**Segmen 141 (tafsir 143) — proper NORM 1.606 kar.** Hamka menggambarkan orang munafik yang terombang-ambing di antara kafir dan Islam, "seperti pucuk aru di puncak bukit" yang ditiup angin ke sana ke mari — tidak punya pendirian, hanya menunggu siapa yang menang. Ia mengutip perumpamaan orang yang kendaraannya meluncur ke jurang: orang yang dibiarkan Allah sesat tidak akan menemukan jalan keluar. Subjudul: "Memilih Pimpinan".

**Segmen 142 (tafsir 144) — proper NORM 1.441 kar.** Hamka mengingatkan peringatan 4:139: menyerahkan pimpinan kepada orang kafir adalah pangkal kehancuran. *Sulṭān* di sini dimaknai kekuasaan — siapa yang memberi kekuasaan kepada yang bukan mukmin, ia membuka pintu kebinasaan bagi umat dan mengundang hukuman Allah.

**Segmen 143 (tafsir 145) — proper NORM 2.177 kar.** Munafik ditempatkan di kerak neraka paling bawah karena lebih hina daripada kafir yang terang-terangan: kafir itu musuh yang tampak, munafik itu "musuh dalam selimut". Hamka membandingkan: al-Baqarah dibuka dengan 4 ayat tentang orang beriman, 2 ayat tentang orang kafir, dan 12 ayat tentang orang munafik — porsi yang panjang karena bahayanya yang besar. Namun pintu tawbah masih terbuka.

**Segmen 144 (tafsir 146) — proper NORM 3.662 kar.** Empat syarat membersihkan diri dari kemunafikan: bertawbah, *iṣlāḥ* (memperbaiki diri dan amal), berpegang teguh kepada Allah, dan mengikhlaskan agama hanya untuk Allah. Hamka mengontraskan Allah sebagai al-Muntaqim (Pembalas) dengan al-ʿAfwu, al-Tawwab, dan al-Rahim — balasan Allah bukan seperti raja zalim yang menghukum karena dendam.

**Segmen 145 (tafsir 147) — proper NORM 8.104 kar = tafsir 147 (2.482 kar) + Muqaddimah Juz 6 (5.622 kar).** Tafsir 147: pertanyaan retoris — apa gunanya Allah mengazab orang yang bersyukur dan beriman? Allah tidak seperti raja/diktator yang senang menghukum; Dia *Syakūr* (Maha Mensyukuri) dan *ʿAlīm* (Maha Mengetahui). Dikutip 14:7 (syukur → nikmat ditambah). Lalu **Muqaddimah Juz 6** (lihat D-7162). Ekor segmen 145 juga memuat blok matn 148–149 yang sangat garbled ("(148) Allah tidaklah suka penyebaran per ani… (149) Jika kamu memperlihatkan…") sebelum ekor bersih — bentang garbled, bukan noise.

**Muqaddimah Juz 6 (D-7162).** Dimulai pada norm rel 2.512 ("Selesai JUZU 6 SURAT 4 SURAT AN-NISA' (Perempuan-perempuan) Ayat 148 hingga 176 Muqaddimah Juzu' 6"), berjalan sampai ekor pada rel 8.134 — **5.622 kar**. Isinya: Juz 6 = 4:148–176 + 5:1–82; kesesatan Nasrani tentang Isa (4:157 — Isa tidak dibunuh/disalib; 4:171 — Allah Esa, tidak beranak); penemuan "naskah tua … Gua di Laut Mati" (Dead Sea Scrolls) sebagai saksi; 4:176 sebagai penyempurna faraid 4:11–12; al-Ma'idah turun sesudah al-Fath (48, Hudaybiyah tahun 6) tetapi tidak seluruhnya — Sa'ad bin Mu'az mengutip 5:24 di Badar (tahun 2), kisah suku-suku Yahudi, 5:3 turun di Haji Wada' tahun 10; dan kesimpulan bersama empat surah Madaniyah yang panjang. Header berjalan "Muqaddimah Juzu' 6 1491" di tengah teks TIDAK dikurangkan (metode hanya mengurangkan header "Surat An-Nisa' (Ayat N) NNNN"). Judul "Selesai JUZU 6" sebagaimana tercetak kemungkinan garble OCR untuk "Selesai Juzu' 5" (Juz 6 dimulai di 4:148) — DRAF, butir manusia/cetak. **Batas Juz 6 Hamka di 4:148 SAMA dengan mushaf standar** — tidak ada varian seperti Juz 4 (3:92).

**Tag dan header (D-7164):** "(ujung ayat 143)" RAW 2119128 / NORM 2067856 (di segmen 141); "(ujung ayat 144)" RAW 2120517 / NORM 2069214 (di 142); "(ujung ayat 145)" RAW 2122677 / NORM 2071333 (di 143); "(ujung ayat 146)" RAW 2126845 / NORM 2075417 (di 144); **"(ujung ayat 147)" 0× dalam bentuk bersih di seluruh berkas, tetapi ADA sebagai varian terbelah baris "(ujung \nayat 147)" RAW 2129519 / NORM 2078029** (di segmen 145) — pelajaran metode diterapkan. "(pangkal ayat 141/142)" 0× di wilayah ini (di luar rentang, seperti diharapkan). Header: "Surat An-Nisa' (Ayat 146) 1485" RAW 2123149 (di segmen 143, 30 kar, dikurangkan dari proper); "Surat An-Nisa' (Ayat 147) 1487" RAW 2129123 (di segmen 145, 30 kar, dikurangkan). Segmen 141, 142, 144 tanpa header semacam itu. Footer (di dalam proper, tidak dikurangkan, seperti rentang lalu): "1484 Tafsir Al-Azhar (Juzu' 5)" RAW 2120245 (segmen 142); "1486 Tafsir Al-Azhar (Juzu' 5)" RAW 2126212 (segmen 144); **"1492 Tafsir Al-Azhar (Juzu' 6)" RAW 2135334** (segmen 145). Halaman ≈1483–1493+.

**Inkonsistensi konvensi batas (D-7165 — CATAT, jangan perbaiki sendiri; minta putusan koordinator):** awal segmen 141 TERKUNCI dari serah terima di AKHIR tag "(pangkal ayat 143)" RAW 2118018 → segmen mulai 2118037 (tag + "."). Semua batas lain di rentang ini dan di 136–140 (139, 140, 141, 142) memakai AWAL tag: "(pangkal ayat 144)" RAW 2119811, "(pangkal ayat 145)" RAW 2121372, "(pangkal ayat 146)" RAW 2123666, "(pangkal ayat 147)" RAW 2127487, "(pangkal ayat 148)" RAW 2135895. Selisih 19 kar per batas.

**Rujukan Hamka (D-7163): 6 BENAR, 0 SALAH nomor** (bagian tafsir saja, tanpa Muqaddimah): 4:139 ×2 (segmen 142 — peringatan menyerahkan pimpinan kepada kafir; isi cocok dengan Tanzil); 4:140 ×2 (segmen 143 — Allah mengumpulkan munafik dan kafir di Jahannam; isi cocok); 2:1–4 ×1 (segmen 143 — "Surat al-Baqarah, dengan 4 ayat permulaan" menggambarkan orang beriman; redaksi longgar karena ayat 1 = huruf muqaṭṭaʿāt dan isi orang beriman ada di 2:2–4 — BUKAN D-5958); 14:7 ×1 (segmen 145 — Surat Ibrahim ayat 7, syukur → nikmat ditambah; isi terverifikasi dari Tanzil). Rujukan Muqaddimah Juz 6 dicatat TERPISAH (bukan hitungan utama): 4:157, 4:171, 4:176, 4:11–12, 5:24, Surat 48 (al-Fath) — 4:157/4:171/4:176/4:11–12 dapat diverifikasi isinya dari Tanzil; kaitan 5:24 dengan Badar/Sa'ad adalah klaim historis Hamka (DRAF).

**Hitungan kata Hamka:** 'malaikat' 0×, 'Jibril' 0×, '177 ayat' 0× (1× di seluruh berkas, di muqaddimah surah), 'membaca' ×1 (segmen 143: "membaca al-Quran Surat al-Baqarah" — BUKAN catatan varian), 'dibaca' 0×, 'qiraat' 0×, 'nasakh' 0×.

### §5.2 Quraish Shihab (Tafsir Al-Mishbah) — hanya AYAT 141 yang selamat, sebagian

**Celah primer D-7093 (ditegaskan kembali untuk rentang ini):** tafsir Mishbah **142, 143, 144, 145 TIDAK ADA** di kedua sumber. Tidak ada tag AYAT 142–147 di mishbah2.txt (pencarian dari mentah 1358962: semua −1) maupun di pdftotext (baris 24115–24188: hanya AYAT 141 di baris 24115 dan AYAT 148 di baris 24188). Kedua sumber melompat dari tengah tafsir 141 ("…tetapi pada akhirnya -", pdftotext baris 24176) ke ekor tafsir 147 ("adalah atas izin dan perkenan Tuhan…", header "Kelompok XVI ayat 147" di mishbah2.txt 1362413 / pdftotext baris 24177).

**Koreksi redaksi D-7093 (D-7168; substansi celah TIDAK berubah — lihat §9.4):** 8 form-feed berturut-turut itu HANYA ada di pdftotext (baris 24177: `\x0c`×8 sebelum "Kelompok XVI ayat 1 4 7"); di mishbah2.txt ada **0 form-feed** di seluruh blok 141 (1358962–1363093) — pemisah di sana adalah baris kosong + teks jembatan garbled ("Sekali | nahkan bukannya g bi a saja kaum pada akh nya dak akan menja ` mu 'nin mende").

**AYAT 141 yang selamat (D-7166):** RAW **(1358962, 1362413)**, norm **3.356 kar** = kepala garbled 122 kar + terjemahan 471 kar [rel 122:593] + komentar 2.723 kar + header "Kelompok XVI ayat 141 Surah an-Nisa' (4)" 40 kar [rel 889]. **Proper 3.194 kar** (471 terjemahan + 2.723 komentar). Koreksi terhadap perkiraan dossier lalu ("komentar ≈2.697 kar"): terukur **2.723 kar** (lihat §9.4). Kepala terjemahan sangat garbled di mishbah2.txt ("AYAT 141 Oy Ki A a ia ISO OPS yati adi…"); teks terjemahannya sendiri (471 kar) sudah diringkas di dossier 4:136–140 §5.2 (*fath* vs *naṣīb*; *mukminin* = yang imannya mapan; kutipan "Bukankah kami beserta kamu?" [rel 263] dan "Bukankah kami mampu menguasai kamu, dan membela kamu dari orang-orang mukmin?" [rel 352]).

**Ringkasan isi komentar 141 (kata sendiri):** Shihab menjelaskan orang munafik sebagai orang yang konsisten dalam kemunafikannya sambil menunggu-nunggu musibah menimpa kaum mukminin. Jika mukminin menang, mereka mengaku ikut serta agar mendapat bagian rampasan perang. Jika kafir menang, mereka mengaku mampu menguasai bahkan membunuh kafir itu andai ikut bersama mukminin — tetapi justru melindungi kafir dengan membocorkan rahasia-rahasia mukminin dan menyebarkan isu yang merugikan mereka, agar mendapat bagian dari perolehan kafir. Allah menenangkan hati mukminin yang marah dan kecewa: Allah yang Maha Adil dan Maha Mengetahui detak kalbu akan memberi keputusan di hari Kiamat. "Tidak akan memberi jalan" bermakna ganda: di dunia, Allah tidak membiarkan kafir memusnahkan mukminin; di akhirat, kafir tidak diberi jalan ke surga, tidak pula hujjah yang menunjukkan kekeliruan ajaran mukminin. Pilihan kata dibedakan: kemenangan mukminin disebut *fath* (terbuka — membuka jalan kebenaran dan kebahagiaan), sedangkan perolehan kafir disebut *naṣīb* (bagian) karena hakikatnya bukan kemenangan. Janji itu bersyarat keteguhan mukminin melaksanakan tuntunan agama — karena itu ayat memakai kata *mukminin*, orang yang imannya telah mapan, bukan sekadar "orang yang beriman".

**Ekor 147 (D-7167):** RAW **(1362413, 1363093)**, norm **652 kar** = header 44 kar + "JUZ VI" 6 kar + isi 602 kar (perkiraan dossier lalu "≈602" adalah isi tanpa header — konsisten). Isi ekor: segala kebaikan pada hakikatnya dari Allah semata, sehingga pujian kepada siapa pun akhirnya kembali kepada Allah; Allah memuji diri-Nya, nabi-nabi-Nya, dan hamba-hamba-Nya yang taat, tetapi pujian itu pada hakikatnya kembali kepada diri-Nya.

**Folio (D-7169, rantai ff sebagai angka kerja DRAF; konflik D-6200 tidak dicoba diperbaiki):** ekor AYAT 147 → **618** (tag pdftotext baris 24177, ff-before 638); AYAT 148 → **626** (baris 24188, ff-before 646 — seperti dossier lalu); AYAT 149 → **629** (baris 24298, ff-before 649). Seri jangkar (+5): 623/631/634. Seri marginal cetak = ff+8: 626/634/637. Perhatikan: marginal ekor 147 (626) = ff AYAT 148 — tumpang tindih seri ini sudah dikenal dari konflik D-6200.

**KELOMPOK XVI berakhir; KELOMPOK XVII dimulai (D-7170):** KELOMPOK XVI (AYAT 133–147) berakhir di sini; KELOMPOK XVII (AYAT 148–152) + JUZ VI di RAW 1363093. AYAT 148 blok RAW **(1363109, 1369519)**, norm 6.277 kar (serah terima ke 4:146–150); AYAT 149 di 1369519; AYAT 150 di 1373161; AYAT 151 tag tidak ada; AYAT 152 di 1380098; AYAT 153 di 1381588. Baris pdftotext (split('\n'), bukan splitlines(), karena \x0c): AYAT 141 berakhir baris 24176; baris 24177 = 8×\x0c + "Kelompok XVI ayat 147"; baris 24188 = "\x0cA Y A T 148"; baris 24222 "Kelompok XVII ayat 148"; baris 24263 header AYAT 149; baris 24298 "A Y A T 149"; baris 24389 "Kelompok XVII ayat 150-151"; baris 24471 "Kelompok XVII ayat 152".

**F-334 (D-7171): = 90, TIDAK BERUBAH — dan ini BUKAN +0 terukur.** 4:141 Wajiz (1.119 kar) vs blok Mishbah 141 yang selamat (3.356 kar) = **0 gram-8 baru**. 4:142–145 **TIDAK DAPAT DIUKUR** karena tidak ada blok pembanding Mishbah. Metode terkunci, tidak ada hitung ulang rentang lalu. (F-334 tetap 90.)

**Hitungan kata Mishbah 141:** 'malaikat' 0×, 'Jibril' 0×, 'dibaca'/'membaca' 0×. **Rujukan bernomor: 0** (D-7175) — blok 141 hanya merujuk pada "ayat ini" / "ayat di atas" tanpa nomor surah:ayat (rujukan Mishbah 2 BENAR di dossier lalu — 4:45 dan 6:68 — ada di blok 138-139/140, bukan di 141).

### §5.3 Tahlili (Kemenag, surahquran)

Total **5.524 kar / 734 kata** (141: 2.118/276; 142: 2.045/278; 143: 485/66; 144: 398/50; 145: 478/64).

**4:141.** Munafik selalu menunggu peluang yang menguntungkan diri mereka: kapan musibah menimpa kaum Muslimin, kapan Islam hancur dan kafir menang. Karena ragu, mereka tidak berani bersikap tegas. Jika Muslimin menang, mereka mengaku ikut membantu agar menikmati kemenangan; jika kafir menang, mereka mengaku berusaha keras membantu kafir menghadapi Muslimin agar mendapat bagian. Semua itu semata-mata mencari untung tanpa menanggung risiko. Allah akan menentukan di hari Kiamat siapa yang benar-benar beriman dengan ikhlas dan siapa yang munafik; pahala dan siksa diberikan kepada yang berhak. Selama Muslimin berpegang pada agama dan menyiapkan yang diperlukan, Allah menjamin kemenangan mereka dan tidak akan memberi jalan kepada kafir untuk menang atas mukminin. Dikutip Gāfir/40:51 ("Sesungguhnya Kami akan menolong rasul-rasul Kami dan orang-orang yang beriman…").

**4:142.** Munafik menipu Rasul dengan menampakkan iman dan menyembunyikan kufur — menipu Rasul disamakan dengan menipu Allah; Allah membalas tipu daya mereka (dikutip Āli ʿImrān/3:54 dan perumpamaan api al-Baqarah/2:17: cahaya dilenyapkan, mereka dibiarkan dalam kegelapan). Salat mereka malas karena hati kosong dari iman yang benar, tidak meyakini pahala dan tidak takut ancaman; mereka salat hanya agar disebut Muslim, hanya di hadapan umat Islam, dan hanya pada waktu-waktu tertentu — semata-mata riya.

**4:143.** Munafik kadang memihak mukminin, kadang memihak kafir — tidak ikhlas, hanya mencari keuntungan duniawi dan melepaskan diri dari tekanan kedua belah pihak. Siapa yang disesatkan dari hidayah Allah, tidak ada yang dapat menolong dan menunjukinya ke jalan benar.

**4:144.** Setelah dijelaskan sifat munafik yang tidak tetap pendirian dan bersekongkol dengan kafir, ayat ini melarang kaum Muslimin meniru mereka dan menjadikan kafir sebagai orang kepercayaan.

**4:145.** Munafik diperingatkan akan disiksa di neraka tingkat paling bawah, karena perbuatan mereka dipandang paling jahat: di dalam diri mereka bersemi kekafiran dan kemunafikan, mereka menipu Rasulullah dan orang-orang mukmin. Tidak ada penolong yang dapat menyelamatkan atau meringankan siksa mereka.

### §5.4 Wajiz (surahquran)

Total **3.384 kar / 465 kata** (141: 1.119/157; 142: 935/126; 143: 493/67; 144: 475/62; 145: 362/53).

**4:141.** Munafik yang dibicarakan ayat-ayat di atas senantiasa menunggu peristiwa menyedihkan menimpa mukminin. Jika mukminin menang dan mendapat pertolongan Allah, mereka berkata, "Bukankah kami ikut serta dan turut berperang bersama kamu?" Jika kafir mendapat bagian, mereka berkata, "Bukankah kami turut memenangkanmu, dan membela kamu dari orang mukmin sehingga kamu mendapat bahagian itu?" Allah yang Maha Mengetahui apa yang dilakukan dan disembunyikan serta Mahabijaksana akan memberi keputusan di hari Kiamat; Allah sekali-kali tidak memberi jalan kepada kafir di dunia untuk mengalahkan mukminin, dan tidak pula memberi mereka sedikit pun jalan menuju surga di akhirat.

**4:142.** Usaha munafik menipu Allah menjadi sia-sia; sebaliknya Allahlah yang menipu mereka dengan membiarkan mereka tetap dalam kesesatan. Salat — wajib maupun sunah — mereka lakukan dengan malas, tidak sungguh-sungguh, tidak bersemangat, merasa sangat berat, bahkan tidak senang, karena tidak merasakan nikmatnya. Kalaupun salat, hanya bermaksud riya, ingin dilihat dan dipuji manusia, bukan mengharap rida Allah. Mereka tidak mengingat Allah kecuali di hadapan orang dan sedikit sekali, baik dari segi waktu maupun jumlahnya.

**4:143.** Mereka senantiasa ragu dan bingung antara iman atau kafir: tidak termasuk golongan mukminin dan tidak pula golongan kafir. Keraguan itu karena mereka tidak mengikuti petunjuk Allah dan memilih kesesatan. Barang siapa dibiarkan sesat oleh Allah, wahai Muhammad, sekali-kali kamu tidak akan mendapatkan jalan untuk memberi petunjuk baginya.

**4:144.** Perbuatan munafik memilih kafir sebagai auliya mendapat kecaman Allah. Wahai orang beriman, jangan jadikan kafir sebagai auliya — pemimpin, teman penolong, dan pendukung — dengan meninggalkan mukminin yang imannya mantap. Maukah kamu memberi alasan yang jelas bagi Allah untuk menghukum dan menyiksamu?

**4:145.** Sungguh, munafik di akhirat kelak ditempatkan pada tingkatan paling bawah, paling rendah, dan paling hina dari neraka. Dan kamu, wahai Muhammad dan siapa pun, sama sekali tidak akan mendapat seorang penolong pun bagi mereka dari azab neraka itu.

### §5.5 Jalalayn (surahquran)

Total **2.882 kar / 445 kata** (141: 1.223/188; 142: 766/115; 143: 341/58; 144: 295/43; 145: 257/41).

**4:141.** "Orang-orang" (badal) yang menunggu-nunggu giliran peristiwa menimpamu; jika kamu beroleh kemenangan berikut harta rampasan dari Allah, mereka berkata kepadamu, "Bukankah kami bersama kamu" dalam keagamaan maupun berjihad — lalu mereka diberi bagian rampasan. Sebaliknya jika kafir beroleh nasib baik berupa kemenangan atasmu, mereka berkata kepada kafir: "Bukankah kami turut berjasa memenangkanmu, padahal kalau kami mau, kami mampu pula menahan dan memusnahkanmu tetapi itu tidak kami lakukan? Dan tidakkah kami membela kamu dari orang-orang mukmin, agar mereka tidak beroleh kemenangan, yaitu dengan mengirim berita kepadamu, membukakan rahasia dan siasat mereka?" Allah akan memberi keputusan di antara kamu dengan mereka pada hari Kiamat — memasukkanmu ke surga dan mereka ke neraka. "Allah sekali-kali tidak akan memberi jalan kepada orang kafir terhadap orang-orang beriman" — maksudnya jalan untuk mencelakakan dan membasmi mereka.

**4:142.** Munafik menipu Allah dengan menampakkan hal-hal yang berlawanan dengan kekafiran yang mereka sembunyikan, untuk menghindari hukum-hukum keduniaan; Allah menipu mereka pula — membalas tipuan dengan memberitahukan apa yang mereka sembunyikan kepada nabi-Nya, hingga di dunia rahasia mereka terbuka dan di akhirat mereka menerima siksa. Jika mereka berdiri salat bersama mukminin, mereka berdiri dengan malas, merasa berat. Mereka bersifat riya di hadapan manusia dengan salat itu, dan tidak berzikir kepada Allah kecuali sebentar, disebabkan riya tadi.

**4:143.** Mereka dalam keadaan bimbang, ragu-ragu antara kafir dan iman: tidak masuk kepada golongan kafir dan tidak pula kepada golongan mukminin. "Dan siapa yang disesatkan Allah, maka tidak akan kamu temui baginya jalan" untuk menerima petunjuk.

**4:144.** "Hai orang-orang yang beriman, janganlah kamu ambil orang-orang kafir dan bukan orang-orang mukmin sebagai pelindung! Apakah kamu hendak memberikan kepada Allah buat menyiksamu" dengan mengambil mereka sebagai pelindung itu "suatu alasan yang nyata" — bukti yang tegas atas kemunafikanmu?

**4:145.** "Sesungguhnya orang-orang munafik itu pada tempat (atau tingkat) yang paling bawah dari neraka" — bagian kerak atau dasarnya. "Dan kamu sekali-kali tidak akan mendapatkan seorang penolong pun bagi mereka" — yang akan membebaskannya dari siksa.

### §5.6 Mokhtasar (surahquran)

Total **2.582 kar / 342 kata** (141: 1.077/143; 142: 551/70; 143: 427/55; 144: 335/45; 145: 192/29).

**4:141.** Yaitu orang-orang yang menunggu-nunggu apa yang akan terjadi pada kalian, baik atau buruk. Jika kalian mendapat pertolongan Allah dan rampasan perang, mereka berkata, "Bukankah kami bersama kalian dan menyaksikan apa yang kalian saksikan?" supaya mendapat bagian rampasan. Jika kafir mendapat keberuntungan, mereka berkata kepada kafir, "Bukankah kami telah melindungi, membela dan menjaga kalian dari orang-orang mukmin dengan memberikan bantuan kepada kalian dan menelantarkan mereka?" Kelak Allah memberi keputusan di hari Kiamat: mukminin dibalas dengan surga, munafik dengan kerak neraka. Berkat karunia-Nya Allah tidak akan memberikan hujjah kepada kafir terhadap mukminin pada hari Kiamat; sebaliknya Allah memberikan kesudahan yang baik kepada mukminin.

**4:142.** Munafik menipu Allah dengan memperlihatkan keislaman dan menyembunyikan kekafiran; padahal Allahlah yang menipu mereka — Allah melindungi darah mereka meskipun mengetahui kekafiran mereka, dan menyiapkan hukuman yang sangat berat di akhirat. Apabila berdiri salat, mereka berdiri bermalas-malasan dan tidak menyukainya. Mereka tidak mengingat Allah kecuali hanya sedikit saja, yaitu ketika berjumpa dengan orang-orang mukmin.

**4:143.** Munafik berada dalam kebingungan: tidak bergabung bersama mukminin secara lahir dan batin, dan tidak bersama kafir. Secara lahiriah mereka sejalan dengan mukminin, secara batin sejalan dengan kafir. Barang siapa disesatkan Allah, wahai Rasul, kamu tidak akan menemukan jalan untuk memberinya petunjuk dari kesesatan.

**4:144.** Wahai orang-orang yang beriman kepada Allah dan mengikuti rasul-Nya, jangan jadikan orang yang kafir kepada Allah sebagai teman setia kalian dan mengabaikan mukminin. Apakah dengan tindakan itu kalian ingin agar Allah memiliki alasan kuat dan jelas yang menunjukkan kalian pantas mendapatkan hukuman?

**4:145.** Sesungguhnya munafik akan Allah tempatkan di kerak neraka kelak di hari Kiamat. Kamu tidak akan menemukan satu penolong pun yang dapat melindungi mereka dari azab tersebut.

**Panjang keempat tafsir (D-7172):** Tahlili 5.524 kar / 734 kata; Wajiz 3.384 kar / 465 kata; Jalalayn 2.882 kar / 445 kata; Mokhtasar 2.582 kar / 342 kata.

**Qurano ringkas vs Wajiz (D-7173):** difflib **0,9585 / 0,9881 / 0,9559 / 0,9760 / 1,0000** (ringkas 1.118/936/495/476/362 kar vs Wajiz 1.119/935/493/475/362 kar; perbedaan hanya tanda baca/spasi). Ringkas = Wajiz, seperti rentang lalu.

**Rujukan Tahlili (D-7174): 3 BENAR, 0 SALAH nomor** — 4:141 mengutip **Gāfir/40:51**; 4:142 mengutip **Āli ʿImrān/3:54** dan **al-Baqarah/2:17**; ketiganya terverifikasi isinya dari Tanzil (40:51 "innā la-nanṣuru rusulanā wa-lladhīna āmanū…"; 3:54 "wa-makarū wa-makara llāhu wa-llāhu khayru l-mākirīn"; 2:17 perumpamaan api). Tahlili 143–145 tanpa rujukan bernomor.

**Total rujukan rentang ini (D-7176): 9 BENAR, 0 SALAH** (Hamka 6 + Tahlili 3 + Mishbah 0).

### §5.7 D-1472 — Terjemahan Shihab vs Muntakhab

**D-1472 = 379/379 strong** (374+5). Kelima ayat verbatim False, strong True; "( 1)" 0×. Panjang Shihab/Muntakhab (kar): 940/941, 692/693, 344/345, 586/587, 246/247; kata: 125/125, 91/91, 47/47, 80/80, 34/34. Muntakhab +1 kar tiap ayat — selisihnya tanda baca penutup pada Muntakhab. **Shihab total 2.808 kar / 377 kata; Muntakhab 2.813 kar / 377 kata.** (D-7177)

Rasio Shihab vs R33-bersih: **2,01 / 2,59 / 1,22 / 2,93 / 1,59** — kelima "Terjemahan Shihab" adalah terjemahan bebas yang diperluas, BUKAN anomali seperti 4:92/4:102 (tanpa "( 1)", tanpa uraian tafsir). Rasio tertinggi di rentang ini adalah 144 (2,93): Shihab 144 dibuka "Di antara faktor penyebab kemunafikan adalah…" — kalimat pembuka yang tidak ada padanannya di terjemahan literal. (D-7178)

Catatan sumber: Shihab 142 di surahquran memuat salah ketik "Allah akan mebiarkan mereka bergelimang dalam kejahatan" — dicatat apa adanya, bukan dikoreksi.

### §5.8 Asbab al-nuzul — 0 klaim

**0 klaim asbab untuk rentang ini** (D-7179). Semua hit 'sebab' bersifat kausal ("sebab masih berat…", "Sebab itu maka…", "disebabkan karena…"). Hit 'diturunkan' ×6 dan 'ayat ini turun' ×1 di segmen 145 Hamka menyangkut **Surah al-Ma'idah** (5:3 di Haji Wada' tahun 10; al-Ma'idah sesudah al-Fath) di dalam Muqaddimah Juz 6 — BUKAN asbab untuk 4:141–145.

### §5.9 Qiraat dan nasakh — 0 / 0

**Qiraat: 0 catatan varian** (D-7180). Hamka 'membaca' ×1 (segmen 143: "Seketika kita mulai membaca al-Quran Surat al-Baqarah…") BUKAN catatan varian. Jalalayn 141–145 tidak memuat "dibaca/membaca/qiraat". Mishbah 141 tidak memuat "dibaca/membaca". Tidak ada tabel varian (non-Hafs tetap DRAF tanpa tabel).

**Nasakh: 0 klaim** (D-7181). **E8 tetap TERBUKA:** 'malaikat' 0× di Hamka, Mishbah 141, dan seluruh teks surahquran 141–145; 'Jibril' 0× di mana pun di rentang ini. '177 ayat' 0× di rentang ini (1× di seluruh berkas hamka02.txt, di muqaddimah surah).

## §6 Perbandingan dan temuan

**Kesepakatan keempat tafsir (Tahlili/Wajiz/Jalalayn/Mokhtasar + Hamka):** 141 = munafik menunggu-nunggu dan mengaku ikut pihak yang menang; 142 = tipu daya dibalas Allah, salat malas dan riya; 143 = terombang-ambing tanpa golongan; 144 = larangan menjadikan kafir sebagai pemimpin/penolong; 145 = kerak neraka paling bawah tanpa penolong. Tidak ada perbedaan tafsir yang substansial di antara kelima sumber pada rentang ini. Perbedaan hanya pada penekanan: Jalalayn paling ringkas dan harfiah (membaca *yastaḥwidh* sebagai "menguasai/menahan dan memusnahkan"); Tahlili paling panjang dan memberi konteks (141: jaminan kemenangan bersyarat keteguhan mukminin; 142: salat hanya pada waktu tertentu); Mokhtasar 141 menambahkan "Allah tidak akan memberikan hujjah kepada kafir terhadap mukminin pada hari Kiamat"; Hamka paling panjang dengan perumpamaan ("pucuk aru di puncak bukit", kendaraan meluncur ke jurang, "musuh dalam selimut") dan empat syarat tawbah (144).

**Temuan:**

- **T1 — 4:143 ↔ 4:88 berbagi frasa 7-kata penuh.** "waman yuḍlili l-lahu falan tajida lahu sabīlan" (143:10–16) muncul persis di 4:88 — hanya 2 ayat di seluruh mushaf. Tautan terkuat rentang ini (lihat §8).
- **T2 — 4:141 ↔ 22:69.** "yaḥkumu baynakum yawma l-qiyāmati" (4 kata) hanya di 2 ayat; "fal-lahu yaḥkumu" hanya di 2:113 dan 4:141.
- **T3 — 4:141 ↔ 57:14.** "alam nakun maʿakum" (3 kata) hanya di 2 ayat.
- **T4 — 4:144 ↔ 3:28 ↔ 4:139.** "l-kāfirīna awliyāa min dūni l-mu'minīna" (5 kata) hanya di 3 ayat — rantai larangan menjadikan kafir sebagai wali di dalam Surah 4 sendiri (139 → 144).
- **T5 — Pembuka identik 4:142 ↔ 4:145.** "inna l-munāfiqīna" membuka kedua ayat; frasa ini muncul di 4 ayat (4:142, 4:145, 9:67, 63:1).
- **T6 — Batas Juz 6 Hamka = standar.** Muqaddimah Juz 6 menempatkan Juz 6 di 4:148–176 + 5:1–82, cocok dengan mushaf standar; tidak ada varian seperti Juz 4 Hamka (3:92).
- **T7 — Tanda akhir 145.** R33 berakhir koma, pra-2019 berakhir titik — satu-satunya perbedaan tanda akhir ayat di rentang ini (verifikasi cetak menunggu Bimas).
- **T8 — Shihab 144 rasio 2,93.** Rasio Shihab/R33-bersih tertinggi di rentang ini; pembuka "Di antara faktor penyebab kemunafikan adalah…" adalah ekspansi bebas, bukan anomali.
- **T9 — 4:142 ↔ 2:9.** "yukhādiʿūna l-laha" hanya di 2 ayat — tipu daya terhadap Allah di awal Surah 2 dan di sini.
- **T10 — Rantai "falan tajida lahu".** Frasa ini muncul di 4 ayat (4:52, 4:88, 4:143, 18:17); "tajida lahu sabīlan" hanya di 4:88 dan 4:143.

## §7 Tabel validasi

| Butir | Hasil |
|---|---|
| Teks Arab per ayat vs Tanzil (SHA-256) | ✓ 5/5 COCOK |
| NTOK per ayat vs Tanzil | ✓ 36/19/16/17/11 = 99 |
| QC v4 kata murni | ✓ 5/5 |
| QC v4 strict | ✗ 0/5 (tatweel QC 12 vs Tanzil 0) |
| QC v4 sesudah strip tatweel | ✓ 5/5 |
| AQC strip-U+06ED | ✓ 5/5 (tanpa normalisasi per-lokus) |
| AQC U+0621 vs Tanzil | ✓ 5=5 (tidak ada lokus yang perlu dinormalisasi) |
| Batas mushaf (QC + AQC) | ✓ 5/5 (hal. 101; rukuk 81→82) |
| QAC fetch | ✓ 99/99 |
| Morfologi: 0 mismatch fungsi-vs-akar / kata-vs-tokenline | ✓ |
| Akar baru 0-hit | ✓ 5 akar (dh-b-dh-b, k-s-l, kh-d-ʿ, s-f-l, ḥ-w-dh) |
| Saksi ẓarf baru | ✓ 148, 149 |
| Bimas Kemenag 2019 | ✗ GAGAL ke-69 (403) — §3.5 DRAF |
| Bayna.co | ✗ MATI (404) |
| Saheeh International | ✓ 1.041 kar bersih; `<sup>` 1 |
| R33 vs pra-2019 | ✓ rasio 0,7246/0,6133/0,7273/0,5098/0,8182 |
| Hamka 5 segmen | ✓ koordinat NORM+RAW; proper 17.384/16.990 kar |
| Mishbah 141 | △ SEBAGIAN (proper 3.194 kar; akhir hilang) |
| Mishbah 142–145 | ✗ TIDAK ADA (celah D-7093) |
| F-334 | △ 90 tidak berubah; 142–145 tidak dapat diukur |
| D-1472 | ✓ 379/379 strong |
| D-1503 | ✓ tidak berubah (98/773, 97/772) |
| Rujukan | ✓ 9 BENAR / 0 SALAH |
| Asbab | 0 klaim |
| Qiraat | 0 catatan varian |
| Nasakh | 0 klaim |
| E8 (malaikat 3:47) | TERBUKA (0 hit di rentang ini) |
| D-48 | KONFLIK (tetap) |

## §8 Paralelisme (D-1503)

**D-1503 TIDAK BERUBAH: strip-rub 98 grup / 773 pasangan; keep-rub 97 grup / 772 pasangan.** Kelima ayat rentang ini masing-masing membentuk grup ukuran 1 (tidak ada pasangan paralel penuh di dalam rentang ini).

**Frasa unik per ayat (2-kata / 3-kata):** 141: 19 / 30; 142: 10 / 17; 143: 7 / 9; 144: 4 / 9; 145: 6 / 9. **Total 46 frasa 2-kata + 74 frasa 3-kata = 120 frasa unik.** Frasa maksimal 4+ tiap ayat adalah ayat itu sendiri (141: 36 kata; 142: 19; 143: 16; 144: 17; 145: 11).

**Tautan terkuat (≥2 ayat, 2–3 kata):**

- 4:141: "alam nakun maʿakum" (3 kata, 2 ayat: 4:141, 57:14); "yaḥkumu baynakum yawma l-qiyāmati" (4 kata, 2 ayat: 4:141, 22:69); "fal-lahu yaḥkumu" (2 ayat: 2:113, 4:141); "qālū alam" (2 ayat: 4:97, 4:141); "fa-in kāna lakum" (3 ayat: 4:12, 4:141, 77:39).
- 4:142: "inna l-munāfiqīna" (4 ayat: 4:142, 4:145, 9:67, 63:1); "yukhādiʿūna l-laha" (2 ayat: 2:9, 4:142); "yadhkurūna l-laha" (2 ayat: 3:191, 4:142); "ilā l-ṣalati" (3 ayat: 4:142, 5:6, 5:58).
- 4:143: "waman yuḍlili l-lahu falan tajida lahu sabīlan" (7 kata, 2 ayat: 4:88, 4:143); "bayna dhālika" (7 ayat); "lahu sabīlan" (2 ayat: 4:88, 4:143); "walā ilā" (2 ayat: 4:143, 36:50).
- 4:144: "l-kāfirīna awliyāa min dūni l-mu'minīna" (5 kata, 3 ayat: 3:28, 4:139, 4:144); "aturīdūna an" (2 ayat: 4:88, 4:144); "sul'ṭānan mubīnan" (3 ayat: 4:91, 4:144, 4:153); "lā tattakhidhū" (7 ayat).
- 4:145: "inna l-munāfiqīna" (4 ayat — lihat 142); "tajida lahum" (2 ayat: 4:145, 17:97); "mina l-nāri" (10 ayat); "walan tajida" (5 ayat).

## §9 Penutup

Rentang 4:141–145 selesai didokumentasikan dengan 64 butir D (D-7118–D-7181). Lima akar baru, dua saksi ẓarf baru, satu halaman mushaf baru (101), satu rukuk baru (82). Celah primer D-7093 kini berdampak penuh: Mishbah 142–145 tidak ada di kedua sumber dan 141 hanya selamat sebagian — tetapi Hamka, Tahlili, Wajiz, Jalalayn, dan Mokhtasar lengkap, sehingga perbandingan tafsir rentang ini tetap dapat dikerjakan penuh. F-334 bertahan 90 (tidak terukur untuk 142–145, bukan +0). D-1472 naik ke 379/379 strong. Bimas gagal ke-69; lubang 330 ayat.

### §9.1 Tabel D — putusan koordinator yang diminta

| D | Butir | Status |
|---|---|---|
| D-7118 | Teks Arab 4:141 (Tanzil; SHA `028fa1dd…`) | TERVALIDASI |
| D-7119 | Teks Arab 4:142 (SHA `ec3f5a2f…`) | TERVALIDASI |
| D-7120 | Teks Arab 4:143 (SHA `62648064…`) | TERVALIDASI |
| D-7121 | Teks Arab 4:144 (SHA `c71daf66…`) | TERVALIDASI |
| D-7122 | Teks Arab 4:145 (SHA `7954794c…`) | TERVALIDASI |
| D-7123 | NTOK 36/19/16/17/11 = 99; kumulatif S4 3.152 / J5 2.550 / total 12.749+29 | TERVALIDASI |
| D-7124 | Transliterasi SKB 1987 (0 divergensi vs QAC; koreksi skrip *lṣalawāti*→*l-ṣalati*, *hāʾulāʾi*→*hāulāi*) | TERVALIDASI |
| D-7125 | Waqf 4 (ۚ ×3, ۗ ×1); kumulatif 927; Surah 4 = 221 | TERVALIDASI |
| D-7126 | Codepoint total: syaddah 24, dagger-alif 17, waslah 20, maddah 12, sukun 44, U+06DF 7, fathatan 6, dammatan 2, U+06E5 1, U+0621 5 | TERVALIDASI |
| D-7127 | Bimas gagal ke-69 (API 403 34 byte md5 identik; shell 4.999 byte md5 identik); lubang 330 ayat | TERVALIDASI |
| D-7128 | Bayna.co MATI (404, 5.419 byte, md5 `af56f6dc…` BERBEDA lagi) | TERVALIDASI |
| D-7129 | Saheeh bersih 1.041 kar (401/203/180/148/109); mentah 1.070; `<sup>` 1 (141, foot_note 196153) | TERVALIDASI |
| D-7130 | R33 mentah 1.457 kar, bersih 1.370 kar; `<sup>` 3 (141×1 135184; 142×2 135185, 135186) | TERVALIDASI |
| D-7131 | Pra-2019 1.465 kar (557/275/264/199/170) | TERVALIDASI |
| D-7132 | Rasio difflib R33 vs pra-2019: 0,7246/0,6133/0,7273/0,5098/0,8182 | TERVALIDASI |
| D-7133 | Tanda akhir ayat: 141–144 sama; 145 R33 "," vs pra-2019 "." (BEDA) | TERVALIDASI |
| D-7134 | §3.5 DRAF (R33 = redaksi ketiga, bukan Bimas 2019) | DRAF |
| D-7135 | QC kata murni 5/5; strict 0/5; 5/5 sesudah strip tatweel; tatweel 12 (141×3 kata 16,29,33; 142×3 kata 2,3,6; 143×2 kata 6,9; 144×3 kata 1,6,16; 145×1 kata 2) | TERVALIDASI |
| D-7136 | AQC strip-06ED 5/5 (+06E2 5/5, +tatweel 5/5); U+06ED 5 vs 0; U+0621 5=5; residu pasca-strip kosong 5/5; tanpa normalisasi per-lokus | TERVALIDASI |
| D-7137 | Ilustrasi ke-15 D-5839/D-6039: normalisasi global U+0621→U+0654 merusak 5 lokus (142:13, 143:6, 143:9, 144:3, 144:7) | TERVALIDASI |
| D-7138 | Mushaf: halaman 101 BARU (kelima ayat); rukuk 82 BARU mulai 4:142 (141 masih 81); hizb 10; rubʿ 40; juz 5; QC+AQC sepakat 5/5 | TERVALIDASI |
| D-7139 | Morfologi: 59 berkonten (49T+10D) + 40 fungsi = 99; 0 mismatch | TERVALIDASI |
| D-7140 | 36 akar berbeda; 40 lema; 4 akar berlema ganda (ʾ-m-n, b-y-n, q-w-m, kh-d-ʿ) | TERVALIDASI |
| D-7141 | Akar baru dh-b-dh-b (143:1 *mudhabdhabīna* → *mudhabdhab*; KUADRILITERAL; 0-hit) | TERVALIDASI |
| D-7142 | Akar baru k-s-l (142:12 *kusālā* → *kaslān*; 0-hit) | TERVALIDASI |
| D-7143 | Akar baru kh-d-ʿ (142:3 → *khādaʿa*; 142:6 → *khādiʿ*; 0-hit) | TERVALIDASI |
| D-7144 | Akar baru s-f-l (145:5 *l-asfali* → *asfal*; 0-hit) | TERVALIDASI |
| D-7145 | Akar baru ḥ-w-dh (141:20 *nastaḥwidh* → *istaḥwadha*, bentuk X; 0-hit) | TERVALIDASI |
| D-7146 | Total akar lab 645 (635 TERVALIDASI, 10 DRAF) | TERVALIDASI |
| D-7147 | Lokus DRAF 10 (ʾ-l-h ×7: 141:9, 141:25, 141:32, 142:4, 142:17, 143:12, 144:14; ṣ-l-w ×1: 142:10; n-w-s ×1: 142:14; n-w-r ×1: 145:7) | DRAF |
| D-7148 | Saksi ẓarf baru 148 = *baynakum* 4:141:27 (LOC, b-y-n) | TERVALIDASI |
| D-7149 | Saksi ẓarf baru 149 = *bayna* 4:143:2 (LOC, b-y-n); bebas berikutnya 150 | TERVALIDASI |
| D-7150 | Bukan saksi: *maʿakum* 141:13 (LOC tanpa akar); *yawma* 141:28 (T); *wa-idhā* 142:7 (REM, D-1509); *dūni* 144:9 (N) | TERVALIDASI |
| D-7151 | Lema 142:10 *aṣ-ṣalāh* DRAF per §11 A11 | DRAF |
| D-7152 | Lema 142:14 *nās* DRAF per §11 A2 | DRAF |
| D-7153 | Lema 142:13 *yurāʾūna* → *rāʾā* (bentuk III) | TERVALIDASI |
| D-7154 | Lema 144:11 *aturīdūna* → *arāda* (preseden 4:88:8) | TERVALIDASI |
| D-7155 | Kelas berkonten V 20/N 23/PN 5/P 3/CONJ 1/REM 1/LOC 2/T 1/INTG 1/ADJ 2; fungsi REL 2/P 15/REM 5/INTG 2/LOC 1/CONJ 3/ACC 2/CIRC 1/EXP 1/DEM 3/NEG 1/RSLT 1/VOC 1/PRO 1/SUB 1 | TERVALIDASI |
| D-7156 | Hamka segmen 141 RAW (2118037, 2119811) / NORM (2066783, 2068522); proper 1.639/1.606 kar | TERVALIDASI |
| D-7157 | Hamka segmen 142 RAW (2119811, 2121372) / NORM (2068522, 2070051); proper 1.472/1.441 kar | TERVALIDASI |
| D-7158 | Hamka segmen 143 RAW (2121372, 2123666) / NORM (2070051, 2072299); proper 2.223/2.177 kar | TERVALIDASI |
| D-7159 | Hamka segmen 144 RAW (2123666, 2127487) / NORM (2072299, 2076043); proper 3.738/3.662 kar | TERVALIDASI |
| D-7160 | Hamka segmen 145 RAW (2127487, 2135895) / NORM (2076043, 2084242); proper 8.312/8.104 kar (tafsir 147 2.482 + Muqaddimah Juz 6 5.622) | TERVALIDASI |
| D-7161 | Hamka total proper RAW 17.384 / NORM 16.990 kar; halaman ≈1483–1493+; footer "1492 Tafsir Al-Azhar (Juzu' 6)" RAW 2135334 | TERVALIDASI |
| D-7162 | Muqaddimah Juz 6 (5.622 kar) di segmen 145: Juz 6 = 4:148–176 + 5:1–82; "Selesai JUZU 6" kemungkinan OCR untuk "Selesai Juzu' 5" (DRAF); batas Juz 6 Hamka di 4:148 = standar | TERVALIDASI (DRAF untuk "Selesai JUZU 6") |
| D-7163 | Hamka rujukan 6 BENAR / 0 salah (4:139 ×2, 4:140 ×2, 2:1–4 ×1, 14:7 ×1); rujukan Muqaddimah dicatat terpisah | TERVALIDASI |
| D-7164 | "(ujung ayat 147)" 0× bentuk bersih; ADA varian terbelah baris "(ujung \nayat 147)" RAW 2129519 / NORM 2078029 | TERVALIDASI |
| D-7165 | Inkonsistensi konvensi batas Hamka: segmen 141 mulai AKHIR tag (2118037) vs batas lain AWAL tag (selisih 19 kar) — CATAT, minta putusan koordinator | DRAF (putusan diminta) |
| D-7166 | Mishbah AYAT 141 yang selamat: RAW (1358962, 1362413), norm 3.356 kar; proper 3.194 kar (tr 471 + komentar 2.723); kepala garbled 122 kar; header 40 kar | TERVALIDASI |
| D-7167 | Mishbah ekor 147: RAW (1362413, 1363093), norm 652 kar (header 44 + "JUZ VI" 6 + isi 602) | TERVALIDASI |
| D-7168 | Celah D-7093: Mishbah 142–145 TIDAK ADA di kedua sumber; koreksi redaksi: 8 form-feed HANYA di pdftotext baris 24177, 0 di mishbah2.txt (substansi celah tidak berubah) | TERVALIDASI |
| D-7169 | Folio rantai ff: ekor 147 → 618; AYAT 148 → 626; AYAT 149 → 629; jangkar +5: 623/631/634; marginal ff+8: 626/634/637; konflik D-6200 tidak dicoba diperbaiki | DRAF |
| D-7170 | KELOMPOK XVI (133–147) berakhir; KELOMPOK XVII (148–152) + JUZ VI di 1363093; AYAT 148 blok (1363109, 1369519) norm 6.277 kar; AYAT 149 di 1369519; 150 di 1373161; 151 tag tidak ada; 152 di 1380098; 153 di 1381588 | TERVALIDASI |
| D-7171 | F-334 = 90 TIDAK BERUBAH (bukan +0 terukur): 141 → 0 gram baru; 142–145 TIDAK DAPAT DIUKUR (tanpa pembanding Mishbah) | TERVALIDASI |
| D-7172 | Tahlili 5.524 kar / 734 kata; Wajiz 3.384 / 465; Jalalayn 2.882 / 445; Mokhtasar 2.582 / 342 | TERVALIDASI |
| D-7173 | Qurano ringkas vs Wajiz 0,9585/0,9881/0,9559/0,9760/1,0000 | TERVALIDASI |
| D-7174 | Rujukan Tahlili 3 BENAR / 0 salah (40:51, 3:54, 2:17 — isi terverifikasi dari Tanzil); 143–145 tanpa rujukan bernomor | TERVALIDASI |
| D-7175 | Mishbah 141: 0 rujukan bernomor | TERVALIDASI |
| D-7176 | Total rujukan rentang 9 BENAR / 0 salah (Hamka 6 + Tahlili 3 + Mishbah 0) | TERVALIDASI |
| D-7177 | D-1472 = 379/379 strong; Shihab 2.808 kar / 377 kata; Muntakhab 2.813 kar / 377 kata; "( 1)" 0×; Muntakhab +1 kar tiap ayat | TERVALIDASI |
| D-7178 | Rasio Shihab/R33-bersih 2,01/2,59/1,22/2,93/1,59 — terjemahan bebas yang diperluas, BUKAN anomali (144 tertinggi 2,93) | TERVALIDASI |
| D-7179 | Asbab 0 klaim untuk 4:141–145; 'diturunkan'/'ayat ini turun' di segmen 145 menyangkut al-Ma'idah (Muqaddimah Juz 6), bukan asbab rentang ini | TERVALIDASI |
| D-7180 | Qiraat 0 catatan varian (Hamka 'membaca' ×1 di segmen 143 BUKAN catatan varian) | TERVALIDASI |
| D-7181 | Nasakh 0 klaim; E8 tetap TERBUKA ('malaikat' 0×, 'Jibril' 0× di rentang ini) | TERVALIDASI |

### §9.2 Pertanyaan terbuka (keputusan koordinator diminta)

1. **Lima akar baru** (dh-b-dh-b, k-s-l, kh-d-ʿ, s-f-l, ḥ-w-dh); total akar lab 645 (635 TERVALIDASI, 10 DRAF). Minta pengesahan.
2. **Dua saksi ẓarf baru** 148 (*baynakum* 4:141:27) dan 149 (*bayna* 4:143:2); bebas berikutnya 150. Minta pengesahan.
3. **Konvensi batas Hamka (D-7165):** segmen 141 mulai di AKHIR tag "(pangkal ayat 143)" (2118037) vs semua batas lain di AWAL tag (selisih 19 kar). Apakah awal segmen 141 tetap seperti serah terima (terkunci), atau diselaraskan ke AWAL tag (2118018)? Jangan diputuskan sendiri oleh tim dossier.
4. **Koreksi redaksi D-7093 (D-7168):** 8 form-feed hanya di pdftotext, 0 di mishbah2.txt. Substansi celah tidak berubah; minta pencatatan koreksi ini.
5. **F-334 = 90 (D-7171):** bertahan tanpa pertambahan terukur; 142–145 tidak dapat diukur. Minta pengesahan pembacaan ini (bukan +0 terukur).
6. **D-1472 = 379/379 strong (D-7177–D-7178):** Shihab 141–145 terjemahan bebas yang diperluas, BUKAN anomali (rasio 2,01/2,59/1,22/2,93/1,59). Minta pengesahan.
7. **Inkonsistensi lema di tabel lab lalu:** *ṣalāh* (4:43:6, 4:77:10) vs *aṣ-ṣalāh* (4:101–103, dipakai di sini, 142:10); *nās* TERVALIDASI (4:53/4:54) vs DRAF per §11 A2 (dipakai di sini, 142:14). Apakah tabel lalu diperbaiki, atau inkonsistensi dicatat saja?
8. **"Selesai JUZU 6" (D-7162):** kemungkinan OCR untuk "Selesai Juzu' 5" (DRAF); Muqaddimah Juz 6 (5.622 kar) di dalam segmen 145 Hamka dicatat terpisah seperti Muqaddimah Juz 4. Minta pengesahan pemisahan ini.
9. **Rujukan:** Hamka 6 BENAR / 0 salah (rujukan Muqaddimah Juz 6 dicatat terpisah); Tahlili 3 BENAR / 0 salah (40:51, 3:54, 2:17); Mishbah 141: 0 rujukan bernomor. Minta pengesahan.
10. **Tindak lanjut manusia (bukan tugas dossier):** cari cetakan/PDF lain Mishbah jilid 2, folio **618–625** (ujung bawah 618 kini terkonfirmasi dari ekor 147, D-7169) — untuk menutup celah 142–147.

### §9.3 Serah terima ke 4:146–150

- **Hamka:** segmen 146 (tafsir 148) dimulai RAW **2135895** / NORM **2084242** (kepala setelah tag "(pangkal ayat 148)" di RAW 2135895: "Kalau dikatakan Allah tidak suka, niscaya Allah mem-bencinya. Maka amatlah benci menyiar-nyiarkan…").
- **Mishbah:** AYAT 148 dibuka mentah **1363109**; blok (1363109, 1369519), norm 6.277 kar; KELOMPOK XVII (AYAT 148–152) + JUZ VI di 1363093; folio ff **626** (jangkar 631, marginal 634); tag pdftotext AYAT 148 baris 24188 (bentuk garbled "A Y A T 148"; split('\n') bukan splitlines() karena \x0c). AYAT 149 folio ff 629; AYAT 149 di 1369519; AYAT 150 di 1373161; AYAT 151 tag tidak ada; AYAT 152 di 1380098; AYAT 153 di 1381588.
- **Mushaf:** halaman 101, rukuk 82, hizb 10, rubʿ 40, juz 5 berlanjut (Juz 6 dimulai 4:148 — dikonfirmasi footer Hamka "(Juzu' 6)" 1492 + Muqaddimah Juz 6).
- **Celah Mishbah 142–147 tetap terbuka** (tindak lanjut manusia: cetakan/PDF lain Mishbah jilid 2, folio 618–625).
- **Nomor D berikutnya: D-7182. Saksi ẓarf bebas berikutnya: 150.** D-1472 = 379/379 strong; D-1503 98/773, 97/772 (tidak berubah); E8 tetap TERBUKA; D-48 tetap KONFLIK; F-334 = 90; Bimas gagal ke-69, lubang 330 ayat (3:16–200 + 4:1–145); Bayna.co MATI (404).

### §9.4 Koreksi terhadap dossier lalu

1. **Redaksi D-7093 (dossier 4:136–140 §5.2):** "dipisahkan 8 form-feed berturut-turut (8 halaman kosong)" — yang benar: 8 form-feed itu HANYA ada di pdftotext (baris 24177); di mishbah2.txt ada 0 form-feed di seluruh blok 141 (1358962–1363093); pemisah di sana adalah baris kosong + teks jembatan garbled. Substansi celah (Mishbah 142–147 hilang dari kedua sumber) TIDAK berubah.
2. **Komentar Mishbah 141 (dossier 4:136–140 §5.2):** perkiraan "komentar ≈2.697 kar" dikoreksi menjadi terukur **2.723 kar** (proper 3.194 kar = terjemahan 471 + komentar 2.723; norm blok 3.356 kar = kepala garbled 122 + terjemahan 471 + komentar 2.723 + header 40).
3. **Ekor 147 (dossier 4:136–140 §5.2):** perkiraan "≈602 kar" sudah benar sebagai **isi** (tanpa header); total norm ekor terukur **652 kar** (header 44 + "JUZ VI" 6 + isi 602).
4. **Folio ekor 147:** terukur **ff 618** (tag pdftotext baris 24177, ff-before 638) — mengisi ujung bawah rentang folio 618–625 untuk pencarian cetakan lain (butir §9.2 nomor 10).

---

*Berkas kerja rentang ini: `analisis-4-141-145.py/.out`, `analisis-tafsir-4-141-145.py/.out`, `translit-4-141-145.py/.out`, `paralel-4-141-145.py/.out`, `parse-qac-4-141-145.py/.out`, `morph-rows-4-141-145.json`, `morph-table-4-141-145.json`, `surahquran-4-141-145-parsed.json`, `hamka-4-141-145.txt`, `mishbah-4-141-145.txt`, `mishbah-4-141-145-segments.json`, `qac-4-141-145/` (99 berkas), `qc-4-141-145/` (5 berkas), `aqc-4-141.json` … `aqc-4-145.json`, `aqc-id-4-141.json` … `aqc-id-4-145.json`, `fetch-4-141-145-web.py`, `fetch-4-141-145-qac.py`.*
