# Dossier An-Nahl (QS 16) — Rentang 16:31–35

**Surah:** An-Nahl (QS 16) · **Rentang:** 16:31–35 (5 ayat) · **Tanggal kerja:** 2026-12-10
**Pekerja:** subagent dossier QS 16 (rentang 16:31–35) · **Koordinator:** parent orchestrator
**Alokasi nomor rentang ini:** D-22121–D-22180 (terpakai D-22121–D-22158; D-22159–D-22180 tidak terpakai) · P2087–P2094 · Q885–Q888 · saksi ẓarf 1594–1603 (semuanya tidak terpakai — §4.4)
**Status berkas:** SELESAI — siap diserahkan ke koordinator. JANGAN push (instruksi tugas). JANGAN bangun prototipe. Prompt cross-check hanya ditulis, tidak dikirim.

## §1 Pendahuluan

Rentang 16:31–35 adalah lima ayat QS 16 (ayat 31–35 dari 128 ayat). Isinya: surga ʿAdn bagi orang-orang bertakwa, sungai-sungai mengalir di bawahnya, dan balasan Allah bagi mereka (16:31); orang-orang yang diwafatkan malaikat dalam keadaan baik (*ṭayyibīn*) disambut "Salāmun ʿalaikum" dan dipersilakan masuk surga (16:32); orang-orang kafir yang tidak menunggu kecuali kedatangan malaikat atau perintah Tuhanmu — Allah tidak menzalimi mereka, merekalah yang menzalimi diri sendiri (16:33); mereka ditimpa akibat kejahatan perbuatan mereka dan diliputi azab yang dulu mereka perolok-olokkan (16:34); serta alasan orang-orang musyrik bahwa syirik dan pengharaman mereka terjadi karena kehendak Allah — dibantah: kewajiban para rasul hanya menyampaikan dengan jelas (16:35). Ayat 16:35 membuka halaman baru (271) dan rukuk baru (228); tidak ada pergantian hizb, rubʿ, atau juz di rentang ini (D-22137).

Baseline QS 16 dihitung programatis dari berkas Tanzil: mentah 1.967 kata − 119 tanda mandiri (118 waqf + 1 sajdah 16:50) − 4 basmalah = **1.844 token harapan** (D-22121, §3.1). QS 16 PUNYA basmalah (hanya di 16:1; rentang ini bukan pembuka surah). Rentang ini menyumbang **91 token** (D-22122).

Hamka dan Mishbah **TIDAK ADA** untuk QS 16 (§5.1, §5.2; P2088, P2089). Bimas gagal (web-api 403; attempt/site 200 tetapi hanya shell SPA tanpa data ayat) dan Bayna.co mati (404) — keduanya direkam buktinya, bukan dikarang (§3.2, §3.3; P2087). Terjemahan Kemenag 2019 (§3.5) berstatus **DRAF** karena sumber terjemahan resmi (Bimas) tidak dapat diakses; teks R33 yang dipakai berasal dari Quran.com (tr33) dan disilang dengan pra-2019 (AQC id.indonesian).

CATATAN: dossier paralel **16:26–30 sudah ADA** saat rentang ini dikerjakan (morph-rows/morph-table-16-26-30.json mendarat sebelum analisis); batas mushaf 16:30 (halaman 270, rukuk 227, rubʿ 108, Juz 14) dibaca langsung dari API QC/AQC tanpa menulis berkas (D-22137). **Seluruh 26 rentang QS 16 sudah mendarat** (morph-rows-16-*.json dan morph-table-16-*.json lengkap) sebelum cek akar baru diulang — cek ulang akhir tetap **0 akar baru** (§4.2).

### Tabel ringkasan angka rentang

| Ukuran | 16:31 | 16:32 | 16:33 | 16:34 | 16:35 | Total |
|---|---|---|---|---|---|---|
| Token QAC (NTOK) | 15 | 12 | 22 | 10 | 32 | **91** |
| Karakter Arab (Tanzil) | 139 | 132 | 199 | 89 | 254 | **813** |
| Tanda waqf | 2 | 1 | 2 | 0 | 2 | **7** |
| Token berkonten (T/D) | 10 (8/1 + 1 nama diri) | 9 (9/0) | 13 (11/2) | 6 (6/0) | 16 (14/2) | **54 (48/5 + 1 nama diri)** |
| Token fungsi | 5 | 3 | 9 | 4 | 16 | **37** |
| Akar berbeda | — | — | — | — | — | **36** |
| Lema berbeda | — | — | — | — | — | **37** |
| Akar baru | 0 | 0 | 0 | 0 | 0 | **0** |
| Saksi ẓarf baru | 0 | 0 | 0 | 0 | 0 | **0** |
| D-1472 terjemahan-saja | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | **5/5** |
| D-1472 teks-utuh | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | **5/5** |
| Saheeh bersih (kar) | 163 | 146 | 220 | 111 | 316 | **956** |
| Kemenag 2019 R33 bersih (kar) | 207 | 207 | 288 | 114 | 346 | **1.162** |
| Tahlili (kar/kata) | 756/102 | 2.279/312 | 1.608/221 | 872/125 | 2.718/395 | **8.233/1.155** |
| Wajiz (kar/kata) | 279/39 | 404/57 | 786/106 | 227/33 | 726/104 | **2.422/339** |
| Jalalayn (kar/kata) | 325/49 | 404/66 | 689/105 | 190/29 | 763/112 | **2.371/361** |
| Mokhtasar (kar/kata) | 398/53 | 321/48 | 633/85 | 172/25 | 747/97 | **2.271/308** |
| Shihab (kar/kata) | 360/46 | 374/53 | 840/112 | 132/19 | 865/117 | **2.571/347** |
| Muntakhab (kar/kata) | 361/46 | 376/53 | 841/112 | 133/19 | 866/117 | **2.577/347** |

Angka kumulatif di dossier ini (total lab, Juz 14, Bimas kumulatif, D-1472 kumulatif, waqf kumulatif) semuanya **turunan lokal bertag "REKONSILIASI KOORDINATOR"** — koordinator yang menetapkan angka resmi.

## §2 Metode

Sumber dan prosedur mengikuti pola dossier QS 15 (contoh: `dossier-al-hijr-15-31-35.md`, §1–§9 + Berkas kerja) dan standar lab:

