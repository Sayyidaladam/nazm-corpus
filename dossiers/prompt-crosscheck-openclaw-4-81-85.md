# Prompt Crosscheck OpenClaw — QS 4:81–85

**Konteks:** Dossier rentang QS 4:81–85 (Juz 5) sudah selesai. Crosscheck ini memeriksa 10 klaim terpilih secara independen dari sumber primer (Tanzil, QAC Leeds, Quran.com API v4, AlQuranCloud, hamka02.txt, mishbah2.txt, mishbah2_pdftotext.txt, surahquran). Untuk tiap klaim: COCOK / TIDAK COCOK / TIDAK DAPAT DIVERIFIKASI, beserta bukti (kutipan/angka/URL) dan, bila tidak cocok, nilai yang benar menurut sumber primer.

**Klaim 1 — Token.** QS 4:81–85 berjumlah 24/13/30/22/22 = 111 token (dihitung dari Tanzil; 122 token spasi − 11 tanda waqf mandiri − 0 basmalah). Kumulatif Surah 4 s.d. 4:85 = 1.880; Juz 5 s.d. 4:85 = 1.278; total lab = 11.477 + 29 kata Fatihah.

**Klaim 2 — Empat akar baru.** dh-y-ʿ (*adhāʿū* 4:83:8), n-b-ṭ (*yastanbiṭūnahu* 4:83:20), q-w-t (*muqītan* 4:85:22), dan ḥ-r-ḍ (*waḥarriḍi* 4:84:9) adalah akar baru di lab (0-hit pola eksak `| akar |` atas seluruh berkas `.md` di `hidden_files`). Total akar lab menjadi 624 (614 TERVALIDASI, 10 DRAF).

**Klaim 3 — Dua saksi ẓarf baru.** Saksi 132 = *ʿindika* 4:81:6 dan saksi 133 = *ʿindi* 4:82:7 (LOC, berakar ʿ-n-d TERVALIDASI; nomor baru per lokus). Saksi ẓarf bebas berikutnya 134. Tidak ada *idh* pada rentang ini, sehingga D-1509 tidak terpicu.

**Klaim 4 — F-334 = 47.** 8-gram bersama Wajiz vs Mishbah pada rentang ini = 7, semuanya pada 4:83 — satu larian 14 kata beruntun "kepada Rasul dan Ulil Amri di antara mereka, tentulah orang-orang yang ingin mengetahui kebenarannya" — dan frasa itu terdapat di dalam **terjemahan** Mishbah (blok AYAT 83, rel 297), bukan di dalam komentarnya. Nilai F-334 berubah dari 40 menjadi 47.

**Klaim 5 — Folio Mishbah: seri KETIGA.** Rantai form-feed memberi AYAT 82 → 519, AYAT 83 → 521, AYAT 84 → 523, AYAT 85 → 526; seri jangkar keras memberi 520/524/526/528/531. Angka marginal cetak di pdftotext = rantai ff + 8 secara konsisten (513→521, 514→522, 515→523, 526→534, 528→536, 529→537, 530→538, 531→539), dengan jangkar keras baru "534" in-teks di mishbah2.txt (blok AYAT 85, mentah 1146734) dan pdftotext baris 20384 — keduanya di halaman rantai-ff 526.

**Klaim 6 — KELOMPOK XI dibuka.** KELOMPOK X (AYAT 71–84) BERAKHIR di 4:84; KELOMPOK XI (AYAT 85–100) DIBUKA di 4:85, mentah 1145297, teks OCR "KELOMPOK Al (AYAT 85 - 100)"; running header pdftotext "Kelompok XI ayat 85" baris 20385, 20427.

**Klaim 7 — Tidak ada celah terjemahan.** Kelima terjemahan Mishbah (tr81 366 kar, tr82 160 kar, tr83 441 kar, tr84 266 kar, tr85 234 kar) ADA di mishbah2.txt DAN di pdftotext (tr81 pdftotext baris 19977 "sepenuhnja"; tr85 pdftotext baris 20362–20364). Tidak ada celah terjemahan pada rentang ini.

**Klaim 8 — D-1472 = 319/319 strong.** "Terjemahan Shihab" vs Tafseer Muntakhab cocok kuat pada kelima ayat 4:81–85 (314 + 5); verbatim False tiap ayat; Muntakhab +1 "." penutup pada kelima ayat (Shihab berakhir tanpa tanda titik tiap kali). Panjang Shihab/Muntakhab (kar): 470/471, 545/546, 828/829, 434/435, 370/371.

**Klaim 9 — Batas mushaf TIDAK BERUBAH.** Kelima ayat 4:81–85 berada di halaman **91**, rukuk **72**, hizb 9, rubʿ 36, juz 5 — tidak ada batas baru. Quran.com API v4 dan AlQuranCloud sepakat 5/5.

**Klaim 10 — AQC 5/5 tanpa normalisasi; ilustrasi ketiga aturan D-5839/D-6039.** Strip-U+06ED saja memberi 4/5 (4:85 gagal); strip-06ED+06E2 memberi 5/5 — tanpa normalisasi. Normalisasi U+0621→U+0654 satu-arah sisi AQC saja + strip = False pada 82, 83, 85 — merusak tiga lokus yang kedua sumbernya sudah sepakat pada U+0621: 82:3 *l-qur'āna*, 83:2 *jāahum*, 85:21 *shayin*.
