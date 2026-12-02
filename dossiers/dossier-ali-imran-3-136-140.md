# Dossier Ali 'Imran — QS 3:136–140

**Rentang:** QS 3:136–140 (5 ayat). **Butir DRAF:** D-4156–D-4228 (73 butir, §7).
**Status dossier:** SELESAI, menunggu verifikasi koordinator 2026-12-01.
**Berkas kerja:** `analisis-teks-3-136-140.py` + `analisis-teks-3-136-140.json` / `-posisi.json` (teks), `fetch-3-136-140-qac.py` + `qac-3-136-140/` (67 halaman morfologi) + `parse-qac-3-136-140.py` / `.txt` + `morph-rows-3-136-140.json` (anotasi), `bayna-3-136-140.py` / `.json` / `.txt` (Bayna), `fetch-3-136-140.py` + `qc-3-136-140/` + `aqc-3-{136..140}.json` + `aqc-id-3-{136..140}.json` + `banding-3-136-140.py` / `.txt` (QC/AQC), `analisis-tafsir-3-136-140.py` / `.txt` + `hamka-3-136-140-segments.json` / `.txt` + `mishbah-3-136-140-segments.json` / `.txt` + `surahquran-3-136-140-parsed.json` (tafsir), `verifikasi-akar-baru-3-136-140.py` / `.txt` + `qac-verif-akar-3-136-140/` (akar baru), `paralel-3-136-140.py` / `.txt`.

## Ringkasan eksekutif

- **Rentang: 3:136–140, 5 ayat.** Token: **67** (3:136 = 15; 3:137 = 13; 3:138 = 6; 3:139 = 9; 3:140 = 24). QAC = Quran.com API v4 (kata saja) = Bayna.co (tombol mentah, tanpa gabung apa pun) = Tanzil = 67, selisih 0. **Kumulatif Surah 3 s.d. 3:140 = 2.320 token; Juz 4 s.d. 3:140 = 743 token; total lab 8.436 token + 29 kata Fatihah**. Token spasi mentah 70 − 3 tanda mandiri = 67. 3:140 ayat terpanjang rentang ini (24 token, 227 kar); 3:138 ayat terpendek rentang ini (6 token, 62 kar). Tanda mandiri rentang ini 3 (ۚ×1 di 3:136, ۚ×1 + ۗ×1 di 3:140); 3:137, 3:138, dan 3:139 tanpa tanda waqf mandiri.
- **Teks Arab 5/5 byte-identik Tanzil** (SHA-256 per ayat dihitung programatis dari berkas Tanzil). Syaddah 21, dagger 8, waslah 13, maddah 3, U+06DF 6, U+0654 0, tatweel 0, U+06E2 0, U+06E6 0, U+06E5 1, U+06E7 0, U+06ED 0, U+06D5 0. **Tidak ada codepoint baru vs Surah 2.** **Kumulatif Surah 3: U+06E5 NAIK 17 → 18** (3:140 kata #8 *mithluhu*); U+06E2 tetap 23; U+06E6 tetap 20; U+0654 tetap 24; U+06E7 tetap 6; U+06ED tetap 1. Quran.com `text_uthmani` strict **1/5** (hanya 3:139), 5/5 setelah strip tatweel; seri Surah 3: 33/140. AlQuranCloud `quran-uthmani` **1/5** (hanya 3:139) — **pola BARU: 8 tambahan U+06ED (AQC saja)**, bukan U+06E2. Bayna.co **200**; tombol mentah 15/13/6/9/24 = QAC 5/5, tanpa gabung apa pun.
- **Akar baru: LIMA (s-n-n di 3:137; s-y-r di 3:137; w-h-n di 3:139; q-r-ḥ di 3:140; d-w-l di 3:140). Total akar lab NAIK 532 → 537 (527 TERVALIDASI, 10 DRAF).** Rentang: 41 akar berkonten berbeda, 43 lema (2 akar berlema >1: b-y-n 2 lema, ʾ-m-n 2 lema); lokus DRAF 4 (ʾ-l-h ×2, n-w-s ×2). Komposisi: **48 berkonten (44 T + 4 D) + 19 fungsi + 0 nama diri = 67**. Verifikasi keberadaan: **36/41 akar HIT** pola eksak `| akar |` atas 612 berkas `.md` di `hidden_files`; 5 akar 0-hit diverifikasi jalur 2/3 (pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat §4.7). **k-y-f BUKAN akar baru** — *kayfa* 3:137:10 = fungsi (INTG) mengikuti preseden lab A-2203 (3:6:6; 2:28:1; 2:260:52).
- **Ẓarf: TIDAK ADA saksi baru.** *bayna* 3:140:12 (LOC, berakar b-y-n → berkonten) adalah **lokus baru saksi 72** (*bayna* 3:3:7) — bukan saksi baru. **Tidak ada lokus *idh*/*wa-idh* pada rentang ini** — aturan maju D-1509/B5 (opsi b) tidak terpicu. Saksi bebas berikutnya tetap **99**.
- **Batas mushaf baru: NOL.** Halaman 67 berlanjut (3:136–140 semua halaman 67); rukuk 55 berlanjut (dibuka 3:130); rubʿ 27 berlanjut (dibuka 3:133); juz 4, hizb 7 berlanjut (QC + AQC sepakat). Waqf kumulatif Tanzil s.d. 3:140 = 623 (ۖ199/ۗ165/ۚ219/ۙ6/ۘ4/ۛ4/۞26; delta ۚ+2, ۗ+1).
- **Lubang Bimas berlanjut (kedua puluh delapan kalinya):** API 403 (34 byte, `{"code":403,"message":"Forbidden"}`), shell Angular 4.999 byte (ukuran sama persis dengan lubang ke-13 s.d. ke-27; 4.997 karakter). Terjemahan 2019, latin, catatan kaki, waqf 3:136–140 TIDAK TERSEDIA (kosong, bukan DRAF-dari-payload). Catatan kaki terakhir terverifikasi tetap no. 86 (3:13). Lubang kini 125 ayat (3:16–140).
- **Tafsir 5/5 HADIR — Mishbah 136–140 tidak SEIMBANG penuh (tidak satu pun ayat punya blok sendiri).** Hamka 5/5 (total segmen 12.736 kar; komentar proper formula ≈ 12.038 kar; halaman 931–934), **Mishbah 5/5 hadir** — 136 memakai blok gabung AYAT 135-136 (norm 4.991 kar, bersama 135; KELOMPOK VII AYAT 130–138), 137 dan 138 berbagi blok gabung AYAT 137-138 (norm 4.636 kar), 139 dan 140 berbagi blok gabung AYAT 139-141 (norm 8.224 kar, bersama 141; KELOMPOK VIII dibuka 139), tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5. **Pola equran menghilangkan matn Arab TIDAK MUNCUL rentang ini** (eq 0 vs sq 0 kar Arab di kelima ayat; 3:137 hanya selisih whitespace). **Pola ringkas–Mishbah (F-334): TEMUAN BARU — 3 8-gram bersama di 3:140** (rangkaian 10 kata "Kami pergilirkan di antara manusia agar mereka mendapat pelajaran bahwa") — **DIADJUDIKASI koordinator 2026-12-01: BUKAN sinyal peminjaman (pengecualian kutipan terjemahan); status F-334 TIDAK BERUBAH** (lihat §5.4). **Ringkas = Wajiz verbatim 5/5** (hanya artefak: 3:138 "AL-Quran" vs "AL-Qu'ran"). **D-1472 kini 174/174 strong** (169+5).
- **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi** di 3:47–3:140 (TERBUKA) — "malaikat" (case-insensitive) = **2 hit baru rentang ini, keduanya BUKAN tutup 3:47**: Hamka 3:137 ×1 (malaikat akan datang membantu di Uhud — merujuk 3:123–124) dan Mishbah blok 139–141 ×1 (para malaikat menghadiri kematian syahid — pembahasan *syuhadāʾ* 3:140); "Jibril" (case-insensitive) = **0 di semua tafsir rentang ini**.
- **Asbab baru — SATU klaim formal baru (Jalalayn 3:137).** Kesepuluh pola diterapkan. Jalalayn 3:137: "Ayat ini diturunkan berkenaan dengan kekalahan dalam perang Uhud" — klaim asbab formal baru untuk 3:137, **TAHAN DRAF** sampai verifikasi dari sumber asbab primer (§11 C). Narasi implisit (tanpa frasa "turun"): Hamka 3:139 ("maka datanglah ayat ini" — sesudah Uhud). Hit "turun" di Hamka 3:138 ×2 adalah substring "keturunan" (Jenghis Khan); "sebab-sebab diturunkannya azab" di tahlili 3:137 adalah pemakaian biasa (azab, bukan ayat); semua hit "sebab" lain bersifat kausal biasa. Klaim kronologi baru: tidak ada.
- **Paralelisme: D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Tidak ada ayat-identik baru (kelima ayat grup ukuran 1). Tautan terkuat: 3:136 ≡ 3:87 (*ulāika jazāuhum* 2/2) dan 29:58/39:74 (*ajru l-ʿāmilīna* 3/3); 3:137 ≡ 16:36 (*fasīrū fī l-arḍi* 2/2; *fa-unẓurū kayfa kāna* 4/4); 3:138 ≡ 5:46 (*wahudan wamawʿiẓatun lil-muttaqīna* 2/2); 3:139 ≡ 4:104 (*walā tahinū* 2/2) dan 47:35 (*wa-antumu l-aʿlawna* 2/2); 3:140 ≡ 3:57 (*wa-l-lahu lā yuḥibbu l-ẓālimīna* 2/2). Frasa unik (1/1) rentang ini: **68** — 2-kata 28 + 3-kata 40 (3:136 = 14, 3:137 = 5, 3:138 = 5, 3:139 = 9, 3:140 = 35).
- **73 butir DRAF baru D-4156–D-4228** (§7 sekuensial).

## §1 — Metadata

| Butir | Isi |
|---|---|
| Rentang | QS 3:136–140 (5 ayat) |
| Juz | Juz 4 (dibuka 3:93; s.d. 3:140 = 743 token) |
| Token | 67 (15/13/6/9/24) |
| Kumulatif Surah 3 | 2.320 (2.253 s.d. 3:135 + 67) |
| Kumulatif Juz 4 | 743 (676 s.d. 3:135 + 67) |
| Total lab | 8.436 token + 29 kata Fatihah (8.369 + 67) |
| Akar lab | **537 (527 TERVALIDASI, 10 DRAF)** — NAIK dari 532 (5 akar baru) |
| Akar rentang | 41 berbeda, 43 lema (b-y-n 2 lema, ʾ-m-n 2 lema) |
| Lokus DRAF | 4 (ʾ-l-h ×2, n-w-s ×2) |
| Nama diri | 0 |
| Saksi ẓarf baru | **0 — *bayna* 3:140:12 = lokus baru saksi 72 (bukan saksi baru); bukan *idh*/*wa-idh* (D-1509 tidak terpicu); saksi bebas berikutnya tetap 99** |
| Halaman mushaf | **67 (berlanjut; dibuka 3:133)** — tidak ada halaman baru |
| Rukuk | 55 (berlanjut; dibuka 3:130) |
| Rubʿ / hizb | 27 (berlanjut; dibuka 3:133); hizb 7 |
| Catatan kaki terakhir terverifikasi | no. 86 (3:13) |
| Bimas | GAGAL ke-28 (403 + shell Angular 4.999 byte) — 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Tafsir | Hamka 5/5, **Mishbah 5/5 hadir (136 blok gabung 135–136; 137–138 blok gabung; 139–141 blok gabung — tidak SEIMBANG penuh)**, tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5 |
| F-334 | **TEMUAN BARU: 3 8-gram bersama di 3:140** (DIADJUDIKASI: bukan sinyal peminjaman — pengecualian kutipan terjemahan; status TIDAK BERUBAH); 136–139 tetap 0 |
| D-1472 | **174/174 strong** (169+5) |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah); tidak ada ayat-identik baru |
| Nomor D berikutnya | D-4229 |

## §2 — Standar edisi