1. **Teks Arab** hanya dari `tanzil/quran-uthmani-txt2.txt`, SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — **COCOK** (terverifikasi 2026-12-10). Diambil programatis; SHA-256 per ayat tercantum di §3.1. Arab tidak diketik tangan; encoding Tanzil tidak dinormalisasi; tatweel tidak disalin dari Quran.com.
2. **Morfologi** dari QAC Leeds (rute `wordmorphology.jsp`), fetch 91/91, bad=[]; disilang Bayna.co/Quran.com bila tersedia — Bayna mati (404); Quran.com tidak dipakai sebagai sumber Arab. Nomor kata AQC dikonversi ke nomor morph bila ada waqf sebelumnya — di rentang ini waqf menggeser indeks: 16:31 raw 12 = QAC 11; 16:35 raw 12/15/21 = QAC 12/15/21 (sebelum waqf pertama), raw 22+ bergeser −1/−2.
3. **Terjemahan terkunci:** Kemenag 2019 + Saheeh International. Transliterasi SKB 1987; bentuk yang dipakai adalah bentuk QAC (18 selisih skrip-vs-QAC dicatat di §3.1).
4. **Status jujur:** TERVALIDASI atau DRAF. Kartu tafsir kosong tidak diisi dari tafsir lain. Qiraat non-Hafs seluruhnya DRAF, tanpa tabel varian dari ingatan.
5. **Token = token QAC.** Tanda waqf (ۚ U+06DA, ۖ U+06D6, ۗ U+06D7, ۞ U+06DE, ۘ U+06D8) dihitung sebagai waqf, BUKAN token.
6. **Cek akar baru ORDER-AWARE** atas SEMUA morph-table/morph-rows QS 3–15 + morph-rows-16 paralel + cek pola eksak atas berkas `.md` (kecuali `dossier-an-nahl-16-*.md` yang ditulis paralel). Sebutan FP di dossier lain BUKAN atestasi (pelajaran QS 12 K2).
7. **Kriteria saksi:** lokus ẓarf berakar TERVALIDASI → saksi; T murni fungsi tanpa akar → BUKAN saksi; nama diri tanpa akar → 'nama diri' (R-QS11-11); *yawm*/*dūn* N → BUKAN saksi (R-QS9-02); N-kelas ẓarf-makan yang berfungsi genitif DINOMORI per lema (R-QS8-08) — TETAPI *taḥtihā* N per QAC BUKAN saksi (D-8410, D-9068).
8. **REF_PAT** untuk rujukan Tahlili — pola REF_PAT2 memuat ‘ U+2018 (perbaikan QS 14) TETAPI tidak memuat ṣ/ṭ/ẓ — 2 dari 4 rujukan rentang ini (Fuṣṣilat, aṣ-Ṣaffāt) hanya tertangkap regex manual (D-22156(e)).
9. **D-1472** diukur terjemahan-saja (D-7540) + teks-utuh per ayat dengan skrip `d1472-ulang-16-31-35.py`; direkam apa adanya, tidak diputuskan sendiri bila ada kegagalan.
10. **D-1503** cek paralelisme ayat-utuh (`paralel-16-31-35.py`); angka skrip sama dengan angka resmi R-QS14-07 (98/773; 97/772) — tidak ada selisih (D-22154, §8).
11. Perintah verifikasi aman exit code (`grep -c ... || true`, `diff ... || true`); nilai dari hitungan/output, bukan exit code.

**Angka awal rentang ini (dari tugas koordinator):** D-22121, P2087, Q885, saksi 1594, waqf 2.403, token lab 34.143, akar 1.010 (1.000 T, 10 D), Juz 14 berjalan 655, Bimas 324/1.592, D-1472 1.638/1.642 (terjemahan-saja) dan 930/942 (teks-utuh). F-334 = 95. E8 TERBUKA. D-48 KONFLIK. **D-1503 resmi 98/773 strip / 97/772 keep (R-QS14-07).** QS 16 PUNYA basmalah (hanya QS 9 yang tidak); QS 16 seluruhnya Juz 14 — batas Juz 14/15 ada DI ANTARA QS 16 dan QS 17, bukan di dalam QS 16.

**Jebakan adaptasi skrip rentang ini (D-22156; pelajaran untuk pekerja berikutnya):**
- (a) `fetch-16-31-35-qac.py`: komentar template membawa NTOK salah ("16:31=21, 16:32=25, 16:33=9, 16:34=15, 16:35=13, total 83" — angka QS 15 yang salah label) dan dict NTOK {31:7, 32:8, 33:11, 34:5, 35:6} (QS 15) — diperbaiki ke {31:15, 32:12, 33:22, 34:10, 35:32} (total 91) SEBELUM fetch.
- (b) `paralel-16-31-35.py`: dict NTOK {31:7, …} masih QS 15 di 4 tempat (docstring + 3 loop) — diperbaiki ke {31:15, 32:12, 33:22, 34:10, 35:32} dan "QAC 37/37" ke "QAC 91/91" sebelum jalan.
- (c) `parse-qac-16-31-35.py`: waqf kumulatif template s.d. 14:52 — diperbaiki ke s.d. 15:99 (2.403, cocok dengan rekonsiliasi); blok baseline QS 16 (1.967 − 119 − 4 = 1.844) ditambahkan.
- (d) `analisis-tafsir-16-31-35.py`: 'Ibrahim' → 'An-Nahl' (cek Hamka 'Surat An-Nahl (Ayat' 0×, 'An-Nahl' sesudah RAW 2398060 0×); baris cek "(pangkal ayat 1)" dibiarkan (tag ayat 1 QS 4, bukan surah).
- (e) REF_PAT2 tidak menangkap ṣ/ṭ/ẓ pada nama surah — rujukan (Fuṣṣilat/41: 30) dan (aṣ-Ṣaffāt/37: 21) hanya tertangkap regex manual `\(\s*[^()]{2,40}?/\d+:\s*\d+\s*\)`; skrip REF_PAT2 melewatkan keduanya.
- (f) Bimas attempt/site kini mengembalikan **200 shell SPA** (4.999 byte, md5 `1caa43f0912bba57f94bc772dec7c13a`, identik ketiga URL — tanpa aksara Arab, tanpa data ayat), BUKAN 000 seperti QS 15 — tetap GAGAL sebagai sumber terjemahan, dengan bukti berbeda.

## §3 Teks dan terjemahan

### §3.1 Arab Tanzil + transliterasi (D-22121, D-22122, D-22123, D-22124, D-22125)

Teks Arab di bawah ini disalin programatis dari berkas Tanzil (bukan ketikan tangan) dan diverifikasi SHA-256 per ayat. Transliterasi memakai bentuk QAC (SKB 1987).

| Ayat | Token | Kar Arab | Waqf | SHA-256 (Tanzil) |
|---|---|---|---|---|
| 16:31 | 15 | 139 | 2 (ۖ1, ۚ1) | `84586e0ebee024e2c5a460d1720caead81a6f95d2d2bef97c2abab277806163a` |
| 16:32 | 12 | 132 | 1 (ۙ1) | `c0e48d31f30ffc86df02fe244121a34d34d1b1ffd5352d72420a1cd68937bcf8` |
| 16:33 | 22 | 199 | 2 (ۚ2) | `95627fc3ac9c3aa3ca0d01c39aefee867fa7232a0ac887152b64f18287e68381` |
| 16:34 | 10 | 89 | 0 | `277161dbb858e3285cf71efb69f85a479efd9ab0e005422a98cf94ecf0dee6fb` |
| 16:35 | 32 | 254 | 2 (ۚ2) | `c9d58ccb4cd2ec71bf35c6052131c4e789ef162a7485e1ea9f40bec68bc60d80` |
| **Total** | **91** | **813** | **7 (ۖ1, ۚ5, ۙ1)** | — |

Waqf rentang: **7** — ۖ ×1 (16:31), ۚ ×5 (16:31 ×1, 16:33 ×2, 16:35 ×2), ۙ ×1 (16:32). Waqf kumulatif s.d. 15:99 = 2.403 (terverifikasi programatis dari Tanzil — cocok dengan rekonsiliasi) → turunan lokal +7 = **2.410** (REKONSILIASI KOORDINATOR).

**16:31 (15 token):**
جَنَّٰتُ عَدْنٍ يَدْخُلُونَهَا تَجْرِى مِن تَحْتِهَا ٱلْأَنْهَٰرُ ۖ لَهُمْ فِيهَا مَا يَشَآءُونَ ۚ كَذَٰلِكَ يَجْزِى ٱللَّهُ ٱلْمُتَّقِينَ

Transliterasi (QAC): jannātu ʿadnin yadkhulūnahā tajrī min taḥtihā l-anhāru lahum fīhā mā yashāūna kadhālika yajzī l-lahu l-mutaqīna

**16:32 (12 token):**
ٱلَّذِينَ تَتَوَفَّىٰهُمُ ٱلْمَلَٰٓئِكَةُ طَيِّبِينَ ۙ يَقُولُونَ سَلَٰمٌ عَلَيْكُمُ ٱدْخُلُوا۟ ٱلْجَنَّةَ بِمَا كُنتُمْ تَعْمَلُونَ

Transliterasi (QAC): alladhīna tatawaffāhumu l-malāikatu ṭayyibīna yaqūlūna salāmun ʿalaykumu ud'khulū l-janata bimā kuntum taʿmalūna

**16:33 (22 token):**
هَلْ يَنظُرُونَ إِلَّآ أَن تَأْتِيَهُمُ ٱلْمَلَٰٓئِكَةُ أَوْ يَأْتِىَ أَمْرُ رَبِّكَ ۚ كَذَٰلِكَ فَعَلَ ٱلَّذِينَ مِن قَبْلِهِمْ ۚ وَمَا ظَلَمَهُمُ ٱللَّهُ وَلَٰكِن كَانُوٓا۟ أَنفُسَهُمْ يَظْلِمُونَ

Transliterasi (QAC): hal yanẓurūna illā an tatiyahumu l-malāikatu aw yatiya amru rabbika kadhālika faʿala alladhīna min qablihim wamā ẓalamahumu l-lahu walākin kānū anfusahum yaẓlimūna

**16:34 (10 token):**
فَأَصَابَهُمْ سَيِّـَٔاتُ مَا عَمِلُوا۟ وَحَاقَ بِهِم مَّا كَانُوا۟ بِهِۦ يَسْتَهْزِءُونَ

Transliterasi (QAC): fa-aṣābahum sayyiātu mā ʿamilū waḥāqa bihim mā kānū bihi yastahziūna

**16:35 (32 token):**
وَقَالَ ٱلَّذِينَ أَشْرَكُوا۟ لَوْ شَآءَ ٱللَّهُ مَا عَبَدْنَا مِن دُونِهِۦ مِن شَىْءٍ نَّحْنُ وَلَآ ءَابَآؤُنَا وَلَا حَرَّمْنَا مِن دُونِهِۦ مِن شَىْءٍ ۚ كَذَٰلِكَ فَعَلَ ٱلَّذِينَ مِن قَبْلِهِمْ ۚ فَهَلْ عَلَى ٱلرُّسُلِ إِلَّا ٱلْبَلَٰغُ ٱلْمُبِينُ

Transliterasi (QAC): waqāla alladhīna ashrakū law shāa l-lahu mā ʿabadnā min dūnihi min shayin naḥnu walā ābāunā walā ḥarramnā min dūnihi min shayin kadhālika faʿala alladhīna min qablihim fahal ʿalā l-rusuli illā l-balāghu l-mubīnu

**Baseline QS 16 (D-22121):** raw split total QS 16 = 1.967; tanda mandiri 119 (ۚ 52, ۖ 35, ۗ 16, ۙ 10, ۞ 5, ۩ 1); basmalah 4 kata (16:1). 1.967 − 119 − 4 = **1.844 token harapan** (hitungan programatis atas Tanzil; konfirmasi QAC per-ayat penuh se-surah adalah pekerjaan koordinator QS 16 — rentang ini sendiri 91/91 cocok dengan QC dan QAC).

**Selisih skrip-vs-QAC (D-22123): 18 selisih** dihitung programatis (perbandingan baris transliterasi `translit-16-31-35.out` dengan bentuk pertama `tokenline` tiap baris `morph-rows-16-31-35.json`). Dossier memakai bentuk QAC. Daftar lengkap (skrip → QAC):
- 16:31 (4): 31:7 `lanhāru` → `l-anhāru`; 31:11 `yashāʾūna` → `yashāūna`; 31:14 `llāhu` → `l-lahu`; 31:15 `l-muttaqīna` → `l-mutaqīna`.
- 16:32 (3): 32:3 `l-malāʾikatu` → `l-malāikatu`; 32:8 `idkhulū` → `ud'khulū`; 32:9 `l-jannata` → `l-janata`.
- 16:33 (4): 33:5 `taʾtiyahumu` → `tatiyahumu`; 33:6 `l-malāʾikatu` → `l-malāikatu`; 33:8 `yaʾtiya` → `yatiya`; 33:18 `llāhu` → `l-lahu`.
- 16:34 (1): 34:10 `yastahziʾūna` → `yastahziūna`.
- 16:35 (6): 35:5 `shāʾa` → `shāa`; 35:6 `llāhu` → `l-lahu`; 35:12 `shayʾin` → `shayin`; 35:15 `ābāʾunā` → `ābāunā`; 35:21 `shayʾin` → `shayin`; 35:29 `lrusuli` → `l-rusuli`.
- Pola selisih: (i) skrip menulis hamzah sebagai ʾ (U+02BE) sedangkan QAC menghilangkan hamzah itu (`yashāʾūna` → `yashāūna`, `taʾtiyahumu` → `tatiyahumu`, `yaʾtiya` → `yatiya`, `shāʾa` → `shāa`, `shayʾin` → `shayin`, `ābāʾunā` → `ābāunā`, `yastahziʾūna` → `yastahziūna`) atau memakai apostrof lurus (`ud'khulū`); (ii) skrip menggabung prefiks l- (`lanhāru`, `llāhu`, `l-jannata`, `lrusuli`) sedangkan QAC memakai tanda hubung (`l-anhāru`, `l-lahu`, `l-janata`, `l-rusuli`); (iii) `l-muttaqīna` → `l-mutaqīna` (QAC satu t); (iv) `l-malāʾikatu` → `l-malāikatu` (QAC tanpa hamzah sesudah ā).

**Codepoint rentang (D-22125; dari `analisis-16-31-35.out`):** syaddah 20, dagger-alif 11, waslah 16, maddah 8, sukun 40, U+06DF 5, dammatan 1, kasratan 3, U+06E6 3, U+0654 1, tatweel 1, U+0621 6; fathatan 0, U+06E0 0, U+06E2 0, U+06E5 0, U+06E7 0, U+06ED 0. Per ayat:
- 16:31: syaddah 3, dagger-alif 3, waslah 3, maddah 1, sukun 9, kasratan 1, U+0621 1 (31:11 *yashāūna*).
- 16:32: syaddah 4, dagger-alif 3, waslah 4, maddah 1, sukun 6, U+06DF 1, dammatan 1.
- 16:33: syaddah 4, dagger-alif 3, waslah 3, maddah 3, sukun 10, U+06DF 1.
- 16:34: syaddah 2, sukun 3, U+06DF 2, U+06E6 1 (34:9 *bihi*), U+0654 1, tatweel 1, U+0621 1 (34:10 *yastahziūna*).
- 16:35: syaddah 7, dagger-alif 2, waslah 6, maddah 3, sukun 12, U+06DF 1, kasratan 2, U+06E6 2 (35:10, 35:19 *dūnihi*), U+0621 4 (35:5 *shāa*, 35:12 *shayin*, 35:15 *ābāunā*, 35:21 *shayin*).
- Codepoint baru vs Surah 2: **[] (tidak ada)**.
- Tanzil rentang ini **bertatweel di 1 lokus** (16:34:2 *sayyiātu* — sama seperti QC); U+0621 di 6 lokus (lihat D-22136).

### §3.2 Bimas (D-22126; P2087)

**GAGAL — direkam buktinya, bukan dikarang.** Fetch `fetch-16-31-35-web.py`:
- Bimas web-api: **403**, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — **identik** dengan rentang QS 14/QS 15 (berkas `bimas-16-31-35-webapi-verses.json`, `bimas-16-31-35-webapi-quran.json`; isi `{"code":403,"message":"Forbidden"}`).
- Bimas attempt/site (`quran.kemenag.go.id/api/v1/ayat/16/31`, `/api/v1/quran/16/31`, `/quran/16/31`): **200, 4.999 byte, md5 `1caa43f0912bba57f94bc772dec7c13a` (identik ketiga URL)** — isinya shell SPA Angular (`<!DOCTYPE html><html lang="en">…<title>Qur’an Kemenag</title>…app-root`), **tanpa satu pun aksara Arab dan tanpa data ayat** — BUKAN terjemahan. Berbeda dari QS 15 (000 tanpa berkas), tetapi sama-sama TIDAK DAPAT dipakai (D-22156(f)).
- Konsekuensi: terjemahan Kemenag 2019 tidak dapat diukur dari sumber resmi; §3.5 berstatus **DRAF** dan memakai teks R33 dari Quran.com (tr33) yang disilang pra-2019 (AQC id.indonesian). Bimas kumulatif tetap 324 gagal / 1.592 ayat (tidak bertambah angka baru; rentang ini 5 ayat gagal — REKONSILIASI KOORDINATOR).

### §3.3 Bayna.co (D-22127)

**MATI — 404**, 5.419 byte, md5 `7aa9e05955f6b5236522fab274358aab` (berkas `bayna-16-31-35.html`; halaman `404: Not Found`). Tidak dapat dipakai sebagai silang morfologi QAC untuk rentang ini.

### §3.4 Saheeh International (D-22128)

Teks dari Quran.com tr20 (berkas `qc-16-31-35/qc-16-*.json`). Mentah 163 / 146 / 220 / 111 / 316 = **956 kar**; bersih sesudah strip `<sup>` sama (sup 0 di kelima ayat). Teks bersih per ayat:

- **16:31:** "Gardens of perpetual residence, which they will enter, beneath which rivers flow. They will have therein whatever they wish. Thus does Allāh reward the righteous -" — **berakhir tanda hubung " -"** (apa adanya dari QC; anomali dicatat).
- **16:32:** "The ones whom the angels take in death, [being] good and pure; [the angels] will say, "Peace be upon you. Enter Paradise for what you used to do.""
- **16:33:** "Do they [i.e., the disbelievers] await except that the angels should come to them or there comes the command of your Lord? Thus did those do before them. And Allāh wronged them not, but they had been wronging themselves."
- **16:34:** "So they were struck by the evil consequences of what they did and were enveloped by what they used to ridicule."
- **16:35:** "And those who associate others with Allāh say, "If Allāh had willed, we would not have worshipped anything other than Him, neither we nor our fathers, nor would we have forbidden anything through other than Him." Thus did those do before them. So is there upon the messengers except [the duty of] clear notification?"

### §3.5 Kemenag 2019 (D-22129, D-22130, D-22131, D-22132, D-22133; P2087)

**Status: DRAF** — sumber resmi (Bimas) gagal (§3.2). Teks R33 dari Quran.com tr33; pra-2019 dari AQC id.indonesian (`aqc-id-16-*.json`).

| Ayat | R33 bersih (kar) | R33 mentah (kar) | Pra-2019 (kar) | Rasio difflib R33-bersih vs pra | Tanda akhir R33 | Tanda akhir pra |
|---|---|---|---|---|---|---|
| 16:31 | 207 | 207 | 222 | 0,8858 | bertakwa, | bertakwa, (sama) |
| 16:32 | 207 | 236 | 202 | 0,7579 | kerjakan." | kerjakan". (**BEDA**) |
| 16:33 | 288 | 346 | 300 | 0,8946 | sendiri. | sendiri, (**BEDA**) |
| 16:34 | 114 | 114 | 125 | 0,8703 | perolok-olokkan. | perolok-olokan. (sama) |
| 16:35 | 346 | 346 | 371 | 0,8870 | jelas. | terang. (sama) |
| **Total** | **1.162** | **1.249** | **1.220** | — | — | — |

`<sup>` R33: 3 (16:32 ×1 fn 135402; 16:33 ×2 fn 135403, 135404); 16:31, 16:34, 16:35 ×0.

**Perbedaan pokok R33 vs pra-2019 per ayat (D-22131):**
- **16:31 (0,8858):** R33 "surga-surga 'Ādn yang mereka masuki" vs pra "surga 'Adn yang mereka masuk ke dalamnya"; R33 "di dalam (surga) itu mereka mendapat segala apa yang diinginkan" vs pra "di dalam surga itu mereka mendapat segala apa yang mereka kehendaki"; R33 "orang yang bertakwa," vs pra "orang-orang yang bertakwa,".
- **16:32 (0,7579 — rasio terendah):** R33 "orang yang ketika diwafatkan oleh para malaikat dalam keadaan baik, mereka (para malaikat) mengatakan" vs pra "orang-orang yang diwafatkan dalam keadaan baik oleh para malaikat dengan mengatakan"; R33 "Salāmun 'alaikum" vs pra "Salaamun'alaikum"; R33 "masuklah ke dalam surga karena apa yang telah kamu kerjakan" vs pra "masuklah kamu ke dalam surga itu disebabkan apa yang telah kamu kerjakan".
- **16:33 (0,8946):** R33 "Tidak ada yang ditunggu mereka (orang kafir) selain datangnya para malaikat kepada mereka" vs pra "Tidak ada yang ditunggu-tunggu orang kafir selain dari datangnya para malaikat kepada mereka"; R33 "Allah tidak menzalimi mereka, justru merekalah yang (selalu) menzalimi diri mereka sendiri." vs pra "Dan Allah tidak menganiaya mereka, akan tetapi merekalah yang selalu menganiaya diri mereka sendiri,"; akhir BEDA (. vs ,).
- **16:34 (0,8703):** R33 "Maka mereka ditimpa azab (akibat) perbuatan mereka dan diliputi oleh azab yang dulu selalu mereka perolok-olokkan." vs pra "Maka mereka ditimpa oleh (akibat) kejahatan perbuatan mereka dan mereka diliputi oleh azab yang selalu mereka perolok-olokan."; akhir sama (. vs .).
- **16:35 (0,8870):** R33 "Dan orang musyrik berkata" vs pra "Dan berkatalah orang-orang musyrik:"; R33 "sesuatu apa pun" vs pra "sesuatu apapun"; R33 "Demikianlah yang diperbuat oleh orang sebelum mereka. Bukankah kewajiban para rasul hanya menyampaikan (amanat Allah) dengan jelas." vs pra "Demikianlah yang diperbuat orang-orang sebelum mereka; maka tidak ada kewajiban atas para rasul, selain dari menyampaikan (amanat Allah) dengan terang."; akhir sama (. vs .).

### §3.6 QC v4 dan AQC (D-22134, D-22135, D-22136, D-22137)

**QC v4 (D-22134):** kata murni **COCOK 5/5** (words 15/12/22/10/32 = NTOK); strict 1/5 (hanya 16:34 True); **5/5 sesudah strip tatweel**. Tatweel QC 7 vs Tanzil 1 — tambahan QC: 16:31 kata 1 *jannātu*, kata 7 *l-anhāru*; 16:32 kata 3 *l-malāikatu*, kata 6 *salāmun*; 16:33 kata 6 *l-malāikatu*, kata 19 *walākin*; 16:35 kata 31 *l-balāghu*; 16:34 kata 2 *sayyiātu* bertatweel di kedua sumber.

**AQC (D-22135):** U+06ED 0 vs 0; U+06E2 3 vs 0 (16:31 kata 2 *ʿadnin*ۢ [raw 2 = QAC 2]; 16:35 kata 12 *shayin*ۢ dan kata 21 *shayin*ۢ [raw 12, 21 = QAC 12, 21]); U+06E6 3 vs 3 (16:34 kata 9 *bihi*ۦ, 16:35 kata 10/19 *dūnihi*ۦ — sama di kedua sumber); tatweel 1 vs 1; U+0621 6 vs 6; U+0654 1 vs 1; U+06DF 5 vs 5; U+06E0 0 vs 0. Strip-06ED: 3/5 (16:31 dan 16:35 False — karena U+06E2 tersisa). Strip-06ED+06E2: 5/5 T. Strip-06ED+06E2+tatweel: 5/5 T. **normBOTH 5/5.**

**D-5839/D-6039 HIDUP di rentang ini (D-22136):** U+0621 ×6 di Tanzil maupun AQC pada lokus yang sama — 16:31:11 *yashāūna* (raw 12), 16:34:10 *yastahziūna*, 16:35:5 *shāa*, 16:35:12 *shayin*, 16:35:15 *ābāunā*, 16:35:21 *shayin*. Normalisasi satu-arah U+0621→U+0654 **merusak keenam lokus** (norm0621+strip False di 16:31, 16:34, 16:35; contoh: AQCnorm `يَشَآُٔونَ` vs TNZ `يَشَآءُونَ`). Label **HIDUP** (preseden QS 12; R-QS15-14). Normalisasi AQC hanya per-lokus, tidak global; pasca-norm-per-lokus == TNZ strip: True 5/5.

**DIVERGENSI: 0 lokus.** Residu pasca-strip (06ED+06E2+tatweel) kosong di kelima ayat; pasca-norm-per-lokus == TNZ strip: True 5/5.

**Batas mushaf (D-22137; QC + AQC sepakat 5/5):** halaman 270 (16:31–34) → 271 (16:35); rukuk 227 (16:31–34) → 228 (16:35); hizb 27; rubʿ 108; Juz 14 (kelima ayat). Batas 16:30 (dibaca langsung dari API QC/AQC, tanpa berkas): halaman 270, rukuk 227, hizb 27, rubʿ 108, Juz 14 — jadi **tidak ada pergantian batas di 16:31**; pergantian halaman dan rukuk terjadi di 16:35. **Batas Juz 14/15 belum tercapai di rentang ini** — kelima ayat masih Juz 14; batas Juz 14/15 ada di antara QS 16 dan QS 17.

## §4 Morfologi

### §4.1 Ringkasan (D-22138, D-22145)

| Ayat | Berkonten (T/D) | Fungsi | PN | V | N | Kelas fungsi |
|---|---|---|---|---|---|---|
| 16:31 | 10 (8/1 + 1 nama diri) | 5 | 2 | 4 | 4 | P 4, REL 1 |
| 16:32 | 9 (9/0) | 3 | 1 | 5 | 3 | REL 1, P 2 |
| 16:33 | 13 (11/2) | 9 | 1 | 7 | 5 | INTG 1, RES 1, SUB 1, CONJ 3, P 2, REL 1 |
| 16:34 | 6 (6/0) | 4 | 0 | 5 | 1 | REL 2, P 2 |
| 16:35 | 16 (14/2) | 16 | 1 | 6 | 9 | REL 2, COND 1, NEG 1, P 7, PRON 1, CONJ 2, REM 1, RES 1 |
| **Total** | **54 (48/5 + 1 nama diri)** | **37** | **5** | **27** | **22** | P 17, REL 7, CONJ 5, RES 2, INTG 1, SUB 1, COND 1, NEG 1, PRON 1, REM 1 |

Nama diri: **1** — 16:31:2 *ʿadnin* (PN tanpa akar QAC; preseden 13:23:2 dan 9:72:16 *ʿadnin* PN 'nama diri'; R-QS11-11). Mismatch fungsi-vs-akar [] dan kata-vs-tokenline [] (dari `analisis-16-31-35.out`).

### §4.2 Akar baru (D-22140)

**Akar berbeda 36; lema berbeda 37.** Akar berlema ganda 1: sh-y-ʾ (*shāʾa*, *shayʾ*).

**Akar baru: 0.** Cek pola eksak `| akar |` atas 1.724 berkas .md (kecuali `dossier-an-nahl-16-*.md`) + cek silang morph-table-*.json lain + morph-rows-3/13/14/15/16 (paralel) — **semua 36 akar teratestasi**. Cek diulang sesudah SELURUH 26 rentang QS 16 mendarat (morph-rows-16-*.json dan morph-table-16-*.json lengkap): tetap **0 akar baru**. Akar dengan hit .md tersedikit: ḥ-y-q 1 hit (dossier-al-anam-6-6-10.md) — tetapi teratestasi di morph-table (*faḥāqa* 6:10:6, *waḥāqa* 11:8:17), bukan baru. Turunan lokal: akar lab **1.010 tetap** (REKONSILIASI KOORDINATOR).

### §4.3 Lokus DRAF (D-22141)

**5 lokus DRAF:**
- **16:31:14 *l-lahu*** (ʾ-l-h, lema *Allāh*, PN) — **DRAF (A1)**. Perdebatan a-l-h vs ism ʿalam; TAHAN DRAF (disetujui pengguna 2026-12-01; standar-korpus.md:926). Preseden: lema *Allāh* 1.038× DRAF, 0× T di morph-table lab (mis. 10:3:3, 10:31:24 *l-lahu* PN DRAF).
- **16:33:18 *l-lahu*** — sama, DRAF (A1).
- **16:35:6 *l-lahu*** — sama, DRAF (A1).
- **16:33:15 *qablihim*** (q-b-l, lema *qabl*, N) — **DRAF-bentuk bersufiks (D-7320 butir 5)**. Preseden: kata *qablihim* 9× DRAF, 0× T (mis. 6:6:6, 10:102:9, 13:42:5); kontras *qablu*/*qabla* tanpa sufiks TERVALIDASI (49× T). Akar q-b-l sendiri TERVALIDASI.
- **16:35:26 *qablihim*** — sama, DRAF-bentuk bersufiks (D-7320 butir 5).

