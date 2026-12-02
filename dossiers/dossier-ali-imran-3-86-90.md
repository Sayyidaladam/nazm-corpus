# Dossier Ali 'Imran — QS 3:86–90

**Rentang:** QS 3:86–90 (5 ayat). **Butir DRAF:** D-3420–D-3492 (73 butir, §7).
**Status dossier:** SELESAI, menunggu verifikasi koordinator 2026-12-01.
**Berkas kerja:** `analisis-teks-3-86-90.py` + `analisis-teks-3-86-90.json` / `-posisi.json` (teks), `fetch-3-86-90-qac.py` + `qac-3-86-90/` (61 halaman morfologi) + `parse-qac-3-86-90.py` / `morph-rows-3-86-90.json` (anotasi), `bayna-3-86-90.py` / `.json` (Bayna), `fetch-3-86-90.py` + `qc-3-86-90/` + `aqc-3-8{6..9}.json` / `aqc-3-90.json` + `qc-3-86-90.py` / `banding-3-86-90.py` / `.txt` (QC/AQC), `analisis-tafsir-3-86-90.py` / `.txt` + `hamka-3-86-90-segments.json` / `.txt` + `mishbah-3-86-90-segments.json` / `.txt` + `surahquran-3-86-90-parsed.json` (tafsir), `paralel-3-86-90.py` / `.txt`.

## Ringkasan eksekutif

- **Rentang: 3:86–90, 5 ayat.** Token: **61** (3:86 = 18; 3:87 = 9; 3:88 = 9; 3:89 = 11; 3:90 = 14). QAC = Quran.com API v4 (kata saja) = Bayna.co = Tanzil = 61, selisih 0. **Kumulatif Surah 3 s.d. 3:90 = 1.538 token; Juz 3 = 2.583 token; total lab 7.654 token + 29 kata Fatihah**. Token spasi mentah 62 − 1 tanda mandiri = 61. 3:86 ayat terpanjang rentang ini (18 token, 171 kar); 3:88 ayat terpendek rentang ini (9 token, 73 kar; 3:87 juga 9 token, 100 kar). Tanda mandiri rentang ini 1 (ۚ×1, 3:86).
- **Teks Arab 5/5 byte-identik Tanzil** (SHA-256 per ayat dihitung programatis dari berkas Tanzil). Syaddah 22, dagger 9, waslah 15, maddah 7, U+06DF 8, U+0654 0, tatweel 0, U+06E2 1, U+06E5 0, U+06E6 0, U+06E7 0, U+06ED 0, U+06D5 0. **Tidak ada codepoint baru vs Surah 2.** **U+06E2 kumulatif Surah 3 NAIK 16 → 17** (3:89:4 `min`); U+06E5 tetap 15; U+0654 = 0 di rentang ini (kumulatif Surah 3 = 18). Quran.com `text_uthmani` strict 1/5 (3:89; 8 sisipan tatweel pada 8 kata), 5/5 setelah strip tatweel; seri Surah 3: 23/90. AlQuranCloud `quran-uthmani` 2/5 (3:87, 3:88; tambahan mīm kecil U+06ED ×4 — semuanya sesudah fathatan/dammatan). Bayna.co **200**; tombol 18/9/9/11/14 = QAC 5/5, tanpa pemecahan kata.
- **Akar baru: 0 (nol). Total akar lab TETAP 502 (492 TERVALIDASI, 10 DRAF).** Rentang: 28 akar berkonten berbeda, 30 lema (2 akar berlema >1: k-f-r 2, t-w-b 2); lokus DRAF 5 (ʾ-l-h ×4, n-w-s ×1). Komposisi: **39 berkonten (34 T + 5 D) + 22 fungsi + 0 nama diri = 61**. Verifikasi keberadaan: **28/28 akar HIT** pola eksak `| akar |` atas 559 berkas `.md` di `hidden_files` (hit terkecil: z-y-d 9, kh-f-f 11, j-z-y 14, l-ʿ-n 20, ḍ-l-l 22 — semuanya tercatat TERVALIDASI di dossier-dossier lama: z-y-d 2:10:4 dan 2:58:19, kh-f-f 2:86:8, j-z-y 2:48:4, l-ʿ-n 2:88:5 dan 2:89:23).
- **Ẓarf: DUA saksi baru — DIKUNCI koordinator 2026-12-01 (§9.2 butir 3): saksi 89 = *baʿda* 3:86:6 (T) dan saksi 90 = *baʿda* 3:90:4 (T).** Saksi bebas berikutnya **91**. *baʿdi* 3:89:5 (N, bukan T/LOC) **BUKAN** saksi. *kayfa* 3:86:1 = fungsi (INTG; preseden 2:28:1, 2:260:52, 3:6:6 — meski head QAC menyatakan akar k-y-f, lab mengklasifikasikan sebagai fungsi).
- **Batas mushaf BARU — TIDAK ADA.** Halaman 61 berlanjut (dibuka 3:84), rukuk 50 berlanjut (dibuka 3:81), rubʿ 24 berlanjut (dibuka 3:75); tidak ada ۞ baru. Waqf kumulatif Tanzil s.d. 3:90 = 576 (ۖ192/ۗ147/ۚ200/ۙ6/ۘ4/ۛ4/۞23; delta ۚ+1 — 3:86).
- **Lubang Bimas berlanjut (kedelapan belas kalinya):** API 403, shell Angular 4.999 byte (ukuran sama persis dengan lubang ke-13 s.d. ke-17). Terjemahan 2019, latin, catatan kaki, waqf 3:86–90 TIDAK TERSEDIA (kosong, bukan DRAF-dari-payload). Catatan kaki terakhir terverifikasi tetap no. 86 (3:13).
- **Tafsir SEIMBANG 5/5.** Hamka 5/5 (total 13.463 kar; 3:89 terpanjang 4.307 kar; sampah OCR ≈129 kar — header halaman 124 kar + derau "yar-3" 5 kar, bersih ≈ 13.334 kar; rantai offset tersambung dari segmen 85 di 357601; TIDAK ADA label `(pangkal ayat 87)` di wilayah Surah 3), Mishbah 5/5 (total blok distinct 13.723 kar; blok gabungan 87–88 + 86, 89, 90 berdiri sendiri), tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5. **Pola equran menghilangkan matn Arab KEMBALI — dua kali rentang ini:** 3:87: 237 kar (1 kutipan: QS 29:25) dan 3:90: 240 kar (2 kutipan: QS 42:25 + QS 3:90). **Pola ringkas–Mishbah (F-334): 0/5 setelah adjudikasi** (mentah 2/5 — kedua 8-gram bersama pada 3:86 adalah render ayat itu sendiri, bukan komentar Mishbah; preseden adjudikasi 3:41–45); ringkas = Wajiz verbatim 5/5 (selisih hanya artefak pemenggalan baris qurano + spasi). **D-1472 kini 124/124** (119+5 — hanya artefak tepi `.` yang sudah dikenal; tidak ada pola selisih baru).
- **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi** di 3:47–3:90 (TERBUKA) — "malaikat" yang muncul (Mishbah blok 87–88 ×5, tahlili 3:87 ×1, Jalalayn 3:87 ×1) semuanya mengutip/mengomentari isi 3:87, bukan ujaran malaikat 3:47.
- **Asbab baru — TIGA, MASUK DRAF** (§9.2 butir 5–6): **(1) 3:86–89** (tahlili 3:86 + Hamka 3:89 — laki-laki Anshar murtad lalu menyesal; hadis Ibnu Jarir, an-Nasa'i, al-Hakim, Ibnu Hibban dari Ibnu Abbas); **(2) 3:86** (Hamka 3:86 — Ahlul Kitab Yahudi/Nasrani murtad; Ibnu Jarir & Ibnu Abi Hatim via al-Aufi dari Ibnu Abbas); **(3) 3:90** (Jalalayn ekor 3:89: "Ayat berikut turun mengenai orang-orang Yahudi"; Mishbah 3:90: pendapat "ayat ini turun menyangkut orang-orang Yahudi dan Nasrani").
- **Paralelisme: D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Ayat-identik BARU: **3:88 ≡ 2:162** dan **3:89 ≡ 24:5** (keduanya sudah termasuk dalam 98 grup D-1503). Paralel frasa baru: `kafarū baʿda īmānihim` 2/2 (3:86, 3:90); `baʿda īmānihim` 3/3 (+ 5:108); `wa-Allāhu lā yahdī al-qawma al-ẓālimīn` 6/6; `lā yahdī al-qawma al-ẓālimīn` 10/10; `laʿnata Allāhi wa-al-malāʾikati` 2/2 (dengan 2:161); `khālidīna fīhā lā yukhaffafu` 2/2 (dengan 2:162); `yukhaffafu ʿanhumu al-ʿadhāb` 3/3 (2:86, 2:162, 3:88); `illā alladhīna tābū` 5/5; `alladhīna tābū min baʿdi dhālika` 2/2 (dengan 24:5); `wa-aṣlaḥū fa-inna Allāha ghafūrun raḥīm` 2/2 (dengan 24:5); `thumma izdādū kufran` 2/2 (dengan 4:137); `fī al-ākhirati` 24/24 dikonfirmasi ulang.
- **73 butir DRAF baru D-3420–D-3492** (§7 sekuensial).

## §1 — Metadata

| Butir | Isi |
|---|---|
| Rentang | QS 3:86–90 (5 ayat) |
| Juz | Juz 3 berlanjut (3:1–92) |
| Token | 61 (18/9/9/11/14) |
| Kumulatif Surah 3 | 1.538 (1.477 s.d. 3:85 + 61) |
| Kumulatif Juz 3 | 2.583 (2.522 + 61) |
| Total lab | 7.654 token + 29 kata Fatihah (7.593 + 61) |
| Akar lab | 502 (492 TERVALIDASI, 10 DRAF) — TIDAK BERUBAH (0 akar baru) |
| Akar rentang | 28 berbeda, 30 lema (26 T + 2 D) |
| Lokus DRAF | 5 (ʾ-l-h ×4, n-w-s ×1) |
| Nama diri | 0 |
| Saksi ẓarf baru | 2 — saksi 89 *baʿda* 3:86:6 dan saksi 90 *baʿda* 3:90:4 (DIKUNCI); saksi bebas berikutnya 91 |
| Halaman mushaf | 61 BERLANJUT (dibuka 3:84) — tidak ada halaman baru |
| Rukuk | 50 BERLANJUT (dibuka 3:81) — tidak ada rukuk baru |
| Rubʿ / hizb | 24 (hizb 6) berlanjut (dibuka 3:75) |
| Catatan kaki terakhir terverifikasi | no. 86 (3:13) |
| Bimas | GAGAL ke-18 (403 + shell Angular 4.999 byte) — 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Tafsir | Hamka 5/5, Mishbah 5/5 (blok gabungan 87–88), tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5 |
| F-334 | 0/5 setelah adjudikasi (mentah 2/5 pada 3:86 — keduanya render ayat); ringkas = Wajiz verbatim 5/5 |
| D-1472 | 124/124 (119+5) |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah); ayat-identik baru 3:88≡2:162, 3:89≡24:5 |
| Nomor D berikutnya | D-3493 |

## §2 — Standar edisi

Sama seperti dossier 3:81–85 dan seluruh seri Ali 'Imran (standar-korpus.md): teks Arab dari berkas Tanzil Uthmani v1.1 yang diunduh (SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — terverifikasi cocok sesi ini); morfologi QAC Leeds `wordmorphology.jsp` disilang Quran.com API v4 dan Bayna.co; terjemahan Kemenag 2019 dari bacaan langsung Bimas (GAGAL — lubang ke-18, lihat §3.4); Inggris Saheeh International (Quran.com resource 20); transliterasi SKB 1987; tafsir Hamka/Quraish Shihab/Kemenag diringkas kata-kata sendiri; **uraian kosong TIDAK BOLEH diisi dari tafsir lain**; qiraat selain Hafs seluruhnya DRAF; rasm Utsmani lapis utama, imla'i belum diputuskan; klasifikasi ẓarf per lokus dari halaman morfologi QAC; definisi token = token QAC; tanda waqf mandiri bukan token (D-62); **semua nomor lokus memakai penomoran kata QAC, BUKAN penomoran spasi-mentah**. Putusan validasi 2026-12-01 (standar-korpus.md §11) dipatuhi: A1–A10/A12 TAHAN DRAF (ʾ-l-h ×4 dan n-w-s ×1 pada rentang ini tetap DRAF, tidak diputus; A2 n-w-s: QAC n-w-s vs Bayna ʾ-n-s, perlu putusan leksikografis — perbedaan Bayna pada 3:87:8 dicatat §4.9); A11 cakupan ṣ-l-w (DRAF hanya lema *aṣ-ṣalāh* — tidak ada lokus ṣ-l-w pada rentang ini, tidak terpicu); B1 D-48 tetap KONFLIK; B2 tolak konsolidasi saksi ʿinda (diterapkan §9.2 butir 3 sebagai prinsip per-lokus — dua lokus *baʿda* mendapat DUA nomor baru, 89 dan 90 (DIKUNCI koordinator 2026-12-01), bukan satu nomor bersama); B3 terima n-d-y untuk 2:171:12 (tidak ada lokus *nidāʾ* pada rentang ini); B4 *kullamā* TAHAN DRAF untuk 2:87:17/2:100:1 (tidak ada lokus *kullamā* pada rentang ini); B5 D-1509 TAHAN DRAF (tidak ada lokus *idh* pada rentang ini); C semua asbab TAHAN DRAF sampai verifikasi primer (tiga asbab baru masuk DRAF, tidak diputus); F4 penilaian koordinator Juz 3 diterima, klausul f-ʾ-y MOOT (tidak ada lokus f-ʾ-y pada rentang ini); F5 F-334 DITERIMA sebagai temuan lab (ringkas = Wajiz verbatim); E8 ujaran malaikat 3:47 tetap TERBUKA.

## §3 — Teks dan terjemahan

### §3.1 — Teks Arab (Tanzil, verbatim) dan hitungan token

Berkas Tanzil `hidden_files/tanzil/quran-uthmani-txt2.txt` terverifikasi SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (cocok) sebelum ekstraksi. Teks di bawah ini diekstrak programatis dari berkas itu, bukan disalin dari web.

**3:86** — كَيْفَ يَهْدِى ٱللَّهُ قَوْمًا كَفَرُوا۟ بَعْدَ إِيمَٰنِهِمْ وَشَهِدُوٓا۟ أَنَّ ٱلرَّسُولَ حَقٌّ وَجَآءَهُمُ ٱلْبَيِّنَٰتُ ۚ وَٱللَّهُ لَا يَهْدِى ٱلْقَوْمَ ٱلظَّٰلِمِينَ

**3:87** — أُو۟لَٰٓئِكَ جَزَآؤُهُمْ أَنَّ عَلَيْهِمْ لَعْنَةَ ٱللَّهِ وَٱلْمَلَٰٓئِكَةِ وَٱلنَّاسِ أَجْمَعِينَ

**3:88** — خَٰلِدِينَ فِيهَا لَا يُخَفَّفُ عَنْهُمُ ٱلْعَذَابُ وَلَا هُمْ يُنظَرُونَ

**3:89** — إِلَّا ٱلَّذِينَ تَابُوا۟ مِنۢ بَعْدِ ذَٰلِكَ وَأَصْلَحُوا۟ فَإِنَّ ٱللَّهَ غَفُورٌ رَّحِيمٌ

**3:90** — إِنَّ ٱلَّذِينَ كَفَرُوا۟ بَعْدَ إِيمَٰنِهِمْ ثُمَّ ٱزْدَادُوا۟ كُفْرًا لَّن تُقْبَلَ تَوْبَتُهُمْ وَأُو۟لَٰٓئِكَ هُمُ ٱلضَّآلُّونَ

| Ayat | Token | Karakter | Byte | SHA-256 |
|---|---|---|---|---|
| 3:86 | 18 | 171 | 324 | `af1ff81d28e7c57a0f30b91b561b13c9a6c716ba461a3fb9c3351a7c4f0b5e1d` |
| 3:87 | 9 | 100 | 192 | `f5e62e1719fcf49b25fad3db605726ecc5a735db875005f5a4d3fb2bcd9f78b4` |
| 3:88 | 9 | 73 | 138 | `9e96454c03bb1a28c88b840f7d10128937e20755297eda9f178208f52de6e7e6` |
| 3:89 | 11 | 92 | 174 | `ec341ba847900c3787d19c33ca40340c5c066f6a12700a872808001c94bab6c8` |
| 3:90 | 14 | 132 | 251 | `2d48ecae69337eb3385ca162cc76a831aa42e6442ed7cd0929e02cf4266ecfbf` |

