# Prompt Crosscheck OpenClaw — Dossier QS 23 Al-Mu'minun 23:106–110

Tolong verifikasi 10 klaim berikut terhadap sumber primer yang kamu miliki (Tanzil, QAC Leeds, Quran.com, Bimas, dan teks tafsir). **Ini crosscheck perbandingan saja, bukan validasi.** Untuk setiap klaim, jawab: BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI, beserta bukti singkat (kutipan atau angka). Jangan mengarang sumber; bila sumber tidak dapat diakses, katakan terus terang.

**Konteks:** dossier QS 23:106–110 (5 ayat, Juz 18 — pengakuan penghuni neraka; permohonan keluar dari neraka; penolakan Allah "tinggallah dengan hina"; segolongan hamba beriman yang berdoa; ejekan terhadap mereka hingga lupa mengingat Allah — BUKAN pembuka surah; basmalah ada di 23:1, QS 23 tanpa muqatta'ah) dari lab korpus Al-Qur'an. Teks Arab HANYA dari Tanzil `quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`). Morfologi dari QAC Leeds `wordmorphology.jsp`. Terjemahan Saheeh via Quran.com API v4 (terjemahan 20). Hamka dan Mishbah TIDAK ADA untuk QS 23 di sumber lokal (`hamka02.txt` berakhir di penutup QS 4; `mishbah2.txt` berakhir di tengah AYAT 153 QS 4).

## Klaim

1. **NTOK dan karakter Arab (Tanzil):** 23:106 = 8 token / 76 karakter; 23:107 = 7 / 64; 23:108 = 5 / 43; 23:109 = 14 / 126; 23:110 = 8 / 90. Total 42 token / 399 karakter (waqf 0 di rentang ini). SHA-256 per ayat: 23:106 `f9ec71fcc8b478c7907e6cdf3bbdcbd307ff2f90aaeb19f1d779715f942e3e6d`; 23:107 `36874e24d6161b47bc86a9c525472b6521e9c2fc435d62276fd28c852b533f6b`; 23:108 `2fe39919b4a4ece74be520228235e487c8ccf7f7d0314f63182b452bee5da377`; 23:109 `f88c8224808ec940a23edf332c5d4a6eb4f0af4fd5e0b6980bb631272459eb7a`; 23:110 `a0318bffbeb3e39b3f2907023b3e597eaf43b754a7dafaa426389fa7cfde2ce4`. Baseline QS 23: mentah 1.091 − 4 basmalah − 37 tanda mandiri waqf = 1.050 (ۗ/ۜ/ۘ/ۛ 0×, sajdah 0× di QS 23).

2. **QAC TIDAK menggabung apa pun; token QAC 42 = NTOK Tanzil 42** (8/7/5/14/8; QC v4 juga sama; indeks QAC = indeks Tanzil). Transliterasi memakai bentuk QAC; selisih skrip-vs-QAC total 12 (hifen/apostrof/hamzah semata).

3. **Akar baru: 0; lema benar-benar baru: 3; lokus DRAF 0; 'nama diri' 0; saksi ẓarf baru 0; waqf 0.** Lema baru: *shiqwah* (106:5), *khasaʾa* (108:2), *sikhriyy* (110:2), ketiganya berakar lama. Seluruh 30 lokus berkonten TERVALIDASI. Penolakan saksi: *ḥattā* 110:3.

4. **Batas mushaf tetap:** halaman 349, rukuk 300, hizb 35, rubʿ 139, juz 18 kelima ayat (QC + AQC sepakat 5/5). Total 23 akar berbeda / 24 lema; 30 lokus berkonten (30 TERVALIDASI); 12 fungsi; 1 akar berlema ganda (r-ḥ-m).

5. **QC v4 dan AQC:** QC kata murni 5/5; strict 4/5 (tatweel QC 2× di 107:7 dan 108:2 vs Tanzil 1× di 108:2); 5/5 sesudah strip tatweel. AQC strict 3/5 (23:107, 23:108, 23:110); strip-06ED+06E2 5/5; residu pasca-strip 0. AQC totals U+06ED 2 vs 0, U+06E2 0 vs 0, U+0621 1 vs 1, U+0654 1 vs 1. D-5839/D-6039 HIDUP (1 lokus U+0621 kedua sumber sepakat: 109:8 *āmannā*), DIVERGENSI 0.

6. **Qurano TERUKUR:** slug `23-al-mu-minun` 200 kelima ayat 106–110, canonical dan judul "Al-Mu'minun Ayat {v}" benar; kandidat `23-al-muminun`/`23-al-mukminun`/`23-muminun` 404 (146 byte) pada uji ayat 106; ringkas = Wajiz dengan rasio difflib kata 0,9326 / 0,9326 / 0,9315 / 0,9315 / 0,9706. Tanpa BLEED. Arab Qurano imla'i, bukan Uthmani.

7. **Paralelisme (D-1503):** strip-rub 98/773, keep-rub 97/772; kelima ayat grup 1. Frasa unik 2-kata 21, 3-kata 26, total 47. Paralel penting: 23:109 rangkaian doa sejalan 3:16, 7:155, 5:83, dan *khayru l-rāḥimīna* sejalan 23:118; 23:110 semua frasa unik.

8. **Rujukan dan duplikat:** Tahlili mengutip 3 kemunculan rujukan bernomor BENAR (2 unik: 40:11 pada 23:106; 83:29–33 pada blok bersama 23:109=110) — Arab terverifikasi manual terhadap Tanzil, selisih ejaan imla'i. Duplikat keenam kolom tafsir: ADA — Wajiz 106=107 (660 kar) dan 108=109 (548 kar), Tahlili 109=110 (1.695 kar), byte-identik; Jalalayn/Mokhtasar/Shihab/Muntakhab tanpa duplikat.

9. **D-1472 5/5 terjemahan-saja dan 5/5 teks utuh** ("( 1 )" 0× di kelima ayat). Rasio Shihab/R33-bersih 1,8661 / 1,2169 / 1,2277 / 1,8171 / 2,0360 — bernada tafsir/parafrasa. Shihab total 1.079 kar/150 kata; Muntakhab 1.088 kar/150 kata. Tanpa bleed kolom.

10. **Asbab; qiraat; E8.** Asbab: 0 kandidat. Qiraat: 2 sub-lokus DRAF (Jalalayn 23:106 *shiq'watunā* vs *Syaqawatunaa*; Jalalayn 23:110 *Sikhriyyan* vs *Sukhriyyan*, tanpa tabel varian/nama qari). Nasakh: tidak ada. E8 tetap TERBUKA ('malaikat' 1× Jalalayn 23:108, 'Jibril' 0×).

Jawab dalam Bahasa Indonesia, klaim per klaim, dengan bukti singkat.
