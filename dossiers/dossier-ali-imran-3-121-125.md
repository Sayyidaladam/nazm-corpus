# Dossier Ali 'Imran — QS 3:121–125

**Rentang:** QS 3:121–125 (5 ayat). **Butir DRAF:** D-3931–D-4005 (75 butir, §7).
**Status dossier:** SELESAI, menunggu verifikasi koordinator 2026-12-01.
**Berkas kerja:** `analisis-teks-3-121-125.py` + `analisis-teks-3-121-125.json` / `-posisi.json` (teks), `fetch-3-121-125-qac.py` + `qac-3-121-125/` (61 halaman morfologi) + `parse-qac-3-121-125.py` / `.txt` + `morph-rows-3-121-125.json` (anotasi), `bayna-3-121-125.py` / `.json` / `.txt` (Bayna), `fetch-3-121-125.py` + `qc-3-121-125/` + `aqc-3-12{1..5}.json` + `aqc-id-3-12{1..5}.json` + `banding-3-121-125.py` / `.txt` (QC/AQC), `analisis-tafsir-3-121-125.py` / `.txt` + `hamka-3-121-125-segments.json` / `.txt` + `mishbah-3-121-125-segments.json` / `.txt` + `surahquran-3-121-125-parsed.json` (tafsir), `verifikasi-akar-baru-3-121-125.py` / `.txt` (akar baru), `paralel-3-121-125.py` / `.txt`.

## Ringkasan eksekutif

- **Rentang: 3:121–125, 5 ayat.** Token: **61** (3:121 = 11; 3:122 = 12; 3:123 = 10; 3:124 = 13; 3:125 = 15). QAC = Quran.com API v4 (kata saja) = Bayna.co (tombol mentah, tanpa gabung senyawa) = Tanzil = 61, selisih 0. **Kumulatif Surah 3 s.d. 3:125 = 2.130 token; Juz 4 s.d. 3:125 = 553 token; total lab 8.246 token + 29 kata Fatihah**. Token spasi mentah 65 − 4 tanda mandiri = 61. 3:125 ayat terpanjang rentang ini (15 token, 151 kar); 3:123 ayat terpendek rentang ini (10 token, 102 kar). Tanda mandiri rentang ini 4 (ۗ×2, ۖ×1, ۚ×1); 3:124 tanpa tanda waqf mandiri.
- **Teks Arab 5/5 byte-identik Tanzil** (SHA-256 per ayat dihitung programatis dari berkas Tanzil). Syaddah 21, dagger 8, waslah 10, maddah 4, U+06DF 3, U+0654 0, tatweel 0, U+06E2 0, U+06E6 0, U+06E5 0, U+06E7 0, U+06ED 0, U+06D5 0. **Tidak ada codepoint baru vs Surah 2.** **Kumulatif Surah 3 TIDAK BERUBAH: U+06E2 tetap 23; U+06E6 tetap 19; U+0654 tetap 24; U+06E5 tetap 17; U+06E7 tetap 6; U+06ED tetap 1.** Quran.com `text_uthmani` strict **2/5** (3:122, 3:123), 5/5 setelah strip tatweel; seri Surah 3: 29/125. AlQuranCloud `quran-uthmani` 2/5 (3:121, 3:122). Bayna.co **200**; tombol mentah 11/12/10/13/15 = QAC 5/5 (tidak ada senyawa yang perlu digabung — tidak ada *yā-ayyuhā* / *hā-antum* pada rentang ini).
- **Akar baru: ENAM (gh-d-w, h-m-m, f-sh-l, w-k-l, f-w-r, kh-m-s). Total akar lab NAIK 522 → 528 (518 TERVALIDASI, 10 DRAF).** Rentang: 30 akar berkonten berbeda, 30 lema (tidak ada akar berlema >1 pada rentang ini); lokus DRAF 5 (ʾ-l-h ×5). Komposisi: **42 berkonten (37 T + 5 D) + 18 fungsi + 1 nama diri (Badr 3:123:4) = 61**. Verifikasi keberadaan: **24/30 akar HIT** pola eksak `| akar |` atas 600 berkas `.md` di `hidden_files`; 6 akar 0-hit diverifikasi jalur 2/3 (pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat §4.7).
- **Ẓarf: TIGA lokus T baru — DIPUTUSKAN koordinator 2026-12-01 (opsi b): *idh* 3:122:1 dan *idh* 3:124:1 = lokus baru saksi 74; *wa-idh* 3:121:1 tanpa nomor (ketiganya T, tanpa akar → fungsi).** Ketegangan D-1509/B5 diputus mengikuti preseden A (3:35:1 = lokus saksi 74, TERVALIDASI); 3:103:11 tetap tanpa nomor (tanpa penomoran ulang retroaktif); D-1509 tetap TAHAN DRAF. Saksi bebas berikutnya **tetap 98** (tidak ada nomor baru).
- **Batas mushaf baru: DUA — halaman 66 dibuka 3:122; rukuk 54 dibuka 3:121.** Rubʿ 26, juz 4, hizb 7 berlanjut (QC + AQC + Tanzil sepakat). Waqf kumulatif Tanzil s.d. 3:125 = 614 (ۖ198/ۗ162/ۚ215/ۙ6/ۘ4/ۛ4/۞25; delta ۖ+1, ۗ+2, ۚ+1, ۞+0).
- **Lubang Bimas berlanjut (kedua puluh lima kalinya):** API 403 (34 byte), shell Angular 4.999 byte (ukuran sama persis dengan lubang ke-13 s.d. ke-24). Terjemahan 2019, latin, catatan kaki, waqf 3:121–125 TIDAK TERSEDIA (kosong, bukan DRAF-dari-payload). Catatan kaki terakhir terverifikasi tetap no. 86 (3:13). Lubang kini 110 ayat (3:16–125).
- **Tafsir 5/5 HADIR — Mishbah 123–125 berbagi satu blok gabung.** Hamka 5/5 (total segmen 30.278 kar; komentar proper ≈ 29.175 kar — minus header 267 kar + ekor kutipan 836 kar; segmen 3:124 hanya 201 kar — kutipan ayat 125 tanpa komentar sendiri), **Mishbah 5/5 hadir** — 121 dan 122 punya blok AYAT sendiri, **123–125 berbagi satu blok gabung AYAT 123–126** (norm 1.032 kar; tidak ada penanda AYAT 124/125/126; kutipan ayat + awal uraian hilang dalam derau OCR), tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5. **Pola equran menghilangkan matn Arab MUNCUL KEMBALI** (equran 0 kar Arab vs surahquran 226 kar Arab, hanya di 124/125; lihat §5.3). **Pola ringkas–Mishbah (F-334): 0 8-gram bersama** di kelima ayat. **Ringkas = Wajiz verbatim 5/5** (hanya artefak spasi/kutip/mojibake). **D-1472 kini 159/159 strong** (154+5).
- **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi** di 3:47–3:125 (TERBUKA) — "malaikat" (case-insensitive) **> 0 untuk pertama kalinya sejak 3:47** (Hamka 10, Mishbah 4, tahlili 5+5, Jalalayn 1+2, Mokhtasar 1+1, Wajiz 1+3), tetapi **semuanya tentang malaikat 3:124–125** (janji 3000/5000 di Uhud/Badar), BUKAN tutup ujaran 3:47; "Jibril" (case-insensitive) = 0 di semua tafsir rentang ini.
- **Asbab baru — DUA klaim (TAHAN DRAF), dan SATU celah pola.** Tahlili 3:124 (= 3:125, teks identik): "Maka turunlah ayat ini" (riwayat Ibnu Zaid — kaum Muslimin bertanya apakah Allah akan menolong mereka di Uhud seperti di Badar); Jalalayn 3:122: "…maka untuk mengingatkan mereka akan nikmat Allah turunlah ayat:" (untuk ayat berikut, 3:123). **Keduanya TIDAK tertangkap 7 pola standar** — frasa "turunlah ayat ini" lolos dari set pola (D-3894): diusulkan pola ke-8 "turunlah ayat ini" untuk koordinator. Satu hit "turunnya ayat ini" (Mishbah 122) diadjudikasi BUKAN klaim asbab (dua golongan bergembira dengan turunnya ayat — peristiwa, bukan sebab turun). Semua hit "sebab"/"turun"/"diturunkan" lainnya adalah pemakaian biasa (kausal "sebab", pemanah "turun" dari bukit, malaikat "yang diturunkan" dalam kutipan ayat), BUKAN klaim asbab.
- **Paralelisme: D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Tidak ada ayat-identik baru (kelima ayat grup ukuran 1). Tautan terkuat: 3:121 ≡ 2:224/2:256/3:34/9:98/9:103/24:21/24:60 (*wa-l-lahu samīʿun ʿalīmun* 8/8); 3:122 ≡ 3:160/5:11/9:51/14:11/58:10/64:13 (*falyatawakkali l-mu'minūna* 7/7); 3:123 ≡ 9:25 (*naṣarakumu l-lahu* 2/2); 3:124 ≡ 3:125 (*ālāfin mina l-malāikati* 2/2); 3:125 ≡ 3:120/3:186 (*taṣbirū watattaqū* 3/3). Frasa unik (1/1) rentang ini: **85** — 2-kata 39 + 3-kata 46 (3:121 = 15, 3:122 = 15, 3:123 = 13, 3:124 = 20, 3:125 = 22).
- **75 butir DRAF baru D-3931–D-4005** (§7 sekuensial).

## §1 — Metadata

| Butir | Isi |
|---|---|
| Rentang | QS 3:121–125 (5 ayat) |
| Juz | Juz 4 (dibuka 3:93; s.d. 3:125 = 553 token) |
| Token | 61 (11/12/10/13/15) |
| Kumulatif Surah 3 | 2.130 (2.069 s.d. 3:120 + 61) |
| Kumulatif Juz 4 | 553 (492 s.d. 3:120 + 61) |
| Total lab | 8.246 token + 29 kata Fatihah (8.185 + 61) |
| Akar lab | **528 (518 TERVALIDASI, 10 DRAF)** — NAIK dari 522 (6 akar baru) |
| Akar rentang | 30 berbeda, 30 lema (30 TERVALIDASI + 0 DRAF baru; ʾ-l-h DRAF warisan) |
| Lokus DRAF | 5 (ʾ-l-h ×5) |
| Nama diri | 1 (Badr 3:123:4) |
| Saksi ẓarf baru | **0 nomor baru — *idh* 3:122:1 + *idh* 3:124:1 = lokus baru saksi 74; *wa-idh* 3:121:1 tanpa nomor (DIPUTUSKAN koordinator, opsi b); saksi bebas berikutnya tetap 98** |
| Halaman mushaf | **66 (BARU, dibuka 3:122)** |
| Rukuk | **54 (BARU, dibuka 3:121)** |
| Rubʿ / hizb | 26 (berlanjut; dibuka 3:113; hizb 7) |
| Catatan kaki terakhir terverifikasi | no. 86 (3:13) |
| Bimas | GAGAL ke-25 (403 + shell Angular 4.999 byte) — 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Tafsir | Hamka 5/5, **Mishbah 5/5 hadir (121/122 blok sendiri; 123–125 blok gabung 123–126)**, tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5 |
| F-334 | 0 8-gram bersama di kelima ayat; ringkas = Wajiz verbatim 5/5 |
| D-1472 | **159/159 strong** (154+5) |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah); tidak ada ayat-identik baru |
| Nomor D berikutnya | D-4006 |

## §2 — Standar edisi

