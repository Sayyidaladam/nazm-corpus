# Prompt Crosscheck Gemini — QS 8 Al-Anfal 8:41–45

**Tujuan:** verifikasi independen 10 klaim dossier `dossier-al-anfal-8-41-45.md` (rentang 9 dari 15 QS 8). **JANGAN dikirim ke Gemini oleh pekerja rentang — berkas ini hanya prompt yang disiapkan.** Crosscheck adalah bahan perbandingan, BUKAN validasi (aturan §9A 37 standar: saksi AI hanya boleh dikutip berdampingan dengan saksi manusia dan berlabel AI).

**Konteks untuk Gemini:** Kamu adalah asisten peneliti tafsir dan bahasa Arab Qur'an. Periksa setiap klaim di bawah ini terhadap sumber primer yang kamu ketahui (teks Uthmani Tanzil, morfologi QAC Leeds, terjemahan Kemenag/Saheeh, tafsir Jalalayn/Wajiz/Mokhtasar/Tahlili). Jawab per klaim: COCOK / TIDAK COCOK / TIDAK DAPAT DIPERIKSA, dengan alasan dan kutipan sumber bila ada. Jangan mengarang nomor halaman atau nomor hadis.

## Klaim

1. **NTOK dan SHA Tanzil.** Ayat 8:41–45 berjumlah 33 / 35 / 20 / 19 / 12 token = 119 token (8:41 diawali ۞ mandiri yang bukan token kata). SHA-256 teks Arab Tanzil per ayat: 8:41 `32870ce013cc9929a8f7025be5d11ad3e40c11842a70d194b370c78fb01fc63e`; 8:42 `827a9232d5600a42b68b87290373a209fa9bc9ffc1de4b4fd80ef9d760f95ff3`; 8:43 `8a61f7aa0eb7ed12f0195783e244ef886f522847b85f1f51e240fdd41b8410b0`; 8:44 `80756d581ea456fd6dd0c79b518b3a6bd93e0707987d4b1ea29eda9a219e1be2`; 8:45 `bc4ab9877fb059c8792ada137303b16dd1839af4e2739371e8ad656c041192ed`. Periksa: apakah jumlah token per ayat benar, dan apakah teks Arabnya cocok dengan mushaf Uthmani (Tanzil)?

2. **Akar baru q-ṣ-w.** Kata *al-quṣwā* (8:42:7, lema *quṣwā*, ADJ) berasal dari akar q-ṣ-w, dan akar ini BELUM PERNAH muncul di QS 2–7 maupun di rentang QS 8 sebelumnya (8:1–5, 8:21–25, 8:61–65). Periksa: apakah akar q-ṣ-w benar untuk *quṣwā*, dan apakah ada lokus lain dari akar yang sama di QS 2–7 yang kami lewatkan?

