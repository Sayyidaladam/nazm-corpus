# Prompt Crosscheck Gemini — QS 24 An-Nur 24:6–10

Konteks: Kamu memeriksa dossier korpus Al-Qur'an rentang QS 24 An-Nur ayat 6–10 (Juz 18) yang disusun dari teks Arab Tanzil (quran-uthmani-txt2.txt, SHA-256 terverifikasi), QAC Leeds (corpus.quran.com), Quran.com API v4, AlQuranCloud, surahquran.com, dan qurano.com. Transliterasi SKB 1987; terjemahan Kemenag 2019 + Saheeh International; Bimas TIDAK dapat dibaca (gagal), sehingga Kemenag diganti Quran.com resource 33 (R33, DRAF). Periksa 10 klaim berikut; tiap klaim beri BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI beserta bukti singkat. Jangan menambah klaim baru.

## Klaim

1. **NTOK dan karakter.** Token per ayat 24:6–10 adalah 17 / 9 / 11 / 9 / 9 = 55; karakter Arab Tanzil 173 / 75 / 107 / 75 / 82 = 512. Waqf mandiri 2 (ۙ U+06D9 di 24:6 dan 24:8); tanpa ۚ/ۖ/ۗ/۞/ۜ/ۘ/ۛ/۩. Baseline QS 24: mentah 1.416 − 4 basmalah − 96 waqf = 1.316.
2. **Akar baru 0; lema baru 1.** 19 akar semua sudah ada di lab (terdekat kh-m-s 3 hit pola eksak .md). Lema baru vs QS 3–23: 1 (*khāmis* 24:7:1 dan 24:9:1); tanpa preseden QS 3–4: 7.
3. **DRAF 6; nama diri 0; saksi 0.** DRAF: semua lokus *Allāh* PN (6:14, 7:4, 8:8, 9:4, 10:3, 10:7). Tidak ada lokus LOC/T berakar; blok saksi 3341–3350 tidak terpakai.
4. **Batas mushaf.** Kelima ayat halaman 350, rukuk 301, hizb 35, rubʿ 140, Juz 18 (QC + AQC sepakat 5/5).
5. **QC dan AQC.** QC kata cocok 5/5, strict 1/5 (24:10), 5/5 sesudah strip tatweel; tatweel QC 9 vs Tanzil 0. AQC strict 5/5, U+06ED 2 vs 2, U+06E2 0, strip 5/5, normBOTH 5/5, residu 0. D-5839/D-6039 HIDUP 1 (24:6:7 *shuhadāu*), DIVERGENSI 0.
6. **Qurano.** Slug `24-an-nur` 200 untuk kelima ayat (judul benar); kandidat `24-an-noor`/`24-nur`/`24-al-nur` 404 di ayat 6 (146 byte); rasio Qurano/Wajiz 0,9818 / 0,9818 / 0,9520 / 0,9520 / 0,9520; tanpa BLEED ringkas (seri karena duplikat Wajiz); halaman 24:10 50.991 byte karena segmen Tafsir as-Saadi lengkap; Arab Qurano imla'i, kesesuaian via judul + nomor + ringkas=Wajiz.
7. **D-1503 tidak berubah.** Strip-rub 98/773, keep-rub 97/772; kelima ayat grup 1; frasa unik 2-kata 15, 3-kata 30, total 45; 24:10 ↔ 24:14/20/21 *walawlā faḍlu l-lahi ʿalaykum waraḥmatuhu*.
8. **Rujukan Tahlili 0 pola.** REF_PAT/REF_PAT2/REF_PAT3 dan pola manual lain 0. Duplikat tafsir ADA: Wajiz 6 = 7 (601 kar), Wajiz 8 = 9 = 10 (884 kar), byte-identik.
9. **D-1472, asbab, qiraat, E8.** D-1472 terjemahan-saja 5/5 dan teks utuh 5/5; Muntakhab +1 kar per ayat; tanpa catatan kaki "( 1 )". Asbab 0 kandidat pola wajib (Jalalayn 24:6 singgungan Sahabat tanpa nama; narasi ifk hanya di as-Saadi Qurano 24:10). Qiraat 0 sub-lokus. E8 tetap TERBUKA ('malaikat'/'Jibril' 0×).
10. **Bimas dan Bayna.** Bimas web-api 403 identik (md5 `733f2b119fcb5a31e3b9656575ebee4a`); attempt/site 200 cangkang SPA 4.999 byte (md5 `1caa43f0912bba57f94bc772dec7c13a`). Bayna.co 404, md5 `d17333825f6df2704c423b8ac70524f5`.
