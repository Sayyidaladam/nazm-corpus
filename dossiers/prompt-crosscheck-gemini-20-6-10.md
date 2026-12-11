# Prompt Crosscheck Gemini — QS 20 Ṭāhā 20:6–10

Konteks: Kamu memeriksa dossier korpus Al-Qur'an rentang QS 20 Ṭāhā ayat 6–10 (Juz 16) yang disusun dari teks Arab Tanzil (quran-uthmani-txt2.txt, SHA-256 terverifikasi), QAC Leeds (corpus.quran.com), Quran.com API v4, AlQuranCloud, surahquran.com, dan qurano.com. Transliterasi SKB 1987; terjemahan Kemenag 2019 + Saheeh International; Bimas TIDAK dapat dibaca (gagal), sehingga Kemenag diganti Quran.com resource 33 (R33, DRAF). Periksa 10 klaim berikut; tiap klaim beri BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI beserta bukti singkat. Jangan menambah klaim baru.

## Klaim

1. **NTOK dan karakter.** Token per ayat 20:6–10 adalah 12 / 7 / 8 / 4 / 18 = 49; karakter Arab Tanzil 88 / 65 / 65 / 32 / 145 = 395. Waqf mandiri 1 (ۖ di 20:8); tanpa ۞/۩/ۜ/ۘ. Baseline QS 20: mentah 1.395 − 4 basmalah − 56 waqf = 1.335.
2. **Akar baru 2; lema baru 2.** Akar baru th-r-y (*tharā* 20:6:12) dan q-b-s (*qabas* 20:10:13) — 0-hit pola eksak .md dan tidak ada di JSON. Lema baru vs QS 3–19: *tharā*, *qabas*; tanpa preseden QS 3–4: 6 (*ism*, *jahara*, *makatha*, *qabas*, *sirr*, *tharā*).
3. **DRAF 6; nama diri 1; saksi 2.** DRAF: 20:8:1 *al-lahu* (*Allāh*), 20:8:3 *ilāha* (*ilāh*), 20:8:7 *l-asmāu* (*ism*), 20:10:3/9/17 lema *nār*. Nama diri: 20:9:4 *mūsā*. Saksi baru 2440 = 20:6:9 *baynahumā* LOC b-y-n dan 2441 = 20:6:11 *taḥta* LOC t-ḥ-t; *idh* 20:10:1 BUKAN saksi.
4. **Batas mushaf.** Kelima ayat halaman 312, rukuk 270, hizb 32, rubʿ 125, Juz 16 (QC + AQC sepakat 5/5).
5. **QC dan AQC.** QC kata cocok 5/5, strict 3/5 (20:7, 20:9, 20:10), 5/5 sesudah strip tatweel; tatweel QC 2 vs Tanzil 0. AQC strict 4/5, U+06ED +3 (20:10), strip 5/5, normBOTH 5/5, residu 0. D-5839/D-6039 HIDUP 4 (20:8:7, 20:10:2, 20:10:8, 20:10:11), DIVERGENSI 0.
6. **Qurano.** Slug brief `20-taha` 404 ×5 percobaan pertama; slug benar `20-ta-ha` 200 untuk kelima ayat; rasio Qurano/Wajiz 0,9735 / 1,0000 / 0,9333 / 0,9550 / 0,9457; tanpa BLEED; Arab Qurano imla'i, kesesuaian via judul + nomor + ringkas=Wajiz.
7. **D-1503 tidak berubah.** Strip-rub 98/773, keep-rub 97/772; kelima ayat grup 1; frasa unik 2-kata 17, 3-kata 21, total 38. Run 8 kata 20:10 ↔ 28:29; 20:9 ↔ 79:15 *atāka ḥadīthu mūsā*.
8. **Rujukan Tahlili 5.** (al-Baqarah/2: 284) di 20:6, (al-Mulk/67: 13) dan (al-A‘rāf/7: 205) di 20:7, (al-Isrā’/17: 110) di 20:8, (al-Qaṣaṣ/28: 29) di 20:10 — terverifikasi Tanzil. Duplikat tafsir TIDAK ADA.
9. **D-1472, asbab, qiraat, E8.** D-1472 terjemahan-saja 5/5 dan teks utuh 5/5; Muntakhab +1/+1/+1/+1/+2 kar. Asbab 1 kandidat TAHAN DRAF (Tahlili 20:8 'turunlah ayat', riwayat Abu Jahal, konteks Q 17:110). Qiraat 0 lokus. E8 tetap TERBUKA ('malaikat'/'Jibril' 0×).
10. **Bimas dan Bayna.** Bimas web-api 403 identik (md5 `733f2b119fcb5a31e3b9656575ebee4a`); attempt/site 200 cangkang SPA 4.999 byte (md5 `1caa43f0912bba57f94bc772dec7c13a`). Bayna.co 404, md5 `bbd5bcbd11cf89c029f533b8908f2c03`.
