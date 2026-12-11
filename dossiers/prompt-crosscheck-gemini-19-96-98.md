# Prompt Crosscheck Gemini — QS 19 Maryam 19:96–98

Konteks: Kamu memeriksa dossier korpus Al-Qur'an rentang QS 19 Maryam ayat 96–98 (penutup surah, Juz 16) yang disusun dari teks Arab Tanzil (quran-uthmani-txt2.txt, SHA-256 terverifikasi), QAC Leeds (corpus.quran.com), Quran.com API v4, AlQuranCloud, surahquran.com, dan qurano.com. Transliterasi SKB 1987; terjemahan Kemenag 2019 + Saheeh International; Bimas tidak dapat dibaca (gagal), sehingga §3.5 memakai Quran.com resource 33 (R33, DRAF). Arab Qurano imla'i (R-QS18-14). Periksa 10 klaim berikut; tiap klaim beri BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI beserta bukti singkat. Jangan menambah klaim baru.

## Klaim

1. **NTOK dan karakter.** Token per ayat 19:96–98 adalah 9 / 10 / 14 = 33; karakter Arab Tanzil 90 / 98 / 104 = 292. Waqf mandiri 0, sajdah 0 di rentang ini (sajdah QS 19 di 19:58), basmalah tidak ada (menempel di 19:1). Baseline QS 19: 1.006 − 4 basmalah − 40 waqf − 1 sajdah = 961.
2. **Akar baru: 1; lema baru: 3.** Akar baru r-k-z (19:98:14 *rik'zan*, lema *rikz*) — 0-hit pola eksak `| r-k-z |` atas .md dan 0 di morph-table/morph-rows JSON lain. l-d-d BUKAN baru (QS 2:204:16 *aladdu*). Lema benar-benar baru: rikz, wudd (96:9), yassara (97:2); kandidat *aladd* (QS 2) dan *aḥassa* (QS 3:52:2) gugur.
3. **Lokus DRAF: 1; saksi baru: 0.** DRAF hanya 98:3 *qablahum* (T, lema *qabl*, DRAF-bentuk bersufiks D-7320). Saksi 0 — *qablahum* bukan saksi mengikuti *qablaka* 17:77:5; tidak ada lokus *abadan*; blok saksi 2418–2427 tidak terpakai.
4. **Waqf 0 dan codepoint.** Syaddah 14, dagger-alif 4, waslah 4, sukun 17, U+06DF 2, fathatan 4, kasratan 2, U+06E2 1, U+06E6 1, U+0621 1; U+0654/U+06ED/U+06DC/U+06D8/tatweel 0 di Tanzil rentang ini.
5. **Batas mushaf.** Ketiga ayat halaman 312, rukuk 269, hizb 31, rubʿ 124, Juz 16 (QC + AQC sepakat 3/3); 19:98 ayat terakhir QS 19.
6. **QC dan AQC.** QC kata 9/10/14 cocok; strict 1/3, 3/3 sesudah strip tatweel (tatweel QC 4 vs Tanzil 0). AQC U+06ED 3 vs 0, U+06E2 1 vs 1, U+0621 1 vs 1 (96:3); strip 3/3, residu 0; D-5839/D-6039 HIDUP bentuk (a), norm satu-arah merusak.
7. **Qurano.** Slug `19-maryam` 200 untuk 96/97/98; rasio ringkas/Wajiz 0,9815 / 0,9756 / 0,9744; selisih typo "saying" (Wajiz surahquran 96) dan spasi tanda baca; tanpa BLEED isi; Arab Qurano imla'i.
8. **D-1503 tidak berubah.** Strip 98/773, keep 97/772; 96/97/98 grup 1; frasa unik 2-kata 18, 3-kata 20, total 38. Paralel terkuat 19:97 ↔ 44:58 run 3 kata, 19:98 ↔ 19:74/50:36.
9. **Duplikat tafsir.** Tahlili 19:97 == 19:98 identik byte-per-byte (2.346 kar); lima kolom lain unik per ayat. Rujukan Tahlili bernomor 0 kandidat.
10. **D-1472, asbab, qiraat, E8.** D-1472 3/3 strong terjemahan-saja dan utuh. Asbab 1 kandidat 19:96 TAHAN DRAF (doa Ali, Ibnu Mardawaih/ad-Dailami, "Maka turunlah ayat ini"). Qiraat 0 sub-lokus. E8 tetap terbuka ('malaikat'/'Jibril' 1× hadis Tahlili 96, bukan ujaran malaikat).
