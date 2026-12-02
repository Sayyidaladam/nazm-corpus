# Dossier Ali 'Imran — QS 3:111–115

**Rentang:** QS 3:111–115 (5 ayat). **Butir DRAF:** D-3787–D-3852 (66 butir, §7).
**Status dossier:** SELESAI, menunggu verifikasi koordinator 2026-12-01.
**Berkas kerja:** `analisis-teks-3-111-115.py` + `analisis-teks-3-111-115.json` / `-posisi.json` (teks), `fetch-3-111-115-qac.py` + `qac-3-111-115/` (84 halaman morfologi) + `parse-qac-3-111-115.py` / `morph-rows-3-111-115.json` (anotasi), `bayna-3-111-115.py` / `.json` (Bayna), `fetch-3-111-115.py` + `qc-3-111-115/` + `aqc-3-11{1..5}.json` + `qc-3-111-115.py` / `banding-3-111-115.py` / `.txt` (QC/AQC), `analisis-tafsir-3-111-115.py` / `.txt` + `hamka-3-111-115-segments.json` / `.txt` + `mishbah-3-111-115-segments.json` / `.txt` + `surahquran-3-111-115-parsed.json` (tafsir), `paralel-3-111-115.py` / `.txt`.

## Ringkasan eksekutif

- **Rentang: 3:111–115, 5 ayat.** Token: **84** (3:111 = 11; 3:112 = 35; 3:113 = 14; 3:114 = 15; 3:115 = 9). QAC = Quran.com API v4 (kata saja) = Bayna.co (tombol mentah) = Tanzil = 84, selisih 0. **Kumulatif Surah 3 s.d. 3:115 = 1.950 token; Juz 4 s.d. 3:115 = 373 token; total lab 8.066 token + 29 kata Fatihah**. Token spasi mentah 90 − 6 tanda mandiri = 84. 3:112 ayat terpanjang rentang ini (35 token, 331 kar); 3:115 ayat terpendek rentang ini (9 token, 84 kar). Tanda mandiri rentang ini 6 (ۖ×1, ۚ×2, ۞×1, ۗ×2).
- **Teks Arab 5/5 byte-identik Tanzil** (SHA-256 per ayat dihitung programatis dari berkas Tanzil). Syaddah 25, dagger 10, waslah 20, maddah 8, U+06DF 7, U+0654 2, tatweel 2, U+06E2 2, U+06E5 0, U+06E6 0, U+06E7 0, U+06ED 0, U+06D5 0. **Tidak ada codepoint baru vs Surah 2.** **Kumulatif Surah 3 BERUBAH: U+06E2 20 → 22** (3:112 kata #28 *l-anbiyāʾa*, 3:115 kata #8 *ʿalīmun*); **U+0654 19 → 21** (3:112 kata #25 *bi-āyāti*, 3:114 kata #4 *l-ākhiri*); U+06E5 tetap 17; U+06E6 tetap 18; U+06E7 tetap 6; U+06ED tetap 1. Quran.com `text_uthmani` strict **1/5** (hanya 3:115), 5/5 setelah strip tatweel; seri Surah 3: 26/115. AlQuranCloud `quran-uthmani` 0/5. Bayna.co **200**; tombol mentah 11/35/14/15/9 = QAC 5/5 (tanpa pemecahan senyawa *yā-* pada rentang ini).
- **Akar baru: SATU (d-b-r). Total akar lab NAIK 512 → 513 (503 TERVALIDASI, 10 DRAF).** Rentang: 46 akar berkonten berbeda, 47 lema (1 akar berlema >1: q-t-l 2 — *qātala* form III 3:111:6, *qatala* form I 3:112:27); lokus DRAF 7 (ʾ-l-h ×6, n-w-s ×1). Komposisi: **58 berkonten (51 T + 7 D) + 26 fungsi + 0 nama diri = 84**. Verifikasi keberadaan: **45/46 akar HIT** pola eksak `| akar |` atas 584 berkas `.md` di `hidden_files`; 1 akar 0-hit (d-b-r) diverifikasi jalur 2/3 (pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat §4.7).
- **Ẓarf: DUA saksi baru DIKUNCI koordinator 2026-12-01 — saksi 94 = *ayna* 3:112:4 (LOC, tanpa akar → fungsi) dan saksi 95 = *ānāʾa* 3:113:11 (T, ʾ-n-y → berkonten).** Penomoran per-lokus mengikuti preseden dan prinsip §11 B2; tidak ada lokus *ayna*/*ānāʾa* yang pernah menjadi saksi sebelumnya. Saksi bebas berikutnya **96**. Tidak ada lokus *idh* pada rentang ini.
- **Batas mushaf baru: SATU — rubʿ 26 dibuka 3:113.** Halaman 64, rukuk 53, juz 4 berlanjut (QC + AQC + Tanzil sepakat). Waqf kumulatif Tanzil s.d. 3:115 = 601 (ۖ194/ۗ158/ۚ210/ۙ6/ۘ4/ۛ4/۞25; delta ۖ+1, ۗ+2, ۚ+2, ۞+1).
- **Lubang Bimas berlanjut (kedua puluh tiga kalinya):** API 403 (34 byte), shell Angular 4.999 byte (ukuran sama persis dengan lubang ke-13 s.d. ke-22). Terjemahan 2019, latin, catatan kaki, waqf 3:111–115 TIDAK TERSEDIA (kosong, bukan DRAF-dari-payload). Catatan kaki terakhir terverifikasi tetap no. 86 (3:13). Lubang kini 100 ayat (3:16–115).
- **Tafsir TIDAK SEIMBANG — Mishbah 2/5 (3:111–113 KOSONG).** Hamka 5/5 (total segmen 18.626 kar; komentar proper ≈ 16.429 kar — minus header 125 kar + ekor kutipan 320 kar + blok cetak ayat 113–117 dan derau OCR 1.752 kar di segmen 112; segmen 3:112 terpanjang rentang ini, 6.115 kar), **Mishbah 2/5** — **3:111, 3:112, 3:113 KOSONG** (tidak ada uraian di blok AYAT 110 maupun di `mishbah2_pdftotext.txt`; blok AYAT 110 melompat dari komentar 3:110 langsung ke pembahasan frasa *yusāriʿūna fī l-khayrāt* 3:114); **3:114 hanya dibahas frasanya** (*yusāriʿūna*, ekor blok AYAT 110, 2.048 kar — bukan uraian ayat penuh); **3:115 penuh** (blok AYAT 115, 1.382 kar, komentar proper ≈ 1.196 kar), tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5. **Pola equran menghilangkan matn Arab — 0 kali rentang ini** (eq vs sq hanya artefak kutip/spasi/transliterasi; Arab 0 di kedua versi). **Pola ringkas–Mishbah (F-334): 0 8-gram bersama** di kelima ayat. **Ringkas = Wajiz verbatim 5/5** (hanya artefak spasi sebelum koma). **D-1472 kini 149/149 strong** (144+5 — selisih hanya artefak tepi).
- **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi** di 3:47–3:115 (TERBUKA) — "malaikat" (case-insensitive) = 1 di rentang ini (tahlili 3:114, tentang rukun iman — beriman kepada malaikat — bukan ujaran malaikat 3:47); "Jibril" (case-insensitive) = 0. Hamka, Mishbah, Jalalayn, Mokhtasar, Wajiz: 0/0.
- **Asbab baru — NOL klaim.** Tidak ada klaim sebab turun pada rentang ini di tafsir mana pun (pencarian "sebab turun"/"turunnya ayat"/"asbab"/"nuzul" = 0 di Hamka, Mishbah, tahlili, Wajiz, Jalalayn, Mokhtasar).
- **Paralelisme: D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Tidak ada ayat-identik baru (kelima ayat grup ukuran 1). Tautan terkuat: 3:112 ≡ 2:61 (rangkaian panjang *ḍuribat ʿalayhimu dh-dhillatu … bi-annahum kānū yakfurūna bi-āyāti l-lahi wa-yaqtulūna l-anbiyāʾa bighayri ḥaqqin dhālika bimā ʿaṣaw wa-kānū yaʿtadūn*); 3:114 ≡ 3:104/9:71 (*wayamurūna bil-maʿrūfi wa-yanhawna ʿani l-munkari*); 3:115 ≡ 9:44 (*wal-lahu ʿalīmun bil-muttaqīna* 2/2); 3:111 ≡ 59:12 (*thumma lā yunṣarūna* 2/2). Frasa unik (1/1) rentang ini: **95** — 2-kata 40 + 3-kata 55 (3:111 = 16, 3:112 = 36, 3:113 = 20, 3:114 = 12, 3:115 = 11).
- **66 butir DRAF baru D-3787–D-3852** (§7 sekuensial).

## §1 — Metadata

| Butir | Isi |
|---|---|
| Rentang | QS 3:111–115 (5 ayat) |
| Juz | Juz 4 (dibuka 3:93; s.d. 3:115 = 373 token) |
| Token | 84 (11/35/14/15/9) |
| Kumulatif Surah 3 | 1.950 (1.866 s.d. 3:110 + 84) |
| Kumulatif Juz 4 | 373 (289 s.d. 3:110 + 84) |
| Total lab | 8.066 token + 29 kata Fatihah (7.982 + 84) |
| Akar lab | **513 (503 TERVALIDASI, 10 DRAF)** — NAIK dari 512 (1 akar baru) |
| Akar rentang | 46 berbeda, 47 lema (44 TERVALIDASI + 2 DRAF) |
| Lokus DRAF | 7 (ʾ-l-h ×6, n-w-s ×1) |
| Nama diri | 0 |
| Saksi ẓarf baru | **2 — saksi 94 *ayna* 3:112:4, saksi 95 *ānāʾa* 3:113:11 (DIKUNCI); saksi bebas berikutnya 96** |
| Halaman mushaf | 64 (berlanjut; dibuka 3:109) |
| Rukuk | 53 (berlanjut; dibuka 3:110) |
| Rubʿ / hizb | **26 (BARU, dibuka 3:113; hizb 7)** |
| Catatan kaki terakhir terverifikasi | no. 86 (3:13) |
| Bimas | GAGAL ke-23 (403 + shell Angular 4.999 byte) — 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Tafsir | Hamka 5/5, **Mishbah 2/5 (3:111–113 KOSONG; 3:114 hanya frasa *yusāriʿūna*; 3:115 penuh)**, tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5 |
| F-334 | 0 8-gram bersama di kelima ayat; ringkas = Wajiz verbatim 5/5 |
| D-1472 | **149/149 strong** (144+5) |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah); tidak ada ayat-identik baru |
| Nomor D berikutnya | D-3853 |

## §2 — Standar edisi

Sama seperti dossier 3:106–110 dan seluruh seri Ali 'Imran (standar-korpus.md): teks Arab dari berkas Tanzil Uthmani v1.1 yang diunduh (SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — terverifikasi cocok sesi ini); morfologi QAC Leeds `wordmorphology.jsp` disilang Quran.com API v4 dan Bayna.co; terjemahan Kemenag 2019 dari bacaan langsung Bimas (GAGAL — lubang ke-23, lihat §3.4); Inggris Saheeh International (Quran.com resource 20); transliterasi SKB 1987; tafsir Hamka/Quraish Shihab/Kemenag diringkas kata-kata sendiri; **uraian kosong TIDAK BOLEH diisi dari tafsir lain**; qiraat selain Hafs seluruhnya DRAF; rasm Utsmani lapis utama, imla'i belum diputuskan; klasifikasi ẓarf per lokus dari halaman morfologi QAC; definisi token = token QAC; tanda waqf mandiri bukan token (D-62); **semua nomor lokus memakai penomoran kata QAC, BUKAN penomoran spasi-mentah**. Putusan validasi 2026-12-01 (standar-korpus.md §11) dipatuhi: A1 ʾ-l-h TAHAN DRAF (6 lokus pada rentang ini tetap DRAF, tidak diputus); A2 n-w-s TAHAN DRAF (1 lokus 3:112:13 tetap DRAF — Bayna memberi `data-r='ʾ-n-s'` di lokus itu, lihat §4.10); A11 cakupan ṣ-l-w (DRAF hanya lema *aṣ-ṣalāh* — tidak ada lokus ṣ-l-w pada rentang ini, tidak terpicu); B1 D-48 tetap KONFLIK; B2 tolak konsolidasi saksi ʿinda (diterapkan sebagai prinsip per-lokus — *ayna* 3:112:4 dan *ānāʾa* 3:113:11 masing-masing mendapat nomor baru (DIKUNCI koordinator 2026-12-01), bukan lokus saksi lama; lihat §4.9); B3 terima n-d-y untuk 2:171:12 (tidak ada lokus *nidāʾ* pada rentang ini); B4 *kullamā* TAHAN DRAF untuk 2:87:17/2:100:1 (tidak ada lokus *kullamā* pada rentang ini); B5 D-1509 TAHAN DRAF (tidak ada lokus *idh* pada rentang ini); C semua asbab TAHAN DRAF sampai verifikasi primer (tidak ada klaim asbab baru pada rentang ini, lihat §5.8); F4 penilaian koordinator Juz 3 diterima, klausul f-ʾ-y MOOT (tidak ada lokus f-ʾ-y pada rentang ini); F5 F-334 DITERIMA sebagai temuan lab (ringkas = Wajiz verbatim 5/5 rentang ini — dengan 0 8-gram bersama, lihat §5.4); E8 ujaran malaikat 3:47 tetap TERBUKA. **Muqaddimah Juz 4 (10.644 kar) sudah tercatat di dossier 3:91–95** (standar-korpus.md §11, catatan koordinator — cetakan Al-Azhar memulai Juz 4 pada 3:92, mushaf standar pada 3:93) — **dirujuk ulang di sini (§5.1.2), jangan hitung ganda**. **Metode yang berlaku:** strong-normalizer D-1472 kupas "?", ’/', ".", '"', "!" di ujung (berulang, bersama spasi); pemeriksaan E8 case-insensitive ("malaikat" DAN "Malaikat"). **Makna lema-lemma dari 7 akar baru 3:101–105 (ʿ-ṣ-m, ḥ-b-l, ṣ-b-ḥ, sh-f-w, ḥ-f-r, n-q-dh, n-k-r) belum diputus** — satu di antaranya muncul lagi di rentang ini (*biḥablin/waḥablin* 3:112:8, 3:112:11, ḥ-b-l) dan maknanya TIDAK dinaikkan tanpa putusan (lihat §4.10).

## §3 — Teks dan terjemahan

### §3.1 — Teks Arab (Tanzil, verbatim) dan hitungan token

Berkas Tanzil `hidden_files/tanzil/quran-uthmani-txt2.txt` terverifikasi SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (cocok) sebelum ekstraksi. Teks di bawah ini diekstrak programatis dari berkas itu, bukan disalin dari web.

**3:111** — لَن يَضُرُّوكُمْ إِلَّآ أَذًى ۖ وَإِن يُقَٰتِلُوكُمْ يُوَلُّوكُمُ ٱلْأَدْبَارَ ثُمَّ لَا يُنصَرُونَ

**3:112** — ضُرِبَتْ عَلَيْهِمُ ٱلذِّلَّةُ أَيْنَ مَا ثُقِفُوٓا۟ إِلَّا بِحَبْلٍ مِّنَ ٱللَّهِ وَحَبْلٍ مِّنَ ٱلنَّاسِ وَبَآءُو بِغَضَبٍ مِّنَ ٱللَّهِ وَضُرِبَتْ عَلَيْهِمُ ٱلْمَسْكَنَةُ ۚ ذَٰلِكَ بِأَنَّهُمْ كَانُوا۟ يَكْفُرُونَ بِـَٔايَٰتِ ٱللَّهِ وَيَقْتُلُونَ ٱلْأَنۢبِيَآءَ بِغَيْرِ حَقٍّ ۚ ذَٰلِكَ بِمَا عَصَوا۟ وَّكَانُوا۟ يَعْتَدُونَ

**3:113** — ۞ لَيْسُوا۟ سَوَآءً ۗ مِّنْ أَهْلِ ٱلْكِتَٰبِ أُمَّةٌ قَآئِمَةٌ يَتْلُونَ ءَايَٰتِ ٱللَّهِ ءَانَآءَ ٱلَّيْلِ وَهُمْ يَسْجُدُونَ

**3:114** — يُؤْمِنُونَ بِٱللَّهِ وَٱلْيَوْمِ ٱلْـَٔاخِرِ وَيَأْمُرُونَ بِٱلْمَعْرُوفِ وَيَنْهَوْنَ عَنِ ٱلْمُنكَرِ وَيُسَٰرِعُونَ فِى ٱلْخَيْرَٰتِ وَأُو۟لَٰٓئِكَ مِنَ ٱلصَّٰلِحِينَ

**3:115** — وَمَا يَفْعَلُوا۟ مِنْ خَيْرٍ فَلَن يُكْفَرُوهُ ۗ وَٱللَّهُ عَلِيمٌۢ بِٱلْمُتَّقِينَ

| Ayat | Token | Karakter | Byte | SHA-256 |
|---|---|---|---|---|
| 3:111 | 11 | 100 | 189 | `499fa6d992c09063a6e8a46904a40f880d6828b20536d85feecc550e3e17c88e` |
| 3:112 | 35 | 331 | 626 | `dd092dd693ebea0f7cbe1c35dcd3a10f79e74b6644c882319473223585efd202` |
| 3:113 | 14 | 130 | 245 | `6b2e40d15456fc66c490fb1f655e713e49a97343191e54ae35ab69d295ee3cfa` |
| 3:114 | 15 | 169 | 324 | `b4d2ad008ee4f35b9899b16f5440778fbcff8b3ba4e103a329e095c653c169a3` |
| 3:115 | 9 | 84 | 159 | `9f2c6eb8bce32da930adb34ae567b5cd21b54634e89d9437c7fa7e1e9dfbca2d` |

**Total rentang: 84 token** (11 + 35 + 14 + 15 + 9). **Kumulatif Surah 3 s.d. 3:115 = 1.950 token** (1.866 s.d. 3:110 + 84). **Kumulatif Juz 4 s.d. 3:115 = 373 token** (289 s.d. 3:110 + 84). **Total lab = 8.066 token + 29 kata Fatihah** (7.982 + 84). 3:112 ayat terpanjang rentang ini (35 token, 331 kar); 3:115 ayat terpendek rentang ini (9 token, 84 kar). Tanda mandiri rentang ini: 3:111 ۖ×1 (sesudah kata QAC #4), 3:112 ۚ×2 (sesudah kata QAC #20 dan #30), 3:113 ۞×1 (sebelum kata QAC #1) dan ۗ×1 (sesudah kata QAC #2), 3:115 ۗ×1 (sesudah kata QAC #6) — total 6 tanda mandiri (3:114 tanpa tanda mandiri).

| Ayat | QAC | Token spasi mentah Tanzil | Tanda mandiri (bukan token) | Selisih QAC vs naif |
|---|---|---|---|---|
| 3:111 | 11 | 12 | 1 (ۖ×1) | 0 |
| 3:112 | 35 | 37 | 2 (ۚ×2) | 0 |
| 3:113 | 14 | 16 | 2 (۞×1, ۗ×1) | 0 |
| 3:114 | 15 | 15 | 0 | 0 |
| 3:115 | 9 | 10 | 1 (ۗ×1) | 0 |
| **Total** | **84** | **90** | **6** | **0** |

Selisih token spasi mentah (90) vs QAC (84) = 6, sepenuhnya dijelaskan 6 tanda mandiri. QAC = kata berjenis `word` pada array `words` Quran.com API v4 (11/35/14/15/9 — kata berjenis `end` di akhir tiap ayat dikeluarkan, konvensi yang sama seperti rentang sebelumnya); Bayna.co (tombol 11/35/14/15/9 = QAC 5/5 — lihat §3.8; tidak ada pemecahan senyawa *yā-* pada rentang ini). Hitung naif atas seluruh Surah 3 s.d. 3:115: 2.065 token spasi − 111 tanda mandiri − 4 kata basmalah 3:1 (D-2086) = **1.950** — cocok dengan kumulatif (dihitung ulang sesi ini dari berkas Tanzil).

### §3.2 — Syaddah, tatweel, dan codepoint khusus (Tanzil)

**Syaddah 25; dagger-alif 10; waslah 20; maddah 8; sukun bundar U+06DF 7; hamzah-di-atas U+0654 2; tatweel 2; U+06E2 2; U+06E5 0; U+06E6 0; U+06E7 0; U+06ED 0; tanwin fathatan 2, dammatan 3, kasratan 5; sukun U+0652 44.** Per ayat (nomor kata = penomoran QAC — diverifikasi programatis dari berkas Tanzil, `analisis-teks-3-111-115-posisi.json`):

- **3:111** — syaddah 4 (kata QAC #2 `yaḍurrūkum`, #3 `illā`, #7 `yuwallūkumu`, #9 `thumma`), dagger 1 (kata #6 `yuqātilūkum`), waslah 1 (kata #8 `l-adbāra`), maddah 1 (kata #3), sukun 4 (kata #2, #6, #8 ×2), fathatan 1 (kata #4 `adhan`).
- **3:112** — syaddah 13 (kata #3 `l-dhilatu` ×2, #7 `illā`, #9 `thuqifū`, #10 `l-lahi`, #12 `waḥablin`, #13 `l-nāsi`, #16 `mina`, #17 `l-lahi`, #22 `bi-annahum`, #26 `l-lahi`, #30 `ḥaqqin`, #34 `wakānū`), dagger 3 (kata #21 `dhālika`, #25 `biāyāti`, #31 `dhālika`), waslah 7 (kata #3, #10, #13, #17, #20 `l-maskanatu`, #26, #28 `l-anbiyāʾa`), maddah 3 (kata #6 `thuqifū`, #14 `wabāʾū`, #28), sukun 15 (kata #1 `ḍuribat`, #2 `ʿalayhimu`, #4 `ayna`, #8 `biḥablin`, #11 `waḥablin`, #18 `waḍuribat`, #19 `ʿalayhimu`, #20 ×2, #22 `bi-annahum`, #24 `yakfurūna`, #27 `wayaqtulūna`, #28, #29 `bighayri`, #35 `yaʿtadūna`), **U+06DF 4 (kata #6, #23 `kānū`, #33 `ʿaṣaw`, #34)**, **U+0654 1 (kata #25 `bi-āyāti`)**, **tatweel 1 (kata #25)**, **U+06E2 1 (kata #28 `l-anbiyāʾa`)**, kasratan 4 (kata #8, #11, #15 `bighaḍabin`, #30).
- **3:113** — syaddah 4 (kata #3 `min`, #6 `ummatun`, #10 `l-lahi`, #12 `al-layli`), dagger 2 (kata #5 `l-kitābi`, #9 `āyāti`), waslah 3 (kata #5, #10, #12), maddah 3 (kata #2 `sawāʾan`, #7 `qāʾimatun`, #11 `ānāʾa`), sukun 8 (kata #1 `laysū`, #3, #4 `ahli`, #5, #8 `yatlūna`, #12, #13 `wahum`, #14 `yasjudūna`), **U+06DF 1 (kata #1)**, fathatan 1 (kata #2), dammatan 2 (kata #6, #7).
- **3:114** — syaddah 2 (kata #2 `bil-lahi`, #15 `l-ṣāliḥīna`), dagger 4 (kata #10 `wayusāriʿūna`, #12 `l-khayrāti`, #13 `wa-ulāʾika`, #15), waslah 7 (kata #2, #3 `wal-yawmi`, #4 `l-ākhiri`, #6 `bil-maʿrūfi`, #9 `l-munkari`, #12, #15), maddah 1 (kata #13), sukun 12 (kata #1 `yuʾminūna`, #3 ×2, #4, #5 `wayamurūna`, #6 ×2, #7 `wayanhawna` ×2, #9, #12 ×2), **U+06DF 1 (kata #13)**, **U+0654 1 (kata #4 `l-ākhiri`)**, **tatweel 1 (kata #4)**.
- **3:115** — syaddah 2 (kata #7 `wal-lahu`, #9 `bil-mutaqīna`), waslah 2 (kata #7, #9), sukun 5 (kata #2 `yafʿalū`, #3 `min`, #4 `khayrin`, #6 `yukʿfarūhu`, #9), **U+06DF 1 (kata #2)**, **U+06E2 1 (kata #8 `ʿalīmun`)**, dammatan 1 (kata #8), kasratan 1 (kata #4).

**Tidak ada codepoint baru vs Surah 2** (himpunan codepoint rentang ini ⊆ himpunan Surah 2 — diverifikasi programatis atas seluruh 6.236 baris Tanzil). U+06D5 di teks Tanzil rentang ini = 0; **U+06D5 = 0 di seluruh berkas Tanzil** (dihitung ulang sesi ini). **Kumulatif Surah 3 s.d. 3:115 BERUBAH: U+06E2 20 → 22; U+0654 19 → 21; U+06E5 tetap 17; U+06E6 tetap 18; U+06E7 tetap 6; U+06ED tetap 1** (dari rentang sebelumnya). **Tatweel 2 di Tanzil rentang ini** (3:112 kata #25, 3:114 kata #4 — bandingkan §3.8: Quran.com menambah tatweel di atasnya).

### §3.3 — Transliterasi Latin Bimas — TIDAK TERSEDIA

Medan `latin` API Bimas untuk 3:111–115 **tidak dapat diperoleh sesi ini**: live re-fetch GAGAL (D-3798) dan tidak ada payload tersimpan untuk ayat-ayat ini. **Tidak ada latin yang dikutip di berkas ini.** Jangan isi dari Quran.com atau dari ingatan. Perlu pembacaan langsung ulang (live browser) seperti D-2106.

### §3.4 — Terjemahan Kemenag Edisi Penyempurnaan 2019 — TIDAK TERSEDIA

Medan `translation` API Bimas untuk 3:111–115 **tidak dapat diperoleh sesi ini** (alasan yang sama, D-3798). **Tidak ada terjemahan 2019 yang dikutip di berkas ini — baik verbatim maupun parafrasa.** Perbandingan redaksi §3.7 di bawah ini hanya memuat R33 dan pra-2019; kolom 2019 dikosongkan dengan sengaja dan ditandai TIDAK TERSEDIA. Perlu pembacaan langsung ulang (live browser).

### §3.5 — Catatan kaki Bimas — TIDAK DIKETAHUI

Apakah ada catatan kaki Kemenag di 3:111–115 **tidak diketahui sesi ini** (Bimas tidak terbaca; tidak ada payload). **Jangan tulis "tidak ada catatan kaki"** — itu klaim yang belum terverifikasi. Nomor catatan kaki terakhir yang terverifikasi tetap **no. 86 (3:13)**.

### §3.6 — Terjemahan Inggris — Saheeh International (Quran.com API v4, resource 20)

#### QS 3:111

They will not harm you except for [some] annoyance. And if they fight you, they will show you their backs [i.e., retreat]; then they will not be aided.

#### QS 3:112

They have been put under humiliation [by Allāh] wherever they are overtaken, except for a rope [i.e., covenant] from Allāh and a rope [i.e., treaty] from the people [i.e., the Muslims]. And they have drawn upon themselves anger from Allāh and have been put under destitution. That is because they disbelieved in [i.e., rejected] the verses of Allāh and killed the prophets without right. That is because they disobeyed and [habitually] transgressed.

#### QS 3:113

They are not [all] the same; among the People of the Scripture is a community standing [in obedience], reciting the verses of Allāh during periods of the night and prostrating [in prayer].

#### QS 3:114

They believe in Allāh and the Last Day, and they enjoin what is right and forbid what is wrong and hasten to good deeds. And those are among the righteous.

#### QS 3:115

And whatever good they do - never will it be denied them. And Allāh is Knowing of the righteous.

`<sup>` pada Saheeh: **3:112 = 1, 3:113 = 1, 3:111/3:114/3:115 = 0**. U+00AD (soft hyphen) = 0 pada kelima Saheeh (diperiksa atas payload JSON mentah). Hitung petik ganda `"` Saheeh: **0 di kelima ayat**. **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi** di 3:47–3:115 (TERBUKA) — satu sebutan "malaikat" pada rentang ini (tahlili 3:114, tentang rukun iman) bukan ujaran malaikat 3:47 (lihat §5.7). **Tim tafsir yang memutus** status ujaran 3:47.

### §3.7 — Perbandingan redaksi: 2019 (TIDAK TERSEDIA) vs Quran.com resource 33 vs pra-2019

Resource 33 (R33) adalah redaksi ketiga, bukan saksi 2019. Teks R33 diambil verbatim dari payload API Quran.com v4; pra-2019 dari AlQuranCloud edisi `id.indonesian`. **Kolom 2019 dikosongkan dengan sengaja (TIDAK TERSEDIA — D-3798).**

- **3:111** — 2019: TIDAK TERSEDIA. / R33: 'Mereka tidak akan membahayakan kamu, kecuali gangguan-gangguan kecil saja, dan jika mereka memerangi kamu, niscaya mereka mundur berbalik ke belakang (kalah). Selanjutnya mereka tidak mendapat pertolongan.' / pra-2019: 'Mereka sekali-kali tidak akan dapat membuat mudharat kepada kamu, selain dari gangguan-gangguan celaan saja, dan jika mereka berperang dengan kamu, pastilah mereka berbalik melarikan diri ke belakang (kalah). Kemudian mereka tidak mendapat pertolongan.'
- **3:112** — 2019: TIDAK TERSEDIA. / R33: 'Mereka diliputi kehinaan di mana saja mereka berada, kecuali jika mereka (berpegang) pada tali (agama) Allah dan tali (perjanjian) dengan manusia. Mereka mendapat murka dari Allah dan (selalu) diliputi kesengsaraan. Yang demikian itu karena mereka mengingkari ayat-ayat Allah dan membunuh para nabi, tanpa hak (alasan yang benar). Yang demikian itu karena mereka durhaka dan melampaui batas.' / pra-2019: 'Mereka diliputi kehinaan di mana saja mereka berada, kecuali jika mereka berpegang kepada tali (agama) Allah dan tali (perjanjian) dengan manusia, dan mereka kembali mendapat kemurkaan dari Allah dan mereka diliputi kerendahan. Yang demikian itu karena mereka kafir kepada ayat-ayat Allah dan membunuh para nabi tanpa alasan yang benar. Yang demikian itu disebabkan mereka durhaka dan melampaui batas.'
- **3:113** — 2019: TIDAK TERSEDIA. / R33: 'Mereka itu tidak (seluruhnya) sama. Di antara Ahli Kitab ada golongan yang jujur, mereka membaca ayat-ayat Allah pada malam hari, dan mereka (juga) bersujud (salat).' / pra-2019: 'Mereka itu tidak sama; di antara Ahli Kitab itu ada golongan yang berlaku lurus, mereka membaca ayat-ayat Allah pada beberapa waktu di malam hari, sedang mereka juga bersujud (sembahyang).'
- **3:114** — 2019: TIDAK TERSEDIA. / R33: 'Mereka beriman kepada Allah dan hari akhir, menyuruh (berbuat) yang makruf, dan mencegah dari yang mungkar dan bersegera (mengerjakan) berbagai kebajikan. Mereka termasuk orang-orang saleh.' / pra-2019: 'Mereka beriman kepada Allah dan hari penghabisan, mereka menyuruh kepada yang ma'ruf, dan mencegah dari yang munkar dan bersegera kepada (mengerjakan) pelbagai kebajikan; mereka itu termasuk orang-orang yang saleh.'
- **3:115** — 2019: TIDAK TERSEDIA. / R33: 'Dan kebajikan apa pun yang mereka kerjakan, tidak ada yang mengingkarinya. Dan Allah Maha Mengetahui orang-orang yang bertakwa.' / pra-2019: 'Dan apa saja kebajikan yang mereka kerjakan, maka sekali-kali mereka tidak dihalangi (menenerima pahala)nya; dan Allah Maha Mengetahui orang-orang yang bertakwa.'

Penanda catatan kaki inline R33: **3:113 = 1, ayat lain 0**. U+00AD = 0 di semua teks R33 rentang ini (diperiksa dari JSON mentah — tidak perlu pembersihan). Hitung petik ganda `"` R33: **0 di kelima ayat**; pra-2019: **0 di kelima ayat**. Catatan redaksi lain: pra-2019 3:111 memakai "membuat mudharat" + "gangguan-gangguan celaan" + "berbalik melarikan diri" (R33: "membahayakan" + "gangguan-gangguan kecil" + "mundur berbalik ke belakang"); pra-2019 3:112 memakai "kembali mendapat kemurkaan" + "diliputi kerendahan" + "kafir kepada" + "disebabkan" (R33: "mendapat murka" + "diliputi kesengsaraan" + "mengingkari" + "karena"); pra-2019 3:113 memakai "berlaku lurus" + "pada beberapa waktu" + "bersujud (sembahyang)" (R33: "jujur" + "pada malam hari" + "bersujud (salat)"); pra-2019 3:114 memakai "hari penghabisan" + "bersegera kepada (mengerjakan) pelbagai kebajikan" (R33: "hari akhir" + "bersegera (mengerjakan) berbagai kebajikan"); pra-2019 3:115 memakai "tidak dihalangi (menenerima pahala)nya" — ejaan "menenerima" apa adanya dari payload — (R33: "tidak ada yang mengingkarinya").

### §3.8 — Quran.com `text_uthmani` vs Tanzil; AlQuranCloud vs Tanzil; batas mushaf

**Quran.com `text_uthmani`: 1/5 identik strict** (hanya 3:115) — keempat ayat lain berbeda hanya oleh tatweel. Beda tatweel QC (posisi kata QAC): 3:111 kata #6 `yuqātilūkum` ×1; 3:112 kata #25 `bi-āyāti` ×1 tambahan (QC 2 tatweel pada kata itu vs Tanzil 1); 3:113 kata #5 `l-kitābi` ×1, kata #9 `āyāti` ×1; 3:114 kata #10 `wayusāriʿūna` ×1, kata #13 `wa-ulāʾika` ×1, kata #15 `l-ṣāliḥīna` ×1 (kata #4 `l-ākhiri` sama dengan Tanzil, 1 tatweel di kedua versi). Total tatweel QC = 9 vs Tanzil = 2; **sisipan bersih QC di atas Tanzil = 7**. **5/5 identik setelah strip tatweel.** Seri identik Surah 3 s.d. 3:115: **26/115** strict (25/110 + 1/5). Waqf Quran.com = Tanzil 5/5 (3:111 ۖ×1; 3:112 ۚ×2; 3:113 ۞×1, ۗ×1; 3:115 ۗ×1).

**AlQuranCloud edisi `quran-uthmani` eksplisit (saksi sekunder, D-138): 0/5 identik.** Beda pada kelima ayat: **tambahan mīm kecil U+06ED ×4 dan tambahan U+06E2 ×5 di atas Tanzil, plus 1 substitusi** — 3:111 kata #4 `adhan` (AQC `أَذًۭى`, U+06ED ×1 sesudah fathatan); 3:112 kata #8 `biḥablin`, #11 `waḥablin`, #15 `bighaḍabin`, #30 `ḥaqqin` (AQC menambahkan U+06E2 ×4, semuanya sesudah kasratan; AQC total U+06E2 = 5 termasuk U+06E2 Tanzil sendiri pada kata #28 `l-anbiyāʾa`); 3:113 kata #2 `sawāʾan` (U+06ED ×1 sesudah fathatan), kata #6 `ummatun` dan #7 `qāʾimatun` (U+06ED ×1 masing-masing sesudah dammatan); 3:114 kata #4: **substitusi** — Tanzil `ٱلْـَٔاخِرِ` (tatweel + hamzah-di-atas U+0654) vs AQC `ٱلْءَاخِرِ` (hamzah mandiri U+0621, tanpa tatweel dan tanpa U+0654); 3:115 kata #4 `khayrin` (AQC menambahkan U+06E2 ×1 sesudah kasratan; AQC total U+06E2 = 2 termasuk U+06E2 Tanzil sendiri pada kata #8 `ʿalīmun`). **Tidak ada tambahan U+06E6/U+06E7 pada rentang ini.** Total AQC rentang ini: U+06ED ×4 tambahan, U+06E2 ×5 tambahan, 1 substitusi. Waqf AQC = Tanzil 5/5. Perbedaan-perbedaan ini sistematis (edisi), bukan alasan mengubah saksi utama (Tanzil); dicatat sebagai perbedaan edisi.

**Bayna.co — 200** (`bayna.co/en/koran/3/`, halaman utama surah). Jumlah tombol kata mentah `class="w"` per ayat: 11/35/14/15/9 — **sama persis dengan QAC, tanpa gabung apa pun** (tidak ada pemecahan senyawa *yā-* pada rentang ini); tombol = QAC **5/5 (11/35/14/15/9)**. Meta per ayat "11/35/14/15/9 words" = hitungan tombol mentah. Teks Arab cocok dengan Tanzil 5/5 (ortografi sederhana); waqf = Tanzil 5/5 (3:111 ۖ×1; 3:112 ۚ×2; 3:113 ۞×1, ۗ×1; 3:115 ۗ×1). **Satu mismatch `data-r` Bayna vs QAC** (lihat §4.10): 3:112:13 *l-nāsi* — Bayna `data-r='أنس'` (ʾ-n-s) vs QAC n-w-s.

**Batas mushaf (tiga saksi: QC + AQC + Tanzil): SATU BATAS BARU rentang ini.**

- **Rubʿ 26 (BARU, dibuka 3:113).** QC `rub_el_hizb_number` + AQC `hizbQuarter` sepakat: **25 untuk 3:111–3:112; 26 untuk 3:113–3:115** (rubʿ 25 berakhir di 3:112).
- **Halaman 64 berlanjut.** QC `page_number` + AQC `page` sepakat: **64 untuk 3:111–3:115**.
- **Rukuk 53 berlanjut.** QC `ruku_number` + AQC `ruku` sepakat: **53 untuk 3:111–3:115**.
- **Juz 4 (dibuka 3:93) berlanjut.** QC `juz_number` + AQC `juz` sepakat: **4 untuk 3:111–3:115**. Total Juz 4 s.d. 3:115 = **373 token** (289 s.d. 3:110 + 84).

## §4 — Anotasi

**Sumber morfologi:** QAC Leeds `wordmorphology.jsp` (84 lokus, `location=(3:V:I)`), disilang Quran.com API v4 dan Bayna.co. **Semua nomor lokus memakai penomoran kata QAC** (bukan penomoran spasi-mentah). Status: TERVALIDASI = akar sudah ada di lab dan terverifikasi; DRAF = akar menunggu putusan manusia (ʾ-l-h, n-w-s — TIDAK diputus di sini); BARU = akar baru 0-hit (**1 akar baru sesi ini**: d-b-r — lihat §4.7); F = fungsi (tanpa akar). Berkas kerja: `morph-rows-3-111-115.json` (84 baris).

### §4.1 — QS 3:111 (11 kata: 6 berkonten + 5 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:111:1 | لَن | lan | NEG | — | F |
| 3:111:2 | يَضُرُّوكُمْ | yaḍurrūkum | V (imperfect, 3mpl, subjunctive) + PRON | ḍ-r-r | TERVALIDASI |
| 3:111:3 | إِلَّآ | illā | EXP | — | F |
| 3:111:4 | أَذًى | adhan | N (accusative, masc, indef.) | ʾ-dh-y | TERVALIDASI |
| 3:111:5 | وَإِن | wa-in | REM + COND | — | F |
| 3:111:6 | يُقَٰتِلُوكُمْ | yuqātilūkum | V (form III, imperfect, 3mpl, jussive) + PRON | q-t-l | TERVALIDASI |
| 3:111:7 | يُوَلُّوكُمُ | yuwallūkumu | V (form II, imperfect, 3mpl, jussive) + PRON | w-l-y | TERVALIDASI |
| 3:111:8 | ٱلْأَدْبَارَ | l-adbāra | N (accusative, masc, pl) | d-b-r | TERVALIDASI (akar baru sesi ini) |
| 3:111:9 | ثُمَّ | thumma | CONJ | — | F |
| 3:111:10 | لَا | lā | NEG | — | F |
| 3:111:11 | يُنصَرُونَ | yunṣarūna | V (passive imperfect, 3mpl) + PRON | n-ṣ-r | TERVALIDASI |

### §4.2 — QS 3:112 (35 kata: 23 berkonten + 12 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:112:1 | ضُرِبَتْ | ḍuribat | V (passive perfect, 3fsg) | ḍ-r-b | TERVALIDASI |
| 3:112:2 | عَلَيْهِمُ | ʿalayhimu | P + PRON (3mpl) | — | F |
| 3:112:3 | ٱلذِّلَّةُ | l-dhilatu | N (nominative, fem) | dh-l-l | TERVALIDASI |
| 3:112:4 | أَيْنَ | ayna | LOC (location adverb) | — | F |
| 3:112:5 | مَا | mā | REL | — | F |
| 3:112:6 | ثُقِفُوٓا۟ | thuqifū | V (passive perfect, 3mpl) + PRON | th-q-f | TERVALIDASI |
| 3:112:7 | إِلَّا | illā | EXP | — | F |
| 3:112:8 | بِحَبْلٍ | biḥablin | P + N (genitive, masc, indef.) | ḥ-b-l | TERVALIDASI |
| 3:112:9 | مِّنَ | mina | P | — | F |
| 3:112:10 | ٱللَّهِ | l-lahi | PN (genitive) | ʾ-l-h | **DRAF** |
| 3:112:11 | وَحَبْلٍ | waḥablin | CONJ + N (genitive, masc, indef.) | ḥ-b-l | TERVALIDASI |
| 3:112:12 | مِّنَ | mina | P | — | F |
| 3:112:13 | ٱلنَّاسِ | l-nāsi | N (genitive, masc, pl) | n-w-s | **DRAF** |
| 3:112:14 | وَبَآءُو | wabāū | CONJ + V (perfect, 3mpl) + PRON | b-w-ʾ | TERVALIDASI |
| 3:112:15 | بِغَضَبٍ | bighaḍabin | P + N (genitive, masc, indef.) | gh-ḍ-b | TERVALIDASI |
| 3:112:16 | مِّنَ | mina | P | — | F |
| 3:112:17 | ٱللَّهِ | l-lahi | PN (genitive) | ʾ-l-h | **DRAF** |
| 3:112:18 | وَضُرِبَتْ | waḍuribat | CONJ + V (passive perfect, 3fsg) | ḍ-r-b | TERVALIDASI |
| 3:112:19 | عَلَيْهِمُ | ʿalayhimu | P + PRON (3mpl) | — | F |
| 3:112:20 | ٱلْمَسْكَنَةُ | l-maskanatu | N (nominative, fem) | s-k-n | TERVALIDASI |
| 3:112:21 | ذَٰلِكَ | dhālika | DEM (msg) | — | F |
| 3:112:22 | بِأَنَّهُمْ | bi-annahum | P + ACC + PRON (3mpl) | — | F |
| 3:112:23 | كَانُوا۟ | kānū | V (perfect, 3mpl) + PRON | k-w-n | TERVALIDASI |
| 3:112:24 | يَكْفُرُونَ | yakfurūna | V (imperfect, 3mpl) + PRON | k-f-r | TERVALIDASI |
| 3:112:25 | بِـَٔايَٰتِ | biāyāti | P + N (genitive, fem, pl) | ʾ-y-y | TERVALIDASI |
| 3:112:26 | ٱللَّهِ | l-lahi | PN (genitive) | ʾ-l-h | **DRAF** |
| 3:112:27 | وَيَقْتُلُونَ | wayaqtulūna | CONJ + V (imperfect, 3mpl) + PRON | q-t-l | TERVALIDASI |
| 3:112:28 | ٱلْأَنۢبِيَآءَ | l-anbiyāa | N (accusative, masc, pl) | n-b-ʾ | TERVALIDASI |
| 3:112:29 | بِغَيْرِ | bighayri | P + N (genitive, masc) | gh-y-r | TERVALIDASI |
| 3:112:30 | حَقٍّ | ḥaqqin | N (genitive, masc, indef.) | ḥ-q-q | TERVALIDASI |
| 3:112:31 | ذَٰلِكَ | dhālika | DEM (msg) | — | F |
| 3:112:32 | بِمَا | bimā | P + SUB | — | F |
| 3:112:33 | عَصَوا۟ | ʿaṣaw | V (perfect, 3mpl) + PRON | ʿ-ṣ-y | TERVALIDASI |
| 3:112:34 | وَّكَانُوا۟ | wakānū | CONJ + V (perfect, 3mpl) + PRON | k-w-n | TERVALIDASI |
| 3:112:35 | يَعْتَدُونَ | yaʿtadūna | V (form VIII, imperfect, 3mpl) + PRON | ʿ-d-w | TERVALIDASI |

### §4.3 — QS 3:113 (14 kata: 12 berkonten + 2 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:113:1 | لَيْسُوا۟ | laysū | V (perfect, 3mpl, sister of *kāna*) + PRON | l-y-s | TERVALIDASI |
| 3:113:2 | سَوَآءً | sawāan | N (accusative, masc, indef.) | s-w-y | TERVALIDASI |
| 3:113:3 | مِّنْ | min | P | — | F |
| 3:113:4 | أَهْلِ | ahli | N (genitive, masc) | ʾ-h-l | TERVALIDASI |
| 3:113:5 | ٱلْكِتَٰبِ | l-kitābi | N (genitive, masc) | k-t-b | TERVALIDASI |
| 3:113:6 | أُمَّةٌ | ummatun | N (nominative, fem, sg, indef.) | ʾ-m-m | TERVALIDASI |
| 3:113:7 | قَآئِمَةٌ | qāimatun | ADJ (nominative, fem, indef., active participle) | q-w-m | TERVALIDASI |
| 3:113:8 | يَتْلُونَ | yatlūna | V (imperfect, 3mpl) + PRON | t-l-w | TERVALIDASI |
| 3:113:9 | ءَايَٰتِ | āyāti | N (accusative, fem, pl) | ʾ-y-y | TERVALIDASI |
| 3:113:10 | ٱللَّهِ | l-lahi | PN (genitive) | ʾ-l-h | **DRAF** |
| 3:113:11 | ءَانَآءَ | ānāa | T (accusative, masc, pl, time adverb) | ʾ-n-y | TERVALIDASI |
| 3:113:12 | ٱلَّيْلِ | al-layli | N (genitive, masc) | l-y-l | TERVALIDASI |
| 3:113:13 | وَهُمْ | wahum | CIRC + PRON (3mpl) | — | F |
| 3:113:14 | يَسْجُدُونَ | yasjudūna | V (imperfect, 3mpl) + PRON | s-j-d | TERVALIDASI |

### §4.4 — QS 3:114 (15 kata: 11 berkonten + 4 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:114:1 | يُؤْمِنُونَ | yu'minūna | V (form IV, imperfect, 3mpl) + PRON | ʾ-m-n | TERVALIDASI |
| 3:114:2 | بِٱللَّهِ | bil-lahi | P + PN (genitive) | ʾ-l-h | **DRAF** |
| 3:114:3 | وَٱلْيَوْمِ | wal-yawmi | CONJ + N (genitive, masc) | y-w-m | TERVALIDASI |
| 3:114:4 | ٱلْـَٔاخِرِ | l-ākhiri | ADJ (genitive, masc, sg) | ʾ-kh-r | TERVALIDASI |
| 3:114:5 | وَيَأْمُرُونَ | wayamurūna | CONJ + V (imperfect, 3mpl) + PRON | ʾ-m-r | TERVALIDASI |
| 3:114:6 | بِٱلْمَعْرُوفِ | bil-maʿrūfi | P + N (genitive, masc, passive participle) | ʿ-r-f | TERVALIDASI |
| 3:114:7 | وَيَنْهَوْنَ | wayanhawna | CONJ + V (imperfect, 3mpl) + PRON | n-h-y | TERVALIDASI |
| 3:114:8 | عَنِ | ʿani | P | — | F |
| 3:114:9 | ٱلْمُنكَرِ | l-munkari | N (genitive, masc, form IV, passive participle) | n-k-r | TERVALIDASI |
| 3:114:10 | وَيُسَٰرِعُونَ | wayusāriʿūna | CONJ + V (form III, imperfect, 3mpl) + PRON | s-r-ʿ | TERVALIDASI |
| 3:114:11 | فِى | fī | P | — | F |
| 3:114:12 | ٱلْخَيْرَٰتِ | l-khayrāti | N (genitive, fem, pl) | kh-y-r | TERVALIDASI |
| 3:114:13 | وَأُو۟لَٰٓئِكَ | wa-ulāika | REM + DEM (pl) | — | F |
| 3:114:14 | مِنَ | mina | P | — | F |
| 3:114:15 | ٱلصَّٰلِحِينَ | l-ṣāliḥīna | N (genitive, masc, pl, active participle) | ṣ-l-ḥ | TERVALIDASI |

### §4.5 — QS 3:115 (9 kata: 6 berkonten + 3 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:115:1 | وَمَا | wamā | REM + COND | — | F |
| 3:115:2 | يَفْعَلُوا۟ | yafʿalū | V (imperfect, 3mpl, jussive) + PRON | f-ʿ-l | TERVALIDASI |
| 3:115:3 | مِنْ | min | P | — | F |
| 3:115:4 | خَيْرٍ | khayrin | N (genitive, masc, sg, indef.) | kh-y-r | TERVALIDASI |
| 3:115:5 | فَلَن | falan | RSLT + NEG | — | F |
| 3:115:6 | يُكْفَرُوهُ | yuk'farūhu | V (passive imperfect, 3mpl, subjunctive) + PRON | k-f-r | TERVALIDASI |
| 3:115:7 | وَٱللَّهُ | wal-lahu | REM + PN (nominative) | ʾ-l-h | **DRAF** |
| 3:115:8 | عَلِيمٌۢ | ʿalīmun | N (nominative, masc, sg, indef.) | ʿ-l-m | TERVALIDASI |
| 3:115:9 | بِٱلْمُتَّقِينَ | bil-mutaqīna | P + N (genitive, masc, pl, form VIII, active participle) | w-q-y | TERVALIDASI |

### §4.6 — Rekap akar (46 akar berkonten berbeda; 47 lema; 44 TERVALIDASI + 2 DRAF)

| # | Akar | Lema dalam rentang | Lokus (rentang ini) | Status |
|---|---|---|---|---|
| 1 | ḍ-r-r | ḍarra | 3:111:2 | TERVALIDASI |
| 2 | ʾ-dh-y | adhan | 3:111:4 | TERVALIDASI |
| 3 | q-t-l | qātala; qatala | 3:111:6; 3:112:27 | TERVALIDASI |
| 4 | w-l-y | wallā | 3:111:7 | TERVALIDASI |
| 5 | d-b-r | dabr | 3:111:8 | TERVALIDASI (akar baru sesi ini) |
| 6 | n-ṣ-r | naṣara | 3:111:11 | TERVALIDASI |
| 7 | ḍ-r-b | ḍaraba | 3:112:1, 3:112:18 | TERVALIDASI |
| 8 | dh-l-l | dhillah | 3:112:3 | TERVALIDASI |
| 9 | th-q-f | thaqifa | 3:112:6 | TERVALIDASI |
| 10 | ḥ-b-l | ḥabl | 3:112:8, 3:112:11 | TERVALIDASI |
| 11 | ʾ-l-h | Allāh | 3:112:10, 3:112:17, 3:112:26, 3:113:10, 3:114:2, 3:115:7 | **DRAF** |
| 12 | n-w-s | nās | 3:112:13 | **DRAF** |
| 13 | b-w-ʾ | bāʾa | 3:112:14 | TERVALIDASI |
| 14 | gh-ḍ-b | ghaḍab | 3:112:15 | TERVALIDASI |
| 15 | s-k-n | maskanah | 3:112:20 | TERVALIDASI |
| 16 | k-w-n | kāna | 3:112:23, 3:112:34 | TERVALIDASI |
| 17 | k-f-r | kafara | 3:112:24, 3:115:6 | TERVALIDASI |
| 18 | ʾ-y-y | āyah | 3:112:25, 3:113:9 | TERVALIDASI |
| 19 | n-b-ʾ | nabī | 3:112:28 | TERVALIDASI |
| 20 | gh-y-r | ghayr | 3:112:29 | TERVALIDASI |
| 21 | ḥ-q-q | ḥaqq | 3:112:30 | TERVALIDASI |
| 22 | ʿ-ṣ-y | ʿaṣā | 3:112:33 | TERVALIDASI |
| 23 | ʿ-d-w | iʿtadā | 3:112:35 | TERVALIDASI |
| 24 | l-y-s | laysa | 3:113:1 | TERVALIDASI |
| 25 | s-w-y | sawāʾ | 3:113:2 | TERVALIDASI |
| 26 | ʾ-h-l | ahl | 3:113:4 | TERVALIDASI |
| 27 | k-t-b | kitāb | 3:113:5 | TERVALIDASI |
| 28 | ʾ-m-m | ummah | 3:113:6 | TERVALIDASI |
| 29 | q-w-m | qāʾim | 3:113:7 | TERVALIDASI |
| 30 | t-l-w | talā | 3:113:8 | TERVALIDASI |
| 31 | ʾ-n-y | ānāʾ | 3:113:11 | TERVALIDASI |
| 32 | l-y-l | layl | 3:113:12 | TERVALIDASI |
| 33 | s-j-d | sajada | 3:113:14 | TERVALIDASI |
| 34 | ʾ-m-n | āmana | 3:114:1 | TERVALIDASI |
| 35 | y-w-m | yawm | 3:114:3 | TERVALIDASI |
| 36 | ʾ-kh-r | ākhir | 3:114:4 | TERVALIDASI |
| 37 | ʾ-m-r | amara | 3:114:5 | TERVALIDASI |
| 38 | ʿ-r-f | maʿrūf | 3:114:6 | TERVALIDASI |
| 39 | n-h-y | nahā | 3:114:7 | TERVALIDASI |
| 40 | n-k-r | munkar | 3:114:9 | TERVALIDASI |
| 41 | s-r-ʿ | sāraʿa | 3:114:10 | TERVALIDASI |
| 42 | kh-y-r | khayr | 3:114:12, 3:115:4 | TERVALIDASI |
| 43 | ṣ-l-ḥ | ṣāliḥ | 3:114:15 | TERVALIDASI |
| 44 | f-ʿ-l | faʿala | 3:115:2 | TERVALIDASI |
| 45 | ʿ-l-m | ʿalīm | 3:115:8 | TERVALIDASI |
| 46 | w-q-y | muttaqī | 3:115:9 | TERVALIDASI |

Perincian lema: 47 lema — 45 akar berlema 1 di rentang ini; 1 akar berlema >1 (q-t-l: *qātala* form III 3:111:6 + *qatala* form I 3:112:27). **Komposisi total: 58 berkonten (51 TERVALIDASI + 7 DRAF) + 26 fungsi + 0 nama diri = 84.** Per ayat: 3:111 = 6+5+0 nama diri; 3:112 = 23+12+0 nama diri; 3:113 = 12+2+0 nama diri; 3:114 = 11+4+0 nama diri; 3:115 = 6+3+0 nama diri. **Kumulatif Surah 3 s.d. 3:115 = 1.950 token** (1.866 s.d. 3:110 + 84).

Keenam lokus *Allāh* (3:112:10, 3:112:17, 3:112:26, 3:113:10, 3:114:2, 3:115:7) dihitung **berkonten DRAF** mengikuti preseden 3:66–70 (§6: *wal-lahu* 3:66:15 dkk. berkonten DRAF), bukan nama diri.

### §4.7 — Akar baru — SATU (d-b-r)

**Total akar lab NAIK 512 → 513 (503 TERVALIDASI, 10 DRAF).** Daftar 10 DRAF tidak berubah (a-l-h, n-w-s, y-q-n, ʾ-kh-r, ʾ-w-l, dh-w-y, w-y-l, ʿ-l-n, ṣ-r-ṭ, n-w-r).

Verifikasi keberadaan (pola eksak `| akar |` atas 584 berkas `.md` di `hidden_files`, sebelum berkas rentang ini ditulis): ḍ-r-r 35, ʾ-dh-y 18, q-t-l 89, w-l-y 113, n-ṣ-r 66, ḍ-r-b 17, dh-l-l 12, th-q-f 4, ḥ-b-l 3, ʾ-l-h 650, n-w-s 159, b-w-ʾ 8, gh-ḍ-b 10, s-k-n 23, k-w-n 298, k-f-r 203, ʾ-y-y 135, n-b-ʾ 69, gh-y-r 39, ḥ-q-q 111, ʿ-ṣ-y 8, ʿ-d-w 52, l-y-s 50, s-w-y 11, ʾ-h-l 47, k-t-b 216, ʾ-m-m 49, q-w-m 141, t-l-w 42, ʾ-n-y 14, l-y-l 20, s-j-d 46, ʾ-m-n 277, y-w-m 115, ʾ-kh-r 101, ʾ-m-r 63, ʿ-r-f 66, n-h-y 13, n-k-r 5, s-r-ʿ 11, kh-y-r 97, ṣ-l-ḥ 54, f-ʿ-l 52, ʿ-l-m 364, w-q-y 123 — **45 dari 46 akar HIT, 1 akar 0-hit**. Hit terkecil yang HIT diverifikasi sebagai pencatatan akar lab yang sah: ḥ-b-l 3 (dossier 3:101–105, *ḥabl* — akar baru sesi itu); th-q-f 4; n-k-r 5 (dossier 3:101–105, *munkar*); b-w-ʾ 8 dan ʿ-ṣ-y 8; s-r-ʿ 11 dan s-w-y 11.

**Jalur verifikasi akar 0-hit (d-b-r):**

- **(1) Pola eksak 0-hit:** `| d-b-r |` = 0 atas 584 berkas `.md` di `hidden_files` (sebelum berkas rentang ini ditulis).
- **(2) Pencarian bebas:** `d-b-r` = 0 sebagai anotasi akar lab; satu-satunya sebutan adalah prosa di dossier 3:96–100 yang menyebut *adbārikum* (5:21:12) sebagai "akar d-b-r + *-kum*" dalam pembahasan false positive b-r-k — bukan pencatatan akar lab. Tidak ada pencatatan akar lab untuk d-b-r di berkas mana pun.
- **(3) Tanzil-wide, per KATA (bukan substring):** pola `دبر`/`أدبار`/`دابر`/`تدبير`/`مدبر`/`إدبار`/`أدبر` atas seluruh Tanzil, diklasifikasi kata-per-kata: **44 kandidat, 44 lokus genuine d-b-r, 0 false positive** — keluarga *adbār/dubur* "punggung/belakang" (*al-adbār* 3:111:8, 8:15:11, 33:15:9, 48:22:6, 59:12:13; *adbārihim/adbārihā* 4:47:18, 8:50:11, 15:65:7, 17:46:19, 47:25:5, 47:27:7; *dubur/duburihi* 8:16:4, 12:25:6, 12:27:6, 12:28:6, 54:45:4; *adbārikum* 5:21:12); keluarga *tadabbur* "merenungkan" (*yatadabbarūn* 4:82:2, 47:24:2; *yaddabbarū* 23:68:2; *liyaddabbarū* 38:29:5); *dābir* "akar/ujung yang terputus" (6:45:2, 7:72:7, 8:7:22, 15:66:6); *mudbir/mudbirīn* "berpaling pergi" (9:25:25, 21:57:7, 27:10:10, 27:80:11, 28:31:11, 30:52:11, 37:90:3, 40:33:3); *yudabbiru* "mengatur" (10:3:16, 10:31:21, 13:2:23, 32:5:1); *adbara* "berpaling" (70:17:3, 74:23:2, 74:33:3, 79:22:2); *mudabbirāt* "yang mengatur" (79:5:1); *idbār* "terbenam" (52:49:4); *adbār* "ujung-ujung" (50:40:4).
- **Saksi QAC:** halaman morfologi QAC menyatakan akar triliteral *l-adbāra* 3:111:8 adalah "dāl bā rā (د ب ر)" (nomina maskulin jamak, akusatif). Akar dicatat **TERVALIDASI (akar baru sesi ini)** mengikuti preseden ṣ-d-d (dossier 2:217–221) dan b-r-k/ʿ-w-j (dossier 3:96–100).

### §4.8 — DRAF (7 lokus)

- **ʾ-l-h ×6** (3:112:10, 3:112:17, 3:112:26, 3:113:10, 3:114:2, 3:115:7) — DRAF warisan, tidak diputus sesi ini (perdebatan Allah a-l-h vs ism ʿalam; standar-korpus.md §11 A1 TAHAN DRAF).
- **n-w-s ×1** (3:112:13 *l-nāsi*) — DRAF warisan, tidak diputus sesi ini (perdebatan n-w-s vs ʾ-n-s; standar-korpus.md §11 A2 TAHAN DRAF — Bayna memberi `data-r='ʾ-n-s'` di lokus ini, lihat §4.10).

### §4.9 — ẓarf — DUA saksi baru DIKUNCI (koordinator 2026-12-01)

- ***ayna* 3:112:4 — LOC (location adverb), tanpa akar → fungsi — DIKUNCI sebagai saksi 94 (koordinator 2026-12-01).** Label QAC **LOC** (*ẓarf makān*). Halaman morfologi (`morph-3-112-4.html`) menyatakan: "The fourth word of verse (3:112) is a location adverb" — tanpa penyebutan akar (QAC tidak memberi akar untuk lokus ini). Bayna.co juga tidak memberi `data-r` pada lokus ini. Tidak ada lokus *ayna* yang pernah menjadi saksi sebelumnya (pencarian atas dossier-dossier lab: 0). Penomoran per-lokus mengikuti §11 B2; lokus ini mendapat nomor baru **94**. **DIKUNCI koordinator 2026-12-01 (§9.2 butir 1).**
- ***ānāʾa* 3:113:11 — T (accusative time adverb), berakar ʾ-n-y → berkonten — DIKUNCI sebagai saksi 95 (koordinator 2026-12-01).** Label QAC **T** (*ẓarf zamān*), berakar ʾ-n-y TERVALIDASI. Halaman morfologi (`morph-3-113-11.html`) menyatakan eksplisit: "The time adverb's triliteral root is hamza nūn yā ( أ ن ي )". Bayna.co memberi `data-r='أني'` (ʾ-n-y) — sepakat dengan QAC. Akar ʾ-n-y sudah di lab sejak *annā* 2:223:6 (TERVALIDASI; preseden 3:37:20, 3:40:3 — *annā* sebagai INTG, bukan saksi ẓarf). Tidak ada lokus *ānāʾa* yang pernah menjadi saksi sebelumnya. Penomoran per-lokus mengikuti §11 B2; lokus ini mendapat nomor baru **95**. **DIKUNCI koordinator 2026-12-01 (§9.2 butir 2).**
- **Tidak ada lokus *idh* pada rentang ini.** Saksi bebas berikutnya **96** (94 dan 95).
- **Bukan saksi:** `lan` 3:111:1 (NEG); `illā` 3:111:3, 3:112:7 (EXP); `wa-in` 3:111:5 (REM + COND); `thumma` 3:111:9 (CONJ); `lā` 3:111:10 (NEG); `ʿalayhimu` 3:112:2, 3:112:19 (P + PRON); `mā` 3:112:5 (REL); `mina` 3:112:9, 3:112:12, 3:112:16, 3:114:14, 3:115:3 (P); `dhālika` 3:112:21, 3:112:31 (DEM); `bi-annahum` 3:112:22 (P + ACC + PRON); `bimā` 3:112:32 (P + SUB); `min` 3:113:3 (P); `wahum` 3:113:13 (CIRC + PRON); `ʿani` 3:114:8 (P); `fī` 3:114:11 (P); `wa-ulāika` 3:114:13 (REM + DEM); `wamā` 3:115:1 (REM + COND); `falan` 3:115:5 (RSLT + NEG). **1 lokus T; 1 lokus LOC** pada rentang ini.
- **Saksi bebas berikutnya kini 96 (94 dan 95 DIKUNCI).** Tidak ada perubahan atas klasifikasi 2:61–65 (B1 D-48 tetap KONFLIK) dan tidak ada putusan atas akar DRAF yang menunggu manusia (ṣ-l-w — tidak ada lokus ṣ-l-w pada rentang ini, jadi putusan cakupan A11 tidak terpicu; n-w-s — 3:112:13 tetap DRAF; klausul f-ʾ-y MOOT per F4 — tidak ada lokus f-ʾ-y pada rentang ini; B3 n-d-y — tidak ada lokus *nidāʾ* pada rentang ini; dh-w-y — tidak ada lokus *dhū* pada rentang ini; B4 *kullamā* — tidak ada lokus *kullamā* pada rentang ini; B5 D-1509 — tidak ada lokus *idh* pada rentang ini).

### §4.10 — Catatan khusus anotasi

- **Lema pertama akar baru (1):** d-b-r — *dabr* 3:111:8 adalah lema pertama akar ini di lab.
- **Lema ganda (1 akar berlema >1):** q-t-l (*qātala* form III 3:111:6 + *qatala* form I 3:112:27).
- **Catatan leksikal 3:111:8:** *l-adbāra* (d-b-r) — "punggung-punggung (mereka)" — berbalik punggung = lari dari medan perang; akar baru sesi ini (lihat §4.7).
- **Catatan leksikal 3:112:4:** *ayna* (LOC, tanpa akar) — "di mana saja"; saksi 94 (DIKUNCI; lihat §4.9). Berbeda dengan *ayna* sebagai kata tanya ("di mana?") — di sini kata keterangan tempat sesudah *ḍuribat*.
- **Catatan leksikal 3:112:8/3:112:11:** *biḥablin/waḥablin* (ḥ-b-l) — "dengan tali"; akar ḥ-b-l TERVALIDASI sejak dossier 3:101–105, tetapi **makna lema *ḥabl* belum diputus** (7 akar baru 3:101–105 — lihat §2) — tidak ada makna yang dinaikkan di sini.
- **Catatan leksikal 3:112:13:** *l-nāsi* (n-w-s) — "dari manusia"; akar n-w-s tetap DRAF. **Bayna.co memberi `data-r='أنس'` (ʾ-n-s) di lokus ini, sementara QAC memberi n-w-s — 1 mismatch Bayna vs QAC rentang ini** (lihat di bawah).
- **Catatan leksikal 3:113:1:** *laysū* (l-y-s) — "tidaklah mereka"; kata kerja saudara *kāna* (*laysa*), perfect 3mpl.
- **Catatan leksikal 3:113:11:** *ānāʾa* (ʾ-n-y, T) — "pada waktu-waktu (malam)"; saksi 95 (DIKUNCI; lihat §4.9).
- **Catatan leksikal 3:114:10:** *wayusāriʿūna* (s-r-ʿ, form III) — "dan mereka bersegera"; Mishbah membahas *fī* vs *ilā* pada lokus ini (lihat §5.2.1, D-3831).
- **Catatan leksikal 3:114:15:** *l-ṣāliḥīna* (ṣ-l-ḥ) — "orang-orang yang saleh"; akar ṣ-l-ḥ TERVALIDASI di lab.
- **Catatan leksikal 3:115:2/3:115:6:** *yafʿalū* (f-ʿ-l) — "mereka kerjakan"; *yukʿfarūhu* (k-f-r) — "tidak akan dikufuri/diingkari (pahalanya)"; Mishbah membahas qiraat *wa-mā tafʿalū* vs *wa-mā yafʿalū* pada ayat ini (lihat §5.2.1, D-3832).
- **Bayna.co `data-r` vs QAC — 1 mismatch.** Tombol mentah 11/35/14/15/9 = QAC 5/5; **1 mismatch** pada lokus berkonten: 3:112:13 *l-nāsi* — Bayna `data-r='أنس'` vs QAC n-w-s (akar DRAF; Bayna memihak ʾ-n-s). **0 `data-r` Bayna pada lokus QAC-tanpa-akar** rentang ini (termasuk *ayna* 3:112:4 — Bayna tidak memberi akar, sepakat dengan QAC). Waqf Bayna = Tanzil 5/5 (3:111 ۖ×1; 3:112 ۚ×2; 3:113 ۞×1, ۗ×1; 3:115 ۗ×1).
- **QAC `wordmorphology.jsp` 84/84 lokus 200** via parameter `location=(3:V:I)`. Tidak ada lokus tanpa halaman morfologi; **tidak diperlukan pengganti** (wordbyword/kamus) sesi ini — batas D-1561 tidak terpicu. (Halaman kamus QAC tidak dipakai sesi ini — akar baru dibuktikan dari halaman morfologi lokus itu sendiri + jalur 2/3 di §4.7.)
- **Quran.com API v4 kata (jenis `word`) = QAC 5/5** (11/35/14/15/9; halaman 64 untuk 3:111–115; rukuʿ 53 untuk 3:111–115; juz 4). `text_uthmani` **1/5 identik strict**, **5/5 identik setelah strip tatweel** (QC 1/2/2/4/0 vs Tanzil 0/1/0/1/0 — **7 sisipan bersih tatweel QC di atas Tanzil**: 3:111 kata #6; 3:112 kata #25; 3:113 kata #5, #9; 3:114 kata #10, #13, #15). Waqf Quran.com = Tanzil 5/5.
- **Tanda mandiri rentang ini: 6** — 3:111 ۖ×1 (sesudah kata QAC #4); 3:112 ۚ×2 (sesudah kata QAC #20 dan #30); 3:113 ۞×1 (sebelum kata QAC #1), ۗ×1 (sesudah kata QAC #2); 3:115 ۗ×1 (sesudah kata QAC #6). Token spasi mentah 90 − 6 tanda mandiri = 84 token QAC.
- **Nama diri 0 (nol)** — tidak ada lokus nama diri pada rentang ini; keenam lokus *Allāh* dihitung berkonten DRAF (§4.6).

## §5 — Tafsir

### §5.1 — Hamka — 5/5

**Segmen Hamka yang dipakai (diambil dari `hamka02.txt` versi normalisasi lab):** segmen 111 = kar norm 515500–519707 (4.206 kar) dengan label `(pangkal ayat 111)`; segmen 112 = 519707–525823 (6.115 kar) dengan label `(pangkal ayat 112)`; segmen 113 = 525823–528446 (2.622 kar) dengan label `(pangkal ayat 113)`; segmen 114 = 528446–532491 (4.044 kar) dengan label `(pangkal ayat 114)`; segmen 115 = 532491–534131 (1.639 kar) dengan label `(pangkal ayat 115)`; segmen 116 dimulai di 534131 dengan label `(pangkal ayat 116)`. Semua segmen rantai tersambung (akhir segmen N = awal segmen N+1, diverifikasi programatis atas berkas `hamka02.txt`). **Kelima segmen dibuka marker `(pangkal ayat N)`** — tidak ada anomali penanda pada rentang ini. **Jumlah karakter Arab = 0** pada kelima segmen (diperiksa programatis; kutipan ayat memakai transliterasi Latin dalam teks Hamka). **Header halaman** total 125 kar atas 7 marker (segmen 111: 1; segmen 112: 3; segmen 113: 1; segmen 114: 1; segmen 115: 1 — lihat §5.1.3).

#### §5.1.1 — Ringkasan isi Hamka per ayat (kata-kata sendiri)

**3:111 — gangguan fasik hanya seperti gigitan nyamuk selama dakwah tegak.** Hamka membaca ayat ini: golongan yang fasik, yang tidak mempunyai sama sekali dasar pendirian yang benar, tidak akan membahayakan sebaik-baik ummat yang tidak henti-hentinya beramar ma'ruf nahi munkar dan teguh iman kepada Allah — mereka akan berhadapan dengan tembok tebal orang-orang kuat iman yang tinggi mutunya. Bagaimanapun mereka menyusun kekuatan tidaklah akan membahayakan, kecuali hanya gangguan yang sedikit, yang mesti bertemu di dalam perjalanan hidup; kefasikan itulah yang menyebabkan mereka tidak kuat. "Dan jika mereka memerangi kamu, mereka akan berbalik punggung kepada kamu (kalah)" — jika timbul sikap berhadap-hadapan, berkonfrontasi, mereka akan berbalik punggung, yaitu akan lari meninggalkan medan, sebab tidak tahan, merasa takut menghadapi front kesatuan mu'min yang kuat. Orang yang beriman bersedia mati syahid dalam imannya, si fasik hanya mencintai hidup. "Sesudah itu mereka tidaklah akan dimenangkan" — kekalahanlah yang menjadi akibat penentang, yang menentang hanya karena fasik; jalan buat menang tidak ada bagi mereka. Inilah akibat sebaik-baik ummat tadi dan inilah akibat tetap adanya di kalangan kamu segolongan ummat yang selalu menyerukan kebaikan, menyuruh berbuat baik, melarang perbuatan munkar — di sini letaknya kekuatan; kekuatan pertama terletak dalam kekuatan batin, adapun kekuatan yang lahir hanyalah pelengkap yang tak dapat tidak bagi kekuatan batin itu. Tuhan memberikan jaminan, bahwa selama kamu masih mengadakan dakwah kepada kebajikan, selama masih berani beramar ma'ruf dan nahi munkar, maka segala gangguan yang didatangkan oleh ahlul-kitab itu sekali-kali tidak akan membahayakan bagi kamu, kecuali hanya gangguan sedikit, laksana gigitan nyamuk saja (lihat D-3822). Di dalam Surat al-Baqarah ayat 120 telah dijelaskan, bahwa baik orang Yahudi ataupun Nasrani, sekali-kali tidaklah akan merasa rela sebelum kamu mengikut agama mereka — sebab itu tidaklah mereka berhenti mengganggu kepercayaan kamu, akan demikianlah selama-lamanya. Maka jika mereka adakan berbagai-bagai serangan, baik secara berperang, sebagai perang salib beberapa ratus tahun yang telah lalu, atau secara menjajah negeri Islam beratus tahun pula untuk membunuh kebangkitan Islam, atau orang Yahudi yang mendirikan negara Israel di tengah-tengah tanah Arab dalam abad kedua puluh, atau penyebaran zending dan missi Kristen, baik Katolik atau sekian ratus sekte Kristen Protestan, sebagaimana yang kita alami di Indonesia ini zaman sekarang dan di negeri-negeri Islam yang lain, maka ayat 120 Surat al-Baqarah itu telah memberi ingat kepada kita, bahwa itu tidak akan bisa dihentikan, tidak akan bisa dibendung — tetapi kalau semangat agamamu, semangat dakwah kepada kebajikan, amar ma'ruf dan nahi munkar, masih saja berkobar-kobar, segala gangguan itu tidaklah akan membahayakan (lihat D-3821). Sebaliknya, jika ummat yang menyeru kepada kebaikan tidak bergerak lagi, amar ma'ruf dan nahi munkar telah mulai padam apinya dan kamu tidak lagi menjadi sebaik-baik ummat, jelaslah bahwa segala serangan mereka itu akan menghancurkan kamu. Bukankah perpecahan kerajaan-kerajaan dan pemimpin-pemimpin Arab yang menyebabkan negara Israel dapat berdiri di tengah tanah Arab? Dan lama sebelumnya itu, bukankah kesatuan komando Sultan Salahuddin Al-Ayubi yang dapat menangkis kekuasaan kaum Salib dari Palestina? Oleh sebab itu peringatan yang dikemukakan Tuhan di dalam ayat-ayat ini dapatlah kita jadikan pedoman untuk mengokohkan semangat Islam dengan terus-menerus berdakwah, terus-menerus berani menegakkan kebenaran, walaupun kadang-kadang akan meminta jihad dengan hartabenda dan kadang-kadang mengurbankan jiwa. **Ekor segmen 111 memuat kutipan ayat 112 (57 kar).**

**3:112 — dua tali yang menyelamatkan; filsafat sejarah kenaikan-keruntuhan.** Hamka membaca ayat ini: "Kecuali (jika mereka berpegang) kepada tali Allah dan tali manusia" — dengan demikian jalan untuk memperbaiki masih tetap terbuka untuk mereka: pegang dua tali; tali kepada Tuhan, ke langit, dengan iman yang teguh, tali kepada manusia, ke bumi, dengan menghapuskan perasaan bahwa awak tinggi sebenang dari orang lain, bahwa orang lain hina semua; memasuki pergaulan mu'min dan menjadi Muslim sejati. Kalau kedua tali ini tidak dipegang teguh, tentu mereka akan bertambah tenggelam dalam kufur. "Sepantasnya mereka kena murka Allah dan ditimpa kehinaan (kemiskinan)" — sehingga bertambah lama bertambah tenggelam dalam fasik, sebabnya ialah karena anak-cucu yang datang kemudian telah mewarisi kepercayaan-kepercayaan yang salah dari orang tua-tua dan berkeras mempertahankan kepercayaan itu. "Yang demikian itu ialah karena sesungguhnya mereka telah kufur kepada ayat-ayat Allah dan mereka bunuh Nabi-nabi dengan tiada kebenaran" — ayat-ayat Allah, betapapun benarnya, tidak mau mereka terima lagi, sebab agama mereka itu telah membeku jadi kepunyaan golongan, dikutak-katikkan oleh pendeta-pendeta dan imam-imam sehingga berani mereka membunuh Nabi-nabi Allah, padahal Nabi-nabi itu datang membawa Wahyu Ilahi untuk perbaikan mereka; sebab itu tidaklah mengherankan jika sampai kepada zaman kedatangan Nabi Muhammad s.a.w. sebagian besar mereka menjadi fasik. Agama bukan lagi penyerahan diri kepada Tuhan, melainkan suatu pendirian, yang benar ataupun tidak benar, mesti dipertahankan. "Demikianlah, karena mereka telah durhaka dan melanggar peraturan" — inilah latar belakang mengapa orang-orang Yahudi di Madinah seketika itu menentang demikian keras, bahkan pernah pula ada komplotan jahat hendak membunuh Nabi Muhammad s.a.w. (lihat D-3823). Dikatakan mereka membunuh Nabi-nabi dengan tiada kebenaran adalah sebagai penguat kata: sebab Nabi-nabi datang dengan kebenaran yang mutlak, sudah nyata bahwa mereka membunuhnya mestilah tidak dengan jalan yang benar, mereka pasti tidak dapat memberikan jawaban yang benar dan tidak dapat membantah bahwa perbuatan mereka sangat hina. Dari ayat ini kita mendapat ilmu filsafat sejarah tentang kenaikan dan keruntuhan suatu kaum atau golongan atau bangsa: Tuhan menjamin ummat Muhammad menjadi *khaira ummatin*, sebaik-baik ummat, ialah tersebab adanya amar ma'ruf nahi munkar; sebab itu walaupun bagaimana mereka diganggu oleh lawan-lawannya, gangguan itu tidak akan membahayakan, sebab lawan mengganggu amat lemah, tidak sepadan kekuatannya dengan *khaira ummatin* tadi, sebab yang melawan itu telah jatuh ke dalam kehinaan. Mereka mengakui bertuhan dan mempunyai kitab suci, tetapi tali hubungannya dengan Tuhan telah putus — Allah hanya tinggal dalam sebutan bibir, tetapi tidak mendaulati hati; moral mereka telah rosak, sehingga ayat Allah itu telah mereka permainkan dengan mudah; dan tali dengan sesama manusia — hormat-menghormati, meneguhi janji — tidak sebuah juga lagi yang mereka pegang dengan setia, mereka telah berkhianat. Tersebut di dalam sejarah, bahwa tidak berapa lama setelah Rasulullah hijrah ke Madinah sudah dibuat perjanjian (*agreement*) akan sama-sama mempertahankan Madinah jika kota itu diserang dari luar dan mereka bebas mengerjakan agama mereka; tali perjanjian ini mereka putuskan dengan beberapa pengkhianatan. Meskipun pembunuhan Nabi-nabi terjadi pada zaman nenek-moyang mereka yang dahulu-dahulu, namun pada zaman Nabi Muhammad s.a.w. berkali-kali mereka pun telah mencoba hendak membunuh beliau. Bila ayat ini direnungkan, hukum dan dalil ilmiah filsafat sejarah dapat berlaku juga di ruang dan waktu yang lain: kalau ummat Islam telah memutuskan tali kemanusiaan, sehingga mental hancur, berbagai kejahatan dan fitnahan timbul, hukum Tuhan pun akan berlaku atas diri mereka — itulah yang bernama Sunnatullah (lihat D-3824). **Ekor segmen 112 memuat kutipan ayat 113 (67 kar)**; segmen ini juga memuat blok teks ayat 113–117 cetakan + derau OCR 1.752 kar (lihat §5.1.3).

**3:113 — ahlul-kitab yang jujur: Mazmur Daud dibaca tengah malam.** Hamka membaca ayat ini: yang jujur, yang juga menginginkan kebenaran dan kebaikan — "Mereka baca ayat-ayat Allah di tengah malam dan mereka pun merendahkan diri." Dan kita pun dapat menghargai pegangan mereka: meskipun kita berpendapat bahwa antara kitab-kitab yang mereka pegang — dikatakan Taurat atau Zabur atau Injil — itu telah campur-aduk, wahyu asli dengan tulisan tangan manusia, namun ayat yang asli tentu ada juga. Kalau kita perhatikan apa yang ditulis di dalam Zabur atau Mazmur, bertemulah kita dengan berbagai doa dan munajat kepada Tuhan yang dapat mendatangkan khusyu' bagi mereka dan dapat dibaca tengah malam ketika segala sesuatu sepi, sunyi-senyap, sehingga hati bertambah dekat kepada Tuhan. Umpamanya ayat-ayat ini: Mazmur fasal 119 (ayat 1–6: "Berbahagialah segala orang yang jalannya betul…"), Mazmur fasal 118 ayat 27–29 ("Maka Tuhan itulah Allah, yang telah mengurniakan terang kepada kita…"), dan Mazmur fasal 146 ayat 1–5 ("Haleluyah! Hai jiwaku! Pujilah akan Tuhan…") — dan lain-lain yang penuh dengan doa dan pujian (lihat D-3826). Maka ada ahlul-kitab, baik dia Yahudi ataupun Nasrani, mengambil penawar jiwa dari doa-doa dan munajat Daud dalam Mazmurnya; mereka duduk tekun tengah malam dan merendahkan diri, bertunduk bersujud menurut upacara agama mereka. Inilah satu pengakuan yang jujur, bahwa di kalangan mereka ada juga orang-orang yang shalih. **Ekor segmen 113 memuat kutipan ayat 114 (52 kar).**

**3:114 — dua pendapat tentang sasaran ayat; Raja Naubah yang Nasrani.** Hamka membaca ayat ini: sebagai dasar yang pokok bagi iman — mereka lepas dari tuduhan ingkar dan fasik, sebagai yang disebutkan tadi. Kalau kiranya mereka belum percaya kepada Nabi Muhammad s.a.w., hanyalah karena belum mereka dengar keterangan yang benar tentang diri beliau. "Dan mereka pun menyuruh berbuat baik dan melarang perbuatan munkar dan mereka pun berlomba-lomba di dalam kebaikan. Mereka itu adalah golongan orang-orang yang shalih." Meskipun ada pertikaian ahli-ahli tafsir tentang tujuan ayat ini: ada antara mereka yang mengatakan bahwa yang dimaksud ini ialah orang-orang Yahudi dan Nasrani yang telah memeluk Islam pada zaman Nabi Muhammad s.a.w., kemudian menjadi orang Islam yang baik; tetapi ada lagi ahli tafsir yang mengatakan bahwa yang telah masuk Islam telah terkumpullah dalam ayat "kamulah yang sebaik-baik ummat" tadi — kata ahli tafsir golongan yang kedua itu yang dimaksud di sini benar-benar Yahudi dan Nasrani yang ikhlas dalam agamanya, tidak mencari selisih dan tidak fasik, tetapi inti agama mereka sendiri mereka pegang dengan baik: menjadi Yahudi yang baik dan Nasrani yang baik (lihat D-3828). Sebagaimana tersebut di dalam kitab tarikh *al-Iqdul Farid*, bahwa seketika Marwan bin Muhammad, khalifah Bani Umaiyah yang paling akhir, berperang dengan tentara Bani Abbas, setelah terdesak lalu melarikan diri dan sampai ke negeri Naubah (sekarang terletak di antara negeri Mesir dengan Sudan). Raja negeri itu beragama Kristen dan usianya sudah agak tua; ketika dia tahu bahwa yang datang melindungkan diri ke negerinya itu ialah seorang raja Islam, memakai gelar khalifah, Raja Bani Umaiyah yang besar tetapi hampir kalah itu, disambutnya dengan baik, dihormatinya dan diberinya nasihat yang jujur — sebab ketika khalifah Marwan bin Muhammad datang, baginda ajak bersama duduk di hamparan, padahal singgasana ada; beliau beri nasihat bahwasanya kejatuhan kerajaan Bani Umaiyah tidaklah dapat dihambat lagi, sebab raja-raja Bani Umaiyah, terutama Marwan, tidak berpegang teguh kepada agama ajaran Muhammad yang murni; lalu dicelanya pakaian Marwan yang terjadi dari sutera yang mahal-mahal bertatah dan bertakad emas; kata beliau, Islam mengajarkan bahwa raja adalah khadam rakyatnya, padahal Marwan telah memperbudak rakyat; sedang dia sendiri, meskipun orang Nasrani, menjalankan ajaran Muhammad tentang kesederhanaan raja sebagai pemimpin rakyat; dan dimintanya supaya Marwan segera meninggalkan negerinya, supaya bala bencana yang dibawanya jangan menular pula ke negerinya. Terlepas dari penilaian kita terhadap riwayat ini, dari segi shahih atau lemahnya, tidaklah mustahil ada orang yang jujur sebagai raja Naubah itu dan tidak pula mustahil ada raja Islam, bergelar khalifah, Amiril Mu'minin, jatuh dari kekuasaan karena telah mengabaikan nilai-nilai ajaran agama. Maka raja Naubah yang Kristen itu, teranglah tidak sama dengan ahlul-kitab yang fasik yang digambarkan di atas tadi. Mereka percaya kepada Allah dan hari kemudian, sebab inti segala agama yang dua itulah; mereka pun menyuruh berbuat ma'ruf dan melarang perbuatan munkar, mereka pun berlomba-lomba berbuat baik, karena agama yang mereka peluk pun menyuruh demikian; dan lagi mereka shalih, peribadi sendiri baik dan bercerita baik (lihat D-3827). Dengan ayat ini Tuhan membuka mata kita untuk adil dan menghargai orang lain, agar kita mengakui bahwa orang baik yang demikian pun ada dalam agama lain; dan kita pun mengakui, niscaya orang itu akan jauh lebih baik lagi jika dia memegang agama menyerahkan diri yang sebenar-benarnya kepada Tuhan. Kita mengakui, bahwa jika sampai kepada dakwah yang benar dari Islam dan diterimanya, kedudukannya akan lebih baik lagi dunia dan akhirat. Tetapi sudah terang dia lebih baik daripada orang yang mengaku dirinya Islam, tetapi hanya pengakuan mulut atau keturunan saja, padahal hatinya tidak pernah benar-benar menyerah (Islam) kepada Tuhan. **Ekor segmen 114 memuat kutipan ayat 115 (101 kar).**

**3:115 — keadilan Allah: tidak ada kebaikan yang terbuang.** Hamka membaca ayat ini: memang begitulah Tuhan, dengan sifat-Nya yang Adil, Rahman dan Rahim — tidak ada kebaikan orang yang terbuang percuma yang terlepas dari catatan; semuanya dihargai, semuanya diberi pahala; dan cara membagi-bagikannya itu pun sudah tentu dengan keadilan pula. "Dan Allah Maha Mengetahui akan orang-orang yang bertakwa" — inilah keadilan itu: Tuhan yang tahu hati manusia, apa yang menggerakkannya untuk beramal, apakah karena takwa atau karena ria saja. Kalau iman ada dalam hati kita, ayat ini dapat menghasut kita untuk banyak berbuat amal dan kebajikan. Sedangkan ahlul-kitab yang belum percaya kepada risalat dan nubuwat Muhammad, belum mengenal al-Quran, hanya karena berdoa kepada Tuhan dengan isi kitab Mazmur misalnya dan dia berlomba-lomba berbuat baik, menyuruh yang ma'ruf, melarang yang munkar, tetap masih ada penghargaan dari Tuhan — kononlah ummat Muhammad, tentu merekalah yang akan mencapai sebaik-baik ummat yang dikeluarkan untuk manusia. Barangkali agak berat kita menerima bunyi ayat ini; kalau begini apa kelebihan kita lagi? Kita merasa berat, sebab agama bagi kita telah mulai menjadi mempertahankan golongan. Padahal kalau kita amalkan menurut Islam yang benar-benar, tidaklah kita akan memikirkan orang lain, karena kita yakin akan kebenaran pendirian dan cara kita mengamalkan; kita mengakui beriman kepada Allah dan kita buktikan dengan amal (lihat D-3829). Sekarang Tuhan kembali lagi menerangkan kafir yang telah menumpahkan segala tenaga dan hartabenda untuk menentang kebenaran ajaran yang dibawa Nabi Muhammad s.a.w. **Ekor segmen 115 memuat kutipan ayat 116 (43 kar).**

#### §5.1.2 — Muqaddimah Juz 4 — dirujuk ulang dari dossier 3:91–95 (jangan hitung ganda)

Muqaddimah Juz 4 (10.644 kar) **sudah tercatat di dossier 3:91–95** (§5.1.2 dan §9.2 butir 8 — DIKUNCI koordinator 2026-12-01) — posisinya di segmen 91, sesudah ujung ayat 91 dan sebelum ayat 92. Perbedaan pembagian juz dicatat sebagai temuan tetap di standar-korpus.md §11: cetakan Al-Azhar memulai Juz 4 pada **3:92** ("Ayat 92 hingga 200"), sedangkan mushaf standar (Tanzil/QC/AQC) pada **3:93**; peta mushaf lab memakai batas standar. **Muqaddimah itu tidak dihitung lagi di dossier ini** — total Hamka 18.626 kar pada rentang ini tidak memuatnya.

#### §5.1.3 — Derau OCR Hamka

- **Header halaman 125 kar** atas 7 marker (segmen 111: 1 — "(Ayat 111-112) 893"; segmen 112: 3 — "894 Tafsir Al-Azhar", "(Ayat 112) 895", "896 Tafsir Al-Azhar"; segmen 113: 1 — "(Ayat 113-115) 897"; segmen 114: 1 — "898 Tafsir Al-Azhar"; segmen 115: 1 — "(Ayat 116-117) 899") — dikeluarkan dari hitungan komentar.
- **Blok teks ayat 113–117 cetakan + derau OCR segmen 112 (1.752 kar).** Di ekor segmen 112, sesudah komentar 3:112 selesai, cetakan mencetak teks ayat 113–117 berturut-turut (terjemahan Hamka atas 3:113–3:117, termasuk ayat 116–117 yang di luar rentang ini) diselingi derau OCR berat (±600 kar karakter acak, termasuk ">” >f #0352. 2: i", "KI hp D yan", "OP Ia A Mz Ts", "ga Tale AAEE ac", "J3 25", "D? Na 22273", "TES ea Ii", "DA > a 3 a", "v OTE AEE A", "PET a Ta z> S5", "PENAT 1", "Pii 2, Bt LAUT", "pda", "Ga peip aits 3 Ii u J", "Lanang aa 23", "Mb la 4 «XI U eii! Pe", "daa UR 15 - Ki KA", "99 4 o a tali 2", "99 4 «XI U eii! Pe") — dikeluarkan dari hitungan komentar proper. Komentar proper segmen 112 ≈ 4.244 kar.
- **Komentar proper Hamka ≈ 16.429 kar** (18.626 − 125 header − 320 ekor kutipan − 1.752 blok cetakan/derau). Per segmen: 3:111 ≈ 4.131 kar (4.206 − 18 − 57); 3:112 ≈ 4.244 kar (6.115 − 52 − 67 − 1.752); 3:113 ≈ 2.552 kar (2.622 − 18 − 52); 3:114 ≈ 3.924 kar (4.044 − 19 − 101); 3:115 ≈ 1.578 kar (1.639 − 18 − 43).

#### §5.1.4 — Halaman Hamka — inferensi DRAF

Halaman cetak Hamka (inferensi dari marker halaman + kalibrasi dossier-dossier sebelumnya — DRAF, belum diverifikasi terhadap cetakan): **3:111: 892–893; 3:112: 894–896; 3:113: 896–897; 3:114: 897–898; 3:115: 898–899**. Marker halaman yang terdeteksi (dalam berkas ekstrak `hamka-3-111-115.txt`, posisi relatif terhadap awal ekstrak): segmen 111 memuat 893 (kar 517857, header "(Ayat 111-112) 893"); segmen 112 memuat 894 (kar 520387, header "894 Tafsir Al-Azhar"), 895 (kar 523407, header "(Ayat 112) 895") dan 896 (kar 525036, header "896 Tafsir Al-Azhar"); segmen 113 memuat 897 (kar 527142, header "(Ayat 113-115) 897"); segmen 114 memuat 898 (kar 530087, header "898 Tafsir Al-Azhar"); segmen 115 memuat 899 (kar 533132, header "(Ayat 116-117) 899"). Halaman 894 dipakai bersama oleh 3:111 (ekor) dan 3:112 (awal) — halaman yang sama memuat dua ayat, seperti pola sebelumnya; halaman 896 dipakai bersama oleh 3:112 (ekor) dan 3:113 (awal); halaman 897 dipakai bersama oleh 3:113 (ekor) dan 3:114 (awal); halaman 898 dipakai bersama oleh 3:114 (ekor) dan 3:115 (awal).

### §5.2 — Al-Mishbah (Quraish Shihab) — TIDAK SEIMBANG (2/5): 3:111–113 KOSONG

**Temuan utama rentang ini: Mishbah TIDAK SEIMBANG — 3:111, 3:112, dan 3:113 KOSONG; 3:114 hanya dibahas frasanya; 3:115 penuh.** Berkas `mishbah2.txt` memuat blok "AYAT 110" (raw 422486–429302, baris 9349 s.d. AYAT 115 baris 9498) — blok yang sama dengan dossier 3:106–110 — yang isinya hanya komentar 3:110 (norm ≈ 4.471 kar, berakhir di tengah kalimat "Dalam kata *ummah* terselip makna-makna yang dalam. Ia mengandung…") lalu, sesudah celah derau OCR ±144 kar berisi header halaman "Kelompok V ayat 115", langsung membahas frasa *yusāriʿūna fī l-khayrāt* (3:114:10; norm 2.048 kar) sampai ujung blok. **Tidak ada satu kata pun tentang 3:111, 3:112, atau 3:113 di dalam blok itu** — pencarian kata kunci atas blok mentah: "kehinaan" 0, "membahayakan" 0, "tidak sama" 0, "sawā" 0, "qaimah" 0, "laysū" 0, "ḍuribat" 0, "ḥabl" 0, "ghaḍab" 0, "maskanah" 0, "anbiyā" 0 — dan celah derau antara komentar 3:110 dan pembahasan *yusāriʿūna* hanya ±144 kar, terlalu pendek untuk memuat uraian tiga ayat. Berkas `mishbah2_pdftotext.txt` menguatkan: penanda AYAT 111, AYAT 112, AYAT 113, AYAT 114 masing-masing **0 kemunculan** di wilayah Ali 'Imran; penanda AYAT 115 ada 1 kemunculan (baris 7743); pencarian kata kunci yang sama atas wilayah Ali 'Imran pdftotext juga 0 untuk isi 3:111–113 (temuan "kehinaan"/"membahayakan" di pdftotext terletak di luar wilayah ini — komentar Uhud 3:121+ dan ayat-ayat sebelumnya). Blok "AYAT 115" (raw 429302–430727, baris 9498 s.d. AYAT 116 baris 9534) memuat komentar 3:115 penuh (norm 1.382 kar). Salinan kedua di `mishbah2.txt` (offset ±1,2 jt) adalah **Surah an-Nisa'**, bukan Ali 'Imran — jangan dipakai (sama seperti dossier sebelumnya). **Uraian kosong 3:111–113 TIDAK diisi dari tafsir lain** — dicatat KOSONG apa adanya (lihat D-3830).

#### §5.2.1 — Ringkasan isi Mishbah per ayat (kata-kata sendiri)

**3:111 — KOSONG.** Tidak ada uraian Mishbah untuk ayat ini di `mishbah2.txt` maupun `mishbah2_pdftotext.txt` (lihat §5.2.2 dan D-3830).

**3:112 — KOSONG.** Tidak ada uraian Mishbah untuk ayat ini di `mishbah2.txt` maupun `mishbah2_pdftotext.txt` (lihat §5.2.2 dan D-3830).

**3:113 — KOSONG.** Tidak ada uraian Mishbah untuk ayat ini di `mishbah2.txt` maupun `mishbah2_pdftotext.txt` (lihat §5.2.2 dan D-3830).

**3:114 — hanya frasa *yusāriʿūna fī l-khayrāt* yang dibahas (ekor blok AYAT 110, 2.048 kar; bukan uraian ayat penuh).** Mishbah membaca frasa ini: *yusāriʿūna fī l-khayrāt* yang penulis terjemahkan dengan "bersegera mengerjakan pelbagai kebajikan", bukannya "bersegera kepada (mengerjakan) pelbagai kebajikan" seperti sementara penerjemah menerjemahkannya. Pilihan penulis itu disebabkan karena ayat ini tidak menggunakan kata *ilā* yang berarti menuju ke, tetapi ayat ini menggunakan kata *fī* yang berarti berada di dalam; ini memberi kesan bahwa sejak semula mereka telah berada di dalam koridor atau wadah kebajikan; mereka berpindah dari satu kebajikan kepada kebajikan yang lain, karena mereka telah berada di dalamnya, bukan berada di luar koridor itu. Bila mereka berada di luar koridor kebajikan, itu berarti mereka dalam kesalahan yang mengharuskan mereka pindah dari sana menuju kebajikan — tentu saja bukan ini yang dimaksud oleh ayat di atas, karena redaksi yang dipilihnya bukan menuju ke. Al-Qur'an seringkali menggunakan istilah semacam "termasuk orang-orang yang saleh" atau "termasuk orang-orang mukmin" dan lain-lain, yang menggambarkan seseorang masuk dalam satu kelompok — Nabi Sulaiman misalnya bermohon "Masukkanlah aku dengan rahmat-Mu ke dalam kelompok orang-orang saleh" (QS. an-Naml [27]: 19); Allah juga menginformasikan tentang Nabi Idris, Isma'il, Zulkifli as. bahwa "Kami masukkan mereka ke dalam rahmat, sesungguhnya mereka termasuk orang-orang yang saleh" (QS. al-Anbiya' [21]: 86). Ungkapan semacam ini dinilai oleh para ulama lebih baik dan lebih tinggi kualitasnya daripada menyatakan dia adalah orang saleh atau orang mukmin, karena: pertama, masuknya seseorang dalam kelompok pilihan menunjukkan kemantapan dan kepiawaiannya dalam persoalan atau sifat yang menandai kelompok itu; kedua, untuk menggambarkan sikap kebersamaan, yang merupakan ciri ajaran Ilahi — yang masuk dalam satu kelompok, berarti ia tidak sendiri, tetapi bersama semua anggota kelompok itu, dan seperti diketahui bantuan Allah dianugerahkan-Nya kepada yang berjamaah, dan serigala tidak menerkam kecuali domba yang sendirian — demikian dua sabda Nabi Muhammad saw. (lihat D-3831 — ekor blok AYAT 110 ini sudah dicatat di dossier 3:106–110 sebagai D-3770/D-3784; di sini dipastikan bahwa inilah **satu-satunya** isi Mishbah untuk 3:114, dan bahwa 3:111–113 tidak dibahas sama sekali). Derau OCR pada ekor ini: kepala rusak (±150 kar), "berjamuah" (= berjamaah), "Kelompok V ayat 115" header halaman.

**3:115 — qiraat *wa-mā tafʿalū* vs *wa-mā yafʿalū*; balasan duniawi dan ukhrawi.** Mishbah membaca ayat ini: menurut Syekh Muhammad Thahir Ibn 'Asyur, mayoritas ulama membaca ayat di atas dengan *wa-mā tafʿalū*, yakni "apa saja yang kamu kerjakan". Berbeda dengan bacaan imam-imam qiraat Hamzah, al-Kisa'i dan Hafsh yang membacanya *wa-mā yafʿalū* yang terjemahannya "apa saja yang mereka kerjakan". Jika kita membaca ayat tersebut sesuai bacaan mayoritas, maka ayat ini tidak ditujukan kepada Ahl al-Kitab, tetapi kaum Muslimin; sedang bila dibaca dengan bacaan kedua, maka ayat ini berbicara tentang Ahl al-Kitab, dalam hal ini golongan yang berlaku lurus dan mengamalkan nilai-nilai luhur. Terhadap mereka — dan tentu terhadap kaum Muslimin juga — dinyatakan bahwa apa saja amal saleh yang mereka kerjakan, seperti bersedekah, membantu orang lain, dan sebagainya, maka sekali-kali mereka tidak dikufuri, yakni mereka disyukuri dan diberi balasan. Jika hal itu mereka lakukan tanpa iman, maka mereka mendapat balasan duniawi, sedang jika mereka melakukannya dengan iman yang benar, maka mereka mendapat balasan duniawi dan ukhrawi, karena dengan demikian mereka adalah orang-orang yang bertakwa dan Allah Maha Mengetahui orang-orang yang bertakwa (lihat D-3832). Derau OCR pada blok ini: kepala rusak (±47 kar), "NOD Sibel pak ty By ASS LES | glad Gg".

#### §5.2.2 — Asal dan keadaan blok Mishbah

| Ayat | Berkas | Keadaan | Panjang (norm) |
|---|---|---|---|
| 3:111 | — | **KOSONG — tidak ada uraian di `mishbah2.txt` maupun pdftotext** | 0 kar |
| 3:112 | — | **KOSONG — tidak ada uraian di `mishbah2.txt` maupun pdftotext** | 0 kar |
| 3:113 | — | **KOSONG — tidak ada uraian di `mishbah2.txt` maupun pdftotext** | 0 kar |
| 3:114 | `mishbah2.txt` ekor blok AYAT 110 | **hanya frasa *yusāriʿūna fī l-khayrāt* (3:114:10) yang dibahas; bukan uraian ayat penuh** | 2.048 kar (dari "yusari" s.d. ujung blok) |
| 3:115 | `mishbah2.txt` blok AYAT 115 | penuh; kepala rusak ±47 kar | 1.382 kar (komentar proper ≈ 1.196 kar) |

Folio: AYAT 110 baris 9349 ≈ folio 169,14; AYAT 115 baris 9498 ≈ 171,88 — menurut kalibrasi lama (inferensi — DRAF; D8 TAHAN DRAF — kalibrasi folio Mishbah perlu ditinjau ulang, lihat §9.2 butir 12 dossier 3:101–105). Nomor halaman tercetak pdftotext (157 untuk 3:96, lihat dossier 3:91–95 §5.2.2) mengisyaratkan kalibrasi itu mungkin rendah ±8–10 — konsisten dengan temuan sebelumnya. `mishbah2_pdftotext.txt` memuat AYAT 115 (1 kemunculan) di wilayah Ali 'Imran, tetapi **AYAT 111, AYAT 112, AYAT 113, AYAT 114, dan AYAT 116 TIDAK ADA di pdftotext** (0 kemunculan) — pdftotext bukan saksi pengganti untuk 3:111–114; untuk 3:115 pdftotext memuat blok yang sama dengan `mishbah2.txt` (ekor *yusāriʿūna* yang sama persis s.d. AYAT 115).

**Blok AYAT 110 berakhir di tengah kalimat (temuan baru).** Komentar 3:110 di dalam blok AYAT 110 berakhir dengan kalimat yang terpotong: "Dalam kata *ummah* terselip makna-makna yang dalam. Ia mengandung…" — lalu derau OCR ±144 kar (termasuk header halaman "Kelompok V ayat 115 Surah Al 'Imran (3)") — lalu langsung pembahasan *yusāriʿūna*. Kelanjutan kalimat "Ia mengandung…" itu tidak terbaca di `mishbah2.txt` maupun di pdftotext (pdftotext pada titik yang sama juga memuat derau "© 186" dan langsung "Kelompok V ayat 115"). Dicatat DRAF (D-3833) — kemungkinan halaman cetak yang hilang/rusak di sumber ekstrak, bukan pemotongan oleh lab.

**Tidak ada penanda AYAT 111–114 (temuan yang kini TERJAWAB).** Di wilayah Ali 'Imran `mishbah2.txt`, penanda AYAT 111, AYAT 112, AYAT 113, dan AYAT 114 masing-masing **0 kemunculan**; penanda berikutnya sesudah AYAT 110 (raw 422486) adalah AYAT 115 (raw 429302). Dossier 3:106–110 (D-3770, D-3784) meneruskan pertanyaan ini ke dossier ini; **jawabannya kini pasti: komentar 3:111–114 tidak ada sebagai blok tersendiri — 3:111–113 tidak dibahas sama sekali, dan 3:114 hanya dibahas frasa *yusāriʿūna*-nya di ekor blok AYAT 110**. Apakah kekosongan ini berasal dari cetakan Mishbah sendiri atau dari hilangnya halaman pada ekstrak lab tidak dapat diputus dari berkas-berkas ini — diteruskan sebagai pertanyaan terbuka ke koordinator (lihat §9.2 butir 8).

### §5.3 — Kemenag Tahlili (surahquran + equran) — 5/5

**Surahquran (Tafsir Al-tahlili):** 3:111 = 987 kar; 3:112 = 756 kar; 3:113 = 805 kar; 3:114 = 1.112 kar; 3:115 = 623 kar — **total 4.283 kar**. **Equran (teks mentah):** 3:111 = 979 kar; 3:112 = 749 kar; 3:113 = 807 kar; 3:114 = 1.115 kar; 3:115 = 625 kar — **total 4.275 kar**.

**Pola equran menghilangkan matn Arab — 0 kali rentang ini:**

- **3:111:** selisih 8 kar — artefak saja (penomoran "(1)"/"(2)"/"(3)" ditulis `( 1 )` di surahquran vs `(1)` di equran + gaya kutip `“ ”` vs `"`). Tidak ada matn Arab yang hilang (Arab 0 di kedua versi).
- **3:112:** selisih 7 kar — artefak saja (tanda kurung `( Yahudi )` di surahquran vs `(Yahudi)` di equran + transliterasi *ḥabl min Allāh* di equran vs *habl min Allah* di surahquran). Tidak ada matn Arab yang hilang (Arab 0 di kedua versi).
- **3:113:** selisih 2 kar — artefak saja (transliterasi *Ṡa‘labah bin Sa‘īd* / *‘Ubaid* / *Al-Qur’an* di equran vs *sa'labah bin Sa'id* / *'Ubaid* / *Al-Qur'an* di surahquran). Tidak ada matn Arab yang hilang (Arab 0 di kedua versi).
- **3:114:** norm-equal (selisih 3 kar hanya spasi; lihat D-3841).
- **3:115:** norm-equal (selisih 2 kar hanya spasi; lihat D-3841).

#### Ringkasan isi tahlili per ayat (kata-kata sendiri)

**3:111 — gangguan Ahli Kitab hanya celaan; mereka tidak pernah menang.** Tahlili membaca ayat ini: Ahli Kitab itu tidak membahayakan umat Islam, kecuali sekadar menyakiti hati dengan perkataan yang keji, atau dengan menjelek-jelekkan sifat Nabi dan menjauhkan manusia dari agama Islam. Segala usaha dan tipu daya mereka akan hilang tak berbekas ditelan oleh keteguhan iman dan ketabahan berjuang yang dimiliki oleh kaum Muslimin. Mereka hanya mencaci, mencela, memburuk-burukkan Islam, mencoba menimbulkan keraguan dan mengumpat Nabi. "Dan jika mereka berperang dengan kamu pastilah mereka berbalik melarikan diri ke belakang" — mereka tidak pernah berhasil menimbulkan kerugian besar di kalangan Muslimin. "Kemudian mereka tidak akan mendapat pertolongan" untuk mencapai kemenangan — memang belum pernah mereka mendapat kemenangan di dalam peperangan melawan Islam, meskipun mereka bersekutu dengan kaum musyrikin.

**3:112 — jizyah sebagai tali Allah; terusir dari Madinah.** Tahlili membaca ayat ini: dengan kekafiran dan keingkaran para Ahli Kitab (Yahudi), serta tindak-tanduk mereka yang keterlaluan memusuhi umat Islam dengan berbagai cara dan usaha, Allah menimpakan kehinaan kepada mereka di mana saja mereka berada, kecuali bila mereka tunduk dan patuh kepada peraturan dan hukum Allah dengan membayar jizyah, yaitu pajak untuk memperoleh jaminan keamanan (*ḥabl min Allāh*) dan mereka memperoleh keamanan dari kaum Muslimin (*ḥabl min al-nās*) (lihat D-3834). Tetapi hal ini tidak dapat mereka laksanakan dalam pergaulan mereka dengan Nabi dan para sahabatnya di Madinah, bahkan mereka selalu menentang dan berusaha melemahkan posisi kaum Muslimin dan tetap memusuhi Islam. Karena itu mereka mendapat kemurkaan Allah, ditimpa kehinaan dan terusir dari Madinah (lihat D-3836).

**3:113 — Abdullah bin Salam dan kawan-kawan membaca Qur'an semalam suntuk.** Tahlili membaca ayat ini: orang Yahudi adalah suatu kaum yang mempunyai sifat-sifat dan perbuatan buruk, antara lain mereka kafir kepada ayat-ayat Allah, membunuh para nabi tanpa alasan yang benar, tetapi mereka semua tidak sama. Ada di antara mereka yang beriman, sekalipun kebanyakan di antaranya adalah orang-orang fasik. Abdullah bin Salam, Tha'labah bin Sa'id, Usaid bin 'Ubaid dan kawan-kawannya adalah orang-orang Yahudi dari Ahli Kitab yang menegakkan kebenaran dan keadilan, tidak menganiaya orang, memeluk agama Islam dan tidak melanggar perintah-perintah Allah (lihat D-3835). Mereka membaca ayat-ayat Al-Qur'an dengan tekun dan penuh perhatian pada waktu malam yang diawali dengan terbenamnya matahari dan diakhiri dengan terbitnya fajar, ketika orang tidur nyenyak, dan mereka juga sujud mengadakan hubungan langsung dengan Allah swt.

**3:114 — iman yang sungguh-sungguh: rukun iman, amar ma'ruf, berlomba dalam kebajikan.** Tahlili membaca ayat ini: mereka beriman kepada Allah dan kepada hari akhirat dengan iman yang sungguh-sungguh, iman yang tidak dicampur dengan kemunafikan. Beriman kepada Allah berarti beriman pula kepada yang wajib diimani dan dipercayai, mencakup rukun iman seperti beriman kepada malaikat, para rasul, kitab-kitab samawi, qada dan qadar dan sebagainya. Beriman kepada hari akhirat berarti menjauhi segala macam maksiat, karena yakin apabila mereka berbuat maksiat di dunia mereka diazab di hari kemudian, dan mereka mengadakan kebajikan karena mengharapkan pahala dan keridaan Allah. Setelah mereka menyempurnakan diri dengan sifat-sifat dan amal perbuatan yang baik seperti tersebut di atas, mereka juga berusaha untuk menyelamatkan orang lain dari kesesatan, membimbing mereka kepada jalan kebaikan dengan amar makruf, dan mencegah mereka dari perbuatan yang dilarang agama dengan jalan nahi mungkar. Selanjutnya mereka secara bersama-sama dan berlomba-lomba mengadakan pelbagai kebajikan. Oleh karena mereka telah memiliki sifat-sifat mulia dan amal baik seperti tersebut, Allah memasukkan mereka kepada golongan orang yang saleh.

**3:115 — provokasi Yahudi fasik dijawab: pahala tidak dihalangi.** Tahlili membaca ayat ini: orang-orang Yahudi yang masih fasik senantiasa mengadakan provokasi kepada teman-temannya yang sudah beriman dan masuk Islam, bahwa mereka akan rugi dengan imannya itu. Sebagai jawaban dan bantahan atas perbuatan buruk mereka itu, ditegaskan bahwa kebajikan apa saja yang telah dikerjakan oleh mereka yang telah beriman, mereka tetap akan memperoleh pahala dari amal perbuatannya dan tidak akan dihalangi sedikit pun menerimanya. Allah Maha Mengetahui orang-orang yang benar-benar beriman dan bertakwa di antara mereka; karenanya amal perbuatan mereka tidak akan disia-siakan tetapi akan diberi pahala yang berlipat ganda (lihat D-3836).

### §5.4 — Kemenag ringkas vs Wajiz — verbatim 5/5; F-334: 0 8-gram bersama

**Ringkas (qurano):** 3:111 = 523 kar; 3:112 = 783 kar; 3:113 = 537 kar; 3:114 = 405 kar; 3:115 = 352 kar — **total 2.600 kar**. **Wajiz (surahquran):** 3:111 = 522 kar; 3:112 = 782 kar; 3:113 = 535 kar; 3:114 = 403 kar; 3:115 = 352 kar — **total 2.594 kar**. **Ringkas = Wajiz verbatim 5/5** — 3:115 sama-norm persis; 3:111, 3:112, 3:113, 3:114 hanya artefak spasi sebelum koma (qurano memakai " ," di 1–2 tempat per ayat). Tidak ada selisih isi pada rentang ini.

**Pola ringkas–Mishbah (F-334): 0 8-gram bersama di kelima ayat.** Wajiz 3:111–3:114 dibandingkan dengan blok AYAT 110 (6.663 kar, berisi komentar 3:110 + frasa 3:114) dan Wajiz 3:115 dengan blok AYAT 115 (1.382 kar) — tidak satu pun 8-gram bersama. Catatan metode: untuk 3:111–3:113 perbandingan ini bersifat kosong secara substansi karena Mishbah memang tidak membahas ketiga ayat itu (lihat §5.2); untuk 3:114, Wajiz tidak berbagi satu pun 8-gram dengan pembahasan frasa *yusāriʿūna* Mishbah. **Status F-334 sebagai temuan lab ("ringkas = Wajiz verbatim") TIDAK berubah di sini** — tidak ada temuan baru yang perlu dieskalasi (D-3842).

#### Ringkasan isi Wajiz per ayat (kata-kata sendiri)

**3:111 — Allah menjaga selama tiga faktor dijalankan.** Wajiz membaca ayat ini: meskipun kebanyakan Ahli Kitab adalah fasik, tetapi mereka tidak akan membahayakan kamu, karena Allah akan menjaga kamu selama kamu menjalankan tiga faktor yang disebut dalam ayat sebelumnya. Tidak ada yang bisa mereka lakukan kecuali gangguan-gangguan kecil saja, seperti cemoohan, ancaman, dan cercaan. Dan jika suatu ketika mereka memerangi kamu, niscaya Allah akan menolong orang-orang yang beriman, sehingga mereka mundur berbalik ke belakang karena kalah. Selanjutnya mereka tidak mendapat pertolongan dari siapapun.

**3:112 — tali agama dan tali perjanjian; durhaka dan mengubah kitab.** Wajiz membaca ayat ini: tidak saja menderita kekalahan, mereka selalu diliputi kehinaan dan tidak ada lagi kebanggaan akibat kekalahan itu di mana saja mereka berada, kecuali jika mereka berpegang pada dua hal, yaitu tali ajaran agama Allah dan tali perjanjian dengan manusia di mana mereka akan aman selama perjanjian itu berlaku. Tetapi mereka melanggar, sehingga mendapat murka dari Allah dan selalu diliputi kesengsaraan. Murka Allah kepada mereka yang demikian itu karena mereka mengingkari ayat-ayat Allah dan membunuh para nabi tanpa hak, padahal tidak ada alasan yang menyebabkan nabi pantas dibunuh. Yang demikian itu, yaitu kekufuran dan pembunuhan yang terjadi, karena mereka terus-menerus durhaka dan melampaui batas, banyak berbuat maksiat, memuja dunia, serta mengubah isi kitab suci mereka (lihat D-3840).

**3:113 — golongan yang jujur dan lurus di antara Ahli Kitab.** Wajiz membaca ayat ini: pada ayat sebelumnya dijelaskan bahwa Ahli Kitab diliputi rasa kehinaan karena kalah perang, maka dalam ayat ini dijelaskan bahwa mereka itu tidak seluruhnya sama dalam hal ingkar kepada Allah dan jahat terhadap sesama manusia. Di antara Ahli Kitab ada golongan yang jujur, lurus, melaksanakan tuntunan Nabi mereka, beriman kepada Allah dan kerasulan Muhammad. Hal ini dikarenakan mereka membaca ayat-ayat Allah pada sebagian malam hari, dan mereka juga tunduk kepada Allah dengan bersujud, yaitu tunduk dan patuh dan mendirikan salat.

**3:114 — iman yang benar tampak pada perilaku.** Wajiz membaca ayat ini: mereka beriman kepada Allah dan hari akhir dengan iman yang benar, sehingga tampak pada perilaku mereka, menyuruh berbuat yang makruf dan mencegah dari yang mungkar dan bersegera serta tidak menunda-nunda mengerjakan berbagai kebajikan. Mereka termasuk orang-orang saleh, yaitu orang yang baik dan mengajak orang lain untuk berbuat baik. Mereka itulah orang-orang yang beruntung dan mendapat rida Allah.

**3:115 — amal saleh pasti diberi pahala.** Wajiz membaca ayat ini: untuk menyenangkan hati mereka, maka Allah memberitahu bahwa amal saleh dan kebajikan apa pun yang mereka kerjakan, baik yang tersembunyi maupun yang tampak, tidak ada yang mengingkarinya dan pasti akan diberi pahala dari Allah. Dan Allah Maha Mengetahui orang-orang yang benar-benar beriman dan bertakwa yang berbuat baik hanya untuk mencari rida-Nya.

### §5.5 — Jalalayn dan Mokhtasar — 5/5

**Jalalayn (surahquran):** 3:111 = 494 kar; 3:112 = 777 kar; 3:113 = 341 kar; 3:114 = 328 kar; 3:115 = 362 kar — **total 2.302 kar**. **Mokhtasar (surahquran):** 3:111 = 415 kar; 3:112 = 553 kar; 3:113 = 471 kar; 3:114 = 349 kar; 3:115 = 397 kar — **total 2.185 kar**. Terjemahan Shihab (surahquran): 322/533/241/329/155 (total 1.580 kar). Terjemahan Muntakhab (surahquran): 323/534/242/330/156 (total 1.585 kar) — lihat D-1472 di §5.6.

#### Ringkasan isi Jalalayn per ayat (kata-kata sendiri)

**3:111 — gangguan lisan saja; kalah lalu tidak ditolong.** Jalalayn membaca ayat ini secara harfiah: "(Mereka sekali-kali tidak akan dapat memberi mudarat kepadamu)" — maksudnya sedikit pun juga orang-orang Yahudi tidak akan dapat memberi mudarat terhadap kaum Muslimin — "(kecuali gangguan saja)" — yakni gangguan lisan seperti makian dan ancaman — "(dan jika mereka berperang dengan kamu maka mereka akan berbalik melarikan diri)" — karena menderita kekalahan — "(kemudian mereka tidak mendapat pertolongan)" — untuk menghadapi kamu; sebaliknya kamulah yang akan mendapat pertolongan untuk menghadapi mereka.

**3:112 — kehinaan di mana pun; dua tali; melampaui yang halal.** Jalalayn membaca ayat ini secara harfiah: "(Ditimpakan atas mereka kehinaan di mana pun mereka berada)" — sehingga bagi mereka tak ada kemuliaan dan keamanan — "(kecuali) dengan dua hal: (dengan tali dari Allah dan tali dari manusia)" — yang beriman, yang merupakan janji dari mereka kepada Ahli Kitab bahwa mereka akan diberi keamanan dengan imbalan pembayaran upeti, maka tak ada jaminan bagi mereka selain dengan itu — "(dan mereka kembali mendapat kemurkaan dari Allah dan ditimpakan atas mereka kerendahan. Demikian itu bahwa mereka)" — artinya disebabkan karena mereka — "(kafir akan ayat-ayat Allah dan membunuh para nabi tanpa alasan yang benar. Demikian itu)" — sebagai pengukuhan — "(disebabkan mereka durhaka)" — akan perintah Allah — "(dan mereka melanggar batas)" — artinya melampaui yang halal hingga jatuh kepada yang haram.

**3:113 — Abdullah bin Salam dan sahabat-sahabatnya; sujud maksudnya salat.** Jalalayn membaca ayat ini secara harfiah: "(Mereka itu tidaklah)" — maksudnya Ahli-ahli Kitab — "(sama) atau serupa. (Di antara Ahli Kitab ada golongan yang bersikap lurus)" — jujur dan teguh berdiri di atas kebenaran seperti Abdullah bin Salam r.a. dan sahabat-sahabatnya (lihat D-3837) — "(mereka membaca ayat-ayat Allah di saat-saat malam hari sedangkan mereka bersujud)" — maksudnya salat, menjadi *hal*.

**3:114 — yang dilukiskan tadi termasuk orang saleh; ada pula yang tidak.** Jalalayn membaca ayat ini secara harfiah: "(Mereka beriman kepada Allah dan hari yang akhir, menyuruh kepada yang makruf dan melarang dari yang mungkar dan berlomba-lomba mengerjakan kebaikan. Mereka itulah)" — yakni yang dilukiskan tadi — "(termasuk orang-orang yang saleh). Di antara mereka ada pula yang tidak seperti demikian dan tidak termasuk orang-orang yang saleh."

**3:115 — dua versi qiraat: *yafʿalū* atau *tafʿalū*.** Jalalayn membaca ayat ini secara harfiah: "(Apa-apa yang mereka kerjakan)" — yang dikerjakan oleh umat yang lurus tadi, dengan *ya* atau yang kamu kerjakan, wahai umat, dengan *ta* — "(berupa kebaikan, maka tidaklah akan tertutup)" — menurut dua versi tadi artinya tidaklah akan terhalang untuk mendapatkan pahalanya tetapi akan tetap diberi balasannya — "(Dan Allah Maha Mengetahui akan orang-orang yang bertakwa.)" (lihat D-3838).

#### Ringkasan isi Mokhtasar per ayat (kata-kata sendiri)

**3:111 — permusuhan tidak menimpakan mudarat kecuali ucapan yang menyakiti.** Mokhtasar membaca ayat ini: betapapun mereka menunjukkan sikap permusuhan kepada kalian — wahai orang-orang mukmin — mereka tidak akan dapat menimpakan mudarat kepada agama maupun diri kalian, kecuali berupa ucapan yang menyakiti hati kalian, menjelek-jelekkan agama, mengolok-olok kalian dan sebagainya. Dan jika mereka memerangi kalian niscaya mereka akan lari tunggang langgang di hadapan kalian, dan mereka tidak akan menang melawan kalian.

**3:112 — terkepung kehinaan; kemiskinan; membunuh nabi semena-mena.** Mokhtasar membaca ayat ini: orang-orang Yahudi senantiasa terkepung oleh kehinaan dan kenistaan di manapun mereka berada. Mereka tidak akan mendapatkan jaminan keamanan kecuali dengan perjanjian atau jaminan keamanan dari Allah — Ta'ālā — atau dari manusia, dan mereka pulang dengan membawa murka dari Allah. Dan mereka juga akan ditimpa kemiskinan dan kemelaratan. Hal itu disebabkan oleh sikap mereka yang mengingkari ayat-ayat Allah dan membunuh para nabi secara semena-mena. Dan hal itu juga disebabkan oleh kedurhakaan dan perbuatan mereka yang suka melanggar batas-batas Allah.

**3:113 — golongan istiqamah sebelum kenabian Muhammad; sisanya masuk Islam.** Mokhtasar membaca ayat ini: kondisi orang-orang Ahli Kitab itu tidaklah sama. Ada sekelompok orang mereka yang mengikuti agama Allah secara konsisten (*istiqamah*). Mereka mematuhi perintah-perintah Allah dan larangan-larangan-Nya. Mereka membaca ayat-ayat Allah di waktu-waktu malam ketika mereka sedang melaksanakan salat malam karena Allah. Golongan ini ada sebelum kenabian Muhammad — 'alaihiṣ ṣalātu was salām — dan sisa-sisa mereka yang menjumpai masa kenabian Muhammad menyatakan masuk Islam (lihat D-3839).

**3:114 — iman yang mantap; memanfaatkan waktu ibadah untuk menabung kebajikan.** Mokhtasar membaca ayat ini: mereka beriman kepada Allah dan Hari Akhir dengan keimanan yang mantap. Mereka menyuruh berbuat yang makruf dan baik, melarang berbuat yang munkar dan buruk, giat dalam melakukan kebajikan, dan selalu memanfaatkan waktu-waktu ibadah (untuk menabung kebajikan). Mereka itu adalah hamba-hamba Allah yang memiliki niat dan amal perbuatan yang baik.

**3:115 — pahala tidak disia-siakan sedikit pun.** Mokhtasar membaca ayat ini: apapun kebajikan yang mereka lakukan, sedikit maupun banyak, tidak akan disia-siakan pahalanya dan tidak akan dikurangi sedikitpun. Dan Allah Maha Mengetahui orang-orang bertakwa yang senantiasa menjalankan perintah-perintah-Nya dan menjauhi larangan-larangan-Nya. Tidak ada sedikit pun amalan mereka yang luput dari pengetahuan-Nya, dan Dia akan memberi mereka balasan atas amal perbuatan tersebut.

### §5.6 — D-1472 (Terjemahan Shihab vs Muntakhab) — 149/149 strong (normalizer diperluas 2026-12-01: +"!")

**D-1472 kini 149/149 strong (144+5)** — DIPUTUSKAN koordinator 2026-12-01: strong-normalizer diperluas untuk mengupas "!" di ujung (dossier 3:101–105 §9.2 butir 7). Lima ayat rentang ini strong verbatim dengan normalizer yang diperluas. **Tidak ada selisih isi.** Riwayat: sebelum perluasan pertama, 132/134 strong; sesudah perluasan pertama 134/134; sebelum perluasan kedua 138/139; sesudah perluasan kedua 139/139; s.d. 3:110: 144/144; kini 149/149.

- **3:111** (Shihab 322 kar vs Muntakhab 323 kar): hanya 2 perbedaan — (a) gaya kutip `’` (Shihab) vs `'` (Muntakhab) pada *'an al-munkar*; (b) **"." di ujung Muntakhab saja**. Strong.
- **3:112** (Shihab 533 kar vs Muntakhab 534 kar): hanya 1 perbedaan — **"." di ujung Muntakhab saja**. Strong.
- **3:113** (Shihab 241 kar vs Muntakhab 242 kar): hanya 1 perbedaan — **"." di ujung Muntakhab saja**. Strong.
- **3:114** (Shihab 329 kar vs Muntakhab 330 kar): hanya 1 perbedaan — **"." di ujung Muntakhab saja**. Strong.
- **3:115** (Shihab 155 kar vs Muntakhab 156 kar): hanya 1 perbedaan — **"." di ujung Muntakhab saja**. Strong.

(Perincian diff ada di `analisis-tafsir-3-111-115.txt` dan dihitung ulang sesi ini.)

### §5.7 — E8: ujaran malaikat 3:47 — TETAP TERBUKA s.d. 3:115

**"malaikat" (case-insensitive) = 1 di rentang ini; "Jibril" (case-insensitive) = 0** — satu-satunya sebutan ada di tahlili 3:114: "…mencakup rukun iman seperti beriman kepada malaikat, para rasul, kitab-kitab samawi, qada dan qadar dan sebagainya" — **tentang rukun iman (kewajiban beriman kepada malaikat), bukan ujaran malaikat 3:47, dan bukan penutup ujaran 3:47.** Hamka 3:111–115: 0/0. Mishbah blok AYAT 110 (3:111–114) dan blok AYAT 115: 0/0. Tahlili 3:111–113, 3:115: 0/0. Jalalayn 3:111–115: 0/0. Mokhtasar 3:111–115: 0/0. Wajiz 3:111–115: 0/0. **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi di 3:47–3:115 (TERBUKA).** Tim tafsir yang memutus status ujaran 3:47. Pemeriksaan sesi ini memakai pencarian case-insensitive sesuai keputusan metode dossier 3:96–100 §9.2 butir 10.

### §5.8 — Asbab an-nuzul — NOL klaim baru

**Tidak ada klaim asbab baru pada rentang ini.** Pencarian "sebab turun" / "sebab turunnya" / "turunnya ayat" / "asbab" / "nuzul" (case-insensitive) = **0** di Hamka 3:111–115, Mishbah blok AYAT 110 dan AYAT 115, tahlili 3:111–115, Wajiz 3:111–115, Jalalayn 3:111–115, dan Mokhtasar 3:111–115. Yang ada hanyalah penyebutan latar sejarah tanpa klaim sebab turun — Hamka 3:112 (komplotan Yahudi Madinah hendak membunuh Nabi; perjanjian Madinah), tahlili 3:112 (terusir dari Madinah), tahlili 3:115 (provokasi Yahudi fasik kepada teman-temannya yang sudah beriman) — semuanya dicatat sebagai klaim sejarah/tafsir (D-3823, D-3836), **bukan asbab**, dan tetap DRAF sampai verifikasi primer (standar-korpus.md §11 C).

## §6 — Waqf

Per-verse (Tanzil):

| Ayat | Standalone waqf |
|---|---|
| 3:111 | ۖ ×1 (setelah token QAC #4 *adhan*) |
| 3:112 | ۚ ×2 (setelah token QAC #20 *l-maskanatu* dan #30 *ḥaqqin*) |
| 3:113 | ۞ ×1 (sebelum token QAC #1 *laysū*) dan ۗ ×1 (setelah token QAC #2 *sawāan*) |
| 3:114 | — (tidak ada) |
| 3:115 | ۗ ×1 (setelah token QAC #6 *yukʿfarūhu*) |

Kumulatif ke 3:115 = **601** (ۖ194/ۗ158/ۚ210/ۙ6/ۘ4/ۛ4/۞25). Delta rentang ini: ۖ +1 (3:111), ۗ +2 (3:113, 3:115), ۚ +2 (3:112 ×2), ۞ +1 (3:113), ۙ/ۘ/ۛ +0. **Surah 3 saja (2.065 token-naif): 111** (ۖ33/ۗ41/ۚ31/۞6). Verifikasi: 2.065 − 111 − 4 basmalah = 1.950 ✓ (cocok dengan hitungan §3.1). Waqf Bayna.co = Tanzil 5/5 (lihat §3.5).

## §7 — DRAF dan catatan

**D-3787 s.d. D-3852 (66 butir) — tidak ada yang DIKUNCI.** Nomor D berikutnya **D-3853**.

### §7.1 — Teks dan terjemahan (D-3787–D-3806 = 20 butir)

| D | Butir | Keterangan |
|---|---|---|
| D-3787 | Codepoint baru vs Surah 2: tidak ada; kumulatif Surah 3 berubah | U+06E2 = 2 di rentang ini (3:112 kata #28, 3:115 kata #8) — kumulatif Surah 3 **20 → 22**; U+0654 = 2 (3:112 kata #25, 3:114 kata #4) — kumulatif **19 → 21**; U+06E5 = 0, U+06E6 = 0, U+06E7 = 0, U+06ED = 0; U+06D5 = 0 (juga 0 di seluruh Tanzil); U+06E5 tetap 17, U+06E6 tetap 18, U+06E7 tetap 6, U+06ED tetap 1. |
| D-3788 | AQC U+06ED ×1 pada 3:111 | Token *adhan* (QAC #4, sesudah fathatan) membawa U+06ED di AQC — pola yang sama dengan D-3497 (3:103–105: U+06ED sesudah tanwin). |
| D-3789 | AQC U+06E2 ×4 pada 3:112 | Token *biḥablin* (QAC #8), *waḥablin* (#11), *bighaḍabin* (#15), *ḥaqqin* (#30) membawa U+06E2 di AQC, semuanya sesudah kasratan (AQC total U+06E2 = 5 termasuk U+06E2 Tanzil sendiri pada kata #28). |
| D-3790 | AQC U+06ED ×3 pada 3:113 | Token *sawāʾan* (QAC #2, sesudah fathatan), *ummatun* (#6) dan *qāʾimatun* (#7, sesudah dammatan) membawa U+06ED di AQC. |
| D-3791 | AQC substitusi pada 3:114 | Token *l-ākhiri* (QAC #4): Tanzil `ٱلْـَٔاخِرِ` (tatweel + U+0654) vs AQC `ٱلْءَاخِرِ` (hamzah mandiri U+0621, tanpa tatweel dan tanpa U+0654) — substitusi, bukan sekadar tambahan. |
| D-3792 | AQC U+06E2 ×1 pada 3:115 | Token *khayrin* (QAC #4, sesudah kasratan) membawa U+06E2 di AQC (AQC total U+06E2 = 2 termasuk U+06E2 Tanzil sendiri pada kata #8). |
| D-3793 | QC tatweel 3:111 | Tatweel pada *yuqātilūkum* (QAC #6) — 1 kata. |
| D-3794 | QC tatweel 3:112 | Tatweel pada *bi-āyāti* (QAC #25) — QC 2 tatweel pada kata itu vs Tanzil 1 (sisipan bersih +1). |
| D-3795 | QC tatweel 3:113 | Tatweel pada *l-kitābi* (QAC #5) dan *āyāti* (QAC #9) — 2 kata. |
| D-3796 | QC tatweel 3:114 | Tatweel pada *wayusāriʿūna* (QAC #10), *wa-ulāʾika* (#13), *l-ṣāliḥīna* (#15) — 3 kata (kata #4 *l-ākhiri* sama dengan Tanzil, 1 tatweel di kedua versi). |
| D-3797 | QC strict 3:115; seri 26/115 | 3:115 identik strict QC = Tanzil (satu-satunya ayat rentang ini); seri identik Surah 3 s.d. 3:115 = **26/115** (25/110 + 1/5). |
| D-3798 | Bimas gagal ke-23 | Bimas gagal ke-23 (403, body 34 byte pada kedua endpoint; shell Angular 4.999 byte); lubang kini 100 ayat (3:16–115). 2019/latin/catatan kaki/waqf TIDAK TERSEDIA. Catatan kaki terakhir yang terverifikasi tetap no. 86 (3:13). |
| D-3799 | Saheeh 3:112 = 1 sup | Saheeh memakai 1 `<sup>` penanda di 3:112; ayat lain 0 kecuali 3:113. |
| D-3800 | Saheeh 3:113 = 1 sup | Saheeh memakai 1 `<sup>` penanda di 3:113. |
| D-3801 | R33 3:113 = 1 sup | R33 memakai 1 `<sup>` penanda di 3:113; ayat lain 0. |
| D-3802 | Waqf 3:111 | ۖ ×1 setelah token QAC #4 (*adhan*). |
| D-3803 | Waqf 3:112 | ۚ ×2 setelah token QAC #20 (*l-maskanatu*) dan #30 (*ḥaqqin*). |
| D-3804 | Waqf 3:113 | ۞ ×1 sebelum token QAC #1 (*laysū*) dan ۗ ×1 setelah token QAC #2 (*sawāan*). |
| D-3805 | Waqf 3:114 | Tidak ada waqf mandiri pada 3:114. |
| D-3806 | Waqf 3:115 | ۗ ×1 setelah token QAC #6 (*yukʿfarūhu*). |

### §7.2 — Anotasi (D-3807–D-3820 = 14 butir)

| D | Butir | Keterangan |
|---|---|---|
| D-3807 | ʾ-l-h 3:112:10 | Lokus *al-lahi* — akar DRAF (keputusan D-37: *ism ʿalam* vs a-l-h). |
| D-3808 | ʾ-l-h 3:112:17 | Lokus *al-lahi* — akar DRAF. |
| D-3809 | ʾ-l-h 3:112:26 | Lokus *al-lahi* — akar DRAF. |
| D-3810 | ʾ-l-h 3:113:10 | Lokus *al-lahi* — akar DRAF. |
| D-3811 | ʾ-l-h 3:114:2 | Lokus *al-lahi* — akar DRAF. |
| D-3812 | ʾ-l-h 3:115:7 | Lokus *al-lahi* — akar DRAF. |
| D-3813 | n-w-s 3:112:13 | Lokus *al-nāsi* — akar DRAF; **Bayna.co membaca akar "أنس" (ʾ-n-s), bertentangan dengan QAC n-w-s** — konflik pendataan DRAF. |
| D-3814 | d-b-r akar baru | Akar **d-b-r** dari *l-adbāra* (3:111:8) — divalidasi 0-hit + Tanzil-wide 44 lokus asli (0 positif palsu); total akar lab 512 → **513** (503 TERVALIDASI, 10 DRAF). |
| D-3815 | Saksi ẓarf 94 (DIKUNCI) | *ayna* (3:112:4, LOC, tanpa akar → fungsi) — **saksi 94 (DIKUNCI koordinator 2026-12-01)**; tidak ada preseden *ayna* sebelumnya. |
| D-3816 | Saksi ẓarf 95 (DIKUNCI) | *ānāʾa* (3:113:11, T, akar ʾ-n-y) — **saksi 95 (DIKUNCI koordinator 2026-12-01)**; akar ʾ-n-y TERVALIDASI via *annā* (2:223:6; preseden 3:37:20, 3:40:3 — INTG, bukan saksi ẓarf). |
| D-3817 | ḥ-b-l 3:112:8, 3:112:11 | Lokus *biḥablin/waḥablin* — TERVALIDASI (akar ḥ-b-l sejak dossier 3:101–105); **makna lema *ḥabl* belum diputus** (7 akar baru 3:101–105). |
| D-3818 | s-r-ʿ 3:114:10 | Lokus *wayusāriʿūna* (form III) — TERVALIDASI; Mishbah membahas *fī* vs *ilā* pada lokus ini (D-3831). |
| D-3819 | q-t-l dua lema | *qātala* form III (3:111:6) vs *qatala* form I (3:112:27) — satu akar, dua lema. |
| D-3820 | *laysū* 3:113:1 | Lokus *laysū* (l-y-s) — kata kerja saudara *kāna*; perfect 3mpl. |

### §7.3 — Tafsir (D-3821–D-3842 = 22 butir)

| D | Butir | Keterangan |
|---|---|---|
| D-3821 | Hamka 3:111: Perang Salib / Israel / zending | Hamka: serangan lawan berupa Perang Salib, penjajahan negeri Islam, negara Israel di tengah tanah Arab abad ke-20, penyebaran zending dan missi Kristen di Indonesia — klaim sejarah era penulisan, belum diputus. |
| D-3822 | Hamka 3:111: "gigitan nyamuk" | Hamka: gangguan ahlul-kitab "laksana gigitan nyamuk saja" selama dakwah tegak — perumpamaan, belum diputus. |
| D-3823 | Hamka 3:112: perjanjian Madinah + komplotan bunuh Nabi | Hamka: perjanjian mempertahankan Madinah diputuskan dengan beberapa pengkhianatan; komplotan Yahudi hendak membunuh Nabi Muhammad s.a.w. — klaim sejarah, belum diputus; bukan asbab (tidak ada kata "sebab turun"). |
| D-3824 | Hamka 3:112: filsafat sejarah / Sunnatullah | Hamka: hukum filsafat sejarah kenaikan-keruntuhan berlaku juga di ruang dan waktu lain; kalau ummat Islam memutuskan tali kemanusiaan, hukum Tuhan berlaku atas mereka (Sunnatullah) — klaim teologis-sejarah, belum diputus. |
| D-3825 | Hamka segmen 112: blok cetak 113–117 | Segmen 112 memuat blok teks ayat 113–117 cetakan + derau OCR 1.752 kar — artefak sumber, bukan isi komentar. |
| D-3826 | Hamka 3:113: Mazmur 119 / 118 / 146 | Hamka mengutip Mazmur fasal 119 (ayat 1–6), fasal 118 ayat 27–29, fasal 146 ayat 1–5 sebagai doa/munajat Daud yang dibaca tengah malam — kutipan kitab suci lain, belum diputus. |
| D-3827 | Hamka 3:114: Marwan + Raja Naubah | Hamka via *al-Iqdul Farid*: Marwan bin Muhammad melarikan diri ke Naubah; raja Kristen tua menasihatinya tentang kesederhanaan raja sebagai khadam rakyat — riwayat tarikh, Hamka sendiri menandaskan "terlepas dari penilaian kita terhadap riwayat ini, dari segi shahih atau lemahnya" — belum diputus. |
| D-3828 | Hamka 3:114: dua pendapat sasaran ayat | Hamka: pendapat pertama sasaran ayat = Yahudi/Nasrani yang masuk Islam; pendapat kedua = Yahudi/Nasrani yang ikhlas dalam agamanya sendiri — perbedaan tafsir, belum diputus. |
| D-3829 | Hamka 3:115: "apa kelebihan kita lagi?" | Hamka: keberatan "kalau begini apa kelebihan kita lagi?" dijawab: agama telah menjadi mempertahankan golongan; yang benar ialah yakin dan beramal — klaim teologis, belum diputus. |
| D-3830 | Mishbah 3:111–113 KOSONG | **Tidak ada uraian Mishbah untuk 3:111, 3:112, 3:113** di `mishbah2.txt` maupun `mishbah2_pdftotext.txt` (0 kata kunci isi ketiga ayat di blok AYAT 110; celah derau hanya ±144 kar). Uraian kosong TIDAK diisi dari tafsir lain. Penyebab kekosongan (cetakan vs ekstrak) belum dapat diputus — eskalasi ke koordinator. |
| D-3831 | Mishbah 3:114 hanya frasa *yusāriʿūna* | Satu-satunya isi Mishbah untuk 3:114 adalah pembahasan frasa *yusāriʿūna fī l-khayrāt* (ekor blok AYAT 110, 2.048 kar) — *fī* (di dalam) vs *ilā* (menuju ke); bukan uraian ayat penuh. Sudah dicatat di dossier 3:106–110 sebagai D-3770/D-3784; di sini dipastikan statusnya. |
| D-3832 | Mishbah 3:115: qiraat *tafʿalū* vs *yafʿalū* | Mishbah via Ibn 'Asyur: mayoritas membaca *wa-mā tafʿalū* ("apa saja yang kamu kerjakan" — ayat untuk kaum Muslimin); Hamzah, al-Kisa'i, dan Hafsh membaca *wa-mā yafʿalū* ("apa saja yang mereka kerjakan" — ayat tentang Ahl al-Kitab yang lurus). Qiraat selain Hafs DRAF; implikasi sasaran ayat belum diputus. |
| D-3833 | Mishbah blok AYAT 110 berakhir di tengah kalimat | Komentar 3:110 terpotong di "Dalam kata *ummah* terselip makna-makna yang dalam. Ia mengandung…" — kelanjutannya tidak terbaca di `mishbah2.txt` maupun pdftotext; kemungkinan halaman cetak hilang/rusak di sumber ekstrak. |
| D-3834 | Tahlili 3:112: jizyah = *ḥabl min Allāh* | Tahlili: *ḥabl min Allāh* = tunduk dan patuh kepada hukum Allah dengan membayar jizyah; *ḥabl min al-nās* = keamanan dari kaum Muslimin — tafsir, belum diputus. |
| D-3835 | Tahlili 3:113: Abdullah bin Salam dkk. | Tahlili: Abdullah bin Salam, Tha'labah bin Sa'id, Usaid bin 'Ubaid dan kawan-kawannya — Yahudi yang memeluk Islam, membaca Qur'an semalam suntuk — klaim biografis, belum diputus. |
| D-3836 | Tahlili 3:112 + 3:115: "terusir dari Madinah" + provokasi | Tahlili 3:112: Yahudi "terusir dari Madinah"; tahlili 3:115: Yahudi fasik memprovokasi teman-temannya yang sudah beriman bahwa mereka akan rugi — klaim sejarah, belum diputus; bukan asbab. |
| D-3837 | Jalalayn 3:113: Abdullah bin Salam | Jalalayn: golongan yang lurus seperti Abdullah bin Salam r.a. dan sahabat-sahabatnya — klaim biografis, belum diputus. |
| D-3838 | Jalalayn 3:115: dua versi qiraat | Jalalayn: *yafʿalū* (dengan *ya*, umat yang lurus) atau *tafʿalū* (dengan *ta*, wahai umat) — qiraat DRAF. |
| D-3839 | Mokhtasar 3:113: golongan sebelum kenabian | Mokhtasar: golongan istiqamah itu ada sebelum kenabian Muhammad; sisa-sisa mereka yang menjumpai masa kenabian menyatakan masuk Islam — klaim sejarah, belum diputus. |
| D-3840 | Wajiz 3:112: "mengubah isi kitab suci" | Wajiz: mereka "mengubah isi kitab suci mereka" sebagai sebab murka — klaim, belum diputus. |
| D-3841 | Tahlili eq vs sq: artefak saja | Equran vs surahquran 3:111–115 hanya artefak (penomoran "(1)(2)(3)", gaya kurung/kutip, transliterasi *ḥabl/Ṡa‘labah/Al-Qur’an*); **0 matn Arab hilang** (Arab 0 di kedua versi) — pola equran-menghilangkan-matn-Arab TIDAK muncul rentang ini. |
| D-3842 | F-334: 0 8-gram bersama | Wajiz vs Mishbah: 0 8-gram bersama di kelima ayat (3:111–114 vs blok AYAT 110; 3:115 vs blok AYAT 115). Status F-334 TIDAK berubah; tidak ada temuan baru untuk dieskalasi. |

### §7.4 — Validasi (D-3843–D-3852 = 10 butir)

| D | Butir | Keterangan |
|---|---|---|
| D-3843 | d-b-r divalidasi, lab 513 | Akar d-b-r (3:111:8) divalidasi; total akar lab 512 → **513** (503 TERVALIDASI, 10 DRAF). |
| D-3844 | Dua saksi ẓarf DIKUNCI | Saksi 94 (*ayna* 3:112:4, LOC) dan saksi 95 (*ānāʾa* 3:113:11, T) — **DIKUNCI koordinator 2026-12-01**; saksi bebas berikutnya **96**. |
| D-3845 | Bimas gagal ke-23, lubang 100 ayat | Lubang Kemenag 2019 kini 100 ayat (3:16–115). |
| D-3846 | E8 tetap TERBUKA s.d. 3:115 | "malaikat" ci = 1 (tahlili 3:114, rukun iman), "Jibril" ci = 0 — bukan penutup ujaran 3:47. |
| D-3847 | D-1472 149/149 | D-1472 kini **149/149 strong** dengan normalizer yang diperluas; selisih hanya artefak tepi. |
| D-3848 | D-1503 tidak berubah, 95 frasa unik | D-1503 tetap 98/773 (strip-۞) / 97/772 (keep-۞); kelima ayat grup ukuran 1; frasa unik 95 (2-kata 40 + 3-kata 55). |
| D-3849 | Rubʿ 26 baru | Rubʿ 26 dibuka 3:113 (halaman 64, rukuk 53, juz 4 berlanjut). |
| D-3850 | Mishbah KOSONG 3:111–113 | Mishbah 2/5: 3:111–113 KOSONG, 3:114 hanya frasa *yusāriʿūna*, 3:115 penuh. Penyebab kekosongan belum dapat diputus — eskalasi ke koordinator. |
| D-3851 | Ringkas = Wajiz verbatim 5/5 | Ringkas (qurano 523/783/537/405/352, total 2.600) = Wajiz verbatim 5/5 (surahquran 522/782/535/403/352, total 2.594) — hanya artefak spasi sebelum koma. |
| D-3852 | Tahlili eq vs sq tanpa kehilangan Arab | Tahlili equran (total 4.275 kar) vs surahquran (total 4.283 kar) hanya artefak; 0 matn Arab hilang. |

## §8 — Paralelisme

### §8.1 — Frasa unik per ayat (word-pure 1/1, QAC-token)

| Ayat | Frasa unik 2-kata | Frasa unik 3-kata | Total |
|---|---|---|---|
| 3:111 | 8 | 8 | 16 |
| 3:112 | 14 | 22 | 36 |
| 3:113 | 9 | 11 | 20 |
| 3:114 | 4 | 8 | 12 |
| 3:115 | 5 | 6 | 11 |
| **Total** | **40** | **55** | **95** |

Perincian frasa unik (transliterasi mengikuti `paralel-3-111-115.txt`): **3:111 (16 = 2-kata 8 + 3-kata 8):** 2-kata: *lan yaḍurrūkum*, *yaḍurrūkum illā*, *illā adhan*, *adhan wa-in*, *wa-in yuqātilūkum*, *yuqātilūkum yuwallūkumu*, *yuwallūkumu l-adbāra*, *l-adbāra thumma*; 3-kata: *lan yaḍurrūkum illā*, *yaḍurrūkum illā adhan*, *illā adhan wa-in*, *adhan wa-in yuqātilūkum*, *wa-in yuqātilūkum yuwallūkumu*, *yuqātilūkum yuwallūkumu l-adbāra*, *yuwallūkumu l-adbāra thumma*, *l-adbāra thumma lā*. **3:112 (36 = 2-kata 14 + 3-kata 22):** 2-kata: *ḍuribat ʿalayhimu*, *l-dhilatu ayna*, *mā thuqifū*, *thuqifū illā*, *illā biḥablin*, *biḥablin mina*, *l-lahi waḥablin*, *waḥablin mina*, *l-nāsi wabāū*, *l-lahi waḍuribat*, *ʿalayhimu l-maskanatu*, *l-maskanatu dhālika*, *wayaqtulūna l-anbiyāa*, *ḥaqqin dhālika*; 3-kata: *ḍuribat ʿalayhimu l-dhilatu*, *ʿalayhimu l-dhilatu ayna*, *l-dhilatu ayna mā*, *ayna mā thuqifū*, *mā thuqifū illā*, *thuqifū illā biḥablin*, *illā biḥablin mina*, *biḥablin mina l-lahi*, *mina l-lahi waḥablin*, *l-lahi waḥablin mina*, *waḥablin mina l-nāsi*, *mina l-nāsi wabāū*, *l-nāsi wabāū bighaḍabin*, *mina l-lahi waḍuribat*, *l-lahi waḍuribat ʿalayhimu*, *waḍuribat ʿalayhimu l-maskanatu*, *ʿalayhimu l-maskanatu dhālika*, *l-maskanatu dhālika bi-annahum*, *l-lahi wayaqtulūna l-anbiyāa*, *wayaqtulūna l-anbiyāa bighayri*, *bighayri ḥaqqin dhālika*, *ḥaqqin dhālika bimā*. **3:113 (20 = 2-kata 9 + 3-kata 11):** 2-kata: *laysū sawāan*, *sawāan min*, *l-kitābi ummatun*, *ummatun qāimatun*, *qāimatun yatlūna*, *yatlūna āyāti*, *l-lahi ānāa*, *al-layli wahum*, *wahum yasjudūna*; 3-kata: *laysū sawāan min*, *sawāan min ahli*, *ahli l-kitābi ummatun*, *l-kitābi ummatun qāimatun*, *ummatun qāimatun yatlūna*, *qāimatun yatlūna āyāti*, *yatlūna āyāti l-lahi*, *āyāti l-lahi ānāa*, *l-lahi ānāa al-layli*, *ānāa al-layli wahum*, *al-layli wahum yasjudūna*. **3:114 (12 = 2-kata 4 + 3-kata 8):** 2-kata: *l-ākhiri wayamurūna*, *l-munkari wayusāriʿūna*, *wayusāriʿūna fī*, *wa-ulāika mina*; 3-kata: *wal-yawmi l-ākhiri wayamurūna*, *l-ākhiri wayamurūna bil-maʿrūfi*, *ʿani l-munkari wayusāriʿūna*, *l-munkari wayusāriʿūna fī*, *wayusāriʿūna fī l-khayrāti*, *fī l-khayrāti wa-ulāika*, *l-khayrāti wa-ulāika mina*, *wa-ulāika mina l-ṣāliḥīna*. **3:115 (11 = 2-kata 5 + 3-kata 6):** 2-kata: *wamā yafʿalū*, *yafʿalū min*, *khayrin falan*, *falan yuk'farūhu*, *yuk'farūhu wal-lahu*; 3-kata: *wamā yafʿalū min*, *yafʿalū min khayrin*, *min khayrin falan*, *khayrin falan yuk'farūhu*, *falan yuk'farūhu wal-lahu*, *yuk'farūhu wal-lahu ʿalīmun*.

Catatan: frasa 4-kata unik juga tercatat di `paralel-3-111-115.txt` tetapi tidak dihitung dalam total 95 di atas, yang hanya mencakup frasa 2- dan 3-kata.

### §8.2 — Tautan paralel utama

- **3:112 ≡ 2:61** — rangkaian panjang bersama: *ḍuribat ʿalayhimu dh-dhillatu … bi-annahum kānū yakfurūna bi-āyāti l-lahi wa-yaqtulūna l-anbiyāʾa bighayri ḥaqqin dhālika bimā ʿaṣaw wa-kānū yaʿtadūn* (tautan 2-kata: *waḍuribat ʿalayhimu*, *ʿalayhimu l-dhilatu*, *wabāū bighaḍabin*, *bighaḍabin mina*, *bi-annahum kānū*, *kānū yakfurūna*, *yakfurūna biāyāti*, *l-lahi wayaqtulūna*, *biāyāti l-lahi wayaqtulūna*, *l-anbiyāa bighayri*, *dhālika bimā ʿaṣaw*, *ʿaṣaw wakānū*, *wakānū yaʿtadūna*, *dhālika bimā* 6/6).
- **3:114 ≡ 3:104 dan 9:71** — *wayamurūna bil-maʿrūfi wayanhawna ʿani l-munkari* (3/3); *ʿani l-munkari* (8/8, termasuk 3:104, 3:110, 3:114).
- **3:114 ≡ 9:44, 9:45, 58:22** — *yuʾminūna bil-lahi wal-yawmi l-ākhiri* (4/4); *yuʾminūna bil-lahi* (9/9); *bil-lahi wal-yawmi l-ākhiri* (19/19).
- **3:115 ≡ 9:44** — *wal-lahu ʿalīmun bil-mutaqīna* (2/2); *ʿalīmun bil-mutaqīna* (2/2); *wal-lahu ʿalīmun* (24/24).
- **3:111 ≡ 59:12** — *thumma lā yunṣarūna* (2/2); *lā yunṣarūna* (4/4, termasuk 28:41, 41:16, 59:12).
- **3:113 ≡ 39:9** — *ānāa al-layli* (2/2).
- **3:114 ≡ 21:90, 23:56, 23:61** — *fī l-khayrāti* (4/4); 3:114 ≡ 9:88 — *l-khayrāti wa-ulāika* (2/2).
- **3:112 ≡ 3:21, 3:181, 4:155** — *l-anbiyāa bighayri ḥaqqin* (3/3); *bighayri ḥaqqin* (5/5, termasuk 22:40).
- **3:112 ≡ 2:61, 5:78** — *dhālika bimā ʿaṣaw wakānū yaʿtadūna* (3/3).
- **3:113 ≡ 2:105, 2:109, 3:69, 3:72, 3:199, 4:159, 33:26, 59:2, 59:11, 98:1, 98:6** — *min ahli l-kitābi* (12/12); *ahli l-kitābi* (19/19).
- **3:115 ≡ 2:105, 2:110, 2:197, 2:215, 2:272, 2:273, 3:30, 4:127, 28:24, 73:20** — *min khayrin* (13/11 ayat).
- **D-1503 tidak berubah:** 98/773 (strip-۞) / 97/772 (keep-۞); kelima ayat grup ukuran 1 (tidak ada ayat kembar baru).

## §9 — Kumulatif

### §9.1 — Tabel kumulatif

| Ukuran | Nilai |
|---|---|
| Token Surah 3 s.d. 3:115 | **1.950** |
| Token Juz 4 s.d. 3:115 | **373** |
| Token total lab s.d. 3:115 | **8.066 + 29 (Fatihah)** |
| Akar lab | **513** (503 TERVALIDASI, 10 DRAF) |
| Akar baru rentang ini | **1** (d-b-r) |
| Lema baru rentang ini | — (lihat §4.6; d-b-r membawa 1 lema baru *dabr*) |
| Saksi ẓarf | **94, 95 (DIKUNCI)** |
| Halaman mushaf | 64 (berlanjut) |
| Rukuk | 53 (berlanjut) |
| Rubʿ | **26 (BARU, dibuka 3:113)** |
| Juz | 4 (berlanjut) |
| Bimas | gagal ke-23; lubang 100 ayat (3:16–115) |
| D-1472 | **149/149 strong** |
| D-1503 | 98/773 (strip-۞) / 97/772 (keep-۞) — tidak berubah |
| E8 | TERBUKA s.d. 3:115 |
| F-334 | temuan lab; 0 8-gram bersama rentang ini (D-3842) — status TIDAK berubah |
| Waqf kumulatif | 601 (Surah 3: 111) |
| DRAF rentang ini | D-3787–D-3852 (66 butir) |
| Nomor D berikutnya | **D-3853** |

### §9.2 — Putusan koordinator (10 butir — DIKUNCI koordinator 2026-12-01)

1. **Saksi ẓarf 94 = *ayna* (3:112:4, LOC, tanpa akar → fungsi) — DIKUNCI.** Label QAC LOC; Bayna tidak memberi `data-r` (sepakat dengan QAC). Tidak ada preseden *ayna* sebelumnya.
2. **Saksi ẓarf 95 = *ānāʾa* (3:113:11, T, akar ʾ-n-y) — DIKUNCI.** Label QAC T; Bayna `data-r='أني'` sepakat dengan QAC. Akar ʾ-n-y TERVALIDASI via *annā* (2:223:6).
3. **Akar d-b-r (3:111:8) — DIKUNCI sebagai akar baru lab**; total akar lab 512 → **513** (503 TERVALIDASI, 10 DRAF). Tanzil-wide: 44 lokus asli; 0 positif palsu. 0-hit pola eksak diverifikasi ulang koordinator.
4. **Mishbah 3:111–113 KOSONG; 3:114 hanya frasa *yusāriʿūna*; 3:115 penuh — DIKUNCI sebagai temuan.** Pertanyaan D-3770/D-3784 dari dossier 3:106–110 kini **TERJAWAB** (D-3830): blok AYAT 110 (`mishbah2.txt` raw 422486–429302) berisi hanya komentar 3:110 lalu — sesudah celah derau OCR ±144 kar berisi header "Kelompok V ayat 115" — langsung membahas frasa *yusāriʿūna fī l-khayrāt* (3:114:10). Antara AYAT 110 dan AYAT 115 (raw 429302) tidak ada penanda AYAT 111/112/113/114 (0 kemunculan — diverifikasi ulang koordinator dari berkas Mishbah langsung) dan tidak satu kata pun tentang 3:111–113. **Uraian kosong 3:111–113 TIDAK diisi dari tafsir lain.** Penyebab kekosongan (cetakan Mishbah sendiri vs halaman hilang pada ekstrak lab) **belum dapat diputus** dari berkas-berkas ini — **tindak lanjut: cek cetakan Mishbah langsung (daftar ILL/PTIQ)**, preseden yang sama dengan tindak lanjut Mishbah 3:93–94 KOSONG (dossier 3:91–95).
5. **E8 tetap TERBUKA s.d. 3:115 — DIKUNCI.** "malaikat" ci = 1 (tahlili 3:114, rukun iman), "Jibril" ci = 0; bukan penutup ujaran 3:47.
6. **Bimas gagal ke-23; lubang 100 ayat (3:16–115) — TERBUKA, eskalasi ke agen induk — DIKUNCI.** Kemenag 2019 tetap tidak tersedia; jangan isi dari R33.
7. **D-1472 kini 149/149 strong — DIKUNCI** (D-3847).
8. **Satu batas mushaf baru — DIKUNCI:** rubʿ 26 dibuka 3:113 (D-3849).
9. **D-1503 tidak berubah — DIKUNCI** (98/773 strip-۞ / 97/772 keep-۞); 95 frasa unik baru (D-3848).
10. **Nomor D berikutnya: D-3853 — DIKUNCI.**
