# Prompt Crosscheck Gemini — QS 21 Al-Anbiya' 21:6–10

Konteks: Kamu memeriksa dossier korpus Al-Qur'an rentang QS 21 Al-Anbiya' ayat 6–10 (Juz 17) yang disusun dari teks Arab Tanzil (quran-uthmani-txt2.txt, SHA-256 terverifikasi), QAC Leeds (corpus.quran.com), Quran.com API v4, AlQuranCloud, surahquran.com, dan qurano.com. Transliterasi SKB 1987; terjemahan Kemenag 2019 + Saheeh International; Bimas TIDAK dapat dibaca (gagal), sehingga Kemenag diganti Quran.com resource 33 (R33, DRAF). Periksa 10 klaim berikut; tiap klaim beri BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI beserta bukti singkat. Jangan menambah klaim baru.

## Klaim

1. **NTOK dan karakter.** Token per ayat 21:6–10 adalah 8 / 14 / 9 / 8 / 8 = 47; karakter Arab Tanzil 77 / 124 / 81 / 91 / 77 = 450. Waqf mandiri 3 (ۖ di 21:6, 21:7, 21:10); tanpa ۞/۩/ۜ/ۘ. Baseline QS 21: mentah 1.235 − 4 basmalah − 62 waqf = 1.169.
2. **Akar baru 0; lema baru 0.** Ke-25 akar sudah ada di lab (hit pola eksak .md terdekat j-s-d 1 hit; semuanya ada di JSON). Lema baru vs QS 3–20: 0; tanpa preseden QS 3–4: 8 (*ahlaka*, *anjā*, *dhikr*, *jasad*, *musrif*, *ʿaqala*, *ṣadaqa*, *ṭaʿām*).
3. **DRAF 2; nama diri 0; saksi 0.** DRAF: 21:6:3 *qablahum* dan 21:7:3 *qablaka* (lema *qabl*, kelas T, DRAF-bentuk bersufiks). Keduanya BUKAN saksi ẓarf (preseden *qablaka* 17:77:5, *qablahum* 19:74:3); blok saksi 2711–2720 tidak terpakai.
4. **Batas mushaf.** Kelima ayat halaman 322, rukuk 278, hizb 33, rubʿ 129, Juz 17 (QC + AQC sepakat 5/5).
5. **QC dan AQC.** QC kata cocok 5/5, strict 1/5 (21:7), 5/5 sesudah strip tatweel; tatweel QC 7 vs Tanzil 1. AQC strict 2/5, U+06ED +3 (21:7/8/10), strip 5/5, normBOTH 5/5, residu 0. D-5839/D-6039 HIDUP 2 (21:6:2, 21:9:6), DIVERGENSI 0.
6. **Qurano.** Slug `21-al-anbiya` 200 untuk kelima ayat (judul benar); kandidat `21-al-anbiyaa`/`21-anbiya`/`21-al-anbiya-` 404 di ayat 6 (146 byte); rasio Qurano/Wajiz 0,8846 / 0,9474 / 0,9126 / 0,9434 / 0,9318; tanpa BLEED; Arab Qurano imla'i, kesesuaian via judul + nomor + ringkas=Wajiz.
7. **D-1503 tidak berubah.** Strip-rub 98/773, keep-rub 97/772; kelima ayat grup 1; frasa unik 2-kata 22, 3-kata 25, total 47. Run panjang 21:7 ↔ 16:43; 21:6 ↔ 7:4/22:45 *min qaryatin ahlaknāhā*.
8. **Rujukan Tahlili 1 + 2 manual.** (al-Kahf/18: 110) di 21:7 tertangkap pola; "Surah al-Furqān , ayat 7" (21:8) dan "Surah Hūd" tanpa nomor (21:9) lolos pola, ditemukan manual — terverifikasi Tanzil. Duplikat tafsir TIDAK ADA.
9. **D-1472, asbab, qiraat, E8.** D-1472 terjemahan-saja 5/5 dan teks utuh 5/5; Muntakhab +1 kar per ayat. Asbab 0 kandidat. Qiraat 1 sub-lokus DRAF (Jalalayn 21:7: *nūḥī* dibaca *yūḥā*, tanpa nama qari). E8 tetap TERBUKA ('malaikat' 21:7 tiap kolom, 'Jibril' 0×).
10. **Bimas dan Bayna.** Bimas web-api 403 identik (md5 `733f2b119fcb5a31e3b9656575ebee4a`); attempt/site 200 cangkang SPA 4.999 byte (md5 `1caa43f0912bba57f94bc772dec7c13a`). Bayna.co 404, md5 `d6fd4d89afd936e47119dddc0141bd94`.
