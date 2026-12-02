# Dossier Ali 'Imran — QS 3:116–120

**Rentang:** QS 3:116–120 (5 ayat). **Butir DRAF:** D-3853–D-3930 (78 butir, §7).
**Status dossier:** SELESAI, menunggu verifikasi koordinator 2026-12-01.
**Berkas kerja:** `analisis-teks-3-116-120.py` + `analisis-teks-3-116-120.json` / `-posisi.json` (teks), `fetch-3-116-120-qac.py` + `qac-3-116-120/` (119 halaman morfologi) + `parse-qac-3-116-120.py` / `morph-rows-3-116-120.json` (anotasi), `bayna-3-116-120.py` / `.json` (Bayna), `fetch-3-116-120.py` + `qc-3-116-120/` + `aqc-3-11{6..9}.json` + `aqc-3-120.json` + `qc-3-116-120.py` / `banding-3-116-120.py` / `.txt` (QC/AQC), `analisis-tafsir-3-116-120.py` / `.txt` + `hamka-3-116-120-segments.json` / `.txt` + `mishbah-3-116-120-segments.json` / `.txt` + `surahquran-3-116-120-parsed.json` (tafsir), `verifikasi-akar-baru-3-116-120.py` / `.txt` (akar baru), `paralel-3-116-120.py` / `.txt`.

## Ringkasan eksekutif

- **Rentang: 3:116–120, 5 ayat.** Token: **119** (3:116 = 18; 3:117 = 23; 3:118 = 30; 3:119 = 27; 3:120 = 21). QAC = Quran.com API v4 (kata saja) = Bayna.co (tombol sesudah gabung) = Tanzil = 119, selisih 0. **Kumulatif Surah 3 s.d. 3:120 = 2.069 token; Juz 4 s.d. 3:120 = 492 token; total lab 8.185 token + 29 kata Fatihah**. Token spasi mentah 128 − 9 tanda mandiri = 119. 3:118 ayat terpanjang rentang ini (30 token, 268 kar); 3:116 ayat terpendek rentang ini (18 token, 165 kar). Tanda mandiri rentang ini 9 (ۖ×3, ۚ×4, ۗ×2).
- **Teks Arab 5/5 byte-identik Tanzil** (SHA-256 per ayat dihitung programatis dari berkas Tanzil). Syaddah 29, dagger 13, waslah 15, maddah 8, U+06DF 14, U+0654 3, tatweel 3, U+06E2 1, U+06E6 1, U+06E5 0, U+06E7 0, U+06ED 0, U+06D5 0. **Tidak ada codepoint baru vs Surah 2.** **Kumulatif Surah 3 BERUBAH: U+06E2 22 → 23** (3:119 kata #25 *ʿalīmun*); **U+06E6 18 → 19** (3:119 kata #8 *kullihi*); **U+0654 21 → 24** (3:116 kata #12 *shayʾan*, 3:118 kata #27 *l-āyāti*, 3:120 kata #16 *shayʾan*); U+06E5 tetap 17; U+06E7 tetap 6; U+06ED tetap 1. Quran.com `text_uthmani` strict **1/5** (hanya 3:120), 5/5 setelah strip tatweel; seri Surah 3: 27/120. AlQuranCloud `quran-uthmani` 1/5 (hanya 3:119). Bayna.co **200**; tombol sesudah gabung 18/23/30/27/21 = QAC 5/5 (pemecahan senyawa *yā-ayyuhā* 3:118 dan *hā-antum* 3:119 digabung kembali).
- **Akar baru: SEMBILAN (b-gh-ḍ, f-r-ḥ, f-w-h, gh-y-ẓ, k-y-d, kh-b-l, n-m-l, ʿ-ḍ-ḍ, ṣ-r-r). Total akar lab NAIK 513 → 522 (512 TERVALIDASI, 10 DRAF).** Rentang: 61 akar berkonten berbeda, 62 lema (1 akar berlema >1: s-w-ʾ 2 — *sāʾa* 3:120:4, *sayyiʾ* 3:120:7); lokus DRAF 6 (ʾ-l-h ×4, n-w-s ×0, n-w-r ×1, dh-w-y ×1). Komposisi: **77 berkonten (71 T + 6 D) + 42 fungsi + 0 nama diri = 119**. Verifikasi keberadaan: **52/61 akar HIT** pola eksak `| akar |` atas 591 berkas `.md` di `hidden_files`; 9 akar 0-hit diverifikasi jalur 2/3 (pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat §4.7).
- **Ẓarf: DUA saksi baru DIKUNCI koordinator 2026-12-01 — saksi 96 = *wa-idhā* 3:119:9 (T, tanpa akar → fungsi) dan saksi 97 = *wa-idhā* 3:119:13 (T, tanpa akar → fungsi).** Penomoran per-lokus mengikuti preseden dan prinsip §11 B2; preseden *idhā* sebagai saksi: saksi 9 (*wa-idhā* 2:117:4) dan saksi 26 (*idhā* 2:156:2), keduanya T tanpa akar → fungsi. Saksi bebas berikutnya **98**. Tidak ada lokus *idh* pada rentang ini.
- **Batas mushaf baru: SATU — halaman 65 dibuka 3:116.** Rukuk 53, rubʿ 26, juz 4, hizb 7 berlanjut (QC + AQC + Tanzil sepakat). Waqf kumulatif Tanzil s.d. 3:120 = 610 (ۖ197/ۗ160/ۚ214/ۙ6/ۘ4/ۛ4/۞25; delta ۖ+3, ۗ+2, ۚ+4, ۞+0).
- **Lubang Bimas berlanjut (kedua puluh empat kalinya):** API 403 (34 byte), shell Angular 4.999 byte (ukuran sama persis dengan lubang ke-13 s.d. ke-23). Terjemahan 2019, latin, catatan kaki, waqf 3:116–120 TIDAK TERSEDIA (kosong, bukan DRAF-dari-payload). Catatan kaki terakhir terverifikasi tetap no. 86 (3:13). Lubang kini 105 ayat (3:16–120).
- **Tafsir SEIMBANG 5/5 — Mishbah kembali penuh.** Hamka 5/5 (total segmen 20.796 kar; komentar proper ≈ 18.802 kar — minus header 122 kar + ekor kutipan 290 kar + blok cetak ayat 118–120 + derau OCR 1.582 kar di segmen 117; segmen 3:119 terpanjang rentang ini, 8.364 kar), **Mishbah 5/5** — tiap ayat punya blok AYAT sendiri (norm 2.345/3.249/4.452/4.056/1.973 kar; total 16.075 kar; komentar proper ≈ 15.231 kar) — **tidak ada ayat KOSONG pada rentang ini** (berbeda dengan 3:111–113), tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5. **Pola equran menghilangkan matn Arab MUNCUL rentang ini** (equran 0 kar Arab vs surahquran 1.076 kar Arab di tahlili; lihat §5.3). **Pola ringkas–Mishbah (F-334): 0 8-gram bersama** di kelima ayat. **Ringkas = Wajiz verbatim 5/5** (hanya artefak spasi/kutip). **D-1472 kini 154/154 strong** (149+5 — selisih hanya artefak tepi).
- **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi** di 3:47–3:120 (TERBUKA) — "malaikat" (case-insensitive) = 0 di rentang ini; "Jibril" (case-insensitive) = 0. Hamka, Mishbah, tahlili, Wajiz, Jalalayn, Mokhtasar: 0/0.
- **Asbab baru — DUA klaim.** Hamka 3:118: "Sebab turun ayat sudah dapat kita maklumi, yaitu kepada kaum Muslimin dalam pergaulan mereka dengan orang-orang Yahudi dan Munafik di Madinah itu" (pola standar "sebab turun" ×1); tahlili 3:116: "Ayat ini turun berkenaan dengan orang Yahudi dan kaum musyrik…" + "diturunkanlah ayat ini…" (pola longgar "turun berkenaan dengan" — TIDAK tertangkap pola standar 5 frasa; lihat D-3894 dan §5.8). Keduanya TAHAN DRAF sampai verifikasi primer (standar-korpus.md §11 C).
- **Paralelisme: D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Tidak ada ayat-identik baru (kelima ayat grup ukuran 1). Tautan terkuat: 3:116 ≡ 3:10 (rangkaian *inna l-ladhīna kafarū lan tugh'niya ʿanhum amwāluhum walā awlāduhum mina l-lahi shayan wa-ulāika aṣḥābu l-nāri*); 3:117 ≡ 16:33 (*wamā ẓalamahumu l-lahu walākin anfusahum yaẓlimūna*); 3:118 ≡ 57:17 (*qad bayyannā lakumu l-āyāti*); 3:119 ≡ 2:14 (*wa-idhā khalaw* … *qālū āmannā*); 3:120 ≡ 9:50 (*ḥasanatun tasu'hum*). Frasa unik (1/1) rentang ini: **127** — 2-kata 53 + 3-kata 74 (3:116 = 1, 3:117 = 28, 3:118 = 39, 3:119 = 38, 3:120 = 21).
- **78 butir DRAF baru D-3853–D-3930** (§7 sekuensial).

## §1 — Metadata

| Butir | Isi |
|---|---|
| Rentang | QS 3:116–120 (5 ayat) |
| Juz | Juz 4 (dibuka 3:93; s.d. 3:120 = 492 token) |
| Token | 119 (18/23/30/27/21) |
| Kumulatif Surah 3 | 2.069 (1.950 s.d. 3:115 + 119) |
| Kumulatif Juz 4 | 492 (373 s.d. 3:115 + 119) |
| Total lab | 8.185 token + 29 kata Fatihah (8.066 + 119) |
| Akar lab | **522 (512 TERVALIDASI, 10 DRAF)** — NAIK dari 513 (9 akar baru) |
| Akar rentang | 61 berbeda, 62 lema (60 TERVALIDASI + 1 DRAF warisan dh-w-y; n-w-r DRAF warisan) |
| Lokus DRAF | 6 (ʾ-l-h ×4, n-w-r ×1, dh-w-y ×1) |
| Nama diri | 0 |
| Saksi ẓarf baru | **2 — saksi 96 *wa-idhā* 3:119:9, saksi 97 *wa-idhā* 3:119:13 (DIKUNCI); saksi bebas berikutnya 98** |
| Halaman mushaf | **65 (BARU, dibuka 3:116)** |
| Rukuk | 53 (berlanjut; dibuka 3:110) |
| Rubʿ / hizb | 26 (berlanjut; dibuka 3:113; hizb 7) |
| Catatan kaki terakhir terverifikasi | no. 86 (3:13) |
| Bimas | GAGAL ke-24 (403 + shell Angular 4.999 byte) — 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Tafsir | Hamka 5/5, **Mishbah 5/5 (SEIMBANG — tidak ada ayat KOSONG)**, tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5 |
| F-334 | 0 8-gram bersama di kelima ayat; ringkas = Wajiz verbatim 5/5 |
| D-1472 | **154/154 strong** (149+5) |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah); tidak ada ayat-identik baru |
| Nomor D berikutnya | D-3931 |

## §2 — Standar edisi