**Total rentang: 61 token** (18 + 9 + 9 + 11 + 14). **Kumulatif Surah 3 s.d. 3:90 = 1.538 token** (1.477 s.d. 3:85 + 61). **Kumulatif Juz 3 = 2.583 token** (2.522 + 61). **Total lab = 7.654 token + 29 kata Fatihah** (7.593 + 61). 3:86 ayat terpanjang rentang ini (18 token, 171 kar); 3:88 ayat terpendek rentang ini (9 token, 73 kar; 3:87 juga 9 token, 100 kar). Tanda mandiri rentang ini: 3:86 ۚ×1 (sesudah kata QAC #13) — total 1 tanda mandiri (1 waqf, 0 penanda hizb ۞).

| Ayat | QAC | Token spasi mentah Tanzil | Tanda mandiri (bukan token) | Selisih QAC vs naif |
|---|---|---|---|---|
| 3:86 | 18 | 19 | 1 (ۚ×1) | 0 |
| 3:87 | 9 | 9 | 0 | 0 |
| 3:88 | 9 | 9 | 0 | 0 |
| 3:89 | 11 | 11 | 0 | 0 |
| 3:90 | 14 | 14 | 0 | 0 |
| **Total** | **61** | **62** | **1** | **0** |

Selisih token spasi mentah (62) vs QAC (61) = 1, sepenuhnya dijelaskan 1 tanda mandiri. QAC = kata berjenis `word` pada array `words` Quran.com API v4 (18/9/9/11/14 — kata berjenis `end` di akhir tiap ayat dikeluarkan, konvensi yang sama seperti rentang sebelumnya); Bayna.co (tombol 18/9/9/11/14 = QAC 5/5 — lihat §3.8; tanpa pemecahan kata pada rentang ini). Hitung naif atas seluruh Surah 3 s.d. 3:90: 1.628 token spasi − 86 tanda mandiri − 4 kata basmalah 3:1 (D-2086) = **1.538** — cocok dengan kumulatif (dihitung ulang sesi ini dari berkas Tanzil).

### §3.2 — Syaddah, tatweel, dan codepoint khusus (Tanzil)

**Syaddah 22; dagger-alif 9; waslah 15; maddah 7; sukun bundar U+06DF 8; hamzah-di-atas U+0654 0; tatweel 0; U+06E2 1; U+06E5 0; U+06E6 0; U+06E7 0; U+06ED 0; tanwin fathatan 2, dammatan 3, kasratan 0; sukun U+0652 27.** Per ayat (nomor kata = penomoran QAC — diverifikasi programatis dari berkas Tanzil, `analisis-teks-3-86-90-posisi.json`):

- **3:86** — syaddah 7 (kata QAC #3 `l-lahu`, #9 `anna`, #10 `l-rasūla`, #11 `ḥaqqun`, #13 `l-bayyinātu`, #14 `wal-lahu`, #18 `l-ẓālimīna`), dagger 3 (kata #7 `īmānihim`, #13, #18), waslah 6 (kata #3, #10, #13, #14, #17 `l-qawma`, #18), maddah 2 (kata #8 `washahidū`, #12 `wajāahumu`), sukun 9 (kata #1 `kayfa`, #2 `yahdī`, #4 `qawman`, #6 `baʿda`, #7, #13, #16 `yahdī`, #17×2), U+06DF 2 (kata #5 `kafarū`, #8), fathatan 1 (kata #4), dammatan 1 (kata #11).
- **3:87** — syaddah 3 (kata #3 `anna`, #6 `l-lahi`, #8 `wal-nāsi`), dagger 2 (kata #1 `ulāika`, #7 `wal-malāikati`), waslah 3 (kata #6, #7, #8), maddah 3 (kata #1, #2 `jazāuhum`, #7), sukun 6 (kata #2, #4 `ʿalayhim`×2, #5 `laʿnata`, #7, #9 `ajmaʿīna`), U+06DF 1 (kata #1).
- **3:88** — syaddah 1 (kata #4 `yukhaffafu`), dagger 1 (kata #1 `khālidīna`), waslah 1 (kata #6 `l-ʿadhābu`), sukun 3 (kata #5 `ʿanhumu`, #6, #8 `hum`).
- **3:89** — syaddah 5 (kata #1 `illā`, #2 `alladhīna`, #8 `fa-inna`, #9 `l-laha`, #11 `raḥīmun`), dagger 1 (kata #6 `dhālika`), waslah 2 (kata #2, #9), sukun 2 (kata #5 `baʿdi`, #7 `wa-aṣlaḥū`), U+06DF 2 (kata #3 `tābū`, #7), **U+06E2 1 (kata #4 `min`)**, dammatan 2 (kata #10 `ghafūrun`, #11).
- **3:90** — syaddah 6 (kata #1 `inna`, #2 `alladhīna`, #6 `thumma`, #9 `lan`, #14 `l-ḍāllūna`×2), dagger 2 (kata #5 `īmānihim`, #12 `wa-ulāika`), waslah 3 (kata #2, #7 `izdādū`, #14), maddah 2 (kata #12, #14), sukun 7 (kata #4 `baʿda`, #5, #7, #8 `kufran`, #10 `tuqbala`, #11 `tawbatuhum`×2), U+06DF 3 (kata #3 `kafarū`, #7, #12), fathatan 1 (kata #8).

**Tidak ada codepoint baru vs Surah 2** (himpunan codepoint rentang ini ⊆ himpunan Surah 2 — diverifikasi programatis atas seluruh 6.236 baris Tanzil). U+06D5 di teks Tanzil rentang ini = 0; **U+06D5 = 0 di seluruh berkas Tanzil** (dihitung ulang sesi ini). Daftar Bimas "3:4:6 (berikutnya 3:49, 3:97)" tetap DRAF sisi Bimas — **3:49 tetap TIDAK TERVERIFIKASI** karena Bimas tidak terbaca (sisi Tanzil 3:49 = 0). U+06E2 = 1 di Tanzil rentang ini (3:89:4 `min`); **kumulatif Surah 3 s.d. 3:90 NAIK 16 → 17** (s.d. 3:85 = 16). U+06E5 = 0 di Tanzil rentang ini; kumulatif Surah 3 s.d. 3:90 tetap 15. **U+0654 = 0 di rentang ini**; kumulatif Surah 3 s.d. 3:90 = 18 (dihitung sesi ini).

### §3.3 — Transliterasi Latin Bimas — TIDAK TERSEDIA

Medan `latin` API Bimas untuk 3:86–90 **tidak dapat diperoleh sesi ini**: live re-fetch GAGAL (D-3428) dan tidak ada payload tersimpan untuk ayat-ayat ini. **Tidak ada latin yang dikutip di berkas ini.** Jangan isi dari Quran.com atau dari ingatan. Perlu pembacaan langsung ulang (live browser) seperti D-2106.

### §3.4 — Terjemahan Kemenag Edisi Penyempurnaan 2019 — TIDAK TERSEDIA

Medan `translation` API Bimas untuk 3:86–90 **tidak dapat diperoleh sesi ini** (alasan yang sama, D-3428/D-3429). **Tidak ada terjemahan 2019 yang dikutip di berkas ini — baik verbatim maupun parafrasa.** Perbandingan redaksi §3.7 di bawah ini hanya memuat R33 dan pra-2019; kolom 2019 dikosongkan dengan sengaja dan ditandai TIDAK TERSEDIA. Perlu pembacaan langsung ulang (live browser).

### §3.5 — Catatan kaki Bimas — TIDAK DIKETAHUI

Apakah ada catatan kaki Kemenag di 3:86–90 **tidak diketahui sesi ini** (Bimas tidak terbaca; tidak ada payload). **Jangan tulis "tidak ada catatan kaki"** — itu klaim yang belum terverifikasi. Nomor catatan kaki terakhir yang terverifikasi tetap **no. 86 (3:13)**.

### §3.6 — Terjemahan Inggris — Saheeh International (Quran.com API v4, resource 20)

#### QS 3:86

How shall Allāh guide a people who disbelieved after their belief and had witnessed that the Messenger is true and clear signs had come to them? And Allāh does not guide the wrongdoing people.

#### QS 3:87

Those - their recompense will be that upon them is the curse of Allāh and the angels and the people, all together,

#### QS 3:88

Abiding eternally therein. The punishment will not be lightened for them, nor will they be reprieved,

#### QS 3:89

Except for those who repent after that<sup foot_note=196064>1</sup> and correct themselves. For indeed, Allāh is Forgiving and Merciful.

#### QS 3:90

Indeed, those who disbelieve [i.e., reject the message] after their belief and then increase in disbelief - never will their [claimed] repentance be accepted, and they are the ones astray.

`<sup>` pada Saheeh: **1 di kelima ayat** — pada 3:89 (`<sup foot_note=196064>1</sup>` sesudah "after that"); 3:86, 3:87, 3:88, dan 3:90 = 0 (isi catatan kaki Saheeh tidak diambil — payload hanya memuat penanda, bukan isi catatan). U+00AD (soft hyphen) = 0 pada kelima Saheeh (diperiksa atas payload JSON mentah). Hitung petik ganda `"` Saheeh: **3:86 = 0, 3:87 = 0, 3:88 = 0, 3:89 = 0, 3:90 = 0**. **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi** di 3:47–3:90 (TERBUKA) — tidak ada ujaran malaikat baru maupun penutupnya pada rentang ini. Catatan E8: tidak ada kata "malaikat"/"Jibril" pada Saheeh rentang ini. **Tim tafsir yang memutus** status ujaran 3:47.

### §3.7 — Perbandingan redaksi: 2019 (TIDAK TERSEDIA) vs Quran.com resource 33 vs pra-2019

Resource 33 (R33) adalah redaksi ketiga, bukan saksi 2019. Teks R33 diambil verbatim dari payload API Quran.com v4; pra-2019 dari AlQuranCloud edisi `id.indonesian`. **Kolom 2019 dikosongkan dengan sengaja (TIDAK TERSEDIA — D-3429).**

- **3:86** — 2019: TIDAK TERSEDIA. / R33: 'Bagaimana Allah akan memberi petunjuk kepada suatu kaum yang kafir setelah mereka beriman, serta mengakui bahwa Rasul (Muhammad) itu benar-benar (rasul), dan bukti-bukti yang jelas telah sampai kepada mereka? Allah tidak memberi petunjuk kepada orang zalim.' / pra-2019: 'Bagaimana Allah akan menunjuki suatu kaum yang kafir sesudah mereka beriman, serta mereka telah mengakui bahwa Rasul itu (Muhammad) benar-benar rasul, dan keterangan-keteranganpun telah datang kepada mereka? Allah tidak menunjuki orang-orang yang zalim.'
- **3:87** — 2019: TIDAK TERSEDIA. / R33: 'Mereka itu, balasannya ialah ditimpa laknat Allah, para malaikat, dan manusia seluruhnya,' / pra-2019: 'Mereka itu, balasannya ialah: bahwasanya laknat Allah ditimpakan kepada mereka, (demikian pula) laknat para malaikat dan manusia seluruhnya,'
- **3:88** — 2019: TIDAK TERSEDIA. / R33: 'mereka kekal di dalamnya, tidak akan diringankan azabnya, dan mereka tidak diberi penangguhan,' / pra-2019: 'mereka kekal di dalamnya, tidak diringankan siksa dari mereka, dan tidak (pula) mereka diberi tangguh,'
- **3:89** — 2019: TIDAK TERSEDIA. / R33: 'kecuali orang-orang yang bertobat setelah itu, dan melakukan perbaikan, maka sungguh, Allah Maha Pengampun, Maha Penyayang.' / pra-2019: 'kecuali orang-orang yang taubat, sesudah (kafir) itu dan mengadakan perbaikan. Karena sesungguhnya Allah Maha Pengampun lagi Maha Penyayang.'
- **3:90** — 2019: TIDAK TERSEDIA. / R33: 'Sungguh, orang-orang yang kafir setelah beriman, kemudian bertambah kekafirannya, tidak akan diterima tobatnya, dan mereka itulah orang-orang yang sesat.' / pra-2019: 'Sesungguhnya orang-orang kafir sesudah beriman, kemudian bertambah kekafirannya, sekali-kali tidak akan diterima taubatnya; dan mereka itulah orang-orang yang sesat.'

Penanda catatan kaki inline R33: **0 di kelima ayat**. U+00AD = 0 di semua teks R33 rentang ini (diperiksa dari JSON mentah — tidak perlu pembersihan). Hitung petik ganda `"` R33: **3:86 = 0, 3:87 = 0, 3:88 = 0, 3:89 = 0, 3:90 = 0**; pra-2019: **3:86 = 0, 3:87 = 0, 3:88 = 0, 3:89 = 0, 3:90 = 0**. Catatan redaksi lain: pra-2019 3:86 memakai "menunjuki" + "keterangan-keteranganpun" (tanpa spasi sesudah "keterangan-keterangan") + "tidak menunjuki orang-orang yang zalim" (R33: "memberi petunjuk" + "bukti-bukti yang jelas telah sampai kepada mereka" + "tidak memberi petunjuk kepada orang zalim"); pra-2019 3:87 memakai "bahwasanya laknat Allah ditimpakan kepada mereka, (demikian pula) laknat para malaikat dan manusia seluruhnya," (R33: "ditimpa laknat Allah, para malaikat, dan manusia seluruhnya,"); pra-2019 3:88 memakai "tidak diringankan siksa dari mereka, dan tidak (pula) mereka diberi tangguh," (R33: "tidak akan diringankan azabnya, dan mereka tidak diberi penangguhan,"); pra-2019 3:89 memakai "orang-orang yang taubat, sesudah (kafir) itu" + "Karena sesungguhnya Allah Maha Pengampun lagi Maha Penyayang" (R33: "orang-orang yang bertobat setelah itu" + "maka sungguh, Allah Maha Pengampun, Maha Penyayang"); pra-2019 3:90 memakai "Sesungguhnya orang-orang kafir sesudah beriman" + "sekali-kali tidak akan diterima taubatnya" (R33: "Sungguh, orang-orang yang kafir setelah beriman" + "tidak akan diterima tobatnya").

### §3.8 — Quran.com `text_uthmani` vs Tanzil; AlQuranCloud vs Tanzil; batas mushaf

**Quran.com `text_uthmani`: 1/5 identik strict** (3:89) — keempat ayat lain berbeda hanya oleh tatweel. Beda tatweel QC (posisi kata QAC — perhatikan: 3:86 punya 19 token mentah karena tanda ۚ mandiri sesudah kata QAC #13, sehingga indeks mentah #19 = kata QAC #18): 3:86 kata #7 `īmānihim` ×1, kata #13 `l-bayyinātu` ×1, kata #18 `l-ẓālimīna` ×1 (QC `ـٰ` vs Tanzil `ٰ` pada ketiganya); 3:87 kata #1 `ulāika` ×1, kata #7 `wal-malāikati` ×1; 3:88 kata #1 `khālidīna` ×1; 3:90 kata #5 `īmānihim` ×1, kata #12 `wa-ulāika` ×1. Total sisipan tatweel QC di atas Tanzil = **8 sisipan pada 8 kata**. **5/5 identik setelah strip tatweel.** Seri identik Surah 3 s.d. 3:90: **23/90** strict (22/85 + 1/5). Waqf Quran.com = Tanzil 5/5 (3:86 ۚ×1).

**AlQuranCloud edisi `quran-uthmani` eksplisit (saksi sekunder, D-138): 2/5 identik** (3:87, 3:88). Beda pada 3:86, 3:89, 3:90: tambahan mīm kecil **U+06ED ×4 di atas Tanzil, semuanya sesudah fathatan/dammatan** — 3:86 kata #4 `qawman` (AQC `قَوْمًۭا`) dan kata #11 `ḥaqqun` (AQC `حَقٌّۭ`); 3:89 kata #10 `ghafūrun` (AQC `غَفُورٌۭ`); 3:90 kata #8 `kufran` (AQC `كُفْرًۭا`). U+06E2 AQC ×1 pada 3:89 kata #4 `min` (AQC `مِنۢ`) **sama dengan Tanzil, bukan tambahan** — mīm kecil itu sudah ada di Tanzil (lihat §3.2). Total AQC rentang ini: U+06ED ×4 tambahan, U+06E2 ×0 tambahan, dan 0 substitusi. Waqf AQC = Tanzil 5/5. Perbedaan-perbedaan ini sistematis (edisi), bukan alasan mengubah saksi utama (Tanzil); dicatat sebagai perbedaan edisi.

**Bayna.co — 200** (`bayna.co/en/koran/3/`, halaman utama surah). Jumlah tombol kata mentah `class="w"` per ayat: 18/9/9/11/14 — **sama persis dengan QAC, tanpa pemecahan kata pada rentang ini**; tombol = QAC **5/5 (18/9/9/11/14)**. Meta per ayat "18/9/9/11/14 words" = hitungan tombol mentah. Teks Arab cocok dengan Tanzil 5/5 (ortografi sederhana); waqf = Tanzil 5/5 (3:86 ۚ×1). Tanpa morfologi per kata sebagai saksi — Bayna bukan saksi morfologi (verifikasi `data-r` Bayna vs QAC menjadi bagian tim anotasi).

**Batas mushaf (tiga saksi: QC + AQC + Tanzil): TIDAK ADA BATAS BARU rentang ini.**

- **Halaman 61 BERLANJUT** (dibuka 3:84). QC `page_number` + AQC `page` sepakat: **61 untuk 3:86–3:90**. Tidak ada halaman baru lagi rentang ini.
- **Rukuk 50 BERLANJUT** (dibuka 3:81). QC `ruku_number` + AQC `ruku` sepakat: **50 untuk 3:86–3:90**. Tidak ada rukuk baru lagi rentang ini.
- **Rubʿ 24 (hizb 6) BERLANJUT** (QC `rub_el_hizb_number=24`, AQC `hizbQuarter=24` untuk 3:86–3:90; rubʿ 24 dibuka 3:75). Tidak ada rubʿ baru rentang ini; tidak ada ۞ baru rentang ini.

## §4 — Anotasi

**Sumber morfologi:** QAC Leeds `wordmorphology.jsp` (61 lokus, `location=(3:V:I)`), disilang Quran.com API v4 dan Bayna.co. **Semua nomor lokus memakai penomoran kata QAC** (bukan penomoran spasi-mentah). Status: TERVALIDASI = akar sudah ada di lab dan terverifikasi; DRAF = akar menunggu putusan manusia (ʾ-l-h, n-w-s — TIDAK diputus di sini); BARU = akar baru 0-hit (**0 akar baru sesi ini**); F = fungsi (tanpa akar); N = nama diri (tanpa akar). Berkas kerja: `morph-rows-3-86-90.json` (61 baris).

### §4.1 — QS 3:86 (18 kata: 15 berkonten + 3 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:86:1 | كَيْفَ | kayfa | INTG (interrogative noun) | — | F |
| 3:86:2 | يَهْدِى | yahdī | V (imperfect, 3ms, indicative) | h-d-y | TERVALIDASI |
| 3:86:3 | ٱللَّهُ | l-lahu | PN (Allah, nominative) | ʾ-l-h | DRAF |
| 3:86:4 | قَوْمًا | qawman | N (accusative, masc, indef.) | q-w-m | TERVALIDASI |
| 3:86:5 | كَفَرُوا۟ | kafarū | V (perfect, 3mpl) + PRON | k-f-r | TERVALIDASI |
| 3:86:6 | بَعْدَ | baʿda | T (accusative, time adverb) | b-ʿ-d | TERVALIDASI |
| 3:86:7 | إِيمَٰنِهِمْ | īmānihim | N (genitive, masc, form IV, verbal noun) + PRON (3mpl) | ʾ-m-n | TERVALIDASI |
| 3:86:8 | وَشَهِدُوٓا۟ | washahidū | CONJ + V (perfect, 3mpl) + PRON | sh-h-d | TERVALIDASI |
| 3:86:9 | أَنَّ | anna | ACC (accusative particle) | — | F |
| 3:86:10 | ٱلرَّسُولَ | l-rasūla | N (accusative, masc) | r-s-l | TERVALIDASI |
| 3:86:11 | حَقٌّ | ḥaqqun | N (nominative, masc, indef.) | ḥ-q-q | TERVALIDASI |
| 3:86:12 | وَجَآءَهُمُ | wajāahumu | CONJ + V (perfect, 3ms) + PRON (3mpl) | j-y-ʾ | TERVALIDASI |
| 3:86:13 | ٱلْبَيِّنَٰتُ | l-bayyinātu | N (nominative, fpl) | b-y-n | TERVALIDASI |
| 3:86:14 | وَٱللَّهُ | wal-lahu | REM + PN (Allah, nominative) | ʾ-l-h | DRAF |
| 3:86:15 | لَا | lā | NEG | — | F |
| 3:86:16 | يَهْدِى | yahdī | V (imperfect, 3ms, indicative) | h-d-y | TERVALIDASI |
| 3:86:17 | ٱلْقَوْمَ | l-qawma | N (accusative, masc) | q-w-m | TERVALIDASI |
| 3:86:18 | ٱلظَّٰلِمِينَ | l-ẓālimīna | ADJ (accusative, mpl, active participle) | ẓ-l-m | TERVALIDASI |

### §4.2 — QS 3:87 (9 kata: 6 berkonten + 3 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:87:1 | أُو۟لَٰٓئِكَ | ulāika | DEM (plural) | — | F |
| 3:87:2 | جَزَآؤُهُمْ | jazāuhum | N (nominative, masc) + PRON (3mpl) | j-z-y | TERVALIDASI |
| 3:87:3 | أَنَّ | anna | ACC (accusative particle) | — | F |
| 3:87:4 | عَلَيْهِمْ | ʿalayhim | P + PRON (3mpl) | — | F |
| 3:87:5 | لَعْنَةَ | laʿnata | N (accusative, fs) | l-ʿ-n | TERVALIDASI |
| 3:87:6 | ٱللَّهِ | l-lahi | PN (Allah, genitive) | ʾ-l-h | DRAF |
| 3:87:7 | وَٱلْمَلَٰٓئِكَةِ | wal-malāikati | CONJ + N (genitive, mpl) | m-l-k | TERVALIDASI |
| 3:87:8 | وَٱلنَّاسِ | wal-nāsi | CONJ + N (genitive, mpl) | n-w-s | DRAF |
| 3:87:9 | أَجْمَعِينَ | ajmaʿīna | N (accusative, mpl) | j-m-ʿ | TERVALIDASI |

### §4.3 — QS 3:88 (9 kata: 4 berkonten + 5 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:88:1 | خَٰلِدِينَ | khālidīna | N (accusative, mpl, active participle) | kh-l-d | TERVALIDASI |
| 3:88:2 | فِيهَا | fīhā | P + PRON (3fs) | — | F |
| 3:88:3 | لَا | lā | NEG | — | F |
| 3:88:4 | يُخَفَّفُ | yukhaffafu | V (form II, passive, imperfect, 3ms, indicative) | kh-f-f | TERVALIDASI |
| 3:88:5 | عَنْهُمُ | ʿanhumu | P + PRON (3mpl) | — | F |
| 3:88:6 | ٱلْعَذَابُ | l-ʿadhābu | N (nominative, masc) | ʿ-dh-b | TERVALIDASI |
| 3:88:7 | وَلَا | walā | CONJ + NEG | — | F |
| 3:88:8 | هُمْ | hum | PRON (3mpl) | — | F |
| 3:88:9 | يُنظَرُونَ | yunẓarūna | V (form IV, passive, imperfect, 3mpl, indicative) + PRON | n-ẓ-r | TERVALIDASI |

### §4.4 — QS 3:89 (11 kata: 6 berkonten + 5 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:89:1 | إِلَّا | illā | EXP (exceptive particle) | — | F |
| 3:89:2 | ٱلَّذِينَ | alladhīna | REL (mpl) | — | F |
| 3:89:3 | تَابُوا۟ | tābū | V (perfect, 3mpl) + PRON | t-w-b | TERVALIDASI |
| 3:89:4 | مِنۢ | min | P | — | F |
| 3:89:5 | بَعْدِ | baʿdi | N (genitive) | b-ʿ-d | TERVALIDASI |
| 3:89:6 | ذَٰلِكَ | dhālika | DEM (masc sg) | — | F |
| 3:89:7 | وَأَصْلَحُوا۟ | wa-aṣlaḥū | CONJ + V (form IV, perfect, 3mpl) + PRON | ṣ-l-ḥ | TERVALIDASI |
| 3:89:8 | فَإِنَّ | fa-inna | REM + ACC (accusative particle) | — | F |
| 3:89:9 | ٱللَّهَ | l-laha | PN (Allah, accusative) | ʾ-l-h | DRAF |
| 3:89:10 | غَفُورٌ | ghafūrun | N (nominative, msg, indef.) | gh-f-r | TERVALIDASI |
| 3:89:11 | رَّحِيمٌ | raḥīmun | ADJ (nominative, msg, indef.) | r-ḥ-m | TERVALIDASI |

### §4.5 — QS 3:90 (14 kata: 8 berkonten + 6 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:90:1 | إِنَّ | inna | ACC (accusative particle) | — | F |
| 3:90:2 | ٱلَّذِينَ | alladhīna | REL (mpl) | — | F |
| 3:90:3 | كَفَرُوا۟ | kafarū | V (perfect, 3mpl) + PRON | k-f-r | TERVALIDASI |
| 3:90:4 | بَعْدَ | baʿda | T (accusative, time adverb) | b-ʿ-d | TERVALIDASI |
| 3:90:5 | إِيمَٰنِهِمْ | īmānihim | N (genitive, masc, form IV, verbal noun) + PRON (3mpl) | ʾ-m-n | TERVALIDASI |
| 3:90:6 | ثُمَّ | thumma | CONJ | — | F |
| 3:90:7 | ٱزْدَادُوا۟ | izdādū | V (form VIII, perfect, 3mpl) + PRON | z-y-d | TERVALIDASI |
| 3:90:8 | كُفْرًا | kufran | N (accusative, masc, indef.) | k-f-r | TERVALIDASI |
| 3:90:9 | لَّن | lan | NEG | — | F |
| 3:90:10 | تُقْبَلَ | tuqbala | V (passive, imperfect, 3fs, subjunctive) | q-b-l | TERVALIDASI |
| 3:90:11 | تَوْبَتُهُمْ | tawbatuhum | N (nominative, fs) + PRON (3mpl) | t-w-b | TERVALIDASI |
| 3:90:12 | وَأُو۟لَٰٓئِكَ | wa-ulāika | REM + DEM (plural) | — | F |
| 3:90:13 | هُمُ | humu | PRON (3mpl) | — | F |
| 3:90:14 | ٱلضَّآلُّونَ | l-ḍāllūna | N (nominative, mpl, active participle) | ḍ-l-l | TERVALIDASI |

### §4.6 — Rekap akar (28 akar berkonten berbeda; 30 lema; 26 TERVALIDASI + 2 DRAF)

| # | Akar | Lema dalam rentang | Lokus (rentang ini) | Status |
|---|---|---|---|---|
| 1 | h-d-y | hadā | 3:86:2, 3:86:16 | TERVALIDASI |
| 2 | ʾ-l-h | Allāh | 3:86:3, 3:86:14, 3:87:6, 3:89:9 | **DRAF** |
| 3 | q-w-m | qawm | 3:86:4, 3:86:17 | TERVALIDASI |
| 4 | k-f-r | kafara; kufr | 3:86:5; 3:90:3, 3:90:8 | TERVALIDASI |
| 5 | b-ʿ-d | baʿd | 3:86:6, 3:89:5, 3:90:4 | TERVALIDASI |
| 6 | ʾ-m-n | īmān | 3:86:7, 3:90:5 | TERVALIDASI |
| 7 | sh-h-d | shahida | 3:86:8 | TERVALIDASI |
| 8 | r-s-l | rasūl | 3:86:10 | TERVALIDASI |
| 9 | ḥ-q-q | ḥaqq | 3:86:11 | TERVALIDASI |
| 10 | j-y-ʾ | jāʾa | 3:86:12 | TERVALIDASI |
| 11 | b-y-n | bayyinah | 3:86:13 | TERVALIDASI |
| 12 | ẓ-l-m | ẓālim | 3:86:18 | TERVALIDASI |
| 13 | j-z-y | jazāʾ | 3:87:2 | TERVALIDASI |
| 14 | l-ʿ-n | laʿnah | 3:87:5 | TERVALIDASI |
| 15 | m-l-k | malāʾikah | 3:87:7 | TERVALIDASI |
| 16 | n-w-s | nās | 3:87:8 | **DRAF** |
| 17 | j-m-ʿ | ajmaʿ | 3:87:9 | TERVALIDASI |
| 18 | kh-l-d | khālid | 3:88:1 | TERVALIDASI |
| 19 | kh-f-f | khaffafa | 3:88:4 | TERVALIDASI |
| 20 | ʿ-dh-b | ʿadhāb | 3:88:6 | TERVALIDASI |
| 21 | n-ẓ-r | anẓara | 3:88:9 | TERVALIDASI |
| 22 | t-w-b | tāba; tawbah | 3:89:3; 3:90:11 | TERVALIDASI |
| 23 | ṣ-l-ḥ | aṣlaḥa | 3:89:7 | TERVALIDASI |
| 24 | gh-f-r | ghafūr | 3:89:10 | TERVALIDASI |
| 25 | r-ḥ-m | raḥīm | 3:89:11 | TERVALIDASI |
| 26 | z-y-d | izdāda | 3:90:7 | TERVALIDASI |
| 27 | q-b-l | qabila | 3:90:10 | TERVALIDASI |
| 28 | ḍ-l-l | ḍāll | 3:90:14 | TERVALIDASI |

Perincian lema: 30 lema — 26 akar berlema 1 di rentang ini; 2 akar berlema >1 (k-f-r: *kafara* + *kufr*; t-w-b: *tāba* + *tawbah*). **Komposisi total: 39 berkonten (34 TERVALIDASI + 5 DRAF) + 22 fungsi + 0 nama diri = 61.** Per ayat: 3:86 = 15+3+0 nama diri; 3:87 = 6+3+0 nama diri; 3:88 = 4+5+0 nama diri; 3:89 = 6+5+0 nama diri; 3:90 = 8+6+0 nama diri. **Kumulatif Surah 3 s.d. 3:90 = 1.538 token** (1.477 s.d. 3:85 + 61).

Di luar rekap berkonten: **0 lokus nama diri** pada rentang ini (seperti 3:71–75 dan 3:76–80 — tidak ada nabi, tempat, atau kaum yang disebut dengan nama diri). Keempat lokus *Allāh* (3:86:3, 3:86:14, 3:87:6, 3:89:9) dihitung **berkonten DRAF** mengikuti preseden 3:66–70 (§6: *wal-lahu* 3:66:15 dkk. berkonten DRAF), bukan nama diri.

### §4.7 — Akar baru — 0 (nol)

**Total akar lab TETAP 502 (492 TERVALIDASI, 10 DRAF)** — tidak berubah dari 502. Daftar 10 DRAF tidak berubah (a-l-h, n-w-s, y-q-n, ʾ-kh-r, ʾ-w-l, dh-w-y, w-y-l, ʿ-l-n, ṣ-r-ṭ, n-w-r).

Verifikasi keberadaan (pola eksak `| akar |` atas 559 berkas `.md` di `hidden_files`, sebelum berkas rentang ini ditulis): h-d-y 111, ʾ-l-h 614, q-w-m 133, k-f-r 184, b-ʿ-d 119, ʾ-m-n 258, sh-h-d 71, r-s-l 83, ḥ-q-q 105, j-y-ʾ 65, b-y-n 180, ẓ-l-m 102, j-z-y 14, l-ʿ-n 20, m-l-k 85, n-w-s 150, j-m-ʿ 23, kh-l-d 27, kh-f-f 11, ʿ-dh-b 74, n-ẓ-r 38, t-w-b 35, ṣ-l-ḥ 52, gh-f-r 64, r-ḥ-m 80, z-y-d 9, q-b-l 99, ḍ-l-l 22 — **28 dari 28 akar HIT, 0 akar 0-hit**. Hit terkecil diverifikasi sebagai pencatatan akar lab yang sah (bukan sekadar sebutan kata): z-y-d 9 (anotasi + dossier 2:xx, *fazādahumu* 2:10:4 dan *wasanazīdu* 2:58:19); kh-f-f 11 (dossier 2:86:8, *yukhaffafu* 2:86:8 — kata yang sama dengan 3:88:4); j-z-y 14 (anotasi + dossier 2:48:4, *tajzī* 2:48:4); l-ʿ-n 20 (dossier 2:88:5, *laʿanahumu* 2:88:5; *falaʿnatu* 2:89:23); ḍ-l-l 22 (dossier-dossier lama). **Tidak ada jalur 2/3 yang perlu dibuktikan** — tidak ada kandidat akar baru sesi ini.

### §4.8 — DRAF (5 lokus)

- **ʾ-l-h ×4** (3:86:3, 3:86:14, 3:87:6, 3:89:9) — DRAF warisan, tidak diputus sesi ini (perdebatan Allah a-l-h vs ism ʿalam; standar-korpus.md §11 A1 TAHAN DRAF).
- **n-w-s ×1** (3:87:8, *al-nās* — N) — DRAF warisan (standar-korpus.md §11 A2 TAHAN DRAF; QAC n-w-s vs Bayna ʾ-n-s, perlu putusan leksikografis — lihat §4.9).

### §4.9 — ẓarf — DUA saksi baru (89 dan 90, DIKUNCI); *baʿdi* BUKAN saksi; *kayfa* fungsi

- **Saksi 89 = *baʿda* 3:86:6 — DIUSULKAN untuk dikunci koordinator (§9.2 butir 3).** Label QAC **T** (accusative time adverb), berakar b-ʿ-d TERVALIDASI → berkonten. Halaman morfologi (`morph-3-86-6.html`) menyatakan eksplisit: "The time adverb's triliteral root is bā ʿayn dāl ( ب ع د )". Penomoran mengikuti praktik per-lokus untuk kata ini: *baʿda* 2:120:19 = saksi 10, 2:164:27 = saksi 27, 3:80:10 = saksi 87, 3:82:3 = saksi 88 — empat nomor berbeda untuk empat lokus kata yang sama; lokus baru ini mendapat nomor baru **89**, mengikuti §11 B2 ("penomoran saksi mengunci lokus").
- **Saksi 90 = *baʿda* 3:90:4 — DIUSULKAN untuk dikunci koordinator (§9.2 butir 3).** Label QAC **T** (accusative time adverb), berakar b-ʿ-d TERVALIDASI → berkonten; halaman morfologi (`morph-3-90-4.html`) menyatakan eksplisit: "The time adverb's triliteral root is bā ʿayn dāl ( ب ع د )". Lokus kedua *baʿda* pada rentang ini mendapat nomor baru **90** — bukan nomor bersama dengan 3:86:6 — mengikuti §11 B2 yang sama (dua lokus, dua nomor).
- ***baʿdi* 3:89:5 — BUKAN saksi.** Label QAC **N** (genitive noun), berakar b-ʿ-d → berkonten, tetapi bukan ẓarf (bukan T/LOC). Kata yang sama dengan *baʿda* dalam bentuk genitif sesudah *min*; klasifikasi mengikuti label QAC per lokus, bukan kata.
- ***kayfa* 3:86:1 — fungsi, BUKAN saksi (§9.2 butir 4).** Label QAC **INTG** (interrogative noun). Meski halaman morfologi menyatakan akar k-y-f ("The interrogative noun's triliteral root is kāf yā fā"), lab mengklasifikasikan *kayfa* sebagai fungsi mengikuti preseden 2:28:1, 2:260:52, dan 3:6:6 (dossier 3:6–10 §4.8/D-2203: "`kayfa` 3:6:6 = fungsi (INTG, tanpa akar) — preseden 2:28:1, 2:260:52; meski halaman morfologi menyatakan akar k-y-f, lab mengklasifikasikan sebagai fungsi").
- **Saksi bebas berikutnya: 91.**
- **Bukan saksi:** `anna` 3:86:9, 3:87:3 (ACC); `lā` 3:86:15, 3:88:3 (NEG); `ulāika` 3:87:1 (DEM); `ʿalayhim` 3:87:4 (P + PRON); `fīhā` 3:88:2 (P + PRON); `ʿanhumu` 3:88:5 (P + PRON); `walā` 3:88:7 (CONJ + NEG); `hum` 3:88:8 (PRON); `illā` 3:89:1 (EXP); `alladhīna` 3:89:2, 3:90:2 (REL); `min` 3:89:4 (P); `dhālika` 3:89:6 (DEM); `fa-inna` 3:89:8 (REM + ACC); `inna` 3:90:1 (ACC); `thumma` 3:90:6 (CONJ); `lan` 3:90:9 (NEG); `wa-ulāika` 3:90:12 (REM + DEM); `humu` 3:90:13 (PRON). **2 lokus T** pada rentang ini (3:86:6, 3:90:4) dan **0 lokus LOC** — semuanya dicatat di atas.
- **Tidak ada perubahan atas klasifikasi 2:61–65** (B1 D-48 tetap KONFLIK) dan tidak ada putusan atas akar DRAF yang menunggu manusia (ṣ-l-w — tidak ada lokus ṣ-l-w pada rentang ini, jadi putusan cakupan A11 tidak terpicu; n-w-r, y-q-n, ʾ-w-l; klausul f-ʾ-y MOOT per F4 — tidak ada lokus f-ʾ-y pada rentang ini; B3 n-d-y — tidak ada lokus *nidāʾ* pada rentang ini; dh-w-y — tidak ada lokus *dhū* pada rentang ini; B4 *kullamā* — tidak ada lokus *kullamā* pada rentang ini; B5 D-1509 — tidak ada lokus *idh* pada rentang ini).

### §4.10 — Catatan khusus anotasi

- **Keluarga *baʿda*/*baʿdi* (T vs N):** *baʿda* ×2 T → dua saksi baru (89, 90, DIKUNCI); *baʿdi* ×1 N → berkonten, bukan saksi. Label QAC mengikuti iʿrāb lokus, bukan kata.
- **Lema ganda (2 akar berlema >1):** k-f-r (*kafara* 3:86:5 dan 3:90:3 + *kufr* 3:90:8); t-w-b (*tāba* 3:89:3 + *tawbah* 3:90:11). Preseden rekap 2:111–115 (ʿ-l-m: *ʿalima*; *ʿalīm*).
- **Catatan leksikal 3:88:4:** *yukhaffafu* (kh-f-f, bentuk II pasif) — kata yang sama dengan *yukhaffafu* 2:86:8 (dossier 2:86, akar baru sesi itu); paralel frasa dengan 2:86, 2:162, 3:88 (lihat §8).
- **Catatan leksikal 3:88:9:** *yunẓarūna* (n-ẓ-r, bentuk IV pasif) — lema *anẓara*, mengikuti konvensi *unzila* → *anzala* (n-z-l).
- **Catatan leksikal 3:90:7:** *izdādū* (z-y-d, bentuk VIII) — lema *izdāda*; bandingkan *fazādahumu* bentuk I 2:10:4.
- **Catatan leksikal 3:86:13:** *al-bayyinātu* (b-y-n) — akar yang sama dengan *bayna* 3:84:24 (saksi 72); kata yang sama juga muncul dalam pertanyaan pelajar di Mishbah 3:86 (mengapa *wajāʾa* mudzakkar padahal *al-bayyināt* muʾannats).
- **Bayna.co `data-r` vs QAC — 1 mismatch.** Tombol 18/9/9/11/14 = QAC 5/5; Bayna **tidak memecah token apa pun** sesi ini (meta 18/9/9/11/14); **1 mismatch** pada lokus berkonten: *al-nāsi* 3:87:8 — Bayna `data-r='أنس'` vs QAC n-w-s (preseden D-2441: *al-nāsi* 3:21:15, Bayna `أنس` vs QAC n-w-s — perbedaan yang sama, sudah dikenal; §11 A2 TAHAN DRAF). Bayna memberi `data-r='كيف'` pada *kayfa* 3:86:1 — lab mengklasifikasikan *kayfa* sebagai fungsi (preseden 3:6:6), bukan berkonten; perbedaan ini dicatat, bukan mismatch berkonten. Waqf Bayna = Tanzil 5/5 (3:86 ۚ×1). Tidak ada lokus QAC-tanpa-akar yang diberi `data-r` oleh Bayna.
- **QAC `wordmorphology.jsp` 61/61 lokus 200** via parameter `location=(3:V:I)`. Tidak ada lokus tanpa halaman morfologi; **tidak diperlukan pengganti** (wordbyword/kamus) sesi ini — batas D-1561 tidak terpicu. (Halaman kamus QAC tidak dipakai sesi ini — tidak ada kandidat akar baru.)
- **Quran.com API v4 kata (jenis `word`) = QAC 5/5** (18/9/9/11/14; halaman 61; rukuʿ 50; juz 3). `text_uthmani` **1/5 identik strict**, **5/5 identik setelah strip tatweel** (QC 3/2/1/0/2 vs Tanzil 0/0/0/0/0 — **8 sisipan tatweel QC di atas Tanzil pada 8 kata**: 3:86 kata #7, #13, #18; 3:87 kata #1, #7; 3:88 kata #1; 3:90 kata #5, #12). Waqf Quran.com = Tanzil 5/5 (3:86 ۚ×1).
- **Tanda mandiri rentang ini: 1** — 3:86 ۚ×1 (sesudah kata QAC #13). Token spasi mentah 62 − 1 tanda mandiri = 61 token QAC.
- **Nama diri 0 (nol)** — tidak ada lokus nama diri pada rentang ini (seperti 3:71–75 dan 3:76–80); keempat lokus *Allāh* dihitung berkonten DRAF (§4.6).

## §5 — Tafsir

### §5.1 — Hamka (Tafsir Al-Azhar, Jilid 1, cetak 831–835) — SEIMBANG 5/5

Total **13.463 karakter** (3:86 1.710; 3:87 1.120; 3:88 3.594; 3:89 4.307; 3:90 2.732). Termasuk sampah OCR ≈129 kar (header halaman 124 kar + derau "yar-3" 5 kar di segmen 87); bersih ≈ **13.334 kar**. Halaman inferensi — DRAF: 3:86 831; 3:87 831–832; 3:88 832–833; 3:89 833–834; 3:90 834–835.

#### §5.1.1 — Ringkasan per ayat (kata-kata sendiri)

- **3:86 (1.710 kar):** pertanyaan retoris — Allah tidak memberi petunjuk kembali kepada kaum yang kufur sesudah beriman, sesudah mengakui Rasul dan menerima keterangan-keterangan lengkap; murtad bukan karena kurang bukti, melainkan karena hawanafsu, keras kepala, atau keuntungan benda yang diharapkan; "Berbagai riwayat tentang turunnya ayat ini" — Ibnu Jarir dan Ibnu Abi Hatim melalui al-Aufi dari Ibnu Abbas: Ahlul Kitab Yahudi dan Nasrani yang dahulu beriman kepada Muhammad, mengakui kerasulannya, menerima beliau saat pindah ke Madinah, lalu setelah mendapat peluang menyusun kekuatan menentang dan murtad (lihat §5.9).
- **3:87 (1.120 kar, terpendek rentang ini):** sejarah Madinah — sebelum pindah, Rasulullah membuat hubungan dan perjanjian bertetangga baik dengan Yahudi (bila Madinah diserang musuh dari luar, Yahudi turut mempertahankannya); pemuka-pemuka Yahudi percaya beliau memang Rasul Allah, dakwah tanpa paksaan; sikap berubah, pengkhianatan sembunyi-sembunyi dan terang-terangan, janji-janji yang mereka tanda-tangani tinggal menjadi "cerita di atas kertas"; setelah bukti-bukti terkumpul, seluruh Muslimin mengutuk mereka, sebab Allah dan Malaikat-Nya pun telah mengutuk lebih dahulu.
- **3:88 (3.594 kar):** kekal di dalam kutuk Allah, kutuk Malaikat, dan kutuk manusia, sebab perbuatan mereka kian lama kian rusak sampai mau membunuh Nabi; siksaan dunia (Bani Nadhir diusir habis dari Madinah karena persekutuan jahat hendak membunuh Nabi; Bani Quraizhah dibunuhi laki-lakinya, anak-istri menjadi tawanan, harta dirampas karena masuk persekutuan Al-Ahzab saat pengepungan Khandaq; Khaibar ditaklukkan) dan siksaan akhirat (neraka Jahanam); tidak diberi kesempatan; di zaman Saiyidina Umar mereka diusir habis dari tanah Arab dan bertebaran di seluruh dunia; Palestina/Israel — "bukanlah suatu penyelesaian yang baik", akhirnya mereka akan terusir juga; kutuk tampak dalam sikap hidup, mental, dan moral mereka (tenggelam dalam kesesatan, tidak mendapat jalan keluar); Malaikat di langit yang diperintah membagi rezeki pun mengutuk mereka; riwayat Ibnu Abi Hatim melalui al-Aufi dari Ibnu Abbas + Ikrimah: nama-nama yang murtad — Abu Amir ar-Rahib (pendeta), al-Harits bin Suaid, dan 12 orang yang lain; Abu Amir: perjanjian rahasia dengan tentara Romawi di Syam, kolone kelima, masjid Dhirar, serangan ke Tabuk menggagalkan Romawi; permohonannya minta ampun dan hidup di Madinah ditolak — Allah, Malaikat, dan seluruh manusia penduduk Madinah telah mengutuknya; "seluruh manusia" = sekalian orang yang berperi-kemanusiaan di seluruh alam sampai hari kiamat.
- **3:89 (4.307 kar, terpanjang rentang ini):** garis keadilan Tuhan — yang memungkiri kebenaran sampai mendapat kutuk temurun, ada pula yang insaf lalu taubat; pintu taubat tidak tertutup di segala masa; pepatah "Sesat surut terlangkah kembali; kufur taubat gawa (khilaf) memperbaiki"; taubat yang sebenarnya = kembali + memperbaiki langkah (bukti taubat nampak: langkah diperbaiki); orang yang bertaubat kadang lebih hati-hati dan lebih taat sesudahnya; riwayat an-Nasa'i, Ibnu Hibban, dan al-Hakim dari Ibnu Abbas: laki-laki Anshar yang murtad lalu menyesal, mengutus keluarga bertanya dapatkah taubatnya diterima — "itulah sebab turun ayat ini, sampai kepada 'Allah adalah Maha Pengampun lagi Penyayang'" (lihat §5.9); riwayat Musaddad dalam Musnadnya dari Abdurrazak dari Mujahid: al-Harits bin Suaid datang kepada Rasulullah mengakui Islam, lalu kafir kembali, lalu kembali kepada kaumnya; ayat dibacakan keluarganya; al-Harits: "Demi Allah engkau adalah berkata benar, dan Rasulullah lebih benar lagi dari engkau, dan Allah paling benar daripada ketiganya" — lalu kembali memeluk Islam sebaik-baiknya; seleksi/penyaringan: Abu Amir (pengkhianat besar, pintu taubat tertutup selamanya) vs al-Harits (terbawa-bawa karena lemah, taubat diterima bila sudi benar-benar taubat dan dibuktikan dengan amal).
- **3:90 (2.732 kar):** dahulu mereka orang Islam, mengetahui hukum-hukum dan rahasia-rahasia pertahanan Islam, lalu murtad entah karena dorongan hawanafsu apa; contoh pertama Abu Amir ar-Rahib; kufur bertambah-tambah — khianat dari perjuangan suci karena kepentingan diri, membukakan rahasia pertahanan kepada musuh; bahaya orang semacam ini lebih besar berlipat ganda daripada musuh dari luar; taubat tidak diterima dan tidak dipercaya (mudah berkhianat bila masuk kembali); sesat = jiwa/mental rusak — laksana anjing perayam yang bila ada peluang mencuri ayam lagi; Rasyid Ridha (al-Manar): dua perumpamaan kain kotor lumpur — yang segera dicuci hingga bersih (taubat diterima) vs yang terbenam bertahun-tahun sampai kotoran meresap ke tiap helai benang, tak dapat dihilangkan lagi walau dicuci/direndam (taubat percuma).

#### §5.1.2 — Pemotongan segmen Hamka (DIKUNCI)

Segmen 85 berakhir di offset 357601 (dossier 3:81–85) — **rantai tersambung**: segmen 86 dimulai tepat di 357601, tanpa celah dan tanpa tumpang-tindih. Label `(pangkal ayat N)` ada untuk 86 (357601), 88 (360433), 89 (364028), 90 (368336), 91 (371069); **tidak ada label `(pangkal ayat 87)` di wilayah Surah 3** (0 kemunculan di norm 357601–371069). Komentar 87 dipisah pada blok kutipan ayatnya (pola yang sama dengan 3:82 dan 3:85 pada rentang sebelumnya): segmen 86 = 357601–359312 (berakhir tepat sebelum blok kutipan "(ayat 87)"; ekornya memuat kutipan ayat 87); segmen 87 = 359312–360433 (blok kutipan "(ayat 87)" → pangkal 88; ekornya memuat kutipan ayat 88); segmen 88 = 360433–364028 (pangkal-ke-pangkal; ekornya memuat kutipan ayat 89); segmen 89 = 364028–368336 (pangkal-ke-pangkal; ekornya memuat kutipan ayat 90); segmen 90 = 368336–371069 (pangkal 90 → pangkal 91; ekornya memuat kutipan ayat 91). Segmen 87 memuat **derau kecil 5 kar** ("yar-3" — garble kata "yang" sebelum header halaman 832); keempat segmen memuat **header halaman 124 kar** ("832 Tafsir Al-Azhar (Juzu' 3)" 30 kar di segmen 87; "Surat Ali Imran (Ayat 89-90) 833" 32 kar di segmen 88; "834 Tafsir Al-Azhar (Juzu' 3)" 30 kar di segmen 89; "Surat Ali Imran (Ayat 90-91) 835" 32 kar di segmen 90) — header halaman yang menyela kalimat, bukan isi komentar; total sampah OCR rentang ini **≈129 kar** (bersih ≈ 13.334 kar dari total 13.463 kar). Karakter Arab di luar sampah OCR = 0 pada kelima segmen. **Tidak ada flag "Maryam 19:53" pada rentang ini** (pencarian "Idris"/"19:53"/"19:57"/"Maryam 19" di segmen 86–90: 0).

### §5.2 — Quraish Shihab (Tafsir Al-Mishbah, Jilid 2) — SEIMBANG 5/5

Total **blok distinct 13.723 karakter** (blok 86 5.121; blok 87–88 2.706; blok 89 1.577; blok 90 4.319). Komentar hadir dalam **blok gabungan**: 3:87 dan 3:88 duduk bersama di dalam blok "AYAT 87-88" (2.706 kar — tanpa tajuk "AYAT 87"/"AYAT 88" tersendiri; teks ayat 87 mulai di offset-norm 142 dan teks ayat 88 di 270 di dalam blok); 3:86 berdiri sendiri (5.121 kar); 3:89 berdiri sendiri (1.577 kar); 3:90 berdiri sendiri (4.319 kar). **Pemisahan per ayat di dalam blok gabungan 87–88 tidak dapat ditentukan dari sumber**; ringkasan 3:87 dan 3:88 di bawah ini adalah ringkasan bagian masing-masing ayat dari blok gabungannya, dicatat apa adanya. Yang ada: "AYAT 86" baris 7525; "AYAT 87-88" baris 7638; "AYAT 89" baris 7698; "AYAT 90" baris 7737; "AYAT 91" baris 7835. Folio inferensi — DRAF (kalibrasi dossier 3:61–65: AYAT 53 baris 5538 ≈ folio 98,4; blok 86 baris 7525 ≈ folio 135,27; AYAT 87-88 baris 7638 ≈ folio 137,37; AYAT 89 baris 7698 ≈ folio 138,48; AYAT 90 baris 7737 ≈ folio 139,21; AYAT 91 baris 7835 ≈ folio 141,02). Running header/footer "Kelompok III ayat N" muncul di dalam blok sebelumnya (mis. "Kelompok III ayat 87-88" baris 7610 di dalam wilayah blok 86; "Surah Al 'Imran (3) Kelompok III ayat 89" baris 7660 di dalam wilayah blok 87–88; "Kelompok III ayat 90" baris 7712 di dalam wilayah blok 89; "Kelompok III ayat 91" baris 7814 di dalam wilayah blok 90) — pola yang konsisten dengan header/footer berjalan halaman cetak, bukan penanda batas blok. **Tidak ada sub-header "Kelompok III ayat 87-88" tepat sesudah tajuk "AYAT 87-88"** (berbeda dengan 83/84/85 pada rentang sebelumnya) dan **tidak ada baris "Kelompok III ayat 89"** sebagai sub-header sesudah "AYAT 89" — yang ada hanya running header di dalam blok sebelumnya.

#### §5.2.1 — Ringkasan per ayat (kata-kata sendiri)

- **3:86 (5.121 kar; folio 135–137, inferensi — DRAF):** kepala blok ±149 kar rusak berat (OCR) sebelum teks ayat 86; setelah menjelaskan kerugian orang yang menyimpang dari fitrah kesucian, membangkang ketetapan Allah, dan mencari selain-Nya, ayat ini menjelaskan kewajaran mereka mendapat kerugian itu; kata *kayfa*/bagaimana di awal ayat = keheranan atas keberatan "mengapa Allah menyiksa mereka di akhirat serta tidak memberi mereka kemampuan melaksanakan tuntunan-Nya"; hidayah dua makna — pertama penyampaian informasi (menunjuki jalan/cara mencapai alamat), kedua memberi kemampuan bahkan mengantar sampai ke tujuan (dengan kendaraan); dari segi bahasa Al-Qur'an, makna pertama ditunjuk kata hidayah disertai idiom, makna kedua biasanya tanpa idiom; *ihdinā aṣ-ṣirāṭ al-mustaqīm* = mohon bukan sekadar informasi melainkan kemampuan bahkan diantar masuk ke jalan luas itu; kata hidayah dalam ayat ini tanpa idiom → makna kedua; Allah tidak memaksa — manusia diberi kebebasan percaya/tidak, menelusuri jalan-Nya atau jalan setan; pertanyaan pelajar: mengapa *wajāʾa* berbentuk mudzakkar/maskulin padahal *al-bayyināt* (subjek) muʾannats/feminin — al-Biqa'i menjawab: sifat mudzakkar memberi kesan kekuatan dan ketegaran, berbeda dengan muʾannats yang menggambarkan kelemahlembutan; ayat ini mengisyaratkan *al-bayyināt* itu sangat kuat, bukan sesuatu yang lemah.
- **3:87–88 (bagian dari blok gabungan 87–88, 2.706 kar; folio 137–138, inferensi — DRAF):** kepala blok ±142 kar rusak berat (OCR) sebelum teks ayat 87; jika keadaan mereka seperti tergambar pada ayat lalu, pasti mendapat sanksi — laknat = kutukan, kejauhan dari rahmat dan murka Allah yang menimpa seluruh totalitas diri mereka (tidak hanya sebagian); laknat para malaikat dan manusia seluruhnya — baik manusia taat maupun teman-teman mereka yang durhaka; 3:88 — kekal di dalam kutukan itu (tidak diringankan siksa selain siksa kutukan dan murka itu) dan tidak diberi tangguh; sanksi ini sepenuhnya sama dengan sanksi QS al-Baqarah [2]: 160–161 (orang yang menyembunyikan keterangan dan bukti Allah dalam kitab suci dan kitab alam); dua pendapat tentang "manusia seluruhnya" — sebagian ulama: yang dimaksud manusia yang taat kepada Allah (teman-teman mereka yang sama-sama kufur tentu tidak mengutuknya), "semua, yakni Allah, malaikat dan manusia yang taat itu, melaknatnya"; ulama lain: orang durhaka pun akan melaknatnya juga (kutuk-mengutuk antar mereka) — hanya saja bukan di dunia melainkan di akhirat, sesuai firman QS al-ʿAnkabūt [29]: 25 ("Pada hari Kiamat sebagian kamu mengingkari sebagian (yang lain) dan sebagian kamu melaknati sebagian (yang lain)"); kekal = tinggal dalam waktu sangat lama di dalam laknat itu atau dalam neraka; tidak diberi tangguh seperti penangguhan di dunia, atau tidak akan dilihat oleh Allah dan malaikat-malaikat dengan pandangan kasih sayang; demikian sanksi yang menanti orang-orang zalim.
- **3:89 (1.577 kar; folio 138–139, inferensi — DRAF):** kepala blok ±85 kar rusak berat (OCR) sebelum teks ayat 89; pengecualian terhadap mereka yang tidak patuh atau mencari agama selain Islam; merujuk uraian ayat 85 — sanksi bagi pencari agama selain Allah ada dua macam (duniawi dan ukhrawi); penyebutan sanksi duniawi terpisah dari ukhrawi memberi isyarat penyebab sanksi duniawi masih mungkin dielakkan bila yang bersangkutan mau berpikir tenang dan merenung sungguh-sungguh; yang berpikir tenang dan merenung itulah yang dikecualikan bila hasil renungannya mengantar mereka bertaubat, menyesali perbuatan, bertekad tidak mengulangi, dan mengadakan perbaikan berkesinambungan (memelihara dan mengembangkan nilai-nilai positif pada diri dan alam raya); Allah mengampuni dosa mereka, menjauhkan dari kutukan-Nya, melimpahkan rahmat; *Ghafūr* bagi yang bertaubat dan beramal saleh, *Raḥīm* bagi seluruh makhluk-Nya yang taat.
- **3:90 (4.319 kar; folio 139–141, inferensi — DRAF):** kepala blok ±88 kar rusak berat (OCR) sebelum teks ayat 90; setelah mengecualikan jatuhnya sanksi atas yang bertaubat dan beramal saleh, ayat ini menganjurkan bergegas bertaubat dan tidak menunda-nundanya; menambah kekufuran = menambah kualitas, kuantitas, maupun masa kekufuran (menunda taubat = menambah masa; melakukan kekufuran di samping kekufuran = menambah kekufuran); taubat mereka tidak diterima walaupun berkata telah bertaubat — karena Allah mengetahui taubat itu hanya di mulut dan bersifat sementara, atau karena pada dasarnya mereka tidak pernah menyesali perbuatan dan tidak bertekad tidak mengulanginya; *wa-ulāʾika* (dan mereka itulah) bukan *fa-ulāʾika* (maka mereka itulah) — kata *maka* dapat berarti akibat, dan di sini bukan akibat melainkan penegasan; tidak diterimanya taubat bukan karena dosa mereka (semua dosa diampuni Allah selama yang bersangkutan tulus bermohon sebelum nyawanya di kerongkongan), melainkan karena mereka memang tidak pernah bertaubat atau taubatnya hanya di mulut — kesesatan telah mendarah daging; pendapat lain: tidak diterima karena baru menyesal setelah nyawa hampir keluar, atau tidak diterima di hari Kemudian; kata *thumma*/kemudian mengisyaratkan kekufuran terus-menerus bertambah dari hari ke hari dalam waktu jauh berkepanjangan, atau penambahan itu sangat jauh dari dugaan dan sangat wajar dijauhi karena buruknya; dua pendapat identitas: (a) orang-orang Yahudi — kufur kepada Isa as. dan Injil setelah beriman kepada Musa as. dan Taurat, lalu bertambah dengan mengingkari kenabian Muhammad saw. serta Al-Qur'an; (b) orang-orang Yahudi dan Nasrani — sebelum Nabi Muhammad diutus mereka percaya akan hadirnya seorang nabi sebagaimana termaktub dalam Taurat dan Injil, tetapi setelah beliau diutus mereka kafir dan ingkar, bahkan bertambah dengan aneka pelanggaran serta tipu daya untuk menggagalkan risalah beliau; "ayat ini turun menyangkut orang-orang Yahudi dan Nasrani" (lihat §5.9).

#### §5.2.2 — Catatan pola

Blok "AYAT 87-88" adalah blok gabungan kedua dalam Kelompok III yang tajuknya memakai rentang ("AYAT 87-88"), sesudah "AYAT 75-76" dan "Kelompok III ayat 81-82" pada rentang-rentang sebelumnya — tetapi berbeda dari keduanya: tajuknya "AYAT 87-88" (bukan "Kelompok III ayat 87-88"); frasa "Kelompok III ayat 87-88" hanya muncul sebagai running header di dalam blok 86 (baris 7610), bukan sebagai sub-header sesudah tajuk. Kepala keempat blok rusak berat (86 ±149 kar, 87–88 ±142 kar, 89 ±85 kar, 90 ±88 kar — diukur dari tajuk blok sampai awal teks ayat dalam norm); fragmen yang masih terbaca sebagian adalah derau OCR murni, tidak dikurangkan dari angka blok (fragmen sebagian masih terbaca pada 86: "Surah Al 'Imran (3) Kelompok Ill ayat 86" — "Ill" adalah OCR dari "III"). Folio dan nomor baris dicatat sebagai inferensi — DRAF.

### §5.3 — Tafsir Kemenag (tahlili + ringkas) — SEIMBANG 5/5

**Peringatan sumber:** tahlili diambil dari **surahquran** sesi ini karena equran.id menghilangkan matn Arab (pola yang sama seperti rentang-rentang sebelumnya). Perbedaan equran vs surahquran: 3:86 hanya gaya transliterasi/kutip/spasi (eq mentah 1.663 vs sq 1.668 kar); 3:87 equran menghilangkan matn Arab — **237 karakter Arab di surahquran vs 0 di equran** (1 kutipan: QS 29:25); 3:88 norm-equal (eq mentah 475 vs sq 475 kar); 3:89 norm-equal (eq mentah 1.017 vs sq 1.016 kar — selisih hanya spasi); 3:90 equran menghilangkan matn Arab — **240 karakter Arab di surahquran vs 0 di equran** (2 kutipan: QS 42:25 dan QS 3:90). Panjang ternormalisasi: surahquran 1.668/726/475/1.016/2.128 (total **6.013**); equran (mentah) 1.663/450/475/1.017/1.832 (total **5.437**).

#### §5.3.1 — Tabel panjang karakter (diukur dari irisan ternormalisasi)

| Ayat | Tahlili (surahquran) | Tahlili (equran, mentah) | Ringkas (qurano) | Wajiz (surahquran) |
|---|---|---|---|---|
| 3:86 | 1.668 | 1.663 | 809 | 809 |
| 3:87 | 726 | 450 | 314 | 313 |
| 3:88 | 475 | 475 | 221 | 219 |
| 3:89 | 1.016 | 1.017 | 518 | 518 |
| 3:90 | 2.128 | 1.832 | 436 | 436 |
| **Total** | **6.013** | **5.437** | **2.298** | **2.295** |

Ringkasan tahlili kata-kata sendiri: **3:86** — sebab turun ayat 86–89: hadis riwayat Ibnu Jarir, an-Nasa'i, al-Hakim, dan Ibnu Hibban dari Ibnu Abbas — seorang Anshar masuk Islam, lalu murtad dan bergabung ke golongan musyrik, tetapi menyesal dan minta ditanyakan "Bisakah diterima tobat saya?" — maka turun ayat 86–89, lalu ia kembali masuk Islam (lihat §5.9); yang kembali kafir sesudah beriman tidak diberi jalan petunjuk — mereka tidak mengakui berita gembira kedatangan Nabi Muhammad dalam kitab-kitab mereka (semula ingin mengikuti nabi baru bila dari kalangan mereka; setelah ternyata Muhammad bukan dari kalangan mereka, mereka mengingkarinya walau disertai bukti-bukti nyata); mereka menganiaya diri sendiri; petunjuk hanya berpengaruh bila jiwa bersih sehingga dapat menerima bukti kebenaran — hati yang dinodai kezaliman akan menyeleweng. **3:87** — mereka pantas mendapat kemurkaan Allah, malaikat, dan manusia seluruhnya; manusia umumnya akan melaknati mereka yang murtad — kutipan QS al-ʿAnkabūt [29]: 25 (Ibrahim: berhala-berhala yang disembah hanya untuk kasih sayang di dunia, lalu di hari Kiamat saling mengingkari dan saling mengutuk). **3:88** — kafir sesudah beriman menerima kemurkaan dan siksa Allah selamanya, kekal di neraka Jahanam tanpa keringanan sedikit pun dan tanpa pengampunan apa pun — keingkaran dan kekafiran telah meresap dalam hati; kemurkaan tak dapat dihindarkan dengan alasan apa pun; azab tak dapat ditunda-tunda. **3:89** — yang betul-betul bertaubat (meninggalkan kekafiran, menyesali perbuatan salah, memperbaiki masa depan dengan amal saleh, memupuk iman, mengubah tingkah laku jahat) masih dibuka pintu tobat selebar-lebarnya; tobat yang tidak dibuktikan amal baik tidak ada artinya (banyak orang menyatakan tobat dengan penyesalan dan istigfar lalu mengulangi perbuatan jahatnya — tobat semacam itu tidak memberi pengaruh dan tidak sanggup mengobati penyakitnya); yang membuktikan tobat dalam perbuatan nyata mendapat pengampunan dan rahmat Allah. **3:90** — yang dimaksud orang kafir = Ahli Kitab yang beriman akan kedatangan Nabi Muhammad yang tersebut dalam kitab-kitab mereka, lalu setelah diutus mereka kafir (mengingkari, menentang, memusuhi) — tobat mereka sekali-kali tidak akan diterima; penegasan ini berbeda dengan ayat-ayat lalu (QS asy-Syūrā [42]: 25 — "Dialah yang menerima tobat dari hamba-hamba-Nya"); kekafiran mereka bertambah-tambah dan menjadi-jadi sehingga tidak mungkin diterima tobatnya (kutipan QS 3:90); jiwa baik (menyesali dosa, menjauhi dosa) masih bisa diharapkan ampunan, tetapi jiwa kotor (sarang kemusyrikan/kekafiran, dicekam dorongan berbuat dosa, hati terbelenggu dari cahaya kebenaran) amat sukar dibersihkan kembali; mereka betul-betul tersesat, menempuh jalan salah, tidak akan bahagia, tidak ada harapan petunjuk dan pengampunan selama-lamanya.

#### §5.3.2 — Pola equran menghilangkan matn Arab (KEMBALI — dua kali rentang ini)

Pola ini pertama kali ditemukan di 3:36–40 dan berulang di 3:46–50, 3:51–55, 3:61–65 (3:62: 191 kar; 3:64: 1.021 kar), 3:66–70 (3:69: 515 kar), 3:71–75 (3:71: 235 kar), 3:76–80 (3:75: 173 kar; 3:79: 606 kar), dan 3:81–85 (3:84: 254 kar); kini 3:87: 237 kar dan 3:90: 240 kar. Equran menghilangkan matn Arab pada kutipan panjang; surahquran dipakai sebagai sumber tahlili sesi ini. Pada 3:90 equran mengganti kedua kutipan Arab dengan penanda "¦" (satu untuk QS 42:25, satu untuk QS 3:90) — bukan sekadar menghilangkan, melainkan menandai tempat yang hilang; pada 3:87 kutipan QS 29:25 hilang tanpa penanda. Pola ini dicatat sebagai temuan lab yang berulang, bukan kesalahan satu ayat.

### §5.4 — Pola ringkas–Mishbah (F-334): 0/5 setelah adjudikasi (mentah 2/5)

Mentah: 8-gram bersama antara ringkas (Wajiz) dan blok Mishbah: 3:86 = **2**, 3:87 = 0, 3:88 = 0, 3:89 = 0, 3:90 = 0 (untuk 3:87 dan 3:88 pengujiannya memakai blok gabungan 87–88, 2.706 kar — tetap 0). Kedua 8-gram bersama pada 3:86 adalah: "akan memberi petunjuk kepada suatu kaum yang kafir" dan "Allah akan memberi petunjuk kepada suatu kaum yang" — **keduanya adalah render Indonesia atas klausul ayat 3:86 itu sendiri** (kutipan matn ayat yang diterjemahkan: "Bagaimana Allah akan memberi petunjuk kepada suatu kaum yang kafir..."), bukan komentar khas Mishbah. **Adjudikasi: 0/5** — mengikuti preseden adjudikasi koordinator 3:41–45 §9.2 butir 3 (gram bersama yang didikte wording ayat bukan penyalinan uraian). Pola F-334 (ringkas bukan salinan uraian Mishbah) tetap berdiri; ringkas = Wajiz verbatim 5/5 melalui qurano (§5.5).

### §5.5 — Pola ringkas = Wajiz verbatim (5/5)

Panjang ternormalisasi surahquran/qurano: Wajiz 809/313/219/518/436 (total 2.295); ringkas 809/314/221/518/436 (total 2.298). Isi sama modulo artefak spasi/kutip **dan artefak pemenggalan baris qurano** (3:87 "Allah ," vs "Allah," — spasi sebelum koma; 3:88 "di dalamnya ." vs "di dalamnya." dan "t idak" vs "tidak" — kata terbelah di batas baris HTML qurano; 3:86, 3:89, 3:90 sama persis setelah normalisasi). **Ringkas = Wajiz verbatim 5/5 melalui qurano** (pola F-334 terpenuhi; panjang ringkas qurano diekstrak ulang secara independen dari blok "Tafsir Ringkas Kemenag" di halaman HTML). Label "Tafsir Ringkas Kemenag" tetap dipakai apa adanya (F-334, DRAF — perlu konfirmasi cetakan). Ringkasan kata-kata sendiri dari isinya (bukan kutipan R33): **3:86** — penolakan Yahudi terhadap kebenaran Nabi Muhammad dan Islam mengakibatkan mereka tidak memperoleh hidayah; bagaimana Allah memberi petunjuk kepada kaum kafir setelah melihat bukti kebenaran, mengakui Muhammad benar-benar rasul, dan bukti jelas (Al-Qur'an dan kitab-kitab suci lain) sampai kepada mereka; sikap itu kezaliman — Allah tidak memberi petunjuk kepada orang zalim (tahu kebenaran tetapi melanggar, mengingkari, bahkan menentang). **3:87** — tetap kafir dan tidak mau bertaubat → laknat Allah (dijauhkan dari rahmat); para malaikat berulang-ulang melaknatnya; manusia seluruhnya juga melaknatnya (memandang dengan pandangan hina). **3:88** — di akhirat dimasukkan ke neraka dan kekal di dalamnya; azab tidak diringankan; tidak diberi penangguhan sedikit pun untuk mengajukan alasan. **3:89** — tetap terlaknat kecuali yang bertaubat (menghentikan sama sekali perilaku kafir + perbaikan: menghilangkan perusak akidah dan amal); Allah menerima tobatnya — tiga kriteria: menghentikan dosa, menyesali perbuatan, berjanji tidak mengulanginya. **3:90** — syarat diterimanya tobat = terus-menerus dalam keimanan; kafir setelah beriman lalu bertambah kufur (murtad, membuat kerusakan, menyakiti orang Islam) → tobat tidak diterima karena tidak mungkin tulus; mereka sesat dan semakin jauh dari kebenaran.

### §5.6 — "Terjemahan Shihab" vs Tafseer Muntakhab (D-1472): 124/124

Teks "Terjemahan Shihab" di surahquran = **Tafseer Muntakhab verbatim 5/5** pada rentang ini dengan normalisasi kuat (D-1472 kini **124/124** = 119 + 5). Perincian per ayat (normalisasi kuat): 3:86 verbatim (274 vs 275 — Muntakhab menambahkan `.` di akhir); 3:87 verbatim (113 vs 114 — `.` di akhir Muntakhab); 3:88 verbatim (107 vs 108 — `.` di akhir Muntakhab); 3:89 verbatim (311 vs 312 — `.` di akhir Muntakhab); 3:90 verbatim (473 vs 474 — `.` di akhir Muntakhab). **Tidak ada pola selisih baru** — selisih-selisih adalah artefak tepi `.` yang sudah dikenal (preseden 3:65, 3:70, 3:71). Ringkasan kata-kata sendiri dari isinya (teks verbatim lengkapnya ada di payload surahquran; dossier ini tidak mengutipnya ulang kata-per-kata): **3:86** — Allah tidak akan menunjukkan orang-orang yang bersaksi para rasul itu benar dan bukti-bukti telah didatangkan, lalu mengingkari mukjizat yang dibawanya; itu kelaliman; Allah tidak memberi petunjuk kepada orang-orang lalim. **3:87** — di hadapan Allah mereka dibalas murka dan laknat-Nya, dan laknat semua malaikat dan manusia pilihan. **3:88** — mereka tidak dibebaskan dari laknat itu dan tidak diringankan siksanya; mereka juga tidak akan ditangguhkan. **3:89** — yang menghentikan perbuatan dosa, bergabung ke golongan orang saleh, dan memperbaiki kerusakan-kerusakan yang mereka perbuat akan diampuni Allah dengan sifat kasih-Nya; *maghfirah* dan *rahmah* adalah dua sifat luhur Allah. **3:90** — syarat memperoleh pengampunan Tuhan dengan *rahmah* dan *maghfirah*-Nya adalah selalu memelihara keimanan; yang mengingkari kebenaran setelah sebelumnya tunduk dan percaya, bahkan semakin ingkar, rusak, dan menyakiti orang Mukmin, Allah tidak akan menerima pertobatan mereka karena tidak sungguh-sungguh dan tulus; dengan perbuatan itu mereka menjadi jauh dari kebenaran.

### §5.7 — Jalalayn — SEIMBANG 5/5

Panjang ternormalisasi: 3:86 411; 3:87 126; 3:88 147; 3:89 240; 3:90 299 kar (total 1.223). Ringkasan kata-kata sendiri: **3:86** — bagaimana Allah akan menunjuki suatu kaum yang kafir setelah mereka beriman dan menyaksikan bahwa Muhammad itu benar-benar rasul dan telah datang pula kepada mereka keterangan-keterangan (bukti-bukti nyata atas kebenaran Nabi saw.); Allah tidak menunjuki orang-orang aniaya (orang-orang kafir). **3:87** — mereka itu balasannya ialah laknat Allah yang ditimpakan atas mereka, begitu pula laknat malaikat dan seluruh umat manusia. **3:88** — kekal mereka di dalamnya (di dalam laknat atau di dalam neraka itu); tidak diringankan siksa dari mereka dan tidak pula mereka diberi tangguh. **3:89** — kecuali orang-orang yang bertaubat sesudah itu dan mengadakan perbaikan terhadap amal perbuatan mereka, karena sesungguhnya Allah Maha Pengampun terhadap mereka, lagi Maha Penyayang; ekor 3:89 adalah sabab 3:90 — "Ayat berikut turun mengenai orang-orang Yahudi" (lihat §5.9). **3:90** — sesungguhnya orang-orang yang kafir terhadap Isa setelah mereka beriman kepada Musa, kemudian bertambah kekafiran mereka terhadap Muhammad, tidaklah akan diterima tobat mereka jika mereka dalam keadaan sekarat atau meninggal di dalam kekafiran; dan merekalah orang-orang yang sesat.

### §5.8 — Mokhtasar — SEIMBANG 5/5

Panjang ternormalisasi: 3:86 463; 3:87 211; 3:88 174; 3:89 221; 3:90 300 kar (total 1.369). Ringkasan kata-kata sendiri: **3:86** — bagaimana mungkin Allah menunjukkan jalan iman kepada-Nya dan kepada Rasul-Nya bagi orang-orang yang kafir setelah beriman kepada Allah dan bersaksi bahwa apa yang dibawa Rasulullah Muhammad adalah hak, dan telah datang kepada mereka bukti-bukti nyata yang menunjukkan kebenaran hal itu; Allah tidak akan menunjukkan jalan iman kepada orang-orang zalim yang sengaja memilih jalan sesat daripada jalan benar. **3:87** — balasan bagi orang-orang zalim yang memilih kebatilan: mereka akan dilaknat oleh Allah, para Malaikat, dan seluruh manusia; mereka semua dijauhkan dari rahmat Allah dan terusir darinya. **3:88** — mereka kekal di dalam neraka, tidak akan keluar darinya, dan tidak akan diringankan siksanya; mereka tidak akan diberi tenggang waktu untuk bertaubat maupun meminta maaf. **3:89** — kecuali orang-orang yang bertaubat kepada Allah setelah kekafiran dan kezaliman mereka, dan memperbaiki amal perbuatan mereka; sesungguhnya Allah Maha Pengampun lagi Maha Pengasih bagi hamba-hamba-Nya yang bertaubat. **3:90** — orang-orang yang kafir sesudah beriman dan larut dalam kekafirannya sampai mereka melihat kematian, maka taubat mereka tidak akan diterima ketika maut datang menjemput karena kesempatannya sudah habis; mereka itulah orang-orang yang tersesat dari jalan lurus menuju Allah Ta'ala.

### §5.9 — Asbab al-nuzul — TIGA BARU MASUK DRAF (3:86–89, 3:86, 3:90)

**Tiga klaim asbabun nuzul baru untuk rentang ini — status: MASUK daftar DRAF** (§9.2 butir 5–6), seperti asbab 3:61, 3:65, 3:68, 3:71–73, 3:77–79, dan 3:85:

1. **Asbab 3:86–89 — laki-laki Anshar yang murtad lalu menyesal (tahlili 3:86 + Hamka 3:89).** Tahlili 3:86: hadis riwayat Ibnu Jarir, an-Nasa'i, al-Hakim, dan Ibnu Hibban dari Ibnu Abbas — seorang Anshar sudah masuk Islam, kemudian murtad dan bergabung ke golongan musyrik, tetapi menyesal; ia minta kepada kaumnya agar ditanyakan kepada Rasulullah saw., "Bisakah diterima tobat saya?" — maka turun ayat 86–89, lalu ia kembali masuk Islam. Hamka 3:89 meriwayatkan kisah yang sama (an-Nasa'i, Ibnu Hibban, dan al-Hakim dari Ibnu Abbas) dengan rumusan "itulah sebab turun ayat ini, sampai kepada 'Allah adalah Maha Pengampun lagi Penyayang'". Dua sumber tafsir, satu riwayat — perlu verifikasi dari sumber asbab primer (al-Wahidi, al-Suyuti, dll.) sebelum diputuskan; **jangan diputus di sini**. Catatan: Hamka 3:89 juga memuat riwayat Musaddad dari Abdurrazak dari Mujahid tentang al-Harits bin Suaid (datang, Islam, kafir, kembali; ayat dibacakan keluarganya; ia kembali Islam) — riwayat ini dibaca sebagai **varian kisah yang sama** (tokoh Anshar yang murtad = al-Harits), bukan sabab terpisah.
2. **Asbab 3:86 — Ahlul Kitab Yahudi dan Nasrani yang murtad (Hamka 3:86).** "Berbagai riwayat tentang turunnya ayat ini" — Ibnu Jarir dan Ibnu Abi Hatim melalui al-Aufi dari Ibnu Abbas: beberapa Ahlul Kitab dari Yahudi dan Nasrani yang dahulu telah beriman kepada Muhammad dan mengakui kerasulannya, menerima beliau saat pindah ke Madinah, lalu setelah mendapat peluang menyusun kekuatan menentang dan murtad. Satu sumber (Hamka) — perlu verifikasi dari sumber asbab primer sebelum diputuskan; **jangan diputus di sini**. Catatan: riwayat ini dan riwayat Anshar (butir 1) sama-sama menjelaskan turunnya 3:86 — keduanya dicatat sebagai klaim terpisah karena sanad dan tokohnya berbeda; verifikasi primer yang akan menentukan apakah keduanya merujuk peristiwa yang sama atau berbeda.
3. **Asbab 3:90 — orang-orang Yahudi (Jalalayn ekor 3:89 + Mishbah 3:90).** Jalalayn (ekor 3:89): "Ayat berikut turun mengenai orang-orang Yahudi." Mishbah 3:90 memuat pendapat kedua: "Ada juga yang berpendapat bahwa ayat ini turun menyangkut orang-orang Yahudi dan Nasrani, yang semua mereka — sebelum Nabi Muhammad saw. diutus — percaya tentang akan hadirnya seorang nabi... tetapi setelah beliau diutus... mereka kafir dan ingkar, bahkan bertambah kekufuran itu dengan aneka pelanggaran serta tipu daya untuk menggagalkan risalah beliau." Dua sumber tafsir — perlu verifikasi dari sumber asbab primer sebelum diputuskan; **jangan diputus di sini**.

**Bukan asbab (ilustrasi/contoh/hadis terkait, dicatat agar tidak disalahartikan sebagai sabab):** nama-nama yang murtad — Abu Amir ar-Rahib, al-Harits bin Suaid, dan 12 orang yang lain (Hamka 3:88, dari Ikrimah) — adalah identifikasi pelaku dalam konteks 3:86–87, bukan riwayat sabab tersendiri; identifikasi "Ahli Kitab yang beriman akan kedatangan Nabi Muhammad" (tahlili 3:90) dan pendapat pertama Mishbah 3:90 ("ayat ini berbicara tentang orang-orang Yahudi... kufur kepada Isa setelah beriman kepada Musa") adalah identifikasi *mukhāṭab*, bukan riwayat sabab; riwayat Mujahid tentang al-Harits (Hamka 3:89) adalah varian kisah Anshar (butir 1), bukan sabab terpisah; kepala blok Mishbah 86/87–88/89/90 yang rusak berat tidak memuat klaim asbab yang dapat dibaca andal.

Klaim-klaim di atas dibaca dari tafsir (TERVALIDASI sebagai isi tafsir tersebut), tetapi perlu verifikasi dari sumber asbab (al-Wahidi, al-Suyuti, dll.) sebelum diputuskan — **jangan diputus di sini**. Tidak ada klaim asbab baru lain untuk rentang ini.

## §6 — Waqf

**Tanzil (kumulatif dari awal mushaf, s.d. 3:90):** ۖ192 / ۗ147 / ۚ200 / ۙ6 / ۘ4 / ۛ4 / ۞23 — **total 576** (delta rentang: ۚ+1 — dari 3:86). Surah 3 saja s.d. 3:90 = 86 (ۖ31 / ۗ30 / ۚ21 / ۞4). Angka s.d. 3:85 (575) terkonfirmasi ulang persis oleh hitung ulang sesi ini.

**Bimas:** waqf 3:86–90 **TIDAK TERSEDIA** (lubang ke-18) — tidak ada tambah/tukar/hapus yang dapat dilaporkan; kumulatif Bimas tetap **647 tanda** (s.d. 3:15: ۖ47/ۗ374/ۚ132/ۙ59/ۘ8/ۛ6/۞20). Pola tukar waqf Bimas (7 tukar di 3:6–10, 6 tukar di 3:11–15) tidak dapat dilanjutkan tanpa payload.

## §7 — Daftar DRAF (D-3420–D-3492, 73 butir sekuensial)

### §7.1 — Teks dan terjemahan (D-3420–D-3442, 23 butir)

- **D-3420** — Token rentang 61 (3:86=18, 3:87=9, 3:88=9, 3:89=11, 3:90=14). Kumulatif Surah 3 s.d. 3:90 = **1.538**; Juz 3 = **2.583**; total lab **7.654 token + 29 kata Fatihah**. QC kata berjenis `word` = Bayna = 61, selisih 0. **TERVALIDASI.**
- **D-3421** — SHA-256 per ayat (3:86 `af1ff81d…0b5e1d`, 171 kar, 324 byte; 3:87 `f5e62e17…9f78b4`, 100 kar, 192 byte; 3:88 `9e96454c…e6e7e6`, 73 kar, 138 byte; 3:89 `ec341ba8…bab6c8`, 92 kar, 174 byte; 3:90 `2d48ecae…6ecfbf`, 132 kar, 251 byte). **TERVALIDASI.**
- **D-3422** — Codepoint Tanzil rentang: syaddah 22, dagger 9, waslah 15, maddah 7, U+06DF 8 (kata QAC 3:86:5, 3:86:8, 3:87:1, 3:89:3, 3:89:7, 3:90:3, 3:90:7, 3:90:12), U+0654 0, tatweel 0, U+06E2 1 (kata QAC 3:89:4), U+06E5 0, U+06E6 0, U+06E7 0, U+06ED 0, fathatan 2, dammatan 3, kasratan 0, sukun 27. **TERVALIDASI** (posisi kata penomoran QAC, diverifikasi programatis).
- **D-3423** — Tidak ada codepoint baru vs Surah 2 (himpunan codepoint rentang ini ⊆ himpunan Surah 2 — diverifikasi programatis atas seluruh berkas Tanzil). **TERVALIDASI.**
- **D-3424** — Quran.com `text_uthmani` STRICT: **1/5** (3:89 identik; 4 ayat lain berbeda hanya oleh tatweel; 8 sisipan pada 8 kata: 3:86:7, 3:86:13, 3:86:18, 3:87:1, 3:87:7, 3:88:1, 3:90:5, 3:90:12); 5/5 setelah strip tatweel. Seri identik Surah 3 s.d. 3:90: **23/90** strict. Waqf QC = Tanzil 5/5. **TERVALIDASI.**
- **D-3425** — AlQuranCloud `quran-uthmani`: **2/5 identik** (3:87, 3:88) — beda: tambahan mīm kecil **U+06ED ×4** sesudah fathatan/dammatan (3:86:4, 3:86:11, 3:89:10, 3:90:8); U+06E2 AQC ×1 (3:89:4) sama dengan Tanzil, bukan tambahan; 0 substitusi. **TERVALIDASI** (AQC bukan saksi utama — D-138).
- **D-3426** — Quran.com array `words`: kata berjenis `word` = 18/9/9/11/14 = QAC; tiap ayat punya 1 kata berjenis `end` (penanda akhir ayat) yang dikeluarkan dari hitungan — konvensi yang sama seperti rentang sebelumnya. **TERVALIDASI.**
- **D-3427** — Bayna.co 200; tombol mentah 18/9/9/11/14 = QAC 5/5 (tanpa pemecahan kata pada rentang ini); meta 18/9/9/11/14; teks cocok; waqf = Tanzil 5/5 (3:86 ۚ×1). **TERVALIDASI.**
- **D-3428** — **Live re-fetch Bimas sesi ini GAGAL lagi (kedelapan belas kalinya berturut-turut)**: `web-api.qurankemenag.net` mengembalikan **403** (`{"code":403,"message":"Forbidden"}`, 34 byte) untuk `/api/verses/3/86` dan `/api/quran/3/86`; `quran.kemenag.go.id/quran/3` hanya shell Angular 4.999 byte (ukuran sama persis dengan lubang ke-13 s.d. ke-17). **DRAF.**
- **D-3429** — **Terjemahan Kemenag 2019 untuk 3:86–90 TIDAK TERSEDIA**: tidak ada payload tersimpan untuk ayat-ayat ini. Tidak dikutip apa pun sebagai 2019. Perlu pembacaan langsung ulang (live browser). **TERBUKA.**
- **D-3430** — Latin Bimas 3:86–90 **TIDAK TERSEDIA** (alasan yang sama). **TERBUKA.**
- **D-3431** — Catatan kaki Bimas 3:86–90 **TIDAK DIKETAHUI** — bukan "tidak ada". Nomor terakhir terverifikasi tetap no. 86 (3:13). **TERBUKA.**
- **D-3432** — Waqf Bimas 3:86–90 **TIDAK TERSEDIA** — tidak ada tambah/tukar/hapus yang dapat dilaporkan; kumulatif Bimas tetap 647 tanda (s.d. 3:15). **TERBUKA.**
- **D-3433** — Saheeh: 5/5 verbatim (dari `qc-3-86-90/qc-3-{86..90}.json`); `<sup>` 1, pada 3:89 (`foot_note=196064` sesudah "after that"); U+00AD 0; petik ganda 3:86=0, 3:87=0, 3:88=0, 3:89=0, 3:90=0; **ujaran malaikat 3:47 tetap tanpa tutup yang dapat diidentifikasi** (TERBUKA); tidak ada kata "malaikat"/"Jibril" pada Saheeh rentang ini. **TERVALIDASI.**
- **D-3434** — R33: 5/5 verbatim (bukan saksi 2019); `<sup>` 0; U+00AD 0; petik ganda 3:86=0, 3:87=0, 3:88=0, 3:89=0, 3:90=0. **TERVALIDASI.**
- **D-3435** — Pra-2019 (AQC `id.indonesian`): 5/5 terbaca; "menunjuki" + "keterangan-keteranganpun" + "tidak menunjuki orang-orang yang zalim" 3:86 (R33: "memberi petunjuk" + "bukti-bukti yang jelas telah sampai kepada mereka" + "tidak memberi petunjuk kepada orang zalim"); "bahwasanya laknat Allah ditimpakan kepada mereka, (demikian pula) laknat para malaikat dan manusia seluruhnya," 3:87 (R33: "ditimpa laknat Allah, para malaikat, dan manusia seluruhnya,"); "tidak diringankan siksa dari mereka, dan tidak (pula) mereka diberi tangguh," 3:88 (R33: "tidak akan diringankan azabnya, dan mereka tidak diberi penangguhan,"); "orang-orang yang taubat, sesudah (kafir) itu" + "Karena sesungguhnya Allah Maha Pengampun lagi Maha Penyayang" 3:89 (R33: "orang-orang yang bertobat setelah itu" + "maka sungguh, Allah Maha Pengampun, Maha Penyayang"); "Sesungguhnya orang-orang kafir sesudah beriman" + "sekali-kali tidak akan diterima taubatnya" 3:90 (R33: "Sungguh, orang-orang yang kafir setelah beriman" + "tidak akan diterima tobatnya"); petik ganda 3:86=0, 3:87=0, 3:88=0, 3:89=0, 3:90=0. **TERVALIDASI.**
- **D-3436** — **Batas mushaf: TIDAK ADA YANG BARU rentang ini** — halaman 61 BERLANJUT (dibuka 3:84); rukuk 50 BERLANJUT (dibuka 3:81); rubʿ 24 (hizb 6) BERLANJUT (dibuka 3:75); QC + AQC sepakat atas kelima ayat. **TERVALIDASI.**
- **D-3437** — Hitungan waqf kumulatif Tanzil s.d. 3:90 (dari awal mushaf): ۖ192 / ۗ147 / ۚ200 / ۙ6 / ۘ4 / ۛ4 / ۞23 (total 576; delta rentang ۚ+1 — 3:86). Surah 3 saja s.d. 3:90 = 86 (ۖ31 / ۗ30 / ۚ21 / ۞4). Angka s.d. 3:85 (575) terkonfirmasi ulang persis oleh hitung ulang sesi ini. **TERVALIDASI.**
- **D-3438** — U+06D5 di teks Tanzil rentang ini = 0; **dan 0 di seluruh berkas Tanzil** (verifikasi programatis atas 6.236 baris sesi ini). Daftar Bimas "3:4:6 (berikutnya 3:49, 3:97)" tetap DRAF sisi Bimas — **3:49 tetap TIDAK TERVERIFIKASI** karena Bimas tidak terbaca (sisi Tanzil 3:49 = 0). **TERVALIDASI** (sisi Tanzil; sisi Bimas TERBUKA).
- **D-3439** — U+06E2 = 1 di Tanzil rentang ini (3:89:4 `min`); **kumulatif Surah 3 s.d. 3:90 NAIK 16 → 17**. U+06E5 = 0 di Tanzil rentang ini; kumulatif Surah 3 s.d. 3:90 tetap 15. U+0654 = 0 di Tanzil rentang ini; kumulatif Surah 3 s.d. 3:90 = 18. AQC menambahkan mīm kecil U+06ED ×4 di atas Tanzil (3:86:4, 3:86:11, 3:89:10, 3:90:8), plus 0 substitusi (lihat §3.8). **TERVALIDASI.**
- **D-3440** — **D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞)** — dihitung ulang sesi ini dengan metode kanonik (normalisasi waslah→alif DAHULU). **Ayat-identik BARU: 3:88 ≡ 2:162 dan 3:89 ≡ 24:5** (keduanya sudah termasuk dalam 98 grup D-1503 — grupnya sudah ada, ayat-ayat ini kini teridentifikasi sebagai anggotanya). **TERVALIDASI.**
- **D-3441** — **Paralel frasa BARU rentang ini:** `kafarū baʿda īmānihim` 2/2 (3:86, 3:90); `baʿda īmānihim` 3/3 (3:86, 3:90, 5:108); `wa-Allāhu lā yahdī al-qawma al-ẓālimīn` 6/6 (2:258, 3:86, 9:19, 9:109, 61:7, 62:5); `lā yahdī al-qawma al-ẓālimīn` 10/10; `al-qawma al-ẓālimīn` 19/19; `laʿnata Allāhi wa-al-malāʾikati` 2/2 (2:161, 3:87); `wa-al-malāʾikati wa-al-nāsi ajmaʿīn` 2/2 (2:161, 3:87); `al-malāʾikati wa-al-nāsi` 2/2 (2:161, 3:87); `wa-al-nāsi ajmaʿīn` 4/4 (2:161, 3:87, 11:119, 32:13); `khālidīna fīhā` 40/40; `khālidīna fīhā lā yukhaffafu` 2/2 (2:162, 3:88); `lā yukhaffafu ʿanhumu al-ʿadhāb` 2/2 kata-murni (2:162, 3:88); `yukhaffafu ʿanhumu al-ʿadhāb` 3/3 (2:86, 2:162, 3:88); `wa-lā hum yunẓarūn` 5/5; `lā hum yunẓarūn` 5/5; `illā alladhīna tābū` 5/5 (2:160, 3:89, 4:146, 5:34, 24:5); `alladhīna tābū min baʿdi dhālika` 2/2 (3:89, 24:5); `tābū min baʿdi dhālika` 3/3 (3:89, 16:119, 24:5); `min baʿdi dhālika` 12/12; `baʿdi dhālika` 23/23; `wa-aṣlaḥū fa-inna Allāha ghafūrun raḥīm` 2/2 (3:89, 24:5); `fa-inna Allāha ghafūrun raḥīm` 8/8; `Allāha ghafūrun raḥīm` 22/22 kata-murni; `ghafūrun raḥīm` 42/42 kata-murni; `thumma izdādū kufran` 2/2 (3:90, 4:137); `izdādū kufran` 2/2 (3:90, 4:137). Dikonfirmasi ulang: `fī al-ākhirati` 24/24 kata-murni; `baʿda dhālika` 23/23 kata-murni. **TERVALIDASI.**
- **D-3442** — Qiraat selain Hafs seluruhnya **DRAF** (tidak ada tabel varian dari ingatan/agregator); rasm Utsmani lapis utama, imla'i belum diputuskan. **DRAF** (status berdiri). Catatan: tidak ada varian qiraat yang disebut Jalalayn/Mokhtasar pada rentang ini (Jalalayn 3:90 "kafir terhadap Isa setelah beriman kepada Musa" adalah tafsir isi, bukan varian qiraat).

### §7.2 — Anotasi (D-3443–D-3461, 19 butir)

- **D-3443** — Komposisi: **39 berkonten (34 TERVALIDASI + 5 DRAF) + 22 fungsi + 0 nama diri = 61**. Per ayat: 3:86 = 15+3+0; 3:87 = 6+3+0; 3:88 = 4+5+0; 3:89 = 6+5+0; 3:90 = 8+6+0. Kumulatif Surah 3 s.d. 3:90 = **1.538 token**. **TERVALIDASI.**
- **D-3444** — **28 akar berkonten berbeda; 30 lema** (26 akar berlema 1; 2 akar berlema >1: k-f-r *kafara*+*kufr*, t-w-b *tāba*+*tawbah*). **TERVALIDASI.**
- **D-3445** — **Total akar lab TETAP 502 (492 TERVALIDASI, 10 DRAF)** — 0 akar baru sesi ini. Daftar 10 DRAF tidak berubah. **TERVALIDASI.**
- **D-3446** — Verifikasi keberadaan: **28 dari 28 akar HIT** pola eksak `| akar |` atas 559 berkas `.md` (hit terkecil z-y-d 9, kh-f-f 11, j-z-y 14, l-ʿ-n 20, ḍ-l-l 22) — kelima hit terkecil diverifikasi sebagai pencatatan akar lab yang sah (z-y-d: 2:10:4 dan 2:58:19; kh-f-f: 2:86:8; j-z-y: 2:48:4; l-ʿ-n: 2:88:5 dan 2:89:23; ḍ-l-l: dossier-dossier lama). **TERVALIDASI.**
- **D-3447** — Lokus DRAF: **5** (ʾ-l-h ×4, n-w-s ×1). **TERVALIDASI.**
- **D-3448** — ʾ-l-h ×4 (3:86:3, 3:86:14, 3:87:6, 3:89:9) — DRAF (perdebatan a-l-h vs ism ʿalam tidak diputus; §11 A1 TAHAN DRAF). **DRAF.**
- **D-3449** — n-w-s ×1 (3:87:8, *al-nās* — N) — DRAF (§11 A2 TAHAN DRAF; QAC n-w-s vs Bayna ʾ-n-s, perlu putusan leksikografis). **DRAF.**
- **D-3450** — Ẓarf: **saksi 89 = *baʿda* 3:86:6 (DIKUNCI) dan saksi 90 = *baʿda* 3:90:4 (DIKUNCI)** (§9.2 butir 3 — DIKUNCI koordinator 2026-12-01). **TERVALIDASI.**
- **D-3451** — *baʿda* 3:86:6 (T, berakar b-ʿ-d → berkonten) = **saksi 89 (DIKUNCI)**; *baʿda* 3:90:4 (T, berakar b-ʿ-d → berkonten) = **saksi 90 (DIKUNCI)** (penomoran per-lokus; preseden: *baʿda* 2:120:19 saksi 10, 2:164:27 saksi 27, 3:80:10 saksi 87, 3:82:3 saksi 88). **TERVALIDASI.**
- **D-3452** — *baʿdi* 3:89:5 (N, genitive noun, berakar b-ʿ-d → berkonten) — **BUKAN saksi ẓarf** (label N, bukan T/LOC); klasifikasi mengikuti label QAC per lokus. **TERVALIDASI.**
- **D-3453** — *kayfa* 3:86:1 (INTG) = **fungsi, bukan saksi** (preseden 2:28:1, 2:260:52, 3:6:6 — meski head QAC menyatakan akar k-y-f, lab mengklasifikasikan sebagai fungsi). **TERVALIDASI.**
- **D-3454** — Bukan saksi: `anna` 3:86:9, 3:87:3 (ACC); `lā` 3:86:15, 3:88:3 (NEG); `ulāika` 3:87:1 (DEM); `ʿalayhim` 3:87:4 (P + PRON); `fīhā` 3:88:2 (P + PRON); `ʿanhumu` 3:88:5 (P + PRON); `walā` 3:88:7 (CONJ + NEG); `hum` 3:88:8 (PRON); `illā` 3:89:1 (EXP); `alladhīna` 3:89:2, 3:90:2 (REL); `min` 3:89:4 (P); `dhālika` 3:89:6 (DEM); `fa-inna` 3:89:8 (REM + ACC); `inna` 3:90:1 (ACC); `thumma` 3:90:6 (CONJ); `lan` 3:90:9 (NEG); `wa-ulāika` 3:90:12 (REM + DEM); `humu` 3:90:13 (PRON). **2 lokus T; 0 lokus LOC** pada rentang ini. **TERVALIDASI.**
- **D-3455** — Nama diri: **0** — tidak ada lokus nama diri pada rentang ini (seperti 3:71–75 dan 3:76–80); keempat lokus *Allāh* dihitung berkonten DRAF (§4.6). **TERVALIDASI.**
- **D-3456** — Bayna: tombol 18/9/9/11/14 = QAC 5/5, tanpa pemecahan token; `data-r` **1 mismatch** (*al-nāsi* 3:87:8 — Bayna `data-r='أنس'` vs QAC n-w-s; preseden D-2441, *al-nāsi* 3:21:15); Bayna `data-r='كيف'` pada *kayfa* 3:86:1 vs lab fungsi (preseden 3:6:6 — dicatat, bukan mismatch berkonten); waqf Bayna = Tanzil 5/5 (3:86 ۚ×1). Tidak ada lokus QAC-tanpa-akar yang diberi `data-r` oleh Bayna. **TERVALIDASI.**
- **D-3457** — QAC morfologi 61/61 lokus 200; tidak ada lokus tanpa halaman morfologi; **tidak diperlukan pengganti** — batas D-1561 tidak terpicu. **TERVALIDASI.**
- **D-3458** — Quran.com kata (jenis `word`) = QAC 5/5 (18/9/9/11/14); `text_uthmani` 1/5 strict, 5/5 setelah strip tatweel (8 sisipan tatweel QC di atas Tanzil pada 8 kata). **Hitungan token 61 dihitung tim anotasi dari QAC/QC/Tanzil dan DIKONFIRMASI tim teks** (dossier teks 3:86–90 D-3420: 61, selisih 0). **TERVALIDASI.**
- **D-3459** — Catatan leksikal: *yukhaffafu* 3:88:4 (kh-f-f — kata yang sama dengan 2:86:8); *baʿdi* 3:89:5 vs *baʿda* 3:86:6/3:90:4 (satu akar b-ʿ-d, dua label); *kufran* 3:90:8 vs *kafarū* 3:90:3 (satu akar k-f-r, dua lema); *tawbah* 3:90:11 vs *tābū* 3:89:3 (satu akar t-w-b, dua lema); *al-bayyinātu* 3:86:13 (b-y-n — akar yang sama dengan *bayna* 3:84:24, saksi 72); *izdādū* 3:90:7 (z-y-d bentuk VIII — bandingkan *fazādahumu* bentuk I 2:10:4). **TERVALIDASI.**
- **D-3460** — Lema: k-f-r dihitung 2 lema (*kafara* + *kufr*); t-w-b dihitung 2 lema (*tāba* + *tawbah*); konvensi lema tetap TAHAN DRAF per §11 F3. **TERVALIDASI.**
- **D-3461** — Pertanyaan tim anotasi untuk koordinator (**DIAJUKAN, menunggu §9.2 butir 2–4**): (1) 0 akar baru, total lab tetap 502 (492 T, 10 D); (2) *baʿda* 3:86:6 = saksi 89 dan *baʿda* 3:90:4 = saksi 90 (DIKUNCI koordinator 2026-12-01, per-lokus); (3) *kayfa* 3:86:1 = fungsi (preseden 3:6:6); (4) hitungan token 61 (tim teks: 61, selisih 0). **DIJAWAB koordinator 2026-12-01 (§9.2 butir 2–4).**

### §7.3 — Tafsir (D-3462–D-3481, 20 butir)

- **D-3462** — Hamka 5/5, total **13.463 karakter** (3:86 1.710; 3:87 1.120; 3:88 3.594; 3:89 4.307; 3:90 2.732). Termasuk sampah OCR ≈129 kar (header halaman 124 kar + derau "yar-3" 5 kar di segmen 87); bersih ≈ **13.334 kar**. **TERVALIDASI.**
- **D-3463** — Hamka 3:86 (1.710 kar): pertanyaan retoris — Allah tidak memberi petunjuk kembali kepada kaum kufur sesudah beriman; murtad karena hawanafsu/keras kepala/keuntungan benda; riwayat Ibnu Jarir & Ibnu Abi Hatim via al-Aufi dari Ibnu Abbas (Ahlul Kitab murtad — lihat D-3481). **TERVALIDASI.**
- **D-3464** — Hamka 3:87 (1.120 kar, terpendek rentang ini): sejarah Madinah — perjanjian bertetangga baik, Yahudi turut mempertahankan Madinah; pengkhianatan sembunyi & terang-terangan; janji tinggal "cerita di atas kertas"; Muslimin mengutuk sebab Allah & Malaikat telah mengutuk lebih dahulu. **TERVALIDASI.**
- **D-3465** — Hamka 3:88 (3.594 kar): kekal dalam kutuk Allah/Malaikat/manusia; siksaan dunia (Bani Nadhir diusir, Bani Quraizhah, Khaibar) dan akhirat (neraka Jahanam); di zaman Umar diusir dari tanah Arab; Palestina/Israel — "bukan penyelesaian yang baik"; kutuk tampak dalam sikap hidup/mental/moral; riwayat Ibnu Abi Hatim via al-Aufi dari Ibnu Abbas + Ikrimah: Abu Amir ar-Rahib, al-Harits bin Suaid, + 12 orang; Abu Amir: perjanjian rahasia Romawi, kolone kelima, masjid Dhirar, Tabuk; permohonan ampun ditolak. **TERVALIDASI.**
- **D-3466** — Hamka 3:89 (4.307 kar, terpanjang rentang ini): garis keadilan Tuhan; pintu taubat tidak tertutup; pepatah "Sesat surut terlangkah kembali; kufur taubat gawa (khilaf) memperbaiki"; riwayat an-Nasa'i, Ibnu Hibban, al-Hakim dari Ibnu Abbas (Anshar murtad — sabab, lihat D-3481); riwayat Musaddad dari Abdurrazak dari Mujahid (al-Harits bin Suaid); seleksi Abu Amir vs al-Harits. **TERVALIDASI.**
- **D-3467** — Hamka 3:90 (2.732 kar): dahulu Islam, tahu hukum & rahasia pertahanan, murtad karena hawanafsu/kepentingan diri; kufur bertambah-tambah; membuka rahasia pertahanan kepada musuh — bahaya lebih besar dari musuh luar; taubat tidak diterima/tidak dipercaya; sesat = jiwa/mental rusak (anjing perayam); Rasyid Ridha (al-Manar): dua perumpamaan kain kotor lumpur. **TERVALIDASI.**
- **D-3468** — Pemotongan segmen Hamka: **rantai tersambung** — segmen 86 dimulai di 357601, tepat di ujung segmen 85 (dossier 3:81–85), tanpa celah/tumpang-tindih. Label `(pangkal ayat N)` untuk 86, 88, 89, 90, 91; **tidak ada label `(pangkal ayat 87)` di wilayah Surah 3**; komentar 87 dipisah pada blok kutipan "(ayat 87)" (359312) (86 = 357601–359312; 87 = 359312–360433; 88 = 360433–364028; 89 = 364028–368336; 90 = 368336–371069); header halaman 124 kar + derau "yar-3" 5 kar; karakter Arab di luar sampah = 0; **tidak ada flag "Maryam 19:53" pada rentang ini** (pencarian Idris/19:53/19:57: 0). **TERVALIDASI.**
- **D-3469** — Halaman Hamka: 3:86 831; 3:87 831–832; 3:88 832–833; 3:89 833–834; 3:90 834–835 — semua inferensi dari header "832 Tafsir Al-Azhar", "(Ayat 89-90) 833", "834 Tafsir Al-Azhar", "(Ayat 90-91) 835" — **DRAF**. **TERVALIDASI** (inferensi DRAF).
- **D-3470** — Mishbah **5/5, total blok distinct 13.723 karakter** (blok 86 5.121; blok 87–88 2.706; blok 89 1.577; blok 90 4.319). Blok gabungan: 87–88 (87 bersama 88); 86, 89, 90 berdiri sendiri. **TERVALIDASI.**
- **D-3471** — Mishbah 3:86 (5.121 kar): kepala blok ±149 kar rusak berat (OCR); kewajaran kerugian; *kayfa* = keheranan atas keberatan "mengapa Allah menyiksa"; hidayah dua makna (informasi vs kemampuan/mengantar; tanpa idiom = makna kedua); *ihdinā aṣ-ṣirāṭ*; Allah tidak memaksa — kebebasan manusia; pertanyaan pelajar (mengapa *wajāʾa* mudzakkar padahal *al-bayyināt* muʾannats) — jawaban al-Biqa'i: mudzakkar = kekuatan/ketegaran. **TERVALIDASI.**
- **D-3472** — Mishbah 3:87–88 gabungan (2.706 kar): kepala blok ±142 kar rusak berat (OCR); laknat menimpa seluruh totalitas; laknat malaikat & manusia — dua pendapat (manusia taat saja vs durhaka pun saling melaknat di akhirat, QS 29:25); kekal = waktu sangat lama dalam laknat/neraka; tidak ditangguhkan (atau tidak dilihat Allah & malaikat dengan pandangan kasih sayang); sanksi sama dengan QS 2:160–161. **TERVALIDASI.**
- **D-3473** — Mishbah 3:89 (1.577 kar): kepala blok ±85 kar rusak berat (OCR); pengecualian bagi yang tidak patuh/mencari agama selain Islam; merujuk uraian 3:85 (sanksi duniawi masih mungkin dielakkan dengan berpikir tenang); bertaubat + menyesal + bertekad + memperbaiki berkesinambungan → diampuni, dijauhkan dari kutukan, dilimpahi rahmat; *Ghafūr* bagi yang bertaubat & beramal saleh, *Raḥīm* bagi seluruh makhluk-Nya yang taat. **TERVALIDASI.**
- **D-3474** — Mishbah 3:90 (4.319 kar): kepala blok ±88 kar rusak berat (OCR); anjuran bergegas bertaubat; menambah kekufuran = kualitas/kuantitas/masa; taubat tidak diterima karena hanya di mulut/sementara (bukan karena dosanya); *wa-ulāʾika* bukan *fa-ulāʾika*; pendapat lain (baru menyesal saat nyawa hampir keluar / di hari Kemudian); *thumma* = terus-menerus bertambah; dua pendapat identitas (Yahudi vs Yahudi & Nasrani — "ayat ini turun menyangkut orang-orang Yahudi dan Nasrani", lihat D-3481). **TERVALIDASI.**
- **D-3475** — Folio Mishbah: 3:86 → 135–137; 3:87–88 → 137–138; 3:89 → 138–139; 3:90 → 139–141 (baris 7.525/7.638/7.698/7.737/7.835; kalibrasi 53,9 baris/folio). Semua inferensi — **DRAF**. Struktur blok: "AYAT 86" baris 7525; "AYAT 87-88" baris 7638 (tanpa tajuk AYAT 87/AYAT 88 tersendiri; tanpa sub-header "Kelompok III ayat 87-88" sesudah tajuk — frasa itu hanya running header baris 7610 di dalam blok 86); "AYAT 89" baris 7698 (tanpa sub-header "Kelompok III ayat 89"); "AYAT 90" baris 7737. Running header/footer "Kelompok III ayat N" di dalam blok sebelumnya (baris 7610, 7660, 7712, 7814) adalah header/footer berjalan halaman cetak, bukan batas blok. **TERVALIDASI** (inferensi DRAF).
- **D-3476** — Tahlili 5/5 (surahquran 1.668/726/475/1.016/2.128 kar, total 6.013; equran mentah 1.663/450/475/1.017/1.832 kar, total 5.437). **Pola equran menghilangkan matn Arab KEMBALI — dua kali rentang ini:** **3:87: 237 kar** (1 kutipan: QS 29:25 — hilang tanpa penanda) dan **3:90: 240 kar** (2 kutipan: QS 42:25 + QS 3:90 — diganti penanda "¦"); 3:86 hanya beda gaya transliterasi/kutip/spasi; 3:88 norm-equal; 3:89 norm-equal (selisih hanya spasi). Isi: 3:86 sabab 86–89 (Anshar murtad) + petunjuk hanya berpengaruh bila jiwa bersih; 3:87 kemurkaan Allah/malaikat/manusia + QS 29:25; 3:88 murka & siksa selamanya di Jahanam; 3:89 tobat betul-betul (tinggalkan kekafiran + sesal + amal saleh) → pintu tobat terbuka; tobat tanpa bukti amal tidak ada artinya; 3:90 Ahli Kitab kafir setelah percaya → tobat tidak diterima (berbeda dengan QS 42:25) + jiwa baik vs jiwa kotor + sesat tanpa harapan. **TERVALIDASI.**
- **D-3477** — Wajiz 5/5 (surahquran 809/313/219/518/436; qurano ringkas 809/314/221/518/436); ringkas = Wajiz verbatim 5/5 modulo spasi/kutip + artefak pemenggalan baris qurano ("Allah ," vs "Allah,"; "di dalamnya ." vs "di dalamnya."; "t idak" vs "tidak"). **F-334 (ringkas–Mishbah 8-gram): 0/5 setelah adjudikasi** (mentah 2/5 — kedua 8-gram bersama pada 3:86 adalah render ayat itu sendiri; preseden adjudikasi 3:41–45). **TERVALIDASI.**
- **D-3478** — Jalalayn 5/5 (411/126/147/240/299 kar, total 1.223). 3:90 memuat tafsir "kafir terhadap Isa setelah beriman kepada Musa, bertambah kekafiran terhadap Muhammad; tobat tidak diterima jika sekarat/mati dalam kekafiran"; ekor 3:89 adalah sabab 3:90 (Yahudi). Mokhtasar 5/5 (463/211/174/221/300 kar, total 1.369). **TERVALIDASI.**
- **D-3479** — "Terjemahan Shihab" = Muntakhab verbatim **5/5** (normalisasi kuat) — **D-1472 menjadi 124/124** (119+5). 3:86, 3:87, 3:88, 3:89, 3:90 selisih tepat satu karakter (`.` di akhir Muntakhab — artefak tepi yang sudah dikenal). **Tidak ada pola selisih baru.** **TERVALIDASI.**
- **D-3480** — E8: pencarian "malaikat"/"Jibril" (case-insensitive) pada Hamka 86–90 (malaikat 0, Jibril 0), Mishbah blok 86/87–88/89/90 (malaikat 5, Jibril 0), dan tahlili/Jalalayn/Mokhtasar 3:86–90 (malaikat 2 — tahlili 3:87 ×1, Jalalayn 3:87 ×1; Jibril 0). **Kelima kemunculan Mishbah ada di blok 87–88** (2 dalam kutipan teks ayat 87, 1 komentar "laknat para malaikat", 1 "Allah, malaikat dan manusia yang taat itu, melaknatnya", 1 "malaikat-malaikat" di ekor blok — semuanya mengutip/mengomentari isi 3:87) — **bukan ujaran malaikat 3:47 dan tidak menutupnya**. Ujaran malaikat 3:47 tetap tanpa tutup yang dapat diidentifikasi di 3:47–3:90. **TERBUKA.**
- **D-3481** — Asbabun nuzul: **tiga klaim baru — MASUK daftar DRAF** (§9.2 butir 5–6). (1) Asbab 3:86–89 — laki-laki Anshar murtad lalu menyesal (tahlili 3:86: Ibnu Jarir, an-Nasa'i, al-Hakim, Ibnu Hibban dari Ibnu Abbas; Hamka 3:89: an-Nasa'i, Ibnu Hibban, al-Hakim dari Ibnu Abbas; riwayat Mujahid tentang al-Harits = varian kisah yang sama, bukan sabab terpisah). (2) Asbab 3:86 — Ahlul Kitab Yahudi/Nasrani murtad (Hamka 3:86: Ibnu Jarir & Ibnu Abi Hatim via al-Aufi dari Ibnu Abbas). (3) Asbab 3:90 — orang-orang Yahudi (Jalalayn ekor 3:89: "Ayat berikut turun mengenai orang-orang Yahudi"; Mishbah 3:90: pendapat "ayat ini turun menyangkut orang-orang Yahudi dan Nasrani"). **Bukan asbab:** nama-nama murtad (Abu Amir ar-Rahib, al-Harits bin Suaid, + 12 orang — Hamka 3:88, dari Ikrimah); identifikasi *mukhāṭab* (tahlili 3:90; pendapat pertama Mishbah 3:90); kepala blok Mishbah yang rusak berat (tidak dapat dibaca andal). **TERVALIDASI** (klaim dari tafsir; DRAF).

### §7.4 — Validasi (D-3482–D-3492, 11 butir, koordinator)

- **D-3482** — Batas mushaf: **TIDAK ADA YANG BARU rentang ini** — halaman 61 BERLANJUT (dibuka 3:84); rukuk 50 BERLANJUT (dibuka 3:81); rubʿ 24 (hizb 6) BERLANJUT (dibuka 3:75); QC + AQC sepakat atas kelima ayat. **TERVALIDASI.**
- **D-3483** — Waqf Tanzil kumulatif s.d. 3:90 = 576 (ۖ192/ۗ147/ۚ200/ۙ6/ۘ4/ۛ4/۞23; delta rentang ۚ+1 — 3:86). Surah 3 saja s.d. 3:90 = 86 (ۖ31/ۗ30/ۚ21/۞4). Angka s.d. 3:85 (575) terkonfirmasi ulang persis oleh hitung ulang sesi ini. **TERVALIDASI.**
- **D-3484** — Waqf Bimas kumulatif tetap 647 tanda (s.d. 3:15 — tidak ada data baru). **TERVALIDASI.**
- **D-3485** — Bimas gagal ke-18 (403 ×2, shell Angular 4.999 byte); 2019/latin/catatan kaki/waqf 3:86–90 TIDAK TERSEDIA. Eskalasi live-browser re-read 3:16–90 — perlu browser task agen induk. Jangan isi kekosongan dari R33 di prototipe. **DRAF.**
- **D-3486** — Ujaran malaikat 3:47 TETAP TERBUKA (tidak ada tutup di 3:47–3:90; tidak ada ujaran malaikat baru pada rentang ini). Kata "malaikat" yang muncul (Mishbah blok 87–88 ×5, tahlili 3:87 ×1, Jalalayn 3:87 ×1) mengutip/mengomentari isi 3:87. **TERBUKA.**
- **D-3487** — D-1472 = 124/124 (119+5) — hanya artefak tepi `.` yang sudah dikenal; tidak ada pola selisih baru. **TERVALIDASI.**
- **D-3488** — D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞) — dihitung ulang sesi ini dengan metode kanonik (normalisasi waslah→alif DAHULU). **Ayat-identik BARU: 3:88 ≡ 2:162 dan 3:89 ≡ 24:5.** **TERVALIDASI.**
- **D-3489** — Paralel frasa baru rentang ini (26 frasa, D-3441): `kafarū baʿda īmānihim` 2/2; `baʿda īmānihim` 3/3; `wa-Allāhu lā yahdī al-qawma al-ẓālimīn` 6/6; `lā yahdī al-qawma al-ẓālimīn` 10/10; `al-qawma al-ẓālimīn` 19/19; `laʿnata Allāhi wa-al-malāʾikati` 2/2; `wa-al-malāʾikati wa-al-nāsi ajmaʿīn` 2/2; `al-malāʾikati wa-al-nāsi` 2/2; `wa-al-nāsi ajmaʿīn` 4/4; `khālidīna fīhā` 40/40; `khālidīna fīhā lā yukhaffafu` 2/2; `lā yukhaffafu ʿanhumu al-ʿadhāb` 2/2; `yukhaffafu ʿanhumu al-ʿadhāb` 3/3; `wa-lā hum yunẓarūn` 5/5; `lā hum yunẓarūn` 5/5; `illā alladhīna tābū` 5/5; `alladhīna tābū min baʿdi dhālika` 2/2; `tābū min baʿdi dhālika` 3/3; `min baʿdi dhālika` 12/12; `baʿdi dhālika` 23/23; `wa-aṣlaḥū fa-inna Allāha ghafūrun raḥīm` 2/2; `fa-inna Allāha ghafūrun raḥīm` 8/8; `Allāha ghafūrun raḥīm` 22/22; `ghafūrun raḥīm` 42/42; `thumma izdādū kufran` 2/2; `izdādū kufran` 2/2; `fī al-ākhirati` 24/24 dikonfirmasi ulang; `baʿda dhālika` 23/23 dikonfirmasi ulang. **TERVALIDASI.**
- **D-3490** — Ẓarf: **saksi 89 = *baʿda* 3:86:6 (DIKUNCI) dan saksi 90 = *baʿda* 3:90:4 (DIKUNCI)** (dossier §9.2 butir 3 — DIKUNCI koordinator 2026-12-01); *baʿdi* 3:89:5 BUKAN saksi; *kayfa* 3:86:1 fungsi; saksi bebas berikutnya **91**. **TERVALIDASI.**
- **D-3491** — Total akar lab TETAP 502 (492 T, 10 D) — 0 akar baru sesi ini (28/28 akar HIT pola eksak); diajukan untuk dikunci koordinator (dossier §9.2 butir 2). **TERVALIDASI.**
- **D-3492** — Asbab 3:86–89, 3:86, dan 3:90 MASUK DRAF (dossier §9.2 butir 5–6; tahlili + Hamka + Jalalayn + Mishbah; perlu verifikasi primer). **TERVALIDASI** (klaim dari tafsir; DRAF).

## §8 — Paralelisme

**D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞)** — dihitung ulang sesi ini dengan metode kanonik (normalisasi waslah→alif DAHULU). **Ayat-identik BARU: 3:88 ≡ 2:162 dan 3:89 ≡ 24:5** — kedua ayat rentang ini masing-masing ukuran grup 2 (3:86 dan 3:90 ukuran grup 1). Frasa unik rentang ini: **0/0** — tidak ada frasa yang hanya muncul sekali di Quran pada rentang ini; **frasa `thumma izdādū kufran` 2/2** (3:90 dan 4:137) — satu-satunya kemunculan di Juz 3 selain 3:90 sendiri.

### §8.1 — Paralel frasa baru (kata-murni, diverifikasi programatis)

| Frasa | Jumlah | Ayat |
|---|---|---|
| `kafarū baʿda īmānihim` | 2 | 3:86, 3:90 |
| `baʿda īmānihim` | 3 | 3:86, 3:90, 5:108 |
| `wa-Allāhu lā yahdī al-qawma al-ẓālimīn` | 6 | 2:258, 3:86, 9:19, 9:109, 61:7, 62:5 |
| `lā yahdī al-qawma al-ẓālimīn` | 10 | 3:86 + 9 |
| `al-qawma al-ẓālimīn` | 19 | 3:86 + 18 |
| `laʿnata Allāhi wa-al-malāʾikati` | 2 | 2:161, 3:87 |
| `wa-al-malāʾikati wa-al-nāsi ajmaʿīn` | 2 | 2:161, 3:87 |
| `al-malāʾikati wa-al-nāsi` | 2 | 2:161, 3:87 |
| `wa-al-nāsi ajmaʿīn` | 4 | 2:161, 3:87, 11:119, 32:13 |
| `khālidīna fīhā` | 40 | 3:88 + 39 |
| `khālidīna fīhā lā yukhaffafu` | 2 | 2:162, 3:88 |
| `lā yukhaffafu ʿanhumu al-ʿadhāb` | 2 | 2:162, 3:88 |
| `yukhaffafu ʿanhumu al-ʿadhāb` | 3 | 2:86, 2:162, 3:88 |
| `wa-lā hum yunẓarūn` | 5 | 2:162, 3:88, 16:85, 21:40, 32:29 |
| `lā hum yunẓarūn` | 5 | 2:162, 3:88, 16:85, 21:40, 32:29 |
| `illā alladhīna tābū` | 5 | 2:160, 3:89, 4:146, 5:34, 24:5 |
| `alladhīna tābū min baʿdi dhālika` | 2 | 3:89, 24:5 |
| `tābū min baʿdi dhālika` | 3 | 3:89, 16:119, 24:5 |
| `min baʿdi dhālika` | 12 | 3:89 + 11 |
| `baʿdi dhālika` | 23 | 3:89 + 22 |
| `wa-aṣlaḥū fa-inna Allāha ghafūrun raḥīm` | 2 | 3:89, 24:5 |
| `fa-inna Allāha ghafūrun raḥīm` | 8 | 3:89 + 7 |
| `Allāha ghafūrun raḥīm` | 22 | 3:89 + 21 |
| `ghafūrun raḥīm` | 42 | 3:89 + 41 |
| `thumma izdādū kufran` | 2 | 3:90, 4:137 |
| `izdādū kufran` | 2 | 3:90, 4:137 |
| `fī al-ākhirati` | 24 | 3:85 + 23 (dikonfirmasi ulang) |
| `baʿda dhālika` | 23 | 3:82 + 22 (dikonfirmasi ulang) |

### §8.2 — Catatan

- **Tautan terkuat: 3:88 identik dengan 2:162** (seluruh ayat — *khālidīna fīhā lā yukhaffafu ʿanhumu al-ʿadhābu wa-lā hum yunẓarūn* — sama kata-per-kata; pasangan ayat kembar lintas surah) **dan 3:89 identik dengan 24:5** (seluruh ayat — *illā alladhīna tābū min baʿdi dhālika wa-aṣlaḥū fa-inna Allāha ghafūrun raḥīm* — sama kata-per-kata). Kedua pasangan ini sudah termasuk dalam 98 grup D-1503 (grupnya sudah ada sejak awal — yang baru adalah identifikasi anggotanya dari rentang ini).
- **3:87 paralel dengan 2:161** pada tiga frasa (`laʿnata Allāhi wa-al-malāʾikati`, `wa-al-malāʾikati wa-al-nāsi ajmaʿīn`, `al-malāʾikati wa-al-nāsi` — ketiganya hanya muncul di kedua ayat itu; 2:161 adalah pasangan 3:87 tentang laknat Allah, malaikat, dan manusia).
- **3:86 paralel dengan 3:90** pada `kafarū baʿda īmānihim` (2/2 — kedua ayat rentang ini sendiri) dan dengan 5:108 pada `baʿda īmānihim` (3/3).
- **3:90 paralel dengan 4:137** pada `thumma izdādū kufran` (2/2).
- Frasa dengan jumlah besar (`khālidīna fīhā` 40/40, `ghafūrun raḥīm` 42/42, `al-qawma al-ẓālimīn` 19/19) dicatat karena terverifikasi kata-murni, bukan karena langka.

## §9 — Kumulatif dan putusan koordinator

### §9.1 — Tabel kumulatif

| Butir | S.d. 3:85 | Rentang ini | S.d. 3:90 |
|---|---|---|---|
| Token Surah 3 | 1.477 | 61 | **1.538** |
| Token Juz 3 | 2.522 | 61 | **2.583** |
| Total lab | 7.593 + 29 Fatihah | 61 | **7.654 + 29 Fatihah** |
| Akar lab | 502 (492 T, 10 D) | 0 baru | **502 (492 T, 10 D)** |
| Saksi ẓarf bebas berikutnya | 89 | 89, 90 diusulkan | **91 (bila dikunci)** |
| Halaman mushaf | 61 (dibuka 3:84) | berlanjut | **61** |
| Rukuk | 50 (dibuka 3:81) | berlanjut | **50** |
| Rubʿ | 24 (dibuka 3:75) | berlanjut | **24** |
| Waqf Tanzil (kumulatif mushaf) | 575 | +1 (ۚ+1) | **576** |
| Waqf Bimas | 647 (s.d. 3:15) | — | **647** |
| U+06E2 Surah 3 | 16 | +1 | **17** |
| U+06E5 Surah 3 | 15 | 0 | **15** |
| D-1472 ("Terjemahan Shihab" = Muntakhab) | 119/119 | 5/5 | **124/124** |
| D-1503 (paralel ayat) | 98/773 (strip-۞), 97/772 (keep-۞) | tidak berubah | **98/773, 97/772** |
| Nomor D berikutnya | D-3420 | D-3420–D-3492 | **D-3493** |

### §9.2 — Putusan koordinator (9 butir — DIKUNCI koordinator 2026-12-01)

1. **D-1472 = 124/124** — "Terjemahan Shihab" = Tafseer Muntakhab verbatim pada 3:86–90 (normalisasi kuat); selisih hanya artefak tepi `.` yang sudah dikenal; tidak ada pola selisih baru. **TERVALIDASI.**
2. **Total akar lab TETAP 502 (492 TERVALIDASI, 10 DRAF)** — 0 akar baru sesi ini; 28/28 akar rentang ini HIT pola eksak `| akar |` atas 559 berkas `.md` di hidden_files. **TERVALIDASI.**
3. **Saksi 89 = *baʿda* 3:86:6 (DIKUNCI) dan saksi 90 = *baʿda* 3:90:4 (DIKUNCI)** (T, berakar b-ʿ-d → berkonten; penomoran per-lokus; preseden: *baʿda* 2:120:19 saksi 10, 2:164:27 saksi 27, 3:80:10 saksi 87, 3:82:3 saksi 88). *baʿdi* 3:89:5 (N) bukan saksi. Saksi bebas berikutnya **91**. **DIKUNCI koordinator 2026-12-01.**
4. **Lokus *kayfa* 3:86:1 = fungsi** (INTG; preseden 2:28:1, 2:260:52, 3:6:6) — bukan saksi, bukan berkonten. **TERVALIDASI.**
5. **Asbab 3:86–89 dan asbab 3:86 MASUK DRAF** — (a) 3:86–89: laki-laki Anshar murtad lalu menyesal (tahlili 3:86: Ibnu Jarir, an-Nasa'i, al-Hakim, Ibnu Hibban dari Ibnu Abbas; Hamka 3:89: an-Nasa'i, Ibnu Hibban, al-Hakim dari Ibnu Abbas); (b) 3:86: Ahlul Kitab Yahudi/Nasrani murtad (Hamka 3:86: Ibnu Jarir & Ibnu Abi Hatim via al-Aufi dari Ibnu Abbas). Keduanya perlu verifikasi dari sumber asbab primer sebelum diputuskan. **DRAF.**
6. **Asbab 3:90 MASUK DRAF** — orang-orang Yahudi (Jalalayn ekor 3:89: "Ayat berikut turun mengenai orang-orang Yahudi"; Mishbah 3:90: pendapat "ayat ini turun menyangkut orang-orang Yahudi dan Nasrani"). Perlu verifikasi dari sumber asbab primer sebelum diputuskan. **DRAF.**
7. **Ujaran malaikat 3:47 (E8) TETAP TERBUKA s.d. 3:90** — tidak ada tutup yang dapat diidentifikasi di 3:47–3:90; lima kemunculan "malaikat" di Mishbah blok 87–88 dan dua di tahlili/Jalalayn 3:87 mengutip/mengomentari isi 3:87, bukan ujaran 3:47. **TERBUKA.**
8. **Bimas lubang ke-18 TERBUKA** — 403 ×2 + shell Angular 4.999 byte (sama persis dengan lubang ke-13 s.d. ke-17). 2019/latin/catatan kaki/waqf 3:86–90 tidak tersedia. **Eskalasi ke agen induk: live-browser re-read quran.kemenag.go.id/quran/3 untuk 3:16–90** (lubang ke-1 s.d. ke-18). Jangan isi kekosongan dari R33 di prototipe. **TERBUKA.**
9. **Ayat-identik BARU: 3:88 ≡ 2:162 dan 3:89 ≡ 24:5** — D-1503 TIDAK BERUBAH (98/773, 97/772); kedua pasangan sudah termasuk dalam 98 grup. **TERVALIDASI.**