Sama seperti dossier 3:116–120 dan seluruh seri Ali 'Imran (standar-korpus.md): teks Arab dari berkas Tanzil Uthmani v1.1 yang diunduh (SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — terverifikasi cocok sesi ini); morfologi QAC Leeds `wordmorphology.jsp` disilang Quran.com API v4 dan Bayna.co; terjemahan Kemenag 2019 dari bacaan langsung Bimas (GAGAL — lubang ke-25, lihat §3.4); Inggris Saheeh International (Quran.com resource 20); transliterasi SKB 1987; tafsir Hamka/Quraish Shihab/Kemenag diringkas kata-kata sendiri; **uraian kosong TIDAK BOLEH diisi dari tafsir lain**; qiraat selain Hafs seluruhnya DRAF; rasm Utsmani lapis utama, imla'i belum diputuskan; klasifikasi ẓarf per lokus dari halaman morfologi QAC; definisi token = token QAC; tanda waqf mandiri bukan token (D-62); **semua nomor lokus memakai penomoran kata QAC, BUKAN penomoran spasi-mentah**. Putusan validasi 2026-12-01 (standar-korpus.md §11) dipatuhi: A1 ʾ-l-h TAHAN DRAF (5 lokus pada rentang ini tetap DRAF, tidak diputus); A2 n-w-s TAHAN DRAF (tidak ada lokus n-w-s pada rentang ini); A11 cakupan ṣ-l-w (DRAF hanya lema *aṣ-ṣalāh* — tidak ada lokus ṣ-l-w pada rentang ini, tidak terpicu); B1 D-48 tetap KONFLIK; B2 tolak konsolidasi saksi ʿinda (diterapkan sebagai prinsip per-lokus — tiga lokus ẓarf rentang ini diputus koordinator 2026-12-01 (opsi b): *idh* 3:122:1/3:124:1 = lokus baru saksi 74, *wa-idh* 3:121:1 tanpa nomor; lihat §4.9); B3 terima n-d-y untuk 2:171:12 (tidak ada lokus *nidāʾ* pada rentang ini); B4 *kullamā* TAHAN DRAF untuk 2:87:17/2:100:1 (tidak ada lokus *kullamā* pada rentang ini); B5 D-1509 TAHAN DRAF (saksi 29/30 *idh*/*fa-lammā* tidak berubah — tiga lokus *idh*/*wa-idh* rentang ini diputus koordinator 2026-12-01 (opsi b): *idh* 3:122:1/3:124:1 = lokus baru saksi 74, *wa-idh* 3:121:1 tanpa nomor; lihat §4.9); C semua asbab TAHAN DRAF sampai verifikasi primer (dua klaim asbab baru pada rentang ini, lihat §5.8); F4 penilaian koordinator Juz 3 diterima, klausul f-ʾ-y MOOT (tidak ada lokus f-ʾ-y pada rentang ini); F5 F-334 DITERIMA sebagai temuan lab (ringkas = Wajiz verbatim 5/5 rentang ini — dengan 0 8-gram bersama, lihat §5.4); E8 ujaran malaikat 3:47 tetap TERBUKA. **Muqaddimah Juz 4 (10.644 kar) sudah tercatat di dossier 3:91–95** (standar-korpus.md §11, catatan koordinator — cetakan Al-Azhar memulai Juz 4 pada 3:92, mushaf standar pada 3:93) — **dirujuk ulang di sini (§5.1.2), jangan hitung ganda**. **Metode yang berlaku:** strong-normalizer D-1472 kupas "?", ’/', ".", '"', "!" di ujung (berulang, bersama spasi); pemeriksaan E8 case-insensitive ("malaikat" DAN "Malaikat"). **Makna lema-lemma dari 7 akar baru 3:101–105 (ʿ-ṣ-m, ḥ-b-l, ṣ-b-ḥ, sh-f-w, ḥ-f-r, n-q-dh, n-k-r) belum diputus** — tidak satu pun muncul pada rentang ini, tidak terpicu. **Perubahan metode yang berlaku mulai rentang ini (diputuskan koordinator 2026-12-01, D-3894): set pola pencarian asbab diperluas dari 5 menjadi 7 frasa — tambah "turun berkenaan dengan" dan "diturunkanlah ayat ini".** Ketujuh pola diterapkan pada rentang ini (§5.8); hit baru dari pola tambahan tetap diadjudikasi manual.

## §3 — Teks dan terjemahan

### §3.1 — Teks Arab (Tanzil, verbatim) dan hitungan token

Berkas Tanzil `hidden_files/tanzil/quran-uthmani-txt2.txt` terverifikasi SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (cocok) sebelum ekstraksi. Teks di bawah ini diekstrak programatis dari berkas itu, bukan disalin dari web.

**3:121** — وَإِذْ غَدَوْتَ مِنْ أَهْلِكَ تُبَوِّئُ ٱلْمُؤْمِنِينَ مَقَٰعِدَ لِلْقِتَالِ ۗ وَٱللَّهُ سَمِيعٌ عَلِيمٌ

**3:122** — إِذْ هَمَّت طَّآئِفَتَانِ مِنكُمْ أَن تَفْشَلَا وَٱللَّهُ وَلِيُّهُمَا ۗ وَعَلَى ٱللَّهِ فَلْيَتَوَكَّلِ ٱلْمُؤْمِنُونَ

**3:123** — وَلَقَدْ نَصَرَكُمُ ٱللَّهُ بِبَدْرٍ وَأَنتُمْ أَذِلَّةٌ ۖ فَٱتَّقُوا۟ ٱللَّهَ لَعَلَّكُمْ تَشْكُرُونَ

**3:124** — إِذْ تَقُولُ لِلْمُؤْمِنِينَ أَلَن يَكْفِيَكُمْ أَن يُمِدَّكُمْ رَبُّكُم بِثَلَٰثَةِ ءَالَٰفٍ مِّنَ ٱلْمَلَٰٓئِكَةِ مُنزَلِينَ

**3:125** — بَلَىٰٓ ۚ إِن تَصْبِرُوا۟ وَتَتَّقُوا۟ وَيَأْتُوكُم مِّن فَوْرِهِمْ هَٰذَا يُمْدِدْكُمْ رَبُّكُم بِخَمْسَةِ ءَالَٰفٍ مِّنَ ٱلْمَلَٰٓئِكَةِ مُسَوِّمِينَ

| Ayat | Token | Karakter | Byte | SHA-256 |
|---|---|---|---|---|
| 3:121 | 11 | 104 | 197 | `2797bf4ba69b67e821b7ce382fb35aa5fb315d2c9211523fb4583b85cf8dccf2` |
| 3:122 | 12 | 120 | 228 | `9a5766320e3d146f7bb7b8f12708b6e35aa02ea84b6e9bd3cdffb5747bbc3f77` |
| 3:123 | 10 | 102 | 194 | `dc631bb33ba94470c6f6241027c22fe49c31a0b94b850d977802a989a6c901af` |
| 3:124 | 13 | 126 | 240 | `eca564e3fd28e4bfc7d425dff553b2cbe541d3f3a126e678c247d8ca88f23cb0` |
| 3:125 | 15 | 151 | 287 | `9aec2753fdbd35f5cf33ec513b741c68e0b429af22add25294944908e35fa1f3` |