Sama seperti dossier 3:131–135 dan seluruh seri Ali 'Imran (standar-korpus.md): teks Arab dari berkas Tanzil Uthmani v1.1 yang diunduh (SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — terverifikasi cocok sesi ini); morfologi QAC Leeds `wordmorphology.jsp` disilang Quran.com API v4 dan Bayna.co; terjemahan Kemenag 2019 dari bacaan langsung Bimas (GAGAL — lubang ke-28, lihat §3.4); Inggris Saheeh International (Quran.com resource 20); transliterasi SKB 1987; tafsir Hamka/Quraish Shihab/Kemenag diringkas kata-kata sendiri; **uraian kosong TIDAK BOLEH diisi dari tafsir lain**; qiraat selain Hafs seluruhnya DRAF; rasm Utsmani lapis utama, imla'i belum diputuskan; klasifikasi ẓarf per lokus dari halaman morfologi QAC; definisi token = token QAC; tanda waqf mandiri bukan token (D-62); **semua nomor lokus memakai penomoran kata QAC, BUKAN penomoran spasi-mentah**. Putusan validasi 2026-12-01 (standar-korpus.md §11) dipatuhi: A1 ʾ-l-h TAHAN DRAF (2 lokus pada rentang ini tetap DRAF, tidak diputus); A2 n-w-s TAHAN DRAF (2 lokus 3:138:3, 3:140:13 tetap DRAF, tidak diputus); A11 cakupan ṣ-l-w (DRAF hanya lema *aṣ-ṣalāh* — tidak ada lokus ṣ-l-w pada rentang ini, tidak terpicu); B1 D-48 tetap KONFLIK; B2 tolak konsolidasi saksi ʿinda (diterapkan sebagai prinsip per-lokus — *bayna* 3:140:12 dihitung sebagai lokus baru saksi 72 yang sudah dikunci, bukan saksi baru; lihat §4.5); B3 terima n-d-y untuk 2:171:12 (tidak ada lokus *nidāʾ* pada rentang ini); B4 *kullamā* TAHAN DRAF untuk 2:87:17/2:100:1 (tidak ada lokus *kullamā* pada rentang ini); B5 D-1509 TAHAN DRAF (tidak ada lokus *idh*/*wa-idh* pada rentang ini — aturan maju opsi b tidak terpicu — lihat §4.5); C semua asbab TAHAN DRAF sampai verifikasi primer (SATU klaim asbab baru pada rentang ini — Jalalayn 3:137 — dicatat dan DITAHAN, lihat §5.8); F4 penilaian koordinator Juz 3 diterima, klausul f-ʾ-y MOOT (tidak ada lokus f-ʾ-y pada rentang ini); F5 F-334 DITERIMA sebagai temuan lab (temuan baru 3 8-gram di 3:140 dicatat dengan nomor D sendiri dan DIADJUDIKASI koordinator 2026-12-01: BUKAN sinyal peminjaman — pengecualian kutipan terjemahan; status F-334 TIDAK BERUBAH, lihat §5.4); E8 ujaran malaikat 3:47 tetap TERBUKA. **Muqaddimah Juz 4 (10.644 kar) sudah tercatat di dossier 3:91–95** (standar-korpus.md §11, catatan koordinator — cetakan Al-Azhar memulai Juz 4 pada 3:92, mushaf standar pada 3:93) — **dirujuk ulang di sini (§5.1.2), jangan hitung ganda**. **Metode yang berlaku:** strong-normalizer D-1472 kupas "?", ’/', ".", '"', "!" di ujung (berulang, bersama spasi); pemeriksaan E8 case-insensitive ("malaikat" DAN "Malaikat"). **Makna lema-lemma dari 7 akar baru 3:101–105 (ʿ-ṣ-m, ḥ-b-l, ṣ-b-ḥ, sh-f-w, ḥ-f-r, n-q-dh, n-k-r) belum diputus** — tidak satu pun muncul pada rentang ini, tidak terpicu. **Metode yang berlaku (diputuskan koordinator 2026-12-01): set pola pencarian asbab = 10 frasa** — "asbab", "sebab turun", "turun berkenaan dengan", "diturunkanlah ayat ini", "turunnya ayat", "sebab", "diturunkan", "turunlah ayat", "ayat ini turun", "turun ketika". Kesepuluh pola diterapkan pada rentang ini (§5.8); hit baru tetap diadjudikasi manual. Narasi implisit tanpa frasa "turun" dicatat sebagai narasi nuzul implisit, bukan klaim asbab formal; klaim kronologi ("mula-mula/pertama diturunkan tentang ...") dicatat sebagai klaim kronologi nuzul, TAHAN DRAF sampai verifikasi dari sumber tartīb al-nuzūl.

## §3 — Teks dan terjemahan

### §3.1 — Teks Arab (Tanzil, verbatim) dan hitungan token

Berkas Tanzil `hidden_files/tanzil/quran-uthmani-txt2.txt` terverifikasi SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (cocok) sebelum ekstraksi. Teks di bawah ini diekstrak programatis dari berkas itu, bukan disalin dari web.

**3:136** — أُو۟لَٰٓئِكَ جَزَآؤُهُم مَّغْفِرَةٌ مِّن رَّبِّهِمْ وَجَنَّٰتٌ تَجْرِى مِن تَحْتِهَا ٱلْأَنْهَٰرُ خَٰلِدِينَ فِيهَا ۚ وَنِعْمَ أَجْرُ ٱلْعَٰمِلِينَ

**3:137** — قَدْ خَلَتْ مِن قَبْلِكُمْ سُنَنٌ فَسِيرُوا۟ فِى ٱلْأَرْضِ فَٱنظُرُوا۟ كَيْفَ كَانَ عَٰقِبَةُ ٱلْمُكَذِّبِينَ

**3:138** — هَٰذَا بَيَانٌ لِّلنَّاسِ وَهُدًى وَمَوْعِظَةٌ لِّلْمُتَّقِينَ

**3:139** — وَلَا تَهِنُوا۟ وَلَا تَحْزَنُوا۟ وَأَنتُمُ ٱلْأَعْلَوْنَ إِن كُنتُم مُّؤْمِنِينَ

**3:140** — إِن يَمْسَسْكُمْ قَرْحٌ فَقَدْ مَسَّ ٱلْقَوْمَ قَرْحٌ مِّثْلُهُۥ ۚ وَتِلْكَ ٱلْأَيَّامُ نُدَاوِلُهَا بَيْنَ ٱلنَّاسِ وَلِيَعْلَمَ ٱللَّهُ ٱلَّذِينَ ءَامَنُوا۟ وَيَتَّخِذَ مِنكُمْ شُهَدَآءَ ۗ وَٱللَّهُ لَا يُحِبُّ ٱلظَّٰلِمِينَ

| Ayat | Token | Karakter | Byte | SHA-256 |
|---|---|---|---|---|
| 3:136 | 15 | 148 | 281 | `9dd081d8ba8ddca94d7505ecfaccf2b2a4b2eae91e68bc01fd738759e0caab11` |
| 3:137 | 13 | 109 | 206 | `ba5de587f13efa5a1280f2b9eea0102411615d3c6a7ee8a7a5257edb4427d9dd` |
| 3:138 | 6 | 62 | 119 | `fd99e3c5ebb2e9c6444ff0129d25684a670fa5174c4cf70898557ee168c4e616` |
| 3:139 | 9 | 81 | 154 | `414550a2d3e7391c09b87a5b1e7d16fa260564d8d1c11f88b2f9fda5d0ac6477` |
| 3:140 | 24 | 227 | 429 | `770ea9d11598dc2f71d6291a10c3d081757a153cc6499436dc3fd14083bb26d5` |

**Total rentang: 67 token** (15 + 13 + 6 + 9 + 24). **Kumulatif Surah 3 s.d. 3:140 = 2.320 token** (2.253 s.d. 3:135 + 67). **Kumulatif Juz 4 s.d. 3:140 = 743 token** (676 s.d. 3:135 + 67). **Total lab = 8.436 token + 29 kata Fatihah** (8.369 + 67). 3:140 ayat terpanjang rentang ini (24 token, 227 kar); 3:138 ayat terpendek rentang ini (6 token, 62 kar). Tanda mandiri rentang ini: 3:136 — ۚ×1 (sesudah kata QAC #12), 3:137 — (tidak ada), 3:138 — (tidak ada), 3:139 — (tidak ada), 3:140 — ۚ×1 (sesudah kata QAC #8), ۗ×1 (sesudah kata QAC #20) — total 3 tanda mandiri.

| Ayat | QAC | Token spasi mentah Tanzil | Tanda mandiri (bukan token) | Selisih QAC vs naif |
|---|---|---|---|---|
| 3:136 | 15 | 16 | 1 (ۚ×1) | 0 |
| 3:137 | 13 | 13 | 0 | 0 |
| 3:138 | 6 | 6 | 0 | 0 |
| 3:139 | 9 | 9 | 0 | 0 |
| 3:140 | 24 | 26 | 2 (ۚ×1, ۗ×1) | 0 |
| **Total** | **67** | **70** | **3** | **0** |

Selisih token spasi mentah (70) vs QAC (67) = 3, sepenuhnya dijelaskan 3 tanda mandiri. QAC = kata berjenis `word` pada array `words` Quran.com API v4 (15/13/6/9/24 — kata berjenis `end` di akhir tiap ayat dikeluarkan, konvensi yang sama seperti rentang sebelumnya); Bayna.co (tombol mentah 15/13/6/9/24 = QAC 5/5 — lihat §3.8; tidak ada senyawa yang perlu digabung). Hitung naif atas seluruh Surah 3 s.d. 3:140: 2.457 token spasi − 133 tanda mandiri − 4 kata basmalah 3:1 (D-2086) = **2.320** — cocok dengan kumulatif (dihitung ulang sesi ini dari berkas Tanzil).

### §3.2 — Syaddah, tatweel, dan codepoint khusus (Tanzil)

**Syaddah 21; dagger-alif 8; waslah 13; maddah 3; sukun bundar U+06DF 6; hamzah-di-atas U+0654 0; tatweel 0; U+06E2 0; U+06E6 0; U+06E5 1; U+06E7 0; U+06ED 0; tanwin fathatan 1, dammatan 7, kasratan 0; sukun U+0652 38.** Per ayat (nomor kata = penomoran QAC — diverifikasi programatis dari berkas Tanzil, `analisis-teks-3-136-140-posisi.json`):

- **3:136** — syaddah 5 (kata QAC #3, #4, #5 ×2, #6), dagger 5 (kata #1, #6, #10, #11, #15), waslah 2 (kata #10, #15), maddah 2 (kata #1, #2), sukun 9 (kata #3, #5, #7, #9, #10 ×2, #13, #14, #15), **U+06DF 1 (kata #1 `ulāika`)**, dammatan 2 (kata #3, #6).
- **3:137** — syaddah 1 (kata #13), dagger 1 (kata #12 `ʿāqibatu`), waslah 3 (kata #8, #9, #13), sukun 8 (kata #1, #2, #4 ×2, #8 ×2, #10, #13), **U+06DF 2 (kata #6 `fasīrū`, kata #9 `fa-unẓurū`)**, dammatan 1 (kata #5).
- **3:138** — syaddah 4 (kata #3 ×2, #6 ×2), dagger 1 (kata #1 `hādhā`), sukun 2 (kata #5, #6), fathatan 1 (kata #4), dammatan 2 (kata #2, #5).
- **3:139** — syaddah 1 (kata #9), waslah 1 (kata #6), sukun 5 (kata #4, #6 ×3, #9), **U+06DF 2 (kata #2 `tahinū`, kata #4 `taḥzanū`)**.
- **3:140** — syaddah 10 (kata #5, #8, #10, #13, #15, #16, #18, #21, #23, #24), dagger 1 (kata #24 `l-ẓālimīna`), waslah 7 (kata #6, #10, #13, #15, #16, #21, #24), maddah 1 (kata #20 `shuhadāa`), sukun 14 (kata #2 ×3, #3, #4, #6 ×2, #7, #8, #9, #10, #12, #14, #19), **U+06DF 1 (kata #17 `āmanū`)**, dammatan 2 (kata #3, #7), **U+06E5 1 (kata #8 `mithluhu`)**.

**Tidak ada codepoint baru vs Surah 2** (himpunan codepoint rentang ini ⊆ himpunan Surah 2 — diverifikasi programatis atas seluruh 6.236 baris Tanzil). U+06D5 di teks Tanzil rentang ini = 0; **U+06D5 = 0 di seluruh berkas Tanzil** (dihitung ulang sesi ini). **Kumulatif Surah 3 s.d. 3:140: U+06E5 NAIK 17 → 18** (3:140 kata #8); **U+06E2 tetap 23; U+06E6 tetap 20; U+0654 tetap 24; U+06E7 tetap 6; U+06ED tetap 1** (tidak satu pun yang berubah). **Tatweel 0 di Tanzil rentang ini** (bandingkan §3.8: Quran.com menambah tatweel di atasnya).

### §3.3 — Transliterasi Latin Bimas — TIDAK TERSEDIA

Medan `latin` API Bimas untuk 3:136–140 **tidak dapat diperoleh sesi ini**: live re-fetch GAGAL (D-4164) dan tidak ada payload tersimpan untuk ayat-ayat ini. **Tidak ada latin yang dikutip di berkas ini.** Jangan isi dari Quran.com atau dari ingatan. Perlu pembacaan langsung ulang (live browser) seperti D-2106.

### §3.4 — Terjemahan Kemenag Edisi Penyempurnaan 2019 — TIDAK TERSEDIA

Medan `translation` API Bimas untuk 3:136–140 **tidak dapat diperoleh sesi ini** (alasan yang sama, D-4164). **Tidak ada terjemahan 2019 yang dikutip di berkas ini — baik verbatim maupun parafrasa.** Perbandingan redaksi §3.7 di bawah ini hanya memuat R33 dan pra-2019; kolom 2019 dikosongkan dengan sengaja dan ditandai TIDAK TERSEDIA. Perlu pembacaan langsung ulang (live browser).

### §3.5 — Catatan kaki Bimas — TIDAK DIKETAHUI

Apakah ada catatan kaki Kemenag di 3:136–140 **tidak diketahui sesi ini** (Bimas tidak terbaca; tidak ada payload). **Jangan tulis "tidak ada catatan kaki"** — itu klaim yang belum terverifikasi. Nomor catatan kaki terakhir yang terverifikasi tetap **no. 86 (3:13)**.

### §3.6 — Terjemahan Inggris — Saheeh International (Quran.com API v4, resource 20)

#### QS 3:136

Those - their reward is forgiveness from their Lord and gardens beneath which rivers flow [in Paradise], wherein they will abide eternally; and excellent is the reward of the [righteous] workers.

#### QS 3:137

Similar situations [as yours] have passed on before you, so proceed throughout the earth and observe how was the end of those who denied.

#### QS 3:138

This [Qur’ān] is a clear statement to [all] the people and a guidance and instruction for those conscious of Allāh.

#### QS 3:139

So do not weaken and do not grieve, and you will be superior if you are [true] believers.

#### QS 3:140

If a wound should touch you - there has already touched the [opposing] people a wound similar to it. And these days [of varying conditions] We alternate among the people so that Allāh may make evident those who believe and [may] take to Himself from among you martyrs - and Allāh does not like the wrongdoers -

`<sup>` pada Saheeh: **0 di kelima ayat**. Petik ganda `"` Saheeh: **0 di kelima ayat**. U+00AD (soft hyphen) = 0 pada kelima Saheeh (diperiksa atas payload JSON mentah). Catatan: Saheeh 3:140 **berakhir dengan tanda strip "-"** ("and Allāh does not like the wrongdoers -" — tanpa titik); Saheeh 3:136–139 berakhir dengan titik ".".

### §3.7 — Perbandingan redaksi: 2019 (TIDAK TERSEDIA) vs Quran.com resource 33 vs pra-2019

Resource 33 (R33) adalah redaksi ketiga, bukan saksi 2019. Teks R33 diambil verbatim dari payload API Quran.com v4; pra-2019 dari AlQuranCloud edisi `id.indonesian`. **Kolom 2019 dikosongkan dengan sengaja (TIDAK TERSEDIA — D-4164).**

- **3:136** — 2019: TIDAK TERSEDIA. / R33: 'Balasan bagi mereka ialah ampunan dari Tuhan mereka dan surga-surga yang mengalir di bawahnya sungai-sungai, mereka kekal di dalamnya. Dan (itulah) sebaik-baik pahala bagi orang-orang yang beramal.' / pra-2019: 'Mereka itu balasannya ialah ampunan dari Tuhan mereka dan surga yang di dalamnya mengalir sungai-sungai, sedang mereka kekal di dalamnya; dan itulah sebaik-baik pahala orang-orang yang beramal.'
- **3:137** — 2019: TIDAK TERSEDIA. / R33: 'Sungguh, telah berlalu sebelum kamu sunah-sunah (Allah),<sup foot_note=135097>1</sup> karena itu berjalanlah kamu ke (segenap penjuru) bumi dan perhatikanlah bagaimana kesudahan orang yang mendustakan (rasul-rasul).' / pra-2019: 'Sesungguhnya telah berlalu sebelum kamu sunnah-sunnah Allah; Karena itu berjalanlah kamu di muka bumi dan perhatikanlah bagaimana akibat orang-orang yang mendustakan (rasul-rasul).'
- **3:138** — 2019: TIDAK TERSEDIA. / R33: 'Inilah (Alquran) suatu keterangan yang jelas untuk semua manusia, dan menjadi petunjuk serta pelajaran bagi orang-orang yang bertakwa.' / pra-2019: '(Al Quran) ini adalah penerangan bagi seluruh manusia, dan petunjuk serta pelajaran bagi orang-orang yang bertakwa.'
- **3:139** — 2019: TIDAK TERSEDIA. / R33: 'Dan janganlah kamu (merasa) lemah, dan jangan (pula) bersedih hati, sebab kamu paling tinggi (derajatnya), jika kamu orang beriman.' / pra-2019: 'Janganlah kamu bersikap lemah, dan janganlah (pula) kamu bersedih hati, padahal kamulah orang-orang yang paling tinggi (derajatnya), jika kamu orang-orang yang beriman.'
- **3:140** — 2019: TIDAK TERSEDIA. / R33: 'Jika kamu (pada perang Uhud) mendapat luka, maka mereka pun (pada perang Badar) mendapat luka yang serupa. Dan masa (kejayaan dan kehancuran) itu, Kami pergilirkan di antara manusia (agar mereka mendapat pelajaran), dan agar Allah membedakan orang-orang yang beriman (dengan orang-orang kafir) dan agar sebagian kamu dijadikan-Nya (gugur sebagai) syuhada. Dan Allah tidak menyukai orang-orang zalim,' / pra-2019: 'Jika kamu (pada perang Uhud) mendapat luka, maka sesungguhnya kaum (kafir) itupun (pada perang Badar) mendapat luka yang serupa. Dan masa (kejayaan dan kehancuran) itu Kami pergilirkan diantara manusia (agar mereka mendapat pelajaran); dan supaya Allah membedakan orang-orang yang beriman (dengan orang-orang kafir) supaya sebagian kamu dijadikan-Nya (gugur sebagai) syuhada'. Dan Allah tidak menyukai orang-orang yang zalim,'

Penanda catatan kaki inline R33: **3:136 = 0, 3:137 = 1, 3:138 = 0, 3:139 = 0, 3:140 = 0**. Petik ganda `"` R33: **0 di kelima ayat**; pra-2019: **0 di kelima ayat**. U+00AD = 0 di semua teks R33 dan pra-2019 rentang ini (diperiksa dari JSON mentah — tidak perlu pembersihan). Catatan redaksi lain: R33 3:140 berakhir koma "," (tanpa titik); pra-2019 3:136 memakai "Mereka itu balasannya ialah" + "surga yang di dalamnya mengalir" + "sedang mereka kekal" + titik-koma (R33: "Balasan bagi mereka ialah" + "surga-surga yang mengalir di bawahnya" + "mereka kekal" + titik); pra-2019 3:137 memakai "Sesungguhnya" + "sunnah-sunnah Allah" + "di muka bumi" + "akibat" (R33: "Sungguh" + "sunah-sunah (Allah)" + "ke (segenap penjuru) bumi" + "kesudahan"); pra-2019 3:138 memakai "(Al Quran) ini adalah penerangan" (R33: "Inilah (Alquran) suatu keterangan yang jelas"); pra-2019 3:139 memakai "bersikap lemah" + "padahal kamulah" + "orang-orang yang beriman" (R33: "(merasa) lemah" + "sebab kamu" + "orang beriman"); pra-2019 3:140 memakai "sesungguhnya kaum (kafir) itupun" + "diantara" + titik-koma + "supaya ... supaya" + "syuhada'" (R33: "mereka pun" + "di antara" + koma + "dan agar ... dan agar" + "syuhada.").

### §3.8 — Quran.com API v4 dan Bayna.co

#### (a) Quran.com `text_uthmani` (teks Arab)

| Ayat | Tanzil (kar) | QC (kar) | Sama strict? | Tatweel QC di atas Tanzil | Catatan |
|---|---|---|---|---|---|
| 3:136 | 148 | 153 | TIDAK | kata #1, #6, #10, #11, #15 | 5 tatweel tambahan; QC total 5 vs Tanzil 0 |
| 3:137 | 109 | 110 | TIDAK | kata #12 | 1 tatweel tambahan; QC total 1 vs Tanzil 0 |
| 3:138 | 62 | 63 | TIDAK | kata #1 | 1 tatweel tambahan; QC total 1 vs Tanzil 0 |
| 3:139 | 81 | 81 | YA | — | identik |
| 3:140 | 227 | 228 | TIDAK | kata #24 | 1 tatweel tambahan; QC total 1 vs Tanzil 0 |
| **Total** | **627** | **635** | **1/5 strict; 5/5 sesudah strip tatweel** | **8** | QC total tatweel 8 vs Tanzil 0 |

Perbandingan ketat (`strip tatweel`): 3:136 = 5 tatweel; 3:137 = 1 tatweel; 3:138 = 1 tatweel; 3:139 = 0; 3:140 = 1 tatweel. Seri Surah 3 hingga 3:140: 33/140 (32/135 + 1/5). Seluruh perbedaan QC vs Tanzil rentang ini adalah tatweel; selain itu byte-identik (diperiksa dari JSON mentah, kata-per-kata). Waqf Quran.com = Tanzil 5/5. `words` array `word` counts = QAC 15/13/6/9/24.

**Analisis tatweel Quran.com vs Tanzil (per kata, dari JSON mentah — `text_uthmani` tingkat ayat vs Tanzil):**

- **3:136** — QC tatweel 5 vs Tanzil 0 (tambahan 5: kata #1 `ulāika` QC `أُو۟لَـٰٓئِكَ`, kata #6 `wajannātun` QC `وَجَنَّـٰتٌ`, kata #10 `l-anhāru` QC `ٱلْأَنْهَـٰرُ`, kata #11 `khālidīna` QC `خَـٰلِدِينَ`, kata #15 `l-ʿāmilīna` QC `ٱلْعَـٰمِلِينَ` — tatweel 1× masing-masing).
- **3:137** — QC tatweel 1 vs Tanzil 0 (tambahan 1: kata #12 `ʿāqibatu` QC `عَـٰقِبَةُ` — tatweel 1×).
- **3:138** — QC tatweel 1 vs Tanzil 0 (tambahan 1: kata #1 `hādhā` QC `هَـٰذَا` — tatweel 1×).
- **3:139** — QC tatweel 0 vs Tanzil 0 (strict-identik).
- **3:140** — QC tatweel 1 vs Tanzil 0 (tambahan 1: kata #24 `l-ẓālimīna` QC `ٱلظَّـٰلِمِينَ` — tatweel 1×).

**Pola:** semua 8 tatweel tambahan QC jatuh pada kata yang mengandung dagger-alif (U+0670) — konsisten dengan pola rentang-rentang sebelumnya (QC menyisipkan tatweel sebelum dagger-alif).

#### (b) AlQuranCloud `quran-uthmani` (teks Arab)

| Ayat | Sama strict? | Selisih vs Tanzil |
|---|---|---|
| 3:136 | TIDAK | **U+06ED ×2** (kata #3 `maghfiratun`, kata #6 `wajannātun` — U+06ED sesudah ḍammatan) |
| 3:137 | TIDAK | **U+06ED ×1** (kata #5 `sunanun` — U+06ED sesudah ḍammatan) |
| 3:138 | TIDAK | **U+06ED ×3** (kata #2 `bayānun`, kata #5 `mawʿiẓatun` — U+06ED sesudah ḍammatan; kata #4 `hudan` — U+06ED sesudah fatḥatan, sebelum alif maksura) |
| 3:139 | YA | identik |
| 3:140 | TIDAK | **U+06ED ×2** (kata #3 `qarḥun`, kata #7 `qarḥun` — U+06ED sesudah ḍammatan) |

**AlQuranCloud `quran-uthmani` 1/5** (hanya 3:139 identik). Waqf AQC = Tanzil 5/5. **Pola AQC U+06ED BARU rentang ini** — berbeda dengan pola U+06E2 pada rentang-rentang sebelumnya (lihat dossier 3:111–115, 3:116–120, 3:121–125, 3:131–135 §3.8): rentang ini 8 tambahan, semuanya U+06ED (tanpa U+06E2); 7 dari 8 jatuh sesudah tanwin ḍamm (ـٌ), 1 jatuh sesudah fatḥatan sebelum alif maksura (3:138 kata #4 `hudan`). U+06ED ini hanya ada di AQC, bukan di Tanzil — kumulatif Tanzil Surah 3 tetap 1 (lihat §3.2).

#### (c) Bayna.co — 200

Tombol mentah: 3:136 = 15, 3:137 = 13, 3:138 = 6, 3:139 = 9, 3:140 = 24. **Tombol mentah = QAC 5/5 tanpa gabung apa pun** (tidak ada pemecahan senyawa *yā-* pada rentang ini; meta "15/13/6/9/24 words" = hitungan tombol mentah). **2 `data-r` mismatch vs QAC** (3:138:3 dan 3:140:13, lihat §4.6); **0 Bayna-r pada lokus tanpa-akar QAC.** Waqf Bayna = Tanzil 5/5.

#### (d) Saheeh International — per ayat

| Ayat | Karakter | `<sup>` | Petik `"` | U+00AD |
|---|---|---|---|---|
| 3:136 | 195 | 0 | 0 | 0 |
| 3:137 | 137 | 0 | 0 | 0 |
| 3:138 | 115 | 0 | 0 | 0 |
| 3:139 | 89 | 0 | 0 | 0 |
| 3:140 | 310 | 0 | 0 | 0 |

#### (e) Quran.com resource 33 (R33) — per ayat

| Ayat | Karakter | `<sup>` | Petik `"` | U+00AD |
|---|---|---|---|---|
| 3:136 | 197 | 0 | 0 | 0 |
| 3:137 | 215 | 1 | 0 | 0 |
| 3:138 | 134 | 0 | 0 | 0 |
| 3:139 | 131 | 0 | 0 | 0 |
| 3:140 | 399 | 0 | 0 | 0 |

#### (f) Batas mushaf

| Batas | Ayat dibuka | Status rentang ini |
|---|---|---|
| Halaman | 67 (dibuka 3:133) | berlanjut (QC `page_number` + AQC `page` sepakat: 67 untuk 3:136–140; rentang sebelumnya halaman 67) |
| Rukuk | 55 (dibuka 3:130) | berlanjut (QC `ruku_number` + AQC `ruku` sepakat: 55 untuk 3:136–140) |
| Rubʿ | 27 (dibuka 3:133) | berlanjut (QC `rub_el_hizb_number` + AQC `hizbQuarter` sepakat: 27 untuk 3:136–140; rentang sebelumnya rubʿ 27) |
| Juz | 4 (dibuka 3:93) | berlanjut |
| Hizb | 7 | berlanjut |

**Waqf kumulatif Tanzil s.d. 3:140 = 623** (ۖ199/ۗ165/ۚ219/ۙ6/ۘ4/ۛ4/۞26; delta rentang ini ۚ+2, ۗ+1). **Surah 3 saja s.d. 3:140 = 133** (ۖ38/ۗ48/ۚ40/۞7).

## §4 — Morfologi dan anotasi

### §4.1 — Tabel morfologi

| Lokus | Kata | Morfologi (QAC) | Akar | Lema | Kelas | Catatan |
|---|---|---|---|---|---|---|
| 3:136:1 | ulāika | DEM | — | — | fungsi | |
| 3:136:2 | jazāuhum | j-z-y | j-z-y | jazāʾ | berkonten (T) | |
| 3:136:3 | maghfiratun | gh-f-r | gh-f-r | maghfirah | berkonten (T) | |
| 3:136:4 | min | min | — | — | fungsi | |
| 3:136:5 | rabbihim | r-b-b | r-b-b | rabb | berkonten (T) | |
| 3:136:6 | wajannātun | j-n-n | j-n-n | jannah | berkonten (T) | |
| 3:136:7 | tajrī | j-r-y | j-r-y | jarā | berkonten (T) | |
| 3:136:8 | min | min | — | — | fungsi | |
| 3:136:9 | taḥtihā | t-ḥ-t | t-ḥ-t | taḥt | berkonten (T) | kata benda (genitif), bukan label LOC — bukan saksi ẓarf |
| 3:136:10 | l-anhāru | n-h-r | n-h-r | nahr | berkonten (T) | |
| 3:136:11 | khālidīna | kh-l-d | kh-l-d | khālid | berkonten (T) | |
| 3:136:12 | fīhā | fī+PRON | — | — | fungsi | |
| 3:136:13 | waniʿma | n-ʿ-m | n-ʿ-m | niʿma | berkonten (T) | |
| 3:136:14 | ajru | ʾ-j-r | ʾ-j-r | ajr | berkonten (T) | |
| 3:136:15 | l-ʿāmilīna | ʿ-m-l | ʿ-m-l | ʿāmil | berkonten (T) | |
| 3:137:1 | qad | CERT | — | — | fungsi | |
| 3:137:2 | khalat | kh-l-w | kh-l-w | khalā | berkonten (T) | |
| 3:137:3 | min | min | — | — | fungsi | |
| 3:137:4 | qablikum | q-b-l | q-b-l | qabl | berkonten (T) | kata benda (genitif), bukan label LOC — bukan saksi ẓarf |
| 3:137:5 | sunanun | s-n-n | s-n-n | sunan | berkonten (T) | **akar BARU** |
| 3:137:6 | fasīrū | s-y-r | s-y-r | sāra | berkonten (T) | **akar BARU** |
| 3:137:7 | fī | fī | — | — | fungsi | |
| 3:137:8 | l-arḍi | ʾ-r-ḍ | ʾ-r-ḍ | arḍ | berkonten (T) | |
| 3:137:9 | fa-unẓurū | n-ẓ-r | n-ẓ-r | naẓara | berkonten (T) | |
| 3:137:10 | kayfa | INTG | — | — | fungsi | **k-y-f BUKAN akar** — fungsi per preseden A-2203 |
| 3:137:11 | kāna | k-w-n | k-w-n | kāna | berkonten (T) | |
| 3:137:12 | ʿāqibatu | ʿ-q-b | ʿ-q-b | ʿāqibah | berkonten (T) | |
| 3:137:13 | l-mukadhibīna | k-dh-b | k-dh-b | mukadhib | berkonten (T) | |
| 3:138:1 | hādhā | DEM | — | — | fungsi | |
| 3:138:2 | bayānun | b-y-n | b-y-n | bayān | berkonten (T) | |
| 3:138:3 | lilnnāsi | n-w-s | n-w-s | nās | berkonten (**D**) | DRAF — A2 |
| 3:138:4 | wahudan | h-d-y | h-d-y | hudan | berkonten (T) | |
| 3:138:5 | wamawʿiẓatun | w-ʿ-ẓ | w-ʿ-ẓ | mawʿiẓah | berkonten (T) | |
| 3:138:6 | lil-muttaqīna | w-q-y | w-q-y | muttaqī | berkonten (T) | |
| 3:139:1 | walā | wa+lā | — | — | fungsi | |
| 3:139:2 | tahinū | w-h-n | w-h-n | wahana | berkonten (T) | **akar BARU** |
| 3:139:3 | walā | wa+lā | — | — | fungsi | |
| 3:139:4 | taḥzanū | ḥ-z-n | ḥ-z-n | ḥazina | berkonten (T) | |
| 3:139:5 | wa-antumu | wa+PRON | — | — | fungsi | |
| 3:139:6 | l-aʿlawna | ʿ-l-w | ʿ-l-w | aʿlā | berkonten (T) | |
| 3:139:7 | in | COND | — | — | fungsi | |
| 3:139:8 | kuntum | k-w-n | k-w-n | kāna | berkonten (T) | |
| 3:139:9 | mu'minīna | ʾ-m-n | ʾ-m-n | mu'min | berkonten (T) | |
| 3:140:1 | in | COND | — | — | fungsi | |
| 3:140:2 | yamsaskum | m-s-s | m-s-s | massa | berkonten (T) | **akar BARU** |
| 3:140:3 | qarḥun | q-r-ḥ | q-r-ḥ | qarḥ | berkonten (T) | **akar BARU** |
| 3:140:4 | faqad | fa+qad | — | — | fungsi | |
| 3:140:5 | massa | m-s-s | m-s-s | massa | berkonten (T) | |
| 3:140:6 | l-qawma | q-w-m | q-w-m | qawm | berkonten (T) | |
| 3:140:7 | qarḥun | q-r-ḥ | q-r-ḥ | qarḥ | berkonten (T) | |
| 3:140:8 | mith'luhu | m-th-l | m-th-l | mithl | berkonten (T) | |
| 3:140:9 | watil'ka | wa+DEM | — | — | fungsi | |
| 3:140:10 | l-ayāmu | y-w-m | y-w-m | yawm | berkonten (T) | |
| 3:140:11 | nudāwiluhā | d-w-l | d-w-l | dāwala | berkonten (T) | **akar BARU** |
| 3:140:12 | bayna | b-y-n | b-y-n | bayna | berkonten (T) | **lokus baru saksi 72** — LOC, berakar — lihat §4.5 |
| 3:140:13 | l-nāsi | n-w-s | n-w-s | nās | berkonten (**D**) | DRAF — A2 |
| 3:140:14 | waliyaʿlama | ʿ-l-m | ʿ-l-m | ʿalima | berkonten (T) | |
| 3:140:15 | l-lahu | ʾ-l-h | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:140:16 | alladhīna | REL | — | — | fungsi | |
| 3:140:17 | āmanū | ʾ-m-n | ʾ-m-n | āmana | berkonten (T) | |
| 3:140:18 | wayattakhidha | ʾ-kh-dh | ʾ-kh-dh | ittakhadha | berkonten (T) | |
| 3:140:19 | minkum | min+PRON | — | — | fungsi | |
| 3:140:20 | shuhadāa | sh-h-d | sh-h-d | shahīd | berkonten (T) | |
| 3:140:21 | wal-lahu | ʾ-l-h | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:140:22 | lā | NEG | — | — | fungsi | |
| 3:140:23 | yuḥibbu | ḥ-b-b | ḥ-b-b | aḥabba | berkonten (T) | |
| 3:140:24 | l-ẓālimīna | ẓ-l-m | ẓ-l-m | ẓālim | berkonten (T) | |

Transliterasi per lokus menurut QAC; transliterasi lengkap ada di `parse-qac-3-136-140.txt` dan `morph-rows-3-136-140.json`.

### §4.2 — Komposisi dan status

- **Total: 67 lokus = 48 berkonten + 19 fungsi + 0 nama diri.** Berkonten: 44 TERVALIDASI + 4 DRAF (ʾ-l-h ×2: 3:140:15, 3:140:21; n-w-s ×2: 3:138:3, 3:140:13). Per ayat: 3:136 — 11 berkonten (11 T) + 4 fungsi; 3:137 — 9 berkonten (9 T) + 4 fungsi; 3:138 — 5 berkonten (4 T + 1 D) + 1 fungsi; 3:139 — 5 berkonten (5 T) + 4 fungsi; 3:140 — 18 berkonten (15 T + 3 D) + 6 fungsi.
- **41 akar berkonten berbeda, 43 lema** — 2 akar berlema >1 pada rentang ini (b-y-n: *bayān* 3:138:2, *bayna* 3:140:12; ʾ-m-n: *muʾmin* 3:139:9, *āmana* 3:140:17). Urutan kemunculan pertama: j-z-y *jazāʾ*, gh-f-r *maghfirah*, r-b-b *rabb*, j-n-n *jannah*, j-r-y *jarā*, t-ḥ-t *taḥt*, n-h-r *nahr*, kh-l-d *khālid*, n-ʿ-m *niʿma*, ʾ-j-r *ajr*, ʿ-m-l *ʿāmil*, kh-l-w *khalā*, q-b-l *qabl*, s-n-n *sunan* (BARU), s-y-r *sāra* (BARU), ʾ-r-ḍ *arḍ*, n-ẓ-r *naẓara*, k-w-n *kāna*, ʿ-q-b *ʿāqibah*, k-dh-b *mukadhib*, b-y-n *bayān*, n-w-s *nās* (D), h-d-y *hudan*, w-ʿ-ẓ *mawʿiẓah*, w-q-y *muttaqī*, w-h-n *wahana* (BARU), ḥ-z-n *ḥazina*, ʿ-l-w *aʿlā*, ʾ-m-n *muʾmin*, m-s-s *massa* (BARU), q-r-ḥ *qarḥ* (BARU), q-w-m *qawm*, m-th-l *mithl*, y-w-m *yawm*, d-w-l *dāwala* (BARU), ʿ-l-m *ʿalima*, ʾ-l-h *Allāh* (D), ʾ-kh-dh *ittakhadha*, sh-h-d *shahīd*, ḥ-b-b *aḥabba*, ẓ-l-m *ẓālim*.
- **Nama diri: 0** pada rentang ini.
- **Akar DRAF (4 lokus, 2 akar): ʾ-l-h ×2** — 3:140:15, 3:140:21 (A1, TAHAN DRAF); **n-w-s ×2** — 3:138:3, 3:140:13 (A2, TAHAN DRAF).

### §4.3 — Akar baru

**LIMA akar baru pada rentang ini** (pola eksak `| akar |` atas 612 berkas `.md` di `hidden_files` = 0 hit; verifikasi jalur 2/3 — pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat §4.7):

| Akar | Lema | Lokus pertama | Jumlah kejadian di Tanzil | Bukti (QAC + Tanzil-wide) |
|---|---|---|---|---|
| s-n-n | sunan | 3:137:5 | banyak (sunnah/sunan/sinn) | QAC-verif 4:26:6, 5:45:13, 8:38:15 — lihat §4.7 |
| s-y-r | sāra | 3:137:6 | banyak (sīrū/yasīrū) | QAC-verif 6:11:2, 12:109:13; FP 4:30:13 = y-s-r — lihat §4.7 |
| w-h-n | wahana | 3:139:2 | banyak (wahana/wahn) | QAC-verif 19:4:4, 31:14:6, 3:146:9 — lihat §4.7 |
| q-r-ḥ | qarḥ | 3:140:3 | 3 | 3 kandidat, 3 tulen (3:140:3, 3:140:7, 3:172:9) — lihat §4.7 |
| d-w-l | dāwala | 3:140:11 | 2 | 2 kandidat, 2 tulen (3:140:11, 59:7:20) — lihat §4.7 |

**Total akar lab NAIK 532 → 537 (527 TERVALIDASI, 10 DRAF).** Daftar 10 DRAF lab TIDAK berubah. Kelima akar baru diusulkan TERVALIDASI (§9 butir 1) — klasifikasi QAC di lokus pertama terverifikasi, dan klasifikasi Tanzil-wide kata-per-kata memakai morfologi QAC (lihat §4.7).

### §4.4 — Akar yang sudah ada

36 dari 41 akar rentang ini sudah ada di lab (pola eksak `| akar |` atas 612 berkas `.md` = ≥1 hit, tidak dihitung ulang): j-z-y (16), gh-f-r (71), r-b-b (217), j-n-n (23), j-r-y (12), t-ḥ-t (13), n-h-r (34), kh-l-d (33), n-ʿ-m (36), ʾ-j-r (24), ʿ-m-l (108), kh-l-w (21), q-b-l (104), ʾ-r-ḍ (74), n-ẓ-r (40), k-w-n (303), ʿ-q-b (17), k-dh-b (24), b-y-n (191), n-w-s (162), h-d-y (120), w-ʿ-ẓ (18), w-q-y (132), ḥ-z-n (21), ʿ-l-w (11), ʾ-m-n (287), q-w-m (145), m-th-l (82), y-w-m (117), ʿ-l-m (370), ʾ-l-h (677), ʾ-kh-dh (103), sh-h-d (78), ḥ-b-b (65), ẓ-l-m (114) — seluruhnya TERVALIDASI (kecuali ʾ-l-h, n-w-s — keduanya DRAF warisan). Hit terkecil yang HIT: ʿ-l-w 11, j-r-y 12, t-ḥ-t 13 — ketiganya pencatatan akar lab yang sah dari dossier-dossier lama (bukan akar baru).

### §4.5 — Saksi ẓarf: TIDAK ADA saksi baru — *bayna* 3:140:12 = lokus baru saksi 72

| Lokus | Bentuk | Label QAC | Akar | Perlakuan |
|---|---|---|---|---|
| 3:140:12 | *bayna* | LOC — accusative location adverb (ظرف مكان) | b-y-n | **lokus baru saksi 72** (berkonten) — bukan saksi baru |

**Alasan:** klasifikasi mengikuti label QAC — *bayna* 3:140:12 dilabel "location adverb" (LOC), berakar b-y-n → berkonten. Saksi *bayna* sudah dikunci sejak lama: **saksi 72 = *bayna* 3:3:7**; preseden lokus baru: *bayna* 3:13:19 (D-2279), *baynahum* 3:19:18 (D-2360), *baynahum* 3:23:14, *baynahā/wa-baynahu* 3:30:17–18, *bayna* 3:50:3 — semuanya dihitung sebagai lokus baru saksi 72, bukan saksi baru. **Tidak ada lokus *idh*/*wa-idh* pada rentang ini** — aturan maju D-1509/B5 (opsi b — lokus *idh* murni berikutnya melekat pada saksi 74; *wa-idh* tetap tanpa nomor) **tidak terpicu**. **Saksi bebas berikutnya tetap 99.** Dua lokus lain yang menyerupai ẓarf tetapi BUKAN saksi: *taḥtihā* 3:136:9 (QAC: kata benda genitif, bukan LOC) dan *qablikum* 3:137:4 (QAC: kata benda genitif, bukan LOC) — keduanya berkonten dengan akarnya masing-masing, bukan lokus ẓarf.

### §4.6 — Catatan akar dan nama diri

- **Bayna mismatch n-w-s vs ʾ-n-s ×2** (D-4185). Bayna.co memberi `data-r='أنس'` (ʾ-n-s) pada *l-nāsi* di 3:138:3 dan 3:140:13, sedangkan QAC memberi akar n-w-s. Ini dua-satunya mismatch Bayna vs QAC rentang ini (2 dari 67 lokus). Preseden yang sama: 3:110:5 *lilnnāsi* dan 3:134:10 *l-nāsi* — Bayna ʾ-n-s vs QAC n-w-s (dossier 3:106–110 dan 3:131–135). Standar lab adalah morfologi QAC Leeds (`wordmorphology.jsp`); klasifikasi QAC dipertahankan (n-w-s tetap DRAF per A2) dan mismatch dicatat — lihat §9 butir 11.
- **ʾ-l-h — dua lokus DRAF** (3:140:15, 3:140:21) — TAHAN DRAF sesuai A1 (D-4176).
- **n-w-s — dua lokus DRAF** (3:138:3, 3:140:13) — TAHAN DRAF sesuai A2 (D-4177).
- **k-y-f BUKAN akar** (D-4183). *kayfa* 3:137:10 dilabel QAC INTG (interrogative noun) dan halaman morfologi menyatakan akar k-y-f, tetapi lab mengklasifikasikan sebagai **fungsi** mengikuti preseden A-2203 (*kayfa* 3:6:6 = fungsi; preseden 2:28:1, 2:260:52). Pencarian bebas atas `k-y-f` di seluruh berkas `.md` = 0 hit; pencarian bebas "kayfa" hanya menemukan klasifikasi fungsi yang sama (anotasi 3:6–10, dossier 2:26–30, 2:258–262). Dengan demikian k-y-f TIDAK dihitung sebagai akar lab — total akar baru rentang ini tetap 5, bukan 6.
- **m-s-s — dua lokus, satu lema *massa*** (3:140:2, 3:140:5) — satu akar (TERVALIDASI).
- **q-r-ḥ — dua lokus, satu lema *qarḥ*** (3:140:3, 3:140:7) — satu akar (TERVALIDASI).
- **k-w-n — dua lokus, satu lema *kāna*** (3:137:11, 3:140:8 *kuntum*) — satu akar (TERVALIDASI).
- **Bayna.co: tombol mentah = QAC 5/5 tanpa gabung** — tidak ada senyawa *yā-* pada rentang ini.

### §4.7 — Verifikasi akar baru

Metode: **verifikasi jalur 2/3** (pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat `verifikasi-akar-baru-3-136-140.py` / `.txt`). Peta karakter-karakter akar (setelah normalisasi *alif*/*hamzah*/*tāʾ marbūṭah* dan strip diacritics) digunakan untuk menghitung kandidat; tiap kandidat diklasifikasi **tulen/FP** dari morfologi QAC (bukan dari heuristik huruf). Klasifikasi QAC atas lokus-lokus di luar rentang ini diverifikasi langsung dari halaman `wordmorphology.jsp` (`qac-verif-akar-3-136-140/`):

- **s-n-n** — *sunanun* 3:137:5; 142 kandidat subsekuens (heuristik longgar — sebagian besar FP seperti *layamassanna*, *sananzuru*). Tulen terverifikasi QAC = s-n-n: 4:26:6 *sunana*, 5:45:13 *al-sinn* (gigi), 8:38:15 *sunnatu*. FP terverifikasi: 2:259:42 *yatasannah* — QAC = **s-n-h**, bukan s-n-n.
- **s-y-r** — *fasīrū* 3:137:6; 86 kandidat. Tulen terverifikasi QAC = s-y-r: 6:11:2 *sīrū*, 12:109:13 *yasīrū*. FP terverifikasi: 4:30:13 *yasīran* — QAC = **y-s-r** (mudah), bukan s-y-r.
- **w-h-n** — *tahinū* 3:139:2; 134 kandidat (sebagian besar FP: *-hunnā* "mereka [pr]" seperti 2:187:25 *bāshirūhunna* — subsekuens و-ه-ن dari ḍamīr + *nūn* jamak). Tulen terverifikasi QAC = w-h-n: 19:4:4 *wahana*, 31:14:6 *wahnan*, 3:146:9 *wahanū* (dalam Surah 3, di depan).
- **q-r-ḥ** — *qarḥun* 3:140:3; **3 kandidat, 3 tulen, 0 FP**: 3:140:3, 3:140:7 (rentang ini), 3:172:9 *al-qarḥu* (QAC = q-r-ḥ, diverifikasi langsung).
- **d-w-l** — *nudāwiluhā* 3:140:11; **2 kandidat, 2 tulen, 0 FP**: 3:140:11 (rentang ini), 59:7:20 *dawlatan* (QAC = d-w-l, diverifikasi langsung).

**QAC 67/67 halaman morfologi berhasil di-fetch tanpa kekurangan** (lengkap tanpa head/tokenline hilang — D-4187). **Bayna.co: 2 `data-r` mismatch vs QAC** (3:138:3, 3:140:13, lihat §4.6); **0 Bayna-r pada lokus tanpa-akar QAC** (D-4186).

### §4.8 — Terjemahan lema (DIKUNCI koordinator 2026-12-01)

| Akar | Lema | Terjemahan |
|---|---|---|
| s-n-n | sunan | sunah-sunah (Allah) / ketentuan-ketentuan (Allah) |
| s-y-r | sāra | berjalan / mengembara |
| w-h-n | wahana | (merasa) lemah |
| q-r-ḥ | qarḥ | luka |
| d-w-l | dāwala | mempergilirkan |

Terjemahan lema di atas **DIKUNCI koordinator 2026-12-01** (lihat §9 butir 1).

## §5 — Tafsir

### §5.1 — Hamka (Tafsir Al-Azhar), 5/5

#### §5.1.1 — Batas segmen dan ukuran

| Ayat | Offset norm (hamka02.txt) | Panjang segmen | Ekor kutipan | Komentar proper (formula) | Halaman (inferensi DRAF) |
|---|---|---|---|---|---|
| 3:136 | 612627–614740 | 2.112 kar | 157 kar | 1.955 kar | 929–931 |
| 3:137 | 614740–616585 | 1.844 kar | 93 kar | 1.717 kar | 931 |
| 3:138 | 616585–622602 | 6.016 kar | 126 kar | 5.837 kar | 931–933 |
| 3:139 | 622602–623314 | 711 kar | 101 kar | 610 kar | 933 |
| 3:140 | 623314–625368 | 2.053 kar | 115 kar | 1.919 kar | 933–934 |
| **Total** | | **12.736 kar** | **592 kar** | **≈ 12.038 kar** | |

Header halaman dalam segmen: 106 kar (4 penanda halaman: "Surat Ali Imran (Ayat 137-138) 931" 34 kar, "932 Tafsir Al-Azhar" 19 kar, "Surat Ali Imran (Ayat 139-141) 933" 34 kar, "934 Tafsir Al-Azhar" 19 kar). Arab chars = 0 di kelima segmen (diperiksa programatis). Penanda batas segmen: `(pangkal ayat 136)` di 612627, `(ayat 137)` di 614740, `(ayat 138)` di 616585, `(ayat 139)` di 622602, `(pangkal ayat 140)` di 623314, `(ayat 141)` di 625368. **Tidak ada penanda `(ayat 136)`, `(pangkal ayat 137)`, `(pangkal ayat 138)`, `(pangkal ayat 139)`, `(ayat 140)`, `(pangkal ayat 141)` di wilayah ini.** **`(pangkal ayat 136)` = 2 di SELURUH `hamka02.txt`** — satu di norm 612627 (pembuka segmen 136) dan satu di norm 2028987, kutipan silang QS 4:136 di pembahasan lain ("Wahai orang-orang yang beriman! Percayalah kepada Allah dan RasulNya." (pangkal ayat 136)) — **bukan penanda segmen Ali 'Imran** (D-4199). **Penanda halaman 901 = 0 di SELURUH berkas** (D-3902/D-3903 tetap TERBUKA). **"930" sebagai penanda halaman = 0 di wilayah ini** (3 kemunculan "930" di seluruh berkas adalah angka di dalam teks, bukan penanda halaman). Halaman pada rentang ini 929–934 (penanda 929 di norm 611486 di dalam segmen 135; penanda 934 di norm 623348 di dalam segmen 140). Inferensi halaman per ayat di atas adalah DRAF (dari posisi penanda halaman dalam teks).

**Caveat segmen 136 (D-4194):** angka proper formula 1.955 kar untuk 3:136 **melebih-lebihkan komentar atas 136 sendiri**. Segmen 136 memuat blok kutipan tengah sepanjang **≈ 1.204 kar** (norm 613284–614488) berisi terjemahan ayat 137–141 yang dicetak bersama (dengan derau OCR berat) — bukan komentar atas 136. Komentar 136 yang sebenarnya ≈ **751 kar** (657 kar pembuka + 94 kar pengantar "Sekarang kembali lagi..." sebelum ekor kutipan 137). Pengantar "Sekarang kembali lagi kepada peringatan tentang kejadian yang sedih dalam peperangan Uhud itu" beserta kutipan 137 (ekor 157 kar) secara isi adalah pembuka komentar 137 yang tercetak sebelum penanda `(ayat 137)`.

#### §5.1.2 — Muqaddimah Juz 4

Muqaddimah Juz 4 (10.644 kar) sudah tercatat di dossier 3:91–95 — **dirujuk ulang di sini, jangan hitung ganda**.

#### §5.1.3 — Ringkasan isi (kata-kata sendiri)

**3:136 (komentar murni ≈ 751 kar).** Semakin tinggi derajat iman seseorang, semakin banyaklah dia memohon ampun dari Tuhannya, insaf akan kelemahan dirinya, memperbanyak amal baik, dan mengurangi sampai habis perbuatan salah yang disengaja. Moga-moga Tuhan memberi ampun dan surga pun tersedia: "Alangkah eloknya balasan bagi orang-orang yang beramal." Balasan Tuhan itulah yang senantiasa diharapkan tiap orang beriman — sebab iman tentulah menimbulkan amal, dan amal itu mempertinggi mutunya, sehingga di dalam hidup yang pendek ini tidak pernah terjadi pengangguran.

**3:137 (1.717 kar proper).** Dalam ayat-ayat yang telah lalu Tuhan menerangkan, kalau sekiranya mereka berpegang teguh pada sabar, takwa dan tawakkal, malaikat pun akan datang membantu. Tetapi antara mereka ada yang mengharapkan semata-mata rampasan perang, lalu meninggalkan ketaatan kepada Rasulullah, sehingga Rasul sendiri nyaris mati dibunuh musuh dan telah luka. Ini diulangi lagi memperingatkannya sekarang: kehidupan manusia dari zaman purbakala telah meninggalkan contoh-contoh atau jejak-jejak yang dapat dijadikan pemikiran. Ada bangsa yang menang dan ada yang kalah. Menang dan kalah suatu perjuangan tidaklah bersangkut dengan benar dan salahnya suatu pendirian atau cita-cita. Tuhan mempunyai Sunnah atau undang-undang terhadap sebarang hal. Orang berpendirian benar mungkin dikalahkan oleh orang berpendirian salah — oleh karena yang berpendirian salah itu mempunyai siasat perang yang amat teratur. Oleh sebab itu di samping pendirian yang benar, hendaklah mempunyai pula siasat pertempuran yang betul — orang sekarang menyebutnya taktik yang betul, strategi yang betul, dan ideologi yang benar. Kalau ideologi saja benar padahal taktik/strateginya tidak betul, ideologi itu pun akan kalah. Hal seperti ini selalu berlaku dalam sejarah umat manusia. Maka di samping mempelajari sejarah, ayat ini menganjurkan mengembara dan melihat — membaca sejarah saja tidaklah cukup. Pergilah ke negeri lain, lihat bekas-bekas bangsa yang menang atau yang kalah, lalu tengoklah akibat orang-orang yang mendustakan undang-undang Tuhan mengenai perjuangan itu. Ekor segmen mengutip 3:138 (93 kar).

**3:138 (5.837 kar proper — segmen terpanjang rentang ini).** Mempelajari sejarah umat-umat yang dahulu dan melihat bekasnya dengan melawat mengembara akan memperoleh penjelasan, petunjuk dan pengajaran; ilmu bertambah-tambah tentang perjuangan hidup manusia. Ayat ini menganjurkan mengetahui ilmu-ilmu yang amat penting: pertama Sejarah; kedua ilmu bekas peninggalan kuno; ketiga ilmu siasat perang; keempat ilmu siasat mengendalikan negara. Contoh-contoh sejarah: penyerbuan Iskandar Macedonia dari Barat ke Timur — mengapa Iskandar dengan tentara tidak cukup 100.000 orang dapat mengalahkan tentara Darius Raja Persia yang hampir setengah juta? Sebab tentara Iskandar enteng, sigap dan lincah, berdisiplin teguh dan cekatan; sedang tentara Darius berat oleh pakaian dan perhiasan, hanya menggantungkan kekuatan kepada banyak bilangan. Mengapa Octavianus dapat mengalahkan Anthonius ketika merebut kuasa atas lembah Nil? Karena kecongkakan Anthonius — kemenangan-kemenangan yang lalu dan pelukan Cleopatra membuatnya lupakan daratan; bangsanya sendiri sudah bosan kepadanya sebab dibawanya bertualang untuk kepentingan pribadi. Dalam perjuangan Islam di Spanyol (Andalusia), "Pertempuran di Thibrinah": tentara Islam datang dengan baju-baju sutera warna-warni, sedang tentara Kristen datang dengan baju besi dan ketopong besi — tentara Islam kalah secara menyolok; seorang penyair menyambut dengan ejekan: "Mereka pergi ke medan perang berbaju besi: dan kamu memakai perhiasan sutera, aneka warna. Alangkah indahnya kamu dan alangkah jeleknya mereka itu." Hal serupa terjadi akhir abad 7 Hijriyah sesudah jatuhnya Baghdad: bangsa Tartar hendak menyerbu Mesir; penduduk Syam ketakutan; ulama besar Taqiyuddin Ibnu Taimiyah berkata di hadapan orang-orang besar Mesir bahwa tentara Tartar pasti kalah dan Islam pasti menang kembali — dan beliau sendiri ikut berperang. Ada yang menegur: jangan katakan pasti, katakan saja insya Allah; beliau menjawab lebih tegas: "Insya Allah yang pasti, bukan Insya Allah yang ragu." Ternyata memang kalah tentara Mongol Tartar keturunan Jenghis Khan dan Hulagu Khan itu. Ditanya mengapa meramal sepasti itu, beliau menjawab: keberanian tentara Mongol telah habis hilang, hanya tinggal nama — sebab mereka telah dikalahkan lebih dahulu oleh kehidupan mewah; orang yang dipukau oleh kemewahan tidak akan menang berperang. Setelah memperhatikan sejarah-sejarah ini teringat pula bagaimana tentara Belanda mundur dan tidak melawan sama sekali ketika tentara Jepang masuk ke Indonesia — bagaimana akan menang, kalau serdadu-serdadu Belanda sendiri yang ikut berperang ingin membawa lemari pendingin makanan yang ada di rumahnya ke medan perang? Maka ayat ini berlaku menjadi pedoman selamanya dalam menilai kenaikan suatu umat ataupun kejatuhannya: kelobaan akan harta dan kemewahan adalah pintu-pintu bagi kekalahan. Tidak terdapat bukti bahwa pada zaman Nabi ada sahabat-sahabat yang mengetahui sejarah contoh-contoh teladan perjuangan bangsa-bangsa yang lalu itu; tetapi perhatian Rasulullah dengan bimbingan wahyu tidak kurang kepada keadaan kerajaan-kerajaan besar di sekeliling waktu itu — tatkala masih di Makkah telah diwahyukan tentang peperangan Rum dengan Persia; sampai setelah satu kali Rum kalah, wahyu menerangkan bahwa sesudah kekalahan pertama itu Rum akan menang lagi (QS 30:2, Ar-Rum). Ini menunjukkan Rasul dan para sahabat terdekatnya (yang sekarang boleh disebut staf beliau) sangat memperhatikan situasi luar negeri sebagaimana keadaan dalam negeri. Penutup: dengan memperhatikan, orang memperoleh penjelasan, petunjuk dan pengajaran bagi orang yang bertakwa. Di sini diketahui lagi betapa luasnya arti takwa: pokok arti ialah memelihara (wiqayah) — takwa kepada Allah, memelihara hubungan dengan Allah dan takut kepada-Nya; tetapi dalam ayat ini ada arti lain, yaitu memelihara, menjaga, awas dan waspada. Maka takwa kepada Allah tidaklah cukup sekadar ibadah shalat, berzakat dan puasa saja; termasuk lagi dalam rangka ketakwaan ialah kewaspadaan menjaga agama dari intaian musuh dan taat kepada komando pimpinan — sebab kalau kalah karena tidak ada kewaspadaan, jangan Allah disalahkan, tetapi salahkanlah diri sendiri yang lengah. Ekor segmen mengutip 3:139 (126 kar).

**3:139 (610 kar proper).** Setelah selesai peperangan Uhud yang menewaskan tujuh puluh mujahid fi sabilillah, antaranya Hamzah bin Abdul Muthalib paman Nabi sendiri, dan Nabi pun mendapat luka, kelihatanlah kelesuan, lemah semangat dan dukacita; **maka datanglah ayat ini**: angkat mukamu, jangan lemah dan jangan dukacita. Sebab suatu hal masih ada padamu, modal tunggal yang tidak pernah dapat dirampas oleh musuhmu, yaitu iman. Jikalau kamu benar-benar masih mempunyai iman dalam dadamu, kamulah yang tinggi dan akan tetap tinggi. Sebab iman itulah pandumu menempuh zaman depan yang masih akan dihadapi. Ekor segmen mengutip 3:140 (101 kar).

**3:140 (1.919 kar proper).** Pada kamu ada yang luka, pada mereka pun ada yang luka. Pada kamu ada yang tewas, pada mereka pun ada yang tewas. Kamu memang seperti kalah, sebab ada yang tidak teguh memegang ketaatan, tetapi mereka tidaklah menang. Maksud mereka membunuh Rasulullah tidak berhasil, maksud mereka menghancurkan Madinah telah gagal, mereka pulang dengan tangan hampa juga. Memang dalam peperangan Uhud kamu tidak berhasil sebagai hasil gemilang yang kamu capai dalam peperangan Badar. "Karena demikianlah hari-hari itu," yaitu hari kalah dan hari menang. "Kami pergilirkan antara manusia," sebagai pepatah *yaumun lanā wa yaumun ʿalainā* — pada suatu hari kita beroleh kemenangan dan pada hari yang lain kita pula yang dikalahkan. Selain itu ada lagi yang lebih penting: "Dan lagi karena Allah hendak membuktikan (siapa) mereka yang beriman." Maka dalam peperangan Uhud ini terbuktilah itu — masih ada rupanya yang belum matang imannya, sehingga ditinggalkannya pos penjagaannya yang penting karena loba akan harta rampasan. "Dan karena hendak mengambil dari antara kamu penyaksi-penyaksi" — yaitu syuhada, baik orang-orang yang mati syahid antara kamu sebagai Hamzah dan lain-lain, atau yang tinggal hidup yang akan menjadi syuhada hidup, menyampaikan kesannya kepada yang lain, akan jadi perbandingan pada hari kemudian. "Dan Allah tidaklah suka kepada orang-orang yang zalim" — artinya, meskipun di perjuangan Uhud ini kamu ditimpakan kekecewaan seperti ini, bukanlah berarti Tuhan suka kepada orang yang zalim, yaitu kaum musyrikin yang telah memerangi kamu itu; Tuhan tetap tidak suka kepada orang yang zalim. Dan boleh juga difahamkan, bahwa kepada pihak pengikut Rasulullah yang ikut berperang tetapi lalai dari kewajiban itu, Allah pun tidak suka — dan Allah akan suka kembali kepada mereka jika dari ini ke atas mereka mengubah hal itu, bertaubat, lalu memperbaiki. Ekor segmen mengutip 3:141 (115 kar).

### §5.2 — Quraish Shihab (Tafsir Al-Mishbah), 5/5 HADIR (136 blok gabung 135–136; 137–138 blok gabung; 139–141 blok gabung)

#### §5.2.1 — Batas blok

| Blok | Offset raw (mishbah2.txt) | Norm | Baris | Folio (kalibrasi, DRAF) | Derau kepala | Header halaman | Komentar proper |
|---|---|---|---|---|---|---|---|
| AYAT 135–136 (gabung, dipakai 3:136) | 484821–489942 | 4.991 kar | 10701 | ~194,21 | 55 kar | 90 kar (45 + 45) | ≈ 4.846 kar (bersama 135; DIKUNCI dossier lalu) |
| AYAT 137–138 (gabung) | 489942–494690 | 4.636 kar | 10824 | ~196,49 | 130 kar | 45 kar ("Kelompok VII ayat 137-138 Surah Al ‘Imran (3)") | ≈ 4.447 kar (bersama 137+138) |
| AYAT 139–141 (gabung) | 494709–503130 | 8.224 kar | 10923 | ~198,33 | 166 kar | 133 kar (46 + 45 + 42) | ≈ 7.925 kar (bersama 139+140+141) |

**KELOMPOK VII (AYAT 130–138) BERAKHIR di blok AYAT 137-138** — ekor blok ditutup fragmen "KELOMPOK VIII (" (14 kar, sudah dikurangkan dari proper di atas). **KELOMPOK VIII DIBUKA di blok AYAT 139-141** (tajuk kelompok baru di kepala blok sesudah "(AYAT 139 - 180)" di raw 494690). **Tidak ada penanda AYAT 136 / AYAT 138 / AYAT 140 / AYAT 141 tersendiri di `mishbah2.txt` wilayah Ali 'Imran (0 masing-masing)** — 136 berbagi blok gabung AYAT 135-136; 137 dan 138 berbagi satu blok gabung AYAT 137-138 (tajuk "AYAT 137-138" di kepala blok, raw 489942); 139, 140 dan 141 berbagi satu blok gabung AYAT 139-141 (tajuk "AYAT 139-141" di raw 494709, didahului tajuk kelompok "(AYAT 139 - 180)" di raw 494690). Penanda AYAT di wilayah Ali 'Imran: AYAT 135 = 1 (484821), AYAT 137 = 1 (489942), AYAT 139 = 2 (494690, 494709), AYAT 142 = 1 (503130). Nomor halaman cetak "226" tercetak di dalam blok AYAT 139-141 (di muka header "Kelompok VIII ayat 139-141 Surah Al ‘Imran (3)"); header ketiga di blok itu berbunyi "Kelompok VIII ayat 142" (norm 6436) — penanda halaman berjalan untuk kelompok ayat berikut yang tercetak di halaman yang sama. Folio kalibrasi (~196,49 / ~198,33) adalah inferensi dari kalibrasi lama (lihat dossier 3:116–120) — DRAF.

#### §5.2.2 — Ringkasan isi (kata-kata sendiri)

**3:136 (blok gabung 135–136, ≈ 4.846 kar proper — untuk 135 dan 136 bersama; lihat dossier 3:131–135 §5.2.2 untuk uraian 135).** Setelah menjelaskan sikap penghuni surga menghadapi orang lain, ayat ini menjelaskan sikap mereka menghadapi diri sendiri — atau: setelah menyebut peringkat tinggi penghuni surga, kini disebut peringkat di bawah mereka (uraian 135, dossier lalu). Balasannya ialah ampunan Tuhan Pemelihara mereka atas kesalahan besar maupun kecil, dan surga-surga yang mengalir sungai-sungai di bawahnya, kekal di dalamnya — sungguh baik pahala orang-orang yang beramal. Ayat 136 ("Mereka itu balasannya ialah ampunan...") sama dengan apa yang diperintahkan Allah untuk bergegas memperolehnya (ayat 133) — inti bergegas adalah bergegas melakukan infak, menahan amarah, memaafkan, dan berbuat ihsan.

**3:137–138 (4.447 kar proper — untuk 137 dan 138 bersama).** Setelah selesai menjelaskan dan mengisyaratkan sebab-sebab malapetaka dan bimbingan-Nya agar mereka terhindar dari kesalahan serupa di masa mendatang, dan menjelaskan juga ganjaran yang akan diperoleh bila mengikuti tuntunan-tuntunan-Nya, maka kini secara sangat serasi dan perlahan dihubungkan kelompok ayat-ayat yang lalu dengan kelompok ayat-ayat yang akan datang. Penghubung tersebut adalah kedua ayat di atas. Ayat 137 berisi perintah untuk memperhatikan bagaimana keadaan orang-orang terdahulu dan kesudahan mereka. "Sesungguhnya telah berlalu sebelum kamu sunnah-sunnah" — yakni hukum-hukum kemasyarakatan yang tidak mengalami perubahan. Sunnah tersebut antara lain: "yang melanggar perintah-Nya dan perintah Rasul-Nya akan binasa, dan yang mengikutinya berbahagia"; "yang menegakkan disiplin akan sukses"; "hari-hari kekalahan dan kemenangan silih berganti"; dan lain-lain. Sunnah-sunnah itu ditetapkan Allah demi kemaslahatan manusia, dan itu semua dapat terlihat dengan jelas dalam sejarah dan peninggalan umat-umat yang lalu. Perhatikan dan camkanlah hal tersebut; kalau belum juga dipahami dan dihayati melalui bacaan atau pelajaran sejarah, berjalanlah di bumi untuk melihat bukti-buktinya dan perhatikanlah untuk mengambil pelajaran bagaimana kesudahan buruk yang dialami orang-orang yang mendustakan pesan-pesan Allah. "Ini" (ayat 138), yakni pesan-pesan yang dikandung oleh semua ayat-ayat yang lalu, atau al-Qur'an secara keseluruhan, adalah penerangan yang memberi keterangan dan menghilangkan kesangsian serta keraguan bagi seluruh manusia, dan ia juga berfungsi petunjuk yang memberi bimbingan — masa kini dan datang — menuju ke arah yang benar, serta peringatan yang halus dan berkesan menyangkut hal-hal yang tidak wajar bagi orang-orang yang bertakwa, yang antara lain mampu mengambil hikmah dan pelajaran dari sunnatullah yang berlaku dalam masyarakat. Ayat ini memerintahkan untuk mempelajari sunnah, yakni kebiasaan-kebiasaan atau ketetapan Ilahi dalam masyarakat. Sunnatullah adalah kebiasaan-kebiasaan Allah dalam memperlakukan masyarakat. Perlu diingat bahwa apa yang dinamai hukum-hukum alam pun adalah kebiasaan-kebiasaan yang dialami manusia; dari ikhtisar pukul rata statistik tentang hal tersebut, hukum-hukum alam dirumuskan. Kebiasaan itu dinyatakan-Nya sebagai tidak beralih (QS al-Isra' 17:77) dan tidak pula berubah (QS al-Fath 48:23). Karena sifatnya demikian, ia dapat dinamai juga hukum-hukum kemasyarakatan atau ketetapan-ketetapan bagi masyarakat. Ini berarti ada keniscayaan bagi sunnatullah/hukum-hukum kemasyarakatan itu, tidak ubahnya dengan hukum-hukum alam atau hukum yang berkaitan dengan materi. Apa yang ditegaskan al-Qur'an ini dikonfirmasikan oleh ilmuwan Alexis Carrel, yang menamai hukum-hukum kemasyarakatan dengan hukum-hukum alam/materi: "Hukum-hukum alam — sebagaimana hukum-hukum kemasyarakatan — bersifat umum dan pasti, tidak satu pun, di negeri mana pun, yang dapat terbebaskan dari sanksi bila melanggarnya. Hukum-hukum itu tidak memperingatkan siapa yang melanggarnya, dan sanksinya pun membisu sebagaimana membisunya hukum itu sendiri. Masyarakat dan jenis manusia yang tidak membedakan antara yang haram dan yang halal akan terbentur oleh malapetaka, ketercabikan dan kematian. Ini semata-mata adalah sanksi otomatis, karena kepunahan adalah akhir dari semua mereka yang melanggar hukum-hukum alam/kemasyarakatan." Demikian juga terlihat bahwa kitab suci al-Qur'an adalah kitab pertama yang mengungkap adanya hukum-hukum yang mengatur kehidupan masyarakat. Tidak heran hal tersebut diungkap al-Qur'an, karena kitab suci itu berfungsi mengubah masyarakat dan mengeluarkan anggotanya dari kegelapan menuju terang benderang, dari kehidupan negatif menuju kehidupan positif. Memang al-Qur'an adalah penerangan bagi seluruh manusia, dan petunjuk serta peringatan bagi orang-orang yang bertakwa. Pernyataan Allah "Ini adalah penjelasan buat manusia" juga mengandung makna bahwa Allah tidak menjatuhkan sanksi sebelum manusia mengetahui sanksi itu. Dia tidak mendadak manusia dengan siksa-Nya, karena ini adalah penjelasan, petunjuk jalan, lagi peringatan.