### §4.4 Saksi ẓarf (D-22142)

**Saksi ẓarf baru: 0. Saksi 1594–1603 semuanya tidak terpakai** (dicatat sebagai tidak terpakai; saksi bebas berikutnya tetap 1594 — §9.3).

- **16:31:6 *taḥtihā*** (N, lema *taḥt*, t-ḥ-t TERVALIDASI) **BUKAN saksi** — QAC menyatakan noun (genitif + pronomina), bukan location adverb; preseden penolakan D-8410 (6:24 *taḥtihim* N berkonten BUKAN saksi) dan D-9068 (65:13 *taḥti* N BUKAN saksi; kontras 61:3 *fawqa* LOC saksi 207).
- **16:33:15 *qablihim* dan 16:35:26 *qablihim*** (N, DRAF-bentuk) **BUKAN saksi** — preseden D-8410 (6:6 *qablihim* dan 10:5 *qablika* N berkonten DRAF-bentuk, bukan saksi ẓarf).
- **16:35:10 *dūnihi* dan 16:35:19 *dūnihi*** (N, lema *dūn*, d-w-n TERVALIDASI) **BUKAN saksi** per R-QS9-02 (*dūn* N BUKAN saksi); preseden 6:51:12 *dūnihi* N BUKAN saksi (hanya bentuk manṣūb *dūna* LOC yang saksi, mis. 4:48:10 saksi 122).