**Total rentang: 61 token** (11 + 12 + 10 + 13 + 15). **Kumulatif Surah 3 s.d. 3:125 = 2.130 token** (2.069 s.d. 3:120 + 61). **Kumulatif Juz 4 s.d. 3:125 = 553 token** (492 s.d. 3:120 + 61). **Total lab = 8.246 token + 29 kata Fatihah** (8.185 + 61). 3:125 ayat terpanjang rentang ini (15 token, 151 kar); 3:123 ayat terpendek rentang ini (10 token, 102 kar). Tanda mandiri rentang ini: 3:121 ۗ×1 (sesudah kata QAC #8), 3:122 ۗ×1 (sesudah kata QAC #8), 3:123 ۖ×1 (sesudah kata QAC #6), 3:124 — (tidak ada), 3:125 ۚ×1 (sesudah kata QAC #1) — total 4 tanda mandiri.

| Ayat | QAC | Token spasi mentah Tanzil | Tanda mandiri (bukan token) | Selisih QAC vs naif |
|---|---|---|---|---|
| 3:121 | 11 | 12 | 1 (ۗ×1) | 0 |
| 3:122 | 12 | 13 | 1 (ۗ×1) | 0 |
| 3:123 | 10 | 11 | 1 (ۖ×1) | 0 |
| 3:124 | 13 | 13 | 0 | 0 |
| 3:125 | 15 | 16 | 1 (ۚ×1) | 0 |
| **Total** | **61** | **65** | **4** | **0** |

Selisih token spasi mentah (65) vs QAC (61) = 4, sepenuhnya dijelaskan 4 tanda mandiri. QAC = kata berjenis `word` pada array `words` Quran.com API v4 (11/12/10/13/15 — kata berjenis `end` di akhir tiap ayat dikeluarkan, konvensi yang sama seperti rentang sebelumnya); Bayna.co (tombol mentah 11/12/10/13/15 = QAC 5/5 — lihat §3.8; tidak ada senyawa yang perlu digabung). Hitung naif atas seluruh Surah 3 s.d. 3:125: 2.258 token spasi − 124 tanda mandiri − 4 kata basmalah 3:1 (D-2086) = **2.130** — cocok dengan kumulatif (dihitung ulang sesi ini dari berkas Tanzil).

### §3.2 — Syaddah, tatweel, dan codepoint khusus (Tanzil)

**Syaddah 21; dagger-alif 8; waslah 10; maddah 4; sukun bundar U+06DF 3; hamzah-di-atas U+0654 0; tatweel 0; U+06E2 0; U+06E6 0; U+06E5 0; U+06E7 0; U+06ED 0; tanwin fathatan 0, dammatan 3, kasratan 3; sukun U+0652 34.** Per ayat (nomor kata = penomoran QAC — diverifikasi programatis dari berkas Tanzil, `analisis-teks-3-121-125-posisi.json`):

- **3:121** — syaddah 2 (kata QAC #5 `tubawwiʾu`, #9 `wal-lahu`), dagger 1 (kata #7 `maqāʿida`), waslah 2 (kata #6 `l-muʾminīna`, #9), maddah 0, sukun 7 (kata #1 `wa-idh`, #2 `ghadawta`, #3 `min`, #4 `ahlika`, #6 ×2, #8 `lilqitāli`), dammatan 2 (kata #10 `samīʿun`, #11 `ʿalīmun`).
- **3:122** — syaddah 6 (kata #2 `hammat`, #3 `ṭāifatāni`, #7 `wal-lahu`, #8 `waliyyuhumā`, #10 `l-lahi`, #11 `falyatawakkali`), waslah 3 (kata #7, #10, #12 `l-muʾminūna`), maddah 1 (kata #3), sukun 6 (kata #1 `idh`, #4 `minkum`, #6 `tafshala`, #11, #12 ×2).
- **3:123** — syaddah 5 (kata #3 `l-lahu`, #6 `adhillatun`, #7 `fa-ittaqū`, #8 `l-laha`, #9 `laʿallakum`), waslah 3 (kata #3, #7, #8), sukun 5 (kata #1 `walaqad`, #4 `bibadrin`, #5 `wa-antum`, #9, #10 `tashkurūna`), **U+06DF 1 (kata #7 `fa-ittaqū`)**, dammatan 1 (kata #6), kasratan 1 (kata #4).
- **3:124** — syaddah 3 (kata #7 `yumiddakum`, #8 `rabbukum`, #11 `mina`), dagger 3 (kata #9 `bithalāthati`, #10 `ālāfin`, #12 `l-malāikati`), waslah 1 (kata #12), maddah 1 (kata #12), sukun 7 (kata #1 `idh`, #3 `lilmuʾminīna` ×2, #5 `yakfiyakum` ×2, #7, #12), kasratan 1 (kata #10).
- **3:125** — syaddah 5 (kata #4 `watattaqū`, #6 `min`, #10 `rabbukum`, #13 `mina`, #15 `musawwimīna`), dagger 4 (kata #1 `balā`, #8 `hādhā`, #12 `ālāfin`, #14 `l-malāikati`), waslah 1 (kata #14), maddah 2 (kata #1, #14), sukun 9 (kata #3 `taṣbirū`, #5 `wayatūkum`, #7 `fawrihim` ×2, #9 `yumdidkum` ×3, #11 `bikhamsati`, #14), **U+06DF 2 (kata #3 `taṣbirū`, #4 `watattaqū`)**, kasratan 1 (kata #12).

**Tidak ada codepoint baru vs Surah 2** (himpunan codepoint rentang ini ⊆ himpunan Surah 2 — diverifikasi programatis atas seluruh 6.236 baris Tanzil). U+06D5 di teks Tanzil rentang ini = 0; **U+06D5 = 0 di seluruh berkas Tanzil** (dihitung ulang sesi ini). **Kumulatif Surah 3 s.d. 3:125 TIDAK BERUBAH: U+06E2 tetap 23; U+06E6 tetap 19; U+0654 tetap 24; U+06E5 tetap 17; U+06E7 tetap 6; U+06ED tetap 1** (dari rentang sebelumnya). **Tatweel 0 di Tanzil rentang ini** (bandingkan §3.8: Quran.com menambah tatweel di atasnya).

### §3.3 — Transliterasi Latin Bimas — TIDAK TERSEDIA

Medan `latin` API Bimas untuk 3:121–125 **tidak dapat diperoleh sesi ini**: live re-fetch GAGAL (D-3941) dan tidak ada payload tersimpan untuk ayat-ayat ini. **Tidak ada latin yang dikutip di berkas ini.** Jangan isi dari Quran.com atau dari ingatan. Perlu pembacaan langsung ulang (live browser) seperti D-2106.

### §3.4 — Terjemahan Kemenag Edisi Penyempurnaan 2019 — TIDAK TERSEDIA

Medan `translation` API Bimas untuk 3:121–125 **tidak dapat diperoleh sesi ini** (alasan yang sama, D-3941). **Tidak ada terjemahan 2019 yang dikutip di berkas ini — baik verbatim maupun parafrasa.** Perbandingan redaksi §3.7 di bawah ini hanya memuat R33 dan pra-2019; kolom 2019 dikosongkan dengan sengaja dan ditandai TIDAK TERSEDIA. Perlu pembacaan langsung ulang (live browser).

### §3.5 — Catatan kaki Bimas — TIDAK DIKETAHUI

Apakah ada catatan kaki Kemenag di 3:121–125 **tidak diketahui sesi ini** (Bimas tidak terbaca; tidak ada payload). **Jangan tulis "tidak ada catatan kaki"** — itu klaim yang belum terverifikasi. Nomor catatan kaki terakhir yang terverifikasi tetap **no. 86 (3:13)**.

### §3.6 — Terjemahan Inggris — Saheeh International (Quran.com API v4, resource 20)

#### QS 3:121

And [remember] when you, [O Muḥammad], left your family in the morning to post the believers at their stations for the battle [of Uḥud] - and Allāh is Hearing and Knowing -

#### QS 3:122

When two parties among you were about to lose courage, but Allāh was their ally; and upon Allāh the believers should rely.

#### QS 3:123

And already had Allāh given you victory at [the battle of] Badr while you were weak [i.e., few in number]. Then fear Allāh; perhaps you will be grateful.

#### QS 3:124

[Remember] when you said to the believers, "Is it not sufficient for you that your Lord should reinforce you with three thousand angels sent down?

#### QS 3:125

Yes, if you remain patient and conscious of Allāh and they [i.e., the enemy] come upon you [attacking] in rage, your Lord will reinforce you with five thousand angels having marks [of distinction]."

`<sup>` pada Saheeh: **0 di kelima ayat**. Petik ganda `"` Saheeh: **3:124 = 1, 3:125 = 1, ayat lain 0**. U+00AD (soft hyphen) = 0 pada kelima Saheeh (diperiksa atas payload JSON mentah). Catatan: Saheeh 3:121 berakhir dengan tanda "-" (tanda hubung gantung — kalimat bersambung ke ayat berikut); Saheeh 3:124 membuka dengan "[Remember]" dan tidak ditutup (petik dibuka, ditutup di 3:125). **Tim tafsir yang memutus** status ujaran 3:47.

### §3.7 — Perbandingan redaksi: 2019 (TIDAK TERSEDIA) vs Quran.com resource 33 vs pra-2019

Resource 33 (R33) adalah redaksi ketiga, bukan saksi 2019. Teks R33 diambil verbatim dari payload API Quran.com v4; pra-2019 dari AlQuranCloud edisi `id.indonesian`. **Kolom 2019 dikosongkan dengan sengaja (TIDAK TERSEDIA — D-3941).**

- **3:121** — 2019: TIDAK TERSEDIA. / R33: 'Dan (ingatlah), ketika engkau (Muhammad) berangkat pada pagi hari meninggalkan keluargamu untuk mengatur orang-orang beriman pada pos-pos pertempuran.<sup foot_note=135090>1</sup> Allah Maha Mendengar, Maha Mengetahui,' / pra-2019: 'Dan (ingatlah), ketika kamu berangkat pada pagi hari dari (rumah) keluargamu akan menempatkan para mukmin pada beberapa tempat untuk berperang. Dan Allah Maha Mendengar lagi Maha Mengetahui,'
- **3:122** — 2019: TIDAK TERSEDIA. / R33: 'ketika dua golongan dari pihak kamu<sup foot_note=135091>1</sup> ingin (mundur) karena takut, padahal Allah adalah penolong mereka. Karena itu, hendaklah kepada Allah saja orang-orang mukmin bertawakal.' / pra-2019: 'ketika dua golongan dari padamu ingin (mundur) karena takut, padahal Allah adalah penolong bagi kedua golongan itu. Karena itu hendaklah kepada Allah saja orang-orang mukmin bertawakkal.'
- **3:123** — 2019: TIDAK TERSEDIA. / R33: 'Dan sungguh, Allah telah menolong kamu dalam Perang Badar, padahal kamu dalam keadaan lemah.<sup foot_note=135092>1</sup> Karena itu bertakwalah kepada Allah, agar kamu mensyukuri-Nya.' / pra-2019: 'Sungguh Allah telah menolong kamu dalam peperangan Badar, padahal kamu adalah (ketika itu) orang-orang yang lemah. Karena itu bertakwalah kepada Allah, supaya kamu mensyukuri-Nya.'
- **3:124** — 2019: TIDAK TERSEDIA. / R33: '(Ingatlah), ketika engkau (Muhammad) mengatakan kepada orang-orang beriman, "Apakah tidak cukup bagimu bahwa Allah membantu kamu dengan tiga ribu malaikat yang diturunkan (dari langit)?"' / pra-2019: '(Ingatlah), ketika kamu mengatakan kepada orang mukmin: "Apakah tidak cukup bagi kamu Allah membantu kamu dengan tiga ribu malaikat yang diturunkan (dari langit)?"'
- **3:125** — 2019: TIDAK TERSEDIA. / R33: '"Ya" (cukup). Jika kamu bersabar dan bertakwa ketika mereka datang menyerang kamu dengan tiba-tiba, niscaya Allah menolongmu dengan lima ribu malaikat yang memakai tanda.' / pra-2019: 'Ya (cukup), jika kamu bersabar dan bersiap-siaga, dan mereka datang menyerang kamu dengan seketika itu juga, niscaya Allah menolong kamu dengan lima ribu Malaikat yang memakai tanda.'

Penanda catatan kaki inline R33: **3:121 = 1, 3:122 = 1, 3:123 = 1, 3:124 = 0, 3:125 = 0**. Petik ganda `"` R33: **3:124 = 2, 3:125 = 2, ayat lain 0**; pra-2019: **3:124 = 2, ayat lain 0**. U+00AD = 0 di semua teks R33 dan pra-2019 rentang ini (diperiksa dari JSON mentah — tidak perlu pembersihan). Catatan redaksi lain: pra-2019 3:121 memakai "akan menempatkan para mukmin" (R33: "untuk mengatur orang-orang beriman"); pra-2019 3:122 memakai "dari padamu" + "bertawakkal" (R33: "dari pihak kamu" + "bertawakal"); pra-2019 3:123 memakai "peperangan Badar" + "supaya kamu mensyukuri-Nya" (R33: "Perang Badar" + "agar kamu mensyukuri-Nya"); pra-2019 3:124 memakai "orang mukmin" (tunggal) + "Apakah tidak cukup bagi kamu Allah membantu kamu" (R33: "orang-orang beriman" + "Apakah tidak cukup bagimu bahwa Allah membantu kamu"); pra-2019 3:125 memakai "bersiap-siaga" + "Malaikat" huruf besar (R33: "bertakwa" + "malaikat" huruf kecil).

### §3.8 — Quran.com API v4 dan Bayna.co

#### (a) Quran.com `text_uthmani` (teks Arab)

| Ayat | Tanzil (kar) | QC (kar) | Sama strict? | Tatweel QC di atas Tanzil | Catatan |
|---|---|---|---|---|---|
| 3:121 | 104 | 105 | TIDAK | kata #7 | 1 tatweel tambahan; QC total 1 vs Tanzil 0 |
| 3:122 | 120 | 120 | YA | — | identik |
| 3:123 | 102 | 102 | YA | — | identik |
| 3:124 | 126 | 129 | TIDAK | kata #9, #10, #12 | 3 tatweel tambahan; QC total 3 vs Tanzil 0 |
| 3:125 | 151 | 154 | TIDAK | kata #8, #12, #14 | 3 tatweel tambahan; QC total 3 vs Tanzil 0 |
| **Total** | **603** | **610** | **2/5 strict; 5/5 sesudah strip tatweel** | **7** | QC total tatweel 7 vs Tanzil 0 |

Perbandingan ketat (`strip tatweel`): 3:121 = 1 tatweel; 3:122 = 0; 3:123 = 0; 3:124 = 3 tatweel; 3:125 = 3 tatweel. Seri Surah 3 hingga 3:125: 29/125 (27/120 + 2/5). Seluruh perbedaan QC vs Tanzil rentang ini adalah tatweel; selain itu byte-identik (diperiksa dari JSON mentah, kata-per-kata). Waqf Quran.com = Tanzil 5/5. `words` array `word` counts = QAC 11/12/10/13/15.

**Analisis tatweel Quran.com vs Tanzil (per kata, dari JSON mentah — `text_uthmani` tingkat ayat vs Tanzil):**

- **3:121** — QC tatweel 1 vs Tanzil 0 (tambahan 1: kata #7 `maqāʿida` QC `مَقَـٰعِدَ` — tatweel 1×).
- **3:122** — QC tatweel 0 vs Tanzil 0 (strict-identik).
- **3:123** — QC tatweel 0 vs Tanzil 0 (strict-identik).
- **3:124** — QC tatweel 3 vs Tanzil 0 (tambahan 3: kata #9 `bithalāthati` QC `بِثَلَـٰثَةِ` — tatweel 1×; kata #10 `ālāfin` QC `ءَالَـٰفٍ` — tatweel 1×; kata #12 `l-malāikati` QC `ٱلْمَلَـٰٓئِكَةِ` — tatweel 1×).
- **3:125** — QC tatweel 3 vs Tanzil 0 (tambahan 3: kata #8 `hādhā` QC `هَـٰذَا` — tatweel 1×; kata #12 `ālāfin` QC `ءَالَـٰفٍ` — tatweel 1×; kata #14 `l-malāikati` QC `ٱلْمَلَـٰٓئِكَةِ` — tatweel 1×).

**Pola:** semua 7 tatweel tambahan QC jatuh pada kata yang mengandung dagger-alif (U+0670) — konsisten dengan pola rentang-rentang sebelumnya (QC menyisipkan tatweel sebelum dagger-alif).

#### (b) AlQuranCloud `quran-uthmani` (teks Arab)

| Ayat | Sama strict? | Selisih vs Tanzil |
|---|---|---|
| 3:121 | YA | identik |
| 3:122 | YA | identik |
| 3:123 | TIDAK | **U+06E2 ×1** (kata #4 `bibadrin` — U+06E2 setelah kasratan) + **U+06ED ×1** (kata #6 `adhillatun` — U+06ED setelah dammatan) |
| 3:124 | TIDAK | **U+06E2 ×1** (kata #10 `ālāfin` — U+06E2 setelah kasratan) |
| 3:125 | TIDAK | **U+06E2 ×1** (kata #12 `ālāfin` — U+06E2 setelah kasratan) |

**AlQuranCloud `quran-uthmani` 2/5** (3:121 dan 3:122 identik). Waqf AQC = Tanzil 5/5. **Pola AQC U+06ED/U+06E2 muncul kembali** (lihat dossier 3:111–115 dan 3:116–120 §3.8).

#### (c) Bayna.co — 200

Tombol mentah: 3:121 = 11, 3:122 = 12, 3:123 = 10, 3:124 = 13, 3:125 = 15. **Tombol mentah = QAC 5/5, tanpa gabung senyawa** — tidak ada *yā-ayyuhā* / *hā-antum* pada rentang ini. **0 `data-r` mismatch vs QAC; 0 Bayna-r pada lokus tanpa-akar QAC.** Waqf Bayna = Tanzil 5/5.

#### (d) Saheeh International — per ayat

| Ayat | Karakter | `<sup>` | Petik `"` | U+00AD |
|---|---|---|---|---|
| 3:121 | 172 | 0 | 0 | 0 |
| 3:122 | 122 | 0 | 0 | 0 |
| 3:123 | 153 | 0 | 0 | 0 |
| 3:124 | 146 | 0 | 1 | 0 |
| 3:125 | 198 | 0 | 1 | 0 |

#### (e) Quran.com resource 33 (R33) — per ayat

| Ayat | Karakter | `<sup>` | Petik `"` | U+00AD |
|---|---|---|---|---|
| 3:121 | 218 | 1 | 0 | 0 |
| 3:122 | 202 | 1 | 0 | 0 |
| 3:123 | 184 | 1 | 0 | 0 |
| 3:124 | 186 | 0 | 2 | 0 |
| 3:125 | 170 | 0 | 2 | 0 |

#### (f) Batas mushaf

| Batas | Ayat dibuka | Status rentang ini |
|---|---|---|
| Halaman | **66 dibuka 3:122** | **BARU** (QC `page_number` + AQC `page` sepakat: 65 untuk 3:121, 66 untuk 3:122–125; rentang sebelumnya halaman 65) |
| Rukuk | **54 dibuka 3:121** | **BARU** (QC `ruku_number` + AQC `ruku` sepakat: 54 untuk 3:121–125; rentang sebelumnya rukuk 53) |
| Rubʿ | 26 (dibuka 3:113) | berlanjut |
| Juz | 4 (dibuka 3:93) | berlanjut |
| Hizb | 7 | berlanjut |

**Waqf kumulatif Tanzil s.d. 3:125 = 614** (ۖ198/ۗ162/ۚ215/ۙ6/ۘ4/ۛ4/۞25; delta rentang ini ۖ+1, ۗ+2, ۚ+1, ۞+0). **Surah 3 saja s.d. 3:125 = 124** (ۖ37/ۗ45/ۚ36/۞6).

## §4 — Morfologi dan anotasi

### §4.1 — Tabel morfologi

| Lokus | Kata | Morfologi (QAC) | Akar | Lema | Kelas | Catatan |
|---|---|---|---|---|---|---|
| 3:121:1 | wa-idh | wa+idh | — | — | fungsi | ẓarf T (tanpa nomor — DIPUTUSKAN koordinator, opsi b) |
| 3:121:2 | ghadawta | gh-d-w | gh-d-w | ghadā | berkonten (T) | **akar BARU** |
| 3:121:3 | min | min | — | — | fungsi | |
| 3:121:4 | ahlika | ʾ-h-l | ʾ-h-l | ahl | berkonten (T) | |
| 3:121:5 | tubawwiʾu | b-w-ʾ | b-w-ʾ | bawwaʾa | berkonten (T) | |
| 3:121:6 | l-muʾminīna | ʾ-m-n | ʾ-m-n | āmana | berkonten (T) | |
| 3:121:7 | maqāʿida | q-ʿ-d | q-ʿ-d | maqʿad | berkonten (T) | |
| 3:121:8 | lilqitāli | q-t-l | q-t-l | qitāl | berkonten (T) | |
| 3:121:9 | wal-lahu | ʾ-l-h | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1; QAC transliteration `wa-allahu` |
| 3:121:10 | samīʿun | s-m-ʿ | s-m-ʿ | samīʿ | berkonten (T) | |
| 3:121:11 | ʿalīmun | ʿ-l-m | ʿ-l-m | ʿalīm | berkonten (T) | |
| 3:122:1 | idh | idh | — | — | fungsi | ẓarf T (lokus baru saksi 74 — DIPUTUSKAN koordinator, opsi b) |
| 3:122:2 | hammat | h-m-m | h-m-m | hamma | berkonten (T) | **akar BARU** |
| 3:122:3 | ṭāifatāni | ṭ-w-f | ṭ-w-f | ṭāʾifah | berkonten (T) | |
| 3:122:4 | minkum | min | — | — | fungsi | |
| 3:122:5 | an | an | — | — | fungsi | |
| 3:122:6 | tafshala | f-sh-l | f-sh-l | fashila | berkonten (T) | **akar BARU** |
| 3:122:7 | wal-lahu | ʾ-l-h | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:122:8 | waliyyuhumā | w-l-y | w-l-y | walī | berkonten (T) | |
| 3:122:9 | wa-ʿalā | ʿ-l-w | — | — | fungsi | |
| 3:122:10 | l-lahi | ʾ-l-h | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:122:11 | falyatawakkali | w-k-l | w-k-l | tawakkala | berkonten (T) | **akar BARU** |
| 3:122:12 | l-muʾminūna | ʾ-m-n | ʾ-m-n | āmana | berkonten (T) | |
| 3:123:1 | walaqad | w-l-q-d | — | — | fungsi | |
| 3:123:2 | naṣarakumu | n-ṣ-r | n-ṣ-r | naṣara | berkonten (T) | |
| 3:123:3 | l-lahu | ʾ-l-h | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:123:4 | bibadrin | PN | — | — | nama diri | **nama tempat Badr** |
| 3:123:5 | wa-antum | ʾ-n-t | — | — | fungsi | |
| 3:123:6 | adhillatun | dh-l-l | dh-l-l | dhulla | berkonten (T) | |
| 3:123:7 | fa-ittaqū | w-q-y | w-q-y | ittaqā | berkonten (T) | |
| 3:123:8 | l-laha | ʾ-l-h | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:123:9 | laʿallakum | l-ʿ-l-l | — | — | fungsi | |
| 3:123:10 | tashkurūna | sh-k-r | sh-k-r | shakara | berkonten (T) | |
| 3:124:1 | idh | idh | — | — | fungsi | ẓarf T (lokus baru saksi 74 — DIPUTUSKAN koordinator, opsi b) |
| 3:124:2 | taqūlu | q-w-l | q-w-l | qāla | berkonten (T) | |
| 3:124:3 | lilmuʾminīna | ʾ-m-n | ʾ-m-n | āmana | berkonten (T) | |
| 3:124:4 | a-lan | ʾ-l-y | — | — | fungsi | |
| 3:124:5 | yakfiyakum | k-f-y | k-f-y | kafā | berkonten (T) | |
| 3:124:6 | an | an | — | — | fungsi | |
| 3:124:7 | yumiddakum | m-d-d | m-d-d | amadda | berkonten (T) | lihat §4.6 (bukan akar baru — 1 hit pola eksak) |
| 3:124:8 | rabbukum | r-b-b | r-b-b | rabb | berkonten (T) | |
| 3:124:9 | bithalāthati | th-l-th | th-l-th | thalāthah | berkonten (T) | |
| 3:124:10 | ālāfin | ʾ-l-f | ʾ-l-f | alf | berkonten (T) | |
| 3:124:11 | mina | min | — | — | fungsi | |
| 3:124:12 | l-malāikati | m-l-k | m-l-k | malak | berkonten (T) | |
| 3:124:13 | munzalīna | n-z-l | n-z-l | anzala | berkonten (T) | |
| 3:125:1 | balā | b-l-y | — | — | fungsi | |
| 3:125:2 | in | in | — | — | fungsi | |
| 3:125:3 | taṣbirū | ṣ-b-r | ṣ-b-r | ṣabara | berkonten (T) | |
| 3:125:4 | watattaqū | w-q-y | w-q-y | ittaqā | berkonten (T) | |
| 3:125:5 | wayaʾtūkum | ʾ-t-y | ʾ-t-y | atā | berkonten (T) | |
| 3:125:6 | min | min | — | — | fungsi | |
| 3:125:7 | fawrihim | f-w-r | f-w-r | fawr | berkonten (T) | **akar BARU** |
| 3:125:8 | hādhā | h-dh-y | — | — | fungsi | |
| 3:125:9 | yumdidkum | m-d-d | m-d-d | amadda | berkonten (T) | lihat §4.6 |
| 3:125:10 | rabbukum | r-b-b | r-b-b | rabb | berkonten (T) | |
| 3:125:11 | bikhamsati | kh-m-s | kh-m-s | khamsah | berkonten (T) | **akar BARU** |
| 3:125:12 | ālāfin | ʾ-l-f | ʾ-l-f | alf | berkonten (T) | |
| 3:125:13 | mina | min | — | — | fungsi | |
| 3:125:14 | l-malāikati | m-l-k | m-l-k | malak | berkonten (T) | |
| 3:125:15 | musawwimīna | s-w-m | s-w-m | musawwim | berkonten (T) | |

Transliterasi per lokus menurut QAC; transliterasi lengkap ada di `parse-qac-3-121-125.txt` dan `morph-rows-3-121-125.json`.

### §4.2 — Komposisi dan status

- **Total: 61 lokus = 42 berkonten + 18 fungsi + 1 nama diri.** Berkonten: 37 TERVALIDASI + 5 DRAF (ʾ-l-h ×5: 3:121:9, 3:122:7, 3:122:10, 3:123:3, 3:123:8). Per ayat: 3:121 — 9 berkonten (8 T + 1 D) + 2 fungsi; 3:122 — 8 berkonten (6 T + 2 D) + 4 fungsi; 3:123 — 6 berkonten (4 T + 2 D) + 3 fungsi + 1 nama diri; 3:124 — 9 berkonten (9 T) + 4 fungsi; 3:125 — 10 berkonten (10 T) + 5 fungsi.
- **30 akar berkonten berbeda, 30 lema** — tidak ada akar berlema >1 pada rentang ini. Urutan kemunculan pertama: gh-d-w *ghadā*, ʾ-h-l *ahl*, b-w-ʾ *bawwaʾa*, ʾ-m-n *āmana*, q-ʿ-d *maqʿad*, q-t-l *qitāl*, ʾ-l-h *Allāh* (D), s-m-ʿ *samīʿ*, ʿ-l-m *ʿalīm*, h-m-m *hamma* (BARU), ṭ-w-f *ṭāʾifah*, f-sh-l *fashila* (BARU), w-l-y *walī*, w-k-l *tawakkala* (BARU), n-ṣ-r *naṣara*, dh-l-l *dhulla*, w-q-y *ittaqā*, sh-k-r *shakara*, q-w-l *qāla*, k-f-y *kafā*, m-d-d *amadda*, r-b-b *rabb*, th-l-th *thalāthah*, ʾ-l-f *alf*, m-l-k *malak*, n-z-l *anzala*, ṣ-b-r *ṣabara*, ʾ-t-y *atā*, f-w-r *fawr* (BARU), kh-m-s *khamsah* (BARU), s-w-m *musawwim*.
- **Nama diri: 1** — **Badr 3:123:4** (PN; tidak ada akar). Tidak ada nama diri lain pada rentang ini.
- **Akar DRAF (5 lokus, 1 akar): ʾ-l-h ×5** — 3:121:9, 3:122:7, 3:122:10, 3:123:3, 3:123:8 (A1, TAHAN DRAF).

### §4.3 — Akar baru

**ENAM akar baru pada rentang ini** (pola eksak `| akar |` atas 600 berkas `.md` di `hidden_files` = 0 hit; verifikasi jalur 2/3 — pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat §4.7):

| Akar | Lema | Lokus pertama | Jumlah kejadian di Tanzil | Bukti (QAC + Tanzil-wide) |
|---|---|---|---|---|
| gh-d-w | ghadā | 3:121:2 | 10 | 10 kandidat / 10 tulen (3:121:2, 6:52:6, 7:205:11, 13:15:10, 18:28:7, 24:36:13, 34:12:3, 40:46:4, 68:22:2, 68:25:1) |
| h-m-m | hamma | 3:122:2 | 9 | 19 kandidat / 9 tulen, 10 FP (*allāhumma* ×5, *halumma* ×2, *fahazamūhum* 2:251:1 h-z-m, *mud'hāmmatāni* 55:64:1 d-h-m, *hammāz* 68:11:1 h-m-z) |
| f-sh-l | fashila | 3:122:6 | 4 | 4 kandidat / 4 tulen (3:122:6, 3:152:10, 8:43:10, 8:46:6) |
| w-k-l | tawakkala | 3:122:11 | 70 | 167 kandidat / 70 tulen (keluarga *tawakkala*/*wakīl*/*wakkala*/*wukkil*), 97 FP |
| f-w-r | fawr | 3:125:7 | 2 | 127 kandidat / 2 tulen (3:125:7, 67:7:8 *tafūr*), 125 FP (*ghafūr* gh-f-r ×91, *kafūr* k-f-r ×15, *fakhūr* f-kh-r ×4, *nufūr* n-f-r ×5, *fa+wa+rabb* ×3, lain ×7) |
| kh-m-s | khamsah | 3:125:11 | 8 | 8 kandidat / 8 tulen (3:125:11, 8:41:8, 18:22:6, 24:7:1, 24:9:1, 29:14:11, 58:7:21, 70:4:9) |

**Total akar lab NAIK 522 → 528 (518 TERVALIDASI, 10 DRAF).** Daftar 10 DRAF lab TIDAK berubah. Semua akar baru diusulkan TERVALIDASI (§9.2 butir 2) — klasifikasi QAC di lokus pertama terverifikasi, dan klasifikasi Tanzil-wide kata-per-kata memakai morfologi QAC (lihat §4.7).

### §4.4 — Akar yang sudah ada

24 dari 30 akar rentang ini sudah ada di lab (pola eksak `| akar |` atas 600 berkas `.md` = ≥1 hit, tidak dihitung ulang): ʾ-h-l, b-w-ʾ, ʾ-m-n, q-ʿ-d, q-t-l, ʾ-l-h, s-m-ʿ, ʿ-l-m, ṭ-w-f, w-l-y, n-ṣ-r, dh-l-l, w-q-y, sh-k-r, q-w-l, k-f-y, m-d-d, r-b-b, th-l-th, ʾ-l-f, m-l-k, n-z-l, ṣ-b-r, ʾ-t-y, s-w-m — seluruhnya TERVALIDASI (kecuali ʾ-l-h, DRAF — A1). Perlu dicatat: **m-d-d** mempunyai 1 hit pola eksak (di `dossier-al-baqarah-2-11-15.md`), sehingga **bukan** akar baru — lihat §4.6.

### §4.5 — Saksi ẓarf: tiga lokus T — DIPUTUSKAN koordinator 2026-12-01 (opsi b)

Tiga lokus ẓarf **T** tanpa akar (fungsi) — DIPUTUSKAN koordinator 2026-12-01 (§9.2 butir 1):

| Perlakuan (DIPUTUSKAN) | Lokus | Bentuk | Status |
|---|---|---|---|
| **tanpa nomor** | 3:121:1 | *wa-idh* | T (fungsi) |
| **lokus baru saksi 74** | 3:122:1 | *idh* | T (fungsi) |
| **lokus baru saksi 74** | 3:124:1 | *idh* | T (fungsi) |

**Saksi bebas berikutnya TETAP 98** (tidak ada nomor baru yang dikunci). Putusan koordinator atas ketegangan D-1509/B5 — lihat §4.9.

### §4.6 — Catatan akar dan nama diri

- **m-d-d — dua lokus, satu lema *amadda*, BUKAN akar baru** (D-3963). *yumiddakum* 3:124:7 dan *yumdidkum* 3:125:9 sama-sama lema *amadda*; pola eksak `| m-d-d |` sudah 1 hit (di `dossier-al-baqarah-2-11-15.md`), jadi m-d-d sudah ada di lab (TERVALIDASI). Perbedaan bentuk *yumiddakum* vs *yumdidkum* adalah variasi morfologi, bukan akar berbeda.
- **Badr 3:123:4 — nama diri (PN, tanpa akar)** (D-3958). QAC: *bibadrin* = PN (proper noun); bentuk yang sama muncul sebagai nama tempat pada ayat-ayat Badar lain (3:123 satu-satunya kemunculan di rentang ini). Tidak dihitung sebagai akar.
- **m-l-k — *al-malāʾikah* 3:124:12 dan 3:125:14** — dua lokus, satu akar (TERVALIDASI); akar yang sama dengan *malak* 2:30 dan seterusnya. Tidak ada perubahan status.
- **w-q-y — *fa-ittaqū* 3:123:7 dan *watattaqū* 3:125:4** — dua lokus, satu akar (TERVALIDASI).
- **ʾ-m-n — *l-muʾminīna* 3:121:6, 3:124:3; *l-muʾminūna* 3:122:12** — tiga lokus, satu akar (TERVALIDASI).
- **ʾ-l-h — lima lokus DRAF** (3:121:9, 3:122:7, 3:122:10, 3:123:3, 3:123:8) — TAHAN DRAF sesuai A1 (D-3951).

### §4.7 — Verifikasi akar baru

Metode: **verifikasi jalur 2/3** (pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat `verifikasi-akar-baru-3-121-125.py` / `.txt`). Peta karakter-karakter akar (setelah normalisasi *alif*/*hamzah*/*tāʾ marbūṭah* dan strip diacritics) digunakan untuk menghitung kandidat; tiap kandidat diklasifikasi **tulen/FP** dari morfologi QAC (bukan dari heuristik huruf). Untuk akar-akar dengan FP banyak, FP dikelompokkan:

- **gh-d-w** — *ghadwata* 3:121:2; 10 kandidat, 10 tulen, 0 FP (3:121:2, 6:52:6, 7:205:11, 13:15:10, 18:28:7, 24:36:13, 34:12:3, 40:46:4, 68:22:2, 68:25:1). Klasifikasi QAC pada lokus 3:121:2 = gh-d-w. Root family: *ghadā*/*ghuduww* (3:121:2 *ghadwata*).
- **h-m-m** — *hammat* 3:122:2; 19 kandidat, 9 tulen, 10 FP (FP: *allāhumma* ×5, *halumma* ×2, *fahazamūhum* 2:251:1 h-z-m, *mud'hāmmatāni* 55:64:1 d-h-m, *hammāz* 68:11:1 h-m-z). Pencarian bebas `h-m-m` di berkas-berkas lama (2:56–60, 2:207–211) menghasilkan hit — **tetapi itu substring dari gh-m-m**, bukan catatan lab untuk h-m-m (D-3967). Klasifikasi QAC pada lokus 3:122:2 = h-m-m. Root family: *hamma*/*hamm* (3:122:2 *hammat*).
- **f-sh-l** — *tafshala* 3:122:6; 4 kandidat, 4 tulen, 0 FP (3:122:6, 3:152:10, 8:43:10, 8:46:6). Klasifikasi QAC pada lokus 3:122:6 = f-sh-l. Root family: *fashila* (3:122:6 *tafshala*).
- **w-k-l** — *falyatawakkal* 3:122:11; 167 kandidat, 70 tulen (keluarga *tawakkala*/*wakīl*/*wakkala*/*wukkil*), 97 FP (FP: *kadhālika* k-dh-l-k ×38, *kull*/*kullamā* k-l-l ×38, ʾ-k-l ×11, k-l-m ×4, k-f-l ×1, k-h-l ×2, k-l-b ×1, k-m-l ×1, *Mīkāel* ×1). Klasifikasi QAC pada lokus 3:122:11 = w-k-l. Root family: *tawakkala* (3:122:11 *falyatawakkal*).
- **f-w-r** — *fawrihim* 3:125:7; 127 kandidat, 2 tulen (3:125:7, 67:7:8 *tafūr*), 125 FP (FP: *ghafūr* gh-f-r ×91, *kafūr* k-f-r ×15, *fakhūr* f-kh-r ×4, *nufūr* n-f-r ×5, *fa+wa+rabb* ×3, lain ×7: *fauwāriya* w-r-y, *fa-awradahum* w-r-d, *mawfūrā* w-f-r, *fuṭūr* f-ṭ-r, *kāfūrā* k-f-r, *fujūr* f-j-r, *al-mūriyāt* w-r-y). Klasifikasi QAC pada lokus 3:125:7 = f-w-r. Root family: *fawr* (3:125:7 *fawrihim*).
- **kh-m-s** — *bikhamsati* 3:125:11; 8 kandidat, 8 tulen, 0 FP (3:125:11, 8:41:8, 18:22:6, 24:7:1, 24:9:1, 29:14:11, 58:7:21, 70:4:9). Klasifikasi QAC pada lokus 3:125:11 = kh-m-s. Root family: *khamsah* (3:125:11 *bikhamsati*).

**QAC 61/61 halaman morfologi berhasil di-fetch tanpa kekurangan** (lengkap tanpa head/tokenline hilang — D-3965). **Bayna.co: 0 `data-r` mismatch vs QAC; 0 Bayna-r pada lokus tanpa-akar QAC** (D-3964). *Mishbah* (tahlili ringkas) tidak dipakai untuk verifikasi akar.

### §4.8 — Terjemahan lema (usulan lema + terjemahan lema)

| Akar | Lema | Terjemahan |
|---|---|---|
| gh-d-w | ghadā | pergi di pagi hari |
| h-m-m | hamma | berniat (kuat) |
| f-sh-l | fashila | lemah hati / mundur |
| w-k-l | tawakkala | bertawakal |
| f-w-r | fawr | seketika / tiba-tiba |
| kh-m-s | khamsah | lima |

Terjemahan lema di atas **DIKUNCI koordinator 2026-12-01** (disusun dari lema QAC + konteks ayat) — lihat §9.2 butir 2.

### §4.9 — Ẓarf: ketegangan preseden D-1509 (B5) — untuk koordinator

Tiga lokus ẓarf rentang ini (3:121:1 *wa-idh*, 3:122:1 *idh*, 3:124:1 *idh*) semuanya T tanpa akar (fungsi). Ada **ketegangan preseden** yang diputus koordinator (D-3962):

- **Preseden A (3:35:1):** *idh* 3:35:1 diperlakukan sebagai **lokus baru dari saksi 74** yang sudah dikunci (*idh* 3:8:6, TERVALIDASI).
- **Preseden B (3:103:11):** *idh* 3:103:11 dibiarkan **tanpa nomor** per D-1509 (B5 — saksi 29/30 *idh*/*fa-lammā* tetap DRAF, tidak berubah).
- ***wa-idh* tidak punya preseden nomor saksi** (D-3966): lokus-lokus *wa-idh* sebelumnya — 2:125:1, 2:126:1, 2:127:1, 3:81:1 — semuanya tercatat sebagai fungsi tanpa nomor.

**Opsi untuk koordinator:**
**PUTUSAN KOORDINATOR 2026-12-01 — opsi (b) DIPILIH:** *idh* 3:122:1 dan *idh* 3:124:1 dicatat sebagai **lokus baru saksi 74** (*idh* 3:8:6, TERVALIDASI); *wa-idh* 3:121:1 **tanpa nomor**. Alasan: preseden A (3:35:1 = lokus saksi 74) adalah satu-satunya preseden penomoran *idh* yang dikunci sebagai TERVALIDASI (D-2594, D-2632) dan tidak dibatalkan oleh B5 — teks B5 hanya menyatakan saksi 29/30 tidak berubah, tidak melarang lokus *idh* baru melekat pada saksi 74. Preseden B (3:103:11 tanpa nomor) adalah penafsiran satu lokus, bukan putusan pengguna; lokus itu **tetap tanpa nomor** (tanpa penomoran ulang retroaktif, per B2). Untuk *wa-idh*, keempat lokus sebelumnya (2:125:1, 2:126:1, 2:127:1, 3:81:1) semuanya tanpa nomor — 3:121:1 mengikuti praktik itu. **Aturan maju: lokus *idh* murni berikutnya melekat pada saksi 74; lokus *wa-idh* tetap tanpa nomor.** **D-1509 tetap TAHAN DRAF** (saksi 29/30 tidak berubah) dan **saksi bebas berikutnya tetap 98** (tidak ada nomor baru).

## §5 — Tafsir

### §5.1 — Hamka (Tafsir Al-Azhar), 5/5

#### §5.1.1 — Batas segmen dan ukuran

| Ayat | Offset norm (hamka02.txt) | Panjang segmen | Ekor kutipan | Komentar proper | Halaman (inferensi DRAF) |
|---|---|---|---|---|---|
| 3:121 | 557105–566389 | 9.283 kar | 167 kar | 9.034 kar | 909–912 |
| 3:122 | 566389–584563 | 18.173 kar | 83 kar | 17.939 kar | 913–918 |
| 3:123 | 584563–585731 | 1.167 kar | 177 kar | 956 kar | 918–919 |
| 3:124 | 585731–585933 | 201 kar | 190 kar | 11 kar | 919 |
| 3:125 | 585933–587388 | 1.454 kar | 219 kar | 1.235 kar | 919–920 |
| **Total** | | **30.278 kar** | **836 kar** | **≈ 29.175 kar** | |

Header halaman dalam segmen: 267 kar (11 penanda halaman). Arab chars = 0 di kelima segmen (diperiksa programatis — `analisis-tafsir-3-121-125.py` awalnya salah hitung karena bug regex *double backslash* pada pola karakter Arab; sudah diperbaiki dan dihitung ulang: 0 di semua segmen). Penanda batas segmen: `(ayat 121)` di 563715, `(ayat 122)` di 566389, `(pangkal ayat 123)` di 584563, `(ayat 124)` di 585731, `(ayat 125)` di 585933, `(ayat 126)` di 587388. **Tidak ada penanda `(pangkal ayat 121)`, `(pangkal ayat 122)`, `(pangkal ayat 124)`, `(pangkal ayat 125)` di wilayah Ali 'Imran** — segmen dibatasi penanda akhir kutipan `(ayat N)`. Segmen 121 dibuka judul **"(Ayat 121) 909 Perbandingan Antara Kekalahan Di Perang Uhud Dan Kemenangan Di Perang Badar"**. **`(pangkal ayat 121)` = 0 di SELURUH `hamka02.txt`** (D-3902 tetap TERBUKA). **Penanda halaman 901 = 0 di SELURUH berkas** (D-3903 tetap TERBUKA). Halaman pada rentang ini lengkap 909–920 (penanda 920 di norm 588392, tepat sesudah segmen 125). Inferensi halaman per ayat di atas adalah DRAF (dari posisi penanda halaman dalam teks).

#### §5.1.2 — Muqaddimah Juz 4

Muqaddimah Juz 4 (10.644 kar) sudah tercatat di dossier 3:91–95 — **dirujuk ulang di sini, jangan hitung ganda**.

#### §5.1.3 — Ringkasan isi (kata-kata sendiri)

**3:121 (9.034 kar proper).** Hamka membuka dengan perbandingan kekalahan Uhud dan kemenangan Badar: sabar dan takwa adalah kunci kemenangan. Setelah Badar, Quraisy bersumpah membalas dendam — Abu Sufyan (si Sakhar bin Harb) bersumpah tidak akan mandi (tidak beristirahat) sebelum membalas; seratus orang dikirim ke Bani Nadhir; rampasan Suaik; pasukan 3.000 ditambah Kinanah dan Tihamah; Hindun binti Utbah; Wahsyi dijanjikan kebebasan bila membunuh Hamzah. Musyawarah: kaum muda ingin keluar menyongsong musuh, Ibn Ubay ingin bertahan di Madinah — pandangan Nabi sama dengan Ibn Ubay, tetapi tidak dipercaya (dituduh pengecut); "Pantang bagi seorang Rasul…" (Nabi yang sudah memakai baju besi tidak pantas menanggalkannya). Sabtu 15 Syawal tahun 3 H, seribu orang berangkat lalu tinggal 700 setelah Ibn Ubay menarik 300 orangnya. Anak-anak muda yang belum cukup umur disebut "paja-paja" (Minang: anak-anak yang belum dewasa). *Maqāʿida lil-qitāl* — menempatkan kaum mukmin pada posisi-posisi pertempuran.

**3:122 (17.939 kar proper — segmen terpanjang rentang ini).** Dua golongan yang hampir lemah hati: Bani Salmah dan Bani Haritsah. Abdullah bin Amr bin Haraam berpidato meneguhkan mereka. Kisah-kisah syahid dan keberanian: 17 anak di bawah 15 tahun yang ingin ikut; mimpi Khaisamah; Nu'aim bin Malik; Amr bin Juwamah yang pincang (empat putranya ikut); sumpah Abdullah bin Jahasy; 50 pemanah di bawah Abdullah bin Jubair; Abu Dujanah dan pedang Nabi; Zubair melawan Thalhah; Ka'ab bin Malik; Hamzah dibunuh Wahsyi; kavaleri Khalid bin Walid memutar dari belakang; Hindun memakan jantung Hamzah; Fatimah mencabut serpihan helm dari kepala Nabi; dialog Abu Sufyan–Umar; "Kita bertemu lagi di Badar tahun depan". **TEMUAN (D-3970): Hamka menulis "Bani Salmah dari kaum Aus dan Bani Haritsah dari Khazraj" — tertukar** dengan Mishbah, tahlili, dan ringkas/Wajiz (Salamah = Khazraj, Haritsah = Aus), dan **tidak konsisten internal**: dalam segmen yang sama Abdullah bin Amr bin Haraam disebut "dari persekutuan Bani Salmah" (padahal ia tokoh Khazraj). Dicatat sebagai temuan, bukan koreksi sepihak.

**3:123 (956 kar proper).** Badar: 313 melawan 1.000 lebih, kemenangan datang melalui sabar dan takwa; di Uhud kalah karena tidak sabar/takwa. Singkat — Hamka hanya membandingkan kedua perang.

**3:124 (11 kar proper — segmen tanpa komentar sendiri).** Segmen ini **hanya kutipan ayat 125** (201 kar, ekor 190 kar); komentar atas 124+125 diberikan bersama di segmen 125 (D-3972).

**3:125 (1.235 kar proper — komentar gabung 124+125).** "Dengan kedua ayat ini, Nabi disuruh memperingatkan kembali…" — janji 3.000/5.000 malaikat; Fussilat 41:30 (malaikat turun kepada orang yang istiqamah); di Uhud malaikat tidak datang; di Badar 1.000 malaikat (al-Anfal 8:9).

### §5.2 — Quraish Shihab (Tafsir Al-Mishbah), 5/5 HADIR (123–125 berbagi blok gabung)

#### §5.2.1 — Batas blok

| Blok | Offset raw (mishbah2.txt) | Norm | Baris | Folio (kalibrasi, DRAF) | Derau kepala | Header halaman | Komentar proper |
|---|---|---|---|---|---|---|---|
| AYAT 121 | 447189–452983 | 5.668 kar | 9893 | ~179,21 | 69 kar | 84 kar ("200 Kelompok VI ayat 121…" + "Surah Al 'Imran (3) Kelompok VI ayat 122") | 5.515 kar |
| AYAT 122 | 452983–455832 | 2.783 kar | 10016 | ~181,50 | 54 kar | 46 kar ("203: Kelompok VI ayat 123…") | 2.683 kar |
| AYAT 123–126 (gabung) | 455832–456898 | 1.032 kar | 10077 | ~182,63 | — | 38 kar ("Kelompok VI ayat 127 Surah Al Imran (3)") | ≈ 994 kar |

**Kelompok VI (AYAT 121–129)** dibuka sesudah AYAT 120 (lihat dossier 3:116–120). **Tidak ada penanda AYAT 124 / AYAT 125 / AYAT 126 di `mishbah2.txt` wilayah Ali 'Imran (0 masing-masing)** — 123, 124, 125, dan 126 berbagi **satu blok gabung AYAT 123–126** (norm 1.032 kar). Kutipan ayat + awal uraian hilang dalam derau OCR: kepala blok adalah fragmen tengah kalimat "$ Uhud, mereka telah mengalami turunnya malaikat?" (tanda "$" adalah derau OCR). Blok gabung ini **tidak pernah menyebut "tiga ribu" / "lima ribu" / "Badar"** (hitung kata kunci: 123 semua 0; 124/125 hanya *malaikat* = 4). Penanda halaman dalam blok: "200" (AYAT 121) dan "203" (AYAT 122) adalah nomor halaman cetak yang tercetak di dalam teks; folio kalibrasi (~179,21 / ~181,50 / ~182,63) adalah inferensi dari kalibrasi lama (lihat dossier 3:116–120) — keduanya dicatat, keduanya DRAF.

#### §5.2.2 — Ringkasan isi (kata-kata sendiri)

**3:121 (5.515 kar proper).** Al-Biqa'i: ayat ini bukti konkret janji sabar+takwa. *Tubawwiʿu*/*maqāʿida* = keteguhan (*wathan* — menempatkan dengan kokoh). Nabi berangkat Jumat Syawal 3 H / 625 M dari rumah Aisyah, menempatkan pasukan Sabtu. Allah mendengar isi hati (kaum tua vs kaum muda, pemanah). Sapaan langsung kepada Nabi sebagai teguran halus; Hamzah; Ibn Ubay membawa sepertiga pasukan pulang.

**3:122 (2.683 kar proper).** Bani Salamah (Khazraj) + Bani Haritsah (Aus) — **nasab yang benar di sini** (berlawanan dengan Hamka, lihat D-3970). Dua bacaan "Allah penolong kedua golongan": pujian (Allah menolong mereka sehingga tidak jadi mundur) vs teguran (mereka butuh penolong karena lemah). Riwayat Bukhari.

**3:123–126 blok gabung (≈ 994 kar proper — untuk 123, 124, 125, 126 bersama).** Janji tanpa kata "sesungguhnya" (berbeda dengan redaksi al-Anfal); di Uhud malaikat "jangankan terlibat dalam peperangan, turun pun tidak"; rincian keterlibatan malaikat ditangguhkan ke al-Anfal 8:10. **Tidak SEIMBANG penuh**: 121 dan 122 punya blok sendiri, tetapi 123–125 hanya mendapat seperlima blok gabung yang juga mencakup 126 — dicatat sebagai 5/5 HADIR dengan caveat (§9.2 butir 10).

#### §5.2.3 — pdftotext bukan saksi pengganti

Hitungan penanda AYAT di `mishbah2_pdftotext.txt` wilayah Ali 'Imran (`pd[:716816]`): **AYAT 121 = 0, AYAT 122 = 0, AYAT 123 = 1 (pos. 510000), AYAT 124 = 0, AYAT 125 = 0, AYAT 126 = 0, AYAT 127 = 1 (pos. 511242)**. Isi AYAT 121/122/124/125/126 **ada** di `mishbah2.txt` — pdftotext **BUKAN** saksi pengganti (D-3979). Hit-hit pdftotext sesudah pos. 1450901 dan wilayah `mishbah2.txt` ~1,28M adalah Surah an-Nisa' — abaikan.

### §5.3 — Kemenag tahlili (surahquran vs equran), 5/5

| Ayat | surahquran (kar) | equran (kar) | Arab sq / eq | Selisih |
|---|---|---|---|---|
| 3:121 | 577 | 577 | 0 / 0 | identik (0 kar) |
| 3:122 | 772 | 774 mentah (773 norm) | 0 / 0 | hanya transliterasi (eq "Bani Salamah… Bani Haritsah" tanpa makron vs sq "Banī Salamah… Banī Hariṡah"; eq +2 kar mentah: "Haritsah" vs "Hariṡah" +1 dan +1 kar lain) |
| 3:123 | 678 | 679 | 0 / 0 | norm-sama (selisih 1 kar spasi) |
| 3:124 | 2.643 | 2.506 | 113 / 0 | selisih 137 kar = 113 kar Arab + 24 kar artefak |
| 3:125 | 2.643 | 2.506 | 113 / 0 | selisih 137 kar = 113 kar Arab + 24 kar artefak |
| **Total** | **7.313** | **7.042** | **226 / 0** | **selisih 271 kar = 226 kar Arab + 45 kar artefak (netto)** |

**3:124 = 3:125 teks identik di KEDUA sumber** (komentar kelompok disajikan dua kali — sama seperti 3:116–120). **Pola equran menghilangkan matn Arab MUNCUL KEMBALI** (D-4005; bandingkan D-3916 — pola ini 0 di 3:111–115): equran 0 kar Arab vs surahquran 226 kar Arab (113 + 113, hanya di 124/125). 13 run Arab di sq 124 (113 kar total), termasuk kutipan al-Anfal 8:9. Artefak netto 45 kar: transliterasi ḍ→dh, Ḍaḥḥā→ahha, ā→a; sq menyisipkan "( Ingatlah)" (24 kar artefak di 124/125); eq lebih panjang 2 kar di 122 dan 1 kar di 123.

#### Ringkasan isi tahlili (kata-kata sendiri)

**3:121 (577 kar).** Kaum munafik menghasut; sepertiga pasukan kembali; ketaatan menyelamatkan mereka dari kehancuran.

**3:122 (772 kar).** Salamah (Khazraj, sayap kanan) + Haritsah (Aus, sayap kiri); goyahnya hati hanya sebentar (tawakkal).

**3:123 (678 kar).** Badar: lemah/sedikit, musuh tercerai-berai, tawanan, rampasan; sabar+takwa → pertolongan.

**3:124/125 — komentar gabung (2.643 kar sq; disajikan identik dua kali).** Janji 3.000/5.000 malaikat; al-Dahhak (5.000 adalah janji bersyarat); riwayat Ibnu Zaid + **"Maka turunlah ayat ini"** (kaum Muslimin bertanya apakah Allah akan menolong mereka di Uhud seperti di Badar — **klaim asbab, TAHAN DRAF**, lihat §5.8); Badar 1.000 malaikat (al-Anfal 8:9 dikutip); kronik Uhud (pemanah turun, Khalid memutar, Nabi terluka, berkumpul kembali di bukit).

### §5.4 — Kemenag ringkas (qurano) vs Wajiz (surahquran), 5/5

| Ayat | qurano (kar) | Wajiz (kar) | Verbatim? | Selisih |
|---|---|---|---|---|
| 3:121 | 402 | 402 | YA | apostrof `'` vs `’` |
| 3:122 | 537 | 535 | YA | mojibake **"HariÅ¡ah"** (ṡ salah-dekode) + apostrof + 1 spasi |
| 3:123 | 584 | 582 | YA | dua spasi ekstra ("lemah,", "anugerah- Nya") |
| 3:124 | 343 | 341 | YA | "engkau," + gaya kutip |
| 3:125 | 546 | 545 | YA | gaya kutip + "cukup." |
| **Total** | **2.412** | **2.405** | **5/5** | hanya artefak |

**F-334: 0 8-gram bersama di kelima ayat** (Wajiz vs blok Mishbah; untuk 123/124/125 dipakai blok gabung 123–126) — status F-334 **TIDAK BERUBAH**, tidak ada temuan baru (D-3989). **Ringkas = Wajiz verbatim 5/5** (hanya artefak spasi/kutip/mojibake — D-3990).

### §5.5 — Jalalayn dan Mokhtasar, 5/5

| Ayat | Jalalayn (kar) | Mokhtasar (kar) |
|---|---|---|
| 3:121 | 935 | 351 |
| 3:122 | 964 | 459 |
| 3:123 | 284 | 235 |
| 3:124 | 294 | 357 |
| 3:125 | 785 | 398 |
| **Total** | **3.262** | **1.800** |

#### Ringkasan isi (kata-kata sendiri)

**Jalalayn 3:121 (935 kar).** "Hari Sabtu tanggal 7 Syawal tahun ketiga Hijriah", "1.000 atau 950 orang" melawan 3.000 — **tanggal berbeda dengan Hamka (15 Syawal)** (D-3985). **Jalalayn 3:122 (964 kar).** "…maka untuk mengingatkan mereka akan nikmat Allah turunlah ayat:" — **klaim asbab untuk ayat berikut (3:123), TAHAN DRAF** (D-3986; lihat §5.8). **Jalalayn 3:123 (284 kar).** Badar: pertolongan Allah meski lemah. **Jalalayn 3:124 (294 kar).** Qiraat *munzalīna*/*munazzalīna*. **Jalalayn 3:125 (785 kar).** 1.000 → 3.000 → 5.000 (al-Anfal); malaikat di atas kuda belang dengan serban kuning/putih; qiraat *musawwimīna*/*musawwamīna* (D-3987).

**Mokhtasar 3:121 (351 kar).** Nabi berangkat pagi dari keluarganya, menempatkan kaum mukmin pada posisi perang. **Mokhtasar 3:122 (459 kar).** Bani Salimah dan Bani Ḥariṡah (tanpa nasab suku). **Mokhtasar 3:123 (235 kar).** Badar: pertolongan Allah bagi yang lemah. **Mokhtasar 3:124 (357 kar).** Janji 3.000 malaikat — **ditempatkan "dalam perang Badar"**, berbeda dengan Wajiz/tahlili (Uhud) (D-3988). **Mokhtasar 3:125 (398 kar).** Janji 5.000 malaikat bila sabar, takwa, dan musuh datang tiba-tiba.

### §5.6 — Shihab vs Muntakhab (D-1472)

| Ayat | Shihab (kar) | Muntakhab (kar) | Verbatim? |
|---|---|---|---|
| 3:121 | 234 | 235 | TIDAK (strong) |
| 3:122 | 345 | 346 | TIDAK (strong) |
| 3:123 | 1.036 | 1.037 | TIDAK (strong) |
| 3:124 | 224 | 226 | TIDAK (strong) |
| 3:125 | 211 | 212 | TIDAK (strong) |
| **Total** | **2.050** | **2.056** | **5/5 strong** |

**D-1472 kini 159/159 strong** (154 + 5). Shihab 3:123 (1.036 kar) adalah yang terpanjang karena memuat catatan kaki (1) tentang Badar (120 mil barat daya Madinah, berangkat 8 Ramadan 2 H / 5 Maret 624, pertempuran 17 Ramadan / 13 Maret, ~300 orang) (D-3995).

### §5.7 — Ujaran malaikat 3:47 (E8) — TETAP TERBUKA

Hitung "malaikat" (case-insensitive) per tafsir per ayat:

| Tafsir | 3:121 | 3:122 | 3:123 | 3:124 | 3:125 | Total |
|---|---|---|---|---|---|---|
| Hamka | 0 | 0 | 2 | 1 | 7 | 10 |
| Mishbah | 0 | 0 | 4 (blok gabung 123–126) | — | — | 4 |
| Tahlili | 0 | 0 | 0 | 5 | 5 | 10 |
| Jalalayn | 0 | 0 | 0 | 1 | 2 | 3 |
| Mokhtasar | 0 | 0 | 0 | 1 | 1 | 2 |
| Wajiz | 0 | 0 | 0 | 1 | 3 | 4 |

"Jibril" (case-insensitive) = **0 di semua tafsir rentang ini**. **"Malaikat" > 0 untuk pertama kalinya sejak 3:47** — tetapi **semua hit menyangkut malaikat 3:124–125** (janji 3.000/5.000 di Uhud/Badar), BUKAN tutup ujaran 3:47. **E8 tetap TERBUKA s.d. 3:125** (D-3993). Rincian Hamka: 123 = 2 ("Dengan sebab takwa bantuan Malaikat akan datang" + "tigaribu malaikat yang diturunkan" dalam kutipan ayat 124); 124 = 1 ("limaribu malaikat" dalam kutipan ayat 125); 125 = 7 (3.000, 5.000, "kedatangan malaikat", "turun kepada mereka malaikat" dalam kutipan Fussilat 41:30, "bersatulah malaikat", "malaikat itu tidak datang", 1.000 di Badar).

### §5.8 — Asbab al-nuzul (7 pola — D-3894)

Ketujuh pola diterapkan pada Hamka, Mishbah, tahlili (equran + surahquran), ringkas/Wajiz, Jalalayn, Mokhtasar: "asbab", "sebab turun", "turun berkenaan dengan", "diturunkanlah ayat ini", "turunnya ayat", "sebab", "diturunkan". **Satu-satunya hit pola yang relevan: "turunnya ayat" ×1 di Mishbah AYAT 122** — "merasa berbahagia dengan turunnya ayat ini, karena dengan tegas ayat ini menyatakan bahwa Allah swt. adalah penolong mereka" — **diadjudikasi BUKAN klaim asbab** (dua golongan bergembira dengan turunnya ayat — peristiwa, bukan sebab turun) (D-3991).

Hit-hit lain adalah pemakaian biasa, BUKAN klaim asbab: Hamka "sebab" (121: 5, 122: 4, 123: 3, 124: 0, 125: 1) semuanya kausal "sebab"; hit "turun" di Hamka adalah pemanah "turun" dari bukit / malaikat "turun" dalam kutipan Fussilat 41:30; "diturunkan" ×1 (Hamka 123) ada di dalam kutipan ayat 124 ("tigaribu malaikat yang diturunkan").

**DUA klaim asbab asli yang TIDAK tertangkap ketujuh pola** (frasa "turunlah ayat ini" tidak ada dalam set pola — D-3992; diusulkan pola ke-8 "turunlah ayat ini", §9.2 butir 4):

1. **Tahlili 3:124 (= 3:125, teks identik): "Maka turunlah ayat ini"** — sesudah riwayat Ibnu Zaid (kaum Muslimin bertanya apakah Allah akan menolong mereka di Uhud seperti di Badar). Klaim asbab, **TAHAN DRAF** (§11 C).
2. **Jalalayn 3:122: "…maka untuk mengingatkan mereka akan nikmat Allah turunlah ayat:"** — klaim asbab untuk ayat berikut (3:123). **TAHAN DRAF** (§11 C).

Kedua klaim dicatat di §7.3 (D-3983, D-3986) dan §9.2 butir 3. Semua asbab tetap TAHAN DRAF sampai verifikasi dari sumber asbab primer (§11 C).

## §6 — Keputusan dan status akhir

| Butir | Status |
|---|---|
| Token | 61 (11/12/10/13/15); kumulatif Surah 3 = 2.130; Juz 4 = 553; total lab = 8.246 + 29 Fatihah |
| Akar baru | 6 (gh-d-w, h-m-m, f-sh-l, w-k-l, f-w-r, kh-m-s); total lab 522 → 528 (518 T, 10 D) |
| Saksi ẓarf baru | 0 nomor baru — 2 lokus baru saksi 74 + 1 tanpa nomor (DIPUTUSKAN); saksi bebas berikutnya tetap 98 |
| Halaman | 66 BARU (dibuka 3:122) |
| Rukuk | 54 BARU (dibuka 3:121) |
| Rubʿ | 26 berlanjut |
| Bimas | GAGAL ke-25; lubang 110 ayat (3:16–125); 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Hamka | 5/5 (30.278 kar; proper ≈ 29.175 kar; segmen 124 kutipan saja) |
| Mishbah | 5/5 HADIR (121/122 blok sendiri; 123–125 blok gabung 123–126 — tidak SEIMBANG penuh) |
| Tahlili | 5/5 (124 = 125 identik di kedua sumber; pola Arab equran muncul kembali) |
| Ringkas | 5/5 (= Wajiz verbatim; F-334 0 8-gram) |
| Jalalayn | 5/5 |
| Mokhtasar | 5/5 |
| D-1472 | 159/159 strong |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah) |
| E8 | TERBUKA s.d. 3:125 |
| Asbab | 2 klaim baru TAHAN DRAF (tahlili 124/125, Jalalayn 122); usulan pola ke-8 "turunlah ayat ini" |
| Nomor D berikutnya | D-4006 |

## §7 — Butir DRAF (D-3931–D-4005, 75 butir)

### §7.1 — Teks dan terjemahan (D-3931–D-3950)

| No. | Butir | Bukti |
|---|---|---|
| D-3931 | Codepoint rentang ini + kumulatif Surah 3 TIDAK BERUBAH (U+06E2 23, U+06E6 19, U+0654 24, U+06E5 17, U+06E7 6, U+06ED 1) | §3.2; `analisis-teks-3-121-125-posisi.json` |
| D-3932 | AQC U+06E2 3:123 kata #4 `bibadrin` | §3.8(b) |
| D-3933 | AQC U+06ED 3:123 kata #6 `adhillatun` | §3.8(b) |
| D-3934 | AQC U+06E2 3:124 kata #10 `ālāfin` | §3.8(b) |
| D-3935 | AQC U+06E2 3:125 kata #12 `ālāfin` | §3.8(b) |
| D-3936 | AQC 3:121/3:122 identik strict (2/5) | §3.8(b) |
| D-3937 | QC tatweel 3:121 kata #7 `maqāʿida` (+1) | §3.8(a) |
| D-3938 | QC tatweel 3:124 kata #9/#10/#12 (+3) | §3.8(a) |
| D-3939 | QC tatweel 3:125 kata #8/#12/#14 (+3) | §3.8(a) |
| D-3940 | QC strict 3:122/3:123 identik; total 7 tatweel tambahan; seri Surah 3: 29/125 | §3.8(a) |
| D-3941 | Bimas gagal ke-25 (403 + shell Angular 4.999 byte); lubang 110 ayat (3:16–125) | §3.3–§3.5; `bimas-3-121-attempt.json`, `bimas-quran-3-121-attempt.json`, `bimas-site-3-attempt-121-125.html` |
| D-3942 | Saheeh `<sup>` 0 semua ayat; petik 3:124 = 1, 3:125 = 1 | §3.6, §3.8(d) |
| D-3943 | R33 + pra-2019 `<sup>`/petik (R33: 121–123 = 1/1/1, 124/125 petik 2/2; pra-2019: 124 petik 2) | §3.7, §3.8(e) |
| D-3944 | Waqf 3:121 ۗ sesudah kata QAC #8 | §3.1 |
| D-3945 | Waqf 3:122 ۗ sesudah kata QAC #8 | §3.1 |
| D-3946 | Waqf 3:123 ۖ sesudah kata QAC #6 | §3.1 |
| D-3947 | Waqf 3:124 — tidak ada tanda mandiri | §3.1 |
| D-3948 | Waqf 3:125 ۚ sesudah kata QAC #1 | §3.1 |
| D-3949 | Halaman 66 BARU (dibuka 3:122) + rukuk 54 BARU (dibuka 3:121) | §3.8(f) |
| D-3950 | Waqf kumulatif 614 (ۖ198/ۗ162/ۚ215/ۙ6/ۘ4/ۛ4/۞25); Surah 3 saja 124 | §3.8(f) |

### §7.2 — Anotasi (D-3951–D-3967)

| No. | Butir | Bukti |
|---|---|---|
| D-3951 | ʾ-l-h ×5 DRAF (3:121:9, 3:122:7, 3:122:10, 3:123:3, 3:123:8) — A1 TAHAN DRAF | §4.1–§4.2 |
| D-3952 | Akar baru gh-d-w (*ghadā*, 3:121:2; 10 tulen / 10 kandidat) | §4.3, §4.7 |
| D-3953 | Akar baru h-m-m (*hamma*, 3:122:2; 9 tulen / 19 kandidat, 10 FP) | §4.3, §4.7 |
| D-3954 | Akar baru f-sh-l (*fashila*, 3:122:6; 4 tulen / 4 kandidat) | §4.3, §4.7 |
| D-3955 | Akar baru w-k-l (*tawakkala*, 3:122:11; 70 tulen / 167 kandidat, 97 FP) | §4.3, §4.7 |
| D-3956 | Akar baru f-w-r (*fawr*, 3:125:7; 2 tulen / 127 kandidat, 125 FP) | §4.3, §4.7 |
| D-3957 | Akar baru kh-m-s (*khamsah*, 3:125:11; 8 tulen / 8 kandidat) | §4.3, §4.7 |
| D-3958 | Badr 3:123:4 — nama diri (PN, tanpa akar) | §4.2, §4.6 |
| D-3959 | *wa-idh* 3:121:1 (T, fungsi) — TANPA nomor (DIPUTUSKAN, opsi b) | §4.5, §4.9 |
| D-3960 | *idh* 3:122:1 (T, fungsi) — lokus baru saksi 74 (DIPUTUSKAN, opsi b) | §4.5, §4.9 |
| D-3961 | *idh* 3:124:1 (T, fungsi) — lokus baru saksi 74 (DIPUTUSKAN, opsi b) | §4.5, §4.9 |
| D-3962 | Ketegangan D-1509/B5 DIPUTUSKAN (opsi b): *idh* 3:122:1/3:124:1 = lokus baru saksi 74; *wa-idh* 3:121:1 tanpa nomor; D-1509 tetap TAHAN DRAF | §4.9 |
| D-3963 | m-d-d dua lokus (3:124:7, 3:125:9), satu lema *amadda*, BUKAN akar baru (1 hit pola eksak) | §4.4, §4.6 |
| D-3964 | Bayna.co: 0 `data-r` mismatch vs QAC; 0 Bayna-r pada lokus tanpa-akar QAC | §3.8(c), §4.7 |
| D-3965 | QAC 61/61 halaman morfologi berhasil (tanpa kekurangan) | §4.7 |
| D-3966 | *wa-idh* tidak punya preseden nomor saksi (2:125:1, 2:126:1, 2:127:1, 3:81:1 semua tanpa nomor) | §4.9 |
| D-3967 | Hit pencarian bebas `h-m-m` di berkas lama adalah substring gh-m-m, bukan catatan lab untuk h-m-m | §4.7 |

### §7.3 — Tafsir (D-3968–D-3995)

| No. | Butir | Bukti |
|---|---|---|
| D-3968 | Hamka 3:121 — narasi Uhud (Abu Sufyan, 3.000 + Kinanah/Tihamah, Hindun, Wahsyi, musyawarah, 15 Syawal 3 H, 1.000 → 700, "paja-paja") | §5.1.3 |
| D-3969 | Hamka 3:122 — kisah-kisah syahid dan taktik (17 anak, Khaisamah, Amr bin Juwamah, 50 pemanah, Abu Dujanah, Hamzah, Khalid, Hindun, Fatimah, Abu Sufyan–Umar) | §5.1.3 |
| D-3970 | Hamka 3:122 tukar nasab: "Bani Salmah dari kaum Aus dan Bani Haritsah dari Khazraj" — berlawanan dengan Mishbah/tahlili/Wajiz + tidak konsisten internal | §5.1.3 |
| D-3971 | Hamka 3:123 — Badar 313 vs 1.000+, kemenangan lewat sabar+takwa | §5.1.3 |
| D-3972 | Hamka 3:124 tanpa komentar sendiri — segmen hanya kutipan ayat 125 (201 kar, proper 11 kar) | §5.1.1, §5.1.3 |
| D-3973 | Hamka 3:125 — komentar gabung 124+125 (3.000/5.000 malaikat; Fussilat 41:30; Uhud malaikat tidak datang; Badar 1.000 malaikat, al-Anfal 8:9) | §5.1.3 |
| D-3974 | Hamka: tidak ada penanda `(pangkal ayat 121/122/124/125)`; `(pangkal ayat 121)` = 0 di seluruh berkas (lanjutan D-3902, tetap TERBUKA) | §5.1.1 |
| D-3975 | Hamka: penanda halaman 901 = 0 di seluruh berkas (lanjutan D-3903, tetap TERBUKA); halaman 909–920 lengkap | §5.1.1 |
| D-3976 | Mishbah 3:121 — blok sendiri (al-Biqa'i, *tubawwiʿu*/*maqāʿida* = *wathan*, Jumat/Sabtu, dialog Nabi, Ibn Ubay sepertiga pasukan) | §5.2.1–§5.2.2 |
| D-3977 | Mishbah 3:122 — blok sendiri (Salamah Khazraj + Haritsah Aus; dua bacaan; Bukhari) | §5.2.1–§5.2.2 |
| D-3978 | Mishbah 3:123–126 blok gabung (norm 1.032 kar; tanpa penanda AYAT 124/125/126; kutipan + awal uraian hilang dalam derau OCR; tanpa "tiga ribu"/"lima ribu"/"Badar") | §5.2.1–§5.2.2 |
| D-3979 | Mishbah pdftotext AYAT 121/122/124/125/126 = 0 (wilayah Ali 'Imran); isi ada di `mishbah2.txt` — pdftotext BUKAN saksi pengganti | §5.2.3 |
| D-3980 | Tahlili 3:121 (munafik menghasut; sepertiga kembali; ketaatan menyelamatkan) | §5.3 |
| D-3981 | Tahlili 3:122 (Salamah Khazraj kanan + Haritsah Aus kiri; goyah sebentar) | §5.3 |
| D-3982 | Tahlili 3:123 (Badar: lemah/sedikit, musuh tercerai, tawanan, rampasan) | §5.3 |
| D-3983 | Tahlili 3:124 = 3:125 identik (komentar gabung; al-Dahhak; Ibnu Zaid + "Maka turunlah ayat ini" — klaim asbab TAHAN DRAF; al-Anfal 8:9; kronik Uhud) | §5.3, §5.8 |
| D-3984 | Tahlili eq vs sq: pola Arab muncul kembali (eq 0 kar Arab vs sq 226 kar Arab, hanya 124/125; 13 run, 113 kar per ayat); transliterasi 122; spasi 123 | §5.3 |
| D-3985 | Jalalayn 3:121 — "Sabtu 7 Syawal tahun ketiga Hijriah", "1.000 atau 950" (vs Hamka 15 Syawal) | §5.5 |
| D-3986 | Jalalayn 3:122 — "turunlah ayat:" klaim asbab untuk 3:123, TAHAN DRAF | §5.5, §5.8 |
| D-3987 | Jalalayn 3:125 — 1.000 → 3.000 → 5.000; kuda belang, serban kuning/putih; qiraat *musawwimīna*/*musawwamīna*; 3:124 qiraat *munzalīna*/*munazzalīna* | §5.5 |
| D-3988 | Mokhtasar 3:124 — janji 3.000 malaikat ditempatkan "dalam perang Badar" (vs Wajiz/tahlili: Uhud) | §5.5 |
| D-3989 | F-334: 0 8-gram bersama ringkas–Mishbah di kelima ayat; status F-334 TIDAK BERUBAH | §5.4 |
| D-3990 | Ringkas = Wajiz verbatim 5/5 (artefak saja) + mojibake "HariÅ¡ah" (3:122) | §5.4 |
| D-3991 | Asbab: 7 pola → 1 hit "turunnya ayat" (Mishbah 122) BUKAN klaim; 2 klaim baru TAHAN DRAF (tahlili 124/125, Jalalayn 122) | §5.8 |
| D-3992 | Set 7 pola (D-3894) melewatkan "turunlah ayat ini" — diusulkan pola ke-8 | §5.8 |
| D-3993 | E8 tetap TERBUKA s.d. 3:125 — "malaikat" > 0 pertama kali sejak 3:47, tetapi semua tentang 124–125; "Jibril" = 0 | §5.7 |
| D-3994 | Mishbah: header halaman dalam blok (84/46/38 kar) + folio inferensi ~179,21 / ~181,50 / ~182,63 (DRAF) | §5.2.1 |
| D-3995 | Shihab 3:123 (1.036 kar, terpanjang) memuat catatan kaki (1) tentang Badar (120 mil barat daya Madinah; 8 Ramadan 2 H / 5 Maret 624; 17 Ramadan / 13 Maret; ~300 orang) | §5.6 |

### §7.4 — Validasi (D-3996–D-4005)

| No. | Butir | Bukti |
|---|---|---|
| D-3996 | 6 akar baru; total lab 522 → 528 (518 T, 10 D) | §4.3 |
| D-3997 | Saksi ẓarf DIPUTUSKAN (opsi b): 2 lokus baru saksi 74 + 1 tanpa nomor; saksi bebas tetap 98 | §4.5, §4.9 |
| D-3998 | Bimas gagal ke-25; lubang 110 ayat (3:16–125) | §3.4, §6 |
| D-3999 | E8 tetap TERBUKA s.d. 3:125 | §5.7 |
| D-4000 | D-1472 159/159 strong | §5.6 |
| D-4001 | D-1503 tidak berubah (98/773 strip-۞, 97/772 keep-۞); 85 frasa unik (2-kata 39 + 3-kata 46) | §8 |
| D-4002 | Halaman 66 BARU (dibuka 3:122), rukuk 54 BARU (dibuka 3:121) | §3.8(f) |
| D-4003 | Mishbah 5/5 HADIR (121/122 blok sendiri, 123–125 blok gabung 123–126) | §5.2 |
| D-4004 | Ringkas = Wajiz verbatim 5/5; F-334 0 8-gram | §5.4 |
| D-4005 | Tahlili eq vs sq: pola Arab muncul kembali (113 kar Arab per ayat, 124/125); 124 = 125 identik di kedua sumber | §5.3 |

## §8 — Paralelisme (D-1503)

**D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Kelima ayat grup ukuran 1 (tidak ada ayat-identik baru). Frasa unik (kata-murni, 1/1) rentang ini: **85** — 2-kata 39 + 3-kata 46 (3:121 = 15, 3:122 = 15, 3:123 = 13, 3:124 = 20, 3:125 = 22). Tautan terkuat:

- **3:121** ≡ 2:224/2:256/3:34/9:98/9:103/24:21/24:60 — *wa-l-lahu samīʿun ʿalīmun* 8/8; *min ahlika* 2/2 dengan 11:46.
- **3:122** ≡ 3:160/5:11/9:51/14:11/58:10/64:13 — *falyatawakkali l-mu'minūna* 7/7; *waʿalā l-lahi falyatawakkali* 8/8.
- **3:123** ≡ 9:25 — *naṣarakumu l-lahu* 2/2 kata-murni, 3/3 substring.
- **3:124** ≡ 3:125 — *ālāfin mina l-malāikati* 2/2; *mina l-malāikati* 5/5 (3:124, 3:125, 8:9, 17:40, 22:75).
- **3:125** ≡ 3:120/3:186 — *taṣbirū watattaqū* 3/3.

## §9 — Putusan koordinator (DIKUNCI koordinator 2026-12-01)

1. **Saksi ẓarf 98/99/100 — DIPUTUSKAN: opsi (b).** *Idh* 3:122:1 dan *idh* 3:124:1 = **lokus baru saksi 74** (*idh* 3:8:6, TERVALIDASI); *wa-idh* 3:121:1 **tanpa nomor**. Alasan: preseden A (3:35:1 = lokus saksi 74, D-2594/D-2632 TERVALIDASI) tidak dibatalkan B5 — teks B5 hanya menyatakan saksi 29/30 tidak berubah. 3:103:11 tetap tanpa nomor (tanpa penomoran ulang retroaktif, per B2). **Aturan maju: lokus *idh* murni berikutnya melekat pada saksi 74; lokus *wa-idh* tetap tanpa nomor.** D-1509 tetap TAHAN DRAF; saksi bebas berikutnya **tetap 98** (tidak ada nomor baru) (D-3962).
2. **Enam akar baru — DIKUNCI sebagai TERVALIDASI** — gh-d-w, h-m-m, f-sh-l, w-k-l, f-w-r, kh-m-s (total lab 522 → **528**; 518 T, 10 D) — **beserta terjemahan lema §4.8** (ghadā "pergi di pagi hari", hamma "berniat (kuat)", fashila "lemah hati / mundur", tawakkala "bertawakal", fawr "seketika / tiba-tiba", khamsah "lima"). 0-hit pola eksak diverifikasi ulang koordinator untuk keenamnya.
3. **Dua klaim asbab — TAHAN DRAF — DIKUNCI** — tahlili 3:124 (= 3:125) "Maka turunlah ayat ini"; Jalalayn 3:122 "turunlah ayat:" (untuk 3:123) — sampai verifikasi dari sumber asbab primer (§11 C) (D-3983, D-3986).
4. **Tambah pola asbab ke-8 — DIPUTUSKAN: YA, dengan perbaikan bentuk.** Pola ke-8 = **"turunlah ayat"** (tanpa "ini") — menangkap "Maka turunlah ayat ini" (tahlili 3:124) DAN "turunlah ayat:" (Jalalayn 3:122); usulan tim "turunlah ayat ini" terlalu sempit untuk bentuk Jalalayn. Set pola kini **8 frasa**, berlaku mulai rentang 3:126–130; hit baru tetap diadjudikasi manual (D-3992).
5. **Bimas gagal ke-25 (lubang 110 ayat, 3:16–125) — TERBUKA, eskalasi ke agen induk — DIKUNCI** (perlu pembacaan langsung Bimas — live browser — untuk 2019/latin/catatan kaki/waqf 3:121–125).
6. **Hamka `(pangkal ayat 121)` tidak ada + halaman 901 tidak ada — TERBUKA — DIKUNCI** (D-3902/D-3903 lanjutan; celah OCR atau struktur cetakan, belum diputus). Segmen 121 dibuka judul "(Ayat 121) 909 Perbandingan Antara Kekalahan Di Perang Uhud Dan Kemenangan Di Perang Badar".
7. **Mishbah pdftotext AYAT 121/122/124/125/126 = 0 — DIKUNCI.** Isi ada di `mishbah2.txt`; pdftotext BUKAN saksi pengganti (D-3979).
8. **Tahlili eq vs sq: pola Arab muncul kembali — DIKUNCI** (113 kar Arab per ayat, 124/125) — variasi sumber, bukan kesalahan lab (D-4005).
9. **E8 tetap TERBUKA s.d. 3:125 — DIKUNCI** (D-3999).
10. **Mishbah 123–125 berbagi blok gabung 123–126 (tidak SEIMBANG penuh) — DIKUNCI** sebagai 5/5 HADIR dengan caveat (D-4003).

**Catatan tambahan (DIKUNCI sebagai temuan berlabel, bukan koreksi sepihak): D-3970 — Hamka 3:122 tukar nasab** ("Bani Salmah dari kaum Aus dan Bani Haritsah dari Khazraj") — berlawanan dengan Mishbah/tahlili/Wajiz (Salamah = Khazraj, Haritsah = Aus) dan tidak konsisten internal (Abdullah bin Amr bin Haraam disebut "dari persekutuan Bani Salmah" di segmen yang sama).

**Perubahan metode yang berlaku mulai rentang 3:126–130 (diputuskan koordinator 2026-12-01): set pola pencarian asbab diperluas dari 7 menjadi 8 frasa — tambah "turunlah ayat".**

---
*Dossier selesai 2026-12-01. Nomor D berikutnya: D-4006. Saksi ẓarf bebas berikutnya: tetap 98 (tidak ada nomor baru — opsi b).*
