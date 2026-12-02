# Dossier Ali 'Imran — QS 3:106–110

**Rentang:** QS 3:106–110 (5 ayat). **Butir DRAF:** D-3722–D-3786 (65 butir, §7).
**Status dossier:** SELESAI, menunggu verifikasi koordinator 2026-12-01.
**Berkas kerja:** `analisis-teks-3-106-110.py` + `analisis-teks-3-106-110.json` / `-posisi.json` (teks), `fetch-3-106-110-qac.py` + `qac-3-106-110/` (72 halaman morfologi) + `parse-qac-3-106-110.py` / `morph-rows-3-106-110.json` (anotasi), `bayna-3-106-110.py` / `.json` (Bayna), `fetch-3-106-110.py` + `qc-3-106-110/` + `aqc-3-10{6..10}.json` + `qc-3-106-110.py` / `banding-3-106-110.py` / `.txt` (QC/AQC), `analisis-tafsir-3-106-110.py` / `.txt` + `hamka-3-106-110-segments.json` / `.txt` + `mishbah-3-106-110-segments.json` / `.txt` + `surahquran-3-106-110-parsed.json` (tafsir), `paralel-3-106-110.py` / `.txt`.

## Ringkasan eksekutif

- **Rentang: 3:106–110, 5 ayat.** Token: **72** (3:106 = 17; 3:107 = 10; 3:108 = 11; 3:109 = 11; 3:110 = 23). QAC = Quran.com API v4 (kata saja) = Bayna.co (tombol mentah) = Tanzil = 72, selisih 0. **Kumulatif Surah 3 s.d. 3:110 = 1.866 token; Juz 4 s.d. 3:110 = 289 token; total lab 7.982 token + 29 kata Fatihah**. Token spasi mentah 77 − 5 tanda mandiri = 72. 3:110 ayat terpanjang rentang ini (23 token, 237 kar); 3:107 ayat terpendek rentang ini (10 token, 87 kar). Tanda mandiri rentang ini 5 (ۚ×3, ۗ×2).
- **Teks Arab 5/5 byte-identik Tanzil** (SHA-256 per ayat dihitung programatis dari berkas Tanzil). Syaddah 21, dagger 8, waslah 19, maddah 0, U+06DF 1, U+0654 0, tatweel 0, U+06E2 0, U+06E5 0, U+06E6 0, U+06E7 0, U+06ED 0, U+06D5 0. **Tidak ada codepoint baru vs Surah 2.** **Tidak ada kemunculan baru U+06E2/U+06E5/U+06E6/U+06E7/U+0654 pada rentang ini** — kumulatif Surah 3 tetap (U+06E2 20; U+06E5 17; U+06E6 18; U+06E7 6; U+0654 19). Quran.com `text_uthmani` strict **0/5** (tatweel pada semua ayat), 5/5 setelah strip tatweel; seri Surah 3: 25/110. AlQuranCloud `quran-uthmani` 2/5 (3:107, 3:109). Bayna.co **200**; tombol mentah 17/10/11/11/23 = QAC 5/5 (tanpa pemecahan senyawa *yā-* pada rentang ini).
- **Akar baru: SATU (dh-w-q). Total akar lab NAIK 511 → 512 (502 TERVALIDASI, 10 DRAF).** Rentang: 34 akar berkonten berbeda, 37 lema (2 akar berlema >1: ʾ-m-n 3, ʾ-m-r 2); lokus DRAF 7 (ʾ-l-h ×6, n-w-s ×1). Komposisi: **52 berkonten (45 T + 7 D) + 20 fungsi + 0 nama diri = 72**. Verifikasi keberadaan: **33/34 akar HIT** pola eksak `| akar |` atas 576 berkas `.md` di `hidden_files`; 1 akar 0-hit (dh-w-q) diverifikasi jalur 2/3 (pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat §4.7).
- **Ẓarf: DUA saksi baru DIKUNCI koordinator 2026-12-01 — saksi 92 = *yawma* 3:106:1 (T) dan saksi 93 = *baʿda* 3:106:11 (T).** Penomoran per-lokus mengikuti preseden kata itu sendiri (*yawma* 2:113:26 = saksi 6/8, 2:174:23 = saksi 32, 3:77:21 = saksi 86; *baʿda* 2:120:19 = saksi 10, 2:164:27 = saksi 27, 3:80:10 = saksi 87, 3:82:3 = saksi 88, 3:86:6 = saksi 89, 3:90:4 = saksi 90) dan prinsip §11 B2. Saksi bebas berikutnya **94**. Tidak ada lokus LOC pada rentang ini; tidak ada lokus *idh*.
- **Batas mushaf baru: DUA — halaman 64 dibuka 3:109; rukuk 53 dibuka 3:110.** Rubʿ 25, juz 4 berlanjut (QC + AQC + Tanzil sepakat). Waqf kumulatif Tanzil s.d. 3:110 = 595 (ۖ193/ۗ156/ۚ208/ۙ6/ۘ4/ۛ4/۞24; delta ۗ+2, ۚ+3).
- **Lubang Bimas berlanjut (kedua puluh dua kalinya):** API 403 (34 byte), shell Angular 4.999 byte (ukuran sama persis dengan lubang ke-13 s.d. ke-21). Terjemahan 2019, latin, catatan kaki, waqf 3:106–110 TIDAK TERSEDIA (kosong, bukan DRAF-dari-payload). Catatan kaki terakhir terverifikasi tetap no. 86 (3:13). Lubang kini 95 ayat (3:16–110).
- **Tafsir SEIMBANG — Mishbah 5/5 penuh.** Hamka 5/5 (total segmen 22.381 kar; komentar proper ≈ 20.330 kar — minus header 155 kar + ekor kutipan 491 kar + blok cetakan ayat 110–112 dan derau OCR 1.405 kar di segmen 109; segmen 3:110 terpanjang rentang ini, 14.449 kar), **Mishbah 5/5** (AYAT 106 2.523 kar; AYAT 107 5.311 kar termasuk duplikasi 661 kar ekor blok 106 + header AYAT 107 berulang; AYAT 108-109 gabungan 4.449 kar; AYAT 110 6.663 kar — ekornya membahas *yusāriʿūna fī l-khayrāt* 3:114), tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5. **Pola equran menghilangkan matn Arab — SATU kali rentang ini** (3:110: 182 huruf Arab hilang di equran — kutipan QS 49:15 + "al-Ḥujurāt"; tahlili yang dikutip adalah versi surahquran). **Pola ringkas–Mishbah (F-334): 2 8-gram bersama pada 3:108** — satu frasa generik 9 kata ("keharusan mati dalam keadaan Islam, pentingnya persatuan dan kesatuan") — temuan baru, lihat §5.4; status F-334 TIDAK diubah sepihak. **Ringkas = Wajiz verbatim 5/5** (hanya artefak kutip/spasi). **D-1472 kini 144/144 strong** (139+5 — normalizer diperluas: kupas "!" di ujung; 3:106 kini strong lewat "!" + `"`).
- **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi** di 3:47–3:110 (TERBUKA) — "malaikat" (case-insensitive) = 3 di rentang ini (Mishbah blok 108-109, tentang Jibril sebagai pembawa/pembaca wahyu pada *natlūhā*, bukan ujaran malaikat 3:47); "Jibril" (case-insensitive) = 2 (blok yang sama). Hamka, tahlili, Jalalayn, Mokhtasar: 0/0.
- **Asbab baru — DUA klaim, MASUK DRAF** (§9.2 butir 6): **3:106** (Abduh via Mishbah: kufur = bercerai-berai, "melihat sebab turunnya ayat") dan **3:107** (Mishbah: ayat-ayat ini turun dalam konteks kecaman kepada sekelompok Ahl al-Kitab pemecah-belah) — keluarga peristiwa yang sama dengan klaim Bu'ats 3:99/3:100/3:103 yang sudah DRAF, bukan peristiwa baru.
- **Paralelisme: D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Tidak ada ayat-identik baru (kelima ayat grup ukuran 1). Tautan terkuat: 3:108 ≡ 2:252/45:6 (`til'ka āyātu l-lahi natlūhā ʿalayka bil-ḥaqi` 3/3); 3:106 ≡ 6:30/8:35/46:34 (`fadhūqū l-ʿadhāba bimā kuntum takfurūna` 4/4 — 5 kata; `fadhūqū l-ʿadhāba` 5/5); 3:109 ≡ 2:210/8:44/22:76/35:4/57:5 (`wa-ilā l-lahi tur'jaʿu l-umūru` 6/6); 3:110 ≡ 3:104/3:114 (`ʿani l-munkari` 8/8). Frasa unik (1/1) rentang ini: **78** — 2-kata 34 + 3-kata 44 (3:106 = 22, 3:107 = 11, 3:108 = 4, 3:109 = 3, 3:110 = 38).
- **65 butir DRAF baru D-3722–D-3786** (§7 sekuensial).

## §1 — Metadata

| Butir | Isi |
|---|---|
| Rentang | QS 3:106–110 (5 ayat) |
| Juz | Juz 4 (dibuka 3:93; s.d. 3:110 = 289 token) |
| Token | 72 (17/10/11/11/23) |
| Kumulatif Surah 3 | 1.866 (1.794 s.d. 3:105 + 72) |
| Kumulatif Juz 4 | 289 (217 s.d. 3:105 + 72) |
| Total lab | 7.982 token + 29 kata Fatihah (7.910 + 72) |
| Akar lab | **512 (502 TERVALIDASI, 10 DRAF)** — NAIK dari 511 (1 akar baru) |
| Akar rentang | 34 berbeda, 37 lema (32 TERVALIDASI + 2 DRAF) |
| Lokus DRAF | 7 (ʾ-l-h ×6, n-w-s ×1) |
| Nama diri | 0 |
| Saksi ẓarf baru | **2 — saksi 92 *yawma* 3:106:1, saksi 93 *baʿda* 3:106:11 (DIKUNCI); saksi bebas berikutnya 94** |
| Halaman mushaf | **64 (BARU, dibuka 3:109)** |
| Rukuk | **53 (BARU, dibuka 3:110)** |
| Rubʿ / hizb | 25 (hizb 7; dibuka 3:93; tidak ada batas baru) |
| Catatan kaki terakhir terverifikasi | no. 86 (3:13) |
| Bimas | GAGAL ke-22 (403 + shell Angular 4.999 byte) — 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Tafsir | Hamka 5/5, **Mishbah 5/5 SEIMBANG** (AYAT 108-109 gabungan; AYAT 110 berlanjut ke 3:114), tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5 |
| F-334 | 2 8-gram bersama pada 3:108 (frasa generik — temuan baru, status TIDAK diubah sepihak); ringkas = Wajiz verbatim 5/5 |
| D-1472 | **144/144 strong** (139+5; normalizer diperluas 2026-12-01) |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah); tidak ada ayat-identik baru |
| Nomor D berikutnya | D-3787 |

## §2 — Standar edisi

