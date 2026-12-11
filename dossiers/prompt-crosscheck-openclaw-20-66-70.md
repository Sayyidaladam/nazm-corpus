# Prompt Crosscheck OpenClaw — Dossier QS 20 Ṭāhā 20:66–70

Tolong verifikasi 10 klaim berikut terhadap sumber primer yang kamu miliki (Tanzil, QAC Leeds, Quran.com, Bimas, dan teks tafsir). **Ini crosscheck perbandingan saja, bukan validasi.** Untuk setiap klaim, jawab: BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI, beserta bukti singkat (kutipan atau angka). Jangan mengarang sumber; bila sumber tidak dapat diakses, katakan terus terang.

**Konteks:** dossier QS 20:66–70 (5 ayat, Juz 16, Surah Ṭāhā) dari lab korpus Al-Qur'an. Teks Arab HANYA dari Tanzil `quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`). **QS 20 mempunyai 135 ayat — 20:66–70 BUKAN penutup surah; basmalah dan muqatta'ah Ṭā-Hā ada di 20:1 (di luar rentang ini); seluruh QS 20 Juz 16 (Juz 16 berakhir tepat 20:135).** Morfologi dari QAC Leeds `wordmorphology.jsp`. Terjemahan Saheeh via Quran.com API v4 (terjemahan 20). Hamka dan Mishbah TIDAK ADA untuk QS 20 di sumber lokal (`hamka02.txt` berakhir di penutup QS 4; `mishbah2.txt` berakhir di tengah AYAT 153 QS 4). Bimas GAGAL di rentang ini (web-api 403; situs mengembalikan 200 berupa kerangka SPA HTML tanpa data ayat); Bayna.co MATI (404). Baseline QS 20 koordinator: mentah 1.395 kata − 4 basmalah − 56 tanda waqf mandiri = 1.335 token harapan; di rentang ini QAC = Tanzil 47/47 (0 selisih).

## Klaim

1. **NTOK dan karakter Arab (Tanzil):** 20:66 = 12 token / 108 karakter (13 split − 1 waqf standalone ۖ sesudah kata 3); 20:67 = 5 token / 41 karakter (5 split − 0); 20:68 = 6 token / 44 karakter (6 split − 0); 20:69 = 16 token / 128 karakter (18 split − 2 waqf standalone ۖ sesudah kata 7 dan 11); 20:70 = 8 token / 78 karakter (8 split − 0); total rentang 47 token / 399 karakter. SHA-256 ayat: 20:66 `9eefe90cf8283d2f954535ae2be3886e0c4292c17dd4295a39c9c955e1176ebb`; 20:67 `161fb08933280f6e863228d468bf7dbb2ccfa8767878c2279bbd7fd413cfaf85`; 20:68 `d70e75d64efb442dc31dd82fbcc5793cfe32729aae5488ed6c7f6b15a61744a3`; 20:69 `140698bd90f9017511eff054f16d980ab9054d95bacb3790d7c0a768f5543bc5`; 20:70 `4b432279df010aec9133d7841a14220b1e959a21cf49f2edcebe09b23f0306cd`.

2. **Akar baru: 0; lema baru: 1.** Kandidat 0-hit pola eksak `| w-j-s |` atas 2.021 berkas .md hidden_files (kecuali `dossier-taha-20-*.md`) gugur karena lokus pertama JSON 11:70:8 (lema *awjasa*). Lema benar-benar baru vs QS 3–19 + QS 20 paralel: 1 — *khayyala* (66:7 *yukhayyalu*, satu-satunya kemunculan); kandidat skrip *ḥabl* gugur karena lema sudah ada di 3:103:2. Total 21 akar berbeda / 23 lema di rentang ini; 30 lokus berkonten (30 TERVALIDASI + 0 DRAF) + 14 fungsi + 3 nama-diri = 47; 2 akar berlema ganda (s-ḥ-r, kh-w-f).

3. **Lokus DRAF 0; saksi ẓarf baru 1; waqf 3.** Saksi ẓarf baru: 1 — saksi 2560 = 69:15 *ḥaythu* (LOC, lema *ḥaythu*, akar ḥ-y-th TERVALIDASI; preseden saksi *ḥaythu* 134, 243, 364); 2561–2569 tidak terpakai. Tidak ada *bayn*/*ʿinda*/*dūn*/*taḥt*/*ladun*/*yawm*/*abadan*/*bukratan*/*ʿashiyyan*. Waqf rentang ini = 3 (ۖ 3 sesudah 66:3, 69:7, 69:11; ۚ 0, ۗ 0, ۞ 0, ۜ 0, ۙ 0, ۘ 0); U+06DC 0×; U+06D8 0×; sajdah ۩ 0×.

