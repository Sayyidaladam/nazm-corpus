# Prompt Crosscheck Gemini — QS 22 Al-Hajj 22:6–10

Konteks: Kamu memeriksa dossier korpus Al-Qur'an rentang QS 22 Al-Hajj ayat 6–10 (Juz 17) yang disusun dari teks Arab Tanzil (quran-uthmani-txt2.txt, SHA-256 terverifikasi), QAC Leeds (corpus.quran.com), Quran.com API v4, AlQuranCloud, surahquran.com, dan qurano.com. Transliterasi SKB 1987; terjemahan Kemenag 2019 + Saheeh International; Bimas TIDAK dapat dibaca (gagal), sehingga Kemenag diganti Quran.com resource 33 (R33, DRAF). Periksa 10 klaim berikut; tiap klaim beri BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI beserta bukti singkat. Jangan menambah klaim baru.

## Klaim

1. **NTOK dan karakter.** Token per ayat 22:6–10 adalah 13 / 12 / 13 / 15 / 9 = 62; karakter Arab Tanzil 106 / 91 / 92 / 131 / 78 = 498. Waqf mandiri 2 (ۖ dua kali di 22:9); tanpa ۚ/ۗ/۞/۩/ۜ/ۘ/ۛ. Baseline QS 22: mentah 1.355 − 4 basmalah − 75 waqf − 2 sajdah = 1.274.
2. **Akar baru 1; lema baru 2.** Akar baru *ʿ-ṭ-f* di 22:9:2 *ʿiṭ'fihi* (0 hit pola eksak .md, tidak ada di JSON lain); 34 akar lain sudah ada di lab (terdekat q-b-r 1 hit). Lema baru vs QS 3–21: 2 (*munīr*, *ʿiṭf*); tanpa preseden QS 3–4: 11.
3. **DRAF 6; nama diri 0; saksi 0.** DRAF: Allāh PN ×5 (22:6:3, 22:7:8, 22:8:6, 22:9:6, 22:10:6) dan *l-nāsi* 22:8:2 lema *nās*. *yawma* 22:9:12 kelas N BUKAN saksi ẓarf; blok saksi 2941–2950 tidak terpakai.
4. **Batas mushaf.** Kelima ayat halaman 333, rukuk 285, hizb 34, rubʿ 133, Juz 17 (QC + AQC sepakat 5/5).
5. **QC dan AQC.** QC kata cocok 5/5, strict 2/5 (22:6, 22:7), 5/5 sesudah strip tatweel; tatweel QC 4 vs Tanzil 0. AQC strict 0/5, U+06ED +4, U+06E2 +5, strip 5/5, normBOTH 5/5, residu 0. D-5839/D-6039 HIDUP 2 (22:6:12, 22:7:3), DIVERGENSI 0.
6. **Qurano.** Slug `22-al-hajj` 200 untuk kelima ayat (judul benar); kandidat `22-al-haj`/`22-hajj`/`22-al-hajj-` 404 di ayat 6 (548 byte); rasio Qurano/Wajiz 0,8264 / 0,9032 / 1,0000 / 1,0000 / 0,9070; tanpa BLEED; Arab Qurano imla'i, kesesuaian via judul + nomor + ringkas=Wajiz.
7. **D-1503 tidak berubah.** Strip-rub 98/773, keep-rub 97/772; kelima ayat grup 1; frasa unik 2-kata 14, 3-kata 27, total 41. Run panjang 22:8 ↔ 31:20; 22:8 ↔ 22:3; 22:6 ↔ 22:62/31:30.
8. **Rujukan Tahlili 3 pola + 'n dan m' manual.** ( al-Ḥajj/22: 46 ) dan ( Luqmān/31: 7 ) di 22:8/9, ( an-Najm/53: 31 ) di 22:10 tertangkap pola; "Pada ayat 3 dan 4 Surah ini" ditemukan manual — terverifikasi Tanzil. Duplikat tafsir ADA: Tahlili/Shihab/Muntakhab 6 = 7, Tahlili 8 = 9, byte-identik.
9. **D-1472, asbab, qiraat, E8.** D-1472 terjemahan-saja 5/5 dan teks utuh 5/5; Muntakhab +1/+1/+1/+1/+2 kar. Asbab 1 kandidat DRAF (Jalalayn 22:8 Abu Jahal). Qiraat 1 sub-lokus DRAF (Jalalayn 22:9: *liyuḍilla* dibaca *Liyadhilla*/*Liyudhilla*, tanpa nama qari). E8 tetap TERBUKA ('malaikat'/'Jibril' 0×).
10. **Bimas dan Bayna.** Bimas web-api 403 identik (md5 `733f2b119fcb5a31e3b9656575ebee4a`); attempt/site 200 cangkang SPA 4.999 byte (md5 `1caa43f0912bba57f94bc772dec7c13a`). Bayna.co 404, md5 `caac4e0740fec553a1e896c1b1032b93`.
