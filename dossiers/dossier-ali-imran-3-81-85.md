# Dossier Ali 'Imran — QS 3:81–85

**Rentang:** QS 3:81–85 (5 ayat). **Butir DRAF:** D-3345–D-3419 (75 butir, §7).
**Status dossier:** SELESAI, terverifikasi koordinator 2026-12-01.
**Berkas kerja:** `analisis-teks-3-81-85.py` + `analisis-teks-3-81-85.json` / `-posisi.json` (teks), `fetch-3-81-85-qac.py` + `qac-3-81-85/` (96 halaman morfologi) + `parse-qac-3-81-85.py` / `morph-rows-3-81-85.json` (anotasi), `bayna-3-81-85.py` / `.json` (Bayna), `fetch-3-81-85.py` + `qc-3-81-85/` + `aqc-3-8{1..5}.json` (QC/AQC), `analisis-tafsir-3-81-85.py` / `.txt` + `hamka-3-81-85-segments.json` / `.txt` + `mishbah-3-81-85-segments.json` / `.txt` + `surahquran-3-81-85-parsed.json` (tafsir), `paralel-3-81-85.py` / `.txt`, `banding-3-81-85.py` / `.txt`.

## Ringkasan eksekutif

- **Rentang: 3:81–85, 5 ayat.** Token: **96** (3:81 = 33; 3:82 = 7; 3:83 = 14; 3:84 = 29; 3:85 = 13). QAC = Quran.com API v4 (kata saja) = Bayna.co = Tanzil = 96, selisih 0. **Kumulatif Surah 3 s.d. 3:85 = 1.477 token; Juz 3 = 2.522 token; total lab 7.593 token + 29 kata Fatihah**. Token spasi mentah 99 − 3 tanda mandiri = 96. 3:81 ayat terpanjang rentang ini (33 token, 322 kar); 3:82 ayat terpendek rentang ini (7 token, 64 kar). Tanda mandiri rentang ini 3 (ۚ×2 + ۖ×1, semuanya 3:81).
- **Teks Arab 5/5 byte-identik Tanzil** (SHA-256 per ayat dihitung programatis dari berkas Tanzil). Syaddah 23, dagger 19, waslah 14, maddah 9, U+06DF 3, U+0654 1 (3:85:11 `al-ākhirati`), tatweel 2, U+06E2 0, U+06E5 3, U+06E6 1, U+06E7 1, U+06ED 0, U+06D5 0. **Tidak ada codepoint baru vs Surah 2.** U+06E5 kumulatif Surah 3 **NAIK 12 → 15** (3:81:19, 3:83:5, 3:84:28); U+06E2 tetap 16; **U+0654 MUNCUL KEMBALI: 1 di rentang ini** (3:85:11). Quran.com `text_uthmani` strict 0/5 (keempat-lima ayat berbeda hanya oleh tatweel; 10 sisipan tatweel pada 10 kata), 5/5 setelah strip tatweel; seri Surah 3: 22/85. AlQuranCloud `quran-uthmani` 1/5 (3:82; tambahan mīm kecil ×8 — U+06E2 ×3 sesudah kasratan dan U+06ED ×5 sesudah fathatan/dammatan — plus 2 substitusi: 3:81:5 tatweel+U+06E7 → U+06E6; 3:85:11 tatweel+U+0654 → U+0621). Bayna.co **200**; tombol 33/7/14/29/13 = QAC 5/5, tanpa pemecahan kata.
- **Akar baru: 0 (nol). Total akar lab TETAP 502 (492 TERVALIDASI, 10 DRAF).** Rentang: 37 akar berkonten berbeda, 41 lema (3 akar berlema >1: sh-h-d 2, b-gh-y 2, s-l-m 3); lokus DRAF 4 (ʾ-l-h ×3, ʾ-kh-r ×1). Komposisi: **54 berkonten (50 T + 4 D) + 36 fungsi + 6 nama diri = 96**. Verifikasi keberadaan: **37/37 akar HIT** pola eksak `| akar |` atas 554 berkas `.md` di `hidden_files` (hit terkecil: ʾ-ṣ-r 4, q-r-r 5, s-b-ṭ 7, kh-s-r 9 — semuanya tercatat TERVALIDASI di dossier-dossier lama: q-r-r 2:84:13, ʾ-ṣ-r 2:286:24, s-b-ṭ 2:136:14, kh-s-r 2:27:20).
- **Ẓarf: SATU saksi baru (DIKUNCI koordinator 2026-12-01, §9.2 butir 3) — saksi 88 = *baʿda* 3:82:3 (T).** Saksi bebas berikutnya **89**. Lokus baru saksi lama: *maʿakum* 3:81:16 dan 3:81:31 = lokus baru saksi 22 (preseden *maʿa* 2:153:9); *bayna* 3:84:24 = lokus baru saksi 72 (preseden bayna). *wa-idh* 3:81:1 (T tanpa akar → fungsi) **TIDAK dinomori** — mengikuti putusan *idh* 3:80:11 (D-1509 tetap TAHAN DRAF, §11 B5).
- **Batas mushaf BARU — DUA:** halaman **61 dibuka 3:84** dan rukuk **50 dibuka 3:81**. Rubʿ 24 berlanjut (dibuka 3:75); tidak ada ۞ baru. Waqf kumulatif Tanzil s.d. 3:85 = 575 (ۖ192/ۗ147/ۚ199/ۙ6/ۘ4/ۛ4/۞23; delta ۖ+1, ۚ+2).
- **Lubang Bimas berlanjut (ketujuh belas kalinya):** API 403, shell Angular 4.999 byte (ukuran sama persis dengan lubang ke-13/14/15/16). Terjemahan 2019, latin, catatan kaki, waqf 3:81–85 TIDAK TERSEDIA (kosong, bukan DRAF-dari-payload). Catatan kaki terakhir terverifikasi tetap no. 86 (3:13).
- **Tafsir SEIMBANG 5/5.** Hamka 5/5 (total 20.438 kar; 3:85 terpanjang 9.490 kar; sampah OCR 1.723 kar — derau kecil 43 kar di segmen 81 + kolom mushaf 86–91 1.680 kar di segmen 85, bersih ≈ 18.715 kar; rantai offset tersambung dari segmen 80 di 337158; TIDAK ADA label `(pangkal ayat 82)` maupun `(pangkal ayat 85)` di wilayah Surah 3), Mishbah 5/5 (total blok distinct 16.917 kar; blok gabungan 81–82 + 83, 84, 85 berdiri sendiri), tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5. **Struktur blok Mishbah DIKOREKSI terhadap dossier 3:76–80 §5.2:** ayat 80 punya blok sendiri "AYAT 80" (baris 7068–7123) dan 81–82 blok terpisah "Kelompok III ayat 81-82" (baris 7124–7233) — bukan satu blok 80–82. **Pola equran menghilangkan matn Arab KEMBALI** — 3:84: 254 kar (kutipan QS 4:163). **Pola ringkas–Mishbah (F-334): 0/5 setelah adjudikasi** (mentah 3/5 — ketiga 8-gram bersama pada 3:84 semuanya render ayat itu sendiri, bukan komentar Mishbah; preseden adjudikasi 3:41–45); ringkas = Wajiz verbatim 5/5 (selisih hanya artefak pemenggalan baris qurano). **D-1472 kini 119/119** (114+5 — hanya artefak tepi `.`/`."` dan gaya apostrof yang sudah dikenal; tidak ada pola selisih baru).
- **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi** di 3:47–3:85 (TERBUKA) — "malaikat" yang muncul (Mishbah blok 81–82 ×2, dalam satu frasa "malaikat-malaikat") adalah kutipan isi 3:80, bukan ujaran malaikat 3:47.
- **Asbab baru — SATU, MASUK DRAF** (§9.2 butir 5): **3:85** (Jalalayn ekor 3:84: "Ayat berikut diturunkan mengenai orang-orang yang murtad dan menggabungkan diri dengan orang-orang kafir"). Tidak ada klaim asbab baru untuk 3:81–3:84. Temuan rujukan: Mishbah 3:85 merujuk "QS. al-Baqarah [2]: 17" untuk hukum murtad — **diduga salah cetak/OCR, yang benar 2:217** (DRAF, preseden D13/D14); Mishbah 3:84 menulis "Pada ayat 82 ini" — **diduga salah cetak/OCR** (DRAF).
- **Paralelisme: D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Paralel frasa baru: `akhadha Allāhu mīthāqa` 3/3 (3:81, 3:187, 5:12); `limā maʿakum` 3/3 (2:41, 3:81, 4:47); `mina al-shāhidīn` 4/4; `fa-ulāʾika humu al-fāsiqūn` 3/3 (3:82, 5:47, 24:55); `ṭawʿan wa-karhan` 2/2 (3:83, 13:15); `wa-mā ūtiya Mūsā wa-ʿĪsā` 2/2 dan `lā nufarriqu bayna aḥadin minhum` 2/2 — keduanya dengan 2:136 (3:84 sejajar 2:136); `wa-naḥnu lahu muslimūn` 4/4; `wa-huwa fī al-ākhirati` 2/2 (3:85, 5:5); `mina al-khāsirīn` 10/10; `fī al-ākhirati` 24/24 dikonfirmasi ulang.
- **75 butir DRAF baru D-3345–D-3419** (§7 sekuensial).

## §1 — Metadata

| Butir | Isi |
|---|---|
| Rentang | QS 3:81–85 (5 ayat) |
| Juz | Juz 3 berlanjut (3:1–92) |
| Token | 96 (33/7/14/29/13) |
| Kumulatif Surah 3 | 1.477 (1.381 s.d. 3:80 + 96) |
| Kumulatif Juz 3 | 2.522 (2.426 + 96) |
| Total lab | 7.593 token + 29 kata Fatihah (7.497 + 96) |
| Akar lab | 502 (492 TERVALIDASI, 10 DRAF) — TIDAK BERUBAH (0 akar baru) |
| Akar rentang | 37 berbeda, 41 lema (34 T + 3 D) |
| Lokus DRAF | 4 (ʾ-l-h ×3, ʾ-kh-r ×1) |
| Nama diri | 6 (Ibrāhīm, Ismāʿīl, Isḥāq, Yaʿqūb, Mūsā, ʿĪsā — semua 3:84) |
| Saksi ẓarf baru | 1 — saksi 88 *baʿda* 3:82:3 (DIKUNCI); saksi bebas berikutnya 89 |
| Halaman mushaf | 61 DIBUKA 3:84 (60 berakhir 3:83) |
| Rukuk | 50 DIBUKA 3:81 (49 berakhir 3:80) |
| Rubʿ / hizb | 24 (hizb 6) berlanjut (dibuka 3:75) |
| Catatan kaki terakhir terverifikasi | no. 86 (3:13) |
| Bimas | GAGAL ke-17 (403 + shell Angular 4.999 byte) — 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Tafsir | Hamka 5/5, Mishbah 5/5 (blok gabungan 81–82), tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5 |
| F-334 | 0/5 setelah adjudikasi (mentah 3/5 pada 3:84 — ketiganya render ayat); ringkas = Wajiz verbatim 5/5 |
| D-1472 | 119/119 (114+5) |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah) |
| Nomor D berikutnya | D-3420 |

## §2 — Standar edisi

Sama seperti dossier 3:76–80 dan seluruh seri Ali 'Imran (standar-korpus.md): teks Arab dari berkas Tanzil Uthmani v1.1 yang diunduh (SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — terverifikasi cocok sesi ini); morfologi QAC Leeds `wordmorphology.jsp` disilang Quran.com API v4 dan Bayna.co; terjemahan Kemenag 2019 dari bacaan langsung Bimas (GAGAL — lubang ke-17, lihat §3.4); Inggris Saheeh International (Quran.com resource 20); transliterasi SKB 1987; tafsir Hamka/Quraish Shihab/Kemenag diringkas kata-kata sendiri; **uraian kosong TIDAK BOLEH diisi dari tafsir lain**; qiraat selain Hafs seluruhnya DRAF; rasm Utsmani lapis utama, imla'i belum diputuskan; klasifikasi ẓarf per lokus dari halaman morfologi QAC; definisi token = token QAC; tanda waqf mandiri bukan token (D-62); **semua nomor lokus memakai penomoran kata QAC, BUKAN penomoran spasi-mentah**. Putusan validasi 2026-12-01 (standar-korpus.md §11) dipatuhi: A1–A10/A12 TAHAN DRAF (ʾ-l-h ×3 dan ʾ-kh-r ×1 pada rentang ini tetap DRAF, tidak diputus); A11 cakupan ṣ-l-w (DRAF hanya lema *aṣ-ṣalāh* — tidak ada lokus ṣ-l-w pada rentang ini, tidak terpicu); B1 D-48 tetap KONFLIK; B2 tolak konsolidasi saksi ʿinda (diterapkan §9.2 butir 3 sebagai prinsip per-lokus — *baʿda* 3:82:3 mendapat nomor baru 88, bukan lokus saksi 87); B3 terima n-d-y untuk 2:171:12 (tidak ada lokus *nidāʾ* pada rentang ini); B4 *kullamā* TAHAN DRAF untuk 2:87:17/2:100:1 (tidak ada lokus *kullamā* pada rentang ini); B5 D-1509 TAHAN DRAF (diterapkan §9.2 butir 4 — *wa-idh* 3:81:1 tanpa nomor); C semua asbab TAHAN DRAF sampai verifikasi primer (asbab 3:85 masuk DRAF, tidak diputus); F4 penilaian koordinator Juz 3 diterima, klausul f-ʾ-y MOOT (tidak ada lokus f-ʾ-y pada rentang ini); F5 F-334 DITERIMA sebagai temuan lab (ringkas = Wajiz verbatim); E8 ujaran malaikat 3:47 tetap TERBUKA.

## §3 — Teks dan terjemahan

### §3.1 — Teks Arab (Tanzil, verbatim) dan hitungan token

Berkas Tanzil `hidden_files/tanzil/quran-uthmani-txt2.txt` terverifikasi SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (cocok) sebelum ekstraksi. Teks di bawah ini diekstrak programatis dari berkas itu, bukan disalin dari web.

**3:81** — وَإِذْ أَخَذَ ٱللَّهُ مِيثَٰقَ ٱلنَّبِيِّـۧنَ لَمَآ ءَاتَيْتُكُم مِّن كِتَٰبٍ وَحِكْمَةٍ ثُمَّ جَآءَكُمْ رَسُولٌ مُّصَدِّقٌ لِّمَا مَعَكُمْ لَتُؤْمِنُنَّ بِهِۦ وَلَتَنصُرُنَّهُۥ ۚ قَالَ ءَأَقْرَرْتُمْ وَأَخَذْتُمْ عَلَىٰ ذَٰلِكُمْ إِصْرِى ۖ قَالُوٓا۟ أَقْرَرْنَا ۚ قَالَ فَٱشْهَدُوا۟ وَأَنَا۠ مَعَكُم مِّنَ ٱلشَّٰهِدِينَ

**3:82** — فَمَن تَوَلَّىٰ بَعْدَ ذَٰلِكَ فَأُو۟لَٰٓئِكَ هُمُ ٱلْفَٰسِقُونَ

**3:83** — أَفَغَيْرَ دِينِ ٱللَّهِ يَبْغُونَ وَلَهُۥٓ أَسْلَمَ مَن فِى ٱلسَّمَٰوَٰتِ وَٱلْأَرْضِ طَوْعًا وَكَرْهًا وَإِلَيْهِ يُرْجَعُونَ

**3:84** — قُلْ ءَامَنَّا بِٱللَّهِ وَمَآ أُنزِلَ عَلَيْنَا وَمَآ أُنزِلَ عَلَىٰٓ إِبْرَٰهِيمَ وَإِسْمَٰعِيلَ وَإِسْحَٰقَ وَيَعْقُوبَ وَٱلْأَسْبَاطِ وَمَآ أُوتِىَ مُوسَىٰ وَعِيسَىٰ وَٱلنَّبِيُّونَ مِن رَّبِّهِمْ لَا نُفَرِّقُ بَيْنَ أَحَدٍ مِّنْهُمْ وَنَحْنُ لَهُۥ مُسْلِمُونَ

**3:85** — وَمَن يَبْتَغِ غَيْرَ ٱلْإِسْلَٰمِ دِينًا فَلَن يُقْبَلَ مِنْهُ وَهُوَ فِى ٱلْـَٔاخِرَةِ مِنَ ٱلْخَٰسِرِينَ

| Ayat | Token | Karakter | Byte | SHA-256 |
|---|---|---|---|---|
| 3:81 | 33 | 322 | 609 | `e6d688f6b7aa1ec0560018fd9826b67518d6e2b2505dd5f541b67f91160929b0` |
| 3:82 | 7 | 64 | 122 | `40271d601c45ce38f55887788d67f2a75e4cfd39838cdaff3c86430fa6fe4e37` |
| 3:83 | 14 | 127 | 241 | `d96174c3c5cad2dbf7b8808d5c5ce6bab5ac0b29e6d38a8fa2258f834c1029da` |
| 3:84 | 29 | 268 | 508 | `97211d9ccd07813dbe7c266e3f0258f181aa29733268888b1dfd6eb584212834` |
| 3:85 | 13 | 107 | 202 | `7ca2d749633f8930589293cd0bae8714bc03eb3833f77647d7e15ac5f75af021` |