### §4.5 Lema tanpa preseden (D-22143)

**Lema tanpa preseden QS 3–4: 4** — *balāgh* (16:35:31), *muttaqī* (16:31:15), *ʾamr* (16:33:9), *ḥāqa* (16:34:5).

**Benar-benar baru vs QS 3–15 + QS 16 paralel: 0** — keempatnya sudah teratestasi di QS 5–15 (*balāgh* T 5×, mis. 5:92:12; *muttaqī* T 12×, mis. 5:27:24; *ʾamr* T 2×, 12:83:6 dan 12:102:12; *ḥāqa* T 2×, 6:10:6 dan 11:8:17).

### §4.6 Keputusan kelas (D-22144)

Keputusan kelas penting beserta preseden (dipakai tag pertama QAC bila terbelah; yang terbelah dijadikan Q):

- **16:31:1 *jannātu* N, lema *jannah*** — preseden *jannah* T 33×.
- **16:31:2 *ʿadnin* PN nama diri** — tanpa akar QAC (R-QS11-11); preseden 13:23:2, 9:72:16 *ʿadnin* PN 'nama diri'.
- **16:31:3 *yadkhulūnahā* V, lema *dakhala*** — preseden *dakhala* T 22×.
- **16:31:4 *tajrī* V, lema *jarā*** — preseden *jarā* T 18× (4:13:10, 4:57:7 *tajrī*).
- **16:31:6 *taḥtihā* N, lema *taḥt*** — preseden *taḥtihā* N T 10×; BUKAN saksi (§4.4).
- **16:31:7 *l-anhāru* N, lema *nahr*** — preseden *nahr* T 14× (4:57:10, 5:12:36 *l-anhāru*).
- **16:31:11 *yashāūna* V, lema *shāʾa*** — preseden *shāʾa* T 66×.
- **16:31:12 *kadhālika* P** — fungsi; preseden *kadhālika* P fungsi 26× (unanim).
- **16:31:13 *yajzī* V, lema *jazā*** — preseden *jazā* T 24×.
- **16:31:14 *l-lahu* PN DRAF, lema *Allāh*** — A1 TAHAN DRAF (§4.3).
- **16:31:15 *l-mutaqīna* N, lema *muttaqī*** — preseden *muttaqī* T 12× (5:27:24, 5:46:26 *l-mutaqīna*).
- **16:32:2 *tatawaffāhumu* V, lema *tawaffā*** — preseden *tawaffā* T 12× (4:97:3 *tawaffāhumu*).
- **16:32:3 *l-malāikatu* N, lema *malak*** — preseden *malak* T 27×.
- **16:32:4 *ṭayyibīna* N, lema *ṭayyib*** — QAC N; preseden N 12× (mis. 10:93:9 *l-ṭayibāti* N) vs ADJ 10× — dipakai N per QAC.
- **16:32:6 *salāmun* N, lema *salām*** — preseden *salām* T 16×.
- **16:32:8 *ud'khulū* V, lema *dakhala*** — preseden *dakhala* T 22×.
- **16:32:9 *l-janata* PN TERVALIDASI, lema *jannah*** — QAC PN berakar j-n-n; preseden 4:124:13 *l-janata* PN T (lema *jannah*); kontras 16:31:2 *ʿadnin* tanpa akar → 'nama diri'.
- **16:32:11 *kuntum* V, lema *kāna*** — preseden *kāna* T 477×.
- **16:32:12 *taʿmalūna* V, lema *ʿamila*** — preseden *ʿamila* T 78×.
- **16:33:1 *hal* INTG** — fungsi; preseden *hal* INTG fungsi 21× (unanim).
- **16:33:2 *yanẓurūna* V, lema *naẓara*** — preseden *naẓara* T 27×.
- **16:33:3 *illā* RES** — fungsi; preseden 160× RES fungsi (mis. 10:3:20).
- **16:33:5 *tatiyahumu* V, lema *atā*** — ejaan lema dikoreksi *ʾatā* → *atā* (DIPUTUSKAN pengguna 2026-12-10, R-QS16-09).
- **16:33:8 *yatiya* V, lema *atā*** — sama (dikoreksi *ʾatā* → *atā*, R-QS16-09).
- **16:33:9 *amru* N, lema *ʾamr*** — preseden *ʾamr* T 2× (12:83:6, 12:102:12).
- **16:33:10 *rabbika* N, lema *rabb*** — preseden *rabb* T 281×.
- **16:33:12 *faʿala* V, lema *faʿala*** — preseden *faʿala* T 26×.
- **16:33:15 *qablihim* N DRAF, lema *qabl*** — DRAF-bentuk bersufiks, D-7320 butir 5 (§4.3); BUKAN saksi (§4.4).
- **16:33:16 *wamā* CONJ** — tag pertama QAC; preseden *wamā* CONJ fungsi 151× (vs REM 39×).
- **16:33:17 *ẓalamahumu* V, lema *ẓalama*** — preseden *ẓalama* T 41×.
- **16:33:19 *walākin* CONJ** — tag pertama QAC; preseden terbelah: REM 11× vs CONJ 8× vs SUP 1× (Q885).
- **16:33:21 *anfusahum* N, lema *nafs*** — preseden *nafs* T 110×.
- **16:34:1 *fa-aṣābahum* V, lema *aṣāba*** — REM+V → konten; ejaan lab *aṣāba* (tanpa ʾ awal), preseden T 28×.
- **16:34:2 *sayyiātu* N, lema *sayyiʾah*** — preseden *sayyiʾah* T 19×.
- **16:34:5 *waḥāqa* V, lema *ḥāqa*** — CONJ+V → konten; preseden *ḥāqa* T 2× (6:10:6 *faḥāqa*, 11:8:17 *waḥāqa*).
- **16:34:10 *yastahziūna* V, lema *istahzaʾa*** — preseden *istahzaʾa* T 9×.
- **16:35:1 *waqāla* V, lema *qāla*** — CONJ+V → konten; preseden *qāla* T 557×.
- **16:35:3 *ashrakū* V, lema *ashraka*** — ejaan lab *ashraka* (tanpa ʾ awal), preseden T 34× (10:28:7 *ashrakū*).
- **16:35:4 *law* COND** — fungsi; preseden *law* COND fungsi (15:2:5).
- **16:35:5 *shāa* V, lema *shāʾa*** — preseden *shāʾa* T 66×.
- **16:35:7 *mā* NEG** — fungsi; preseden NEG-fungsi.
- **16:35:8 *ʿabadnā* V, lema *ʿabada*** — preseden *ʿabada* T 39×.
- **16:35:10 *dūnihi* N, lema *dūn*** — preseden *dūnihi* N T 9×; BUKAN saksi (§4.4, R-QS9-02).
- **16:35:12 *shayin* N, lema *shayʾ*** — preseden *shayʾ* T 83×.
- **16:35:13 *naḥnu* PRON** — fungsi; preseden *naḥnu* PRON fungsi 15× (unanim).
- **16:35:14 *walā* CONJ** — tag pertama QAC; fungsi.
- **16:35:15 *ābāunā* N, lema *ābāʾ*** — ejaan mayoritas lab *ābāʾ* 13× (untuk kata *ābāunā*: *ābāʾ* 2× vs *ab* 1×); kontras *ʾab* 9×, *ab* 3×, *ābā'* 1× (Q886).
- **16:35:17 *ḥarramnā* V, lema *ḥarrama*** — preseden *ḥarrama* T 26× (4:160:5 *ḥarramnā*).
- **16:35:19 *dūnihi* N, lema *dūn*** — sama seperti 35:10; BUKAN saksi.
- **16:35:26 *qablihim* N DRAF, lema *qabl*** — sama seperti 33:15; BUKAN saksi.
- **16:35:27 *fahal* REM** — tag pertama QAC; preseden *fahal* REM fungsi 6× (unanim).
- **16:35:29 *l-rusuli* N, lema *rasūl*** — preseden *rasūl* T 131×.
- **16:35:31 *l-balāghu* N, lema *balāgh*** — preseden *balāgh* T 5× (5:92:12 *l-balāghu*).
- **16:35:32 *l-mubīnu* N, lema *mubīn*** — QAC N; preseden N 12× (mis. 12:1:5 *l-mubīni* N) vs ADJ 28× — dipakai N per QAC (Q888).

### §4.7 Tabel morfologi per lokus

Sumber: `morph-table-16-31-35.json` (91 baris {v, i, kata, lema, akar, kelas, status}). Format ringkas per ayat: `i. kata — lema — akar — kelas — status`. Status: T = TERVALIDASI, D = DRAF, F = fungsi, ND = nama diri.

**16:31 (15):** 1. jannātu — jannah — j-n-n — N — T · 2. ʿadnin — — — PN — ND · 3. yadkhulūnahā — dakhala — d-kh-l — V — T · 4. tajrī — jarā — j-r-y — V — T · 5. min — — — P — F · 6. taḥtihā — taḥt — t-ḥ-t — N — T · 7. l-anhāru — nahr — n-h-r — N — T · 8. lahum — — — P — F · 9. fīhā — — — P — F · 10. mā — — — REL — F · 11. yashāūna — shāʾa — sh-y-ʾ — V — T · 12. kadhālika — — — P — F · 13. yajzī — jazā — j-z-y — V — T · 14. l-lahu — Allāh — ʾ-l-h — PN — D · 15. l-mutaqīna — muttaqī — w-q-y — N — T

**16:32 (12):** 1. alladhīna — — — REL — F · 2. tatawaffāhumu — tawaffā — w-f-y — V — T · 3. l-malāikatu — malak — m-l-k — N — T · 4. ṭayyibīna — ṭayyib — ṭ-y-b — N — T · 5. yaqūlūna — qāla — q-w-l — V — T · 6. salāmun — salām — s-l-m — N — T · 7. ʿalaykumu — — — P — F · 8. ud'khulū — dakhala — d-kh-l — V — T · 9. l-janata — jannah — j-n-n — PN — T · 10. bimā — — — P — F · 11. kuntum — kāna — k-w-n — V — T · 12. taʿmalūna — ʿamila — ʿ-m-l — V — T

**16:33 (22):** 1. hal — — — INTG — F · 2. yanẓurūna — naẓara — n-ẓ-r — V — T · 3. illā — — — RES — F · 4. an — — — SUB — F · 5. tatiyahumu — atā — ʾ-t-y — V — T · 6. l-malāikatu — malak — m-l-k — N — T · 7. aw — — — CONJ — F · 8. yatiya — atā — ʾ-t-y — V — T · 9. amru — ʾamr — ʾ-m-r — N — T · 10. rabbika — rabb — r-b-b — N — T · 11. kadhālika — — — P — F · 12. faʿala — faʿala — f-ʿ-l — V — T · 13. alladhīna — — — REL — F · 14. min — — — P — F · 15. qablihim — qabl — q-b-l — N — D · 16. wamā — — — CONJ — F · 17. ẓalamahumu — ẓalama — ẓ-l-m — V — T · 18. l-lahu — Allāh — ʾ-l-h — PN — D · 19. walākin — — — CONJ — F · 20. kānū — kāna — k-w-n — V — T · 21. anfusahum — nafs — n-f-s — N — T · 22. yaẓlimūna — ẓalama — ẓ-l-m — V — T