**3:139–141 (7.925 kar proper — untuk 139, 140 dan 141 bersama).** Di atas dikemukakan bahwa ayat 137 dan 138 secara sangat serasi dan perlahan menghubungkan kelompok ayat-ayat yang lalu dengan kelompok ayat-ayat yang akan datang. Kelompok ini berbicara tentang perang Uhud. Uraiannya diantar oleh penegasan dua ayat sebelum ini yang menguraikan tentang adanya sunnah atau hukum-hukum kemasyarakatan yang berlaku terhadap semua manusia dan masyarakat. Kalau dalam perang Uhud mereka tidak meraih kemenangan, bahkan menderita luka dan pembunuhan, dan dalam perang Badar mereka dengan gemilang meraih kemenangan dan berhasil menawan dan membunuh sekian banyak lawan mereka, maka itu adalah bagian dari sunnatullah. Karena itu mereka diperintahkan untuk berjalan di bumi mempelajari bagaimana kesudahan mereka yang melanggar dan mendustakan ketetapan-ketetapan Allah. Namun demikian, mereka tidak perlu berputus asa. Karena itu: "Janganlah kamu melemah" menghadapi musuhmu dan musuh Allah — kuatkan jasmaninya — "dan janganlah pula kamu bersedih hati" akibat apa yang kamu alami dalam perang Uhud, atau peristiwa lain yang serupa — tetapi kuatkan mentalmu. Mengapa lemah atau bersedih, padahal kamulah orang-orang yang paling tinggi derajatnya di sisi Allah di dunia dan di akhirat: di dunia karena apa yang kamu perjuangkan adalah kebenaran, di akhirat karena kamu mendapat surga. Mengapa bersedih sedang yang gugur di antara kamu menuju surga dan yang luka mendapat pengampunan Ilahi — ini jika kamu orang-orang mukmin, yakni jika benar-benar keimanan telah mantap dalam hatimu. Memang dalam perang Uhud ada di antara kamu yang gugur, ada juga yang luka, termasuk Nabi saw.; tetapi ingatlah bahwa jika kamu pada perang Uhud mendapat luka, janganlah bersedih atau merasa lemah, karena sesungguhnya kelompok kaum kafir yang menyerang kamu itu pun pada perang Badar, atau dalam perang Uhud juga, mendapat luka yang serupa. Kalau orang-orang kafir yang kalah dalam perang Badar kini menyerang kamu — padahal mereka memperjuangkan kebatilan — maka alangkah wajar apabila kamu pun yang telah pernah mengalahkan mereka, apalagi memperjuangkan kebenaran, kini bangkit kembali. Dan hari-hari, yakni masa-masa kemenangan dan kegagalan itu, "Kami pergilirkan di antara manusia agar mereka mendapat pelajaran bahwa Kamilah yang mengatur segalanya. Kami yang menganugerahkan kemenangan dan Kami pula yang menetapkan hukum-hukum kegagalan dan keberhasilan" — dan supaya Allah mengetahui, yakni melakukan seperti apa yang dilakukan oleh manusia yang ingin tahu siapa orang-orang yang beriman dengan keimanan yang teguh, siapa pula yang rapuh imannya, siapa yang munafik, atau siapa juga orang-orang kafir; dan supaya sebagian kamu dijadikan-Nya syuhada', yakni orang-orang yang disaksikan keagungannya atau saksi. Dan Allah tidak menyukai orang-orang yang zalim, yang menempatkan sesuatu bukan pada tempatnya, dan dengan demikian Dia tidak akan menjadikan mereka syuhada'. Peristiwa yang terjadi di Uhud itu juga adalah agar Allah membersihkan orang-orang yang beriman dari dosa mereka, menghilangkan noda-noda yang menyelubungi jiwa mereka, atau menyingkirkan dari kelompok mereka orang-orang munafik, dan membinasakan sedikit demi sedikit orang-orang yang kafir, baik dengan membunuh mereka maupun dengan mengurangi dan menghabiskan pengaruh mereka. Firman-Nya "Padahal kamulah orang-orang yang paling tinggi (derajatnya), jika kamu orang-orang yang beriman" dapat juga dilihat dari sisi jalan dan hasil perang itu: ketika mereka taat kepada Rasul, para pemanah tidak meninggalkan posisi mereka, mereka berhasil menang dan menjadikan kaum musyrikin kocar-kacir, bahkan membunuh dua orang lebih dari mereka; tetapi ketika mereka melanggar perintah Rasul, justru mereka yang kocar-kacir sehingga pada akhirnya gugur tujuh puluh orang lebih. Setelah perang berakhir dan kaum muslimin kembali berkumpul mengikuti tuntunan Rasul, semua yang terlibat dalam perang Uhud itu — tanpa menambah kekuatan, kecuali seorang yang sangat mendesak untuk ikut, yaitu Jabir ibn Abdillah — kembali mengejar kaum musyrikin yang ternyata telah bergegas kembali ke Mekah, setelah mendengar bahwa Rasul datang untuk menyerang mereka. Demikian terlihat bahwa kamulah orang-orang yang paling tinggi (derajatnya), jika kamu orang-orang beriman. Firman-Nya "Hari-hari itu, Kami pergilirkan di antara manusia" merupakan salah satu dari sunnatullah. Karena itu, bagi sesuatu yang rapuh akan menjadi kemaslahatan apabila kerapuhannya berlanjut hingga mencapai batas akhir, karena setelah itu akan ada proses menuju kebangkitannya kembali, menuju masa mudanya. Kerapuhan tersebut menjadi pertanda kehidupan baru yang dinantikan. Ini juga diisyaratkan oleh firman-Nya: "Allah mengeluarkan yang hidup dari yang mati dan mengeluarkan yang mati dari yang hidup" (QS Ali 'Imran 3:27), "Dia memasukkan malam ke dalam siang, dan memasukkan siang ke dalam malam" (QS al-Hajj 22:61), dan "Maka sesungguhnya bersama kesulitan ada kemudahan. Sesungguhnya bersama kesulitan ada kemudahan" (QS asy-Syarh 94:5–6). Perlu dicatat bahwa pergantian hari kemenangan dan kegagalan adalah buat manusia. Allah tidak menyatakan pergantian itu antara orang mukmin dan orang kafir. Karena itu, bila kemenangan atau kekalahan terjadi, itu bukan dalam arti Allah memberi kemenangan kepada orang kafir karena kekufurannya — bukan berarti demikian, karena jika demikian berarti Allah memberi anugerah kepada yang tidak berhak menerimanya. Tetapi kemenangan itu dianugerahkan-Nya karena mereka mengikuti sunnatullah yang ditetapkan-Nya dalam meraih kemenangan. Jika demikian, kalau ingin menang, berpihaklah kepada Allah melalui keberpihakan kepada hukum-hukum yang ditetapkan-Nya untuk meraih kemenangan. Di sisi lain, firman-Nya "Dan supaya Allah mengetahui orang-orang yang beriman" mengandung makna bahwa ujian dengan kemenangan dan kekalahan itu perlu diadakan, karena jika orang-orang yang beriman terus-menerus menang, semua orang akan memihak kepada mereka, dan ketika itu tidak lagi dapat dibedakan dalam kehidupan nyata mana yang mukmin, mana yang munafik, dan mana pula yang kafir; bahkan tidak lagi dapat dibedakan mana yang kuat tekad dan pendiriannya, dan mana pula yang lemah. Firman-Nya "Supaya sebagian kamu dijadikan-Nya syuhada" memberi isyarat bahwa gugur dalam medan juang adalah anugerah Ilahi serta kehormatan yang sangat tinggi, karena Allah yang memilih siapa yang dikehendaki-Nya untuk gugur di medan juang. Kata *syuhadāʾ* adalah bentuk jamak dari kata *syahīd*. Kata yang terangkai dari huruf-huruf syin, ha' dan dal, menurut pakar bahasa Arab Ibn Faris, tidak keluar maknanya dari "kehadiran/keberadaan, pengetahuan serta pemberitahuan." Yang gugur dalam peperangan di jalan Allah dinamai syahid karena para malaikat menghadiri kematiannya, atau karena dia gugur di bumi — sedang bumi juga dinamai *syahīdah* — sehingga yang gugur dinamai syahid. Pola kata syahid dapat berarti objek dan juga berarti subjek, sehingga syahid dapat berarti yang disaksikan atau yang menyaksikan. Dia disaksikan oleh pihak lain sebagai pejuang, serta dijadikan saksi dalam arti teladan, dan dalam saat yang sama dia pun menyaksikan kebenaran melalui kegugurannya serta menyaksikan pula ganjaran Ilahi yang dijanjikan bagi mereka.

#### §5.2.3 — pdftotext bukan saksi pengganti

Hitungan penanda AYAT di `mishbah2_pdftotext.txt` wilayah Ali 'Imran (`pd[:716816]`): **AYAT 136 = 0, AYAT 137 = 0, AYAT 138 = 0, AYAT 139 = 0, AYAT 140 = 0, AYAT 141 = 0, AYAT 142 = 1**. Isi AYAT 136/137/138/139/140/141 **ada** di `mishbah2.txt` — pdftotext **BUKAN** saksi pengganti (D-4204). Hit-hit pdftotext sesudah pos. 1450901 dan wilayah `mishbah2.txt` ~1,28M adalah Surah an-Nisa' — abaikan.

### §5.3 — Kemenag tahlili (surahquran vs equran), 5/5

| Ayat | surahquran (kar) | equran (kar) | Arab sq / eq | Selisih |
|---|---|---|---|---|
| 3:136 | 724 | 725 | 0 / 0 | norm-sama (selisih mentah 1 kar: baris baru di equran) |
| 3:137 | 1.525 | 1.523 | 0 / 0 | norm-tidak-sama (selisih hanya whitespace — lihat bawah) |
| 3:138 | 758 | 759 | 0 / 0 | norm-sama (selisih mentah 1 kar: baris baru di equran) |
| 3:139 | 469 | 469 | 0 / 0 | identik |
| 3:140 | 804 | 804 | 0 / 0 | identik |
| **Total** | **4.280** | **4.280** | **0 / 0** | **selisih netto 0 kar** |

**Pola equran menghilangkan matn Arab TIDAK MUNCUL rentang ini** (D-4210) — berbeda dengan rentang 3:131–135 (eq 0 vs sq 437 kar Arab di 3:134; eq 0 vs sq 85 kar Arab di 3:135) dan sama dengan rentang 3:126–130 (eq 0 vs sq 0 kar Arab). Kedua sumber memuat **0 kar Arab** di kelima ayat. Satu-satunya selisih adalah whitespace: 3:136 dan 3:138 norm-sama (selisih mentah 1 kar baris baru di equran); 3:137 tidak norm-sama semata karena equran memuat "\n\n" di satu tempat ("...dan demikianlah seterusnya. \n\nAyat 137 ini menyuruh kita..." vs surahquran "...dan demikianlah seterusnya. Ayat 137 ini menyuruh kita...") — isi kata-per-kata identik; 3:139 dan 3:140 identik mentah.

#### Ringkasan isi tahlili (kata-kata sendiri)

**3:136 (724 kar).** Demikianlah lima sifat di antara sifat-sifat orang yang bertakwa kepada Allah yang harus dimiliki oleh setiap Muslim. Setiap Muslim hendaknya berusaha agar terwujud di dalam dirinya kelima sifat itu dengan sempurna, karena dengan memiliki sifat-sifat itu dia akan menjadi Muslim yang dapat memberi manfaat kepada dirinya sendiri dan dapat pula memberi manfaat kepada orang lain dan kepada masyarakat, nusa dan bangsanya. Orang yang memiliki sifat-sifat itu akan dibalas Allah dengan mengampuni dosanya dan menempatkannya di akhirat kelak di dalam surga. Mereka kekal di dalamnya, dan memang itulah ganjaran yang sebaik-baiknya bagi setiap orang yang beramal baik dan berusaha untuk memperbaiki dirinya, masyarakat dan umatnya.

**3:137 (1.525 kar — terpanjang rentang ini).** Sunah Allah atau sunatullah artinya ketentuan yang berlaku bahwa yang hak pada akhirnya akan menang dan yang batil akan kalah. Secara umum ayat ini masih dalam rangka uraian tentang Perang Uhud (yang dimulai dari ayat 121). Mengenai kejadian-kejadian yang penting dan sikap orang-orang kafir terhadap orang-orang mukmin yang berakhir dengan kemenangan orang-orang mukmin, berkat keimanan dan kesabaran dalam menghadapi segala macam bahaya dan rintangan untuk mempertahankan dan menegakkan kebenaran. Sunatullah (ketentuan yang berlaku) terhadap makhluk-Nya yang berupa kejayaan atau kemunduran, tidak pernah berubah dan selalu terulang atau terjadi pada setiap umat yang berada pada sebab-sebab yang sama. Dengan demikian, semenjak umat-umat dahulu sebelum umat Muhammad, tetap berlaku sampai sekarang. Oleh karena itu, kita dituntun agar melakukan perjalanan dan penyelidikan di bumi, sehingga kita mengambil kesimpulan bahwa Allah dalam ketentuan-Nya telah mengaitkan antara sebab dengan musababnya. Misalnya kalau seseorang ingin kaya, maka ia harus mengusahakan sebab-sebab yang bisa mendatangkan kekayaan. Kalau ingin menang dalam peperangan hendaklah dipersiapkan segala sebab untuk mendapatkan kemenangan, baik dari segi materinya maupun dari segi taktik dan sebagainya. Kalau ingin bahagia di dunia dan akhirat, perbuatlah sebab-sebab untuk memperolehnya, dan demikianlah seterusnya. Ayat 137 ini menyuruh kita menyelidiki dan memperhatikan sebab-sebab diturunkannya azab kepada orang yang mendustakan kebenaran.

**3:138 (758 kar).** Apa yang tersebut pada ayat 137 adalah peringatan bagi semua manusia dan petunjuk serta pelajaran orang-orang bertakwa. Ulama tafsir mengatakan bahwa maksud ayat ini adalah memperingatkan kaum Muslimin bahwa kekalahan mereka dalam Perang Uhud adalah pelajaran bagi umat Islam, dan berlakunya ketentuan sunah Allah. Mereka menang dalam Perang Badar karena mereka menjalankan dan mematuhi perintah Nabi. Dalam Perang Uhud pun mereka hampir saja memperoleh kemenangan, tetapi oleh karena mereka lalai dan tidak lagi mematuhi perintah Nabi, akhirnya mereka terkepung dan diserang dari belakang oleh tentara musuh yang jauh lebih banyak jumlahnya, sehingga gugurlah puluhan syuhada dari kaum Muslimin, dan Nabi sendiri menderita luka dan pecah salah satu giginya.

**3:139 (469 kar).** Ayat ini menghendaki agar kaum Muslimin jangan bersifat lemah dan bersedih hati, meskipun mereka mengalami pukulan berat dan penderitaan yang cukup pahit dalam Perang Uhud, karena kalah atau menang dalam suatu peperangan adalah hal biasa yang termasuk dalam ketentuan Allah. Yang demikian itu hendaklah dijadikan pelajaran. Kaum Muslimin dalam peperangan sebenarnya mempunyai mental yang kuat dan semangat yang tinggi serta lebih unggul jika mereka benar-benar beriman.

**3:140 (804 kar).** Dalam ayat ini dijelaskan bahwa kaum Muslimin jika menderita luka atau menemui ajalnya, maka orang kafir juga telah mengalami hal yang sama dalam Perang Badar. Demikianlah menang dan kalah dalam peperangan adalah hal yang dipergilirkan oleh Allah di antara manusia. Kemenangan dan kekalahan, kejayaan dan kemunduran, merupakan keadaan yang silih berganti akan dialami setiap umat atau manusia. Karena itu mereka mestinya selalu dapat mengambil petunjuk dari keadaan ini, agar mereka mendapat pelajaran, dan agar Allah membedakan antara orang yang beriman dengan orang-orang kafir, dan juga memberikan kepada kaum Muslimin kebahagiaan mati syahid yang sangat tinggi nilainya di sisi Allah, karena mereka rela mengorbankan jiwa raga demi membela kebenaran, dan Allah tidak menyukai orang yang berbuat zalim.

### §5.4 — Kemenag ringkas (qurano) vs Wajiz (surahquran), 5/5

| Ayat | qurano (kar) | Wajiz (kar) | Verbatim? | Selisih |
|---|---|---|---|---|
| 3:136 | 288 | 288 | YA | identik (norm-sama) |
| 3:137 | 587 | 587 | YA | identik (norm-sama) |
| 3:138 | 216 | 217 | YA | 1 kar: "AL-Quran" qurano vs "AL-Qu'ran" Wajiz (apostrof) |
| 3:139 | 426 | 426 | YA | identik (norm-sama) |
| 3:140 | 560 | 560 | YA | identik (norm-sama) |
| **Total** | **2.077** | **2.078** | **5/5** | hanya artefak |

**F-334: TEMUAN BARU — 3 8-gram bersama di 3:140** (D-4214; **DIADJUDIKASI koordinator 2026-12-01: BUKAN sinyal peminjaman — pengecualian kutipan terjemahan; status F-334 TIDAK BERUBAH**, lihat §9 butir 4). Di 3:136–139 tetap 0 8-gram bersama. Rincian 3:140 (Wajiz 560 kar vs blok Mishbah AYAT 139-141 8.224 kar): tiga 8-gram yang bertumpang-tindih membentuk **satu rangkaian 10 kata yang sama persis**: "Kami pergilirkan di antara manusia agar mereka mendapat pelajaran bahwa" — Wajiz posisi kata 26–28 ("...Kami pergilirkan di antara manusia agar mereka mendapat pelajaran bahwa Allah pengatur segalanya..."), Mishbah posisi kata 461–463 ("...Kami pergilirkan di antara manusia agar mereka mendapat pelajaran bahwa Kamilah yang mengatur segalanya..."). Setelah kata "bahwa" keduanya berpisah (Wajiz: "Allah pengatur segalanya"; Mishbah: "Kamilah yang mengatur segalanya"). Catatan penting untuk adjudikasi: rangkaian bersama ini adalah **frasa terjemahan Kemenag atas ayat 3:140 itu sendiri** (bandingkan R33 3:140: "Kami pergilirkan di antara manusia (agar mereka mendapat pelajaran)"), yang dikutip/diolah kedua tafsir — bukan uraian komentar yang disalin kata-per-kata. Ini temuan 8-gram bersama **pertama yang bukan nol** dalam seri Ali 'Imran (seluruh rentang sebelumnya 0) — dicatat sebagai temuan baru dengan nomor D sendiri dan DIADJUDIKASI koordinator (lihat §9 butir 4). **Ringkas = Wajiz verbatim 5/5** (hanya artefak apostrof di 3:138 — D-4215).

### §5.5 — Jalalayn dan Mokhtasar, 5/5

| Ayat | Jalalayn (kar) | Mokhtasar (kar) |
|---|---|---|
| 3:136 | 341 | 398 |
| 3:137 | 580 | 510 |
| 3:138 | 181 | 306 |
| 3:139 | 392 | 438 |
| 3:140 | 847 | 634 |
| **Total** | **2.341** | **2.286** |

#### Ringkasan isi (kata-kata sendiri)

**Jalalayn 3:136 (341 kar).** "Mereka itu balasannya ialah ampunan dari Tuhan mereka dan surga yang di bawahnya mengalir anak-anak sungai, kekal mereka di dalamnya" — menjadi hal, artinya ditakdirkan kekal jika mereka beruntung memasukinya — "dan itulah sebaik-baiknya pahala bagi orang yang beramal" — artinya pahala bagi orang-orang yang mengerjakan perbuatan terpuji ini.

**Jalalayn 3:137 (580 kar).** "Ayat ini diturunkan berkenaan dengan kekalahan dalam perang Uhud" — "Sesungguhnya telah berlalu sebelum kamu sunah-sunah" artinya cara-cara Allah menghadapi orang-orang kafir, yaitu menangguhkan kebinasaan mereka, lalu menghancurkan mereka secara tiba-tiba — "maka berjalanlah kamu" hai orang-orang beriman "di muka bumi, dan lihatlah betapa akibat orang-orang yang mendustakan" para rasul, artinya kesudahan nasib mereka berupa kebinasaan. Maka janganlah kamu bersedih hati atas kemenangan mereka, karena Aku hanyalah menangguhkan kebinasaan mereka itu hingga pada saatnya nanti. **(Klaim asbab formal baru — lihat §5.8.)**

**Jalalayn 3:138 (181 kar — tersingkat rentang ini).** "Ini" maksudnya Alquran ini "menjadi penerang bagi manusia" artinya semuanya "dan petunjuk" dari kesesatan "serta pelajaran bagi orang-orang yang bertakwa" di antara mereka.

**Jalalayn 3:139 (392 kar).** "Janganlah kamu merasa lemah" dalam memerangi orang-orang kafir "dan jangan pula bersedih hati" atas sesuatu musibah yang menimpa dirimu "padahal kamu orang-orang yang tertinggi" hingga mampu mengalahkan mereka "jika kamu orang-orang yang beriman" — maksudnya benar-benar beriman — sedangkan yang menjadi jawab syarat ialah apa yang ditunjukkan oleh makna kalimat-kalimat yang sebelumnya.

**Jalalayn 3:140 (847 kar — terpanjang rentang ini).** "Jika kamu ditimpa" seperti pada perang Uhud "oleh luka-luka" — *qarḥ* atau *qurḥ*, artinya ialah penderitaan disebabkan luka dan sebagainya — "maka sesungguhnya kaum kafir itu pun telah ditimpa pula oleh luka yang serupa" di waktu perang Badar. "Dan hari-hari itu Kami pergilirkan" silih berganti "di antara manusia" — misalnya sekarang masa kejayaan bagi satu golongan dan esok bagi golongan lainnya, agar mereka sama-sama menarik pelajaran — "dan supaya Allah mengetahui" secara lahiriah "orang-orang yang beriman" secara ikhlas dari yang tidak — "dan supaya sebagian kamu dijadikan-Nya syuhada" artinya dimuliakan-Nya dengan mati syahid. "Dan Allah tidak menyukai orang-orang yang aniaya" yakni orang-orang kafir yang akan menerima hukuman daripada-Nya. Seumpama mereka diberi-Nya nikmat, itu hanyalah untuk mendekatkan mereka kepada siksa.

**Mokhtasar 3:136 (398 kar).** Orang-orang yang memiliki sifat dan perangai yang terpuji tersebut itu akan diganjar oleh Allah dengan menutupi dosa-dosa mereka dan mengampuninya. Dan di akhirat kelak mereka akan mendapatkan surga-surga yang ada sungai-sungai mengalir dari bawah istana-istananya. Mereka tinggal di sana untuk selama-lamanya. Itu adalah sebaik-baik balasan bagi orang-orang yang menjalankan ketaatan kepada Allah.

**Mokhtasar 3:137 (510 kar).** Tatkala orang-orang mukmin diuji dengan kekalahan yang mereka alami dalam perang Uhud, Allah menghibur mereka seraya berfirman: "Telah berlalu sebelum kalian sunah-sunah ilahiyah dalam membinasakan orang-orang kafir dan menjadikan akhir yang baik untuk orang-orang mukmin setelah mereka mendapatkan ujian dan cobaan. Maka berjalanlah di muka bumi dan lihatlah seraya mengambil pelajaran bagaimana nasib orang-orang yang mendustakan Allah dan Rasul-Nya. Tempat tinggal mereka hancur dan kerajaan mereka hilang."

**Mokhtasar 3:138 (306 kar).** Al-Qur'an al-Karim ini adalah penjelasan bagi kebenaran dan peringatan daripada kebatilan untuk seluruh umat manusia. Al-Qur'an adalah petunjuk ke jalan yang benar dan pengingat bagi orang-orang yang bertakwa — karena merekalah yang akan mendapatkan manfaat dari petunjuk dan bimbingan yang ada di dalamnya.

**Mokhtasar 3:139 (438 kar).** Janganlah kalian — wahai orang-orang mukmin — menjadi lemah dan bersedih hati atas apa yang menimpa kalian dalam perang Uhud. Tidak sepatutnya kalian bersikap seperti itu. Karena kalian adalah orang-orang yang paling mulia dengan keimanan kalian, dan paling terhormat dengan adanya bantuan Allah dan harapan akan datangnya pertolongan dari-Nya, jika kalian beriman kepada Allah dan percaya akan janji-Nya bagi hamba-hamba-Nya yang bertakwa.

**Mokhtasar 3:140 (634 kar).** Jika kalian — wahai orang-orang mukmin — mengalami luka-luka dan terbunuh dalam perang Uhud, sesungguhnya orang-orang kafir juga pernah mengalami luka-luka dan terbunuh seperti kalian. Dan hari-hari itu Allah putar di antara manusia yang beriman dan kafir dengan kemenangan dan kekalahan yang dikehendaki-Nya, karena hikmah-hikmah yang sangat mulia — di antaranya untuk membedakan mana orang-orang yang benar-benar beriman dan mana orang-orang yang munafik; untuk memuliakan orang yang Allah kehendaki menjadi syahid di jalan-Nya. Dan Allah tidak menyukai orang-orang yang menzalimi dirinya sendiri dengan meninggalkan jihad di jalan-Nya.

**Wajiz — catatan tambahan (D-4213).** Wajiz 3:136: balasan bagi mereka ialah ampunan dan surga-surga dengan penuh kenikmatan, keindahan dan kedamaian; salah satu gambaran keindahan surga ialah di bawahnya mengalir sungai-sungai, mereka kekal di dalamnya. Wajiz 3:137: sunah-sunah Allah, yaitu hukum-hukum kemasyarakatan yang tidak mengalami perubahan — barang siapa melanggar perintah Allah dan Rasul-Nya akan merugi, dan yang menegakkannya akan sukses; berjalanlah ke segenap penjuru bumi dan perhatikanlah bukti-bukti sejarah yang ada, untuk dijadikan pelajaran bagaimana kesudahan dan akibat buruk yang dialami orang yang mendustakan para rasul. Wajiz 3:138: pesan-pesan Al-Qur'an, suatu keterangan yang jelas yang menghilangkan keraguan untuk semua manusia, petunjuk ke jalan yang benar serta pelajaran untuk diambil hikmah bagi orang-orang yang bertakwa. Wajiz 3:139: motivasi agar kesedihan akibat kegagalan dalam Perang Uhud tidak berkepanjangan. Wajiz 3:140: masa kejayaan dan kehancuran, kemenangan dan kekalahan itu, Kami pergilirkan di antara manusia agar mereka mendapat pelajaran bahwa Allah pengatur segalanya; agar Allah membedakan orang-orang yang beriman dengan orang-orang kafir; agar sebagian kamu dijadikan-Nya gugur sebagai syuhada, yaitu orang-orang yang disaksikan keagungannya atau menjadi saksi kebenaran.

### §5.6 — Shihab vs Muntakhab (D-1472)

| Ayat | Shihab (kar) | Muntakhab (kar) | Verbatim? |
|---|---|---|---|
| 3:136 | 287 | 288 | TIDAK (strong) |
| 3:137 | 287 | 288 | TIDAK (strong) |
| 3:138 | 291 | 292 | TIDAK (strong) |
| 3:139 | 402 | 403 | TIDAK (strong) |
| 3:140 | 831 | 832 | TIDAK (strong) |
| **Total** | **2.098** | **2.103** | **5/5 strong** |

**D-1472 kini 174/174 strong** (169+5). Selisih verbatim di kelima ayat hanya titik akhir "." di Muntakhab (Shihab tanpa titik akhir) — dikupas strong-normalizer. Catatan: Shihab 3:136 memuat "sebaik-bakinya" (bukan "sebaik-baiknya") — ada di Shihab DAN di Muntakhab (strong match dipertahankan).

### §5.7 — Ujaran malaikat 3:47 (E8) — TETAP TERBUKA

Hitung "malaikat" (case-insensitive) per tafsir per ayat:

| Tafsir | 3:136 | 3:137 | 3:138 | 3:139 | 3:140 | Total |
|---|---|---|---|---|---|---|
| Hamka | 0 | 1 | 0 | 0 | 0 | 1 |
| Mishbah | 0 | 0 | 0 | 0 | 1* | 1 |
| Tahlili | 0 | 0 | 0 | 0 | 0 | 0 |
| Jalalayn | 0 | 0 | 0 | 0 | 0 | 0 |
| Mokhtasar | 0 | 0 | 0 | 0 | 0 | 0 |
| Wajiz | 0 | 0 | 0 | 0 | 0 | 0 |

\* Hit Mishbah berada di blok gabung AYAT 139-141, dalam pembahasan *syuhadāʾ* (3:140): "Yang gugur dalam peperangan di jalan Allah dinamai syahid karena para malaikat menghadiri kematiannya..." — bukan tutup ujaran 3:47.

"Jibril" (case-insensitive) = **0 di semua tafsir rentang ini**. **E8 tetap TERBUKA s.d. 3:140** (D-4218). Dua hit "malaikat" rentang ini diperiksa konteksnya satu per satu — keduanya BUKAN tutup ujaran 3:47: (a) Hamka 3:137: "kalau sekiranya mereka berpegang teguh pada sabar, takwa dan tawakkal, malaikatpun akan datang membantu" — merujuk bantuan malaikat di Uhud (bandingkan 3:123–124), bukan kelanjutan ujaran malaikat 3:47; (b) Mishbah blok 139–141: malaikat menghadiri kematian syahid — penjelasan etimologi *syahīd*, bukan ujaran 3:47.

### §5.8 — Asbab al-nuzul (10 pola)

Kesepuluh pola diterapkan pada Hamka, Mishbah, tahlili (equran + surahquran), ringkas/Wajiz, Jalalayn, Mokhtasar, Shihab, Muntakhab: "asbab", "sebab turun", "turun berkenaan dengan", "diturunkanlah ayat ini", "turunnya ayat", "sebab", "diturunkan", "turunlah ayat", "ayat ini turun", "turun ketika". **SATU klaim formal baru ditemukan:**

1. **Jalalayn 3:137 — "Ayat ini diturunkan berkenaan dengan kekalahan dalam perang Uhud"** (pola "diturunkan" ×1; frasa lengkap "diturunkan berkenaan dengan" — varian morfologis pola "turun berkenaan dengan"). Klaim asbab formal baru untuk **3:137**, dicatat sebagai **TAHAN DRAF** sampai verifikasi dari sumber asbab primer (§11 C) (D-4216).

**Narasi implisit (tanpa frasa "turun") — dicatat sebagai narasi nuzul implisit, bukan klaim asbab formal:** Hamka 3:139 — sesudah Uhud menewaskan tujuh puluh mujahid, "maka datanglah ayat ini: angkat mukamu, jangan lemah dan jangan dukacita" — menarasikan kedatangan ayat tanpa menyatakan "turun" (D-4217).

**Hit-hit lain adalah pemakaian biasa, BUKAN klaim asbab:** "sebab" di Hamka (136: 2, 137: 1, 138: 6, 139: 2, 140: 1) semuanya kausal ("Oleh sebab itu bertambah tinggi derajat iman..."; "Oleh sebab itu di samping mempunyai pendirian yang benar..."; "Sebab tentara Iskandar enteng, sigap dan lincah"; "Sebab iman itulah pandumu..."; "sebab ada yang tidak teguh memegang ketaatan"); "sebab" di Mishbah AYAT 137-138 ×2 (satu frasa "sebab-sebab malapetaka" — substring "sebab" terhitung dua kali); "sebab-sebab diturunkannya azab" di tahlili 3:137 — lihat bawah); "sebab" di tahlili 3:137 ×10 (sebab-musabab, "sebab-sebab yang sama", "sebab-sebab untuk memperolehnya" — kausal); "sebab" di Wajiz 3:139 ×1 dan ringkas 3:139 ×1 ("sebab kamu paling tinggi derajatnya" — kausal); "sebab" di Jalalayn 3:140 ×1 ("penderitaan disebabkan luka" — kausal); "sebab" di Shihab/Muntakhab 3:140 ×1 ("Sebab, masa-masa kemenangan memang akan selalu dipergilirkan" — kausal). Hit "turun" di Hamka 3:138 ×2 adalah substring **"keturunan"** ("tentara keturunan Jenghis Khan"; "keturunan Jenghis Khan dan Houlako Khan") — bukan kata nuzul. Hit "diturunkan" di tahlili 3:137 ×1 ("sebab-sebab diturunkannya azab") merujuk **azab** yang diturunkan, bukan ayat — pemakaian biasa, bukan klaim asbab. Pola "asbab", "sebab turun", "turun berkenaan dengan" (bentuk eksak), "diturunkanlah ayat ini", "turunnya ayat", "turunlah ayat", "ayat ini turun", "turun ketika" = **0 hit** di semua tafsir rentang ini.