Sama seperti dossier 3:111–115 dan seluruh seri Ali 'Imran (standar-korpus.md): teks Arab dari berkas Tanzil Uthmani v1.1 yang diunduh (SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — terverifikasi cocok sesi ini); morfologi QAC Leeds `wordmorphology.jsp` disilang Quran.com API v4 dan Bayna.co; terjemahan Kemenag 2019 dari bacaan langsung Bimas (GAGAL — lubang ke-24, lihat §3.4); Inggris Saheeh International (Quran.com resource 20); transliterasi SKB 1987; tafsir Hamka/Quraish Shihab/Kemenag diringkas kata-kata sendiri; **uraian kosong TIDAK BOLEH diisi dari tafsir lain**; qiraat selain Hafs seluruhnya DRAF; rasm Utsmani lapis utama, imla'i belum diputuskan; klasifikasi ẓarf per lokus dari halaman morfologi QAC; definisi token = token QAC; tanda waqf mandiri bukan token (D-62); **semua nomor lokus memakai penomoran kata QAC, BUKAN penomoran spasi-mentah**. Putusan validasi 2026-12-01 (standar-korpus.md §11) dipatuhi: A1 ʾ-l-h TAHAN DRAF (4 lokus pada rentang ini tetap DRAF, tidak diputus); A2 n-w-s TAHAN DRAF (tidak ada lokus n-w-s pada rentang ini); A11 cakupan ṣ-l-w (DRAF hanya lema *aṣ-ṣalāh* — tidak ada lokus ṣ-l-w pada rentang ini, tidak terpicu); B1 D-48 tetap KONFLIK; B2 tolak konsolidasi saksi ʿinda (diterapkan sebagai prinsip per-lokus — *wa-idhā* 3:119:9 dan 3:119:13 masing-masing mendapat nomor baru (DIKUNCI koordinator 2026-12-01; saksi 96, 97), bukan lokus saksi lama; lihat §4.9); B3 terima n-d-y untuk 2:171:12 (tidak ada lokus *nidāʾ* pada rentang ini); B4 *kullamā* TAHAN DRAF untuk 2:87:17/2:100:1 (tidak ada lokus *kullamā* pada rentang ini); B5 D-1509 TAHAN DRAF (saksi 29/30 *idh*/*fa-lammā* — tidak ada lokus *idh* pada rentang ini; lokus *idhā* 3:119:9/13 adalah kata yang berbeda dari *idh* dan mengikuti preseden saksi *idhā* 9 dan 26); C semua asbab TAHAN DRAF sampai verifikasi primer (dua klaim asbab baru pada rentang ini, lihat §5.8); F4 penilaian koordinator Juz 3 diterima, klausul f-ʾ-y MOOT (tidak ada lokus f-ʾ-y pada rentang ini); F5 F-334 DITERIMA sebagai temuan lab (ringkas = Wajiz verbatim 5/5 rentang ini — dengan 0 8-gram bersama, lihat §5.4); E8 ujaran malaikat 3:47 tetap TERBUKA. **Muqaddimah Juz 4 (10.644 kar) sudah tercatat di dossier 3:91–95** (standar-korpus.md §11, catatan koordinator — cetakan Al-Azhar memulai Juz 4 pada 3:92, mushaf standar pada 3:93) — **dirujuk ulang di sini (§5.1.2), jangan hitung ganda**. **Metode yang berlaku:** strong-normalizer D-1472 kupas "?", ’/', ".", '"', "!" di ujung (berulang, bersama spasi); pemeriksaan E8 case-insensitive ("malaikat" DAN "Malaikat"). **Makna lema-lemma dari 7 akar baru 3:101–105 (ʿ-ṣ-m, ḥ-b-l, ṣ-b-ḥ, sh-f-w, ḥ-f-r, n-q-dh, n-k-r) belum diputus** — tidak satu pun muncul pada rentang ini, tidak terpicu.

## §3 — Teks dan terjemahan

### §3.1 — Teks Arab (Tanzil, verbatim) dan hitungan token

Berkas Tanzil `hidden_files/tanzil/quran-uthmani-txt2.txt` terverifikasi SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (cocok) sebelum ekstraksi. Teks di bawah ini diekstrak programatis dari berkas itu, bukan disalin dari web.

**3:116** — إِنَّ ٱلَّذِينَ كَفَرُوا۟ لَن تُغْنِىَ عَنْهُمْ أَمْوَٰلُهُمْ وَلَآ أَوْلَٰدُهُم مِّنَ ٱللَّهِ شَيْـًٔا ۖ وَأُو۟لَٰٓئِكَ أَصْحَٰبُ ٱلنَّارِ ۚ هُمْ فِيهَا خَٰلِدُونَ

**3:117** — مَثَلُ مَا يُنفِقُونَ فِى هَٰذِهِ ٱلْحَيَوٰةِ ٱلدُّنْيَا كَمَثَلِ رِيحٍ فِيهَا صِرٌّ أَصَابَتْ حَرْثَ قَوْمٍ ظَلَمُوٓا۟ أَنفُسَهُمْ فَأَهْلَكَتْهُ ۚ وَمَا ظَلَمَهُمُ ٱللَّهُ وَلَٰكِنْ أَنفُسَهُمْ يَظْلِمُونَ

**3:118** — يَٰٓأَيُّهَا ٱلَّذِينَ ءَامَنُوا۟ لَا تَتَّخِذُوا۟ بِطَانَةً مِّن دُونِكُمْ لَا يَأْلُونَكُمْ خَبَالًا وَدُّوا۟ مَا عَنِتُّمْ قَدْ بَدَتِ ٱلْبَغْضَآءُ مِنْ أَفْوَٰهِهِمْ وَمَا تُخْفِى صُدُورُهُمْ أَكْبَرُ ۚ قَدْ بَيَّنَّا لَكُمُ ٱلْـَٔايَٰتِ ۖ إِن كُنتُمْ تَعْقِلُونَ

**3:119** — هَٰٓأَنتُمْ أُو۟لَآءِ تُحِبُّونَهُمْ وَلَا يُحِبُّونَكُمْ وَتُؤْمِنُونَ بِٱلْكِتَٰبِ كُلِّهِۦ وَإِذَا لَقُوكُمْ قَالُوٓا۟ ءَامَنَّا وَإِذَا خَلَوْا۟ عَضُّوا۟ عَلَيْكُمُ ٱلْأَنَامِلَ مِنَ ٱلْغَيْظِ ۚ قُلْ مُوتُوا۟ بِغَيْظِكُمْ ۗ إِنَّ ٱللَّهَ عَلِيمٌۢ بِذَاتِ ٱلصُّدُورِ

**3:120** — إِن تَمْسَسْكُمْ حَسَنَةٌ تَسُؤْهُمْ وَإِن تُصِبْكُمْ سَيِّئَةٌ يَفْرَحُوا۟ بِهَا ۖ وَإِن تَصْبِرُوا۟ وَتَتَّقُوا۟ لَا يَضُرُّكُمْ كَيْدُهُمْ شَيْـًٔا ۗ إِنَّ ٱللَّهَ بِمَا يَعْمَلُونَ مُحِيطٌ

| Ayat | Token | Karakter | Byte | SHA-256 |
|---|---|---|---|---|
| 3:116 | 18 | 165 | 311 | `2357fd87f49c44c52a3bee473df33d72189c6704cdd810de59f0d0bc1ca7480d` |
| 3:117 | 23 | 207 | 391 | `2a5c2f15c5b6f0d284764ac64eae5dc95ba5b99621a597f886bb1d975bc29e91` |
| 3:118 | 30 | 268 | 505 | `4d022f04fc829063c40006d29202e1446362f7969928cbcf78123bc6cd9748c1` |
| 3:119 | 27 | 270 | 512 | `9fcfac7fb69a670e065e025e1128327700fe30375c1839e47cdbffb40348d408` |
| 3:120 | 21 | 192 | 362 | `544f80c9ecc2aa85db3a5b2869f23a1f54eee451947319aff35dffd2c8ae076a` |

**Total rentang: 119 token** (18 + 23 + 30 + 27 + 21). **Kumulatif Surah 3 s.d. 3:120 = 2.069 token** (1.950 s.d. 3:115 + 119). **Kumulatif Juz 4 s.d. 3:120 = 492 token** (373 s.d. 3:115 + 119). **Total lab = 8.185 token + 29 kata Fatihah** (8.066 + 119). 3:118 ayat terpanjang rentang ini (30 token, 268 kar); 3:116 ayat terpendek rentang ini (18 token, 165 kar). Tanda mandiri rentang ini: 3:116 ۖ×1 (sesudah kata QAC #12) dan ۚ×1 (sesudah kata QAC #15), 3:117 ۚ×1 (sesudah kata QAC #17), 3:118 ۚ×1 (sesudah kata QAC #23) dan ۖ×1 (sesudah kata QAC #27), 3:119 ۚ×1 (sesudah kata QAC #19) dan ۗ×1 (sesudah kata QAC #22), 3:120 ۖ×1 (sesudah kata QAC #9) dan ۗ×1 (sesudah kata QAC #16) — total 9 tanda mandiri.

| Ayat | QAC | Token spasi mentah Tanzil | Tanda mandiri (bukan token) | Selisih QAC vs naif |
|---|---|---|---|---|
| 3:116 | 18 | 20 | 2 (ۖ×1, ۚ×1) | 0 |
| 3:117 | 23 | 24 | 1 (ۚ×1) | 0 |
| 3:118 | 30 | 32 | 2 (ۚ×1, ۖ×1) | 0 |
| 3:119 | 27 | 29 | 2 (ۚ×1, ۗ×1) | 0 |
| 3:120 | 21 | 23 | 2 (ۖ×1, ۗ×1) | 0 |
| **Total** | **119** | **128** | **9** | **0** |

Selisih token spasi mentah (128) vs QAC (119) = 9, sepenuhnya dijelaskan 9 tanda mandiri. QAC = kata berjenis `word` pada array `words` Quran.com API v4 (18/23/30/27/21 — kata berjenis `end` di akhir tiap ayat dikeluarkan, konvensi yang sama seperti rentang sebelumnya); Bayna.co (tombol sesudah gabung 18/23/30/27/21 = QAC 5/5 — lihat §3.8; pemecahan senyawa *yā-ayyuhā* 3:118 dan *hā-antum* 3:119 digabung kembali). Hitung naif atas seluruh Surah 3 s.d. 3:120: 2.193 token spasi − 120 tanda mandiri − 4 kata basmalah 3:1 (D-2086) = **2.069** — cocok dengan kumulatif (dihitung ulang sesi ini dari berkas Tanzil).

### §3.2 — Syaddah, tatweel, dan codepoint khusus (Tanzil)

**Syaddah 29; dagger-alif 13; waslah 15; maddah 8; sukun bundar U+06DF 14; hamzah-di-atas U+0654 3; tatweel 3; U+06E2 1; U+06E6 1; U+06E5 0; U+06E7 0; U+06ED 0; tanwin fathatan 4, dammatan 5, kasratan 2; sukun U+0652 65.** Per ayat (nomor kata = penomoran QAC — diverifikasi programatis dari berkas Tanzil, `analisis-teks-3-116-120-posisi.json`):

- **3:116** — syaddah 5 (kata QAC #1 `inna`, #2 `alladhīna`, #10 `mina`, #11 `l-lahi`, #15 `l-nāri`), dagger 5 (kata #7 `amwāluhum`, #9 `awlāduhum`, #13 `wa-ulāika`, #14 `aṣḥābu`, #18 `khālidūna`), waslah 3 (kata #2, #11, #15), maddah 2 (kata #8 `walā`, #13), sukun 9 (kata #5 `tugh'niya`, #6 `ʿanhum` ×2, #7 ×2, #9, #12 `shayan`, #14, #16 `hum`), **U+06DF 2 (kata #3 `kafarū`, #13)**, **U+0654 1 (kata #12 `shayan`)**, **tatweel 1 (kata #12)**, fathatan 1 (kata #12).
- **3:117** — syaddah 3 (kata #7 `l-dun'yā`, #11 `ṣirrun`, #20 `l-lahu`), dagger 3 (kata #5 `hādhihi`, #6 `l-ḥayati`, #21 `walākin`), waslah 3 (kata #6, #7, #20), maddah 1 (kata #15 `ẓalamū`), sukun 11 (kata #6, #7, #12 `aṣābat`, #13 `ḥartha`, #14 `qawmin`, #16 `anfusahum`, #17 `fa-ahlakathu` ×2, #21, #22, #23 `yaẓlimūna`), **U+06DF 1 (kata #15)**, dammatan 1 (kata #11), kasratan 2 (kata #9 `rīḥin`, #14).
- **3:118** — syaddah 8 (kata #1 `yāayyuhā`, #2 `alladhīna`, #5 `tattakhidhū`, #7 `min`, #12 `waddū`, #14 `ʿanittum`, #25 `bayyannā` ×2), dagger 3 (kata #1, #19 `afwāhihim`, #27 `l-āyāti`), waslah 3 (kata #2, #17 `l-baghḍāu`, #27), maddah 2 (kata #1, #17), sukun 17 (kata #8 `dūnikum`, #10 `yalūnakum` ×2, #14, #15 `qad`, #17 ×2, #18 `min`, #19 ×2, #21 `tukh'fī`, #22 `ṣudūruhum`, #23 `akbaru`, #24 `qad`, #27, #29 `kuntum`, #30 `taʿqilūna`), **U+06DF 3 (kata #3 `āmanū`, #5, #12)**, **U+0654 1 (kata #27 `l-āyāti`)**, **tatweel 1 (kata #27)**, fathatan 2 (kata #6 `biṭānatan`, #11 `khabālan`).
- **3:119** — syaddah 8 (kata #3 `tuḥibbūnahum`, #5 `yuḥibbūnakum`, #8 `kullihi`, #12 `āmannā`, #15 `ʿaḍḍū`, #23 `inna`, #24 `l-laha`, #27 `l-ṣudūri`), dagger 2 (kata #1 `hāantum`, #7 `bil-kitābi`), waslah 5 (kata #7, #17 `l-anāmila`, #19 `l-ghayẓi`, #24, #27), maddah 3 (kata #1, #2 `ulāi`, #11 `qālū`), sukun 14 (kata #1, #3, #5, #6 `watu'minūna`, #7, #10 `laqūkum`, #14 `khalaw`, #16 `ʿalaykumu`, #17, #19 ×2, #20 `qul`, #22 `bighayẓikum` ×2), **U+06DF 5 (kata #2, #11, #14, #15, #21 `mūtū`)**, **U+06E2 1 (kata #25 `ʿalīmun`)**, **U+06E6 1 (kata #8 `kullihi`)**, dammatan 1 (kata #25).
- **3:120** — syaddah 5 (kata #7 `sayyi-atun`, #12 `watattaqū`, #14 `yaḍurrukum`, #17 `inna`, #18 `l-laha`), waslah 1 (kata #18), sukun 14 (kata #2 `tamsaskum` ×3, #4 `tasu'hum` ×2, #6 `tuṣib'kum` ×2, #8 `yafraḥū`, #11 `taṣbirū`, #14, #15 `kayduhum` ×2, #16 `shayan`, #20 `yaʿmalūna`), **U+06DF 3 (kata #8, #11, #12)**, **U+0654 1 (kata #16 `shayan`)**, **tatweel 1 (kata #16)**, fathatan 1 (kata #16), dammatan 3 (kata #3 `ḥasanatun`, #7, #21 `muḥīṭun`).

**Tidak ada codepoint baru vs Surah 2** (himpunan codepoint rentang ini ⊆ himpunan Surah 2 — diverifikasi programatis atas seluruh 6.236 baris Tanzil). U+06D5 di teks Tanzil rentang ini = 0; **U+06D5 = 0 di seluruh berkas Tanzil** (dihitung ulang sesi ini). **Kumulatif Surah 3 s.d. 3:120 BERUBAH: U+06E2 22 → 23; U+06E6 18 → 19; U+0654 21 → 24; U+06E5 tetap 17; U+06E7 tetap 6; U+06ED tetap 1** (dari rentang sebelumnya). **Tatweel 3 di Tanzil rentang ini** (3:116 kata #12, 3:118 kata #27, 3:120 kata #16 — bandingkan §3.8: Quran.com menambah tatweel di atasnya).

### §3.3 — Transliterasi Latin Bimas — TIDAK TERSEDIA

Medan `latin` API Bimas untuk 3:116–120 **tidak dapat diperoleh sesi ini**: live re-fetch GAGAL (D-3864) dan tidak ada payload tersimpan untuk ayat-ayat ini. **Tidak ada latin yang dikutip di berkas ini.** Jangan isi dari Quran.com atau dari ingatan. Perlu pembacaan langsung ulang (live browser) seperti D-2106.

### §3.4 — Terjemahan Kemenag Edisi Penyempurnaan 2019 — TIDAK TERSEDIA

Medan `translation` API Bimas untuk 3:116–120 **tidak dapat diperoleh sesi ini** (alasan yang sama, D-3864). **Tidak ada terjemahan 2019 yang dikutip di berkas ini — baik verbatim maupun parafrasa.** Perbandingan redaksi §3.7 di bawah ini hanya memuat R33 dan pra-2019; kolom 2019 dikosongkan dengan sengaja dan ditandai TIDAK TERSEDIA. Perlu pembacaan langsung ulang (live browser).

### §3.5 — Catatan kaki Bimas — TIDAK DIKETAHUI

Apakah ada catatan kaki Kemenag di 3:116–120 **tidak diketahui sesi ini** (Bimas tidak terbaca; tidak ada payload). **Jangan tulis "tidak ada catatan kaki"** — itu klaim yang belum terverifikasi. Nomor catatan kaki terakhir yang terverifikasi tetap **no. 86 (3:13)**.

### §3.6 — Terjemahan Inggris — Saheeh International (Quran.com API v4, resource 20)

#### QS 3:116

Indeed, those who disbelieve - never will their wealth or their children avail them against Allāh at all, and those are the companions of the Fire; they will abide therein eternally.

#### QS 3:117

The example of what they spend in this worldly life is like that of a wind containing frost which strikes the harvest of a people who have wronged themselves [i.e., sinned] and destroys it. And Allāh has not wronged them, but they wrong themselves.

#### QS 3:118

O you who have believed, do not take as intimates those other than yourselves [i.e., believers], for they will not spare you [any] ruin. They wish you would have hardship. Hatred has already appeared from their mouths, and what their breasts conceal is greater. We have certainly made clear to you the signs, if you will use reason.

#### QS 3:119

Here you are loving them but they are not loving you, while you believe in the Scripture - all of it.<sup foot_note=196073>1</sup> And when they meet you, they say, "We believe." But when they are alone, they bite their fingertips at you in rage. Say, "Die in your rage. Indeed, Allāh is Knowing of that within the breasts."

#### QS 3:120

If good touches you, it distresses them; but if harm strikes you, they rejoice at it. And if you are patient and fear Allāh, their plot will not harm you at all. Indeed, Allāh is encompassing of what they do.

`<sup>` pada Saheeh: **3:119 = 1, ayat lain 0**. Petik ganda `"` Saheeh: **3:119 = 4, ayat lain 0**. U+00AD (soft hyphen) = 0 pada kelima Saheeh (diperiksa atas payload JSON mentah). **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi** di 3:47–3:120 (TERBUKA) — tidak satu pun sebutan "malaikat"/"Jibril" pada rentang ini (lihat §5.7). **Tim tafsir yang memutus** status ujaran 3:47.

### §3.7 — Perbandingan redaksi: 2019 (TIDAK TERSEDIA) vs Quran.com resource 33 vs pra-2019

Resource 33 (R33) adalah redaksi ketiga, bukan saksi 2019. Teks R33 diambil verbatim dari payload API Quran.com v4; pra-2019 dari AlQuranCloud edisi `id.indonesian`. **Kolom 2019 dikosongkan dengan sengaja (TIDAK TERSEDIA — D-3864).**

- **3:116** — 2019: TIDAK TERSEDIA. / R33: 'Sesungguhnya orang-orang kafir, baik harta maupun anak-anak mereka, sedikit pun tidak dapat menolak azab Allah. Mereka itu penghuni neraka, (dan) mereka kekal di dalamnya.' / pra-2019: 'Sesungguhnya orang-orang yang kafir baik harta mereka maupun anak-anak mereka, sekali-kali tidak dapat menolak azab Allah dari mereka sedikitpun. Dan mereka adalah penghuni neraka; mereka kekal di dalamnya.'
- **3:117** — 2019: TIDAK TERSEDIA. / R33: 'Perumpamaan harta yang mereka infakkan di dalam kehidupan dunia ini, ibarat angin yang mengandung hawa yang sangat dingin, yang menimpa tanaman (milik) suatu kaum yang menzalimi diri sendiri, lalu angin itu merusaknya. Allah tidak menzalimi mereka, tetapi mereka yang menzalimi diri sendiri.' / pra-2019: 'Perumpamaan harta yang mereka nafkahkan di dalam kehidupan dunia ini, adalah seperti perumpamaan angin yang mengandung hawa yang sangat dingin, yang menimpa tanaman kaum yang menganiaya diri sendiri, lalu angin itu merusaknya. Allah tidak menganiaya mereka, akan tetapi merekalah yang menganiaya diri mereka sendiri.'
- **3:118** — 2019: TIDAK TERSEDIA. / R33: 'Wahai orang-orang yang beriman! Janganlah kamu menjadikan teman orang-orang yang di luar kalanganmu (seagama) sebagai teman kepercayaanmu, (karena) mereka tidak henti-hentinya menyusahkan kamu. Mereka mengharapkan kehancuranmu. Sungguh, telah nyata kebencian dari mulut mereka, dan apa yang tersembunyi di hati mereka lebih jahat. Sungguh, telah Kami terangkan kepadamu ayat-ayat (Kami), jika kamu mengerti.' / pra-2019: 'Hai orang-orang yang beriman, janganlah kamu ambil menjadi teman kepercayaanmu orang-orang yang, di luar kalanganmu (karena) mereka tidak henti-hentinya (menimbulkan) kemudharatan bagimu. Mereka menyukai apa yang menyusahkan kamu. Telah nyata kebencian dari mulut mereka, dan apa yang disembunyikan oleh hati mereka adalah lebih besar lagi. Sungguh telah Kami terangkan kepadamu ayat-ayat (Kami), jika kamu memahaminya.'
- **3:119** — 2019: TIDAK TERSEDIA. / R33: 'Beginilah kamu! Kamu menyukai mereka, padahal mereka tidak menyukaimu, dan kamu beriman kepada semua kitab. Apabila mereka berjumpa denganmu, mereka berkata, "Kami beriman," dan apabila mereka menyendiri, mereka menggigit ujung jari karena marah dan benci kepadamu. Katakanlah, "Matilah kamu karena kemarahanmu itu!" Sungguh, Allah Maha Mengetahui segala isi hati.' / pra-2019: 'Beginilah kamu, kamu menyukai mereka, padahal mereka tidak menyukai kamu, dan kamu beriman kepada kitab-kitab semuanya. Apabila mereka menjumpai kamu, mereka berkata "Kami beriman", dan apabila mereka menyendiri, mereka menggigit ujung jari antaran marah bercampur benci terhadap kamu. Katakanlah (kepada mereka): "Matilah kamu karena kemarahanmu itu". Sesungguhnya Allah mengetahui segala isi hati.'
- **3:120** — 2019: TIDAK TERSEDIA. / R33: 'Jika kamu memperoleh kebaikan, (niscaya) mereka bersedih hati, tetapi jika kamu tertimpa bencana, mereka bergembira karenanya. Jika kamu bersabar dan bertakwa, tipu daya mereka tidak akan menyusahkan kamu sedikit pun. Sungguh, Allah Maha Meliputi segala apa yang mereka kerjakan.' / pra-2019: 'Jika kamu memperoleh kebaikan, niscaya mereka bersedih hati, tetapi Jika kamu mendapat bencana, mereka bergembira karenanya. Jika kamu bersabar dan bertakwa, niscaya tipu daya mereka sedikitpun tidak mendatangkan kemudharatan kepadamu. Sesungguhnya Allah mengetahui segala apa yang mereka kerjakan.'

Penanda catatan kaki inline R33: **0 di kelima ayat**. Petik ganda `"` R33: **3:119 = 4, ayat lain 0**; pra-2019: **3:119 = 4, ayat lain 0**. U+00AD = 0 di semua teks R33 dan pra-2019 rentang ini (diperiksa dari JSON mentah — tidak perlu pembersihan). Catatan redaksi lain: pra-2019 3:116 memakai "sekali-kali tidak dapat menolak azab Allah dari mereka sedikitpun" (R33: "sedikit pun tidak dapat menolak azab Allah"); pra-2019 3:117 memakai "menafkahkan" + "menganiaya diri sendiri" (R33: "menginfakkan" + "menzalimi diri sendiri"); pra-2019 3:118 memakai "Hai orang-orang yang beriman" + "jika kamu memahaminya" (R33: "Wahai orang-orang yang beriman!" + "jika kamu mengerti"); pra-2019 3:119 memakai "antaran marah bercampur benci" — ejaan "antaran" apa adanya dari payload — dan "Katakanlah (kepada mereka)" (R33: "karena marah dan benci kepadamu" dan "Katakanlah"); pra-2019 3:120 memakai "tetapi Jika" — huruf "J" besar apa adanya dari payload — + "sedikitpun tidak mendatangkan kemudharatan" (R33: "tidak akan menyusahkan kamu sedikit pun").

### §3.8 — Quran.com API v4 dan Bayna.co

#### (a) Quran.com `text_uthmani` (teks Arab)

| Ayat | Tanzil (kar) | QC (kar) | Sama strict? | Tatweel QC di atas Tanzil | Catatan |
|---|---|---|---|---|---|
| 3:116 | 165 | 169 | TIDAK | kata #9, #13, #14, #18 | 4 tatweel tambahan; QC total 5 vs Tanzil 1 |
| 3:117 | 207 | 209 | TIDAK | kata #5, #21 | 2 tatweel tambahan; QC total 2 vs Tanzil 0 |
| 3:118 | 268 | 271 | TIDAK | kata #1, #27 (QC: 2 tatweel pada kata #27; Tanzil: 1) | 2 tatweel tambahan; QC total 3 vs Tanzil 1 |
| 3:119 | 270 | 272 | TIDAK | kata #1, #7 | 2 tatweel tambahan; QC total 2 vs Tanzil 0 |
| 3:120 | 192 | 192 | YA | — | identik; QC total 1 = Tanzil 1 (kata #16 `shayan`) |
| **Total** | **1.102** | **1.113** | **1/5 strict; 5/5 sesudah strip tatweel** | **10** | QC total tatweel 13 vs Tanzil 3 |

Perbandingan ketat (`strip tatweel`): 3:116 = 4 tatweel; 3:117 = 2 tatweel; 3:118 = 2 tatweel (kata #1 +1, kata #27 +1); 3:119 = 2 tatweel; 3:120 = 0 tatweel. Seri Surah 3 hingga 3:120: 27/120 (26/115 + 1/5). Seluruh perbedaan QC vs Tanzil rentang ini adalah tatweel; selain itu byte-identik (diperiksa dari JSON mentah, kata-per-kata). Waqf Quran.com = Tanzil 5/5. `words` array `word` counts = QAC 18/23/30/27/21.

**Analisis tatweel Quran.com vs Tanzil (per kata, dari JSON mentah — `text_uthmani` tingkat ayat vs Tanzil):**

- **3:116** — QC tatweel 5 vs Tanzil 1 (tambahan 4: kata #9 `awlāduhum` QC `أَوْلَـٰدُهُم` — tatweel 1× sesudah `ل` pertama; kata #13 `wa-ulāika` QC `وَأُو۟لَـٰٓئِكَ` — tatweel 1×; kata #14 `aṣḥābu` QC `أَصْحَـٰبُ` — tatweel 1×; kata #18 `khālidūna` QC `خَـٰلِدُونَ` — tatweel 1×). Kata #12 `shayan` sama di kedua sumber (tatweel 1×).
- **3:117** — QC tatweel 2 vs Tanzil 0 (tambahan 2: kata #5 `hādhihi` QC `هَـٰذِهِ` — tatweel 1×; kata #21 `walākin` QC `وَلَـٰكِنْ` — tatweel 1×).
- **3:118** — QC tatweel 3 vs Tanzil 1 (tambahan 2: kata #1 `yāayyuhā` QC `يَـٰٓأَيُّهَا` — tatweel 1×; kata #27 `l-āyāti` QC `ٱلْـَٔايَـٰتِ` — tatweel 2×, Tanzil 1×).
- **3:119** — QC tatweel 2 vs Tanzil 0 (tambahan 2: kata #1 `hāantum` QC `هَـٰٓأَنتُمْ` — tatweel 1×; kata #7 `bil-kitābi` QC `بِٱلْكِتَـٰبِ` — tatweel 1×).
- **3:120** — QC tatweel 1 vs Tanzil 1 (kata #16 `shayan` — sama di kedua sumber; strict-identik).

**Pola:** semua 10 tatweel tambahan QC jatuh pada kata yang mengandung dagger-alif (U+0670) — konsisten dengan pola rentang-rentang sebelumnya (QC menyisipkan tatweel sebelum dagger-alif).

#### (b) AlQuranCloud `quran-uthmani` (teks Arab)

| Ayat | Sama strict? | Selisih vs Tanzil |
|---|---|---|
| 3:116 | TIDAK | **U+06ED ×1** (kata #12 `shayʾan` — U+06ED setelah fathatan) |
| 3:117 | TIDAK | **U+06E2 ×2** (kata #9 `rīḥin`, kata #14 `qawmin` — U+06E2 setelah kasratan) |
| 3:118 | TIDAK | **U+06ED ×2** (kata #6 `biṭānatan`, kata #11 `khabālan` — U+06ED setelah fathatan) + **substitusi** kata #27 `l-āyāti` (Tanzil `ٱلْـَٔايَٰتِ` tatweel+U+0654 vs AQC `ٱلْءَايَٰتِ` hamzah U+0621 sendiri) |
| 3:119 | YA | identik |
| 3:120 | TIDAK | **U+06ED ×3** (kata #3 `ḥasanatun`, kata #7 `sayyiʾatun`, kata #21 `muḥīṭun` — U+06ED setelah dammatan) |

**AlQuranCloud `quran-uthmani` 1/5** (hanya 3:119 identik). Waqf AQC = Tanzil 5/5. **Pola AQC U+06ED/U+06E2 muncul kembali** (lihat dossier 3:111–115 §3.8).

#### (c) Bayna.co — 200

Tombol mentah: 3:116 = 18, 3:117 = 23, 3:118 = 31, 3:119 = 28, 3:120 = 21. **Sesudah gabung senyawa: 18/23/30/27/21 = QAC 5/5** — *yā-ayyuhā* 3:118 (Bayna memecah `يَٰٓ` + `أَيُّهَا`) dan *hā-antum* 3:119 (Bayna memecah `هَٰٓ` + `أَنتُمْ`) digabung kembali. **0 `data-r` mismatch vs QAC; 0 Bayna-r pada lokus tanpa-akar QAC.** Waqf Bayna = Tanzil 5/5.

#### (d) Saheeh International — per ayat

| Ayat | Karakter | `<sup>` | Petik `"` | U+00AD |
|---|---|---|---|---|
| 3:116 | 182 | 0 | 0 | 0 |
| 3:117 | 248 | 0 | 0 | 0 |
| 3:118 | 332 | 0 | 0 | 0 |
| 3:119 | 324 | 1 | 4 | 0 |
| 3:120 | 208 | 0 | 0 | 0 |

#### (e) Quran.com resource 33 (R33) — per ayat

| Ayat | Karakter | `<sup>` | Petik `"` | U+00AD |
|---|---|---|---|---|
| 3:116 | 171 | 0 | 0 | 0 |
| 3:117 | 291 | 0 | 0 | 0 |
| 3:118 | 407 | 0 | 0 | 0 |
| 3:119 | 364 | 0 | 4 | 0 |
| 3:120 | 279 | 0 | 0 | 0 |

#### (f) Batas mushaf

| Batas | Ayat dibuka | Status rentang ini |
|---|---|---|
| Halaman | **65 dibuka 3:116** | **BARU** (QC `page_number` + AQC `page` sepakat: 65 untuk 3:116–120; rentang sebelumnya halaman 64) |
| Rukuk | 53 (dibuka 3:110) | berlanjut |
| Rubʿ | 26 (dibuka 3:113) | berlanjut |
| Juz | 4 (dibuka 3:93) | berlanjut |
| Hizb | 7 | berlanjut |

**Waqf kumulatif Tanzil s.d. 3:120 = 610** (ۖ197/ۗ160/ۚ214/ۙ6/ۘ4/ۛ4/۞25; delta rentang ini ۖ+3, ۗ+2, ۚ+4, ۞+0). **Surah 3 saja s.d. 3:120 = 120** (ۖ36/ۗ43/ۚ35/۞6).

## §4 — Anotasi morfologi (QAC)

**119/119 halaman morfologi QAC Leeds (`wordmorphology.jsp`) berhasil di-fetch (HTTP 200, tidak ada halaman error).** Semua baris memiliki head + tokenline. **Status kolom: T = TERVALIDASI, D = DRAF, F = fungsi (tanpa akar).** Akar 0-hit (akar baru rentang ini) ditandai **BARU**. **Komposisi rentang: 77 berkonten (71 T + 6 D) + 42 fungsi + 0 nama diri = 119.** Lokus DRAF: ʾ-l-h ×4 (3:116:11, 3:117:20, 3:119:24, 3:120:18), n-w-r ×1 (3:116:15), dh-w-y ×1 (3:119:26). **Tidak ada nama diri pada rentang ini.** *yā-ayyuhā* 3:118:1 → fungsi, tanpa akar (preseden 2:104:1, dossier-al-baqarah-2-101-105.md). *hā-antum* 3:119:1 → fungsi (VOC + PRON, tanpa akar QAC). *bidhāti* 3:119:26 → berkonten DRAF di bawah dh-w-y (QAC tanpa akar; preseden *dhū* 2:105:23 dan 3:4:17, dossier 3:1-5; "QAC tanpa akar, preseden 2:105:23; dh-w-y hanya dugaan kamus" — lihat §4.8).

### §4.1 — QS 3:116 (18 token: 9 berkonten — 7 T + 2 D — + 9 fungsi)

| Lokus | Kata (Tanzil) | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:116:1 | إِنَّ | inna | ACC — partikel nasb | — | F |
| 3:116:2 | ٱلَّذِينَ | alladhīna | REL — pronomina relatif mask. jamak | — | F |
| 3:116:3 | كَفَرُوا۟ | kafarū | V — perfect 3mpl + PRON subjek | k-f-r | T |
| 3:116:4 | لَن | lan | NEG — partikel nafi | — | F |
| 3:116:5 | تُغْنِىَ | tugh'niya | V — imperfect 3fsg (IV) subjunctive | gh-n-y | T |
| 3:116:6 | عَنْهُمْ | ʿanhum | P + PRON objek 3mpl | — | F |
| 3:116:7 | أَمْوَٰلُهُمْ | amwāluhum | N — nominatif mask. jamak + PRON posesif 3mpl | m-w-l | T |
| 3:116:8 | وَلَآ | walā | CONJ wa + NEG | — | F |
| 3:116:9 | أَوْلَٰدُهُم | awlāduhum | N — nominatif mask. jamak + PRON posesif 3mpl | w-l-d | T |
| 3:116:10 | مِّنَ | mina | P — preposisi | — | F |
| 3:116:11 | ٱللَّهِ | l-lahi | PN — proper noun genitif (Allah) | ʾ-l-h | D |
| 3:116:12 | شَيْـًٔا | shayan | N — akusatif mask. indefinit | sh-y-ʾ | T |
| 3:116:13 | وَأُو۟لَٰٓئِكَ | wa-ulāika | REM + DEM — pronomina demonstratif jamak | — | F |
| 3:116:14 | أَصْحَٰبُ | aṣḥābu | N — nominatif mask. jamak | ṣ-ḥ-b | T |
| 3:116:15 | ٱلنَّارِ | l-nāri | N — genitif fem. | n-w-r | D |
| 3:116:16 | هُمْ | hum | PRON — personal 3mpl | — | F |
| 3:116:17 | فِيهَا | fīhā | P + PRON objek 3fsg | — | F |
| 3:116:18 | خَٰلِدُونَ | khālidūna | N — nominatif mask. jamak active participle | kh-l-d | T |

### §4.2 — QS 3:117 (23 token: 17 berkonten — 16 T + 1 D — + 6 fungsi)

| Lokus | Kata (Tanzil) | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:117:1 | مَثَلُ | mathalu | N — nominatif mask. | m-th-l | T |
| 3:117:2 | مَا | mā | REL — pronomina relatif | — | F |
| 3:117:3 | يُنفِقُونَ | yunfiqūna | V — imperfect 3mpl (IV) + PRON subjek | n-f-q | T |
| 3:117:4 | فِى | fī | P — preposisi | — | F |
| 3:117:5 | هَٰذِهِ | hādhihi | DEM — demonstratif fem. sg. | — | F |
| 3:117:6 | ٱلْحَيَوٰةِ | l-ḥayati | N — genitif fem. | ḥ-y-y | T |
| 3:117:7 | ٱلدُّنْيَا | l-dun'yā | ADJ — genitif fem. sg. | d-n-w | T |
| 3:117:8 | كَمَثَلِ | kamathali | P ka + N — genitif mask. | m-th-l | T |
| 3:117:9 | رِيحٍ | rīḥin | N — genitif fem. indefinit | r-w-ḥ | T |
| 3:117:10 | فِيهَا | fīhā | P + PRON objek 3fsg | — | F |
| 3:117:11 | صِرٌّ | ṣirrun | N — nominatif mask. indefinit | ṣ-r-r | T **BARU** |
| 3:117:12 | أَصَابَتْ | aṣābat | V — perfect 3fsg (IV) | ṣ-w-b | T |
| 3:117:13 | حَرْثَ | ḥartha | N — akusatif mask. | ḥ-r-th | T |
| 3:117:14 | قَوْمٍ | qawmin | N — genitif mask. indefinit | q-w-m | T |
| 3:117:15 | ظَلَمُوٓا۟ | ẓalamū | V — perfect 3mpl + PRON subjek | ẓ-l-m | T |
| 3:117:16 | أَنفُسَهُمْ | anfusahum | N — akusatif fem. jamak + PRON posesif 3mpl | n-f-s | T |
| 3:117:17 | فَأَهْلَكَتْهُ | fa-ahlakathu | CONJ fa + V — perfect 3fsg (IV) + PRON objek 3msg | h-l-k | T |
| 3:117:18 | وَمَا | wamā | REM + NEG | — | F |
| 3:117:19 | ظَلَمَهُمُ | ẓalamahumu | V — perfect 3msg + PRON objek 3mpl | ẓ-l-m | T |
| 3:117:20 | ٱللَّهُ | l-lahu | PN — proper noun nominatif (Allah) | ʾ-l-h | D |
| 3:117:21 | وَلَٰكِنْ | walākin | REM + AMD — partikel istidrak | — | F |
| 3:117:22 | أَنفُسَهُمْ | anfusahum | N — akusatif fem. jamak + PRON posesif 3mpl | n-f-s | T |
| 3:117:23 | يَظْلِمُونَ | yaẓlimūna | V — imperfect 3mpl + PRON subjek | ẓ-l-m | T |

### §4.3 — QS 3:118 (30 token: 18 berkonten — 18 T + 0 D — + 12 fungsi)

| Lokus | Kata (Tanzil) | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:118:1 | يَٰٓأَيُّهَا | yāayyuhā | VOC ya + N — nominatif (panggilan) | — | F |
| 3:118:2 | ٱلَّذِينَ | alladhīna | REL — pronomina relatif mask. jamak | — | F |
| 3:118:3 | ءَامَنُوا۟ | āmanū | V — perfect 3mpl (IV) + PRON subjek | ʾ-m-n | T |
| 3:118:4 | لَا | lā | PRO — partikel larangan | — | F |
| 3:118:5 | تَتَّخِذُوا۟ | tattakhidhū | V — imperfect 2mpl (VIII) jussive + PRON subjek | ʾ-kh-dh | T |
| 3:118:6 | بِطَانَةً | biṭānatan | N — akusatif fem. indefinit | b-ṭ-n | T |
| 3:118:7 | مِّن | min | P — preposisi | — | F |
| 3:118:8 | دُونِكُمْ | dūnikum | N — genitif + PRON posesif 2mpl | d-w-n | T |
| 3:118:9 | لَا | lā | NEG — partikel nafi | — | F |
| 3:118:10 | يَأْلُونَكُمْ | yalūnakum | V — imperfect 3mpl + PRON subjek + PRON objek 2mpl | ʾ-l-w | T |
| 3:118:11 | خَبَالًا | khabālan | N — akusatif mask. indefinit | kh-b-l | T **BARU** |
| 3:118:12 | وَدُّوا۟ | waddū | V — perfect 3mpl + PRON subjek | w-d-d | T |
| 3:118:13 | مَا | mā | SUB — konjungsi subordinatif | — | F |
| 3:118:14 | عَنِتُّمْ | ʿanittum | V — perfect 2mpl + PRON subjek | ʿ-n-t | T |
| 3:118:15 | قَدْ | qad | CERT — partikel tahqiq | — | F |
| 3:118:16 | بَدَتِ | badati | V — perfect 3fsg | b-d-w | T |
| 3:118:17 | ٱلْبَغْضَآءُ | l-baghḍāu | N — nominatif fem. | b-gh-ḍ | T **BARU** |
| 3:118:18 | مِنْ | min | P — preposisi | — | F |
| 3:118:19 | أَفْوَٰهِهِمْ | afwāhihim | N — genitif mask. jamak + PRON posesif 3mpl | f-w-h | T **BARU** |
| 3:118:20 | وَمَا | wamā | REM + REL | — | F |
| 3:118:21 | تُخْفِى | tukh'fī | V — imperfect 3fsg (IV) | kh-f-y | T |
| 3:118:22 | صُدُورُهُمْ | ṣudūruhum | N — nominatif mask. jamak + PRON posesif 3mpl | ṣ-d-r | T |
| 3:118:23 | أَكْبَرُ | akbaru | N — nominatif mask. sg. (elatif) | k-b-r | T |
| 3:118:24 | قَدْ | qad | CERT — partikel tahqiq | — | F |
| 3:118:25 | بَيَّنَّا | bayyannā | V — perfect 1pl (II) + PRON subjek | b-y-n | T |
| 3:118:26 | لَكُمُ | lakumu | P lām + PRON personal 2mpl | — | F |
| 3:118:27 | ٱلْـَٔايَٰتِ | l-āyāti | N — akusatif fem. jamak | ʾ-y-y | T |
| 3:118:28 | إِن | in | COND — partikel syarat | — | F |
| 3:118:29 | كُنتُمْ | kuntum | V — perfect 2mpl + PRON subjek | k-w-n | T |
| 3:118:30 | تَعْقِلُونَ | taʿqilūna | V — imperfect 2mpl + PRON subjek | ʿ-q-l | T |

### §4.4 — QS 3:119 (27 token: 19 berkonten — 17 T + 2 D — + 8 fungsi)

| Lokus | Kata (Tanzil) | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:119:1 | هَٰٓأَنتُمْ | hāantum | VOC ha + PRON personal 2mpl | — | F |
| 3:119:2 | أُو۟لَآءِ | ulāi | REL — pronomina relatif mask. jamak | — | F |
| 3:119:3 | تُحِبُّونَهُمْ | tuḥibbūnahum | V — imperfect 2mpl (IV) + PRON subjek + PRON objek 3mpl | ḥ-b-b | T |
| 3:119:4 | وَلَا | walā | CONJ wa + NEG | — | F |
| 3:119:5 | يُحِبُّونَكُمْ | yuḥibbūnakum | V — imperfect 3mpl (IV) + PRON subjek + PRON objek 2mpl | ḥ-b-b | T |
| 3:119:6 | وَتُؤْمِنُونَ | watu'minūna | CONJ wa + V — imperfect 2mpl (IV) + PRON subjek | ʾ-m-n | T |
| 3:119:7 | بِٱلْكِتَٰبِ | bil-kitābi | P bi + N — genitif mask. | k-t-b | T |
| 3:119:8 | كُلِّهِۦ | kullihi | N — genitif mask. + PRON posesif 3msg | k-l-l | T |
| 3:119:9 | وَإِذَا | wa-idhā | REM + T — adverb waktu | — | F **(saksi 96 — DIKUNCI, §4.9)** |
| 3:119:10 | لَقُوكُمْ | laqūkum | V — perfect 3mpl + PRON subjek + PRON objek 2mpl | l-q-y | T |
| 3:119:11 | قَالُوٓا۟ | qālū | V — perfect 3mpl + PRON subjek | q-w-l | T |
| 3:119:12 | ءَامَنَّا | āmannā | V — perfect 1pl (IV) + PRON subjek | ʾ-m-n | T |
| 3:119:13 | وَإِذَا | wa-idhā | CONJ wa + T — adverb waktu | — | F **(saksi 97 — DIKUNCI, §4.9)** |
| 3:119:14 | خَلَوْا۟ | khalaw | V — perfect 3mpl + PRON subjek | kh-l-w | T |
| 3:119:15 | عَضُّوا۟ | ʿaḍḍū | V — perfect 3mpl + PRON subjek | ʿ-ḍ-ḍ | T **BARU** |
| 3:119:16 | عَلَيْكُمُ | ʿalaykumu | P + PRON objek 2mpl | — | F |
| 3:119:17 | ٱلْأَنَامِلَ | l-anāmila | N — akusatif mask. jamak | n-m-l | T **BARU** |
| 3:119:18 | مِنَ | mina | P — preposisi | — | F |
| 3:119:19 | ٱلْغَيْظِ | l-ghayẓi | N — genitif mask. | gh-y-ẓ | T **BARU** |
| 3:119:20 | قُلْ | qul | V — imperatif 2msg | q-w-l | T |
| 3:119:21 | مُوتُوا۟ | mūtū | V — imperatif 2mpl + PRON subjek | m-w-t | T |
| 3:119:22 | بِغَيْظِكُمْ | bighayẓikum | P bi + N — genitif mask. + PRON posesif 2mpl | gh-y-ẓ | T **BARU** |
| 3:119:23 | إِنَّ | inna | ACC — partikel nasb | — | F |
| 3:119:24 | ٱللَّهَ | l-laha | PN — proper noun akusatif (Allah) | ʾ-l-h | D |
| 3:119:25 | عَلِيمٌۢ | ʿalīmun | N — nominatif mask. sg. indefinit | ʿ-l-m | T |
| 3:119:26 | بِذَاتِ | bidhāti | P bi + N — genitif fem. sg. | dh-w-y | D |
| 3:119:27 | ٱلصُّدُورِ | l-ṣudūri | N — genitif mask. jamak | ṣ-d-r | T |

### §4.5 — QS 3:120 (21 token: 14 berkonten — 13 T + 1 D — + 7 fungsi)

| Lokus | Kata (Tanzil) | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:120:1 | إِن | in | COND — partikel syarat | — | F |
| 3:120:2 | تَمْسَسْكُمْ | tamsaskum | V — imperfect 2msg jussive + PRON objek 2mpl | m-s-s | T |
| 3:120:3 | حَسَنَةٌ | ḥasanatun | N — nominatif fem. indefinit | ḥ-s-n | T |
| 3:120:4 | تَسُؤْهُمْ | tasu'hum | V — imperfect 3fsg jussive + PRON objek 3mpl | s-w-ʾ | T |
| 3:120:5 | وَإِن | wa-in | CONJ wa + COND | — | F |
| 3:120:6 | تُصِبْكُمْ | tuṣib'kum | V — imperfect 2msg (IV) jussive + PRON objek 2mpl | ṣ-w-b | T |
| 3:120:7 | سَيِّئَةٌ | sayyi-atun | N — nominatif fem. indefinit | s-w-ʾ | T |
| 3:120:8 | يَفْرَحُوا۟ | yafraḥū | V — imperfect 3mpl jussive + PRON subjek | f-r-ḥ | T **BARU** |
| 3:120:9 | بِهَا | bihā | P bi + PRON personal 3fsg | — | F |
| 3:120:10 | وَإِن | wa-in | CONJ wa + COND | — | F |
| 3:120:11 | تَصْبِرُوا۟ | taṣbirū | V — imperfect 2mpl jussive + PRON subjek | ṣ-b-r | T |
| 3:120:12 | وَتَتَّقُوا۟ | watattaqū | CONJ wa + V — imperfect 2mpl (VIII) jussive + PRON subjek | w-q-y | T |
| 3:120:13 | لَا | lā | NEG — partikel nafi | — | F |
| 3:120:14 | يَضُرُّكُمْ | yaḍurrukum | V — imperfect 3msg + PRON objek 2mpl | ḍ-r-r | T |
| 3:120:15 | كَيْدُهُمْ | kayduhum | N — nominatif mask. + PRON posesif 3mpl | k-y-d | T **BARU** |
| 3:120:16 | شَيْـًٔا | shayan | N — akusatif mask. indefinit | sh-y-ʾ | T |
| 3:120:17 | إِنَّ | inna | ACC — partikel nasb | — | F |
| 3:120:18 | ٱللَّهَ | l-laha | PN — proper noun akusatif (Allah) | ʾ-l-h | D |
| 3:120:19 | بِمَا | bimā | P bi + REL | — | F |
| 3:120:20 | يَعْمَلُونَ | yaʿmalūna | V — imperfect 3mpl + PRON subjek | ʿ-m-l | T |
| 3:120:21 | مُحِيطٌ | muḥīṭun | N — nominatif mask. indefinit (IV) active participle | ḥ-w-ṭ | T |

### §4.6 — Rekap akar rentang (61 akar, 62 lema)

Diurutkan menurut kemunculan pertama. **BARU** = akar baru lab (0-hit pola eksak `| akar |` atas 591 berkas `.md` di `hidden_files`, diverifikasi jalur 2/3 — lihat §4.7). Lema ditulis dalam transliterasi SKB 1987.

| # | Akar | Lema | Lokus (rentang ini) | Status |
|---|---|---|---|---|
| 1 | k-f-r | kafara | 3:116:3 | T |
| 2 | gh-n-y | aghnā | 3:116:5 | T |
| 3 | m-w-l | māl | 3:116:7 | T |
| 4 | w-l-d | walad | 3:116:9 | T |
| 5 | ʾ-l-h | Allāh | 3:116:11, 3:117:20, 3:119:24, 3:120:18 | D |
| 6 | sh-y-ʾ | shayʾ | 3:116:12, 3:120:16 | T |
| 7 | ṣ-ḥ-b | ṣāḥib | 3:116:14 | T |
| 8 | n-w-r | nār | 3:116:15 | D |
| 9 | kh-l-d | khālid | 3:116:18 | T |
| 10 | m-th-l | mathal | 3:117:1, 3:117:8 | T |
| 11 | n-f-q | anfaqa | 3:117:3 | T |
| 12 | ḥ-y-y | ḥayāh | 3:117:6 | T |
| 13 | d-n-w | dunyā | 3:117:7 | T |
| 14 | r-w-ḥ | rīḥ | 3:117:9 | T |
| 15 | ṣ-r-r | ṣirr | 3:117:11 | T **BARU** |
| 16 | ṣ-w-b | aṣāba | 3:117:12, 3:120:6 | T |
| 17 | ḥ-r-th | ḥarth | 3:117:13 | T |
| 18 | q-w-m | qawm | 3:117:14 | T |
| 19 | ẓ-l-m | ẓalama | 3:117:15, 3:117:19, 3:117:23 | T |
| 20 | n-f-s | nafs | 3:117:16, 3:117:22 | T |
| 21 | h-l-k | ahlaka | 3:117:17 | T |
| 22 | ʾ-m-n | āmana | 3:118:3, 3:119:6, 3:119:12 | T |
| 23 | ʾ-kh-dh | ittakhadha | 3:118:5 | T |
| 24 | b-ṭ-n | biṭānah | 3:118:6 | T |
| 25 | d-w-n | dūn | 3:118:8 | T |
| 26 | ʾ-l-w | ʾālā | 3:118:10 | T |
| 27 | kh-b-l | khabāl | 3:118:11 | T **BARU** |
| 28 | w-d-d | wadda | 3:118:12 | T |
| 29 | ʿ-n-t | ʿanita | 3:118:14 | T |
| 30 | b-d-w | badā | 3:118:16 | T |
| 31 | b-gh-ḍ | baghḍāʾ | 3:118:17 | T **BARU** |
| 32 | f-w-h | fūh | 3:118:19 | T **BARU** |
| 33 | kh-f-y | akhfā | 3:118:21 | T |
| 34 | ṣ-d-r | ṣadr | 3:118:22, 3:119:27 | T |
| 35 | k-b-r | akbar | 3:118:23 | T |
| 36 | b-y-n | bayyana | 3:118:25 | T |
| 37 | ʾ-y-y | āyah | 3:118:27 | T |
| 38 | k-w-n | kāna | 3:118:29 | T |
| 39 | ʿ-q-l | ʿaqala | 3:118:30 | T |
| 40 | ḥ-b-b | aḥabba | 3:119:3, 3:119:5 | T |
| 41 | k-t-b | kitāb | 3:119:7 | T |
| 42 | k-l-l | kull | 3:119:8 | T |
| 43 | l-q-y | laqiya | 3:119:10 | T |
| 44 | q-w-l | qāla | 3:119:11, 3:119:20 | T |
| 45 | kh-l-w | khalā | 3:119:14 | T |
| 46 | ʿ-ḍ-ḍ | ʿaḍḍa | 3:119:15 | T **BARU** |
| 47 | n-m-l | unmulah | 3:119:17 | T **BARU** |
| 48 | gh-y-ẓ | ghayẓ | 3:119:19, 3:119:22 | T **BARU** |
| 49 | m-w-t | māta | 3:119:21 | T |
| 50 | ʿ-l-m | ʿalīm | 3:119:25 | T |
| 51 | dh-w-y | dhāt | 3:119:26 | D |
| 52 | m-s-s | massa | 3:120:2 | T |
| 53 | ḥ-s-n | ḥasanah | 3:120:3 | T |
| 54 | s-w-ʾ | sāʾa; sayyiʾ | 3:120:4, 3:120:7 | T |
| 55 | f-r-ḥ | fariḥa | 3:120:8 | T **BARU** |
| 56 | ṣ-b-r | ṣabara | 3:120:11 | T |
| 57 | w-q-y | ittaqā | 3:120:12 | T |
| 58 | ḍ-r-r | ḍarra | 3:120:14 | T |
| 59 | k-y-d | kayd | 3:120:15 | T **BARU** |
| 60 | ʿ-m-l | ʿamila | 3:120:20 | T |
| 61 | ḥ-w-ṭ | muḥīṭ | 3:120:21 | T |

**Total akar rentang: 61 (60 TERVALIDASI + 1 DRAF warisan dh-w-y; n-w-r DRAF warisan). 9 akar BARU: ṣ-r-r, kh-b-l, b-gh-ḍ, f-w-h, ʿ-ḍ-ḍ, n-m-l, gh-y-ẓ, f-r-ḥ, k-y-d. Total akar lab NAIK 513 → 522 (512 TERVALIDASI, 10 DRAF).** Daftar 10 DRAF lab tidak berubah: a-l-h, n-w-s, y-q-n, ʾ-kh-r, ʾ-w-l, dh-w-y, w-y-l, ʿ-l-n, ṣ-r-ṭ, n-w-r.

### §4.7 — Verifikasi akar baru (9 akar)

**Metode jalur 2/3 (standar lab):** (1) pola eksak `| akar |` atas 591 berkas `.md` di `hidden_files` — 9 akar 0-hit; (2) pencarian bebas atas seluruh berkas — hanya k-y-d disebut satu kali (dossier-al-baqarah-2-16-20.md, tentang *yakādu/kāda* 2:20:1 yang diperdebatkan k-w-d vs k-y-d; QAC memastikan k-w-d — BUKAN catatan lab untuk k-y-d); (3) klasifikasi kata-per-kata Tanzil-wide (`verifikasi-akar-baru-3-116-120.py`): hapus diakritik, kembangkan syaddah dengan menggandakan huruf sebelumnya, normalisasi varian hamzah, cocokkan subsekuens 3 huruf akar, klasifikasi tiap kata kandidat manual. **Semua 9 akar dikonfirmasi halaman morfologi QAC pada lokusnya (akar dinyatakan di halaman).**

| Akar | Kandidat Tanzil-wide | Genuin | Positif palsu | Catatan |
|---|---|---|---|---|
| b-gh-ḍ | 9 | 5 | 4 | Genuin *al-baghḍāʾ*: 3:118:17, 5:14:16, 5:64:30, 5:91:8, 60:4:27. FP *bighaḍabin* (gh-ḍ-b dengan prefiks *bi-*): 2:61:42, 2:90:22, 3:112:15, 8:16:14 |
| f-r-ḥ | 23 | 22 | 1 | Genuin keluarga *fariḥa/yafraḥu/faraḥ* (22). FP 56:89:1 *farawḥun* (f-r-w-ḥ) |
| f-w-h | 194 | 12 | 182 | Genuin keluarga *afwāh*: 3:118:19, 3:167:25, 5:41:13, 9:8:12, 9:30:13, 9:32:6, 14:9:24, 18:5:12, 24:15:5, 33:4:22, 36:65:4, 61:8:5. FP mayoritas prefiks *fa-* + pronomina jamak *wāw* + sufiks *-hu/-hā* (mis. *faʿalūhu*); juga *fawqa*, *fawākih*, *furūj*, *fawāḥish*, dll. |
| gh-y-ẓ | 19 | 11 | 8 | Genuin keluarga *ghayẓ*: 3:119:19, 3:119:22, 3:134:7, 9:15:2, 9:120:34, 22:15:22, 25:12:8, 26:55:3, 33:25:5, 48:29:42, 67:8:4. FP keluarga *ghalīẓ* (gh-l-ẓ): 3:159:10, 4:21:11, 4:154:19, 11:58:14, 14:17:16, 31:24:7, 33:7:17, 41:50:32 |
| k-y-d | 35 | 34 | 1 | Genuin keluarga *kayd/yakīdūna/akīdu/al-makīdūn* (34). FP 16:91:10 *tawkīdihā* (w-k-d) |
| kh-b-l | 2 | 2 | 0 | Genuin *khabālan*: 3:118:11, 9:47:7 |
| n-m-l | 13 | 4 | 9 | Genuin: *al-anāmila* 3:119:17; *al-namli* 27:18:6, *namlatun* 27:18:8, *al-namlu* 27:18:10. FP: *numlī* 3:178:6, 3:178:11 (ʾ-m-l-y); *naʿmal* (ʿ-m-l) ×6; *walnaḥmil* 29:12:8 (ḥ-m-l) |
| ʿ-ḍ-ḍ | 2 | 2 | 0 | Genuin: *ʿaḍḍū* 3:119:15, *yaʿaḍḍu* 25:27:2 |
| ṣ-r-r | 22 | 6 | 16 | Genuin: *ṣirrun* 3:117:11; *yuṣirrū* 3:135:18, *yuṣirru* 45:8:7, *yuṣirrūna* 56:46:2, *wa-aṣarrū* 71:7:12; *ṣarratin* 51:29:4. Bukan ṣ-r-r: *ṣarṣaran* (41:16:4, 54:19:5, 69:6:5 — kuadriliteral ṣ-r-ṣ-r). FP 13: ṣ-r-f (*nuṣarrifu/ṣarrafnā*) ×10; ṣ-f-r (*muṣfarran*) ×3 |

### §4.8 — Lokus DRAF (6)

| Lokus | Akar | Alasan DRAF |
|---|---|---|
| 3:116:11, 3:117:20, 3:119:24, 3:120:18 | ʾ-l-h | A1 — akar lafaz Allah diperdebatkan (a-l-h vs ism ʿalam); TAHAN DRAF (standar-korpus.md §11 A1) |
| 3:116:15 | n-w-r | A2 — akar *nār* diperdebatkan (n-w-r vs n-w-r varian); TAHAN DRAF (standar-korpus.md §11 A2; dalam daftar 10 DRAF lab) |
| 3:119:26 | dh-w-y | QAC tanpa akar; preseden *dhū* 2:105:23 dan 3:4:17 (dossier 3:1-5); "QAC tanpa akar, preseden 2:105:23; dh-w-y hanya dugaan kamus" — TAHAN DRAF |

**Daftar 10 DRAF lab tidak berubah:** a-l-h, n-w-s, y-q-n, ʾ-kh-r, ʾ-w-l, dh-w-y, w-y-l, ʿ-l-n, ṣ-r-ṭ, n-w-r. **Tidak ada lokus n-w-s, y-q-n, ʾ-kh-r, ʾ-w-l, w-y-l, ʿ-l-n, ṣ-r-ṭ pada rentang ini.**

### §4.9 — Ẓarf (DIKUNCI koordinator 2026-12-01)

Hanya 2 lokus T pada rentang ini — keduanya *wa-idhā*, keduanya adverb waktu, keduanya tanpa akar di head QAC → fungsi. **Penomoran per-lokus (§11 B2): masing-masing mendapat nomor baru (DIKUNCI koordinator 2026-12-01).**

| Saksi | Lokus | Kata | Head QAC | Status |
|---|---|---|---|---|
| **96 — DIKUNCI** | 3:119:9 | *wa-idhā* | REM + T — time adverb | fungsi (tanpa akar) |
| **97 — DIKUNCI** | 3:119:13 | *wa-idhā* | CONJ + T — time adverb | fungsi (tanpa akar) |

**Preseden:** *wa-idhā* 2:117:4 = saksi 9 (T, tanpa akar → fungsi); *idhā* 2:156:2 = saksi 26 (T, tanpa akar → fungsi). **Tidak ada lokus *idh* pada rentang ini** — D-1509/B5 (saksi 29/30 *idh*/*fa-lammā*) tidak terpicu; *idhā* adalah kata yang berbeda dari *idh*. **Saksi bebas berikutnya: 98.**

