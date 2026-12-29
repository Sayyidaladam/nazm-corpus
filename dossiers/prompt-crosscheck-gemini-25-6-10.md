# Prompt Crosscheck Gemini — QS 25 Al-Furqan 25:6–10

Konteks: Kamu memeriksa dossier korpus Al-Qur'an rentang QS 25 Al-Furqan ayat 6–10 (Juz 18) yang disusun dari teks Arab Tanzil (quran-uthmani-txt2.txt, SHA-256 terverifikasi), QAC Leeds (corpus.quran.com), Quran.com API v4, AlQuranCloud, surahquran.com, dan qurano.com. Transliterasi SKB 1987; terjemahan Kemenag 2019 + Saheeh International; Bimas TIDAK dapat dibaca (gagal), sehingga Kemenag diganti Quran.com resource 33 (R33, DRAF). Periksa 10 klaim berikut; tiap klaim beri BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI beserta bukti singkat. Jangan menambah klaim baru.

## Klaim

1. **NTOK dan karakter.** Token per ayat 25:6–10 adalah 12 / 16 / 17 / 9 / 17 = 71; karakter Arab Tanzil 106 / 143 / 141 / 82 / 132 = 604. Waqf mandiri 3 (ۚ U+06DA di 25:6 dan 25:8; ۙ U+06D9 di 25:7); tanpa ۖ/ۗ/۞/ۜ/ۘ/ۛ/۩. Baseline QS 25: mentah 933 − 4 basmalah − 35 waqf − 1 sajdah = 893.
2. **Akar baru 0; lema baru 1.** 38 akar semua sudah ada di lab (terdekat m-sh-y 2 hit pola eksak .md). Lema baru vs QS 3–24: 1 (*sūq* 25:7:9); tanpa preseden QS 3–4: 10.
3. **DRAF 0; nama diri 0; saksi 0.** Tidak ada lokus *Allāh*/*ilāh*/PN. *maʿahu* 7:15 LOC tanpa akar dan *taḥtihā* 10:13 N *taḥt* BUKAN saksi; blok saksi 3471–3480 tidak terpakai.
4. **Batas mushaf.** Kelima ayat halaman 360, hizb 36, rubʿ 144, Juz 18; rukuk 310 (25:6–9) / 311 (25:10) (QC + AQC sepakat 5/5).
5. **QC dan AQC.** QC kata cocok 5/5, strict 0/5, 5/5 sesudah strip tatweel; tatweel QC 6 vs Tanzil 0. AQC strict 0/5, U+06ED 7 vs 0, U+06E2 2 vs 1, strip-06ED 4/5, strip-06ED+06E2 5/5, normBOTH 5/5, residu pasca-strip 0. D-5839/D-6039 HIDUP 1 (25:10:4 *shāa*), DIVERGENSI 0.
6. **Qurano.** Slug `25-al-furqan` 200 untuk kelima ayat (judul benar); kandidat `25-al-furqaan`/`25-furqan`/`25-al-furqon` 404 di ayat 6 (548 byte); rasio Qurano/Wajiz 0,9583 / 1,0000 / 0,9286 / 0,9109 / 1,0000; tanpa BLEED ringkas (kedua-terbaik ≤0,1837); Arab Qurano imla'i, kesesuaian via judul + nomor + ringkas=Wajiz.
7. **D-1503 tidak berubah.** Strip-rub 98/773, keep-rub 97/772; 25:9 grup 2 bersama 17:48, empat ayat lain grup 1; frasa unik 2-kata 32, 3-kata 46, total 78; 25:8 ↔ 17:47 *l-ẓālimūna in tattabiʿūna illā rajulan masḥūran*.
8. **Rujukan Tahlili 0 pola.** REF_PAT/REF_PAT2/REF_PAT3 dan pola manual lain 0. Duplikat tafsir ADA: Tahlili 7 = 8 (1.818 kar), byte-identik, isi gabungan kritik ayat 7–8.
9. **D-1472, asbab, qiraat, E8.** D-1472 terjemahan-saja 5/5 dan teks utuh 5/5; Muntakhab +1/+1/+2/+1/+1 kar; tanpa catatan kaki "( 1 )". Asbab 0 kandidat pola wajib. Qiraat 2 sub-lokus (Jalalayn 25:8 *naʾkulu*, 25:10 *yajʿalu*). E8 tetap TERBUKA ('Jibril' 0×).
10. **Bimas dan Bayna.** Bimas web-api 403 identik (md5 `733f2b119fcb5a31e3b9656575ebee4a`); attempt/site 200 cangkang SPA 4.999 byte (md5 `1caa43f0912bba57f94bc772dec7c13a`). Bayna.co 404, md5 `5f0f1ef4cc4baed9b42ac44382889039`.
