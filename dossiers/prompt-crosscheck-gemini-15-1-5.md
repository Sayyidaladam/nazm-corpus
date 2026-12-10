# Prompt Crosscheck Gemini — QS 15 Al-Hijr 15:1–5

Konteks: Kamu memeriksa dossier korpus Al-Qur'an rentang QS 15 Al-Hijr ayat 1–5 (pembuka surah, Juz 14) yang disusun dari teks Arab Tanzil (quran-uthmani-txt2.txt, SHA-256 terverifikasi), QAC Leeds (corpus.quran.com), Quran.com API v4, AlQuranCloud, surahquran.com, dan qurano.com. Transliterasi memakai SKB 1987; terjemahan Kemenag 2019 + Saheeh International; Bimas TIDAK dapat dibaca pada rentang ini (gagal), sehingga terjemahan Kemenag diganti Quran.com resource 33 (R33, redaksi ketiga, DRAF). Periksa 10 klaim berikut satu per satu; untuk tiap klaim beri putusan BENAR / SALAH / TIDAK DAPAT DIVERIFIKASI beserta bukti singkat (kutip angka atau ayat yang relevan). Jangan menambah klaim baru.

## Klaim

1. **NTOK dan karakter.** Token QAC per ayat 15:1–5 adalah 6 / 7 / 7 / 8 / 7 = 35; karakter Arab Tanzil 93 / 62 / 83 / 65 / 59 = 362 (15:1 termasuk basmalah). Baris Tanzil 15:1 diawali 4 kata basmalah yang BUKAN token QAC.
2. **Akar baru: 1; lema baru: 3.** Akar baru ʾ-m-l (15:3:5 *l-amalu*, lema *amal* TERVALIDASI) — lokus pertama di lab. Tiga lema baru vs QS 3–14 adalah *alhā*, *amal*, *maʿlūm*.
3. **Lokus DRAF: 1; saksi ẓarf baru: 0.** Lokus DRAF: 15:5:7 *yastakhirūna* (ʾ-kh-r; lema *ista'khara* D 1×, 0× T). Tidak ada saksi ẓarf baru; tidak ada lokus ẓarf di rentang ini.
4. **Waqf: 2.** ۚ ×1 (15:1), ۖ ×1 (15:3); tidak ada ۞, ۙ, atau sajdah ۩ di rentang ini.
5. **Batas mushaf.** Kelima ayat: halaman 262, rukuk 218, hizb 27, rubʿ 105, Juz 14 (QC + AQC sepakat 5/5). Batas Juz 13/14 ADA DI ANTARA QS 14 dan QS 15 (15:1 sudah Juz 14).
6. **QC v4 dan AQC.** QC kata murni cocok 5/5 (= NTOK); strict 4/5 (hanya 15:1 False — tanpa basmalah dan bertatweel); 5/5 sesudah strip tatweel + tanpa-basmalah 15:1. AQC: strip-06ED+06E2+tatweel 5/5; normBOTH 5/5; residu pasca-strip 0 lokus. D-5839/D-6039 HIDUP di 2 lokus (15:1:3 *āyātu* dan 15:1:5 *waqur'ānin* — kedua sumber sepakat U+0621); DIVERGENSI 0 lokus.
7. **Qurano.** Slug `15-al-hijr` mengembalikan 200 untuk kelima ayat; rasio Qurano/Wajiz 0,8780 / 0,9333 / 1,0000 / 0,9362 / 1,0000 (15:3 dan 15:5 sama-norm dengan Wajiz); tidak ada BLEED antar-ayat.
8. **D-1503 tidak berubah.** Frasa unik 2-kata 11, 3-kata 13, total 24; 15:1–15:4 grup 1, 15:5 grup 2 karena identik kata-per-kata dengan 23:43; paralel bermakna antara lain *til'ka āyātu l-kitābi* di 7 ayat (10:1, 12:1, 13:1, 15:1, 26:2, 28:2, 31:2) dan *fasawfa yaʿlamūna* di 6 ayat (15:3, 15:96, 29:66, 37:170, 40:70, 43:89).
9. **Rujukan Tahlili BENAR (3 kutipan).** Tahlili 15:1 mengutip QS 11:1 dan QS 7:1–2; Tahlili 15:2 mengutip QS 6:27; ketiganya terverifikasi terhadap Tanzil. Tahlili 15:4 dan 15:5 parsed identik byte-per-byte (939 kar) karena kedua halaman surahquran memuat pendahuluan tafsir yang sama; teks mentah berbeda sesudah ~940 kar.
10. **D-1472, asbab, qiraat, E8.** D-1472 terjemahan-saja 5/5 strong; teks utuh mentah 4/5 (15:1 gagal karena pendahuluan surah menempel). Asbab nuzul: 2 kandidat TAHAN DRAF (Jalalayn 15:3; Tahlili 15:2). Qiraat: 1 ayat, 1 sub-lokus (Jalalayn 15:2 "dapat dibaca rubbamaa dan rubamaa"). E8 tetap TERBUKA ('malaikat' 0×, 'Jibril' 0×).
