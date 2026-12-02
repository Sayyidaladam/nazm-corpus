# Prompt Crosscheck Gemini — QS 4:76–80

**Konteks:** Dossier rentang QS 4:76–80 (Juz 5) sudah selesai. Periksa 10 klaim berikut secara independen dari sumber primer (Tanzil, QAC Leeds, Quran.com API v4, AlQuranCloud, hamka02.txt, mishbah2.txt, mishbah2_pdftotext.txt, surahquran). Untuk tiap klaim: COCOK / TIDAK COCOK / TIDAK DAPAT DIVERIFIKASI, beserta bukti (kutipan/angka/URL) dan, bila tidak cocok, nilai yang benar menurut sumber primer.

**Klaim 1 — Jumlah token per ayat.** QS 4:76 = 20 token, 4:77 = 48, 4:78 = 36, 4:79 = 18, 4:80 = 12; total 134. Pemeriksaan naif: 146 token spasi dikurangi 12 tanda waqf mandiri (ۖ 6, ۚ 4, ۗ 2), tanpa basmalah. Kumulatif: Surah 4 s.d. 4:80 = 1.769; Juz 5 s.d. 4:80 = 1.167; total lab = 11.366 + 29 kata Fatihah.

**Klaim 2 — Akar-akar baru.** Empat akar pertama kali muncul di lab pada rentang ini: b-r-j dari *burūjin* (4:78:8), d-r-k dari *yud'rikkumu* (4:78:3), f-q-h dari *yafqahūna* (4:78:35), dan sh-y-d dari *mushayyadatin* (4:78:9). Setelah rentang ini total akar lab = 620, dengan 610 TERVALIDASI dan 10 DRAF.

**Klaim 3 — Saksi ẓarf *ʿinda*/*ʿindika*.** Tiga saksi ẓarf baru dengan nomor berbeda per lokus: saksi 129 (*ʿindi*, 4:78:16), saksi 130 (*ʿindika*, 4:78:24), dan saksi 131 (*ʿindi*, 4:78:28) — semuanya LOC dan berakar ʿ-n-d yang TERVALIDASI. Nomor saksi bebas berikutnya adalah 132. Tidak ada *idh* pada rentang ini.

**Klaim 4 — F-334 naik menjadi 40.** Empat 8-gram bersama antara Wajiz dan Mishbah ditemukan pada 4:79, membentuk satu larian 11-gram beruntun "dari kesalahan dirimu sendiri, karena Kami mengutusmu tidak lain hanya menjadi" — dan frasa tersebut terdapat di dalam komentar Mishbah ayat 79 (rel 1164), bukan di dalam terjemahannya — sehingga F-334 berubah dari 36 menjadi 40.

**Klaim 5 — Konflik folio Mishbah.** Kalibrasi form-feed memberi folio 506/509/512/513 untuk AYAT 76 / 78 / 79 / 80, sedangkan jangkar keras memberi 511/514/517/518. Tidak ada jangkar baru pada rentang ini: pola "51x" tidak muncul sama sekali di mishbah2.txt blok 76–80 maupun di pdftotext baris 19565–20110.

**Klaim 6 — Terjemahan Mishbah 4:77 hilang.** Terjemahan ayat 4:77 beserta pembuka komentarnya tidak ada di mishbah2.txt dan juga tidak ada di pdftotext (baris 19565–19689). Kata-kata "Tidakkah", "Tahanlah", "tanganmu", "dirikanlah", "salat", "zakat" tidak muncul sama sekali di kedua sumber pada wilayah itu, dan tag "AYAT 77" pun tidak ada — blok 76-77 adalah blok gabungan asli.

**Klaim 7 — Celah primer baru di Mishbah.** Sebanyak 3.097 karakter (norm, tanpa header) yang ada di pdftotext baris 19597–19642 — ekor kutipan Ibrahim 14:22 serta uraian tentang setan, khannas (QS 114:4), dan hadis Bukhari — hilang dari mishbah2.txt. Di mishbah2.txt, teks melompat dari "Berkatalah setan tatkala perkara" (mentah 1102705) langsung ke running header "Kelompok X ayat 77" (mentah 1102763). Kata "khannas" muncul 0× di mishbah2.txt dan 1× di pdftotext.

**Klaim 8 — D-1472.** "Terjemahan Shihab" dan Tafseer Muntakhab cocok kuat (strong) pada kelima ayat 4:76–80, sehingga D-1472 menjadi 314/314. Tidak ada ayat yang cocok verbatim; Muntakhab menambahkan "." penutup pada 4:76, 4:77, 4:80, "?" pada 4:78, dan tiga karakter pada 4:79 karena membungkus seluruh teks dengan tanda kutip.

**Klaim 9 — Batas halaman dan rukuk.** Pada rentang ini terjadi dua batas baru: halaman 91 dimulai di ayat 4:80, dan rukuk 72 dimulai di ayat 4:77. Hizb 9, rubʿ 36, dan juz 5 berlanjut tanpa perubahan. Quran.com API v4 dan AlQuranCloud sepakat 5/5.

**Klaim 10 — Kecocokan AQC–Tanzil pada 4:77.** Setelah strip-U+06ED+U+06E2 saja, AlQuranCloud `quran-uthmani` cocok dengan Tanzil pada 4 dari 5 ayat; ayat 4:77 baru cocok setelah normalisasi U+0621→U+0654 per-lokus pada kata *wal-ākhiratu* (lokus QAC 42), karena pada lokus itu AQC memakai U+0621 sedangkan Tanzil memakai tatweel+U+0654. Normalisasi satu-arah sisi AQC saja merusak kecocokan pada kata *waātū* (lokus 11), yang kedua sumbernya sudah sepakat memakai U+0621.
