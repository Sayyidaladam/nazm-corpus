# Dossier Ali 'Imran — QS 3:96–100

**Rentang:** QS 3:96–100 (5 ayat). **Butir DRAF:** D-3566–D-3638 (73 butir, §7).
**Status dossier:** SELESAI, menunggu verifikasi koordinator 2026-12-01.
**Berkas kerja:** `analisis-teks-3-96-100.py` + `analisis-teks-3-96-100.json` / `-posisi.json` (teks), `fetch-3-96-100-qac.py` + `qac-3-96-100/` (80 halaman morfologi) + `parse-qac-3-96-100.py` / `morph-rows-3-96-100.json` (anotasi), `bayna-3-96-100.py` / `.json` (Bayna), `fetch-3-96-100.py` + `qc-3-96-100/` + `aqc-3-9{6..100}.json` + `qc-3-96-100.py` / `banding-3-96-100.py` / `.txt` (QC/AQC), `analisis-tafsir-3-96-100.py` / `.txt` + `hamka-3-96-100-segments.json` / `.txt` + `mishbah-3-96-100-segments.json` / `.txt` + `surahquran-3-96-100-parsed.json` (tafsir), `paralel-3-96-100.py` / `.txt`.

## Ringkasan eksekutif

- **Rentang: 3:96–100, 5 ayat.** Token: **80** (3:96 = 10; 3:97 = 25; 3:98 = 12; 3:99 = 19; 3:100 = 14). QAC = Quran.com API v4 (kata saja) = Bayna.co (sesudah gabung) = Tanzil = 80, selisih 0. **Kumulatif Surah 3 s.d. 3:100 = 1.703 token; Juz 4 s.d. 3:100 = 126 token; total lab 7.819 token + 29 kata Fatihah**. Token spasi mentah 84 − 4 tanda mandiri = 80. 3:97 ayat terpanjang rentang ini (25 token, 216 kar); 3:96 ayat terpendek rentang ini (10 token, 91 kar). Tanda mandiri rentang ini 4 (ۖ×1, ۗ×2, ۚ×1).
- **Teks Arab 5/5 byte-identik Tanzil** (SHA-256 per ayat dihitung programatis dari berkas Tanzil). Syaddah 25, dagger 16, waslah 14, maddah 5, U+06DF 3, U+0654 1, tatweel 1 (Tanzil sendiri, 3:98:6 `bi-ʾāyāti`), U+06E2 1, U+06E5 1, U+06E6 0, U+06E7 0, U+06ED 0, U+06D5 0. **Tidak ada codepoint baru vs Surah 2.** **U+06E2 kumulatif Surah 3 NAIK 18 → 19** (3:97:2 `āyātun`); **U+06E5 kumulatif Surah 3 NAIK 15 → 16** (3:97:7 `dakhalahū`); **U+0654 kumulatif Surah 3 NAIK 18 → 19** (3:98:6 `bi-ʾāyāti`); U+06E6 tetap 15; U+06E7 tetap 6. Quran.com `text_uthmani` strict **0/5** (ketiga ayat lain pada rentang sebelumnya masih 2/5 — rentang ini 0/5 karena tatweel pada semua ayat), 5/5 setelah strip tatweel; seri Surah 3: 25/100. AlQuranCloud `quran-uthmani` 1/5 (3:98). Bayna.co **200**; tombol mentah 10/25/13/20/15, sesudah gabung senyawa *yā-* 10/25/12/19/14 = QAC 5/5.
- **Akar baru: DUA (b-r-k dan ʿ-w-j). Total akar lab NAIK 502 → 504 (494 TERVALIDASI, 10 DRAF).** Rentang: 32 akar berkonten berbeda, 37 lema (4 akar berlema >1: ʾ-m-n 3, k-f-r 2, sh-h-d 2, ṭ-w-ʿ 2); lokus DRAF 9 (ʾ-l-h ×6, n-w-s ×2, ʾ-w-l ×1). Komposisi: **54 berkonten (45 T + 9 D) + 24 fungsi + 2 nama diri = 80**. Verifikasi keberadaan: **30/32 akar HIT** pola eksak `| akar |` atas 567 berkas `.md` di `hidden_files`; 2 akar 0-hit (b-r-k, ʿ-w-j) diverifikasi jalur 2/3 (pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat §4.7).
- **Ẓarf: SATU saksi baru — DIKUNCI koordinator 2026-12-01.** *baʿda* 3:100:12 (T, berakar b-ʿ-d) = **saksi 91**. Saksi bebas berikutnya **92**. *baʿdi* sebagai N tetap bukan saksi (preseden 3:89:5, 3:94:7).
- **Batas mushaf: TIDAK ADA batas baru.** Halaman 62, rukuk 51, rubʿ 25, juz 4 sepanjang 3:96–100 (QC + AQC + Tanzil sepakat). Waqf kumulatif Tanzil s.d. 3:100 = 585 (ۖ193/ۗ152/ۚ202/ۙ6/ۘ4/ۛ4/۞24; delta ۖ+1, ۗ+2, ۚ+1).
- **Lubang Bimas berlanjut (kedua puluh kalinya):** API 403, shell Angular 4.999 byte (ukuran sama persis dengan lubang ke-13 s.d. ke-19). Terjemahan 2019, latin, catatan kaki, waqf 3:96–100 TIDAK TERSEDIA (kosong, bukan DRAF-dari-payload). Catatan kaki terakhir terverifikasi tetap no. 86 (3:13).
- **Tafsir SEIMBANG — Mishbah 5/5 penuh (tidak ada yang KOSONG — berbeda dengan 3:93–94).** Hamka 5/5 (total segmen 28.023 kar; komentar proper ≈ 25.266 kar bersih — minus header 152 kar + ekor kutipan 661 kar + blok teks ayat 98–103 dan derau OCR segmen 97 sebesar 1.944 kar; lihat catatan double-count ±20 kar di §5.1.3), **Mishbah 5/5** (3:96 7.631 kar; 3:97 7.539 kar; 3:98 1.761 kar + 3:99 2.925 kar — blok AYAT 98-99 gabungan dipisah lab; 3:100 bagian dari blok AYAT 100-101 gabungan 4.760 kar yang tidak dapat dipisah dari 3:101), tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5. **Pola equran menghilangkan matn Arab — satu kali rentang ini:** 3:96: 235 huruf Arab (QS 14:37, blok 256 kar + kata "Ibrahim" 9 kar). **Pola ringkas–Mishbah (F-334): 0/5 mentah** (tidak perlu adjudikasi); ringkas = Wajiz verbatim 5/5 (selisih hanya artefak spasi/kutip). **D-1472 kini 134/134 strong** (129+5 — strong-normalizer diperluas koordinator 2026-12-01: kupas "?" dan ’ di ujung; 3:98 dan 3:99 kini strong).
- **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi** di 3:47–3:100 (TERBUKA) — "malaikat"/"Malaikat" = 3 di rentang ini (Hamka 3:96 ×1; Jalalayn 3:96 ×1, 3:97 ×1), semuanya sebutan, bukan ujaran malaikat. Catatan metode: hitungan E8 rentang-rentang sebelumnya memakai pencarian case-sensitive huruf kecil saja — "Malaikat" kapital (Hamka) luput dari hitungan itu.
- **Asbab baru — TIGA klaim, MASUK DRAF** (§9.2 butir 5): **3:96–97** (perdebatan Yahudi vs Muslimin soal Ka'bah vs Baitul-Maqdis — Hamka 3:97, Ibn al-Mundzir/al-Azraqi dari Ibnu Juraij); **3:99** (Syaas bin Qais membangkitkan perang Bu'ats antara Aus-Khazraj — Hamka 3:99, al-Faryabi/Ibnu Abi Hatim dari Ibnu Abbas; Ibnu Ishaq/Abu Syaikh; Ibnu Jarir); **3:100** (peristiwa yang sama, dari sisi kaum beriman — Hamka 3:99 ekor; Jalalayn ekor 3:99; Mishbah blok 100-101 via Zaid Ibn Aslam).
- **Paralelisme: D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Tidak ada ayat-identik baru (kelima ayat grup ukuran 1). Tautan terkuat: 3:98 ≡ 3:70 (`lima takfurūna` 2/2, `takfurūna biāyāti` 2/2); 3:100 ≡ 3:149 (`āmanū in tuṭīʿū` 2/2); 3:97 ≡ 2:158 (`ḥijju l-bayti` 2/2); 3:99 ≡ 2:74/2:85/2:140/2:144/2:149 (`wamā l-lahu bighāfilin` 6/6). Frasa unik (1/1) rentang ini: **39** — terbanyak dari 3:97 (13).
- **73 butir DRAF baru D-3566–D-3638** (§7 sekuensial).

## §1 — Metadata

| Butir | Isi |
|---|---|
| Rentang | QS 3:96–100 (5 ayat) |
| Juz | Juz 4 (dibuka 3:93; s.d. 3:100 = 126 token) |
| Token | 80 (10/25/12/19/14) |
| Kumulatif Surah 3 | 1.703 (1.623 s.d. 3:95 + 80) |
| Kumulatif Juz 4 | 126 (46 s.d. 3:95 + 80) |
| Total lab | 7.819 token + 29 kata Fatihah (7.739 + 80) |
| Akar lab | **504 (494 TERVALIDASI, 10 DRAF)** — NAIK dari 502 (2 akar baru) |
| Akar rentang | 32 berbeda, 37 lema (29 TERVALIDASI + 3 DRAF) |
| Lokus DRAF | 9 (ʾ-l-h ×6, n-w-s ×2, ʾ-w-l ×1) |
| Nama diri | 2 (Bakkah ×1, Ibrāhīm ×1) |
| Saksi ẓarf baru | **1 — saksi 91 (DIKUNCI)** (*baʿda* 3:100:12) |
| Halaman mushaf | 62 (dibuka 3:92; tidak ada batas baru) |
| Rukuk | 51 (dibuka 3:92; tidak ada batas baru) |
| Rubʿ / hizb | 25 (hizb 7; dibuka 3:93; tidak ada batas baru) |
| Catatan kaki terakhir terverifikasi | no. 86 (3:13) |
| Bimas | GAGAL ke-20 (403 + shell Angular 4.999 byte) — 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Tafsir | Hamka 5/5, **Mishbah 5/5 SEIMBANG** (3:98–99 dipisah lab; 3:100 blok gabungan 100-101), tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5 |
| F-334 | 0/5 mentah (tidak perlu adjudikasi); ringkas = Wajiz verbatim 5/5 |
| D-1472 | **134/134 strong** (129+5; normalizer diperluas 2026-12-01) |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah); tidak ada ayat-identik baru |
| Nomor D berikutnya | D-3639 |

## §2 — Standar edisi

Sama seperti dossier 3:91–95 dan seluruh seri Ali 'Imran (standar-korpus.md): teks Arab dari berkas Tanzil Uthmani v1.1 yang diunduh (SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — terverifikasi cocok sesi ini); morfologi QAC Leeds `wordmorphology.jsp` disilang Quran.com API v4 dan Bayna.co; terjemahan Kemenag 2019 dari bacaan langsung Bimas (GAGAL — lubang ke-20, lihat §3.4); Inggris Saheeh International (Quran.com resource 20); transliterasi SKB 1987; tafsir Hamka/Quraish Shihab/Kemenag diringkas kata-kata sendiri; **uraian kosong TIDAK BOLEH diisi dari tafsir lain**; qiraat selain Hafs seluruhnya DRAF; rasm Utsmani lapis utama, imla'i belum diputuskan; klasifikasi ẓarf per lokus dari halaman morfologi QAC; definisi token = token QAC; tanda waqf mandiri bukan token (D-62); **semua nomor lokus memakai penomoran kata QAC, BUKAN penomoran spasi-mentah**. Putusan validasi 2026-12-01 (standar-korpus.md §11) dipatuhi: A1 ʾ-l-h TAHAN DRAF (6 lokus pada rentang ini tetap DRAF, tidak diputus); A2 n-w-s TAHAN DRAF (2 lokus; Bayna ʾ-n-s dicatat sebagai varian saksi); A5 ʾ-w-l TAHAN DRAF (1 lokus — lema *awwal*; perdebatan ʾ-w-l vs ʾ-h-l untuk lema *āl* tidak diputus); A11 cakupan ṣ-l-w (DRAF hanya lema *aṣ-ṣalāh* — tidak ada lokus ṣ-l-w pada rentang ini, tidak terpicu); B1 D-48 tetap KONFLIK; B2 tolak konsolidasi saksi ʿinda (diterapkan sebagai prinsip per-lokus — tidak ada saksi ʿinda baru rentang ini); B3 terima n-d-y untuk 2:171:12 (tidak ada lokus *nidāʾ* pada rentang ini); B4 *kullamā* TAHAN DRAF untuk 2:87:17/2:100:1 (tidak ada lokus *kullamā* pada rentang ini); B5 D-1509 TAHAN DRAF (tidak ada lokus *idh* pada rentang ini); C semua asbab TAHAN DRAF sampai verifikasi primer (tiga klaim baru 3:96–97, 3:99, 3:100 masuk DRAF, tidak diputus); F4 penilaian koordinator Juz 3 diterima, klausul f-ʾ-y MOOT (tidak ada lokus f-ʾ-y pada rentang ini); F5 F-334 DITERIMA sebagai temuan lab (ringkas = Wajiz verbatim); E8 ujaran malaikat 3:47 tetap TERBUKA. **Muqaddimah Juz 4 (10.644 kar) sudah tercatat di dossier 3:91–95** (standar-korpus.md §11, catatan koordinator — cetakan Al-Azhar memulai Juz 4 pada 3:92, mushaf standar pada 3:93) — **dirujuk ulang di sini (§5.1.2), jangan hitung ganda**.

## §3 — Teks dan terjemahan

### §3.1 — Teks Arab (Tanzil, verbatim) dan hitungan token

Berkas Tanzil `hidden_files/tanzil/quran-uthmani-txt2.txt` terverifikasi SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (cocok) sebelum ekstraksi. Teks di bawah ini diekstrak programatis dari berkas itu, bukan disalin dari web.

**3:96** — إِنَّ أَوَّلَ بَيْتٍ وُضِعَ لِلنَّاسِ لَلَّذِى بِبَكَّةَ مُبَارَكًا وَهُدًى لِّلْعَٰلَمِينَ

**3:97** — فِيهِ ءَايَٰتٌۢ بَيِّنَٰتٌ مَّقَامُ إِبْرَٰهِيمَ ۖ وَمَن دَخَلَهُۥ كَانَ ءَامِنًا ۗ وَلِلَّهِ عَلَى ٱلنَّاسِ حِجُّ ٱلْبَيْتِ مَنِ ٱسْتَطَاعَ إِلَيْهِ سَبِيلًا ۚ وَمَن كَفَرَ فَإِنَّ ٱللَّهَ غَنِىٌّ عَنِ ٱلْعَٰلَمِينَ

**3:98** — قُلْ يَٰٓأَهْلَ ٱلْكِتَٰبِ لِمَ تَكْفُرُونَ بِـَٔايَٰتِ ٱللَّهِ وَٱللَّهُ شَهِيدٌ عَلَىٰ مَا تَعْمَلُونَ

**3:99** — قُلْ يَٰٓأَهْلَ ٱلْكِتَٰبِ لِمَ تَصُدُّونَ عَن سَبِيلِ ٱللَّهِ مَنْ ءَامَنَ تَبْغُونَهَا عِوَجًا وَأَنتُمْ شُهَدَآءُ ۗ وَمَا ٱللَّهُ بِغَٰفِلٍ عَمَّا تَعْمَلُونَ

**3:100** — يَٰٓأَيُّهَا ٱلَّذِينَ ءَامَنُوٓا۟ إِن تُطِيعُوا۟ فَرِيقًا مِّنَ ٱلَّذِينَ أُوتُوا۟ ٱلْكِتَٰبَ يَرُدُّوكُم بَعْدَ إِيمَٰنِكُمْ كَٰفِرِينَ

| Ayat | Token | Karakter | Byte | SHA-256 |
|---|---|---|---|---|
| 3:96 | 10 | 91 | 173 | `bd38f6332ab29a1964c2c6376a2c56f5042e382c2dc46cf6f802ce36c12ee7e4` |
| 3:97 | 25 | 216 | 405 | `9c43cd5d156733eada9b471e6e9f5989a1cb05a6a1e5d8134aab4833bcc321d9` |
| 3:98 | 12 | 104 | 197 | `be7897ca6dee16b2b678488ad0b485fc417c08c8096cf57da08a04b690c1dc3a` |
| 3:99 | 19 | 162 | 305 | `0575434fd1e127acf5cb848b907f6757aa70c86bf3b79327ac4ca9c6e84d5de5` |
| 3:100 | 14 | 137 | 261 | `1958d154b791faae3858819209ad37ec0ee44d905131fce852a8877faeb48831` |