**16:34 (10):** 1. fa-aṣābahum — aṣāba — ṣ-w-b — V — T · 2. sayyiātu — sayyiʾah — s-w-ʾ — N — T · 3. mā — — — REL — F · 4. ʿamilū — ʿamila — ʿ-m-l — V — T · 5. waḥāqa — ḥāqa — ḥ-y-q — V — T · 6. bihim — — — P — F · 7. mā — — — REL — F · 8. kānū — kāna — k-w-n — V — T · 9. bihi — — — P — F · 10. yastahziūna — istahzaʾa — h-z-ʾ — V — T

**16:35 (32):** 1. waqāla — qāla — q-w-l — V — T · 2. alladhīna — — — REL — F · 3. ashrakū — ashraka — sh-r-k — V — T · 4. law — — — COND — F · 5. shāa — shāʾa — sh-y-ʾ — V — T · 6. l-lahu — Allāh — ʾ-l-h — PN — D · 7. mā — — — NEG — F · 8. ʿabadnā — ʿabada — ʿ-b-d — V — T · 9. min — — — P — F · 10. dūnihi — dūn — d-w-n — N — T · 11. min — — — P — F · 12. shayin — shayʾ — sh-y-ʾ — N — T · 13. naḥnu — — — PRON — F · 14. walā — — — CONJ — F · 15. ābāunā — ābāʾ — ʾ-b-w — N — T · 16. walā — — — CONJ — F · 17. ḥarramnā — ḥarrama — ḥ-r-m — V — T · 18. min — — — P — F · 19. dūnihi — dūn — d-w-n — N — T · 20. min — — — P — F · 21. shayin — shayʾ — sh-y-ʾ — N — T · 22. kadhālika — — — P — F · 23. faʿala — faʿala — f-ʿ-l — V — T · 24. alladhīna — — — REL — F · 25. min — — — P — F · 26. qablihim — qabl — q-b-l — N — D · 27. fahal — — — REM — F · 28. ʿalā — — — P — F · 29. l-rusuli — rasūl — r-s-l — N — T · 30. illā — — — RES — F · 31. l-balāghu — balāgh — b-l-gh — N — T · 32. l-mubīnu — mubīn — b-y-n — N — T

## §5 Perbandingan tafsir

Teks penuh keenam kolom surahquran ada di `teks-tafsir-16-31-35.txt`. **Duplikat tafsir: TIDAK ADA** (cek pairwise SHA-256 per kolom — keenam kolom berbeda di kelima ayat). Pemeriksaan bleed kolom Shihab/Muntakhab: **TIDAK ADA bleed** — TETAPI Shihab/Muntakhab 16:33 dibuka dua kalimat transisi yang merujuk balasan orang bertakwa di 16:31–32 ("Mereka itu adalah orang-orang bertakwa yang telah mempersiapkan diri untuk menghadapi akhirat. Itulah balasan mereka.") sebelum masuk ke materi 16:33; dicatat sebagai transisi, bukan bleed (P2094 — lihat §5.7). Tahlili: **4 rujukan bernomor unik** (D-22155) + **0 label nama-surah tanpa nomor** + **4 kutipan ﴿﴾** (41:30 di 16:32; 37:21 di 16:34; 21:25 dan 29:69 di 16:35); karakter Arab unik 683 (0 + 401 + 0 + 65 + 217).

### §5.1 Hamka (D-22146; P2088)

**KOSONG — Hamka TIDAK ADA untuk QS 16.** `hamka02.txt` berakhir di penutup QS 4. Bukti posisi tag (semua < akhir QS 4, RAW 2398060): '(pangkal ayat 31)' 1× pos 1291590; '(pangkal ayat 32)' 1× pos 163783; '(pangkal ayat 33)' 1× pos 1321303; '(pangkal ayat 34)' 0×; '(pangkal ayat 35)' 2× pos 174939, 1355628; '(ujung ayat 31)' 1×; '(ujung ayat 32)' 1×; '(ujung ayat 33)' 0×; '(ujung ayat 34)' 1×; '(ujung ayat 35)' 2×; '(ayat 31).' 1×; '(ayat 32).' 0×; '(ayat 33).' 1×; '(ayat 34).' 1×; '(ayat 35).' 0×; 'Surat An-Nahl (Ayat' 0×; 'An-Nahl' sesudah RAW 2398060: 0. Kartu kosong — **tidak diisi dari tafsir lain**.

### §5.2 Mishbah (D-22147; P2089)

**KOSONG — Mishbah TIDAK ADA untuk QS 16.** `mishbah2.txt` berakhir di tengah AYAT 153 QS 4. Bukti posisi tag (semua < akhir QS 4): 'AYAT 31' 2× pos 179125, 915717; 'AYAT 32' 2× pos 187952, 918695; 'AYAT 33' 3× pos 192422, 192442, 929229; 'AYAT 34' 0×; 'AYAT 35' 1× pos 196220. Kartu kosong — **tidak diisi dari tafsir lain**. **F-334 tetap 95, tidak terukur** (konsekuensi langsung: perbandingan tiga sumber Hamka/Mishbah/Kemenag tidak dapat dilakukan untuk QS 16).

### §5.3 Tahlili (D-22148)

Total 8.233 kar / 1.155 kata; Arab 683 kar; rujukan bernomor unik 4 (D-22155); kutipan ﴿﴾ 4.

- **16:31 (756 kar / 102 kata; Arab 0):** Allah menjelaskan keadaan surga yang akan menjadi tempat orang-orang bertakwa, yaitu surga ʿAdn yang mengalir di bawahnya sungai-sungai; di situ mereka mendapatkan apa yang diinginkan — kenikmatan pemandangan, peralatan, dan pelayanan yang melebihi kepuasan dunia. Mereka kekal selama-lamanya. Penegasan ini penting agar orang mukmin selalu memupuk ketakwaan sehingga meningkat ke derajat lebih tinggi.
- **16:32 (2.279 kar / 312 kata; Arab 401):** Orang bertakwa yang taat dan menjauhi larangan, ketika malaikat maut datang mencabut nyawanya, mati husnul khatimah dan mendapat salam sejahtera dari malaikat, karena bersih dari kemusyrikan dan kemaksiatan dan jiwanya tetap di bawah bimbingan wahyu. — Kutipan **﴿41:30﴾** (Fuṣṣilat/41: 30): "Sesungguhnya orang-orang yang berkata, 'Tuhan kami adalah Allah' kemudian mereka meneguhkan pendirian mereka, maka malaikat-malaikat akan turun kepada mereka (dengan berkata), 'Janganlah kamu merasa takut dan janganlah kamu bersedih hati; dan bergembiralah kamu dengan (memperoleh) surga yang telah dijanjikan kepadamu.'" — Lalu malaikat memberi kabar gembira bahwa mereka akan memasuki surga sesuai amal perbuatan mereka, janji Allah sesudah hari kebangkitan. — Hadis Muhammad bin Kaʿab al-Quraẓī: apabila seorang hamba mukmin tiba saat kematiannya, datanglah malaikat seraya berkata, "Salam sejahtera untukmu hai wali Allah, Allah mengirimkan salam untukmu dan memberikan berita gembira bahwa engkau akan masuk surga." (Riwayat Ibnu Jarīr aṭ-Ṭabarī dan al-Baihaqī.)
- **16:33 (1.608 kar / 221 kata; Arab 0):** Tidak ada gunanya memberi kesempatan kepada musyrik Mekah untuk mengubah sikap; mereka tetap demikian sampai malaikat merenggut nyawa mereka atau datang perintah Tuhan menurunkan azab di dunia seperti dialami orang kafir sebelum mereka — ada yang dibinasakan suara petir, gempa bumi, banjir besar, dan angin topan. Ayat ini ancaman keras agar mereka beriman dan segera meninggalkan kebatilan. Nenek moyang mereka yang sama sifatnya telah mengalami kehancuran lebih dulu karena azab akibat tidak mau mendengarkan seruan para rasul. Allah tidak menganiaya mereka; mereka sendiri menganiaya diri sendiri — Allah telah cukup memberi bimbingan wahyu dan bukti jelas, tetapi mereka membangkang, mendustakan kebenaran, dan menciptakan patung-patung sebagai tuhan-tuhan yang dipersekutukan kepada Allah.
- **16:34 (872 kar / 125 kata; Arab 65):** Mereka ditimpa bencana mengerikan karena kejahatan mereka; tidak seorang pun dapat melepaskan diri karena semuanya berjalan menurut ketentuan dan sunnah Allah. Mereka telah diperingatkan berulang kali, tetapi justru mendustakan dan memperolok-olok rasul yang membawa berita kehancuran itu. Di akhirat mereka merasakan yang lebih mengerikan — diputuskan memasuki pintu-pintu Jahanam. — Kutipan **﴿37:21﴾** (aṣ-Ṣaffāt/37: 21): "Inilah hari keputusan yang dahulu kamu dustakan."
- **16:35 (2.718 kar / 395 kata; Arab 217):** Tipu daya musyrik dan alasan mereka mendustakan Rasulullah: mereka menyembah berhala karena menganggap Allah merestui peribadatan itu; demikian pula penetapan baḥīrah (unta betina yang telah beranak lima kali dan anak kelima itu jantan), sāʾibah (unta betina yang dibiarkan pergi ke mana saja lantaran suatu nazar), waṣīlah (domba betina yang melahirkan anak kembar jantan dan betina), dan ḥām (unta jantan yang tidak boleh diganggu gugat lagi karena telah membuahi unta betina sepuluh kali) sebagai binatang haram, menurut mereka sudah direstui Allah. Allah menyangkal alasan itu dan menolak dugaan mereka: Allah telah menyampaikan petunjuk melalui rasul-Nya. — Kutipan **﴿21:25﴾** (al-Anbiyāʾ/21: 25): "Dan Kami tidak mengutus seorang rasul pun sebelum engkau (Muhammad), melainkan Kami wahyukan kepadanya, bahwa tidak ada tuhan (yang berhak disembah) selain Aku, maka sembahlah Aku." — Kutipan **﴿29:69﴾** (al-ʿAnkabūt/29: 69): "Dan orang-orang yang berjihad untuk (mencari keridaan) Kami, Kami akan tunjukkan kepada mereka jalan-jalan Kami. Dan sungguh, Allah beserta orang-orang yang berbuat baik." — Oleh sebab itu, bila ada orang tidak mau mendengarkan ajakan rasul, bukanlah tugas rasul memaksa mereka menerima dakwahnya; Islam tidak memaksa mereka yang tidak mau menerima kebenaran.

### §5.4 Wajiz (D-22148)

Total 2.422 kar / 339 kata.

