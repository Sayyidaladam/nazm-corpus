# Prompt Crosscheck OpenClaw — Dossier QS 22 Al-Hajj 22:36–40

Tolong verifikasi 10 klaim berikut terhadap sumber primer yang kamu miliki (Tanzil, QAC Leeds, Quran.com, Bimas, dan teks tafsir). **Ini crosscheck perbandingan saja, bukan validasi.** Untuk setiap klaim, jawab: BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI, beserta bukti singkat (kutipan atau angka). Jangan mengarang sumber; bila sumber tidak dapat diakses, katakan terus terang.

**Konteks:** dossier QS 22:36–40 (5 ayat, Juz 17 — unta kurban sebagai syiar Allah; daging/darah tidak sampai kepada Allah, ketakwaan yang sampai; Allah membela orang beriman; izin berperang bagi yang dizalimi; pengusiran dari kampung halaman dan penolakan keganasan sebagian manusia dengan sebagian yang lain — BUKAN pembuka surah; basmalah ada di 22:1, QS 22 tanpa muqatta'ah) dari lab korpus Al-Qur'an. Teks Arab HANYA dari Tanzil `quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`). Morfologi dari QAC Leeds `wordmorphology.jsp`. Terjemahan Saheeh via Quran.com API v4 (terjemahan 20). Hamka dan Mishbah TIDAK ADA untuk QS 22 di sumber lokal (`hamka02.txt` berakhir di penutup QS 4; `mishbah2.txt` berakhir di tengah AYAT 153 QS 4).

## Klaim

1. **NTOK dan karakter Arab (Tanzil):** 22:36 = 27 token / 269 karakter; 22:37 = 20 / 189; 22:38 = 13 / 103; 22:39 = 10 / 98; 22:40 = 35 / 316. Total 105 token / 975 karakter (baris Tanzil terbelah 30/22/15/11/38 dikurangi token waqf 3/2/2/1/3). SHA-256 per ayat: 22:36 `129c225922e72297e695335e3d28a5b18f04fec85ca1acb60d8fc87de62ba631`; 22:37 `29e25a1797d8125cd7974281a10fb8691bcf2dbd817ad85040f99730cc106f0d`; 22:38 `f1352ccf461e3e2a60b533390c2a8b9d29fbabad8d7810e30be7d2c49c0a23ed`; 22:39 `ca82693019b5351168cc835e9cab6b4bef695336e45ccbea45817482488788b5`; 22:40 `f6db0c4ac276f85e3f016b54d327a522b1f8d65e67d1d2cff6c01bbb8bab6c71`. Baseline QS 22: mentah 1.355 − 4 basmalah − 77 tanda mandiri (waqf 75 + sajdah 2) = 1.274 (ۜ U+06DC 0×, ۘ U+06D8 0×, ۛ U+06DB 0× di QS 22).

2. **QAC TIDAK menggabung apa pun; token QAC 105 = NTOK Tanzil 105** (27/20/13/10/35; QC v4 juga sama; indeks QAC = indeks Tanzil tanpa token waqf). Transliterasi memakai bentuk QAC; selisih skrip-vs-QAC total 29 (hifen/apostrof/hamzah/penggandaan syaddah semata).

3. **Akar baru: 4; lema benar-benar baru: 10; lokus DRAF 16; 'nama diri' 0; saksi ẓarf baru 0; waqf 11.** Akar baru: w-j-b (36:16), ʿ-r-r (36:22), h-d-m (40:18), ṣ-m-ʿ (40:19). Lema baru: *budn*, *ṣāffah*, *wajaba*, *qāniʿ*, *muʿtarr*, *dāfaʿa*, *dafʿ*, *haddama*, *ṣawmaʿah*, *bīʿah*. DRAF: Allāh PN ×12, *ism* ×2, *nās* ×1, *ṣalāh* ×1. Penolakan saksi: *fa-idhā* 36:15, *kathīran* 40:27. Waqf 11 (ۖ2, ۚ3, ۗ5, ۞1 di awal 22:38).

4. **Batas mushaf berubah:** rubʿ 134→135 pada 22:38; halaman 336→337 dan rukuk 289→290 pada 22:39; hizb 34; juz 17 (QC + AQC sepakat 5/5). Total 51 akar berbeda / 53 lema; 70 lokus berkonten (54 TERVALIDASI + 16 DRAF); 35 fungsi; 2 akar berlema ganda (d-f-ʿ, n-ṣ-r).

5. **QC v4 dan AQC:** QC kata murni 5/5; strict 1/5 (tatweel QC 7× di 36:2, 36:5, 36:24, 37:7, 39:3, 40:4, 40:22 vs Tanzil 0×); 5/5 sesudah strip tatweel. AQC strict 2/5 (22:37, 22:39); strip-06ED+06E2 5/5; residu pasca-strip 0. AQC totals U+06ED 4 vs 0, U+06E2 2 vs 0, U+0621 1 vs 1, U+0654 0 vs 0. D-5839/D-6039 HIDUP (1 lokus U+0621 kedua sumber sepakat: 38:6-QAC), DIVERGENSI 0.

6. **Qurano TERUKUR:** slug `22-al-hajj` 200 kelima ayat 36–40, canonical dan judul "Al-Hajj Ayat {v}" benar; kandidat `22-al-haj`/`22-hajj`/`22-al-hajj-` 404 (548 byte) pada uji ayat 36; ringkas = Wajiz dengan rasio difflib kata 0,9498 / 0,9767 / 1,0000 / 1,0000 / 0,9762. Tanpa BLEED. Arab Qurano imla'i, bukan Uthmani.

7. **Paralelisme (D-1503):** strip-rub 98/773, keep-rub 97/772; kelima ayat grup 1. Frasa unik 2-kata 56, 3-kata 78, total 134. Paralel penting: 22:36 *fakulū min'hā wa-aṭʿimū* (22:28); 22:37 *ʿalā mā hadākum* (2:185); 22:40 *walawlā dafʿu l-lahi l-nāsa baʿḍahum bibaʿḍin* (2:251).

8. **Rujukan dan duplikat:** Tahlili mengutip 10 rujukan bernomor BENAR (58:21, 7:172, 2:174, 2:190, 9:29, 60:1, 14:13, 30:47, 47:7, 37:171–173) — Arab terverifikasi manual terhadap Tanzil, selisih ejaan imla'i. Duplikat keenam kolom tafsir: TIDAK ADA.

9. **D-1472 5/5 terjemahan-saja dan 5/5 teks utuh** ("( 1 )" 2× di 22:39, catatan kaki hukum membela diri). Rasio Shihab/R33-bersih 2,2089 / 2,3482 / 2,2846 / 7,1679 utuh (1,8905 terjemahan-saja) / 1,9788 — bernada tafsir/parafrasa. Shihab total 3.979 kar/539 kata; Muntakhab 3.984 kar/539 kata. Tanpa bleed kolom.

10. **Asbab; qiraat; E8.** Asbab: 3 kandidat TAHAN DRAF (Tahlili 22:37 riwayat Mujahid; Tahlili 22:39 riwayat Ḍaḥḥāk ayat qitāl pertama; Jalalayn 22:39 ayat pertama jihad). Qiraat: 1 sub-lokus DRAF (Jalalayn 22:40 *lahuddimat* tasydid vs takhfif *lahudimat*, tanpa tabel varian/nama qari). Nasakh: tidak ada. E8 tetap TERBUKA ('malaikat' 1× Wajiz 22:39, 'Jibril' 0×).

Jawab dalam Bahasa Indonesia, klaim per klaim, dengan bukti singkat.
