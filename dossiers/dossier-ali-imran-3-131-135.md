# Dossier Ali 'Imran — QS 3:131–135

**Rentang:** QS 3:131–135 (5 ayat). **Butir DRAF:** D-4081–D-4155 (75 butir, §7).
**Status dossier:** SELESAI, menunggu verifikasi koordinator 2026-12-01.
**Berkas kerja:** `analisis-teks-3-131-135.py` + `analisis-teks-3-131-135.json` / `-posisi.json` (teks), `fetch-3-131-135-qac.py` + `qac-3-131-135/` (57 halaman morfologi) + `parse-qac-3-131-135.py` / `.txt` + `morph-rows-3-131-135.json` (anotasi), `bayna-3-131-135.py` / `.json` / `.txt` (Bayna), `fetch-3-131-135.py` + `qc-3-131-135/` + `aqc-3-13{1..5}.json` + `aqc-id-3-13{1..5}.json` + `banding-3-131-135.py` / `.txt` (QC/AQC), `analisis-tafsir-3-131-135.py` / `.txt` + `hamka-3-131-135-segments.json` / `.txt` + `mishbah-3-131-135-segments.json` / `.txt` + `surahquran-3-131-135-parsed.json` (tafsir), `verifikasi-akar-baru-3-131-135.py` / `.txt` + `qac-verif-akar-3-131-135/` (akar baru), `paralel-3-131-135.py` / `.txt`.

## Ringkasan eksekutif

- **Rentang: 3:131–135, 5 ayat.** Token: **57** (3:131 = 5; 3:132 = 5; 3:133 = 11; 3:134 = 13; 3:135 = 23). QAC = Quran.com API v4 (kata saja) = Bayna.co (tombol mentah, tanpa gabung apa pun) = Tanzil = 57, selisih 0. **Kumulatif Surah 3 s.d. 3:135 = 2.253 token; Juz 4 s.d. 3:135 = 676 token; total lab 8.369 token + 29 kata Fatihah**. Token spasi mentah 59 − 2 tanda mandiri = 57. 3:135 ayat terpanjang rentang ini (23 token, 213 kar); 3:131 ayat terpendek rentang ini (5 token, 54 kar; 3:132 juga 5 token, 57 kar). Tanda mandiri rentang ini 2 (۞×1 di awal 3:133, ۗ×1 di 3:134); 3:131, 3:132, dan 3:135 tanpa tanda waqf mandiri.
- **Teks Arab 5/5 byte-identik Tanzil** (SHA-256 per ayat dihitung programatis dari berkas Tanzil). Syaddah 28, dagger 7, waslah 21, maddah 5, U+06DF 9, U+0654 0, tatweel 0, U+06E2 0, U+06E6 0, U+06E5 0, U+06E7 0, U+06ED 0, U+06D5 0. **Tidak ada codepoint baru vs Surah 2.** **Kumulatif Surah 3 tidak berubah: U+06E2 tetap 23; U+06E6 tetap 20; U+0654 tetap 24; U+06E5 tetap 17; U+06E7 tetap 6; U+06ED tetap 1.** Quran.com `text_uthmani` strict **1/5** (hanya 3:132), 5/5 setelah strip tatweel; seri Surah 3: 32/135. AlQuranCloud `quran-uthmani` 4/5 (hanya 3:133 berbeda — U+06E2 ×1, AQC saja). Bayna.co **200**; tombol mentah 5/5/11/13/23 = QAC 5/5, tanpa gabung apa pun.
- **Akar baru: SATU (k-ẓ-m, di 3:134). Total akar lab NAIK 531 → 532 (522 TERVALIDASI, 10 DRAF).** Rentang: 32 akar berkonten berbeda, 35 lema (2 akar berlema >1: w-q-y 2 lema, gh-f-r 3 lema); lokus DRAF 6 (ʾ-l-h ×4, n-w-r ×1, n-w-s ×1). Komposisi: **41 berkonten (35 T + 6 D) + 16 fungsi + 0 nama diri = 57**. Verifikasi keberadaan: **31/32 akar HIT** pola eksak `| akar |` atas 608 berkas `.md` di `hidden_files`; 1 akar 0-hit diverifikasi jalur 2/3 (pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat §4.7).
- **Ẓarf: SATU saksi baru DIKUNCI koordinator 2026-12-01 — saksi 98 = *idhā* 3:135:2 (T, time adverb, tanpa akar → fungsi).** Preseden *idhā* sebagai saksi: saksi 9 (*wa-idhā* 2:117:4), saksi 26 (*idhā* 2:156:2), saksi 96/97 (*wa-idhā* 3:119:9/13). *Idhā* adalah kata yang berbeda dari *idh* — aturan maju D-1509/B5 (opsi b, lokus *idh* murni melekat pada saksi 74) **tidak terpicu** (tidak ada lokus *idh*/*wa-idh* pada rentang ini). Saksi bebas berikutnya **99**.
- **Batas mushaf baru: DUA — halaman 67 dibuka 3:133; rubʿ 27 dibuka 3:133.** Halaman 66 untuk 3:131–132; rukuk 55 berlanjut (dibuka 3:130); juz 4, hizb 7 berlanjut (QC + AQC sepakat). Waqf kumulatif Tanzil s.d. 3:135 = 620 (ۖ199/ۗ164/ۚ217/ۙ6/ۘ4/ۛ4/۞26; delta ۗ+1, ۞+1).
- **Lubang Bimas berlanjut (kedua puluh tujuh kalinya):** API 403 (34 byte, `{"code":403,"message":"Forbidden"}`), shell Angular 4.999 byte (ukuran sama persis dengan lubang ke-13 s.d. ke-26; 4.997 karakter). Terjemahan 2019, latin, catatan kaki, waqf 3:131–135 TIDAK TERSEDIA (kosong, bukan DRAF-dari-payload). Catatan kaki terakhir terverifikasi tetap no. 86 (3:13). Lubang kini 120 ayat (3:16–135).
- **Tafsir 5/5 HADIR — Mishbah 131–135 tidak SEIMBANG penuh.** Hamka 5/5 (total segmen 12.511 kar; komentar proper ≈ 11.823 kar; halaman 925–929), **Mishbah 5/5 hadir** — 131 memakai blok gabung AYAT 130–131 (norm 11.515 kar, bersama 130; KELOMPOK VII AYAT 130–138), 132 punya blok AYAT sendiri (norm 2.984 kar), 133 punya blok AYAT sendiri (norm 2.023 kar), 134 punya blok AYAT sendiri (norm 3.776 kar), **135 berbagi blok gabung AYAT 135-136** (norm 4.991 kar, bersama 136), tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5. **Pola equran menghilangkan matn Arab MUNCUL KEMBALI** (3:134: eq 0 kar Arab vs sq 437 kar Arab; 3:135: eq 0 vs sq 85 kar Arab — lihat §5.3). **Pola ringkas–Mishbah (F-334): 0 8-gram bersama** di kelima ayat. **Ringkas = Wajiz verbatim 5/5** (hanya artefak spasi/kutip). **D-1472 kini 169/169 strong** (164+5).
- **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi** di 3:47–3:135 (TERBUKA) — "malaikat" (case-insensitive) = **0 di semua tafsir rentang ini**; "Jibril" (case-insensitive) = **0 di semua tafsir rentang ini**.
- **Asbab baru — NOL klaim formal baru.** Kesepuluh pola diterapkan (8 lama + "ayat ini turun" + "turun ketika", BARU — keduanya **0 hit** rentang ini). Satu-satunya hit pola, "sebab turun" ×1 di Mishbah AYAT 130-131 ("Peristiwa ini dijadikan oleh sementara ulama sebagai sebab turunnya ayat"), adalah klaim Uṣayrim untuk **3:130 yang sudah dicatat dossier 3:126–130 (D-4068)** — BUKAN klaim baru untuk 3:131–135. Narasi implisit (tanpa frasa "turun"): Mishbah 134 (Nabi hendak membalas Hamzah dengan 30 musyrik → teguran an-Nahl 16:126). Hit "turun" di Hamka 134 adalah substring "keturunan" (bukan kata nuzul); semua hit "sebab" di Hamka bersifat kausal biasa. Klaim kronologi baru: tidak ada (klaim "mula-mula diturunkan tentang riba" untuk 3:130 sudah dicatat dossier lalu).
- **Paralelisme: D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Tidak ada ayat-identik baru (kelima ayat grup ukuran 1). Tautan terkuat: 3:131 ≡ 2:24 (*uʿiddat lil-kāfirīna* 2/2); 3:132 ≡ 3:32/4:59 (*l-laha wal-rasūla* 5/5); 3:133 ≡ 57:21 (rangkaian *ilā maghfiratin min rabbikum wajannatin ʿarḍuhā* 2/2); 3:134 ≡ 3:148/5:93 (*wal-lahu yuḥibbu l-muḥsinīna* 3/3); 3:135 ≡ 7:28 (*faʿalū fāḥishatan* 2/2) dan 39:53 (*yaghfiru l-dhunūba* 2/2). Frasa unik (1/1) rentang ini: **70** — 2-kata 28 + 3-kata 42 (3:131 = 5, 3:132 = 4, 3:133 = 8, 3:134 = 17, 3:135 = 36).
- **75 butir DRAF baru D-4081–D-4155** (§7 sekuensial).

## §1 — Metadata

| Butir | Isi |
|---|---|
| Rentang | QS 3:131–135 (5 ayat) |
| Juz | Juz 4 (dibuka 3:93; s.d. 3:135 = 676 token) |
| Token | 57 (5/5/11/13/23) |
| Kumulatif Surah 3 | 2.253 (2.196 s.d. 3:130 + 57) |
| Kumulatif Juz 4 | 676 (619 s.d. 3:130 + 57) |
| Total lab | 8.369 token + 29 kata Fatihah (8.312 + 57) |
| Akar lab | **532 (522 TERVALIDASI, 10 DRAF)** — NAIK dari 531 (1 akar baru) |
| Akar rentang | 32 berbeda, 35 lema (w-q-y 2 lema, gh-f-r 3 lema) |
| Lokus DRAF | 6 (ʾ-l-h ×4, n-w-r ×1, n-w-s ×1) |
| Nama diri | 0 |
| Saksi ẓarf baru | **1 — saksi 98 = *idhā* 3:135:2 (T, time adverb, tanpa akar → fungsi) (DIKUNCI); bukan *idh* (D-1509 tidak terpicu); saksi bebas berikutnya 99** |
| Halaman mushaf | **67 (BARU, dibuka 3:133)**; 66 untuk 3:131–132 (dibuka 3:122) |
| Rukuk | 55 (berlanjut; dibuka 3:130) |
| Rubʿ / hizb | **27 (BARU, dibuka 3:133)**; 26 dibuka 3:113; hizb 7 |
| Catatan kaki terakhir terverifikasi | no. 86 (3:13) |
| Bimas | GAGAL ke-27 (403 + shell Angular 4.999 byte) — 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Tafsir | Hamka 5/5, **Mishbah 5/5 hadir (131 blok gabung 130–131; 132/133/134 blok sendiri; 135 blok gabung 135–136 — tidak SEIMBANG penuh)**, tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5 |
| F-334 | 0 8-gram bersama di kelima ayat; ringkas = Wajiz verbatim 5/5 |
| D-1472 | **169/169 strong** (164+5) |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah); tidak ada ayat-identik baru |
| Nomor D berikutnya | D-4156 |

## §2 — Standar edisi

Sama seperti dossier 3:126–130 dan seluruh seri Ali 'Imran (standar-korpus.md): teks Arab dari berkas Tanzil Uthmani v1.1 yang diunduh (SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — terverifikasi cocok sesi ini); morfologi QAC Leeds `wordmorphology.jsp` disilang Quran.com API v4 dan Bayna.co; terjemahan Kemenag 2019 dari bacaan langsung Bimas (GAGAL — lubang ke-27, lihat §3.4); Inggris Saheeh International (Quran.com resource 20); transliterasi SKB 1987; tafsir Hamka/Quraish Shihab/Kemenag diringkas kata-kata sendiri; **uraian kosong TIDAK BOLEH diisi dari tafsir lain**; qiraat selain Hafs seluruhnya DRAF; rasm Utsmani lapis utama, imla'i belum diputuskan; klasifikasi ẓarf per lokus dari halaman morfologi QAC; definisi token = token QAC; tanda waqf mandiri bukan token (D-62); **semua nomor lokus memakai penomoran kata QAC, BUKAN penomoran spasi-mentah**. Putusan validasi 2026-12-01 (standar-korpus.md §11) dipatuhi: A1 ʾ-l-h TAHAN DRAF (4 lokus pada rentang ini tetap DRAF, tidak diputus); A2 n-w-s TAHAN DRAF (1 lokus 3:134:10 tetap DRAF, tidak diputus); A11 cakupan ṣ-l-w (DRAF hanya lema *aṣ-ṣalāh* — tidak ada lokus ṣ-l-w pada rentang ini, tidak terpicu); B1 D-48 tetap KONFLIK; B2 tolak konsolidasi saksi ʿinda (diterapkan sebagai prinsip per-lokus — *idhā* 3:135:2 mendapat nomor baru (DIKUNCI koordinator 2026-12-01; saksi 98), bukan lokus saksi lama; lihat §4.5); B3 terima n-d-y untuk 2:171:12 (tidak ada lokus *nidāʾ* pada rentang ini); B4 *kullamā* TAHAN DRAF untuk 2:87:17/2:100:1 (tidak ada lokus *kullamā* pada rentang ini); B5 D-1509 TAHAN DRAF (tidak ada lokus *idh*/*wa-idh* pada rentang ini — *idhā* adalah kata yang berbeda; aturan maju opsi b tidak terpicu — lihat §4.5); C semua asbab TAHAN DRAF sampai verifikasi primer (nol klaim asbab baru pada rentang ini, lihat §5.8); F4 penilaian koordinator Juz 3 diterima, klausul f-ʾ-y MOOT (tidak ada lokus f-ʾ-y pada rentang ini); F5 F-334 DITERIMA sebagai temuan lab (ringkas = Wajiz verbatim 5/5 rentang ini — dengan 0 8-gram bersama, lihat §5.4); E8 ujaran malaikat 3:47 tetap TERBUKA. **Muqaddimah Juz 4 (10.644 kar) sudah tercatat di dossier 3:91–95** (standar-korpus.md §11, catatan koordinator — cetakan Al-Azhar memulai Juz 4 pada 3:92, mushaf standar pada 3:93) — **dirujuk ulang di sini (§5.1.2), jangan hitung ganda**. **Metode yang berlaku:** strong-normalizer D-1472 kupas "?", ’/', ".", '"', "!" di ujung (berulang, bersama spasi); pemeriksaan E8 case-insensitive ("malaikat" DAN "Malaikat"). **Makna lema-lemma dari 7 akar baru 3:101–105 (ʿ-ṣ-m, ḥ-b-l, ṣ-b-ḥ, sh-f-w, ḥ-f-r, n-q-dh, n-k-r) belum diputus** — tidak satu pun muncul pada rentang ini, tidak terpicu. **Perubahan metode yang berlaku mulai rentang ini (diputuskan koordinator 2026-12-01): set pola pencarian asbab diperluas dari 8 menjadi 10 frasa — tambah "ayat ini turun" dan "turun ketika".** Kesepuluh pola diterapkan pada rentang ini (§5.8); hit baru tetap diadjudikasi manual. Narasi implisit tanpa frasa "turun" dicatat sebagai narasi nuzul implisit, bukan klaim asbab formal; klaim kronologi ("mula-mula/pertama diturunkan tentang ...") dicatat sebagai klaim kronologi nuzul, TAHAN DRAF sampai verifikasi dari sumber tartīb al-nuzūl.