### §4.10 — Catatan anotasi

1. **s-w-ʾ dua lema:** *tasuʾhum* 3:120:4 = *sāʾa* (verba, "membuat susah/menyedihkan") vs *sayyiʾatun* 3:120:7 = *sayyiʾ* (nomina/adjektiva, "keburukan/bencana") — satu akar, dua lema; total lema rentang 62 untuk 61 akar.
2. ***yā-ayyuhā* 3:118:1 → fungsi, tanpa akar** (preseden 2:104:1, dossier-al-baqarah-2-101-105.md). Bayna.co memecah senyawa ini menjadi dua tombol; digabung kembali (lihat §3.8c).
3. ***hā-antum* 3:119:1 → fungsi** (VOC ha + PRON 2mpl, tanpa akar QAC). Bayna.co memecah senyawa ini menjadi dua tombol; digabung kembali (lihat §3.8c).
4. ***bidhāti* 3:119:26 → berkonten DRAF di bawah dh-w-y** (QAC tanpa akar; preseden *dhū* 2:105:23 dan 3:4:17 — lihat §4.8).
5. **QAC 119/119 halaman berhasil** (HTTP 200, tidak ada halaman error). Semua baris memiliki head + tokenline.
6. **Bayna.co: 0 `data-r` mismatch vs QAC; 0 Bayna-r pada lokus tanpa-akar QAC** (lihat §3.8c).
7. **Tidak ada nama diri pada rentang ini.**
8. **k-y-d (BARU) vs k-w-d 2:20:1:** dossier-al-baqarah-2-16-20.md mencatat perdebatan *yakādu/kāda* 2:20:1 (k-w-d vs k-y-d); QAC memastikan k-w-d di sana. k-y-d rentang ini (*kayduhum* 3:120:15) adalah akar yang berbeda dan baru bagi lab — bukan koreksi atas 2:20:1.

