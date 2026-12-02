# Dossier Ali 'Imran — QS 3:126–130

**Rentang:** QS 3:126–130 (5 ayat). **Butir DRAF:** D-4006–D-4080 (75 butir, §7).
**Status dossier:** SELESAI, menunggu verifikasi koordinator 2026-12-01.
**Berkas kerja:** `analisis-teks-3-126-130.py` + `analisis-teks-3-126-130.json` / `-posisi.json` (teks), `fetch-3-126-130-qac.py` + `qac-3-126-130/` (66 halaman morfologi) + `parse-qac-3-126-130.py` / `.txt` + `morph-rows-3-126-130.json` (anotasi), `bayna-3-126-130.py` / `.json` / `.txt` (Bayna), `fetch-3-126-130.py` + `qc-3-126-130/` + `aqc-3-12{6..0}.json` + `aqc-id-3-12{6..0}.json` + `banding-3-126-130.py` / `.txt` (QC/AQC), `analisis-tafsir-3-126-130.py` / `.txt` + `hamka-3-126-130-segments.json` / `.txt` + `mishbah-3-126-130-segments.json` / `.txt` + `surahquran-3-126-130-parsed.json` (tafsir), `verifikasi-akar-baru-3-126-130.py` / `.txt` + `qac-verif-akar-3-126-130/` (akar baru), `paralel-3-126-130.py` / `.txt`.

## Ringkasan eksekutif

- **Rentang: 3:126–130, 5 ayat.** Token: **66** (3:126 = 17; 3:127 = 9; 3:128 = 12; 3:129 = 16; 3:130 = 12). QAC = Quran.com API v4 (kata saja) = Bayna.co (tombol mentah sesudah gabung *yā-ayyuhā*, tanpa gabung lain) = Tanzil = 66, selisih 0. **Kumulatif Surah 3 s.d. 3:130 = 2.196 token; Juz 4 s.d. 3:130 = 619 token; total lab 8.312 token + 29 kata Fatihah**. Token spasi mentah 70 − 4 tanda mandiri = 66. 3:126 ayat terpanjang rentang ini (17 token, 144 kar); 3:127 ayat terpendek rentang ini (9 token, 90 kar). Tanda mandiri rentang ini 4 (ۗ×1, ۚ×2, ۖ×1); 3:127 dan 3:128 tanpa tanda waqf mandiri.
- **Teks Arab 5/5 byte-identik Tanzil** (SHA-256 per ayat dihitung programatis dari berkas Tanzil). Syaddah 22, dagger 8, waslah 14, maddah 6, U+06DF 6, U+0654 0, tatweel 0, U+06E2 0, U+06E6 1, U+06E5 0, U+06E7 0, U+06ED 0, U+06D5 0. **Tidak ada codepoint baru vs Surah 2.** **Kumulatif Surah 3: U+06E2 tetap 23; U+06E6 NAIK 19 → 20 (3:126 kata #9 *bihī*); U+0654 tetap 24; U+06E5 tetap 17; U+06E7 tetap 6; U+06ED tetap 1.** Quran.com `text_uthmani` strict **2/5** (3:126, 3:127), 5/5 setelah strip tatweel; seri Surah 3: 31/130. AlQuranCloud `quran-uthmani` 2/5 (3:126, 3:128). Bayna.co **200**; tombol mentah 17/9/12/16/13 → sesudah gabung *yā* + *ayyuhā* = 12 pada 3:130, QAC 5/5.
- **Akar baru: TIGA (ṭ-r-f, k-b-t, kh-y-b — ketiganya di 3:127). Total akar lab NAIK 528 → 531 (521 TERVALIDASI, 10 DRAF).** Rentang: 30 akar berkonten berbeda, 34 lema (4 akar berlema 2: q-l-b, sh-y-ʾ, gh-f-r, ḍ-ʿ-f); lokus DRAF 5 (ʾ-l-h ×5). Komposisi: **40 berkonten (35 T + 5 D) + 26 fungsi + 0 nama diri = 66**. Verifikasi keberadaan: **27/30 akar HIT** pola eksak `| akar |` atas 604 berkas `.md` di `hidden_files`; 3 akar 0-hit diverifikasi jalur 2/3 (pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat §4.7).
- **Ẓarf: TIDAK ADA nomor baru.** Satu-satunya lokus ẓarf kandidat, *ʿindi* 3:126:14, berlabel QAC **N** (genitive noun, akar ʿ-n-d TERVALIDASI) — **BUKAN saksi** (preseden *ʿindi* 3:7:40 dan 3:37:26, keduanya N bukan saksi). Tidak ada lokus *idh*/*wa-idh* pada rentang ini, sehingga aturan maju D-1509/B5 (opsi b) tidak terpicu. Saksi bebas berikutnya **tetap 98**.
- **Batas mushaf baru: SATU — rukuk 55 dibuka 3:130.** Halaman 66 berlanjut (3:126–130); rubʿ 26, juz 4, hizb 7 berlanjut (QC + AQC sepakat). Waqf kumulatif Tanzil s.d. 3:130 = 618 (ۖ199/ۗ163/ۚ217/ۙ6/ۘ4/ۛ4/۞25; delta ۖ+1, ۗ+1, ۚ+2, ۞+0).
- **Lubang Bimas berlanjut (kedua puluh enam kalinya):** API 403 (34 byte), shell Angular 4.999 byte (ukuran sama persis dengan lubang ke-13 s.d. ke-25). Terjemahan 2019, latin, catatan kaki, waqf 3:126–130 TIDAK TERSEDIA (kosong, bukan DRAF-dari-payload). Catatan kaki terakhir terverifikasi tetap no. 86 (3:13). Lubang kini 115 ayat (3:16–130).
- **Tafsir 5/5 HADIR — Mishbah 126–130 tidak SEIMBANG penuh.** Hamka 5/5 (total segmen 12.718 kar; komentar proper ≈ 10.154 kar — minus header 102 kar + ekor kutipan 608 kar + blok kutipan ayat 130–136 di segmen 129 sebesar 1.854 kar; segmen 129 memuat derau OCR berat dan penanda halaman 922 hanya sebagai derau), **Mishbah 5/5 hadir** — 126 memakai blok gabung AYAT 123–126 (norm 1.032 kar, dari dossier 3:121–125), 127 punya blok AYAT sendiri (norm 3.243 kar), **128–129 berbagi blok gabung AYAT 128-129** (norm 3.764 kar), **130 berbagi blok gabung AYAT 130-131** (norm 11.515 kar, bersama 131; KELOMPOK VII dibuka di sini), tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5. **Pola equran menghilangkan matn Arab TIDAK muncul** (equran 0 kar Arab DAN surahquran 0 kar Arab — lihat §5.3). **Pola ringkas–Mishbah (F-334): 0 8-gram bersama** di kelima ayat. **Ringkas = Wajiz verbatim 5/5** (hanya artefak apostrof/kutip/spasi). **D-1472 kini 164/164 strong** (159+5).
- **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi** di 3:47–3:130 (TERBUKA) — "malaikat" (case-insensitive): Hamka 1 (3:126), Mishbah 4 (blok gabung 123–126), Mokhtasar 1 (3:126), Wajiz 1 (3:126); tahlili dan Jalalayn 0; "Jibril" (case-insensitive) = 0 di semua tafsir rentang ini. Semua hit menyangkut malaikat 3:124–126 (janji/bantuan malaikat), BUKAN tutup ujaran 3:47.
- **Asbab baru — TIGA klaim formal (TAHAN DRAF), dan DUA celah pola.** Delapan pola diterapkan (7 lama + "turunlah ayat" BARU — pola ke-8: **0 hit** rentang ini). Hit pola: "turunnya ayat" ×1 di Mishbah AYAT 128-129 ("Setelah turunnya ayat ini, Nabi tidak sekalipun mengutuk seseorang..." — kalimat akibat, BUKAN klaim formal; tetapi blok yang sama memuat klaim formal "Meluruskan sikap Nabi saw. itu ayat ini turun..."); "sebab turun" ×1 di Mishbah AYAT 130 ("Peristiwa ini dijadikan oleh sementara ulama sebagai sebab turunnya ayat" — peristiwa Uṣayrim). **Tiga klaim formal TAHAN DRAF:** (1) Mishbah 128-129 — kutuk Nabi atas pemuka Quraisy sesudah Hamzah dimutilasi → "ayat ini turun meluruskan sikap Nabi" (untuk 3:128); (2) Jalalayn 3:127 — "Ayat berikut ini turun ketika gigi depan Nabi saw. patah..." (untuk 3:128); (3) Mishbah 130 — Uṣayrim + al-Qaffal "Ayat ini turun mengingatkan mereka..." (untuk 3:130). **Dua frasa lolos dari 8 pola:** "ayat ini turun" (Mishbah 128-129, 130) dan "turun ketika" (Jalalayn 127) — diusulkan sebagai bahan pola ke-9/ke-10 untuk koordinator. Narasi implisit (tanpa frasa "turun"): Hamka 127 ("Tiba-tiba sesudah Rasulullah memohonkan laknat... datanglah ayat"), Mokhtasar 128, Wajiz 128. Klaim kronologi (bukan sabab): Hamka 130 + tahlili 130 — 3:130 "mula-mula/pertama diturunkan tentang haramnya riba".
- **Paralelisme: D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Tidak ada ayat-identik baru (kelima ayat grup ukuran 1). Tautan terkuat: 3:126 ≡ 8:10 (*wa-mā jaʿalahu l-lahu illā bush'rā* 2/2, dst.); 3:128 ≡ 3:154 (*mina l-amri shayon* 2/2); 3:129 ≡ 2:284/5:18/48:14 (*liman yashāu wayuʿadhibu* 4/4); 3:130 ≡ 2:189/3:200 (*wa-ittaqū l-laha laʿallakum tufliḥūna* 3/3). Frasa unik (1/1) rentang ini: **48** — 2-kata 20 + 3-kata 28 (3:126 = 11, 3:127 = 12, 3:128 = 13, 3:129 = 3, 3:130 = 9).
- **75 butir DRAF baru D-4006–D-4080** (§7 sekuensial).

## §1 — Metadata

| Butir | Isi |
|---|---|
| Rentang | QS 3:126–130 (5 ayat) |
| Juz | Juz 4 (dibuka 3:93; s.d. 3:130 = 619 token) |
| Token | 66 (17/9/12/16/12) |
| Kumulatif Surah 3 | 2.196 (2.130 s.d. 3:125 + 66) |
| Kumulatif Juz 4 | 619 (553 s.d. 3:125 + 66) |
| Total lab | 8.312 token + 29 kata Fatihah (8.246 + 66) |
| Akar lab | **531 (521 TERVALIDASI, 10 DRAF)** — NAIK dari 528 (3 akar baru) |
| Akar rentang | 30 berbeda, 34 lema (4 akar berlema 2) |
| Lokus DRAF | 5 (ʾ-l-h ×5) |
| Nama diri | 0 |
| Saksi ẓarf baru | **0 nomor baru — *ʿindi* 3:126:14 (N) bukan saksi; tanpa *idh*/*wa-idh*; saksi bebas berikutnya tetap 98** |
| Halaman mushaf | 66 (berlanjut; dibuka 3:122) |
| Rukuk | **55 (BARU, dibuka 3:130)** |
| Rubʿ / hizb | 26 (berlanjut; dibuka 3:113; hizb 7) |
| Catatan kaki terakhir terverifikasi | no. 86 (3:13) |
| Bimas | GAGAL ke-26 (403 + shell Angular 4.999 byte) — 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Tafsir | Hamka 5/5, **Mishbah 5/5 hadir (126 blok gabung 123–126; 127 blok sendiri; 128–129 blok gabung; 130 blok gabung 130–131)**, tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5 |
| F-334 | 0 8-gram bersama di kelima ayat; ringkas = Wajiz verbatim 5/5 |
| D-1472 | **164/164 strong** (159+5) |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah); tidak ada ayat-identik baru |
| Nomor D berikutnya | D-4081 |

## §2 — Standar edisi

Sama seperti dossier 3:121–125 dan seluruh seri Ali 'Imran (standar-korpus.md): teks Arab dari berkas Tanzil Uthmani v1.1 yang diunduh (SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — terverifikasi cocok sesi ini); morfologi QAC Leeds `wordmorphology.jsp` disilang Quran.com API v4 dan Bayna.co; terjemahan Kemenag 2019 dari bacaan langsung Bimas (GAGAL — lubang ke-26, lihat §3.4); Inggris Saheeh International (Quran.com resource 20); transliterasi SKB 1987; tafsir Hamka/Quraish Shihab/Kemenag diringkas kata-kata sendiri; **uraian kosong TIDAK BOLEH diisi dari tafsir lain**; qiraat selain Hafs seluruhnya DRAF; rasm Utsmani lapis utama, imla'i belum diputuskan; klasifikasi ẓarf per lokus dari halaman morfologi QAC; definisi token = token QAC; tanda waqf mandiri bukan token (D-62); **semua nomor lokus memakai penomoran kata QAC, BUKAN penomoran spasi-mentah**. Putusan validasi 2026-12-01 (standar-korpus.md §11) dipatuhi: A1 ʾ-l-h TAHAN DRAF (5 lokus pada rentang ini tetap DRAF, tidak diputus); A2 n-w-s TAHAN DRAF (tidak ada lokus n-w-s pada rentang ini); A11 cakupan ṣ-l-w (DRAF hanya lema *aṣ-ṣalāh* — tidak ada lokus ṣ-l-w pada rentang ini, tidak terpicu); B1 D-48 tetap KONFLIK; B2 tolak konsolidasi saksi ʿinda (diterapkan sebagai prinsip per-lokus — *ʿindi* 3:126:14 berlabel N, bukan saksi, mengikuti preseden 3:7:40 dan 3:37:26; lihat §4.5); B3 terima n-d-y untuk 2:171:12 (tidak ada lokus *nidāʾ* pada rentang ini); B4 *kullamā* TAHAN DRAF untuk 2:87:17/2:100:1 (tidak ada lokus *kullamā* pada rentang ini); B5 D-1509 TAHAN DRAF (tidak ada lokus *idh* pada rentang ini, aturan maju opsi b tidak terpicu — lihat §4.5); C semua asbab TAHAN DRAF sampai verifikasi primer (tiga klaim asbab baru pada rentang ini, lihat §5.8); F4 penilaian koordinator Juz 3 diterima, klausul f-ʾ-y MOOT (tidak ada lokus f-ʾ-y pada rentang ini); F5 F-334 DITERIMA sebagai temuan lab (ringkas = Wajiz verbatim 5/5 rentang ini — dengan 0 8-gram bersama, lihat §5.4); E8 ujaran malaikat 3:47 tetap TERBUKA. **Muqaddimah Juz 4 (10.644 kar) sudah tercatat di dossier 3:91–95** (standar-korpus.md §11, catatan koordinator — cetakan Al-Azhar memulai Juz 4 pada 3:92, mushaf standar pada 3:93) — **dirujuk ulang di sini (§5.1.2), jangan hitung ganda**. **Metode yang berlaku:** strong-normalizer D-1472 kupas "?", ’/', ".", '"', "!" di ujung (berulang, bersama spasi); pemeriksaan E8 case-insensitive ("malaikat" DAN "Malaikat"). **Makna lema-lemma dari 7 akar baru 3:101–105 (ʿ-ṣ-m, ḥ-b-l, ṣ-b-ḥ, sh-f-w, ḥ-f-r, n-q-dh, n-k-r) belum diputus** — tidak satu pun muncul pada rentang ini, tidak terpicu. **Perubahan metode yang berlaku mulai rentang ini (diputuskan koordinator 2026-12-01): set pola pencarian asbab diperluas dari 7 menjadi 8 frasa — tambah "turunlah ayat".** Kedelapan pola diterapkan pada rentang ini (§5.8); hit baru tetap diadjudikasi manual.