4. **Batas mushaf:** 20:66–70 halaman 316, rukuk 272, hizb 32, rubʿ 126, juz 16 (kelimanya; QC + AQC sepakat 5/5). Verifikasi Juz 16 live: API Quran.com `verses/by_key/20:70` → `juz_number`=16.

5. **QC v4 dan AQC:** QC v4 kata murni COCOK 5/5 (12/5/6/16/8 = NTOK); strict 3/5 (20:66, 20:67, 20:68); 5/5 sesudah strip tatweel; tatweel QC total 2 vs Tanzil 0 (QC menambah tatweel sebelum dagger-alif di 69:11, 70:7). AQC menambah U+06ED ×2 dan U+06E2 ×1; tatweel 0 vs 0; U+0621 1 vs 1; U+0654 0 vs 0; mentah AQC == Tanzil 2/5 (20:66, 20:68); strip-06ED+06E2 5/5; normBOTH 5/5. **Residu pasca-strip: tidak ada. D-5839/D-6039 HIDUP di 1 lokus** (70:5 *āmannā* — kedua sumber sepakat U+0621); **DIVERGENSI: 0 lokus**.

6. **Qurano TERUKUR dengan slug benar 20-ta-ha:** percobaan pertama slug `20-taha` HTTP 404 untuk ayat 66–70 (548 byte); slug `20-ta-ha` HTTP 200 kelima ayat (judul "Taha Ayat 66/67/68/69/70 - Bahasa Indonesia"). Ringkas Kemenag vs Wajiz rasio difflib kata: 20:66 = 1,0000 (266/266 kar), 20:67 = 1,0000 (63/63), 20:68 = 1,0000 (165/165), 20:69 = 0,9189 (342/339), 20:70 = 0,9720 (344/343). Selisih spasi sebelum koma/tanda kutip semata, ditambah Wajiz surahquran 20:69 "dating" vs Qurano "datang". Tanpa BLEED. Arab Qurano imla'i (R-QS18-14).

7. **Paralelisme (D-1503):** strip-rub 98 grup / 773 pasangan; keep-rub 97 / 772 — tidak berubah (R-QS14-07). Ayat 20:66–70 masing-masing ukuran grup 1. *ḥibāluhum waʿiṣiyyuhum* (20:66 ↔ 26:44, 2 ayat); *fī nafsihi* (20:67 ↔ 12:77, 2 ayat); *takhaf innaka* (20:68 ↔ 28:31, 2 ayat); *mā ṣanaʿū* (20:69 ↔ 11:16, 2 ayat); *fa-ul'qiya l-saḥaratu* (20:70 ↔ 26:46, 2 ayat). Frasa unik 2-kata = 28; 3-kata = 36; total 64.

8. **Rujukan Tahlili: 2 kemunculan, 2 unik, 2/2 BENAR vs Tanzil.** ( al-A‘rāf/7: 116 ) di 20:67; ( Yūnus/10: 17 ) di 20:69. REF_PAT2 uji sintetis 11/11; REF_PAT 9/9; REF_PAT3 8/8.

9. **D-1472 5/5 (terjemahan-saja maupun teks utuh); duplikat tafsir TIDAK ADA.** 20:66: 203/204; 20:67: 164/165; 20:68: 163/165; 20:69: 286/289; 20:70: 376/378 (tanpa catatan kaki; "( 1 )" 0×). Shihab total 1.192 kar / 168 kata; Muntakhab 1.201 / 168. Rasio Shihab/R33: 1,1600/4,4324/2,2958/1,3364/3,4495. **Duplikat: TIDAK ADA — 30/30 sel unik.**

10. **Asbab; qiraat; E8.** **Asbab: TIDAK ADA kandidat** (P2875, Q1279): 'sebab' 3 kemunculan generik kausal; pola wajib 'turunlah firman', 'jibril turun dengan membawa ayat-ayat', 'kemudian allah menurunkan ayat ini' semuanya 0×. **Qiraat: TIDAK ADA catatan** (P2876, Q1280): 'qiraat'/'dibaca'/'kiraah'/'bacaan'/'membaca' semuanya 0×. **Nasakh: TIDAK ADA. E8 tetap TERBUKA** (malaikat 0×, Jibril 0×).

Jawab dalam Bahasa Indonesia, klaim per klaim, dengan bukti singkat.