**Klaim kronologi nuzul baru: tidak ada.**

Semua asbab tetap TAHAN DRAF sampai verifikasi dari sumber asbab primer (§11 C).

## §6 — Keputusan dan status akhir

| Butir | Status |
|---|---|
| Token | 67 (15/13/6/9/24); kumulatif Surah 3 = 2.320; Juz 4 = 743; total lab = 8.436 + 29 Fatihah |
| Akar baru | 5 (s-n-n, s-y-r, w-h-n, q-r-ḥ, d-w-l); total lab 532 → 537 (527 T, 10 D) |
| Saksi ẓarf baru | 0 — *bayna* 3:140:12 = lokus baru saksi 72; saksi bebas berikutnya tetap 99 |
| Halaman | 67 berlanjut (dibuka 3:133); tidak ada halaman baru |
| Rukuk | 55 berlanjut (dibuka 3:130) |
| Rubʿ | 27 berlanjut (dibuka 3:133) |
| Bimas | GAGAL ke-28; lubang 125 ayat (3:16–140); 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Hamka | 5/5 (12.736 kar; proper formula ≈ 12.038 kar; halaman 931–934; `(pangkal ayat 136)` = 2 — satu pembuka segmen, satu kutipan silang QS 4:136) |
| Mishbah | 5/5 HADIR (136 blok gabung 135–136; 137–138 blok gabung; 139–141 blok gabung — tidak SEIMBANG penuh); KELOMPOK VII berakhir di 138, KELOMPOK VIII dibuka 139 |
| Tahlili | 5/5 (pola Arab TIDAK MUNCUL: eq 0 vs sq 0 kar Arab; 3:137 hanya selisih whitespace) |
| Ringkas | 5/5 (= Wajiz verbatim; F-334 TEMUAN BARU 3 8-gram di 3:140 — DIADJUDIKASI: bukan sinyal peminjaman) |
| Jalalayn | 5/5 |
| Mokhtasar | 5/5 |
| D-1472 | 174/174 strong |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah) |
| E8 | TERBUKA s.d. 3:140 (2 hit "malaikat" baru, keduanya bukan tutup 3:47; "Jibril" = 0) |
| Asbab | 1 klaim formal baru (Jalalayn 3:137 — TAHAN DRAF) |
| Nomor D berikutnya | D-4229 |

