# Prompt Crosscheck Gemini — QS 14 Ibrahim 14:1–5

Konteks: Kamu memeriksa dossier korpus Al-Qur'an rentang QS 14 Ibrahim ayat 1–5 (pembuka surah, Juz 13) yang disusun dari teks Arab Tanzil (quran-uthmani-txt2.txt, SHA-256 terverifikasi), QAC Leeds (corpus.quran.com), Quran.com API v4, AlQuranCloud, surahquran.com, dan qurano.com. Transliterasi memakai SKB 1987; terjemahan Kemenag 2019 + Saheeh International; Bimas TIDAK dapat dibaca pada rentang ini (gagal), sehingga terjemahan Kemenag diganti Quran.com resource 33 (R33, redaksi ketiga, DRAF). Periksa 10 klaim berikut satu per satu; untuk tiap klaim beri putusan BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI beserta bukti singkat (kutip angka atau ayat yang relevan). Jangan menambah klaim baru.

## Klaim

1. **NTOK dan karakter.** Token QAC per ayat 14:1–5 adalah 16 / 14 / 16 / 19 / 21 = 86; karakter Arab Tanzil 184 / 111 / 159 / 164 / 191 = 809 (14:1 termasuk basmalah). Baris Tanzil 14:1 diawali 4 kata basmalah yang BUKAN token QAC.
2. **Akar baru: 0.** Ke-40 akar berbeda di rentang ini sudah ada di lab; tidak ada akar baru. Tiga lema baru vs QS 3–13 adalah *Mūsā*, *shakūr*, *ṣabbār*.
3. **Lokus DRAF: 7; saksi ẓarf baru: 0.** Lokus DRAF: 14:1:6 *l-nāsa* (n-w-s), 14:1:14 *ṣirāṭi* (ṣ-r-ṭ), 14:2:1 *al-lahi* (ʾ-l-h), 14:3:6 *l-ākhirati* (ʾ-kh-r), 14:3:10 *l-lahi*, 14:4:11 *l-lahu*, 14:5:14 *l-lahi* (ʾ-l-h). Tidak ada saksi ẓarf baru; 14:5:13 *bi-ayyāmi* (*yawm*) BUKAN saksi.
4. **Waqf: 6.** ۚ ×4, ۗ ×1, ۖ ×1; tidak ada ۞, ۙ, atau sajdah ۩ di rentang ini.
5. **Batas mushaf.** Kelima ayat: halaman 255, rukuk 211, hizb 26, rubʿ 102, Juz 13 (QC + AQC sepakat 5/5). Batas Juz 13/14 TIDAK ada di rentang ini.
6. **QC v4 dan AQC.** QC kata murni cocok 5/5 (= NTOK); strict 1/5 (hanya 14:4); 5/5 sesudah strip tatweel (+ tanpa-basmalah 14:1). AQC: strip-06ED+06E2+tatweel 3/5 (14:1, 14:2, 14:4); normBOTH 5/5. D-5839/D-6039 HIDUP di 2 lokus (14:4:13 dan 14:4:16 *yashāu* — kedua sumber sepakat U+0621); DIVERGENSI 2 lokus (14:3:6 *l-ākhirati*, 14:5:18 *laāyātin* — Tanzil U+0654 + tatweel vs AQC U+0621).
7. **Qurano.** Slug `14-ibrahim` mengembalikan 200 untuk kelima ayat; rasio Qurano/Wajiz 0,8851 / 0,9725 / 0,9381 / 0,9625 / 0,9017; tidak ada BLEED antar-ayat.
8. **D-1503 tidak berubah.** Frasa unik 2-kata 20, 3-kata 36, total 56; kelima ayat grup 1; paralel bermakna antara lain *mina l-ẓulumāti ilā l-nūri* di 7 ayat (2:257, 5:16, 14:1, 14:5, 33:43, 57:9, 65:11) dan *walaqad arsalnā mūsā* di 4 ayat (14:5, 11:96, 40:23, 43:46).
9. **Rujukan Tahlili BENAR (1 kutipan).** Tahlili 14:3 mengutip paruh pertama QS 28:77 ("وَابْتَغِ فِيمَا آتَاكَ اللَّهُ الدَّارَ الْآخِرَةَ وَلَا تَنْسَ نَصِيبَكَ مِنَ الدُّنْيَا") dengan rujukan "( al-Qaṣaṣ/28: 77 )". Tidak ada duplikat blok tafsir antar-ayat (30 bagian, semua SHA berbeda).
10. **D-1472, asbab, qiraat, E8.** D-1472 terjemahan-saja 5/5 strong; teks utuh mentah 4/5 (14:1 gagal karena pendahuluan surah menempel). Asbab nuzul: TIDAK ADA kandidat. Qiraat: 0 ayat, 0 sub-lokus ('dibaca' 2× di Jalalayn 14:2 adalah bahasan i'rab jar/rafa', bukan varian qiraat). E8 tetap TERBUKA ('malaikat' 0×, 'Jibril' 0×).