## §3 — Teks dan terjemahan

### §3.1 — Teks Arab (Tanzil, verbatim) dan hitungan token

Berkas Tanzil `hidden_files/tanzil/quran-uthmani-txt2.txt` terverifikasi SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (cocok) sebelum ekstraksi. Teks di bawah ini diekstrak programatis dari berkas itu, bukan disalin dari web.

**3:126** — وَمَا جَعَلَهُ ٱللَّهُ إِلَّا بُشْرَىٰ لَكُمْ وَلِتَطْمَئِنَّ قُلُوبُكُم بِهِۦ ۗ وَمَا ٱلنَّصْرُ إِلَّا مِنْ عِندِ ٱللَّهِ ٱلْعَزِيزِ ٱلْحَكِيمِ

**3:127** — لِيَقْطَعَ طَرَفًا مِّنَ ٱلَّذِينَ كَفَرُوٓا۟ أَوْ يَكْبِتَهُمْ فَيَنقَلِبُوا۟ خَآئِبِينَ

**3:128** — لَيْسَ لَكَ مِنَ ٱلْأَمْرِ شَىْءٌ أَوْ يَتُوبَ عَلَيْهِمْ أَوْ يُعَذِّبَهُمْ فَإِنَّهُمْ ظَٰلِمُونَ

**3:129** — وَلِلَّهِ مَا فِى ٱلسَّمَٰوَٰتِ وَمَا فِى ٱلْأَرْضِ ۚ يَغْفِرُ لِمَن يَشَآءُ وَيُعَذِّبُ مَن يَشَآءُ ۚ وَٱللَّهُ غَفُورٌ رَّحِيمٌ

**3:130** — يَٰٓأَيُّهَا ٱلَّذِينَ ءَامَنُوا۟ لَا تَأْكُلُوا۟ ٱلرِّبَوٰٓا۟ أَضْعَٰفًا مُّضَٰعَفَةً ۖ وَٱتَّقُوا۟ ٱللَّهَ لَعَلَّكُمْ تُفْلِحُونَ

| Ayat | Token | Karakter | Byte | SHA-256 |
|---|---|---|---|---|
| 3:126 | 17 | 144 | 271 | `844be88d6a3d05d5a6cb7ed6c80bbb4d1e92cc764714af2c2a292e56993f0840` |
| 3:127 | 9 | 90 | 172 | `ef74406b33a15b51fb0e4c1692066ec7a2651a1c9318f89d0f9cf992c3a08c5a` |
| 3:128 | 12 | 99 | 187 | `52905ff77da1e7e7ed8e36b186261bf530f0b3629bbb0aca951dde212224f992` |
| 3:129 | 16 | 131 | 245 | `76093b840dd05ff681a50cea8040b7655f2bb5afa4ce3947a8ef34472b3a443f` |
| 3:130 | 12 | 132 | 252 | `765809f044af248f5c56674923c53a9299ddfdb3b08b00afb2d5df6d0e5a04e4` |

