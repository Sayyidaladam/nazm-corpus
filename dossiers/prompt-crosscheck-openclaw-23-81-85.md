# Prompt Crosscheck OpenClaw — Dossier QS 23 Al-Mu'minun 23:81–85

Tolong verifikasi 10 klaim berikut terhadap sumber primer yang kamu miliki (Tanzil, QAC Leeds, Quran.com, Bimas, dan teks tafsir). **Ini crosscheck perbandingan saja, bukan validasi.** Untuk setiap klaim, jawab: BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI, beserta bukti singkat (kutipan atau angka). Jangan mengarang sumber; bila sumber tidak dapat diakses, katakan terus terang.

**Konteks:** dossier QS 23:81–85 (5 ayat, Juz 18 — penolakan kebangkitan dengan meniru perkataan orang terdahulu; apakah kami dibangkitkan sesudah menjadi tanah dan tulang belulang; janji itu dongeng orang terdahulu; milik siapakah bumi dan isinya; mereka menjawab milik Allah — BUKAN pembuka surah; basmalah ada di 23:1, QS 23 tanpa muqatta'ah) dari lab korpus Al-Qur'an. Teks Arab HANYA dari Tanzil `quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`). Morfologi dari QAC Leeds `wordmorphology.jsp`. Terjemahan Saheeh via Quran.com API v4 (terjemahan 20). Hamka dan Mishbah TIDAK ADA untuk QS 23 di sumber lokal (`hamka02.txt` berakhir di penutup QS 4; `mishbah2.txt` berakhir di tengah AYAT 153 QS 4).

## Klaim

1. **NTOK dan karakter Arab (Tanzil):** 23:81 = 6 token / 44 karakter; 23:82 = 8 / 78; 23:83 = 12 / 102; 23:84 = 8 / 59; 23:85 = 5 / 48. Total 39 token / 331 karakter (baris Tanzil terbelah 6/8/12/8/6 dikurangi token waqf 0/0/0/0/1). SHA-256 per ayat: 23:81 `cf267888dd1b8a1311cc9519c68f3fcf6dca563db1a71458d8d6bd38abcc1ee0`; 23:82 `0d1cd22ffce6e21afedd9ef38ab9e7d42bb445cae84c8b13389b7aa8ac609247`; 23:83 `97e69c43b9eb4939bee1c4798959b322d9e59c13b1f83c99597c8ce5e8adb943`; 23:84 `c47c738d66c45bd9029a4604d61a2e53262ab22269e529d2c3bc4ed90f823426`; 23:85 `907ce0607aa5e42f378743dc38769039bf30c42b4dfbe3c44ed44943502f9d05`. Baseline QS 23: mentah 1.091 − 4 basmalah − 37 tanda mandiri (ۚ 19, ۖ 15, ۞ 2, ۙ 1) = 1.050 (ۗ U+06D7 0×, ۜ U+06DC 0×, ۘ U+06D8 0×, ۛ U+06DB 0×, sajdah ۩ 0× di QS 23).

2. **QAC TIDAK menggabung apa pun; token QAC 39 = NTOK Tanzil 39** (6/8/12/8/5; QC v4 juga sama; indeks QAC = indeks Tanzil tanpa token waqf). Transliterasi memakai bentuk QAC; selisih skrip-vs-QAC total 10 (hifen/apostrof/hamzah semata).

3. **Akar baru: 0; lema benar-benar baru: 0; lokus DRAF 3; 'nama diri' 0; saksi ẓarf baru 1; waqf 1.** DRAF: *awwal* ×2 (81:6 N, 83:12 ADJ), Allāh PN ×1 (85:2 *lillahi*). Saksi 3251 = *qablu* 83:7 (N temporal berakar q-b-l TERVALIDASI). Penolakan saksi: *a-idhā* 82:2 (INTG+T fungsi tanpa akar). Waqf 1 (ۚ1 sesudah kata QAC 2 di 23:85).

4. **Batas mushaf tidak berubah:** halaman 347, rukuk 299, hizb 35, rubʿ 139, juz 18 kelima ayat (QC + AQC sepakat 5/5). Total 16 akar berbeda / 16 lema; 23 lokus berkonten (20 TERVALIDASI + 3 DRAF); 16 fungsi; 0 akar berlema ganda.

5. **QC v4 dan AQC:** QC kata murni 5/5; strict 3/5 (tatweel QC 4× di 82:6, 83:5, 83:9, 83:11 vs Tanzil 0×); 5/5 sesudah strip tatweel. AQC strict 4/5 (23:82 False, U+06ED ×1); strip-06ED+06E2 5/5; residu pasca-strip 0. AQC totals U+06ED 1 vs 0, U+06E2 0 vs 0, U+0621 3 vs 3, U+0654 0 vs 0. D-5839/D-6039 HIDUP (3 lokus U+0621 kedua sumber sepakat: 82:2, 82:7, 83:4), DIVERGENSI 0.

6. **Qurano TERUKUR:** slug `23-al-mu-minun` 200 kelima ayat 81–85, canonical dan judul "Al-Mu'minun Ayat {v}" benar; kandidat `23-al-muminun`/`23-al-mukminun`/`23-muminun` 404 (548 byte) pada uji ayat 81; ringkas = Wajiz dengan rasio difflib kata 0,9577 / 0,9577 / 0,9577 / 0,8160 / 0,8160. Tanpa BLEED. Arab Qurano imla'i, bukan Uthmani.

7. **Paralelisme (D-1503):** strip-rub 98/773, keep-rub 97/772; kelima ayat grup 1. Frasa unik 2-kata 8, 3-kata 16, total 24. Paralel penting: 23:82 rangkaian tanah/tulang/kebangkitan (37:16, 37:53, 56:47); 23:83 *illā asāṭīru l-awalīna* (6:25, 8:31, 27:68, 46:17); 23:85 *sayaqūlūna lillahi qul* (23:87, 23:89).

8. **Rujukan dan duplikat:** Tahlili mengutip 4 rujukan bernomor BENAR (23:83 di Tahlili 23:81 dengan kurung tutup hilang di sumber; 79:10–14, 36:78–79, 23:35–38 di Tahlili 23:83) — Arab terverifikasi manual terhadap Tanzil, selisih ejaan imla'i. Duplikat tafsir ADA: Wajiz 81=82=83 (770 kar), Wajiz 84=85 (421 kar), Tahlili 84=85 (849 kar) byte-identik; Jalalayn/Mokhtasar/Shihab/Muntakhab tanpa duplikat.

9. **D-1472 5/5 terjemahan-saja dan 5/5 teks utuh** ("( 1 )" 0× di kelima ayat). Rasio Shihab/R33-bersih 1,2376 / 1,0490 / 1,1460 / 1,7778 / 2,8375 — bernada tafsir/parafrasa. Shihab total 835 kar/115 kata; Muntakhab 845 kar/115 kata. Tanpa bleed kolom.

10. **Asbab; qiraat; E8.** Asbab: 0 kandidat ('sebab' 3× kausal). Qiraat: 1 sub-lokus DRAF (Jalalayn 23:82 dua hamzah tahqiq vs tashil, tanpa tabel varian/nama qari). Nasakh: tidak ada. E8 tetap TERBUKA ('malaikat' 0×, 'Jibril' 0×).

Jawab dalam Bahasa Indonesia, klaim per klaim, dengan bukti singkat.