## §3 — Teks dan terjemahan

### §3.1 — Teks Arab (Tanzil, verbatim) dan hitungan token

Berkas Tanzil `hidden_files/tanzil/quran-uthmani-txt2.txt` terverifikasi SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (cocok) sebelum ekstraksi. Teks di bawah ini diekstrak programatis dari berkas itu, bukan disalin dari web.

**3:131** — وَٱتَّقُوا۟ ٱلنَّارَ ٱلَّتِىٓ أُعِدَّتْ لِلْكَٰفِرِينَ

**3:132** — وَأَطِيعُوا۟ ٱللَّهَ وَٱلرَّسُولَ لَعَلَّكُمْ تُرْحَمُونَ

**3:133** — ۞ وَسَارِعُوٓا۟ إِلَىٰ مَغْفِرَةٍ مِّن رَّبِّكُمْ وَجَنَّةٍ عَرْضُهَا ٱلسَّمَٰوَٰتُ وَٱلْأَرْضُ أُعِدَّتْ لِلْمُتَّقِينَ

**3:134** — ٱلَّذِينَ يُنفِقُونَ فِى ٱلسَّرَّآءِ وَٱلضَّرَّآءِ وَٱلْكَٰظِمِينَ ٱلْغَيْظَ وَٱلْعَافِينَ عَنِ ٱلنَّاسِ ۗ وَٱللَّهُ يُحِبُّ ٱلْمُحْسِنِينَ

**3:135** — وَٱلَّذِينَ إِذَا فَعَلُوا۟ فَٰحِشَةً أَوْ ظَلَمُوٓا۟ أَنفُسَهُمْ ذَكَرُوا۟ ٱللَّهَ فَٱسْتَغْفَرُوا۟ لِذُنُوبِهِمْ وَمَن يَغْفِرُ ٱلذُّنُوبَ إِلَّا ٱللَّهُ وَلَمْ يُصِرُّوا۟ عَلَىٰ مَا فَعَلُوا۟ وَهُمْ يَعْلَمُونَ

| Ayat | Token | Karakter | Byte | SHA-256 |
|---|---|---|---|---|
| 3:131 | 5 | 54 | 104 | `dc86d459766f0121e756c97105483ca7418cf79d6f9fc28e0b8ff2341b962e10` |
| 3:132 | 5 | 57 | 110 | `1b23bc76f29fc2db005671ce62e68a53a8ebfd29d3b8b609124132fcda02bbea` |
| 3:133 | 11 | 120 | 229 | `d481a820d10aa24940786b002745eaae8ffe36a998c1a2623afc6bae32d14f92` |
| 3:134 | 13 | 141 | 269 | `7c62b950c2b6ddfe11fea7350be5988ae759e9336b05c45b8eda104e80de3614` |
| 3:135 | 23 | 213 | 404 | `94f846cc661942077f58e2a49abef3673a730278c4777bbd5da6b84ba29044fc` |