## §7 — Butir DRAF (D-4156–D-4228, 73 butir)

### §7.1 — Teks dan terjemahan (D-4156–D-4175)

| No. | Butir | Bukti |
|---|---|---|
| D-4156 | Token 15/13/6/9/24 = 67; kumulatif Surah 3 = 2.320; Juz 4 = 743; total lab = 8.436 + 29 Fatihah; spasi mentah 70 − 3 tanda mandiri = 67 | §3.1 |
| D-4157 | Codepoint rentang ini + kumulatif Surah 3 (U+06E2 23, U+06E6 20, U+0654 24, U+06E5 17→18, U+06E7 6, U+06ED 1; syaddah 21, dagger 8, waslah 13, maddah 3, U+06DF 6, sukun 38, fathatan 1, dammatan 7, kasratan 0) | §3.2; `analisis-teks-3-136-140-posisi.json` |
| D-4158 | QC tatweel 3:136 kata #1 `ulāika`, #6 `wajannātun`, #10 `l-anhāru`, #11 `khālidīna`, #15 `l-ʿāmilīna` (+5) | §3.8(a) |
| D-4159 | QC tatweel 3:137 kata #12 `ʿāqibatu` (+1); 3:138 kata #1 `hādhā` (+1) | §3.8(a) |
| D-4160 | QC tatweel 3:140 kata #24 `l-ẓālimīna` (+1); QC strict 1/5 (hanya 3:139); total 8 tatweel tambahan; seri Surah 3: 33/140 | §3.8(a) |
| D-4161 | AQC U+06ED 3:136 kata #3 `maghfiratun`, kata #6 `wajannātun` (+2, AQC saja; Tanzil tetap 1) | §3.8(b) |
| D-4162 | AQC U+06ED 3:137 kata #5 `sunanun` (+1); 3:138 kata #2 `bayānun`, #4 `hudan`, #5 `mawʿiẓatun` (+3) | §3.8(b) |
| D-4163 | AQC U+06ED 3:140 kata #3 `qarḥun`, kata #7 `qarḥun` (+2); AQC strict 1/5 (hanya 3:139); total 8 U+06ED (7 sesudah ḍammatan, 1 sesudah fatḥatan) | §3.8(b) |
| D-4164 | Bimas gagal ke-28 (403 ×2, badan 34 byte `{"code":403,"message":"Forbidden"}`; shell Angular 4.999 byte); lubang 125 ayat (3:16–140) | §3.3–§3.5; `bimas-3-136-attempt.json`, `bimas-quran-3-136-attempt.json`, `bimas-site-3-attempt-136-140.html` |
| D-4165 | Saheeh `<sup>` 0 semua ayat; petik 0 semua ayat; 3:140 berakhir "-" (strip, tanpa titik) | §3.6, §3.8(d) |
| D-4166 | R33 `<sup>`: 137 = 1, lain 0; petik 0; pra-2019: 0 sup, 0 petik; R33 3:140 berakhir koma | §3.7, §3.8(e) |
| D-4167 | Waqf 3:136 ۚ sesudah kata QAC #12 | §3.1 |
| D-4168 | Waqf 3:140 ۚ sesudah kata QAC #8; ۗ sesudah kata QAC #20 | §3.1 |
| D-4169 | Waqf 3:137/3:138/3:139 — tidak ada tanda mandiri | §3.1 |
| D-4170 | Halaman 67 berlanjut (3:136–140 semua halaman 67); tidak ada halaman baru | §3.8(f) |
| D-4171 | Rubʿ 27 berlanjut; rukuk 55 berlanjut; hizb 7 berlanjut | §3.8(f) |
| D-4172 | Waqf kumulatif 623 (ۖ199/ۗ165/ۚ219/ۙ6/ۘ4/ۛ4/۞26); Surah 3 saja 133 | §3.8(f) |
| D-4173 | Bayna tombol mentah = QAC 5/5 tanpa gabung (15/13/6/9/24) | §3.8(c) |
| D-4174 | R33 vs pra-2019: 136 "Balasan bagi mereka/surga-surga yang mengalir di bawahnya/mereka kekal" vs "Mereka itu balasannya ialah/surga yang di dalamnya mengalir/sedang mereka kekal"; 137 "Sungguh/sunah-sunah (Allah)/ke (segenap penjuru) bumi/kesudahan" vs "Sesungguhnya/sunnah-sunnah Allah/di muka bumi/akibat"; 138 "Inilah (Alquran) suatu keterangan yang jelas" vs "(Al Quran) ini adalah penerangan"; 139 "(merasa) lemah/sebab kamu/orang beriman" vs "bersikap lemah/padahal kamulah/orang-orang yang beriman"; 140 "mereka pun/di antara/koma/dan agar ... dan agar/syuhada." vs "kaum (kafir) itupun/diantara/titik-koma/supaya ... supaya/syuhada'." | §3.7 |
| D-4175 | Hitungan codepoint rentang: syaddah 21, dagger 8, waslah 13, maddah 3, U+06DF 6, sukun 38, fathatan 1, dammatan 7, kasratan 0, U+0654 0, tatweel 0, U+06E5 1 | §3.2 |

