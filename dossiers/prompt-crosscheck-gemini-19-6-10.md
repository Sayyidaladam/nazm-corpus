# Prompt Crosscheck Gemini — QS 19 Maryam 19:6–10

Konteks: Kamu memeriksa dossier korpus Al-Qur'an rentang QS 19 Maryam ayat 6–10 (Juz 16) yang disusun dari teks Arab Tanzil (quran-uthmani-txt2.txt, SHA-256 terverifikasi), QAC Leeds (corpus.quran.com), Quran.com API v4, AlQuranCloud, surahquran.com, dan qurano.com. Transliterasi SKB 1987; terjemahan Kemenag 2019 + Saheeh International; Bimas TIDAK dapat dibaca (gagal), sehingga Kemenag diganti Quran.com resource 33 (R33, DRAF). Periksa 10 klaim berikut; tiap klaim beri BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI beserta bukti singkat. Jangan menambah klaim baru.

## Klaim

1. **NTOK dan karakter.** Token per ayat 19:6–10 adalah 8 / 12 / 14 / 14 / 13 = 61; karakter Arab Tanzil 68 / 101 / 109 / 100 / 101 = 479. Waqf mandiri 2 (ۖ di 19:6, ۚ di 19:10); tanpa ۞/۩/ۜ/ۘ. Baseline QS 19: mentah 1.006 − 4 basmalah − 40 waqf − 1 sajdah (19:58) = 961.
2. **Akar baru 0; lema baru 6.** Akar baru 0 — ʿ-t-w kandidat 0-hit .md tetapi sudah ada di JSON (*ʿatā* 7:77, 7:166). Lema baru vs QS 3–18: *raḍiyy*, *samiyy*, *ʿāqir*, *ʿitiyy*, *hayyin*, *sawiyy*; lokus pertama *ʿāqir* di QS 19 adalah 19:5:8, bukan 19:8:9.
3. **DRAF 2; nama diri 3; saksi 1.** DRAF: 19:7:5 *us'muhu* (*ism*), 19:10:10 *l-nāsa* (*nās*). Nama diri: 19:6:5, 19:7:1, 19:7:6. Saksi baru 2238 = 19:10:11 *thalātha* T berakar th-l-th; *qablu* 19:7:11 + 19:9:11 BUKAN saksi.
4. **Batas mushaf.** Kelima ayat halaman 305, rukuk 264, hizb 31, rubʿ 122, Juz 16 (QC + AQC sepakat 5/5).
5. **QC dan AQC.** QC kata cocok 5/5, strict 2/5 (19:6, 19:9), 5/5 sesudah strip tatweel; tatweel QC 5 vs Tanzil 1. AQC U+06ED +9, U+06E2 +1, strip 5/5, normBOTH 5/5, residu 0. D-5839/D-6039 HIDUP 3 (19:6:4, 19:10:5, 19:10:7), DIVERGENSI 0.
6. **Qurano.** Slug `19-maryam` 200 untuk kelima ayat; rasio Qurano/Wajiz 1,0000 / 0,9011 / 0,9833 / 0,8921 / 0,9455; tanpa BLEED; Arab Qurano imla'i, kesesuaian via judul + nomor + ringkas=Wajiz.
7. **D-1503 tidak berubah.** Strip-rub 98/773, keep-rub 97/772; kelima ayat grup 1; frasa unik 2-kata 23, 3-kata 30, total 53. Run 8 kata 19:10 ↔ 3:41; run 6 kata 19:9 ↔ 19:21.
8. **Rujukan Tahlili 4.** (al-Furqān/25: 74) di 19:6, (al-Ḥajj/22: 70) dan (al-’Ankabūt/29: 19) di 19:9, (al-Baqarah/2: 260) di 19:10 — terverifikasi Tanzil. Duplikat tafsir TIDAK ADA.
9. **D-1472, asbab, qiraat, E8.** D-1472 terjemahan-saja 5/5 dan teks utuh 5/5; Muntakhab +2 kar/ayat. Asbab 0 kandidat. Qiraat Jalalayn 19:6 'dibaca' 3× DRAF tanpa tabel varian. E8 tetap TERBUKA ('malaikat' Mokhtasar 19:9–10, 'Jibril' Wajiz 19:7).
10. **Bimas dan Bayna.** Bimas web-api 403 identik (md5 `733f2b119fcb5a31e3b9656575ebee4a`); attempt/site 200 cangkang SPA 4.999 byte (md5 `1caa43f0912bba57f94bc772dec7c13a`). Bayna.co 404, md5 `a85c0919276b28d2fcf49d2a89d49332`.
