# Dossier Ar-Ra'd (QS 13) — Rentang 13:31–35

**Surah:** Ar-Ra'd (QS 13) · **Rentang:** 13:31–35 (5 ayat) · **Tanggal kerja:** 2026-12-10
**Pekerja:** subagent dossier QS 13 (rentang 13:31–35) · **Koordinator:** parent orchestrator
**Alokasi nomor rentang ini:** D-19721–D-19780 (terpakai D-19721–D-19758; D-19759–D-19780 tidak terpakai) · P1767–P1774 · Q725–Q728 · saksi ẓarf 1202–1211 (semuanya tidak terpakai — §4.4)
**Status berkas:** SELESAI — siap diserahkan ke koordinator. JANGAN push (instruksi tugas). JANGAN bangun prototipe. Prompt cross-check hanya ditulis, tidak dikirim.

## §1 Pendahuluan

Rentang 13:31–35 adalah lima ayat penutup paruh pertama QS 13 (ayat 31–35 dari 43 ayat). Isinya: kebesaran Al-Qur'an sebagai mukjizat dan tuntutan mukjizat kaum musyrik (13:31), hiburan kepada Rasul atas ejekan terhadap para rasul terdahulu (13:32), celaan terhadap kemusyrikan dan pertanyaan retoris tentang sekutu Allah (13:33), azab dunia dan akhirat bagi orang kafir (13:34), serta perumpamaan surga bagi orang bertakwa berhadapan dengan neraka bagi orang kafir (13:35). Ayat 13:35 membuka rubʿ baru (rubʿ 102) dan halaman baru (254); pergantian rukuk terjadi di 13:32 (D-19737).

Baseline koordinator QS 13 — mentah 933 kata − 4 basmalah − 74 tanda waqf = **855 token harapan** — **TERKONFIRMASI** oleh hitungan programatis atas berkas Tanzil: raw split total 933, tanda waqf standalone 74, basmalah 4 kata (13:1) → 933 − 74 − 4 = 855 (D-19721, §3.1). Bukan selisih. Rentang ini menyumbang **136 token** (D-19722).

Hamka dan Mishbah **TIDAK ADA** untuk QS 13 (§5.1, §5.2; P1768, P1769). Bimas gagal (403) dan Bayna.co mati (404) — keduanya direkam buktinya, bukan dikarang (§3.2, §3.3; P1767). Terjemahan Kemenag 2019 (§3.5) berstatus **DRAF** karena sumber terjemahan resmi (Bimas) tidak dapat diakses; teks R33 yang dipakai berasal dari Quran.com (tr33) dan disilang dengan pra-2019 (AQC id.indonesian).

### Tabel ringkasan angka rentang

| Ukuran | 13:31 | 13:32 | 13:33 | 13:34 | 13:35 | Total |
|---|---|---|---|---|---|---|
| Token QAC (NTOK) | 51 | 13 | 39 | 14 | 19 | **136** |
| Karakter Arab (Tanzil) | 424 | 121 | 316 | 116 | 191 | **1.168** |
| Tanda waqf | 4 | 1 | 4 | 2 | 5 | **16** |
| Token berkonten (T/D) | 31 (26/5) | 8 (7/1) | 22 (20/2) | 8 (6/2) | 15 (14/1) | **84 (73/11)** |
| Token fungsi | 20 | 5 | 17 | 6 | 4 | **52** |
| Akar berbeda | — | — | — | — | — | **64** |
| Lema berbeda | — | — | — | — | — | **72** |
| Akar baru | 1 (q-r-ʿ) | 0 | 0 | 0 | 0 | **1** |
| Saksi ẓarf baru | 0 | 0 | 0 | 0 | 0 | **0** |
| D-1472 terjemahan-saja | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | **5/5** |
| D-1472 teks-utuh | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | **5/5** |
| Saheeh bersih (kar) | 551 | 162 | 450 | 157 | 252 | **1.572** |
| Kemenag 2019 R33 (kar) | 610 | 210 | 567 | 146 | 276 | **1.809** |
| Tahlili (kar/kata) | 4.165/575 | 577/81 | 2.496/351 | 278/40 | 998/128 | **8.514/1.175** |
| Wajiz (kar/kata) | 997/131 | 515/71 | 1.079/146 | 351/55 | 684/93 | **3.626/496** |
| Jalalayn (kar/kata) | 2.129/307 | 508/70 | 1.261/193 | 289/49 | 706/106 | **4.893/725** |
| Mokhtasar (kar/kata) | 1.218/160 | 466/61 | 986/138 | 353/53 | 612/71 | **3.635/483** |
| Shihab (kar/kata) | 1.126/156 | 381/54 | 1.096/153 | 328/50 | 596/81 | **3.527/494** |
| Muntakhab (kar/kata) | 1.127/156 | 382/54 | 1.097/153 | 329/50 | 597/81 | **3.532/494** |

Angka kumulatif di dossier ini (total lab, Juz 13, Bimas kumulatif, D-1472 kumulatif, waqf kumulatif) semuanya **turunan lokal bertag "REKONSILIASI KOORDINATOR"** — koordinator yang menetapkan angka resmi.

## §2 Metode

Sumber dan prosedur mengikuti pola dossier QS 12 (contoh: `dossier-al-yusuf-12-6-10.md`, §1–§9 + Berkas kerja) dan standar lab:

1. **Teks Arab** hanya dari `tanzil/quran-uthmani-txt2.txt`, SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — **COCOK** (terverifikasi 2026-12-10). Diambil programatis; SHA-256 per ayat tercantum di §3.1. Arab tidak diketik tangan; encoding Tanzil tidak dinormalisasi; tatweel tidak disalin dari Quran.com.
2. **Morfologi** dari QAC Leeds (rute `wordmorphology.jsp`), fetch 136/136, bad=[]; disilang Bayna.co/Quran.com bila tersedia — keduanya tidak tersedia untuk rentang ini (Bayna 404; Quran.com tidak dipakai sebagai sumber Arab). Nomor kata AQC dikonversi ke nomor morph bila ada waqf sebelumnya.
3. **Terjemahan terkunci:** Kemenag 2019 + Saheeh International. Transliterasi SKB 1987; bentuk yang dipakai adalah bentuk QAC (33 selisih skrip-vs-QAC dicatat di §3.1).
4. **Status jujur:** TERVALIDASI atau DRAF. Kartu tafsir kosong tidak diisi dari tafsir lain. Qiraat non-Hafs seluruhnya DRAF, tanpa tabel varian dari ingatan.
5. **Token = token QAC.** Tanda waqf (ۚ U+06DA, ۖ U+06D6, ۗ U+06D7, ۞ U+06DE, ۘ U+06D8) dihitung sebagai waqf, BUKAN token.
6. **Cek akar baru ORDER-AWARE** atas SEMUA morph-table/morph-rows QS 3–12 + cek pola eksak atas berkas `.md` (kecuali `dossier-13-*.md` yang ditulis paralel). Sebutan FP di dossier lain BUKAN atestasi (pelajaran QS 12 K2).
7. **Kriteria saksi:** lokus temporal/ẓarf berakar TERVALIDASI → saksi; T murni fungsi tanpa akar → BUKAN saksi; nama diri tanpa akar → 'nama diri' (R-QS11-11).
8. **REF_PAT** untuk rujukan Tahlili menangkap huruf ḥ (U+1E25), rentang "45-47", dan format berkurung "( al-Anʿām/6: 38 )" (pelajaran QS 12).
9. **D-1472** diukur terjemahan-saja (D-7540) + teks-utuh per ayat dengan skrip `d1472-ulang-13-31-35.py`; direkam apa adanya, tidak diputuskan sendiri bila ada kegagalan.
10. **D-1503** cek paralelisme ayat-utuh (`paralel-13-31-35.py`); header historis skrip dicatat sebagai baseline, bukan angka baru.
11. Perintah verifikasi aman exit code (`grep -c ... || true`, `diff ... || true`); nilai dari hitungan/output, bukan exit code.

**Angka awal rentang ini (dari rekonsiliasi QS 12, tugas koordinator):** D-19361, P1719, Q701, saksi 1142, waqf 2.265, token lab 31.805, akar 971 (961 T, 10 D), Juz 13 running 930, Bimas 284/1.398, D-1472 1.445/1.448 (terjemahan-saja) dan 741/747 (teks-utuh). F-334 = 95. E8 TERBUKA. D-48 KONFLIK.

**Jebakan adaptasi skrip rentang ini (D-19756; pelajaran untuk pekerja berikutnya):**
- (a) `fetch-13-31-35-web.py` hasil sed dari pola QS 12 sempat mengambil surahquran **sora-12** (QS 12) — dibuang, diambil ulang sora-13; slug Qurano perkiraan `13-ar-rad` mengembalikan **404** (begitu juga `13-ar-raad`); slug benar **`13-ar-ra-d`** (koreksi koordinator 2026-12-09 20:07 PST; sudah diperbaiki sebelum koreksi tiba; 200 kelima ayat, terverifikasi QS 13).
- (b) `parse-qac-13-31-35.py`: regex head/tokenline kehilangan escape kurung sesudah sed (head kosong) — diperbaiki.
- (c) Bagian Tanzil `parse-qac-13-31-35.py` masih `p[0]=='12'` dan `range(6,11)` sisa — KeyError; diperbaiki.
- (d) `analisis-13-31-35.py` bagian codepoint/QC/AQC sempat membaca Tanzil QS 12 (`p[0]=='12'`) dan total AQC masih `range(6,11)` — KeyError (32,14) lalu (6); diperbaiki, `.out` diulang penuh. Angka di dossier ini dari run yang sudah benar.
- (e) `translit-13-31-35.py`: label "12:" dan "baris Tanzil mentah 8 split" — diperbaiki ke "13:" / 24 split. Pemotongan transliterasi tidak berlaku karena `words_of` sudah membuang ۞ (baris mentah 13:35 = 24 split).

## §3 Teks dan terjemahan

### §3.1 Arab Tanzil + transliterasi (D-19721, D-19722, D-19723, D-19724, D-19725)

Teks Arab di bawah ini disalin programatis dari berkas Tanzil (bukan ketikan tangan) dan diverifikasi SHA-256 per ayat. Transliterasi memakai bentuk QAC (SKB 1987, periksa huruf Arab sebenarnya; mis. r-h-q bukan r-ḥ-q).

| Ayat | Token | Kar Arab | Waqf | SHA-256 (Tanzil) |
|---|---|---|---|---|
| 13:31 | 51 | 424 | ۗ×3, ۚ×1 (4) | `8e09153346598725aa3276fd9f99eb20600e1a17ec2f06e373215f123243a872` |
| 13:32 | 13 | 121 | ۖ×1 (1) | `201e84712566a88e3fd2d5312e167695138cbd984bd94316b41bd9a2a75b08b8` |
| 13:33 | 39 | 316 | ۗ×3, ۚ×1 (4) | `c81934c8233a0e69dd6ece5799caeb237120a264bd928c4cd976e4a79383f747` |
| 13:34 | 14 | 116 | ۖ×2 (2) | `ad14191ac34b58ed9e6322a9772d0933f0e616dc2744f3da79da2b21960a9bda` |
| 13:35 | 19 | 191 | ۞×1, ۖ×3, ۚ×1 (5) | `b79ccd0be2916318cffdb7bed404ea51d2b1e328450f1ad50d74a644f7691927` |
| **Total** | **136** | **1.168** | **16** | — |

Waqf rentang (dari `parse-qac-13-31-35.out`): ۗ 6, ۚ 3, ۖ 6, ۞ 1 — **total 16**. Waqf kumulatif s.d. 12:111 = 2.265 → turunan lokal +16 = **2.281** (REKONSILIASI KOORDINATOR).

**13:31 (51 token):**
وَلَوْ أَنَّ قُرْءَانًا سُيِّرَتْ بِهِ ٱلْجِبَالُ أَوْ قُطِّعَتْ بِهِ ٱلْأَرْضُ أَوْ كُلِّمَ بِهِ ٱلْمَوْتَىٰ ۗ بَل لِّلَّهِ ٱلْأَمْرُ جَمِيعًا ۗ أَفَلَمْ يَا۟يْـَٔسِ ٱلَّذِينَ ءَامَنُوٓا۟ أَن لَّوْ يَشَآءُ ٱللَّهُ لَهَدَى ٱلنَّاسَ جَمِيعًا ۗ وَلَا يَزَالُ ٱلَّذِينَ كَفَرُوا۟ تُصِيبُهُم بِمَا صَنَعُوا۟ قَارِعَةٌ أَوْ تَحُلُّ قَرِيبًا مِّن دَارِهِمْ حَتَّىٰ يَأْتِىَ وَعْدُ ٱللَّهِ ۚ إِنَّ ٱللَّهَ لَا يُخْلِفُ ٱلْمِيعَادَ