**Total rentang: 57 token** (5 + 5 + 11 + 13 + 23). **Kumulatif Surah 3 s.d. 3:135 = 2.253 token** (2.196 s.d. 3:130 + 57). **Kumulatif Juz 4 s.d. 3:135 = 676 token** (619 s.d. 3:130 + 57). **Total lab = 8.369 token + 29 kata Fatihah** (8.312 + 57). 3:135 ayat terpanjang rentang ini (23 token, 213 kar); 3:131 ayat terpendek rentang ini (5 token, 54 kar; 3:132 juga 5 token, 57 kar). Tanda mandiri rentang ini: 3:131 — (tidak ada), 3:132 — (tidak ada), 3:133 ۞×1 (di awal ayat, sesudah kata QAC #0), 3:134 ۗ×1 (sesudah kata QAC #10), 3:135 — (tidak ada) — total 2 tanda mandiri.

| Ayat | QAC | Token spasi mentah Tanzil | Tanda mandiri (bukan token) | Selisih QAC vs naif |
|---|---|---|---|---|
| 3:131 | 5 | 5 | 0 | 0 |
| 3:132 | 5 | 5 | 0 | 0 |
| 3:133 | 11 | 12 | 1 (۞×1) | 0 |
| 3:134 | 13 | 14 | 1 (ۗ×1) | 0 |
| 3:135 | 23 | 23 | 0 | 0 |
| **Total** | **57** | **59** | **2** | **0** |

Selisih token spasi mentah (59) vs QAC (57) = 2, sepenuhnya dijelaskan 2 tanda mandiri. QAC = kata berjenis `word` pada array `words` Quran.com API v4 (5/5/11/13/23 — kata berjenis `end` di akhir tiap ayat dikeluarkan, konvensi yang sama seperti rentang sebelumnya); Bayna.co (tombol mentah 5/5/11/13/23 = QAC 5/5 — lihat §3.8; tidak ada senyawa yang perlu digabung). Hitung naif atas seluruh Surah 3 s.d. 3:135: 2.387 token spasi − 130 tanda mandiri − 4 kata basmalah 3:1 (D-2086) = **2.253** — cocok dengan kumulatif (dihitung ulang sesi ini dari berkas Tanzil).

### §3.2 — Syaddah, tatweel, dan codepoint khusus (Tanzil)

**Syaddah 28; dagger-alif 7; waslah 21; maddah 5; sukun bundar U+06DF 9; hamzah-di-atas U+0654 0; tatweel 0; U+06E2 0; U+06E6 0; U+06E5 0; U+06E7 0; U+06ED 0; tanwin fathatan 1, dammatan 0, kasratan 2; sukun U+0652 26.** Per ayat (nomor kata = penomoran QAC — diverifikasi programatis dari berkas Tanzil, `analisis-teks-3-131-135-posisi.json`):

- **3:131** — syaddah 4 (kata QAC #1, #2, #3, #4), dagger 1 (kata #5 `lil-kāfirīna`), waslah 3 (kata #1, #2, #3), maddah 1 (kata #3 `allatī`), sukun 2 (kata #4, #5), **U+06DF 1 (kata #1 `wa-ittaqū`)**.
- **3:132** — syaddah 3 (kata #2, #3, #4), waslah 2 (kata #2, #3), sukun 2 (kata #4, #5), **U+06DF 1 (kata #1 `wa-aṭīʿū`)**.
- **3:133** — syaddah 7 (kata #4, #5 ×2, #6, #8, #10, #11), dagger 3 (kata #2 `ilā`, kata #8 `l-samāwātu` ×2), waslah 2 (kata #8, #9), maddah 1 (kata #1 `wasāriʿū`), sukun 7 (kata #3, #5, #7, #9 ×2, #10, #11), **U+06DF 1 (kata #1 `wasāriʿū`)**, kasratan 2 (kata #3, #6).
- **3:134** — syaddah 8 (kata #1, #4 ×2, #5 ×2, #10, #11, #12), dagger 1 (kata #6 `wal-kāẓimīna`), waslah 9 (kata #1, #4, #5, #6, #7, #8, #10, #11, #13), maddah 2 (kata #4, #5), sukun 6 (kata #6, #7 ×2, #8, #13 ×2).
- **3:135** — syaddah 6 (kata #1, #9, #14, #15, #16, #18), dagger 2 (kata #4 `fāḥishatan`, kata #19 `ʿalā`), waslah 5 (kata #1, #9, #10, #14, #16), maddah 1 (kata #6 `ẓalamū`), sukun 9 (kata #5, #7, #10 ×2, #11, #13, #17, #22, #23), **U+06DF 6 (kata #3, #6, #8, #10, #18, #21)**, fathatan 1 (kata #4).

**Tidak ada codepoint baru vs Surah 2** (himpunan codepoint rentang ini ⊆ himpunan Surah 2 — diverifikasi programatis atas seluruh 6.236 baris Tanzil). U+06D5 di teks Tanzil rentang ini = 0; **U+06D5 = 0 di seluruh berkas Tanzil** (dihitung ulang sesi ini). **Kumulatif Surah 3 s.d. 3:135 TIDAK BERUBAH: U+06E2 tetap 23; U+06E6 tetap 20; U+0654 tetap 24; U+06E5 tetap 17; U+06E7 tetap 6; U+06ED tetap 1** (dari rentang sebelumnya; tidak satu pun yang berubah). **Tatweel 0 di Tanzil rentang ini** (bandingkan §3.8: Quran.com menambah tatweel di atasnya).

### §3.3 — Transliterasi Latin Bimas — TIDAK TERSEDIA

Medan `latin` API Bimas untuk 3:131–135 **tidak dapat diperoleh sesi ini**: live re-fetch GAGAL (D-4089) dan tidak ada payload tersimpan untuk ayat-ayat ini. **Tidak ada latin yang dikutip di berkas ini.** Jangan isi dari Quran.com atau dari ingatan. Perlu pembacaan langsung ulang (live browser) seperti D-2106.

### §3.4 — Terjemahan Kemenag Edisi Penyempurnaan 2019 — TIDAK TERSEDIA

Medan `translation` API Bimas untuk 3:131–135 **tidak dapat diperoleh sesi ini** (alasan yang sama, D-4089). **Tidak ada terjemahan 2019 yang dikutip di berkas ini — baik verbatim maupun parafrasa.** Perbandingan redaksi §3.7 di bawah ini hanya memuat R33 dan pra-2019; kolom 2019 dikosongkan dengan sengaja dan ditandai TIDAK TERSEDIA. Perlu pembacaan langsung ulang (live browser).

### §3.5 — Catatan kaki Bimas — TIDAK DIKETAHUI

Apakah ada catatan kaki Kemenag di 3:131–135 **tidak diketahui sesi ini** (Bimas tidak terbaca; tidak ada payload). **Jangan tulis "tidak ada catatan kaki"** — itu klaim yang belum terverifikasi. Nomor catatan kaki terakhir yang terverifikasi tetap **no. 86 (3:13)**.

### §3.6 — Terjemahan Inggris — Saheeh International (Quran.com API v4, resource 20)

#### QS 3:131

And fear the Fire, which has been prepared for the disbelievers.

#### QS 3:132

And obey Allāh and the Messenger that you may obtain mercy.

#### QS 3:133

And hasten to forgiveness from your Lord and a garden [i.e., Paradise] as wide as the heavens and earth, prepared for the righteous

#### QS 3:134

Who spend [in the cause of Allāh] during ease and hardship and who restrain anger and who pardon the people - and Allāh loves the doers of good;

#### QS 3:135

And those who, when they commit an immorality or wrong themselves [by transgression], remember Allāh and seek forgiveness for their sins - and who can forgive sins except Allāh? - and [who] do not persist in what they have done while they know.

`<sup>` pada Saheeh: **0 di kelima ayat**. Petik ganda `"` Saheeh: **0 di kelima ayat**. U+00AD (soft hyphen) = 0 pada kelima Saheeh (diperiksa atas payload JSON mentah). Catatan: Saheeh 3:133 **berakhir tanpa titik** ("prepared for the righteous" — tanpa tanda akhir); Saheeh 3:134 berakhir dengan titik-koma ";" (kalimat bersambung ke ayat berikut).

### §3.7 — Perbandingan redaksi: 2019 (TIDAK TERSEDIA) vs Quran.com resource 33 vs pra-2019

Resource 33 (R33) adalah redaksi ketiga, bukan saksi 2019. Teks R33 diambil verbatim dari payload API Quran.com v4; pra-2019 dari AlQuranCloud edisi `id.indonesian`. **Kolom 2019 dikosongkan dengan sengaja (TIDAK TERSEDIA — D-4089).**

- **3:131** — 2019: TIDAK TERSEDIA. / R33: 'Dan peliharalah dirimu dari api neraka, yang telah disiapkan untuk orang-orang kafir.' / pra-2019: 'Dan peliharalah dirimu dari api neraka, yang disediakan untuk orang-orang yang kafir.'
- **3:132** — 2019: TIDAK TERSEDIA. / R33: 'Dan taatlah kepada Allah dan Rasul (Muhammad), agar kamu diberi rahmat.' / pra-2019: 'Dan taatilah Allah dan Rasul, supaya kamu diberi rahmat.'
- **3:133** — 2019: TIDAK TERSEDIA. / R33: 'Dan bersegeralah kamu mencari ampunan dari Tuhanmu dan mendapatkan surga yang luasnya seluas langit dan bumi yang disediakan bagi orang-orang yang bertakwa,' / pra-2019: 'Dan bersegeralah kamu kepada ampunan dari Tuhanmu dan kepada surga yang luasnya seluas langit dan bumi yang disediakan untuk orang-orang yang bertakwa,'
- **3:134** — 2019: TIDAK TERSEDIA. / R33: '(yaitu) orang yang berinfak, baik di waktu lapang maupun sempit, dan orang-orang yang menahan amarahnya dan memaafkan (kesalahan) orang lain. Dan Allah mencintai orang yang berbuat kebaikan,' / pra-2019: '(yaitu) orang-orang yang menafkahkan (hartanya), baik di waktu lapang maupun sempit, dan orang-orang yang menahan amarahnya dan memaafkan (kesalahan) orang. Allah menyukai orang-orang yang berbuat kebajikan.'
- **3:135** — 2019: TIDAK TERSEDIA. / R33: 'dan (juga) orang-orang yang apabila mengerjakan perbuatan keji atau menzalimi diri sendiri,<sup foot_note=135096>1</sup> (segera) mengingat Allah, lalu memohon ampun atas dosa-dosanya, dan siapa (lagi) yang dapat mengampuni dosa-dosa selain Allah? Dan mereka tidak meneruskan perbuatan dosa itu, sedang mereka mengetahui.' / pra-2019: 'Dan (juga) orang-orang yang apabila mengerjakan perbuatan keji atau menganiaya diri sendiri, mereka ingat akan Allah, lalu memohon ampun terhadap dosa-dosa mereka dan siapa lagi yang dapat mengampuni dosa selain dari pada Allah? Dan mereka tidak meneruskan perbuatan kejinya itu, sedang mereka mengetahui.'

Penanda catatan kaki inline R33: **3:131 = 0, 3:132 = 0, 3:133 = 0, 3:134 = 0, 3:135 = 1**. Petik ganda `"` R33: **0 di kelima ayat**; pra-2019: **0 di kelima ayat**. U+00AD = 0 di semua teks R33 dan pra-2019 rentang ini (diperiksa dari JSON mentah — tidak perlu pembersihan). Catatan redaksi lain: R33 3:133 dan 3:134 berakhir koma "," (tanpa titik); pra-2019 3:131 memakai "disediakan" + "orang-orang yang kafir" (R33: "disiapkan" + "orang-orang kafir"); pra-2019 3:132 memakai "taatilah" + "supaya" (R33: "taatlah" + "(Muhammad)" + "agar"); pra-2019 3:133 memakai "kepada ampunan" + "kepada surga" + "untuk" (R33: "mencari ampunan" + "mendapatkan surga" + "bagi"); pra-2019 3:134 memakai "menafkahkan (hartanya)" + "orang" + "Allah menyukai" + "kebajikan" (R33: "berinfak" + "orang lain" + "Dan Allah mencintai" + "kebaikan"); pra-2019 3:135 memakai "menganiaya" + "mereka ingat akan" + "terhadap" + "selain dari pada Allah" + "perbuatan kejinya itu" (R33: "menzalimi" + "(segera) mengingat" + "atas" + "selain Allah" + "perbuatan dosa itu").

### §3.8 — Quran.com API v4 dan Bayna.co

#### (a) Quran.com `text_uthmani` (teks Arab)

| Ayat | Tanzil (kar) | QC (kar) | Sama strict? | Tatweel QC di atas Tanzil | Catatan |
|---|---|---|---|---|---|
| 3:131 | 54 | 55 | TIDAK | kata #5 | 1 tatweel tambahan; QC total 1 vs Tanzil 0 |
| 3:132 | 57 | 57 | YA | — | identik |
| 3:133 | 120 | 121 | TIDAK | kata #8 | 1 tatweel tambahan; QC total 1 vs Tanzil 0 |
| 3:134 | 141 | 142 | TIDAK | kata #6 | 1 tatweel tambahan; QC total 1 vs Tanzil 0 |
| 3:135 | 213 | 214 | TIDAK | kata #4 | 1 tatweel tambahan; QC total 1 vs Tanzil 0 |
| **Total** | **585** | **589** | **1/5 strict; 5/5 sesudah strip tatweel** | **4** | QC total tatweel 4 vs Tanzil 0 |

Perbandingan ketat (`strip tatweel`): 3:131 = 1 tatweel; 3:132 = 0; 3:133 = 1 tatweel; 3:134 = 1 tatweel; 3:135 = 1 tatweel. Seri Surah 3 hingga 3:135: 32/135 (31/130 + 1/5). Seluruh perbedaan QC vs Tanzil rentang ini adalah tatweel; selain itu byte-identik (diperiksa dari JSON mentah, kata-per-kata). Waqf Quran.com = Tanzil 5/5. `words` array `word` counts = QAC 5/5/11/13/23.

**Analisis tatweel Quran.com vs Tanzil (per kata, dari JSON mentah — `text_uthmani` tingkat ayat vs Tanzil):**

- **3:131** — QC tatweel 1 vs Tanzil 0 (tambahan 1: kata #5 `lil-kāfirīna` QC `لِلْكَـٰفِرِينَ` — tatweel 1×).
- **3:132** — QC tatweel 0 vs Tanzil 0 (strict-identik).
- **3:133** — QC tatweel 1 vs Tanzil 0 (tambahan 1: kata #8 `l-samāwātu` QC `ٱلسَّمَـٰوَٰتُ` — tatweel 1×).
- **3:134** — QC tatweel 1 vs Tanzil 0 (tambahan 1: kata #6 `wal-kāẓimīna` QC `وَٱلْكَـٰظِمِينَ` — tatweel 1×).
- **3:135** — QC tatweel 1 vs Tanzil 0 (tambahan 1: kata #4 `fāḥishatan` QC `فَـٰحِشَةً` — tatweel 1×).

**Pola:** semua 4 tatweel tambahan QC jatuh pada kata yang mengandung dagger-alif (U+0670) — konsisten dengan pola rentang-rentang sebelumnya (QC menyisipkan tatweel sebelum dagger-alif).

#### (b) AlQuranCloud `quran-uthmani` (teks Arab)

| Ayat | Sama strict? | Selisih vs Tanzil |
|---|---|---|
| 3:131 | YA | identik |
| 3:132 | YA | identik |
| 3:133 | TIDAK | **U+06E2 ×1** (kata #3 `maghfiratin` — U+06E2 sesudah kasratan) |
| 3:134 | YA | identik |
| 3:135 | YA | identik |

**AlQuranCloud `quran-uthmani` 4/5** (3:131, 3:132, 3:134, 3:135 identik). Waqf AQC = Tanzil 5/5. **Pola AQC U+06E2 muncul kembali** (lihat dossier 3:111–115, 3:116–120, dan 3:121–125 §3.8) — rentang ini 1 tambahan, semuanya U+06E2 (tanpa U+06ED). U+06E2 ini hanya ada di AQC, bukan di Tanzil — kumulatif Tanzil Surah 3 tetap 23 (lihat §3.2).

#### (c) Bayna.co — 200

Tombol mentah: 3:131 = 5, 3:132 = 5, 3:133 = 11, 3:134 = 13, 3:135 = 23. **Tombol mentah = QAC 5/5 tanpa gabung apa pun** (tidak ada pemecahan senyawa *yā-* pada rentang ini; meta "5/5/11/13/23 words" = hitungan tombol mentah). **1 `data-r` mismatch vs QAC** (3:134:10, lihat §4.6); **0 Bayna-r pada lokus tanpa-akar QAC.** Waqf Bayna = Tanzil 5/5.

#### (d) Saheeh International — per ayat

| Ayat | Karakter | `<sup>` | Petik `"` | U+00AD |
|---|---|---|---|---|
| 3:131 | 64 | 0 | 0 | 0 |
| 3:132 | 59 | 0 | 0 | 0 |
| 3:133 | 131 | 0 | 0 | 0 |
| 3:134 | 144 | 0 | 0 | 0 |
| 3:135 | 244 | 0 | 0 | 0 |

#### (e) Quran.com resource 33 (R33) — per ayat

| Ayat | Karakter | `<sup>` | Petik `"` | U+00AD |
|---|---|---|---|---|
| 3:131 | 85 | 0 | 0 | 0 |
| 3:132 | 71 | 0 | 0 | 0 |
| 3:133 | 156 | 0 | 0 | 0 |
| 3:134 | 190 | 0 | 0 | 0 |
| 3:135 | 321 | 1 | 0 | 0 |

#### (f) Batas mushaf

| Batas | Ayat dibuka | Status rentang ini |
|---|---|---|
| Halaman | **67 (dibuka 3:133)** | **BARU** (QC `page_number` + AQC `page` sepakat: 66 untuk 3:131–132, 67 untuk 3:133–135; rentang sebelumnya halaman 66) |
| Rukuk | 55 (dibuka 3:130) | berlanjut (QC `ruku_number` + AQC `ruku` sepakat: 55 untuk 3:131–135) |
| Rubʿ | **27 (dibuka 3:133)** | **BARU** (QC `rub_el_hizb_number` + AQC `hizbQuarter` sepakat: 26 untuk 3:131–132, 27 untuk 3:133–135; rentang sebelumnya rubʿ 26) |
| Juz | 4 (dibuka 3:93) | berlanjut |
| Hizb | 7 | berlanjut |

**Waqf kumulatif Tanzil s.d. 3:135 = 620** (ۖ199/ۗ164/ۚ217/ۙ6/ۘ4/ۛ4/۞26; delta rentang ini ۗ+1, ۞+1). **Surah 3 saja s.d. 3:135 = 130** (ۖ38/ۗ47/ۚ38/۞7).

## §4 — Morfologi dan anotasi

### §4.1 — Tabel morfologi

| Lokus | Kata | Morfologi (QAC) | Akar | Lema | Kelas | Catatan |
|---|---|---|---|---|---|---|
| 3:131:1 | wa-ittaqū | w-q-y | w-q-y | ittaqā | berkonten (T) | |
| 3:131:2 | l-nāra | n-w-r | n-w-r | nār | berkonten (**D**) | DRAF — akar DRAF warisan |
| 3:131:3 | allatī | REL | — | — | fungsi | |
| 3:131:4 | uʿiddat | ʿ-d-d | ʿ-d-d | aʿadda | berkonten (T) | |
| 3:131:5 | lil-kāfirīna | k-f-r | k-f-r | kāfir | berkonten (T) | |
| 3:132:1 | wa-aṭīʿū | ṭ-w-ʿ | ṭ-w-ʿ | aṭāʿa | berkonten (T) | |
| 3:132:2 | l-laha | ʾ-l-h | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:132:3 | wal-rasūla | r-s-l | r-s-l | rasūl | berkonten (T) | |
| 3:132:4 | laʿallakum | laʿalla+PRON | — | — | fungsi | |
| 3:132:5 | turḥamūna | r-ḥ-m | r-ḥ-m | raḥima | berkonten (T) | |
| 3:133:1 | wasāriʿū | s-r-ʿ | s-r-ʿ | sāraʿa | berkonten (T) | |
| 3:133:2 | ilā | ilā | — | — | fungsi | |
| 3:133:3 | maghfiratin | gh-f-r | gh-f-r | maghfirah | berkonten (T) | |
| 3:133:4 | min | min | — | — | fungsi | |
| 3:133:5 | rabbikum | r-b-b | r-b-b | rabb | berkonten (T) | |
| 3:133:6 | wajannatin | j-n-n | j-n-n | jannah | berkonten (T) | |
| 3:133:7 | ʿarḍuhā | ʿ-r-ḍ | ʿ-r-ḍ | ʿarḍ | berkonten (T) | |
| 3:133:8 | l-samāwātu | s-m-w | s-m-w | samāʾ | berkonten (T) | |
| 3:133:9 | wal-arḍu | ʾ-r-ḍ | ʾ-r-ḍ | arḍ | berkonten (T) | |
| 3:133:10 | uʿiddat | ʿ-d-d | ʿ-d-d | aʿadda | berkonten (T) | |
| 3:133:11 | lil-muttaqīna | w-q-y | w-q-y | muttaqī | berkonten (T) | |
| 3:134:1 | alladhīna | REL | — | — | fungsi | |
| 3:134:2 | yunfiqūna | n-f-q | n-f-q | anfaqa | berkonten (T) | |
| 3:134:3 | fī | fī | — | — | fungsi | |
| 3:134:4 | l-sarāi | s-r-r | s-r-r | sarāʾ | berkonten (T) | |
| 3:134:5 | wal-ḍarāi | ḍ-r-r | ḍ-r-r | ḍarāʾ | berkonten (T) | |
| 3:134:6 | wal-kāẓimīna | k-ẓ-m | k-ẓ-m | kāẓim | berkonten (T) | **akar BARU** |
| 3:134:7 | l-ghayẓa | gh-y-ẓ | gh-y-ẓ | ghayẓ | berkonten (T) | |
| 3:134:8 | wal-ʿāfīna | ʿ-f-w | ʿ-f-w | ʿāfin | berkonten (T) | |
| 3:134:9 | ʿani | ʿan | — | — | fungsi | |
| 3:134:10 | l-nāsi | n-w-s | n-w-s | nās | berkonten (**D**) | DRAF — A2 |
| 3:134:11 | wal-lahu | ʾ-l-h | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:134:12 | yuḥibbu | ḥ-b-b | ḥ-b-b | aḥabba | berkonten (T) | |
| 3:134:13 | l-muḥsinīna | ḥ-s-n | ḥ-s-n | muḥsin | berkonten (T) | |
| 3:135:1 | wa-alladhīna | wa+REL | — | — | fungsi | |
| 3:135:2 | idhā | idhā | — | — | fungsi | **saksi ẓarf 98 (DIKUNCI)** — lihat §4.5 |
| 3:135:3 | faʿalū | f-ʿ-l | f-ʿ-l | faʿala | berkonten (T) | |
| 3:135:4 | fāḥishatan | f-ḥ-sh | f-ḥ-sh | fāḥishah | berkonten (T) | |
| 3:135:5 | aw | aw | — | — | fungsi | |
| 3:135:6 | ẓalamū | ẓ-l-m | ẓ-l-m | ẓalama | berkonten (T) | |
| 3:135:7 | anfusahum | n-f-s | n-f-s | nafs | berkonten (T) | |
| 3:135:8 | dhakarū | dh-k-r | dh-k-r | dhakara | berkonten (T) | |
| 3:135:9 | l-laha | ʾ-l-h | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:135:10 | fa-istaghfarū | gh-f-r | gh-f-r | istaghfara | berkonten (T) | |
| 3:135:11 | lidhunūbihim | dh-n-b | dh-n-b | dhanb | berkonten (T) | |
| 3:135:12 | waman | wa+man | — | — | fungsi | |
| 3:135:13 | yaghfiru | gh-f-r | gh-f-r | ghafara | berkonten (T) | |
| 3:135:14 | l-dhunūba | dh-n-b | dh-n-b | dhanb | berkonten (T) | |
| 3:135:15 | illā | illā | — | — | fungsi | |
| 3:135:16 | l-lahu | ʾ-l-h | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:135:17 | walam | wa+lam | — | — | fungsi | |
| 3:135:18 | yuṣirrū | ṣ-r-r | ṣ-r-r | aṣarra | berkonten (T) | |
| 3:135:19 | ʿalā | ʿalā | — | — | fungsi | |
| 3:135:20 | mā | mā | — | — | fungsi | |
| 3:135:21 | faʿalū | f-ʿ-l | f-ʿ-l | faʿala | berkonten (T) | |
| 3:135:22 | wahum | wa+hum | — | — | fungsi | |
| 3:135:23 | yaʿlamūna | ʿ-l-m | ʿ-l-m | ʿalima | berkonten (T) | |

Transliterasi per lokus menurut QAC; transliterasi lengkap ada di `parse-qac-3-131-135.txt` dan `morph-rows-3-131-135.json`.

### §4.2 — Komposisi dan status

- **Total: 57 lokus = 41 berkonten + 16 fungsi + 0 nama diri.** Berkonten: 35 TERVALIDASI + 6 DRAF (ʾ-l-h ×4: 3:132:2, 3:134:11, 3:135:9, 3:135:16; n-w-r ×1: 3:131:2; n-w-s ×1: 3:134:10). Per ayat: 3:131 — 4 berkonten (3 T + 1 D) + 1 fungsi; 3:132 — 4 berkonten (3 T + 1 D) + 1 fungsi; 3:133 — 9 berkonten (9 T) + 2 fungsi; 3:134 — 10 berkonten (8 T + 2 D) + 3 fungsi; 3:135 — 14 berkonten (12 T + 2 D) + 9 fungsi.
- **32 akar berkonten berbeda, 35 lema** — 2 akar berlema >1 pada rentang ini (w-q-y: *ittaqā* 3:131:1, *muttaqī* 3:133:11; gh-f-r: *maghfirah* 3:133:3, *istaghfara* 3:135:10, *ghafara* 3:135:13). Urutan kemunculan pertama: w-q-y *ittaqā*, n-w-r *nār* (D), ʿ-d-d *aʿadda*, k-f-r *kāfir*, ṭ-w-ʿ *aṭāʿa*, ʾ-l-h *Allāh* (D), r-s-l *rasūl*, r-ḥ-m *raḥima*, s-r-ʿ *sāraʿa*, gh-f-r *maghfirah*, r-b-b *rabb*, j-n-n *jannah*, ʿ-r-ḍ *ʿarḍ*, s-m-w *samāʾ*, ʾ-r-ḍ *arḍ*, n-f-q *anfaqa*, s-r-r *sarāʾ*, ḍ-r-r *ḍarāʾ*, k-ẓ-m *kāẓim* (BARU), gh-y-ẓ *ghayẓ*, ʿ-f-w *ʿāfin*, n-w-s *nās* (D), ḥ-b-b *aḥabba*, ḥ-s-n *muḥsin*, f-ʿ-l *faʿala*, f-ḥ-sh *fāḥishah*, ẓ-l-m *ẓalama*, n-f-s *nafs*, dh-k-r *dhakara*, dh-n-b *dhanb*, ṣ-r-r *aṣarra*, ʿ-l-m *ʿalima*.
- **Nama diri: 0** pada rentang ini.
- **Akar DRAF (6 lokus, 3 akar): ʾ-l-h ×4** — 3:132:2, 3:134:11, 3:135:9, 3:135:16 (A1, TAHAN DRAF); **n-w-r ×1** — 3:131:2 (akar DRAF warisan, TAHAN DRAF); **n-w-s ×1** — 3:134:10 (A2, TAHAN DRAF).

### §4.3 — Akar baru

**SATU akar baru pada rentang ini** (pola eksak `| akar |` atas 608 berkas `.md` di `hidden_files` = 0 hit; verifikasi jalur 2/3 — pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat §4.7):

| Akar | Lema | Lokus pertama | Jumlah kejadian di Tanzil | Bukti (QAC + Tanzil-wide) |
|---|---|---|---|---|
| k-ẓ-m | kāẓim | 3:134:6 | 6 | 7 kandidat / 6 tulen, 1 FP (24:40:2 = ẓ-l-m) — lihat §4.7 |

**Total akar lab NAIK 531 → 532 (522 TERVALIDASI, 10 DRAF).** Daftar 10 DRAF lab TIDAK berubah. Akar baru diusulkan TERVALIDASI (§9 butir 1) — klasifikasi QAC di lokus pertama terverifikasi, dan klasifikasi Tanzil-wide kata-per-kata memakai morfologi QAC (lihat §4.7).

### §4.4 — Akar yang sudah ada

31 dari 32 akar rentang ini sudah ada di lab (pola eksak `| akar |` atas 608 berkas `.md` = ≥1 hit, tidak dihitung ulang): w-q-y (130), n-w-r (66), ʿ-d-d (19), k-f-r (209), ṭ-w-ʿ (38), ʾ-l-h (673), r-s-l (87), r-ḥ-m (85), s-r-ʿ (13), gh-f-r (68), r-b-b (216), j-n-n (22), ʿ-r-ḍ (19), s-m-w (73), ʾ-r-ḍ (73), n-f-q (66), s-r-r (18), ḍ-r-r (39), gh-y-ẓ (4), ʿ-f-w (29), n-w-s (161), ḥ-b-b (64), ḥ-s-n (58), f-ʿ-l (54), f-ḥ-sh (7), ẓ-l-m (113), n-f-s (140), dh-k-r (79), dh-n-b (10), ṣ-r-r (3), ʿ-l-m (369) — seluruhnya TERVALIDASI (kecuali ʾ-l-h, n-w-r, n-w-s — ketiganya DRAF warisan). Hit terkecil yang HIT: ṣ-r-r 3, gh-y-ẓ 4, f-ḥ-sh 7 — ketiganya pencatatan akar lab yang sah dari dossier-dossier lama (bukan akar baru).

### §4.5 — Saksi ẓarf: SATU nomor baru DIKUNCI (98)

| Lokus | Bentuk | Label QAC | Akar | Perlakuan |
|---|---|---|---|---|
| 3:135:2 | *idhā* | T — time adverb (ظرف زمان) | — (tanpa akar) | **saksi 98 (DIKUNCI)** (fungsi) |

**Alasan:** klasifikasi mengikuti label QAC — *idhā* 3:135:2 dilabel "time adverb" (T), tanpa akar di head QAC → fungsi. Preseden *idhā* sebagai saksi: saksi 9 (*wa-idhā* 2:117:4), saksi 26 (*idhā* 2:156:2), saksi 96 (*wa-idhā* 3:119:9) dan saksi 97 (*wa-idhā* 3:119:13) — keempatnya T tanpa akar → fungsi, masing-masing mendapat nomor baru per-lokus (§11 B2). **Tidak ada lokus *idh*/*wa-idh* pada rentang ini** — *idhā* adalah kata yang berbeda dari *idh*; aturan maju D-1509/B5 (opsi b — lokus *idh* murni berikutnya melekat pada saksi 74; *wa-idh* tetap tanpa nomor) **tidak terpicu**. **DIKUNCI koordinator 2026-12-01: saksi 98 = *idhā* 3:135:2**; saksi bebas berikutnya **99**.

### §4.6 — Catatan akar dan nama diri

- **Bayna mismatch 3:134:10** (D-4106). Bayna.co memberi `data-r='أنس'` (ʾ-n-s) pada *l-nāsi*, sedangkan QAC memberi akar n-w-s. Ini satu-satunya mismatch Bayna vs QAC rentang ini (1 dari 57 lokus). Preseden yang sama: 3:110:5 *lilnnāsi* — Bayna ʾ-n-s vs QAC n-w-s (dossier 3:106–110). Standar lab adalah morfologi QAC Leeds (`wordmorphology.jsp`); klasifikasi QAC dipertahankan (n-w-s tetap DRAF per A2) dan mismatch dicatat — lihat §9 butir 2.
- **ʾ-l-h — empat lokus DRAF** (3:132:2, 3:134:11, 3:135:9, 3:135:16) — TAHAN DRAF sesuai A1 (D-4101).
- **n-w-r — satu lokus DRAF** (3:131:2 *l-nāra*, lema *nār*) — akar DRAF warisan, TAHAN DRAF (D-4102). Bayna.co di lokus ini sepakat dengan QAC (`data-r='نور'`).
- **n-w-s — satu lokus DRAF** (3:134:10 *l-nāsi*, lema *nās*) — TAHAN DRAF sesuai A2 (D-4103).
- **ʿ-d-d — dua lokus, satu lema *aʿadda*** (3:131:4, 3:133:10) — satu akar (TERVALIDASI).
- **f-ʿ-l — dua lokus, satu lema *faʿala*** (3:135:3, 3:135:21) — satu akar (TERVALIDASI).
- **dh-n-b — dua lokus, satu lema *dhanb*** (3:135:11, 3:135:14) — satu akar (TERVALIDASI).
- **Bayna.co: tombol mentah = QAC 5/5 tanpa gabung** — tidak ada senyawa *yā-* pada rentang ini.

### §4.7 — Verifikasi akar baru

Metode: **verifikasi jalur 2/3** (pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat `verifikasi-akar-baru-3-131-135.py` / `.txt`). Peta karakter-karakter akar (setelah normalisasi *alif*/*hamzah*/*tāʾ marbūṭah* dan strip diacritics) digunakan untuk menghitung kandidat; tiap kandidat diklasifikasi **tulen/FP** dari morfologi QAC (bukan dari heuristik huruf). Klasifikasi QAC atas 6 lokus di luar rentang ini diverifikasi langsung dari halaman `wordmorphology.jsp` (`qac-verif-akar-3-131-135/`):

- **k-ẓ-m** — *wal-kāẓimīna* 3:134:6; 7 kandidat, 6 tulen, 1 FP (3:134:6, 12:84:12 *kaẓīmun*, 16:58:9 *kaẓīmun*, 40:18:8 *kāẓimīna*, 43:17:12 *kaẓīmun*, 68:48:11 *makẓūmun*; FP: 24:40:2 *kaẓulumātin* — QAC ẓ-l-m, "kegelapan"). Klasifikasi QAC pada lokus 3:134:6 = k-ẓ-m; kelima lokus tulen lain diverifikasi QAC = k-ẓ-m; FP diverifikasi QAC = ẓ-l-m. Root family: *kāẓim*/*kaẓīm*/*makẓūm* (3:134:6 *al-kāẓimīna*).

**QAC 57/57 halaman morfologi berhasil di-fetch tanpa kekurangan** (lengkap tanpa head/tokenline hilang — D-4108). **Bayna.co: 1 `data-r` mismatch vs QAC** (3:134:10, lihat §4.6); **0 Bayna-r pada lokus tanpa-akar QAC** (D-4107).

### §4.8 — Terjemahan lema (DIKUNCI koordinator 2026-12-01)

| Akar | Lema | Terjemahan |
|---|---|---|
| k-ẓ-m | kāẓim | menahan (amarah) / mengekang (amarah) |

Terjemahan lema di atas **DIKUNCI koordinator 2026-12-01** (lihat §9 butir 1).

## §5 — Tafsir

### §5.1 — Hamka (Tafsir Al-Azhar), 5/5

#### §5.1.1 — Batas segmen dan ukuran

| Ayat | Offset norm (hamka02.txt) | Panjang segmen | Ekor kutipan | Komentar proper | Halaman (inferensi DRAF) |
|---|---|---|---|---|---|
| 3:131 | 600111–601060 | 948 kar | 61 kar | 853 kar | 925 |
| 3:132 | 601060–603286 | 2.225 kar | 61 kar | 2.145 kar | 925–926 |
| 3:133 | 603286–604548 | 1.261 kar | 194 kar | 1.067 kar | 926 |
| 3:134 | 604548–609850 | 5.301 kar | 92 kar | 5.156 kar | 927–928 |
| 3:135 | 609850–612627 | 2.776 kar | 144 kar | 2.602 kar | 928–929 |
| **Total** | | **12.511 kar** | **552 kar** | **≈ 11.823 kar** | |

Header halaman dalam segmen: 136 kar (5 penanda halaman: "Surat Ali Imran (Ayat 131-134) 925" 34 kar, "926 Tafsir Al-Azhar" 19 kar, "Surat Ali Imran (Ayat 134-135) 927" 34 kar, "928 Tafsir Al-Azhar" 19 kar, "Surat Ali Imran (Ayat 136) 929" 30 kar). Arab chars = 0 di kelima segmen (diperiksa programatis). Penanda batas segmen: `(ayat 131)` di 600111, `(ayat 132)` di 601060, `(pangkal ayat 133)` di 603286, `(ayat 134)` di 604548, `(pangkal ayat 135)` di 609850, `(pangkal ayat 136)` di 612627. **Tidak ada penanda `(pangkal ayat 131)`, `(pangkal ayat 132)`, `(ayat 133)`, `(pangkal ayat 134)`, `(ayat 135)`, `(ayat 136)` di wilayah ini; `(pangkal ayat 136)` di 612627 adalah pembuka segmen 136, di luar rentang ini.** **`(pangkal ayat 131)` = 1 di SELURUH `hamka02.txt`** — tetapi di norm 2010672, jauh di luar wilayah Ali 'Imran (kutipan silang ayat 3:129 dalam pembahasan lain di Juz 5: "Dan bagi Allahlah apa yang ada di semua langit dan apa yang ada di bumi." (pangkal ayat 131)) — **bukan penanda segmen, dan label cetakannya salah** (yang dikutip adalah 3:129, bukan 3:131) (D-4123). **Penanda halaman 901 = 0 di SELURUH berkas** (D-3902/D-3903 tetap TERBUKA). **"922" = 0 di wilayah ini.** Halaman pada rentang ini 925–929 (penanda 925 di norm 600123, tepat sesudah segmen 130; penanda 929 di norm 611486 di dalam segmen 135). Inferensi halaman per ayat di atas adalah DRAF (dari posisi penanda halaman dalam teks).

#### §5.1.2 — Muqaddimah Juz 4

Muqaddimah Juz 4 (10.644 kar) sudah tercatat di dossier 3:91–95 — **dirujuk ulang di sini, jangan hitung ganda**.

#### §5.1.3 — Ringkasan isi (kata-kata sendiri)

**3:131 (853 kar proper).** Sebagaimana larangan riba di al-Baqarah 275–276 menyangkutkan pemakan riba dengan kafir/kuffar, demikian pula di ayat ini. Yang hidup dengan riba selama ini ialah orang kafir, Yahudi dan musyrikin; Tuhan memperingatkan hamba-Nya yang beriman jangan memakan riba pula, sebab besar bahayanya yaitu meruntuhkan masyarakat. Kesalahan besar kaum musyrikin ialah menghisap darah dengan riba; kalau orang beriman berbuat itu pula, apa arti pengakuan berimannya? Mulut tidak kafir, tetapi perbuatan kafir — sama juga dengan kafir, neraka juga tempatnya.

**3:132 (2.145 kar proper).** Taat kepada Allah dan Rasul; dilarang makan riba, hendaklah berhenti dari pekerjaan itu; dan diperintahkan pula memperbanyak sedekah, baik sedekah wajib atau sedekah sunnat (tathawwu'). Barangsiapa meninggalkan makan riba dan membangun takwa, pastilah diberi kemenangan; dan karena ketaatan, diberi janji lagi, yaitu rahmat. *Laʿalla* ("supaya/mudah-mudahan") — bila Tuhan berjanji dengan *laʿalla*, menurut ahli agama janji itu memberikan pengharapan besar sehingga sudah boleh dipastikan. Perumpamaan: seorang kawan yang terdesak datang meminjam uang untuk modal hidup, lalu diberi bukan sebagai hutang melainkan sebagai zakat/hadiah — masyarakat yang berjiwa demikian adalah masyarakat penuh rahmat (kasih-sayang, cinta, santun, pemurah), masyarakat *marhamah* (QS 90:17, al-Balad) — tidak ada benci dan dendam antara miskin dan kaya; si miskin pun turut memelihara kekayaan si kaya karena yakin akan mendapat rahmat juga dari harta itu.

**3:133 (1.067 kar proper).** Tidak pandang kaya, tidak pandang miskin; tidak pandang kedudukan tinggi ataupun derajat rendah — semuanya insaf akan kekurangan diri, semuanya berlomba memohon ampun (dengan mulut dan perbuatan) dan mencari rezeki yang halal, berlomba mengejar surga dengan berbuat amal, tolong-menolong, dan taat kepada Allah dan Rasul. Pelarangan riba dan penganjuran berlomba berbuat baik (berderma, bersedekah, berwakaf, bernazar) mengandung makna yang lebih besar: keselamatan pergaulan hidup di dunia yang didasarkan kepada takwa, bagi keselamatan terus ke akhirat. Ekor segmen mengutip awal 3:134 (194 kar).

**3:134 (5.156 kar proper — segmen terpanjang rentang ini).** Tuntunan terperinci tentang apa yang diperlombakan: kesukaan memberi/menderma untuk mengejar surga yang seluas langit dan bumi — semua bisa masuk, tidak ada perebutan tempat. Dalam waktu senang dan susah; kaya berderma, miskin pun berderma — tidak ada yang bersemangat meminta, semua bersemangat memberi; si miskin pun tidak berjiwa kecil (ilmu untuk diajarkan, tenaga untuk diberikan). Perumpamaan membangun masjid di desa: yang kaya membeli bahan, yang berhutan menebang kayu, tukang bekerja tanpa upah, yang lain gotong-royong mengangkut pasir-batu, kaum ibu memasak — semuanya berlomba. Bila ada yang mengecewakan (pepatah: "Ketika menggarap tanah, cangkul banyak berlebih, tetapi ketika membagi makanan, piring sangat berkurang"; ada yang *thufaily* — malas bekerja tetapi mau makan), mu'min berjiwa besar menahan marah dan memberi maaf — barangkali yang absen itu karena saudaranya meninggal, banjir, ban pecah, atau kecelakaan. Tingkat-tingkat kenaikan takwa: (1) pemurah dalam senang dan susah; (2) pandai menahan marah — bukan tidak ada marah (orang yang tidak marah melihat yang salah adalah orang yang tidak berperasaan), melainkan mengendalikan diri ketika marah; (3) memberi maaf; (4) menahan marah + memberi maaf yang diiringi berbuat baik kepada orang yang nyaris dimarahi itu. Kisah Imam Musa al-Kazhim hendak wudhu subuh: hambanya yang mengantuk menyiramkan air wudhu ke badan beliau; beliau hendak marah, tetapi hamba itu membaca "Wal kazhiminal ghaizha" — beliau menahan marahnya; "Wal 'afina 'anin nas" — beliau memaafkannya; "Wallahu yuhibbul muhsinina" — beliau memerdekakannya ("Anta hurrun liwajhillah!"). Konon dari kisah inilah Musa, cucu Rasulullah keturunan Fatimah dan Ali, diberi gelar "Al-Kazhim". Penutup segmen: manusia tidak luput dari lalai dan alpa, tetapi Tuhan tidak menutup rahmat-Nya — selanjutnya firman Tuhan tentang 3:135 (ekor kutipan 92 kar).

**3:135 (2.602 kar proper).** Entah terlanjur berbuat dosa, entah tertempuh jalan yang salah yang mencelakakan diri sendiri — "lalu mereka ingat akan Allah dan mereka pun memohon ampun dosa-dosa mereka." Di hadapan manusia bisa membela diri, tetapi di hadapan Allah tidak dapat berdusta; jiwa yang dipenuhi iman dan takwa segera sadar akan kebesaran Tuhannya lalu memohon ampun — itulah jiwa mu'min sejati, tidak mengelak dari tanggung jawab. "Padahal siapakah lagi yang akan mengampuni dosa-dosa kalau bukan Allah?" — tetapi ada "tetapi"nya: "Dan tidak mereka berketerusan atas apa yang pernah mereka kerjakan itu, padahal mereka mengetahui." Perdebatan ahli fikir Islam tentang orang yang berterus-terusan berbuat dosa: Khawarij memutuskan "kafir"; Mu'tazilah mengatakan bukan kafir dan bukan pula Islam (*baina wa baina*); Ahlussunnah memberi cap fasik. Setengah ulama: bagaimanapun besar dosa, asal benar-benar taubat niscaya diampuni; bagaimanapun kecil dosa, kalau terus-menerus diperbuat menjadi besarlah dia. Ekor segmen mengutip 3:136 (144 kar).

### §5.2 — Quraish Shihab (Tafsir Al-Mishbah), 5/5 HADIR (131 blok gabung 130–131; 132/133/134 blok sendiri; 135 blok gabung 135–136)

#### §5.2.1 — Batas blok

| Blok | Offset raw (mishbah2.txt) | Norm | Baris | Folio (kalibrasi, DRAF) | Derau kepala | Header halaman | Komentar proper |
|---|---|---|---|---|---|---|---|
| AYAT 130–131 (gabung, dipakai 3:131) | 464073–475843 | 11.515 kar | 10279 | ~186,38 | 123 kar | 193 kar | ≈ 11.199 kar (bersama 130; DIKUNCI dossier lalu) |
| AYAT 132 | 475843–478894 | 2.984 kar | 10517 | ~190,79 | 51 kar ("© pa ace ee - % a KD o ai KU Spel ait tbl") | 41 kar ("Kelompok VII ayat 133 Surah Al ‘Imran (3)") | ≈ 2.892 kar |
| AYAT 133 | 478894–480968 | 2.023 kar | 10579 | ~191,94 | 102 kar | 41 kar ("Surah Al ‘Imran (3) Kelompok VII ayat 134") | ≈ 1.880 kar |
| AYAT 134 | 480968–484821 | 3.776 kar | 10629 | ~192,87 | 147 kar | — | ≈ 3.629 kar |
| AYAT 135–136 (gabung) | 484821–489942 | 4.991 kar | 10701 | ~194,21 | 55 kar | 90 kar (45 + 45) | ≈ 4.846 kar (bersama 136) |

**KELOMPOK VII (AYAT 130–138)** berlanjut sepanjang rentang ini (dibuka di awal blok AYAT 130-131). **Tidak ada penanda AYAT 131 / AYAT 136 / AYAT 138 tersendiri di `mishbah2.txt` wilayah Ali 'Imran (0 masing-masing)** — 131 berbagi blok gabung AYAT 130-131; 135 dan 136 berbagi satu blok gabung AYAT 135-136 (tajuk "AYAT 135-136" di kepala blok, raw 484821); 137 punya penanda sendiri di raw 489942. Penanda AYAT di wilayah Ali 'Imran: AYAT 130 = 2 (464073, 464095 — tajuk kelompok + tajuk blok), AYAT 132 = 1 (475843), AYAT 133 = 1 (478894), AYAT 134 = 1 (480968), AYAT 135 = 1 (484821), AYAT 137 = 1 (489942). Penanda halaman dalam blok: "213" (AYAT 130-131) adalah nomor halaman cetak yang tercetak di dalam teks; folio kalibrasi (~190,79 / ~191,94 / ~192,87 / ~194,21) adalah inferensi dari kalibrasi lama (lihat dossier 3:116–120) — keduanya dicatat, keduanya DRAF. Catatan hitung-ulang: derau kepala + header blok 130–131 dihitung-ulang sesi ini sebesar 147 + 135 kar (selisih 34 kar dari 123 + 193 kar dossier lalu, karena label "AYAT 130 - 138) AYAT 130-131" dihitung sebagai derau di sini); angka proper ≈ 11.199 kar dossier lalu **tetap dipakai** (sudah DIKUNCI koordinator) — selisih 34 kar dicatat, bukan dikoreksi sepihak.

#### §5.2.2 — Ringkasan isi (kata-kata sendiri)

**3:131 (blok gabung 130–131, ≈ 11.199 kar proper — untuk 130 dan 131 bersama; lihat dossier 3:126–130 §5.2.2 untuk uraian 130).** Penempatan ayat riba di tengah uraian Uhud membingungkan sebagian ulama — sebagian berhenti dan berkesimpulan ayat ini tidak perlu dihubungkan dengan ayat sebelumnya. Al-Qaffal: musyrikin membiayai perang (termasuk Uhud) dengan harta riba, maka boleh jadi terlintas di benak Muslimin untuk mengumpulkan biaya perang melalui riba — "Ayat ini turun mengingatkan mereka agar jangan melangkah ke sana" (untuk 3:130, sudah dicatat dossier lalu). Al-Biqa'i: sebab utama malapetaka Uhud adalah pemanah meninggalkan bukit untuk mengambil harta rampasan — harta itu serupa dengan riba. Riwayat Abu Dawud melalui Abu Hurairah: Uṣayrim — "Peristiwa ini dijadikan oleh sementara ulama sebagai sebab turunnya ayat" (untuk 3:130, sudah dicatat dossier lalu). Sayyid Quthb (dipuji asy-Sya'rawi): sebelum melanjutkan uraian perang Uhud, dipaparkan petunjuk tentang pertempuran dalam diri manusia — riba, takwa, ketaatan, infak, menahan amarah, pemaafan, istighfar — agar tampak kesatuan ajaran Islam (*al-wahdat wa asy-syumul*), semuanya kembali ke poros ibadah. Thabathaba'i: tuntunan Ilahi dalam sembilan ayat kelompok ini tidak terlepas dari ayat-ayat Uhud — umat dituntut segera berbuat kebajikan, berinfak, menahan amarah, memaafkan, bersabar; sebelum menghadapi musuh dari luar, kuatkan dulu barisan di dalam. *Aḍʿāfan muḍāʿafatan* bukan syarat larangan (bukan berarti tambahan sedikit menjadi boleh) — sekadar menggambarkan kenyataan Jahiliah; keputusan akhirnya QS 2:279 ("Bagimu pokok hartamu..."). Imam Abu Hanifah (dikutip dari al-Kasysyaf): "Inilah ayat yang paling menakutkan dalam al-Qur'an, karena Allah mengancam orang-orang yang beriman terjerumus ke dalam neraka yang disediakan Allah untuk orang-orang yang kafir." Riba adalah kejahatan ekonomi terbesar — penindasan terhadap yang butuh, "pembunuhan sisi kemanusiaan manusia dan kehormatannya secara bersinambung" (Syekh Muhammad Abduh menilai kafir orang yang mempraktikkan riba walaupun mengakui keharamannya dan mengucapkan syahadat). **Tidak SEIMBANG penuh**: 131 hanya mendapat bagian dari blok gabung yang juga mencakup 130 — dicatat sebagai 5/5 HADIR dengan caveat (§9 butir 7).

**3:132 (2.892 kar proper).** Setelah menekankan secara khusus petunjuk tentang riba, dikemukakan tuntunan umum: kewajiban taat kepada Allah dan Rasul Muhammad saw. Ayat ini menggandengkan kewajiban taat kepada Rasul dengan kewajiban taat kepada Allah — terbaca dari tidak diulangnya kata "taatilah". Dalam konteks larangan riba, ulama memperkenalkan dua jenis riba: riba al-Jahiliyah / riba an-nasi'ah (yang dilarang ayat ini) dan riba al-fadhl (diharamkan Rasul walau tidak ditemukan ayat al-Qur'an yang melarangnya — hadis gandum/emas/perak/kurma/garam "serupa dengan yang serupa dan tangan dengan tangan"). Perintah taat kepada Rasul dalam ayat ini mencakup larangan riba nasi'ah; riba al-fadhl tidak dicakup ayat ini, tetapi tetap haram — di tempat lain Allah berfirman "taatilah Allah dan taatilah Rasul (Nya), dan ulil amri di antara kamu" (QS 4:59), dan pengulangan kata "taatilah" menunjukkan Rasul memiliki kemandirian menetapkan hukum; ulil amri tidak memiliki hak ditaati kecuali sejalan dengan perintah Allah dan Rasul-Nya. Rahmat tidak dijelaskan siapa yang mencurahkannya, agar pikiran mengarah ke semua pihak — sumber segala rahmat, yaitu Allah swt.

**3:133 (1.880 kar proper).** Ketaatan dapat terlaksana tanpa upaya sungguh-sungguh (sekadar yang wajib, mengabaikan sunnah; sekadar menghindari yang haram, melaksanakan yang makruh; sekadar memohon ampun atas dosa besar, melupakan dosa kecil). Ayat ini menganjurkan peningkatan upaya, dilukiskan bagaikan perlombaan/kompetisi — bersegeralah bagaikan orang yang ingin mendahului yang lain menuju ampunan Tuhanmu, dan berlombalah mencapai surga yang lebarnya selebar langit dan bumi, disediakan untuk *al-muttaqin* (yang telah mantap ketakwaannya). "Lebar" surga adalah perumpamaan, bukan harfiah — tidak ada gambaran keluasan yang melebihi langit dan bumi; dan bila lebarnya saja sudah demikian, bagaimana pula panjangnya? Perumpamaan ini mengundang kaum Muslimin agar tidak mempersempit surga dan merasa hanya diri/kelompoknya saja yang akan memasukinya — siapa pun yang berserah diri kepada-Nya, insya Allah akan mendapat tempat yang luas di sana.

**3:134 (3.629 kar proper).** Setelah digambarkan surga, ayat ini menggambarkan sifat-sifat mereka yang wajar menghuninya — berkaitan erat dengan Uhud: karena malapetaka terjadi akibat keinginan memperoleh harta rampasan yang belum waktunya, nasihat pertama adalah berinfak (terus-menerus menafkahkan harta di jalan Allah, baik lapang maupun sempit); karena kesudahan peperangan adalah gugurnya banyak Muslimin yang mengundang penyesalan bahkan kemarahan, sifat kedua adalah menahan amarah, bahkan memaafkan kesalahan orang — dan sangat terpuji mereka yang berbuat kebajikan terhadap yang pernah berbuat salah, karena Allah menyukai mereka. Ketika Rasul mengetahui Hamzah gugur (perut dibedah, hati dikunyah Hindun), beliau bersabda: "Jika Allah menganugerahkan kepadaku kemenangan atas kaum musyrikin Quraisy, pada salah satu pertempuran, maka pasti akan kubalas (kematian Hamzah itu) dengan tiga puluh orang musyrik." Ketika itu Allah menegur Nabi-Nya dengan firman-Nya: "Jika kamu membalas, maka balaslah dengan balasan yang persis sama dengan siksaan yang ditimpakan kepadamu. Akan tetapi jika kamu bersabar, sesungguhnya itulah yang lebih baik bagi orang-orang yang sabar" (QS an-Nahl 16:126) — **narasi implisit, tanpa frasa "turun"** (lihat §5.8). Tiga jenjang sikap menghadapi kesalahan orang lain: (1) menahan amarah — *al-kāẓimīn* mengandung makna penuh dan menutupnya rapat, seperti wadah penuh air lalu ditutup rapat agar tidak tumpah (perasaan tidak bersahabat masih memenuhi hati, tetapi tidak diperturutkan); (2) memaafkan — *al-ʿafw* dari kata *al-ʿafw* yang berarti menghapus (bekas luka hati dihapus, seakan tidak pernah terjadi kesalahan — tetapi boleh jadi tidak terjalin hubungan); (3) berbuat baik kepada yang pernah berbuat salah — inilah yang disukai Allah.

**3:135–136 (4.846 kar proper — untuk 135 dan 136 bersama).** Setelah menjelaskan sikap penghuni surga menghadapi orang lain, ayat ini menjelaskan sikap mereka menghadapi diri sendiri — atau: setelah menyebut peringkat tinggi penghuni surga, kini disebut peringkat di bawah mereka, yaitu mereka yang apabila mengerjakan dengan sengaja atau tidak sadar suatu perbuatan keji (dosa besar, seperti membunuh, berzina, korupsi, mencuri) atau menganiaya diri sendiri (dosa/pelanggaran apa pun), mereka ingat Allah sehingga malu/takut, menyesali perbuatan, bertekad tidak mengulanginya, dan memohon ampun — Allah mengampuni karena Dia Maha Pengampun dan tiada selain-Nya yang dapat memberi ampun. Sesudah bertaubat mereka tidak meneruskan perbuatan kejinya, sedang mereka mengetahui perbuatan itu terlarang. Balasannya ialah ampunan Tuhan Pemelihara mereka atas kesalahan besar maupun kecil, dan surga-surga yang mengalir sungai-sungai di bawahnya, kekal di dalamnya — sungguh baik pahala orang-orang yang beramal. *Fāḥisyah* diterjemahkan perbuatan keji = dosa besar, sedang menganiaya diri = dosa/pelanggaran secara umum termasuk dosa besar; ada juga yang membalik pengertiannya; pendapat ketiga (Muhammad Sayyid Thanthawi): keduanya dua sisi dari setiap kedurhakaan — setiap perbuatan keji berakibat penganiayaan atas diri, demikian pula sebaliknya; atas dasar itu sebagian ulama menegaskan kata *aw* sebelum "menganiaya diri sendiri" berarti "dan". Maksiat yang segera disadari tidak mencabut identitas ketakwaan — betapa realistisnya ajaran al-Qur'an: Allah tidak menutup pintu dan tidak mengharuskan semua orang sebersih kain putih; Dia menerima hamba-hamba-Nya yang berlumuran dosa dan memasukkannya dalam kelompok orang bertakwa selama mereka menyadari kesalahannya — tentu peringkat ketakwaannya belum mencapai peringkat tinggi. Firman-Nya mencakup makna taubat menurut Imam Ghazali: (a) pengetahuan (tentang bahaya dosa), (b) kondisi kejiwaan (penyesalan), (c) perbuatan (meninggalkan dosa + tekad tidak mengulangi) — "mengingat Allah" isyarat kepada penyesalan, "tidak meneruskan" isyarat kepada meninggalkan + tekad, "mereka mengetahui" isyarat kepada pengetahuan. Ayat 136 ("Mereka itu balasannya ialah ampunan...") sama dengan apa yang diperintahkan Allah untuk bergegas memperolehnya (ayat 133) — inti bergegas adalah bergegas melakukan infak, menahan amarah, memaafkan, dan berbuat ihsan.

#### §5.2.3 — pdftotext bukan saksi pengganti

Hitungan penanda AYAT di `mishbah2_pdftotext.txt` wilayah Ali 'Imran (`pd[:716816]`): **AYAT 131 = 0, AYAT 132 = 1 (pos. 531576), AYAT 133 = 1 (pos. 534809), AYAT 134 = 0, AYAT 135 = 1 (pos. 541065), AYAT 136 = 0, AYAT 137 = 0**. Isi AYAT 131/134/136/137 **ada** di `mishbah2.txt` — pdftotext **BUKAN** saksi pengganti (D-4130). Hit-hit pdftotext sesudah pos. 1450901 dan wilayah `mishbah2.txt` ~1,28M adalah Surah an-Nisa' — abaikan.

### §5.3 — Kemenag tahlili (surahquran vs equran), 5/5

| Ayat | surahquran (kar) | equran (kar) | Arab sq / eq | Selisih |
|---|---|---|---|---|
| 3:131 | 639 | 640 | 0 / 0 | norm-sama (selisih mentah 1 kar spasi di equran) |
| 3:132 | 267 | 267 | 0 / 0 | identik |
| 3:133 | 949 | 952 | 0 / 0 | norm-sama (selisih mentah 3 kar spasi di equran) |
| 3:134 | 7.069 | 6.529 | 437 / 0 | **equran menghilangkan 437 kar Arab** (lihat bawah) |
| 3:135 | 2.031 | 1.919 | 85 / 0 | **equran menghilangkan 85 kar Arab** (lihat bawah) |
| **Total** | **10.955** | **10.307** | **522 / 0** | **selisih netto 648 kar** |

**Pola equran menghilangkan matn Arab MUNCUL KEMBALI rentang ini** (D-4136) — berbeda dengan rentang 3:126–130 (eq 0 vs sq 0 kar Arab) dan sama dengan rentang 3:121–125 (eq 0 vs sq 226 kar Arab). Rincian Arab yang dihilangkan equran:

- **3:134 (437 kar Arab di surahquran, 0 di equran)** — 8 gugus: hadis Ahmad ("Peliharalah dirimu dari api neraka meski dengan sepotong kurma...") + riwayatnya; QS aṭ-Ṭalāq 65:7 ("Hendaklah orang yang mempunyai keluasan memberi nafkah..."); QS al-Baqarah 2:276 ("Allah memusnahkan riba dan menyuburkan sedekah"); QS asy-Syūrā 42:37 ("Dan apabila mereka marah segera memberi maaf"); dan 3 potongan ayat 3:134 sendiri ("Dan orang-orang yang menahan amarahnya", "Dan memaafkan (kesalahan) orang lain", "Dan Allah mencintai orang yang berbuat kebaikan").
- **3:135 (85 kar Arab di surahquran, 0 di equran)** — 1 gugus: hadis ad-Dailami dari Ibnu Abbas ("Dosa besar tidak menjadi dosa besar bila segera meminta ampun...").

Selisih non-Arab (648 − 522 = 126 kar): transliterasi makron (eq "fahisyah"/"dhulm"/"Dailami"/"Abbas" vs sq "fāḥisyah"/"ẓulm"/"ad-Dailamī"/"Ibnu Abbās"), gaya kutip (`"` eq vs `“ ”` sq), spasi (termasuk "( miskin )" sq vs "(miskin)" eq), penanda "[ 47 ]" di surahquran 3:134 yang tidak ada di equran, dan tanda ")" nyasar di equran 3:134 sesudah riwayat Ahmad ("(Riwayat Ahmad dalam Musnad-nya). )" — sisa kurung dari matn Arab yang dihapus). 3:131 dan 3:133 norm-sama (selisih mentah hanya spasi di equran); 3:132 identik.

#### Ringkasan isi tahlili (kata-kata sendiri)

**3:131 (639 kar).** Allah memerintahkan kaum Muslimin memelihara diri dan menjauhi perbuatan orang kafir yang tidak mempedulikan apakah harta mereka berasal dari sumber tidak halal seperti riba, memeras kaum lemah dan miskin. Semua cara tidak halal itu membahayakan mereka di dunia dan membawa mereka ke neraka kelak. Imam Abu Hanifah: ayat ini mengandung ancaman yang sangat menakutkan, karena Allah mengancam kaum Muslimin akan memasukkan mereka ke dalam neraka yang disediakan bagi orang-orang kafir bila tidak memelihara diri dari yang dilarang-Nya.

**3:132 (267 kar — tersingkat rentang ini).** Perintah itu diiringi perintah agar kaum Muslimin selalu taat dan patuh kepada perintah Allah dan Rasul-Nya — dengan menaati Allah dan Rasul-Nya itulah mereka akan mendapat limpahan rahmat-Nya dan hidup berbahagia di dunia dan akhirat.

**3:133 (949 kar).** Allah menyuruh kaum Muslimin bersegera meminta ampun bila sewaktu-waktu berbuat dosa dan maksiat, karena manusia tidak luput dari kesalahan dan kekhilafan — kadang karena kuatnya godaan dan tipu daya setan dia terjerumus ke jurang maksiat, kemudian sadar, menyesal, bertobat, dan memohon ampun; Allah Maha Penerima tobat, Maha Pengampun, Maha Penyayang. Bila Muslim selalu menaati perintah Allah dan Rasul-Nya, menjauhi larangan-Nya, dan segera bertobat bila jatuh ke jurang dosa, Allah akan mengampuni dosanya dan memasukkannya ke surga yang amat luas, disediakan untuk orang yang bertakwa.

**3:134 (7.069 kar — terpanjang rentang ini).** Empat sifat orang bertakwa: **Pertama**, menafkahkan harta baik berkecukupan maupun kesempitan (miskin), sesuai kesanggupan — tidak diharuskan jumlah tertentu; si miskin pun boleh memberi nafkah (Aisyah bersedekah sebiji anggur; seorang sahabat bersedekah sebiji bawang; hadis Ahmad: peliharalah dirimu dari api neraka meski dengan sepotong kurma, dan perkenankanlah peminta walau dengan sepotong kuku hewan yang dibakar). Orang kaya dan berkelapangan tentulah sedekah dan dermanya harus disesuaikan dengan kesanggupan — amat janggal bila orang berlimpah kekayaan memberi sama banyaknya dengan orang miskin (QS 65:7). Sifat kikir adalah musuh masyarakat nomor satu; harta yang ditunaikan zakatnya dan didermakan sebagiannya tidak akan berkurang bahkan bertambah (QS 2:276). Imam Ghazali: memerangi sifat buruk dengan membiasakan diri melawan sifat itu — membiasakan berderma menghilangkan kikir berangsur-angsur. **Kedua**, menahan amarah — orang yang memperturutkan amarah tidak dapat mengendalikan akal pikirannya dan melakukan tindakan kejam yang kelak disesalinya; bila marah, tahanlah dahulu, dan setelah menguasai diri barulah bertindak adil sebagai balasan (QS 42:37). Aisyah pernah marah karena tindakan pembantunya tetapi dapat menguasai diri karena takwa ("Alangkah baiknya sifat takwa itu, ia bisa menjadi obat bagi segala kemarahan"); hadis: orang kuat bukanlah yang dapat membanting lawannya, tetapi yang dapat menahan amarahnya. **Ketiga**, memaafkan kesalahan orang lain sedang sanggup membalas setimpal — sulit karena kebiasaan membalas kejahatan dengan kejahatan, tetapi bagi yang tinggi akhlak dan kuat imannya memaafkan itu mudah; membalas kejahatan dengan kejahatan tidak membasmi kejahatan, bahkan meluaskannya; bila dibalas dengan maaf lalu diiringi perbuatan baik, pelaku kejahatan akan sadar dan pintu kejahatan tertutup. **Keempat**, berbuat baik — diiringi kisah al-Baihaqi: seorang jariah milik Ali bin Husain menuangkan air wudhu dari kendi, kendi itu jatuh dan pecah; Ali menatapnya seakan marah; budak itu membaca "Dan orang-orang yang menahan amarahnya" — "Aku telah menahan amarah itu"; "Dan memaafkan (kesalahan) orang lain" — "Aku telah memaafkanmu"; "Dan Allah mencintai orang yang berbuat kebaikan" — "Pergilah, aku telah memerdekakanmu" demi keridaan Allah. (Perbedaan atribusi protagonis dengan Hamka — Musa al-Kazhim — lihat D-4145.)

**3:135 (2.031 kar).** Orang yang mengerjakan perbuatan keji atau menganiaya diri sendiri kemudian segera meminta ampun dan tidak mengulangi lagi. Para mufasir membedakan *fāḥisyah* (perbuatan keji — bahayanya menimpa pelaku dan orang lain/masyarakat, seperti berzina, berjudi, memfitnah) dengan *ẓulm* (menganiaya diri sendiri — bahayanya hanya dirasakan pelaku, seperti memakan makanan haram, memboroskan harta). Mungkin seorang Muslim telanjur mengerjakan dosa besar karena kurang kuat iman, godaan setan, atau sebab lain, tetapi segera insaf, menyesal, memohon ampun, dan bertobat sebenar-benar tobat serta berjanji tidak mengerjakannya lagi — Allah menerima tobatnya. Bila seseorang berbuat dosa (meski bukan dosa besar) terus-menerus tanpa kesadaran hendak menghentikannya dan tanpa penyesalan, dosanya menjadi dosa besar (hadis ad-Dailami dari Ibnu Abbas: "Dosa besar tidak menjadi dosa besar bila segera meminta ampun; dosa kecil akan menjadi dosa besar bila selalu dikerjakan"). Meminta ampun bukan sekadar mengucapkan "Aku memohon ampunan kepada Allah", tetapi harus disertai penyesalan serta janji tidak mengerjakan dosa itu lagi — inilah tobat nasuha, tobat yang diterima Allah.

### §5.4 — Kemenag ringkas (qurano) vs Wajiz (surahquran), 5/5

| Ayat | qurano (kar) | Wajiz (kar) | Verbatim? | Selisih |
|---|---|---|---|---|
| 3:131 | 320 | 320 | YA | identik (norm-sama) |
| 3:132 | 275 | 277 | YA | gaya kutip + spasi (rujukan an-Nisa' 4:59) |
| 3:133 | 504 | 503 | YA | 1 spasi ("m endapatkan" qurano vs "mendapatkan" Wajiz) |
| 3:134 | 649 | 646 | YA | spasi ("lapang ," / "kebaikan ." / "asy-Syura /42") |
| 3:135 | 854 | 853 | YA | 1 spasi ("keji ,") |
| **Total** | **2.602** | **2.599** | **5/5** | hanya artefak |

**F-334: 0 8-gram bersama di kelima ayat** (Wajiz vs blok Mishbah; untuk 131 dipakai blok gabung 130–131, untuk 135 dipakai blok gabung 135–136) — status F-334 **TIDAK BERUBAH**, tidak ada temuan baru (D-4140). **Ringkas = Wajiz verbatim 5/5** (hanya artefak spasi/kutip — D-4141).

### §5.5 — Jalalayn dan Mokhtasar, 5/5

| Ayat | Jalalayn (kar) | Mokhtasar (kar) |
|---|---|---|
| 3:131 | 120 | 198 |
| 3:132 | 65 | 157 |
| 3:133 | 341 | 274 |
| 3:134 | 434 | 326 |
| 3:135 | 581 | 618 |
| **Total** | **1.541** | **1.573** |

#### Ringkasan isi (kata-kata sendiri)

**Jalalayn 3:131 (120 kar).** "Jagalah dirimu dari api neraka yang disediakan bagi orang-orang yang kafir" — janganlah kamu sampai disiksa di dalamnya.

**Jalalayn 3:132 (65 kar — tersingkat rentang ini).** "Taatilah olehmu Allah dan Rasul, supaya kamu beroleh rahmat."

**Jalalayn 3:133 (341 kar).** "Dan bersegeralah kamu" (dengan atau tanpa wau) "kepada keampunan dari Tuhanmu dan kepada surga yang luasnya seluas langit dan bumi" — artinya seluas langit dan bumi bila keduanya disambung; *ʿarḍ* artinya luas — "yang disediakan bagi orang-orang yang bertakwa" kepada Allah dengan mengerjakan taat dan meninggalkan maksiat.

**Jalalayn 3:134 (434 kar).** "Yaitu orang yang mengeluarkan nafkah" dalam menaati Allah "baik di waktu lapang maupun di waktu sempit dan yang dapat menahan amarahnya" hingga tidak melampiaskannya walaupun sebenarnya ia sanggup "dan yang memaafkan kesalahan manusia" yang melakukan keaniayaan kepadanya tanpa membalasnya "dan Allah menyukai orang-orang yang berbuat kebaikan" seperti pekerjaan-pekerjaan yang disebutkan itu dan akan memberi mereka balasan.

**Jalalayn 3:135 (581 kar).** "Dan juga orang-orang yang apabila mereka berbuat kekejian" — artinya dosa yang keji seperti perzinahan — "atau menganiaya diri mereka sendiri" — artinya melakukan dosa yang lebih ringan dari itu, misalnya mencium — "mereka ingat kepada Allah" — maksudnya ingat akan ancaman-Nya — "lalu memohon ampun terhadap dosa-dosa mereka dan siapakah" — artinya tidak ada — "yang dapat mengampuni dosa itu melainkan Allah. Dan mereka tidak meneruskan perbuatan mereka itu" — menghentikannya sama sekali — "sedangkan mereka mengetahui" bahwa apa yang mereka lakukan itu adalah perbuatan maksiat.

**Mokhtasar 3:131 (198 kar).** Buatlah pelindung antara diri kalian dan api neraka yang Allah siapkan bagi orang-orang kafir — dengan mengerjakan amal saleh dan meninggalkan perbuatan yang diharamkan.

**Mokhtasar 3:132 (157 kar).** Taatlah kalian kepada Allah dan Rasul-Nya dengan menjalankan perintah dan menjauhi larangan, agar kalian mendapatkan rahmat di dunia dan di akhirat.

**Mokhtasar 3:133 (274 kar).** Segeralah berbuat kebajikan dan mendekatkan diri kepada Allah dengan melaksanakan beragam jenis ibadah, agar kalian mendapatkan ampunan yang besar dari Allah dan masuk ke surga yang luasnya seluas langit dan bumi, yang Allah siapkan bagi hamba-hamba-Nya yang bertakwa.

**Mokhtasar 3:134 (326 kar).** Orang-orang yang bertakwa ialah orang-orang yang membelanjakan hartanya di jalan Allah dalam keadaan mudah maupun susah, yang menahan amarahnya meskipun sebenarnya mampu melampiaskannya, dan yang memaafkan orang yang berbuat zalim kepadanya. Dan Allah menyukai orang-orang yang berbuat baik yang memiliki perangai semacam itu.

**Mokhtasar 3:135 (618 kar).** Yaitu orang-orang yang apabila melakukan dosa besar atau mengurangi bagian mereka sendiri dengan cara melakukan dosa yang kecil, maka mereka segera ingat kepada Allah dan teringat ancaman-Nya bagi orang-orang yang bermaksiat dan janji-Nya bagi orang-orang yang bertakwa, kemudian menyesali perbuatannya dan memohon kepada Rabbnya agar dosanya ditutupi dan dirinya tidak dihukum atas perbuatan tersebut. Karena tidak ada yang dapat mengampuni dosa selain Allah semata. Dan mereka tidak larut dalam perbuatan dosa tersebut, sedangkan mereka tahu bahwa mereka adalah pendosa, dan Allah mengampuni segala macam dosa.

**Wajiz — catatan tambahan (D-4139).** Wajiz 3:131: peliharalah dirimu dari api neraka lantaran menghalalkan, mempraktikkan, dan memakan riba — praktik riba dapat menghancurkan sistem ekonomi, maka pelaku riba ditempatkan di tempat yang sama dengan orang-orang kafir. Wajiz 3:132: tuntunan umum tentang kewajiban taat kepada Allah dan Rasulullah; rujukan "(Lihat: Surah an-Nisa'/4:59)". Wajiz 3:134: pesan-pesan yang mirip disampaikan pula melalui Surah an-Nahl/16:126; asy-Syura/42:40 dan 43. Wajiz 3:135: perbuatan keji yaitu dosa besar yang akibatnya tidak hanya menimpa diri sendiri tetapi juga orang lain, seperti zina, pembunuhan, dan riba; menzalimi diri sendiri adalah pelanggaran yang akibatnya hanya pada pelaku saja.

### §5.6 — Shihab vs Muntakhab (D-1472)

| Ayat | Shihab (kar) | Muntakhab (kar) | Verbatim? |
|---|---|---|---|
| 3:131 | 130 | 131 | TIDAK (strong) |
| 3:132 | 137 | 138 | TIDAK (strong) |
| 3:133 | 278 | 279 | TIDAK (strong) |
| 3:134 | 441 | 442 | TIDAK (strong) |
| 3:135 | 359 | 360 | TIDAK (strong) |
| **Total** | **1.245** | **1.250** | **5/5 strong** |

**D-1472 kini 169/169 strong** (164+5). Selisih verbatim di kelima ayat hanya titik akhir "." di Muntakhab (Shihab tanpa titik akhir) — dikupas strong-normalizer. Catatan: Shihab 3:135 memuat "memomohon" (typo ganda "momo") — ada di Shihab DAN di Muntakhab (strong match dipertahankan); Shihab 3:134 memuat "kapada" (typo) — ada di keduanya (D-4145).

### §5.7 — Ujaran malaikat 3:47 (E8) — TETAP TERBUKA

Hitung "malaikat" (case-insensitive) per tafsir per ayat:

| Tafsir | 3:131 | 3:132 | 3:133 | 3:134 | 3:135 | Total |
|---|---|---|---|---|---|---|
| Hamka | 0 | 0 | 0 | 0 | 0 | 0 |
| Mishbah | 0 | 0 | 0 | 0 | 0 | 0 |
| Tahlili | 0 | 0 | 0 | 0 | 0 | 0 |
| Jalalayn | 0 | 0 | 0 | 0 | 0 | 0 |
| Mokhtasar | 0 | 0 | 0 | 0 | 0 | 0 |
| Wajiz | 0 | 0 | 0 | 0 | 0 | 0 |

"Jibril" (case-insensitive) = **0 di semua tafsir rentang ini**. **E8 tetap TERBUKA s.d. 3:135** (D-4144). Rentang ini tidak menyumbang satu pun hit baru — tidak ada bahan baru tentang tutup ujaran 3:47.

### §5.8 — Asbab al-nuzul (10 pola — tambah "ayat ini turun" dan "turun ketika")

Kesepuluh pola diterapkan pada Hamka, Mishbah, tahlili (equran + surahquran), ringkas/Wajiz, Jalalayn, Mokhtasar, Shihab, Muntakhab: "asbab", "sebab turun", "turun berkenaan dengan", "diturunkanlah ayat ini", "turunnya ayat", "sebab", "diturunkan", "turunlah ayat", **"ayat ini turun" (BARU)**, **"turun ketika" (BARU)**. **Kedua pola baru: 0 hit rentang ini. Delapan pola lama: hanya 1 hit — dan hit itu bukan klaim baru:**

1. **"sebab turun" ×1 di Mishbah AYAT 130-131** — "Peristiwa ini dijadikan oleh sementara ulama sebagai sebab turunnya ayat..." — peristiwa Uṣayrim sebagai sebab turunnya **3:130**. Hit ini berada di blok gabung yang dipakai 3:131, tetapi klaimnya adalah klaim 3:130 yang **sudah dicatat dossier 3:126–130 (D-4068)** — BUKAN klaim baru untuk 3:131–135 (D-4142).
2. **"ayat ini turun" ×1 di blok yang sama** — "Ayat ini turun mengingatkan mereka agar jangan melangkah ke sana" (al-Qaffal) — juga untuk **3:130**, sudah dicatat dossier lalu (D-4068). Hit ini sekaligus menjadi **verifikasi pertama pola ke-9**: pola baru itu menangkap klaim yang memang sudah dikenal, dan tidak menangkap klaim baru pada rentang ini.

**Klaim asbab formal baru untuk 3:131–135: NOL.** Tidak ada klaim asbab baru yang diusulkan.

**Narasi implisit (tanpa frasa "turun") — dicatat sebagai narasi nuzul implisit, bukan klaim asbab formal:** Mishbah 3:134 — Nabi bersabda akan membalas kematian Hamzah dengan tiga puluh orang musyrik, lalu "Allah menegur Nabi-Nya dengan firman-Nya" (QS an-Nahl 16:126) — menarasikan teguran Ilahi tanpa menyatakan "turun" (D-4143). Catatan: teguran itu sendiri adalah QS 16:126, bukan 3:134 — ayat 3:134 hanya dipahami dalam cahayanya.

**Hit-hit lain adalah pemakaian biasa, BUKAN klaim asbab:** Hamka "sebab" (131: 1, 132: 1, 133: 0, 134: 4, 135: 3) semuanya kausal ("sebab besar bahayanya yaitu meruntuhkan masyarakat"; "sebab telah mencapai suatu masyarakat yang penuh rahmat"; "Sebab di dalam pekerjaan membangun masyarakat..."; "Sebab kemudian ternyata..."; "itulah sebabnya Saiyidina Musa..."; "Sebab itu selanjutnya firman Tuhan..."; "Maka oleh sebab itu jiwa telah dipenuhi..."; "Sebab si hamba telah menyesali..."; "Itulah sebabnya maka panjang-lebar pembicaraan ahli-ahli fikir Islam..."); hit "turun" di Hamka 134 ×1 adalah substring **"keturunan"** ("cucu Rasulullah s.a.w. keturunan Fatimah dan Ali bin Abu Thalib") — bukan kata nuzul; "diturunkan" = 0 di semua segmen Hamka rentang ini.

**Klaim kronologi nuzul baru: tidak ada.** Klaim "mula-mula/pertama diturunkan tentang haramnya riba" untuk 3:130 sudah dicatat dossier lalu.

Semua asbab tetap TAHAN DRAF sampai verifikasi dari sumber asbab primer (§11 C).

## §6 — Keputusan dan status akhir

| Butir | Status |
|---|---|
| Token | 57 (5/5/11/13/23); kumulatif Surah 3 = 2.253; Juz 4 = 676; total lab = 8.369 + 29 Fatihah |
| Akar baru | 1 (k-ẓ-m — di 3:134); total lab 531 → 532 (522 T, 10 D) |
| Saksi ẓarf baru | 1 — saksi 98 = *idhā* 3:135:2 (T, tanpa akar → fungsi) (DIKUNCI); bukan *idh* (D-1509 tidak terpicu); saksi bebas berikutnya 99 |
| Halaman | 67 BARU (dibuka 3:133); 66 untuk 3:131–132 |
| Rukuk | 55 berlanjut (dibuka 3:130) |
| Rubʿ | 27 BARU (dibuka 3:133) |
| Bimas | GAGAL ke-27; lubang 120 ayat (3:16–135); 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Hamka | 5/5 (12.511 kar; proper ≈ 11.823 kar; halaman 925–929; `(pangkal ayat 131)` = 1 di luar wilayah, label cetakan salah) |
| Mishbah | 5/5 HADIR (131 blok gabung 130–131; 132/133/134 blok sendiri; 135 blok gabung 135–136 — tidak SEIMBANG penuh) |
| Tahlili | 5/5 (pola Arab MUNCUL KEMBALI: 134 eq 0 vs sq 437 kar Arab; 135 eq 0 vs sq 85 kar Arab) |
| Ringkas | 5/5 (= Wajiz verbatim; F-334 0 8-gram) |
| Jalalayn | 5/5 |
| Mokhtasar | 5/5 |
| D-1472 | 169/169 strong |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah) |
| E8 | TERBUKA s.d. 3:135 (0 hit "malaikat"/"Jibril" di semua tafsir rentang ini) |
| Asbab | 0 klaim formal baru (10 pola → "sebab turun" ×1 + "ayat ini turun" ×1, keduanya klaim 3:130 lama, sudah D-4068) |
| Nomor D berikutnya | D-4156 |

## §7 — Butir DRAF (D-4081–D-4155, 75 butir)

### §7.1 — Teks dan terjemahan (D-4081–D-4100)

| No. | Butir | Bukti |
|---|---|---|
| D-4081 | Token 5/5/11/13/23 = 57; kumulatif Surah 3 = 2.253; Juz 4 = 676; total lab = 8.369 + 29 Fatihah; spasi mentah 59 − 2 tanda mandiri = 57 | §3.1 |
| D-4082 | Codepoint rentang ini + kumulatif Surah 3 TIDAK BERUBAH (U+06E2 23, U+06E6 20, U+0654 24, U+06E5 17, U+06E7 6, U+06ED 1; syaddah 28, dagger 7, waslah 21, maddah 5, U+06DF 9, sukun 26, fathatan 1, kasratan 2) | §3.2; `analisis-teks-3-131-135-posisi.json` |
| D-4083 | QC tatweel 3:131 kata #5 `lil-kāfirīna` (+1) | §3.8(a) |
| D-4084 | QC tatweel 3:133 kata #8 `l-samāwātu` (+1) | §3.8(a) |
| D-4085 | QC tatweel 3:134 kata #6 `wal-kāẓimīna` (+1) | §3.8(a) |
| D-4086 | QC tatweel 3:135 kata #4 `fāḥishatan` (+1); QC strict 1/5 (hanya 3:132); total 4 tatweel tambahan; seri Surah 3: 32/135 | §3.8(a) |
| D-4087 | AQC U+06E2 3:133 kata #3 `maghfiratin` (+1, AQC saja; Tanzil tetap 23) | §3.8(b) |
| D-4088 | AQC 4/5 identik strict (131, 132, 134, 135); hanya 3:133 berbeda | §3.8(b) |
| D-4089 | Bimas gagal ke-27 (403 ×2, badan 34 byte `{"code":403,"message":"Forbidden"}`; shell Angular 4.999 byte); lubang 120 ayat (3:16–135) | §3.3–§3.5; `bimas-3-131-attempt.json`, `bimas-quran-3-131-attempt.json`, `bimas-site-3-attempt-131-135.html` |
| D-4090 | Saheeh `<sup>` 0 semua ayat; petik 0 semua ayat; 3:133 tanpa titik akhir; 3:134 berakhir ";" | §3.6, §3.8(d) |
| D-4091 | R33 `<sup>`: 135 = 1, lain 0; petik 0; pra-2019: 0 sup, 0 petik; R33 3:133/3:134 berakhir koma | §3.7, §3.8(e) |
| D-4092 | Waqf 3:133 ۞ di awal ayat (sesudah kata QAC #0) | §3.1 |
| D-4093 | Waqf 3:134 ۗ sesudah kata QAC #10 | §3.1 |
| D-4094 | Waqf 3:131/3:132/3:135 — tidak ada tanda mandiri | §3.1 |
| D-4095 | Halaman 67 BARU (dibuka 3:133); 131–132 halaman 66 | §3.8(f) |
| D-4096 | Rubʿ 27 BARU (dibuka 3:133); rukuk 55 berlanjut; hizb 7 berlanjut | §3.8(f) |
| D-4097 | Waqf kumulatif 620 (ۖ199/ۗ164/ۚ217/ۙ6/ۘ4/ۛ4/۞26); Surah 3 saja 130 | §3.8(f) |
| D-4098 | Bayna tombol mentah = QAC 5/5 tanpa gabung (5/5/11/13/23) | §3.8(c) |
| D-4099 | R33 vs pra-2019: 131 "disiapkan"/"disediakan"; 132 "taatlah (Muhammad)/agar" vs "taatilah/supaya"; 133 "mencari/mendapatkan/bagi" vs "kepada/kepada/untuk"; 134 "berinfak/orang lain/mencintai/kebaikan" vs "menafkahkan/orang/menyukai/kebajikan"; 135 "menzalimi/(segera) mengingat/atas/selain Allah/perbuatan dosa itu" vs "menganiaya/mereka ingat akan/terhadap/selain dari pada Allah/perbuatan kejinya itu" | §3.7 |
| D-4100 | Hitungan codepoint rentang: syaddah 28, dagger 7, waslah 21, maddah 5, U+06DF 9, sukun 26, fathatan 1, kasratan 2, U+0654 0, tatweel 0 | §3.2 |

### §7.2 — Anotasi (D-4101–D-4117)

| No. | Butir | Bukti |
|---|---|---|
| D-4101 | ʾ-l-h ×4 DRAF (3:132:2, 3:134:11, 3:135:9, 3:135:16) — A1 TAHAN DRAF | §4.1–§4.2 |
| D-4102 | n-w-r ×1 DRAF (3:131:2 *l-nāra*, lema *nār*) — akar DRAF warisan, TAHAN DRAF | §4.1–§4.2, §4.6 |
| D-4103 | n-w-s ×1 DRAF (3:134:10 *l-nāsi*, lema *nās*) — A2 TAHAN DRAF | §4.1–§4.2, §4.6 |
| D-4104 | Akar baru k-ẓ-m (*kāẓim*, 3:134:6; 6 tulen / 7 kandidat, 1 FP 24:40:2 = ẓ-l-m) | §4.3, §4.7 |
| D-4105 | Saksi ẓarf 98 (DIKUNCI): *idhā* 3:135:2 (T, time adverb, tanpa akar → fungsi); preseden saksi 9, 26, 96, 97 | §4.5 |
| D-4106 | Bayna mismatch 3:134:10 (Bayna ʾ-n-s vs QAC n-w-s; preseden 3:110:5) | §4.6, §4.7 |
| D-4107 | Bayna.co: 1 mismatch; 0 Bayna-r pada lokus tanpa-akar QAC | §3.8(c), §4.7 |
| D-4108 | QAC 57/57 halaman morfologi berhasil (tanpa kekurangan) | §4.7 |
| D-4109 | w-q-y dua lema (ittaqā 3:131:1, muttaqī 3:133:11) | §4.2 |
| D-4110 | gh-f-r tiga lema (maghfirah 3:133:3, istaghfara 3:135:10, ghafara 3:135:13) | §4.2 |
| D-4111 | ʿ-d-d dua lokus, satu lema aʿadda (3:131:4, 3:133:10) | §4.2 |
| D-4112 | f-ʿ-l dua lokus (3:135:3, 3:135:21); dh-n-b dua lokus (3:135:11, 3:135:14) | §4.2 |
| D-4113 | ṣ-r-r BUKAN akar baru (3 hit pola eksak) | §4.4 |
| D-4114 | dh-n-b BUKAN akar baru (10 hit); f-ḥ-sh BUKAN akar baru (7 hit); gh-y-ẓ BUKAN akar baru (4 hit) | §4.4 |
| D-4115 | 32 akar berbeda, 35 lema; komposisi 41 berkonten (35 T + 6 D) + 16 fungsi + 0 nama diri | §4.2 |
| D-4116 | Tidak ada lokus *idh*/*wa-idh* pada rentang ini; *idhā* kata berbeda; aturan maju D-1509/B5 tidak terpicu | §4.5 |
| D-4117 | Terjemahan lema k-ẓ-m (DIKUNCI): "menahan (amarah) / mengekang (amarah)" | §4.8 |

### §7.3 — Tafsir (D-4118–D-4145)

| No. | Butir | Bukti |
|---|---|---|
| D-4118 | Hamka 3:131 — riba = perbuatan kafir; 948 kar, proper 853, hal. 925 | §5.1.3 |
| D-4119 | Hamka 3:132 — *laʿalla* = janji yang boleh dipastikan; masyarakat *marhamah* (QS 90:17); 2.225 kar, proper 2.145, hal. 925–926 | §5.1.3 |
| D-4120 | Hamka 3:133 — berlomba memohon ampun; 1.261 kar, proper 1.067, hal. 926; ekor kutipan 134 (194 kar) | §5.1.3 |
| D-4121 | Hamka 3:134 — 4 tingkat takwa; kisah Musa al-Kazhim; 5.301 kar, proper 5.156, hal. 927–928 | §5.1.3 |
| D-4122 | Hamka 3:135 — Asy'ari/Mu'tazilah/Khawarij tentang dosa berterusan; 2.776 kar, proper 2.602, hal. 928–929; ekor kutipan 136 (144 kar) | §5.1.3 |
| D-4123 | Hamka: `(pangkal ayat 131)` = 1 di seluruh berkas (norm 2010672, kutipan silang 3:129 di Juz 5, label cetakan salah) — bukan penanda segmen; D-3902/D-3903 tetap TERBUKA (halaman 901 = 0; "922" = 0 di wilayah ini) | §5.1.1 |
| D-4124 | Hamka: header halaman 136 kar (5 marker); ekor kutipan 552 kar; Arab 0; total 12.511 kar, proper ≈ 11.823 kar | §5.1.1 |
| D-4125 | Mishbah 3:131 memakai blok gabung 130–131 (norm 11.515 kar; proper ≈ 11.199 kar bersama 130 — DIKUNCI dossier lalu; hitung-ulang sesi ini 11.233 kar, selisih 34 kar dari cara hitung header/label, dicatat bukan dikoreksi) | §5.2.1–§5.2.2 |
| D-4126 | Mishbah AYAT 132 blok sendiri (norm 2.984 kar; derau 51; header 41; proper ≈ 2.892; riba nasi'ah vs riba al-fadhl; QS 4:59) | §5.2.1–§5.2.2 |
| D-4127 | Mishbah AYAT 133 blok sendiri (norm 2.023 kar; derau 102; header 41; proper ≈ 1.880; lebar surga perumpamaan) | §5.2.1–§5.2.2 |
| D-4128 | Mishbah AYAT 134 blok sendiri (norm 3.776 kar; derau 147; proper ≈ 3.629; kisah Nabi/Hamzah + an-Nahl 16:126; tiga jenjang kāẓim/ʿafw/iḥsān) | §5.2.1–§5.2.2 |
| D-4129 | Mishbah AYAT 135-136 blok gabung (norm 4.991 kar; derau 55; header 90; proper ≈ 4.846 kar bersama 136; fāḥisyah = dosa besar; Thanthawi *aw* = dan; Ghazali 3 unsur taubat) | §5.2.1–§5.2.2 |
| D-4130 | Mishbah pdftotext AYAT 132 = 1, AYAT 133 = 1, AYAT 135 = 1; AYAT 131/134/136/137 = 0 — pdftotext BUKAN saksi pengganti | §5.2.3 |
| D-4131 | Tahlili 3:131 (639 kar; Abu Hanifah — ayat paling menakutkan) | §5.3 |
| D-4132 | Tahlili 3:132 (267 kar — tersingkat) | §5.3 |
| D-4133 | Tahlili 3:133 (949 kar; bersegera memohon ampun) | §5.3 |
| D-4134 | Tahlili 3:134 (7.069 kar — terpanjang; 4 sifat; Aisyah; Ali bin Husain) | §5.3 |
| D-4135 | Tahlili 3:135 (2.031 kar; tobat nasuha; hadis ad-Dailami) | §5.3 |
| D-4136 | Tahlili eq vs sq: pola Arab MUNCUL KEMBALI (3:134 eq 0 vs sq 437 kar Arab, 8 gugus; 3:135 eq 0 vs sq 85 kar Arab, 1 hadis; 131–133 0 kar Arab kedua sumber); selisih lain transliterasi/kutip/spasi + "[47]" hilang di eq 134 + ")" nyasar di eq 134 | §5.3 |
| D-4137 | Jalalayn 131–135 (120/65/341/434/581; 132 tersingkat 65 kar; 135 fāḥisyah = perzinahan, ẓulm = dosa ringan spt mencium) | §5.5 |
| D-4138 | Mokhtasar 131–135 (198/157/274/326/618) | §5.5 |
| D-4139 | Wajiz 3:131 (riba → neraka, hancurkan sistem ekonomi) + 3:132 (rujuk an-Nisa' 4:59) + 3:134 (rujuk an-Nahl 16:126, asy-Syura 42:40,43) + 3:135 (fāḥisyah termasuk riba) | §5.5 |
| D-4140 | F-334: 0 8-gram bersama ringkas–Mishbah di kelima ayat; status F-334 TIDAK BERUBAH | §5.4 |
| D-4141 | Ringkas = Wajiz verbatim 5/5 (artefak saja: 132 gaya kutip + spasi; 133/135 1 spasi; 134 spasi) | §5.4 |
| D-4142 | Asbab: 10 pola → 0 klaim baru; "sebab turun" ×1 + "ayat ini turun" ×1 di blok 130–131 adalah klaim 3:130 lama (Uṣayrim, al-Qaffal — sudah D-4068); pola ke-9 "ayat ini turun" dan ke-10 "turun ketika" 0 hit baru | §5.8 |
| D-4143 | Narasi implisit: Mishbah 134 (Nabi hendak balas Hamzah 30 musyrik → teguran an-Nahl 16:126, tanpa frasa "turun"); Hamka 134 "turun" ×1 adalah substring "keturunan"; semua "sebab" Hamka kausal | §5.8 |
| D-4144 | E8 tetap TERBUKA s.d. 3:135 — "malaikat"/"Jibril" ci = 0 di semua tafsir rentang ini | §5.7 |
| D-4145 | Shihab 3:135 "memomohon" + Shihab 3:134 "kapada" (typo, ada di Shihab dan Muntakhab — D-1472 strong); Hamka vs tahlili: protagonis kisah budak-air berbeda (Musa al-Kazhim vs Ali bin Husain) — perbedaan atribusi, dicatat | §5.6, §5.1.3, §5.3 |

### §7.4 — Validasi (D-4146–D-4155)

| No. | Butir | Bukti |
|---|---|---|
| D-4146 | 1 akar baru k-ẓ-m; total lab 531 → 532 (522 T, 10 D) | §4.3 |
| D-4147 | Saksi ẓarf 98 (DIKUNCI) (*idhā* 3:135:2); saksi bebas berikutnya 99 | §4.5 |
| D-4148 | Bimas gagal ke-27; lubang 120 ayat (3:16–135) | §3.4, §6 |
| D-4149 | E8 tetap TERBUKA s.d. 3:135 | §5.7 |
| D-4150 | D-1472 169/169 strong | §5.6 |
| D-4151 | D-1503 tidak berubah (98/773 strip-۞, 97/772 keep-۞); 70 frasa unik (2-kata 28 + 3-kata 42) | §8 |
| D-4152 | Halaman 67 BARU (dibuka 3:133); rubʿ 27 BARU (dibuka 3:133); rukuk 55 berlanjut | §3.8(f) |
| D-4153 | Mishbah 5/5 HADIR (131 blok gabung 130–131; 132/133/134 blok sendiri; 135 blok gabung 135–136) | §5.2 |
| D-4154 | Ringkas = Wajiz verbatim 5/5; F-334 0 8-gram | §5.4 |
| D-4155 | Tahlili eq vs sq: pola Arab MUNCUL KEMBALI (134: 437 kar; 135: 85 kar) | §5.3 |

## §8 — Paralelisme (D-1503)

**D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Kelima ayat grup ukuran 1 (tidak ada ayat-identik baru). Frasa unik (kata-murni, 1/1) rentang ini: **70** — 2-kata 28 + 3-kata 42 (3:131 = 5, 3:132 = 4, 3:133 = 8, 3:134 = 17, 3:135 = 36). Tautan terkuat:

- **3:131** ≡ 2:24 — *uʿiddat lil-kāfirīna* 2/2; *l-nāra allatī* 5/5 (2:24, 3:131, 34:42, 52:14, 56:71).
- **3:132** ≡ 3:32/4:59/4:69/8:27 — *l-laha wal-rasūla* 5/5; *wa-aṭīʿū l-laha* 6/6 (3:132, 5:92, 8:1, 8:46, 58:13, 64:12); *laʿallakum turḥamūna* 7/7.
- **3:133** ≡ 57:21 — *ilā maghfiratin min rabbikum wajannatin ʿarḍuhā* 2/2 (rangkaian 6 kata); *maghfiratin min rabbikum* 2/2; *l-samāwātu wal-arḍu* 133/133.
- **3:134** ≡ 3:148/5:93 — *wal-lahu yuḥibbu l-muḥsinīna* 3/3; *alladhīna yunfiqūna* 5/5; *yuḥibbu l-muḥsinīna* 5/5.
- **3:135** ≡ 7:28 — *faʿalū fāḥishatan* 2/2; ≡ 39:53 — *yaghfiru l-dhunūba* 2/2; *wa-alladhīna idhā* 4/4 (3:135, 25:67, 25:73, 42:39); *illā l-lahu* 19/19.

## §9 — Putusan koordinator (DIKUNCI koordinator 2026-12-01)

1. **Satu akar baru — DIKUNCI sebagai TERVALIDASI** — k-ẓ-m (total lab 531 → **532**; 522 T, 10 D) — **beserta terjemahan lema §4.8** (kāẓim "menahan (amarah) / mengekang (amarah)"). 0-hit pola eksak diverifikasi ulang koordinator (D-4104, D-4117).
2. **Saksi ẓarf 98 — DIKUNCI: *idhā* 3:135:2** (T, time adverb, tanpa akar → fungsi). Preseden saksi 9 (*wa-idhā* 2:117:4), saksi 26 (*idhā* 2:156:2), saksi 96/97 (*wa-idhā* 3:119:9/13). *Idhā* adalah kata yang berbeda dari *idh* — D-1509/B5 tidak terpicu. Saksi bebas berikutnya **99** (D-4105, D-4116).
3. **Asbab — NOL klaim baru — DIKUNCI.** Kesepuluh pola diterapkan; satu-satunya hit ("sebab turun" ×1, "ayat ini turun" ×1 di blok 130–131) adalah klaim 3:130 lama (Uṣayrim + al-Qaffal, sudah D-4068). Pola ke-9 "ayat ini turun" terverifikasi menangkap klaim yang sudah dikenal dan tidak menangkap klaim baru pada rentang ini; pola ke-10 "turun ketika" 0 hit. Narasi implisit Mishbah 134 (teguran an-Nahl 16:126) dicatat sebagai narasi nuzul implisit, bukan klaim asbab formal (D-4142, D-4143).
4. **Bimas gagal ke-27 (lubang 120 ayat, 3:16–135) — TERBUKA, eskalasi ke agen induk — DIKUNCI** (perlu pembacaan langsung Bimas — live browser — untuk 2019/latin/catatan kaki/waqf 3:131–135) (D-4148).
5. **Tahlili eq vs sq: pola Arab MUNCUL KEMBALI — DIKUNCI** (3:134 eq 0 vs sq 437 kar Arab, 8 gugus; 3:135 eq 0 vs sq 85 kar Arab, 1 hadis; 131–133 0 kar Arab kedua sumber) — variasi sumber, bukan kesalahan lab (D-4136, D-4155).
6. **Hamka vs tahlili: protagonis kisah budak-air berbeda — DIKUNCI** (Hamka: Musa al-Kazhim; tahlili: Ali bin Husain) — perbedaan atribusi antarsumber, bukan koreksi sepihak (D-4145).
7. **Mishbah 131–135 berbagi blok gabung (tidak SEIMBANG penuh) — DIKUNCI** sebagai 5/5 HADIR dengan caveat (131 blok gabung 130–131; 135 blok gabung 135–136) (D-4153).
8. **Hamka `(pangkal ayat 131)` = 1 di luar wilayah — DIKUNCI** (norm 2010672, kutipan silang 3:129 di Juz 5 dengan label cetakan "pangkal ayat 131" yang salah) — bukan penanda segmen; D-3902/D-3903 tetap TERBUKA (D-4123).
9. **Mishbah pdftotext AYAT 132 = 1, AYAT 133 = 1, AYAT 135 = 1; AYAT 131/134/136/137 = 0 — DIKUNCI.** Isi ada di `mishbah2.txt`; pdftotext BUKAN saksi pengganti (D-4130).
10. **E8 tetap TERBUKA s.d. 3:135 — DIKUNCI** ("malaikat"/"Jibril" ci = 0 di semua tafsir rentang ini) (D-4149).
11. **Bayna mismatch n-w-s vs ʾ-n-s (3:134:10) — DIKUNCI** (QAC n-w-s dipertahankan sebagai standar lab; Bayna ʾ-n-s dicatat sebagai perbedaan analisis akar; preseden 3:110:5) (D-4106).

---
*Dossier selesai 2026-12-01. Nomor D berikutnya: D-4156. Saksi ẓarf bebas berikutnya: 99.*
