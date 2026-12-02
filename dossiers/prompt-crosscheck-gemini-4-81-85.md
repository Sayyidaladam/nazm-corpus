# Prompt Crosscheck Gemini — QS 4:81–85

**Konteks:** Dossier rentang QS 4:81–85 (Juz 5) sudah selesai. Periksa 10 klaim berikut secara independen dari sumber primer (Tanzil, QAC Leeds, Quran.com API v4, AlQuranCloud, hamka02.txt, mishbah2.txt, mishbah2_pdftotext.txt, surahquran). Untuk tiap klaim: COCOK / TIDAK COCOK / TIDAK DAPAT DIVERIFIKASI, beserta bukti (kutipan/angka/URL) dan, bila tidak cocok, nilai yang benar menurut sumber primer.

**Klaim 1 — Jumlah token per ayat.** QS 4:81 = 24 token, 4:82 = 13, 4:83 = 30, 4:84 = 22, 4:85 = 22; total 111. Pemeriksaan naif: 122 token spasi dikurangi 11 tanda waqf mandiri (ۖ 5, ۚ 4, ۗ 2), tanpa basmalah. Kumulatif: Surah 4 s.d. 4:85 = 1.880; Juz 5 s.d. 4:85 = 1.278; total lab = 11.477 + 29 kata Fatihah.

**Klaim 2 — Akar-akar baru.** Empat akar pertama kali muncul di lab pada rentang ini: dh-y-ʿ dari *adhāʿū* (4:83:8), n-b-ṭ dari *yastanbiṭūnahu* (4:83:20), q-w-t dari *muqītan* (4:85:22), dan ḥ-r-ḍ dari *waḥarriḍi* (4:84:9). Setelah rentang ini total akar lab = 624, dengan 614 TERVALIDASI dan 10 DRAF.

**Klaim 3 — Saksi ẓarf *ʿinda*/*ʿindika*.** Dua saksi ẓarf baru dengan nomor berbeda per lokus: saksi 132 (*ʿindika*, 4:81:6) dan saksi 133 (*ʿindi*, 4:82:7) — keduanya LOC dan berakar ʿ-n-d yang TERVALIDASI. Nomor saksi bebas berikutnya adalah 134. Tidak ada *idh* pada rentang ini.

**Klaim 4 — F-334 naik menjadi 47.** Tujuh 8-gram bersama antara Wajiz dan Mishbah ditemukan pada 4:83, membentuk satu larian 14 kata beruntun "kepada Rasul dan Ulil Amri di antara mereka, tentulah orang-orang yang ingin mengetahui kebenarannya" — dan frasa tersebut terdapat di dalam terjemahan Mishbah ayat 83 (rel 297), bukan di dalam komentarnya — sehingga F-334 berubah dari 40 menjadi 47.

**Klaim 5 — Konflik folio Mishbah: seri ketiga.** Kalibrasi form-feed memberi folio 519/521/523/526 untuk AYAT 82 / 83 / 84 / 85, sedangkan jangkar keras memberi 520/524/526/528/531. Angka marginal cetak yang tampak di pdftotext sama dengan rantai form-feed ditambah 8, secara konsisten (513→521, 514→522, 515→523, 526→534, 528→536, 529→537, 530→538, 531→539), dan ada jangkar keras baru "534" di dalam teks mishbah2.txt (blok AYAT 85, mentah 1146734) serta di pdftotext baris 20384 — keduanya pada halaman rantai-ff 526.

**Klaim 6 — KELOMPOK XI dibuka di 4:85.** KELOMPOK X (AYAT 71–84) berakhir di ayat 4:84, dan KELOMPOK XI (AYAT 85–100) dibuka di ayat 4:85 pada mentah 1145297, dengan teks OCR "KELOMPOK Al (AYAT 85 - 100)". Running header pdftotext "Kelompok XI ayat 85" muncul di baris 20385 dan 20427.

**Klaim 7 — Semua terjemahan Mishbah ada.** Kelima terjemahan Mishbah pada rentang ini ada di mishbah2.txt dan juga di pdftotext: tr81 (366 kar, pdftotext baris 19977), tr82 (160 kar), tr83 (441 kar), tr84 (266 kar), dan tr85 (234 kar, pdftotext baris 20362–20364). Tidak ada celah terjemahan pada rentang ini.

**Klaim 8 — D-1472.** "Terjemahan Shihab" dan Tafseer Muntakhab cocok kuat (strong) pada kelima ayat 4:81–85, sehingga D-1472 menjadi 319/319. Tidak ada ayat yang cocok verbatim; Muntakhab menambahkan "." penutup pada kelima ayat, sedangkan Shihab berakhir tanpa tanda titik. Panjang Shihab/Muntakhab dalam karakter: 470/471, 545/546, 828/829, 434/435, dan 370/371.

**Klaim 9 — Batas halaman dan rukuk tidak berubah.** Pada rentang ini tidak terjadi batas baru: kelima ayat berada di halaman 91 dan rukuk 72, dengan hizb 9, rubʿ 36, dan juz 5 berlanjut tanpa perubahan. Quran.com API v4 dan AlQuranCloud sepakat 5/5.

**Klaim 10 — Kecocokan AQC–Tanzil tanpa normalisasi.** Setelah strip-U+06ED saja, AlQuranCloud `quran-uthmani` cocok dengan Tanzil pada 4 dari 5 ayat (4:85 gagal); setelah strip-U+06ED+U+06E2, cocok 5/5 tanpa normalisasi. Normalisasi U+0621→U+0654 satu-arah sisi AQC saja merusak kecocokan pada tiga lokus yang kedua sumbernya sudah sepakat memakai U+0621: *l-qur'āna* (4:82:3), *jāahum* (4:83:2), dan *shayin* (4:85:21).