**Total rentang: 80 token** (10 + 25 + 12 + 19 + 14). **Kumulatif Surah 3 s.d. 3:100 = 1.703 token** (1.623 s.d. 3:95 + 80). **Kumulatif Juz 4 s.d. 3:100 = 126 token** (46 s.d. 3:95 + 80). **Total lab = 7.819 token + 29 kata Fatihah** (7.739 + 80). 3:97 ayat terpanjang rentang ini (25 token, 216 kar); 3:96 ayat terpendek rentang ini (10 token, 91 kar). Tanda mandiri rentang ini: 3:97 ۖ×1 (sesudah kata QAC #5), ۗ×1 (sesudah kata QAC #9), ۚ×1 (sesudah kata QAC #18); 3:99 ۗ×1 (sesudah kata QAC #14) — total 4 tanda mandiri (3:96, 3:98, 3:100 tanpa tanda mandiri).

| Ayat | QAC | Token spasi mentah Tanzil | Tanda mandiri (bukan token) | Selisih QAC vs naif |
|---|---|---|---|---|
| 3:96 | 10 | 10 | 0 | 0 |
| 3:97 | 25 | 28 | 3 (ۖ×1, ۗ×1, ۚ×1) | 0 |
| 3:98 | 12 | 12 | 0 | 0 |
| 3:99 | 19 | 20 | 1 (ۗ×1) | 0 |
| 3:100 | 14 | 14 | 0 | 0 |
| **Total** | **80** | **84** | **4** | **0** |

Selisih token spasi mentah (84) vs QAC (80) = 4, sepenuhnya dijelaskan 4 tanda mandiri. QAC = kata berjenis `word` pada array `words` Quran.com API v4 (10/25/12/19/14 — kata berjenis `end` di akhir tiap ayat dikeluarkan, konvensi yang sama seperti rentang sebelumnya); Bayna.co (tombol 10/25/12/19/14 sesudah gabung = QAC 5/5 — lihat §3.8; pemecahan senyawa *yā-* pada 3:98, 3:99, 3:100). Hitung naif atas seluruh Surah 3 s.d. 3:100: 1.802 token spasi − 95 tanda mandiri − 4 kata basmalah 3:1 (D-2086) = **1.703** — cocok dengan kumulatif (dihitung ulang sesi ini dari berkas Tanzil).

### §3.2 — Syaddah, tatweel, dan codepoint khusus (Tanzil)

**Syaddah 25; dagger-alif 16; waslah 14; maddah 5; sukun bundar U+06DF 3; hamzah-di-atas U+0654 1; tatweel 1; U+06E2 1; U+06E5 1; U+06E6 0; U+06E7 0; U+06ED 0; tanwin fathatan 6, dammatan 4, kasratan 2; sukun U+0652 23.** Per ayat (nomor kata = penomoran QAC — diverifikasi programatis dari berkas Tanzil, `analisis-teks-3-96-100-posisi.json`):

- **3:96** — syaddah 6 (kata QAC #1 `inna`, #2 `awwala`, #5 `lilnnāsi`, #6 `lalladhī`, #7 `bibakkata`, #10 `lilʿālamīn`), dagger 1 (kata #10), sukun 2 (kata #3 `baytin`, #10), fathatan 2 (kata #8 `mubārakan`, #9 `hudan`), kasratan 1 (kata #3).
- **3:97** — syaddah 8 (kata #3 `bayyinātun`, #4 `maqāmu`, #10 `walillahi`, #12 `l-nāsi`, #13 `ḥijju`, #21 `fa-inna`, #22 `l-laha`, #23 `ghaniyyun`), dagger 4 (kata #2 `āyātun`, #3, #5 `ibrāhīm`, #25 `l-ʿālamīn`), waslah 5 (kata #12, #14 `l-bayti`, #16 `istaṭāʿa`, #22, #25), sukun 6 (kata #5, #14×2, #16, #17 `ilayhi`, #25), fathatan 2 (kata #9 `āminan`, #18 `sabīlan`), dammatan 3 (kata #2, #3, #23), **U+06E2 1 (kata #2 `āyātun`)**, **U+06E5 1 (kata #7 `dakhalahū`)**.
- **3:98** — syaddah 2 (kata #7 `l-lahi`, #8 `wal-lahu`), dagger 4 (kata #2 `yāahla`, #3 `l-kitābi`, #6 `biāyāti`, #10 `ʿalā`), waslah 3 (kata #3, #7, #8), maddah 1 (kata #2), sukun 5 (kata #1 `qul`, #2, #3, #5 `takfurūna`, #12 `taʿmalūn`), **U+0654 1 (kata #6 `biāyāti`)**, **tatweel 1 (kata #6 `biāyāti` — tatweel di dalam teks Tanzil sendiri)**, dammatan 1 (kata #9 `shahīdun`).
- **3:99** — syaddah 4 (kata #5 `taṣuddūn`, #8 `l-lahi`, #16 `l-lahu`, #18 `ʿammā`), dagger 3 (kata #2 `yāahla`, #3 `l-kitābi`, #17 `bighāfilin`), waslah 3 (kata #3, #8, #16), maddah 2 (kata #2, #14 `shuhadāu`), sukun 7 (kata #1 `qul`, #2, #3, #9 `man`, #11 `tabghūnahā`, #13 `wa-antum`, #19 `taʿmalūn`), fathatan 1 (kata #12 `ʿiwajan`), kasratan 1 (kata #17).
- **3:100** — syaddah 5 (kata #1 `yāayyuhā`, #2 `alladhīna`, #7 `mina`, #8 `alladhīna`, #11 `yaruddūkum`), dagger 4 (kata #1, #10 `l-kitāba`, #13 `īmānikum`, #14 `kāfirīn`), waslah 3 (kata #2, #8, #10), maddah 2 (kata #1, #3 `āmanū`), sukun 3 (kata #10, #12 `baʿda`, #13), U+06DF 3 (kata #3, #5 `tuṭīʿū`, #9 `ūtū`), fathatan 1 (kata #6 `farīqan`).

**Tidak ada codepoint baru vs Surah 2** (himpunan codepoint rentang ini ⊆ himpunan Surah 2 — diverifikasi programatis atas seluruh 6.236 baris Tanzil). U+06D5 di teks Tanzil rentang ini = 0; **U+06D5 = 0 di seluruh berkas Tanzil** (dihitung ulang sesi ini). Daftar Bimas "3:4:6 (berikutnya 3:49, 3:97)" tetap DRAF sisi Bimas — **3:97 kini terverifikasi sisi Tanzil (U+06D5 = 0)**; **3:49 tetap TIDAK TERVERIFIKASI** karena Bimas tidak terbaca. U+06E2 = 1 di Tanzil rentang ini (3:97:2 `āyātun`); **kumulatif Surah 3 s.d. 3:100 NAIK 18 → 19**. U+06E5 = 1 di Tanzil rentang ini (3:97:7 `dakhalahū` — wāw kecil sesudah ḍammah pada ḍamīr *-hu*); **kumulatif Surah 3 s.d. 3:100 NAIK 15 → 16**. U+06E6 = 0 di Tanzil rentang ini; kumulatif Surah 3 s.d. 3:100 tetap 15. U+06E7 = 0 di rentang ini; kumulatif Surah 3 tetap 6. **U+0654 = 1 di rentang ini** (3:98:6 `biāyāti`); **kumulatif Surah 3 s.d. 3:100 NAIK 18 → 19**. U+06ED = 0 di Tanzil rentang ini; kumulatif Surah 3 s.d. 3:100 = 1 (dari rentang sebelumnya). **Tatweel 1 di Tanzil rentang ini** (3:98:6 `biāyāti` — satu-satunya tatweel Tanzil pada rentang ini; bandingkan §3.8: Quran.com menambah tatweel di atasnya).

### §3.3 — Transliterasi Latin Bimas — TIDAK TERSEDIA

Medan `latin` API Bimas untuk 3:96–100 **tidak dapat diperoleh sesi ini**: live re-fetch GAGAL (D-3574) dan tidak ada payload tersimpan untuk ayat-ayat ini. **Tidak ada latin yang dikutip di berkas ini.** Jangan isi dari Quran.com atau dari ingatan. Perlu pembacaan langsung ulang (live browser) seperti D-2106.

### §3.4 — Terjemahan Kemenag Edisi Penyempurnaan 2019 — TIDAK TERSEDIA

Medan `translation` API Bimas untuk 3:96–100 **tidak dapat diperoleh sesi ini** (alasan yang sama, D-3574/D-3575). **Tidak ada terjemahan 2019 yang dikutip di berkas ini — baik verbatim maupun parafrasa.** Perbandingan redaksi §3.7 di bawah ini hanya memuat R33 dan pra-2019; kolom 2019 dikosongkan dengan sengaja dan ditandai TIDAK TERSEDIA. Perlu pembacaan langsung ulang (live browser).

### §3.5 — Catatan kaki Bimas — TIDAK DIKETAHUI

Apakah ada catatan kaki Kemenag di 3:96–100 **tidak diketahui sesi ini** (Bimas tidak terbaca; tidak ada payload). **Jangan tulis "tidak ada catatan kaki"** — itu klaim yang belum terverifikasi. Nomor catatan kaki terakhir yang terverifikasi tetap **no. 86 (3:13)**.

### §3.6 — Terjemahan Inggris — Saheeh International (Quran.com API v4, resource 20)

#### QS 3:96

Indeed, the first House [of worship] established for mankind was that at Bakkah [i.e., Makkah] - blessed and a guidance for the worlds.

#### QS 3:97

In it are clear signs [such as] the standing place of Abraham. And whoever enters it [i.e., the Ḥaram] shall be safe. And [due] to Allāh from the people is a pilgrimage to the House - for whoever is able to find thereto a way. But whoever disbelieves [i.e., refuses] - then indeed, Allāh is free from need of the worlds.<sup foot_note=196067>1</sup>

#### QS 3:98

Say, "O People of the Scripture, why do you disbelieve in the verses of Allāh while Allāh is Witness over what you do?"

#### QS 3:99

Say, "O People of the Scripture, why do you avert from the way of Allāh those who believe, seeking to make it [seem] deviant, while you are witnesses [to the truth]? And Allāh is not unaware of what you do."

#### QS 3:100

O you who have believed, if you obey a party of those who were given the Scripture, they would turn you back, after your belief, [to being] unbelievers.

`<sup>` pada Saheeh: **1 di kelima ayat** — pada 3:97 (`<sup foot_note=196067>1</sup>` di akhir ayat); 3:96, 3:98, 3:99, dan 3:100 = 0 (isi catatan kaki Saheeh tidak diambil — payload hanya memuat penanda, bukan isi catatan). U+00AD (soft hyphen) = 0 pada kelima Saheeh (diperiksa atas payload JSON mentah). Hitung petik ganda `"` Saheeh: **3:96 = 0, 3:97 = 0, 3:98 = 2, 3:99 = 2, 3:100 = 0**. **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi** di 3:47–3:100 (TERBUKA) — tidak ada ujaran malaikat baru maupun penutupnya pada rentang ini; tiga sebutan "malaikat"/"Malaikat" pada rentang ini (Hamka 3:96 ×1; Jalalayn 3:96 ×1, 3:97 ×1) semuanya sebutan, bukan ujaran (lihat §5.7). **Tim tafsir yang memutus** status ujaran 3:47.

### §3.7 — Perbandingan redaksi: 2019 (TIDAK TERSEDIA) vs Quran.com resource 33 vs pra-2019

Resource 33 (R33) adalah redaksi ketiga, bukan saksi 2019. Teks R33 diambil verbatim dari payload API Quran.com v4; pra-2019 dari AlQuranCloud edisi `id.indonesian`. **Kolom 2019 dikosongkan dengan sengaja (TIDAK TERSEDIA — D-3575).**

- **3:96** — 2019: TIDAK TERSEDIA. / R33: 'Sesungguhnya rumah (ibadah) pertama yang dibangun untuk manusia, ialah (Baitullah) yang di Bakkah (Mekah)<sup foot_note=135084>1</sup> yang diberkahi dan menjadi petunjuk bagi seluruh alam.' / pra-2019: 'Sesungguhnya rumah yang mula-mula dibangun untuk (tempat beribadat) manusia, ialah Baitullah yang di Bakkah (Mekah) yang diberkahi dan menjadi petunjuk bagi semua manusia.'
- **3:97** — 2019: TIDAK TERSEDIA. / R33: 'Di sana terdapat tanda-tanda yang jelas, (di antaranya) maqam Ibrahim.<sup foot_note=135085>1</sup> Barang siapa memasukinya (Baitullah) amanlah dia. Dan (di antara) kewajiban manusia terhadap Allah adalah melaksanakan ibadah haji ke Baitullah, yaitu bagi orang-orang yang mampu<sup foot_note=135086>2</sup> mengadakan perjalanan ke sana. Barang siapa mengingkari (kewajiban) haji, maka ketahuilah bahwa Allah Mahakaya (tidak memerlukan sesuatu) dari seluruh alam.' / pra-2019: 'Padanya terdapat tanda-tanda yang nyata, (di antaranya) maqam Ibrahim; barangsiapa memasukinya (Baitullah itu) menjadi amanlah dia; mengerjakan haji adalah kewajiban manusia terhadap Allah, yaitu (bagi) orang yang sanggup mengadakan perjalanan ke Baitullah. Barangsiapa mengingkari (kewajiban haji), maka sesungguhnya Allah Maha Kaya (tidak memerlukan sesuatu) dari semesta alam.'
- **3:98** — 2019: TIDAK TERSEDIA. / R33: 'Katakanlah (Muhammad), "Wahai Ahli Kitab! Mengapa kamu mengingkari ayat-ayat Allah, padahal Allah Maha Menyaksikan apa yang kamu kerjakan?"' / pra-2019: 'Katakanlah: "Hai Ahli Kitab, mengapa kamu ingkari ayat-ayat Allah, padahal Allah Maha menyaksikan apa yang kamu kerjakan?".'
- **3:99** — 2019: TIDAK TERSEDIA. / R33: 'Katakanlah (Muhammad), "Wahai Ahli Kitab! Mengapa kamu menghalang-halangi orang-orang yang beriman dari jalan Allah, kamu menghendakinya (jalan Allah) bengkok, padahal kamu menyaksikan?"<sup foot_note=135087>1</sup> Dan Allah tidak lengah terhadap apa yang kamu kerjakan.' / pra-2019: 'Katakanlah: "Hai Ahli Kitab, mengapa kamu menghalang-halangi dari jalan Allah orang-orang yang telah beriman, kamu menghendakinya menjadi bengkok, padahal kamu menyaksikan?". Allah sekali-kali tidak lalai dari apa yang kamu kerjakan.'
- **3:100** — 2019: TIDAK TERSEDIA. / R33: 'Wahai orang-orang yang beriman! Jika kamu mengikuti sebagian dari orang yang diberi Kitab, niscaya mereka akan mengembalikan kamu menjadi orang kafir setelah beriman.' / pra-2019: 'Hai orang-orang yang beriman, jika kamu mengikuti sebahagian dari orang-orang yang diberi Al Kitab, niscaya mereka akan mengembalikan kamu menjadi orang kafir sesudah kamu beriman.'

Penanda catatan kaki inline R33: **4 di kelima ayat** — 3:96 (`<sup foot_note=135084>1</sup>` sesudah "(Mekah)"), 3:97 (`<sup foot_note=135085>1</sup>` sesudah "maqam Ibrahim." dan `<sup foot_note=135086>2</sup>` sesudah "mampu"), 3:99 (`<sup foot_note=135087>1</sup>` sesudah "menyaksikan?""); 3:98 dan 3:100 = 0. U+00AD = 0 di semua teks R33 rentang ini (diperiksa dari JSON mentah — tidak perlu pembersihan). Hitung petik ganda `"` R33: **3:96 = 0, 3:97 = 0, 3:98 = 2, 3:99 = 2, 3:100 = 0**; pra-2019: **3:96 = 0, 3:97 = 0, 3:98 = 2, 3:99 = 2, 3:100 = 0**. Catatan redaksi lain: pra-2019 3:96 memakai "mula-mula" + "(tempat beribadat)" + "semua manusia" (R33: "pertama" + "(ibadah)" + "seluruh alam"); pra-2019 3:97 memakai "Padanya" + "tanda-tanda yang nyata" + "barangsiapa" (tanpa spasi) + "menjadi amanlah dia" + "sanggup" + "Maha Kaya" + "semesta alam" (R33: "Di sana" + "tanda-tanda yang jelas" + "Barang siapa" + "amanlah dia" + "mampu" + "Mahakaya" + "seluruh alam"); pra-2019 3:98 memakai "Hai Ahli Kitab" + "mengapa kamu ingkari" + "Maha menyaksikan" + `".` di ujung (R33: "Wahai Ahli Kitab!" + "Mengapa kamu mengingkari" + "Maha Menyaksikan" + `?"` di ujung); pra-2019 3:99 memakai "telah beriman" + "menjadi bengkok" + "Allah sekali-kali tidak lalai" + `".` di ujung (R33: "orang-orang yang beriman" + "(jalan Allah) bengkok" + "Dan Allah tidak lengah" + `?"` di ujung); pra-2019 3:100 memakai "Hai" + "sebahagian" + "sesudah kamu beriman" (R33: "Wahai" + "sebagian" + "setelah beriman").

### §3.8 — Quran.com `text_uthmani` vs Tanzil; AlQuranCloud vs Tanzil; batas mushaf

**Quran.com `text_uthmani`: 0/5 identik strict** — kelima ayat berbeda hanya oleh tatweel. Beda tatweel QC (posisi kata QAC): 3:96 kata #10 `lilʿālamīn` ×1; 3:97 kata #2 `āyātun` ×1, kata #3 `bayyinātun` ×1, kata #25 `l-ʿālamīn` ×1; 3:98 kata #2 `yāahla` ×1, kata #3 `l-kitābi` ×1, kata #6 `biāyāti` ×1 (QC `بِـَٔايَـٰتِ` memakai 2 tatweel, Tanzil `بِـَٔايَٰتِ` memakai 1 — selisih bersih 1); 3:99 kata #2 `yāahla` ×1, kata #3 `l-kitābi` ×1, kata #17 `bighāfilin` ×1; 3:100 kata #1 `yāayyuhā` ×1, kata #10 `l-kitāba` ×1, kata #13 `īmānikum` ×1, kata #14 `kāfirīn` ×1. Total sisipan tatweel QC di atas Tanzil = **14 sisipan pada 14 kata**. **5/5 identik setelah strip tatweel.** Seri identik Surah 3 s.d. 3:100: **25/100** strict (25/95 + 0/5). Waqf Quran.com = Tanzil 5/5 (3:97 ۖ×1, ۗ×1, ۚ×1; 3:99 ۗ×1).

**AlQuranCloud edisi `quran-uthmani` eksplisit (saksi sekunder, D-138): 1/5 identik** (3:98). Beda pada 3:96, 3:97, 3:99, 3:100: tambahan mīm kecil **U+06ED ×7 di atas Tanzil, semuanya sesudah fathatan/dammatan** — 3:96 kata #8 `mubārakan` (AQC `مُبَارَكًۭا`), kata #9 `hudan` (AQC `وَهُدًۭى`); 3:97 kata #3 `bayyinātun` (AQC `بَيِّنَٰتٌۭ`), kata #9 `āminan` (AQC `ءَامِنًۭا`), kata #18 `sabīlan` (AQC `سَبِيلًۭا`); 3:99 kata #12 `ʿiwajan` (AQC `عِوَجًۭا`); 3:100 kata #6 `farīqan` (AQC `فَرِيقًۭا`); **plus tambahan mīm kecil U+06E2 ×1 — 3:96 kata #3 `baytin` (AQC `بَيْتٍۢ`) — sesudah kasratan, BUKAN sesudah fathatan/dammatan** (pola yang sama dengan D-3498 pada 3:92:11 `shayʾin` — kedua kalinya pola ini muncul). U+06E2 AQC pada 3:97 kata #2 `āyātun` **sama dengan Tanzil, bukan tambahan** — mīm kecil itu sudah ada di Tanzil (lihat §3.2). Total AQC rentang ini: U+06ED ×7 tambahan, U+06E2 ×1 tambahan, dan 0 substitusi. Waqf AQC = Tanzil 5/5. Perbedaan-perbedaan ini sistematis (edisi), bukan alasan mengubah saksi utama (Tanzil); dicatat sebagai perbedaan edisi.

**Bayna.co — 200** (`bayna.co/en/koran/3/`, halaman utama surah). Jumlah tombol kata mentah `class="w"` per ayat: 10/25/13/20/15 — **sesudah gabung senyawa *yā-* menjadi 10/25/12/19/14, sama persis dengan QAC**; tombol = QAC **5/5 (10/25/12/19/14)**. Meta per ayat "10/25/13/20/15 words" = hitungan tombol mentah (sebelum gabung). Pemecahan Bayna: *yā* + *ahla* terpisah pada 3:98:2 dan 3:99:2; *yā* + *ayyuhā* terpisah pada 3:100:1 (pola baru — skrip Bayna rentang ini ditambah aturan gabung `yā + ayyuhā`, mengikuti aturan gabung `yā + ahla` yang sudah ada). Teks Arab cocok dengan Tanzil 5/5 (ortografi sederhana); waqf = Tanzil 5/5 (3:97 ۖ×1, ۗ×1, ۚ×1; 3:99 ۗ×1). Tanpa morfologi per kata sebagai saksi — Bayna bukan saksi morfologi (verifikasi `data-r` Bayna vs QAC menjadi bagian tim anotasi).

**Batas mushaf (tiga saksi: QC + AQC + Tanzil): TIDAK ADA BATAS BARU rentang ini.**

- **Halaman 62 (dibuka 3:92) berlanjut.** QC `page_number` + AQC `page` sepakat: **62 untuk 3:96–3:100**.
- **Rukuk 51 (dibuka 3:92) berlanjut.** QC `ruku_number` + AQC `ruku` sepakat: **51 untuk 3:96–3:100**.
- **Rubʿ 25 (hizb 7, dibuka 3:93) berlanjut.** QC `rub_el_hizb_number` + AQC `hizbQuarter` sepakat: **25 untuk 3:96–3:100**.
- **Juz 4 (dibuka 3:93) berlanjut.** QC `juz_number` + AQC `juz` sepakat: **4 untuk 3:96–3:100**. Total Juz 4 s.d. 3:100 = **126 token** (46 s.d. 3:95 + 80).

## §4 — Anotasi

**Sumber morfologi:** QAC Leeds `wordmorphology.jsp` (80 lokus, `location=(3:V:I)`), disilang Quran.com API v4 dan Bayna.co. **Semua nomor lokus memakai penomoran kata QAC** (bukan penomoran spasi-mentah). Status: TERVALIDASI = akar sudah ada di lab dan terverifikasi; DRAF = akar menunggu putusan manusia (ʾ-l-h, n-w-s, ʾ-w-l — TIDAK diputus di sini); BARU = akar baru 0-hit (**2 akar baru sesi ini**: b-r-k, ʿ-w-j — lihat §4.7); F = fungsi (tanpa akar); N = nama diri (tanpa akar). Berkas kerja: `morph-rows-3-96-100.json` (80 baris).

### §4.1 — QS 3:96 (10 kata: 7 berkonten + 2 fungsi + 1 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:96:1 | إِنَّ | inna | ACC | — | F |
| 3:96:2 | أَوَّلَ | awwala | N (accusative, masc) | ʾ-w-l | **DRAF** |
| 3:96:3 | بَيْتٍ | baytin | N (genitive, masc, indef.) | b-y-t | TERVALIDASI |
| 3:96:4 | وُضِعَ | wuḍiʿa | V (perfect, 3msg) | w-ḍ-ʿ | TERVALIDASI |
| 3:96:5 | لِلنَّاسِ | lilnnāsi | P + N (genitive, masc, pl) | n-w-s | **DRAF** |
| 3:96:6 | لَلَّذِى | lalladhī | EMPH + REL (msg) | — | F |
| 3:96:7 | بِبَكَّةَ | bibakkata | P + PN (genitive) | — | N |
| 3:96:8 | مُبَارَكًا | mubārakan | N (accusative, masc, form III, indef.) | b-r-k | TERVALIDASI |
| 3:96:9 | وَهُدًى | wahudan | CONJ + N (accusative, masc, indef.) | h-d-y | TERVALIDASI |
| 3:96:10 | لِّلْعَٰلَمِينَ | lil'ʿālamīna | P + N (genitive, masc, pl) | ʿ-l-m | TERVALIDASI |

### §4.2 — QS 3:97 (25 kata: 16 berkonten + 8 fungsi + 1 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:97:1 | فِيهِ | fīhi | P + PRON (3msg) | — | F |
| 3:97:2 | ءَايَٰتٌۢ | āyātun | N (nominative, fem, pl, indef.) | ʾ-y-y | TERVALIDASI |
| 3:97:3 | بَيِّنَٰتٌ | bayyinātun | ADJ (nominative, fem, pl, indef.) | b-y-n | TERVALIDASI |
| 3:97:4 | مَّقَامُ | maqāmu | N (nominative, masc) | q-w-m | TERVALIDASI |
| 3:97:5 | إِبْرَٰهِيمَ | ib'rāhīma | PN (genitive, masc) | — | N |
| 3:97:6 | وَمَن | waman | REM + COND | — | F |
| 3:97:7 | دَخَلَهُۥ | dakhalahu | V (perfect, 3msg) + PRON (3msg) | d-kh-l | TERVALIDASI |
| 3:97:8 | كَانَ | kāna | V (perfect, 3msg) | k-w-n | TERVALIDASI |
| 3:97:9 | ءَامِنًا | āminan | N (accusative, masc, active participle, indef.) | ʾ-m-n | TERVALIDASI |
| 3:97:10 | وَلِلَّهِ | walillahi | REM + P + PN (genitive) | ʾ-l-h | **DRAF** |
| 3:97:11 | عَلَى | ʿalā | P | — | F |
| 3:97:12 | ٱلنَّاسِ | l-nāsi | N (genitive, masc, pl) | n-w-s | **DRAF** |
| 3:97:13 | حِجُّ | ḥijju | N (nominative, masc) | ḥ-j-j | TERVALIDASI |
| 3:97:14 | ٱلْبَيْتِ | l-bayti | N (genitive, masc) | b-y-t | TERVALIDASI |
| 3:97:15 | مَنِ | mani | REL | — | F |
| 3:97:16 | ٱسْتَطَاعَ | is'taṭāʿa | V (form X, perfect, 3msg) | ṭ-w-ʿ | TERVALIDASI |
| 3:97:17 | إِلَيْهِ | ilayhi | P + PRON (3msg) | — | F |
| 3:97:18 | سَبِيلًا | sabīlan | N (accusative, masc, indef.) | s-b-l | TERVALIDASI |
| 3:97:19 | وَمَن | waman | CONJ + COND | — | F |
| 3:97:20 | كَفَرَ | kafara | V (perfect, 3msg) | k-f-r | TERVALIDASI |
| 3:97:21 | فَإِنَّ | fa-inna | RSLT + ACC | — | F |
| 3:97:22 | ٱللَّهَ | l-laha | PN (accusative) | ʾ-l-h | **DRAF** |
| 3:97:23 | غَنِىٌّ | ghaniyyun | N (nominative, masc, indef.) | gh-n-y | TERVALIDASI |
| 3:97:24 | عَنِ | ʿani | P | — | F |
| 3:97:25 | ٱلْعَٰلَمِينَ | l-ʿālamīna | N (genitive, masc, pl) | ʿ-l-m | TERVALIDASI |

### §4.3 — QS 3:98 (12 kata: 9 berkonten + 3 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:98:1 | قُلْ | qul | V (imperative, 2msg) | q-w-l | TERVALIDASI |
| 3:98:2 | يَٰٓأَهْلَ | yāahla | VOC + N (accusative, masc) | ʾ-h-l | TERVALIDASI |
| 3:98:3 | ٱلْكِتَٰبِ | l-kitābi | N (genitive, masc) | k-t-b | TERVALIDASI |
| 3:98:4 | لِمَ | lima | P + INTG | — | F |
| 3:98:5 | تَكْفُرُونَ | takfurūna | V (imperfect, 2mpl, indicative) + PRON | k-f-r | TERVALIDASI |
| 3:98:6 | بِـَٔايَٰتِ | biāyāti | P + N (genitive, fem, pl) | ʾ-y-y | TERVALIDASI |
| 3:98:7 | ٱللَّهِ | l-lahi | PN (genitive) | ʾ-l-h | **DRAF** |
| 3:98:8 | وَٱللَّهُ | wal-lahu | CIRC + PN (nominative) | ʾ-l-h | **DRAF** |
| 3:98:9 | شَهِيدٌ | shahīdun | N (nominative, masc, indef.) | sh-h-d | TERVALIDASI |
| 3:98:10 | عَلَىٰ | ʿalā | P | — | F |
| 3:98:11 | مَا | mā | REL | — | F |
| 3:98:12 | تَعْمَلُونَ | taʿmalūna | V (imperfect, 2mpl, indicative) + PRON | ʿ-m-l | TERVALIDASI |

### §4.4 — QS 3:99 (19 kata: 13 berkonten + 6 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:99:1 | قُلْ | qul | V (imperative, 2msg) | q-w-l | TERVALIDASI |
| 3:99:2 | يَٰٓأَهْلَ | yāahla | VOC + N (accusative, masc) | ʾ-h-l | TERVALIDASI |
| 3:99:3 | ٱلْكِتَٰبِ | l-kitābi | N (genitive, masc) | k-t-b | TERVALIDASI |
| 3:99:4 | لِمَ | lima | P + INTG | — | F |
| 3:99:5 | تَصُدُّونَ | taṣuddūna | V (imperfect, 2mpl, indicative) + PRON | ṣ-d-d | TERVALIDASI |
| 3:99:6 | عَن | ʿan | P | — | F |
| 3:99:7 | سَبِيلِ | sabīli | N (genitive, masc) | s-b-l | TERVALIDASI |
| 3:99:8 | ٱللَّهِ | l-lahi | PN (genitive) | ʾ-l-h | **DRAF** |
| 3:99:9 | مَنْ | man | REL | — | F |
| 3:99:10 | ءَامَنَ | āmana | V (form IV, perfect, 3msg) | ʾ-m-n | TERVALIDASI |
| 3:99:11 | تَبْغُونَهَا | tabghūnahā | V (imperfect, 2mpl, indicative) + PRON + PRON (3fsg) | b-gh-y | TERVALIDASI |
| 3:99:12 | عِوَجًا | ʿiwajan | N (accusative, masc, indef.) | ʿ-w-j | TERVALIDASI |
| 3:99:13 | وَأَنتُمْ | wa-antum | CIRC + PRON (2mpl) | — | F |
| 3:99:14 | شُهَدَآءُ | shuhadāu | N (nominative, masc, pl) | sh-h-d | TERVALIDASI |
| 3:99:15 | وَمَا | wamā | REM + NEG | — | F |
| 3:99:16 | ٱللَّهُ | l-lahu | PN (nominative) | ʾ-l-h | **DRAF** |
| 3:99:17 | بِغَٰفِلٍ | bighāfilin | P + N (genitive, masc, active participle, indef.) | gh-f-l | TERVALIDASI |
| 3:99:18 | عَمَّا | ʿammā | P + REL | — | F |
| 3:99:19 | تَعْمَلُونَ | taʿmalūna | V (imperfect, 2mpl, indicative) + PRON | ʿ-m-l | TERVALIDASI |

### §4.5 — QS 3:100 (14 kata: 9 berkonten + 5 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:100:1 | يَٰٓأَيُّهَا | yāayyuhā | VOC + N (nominative) | — | F |
| 3:100:2 | ٱلَّذِينَ | alladhīna | REL (mpl) | — | F |
| 3:100:3 | ءَامَنُوٓا۟ | āmanū | V (form IV, perfect, 3mpl) + PRON | ʾ-m-n | TERVALIDASI |
| 3:100:4 | إِن | in | COND | — | F |
| 3:100:5 | تُطِيعُوا۟ | tuṭīʿū | V (form IV, imperfect, 2mpl, jussive) + PRON | ṭ-w-ʿ | TERVALIDASI |
| 3:100:6 | فَرِيقًا | farīqan | N (accusative, masc, indef.) | f-r-q | TERVALIDASI |
| 3:100:7 | مِّنَ | mina | P | — | F |
| 3:100:8 | ٱلَّذِينَ | alladhīna | REL (mpl) | — | F |
| 3:100:9 | أُوتُوا۟ | ūtū | V (form IV, perfect, 3mpl) + PRON | ʾ-t-y | TERVALIDASI |
| 3:100:10 | ٱلْكِتَٰبَ | l-kitāba | N (accusative, masc) | k-t-b | TERVALIDASI |
| 3:100:11 | يَرُدُّوكُم | yaruddūkum | V (imperfect, 3mpl, jussive) + PRON + PRON (2mpl) | r-d-d | TERVALIDASI |
| 3:100:12 | بَعْدَ | baʿda | T (accusative, time adverb) | b-ʿ-d | TERVALIDASI |
| 3:100:13 | إِيمَٰنِكُمْ | īmānikum | N (genitive, masc, form IV, verbal noun) + PRON (2mpl) | ʾ-m-n | TERVALIDASI |
| 3:100:14 | كَٰفِرِينَ | kāfirīna | N (accusative, masc, pl, active participle) | k-f-r | TERVALIDASI |

### §4.6 — Rekap akar (32 akar berkonten berbeda; 37 lema; 29 TERVALIDASI + 3 DRAF)

| # | Akar | Lema dalam rentang | Lokus (rentang ini) | Status |
|---|---|---|---|---|
| 1 | ʾ-w-l | awwal | 3:96:2 | **DRAF** |
| 2 | b-y-t | bayt | 3:96:3, 3:97:14 | TERVALIDASI |
| 3 | w-ḍ-ʿ | wuḍiʿa | 3:96:4 | TERVALIDASI |
| 4 | n-w-s | nās | 3:96:5, 3:97:12 | **DRAF** |
| 5 | b-r-k | mubārak | 3:96:8 | TERVALIDASI (akar baru sesi ini) |
| 6 | h-d-y | hudan | 3:96:9 | TERVALIDASI |
| 7 | ʿ-l-m | ʿālam | 3:96:10, 3:97:25 | TERVALIDASI |
| 8 | ʾ-y-y | āyah | 3:97:2, 3:98:6 | TERVALIDASI |
| 9 | b-y-n | bayyin | 3:97:3 | TERVALIDASI |
| 10 | q-w-m | maqām | 3:97:4 | TERVALIDASI |
| 11 | d-kh-l | dakhala | 3:97:7 | TERVALIDASI |
| 12 | k-w-n | kāna | 3:97:8 | TERVALIDASI |
| 13 | ʾ-m-n | āmin; āmana; īmān | 3:97:9; 3:99:10, 3:100:3; 3:100:13 | TERVALIDASI |
| 14 | ʾ-l-h | Allāh | 3:97:10, 3:97:22, 3:98:7, 3:98:8, 3:99:8, 3:99:16 | **DRAF** |
| 15 | ḥ-j-j | ḥijj | 3:97:13 | TERVALIDASI |
| 16 | ṭ-w-ʿ | istaṭāʿa; aṭāʿa | 3:97:16; 3:100:5 | TERVALIDASI |
| 17 | s-b-l | sabīl | 3:97:18, 3:99:7 | TERVALIDASI |
| 18 | k-f-r | kafara; kāfir | 3:97:20, 3:98:5; 3:100:14 | TERVALIDASI |
| 19 | gh-n-y | ghaniyy | 3:97:23 | TERVALIDASI |
| 20 | q-w-l | qāla | 3:98:1, 3:99:1 | TERVALIDASI |
| 21 | ʾ-h-l | ahl | 3:98:2, 3:99:2 | TERVALIDASI |
| 22 | k-t-b | kitāb | 3:98:3, 3:99:3, 3:100:10 | TERVALIDASI |
| 23 | sh-h-d | shahīd; shuhadāʾ | 3:98:9; 3:99:14 | TERVALIDASI |
| 24 | ʿ-m-l | taʿmalūna | 3:98:12, 3:99:19 | TERVALIDASI |
| 25 | ṣ-d-d | taṣuddūna | 3:99:5 | TERVALIDASI |
| 26 | b-gh-y | tabghūna | 3:99:11 | TERVALIDASI |
| 27 | ʿ-w-j | ʿiwaj | 3:99:12 | TERVALIDASI (akar baru sesi ini) |
| 28 | gh-f-l | ghāfil | 3:99:17 | TERVALIDASI |
| 29 | f-r-q | farīq | 3:100:6 | TERVALIDASI |
| 30 | ʾ-t-y | ūtū (ātā) | 3:100:9 | TERVALIDASI |
| 31 | r-d-d | yaruddūna | 3:100:11 | TERVALIDASI |
| 32 | b-ʿ-d | baʿd | 3:100:12 | TERVALIDASI |

Perincian lema: 37 lema — 28 akar berlema 1 di rentang ini; 4 akar berlema >1 (ʾ-m-n: *āmin* + *āmana* + *īmān*; k-f-r: *kafara* + *kāfir*; sh-h-d: *shahīd* + *shuhadāʾ*; ṭ-w-ʿ: *istaṭāʿa* + *aṭāʿa*). **Komposisi total: 54 berkonten (45 TERVALIDASI + 9 DRAF) + 24 fungsi + 2 nama diri = 80.** Per ayat: 3:96 = 7+2+1 nama diri; 3:97 = 16+8+1 nama diri; 3:98 = 9+3+0 nama diri; 3:99 = 13+6+0 nama diri; 3:100 = 9+5+0 nama diri. **Kumulatif Surah 3 s.d. 3:100 = 1.703 token** (1.623 s.d. 3:95 + 80).

Di luar rekap berkonten: **2 lokus nama diri** pada rentang ini — *Bakkah* 3:96:7 (genitif sesudah *bi*, majrūr dengan fatḥah sebagai ganti kasrah — diptot) dan *Ibrāhīm* 3:97:5 (genitif, majrūr dengan fatḥah sebagai ganti kasrah — diptot) — keduanya PN QAC tanpa akar. Keenam lokus *Allāh* (3:97:10, 3:97:22, 3:98:7, 3:98:8, 3:99:8, 3:99:16) dihitung **berkonten DRAF** mengikuti preseden 3:66–70 (§6: *wal-lahu* 3:66:15 dkk. berkonten DRAF), bukan nama diri.

### §4.7 — Akar baru — DUA (b-r-k dan ʿ-w-j)

**Total akar lab NAIK 502 → 504 (494 TERVALIDASI, 10 DRAF).** Daftar 10 DRAF tidak berubah (a-l-h, n-w-s, y-q-n, ʾ-kh-r, ʾ-w-l, dh-w-y, w-y-l, ʿ-l-n, ṣ-r-ṭ, n-w-r).

Verifikasi keberadaan (pola eksak `| akar |` atas 567 berkas `.md` di `hidden_files`, sebelum berkas rentang ini ditulis): ʾ-w-l 44, b-y-t 23, w-ḍ-ʿ 8, n-w-s 152, h-d-y 114, ʿ-l-m 357, ʾ-y-y 125, b-y-n 182, q-w-m 136, d-kh-l 27, k-w-n 286, ʾ-m-n 261, ʾ-l-h 623, ḥ-j-j 56, ṭ-w-ʿ 33, s-b-l 53, k-f-r 191, gh-n-y 14, q-w-l 440, ʾ-h-l 40, k-t-b 207, sh-h-d 73, ʿ-m-l 101, ṣ-d-d 4, b-gh-y 43, gh-f-l 25, f-r-q 66, ʾ-t-y 191, r-d-d 18, b-ʿ-d 125 — **30 dari 32 akar HIT, 2 akar 0-hit**. Hit terkecil yang HIT diverifikasi sebagai pencatatan akar lab yang sah: ṣ-d-d 4 (dossier 2:217–221, *waṣaddun* 2:217:11 — akar baru sesi itu); w-ḍ-ʿ 8 (dossier 3:36–40); gh-n-y 14 (dossier 2:263–267); r-d-d 18 (dossier 2:81–85).

**Jalur verifikasi kedua akar 0-hit (b-r-k dan ʿ-w-j):**

- **(1) Pola eksak 0-hit:** `| b-r-k |` = 0 dan `| ʿ-w-j |` = 0 atas 567 berkas `.md` di `hidden_files` (sebelum berkas rentang ini ditulis).
- **(2) Pencarian bebas:** `b-r-k`/`baraka`/`mubārak` hanya muncul sebagai sebutan prosa di `tokoh-zarkasyi-suyuti.md` ("Dibuka *tabaraka* (25:1)", "ditutup *tabaraka ismu rabbika* (55:78)") — bukan anotasi akar lab. `ʿ-w-j`/`ʿiwaj` hanya muncul sebagai kutipan prosa di `ekstraksi-biqai-qs19.md` ("*qayyim lā ʿiwaja fīh*") — bukan anotasi akar lab. Tidak ada pencatatan akar lab untuk keduanya di berkas mana pun.
- **(3) Tanzil-wide, per KATA (bukan substring):** pola `ب[اوي]?ر[اوي]?ك` atas seluruh Tanzil menghasilkan 41 lokus kandidat; setelah klasifikasi kata-per-kata: **32 lokus berakar b-r-k** — *barakāt* (7:96:9, 11:48:6, 11:73:9), *bāraknā* (7:137:10, 17:1:17, 21:71:6, 21:81:9, 34:18:6, 37:113:1), *bāraka* (41:10:6), *tabāraka* (7:54:31, 23:14:19, 25:1:5, 25:10:1, 25:61:1, 40:64:20, 43:85:1, 55:78:1, 67:1:5), *būrika* (27:8:5), *mubārak/mubārakah* (3:96:8, 6:92:4, 6:155:4, 19:31:2, 21:50:3, 23:29:5, 24:35:24, 24:61:70, 28:30:10, 38:29:4, 44:3:5, 50:9:5) — dan **9 false positive yang BUKAN b-r-k**: *bāriʾikum* (2:54:13, 2:54:20 — akar b-r-ʾ + ḍamīr *-kum*), *adbārikum* (5:21:12 — akar d-b-r + *-kum*), *akhbārikum/akhbārakum* (9:94:17, 47:31:8 — akar kh-b-r + *-kum*), *ṣabruka* (16:127:3 — akar ṣ-b-r + *-ka*), *lakabīrukumu* (20:71:10, 26:49:10 — akar k-b-r + *-kum*), *biruknihī* (51:39:2 — akar r-k-n sesudah *bi-*). Pola `ع[اوي]?و[اوي]?ج` menghasilkan **9 lokus, semuanya berakar ʿ-w-j** — *ʿiwaj* (3:99:12, 7:45:7, 7:86:14, 11:19:7, 14:3:12, 18:1:15, 20:107:4, 20:108:5, 39:28:5); tidak ada false positive.
- **Saksi QAC:** halaman morfologi QAC 3:96:8 menyatakan akar triliteral *mubārak* adalah "bā rā kāf (ب ر ك)" (form III passive participle); halaman morfologi QAC 3:99:12 menyatakan akar triliteral *ʿiwaj* adalah "ʿayn wāw jīm (ع و ج)". Kedua akar dicatat **TERVALIDASI (akar baru sesi ini)** mengikuti preseden ṣ-d-d (dossier 2:217–221).

### §4.8 — DRAF (9 lokus)

- **ʾ-l-h ×6** (3:97:10, 3:97:22, 3:98:7, 3:98:8, 3:99:8, 3:99:16) — DRAF warisan, tidak diputus sesi ini (perdebatan Allah a-l-h vs ism ʿalam; standar-korpus.md §11 A1 TAHAN DRAF).
- **n-w-s ×2** (3:96:5, 3:97:12) — DRAF warisan, tidak diputus sesi ini (QAC n-w-s vs Bayna.co ʾ-n-s; standar-korpus.md §11 A2 TAHAN DRAF).
- **ʾ-w-l ×1** (3:96:2 *awwal*) — DRAF warisan, tidak diputus sesi ini (perdebatan ʾ-w-l vs ʾ-h-l untuk lema *āl*; standar-korpus.md §11 A5 TAHAN DRAF).

### §4.9 — ẓarf — SATU saksi baru (saksi 91, DIKUNCI)

- ***baʿda* 3:100:12 — saksi 91 (DIKUNCI koordinator 2026-12-01).** Label QAC **T** (accusative time adverb, *ẓarf zamān* manṣūb), berakar b-ʿ-d → berkonten. Saksi ẓarf nomor **91**; saksi bebas berikutnya **92**. Preseden: *baʿda* 2:120:19 (T) adalah saksi kesepuluh ẓarf, naik DRAF → TERVALIDASI tingkat token (validasi-al-baqarah-2-116-120.md) — saksi mengunci lokus, bukan kata (standar-korpus.md §11 B2).
- ***baʿdi* sebagai N tetap BUKAN saksi** — tidak ada lokus *baʿdi* pada rentang ini; preseden *baʿdi* 3:89:5 dan 3:94:7 (N, genitif sesudah *min*) berlaku: label QAC mengikuti iʿrāb lokus, bukan kata.
- **Bukan saksi:** `inna` 3:96:1 (ACC); `lalladhī` 3:96:6 (EMPH + REL); `bibakkata` 3:96:7 (P + PN); `fīhi` 3:97:1 (P + PRON); `waman` 3:97:6, 3:97:19 (REM/CONJ + COND); `ʿalā` 3:97:11, 3:98:10 (P); `mani` 3:97:15 (REL); `ilayhi` 3:97:17 (P + PRON); `fa-inna` 3:97:21 (RSLT + ACC); `ʿani` 3:97:24 (P); `lima` 3:98:4, 3:99:4 (P + INTG); `mā` 3:98:11 (REL); `ʿan` 3:99:6 (P); `man` 3:99:9 (REL); `wa-antum` 3:99:13 (CIRC + PRON); `wamā` 3:99:15 (REM + NEG); `ʿammā` 3:99:18 (P + REL); `yāayyuhā` 3:100:1 (VOC + N); `alladhīna` 3:100:2, 3:100:8 (REL); `in` 3:100:4 (COND); `mina` 3:100:7 (P). **1 lokus T; 0 lokus LOC** pada rentang ini.
- **Tidak ada perubahan atas klasifikasi 2:61–65** (B1 D-48 tetap KONFLIK) dan tidak ada putusan atas akar DRAF yang menunggu manusia (ṣ-l-w — tidak ada lokus ṣ-l-w pada rentang ini, jadi putusan cakupan A11 tidak terpicu; n-w-r, y-q-n, ʾ-w-l — ʾ-w-l 3:96:2 tetap DRAF per A5; klausul f-ʾ-y MOOT per F4 — tidak ada lokus f-ʾ-y pada rentang ini; B3 n-d-y — tidak ada lokus *nidāʾ* pada rentang ini; dh-w-y — tidak ada lokus *dhū* pada rentang ini; B4 *kullamā* — tidak ada lokus *kullamā* pada rentang ini; B5 D-1509 — tidak ada lokus *idh* pada rentang ini).

### §4.10 — Catatan khusus anotasi

- **Lema pertama akar baru (2):** b-r-k — *mubārak* 3:96:8 adalah lema pertama akar ini di lab; ʿ-w-j — *ʿiwaj* 3:99:12 adalah lema pertama akar ini di lab.
- **Lema ganda (4 akar berlema >1):** ʾ-m-n (*āmin* 3:97:9 + *āmana* 3:99:10/3:100:3 + *īmān* 3:100:13 — *īmān* BUKAN lema baru: sudah tercatat di lab sejak 2:108:14, 2:109:10, 2:143:40, 3:86:7, 3:90:5); k-f-r (*kafara* 3:97:20/3:98:5 + *kāfir* 3:100:14); sh-h-d (*shahīd* 3:98:9 + *shuhadāʾ* 3:99:14); ṭ-w-ʿ (*istaṭāʿa* 3:97:16 + *aṭāʿa* 3:100:5 — *tuṭīʿū*).
- **Catatan leksikal 3:96:2:** *awwal* (ʾ-w-l) — lema *awwal* ("pertama"); perdebatan akar A5 menyangkut lema *āl*, bukan *awwal* — lokus tetap DRAF sebagai bagian dari akar ʾ-w-l.
- **Catatan leksikal 3:96:7:** *bibakkata* (Bakkah) — nama diri diptot sesudah *bi-*; *Bakkah* adalah nama lain Makkah (lihat §5 — Hamka, Mishbah, Jalalayn sepakat).
- **Catatan leksikal 3:97:4:** *maqāmu ibrāhīm* (q-w-m) — "tempat berdiri Ibrahim"; perdebatan letak maqam dicatat di §5 (Hamka, Mishbah).
- **Catatan leksikal 3:97:16:** *istaṭāʿa* (ṭ-w-ʿ, form X) — "sanggup/mampu (mengadakan perjalanan)"; pasangannya *tuṭīʿū* 3:100:5 (form IV, jussive).
- **Catatan leksikal 3:98:2/3:99:2:** *yāahla* (ʾ-h-l) — vokatif *yā* + *ahl*; Bayna.co memecah kata ini menjadi dua tombol (lihat §4.10 Bayna).
- **Catatan leksikal 3:100:1:** *yāayyuhā* (tanpa akar → fungsi) — vokatif *yā* + *ayyuhā*; Bayna.co memecah kata ini menjadi dua tombol dan memberi `data-r='أيي'` pada *ayyuhā* (lihat §4.10 Bayna).
- **Catatan leksikal 3:100:12:** *baʿda* (b-ʿ-d) — satu-satunya lokus T pada rentang ini; diusulkan sebagai saksi ẓarf 91 (lihat §4.9).
- **Bayna.co `data-r` vs QAC — 2 mismatch (keduanya A2).** Tombol mentah 10/25/13/20/15; sesudah gabung senyawa *yā-* 10/25/12/19/14 = QAC 5/5; **2 mismatch** pada lokus berkonten — *lilnnāsi* 3:96:5 dan *l-nāsi* 3:97:12 (Bayna ʾ-n-s vs QAC n-w-s — sengketa A2 yang sudah DRAF). **0 mismatch** pada lokus berkonten lainnya. Bayna memecah tiga kata vokatif menjadi dua tombol: *yā* + *ahla* (3:98:2, 3:99:2) dan *yā* + *ayyuhā* (3:100:1) — pola *yā* + *ayyuhā* adalah pola baru (skrip Bayna rentang ini ditambah aturan gabungnya); sesudah digabung, tombol = QAC 5/5. Bayna memberi `data-r='أيي'` pada *ayyuhā* 3:100:1 — satu-satunya `data-r` Bayna pada lokus QAC-tanpa-akar rentang ini (lokus *yāahla* 3:98:2/3:99:2 justru `data-r` kosong). Waqf Bayna = Tanzil 5/5 (3:97 ۖ×1, ۗ×1, ۚ×1; 3:99 ۗ×1). Catatan: bagian Bayna pada `banding-3-96-100.txt` memakai aturan gabung lama (tidak menggabung *yā* + *ayyuhā*, sehingga 3:100 tercatat 15 tombol) — angka yang berlaku adalah dari `bayna-3-96-100.py` yang sudah diperbaiki (14 tombol sesudah gabung).
- **QAC `wordmorphology.jsp` 80/80 lokus 200** via parameter `location=(3:V:I)`. Tidak ada lokus tanpa halaman morfologi; **tidak diperlukan pengganti** (wordbyword/kamus) sesi ini — batas D-1561 tidak terpicu. (Halaman kamus QAC tidak dipakai sesi ini — akar baru dibuktikan dari halaman morfologi lokus itu sendiri + jalur 2/3 di §4.7.)
- **Quran.com API v4 kata (jenis `word`) = QAC 5/5** (10/25/12/19/14; halaman 62; rukuʿ 51; juz 4). `text_uthmani` **0/5 identik strict**, **5/5 identik setelah strip tatweel** (QC 1/3/4/3/4 vs Tanzil 0/0/1/0/0 — **14 sisipan tatweel QC di atas Tanzil pada 14 kata**: 3:96 kata #10; 3:97 kata #2, #3, #25; 3:98 kata #2, #3, #6; 3:99 kata #2, #3, #17; 3:100 kata #1, #10, #13, #14). Waqf Quran.com = Tanzil 5/5.
- **Tanda mandiri rentang ini: 4** — 3:97 ۖ×1 (sesudah kata QAC #5), ۗ×1 (sesudah kata QAC #9), ۚ×1 (sesudah kata QAC #18); 3:99 ۗ×1 (sesudah kata QAC #14). Token spasi mentah 84 − 4 tanda mandiri = 80 token QAC.
- **Nama diri 2 (dua)** — *Bakkah* 3:96:7, *Ibrāhīm* 3:97:5 (lihat §4.6); keenam lokus *Allāh* dihitung berkonten DRAF (§4.6).

## §5 — Tafsir

### §5.1 — Hamka — 5/5

**Segmen Hamka yang dipakai (diambil dari `hamka02.txt` versi normalisasi lab):** segmen 96 = kar norm 407770–411581 (3.810 kar) dengan label `(pangkal ayat 96)`; segmen 97 = 411581–425813 (14.231 kar) dengan label `(pangkal ayat 97)`; segmen 98 = 425813–428179 (2.365 kar) dengan label `(ayat 98)`; segmen 99 = 428179–433296 (5.116 kar) dengan label `(pangkal ayat 99)`; segmen 100 = 433296–435798 (2.501 kar) dengan label `(ayat 100)`; segmen 101 dimulai di 435798 dengan label `(pangkal ayat 101)`. Semua segmen rantai tersambung (akhir segmen N = awal segmen N+1, diverifikasi programatis atas berkas `hamka02.txt`). **Tidak ada** marker `(pangkal ayat 98)` maupun `(pangkal ayat 100)` pada rentang ini — segmen 98 dan 100 dibuka marker `(ayat N)`. **Jumlah karakter Arab = 0** pada kelima segmen (diperiksa programatis; kutipan ayat memakai transliterasi Latin dalam teks Hamka). **Header halaman** total 152 kar atas 9 marker (1 di segmen 96, 5 di segmen 97, 1 di segmen 98, 1 di segmen 99, 1 di segmen 100 — marker "(Ayat 100-101) 861" terletak di dalam ekor kutipan segmen 99, lihat §5.1.3).

#### §5.1.1 — Ringkasan isi Hamka per ayat (kata-kata sendiri)

**3:96 — rumah pertama, Bakkah, dan bantahan atas Baitul-Maqdis.** Hamka membaca ayat ini sebagai penegasan bahwa rumah pertama yang didirikan buat manusia beribadat kepada Allah Yang Maha Esa ialah yang di Bakkah — Bakkah nama lain Makkah (huruf Ba dan Mim berdekatan makhrajnya, keduanya huruf bibir). Ka'bah disebut pula Bait-Allah, bukan karena Allah bertempat di situ, melainkan karena didirikan semata-mata untuk menyembah Allah yang Tunggal. Sebelum Ka'bah belum ada rumah suci untuk menyembah Allah semata-mata; Nuh belum sempat mendirikan rumah ibadat; Ibrahim pendiri Ka'bah adalah nenek moyang semua nabi dan rasul (cabang Bani Israil maupun Bani Ismail). Hamka meriwayatkan hadis Bukhari-Muslim: dasar Ka'bah dibuat oleh Malaikat sebelum Adam dijadikan, dan 40 tahun sesudah itu dibuat pula dasar Baitul-Maqdis; hadis Abu Zar (Bukhari-Muslim): jarak pembinaan Ka'bah oleh Ibrahim dengan Baitul-Maqdis hanya 40 tahun; Ya'qub menegakkan dasar-dasar Baitul-Maqdis, Sulaiman menyempurnakannya (kira-kira 800 tahun sebelum Isa lahir). Ayat ini peringatan kepada Yahudi yang selalu mengatakan Baitul-Maqdis jauh lebih utama daripada Ka'bah. Hamka menutup dengan berkat Ka'bah: Makkah di lembah yang tidak ada tumbuh-tumbuhan namun penduduknya tidak kekurangan makanan; haji dan umrah meramaikan negeri itu; salat lima waktu menghadap ke sana tiada henti ("bumi ini selalu beredar keliling matahari"), sehingga Ka'bah tetap mengalirkan *hudan* (petunjuk) di seluruh alam. **Ekor segmen 96 memuat kutipan ayat 97 (38 kar)** — kutipan pembuka untuk ayat berikutnya.

**3:97 — tanda-tanda, maqam Ibrahim, keamanan tanah haram, dan perintah haji.** Segmen terpanjang rentang ini (14.231 kar). Hamka mendaftar tanda-tanda yang nyata di sekeliling rumah pertama: sumur zamzam (dikurniakan kepada Hajar ibu Ismail; kabilah Jurhum mendiami tempat itu; dari perkawinan Ismail dengan anak perempuan Jurhum timbul bangsa Arab Musta'ribah yang menurunkan Quraisy dan Muhammad); Shafa dan Marwah (tempat Hajar berlari-lari mencari air); dan yang paling penting, maqam Ibrahim — tempat Ibrahim berdiri ketika salat dan beribadat. Hamka mencatat perbedaan penafsiran tentang letak maqam yang sebenarnya (sebagian ahli tafsir: batu di sebelah Ka'bah tempat salat dua rakaat sesudah tawaf; sebagian: seluruh pekarangan Masjidil-Haram adalah maqam Ibrahim) dan perselisihan 1957 antara ahli bangunan dan ulama Makkah soal pemindahan maqam — footnote: pada Rajab 1387 (Oktober 1967) Raja Faisal memerintahkan meruntuhkan bangunan maqam dan membangun yang baru diundurkan ke belakang, tetapi batu tempat Ibrahim berdiri tetap di tempat asalnya. Hamka meriwayatkan perdebatan Yahudi vs Muslimin (Ibn al-Mundzir dan al-Azraqi dari Ibnu Juraij): Yahudi berkata Baitul-Maqdis lebih agung karena tempat berpindah nabi-nabi dan di bumi suci; Muslimin menjawab Ka'bahlah yang lebih agung; Rasulullah mendengar pertengkaran itu, lalu turunlah ayat ini sebagai jawab pemutus. Hamka menegaskan jaminan keamanan tanah haram sejak Ibrahim: pembunuh yang terjumpa di Masjidil-Haram tidak dibalaskan dendamnya di tempat itu; yang dikecualikan hanyalah hukuman pidana (potong tangan pencuri, rajam penzina, hukum bunuh) dan berburu binatang buruan dilarang (denda — rujuk QS 5). Bagian "Perintah Haji": haji wajib sekali seumur hidup bagi yang sanggup (bekal, perjalanan tidak sulit, badan sehat); haji = *qashad* (sengaja menuju sesuatu); umratul qadha tahun ke-7 (padahal di Ka'bah masih ada 360 berhala, di Shafa masih tertegak berhala al-Lata); Sa'i tetap diteruskan karena semata-mata ibadat karena Allah (rujuk "tafsir ayat 105 Surat al-Baqarah" — diduga 2:158, lihat §5.1.3). Hamka mengutip hadis tarhib haji (Ibnu 'Adi dari Abu Hurairah): "Barangsiapa yang telah mati, padahal dia belum haji, maka biarlah dia mati, (boleh pilih) jika dia suka, jadi Yahudi atau jadi Nasrani"; dan ancaman Umar: hendak mengutus orang menyelidiki yang mampu tapi tak berhaji untuk dikenakan jizyah — "Sebab mereka bukan Islam. Mereka bukan Islam." Ujung ayat: kufur — sekurang-kurangnya kufur nikmat — bagi yang mampu tapi tak berhaji; Hamka membantah alasan "naik haji hanya memperkaya orang Arab" (orang yang sama melawat ke Eropah/Amerika dan memperkaya orang Barat; tiap negeri memajukan tourisme). **Ekor segmen 97 memuat kutipan ayat 98 (142 kar)**; segmen ini juga memuat blok teks ayat 98–103 cetakan + derau OCR 1.944 kar (lihat §5.1.3).

**3:98 — mengetuk hati nurani ahlul-kitab.** Hamka membaca ayat ini sebagai tuntunan dakwah: mengetuk hati atau menyadarkan pihak lawan supaya jangan mendustai hati nurani sendiri — hati nurani kalau dibebaskan dari hawa nafsu pasti mengatakan yang benar tetap benar; hati nurani tidak pernah berbohong. Yang dimaksud ahlul-kitab ialah pemuka-pemuka Yahudi di Madinah ataupun utusan-utusan Nasrani dari Najran. Bukti-bukti sudah banyak: Ibrahim nenek moyang keturunan Sam yang mendirikan Ka'bah, tandanya masih dapat dilihat (maqam Ibrahim); kedatangan Rasulullah penyambung ajaran Ibrahim, sedang ajaran Ibrahim yang sejati tentang tauhid terdapat pula dalam kitab-kitab mereka sendiri. Hamka mencatat teguran lunak-lembut lebih berkesan daripada teguran kasar bagi orang Yahudi dan Nasrani yang halus perasaannya — mereka mengakui lebih tinggi daripada orang Arab Jahiliyah karena keturunan ahli kitab (Taurat, Zabur, Injil) yang pasti mengandung kebenaran. **Ekor segmen 98 memuat kutipan ayat 99 (165 kar).**

**3:99 — kecurangan, dengki, dan Syaas bin Qais.** Hamka bertanya: mengapa kamu securang itu — tidak jujur padahal keturunan kitab yang berisi hikmat dan ajaran budi yang tinggi; bukan saja menyanggah kebenaran, bahkan menghalang-halangi orang lain yang mau percaya; jalan yang lurus dibengkokkan, maksud yang baik disalahartikan, fitnah dusta dikarang-karangkan. Pangkalnya dengki — karena Nabi timbul dari kalangan Arab — dan sombong karena merasa paling tinggi. Hamka meriwayatkan sebab ayat ini (al-Faryabi dan Ibnu Abi Hatim dari Ibnu Abbas; Ibnu Ishaq dan Abu Syaikh): orang Yahudi dengki melihat Aus dan Khazraj hidup damai dan berkasih-sayang sesudah menerima ajaran Nabi; seorang Yahudi tua, Syaas bin Qais, masuk ke majlis mereka dan membangkitkan kembali perang Bu'ats (perang kabilah Aus-Khazraj zaman jahiliyah) sampai mereka nyaris berkalahi; Rasulullah segera datang, menasihati dan mendamaikan mereka. Riwayat yang lebih panjang: pidato Rasulullah ("Ma'asyiral Muslimin! Allah, Allah! Mengapa kamu bangkit-bangkit kembali dakwa jahiliyah? Padahal aku masih ada di tengah-tengah kamu? Sesudah Allah memberi kamu hidayat dengan Islam?..."); mereka sadar, melemparkan senjata, menangis dan berpelukan. Ibnu Jarir: "Maka turunlah ayat ini. Wahai ahlulkitab! Mengapa kamu palingkan dari jalan Allah orang-orang yang telah beriman (sampai ujung ayat ini), sebagai teguran kepada si Syaas bin Qais pengacau itu." Terhadap Aus bin Qaizhij dan Jabbar bin Shakhr — kedua pemuka Aus dan Khazraj yang telah gelap mata — turun pula ayat berikutnya (3:100). **Ekor segmen 99 memuat kutipan ayat 100 (230 kar, termasuk header "(Ayat 100-101) 861" yang terselip di tengah kutipan — lihat §5.1.3).**

**3:100 — waspada terhadap hasutan pemecah persatuan.** Hamka merenungi ayat ini bersama ayat sebelumnya: wibawa dan kekuasaan Rasulullah di Madinah — baik Yahudi maupun kaum Muslimin keduanya rakyat beliau. Yahudi dinasihati jangan memungkiri kebenaran dan jangan mengacaukan kaum Muslimin (agama mereka sendiri tidak pernah diganggu kaum Muslimin; Taurat memerintahkan kasih sayang sesama manusia); kaum beriman diperingatkan supaya berhati-hati, jangan turuti kehendak sebahagian ahlul-kitab — maksud mereka supaya kamu jadi kafir kembali, kembali ke hidup jahiliyah, bermusuh-musuhan antarkabilah, dari terang iman ke gelap kufur; kalau itu kejadian kamu akan lemah kembali sesudah kuat, dan Yahudilah yang akan menguasai kamu. Hamka menganalogikan dengan zaman moden: provokasi, intimidasi, dan "gerpol" (gerilya politik) — musuh berusaha memecah persatuan yang kompak (Muhajirin-Anshar, Aus-Khazraj, antarkabilah); Yahudi insaf bahwa kalau persatuan ini terus, mereka tidak akan naik lagi. Segmen berakhir dengan kutipan ayat 101. **Ekor segmen 100 memuat kutipan ayat 101 (86 kar).**

#### §5.1.2 — Muqaddimah Juz 4 — dirujuk ulang dari dossier 3:91–95 (jangan hitung ganda)

Muqaddimah Juz 4 (10.644 kar) **sudah tercatat di dossier 3:91–95** (§5.1.2 dan §9.2 butir 8 — DIKUNCI koordinator 2026-12-01) — posisinya di segmen 91, sesudah ujung ayat 91 dan sebelum ayat 92. Perbedaan pembagian juz dicatat sebagai temuan tetap di standar-korpus.md §11: cetakan Al-Azhar memulai Juz 4 pada **3:92** ("Ayat 92 hingga 200"), sedangkan mushaf standar (Tanzil/QC/AQC) pada **3:93**; peta mushaf lab memakai batas standar. **Muqaddimah itu tidak dihitung lagi di dossier ini** — total Hamka 28.023 kar pada rentang ini tidak memuatnya.

#### §5.1.3 — Derau OCR Hamka

- **Header halaman 152 kar** atas 9 marker (segmen 96: 1; segmen 97: 5; segmen 98: 1; segmen 99: 1; segmen 100: 1) — dikeluarkan dari hitungan komentar.
- **Blok teks ayat 98–103 cetakan + derau OCR segmen 97 (1.944 kar).** Di ekor segmen 97, sesudah komentar 3:97 selesai, cetakan mencetak teks ayat 98–103 berturut-turut (terjemahan Hamka atas 3:98–3:103, termasuk ayat 102–103 yang di luar rentang ini) diikuti derau OCR berat (±600 kar karakter acak: "857 200 DR 2 9", "2t— s2 KAN Or LI Ja J3 Pa P 2. r 2 Gene 10 $ DA dea An Al 2. È 22 7 r 2», cet. >22 E ha d AT Ja, 2 DA 20 Bae » Sa ED e GEA re os dl a o bror Gt : 2 22 1r È s Dok ewal la Tat 5 er 33 2222 - 2. ean yag dy Ss al Te sn Ta aa SEA Ob san ia il 3 iz 90 Jaga 22 - 5 Pa a saia Gp aa Iga laa opal Le 2 3 ob Bts g GI 35 so 858 Tafsir Al-Azhar (Juzu' 4) (103) ..." dan seterusnya) — dikeluarkan dari hitungan komentar proper. Komentar proper segmen 97 ≈ 12.113 kar (411581 s.d. awal blok ayat di 423694). Catatan: halaman **857 hilang di OCR** (lompat dari 856 ke 858) — DRAF (preseden D10/D11 — halaman Hamka hilang di OCR).
- **Header "(Ayat 100-101) 861" terselip di dalam ekor kutipan segmen 99** — kutipan ayat 100 ("Wahai orang [header] orang yang beriman! Jikalau kamu ikuti...") terpotong header halaman di tengah kalimat. Header ini sudah dihitung dalam 152 kar header di atas; karena ekor kutipan 230 kar ikut memuatnya, hitungan komentar proper ≈ 25.266 kar (28.023 − 152 − 661 − 1.944) merendahkan ±20 kar (double-count header yang terselip). Dicatat sebagai artefak, bukan dua pengurang yang berbeda.
- **Rujukan Hamka "tafsir ayat 105 Surat al-Baqarah" (segmen 97, soal Sa'i)** — diduga salah cetak/OCR; yang dimaksud hampir pasti **QS 2:158** (ayat tentang Shafa dan Marwah). Dicatat DRAF (preseden D-2769, D-3534 — rujukan ayat yang perlu verifikasi cetak). Rujukan lain segmen 97 yang benar: 2:126 dan 14:37 (Ibrahim); rujukan QS 5 (al-Ma'idah) soal denda berburu di tanah haram benar; rujukan 3:50 pada dossier sebelumnya (Isa menghalalkan makanan) tidak terulang di sini.
- **Rujukan "ayat 126" dan "Surat Ibrahim (Surat ke-14) ayat 37"** dalam segmen 97 benar (2:126 doa Ibrahim untuk Makkah; 14:37 doa Ibrahim — dikutip juga oleh tahlili dan Mishbah 3:96).

#### §5.1.4 — Halaman Hamka — inferensi DRAF

Halaman cetak Hamka (inferensi dari marker halaman + kalibrasi dossier-dossier sebelumnya — DRAF, belum diverifikasi terhadap cetakan): **3:96: 851–852; 3:97: 853–858; 3:98: 858–859; 3:99: 859–861; 3:100: 861–862**. Marker halaman yang terdeteksi: segmen 96 memuat halaman 852 (di 410111); segmen 97 memuat 853 (413069), 854 (416064), 855 (418732), 856 (421469), 858 (424976) — **857 hilang di OCR**; segmen 98 memuat 859 (427135, header "(Ayat 99) 859" — header ayat 99 terletak di ekor segmen 98); segmen 99 memuat 860 (430060) dan 861 (433094, header "(Ayat 100-101) 861" terselip di ekor kutipan); segmen 100 tanpa marker baru (861–862; marker 862 terdeteksi di 436074, sudah di dalam segmen 101). Halaman 858 dipakai bersama oleh 3:97 (ekor) dan 3:98 (awal); halaman 859 dipakai bersama oleh 3:98 (ekor) dan 3:99 (awal); halaman 861 dipakai bersama oleh 3:99 (ekor) dan 3:100 — halaman yang sama memuat dua ayat, seperti pola sebelumnya (3:90 di 835–836; 3:92/3:93/3:94 di 849–850).

### §5.2 — Al-Mishbah (Quraish Shihab) — SEIMBANG (5/5)

**Temuan utama rentang ini: Mishbah SEIMBANG — 5/5 penuh, tidak ada yang KOSONG** (berbeda dengan 3:93–94 pada dossier sebelumnya). Berkas `mishbah2.txt` memuat blok "AYAT 96" (raw 355895–363703, baris 7926 s.d. AYAT 97 baris 8100), blok "AYAT 97" (raw 363703–371394, baris 8100 s.d. AYAT 98-99 baris 8249), blok gabungan "AYAT 98-99" (raw 371394–376190, baris 8249 s.d. AYAT 100-101 baris 8350), dan blok gabungan "AYAT 100-101" (raw 376190–381060, baris 8350 s.d. AYAT 102 baris 8453). **Tidak ada penanda AYAT 99 mandiri maupun AYAT 101 mandiri** di wilayah Ali 'Imran berkas itu (0 kemunculan) — keduanya hanya ada sebagai blok gabungan. Berkas `mishbah2_pdftotext.txt` memuat blok AYAT 98-99 dan AYAT 100-101 yang sama (masing-masing 1 kemunculan di wilayah Ali 'Imran); **AYAT 96 TIDAK ADA di pdftotext** (0 kemunculan) — pdftotext bukan saksi pengganti untuk 3:96. Salinan kedua di `mishbah2.txt` (offset ±1,2 jt) adalah **Surah an-Nisa'**, bukan Ali 'Imran — jangan dipakai (sama seperti dossier sebelumnya).

**Keputusan yang diambil sesi ini (dicatat untuk koordinator):** blok AYAT 98-99 **dipisah lab** pada transisi "Selanjutnya, kecaman terhadap mereka dipertegas lagi..." (raw 373200; norm-offset 1761 dari 4.686 kar blok) — 3:98 = 1.761 kar, 3:99 = 2.925 kar; pemisahan ini berlabel eksplisit (§5.2.2) karena 3:99 tidak memiliki kutipan sendiri di dalam blok (kepala blok mengutip 3:98, 3:99, dan ekor 3:99 sekaligus — lihat §5.2.1). Blok AYAT 100-101 **tidak dapat dipisah** — komentar 3:100 dan 3:101 menyatu (kutipan kepala menggabungkan kedua ayat; uraian "Sungguh aneh! Bagaimana bisa kamu sampai menjadi kafir..." merangkai isi 3:101 ke dalam uraian 3:100 tanpa transisi); 3:100 dicatat sebagai bagian dari blok gabungan 4.760 kar (lihat §5.2.2). Kedua keputusan ini adalah pemotongan lab atas satu buku yang sama, **bukan tafsir lain**.

#### §5.2.1 — Ringkasan isi Mishbah per ayat (kata-kata sendiri)

**3:96 — Ka'bah, Bakkah, dan bantahan atas Bait al-Maqdis.** Mishbah membaca ayat ini sebagai lanjutan bantahan terhadap Yahudi yang mengecam umat Islam yang berkiblat ke Mekah, padahal Ibrahim terlibat dalam pembangunan kiblat itu; Yahudi menduga Bait al-Maqdis (kiblat mereka) lebih utama dari Ka'bah. Allah membantah dengan redaksi penegasan: rumah pertama untuk tempat beribadah ialah yang di Bakkah yang diberkahi — banyak dan mantap kebajikan duniawi dan ukhrawi yang diraih melaluinya — dan menjadi petunjuk bagi semua manusia, termasuk Bani Isra'il dan orang sebelum dan sesudah mereka. *Bait* = rumah tempat dan sarana beribadah, bukan bangunan tempat tinggal pertama. *Bakkah* ada yang memahami sebagai tempat tawaf (dari akar kata "ramai dan berkerumun" — sesuai dengan Mekah, khususnya Ka'bah, apalagi musim haji); ada pula yang memahami dari bahasa Kaldani (bahasa Ibrahim) bermakna "kota" (seperti Ba'la Bakka di Lebanon, "kota dewa Ba'al"); *Makkah* dari *makka al-fashil adh-dhar'* (anak unta mengisap semua air susu induknya — sangat lapar; di kota ini pada mulanya tidak ada sumber air sebelum Zamzam ditemukan). Mishbah mengutip Syekh Muhammad Thahir Ibn 'Asyir (at-Tahrir wa at-Tanwir): al-Qur'an memilih kata ini sebagai mukjizat tersendiri. *An-nās* ada yang memahami sebagai manusia keseluruhan, ada pula sebagai masyarakat Madinah (muslim, Nasrani, Yahudi) — semuanya mengakui Ibrahim membangun/meninggikan fondasi Ka'bah. Ka'bah dibangun kembali Ibrahim mendahului Bait al-Maqdis sekitar 9 abad (Ibrahim meninggikan fondasi sekitar 1900 SM; petugas Sulaiman membangun Bait al-Maqdis sekitar 1000 SM); masjid al-Aqsha pada mulanya masjid kecil yang dibangun Ibrahim, lalu punah, lalu dibangun kembali atas perintah Sulaiman. *Mubārak* dari akar kata bermakna mantap, bersinambung, tidak bergerak — *berkah* = kebajikan yang banyak dan mantap; *hudan lil-'ālamīn* mencakup kebajikan duniawi dan ukhrawi (sebagian ulama membatasi *mubārak* pada yang duniawi dan *hudan* pada yang ukhrawi). Bentuk jamak *'ālamīn* menunjukkan petunjuk itu bukan buat satu alam saja. Haji dikumandangkan Ibrahim sejak dahulu (QS 22:27); Syu'aib mengisyaratkan haji setiap tahun ("delapan haji" = delapan tahun, QS 28:27). Mishbah menutup dengan doa Ibrahim QS 14:37 (dikutip penuh). Derau OCR pada blok ini: "OS. Ibrahim (141: 37" (= QS 14:37 — diduga salah baca OCR, lihat §5.2.2), "Bani Isra'1l" (= Isra'il), "Kelompok V ayat 96/97" header halaman.

**3:97 — maqam Ibrahim, keamanan, dan kewajiban haji.** Mishbah merinci tanda-tanda yang nyata: maqam Ibrahim — antara lain bekas telapak kaki beliau (ketika membangun Ka'bah; bila dipahami sebagai tempat berdiri ketika membangun, banyak pelajaran darinya: Ibrahim ingin menyempurnakan amal dengan mengambil batu pijakan agar dapat berdiri lebih tinggi; Allah memantapkan batu itu sehingga telapak kaki beliau "tenggelam" ke dalamnya — bukti Allah menganugerahkan bantuan kepada yang tulus menyempurnakan amalnya); ada pula yang memahami maqam Ibrahim sebagai seluruh Masjid al-Haram. Barang siapa memasukinya menjadi aman — tidak boleh diganggu; keamanan itu dilukiskan QS 2:125 sebagai *amnan* (keamanan itu sendiri, bukan sekadar tempat memperoleh keamanan). Haji wajib bagi manusia seluruhnya (bukan hanya keturunan Ibrahim-Ismail), bagi yang mukallaf dan sanggup (fisik, bekal untuk diri dan keluarga yang ditinggal, jalan aman); yang melaksanakannya dengan tulus dan sempurna wajar mendapat surga; yang mampu tapi tidak melaksanakan berdosa — *wa man kafara*: kufur dalam al-Qur'an bermakna tiga: tidak percaya pada ajaran Islam (bila tidak mengakui kewajiban), durhaka (bila mengakui tapi enggan melaksanakan), tidak mensyukuri nikmat (bila mencari dalih menunda-nunda). Khilaf ulama: haji harus segera pada tahun terpenuhinya syarat (Abu Hanifah dan sejumlah ulama) vs boleh ditangguhkan (Syafi'i, Malik, mayoritas); haji diwajibkan tahun ke-3, ke-5, atau ke-9 Hijriah (khilaf), Nabi melaksanakan haji Wada' beberapa bulan sebelum wafat tahun 11 Hijriah (sebelumnya beliau dua kali berhaji di Mekah mengikuti ajaran Ibrahim, bukan atas perintah wajib yang tegas). Derau OCR pada blok ini: kepala rusak (±200 kar), "magam" (= maqam), "OS. al-Bagarah (2): 125" (= QS), "Kelompok V ayat 97/98-99" header halaman.

**3:98 — kecaman atas pengingkaran yang terus-menerus (dipisah lab dari blok AYAT 98-99).** Kepala blok mengutip 3:98, 3:99, dan ekor 3:99 sekaligus (kutipan gabungan tiga ayat). Mishbah membaca ayat ini sesudah dalil aqli maupun naqli yang jelas (berdasarkan nalar maupun kitab suci mereka) dan mereka tetap menolak ajakan Islam: Allah berpaling dari mereka dan memerintahkan Nabi menyampaikan dengan seruan jauh "Ya Ahl al-Kitab" (isyarat jauhnya mereka dari hadirat Ilahi) — baik Yahudi maupun Nasrani — mengapa kamu terus-menerus (dipahami dari fi'il mudhari'/present tense) mengingkari ayat-ayat Allah (antara lain al-Qur'an atau kehadiran Nabi Muhammad) padahal Allah Yang Maha Kuasa lagi Maha Mengetahui telah menghidangkan bukti kebenaran dan Maha menyaksikan apa yang kamu kerjakan, baik yang rahasia maupun yang nyata. Ada ulama yang membatasi makna ayat-ayat Allah di sini: makanan yang dihalalkan sebelum turunnya Taurat, atau soal kedudukan Ka'bah sebagai kiblat. Derau OCR pada blok ini: kepala rusak berat (±231 kar sebelum kutipan: "ta Z jezy Iin en ON aah a ates mat Tan JB KAA Oka ta IE Ing diy Bt OUT Dj AS AI MUSI Jalu Ja ce ee o ni soz z geese SEN a s oe f Lt 'ek lay stiges gaily x Lg gas cpl A A Jee a HAN! JA z F ng Ge Para A KAI DI WS fate ait"), "Wahai Abi al-Kitab" (= Ahl al-Kitab), "menghalang-balangi" (= menghalang-halangi), "al-Gur'an" (= al-Qur'an), "Ahl al-Kitdb" (= al-Kitab).

**3:99 — penegasan kecaman; pelanggaran tersembunyi vs terang-terangan (dipisah lab dari blok AYAT 98-99).** Mishbah membaca ayat ini sebagai penegasan kecaman: mengapa kamu — sesudah kamu sendiri kufur — masih terus-menerus menghalang-halangi dari jalan Allah yang lebar dan menghalangi orang-orang yang telah beriman agar percaya kepada yang disampaikan Nabi Muhammad; kamu menghendaki jalan lurus itu menjadi bengkok dengan kebohongan dan tipu daya, padahal kamu menyaksikan (mengetahui dengan pengetahuan yang demikian jelas seakan-akan dengan mata kepala) bahwa yang disampaikan Nabi Muhammad benar — atau mengetahui bahwa semua makanan halal bagi Bani Isra'il sebelum Isra'il mengharamkan sesuatu atas dirinya, atau bahwa kiblat yang benar adalah Ka'bah. Upaya menghalang-halangi dapat juga dipahami sebagai menghalangi umat Islam berhaji atau berkiblat ke Ka'bah (dengan menyatakan Bait al-Maqdis lebih utama). Mishbah membandingkan penutup kedua ayat: 3:98 ditutup "Allah Maha menyaksikan apa yang kamu kerjakan" karena pelanggarannya terang-terangan (soal kehalalan makanan dan pengalihan kiblat); 3:99 ditutup "Allah sekali-kali tidak lalai" karena pelanggarannya tersembunyi (kebohongan dan tipu daya). Panggilan "Ahl al-Kitab" memperlihatkan keburukan sifat mereka: mereka memiliki kitab suci dan persoalan kecaman ini tercantum di sana, tetapi mereka bersikeras menolaknya. Mishbah menutup dengan uraian tentang kata *qul*: banyak ayat dimulai dengan *qul* untuk menunjukkan ketelitian dan kesempurnaan penyampaian wahyu oleh Rasul — walau kata itu lumrah dihapus, beliau tetap menyampaikannya (ibarat orang yang disuruh "Beritahu si A bahwa saya akan hadir" tidak perlu mengulangi kata "beritahu" ketika menyampaikannya, tetapi Nabi tetap mencatat dan menyampaikannya). Derau OCR pada blok ini: "orang-oralg" (= orang-orang), "al-Our'in" (= al-Qur'an), "1h/ al-Kitab" (= Ahl al-Kitab), "(8) gul" (= *qul*).

**3:100 — bagian dari blok gabungan AYAT 100-101 (tidak dapat dipisah dari 3:101).** Kepala blok mengutip 3:100 dan 3:101 sekaligus. Mishbah membaca ayat ini sebagai peralihan firman kepada orang-orang yang beriman — tanpa perantara Nabi (tanpa kata *qul*/"katakan") — sesudah mengecam Ahl al-Kitab. Panggilan jauh "wahai" dipakai karena keimanan mereka belum mencapai tingkat yang mantap, sehingga mereka belum dinamai orang-orang mukmin (beda orang beriman vs mukmin seperti beda "yang menyanyi" vs "penyanyi", atau "yang menulis" vs "penulis" — yang satu perbuatan sekali, yang lain profesi yang membudaya). Seandainya kamu mengikuti sebagian dari orang-orang yang diberi al-Kitab — seperti Syas Ibn Qais yang nyaris mengobarkan kembali perang antara Aus dan Khazraj — niscaya mereka akan mengembalikan kamu menjadi orang kafir yang mantap kekufurannya sesudah kamu beriman. "Sungguh aneh! Bagaimana bisa kamu sampai menjadi kafir, dalam satu waktu dan situasi apa pun, padahal dibacakan kepada kamu secara bersinambung ayat-ayat Allah yang selalu segar dengan petunjuk-Nya, dan Rasul-Nya pun yang selalu memberikan bimbingan kepada kamu — atau kini sunnahnya berada di tengah-tengah kamu?" Barang siapa bersungguh-sungguh berpegang teguh (mengaitkan segala persoalan kepada agama Allah) maka dia telah diberi petunjuk kepada jalan lebar yang lurus (kemantapan iman yang tidak ada lagi kesesatan sesudahnya; baca kembali arti *shirath al-mustaqim* pada tafsir al-Fatihah). Penutup ayat ini memberi isyarat bahwa suatu ketika Rasul akan meninggalkan mereka — namun kesesatan tidak akan menyentuh mereka selama mereka berpegang teguh dengan kitab suci al-Qur'an dan tuntunan agama yang telah dijelaskan Rasul. Bagian akhir blok meriwayatkan peristiwa Syas Ibn Qais (Yahudi yang melihat keakraban Aus-Khazraj — padahal bertahun-tahun, dalam satu riwayat 120 tahun berturut-turut sebelum Islam mereka saling bertempur — lalu memerintahkan seorang pemuda Yahudi menyinggung perang Bu'ats yang dimenangkan Aus, sehingga terjadi pertengkaran dan ajakan mengangkat senjata; Rasul datang menasihati: "Apakah ajakan Jahiliah yang kalian kumandangkan sedang aku berada di tengah kalian. Bukankah Allah telah mengangkat derajat kamu semua dengan agama Islam...?"; mereka sadar, menangis dan saling berpelukan — "Sungguh, hari itu adalah seburuk-buruk sekaligus sebaik-baik hari yang dialami oleh kedua kelompok itu. Demikian tulis sementara sejarawan. **Ayat di atas menurut sahabat Nabi saw, Zaid Ibn Aslam turun berkenaan dengan peristiwa itu**"). Kata *farīq* menunjukkan tidak semua Ahl al-Kitab melakukan atau merestui peristiwa itu, dan menunjukkan sifat kelompok itu yang selalu ingin memecah-belah (dari akar kata *f-r-q* yang antara lain bermakna memisah dan memecah-belah). Derau OCR pada blok ini: kepala rusak (±250 kar), "lawan-lawah" (= lawan-lawannya), "kemanan" (= keimanan), "berpegung" (= berpegang), "pertengkafan" (= pertengkaran), "Kelompok V ayat 100-101/102" header halaman.

#### §5.2.2 — Asal dan keadaan blok Mishbah

| Ayat | Berkas | Keadaan | Panjang (norm) |
|---|---|---|---|
| 3:96 | `mishbah2.txt` blok AYAT 96 | penuh; kepala rusak ±100 kar (derau "2 Np ba Ai lon ae a > .. 2 KO ti dang En Ra yng A") | 7.631 kar |
| 3:97 | `mishbah2.txt` blok AYAT 97 | penuh; kepala rusak ±200 kar | 7.539 kar |
| 3:98 | `mishbah2.txt` blok AYAT 98-99 | **dipisah lab** (transisi "Selanjutnya, kecaman..." raw 373200); kepala rusak berat ±231 kar; kepala blok mengutip 3:98 + 3:99 + ekor 3:99 | 1.761 kar |
| 3:99 | `mishbah2.txt` blok AYAT 98-99 | **dipisah lab** (dari transisi yang sama); tanpa kutipan sendiri | 2.925 kar |
| 3:100 | `mishbah2.txt` blok AYAT 100-101 | **gabungan 100-101, tidak dapat dipisah** (kutipan kepala + uraian merangkai 3:100/3:101); kepala rusak ±250 kar | 4.760 kar (blok penuh) |

Folio: AYAT 96 baris 7926 ≈ folio 142,71; AYAT 97 baris 8100 ≈ 145,94; AYAT 98-99 baris 8249 ≈ 148,71; AYAT 100-101 baris 8350 ≈ 150,58 — menurut kalibrasi lama (inferensi — DRAF; D8 TAHAN DRAF — kalibrasi folio Mishbah perlu ditinjau ulang, lihat §9.2 butir 12). Nomor halaman tercetak pdftotext (157 untuk 3:96, lihat dossier 3:91–95 §5.2.2) mengisyaratkan kalibrasi itu mungkin rendah ±8–10 — konsisten dengan temuan sebelumnya. Derau rujukan: "OS. Ibrahim (141: 37" pada blok AYAT 96 **diduga salah baca OCR dari 14:37** (kutipan yang dimaksud jelas QS 14:37 — dikutip penuh; preseden D-2769/D-3534) — perlu verifikasi cetak.

### §5.3 — Kemenag Tahlili (surahquran + equran) — 5/5

**Surahquran (Tafsir Al-tahlili):** 3:96 = 3.157 kar; 3:97 = 1.045 kar; 3:98 = 281 kar; 3:99 = 382 kar; 3:100 = 241 kar — **total 5.106 kar**. **Equran (teks mentah):** 3:96 = 2.863 kar; 3:97 = 1.043 kar; 3:98 = 281 kar; 3:99 = 382 kar; 3:100 = 241 kar — **total 4.810 kar**.

**Pola equran menghilangkan matn Arab — satu kali rentang ini:**

- **3:96:** surahquran memuat matn Arab QS 14:37 (235 huruf Arab; blok kutipan 256 kar termasuk spasi, ditambah kata "Ibrahim" 9 kar sebagai penanda surah) — **equran menghilangkan seluruh blok itu** (selisih total 294 kar; sisanya artefak: "Ka'bah" di equran vs "Ka’bah" di surahquran, dan pemenggalan baris).
- **3:97:** selisih 2 kar — artefak saja ("Kabah" di equran vs "Ka’bah" di surahquran; "maqam Ibrahim" vs "maqām Ibrāhīm"; jeda paragraf ganda di equran). Tidak ada matn Arab yang hilang (Arab 0 di kedua versi).
- **3:98:** norm-equal.
- **3:99:** norm-equal.
- **3:100:** norm-equal.

Total matn Arab yang hilang di equran rentang ini: **235 huruf Arab** (3:96 saja). Pola ini sudah tercatat pada rentang-rentang sebelumnya (equran menghilangkan matn Arab) — **tahlili yang dikutip di dossier ini adalah versi surahquran** (lengkap dengan matn Arab), bukan equran.

#### Ringkasan isi tahlili per ayat (kata-kata sendiri)

**3:96 — jawaban atas tuduhan Yahudi soal kiblat.** Tahlili membaca ayat ini sebagai jawaban terhadap orang Yahudi tentang pemindahan kiblat dari Baitulmakdis ke Ka'bah: Yahudi mengatakan berkiblat ke Baitulmakdis telah dibenarkan para nabi, bahkan Ibrahim sendiri berkiblat ke sana — dibantah dengan ayat 96–97: rumah pertama untuk ibadah manusia dalam salat dan doa ialah Ka'bah di Mekah, didirikan Ibrahim dan Ismail; Mekah dengan Ka'bahnya pusat rohani pertama bagi manusia; Masjidilaqsa di Baitulmakdis baru dibangun beberapa ratus tahun kemudian oleh Sulaiman bin Daud. Karena Ibrahim yang membangun Baitullah, jelas Muhammad mengikuti agama dan kiblat Ibrahim. Ibrahim sesudah mendirikan Ka'bah berdoa agar tempat di sekitarnya diberkahi (QS 14:37 dikutip). Tahlili mencatat para sejarawan agama-agama monotheisme-ibrahimik mempertanyakan rumah ibadah mana yang paling tua — Haikal Sulaiman atau Baitullah; ayat ini menyatakan Baitullah di Bakkah yang mula-mula. Nama kuno Mekah, Bakkah, disinggung dalam Kitab Zabur (Mazmur 84:5–6, "valley of Baca" — dikutip dalam bahasa Inggris dan terjemahannya); Marting Lings (1986, *Muhammad, His Life Based on the Earliest Sources*) menyatakan Baca dalam Zabur itu tidak lain Bakkah QS 3:96. Tarikh Daud sekitar 900 SM (2.900 tahun yang lalu) — Baka telah ada lebih dari 2.900 tahun; Kuil Sulaiman didirikan putra Daud, Sulaiman — jelas Baitullah di Baka lebih tua daripada Kuil Sulaiman di Jerusalem.

**3:97 — maqam Ibrahim, keamanan, dan haji.** Tahlili membaca maqam Ibrahim sebagai bukti Ibrahim yang mendirikan kembali Ka'bah — batu tempat berdiri Ibrahim ketika mendirikan Ka'bah bersama Ismail; bekas telapak kakinya tetap ada dan dapat disaksikan sampai sekarang. Barang siapa masuk ke tanah Mekah (daerah haram) terjamin keamanan dirinya — tidak hanya manusia, binatangnya tidak boleh diganggu dan pohonnya tidak boleh ditebang. Ibrahim sesudah mendirikan Ka'bah disuruh menyeru seluruh umat manusia berziarah ke Baitullah untuk haji — rukun Islam kelima; setiap Muslim yang mampu wajib haji sekali seumur hidup; yang mengingkari kewajiban haji termasuk golongan orang kafir.

**3:98 — celaan atas Ahli Kitab yang memecah belah.** Tahlili membaca ayat ini sebagai celaan atas Ahli Kitab yang tetap tidak membenarkan kenabian Muhammad padahal bukti-bukti kenabian sudah cukup banyak dan jelas; dengan keingkaran dan kekafiran itu mereka selalu berusaha memecah belah kaum Muslimin dan melemahkan posisi mereka.

**3:99 — dengki yang tersembunyi.** Tahlili membaca ayat ini sebagai celaan atas Ahli Kitab yang menginginkan agama Allah menyimpang dari tujuan yang benar — dengan mengubah sifat-sifat Muhammad dan membuat-buat dusta kepada Allah — padahal mereka menanti-nantikan kenabian Muhammad di dalam hati kecil mereka sendiri. Allah mengutuk sifat dengki yang tersembunyi dalam dada para pemimpin Ahli Kitab; Allah sekali-kali tidak akan lengah tentang kepalsuan mereka.

**3:100 — larangan mengikuti segolongan Ahli Kitab.** Tahlili membaca ayat ini sebagai larangan bagi orang beriman mengikuti segolongan Ahli Kitab karena mereka selalu mengadakan tipu muslihat terhadap kaum Muslimin; bila kaum Muslimin mengikuti orang Yahudi, niscaya mereka akan terjerumus kembali ke dalam permusuhan dan kekafiran.

### §5.4 — Kemenag ringkas vs Wajiz — verbatim 5/5; F-334: 0/5 mentah

**Ringkas (qurano):** 3:96 = 578 kar; 3:97 = 947 kar; 3:98 = 519 kar; 3:99 = 552 kar; 3:100 = 390 kar — **total 2.986 kar**. **Wajiz (surahquran):** 3:96 = 581 kar; 3:97 = 948 kar; 3:98 = 519 kar; 3:99 = 554 kar; 3:100 = 389 kar — **total 2.991 kar**. **Ringkas = Wajiz verbatim 5/5** — selisih per ayat hanya artefak spasi/kutip (3:96: 3 spasi; 3:97: 9 spasi; 3:98: gaya kutip `"` vs `“/’/”`; 3:99: gaya kutip + 2 spasi; 3:100: 1 spasi), didiff per ayat (F5: F-334 DITERIMA sebagai temuan lab).

**Pola ringkas–Mishbah (F-334): 0/5 mentah** — tidak ada 8-gram ringkas yang cocok dengan Mishbah pada rentang ini (3:100 nol atas blok gabungan 100-101 yang mengandung juga komentar 3:101 — bukan nol trivial, melainkan nol substantif: ringkas memang Wajiz, bukan Mishbah). **Tidak perlu adjudikasi.**

#### Ringkasan isi Wajiz per ayat (kata-kata sendiri)

**3:96 — kedudukan Masjidilharam dan Kakbah.** Wajiz membaca ayat ini sebagai penjelasan kedudukan Masjidilharam dan Kakbah yang Ibrahim terlibat dalam pembangunannya: rumah tempat ibadah pertama untuk manusia, Baitullah yang di Bakkah (Mekah) yang diberkahi dengan banyak kebajikan duniawi maupun ukhrawi secara berkesinambungan dan tiada terputus, dan menjadi petunjuk — kiblat dan pusat kegiatan beribadah kepada Allah serta harapan untuk mengunjunginya bagi seluruh alam di masa lampau, sekarang, maupun yang akan datang (rujuk QS 14:37).

**3:97 — tanda-tanda, keamanan, dan syarat haji.** Wajiz membaca ayat ini sebagai penjelasan tanda-tanda yang jelas tentang keutamaan dan kemuliaan Masjidilharam: maqam Ibrahim (bekas telapak kaki Ibrahim ketika membangun Kakbah), Hajar Aswad, Hijir Ismail, dan yang lainnya (rujuk QS 2:125). Barang siapa memasukinya menjadi aman dari gangguan-gangguan. Haji wajib bagi orang Islam yang sudah akil balig dan mampu (perjalanan, bekal cukup untuk diri dan keluarga yang ditinggalkan, kemampuan fisik, sarana pengangkutan, aman dalam perjalanan). Barang siapa mengingkari kewajiban haji, dia kafir karena tidak percaya pada ajaran Islam. Allah Mahakaya — tidak memerlukan sesuatu apa pun dari seluruh alam, baik yang taat maupun yang durhaka dan kafir.

**3:98 — ingkar sesudah dalil jelas.** Wajiz membaca ayat ini sebagai perintah kepada Nabi sesudah jelas dalil dan penjelasan atas kebohongan Ahli Kitab tetapi mereka tetap ingkar: "Wahai Ahli Kitab! Mengapa kamu mengingkari ayat-ayat Allah, mendustakan Al-Qur'an dan mengingkari kerasulanku, padahal Allah Maha Menyaksikan apa yang kamu kerjakan?" Tidak ada kedustaan dan perbuatan mereka yang samar bagi Allah walau mereka berusaha menyembunyikannya; Dia akan membalas keburukan perbuatan mereka kelak di hari kiamat.

**3:99 — menghalang-halangi sesudah kufur.** Wajiz membaca ayat ini sebagai teguran: sesudah kamu kufur, mengapa kamu terus menghalang-halangi dan berusaha memalingkan orang-orang yang beriman dari jalan Allah, menghendaki jalan yang lurus menjadi bengkok, padahal kamu menyaksikan (mengetahui) bahwa apa yang disampaikan Nabi Muhammad adalah benar? Allah tidak lengah terhadap apa yang kamu kerjakan — terang-terangan maupun sembunyi-sembunyi, di masa lampau, sekarang, maupun yang akan datang. Sesungguhnya kalian telah sesat dan menyesatkan.

**3:100 — peringatan kepada orang beriman.** Wajiz membaca ayat ini sebagai peringatan sesudah ayat sebelumnya mengecam Ahli Kitab: wahai orang-orang yang beriman, jika kamu mengikuti sebagian dari orang yang diberi Kitab (Yahudi dan Nasrani), niscaya mereka akan mengembalikan dan memalingkan kamu dari agamamu agar kembali menjadi orang kafir yang kukuh kekafurannya sesudah kamu beriman kepada Nabi Muhammad.

### §5.5 — Jalalayn dan Mokhtasar — 5/5

**Jalalayn (surahquran):** 3:96 = 759 kar; 3:97 = 1.092 kar; 3:98 = 173 kar; 3:99 = 1.001 kar; 3:100 = 170 kar — **total 3.195 kar**. **Mokhtasar (surahquran):** 3:96 = 302 kar; 3:97 = 648 kar; 3:98 = 388 kar; 3:99 = 633 kar; 3:100 = 408 kar — **total 2.379 kar**. Terjemahan Shihab (surahquran): 1.794/517/427/297/324 (total 3.359 kar). Terjemahan Muntakhab (surahquran): 1.795/518/428/301/326 (total 3.368 kar) — lihat D-1472 di §5.6.

#### Ringkasan isi Jalalayn per ayat (kata-kata sendiri)

**3:96 — rumah pertama di Bakkah.** Jalalayn membaca ayat ini secara harfiah: rumah yang mula-mula dibangun untuk tempat ibadah bagi manusia ialah yang di Bakkah — *ba* sebagai nama lain Makkah (dinamakan demikian karena Kakbah mematahkan leher orang-orang durhaka lagi aniaya). Baitullah ini dibina oleh malaikat sebelum diciptakannya Adam; sesudah itu baru dibangun Masjidilaqsa, jarak keduanya 40 tahun (kedua hadis sahih). Hadis lain: Kakbahlah yang mula-mula muncul di permukaan air ketika langit dan bumi diciptakan sebagai buih yang putih, lalu tanah dihamparkan dari bawahnya. Baitullah diberi berkah dan menjadi petunjuk bagi seluruh alam karena ia kiblat mereka.

**3:97 — maqam, keamanan, haji, dan kekayaan Allah.** Jalalayn membaca ayat ini secara harfiah: di dalamnya tanda-tanda yang nyata — maqam Ibrahim (batu tempat berpijak Ibrahim sewaktu mendirikan Baitullah; kedua telapak kakinya meninggalkan bekas sampai sekarang, tetap sepanjang zaman walau pemerintahan silih berganti); dilipatgandakannya pahala kebaikan bagi yang salat di dalamnya; burung tidak dapat terbang di atas Kakbah; barang siapa memasukinya menjadi aman (bebas dari ancaman pembunuhan, penganiayaan, dan lain-lain). Haji menjadi kewajiban manusia terhadap Allah — ada yang membaca *hajja* dengan makna menyengaja; sebagai badal dari "manusia" ialah orang-orang yang sanggup mengadakan perjalanan (ditafsirkan Nabi dengan perbekalan dan kendaraan, riwayat Hakim dan lain-lain). Barang siapa kafir (terhadap Allah atau terhadap kewajiban haji), Allah Maha Kaya terhadap seluruh alam — tidak memerlukan manusia, jin dan malaikat serta amal ibadah mereka.

**3:98 — ingkar padahal Allah menyaksikan.** Jalalayn membaca ayat ini secara harfiah: "Hai Ahli Kitab! Kenapa kamu ingkar akan ayat-ayat Allah" — yakni Al-Qur'an — "padahal Allah menyaksikan apa yang kamu kerjakan" — hingga akan memberinya balasan.

**3:99 — menghalang-halangi dan ayat berikut (sabab 3:100).** Jalalayn membaca ayat ini secara harfiah: "Hai Ahli Kitab! Kenapa kamu menghalang-halangi dari jalan Allah" — dari agama-Nya — "orang-orang yang beriman" — melalui pendustaan terhadap Nabi Muhammad dan menyembunyikan sifat-sifatnya — "kamu mengharap" (menghendaki agama itu) "menjadi bengkok" — *'iwaja* sebenarnya kata benda tetapi berarti kata sifat: bengkok atau menyimpang dari kebenaran — "padahal kamu menyaksikan" (mengetahui bahwa agama yang lurus lagi diridai seperti tercantum dalam kitab sucimu ialah agama Islam). "Dan Allah sekali-kali tidak lalai dari apa yang kamu kerjakan" — berupa kekafiran dan pendustaan; Dia sengaja menangguhkan kamu sampai saatmu menerima ganjaran dan balasan-Nya. **Ekor Jalalayn 3:99 memuat sabab 3:100** (lihat §5.8): "Ayat berikut diturunkan tatkala beberapa orang Yahudi lewat pada sebagian orang-orang Aus dan Khazraj. Mereka berang melihat kerukunan mereka lalu mereka bangkit-bangkitkan fitnah yang terjadi di antara mereka di masa jahiliah sehingga mereka pun bersengketa bahkan hampir bunuh-bunuhan."

**3:100 — kutipan harfiah saja.** Jalalayn 3:100 hanya mengutip ayat secara harfiah (170 kar, tanpa uraian tambahan): "Hai orang-orang beriman! Jika kamu mengikuti sebagian dari orang-orang yang diberi Alkitab niscaya mereka akan mengembalikan kamu menjadi kafir setelah kamu beriman."

#### Ringkasan isi Mokhtasar per ayat (kata-kata sendiri)

**3:96 — rumah pertama untuk seluruh manusia.** Mokhtasar membaca ayat ini sebagai penegasan bahwa rumah pertama yang dibangun di muka bumi untuk seluruh umat manusia sebagai tempat beribadah kepada Allah ialah Baitullah (Kakbah) di Makkah — rumah yang diberkahi, banyak manfaat agama dan duniawi, mengandung petunjuk bagi segenap alam semesta.

**3:97 — tanda-tanda, keamanan, dan haji.** Mokhtasar membaca ayat ini sebagai penjelasan tanda-tanda yang jelas mengenai kemuliaan Kakbah — seperti manasik dan *masyā'ir*; salah satunya batu tempat berdiri Ibrahim ketika hendak meninggikan dinding Kakbah; siapa yang memasukinya akan merasa aman tanpa gangguan apa pun; manusia berkewajiban berkunjung ke Baitullah untuk haji karena Allah, bagi yang memiliki kemampuan; siapa yang mengingkari kewajiban haji, Allah Mahakaya — tidak butuh terhadap orang kafir itu dan segenap alam semesta.

**3:98 — bukti Taurat dan Injil.** Mokhtasar membaca ayat ini sebagai pertanyaan kepada Ahli Kitab (Yahudi dan Nasrani): mengapa kalian mengingkari bukti-bukti kebenaran Nabi — salah satunya bukti-bukti yang dikemukakan kitab Taurat dan Injil? Allah senantiasa mengawasi dan menyaksikan amal perbuatan kalian, dan akan memberi balasan yang setimpal.

**3:99 — menghalang-halangi dari agama Allah.** Mokhtasar membaca ayat ini sebagai pertanyaan kepada Ahli Kitab: mengapa kalian menghalang-halangi orang-orang yang telah beriman kepada Allah dari agama-Nya, karena kalian menginginkan agama Allah menyimpang dari kebenaran menuju kebatilan dan para penganutnya tersesat dari jalan yang benar, sedangkan kalian menyaksikan bahwa agama (Islam) ini adalah kebenaran yang membenarkan apa yang tertera dalam kitab-kitab suci kalian? Allah tidak akan lalai terhadap perbuatan kalian yang ingkar dan menghalang-halangi jalan-Nya; Dia akan memberikan balasan yang setimpal.

**3:100 — dengki yang tersembunyi.** Mokhtasar membaca ayat ini sebagai peringatan: wahai orang-orang yang beriman kepada Allah dan mengikuti Rasul-Nya, jika kalian mematuhi sekelompok Ahli Kitab (Yahudi dan Nasrani) terkait apa yang mereka ucapkan dan menerima pendapat mereka, niscaya mereka akan mengembalikan kalian kepada kekafiran setelah beriman — hal itu karena mereka menyembunyikan kedengkian dan kesesatan dari jalan yang benar.

### §5.6 — D-1472 (Terjemahan Shihab vs Muntakhab) — 134/134 strong (normalizer diperluas 2026-12-01)

**D-1472 kini 134/134 strong (129+5)** — DIPUTUSKAN koordinator 2026-12-01: strong-normalizer diperluas untuk mengupas "?" dan ’/' di ujung (berulang bersama ".", '"', spasi); 3:98 dan 3:99 yang semula verbatim modulo artefak tepi kini strong. Lima ayat rentang ini strong verbatim (3:96: 1.794 vs 1.795 kar; 3:97: 517 vs 518; 3:100: 324 vs 326; 3:98 dan 3:99: selisih hanya artefak tepi, didiff karakter-per-karakter, lihat di bawah). **Tidak ada selisih isi.** Riwayat: sebelum perluasan, hitungan adalah 132/134 strong.

- **3:98** (Shihab 427 kar vs Muntakhab 428 kar): hanya 2 perbedaan — (a) gaya kutip `’` (Shihab) vs `'` (Muntakhab) di posisi 181 (artefak yang sudah dinormalisasi oleh strong-normalizer); (b) **"?" di ujung Muntakhab saja** ("...akan memberikan balasannya?" vs "...akan memberikan balasannya") — **artefak tepi BARU** (tanda tanya di ujung; pola selisih baru pertama sejak D-1472 dicatat — strong-normalizer tidak mengupas "?").
- **3:99** (Shihab 297 kar vs Muntakhab 301 kar): hanya 1 perbedaan — **`. '"` di ujung Muntakhab saja** ("...pasti akan memberikan balasannya. '" vs "...pasti akan memberikan balasannya") — keluarga artefak tepi yang sudah dikenal (titik + kutip), tetapi strong-normalizer tidak mengupasnya karena karakter terakhir adalah `’` (hasil penggantian `'` → `’`), sehingga `strip('."')` tidak bekerja. (Perincian diff ada di `analisis-tafsir-3-96-100.txt` dan dihitung ulang sesi ini.)

**Diputuskan koordinator 2026-12-01 (§9.2 butir 7):** strong-normalizer D-1472 DIPERLUAS — kupas "?" dan `’`/`'` di ujung (berulang bersama ".", `"`, spasi). Hitungan menjadi **134/134 strong**. Aturan ini berlaku untuk rentang selanjutnya; riwayat 132/134 strong sebelum perluasan dicatat di sini sebagai sejarah metode.

### §5.7 — E8: ujaran malaikat 3:47 — TETAP TERBUKA s.d. 3:100

**"malaikat"/"Malaikat" = 3 di rentang ini; "Jibril" = 0** — Hamka 3:96 ×1 ("Ka'bah telah dibuat dasarnya oleh Malaikat sebelum lagi Adam dijadikan" — kapital M); Jalalayn 3:96 ×1 ("Baitullah ini dibina oleh malaikat sebelum diciptakannya Adam"); Jalalayn 3:97 ×1 ("tidak memerlukan manusia, jin dan malaikat serta amal ibadah mereka"). **Ketiganya sebutan, bukan ujaran malaikat — dan bukan penutup ujaran 3:47.** Mishbah 3:96–100, tahlili 3:96–100, Mokhtasar 3:96–100: 0. **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi di 3:47–3:100 (TERBUKA).** Tim tafsir yang memutus status ujaran 3:47.

**Catatan metode (temuan sesi ini):** hitungan E8 pada dossier-dossier sebelumnya memakai pencarian case-sensitive huruf kecil (`malaikat`) — sebutan "Malaikat" kapital (Hamka 3:96) luput dari hitungan itu. Disarankan pemeriksaan E8 selanjutnya memakai pencarian case-insensitive. Kesimpulan (tidak ada penutup) tidak berubah karena ketiga sebutan rentang ini adalah sebutan, bukan ujaran.

### §5.8 — Asbab an-nuzul — TIGA klaim baru, MASUK DRAF

**Tiga klaim asbab — MASUK DRAF** (perlu verifikasi dari sumber asbab primer; standar-korpus.md §11 C — semua asbab TAHAN DRAF sampai verifikasi primer):

- **3:96–97 — perdebatan Yahudi vs Muslimin soal Ka'bah vs Baitul-Maqdis.** "Beberapa orang Yahudi berkata: Baitul-Maqdis lebih agung daripada Ka'bah, karena Baitul-Maqdislah tempat berpindah Nabi-nabi, dan karena dia terletak di bumi yang suci. Mendengar itu menjawablah beberapa orang Muslimin: Bahkan Ka'bahlah yang lebih agung. Pertengkaran ini terdengar oleh Rasulullah s.a.w. Lalu turunlah ayat yang tengah kita tafsirkan ini" — **Hamka 3:97** (riwayat Ibn al-Mundzir dan al-Azraqi dari Ibnu Juraij). Latar: tahlili 3:96 (jawaban atas tuduhan Yahudi soal pemindahan kiblat — konteks, bukan riwayat turun tersendiri) dan Jalalayn ekor 3:95 (dossier 3:91–95 §5.8: sabab 3:96 soal kiblat — penunjuk dari rentang sebelumnya). Ayat yang dimaksud Hamka adalah 3:96–97 sebagai satu rangkaian bantahan kiblat.
- **3:99 — Syaas bin Qais membangkitkan perang Bu'ats antara Aus-Khazraj.** "Menurut satu riwayat yang dibawakan oleh Al-Fariyabi dan Ibnu Abi Hatim dari Ibnu Abbas, sebab timbulnya ayat ini, ialah kekacauan yang ditimbulkan oleh orang-orang Yahudi di Madinah di antara orang-orang yang telah beriman" — **Hamka 3:99**; "Dijelaskan pula oleh riwayat Ibnu Ishak dan Abu Syaikh, bahwa orang Yahudi dengki dan benci melihat... dua suku, Aus dan Khazraj, sejak menerima ajaran Nabi Muhammad s.a.w. telah hidup sangat damai... Maka ada seorang Yahudi tua... namanya Syaas bin Qais" — **Hamka 3:99**; "Berkata Ibnu Jarir dalam tafsirnya: 'Maka turunlah ayat ini... sebagai teguran kepada si Syaas bin Qais pengacau itu'" — **Hamka 3:99 (Ibnu Jarir)**.
- **3:100 — peristiwa yang sama, dari sisi kaum beriman (tiga sumber sepakat pada peristiwa yang sama).** "Dan terhadap kepada Aus bin Qaizhij dan Jabbar bin Shakhr, kedua pemuka Aus dan Khazraj yang telah gelap mata itu beserta kaum mereka masing-masing turun pulalah ayat berikutnya" — **Hamka 3:99 ekor**; "Ayat berikut diturunkan tatkala beberapa orang Yahudi lewat pada sebagian orang-orang Aus dan Khazraj. Mereka berang melihat kerukunan mereka lalu mereka bangkit-bangkitkan fitnah yang terjadi di antara mereka di masa jahiliah sehingga mereka pun bersengketa bahkan hampir bunuh-bunuhan" — **Jalalayn ekor 3:99**; "Ayat di atas menurut sahabat Nabi saw, Zaid Ibn Aslam turun berkenaan dengan peristiwa itu" — **Mishbah blok 100-101** (teks Mishbah menyebut "sahabat Nabi saw, Zaid Ibn Aslam" — dicatat apa adanya; Zaid ibn Aslam umumnya dihitung tabi'in, bukan sahabat — perlu cek, lihat §9.2 butir 5). Ketiga sumber sepakat pada inti peristiwa (Yahudi membangkitkan permusuhan jahiliyah Aus-Khazraj) tetapi verifikasi primer belum ada — **ketiganya tetap DRAF**.

## §6 — Waqf (Tanzil) dan kumulatif

**Waqf rentang ini (Tanzil, tanda mandiri maupun menempel — dihitung programatis atas berkas Tanzil):** ۖ×1 (3:97 sesudah kata QAC #5), ۗ×2 (3:97 sesudah kata QAC #9; 3:99 sesudah kata QAC #14), ۚ×1 (3:97 sesudah kata QAC #18) — **total 4 tanda**. 3:96, 3:98, dan 3:100 tanpa tanda waqf maupun ۞.

**Waqf kumulatif awal mushaf s.d. 3:100 = 585** (ۖ193/ۗ152/ۚ202/ۙ6/ۘ4/ۛ4/۞24; delta rentang ini: ۖ+1, ۗ+2, ۚ+1 — dihitung ulang sesi ini dari berkas Tanzil). **Surah 3 saja s.d. 3:100 = 95** (ۖ32/ۗ35/ۚ23/ۙ0/ۘ0/ۛ0/۞5). Waqf Bimas **tetap 647** (tidak terbaca — Bimas gagal; bukan hitungan baru).

## §7 — DRAF

### §7.1 — Teks dan terjemahan (D-3566–D-3588)

- **D-3566** (teks, 3:96) — *bibakkata* 3:96:7: Bakkah vs Makkah — apakah Bakkah nama lain Makkah ataukah nama khusus untuk tempat tawaf? Hamka, Mishbah, Jalalayn sepakat Bakkah = nama lain Makkah (Hamka: Ba dan Mim berdekatan makhraj; Mishbah: "ramai dan berkerumun" atau bahasa Kaldani "kota"; Jalalayn: "Kakbah mematahkan leher orang-orang durhaka"). Tahlili menambah sumber Mazmur 84:5–6 (Baka). DRAF — pertanyaan leksikal, bukan sengketa akar (nama diri tanpa akar; akar tidak berlaku).
- **D-3567** (teks, 3:96) — *mubārak* 3:96:8: akar baru b-r-k (lihat §4.7) — TERVALIDASI sebagai akar baru, tetapi makna *mubārak* sebagai "mantap dan berkesinambungan" (Mishbah: dari akar bermakna mantap, tidak bergerak) vs "diberkahi" umum — DRAF terjemahan.
- **D-3568** (teks, 3:96) — tatweel pada 3:98:6 `bi-ʾāyāti` di Tanzil (1 dari 25 syaddah rentang ini — tatweel ke-? di Surah 3): apakah tatweel ini dalam Tanzil, QC, dan AQC (QC memakai 2 tatweel pada kata yang sama, AQC memasukkan U+06ED)? Dicatat DRAF sebagai temuan teks (lihat §3.7, D-3497, D-3498).
- **D-3569** (teks, 3:96) — U+06ED pada AQC ×7 (3:96:8, 3:96:9; 3:97:3, 3:97:9, 3:97:18; 3:99:12; 3:100:6 — semuanya sesudah fathatan/dammatan): apakah ini pola tanda baca AQC yang sistematis sesudah tanwin? DRAF (lihat §3.7, D-3497).
- **D-3570** (teks, 3:96) — U+06E2 tambahan pada AQC 3:96:3 `baytin` sesudah kasratan (pola baru yang sama seperti D-3498 pada 3:92:11) — apakah AQC menambahkan tanda U+06E2 sesudah kasratan secara sistematis? DRAF (lihat §3.7).
- **D-3571** (teks, 3:97) — U+06E2 pada Tanzil 3:97:2 `āyātun` (kumulatif Surah 3: 18→19): apakah tanda ini dalam Tanzil, QC, dan AQC? DRAF (lihat §3.7, D-3497).
- **D-3572** (teks, 3:97) — U+06E5 pada Tanzil 3:97:7 `dakhalahū` (kumulatif Surah 3: 15→16): apakah tanda ini dalam Tanzil, QC, dan AQC? DRAF (lihat §3.7).
- **D-3573** (teks, 3:97) — *maqāmu ibrāhīm* 3:97:4: apakah maqam Ibrahim itu batu tempat berpijak Ibrahim ketika membangun Ka'bah (Mishbah, Jalalayn, tahlili) ataukah seluruh Masjid al-Haram (sebagian ahli tafsir menurut Hamka 3:97)? DRAF — pertanyaan tafsir, bukan teks.
- **D-3574** (teks, 3:98) — *yāahla* 3:98:2: Bayna.co memecah kata ini menjadi dua tombol *yā* + *ahla* (lihat §4.10) — apakah pemecahan Bayna itu benar (dua kata) ataukah QAC benar (satu token)? DRAF — pertanyaan tokenisasi.
- **D-3575** (teks, 3:99) — *yāahla* 3:99:2: sama seperti D-3574 (Bayna memecah menjadi dua tombol) — DRAF.
- **D-3576** (teks, 3:100) — *yāayyuhā* 3:100:1: Bayna.co memecah kata ini menjadi dua tombol *yā* + *ayyuhā* (pola baru; lihat §4.10) dan memberi `data-r='أيي'` pada *ayyuhā* — apakah `data-r` itu benar (akar ʾ-y-y) ataukah QAC benar (tanpa akar)? DRAF — pertanyaan tokenisasi dan akar.
- **D-3577** (terjemahan, 3:96) — Kemenag 2019 3:96–100 **tidak terbaca** (Bimas gagal ke-20; lihat §3.6) — terjemahan Kemenag 2019 rentang ini **tidak ada di dossier ini** (lubang ke-20). DRAF — bukan karena isi, melainkan karena sumber tidak terbaca.
- **D-3578** (terjemahan, 3:96) — Saheeh International 3:97 memiliki 1 `<sup>` (foot_note=196067, di ujung ayat) — apakah footnote itu dalam Saheeh International cetak? DRAF (lihat §3.5).
- **D-3579** (terjemahan, 3:96) — R33 memiliki 1 `<sup>` (135084) pada 3:96 — apakah footnote itu dalam R33 cetak? DRAF (lihat §3.5).
- **D-3580** (terjemahan, 3:97) — R33 memiliki 2 `<sup>` (135085, 135086) pada 3:97 — apakah footnote itu dalam R33 cetak? DRAF (lihat §3.5).
- **D-3581** (terjemahan, 3:99) — R33 memiliki 1 `<sup>` (135087) pada 3:99 — apakah footnote itu dalam R33 cetak? DRAF (lihat §3.5).
- **D-3582** (terjemahan, 3:98) — Saheeh International dan R33 sama-sama memiliki 2 tanda kutip pada 3:98 — apakah kutipan itu dalam cetakan? DRAF (lihat §3.5).
- **D-3583** (terjemahan, 3:99) — Saheeh International dan R33 sama-sama memiliki 2 tanda kutip pada 3:99 — apakah kutipan itu dalam cetakan? DRAF (lihat §3.5).
- **D-3584** (terjemahan, 3:97) — Pra-2019 (Kemenag 2019 sebelum revisi) memiliki 2 tanda kutip pada 3:98 dan 2 pada 3:99 — apakah kutipan itu dalam cetakan pra-2019? DRAF (lihat §3.5).
- **D-3585** (teks, 3:97) — Waqf 3:97: ۖ sesudah kata QAC #5, ۗ sesudah kata QAC #9, ۚ sesudah kata QAC #18 — apakah tanda-tanda ini dalam mushaf cetak (Tanzil, QC, AQC)? DRAF (lihat §6).
- **D-3586** (teks, 3:99) — Waqf 3:99: ۗ sesudah kata QAC #14 — apakah tanda ini dalam mushaf cetak? DRAF (lihat §6).
- **D-3587** (teks, 3:100) — 3:100 tanpa tanda waqf maupun ۞ — apakah ayat ini memang tanpa tanda waqf dalam mushaf cetak? DRAF (lihat §6).
- **D-3588** (teks, 3:96) — 3:96 tanpa tanda waqf maupun ۞ — apakah ayat ini memang tanpa tanda waqf dalam mushaf cetak? DRAF (lihat §6).

### §7.2 — Anotasi (D-3589–D-3607)

- **D-3589** (anotasi, 3:96) — *awwal* 3:96:2 (ʾ-w-l) — DRAF warisan (perdebatan akar ʾ-w-l vs ʾ-h-l untuk lema *āl*; standar-korpus.md §11 A5 TAHAN DRAF).
- **D-3590** (anotasi, 3:96) — *nās* 3:96:5 (n-w-s) — DRAF warisan (QAC n-w-s vs Bayna.co ʾ-n-s; standar-korpus.md §11 A2 TAHAN DRAF).
- **D-3591** (anotasi, 3:97) — *nās* 3:97:12 (n-w-s) — DRAF warisan (sama seperti D-3590; standar-korpus.md §11 A2 TAHAN DRAF).
- **D-3592** (anotasi, 3:97) — *Allāh* 3:97:10 (ʾ-l-h) — DRAF warisan (perdebatan Allah a-l-h vs ism ʿalam; standar-korpus.md §11 A1 TAHAN DRAF).
- **D-3593** (anotasi, 3:97) — *Allāh* 3:97:22 (ʾ-l-h) — DRAF warisan (sama seperti D-3592; standar-korpus.md §11 A1 TAHAN DRAF).
- **D-3594** (anotasi, 3:98) — *Allāh* 3:98:7 (ʾ-l-h) — DRAF warisan (sama seperti D-3592; standar-korpus.md §11 A1 TAHAN DRAF).
- **D-3595** (anotasi, 3:98) — *Allāh* 3:98:8 (ʾ-l-h) — DRAF warisan (sama seperti D-3592; standar-korpus.md §11 A1 TAHAN DRAF).
- **D-3596** (anotasi, 3:99) — *Allāh* 3:99:8 (ʾ-l-h) — DRAF warisan (sama seperti D-3592; standar-korpus.md §11 A1 TAHAN DRAF).
- **D-3597** (anotasi, 3:99) — *Allāh* 3:99:16 (ʾ-l-h) — DRAF warisan (sama seperti D-3592; standar-korpus.md §11 A1 TAHAN DRAF).
- **D-3598** (anotasi, 3:96) — *mubārak* 3:96:8 (b-r-k) — akar baru sesi ini (TERVALIDASI sebagai akar baru; lihat §4.7) — tetapi lema *mubārak* sebagai "mantap dan berkesinambungan" (Mishbah) vs "diberkahi" umum — DRAF terjemahan (lihat D-3567).
- **D-3599** (anotasi, 3:99) — *ʿiwaj* 3:99:12 (ʿ-w-j) — akar baru sesi ini (TERVALIDASI sebagai akar baru; lihat §4.7) — tetapi makna *ʿiwaj* sebagai "bengkok" vs "menyimpang dari kebenaran" (Jalalayn: kata benda yang berarti kata sifat) — DRAF terjemahan.
- **D-3600** (anotasi, 3:97) — *maqām* 3:97:4 (q-w-m) — apakah *maqām* itu batu tempat berpijak Ibrahim (Mishbah, Jalalayn) ataukah seluruh Masjid al-Haram (sebagian ahli tafsir menurut Hamka)? DRAF (lihat D-3573).
- **D-3601** (anotasi, 3:97) — *istaṭāʿa* 3:97:16 (ṭ-w-ʿ, form X) — apakah *istaṭāʿa* di sini bermakna "sanggup mengadakan perjalanan" (syarat haji) ataukah "sanggup" umum? DRAF — pertanyaan makna.
- **D-3602** (anotasi, 3:100) — *tuṭīʿū* 3:100:5 (ṭ-w-ʿ, form IV, jussive) — apakah *tuṭīʿū* di sini bermakna "mengikuti" (taat) ataukah "mematuhi" (menuruti)? DRAF — pertanyaan makna.
- **D-3603** (anotasi, 3:100) — *baʿda* 3:100:12 (b-ʿ-d, T) — saksi ẓarf 91 (DIKUNCI koordinator 2026-12-01; lihat §4.9).
- **D-3604** (anotasi, 3:98) — *shahīd* 3:98:9 (sh-h-d) — apakah *shahīd* di sini bermakna "Maha Menyaksikan" (sifat Allah) ataukah "saksi" (orang yang menyaksikan)? DRAF — pertanyaan makna.
- **D-3605** (anotasi, 3:99) — *shuhadāʾ* 3:99:14 (sh-h-d) — apakah *shuhadāʾ* di sini bermakna "kamu menyaksikan" (mengetahui dengan pengetahuan yang demikian jelas — Mishbah) ataukah "kamu menjadi saksi" (Jalalayn)? DRAF — pertanyaan makna.
- **D-3606** (anotasi, 3:100) — *farīq* 3:100:6 (f-r-q) — apakah *farīq* di sini bermakna "segolongan" (sebagian) ataukah "kelompok" (yang memecah-belah — Mishbah: dari akar f-r-q yang bermakna memisah dan memecah-belah)? DRAF — pertanyaan makna.
- **D-3607** (anotasi, 3:100) — *yaruddūna* 3:100:11 (r-d-d) — apakah *yaruddūna* di sini bermakna "mengembalikan" (ke kekafiran) ataukah "memalingkan" (dari agama)? DRAF — pertanyaan makna.

### §7.3 — Tafsir (D-3608–D-3627)

- **D-3608** (tafsir, 3:96) — Hamka 3:96: hadis Bukhari-Muslim "dasar Ka'bah dibuat oleh Malaikat sebelum Adam dijadikan, dan 40 tahun sesudah itu dibuat pula dasar Baitul-Maqdis" — apakah hadis ini sahih (Bukhari-Muslim)? DRAF — perlu verifikasi hadis.
- **D-3609** (tafsir, 3:96) — Hamka 3:96: hadis Abu Zar (Bukhari-Muslim) "jarak pembinaan Ka'bah oleh Ibrahim dengan Baitul-Maqdis hanya 40 tahun" — apakah hadis ini sahih? DRAF — perlu verifikasi hadis.
- **D-3610** (tafsir, 3:96) — Hamka 3:96: "Ya'qub menegakkan dasar-dasar Baitul-Maqdis, Sulaiman menyempurnakannya (kira-kira 800 tahun sebelum Isa lahir)" — apakah tarikh ini benar (Ya'qub ~1800 SM, Sulaiman ~1000 SM)? DRAF — perlu verifikasi sejarah.
- **D-3611** (tafsir, 3:97) — Hamka 3:97: perselisihan 1957 soal pemindahan maqam Ibrahim dan footnote Rajab 1387/Oktober 1967 (Raja Faisal memerintahkan meruntuhkan bangunan maqam dan membangun yang baru diundurkan ke belakang, tetapi batu tempat Ibrahim berdiri tetap di tempat asalnya) — apakah footnote ini benar (tahun dan isi)? DRAF — perlu verifikasi sejarah.
- **D-3612** (tafsir, 3:97) — Hamka 3:97: rujukan "tafsir ayat 105 Surat al-Baqarah" soal Sa'i — diduga salah cetak/OCR; yang dimaksud hampir pasti QS 2:158 — DRAF (preseden D-2769, D-3534 — rujukan ayat yang perlu verifikasi cetak).
- **D-3613** (tafsir, 3:97) — Hamka 3:97: hadis tarhib haji (Ibnu 'Adi dari Abu Hurairah) "Barangsiapa yang telah mati, padahal dia belum haji, maka biarlah dia mati, (boleh pilih) jika dia suka, jadi Yahudi atau jadi Nasrani" — apakah hadis ini sahih? DRAF — perlu verifikasi hadis.
- **D-3614** (tafsir, 3:97) — Hamka 3:97: ancaman Umar "hendak mengutus orang menyelidiki yang mampu tapi tak berhaji untuk dikenakan jizyah — 'Sebab mereka bukan Islam. Mereka bukan Islam.'" — apakah riwayat ini sahih? DRAF — perlu verifikasi riwayat.
- **D-3615** (tafsir, 3:96) — Mishbah 3:96: "OS. Ibrahim (141: 37" — diduga salah baca OCR dari 14:37 (kutipan yang dimaksud jelas QS 14:37 — dikutip penuh; preseden D-2769/D-3534) — DRAF — perlu verifikasi cetak.
- **D-3616** (tafsir, 3:96) — Mishbah 3:96: Ibrahim ~1900 SM, Sulaiman ~1000 SM (jarak 9 abad antara pembangunan Ka'bah dan Bait al-Maqdis) — apakah tarikh ini benar? DRAF — perlu verifikasi sejarah.
- **D-3617** (tafsir, 3:96) — Tahlili 3:96: Baka dalam Mazmur 84:5–6 (Martin Lings 1986) — apakah kutipan Mazmur itu benar (teks dan terjemahan)? DRAF — perlu verifikasi sumber.
- **D-3618** (tafsir, 3:96) — Tahlili 3:96: Daud ~900 SM (2.900 tahun yang lalu) — apakah tarikh ini benar? DRAF — perlu verifikasi sejarah.
- **D-3619** (tafsir, 3:97) — Mishbah 3:97: khilaf ulama soal haji harus segera (Abu Hanifah) vs boleh ditangguhkan (Syafi'i, Malik, mayoritas) — apakah khilaf ini benar (pendapat dan dalil)? DRAF — perlu verifikasi fiqh.
- **D-3620** (tafsir, 3:97) — Mishbah 3:97: haji diwajibkan tahun ke-3, ke-5, atau ke-9 Hijriah (khilaf); Nabi melaksanakan haji Wada' tahun 11 Hijriah — apakah tarikh ini benar? DRAF — perlu verifikasi sejarah.
- **D-3621** (tafsir, 3:99) — Hamka 3:99: Syaas bin Qais (riwayat al-Faryabi dan Ibnu Abi Hatim dari Ibnu Abbas; Ibnu Ishaq dan Abu Syaikh; Ibnu Jarir) — apakah riwayat ini sahih? DRAF — perlu verifikasi riwayat (lihat §5.8 — asbab DRAF).
- **D-3622** (tafsir, 3:100) — Mishbah blok 100-101: "Ayat di atas menurut sahabat Nabi saw, Zaid Ibn Aslam turun berkenaan dengan peristiwa itu" — Zaid ibn Aslam umumnya dihitung tabi'in, bukan sahabat — apakah sebutan "sahabat Nabi" di sini benar? DRAF — perlu verifikasi (lihat §5.8).
- **D-3623** (tafsir, 3:100) — Mishbah blok 100-101: "120 tahun berturut-turut sebelum Islam mereka saling bertempur" (Aus-Khazraj) — apakah angka 120 tahun ini benar? DRAF — perlu verifikasi sejarah.
- **D-3624** (tafsir, 3:97) — Hamka 3:97: "umratul qadha tahun ke-7 (padahal di Ka'bah masih ada 360 berhala, di Shafa masih tertegak berhala al-Lata)" — apakah angka 360 berhala dan tahun ke-7 ini benar? DRAF — perlu verifikasi sejarah.
- **D-3625** (tafsir, 3:98) — Mishbah 3:98: *āyāt Allāh* = al-Qur'an atau kehadiran Nabi Muhammad, atau (sebagian ulama) makanan yang dihalalkan sebelum turunnya Taurat, atau Ka'bah sebagai kiblat — apakah penafsiran ini benar? DRAF — pertanyaan tafsir.
- **D-3626** (tafsir, 3:99) — Mishbah 3:99: penutup 3:98 ("Allah Maha menyaksikan") untuk pelanggaran terang-terangan vs penutup 3:99 ("Allah sekali-kali tidak lalai") untuk pelanggaran tersembunyi — apakah pembedaan ini benar? DRAF — pertanyaan tafsir.
- **D-3627** (tafsir, 3:100) — Mishbah blok 100-101: "orang beriman" vs "mukmin" (singer vs singing) — apakah pembedaan ini benar (leksikal dan tafsir)? DRAF — pertanyaan tafsir.

### §7.4 — Validasi (D-3628–D-3638)

- **D-3628** (validasi) — **Saksi ẓarf 91 (*baʿda* 3:100:12) — DIKUNCI koordinator 2026-12-01** (lihat §4.9). Saksi bebas berikutnya **92**.
- **D-3629** (validasi) — **Akar baru b-r-k dan ʿ-w-j — TERVALIDASI sebagai akar baru sesi ini** (lihat §4.7) — tetapi makna lema *mubārak* dan *ʿiwaj* masih DRAF (lihat D-3567, D-3598, D-3599).
- **D-3630** (validasi) — **Bimas gagal ke-20** (lubang ke-20; lihat §3.6) — terjemahan Kemenag 2019 3:96–100 **tidak ada di dossier ini**; lubang kini meliputi 85 ayat (3:16–100). Eskalasi ke agen induk untuk baca ulang live (lihat §9.2 butir 9).
- **D-3631** (validasi) — **E8 ujaran malaikat 3:47 TETAP TERBUKA s.d. 3:100** (lihat §5.7) — tiga sebutan "malaikat"/"Malaikat" rentang ini adalah sebutan, bukan ujaran; tidak ada penutup yang dapat diidentifikasi di 3:47–3:100.
- **D-3632** (validasi) — **Asbab 3:96–97, 3:99, 3:100 — MASUK DRAF** (lihat §5.8) — perlu verifikasi dari sumber asbab primer; standar-korpus.md §11 C — semua asbab TAHAN DRAF sampai verifikasi primer.
- **D-3633** (validasi) — **Mishbah blok AYAT 98-99 dipisah lab** (transisi "Selanjutnya, kecaman..." raw 373200; 3:98 = 1.761 kar, 3:99 = 2.925 kar) — pemisahan ini berlabel eksplisit (§5.2.2) karena 3:99 tidak memiliki kutipan sendiri di dalam blok; perlu konfirmasi koordinator.
- **D-3634** (validasi) — **Mishbah blok AYAT 100-101 tidak dapat dipisah** (komentar 3:100 dan 3:101 menyatu; 3:100 dicatat sebagai bagian dari blok gabungan 4.760 kar) — perlu konfirmasi koordinator.
- **D-3635** (validasi) — **D-1472: 134/134 strong** (lihat §5.6) — DIPUTUSKAN koordinator 2026-12-01: strong-normalizer diperluas (kupas "?" dan `’` di ujung); 3:98 dan 3:99 kini strong (lihat §9.2 butir 7).
- **D-3636** (validasi) — **Hamka halaman 857 hilang di OCR** (lompat dari 856 ke 858; lihat §5.1.3) — DRAF (preseden D10/D11 — halaman Hamka hilang di OCR).
- **D-3637** (validasi) — **Mishbah folio kalibrasi lama (DRAF, D8)** — AYAT 96 ≈ 142,71; AYAT 97 ≈ 145,94; AYAT 98-99 ≈ 148,71; AYAT 100-101 ≈ 150,58 — kalibrasi perlu ditinjau ulang (lihat §5.2.2).
- **D-3638** (validasi) — **E8 metode: hitungan sebelumnya case-sensitive huruf kecil** — sebutan "Malaikat" kapital (Hamka 3:96) luput dari hitungan itu; disarankan pemeriksaan E8 selanjutnya memakai pencarian case-insensitive (lihat §5.7).

**Nomor D berikutnya: D-3639.**

## §8 — Paralelisme

**D-1503 UNCHANGED: 98/773 (strip-۞), 97/772 (keep-۞)** — tidak ada kelompok ayat identik baru (kelima ayat rentang ini masing-masing kelompok ukuran 1; tidak ada ayat lain yang identik dengan salah satunya).

**Frasa unik (1/1, word-pure): 39** — 3:96 = 9, 3:97 = 13, 3:98 = 4, 3:99 = 6, 3:100 = 7. (Dihitung programatis atas berkas Tanzil; "word-pure" = frasa yang muncul tepat sekali sebagai kata-kata utuh, bukan substring.)

### §8.1 — Frasa unik per ayat (1/1, word-pure)

**3:96 (9):** *inna awwala baytin*; *awwala baytin wuḍiʿa*; *baytin wuḍiʿa lilnnāsi*; *wuḍiʿa lilnnāsi*; *lilnnāsi lalladhī*; *lalladhī bibakkata*; *bibakkata mubārakan*; *mubārakan wahudan lil-ʿālamīn*; *wahudan lil-ʿālamīn*.

**3:97 (13):** *fīhi āyātun bayyinātun*; *bayyinātun maqāmu ibrāhīm*; *maqāmu ibrāhīm*; *waman dakhalahū kāna āminan*; *dakhalahū kāna āminan*; *kāna āminan*; *walillahi ʿalā l-nāsi*; *ʿalā l-nāsi ḥijju l-bayti*; *mani istaṭāʿa ilayhi sabīlan*; *istaṭāʿa ilayhi sabīlan*; *ilayhi sabīlan*; *l-laha ghaniyyun ʿani l-ʿālamīn*; *ghaniyyun ʿani l-ʿālamīn* (word-pure 1/1, substring 2/2 — lihat §8.2).

**3:98 (4):** *l-lahi wal-lahu shahīdun*; *wal-lahu shahīdun*; *ʿalā mā taʿmalūn*; *mā taʿmalūn* (word-pure 1/1, substring 54/54 — lihat §8.2).

**3:99 (6):** *lima taṣuddūn*; *taṣuddūn ʿan sabīli* (word-pure 1/1, substring 2/2); *āmana tabghūnahā*; *tabghūnahā ʿiwajan* (word-pure 1/1, substring 2/2); *ʿiwajan wa-antum shuhadāu*; *wa-antum shuhadāu*.

**3:100 (7):** *in tuṭīʿū farīqan*; *tuṭīʿū farīqan mina*; *farīqan mina l-ladhīna*; *l-kitāba yaruddūkum*; *yaruddūkum baʿda īmānikum*; *īmānikum kāfirīn*; *baʿda īmānikum kāfirīn*.

### §8.2 — Tautan paralel penting (bukan frasa unik)

- **3:97 ≡ 2:158** — `ḥijju l-bayti` (2/2): "ḥijju l-bayti" muncul di 2:158 dan 3:97 — tautan haji antara al-Baqarah dan Ali 'Imran (Hamka 3:97 merujuk "tafsir ayat 105 Surat al-Baqarah" soal Sa'i — diduga 2:158, lihat D-3612).
- **3:97 ≡ 31:12/39:7** — `fa-inna l-laha ghaniyyun` (3/3): "fa-inna l-laha ghaniyyun" muncul di 3:97, 31:12, dan 39:7 — tautan kekayaan Allah.
- **3:98 ≡ 3:70** — `lima takfurūna` (2/2) dan `takfurūna biāyāti` (2/2): kedua frasa muncul di 3:70 dan 3:98 — tautan kecaman atas pengingkaran Ahli Kitab (3:70 dan 3:98 sama-sama diawali *qul yāahla l-kitābi*).
- **3:98 ≡ 10:46** — `shahīdun ʿalā mā` (2/2): "shahīdun ʿalā mā" muncul di 3:98 dan 10:46 — tautan kesaksian Allah.
- **3:99 ≡ 2:74/2:85/2:140/2:144/2:149** — `wamā l-lahu bighāfilin` (6/6): "wamā l-lahu bighāfilin" muncul di 2:74, 2:85, 2:140, 2:144, 2:149, dan 3:99 — tautan "Allah tidak lalai" (enam ayat).
- **3:100 ≡ 3:149** — `āmanū in tuṭīʿū` (2/2): "āmanū in tuṭīʿū" muncul di 3:100 dan 3:149 — tautan peringatan kepada orang beriman.
- **3:100 ≡ 2:109/3:106/9:66** — `baʿda īmānikum` (4/4): "baʿda īmānikum" muncul di 2:109, 3:100, 3:106, dan 9:66 — tautan "sesudah keimananmu".
- **3:98/3:99 ≡ 3:64/3:65/3:70/3:71/4:171/5:15/5:19/5:59/5:68/5:77** — `qul yāahla l-kitābi` (6/6) dan `yāahla l-kitābi` (12/12): "qul yāahla l-kitābi" muncul di 3:64, 3:98, 3:99, 5:59, 5:68, 5:77 (enam ayat); "yāahla l-kitābi" muncul di 3:64, 3:65, 3:70, 3:71, 3:98, 3:99, 4:171, 5:15, 5:19, 5:59, 5:68, 5:77 (dua belas ayat) — tautan seruan kepada Ahli Kitab.
- **Catatan:** `mā taʿmalūn` word-pure 1/1 tetapi substring 54 (frasa ini muncul sebagai bagian dari frasa yang lebih panjang di banyak ayat — bukan frasa unik yang bermakna); `ghaniyyun ʿani l-ʿālamīn` word-pure 1, substring 2 (muncul di 3:97 dan 29:6 — tautan kekayaan Allah yang kedua); `āyātun bayyinātun` 8/8 (2:99, 3:97, 17:101, 22:16, 24:1, 29:49, 57:9, 58:5); `waman kafara` 6/6 (2:126, 3:97, 24:55, 27:40, 31:12, 31:23); `yāayyuhā l-ladhīna āmanū` 89/89.

## §9 — Kumulatif dan putusan koordinator

### §9.1 — Kumulatif

| Ukuran | Nilai |
|---|---|
| Token rentang ini (3:96–100) | 80 (3:96=10, 3:97=25, 3:98=12, 3:99=19, 3:100=14) |
| Token Surah 3 s.d. 3:100 | **1.703** (1.623 s.d. 3:95 + 80) |
| Token Juz 4 s.d. 3:100 | **126** (46 s.d. 3:95 + 80) |
| Token total lab s.d. 3:100 | **7.819 + 29 Fatihah** (7.739 + 80) |
| Akar lab | **504 (494 TERVALIDASI, 10 DRAF)** — naik 2 (b-r-k, ʿ-w-j) |
| Akar rentang ini | 32 berbeda, 37 lema (29 TERVALIDASI + 3 DRAF) |
| DRAF rentang ini | D-3566–D-3638 (73 butir); nomor D berikutnya **D-3639** |
| Saksi ẓarf | 91 (*baʿda* 3:100:12) — DIKUNCI |
| Batas mushaf baru | **tidak ada** (halaman 62, rukuk 51, rubʿ 25, juz 4 — semua dibuka sebelumnya) |
| Waqf kumulatif awal mushaf s.d. 3:100 | **585** (ۖ193/ۗ152/ۚ202/ۙ6/ۘ4/ۛ4/۞24) |
| Waqf Surah 3 s.d. 3:100 | 95 (ۖ32/ۗ35/ۚ23/۞5) |
| Bimas | gagal ke-20; lubang 3:16–100 (85 ayat) |
| D-1472 | **134/134 strong** (129+5) |
| E8 (ujaran malaikat 3:47) | **tetap TERBUKA s.d. 3:100** |
| D-1503 | tidak berubah: 98/773 (strip-۞), 97/772 (keep-۞) |
| Frasa unik 1/1 (word-pure) | 39 (3:96=9, 3:97=13, 3:98=4, 3:99=6, 3:100=7) |
| Tafsir | **SEIMBANG 5/5** (Hamka, Mishbah, tahlili, Jalalayn, Mokhtasar — semuanya penuh) |
| Asbab baru | 3 klaim — masuk DRAF (§5.8) |

### §9.2 — Putusan koordinator (12 butir — DIKUNCI koordinator 2026-12-01)

1. **Saksi ẓarf 91 — DIKUNCI.** *baʿda* 3:100:12 (T, berakar b-ʿ-d) = saksi ẓarf nomor **91** (lihat §4.9). Saksi bebas berikutnya **92**. Preseden: *baʿda* 2:120:19 (T) adalah saksi kesepuluh ẓarf.
2. **Dua akar baru — DIKUNCI sebagai akar baru sesi ini (lihat §4.7).** b-r-k (*mubārak* 3:96:8) dan ʿ-w-j (*ʿiwaj* 3:99:12) — 0-hit pola eksak `| akar |` atas 567 berkas `.md` di `hidden_files` (diverifikasi ulang koordinator: 0 di luar berkas rentang ini), pencarian bebas hanya menemukan sebutan prosa, Tanzil-wide per kata (b-r-k: 32 lokus genuine + 9 false positive; ʿ-w-j: 9 lokus, semuanya genuine), saksi QAC dari halaman morfologi lokus itu sendiri. Total akar lab naik 502 → **504 (494 TERVALIDASI, 10 DRAF)**. Makna lema *mubārak* dan *ʿiwaj* masih DRAF (D-3567, D-3598, D-3599).
3. **Token dan kumulatif — DIKUNCI.** 80 token rentang ini; Surah 3 s.d. 3:100 = 1.703; Juz 4 s.d. 3:100 = 126; total lab = 7.819 + 29 Fatihah.
4. **Tidak ada batas mushaf baru — DIKUNCI.** Halaman 62, rukuk 51, rubʿ 25, juz 4 — semuanya dibuka sebelum rentang ini.
5. **Asbab — MASUK DRAF — DIKUNCI sebagai DRAF.** Tiga klaim asbab (3:96–97 perdebatan Ka'bah vs Baitul-Maqdis; 3:99 Syaas bin Qais; 3:100 peristiwa yang sama dari sisi kaum beriman) masuk DRAF — perlu verifikasi dari sumber asbab primer (lihat §5.8). Catatan: Mishbah menyebut "sahabat Nabi saw, Zaid Ibn Aslam" — Zaid ibn Aslam umumnya dihitung tabi'in, bukan sahabat — perlu cek (D-3622).
6. **Mishbah SEIMBANG 5/5 — DIKUNCI, termasuk keputusan lab atas blok gabungan.** Blok AYAT 96 (7.631 kar), AYAT 97 (7.539 kar), AYAT 98-99 (4.686 kar — **dipisah lab** pada transisi "Selanjutnya, kecaman..." raw 373200: 3:98 = 1.761 kar, 3:99 = 2.925 kar), AYAT 100-101 (4.760 kar — **gabungan, tidak dapat dipisah**; bagian 3:101 dipakai ulang di dossier 3:101–105). Pemisahan 98-99 dan penggabungan 100-101 DIKONFIRMASI (D-3633, D-3634).
7. **D-1472 normalizer — DIPUTUSKAN: DIPERLUAS.** Strong-normalizer diperluas untuk mengupas "?" dan `’`/`'` di ujung (berulang bersama ".", `"`, spasi) — artefak tepi keluarga yang sama dengan yang sudah dikupas. Hitungan menjadi **134/134 strong** (3:98 dan 3:99 kini strong). Aturan ini berlaku untuk rentang selanjutnya; riwayat 132/134 strong sebelum perluasan tercatat di §5.6 sebagai sejarah metode (D-3635).
8. **Muqaddimah Juz 4 — SUDAH DIKUNCI (dossier 3:91–95 §9.2 butir 8).** Muqaddimah Juz 4 (10.644 kar) sudah tercatat di dossier 3:91–95 — hanya dirujuk ulang di sini (§5.1.2), tidak dihitung ganda.
9. **Bimas gagal ke-20 — TERBUKA, eskalasi ke agen induk — DIKUNCI.** Terjemahan Kemenag 2019 3:96–100 tidak ada di dossier ini; lubang kini meliputi **85 ayat (3:16–100)**. Perlu baca ulang live oleh agen induk (D-3630).
10. **E8 ujaran malaikat 3:47 — TETAP TERBUKA s.d. 3:100 — DIKUNCI.** Tiga sebutan "malaikat"/"Malaikat" rentang ini adalah sebutan, bukan ujaran; tidak ada penutup yang dapat diidentifikasi di 3:47–3:100 (D-3631). **Keputusan metode:** pemeriksaan E8 selanjutnya memakai pencarian **case-insensitive** (D-3638) — hitungan dossier sebelumnya yang case-sensitive huruf kecil meluputkan "Malaikat" kapital.
11. **Hamka — halaman DRAF + rujukan yang diduga salah cetak — DIKUNCI sebagai DRAF.** Halaman Hamka inferensi DRAF: 3:96: 851–852; 3:97: 853–858; 3:98: 858–859; 3:99: 859–861; 3:100: 861–862. **Halaman 857 hilang di OCR** (lompat dari 856 ke 858 — D-3636). Rujukan Hamka "tafsir ayat 105 Surat al-Baqarah" (segmen 97, soal Sa'i) diduga salah cetak/OCR — yang dimaksud hampir pasti **QS 2:158** (D-3612). Rujukan Mishbah "OS. Ibrahim (141: 37" diduga salah baca OCR dari **14:37** (D-3615). Ketiganya perlu verifikasi cetak.
12. **Mishbah folio — kalibrasi lama DRAF (D8) — DIKUNCI sebagai TAHAN DRAF.** AYAT 96 ≈ 142,71; AYAT 97 ≈ 145,94; AYAT 98-99 ≈ 148,71; AYAT 100-101 ≈ 150,58 — kalibrasi perlu ditinjau ulang (D-3637).
11. **Hamka — halaman DRAF + rujukan yang diduga salah cetak.** Halaman Hamka inferensi DRAF: 3:96: 851–852; 3:97: 853–858; 3:98: 858–859; 3:99: 859–861; 3:100: 861–862. **Halaman 857 hilang di OCR** (lompat dari 856 ke 858 — D-3636). Rujukan Hamka "tafsir ayat 105 Surat al-Baqarah" (segmen 97, soal Sa'i) diduga salah cetak/OCR — yang dimaksud hampir pasti **QS 2:158** (D-3612). Rujukan Mishbah "OS. Ibrahim (141: 37" diduga salah baca OCR dari **14:37** (D-3615). Ketiganya perlu verifikasi cetak.
12. **Mishbah folio — kalibrasi lama DRAF (D8).** AYAT 96 ≈ 142,71; AYAT 97 ≈ 145,94; AYAT 98-99 ≈ 148,71; AYAT 100-101 ≈ 150,58 — kalibrasi perlu ditinjau ulang (D-3637). Nomor halaman tercetak pdftotext (157 untuk 3:96) mengisyaratkan kalibrasi itu mungkin rendah ±8–10 — konsisten dengan temuan sebelumnya.

---

*Dossier selesai 2026-12-01. Berkas kerja: `analisis-teks-3-96-100.py/.json/-posisi.json`, `fetch-3-96-100-qac.py`, `qac-3-96-100/` (80 halaman), `parse-qac-3-96-100.py`, `morph-rows-3-96-100.json`, `fetch-3-96-100.py`, `qc-3-96-100/` (qc-3-96..100.json), `aqc-3-{96..100}.json`, `aqc-id-3-{96..100}.json`, `qc-3-96-100.py`, `banding-3-96-100.py/.txt`, `bayna-3-96-100.html/.json/.py`, `analisis-tafsir-3-96-100.py/.txt`, `hamka-3-96-100-segments.json/.txt`, `mishbah-3-96-100-segments.json/.txt`, `surahquran-3-96-100-parsed.json`, `surahquran-3-{96..100}.html`, `qurano-3-{96..100}.html`, `paralel-3-96-100.py/.txt`, `bimas-3-96-attempt.json`, `bimas-quran-3-96-attempt.json`, `bimas-site-3-attempt-91-95.html`. Prompt cross-check: `prompt-crosscheck-openclaw-3-96-100.md`, `prompt-crosscheck-gemini-3-96-100.md`; status: `crosscheck-ali-imran-3-96-100.md`.*