**Total rentang: 96 token** (33 + 7 + 14 + 29 + 13). **Kumulatif Surah 3 s.d. 3:85 = 1.477 token** (1.381 s.d. 3:80 + 96). **Kumulatif Juz 3 = 2.522 token** (2.426 + 96). **Total lab = 7.593 token + 29 kata Fatihah** (7.497 + 96). 3:81 ayat terpanjang rentang ini (33 token, 322 kar); 3:82 ayat terpendek rentang ini (7 token, 64 kar). Tanda mandiri rentang ini: 3:81 ۚ×2 (sesudah kata QAC #19 dan #27) + ۖ×1 (sesudah kata QAC #25) — total 3 tanda mandiri (3 waqf, 0 penanda hizb ۞).

| Ayat | QAC | Token spasi mentah Tanzil | Tanda mandiri (bukan token) | Selisih QAC vs naif |
|---|---|---|---|---|
| 3:81 | 33 | 36 | 3 (ۚ×2, ۖ×1) | 0 |
| 3:82 | 7 | 7 | 0 | 0 |
| 3:83 | 14 | 14 | 0 | 0 |
| 3:84 | 29 | 29 | 0 | 0 |
| 3:85 | 13 | 13 | 0 | 0 |
| **Total** | **96** | **99** | **3** | **0** |

Selisih token spasi mentah (99) vs QAC (96) = 3, sepenuhnya dijelaskan 3 tanda mandiri. QAC = kata berjenis `word` pada array `words` Quran.com API v4 (33/7/14/29/13 — kata berjenis `end` di akhir tiap ayat dikeluarkan, konvensi yang sama seperti rentang sebelumnya); Bayna.co (tombol 33/7/14/29/13 = QAC 5/5 — lihat §3.8; tanpa pemecahan kata pada rentang ini). Hitung naif atas seluruh Surah 3 s.d. 3:85: 1.566 token spasi − 85 tanda mandiri − 4 kata basmalah 3:1 (D-2086) = **1.477** — cocok dengan kumulatif (dihitung ulang sesi ini dari berkas Tanzil).

### §3.2 — Syaddah, tatweel, dan codepoint khusus (Tanzil)

**Syaddah 23; dagger-alif 19; waslah 14; maddah 9; sukun bundar U+06DF 3; hamzah-di-atas U+0654 1; tatweel 2; U+06E2 0; U+06E5 3; U+06E6 1; U+06E7 1; U+06ED 0; tanwin fathatan 3, dammatan 2, kasratan 3; sukun U+0652 49.** Per ayat (nomor kata = penomoran QAC — diverifikasi programatis dari berkas Tanzil, `analisis-teks-3-81-85-posisi.json`):

- **3:81** — syaddah 12 (kata QAC #3 `l-lahu`, #5 `l-nabiyīna`×2, #8 `min`, #11 `thumma`, #14 `muṣaddiqun`×2, #15 `limā`, #17 `latuʾminunna`, #19 `walatanṣurunnahu`, #32 `mina`, #33 `l-shāhidīna`), dagger 5 (kata #4 `mīthāqa`, #9 `kitābin`, #23 `ʿalā`, #24 `dhālikum`, #33), waslah 4 (kata #3, #5, #29 `fa-ishʾhadū`, #33), maddah 3 (kata #6 `lamā`, #12 `jāakum`, #26 `qālū`), sukun 16 (kata #1 `wa-idh`, #7 `ātaytukum`, #10 `waḥikʾmatin`, #12, #16 `maʿakum`, #17, #21 `a-aqrartum`×3, #22 `wa-akhadhtum`×2, #24, #25 `iṣʾrī`, #27 `aqrarnā`×2, #29), U+06DF 2 (kata #26, #29), tatweel 1 (kata #5), dammatan 2 (kata #13 `rasūlun`, #14), kasratan 2 (kata #9, #10), U+06E5 1 (kata #19), U+06E6 1 (kata #18 `bihi`), U+06E7 1 (kata #5).
- **3:82** — syaddah 1 (kata #2 `tawallā`), dagger 4 (kata #2, #4 `dhālika`, #5 `fa-ulāika`, #7 `l-fāsiqūna`), waslah 1 (kata #7), maddah 1 (kata #5), sukun 2 (kata #3 `baʿda`, #7), U+06DF 1 (kata #5).
- **3:83** — syaddah 2 (kata #3 `l-lahi`, #9 `l-samāwāti`), dagger 2 (kata #9×2), waslah 3 (kata #3, #9, #10 `wal-arḍi`), maddah 1 (kata #5 `walahu`), sukun 9 (kata #1 `afaghayra`, #4 `yabghūna`, #6 `aslama`, #10×2, #11 `ṭawʿan`, #12 `wakarhan`, #13 `wa-ilayhi`, #14 `yurʾjaʿūna`), fathatan 2 (kata #11, #12), U+06E5 1 (kata #5).
- **3:84** — syaddah 8 (kata #2 `āmannā`, #3 `bil-lahi`, #19 `wal-nabiyūna`×2, #21 `rabbihim`×2, #23 `nufarriqu`, #26 `minʾhum`), dagger 6 (kata #9 `ʿalā`, #10 `ibʾrāhīma`, #11 `wa-isʾmāʿīla`, #12 `wa-isʾḥāqa`, #17 `mūsā`, #18 `waʿīsā`), waslah 3 (kata #3, #14 `wal-asbāṭi`, #19), maddah 4 (kata #4 `wamā`, #7 `wamā`, #9, #15 `wamā`), sukun 14 (kata #1 `qul`, #6 `ʿalaynā`, #10, #11, #12, #13 `wayaʿqūba`, #14×2, #21, #24 `bayna`, #26×2, #27 `wanaḥnu`, #29 `musʾlimūna`), kasratan 1 (kata #25 `aḥadin`), U+06E5 1 (kata #28 `lahu`).
- **3:85** — dagger 2 (kata #4 `l-isʾlāmi`, #13 `l-khāsirīna`), waslah 3 (kata #4, #11 `l-ākhirati`, #13), sukun 8 (kata #2 `yabtaghi`, #3 `ghayra`, #4×2, #7 `yuqʾbala`, #8 `minʾhu`, #11, #13), **U+0654 1 (kata #11 `l-ākhirati`)**, tatweel 1 (kata #11), fathatan 1 (kata #5 `dīnan`).

**Tidak ada codepoint baru vs Surah 2** (himpunan codepoint rentang ini ⊆ himpunan Surah 2 — diverifikasi programatis atas seluruh 6.236 baris Tanzil). U+06D5 di teks Tanzil rentang ini = 0; **U+06D5 = 0 di seluruh berkas Tanzil** (dihitung ulang sesi ini). Daftar Bimas "3:4:6 (berikutnya 3:49, 3:97)" tetap DRAF sisi Bimas — **3:49 tetap TIDAK TERVERIFIKASI** karena Bimas tidak terbaca (sisi Tanzil 3:49 = 0). U+06E2 = 0 di Tanzil rentang ini; kumulatif Surah 3 s.d. 3:85 tetap 16 (s.d. 3:80 = 16). U+06E5 = 3 di Tanzil rentang ini (3:81:19 `walatanṣurunnahu`, 3:83:5 `walahu`, 3:84:28 `lahu`); **kumulatif Surah 3 s.d. 3:85 NAIK 12 → 15** (s.d. 3:80 = 12). **U+0654 MUNCUL KEMBALI: 1 di rentang ini** (3:85:11 `al-ākhirati`) — satu-satunya U+0654 pada rentang ini; kumulatif Surah 3 tidak dihitung sesi ini selain catatan ini.

### §3.3 — Transliterasi Latin Bimas — TIDAK TERSEDIA

Medan `latin` API Bimas untuk 3:81–85 **tidak dapat diperoleh sesi ini**: live re-fetch GAGAL (D-3353) dan tidak ada payload tersimpan untuk ayat-ayat ini. **Tidak ada latin yang dikutip di berkas ini.** Jangan isi dari Quran.com atau dari ingatan. Perlu pembacaan langsung ulang (live browser) seperti D-2106.

### §3.4 — Terjemahan Kemenag Edisi Penyempurnaan 2019 — TIDAK TERSEDIA

Medan `translation` API Bimas untuk 3:81–85 **tidak dapat diperoleh sesi ini** (alasan yang sama, D-3353/D-3354). **Tidak ada terjemahan 2019 yang dikutip di berkas ini — baik verbatim maupun parafrasa.** Perbandingan redaksi §3.7 di bawah ini hanya memuat R33 dan pra-2019; kolom 2019 dikosongkan dengan sengaja dan ditandai TIDAK TERSEDIA. Perlu pembacaan langsung ulang (live browser).

### §3.5 — Catatan kaki Bimas — TIDAK DIKETAHUI

Apakah ada catatan kaki Kemenag di 3:81–85 **tidak diketahui sesi ini** (Bimas tidak terbaca; tidak ada payload). **Jangan tulis "tidak ada catatan kaki"** — itu klaim yang belum terverifikasi. Nomor catatan kaki terakhir yang terverifikasi tetap **no. 86 (3:13)**.

### §3.6 — Terjemahan Inggris — Saheeh International (Quran.com API v4, resource 20)

#### QS 3:81

And [recall, O People of the Scripture], when Allāh took the covenant of the prophets, [saying], "Whatever I give you of the Scripture and wisdom and then there comes to you a messenger confirming what is with you, you [must] believe in him and support him." [Allāh] said, "Have you acknowledged and taken upon that My commitment?"<sup foot_note=196063>1</sup> They said, "We have acknowledged it." He said, "Then bear witness, and I am with you among the witnesses."

#### QS 3:82

And whoever turned away after that - they were the defiantly disobedient.

#### QS 3:83

So is it other than the religion of Allāh they desire, while to Him have submitted [all] those within the heavens and earth, willingly or by compulsion, and to Him they will be returned?

#### QS 3:84

Say, "We have believed in Allāh and in what was revealed to us and what was revealed to Abraham, Ishmael, Isaac, Jacob, and the Descendants [al-Asbāṭ], and in what was given to Moses and Jesus and to the prophets from their Lord. We make no distinction between any of them, and we are Muslims [submitting] to Him."

#### QS 3:85

And whoever desires other than Islām as religion - never will it be accepted from him, and he, in the Hereafter, will be among the losers.

`<sup>` pada Saheeh: **1 di kelima ayat** — pada 3:81 (`<sup foot_note=196063>1</sup>` sesudah "My commitment?"); 3:82, 3:83, 3:84, dan 3:85 = 0 (isi catatan kaki Saheeh tidak diambil — payload hanya memuat penanda, bukan isi catatan). U+00AD (soft hyphen) = 0 pada kelima Saheeh (diperiksa atas payload JSON mentah). Hitung petik ganda `"` Saheeh: **3:81 = 8, 3:82 = 0, 3:83 = 0, 3:84 = 2, 3:85 = 0** — semua petik berpasangan di dalam ayatnya masing-masing (3:81 empat pasang, 3:84 satu pasang); tidak ada petik lintas ayat pada rentang ini. **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi** di 3:47–3:85 (TERBUKA) — tidak ada ujaran malaikat baru maupun penutupnya pada rentang ini. Catatan E8: tidak ada kata "malaikat"/"Jibril" pada Saheeh rentang ini; tidak ada kata "qul" (Say) kecuali 3:84 (perintah kepada Muhammad, bukan ujaran malaikat). **Tim tafsir yang memutus** status ujaran 3:47.

### §3.7 — Perbandingan redaksi: 2019 (TIDAK TERSEDIA) vs Quran.com resource 33 vs pra-2019

Resource 33 (R33) adalah redaksi ketiga, bukan saksi 2019. Teks R33 diambil verbatim dari payload API Quran.com v4; pra-2019 dari AlQuranCloud edisi `id.indonesian`. **Kolom 2019 dikosongkan dengan sengaja (TIDAK TERSEDIA — D-3354).**

- **3:81** — 2019: TIDAK TERSEDIA. / R33: 'Dan (ingatlah), ketika Allah mengambil perjanjian dari para nabi, "Manakala Aku memberikan kitab dan hikmah kepadamu lalu datang kepada kamu seorang Rasul yang membenarkan apa yang ada pada kamu, niscaya kamu akan sungguh-sungguh beriman kepadanya dan menolongnya."<sup foot_note=135081>1</sup> Allah berfirman, "Apakah kamu setuju dan menerima perjanjian dengan-Ku atas yang demikian itu?" Mereka menjawab, "Kami setuju." Allah berfirman, "Kalau begitu bersaksilah kamu (para nabi) dan Aku menjadi saksi bersama kamu."' / pra-2019: 'Dan (ingatlah), ketika Allah mengambil perjanjian dari para nabi: "Sungguh, apa saja yang Aku berikan kepadamu berupa kitab dan hikmah kemudian datang kepadamu seorang rasul yang membenarkan apa yang ada padamu, niscaya kamu akan sungguh-sungguh beriman kepadanya dan menolongnya". Allah berfirman: "Apakah kamu mengakui dan menerima perjanjian-Ku terhadap yang demikian itu?" Mereka menjawab: "Kami mengakui". Allah berfirman: "Kalau begitu saksikanlah (hai para nabi) dan Aku menjadi saksi (pula) bersama kamu".'
- **3:82** — 2019: TIDAK TERSEDIA. / R33: 'Maka barang siapa berpaling setelah itu, mereka itulah orang yang fasik.' / pra-2019: 'Barang siapa yang berpaling sesudah itu, maka mereka itulah orang-orang yang fasik.'
- **3:83** — 2019: TIDAK TERSEDIA. / R33: 'Maka mengapa mereka mencari agama yang lain selain agama Allah, padahal apa yang di langit dan di bumi berserah diri kepada-Nya (baik) dengan suka maupun terpaksa, dan hanya kepada-Nya mereka dikembalikan?' / pra-2019: 'Maka apakah mereka mencari agama yang lain dari agama Allah, padahal kepada-Nya-lah menyerahkan diri segala apa yang di langit dan di bumi, baik dengan suka maupun terpaksa dan hanya kepada Allahlah mereka dikembalikan.'
- **3:84** — 2019: TIDAK TERSEDIA. / R33: 'Katakanlah (Muhammad), "Kami beriman kepada Allah dan kepada apa yang diturunkan kepada kami dan yang diturunkan kepada Ibrahim, Ismail, Ishak, Yakub, dan anak cucunya, dan apa yang diberikan kepada Musa, Isa dan para Nabi dari Tuhan mereka. Kami tidak membeda-bedakan seorang pun diantara mereka dan hanya kepada-Nya kami berserah diri."' / pra-2019: 'Katakanlah: "Kami beriman kepada Allah dan kepada apa yang diturunkan kepada kami dan yang diturunkan kepada Ibrahim, Ismail, Ishaq, Ya\'qub, dan anak-anaknya, dan apa yang diberikan kepada Musa, Isa dan para nabi dari Tuhan mereka. Kami tidak membeda-bedakan seorangpun di antara mereka dan hanya kepada-Nya-lah kami menyerahkan diri".'
- **3:85** — 2019: TIDAK TERSEDIA. / R33: 'Dan barang siapa mencari agama selain Islam, dia tidak akan diterima, dan di akhirat dia termasuk orang yang rugi.' / pra-2019: 'Barangsiapa mencari agama selain agama Islam, maka sekali-kali tidaklah akan diterima (agama itu)daripadanya, dan dia di akhirat termasuk orang-orang yang rugi.'

Penanda catatan kaki inline R33: **1 di kelima ayat** — pada 3:81 (`<sup foot_note=135081>1</sup>` sesudah "menolongnya.\""; 3:82–3:85 = 0). U+00AD = 0 di semua teks R33 rentang ini (diperiksa dari JSON mentah — tidak perlu pembersihan). Hitung petik ganda `"` R33: **3:81 = 8, 3:82 = 0, 3:83 = 0, 3:84 = 2, 3:85 = 0**; pra-2019: **3:81 = 8, 3:82 = 0, 3:83 = 0, 3:84 = 2, 3:85 = 0** — semua petik berpasangan di dalam ayatnya masing-masing pada ketiga redaksi; **tidak ada pola petik lintas ayat pada rentang ini** (berbeda dengan pra-2019 3:79–3:80 pada rentang sebelumnya). Catatan redaksi lain: pra-2019 3:81 memakai "Sungguh, apa saja yang Aku berikan kepadamu" + "Kami mengakui" + "saksikanlah (hai para nabi)" (R33: "Manakala Aku memberikan kitab dan hikmah kepadamu" + "Kami setuju" + "bersaksilah kamu (para nabi)"); pra-2019 3:82 memakai "Barang siapa yang berpaling sesudah itu, maka mereka itulah orang-orang yang fasik" (R33: "Maka barang siapa berpaling setelah itu, mereka itulah orang yang fasik"); pra-2019 3:83 memakai "kepada-Nya-lah menyerahkan diri segala apa yang di langit dan di bumi" (R33: "apa yang di langit dan di bumi berserah diri kepada-Nya"); pra-2019 3:84 memakai "Katakanlah:" + "Ishaq, Ya'qub" + "seorangpun" + "hanya kepada-Nya-lah kami menyerahkan diri" (R33: "Katakanlah (Muhammad)," + "Ishak, Yakub" + "seorang pun diantara mereka" + "hanya kepada-Nya kami berserah diri"); pra-2019 3:85 memakai "Barangsiapa mencari agama selain agama Islam, maka sekali-kali tidaklah akan diterima (agama itu)daripadanya" (R33: "Dan barang siapa mencari agama selain Islam, dia tidak akan diterima") — termasuk "(agama itu)daripadanya" tanpa spasi sesudah kurung tutup pada pra-2019.

### §3.8 — Quran.com `text_uthmani` vs Tanzil; AlQuranCloud vs Tanzil; batas mushaf

**Quran.com `text_uthmani`: 0/5 identik strict** — kelima ayat berbeda hanya oleh tatweel. Beda tatweel QC (posisi kata QAC): 3:81 kata #4 `mīthāqa` ×1, kata #9 `kitābin` ×1, kata #33 `l-shāhidīna` ×1 (QC `ـٰ` vs Tanzil `ٰ` pada ketiganya); 3:82 kata #5 `fa-ulāika` ×1, kata #7 `l-fāsiqūna` ×1; 3:83 kata #9 `l-samāwāti` ×1; 3:84 kata #11 `wa-isʾmāʿīla` ×1, kata #12 `wa-isʾḥāqa` ×1; 3:85 kata #4 `l-isʾlāmi` ×1, kata #13 `l-khāsirīna` ×1. Total sisipan tatweel QC di atas Tanzil = **10 sisipan pada 10 kata**. **5/5 identik setelah strip tatweel.** Seri identik Surah 3 s.d. 3:85: **22/85** strict (22/80 + 0/5). Waqf Quran.com = Tanzil 5/5 (3:81 ۚ×2, ۖ×1).

**AlQuranCloud edisi `quran-uthmani` eksplisit (saksi sekunder, D-138): 1/5 identik** (3:82). Beda pada 3:81, 3:83, 3:84, 3:85: (a) tambahan mīm kecil ×8 di atas Tanzil, semuanya sesudah tanwin — **U+06E2 (ARABIC SMALL HIGH MEEM) ×3 sesudah kasratan**: 3:81 kata #9 `kitābin` (AQC `كِتَٰبٍۢ` vs Tanzil `كِتَٰبٍ`) dan kata #10 `wa-ḥikmatin` (AQC `وَحِكْمَةٍۢ`); 3:84 kata #25 `aḥadin` (AQC `أَحَدٍۢ`); **U+06ED (ARABIC SMALL LOW MEEM) ×5 sesudah fathatan/dammatan**: 3:81 kata #13 `rasūlun` (AQC `رَسُولٌۭ`) dan kata #14 `muṣaddiqun` (AQC `مُّصَدِّقٌۭ`); 3:83 kata #11 `ṭawʿan` (AQC `طَوْعًۭا`) dan kata #12 `karhan` (AQC `وَكَرْهًۭا`); 3:85 kata #5 `dīnan` (AQC `دِينًۭا`). Pengamatan baru: AQC membedakan mīm kecil menurut tanwinnya (U+06E2 sesudah kasratan, U+06ED sesudah fathatan/dammatan) — pada rentang 3:76–80 keempat tambahannya fathatan/dammatan sehingga semuanya U+06ED; (b) **substitusi tatweel+U+06E7 → U+06E6 ×1** — 3:81 kata #5 `l-nabiyīna` (Tanzil `ٱلنَّبِيِّـۧنَ` vs AQC `ٱلنَّبِيِّۦنَ`); (c) **substitusi tatweel+U+0654 → U+0621 ×1** — 3:85 kata #11 `l-ākhirati` (Tanzil `ٱلْـَٔاخِرَةِ` vs AQC `ٱلْءَاخِرَةِ`). Total AQC rentang ini: U+06E2 ×3, U+06ED ×5, dan 2 substitusi (1 tatweel+U+06E7 → U+06E6; 1 tatweel+U+0654 → U+0621). Waqf AQC = Tanzil 5/5. Perbedaan-perbedaan ini sistematis (edisi), bukan alasan mengubah saksi utama (Tanzil); dicatat sebagai perbedaan edisi.

**Bayna.co — 200** (`bayna.co/en/koran/3/`, halaman utama surah). Jumlah tombol kata mentah `class="w"` per ayat: 33/7/14/29/13 — **sama persis dengan QAC, tanpa pemecahan kata pada rentang ini** (tidak ada pemecahan `yāahla` seperti 3:71); tombol = QAC **5/5 (33/7/14/29/13)**. Meta per ayat "33/7/14/29/13 words" = hitungan tombol mentah. Teks Arab cocok dengan Tanzil 5/5 (ortografi sederhana); waqf = Tanzil 5/5 (3:81 ۚ×2, ۖ×1). Tanpa morfologi per kata sebagai saksi — Bayna bukan saksi morfologi (verifikasi `data-r` Bayna vs QAC menjadi bagian tim anotasi).

**Batas mushaf (tiga saksi: QC + AQC + Tanzil):**

- **Halaman 61 DIBUKA 3:84.** QC `page_number` + AQC `page` sepakat: **60 untuk 3:81–3:83, 61 untuk 3:84–3:85**. Halaman 60 berakhir 3:83; tidak ada halaman baru lagi rentang ini.
- **Rukuk 50 DIBUKA 3:81.** QC `ruku_number` + AQC `ruku` sepakat: **50 untuk 3:81–3:85**; rukuk 49 berakhir 3:80 (dibuka 3:72). Tidak ada rukuk baru lagi rentang ini.
- **Rubʿ 24 (hizb 6) BERLANJUT** (QC `rub_el_hizb_number=24`, AQC `hizbQuarter=24` untuk 3:81–3:85; rubʿ 24 dibuka 3:75). Tidak ada rubʿ baru rentang ini; tidak ada ۞ baru rentang ini.

## §4 — Anotasi

**Sumber morfologi:** QAC Leeds `wordmorphology.jsp` (96 lokus, `location=(3:V:I)`), disilang Quran.com API v4 dan Bayna.co. **Semua nomor lokus memakai penomoran kata QAC** (bukan penomoran spasi-mentah). Status: TERVALIDASI = akar sudah ada di lab dan terverifikasi; DRAF = akar menunggu putusan manusia (ʾ-l-h, ʾ-kh-r — TIDAK diputus di sini); BARU = akar baru 0-hit (**0 akar baru sesi ini**); F = fungsi (tanpa akar); N = nama diri (tanpa akar). Berkas kerja: `morph-rows-3-81-85.json` (96 baris).

### §4.1 — QS 3:81 (33 kata: 21 berkonten + 12 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:81:1 | وَإِذْ | wa-idh | CONJ + T (time adverb) | — | F |
| 3:81:2 | أَخَذَ | akhadha | V (perfect, 3ms) | ʾ-kh-dh | TERVALIDASI |
| 3:81:3 | ٱللَّهُ | l-lahu | PN (Allah, nominative) | ʾ-l-h | DRAF |
| 3:81:4 | مِيثَٰقَ | mīthāqa | N (accusative, masc) | w-th-q | TERVALIDASI |
| 3:81:5 | ٱلنَّبِيِّـۧنَ | l-nabiyīna | N (genitive, mpl) | n-b-ʾ | TERVALIDASI |
| 3:81:6 | لَمَآ | lamā | EMPH + REL | — | F |
| 3:81:7 | ءَاتَيْتُكُم | ātaytukum | V (form IV, perfect, 1s) + PRON + PRON (2mpl) | ʾ-t-y | TERVALIDASI |
| 3:81:8 | مِّن | min | P | — | F |
| 3:81:9 | كِتَٰبٍ | kitābin | N (genitive, masc, indef.) | k-t-b | TERVALIDASI |
| 3:81:10 | وَحِكْمَةٍ | waḥikʾmatin | CONJ + N (genitive, fs, indef.) | ḥ-k-m | TERVALIDASI |
| 3:81:11 | ثُمَّ | thumma | CONJ | — | F |
| 3:81:12 | جَآءَكُمْ | jāakum | V (perfect, 3ms) + PRON (2mpl) | j-y-ʾ | TERVALIDASI |
| 3:81:13 | رَسُولٌ | rasūlun | N (nominative, masc, indef.) | r-s-l | TERVALIDASI |
| 3:81:14 | مُّصَدِّقٌ | muṣaddiqun | ADJ (nominative, masc, indef., form II, active participle) | ṣ-d-q | TERVALIDASI |
| 3:81:15 | لِّمَا | limā | P + REL | — | F |
| 3:81:16 | مَعَكُمْ | maʿakum | LOC (accusative location adverb) + PRON (2mpl) | — | F |
| 3:81:17 | لَتُؤْمِنُنَّ | latuʾminunna | EMPH + V (form IV, imperfect, 2mpl, indicative) + EMPH | ʾ-m-n | TERVALIDASI |
| 3:81:18 | بِهِۦ | bihi | P + PRON (3ms) | — | F |
| 3:81:19 | وَلَتَنصُرُنَّهُۥ | walatanṣurunnahu | CONJ + EMPH + V (imperfect, 2mpl, indicative) + EMPH + PRON (3ms) | n-ṣ-r | TERVALIDASI |
| 3:81:20 | قَالَ | qāla | V (perfect, 3ms) | q-w-l | TERVALIDASI |
| 3:81:21 | ءَأَقْرَرْتُمْ | a-aqrartum | INTG + V (form IV, perfect, 2mpl) + PRON | q-r-r | TERVALIDASI |
| 3:81:22 | وَأَخَذْتُمْ | wa-akhadhtum | CONJ + V (perfect, 2mpl) + PRON | ʾ-kh-dh | TERVALIDASI |
| 3:81:23 | عَلَىٰ | ʿalā | P | — | F |
| 3:81:24 | ذَٰلِكُمْ | dhālikum | DEM (2mpl) | — | F |
| 3:81:25 | إِصْرِى | iṣʾrī | N (accusative, masc) + PRON (1s) | ʾ-ṣ-r | TERVALIDASI |
| 3:81:26 | قَالُوٓا۟ | qālū | V (perfect, 3mpl) + PRON | q-w-l | TERVALIDASI |
| 3:81:27 | أَقْرَرْنَا | aqrarnā | V (form IV, perfect, 1pl) + PRON | q-r-r | TERVALIDASI |
| 3:81:28 | قَالَ | qāla | V (perfect, 3ms) | q-w-l | TERVALIDASI |
| 3:81:29 | فَٱشْهَدُوا۟ | fa-ishʾhadū | REM + V (imperative, 2mpl) + PRON | sh-h-d | TERVALIDASI |
| 3:81:30 | وَأَنَا۠ | wa-anā | REM + PRON (1s) | — | F |
| 3:81:31 | مَعَكُم | maʿakum | LOC (accusative location adverb) + PRON (2mpl) | — | F |
| 3:81:32 | مِّنَ | mina | P | — | F |
| 3:81:33 | ٱلشَّٰهِدِينَ | l-shāhidīna | N (genitive, mpl, active participle) | sh-h-d | TERVALIDASI |

### §4.2 — QS 3:82 (7 kata: 3 berkonten + 4 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:82:1 | فَمَن | faman | REM + COND | — | F |
| 3:82:2 | تَوَلَّىٰ | tawallā | V (form V, perfect, 3ms) | w-l-y | TERVALIDASI |
| 3:82:3 | بَعْدَ | baʿda | T (accusative, time adverb) | b-ʿ-d | TERVALIDASI |
| 3:82:4 | ذَٰلِكَ | dhālika | DEM (masc sg) | — | F |
| 3:82:5 | فَأُو۟لَٰٓئِكَ | fa-ulāika | RSLT + DEM (plural) | — | F |
| 3:82:6 | هُمُ | humu | PRON (3mpl) | — | F |
| 3:82:7 | ٱلْفَٰسِقُونَ | l-fāsiqūna | N (nominative, mpl, active participle) | f-s-q | TERVALIDASI |

### §4.3 — QS 3:83 (14 kata: 10 berkonten + 4 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:83:1 | أَفَغَيْرَ | afaghayra | INTG + SUP + N (accusative, masc) | gh-y-r | TERVALIDASI |
| 3:83:2 | دِينِ | dīni | N (genitive) | d-y-n | TERVALIDASI |
| 3:83:3 | ٱللَّهِ | l-lahi | PN (Allah, genitive) | ʾ-l-h | DRAF |
| 3:83:4 | يَبْغُونَ | yabghūna | V (imperfect, 3mpl, indicative) + PRON | b-gh-y | TERVALIDASI |
| 3:83:5 | وَلَهُۥٓ | walahu | CIRC + P + PRON (3ms) | — | F |
| 3:83:6 | أَسْلَمَ | aslama | V (form IV, perfect, 3ms) | s-l-m | TERVALIDASI |
| 3:83:7 | مَن | man | REL | — | F |
| 3:83:8 | فِى | fī | P | — | F |
| 3:83:9 | ٱلسَّمَٰوَٰتِ | l-samāwāti | N (genitive, fpl) | s-m-w | TERVALIDASI |
| 3:83:10 | وَٱلْأَرْضِ | wal-arḍi | CONJ + N (genitive, fs) | ʾ-r-ḍ | TERVALIDASI |
| 3:83:11 | طَوْعًا | ṭawʿan | N (accusative, masc, indef.) | ṭ-w-ʿ | TERVALIDASI |
| 3:83:12 | وَكَرْهًا | wakarhan | CONJ + N (accusative, masc, indef.) | k-r-h | TERVALIDASI |
| 3:83:13 | وَإِلَيْهِ | wa-ilayhi | CIRC + P + PRON (3ms) | — | F |
| 3:83:14 | يُرْجَعُونَ | yurʾjaʿūna | V (passive, imperfect, 3mpl, indicative) + PRON | r-j-ʿ | TERVALIDASI |

### §4.4 — QS 3:84 (29 kata: 13 berkonten + 10 fungsi + 6 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:84:1 | قُلْ | qul | V (imperative, 2ms) | q-w-l | TERVALIDASI |
| 3:84:2 | ءَامَنَّا | āmannā | V (form IV, perfect, 1pl) + PRON | ʾ-m-n | TERVALIDASI |
| 3:84:3 | بِٱللَّهِ | bil-lahi | P + PN (Allah, genitive) | ʾ-l-h | DRAF |
| 3:84:4 | وَمَآ | wamā | CONJ + REL | — | F |
| 3:84:5 | أُنزِلَ | unzila | V (form IV, passive perfect, 3ms) | n-z-l | TERVALIDASI |
| 3:84:6 | عَلَيْنَا | ʿalaynā | P + PRON (1pl) | — | F |
| 3:84:7 | وَمَآ | wamā | CONJ + REL | — | F |
| 3:84:8 | أُنزِلَ | unzila | V (form IV, passive perfect, 3ms) | n-z-l | TERVALIDASI |
| 3:84:9 | عَلَىٰٓ | ʿalā | P | — | F |
| 3:84:10 | إِبْرَٰهِيمَ | ibʾrāhīma | PN (genitive, masc, diptote) | — | N |
| 3:84:11 | وَإِسْمَٰعِيلَ | wa-isʾmāʿīla | CONJ + PN (genitive, masc, diptote) | — | N |
| 3:84:12 | وَإِسْحَٰقَ | wa-isʾḥāqa | CONJ + PN (genitive, masc, diptote) | — | N |
| 3:84:13 | وَيَعْقُوبَ | wayaʿqūba | CONJ + PN (genitive, masc, diptote) | — | N |
| 3:84:14 | وَٱلْأَسْبَاطِ | wal-asbāṭi | CONJ + N (genitive, mpl) | s-b-ṭ | TERVALIDASI |
| 3:84:15 | وَمَآ | wamā | CONJ + REL | — | F |
| 3:84:16 | أُوتِىَ | ūtiya | V (form IV, passive perfect, 3ms) | ʾ-t-y | TERVALIDASI |
| 3:84:17 | مُوسَىٰ | mūsā | PN (nominative, masc) | — | N |
| 3:84:18 | وَعِيسَىٰ | waʿīsā | CONJ + PN (nominative, masc) | — | N |
| 3:84:19 | وَٱلنَّبِيُّونَ | wal-nabiyūna | CONJ + N (nominative, mpl) | n-b-ʾ | TERVALIDASI |
| 3:84:20 | مِن | min | P | — | F |
| 3:84:21 | رَّبِّهِمْ | rabbihim | N (genitive, masc) + PRON (3mpl) | r-b-b | TERVALIDASI |
| 3:84:22 | لَا | lā | NEG | — | F |
| 3:84:23 | نُفَرِّقُ | nufarriqu | V (form II, imperfect, 1pl, indicative) | f-r-q | TERVALIDASI |
| 3:84:24 | بَيْنَ | bayna | LOC (accusative location adverb) | b-y-n | TERVALIDASI |
| 3:84:25 | أَحَدٍ | aḥadin | N (genitive, masc, indef.) | ʾ-ḥ-d | TERVALIDASI |
| 3:84:26 | مِّنْهُمْ | minʾhum | P + PRON (3mpl) | — | F |
| 3:84:27 | وَنَحْنُ | wanaḥnu | REM + PRON (1pl) | — | F |
| 3:84:28 | لَهُۥ | lahu | P + PRON (3ms) | — | F |
| 3:84:29 | مُسْلِمُونَ | musʾlimūna | N (nominative, mpl, form IV, active participle) | s-l-m | TERVALIDASI |

### §4.5 — QS 3:85 (13 kata: 7 berkonten + 6 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:85:1 | وَمَن | waman | REM + COND | — | F |
| 3:85:2 | يَبْتَغِ | yabtaghi | V (form VIII, imperfect, 3ms, jussive) | b-gh-y | TERVALIDASI |
| 3:85:3 | غَيْرَ | ghayra | N (accusative, masc) | gh-y-r | TERVALIDASI |
| 3:85:4 | ٱلْإِسْلَٰمِ | l-isʾlāmi | PN (genitive, masc, form IV, verbal noun) | s-l-m | TERVALIDASI |
| 3:85:5 | دِينًا | dīnan | N (accusative, masc, indef.) | d-y-n | TERVALIDASI |
| 3:85:6 | فَلَن | falan | RSLT + NEG | — | F |
| 3:85:7 | يُقْبَلَ | yuqʾbala | V (passive, imperfect, 3ms, subjunctive) | q-b-l | TERVALIDASI |
| 3:85:8 | مِنْهُ | minʾhu | P + PRON (3ms) | — | F |
| 3:85:9 | وَهُوَ | wahuwa | REM + PRON (3ms) | — | F |
| 3:85:10 | فِى | fī | P | — | F |
| 3:85:11 | ٱلْـَٔاخِرَةِ | l-ākhirati | N (genitive, fs) | ʾ-kh-r | DRAF |
| 3:85:12 | مِنَ | mina | P | — | F |
| 3:85:13 | ٱلْخَٰسِرِينَ | l-khāsirīna | N (genitive, mpl, active participle) | kh-s-r | TERVALIDASI |

### §4.6 — Rekap akar (37 akar berkonten berbeda; 41 lema; 34 TERVALIDASI + 3 DRAF)

| # | Akar | Lema dalam rentang | Lokus (rentang ini) | Status |
|---|---|---|---|---|
| 1 | ʾ-kh-dh | akhadha | 3:81:2, 3:81:22 | TERVALIDASI |
| 2 | ʾ-l-h | Allāh | 3:81:3, 3:83:3, 3:84:3 | **DRAF** |
| 3 | w-th-q | mīthāq | 3:81:4 | TERVALIDASI |
| 4 | n-b-ʾ | nabī | 3:81:5, 3:84:19 | TERVALIDASI |
| 5 | ʾ-t-y | ātā | 3:81:7, 3:84:16 | TERVALIDASI |
| 6 | k-t-b | kitāb | 3:81:9 | TERVALIDASI |
| 7 | ḥ-k-m | ḥikmah | 3:81:10 | TERVALIDASI |
| 8 | j-y-ʾ | jāʾa | 3:81:12 | TERVALIDASI |
| 9 | r-s-l | rasūl | 3:81:13 | TERVALIDASI |
| 10 | ṣ-d-q | muṣaddiq | 3:81:14 | TERVALIDASI |
| 11 | ʾ-m-n | āmana | 3:81:17, 3:84:2 | TERVALIDASI |
| 12 | n-ṣ-r | naṣara | 3:81:19 | TERVALIDASI |
| 13 | q-w-l | qāla | 3:81:20, 3:81:26, 3:81:28, 3:84:1 | TERVALIDASI |
| 14 | q-r-r | aqarra | 3:81:21, 3:81:27 | TERVALIDASI |
| 15 | ʾ-ṣ-r | iṣr | 3:81:25 | TERVALIDASI |
| 16 | sh-h-d | shahida; shāhid | 3:81:29; 3:81:33 | TERVALIDASI |
| 17 | w-l-y | tawallā | 3:82:2 | TERVALIDASI |
| 18 | b-ʿ-d | baʿd | 3:82:3 | TERVALIDASI |
| 19 | f-s-q | fāsiq | 3:82:7 | TERVALIDASI |
| 20 | gh-y-r | ghayr | 3:83:1, 3:85:3 | TERVALIDASI |
| 21 | d-y-n | dīn | 3:83:2, 3:85:5 | TERVALIDASI |
| 22 | b-gh-y | baghā; ibtaghā | 3:83:4; 3:85:2 | TERVALIDASI |
| 23 | s-l-m | aslama; muslim; islām | 3:83:6; 3:84:29; 3:85:4 | TERVALIDASI |
| 24 | s-m-w | samāʾ | 3:83:9 | TERVALIDASI |
| 25 | ʾ-r-ḍ | arḍ | 3:83:10 | TERVALIDASI |
| 26 | ṭ-w-ʿ | ṭawʿ | 3:83:11 | TERVALIDASI |
| 27 | k-r-h | karh | 3:83:12 | TERVALIDASI |
| 28 | r-j-ʿ | rajaʿa | 3:83:14 | TERVALIDASI |
| 29 | n-z-l | anzala | 3:84:5, 3:84:8 | TERVALIDASI |
| 30 | s-b-ṭ | asbāṭ | 3:84:14 | TERVALIDASI |
| 31 | r-b-b | rabb | 3:84:21 | TERVALIDASI |
| 32 | f-r-q | farraqa | 3:84:23 | TERVALIDASI |
| 33 | b-y-n | bayn | 3:84:24 | TERVALIDASI |
| 34 | ʾ-ḥ-d | aḥad | 3:84:25 | TERVALIDASI |
| 35 | q-b-l | qabila | 3:85:7 | TERVALIDASI |
| 36 | ʾ-kh-r | ākhirah | 3:85:11 | **DRAF** |
| 37 | kh-s-r | khāsir | 3:85:13 | TERVALIDASI |

Perincian lema: 41 lema — 34 akar berlema 1 di rentang ini; 3 akar berlema >1 (sh-h-d: *shahida* + *shāhid*; b-gh-y: *baghā* bentuk I + *ibtaghā* bentuk VIII; s-l-m: *aslama* + *muslim* + *islām* — preseden rekap 2:111–115, "ʿ-l-m | ʿalima; ʿalīm"). ʾ-t-y dihitung 1 lema (*ātā* — *ūtiya* 3:84:16 adalah bentuk pasif dari verba yang sama, bukan lema kedua; bandingkan n-z-l *unzila* ×2 = 1 lema *anzala*). **Komposisi total: 54 berkonten (50 TERVALIDASI + 4 DRAF) + 36 fungsi + 6 nama diri = 96.** Per ayat: 3:81 = 21+12+0 nama diri; 3:82 = 3+4+0 nama diri; 3:83 = 10+4+0 nama diri; 3:84 = 13+10+6 nama diri; 3:85 = 7+6+0 nama diri. **Kumulatif Surah 3 s.d. 3:85 = 1.477 token** (1.381 s.d. 3:80 + 96).

Di luar rekap berkonten: **6 lokus nama diri** pada rentang ini (Ibrāhīm 3:84:10, Ismāʿīl 3:84:11, Isḥāq 3:84:12, Yaʿqūb 3:84:13, Mūsā 3:84:17, ʿĪsā 3:84:18 — semuanya PN tanpa akar, diptote kecuali Mūsā/ʿĪsā). Ketiga lokus *Allāh* (3:81:3, 3:83:3, 3:84:3) dihitung **berkonten DRAF** mengikuti preseden 3:66–70 (§6: *wal-lahu* 3:66:15 dkk. berkonten DRAF), bukan nama diri. *al-islām* 3:85:4 (PN berakar s-l-m TERVALIDASI) dihitung **berkonten TERVALIDASI** — PN berakar = berkonten, mengikuti preseden *Allāh* (PN berakar = berkonten, hanya status akarnya yang DRAF).

### §4.7 — Akar baru — 0 (nol)

**Total akar lab TETAP 502 (492 TERVALIDASI, 10 DRAF)** — tidak berubah dari 502. Daftar 10 DRAF tidak berubah (a-l-h, n-w-s, y-q-n, ʾ-kh-r, ʾ-w-l, dh-w-y, w-y-l, ʿ-l-n, ṣ-r-ṭ, n-w-r).

Verifikasi keberadaan (pola eksak `| akar |` atas 554 berkas `.md` di `hidden_files`, sebelum berkas rentang ini ditulis): ʾ-kh-dh 98, ʾ-l-h 610, w-th-q 19, n-b-ʾ 66, ʾ-t-y 186, k-t-b 205, ḥ-k-m 93, j-y-ʾ 63, r-s-l 81, ṣ-d-q 68, ʾ-m-n 255, n-ṣ-r 62, q-w-l 432, q-r-r 5, ʾ-ṣ-r 4, sh-h-d 68, w-l-y 111, b-ʿ-d 117, f-s-q 17, gh-y-r 36, d-y-n 36, b-gh-y 40, s-l-m 69, s-m-w 68, ʾ-r-ḍ 66, ṭ-w-ʿ 31, k-r-h 12, r-j-ʿ 34, n-z-l 93, s-b-ṭ 7, r-b-b 212, f-r-q 64, b-y-n 178, ʾ-ḥ-d 36, q-b-l 97, ʾ-kh-r 99, kh-s-r 9 — **37 dari 37 akar HIT, 0 akar 0-hit**. Hit terkecil diverifikasi sebagai pencatatan akar lab yang sah (bukan sekadar sebutan kata): ʾ-ṣ-r 4 (anotasi + dossier 2:283–286, *iṣran* 2:286:24, "TERVALIDASI (sesi ini); akar baru"); q-r-r 5 (anotasi + dossier 2:81–85, *aqrartum* 2:84:13; dossier 2:36–40, *mustaqarrun* 2:36:16); s-b-ṭ 7 (anotasi + dossier 2:136–141, *asbāṭ* 2:136:14 dan 2:140:8); kh-s-r 9 (dossier 2:26–30, *al-khāsirūn* 2:27:20; anotasi + dossier 2:61–65, *l-khāsirīn* 2:64:13; anotasi + dossier 2:121–125, *l-khāsirūn* 2:121:15). **Tidak ada jalur 2/3 yang perlu dibuktikan** — tidak ada kandidat akar baru sesi ini.

### §4.8 — DRAF (4 lokus)

- **ʾ-l-h ×3** (3:81:3, 3:83:3, 3:84:3) — DRAF warisan, tidak diputus sesi ini (perdebatan Allah a-l-h vs ism ʿalam; standar-korpus.md §11 A1 TAHAN DRAF).
- **ʾ-kh-r ×1** (3:85:11, *al-ākhirah* — N) — DRAF warisan (standar-korpus.md §11 A4; saksi akar 2:62:12).

### §4.9 — ẓarf — SATU saksi baru (88, DIKUNCI); *wa-idh* TIDAK dinomori; lokus baru saksi 22 dan 72

- **Saksi 88 = *baʿda* 3:82:3 — DIUSULKAN untuk dikunci koordinator (§9.2 butir 3).** Label QAC **T** (accusative time adverb), berakar b-ʿ-d TERVALIDASI → berkonten. Halaman morfologi (`morph-3-82-3.html`) menyatakan eksplisit: "The time adverb's triliteral root is bā ʿayn dāl ( ب ع د )". Penomoran mengikuti praktik per-lokus untuk kata ini: *baʿda* 2:120:19 = saksi 10, 2:164:27 = saksi 27, 3:80:10 = saksi 87 — tiga nomor berbeda untuk tiga lokus kata yang sama; lokus baru ini mendapat nomor baru **88**, mengikuti §11 B2 ("penomoran saksi mengunci lokus").
- **Lokus baru saksi 22 = *maʿakum* 3:81:16 dan 3:81:31.** Label QAC **LOC** (accusative location adverb + PRON, tanpa akar → fungsi); saksi 22 = *maʿa* 2:153:9; preseden *maʿahum* 2:101:9, *maʿa* 3:43:6, *maʿa* 3:53:8 (keduanya lokus baru saksi 22). Kedua lokus dihitung sebagai lokus baru saksi yang sama, bukan saksi baru.
- **Lokus baru saksi 72 = *bayna* 3:84:24.** Label QAC **LOC** (accusative location adverb, berakar b-y-n TERVALIDASI → berkonten); saksi 72 = *bayna* 3:3:7; preseden D-2279 (*bayna* 3:13:19 LOC — lokus baru, bukan saksi baru) dan D-2360 (*baynahum* 3:19:18 LOC — lokus baru, bukan saksi baru). Preseden bayna hanya berlaku untuk *bayna*.
- ***wa-idh* 3:81:1 — TIDAK dinomori (§9.2 butir 4).** Label QAC **T** (time adverb), **tanpa akar** → fungsi. Mengikuti putusan *idh* 3:80:11 pada dossier 3:76–80 §9.2 butir 4: *idh* telanjang pernah dinomori saksi 29 (2:165:21) dan 30 (2:166:1), tetapi praktik dossier 2:217–241 memperlakukan token *idhā*-family tanpa akar sebagai fungsi **tanpa penomoran** — ketegangan dicatat D-1509 dan **TAHAN DRAF** per standar-korpus.md §11 B5. Lokus ini dicatat sebagai fungsi tanpa nomor, bukan saksi baru. (Catatan: lokus *idh* lain pernah dicatat sebagai lokus baru saksi 74 — 3:42:1, 3:44:10, 3:44:19, 3:45:1, 3:55:1 — ketegangan ini bagian dari D-1509 yang sama; tidak diputus di sini.)
- **Saksi bebas berikutnya: 89.**
- **Bukan saksi:** `lamā` 3:81:6 (EMPH + REL); `min` 3:81:8, 3:81:32, 3:84:20 (P); `thumma` 3:81:11 (CONJ); `limā` 3:81:15 (P + REL); `bihi` 3:81:18 (P + PRON); `ʿalā` 3:81:23, 3:84:9 (P); `dhālikum` 3:81:24 (DEM); `wa-anā` 3:81:30 (REM + PRON); `faman` 3:82:1 (REM + COND); `dhālika` 3:82:4 (DEM); `fa-ulāika` 3:82:5 (RSLT + DEM); `humu` 3:82:6 (PRON); `walahu` 3:83:5 (CIRC + P + PRON); `man` 3:83:7 (REL); `fī` 3:83:8, 3:85:10 (P); `wa-ilayhi` 3:83:13 (CIRC + P + PRON); `wamā` 3:84:4, 3:84:7, 3:84:15 (CONJ + REL); `ʿalaynā` 3:84:6 (P + PRON); `minʾhum` 3:84:26 (P + PRON); `wanaḥnu` 3:84:27 (REM + PRON); `lahu` 3:84:28 (P + PRON); `lā` 3:84:22 (NEG); `waman` 3:85:1 (REM + COND); `falan` 3:85:6 (RSLT + NEG); `minʾhu` 3:85:8 (P + PRON); `wahuwa` 3:85:9 (REM + PRON); `mina` 3:85:12 (P). **3 lokus LOC** pada rentang ini (3:81:16, 3:81:31, 3:84:24) dan **2 lokus T** (3:81:1, 3:82:3) — semuanya dicatat di atas.
- **Tidak ada perubahan atas klasifikasi 2:61–65** (B1 D-48 tetap KONFLIK) dan tidak ada putusan atas akar DRAF yang menunggu manusia (ṣ-l-w — tidak ada lokus ṣ-l-w pada rentang ini, jadi putusan cakupan A11 tidak terpicu; n-w-r, y-q-n, ʾ-w-l; klausul f-ʾ-y MOOT per F4 — tidak ada lokus f-ʾ-y pada rentang ini; B3 n-d-y — tidak ada lokus *nidāʾ* pada rentang ini; dh-w-y — tidak ada lokus *dhū* pada rentang ini; B4 *kullamā* — tidak ada lokus *kullamā* pada rentang ini).

### §4.10 — Catatan khusus anotasi

- **Keluarga *bayna*/*maʿa* (LOC tanpa-berakar vs berakar):** *maʿakum* ×2 LOC tanpa akar → fungsi, lokus baru saksi 22; *bayna* LOC berakar b-y-n → berkonten, lokus baru saksi 72. Label QAC mengikuti iʿrāb lokus, bukan kata.
- **Lema ganda (3 akar berlema >1):** sh-h-d (*shahida* 3:81:29 + *shāhid* 3:81:33); b-gh-y (*baghā* bentuk I 3:83:4 + *ibtaghā* bentuk VIII 3:85:2); s-l-m (*aslama* 3:83:6 + *muslim* 3:84:29 + *islām* 3:85:4). Preseden rekap 2:111–115 (ʿ-l-m: *ʿalima*; *ʿalīm*).
- **Catatan leksikal 3:81:25:** *iṣrī* (ʾ-ṣ-r) — akar yang sama dengan *iṣran* 2:286:24 (dossier 2:283–286, akar baru sesi itu); *iṣr* di sini bermakna perjanjian yang kokoh.
- **Catatan leksikal 3:84:14:** *al-asbāṭ* (s-b-ṭ) — kata yang sama dengan *wal-asbāṭi* 2:136:14 dan *wal-asbāṭa* 2:140:8; akar s-b-ṭ sudah TERVALIDASI sejak 2:136–141.
- **Catatan leksikal 3:85:4:** *al-islām* (s-l-m) — PN berakar, dihitung berkonten TERVALIDASI (§4.6).
- **Catatan leksikal 3:85:2:** *yabtaghi* (b-gh-y, bentuk VIII) — bandingkan *yabghūna* bentuk I 3:83:4; kedua bentuk satu akar, dua lema.
- **Catatan leksikal 3:81:22:** halaman morfologi sempat menampilkan akar sebagai "��-kh-dh" (glitch encoding pada render tokenline) — teks head halaman menyatakan eksplisit "The verb's triliteral root is hamza khā dhāl ( أ خ ذ )" — akar dicatat ʾ-kh-dh, sama dengan 3:81:2.
- **Bayna.co `data-r` vs QAC — 0 mismatch.** Tombol 33/7/14/29/13 = QAC 5/5; Bayna **tidak memecah token apa pun** sesi ini (meta 33/7/14/29/13); **tidak ada mismatch** pada lokus berkonten mana pun (termasuk *al-islāmi* 3:85:4 — Bayna `data-r='سلم'` = QAC s-l-m). Waqf Bayna = Tanzil 5/5 (3:81 ۚ×2, ۖ×1; 3:82–3:85 tanpa waqf mandiri). Tidak ada lokus QAC-tanpa-akar yang diberi `data-r` oleh Bayna.
- **QAC `wordmorphology.jsp` 96/96 lokus 200** via parameter `location=(3:V:I)`. Tidak ada lokus tanpa halaman morfologi; **tidak diperlukan pengganti** (wordbyword/kamus) sesi ini — batas D-1561 tidak terpicu. (Halaman kamus QAC tidak dipakai sesi ini — tidak ada kandidat akar baru.)
- **Quran.com API v4 kata (jenis `word`) = QAC 5/5** (33/7/14/29/13; halaman 60–61; rukuʿ 50; juz 3). `text_uthmani` **0/5 identik strict**, **5/5 identik setelah strip tatweel** (QC 4/2/1/2/3 vs Tanzil 1/0/0/0/1 — **10 sisipan tatweel QC di atas Tanzil pada 10 kata**: 3:81 kata #4, #9, #33; 3:82 kata #5, #7; 3:83 kata #9; 3:84 kata #11, #12; 3:85 kata #4, #13). Waqf Quran.com = Tanzil 5/5 (3:81 ۚ×2, ۖ×1).
- **Tanda mandiri rentang ini: 3** — 3:81 ۚ×2 (sesudah kata QAC #19 dan #27) + ۖ×1 (sesudah kata QAC #25). Token spasi mentah 99 − 3 tanda mandiri = 96 token QAC.
- **Nama diri 6 (enam)** — Ibrāhīm 3:84:10, Ismāʿīl 3:84:11, Isḥāq 3:84:12, Yaʿqūb 3:84:13, Mūsā 3:84:17, ʿĪsā 3:84:18; ketiganya lokus *Allāh* dihitung berkonten DRAF (§4.6).

## §5 — Tafsir

### §5.1 — Hamka (Tafsir Al-Azhar, Jilid 1, cetak 824–831) — SEIMBANG 5/5

Total **20.438 karakter** (3:81 6.065; 3:82 526; 3:83 2.768; 3:84 1.589; 3:85 9.490). Termasuk sampah OCR 1.723 kar (derau kecil 43 kar di segmen 81 + kolom mushaf ayat 86–91 1.680 kar di segmen 85); bersih ≈ **18.715 kar**. Halaman inferensi — DRAF: 3:81 824–825; 3:82 826; 3:83 826–827; 3:84 827–828; 3:85 828–831.

#### §5.1.1 — Ringkasan per ayat (kata-kata sendiri)

- **3:81 (6.065 kar):** perjanjian Allah dengan nabi-nabi yang dahulu — masing-masing membenarkan dan mengakui nabi yang datang kemudian, dan menyampaikan itu kepada umatnya; dua tingkat perjanjian (saling percaya-mempercayai antar rasul, dan mengakui nabi yang akan datang); Sa'ad bin Jubair, Qatadah, Thawus, al-Hasan, as-Suddy; hadis Abu Ya'la dari Jarir ("Demi Allah jikalau sekiranya Musa hidup sekarang di antara kamu, tidaklah dia akan bertindak melainkan mengikut aku"); contoh tidak sezaman: Ibrahim–Luth (29:26), Nuh–Ibrahim (37:83), Adas dari Nenive dan Yunus bin Matta, Yahya memberitakan Isa; al-Kisaa'i: "perjanjian dengan nabi-nabi" boleh ditafsirkan "orang-orang yang beserta dengan nabi-nabi"; basyarah (kabar gembira) tentang Rasul penutup; Isa: Paraclet/Penghibur akan menyempurnakan ajarannya; ikrar = sikap hidup; ujung ayat: intisari ajaran semua nabi hanya satu — penyerahan diri kepada Allah (ISLAM); jangan mengakui satu nabi dan mendustakan yang lain, atau menuhankan satu nabi dan menuduh nabi lain anak di luar nikah.
- **3:82 (526 kar, terpendek rentang ini):** berpaling dari kesatuan itu adalah fasik, yaitu durhaka; fasiklah orang yang membentuk suatu macam agama atas nama seorang nabi lalu menyisihkan diri dari golongan lain; nabi-nabi bersatu, umat-umat di belakang mereka berpecah.
- **3:83 (2.768 kar):** agama Allah = menyerah dengan tulus-ikhlas, menerima ajaran sekalian nabi, memandang semua nabi sama-sama Nabi Allah; alam semesta tunduk (matahari, bumi, bulan, bintang beredar teratur; manusia mau tidak mau mesti tua, mesti mati) — *thau'an* (suka, dengan keinsafan) vs *karhan* (terpaksa, berperang perasaan dengan kepentingan/kedudukan — contoh raja Heraclius yang mengakui Islam tetapi tidak masuk karena suasana tidak mengizinkan); kembali kepada Tuhan juga akhirnya.
- **3:84 (1.589 kar):** yang diturunkan kepada para nabi = wahyu dan hikmat, isi ajaran tetap satu (menolak penyembahan selain Allah); Musa diberi Taurat, Isa diberi Injil, Daud diberi Zabur; tidak berpilih kasih — semua nabi sama mulia, sama tugas, sama jasa (*Mujtab* dan *Mushthafa*); tidak ada nabi yang dikatakan palsu atau anak Allah; ujung ayat: menyerah diri kepada Tuhan = ISLAM.
- **3:85 (9.490 kar, terpanjang rentang ini):** agama yang sebenar-benar agama = menyerah diri kepada Allah; siapa pun yang sampai pada taraf penyerahan diri telah mencapai Islam; Goethe: "Kalau ini yang Islam, mengapa aku tidak dimasukkan ke dalam golongannya?"; Islam = persatuan umat manusia dalam penyerahan diri, tidak mengenal perbedaan kulit/keturunan; gerakan penyatuan agama (H.G. Wells, Theosofie di India, Bahai — "yang paling lucu") justru tumbuh sebagai agama baru yang berdiri sendiri; orientalis mencoba mengganti nama Islam dengan "MOHAMMEDANISM" (gagal) lalu "ISLAMOLOGY"; beragama tanpa penyerahan = gerak-gerik mati (sembahyang lima waktu tanpa kesadaran = sembahyang Kristen tanpa penyerahan); agama jangan dijadikan alat kepentingan duniawi atau *mythos* kebangsaan; iman dan Islam ibarat pohon besar (teras = iman, pengubar = Islam; lahirnya Islam, batinnya iman); Islam = masuk ke dalam damai (*as-Silmi*) sesudah berperang di dalam batin; syariat bisa berubah menurut zaman, akidah tidak berubah; "Ummat Islam" adalah wadah yang harus diisi Islam yang sebenarnya; Islam sejati bukan kepunyaan satu bangsa/golongan, melainkan untuk perikemanusiaan seluruhnya.

#### §5.1.2 — Pemotongan segmen Hamka (DIKUNCI)

Segmen 80 berakhir di offset 337158 (dossier 3:76–80) — **rantai tersambung**: segmen 81 dimulai tepat di 337158, tanpa celah dan tanpa tumpang-tindih. Label `(pangkal ayat N)` ada untuk 81 (337158), 83 (343751), 84 (346520), 86 (357601); **tidak ada label `(pangkal ayat 82)` maupun `(pangkal ayat 85)` di wilayah Surah 3** (0 kemunculan di norm 280000–360000). Komentar 82 dan 85 dipisah pada blok kutipan ayatnya masing-masing (pola yang sama dengan 3:76 pada rentang sebelumnya): segmen 81 = 337158–343224 (berakhir tepat sebelum blok kutipan "(ayat 82)"; ekornya memuat kutipan ayat 82); segmen 82 = 343224–343751 (blok kutipan "(ayat 82)" + komentar singkat 82; ekornya memuat kutipan ayat 83); segmen 83 = 343751–346520 (pangkal-ke-pangkal; ekornya memuat kutipan ayat 84); segmen 84 = 346520–348110 (berakhir tepat sebelum blok kutipan "(ayat 85)"; ekornya memuat kutipan ayat 85); segmen 85 = 348110–357601 (blok kutipan "(ayat 85)" → pangkal 86; ekornya memuat kutipan ayat 86). Segmen 81 memuat **derau kecil 43 kar** ("z Z a 19) A pa ea aa Kla Pia PAN Jot AN ja" di dalam kutipan hadis Abu Ya'la); segmen 85 memuat **sampah OCR 1.680 kar** (kolom mushaf ayat 86–91, dari "(86) Bagaimanakah Allah akan mem-" sampai sebelum kutipan bersih ayat 86); total sampah OCR rentang ini **1.723 kar** (bersih ≈ 18.715 kar dari total 20.438 kar). Karakter Arab di luar sampah OCR = 0 pada kelima segmen. **Tidak ada flag "Maryam 19:53" pada rentang ini** (pencarian "Idris"/"19:53"/"19:57"/"Maryam 19" di segmen 81–85: 0).

### §5.2 — Quraish Shihab (Tafsir Al-Mishbah, Jilid 2) — SEIMBANG 5/5

Total **blok distinct 16.917 karakter** (blok 81–82 4.167; blok 83 3.736; blok 84 5.626; blok 85 3.388). Komentar hadir dalam **blok gabungan**: 3:81 dan 3:82 duduk bersama di dalam blok "Kelompok III ayat 81-82" (4.167 kar — tanpa tajuk "AYAT 81"/"AYAT 82"; teks ayat 81 mulai di offset-norm 591 dan teks ayat 82 di 1.096 di dalam blok); 3:83 berdiri sendiri (3.736 kar); 3:84 berdiri sendiri (5.626 kar); 3:85 berdiri sendiri (3.388 kar). **Pemisahan per ayat di dalam blok gabungan 81–82 tidak dapat ditentukan dari sumber**; ringkasan 3:81 dan 3:82 di bawah ini adalah ringkasan bagian masing-masing ayat dari blok gabungannya, dicatat apa adanya. **KOREKSI atas dossier 3:76–80 §5.2/§5.2.2:** ayat 80 punya blok sendiri "AYAT 80" (baris 7068–7123, raw 318911–321462) dan 81–82 blok terpisah "Kelompok III ayat 81-82" (baris 7124–7233, raw 321462–325740) — bukan satu blok "AYAT 80" mencakup 80–82. Yang ada: "AYAT 80" baris 7068; "Kelompok III ayat 81-82" baris 7124; "AYAT 83" baris 7234; "AYAT 84" baris 7321; "AYAT 85" baris 7450; "AYAT 86" baris 7525. Folio inferensi — DRAF (kalibrasi dossier 3:61–65: AYAT 53 baris 5538 ≈ folio 98,4; blok 81–82 baris 7124 ≈ folio 127,83; AYAT 83 baris 7234 ≈ folio 129,87; AYAT 84 baris 7321 ≈ folio 131,49; AYAT 85 baris 7450 ≈ folio 133,88; AYAT 86 baris 7525 ≈ folio 135,27). Kelompok III (64–91) berlanjut — penanda "Kelompok III ayat N" muncul dua kali di sekitar tiap batas blok: sekali sebagai penanda berjalan di ujung blok sebelumnya (mis. "Kelompok III ayat 83" baris 7190, di dalam wilayah blok 81–82, offset-norm 2064) dan sekali sebagai sub-header tepat sesudah tajuk "AYAT N" (mis. baris 7239 sesudah "AYAT 83" baris 7234; baris 7349 sesudah "AYAT 84" baris 7321; baris 7454 sesudah "AYAT 85" baris 7450) — pola yang konsisten dengan header/footer berjalan halaman cetak, bukan penanda batas blok.

#### §5.2.1 — Ringkasan per ayat (kata-kata sendiri)

- **3:81–82 (bagian dari blok gabungan 81–82, 4.167 kar; folio 128–130, inferensi — DRAF):** kepala blok ±591 kar rusak berat (OCR) — fragmen yang masih terbaca menyebut ayat ini turun untuk menanamkan akidah tauhid dan mustahilnya sujud kepada selain Allah; tidak ada klaim asbab yang dapat dibaca andal dari kepala blok ini (lihat §5.9). Kaidah untuk mengetahui siapa rasul yang benar vs yang berbohong; "Tidaklah wajar para nabi dan rasul menyuruh kamu menjadikan malaikat-malaikat dan para nabi sebagai tuhan-tuhan" (kutipan isi 3:80 — lihat §5.6/E8); dua pendapat perjanjian (langsung dari Allah di satu alam yang tidak diketahui — Allah mengumpulkan para nabi, mengambil janji mereka untuk percaya kepada Nabi Muhammad dan mendukung/membela beliau bila menemui beliau; atau perjanjian antar nabi yang disaksikan Allah); rantai Musa→Isa→Muhammad (Musa harus percaya pada Isa dan mendukungnya serta berpesan yang sama kepada umatnya; demikian Isa kepada Muhammad); 3:82 — siapa berpaling sesudah mengakui perjanjian (nabi atau umatnya) itulah orang fasik, yakni keluar dari lingkungan ketaatan kepada Allah.
- **3:83 (3.736 kar; folio 130–131, inferensi — DRAF):** mengapa mencari agama lain dari agama Allah, padahal kepada-Nya berserah diri segala apa yang di langit dan di bumi — kepatuhan suka (sesuai fitrah/harapan) vs terpaksa (tidak mampu mengelak); ketundukan hamba yang taat (diberi pilihan) vs makhluk tanpa pilihan (hukum alam konsisten: air tidak mengalir ke tempat tinggi, matahari tidak terbit dari barat); manusia diberi daya memilih tetapi tidak mutlak; dua kutipan QS al-Qashash [28]: 71–72 (malam/siang terus-menerus) dan QS az-Zukhruf [43]: 13 (doa menunggang kendaraan); Allah *Qāhir* (menundukkan) — dapat memberi yang tidak diinginkan dan menghalangi yang didambakan; semua hanya kepada Allah dikembalikan untuk dimintai pertanggungan jawab.
- **3:84 (5.626 kar; folio 131–134, inferensi — DRAF):** "Pada ayat 82 ini, telah diuraikan bahwa walau nabi silih berganti datang..." — frasa ini **diduga salah cetak/OCR** (lihat §5.9); perintah menyatakan iman secara tegas (Muhammad bersama umatnya, kepada Ahl al-Kitab atau siapa pun, kini atau masa datang); *al-Qur'an* dan penjelasan-penjelasannya; Ibrahim bapak para nabi, Ismail, Ishaq, Ya'qub dan anak-anaknya (cucu-cucu Ishaq); Musa (Taurat/wahyu lain), Isa putra Maryam; tidak membeda-bedakan seorang pun dalam keyakinan tentang kenabian mereka; pakar tafsir: idiom *ʿalā* vs *ilā* dalam uraian turunnya kitab suci (garbled OCR "(1d) dala ... (4!) #4" — baca *ʿalā* dan *ilā*; ayat ini memakai *ʿalā* karena penekanan pada kemaslahatan dari sumber Maha Tinggi; al-Ma'idah [5]: 83 memakai *ilā* karena penekanan pada tujuan); kutipan QS al-Ma'idah [5]: 83 (mata mencucurkan air mata); Muhammad datang bukan merombak melainkan menyempurnakan — Islam bangunan yang batu pertamanya Adam, bata demi bata oleh nabi-nabi, batu terakhir oleh Muhammad, "diproklamasikan" 9 Dzulhijjah saat haji Wada' (tiga bulan sebelum wafat) dengan QS al-Ma'idah [5]: 3; redaksi jamak "kami percaya" = kesatuan/persatuan dan rasa senasib-sepenanggungan; keserasian alam raya = Islamnya alam; tanpa keserasian dengan diri sendiri dan kepatuhan pada sistem Allah berarti keluar dari Islam.
- **3:85 (3.388 kar; folio 134–135, inferensi — DRAF):** barang siapa mencari agama selain Islam (ketaatan kepada Allah + syariat-Nya + keimanan akan keesaan-Nya + mempercayai para rasul + penyerasian diri dengan seluruh makhluk) maka tidak diterima — di dunia ini — dan di akhirat termasuk orang rugi (semua amal tidak diterima walau baik/bermanfaat; QS al-Furqan [25]: 23 — amal dijadikan debu beterbangan; hadis: amal tanpa ketetapan Allah tertolak); pola kata *yabtaghī* (asal *yabghī*, dibubuhi *tāʾ*) mengandung makna keterpaksaan/berat — sama seperti pola 3:80 (*tattakhidhū*); dua macam sanksi — duniawi (tidak diterima, masih mungkin dielakkan dengan berpikir tenang) dan ukhrawi (rugi, tidak dapat dielakkan); murtad lalu mati dalam kemurtadan = semua amal terhapus; murtad lalu kembali memeluk Islam = amal-amal yang lalu tidak terhapus (pendapat Imam Syafi'i, merujuk "QS. al-Baqarah [2]: 17" — **diduga salah cetak/OCR, yang benar 2:217**, lihat §5.9).

#### §5.2.2 — Catatan pola

Blok "Kelompok III ayat 81-82" adalah blok gabungan pertama yang tajuknya memakai nama kelompok ("Kelompok III ayat 81-82"), bukan "AYAT N" — berbeda dengan blok "AYAT 75-76" pada rentang sebelumnya yang memakai tajuk "AYAT 75-76". Kepala blok 81–82 rusak berat (±591 kar sebelum teks ayat 81) — fragmen komentar yang rusak itu membahas sujud kepada selain Allah dan akidah tauhid, tetapi tidak dapat dibaca andal. Derau kepala blok: 83 ±101 kar ("St WS EP PN rata ta gl ay ks St uo jal EAYD Oyo’"), 84 ±109 kar ("On Geet Seventy Ai er Jy úy le Ut ay ay Gah Ji 3+ ie ool yi OA Yd Oe OD eed ost gs í € At Pc 9 REF n"), 85 ±99 kar ("gaob ali o’ al 2 PY abs pä at ls hay pi ee uya") — dicatat, tidak dikurangkan dari angka blok (fragmen sebagian masih terbaca). Folio dan nomor baris dicatat sebagai inferensi — DRAF.

### §5.3 — Tafsir Kemenag (tahlili + ringkas) — SEIMBANG 5/5

**Peringatan sumber:** tahlili diambil dari **surahquran** sesi ini karena equran.id menghilangkan matn Arab (pola yang sama seperti rentang-rentang sebelumnya). Perbedaan equran vs surahquran: 3:81 hanya spasi sebelum kurung ("( hukum )" vs "(hukum)") dan gaya transliterasi ("Al-Qur'an" vs "Al-Qur′an") — norm-equal False, panjang ternormalisasi 2.407 vs 2.412; 3:82 norm-equal (eq mentah 545 vs sq 545 kar); 3:83 norm-equal (eq mentah 1.315 vs sq 1.312 kar — selisih hanya spasi); 3:84 equran menghilangkan matn Arab — **254 karakter Arab di surahquran vs 0 di equran** (1 kutipan: QS 4:163); 3:85 norm-equal (eq mentah 883 vs sq 882 kar — selisih hanya spasi). Panjang ternormalisasi: surahquran 2.412/545/1.312/3.007/882 (total **8.158**); equran (mentah) 2.412/545/1.315/2.719/883 (total **7.874**).

#### §5.3.1 — Tabel panjang karakter (diukur dari irisan ternormalisasi)

| Ayat | Tahlili (surahquran) | Tahlili (equran, mentah) | Ringkas (qurano) | Wajiz (surahquran) |
|---|---|---|---|---|
| 3:81 | 2.412 | 2.412 | 1.288 | 1.290 |
| 3:82 | 545 | 545 | 281 | 280 |
| 3:83 | 1.312 | 1.315 | 593 | 589 |
| 3:84 | 3.007 | 2.719 | 1.005 | 997 |
| 3:85 | 882 | 883 | 318 | 318 |
| **Total** | **8.158** | **7.874** | **3.485** | **3.474** |

Ringkasan tahlili kata-kata sendiri: **3:81** — perjanjian para nabi: bila datang rasul yang membenarkan kitab mereka, mereka beriman dan menolongnya (walau sudah diberi Kitab dan hikmah); pokok agama sama (keimanan/ketuhanan), syariat (hukum pidana/perdata) dapat berbeda menurut waktu/tempat; "Muhammad membenarkan rasul-rasul terdahulu" = membenarkan Allah mengutus mereka dan menurunkan kitab-kitab, bukan membenarkan seluruh isi kitab-kitab itu sebagaimana terdapat sekarang; isyarat: agama tidak semestinya menjadi sumber permusuhan (Ahli Kitab memusuhi Muhammad, merintangi ajakannya); janji Musa dan Isa untuk mempercayai nabi sesudah mereka; janji disaksikan masing-masing pihak, Allah menjadi saksi pula. **3:82** — yang berpaling = orang Yahudi di masa Rasulullah; mereka tidak mempercayai kenabian Muhammad (= tidak mempercayai perjanjian Musa dan Isa) padahal mengetahui isinya; karena itu dinamakan fasik. **3:83** — celaan atas Ahli Kitab yang menyeleweng setelah kebenaran tampak jelas; langit dan bumi tunduk kepada Allah (sukarela/takluk); Yahudi tidak percaya kepada Muhammad = tidak percaya kepada nabi-nabi mereka sendiri = mencari agama selain Islam; semua makhluk kembali kepada Allah dan diberi balasan; ancaman keras bagi Ahli Kitab. **3:84** — perintah mempercayai Allah (Maha Esa, kuasa tak terbatas), Al-Qur'an, dan wahyu kepada Ibrahim, Ismail, Ishak, Yakub, nabi-nabi keturunan Yakub, Musa, Isa, dan nabi-nabi lain (termasuk yang tidak dikisahkan di Al-Qur'an); kutipan QS 4:163 (wahyu kepada Nuh dan nabi-nabi sesudahnya, Ibrahim, Ismail, Ishaq, Ya'qub, al-Asbath, Isa, Ayyub, Yunus, Harun, Sulaiman; Dawud diberi Zabur) + terjemahannya; Musa dan Isa disebut khusus karena pembicaraan bersangkut-paut dengan Nasrani dan Yahudi; Al-Qur'an disebut dahulu (sebelum kitab-kitab terdahulu) karena Al-Qur'an sumber yang benar untuk mengetahui kitab-kitab sebelumnya; tidak membeda-bedakan derajat para rasul; jangan mempercayai sebagian Al-Qur'an dan mengingkari sebagian yang lain (seperti Yahudi/Nasrani terhadap kitab-kitab mereka). **3:85** — siapa mencari agama selain Islam (atau tidak mau tunduk pada ketentuan Allah) imannya tidak diterima; contoh: musyrik dan yang mengaku bertauhid padahal mempersekutukan Allah (Nasrani yang tidak berhasil membawa pemeluknya tunduk); agama semacam itu hanya tradisi, menyeret ke lembah kehancuran, sumber permusuhan di dunia dan penyesalan di akhirat; di akhirat termasuk orang rugi karena menyia-nyiakan akidah tauhid yang sesuai fitrah.

#### §5.3.2 — Pola equran menghilangkan matn Arab (KEMBALI)

Keenam kalinya pola ini muncul (3:69: 515 kar; 3:71: 235 kar; 3:75: 173 kar; 3:79: 606 kar; kini 3:84: 254 kar). Equran menghilangkan matn Arab pada kutipan panjang; surahquran dipakai sebagai sumber tahlili sesi ini. Pola ini dicatat sebagai temuan lab yang berulang, bukan kesalahan satu ayat.

### §5.4 — Pola ringkas–Mishbah (F-334): 0/5 setelah adjudikasi (mentah 3/5)

Mentah: 8-gram bersama antara ringkas (Wajiz) dan blok Mishbah: 3:81 = 0, 3:82 = 0, 3:83 = 0, 3:84 = **3**, 3:85 = 0 (untuk 3:81 dan 3:82 pengujiannya memakai blok gabungan 81–82, 4.167 kar — tetap 0). Ketiga 8-gram bersama pada 3:84 adalah: "beriman kepada Allah dan kepada apa yang diturunkan", "tidak membeda-bedakan seorang pun di antara mereka dalam", dan "“Kami beriman kepada Allah dan kepada apa yang" — **ketiganya adalah render Indonesia atas klausul ayat 3:84 itu sendiri** (kutipan matn ayat yang diterjemahkan), bukan komentar khas Mishbah. **Adjudikasi: 0/5** — mengikuti preseden adjudikasi koordinator 3:41–45 §9.2 butir 3 (gram bersama yang didikte wording ayat bukan penyalinan uraian). Pola F-334 (ringkas bukan salinan uraian Mishbah) tetap berdiri; ringkas = Wajiz verbatim 5/5 melalui qurano (§5.5).

### §5.5 — Pola ringkas = Wajiz verbatim (5/5)

Panjang ternormalisasi surahquran/qurano: Wajiz 1.290/280/589/997/318 (total 3.474); ringkas 1.288/281/593/1.005/318 (total 3.485). Isi sama modulo artefak spasi/kutip/tanda hubung **dan artefak pemenggalan baris qurano** (3:81 "k etika" vs "ketika"; 3:83 "sec ara" vs "secara" dan "kehendak- Nya" vs "kehendak-Nya"; 3:84 "nab i" vs "nabi" — kata terbelah di batas baris HTML qurano; 3:82 hanya spasi sebelum koma "fasik ," vs "fasik,"; 3:85 sama persis setelah normalisasi). **Ringkas = Wajiz verbatim 5/5 melalui qurano** (pola F-334 terpenuhi; panjang ringkas qurano diekstrak ulang secara independen dari blok "Tafsir Ringkas Kemenag" di halaman HTML). Label "Tafsir Ringkas Kemenag" tetap dipakai apa adanya (F-334, DRAF — perlu konfirmasi cetakan). Ringkasan kata-kata sendiri dari isinya (bukan kutipan R33) — sama dengan ringkasan §5.3.1 (karena ringkas = Wajiz verbatim): para nabi diambil sumpah janjinya untuk membenarkan Muhammad sebagai nabi/rasul terakhir; perjanjian itu mengikat pula kaumnya; agama hakikatnya satu (tauhid) — mengapa mencari agama lain selain Islam; perintah mengimani semua rasul dan kitab-kitab tanpa membeda-bedakan (sebab mengingkari seorang rasul berarti mengingkari semuanya); siapa mencari agama selain Islam setelah terutusnya Muhammad tidak akan diterima karena Allah tidak meridainya.

### §5.6 — "Terjemahan Shihab" vs Tafseer Muntakhab (D-1472): 119/119

Teks "Terjemahan Shihab" di surahquran = **Tafseer Muntakhab verbatim 5/5** pada rentang ini dengan normalisasi kuat (D-1472 kini **119/119** = 114 + 5). Perincian per ayat (normalisasi kuat): 3:81 verbatim (777 vs 778 — Muntakhab menambahkan `.` di akhir); 3:82 verbatim (186 vs 187 — `.` di akhir Muntakhab); 3:83 verbatim (395 vs 396 — `.` di akhir Muntakhab); 3:84 verbatim (794 vs 796 — Muntakhab menambahkan `."` di akhir + gaya apostrof "al-Qur'ân" vs "al-Qur’ân"); 3:85 verbatim (295 vs 296 — `.` di akhir Muntakhab). **Tidak ada pola selisih baru** — selisih-selisih adalah artefak tepi `.`/`."` dan gaya apostrof yang sudah dikenal (preseden 3:65, 3:70, 3:71). Ringkasan kata-kata sendiri dari isinya (teks verbatim lengkapnya ada di payload surahquran; dossier ini tidak mengutipnya ulang kata-per-kata): **3:81** — Allah menekankan keesaan Tuhan dan kesatuan risalah; para nabi disuruh berkata "Kami beriman kepada al-Qur'an yang diturunkan kepada kami" — sebagai penepatan janji dan mengikuti komitmen mereka. **3:82** — yang berpaling sesudah perjanjian adalah orang fasik yang keluar dari agama Allah, dan orang kafir yang mengingkari semua rasul. **3:83** — segala apa yang di langit dan di bumi dijadikan demikian (tunduk kepada Allah); hanya kepada-Nyalah seluruh makhluk akan dikembalikan. **3:84** — Allah menyuruh nabi-nabi-Nya dan orang-orang yang bersamanya berkata "Kami beriman kepada Allah..."; tidak ada perbedaan dalam beriman kepada salah seorang dari mereka; dengan begitu kami telah berserah diri kepada Allah. **3:85** — orang yang mencari agama selain Islam menyengsarakan diri sendiri; mereka berhak merasakan siksa yang pedih.

### §5.7 — Jalalayn — SEIMBANG 5/5

Panjang ternormalisasi: 3:81 1.078; 3:82 116; 3:83 499; 3:84 547; 3:85 221 kar (total 2.461). Ringkasan kata-kata sendiri: **3:81** — ingatlah tatkala Allah mengambil ikrar nabi-nabi; *lam* baris di atas sebagai ibtida/taukid (makna sumpah dalam pengambilan ikrar), *mā* isim maushul ("bagi yang"); "yang Kuberikan kepadamu" — menurut satu qiraat "Kami berikan padamu" (*ātaynā* vs *ātaytu* — varian qiraat, DRAF); rasul yang membenarkan apa yang ada pada mereka adalah Nabi Muhammad saw.; jawaban sumpah ("kamu sungguh-sungguh akan beriman kepadanya serta akan membelanya") — jika kamu menjumpai mereka dalam hal itu; "Apakah kamu berikrar dan menerima perjanjian terhadap yang demikian itu?" — "Kami berikrar" — "Maka saksikanlah atas dirimu dan pengikut-pengikutmu, dan Aku turut menjadi saksi pula bersama kamu". **3:82** — barang siapa berpaling setelah perjanjian tadi, merekalah orang-orang fasik. **3:83** — apakah mereka hendak mencari agama lain dari agama Allah — dengan memakai *yāʾ* (orang-orang yang berpaling tadi) dan ada pula yang memakai *tāʾ* (kamu); padahal kepada-Nya tunduk segala apa yang di langit dan di bumi, baik suka (tanpa keberatan) maupun terpaksa (dengan sarana yang membuat mereka tunduk); "kepada-Nya mereka dikembalikan" dengan *tāʾ* dan *yāʾ*; hamzah/kata tanya di awal ayat sebagai sanggahan. **3:84** — katakanlah hai Muhammad: "Kami beriman kepada Allah dan kepada apa yang diturunkan kepada kami dan yang diturunkan kepada Ibrahim, Ismail, Ishak, Yakub dan anak-anaknya, dan apa yang diberikan kepada Musa, Isa dan para nabi dari Tuhan mereka. Tidaklah kami beda-bedakan seorang pun di antara mereka" (dalam membenarkan dan mendustakan) "dan kami berserah diri kepada-Nya" (tulus ikhlas dalam menunaikan ibadah); ekor 3:84 adalah sabab 3:85 — "Ayat berikut diturunkan mengenai orang-orang yang murtad dan menggabungkan diri dengan orang-orang kafir" (lihat §5.9). **3:85** — barang siapa mencari agama selain agama Islam, maka tidaklah akan diterima dan di akhirat ia termasuk orang-orang yang merugi, karena tempat tinggalnya ialah neraka di mana ia akan menetap selama-lamanya.

### §5.8 — Mokhtasar — SEIMBANG 5/5

Panjang ternormalisasi: 3:81 880; 3:82 194; 3:83 533; 3:84 662; 3:85 268 kar (total 2.537). Ringkasan kata-kata sendiri: **3:81** — ingatlah wahai Rasul ketika Allah mengambil janji yang kokoh dari para Nabi: "Sungguh jika Aku memberi kalian kitab suci dan hikmah, dan salah satu di antara kalian mencapai tempat/kedudukan tertentu, kemudian datang kepada kalian seorang Rasul dari sisi-Ku yang membenarkan kitab suci dan hikmah yang ada pada kalian, maka kalian benar-benar akan beriman kepada ajaran yang dibawanya dan menolongnya dengan menjadi pengikutnya. Apakah kalian mengakui hal itu dan mengambil janji-Ku yang sangat kokoh?" — "Kami mengakuinya." — "Bersaksilah terhadap diri kalian sendiri dan umat-umat kalian. Dan Aku bersama kalian termasuk orang yang bersaksi atas diri kalian dan diri mereka." **3:82** — barang siapa berpaling setelah ada janji yang diperkuat dengan kesaksian dari Allah dan para rasul-Nya, mereka itulah orang-orang yang keluar dari agama Allah dan dari ketaatan kepada-Nya. **3:83** — apakah orang yang keluar dari agama Allah itu hendak mencari agama lain selain agama yang Allah pilihkan (yaitu Islam)? Padahal hanya kepada Allah semua makhluk di langit dan bumi tunduk dan berserah diri, baik sukarela (orang mukmin) maupun terpaksa (orang kafir); hanya kepada-Nya semua makhluk dikembalikan pada hari kiamat untuk penghitungan amal dan balasan. **3:84** — katakanlah wahai Rasul: "Kami beriman kepada Allah sebagai Rabb yang berhak disembah; kami taat dengan menjalankan perintah-Nya; kami beriman kepada wahyu yang diturunkan kepada kami, kepada Ibrahim, Ismail, Ishak, Ya'qub, kepada para nabi dari keturunan Ya'qub, dan kepada apa yang diberikan kepada Musa, Isa, dan semua nabi lainnya (kitab-kitab suci dan mukjizat-mukjizat dari Rabb mereka), tanpa membeda-bedakan (beriman kepada satu nabi dan ingkar kepada nabi lain). Kami tunduk dan berserah diri kepada Allah Ta'ala." **3:85** — barang siapa mencari agama lain di luar agama yang diridai Allah (Islam), maka agamanya tidak akan diterima Allah; kelak di akhirat ia termasuk golongan orang-orang yang merugikan diri sendiri, karena dimasukkan ke dalam neraka.

### §5.9 — Asbab al-nuzul — SATU BARU MASUK DRAF (3:85)

**Satu klaim asbabun nuzul baru untuk rentang ini — status: MASUK daftar DRAF** (§9.2 butir 5), seperti asbab 3:61, 3:65, 3:68, 3:71–73, dan 3:77–79:

1. **Asbab 3:85 — Jalalayn (ekor 3:84):** "Ayat berikut diturunkan mengenai orang-orang yang murtad dan menggabungkan diri dengan orang-orang kafir." Satu sumber (Jalalayn) — perlu verifikasi dari sumber asbab primer (al-Wahidi, al-Suyuti, dll.) sebelum diputuskan; **jangan diputus di sini**. Rujukan silang: tema murtad juga dibahas Mishbah 3:85 (fiqh murtad + pendapat Imam Syafi'i) dan tahlili 3:84 menyebut "orang-orang yang murtad" hanya sebagai pengantar ayat berikut dalam Jalalayn — bukan klaim asbab tersendiri dari tahlili.

**Bukan asbab (ilustrasi/contoh/hadis terkait, dicatat agar tidak disalahartikan sebagai sabab):** contoh Ibrahim–Luth, Nuh–Ibrahim, Adas–Yunus, Yahya–Isa (Hamka 3:81) adalah contoh saling percaya antar nabi, bukan sabab; contoh raja Heraclius (Hamka 3:83) adalah ilustrasi *karhan*, bukan sabab; Goethe, H.G. Wells, Theosofie, Bahai, "MOHAMMEDANISM"/"ISLAMOLOGY" (Hamka 3:85) adalah ilustrasi modern, bukan sabab; identifikasi "orang Yahudi di masa Rasulullah" (tahlili 3:82) adalah identifikasi مخاطب, bukan riwayat sabab; kepala blok Mishbah 81–82 yang rusak berat memuat fragmen "...bahwa ayat ini turun di menanamkan akidah tauhid..." yang **tidak dapat dibaca andal** — tidak dicatat sebagai klaim asbab.

**Dua dugaan salah cetak/OCR baru (DRAF, preseden D13/D14):** (a) Mishbah blok AYAT 84: "Pada ayat 82 ini, telah diuraikan bahwa walau nabi silih berganti datang..." — konteksnya merujuk uraian ayat-ayat sebelumnya (81–82/83); penyebutan "ayat 82" di awal uraian ayat 84 **diduga salah cetak/OCR** (kemungkinan "ayat-ayat yang lalu" atau "ayat 83"); dicatat berlabel, verifikasi cetak bila memungkinkan. (b) Mishbah blok AYAT 85: "(baca kembali QS. al-Baqarah [2]: 17)" untuk hukum murtad (amal terhapus bagi yang mati dalam kemurtadan; amal tidak terhapus bagi yang kembali) — ayat yang dimaksud hampir pasti **2:217** (ayat murtad), bukan 2:17 (perumpamaan api); **diduga salah cetak/OCR, yang benar 2:217**; dicatat berlabel, verifikasi cetak bila memungkinkan. (c) Mishbah blok AYAT 84: idiom *ʿalā* vs *ilā* tertulis garbled "(1d) dala ... (4!) #4" — derau OCR, bukan varian isi; dicatat sebagai derau, bukan dugaan rujukan.

Klaim di atas dibaca dari Jalalayn (TERVALIDASI sebagai isi tafsir tersebut), tetapi perlu verifikasi dari sumber asbab (al-Wahidi, al-Suyuti, dll.) sebelum diputuskan — **jangan diputus di sini**. Tidak ada klaim asbab baru untuk 3:81, 3:82, 3:83, dan 3:84.

## §6 — Waqf

**Tanzil (kumulatif dari awal mushaf, s.d. 3:85):** ۖ192 / ۗ147 / ۚ199 / ۙ6 / ۘ4 / ۛ4 / ۞23 — **total 575** (delta rentang: ۖ+1, ۚ+2 — ketiganya dari 3:81). Surah 3 saja s.d. 3:85 = 85 (ۖ31 / ۗ30 / ۚ20 / ۞4). Angka s.d. 3:80 (572) terkonfirmasi ulang persis oleh hitung ulang sesi ini.

**Bimas:** waqf 3:81–85 **TIDAK TERSEDIA** (lubang ke-17) — tidak ada tambah/tukar/hapus yang dapat dilaporkan; kumulatif Bimas tetap **647 tanda** (s.d. 3:15: ۖ47/ۗ374/ۚ132/ۙ59/ۘ8/ۛ6/۞20). Pola tukar waqf Bimas (7 tukar di 3:6–10, 6 tukar di 3:11–15) tidak dapat dilanjutkan tanpa payload.

## §7 — Daftar DRAF (D-3345–D-3419, 75 butir sekuensial)

### §7.1 — Teks dan terjemahan (D-3345–D-3367, 23 butir)

- **D-3345** — Token rentang 96 (3:81=33, 3:82=7, 3:83=14, 3:84=29, 3:85=13). Kumulatif Surah 3 s.d. 3:85 = **1.477**; Juz 3 = **2.522**; total lab **7.593 token + 29 kata Fatihah**. QC kata berjenis `word` = Bayna = 96, selisih 0. **TERVALIDASI.**
- **D-3346** — SHA-256 per ayat (3:81 `e6d688f6…929b0`, 322 kar, 609 byte; 3:82 `40271d60…e4e37`, 64 kar, 122 byte; 3:83 `d96174c3…029da`, 127 kar, 241 byte; 3:84 `97211d9c…2834`, 268 kar, 508 byte; 3:85 `7ca2d749…f021`, 107 kar, 202 byte). **TERVALIDASI.**
- **D-3347** — Codepoint Tanzil rentang: syaddah 23, dagger 19, waslah 14, maddah 9, U+06DF 3 (kata QAC 3:81:26, 3:81:29, 3:82:5), U+0654 1 (kata QAC 3:85:11), tatweel 2 (kata QAC 3:81:5, 3:85:11), U+06E2 0, U+06E5 3 (kata QAC 3:81:19, 3:83:5, 3:84:28), U+06E6 1 (kata QAC 3:81:18), U+06E7 1 (kata QAC 3:81:5), U+06ED 0, fathatan 3, dammatan 2, kasratan 3, sukun 49. **TERVALIDASI** (posisi kata penomoran QAC, diverifikasi programatis).
- **D-3348** — Tidak ada codepoint baru vs Surah 2 (himpunan codepoint rentang ini ⊆ himpunan Surah 2 — diverifikasi programatis atas seluruh berkas Tanzil). **TERVALIDASI.**
- **D-3349** — Quran.com `text_uthmani` STRICT: **0/5** (kelima ayat berbeda hanya oleh tatweel; 10 sisipan pada 10 kata: 3:81:4, 3:81:9, 3:81:33, 3:82:5, 3:82:7, 3:83:9, 3:84:11, 3:84:12, 3:85:4, 3:85:13); 5/5 setelah strip tatweel. Seri identik Surah 3 s.d. 3:85: **22/85** strict. Waqf QC = Tanzil 5/5. **TERVALIDASI.**
- **D-3350** — AlQuranCloud `quran-uthmani`: **1/5 identik** (3:82) — beda: tambahan mīm kecil ×8 (U+06E2 ×3 sesudah kasratan: 3:81:9, 3:81:10, 3:84:25; U+06ED ×5 sesudah fathatan/dammatan: 3:81:13, 3:81:14, 3:83:11, 3:83:12, 3:85:5), substitusi 3:81:5 (Tanzil tatweel+U+06E7 → AQC U+06E6), dan substitusi 3:85:11 (Tanzil tatweel+U+0654 → AQC U+0621). **TERVALIDASI** (AQC bukan saksi utama — D-138).
- **D-3351** — Quran.com array `words`: kata berjenis `word` = 33/7/14/29/13 = QAC; tiap ayat punya 1 kata berjenis `end` (penanda akhir ayat) yang dikeluarkan dari hitungan — konvensi yang sama seperti rentang sebelumnya. **TERVALIDASI.**
- **D-3352** — Bayna.co 200; tombol mentah 33/7/14/29/13 = QAC 5/5 (tanpa pemecahan kata pada rentang ini); meta 33/7/14/29/13; teks cocok; waqf = Tanzil 5/5 (3:81 ۚ×2, ۖ×1). **TERVALIDASI.**
- **D-3353** — **Live re-fetch Bimas sesi ini GAGAL lagi (ketujuh belas kalinya berturut-turut)**: `web-api.qurankemenag.net` mengembalikan **403** (`{"code":403,"message":"Forbidden"}`, 34 byte) untuk `/api/verses/3/81` dan `/api/quran/3/81`; `quran.kemenag.go.id/quran/3` hanya shell Angular 4.999 byte (ukuran sama persis dengan lubang ke-13, ke-14, ke-15, dan ke-16). **DRAF.**
- **D-3354** — **Terjemahan Kemenag 2019 untuk 3:81–85 TIDAK TERSEDIA**: tidak ada payload tersimpan untuk ayat-ayat ini. Tidak dikutip apa pun sebagai 2019. Perlu pembacaan langsung ulang (live browser). **TERBUKA.**
- **D-3355** — Latin Bimas 3:81–85 **TIDAK TERSEDIA** (alasan yang sama). **TERBUKA.**
- **D-3356** — Catatan kaki Bimas 3:81–85 **TIDAK DIKETAHUI** — bukan "tidak ada". Nomor terakhir terverifikasi tetap no. 86 (3:13). **TERBUKA.**
- **D-3357** — Waqf Bimas 3:81–85 **TIDAK TERSEDIA** — tidak ada tambah/tukar/hapus yang dapat dilaporkan; kumulatif Bimas tetap 647 tanda (s.d. 3:15). **TERBUKA.**
- **D-3358** — Saheeh: 5/5 verbatim (dari `qc-3-81-85/qc-3-{81..85}.json`); `<sup>` 1, pada 3:81 (`foot_note=196063` sesudah "My commitment?"); U+00AD 0; petik ganda 3:81=8, 3:82=0, 3:83=0, 3:84=2, 3:85=0 (semua berpasangan di dalam ayat); **ujaran malaikat 3:47 tetap tanpa tutup yang dapat diidentifikasi** (TERBUKA); tidak ada kata "malaikat"/"Jibril" pada Saheeh rentang ini. **TERVALIDASI.**
- **D-3359** — R33: 5/5 verbatim (bukan saksi 2019); `<sup>` 1, pada 3:81 (`foot_note=135081` sesudah "menolongnya.\""); U+00AD 0; petik ganda 3:81=8, 3:82=0, 3:83=0, 3:84=2, 3:85=0 (semua berpasangan di dalam ayat; tidak ada pola petik lintas ayat). **TERVALIDASI.**
- **D-3360** — Pra-2019 (AQC `id.indonesian`): 5/5 terbaca; "Sungguh, apa saja yang Aku berikan kepadamu" + "Kami mengakui" + "saksikanlah (hai para nabi)" 3:81 (R33: "Manakala Aku memberikan kitab dan hikmah kepadamu" + "Kami setuju" + "bersaksilah kamu (para nabi)"); "Barang siapa yang berpaling sesudah itu, maka mereka itulah orang-orang yang fasik" 3:82 (R33: "Maka barang siapa berpaling setelah itu, mereka itulah orang yang fasik"); "kepada-Nya-lah menyerahkan diri segala apa yang di langit dan di bumi" 3:83 (R33: "apa yang di langit dan di bumi berserah diri kepada-Nya"); "Katakanlah:" + "Ishaq, Ya'qub" + "seorangpun" 3:84 (R33: "Katakanlah (Muhammad)," + "Ishak, Yakub" + "seorang pun diantara mereka"); "(agama itu)daripadanya" tanpa spasi 3:85; petik ganda 3:81=8, 3:82=0, 3:83=0, 3:84=2, 3:85=0 — semua berpasangan di dalam ayat (tidak ada pola lintas ayat). **TERVALIDASI.**
- **D-3361** — **Batas mushaf BARU rentang ini** — halaman 61 DIBUKA 3:84; rukuk 50 DIBUKA 3:81; rubʿ 24 (hizb 6) BERLANJUT (dibuka 3:75); QC + AQC sepakat atas kelima ayat. **TERVALIDASI.**
- **D-3362** — Hitungan waqf kumulatif Tanzil s.d. 3:85 (dari awal mushaf): ۖ192 / ۗ147 / ۚ199 / ۙ6 / ۘ4 / ۛ4 / ۞23 (total 575; delta rentang ۖ+1, ۚ+2 — ketiganya 3:81). Surah 3 saja s.d. 3:85 = 85 (ۖ31 / ۗ30 / ۚ20 / ۞4). Angka s.d. 3:80 (572) terkonfirmasi ulang persis oleh hitung ulang sesi ini. **TERVALIDASI.**
- **D-3363** — U+06D5 di teks Tanzil rentang ini = 0; **dan 0 di seluruh berkas Tanzil** (verifikasi programatis atas 6.236 baris sesi ini). Daftar Bimas "3:4:6 (berikutnya 3:49, 3:97)" tetap DRAF sisi Bimas — **3:49 tetap TIDAK TERVERIFIKASI** karena Bimas tidak terbaca (sisi Tanzil 3:49 = 0). **TERVALIDASI** (sisi Tanzil; sisi Bimas TERBUKA).
- **D-3364** — U+06E2 = 0 di Tanzil rentang ini; kumulatif Surah 3 s.d. 3:85 tetap 16 (s.d. 3:80 = 16). U+06E5 = 3 di Tanzil rentang ini (3:81:19, 3:83:5, 3:84:28); **kumulatif Surah 3 s.d. 3:85 NAIK 12 → 15**. U+0654 = 1 di Tanzil rentang ini (3:85:11 `al-ākhirati`) — muncul kembali setelah 3:77:14. AQC menambahkan mīm kecil ×8 di atas Tanzil (U+06E2 ×3 sesudah kasratan, U+06ED ×5 sesudah fathatan/dammatan), plus 2 substitusi (lihat §3.8). **TERVALIDASI.**
- **D-3365** — **D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞)** — dihitung ulang sesi ini dengan metode kanonik (normalisasi waslah→alif DAHULU). Kelima ayat rentang ini masing-masing ukuran grup 1 — tidak ada ayat identik/paralel baru pada tingkat ayat. **TERVALIDASI.**
- **D-3366** — **Paralel frasa BARU rentang ini:** `akhadha Allāhu mīthāqa` 3/3 (3:81, 3:187, 5:12); `wa-idh akhadha` 3/3 (3:81, 3:187, 7:172); `limā maʿakum` 3/3 (2:41, 3:81, 4:47); `mina al-shāhidīn` 4/4 (3:81, 5:113, 21:56, 28:44); `fa-ulāʾika humu al-fāsiqūn` 3/3 (3:82, 5:47, 24:55); `humu al-fāsiqūn` 6/6 kata-murni (3:82, 5:47, 9:67, 24:4, 24:55, 59:19); `dīni Allāh` 3/3 (3:83, 24:2, 110:2); `man fī al-samāwāt wa-l-arḍ` 8/8; `fī al-samāwāt wa-l-arḍ` 30/30; `al-samāwāt wa-l-arḍ` 133/133; `ṭawʿan wa-karhan` 2/2 (3:83, 13:15); `āmаnnā bi-Allāh` 8/8; `wa-mā ūtiya Mūsā wa-ʿĪsā` 2/2 (2:136, 3:84); `lā nufarriqu bayna aḥadin minhum` 2/2 (2:136, 3:84); `nufarriqu bayna aḥad` 3/3 (2:136, 2:285, 3:84); `bayna aḥadin minhum` 3/3 (2:136, 3:84, 4:152); `wa-naḥnu lahu muslimūn` 4/4 (2:133, 2:136, 3:84, 29:46); `wa-huwa fī al-ākhirati` 2/2 (3:85, 5:5); `mina al-khāsirīn` 10/10; `min rabbihim` 16/16. Dikonfirmasi ulang: `fī al-ākhirati` 24/24 kata-murni. **TERVALIDASI.**
- **D-3367** — Qiraat selain Hafs seluruhnya **DRAF** (tidak ada tabel varian dari ingatan/agregator); rasm Utsmani lapis utama, imla'i belum diputuskan. **DRAF** (status berdiri). Catatan: Jalalayn 3:81 menyebut varian qiraat "Kami berikan padamu" (*ātaynā* vs *ātaytu*) dan Jalalayn 3:83 menyebut varian *yāʾ*/*tāʾ* — dicatat sebagai isi Jalalayn, bukan tabel varian lab.

### §7.2 — Anotasi (D-3368–D-3387, 20 butir)

- **D-3368** — Komposisi: **54 berkonten (50 TERVALIDASI + 4 DRAF) + 36 fungsi + 6 nama diri = 96**. Per ayat: 3:81 = 21+12+0; 3:82 = 3+4+0; 3:83 = 10+4+0; 3:84 = 13+10+6; 3:85 = 7+6+0. Kumulatif Surah 3 s.d. 3:85 = **1.477 token**. **TERVALIDASI.**
- **D-3369** — **37 akar berkonten berbeda; 41 lema** (34 akar berlema 1; 3 akar berlema >1: sh-h-d *shahida*+*shāhid*, b-gh-y *baghā*+*ibtaghā*, s-l-m *aslama*+*muslim*+*islām*). **TERVALIDASI.**
- **D-3370** — **Total akar lab TETAP 502 (492 TERVALIDASI, 10 DRAF)** — 0 akar baru sesi ini. Daftar 10 DRAF tidak berubah. **TERVALIDASI.**
- **D-3371** — Verifikasi keberadaan: **37 dari 37 akar HIT** pola eksak `| akar |` atas 554 berkas `.md` (hit terkecil ʾ-ṣ-r 4, q-r-r 5, s-b-ṭ 7, kh-s-r 9, k-r-h 12) — keempat hit terkecil diverifikasi sebagai pencatatan akar lab yang sah (ʾ-ṣ-r: 2:286:24; q-r-r: 2:84:13 dan 2:36:16; s-b-ṭ: 2:136:14 dan 2:140:8; kh-s-r: 2:27:20, 2:64:13, 2:121:15; k-r-h: 2:216:5 dan 2:216:9). **TERVALIDASI.**
- **D-3372** — Lokus DRAF: **4** (ʾ-l-h ×3, ʾ-kh-r ×1). **TERVALIDASI.**
- **D-3373** — ʾ-l-h ×3 (3:81:3, 3:83:3, 3:84:3) — DRAF (perdebatan a-l-h vs ism ʿalam tidak diputus; §11 A1 TAHAN DRAF). **DRAF.**
- **D-3374** — ʾ-kh-r ×1 (3:85:11, *al-ākhirah* — N) — DRAF (§11 A4; saksi akar 2:62:12). **DRAF.**
- **D-3375** — Ẓarf: **saksi 88 = *baʿda* 3:82:3 DIKUNCI koordinator 2026-12-01** (§9.2 butir 3). **TERVALIDASI.**
- **D-3376** — *baʿda* 3:82:3 (T, berakar b-ʿ-d → berkonten) = **saksi 88 (DIKUNCI koordinator 2026-12-01)** (penomoran per-lokus; preseden: *baʿda* 2:120:19 saksi 10, 2:164:27 saksi 27, 3:80:10 saksi 87). **TERVALIDASI.**
- **D-3377** — *wa-idh* 3:81:1 (T, tanpa akar → fungsi) — ketegangan D-1509: *idh* telanjang pernah dinomori saksi 29/30 dan lokus *idh* lain dicatat sebagai lokus baru saksi 74 (3:42:1, 3:44:10, 3:44:19, 3:45:1, 3:55:1), tetapi praktik dossier 2:217–241 dan putusan *idh* 3:80:11 memperlakukan token *idhā*-family tanpa akar sebagai fungsi tanpa penomoran; TIDAK dinomori sesi ini. **DRAF** (menunggu putusan manusia, §11 B5). **TERVALIDASI** (pencatatan; penomoran TAHAN DRAF).
- **D-3378** — Lokus baru saksi lama: `maʿakum` 3:81:16 dan 3:81:31 (LOC, tanpa akar) = lokus baru **saksi 22** (*maʿa* 2:153:9; preseden 3:43:6, 3:53:8); `bayna` 3:84:24 (LOC, berakar b-y-n) = lokus baru **saksi 72** (*bayna* 3:3:7; preseden D-2279, D-2360). **TERVALIDASI.**
- **D-3379** — Bukan saksi: `lamā` 3:81:6 (EMPH + REL); `min` 3:81:8, 3:81:32, 3:84:20 (P); `thumma` 3:81:11 (CONJ); `limā` 3:81:15 (P + REL); `bihi` 3:81:18 (P + PRON); `ʿalā` 3:81:23, 3:84:9 (P); `dhālikum` 3:81:24 (DEM); `wa-anā` 3:81:30 (REM + PRON); `faman` 3:82:1 (REM + COND); `dhālika` 3:82:4 (DEM); `fa-ulāika` 3:82:5 (RSLT + DEM); `humu` 3:82:6 (PRON); `walahu` 3:83:5 (CIRC + P + PRON); `man` 3:83:7 (REL); `fī` 3:83:8, 3:85:10 (P); `wa-ilayhi` 3:83:13 (CIRC + P + PRON); `wamā` 3:84:4, 3:84:7, 3:84:15 (CONJ + REL); `ʿalaynā` 3:84:6 (P + PRON); `minʾhum` 3:84:26 (P + PRON); `wanaḥnu` 3:84:27 (REM + PRON); `lahu` 3:84:28 (P + PRON); `lā` 3:84:22 (NEG); `waman` 3:85:1 (REM + COND); `falan` 3:85:6 (RSLT + NEG); `minʾhu` 3:85:8 (P + PRON); `wahuwa` 3:85:9 (REM + PRON); `mina` 3:85:12 (P). **3 lokus LOC; 2 lokus T** pada rentang ini. **TERVALIDASI.**
- **D-3380** — Nama diri: **6** (Ibrāhīm 3:84:10, Ismāʿīl 3:84:11, Isḥāq 3:84:12, Yaʿqūb 3:84:13, Mūsā 3:84:17, ʿĪsā 3:84:18 — semuanya PN tanpa akar). *al-islām* 3:85:4 (PN berakar s-l-m TERVALIDASI) = berkonten TERVALIDASI, bukan nama diri. **TERVALIDASI.**
- **D-3381** — Bayna: tombol 33/7/14/29/13 = QAC 5/5, tanpa pemecahan token; `data-r` **0 mismatch** (termasuk *al-islāmi* 3:85:4 — Bayna `data-r='سلم'` = QAC s-l-m); waqf Bayna = Tanzil 5/5 (3:81 ۚ×2, ۖ×1). Tidak ada lokus QAC-tanpa-akar yang diberi `data-r` oleh Bayna. **TERVALIDASI.**
- **D-3382** — QAC morfologi 96/96 lokus 200; tidak ada lokus tanpa halaman morfologi; **tidak diperlukan pengganti** — batas D-1561 tidak terpicu. **TERVALIDASI.**
- **D-3383** — Quran.com kata (jenis `word`) = QAC 5/5 (33/7/14/29/13); `text_uthmani` 0/5 strict, 5/5 setelah strip tatweel (10 sisipan tatweel QC di atas Tanzil pada 10 kata). **Hitungan token 96 dihitung tim anotasi dari QAC/QC/Tanzil dan DIKONFIRMASI tim teks** (dossier teks 3:81–85 D-3345: 96, selisih 0). **TERVALIDASI.**
- **D-3384** — Catatan leksikal: *iṣrī* 3:81:25 (ʾ-ṣ-r — akar yang sama dengan *iṣran* 2:286:24); *al-asbāṭ* 3:84:14 (s-b-ṭ — sama dengan 2:136:14, 2:140:8); *yabtaghi* bentuk VIII 3:85:2 vs *yabghūna* bentuk I 3:83:4 (satu akar b-gh-y, dua lema); *al-islām* 3:85:4 (PN berakar → berkonten). **TERVALIDASI.**
- **D-3385** — Glitch render tokenline: halaman morfologi 3:81:22 sempat menampilkan akar sebagai "��-kh-dh" — teks head halaman menyatakan eksplisit "The verb's triliteral root is hamza khā dhāl ( أ خ ذ )" — akar dicatat ʾ-kh-dh, sama dengan 3:81:2. **TERVALIDASI.**
- **D-3386** — Pertanyaan tim anotasi untuk koordinator (D-3386 berkas kerja) — **DIJAWAB koordinator §9.2 butir 2–4**: (1) 0 akar baru, total lab tetap 502 (492 T, 10 D) DIKONFIRMASI; (2) *baʿda* 3:82:3 = saksi 88 DIKUNCI (nomor baru per-lokus); (3) *wa-idh* 3:81:1 dibiarkan tanpa nomor (D-1509 TAHAN DRAF); (4) hitungan token 96 DIKONFIRMASI (tim teks: 96, selisih 0). **TERVALIDASI.**
- **D-3387** — Lema: ʾ-t-y dihitung 1 lema (*ātā* — *ūtiya* 3:84:16 bentuk pasif verba yang sama, bukan lema kedua; bandingkan n-z-l *unzila* ×2 = 1 lema *anzala*); konvensi lema tetap TAHAN DRAF per §11 F3. **TERVALIDASI.**

### §7.3 — Tafsir (D-3388–D-3407, 20 butir)

- **D-3388** — Hamka 5/5, total **20.438 karakter** (3:81 6.065; 3:82 526; 3:83 2.768; 3:84 1.589; 3:85 9.490). Termasuk sampah OCR 1.723 kar (derau kecil 43 kar di segmen 81 + kolom mushaf ayat 86–91 1.680 kar di segmen 85); bersih ≈ **18.715 kar**. **TERVALIDASI.**
- **D-3389** — Hamka 3:81 (6.065 kar): perjanjian Allah dengan nabi-nabi (dua tingkat: saling percaya antar rasul + mengakui nabi yang akan datang); Sa'ad bin Jubair, Qatadah, Thawus, al-Hasan, as-Suddy; hadis Abu Ya'la dari Jarir (Musa hidup akan mengikut Muhammad); contoh tidak sezaman (Ibrahim–Luth 29:26, Nuh–Ibrahim 37:83, Adas–Yunus, Yahya–Isa); al-Kisaa'i ("orang-orang yang beserta dengan nabi-nabi"); basyarah; Isa: Paraclet/Penghibur; ikrar = sikap hidup; intisari ajaran semua nabi = ISLAM. **TERVALIDASI.**
- **D-3390** — Hamka 3:82 (526 kar, terpendek rentang ini): berpaling dari kesatuan = fasik (durhaka); membentuk agama atas nama seorang nabi lalu menyisihkan diri; nabi-nabi bersatu, umat-umat berpecah. **TERVALIDASI.**
- **D-3391** — Hamka 3:83 (2.768 kar): agama Allah = menyerah tulus-ikhlas; alam semesta tunduk (matahari/bumi/bulan/bintang; manusia mesti tua, mesti mati); *thau'an* vs *karhan* (contoh raja Heraclius); kembali kepada Tuhan juga akhirnya. **TERVALIDASI.**
- **D-3392** — Hamka 3:84 (1.589 kar): wahyu dan hikmat kepada para nabi (Taurat, Injil, Zabur); tidak berpilih kasih — semua nabi sama mulia/tugas/jasa (*Mujtab*, *Mushthafa*); ujung ayat: ISLAM. **TERVALIDASI.**
- **D-3393** — Hamka 3:85 (9.490 kar, terpanjang rentang ini): agama sebenar-benar agama = menyerah diri; Goethe; Islam = persatuan umat manusia (tanpa perbedaan kulit/keturunan); H.G. Wells, Theosofie, Bahai; "MOHAMMEDANISM" (gagal) lalu "ISLAMOLOGY"; beragama tanpa penyerahan = gerak-gerik mati; iman dan Islam ibarat pohon (teras = iman, pengubar = Islam); Islam = masuk damai (*as-Silmi*); syariat berubah, akidah tidak; Islam sejati untuk perikemanusiaan seluruhnya. **TERVALIDASI.**
- **D-3394** — Pemotongan segmen Hamka: **rantai tersambung** — segmen 81 dimulai di 337158, tepat di ujung segmen 80 (dossier 3:76–80), tanpa celah/tumpang-tindih. Label `(pangkal ayat N)` untuk 81, 83, 84, 86; **tidak ada label `(pangkal ayat 82)` maupun `(pangkal ayat 85)` di wilayah Surah 3**; komentar 82 dan 85 dipisah pada blok kutipan "(ayat 82)" (343224) dan "(ayat 85)" (348110) (81 = 337158–343224; 82 = 343224–343751; 83 = 343751–346520; 84 = 346520–348110; 85 = 348110–357601); sampah OCR 43 kar di segmen 81 + 1.680 kar di segmen 85 (kolom mushaf 86–91); karakter Arab di luar sampah = 0; **tidak ada flag "Maryam 19:53" pada rentang ini** (pencarian Idris/19:53/19:57: 0). **TERVALIDASI.**
- **D-3395** — Halaman Hamka: 3:81 824–825; 3:82 826; 3:83 826–827; 3:84 827–828; 3:85 828–831 — semua inferensi dari header "824 Tafsir Al-Azhar", "(Ayat 81-83) 825", "826 Tafsir Al-Azhar", "(Ayat 84) 827", "828 Tafsir Al-Azhar", "(Ayat 85) 829", "830 Tafsir Al-Azhar", "(Ayat 86-88) 831" — **DRAF**. **TERVALIDASI** (inferensi DRAF).
- **D-3396** — Mishbah **5/5, total blok distinct 16.917 karakter** (blok 81–82 4.167; blok 83 3.736; blok 84 5.626; blok 85 3.388). Blok gabungan: 81–82 (81 bersama 82); 83, 84, 85 berdiri sendiri. **TERVALIDASI.**
- **D-3397** — Mishbah 3:81–82 gabungan (4.167 kar): kepala blok ±591 kar rusak berat (OCR) — tidak ada klaim asbab yang dapat dibaca andal; kaidah rasul benar vs bohong; "Tidaklah wajar para nabi dan rasul menyuruh kamu menjadikan malaikat-malaikat dan para nabi sebagai tuhan-tuhan" (kutipan isi 3:80); dua pendapat perjanjian (langsung dari Allah di satu alam; antar nabi disaksikan Allah); rantai Musa→Isa→Muhammad; 3:82 — berpaling = fasik (keluar dari lingkungan ketaatan). **TERVALIDASI.**
- **D-3398** — Mishbah 3:83 (3.736 kar): kepatuhan suka (fitrah/harapan) vs terpaksa (tidak mampu mengelak); hukum alam konsisten (air, matahari); manusia diberi daya memilih tetapi tidak mutlak; QS al-Qashash [28]: 71–72 dan QS az-Zukhruf [43]: 13; Allah *Qāhir*; semua hanya kepada Allah dikembalikan. **TERVALIDASI.**
- **D-3399** — Mishbah 3:84 (5.626 kar): perintah menyatakan iman secara tegas (Muhammad bersama umatnya); idiom *ʿalā* vs *ilā* (garbled OCR "(1d) dala ... (4!) #4" — derau, bukan varian isi); QS al-Ma'idah [5]: 83; Muhammad menyempurnakan (bukan merombak) — bangunan Islam (Adam → nabi-nabi → Muhammad, batu terakhir; 9 Dzulhijjah, haji Wada', QS al-Ma'idah [5]: 3); redaksi jamak "kami percaya" = kesatuan/persatuan; Islamnya alam raya. **TERVALIDASI.**
- **D-3400** — Mishbah 3:85 (3.388 kar): mencari agama selain Islam = tidak diterima (dunia) + rugi (akhirat); QS al-Furqan [25]: 23 (amal jadi debu); hadis amal tertolak; pola *yabtaghī* (*tāʾ* = keterpaksaan/berat — sama seperti pola 3:80 *tattakhidhū*); dua sanksi (duniawi masih mungkin dielakkan, ukhrawi tidak); murtad (Imam Syafi'i; rujukan "QS. al-Baqarah [2]: 17" diduga 2:217 — lihat D-3407). **TERVALIDASI.**
- **D-3401** — Folio Mishbah: 3:81–82 → 128–130; 3:83 → 130–131; 3:84 → 131–134; 3:85 → 134–135 (baris 7.124/7.234/7.321/7.450/7.525; kalibrasi 53,9 baris/folio). Semua inferensi — **DRAF**. **KOREKSI struktur blok (vs dossier 3:76–80 §5.2):** "AYAT 80" baris 7068–7123 adalah blok sendiri (raw 318911–321462); "Kelompok III ayat 81-82" baris 7124–7233 adalah blok terpisah (raw 321462–325740) — bukan satu blok 80–82. **Tidak ada penanda "AYAT 81" maupun "AYAT 82" tersendiri di wilayah Surah 3** — komentar hadir dalam blok gabungan "Kelompok III ayat 81-82" (teks ayat 81 di offset-norm 591 dan ayat 82 di 1.096 di dalam blok). **TERVALIDASI** (inferensi DRAF; koreksi struktur TERVALIDASI).
- **D-3402** — Tahlili 5/5 (surahquran 2.412/545/1.312/3.007/882 kar, total 8.158; equran mentah 2.412/545/1.315/2.719/883 kar, total 7.874). **Pola equran menghilangkan matn Arab KEMBALI** — **3:84: 254 kar** (1 kutipan: QS 4:163); 3:81 hanya beda spasi/gaya transliterasi; 3:82 norm-equal; 3:83 norm-equal; 3:85 norm-equal. Isi: 3:81 perjanjian para nabi + pokok agama sama/syariat berbeda + isyarat anti-permusuhan; 3:82 Yahudi masa Rasulullah = fasik; 3:83 celaan Ahli Kitab + langit/bumi tunduk + ancaman keras; 3:84 perintah beriman (Allah, Al-Qur'an, wahyu para nabi; QS 4:163; Musa/Isa disebut khusus; Al-Qur'an disebut dahulu) + tidak membeda-bedakan; 3:85 iman tidak diterima (musyrik, Nasrani) + rugi di akhirat. **TERVALIDASI.**
- **D-3403** — Wajiz 5/5 (surahquran 1.290/280/589/997/318; qurano ringkas 1.288/281/593/1.005/318); ringkas = Wajiz verbatim 5/5 modulo spasi/kutip/tanda hubung + artefak pemenggalan baris qurano ("k etika", "sec ara", "nab i"). **F-334 (ringkas–Mishbah 8-gram): 0/5 setelah adjudikasi** (mentah 3/5 — ketiga 8-gram bersama pada 3:84 adalah render ayat itu sendiri; preseden adjudikasi 3:41–45). **TERVALIDASI.**
- **D-3404** — Jalalayn 5/5 (1.078/116/499/547/221 kar, total 2.461). 3:81 memuat varian qiraat (*ātaynā* vs *ātaytu*) dan tafsir *lam*/*mā*; 3:83 memuat varian *yāʾ*/*tāʾ*; ekor 3:84 adalah sabab 3:85 (murtad); 3:85 neraka kekal. Mokhtasar 5/5 (880/194/533/662/268 kar, total 2.537). **TERVALIDASI.**
- **D-3405** — "Terjemahan Shihab" = Muntakhab verbatim **5/5** (normalisasi kuat) — **D-1472 menjadi 119/119** (114+5). 3:81, 3:82, 3:83, 3:85 selisih tepat satu karakter (`.` di akhir Muntakhab — artefak tepi yang sudah dikenal); 3:84 selisih 2 karakter (`."` di akhir Muntakhab + gaya apostrof "al-Qur'ân" vs "al-Qur’ân"). **Tidak ada pola selisih baru.** **TERVALIDASI.**
- **D-3406** — E8: pencarian "malaikat"/"Jibril" (case-insensitive) pada Hamka 81–85 (malaikat 0, Jibril 0), Mishbah blok 81–82/83/84/85 (malaikat 2, Jibril 0), dan tahlili/Jalalayn/Mokhtasar 3:81–85 (malaikat 0, Jibril 0). **Kedua kemunculan Mishbah ada dalam satu frasa "malaikat-malaikat" yang mengutip isi 3:80** (larangan menjadikan malaikat/nabi sebagai tuhan) — **bukan ujaran malaikat 3:47 dan tidak menutupnya**. Ujaran malaikat 3:47 tetap tanpa tutup yang dapat diidentifikasi di 3:47–3:85. **TERBUKA.**
- **D-3407** — Asbabun nuzul: **satu klaim baru — MASUK daftar DRAF** (§9.2 butir 5). Asbab 3:85 — Jalalayn (ekor 3:84): "Ayat berikut diturunkan mengenai orang-orang yang murtad dan menggabungkan diri dengan orang-orang kafir" (satu sumber; perlu verifikasi primer). **Dua dugaan salah cetak/OCR baru (DRAF, preseden D13/D14):** Mishbah 3:84 "Pada ayat 82 ini" (diduga salah cetak/OCR); Mishbah 3:85 "QS. al-Baqarah [2]: 17" (diduga salah cetak/OCR, yang benar 2:217 — ayat murtad). **Bukan asbab:** contoh antar nabi + Heraclius + Goethe/Wells/Theosofie/Bahai/MOHAMMEDANISM (Hamka); identifikasi "orang Yahudi di masa Rasulullah" (tahlili 3:82); fragmen kepala blok Mishbah 81–82 yang rusak berat (tidak dapat dibaca andal). **TERVALIDASI** (klaim dari tafsir; DRAF).

### §7.4 — Validasi (D-3408–D-3419, 12 butir, koordinator)

- **D-3408** — Batas mushaf: **DUA BARU rentang ini** — halaman 61 DIBUKA 3:84; rukuk 50 DIBUKA 3:81; rubʿ 24 (hizb 6) BERLANJUT (dibuka 3:75); QC + AQC sepakat atas kelima ayat. **TERVALIDASI.**
- **D-3409** — Waqf Tanzil kumulatif s.d. 3:85 = 575 (ۖ192/ۗ147/ۚ199/ۙ6/ۘ4/ۛ4/۞23; delta rentang ۖ+1, ۚ+2 — ketiganya 3:81). Surah 3 saja s.d. 3:85 = 85 (ۖ31/ۗ30/ۚ20/۞4). Angka s.d. 3:80 (572) terkonfirmasi ulang persis oleh hitung ulang sesi ini. **TERVALIDASI.**
- **D-3410** — Waqf Bimas kumulatif tetap 647 tanda (s.d. 3:15 — tidak ada data baru). **TERVALIDASI.**
- **D-3411** — Bimas gagal ke-17 (403 ×2, shell Angular 4.999 byte); 2019/latin/catatan kaki/waqf 3:81–85 TIDAK TERSEDIA. Eskalasi live-browser re-read 3:16–85 — perlu browser task agen induk. Jangan isi kekosongan dari R33 di prototipe. **DRAF.**
- **D-3412** — Ujaran malaikat 3:47 TETAP TERBUKA (tidak ada tutup di 3:47–3:85; tidak ada ujaran malaikat baru pada rentang ini). Kata "malaikat" yang muncul (Mishbah blok 81–82 ×2 dalam satu frasa) mengutip isi 3:80. **TERBUKA.**
- **D-3413** — D-1472 = 119/119 (114+5) — hanya artefak tepi `.`/`."` dan gaya apostrof yang sudah dikenal; tidak ada pola selisih baru. **TERVALIDASI.**
- **D-3414** — D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞) — dihitung ulang sesi ini dengan metode kanonik (normalisasi waslah→alif DAHULU). **TERVALIDASI.**
- **D-3415** — Paralel frasa baru rentang ini (18 frasa, D-3366): `akhadha Allāhu mīthāqa` 3/3; `wa-idh akhadha` 3/3; `limā maʿakum` 3/3; `mina al-shāhidīn` 4/4; `fa-ulāʾika humu al-fāsiqūn` 3/3; `humu al-fāsiqūn` 6/6; `dīni Allāh` 3/3; `man fī al-samāwāt wa-l-arḍ` 8/8; `fī al-samāwāt wa-l-arḍ` 30/30; `al-samāwāt wa-l-arḍ` 133/133; `ṭawʿan wa-karhan` 2/2; `āmаnnā bi-Allāh` 8/8; `wa-mā ūtiya Mūsā wa-ʿĪsā` 2/2 (dengan 2:136); `lā nufarriqu bayna aḥadin minhum` 2/2 (dengan 2:136); `nufarriqu bayna aḥad` 3/3; `bayna aḥadin minhum` 3/3; `wa-naḥnu lahu muslimūn` 4/4; `wa-huwa fī al-ākhirati` 2/2; `mina al-khāsirīn` 10/10; `min rabbihim` 16/16; `fī al-ākhirati` 24/24 dikonfirmasi ulang. **TERVALIDASI.**
- **D-3416** — Ẓarf: **saksi 88 = *baʿda* 3:82:3 DIKUNCI** (dossier §9.2 butir 3); *wa-idh* 3:81:1 TIDAK dinomori (D-1509 TAHAN DRAF, §9.2 butir 4); lokus baru saksi 22 (*maʿakum* ×2) dan saksi 72 (*bayna*); saksi bebas berikutnya **89**. **TERVALIDASI.**
- **D-3417** — Total akar lab TETAP 502 (492 T, 10 D) — DIKONFIRMASI koordinator (dossier §9.2 butir 2); 0 akar baru sesi ini (37/37 akar HIT pola eksak). **TERVALIDASI.**
- **D-3418** — Asbab 3:85 MASUK DRAF (dossier §9.2 butir 5; satu sumber Jalalayn; perlu verifikasi primer). **TERVALIDASI** (klaim dari tafsir; DRAF).
- **D-3419** — **Koreksi atas dossier 3:76–80 §5.2/§5.2.2 (struktur blok Mishbah):** ayat 80 punya blok sendiri "AYAT 80" (baris 7068–7123, raw 318911–321462) dan 81–82 blok terpisah "Kelompok III ayat 81-82" (baris 7124–7233, raw 321462–325740) — bukan satu blok "AYAT 80" mencakup 80–82. Bacaan dossier ini (sumber primer mishbah2.txt) menggantikan bacaan dossier 3:76–80 untuk rentang 80–82. Koreksi ini sudah diterapkan pada dossier 3:76–80 sebagai D-3343 (total distinct 27.551 → 23.383 kar; blok baru 20.360 → 16.192 kar; blok AYAT 80 saja 2.490 kar); D-3419 di sini mencatat koreksi yang sama dari sisi dossier 3:81–85 (blok 81–82 = 4.167 kar kini diolah di sini). **TERVALIDASI.**

## §8 — Paralelisme

**D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞)** — dihitung ulang sesi ini dengan metode kanonik (normalisasi waslah→alif DAHULU). Kelima ayat rentang ini masing-masing ukuran grup 1 — tidak ada ayat identik/paralel baru pada tingkat ayat. Frasa unik rentang ini: **1/1** — *huma al-fāsiqūn* muncul 6 kali di Quran kata-murni, tetapi bentuk kata-ganti tunggal *humu al-fāsiqūn* adalah pola yang tetap dalam daftar paralel; **frasa `ṭawʿan wa-karhan` 2/2** (3:83 dan 13:15) — satu-satunya kemunculan di Juz 3.

### §8.1 — Paralel frasa baru (kata-murni, diverifikasi programatis)

| Frasa | Jumlah | Ayat |
|---|---|---|
| `akhadha Allāhu mīthāqa` | 3 | 3:81, 3:187, 5:12 |
| `wa-idh akhadha` | 3 | 3:81, 3:187, 7:172 |
| `limā maʿakum` | 3 | 2:41, 3:81, 4:47 |
| `mina al-shāhidīn` | 4 | 3:81, 5:113, 21:56, 28:44 |
| `fa-ulāʾika humu al-fāsiqūn` | 3 | 3:82, 5:47, 24:55 |
| `humu al-fāsiqūn` | 6 | 3:82, 5:47, 9:67, 24:4, 24:55, 59:19 |
| `dīni Allāh` | 3 | 3:83, 24:2, 110:2 |
| `man fī al-samāwāt wa-l-arḍ` | 8 | 3:83 + 7 |
| `fī al-samāwāt wa-l-arḍ` | 30 | — |
| `al-samāwāt wa-l-arḍ` | 133 | — |
| `ṭawʿan wa-karhan` | 2 | 3:83, 13:15 |
| `āmаnnā bi-Allāh` | 8 | 3:84 + 7 |
| `wa-mā ūtiya Mūsā wa-ʿĪsā` | 2 | 2:136, 3:84 |
| `lā nufarriqu bayna aḥadin minhum` | 2 | 2:136, 3:84 |
| `nufarriqu bayna aḥad` | 3 | 2:136, 2:285, 3:84 |
| `bayna aḥadin minhum` | 3 | 2:136, 3:84, 4:152 |
| `wa-naḥnu lahu muslimūn` | 4 | 2:133, 2:136, 3:84, 29:46 |
| `wa-huwa fī al-ākhirati` | 2 | 3:85, 5:5 |
| `mina al-khāsirīn` | 10 | 3:85 + 9 |
| `min rabbihim` | 16 | 3:84 + 15 |
| `fī al-ākhirati` | 24 | 3:85 + 23 (dikonfirmasi ulang) |
| `baʿda dhālika` | 23 | 3:82 + 22 |

### §8.2 — Catatan

- **Tautan terkuat: 3:84 paralel dengan 2:136 pada tiga frasa** (`wa-mā ūtiya Mūsā wa-ʿĪsā`, `lā nufarriqu bayna aḥadin minhum`, `wa-naḥnu lahu muslimūn` — tiga frasa sama pada ayat yang sama; dua frasa pertama hanya muncul di kedua ayat itu). 2:136 adalah pasangan 3:84 (ayat kembar yang sama isinya — *āmānnā bi-Allāh*).
- **3:83 paralel dengan 13:15** pada frasa langka `ṭawʿan wa-karhan` (2/2).
- **3:81 paralel dengan 3:187** pada dua frasa (`akhadha Allāhu mīthāqa`, `wa-idh akhadha`) — kedua ayat itu sama-sama tentang perjanjian Allah.
- **3:82 paralel dengan 5:47 dan 24:55** pada `fa-ulāʾika humu al-fāsiqūn` (3/3).
- **3:85 paralel dengan 5:5** pada `wa-huwa fī al-ākhirati` (2/2).
- Frasa dengan jumlah besar (`al-samāwāt wa-l-arḍ` 133/133, `fī al-samāwāt wa-l-arḍ` 30/30) dicatat karena terverifikasi kata-murni, bukan karena langka.

## §9 — Kumulatif dan putusan koordinator

### §9.1 — Tabel kumulatif

| Butir | S.d. 3:80 | Rentang ini | S.d. 3:85 |
|---|---|---|---|
| Token Surah 3 | 1.381 | 96 | **1.477** |
| Token Juz 3 | 2.426 | 96 | **2.522** |
| Total lab | 7.497 + 29 Fatihah | 96 | **7.593 + 29 Fatihah** |
| Akar lab | 502 (492 T, 10 D) | 0 baru | **502 (492 T, 10 D)** |
| Saksi ẓarf bebas berikutnya | 88 | 88 dipakai | **89** |
| Halaman mushaf | 60 (dibuka 3:78) | 61 dibuka 3:84 | **61** |
| Rukuk | 49 (ditutup 3:80) | 50 dibuka 3:81 | **50** |
| Rubʿ | 24 (dibuka 3:75) | berlanjut | **24** |
| Waqf Tanzil (kumulatif mushaf) | 572 | +3 (ۖ+1, ۚ+2) | **575** |
| Waqf Bimas | 647 (s.d. 3:15) | — | **647** |
| U+06E5 Surah 3 | 12 | +3 | **15** |
| U+06E2 Surah 3 | 16 | 0 | **16** |
| D-1472 ("Terjemahan Shihab" = Muntakhab) | 114/114 | 5/5 | **119/119** |
| D-1503 (paralel ayat) | 98/773 (strip-۞), 97/772 (keep-۞) | tidak berubah | **98/773, 97/772** |
| Nomor D berikutnya | D-3345 | D-3345–D-3419 | **D-3420** |

### §9.2 — Putusan koordinator (8 butir)

1. **D-1472 = 119/119** — "Terjemahan Shihab" = Tafseer Muntakhab verbatim pada 3:81–85 (normalisasi kuat); selisih hanya artefak tepi `.`/`."` dan gaya apostrof yang sudah dikenal; tidak ada pola selisih baru. **TERVALIDASI.**
2. **Total akar lab TETAP 502 (492 TERVALIDASI, 10 DRAF)** — 0 akar baru sesi ini; 37/37 akar rentang ini HIT pola eksak `| akar |` atas 554 berkas `.md` di hidden_files. **TERVALIDASI.**
3. **Saksi 88 = *baʿda* 3:82:3 DIKUNCI** (T, berakar b-ʿ-d → berkonten; penomoran per-lokus; preseden: *baʿda* 2:120:19 saksi 10, 2:164:27 saksi 27, 3:80:10 saksi 87). Saksi bebas berikutnya **89**. **TERVALIDASI.**
4. **Lokus *wa-idh* 3:81:1 dibiarkan tanpa nomor** (D-1509 TAHAN DRAF; §11 B5). Lokus baru saksi 22 (*maʿakum* 3:81:16, 3:81:31) dan saksi 72 (*bayna* 3:84:24) dicatat. **TERVALIDASI.**
5. **Asbab 3:85 MASUK DRAF** — Jalalayn (ekor 3:84): "Ayat berikut diturunkan mengenai orang-orang yang murtad dan menggabungkan diri dengan orang-orang kafir" (satu sumber; perlu verifikasi dari sumber asbab primer sebelum diputuskan). **DRAF.**
6. **Ujaran malaikat 3:47 (E8) TETAP TERBUKA s.d. 3:85** — tidak ada tutup yang dapat diidentifikasi di 3:47–3:85; dua kemunculan "malaikat" di Mishbah blok 81–82 mengutip isi 3:80, bukan ujaran 3:47. **TERBUKA.**
7. **Bimas lubang ke-17 TERBUKA** — 403 ×2 + shell Angular 4.999 byte (sama persis dengan lubang ke-13 s.d. ke-16). 2019/latin/catatan kaki/waqf 3:81–85 tidak tersedia. **Eskalasi ke agen induk: live-browser re-read quran.kemenag.go.id/quran/3 untuk 3:16–85** (lubang ke-1 s.d. ke-17). Jangan isi kekosongan dari R33 di prototipe. **TERBUKA.**
8. **Koreksi dossier 3:76–80 §5.2/§5.2.2 (struktur blok Mishbah) — D-3419:** "AYAT 80" baris 7068–7123 adalah blok sendiri dan "Kelompok III ayat 81-82" baris 7124–7233 adalah blok terpisah — bukan satu blok 80–82. Bacaan dossier ini (sumber primer mishbah2.txt) menggantikan bacaan dossier 3:76–80 untuk rentang 80–82; koreksi sudah diterapkan di sana sebagai D-3343 (total distinct 27.551 → 23.383 kar). **TERVALIDASI.**
