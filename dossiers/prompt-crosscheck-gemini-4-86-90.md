# Prompt Crosscheck Gemini — QS 4:86–90

**Konteks:** Dossier rentang QS 4:86–90 (Juz 5) sudah selesai. Periksa 10 klaim berikut secara independen dari sumber primer (Tanzil, QAC Leeds, Quran.com API v4, AlQuranCloud, hamka02.txt, mishbah2.txt, mishbah2_pdftotext.txt, surahquran). Untuk tiap klaim: COCOK / TIDAK COCOK / TIDAK DAPAT DIVERIFIKASI, beserta bukti (kutipan/angka/URL) dan, bila tidak cocok, nilai yang benar menurut sumber primer.

**Klaim 1 — Jumlah token per ayat.** QS 4:86 = 15 token, 4:87 = 17, 4:88 = 22, 4:89 = 28, 4:90 = 36; total 118. Pemeriksaan naif: 129 token spasi dikurangi 11 tanda waqf mandiri (ۗ 2, ۚ 5, ۞ 1, ۖ 3), tanpa basmalah. Kumulatif: Surah 4 s.d. 4:90 = 1.998; Juz 5 s.d. 4:90 = 1.396; total lab = 11.595 + 29 kata Fatihah.

**Klaim 2 — Akar baru r-k-s.** Satu akar pertama kali muncul di lab pada rentang ini: r-k-s dari *arkasahum* (4:88:7, lema *arkasa*, kata kerja). Setelah rentang ini total akar lab = 625, dengan 615 TERVALIDASI dan 10 DRAF.

**Klaim 3 — Tiga saksi ẓarf baru.** Tiga saksi ẓarf baru dengan nomor berbeda per lokus: saksi 134 (*ḥaythu*, 4:89:21), saksi 135 (*baynakum*, 4:90:6), dan saksi 136 (*wabaynahum*, 4:90:7) — ketiganya berakar (ḥ-y-th / b-y-n) yang TERVALIDASI. Nomor saksi bebas berikutnya adalah 137. Tidak ada *idh* mandiri pada rentang ini, sehingga D-1509 tidak terpicu.

**Klaim 4 — F-334 naik menjadi 55.** Delapan 8-gram bersama antara Wajiz dan Mishbah ditemukan pada rentang ini: tiga pada 4:88, membentuk satu larian 10 kata beruntun "menilai mereka orang-orang yang memperoleh petunjuk Allah atau menciptakan petunjuk" — dan frasa tersebut terdapat di dalam komentar Mishbah ayat 88 (rel 1451/1459/1466), bukan di dalam terjemahannya; lima pada 4:90 — empat di dalam terjemahan Mishbah (rel 195/201/206/299) dan satu di dalam komentarnya (rel 1306). Tidak ada 8-gram bersama pada 4:86, 4:87, dan 4:89. F-334 berubah dari 47 menjadi 55.

**Klaim 5 — Konflik folio Mishbah: tiga seri berlanjut.** Kalibrasi form-feed memberi folio 529/534/535/536/538 untuk AYAT 86 / 87 / 88 / 89 / 90, sedangkan jangkar keras memberi 534/539/540/541/543. Angka marginal cetak yang tampak di pdftotext sama dengan rantai form-feed ditambah 8, terkonfirmasi lagi dengan empat angka: 538 (baris 20509), 539 (baris 20551), 543 (baris 20716), dan 545 (baris 20803). Angka "539" muncul dua kali dengan arti berbeda: sebagai marginal halaman rantai 531 dan sebagai jangkar +5 untuk AYAT 87.

**Klaim 6 — KELOMPOK XI berlanjut; KELOMPOK XII dibuka.** KELOMPOK XI (AYAT 85–100) masih berlanjut sepanjang rentang ini, dan KELOMPOK XII (AYAT 101–104) dibuka pada mentah 1222846. AYAT 91 dibuka pada mentah 1178583, dan sondir blok XI-91 memberi norm 2.360 untuk mentah 1178583–1181000.

**Klaim 7 — Kehadiran terjemahan Mishbah di pdftotext belum final.** Terjemahan Mishbah tr86 (192 kar) ada di pdftotext baris 20482 dan tr88 (343 kar) ada di baris 20732 dan 20735; tr87 (196 kar), tr89 (430 kar), dan tr90 (526 kar) hanya sebagian terkonfirmasi — beberapa frasa tidak ditemukan verbatim, kemungkinan varian OCR. Uji celah primer dengan jendela 50 karakter (teks tanpa spasi) tidak menemukan celah primer baru pada rentang ini: miss terpanjang 250 karakter, semuanya derau OCR.

**Klaim 8 — D-1472.** "Terjemahan Shihab" dan Tafseer Muntakhab cocok kuat (strong) pada kelima ayat 4:86–90, sehingga D-1472 menjadi 324/324. Tidak ada ayat yang cocok verbatim; Muntakhab menambahkan satu karakter penutup pada kelima ayat ("." pada 86/88/89/90, "?" pada 87), sedangkan Shihab berakhir tanpa tanda penutup. Panjang Shihab/Muntakhab dalam karakter: 285/286, 289/290, 680/681, 672/673, dan 804/805.

**Klaim 9 — Batas mushaf baru pada rentang ini.** Ayat 4:86 berada di halaman 91, rukuk 72, hizb 9, rubʿ 36; ayat 4:87 pindah ke halaman 92 (rukuk 72, hizb 9, rubʿ 36 berlanjut); ayat 4:88–90 berada di halaman 92, rukuk 73, hizb 10, rubʿ 37; juz 5 berlanjut. Quran.com API v4 dan AlQuranCloud sepakat 5/5.

**Klaim 10 — Kecocokan AQC–Tanzil tanpa normalisasi.** Setelah strip-U+06ED saja, AlQuranCloud `quran-uthmani` cocok dengan Tanzil pada 4 dari 5 ayat (4:86 gagal karena U+06E2 pada *bitaḥiyyatin*); setelah strip-U+06ED+U+06E2, cocok 5/5 tanpa normalisasi. Normalisasi U+0621→U+0654 satu-arah sisi AQC saja merusak kecocokan pada lima lokus yang kedua sumbernya sudah sepakat memakai U+0621: *shayin* (4:86:14), *sawāan* (4:89:7), *awliyāa* (4:89:11), *jāūkum* (4:90:10), dan *shāa* (4:90:19).
