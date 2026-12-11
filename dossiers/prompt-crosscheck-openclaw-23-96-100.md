# Prompt Crosscheck OpenClaw — Dossier QS 23 Al-Mu'minun 23:96–100

Tolong verifikasi 10 klaim berikut terhadap sumber primer yang kamu miliki (Tanzil, QAC Leeds, Quran.com, Bimas, dan teks tafsir). **Ini crosscheck perbandingan saja, bukan validasi.** Untuk setiap klaim, jawab: BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI, beserta bukti singkat (kutipan atau angka). Jangan mengarang sumber; bila sumber tidak dapat diakses, katakan terus terang.

**Konteks:** dossier QS 23:96–100 (5 ayat, Juz 18 — menolak keburukan dengan yang lebih baik; berlindung dari bisikan setan dan kehadiran mereka; penyesalan orang kafir saat maut, permintaan kembali ditolak, barzakh sampai hari dibangkitkan — BUKAN pembuka surah; basmalah ada di 23:1, QS 23 tanpa muqatta'ah) dari lab korpus Al-Qur'an. Teks Arab HANYA dari Tanzil `quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`). Morfologi dari QAC Leeds `wordmorphology.jsp`. Terjemahan Saheeh via Quran.com API v4 (terjemahan 20). Hamka dan Mishbah TIDAK ADA untuk QS 23 di sumber lokal (`hamka02.txt` berakhir di penutup QS 4; `mishbah2.txt` berakhir di tengah AYAT 153 QS 4).

## Klaim

1. **NTOK dan karakter Arab (Tanzil):** 23:96 = 9 token / 78 karakter; 23:97 = 7 / 54; 23:98 = 5 / 36; 23:99 = 8 / 65; 23:100 = 16 / 145. Total 45 token / 378 karakter (baris Tanzil terbelah 10/7/5/8/19 dikurangi token waqf 1/0/0/0/3). SHA-256 per ayat: 23:96 `c9784788951d6de170ac6f8dc4b634f14a26b94bddf79bfa039143e52ca4bfe4`; 23:97 `a2149cf7e462e9b099b817adc5b435f95c036bee9ebd5acf5e93a7022ff0c69b`; 23:98 `a16332009b011c67e8b6d8e1ce8cff9737223ff5427a0bd7150ff6a2b9c94782`; 23:99 `ff0eca04a7d70fd5d8cb382aea037c52da07d4f2fbba657aea4f902313838b7e`; 23:100 `a35d120ecff472b503733ddee769cc436834e2115d438fbd26659c287f9da179`. Baseline QS 23: mentah 1.091 − 4 basmalah − 37 tanda mandiri (semuanya waqf) = 1.050 (ۗ U+06D7 0×, ۜ U+06DC 0×, ۘ U+06D8 0×, ۛ U+06DB 0×, sajdah ۩ 0× di QS 23).

2. **QAC TIDAK menggabung apa pun; token QAC 45 = NTOK Tanzil 45** (9/7/5/8/16; QC v4 juga sama; indeks QAC = indeks Tanzil tanpa token waqf). Transliterasi memakai bentuk QAC; selisih skrip-vs-QAC total 8 (hifen/apostrof/hamzah semata).

3. **Akar baru: 1; lema benar-benar baru: 2; lokus DRAF 1; 'nama diri' 0; saksi ẓarf baru 0; waqf 4.** Akar baru: h-m-z (97:6). Lema baru: *hamzah* (97:6), *barzakh* (100:13, N tanpa akar QAC, TERVALIDASI). DRAF: *shayṭān* PN ×1 (97:7). Penolakan saksi: *idhā* 99:2, *warāihim* 100:12 (N spasial), *yawmi* 100:15. Waqf 4 (ۚ3, ۖ1).

4. **Batas mushaf tetap:** halaman 348, rukuk 300, hizb 35, rubʿ 139, juz 18 kelima ayat (QC + AQC sepakat 5/5). Total 22 akar berbeda / 24 lema; 28 lokus berkonten (27 TERVALIDASI + 1 DRAF); 17 fungsi; 1 akar berlema ganda (q-w-l).

5. **QC v4 dan AQC:** QC kata murni 5/5; strict 3/5 (tatweel QC 2× di 97:7, 100:3 vs Tanzil 0×); 5/5 sesudah strip tatweel. AQC strict 4/5 (23:96–99); strip-06ED+06E2 5/5; residu pasca-strip 0. AQC totals U+06ED 1 vs 0, U+06E2 0 vs 0, U+0621 1 vs 1, U+0654 0 vs 0. D-5839/D-6039 HIDUP (1 lokus U+0621 kedua sumber sepakat: 99:3-QAC *jāa*), DIVERGENSI 0.

6. **Qurano TERUKUR:** slug `23-al-mu-minun` 200 kelima ayat 96–100, canonical dan judul "Al-Mu'minun Ayat {v}" benar; kandidat `23-al-muminun`/`23-al-mukminun`/`23-muminun` 404 (548 byte) pada uji ayat 96; ringkas = Wajiz dengan rasio difflib kata 1,0000 / 0,9032 / 0,9032 / 0,9854 / 0,9756. Tanpa BLEED. Arab Qurano imla'i, bukan Uthmani.

7. **Paralelisme (D-1503):** strip-rub 98/773, keep-rub 97/772; kelima ayat grup 1. Frasa unik 2-kata 23, 3-kata 29, total 52. Paralel penting: 23:96 *id'faʿ bi-allatī hiya aḥsanu* (41:34); 23:99 *aḥadahumu l-mawtu qāla* (4:18); 23:100 *ilā yawmi yub'ʿathūna* (7:14, 15:36, 37:144, 38:79).

8. **Rujukan dan duplikat:** Tahlili mengutip 3 rujukan bernomor BENAR (41:34; 4:17–18; 6:27–28) — Arab terverifikasi manual terhadap Tanzil, selisih ejaan imla'i. Duplikat tafsir ADA: Tahlili 97=98 dan 99=100 byte-identik; Wajiz 97=98 byte-identik (99 vs 100 beda titik akhir); Jalalayn/Mokhtasar/Shihab/Muntakhab tanpa duplikat.

9. **D-1472 5/5 terjemahan-saja dan 5/5 teks utuh** ("( 1 )" 0× di kelima ayat). Rasio Shihab/R33-bersih 2,2160 / 1,7882 / 1,6471 / 1,3168 / 2,3618 — bernada tafsir/parafrasa. Shihab total 1.251 kar/168 kata; Muntakhab 1.257 kar/168 kata. Tanpa bleed kolom.

10. **Asbab; qiraat; E8.** Asbab: 1 kandidat TAHAN DRAF (Jalalayn 23:96 "Ayat ini diturunkan sebelum ada perintah untuk berperang", nasakh-implisit). Qiraat: 0 sub-lokus ('qiraat'/'dibaca'/'bacaan' 0×; 'membaca' 2× generik). Nasakh eksplisit: tidak ada. E8 tetap TERBUKA ('malaikat' 0×, 'Jibril' 0×).

Jawab dalam Bahasa Indonesia, klaim per klaim, dengan bukti singkat.