3. **Lokus DRAF dan saksi ẓarf.** Ada 11 lokus DRAF: ʾ-l-h (Allah) ×10 (41:7, 41:19, 41:29, 42:18, 42:33, 43:3, 43:15, 44:12, 44:17, 45:9) dan dh-w-y ×1 (43:19 *bidhāti*). Saksi ẓarf baru: 415 *yawma* 41:24, 416 *yawma* 41:26, 417 *asfala* 42:9. Bukan saksi: *idh* 42:1, *idh* 43:1, *wa-idh* 44:1, *idhi* 44:3, *idhā* 45:4 (tanpa akar). Periksa: apakah *yawma* (41:24, 41:26) dan *asfala* (42:9) memang ẓarf (zaman/makan) dengan akar yang sah, dan apakah *idh*/*idhā* di ayat-ayat itu memang tanpa akar?

4. **Batas mushaf dan batas Juz 9/10.** Kelima ayat di halaman 182; rukuk 150 (8:41–44) → 151 (8:45); hizb 19; rubʿ 73; juz 10. **Juz 10 dimulai di 8:41** — Juz 9 berakhir di 8:40. Periksa terhadap mushaf Madinah: apakah 8:41 memang ayat pertama Juz 10, dan apakah halaman/rukuk/hizb/rubʿ di atas benar?

5. **QC v4 dan AQC.** Teks Quran.com (QC) cocok 5/5 sesudah strip tatweel (tatweel QC 7 vs Tanzil 0, di 41:12, 41:13, 42:15, 42:16, 43:11, 43:14, 45:1). AQC cocok 5/5 sesudah strip U+06ED+U+06E2, residu 0. D-5839/D-6039 hidup di 4 lokus: 41:5 *shayin*, 41:18 *āmantum*, 41:32 *shayin*, 45:3 *āmanū* — kedua sumber memakai U+0621 (bukan U+0654). Periksa: apakah keempat kata itu memang memakai hamzah di atas alif (U+0621) dalam mushaf Uthmani, bukan hamzah di atas ya (U+0654)?

6. **Qurano.** Qurano (slug `8-al-anfal`) memuat kelima ayat dengan rasio difflib kata vs Wajiz 0,9514 / 0,9543 / 0,9712 / 0,9647 / 0,9605; selisih hanya spasi/tanda baca. Periksa: apakah teks Qurano untuk 8:41–45 memang identik dengan Wajiz kecuali spasi/tanda baca, dan apakah ada perbedaan isi yang kami lewatkan (mis. Qurano 8:42 menulis "benarbenar" tanpa spasi)?

7. **Paralelisme.** Frasa *liyaqḍiya l-lahu amran kāna mafʿūlan* (4 kata) muncul di 8:42 dan 8:44; *yawma l-taqā l-jamʿāni* (8:41) juga di 3:155 dan 3:166; rantai ganimah 8:41 (*walilrrasūli walidhī l-qur'bā wal-yatāmā wal-masākīni*) juga di 59:7; *ʿalīmun bidhāti l-ṣudūri* (8:43) muncul di 12 ayat. Periksa: apakah paralel-paralel ini benar, dan apakah ada paralel penting lain di rentang ini yang kami lewatkan?

8. **Rujukan dan asbab Tahlili.** Tahlili 8:41 menyatakan ayat ini "diturunkan terkait dengan Perang Badar dan merupakan ayat pertama tentang pembagian harta rampasan perang sesudah Perang Badar", dengan riwayat Bukhari dari Mut'im bin Jubair tentang Bani Hasyim/Bani Muṭṭalib vs Bani Abdi Syams/Bani Naufal. Jalalayn 8:44 merujuk surah Ali Imran (jumlah musuh tampak dua kali lipat) tanpa nomor ayat. Periksa: apakah riwayat Bukhari dari Mut'im bin Jubair tentang pembagian ganimah ini memang ada, dan apakah rujukan Ali Imran yang dimaksud Jalalayn adalah 3:13?

9. **D-1472.** Terjemahan Shihab/Muntakhab surahquran cocok kuat (strong) 5/5, baik atas bagian terjemahan saja maupun teks utuh; 8:45 memuat catatan kaki "( 1)" 2× (terjemahan 392 kar, utuh 939/940 kar). Periksa: apakah isi terjemahan Shihab/Muntakhab untuk 8:41–45 memang saling cocok dan cocok dengan terjemahan Kemenag 2019 (R33) secara substansi?

10. **Qiraat dan E8.** Jalalayn 8:42 mencatat huruf ʿain *al-ʿudwah* "boleh dibaca damah dan boleh dibaca kasrah" (tanpa nama qari). E8 tetap terbuka: 'malaikat' disebut 1× di Jalalayn 8:41 (perantara wahyu, bukan ujaran) dan 1× di Tahlili 8:44 (bantuan di Badar, bukan ujaran); 'Jibril' 0×. Periksa: apakah bacaan damah/kasrah pada *al-ʿudwah* memang dikenal dalam qiraat, dan apakah ada ujaran malaikat di 8:41–45 yang kami lewatkan?