Sama seperti dossier 3:101–105 dan seluruh seri Ali 'Imran (standar-korpus.md): teks Arab dari berkas Tanzil Uthmani v1.1 yang diunduh (SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — terverifikasi cocok sesi ini); morfologi QAC Leeds `wordmorphology.jsp` disilang Quran.com API v4 dan Bayna.co; terjemahan Kemenag 2019 dari bacaan langsung Bimas (GAGAL — lubang ke-22, lihat §3.4); Inggris Saheeh International (Quran.com resource 20); transliterasi SKB 1987; tafsir Hamka/Quraish Shihab/Kemenag diringkas kata-kata sendiri; **uraian kosong TIDAK BOLEH diisi dari tafsir lain**; qiraat selain Hafs seluruhnya DRAF; rasm Utsmani lapis utama, imla'i belum diputuskan; klasifikasi ẓarf per lokus dari halaman morfologi QAC; definisi token = token QAC; tanda waqf mandiri bukan token (D-62); **semua nomor lokus memakai penomoran kata QAC, BUKAN penomoran spasi-mentah**. Putusan validasi 2026-12-01 (standar-korpus.md §11) dipatuhi: A1 ʾ-l-h TAHAN DRAF (6 lokus pada rentang ini tetap DRAF, tidak diputus); A2 n-w-s TAHAN DRAF (1 lokus 3:110:5 tetap DRAF — Bayna memberi `data-r='ʾ-n-s'` di lokus itu, lihat §4.10); A11 cakupan ṣ-l-w (DRAF hanya lema *aṣ-ṣalāh* — tidak ada lokus ṣ-l-w pada rentang ini, tidak terpicu); B1 D-48 tetap KONFLIK; B2 tolak konsolidasi saksi ʿinda (diterapkan sebagai prinsip per-lokus — *yawma* 3:106:1 dan *baʿda* 3:106:11 masing-masing mendapat nomor baru (DIKUNCI koordinator 2026-12-01), bukan lokus saksi lama; lihat §4.9); B3 terima n-d-y untuk 2:171:12 (tidak ada lokus *nidāʾ* pada rentang ini); B4 *kullamā* TAHAN DRAF untuk 2:87:17/2:100:1 (tidak ada lokus *kullamā* pada rentang ini); B5 D-1509 TAHAN DRAF (tidak ada lokus *idh* pada rentang ini); C semua asbab TAHAN DRAF sampai verifikasi primer (dua klaim baru 3:106/3:107 masuk DRAF, tidak diputus); F4 penilaian koordinator Juz 3 diterima, klausul f-ʾ-y MOOT (tidak ada lokus f-ʾ-y pada rentang ini); F5 F-334 DITERIMA sebagai temuan lab (ringkas = Wajiz verbatim 5/5 rentang ini — dengan temuan 2 8-gram bersama pada 3:108 yang dicatat sebagai temuan baru dengan nomor D sendiri, lihat §5.4); E8 ujaran malaikat 3:47 tetap TERBUKA. **Muqaddimah Juz 4 (10.644 kar) sudah tercatat di dossier 3:91–95** (standar-korpus.md §11, catatan koordinator — cetakan Al-Azhar memulai Juz 4 pada 3:92, mushaf standar pada 3:93) — **dirujuk ulang di sini (§5.1.2), jangan hitung ganda**. **Perubahan metode yang berlaku mulai rentang ini** (diputuskan koordinator 2026-12-01): strong-normalizer D-1472 DIPERLUAS dua kali (kupas "?" dan ’/' di ujung, dossier 3:96–100; lalu kupas "!" di ujung, dossier 3:101–105) — dipakai di sini (§5.6); pemeriksaan E8 memakai pencarian case-insensitive ("malaikat" DAN "Malaikat" — dipakai di sini, §5.7). **Makna lema-lemma dari 7 akar baru 3:101–105 (ʿ-ṣ-m, ḥ-b-l, ṣ-b-ḥ, sh-f-w, ḥ-f-r, n-q-dh, n-k-r) belum diputus** — satu di antaranya muncul lagi di rentang ini (*l-munkari* 3:110:10, n-k-r) dan maknanya TIDAK dinaikkan tanpa putusan (lihat §4.10).

## §3 — Teks dan terjemahan

### §3.1 — Teks Arab (Tanzil, verbatim) dan hitungan token

Berkas Tanzil `hidden_files/tanzil/quran-uthmani-txt2.txt` terverifikasi SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (cocok) sebelum ekstraksi. Teks di bawah ini diekstrak programatis dari berkas itu, bukan disalin dari web.

**3:106** — يَوْمَ تَبْيَضُّ وُجُوهٌ وَتَسْوَدُّ وُجُوهٌ ۚ فَأَمَّا ٱلَّذِينَ ٱسْوَدَّتْ وُجُوهُهُمْ أَكَفَرْتُم بَعْدَ إِيمَٰنِكُمْ فَذُوقُوا۟ ٱلْعَذَابَ بِمَا كُنتُمْ تَكْفُرُونَ

**3:107** — وَأَمَّا ٱلَّذِينَ ٱبْيَضَّتْ وُجُوهُهُمْ فَفِى رَحْمَةِ ٱللَّهِ هُمْ فِيهَا خَٰلِدُونَ

**3:108** — تِلْكَ ءَايَٰتُ ٱللَّهِ نَتْلُوهَا عَلَيْكَ بِٱلْحَقِّ ۗ وَمَا ٱللَّهُ يُرِيدُ ظُلْمًا لِّلْعَٰلَمِينَ

**3:109** — وَلِلَّهِ مَا فِى ٱلسَّمَٰوَٰتِ وَمَا فِى ٱلْأَرْضِ ۚ وَإِلَى ٱللَّهِ تُرْجَعُ ٱلْأُمُورُ

**3:110** — كُنتُمْ خَيْرَ أُمَّةٍ أُخْرِجَتْ لِلنَّاسِ تَأْمُرُونَ بِٱلْمَعْرُوفِ وَتَنْهَوْنَ عَنِ ٱلْمُنكَرِ وَتُؤْمِنُونَ بِٱللَّهِ ۗ وَلَوْ ءَامَنَ أَهْلُ ٱلْكِتَٰبِ لَكَانَ خَيْرًا لَّهُم ۚ مِّنْهُمُ ٱلْمُؤْمِنُونَ وَأَكْثَرُهُمُ ٱلْفَٰسِقُونَ

| Ayat | Token | Karakter | Byte | SHA-256 |
|---|---|---|---|---|
| 3:106 | 17 | 168 | 319 | `48faa52db2eac09dc4c522b3126c2dcabae7759da2e303210c53eba367e81d5d` |
| 3:107 | 10 | 87 | 165 | `9d73fd00a4f71e3970a5bdcfaa83a4e3c274432e5a2c08453c390170fdd6507f` |
| 3:108 | 11 | 102 | 193 | `dcd518455ee50aceb59aac6330c7a2513da58211d08957d6dd310dfaf5bf88f6` |
| 3:109 | 11 | 89 | 167 | `1b0ae500e93bb96885fbf9dfeae0f71364c569a2556a49828caced5181ada9d1` |
| 3:110 | 23 | 237 | 450 | `e3c813fa2b3718cf16b92d4d2b9a097fa33210ca20664864e1e639ba38d7f6f5` |

**Total rentang: 72 token** (17 + 10 + 11 + 11 + 23). **Kumulatif Surah 3 s.d. 3:110 = 1.866 token** (1.794 s.d. 3:105 + 72). **Kumulatif Juz 4 s.d. 3:110 = 289 token** (217 s.d. 3:105 + 72). **Total lab = 7.982 token + 29 kata Fatihah** (7.910 + 72). 3:110 ayat terpanjang rentang ini (23 token, 237 kar); 3:107 ayat terpendek rentang ini (10 token, 87 kar). Tanda mandiri rentang ini: 3:106 ۚ×1 (sesudah kata QAC #5), 3:108 ۗ×1 (sesudah kata QAC #6), 3:109 ۚ×1 (sesudah kata QAC #7), 3:110 ۗ×1 (sesudah kata QAC #12) dan ۚ×1 (sesudah kata QAC #19) — total 5 tanda mandiri (3:107 tanpa tanda mandiri).

| Ayat | QAC | Token spasi mentah Tanzil | Tanda mandiri (bukan token) | Selisih QAC vs naif |
|---|---|---|---|---|
| 3:106 | 17 | 18 | 1 (ۚ×1) | 0 |
| 3:107 | 10 | 10 | 0 | 0 |
| 3:108 | 11 | 12 | 1 (ۗ×1) | 0 |
| 3:109 | 11 | 12 | 1 (ۚ×1) | 0 |
| 3:110 | 23 | 25 | 2 (ۗ×1, ۚ×1) | 0 |
| **Total** | **72** | **77** | **5** | **0** |

Selisih token spasi mentah (77) vs QAC (72) = 5, sepenuhnya dijelaskan 5 tanda mandiri. QAC = kata berjenis `word` pada array `words` Quran.com API v4 (17/10/11/11/23 — kata berjenis `end` di akhir tiap ayat dikeluarkan, konvensi yang sama seperti rentang sebelumnya); Bayna.co (tombol 17/10/11/11/23 = QAC 5/5 — lihat §3.8; tidak ada pemecahan senyawa *yā-* pada rentang ini). Hitung naif atas seluruh Surah 3 s.d. 3:110: 1.975 token spasi − 105 tanda mandiri − 4 kata basmalah 3:1 (D-2086) = **1.866** — cocok dengan kumulatif (dihitung ulang sesi ini dari berkas Tanzil).

### §3.2 — Syaddah, tatweel, dan codepoint khusus (Tanzil)

**Syaddah 21; dagger-alif 8; waslah 19; maddah 0; sukun bundar U+06DF 1; hamzah-di-atas U+0654 0; tatweel 0; U+06E2 0; U+06E5 0; U+06E6 0; U+06E7 0; U+06ED 0; tanwin fathatan 2, dammatan 2, kasratan 1; sukun U+0652 47.** Per ayat (nomor kata = penomoran QAC — diverifikasi programatis dari berkas Tanzil, `analisis-teks-3-106-110-posisi.json`):

- **3:106** — syaddah 5 (kata QAC #2 `tabyaḍḍu`, #4 `wataswaddu`, #6 `fa-ammā`, #7 `alladhīna`, #8 `is'waddat`), dagger 1 (kata #12 `īmānikum`), waslah 3 (kata #7, #8, #14), sukun 12 (kata #1 `yawma`, #2, #4, #8 ×2, #9 `wujūhuhum`, #10 `akafartum`, #11 `baʿda`, #12, #14 `l-ʿadhāba`, #16 `kuntum`, #17 `takfurūna`), **U+06DF 1 (kata #13 `fadhūqū`)**, dammatan 2 (kata #3 `wujūhun`, #5 `wujūhun`).
- **3:107** — syaddah 4 (kata #1 `wa-ammā`, #2 `alladhīna`, #3 `ib'yaḍḍat`, #7 `l-lahi`), dagger 1 (kata #10 `khālidūna`), waslah 3 (kata #2, #3, #7), sukun 5 (kata #3 ×2, #4 `wujūhuhum`, #6 `raḥmati`, #8 `hum`).
- **3:108** — syaddah 4 (kata #3 `l-lahi`, #6 `bil-ḥaqi`, #8 `l-lahu`, #11 `lil'ʿālamīna`), dagger 2 (kata #2 `āyātu`, #11), waslah 3 (kata #3, #6, #8), sukun 6 (kata #1 `til'ka`, #4 `natlūhā`, #5 `ʿalayka`, #6, #10 `ẓul'man`, #11), fathatan 1 (kata #10).
- **3:109** — syaddah 3 (kata #1 `walillahi`, #4 `l-samāwāti`, #9 `l-lahi`), dagger 2 (kata #4 ×2), waslah 4 (kata #4, #7 `l-arḍi`, #9, #11 `l-umūru`), sukun 4 (kata #7 ×2, #10 `tur'jaʿu`, #11).
- **3:110** — syaddah 5 (kata #3 `ummatin`, #5 `lilnnāsi`, #12 `bil-lahi`, #19 `lahum`, #20 `min'humu`), dagger 2 (kata #16 `l-kitābi`, #23 `l-fāsiqūna`), waslah 6 (kata #7 `bil-maʿrūfi`, #10 `l-munkari`, #12, #16, #21 `l-mu'minūna`, #23), maddah 0, sukun 20 (kata #1 `kuntum`, #2 `khayra`, #4 `ukh'rijat` ×2, #6 `tamurūna`, #7 ×2, #8 `watanhawna` ×2, #10, #11 `watu'minūna`, #13 `walaw`, #15 `ahlu`, #16, #18 `khayran`, #20, #21 ×2, #22 `wa-aktharuhumu`, #23), fathatan 1 (kata #18), kasratan 1 (kata #3).

**Tidak ada codepoint baru vs Surah 2** (himpunan codepoint rentang ini ⊆ himpunan Surah 2 — diverifikasi programatis atas seluruh 6.236 baris Tanzil). U+06D5 di teks Tanzil rentang ini = 0; **U+06D5 = 0 di seluruh berkas Tanzil** (dihitung ulang sesi ini). **U+06E2 = 0, U+06E5 = 0, U+06E6 = 0, U+06E7 = 0, U+0654 = 0, U+06ED = 0 di Tanzil rentang ini; kumulatif Surah 3 s.d. 3:110 TIDAK BERUBAH: U+06E2 tetap 20; U+06E5 tetap 17; U+06E6 tetap 18; U+06E7 tetap 6; U+0654 tetap 19; U+06ED tetap 1** (dari rentang sebelumnya). **Tatweel 0 di Tanzil rentang ini** (bandingkan §3.8: Quran.com menambah tatweel di atasnya).

### §3.3 — Transliterasi Latin Bimas — TIDAK TERSEDIA

Medan `latin` API Bimas untuk 3:106–110 **tidak dapat diperoleh sesi ini**: live re-fetch GAGAL (D-3731) dan tidak ada payload tersimpan untuk ayat-ayat ini. **Tidak ada latin yang dikutip di berkas ini.** Jangan isi dari Quran.com atau dari ingatan. Perlu pembacaan langsung ulang (live browser) seperti D-2106.

### §3.4 — Terjemahan Kemenag Edisi Penyempurnaan 2019 — TIDAK TERSEDIA

Medan `translation` API Bimas untuk 3:106–110 **tidak dapat diperoleh sesi ini** (alasan yang sama, D-3731). **Tidak ada terjemahan 2019 yang dikutip di berkas ini — baik verbatim maupun parafrasa.** Perbandingan redaksi §3.7 di bawah ini hanya memuat R33 dan pra-2019; kolom 2019 dikosongkan dengan sengaja dan ditandai TIDAK TERSEDIA. Perlu pembacaan langsung ulang (live browser).

### §3.5 — Catatan kaki Bimas — TIDAK DIKETAHUI

Apakah ada catatan kaki Kemenag di 3:106–110 **tidak diketahui sesi ini** (Bimas tidak terbaca; tidak ada payload). **Jangan tulis "tidak ada catatan kaki"** — itu klaim yang belum terverifikasi. Nomor catatan kaki terakhir yang terverifikasi tetap **no. 86 (3:13)**.

### §3.6 — Terjemahan Inggris — Saheeh International (Quran.com API v4, resource 20)

#### QS 3:106

On the Day [some] faces will turn white and [some] faces will turn black. As for those whose faces turn black, [to them it will be said], "Did you disbelieve [i.e., reject faith] after your belief? Then taste the punishment for what you used to reject."

#### QS 3:107

But as for those whose faces turn white, [they will be] within the mercy of Allāh. They will abide therein eternally.

#### QS 3:108

These are the verses of Allāh. We recite them to you, [O Muḥammad], in truth; and Allāh wants no injustice to the worlds [i.e., His creatures].

#### QS 3:109

To Allāh belongs whatever is in the heavens and whatever is on the earth. And to Allāh will [all] matters be returned.

#### QS 3:110

You are the best nation produced [as an example] for mankind. You enjoin what is right and forbid what is wrong and believe in Allāh. If only the People of the Scripture had believed, it would have been better for them. Among them are believers, but most of them are defiantly disobedient.

`<sup>` pada Saheeh: **0 di kelima ayat**. U+00AD (soft hyphen) = 0 pada kelima Saheeh (diperiksa atas payload JSON mentah). Hitung petik ganda `"` Saheeh: **3:106 = 2, 3:107 = 0, 3:108 = 0, 3:109 = 0, 3:110 = 0**. **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi** di 3:47–3:110 (TERBUKA) — tiga sebutan "malaikat" pada rentang ini (Mishbah blok 108-109) menyangkut Jibril sebagai pembawa/pembaca wahyu pada *natlūhā* 3:108, bukan ujaran malaikat 3:47 (lihat §5.7). **Tim tafsir yang memutus** status ujaran 3:47.

### §3.7 — Perbandingan redaksi: 2019 (TIDAK TERSEDIA) vs Quran.com resource 33 vs pra-2019

Resource 33 (R33) adalah redaksi ketiga, bukan saksi 2019. Teks R33 diambil verbatim dari payload API Quran.com v4; pra-2019 dari AlQuranCloud edisi `id.indonesian`. **Kolom 2019 dikosongkan dengan sengaja (TIDAK TERSEDIA — D-3731).**

- **3:106** — 2019: TIDAK TERSEDIA. / R33: 'pada hari itu ada wajah yang putih berseri, dan ada pula wajah yang hitam muram. Adapun orang-orang yang berwajah hitam muram (kepada mereka dikatakan), "Mengapa kamu kafir setelah beriman? Karena itu rasakanlah azab akibat kekafiranmu itu."' / pra-2019: 'pada hari yang di waktu itu ada muka yang putih berseri, dan ada pula muka yang hitam muram. Adapun orang-orang yang hitam muram mukanya (kepada mereka dikatakan): "Kenapa kamu kafir sesudah kamu beriman? Karena itu rasakanlah azab disebabkan kekafiranmu itu".'
- **3:107** — 2019: TIDAK TERSEDIA. / R33: 'Dan adapun orang-orang yang berwajah putih berseri, mereka berada dalam rahmat Allah (surga); mereka kekal di dalamnya.' / pra-2019: 'Adapun orang-orang yang putih berseri mukanya, maka mereka berada dalam rahmat Allah (surga); mereka kekal di dalamnya.'
- **3:108** — 2019: TIDAK TERSEDIA. / R33: 'Itulah ayat-ayat Allah yang Kami bacakan kepada kamu dengan benar, dan Allah tidaklah berkehendak menzalimi (siapa pun) di seluruh alam.' / pra-2019: 'Itulah ayat-ayat Allah. Kami bacakan ayat-ayat itu kepadamu dengan benar; dan tiadalah Allah berkehendak untuk menganiaya hamba-hamba-Nya.'
- **3:109** — 2019: TIDAK TERSEDIA. / R33: 'Dan milik Allahlah apa yang ada di langit dan apa yang ada di bumi, dan hanya kepada Allah segala urusan dikembalikan.' / pra-2019: 'Kepunyaan Allah-lah segala yang ada di langit dan di bumi; dan kepada Allahlah dikembalikan segala urusan.'
- **3:110** — 2019: TIDAK TERSEDIA. / R33: 'Kamu (umat Islam) adalah umat terbaik yang dilahirkan untuk manusia, (karena kamu) menyuruh (berbuat) yang makruf, dan mencegah dari yang mungkar, dan beriman kepada Allah. Sekiranya Ahli Kitab beriman, tentulah itu lebih baik bagi mereka. Di antara mereka ada yang beriman, namun kebanyakan mereka adalah orang-orang fasik.' / pra-2019: 'Kamu adalah umat yang terbaik yang dilahirkan untuk manusia, menyuruh kepada yang ma'ruf, dan mencegah dari yang munkar, dan beriman kepada Allah. Sekiranya Ahli Kitab beriman, tentulah itu lebih baik bagi mereka, di antara mereka ada yang beriman, dan kebanyakan mereka adalah orang-orang yang fasik.'

Penanda catatan kaki inline R33: **0 di kelima ayat**. U+00AD = 0 di semua teks R33 rentang ini (diperiksa dari JSON mentah — tidak perlu pembersihan). Hitung petik ganda `"` R33: **3:106 = 2, 3:107 = 0, 3:108 = 0, 3:109 = 0, 3:110 = 0**; pra-2019: **3:106 = 2, 3:107 = 0, 3:108 = 0, 3:109 = 0, 3:110 = 0**. Catatan redaksi lain: pra-2019 3:106 memakai "pada hari yang di waktu itu" + "muka" + "Kenapa" + "sesudah" + "disebabkan" (R33: "pada hari itu" + "wajah" + "Mengapa" + "setelah" + "akibat"); pra-2019 3:107 memakai "Adapun" tanpa "Dan" + "putih berseri mukanya" (R33: "Dan adapun" + "berwajah putih berseri"); pra-2019 3:108 memakai "Kami bacakan ayat-ayat itu" + "tiadalah Allah berkehendak untuk menganiaya hamba-hamba-Nya" (R33: "yang Kami bacakan kepada kamu" + "Allah tidaklah berkehendak menzalimi (siapa pun) di seluruh alam"); pra-2019 3:109 memakai "Kepunyaan Allah-lah" + "kepada Allahlah" (R33: "Dan milik Allahlah" + "dan hanya kepada Allah"); pra-2019 3:110 memakai "Kamu adalah umat yang terbaik" + "menyuruh kepada yang ma'ruf" + "di antara mereka ada yang beriman, dan kebanyakan mereka" (R33: "Kamu (umat Islam) adalah umat terbaik" + "menyuruh (berbuat) yang makruf" + "Di antara mereka ada yang beriman, namun kebanyakan mereka").

### §3.8 — Quran.com `text_uthmani` vs Tanzil; AlQuranCloud vs Tanzil; batas mushaf

**Quran.com `text_uthmani`: 0/5 identik strict** — kelima ayat berbeda hanya oleh tatweel. Beda tatweel QC (posisi kata QAC): 3:106 kata #12 `īmānikum` ×1; 3:107 kata #10 `khālidūna` ×1; 3:108 kata #2 `āyātu` ×1, kata #11 `lil'ʿālamīna` ×1; 3:109 kata #4 `l-samāwāti` ×1; 3:110 kata #16 `l-kitābi` ×1, kata #23 `l-fāsiqūna` ×1. Total sisipan tatweel QC di atas Tanzil = **7 sisipan pada 7 kata**. **5/5 identik setelah strip tatweel.** Seri identik Surah 3 s.d. 3:110: **25/110** strict (25/105 + 0/5). Waqf Quran.com = Tanzil 5/5 (3:106 ۚ×1; 3:108 ۗ×1; 3:109 ۚ×1; 3:110 ۗ×1, ۚ×1).

**AlQuranCloud edisi `quran-uthmani` eksplisit (saksi sekunder, D-138): 2/5 identik** (3:107, 3:109). Beda pada 3:106, 3:108, 3:110: **tambahan mīm kecil U+06ED ×4 di atas Tanzil, semuanya sesudah tanwin** — 3:106 kata #3 `wujūhun` (AQC `وُجُوهٌۭ`) dan kata #5 `wujūhun` (AQC `وُجُوهٌۭ`) — keduanya sesudah dammatan; 3:108 kata #10 `ẓul'man` (AQC `ظُلْمًۭا`) sesudah fathatan; 3:110 kata #18 `khayran` (AQC `خَيْرًۭا`) sesudah fathatan — pola yang sama dengan D-3497 (3:103–105: U+06ED ×5 sesudah tanwin); **tidak ada tambahan U+06E2 pada rentang ini** (berbeda dengan 3:101–105 yang punya U+06E2 ×3). Total AQC rentang ini: U+06ED ×4 tambahan, U+06E2 ×0, dan 0 substitusi. Waqf AQC = Tanzil 5/5. Perbedaan-perbedaan ini sistematis (edisi), bukan alasan mengubah saksi utama (Tanzil); dicatat sebagai perbedaan edisi.

**Bayna.co — 200** (`bayna.co/en/koran/3/`, halaman utama surah). Jumlah tombol kata mentah `class="w"` per ayat: 17/10/11/11/23 — **sama persis dengan QAC, tanpa gabung apa pun** (tidak ada pemecahan senyawa *yā-* pada rentang ini); tombol = QAC **5/5 (17/10/11/11/23)**. Meta per ayat "17/10/11/11/23 words" = hitungan tombol mentah. Teks Arab cocok dengan Tanzil 5/5 (ortografi sederhana); waqf = Tanzil 5/5 (3:106 ۚ×1; 3:108 ۗ×1; 3:109 ۚ×1; 3:110 ۗ×1, ۚ×1). **Satu mismatch `data-r` Bayna vs QAC** (lihat §4.10): 3:110:5 *lilnnāsi* — Bayna `data-r='أنس'` (ʾ-n-s) vs QAC n-w-s.

**Batas mushaf (tiga saksi: QC + AQC + Tanzil): DUA BATAS BARU rentang ini.**

- **Halaman 64 (BARU, dibuka 3:109).** QC `page_number` + AQC `page` sepakat: **63 untuk 3:106–3:108; 64 untuk 3:109–3:110** (halaman 63 berakhir di 3:108).
- **Rukuk 53 (BARU, dibuka 3:110).** QC `ruku_number` + AQC `ruku` sepakat: **52 untuk 3:106–3:109; 53 untuk 3:110**.
- **Rubʿ 25 (hizb 7, dibuka 3:93) berlanjut.** QC `rub_el_hizb_number` + AQC `hizbQuarter` sepakat: **25 untuk 3:106–3:110**.
- **Juz 4 (dibuka 3:93) berlanjut.** QC `juz_number` + AQC `juz` sepakat: **4 untuk 3:106–3:110**. Total Juz 4 s.d. 3:110 = **289 token** (217 s.d. 3:105 + 72).

## §4 — Anotasi

**Sumber morfologi:** QAC Leeds `wordmorphology.jsp` (72 lokus, `location=(3:V:I)`), disilang Quran.com API v4 dan Bayna.co. **Semua nomor lokus memakai penomoran kata QAC** (bukan penomoran spasi-mentah). Status: TERVALIDASI = akar sudah ada di lab dan terverifikasi; DRAF = akar menunggu putusan manusia (ʾ-l-h, n-w-s — TIDAK diputus di sini); BARU = akar baru 0-hit (**1 akar baru sesi ini**: dh-w-q — lihat §4.7); F = fungsi (tanpa akar). Berkas kerja: `morph-rows-3-106-110.json` (72 baris).

### §4.1 — QS 3:106 (17 kata: 14 berkonten + 3 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:106:1 | يَوْمَ | yawma | T (accusative, masc, time adverb) | y-w-m | TERVALIDASI |
| 3:106:2 | تَبْيَضُّ | tabyaḍḍu | V (form IX, imperfect, 3fsg, indicative) | b-y-ḍ | TERVALIDASI |
| 3:106:3 | وُجُوهٌ | wujūhun | N (nominative, masc, pl, indef.) | w-j-h | TERVALIDASI |
| 3:106:4 | وَتَسْوَدُّ | wataswaddu | CONJ + V (form IX, imperfect, 3fsg, indicative) | s-w-d | TERVALIDASI |
| 3:106:5 | وُجُوهٌ | wujūhun | N (nominative, masc, pl, indef.) | w-j-h | TERVALIDASI |
| 3:106:6 | فَأَمَّا | fa-ammā | REM + EXL | — | F |
| 3:106:7 | ٱلَّذِينَ | alladhīna | COND (mpl) | — | F |
| 3:106:8 | ٱسْوَدَّتْ | is'waddat | V (form IX, perfect, 3fsg) | s-w-d | TERVALIDASI |
| 3:106:9 | وُجُوهُهُمْ | wujūhuhum | N (nominative, masc, pl) + PRON (3mpl) | w-j-h | TERVALIDASI |
| 3:106:10 | أَكَفَرْتُم | akafartum | INTG + V (perfect, 2mpl) + PRON | k-f-r | TERVALIDASI |
| 3:106:11 | بَعْدَ | baʿda | T (accusative, time adverb) | b-ʿ-d | TERVALIDASI |
| 3:106:12 | إِيمَٰنِكُمْ | īmānikum | N (genitive, masc, form IV verbal noun) + PRON (2mpl) | ʾ-m-n | TERVALIDASI |
| 3:106:13 | فَذُوقُوا۟ | fadhūqū | REM + V (imperative, 2mpl) + PRON | dh-w-q | TERVALIDASI (akar baru sesi ini) |
| 3:106:14 | ٱلْعَذَابَ | l-ʿadhāba | N (accusative, masc) | ʿ-dh-b | TERVALIDASI |
| 3:106:15 | بِمَا | bimā | P + REL | — | F |
| 3:106:16 | كُنتُمْ | kuntum | V (perfect, 2mpl) + PRON | k-w-n | TERVALIDASI |
| 3:106:17 | تَكْفُرُونَ | takfurūna | V (imperfect, 2mpl) + PRON | k-f-r | TERVALIDASI |

### §4.2 — QS 3:107 (10 kata: 5 berkonten + 5 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:107:1 | وَأَمَّا | wa-ammā | CONJ + EXL | — | F |
| 3:107:2 | ٱلَّذِينَ | alladhīna | COND (mpl) | — | F |
| 3:107:3 | ٱبْيَضَّتْ | ib'yaḍḍat | V (form IX, perfect, 3fsg) | b-y-ḍ | TERVALIDASI |
| 3:107:4 | وُجُوهُهُمْ | wujūhuhum | N (nominative, masc, pl) + PRON (3mpl) | w-j-h | TERVALIDASI |
| 3:107:5 | فَفِى | fafī | RSLT + P | — | F |
| 3:107:6 | رَحْمَةِ | raḥmati | N (genitive, fem) | r-ḥ-m | TERVALIDASI |
| 3:107:7 | ٱللَّهِ | l-lahi | PN (genitive) | ʾ-l-h | **DRAF** |
| 3:107:8 | هُمْ | hum | PRON (3mpl) | — | F |
| 3:107:9 | فِيهَا | fīhā | P + PRON (3fsg) | — | F |
| 3:107:10 | خَٰلِدُونَ | khālidūna | N (nominative, masc, pl, active participle) | kh-l-d | TERVALIDASI |

### §4.3 — QS 3:108 (11 kata: 8 berkonten + 3 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:108:1 | تِلْكَ | til'ka | DEM (fsg) | — | F |
| 3:108:2 | ءَايَٰتُ | āyātu | N (nominative, fem, pl) | ʾ-y-y | TERVALIDASI |
| 3:108:3 | ٱللَّهِ | l-lahi | PN (genitive) | ʾ-l-h | **DRAF** |
| 3:108:4 | نَتْلُوهَا | natlūhā | V (imperfect, 1pl) + PRON (3fsg) | t-l-w | TERVALIDASI |
| 3:108:5 | عَلَيْكَ | ʿalayka | P + PRON (2msg) | — | F |
| 3:108:6 | بِٱلْحَقِّ | bil-ḥaqi | P + N (genitive, masc) | ḥ-q-q | TERVALIDASI |
| 3:108:7 | وَمَا | wamā | REM + NEG | — | F |
| 3:108:8 | ٱللَّهُ | l-lahu | PN (nominative) | ʾ-l-h | **DRAF** |
| 3:108:9 | يُرِيدُ | yurīdu | V (form IV, imperfect, 3msg) | r-w-d | TERVALIDASI |
| 3:108:10 | ظُلْمًا | ẓul'man | N (accusative, masc, indef.) | ẓ-l-m | TERVALIDASI |
| 3:108:11 | لِّلْعَٰلَمِينَ | lil'ʿālamīna | P + N (genitive, masc, pl) | ʿ-l-m | TERVALIDASI |

### §4.4 — QS 3:109 (11 kata: 6 berkonten + 5 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:109:1 | وَلِلَّهِ | walillahi | REM + P + PN (genitive) | ʾ-l-h | **DRAF** |
| 3:109:2 | مَا | mā | REL | — | F |
| 3:109:3 | فِى | fī | P | — | F |
| 3:109:4 | ٱلسَّمَٰوَٰتِ | l-samāwāti | N (genitive, fem, pl) | s-m-w | TERVALIDASI |
| 3:109:5 | وَمَا | wamā | CONJ + REL | — | F |
| 3:109:6 | فِى | fī | P | — | F |
| 3:109:7 | ٱلْأَرْضِ | l-arḍi | N (genitive, fem) | ʾ-r-ḍ | TERVALIDASI |
| 3:109:8 | وَإِلَى | wa-ilā | CONJ + P | — | F |
| 3:109:9 | ٱللَّهِ | l-lahi | PN (genitive) | ʾ-l-h | **DRAF** |
| 3:109:10 | تُرْجَعُ | tur'jaʿu | V (passive imperfect, 3fsg) | r-j-ʿ | TERVALIDASI |
| 3:109:11 | ٱلْأُمُورُ | l-umūru | N (nominative, masc, pl) | ʾ-m-r | TERVALIDASI |

### §4.5 — QS 3:110 (23 kata: 19 berkonten + 4 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:110:1 | كُنتُمْ | kuntum | V (perfect, 2mpl) + PRON | k-w-n | TERVALIDASI |
| 3:110:2 | خَيْرَ | khayra | N (accusative, masc, sg) | kh-y-r | TERVALIDASI |
| 3:110:3 | أُمَّةٍ | ummatin | N (genitive, fem, sg, indef.) | ʾ-m-m | TERVALIDASI |
| 3:110:4 | أُخْرِجَتْ | ukh'rijat | V (form IV, passive perfect, 3fsg) | kh-r-j | TERVALIDASI |
| 3:110:5 | لِلنَّاسِ | lilnnāsi | P + N (genitive, masc, pl) | n-w-s | **DRAF** |
| 3:110:6 | تَأْمُرُونَ | tamurūna | V (imperfect, 2mpl) + PRON | ʾ-m-r | TERVALIDASI |
| 3:110:7 | بِٱلْمَعْرُوفِ | bil-maʿrūfi | P + N (genitive, masc, passive participle) | ʿ-r-f | TERVALIDASI |
| 3:110:8 | وَتَنْهَوْنَ | watanhawna | CONJ + V (imperfect, 2mpl) + PRON | n-h-y | TERVALIDASI |
| 3:110:9 | عَنِ | ʿani | P | — | F |
| 3:110:10 | ٱلْمُنكَرِ | l-munkari | N (genitive, masc, form IV, passive participle) | n-k-r | TERVALIDASI |
| 3:110:11 | وَتُؤْمِنُونَ | watu'minūna | CONJ + V (form IV, imperfect, 2mpl) + PRON | ʾ-m-n | TERVALIDASI |
| 3:110:12 | بِٱللَّهِ | bil-lahi | P + PN (genitive) | ʾ-l-h | **DRAF** |
| 3:110:13 | وَلَوْ | walaw | REM + COND | — | F |
| 3:110:14 | ءَامَنَ | āmana | V (form IV, perfect, 3msg) | ʾ-m-n | TERVALIDASI |
| 3:110:15 | أَهْلُ | ahlu | N (nominative, masc) | ʾ-h-l | TERVALIDASI |
| 3:110:16 | ٱلْكِتَٰبِ | l-kitābi | N (genitive, masc) | k-t-b | TERVALIDASI |
| 3:110:17 | لَكَانَ | lakāna | EMPH + V (perfect, 3msg) | k-w-n | TERVALIDASI |
| 3:110:18 | خَيْرًا | khayran | N (accusative, masc, sg, indef.) | kh-y-r | TERVALIDASI |
| 3:110:19 | لَهُمْ | lahum | P + PRON (3mpl) | — | F |
| 3:110:20 | مِّنْهُمُ | min'humu | P + PRON (3mpl) | — | F |
| 3:110:21 | ٱلْمُؤْمِنُونَ | l-mu'minūna | N (nominative, masc, pl, form IV, active participle) | ʾ-m-n | TERVALIDASI |
| 3:110:22 | وَأَكْثَرُهُمُ | wa-aktharuhumu | CONJ + N (nominative, masc, sg) + PRON (3mpl) | k-th-r | TERVALIDASI |
| 3:110:23 | ٱلْفَٰسِقُونَ | l-fāsiqūna | N (nominative, masc, pl, active participle) | f-s-q | TERVALIDASI |

### §4.6 — Rekap akar (34 akar berkonten berbeda; 37 lema; 32 TERVALIDASI + 2 DRAF)

| # | Akar | Lema dalam rentang | Lokus (rentang ini) | Status |
|---|---|---|---|---|
| 1 | y-w-m | yawm | 3:106:1 | TERVALIDASI |
| 2 | b-y-ḍ | ibyaḍḍa | 3:106:2, 3:107:3 | TERVALIDASI |
| 3 | w-j-h | wajh | 3:106:3, 3:106:5, 3:106:9, 3:107:4 | TERVALIDASI |
| 4 | s-w-d | iswadda | 3:106:4, 3:106:8 | TERVALIDASI |
| 5 | k-f-r | kafara | 3:106:10, 3:106:17 | TERVALIDASI |
| 6 | b-ʿ-d | baʿd | 3:106:11 | TERVALIDASI |
| 7 | ʾ-m-n | īmān; āmana; muʾmin | 3:106:12; 3:110:11, 3:110:14; 3:110:21 | TERVALIDASI |
| 8 | dh-w-q | dhāqa | 3:106:13 | TERVALIDASI (akar baru sesi ini) |
| 9 | ʿ-dh-b | ʿadhāb | 3:106:14 | TERVALIDASI |
| 10 | k-w-n | kāna | 3:106:16, 3:110:1, 3:110:17 | TERVALIDASI |
| 11 | r-ḥ-m | raḥmah | 3:107:6 | TERVALIDASI |
| 12 | ʾ-l-h | Allāh | 3:107:7, 3:108:3, 3:108:8, 3:109:1, 3:109:9, 3:110:12 | **DRAF** |
| 13 | kh-l-d | khālid | 3:107:10 | TERVALIDASI |
| 14 | ʾ-y-y | āyah | 3:108:2 | TERVALIDASI |
| 15 | t-l-w | talā | 3:108:4 | TERVALIDASI |
| 16 | ḥ-q-q | ḥaqq | 3:108:6 | TERVALIDASI |
| 17 | r-w-d | arāda | 3:108:9 | TERVALIDASI |
| 18 | ẓ-l-m | ẓulm | 3:108:10 | TERVALIDASI |
| 19 | ʿ-l-m | ʿālam | 3:108:11 | TERVALIDASI |
| 20 | s-m-w | samāʾ | 3:109:4 | TERVALIDASI |
| 21 | ʾ-r-ḍ | arḍ | 3:109:7 | TERVALIDASI |
| 22 | r-j-ʿ | rajaʿa | 3:109:10 | TERVALIDASI |
| 23 | ʾ-m-r | amara; amr | 3:110:6; 3:109:11 | TERVALIDASI |
| 24 | kh-y-r | khayr | 3:110:2, 3:110:18 | TERVALIDASI |
| 25 | ʾ-m-m | ummah | 3:110:3 | TERVALIDASI |
| 26 | kh-r-j | akhraja | 3:110:4 | TERVALIDASI |
| 27 | n-w-s | nās | 3:110:5 | **DRAF** |
| 28 | ʿ-r-f | maʿrūf | 3:110:7 | TERVALIDASI |
| 29 | n-h-y | nahā | 3:110:8 | TERVALIDASI |
| 30 | n-k-r | munkar | 3:110:10 | TERVALIDASI |
| 31 | ʾ-h-l | ahl | 3:110:15 | TERVALIDASI |
| 32 | k-t-b | kitāb | 3:110:16 | TERVALIDASI |
| 33 | k-th-r | akthar | 3:110:22 | TERVALIDASI |
| 34 | f-s-q | fāsiq | 3:110:23 | TERVALIDASI |

Perincian lema: 37 lema — 32 akar berlema 1 di rentang ini; 2 akar berlema >1 (ʾ-m-n: *īmān* 3:106:12 + *āmana* 3:110:11, 3:110:14 + *muʾmin* 3:110:21; ʾ-m-r: *amara* 3:110:6 + *amr* 3:109:11). **Komposisi total: 52 berkonten (45 TERVALIDASI + 7 DRAF) + 20 fungsi + 0 nama diri = 72.** Per ayat: 3:106 = 14+3+0 nama diri; 3:107 = 5+5+0 nama diri; 3:108 = 8+3+0 nama diri; 3:109 = 6+5+0 nama diri; 3:110 = 19+4+0 nama diri. **Kumulatif Surah 3 s.d. 3:110 = 1.866 token** (1.794 s.d. 3:105 + 72).

Keenam lokus *Allāh* (3:107:7, 3:108:3, 3:108:8, 3:109:1, 3:109:9, 3:110:12) dihitung **berkonten DRAF** mengikuti preseden 3:66–70 (§6: *wal-lahu* 3:66:15 dkk. berkonten DRAF), bukan nama diri.

### §4.7 — Akar baru — SATU (dh-w-q)

**Total akar lab NAIK 511 → 512 (502 TERVALIDASI, 10 DRAF).** Daftar 10 DRAF tidak berubah (a-l-h, n-w-s, y-q-n, ʾ-kh-r, ʾ-w-l, dh-w-y, w-y-l, ʿ-l-n, ṣ-r-ṭ, n-w-r).

Verifikasi keberadaan (pola eksak `| akar |` atas 576 berkas `.md` di `hidden_files`, sebelum berkas rentang ini ditulis): y-w-m 113, b-y-ḍ 4, w-j-h 55, s-w-d 8, k-f-r 200, b-ʿ-d 130, ʾ-m-n 272, ʿ-dh-b 80, k-w-n 294, r-ḥ-m 82, ʾ-l-h 643, kh-l-d 29, ʾ-y-y 133, t-l-w 40, ḥ-q-q 109, r-w-d 29, ẓ-l-m 106, ʿ-l-m 362, s-m-w 70, ʾ-r-ḍ 70, r-j-ʿ 36, ʾ-m-r 60, kh-y-r 94, ʾ-m-m 47, kh-r-j 68, n-w-s 157, ʿ-r-f 64, n-h-y 11, n-k-r 3, ʾ-h-l 45, k-t-b 214, k-th-r 27, f-s-q 19 — **33 dari 34 akar HIT, 1 akar 0-hit**. Hit terkecil yang HIT diverifikasi sebagai pencatatan akar lab yang sah: n-k-r 3 (dossier 3:101–105, *munkar* — akar baru sesi itu); b-y-ḍ 4 dan s-w-d 8 (dossier 2:187–191, *abyaḍ* 2:187:37 dan *aswad* 2:187:40 — akar baru sesi itu); n-h-y 11; f-s-q 19 (dossier 2:26–30, *al-fāsiqīna* 2:26:39); r-w-d 29 (dossier 2:26–30, *arāda* 2:26:25).

**Jalur verifikasi akar 0-hit (dh-w-q):**

- **(1) Pola eksak 0-hit:** `| dh-w-q |` = 0 atas 576 berkas `.md` di `hidden_files` (sebelum berkas rentang ini ditulis).
- **(2) Pencarian bebas:** `dh-w-q`/`dhāqa`/`dhawq` = 0 sebagai anotasi akar lab; hanya dua sebutan prosa di berkas geometri — `penutup-hijau-44-85.md:54` ("C′ ↔ B′ (*dhāqa*): 44:49 *dhūq* … ↔ 44:56 *lā yadhūqūna*…") dan `juz-29-qs44.md:106` (baris yang sama) — bukan pencatatan akar lab. Tidak ada pencatatan akar lab untuk dh-w-q di berkas mana pun.
- **(3) Tanzil-wide, per KATA (bukan substring):** pola `ذوق`/`ذاق`/`ذق` atas seluruh Tanzil, diklasifikasi kata-per-kata: **52 kandidat, 49 lokus genuine dh-w-q, 3 false positive** — keluarga *dhāqa* (*dhūq* 44:49:1; *fadhūqū/dhūqū/wadhūqū/watadhūqū* 3:106:14, 3:181:21, 6:30:18, 7:39:10, 8:35:10, 8:50:12, 9:35:17, 10:52:5, 22:22:10, 29:55:10, 32:14:1, 32:14:10, 32:20:16, 34:42:12, 35:37:23, 39:24:11, 46:34:16, 51:14:1, 54:37:7, 54:39:1, 54:48:7, 78:30:1; *liyadhūqū/liyadhūq* 4:56:14, 5:95:36; *dhāqū/fadhāqū/fadhāqat* 6:148:22, 59:15:7, 64:5:8, 65:9:1; *dhāqā* 7:22:5; *fadhūqūhu/falyadhūqūhu* 8:14:2, 38:57:2; *adhaqnā/adhaqnāhu/adhāqahum/fa-adhāqahum* 10:21:2, 11:9:2, 11:10:2, 30:33:11, 30:36:2, 39:26:1, 41:50:2, 42:48:15; *nudhiqhu* 22:25:23, 25:19:14, 34:12:27; *fa-adhāqahā* 16:112:17; *la-adhāqnāka* 17:75:2; *yadhūqū/yadhūqūna* 38:8:16, 44:56:2, 78:24:2) — dan **3 false positive yang BUKAN dh-w-q**: *al-adhqān* (17:107:18, 17:109:2, 36:8:8 — "dagu", akar dh-q-n).
- **Saksi QAC:** halaman morfologi QAC menyatakan akar triliteral *fadhūqū* 3:106:13 adalah "dhāl wāw qāf (ذ و ق)" (imperatif 2mpl). Akar dicatat **TERVALIDASI (akar baru sesi ini)** mengikuti preseden ṣ-d-d (dossier 2:217–221) dan b-r-k/ʿ-w-j (dossier 3:96–100).

### §4.8 — DRAF (7 lokus)

- **ʾ-l-h ×6** (3:107:7, 3:108:3, 3:108:8, 3:109:1, 3:109:9, 3:110:12) — DRAF warisan, tidak diputus sesi ini (perdebatan Allah a-l-h vs ism ʿalam; standar-korpus.md §11 A1 TAHAN DRAF).
- **n-w-s ×1** (3:110:5 *lilnnāsi*) — DRAF warisan, tidak diputus sesi ini (perdebatan n-w-s vs ʾ-n-s; standar-korpus.md §11 A2 TAHAN DRAF — Bayna memberi `data-r='ʾ-n-s'` di lokus ini, lihat §4.10).

### §4.9 — ẓarf — DUA saksi baru DIKUNCI (koordinator 2026-12-01)

- ***yawma* 3:106:1 — T (accusative time adverb), berakar y-w-m → berkonten — DIKUNCI sebagai saksi 92 (koordinator 2026-12-01).** Label QAC **T** (*ẓarf zamān*), berakar y-w-m TERVALIDASI. Halaman morfologi (`morph-3-106-1.html`) menyatakan eksplisit: "The time adverb's triliteral root is yā wāw mīm ( ي و م )". Penomoran mengikuti praktik per-lokus untuk kata ini: *yawma* 2:113:26 = saksi 6/8, 2:174:23 = saksi 32, 3:77:21 = saksi 86 — tiga nomor berbeda untuk tiga lokus kata yang sama; lokus baru ini mendapat nomor baru **92**, mengikuti §11 B2 ("penomoran saksi mengunci lokus") dan preseden *baʿda* yang sama. **DIKUNCI koordinator 2026-12-01 (§9.2 butir 1).**
- ***baʿda* 3:106:11 — T (accusative time adverb), berakar b-ʿ-d → berkonten — DIKUNCI sebagai saksi 93 (koordinator 2026-12-01).** Label QAC **T**, berakar b-ʿ-d TERVALIDASI. Halaman morfologi (`morph-3-106-11.html`) menyatakan eksplisit: "The time adverb's triliteral root is bā ʿayn dāl ( ب ع د )". Penomoran mengikuti praktik per-lokus untuk kata ini: *baʿda* 2:120:19 = saksi 10, 2:164:27 = saksi 27, 3:8:5 = saksi 73, 3:80:10 = saksi 87, 3:82:3 = saksi 88, 3:86:6 = saksi 89, 3:90:4 = saksi 90 — tujuh nomor berbeda untuk tujuh lokus kata yang sama; lokus baru ini mendapat nomor baru **93**, mengikuti §11 B2. **DIKUNCI koordinator 2026-12-01 (§9.2 butir 2).**
- **Tidak ada lokus LOC pada rentang ini; tidak ada lokus *idh*.** Saksi bebas berikutnya **94 bila kedua usulan dikunci** (92 dan 93).
- **Bukan saksi:** `fa-ammā` 3:106:6 (REM + EXL); `alladhīna` 3:106:7, 3:107:2 (COND); `bimā` 3:106:15 (P + REL); `wa-ammā` 3:107:1 (CONJ + EXL); `fafī` 3:107:5 (RSLT + P); `hum` 3:107:8 (PRON); `fīhā` 3:107:9 (P + PRON); `til'ka` 3:108:1 (DEM); `ʿalayka` 3:108:5 (P + PRON); `wamā` 3:108:7 (REM + NEG); `mā` 3:109:2 (REL); `fī` 3:109:3, 3:109:6 (P); `wamā` 3:109:5 (CONJ + REL); `wa-ilā` 3:109:8 (CONJ + P); `ʿani` 3:110:9 (P); `walaw` 3:110:13 (REM + COND); `lahum` 3:110:19 (P + PRON); `min'humu` 3:110:20 (P + PRON). **2 lokus T; 0 lokus LOC** pada rentang ini.
- **Saksi bebas berikutnya tetap 92 sebelum penguncian.** Tidak ada perubahan atas klasifikasi 2:61–65 (B1 D-48 tetap KONFLIK) dan tidak ada putusan atas akar DRAF yang menunggu manusia (ṣ-l-w — tidak ada lokus ṣ-l-w pada rentang ini, jadi putusan cakupan A11 tidak terpicu; n-w-s — 3:110:5 tetap DRAF; klausul f-ʾ-y MOOT per F4 — tidak ada lokus f-ʾ-y pada rentang ini; B3 n-d-y — tidak ada lokus *nidāʾ* pada rentang ini; dh-w-y — tidak ada lokus *dhū* pada rentang ini; B4 *kullamā* — tidak ada lokus *kullamā* pada rentang ini; B5 D-1509 — tidak ada lokus *idh* pada rentang ini).

### §4.10 — Catatan khusus anotasi

- **Lema pertama akar baru (1):** dh-w-q — *dhāqa* 3:106:13 adalah lema pertama akar ini di lab.
- **Lema ganda (2 akar berlema >1):** ʾ-m-n (*īmān* 3:106:12 + *āmana* 3:110:11, 3:110:14 + *muʾmin* 3:110:21); ʾ-m-r (*amara* 3:110:6 + *amr* 3:109:11).
- **Catatan leksikal 3:106:1:** *yawma* (y-w-m, T) — "pada hari (itu)"; saksi 92 (DIKUNCI; lihat §4.9).
- **Catatan leksikal 3:106:2/3:107:3:** *tabyaḍḍu* / *ib'yaḍḍat* (b-y-ḍ, form IX) — "menjadi putih"; bentuk IX yang sama pada 2:187:37 *abyaḍ* (ṣifah) — akar sudah di lab sejak 2:187.
- **Catatan leksikal 3:106:11:** *baʿda* (b-ʿ-d, T) — "sesudah"; saksi 93 (DIKUNCI; lihat §4.9). Berbeda dengan *baʿdi* sebagai N (genitif sesudah *min*) yang bukan saksi (preseden 3:89:5, 3:94:7, 3:105:7).
- **Catatan leksikal 3:106:13:** *fadhūqū* (dh-w-q) — "maka rasakanlah"; akar baru sesi ini (lihat §4.7).
- **Catatan leksikal 3:109:4:** *samāwāti* (s-m-w) — "langit-langit"; akar s-m-w TERVALIDASI di lab. Perdebatan s-m-w vs w-s-m (standar-korpus.md §11, keputusan Fatihah) hanya menyangkut lema *ism*, bukan *samāʾ* — tidak terpicu di sini.
- **Catatan leksikal 3:110:5:** *lilnnāsi* (n-w-s) — "bagi manusia"; akar n-w-s tetap DRAF. **Bayna.co memberi `data-r='أنس'` (ʾ-n-s) di lokus ini, sementara QAC memberi n-w-s — 1 mismatch Bayna vs QAC rentang ini** (lihat di bawah).
- **Catatan leksikal 3:110:10:** *l-munkari* (n-k-r) — "yang munkar"; akar n-k-r TERVALIDASI sejak dossier 3:101–105, tetapi **makna lema *munkar* belum diputus** (7 akar baru 3:101–105 — lihat §2) — tidak ada makna yang dinaikkan di sini.
- **Catatan leksikal 3:110:1:** *kuntum* (k-w-n) — Mishbah membahas *kāna tāmmah* vs *kāna nāqiṣah* untuk lokus ini (lihat §5.2.1, D-3750).
- **Bayna.co `data-r` vs QAC — 1 mismatch.** Tombol mentah 17/10/11/11/23 = QAC 5/5; **1 mismatch** pada lokus berkonten: 3:110:5 *lilnnāsi* — Bayna `data-r='أنس'` vs QAC n-w-s (akar DRAF; Bayna memihak ʾ-n-s). **0 `data-r` Bayna pada lokus QAC-tanpa-akar** rentang ini. Waqf Bayna = Tanzil 5/5 (3:106 ۚ×1; 3:108 ۗ×1; 3:109 ۚ×1; 3:110 ۗ×1, ۚ×1).
- **QAC `wordmorphology.jsp` 72/72 lokus 200** via parameter `location=(3:V:I)`. Tidak ada lokus tanpa halaman morfologi; **tidak diperlukan pengganti** (wordbyword/kamus) sesi ini — batas D-1561 tidak terpicu. (Halaman kamus QAC tidak dipakai sesi ini — akar baru dibuktikan dari halaman morfologi lokus itu sendiri + jalur 2/3 di §4.7.)
- **Quran.com API v4 kata (jenis `word`) = QAC 5/5** (17/10/11/11/23; halaman 63 untuk 3:106–108 dan 64 untuk 3:109–110; rukuʿ 52 untuk 3:106–109 dan 53 untuk 3:110; juz 4). `text_uthmani` **0/5 identik strict**, **5/5 identik setelah strip tatweel** (QC 1/1/2/1/2 vs Tanzil 0/0/0/0/0 — **7 sisipan tatweel QC di atas Tanzil pada 7 kata**: 3:106 kata #12; 3:107 kata #10; 3:108 kata #2, #11; 3:109 kata #4; 3:110 kata #16, #23). Waqf Quran.com = Tanzil 5/5.
- **Tanda mandiri rentang ini: 5** — 3:106 ۚ×1 (sesudah kata QAC #5); 3:108 ۗ×1 (sesudah kata QAC #6); 3:109 ۚ×1 (sesudah kata QAC #7); 3:110 ۗ×1 (sesudah kata QAC #12), ۚ×1 (sesudah kata QAC #19). Token spasi mentah 77 − 5 tanda mandiri = 72 token QAC.
- **Nama diri 0 (nol)** — tidak ada lokus nama diri pada rentang ini; keenam lokus *Allāh* dihitung berkonten DRAF (§4.6).

## §5 — Tafsir

### §5.1 — Hamka — 5/5

**Segmen Hamka yang dipakai (diambil dari `hamka02.txt` versi normalisasi lab):** segmen 106 = kar norm 493114–495816 (2.701 kar) dengan label `(pangkal ayat 106)`; segmen 107 = 495816–496752 (935 kar) dengan label `(ayat 107)`; segmen 108 = 496752–498214 (1.461 kar) dengan label `(pangkal ayat 108)`; segmen 109 = 498214–501050 (2.835 kar) dengan label `(pangkal ayat 109)`; segmen 110 = 501050–515500 (14.449 kar) dengan label `(pangkal ayat 110)`; segmen 111 dimulai di 515500 dengan label `(pangkal ayat 111)`. Semua segmen rantai tersambung (akhir segmen N = awal segmen N+1, diverifikasi programatis atas berkas `hamka02.txt`). **Empat segmen dibuka marker `(pangkal ayat N)`; segmen 107 dibuka marker `(ayat 107)`** — satu-satunya segmen pada rentang ini yang tidak memakai `(pangkal ayat N)` (lihat D-3763). **Jumlah karakter Arab = 0** pada kelima segmen (diperiksa programatis; kutipan ayat memakai transliterasi Latin dalam teks Hamka). **Header halaman** total 155 kar atas 9 marker (segmen 106: 1; segmen 107: 0; segmen 108: 1; segmen 109: 1; segmen 110: 6 — lihat §5.1.3).

#### §5.1.1 — Ringkasan isi Hamka per ayat (kata-kata sendiri)

**3:106 — dua macam wajah: putih karena senang hati, hitam karena kufur sesudah iman.** Hamka membaca ayat ini tentang dua macam muka di dunia dan akhirat: ada wajah yang putih bersih sebab hatinya senang — sebab dia tidak menuruti hawa nafsu dan tidak terjerumus ke dalam perselisihan dan pecah-belah, melainkan terus berpegang teguh pada tali Allah, merasa lega sebab tidak bersalah. Sebaliknya orang yang wajahnya hitam pekat, kusut-mesat, keruh dan kerut, karena susah hati, buruk hati, khianat — wajah membayangkan apa yang terkandung dalam hati karena tidak mau menempuh jalan yang benar. Kepada orang-orang yang hitam muka itu dikatakan: "Bukankah kamu telah kufur sesudah kamu beriman?" Pada mulanya mereka telah menerima keterangan dari ayat-ayat Allah; setelah keterangan datang lalu mereka langgar, lalu mereka mencari pecah-belah dan perselisihan; mereka memilih jalan yang gelap sesudah dahulunya merasakan terang-benderang; iman telah mereka ganti sendiri dengan kufur; persatuan telah mereka lemparkan dan ganti dengan perpecahan; mereka tidak mau menerima dakwah kepada kebajikan dan amar ma'ruf nahi munkar. Tidak ada satu kesengsaraan yang menyebabkan muka jadi hitam melebihi kufur sesudah iman. Dengan ayat ini dapat dipahami bahwa kafir atau kufur itu bukan saja karena tidak mengakui Allah ada atau tidak mempercayai Nabi Muhammad dan Hari Akhirat, bahkan kelalaian mengadakan dakwah sehingga menimbulkan perpecahan yang mengakibatkan kelemahan ummat termasuk macam kufur juga — dan kufur sesudah iman adalah kufur yang lebih pahit. Ayat sebelumnya menerangkan ahlul-kitab berpecah-belah dan berselisih sesudah mendapat keterangan; ayat ini menyebut orang muka hitam sebab kufur sesudah beriman — bukankah sama keadaannya? "Maka rasailah azab sebab kamu telah kufur itu." Ancaman ini adalah ancaman dunia dan akhirat: di akhirat sudah terang ancaman neraka; di dunia mereka mendapat azab akibat perpecahan sesama sendiri — salah satu sebab terbesar malapetaka yang menimpa kaum Muslimin ialah perpecahan sesama mereka, sampai beratus tahun negeri-negeri mereka dapat dijajah oleh bangsa-bangsa asing yang berbeda agama; azab Allah dengan kehilangan kemerdekaan adalah satu azab yang paling pedih (lihat D-3754). **Ekor segmen 106 memuat kutipan ayat 107 (94 kar).**

**3:107 — putih muka karena memelihara dakwah ukhuwah; di akhirat karena melihat wajah Allah.** Hamka membaca ayat ini: orang yang putih muka, karena nikmat Allah dan kekal dalam nikmat itu, ialah selalu memelihara dakwah ukhuwah sesama Islam dan tali yang teguh dengan Allah. Muka mereka menjadi putih jernih di dunia karena dapat mengatasi segala kesulitan, disegani karena kebesaran dan kejujuran mereka — yang berat dapat mereka pikul dan yang ringan dapat mereka jinjing — dan mereka dapat menegakkan suasana aman damai dalam hati dan pergaulan. Nikmat akhirat jangan dikatakan lagi, sebab itulah tujuan hidup yang sebenarnya; bagi Muslim nikmat dunia sangat dirasakan sebab dunia itu menuju akhirat. Hakikat dunia tidak ada kepuasan seratus persen, kadang-kadang kecewa juga; namun dengan adanya harapan akan akhirat timbullah semangat baru untuk selalu melanjutkan amal. Putih muka di akhirat ialah karena dapat melihat wajah Allah (lihat D-3755). **Ekor segmen 107 memuat kutipan ayat 108 (83 kar).**

**3:108 — ayat Allah yang pasti berlaku; Islam hidup selama dakwah tegak.** Hamka membaca ayat ini: ayat Allah yang pasti berlaku dalam dunia ini mengandung sebab dan akibat, pangkal yang menempuh ujung, yang tidak dapat diganti dengan ayat lain lagi. Islam akan terus hidup selama dakwah masih tegak; Islam akan berantakan apabila dakwah telah padam, akan hancur dari dalam kalau perpecahan telah datang dan perselisihan lebih dikemukakan. Kalau sampai sekarang ini, sudah 14 abad lamanya, Alhamdulillah Islam masih hidup (lihat D-3756), ialah karena di samping seruan perpecahan masih ada golongan yang tidak mengiri-menganan, terus menuju maksud menegakkan Islam. Perimbangan antara tenaga pembangun dengan tenaga penghancur inilah yang membentuk perjalanan sejarah. "Dan tidaklah Allah bermaksud zalim kepada makhluk" — maka kalau terjadi apa yang tidak menyenangkan hati, janganlah Allah disalahkan, tetapi selidikilah di mana letak kesalahan; kesalahan tentu terdapat pada diri kita sendiri. Zaman selalu berputar, sejarah selalu berjalan, roda waktu bukan surut ke belakang tetapi harus maju ke muka. Pergaulan hidup mempunyai dalil-dalil dan undang-undang sendiri, yang sebagiannya telah didapat manusia, diberinya bentuk menjadi suatu ilmu yang bernama "sosiologi", ilmu kemasyarakatan atau ilmu pergaulan hidup. Bahkan seluruh alam ini berjalan menurut aturan-aturan dan takdirnya sendiri dengan teratur, diatur oleh Tuhan. **Ekor segmen 108 memuat kutipan ayat 109 (61 kar).**

**3:109 — sosiologi dan filsafat sejarah: langit-bumi milik Allah, urusan kembali kepada-Nya.** Hamka membaca ayat ini: bukan saja dalam pergaulan hidup manusia ada "sosiologi", filsafat sejarah, kenaikan dan keruntuhan, pasang naik dan pasang surut, keinsafan dan kelalaian, bahkan di mana-mana kita melihat berjalannya peraturan — di semua langit dan bintang-bintangnya dan beberapa rahasia langit yang lain, di atas dataran bumi sampai kepada kulitnya yang di bawah, semuanya Tuhan yang Empunya, Tuhan Yang Mengatur. Moga-moga dengan memperhatikan yang demikian manusia pun insaf akan dirinya dan belajar pula cara hidup teratur. "Dan kepada Allahlah akan dikembalikan segala urusan" — oleh sebab semuanya akan dikembalikan kepada Allah dan kita sendiri pun akan dikembalikan kepada Allah, dari sekarang kita harus mematut diri, memeriksa diri. Di atas Tuhan telah menjelaskan bahwa Dia tidak sekali-kali akan berlaku zalim kepada hamba-hamba-Nya; maka kalau telah kembali kepada Tuhan ternyata siksa juga yang kita terima, janganlah Tuhan disalahkan — periksalah apa lagi yang belum juga beres pada pekerjaan kita. Kumpulan ayat-ayat ini memberikan kesimpulan betapa pentingnya dakwah: senantiasa seru-menyeru, ajak-mengajak kepada kebajikan, amar ma'ruf nahi munkar. **Ekor segmen 109 memuat kutipan ayat 110 (181 kar)**; segmen ini juga memuat blok teks ayat 110–112 cetakan + derau OCR 1.405 kar (lihat §5.1.3).

**3:110 — sebaik-baik ummat: tiga syarat dan tiga kebebasan (segmen terpanjang rentang ini, 14.449 kar).** Hamka membaca ayat ini sebagai penegasan hasil usaha yang nyata dari ayat sebelumnya: kamu menjadi sebaik-baik ummat yang dikeluarkan antara manusia di dunia ini karena kamu memenuhi ketiga syarat — amar ma'ruf, nahi munkar, iman kepada Allah. Ketiganya inilah yang menjadi sebab kamu disebutkan sebaik-baik ummat; kalau yang ketiga tidak ada, niscaya kamu bukanlah sebaik-baik ummat, bahkan mungkin menjadi seburuk-buruk ummat. Apabila membaca ayat ini jangan hanya memegang pangkalnya lalu membangga, sebagaimana membangganya orang Yahudi mengatakan bahwa mereka adalah "kaum pilihan Tuhan". Ketiga dasar itu pada hakikatnya adalah satu: amar ma'ruf, nahi munkar, dan beriman kepada Allah sebagai dasar yang sejati. Apabila telah mengakui dan merasakan beriman kepada Allah, timbullah kebebasan jiwa — sebab percaya kepada Allah tidak memberi tempat buat mempersekutukan kepercayaan kepada yang lain; orang yang beriman kepada Allah bebas merdeka dari pengaruh yang lain, sebab yang lain makhluk Tuhan belaka. Keimanan menghilangkan ketakutan dan dukacita, menimbulkan daya hidup dan dinamika hidup — itulah jiwa bebas. Dengan sendirinya kemerdekaan jiwa karena tauhid menimbulkan pula kemerdekaan yang kedua, yaitu kemerdekaan kemauan (iradat, will) — lalu berani menyatakan fikiran-fikiran yang baik untuk kemaslahatan ummat dan kemajuan, sebab hidup lebih maju adalah tabiat kemanusiaan; di sinilah terletak amar ma'ruf. Kemerdekaan kemauan menimbulkan kelanjutannya, yaitu kemerdekaan menyatakan fikiran, menentang hal yang dipandang munkar — keberanian menyatakan bahwa ini ma'ruf, tetapi lebih sulit menyatakan bahwa itu munkar, sebab besar kemungkinannya akan dimurkai orang; kadang-kadang kita dianjurkan supaya mengatakan yang sebenarnya, tetapi apabila yang sebenarnya kita katakan, orang akan marah, sebab masyarakat biasanya amat berat melepaskan kebiasaannya ("Manusia adalah budak kebiasaannya", demikian kata pepatah). Kalau iman kepada Allah dijadikan bahan yang terakhir, sebab dialah dasar: kalau iman lemah, niscaya amar ma'ruf dan nahi munkar tidak akan berlangsung; kekurangan iman menghilangkan keberanian buat beramar ma'ruf nahi munkar; dan kalau keberanian ini tidak ada lagi, kamu tidak lagi terhitung sebaik-baik ummat. Menurut ukuran tinggi dan rendah bersemangat atau kendur semangat, ketiganya inilah menjadi penilaian sebaik-baik ummat itu. Firman Tuhan itu terbagi empat bahagian: (1) kamu adalah sebaik-baik ummat yang dikeluarkan Tuhan untuk seluruh manusia; (2) (karena) kamu menyuruh berbuat yang ma'ruf; (3) dan kamu melarang perbuatan yang munkar; (4) serta kamu percaya kepada Allah — satu ayat yang tidak terpotong-potong dan tidak boleh dipotong-potong; waw yang mempersambungkan keempat bagian itu menyebabkan hubungannya erat dan tidak dapat dipisahkan. Ummat Muhammad akan tetap menjadi sebaik-baik ummat selama dia mempunyai tiga sifat keutamaan itu. Suatu masyarakat yang mencapai martabat setinggi-tingginya ialah bilamana dia mempunyai kebebasan, dan inti sari kebebasan ada tiga perkara: (1) kebebasan kemauan (iradat) — disebut dalam bahasa Indonesia lama *karsa*; (2) kebebasan menyatakan fikiran — disebut dalam bahasa Indonesia *priksa*; (3) kebebasan jiwa dari keraguan, dan hanya satu jadi tujuan — disebut dalam bahasa Indonesia *rasa* (lihat D-3757). Apabila seseorang mempunyai kebebasan iradat, niscaya dia berani menjadi penyuruh dan pelaksana perbuatan yang ma'ruf; kebebasan itulah pokok pertama bagi seorang pemimpin yang mempunyai cita hendak membawa kaumnya kepada keadaan yang lebih baik; cita menimbulkan cipta. Islam dengan perantaraan Nabi Muhammad s.a.w. memperingatkan bahwa setiap Muslim adalah pemimpin — beliau bersabda: "Setiap kamu adalah pengembala, dan bertanggungjawab atas pengembalaannya" (lihat D-3758) — semua orang memikul tanggungjawab: ayah terhadap anaknya, suami terhadap isteri, bahkan isteri pun terhadap suami, guru terhadap murid, imam terhadap ma'mum, penguasa negara terhadap rakyat; dan puncaknya ialah Nabi terhadap ummat. Pimpinan yang baik ialah yang berkemauan baik; inilah yang membentuk pendapat umum yang dalam istilah politik disebut pendapat umum yang sihat — itulah yang ma'ruf (arti ma'ruf ialah dikenal, bertali dengan marifat). Kemudian datang kebebasan yang kedua: kebebasan berfikir dan menyatakan fikiran menimbulkan keberanian menentang yang munkar, yang salah; munkar artinya yang ditolak, yang tidak diterima oleh peri-kemanusiaan yang sihat. Bebas dan berani mengatakan: itu salah, ini yang benar, itu buruk, inilah yang baik — dan untuk itu saya berani menanggung segala resiko. Tetapi kebebasan seseorang yang berani menjadi pandu dan pemimpin kaumnya menuju yang ma'ruf dan bebas serta berani menentang yang munkar adalah bersumber pada bebasnya jiwa itu sendiri — jiwa yang telah terlepas dari segala macam rantai dan belenggu; rantai dan belenggu yang mengikat jiwa ialah benda, dan benda itu pecah berderai sebab zarrah asalnya; jiwa harus dibebaskan dari benda itu dan ditunjukkan kepada satu saja, yaitu pencipta benda; orang yang diikat oleh benda pasti menjadi musyrik, sebab benda itu pecah, dan tujuan akal yang sihat bukanlah kepada pecah tetapi kepada Esa. Percaya kepada Allah itulah yang menghilangkan segala rasa takut, ragu, waham dan syak wasangka; percaya kepada satu Tuhan itulah yang memberi sinar dalam jiwa sendiri walaupun alam sekeliling gelap-gulita; percaya kepada Tuhan yang satu adalah dinamo yang menghidupkan auto-aktivitas dalam diri, sehingga hidup itu datang dari dalam, bukan dipompakan dari luar; itulah yang memberikan petunjuk mana yang salah, mana yang benar, mana yang ma'ruf, mana yang munkar, mana yang hak, mana yang batil; percaya kepada Allah itulah yang menumbuh-suburkan rasa tanggungjawab. Orang yang beriman kepada Allah adalah berani karena takutnya — alangkah ganjilnya: dia berani menghadapi segala macam bahaya dalam hidup karena dia takut kepada siksa Allah sesudah mati; dia berani mati badan karena takut nama. Hamka menceritakan pertemuannya dengan ayah dan gurunya Syaikh Abdul Karim Amrullah: ketika ditanya tidakkah beliau takut akan siksa Kempetai Jepang seketika beliau tidak mau ruku' (keirei) ke istana Kaisar Jepang, beliau menjawab: "Ayah tidaklah takut kepada mati, hai anakku! Yang ayah takuti ialah yang sesudah mati!" (lihat D-3759). Dalam memahami ayat ini hendaklah diambil mafhumnya dari bawah, dibaca dengan sungsang: (1) beriman kepada Allah — awal permulaan kebebasan jiwa; (2) berani melarang yang munkar — akibat pertama iman kepada Allah; (3) berani menyuruhkan dan memimpin sesama manusia kepada yang ma'ruf — tugas hidup; belum sanggup untuk seluruh dunia, mulailah dalam masyarakat negara sendiri; belum sanggup untuk negara, mulailah di kampung halaman; belum sanggup di rumahtangga, mulailah dalam diri sendiri. "Hadapilah dirimu. Tidaklah akan membahayakan bagimu orang yang telah sesat, jika kamu sendiri telah dapat petunjuk" — itulah sebaik-baik ummat yang dikeluarkan untuk seluruh manusia. Tetapi kalau tidak demikian jalan yang ditempuh, tidaklah mungkin menjadi sebaik-baik ummat — bahkan dapat turun menjadi seburuk-buruk ummat atau semalang-malang ummat: ummat yang hanya sanggup membanggakan cipta nenek-moyangnya tetapi tak sanggup mencipta sendiri, sama saja mutunya dengan ummat Yahudi dan Nasrani yang mendakwakan dirinya "anak-anak Allah dan kekasih Allah". Terusan ayat itu sendiri jelas membuka pintu bagi ahlul-kitab (Yahudi dan Nasrani) bahwa mereka pun akan mencapai kebajikan pula bila mereka memegang ketiga pokok itu: "Dan jikalau percaya pula ahlul-kitab, sesungguhnya yang demikian pun adalah baik bagi mereka" — menilik ayat ini, tidaklah terhalang bagi ahlul-kitab akan mencapai derajat sebaik-baik ummat jika mereka menyuruh berbuat ma'ruf, melarang perbuatan munkar dan percaya kepada Allah, walaupun mereka bukan Islam. Sosiologi moden telah menemui kebenaran inti ayat ini: menurut sosiologi moden, kebebasan seseorang diikat oleh undang-undang (syariat); syariat bersumber pada akhlak; dan akhlak bersumber pada kepercayaan kepada Allah. Kebebasan tanpa ikatan undang-undang dan disiplin adalah khaos, dan khaos adalah musuh kemerdekaan nomor satu; kebebasan diri sendiri terhenti apabila telah bertemu dengan kebebasan orang lain; akhlak adalah penghubung yang mutlak antara saya dengan engkau; apabila telah kacau hubungan antara saya dengan engkau, apabila kepentingan diriku lebih kutonjolkan daripada kepentingan engkau dan engkau pun menonjolkan kepentinganmu pula, maka yang naik akhirnya ialah siapa yang kuat, bukan siapa yang benar; apabila sesama manusia telah mementingkan siapa yang kuat itulah yang naik dan siapa yang lemah itulah yang jatuh, maka yang berlaku bukan lagi hukum kemanusiaan akan tetapi hukum rimba — itulah lembaran pertama sejarah perbudakan: perbudakan bangsa atas bangsa, atau perbudakan manusia atas manusia, atau perbudakan nafsu syahwat atas nafsu yang murni, perbudakan keiblisan atas perikemanusiaan. Kalau dalam al-Quran masih tertulis *kuntum khaira ummatin* (kamulah yang sebaik-baik ummat), padahal yang tampak adalah perbudakan, tandanya ummat itu telah bernasib sebagai pohon kayu yang mati pucuk: pucuknya telah mati karena uratnya telah tergoyang dan tidak berjejak di bumi lagi; karena imannya kepada Allah telah tercabut dari petala bumi kehidupan, tidaklah dia berani lagi melarang perbuatan munkar, dan tidak ada semangatnya lagi buat menegakkan yang ma'ruf; tumbanglah dia walaupun dia masih bersorak-sorai mengatakan "kamilah yang sebaik-baik ummat dikeluarkan antara manusia" — laksana segolongan orang-orang Yahudi dan Nasrani yang bersorak mengatakan "kami adalah anak-anak Allah dan kekasih-Nya". Selama amar ma'ruf dan nahi munkar masih ada, itulah alamat bahwa ummat ini masih bernafas; dan kalau telah lindap, tandanya nyawanya telah senin-kemis; dan kalau tidak ada lagi, tandanya ummat ini telah mati walaupun bangkai masih ada. Ini dikuatkan oleh sabda Nabi Muhammad s.a.w. yang dirawikan oleh Tirmidzi dari sahabat Hudzaifah r.a.: "Menyuruhlah berbuat ma'ruf dan mencegahlah perbuatan munkar, atau kalau tidak, siksa Allah boleh jadi akan menimpa kepadamu. Lalu kamu memohon supaya siksa itu dihentikan, tetapi permohonan kamu itu tidak dikabulkan Tuhan..." (lihat D-3760 — hadis yang sama dikutip Hamka di 3:104, D-3692). Maka selama amar ma'ruf nahi munkar masih ada, selama itu pula Islam masih akan tetap hidup dan memberikan hidup; selama itu pula ummat Islam akan menjadi sebaik-baik ummat yang dikeluarkan antara manusia; kalau ini tidak ada lagi, akibatnya ialah menjadi seburuk-buruk ummat. Kemudian datang sambungan ayat: "Dan kalau sekiranya berimanlah ahlul-kitab, sesungguhnya itulah yang baik bagi mereka, (tetapi) antara mereka ada yang beriman dan kebanyakan mereka adalah orang-orang yang fasik" — kalau sekiranya berimanlah ahlul-kitab sebagai iman demikian, berpusat kepada mentauhidkan Allah, diiringi dengan amar ma'ruf nahi munkar, niscaya itulah yang lebih baik bagi mereka; habislah perpecahan dan perselisihan serta ta'ashub kepada kepercayaan yang dipusakai, kembali kepada hakikat agama yang sebenarnya, yaitu penyerahan diri kepada Allah. Inilah yang menyebabkan ada antara mereka yang memang beriman, menuruti jalan itu — mereka pun terhitunglah sebaik-baik ummat pula, sebagai Suhaib orang Roma, Adi bin Hatim, Tamim ad-Dari, semuanya di Makkah; ketiganya dahulu beragama Nasrani, Salman orang Farisi, Abdullah bin Salam pemuka agama Yahudi di Madinah, Ashhamah Najasyi (Negus) negeri Habsyi — itulah orang-orang ahlul-kitab yang pada zaman Nabi Muhammad s.a.w. dengan sukarela sendiri langsung memeluk Islam, karena mereka telah mengerti maksud risalat Muhammad itu, yaitu mengajak manusia kembali kepada dunia fitrahnya; maka berbahagialah mereka dunia akhirat, sedang orang-orang yang fasik tidak mau tahu, tidak mau menyelidiki, sebab jiwa mereka sendiri tidak merdeka karena diikat oleh ta'ashub memegang yang lama, sebab itu mereka senantiasa hidup dalam perpecahan sesama sendiri (lihat D-3761). **Ekor segmen 110 memuat kutipan ayat 111 (72 kar).**

#### §5.1.2 — Muqaddimah Juz 4 — dirujuk ulang dari dossier 3:91–95 (jangan hitung ganda)

Muqaddimah Juz 4 (10.644 kar) **sudah tercatat di dossier 3:91–95** (§5.1.2 dan §9.2 butir 8 — DIKUNCI koordinator 2026-12-01) — posisinya di segmen 91, sesudah ujung ayat 91 dan sebelum ayat 92. Perbedaan pembagian juz dicatat sebagai temuan tetap di standar-korpus.md §11: cetakan Al-Azhar memulai Juz 4 pada **3:92** ("Ayat 92 hingga 200"), sedangkan mushaf standar (Tanzil/QC/AQC) pada **3:93**; peta mushaf lab memakai batas standar. **Muqaddimah itu tidak dihitung lagi di dossier ini** — total Hamka 22.381 kar pada rentang ini tidak memuatnya.

#### §5.1.3 — Derau OCR Hamka

- **Header halaman 155 kar** atas 9 marker (segmen 106: 1 — "884 Tafsir Al-Azhar"; segmen 107: 0; segmen 108: 1 — "(Ayat 109) 885"; segmen 109: 1 — "886 Tafsir Al-Azhar"; segmen 110: 6 — "(Ayat 110) 887", "888 Tafsir Al-Azhar", "(Ayat 110) 889", "890 Tafsir Al-Azhar", "(Ayat 110-111) 891", "892 Tafsir Al-Azhar") — dikeluarkan dari hitungan komentar.
- **Blok teks ayat 110–112 cetakan + derau OCR segmen 109 (1.405 kar).** Di ekor segmen 109, sesudah komentar 3:109 selesai, cetakan mencetak teks ayat 110–112 berturut-turut (terjemahan Hamka atas 3:110–3:112, termasuk ayat 111–112 yang di luar rentang ini) diselingi derau OCR berat (±500 kar karakter acak, termasuk "1 an 3 i Kana ta", "By v” amp as", "DRE K IT Ia A", "Kaban DE E PET T", "JO TEN S hög ya half m~ 3", "Z 222E? L punggung", "F 12 Eta Zet Izu", "CD Sg AF ipar s opps") — dikeluarkan dari hitungan komentar proper. Komentar proper segmen 109 ≈ 1.230 kar.
- **Derau OCR kutipan Arab tersebar di segmen 110** — beberapa blok karakter acak di sekitar kutipan hadis (misalnya sebelum hadis "Setiap kamu adalah pengembala": "Z 22133 AT ke Ag IYA gy"; sebelum hadis Tirmidzi dari Hudzaifah: "Pa Ah AIA |. IA AAR 2 GII g BE La 233474 Vusi 2 San NON KA Us: 19 ARAS GP CNC LL LAI KA SS SI ka") — kutipan Arab hadis gagal dibaca OCR. Derau ini **tidak dikuantifikasi terpisah** dan termasuk di dalam hitungan komentar proper segmen 110 (≈ 14.274 kar); dicatat sebagai artefak, bukan pengurang terpisah.
- **Komentar proper Hamka ≈ 20.330 kar** (22.381 − 155 header − 491 ekor kutipan − 1.405 blok cetakan/derau). Per segmen: 3:106 ≈ 2.588 kar (2.701 − 19 − 94); 3:107 ≈ 852 kar (935 − 0 − 83); 3:108 ≈ 1.386 kar (1.461 − 14 − 61); 3:109 ≈ 1.230 kar (2.835 − 19 − 1.405 − 181); 3:110 ≈ 14.274 kar (14.449 − 103 − 72, termasuk derau kutipan Arab tersebar — lihat di atas).

#### §5.1.4 — Halaman Hamka — inferensi DRAF

Halaman cetak Hamka (inferensi dari marker halaman + kalibrasi dossier-dossier sebelumnya — DRAF, belum diverifikasi terhadap cetakan): **3:106: 883–884; 3:107: 884–885; 3:108: 885; 3:109: 885–886; 3:110: 886–892**. Marker halaman yang terdeteksi (dalam berkas ekstrak `hamka-3-106-110.txt`, posisi relatif terhadap awal ekstrak): segmen 106 memuat 884 (kar 495179, header "884 Tafsir Al-Azhar"); segmen 107 memuat 0 marker; segmen 108 memuat 885 (kar 498138, header "(Ayat 109) 885"); segmen 109 memuat 886 (kar 500236, header "886 Tafsir Al-Azhar"); segmen 110 memuat 887 (kar 502453) s.d. 892 (kar 514953, header "892 Tafsir Al-Azhar"). Halaman 884 dipakai bersama oleh 3:106 (ekor) dan 3:107 (awal); halaman 885 dipakai bersama oleh 3:107 (ekor), 3:108, dan 3:109 (awal); halaman 886 dipakai bersama oleh 3:109 (ekor) dan 3:110 (awal) — halaman yang sama memuat dua ayat, seperti pola sebelumnya.

### §5.2 — Al-Mishbah (Quraish Shihab) — SEIMBANG (5/5)

**Temuan utama rentang ini: Mishbah SEIMBANG — 5/5 penuh, tidak ada yang KOSONG.** Berkas `mishbah2.txt` memuat blok "AYAT 106" (raw 409891–412483, baris 9058 s.d. AYAT 107 baris 9120), blok "AYAT 107" (raw 412483–417932, baris 9120 s.d. AYAT 108-109 baris 9251 — **header AYAT 107 berulang di tengah blok pada raw 414673, disertai duplikasi 661 kar ekor blok 106** — lihat §5.2.2), blok "AYAT 108-109" gabungan (raw 417932–422486, baris 9251 s.d. AYAT 110 baris 9349), dan blok "AYAT 110" (raw 422486–429302, baris 9349 s.d. AYAT 115) — **ekor blok AYAT 110 membahas *yusāriʿūna fī l-khayrāt* (3:114)**; **tidak ada penanda AYAT 111, AYAT 112, AYAT 113, atau AYAT 114** di wilayah Ali 'Imran berkas itu (0 kemunculan masing-masing) — lihat §5.2.2 dan D-3770. Berkas `mishbah2_pdftotext.txt` memuat blok AYAT 106 (1 kemunculan), AYAT 107 (1 kemunculan), dan AYAT 108 (1 kemunculan) di wilayah Ali 'Imran; **AYAT 109, AYAT 110, dan AYAT 111 TIDAK ADA di pdftotext** (0 kemunculan) — pdftotext bukan saksi pengganti untuk 3:109–3:110. Salinan kedua di `mishbah2.txt` (offset ±1,2 jt) adalah **Surah an-Nisa'**, bukan Ali 'Imran — jangan dipakai (sama seperti dossier sebelumnya).

#### §5.2.1 — Ringkasan isi Mishbah per ayat (kata-kata sendiri)

**3:106 — hari Kiamat: wajah putih berseri, wajah hitam muram; kufur sesudah iman.** Mishbah membaca ayat ini: janji tentang nikmat yang besar dan kekal serta siksa yang pedih dan abadi yang disinggung pada ayat yang lalu akan diperoleh dan dialami pada hari tertentu, yaitu hari Kiamat, yang tidak satu makhluk pun mengetahui kapan datangnya — di waktu itu ada banyak muka yang putih berseri ceria sebagai dampak amal-amal kebajikan mereka di dunia, dan banyak pula muka yang hitam muram akibat kedurhakaan mereka. Adapun orang-orang yang hitam muram mukanya, kepada mereka dikatakan: "Kenapa kamu kafir — yakni melakukan aktivitas yang bertentangan dengan tuntunan agama — sesudah kamu beriman, yakni sesudah datang kepada kamu keterangan-keterangan yang jelas, baik melalui para nabi dan rasul maupun bukti-bukti empiris dalam kehidupan nyata, dan sesudah kamu dilengkapi dengan fitrah suci sejak kelahiran kamu? Atau mengapa kamu mengingkari ajaran yang dibawa oleh Nabi Muhammad saw. sesudah kamu beriman kepada apa yang dibawa oleh Musa dan 'Isa as.? Sebenarnya tidak ada alasan bagi kalian untuk kafir dan melanggar; karena itu rasakanlah azab yang pedih lagi besar yang telah diancamkan kepada kalian sewaktu kalian hidup di dunia disebabkan kekafiran kamu itu." Ada juga ulama — antara lain Syekh Muhammad 'Abduh — yang memahami "Kenapa kamu kafir sesudah kamu beriman" dalam arti mengapa kamu bercerai-berai sesudah bersatu; pendapat ini cukup beralasan melihat sebab turunnya ayat, apalagi jika dipahami bahwa istilah kufur dalam bahasa al-Qur'an adalah segala sesuatu yang bertentangan dengan tujuan agama, dan tentu saja salah satu tujuan agama adalah persatuan dan tidak bercerai-berai (lihat §5.8, D-3764). Tentu saja, putih dan hitamnya wajah di sini bukan dalam pengertian warna kulit sebagaimana halnya di dunia ini, tetapi ia berarti kegembiraan dan kesedihan, keceriaan dan kesengsaraan; atas dasar itu pula kita tidak dapat berkata bahwa ayat ini sama sekali tidak merendahkan orang-orang yang berkulit hitam, karena hitam dan putihnya warna kulit ditetapkan Allah masing-masing untuk kepentingan makhluk itu sendiri, antara lain agar dia dapat beradaptasi dengan lingkungan di mana dia atau nenek moyangnya lahir. Derau OCR pada blok ini: kepala rusak (±150 kar), "bilam" (= hitam), "kajir" (= kafir), "avab" (= azab), "bari" (= hari), "kedurhakaanya" (= kedurhakaannya), "Kelompok V ayat 107" header halaman.

**3:107 — rahmat Allah: surga semata-mata karena rahmat, bukan amal.** Mishbah membaca ayat ini: sebagaimana kebiasaan al-Qur'an merangkaikan sesuatu dengan lawannya, maka di sini hal demikian terjadi pula — setelah menjelaskan tentang penghuni neraka dan yang wajar mendapat murka, maka dijelaskan penghuni surga yang beruntung memperoleh rahmat. Didahulukannya penjelasan tentang keadaan mereka yang muram wajahnya atas yang cerah, walaupun yang disebut terlebih dahulu pada ayat 106 adalah mereka yang ceria dan cerah wajahnya, adalah disebabkan karena ayat-ayat ini turun dalam konteks kecaman kepada sekelompok Ahl al-Kitab yang sesat lagi berusaha menyesatkan dan memecah-belah kaum Muslimin; karena itu mendahulukan ancaman buat mereka lebih wajar dan lebih penting (lihat §5.8). Di sisi lain, mendahulukan penyebutan yang berseri wajahnya pada ayat 106 dan mengakhiri penjelasannya pada ayat 107 tentang mereka memberi kesan yang mendalam lagi menggembirakan bagi mereka yang taat sejak awal hingga akhir. Kalimat *raḥmat Allāh* yang disebut oleh ayat di atas dipahami oleh sementara ulama dalam arti surga, dan penamaan surga dengan kata rahmat adalah untuk mengisyaratkan bahwa perolehan surga semata-mata karena rahmat Allah, bukan hasil dari amal kebajikan manusia; dalam konteks ini Nabi Muhammad saw. bersabda: "Tidak seorang pun di antara kamu yang masuk surga karena amalnya" — para sahabat bertanya: "Walau engkau wahai Rasul Allah?" Beliau menjawab: "Walau aku (pun tidak akan masuk surga) kecuali jika Allah melimpahkan rahmat-Nya kepadaku" (HR. Ahmad dan Muslim — lihat D-3765). Syekh Mutawalli asy-Sya'rawi memahami kata rahmat Allah di atas dalam arti yang lebih luas dari surga: surga adalah sebagian dari rahmat Allah, bukan semua rahmat-Nya; surga adalah sesuatu yang diciptakan Allah, ia pernah tiada, dan ia kekal karena dikekalkan Allah, sedang rahmat Allah adalah sifat yang "melekat" pada Dzat-Nya, tidak berawal dan tidak pula berakhir; jika demikian, rahmat Allah jauh lebih luas dari surga-Nya; dengan rahmat-Nya seseorang dapat meraih ridha-Nya, bahkan dapat melihat wajah-Nya (lihat D-3766). Mereka yang berseri-seri wajahnya itu dilukiskan oleh ayat ini sebagai berada di dalam wadah rahmat, sebagaimana dipahami dari kata *fī* (di dalam), dan yang berada di dalam rahmat Allah akan kekal selama-lamanya di sana, tidak ada satu sisi atau segi kehidupannya yang keluar dari rahmat Allah swt. Ayat di atas mengandung penegasan tentang kekekalan penghuni surga, tetapi ketika berbicara tentang mereka yang muram wajahnya, kata kekekalan tidak disinggung sedikit pun — ini bukan saja karena sudah ada ayat lain yang menyinggung tentang kekekalan itu seperti firman-Nya: "Sesungguhnya orang-orang kafir, yakni Ahl al-Kitab dan orang-orang musyrik (akan masuk) ke neraka Jahannam; mereka kekal di dalamnya. Mereka itu adalah seburuk-buruk makhluk" (QS. al-Bayyinah [98]: 6) — bukan saja karena itu, tetapi juga untuk membuka pintu dan memberi mereka peluang bertaubat guna mendapatkan rahmat Allah itu. Derau OCR pada blok ini: kepala rusak (±60 kar pada kedua kepala), "Misa" (= Musa), "mengakhin" (= mengakhiri), "kafena" (= karena), "1a" (= ia), "Kelompok V ayat 107/108-109" header halaman; **duplikasi 661 kar** (lihat §5.2.2).

**3:108–3:109 — *tilāwah* vs *qirā'ah*; tiga alasan penganiayaan mustahil bagi Allah.** Mishbah membaca kedua ayat ini sebagai penutup penjelasan yang baru saja disampaikan: setelah jelas uraian-uraian yang lalu — baik yang berkaitan dengan keesaan Allah, kecaman terhadap mereka yang durhaka, maupun petunjuk dan bimbingan kepada mereka yang taat, antara lain keharusan mati dalam keadaan Islam, pentingnya persatuan dan kesatuan — maka ayat ini menutup penjelasan itu dengan menggunakan kata yang menunjuk sesuatu yang jauh (*tilka*) — padahal boleh jadi ada yang berkata sebaiknya ditunjuk dengan isyarat dekat, karena penjelasan-penjelasan tersebut belum lama disampaikan — tetapi guna menunjuk ketinggian dan keagungan ayat-ayat tersebut, ayat ini menggunakan *tilka* untuk menunjuknya, bahkan menisbahkannya kepada Tuhan yang ditunjuk pula dengan nama-Nya yang teragung, Allah: itulah ayat-ayat Allah. Bukan hanya itu yang menunjukkan keagungan ayat-ayat tersebut: kata *natlūhā* ("Kami bacakan") yang menggunakan bentuk jamak yang pelakunya adalah Allah Yang Maha Esa itu juga mengandung arti pengagungan, di samping mengisyaratkan bahwa ada keterlibatan selain-Nya dalam pembacaan itu — dalam hal ini adalah malaikat Jibril as.; malaikat itulah yang membacakan kepada Nabi Muhammad saw. (lihat §5.7). Kata *natlūhā* terambil dari kata *talā* yang antara lain berarti membaca; Syekh Muhammad ath-Thahir Ibn 'Asyur dalam tafsirnya *at-Tahrir wa at-Tanwir* mengemukakan bahwa *tilāwah* adalah mengulangi suatu ucapan dengan maksud menyampaikannya sesuai redaksinya — ia sama dengan *qirā'ah*, hanya saja yang kedua ini khusus untuk mengulangi suatu pembicaraan yang tertulis. Hemat penulis, pembedaan tersebut kurang tepat, karena di dalam al-Qur'an sekian banyak ayat yang menggunakan kata *qirā'ah* dalam berbagai bentuknya, tetapi objeknya bukan sesuatu yang tertulis; bahkan perintah *iqra'* yang ditujukan kepada Nabi Muhammad saw. juga bukannya perintah membaca dari satu teks tertulis, karena malaikat Jibril as. ketika itu tidak membawa naskah tertulis; hemat penulis, kata *tilāwah* digunakan al-Qur'an untuk suatu bacaan yang bersifat hak dan benar — dan di sinilah letak pengagungan itu — sedang kata *qirā'ah* objeknya bersifat umum, yakni apa saja yang dapat dibaca, baik tertulis maupun tidak, dan baik yang dibaca itu isinya hak dan benar maupun bukan. Sabda Rasul saw. yang menyatakan bahwa "tidak sah shalat bagi yang tidak membaca al-Fatihah" menunjukkan bahwa membaca bisa juga dalam arti mengucapkan sesuatu berdasarkan ingatan (lihat D-3767). Apa yang dibacakan itu — yakni redaksi dan kandungan ayat-ayat yang telah dikemukakan sebelum ayat ini — adalah sesuatu yang hak; membacakannya pun dengan hak dan benar, tidak ada sedikit pun kebohongan di dalamnya, tidak ada penganiayaan dan tidak ada juga sesuatu yang bukan pada tempatnya. Demikian sekali lagi ditekankan tentang kebenaran dan hak, tapi kali ini antara lain untuk mengantar pernyataan "dan tidaklah Allah berkehendak menganiaya (siapa pun) di seluruh alam". Bagaimana mungkin Allah menghendaki ada penganiayaan, padahal milik Allahlah segala apa yang di langit dan segala apa yang di bumi, dan hanya kepada Allah — tidak kepada selain-Nya — dikembalikan segala urusan? Berkehendak menganiaya sedikit pun tidak, apalagi melaksanakannya — ini membuktikan bahwa Allah Maha Adil, Maha Bijaksana. Ada tiga alasan yang dikemukakan di sini, mengapa penganiayaan itu tidak mungkin terjadi walau sedikit pun: pertama, yang menganiaya adalah yang memiliki kebutuhan yang tidak dapat dipenuhinya, dan ini tidak menyentuh Allah, karena Allah Tuhan Yang Maha Esa itu tidak membutuhkan sesuatu; kedua, yang menganiaya adalah yang mengambil hak pihak lain, ini pun tidak mungkin terjadi bagi Allah, karena apa yang ada di alam raya adalah milik-Nya; ketiga, segala sesuatu kembali dan diputuskan oleh-Nya, karena hanya kepada Allah dikembalikan segala urusan. Jika demikian, penganiayaan tidak mungkin terjadi dari Allah swt. Derau OCR pada blok ini: kepala rusak (±150 kar), "a kana ha" (= *natlūhā*), "pak" (= hak), "fx" (= *tilka*), "natlahd/natiihd" (= *natlūhā*), "gira'uh/gzrd'at" (= *qirā'ah*), "liliwah" (= *tilāwah*), "banya" (= hanya), "Kelompok V ayat 108-109/110" header halaman.

**3:110 — sebaik-baik umat: *kuntum*, *ummah*, dan dua sabda tentang generasi.** Mishbah membaca ayat ini: setelah menjelaskan kewajiban berdakwah atas umat Islam pada ayat 104, persatuan dan kesatuan mereka yang dituntut, kini dikemukakan bahwa kewajiban itu dan tuntutan itu pada hakikatnya lahir dari kedudukan mereka sebagai sebaik-baik umat — tidak dapat mereka pertahankan (kedudukan itu) kecuali dengan sifat-sifat itu. Kamu — wahai seluruh umat Muhammad dari generasi ke generasi berikutnya — sejak dahulu dalam pengetahuan Allah adalah umat yang terbaik karena adanya sifat-sifat yang menghiasi diri kalian: umat yang dikeluarkan, yakni diwujudkan dan dinampakkan untuk manusia seluruhnya sejak Adam hingga akhir zaman — ini karena kalian adalah umat yang terus-menerus tanpa bosan menyuruh kepada yang ma'ruf, yakni apa yang dinilai baik oleh masyarakat selama sejalan dengan nilai-nilai Ilahi, dan mencegah yang munkar, yakni yang bertentangan dengan nilai-nilai luhur, pencegahan yang sampai pada batas menggunakan kekuatan, dan karena kalian beriman kepada Allah dengan iman yang benar, sehingga atas dasarnya kalian percaya dan mengamalkan tuntunan-Nya dan tuntunan Rasul-Nya, serta melakukan amr ma'ruf dan nahi munkar itu sesuai dengan cara dan kandungan yang diajarkannya. Inilah yang menjadikan kalian meraih kebajikan; tapi jangan duga Allah pilih kasih, sebab sekiranya Ahl al-Kitab — yakni orang Yahudi dan Nasrani — beriman sebagaimana keimanan kalian dan mereka tidak bercerai-berai, tentulah itu baik juga bagi mereka; di antara mereka ada yang beriman sebagaimana iman kalian, sehingga dengan demikian mereka pun meraih kebajikan itu dan menjadi pula bagian dari sebaik-baik umat, tetapi jumlah mereka tidak banyak — kebanyakan mereka adalah orang-orang yang fasik, yakni keluar dari ketaatan kepada tuntunan-tuntunan Allah swt. Kata *kuntum* yang digunakan ayat di atas ada yang memahaminya sebagai kata kerja yang sempurna (*kāna tāmmah*), sehingga ia diartikan wujud, yakni kamu wujud dalam keadaan sebaik-baik umat; ada juga yang memahaminya dalam arti kata kerja yang tidak sempurna (*kāna nāqiṣah*), dan dengan demikian ia mengandung makna wujudnya sesuatu pada masa lampau tanpa diketahui kapan itu terjadi dan tidak juga mengandung isyarat bahwa ia pernah tidak ada atau suatu ketika akan tiada; jika demikian, maka ayat ini berarti kamu dahulu dalam ilmu Allah adalah sebaik-baik umat. Bagaimana pada masa Nabi saw.? Kuat dugaan bahwa demikian itulah keadaan mereka. Nah, bagaimana generasi sesudah mereka atau generasi sekarang? Tidak disinggung — boleh jadi lebih buruk, boleh jadi juga lebih baik. Nabi Muhammad saw. bersabda: "Sebaik-baik generasi adalah generasiku, kemudian disusul dengan generasi berikutnya, lalu disusul lagi dengan generasi berikutnya…" Tetapi di kali lain beliau bersabda: "Umatku bagaikan hujan, tidak diketahui, awalnya, pertengahannya atau akhirnyakah yang baik" (lihat D-3768). Ayat di atas menggunakan kata *ummah*; kata ini digunakan untuk menunjuk semua kelompok yang dihimpun oleh sesuatu, seperti apa yang sama, waktu atau tempat yang sama, baik penghimpunannya secara terpaksa maupun atas kehendak mereka — demikian ar-Raghib dalam *al-Mufradat fī Gharīb al-Qur'an*; bahkan al-Qur'an dan hadis tidak membatasi pengertian umat hanya pada kelompok manusia: "Tidak satu burung pun yang terbang dengan kedua sayapnya kecuali umat-umat juga seperti kamu" (QS. al-An'am [6]: 38); "Semut yang berkeliaran, juga umat dari umat-umat Tuhan" (HR. Muslim) — ikatan persamaan apa pun yang menyatukan makhluk hidup — manusia atau binatang — seperti jenis, bangsa, suku, agama, ideologi, waktu, tempat dan sebagainya, maka ikatan itu telah melahirkan satu umat, dan dengan demikian seluruh anggotanya adalah bersaudara (lihat D-3769). Sungguh indah, luwes, dan lentur kata ini, sehingga dapat mencakup aneka makna, dan dengan demikian dapat menampung — dalam kebersamaannya — aneka perbedaan. Dalam kata *ummah* terselip makna-makna yang dalam. Ekor blok membahas *yusāriʿūna fī l-khayrāt* — "bersegera mengerjakan pelbagai kebajikan, bukannya bersegera kepada (mengerjakan) pelbagai kebajikan, seperti sementara penerjemah menerjemahkannya" — pilihan penulis itu disebabkan karena ayat ini tidak menggunakan kata *ilā* yang berarti menuju ke, tetapi ayat ini menggunakan kata *fī* yang berarti berada di dalam; ini memberi kesan bahwa sejak semula mereka telah berada di dalam koridor atau wadah kebajikan; mereka berpindah dari satu kebajikan kepada kebajikan yang lain, karena mereka telah berada di dalamnya, bukan berada di luar koridor itu. Al-Qur'an seringkali menggunakan istilah semacam termasuk orang-orang yang saleh, atau termasuk orang-orang mukmin, dan lain-lain, yang menggambarkan seseorang masuk dalam satu kelompok — Nabi Sulaiman misalnya bermohon "Masukkanlah aku dengan rahmat-Mu ke dalam kelompok orang-orang saleh" (QS. an-Naml [27]: 19); Allah juga menginformasikan tentang Nabi Idris, Isma'il, Zulkifli as. bahwa "Kami masukkan mereka ke dalam rahmat, sesungguhnya mereka termasuk orang-orang yang saleh" (QS. al-Anbiya' [21]: 86). Ungkapan semacam ini dinilai oleh para ulama lebih baik dan lebih tinggi kualitasnya daripada menyatakan dia adalah orang saleh atau orang mukmin, karena: pertama, masuknya seseorang dalam kelompok pilihan menunjukkan kemantapan dan kepiawaiannya dalam persoalan atau sifat yang menandai kelompok itu; kedua, untuk menggambarkan sikap kebersamaan, yang merupakan ciri ajaran Ilahi — yang masuk dalam satu kelompok, berarti ia tidak sendiri, tetapi bersama semua anggota kelompok itu, dan seperti diketahui bantuan Allah dianugerahkan-Nya kepada yang berjamaah, dan serigala tidak menerkam kecuali domba yang sendirian — demikian dua sabda Nabi Muhammad saw. (lihat D-3770 — ekor blok ini membahas 3:114). Derau OCR pada blok ini: kepala rusak (±150 kar), "berjamuah" (= berjamaah), "Kelompok V ayat 110/115" header halaman.

#### §5.2.2 — Asal dan keadaan blok Mishbah

| Ayat | Berkas | Keadaan | Panjang (norm) |
|---|---|---|---|
| 3:106 | `mishbah2.txt` blok AYAT 106 | penuh; kepala rusak ±150 kar | 2.523 kar |
| 3:107 | `mishbah2.txt` blok AYAT 107 | penuh; **header AYAT 107 berulang di tengah blok (raw 414673) + duplikasi 661 kar ekor blok 106** (lihat di bawah); kepala rusak ±60 kar pada kedua kepala | 5.311 kar (mentah; isi unik ≈ 4.465 kar) |
| 3:108–3:109 | `mishbah2.txt` blok AYAT 108-109 | **gabungan 108-109, tidak dapat dipisah**; kepala rusak ±150 kar | 4.449 kar (blok penuh) |
| 3:110 | `mishbah2.txt` blok AYAT 110 | penuh; kepala rusak ±150 kar; **ekor membahas *yusāriʿūna fī l-khayrāt* (3:114)** | 6.663 kar |

Folio: AYAT 106 baris 9058 ≈ folio 163,72; AYAT 107 baris 9120 ≈ 164,87; AYAT 108-109 baris 9251 ≈ 167,30; AYAT 110 baris 9349 ≈ 169,12 — menurut kalibrasi lama (inferensi — DRAF; D8 TAHAN DRAF — kalibrasi folio Mishbah perlu ditinjau ulang, lihat §9.2 butir 12 dossier 3:101–105). Nomor halaman tercetak pdftotext (157 untuk 3:96, lihat dossier 3:91–95 §5.2.2) mengisyaratkan kalibrasi itu mungkin rendah ±8–10 — konsisten dengan temuan sebelumnya. `mishbah2_pdftotext.txt` memuat AYAT 106 (1 kemunculan), AYAT 107 (1 kemunculan), dan AYAT 108 (1 kemunculan) di wilayah Ali 'Imran, tetapi **AYAT 109, AYAT 110, dan AYAT 111 TIDAK ADA di pdftotext** (0 kemunculan) — pdftotext bukan saksi pengganti untuk 3:109–3:110.

**Duplikasi di dalam blok AYAT 107 (temuan baru).** Blok AYAT 107 (raw 412483–417932, norm 5.311 kar) memuat dua anomali yang saling menguatkan: (1) header "AYAT 107" berulang di tengah blok pada raw 414673, disertai pengulangan kutipan ayat 3:107 ("Adapun orang-orang yang putih berseri mukanya…") dan pengulangan kalimat pembuka komentar ("Sebagaimana kebiasaan al-Qur'an merangkaikan sesuatu dengan lawannya…"); (2) ekor bagian pertama blok itu (sebelum header berulang) memuat **661 kar yang identik kata-per-kata dengan ekor blok AYAT 106** — dari "…tidak dapat berkata bahwa ayat ini sama sekali tidak merendahkan orang-orang yang berkulit hitam…" s.d. "…agar dia dapat beradaptasi dengan lingkungan di mana dia atau nenek moyangnya lahir." (diperiksa programatis: sufiks bersama 661 kar). Kedua anomali itu **juga hadir di `mishbah2_pdftotext.txt`** (blok AYAT 107 pdftotext, norm 5.339 kar, memuat pengulangan header "A YA T 107" + kutipan yang sama di tengah blok, dan memuat kalimat adaptasi kulit itu) — jadi ini bukan galat OCR lab, melainkan duplikasi yang sudah ada di sumber cetak/ekstrak. Isi unik blok AYAT 107 ≈ 4.465 kar (5.311 − 661 duplikat − ~185 header/kutipan berulang). Dicatat DRAF (D-3783).

**Tidak ada penanda AYAT 111–114 (temuan untuk rentang berikutnya).** Di wilayah Ali 'Imran `mishbah2.txt`, penanda AYAT 111, AYAT 112, AYAT 113, dan AYAT 114 masing-masing **0 kemunculan**; penanda berikutnya sesudah AYAT 110 (raw 422486) adalah AYAT 115 (raw 429302). Blok AYAT 110 (6.663 kar) berlanjut membahas *yusāriʿūna fī l-khayrāt* (3:114:9) di ekornya — jadi komentar 3:111–114 (bila ada) tertanam di dalam blok AYAT 110 tanpa penanda tersendiri, atau blok ini adalah gabungan 110–114. **Tidak diputus di sini** — diteruskan sebagai temuan untuk dossier 3:111–115 (D-3770, D-3784).

### §5.3 — Kemenag Tahlili (surahquran + equran) — 5/5

**Surahquran (Tafsir Al-tahlili):** 3:106 = 495 kar; 3:107 = 194 kar; 3:108 = 326 kar; 3:109 = 368 kar; 3:110 = 2.368 kar — **total 3.751 kar**. **Equran (teks mentah):** 3:106 = 494 kar; 3:107 = 194 kar; 3:108 = 322 kar; 3:109 = 368 kar; 3:110 = 2.161 kar — **total 3.539 kar**.

**Pola equran menghilangkan matn Arab — SATU kali rentang ini (3:110):**

- **3:106:** selisih 1 kar — artefak saja (kutip `"` di equran vs `“ ”` di surahquran). Tidak ada matn Arab yang hilang (Arab 0 di kedua versi).
- **3:107:** norm-equal.
- **3:108:** selisih 4 kar — artefak saja (tanda kutip pembuka `“ ` di surahquran vs tanpa kutip di equran + `”` di ujung). Tidak ada matn Arab yang hilang (Arab 0 di kedua versi).
- **3:109:** norm-equal.
- **3:110:** selisih 207 kar — **bukan artefak: equran menghilangkan 182 huruf Arab** yang ada di surahquran, yaitu kutipan ayat QS 49:15 beserta nomor ayatnya (١٥) dan nama surah "الحجرٰت" (al-Ḥujurāt) — "اِنَّمَا الْمُؤْمِنُوْنَ الَّذِيْنَ اٰمَنُوْا بِاللّٰهِ وَرَسُوْلِهٖ ثُمَّ لَمْ يَرْتَابُوْا وَجَاهَدُوْا بِاَمْوَالِهِمْ وَاَنْفُسِهِمْ فِيْ سَبِيْلِ اللّٰهِ ۗ اُولٰۤىِٕكَ هُمُ الصّٰدِقُوْنَ ١٥ ( الحجرٰت )". Di equran, terjemahan ayat itu tetap ada ("Sesungguhnya orang-orang mukmin yang sebenarnya adalah mereka yang beriman kepada Allah dan Rasul-Nya…") tetapi matn Arabnya hilang. **Pola equran-menghilangkan-matn-Arab MUNCUL 1 kali rentang ini — tahlili yang dikutip di dossier ini adalah versi surahquran** (lengkap), bukan equran (lihat D-3774).

#### Ringkasan isi tahlili per ayat (kata-kata sendiri)

**3:106 — dua golongan tampak perbedaannya pada hari kiamat.** Tahlili membaca ayat ini: ayat ini menggambarkan bagaimana kedua golongan tampak perbedaannya pada hari kiamat — yang pertama golongan mukmin, wajahnya putih bersih bersinar; yang kedua, golongan kafir dari Ahli Kitab dan munafik, terlihat muram dan hitam mukanya karena melihat azab yang disediakan Allah untuknya. Di samping mereka menerima azab yang menimpa badannya, ditambah pula dengan cercaan dari Allah dengan ucapan: "Kenapa kamu kafir sesudah beriman? Karena itu rasakanlah azab Kami disebabkan kekafiranmu itu."

**3:107 — mukmin dalam rahmat Allah, yaitu surga.** Tahlili membaca ayat ini: adapun orang-orang mukmin, mereka berada dalam rahmat Allah, yaitu surga yang penuh dengan nikmat dan kesenangan, sehingga tampak tanda kebahagiaan pada mukanya yang putih bersih dan berseri-seri.

**3:108 — balasan sesuai tingkah laku; Allah tidak menganiaya.** Tahlili membaca ayat ini: itulah ayat-ayat Allah yang telah dibacakan dengan benar, dan setiap orang akan menerima balasan sesuai dengan tingkah lakunya di dunia; dan Allah sekali-kali tidak berkehendak untuk menganiaya hamba-hamba-Nya, sebab Dia Mahakaya dan Mahaadil, dapat melaksanakan kehendak-Nya yang sempurna tidak tergantung kepada siapa pun.

**3:109 — seluruh alam milik Allah; urusan kembali kepada-Nya.** Tahlili membaca ayat ini: di samping itu seluruh benda-benda alam, baik kategori planet maupun bintang-bintang yang jumlahnya sangat banyak, adalah kepunyaan Allah; Dia mempunyai wewenang sepenuhnya untuk mengatur segala isinya dengan kebijaksanaan, tanpa harus mempertanggungjawabkan kepada siapa pun, karena Dialah Maha Pencipta alam semesta, dan kepada-Nya pula seluruh urusan akan dikembalikan.

**3:110 — dorongan memelihara dua sifat; umat terbaik di masa Nabi.** Tahlili membaca ayat ini sebagai dorongan kepada kaum mukminin agar tetap memelihara sifat-sifat utama itu dan agar mereka tetap mempunyai semangat yang tinggi: umat yang paling baik di dunia adalah umat yang mempunyai dua macam sifat, yaitu mengajak kebaikan serta mencegah kemungkaran, dan senantiasa beriman kepada Allah. Semua sifat itu telah dimiliki oleh kaum Muslimin pada masa Nabi dan telah menjadi darah daging dalam diri mereka, karena itu mereka menjadi kuat dan jaya; dalam waktu yang singkat mereka telah dapat menjadikan seluruh tanah Arab tunduk dan patuh di bawah naungan Islam, hidup aman dan tenteram di bawah panji-panji keadilan, padahal mereka sebelumnya adalah umat yang berpecah-belah, selalu berada dalam suasana kacau dan saling berperang antara sesama mereka (lihat D-3773). Ini adalah berkat keteguhan iman dan kepatuhan mereka menjalankan ajaran agama, dan berkat ketabahan dan keuletan mereka menegakkan amar makruf dan mencegah kemungkaran. Iman yang mendalam di hati mereka selalu mendorong untuk berjihad dan berjuang untuk menegakkan kebenaran dan keadilan, sebagaimana tersebut dalam firman Allah (QS 49:15): "Sesungguhnya orang-orang mukmin yang sebenarnya adalah mereka yang beriman kepada Allah dan Rasul-Nya, kemudian mereka tidak ragu-ragu dan mereka berjihad dengan harta dan jiwanya di jalan Allah. Mereka itulah orang-orang yang benar." Jadi ada dua syarat untuk menjadi umat terbaik di dunia, sebagaimana diterangkan dalam ayat ini: pertama, iman yang kuat, dan kedua, menegakkan amar makruf dan mencegah kemungkaran. Maka setiap umat yang memiliki kedua sifat ini pasti umat itu jaya dan mulia, dan apabila kedua hal itu diabaikan dan tidak dipedulikan lagi, maka tidak dapat disesalkan bila umat itu jatuh ke lembah kemelaratan. Ahli Kitab itu jika beriman tentulah lebih baik bagi mereka; tetapi sedikit sekali di antara mereka yang beriman, seperti Abdullah bin Salam dan kawan-kawannya, dan kebanyakan mereka adalah orang fasik — tidak mau beriman; mereka percaya kepada sebagian kitab suci dan kafir kepada sebagiannya yang lain, atau mereka percaya kepada sebagian rasul seperti Musa dan Isa dan kafir kepada Nabi Muhammad saw.

### §5.4 — Kemenag ringkas vs Wajiz — verbatim 5/5; F-334: 2 8-gram bersama pada 3:108

**Ringkas (qurano):** 3:106 = 813 kar; 3:107 = 381 kar; 3:108 = 986 kar; 3:109 = 349 kar; 3:110 = 1.149 kar — **total 3.678 kar**. **Wajiz (surahquran):** 3:106 = 813 kar; 3:107 = 381 kar; 3:108 = 986 kar; 3:109 = 349 kar; 3:110 = 1.149 kar — **total 3.678 kar**. **Ringkas = Wajiz verbatim 5/5** — 3:107 dan 3:109 sama-norm persis; 3:106, 3:108, 3:110 hanya artefak kutip/spasi (lihat di bawah). Tidak ada selisih isi pada rentang ini.

- **3:106 — verbatim modulo artefak.** Selisih hanya gaya kutip: `"` di qurano vs `“`/`”` di Wajiz (2 tempat).
- **3:108 — verbatim modulo artefak.** Selisih hanya gaya kutip: `'` di qurano vs `’` di Wajiz (1 tempat).
- **3:110 — verbatim modulo artefak.** Selisih hanya spasi: `( umat Islam )` di Wajiz vs `(umat Islam)` di qurano; `fasik ,` di qurano vs `fasik,` di Wajiz; `k-baik` vs `-baik` (pemenggalan baris).

**Pola ringkas–Mishbah (F-334): 2 8-gram bersama pada 3:108 — temuan baru (D-3781).** Kedua 8-gram itu adalah dua jendela yang tumpang-tindih dari **satu frasa 9 kata**: "keharusan mati dalam keadaan Islam, pentingnya persatuan dan kesatuan" — muncul di Wajiz 3:108 ("…petunjuk kepada orang yang beriman yaitu keharusan mati dalam keadaan Islam, pentingnya persatuan dan kesatuan, serta perbedaan nasib orang kafir dan orang mukmin di akhirat…") dan di Mishbah blok 108-109 ("…antara lain keharusan mati dalam keadaan Islam, pentingnya persatuan dan kesatuan, maka ayat ini menutup penjelasan…"). **Adjudikasi tim (bukan putusan sepihak atas F-334):** frasa ini adalah rangkuman generik atas tema ayat 3:102–3:103 (mati dalam Islam; persatuan) yang dipakai kedua tafsir sebagai rekap ayat-ayat sebelumnya — bukan wording khas Mishbah yang disalin Wajiz (tidak ada kata atau susunan yang distintif; kedua teks memakai frasa itu sebagai daftar tema, bukan sebagai uraian). **Status F-334 sebagai temuan lab ("ringkas = Wajiz verbatim") TIDAK diubah di sini** — temuan dicatat dengan nomor D sendiri (D-3781) dan dieskalasi ke agen induk/koordinator untuk adjudikasi. Perbandingan dengan rentang sebelumnya: 3:101–105 = 0/5 mentah; rentang ini = 2 8-gram pada 1 dari 5 ayat.

#### Ringkasan isi Wajiz per ayat (kata-kata sendiri)

**3:106 — perbedaan keadaan mukmin dan kafir pada hari kiamat.** Wajiz membaca ayat ini sebagai gambaran perbedaan keadaan orang yang beriman dan orang kafir pada hari kiamat: pada hari itu ada wajah yang putih berseri dan tampak sinar kebahagiaan dan kesenangan mereka karena pahala dari amal kebajikan mereka selama hidup di dunia — itulah wajah orang-orang yang beriman kepada Allah dan Rasul-rasul-Nya; dan ada pula wajah yang hitam muram dan tampak rasa kesedihan, penyesalan dan kehinaan — itulah wajah orang-orang kafir dan mendustakan rasul-rasul-Nya. Adapun orang-orang yang berwajah hitam muram, kepada mereka dikatakan: "Mengapa kamu kafir, murtad, setelah beriman, yaitu setelah datang penjelasan yang nyata, baik melalui rasul maupun kitab yang diturunkan Allah dan juga tanda-tanda kebesaran Allah di alam raya? Karena itu, rasakanlah azab yang pedih disebabkan dosa kekafiranmu itu."

**3:107 — kegembiraan ahli surga atas rahmat Allah.** Wajiz membaca ayat ini sebagai gambaran kegembiraan ahli surga atas rahmat Allah yang mereka terima: adapun orang-orang yang beriman dan ahli ibadah, mereka mendapatkan kebahagiaan dan berwajah putih berseri, mereka berada dalam rahmat Allah di surga, dengan berbagai kesenangan, keindahan, dan kedamaian; mereka kekal di dalamnya — itulah karunia Allah bagi mereka yang beriman dan menaati-Nya.

**3:108 — penutup penjelasan: ayat-ayat Allah dibacakan dengan benar.** Wajiz membaca ayat ini: setelah pada ayat-ayat sebelumnya Allah menguraikan tanda-tanda kekuasaan Allah, kecaman terhadap orang yang murtad dan kafir, petunjuk kepada orang yang beriman — yaitu keharusan mati dalam keadaan Islam, pentingnya persatuan dan kesatuan, serta perbedaan nasib orang kafir dan orang mukmin di akhirat — lalu dalam ayat ini Allah menutup penjelasan tersebut dengan menegaskan bahwa itulah ayat-ayat Allah, ketetapan suatu kebenaran yang tidak boleh diragukan, yang Kami bacakan melalui Malaikat Jibril kepada kamu dengan benar, wahai Nabi Muhammad; dan kamu harus berpegang teguh kepada Al-Qur'an dengan mengikuti petunjuk berupa perintah dan larangan agar mendapat kebahagiaan di dunia dan akhirat. Dengan perintah dan larangan tersebut Allah tidaklah berkehendak menzalimi siapa pun di seluruh alam, tetapi orang-orang kafir itulah yang menganiaya diri mereka sendiri dengan berpecah-belah dan berselisih tentang kebenaran ajaran agama, sehingga mereka pantas mendapat siksaan yang pedih.

**3:109 — Mahasuci Allah dari aniaya; perhitungan dan balasan.** Wajiz membaca ayat ini: Mahasuci Allah dari perbuatan aniaya, karena milik Allah-lah apa yang ada di langit dan apa yang ada di bumi; Allah Mahasempurna, Mahakaya, dan tidak memerlukan apa pun dari hamba-Nya; dan hanya kepada Allah segala urusan dikembalikan — kemudian Dia akan mengadakan perhitungan dan memberi pahala kepada orang yang taat dan menghukum orang yang zalim.

**3:110 — tiga faktor umat terbaik.** Wajiz membaca ayat ini: setelah Allah menjelaskan kewajiban berdakwah bagi umat Islam dan menjaga persatuan dan kesatuan, maka dalam ayat ini dijelaskan bahwa kewajiban tersebut dikarenakan kamu (umat Islam) adalah umat terbaik dan paling utama di sisi Allah yang dilahirkan, yaitu ditampakkan untuk seluruh umat manusia hingga akhir zaman, karena kamu menyuruh berbuat yang makruf, dan mencegah dari yang mungkar, dan beriman kepada Allah dengan iman yang benar, sehingga kalian menjalankan perintah-Nya dan menjauhi larangan-Nya serta beriman kepada rasul-rasul-Nya — itulah tiga faktor yang menjadi sebab umat Islam mendapat julukan umat terbaik. Sekiranya Ahli Kitab beriman sebagaimana umat Islam beriman, menyuruh yang makruf dan mencegah yang mungkar, serta tidak bercerai-berai dan berselisih tentang kebenaran ajaran agama Allah, tentulah itu lebih baik bagi mereka. Kenyataannya, di antara mereka ada yang beriman sebagaimana imannya umat Islam, sehingga sebagian kecil dari mereka ini pantas mendapat julukan sebaik-baik umat, namun kebanyakan mereka adalah orang-orang fasik — tidak mau mengikuti petunjuk dan tidak taat kepada Allah serta mengingkari syariat-Nya.

### §5.5 — Jalalayn dan Mokhtasar — 5/5

**Jalalayn (surahquran):** 3:106 = 424 kar; 3:107 = 173 kar; 3:108 = 229 kar; 3:109 = 156 kar; 3:110 = 451 kar — **total 1.433 kar**. **Mokhtasar (surahquran):** 3:106 = 643 kar; 3:107 = 195 kar; 3:108 = 337 kar; 3:109 = 295 kar; 3:110 = 896 kar — **total 2.366 kar**. Terjemahan Shihab (surahquran): 392/155/220/196/499 (total 1.462 kar). Terjemahan Muntakhab (surahquran): 394/156/221/197/500 (total 1.468 kar) — lihat D-1472 di §5.6.

#### Ringkasan isi Jalalayn per ayat (kata-kata sendiri)

**3:106 — hari kiamat; kafir sesudah ikrar.** Jalalayn membaca ayat ini secara harfiah: "(Ingatlah suatu hari di mana wajah-wajah ada yang menjadi putih berseri dan ada pula yang hitam legam)" — maksudnya pada hari kiamat. "(Adapun orang-orang yang wajahnya menjadi hitam)" — yakni orang-orang kafir — "maka mereka dilemparkan ke dalam neraka dan dikatakan kepada mereka sebagai celaan: 'Kenapa kamu kafir setelah beriman?'" — yaitu sewaktu pengambilan ikrar dulu (lihat D-3771). "(Maka rasailah siksa disebabkan kekafiranmu itu.)"

**3:107 — mukmin dalam rahmat Allah (surga), kekal.** Jalalayn membaca ayat ini secara harfiah: "(Adapun orang-orang yang wajahnya menjadi putih berseri)" — yakni orang-orang yang beriman — "(mereka berada dalam rahmat Allah)" — dalam surga-Nya — "(mereka kekal di dalamnya)."

**3:108 — ayat-ayat Allah dibacakan dengan benar; tanpa keaniayaan.** Jalalayn membaca ayat ini secara harfiah: "(Itulah)" — maksudnya ayat-ayat tadi — "(ayat-ayat Allah. Kami bacakan kepadamu)" — hai Muhammad — "(dengan benar, dan tiadalah Allah menghendaki keaniayaan bagi seluruh alam)" — misalnya dengan menjatuhkan hukuman pada mereka tanpa dosa.

**3:109 — milik Allah langit-bumi; kepada-Nya kembali urusan.** Jalalayn membaca ayat ini secara harfiah: "(Kepunyaan Allahlah segala yang di langit dan di bumi)" — baik sebagai milik maupun sebagai makhluk dan hamba — "(dan kepada Allah kembalinya segala urusan)."

**3:110 — sebaik-baik umat dalam ilmu Allah; Abdullah bin Salam.** Jalalayn membaca ayat ini secara harfiah: "(Adalah kamu)" — hai umat Muhammad dalam ilmu Allah swt. — "(sebaik-baik umat yang dikeluarkan)" — yang ditampilkan — "(buat manusia, menyuruh kepada yang makruf dan melarang dari yang mungkar serta beriman kepada Allah. Sekiranya Ahli Kitab beriman, adalah ia)" — yakni keimanan itu — "(lebih baik bagi mereka. Di antara mereka ada yang beriman)" — misalnya Abdullah bin Salam r.a. dan sahabat-sahabatnya (lihat D-3772) — "(tetapi kebanyakan mereka orang-orang yang fasik)" — kafir.

#### Ringkasan isi Mokhtasar per ayat (kata-kata sendiri)

**3:106 — azab besar pada hari kiamat; mengingkari ikrar tauhid.** Mokhtasar membaca ayat ini: azab yang besar itu akan menimpa mereka kelak di hari kiamat, yaitu ketika wajah orang-orang beriman tampak putih bersih karena kegembiraan dan kebahagiaan yang mereka rasakan, dan wajah orang-orang kafir menghitam karena kesedihan dan kesempitan. Dan kepada orang-orang yang wajahnya menghitam pada hari yang besar itu akan dikatakan: "Apakah kalian mengingkari perintah untuk mengesakan Allah dan melanggar janji-Nya yang Dia ambil dari kalian agar kalian tidak menyekutukan-Nya dengan sesuatu apa pun, setelah kalian membenarkan dan mengakuinya? Maka rasakanlah azab Allah yang telah Dia persiapkan untuk kalian disebabkan kekafiran kalian."

**3:107 — surga Na'im, kekal dalam kenikmatan.** Mokhtasar membaca ayat ini: sedangkan orang-orang yang wajahnya putih bersih, tempat mereka di dalam surga Na'im; mereka kekal di dalamnya untuk selama-lamanya dalam kenikmatan yang tidak akan hilang dan tidak akan berubah.

**3:108 — dibacakan dengan benar dan adil.** Mokhtasar membaca ayat ini: ayat-ayat yang berisi janji dan ancaman Allah itu Kami bacakan kepadamu — wahai Nabi — dengan benar dalam hal beritanya, dan adil dalam ketentuan hukumnya; dan Allah tidak menghendaki kezaliman terhadap siapa pun yang ada di alam semesta ini, bahkan Allah tidak akan menyiksa seseorang kecuali berdasarkan apa yang diperbuat oleh tangannya.

**3:109 — milik Allah dalam penciptaan dan perintah; kembali untuk dibalas.** Mokhtasar membaca ayat ini: hanya milik Allah — Ta'ālā — sajalah apa yang ada di langit dan apa yang ada di bumi dalam konteks penciptaan dan hak memberikan perintah; dan hanya kepada-Nya lah mereka akan dikembalikan kelak pada hari kiamat; kemudian Dia akan memberi mereka balasan yang setimpal dengan amal perbuatan mereka.

**3:110 — sebaik-baik umat dalam iman dan amal; Ahli Kitab yang beriman hanya sebagian kecil.** Mokhtasar membaca ayat ini: kalian, wahai umat Muhammad — ṣallallāhu 'alaihi wa sallam — adalah sebaik-baik umat yang Allah keluarkan untuk umat manusia dalam hal keimanan dan amal perbuatan; kalian adalah manusia yang paling bermanfaat bagi umat manusia; kalian menyuruh berbuat yang makruf yang dianjurkan oleh syariat dan dinilai baik oleh akal sehat; kalian juga melarang berbuat yang munkar yang dilarang oleh syariat dan dinilai buruk oleh akal sehat; dan kalian beriman kepada Allah dengan keimanan yang mantap dan dibuktikan dengan amal perbuatan. Sekiranya orang-orang Ahli Kitab dari kalangan Yahudi dan Nasrani itu beriman kepada Muhammad — ṣallallāhu 'alaihi wa sallam — niscaya hal itu akan lebih baik bagi mereka di dunia dan di akhirat; sebagian kecil dari Ahli Kitab percaya kepada agama yang dibawa oleh Muhammad — ṣallallāhu 'alaihi wa sallam — tetapi sebagian besar mereka keluar dari agama dan syariat Allah.

### §5.6 — D-1472 (Terjemahan Shihab vs Muntakhab) — 144/144 strong (normalizer diperluas 2026-12-01: +"!")

**D-1472 kini 144/144 strong (139+5)** — DIPUTUSKAN koordinator 2026-12-01: strong-normalizer diperluas untuk mengupas "!" di ujung (dossier 3:101–105 §9.2 butir 7); 3:106 yang semula tidak akan strong kini strong lewat "!" + `"` di ujung. Lima ayat rentang ini strong verbatim dengan normalizer yang diperluas. **Tidak ada selisih isi.** Riwayat: sebelum perluasan pertama, 132/134 strong; sesudah perluasan pertama 134/134; sebelum perluasan kedua 138/139; sesudah perluasan kedua 139/139; kini 144/144.

- **3:106** (Shihab 392 kar vs Muntakhab 394 kar): hanya 1 perbedaan — **`!"` di ujung Muntakhab saja** ("...kebahagiaan!\"" vs "...kebahagiaan") — artefak tepi yang sudah dikupas normalizer yang diperluas. Strong.
- **3:107** (Shihab 155 kar vs Muntakhab 156 kar): hanya 1 perbedaan — **"." di ujung Muntakhab saja** ("...di dalamnya." vs "...di dalamnya"). Strong.
- **3:108** (Shihab 220 kar vs Muntakhab 221 kar): hanya 1 perbedaan — **"." di ujung Muntakhab saja** ("...di seluruh alam." vs "...di seluruh alam"). Strong.
- **3:109** (Shihab 196 kar vs Muntakhab 197 kar): hanya 1 perbedaan — **"." di ujung Muntakhab saja** ("...dikembalikan." vs "...dikembalikan"). Strong.
- **3:110** (Shihab 499 kar vs Muntakhab 500 kar): hanya 3 perbedaan — (a) gaya kutip `’` (Shihab) vs `'` (Muntakhab) pada *al-Qur'ân* dan *'an* (2 tempat); (b) **"." di ujung Muntakhab saja** ("...syariat-Nya." vs "...syariat-Nya"). Strong.

(Perincian diff ada di `analisis-tafsir-3-106-110.txt` dan dihitung ulang sesi ini.)

### §5.7 — E8: ujaran malaikat 3:47 — TETAP TERBUKA s.d. 3:110

**"malaikat" (case-insensitive) = 3 di rentang ini; "Jibril" (case-insensitive) = 2** — semuanya di Mishbah blok AYAT 108-109: "…ada keterlibatan selain-Nya dalam pembacaan itu, dalam hal ini adalah malaikat Jibril as. Malaikat itulah yang membacakan kepada Nabi Muhammad saw." dan "…karena malaikat Jibril as. ketika itu tidak membawa naskah tertulis." — **keduanya menyangkut Jibril sebagai pembawa/pembaca wahyu pada *natlūhā* 3:108, bukan ujaran malaikat 3:47, dan bukan penutup ujaran 3:47.** Hamka 3:106–110: 0/0. Mishbah blok 106, 107, 110: 0/0. Tahlili 3:106–110, Jalalayn 3:106–110, Mokhtasar 3:106–110: 0/0. Wajiz 3:108 menyebut "melalui Malaikat Jibril" (lihat §5.4) — juga tentang perantara tilawah, bukan ujaran 3:47. **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi di 3:47–3:110 (TERBUKA).** Tim tafsir yang memutus status ujaran 3:47. Pemeriksaan sesi ini memakai pencarian case-insensitive sesuai keputusan metode dossier 3:96–100 §9.2 butir 10.

### §5.8 — Asbab an-nuzul — DUA klaim baru, MASUK DRAF

**Dua klaim asbab — MASUK DRAF** (perlu verifikasi dari sumber asbab primer; standar-korpus.md §11 C — semua asbab TAHAN DRAF sampai verifikasi primer):

- **3:106 — kufur = bercerai-berai, "melihat sebab turunnya ayat" (Mishbah via 'Abduh).** "Ada juga ulama — antara lain Syekh Muhammad 'Abduh — yang memahami 'Kenapa kamu kafir sesudah kamu beriman' dalam arti mengapa kamu bercerai-berai sesudah bersatu. Pendapat ini cukup beralasan melihat sebab turunnya ayat…" — **Mishbah 3:106**. Klaim ini merujuk sebab turun ayat 3:106 sebagai perpecahan — keluarga peristiwa yang sama dengan klaim asbab 3:99/3:100/3:103 yang sudah MASUK DRAF (Syaas bin Qais membangkitkan perang Bu'ats) — **bukan peristiwa baru**; tetap DRAF dan dirujuk silang ke klaim tersebut, bukan diputus tersendiri.
- **3:107 — ayat-ayat ini turun dalam konteks kecaman kepada Ahl al-Kitab pemecah-belah (Mishbah).** "…ayat-ayat ini turun dalam konteks kecaman kepada sekelompok Ahl al-Kitab yang sesat lagi berusaha menyesatkan dan memecah-belah kaum Muslimin" — **Mishbah 3:107** (penjelasan mengapa ancaman bagi yang muram wajahnya didahulukan). Konteks yang sama dengan klaim 3:106 di atas — satu keluarga peristiwa; tetap DRAF.

## §6 — Waqf

Per-verse (Tanzil):

| Ayat | Standalone waqf |
|---|---|
| 3:106 | ۚ ×1 (setelah token QAC #5 *bayyiḍat*) |
| 3:107 | — (tidak ada) |
| 3:108 | ۗ ×1 (setelah token QAC #6 *bil-ḥaqqi*) |
| 3:109 | ۚ ×1 (setelah token QAC #7 *al-arḍi*) |
| 3:110 | ۗ ×1 (setelah token QAC #12 *khayra ummatin*) dan ۚ ×1 (setelah token QAC #19 *lahum*) |

Kumulatif ke 3:110 = **595** (ۖ193/ۗ156/ۚ208/ۙ6/ۘ4/ۛ4/۞24). Delta rentang ini: ۗ +2 (3:108, 3:110), ۚ +3 (3:106, 3:109, 3:110), ۖ/ۙ/ۘ/ۛ/۞ +0. **Surah 3 saja (1.975 token-naif): 105** (ۖ32/ۗ39/ۚ29/۞5). Verifikasi: 1.975 − 105 − 4 basmalah = 1.866 ✓ (cocok dengan hitungan §3.1). Waqf Bayna.co = Tanzil 5/5 (lihat §3.5).

## §7 — DRAF dan catatan

**D-3722 s.d. D-3786 (65 butir) — tidak ada yang DIKUNCI.** Nomor D berikutnya **D-3787**.

### §7.1 — Teks dan terjemahan (D-3722–D-3738 = 17 butir)

| D | Butir | Keterangan |
|---|---|---|
| D-3722 | Tidak ada codepoint baru | U+06E2/E5/E6/E7/0654 = 0 di rentang ini; U+06ED = 0; U+06D5 = 0 (juga 0 di seluruh Tanzil); kumulatif Surah 3 tak berubah (U+06E2 20, U+06E5 17, U+06E6 18, U+06E7 6, U+0654 19, U+06ED 1). |
| D-3723 | AQC U+06ED ×2 pada 3:106 | Dua token *wujūhun* (QAC #3, #5) membawa U+06ED di AQC — pola yang sama dengan D-3497 (2:232–236). |
| D-3724 | AQC U+06ED ×1 pada 3:108 | Token *ẓulman* (QAC #10, setelah fathatan) membawa U+06ED di AQC. |
| D-3725 | AQC U+06ED ×1 pada 3:110 | Token *khayran* (QAC #18, setelah fathatan) membawa U+06ED di AQC. |
| D-3726 | QC tatweel 3:106 | Tatweel pada *īmānikum* (QAC #12) — 1 kata. |
| D-3727 | QC tatweel 3:107 | Tatweel pada *khālidūna* (QAC #10) — 1 kata. |
| D-3728 | QC tatweel 3:108 | Tatweel pada *āyātu* (QAC #2) dan *lil-ʿālamīna* (QAC #11) — 2 kata. |
| D-3729 | QC tatweel 3:109 | Tatweel pada *samāwāti* (QAC #4) — 1 kata. |
| D-3730 | QC tatweel 3:110 | Tatweel pada *kitābi* (QAC #16) dan *fāsiqūna* (QAC #23) — 2 kata. |
| D-3731 | Bimas gagal ke-22 | Bimas gagal ke-22 (403, body 34 byte pada kedua endpoint; shell Angular 4.999 byte); lubang kini 95 ayat (3:16–110). 2019/latin/catatan kaki/waqf TIDAK TERSEDIA. Catatan kaki terakhir yang terverifikasi tetap no. 86 (3:13). |
| D-3732 | Saheeh 3:106 = 2 kutip | Saheeh memakai 2 kutip penanda di 3:106 (sup = 0); ayat lain 0. |
| D-3733 | R33 3:106 = 2 kutip | R33 memakai 2 kutip penanda di 3:106 (sup = 0); ayat lain 0. |
| D-3734 | Waqf 3:106 | ۚ ×1 setelah token QAC #5 (*bayyiḍat*). |
| D-3735 | Waqf 3:107 | Tidak ada waqf mandiri pada 3:107. |
| D-3736 | Waqf 3:108 | ۗ ×1 setelah token QAC #6 (*bil-ḥaqqi*). |
| D-3737 | Waqf 3:109 | ۚ ×1 setelah token QAC #7 (*al-arḍi*). |
| D-3738 | Waqf 3:110 | ۗ ×1 setelah token QAC #12 (*khayra ummatin*) dan ۚ ×1 setelah token QAC #19 (*lahum*). |

### §7.2 — Anotasi (D-3739–D-3752 = 14 butir)

| D | Butir | Keterangan |
|---|---|---|
| D-3739 | ʾ-l-h 3:107:7 | Lokus *al-lahi* — akar DRAF (keputusan D-37: *ism ʿalam* vs a-l-h). |
| D-3740 | ʾ-l-h 3:108:3 | Lokus *al-lahi* — akar DRAF. |
| D-3741 | ʾ-l-h 3:108:8 | Lokus *lil-lahi* — akar DRAF. |
| D-3742 | ʾ-l-h 3:109:1 | Lokus *lil-lahi* — akar DRAF. |
| D-3743 | ʾ-l-h 3:109:9 | Lokus *al-lahi* — akar DRAF. |
| D-3744 | ʾ-l-h 3:110:12 | Lokus *al-lahi* — akar DRAF. |
| D-3745 | n-w-s 3:110:5 | Lokus *lil-nāsi* — akar DRAF; **Bayna.co membaca akar "أنس" (ʾ-n-s), bertentangan dengan QAC n-w-s** — konflik pendataan DRAF. |
| D-3746 | dh-w-q akar baru | Akar **dh-w-q** dari *fadhūqū* (3:106:13) — divalidasi 0-hit + Tanzil-wide 49 lokus asli (3 positif palsu *al-adhqān*, akar dh-q-n); total akar lab 511 → **512** (502 TERVALIDASI, 10 DRAF). |
| D-3747 | Saksi ẓarf 92 (DIKUNCI) | *yawma* (3:106:1, T, akar y-w-m) — **saksi 92 (DIKUNCI koordinator 2026-12-01)**; preseden saksi 86. |
| D-3748 | Saksi ẓarf 93 (DIKUNCI) | *baʿda* (3:106:11, T, akar b-ʿ-d) — **saksi 93 (DIKUNCI koordinator 2026-12-01)**; preseden saksi 10/27/73/87/88/89/90. |
| D-3749 | s-m-w 3:109:4 | Lokus *samāwāti* — TERVALIDASI (akar s-m-w); debat s-m-w vs w-s-m hanya menyangkut lema *ism*, bukan *samāʾ*. |
| D-3750 | *kuntum* kāna tāmmah vs nāqiṣah | Mishbah 3:110: *kuntum* dibaca *kāna tāmmah* (wujud) atau *kāna nāqiṣah* (wujud di masa lampau, tanpa isyarat tiada) — belum diputus. |
| D-3751 | *ukh'rijat* "dilahirkan/ditampakkan" | Tahlili/Wajiz/Mokhtasar 3:110: *ukh'rijat* = "dilahirkan/ditampakkan"; Mishbah menambahkan "diwujudkan dan dinampakkan… sejak Adam hingga akhir zaman" — makna temporal perlu putusan. |
| D-3752 | *akafartum* pertanyaan retoris/tegoran | Jalalayn 3:106: *akafartum* dibaca sebagai teguran ("celaan") — jenis kalimat (retoris vs pertanyaan sungguhan) belum diputus. |

### §7.3 — Tafsir (D-3753–D-3775 = 23 butir)

| D | Butir | Keterangan |
|---|---|---|
| D-3753 | Hamka 3:106: kufur termasuk mengabaikan dakwah | Hamka: kelalaian berdakwah yang menimbulkan perpecahan hingga melemahkan umat termasuk macam kufur — klaim teologis, belum diputus. |
| D-3754 | Hamka 3:106: klaim penjajahan | Hamka: perpecahan menyebabkan negeri-negeri Muslim dijajah ratusan tahun — klaim sejarah, belum diputus. |
| D-3755 | Hamka 3:107: melihat wajah Allah | Hamka: putih muka di akhirat karena dapat melihat wajah Allah — klaim teologis, belum diputus. |
| D-3756 | Hamka 3:108: "14 abad" | Hamka: "sudah 14 abad lamanya… Islam masih hidup" — penanda temporal era penulisan, belum diputus. |
| D-3757 | Hamka 3:110: tiga kebebasan | Hamka: kebebasan iradat (*karsa*), menyatakan fikiran (*priksa*), jiwa (*rasa*) — istilah Indonesia lama, belum diputus. |
| D-3758 | Hamka 3:110: hadis "Setiap kamu adalah pengembala" | Hadis yang dikutip Hamka — matn Arab gagal dibaca OCR; perlu verifikasi primer. |
| D-3759 | Hamka 3:110: anekdot Kempetai | Hamka: Syaikh Abdul Karim Amrullah menolak ruku' (keirei) ke istana Kaisar Jepang — anekdot biografis, belum diputus. |
| D-3760 | Hamka 3:110: hadis Tirmidzi dari Hudzaifah | Hadis amar ma'ruf yang sama dikutip Hamka di 3:104 (D-3692) — ulangan, perlu putusan konsisten. |
| D-3761 | Hamka 3:110: daftar muallaf Ahl al-Kitab | Hamka: Suhaib ar-Rumi, Adi bin Hatim, Tamim ad-Dari "semuanya di Makkah", Salman al-Farisi, Abdullah bin Salam, Ashhamah Najasyi — klaim "semuanya di Makkah" belum diputus. |
| D-3762 | Hamka segmen 109: blok cetak 110–112 | Segmen 109 memuat blok teks ayat 110–112 cetakan + derau OCR 1.405 kar — artefak sumber, bukan isi komentar. |
| D-3763 | Hamka segmen 107 dibuka `(ayat 107)` | Segmen 107 dibuka marker `(ayat 107)`, bukan `(pangkal ayat 107)` seperti segmen lainnya — anomali penanda cetak. |
| D-3764 | Mishbah 3:106: 'Abduh — kufur = bercerai-berai | Mishbah via Muhammad 'Abduh: "Kenapa kamu kafir sesudah kamu beriman" = mengapa kamu bercerai-berai sesudah bersatu, "melihat sebab turunnya ayat" — lihat §5.8 (asbab DRAF). |
| D-3765 | Mishbah 3:107: hadis "Tidak seorang pun masuk surga karena amalnya" | Hadis (HR. Ahmad dan Muslim) — perlu verifikasi primer. |
| D-3766 | Mishbah 3:107: Sya'rawi — rahmat lebih luas dari surga | Sya'rawi: rahmat Allah lebih luas dari surga; rahmat adalah sifat yang melekat pada Dzat-Nya — klaim teologis, belum diputus. |
| D-3767 | Mishbah 3:108–109: Ibn 'Asyur *tilāwah* vs *qirā'ah* + hadis *lā ṣalāta* | Ibn 'Asyur (*at-Tahrir wa at-Tanwir*): *tilāwah* = mengulangi ucapan sesuai redaksi; penulis Mishbah menolak pembedaan itu; hadis "tidak sah shalat bagi yang tidak membaca al-Fatihah" — perlu verifikasi primer. |
| D-3768 | Mishbah 3:110: dua hadis generasi | "Sebaik-baik generasi…" dan "Umatku bagaikan hujan…" — perlu verifikasi primer. |
| D-3769 | Mishbah 3:110: ar-Raghib — *ummah* | Ar-Raghib (*al-Mufradat*): *ummah* mencakup binatang (QS 6:38; hadis Muslim tentang semut) — perlu verifikasi primer. |
| D-3770 | Mishbah blok AYAT 110 meluas ke 3:114 | Blok AYAT 110 membahas *yusāriʿūna fī l-khayrāt* (3:114); **tidak ada penanda AYAT 111/112/113/114** di `mishbah2.txt` — diteruskan ke dossier 3:111–115. |
| D-3771 | Jalalayn 3:106: *mīthāq* | Jalalayn: kufur sesudah iman = "sewaktu pengambilan ikrar dulu" (perjanjian primordial) — tafsir, bukan asbab (lihat §5.8). |
| D-3772 | Jalalayn 3:110: Abdullah bin Salam | Jalalayn: yang beriman di antara Ahl al-Kitab misalnya Abdullah bin Salam r.a. dan sahabat-sahabatnya — klaim biografis, belum diputus. |
| D-3773 | Tahlili 3:110: "seluruh tanah Arab tunduk dengan cepat" | Tahlili: kaum Muslimin pada masa Nabi "dalam waktu yang singkat telah dapat menjadikan seluruh tanah Arab tunduk" — klaim sejarah, belum diputus. |
| D-3774 | Tahlili 3:110: equran membuang 182 kar Arab | Equran menghilangkan matn Arab QS 49:15 + "al-Ḥujurāt" (182 kar) yang ada di surahquran — pola equran-menghilangkan-matn-Arab, 1× rentang ini. |
| D-3775 | Wajiz 3:108: "melalui Malaikat Jibril" | Wajiz: ayat-ayat Allah "Kami bacakan melalui Malaikat Jibril" — perantara tilawah, bukan ujaran malaikat 3:47 (lihat §5.7). |

### §7.4 — Validasi (D-3776–D-3786 = 11 butir)

| D | Butir | Keterangan |
|---|---|---|
| D-3776 | dh-w-q divalidasi, lab 512 | Akar dh-w-q (3:106:13) divalidasi; total akar lab 511 → **512** (502 TERVALIDASI, 10 DRAF). |
| D-3777 | Dua saksi ẓarf DIKUNCI | Saksi 92 (*yawma* 3:106:1) dan saksi 93 (*baʿda* 3:106:11) — **DIKUNCI koordinator 2026-12-01**; saksi bebas berikutnya **94**. |
| D-3778 | Bimas gagal ke-22, lubang 95 ayat | Lubang Kemenag 2019 kini 95 ayat (3:16–110). |
| D-3779 | E8 tetap TERBUKA s.d. 3:110 | "malaikat" ci = 3, "Jibril" ci = 2 — semuanya tentang Jibril pembawa wahyu di Mishbah 108-109; bukan penutup ujaran 3:47. |
| D-3780 | Asbab 2 klaim DRAF | 3:106 ('Abduh: kufur = bercerai-berai) dan 3:107 (kecaman kepada Ahl al-Kitab pemecah-belah) — satu keluarga peristiwa dengan klaim Bu'ats 3:99/3:100/3:103; tetap DRAF. |
| D-3781 | F-334: 2 8-gram bersama pada 3:108 | Wajiz–Mishbah berbagi frasa 9 kata "keharusan mati dalam keadaan Islam, pentingnya persatuan dan kesatuan" (rekap tema 3:102–3:103) — **status F-334 TIDAK diubah**; temuan baru, dieskalasi ke agen induk/koordinator. |
| D-3782 | D-1472 144/144 | D-1472 kini **144/144 strong** dengan normalizer yang diperluas (+"!"); selisih hanya artefak tepi. |
| D-3783 | Mishbah 107: duplikasi 661 kar | Blok AYAT 107 memuat duplikasi 661 kar ekor blok 106 + header berulang; juga hadir di pdftotext — artefak sumber cetak/ekstrak, bukan galat OCR lab. |
| D-3784 | Mishbah 108-109 gabungan + 110 meluas ke 3:114 | Blok AYAT 108-109 gabungan (tidak dapat dipisah); blok AYAT 110 meluas ke 3:114; tidak ada penanda AYAT 111–114. |
| D-3785 | Dua batas mushaf baru | Halaman 64 dibuka 3:109; rukuk 53 dibuka 3:110 (rubʿ 25 berlanjut; juz 4 berlanjut). |
| D-3786 | D-1503 tidak berubah, 78 frasa unik | D-1503 tetap 98/773 (strip-۞) / 97/772 (keep-۞); kelima ayat grup ukuran 1; frasa unik 78 (2-kata 34 + 3-kata 44). |

## §8 — Paralelisme

### §8.1 — Frasa unik per ayat (word-pure 1/1, QAC-token)

| Ayat | Frasa unik 2-kata | Frasa unik 3-kata | Total |
|---|---|---|---|
| 3:106 | 11 | 11 | 22 |
| 3:107 | 5 | 6 | 11 |
| 3:108 | 2 | 2 | 4 |
| 3:109 | 1 | 2 | 3 |
| 3:110 | 15 | 23 | 38 |
| **Total** | **34** | **44** | **78** |

Perincian frasa unik (transliterasi mengikuti `paralel-3-106-110.txt`): **3:106 (22 = 2-kata 10 + 3-kata 12):** 2-kata: *yawma tabyaḍḍu*, *tabyaḍḍu wujūhun*, *wujūhun wataswaddu*, *wataswaddu wujūhun*, *wujūhun fa-ammā*, *alladhīna is'waddat*, *is'waddat wujūhuhum*, *wujūhuhum akafartum*, *akafartum baʿda*, *īmānikum fadhūqū*; 3-kata: *yawma tabyaḍḍu wujūhun*, *tabyaḍḍu wujūhun wataswaddu*, *wujūhun wataswaddu wujūhun*, *wataswaddu wujūhun fa-ammā*, *wujūhun fa-ammā alladhīna*, *fa-ammā alladhīna is'waddat*, *alladhīna is'waddat wujūhuhum*, *is'waddat wujūhuhum akafartum*, *wujūhuhum akafartum baʿda*, *akafartum baʿda īmānikum*, *baʿda īmānikum fadhūqū*, *īmānikum fadhūqū l-ʿadhāba*. **3:107 (11 = 2-kata 4 + 3-kata 7):** 2-kata: *alladhīna ib'yaḍḍat*, *ib'yaḍḍat wujūhuhum*, *wujūhuhum fafī*, *fafī raḥmati*; 3-kata: *wa-ammā alladhīna ib'yaḍḍat*, *alladhīna ib'yaḍḍat wujūhuhum*, *ib'yaḍḍat wujūhuhum fafī*, *wujūhuhum fafī raḥmati*, *fafī raḥmati l-lahi*, *raḥmati l-lahi hum*, *l-lahi hum fīhā*. **3:108 (4 = 2-kata 1 + 3-kata 3):** 2-kata: *ẓul'man lil'ʿālamīna*; 3-kata: *ʿalayka bil-ḥaqi wamā*, *bil-ḥaqi wamā l-lahu*, *yurīdu ẓul'man lil'ʿālamīna*. **3:109 (3 = 2-kata 1 + 3-kata 2):** 2-kata: *l-arḍi wa-ilā*; 3-kata: *fī l-arḍi wa-ilā*, *l-arḍi wa-ilā l-lahi*. **3:110 (38 = 2-kata 18 + 3-kata 20):** 2-kata: *kuntum khayra*, *khayra ummatin*, *ummatin ukh'rijat*, *ukh'rijat lilnnāsi*, *lilnnāsi tamurūna*, *tamurūna bil-maʿrūfi*, *bil-maʿrūfi watanhawna*, *watanhawna ʿani*, *l-munkari watu'minūna*, *watu'minūna bil-lahi*, *bil-lahi walaw*, *walaw āmana*, *āmana ahlu*, *l-kitābi lakāna*, *lahum min'humu*, *min'humu l-mu'minūna*, *l-mu'minūna wa-aktharuhumu*, *wa-aktharuhumu l-fāsiqūna*; 3-kata: *kuntum khayra ummatin*, *khayra ummatin ukh'rijat*, *ummatin ukh'rijat lilnnāsi*, *ukh'rijat lilnnāsi tamurūna*, *lilnnāsi tamurūna bil-maʿrūfi*, *tamurūna bil-maʿrūfi watanhawna*, *bil-maʿrūfi watanhawna ʿani*, *watanhawna ʿani l-munkari*, *ʿani l-munkari watu'minūna*, *l-munkari watu'minūna bil-lahi*, *watu'minūna bil-lahi walaw*, *bil-lahi walaw āmana*, *walaw āmana ahlu*, *āmana ahlu l-kitābi*, *ahlu l-kitābi lakāna*, *l-kitābi lakāna khayran*, *khayran lahum min'humu*, *lahum min'humu l-mu'minūna*, *min'humu l-mu'minūna wa-aktharuhumu*, *l-mu'minūna wa-aktharuhumu l-fāsiqūna*.

Catatan: frasa 4-kata unik juga tercatat di `paralel-3-106-110.txt` (mis. *yawma tabyaḍḍu wujūhun* — 3:106; *kuntum khayra ummatin ukh'rijat lilnnāsi* — 3:110) tetapi tidak dihitung dalam total 78 di atas, yang hanya mencakup frasa 2- dan 3-kata.

### §8.2 — Tautan paralel utama

- **3:108 ≡ 2:252 dan 45:6** — *til'ka āyātu l-lahi natlūhā ʿalayka bil-ḥaqqi* (3/3 kata pertama identik; 2:252 dan 45:6 memakai frasa yang sama persis).
- **3:108 ≡ 40:31** — *yurīdu ẓul'man* (2/2); *l-lahi yurīdu ẓul'man* (2/2); *wamā l-lahu yurīdu* (2/2).
- **3:108 ≡ 15:8** — *bil-ḥaqi wamā* (2/2).
- **3:107 ≡ 39:53** — *raḥmati l-lahi* (2/2).
- **3:106 ≡ 6:30, 8:35, 46:34** — *fadhūqū l-ʿadhāba bimā kuntum takfurūna* (4/4); *fadhūqū l-ʿadhāba* (5/5, termasuk 3:106); *bimā kuntum takfurūna* (5/5, termasuk 3:106).
- **3:109 ≡ 2:210, 8:44, 22:76, 35:4, 57:5** — *wa-ilā l-lahi tur'jaʿu l-umūru* (6/6, termasuk 3:109).
- **3:110 ≡ 3:104 dan 3:114** — *ʿani l-munkari* (8/8, termasuk 3:104, 3:110, 3:114); frasa *ta'murūna bil-maʿrūfi wa-tanhawna ʿani l-munkari* mengikat 3:104–3:110–3:114.
- **3:106 ≡ 2:109, 3:100, 9:66** — *baʿda īmānikum* (4/4).
- **3:110 ≡ ayat-ayat lain** — *lakāna khayran lahum* (5/5); *āyātu l-lahi* (19/19); *ahlu l-kitābi* (19/19); *hum fīhā khālidūna* (16/16); *fīhā khālidūna* (19/19); *til'ka āyātu* (11/11); *fa-ammā alladhīna* (10/10); *wa-ammā alladhīna* (9/9); *wamā fī l-arḍi* (28/27 ayat); *mā fī l-samāwāti* (39/38 ayat).
- **D-1503 tidak berubah:** 98/773 (strip-۞) / 97/772 (keep-۞); kelima ayat grup ukuran 1 (tidak ada ayat kembar baru).

## §9 — Kumulatif

### §9.1 — Tabel kumulatif

| Ukuran | Nilai |
|---|---|
| Token Surah 3 s.d. 3:110 | **1.866** |
| Token Juz 4 s.d. 3:110 | **289** |
| Token total lab s.d. 3:110 | **7.982 + 29 (Fatihah)** |
| Akar lab | **512** (502 TERVALIDASI, 10 DRAF) |
| Akar baru rentang ini | **1** (dh-w-q) |
| Lema baru rentang ini | — (lihat §4.6; dh-w-q membawa 1 lema baru *fadhūqū*) |
| Saksi ẓarf | **92, 93 (DIKUNCI)** |
| Halaman mushaf | 64 (dibuka 3:109) |
| Rukuk | 53 (dibuka 3:110) |
| Rubʿ | 25 (berlanjut) |
| Juz | 4 (berlanjut) |
| Bimas | gagal ke-22; lubang 95 ayat (3:16–110) |
| D-1472 | **144/144 strong** |
| D-1503 | 98/773 (strip-۞) / 97/772 (keep-۞) — tidak berubah |
| E8 | TERBUKA s.d. 3:110 |
| F-334 | temuan lab; 2 8-gram bersama baru pada 3:108 (D-3781) — status TIDAK diubah |
| Waqf kumulatif | 595 (Surah 3: 105) |
| DRAF rentang ini | D-3722–D-3786 (65 butir) |
| Nomor D berikutnya | **D-3787** |

### §9.2 — Putusan koordinator (18 butir — DIKUNCI koordinator 2026-12-01)

1. **Saksi ẓarf 92 = *yawma* (3:106:1, T, akar y-w-m) — DIKUNCI.** Preseden: *yawma* 2:113:26 = saksi 6/8, 2:174:23 = saksi 32, 3:77:21 = saksi 86.
2. **Saksi ẓarf 93 = *baʿda* (3:106:11, T, akar b-ʿ-d) — DIKUNCI.** Preseden: saksi 10, 27, 73, 87, 88, 89, 90.
3. **Akar dh-w-q (3:106:13) — DIKUNCI sebagai akar baru lab**; total akar lab 511 → **512** (502 TERVALIDASI, 10 DRAF). Tanzil-wide: 49 lokus asli; 3 positif palsu *al-adhqān* (17:107:18, 17:109:2, 36:8:8 — akar dh-q-n). 0-hit pola eksak diverifikasi ulang koordinator.
4. **F-334: 2 8-gram bersama pada 3:108 — DIADJUDIKASI: BUKAN sinyal peminjaman; status F-334 TIDAK BERUBAH.** Frasa 9 kata "keharusan mati dalam keadaan Islam, pentingnya persatuan dan kesatuan" muncul di Wajiz 3:108 dan di Mishbah blok 108-109 sebagai **rekap generik atas tema 3:102–3:103** (mati dalam Islam; persatuan) — dua tema paling menonjol dari kedua ayat itu, dalam rumusan Indonesia paling standar, dalam urutan ayat yang wajar (3:102 lalu 3:103). Tidak ada kata atau susunan yang distintif; kedua teks memakai frasa itu sebagai daftar tema, bukan sebagai uraian. Ini parafrase konvergen, bukan bukti Wajiz menyalin Mishbah — sejalan dengan preseden adjudikasi 3:41–45 (render ayat bukan peminjaman). Hitungan mentah 2 8-gram pada 3:108 tetap tercatat di §5.4 sebagai catatan metode (D-3781); **F-334 sebagai temuan lab ("ringkas = Wajiz verbatim") tetap berdiri**, dengan catatan adjudikasi ini. Temuan ringkas ≠ Wajiz pada 3:101 (D-3717) adalah perkara terpisah dan tetap TERBUKA menunggu adjudikasi live.
5. **E8 tetap TERBUKA s.d. 3:110 — DIKUNCI.** "malaikat" ci = 3, "Jibril" ci = 2, semuanya tentang Jibril pembawa wahyu (Mishbah 108-109); bukan penutup ujaran 3:47.
6. **Asbab 2 klaim MASUK DRAF — DIKUNCI sebagai DRAF.** 3:106 ('Abduh: kufur = bercerai-berai) dan 3:107 (kecaman kepada Ahl al-Kitab pemecah-belah); satu keluarga peristiwa dengan klaim Bu'ats 3:99/3:100/3:103. Perlu verifikasi dari sumber asbab primer.
7. **Bimas gagal ke-22; lubang 95 ayat (3:16–110) — TERBUKA, eskalasi ke agen induk — DIKUNCI.** Kemenag 2019 tetap tidak tersedia; jangan isi dari R33.
8. **Mishbah blok AYAT 110 meluas ke 3:114; tidak ada penanda AYAT 111–114 — DIKUNCI sebagai temuan, diteruskan ke dossier 3:111–115** (D-3770, D-3784).
9. **Mishbah blok AYAT 107: duplikasi 661 kar — DIKUNCI sebagai artefak sumber** (ekor blok 106 + header berulang; juga hadir di pdftotext — artefak sumber cetak/ekstrak, bukan galat OCR lab) (D-3783).
10. **Tahlili 3:110: equran membuang 182 kar Arab — DIKUNCI.** Kutipan QS 49:15 + "al-Ḥujurāt" ada di surahquran; tahlili yang dikutip adalah versi surahquran (D-3774).
11. **D-1472 kini 144/144 strong — DIKUNCI** dengan normalizer yang diperluas (+"!") (D-3782).
12. **Dua batas mushaf baru — DIKUNCI:** halaman 64 dibuka 3:109; rukuk 53 dibuka 3:110 (D-3785).
13. **Bayna.co vs QAC — 1 ketidakcocokan akar: 3:110:5 *lilnnāsi* — DIKUNCI sebagai DRAF.** Bayna "أنس" (ʾ-n-s) vs QAC n-w-s; lokus tetap DRAF per §11 A2 (D-3745).
14. **Hamka segmen 107 dibuka `(ayat 107)`, bukan `(pangkal ayat 107)` — DIKUNCI sebagai catatan** (D-3763).
15. **Hamka segmen 109: blok cetak 110–112 + derau OCR 1.405 kar — DIKUNCI sebagai artefak sumber**, dikeluarkan dari hitungan komentar (D-3762).
16. **AQC U+06ED ×4 — DIKUNCI sebagai catatan** (3:106 ×2, 3:108 ×1, 3:110 ×1) — pola yang sama dengan D-3497 (D-3723–D-3725).
17. **D-1503 tidak berubah — DIKUNCI** (98/773 strip-۞ / 97/772 keep-۞); 78 frasa unik baru (D-3786).
18. **Nomor D berikutnya: D-3787 — DIKUNCI.**