Transliterasi (QAC): walaw anna qur'ānan suyyirat bihi l-jibālu aw quṭṭiʿat bihi l-arḍu aw kullima bihi l-mawtā bal lillahi l-amru jamīʿan afalam yāy'asi alladhīna āmanū an law yashāu l-lahu lahadā l-nāsa jamīʿan walā yazālu alladhīna kafarū tuṣībuhum bimā ṣanaʿū qāriʿatun aw taḥullu qarīban min dārihim ḥattā yatiya waʿdu l-lahi inna l-laha lā yukh'lifu l-mīʿāda

**13:32 (13 token):**
وَلَقَدِ ٱسْتُهْزِئَ بِرُسُلٍ مِّن قَبْلِكَ فَأَمْلَيْتُ لِلَّذِينَ كَفَرُوا۟ ثُمَّ أَخَذْتُهُمْ ۖ فَكَيْفَ كَانَ عِقَابِ

Transliterasi (QAC): walaqadi us'tuh'zi-a birusulin min qablika fa-amlaytu lilladhīna kafarū thumma akhadhtuhum fakayfa kāna ʿiqābi

**13:33 (39 token):**
أَفَمَنْ هُوَ قَآئِمٌ عَلَىٰ كُلِّ نَفْسٍۭ بِمَا كَسَبَتْ ۗ وَجَعَلُوا۟ لِلَّهِ شُرَكَآءَ قُلْ سَمُّوهُمْ ۚ أَمْ تُنَبِّـُٔونَهُۥ بِمَا لَا يَعْلَمُ فِى ٱلْأَرْضِ أَم بِظَٰهِرٍ مِّنَ ٱلْقَوْلِ ۗ بَلْ زُيِّنَ لِلَّذِينَ كَفَرُوا۟ مَكْرُهُمْ وَصُدُّوا۟ عَنِ ٱلسَّبِيلِ ۗ وَمَن يُضْلِلِ ٱللَّهُ فَمَا لَهُۥ مِنْ هَادٍ

Transliterasi (QAC): afaman huwa qāimun ʿalā kulli nafsin bimā kasabat wajaʿalū lillahi shurakāa qul sammūhum am tunabbiūnahu bimā lā yaʿlamu fī l-arḍi am biẓāhirin mina l-qawli bal zuyyina lilladhīna kafarū makruhum waṣuddū ʿani l-sabīli waman yuḍ'lili l-lahu famā lahu min hādin

**13:34 (14 token):**
لَّهُمْ عَذَابٌ فِى ٱلْحَيَوٰةِ ٱلدُّنْيَا ۖ وَلَعَذَابُ ٱلْـَٔاخِرَةِ أَشَقُّ ۖ وَمَا لَهُم مِّنَ ٱللَّهِ مِن وَاقٍ

Transliterasi (QAC): lahum ʿadhābun fī l-ḥayati l-dun'yā walaʿadhābu l-ākhirati ashaqqu wamā lahum mina l-lahi min wāqin

**13:35 (19 token):**
۞ مَّثَلُ ٱلْجَنَّةِ ٱلَّتِى وُعِدَ ٱلْمُتَّقُونَ ۖ تَجْرِى مِن تَحْتِهَا ٱلْأَنْهَٰرُ ۖ أُكُلُهَا دَآئِمٌ وَظِلُّهَا ۚ تِلْكَ عُقْبَى ٱلَّذِينَ ٱتَّقَوا۟ ۖ وَّعُقْبَى ٱلْكَٰفِرِينَ ٱلنَّارُ

Transliterasi (QAC): mathalu l-janati allatī wuʿida l-mutaqūna tajrī min taḥtihā l-anhāru ukuluhā dāimun waẓilluhā til'ka ʿuq'bā alladhīna ittaqaw waʿuq'bā l-kāfirīna l-nāru

**Baseline QS 13 (D-19721):** raw split total QS 13 = 933; tanda waqf standalone 74 (ۚ 29, ۗ 17, ۖ 24, ۞ 3, ۙ 1); basmalah 4 kata (13:1). 933 − 74 − 4 = **855 token harapan — TERKONFIRMASI**, cocok dengan baseline koordinator (bukan selisih).