## §5 — Tafsir

**Tafsir SEIMBANG 5/5 — Mishbah kembali penuh.** Hamka 5/5, Mishbah 5/5, tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5. **Tidak ada ayat KOSONG pada rentang ini** (berbeda dengan 3:111–113 yang kosong dan 3:114 yang hanya frasa).

### §5.1 — Hamka (Tafsir Al-Azhar)

Segmen dinormalisasi dari `hamka02.txt` (offset dinormalisasi; lihat `hamka-3-116-120-segments.json` / `.txt`):

| Ayat | Segmen (norm offset) | Panjang segmen | Ekor kutipan ayat berikut | Komentar proper |
|---|---|---|---|---|
| 3:116 | 534131–535710 | 1.579 kar | 60 kar | 1.519 kar |
| 3:117 | 535710–539969 | 4.259 kar | 102 kar | 2.556 kar |
| 3:118 | 539969–543137 | 3.168 kar | 81 kar | 3.054 kar |
| 3:119 | 543137–551501 | 8.364 kar | 47 kar | 8.261 kar |
| 3:120 | 551501–554927 | 3.426 kar | 0 kar | 3.412 kar |
| **Total** | | **20.796 kar** | **290 kar** | **≈ 18.802 kar** |

**Total segmen 20.796 kar; komentar proper ≈ 18.802 kar** (20.796 − 122 kar header halaman − 290 kar ekor kutipan − 1.582 kar blok cetak ayat 118–120 di dalam segmen 117). Semua segmen 116–119 dibuka penanda `(pangkal ayat N)`. **Anomali: TIDAK ADA penanda `(pangkal ayat 121)` di mana pun dalam `hamka02.txt`** — segmen 120 ditutup oleh blok cetak ayat 121–129 (2.178 kar, offset 554927–557105), lalu judul komentar 3:121 "Perbandingan Antara Kekalahan Di Perang Uhud Dan Kemenangan Di Perang Badar". Penanda berikutnya setelah 120 adalah `(ayat 121)` di offset 563715 (kutipan inline). **Penanda halaman 901 TIDAK DITEMUKAN di mana pun dalam rentang ini** (celah OCR; halaman 901 diasumsikan antara 900 dan 902). Penanda halaman yang ditemukan (7, total 122 kar): "900 Tafsir Al-Azhar" (535938, segmen 117), "902 Tafsir Al-Azhar" (540007, kepala segmen 118), "(Ayat 119) 903" (543041, segmen 118), "904 Tafsir Al-Azhar" (545616, segmen 119), "(Ayat 119-120) 905" (548636, segmen 119), "906 Tafsir Al-Azhar" (551424, segmen 119), "(Ayat 120) 907" (554431, segmen 120). **Huruf Arab = 0 di kelima segmen.** Segmen 117 mengandung blok cetak ayat (118)–(120) dengan derau OCR berat, 1.582 kar (offset 2.376–3.958 dalam segmen), BUKAN komentar. 3:120 tidak memiliki ekor kutipan ayat berikut — "51 kar dari tanda “ terakhir" adalah komentar tengah ("Assalamu'alaikum" sebagai contoh), BUKAN ekor; jangan dikurangkan.

