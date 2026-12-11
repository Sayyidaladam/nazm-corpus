# Prompt Crosscheck OpenClaw — Dossier QS 23 Al-Mu'minun 23:86–90

Tolong verifikasi 10 klaim berikut terhadap sumber primer yang kamu miliki (Tanzil, QAC Leeds, Quran.com, Bimas, dan teks tafsir). **Ini crosscheck perbandingan saja, bukan validasi.** Untuk setiap klaim, jawab: BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI, beserta bukti singkat (kutipan atau angka). Jangan mengarang sumber; bila sumber tidak dapat diakses, katakan terus terang.

**Konteks:** dossier QS 23:86–90 (5 ayat, Juz 18 — tiga pertanyaan bertingkat: Tuhan langit yang tujuh dan Arasy yang agung; jawaban kepunyaan Allah dan mengapa tidak bertakwa; yang di tangan-Nya kekuasaan segala sesuatu; jawaban kepunyaan Allah dan bagaimana tertipu; kebenaran dibawa tetapi mereka pendusta — BUKAN pembuka surah; basmalah ada di 23:1, QS 23 tanpa muqatta'ah) dari lab korpus Al-Qur'an. Teks Arab HANYA dari Tanzil `quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`). Morfologi dari QAC Leeds `wordmorphology.jsp`. Terjemahan Saheeh via Quran.com API v4 (terjemahan 20). Hamka dan Mishbah TIDAK ADA untuk QS 23 di sumber lokal (`hamka02.txt` berakhir di penutup QS 4; `mishbah2.txt` berakhir di tengah AYAT 153 QS 4).

## Klaim

1. **NTOK dan karakter Arab (Tanzil):** 23:86 = 8 token / 68 karakter; 23:87 = 5 / 46; 23:88 = 14 / 104; 23:89 = 5 / 49; 23:90 = 5 / 53. Total 37 token / 320 karakter (baris Tanzil terbelah 8/6/14/6/5 dikurangi token waqf 0/1/0/1/0). SHA-256 per ayat: 23:86 `a060957380b83f88009f559de238f10621be1c27e8953cce0ee337189ad0b6fb`; 23:87 `86a7242d32f703c154675120c7fac5d92f1a9936483a83ee8cf9e48bd7f84cb4`; 23:88 `f007ca7345ea2d4c806f8263857c4a02491f171704bdc13b8d7499d3233f355e`; 23:89 `bacb39c16fc822a8e33475a49c2cfc5c3b5a065d8d25834f61e10b9bde45bbac`; 23:90 `ba7fc10a00db58db6209f60ea6e73cbdd5026d5832067ddc673a42b42bc77ffd`. Baseline QS 23: mentah 1.091 − 4 basmalah − 37 tanda mandiri (ۚ19, ۖ15, ۞2, ۙ1) = 1.050 (ۗ U+06D7 0×, ۜ U+06DC 0×, ۘ U+06D8 0×, ۛ U+06DB 0×, sajdah 0× di QS 23).

2. **QAC TIDAK menggabung apa pun; token QAC 37 = NTOK Tanzil 37** (8/5/14/5/5; QC v4 juga sama; indeks QAC = indeks Tanzil tanpa token waqf). Transliterasi memakai bentuk QAC; selisih skrip-vs-QAC total 7 (hifen/apostrof/hamzah semata).

3. **Akar baru: 0; lema benar-benar baru: 0; lokus DRAF 2; 'nama diri' 0; saksi ẓarf baru 0; waqf 2.** Ke-19 akar dan ke-19 lema lama vs QS 3–22 (lema tipis: *malakūt* preseden 2×, *ajāra* 1×). DRAF: Allāh PN ×2 (87:2, 89:2 *lillahi*). Penolakan saksi: *fa-annā* 89:4, *ʿalayhi* 88:11, *biyadihi* 88:3. Waqf 2 (ۚ2, sesudah kata 2 di 87 dan 89).

4. **Batas mushaf berubah:** halaman 347→348 pada 23:90; rukuk 299, hizb 35, rubʿ 139, juz 18 (QC + AQC sepakat 5/5). Total 19 akar berbeda / 19 lema; 27 lokus berkonten (25 TERVALIDASI + 2 DRAF); 10 fungsi; 0 akar berlema ganda.

5. **QC v4 dan AQC:** QC kata murni 5/5; strict 3/5 (tatweel QC 3× di 86:4, 90:2, 90:5 vs Tanzil 0×); 5/5 sesudah strip tatweel. AQC strict 4/5 (23:88 False, U+06E2 ekstra pada *shayin*); strip-06ED+06E2 5/5; residu pasca-strip 0. AQC totals U+06ED 0 vs 0, U+06E2 2 vs 1, U+0621 1 vs 1, U+0654 0 vs 0. D-5839/D-6039 HIDUP (1 lokus U+0621 kedua sumber sepakat: 88:6-QAC *shayin*), DIVERGENSI 0.

6. **Qurano TERUKUR:** slug `23-al-mu-minun` 200 kelima ayat 86–90, canonical dan judul "Al-Mu'minun Ayat {v}" benar; kandidat `23-al-muminun`/`23-al-mukminun`/`23-muminun` 404 (548 byte) pada uji ayat 86; ringkas = Wajiz dengan rasio difflib kata 0,7529 / 0,7529 / 0,8737 / 0,8737 / 1,0000. Tanpa BLEED. Arab Qurano imla'i, bukan Uthmani.

7. **Paralelisme (D-1503):** strip-rub 98/773, keep-rub 97/772; kelima ayat grup 1. Frasa unik 2-kata 11, 3-kata 17, total 28. Paralel penting: 23:86 *qul man rabbu* (13:16); 23:88 *biyadihi malakūtu kulli shayin* (36:83); 23:90 *wa-innahum lakādhibūna* (6:28, 37:152).

8. **Rujukan dan duplikat:** Tahlili mengutip 1 rujukan bernomor unik BENAR (2:255, di blok gabungan 86 = 87) — Arab terverifikasi manual terhadap Tanzil, selisih ejaan imla'i. Duplikat tafsir ADA: Tahlili 86 = 87 byte-identik (1.268 kar), Wajiz 86 = 87 (285 kar), Wajiz 88 = 89 (671 kar); Jalalayn/Mokhtasar/Shihab/Muntakhab tanpa duplikat dalam rentang.

9. **D-1472 5/5 terjemahan-saja dan 5/5 teks utuh** ("( 1 )" 0× di kelima ayat). Rasio Shihab/R33-bersih 0,8021 / 2,1395 / 1,9636 / 1,6698 / 2,1609 — bernada tafsir/parafrasa, Shihab tidak menutup kalimatnya sendiri. Shihab total 950 kar/129 kata; Muntakhab 959 kar/129 kata. Tanpa bleed kolom.

10. **Asbab; qiraat; E8.** Asbab: 0 kandidat (seluruh pola pemicu wajib 0 hit). Qiraat: 1 catatan Jalalayn 23:89, 2 sub-lokus DRAF (*lillahi* 87:2 dan 89:2 dibaca "Allah" menurut qiraat lain, tanpa tabel varian/nama qari). Nasakh: tidak ada. E8 tetap TERBUKA ('malaikat' 0×, 'Jibril' 0×).

Jawab dalam Bahasa Indonesia, klaim per klaim, dengan bukti singkat.