**Selisih skrip-vs-QAC (D-19723): 33 selisih** dihitung programatis (`/tmp/diff-translit-13.py` — bukan berkas kerja permanen; skrip membandingkan baris transliterasi `translit-13-31-35.out` dengan bentuk pertama `tokenline` tiap baris `morph-rows-13-31-35.json`). Dossier memakai bentuk QAC. Daftar lengkap (skrip → QAC):
- 13:31 (12): 31:3 `qurānan` → `qur'ānan`; 31:10 `larḍu` → `l-arḍu`; 31:16 `lillāhi` → `lillahi`; 31:17 `lamru` → `l-amru`; 31:20 `yāyʾsi` → `yāy'asi`; 31:25 `yashāʾu` → `yashāu`; 31:26 `llāhu` → `l-lahu`; 31:28 `lnāsa` → `l-nāsa`; 31:44 `yaʾtiya` → `yatiya`; 31:46 `llāhi` → `l-lahi`; 31:48 `llāha` → `l-laha`; 31:50 `yukhlifu` → `yukh'lifu`.
- 13:32 (1): 32:2 `istuhziʾa` → `us'tuh'zi-a`.
- 13:33 (8): 33:3 `qāʾimun` → `qāimun`; 33:10 `lillāhi` → `lillahi`; 33:11 `shurakāʾa` → `shurakāa`; 33:15 `tunabbiʾūnahu` → `tunabbiūnahu`; 33:20 `larḍi` → `l-arḍi`; 33:32 `lsabīli` → `l-sabīli`; 33:34 `yuḍlili` → `yuḍ'lili`; 33:35 `llāhu` → `l-lahu`.
- 13:34 (3): 34:4 `l-ḥayawāti` → `l-ḥayati`; 34:5 `ldunyā` → `l-dun'yā`; 34:12 `llāhi` → `l-lahi`.
- 13:35 (9): 35:2 `l-jannati` → `l-janati`; 35:5 `l-muttaqūna` → `l-mutaqūna`; 35:9 `lanhāru` → `l-anhāru`; 35:11 `dāʾimun` → `dāimun`; 35:13 `tilka` → `til'ka`; 35:14 `ʿuqbā` → `ʿuq'bā`; 35:16 `ittaqaū` → `ittaqaw`; 35:17 `waʿuqbā` → `waʿuq'bā`; 35:19 `lnāru` → `l-nāru`.
- Pola selisih: (i) skrip menulis hamzah sebagai ʾ (U+02BE) sedangkan QAC memakai apostrof lurus (') atau menghilangkannya (`yashāʾu` → `yashāu`, `qāʾimun` → `qāimun`); (ii) skrip menggabung prefiks l- (`larḍu`, `lnāsa`, `llāhu`) sedangkan QAC memakai tanda hubung (`l-arḍu`, `l-nāsa`, `l-lahu`); (iii) `l-ḥayawāti` (skrip, dari wazan ḥayāh) vs `l-ḥayati` (QAC); (iv) `ittaqaū` vs `ittaqaw` (waw akhir).

**Codepoint rentang (D-19725; dari `analisis-13-31-35.out`):** syaddah 44, dagger-alif 7, waslah 28, maddah 5, sukun 60, U+06DF 9, fathatan 4, dammatan 4, kasratan 5, U+06E5 2, U+06ED 1, U+0654 3, tatweel 3, U+0621 4; U+06E0 0, U+06E2 0, U+06E6 0. Per ayat:
- 13:31: sukun 22, syaddah 17, fathatan 4, U+0621 3, waslah 11, dagger-alif 2, U+06DF 4, U+0654 1, tatweel 1, maddah 2, dammatan 1.
- 13:32: waslah 1, sukun 8, kasratan 1, syaddah 3, U+06DF 1.
- 13:33: sukun 16, maddah 2, dammatan 1, dagger-alif 2, syaddah 10, kasratan 3, U+06ED 1, U+06DF 3, U+0621 1, U+06E5 2, U+0654 1, tatweel 1, waslah 4.
- 13:34: syaddah 5, sukun 4, dammatan 1, dagger-alif 1, waslah 4, U+0654 1, tatweel 1, kasratan 1.
- 13:35: syaddah 9, waslah 8, sukun 10, dagger-alif 2, maddah 1, dammatan 1, U+06DF 1.
- Codepoint baru vs Surah 2: **[] (tidak ada)**.
- Tanzil bertatweel 3 lokus: 31:20 *yāy'asi*, 33:15 *tunabbiūnahu*, 34:7 *l-ākhirati* (indeks mentah; lihat D-19736 untuk konversi ke indeks QAC).

### §3.2 Bimas (D-19726; P1767)

**GAGAL — direkam buktinya, bukan dikarang.** Fetch `fetch-13-31-35-web.py`:
- Bimas web-api: **403**, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — **identik** dengan rentang lalu (berkas `bimas-13-31-35-webapi-verses.json`, `bimas-13-31-35-webapi-quran.json`).
- Bimas attempt/site: **200**, 4.999 byte, md5 `1caa43f0912bba57f94bc772dec7c13a` — **identik** dengan rentang lalu (berkas `bimas-13-31-35-attempt.json`, `bimas-13-31-35-quran-attempt.json`, `bimas-site-13-31-35.html`).
- Konsekuensi: terjemahan Kemenag 2019 tidak dapat diukur dari sumber resmi; §3.5 berstatus **DRAF** dan memakai teks R33 dari Quran.com (tr33) yang disilang pra-2019 (AQC id.indonesian). Bimas kumulatif tetap 284 gagal / 1.398 ayat (tidak bertambah angka baru; rentang ini 5 ayat gagal — REKONSILIASI KOORDINATOR).

### §3.3 Bayna.co (D-19727)

**MATI — 404**, 5.419 byte, md5 `ff7a79074c1f752ce948e659d8a70a83` (berkas `bayna-13-31-35.html`). Tidak dapat dipakai sebagai silang morfologi QAC untuk rentang ini. (md5 ini berbeda dari rentang QS 12 — `fc0fc15b34d18ed839f60b18d36df4c7` — karena isi halaman 404 berubah; keduanya halaman error, bukan data.)

### §3.4 Saheeh International (D-19728)

Teks dari Quran.com tr20 (berkas `qc-13-31-35/qc-13-*.json`). Mentah 580 / 162 / 508 / 157 / 252 = **1.659 kar**; bersih sesudah strip `<sup>` 551 / 162 / 450 / 157 / 252 = **1.572 kar**. `<sup>` 3: 13:31 ×1 (fn 196557), 13:33 ×2 (fn 196559, 196558). Teks bersih per ayat:

- **13:31:** "And if there was any Qur’ān [i.e., recitation] by which the mountains would be removed or the earth would be broken apart or the dead would be made to speak, [it would be this Qur’ān], but to Allāh belongs the affair entirely. Then have those who believed not accepted that had Allāh willed, He would have guided the people, all of them? And those who disbelieve do not cease to be struck, for what they have done, by calamity - or it will descend near their home - until there comes the promise of Allāh. Indeed, Allāh does not fail in [His] promise."
- **13:32:** "And already were [other] messengers ridiculed before you, and I extended the time of those who disbelieved; then I seized them, and how [terrible] was My penalty."
- **13:33:** "Then is He who is a maintainer of every soul, [knowing] what it has earned, [like any other]? But to Allāh they have attributed partners. Say, "Name them. Or do you inform Him of that which He knows not upon the earth or of what is apparent [i.e., alleged] of speech?" Rather, their [own] plan has been made attractive to those who disbelieve, and they have been averted from the way. And whomever Allāh sends astray - there will be for him no guide."
- **13:34:** "For them will be punishment in the life of [this] world, and the punishment of the Hereafter is more severe. And they will not have from Allāh any protector."
- **13:35:** "The example [i.e., description] of Paradise, which the righteous have been promised, is [that] beneath it rivers flow. Its fruit is lasting, and its shade. That is the consequence for the righteous, and the consequence for the disbelievers is the Fire."

### §3.5 Kemenag 2019 (D-19729, D-19730, D-19731, D-19732, D-19733; P1767)

**Status: DRAF** — sumber resmi (Bimas) gagal (§3.2). Teks R33 dari Quran.com tr33; pra-2019 dari AQC id.indonesian (`aqc-id-13-*.json`).

| Ayat | R33 (kar) | Pra-2019 (kar) | Rasio difflib R33 vs pra | Tanda akhir R33 | Tanda akhir pra |
|---|---|---|---|---|---|
| 13:31 | 610 | 660 | 0,9024 | janji. | janji. (sama) |
| 13:32 | 210 | 185 | 0,7949 | itu! | itu! (sama) |
| 13:33 | 567 | 609 | 0,8503 | baginya. | petunjuk. (**BEDA**) |
| 13:34 | 146 | 151 | 0,7138 | Allah. | Allah. (sama) |
| 13:35 | 276 | 298 | 0,7666 | neraka. | neraka. (sama) |
| **Total** | **1.809** | **1.903** | — | — | — |

`<sup>` R33: 0 di kelima ayat. R33 bersih = R33 mentah.

**Perbedaan pokok R33 vs pra-2019 per ayat (D-19731):**
- **13:31 (0,9024):** R33 "ada suatu bacaan (Kitab Suci) yang dengan itu gunung-gunung dapat digoncangkan" vs pra "ada suatu bacaan (kitab suci) yang dengan bacaan itu gunung-gunung dapat digoncangkan"; R33 "orang yang sudah mati dapat berbicara, (itulah Alquran)" vs pra "oleh karenanya orang-orang yang sudah mati dapat berbicara, (tentulah Al Quran itulah dia)"; R33 "segala urusan itu milik Allah" vs pra "segala urusan itu adalah kepunyaan Allah"; R33 "sampai datang janji Allah (penaklukan Mekkah)" vs pra "sehingga datanglah janji Allah"; R33 "Sungguh, Allah tidak menyalahi janji" vs pra "Sesungguhnya Allah tidak menyalahi janji".
- **13:32 (0,7949):** R33 "beberapa rasul sebelum engkau (Muhammad) telah diperolok-olokan" vs pra "telah diperolok-olokkan beberapa rasul sebelum kamu"; R33 "Aku beri tenggang waktu" vs pra "Aku beri tangguh"; R33 "Maka alangkah hebatnya siksaan-Ku itu!" vs pra "Alangkah hebatnya siksaan-Ku itu!" (R33 menambah "Maka").
- **13:33 (0,8503):** R33 "Tuhan yang menjaga setiap jiwa" vs pra "Tuhan yang menjaga setiap diri"; R33 "(sama dengan yang lain)?" vs pra "(sama dengan yang tidak demikian sifatnya)?"; R33 "Katakanlah, "Sebutkanlah sifat-sifat mereka itu!"" vs pra "Katakanlah: "Sebutkanlah sifat-sifat mereka itu""; R33 "memberitahukan kepada Allah" vs pra "memberitakan kepada Allah"; R33 "tipu daya mereka itu dijadikan terasa indah" vs pra "orang-orang kafir itu dijadikan (oleh syaitan) memandang baik tipu daya mereka"; R33 "mereka dihalangi dari jalan (yang benar)" vs pra "dihalanginya dari jalan (yang benar)"; R33 "tidak ada seorang pun yang memberi petunjuk baginya" vs pra "baginya tak ada seorangpun yang akan memberi petunjuk" — **akhir ayat BEDA** (D-19732; T12).
- **13:34 (0,7138 — rasio terendah):** R33 "Mereka mendapat siksaan dalam kehidupan dunia, dan azab akhirat pasti lebih keras. Tidak ada seorang pun yang melindungi mereka dari (azab) Allah." vs pra "Bagi mereka azab dalam kehidupan dunia dan sesungguhnya azab akhirat adalah lebih keras dan tak ada bagi mereka seorang pelindungpun dari (azab) Allah." (R33 merombak susunan kalimat; "pasti" tambahan.)
- **13:35 (0,7666):** R33 "Perumpamaan surga yang dijanjikan kepada orang yang bertakwa (ialah seperti taman), mengalir di bawahnya sungai-sungai; senantiasa berbuah dan teduh." vs pra "Perumpamaan surga yang dijanjikan kepada orang-orang yang takwa ialah (seperti taman); mengalir sungai-sungai di dalamnya; buahnya tak henti-henti sedang naungannya (demikian pula)."; R33 "tempat kesudahan bagi orang yang ingkar kepada Tuhan ialah neraka" vs pra "tempat kesudahan bagi orang-orang kafir ialah neraka".

### §3.6 QC v4 dan AQC (D-19734, D-19735, D-19736, D-19737)

**QC v4 (D-19734):** kata murni **COCOK 5/5** (words 51/13/39/14/19 = NTOK); strict 3/5 (13:31, 13:32, 13:34 True; 13:33, 13:35 False — semata-mata tatweel); **5/5 sesudah strip tatweel**. Tatweel QC 6 vs Tanzil 3 — tambahan QC: 13:33 kata 22 *biẓāhirin*, 13:35 kata 9 *l-anhāru*, kata 18 *l-kāfirīna* (QC memakai tatweel; Tanzil tidak).

**AQC (D-19735):** U+06ED 6 vs 1 (Tanzil); U+06E2 4 vs 0; U+06E6 0 vs 0; tatweel 2 vs 3; U+0621 5 vs 4; U+0654 2 vs 3; U+06DF 9 vs 9; U+06E0 0 vs 0. Per ayat U+06ED: 31: 3, 32: 0, 33: 1, 34: 1, 35: 1 (= 6). Per ayat U+06E2: 31: 0, 32: 1, 33: 2, 34: 1, 35: 0 (= 4). Strip-06ED: 13:31 T, 13:32 F, 13:33 F, 13:34 F, 13:35 T. Strip-06ED+06E2: 13:31 T, 13:32 T, 13:33 T, 13:34 F, 13:35 T. Strip-06ED+06E2+tatweel: 13:31 T, 13:32 T, 13:33 T, **13:34 F**, 13:35 T. **normBOTH 5/5.**

**D-5839/D-6039 HIDUP di 4 lokus (D-19736; indeks QAC):** 13:31:3 *qur'ānan*, 13:31:22 *āmanū*, 13:31:25 *yashāu*, 13:33:11 *shurakāa* — kedua sumber sepakat memakai U+0621. Normalisasi satu-arah U+0621→U+0654 atas AQC saja akan **MERUSAK** keempat lokus ini. (Indeks mentah di `analisis-13-31-35.out`: 31:3, 31:24, 31:27, 33:12. Konversi: 13:31 sesudah QAC 14/18/29/47; 13:32 sesudah QAC 10; 13:33 sesudah QAC 8/13/24/32; 13:34 sesudah QAC 5/8; 13:35 dari awal karena ۞.)

**DIVERGENSI: 1 lokus — 13:34:7 (indeks QAC; indeks mentah 8) *l-ākhirati*:** AQC `ٱلْءَاخِرَةِ` (U+0621) vs Tanzil `ٱلْـَٔاخِرَةِ` (U+0654 + tatweel). Terselesaikan oleh norm per-lokus (pasca-norm-per-lokus == TNZ strip: True). Lihat P1774.

**Batas mushaf (D-19737; QC + AQC sepakat 5/5):** halaman 253 (13:31–34) → 254 (13:35); rukuk 208 (13:31) → 209 (13:32–35); hizb 26; rubʿ 101 (13:31–34) → 102 (13:35); Juz 13. Batas 13:30 (dari `aqc-13-30.json`, berkas pekerja paralel — hanya dibaca): halaman 253, rukuk 208, rubʿ 101, Juz 13 — jadi **tidak ada pergantian batas di 13:31**; pergantian rukuk terjadi di 13:32, pergantian halaman dan rubʿ di 13:35.

## §4 Morfologi

### §4.1 Ringkasan (D-19738, D-19745)

| Ayat | Berkonten (T/D) | Fungsi | PN | V | N | ADJ | Kelas fungsi |
|---|---|---|---|---|---|---|---|
| 13:31 | 31 (26/5) | 20 | 5 | 14 | 12 | 0 | CONJ 5, ACC 2, P 6, RET 1, INTG 1, REL 2, SUB 1, COND 1, NEG 1 |
| 13:32 | 8 (7/1) | 5 | 0 | 5 | 3 | 0 | REM 2, P 2, CONJ 1 |
| 13:33 | 22 (20/2) | 17 | 2 | 10 | 10 | 0 | INTG 1, PRON 1, P 9, CONJ 3, NEG 1, RET 1, REM 1 |
| 13:34 | 8 (6/2) | 6 | 1 | 0 | 5 | 2 | P 5, CONJ 1 |
| 13:35 | 15 (14/1) | 4 | 1 | 3 | 11 | 0 | REL 2, P 1, DEM 1 |
| **Total** | **84 (73/11)** | **52** | **9** | **32** | **41** | **2** | CONJ 10, ACC 2, P 23, RET 2, INTG 2, REL 4, SUB 1, COND 1, NEG 2, REM 3, PRON 1, DEM 1 |

Nama diri: **0** (tidak ada lokus 'nama diri' di rentang ini). Mismatch fungsi-vs-akar [] dan kata-vs-tokenline [] (dari `analisis-13-31-35.out`).

### §4.2 Akar baru (D-19739, D-19740)

**Akar berbeda 64; lema berbeda 72.** Akar berlema ganda 6: h-d-y (*hadā*, *hādī*); k-f-r (*kafara*, *kāfir*); w-ʿ-d (*mīʿād*, *waʿada*, *waʿd*); ʿ-q-b (*ʿiqāb*, *ʿuqbā*); q-w-l (*qawl*, *qāla*); w-q-y (*ittaqā*, *muttaqī*, *wāqī*).

**Akar baru: 1 — q-r-ʿ (TERVALIDASI).** Lokus pertama (dan satu-satunya se-QS 13): **13:31:37 *qāriʿatun***, lema *qāriʿah* (N). Verifikasi: 0-hit pola eksak `| q-r-ʿ |` atas 1.580 berkas `.md` (kecuali berkas `-13-`), dan tidak ada di morph-table JSON lain + morph-rows-3 + morph-rows-12 + morph-rows-13 paralel (satu-satunya lokus q-r-ʿ se-QS 13). Turunan lokal: akar lab 971 → **972** bila diterima (REKONSILIASI KOORDINATOR).

### §4.3 Lokus DRAF (D-19741)

**11 lokus DRAF:**

| Lokus | Kata (QAC) | Lema | Akar | Kelas | Alasan |
|---|---|---|---|---|---|
| 13:31:16 | *lillahi* | *Allāh* | ʾ-l-h | PN | Standar §3 — semua PN ʾ-l-h DRAF |
| 13:31:26 | *l-lahu* | *Allāh* | ʾ-l-h | PN | Standar §3 |
| 13:31:46 | *l-lahi* | *Allāh* | ʾ-l-h | PN | Standar §3 |
| 13:31:48 | *l-laha* | *Allāh* | ʾ-l-h | PN | Standar §3 |
| 13:33:10 | *lillahi* | *Allāh* | ʾ-l-h | PN | Standar §3 |
| 13:33:35 | *l-lahu* | *Allāh* | ʾ-l-h | PN | Standar §3 |
| 13:34:12 | *l-lahi* | *Allāh* | ʾ-l-h | PN | Standar §3 |
| 13:31:28 | *l-nāsa* | *nās* | n-w-s | N | Lema *nās* DRAF per standar §3 dan QS 10–12 |
| 13:32:5 | *qablika* | *qabl* | q-b-l | N | DRAF-bentuk bersufiks D-7320/D-8410; R-QS12-09 DIPUTUSKAN pengguna 2026-12-09 — BUKAN saksi |
| 13:34:7 | *l-ākhirati* | *ākhirah* | ʾ-kh-r | N | Lema *ākhirah* DRAF 28× |
| 13:35:19 | *l-nāru* | *nār* | n-w-r | N | Lema *nār* DRAF di QS 9/10/11 — mayoritas mutakhir DRAF; status terbelah lintas lab (Q587 QS 11; Q728 rentang ini) |

Catatan: lema *sammā* (13:33:13 *sammūhum*, akar s-m-w) **TERVALIDASI** — bukan lema *ism* yang DRAF.

### §4.4 Saksi ẓarf (D-19742)

**Saksi ẓarf baru: 0. Saksi 1202–1211 semuanya tidak terpakai** (dicatat sebagai tidak terpakai; saksi bebas berikutnya tetap 1202 — §9.3). Tidak ada lokus kelas LOC di rentang ini.

- **13:35:8 *taḥtihā*** (N, lema *taḥt*, akar t-ḥ-t TERVALIDASI) **BUKAN saksi** per D-8410/D-9068 (QAC menyatakan noun, bukan location adverb). R-QS8-08 hanya menomori *bayn*/*ʿinda* — DIPUTUSKAN pengguna 2026-12-09, R-QS13-05: R-QS8-08 TIDAK meluas ke *taḥt* (Q113 QS 6 masih terbuka; Q727).
- **13:31:40 *qarīban*** (N, lema *qarīb*, T) berkonten, **BUKAN saksi** (preseden 4:17:12, 9:42:4).
- **13:32:5 *qablika*** DRAF — **BUKAN saksi** (R-QS12-09).

### §4.5 Lema tanpa preseden (D-19743)

**Lema tanpa preseden QS 3–4: 27** — *akhlafa, amlā, ashaqq, dā'im, hādī, jabal, makr, mathal, muttaqī, mīʿād, nabbaʾa, qaṭṭaʿa, qur'ān, qā'im, qāriʿah, sammā, sayyara, shurakāʾ, ukul, wāqī, yaʾisa, zayyana, zāla, ʿiqāb, ʿuqbā, ṣanaʿa, ẓāhir*.

**Benar-benar baru vs QS 3–12: 5** — *ashaqq* (13:34:8), *dā'im* (13:35:11), *qāriʿah* (13:31:37), *wāqī* (13:34:14), *ʿuqbā* (13:35:14, 13:35:17).

### §4.6 Keputusan kelas (D-19744)

Keputusan kelas penting beserta preseden (dipakai tag pertama QAC bila terbelah; yang terbelah dijadikan Q):

- **13:31:16 / 13:33:10 *lillahi* PN DRAF** — mayoritas PN 26× vs P 9×; D-7271 konten (Q725).
- **13:31:27 *lahadā* V** — EMPH+V → konten.
- **13:32:1 *walaqadi* REM** — preseden 1×.
- **13:32:3 *birusulin* N** — P+N → konten.
- **13:32:6 *fa-amlaytu* V.**
- **13:32:11 *fakayfa* REM** — preseden 3×.
- **13:33:1 *afaman* INTG** — preseden 3×.
- **13:33:22 *biẓāhirin* N** — D-7271 konten.
- **13:33:33 *waman* CONJ** — terbelah CONJ 36× / REM 38×; pakai tag pertama QAC, jadikan Q (Q726).
- **13:33:36 *famā* REM** — preseden 14×.
- **13:34:5 *l-dun'yā* ADJ** — preseden ADJ 24× vs N 12×.
- **13:34:6 *walaʿadhābu* N.**
- **13:35:2 *l-janati* PN T** — preseden 9×.
- **13:35:9 *l-anhāru*** lema *nahr* — preseden 9× vs *anhār* 2×.
- **13:35:14/17 *ʿuq'bā*** lema *ʿuqbā* — preseden 2× vs *ʿāqibah* 1×.
- **13:35:18 *l-kāfirīna* N** — preseden 11× vs ADJ 4×.
- **13:31:43 *ḥattā* P** — preseden 33× vs INC 17×.
- **13:31:44 *yatiya*** lema *atā* — preseden 3× vs *ātā* 1×.
- **13:31:25 *yashāu*** lema *shāʾa* — preseden 17×.

### §4.7 Tabel morfologi per lokus

Sumber: `morph-table-13-31-35.json` (136 baris {v, i, kata, lema, akar, kelas, status}). Format ringkas per ayat: `i. kata — lema — akar — kelas — status`. Status: T = TERVALIDASI, D = DRAF, F = fungsi.

**13:31 (51):** 1. walaw — — — CONJ — F · 2. anna — — — ACC — F · 3. qur'ānan — qur'ān — q-r-ʾ — PN — T · 4. suyyirat — sayyara — s-y-r — V — T · 5. bihi — — — P — F · 6. l-jibālu — jabal — j-b-l — N — T · 7. aw — — — CONJ — F · 8. quṭṭiʿat — qaṭṭaʿa — q-ṭ-ʿ — V — T · 9. bihi — — — P — F · 10. l-arḍu — arḍ — ʾ-r-ḍ — N — T · 11. aw — — — CONJ — F · 12. kullima — kallama — k-l-m — V — T · 13. bihi — — — P — F · 14. l-mawtā — mawt — m-w-t — N — T · 15. bal — — — RET — F · 16. lillahi — Allāh — ʾ-l-h — PN — D · 17. l-amru — amr — ʾ-m-r — N — T · 18. jamīʿan — jamīʿ — j-m-ʿ — N — T · 19. afalam — — — INTG — F · 20. yāy'asi — yaʾisa — y-ʾ-s — V — T · 21. alladhīna — — — REL — F · 22. āmanū — āmana — ʾ-m-n — V — T · 23. an — — — SUB — F · 24. law — — — COND — F · 25. yashāu — shāʾa — sh-y-ʾ — V — T · 26. l-lahu — Allāh — ʾ-l-h — PN — D · 27. lahadā — hadā — h-d-y — V — T · 28. l-nāsa — nās — n-w-s — N — D · 29. jamīʿan — jamīʿ — j-m-ʿ — N — T · 30. walā — — — CONJ — F · 31. yazālu — zāla — z-y-l — V — T · 32. alladhīna — — — REL — F · 33. kafarū — kafara — k-f-r — V — T · 34. tuṣībuhum — aṣāba — ṣ-w-b — V — T · 35. bimā — — — P — F · 36. ṣanaʿū — ṣanaʿa — ṣ-n-ʿ — V — T · 37. qāriʿatun — qāriʿah — q-r-ʿ — N — T · 38. aw — — — CONJ — F · 39. taḥullu — ḥalla — ḥ-l-l — V — T · 40. qarīban — qarīb — q-r-b — N — T · 41. min — — — P — F · 42. dārihim — dār — d-w-r — N — T · 43. ḥattā — — — P — F · 44. yatiya — atā — ʾ-t-y — V — T · 45. waʿdu — waʿd — w-ʿ-d — N — T · 46. l-lahi — Allāh — ʾ-l-h — PN — D · 47. inna — — — ACC — F · 48. l-laha — Allāh — ʾ-l-h — PN — D · 49. lā — — — NEG — F · 50. yukh'lifu — akhlafa — kh-l-f — V — T · 51. l-mīʿāda — mīʿād — w-ʿ-d — N — T

**13:32 (13):** 1. walaqadi — — — REM — F · 2. us'tuh'zi-a — istahzaʾa — h-z-ʾ — V — T · 3. birusulin — rasūl — r-s-l — N — T · 4. min — — — P — F · 5. qablika — qabl — q-b-l — N — D · 6. fa-amlaytu — amlā — m-l-w — V — T · 7. lilladhīna — — — P — F · 8. kafarū — kafara — k-f-r — V — T · 9. thumma — — — CONJ — F · 10. akhadhtuhum — akhadha — ʾ-kh-dh — V — T · 11. fakayfa — — — REM — F · 12. kāna — kāna — k-w-n — V — T · 13. ʿiqābi — ʿiqāb — ʿ-q-b — N — T

**13:33 (39):** 1. afaman — — — INTG — F · 2. huwa — — — PRON — F · 3. qāimun — qā'im — q-w-m — N — T · 4. ʿalā — — — P — F · 5. kulli — kull — k-l-l — N — T · 6. nafsin — nafs — n-f-s — N — T · 7. bimā — — — P — F · 8. kasabat — kasaba — k-s-b — V — T · 9. wajaʿalū — jaʿala — j-ʿ-l — V — T · 10. lillahi — Allāh — ʾ-l-h — PN — D · 11. shurakāa — shurakāʾ — sh-r-k — N — T · 12. qul — qāla — q-w-l — V — T · 13. sammūhum — sammā — s-m-w — V — T · 14. am — — — CONJ — F · 15. tunabbiūnahu — nabbaʾa — n-b-ʾ — V — T · 16. bimā — — — P — F · 17. lā — — — NEG — F · 18. yaʿlamu — ʿalima — ʿ-l-m — V — T · 19. fī — — — P — F · 20. l-arḍi — arḍ — ʾ-r-ḍ — N — T · 21. am — — — CONJ — F · 22. biẓāhirin — ẓāhir — ẓ-h-r — N — T · 23. mina — — — P — F · 24. l-qawli — qawl — q-w-l — N — T · 25. bal — — — RET — F · 26. zuyyina — zayyana — z-y-n — V — T · 27. lilladhīna — — — P — F · 28. kafarū — kafara — k-f-r — V — T · 29. makruhum — makr — m-k-r — N — T · 30. waṣuddū — ṣadda — ṣ-d-d — V — T · 31. ʿani — — — P — F · 32. l-sabīli — sabīl — s-b-l — N — T · 33. waman — — — CONJ — F · 34. yuḍ'lili — aḍalla — ḍ-l-l — V — T · 35. l-lahu — Allāh — ʾ-l-h — PN — D · 36. famā — — — REM — F · 37. lahu — — — P — F · 38. min — — — P — F · 39. hādin — hādī — h-d-y — N — T

**13:34 (14):** 1. lahum — — — P — F · 2. ʿadhābun — ʿadhāb — ʿ-dh-b — N — T · 3. fī — — — P — F · 4. l-ḥayati — ḥayāh — ḥ-y-y — N — T · 5. l-dun'yā — dunyā — d-n-w — ADJ — T · 6. walaʿadhābu — ʿadhāb — ʿ-dh-b — N — T · 7. l-ākhirati — ākhirah — ʾ-kh-r — N — D · 8. ashaqqu — ashaqq — sh-q-q — ADJ — T · 9. wamā — — — CONJ — F · 10. lahum — — — P — F · 11. mina — — — P — F · 12. l-lahi — Allāh — ʾ-l-h — PN — D · 13. min — — — P — F · 14. wāqin — wāqī — w-q-y — N — T

**13:35 (19):** 1. mathalu — mathal — m-th-l — N — T · 2. l-janati — jannah — j-n-n — PN — T · 3. allatī — — — REL — F · 4. wuʿida — waʿada — w-ʿ-d — V — T · 5. l-mutaqūna — muttaqī — w-q-y — N — T · 6. tajrī — jarā — j-r-y — V — T · 7. min — — — P — F · 8. taḥtihā — taḥt — t-ḥ-t — N — T · 9. l-anhāru — nahr — n-h-r — N — T · 10. ukuluhā — ukul — ʾ-k-l — N — T · 11. dāimun — dā'im — d-w-m — N — T · 12. waẓilluhā — ẓill — ẓ-l-l — N — T · 13. til'ka — — — DEM — F · 14. ʿuq'bā — ʿuqbā — ʿ-q-b — N — T · 15. alladhīna — — — REL — F · 16. ittaqaw — ittaqā — w-q-y — V — T · 17. waʿuq'bā — ʿuqbā — ʿ-q-b — N — T · 18. l-kāfirīna — kāfir — k-f-r — N — T · 19. l-nāru — nār — n-w-r — N — D

## §5 Perbandingan tafsir

Teks penuh keenam kolom surahquran ada di `teks-tafsir-13-31-35.txt`. Duplikat tafsir: **TIDAK ADA** (cek pairwise per kolom di rentang ini — 0 duplikat). Pemeriksaan geser blok Tahlili: **TIDAK ADA geser** (isi sesuai ayat: 31 tuntutan mukjizat/kebesaran Qur'an; 32 hiburan Rasul; 33 celaan musyrik/sekutu; 34 nasib orang sesat; 35 perumpamaan surga). Pemeriksaan bleed kolom Shihab/Muntakhab: **TIDAK ADA bleed** (isi sesuai ayat masing-masing). Tahlili: **0 rujukan bernomor** (REF_PAT dan REF_PAT2 0 kandidat), **0 karakter Arab**, 0 tanda kurung rujukan (D-19755).

### §5.1 Hamka (D-19746; P1768)

**KOSONG — Hamka TIDAK ADA untuk QS 13.** `hamka02.txt` berakhir di penutup QS 4. Bukti posisi tag (semua < akhir QS 4, RAW 2398060): '(pangkal ayat 31)' 1× pos 1291590; '(pangkal ayat 32)' 1× pos 163783; '(pangkal ayat 33)' 1× pos 1321303; '(pangkal ayat 34)' 0×; '(pangkal ayat 35)' 2× pos 174939, 1355628; '(ujung ayat 31)' 1×; '(ujung ayat 32)' 1×; '(ujung ayat 33)' 0×; '(ujung ayat 34)' 1×; '(ujung ayat 35)' 2×; '(ayat 31).' 1×; '(ayat 32).' 0×; '(ayat 33).' 1×; '(ayat 34).' 1×; '(ayat 35).' 0×; 'Surat Ar-Ra'd (Ayat' 0×; 'Ar-Ra'd' sesudah RAW 2398060: 0. Kartu kosong — **tidak diisi dari tafsir lain**.

### §5.2 Mishbah (D-19747; P1769)

**KOSONG — Mishbah TIDAK ADA untuk QS 13.** `mishbah2.txt` berakhir di tengah AYAT 153 QS 4. Bukti posisi tag (semua < akhir QS 4): 'AYAT 31' 2× pos 179125, 915717; 'AYAT 32' 2× pos 187952, 918695; 'AYAT 33' 3× pos 192422, 192442, 929229; 'AYAT 34' 0×; 'AYAT 35' 1× pos 196220. Kartu kosong — **tidak diisi dari tafsir lain**. **F-334 tetap 95, tidak terukur** (konsekuensi langsung: perbandingan tiga sumber Hamka/Mishbah/Kemenag tidak dapat dilakukan untuk QS 13).

### §5.3 Tahlili (D-19748)

Total 8.514 kar / 1.175 kata; Arab 0; rujukan bernomor 0 (D-19755).

- **13:31 (4.165 kar / 575 kata — terpanjang rentang ini):** Allah menjelaskan kebesaran Al-Qur'an sebagai mukjizat Nabi Muhammad: seandainya ada kitab suci yang dapat menggerakkan gunung, membelah bumi, atau menghidupkan orang mati, tetap ada yang tidak beriman. Dibandingkan mukjizat Musa (gunung Tur berjalan, batu mengeluarkan mata air) dan Isa (menghidupkan orang mati); Qur'an adalah mukjizat terbesar, abadi, mengandung hikmah, hukum, dan peraturan untuk kebahagiaan dunia-akhirat. Diriwayatkan menurut aṭ-Ṭabrānī dari Ibnu ʿAbbās: sekelompok musyrikin Mekah (antara lain Abu Jahal dan ʿAbdullāh bin Abi Umayyah) bertemu di belakang Ka'bah, mengutus orang memanggil Rasulullah, lalu menuntut: pindahkan gunung-gunung sekitar Mekah agar menjadi lahan pertanian, kuasai angin sebagai kendaraan Mekah–Syam seperti Sulaiman, dan hidupkan nenek moyang (mis. Quṣai bin Kilab) untuk ditanya kebenaran dakwah — sebagai bukti kenabian seperti Isa. Allah menurunkan ayat ini menegaskan: seandainya dikabulkan pun mereka tetap tidak beriman. Ayat ini juga hiburan bagi Nabi: jika Allah menghendaki semua beriman, pastilah demikian; orang kafir senantiasa ditimpa bencana sampai datang janji Allah (kehancuran mereka / pertolongan bagi Muslimin); Allah tidak menyalahi janji.
- **13:32 (577 kar / 81 kata):** Hiburan kepada Rasulullah dan umat Islam agar tidak berkecil hati: bukan hanya Nabi Muhammad yang diperolok-olok; rasul-rasul sebelumnya pun demikian. Allah memberi tenggang waktu dan menangguhkan azab, lalu pada akhirnya pasti membinasakan mereka dengan azab yang sangat dahsyat.
- **13:33 (2.496 kar / 351 kata):** Celaan atas kebodohan musyrikin yang menyembah benda yang tak memberi manfaat-mudarat, tak mengetahui dan tak mengawasi amal manusia. Pertanyaan retoris: apakah Allah yang mengawasi sama dengan yang dipertuhankan mereka? Perintah "sebutkanlah sifat-sifat" sekutu itu — semuanya tanpa sifat kesempurnaan. Tuntutan mereka memberi kesan Allah seakan tidak mengetahui apa yang terjadi di bumi; padahal Allah mengetahui segalanya. Ucapan "sekutu-sekutu Allah" hanya ucapan lahiriyah tanpa hakikat — omong kosong. Akhir ayat: rahasia kesesatan mereka adalah godaan setan yang menghias tipu daya sebagai kebaikan, sehingga mereka dihalangi dari jalan Allah; siapa menyimpang, tak ada yang dapat memberinya petunjuk.
- **13:34 (278 kar / 40 kata — terpendek rentang ini):** Betapa malangnya nasib orang sesat dan besarnya kerugian mereka: kesengsaraan hidup di dunia, azab akhirat lebih berat lagi, tanpa seorang pelindung pun dari azab Allah.
- **13:35 (998 kar / 128 kata):** Kebiasaan Al-Qur'an: sesudah menyebut neraka, diiringi surga. Surga yang dijanjikan bagi orang beriman, bertakwa, beramal saleh diumpamakan kebun indah subur dialiri sungai-sungai; pohon-pohonnya berbuah tidak henti-hentinya dan memberi naungan; surga tempat tinggal terakhir selamanya bagi orang bertakwa; sebaliknya neraka tempat kediaman penuh kesengsaraan bagi orang kafir. Manusia dipersilakan memilih: jalan ke surga (iman, amal, takwa) atau jalan ke neraka (kekafiran, kemusyrikan, perbuatan jahat).

### §5.4 Wajiz (D-19748)

Total 3.626 kar / 496 kata.

- **13:31 (997 kar / 131 kata):** Peringatan kepada orang kafir: sekiranya ada bacaan kitab suci yang dapat menggoncangkan gunung, membelah bumi mengalirkan sungai, atau menghidupkan orang mati — sekiranya Allah menghendaki — maka bacaan itu adalah Al-Qur'an, bukti kerasulan Nabi Muhammad. Segala urusan milik Allah atas kehendak dan kewenangan-Nya. Sekiranya Allah menghendaki, tentu semua manusia beriman tanpa kecuali. Orang kafir senantiasa ditimpa bencana (seperti kekalahan melawan kaum mukmin) karena perbuatan buruk mereka sendiri, atau bencana terjadi dekat tempat kediaman mereka, sampai datang janji Allah berupa kemenangan kaum mukmin dalam penaklukan kota Mekah. Allah tidak pernah menyalahi janji.
- **13:32 (515 kar / 71 kata):** Ingatlah, wahai Nabi Muhammad: apabila kaummu menghina dan memperolok dakwahmu, beberapa rasul sebelummu pun diperolok-olokkan kaum mereka. Allah beri tenggang waktu beberapa lama kepada orang kafir untuk bersenang-senang dalam kedurhakaan, kemudian setelah waktu yang ditetapkan tiba, Allah binasakan mereka dengan siksa sangat pedih.
- **13:33 (1.079 kar / 146 kata):** Azab Allah tidak semena-mena, melainkan berdasarkan hasil pengawasan yang akurat. Apakah Tuhan yang menjaga, mengawasi, dan **mencatat melalui para malaikat** setiap jiwa terhadap apa yang diperbuatnya sama dengan berhala-berhala yang disembah? Mereka menjadikan sekutu-sekutu bagi Allah dengan membuat dan menyembah berhala. "Hai orang kafir, sebutkanlah sifat-sifat mereka — yakni berhala-berhala yang kamu sembah itu! Atau apakah kamu mengira dengan nada mengejek hendak memberitahukan kepada Allah apa yang tidak diketahui-Nya di bumi — yaitu terkait berhala-berhala tersebut — atau kamu mengatakan tentang hal itu hanya sekadar perkataan pada lahirnya saja tanpa substansi sama sekali?" Sebenarnya ejekan dan tipu daya mereka dijadikan terasa indah oleh setan, dan mereka dihalangi darinya dari jalan yang benar. Barang siapa disesatkan Allah akibat kekufurannya sendiri, tidak ada seorang pun yang dapat memberi petunjuk baginya.
- **13:34 (351 kar / 55 kata):** Mereka (orang kafir yang menyimpang dari jalan Allah) mendapat siksaan dalam kehidupan dunia, seperti kekalahan dalam perang dan kehinaan hidup, dan akan mendapat azab di akhirat. Sungguh, azab di akhirat itu pasti lebih keras. Tidak ada seorang pun yang dapat melindungi dan menyelamatkan mereka dari azab Allah di dunia maupun akhirat.
- **13:35 (684 kar / 93 kata):** Usai menggambarkan sanksi bagi orang kafir, Allah menjelaskan anugerah-Nya bagi orang bertakwa. Perumpamaan surga yang dijanjikan ialah seperti taman yang mengalir di bawahnya — yakni di bawah pepohonan dan istana-istananya — sungai-sungai; pepohonan di sana senantiasa berbuah dengan aneka rasa lezat dan menciptakan suasana teduh. Anugerah itulah tempat kesudahan yang hanya diberikan bagi orang bertakwa; sedang tempat kesudahan bagi orang yang ingkar kepada Tuhan ialah neraka beserta siksaannya yang sangat pedih.

### §5.5 Jalalayn (D-19748)

Total 4.893 kar / 725 kata.

- **13:31 (2.129 kar / 307 kata):** **Asbab nuzul (kandidat 1, §5.8):** "Ayat ini diturunkan ketika orang-orang kafir Mekah berkata kepada Nabi saw., 'Jika engkau ini benar-benar seorang nabi, maka lenyapkanlah gunung-gunung Mekah ini daripada kami, kemudian jadikanlah pada tempatnya sungai-sungai dan mata air-mata air supaya kami dapat bercocok tanam, dan bangkitkanlah nenek moyang kami yang telah mati menjadi hidup kembali, untuk berbicara kepada kami.'" Penjelasan kata per kata: gunung dapat dipindahkan dari tempatnya; bumi dapat dibelah/dipotong; orang mati dapat berbicara seumpama dihidupkan — niscaya mereka tetap tidak akan beriman juga. Segala urusan milik Allah, bukan milik yang lain-Nya; tiada beriman melainkan yang dikehendaki Allah, sekalipun didatangkan apa yang mereka minta. **Asbab nuzul (kandidat 2, §5.8):** "Sedangkan ayat selanjutnya ini diturunkan ketika para sahabat berkehendak untuk menampakkan apa yang mereka minta, karena para sahabat sangat menginginkan mereka mau beriman" — yaitu firman-Nya *afalam yay'as*...: *an* di sini takhfif dari *anna*; seandainya Allah menghendaki tentu Allah memberi petunjuk kepada manusia semuanya kepada keimanan tanpa mukjizat lagi. Orang kafir (penduduk Mekah) senantiasa ditimpa bencana karena kekafiran mereka — malapetaka berupa dibunuh, ditawan, diperangi, paceklik — atau bencana itu terjadi (hai Muhammad, terhadap pasukanmu) dekat tempat kediaman mereka, yaitu kota Mekah, sehingga datang janji Allah yaitu memberikan pertolongan-Nya untuk mengalahkan mereka. "Sesungguhnya Allah tidak menyalahi janji" — hal ini telah terjadi di Hudaibiah sehingga tibalah saatnya penaklukan kota Mekah.
- **13:32 (508 kar / 70 kata):** "Dan sesungguhnya telah diperolok-olokkan beberapa rasul sebelum kamu" sebagaimana kamu diperolok-olokkan — penghibur bagi hati Nabi saw. "Maka Aku beri tangguh" (menangguhkan) kepada orang-orang kafir itu, "kemudian Aku binasakan mereka" dengan siksaan; "maka sebagaimana siksaan-Ku terdahulu" — siksaan itu benar-benar telah menimpa orang-orang yang memperolok-olokkan para rasul, demikian pula Aku akan melakukan hal yang sama terhadap yang memperolok-olokkan kamu.
- **13:33 (1.261 kar / 193 kata):** "Maka apakah Tuhan yang menjaga" (yakni mengawasi) "setiap diri terhadap apa yang diperbuatnya" (amal kebaikan dan keburukan) sama dengan berhala-berhala yang tidak demikian keadaannya? Tentu saja tidak — ditunjukkan firman selanjutnya. "Mereka menjadikan beberapa sekutu bagi Allah. Katakanlah, 'Sebutkanlah sifat-sifat mereka itu'" — siapakah berhala-berhala itu? "Atau" bahkan apakah "kalian hendak memberitakan kepada Allah" (menceritakan kepada-Nya) "mengenai apa" (yakni sekutu) "yang tidak diketahui-Nya di bumi" — istifham di sini mengandung pengertian ingkar; jelas tidak ada sekutu itu, sebab jika ada niscaya Dia mengetahuinya; Maha Tinggi Allah dari semua sekutu. "Atau" bahkan mereka menamakannya sekutu-sekutu Allah; "kalian mengatakan sekadar perkataan pada lahirnya" dengan sangkaan batil, tidak ada kenyataannya pada batinnya. "Sebenarnya orang-orang kafir itu dijadikan memandang baik tipu daya mereka" (yakni kekafiran mereka) "dan dihalanginya dari jalan yang benar" (yaitu hidayah). "Dan barang siapa yang disesatkan Allah, maka tak ada seorang pun baginya yang akan memberi petunjuk."
- **13:34 (289 kar / 49 kata):** "Bagi mereka azab dalam kehidupan dunia" yaitu dengan dibunuh dan ditawan; "dan sesungguhnya azab akhirat adalah lebih keras" daripada siksaan di dunia; "dan tak ada bagi mereka terhadap Allah" (terhadap siksaan-Nya) "seorang pelindung pun" yang dapat mencegah siksaan itu.
- **13:35 (706 kar / 106 kata):** "Perumpamaan" (gambaran) "surga yang dijanjikan kepada orang-orang yang takwa" — kalimat ayat ini menjadi mubtada, sedangkan khabarnya tidak disebutkan; lengkapnya: yaitu seperti apa yang akan Kami ceritakan kepada kalian. "Mengalir sungai-sungai di bawahnya; buah-buahannya" (apa-apa yang dimakan di dalam surga) "tiada henti-hentinya" (tidak pernah lenyap) "sedang naungannya" tiada henti-hentinya pula, tidak pernah terhapus oleh matahari, karena di dalam surga tidak ada matahari. "Itulah" (yakni surga itu) "tempat kesudahan" (akhir daripada kesudahan) "orang-orang yang bertakwa" (takut kepada perbuatan syirik) "sedangkan tempat kesudahan bagi orang-orang kafir ialah neraka".

### §5.6 Mokhtasar (D-19748)

Total 3.635 kar / 483 kata.

- **13:31 (1.218 kar / 160 kata):** Seandainya di antara ciri khas suatu kitab dari kitab-kitab Ilahiyah adalah menyingkirkan gunung-gunung dari tempatnya, atau membelah bumi sehingga berubah menjadi sungai-sungai dan mata air-mata air, atau dibacakan kepada orang-orang mati sehingga mereka bangkit hidup kembali, niscaya kitab tersebut adalah Al-Qur'an yang diturunkan kepadamu — wahai Rasul. Kitab ini jelas buktinya, besar efeknya seandainya mereka orang-orang yang berhati bersih; sayangnya mereka orang-orang yang mengingkari. Akan tetapi segala urusan — menurunkan mukjizat atau lainnya — kembali kepada Allah. Apakah orang-orang yang beriman kepada Allah belum mengetahui bahwa seandainya Allah berkehendak memberi hidayah kepada manusia semuanya tanpa menurunkan mukjizat niscaya Allah melakukannya, tetapi Allah tidak berkehendak demikian. Orang-orang yang kafir kepada Allah akan senantiasa ditimpa musibah berat yang mengetuk hati mereka dengan keras karena kekufuran dan kemaksiatan, atau malapetaka itu turun di dekat negeri mereka sehingga terwujud janji Allah tentang turunnya azab yang terus-menerus. Sesungguhnya Allah tidak melalaikan janji yang Dia janjikan manakala waktunya sudah tiba.
- **13:32 (466 kar / 61 kata):** Kamu bukan Rasul pertama yang didustakan dan dilecehkan oleh kaumnya. Umat-umat sebelumnya — wahai Rasul — telah melecehkan dan mendustakan rasul-rasul mereka, lalu Kami menangguhkan orang-orang yang kafir kepada rasul-rasul mereka itu sehingga mereka menyangka Kami tidak akan membinasakan mereka, kemudian Aku mengazab mereka sesudah penangguhan tersebut dengan berbagai bentuk azab. Bagaimana kamu melihat hukuman-Ku atas mereka? Suatu azab yang sangat berat.
- **13:33 (986 kar / 138 kata):** Apakah Allah yang menjaga rezeki semua makhluk dan yang Maha mengawasi setiap jiwa dengan amal perbuatan yang dilakukannya lalu membalasnya atas amal tersebut lebih layak untuk disembah, atau berhala-berhala yang tidak berhak untuk disembah? Orang-orang kafir menjadikannya sekutu-sekutu bagi Allah secara zalim dan dusta. Katakanlah kepada mereka — wahai Rasul — tunjukkanlah kepada kami sekutu-sekutu yang kalian sembah bersama Allah bila kalian orang-orang yang benar dalam klaim kalian; katakan, ataukah kalian memberitahu Allah tentang sekutu-sekutu yang tidak Dia ketahui di bumi, atau kalian memberitahu Allah tentang perkataan palsu yang tidak ada hakikatnya? Setanlah yang menjadikan makar jahat orang-orang kafir kelihatan baik di depan mata mereka sehingga mereka kafir kepada Allah, dan setan juga yang memalingkan mereka dari jalan hidayah dan jalan yang lurus. Barangsiapa yang Allah sesatkan dari jalan lurus maka tidak ada seorang pun yang memberinya hidayah.
- **13:34 (353 kar / 53 kata):** Mereka mendapatkan azab di kehidupan dunia ini melalui pembunuhan dan penawanan di tangan orang-orang mukmin, dan azab alam Akhirat yang menantikan mereka lebih berat bagi mereka, lebih besar daripada azab dunia, karena di samping ia berat, ia abadi tidak terputus. Mereka tidak memiliki pelindung yang melindungi mereka dari azab Allah pada Hari Kiamat.
- **13:35 (612 kar / 71 kata):** Sifat Surga yang Allah janjikan untuk orang-orang yang bertakwa kepada-Nya dengan melaksanakan perintah-perintah-Nya dan menjauhi larangan-larangan-Nya adalah bahwa di bawah istana-istana dan pepohonannya mengalir sungai-sungai; buah-buahannya langgeng tidak terputus, berbeda dengan buah-buahan di dunia. Naungannya langgeng tidak terputus dan tidak menghilang. Itu adalah balasan bagi orang-orang yang bertakwa dengan melaksanakan perintah-perintah-Nya dan menjauhi larangan-larangan-Nya. Sedangkan balasan bagi orang-orang kafir adalah api neraka yang akan mereka masuki untuk tinggal selama-lamanya di sana.

### §5.7 Shihab / Muntakhab (D-1472) (D-19750; P1770)

**D-1472: 5/5 strong terjemahan-saja DAN 5/5 teks-utuh** (baru dan D-7237 sama; skrip `d1472-ulang-13-31-35.py`). "( 1)" 0× di kelima ayat — teks utuh = terjemahan. Turunan lokal kumulatif: terjemahan-saja 1.445/1.448 → **1.450/1.453** bila diterima; teks-utuh 741/747 → **746/752** bila diterima (REKONSILIASI KOORDINATOR).

Shihab total 3.527 kar / 494 kata; Muntakhab total 3.532 kar / 494 kata — **Muntakhab +1 kar/ayat** (perbedaan hanya titik penutup: "al-Qur'ân." vs "al-Qur'ân" tanpa titik pada 13:31; "kekejamannya" vs "kekejamannya." pada 13:32; "petunjuk" vs "petunjuk." pada 13:33; "segala" vs "segala." pada 13:34; "neraka" vs "neraka." pada 13:35 — Muntakhab memakai titik penutup, Shihab tidak pada kelima ayat kecuali 13:31 Shihab memakai titik).

**Bernada tafsir/parafrasa (P1770, lanjutan pola QS 10–12):** rasio Shihab/R33-bersih per ayat: 1126/610 = 1,85; 381/210 = 1,81; 1096/567 = 1,93; 328/146 = 2,25; 596/276 = 2,16. Isi per ayat:
- **13:31:** Mereka menuntut mukjizat selain al-Qur'an, padahal al-Qur'an amat tinggi kedudukan dan pengaruhnya kalau mereka mau mencari dan tunduk kepada kebenaran. Kalau terbukti ada kitab suci yang dibacakan lalu menggetarkan gunung hingga bergerak dari tempatnya, atau membelah bumi, atau membuat orang mati berbicara, itulah al-Qur'an. Akan tetapi mereka keras kepala. Hanya pada Allah sajalah persoalan mukjizat dan pembalasan orang-orang yang ingkar; Dia memiliki kekuasaan mutlak dan sempurna. Apakah orang-orang yang takut kepada kebenaran tidak putus asa dengan berimannya mereka, sementara keingkaran itu atas kehendak Allah? Kalau Allah menghendaki memberi petunjuk kepada semua orang, tentu mereka semua akan berpetunjuk. Oleh karena itu mereka masih terus tertimpa musibah yang amat besar akibat perbuatan yang membinasakan itu, atau bencana turun di dekat mereka, sampai datang waktu yang telah ditentukan Allah. Sesungguhnya Allah tidak akan mengkhianati janji-Nya.
- **13:32:** Kalau orang-orang yang ingkar mengejek dan mengolok-olok ajaran yang kau bawa dan mengolok-olok al-Qur'an, maka sesungguhnya rasul-rasul yang diutus sebelum kamu pun dahulu telah diejek pula. Oleh sebab itu, janganlah bersedih. Aku sengaja menunda siksa orang-orang yang ingkar itu, untuk kemudian Aku siksa dengan siksaan yang kejam, yang tidak dapat digambarkan kekejamannya.
- **13:33:** Orang-orang musyrik benar-benar bodoh dalam sikap ingkar mereka. Mereka menjadikan sekutu-sekutu bagi Allah dalam beribadah. Apakah ada yang memelihara, mengawasi dan menghitung kebaikan dan keburukan yang dilakukan setiap orang yang menyembah patung ini? Katakan kepada mereka, wahai Muhammad: "Berilah nama dan sifat-sifat mereka yang sebenarnya itu! Apakah mereka itu hidup? Apakah mereka dapat melindungi diri sendiri dari bahaya? Kalau mereka merupakan batu-batu yang tak dapat mendatangkan keuntungan dan kerugian, lalu apakah kalian menipu diri sendiri dengan memberitahukan Allah tentang sesuatu di bumi yang menurut dugaan kalian tidak diketahui oleh Allah? Atau, apakah mereka kalian tempatkan pada posisi yang disembah dengan ucapan-ucapan yang selalu kalian sebut." Yang benar adalah tipu daya mereka yang palsu itu telah menguasai diri mereka; mereka terpalingkan dari jalan yang benar sehingga tersesat. Orang yang kesesatannya seperti kesesatan mereka tidak akan dapat ditunjuki oleh siapa pun, karena dirinya sendiri telah memalingkan diri dari petunjuk.
- **13:34:** Di dunia, mereka disiksa dengan kekalahan, tertawan dan terbunuh, kalau orang-orang Mukmin tetap berjalan pada jalan yang benar. Selain itu, siksa akhirat yang pasti akan menimpa mereka tentulah lebih kejam dan lebih kekal. Tidak ada seorang pun yang dapat melindungi mereka dari siksaan Allah yang amat kejam di atas segalanya.
- **13:35:** Jika mereka mendapat siksaan semacam itu, maka orang-orang Mukmin mendapatkan surga dengan kenikmatannya. Mereka memang telah dijanjikan untuk itu. Surga yang dijanjikan kepada orang-orang yang berpegang teguh pada kebenaran, dan memiliki iman sebagai benteng yang melindungi mereka dari kebatilan, adalah surga yang di bawah pepohonannya dialiri sungai-sungai dengan airnya yang tawar. Buah-buahannya abadi, tak akan pernah habis. Naungannya pun kekal. Itu adalah akibat baik bagi orang-orang yang tidak berbuat jahat. Sedangkan orang-orang yang ingkar, akibat yang akan dirasakan adalah neraka.

### §5.8 Asbab nuzul (D-19751; P1772)

**3 kandidat — semuanya TAHAN DRAF (DIPUTUSKAN pengguna 2026-12-09, R-QS13-03)** (tidak diputuskan di rentang ini; bahan putusan koordinator):

1. **Jalalayn 13:31 (kandidat 1):** "Ayat ini diturunkan ketika orang-orang kafir Mekah berkata kepada Nabi saw., 'Jika engkau ini benar-benar seorang nabi, maka lenyapkanlah gunung-gunung Mekah ini daripada kami, kemudian jadikanlah pada tempatnya sungai-sungai dan mata air-mata air supaya kami dapat bercocok tanam, dan bangkitkanlah nenek moyang kami yang telah mati menjadi hidup kembali, untuk berbicara kepada kami.'" — tuntutan mukjizat (lenyapkan gunung, sungai/mata air, bangkitkan nenek moyang).
2. **Jalalayn 13:31 (kandidat 2):** "Sedangkan ayat selanjutnya ini diturunkan ketika para sahabat berkehendak untuk menampakkan apa yang mereka minta, karena para sahabat sangat menginginkan mereka mau beriman" — bagian *afalam yay'as* (13:31b).
3. **Tahlili 13:31 (kandidat 3):** riwayat menurut aṭ-Ṭabrānī dari Ibnu ʿAbbās — sekelompok musyrikin Mekah (antara lain Abu Jahal dan ʿAbdullāh bin Abi Umayyah) bertemu di belakang Ka'bah, memanggil Rasulullah, dan menuntut: pindahkan gunung-gunung sekitar Mekah agar menjadi lahan pertanian; kuasai angin sebagai kendaraan Mekah–Syam seperti Sulaiman; hidupkan nenek moyang (mis. Quṣai bin Kilab) untuk ditanya kebenaran dakwah.

**BUKAN asbab:** 'diturunkan' di Mokhtasar 13:31 ("Al-Qur`ān yang diturunkan kepadamu") bermakna pewahyuan umum, bukan sebab turun ayat. Selebihnya hanya 'sebab' kausal ("Oleh sebab itu", "disebabkan", "sebab jika…") — bukan asbab nuzul.

### §5.9 Qiraat dan E8 (D-19752, D-19753; P1771)

**Qiraat: 0 lokus DRAF.** 'qiraat' 0×, 'kiraah' 0×, 'membaca' 0×, 'nasakh' 0×, 'menasakh' 0× di seluruh surahquran rentang ini. 'dibaca' 3× dan 'bacaan' 6× semuanya bermakna 'dibacakan' / 'bacaan (kitab suci)', bukan varian qiraat (konteks lengkap di `analisis-tafsir-13-31-35.out`). Tidak ada tabel varian qiraat — sesuai standar (qiraat non-Hafs seluruhnya DRAF, tanpa tabel varian dari ingatan).

**E8 tetap TERBUKA (D-19753):** 'malaikat' 1× — Wajiz 13:33: "mencatat melalui para malaikat" (bukan ujaran malaikat); 'Jibril' 0× di seluruh surahquran rentang ini. (E8 = "Ujaran malaikat 3:47 tanpa tutup (D-3105) — TAHAN DRAF" per standar-korpus.md:1075.)

## §6 Temuan (T1–T13)

- **T1 — Baseline QS 13 TERKONFIRMASI.** 933 − 74 waqf − 4 basmalah = 855 token harapan, cocok dengan baseline koordinator (bukan selisih). Rentang ini 136 token.
- **T2 — Waqf 16; ۞ muncul di 13:35.** ۞ di 13:35 menandai rubʿ 102 dan halaman 254 (D-19737). Rukuk berubah 208→209 di 13:32.
- **T3 — Akar baru q-r-ʿ (13:31:37 *qāriʿatun*).** Satu-satunya lokus se-QS 13; 0-hit pola eksak atas 1.580 berkas `.md`. Lab 971 → 972 bila diterima (D-19740).
- **T4 — 11 lokus DRAF, didominasi ʾ-l-h ×7.** Plus n-w-s, q-b-l, ʾ-kh-r, n-w-r masing-masing ×1 (D-19741).
- **T5 — Saksi 0; *taḥtihā* (13:35:8) N BUKAN saksi.** QAC menyatakan noun, bukan location adverb (D-8410/D-9068); R-QS8-08 hanya menomori *bayn*/*ʿinda* (Q727; DIPUTUSKAN pengguna 2026-12-09, R-QS13-05: TIDAK meluas ke *taḥt*; penolakan dipertahankan).
- **T6 — D-5839/D-6039 hidup di 4 lokus; divergensi 1 lokus.** Normalisasi satu-arah U+0621→U+0654 atas AQC saja akan merusak 13:31:3, 13:31:22, 13:31:25, 13:33:11. Divergensi: 13:34:7 *l-ākhirati* — AQC U+0621 vs Tanzil U+0654 + tatweel (D-19736; P1774).
- **T7 — QC strict 3/5 semata-mata tatweel; AQC U+06ED 6× vs 1×.** QC 5/5 sesudah strip tatweel; AQC normBOTH 5/5; residu pasca-strip hanya 13:34:7 (D-19734, D-19735).
- **T8 — Tahlili tanpa rujukan bernomor dan tanpa kutipan Arab.** REF_PAT dan REF_PAT2 0 kandidat; 0 karakter Arab di kelima ayat (D-19755).
- **T9 — Shihab/Muntakhab identik isi, +1 kar/ayat.** Perbedaan hanya titik penutup (Muntakhab memakai titik; Shihab tidak pada 13:32–13:35) (D-19750).
- **T10 — Qurano slug benar `13-ar-ra-d`; 13:32 IDENTIK (1,0000).** Slug perkiraan `13-ar-rad` dan `13-ar-raad` mengembalikan 404 (D-19749; §7).
- **T11 — Tahlili 13:31 meriwayatkan sabab menurut aṭ-Ṭabrānī/Ibnu ʿAbbās.** Kandidat asbab ke-3, di luar dua kandidat Jalalayn (D-19751; P1772; DIPUTUSKAN pengguna 2026-12-09, R-QS13-03: TAHAN DRAF).
- **T12 — R33 13:33 akhir ayat BEDA dari pra-2019.** R33 "tidak ada seorang pun yang memberi petunjuk baginya." vs pra "baginya tak ada seorangpun yang akan memberi petunjuk." Rasio R33 vs pra terendah di 13:34 (0,7138) — R33 merombak susunan kalimat (D-19731, D-19732).
- **T13 — Bimas gagal (403) dan Bayna.co mati (404); F-334 tetap 95.** Bukti md5 tercatat; §3.5 DRAF; Hamka/Mishbah TIDAK ADA untuk QS 13 (D-19726, D-19727, D-19746, D-19747; P1767–P1769).

## §7 Qurano (D-19749; P1773)

Slug **`13-ar-ra-d`** — TERUKUR, **200 kelima ayat**; judul "Ar-Ra'd Ayat 31" s.d. "Ar-Ra'd Ayat 35"; masing-masing mengandung "Tafsir Ringkas" 1×. Isi terverifikasi ayat QS 13 — **tanpa BLEED, tanpa kontaminasi XML Word**. Slug perkiraan `13-ar-rad` mengembalikan 404 (begitu juga `13-ar-raad`) — koreksi koordinator 2026-12-09 20:07 PST; perbaikan sudah dilakukan sebelum koreksi tiba.

Rasio difflib kata Qurano vs Wajiz (surahquran): 13:31 **0,9621**, 13:32 **1,0000 (IDENTIK)**, 13:33 **0,9392**, 13:34 **0,8649**, 13:35 **0,9474**. Panjang kar Qurano vs Wajiz: 999 vs 997; 515 vs 515; 1.082 vs 1.079; 352 vs 351; 688 vs 684.

Selisih kata-per-kata (Qurano vs Wajiz) — semuanya artefak tipografi Qurano, bukan perbedaan isi:
- **13:31:** "berbicara- sekiranya" vs "berbicara-sekiranya" (kata terbelah); "Al-Qur'an" (apostrof lurus) vs "Al-Qur’an" (kurva) ×2; "bencana ," vs "bencana," (spasi sebelum koma).
- **13:32:** tidak ada selisih (IDENTIK).
- **13:33:** "menjaga ," vs "menjaga,"; "berhalaberhala" vs "berhala-berhala" (tanda hubung hilang); ""Hai" (kutip lurus) vs "“Hai" (kutip kurva); "mereka- yakni" vs "mereka-yakni"; "bumi- yaitu" vs "bumi-yaitu"; "tersebut- atau" vs "tersebut-atau"; 'sekali?"' vs 'sekali?”'.
- **13:34 (rasio terendah, 0,8649):** "(orang" vs "( orang"; "Allah)" vs "Allah )"; "dunia ," vs "dunia,"; "akhirat ." vs "akhirat."; "keras ." vs "keras." — seluruh selisih adalah spasi sebelum tanda baca dan spasi sesudah kurung buka / sebelum kurung tutup.
- **13:35:** "bawahnya- yakni" vs "bawahnya-yakni"; "istana-istananya- sungai-sungai ;" vs "istana-istananya-sungai-sungai;"; "teduh ." vs "teduh.".

## §8 Paralelisme (D-1503) (D-19754)

Skrip `paralel-13-31-35.py` (cek ayat-utuh, header historis sebagai baseline). **Tidak berubah:** strip-rub 98 grup / 773 pasangan; keep-rub 97 / 772 pasangan. Kelima ayat ukuran grup 1.

Frasa unik: **2-kata 29+2+16+3+10 = 60**; **3-kata 41+5+25+5+12 = 88**; **total 148**. Maksimal 4+ kata = masing-masing ayat itu sendiri (51/13/39/14/19 kata).

**Tautan bermakna (2–3 kata):**
- 13:31 — *lillahi l-amru* (13:31, 30:4); *law yashāu l-lahu* (13:31, 36:47); *lā yukh'lifu l-mīʿāda* / *yukh'lifu l-mīʿāda* (3:9, 13:31); *walā yazālu alladhīna kafarū* (13:31, 22:55); *l-nāsa jamīʿan* (5:32, 13:31 — 3 kata-murni dalam 2 ayat).
- 13:32 — *walaqadi us'tuh'zi-a birusulin min qablika* (6:10, 13:32, 21:41); *thumma akhadhtuhum fakayfa kāna* (13:32, 22:44); *fakayfa kāna ʿiqābi* (13:32, 40:5); *kāna ʿiqābi* (13:32, 40:5).
- 13:33 — *wajaʿalū lillahi shurakāa* (6:100, 13:33); *bimā lā yaʿlamu fī* / *yaʿlamu fī l-arḍi* (10:18, 13:33); *zuyyina lilladhīna kafarū* (2:212, 13:33); *waman yuḍ'lili l-lahu famā lahu min hādin* (13:33, 39:23, 39:36, 40:33, 42:44, 42:46 — 6 ayat); *lahu min hādin* (13:33, 39:23, 39:36, 40:33).
- 13:34 — *l-ḥayati l-dun'yā walaʿadhābu l-ākhirati* (13:34, 39:26, 41:16); *l-lahi min wāqin* / *min wāqin* (13:34, 40:21).
- 13:35 — *mathalu l-janati allatī* (13:35, 47:15); *l-janati allatī wuʿida* (13:35, 47:15); *allatī wuʿida l-mutaqūna* (13:35, 25:15, 47:15); *min taḥtihā* (35 ayat, antara lain 19:24, 13:35).

**Frasa umum (bukan tautan bermakna):** *alladhīna āmanū* (182 ayat); *alladhīna kafarū* (130 ayat); *inna l-laha* (243 ayat); *fī l-arḍi* (170 ayat); *waʿdu l-lahi* (23 ayat); *l-ḥayati l-dun'yā* (60 ayat); *tajrī min taḥtihā* (34 ayat); *min qablika* (28 ayat).

## §9 Penutup

### §9.1 Rekap verifikasi (D-19758)

| Butir | D | Hasil |
|---|---|---|
| Teks Arab + SHA per ayat | D-19721 | SHA berkas Tanzil COCOK; SHA per ayat tercantum §3.1 |
| Token (NTOK) | D-19722 | 51/13/39/14/19 = 136; baseline 855 TERKONFIRMASI |
| Transliterasi | D-19723 | Bentuk QAC; 33 selisih skrip-vs-QAC terdaftar |
| Waqf | D-19724 | 16 (ۗ 6, ۚ 3, ۖ 6, ۞ 1); kumulatif lokal 2.281 |
| Codepoint | D-19725 | Total §3.1; baru vs Surah 2: [] |
| Bimas | D-19726 | 403 (34 byte, md5 tercatat) — gagal |
| Bayna.co | D-19727 | 404 (5.419 byte, md5 tercatat) — mati |
| Saheeh | D-19728 | Mentah 1.659 kar; bersih 1.572 kar; sup 3 |
| R33 | D-19729 | 1.809 kar; sup 0 |
| Pra-2019 | D-19730 | 1.903 kar |
| Rasio difflib | D-19731 | 0,9024 / 0,7949 / 0,8503 / 0,7138 / 0,7666 |
| Tanda akhir ayat | D-19732 | Sama kecuali 13:33 (BEDA) |
| §3.5 DRAF | D-19733 | DRAF (Bimas gagal) — P1767 |
| QC v4 | D-19734 | Kata murni 5/5; strict 3/5; strip-tatweel 5/5 |
| AQC | D-19735 | 06ED 6 vs 1; 06E2 4 vs 0; normBOTH 5/5 |
| D-5839/D-6039 + divergensi | D-19736 | Hidup 4 lokus; divergensi 1 lokus (13:34:7) |
| Batas mushaf | D-19737 | Hal. 253→254; rukuk 208→209; rubʿ 101→102; Juz 13 |
| Morfologi ringkasan | D-19738 | 84 berkonten (73 T + 11 D) + 52 fungsi |
| Akar/lema/berlema ganda | D-19739 | 64 akar; 72 lema; 6 akar berlema ganda |
| Akar baru | D-19740 | 1 — q-r-ʿ (13:31:37) |
| Lokus DRAF | D-19741 | 11 lokus (§4.3) |
| Saksi ẓarf | D-19742 | 0 baru; 1202–1211 tidak terpakai |
| Lema tanpa preseden | D-19743 | 27 (QS 3–4); 5 benar-benar baru (QS 3–12) |
| Keputusan kelas | D-19744 | §4.6 (19 keputusan) |
| Hitungan kelas | D-19745 | §4.1 |
| Hamka TIDAK ADA | D-19746 | KOSONG — P1768 |
| Mishbah TIDAK ADA + F-334 | D-19747 | KOSONG; F-334 tetap 95 — P1769 |
| Panjang tafsir | D-19748 | §5.3–§5.6 |
| Qurano | D-19749 | Slug 13-ar-ra-d; 200; 13:32 IDENTIK — P1773 |
| D-1472 | D-19750 | 5/5 + 5/5 |
| Asbab | D-19751 | 3 kandidat TAHAN DRAF — P1772 |
| Qiraat | D-19752 | 0 lokus — P1771 |
| E8 | D-19753 | Tetap TERBUKA |
| D-1503 | D-19754 | Tidak berubah (98/773; 97/772) |
| Rujukan Tahlili 0 | D-19755 | 0 rujukan bernomor; 0 karakter Arab |
| Jebakan adaptasi skrip | D-19756 | §2 (a)–(e) |
| Kasus khusus rentang | D-19757 | ۞ 13:35; slug Qurano; q-r-ʿ |
| Rekap serah terima | D-19758 | §9.3 |

### §9.2 Pertanyaan terbuka

**P (butir terbuka, P1767–P1774):**
- **P1767 — §3.5 DRAF (Bimas).** Terjemahan Kemenag 2019 rentang ini DRAF karena Bimas gagal (403). Apakah R33 dari Quran.com (tr33) cukup sebagai pengganti sementara, atau menunggu Bimas pulih?
- **P1768 — Hamka QS 13 TIDAK ADA.** `hamka02.txt` berakhir di penutup QS 4. Apakah ada sumber Hamka lain untuk QS 13, atau kartu tetap kosong?
- **P1769 — Mishbah QS 13 TIDAK ADA.** `mishbah2.txt` berakhir di tengah AYAT 153 QS 4. Apakah ada sumber Mishbah lain untuk QS 13, atau kartu tetap kosong? F-334 tetap 95 tidak terukur.
- **P1770 — Shihab/Muntakhab bernada tafsir.** Rasio Shihab/R33-bersih 1,81–2,25; Muntakhab +1 kar/ayat (titik penutup). Lanjutan pola QS 10–12 — dicatat saja.
- **P1771 — Qiraat 0 lokus.** Tidak ada lokus qiraat di rentang ini ('qiraat' 0×, 'kiraah' 0×, 'membaca' 0×, 'nasakh' 0×). Apakah cukup dicatat, atau perlu pemeriksaan sumber qiraat lain?
- **P1772 — Asbab 3 kandidat TAHAN DRAF.** Dua dari Jalalayn 13:31 (tuntutan mukjizat kafir Mekah; kehendak sahabat menampakkan permintaan) + satu dari Tahlili 13:31 (aṭ-Ṭabrānī dari Ibnu ʿAbbās). DIPUTUSKAN pengguna 2026-12-09, R-QS13-03: TAHAN DRAF.
- **P1773 — Qurano 13:34 rasio 0,8649.** Seluruh selisih spasi sebelum tanda baca dan spasi kurung — artefak Qurano, bukan perbedaan isi. Dicatat saja.
- **P1774 — Divergensi hamza 13:34:7.** AQC `ٱلْءَاخِرَةِ` (U+0621) vs Tanzil `ٱلْـَٔاخِرَةِ` (U+0654 + tatweel). D-5839/D-6039 hidup di 4 lokus lain — normalisasi satu-arah atas AQC saja akan merusak lokus tersebut.

**Q (butir pertanyaan, Q725–Q728):**
- **Q725 — *lillahi* PN vs P (13:31:16, 13:33:10).** Mayoritas PN 26× vs P 9×; D-7271 konten; dossier memakai PN DRAF. Apakah klasifikasi PN dipertahankan?
- **Q726 — *waman* CONJ vs REM (13:33:33).** Terbelah CONJ 36× / REM 38×; dossier memakai tag pertama QAC (CONJ). Apakah CONJ dipertahankan?
- **Q727 — *taḥtihā* (13:35:8) BUKAN saksi; apakah R-QS8-08 meluas ke *taḥt*?** R-QS8-08 hanya menomori *bayn*/*ʿinda*; Q113 QS 6 masih terbuka. DIPUTUSKAN pengguna 2026-12-09, R-QS13-05: R-QS8-08 TIDAK meluas ke *taḥt*; penolakan dipertahankan.
- **Q728 — *nār* (13:35:19 *l-nāru*) DRAF vs T terbelah lintas lab.** Lema *nār* DRAF di QS 9/10/11 — mayoritas mutakhir DRAF (Q587 QS 11). Apakah DRAF dipertahankan?

### §9.3 Serah terima (D-19758)

- **Rentang berikutnya:** 13:36–40.
- **Saksi bebas berikutnya:** tetap **1202** (1202–1211 tidak terpakai di rentang ini).
- **Nomor D berikutnya:** **D-19781** (blok rentang ini D-19721–D-19780; terakhir terpakai D-19758; D-19759–D-19780 tidak terpakai).
- **Nomor P/Q berikutnya:** **P1775, Q729.**
- **Batas mushaf akhir rentang ini:** halaman **254**, rukuk **209**, hizb **26**, rubʿ **102**, Juz **13**.
- **Turunan lokal untuk koordinator (REKONSILIASI KOORDINATOR):** +136 token (lab 31.805 → 31.941 bila diterima); +1 akar baru (971 → 972 bila diterima, TERVALIDASI); D-1472 lokal 5/5 + 5/5 (→ 1.450/1.453 dan 746/752 bila diterima); waqf +16 (→ 2.281 bila diterima); Juz 13 s.d. 13:35 = 930 + token 13:1–30 (dossier paralel) + 136 — koordinator yang merekonsiliasi; dossier ini TIDAK mengklaim angka Juz sendiri.
- **Tidak ada push, tidak ada prototipe, prompt cross-check hanya ditulis** (sesuai instruksi tugas).

### §9.4 Koreksi atas dossier lalu

**Tidak ada koreksi atas dossier QS 12 yang ditemukan** dalam pekerjaan rentang ini. Catatan terkait:
- (a) Slug Qurano QS 13 yang benar adalah **`13-ar-ra-d`** (bukan `13-ar-rad`) — koreksi koordinator 2026-12-09 20:07 PST, diverifikasi 200 + judul "Ar-Ra'd Ayat 31–35" (D-19749).
- (b) **Divergensi hamza baru 13:34:7** (AQC U+0621 vs Tanzil U+0654 + tatweel) — pertama kali tercatat di rentang ini (D-19736; P1774).
- (c) Tahlili rentang ini **tanpa rujukan bernomor dan tanpa kutipan Arab** (REF_PAT/REF_PAT2 0 kandidat) — bukan kesalahan dossier lalu; dicatat sebagai temuan rentang ini (D-19755; T8).
- (d) Jebakan adaptasi skrip rentang ini tercantum di §2 (D-19756) sebagai pelajaran untuk pekerja rentang berikutnya: fetch surahquran sempat mengambil sora-12; regex parse-QAC kehilangan escape kurung; `range(6,11)`/`p[0]=='12'` tersisa di dua skrip; label translit "12:".

## Berkas kerja

Semua di `~/workspace/goals/qur-an-corpus-lab/hidden_files/`:

- `dossier-ar-ra-d-13-31-35.md` — dossier ini.
- `morph-table-13-31-35.json` — 136 baris {v, i, kata, lema, akar, kelas, status}.
- `morph-rows-13-31-35.json` — 136 baris parse QAC (tanpa tambalan).
- `teks-tafsir-13-31-35.txt` — teks penuh tafsir surahquran rentang ini (§5.3–§5.6).
- `fetch-13-31-35-web.py` / `fetch-13-31-35-web.out` — fetch QC/AQC/surahquran/qurano/Bimas/Bayna (slug Qurano `13-ar-ra-d`).
- `fetch-13-31-35-qac.py` / `fetch-13-31-35-qac.log` — fetch QAC 136/136.
- `parse-qac-13-31-35.py` / `parse-qac-13-31-35.out` — parse QAC → morph-rows.
- `analisis-13-31-35.py` / `analisis-13-31-35.out` — analisis teks/waqf/codepoint → morph-table.
- `translit-13-31-35.py` / `translit-13-31-35.out` — transliterasi SKB 1987 (33 selisih skrip-vs-QAC; daftar lengkap di §3.1).
- `analisis-tafsir-13-31-35.py` / `analisis-tafsir-13-31-35.out` — parse tafsir → `surahquran-13-31-35-parsed.json` (+ `.bak`).
- `d1472-ulang-13-31-35.py` / `d1472-ulang-13-31-35.out` / `d1472-ulang-13-31-35.json` — D-1472 (5/5 + 5/5).
- `paralel-13-31-35.py` / `paralel-13-31-35.out` — paralelisme D-1503 (tidak berubah).
- `prompt-crosscheck-gemini-13-31-35.md` — 10 klaim (ditulis saja, tidak dikirim).
- `prompt-crosscheck-openclaw-13-31-35.md` — 10 klaim (ditulis saja, tidak dikirim).
- `qc-13-31-35/` — 5 berkas `qc-13-*.json` (Quran.com: teks + terjemahan tr20/tr33).
- `qac-13-31-35/` — 136 berkas `morph-13-*.html` (QAC Leeds).
- `aqc-13-31.json`–`aqc-13-35.json`, `aqc-id-13-31.json`–`aqc-id-13-35.json` — AQC + pra-2019.
- `surahquran-13-31.html`–`surahquran-13-35.html` — terverifikasi QS 13 (judul "Tafsir surat Ar-Rad ayat …").
- `qurano-13-31.html`–`qurano-13-35.html` — slug `13-ar-ra-d`, terverifikasi QS 13.
- `bayna-13-31-35.html`, `bimas-13-31-35-webapi-verses.json`, `bimas-13-31-35-webapi-quran.json`, `bimas-13-31-35-attempt.json`, `bimas-13-31-35-quran-attempt.json`, `bimas-site-13-31-35.html` — bukti Bimas/Bayna.