**Inferensi halaman (DRAF):** 3:116: 899; 3:117: 899–901; 3:118: 901–903; 3:119: 903–906; 3:120: 906–907.

#### §5.1.1 — Ringkasan per ayat (kata-kata sendiri)

- **3:116 — Harta dan anak tidak menolong orang kafir.** Tiga pendapat tentang sasaran ayat: (a) Ibnu Abbas — Bani Nadhir dan Bani Quraizhah; (b) kaum Quraisy; (c) orang-orang munafik di Madinah. Harta dan anak dijadikan perisai dari azab Allah, tetapi tidak berguna. "Oleh sebab sebagian besar yang menjadi sebab orang tidak mau percaya… ialah karena kemewahan dan kemegahan hidup."
- **3:117 — Perumpamaan nafkah orang kafir seperti tanaman yang disapu angin dingin.** *Ṣirr* adalah angin dingin yang membekukan di musim dingin. Peribahasa: "Arang habis besi binasa!" — tanaman yang sudah siap panen musnah seketika, modal, tenaga, dan pikiran hilang. Kebenaran seperti air yang mengalir — tidak dapat dibendung.
- **3:118 — Larangan menjadikan orang di luar kalangan sebagai teman kepercayaan.** *Biṭānah* dari *bāṭin* (lapisan dalam pakaian — orang yang paling dekat). "Sebab turun ayat sudah dapat kita maklumi, yaitu kepada kaum Muslimin dalam pergaulan mereka dengan orang-orang Yahudi dan Munafik di Madinah itu" (klaim asbab — TAHAN DRAF, lihat §5.8). Peribahasa: "Burung balam bisa lupa kepada jerat, tetapi jerat tidak pernah lupa kepada balam."
- **3:119 — "Kaum Muslimin Terlalu Jujur" (judul segmen).** Orang-orang mukmin terlalu jujur dan terbuka, sementara lawan menyembunyikan kebencian. Contoh sejarah: wazir Bani Abbas di bawah al-Mu'tasim yang membocorkan rahasia kepada Tartar (khalifah Sunni vs wazir Syiah); kelompok di Indonesia yang bekerja sama dengan komunis. Perjanjian damai Madinah dengan Yahudi; hadis Anas (daging kambing untuk tetangga Yahudi); Israel, gereja-gereja, orientalis, tuduhan terhadap Lut/Dawud/Sulaiman/Isa; al-Hajj 22:40 (gereja, biara, sinagoge disebut sebelum masjid); pejabat/pegawai yang salat Jumat hanya 3 kali.
- **3:120 — Kebaikan menyusahkan mereka, bencana menggembirakan mereka.** *Fī qulūbihim maraḍun* — penyakit hati orang munafik. "Kecurangan tidak pernah menang menghadapi kejujuran." Orang-orang munafik modern: Amir Syarifuddin seorang Kristen, Mohammad Lukman seorang komunis, kaum Marxis yang mengucapkan "Assalamu'alaikum".

