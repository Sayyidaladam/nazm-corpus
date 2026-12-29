# Prompt Crosscheck OpenClaw — Dossier QS 25 Al-Furqan 25:36–40

Tolong verifikasi 10 klaim berikut terhadap sumber primer yang kamu miliki (Tanzil, QAC Leeds, Quran.com, Bimas, dan teks tafsir). **Ini crosscheck perbandingan saja, bukan validasi.** Untuk setiap klaim, jawab: BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI, beserta bukti singkat (kutipan atau angka). Jangan mengarang sumber; bila sumber tidak dapat diakses, katakan terus terang.

**Konteks:** dossier QS 25:36–40 (5 ayat, Juz 19 — Musa dan Harun diutus kepada kaum pendusta lalu dibinasakan; kaum Nuh ditenggelamkan; ‘Ad, Samud, penduduk Rass dan banyak generasi; masing-masing diberi perumpamaan dan dihancurkan; negeri yang dihujani hujan buruk dilalui tanpa mengharapkan kebangkitan — BUKAN pembuka surah; basmalah ada di 25:1, QS 25 tanpa muqatta'ah; batas Juz 18/19 di 25:21) dari lab korpus Al-Qur'an. Teks Arab HANYA dari Tanzil `quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`). Morfologi dari QAC Leeds `wordmorphology.jsp`. Terjemahan Saheeh via Quran.com API v4 (terjemahan 20). Hamka dan Mishbah TIDAK ADA untuk QS 25 di sumber lokal (`hamka02.txt` berakhir di penutup QS 4; `mishbah2.txt` berakhir di tengah AYAT 153 QS 4).

## Klaim

1. **NTOK dan karakter Arab (Tanzil):** 25:36 = 9 token / 99 karakter; 25:37 = 13 / 142; 25:38 = 8 / 77; 25:39 = 7 / 69; 25:40 = 16 / 145. Total 53 token / 532 karakter (baris Tanzil terbelah 9/14/8/8/18 dikurangi token waqf 0/1/0/1/2). SHA-256 per ayat: 25:36 `7ff08b396b8fa9e0bbc1a4d1f04f8a20fc88c2b6ef37afd89eb97c211dfb0062`; 25:37 `6cbe61e99dfeb4d9445d32f307476ef692afc869ff3d5aab06ada01c79edc95a`; 25:38 `589d51c7bee6478a7ea3a093ced0612e6a3766782dd7137cf26fd82e12c3c4f6`; 25:39 `9d29bb8c13c5859af77eab0653c89407c985cc2ec37063776b90103140e93d38`; 25:40 `84f9231b801efbaacef30e2ccb16d13593dcd4206a175fd9e65beab9c6d0d017`. Baseline QS 25: mentah 933 − 4 basmalah − 36 tanda mandiri (waqf U+06DA 16, U+06D6 8, U+06D7 8, U+06D9 1, U+06DE 2 = 35 + sajdah U+06E9 1 di 25:60) = 893 (U+06DC/U+06D8/U+06DB 0× di QS 25).

2. **QAC TIDAK menggabung apa pun; token QAC 53 = NTOK Tanzil 53** (9/13/8/7/16; QC v4 juga sama; indeks QAC = indeks Tanzil tanpa token waqf). Transliterasi memakai bentuk QAC; selisih skrip-vs-QAC total 10 (hifen/apostrof/hamzah/penggandaan syaddah semata).

3. **Akar baru: 1 (r-s-s, 38:4); lema benar-benar baru: 1 (*rass*); lokus DRAF 1; 'nama diri' 2; saksi ẓarf baru 1; waqf 4.** Kandidat *nushūr* gugur order-aware karena sudah di 25:3:22. DRAF: *nās* 37:8. Nama diri: *nūḥin* 37:2, *wathamūdā* 38:2. Saksi: 3531 *bayna* 38:6 LOC; penolakan *lammā* 37:3. Waqf 4 (ۖ2, ۚ2).

4. **Batas mushaf tidak berubah:** halaman 363, rukuk 313, hizb 37, rubʿ 145, juz 19 tetap (QC + AQC sepakat 5/5). Total 32 akar berbeda / 35 lema; 42 lokus berkonten (39 TERVALIDASI + 1 DRAF + 2 nama diri); 11 fungsi; 3 akar berlema ganda (d-m-r, t-b-r, m-ṭ-r).

5. **QC v4 dan AQC:** QC kata murni 5/5; strict 1/5 (tatweel QC 8× vs Tanzil 1×); 5/5 sesudah strip tatweel. AQC strict 0/5; strip-06ED+06E2 5/5; residu pasca-strip 0 lokus. AQC totals U+06ED 9 vs 0, U+06E2 2 vs 1, U+0621 2 vs 2, U+0654 1 vs 1. D-5839/D-6039 HIDUP 2 (37:9, 40:8), DIVERGENSI 0.

6. **Qurano TERUKUR:** slug `25-al-furqan` 200 kelima ayat 36–40, canonical dan judul "Al-Furqan Ayat {v}" benar; kandidat `25-al-furqaan`/`25-furqan`/`25-al-furqon` 404 (548 byte) pada uji ayat 36; ringkas = Wajiz dengan rasio difflib kata 0,8092 / 0,9739 / 0,9538 / 1,0000 / 0,9333. Tanpa BLEED navigasi. Arab Qurano imla'i, bukan Uthmani.

7. **Paralelisme (D-1503):** strip-rub 98/773, keep-rub 97/772; kelima ayat grup 1. Frasa unik 2-kata 34, 3-kata 39, total 73. Paralel penting: 25:38 *wa-aṣḥāba l-rasi* (50:12); 25:40 *kānū lā yarjūna* (78:27); 25:39 tanpa tautan 2–3 kata ke ayat lain.

8. **Rujukan dan duplikat:** Tahlili mengutip 2 rujukan unik (47:10, 69:11-12). Duplikat keenam kolom tafsir dalam rentang: TIDAK ADA (hash kelima ayat berbeda semua per kolom).

9. **D-1472 5/5 terjemahan-saja dan 5/5 teks utuh** ("( 1 )" 2× di 25:38 sebagai penanda + catatan kaki al-Rass sesudah 271 kar terjemahan, 0× di empat ayat lain). Rasio Shihab/R33-bersih 1,7073 / 1,7399 / 8,1597 / 2,7944 / 2,4318 — bernada tafsir/parafrasa. Shihab total 2.473 kar/342 kata; Muntakhab 2.478 kar/342 kata. Tanpa bleed kolom.

10. **Asbab; qiraat; E8.** Asbab: 0 kandidat (pola wajib brief semuanya 0 hit). Qiraat: 0 sub-lokus. Nasakh: tidak ada. E8 tetap TERBUKA ('malaikat' 0×, 'Jibril' 0×).

Jawab dalam Bahasa Indonesia, klaim per klaim, dengan bukti singkat.
