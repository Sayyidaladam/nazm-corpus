# Prompt Crosscheck Gemini — QS 23 Al-Mu'minun 23:6–10

Konteks: Kamu memeriksa dossier korpus Al-Qur'an rentang QS 23 Al-Mu'minun ayat 6–10 (Juz 18) yang disusun dari teks Arab Tanzil (quran-uthmani-txt2.txt, SHA-256 terverifikasi), QAC Leeds (corpus.quran.com), Quran.com API v4, AlQuranCloud, surahquran.com, dan qurano.com. Transliterasi SKB 1987; terjemahan Kemenag 2019 + Saheeh International; Bimas TIDAK dapat dibaca (gagal), sehingga Kemenag diganti Quran.com resource 33 (R33, DRAF). Periksa 10 klaim berikut; tiap klaim beri BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI beserta bukti singkat. Jangan menambah klaim baru.

## Klaim

1. **NTOK dan karakter.** Token per ayat 23:6–10 adalah 10 / 7 / 5 / 5 / 3 = 30; karakter Arab Tanzil 90 / 65 / 55 / 50 / 31 = 291. Waqf mandiri 0; tanpa ۚ/ۖ/۞/ۙ/ۗ/ۜ/ۘ/ۛ/۩. Baseline QS 23: mentah 1.091 − 4 basmalah − 37 waqf = 1.050.
2. **Akar baru 0; lema baru 1.** 14 akar semua sudah ada di lab (terdekat l-w-m 3 hit pola eksak .md, r-ʿ-y 8 hit). Lema baru vs QS 3–22: 1 (*rāʿī* 23:8:5); tanpa preseden QS 3–4: 7.
3. **DRAF 1; nama diri 0; saksi 1.** DRAF: *ṣalawātihim* 23:9:4 lema *ṣalāh*. Saksi 3101 = *warāa* 23:7:3 LOC berakar w-r-y TERVALIDASI; 3102–3110 tidak terpakai.
4. **Batas mushaf.** Kelima ayat halaman 342, rukuk 295, hizb 35, rubʿ 137, Juz 18 (QC + AQC sepakat 5/5).
5. **QC dan AQC.** QC kata cocok 5/5, strict 1/5 (23:9), 5/5 sesudah strip tatweel; tatweel QC 5 vs Tanzil 0. AQC strict 5/5, U+06ED/U+06E2 0, strip 5/5, normBOTH 5/5, residu 0. D-5839/D-6039 HIDUP 1 (23:7:3), DIVERGENSI 0.
6. **Qurano.** Slug `23-al-mu-minun` 200 untuk kelima ayat (judul benar); kandidat `23-al-muminun`/`23-al-mukminun`/`23-muminun` 404 di ayat 6 (548 byte); rasio Qurano/Wajiz 0,9746 / 0,9746 / 1,0000 / 0,9412 / 0,9032; tanpa BLEED (6/7 seri karena duplikat Wajiz); Arab Qurano imla'i, kesesuaian via judul + nomor + ringkas=Wajiz.
7. **D-1503 tidak berubah.** Strip-rub 98/773, keep-rub 97/772; 23:6 = 70:30, 23:7 = 70:31, 23:8 = 70:32 grup 2, 23:9/10 grup 1; frasa unik 2-kata 3, 3-kata 3, total 6.
8. **Rujukan Tahlili 1 pola.** ( an-Nūr/24: 30 ) di Tahlili 23:6 dan duplikatnya 23:7 tertangkap pola, terverifikasi Tanzil; REF_PAT2/3 dan pola manual lain 0. Duplikat tafsir ADA: Tahlili 6 = 7 (1.453 kar), Wajiz 6 = 7 (732 kar), byte-identik.
9. **D-1472, asbab, qiraat, E8.** D-1472 terjemahan-saja 5/5 dan teks utuh 5/5; Muntakhab +1 kar per ayat; 23:6 potong catatan kaki "( 1 )". Asbab 0 kandidat. Qiraat 2 sub-lokus DRAF (Jalalayn 23:8 *li-amānātihim*, 23:9 *ṣalawātihim*, jamak/mufrad, tanpa nama qari). E8 tetap TERBUKA ('malaikat'/'Jibril' 0×).
10. **Bimas dan Bayna.** Bimas web-api 403 identik (md5 `733f2b119fcb5a31e3b9656575ebee4a`); attempt/site 200 cangkang SPA 4.999 byte (md5 `1caa43f0912bba57f94bc772dec7c13a`). Bayna.co 404, md5 `ec578567048924fdfd33c03a2dccde44`.