- **16:31 (279 kar / 39 kata):** Ganjaran di negeri akhirat itu di antaranya berupa surga-surga ʿAdn yang mereka masuki, yang mengalir di bawahnya sungai-sungai. Di dalam surga-surga itu mereka mendapat segala apa yang diinginkan. Demikianlah Allah memberi balasan kepada orang yang bertakwa dengan sepenuh hati.
- **16:32 (404 kar / 57 kata):** Mereka yang mendapat anugerah dari Allah berupa surga-surga adalah orang yang diwafatkan oleh para malaikat dalam keadaan berbuat baik. Di akhirat mereka, yakni para malaikat, mengatakan kepada mereka, "Salamun ʿalaikum; keselamatan, kesejahteraan, dan kedamaian bagi kalian! Masuklah ke dalam surga yang telah Allah siapkan untuk kamu karena apa yang telah kamu kerjakan berupa amal-amal baik di dunia."
- **16:33 (786 kar / 106 kata):** Setelah membandingkan azab bagi orang kafir dengan balasan pahala bagi orang yang bertakwa, Allah lalu menyusulinya dengan kembali membicarakan keadaan orang-orang kafir. Allah berfirman, "Tidak ada yang ditunggu oleh mereka, yakni orang kafir, selain datangnya para malaikat yang membawa azab kepada mereka atau mencabut nyawa mereka, atau datangnya perintah, ketentuan, dan ketetapan Tuhanmu kepada mereka, wahai Nabi Muhammad. Sama halnya dengan perlakuan buruk kaum musyrik kepadamu, demikianlah pula yang telah diperbuat oleh orang-orang kafir sebelum mereka kepada rasul mereka. Allah tidak menzalimi mereka karena Allah telah menjelaskan kepada mereka petunjuk menuju jalan kebaikan, justru merekalah yang selalu menzalimi diri mereka sendiri karena enggan menerima petunjuk itu.
- **16:34 (227 kar / 33 kata):** Karena keengganan mereka itulah maka wajar bila mereka ditimpa azab sebagai balasan atas perbuatan mereka dan diliputi oleh azab yang tidak mungkin mereka hindari sebagai akibat dari apa yang dulu selalu mereka perolok-olokkan.
- **16:35 (726 kar / 104 kata):** Dan betapa buruk ucapan orang musyrik itu. Mereka berkata, "Jika Allah menghendaki, niscaya kami tidak akan menyembah sesuatu apa pun selain Dia. Baik kami maupun bapak-bapak kami tidak akan melakukan hal itu jika memang Allah menghendakinya. Dan jika Allah menghendaki, tidak pula kami akan mengharamkan sesuatu pun yang telah dihalalkan oleh-Nya tanpa izin dan kehendak-Nya." Ucapan, sikap, dan perbuatan kaum musyrik itu bukanlah hal baru, karena demikian pula-lah yang telah diperbuat oleh orang kafir sebelum mereka. Mereka selalu mencari-cari alasan untuk menolak tuntunan Allah yang disampaikan oleh para rasul. Bukankah kewajiban para rasul itu hanya menyampaikan amanat dan tuntunan Allah dengan jelas kepada kaumnya?

### §5.5 Jalalayn (D-22148)

Total 2.371 kar / 361 kata.

- **16:31 (325 kar / 49 kata):** "( Yaitu surga Adn ) sebagai tempat tinggal. Lafal jannaatu Adn adalah mubtada sedangkan khabarnya ialah ( mereka masuk ke dalamnya; mengalir di bawahnya sungai-sungai, di dalam surga itu mereka mendapat segala apa yang mereka kehendaki. Demikianlah ) pembalasan itu ( Allah memberi balasan kepada orang-orang yang bertakwa. )"
- **16:32 (404 kar / 66 kata):** "( Yaitu orang-orang ) lafal alladziina di sini menjadi na`at atau sifat ( yang diwafatkan oleh para malaikat dalam keadaan baik ) yakni suci dari kekafiran ( dengan mengatakan ) para malaikat itu berkata kepada mereka ketika akan diwafatkan ( "Salaamun `alaikum." ) dan dikatakan pula kepada mereka kelak di hari akhirat ( "Masuklah kalian ke dalam surga itu disebabkan apa yang telah kalian kerjakan." )"
- **16:33 (689 kar / 105 kata):** "( Tidak ada ) tiada ( yang ditunggu-tunggu ) oleh orang-orang kafir ( selain datang kepada mereka ) dapat dibaca ta'tiyahum atau ya'tiyahum ( para malaikat ) untuk mencabut nyawa mereka ( atau datangnya perintah Rabbmu ) yakni azab atau hari kiamat yang terdapat di dalamnya azab buat mereka. ( Demikianlah ) seperti apa yang telah dilakukan oleh mereka ( telah dilakukan pula oleh orang-orang sebelum mereka ) daripada umat-umat terdahulu yang mendustakan rasul-rasul mereka kemudian mereka dibinasakan. ( Dan sekali-kali Allah tidak menganiaya mereka ) dengan membinasakan mereka tanpa dosa ( akan tetapi merekalah yang selalu menganiaya diri mereka sendiri ) karena melakukan kekafiran."
- **16:34 (190 kar / 29 kata):** "( Maka mereka ditimpa oleh akibat kejahatan perbuatan mereka sendiri ) yakni pembalasannya ( dan dibinasakanlah ) diazablah ( mereka oleh apa yang selalu mereka perolok-olokkan ) yaitu azab."
- **16:35 (763 kar / 112 kata):** "( Dan berkatalah orang-orang musyrik ) dari kalangan penduduk Mekah ( "Jika Allah menghendaki niscaya kami tidak akan menyembah sesuatu apa pun selain Dia, baik kami maupun bapak-bapak kami, dan tidak pula kami mengharamkan sesuatu pun tanda izin-Nya ) yaitu mengharamkan bahirah dan saibah. Ini berarti bahwa kemusyrikan kami dan pengharaman kami ini berdasarkan kehendak-Nya karena Dia rela terhadapnya. Maka Allah berfirman menyanggah mereka: ( Demikianlah yang diperbuat oleh orang-orang sebelum mereka ) artinya mereka telah mendustakan rasul-rasul mereka tentang apa yang didatangkan oleh para rasul itu ( maka tidak ada ) ( kewajiban atas para rasul selain dari menyampaikan amanat Allah dengan terang ) dan mereka tidak berkewajiban untuk memberi hidayah."

### §5.6 Mokhtasar (D-22148)

Total 2.271 kar / 308 kata.

- **16:31 (398 kar / 53 kata):** Surga-surga tempat tinggal kekal yang mereka masuki, sungai-sungai mengalir di bawah istana-istana dan pepohonannya, di sana mereka mendapatkan segala yang mereka inginkan berupa makanan, minuman dan lainnya. Balasan yang Kami berikan kepada orang-orang yang bertakwa dari umat Muhammad -ṣallallāhu ʿalaihi wa sallam- ini juga Kami berikan kepada orang-orang yang bertakwa dari umat-umat terdahulu.
- **16:32 (321 kar / 48 kata):** Yaitu orang-orang yang ketika nyawa mereka dicabut oleh Malaikat maut dan para asistennya hati mereka dalam keadaan bersih dari kekufuran, para Malaikat berkata kepada mereka, "Keselamatan untuk kalian, silakan masuk ke dalam Surga karena apa yang kalian perbuat di dunia berupa keyakinan yang sahih dan amal yang saleh."
- **16:33 (633 kar / 85 kata):** Orang-orang musyrikin yang mendustakan itu tidak menunggu kecuali kedatangan Malaikat maut dan para asistennya untuk mencabut nyawa mereka dan memukul wajah dan punggung mereka, atau datang kepada mereka keputusan azab Allah yang memberangus mereka di dunia. Perbuatan yang dilakukan oleh orang-orang musyrikin di Makkah sama dengan perbuatan yang dilakukan oleh orang-orang musyrikin sebelum mereka, maka Allah membinasakan mereka, Allah tidak menzalimi mereka manakala Dia membinasakan mereka, akan tetapi mereka yang menzalimi diri mereka sendiri dengan menjerumuskan diri ke dalam lubang kebinasaan berupa kekufuran kepada Allah.
- **16:34 (172 kar / 25 kata):** Maka turunlah hukuman atas amal perbuatan yang mereka lakukan. Dan mereka dikelilingi oleh azab yang selama ini mereka cemoohkan manakala mereka diingatkan dengan azab itu.
- **16:35 (747 kar / 97 kata):** Orang-orang yang menyandingkan selain Allah dengan Allah dalam ibadah berkata, "Seandainya Allah berkehendak agar kami menyembah-Nya semata dan tidak menyekutukan-Nya dengan sesuatu selain-Nya niscaya kami tidak menyembah selain-Nya bersama-Nya, tidaklah kami dan tidak pula nenek moyang kami sebelum kami. Seandainya Allah berkehendak agar kami tidak mengharamkan sesuatu niscaya kami tidak mengharamkannya." Hujah batil ini diucapkan oleh orang-orang kafir terdahulu. Tugas para Rasul hanya menyampaikan dengan jelas risalah yang mereka diperintahkan agar menyampaikannya. Tidak ada hujah bagi orang-orang kafir dalam beralasan dengan takdir sesudah Allah memberi mereka kehendak dan keinginan di samping telah mengutus para Rasul kepada mereka.

### §5.7 Shihab / Muntakhab (D-1472) (D-22150; P2090, P2094)

**D-1472: 5/5 strong terjemahan-saja DAN 5/5 teks-utuh** (baru dan D-7237 sama; skrip `d1472-ulang-16-31-35.py`). "( 1)" 0× di kelima ayat — teks utuh = terjemahan. Turunan lokal kumulatif: terjemahan-saja 1.638/1.642 → **1.643/1.647** bila diterima; teks-utuh 930/942 → **935/947** bila diterima (REKONSILIASI KOORDINATOR).

Shihab total 2.571 kar / 347 kata; Muntakhab total 2.577 kar / 347 kata — **Muntakhab +1/+2 kar per ayat** (perbedaan hanya tanda penutup: 16:31 +1 ".", 16:32 +2 `."`, 16:33 +1 ".", 16:34 +1 ".", 16:35 +2 `."`); Shihab tanpa titik penutup di kelima ayat, Muntakhab menambahkannya.

**Bernada tafsir/parafrasa (P2090, lanjutan pola QS 10–15):** rasio Shihab/R33-bersih per ayat: 360/207 = 1,74; 374/207 = 1,81; 840/288 = 2,92; 132/114 = 1,16; 865/346 = 2,50. Isi per ayat:
- **16:31:** Yaitu surga-surga sebagai tempat tinggal dengan istana-istana dan pepohonan yang dialiri sungai-sungai. Di dalamnya terdapat kenikmatan apa saja yang mereka kehendaki. Dengan ganjaran yang baik seperti ini, Allah akan memberikan balasan kepada orang-orang bertakwa yang beriman kepada-Nya, meninggalkan hal-hal yang menyebabkan murka-Nya dan berbuat kebajikan.
- **16:32:** Mereka itulah orang-orang yang dicabut nyawanya oleh malaikat dalam keadaan suci dari perbuatan syirik dan maksiat. Untuk menenangkan mereka, malaikat berkata, "Rasa aman disediakan untuk kalian dari sisi Allah. Setelah ini kalian tidak akan ditimpa bencana. Bergembiralah dengan surga yang akan kalian masuki sebagai balasan dari perbuatan baik kalian semasa hidup di dunia."
- **16:33:** Mereka itu adalah orang-orang bertakwa yang telah mempersiapkan diri untuk menghadapi akhirat. Itulah balasan mereka. Adapun orang-orang musyrik, karena sikap membangkang dan mempertahankan kemusyrikan, mereka tiada lain hanya menunggu kedatangan malaikat yang akan mencabut nyawa mereka dalam keadaan menzalimi diri sendiri dengan perbuatan syirik dan jahat. Setelah itu datang kepada mereka siksaan Tuhanmu yang menghancurkan mereka semua. Perbuatan para pembangkang itu sama dengan yang pernah dilakukan oleh orang-orang sebelum mereka terhadap para nabinya. Maka Allah memberikan hukuman kepada mereka karena perbuatan itu. Allah tidak bersikap zalim saat memberikan hukuman kepada mereka. Akan tetapi merekalah yang menzalimi diri mereka sendiri, karena mereka sendiri yang menjerumuskan diri ke dalam siksa Allah dengan berbuat ingkar. — **Rasio 2,92** (Shihab 840 kar vs R33 288 kar): Shihab membuka dengan dua kalimat tentang balasan orang bertakwa (materi 16:31–32) sebelum masuk ke materi 16:33 (P2094).
- **16:34:** Mereka ditimpa balasan atas kejahatan yang mereka perbuat. Mereka diliputi oleh azab yang dahulu selalu mereka ingkari dan cemoohkan.
- **16:35:** Dengan keras kepala, orang-orang musyrik itu berkata, "Jika Allah berkehendak agar kami menyembah dan menaati segala perintah-Nya, niscaya kami tidak akan menyembah selain Dia. Dan kami tidak akan mengharamkan sesuatu yang tidak diharamkan Allah seperti bahîrah dan sâ'ibah." Jelas, ini adalah alasan keliru yang mereka jadikan sandaran untuk membenarkan kekufuran. Alasan ini pula yang dijadikan sandaran oleh orang-orang kafir terdahulu sebelum mereka setelah Kami mengutus beberapa rasul yang mengajak kepada ajaran tauhid, menaati perintah-Nya dan melarang berbuat syirik serta melarang mengharamkan sesuatu yang tidak diharamkan-Nya. Dengan demikian, bukti-bukti telah cukup bagi mereka. Para utusan Kami telah menyampaikan apa yang telah Kami perintahkan. Kamilah yang akan memperhitungkan mereka. Setelah penyampaian itu, tidak ada lagi tugas bagi para rasul.

### §5.8 Asbab nuzul (D-22151; P2092)

**0 kandidat.** Tiga hit pola asbab, semuanya bukan sebab turun ayat: 'sebab' dalam Jalalayn 16:32 — "disebabkan apa yang telah kalian kerjakan" (kutipan ayat itu sendiri); 'sebab' dalam Tahlili 16:35 — "Oleh sebab itu, seandainya ada orang yang tidak mau mendengarkan ajakan rasul…" (kata penghubung, bukan sebab nuzul); 'diturunkan' dalam Tahlili 16:35 — "wahyu yang telah diturunkan kepada Nabi Muhammad saw" (pernyataan umum tentang wahyu, bukan "ayat ini diturunkan karena…"). 'asbab', 'sebab turun', 'turun berkenaan dengan', 'diturunkanlah ayat ini', 'turunnya ayat', 'turunlah ayat', 'ayat ini turun', 'turun ketika' 0× di seluruh surahquran rentang ini. Tidak ada kandidat untuk diputuskan.

### §5.9 Qiraat dan E8 (D-22152, D-22153; P2091)

**Qiraat: 1 ayat, 1 sub-lokus (P2091).** 'qiraat' 0×, 'kiraah' 0×, 'bacaan' 0×, 'membaca' 0×, 'nasakh' 0×, 'menasakh' 0× di seluruh surahquran rentang ini; 'dibaca' 1× — Jalalayn 16:33: "( selain datang kepada mereka ) dapat dibaca ta'tiyahum atau ya'tiyahum ( para malaikat )" — varian bacaan kata *taʾtiyahumu* (16:33:5 *tatiyahumu*, ʾ-t-y): prefiks tāʾ vs yāʾ. Dicatat sebagai sub-lokus qiraat **DRAF** (qiraat non-Hafs seluruhnya DRAF, tanpa tabel varian dan tanpa nama qari dari ingatan). Apakah cukup dicatat — lihat P2091.

**E8 tetap TERBUKA (D-22153):** 'malaikat' muncul di rentang ini (Tahlili 16:32 7× dan 16:33 1×; Jalalayn 16:32 2× dan 16:33 1×; Mokhtasar 16:32 2× dan 16:33 1×; Wajiz 16:32 2× dan 16:33 1×; 16:31, 16:34, 16:35 0×) — tetapi semuanya tentang malaikat yang mewafatkan orang bertakwa / datang membawa azab, **bukan** ujaran malaikat QS 3:47 (D-3105). 'Jibril' 0× di seluruh surahquran rentang ini. Tidak ada bukti baru untuk E8. (E8 = "Ujaran malaikat 3:47 tanpa tutup (D-3105) — TAHAN DRAF" per standar-korpus.md:1075.)

## §6 Temuan

| # | Temuan | Dampak |
|---|---|---|
| T1 | Saheeh 16:31 berakhir "righteous -" (tanda hubung menggantung, data QC mentah) | Anomali data — dilaporkan, bukan kesalahan lab |
| T2 | Bimas web-api 403 (34 byte) — ketiga endpoint gagal; Bimas situs attempt 200 4.999 byte = shell SPA Angular tanpa data ayat (identik ketiga URL; sama dengan QS 14/15) | Bimas TIDAK dapat digunakan untuk rentang ini; D-22129 |
| T3 | Bayna 404 (5.419 byte) | Bayna TIDAK dapat digunakan untuk rentang ini; D-22131 |
| T4 | D-5839/D-6039 HIDUP — 6 lokus U+0621 pecah bila normalisasi satu arah U+0621→U+0654: 16:31:11 *yashāūna*, 16:34:10 *yastahziūna*, 16:35:5 *shāa*, 16:35:12 *shayin*, 16:35:15 *ābāunā*, 16:35:21 *shayin* (P2094) | AQC wajib normalisasi per-lokus; D-22137 |
| T5 | 16:34 strict QC 1/5 (satu-satunya ayat yang lolos QC ketat) — 5/5 setelah strip tatweel | Tatweel 1× di 16:34:2 *sayyiātu* (Tanzil + AQC) |
| T6 | End-marker R33 vs pra-2019 berbeda di 16:32 (R33 `."` vs pra `".`) dan 16:33 (R33 `.` vs pra `,`) | Diflasi Kemenag 2019 terdokumentasi; D-22127 |
| T7 | Qurano 16:34 identik Wajiz (rasio 1,0000) — satu-satunya ayat identik di rentang ini; Qurano/Wajiz 0,9744–1,0000 | Konfirmasi Qurano = Wajiz; D-22149 |
| T8 | Jalalayn 16:33 "dapat dibaca taʾtiyahum atau yaʾtiyahum" — varian bacaan *tatiyahumu* (tāʾ vs yāʾ) | Sub-lokus qiraat DRAF (1); P2091 **DIPUTUSKAN pengguna 2026-12-10 (R-QS16-08).** |
| T9 | Tahlili 16:35 menjelaskan 4 istilah: baḥīrah, sāʾibah, waṣīlah, ḥām | Catatan istilah; konsisten dengan Jalalayn 16:35 (baḥīrah, sāʾibah) |
| T10 | Shihab 16:33 dibuka dua kalimat transisi tentang balasan orang bertakwa (materi 16:31–32), rasio 2,92 — rasio Shihab/R33 tertinggi di rentang ini | Transisi, bukan bleed (P2094) |
| T11 | Rujukan Tahlili: 4 bernomor unik (Fuṣṣilat/41:30; aṣ-Ṣaffāt/37:21; al-Anbiyāʾ/21:25; al-ʿAnkabūt/29:69) + hadis Muhammad bin Kaʿab al-Quraẓī (Ibnu Jarīr aṭ-Ṭabarī dan al-Baihaqī) di 16:32 | D-22155 |
| T12 | Paralelisme D-1503 tidak berubah: 98/773 strip, 97/772 keep; paralel terkuat 16:35↔6:148, 16:31↔13:23/35:33, 16:32↔16:28 | D-22154 **DIPUTUSKAN pengguna 2026-12-10 (R-QS16-14).** |
| T13 | 16:31:14, 16:33:18, 16:35:6 *l-lahu* DRAF (A1) + 16:33:15, 16:35:26 *qablihim* DRAF-bentuk (D-7320 butir 5) — 5 lokus DRAF | D-22141 |

## §7 Qurano (D-22149; P2093)

**Slug `16-an-nahl` terverifikasi — 200 untuk kelima ayat** (fetch pertama untuk semua ayat; slug sama seperti yang digunakan pekerja paralel QS 16 lain, 200). Qurano = Tafsir Ringkas Kemenag (Wajiz); judul "An-Nahl Ayat 31–35" benar; label "Tafsir Ringkas" 1× tiap ayat. **Tidak ada BLEED** — tautan ayat-30/32 dan seterusnya hanya navigasi prev/next.

| Ayat | Qurano (kar/kata) | Wajiz (kar/kata) | Rasio Qurano/Wajiz |
|---|---|---|---|
| 16:31 | 279/39 | 279/39 | 0,9744 |
| 16:32 | 409/62 | 404/57 | 0,8739 |
| 16:33 | 789/109 | 786/106 | 0,9581 |
| 16:34 | 227/33 | 227/33 | 1,0000 — IDENTIK |
| 16:35 | 731/110 | 726/104 | 0,9159 |

Perbedaan Qurano vs Wajiz seluruhnya tipografis (P2093): 16:31 `'Adn` vs `‘Adn` (apostrof lurus vs kurung); 16:32 `" Sala mun 'alaikum;` (spasi disisipkan) vs `"Salamun 'alaikum;`; 16:33 `"J ika` vs `"Jika`; 16:35 `mencaricari` vs `mencari-cari`, `kehendak- Nya` vs `kehendak-Nya`.

