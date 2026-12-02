# Prompt Crosscheck Gemini — QS 4:71–75

**Konteks:** Dossier rentang QS 4:71–75 (Juz 5) sudah selesai. Periksa 10 klaim berikut secara independen dari sumber primer (Tanzil, QAC Leeds, Quran.com API v4, AlQuranCloud, hamka02.txt, mishbah2.txt, surahquran). Untuk tiap klaim: COCOK / TIDAK COCOK / TIDAK DAPAT DIVERIFIKASI, beserta bukti (kutipan/angka/URL) dan, bila tidak cocok, nilai yang benar menurut sumber primer.

**Klaim 1 — Jumlah token per ayat.** QS 4:71 = 10 token, 4:72 = 17, 4:73 = 18, 4:74 = 21, 4:75 = 31; total 97. Pemeriksaan naif: 99 token spasi dikurangi 2 tanda waqf mandiri (۞ di awal 4:74 dan ۚ sesudah kata ke-9 ayat 4:74), tanpa basmalah.

**Klaim 2 — Akar-akar baru.** Tiga akar pertama kali muncul di lab pada rentang ini: th-b-y dari *thubātin* (4:71:7), b-ṭ-ʾ dari *layubaṭṭi-anna* (4:72:4), dan n-f-r dari *fa-infirū*/*infirū* (4:71:6 dan 4:71:9). Setelah rentang ini total akar lab = 616, dengan 606 TERVALIDASI dan 10 DRAF.

**Klaim 3 — Saksi ẓarf *maʿahum*.** Kata *maʿahum* tanpa akar muncul dua kali sebagai saksi ẓarf dengan nomor berbeda per lokus: saksi 127 (4:72:16) dan saksi 128 (4:73:15). Nomor saksi bebas berikutnya adalah 129.

**Klaim 4 — F-334 naik menjadi 36.** Satu 8-gram bersama antara Wajiz dan Mishbah ditemukan pada 4:73 — "seakan-akan belum pernah ada hubungan kasih sayang antara" — dan frasa tersebut terdapat di dalam terjemahan Mishbah ayat 73 (tr73), sehingga F-334 berubah dari 35 menjadi 36.

**Klaim 5 — Konflik folio Mishbah.** Kalibrasi form-feed memberi folio 498/499/501/502 untuk AYAT 71 / 72-73 / 74 / 75, sedangkan jangkar keras memberi 503/504/506/507. Angka "503" dapat ditemukan di dalam `mishbah2.txt` (blok AYAT 71, rel 1477) tepat sebelum running header "Kelompok X ayat 72-73" — selain sebagai footer pdftotext baris 19281.

**Klaim 6 — Hamka salah nomor ayat.** Dalam segmen 71, Hamka dua kali mengutip "Surat al-Anfal ayat 61" untuk ayat tentang persiapan perang (persediaan dan kuda perang). Isi yang dikutip itu sebenarnya QS 8:60; QS 8:61 berbicara tentang condong kepada perdamaian.

**Klaim 7 — Frekuensi akar f-w-z.** Akar f-w-z muncul 29 kali dalam berbagai bentuk di seluruh Qur'an. Bentuk tunggal orang pertama *fa-afūza* hanya muncul sekali, yaitu QS 4:73:16. Kata *fa-āzara-hū* pada QS 48:29 bukan dari akar f-w-z (melainkan ʾ-z-r) dan tidak dihitung.

**Klaim 8 — D-1472.** "Terjemahan Shihab" dan Tafseer Muntakhab cocok kuat (strong) pada kelima ayat 4:71–75, sehingga D-1472 menjadi 309/309. Tidak ada ayat yang cocok verbatim; Muntakhab menambahkan "." penutup pada 4:71, 4:73, 4:74 dan '."' pada 4:72, 4:75.

**Klaim 9 — Batas halaman, rukuk, dan rubʿ.** Pada rentang ini terjadi tiga batas baru: halaman 90 dimulai di ayat 4:75, rukuk 71 dimulai di ayat 4:71, dan rubʿ 36 dimulai di ayat 4:74 (ditandai ۞ di awal ayat). Hizb 9 dan juz 5 berlanjut tanpa perubahan.

**Klaim 10 — Kecocokan AQC–Tanzil pada 4:74.** Setelah strip-U+06ED saja, AlQuranCloud `quran-uthmani` cocok dengan Tanzil pada 4 dari 5 ayat; ayat 4:74 baru cocok setelah normalisasi U+0621→U+0654 per-lokus, karena pada kata *bil-ākhirati* (4:74:9) AQC memakai U+0621 sedangkan Tanzil memakai tatweel+U+0654.