#### §5.1.2 — Muqaddimah Juz 4 (dirujuk ulang — jangan hitung ganda)

Muqaddimah Juz 4 (10.644 kar) sudah tercatat di dossier 3:91–95 (standar-korpus.md §11, catatan koordinator — cetakan Al-Azhar memulai Juz 4 pada 3:92, mushaf standar pada 3:93). **Dirujuk ulang di sini, jangan hitung ganda.**

### §5.2 — Quraish Shihab (Tafsir Al-Mishbah)

**SEIMBANG 5/5 — tiap ayat punya blok AYAT sendiri dalam `mishbah2.txt` (Kelompok V). Tidak ada ayat KOSONG pada rentang ini.**

| Ayat | Blok AYAT (raw offset) | Baris | Norm (kar) | Derau kepala (kar) | Header halaman (kar) | Komentar proper (kar) |
|---|---|---|---|---|---|---|
| 3:116 | 430727–433134 | 9534–9589 | 2.345 | 122 | 38 | 2.185 |
| 3:117 | 433134–436460 | 9589–9663 | 3.249 | 93 | 76 | 3.080 |
| 3:118 | 436460–441016 | 9663–9754 | 4.452 | 132 | 38 | 4.282 |
| 3:119 | 441016–445168 | 9754–9845 | 4.056 | 119 | 76 | 3.861 |
| 3:120 | 445168–447189 | 9845–9893 | 1.973 | 98 | 52 | 1.823 |
| **Total** | | | **16.075** | **564** | **280** | **≈ 15.231** |

Sesudah AYAT 120: "KELOMPOK VI (AYAT 121 - 129)" lalu AYAT 121 (raw 447189, penanda ganda 447189 + 447211). **Folio (kalibrasi lama, inferensi DRAF):** 116 ~172.55, 117 ~173.57, 118 ~174.95, 119 ~176.64, 120 ~178.32. **pdftotext:** AYAT 117 = 1 (baris 7816), AYAT 118 = 1 (baris 7876); **AYAT 116, 119, 120, 121 = 0** di pdftotext (isi ada di `mishbah2.txt`; pdftotext memakai header "Kelompok V ayat 110/111" sebagai gantinya — BUKAN saksi pengganti). Pemeriksaan kata kunci memastikan isi ada di tiap blok `mishbah2.txt` (mis. 3:116 harta=6, anak-anak=5, kafir=4, neraka=2, kekal=2; 3:117 perumpamaan=4, angin=5, dingin=2, tanaman=3; 3:118 teman kepercayaan=3, kebencian=3, mulut=2; 3:119 menggigit=1, ujung jari=2, kemarahan=5, isi hati=5; 3:120 kebaikan=2, bersedih=2, bergembira=2, bersabar=3, tipu daya=5). **Derau OCR di Mishbah:** "shar" untuk *ṣirr* (kutipan 3:117), "menggigil" untuk "menggigit" (kutipan 3:119), "Kata å" (3:119, *hā*), "udak" (tidak), "befbunyi sheer".

#### Ringkasan per ayat (kata-kata sendiri)

