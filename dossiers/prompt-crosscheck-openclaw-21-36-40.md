# Prompt Crosscheck OpenClaw — Dossier QS 21 Al-Anbiya' 21:36–40

Tolong verifikasi 10 klaim berikut terhadap sumber primer yang kamu miliki (Tanzil, QAC Leeds, Quran.com, Bimas, dan teks tafsir). **Ini crosscheck perbandingan saja, bukan validasi.** Untuk setiap klaim, jawab: BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI, beserta bukti singkat (kutipan atau angka). Jangan mengarang sumber; bila sumber tidak dapat diakses, katakan terus terang.

**Konteks:** dossier QS 21:36–40 (5 ayat, Juz 17 — ejekan orang kafir terhadap Nabi; manusia bertabiat tergesa-gesa; tantangan kapankah janji itu; seandainya orang kafir mengetahui ketika tidak mampu mengelakkan api neraka dari wajah dan punggung mereka; hari Kiamat datang tiba-tiba dan membuat panik — BUKAN pembuka surah; basmalah ada di 21:1, QS 21 tanpa muqatta'ah) dari lab korpus Al-Qur'an. Teks Arab HANYA dari Tanzil `quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`). Morfologi dari QAC Leeds `wordmorphology.jsp`. Terjemahan Saheeh via Quran.com API v4 (terjemahan 20). Hamka dan Mishbah TIDAK ADA untuk QS 21 di sumber lokal (`hamka02.txt` berakhir di penutup QS 4; `mishbah2.txt` berakhir di tengah AYAT 153 QS 4).

## Klaim

1. **NTOK dan karakter Arab (Tanzil):** 21:36 = 17 token / 154 karakter; 21:37 = 8 / 78; 21:38 = 7 / 59; 21:39 = 16 / 123; 21:40 = 10 / 91. Total 58 token / 505 karakter (baris Tanzil terbelah 17/9/7/16/10 dikurangi token waqf 0/1/0/0/0). SHA-256 per ayat: 21:36 `a31138517b9d1243719124832ef4577d18e97ece3330a8134fe9793a9de27189`; 21:37 `d557ecf09423092cd30c4df5eb12a33629707beb61f968109bf7cbe631b2e301`; 21:38 `2bbfd28a3f34f46b131d25d09f0cda99933ec52a6f651aa081fa14d3d2001ef9`; 21:39 `7d4b63c28ae51f574b3a1cb619caabc4fe7a2409064f3a4685910eaf3ff16226`; 21:40 `a92959b6e3c55e37fceddfcbe867a7ee26f91da5b40faebf3ee8133403f3b3c0`. Baseline QS 21: mentah 1.235 − 4 basmalah − 62 waqf mandiri = 1.169 (ۜ U+06DC 0×, ۘ U+06D8 0×, sajdah ۩ 0× di QS 21).

2. **QAC TIDAK menggabung apa pun; token QAC 58 = NTOK Tanzil 58** (17/8/7/16/10; QC v4 juga sama; indeks QAC = indeks Tanzil tanpa token waqf). Transliterasi memakai bentuk QAC; selisih skrip-vs-QAC total 6 (hifen/apostrof/hamzah semata).

3. **Akar baru: 0; lema benar-benar baru: 3; lokus DRAF 2; 'nama diri' 0; saksi ẓarf baru 0; waqf 1.** Lema baru: *ʿajal* (37:4), *bahata* (40:4), *radd* (40:7). DRAF: 36:12 *ālihatakum* (N ilāh) dan 39:10 *l-nāra* (N nār). Penolakan saksi: *wa-idhā* 36:1, *matā* 38:2, *ḥīna* 39:5, *baghtatan* 40:3. Waqf 1 (ۚ di 37 sesudah kata 4).

4. **Batas mushaf:** halaman 325; rukuk 280; hizb 33; rubʿ 130; juz 17 (QC + AQC sepakat 5/5, tidak ada pergantian). Total 28 akar berbeda / 32 lema; 33 lokus berkonten (31 TERVALIDASI + 2 DRAF); 25 fungsi; 4 akar berlema ganda (r-ʾ-y, k-f-r, dh-k-r, ʿ-j-l).

5. **QC v4 dan AQC:** QC kata murni 5/5; strict 2/5 (tatweel QC 7× di 36:9, 36:15, 36:17, 37:2, 37:6, 38:3, 38:7 vs Tanzil 0×); 5/5 sesudah strip tatweel. AQC strict 3/5 (21:36, 21:38, 21:39); strip-06ED+06E2 5/5; residu pasca-strip 0. AQC totals U+06ED 1 vs 0, U+06E2 1 vs 0, U+0621 3 vs 3, U+0654 0 vs 0. D-5839/D-6039 HIDUP (3 lokus U+0621 kedua sumber sepakat: 36:2, 36:12, 37:6-QAC), DIVERGENSI 0.

6. **Qurano TERUKUR:** slug `21-al-anbiya` 200 kelima ayat 36–40, canonical dan judul "Al-Anbiya' Ayat {v}" benar; kandidat `21-al-anbiyaa`/`21-anbiya`/`21-al-anbiya-` 404 (146 byte) pada uji ayat 36; ringkas = Wajiz dengan rasio difflib kata 0,9223 / 0,9441 / 0,9231 / 0,9670 / 0,9385. Tanpa BLEED. Arab Qurano imla'i, bukan Uthmani.

7. **Paralelisme (D-1503):** strip-rub 98/773, keep-rub 97/772; 21:38 grup 6 ayat utuh (10:48, 21:38, 27:71, 34:29, 36:48, 67:25), ayat lain grup 1. Frasa unik 2-kata 28, 3-kata 35, total 63. Paralel penting: 21:36↔25:41 (*in yattakhidhūnaka illā huzuwan ahādhā*); 21:39 *walā hum yunṣarūna* (6 ayat); 21:40 *tatīhim baghtatan* (3 ayat).

8. **Rujukan dan duplikat:** Tahlili 21:40 mengutip ar-Rūm/30: 43 — Arab terverifikasi terhadap Tanzil, selisih ejaan imla'i. Duplikat: Tahlili 21:38 = 21:39 byte-identik (572 kar); Wajiz/Jalalayn/Mokhtasar tidak ada duplikat.

9. **D-1472 5/5 terjemahan-saja, 4/5 teks utuh** ("( 1 )" 2× di 21:37, catatan kaki âyât kawniyyah; teks utuh 21:37 gagal karena satu apostrof tambahan di Muntakhab). Rasio Shihab/R33-bersih 1,3320 / 5,1154 utuh (2,1987 terjemahan-saja) / 2,8795 / 1,3445 / 1,3315 — bernada tafsir/parafrasa. Shihab total 1.896 kar/272 kata; Muntakhab 1.903 kar/272 kata. Tanpa bleed kolom.

10. **Asbab; qiraat; E8.** Asbab: 1 kandidat (Jalalayn 21:37 "Ayat ini diturunkan sewaktu mereka meminta disegerakan turunnya azab atas mereka" — TAHAN DRAF). Qiraat: 0 sub-lokus. Nasakh: tidak ada. E8 tetap TERBUKA ('malaikat'/'Jibril' 0×).

Jawab dalam Bahasa Indonesia, klaim per klaim, dengan bukti singkat.
