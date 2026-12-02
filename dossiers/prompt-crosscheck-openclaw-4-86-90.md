# Prompt Crosscheck OpenClaw — QS 4:86–90

**Konteks:** Dossier rentang QS 4:86–90 (Juz 5) sudah selesai. Crosscheck ini memeriksa 10 klaim terpilih secara independen dari sumber primer (Tanzil, QAC Leeds, Quran.com API v4, AlQuranCloud, hamka02.txt, mishbah2.txt, mishbah2_pdftotext.txt, surahquran). Untuk tiap klaim: COCOK / TIDAK COCOK / TIDAK DAPAT DIVERIFIKASI, beserta bukti (kutipan/angka/URL) dan, bila tidak cocok, nilai yang benar menurut sumber primer.

**Klaim 1 — Token.** QS 4:86–90 berjumlah 15/17/22/28/36 = 118 token (dihitung dari Tanzil; 129 token spasi − 11 tanda waqf mandiri − 0 basmalah). Kumulatif Surah 4 s.d. 4:90 = 1.998; Juz 5 s.d. 4:90 = 1.396; total lab = 11.595 + 29 kata Fatihah.

**Klaim 2 — Satu akar baru.** r-k-s (*arkasahum* 4:88:7, lema *arkasa*, V) adalah akar baru di lab (0-hit pola eksak `| r-k-s |` atas seluruh berkas `.md` di `hidden_files`). Total akar lab menjadi 625 (615 TERVALIDASI, 10 DRAF).

**Klaim 3 — Tiga saksi ẓarf baru.** Saksi 134 = *ḥaythu* 4:89:21, saksi 135 = *baynakum* 4:90:6, saksi 136 = *wabaynahum* 4:90:7 (berakar ḥ-y-th / b-y-n TERVALIDASI; nomor baru per lokus). Saksi ẓarf bebas berikutnya 137. Tidak ada *idh* mandiri pada rentang ini, sehingga D-1509 tidak terpicu.

**Klaim 4 — F-334 = 55.** 8-gram bersama Wajiz vs Mishbah pada rentang ini = 8: **3** pada 4:88 — satu larian 10 kata beruntun "menilai mereka orang-orang yang memperoleh petunjuk Allah atau menciptakan petunjuk" — di dalam **KOMENTAR** Mishbah (blok AYAT 88, rel 1451/1459/1466); **5** pada 4:90 — 4 di dalam **TERJEMAHAN** Mishbah (rel 195/201/206/299) dan 1 di dalam **KOMENTAR** (rel 1306). 0 pada 4:86/87/89. Nilai F-334 berubah dari 47 menjadi 55.

**Klaim 5 — Folio Mishbah: tiga seri berlanjut.** Rantai form-feed memberi AYAT 86 → 529, AYAT 87 → 534, AYAT 88 → 535, AYAT 89 → 536, AYAT 90 → 538; seri jangkar keras memberi 534/539/540/541/543. Angka marginal cetak di pdftotext = rantai ff + 8, terkonfirmasi lagi dengan 4 angka: 538 (baris 20509, hal. rantai 530), 539 (baris 20551, hal. 531), 543 (baris 20716, hal. 535), 545 (baris 20803, hal. 537). "539" muncul sekaligus sebagai marginal hal. 531 DAN sebagai jangkar +5 AYAT 87.

**Klaim 6 — KELOMPOK XI berlanjut; KELOMPOK XII dibuka.** KELOMPOK XI (AYAT 85–100) berlanjut sepanjang rentang ini; KELOMPOK XII (AYAT 101–104) dibuka di mentah 1222846. AYAT 91 dibuka mentah 1178583; sondir blok XI-91 norm 2.360 untuk mentah 1178583–1181000.

**Klaim 7 — Kehadiran terjemahan: BELUM final, tidak ada klaim celah.** Terjemahan Mishbah tr86 (192 kar) ADA di pdftotext (baris 20482) dan tr88 (343 kar) ADA (baris 20732, 20735); tr87 (196 kar), tr89 (430 kar), tr90 (526 kar) hanya sebagian terkonfirmasi di pdftotext — beberapa frasa TIDAK ditemukan verbatim (kemungkinan varian OCR). Uji celah primer dengan jendela 50-kar (teks tanpa spasi, pdftotext baris 20477–20921 vs mishbah2.txt): tidak ada celah primer baru — miss terpanjang 250 kar, semuanya derau OCR.

**Klaim 8 — D-1472 = 324/324 strong.** "Terjemahan Shihab" vs Tafseer Muntakhab cocok kuat pada kelima ayat 4:86–90 (319 + 5); verbatim False tiap ayat; Muntakhab +1 karakter penutup pada kelima ayat ("." pada 86/88/89/90; "?" pada 87 — Shihab berakhir tanpa tanda penutup tiap kali). Panjang Shihab/Muntakhab (kar): 285/286, 289/290, 680/681, 672/673, 804/805.

**Klaim 9 — Batas mushaf BARU.** 4:86 halaman **91** / rukuk **72** / hizb 9 / rubʿ 36; **4:87 halaman 92** (rukuk 72 / hizb 9 / rubʿ 36 berlanjut); **4:88–90 halaman 92 / rukuk 73 / hizb 10 / rubʿ 37**; juz 5 berlanjut. Quran.com API v4 dan AlQuranCloud sepakat 5/5.

**Klaim 10 — AQC 5/5 tanpa normalisasi; ilustrasi keempat aturan D-5839/D-6039.** Strip-U+06ED saja memberi 4/5 (4:86 gagal — kata 3 *bitaḥiyyatin*, AQC punya U+06E2 sesudah tanwin kasrah); strip-06ED+06E2 memberi 5/5 — tanpa normalisasi. Normalisasi U+0621→U+0654 satu-arah sisi AQC saja + strip = False pada 86, 89, 90 — merusak lima lokus yang kedua sumbernya sudah sepakat pada U+0621: 86:14 *shayin*, 89:7 *sawāan*, 89:11 *awliyāa*, 90:10 *jāūkum*, 90:19 *shāa*.