- **3:116 — Harta dan anak tidak menolong.** Ibnu 'Asyur: sasaran ayat adalah kaum musyrik; bacaan Ahl al-Kitab: sasaran adalah Ahl al-Kitab — Mishbah memihak bacaan Ahl al-Kitab, dengan alasan ayat-ayat berikut tentang beriman kepada semua kitab. Kutipan Saba' 34:35.
- **3:117 — *Ṣirr* dan perumpamaan petani.** *Ṣirr* = angin dengan udara yang sangat dingin. Analogi petani: tanaman siap panen, membeku/terbakar, kehilangan modal, tenaga, dan pikiran. Dua alasan tidak ada pahala: (a) tidak beriman kepada hari akhir; (b) bukan karena Allah. Benih, tanah, dan tenaga semuanya dari Allah.
- **3:118 — *Biṭānah* dan tiga pendapat tentang cakupan.** Tiga pendapat: (a) Yahudi; (b) munafik; (c) umum — pendapat ketiga didukung; teks bersifat umum meski diturunkan berkenaan dengan Yahudi. Kutipan al-Qurtubi; hubungan Aus/Khazraj pra-Islam dengan Yahudi; Umar/Utsman/Bani Umayyah/Bani Abbas mengangkat orang non-Muslim yang dapat dipercaya; "jika kamu berakal" (bukan "mengetahui") karena bukti konkret dalam perilaku harus ditimbang.
- **3:119 — *Hā-antum* sebagai ta'ajjub.** *Hā-antum* = ta'ajjub (huruf *hā'* menggantikan hamzah istifham: "Bagaimana mungkin ini?!"). "Mūtū bighayẓikum" dua bacaan: (a) pernyataan ("matilah kamu…"); (b) doa ("Ya Allah, matikan mereka…"). "Menggigil ujung jari" adalah kesalahan OCR untuk "menggigit".
- **3:120 — Kebaikan kecil vs bencana besar.** "Disentuh" — kebaikan kecil saja sudah menyusahkan mereka; bencana besar menggembirakan mereka. Sabar + takwa; Allah mengetahui tipu daya mereka untuk menghancurkanmu.

### §5.3 — Kemenag tahlili (surahquran vs equran)

| Ayat | surahquran (kar) | equran (kar) | Arab surahquran (kar) | Arab equran (kar) |
|---|---|---|---|---|
| 3:116 | 1.059 | 958 | 80 | 0 |
| 3:117 | 2.993 | 2.655 | 283 | 0 |
| 3:118 | 3.281 | 2.846 | 384 | 0 |
| 3:119 | 2.061 | 1.765 | 257 | 0 |
| 3:120 | 1.586 | 1.502 | 72 | 0 |
| **Total** | **10.980** | **9.726** | **1.076** | **0** |

**POLA equran menghilangkan matn Arab MUNCUL KEMBALI rentang ini:** equran 0 kar Arab vs surahquran 1.076 kar Arab (matn ayat + ayat yang dikutip). Sesudah matn Arab dihapus dari surahquran, selisih yang tersisa hanya artefak: gaya kutip (`"` vs `“ ”`), spasi di sekitar kurung `( x)` vs `(x)`, transliterasi (al-Furqan vs al-Furqān, Saba vs Saba'), penomoran "1." vs "1. ", placeholder kurung kosong "()" tempat Arab dihapus, dan satu artefak "¦" di equran 3:119 (surahquran punya "()..." di sana). Total selisih 1.254 kar = 1.076 Arab + 178 artefak. **Pola ini tidak muncul di 3:111–115 (0 kar Arab) — kemunculannya kembali adalah temuan tersendiri (D-3916/D-3930).**

#### Ringkasan per ayat (kata-kata sendiri)

- **3:116 — Jawaban atas penghinaan.** Ayat turun berkenaan dengan orang Yahudi dan kaum musyrik yang selalu mencerca dan menghina Nabi Muhammad saw. — "Maka sebagai jawaban atas penghinaan dan tantangan itu diturunkanlah ayat ini…" (klaim asbab — TAHAN DRAF, lihat §5.8). Kutipan Saba' 34:35.
- **3:117 — Ilmu tanaman dan angin dingin.** Kutipan al-Furqan 25:23, an-Nur 24:39. Bagian ilmiah: sel tanaman ~70% air; pembekuan membentuk kristal es; dinding sel pecah; daun tampak terbakar; "Ibun Bajra (Embun Api)" pada tanaman teh di pegunungan Jawa Barat; perubahan cuaca mengganggu metabolisme tanaman.
- **3:118 — Tiga sifat musuh.** (a) merugikan/menghancurkan kaum Muslimin; (b) kebencian terbuka — menyebut kaum Muslimin bodoh/fanatik, mengingkari Nabi/Qur'an; (c) kebencian tersembunyi yang lebih besar. Kutipan al-Mumtahanah 60:8–9. Pengkhianatan Bani Qainuqa'/Nadhir/Quraizhah sampai Khandaq; orang Kristen membantu penaklukan Spanyol dan pembebasan Mesir (Qibti vs Romawi); orang Kristen sebagai pejabat di bawah Umar/Bani Umayyah/Bani Abbas, bahkan duta besar.
- **3:119 — Tiga alasan tidak boleh berteman akrab dengan mereka.** (1) tidak suka keberhasilan kaum Muslimin; (2) kaum Muslimin beriman kepada semua kitab, mereka tidak; (3) munafik: kata-kata manis berhadapan, menggigit jari dalam kesendirian karena iri atas persatuan/keberhasilan kaum Muslimin. Kutipan "Matilah kamu…".
- **3:120 — Qatadah via Ibnu Jarir.** Orang kafir iri atas persatuan/kemenangan kaum Muslimin, bergembira atas perpecahan/kekalahan. Sunatullah: setiap penantang Islam yang berilmu akan terungkap. Sabar + takwa + tawakal.

### §5.4 — Kemenag ringkas (qurano) vs Wajiz (surahquran)

| Ayat | Ringkas / qurano (kar) | Wajiz / surahquran (kar) | Selisih |
|---|---|---|---|
| 3:116 | 574 | 574 | 0 (sama persis sesudah normalisasi) |
| 3:117 | 777 | 776 | 1 kar — qurano "merusaknya," (spasi sebelum koma) |
| 3:118 | 1.224 | 1.224 | 0 (sama persis sesudah normalisasi) |
| 3:119 | 1.115 | 1.115 | 0 (gaya kutip `"` vs `“ ”` + spasi "itu,") |
| 3:120 | 815 | 813 | 2 kar — "kebaikan," + qurano "bag i kamu" (terbelah "bagi") |
| **Total** | **4.505** | **4.502** | **3 kar artefak** |

**Ringkas = Wajiz verbatim 5/5** (hanya artefak spasi/kutip). **F-334: 0 8-gram bersama** antara Wajiz dan blok Mishbah ayat yang sama di kelima ayat — status F-334 TIDAK BERUBAH; tidak ada temuan baru untuk dieskalasi.

### §5.5 — Jalalayn dan Mokhtasar

**Jalalayn 5/5** — 413/693/994/991/868 = **3.959 kar**. Catatan: 3:118 *khabālan* manshub (huruf khafadh dihapus); 3:119 kemarahan diumpamakan menggigit ujung jari meski tidak harfiah; 3:120 qiraat *lā yaḍirrukum* / *lā yaḍurrukum* dan *yaʿmalūna* dengan ya/ta.

**Mokhtasar 5/5** — 431/749/843/1.002/631 = **3.656 kar**. Catatan: 3:117 kekufuran membatalkan pahala yang diharapkan; 3:119 "Bertahanlah dengan keadaan kalian itu sampai kalian mati karena kesal dan marah".

### §5.6 — D-1472 (terjemahan Shihab vs Muntakhab)

| Ayat | Shihab (kar) | Muntakhab (kar) | Verbatim | Strong |
|---|---|---|---|---|
| 3:116 | 190 | 191 | False | True |
| 3:117 | 556 | 557 | False | True |
| 3:118 | 661 | 662 | False | True |
| 3:119 | 566 | 568 | False | True |
| 3:120 | 550 | 551 | False | True |
| **Total** | **2.523** | **2.529** | | **5/5** |

**D-1472 kini 154/154 strong (149+5).** Verbatim False di kelima ayat; strong True di kelima ayat: 3:116/117/118/120 berbeda hanya "." di ujung Muntakhab; 3:119 Muntakhab berakhir `.\"` vs Shihab tanpa apa-apa — strong-normalizer mengupas keduanya.

### §5.7 — E8 (ujaran malaikat 3:47)

**"malaikat" (case-insensitive) = 0, "Jibril" (case-insensitive) = 0 di SEMUA tafsir rentang ini** (Hamka, Mishbah 5 blok, tahlili, Wajiz, Jalalayn, Mokhtasar). **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi di 3:47–3:120 (TERBUKA).**

### §5.8 — Asbab — DUA klaim baru (TAHAN DRAF)

1. **Hamka 3:118:** "Sebab turun ayat sudah dapat kita maklumi, yaitu kepada kaum Muslimin dalam pergaulan mereka dengan orang-orang Yahudi dan Munafik di Madinah itu." — pola standar "sebab turun" ×1 (satu-satunya hit pola standar di rentang ini). **TAHAN DRAF** sampai verifikasi dari sumber asbab primer (standar-korpus.md §11 C).
2. **Tahlili 3:116:** "Ayat ini turun berkenaan dengan orang Yahudi dan kaum musyrik yang selalu mencerca dan menghina Nabi Muhammad saw…" + "Maka sebagai jawaban atas penghinaan dan tantangan itu diturunkanlah ayat ini…" — klaim asbab memakai "turun berkenaan dengan" / "diturunkanlah ayat ini", **TIDAK tertangkap 5 pola standar**. **TAHAN DRAF** sampai verifikasi primer. **Catatan metode: pencarian 5 pola standar melewatkan klaim ini; hanya pencarian longgar yang menangkapnya — set pola DIPERLUAS koordinator 2026-12-01 (tambah "turun berkenaan dengan" + "diturunkanlah ayat ini" sebagai pola standar 6–7, berlaku mulai rentang 3:121–125; hit baru tetap diadjudikasi manual — D-3894).**

Semua hit "sebab"/"diturunkan" lainnya adalah pemakaian biasa (kausal "sebab", "kitab yang diturunkan", "disebabkan", "sebab-sebab mengapa… tidak boleh dijadikan teman akrab" sebagai alasan), BUKAN klaim asbab.

## §6 — Waqf dan batas mushaf

| Ayat | Waqf (Tanzil) | Posisi (kata QAC) |
|---|---|---|
| 3:116 | ۖ, ۚ | ۖ sesudah kata #12; ۚ sesudah kata #15 |
| 3:117 | ۚ | ۚ sesudah kata #17 |
| 3:118 | ۚ, ۖ | ۚ sesudah kata #23; ۖ sesudah kata #27 |
| 3:119 | ۚ, ۗ | ۚ sesudah kata #19; ۗ sesudah kata #22 |
| 3:120 | ۖ, ۗ | ۖ sesudah kata #9; ۗ sesudah kata #16 |

**Waqf kumulatif Tanzil s.d. 3:120 = 610** (ۖ197/ۗ160/ۚ214/ۙ6/ۘ4/ۛ4/۞25; delta rentang ini ۖ+3, ۗ+2, ۚ+4, ۞+0). **Surah 3 saja s.d. 3:120 = 120** (ۖ36/ۗ43/ۚ35/۞6). Waqf Quran.com = Tanzil 5/5; waqf AQC = Tanzil 5/5; waqf Bayna = Tanzil 5/5. **Batas mushaf baru: halaman 65 dibuka 3:116** (QC `page_number` + AQC `page` sepakat). Rukuk 53 (dibuka 3:110), rubʿ 26 (dibuka 3:113), juz 4, hizb 7 berlanjut.

## §7 — Butir DRAF (D-3853–D-3930)

### §7.1 — Teks dan terjemahan (D-3853–D-3872)

- **D-3853** — Codepoint rentang: syaddah 29, dagger 13, waslah 15, maddah 8, U+06DF 14, U+0654 3, tatweel 3, U+06E2 1, U+06E6 1, U+06E5 0, U+06E7 0, U+06ED 0, U+06D5 0. **Kumulatif Surah 3 s.d. 3:120: U+06E2 22 → 23; U+06E6 18 → 19; U+0654 21 → 24; U+06E5 tetap 17; U+06E7 tetap 6; U+06ED tetap 1.** Tidak ada codepoint baru vs Surah 2. U+06D5 = 0 di seluruh Tanzil.
- **D-3854** — AQC U+06ED ×1 pada 3:116 (kata #12 `shayʾan`, sesudah fathatan).
- **D-3855** — AQC U+06E2 ×2 pada 3:117 (kata #9 `rīḥin`, kata #14 `qawmin`, sesudah kasratan).
- **D-3856** — AQC U+06ED ×2 pada 3:118 (kata #6 `biṭānatan`, kata #11 `khabālan`, sesudah fathatan) + substitusi kata #27 `l-āyāti` (Tanzil `ٱلْـَٔايَٰتِ` tatweel+U+0654 vs AQC `ٱلْءَايَٰتِ` hamzah U+0621 sendiri).
- **D-3857** — AQC 3:119 identik dengan Tanzil (satu-satunya ayat strict-identik AQC rentang ini).
- **D-3858** — AQC U+06ED ×3 pada 3:120 (kata #3 `ḥasanatun`, kata #7 `sayyiʾatun`, kata #21 `muḥīṭun`, sesudah dammatan).
- **D-3859** — QC tatweel tambahan 3:116: kata #9, #13, #14, #18 (QC total 5 vs Tanzil 1).
- **D-3860** — QC tatweel tambahan 3:117: kata #5, #21 (QC total 2 vs Tanzil 0).
- **D-3861** — QC tatweel tambahan 3:118: kata #1, #27 (QC total 3 vs Tanzil 1; QC 2 tatweel pada kata #27 vs Tanzil 1).
- **D-3862** — QC tatweel tambahan 3:119: kata #1, #7 (QC total 2 vs Tanzil 0).
- **D-3863** — QC strict 3:120 identik (QC total tatweel 1 = Tanzil 1, kata #16); **QC total rentang: 13 tatweel vs Tanzil 3; tambahan 10** (4+2+2+2+0). Seri Surah 3: **27/120** (26/115 + 1/5). Pola: semua 10 tatweel tambahan QC jatuh pada kata berdagger-alif.
- **D-3864** — **Bimas GAGAL ke-24**: API 403 (badan 34 byte) pada kedua endpoint; shell situs Angular 4.999 byte (ukuran sama persis dengan lubang ke-13 s.d. ke-23). Terjemahan 2019, latin, catatan kaki, waqf 3:116–120 TIDAK TERSEDIA (kosong, bukan DRAF-dari-payload). Catatan kaki terakhir terverifikasi tetap no. 86 (3:13). **Lubang kini 105 ayat (3:16–120).**
- **D-3865** — Saheeh 3:119: 1 `<sup>` + 4 petik; ayat lain 0 sup, 0 petik. U+00AD = 0 di kelima Saheeh.
- **D-3866** — R33 3:119: 0 sup, 4 petik; ayat lain 0 sup, 0 petik. U+00AD = 0 di semua R33 dan pra-2019 rentang ini.
- **D-3867** — Waqf 3:116: ۖ sesudah kata #12, ۚ sesudah kata #15.
- **D-3868** — Waqf 3:117: ۚ sesudah kata #17.
- **D-3869** — Waqf 3:118: ۚ sesudah kata #23, ۖ sesudah kata #27.
- **D-3870** — Waqf 3:119: ۚ sesudah kata #19, ۗ sesudah kata #22.
- **D-3871** — Waqf 3:120: ۖ sesudah kata #9, ۗ sesudah kata #16.
- **D-3872** — **Halaman 65 BARU, dibuka 3:116** (QC `page_number` + AQC `page` sepakat: 65 untuk 3:116–120; rentang sebelumnya halaman 64). Rukuk 53, rubʿ 26, juz 4, hizb 7 berlanjut.

### §7.2 — Anotasi (D-3873–D-3890)

- **D-3873** — ʾ-l-h ×4 pada rentang ini (3:116:11, 3:117:20, 3:119:24, 3:120:18) — TAHAN DRAF (A1).
- **D-3874** — n-w-r 3:116:15 (*l-nāri*) — TAHAN DRAF (A2; dalam daftar 10 DRAF lab).
- **D-3875** — dh-w-y *bidhāti* 3:119:26 — QAC tanpa akar; preseden *dhū* 2:105:23 dan 3:4:17; "QAC tanpa akar, preseden 2:105:23; dh-w-y hanya dugaan kamus" — TAHAN DRAF.
- **D-3876** — **b-gh-ḍ AKAR BARU** (*al-baghḍāʾ* 3:118:17; genuin Tanzil-wide 5; FP 4 *bighaḍabin* gh-ḍ-b).
- **D-3877** — **f-r-ḥ AKAR BARU** (*yafraḥū* 3:120:8; genuin 22; FP 1 *farawḥun* 56:89:1 f-r-w-ḥ).
- **D-3878** — **f-w-h AKAR BARU** (*afwāhihim* 3:118:19; genuin 12 keluarga *afwāh*; FP 182 — mayoritas prefiks *fa-* + *wāw* jamak + sufiks *-hu/-hā*).
- **D-3879** — **gh-y-ẓ AKAR BARU** (*l-ghayẓi* 3:119:19, *bighayẓikum* 3:119:22; genuin 11; FP 8 keluarga *ghalīẓ* gh-l-ẓ).
- **D-3880** — **k-y-d AKAR BARU** (*kayduhum* 3:120:15; genuin 34; FP 1 *tawkīdihā* 16:91:10 w-k-d). Catatan: berbeda dengan perdebatan k-w-d vs k-y-d pada *yakādu/kāda* 2:20:1 (QAC memastikan k-w-d di sana) — bukan koreksi atas 2:20:1.
- **D-3881** — **kh-b-l AKAR BARU** (*khabālan* 3:118:11; genuin 2: 3:118:11, 9:47:7; FP 0).
- **D-3882** — **n-m-l AKAR BARU** (*al-anāmila* 3:119:17; genuin 4; FP 9 — *numlī* ʾ-m-l-y, *naʿmal* ʿ-m-l, *walnaḥmil* ḥ-m-l).
- **D-3883** — **ʿ-ḍ-ḍ AKAR BARU** (*ʿaḍḍū* 3:119:15; genuin 2: 3:119:15, 25:27:2; FP 0).
- **D-3884** — **ṣ-r-r AKAR BARU** (*ṣirrun* 3:117:11; genuin 6; *ṣarṣaran* 3× adalah kuadriliteral ṣ-r-ṣ-r, bukan ṣ-r-r; FP 13 ṣ-r-f/ṣ-f-r).
- **D-3885** — **Saksi ẓarf 96 — DIKUNCI: *wa-idhā* 3:119:9** (REM + T, tanpa akar → fungsi). Preseden saksi 9 (*wa-idhā* 2:117:4) dan saksi 26 (*idhā* 2:156:2).
- **D-3886** — **Saksi ẓarf 97 — DIKUNCI: *wa-idhā* 3:119:13** (CONJ + T, tanpa akar → fungsi). Saksi bebas berikutnya 98.
- **D-3887** — s-w-ʾ dua lema: *sāʾa* (verba, 3:120:4) vs *sayyiʾ* (nomina/adjektiva, 3:120:7) — satu akar, dua lema; total lema rentang 62 untuk 61 akar.
- **D-3888** — *yā-ayyuhā* 3:118:1 → fungsi, tanpa akar (preseden 2:104:1).
- **D-3889** — Bayna.co: **0 `data-r` mismatch vs QAC; 0 Bayna-r pada lokus tanpa-akar QAC**; tombol sesudah gabung 18/23/30/27/21 = QAC 5/5 (gabung *yā-ayyuhā* 3:118 dan *hā-antum* 3:119).
- **D-3890** — QAC 119/119 halaman morfologi berhasil (HTTP 200, tidak ada halaman error); semua baris memiliki head + tokenline.

### §7.3 — Tafsir (D-3891–D-3920)

- **D-3891** — Hamka 3:116: tiga pendapat tentang sasaran ayat (Ibnu Abbas: Bani Nadhir & Bani Quraizhah; Quraisy; munafik di Madinah); harta/anak sebagai perisai; "Oleh sebab sebagian besar yang menjadi sebab orang tidak mau percaya… ialah karena kemewahan dan kemegahan hidup".
- **D-3892** — Hamka 3:117: *ṣirr* sebagai angin dingin pembeku musim dingin; peribahasa "Arang habis besi binasa!"; kebenaran seperti air mengalir.
- **D-3893** — **Hamka 3:118 klaim asbab — TAHAN DRAF:** "Sebab turun ayat sudah dapat kita maklumi, yaitu kepada kaum Muslimin dalam pergaulan mereka dengan orang-orang Yahudi dan Munafik di Madinah itu" (pola standar "sebab turun" ×1).
- **D-3894** — **Tahlili 3:116 klaim asbab — TAHAN DRAF:** "Ayat ini turun berkenaan dengan orang Yahudi dan kaum musyrik…" + "diturunkanlah ayat ini…" (pola longgar "turun berkenaan dengan" — TIDAK tertangkap 5 pola standar; set pola DIPERLUAS koordinator 2026-12-01 — tambah "turun berkenaan dengan" + "diturunkanlah ayat ini" sebagai pola standar 6–7 mulai 3:121–125).
- **D-3895** — Hamka 3:118: peribahasa "Burung balam bisa lupa kepada jerat, tetapi jerat tidak pernah lupa kepada balam"; *biṭānah* dari *bāṭin*.
- **D-3896** — Hamka 3:119: wazir Bani Abbas di bawah al-Mu'tasim membocorkan rahasia kepada Tartar (khalifah Sunni vs wazir Syiah); kelompok di Indonesia yang bekerja sama dengan komunis.
- **D-3897** — Hamka 3:119: perjanjian damai Madinah dengan Yahudi; hadis Anas (daging kambing untuk tetangga Yahudi); toleransi.
- **D-3898** — Hamka 3:119: Israel, gereja-gereja, orientalis, tuduhan terhadap Lut/Dawud/Sulaiman/Isa.
- **D-3899** — Hamka 3:119: al-Hajj 22:40 (gereja, biara, sinagoge disebut sebelum masjid).
- **D-3900** — Hamka 3:119: pejabat/pegawai yang salat Jumat hanya 3 kali.
- **D-3901** — Hamka 3:120: *fī qulūbihim maraḍun*; "Kecurangan tidak pernah menang menghadapi kejujuran"; munafik modern (Amir Syarifuddin seorang Kristen, Mohammad Lukman seorang komunis, kaum Marxis yang mengucapkan "Assalamu'alaikum").
- **D-3902** — Hamka: **TIDAK ADA penanda `(pangkal ayat 121)` di mana pun dalam `hamka02.txt`**; segmen 120 ditutup blok cetak ayat 121–129 (2.178 kar, offset 554927–557105), lalu judul komentar 3:121 "Perbandingan Antara Kekalahan Di Perang Uhud Dan Kemenangan Di Perang Badar".
- **D-3903** — Hamka: **penanda halaman 901 TIDAK DITEMUKAN di mana pun dalam rentang ini** (celah OCR; halaman 901 diasumsikan antara 900 dan 902).
- **D-3904** — Hamka: blok cetak ayat (118)–(120) di dalam segmen 117 (1.582 kar, offset 2.376–3.958 dalam segmen), derau OCR berat, BUKAN komentar — dikurangkan dari komentar proper.
- **D-3905** — **Mishbah SEIMBANG 5/5** — tiap ayat punya blok AYAT sendiri (Kelompok V); tidak ada ayat KOSONG pada rentang ini (berbeda dengan 3:111–113).
- **D-3906** — Mishbah 3:116: Ibnu 'Asyur (musyrikin) vs Ahl al-Kitab — Mishbah memihak Ahl al-Kitab (alasan: ayat-ayat berikut tentang beriman kepada semua kitab); kutipan Saba' 34:35.
- **D-3907** — Mishbah 3:117: *ṣirr* = angin dengan udara sangat dingin; analogi petani (tanaman siap panen, membeku/terbakar, kehilangan modal/tenaga/pikiran); dua alasan tidak ada pahala (tidak beriman hari akhir / bukan karena Allah); benih/tanah/tenaga semuanya dari Allah.
- **D-3908** — Mishbah 3:118: tiga pendapat cakupan (Yahudi / munafik / umum — ketiga didukung; teks umum meski diturunkan berkenaan dengan Yahudi); kutipan al-Qurtubi; Aus/Khazraj pra-Islam dengan Yahudi; Umar/Utsman/Bani Umayyah/Bani Abbas mengangkat non-Muslim yang dapat dipercaya; "jika kamu berakal" (bukan "mengetahui") karena bukti konkret dalam perilaku harus ditimbang.
- **D-3909** — Mishbah 3:119: *hā-antum* sebagai ta'ajjub (*hā'* menggantikan hamzah istifham); "mūtū bighayẓikum" dua bacaan (pernyataan vs doa "Ya Allah, matikan mereka…"); "menggigil ujung jari" adalah kesalahan OCR untuk "menggigit".
- **D-3910** — Mishbah 3:120: kebaikan kecil ("disentuh") vs bencana besar; sabar + takwa; Allah mengetahui tipu daya mereka untuk menghancurkanmu.
- **D-3911** — Mishbah derau OCR: "shar" untuk *ṣirr* (kutipan 3:117), "menggigil" untuk "menggigit" (kutipan 3:119), "Kata å" (3:119, *hā*), "udak" (tidak), "befbunyi sheer".
- **D-3912** — Mishbah pdftotext: AYAT 117 = 1 (baris 7816), AYAT 118 = 1 (baris 7876); **AYAT 116, 119, 120, 121 = 0** di pdftotext (isi ada di `mishbah2.txt`; pdftotext memakai header "Kelompok V ayat 110/111" — BUKAN saksi pengganti).
- **D-3913** — Tahlili 3:117: "Ibun Bajra (Embun Api)" pada tanaman teh di pegunungan Jawa Barat; biologi sel (~70% air, kristal es, dinding sel pecah, daun tampak terbakar); perubahan cuaca mengganggu metabolisme tanaman.
- **D-3914** — Tahlili 3:118: al-Mumtahanah 60:8–9; pengkhianatan Bani Qainuqa'/Nadhir/Quraizhah sampai Khandaq; orang Kristen membantu penaklukan Spanyol dan pembebasan Mesir (Qibti vs Romawi); orang Kristen sebagai pejabat di bawah Umar/Bani Umayyah/Bani Abbas, bahkan duta besar.
- **D-3915** — Tahlili 3:120: Qatadah via Ibnu Jarir (kafir iri atas persatuan/kemenangan kaum Muslimin, bergembira atas perpecahan/kekalahan); sunatullah: setiap penantang Islam yang berilmu akan terungkap; sabar + takwa + tawakal.
- **D-3916** — **Tahlili eq vs sq: pola equran menghilangkan matn Arab MUNCUL KEMBALI rentang ini** (equran 0 kar Arab vs surahquran 1.076 kar Arab; selisih total 1.254 kar = 1.076 Arab + 178 artefak). Pola ini tidak muncul di 3:111–115 (0 kar Arab).
- **D-3917** — Jalalayn 3:118 *khabālan* manshub (huruf khafadh dihapus); 3:120 qiraat *lā yaḍirrukum* / *lā yaḍurrukum* dan *yaʿmalūna* dengan ya/ta.
- **D-3918** — Mokhtasar 3:117: kekufuran membatalkan pahala yang diharapkan.
- **D-3919** — **F-334: 0 8-gram bersama** antara Wajiz dan blok Mishbah ayat yang sama di kelima ayat — status F-334 TIDAK BERUBAH; tidak ada temuan baru untuk dieskalasi.
- **D-3920** — **Ringkas = Wajiz verbatim 5/5** (hanya artefak spasi/kutip; selisih total 3 kar).

### §7.4 — Validasi (D-3921–D-3930)

- **D-3921** — **9 akar baru, total akar lab 513 → 522 (512 TERVALIDASI, 10 DRAF)** — b-gh-ḍ, f-r-ḥ, f-w-h, gh-y-ẓ, k-y-d, kh-b-l, n-m-l, ʿ-ḍ-ḍ, ṣ-r-r (lihat §4.7).
- **D-3922** — Dua saksi ẓarf baru DIKUNCI: saksi 96 *wa-idhā* 3:119:9, saksi 97 *wa-idhā* 3:119:13 (lihat §4.9). Saksi bebas berikutnya 98.
- **D-3923** — **Bimas GAGAL ke-24, lubang 105 ayat (3:16–120)** (lihat D-3864).
- **D-3924** — **E8 ujaran malaikat 3:47 tetap TERBUKA s.d. 3:120** ("malaikat" ci = 0, "Jibril" ci = 0 di semua tafsir rentang ini).
- **D-3925** — **D-1472 kini 154/154 strong** (149+5; selisih hanya artefak tepi).
- **D-3926** — **D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞)**; tidak ada ayat-identik baru; frasa unik (1/1) rentang ini 127 (2-kata 53 + 3-kata 74).
- **D-3927** — **Halaman 65 BARU, dibuka 3:116** (lihat D-3872).
- **D-3928** — **Mishbah SEIMBANG 5/5** (lihat D-3905) — tidak ada ayat KOSONG pada rentang ini.
- **D-3929** — **Ringkas = Wajiz verbatim 5/5** (lihat D-3920); F-334 0 8-gram bersama (lihat D-3919).
- **D-3930** — **Tahlili eq vs sq: pola equran menghilangkan matn Arab MUNCUL KEMBALI** (1.076 kar Arab; lihat D-3916).

**Nomor D berikutnya: D-3931.**

## §8 — Paralelisme (D-1503)

**D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Kelima ayat rentang ini grup ukuran 1 (tidak ada ayat-identik baru). **Frasa unik (kata-murni 1/1) rentang ini: 127** — 2-kata 53 + 3-kata 74 (3:116 = 1, 3:117 = 28, 3:118 = 39, 3:119 = 38, 3:120 = 21).

**Tautan terkuat per ayat:**

- **3:116 ≡ 3:10** — *kafarū lan tugh'niya* 2/2; *l-lahi shayan wa-ulāika* 2/2; *alladhīna kafarū lan* 3/3; *lan tugh'niya* 3/3 (+58:17); *amwāluhum walā awlāduhum* 4/4; *wa-ulāika aṣḥābu l-nāri* 3/3; *aṣḥābu l-nāri* 20/20; *fīhā khālidūna* 19/19; *inna alladhīna kafarū* 18/18. Frasa 4+ kata: *inna l-ladhīna kafarū lan tugh'niya* 2/2 (3:10, 3:116); *wa-ulāika aṣḥābu l-nāri hum fīhā khālidūna* 3/3 (2:217, 3:116, 13:5).
- **3:117 ≡ 16:33** — *wamā ẓalamahumu l-lahu* 2/2; *anfusahum yaẓlimūna* 9/9; *ẓalamū anfusahum* 5/5.
- **3:118 ≡ 57:17** — *qad bayyannā lakumu l-āyāti* 2/2; *bayyannā lakumu* 2/2; *in kuntum taʿqilūna* 2/2 (+26:28); *lakumu l-āyāti* 7/7; *yāayyuhā alladhīna āmanū* 89/89.
- **3:119 ≡ 2:14** — *wa-idhā khalaw* 2/2; *āmannā wa-idhā khalaw* 2/2; *qālū āmannā wa-idhā* 3/3 (+2:76); *qālū āmannā* 11/11; *bidhāti l-ṣudūri* 12/12; *ʿalīmun bidhāti l-ṣudūri* 12/12.
- **3:120 ≡ 9:50** — *ḥasanatun tasu'hum* 2/2; *tasu'hum wa-in* 2/2; *wa-in taṣbirū watattaqū* 2/2 (+3:186); *taṣbirū watattaqū* 3/3 (+3:125); *bimā yaʿmalūna muḥīṭun* 2/2; *kayduhum shayan* 2/2 (+52:46); *lā yaḍurrukum* 2/2.

Semua frasa 4+ kata lainnya 1/1, kecuali *inna l-laha bimā yaʿmalūna muḥīṭun* (kata-murni 1/1, substring 2/2).

## §9 — Kumulatif dan keputusan koordinator

### §9.1 — Kumulatif

| Ukuran | s.d. 3:115 | Rentang ini | s.d. 3:120 |
|---|---|---|---|
| Token Surah 3 | 1.950 | +119 | **2.069** |
| Token Juz 4 | 373 | +119 | **492** |
| Total token lab | 8.066 | +119 | **8.185 (+ 29 kata Fatihah)** |
| Akar lab | 513 (503 T, 10 D) | +9 | **522 (512 T, 10 D)** |
| Saksi ẓarf | bebas 96 | +2 (DIKUNCI) | bebas 98 |
| Halaman mushaf | 64 | +1 (65) | 65 |
| Rukuk | 53 | — | 53 |
| Rubʿ | 26 | — | 26 |
| Lubang Bimas | 100 ayat (3:16–115) | +5 | **105 ayat (3:16–120)** |
| D-1472 | 149/149 strong | +5 | **154/154 strong** |
| D-1503 | 98/773, 97/772 | — | 98/773, 97/772 |
| Nomor D | D-3853 | D-3853–D-3930 | **D-3931** |

### §9.2 — Putusan koordinator (10 butir — DIKUNCI koordinator 2026-12-01)

1. **Saksi ẓarf 96 (*wa-idhā* 3:119:9) dan 97 (*wa-idhā* 3:119:13) — DIKUNCI.** Keduanya T tanpa akar → fungsi; preseden saksi 9 (*wa-idhā* 2:117:4) dan saksi 26 (*idhā* 2:156:2). *Idhā* adalah kata yang berbeda dari *idh* — D-1509/B5 tidak terpicu. Saksi bebas berikutnya **98** (D-3885, D-3886, D-3922).
2. **9 akar baru (b-gh-ḍ, f-r-ḥ, f-w-h, gh-y-ẓ, k-y-d, kh-b-l, n-m-l, ʿ-ḍ-ḍ, ṣ-r-r) — DIKUNCI sebagai TERVALIDASI.** Verifikasi jalur 2/3 lengkap (§4.7); 0-hit pola eksak diverifikasi ulang koordinator untuk kesembilannya; total akar lab 513 → **522** (512 TERVALIDASI, 10 DRAF) (D-3921).
3. **Asbab Hamka 3:118 dan tahlili 3:116 — TAHAN DRAF — DIKUNCI** (standar-korpus.md §11 C) sampai verifikasi dari sumber asbab primer (D-3893, D-3894).
4. **Perluas set pola pencarian asbab — DIPUTUSKAN: YA.** Tambah **2 pola standar: "turun berkenaan dengan" dan "diturunkanlah ayat ini"** (menjadi pola standar 6–7), **berlaku mulai rentang 3:121–125**. Hit baru dari pola tambahan tetap **diadjudikasi manual** — pemakaian biasa ("kitab yang diturunkan", kausal "sebab") tetap bukan klaim asbab, seperti yang sudah dipraktikkan tim pada rentang ini (D-3894).
5. **Bimas lubang ke-24 (105 ayat, 3:16–120) — TERBUKA, eskalasi ke agen induk — DIKUNCI.** Terjemahan 2019, latin, catatan kaki, waqf 3:116–120 masih TIDAK TERSEDIA (D-3864, D-3923).
6. **Hamka: penanda `(pangkal ayat 121)` tidak ada; penanda halaman 901 tidak ditemukan — DIKUNCI sebagai temuan TERBUKA.** Dari berkas-berkas ini tidak dapat diputus apakah ini celah OCR atau struktur cetakan — tindak lanjut: cek hamka02.txt/cetakan pada dossier berikutnya. Blok cetak ayat (118)–(120) di dalam segmen 117 (1.582 kar) sudah dikurangkan dari komentar proper (D-3902, D-3903, D-3904).
7. **Mishbah pdftotext AYAT 116/119/120 = 0 — DIKUNCI.** Isi ada di `mishbah2.txt`; pdftotext BUKAN saksi pengganti (D-3912).
8. **Pola equran menghilangkan matn Arab MUNCUL KEMBALI (1.076 kar Arab) — DIKUNCI sebagai temuan.** Pola ini 0× di 3:111–115 dan muncul kembali di rentang ini — variasi sumber equran per rentang; dicatat sebagai variasi sumber, bukan galat lab (D-3916, D-3930).
9. **Muqaddimah Juz 4 dirujuk ulang di §5.1.2 — jangan hitung ganda — DIKUNCI** (sudah tercatat di dossier 3:91–95).
10. **E8 ujaran malaikat 3:47 tetap TERBUKA s.d. 3:120 — DIKUNCI** (D-3924).

**Perubahan metode yang berlaku mulai rentang 3:121–125 (diputuskan koordinator 2026-12-01): set pola pencarian asbab diperluas dari 5 menjadi 7 frasa — tambah "turun berkenaan dengan" dan "diturunkanlah ayat ini".**

---

*Dossier selesai 2026-12-01. Berkas kerja tersimpan di `hidden_files/` (lihat header). Cross-check: OpenClaw BELUM DIKIRIM (jam gratis habis s.d. 7 Des 2026); Gemini BELUM DIJALANKAN (dijalankan agen induk) — lihat `crosscheck-ali-imran-3-116-120.md`.*