## §8 Paralelisme (D-22154)

**D-1503 TIDAK BERUBAH: strip 98/773, keep 97/772** (sama persis dengan resmi R-QS14-07). Kelima ayat masing-masing ukuran grup 1 (tidak ada paralel utuh satu ayat). Frasa unik: 2-kata 6+5+2+0+7 = 20; 3-kata 8+8+6+0+14 = 36; total 56. Maksimal 4+ = tiap ayat itu sendiri.

Paralel terkuat (frasa ≥3 kata):
- **16:31 ↔ 13:23, 35:33** — *ʿadnin yadkhulūnahā*; *tajrī min taḥtihim* (13:23); *wa lahum fīhā mā yashāūna* (35:33).
- **16:32 ↔ 16:28** — *alladhīna tatawaffāhumu l-malāikatu* (16:28 paralel terdekat; 16:28 berlawanan: *ẓālimī anfusihim*).
- **16:33 ↔ 16:35** — *kadhālika faʿala alladhīna*.
- **16:35 ↔ 6:148** — paralel ekstensif: *ashrakū law shāa*, *walā ābāunā walā*, *ḥarramnā min dūnihi min shayin*, *kadhālika faʿala alladhīna min qablihim*.
- **16:34 ↔ 39:51, 45:33** — *fa-aṣābahum sayyiātu mā ʿamilū*; *wa ḥāqa bihim mā kānū bihi yastahziūna*.

## §9 Penutup

### §9.1 Rekap verifikasi (D-22158)