### §7.2 — Anotasi (D-4176–D-4193)

| No. | Butir | Bukti |
|---|---|---|
| D-4176 | ʾ-l-h ×2 DRAF (3:140:15, 3:140:21) — A1 TAHAN DRAF | §4.1–§4.2 |
| D-4177 | n-w-s ×2 DRAF (3:138:3, 3:140:13) — A2 TAHAN DRAF | §4.1–§4.2, §4.6 |
| D-4178 | Akar baru s-n-n (*sunan*, 3:137:5; QAC-verif 4:26:6, 5:45:13, 8:38:15; FP 2:259:42 = s-n-h) | §4.3, §4.7 |
| D-4179 | Akar baru s-y-r (*sāra*, 3:137:6; QAC-verif 6:11:2, 12:109:13; FP 4:30:13 = y-s-r) | §4.3, §4.7 |
| D-4180 | Akar baru w-h-n (*wahana*, 3:139:2; QAC-verif 19:4:4, 31:14:6, 3:146:9) | §4.3, §4.7 |
| D-4181 | Akar baru q-r-ḥ (*qarḥ*, 3:140:3; 3 kandidat semua tulen, 3:172:9) | §4.3, §4.7 |
| D-4182 | Akar baru d-w-l (*dāwala*, 3:140:11; 2 kandidat semua tulen, 59:7:20) | §4.3, §4.7 |
| D-4183 | k-y-f BUKAN akar (*kayfa* 3:137:10 = fungsi, INTG; preseden A-2203, 2:28:1, 2:260:52, 3:6:6) | §4.6 |
| D-4184 | *bayna* 3:140:12 = lokus baru saksi 72 (LOC, berakar b-y-n → berkonten); bukan saksi baru | §4.5 |
| D-4185 | Bayna mismatch n-w-s vs ʾ-n-s ×2 (3:138:3, 3:140:13; preseden 3:110:5, 3:134:10) | §4.6, §4.7 |
| D-4186 | Bayna.co: 2 mismatch; 0 Bayna-r pada lokus tanpa-akar QAC | §3.8(c), §4.7 |
| D-4187 | QAC 67/67 halaman morfologi berhasil (tanpa kekurangan) | §4.7 |
| D-4188 | b-y-n dua lema (bayān 3:138:2, bayna 3:140:12) | §4.2 |
| D-4189 | ʾ-m-n dua lema (mu'min 3:139:9, āmana 3:140:17) | §4.2 |
| D-4190 | m-s-s dua lokus satu lema massa (3:140:2, 3:140:5); q-r-ḥ dua lokus satu lema qarḥ (3:140:3, 3:140:7); k-w-n dua lokus satu lema kāna (3:137:11, 3:139:8) | §4.2 |
| D-4191 | 41 akar berbeda, 43 lema; komposisi 48 berkonten (44 T + 4 D) + 19 fungsi + 0 nama diri | §4.2 |
| D-4192 | Terjemahan lema 5 akar baru (DIKUNCI koordinator 2026-12-01): s-n-n "sunah-sunah (Allah) / ketentuan-ketentuan (Allah)"; s-y-r "berjalan / mengembara"; w-h-n "(merasa) lemah"; q-r-ḥ "luka"; d-w-l "mempergilirkan" | §4.8 |
| D-4193 | Tidak ada lokus *idh*/*wa-idh* pada rentang ini; aturan maju D-1509/B5 tidak terpicu; saksi bebas tetap 99; *taḥtihā* 3:136:9 dan *qablikum* 3:137:4 adalah kata benda genitif, bukan LOC — bukan lokus ẓarf | §4.5 |

### §7.3 — Tafsir (D-4194–D-4218)

| No. | Butir | Bukti |
|---|---|---|
| D-4194 | Hamka 3:136 — iman menimbulkan amal; 2.112 kar, proper formula 1.955, komentar murni ≈ 751 (blok kutip tengah 1.204 kar terjemahan 137–141); hal. 929–931 | §5.1.3 |
| D-4195 | Hamka 3:137 — sunnah, taktik + strategi + ideologi; malaikat membantu (E8, bukan tutup 3:47); 1.844 kar, proper 1.717, hal. 931 | §5.1.3, §5.7 |
| D-4196 | Hamka 3:138 — sejarah (Iskandar, Octavianus, Thibrinah, Ibnu Taimiyah, Belanda-Jepang); takwa = kewaspadaan; 6.016 kar, proper 5.837, hal. 931–933 | §5.1.3 |
| D-4197 | Hamka 3:139 — "maka datanglah ayat ini" (narasi implisit); 70 syuhada Uhud; iman modal tunggal; 711 kar, proper 610, hal. 933 | §5.1.3, §5.8 |
| D-4198 | Hamka 3:140 — hari kalah/menang bergilir; syuhada hidup/mati; 2.053 kar, proper 1.919, hal. 933–934 | §5.1.3 |
| D-4199 | Hamka: `(pangkal ayat 136)` = 2 di seluruh berkas (612627 pembuka segmen; 2028987 kutipan silang QS 4:136 — bukan penanda segmen); D-3902/D-3903 tetap TERBUKA (halaman 901 = 0; "930" sebagai penanda halaman = 0 di wilayah ini) | §5.1.1 |
| D-4200 | Hamka: header halaman 106 kar (4 marker); ekor kutipan 592 kar; Arab 0; total 12.736 kar, proper formula ≈ 12.038 kar | §5.1.1 |
| D-4201 | Mishbah 3:136 memakai blok gabung 135–136 (norm 4.991 kar; proper ≈ 4.846 kar bersama 135 — DIKUNCI dossier lalu) | §5.2.1–§5.2.2 |
| D-4202 | Mishbah AYAT 137-138 blok gabung (norm 4.636 kar; derau 130; header 45; ekor "KELOMPOK VIII (" 14; proper ≈ 4.447 kar bersama 137+138; sunnatullah = hukum kemasyarakatan; Alexis Carrel); KELOMPOK VII berakhir di 138 | §5.2.1–§5.2.2 |
| D-4203 | Mishbah AYAT 139-141 blok gabung (norm 8.224 kar; derau 166; header 133; proper ≈ 7.925 kar bersama 139+140+141; syuhada = disaksikan/menyaksikan; Jabir ibn Abdillah); KELOMPOK VIII dibuka 139 | §5.2.1–§5.2.2 |
| D-4204 | Mishbah pdftotext AYAT 136–141 = 0 semua; AYAT 142 = 1 — pdftotext BUKAN saksi pengganti | §5.2.3 |
| D-4205 | Tahlili 3:136 (724 kar; lima sifat) | §5.3 |
| D-4206 | Tahlili 3:137 (1.525 kar — terpanjang; sunatullah, sebab-musabab; "sebab-sebab diturunkannya azab" = pemakaian biasa) | §5.3, §5.8 |
| D-4207 | Tahlili 3:138 (758 kar; Uhud — Badar menang, Uhud lalai; Nabi pecah salah satu giginya) | §5.3 |
| D-4208 | Tahlili 3:139 (469 kar) | §5.3 |
| D-4209 | Tahlili 3:140 (804 kar) | §5.3 |
| D-4210 | Tahlili eq vs sq: pola Arab TIDAK MUNCUL (0 kar Arab kedua sumber di kelima ayat; 3:137 hanya selisih whitespace; 136/138 norm-sama; 139/140 identik) | §5.3 |
| D-4211 | Jalalayn 136–140 (341/580/181/392/847; 138 tersingkat 181 kar; 140 terpanjang 847 kar; 137 klaim asbab baru) | §5.5, §5.8 |
| D-4212 | Mokhtasar 136–140 (398/510/306/438/634) | §5.5 |
| D-4213 | Wajiz 3:136 (surga penuh kenikmatan) + 3:137 (sunan = hukum kemasyarakatan) + 3:138 (pesan-pesan Al-Qur'an) + 3:139 (motivasi) + 3:140 (syuhada = disaksikan/disaksi) | §5.5 |
| D-4214 | F-334 TEMUAN BARU: 3 8-gram bersama ringkas–Mishbah di 3:140 (rangkaian 10 kata "Kami pergilirkan di antara manusia agar mereka mendapat pelajaran bahwa"; Wajiz pos. kata 26–28, Mishbah pos. kata 461–463; frasa terjemahan Kemenag atas 3:140 itu sendiri); **DIADJUDIKASI koordinator 2026-12-01: BUKAN sinyal peminjaman — pengecualian kutipan terjemahan; status F-334 TIDAK BERUBAH** | §5.4 |
| D-4215 | Ringkas = Wajiz verbatim 5/5 (artefak: 138 "AL-Quran" vs "AL-Qu'ran") | §5.4 |
| D-4216 | Asbab: SATU klaim formal baru — Jalalayn 3:137 ("Ayat ini diturunkan berkenaan dengan kekalahan dalam perang Uhud") — TAHAN DRAF (§11 C) | §5.8 |
| D-4217 | Narasi implisit: Hamka 3:139 ("maka datanglah ayat ini", tanpa frasa "turun"); Hamka 3:138 "turun" ×2 adalah substring "keturunan"; semua "sebab" Hamka kausal | §5.8 |
| D-4218 | E8 tetap TERBUKA s.d. 3:140 — Hamka 3:137 "malaikat" ×1 (bantuan Uhud, merujuk 3:123–124); Mishbah 139–141 "malaikat" ×1 (menghadiri kematian syahid, pembahasan 3:140); "Jibril" = 0 di semua tafsir | §5.7 |

### §7.4 — Validasi (D-4219–D-4228)

| No. | Butir | Bukti |
|---|---|---|
| D-4219 | 5 akar baru (s-n-n, s-y-r, w-h-n, q-r-ḥ, d-w-l); total lab 532 → 537 (527 T, 10 D) | §4.3 |
| D-4220 | *bayna* 3:140:12 lokus baru saksi 72; saksi bebas tetap 99; tidak ada saksi baru | §4.5 |
| D-4221 | Bimas gagal ke-28; lubang 125 ayat (3:16–140) | §3.4, §6 |
| D-4222 | E8 tetap TERBUKA s.d. 3:140 | §5.7 |
| D-4223 | D-1472 174/174 strong | §5.6 |
| D-4224 | D-1503 tidak berubah (98/773 strip-۞, 97/772 keep-۞); 68 frasa unik (2-kata 28 + 3-kata 40) | §8 |
| D-4225 | Tidak ada batas mushaf baru (halaman 67, rukuk 55, rubʿ 27 berlanjut) | §3.8(f) |
| D-4226 | Mishbah 5/5 HADIR (136 blok gabung 135–136; 137–138 blok gabung; 139–141 blok gabung) | §5.2 |
| D-4227 | Ringkas = Wajiz verbatim 5/5; F-334 temuan baru 3 8-gram di 3:140 (DIADJUDIKASI: bukan sinyal peminjaman; status tidak berubah) | §5.4 |
| D-4228 | Tahlili eq vs sq: pola Arab TIDAK MUNCUL rentang ini | §5.3 |

## §8 — Paralelisme (D-1503)

**D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Kelima ayat grup ukuran 1 (tidak ada ayat-identik baru). Frasa unik (kata-murni, 1/1) rentang ini: **68** — 2-kata 28 + 3-kata 40 (3:136 = 14, 3:137 = 5, 3:138 = 5, 3:139 = 9, 3:140 = 35). Tautan terkuat:

- **3:136** ≡ 3:87 — *ulāika jazāuhum* 2/2; ≡ 29:58/39:74 — *ajru l-ʿāmilīna* 3/3; *tajrī min taḥtihā* 34/34; *l-anhāru khālidīna fīhā* 20/20.
- **3:137** ≡ 16:36 — *fasīrū fī l-arḍi* 2/2; *fa-unẓurū kayfa kāna* 4/4; ≡ 7:38 — *khalat min qablikum* 2/2; *kāna ʿāqibatu l-mukadhibīna* 4/4 (6:11, 16:36, 43:25).
- **3:138** ≡ 5:46 — *wahudan wamawʿiẓatun lil-muttaqīna* 2/2; *lilnnāsi wahudan* 3/3 (28:43, 45:20); *wamawʿiẓatun lil-muttaqīna* 4/4 (2:66, 5:46, 24:34).
- **3:139** ≡ 4:104 — *walā tahinū* 2/2; ≡ 41:30 — *walā taḥzanū* 2/2; ≡ 47:35 — *wa-antumu l-aʿlawna* 2/2; *in kuntum muʾminīna* 16/16.
- **3:140** ≡ 3:57 — *wa-l-lahu lā yuḥibbu l-ẓālimīna* 2/2; *lā yuḥibbu l-ẓālimīna* 3/3 (42:40); ≡ 57:25 — *waliyaʿlama l-lahu* 2/2; *bayna l-nāsi* 7/7.

## §9 — Putusan koordinator (DIKUNCI koordinator 2026-12-01)

1. **Lima akar baru — DIKUNCI sebagai TERVALIDASI** — s-n-n, s-y-r, w-h-n, q-r-ḥ, d-w-l (total lab 532 → **537**; 527 T, 10 D) — **beserta terjemahan lema §4.8** (sunan "sunah-sunah (Allah) / ketentuan-ketentuan (Allah)"; sāra "berjalan / mengembara"; wahana "(merasa) lemah"; qarḥ "luka"; dāwala "mempergilirkan"). 0-hit pola eksak diverifikasi ulang koordinator untuk kelimanya (D-4178–D-4182). **k-y-f BUKAN akar** (kayfa = fungsi, preseden A-2203) (D-4183).
2. ***bayna* 3:140:12 = lokus baru saksi 72 — DIKUNCI (bukan saksi baru).** Preseden lokus baru saksi 72: *bayna* 3:13:19 (D-2279), *baynahum* 3:19:18 (D-2360), *baynahum* 3:23:14, *baynahā/wa-baynahu* 3:30:17–18, *bayna* 3:50:3. Tidak ada lokus *idh*/*wa-idh* — D-1509/B5 tidak terpicu. Saksi bebas berikutnya tetap **99** (D-4184, D-4193).
3. **Asbab baru Jalalayn 3:137 — TAHAN DRAF — DIKUNCI.** "Ayat ini diturunkan berkenaan dengan kekalahan dalam perang Uhud" — klaim asbab formal baru (satu-satunya rentang ini), TAHAN DRAF sampai verifikasi dari sumber asbab primer (§11 C) (D-4216). Narasi implisit Hamka 3:139 ("maka datanglah ayat ini") dicatat sebagai narasi nuzul implisit, bukan klaim asbab formal (D-4217).
4. **F-334 temuan baru — DIADJUDIKASI: BUKAN sinyal peminjaman; status F-334 TIDAK BERUBAH.** 3 8-gram bersama ringkas–Mishbah di 3:140 membentuk satu rangkaian 10 kata "Kami pergilirkan di antara manusia agar mereka mendapat pelajaran bahwa" — **frasa terjemahan Kemenag atas 3:140 itu sendiri** (bandingkan R33: "Kami pergilirkan di antara manusia (agar mereka mendapat pelajaran)"), dikutip kedua tafsir sebagai render ayat, bukan uraian komentar yang disalin. Buktinya: sesudah kata "bahwa" keduanya berpisah (Wajiz: "Allah pengatur segalanya"; Mishbah: "Kamilah yang mengatur segalanya") — wording mandiri di luar kutipan ayat. Sejalan dengan preseden adjudikasi 3:41–45 (render ayat bukan peminjaman) dan D-3781 (3:108, parafrase konvergen). Hitungan mentah 3 8-gram pada 3:140 tetap tercatat di §5.4 sebagai catatan metode (D-4214); **F-334 sebagai temuan lab ("ringkas = Wajiz verbatim") tetap berdiri**, dengan catatan adjudikasi ini sebagai **pengecualian kutipan terjemahan** (D-4214, D-4227).
5. **Bimas gagal ke-28 (lubang 125 ayat, 3:16–140) — TERBUKA, eskalasi ke agen induk — DIKUNCI** (perlu pembacaan langsung Bimas — live browser — untuk 2019/latin/catatan kaki/waqf 3:136–140) (D-4221).
6. **Tahlili eq vs sq: pola Arab TIDAK MUNCUL rentang ini — DIKUNCI** (0 kar Arab kedua sumber di kelima ayat; 3:137 hanya selisih whitespace) — variasi sumber, bukan kesalahan lab (D-4210, D-4228).
7. **Mishbah 136–140 berbagi blok gabung (tidak SEIMBANG penuh) — DIKUNCI** sebagai 5/5 HADIR dengan caveat (136 blok gabung 135–136; 137–138 blok gabung; 139–141 blok gabung); KELOMPOK VII berakhir di 138, KELOMPOK VIII dibuka 139 (D-4226).
8. **Hamka `(pangkal ayat 136)` = 2 — DIKUNCI** (612627 pembuka segmen; 2028987 kutipan silang QS 4:136, bukan penanda segmen); D-3902/D-3903 tetap TERBUKA (D-4199).
9. **Hamka 3:136 blok kutip tengah 1.204 kar — DIKUNCI** (komentar murni ≈ 751 kar, bukan 1.955 kar formula; pengantar "Sekarang kembali lagi..." + kutipan 137 adalah pembuka komentar 137 yang tercetak sebelum penanda `(ayat 137)`) (D-4194).
10. **E8 tetap TERBUKA s.d. 3:140 — DIKUNCI** (2 hit "malaikat" baru — Hamka 3:137 bantuan Uhud, Mishbah 139–141 menghadiri kematian syahid — keduanya bukan tutup 3:47; "Jibril" = 0) (D-4218, D-4222).
11. **Bayna mismatch n-w-s vs ʾ-n-s ×2 (3:138:3, 3:140:13) — DIKUNCI** (QAC n-w-s dipertahankan sebagai standar lab; Bayna ʾ-n-s dicatat sebagai perbedaan analisis akar; preseden 3:110:5, 3:134:10) (D-4185).
12. **Pola AQC U+06ED BARU — DIKUNCI** (8 tambahan rentang ini, AQC saja, 7 sesudah ḍammatan + 1 sesudah fatḥatan; Tanzil tetap 1) — pola AQC baru, berbeda dari pola U+06E2 rentang-rentang sebelumnya (D-4161–D-4163).

---
*Dossier selesai 2026-12-01. Nomor D berikutnya: D-4229. Saksi ẓarf bebas berikutnya: 99.*
