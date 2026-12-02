# Prompt Crosscheck OpenClaw — QS 4:76–80

**Konteks:** Dossier rentang QS 4:76–80 (Juz 5) sudah selesai. Crosscheck ini memeriksa 10 klaim terpilih secara independen dari sumber primer (Tanzil, QAC Leeds, Quran.com API v4, AlQuranCloud, hamka02.txt, mishbah2.txt, mishbah2_pdftotext.txt, surahquran). Untuk tiap klaim: COCOK / TIDAK COCOK / TIDAK DAPAT DIVERIFIKASI, beserta bukti (kutipan/angka/URL) dan, bila tidak cocok, nilai yang benar menurut sumber primer.

**Klaim 1 — Token.** QS 4:76–80 berjumlah 20/48/36/18/12 = 134 token (dihitung dari Tanzil; 146 token spasi − 12 tanda waqf mandiri − 0 basmalah). Kumulatif Surah 4 s.d. 4:80 = 1.769; Juz 5 s.d. 4:80 = 1.167; total lab = 11.366 + 29 kata Fatihah.

**Klaim 2 — Empat akar baru.** b-r-j (*burūjin* 4:78:8), d-r-k (*yud'rikkumu* 4:78:3), f-q-h (*yafqahūna* 4:78:35), dan sh-y-d (*mushayyadatin* 4:78:9) adalah akar baru di lab (0-hit pola eksak `| akar |` atas seluruh berkas `.md` di `hidden_files`). Total akar lab menjadi 620 (610 TERVALIDASI, 10 DRAF).

**Klaim 3 — Tiga saksi ẓarf baru.** Saksi 129 = *ʿindi* 4:78:16, saksi 130 = *ʿindika* 4:78:24, dan saksi 131 = *ʿindi* 4:78:28 (LOC, berakar ʿ-n-d TERVALIDASI; nomor baru per lokus). Saksi ẓarf bebas berikutnya 132. Tidak ada *idh* pada rentang ini, sehingga D-1509 tidak terpicu.

**Klaim 4 — F-334 = 40.** 8-gram bersama Wajiz vs Mishbah pada rentang ini = 4, semuanya pada 4:79 — satu larian 11-gram beruntun "dari kesalahan dirimu sendiri, karena Kami mengutusmu tidak lain hanya menjadi" — dan frasa itu terdapat di dalam **komentar** Mishbah (blok AYAT 79, rel 1164), bukan di dalam terjemahannya. Nilai F-334 berubah dari 36 menjadi 40.

**Klaim 5 — Folio Mishbah.** Rantai form-feed memberi AYAT 76 → 506, AYAT 78 → 509, AYAT 79 → 512, AYAT 80 → 513; seri jangkar keras memberi 511/514/517/518. Tidak ada jangkar baru pada rentang ini: "51x" 0× di mishbah2.txt blok 76–80 dan 0× di pdftotext baris 19565–20110.

**Klaim 6 — tr77 tidak ada di kedua sumber.** Terjemahan Mishbah ayat 4:77 (tr77) beserta pembuka komentar 77 TIDAK ADA di mishbah2.txt dan TIDAK ADA pula di pdftotext (baris 19565–19689): kata-kata "Tidakkah/Tahanlah/tanganmu/dirikanlah/salat/zakat" 0× di kedua sumber pada wilayah itu. Tag "AYAT 77" juga tidak ada di mishbah2.txt sesudah mentah 1100400 maupun di pdftotext wilayah ini — blok 76-77 adalah blok gabungan asli.

**Klaim 7 — Celah primer baru 3.097 kar.** pdftotext baris 19597–19642 (3.097 kar, norm tanpa header — ekor kutipan Ibrahim 14:22 + uraian setan/khannas 114:4 + hadis Bukhari) hilang dari mishbah2.txt: di mishbah2.txt, sesudah "Berkatalah setan tatkala perkara" (mentah 1102705) hanya ada baris kosong lalu running header "Surah an-Nisd' (4) Kelompok X ayat 77" (mentah 1102763). Kata "khannas" 0× di mishbah2.txt vs 1× di pdftotext.

**Klaim 8 — D-1472 = 314/314 strong.** "Terjemahan Shihab" vs Tafseer Muntakhab cocok kuat pada kelima ayat 4:76–80 (309 + 5); verbatim False tiap ayat; Muntakhab +1 "." penutup pada 4:76/77/80, +1 "?" pada 4:78 (Shihab berakhir tanpa tanda itu), dan +3 pada 4:79 — Muntakhab membungkus seluruh teks dengan tanda kutip, Shihab tidak.

**Klaim 9 — Batas mushaf baru.** Ayat 4:80 berada di halaman **91** (batas 90|91 di 4:80); rukuk **72** (batas 71|72 di 4:77); hizb 9, rubʿ 36, juz 5 berlanjut. Quran.com API v4 dan AlQuranCloud sepakat 5/5.

**Klaim 10 — AQC 4:77 bergabung lewat normalisasi per-lokus.** Strip-U+06ED+U+06E2 saja memberi 4/5 (4:77 tidak cocok); normalisasi U+0621→U+0654 per-lokus pada kata 42 (*wal-ākhiratu*) + strip memberi 5/5 — karena pada lokus itu AQC memakai U+0621 di tempat Tanzil memakai tatweel+U+0654. Normalisasi satu-arah sisi AQC saja MERUSAK kecocokan pada kata 11 (*waātū*), yang kedua sumbernya sudah sepakat pada U+0621.