| # | Verifikasi | Hasil |
|---|---|---|
| D-22121 | Tanzil SHA-256 | MATCH `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` |
| D-22122 | NTOK per ayat (Tanzil) | 15 + 12 + 22 + 10 + 32 = 91 ✓ |
| D-22123 | Waqf per ayat | 31: ۖ,ۚ (2); 32: ۙ (1); 33: ۚ,ۚ (2); 34: — (0); 35: ۚ,ۚ (2) = 7 ✓ |
| D-22124 | Batas QS 16 (baseline) | 1.967 raw − 4 basmalah − 119 mark = 1.844 ✓ |
| D-22125 | QC+AQC batas mushaf | 5/5 sepakat: hlm 270 (31–34) → 271 (35); ruku 227 → 228 (35); hizb 27; rubʿ 108; Juz 14 |
| D-22126 | Terjemahan Saheeh | 956 kar total (163/146/220/111/316); sup 0 |
| D-22127 | Terjemahan Kemenag 2019 vs pra-2019 | R33 clean 1.162 kar; pra 1.220 kar; rasio 0,7579–0,8946; end-marker beda 16:32, 16:33 |
| D-22128 | Bimas attempt | 200 SPA shell (4.999 byte, md5 `1caa43f0912bba57f94bc772dec7c13a`) — tanpa data ayat |
| D-22129 | Bimas web-api | 403 (34 byte) — TIDAK dapat digunakan |
| D-22130 | Bayna | 404 (5.419 byte, md5 `7aa9e05955f6b5236522fab274358aab`) — TIDAK dapat digunakan |
| D-22131 | Qurano | Slug `16-an-nahl` 200 kelima ayat; judul benar; tanpa BLEED |
| D-22132 | QAC fetch | 91/91, bad=[] |
| D-22133 | Parse QAC | 91 baris; waqf kumulatif s.d. 15:99 = 2.403 ✓; baseline QS 16 = 1.844 ✓ |
| D-22134 | Translit | 18 skrip-vs-QAC diffs (terdaftar §3.1) |
| D-22135 | AQC | U+06ED 0/0; U+06E2 3/0; U+06E6 3/3; tatweel 1/1; U+0621 6/6; U+0654 1/1; residu 0 |
| D-22136 | AQC strip | Strip-06ED 3/5; strip-06ED+06E2 5/5; normBOTH 5/5 |
| D-22137 | D-5839/D-6039 | HIDUP — 6 lokus U+0621 pecah bila normalisasi satu arah |
| D-22138 | Morfologi ringkasan | 54 berkonten (48 T / 5 D / 1 nama diri) + 37 fungsi = 91 |
| D-22139 | Akar/lema | Akar berbeda 36; lema berbeda 37; berlema ganda 1 (sh-y-ʾ) |
| D-22140 | Akar baru | **0** (cek ulang sesudah seluruh 26 rentang QS 16 mendarat) |
| D-22141 | Lokus DRAF | 5: 31:14, 33:18, 35:6 *l-lahu* (A1) + 33:15, 35:26 *qablihim* (D-7320 butir 5) |
| D-22142 | Saksi ẓarf | **0** baru; 1594–1603 tidak terpakai (penolakan: 31:6 *taḥtihā*, 33:15/35:26 *qablihim*, 35:10/35:19 *dūnihi*) |
| D-22143 | Lema tanpa preseden QS 3–4 | 4 (*balāgh*, *muttaqī*, *ʾamr*, *ḥāqa*) — semuanya teratestasi QS 5–15; 0 benar-benar baru |
| D-22144 | Keputusan kelas | Diputuskan per lokus (§4.6); terbelah: *walākin* (Q885), *mubīn* (Q888) |
| D-22145 | Hitungan kelas | Berkonten N 22 / V 27 / PN 4 (T1 + D3; ND di luar); fungsi P 17, REL 7, CONJ 5, RES 2, INTG 1, SUB 1, COND 1, NEG 1, PRON 1, REM 1 |
| D-22146 | Hamka | KOSONG (berakhir QS 4) |
| D-22147 | Mishbah | KOSONG (berakhir QS 4 ay. 153); F-334 tetap 95 |
| D-22148 | Panjang tafsir | Tahlili 8.233/1.155; Wajiz 2.422/339; Jalalayn 2.371/361; Mokhtasar 2.271/308; Shihab 2.571/347; Muntakhab 2.577/347 |
| D-22149 | Qurano vs Wajiz | Rasio 0,9744 / 0,8739 / 0,9581 / 1,0000 / 0,9159; 16:34 IDENTIK |
| D-22150 | D-1472 | 5/5 terjemahan-saja DAN 5/5 teks-utuh (baru + D-7237) |
| D-22151 | Asbab | 0 kandidat (3 hit pola, bukan sebab nuzul) |
| D-22152 | Qiraat | 1 sub-lokus: Jalalayn 16:33 *tatiyahumu* tāʾ vs yāʾ — DRAF |
| D-22153 | E8 | Tetap TERBUKA (malaikat di 16:32–33 soal wafat/azab, bukan ujaran 3:47) |
| D-22154 | D-1503 | TIDAK BERUBAH: strip 98/773, keep 97/772 |
| D-22155 | Rujukan Tahlili | 4 bernomor unik + 4 kutipan ﴿﴾, semua terverifikasi vs Tanzil |
| D-22156 | Jebakan adaptasi | (a) NTOK komentar/dict salah di template fetch-qac; (b) NTOK {31:7…} di template paralel ×4; (c) waqf kumulatif s.d. 14:52 → 15:99; (d) 'Ibrahim' → 'An-Nahl'; (e) REF_PAT2 melewatkan ṣ/ṭ; (f) Bimas attempt kini 200 shell SPA, bukan 000 |
| D-22157 | Kasus khusus | Saheeh 16:31 "righteous -" menggantung; Shihab 16:33 dua kalimat transisi 16:31–32; Qurano 16:34 identik Wajiz; 16:34 satu-satunya ayat lolos QC ketat |
| D-22158 | Rekap serah terima | Dossier ini (§1–§9); D/P/Q dalam blok; saksi bebas berikutnya 1594 |

### §9.2 Daftar P (P2087–P2094)

| # | Pertanyaan / keputusan |
|---|---|
| P2087 | Bimas web-api 403 + situs hanya shell SPA — tidak dapat digunakan untuk rentang ini; apakah Bimas tetap dicoba di rentang QS 16 berikutnya atau dinyatakan mati untuk QS 16? (§3.5) |
| P2088 | Hamka KOSONG untuk QS 16 (berakhir QS 4) — kartu kosong, tidak diisi dari tafsir lain. (§5.1) |
| P2089 | Mishbah KOSONG untuk QS 16 (berakhir QS 4 ay. 153); F-334 tetap 95, tidak terukur. (§5.2) |
| P2090 | Shihab/Muntakhab bernada tafsir/parafrasa — rasio Shihab/R33-bersih sampai 2,92 (16:33); lanjutan pola QS 10–15. (§5.7) |
| P2091 | Qiraat 1 sub-lokus (Jalalayn 16:33 *tatiyahumu* tāʾ vs yāʾ) — cukup dicatat sebagai DRAF, atau perlu tindak lanjut? (§5.9) |
| P2092 | Asbab 0 kandidat untuk rentang ini. (§5.8) |
| P2093 | Qurano vs Wajiz berbeda hanya tipografis (apostrof, spasi, hyphenasi) — dicatat, bukan kesalahan lab. (§7) |
| P2094 | D-5839/D-6039 HIDUP (6 lokus U+0621) + Shihab 16:33 dua kalimat transisi materi 16:31–32 — transisi, bukan bleed; konfirmasi koordinator. (§3.4, §5.7) |

### §9.3 Daftar Q (Q885–Q888)

| # | Pertanyaan |
|---|---|
| Q885 | *walākin* 16:33:19 — kelas CONJ (tag pertama QAC; preseden CONJ 8×) atau REM (preseden 11×) atau SUP (1×)? Dipakai CONJ; perlu keputusan pengguna. |
| Q886 | *ābāunā* 16:35:15 — lema *ābāʾ* (mayoritas lab 13×; untuk kata *ābāunā*: *ābāʾ* 2× vs *ab* 1×) atau *ʾab* (9×) atau *ab* (3×)? Dipakai *ābāʾ*; perlu keputusan pengguna. |
| Q887 | *qablihim* 16:33:15, 16:35:26 — tetap DRAF-bentuk bersufiks (D-7320 butir 5; kata *qablihim* 9× DRAF / 0× T) atau dinaikkan mengingat lema *qabl* keseluruhan 49 T / 28 D? Dipakai DRAF-bentuk; perlu keputusan pengguna. |
| Q888 | *mubīn* 16:35:32 — kelas N (QAC N; preseden N 12×) atau ADJ (preseden ADJ 28×)? Dipakai N per QAC; perlu keputusan pengguna. |

### §9.4 Serah terima ke koordinator

- **Token per ayat:** 16:31 = 15; 16:32 = 12; 16:33 = 22; 16:34 = 10; 16:35 = 32; **total 91** (Tanzil, terverifikasi).
- **Akar baru:** **0** — akar berbeda 36, semua teratestasi (cek ulang sesudah seluruh 26 rentang QS 16 mendarat).
- **DRAF:** 5 lokus — 16:31:14, 16:33:18, 16:35:6 *l-lahu* (A1) + 16:33:15, 16:35:26 *qablihim* (D-7320 butir 5).
- **Saksi baru:** **0** — saksi 1594–1603 **tidak terpakai**; saksi bebas berikutnya tetap **1594**. Penolakan: 16:31:6 *taḥtihā* (N, D-8410/D-9068); 16:33:15, 16:35:26 *qablihim* (DRAF-bentuk, D-8410); 16:35:10, 16:35:19 *dūnihi* (R-QS9-02).
- **Waqf:** 7 — ۖ 1, ۚ 5, ۙ 1. Kumulatif lab: 2.403 → **2.410** (REKONSILIASI KOORDINATOR).
- **D-1472 lokal:** 5/5 terjemahan-saja DAN 5/5 teks-utuh (baru + D-7237).
- **Juz/hizb/rubʿ/halaman/rukuk (QC):** Juz 14 seluruh rentang; hizb 27; rubʿ 108; halaman 270 (16:31–34) → 271 (16:35); rukuk 227 (16:31–34) → 228 (16:35). Batas 16:30: hlm 270, ruku 227, hizb 27, rubʿ 108, Juz 14 — tanpa perubahan di 16:31.
- **Bimas:** web-api 403 (34 byte); situs attempt 200 shell SPA Angular 4.999 byte tanpa data ayat — **tidak dapat digunakan**. **Bayna:** 404 (5.419 byte) — **tidak dapat digunakan**.
- **Qurano:** slug `16-an-nahl` 200 kelima ayat; judul benar; **tanpa BLEED**; rasio Qurano/Wajiz 0,9744 / 0,8739 / 0,9581 / **1,0000 (16:34 IDENTIK)** / 0,9159; perbedaan hanya tipografis.
- **D-1503:** **tidak berubah** — strip 98/773, keep 97/772.
- **Duplikat tafsir:** **tidak ada** (pairwise SHA keenam kolom berbeda di kelima ayat).
- **Asbab:** **0 kandidat**.
- **Qiraat:** 1 sub-lokus — Jalalayn 16:33 *tatiyahumu* (tāʾ vs yāʾ), DRAF.
- **E8:** **tetap TERBUKA** (malaikat 16:32–33 soal wafat/azab, bukan ujaran QS 3:47; 'Jibril' 0×).
- **Anomali:** Saheeh 16:31 berakhir "righteous -" (tanda hubung menggantung, data QC); D-5839/D-6039 HIDUP — 6 lokus U+0621 pecah bila normalisasi satu arah (16:31:11, 16:34:10, 16:35:5, 16:35:12, 16:35:15, 16:35:21); Shihab 16:33 dua kalimat transisi materi 16:31–32 (bukan bleed).
- **P/Q:** P2087–P2094 (§9.2); Q885–Q888 (§9.3).
- **D/P/Q dalam blok:** D-22121–D-22158 terpakai (D-22159–D-22180 tidak terpakai); P2087–P2094 (8/8); Q885–Q888 (4/4).
- **Berkas yang dihasilkan** (di `hidden_files/`): `dossier-an-nahl-16-31-35.md` (dossier ini), `morph-table-16-31-35.json`, `morph-rows-16-31-35.json`, `analisis-16-31-35.py/.out`, `analisis-tafsir-16-31-35.py/.out`, `paralel-16-31-35.py/.out`, `d1472-ulang-16-31-35.py/.out/.json`, `fetch-16-31-35-web.py/.out`, `fetch-16-31-35-qac.py/.out`, `parse-qac-16-31-35.py/.out`, `translit-16-31-35.py/.out`, `surahquran-16-31-35-parsed.json` (+ `.mine`), `teks-tafsir-16-31-35.txt`, `qc-16-31-35/`, `qac-16-31-35/`, `aqc-16-{31..35}.json`, `aqc-id-16-{31..35}.json`, `surahquran-16-{31..35}.html`, `qurano-16-{31..35}.html`, `bayna-16-31-35.html`, `bimas-16-31-35-*.json`, `bimas-site-16-31-35.html`, `prompt-crosscheck-gemini-16-31-35.md`, `prompt-crosscheck-openclaw-16-31-35.md`.
- **Catatan untuk koordinator (bukan rentang ini):** pekerja paralel rentang 61–65 menulis berkas bernama `qc-15-*.json` di dalam direktorinya sendiri `qc-16-61-65/` (jebakan sed; berkas QS 15 tidak tertimpa karena berkas QS 15 berada di `qc-15-61-65/`).

### §9.5 Koreksi atas dossier lalu

Tidak ada koreksi atas isi dossier QS 15 yang ditemukan selama pengerjaan rentang ini. Pelajaran yang dicatat (D-22156): (e) pola REF_PAT2 pada skrip analisis-tafsir melewatkan ṣ/ṭ — cek rujukan bernomor harus memakai pola yang mencakup ṣ dan ṭ; (f) Bimas attempt kini mengembalikan 200 shell SPA, bukan 000 — status "200" saja tidak berarti data ayat tersedia; verifikasi isi (ada/tidak ayat) wajib dilakukan.