**Total rentang: 66 token** (17 + 9 + 12 + 16 + 12). **Kumulatif Surah 3 s.d. 3:130 = 2.196 token** (2.130 s.d. 3:125 + 66). **Kumulatif Juz 4 s.d. 3:130 = 619 token** (553 s.d. 3:125 + 66). **Total lab = 8.312 token + 29 kata Fatihah** (8.246 + 66). 3:126 ayat terpanjang rentang ini (17 token, 144 kar); 3:127 ayat terpendek rentang ini (9 token, 90 kar). Tanda mandiri rentang ini: 3:126 ۗ×1 (sesudah kata QAC #9), 3:127 — (tidak ada), 3:128 — (tidak ada), 3:129 ۚ×2 (sesudah kata QAC #7 dan #13), 3:130 ۖ×1 (sesudah kata QAC #8) — total 4 tanda mandiri.

| Ayat | QAC | Token spasi mentah Tanzil | Tanda mandiri (bukan token) | Selisih QAC vs naif |
|---|---|---|---|---|
| 3:126 | 17 | 18 | 1 (ۗ×1) | 0 |
| 3:127 | 9 | 9 | 0 | 0 |
| 3:128 | 12 | 12 | 0 | 0 |
| 3:129 | 16 | 18 | 2 (ۚ×2) | 0 |
| 3:130 | 12 | 13 | 1 (ۖ×1) | 0 |
| **Total** | **66** | **70** | **4** | **0** |

Selisih token spasi mentah (70) vs QAC (66) = 4, sepenuhnya dijelaskan 4 tanda mandiri. QAC = kata berjenis `word` pada array `words` Quran.com API v4 (17/9/12/16/12 — kata berjenis `end` di akhir tiap ayat dikeluarkan, konvensi yang sama seperti rentang sebelumnya); Bayna.co (tombol mentah sesudah gabung *yā* + *ayyuhā* 17/9/12/16/12 = QAC 5/5 — lihat §3.8; hanya 3:130 yang perlu digabung). Hitung naif atas seluruh Surah 3 s.d. 3:130: 2.328 token spasi − 128 tanda mandiri − 4 kata basmalah 3:1 (D-2086) = **2.196** — cocok dengan kumulatif (dihitung ulang sesi ini dari berkas Tanzil).

### §3.2 — Syaddah, tatweel, dan codepoint khusus (Tanzil)

**Syaddah 22; dagger-alif 8; waslah 14; maddah 6; sukun bundar U+06DF 6; hamzah-di-atas U+0654 0; tatweel 0; U+06E2 0; U+06E6 1; U+06E5 0; U+06E7 0; U+06ED 0; tanwin fathatan 3, dammatan 3, kasratan 0; sukun U+0652 28.** Per ayat (nomor kata = penomoran QAC — diverifikasi programatis dari berkas Tanzil, `analisis-teks-3-126-130-posisi.json`):

- **3:126** — syaddah 6 (kata QAC #3, #4, #7, #11, #12, #15), dagger 1 (kata #5 `bush'rā`), waslah 5 (kata #3, #11, #15, #16, #17), maddah 0, sukun 7 (kata #5, #6, #7, #11, #13, #16, #17), **U+06E6 1 (kata #9 `bihī`)**.
- **3:127** — syaddah 2 (kata #3, #4), waslah 1 (kata #4), maddah 2 (kata #5, #9), sukun 4 (kata #1, #6, #7 ×2), **U+06DF 2 (kata #5 `kafarū`, #8 `fayanqalibū`)**, fathatan 1 (kata #2).
- **3:128** — syaddah 2 (kata #10, #11), dagger 1 (kata #12 `ẓālimūna`), waslah 1 (kata #4), sukun 10 (kata #1, #4 ×2, #5, #6, #8 ×2, #9, #10, #11), dammatan 1 (kata #5).
- **3:129** — syaddah 5 (kata #1, #4, #11, #14, #16), dagger 2 (kata #4 `l-samāwāti` ×2), waslah 3 (kata #4, #7, #14), maddah 2 (kata #10, #13), sukun 3 (kata #7 ×2, #8), dammatan 2 (kata #15, #16).
- **3:130** — syaddah 7 (kata #1, #2, #6, #8, #9, #10, #11), dagger 4 (kata #1 `yāayyuhā`, #6 `l-riba`, #7 `aḍʿāfan`, #8 `muḍāʿafatan`), waslah 4 (kata #2, #6, #9, #10), maddah 2 (kata #1, #6), sukun 4 (kata #5, #7, #11, #12), **U+06DF 4 (kata #3 `āmanū`, #5 `takulū`, #6 `l-riba`, #9 `wa-ittaqū`)**, fathatan 2 (kata #7, #8).

**Tidak ada codepoint baru vs Surah 2** (himpunan codepoint rentang ini ⊆ himpunan Surah 2 — diverifikasi programatis atas seluruh 6.236 baris Tanzil). U+06D5 di teks Tanzil rentang ini = 0; **U+06D5 = 0 di seluruh berkas Tanzil** (dihitung ulang sesi ini). **Kumulatif Surah 3 s.d. 3:130: U+06E2 tetap 23; U+06E6 NAIK 19 → 20 (3:126 kata #9 `bihī`); U+0654 tetap 24; U+06E5 tetap 17; U+06E7 tetap 6; U+06ED tetap 1** (dari rentang sebelumnya; satu-satunya yang berubah adalah U+06E6). **Tatweel 0 di Tanzil rentang ini** (bandingkan §3.8: Quran.com menambah tatweel di atasnya).

### §3.3 — Transliterasi Latin Bimas — TIDAK TERSEDIA

Medan `latin` API Bimas untuk 3:126–130 **tidak dapat diperoleh sesi ini**: live re-fetch GAGAL (D-4015) dan tidak ada payload tersimpan untuk ayat-ayat ini. **Tidak ada latin yang dikutip di berkas ini.** Jangan isi dari Quran.com atau dari ingatan. Perlu pembacaan langsung ulang (live browser) seperti D-2106.

### §3.4 — Terjemahan Kemenag Edisi Penyempurnaan 2019 — TIDAK TERSEDIA

Medan `translation` API Bimas untuk 3:126–130 **tidak dapat diperoleh sesi ini** (alasan yang sama, D-4015). **Tidak ada terjemahan 2019 yang dikutip di berkas ini — baik verbatim maupun parafrasa.** Perbandingan redaksi §3.7 di bawah ini hanya memuat R33 dan pra-2019; kolom 2019 dikosongkan dengan sengaja dan ditandai TIDAK TERSEDIA. Perlu pembacaan langsung ulang (live browser).

### §3.5 — Catatan kaki Bimas — TIDAK DIKETAHUI

Apakah ada catatan kaki Kemenag di 3:126–130 **tidak diketahui sesi ini** (Bimas tidak terbaca; tidak ada payload). **Jangan tulis "tidak ada catatan kaki"** — itu klaim yang belum terverifikasi. Nomor catatan kaki terakhir yang terverifikasi tetap **no. 86 (3:13)**.

### §3.6 — Terjemahan Inggris — Saheeh International (Quran.com API v4, resource 20)

#### QS 3:126

And Allāh made it not except as [a sign of] good tidings for you and to reassure your hearts thereby. And victory is not except from Allāh, the Exalted in Might, the Wise -

#### QS 3:127

That He might cut down a section of the disbelievers or suppress them so that they turn back disappointed.

#### QS 3:128

Not for you, [O Muḥammad, but for Allāh], is the decision whether He should [cut them down] or forgive them or punish them, for indeed, they are wrongdoers.

#### QS 3:129

And to Allāh belongs whatever is in the heavens and whatever is on the earth. He forgives whom He wills and punishes whom He wills. And Allāh is Forgiving and Merciful.

#### QS 3:130

O you who have believed, do not consume usury, doubled and multiplied, but fear Allāh that you may be successful.

`<sup>` pada Saheeh: **0 di kelima ayat**. Petik ganda `"` Saheeh: **0 di kelima ayat**. U+00AD (soft hyphen) = 0 pada kelima Saheeh (diperiksa atas payload JSON mentah). Catatan: Saheeh 3:126 berakhir dengan tanda "-" (tanda hubung gantung — kalimat bersambung ke ayat berikut, sama seperti Saheeh 3:121 pada rentang lalu).

### §3.7 — Perbandingan redaksi: 2019 (TIDAK TERSEDIA) vs Quran.com resource 33 vs pra-2019

Resource 33 (R33) adalah redaksi ketiga, bukan saksi 2019. Teks R33 diambil verbatim dari payload API Quran.com v4; pra-2019 dari AlQuranCloud edisi `id.indonesian`. **Kolom 2019 dikosongkan dengan sengaja (TIDAK TERSEDIA — D-4015).**

- **3:126** — 2019: TIDAK TERSEDIA. / R33: 'Dan Allah tidak menjadikannya (pemberian bala-bantuan itu) melainkan sebagai kabar gembira bagi (kemenangan)mu, dan agar hatimu tenang karenanya. Dan tidak ada kemenangan itu, selain dari Allah Yang Mahaperkasa, Mahabijaksana.' / pra-2019: 'Dan Allah tidak menjadikan pemberian bala bantuan itu melainkan sebagai khabar gembira bagi (kemenangan)mu, dan agar tenteram hatimu karenanya. Dan kemenanganmu itu hanyalah dari Allah Yang Maha Perkasa lagi Maha Bijaksana.'
- **3:127** — 2019: TIDAK TERSEDIA. / R33: '(Allah menolong kamu dalam perang Badar dan memberi bantuan) adalah untuk membinasakan segolongan orang kafir,<sup foot_note=135093>1</sup> atau untuk menjadikan mereka hina, sehingga mereka kembali tanpa memperoleh apa pun.' / pra-2019: '(Allah menolong kamu dalam perang Badar dan memberi bala bantuan itu) untuk membinasakan segolongan orang-orang yang kafir, atau untuk menjadikan mereka hina, lalu mereka kembali dengan tiada memperoleh apa-apa.'
- **3:128** — 2019: TIDAK TERSEDIA. / R33: 'Itu bukan menjadi urusanmu (Muhammad)<sup foot_note=135094>1</sup> apakah Allah menerima tobat mereka, atau mengazabnya, karena sesungguhnya mereka orang-orang zalim.' / pra-2019: 'Tak ada sedikitpun campur tanganmu dalam urusan mereka itu atau Allah menerima taubat mereka, atau mengazab mereka karena sesungguhnya mereka itu orang-orang yang zalim.'
- **3:129** — 2019: TIDAK TERSEDIA. / R33: 'Dan milik Allahlah apa yang ada di langit dan apa yang ada di bumi. Dia mengampuni siapa yang Dia kehendaki, dan mengazab siapa yang Dia kehendaki. Dan Allah Maha Pengampun, Maha Penyayang.' / pra-2019: 'Kepunyaan Allah apa yang ada di langit dan yang ada di bumi. Dia memberi ampun kepada siapa yang Dia kehendaki; Dia menyiksa siapa yang Dia kehendaki, dan Allah Maha Pengampun lagi Maha Penyayang.'
- **3:130** — 2019: TIDAK TERSEDIA. / R33: 'Wahai orang-orang yang beriman! Janganlah kamu memakan riba dengan berlipat ganda <sup foot_note=135095>1</sup> dan bertakwalah kepada Allah agar kamu beruntung.' / pra-2019: 'Hai orang-orang yang beriman, janganlah kamu memakan riba dengan berlipat ganda] dan bertakwalah kamu kepada Allah supaya kamu mendapat keberuntungan.'

Penanda catatan kaki inline R33: **3:126 = 0, 3:127 = 1, 3:128 = 1, 3:129 = 0, 3:130 = 1**. Petik ganda `"` R33: **0 di kelima ayat**; pra-2019: **0 di kelima ayat**. U+00AD = 0 di semua teks R33 dan pra-2019 rentang ini (diperiksa dari JSON mentah — tidak perlu pembersihan). Catatan redaksi lain: pra-2019 3:126 memakai "khabar gembira" + "tenteram hatimu" (R33: "kabar gembira" + "hatimu tenang"); pra-2019 3:127 memakai "bala bantuan itu" + "lalu mereka kembali dengan tiada memperoleh apa-apa" (R33: kurung pembuka "(Allah menolong kamu dalam perang Badar dan memberi bantuan)" + "sehingga mereka kembali tanpa memperoleh apa pun"); pra-2019 3:128 memakai "Tak ada sedikitpun campur tanganmu" (R33: "Itu bukan menjadi urusanmu (Muhammad)"); pra-2019 3:129 memakai "Kepunyaan Allah" + "Dia memberi ampun" + "Dia menyiksa" (R33: "Dan milik Allahlah" + "Dia mengampuni" + "mengazab"); pra-2019 3:130 memakai "Hai orang-orang yang beriman" + "supaya kamu mendapat keberuntungan" (R33: "Wahai orang-orang yang beriman!" + "agar kamu beruntung") — dan pra-2019 3:130 memuat **kurung tutup "]" yang salah ketik** ("dengan berlipat ganda] dan bertakwalah", D-4017).

### §3.8 — Quran.com API v4 dan Bayna.co

#### (a) Quran.com `text_uthmani` (teks Arab)

| Ayat | Tanzil (kar) | QC (kar) | Sama strict? | Tatweel QC di atas Tanzil | Catatan |
|---|---|---|---|---|---|
| 3:126 | 144 | 144 | YA | — | identik |
| 3:127 | 90 | 90 | YA | — | identik |
| 3:128 | 99 | 100 | TIDAK | kata #12 | 1 tatweel tambahan; QC total 1 vs Tanzil 0 |
| 3:129 | 131 | 132 | TIDAK | kata #4 | 1 tatweel tambahan; QC total 1 vs Tanzil 0 |
| 3:130 | 132 | 135 | TIDAK | kata #1, #7, #8 | 3 tatweel tambahan; QC total 3 vs Tanzil 0 |
| **Total** | **596** | **601** | **2/5 strict; 5/5 sesudah strip tatweel** | **5** | QC total tatweel 5 vs Tanzil 0 |

Perbandingan ketat (`strip tatweel`): 3:126 = 0 tatweel; 3:127 = 0; 3:128 = 1 tatweel; 3:129 = 1 tatweel; 3:130 = 3 tatweel. Seri Surah 3 hingga 3:130: 31/130 (29/125 + 2/5). Seluruh perbedaan QC vs Tanzil rentang ini adalah tatweel; selain itu byte-identik (diperiksa dari JSON mentah, kata-per-kata). Waqf Quran.com = Tanzil 5/5. `words` array `word` counts = QAC 17/9/12/16/12.

**Analisis tatweel Quran.com vs Tanzil (per kata, dari JSON mentah — `text_uthmani` tingkat ayat vs Tanzil):**

- **3:126** — QC tatweel 0 vs Tanzil 0 (strict-identik).
- **3:127** — QC tatweel 0 vs Tanzil 0 (strict-identik).
- **3:128** — QC tatweel 1 vs Tanzil 0 (tambahan 1: kata #12 `ẓālimūna` QC `ظَـٰلِمُونَ` — tatweel 1×).
- **3:129** — QC tatweel 1 vs Tanzil 0 (tambahan 1: kata #4 `l-samāwāti` QC `ٱلسَّمَـٰوَٰتِ` — tatweel 1×).
- **3:130** — QC tatweel 3 vs Tanzil 0 (tambahan 3: kata #1 `yāayyuhā` QC `يَـٰٓأَيُّهَا` — tatweel 1×; kata #7 `aḍʿāfan` QC `أَضْعَـٰفًا` — tatweel 1×; kata #8 `muḍāʿafatan` QC `مُّضَـٰعَفَةً` — tatweel 1×).

**Pola:** semua 5 tatweel tambahan QC jatuh pada kata yang mengandung dagger-alif (U+0670) — konsisten dengan pola rentang-rentang sebelumnya (QC menyisipkan tatweel sebelum dagger-alif).

#### (b) AlQuranCloud `quran-uthmani` (teks Arab)

| Ayat | Sama strict? | Selisih vs Tanzil |
|---|---|---|
| 3:126 | YA | identik |
| 3:127 | TIDAK | **U+06ED ×1** (kata #2 `ṭarafan` — U+06ED setelah fathatan) |
| 3:128 | YA | identik |
| 3:129 | TIDAK | **U+06ED ×2** (kata #15 `ghafūrun` — U+06ED di akhir kata; kata #16 `raḥīmun` — U+06ED di akhir kata) |
| 3:130 | TIDAK | **U+06ED ×2** (kata #7 `aḍʿāfan` — U+06ED setelah fathatan; kata #8 `muḍāʿafatan` — U+06ED di akhir kata) |

**AlQuranCloud `quran-uthmani` 2/5** (3:126 dan 3:128 identik). Waqf AQC = Tanzil 5/5. **Pola AQC U+06ED muncul kembali** (lihat dossier 3:111–115, 3:116–120, dan 3:121–125 §3.8) — rentang ini 5 tambahan, semuanya U+06ED (tanpa U+06E2).

#### (c) Bayna.co — 200

Tombol mentah: 3:126 = 17, 3:127 = 9, 3:128 = 12, 3:129 = 16, 3:130 = 13. **Tombol mentah = QAC 5/5 sesudah gabung *yā* + *ayyuhā* pada 3:130** (Bayna memisah *yā* dan *ayyuhā* menjadi dua tombol; digabung menjadi 1 token QAC — lihat §4.6). Tidak ada senyawa lain yang perlu digabung. **1 `data-r` mismatch vs QAC** (3:126:7, lihat §4.6); **0 Bayna-r pada lokus tanpa-akar QAC.** Waqf Bayna = Tanzil 5/5.

#### (d) Saheeh International — per ayat

| Ayat | Karakter | `<sup>` | Petik `"` | U+00AD |
|---|---|---|---|---|
| 3:126 | 172 | 0 | 0 | 0 |
| 3:127 | 106 | 0 | 0 | 0 |
| 3:128 | 156 | 0 | 0 | 0 |
| 3:129 | 168 | 0 | 0 | 0 |
| 3:130 | 113 | 0 | 0 | 0 |

#### (e) Quran.com resource 33 (R33) — per ayat

| Ayat | Karakter | `<sup>` | Petik `"` | U+00AD |
|---|---|---|---|---|
| 3:126 | 226 | 0 | 0 | 0 |
| 3:127 | 224 | 1 | 0 | 0 |
| 3:128 | 166 | 1 | 0 | 0 |
| 3:129 | 189 | 0 | 0 | 0 |
| 3:130 | 161 | 1 | 0 | 0 |

#### (f) Batas mushaf

| Batas | Ayat dibuka | Status rentang ini |
|---|---|---|
| Halaman | 66 (dibuka 3:122) | berlanjut (QC `page_number` + AQC `page` sepakat: 66 untuk 3:126–130) |
| Rukuk | **55 dibuka 3:130** | **BARU** (QC `ruku_number` + AQC `ruku` sepakat: 54 untuk 3:126–129, 55 untuk 3:130; rentang sebelumnya rukuk 54) |
| Rubʿ | 26 (dibuka 3:113) | berlanjut |
| Juz | 4 (dibuka 3:93) | berlanjut |
| Hizb | 7 | berlanjut |

**Waqf kumulatif Tanzil s.d. 3:130 = 618** (ۖ199/ۗ163/ۚ217/ۙ6/ۘ4/ۛ4/۞25; delta rentang ini ۖ+1, ۗ+1, ۚ+2, ۞+0). **Surah 3 saja s.d. 3:130 = 128** (ۖ38/ۗ46/ۚ38/۞6).

## §4 — Morfologi dan anotasi

### §4.1 — Tabel morfologi

| Lokus | Kata | Morfologi (QAC) | Akar | Lema | Kelas | Catatan |
|---|---|---|---|---|---|---|
| 3:126:1 | wamā | wa+mā | — | — | fungsi | |
| 3:126:2 | jaʿalahu | j-ʿ-l | j-ʿ-l | jaʿala | berkonten (T) | |
| 3:126:3 | l-lahu | ʾ-l-h | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:126:4 | illā | illā | — | — | fungsi | |
| 3:126:5 | bush'rā | b-sh-r | b-sh-r | bushrā | berkonten (T) | |
| 3:126:6 | lakum | lām+PRON | — | — | fungsi | |
| 3:126:7 | walitaṭma-inna | ṭ-m-n | ṭ-m-n | iṭmaʾanna | berkonten (T) | Bayna: ṭ-m-ʾ-n — lihat §4.6 |
| 3:126:8 | qulūbukum | q-l-b | q-l-b | qalb | berkonten (T) | |
| 3:126:9 | bihi | bi+PRON | — | — | fungsi | |
| 3:126:10 | wamā | wa+mā | — | — | fungsi | |
| 3:126:11 | l-naṣru | n-ṣ-r | n-ṣ-r | naṣr | berkonten (T) | |
| 3:126:12 | illā | illā | — | — | fungsi | |
| 3:126:13 | min | min | — | — | fungsi | |
| 3:126:14 | ʿindi | ʿ-n-d | ʿ-n-d | ʿinda | berkonten (T) | N (genitive noun) — BUKAN saksi, lihat §4.5 |
| 3:126:15 | l-lahi | ʾ-l-h | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:126:16 | l-ʿazīzi | ʿ-z-z | ʿ-z-z | ʿazīz | berkonten (T) | |
| 3:126:17 | l-ḥakīmi | ḥ-k-m | ḥ-k-m | ḥakīm | berkonten (T) | |
| 3:127:1 | liyaqṭaʿa | q-ṭ-ʿ | q-ṭ-ʿ | qaṭaʿa | berkonten (T) | |
| 3:127:2 | ṭarafan | ṭ-r-f | ṭ-r-f | ṭaraf | berkonten (T) | **akar BARU** |
| 3:127:3 | mina | min | — | — | fungsi | |
| 3:127:4 | alladhīna | REL | — | — | fungsi | |
| 3:127:5 | kafarū | k-f-r | k-f-r | kafara | berkonten (T) | |
| 3:127:6 | aw | aw | — | — | fungsi | |
| 3:127:7 | yakbitahum | k-b-t | k-b-t | kabata | berkonten (T) | **akar BARU** |
| 3:127:8 | fayanqalibū | q-l-b | q-l-b | inqalaba | berkonten (T) | |
| 3:127:9 | khāibīna | kh-y-b | kh-y-b | khāba | berkonten (T) | **akar BARU** |
| 3:128:1 | laysa | l-y-s | l-y-s | laysa | berkonten (T) | |
| 3:128:2 | laka | lām+PRON | — | — | fungsi | |
| 3:128:3 | mina | min | — | — | fungsi | |
| 3:128:4 | l-amri | ʾ-m-r | ʾ-m-r | amr | berkonten (T) | |
| 3:128:5 | shayon | sh-y-ʾ | sh-y-ʾ | shayʾ | berkonten (T) | |
| 3:128:6 | aw | aw | — | — | fungsi | |
| 3:128:7 | yatūba | t-w-b | t-w-b | tāba | berkonten (T) | |
| 3:128:8 | ʿalayhim | ʿalā+PRON | — | — | fungsi | |
| 3:128:9 | aw | aw | — | — | fungsi | |
| 3:128:10 | yuʿadhibahum | ʿ-dh-b | ʿ-dh-b | ʿadhdhaba | berkonten (T) | |
| 3:128:11 | fa-innahum | fa+inna+PRON | — | — | fungsi | |
| 3:128:12 | ẓālimūna | ẓ-l-m | ẓ-l-m | ẓālim | berkonten (T) | |
| 3:129:1 | walillahi | ʾ-l-h | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:129:2 | mā | mā | — | — | fungsi | |
| 3:129:3 | fī | fī | — | — | fungsi | |
| 3:129:4 | l-samāwāti | s-m-w | s-m-w | samāʾ | berkonten (T) | |
| 3:129:5 | wamā | wa+mā | — | — | fungsi | |
| 3:129:6 | fī | fī | — | — | fungsi | |
| 3:129:7 | l-arḍi | ʾ-r-ḍ | ʾ-r-ḍ | arḍ | berkonten (T) | |
| 3:129:8 | yaghfiru | gh-f-r | gh-f-r | ghafara | berkonten (T) | |
| 3:129:9 | liman | li+man | — | — | fungsi | |
| 3:129:10 | yashāu | sh-y-ʾ | sh-y-ʾ | shāʾa | berkonten (T) | |
| 3:129:11 | wayuʿadhibu | ʿ-dh-b | ʿ-dh-b | ʿadhdhaba | berkonten (T) | |
| 3:129:12 | man | man | — | — | fungsi | |
| 3:129:13 | yashāu | sh-y-ʾ | sh-y-ʾ | shāʾa | berkonten (T) | |
| 3:129:14 | wal-lahu | ʾ-l-h | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:129:15 | ghafūrun | gh-f-r | gh-f-r | ghafūr | berkonten (T) | |
| 3:129:16 | raḥīmun | r-ḥ-m | r-ḥ-m | raḥīm | berkonten (T) | |
| 3:130:1 | yāayyuhā | yā+ayyuhā | — | — | fungsi | QAC 1 token; Bayna 2 tombol — lihat §4.6 |
| 3:130:2 | alladhīna | REL | — | — | fungsi | |
| 3:130:3 | āmanū | ʾ-m-n | ʾ-m-n | āmana | berkonten (T) | |
| 3:130:4 | lā | lā | — | — | fungsi | |
| 3:130:5 | takulū | ʾ-k-l | ʾ-k-l | akala | berkonten (T) | |
| 3:130:6 | l-riba | r-b-w | r-b-w | ribā | berkonten (T) | |
| 3:130:7 | aḍʿāfan | ḍ-ʿ-f | ḍ-ʿ-f | ḍiʿf | berkonten (T) | |
| 3:130:8 | muḍāʿafatan | ḍ-ʿ-f | ḍ-ʿ-f | muḍāʿaf | berkonten (T) | |
| 3:130:9 | wa-ittaqū | w-q-y | w-q-y | ittaqā | berkonten (T) | |
| 3:130:10 | l-laha | ʾ-l-h | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:130:11 | laʿallakum | laʿalla+PRON | — | — | fungsi | |
| 3:130:12 | tuf'liḥūna | f-l-ḥ | f-l-ḥ | aflaḥa | berkonten (T) | |

Transliterasi per lokus menurut QAC; transliterasi lengkap ada di `parse-qac-3-126-130.txt` dan `morph-rows-3-126-130.json`.

### §4.2 — Komposisi dan status

- **Total: 66 lokus = 40 berkonten + 26 fungsi + 0 nama diri.** Berkonten: 35 TERVALIDASI + 5 DRAF (ʾ-l-h ×5: 3:126:3, 3:126:15, 3:129:1, 3:129:14, 3:130:10). Per ayat: 3:126 — 10 berkonten (8 T + 2 D) + 7 fungsi; 3:127 — 6 berkonten (6 T) + 3 fungsi; 3:128 — 6 berkonten (6 T) + 6 fungsi; 3:129 — 10 berkonten (8 T + 2 D) + 6 fungsi; 3:130 — 8 berkonten (7 T + 1 D) + 4 fungsi.
- **30 akar berkonten berbeda, 34 lema** — 4 akar berlema 2 pada rentang ini (q-l-b: *qalb* 3:126:8, *inqalaba* 3:127:8; sh-y-ʾ: *shayʾ* 3:128:5, *shāʾa* 3:129:10/13; gh-f-r: *ghafara* 3:129:8, *ghafūr* 3:129:15; ḍ-ʿ-f: *ḍiʿf* 3:130:7, *muḍāʿaf* 3:130:8). Urutan kemunculan pertama: j-ʿ-l *jaʿala*, ʾ-l-h *Allāh* (D), b-sh-r *bushrā*, ṭ-m-n *iṭmaʾanna*, q-l-b *qalb*, n-ṣ-r *naṣr*, ʿ-n-d *ʿinda*, ʿ-z-z *ʿazīz*, ḥ-k-m *ḥakīm*, q-ṭ-ʿ *qaṭaʿa*, ṭ-r-f *ṭaraf* (BARU), k-f-r *kafara*, k-b-t *kabata* (BARU), kh-y-b *khāba* (BARU), l-y-s *laysa*, ʾ-m-r *amr*, sh-y-ʾ *shayʾ*, t-w-b *tāba*, ʿ-dh-b *ʿadhdhaba*, ẓ-l-m *ẓālim*, s-m-w *samāʾ*, ʾ-r-ḍ *arḍ*, gh-f-r *ghafara*, r-ḥ-m *raḥīm*, ʾ-m-n *āmana*, ʾ-k-l *akala*, r-b-w *ribā*, ḍ-ʿ-f *ḍiʿf*, w-q-y *ittaqā*, f-l-ḥ *aflaḥa*.
- **Nama diri: 0** pada rentang ini.
- **Akar DRAF (5 lokus, 1 akar): ʾ-l-h ×5** — 3:126:3, 3:126:15, 3:129:1, 3:129:14, 3:130:10 (A1, TAHAN DRAF).

### §4.3 — Akar baru

**TIGA akar baru pada rentang ini** (pola eksak `| akar |` atas 604 berkas `.md` di `hidden_files` = 0 hit; verifikasi jalur 2/3 — pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat §4.7):

| Akar | Lema | Lokus pertama | Jumlah kejadian di Tanzil | Bukti (QAC + Tanzil-wide) |
|---|---|---|---|---|
| ṭ-r-f | ṭaraf | 3:127:2 | 11 | 11 kandidat / 11 tulen, 0 FP (3:127:2, 11:114:3, 13:41:8, 14:43:7, 20:130:17, 21:44:16, 27:40:14, 37:48:3, 38:52:3, 42:45:9, 55:56:3) |
| k-b-t | kabata | 3:127:7 | 3 | 56 kandidat / 3 tulen (3:127:7, 58:5:6, 58:5:8), 53 FP (k-t-b ×2, k-s-b ×20, k-dh-b ×22, k-b-r ×6, k-b-b ×1, ʿ-n-k-b ×2) |
| kh-y-b | khāba | 3:127:9 | 1 | 1 kandidat / 1 tulen (3:127:9 — hapax keluarga akar ini di Qur'an) |

**Total akar lab NAIK 528 → 531 (521 TERVALIDASI, 10 DRAF).** Daftar 10 DRAF lab TIDAK berubah. Semua akar baru diusulkan TERVALIDASI (§9.2 butir 1) — klasifikasi QAC di lokus pertama terverifikasi, dan klasifikasi Tanzil-wide kata-per-kata memakai morfologi QAC (lihat §4.7).

### §4.4 — Akar yang sudah ada

27 dari 30 akar rentang ini sudah ada di lab (pola eksak `| akar |` atas 604 berkas `.md` = ≥1 hit, tidak dihitung ulang): j-ʿ-l, ʾ-l-h, b-sh-r, ṭ-m-n, q-l-b, n-ṣ-r, ʿ-n-d, ʿ-z-z, ḥ-k-m, q-ṭ-ʿ, k-f-r, l-y-s, ʾ-m-r, sh-y-ʾ, t-w-b, ʿ-dh-b, ẓ-l-m, s-m-w, ʾ-r-ḍ, gh-f-r, r-ḥ-m, ʾ-m-n, ʾ-k-l, r-b-w, ḍ-ʿ-f, w-q-y, f-l-ḥ — seluruhnya TERVALIDASI (kecuali ʾ-l-h, DRAF — A1). Perlu dicatat: **ṭ-m-n** mempunyai 2 hit pola eksak (di antaranya `iṭmaʾanna (XII)` 2:260:15), sehingga **bukan** akar baru — lihat §4.6; **r-b-w** mempunyai 6 hit pola eksak (di antaranya *l-riba* 3:130:6 sudah tercatat di dossier-dossier lama), sehingga **bukan** akar baru.

### §4.5 — Saksi ẓarf: tidak ada nomor baru

Satu-satunya lokus ẓarf kandidat rentang ini:

| Lokus | Bentuk | Label QAC | Akar | Perlakuan |
|---|---|---|---|---|
| 3:126:14 | *ʿindi* | N — genitive noun | ʿ-n-d (T) | **BUKAN saksi** (berkonten biasa) |

**Alasan:** klasifikasi mengikuti label QAC. *ʿindi* 3:126:14 dilabel QAC "noun in the genitive case" (kata #14 sesudah preposisi *min*), bukan "location adverb". Preseden yang sama: *ʿindi* 3:7:40 (N, bukan saksi) dan *ʿindi* 3:37:26 (N, bukan saksi; dossier 3:36–40 §4.9). Sebaliknya saksi ʿinda berlabel LOC (mis. saksi 75 = *ʿindahu* 3:14:22, saksi 76 = *ʿinda* 3:15:8, saksi 77 = *ʿinda* 3:19:3) — 3:126:14 bukan dari jenis itu. **Tidak ada lokus *idh*/*wa-idh* pada rentang ini**, sehingga aturan maju D-1509/B5 (opsi b — lokus *idh* murni berikutnya melekat pada saksi 74; *wa-idh* tetap tanpa nomor) **tidak terpicu**. **Saksi bebas berikutnya TETAP 98** (tidak ada nomor baru).

### §4.6 — Catatan akar dan nama diri

- **ṭ-m-n — BUKAN akar baru** (D-4039). *walitaṭma-inna* 3:126:7; pola eksak `| ṭ-m-n |` sudah 2 hit (di antaranya lema *iṭmaʾanna* (XII) pada 2:260:15), jadi ṭ-m-n sudah ada di lab (TERVALIDASI).
- **Bayna mismatch 3:126:7** (D-4032). Bayna.co memberi `data-r='طمأن'` (ṭ-m-ʾ-n, quadriliteral) pada *walitaṭma-inna*, sedangkan QAC memberi akar triliteral ṭ-m-n. Ini satu-satunya mismatch Bayna vs QAC rentang ini (1 dari 66 lokus). Standar lab adalah morfologi QAC Leeds (`wordmorphology.jsp`); klasifikasi QAC dipertahankan dan mismatch dicatat — lihat §9.2 butir 11.
- **r-b-w — BUKAN akar baru** (D-4042). *l-riba* 3:130:6, lema *ribā*; pola eksak `| r-b-w |` sudah 6 hit (di antaranya *l-riba* pada dossier-dossier lama).
- **yāayyuhā 3:130:1 — QAC 1 token; Bayna 2 tombol** (D-4040). Bayna.co memisah *yā* dan *ayyuhā* menjadi dua tombol (tombol mentah 13, meta "13 words"); sesudah gabung menjadi 12 = QAC. Tidak ada senyawa lain yang perlu digabung pada rentang ini.
- **ʾ-l-h — lima lokus DRAF** (3:126:3, 3:126:15, 3:129:1, 3:129:14, 3:130:10) — TAHAN DRAF sesuai A1 (D-4026).
- **ʿ-dh-b — dua lokus, satu lema *ʿadhdhaba*** (3:128:10, 3:129:11) — satu akar (TERVALIDASI).
- **ʾ-m-n, w-q-y, q-l-b, sh-y-ʾ, gh-f-r, ḍ-ʿ-f** — lihat §4.2 untuk lema ganda; tidak ada perubahan status.

### §4.7 — Verifikasi akar baru

Metode: **verifikasi jalur 2/3** (pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat `verifikasi-akar-baru-3-126-130.py` / `.txt`). Peta karakter-karakter akar (setelah normalisasi *alif*/*hamzah*/*tāʾ marbūṭah* dan strip diacritics) digunakan untuk menghitung kandidat; tiap kandidat diklasifikasi **tulen/FP** dari morfologi QAC (bukan dari heuristik huruf). Untuk akar-akar dengan FP banyak, FP dikelompokkan. Klasifikasi QAC atas 12 lokus di luar rentang ini diverifikasi langsung dari halaman `wordmorphology.jsp` (`qac-verif-akar-3-126-130/`):

- **ṭ-r-f** — *ṭarafan* 3:127:2; 11 kandidat, 11 tulen, 0 FP (3:127:2, 11:114:3 *ṭarafayi*, 13:41:8 *aṭrāfihā*, 14:43:7 *ṭarfuhum*, 20:130:17 *wa-aṭrāfa*, 21:44:16 *aṭrāfihā*, 27:40:14 *ṭarfuka*, 37:48:3 *al-ṭarfi*, 38:52:3 *al-ṭarfi*, 42:45:9 *ṭarfin*, 55:56:3 *al-ṭarfi*). Klasifikasi QAC pada lokus 3:127:2 = ṭ-r-f; kesepuluh lokus lain diverifikasi QAC = ṭ-r-f. Root family: *ṭaraf*/*aṭrāf*/*ṭarf* (3:127:2 *ṭarafan*).
- **k-b-t** — *yakbitahum* 3:127:7; 56 kandidat, 3 tulen (3:127:7, 58:5:6 *kubitū*, 58:5:8 *kubita*), 53 FP (FP: k-t-b ×2 — *katabat* 2:79:19, *katabta* 4:77:30; k-s-b ×20 — *kasabat*/*iktasabat*; k-dh-b ×22 — *kadhdhabat*/*kudhdhibat*; k-b-r ×6 — *kaburat*/*istakbara*; k-b-b ×1 — *fa-kubbat* 27:90:4; ʿ-n-k-b ×2 — *al-ʿankabūt* 29:41:9, 29:41:16). Klasifikasi QAC pada lokus 3:127:7 = k-b-t; 58:5:6 dan 58:5:8 diverifikasi QAC = k-b-t; sampel FP diverifikasi QAC (2:79:19 = k-t-b, 27:90:4 = k-b-b, 18:5:8 = k-b-r, 29:41:9 = ʿ-n-k-b). Root family: *kabata* (3:127:7 *yakbitahum*).
- **kh-y-b** — *khāibīna* 3:127:9; 1 kandidat, 1 tulen, 0 FP (3:127:9 — satu-satunya kemunculan keluarga akar ini di Qur'an). Klasifikasi QAC pada lokus 3:127:9 = kh-y-b. Root family: *khāba* (3:127:9 *khāibīna*).

**QAC 66/66 halaman morfologi berhasil di-fetch tanpa kekurangan** (lengkap tanpa head/tokenline hilang — D-4034). **Bayna.co: 1 `data-r` mismatch vs QAC** (3:126:7, lihat §4.6); **0 Bayna-r pada lokus tanpa-akar QAC** (D-4033).

### §4.8 — Terjemahan lema (DIKUNCI koordinator 2026-12-01)

| Akar | Lema | Terjemahan |
|---|---|---|
| ṭ-r-f | ṭaraf | ujung / pemuka |
| k-b-t | kabata | menekan (dengan hina) / menghinakan |
| kh-y-b | khāba | kecewa / pulang dengan tangan hampa |

Terjemahan lema di atas **DIKUNCI koordinator 2026-12-01** — lihat §9.2 butir 1.

## §5 — Tafsir

### §5.1 — Hamka (Tafsir Al-Azhar), 5/5

#### §5.1.1 — Batas segmen dan ukuran

| Ayat | Offset norm (hamka02.txt) | Panjang segmen | Ekor kutipan | Komentar proper | Halaman (inferensi DRAF) |
|---|---|---|---|---|---|
| 3:126 | 587388–588723 | 1.334 kar | 147 kar | 1.168 kar | 920 |
| 3:127 | 588723–591340 | 2.616 kar | 167 kar | 2.415 kar | 920–921 |
| 3:128 | 591340–592041 | 700 kar | 65 kar | 635 kar | 921 |
| 3:129 | 592041–596899 | 4.857 kar | 136 kar | 2.837 kar | 921–923 |
| 3:130 | 596899–600111 | 3.211 kar | 93 kar | 3.099 kar | 923–924 |
| **Total** | | **12.718 kar** | **608 kar** | **≈ 10.154 kar** | |

Header halaman dalam segmen: 102 kar (4 penanda halaman: "920 Tafsir Al-Azhar" 19 kar, "Surat Ali Imran (Ayat 128-129) 921" 34 kar, "Surat Ali Imran (Ayat 130) 923" 30 kar, "924 Tafsir Al-Azhar" 19 kar). Blok kutipan ayat 130–136 di segmen 129: 1.854 kar (lihat di bawah). Arab chars = 0 di kelima segmen (diperiksa programatis). Penanda batas segmen: `(ayat 126)` di 587388, `(ayat 127)` di 588723, `(ayat 128)` di 591340, `(pangkal ayat 129)` di 592041, `(ayat 130)` di 596899, `(ayat 131)` di 600111. **Tidak ada penanda `(pangkal ayat 127)`, `(pangkal ayat 128)`, `(pangkal ayat 130)` di wilayah ini; `(ayat 129)` = 0** — segmen 129 dibuka penanda `(pangkal ayat 129)`, bukan penanda akhir kutipan. **`(pangkal ayat 126)` = 1 di SELURUH `hamka02.txt`** — tetapi di norm 1976147, jauh di luar wilayah Ali 'Imran (kutipan silang ayat 3:129 dalam pembahasan lain: "Dan kepunyaan Allahlah apa yang ada di semua langit dan apa yang ada di bumi." (pangkal ayat 126)) — **bukan penanda segmen** (D-4050). **Penanda halaman 901 = 0 di SELURUH berkas** (D-3902/D-3903 tetap TERBUKA). **Penanda halaman 922 tidak ada sebagai marker bersih** — "922" hanya muncul sekali sebagai derau OCR di dalam blok kutipan segmen 129 ("W Oo ) la 922 (131) (132) (133) (134) (135) (136) Tafsir Al-Azhar (Juzu' 4)") — lihat D-4049. Halaman pada rentang ini 920–924 (penanda 925 di norm 600123, tepat sesudah segmen 130). Inferensi halaman per ayat di atas adalah DRAF (dari posisi penanda halaman dalam teks).

#### §5.1.2 — Muqaddimah Juz 4

Muqaddimah Juz 4 (10.644 kar) sudah tercatat di dossier 3:91–95 — **dirujuk ulang di sini, jangan hitung ganda**.

#### §5.1.3 — Ringkasan isi (kata-kata sendiri)

**3:126 (1.168 kar proper).** Ayat ini memperkuat kepentingan sabar dan takwa (ditambah tawakkal dari ayat 122): asal sabar, takwa, tawakkal, dan disiplin komando perang, kemenangan mesti tercapai — "malaikat akan turun". Kemenangan bukan pemberian orang lain, melainkan anugerah Allah sendiri. Pada permulaan perang kaum Muslimin nyaris menang — 18 musyrikin garis depan tewas — sebelum kemenangan meninggalkan mereka karena melanggar *khittah* Nabi.

**3:127 (2.415 kar proper — segmen terpanjang kedua rentang ini).** Perbedaan riwayat jumlah musyrikin yang tewas: 18 orang menurut suatu riwayat, 30 orang dibunuh Hamzah saja menurut riwayat lain — sebagian mayat lekas dikuburkan sembunyi-sembunyi. Hamzah dimutilasi: dadanya ditoreh, hati/jantungnya dikeluarkan dan dikunyah Hindun binti Utbah; Wahsyi si Habsyi membunuhnya dengan lembing dari jauh. Maksud musyrikin menghancurkan Madinah dan membunuh Nabi tidak berhasil; mereka pulang dengan tangan hampa. Kaum Muslimin tewas 70 orang — bagi mereka itu syahid (Hamzah: "Saiyidus Syuhadaa"), bagi musyrikin hanya dukacita. Setelah perang selesai dan Quraisy kembali ke Makkah, Nabi memohonkan laknat Allah atas pemuka-pemuka Quraisy — "Ya Allah! Laknatlah Abu Sufyan. Ya Allah! Laknatlah Al-Harits bin Hisyam. Ya Allah! Laknatlah Sahl bin Umar. Ya Allah! Laknatlah Shafwan bin Umaiyah" (riwayat Ahmad, Bukhari, at-Tirmidzi, an-Nasa'i) — **"Tiba-tiba sesudah Rasulullah memohonkan laknat untuk orang-orang itu, datanglah ayat:"** (kutipan 3:128) — lihat §5.8.

**3:128 (635 kar proper).** Janganlah Nabi memohonkan kutuk untuk mereka — itu urusan Tuhan sendiri; Allah yang menentukan siapa yang diberi taubat dan siapa yang disiksa. "Dengan datangnya ayat ini, hanya sekali itu sajalah kata-kata memintakan kutuk laknat itu keluar dari mulut Rasulullah s.a.w." Sejarah selanjutnya: Abu Sufyan, Hindun, dan Wahsyi semuanya masuk Islam.

**3:129 (2.837 kar proper — sesudah mengeluarkan blok kutipan 1.854 kar).** Kekuasaan Ilahi meliputi segenap alam; segala sesuatu beredar menurut takdir. "Dia ampuni siapa yang Dia kehendaki dan Dia siksa siapa yang Dia kehendaki" — musuh hari ini bisa dibuka hijabnya esok dan bertaubat; ampunan dan rahmat Tuhan dapat mengatasi murka-Nya. Tidak lama sesudah Uhud, Khalid bin Walid dan Amru bin Ash hijrah sukarela ke Madinah; Abu Sufyan akhirnya taubat ketika futuh Makkah; Wahsyi membunuh Nabi palsu Musailamah pada zaman Abu Bakar. **Segmen ini memuat blok kutipan ayat 130–136 (1.854 kar, norm 1103–2957 dalam segmen) dengan derau OCR berat** — kutipan ayat 130–136 cetakan beserta uraian tematik pengantar riba ("Ayat 130 ini berkisar sekitar membicarakan tentang urusan riba...") — lihat D-4048. Blok kutipan ini BUKAN komentar atas 129; komentar proper 129 adalah 2.837 kar.

**3:130 (3.099 kar proper — segmen terpanjang rentang ini).** "Menurut keterangan ahli-ahli tafsir, inilah ayat mengharamkan riba yang mula-mula turun. Adapun ayat yang ada dalam Surat al-Baqarah yang telah terlebih dahulu kita tafsirkan itu adalah termasuk ayat yang terakhir turunnya kepada Nabi. Menurut keterangan Saiyidina Umar bin Khathab sebelum Rasulullah s.a.w. menerangkan riba yang berbahaya itu secara terperinci, beliaupun wafat." Riba = pemerasan hebat: *aḍʿāfan* = berlipat-lipat, *muḍāʿafatan* = berlipat lagi; riba nasi'ah — utang Rp.100 dibayar tahun depan menjadi Rp.200, terlambat lagi menjadi Rp.400, diangsur hanya bunganya; pokok tertimbun lipatan bunga. Dengan cara inilah Yahudi hidup dan hartawan Makkah memperkaya diri. Takwa mencegah terjerumus riba; Islam memperbaiki hubungan dengan Allah DAN sesama manusia (ayat 112: tali dengan Allah dan tali dengan manusia).

### §5.2 — Quraish Shihab (Tafsir Al-Mishbah), 5/5 HADIR (127 blok sendiri; 128–129 gabung; 130 gabung 130–131)

#### §5.2.1 — Batas blok

| Blok | Offset raw (mishbah2.txt) | Norm | Baris | Folio (kalibrasi, DRAF) | Derau kepala | Header halaman | Komentar proper |
|---|---|---|---|---|---|---|---|
| AYAT 123–126 (gabung, dipakai 3:126) | 455832–456898 | 1.032 kar | 10077 | ~182,63 | — | 38 kar ("Kelompok VI ayat 127 Surah Al Imran (3)") | ≈ 994 kar |
| AYAT 127 | 456898–460220 | 3.243 kar | 10108 | ~183,20 | 22 kar ("KAN Ga MAKA AS Gali a") | 44 kar ("Surah Al ‘Imran (3) Kelompok VI ayat 128-129") | ≈ 3.177 kar |
| AYAT 128–129 (gabung) | 460220–464073 | 3.764 kar | 10184 | ~184,61 | 82 kar (40 + 42) | 87 kar (43 + 44) | ≈ 3.581 kar |
| AYAT 130–131 (gabung) | 464073–475843 | 11.515 kar | 10279 | ~186,38 | 123 kar | 193 kar (19 + 44 + 44 + 45 + 41) | ≈ 11.199 kar (bersama 131) |

**Kelompok VI (AYAT 121–129)** ditutup oleh blok AYAT 128-129 (ekor blok memuat awal tajuk "KELOMPOK VII (" — 14 kar di ujung blok). **KELOMPOK VII (AYAT 130–138)** dibuka di awal blok AYAT 130-131 (tajuk "(AYAT 130 - 138)" di kepala blok, raw 464073). **Tidak ada penanda AYAT 128 / AYAT 129 / AYAT 130 / AYAT 131 tersendiri di `mishbah2.txt` wilayah Ali 'Imran (0 masing-masing)** — 128 dan 129 berbagi satu blok gabung AYAT 128-129; 130 dan 131 berbagi satu blok gabung AYAT 130-131. Penanda halaman dalam blok: "213" (AYAT 130-131) adalah nomor halaman cetak yang tercetak di dalam teks; folio kalibrasi (~183,20 / ~184,61 / ~186,38) adalah inferensi dari kalibrasi lama (lihat dossier 3:116–120) — keduanya dicatat, keduanya DRAF.

#### §5.2.2 — Ringkasan isi (kata-kata sendiri)

**3:126 (blok gabung 123–126, ≈ 994 kar proper — untuk 123, 124, 125, 126 bersama; lihat dossier 3:121–125 §5.2.2).** Janji tanpa kata "sesungguhnya" (berbeda dengan redaksi al-Anfal); di Uhud malaikat "jangankan terlibat dalam peperangan, turun pun tidak"; rincian keterlibatan malaikat ditangguhkan ke al-Anfal 8:10. **Tidak SEIMBANG penuh**: 126 hanya mendapat seperempat blok gabung yang juga mencakup 123–125 — dicatat sebagai 5/5 HADIR dengan caveat (§9.2 butir 10).

**3:127 (3.177 kar proper).** Janji bersyarat: bila janji (sabar+takwa+tawakkal) terpenuhi, hasilnya ialah Allah membinasakan sekelompok kecil pemuka kafir (dengan pembunuhan) atau menghinakan mereka (dengan tawanan), lalu mereka kembali kecewa. *Yaqṭaʿa ṭarafan*: *qaṭaʿa* = memotong, *ṭaraf* = ujung — orang kafir tidak dihabisi semuanya, hanya "dipotong" ujungnya (pemuka-pemukanya). Bila ayat dipahami tentang Badar: Abu Jahal dan ±70 lainnya tewas, ±70 tertawan, sisanya kembali ke Makkah kecewa. Kata *auw* ("atau") di sini — bagi yang berpendapat tentang Badar — bermakna "dan" (penganekaragaman: ada yang terbunuh, ada yang terhina). Bila dipahami tentang Uhud: janji bersyarat, *auw* bermakna "atau" biasa. Umat Islam di Uhud "tidak dapat dinamai kalah, walau tujuh puluh orang di antara mereka menjadi syuhada'".

**3:128–129 (3.581 kar proper — untuk 128 dan 129 bersama).** Al-Biqa'i menghubungkan ayat ini dengan Uhud: Hamzah terbunuh, perutnya dibelah, hatinya dikeluarkan dan dikunyah Hindun binti Utbah sebagai balas dendam atas ayahnya yang dibunuh Hamzah di Badar. Nabi yang terpukul bermaksud membalas — Bukhari: Nabi berdoa agar tokoh-tokoh musyrik dikutuk; Muslim: Nabi terluka, giginya patah, wajahnya berlumuran darah, beliau berkomentar "Bagaimana mungkin satu kaum akan meraih kebahagiaan, sedang mereka melumuri wajah nabi mereka dengan darah." **"Meluruskan sikap Nabi saw. itu ayat ini turun mengingatkan bahwa Tak ada sedikit pun campur tanganmu dalam urusan mereka ini..."** — apakah Allah mengampuni atau menyiksa mereka, semua kembali kepada Allah (lihat §5.8). "Setelah turunnya ayat ini, Nabi tidak sekalipun mengutuk seseorang dan tidak pula mendoakan yang buruk" — "Saya tidak diutus untuk menjadi pengutuk, tetapi saya diutus mengajak dan membawa rahmat. Ya Allah, ampunilah kaummu, karena mereka tidak mengetahui." Ayat ditutup dengan dua sifat — Maha Pengampun dan Maha Penyayang — sebagai isyarat kepada para korban/syuhada' Uhud agar memberi ampun dan maaf.

**3:130 (blok gabung 130–131, ≈ 11.199 kar proper — untuk 130 dan 131 bersama).** Penempatan ayat riba di tengah uraian Uhud membingungkan sebagian ulama — sebagian berhenti dan berkesimpulan ayat ini tidak perlu dihubungkan dengan ayat sebelumnya. Al-Qaffal: musyrikin membiayai perang (termasuk Uhud) dengan harta riba, maka boleh jadi terlintas di benak Muslimin untuk mengumpulkan biaya perang melalui riba — **"Ayat ini turun mengingatkan mereka agar jangan melangkah ke sana."** Al-Biqa'i: sebab utama malapetaka Uhud adalah pemanah meninggalkan bukit untuk mengambil harta rampasan — harta itu serupa dengan riba (bagian lebih dari hiasan dunia yang terlarang). Riwayat Abu Dawud melalui Abu Hurairah: **ʿAmr ibn ʿUqaisy atau Uṣayrim ibn ʿAbd al-Ashhal** — melakukan transaksi riba, enggan masuk Islam sebelum memungut ribanya; ketika Uhud terjadi ia menyusul ke medan, menyatakan beriman, terluka berat, ditanya apakah karena membela keluarga atau karena Allah — "Karena Allah dan Rasul-Nya" — lalu gugur; Rasul menyatakan dia penghuni surga "padahal tidak sekalipun dia shalat". **"Peristiwa ini dijadikan oleh sementara ulama sebagai sebab turunnya ayat"** (lihat §5.8). Sayyid Quthb (dipuji asy-Sya'rawi) dibahas sesudahnya dalam blok yang sama.

#### §5.2.3 — pdftotext bukan saksi pengganti

Hitungan penanda AYAT di `mishbah2_pdftotext.txt` wilayah Ali 'Imran (`pd[:716816]`): **AYAT 126 = 0, AYAT 127 = 1 (pos. 511242), AYAT 128 = 0, AYAT 129 = 0, AYAT 130 = 1 (pos. 519162), AYAT 131 = 0, AYAT 132 = 1**. Isi AYAT 126/128/129/131 **ada** di `mishbah2.txt` — pdftotext **BUKAN** saksi pengganti (D-4055). Hit-hit pdftotext sesudah pos. 1450901 dan wilayah `mishbah2.txt` ~1,28M adalah Surah an-Nisa' — abaikan.

### §5.3 — Kemenag tahlili (surahquran vs equran), 5/5

| Ayat | surahquran (kar) | equran (kar) | Arab sq / eq | Selisih |
|---|---|---|---|---|
| 3:126 | 743 | 744 | 0 / 0 | norm-sama (selisih mentah 1 kar spasi akhir) |
| 3:127 | 1.175 | 1.176 | 0 / 0 | hanya gaya kutip (`"` eq vs `“ ”` sq) |
| 3:128 | 218 | 218 | 0 / 0 | identik |
| 3:129 | 613 | 613 | 0 / 0 | identik |
| 3:130 | 2.549 | 2.543 | 0 / 0 | transliterasi + kutip + spasi + mojibake (lihat bawah) |
| **Total** | **5.298** | **5.294** | **0 / 0** | **selisih netto 4 kar (eq lebih pendek 4)** |

**Pola equran menghilangkan matn Arab TIDAK MUNCUL rentang ini** (D-4080): equran 0 kar Arab DAN surahquran 0 kar Arab — berbeda dengan rentang 3:121–125 (eq 0 vs sq 226 kar Arab). Selisih 3:130: transliterasi makron (eq "i" vs sq "ī’", "a" vs "ā", "dh" vs "ḍ", "nasiah" vs "nasī’ah", "riba" vs "ribā"), gaya kutip (`"` eq vs `“ ”` sq), spasi, dan **mojibake "Â½" di equran vs "1⁄2" di surahquran** ("menukar 1 liter beras ... dengan 1⁄2 liter beras"). 3:127 selisih hanya gaya kutip pada dua petikan ("Sayidina Hamzah saja..." dan penutup). 3:126 norm-sama (selisih mentah 1 kar spasi akhir di equran).

#### Ringkasan isi tahlili (kata-kata sendiri)

**3:126 (743 kar).** Kemenangan hanyalah dari Allah Yang Mahaperkasa dan Mahabijaksana; bila Muslimin mengamalkan petunjuk Allah dan Rasul-Nya dengan sabar, takwa, dan tawakkal, Allah akan memberi kemenangan. Di Uhud tidak ada kebulatan tekad dan kepatuhan kecuali pada permulaan — terbukti dengan keragu-raguan dua golongan dan turunnya pasukan pemanah dari tempat mereka. Inilah sebab kekalahan Muslimin di Uhud.

**3:127 (1.175 kar).** Pada permulaan pertempuran Muslimin mengacaubalaukan barisan musuh; sebagian sejarawan berkata 18 musyrikin terbunuh — ditolak sebagian lain ("Hamzah saja dapat membunuh puluhan orang") — perbedaan karena Muslimin hanya menemukan 18 mayat, padahal musyrikin sempat menguburkan sebagian korban dan membawa yang lain. Kemenangan pertama ini berkat ketetapan hati dari perkataan Rasulullah dalam ayat 124–125; kekalahan musyrikin memang kehendak Allah untuk membinasakan segolongan kafir, menjengkelkan hati mereka, dan menghina mereka.

**3:128 (218 kar — tersingkat rentang ini).** Dalam pertempuran kedua Muslimin menderita kegagalan: 70 orang gugur syahid dan Nabi pun luka-luka. Hal ini amat menyedihkan hati Muslimin dan hati Nabi sendiri.

**3:129 (613 kar).** Hak Allah atas hamba-Nya: Dialah pemilik semua yang di langit dan di bumi, berkuasa penuh, menghukum dan memutuskan segala urusan. Dia berhak mengampuni hamba yang tampak durhaka — siapa tahu ada bibit iman dan kebaikan padanya — dan berhak menyiksa karena Dialah Yang Maha Mengetahui siapa yang patut disiksa. Allah Maha Pengampun lagi Maha Penyayang.

**3:130 (2.549 kar).** "Ayat ini adalah yang pertama diturunkan tentang haramnya riba. Ayat-ayat mengenai haramnya riba dalam Surah al-Baqarah ayat 275, 276 dan 278 diturunkan sesudah ayat ini." Riba di sini ialah riba nasi'ah (riba jahiliah): utang yang ditangguhkan dengan tambahan yang ditentukan, setiap tertunda ditambah lagi bunganya. Ibnu Jarir dikutip; ar-Razi menjelaskan contoh 100 dirham menjadi 200 dirham, lalu dilipatgandakan lagi. Selain riba nasi'ah ada riba faḍl (tukar-menukar barang sejenis yang mutunya berlainan, mis. 1 liter beras bermutu tinggi dengan 1⁄2 liter beras bermutu rendah) — haramnya didasarkan pada hadis-hadis Rasul, hanya berlaku pada emas, perak, dan makanan pokok ("barang-barang ribawi"). Karena beratnya hukum riba, Allah memerintahkan Muslimin menjauhi riba dan bertakwa agar hidup berbahagia dan beruntung di dunia dan akhirat.

### §5.4 — Kemenag ringkas (qurano) vs Wajiz (surahquran), 5/5

| Ayat | qurano (kar) | Wajiz (kar) | Verbatim? | Selisih |
|---|---|---|---|---|
| 3:126 | 586 | 586 | YA | identik (norm-sama) |
| 3:127 | 413 | 413 | YA | identik (norm-sama) |
| 3:128 | 683 | 685 | YA | apostrof `'` vs `‘` (2×: "Abdul Muthalib", "binti ‘Utbah") |
| 3:129 | 398 | 398 | YA | identik (norm-sama) |
| 3:130 | 536 | 539 | YA | gaya kutip (`"` vs `“ ”`) + 3 spasi |
| **Total** | **2.616** | **2.621** | **5/5** | hanya artefak |

**F-334: 0 8-gram bersama di kelima ayat** (Wajiz vs blok Mishbah; untuk 126 dipakai blok gabung 123–126, untuk 128/129 dipakai blok gabung 128-129, untuk 130 dipakai blok gabung 130-131) — status F-334 **TIDAK BERUBAH**, tidak ada temuan baru (D-4066). **Ringkas = Wajiz verbatim 5/5** (hanya artefak apostrof/kutip/spasi — D-4067).

### §5.5 — Jalalayn dan Mokhtasar, 5/5

| Ayat | Jalalayn (kar) | Mokhtasar (kar) |
|---|---|---|
| 3:126 | 446 | 432 |
| 3:127 | 557 | 304 |
| 3:128 | 341 | 521 |
| 3:129 | 359 | 328 |
| 3:130 | 389 | 404 |
| **Total** | **2.092** | **1.989** |

#### Ringkasan isi (kata-kata sendiri)

**Jalalayn 3:126 (446 kar).** Pengiriman bala bantuan hanyalah sebagai berita gembira dan agar tenteram hati — jangan cemas melihat banyaknya musuh dan sedikitnya bilanganmu. Kemenangan hanya dari sisi Allah Yang Maha Tangguh lagi Maha Bijaksana, yang memberikannya kepada siapa yang dikehendaki-Nya, bukan kepada yang banyak jumlah tentaranya.

**Jalalayn 3:127 (557 kar).** "Yaitu untuk memotong" — membinasakan segolongan kafir dengan terbunuh dan tertawan, atau menjadikan mereka hina dina karena kekalahan, sehingga kembali dengan tangan hampa. **"Ayat berikut ini turun ketika gigi depan Nabi saw. patah dan wajahnya berlumuran darah di waktu perang Uhud, sampai beliau bersabda, 'Bagaimana suatu kaum akan beroleh keberuntungan, jika mereka berani melumuri wajah Nabi mereka dengan darah!'"** — **klaim asbab untuk ayat berikut (3:128), TAHAN DRAF** (D-4062; lihat §5.8).

**Jalalayn 3:128 (341 kar).** Tak ada hakmu campur tangan dalam urusan mereka — semua itu urusan Allah; bersabarlah, apakah Allah menerima tobat mereka (dengan masuk Islam) atau menyiksa mereka karena mereka orang-orang aniaya (disebabkan kekafiran).

**Jalalayn 3:129 (359 kar).** Kepunyaan Allahlah apa yang ada di langit dan di bumi (milik maupun makhluk/hamba-Nya); diampuni-Nya siapa yang dikehendaki-Nya, disiksa-Nya siapa yang dikehendaki; Allah Maha Pengampun kekasih-kekasih-Nya, lagi Maha Penyayang terhadap orang-orang yang taat.

**Jalalayn 3:130 (389 kar).** "Janganlah kamu memakan riba dengan berlipat ganda" — **bacaannya ada yang memakai alif dan ada pula yang tidak** (qiraat *aḍʿāfā* — D-4063), maksudnya memberikan tambahan pada harta yang diutang yang ditangguhkan pembayarannya dari tempo yang ditetapkan; bertakwalah kepada Allah supaya beroleh keberuntungan.

**Mokhtasar 3:126 (432 kar).** Allah tidak menjadikan pemberian bantuan dan pengiriman Malaikat itu melainkan sebagai kabar gembira untuk menenangkan hati kalian; kemenangan sejatinya tidak bisa dicapai hanya dengan upaya lahiriah — kemenangan berasal dari sisi Allah Yang Maha Perkasa lagi Maha Bijaksana.

**Mokhtasar 3:127 (304 kar).** Kemenangan di Badar dijadikan Allah sarana untuk membinasakan sebagian kafir (dibunuh) dan menghinakan sebagian lainnya (kecewa dengan kekalahan), sehingga mereka kembali membawa kegagalan dan kehinaan.

**Mokhtasar 3:128 (521 kar).** "Tatkala Rasulullah mendoakan agar para pemimpin orang-orang musyrik binasa setelah apa yang mereka lakukan dalam perang Uhud, Allah berfirman kepadanya, 'Engkau tidak berhak mengatur urusan mereka, karena itu adalah urusan Allah...'" — doa Nabi sebagai latar turunnya ayat, **tanpa frasa "turun"** (narasi implisit — D-4064; lihat §5.8).

**Mokhtasar 3:129 (328 kar).** Kepunyaan Allah-lah apa yang ada di langit dan di bumi dalam penciptaan dan pengaturan; Dia mengampuni dosa orang yang dikehendaki-Nya dengan kasih sayang-Nya dan menyiksa orang yang dikehendaki-Nya dengan keadilan-Nya.

**Mokhtasar 3:130 (404 kar).** Hindarilah mengambil riba sebagai tambahan berlipat ganda atas modal yang dipinjamkan, seperti yang dilakukan orang-orang jahiliyah; takutlah kepada Allah agar mendapatkan kebaikan dunia dan akhirat.

**Wajiz — catatan tambahan (D-4065).** Wajiz 3:127: pertolongan Allah di Badar membinasakan 70 pemimpin kafir (antara lain Abu Jahal) dan menawan 70 personel selain yang terbunuh. Wajiz 3:128: Hamzah gugur (dibelah perut, hati dikeluarkan, dikunyah Hindun binti 'Utbah); Rasulullah terluka, gigi taringnya patah, wajahnya berlumuran darah; Rasulullah lalu berdoa agar Allah menghukum sebagian kafir — "maka Allah menegaskan bahwa hal itu bukan menjadi urusanmu" (narasi implisit, tanpa frasa "turun"). Wajiz 3:130: kaum kafir membiayai perang (termasuk Uhud) dengan harta riba — "Oleh karena itu Allah mengingatkan..." (konteks riba sebagai latar, tanpa frasa "turun").

### §5.6 — Shihab vs Muntakhab (D-1472)

| Ayat | Shihab (kar) | Muntakhab (kar) | Verbatim? |
|---|---|---|---|
| 3:126 | 308 | 309 | TIDAK (strong) |
| 3:127 | 202 | 203 | TIDAK (strong) |
| 3:128 | 359 | 360 | TIDAK (strong) |
| 3:129 | 328 | 329 | TIDAK (strong) |
| 3:130 | 3.084 | 3.085 | TIDAK (strong) |
| **Total** | **4.281** | **4.286** | **5/5 strong** |

**D-1472 kini 164/164 strong** (159+5). Selisih verbatim: 3:126–129 hanya titik akhir "." di Muntakhab (Shihab tanpa titik akhir); 3:130 hanya apostrof `’` (Shihab) vs `'` (Muntakhab) ×10 dan tanda "!" akhir di Muntakhab — semuanya dikupas strong-normalizer. Shihab 3:130 (3.084 kar) adalah yang terpanjang karena memuat catatan kaki (1) tentang riba nasi'ah vs faḍl dan tinjauan ekonomi (D-4070).

### §5.7 — Ujaran malaikat 3:47 (E8) — TETAP TERBUKA

Hitung "malaikat" (case-insensitive) per tafsir per ayat:

| Tafsir | 3:126 | 3:127 | 3:128 | 3:129 | 3:130 | Total |
|---|---|---|---|---|---|---|
| Hamka | 1 | 0 | 0 | 0 | 0 | 1 |
| Mishbah | 4 (blok gabung 123–126) | 0 | 0 | 0 | 0 | 4 |
| Tahlili | 0 | 0 | 0 | 0 | 0 | 0 |
| Jalalayn | 0 | 0 | 0 | 0 | 0 | 0 |
| Mokhtasar | 1 | 0 | 0 | 0 | 0 | 1 |
| Wajiz | 1 | 0 | 0 | 0 | 0 | 1 |

"Jibril" (case-insensitive) = **0 di semua tafsir rentang ini**. **E8 tetap TERBUKA s.d. 3:130** (D-4069). Rincian: Hamka 126 = 1 ("malaikat akan turun" — sabar+takwa → malaikat turun, tentang janji 3:124–125); Mishbah 4 = blok gabung 123–126 ("mereka telah mengalami turunnya malaikat?", "para malaikat jangankan terlibat dalam peperangan, turun pun tidak" — tentang malaikat Uhud/Badar); Mokhtasar 126 = 1 ("pengiriman Malaikat"); Wajiz 126 = 1 ("malaikat yang diturunkan Allah untuk membantu mereka"). **Semua hit menyangkut malaikat 3:124–126, BUKAN tutup ujaran 3:47.**

### §5.8 — Asbab al-nuzul (8 pola — tambah "turunlah ayat")

Kedelapan pola diterapkan pada Hamka, Mishbah, tahlili (equran + surahquran), ringkas/Wajiz, Jalalayn, Mokhtasar: "asbab", "sebab turun", "turun berkenaan dengan", "diturunkanlah ayat ini", "turunnya ayat", "sebab", "diturunkan", **"turunlah ayat" (BARU)**. **Pola ke-8 "turunlah ayat": 0 hit rentang ini.** Dua hit pola yang relevan:

1. **"turunnya ayat" ×1 di Mishbah AYAT 128-129** — "Setelah turunnya ayat ini, Nabi tidak sekalipun mengutuk seseorang dan tidak pula mendoakan yang buruk." — **diadjudikasi BUKAN klaim formal** (kalimat akibat sesudah turunnya ayat — peristiwa, bukan sebab turun; preseden adjudikasi yang sama: Mishbah 122, D-3991). Tetapi **blok yang sama memuat klaim formal**: "Meluruskan sikap Nabi saw. itu ayat ini turun mengingatkan bahwa Tak ada sedikit pun campur tanganmu dalam urusan mereka ini..." — peristiwa Uhud (Hamzah dimutilasi, Nabi mengutuk tokoh musyrik) sebagai sebab turunnya 3:128 — **klaim asbab, TAHAN DRAF**.
2. **"sebab turun" ×1 di Mishbah AYAT 130** — "Peristiwa ini dijadikan oleh sementara ulama sebagai sebab turunnya ayat..." — peristiwa Uṣayrim (ʿAmr ibn ʿUqaisy / Uṣayrim ibn ʿAbd al-Ashhal) sebagai sebab turunnya 3:130 — **klaim asbab, TAHAN DRAF**. Blok yang sama juga memuat al-Qaffal: "Ayat ini turun mengingatkan mereka agar jangan melangkah ke sana" (musyrikin membiayai perang dengan riba) — frasa "ayat ini turun", lihat celah pola di bawah.

**Klaim formal yang TIDAK tertangkap kedelapan pola** (frasa "ayat ini turun" dan "turun ketika" tidak ada dalam set pola — D-4068; diusulkan sebagai bahan pola ke-9/ke-10, §9.2 butir 4):

1. **Mishbah 128-129: "ayat ini turun"** — "Meluruskan sikap Nabi saw. itu ayat ini turun mengingatkan..." (untuk 3:128). Klaim asbab, **TAHAN DRAF** (§11 C).
2. **Jalalayn 3:127: "Ayat berikut ini turun ketika gigi depan Nabi saw. patah dan wajahnya berlumuran darah di waktu perang Uhud..."** — klaim asbab untuk ayat berikut (3:128). **TAHAN DRAF** (§11 C).
3. **Mishbah 130 (al-Qaffal): "Ayat ini turun mengingatkan mereka agar jangan melangkah ke sana"** (untuk 3:130). Klaim asbab, **TAHAN DRAF** (§11 C).

**Narasi implisit (tanpa frasa "turun") — dicatat, bukan klaim formal:** Hamka 3:127 — "Tiba-tiba sesudah Rasulullah memohonkan laknat untuk orang-orang itu, datanglah ayat:" (frasa "datanglah ayat"); Mokhtasar 3:128 — "Tatkala Rasulullah mendoakan agar para pemimpin orang-orang musyrik binasa..., Allah berfirman kepadanya..."; Wajiz 3:128 — "...Rasulullah lalu berdoa kepada Allah agar menghukum sebagian orang kafir, maka Allah menegaskan..."; Wajiz 3:130 — "Kaum kafir membiayai perang... dengan harta yang mereka peroleh dengan cara riba. Oleh karena itu Allah mengingatkan..." — keempatnya menarasikan peristiwa Uhud/riba sebagai latar ayat tanpa menyatakan "turun". Apakah narasi implisit dihitung klaim asbab — **ditanyakan ke koordinator** (§9.2 butir 3).

**Klaim kronologi nuzul (bukan sabab) — dicatat terpisah:** Hamka 3:130 dan tahlili 3:130 — 3:130 adalah ayat "mula-mula/pertama diturunkan tentang haramnya riba" (Baqarah 275–279 termasuk yang terakhir turun) — **TAHAN DRAF** sebagai klaim urutan nuzul, bukan klaim asbab (§9.2 butir 3).

Hit-hit lain adalah pemakaian biasa, BUKAN klaim asbab: Hamka "sebab" (126: 0, 127: 2, 128: 0, 129: 0, 130: 2) semuanya kausal ("Sebab maksud mereka hendak menghancurkan Madinah..."; "Sebab kaum Musliminpun sudah lebih teratur perangnya"; "Itulah sebabnya di dalam ayat disuruh supaya seorang Mu'min takwa..."; "Oleh sebab itu jika riba..."); hit "turun" di Hamka adalah "malaikat akan turun" (126) dan "mula-mula turun"/"terakhir turunnya" (130, kronologi); "diturunkan" = 0 di semua segmen Hamka rentang ini.

Semua asbab tetap TAHAN DRAF sampai verifikasi dari sumber asbab primer (§11 C).

## §6 — Keputusan dan status akhir

| Butir | Status |
|---|---|
| Token | 66 (17/9/12/16/12); kumulatif Surah 3 = 2.196; Juz 4 = 619; total lab = 8.312 + 29 Fatihah |
| Akar baru | 3 (ṭ-r-f, k-b-t, kh-y-b — ketiganya di 3:127); total lab 528 → 531 (521 T, 10 D) |
| Saksi ẓarf baru | 0 nomor baru — *ʿindi* 3:126:14 (N) bukan saksi; tanpa *idh*/*wa-idh*; saksi bebas berikutnya tetap 98 |
| Halaman | 66 berlanjut (dibuka 3:122) |
| Rukuk | 55 BARU (dibuka 3:130) |
| Rubʿ | 26 berlanjut |
| Bimas | GAGAL ke-26; lubang 115 ayat (3:16–130); 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Hamka | 5/5 (12.718 kar; proper ≈ 10.154 kar; segmen 129 memuat blok kutipan 130–136 + derau 922) |
| Mishbah | 5/5 HADIR (126 blok gabung 123–126; 127 blok sendiri; 128–129 blok gabung; 130 blok gabung 130–131 — tidak SEIMBANG penuh) |
| Tahlili | 5/5 (pola Arab tidak muncul; 126 norm-sama; 127/130 selisih transliterasi/kutip/spasi/mojibake) |
| Ringkas | 5/5 (= Wajiz verbatim; F-334 0 8-gram) |
| Jalalayn | 5/5 |
| Mokhtasar | 5/5 |
| D-1472 | 164/164 strong |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah) |
| E8 | TERBUKA s.d. 3:130 |
| Asbab | 3 klaim formal baru TAHAN DRAF (Mishbah 128-129, Jalalayn 127, Mishbah 130); pola ke-8 "turunlah ayat" 0 hit; celah pola "ayat ini turun"/"turun ketika" |
| Nomor D berikutnya | D-4081 |

## §7 — Butir DRAF (D-4006–D-4080, 75 butir)

### §7.1 — Teks dan terjemahan (D-4006–D-4025)

| No. | Butir | Bukti |
|---|---|---|
| D-4006 | Codepoint rentang ini + kumulatif Surah 3 (U+06E2 23 tetap, U+06E6 NAIK 19 → 20, U+0654 24, U+06E5 17, U+06E7 6, U+06ED 1) | §3.2; `analisis-teks-3-126-130-posisi.json` |
| D-4007 | AQC U+06ED 3:127 kata #2 `ṭarafan` | §3.8(b) |
| D-4008 | AQC U+06ED 3:129 kata #15 `ghafūrun` + #16 `raḥīmun` | §3.8(b) |
| D-4009 | AQC U+06ED 3:130 kata #7 `aḍʿāfan` + #8 `muḍāʿafatan` | §3.8(b) |
| D-4010 | AQC 3:126/3:128 identik strict (2/5) | §3.8(b) |
| D-4011 | QC tatweel 3:128 kata #12 `ẓālimūna` (+1) | §3.8(a) |
| D-4012 | QC tatweel 3:129 kata #4 `l-samāwāti` (+1) | §3.8(a) |
| D-4013 | QC tatweel 3:130 kata #1/#7/#8 (+3) | §3.8(a) |
| D-4014 | QC strict 3:126/3:127 identik; total 5 tatweel tambahan; seri Surah 3: 31/130 | §3.8(a) |
| D-4015 | Bimas gagal ke-26 (403 + shell Angular 4.999 byte); lubang 115 ayat (3:16–130) | §3.3–§3.5; `bimas-3-126-attempt.json`, `bimas-quran-3-126-attempt.json`, `bimas-site-3-attempt-126-130.html` |
| D-4016 | Saheeh `<sup>` 0 semua ayat; petik 0 semua ayat; 3:126 berakhir tanda "-" gantung | §3.6, §3.8(d) |
| D-4017 | R33 + pra-2019 `<sup>`/petik (R33: 127/128/130 = 1; pra-2019: 0 sup, 0 petik; pra-2019 3:130 kurung "]" salah ketik "ganda]") | §3.7, §3.8(e) |
| D-4018 | Waqf 3:126 ۗ sesudah kata QAC #9 | §3.1 |
| D-4019 | Waqf 3:127 — tidak ada tanda mandiri | §3.1 |
| D-4020 | Waqf 3:128 — tidak ada tanda mandiri | §3.1 |
| D-4021 | Waqf 3:129 ۚ sesudah kata QAC #7 dan #13 | §3.1 |
| D-4022 | Waqf 3:130 ۖ sesudah kata QAC #8 | §3.1 |
| D-4023 | Halaman 66 berlanjut (126–130) + rukuk 55 BARU (dibuka 3:130) | §3.8(f) |
| D-4024 | Waqf kumulatif 618 (ۖ199/ۗ163/ۚ217/ۙ6/ۘ4/ۛ4/۞25); Surah 3 saja 128 | §3.8(f) |
| D-4025 | Bayna 130: tombol mentah 13 (yā + ayyuhā terpisah), sesudah gabung 12 = QAC | §3.8(c), §4.6 |

### §7.2 — Anotasi (D-4026–D-4042)

| No. | Butir | Bukti |
|---|---|---|
| D-4026 | ʾ-l-h ×5 DRAF (3:126:3, 3:126:15, 3:129:1, 3:129:14, 3:130:10) — A1 TAHAN DRAF | §4.1–§4.2 |
| D-4027 | Akar baru ṭ-r-f (*ṭaraf*, 3:127:2; 11 tulen / 11 kandidat, 0 FP) | §4.3, §4.7 |
| D-4028 | Akar baru k-b-t (*kabata*, 3:127:7; 3 tulen / 56 kandidat, 53 FP) | §4.3, §4.7 |
| D-4029 | Akar baru kh-y-b (*khāba*, 3:127:9; 1 tulen / 1 kandidat — hapax) | §4.3, §4.7 |
| D-4030 | *ʿindi* 3:126:14 (N, genitive noun; akar ʿ-n-d TERVALIDASI) — BUKAN saksi (preseden 3:7:40, 3:37:26) | §4.5 |
| D-4031 | Tidak ada lokus *idh*/*wa-idh* pada rentang ini; aturan maju D-1509/B5 tidak terpicu; saksi bebas tetap 98 | §4.5 |
| D-4032 | Bayna mismatch 3:126:7 (Bayna ṭ-m-ʾ-n quadriliteral vs QAC ṭ-m-n triliteral) | §4.6, §4.7 |
| D-4033 | Bayna.co: 1 mismatch; 0 Bayna-r pada lokus tanpa-akar QAC | §3.8(c), §4.7 |
| D-4034 | QAC 66/66 halaman morfologi berhasil (tanpa kekurangan) | §4.7 |
| D-4035 | q-l-b dua lema (qalb 3:126:8, inqalaba 3:127:8) | §4.2 |
| D-4036 | sh-y-ʾ dua lema (shayʾ 3:128:5, shāʾa 3:129:10/13) | §4.2 |
| D-4037 | gh-f-r dua lema (ghafara 3:129:8, ghafūr 3:129:15) | §4.2 |
| D-4038 | ḍ-ʿ-f dua lema (ḍiʿf 3:130:7, muḍāʿaf 3:130:8) | §4.2 |
| D-4039 | ṭ-m-n BUKAN akar baru (2 hit pola eksak; *iṭmaʾanna* 2:260:15) | §4.4, §4.6 |
| D-4040 | *yāayyuhā* 3:130:1 — QAC 1 token; Bayna 2 tombol digabung | §3.8(c), §4.6 |
| D-4041 | 30 akar berbeda, 34 lema; komposisi 40 berkonten (35 T + 5 D) + 26 fungsi + 0 nama diri | §4.2 |
| D-4042 | r-b-w BUKAN akar baru (6 hit pola eksak; *l-riba* 3:130:6 lema *ribā*) | §4.4, §4.6 |

### §7.3 — Tafsir (D-4043–D-4070)

| No. | Butir | Bukti |
|---|---|---|
| D-4043 | Hamka 3:126 — sabar+takwa+tawakkal; malaikat akan turun; 18 musyrikin tewas tingkat pertama; hal. 920 | §5.1.3 |
| D-4044 | Hamka 3:127 — 18 vs 30 dibunuh Hamzah; Hamzah dimutilasi Hindun; Wahsyi; 70 syuhada; laknat Nabi atas 4 pemuka Quraisy (Ahmad/Bukhari/Tirmidzi/Nasa'i); "datanglah ayat" | §5.1.3, §5.8 |
| D-4045 | Hamka 3:128 — kutuk hanya sekali; Abu Sufyan/Hindun/Wahsyi masuk Islam | §5.1.3 |
| D-4046 | Hamka 3:129 — kekuasaan Ilahi; Khalid/Amru hijrah; Abu Sufyan taubat; Wahsyi bunuh Musailamah | §5.1.3 |
| D-4047 | Hamka 3:130 — ayat riba mula-mula turun; Baqarah 275–279 terakhir turun; Umar; riba nasi'ah Rp.100→200→400; hal. 923–924 | §5.1.3, §5.8 |
| D-4048 | Hamka: segmen 129 memuat blok kutipan ayat 130–136 (1.854 kar, derau berat) + uraian tematik pengantar riba; proper 129 = 2.837 kar | §5.1.1, §5.1.3 |
| D-4049 | Hamka: penanda halaman 922 hanya sebagai derau ("W Oo ) la 922 (131)...") — bukan marker bersih; halaman 920–924 | §5.1.1 |
| D-4050 | Hamka: `(pangkal ayat 126)` = 1 di seluruh berkas (norm 1976147, kutipan silang 3:129 di luar Ali 'Imran) — bukan penanda segmen; D-3902/D-3903 tetap TERBUKA (halaman 901 = 0) | §5.1.1 |
| D-4051 | Mishbah 3:126 memakai blok gabung 123–126 (norm 1.032 kar; tanpa "tiga ribu"/"lima ribu"; malaikat=4) | §5.2.1–§5.2.2 |
| D-4052 | Mishbah AYAT 127 blok sendiri (norm 3.243 kar; derau 22; header 44; proper ≈ 3.177; *ṭaraf* = ujung/pemuka; 70 tewas + 70 tertawan Badar; *auw* = dan) | §5.2.1–§5.2.2 |
| D-4053 | Mishbah AYAT 128-129 blok gabung (norm 3.764 kar; derau 82; header 87; ekor KELOMPOK VII 14; proper ≈ 3.581) | §5.2.1–§5.2.2 |
| D-4054 | Mishbah AYAT 130-131 blok gabung (norm 11.515 kar; derau 123; header 193; proper ≈ 11.199 bersama 131); KELOMPOK VII dibuka di sini (AYAT 130–138) | §5.2.1–§5.2.2 |
| D-4055 | Mishbah pdftotext AYAT 127 = 1, AYAT 130 = 1; AYAT 126/128/129/131 = 0 — pdftotext BUKAN saksi pengganti | §5.2.3 |
| D-4056 | Tahlili 3:126 (kemenangan dari Allah; pemanah turun; dua golongan ragu) | §5.3 |
| D-4057 | Tahlili 3:127 (18 vs Hamzah puluhan; sejarawan; ketetapan hati dari ayat 124–125) | §5.3 |
| D-4058 | Tahlili 3:128 (218 kar — tersingkat; 70 syuhada; Nabi luka-luka) | §5.3 |
| D-4059 | Tahlili 3:129 (613 kar; hak Allah; bibit iman) | §5.3 |
| D-4060 | Tahlili 3:130 (2.549 kar; pertama diturunkan tentang riba; riba nasi'ah/fadl; ar-Razi; 1⁄2 liter beras) | §5.3, §5.8 |
| D-4061 | Tahlili eq vs sq: pola Arab TIDAK muncul (0 kar Arab kedua sumber); selisih transliterasi + kutip + spasi + mojibake "Â½" (eq) vs "1⁄2" (sq) pada 3:130 | §5.3 |
| D-4062 | Jalalayn 3:127 — "Ayat berikut ini turun ketika gigi depan Nabi saw. patah..." — klaim asbab untuk 3:128, TAHAN DRAF | §5.5, §5.8 |
| D-4063 | Jalalayn 3:130 — qiraat *aḍʿāfā* (ada yang memakai alif, ada yang tidak) | §5.5 |
| D-4064 | Mokhtasar 3:128 — doa Nabi sebagai latar (implisit, tanpa frasa "turun") | §5.5, §5.8 |
| D-4065 | Wajiz 3:127 (70 pemimpin tewas, Abu Jahal; 70 tertawan) + Wajiz 3:128 (latar Hamzah/Nabi terluka + doa, implisit) + Wajiz 3:130 (riba sebagai latar, implisit) | §5.5, §5.8 |
| D-4066 | F-334: 0 8-gram bersama ringkas–Mishbah di kelima ayat; status F-334 TIDAK BERUBAH | §5.4 |
| D-4067 | Ringkas = Wajiz verbatim 5/5 (artefak saja: 128 apostrof ʿ ×2; 130 gaya kutip + spasi) | §5.4 |
| D-4068 | Asbab: 8 pola → "turunnya ayat" ×1 (Mishbah 128-129, aftermath — BUKAN klaim formal); "sebab turun" ×1 (Mishbah 130, Uṣayrim — klaim formal); "turunlah ayat" 0 hit; 3 klaim formal TAHAN DRAF + celah pola "ayat ini turun"/"turun ketika" | §5.8 |
| D-4069 | E8 tetap TERBUKA s.d. 3:130 — "malaikat" ci: Hamka 1, Mishbah 4, Mokhtasar 1, Wajiz 1 (semua 3:126, tentang 3:124–126); "Jibril" = 0 | §5.7 |
| D-4070 | Shihab 3:130 (3.084 kar, terpanjang) memuat catatan kaki (1) tentang riba nasi'ah/fadl + tinjauan ekonomi; Shihab 3:128 "orang-orang Mukmin" (janggal — dicatat apa adanya) | §5.6 |

### §7.4 — Validasi (D-4071–D-4080)

| No. | Butir | Bukti |
|---|---|---|
| D-4071 | 3 akar baru; total lab 528 → 531 (521 T, 10 D) | §4.3 |
| D-4072 | Saksi ẓarf: TIDAK ADA nomor baru (ʿindi 3:126:14 N bukan saksi; tanpa *idh*/*wa-idh*); saksi bebas tetap 98 | §4.5 |
| D-4073 | Bimas gagal ke-26; lubang 115 ayat (3:16–130) | §3.4, §6 |
| D-4074 | E8 tetap TERBUKA s.d. 3:130 | §5.7 |
| D-4075 | D-1472 164/164 strong | §5.6 |
| D-4076 | D-1503 tidak berubah (98/773 strip-۞, 97/772 keep-۞); 48 frasa unik (2-kata 20 + 3-kata 28) | §8 |
| D-4077 | Rukuk 55 BARU (dibuka 3:130); halaman 66 berlanjut | §3.8(f) |
| D-4078 | Mishbah 5/5 HADIR (126 blok gabung 123–126; 127 blok sendiri; 128–129 gabung; 130 gabung 130–131) | §5.2 |
| D-4079 | Ringkas = Wajiz verbatim 5/5; F-334 0 8-gram | §5.4 |
| D-4080 | Tahlili eq vs sq: pola Arab tidak muncul (0 kar Arab kedua sumber); 126 norm-sama; 127/130 selisih transliterasi/kutip/spasi/mojibake | §5.3 |

## §8 — Paralelisme (D-1503)

**D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Kelima ayat grup ukuran 1 (tidak ada ayat-identik baru). Frasa unik (kata-murni, 1/1) rentang ini: **48** — 2-kata 20 + 3-kata 28 (3:126 = 11, 3:127 = 12, 3:128 = 13, 3:129 = 3, 3:130 = 9). Tautan terkuat:

- **3:126** ≡ 8:10 — *wa-mā jaʿalahu l-lahu illā bush'rā* 2/2; *jaʿalahu l-lahu* 2/2; *wamā l-naṣru illā min* 2/2; *l-naṣru illā* 3/3 (3:126, 8:10, 8:72); *min ʿindi l-lahi* 17/17 (15 ayat); *l-lahi l-ʿazīzi l-ḥakīmi* 7/7.
- **3:127** ≡ 3:55/8:65/57:15 — *mina alladhīna kafarū* 4/4.
- **3:128** ≡ 3:154 — *mina l-amri shayon* 2/2; *l-amri shayon* 2/2; *yatūba ʿalayhim* 4/4 (3:128, 9:102, 9:106, 33:24); *mina l-amri* 6/6 (5 ayat).
- **3:129** ≡ 2:284/5:18/48:14 — *liman yashāu wayuʿadhibu* 4/4; *yaghfiru liman yashāu* 3/3; *walillahi mā fī* 6/6; *wal-lahu ghafūrun raḥīmun* 13/13.
- **3:130** ≡ 2:189/3:200 — *wa-ittaqū l-laha laʿallakum tufliḥūna* 3/3 (4-kata); *l-laha laʿallakum tufliḥūna* 4/4; *laʿallakum tufliḥūna* 11/11; *yāayyuhā alladhīna āmanū* 89/89.

## §9 — Putusan koordinator

1. **Tiga akar baru — DIKUNCI sebagai TERVALIDASI** — ṭ-r-f, k-b-t, kh-y-b (total lab 528 → **531**; 521 T, 10 D) — **beserta terjemahan lema §4.8** (ṭaraf "ujung / pemuka", kabata "menekan (dengan hina) / menghinakan", khāba "kecewa / pulang dengan tangan hampa"). 0-hit pola eksak diverifikasi ulang koordinator untuk ketiganya (D-4027, D-4028, D-4029).
2. **Saksi ẓarf — DIKUNCI: TIDAK ADA nomor baru.** *ʿindi* 3:126:14 (N, genitive noun; akar ʿ-n-d TERVALIDASI) **bukan saksi** (preseden 3:7:40 dan 3:37:26); tidak ada lokus *idh*/*wa-idh* pada rentang ini; aturan maju D-1509/B5 tidak terpicu; saksi bebas berikutnya **tetap 98** (D-4030, D-4031).
3. **Tiga klaim asbab — TAHAN DRAF — DIKUNCI** — (a) Mishbah 128-129 ("Meluruskan sikap Nabi saw. itu ayat ini turun..." — kutuk Nabi sesudah Hamzah dimutilasi, untuk 3:128); (b) Jalalayn 3:127 ("Ayat berikut ini turun ketika gigi depan Nabi saw. patah..." — untuk 3:128); (c) Mishbah 130 (Uṣayrim sebagai "sebab turunnya ayat" + al-Qaffal "Ayat ini turun mengingatkan mereka..." — untuk 3:130) — sampai verifikasi dari sumber asbab primer (§11 C) (D-4068). **Putusan atas pertanyaan tambahan: (i) narasi implisit tanpa frasa "turun" (Hamka 127 "datanglah ayat", Mokhtasar 128, Wajiz 128, Wajiz 130) BUKAN klaim asbab formal** — menarasikan turunnya ayat sebagai peristiwa tanpa kaitan sebab-akibat (occasion) yang dinyatakan; dicatat sebagai narasi nuzul implisit, tidak masuk daftar asbab. **(ii) klaim kronologi "mula-mula/pertama diturunkan tentang haramnya riba" (Hamka 130, tahlili 130) DIKONFIRMASI sebagai klaim nuzul terpisah, bukan klaim asbab** — dicatat sebagai klaim kronologi nuzul, TAHAN DRAF sampai verifikasi dari sumber tartīb al-nuzūl.
4. **Celah pola asbab — DIPUTUSKAN: tambah keduanya (opsi a).** Pola ke-9 = **"ayat ini turun"**, pola ke-10 = **"turun ketika"** — berlaku mulai rentang 3:131–135; hit baru tetap diadjudikasi manual. Set pola kini **10 frasa**. Pola ke-8 "turunlah ayat" 0 hit rentang ini — tetap berlaku (D-4068).
5. **Bimas gagal ke-26 (lubang 115 ayat, 3:16–130) — TERBUKA, eskalasi ke agen induk — DIKUNCI** (perlu pembacaan langsung Bimas — live browser — untuk 2019/latin/catatan kaki/waqf 3:126–130) (D-4073).
6. **Hamka `(pangkal ayat 126)` = 1 di luar wilayah + halaman 922 hanya derau — TERBUKA — DIKUNCI** (D-4050, D-4049; lanjutan D-3902/D-3903 — celah OCR atau struktur cetakan, belum diputus). Segmen 129 memuat blok kutipan ayat 130–136 (1.854 kar, derau berat) — dicatat sebagai struktur cetakan, bukan kesalahan lab (D-4048).
7. **Mishbah pdftotext AYAT 127 = 1, AYAT 130 = 1; AYAT 126/128/129/131 = 0 — DIKUNCI.** Isi ada di `mishbah2.txt`; pdftotext BUKAN saksi pengganti (D-4055).
8. **Tahlili eq vs sq: pola Arab tidak muncul — DIKUNCI** (0 kar Arab kedua sumber; selisih transliterasi/kutip/spasi + mojibake "Â½" eq vs "1⁄2" sq pada 3:130) — variasi sumber, bukan kesalahan lab (D-4080).
9. **E8 tetap TERBUKA s.d. 3:130 — DIKUNCI** (D-4074).
10. **Mishbah 126–130 berbagi blok gabung (tidak SEIMBANG penuh) — DIKUNCI** sebagai 5/5 HADIR dengan caveat (126 blok gabung 123–126; 128–129 gabung; 130 gabung 130–131) (D-4078).
11. **Bayna mismatch ṭ-m-n vs ṭ-m-ʾ-n (3:126:7) — DIKUNCI** (QAC triliteral ṭ-m-n dipertahankan sebagai standar lab; Bayna quadriliteral dicatat sebagai perbedaan analisis akar) (D-4032).

**Perubahan metode yang berlaku mulai rentang 3:131–135 (diputuskan koordinator 2026-12-01): set pola pencarian asbab diperluas dari 8 menjadi 10 frasa — tambah "ayat ini turun" dan "turun ketika".**

**Catatan tambahan (temuan berlabel, bukan koreksi sepihak): D-4070 — Shihab 3:128 "Dia bebas memberi ampunan kepada mereka karena mereka adalah orang-orang Mukmin"** — frasa "orang-orang Mukmin" janggal dalam konteks ayat (mereka yang zalim); Muntakhab memuat frasa yang sama (D-1472 strong), jadi ini bukan kesalahan salin lab — dicatat apa adanya.

---
*Dossier selesai 2026-12-01. Nomor D berikutnya: D-4081. Saksi ẓarf bebas berikutnya: tetap 98 (tidak ada nomor baru).*
