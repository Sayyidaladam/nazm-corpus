# Dossier Ali 'Imran — QS 3:161–165

**Rentang:** QS 3:161–165 (5 ayat). **Butir DRAF:** D-4565–D-4659 (95 butir, §7).
**Status dossier:** SELESAI, menunggu verifikasi koordinator 2026-12-01.
**Berkas kerja:** `analisis-teks-3-161-165.py` + `analisis-teks-3-161-165.json` / `-posisi.json` (teks), `fetch-3-161-165-qac.py` + `qac-3-161-165/` (87 halaman morfologi) + `parse-qac-3-161-165.py` / `.txt` + `morph-rows-3-161-165.json` (anotasi), `bayna-3-161-165.py` / `.json` / `.txt` (Bayna), `fetch-3-161-165.py` + `qc-3-161-165/` + `aqc-3-{161..165}.json` + `aqc-id-3-{161..165}.json` + `banding-3-161-165.py` / `.txt` (QC/AQC), `analisis-tafsir-3-161-165.py` / `.txt` + `hamka-3-161-165-segments.json` / `.txt` + `mishbah-3-161-165-segments.json` / `.txt` + `surahquran-3-161-165-parsed.json` (tafsir), `verifikasi-akar-baru-3-161-165.py` / `.txt` + `qac-verif-akar-3-161-165/` (akar baru), `paralel-3-161-165.py` / `.txt`, `gen-tabel-4-1-3-161-165.py` (generator tabel §4.1).

## Ringkasan eksekutif

- **Rentang: 3:161–165, 5 ayat.** Token: **87** (3:161 = 21; 3:162 = 13; 3:163 = 8; 3:164 = 25; 3:165 = 20). QAC = Quran.com API v4 (kata saja) = Bayna.co = Tanzil = 87, selisih 0. **Kumulatif Surah 3 s.d. 3:165 = 2.842 token; Juz 4 s.d. 3:165 = 1.265 token; total lab 8.958 token + 29 kata Fatihah**. Token spasi mentah 93 − 6 tanda mandiri = 87. 3:164 ayat terpanjang rentang ini (25 token, 226 kar); 3:163 ayat terpendek rentang ini (8 token, 67 kar). Tanda mandiri rentang ini 6 (3:161 ۚ×2; 3:162 ۚ×1; 3:163 ۗ×1; 3:165 ۖ×1, ۗ×1).
- **Teks Arab 5/5 byte-identik Tanzil** (SHA-256 per ayat dihitung programatis dari berkas Tanzil). Syaddah 27, dagger-alif 12, waslah 12, maddah 2, U+06DF 2, U+0654 0, tatweel 0, U+06E2 2, U+06E6 1, U+06E5 0, U+06E7 0, U+06ED 0, U+06D5 0. **Tidak ada codepoint baru vs Surah 2.** **Kumulatif Surah 3: U+06E2 NAIK 29 → 31; U+06E6 NAIK 26 → 27; dagger NAIK 342 → 354; syaddah NAIK 890 → 917; waslah NAIK 601 → 613; maddah NAIK 181 → 183; U+06DF NAIK 153 → 155; sukun NAIK 1.296 → 1.337; U+06E5 tetap 22; U+06E7 tetap 6; U+06ED tetap 1; U+0654 tetap 29; tatweel tetap 35.** Quran.com `text_uthmani` strict **1/5**, 5/5 setelah strip tatweel; seri Surah 3: 40/160. AlQuranCloud `quran-uthmani` **1/5** — **tambahan U+06E2 ×4, U+06ED ×3**; **TIDAK ada pola penghapusan** rentang ini. Bayna.co **21/13/8/25/20** tombol mentah = QAC 5/5.
- **Akar baru: DUA (gh-l-l, s-kh-ṭ). Total akar lab NAIK 554 → 556 (546 TERVALIDASI, 10 DRAF) bila dikunci koordinator.** Rentang: 42 akar berkonten berbeda, 43 lema (1 akar berlema 2: ṣ-w-b *aṣāba*/*muṣība*); lokus DRAF 6 (semuanya ʾ-l-h). Komposisi: **57 berkonten (51 T + 6 D) + 29 fungsi + 1 nama diri (Jahannam 3:162:11) = 87**. Verifikasi keberadaan: **40/42 akar HIT** pola eksak `| akar |` atas 633 berkas `.md` di `hidden_files`; 2 akar 0-hit diverifikasi jalur 2/3 (pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat §4.7).
- **Ẓarf: DUA saksi baru DIKUNCI (104, 105) + SATU lokus baru saksi 74.** *yawma* 3:161:11 (T, berakar y-w-m) = **saksi 104 (DIKUNCI)** (preseden: lokus *yawma* masing-masing dinomori tersendiri — saksi 6/8, 32, 86, 92, 100). *ʿinda* 3:163:3 (LOC, berakar ʿ-n-d) = **saksi 105 (DIKUNCI)** (penomoran per-lokus B2; preseden saksi ʿinda 76/77/82, 101). *idh* 3:164:6 (T, tanpa akar) = **lokus baru saksi 74** (aturan maju D-1509/B5, opsi b; tanpa nomor baru). *ʿindi* 3:165:13 (N) BUKAN saksi; *awalammā* 3:165:1 (*lammā*) BUKAN saksi; *qablu* 3:164:22 (N) BUKAN saksi. Saksi bebas berikutnya **106**.
- **Batas mushaf baru: TIDAK ADA.** Halaman 71 berlanjut (3:161–165 halaman 71); rukuk 58 berlanjut; rubʿ 28 berlanjut (dibuka 3:153); juz 4, hizb 7 berlanjut (QC + AQC sepakat). Waqf kumulatif Tanzil s.d. 3:165 = 664 (ۖ213/ۗ181/ۚ229/ۙ6/ۘ4/ۛ4/۞27; delta ۖ+1, ۗ+2, ۚ+3). Surah 3 saja s.d. 3:165 = 174 (ۖ52/ۗ64/ۚ50/۞8).
- **Lubang Bimas berlanjut (ketiga puluh tiga kalinya):** API 403 (34 byte, `{"code":403,"message":"Forbidden"}`), shell Angular 4.999 byte (ukuran sama persis dengan lubang ke-13 s.d. ke-32; 4.999 byte). Terjemahan 2019, latin, catatan kaki, waqf 3:161–165 TIDAK TERSEDIA (kosong, bukan DRAF-dari-payload). Catatan kaki terakhir terverifikasi tetap no. 86 (3:13). Lubang kini 150 ayat (3:16–165).
- **Tafsir 5/5 HADIR — Hamka SEIMBANG (5 segmen terpisah), Mishbah TIDAK SEIMBANG penuh (162–163 GABUNG).** Hamka 5/5 (total segmen 20.889 kar; komentar proper 18.978 kar; halaman 978–985), **Mishbah 4 blok untuk 5 ayat** (norm 4.825/3.133/6.125/2.800 kar; proper ≈ 4.639/2.964/5.812/2.696 kar; total proper ≈ 16.111 kar), tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5. **Pola equran menghilangkan matn Arab MUNCUL rentang ini** — 3:161: eq 0 vs sq 690 kar Arab (2 hadith Muslim); 3:162: eq 0 vs sq 272 kar Arab (QS 13:19 + 28:61); 163/164: 0/0; 165 norm-sama. **Pola ringkas–Mishbah (F-334): TIDAK ADA temuan — 0 8-gram bersama di semua ayat.** **Ringkas = Wajiz verbatim 5/5** (hanya artefak: spasi sebelum koma di qurano 163; apostrof lurus + spasi di qurano 164; gaya kutip di qurano 165). **D-1472 kini 199/199 strong** (194+5).
- **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi** di 3:47–3:165 (TERBUKA) — "malaikat" (case-insensitive) = **8 hit baru rentang ini** (Mishbah AYAT 164 ×6, Mishbah AYAT 165 ×1, Jalalayn 3:164 ×1) — semuanya tentang rasul dari kalangan malaikat (QS 6:9, 17:95) atau madad malaikat, BUKAN penutup/kelanjutan ujaran malaikat 3:47; "Jibril" (case-insensitive) = **0 di semua tafsir rentang ini**.
- **Asbab baru — KLAIM FORMAL untuk 3:161 (tindak lanjut rujukan maju Jalalayn 3:160).** Hamka 3:161 mencatat **TIGA riwayat sebab turun 3:161** (TAHAN DRAF): (1) Abu Dawud/at-Tirmidzi/Ibn Jarir dari Ibn Abbas — selendang wol merah (*khathifah*) hilang di Badar — riwayat ini **didha'ifkan** oleh setengah ahli tafsir, sebab riwayat Ibn Abbas itu mengenai Uhud; (2) dikuatkan al-Kalbi dan Muqatil — Uhud: para pemanah menyangka rampasan tidak dibagikan kepada mereka — "Karena itu, turunlah ayat ini"; (3) Ibn Jarir dari al-Dhahhak — para pengintai yang tidak hadir saat pembagian rampasan — "Maka turunlah ayat ini". **Latar Badar vs Uhud BERBEDA antar sumber** (Jalalayn 3:160: Uhud; tahlili 3:161: Badar; Wajiz 3:161: Uhud; Hamka: keduanya dicatat). Tahlili 3:161 membuka dengan narasi selimut merah Badar **tanpa frasa "turun"** (narasi implisit, bukan klaim formal). Hamka 3:163 "ayat Khiyar" (QS 33:28-29) adalah rujukan silang, BUKAN asbab 3:163. Semua asbab TAHAN DRAF sampai verifikasi primer.
- **Paralelisme: D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Tidak ada ayat-identik baru (kelima ayat grup ukuran 1). Tautan terkuat: 3:161 ≡ 2:281 (*thumma tuwaffā kullu nafsin mā kasabat* 2/2, *wahum lā yuẓlamūna* 11/11); 3:162 ≡ 8:16 (*l-lahi wamawāhu jahannamu* 2/2); 3:163 ≡ 2:96/5:71 (*baṣīrun bimā yaʿmalūna* 3/3); 3:164 ≡ 62:2 (*yatlū ʿalayhim āyātihi wayuzakkīhim wayuʿallimuhumu l-kitāba wal-ḥikmata* 2/2, *wa-in kānū min qablu lafī ḍalālin mubīnin* 2/2) dan ≡ 2:129 (*fīhim rasūlan* 3/3, *wayuʿallimuhumu l-kitāba* 3/3); 3:165 ≡ 4:29/24:61 (*anfusikum inna* 3/3) dan *l-laha ʿalā kulli shayin qadīrun* 11/11 (substring 22). Frasa unik (1/1) rentang ini: **69** — 2-kata 28 + 3-kata 41 (3:161 = 17, 3:162 = 13, 3:163 = 3, 3:164 = 15, 3:165 = 21).
- **95 butir DRAF baru D-4565–D-4659** (§7 sekuensial).

## §1 — Metadata

| Butir | Isi |
|---|---|
| Rentang | QS 3:161–165 (5 ayat) |
| Juz | Juz 4 (dibuka 3:93; s.d. 3:165 = 1.265 token) |
| Token | 87 (21/13/8/25/20) |
| Kumulatif Surah 3 | 2.842 (2.755 s.d. 3:160 + 87) |
| Kumulatif Juz 4 | 1.265 (1.178 s.d. 3:160 + 87) |
| Total lab | 8.958 token + 29 kata Fatihah (8.871 + 87) |
| Akar lab | **556 (546 TERVALIDASI, 10 DRAF)** — NAIK dari 554 (2 akar baru, DIKUNCI koordinator 2026-12-01) |
| Akar rentang | 42 berbeda, 43 lema (1 akar berlema 2) |
| Lokus DRAF | 6 (semuanya ʾ-l-h) |
| Nama diri | 1 (Jahannam 3:162:11) |
| Saksi ẓarf baru | **saksi 104 (*yawma* 3:161:11) + saksi 105 (*ʿinda* 3:163:3); *idh* 3:164:6 = lokus baru saksi 74 (tanpa nomor baru); saksi bebas berikutnya 106** |
| Halaman mushaf | 71 (berlanjut; dibuka 3:158) — TIDAK ADA halaman baru |
| Rukuk | 58 (berlanjut; dibuka 3:156) — TIDAK ADA rukuk baru |
| Rubʿ / hizb | 28 (berlanjut; dibuka 3:153); hizb 7 |
| Catatan kaki terakhir terverifikasi | no. 86 (3:13) |
| Bimas | GAGAL ke-33 (403 + shell Angular 4.999 byte) — 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Tafsir | Hamka 5/5 SEIMBANG (20.889 kar; proper 18.978 kar; halaman 978–985 DRAF), **Mishbah 4 blok untuk 5 ayat (162–163 GABUNG — TIDAK SEIMBANG penuh)**, tahlili 5/5 (pola Arab MUNCUL di 161–162), ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5 |
| F-334 | **TIDAK ADA temuan: 0 8-gram bersama di semua ayat** |
| D-1472 | **199/199 strong** (194+5) |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah); tidak ada ayat-identik baru |
| Nomor D berikutnya | D-4660 |

## §2 — Standar edisi

Sama seperti dossier 3:156–160 dan seluruh seri Ali 'Imran (standar-korpus.md): teks Arab dari berkas Tanzil Uthmani v1.1 yang diunduh (SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — terverifikasi cocok sesi ini); morfologi QAC Leeds `wordmorphology.jsp` disilang Quran.com API v4 dan Bayna.co; terjemahan Kemenag 2019 dari bacaan langsung Bimas (GAGAL — lubang ke-33, lihat §3.4); Inggris Saheeh International (Quran.com resource 20); transliterasi SKB 1987; tafsir Hamka/Quraish Shihab/Kemenag diringkas kata-kata sendiri; **uraian kosong TIDAK BOLEH diisi dari tafsir lain**; qiraat selain Hafs seluruhnya DRAF; rasm Utsmani lapis utama, imla'i belum diputuskan; klasifikasi ẓarf per lokus dari halaman morfologi QAC; definisi token = token QAC; tanda waqf mandiri bukan token (D-62); **semua nomor lokus memakai penomoran kata QAC, BUKAN penomoran spasi-mentah**. Putusan validasi 2026-12-01 (standar-korpus.md §11) dipatuhi: A1 ʾ-l-h TAHAN DRAF (6 lokus pada rentang ini tetap DRAF, tidak diputus; tidak ada lokus ʾ-kh-r, n-w-r, dh-w-y pada rentang ini); A2 n-w-s TAHAN DRAF (tidak ada lokus n-w-s pada rentang ini); A11 cakupan ṣ-l-w (DRAF hanya lema *aṣ-ṣalāh* — tidak ada lokus ṣ-l-w pada rentang ini, tidak terpicu); B1 D-48 tetap KONFLIK; B2 tolak konsolidasi saksi ʿinda (diterapkan sebagai prinsip per-lokus — *ʿinda* 3:163:3 dinomori tersendiri sebagai saksi 105 (DIKUNCI), bukan digabung ke saksi ʿinda yang sudah ada; *yawma* 3:161:11 dinomori tersendiri sebagai saksi 104 (DIKUNCI) — preseden lokus *yawma* masing-masing dinomori tersendiri, saksi 6/8, 32, 86, 92, 100; lihat §4.5); B3 terima n-d-y untuk 2:171:12 (tidak ada lokus *nidāʾ* pada rentang ini); B4 *kullamā* TAHAN DRAF untuk 2:87:17/2:100:1 (tidak ada lokus *kullamā* pada rentang ini); B5 D-1509 TAHAN DRAF (aturan maju opsi b — *idh* 3:164:6 = lokus baru saksi 74, tanpa nomor baru; tidak ada lokus *wa-idh* pada rentang ini; lihat §4.5); C semua asbab TAHAN DRAF sampai verifikasi primer (SATU klaim asbab formal baru untuk 3:161 — tiga riwayat Hamka — ditambah narasi implisit tahlili 3:161 dan Wajiz 3:161; lihat §5.8); F4 penilaian koordinator Juz 3 diterima, klausul f-ʾ-y MOOT (tidak ada lokus f-ʾ-y pada rentang ini); F5 F-334 DITERIMA sebagai temuan lab (0 8-gram bersama rentang ini — TIDAK ADA temuan baru; lihat §5.4); E8 ujaran malaikat 3:47 tetap TERBUKA (8 hit "malaikat" baru diadjudikasi sebagai pembahasan rasul-malaikat/madad malaikat, bukan penutup ujaran — lihat §5.7). **Muqaddimah Juz 4 (10.644 kar) sudah tercatat di dossier 3:91–95** (standar-korpus.md §11, catatan koordinator — cetakan Al-Azhar memulai Juz 4 pada 3:92, mushaf standar pada 3:93) — **dirujuk ulang di sini (§5.1.2), jangan hitung ganda**. **Metode yang berlaku:** strong-normalizer D-1472 kupas "?", ’/', ".", '"', "!" di ujung (berulang, bersama spasi); pemeriksaan E8 case-insensitive ("malaikat" DAN "Malaikat"). **Metode yang berlaku (diputuskan koordinator 2026-12-01): set pola pencarian asbab = 10 frasa** — "asbab", "sebab turun", "turun berkenaan dengan", "diturunkanlah ayat ini", "turunnya ayat", "sebab", "diturunkan", "turunlah ayat", "ayat ini turun", "turun ketika". Kesepuluh pola diterapkan pada rentang ini (§5.8); hit baru tetap diadjudikasi manual. Narasi implisit tanpa frasa "turun" dicatat sebagai narasi nuzul implisit, bukan klaim asbab formal; klaim kronologi ("mula-mula/pertama diturunkan tentang ...") dicatat sebagai klaim kronologi nuzul, TAHAN DRAF sampai verifikasi dari sumber tartīb al-nuzūl. **Pengecualian kutipan terjemahan F-334 (adjudikasi koordinator D-4214, dossier 3:136–140; ditegaskan D-4290, dossier 3:141–145 dan D-4363, dossier 3:146–150):** 8-gram bersama yang merupakan frasa terjemahan Kemenag atas ayat itu sendiri (kutipan/render ayat yang dipakai kedua tafsir) BUKAN sinyal peminjaman — dicatat dengan nomor D sendiri sebagai catatan metode, status F-334 TIDAK BERUBAH sepihak; adjudikasi diserahkan ke koordinator. **Preseden adjudikasi glos bersama (D-4454–D-4456, dossier 3:151–155, DIKUNCI):** 8-gram bersama yang terdiri dari (i) wording ayat dan/atau (ii) glos kanonis yang merupakan penjelasan baku atas unsur ayat — yang akan dipakai tafsir mana pun atas ayat yang sama dengan kata-kata yang hampir identik — adalah penjelasan konvergen, BUKAN sinyal peminjaman; sinyal peminjaman yang sejati memerlukan wording komentar yang distintif/idiosinkratis yang sama persis di luar wording ayat dan glos baku. **Preseden hibrida (D-4552, dossier 3:156–160, DIKUNCI):** 8-gram 3:159 "dan bermusyawarahlah dengan mereka dalam urusan itu, yakni" — 7/8 kutipan terjemahan + kata pengantar glos generik ("yakni") — BUKAN sinyal peminjaman.

## §3 — Teks dan terjemahan

### §3.1 — Teks Arab (Tanzil, verbatim) dan hitungan token

Berkas Tanzil `hidden_files/tanzil/quran-uthmani-txt2.txt` terverifikasi SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (cocok) sebelum ekstraksi. Teks di bawah ini diekstrak programatis dari berkas itu, bukan disalin dari web (baris Arab disisipkan programatis dari berkas Tanzil; SHA-256 per ayat di bawah dihitung programatis dari berkas yang sama).

**3:161** — وَمَا كَانَ لِنَبِىٍّ أَن يَغُلَّ ۚ وَمَن يَغْلُلْ يَأْتِ بِمَا غَلَّ يَوْمَ ٱلْقِيَٰمَةِ ۚ ثُمَّ تُوَفَّىٰ كُلُّ نَفْسٍ مَّا كَسَبَتْ وَهُمْ لَا يُظْلَمُونَ

**3:162** — أَفَمَنِ ٱتَّبَعَ رِضْوَٰنَ ٱللَّهِ كَمَنۢ بَآءَ بِسَخَطٍ مِّنَ ٱللَّهِ وَمَأْوَىٰهُ جَهَنَّمُ ۚ وَبِئْسَ ٱلْمَصِيرُ

**3:163** — هُمْ دَرَجَٰتٌ عِندَ ٱللَّهِ ۗ وَٱللَّهُ بَصِيرٌۢ بِمَا يَعْمَلُونَ

**3:164** — لَقَدْ مَنَّ ٱللَّهُ عَلَى ٱلْمُؤْمِنِينَ إِذْ بَعَثَ فِيهِمْ رَسُولًا مِّنْ أَنفُسِهِمْ يَتْلُوا۟ عَلَيْهِمْ ءَايَٰتِهِۦ وَيُزَكِّيهِمْ وَيُعَلِّمُهُمُ ٱلْكِتَٰبَ وَٱلْحِكْمَةَ وَإِن كَانُوا۟ مِن قَبْلُ لَفِى ضَلَٰلٍ مُّبِينٍ

**3:165** — أَوَلَمَّآ أَصَٰبَتْكُم مُّصِيبَةٌ قَدْ أَصَبْتُم مِّثْلَيْهَا قُلْتُمْ أَنَّىٰ هَٰذَا ۖ قُلْ هُوَ مِنْ عِندِ أَنفُسِكُمْ ۗ إِنَّ ٱللَّهَ عَلَىٰ كُلِّ شَىْءٍ قَدِيرٌ

| Ayat | Token | Karakter | Byte | SHA-256 |
|---|---|---|---|---|
| 3:161 | 21 | 157 | 292 | `9376a1452149dda06d1ded0623bb245de53ffe8cb0916a059c7d23705114f2da` |
| 3:162 | 13 | 117 | 221 | `8fd50d98ccccc601b0e696097b13abd588b27b4ba6f568efbc78ee2df9e51971` |
| 3:163 | 8 | 67 | 126 | `d2d5ff9302df42cdb3b809cdda7ac09e5a2ab3c72fdefb2015f6db3659d2c1be` |
| 3:164 | 25 | 226 | 428 | `ef1c624e84b158b526e925fd55bd410079518774b81059889db9d850407649d6` |
| 3:165 | 20 | 166 | 311 | `abff038d9c0fb9eaadf75e887c3d40f7e0648e52175d1a9c9e9268d8e44a9d5` |

**Total rentang: 87 token** (21 + 13 + 8 + 25 + 20). **Kumulatif Surah 3 s.d. 3:165 = 2.842 token** (2.755 s.d. 3:160 + 87). **Kumulatif Juz 4 s.d. 3:165 = 1.265 token** (1.178 s.d. 3:160 + 87). **Total lab = 8.958 token + 29 kata Fatihah** (8.871 + 87). 3:164 ayat terpanjang rentang ini (25 token, 226 kar); 3:163 ayat terpendek rentang ini (8 token, 67 kar). Tanda mandiri rentang ini: 3:161 — ۚ×2 (sesudah kata QAC #5, #12); 3:162 — ۚ×1 (sesudah kata QAC #11); 3:163 — ۗ×1 (sesudah kata QAC #4); 3:164 — tidak ada; 3:165 — ۖ×1 (sesudah kata QAC #9), ۗ×1 (sesudah kata QAC #14) — total 6 tanda mandiri.

| Ayat | QAC | Token spasi mentah Tanzil | Tanda mandiri (bukan token) | Selisih QAC vs naif |
|---|---|---|---|---|
| 3:161 | 21 | 23 | 2 (ۚ×2) | 0 |
| 3:162 | 13 | 14 | 1 (ۚ×1) | 0 |
| 3:163 | 8 | 9 | 1 (ۗ×1) | 0 |
| 3:164 | 25 | 25 | 0 | 0 |
| 3:165 | 20 | 22 | 2 (ۖ×1, ۗ×1) | 0 |
| **Total** | **87** | **93** | **6** | **0** |

Selisih token spasi mentah (93) vs QAC (87) = 6, sepenuhnya dijelaskan 6 tanda mandiri. QAC = kata berjenis `word` pada array `words` Quran.com API v4 (21/13/8/25/20 — kata berjenis `end` di akhir tiap ayat dikeluarkan, konvensi yang sama seperti rentang sebelumnya); Bayna.co (tombol mentah 21/13/8/25/20 — tidak ada *yā* + *ayyuhā* yang perlu digabung rentang ini — lihat §3.8). Hitung naif atas seluruh Surah 3 s.d. 3:165: 3.020 token spasi − 174 tanda mandiri − 4 kata basmalah 3:1 (D-2086) = **2.842** — cocok dengan kumulatif (dihitung ulang sesi ini dari berkas Tanzil).

### §3.2 — Syaddah, tatweel, dan codepoint khusus (Tanzil)

**Syaddah 27; dagger-alif 12; waslah 12; maddah 2; sukun bundar U+06DF 2; hamzah-di-atas U+0654 0; tatweel 0; U+06E2 2; U+06E6 1; U+06E5 0; U+06E7 0; U+06ED 0; tanwin fathatan 1, dammatan 4, kasratan 6; sukun U+0652 41.** Per ayat (nomor kata = penomoran QAC — diverifikasi programatis dari berkas Tanzil, `analisis-teks-3-161-165-posisi.json`):

- **3:161** — syaddah 7 (kata QAC #3, #5, #10, #13, #14, #15, #17), dagger 2 (kata #12 `l-qiyāmati`, #14 `tuwaffā`), waslah 1 (kata #12), sukun 9 (kata #7 ×2, #8, #11, #12, #16, #18, #19, #21), kasratan 2 (kata #3 `linabiyyin`, #16 `nafsin`).
- **3:162** — syaddah 5 (kata #2, #4, #8, #9, #11), dagger 2 (kata #3 `riḍwāna`, #10 `wamawāhu`), waslah 4 (kata #2, #4, #9, #13), maddah 1 (kata #6 `bāa`), sukun 4 (kata #3, #10, #12, #13), kasratan 1 (kata #7 `bisakhaṭin`), **U+06E2 1 (kata #5 `kaman`)**.
- **3:163** — syaddah 2 (kata #4, #5), dagger 1 (kata #2 `darajātun`), waslah 2 (kata #4, #5), sukun 2 (kata #1, #8), dammatan 2 (kata #2 `darajātun`, #6 `baṣīrun`), **U+06E2 1 (kata #6 `baṣīrun`)**.
- **3:164** — syaddah 6 (kata #2, #3, #10, #15, #16, #25), dagger 3 (kata #14 `āyātihi`, #17 `l-kitāba`, #24 `ḍalālin`), waslah 4 (kata #3, #5, #17, #18), sukun 15 (kata #1, #5 ×2, #6, #8, #10, #11, #12, #13 ×2, #15, #17, #18 ×2, #22), **U+06DF 2 (kata #12 `yatlū`, #20 `kānū`)**, fathatan 1 (kata #9 `rasūlan`), kasratan 2 (kata #24 `ḍalālin`, #25 `mubīnin`), **U+06E6 1 (kata #14 `āyātihi`)**.
- **3:165** — syaddah 7 (kata #1, #3, #6, #8, #15, #16, #18), dagger 4 (kata #2 `aṣābatkum`, #8 `annā`, #9 `hādhā`, #17 `ʿalā`), waslah 1 (kata #16), maddah 1 (kata #1 `awalammā`), sukun 11 (kata #2, #4, #5, #6 ×2, #7 ×2, #10, #12, #14, #19), dammatan 2 (kata #3 `muṣībatun`, #20 `qadīrun`), kasratan 1 (kata #19 `shayin`).

**Tidak ada codepoint baru vs Surah 2** (himpunan codepoint rentang ini ⊆ himpunan Surah 2 — diverifikasi programatis atas seluruh 6.236 baris Tanzil). U+06D5 di teks Tanzil rentang ini = 0; **U+06D5 = 0 di seluruh berkas Tanzil** (dihitung ulang sesi ini). **Kumulatif Surah 3 s.d. 3:165: U+06E2 NAIK 29 → 31** (3:162 kata #5 `kaman`; 3:163 kata #6 `baṣīrun`); **U+06E6 NAIK 26 → 27** (3:164 kata #14 `āyātihi`); **dagger NAIK 342 → 354** (3:161 kata #12, #14; 3:162 kata #3, #10; 3:163 kata #2; 3:164 kata #14, #17, #24; 3:165 kata #2, #8, #9, #17); **syaddah NAIK 890 → 917; waslah NAIK 601 → 613; maddah NAIK 181 → 183; U+06DF NAIK 153 → 155; sukun NAIK 1.296 → 1.337; U+06E5 tetap 22; U+06E7 tetap 6; U+06ED tetap 1; U+0654 tetap 29; tatweel tetap 35** (tidak satu pun yang berubah).

### §3.3 — Transliterasi Latin Bimas — TIDAK TERSEDIA

Medan `latin` API Bimas untuk 3:161–165 **tidak dapat diperoleh sesi ini**: live re-fetch GAGAL (D-4569) dan tidak ada payload tersimpan untuk ayat-ayat ini. **Tidak ada latin yang dikutip di berkas ini.** Jangan isi dari Quran.com atau dari ingatan. Perlu pembacaan langsung ulang (live browser) seperti D-2106.

### §3.4 — Terjemahan Kemenag Edisi Penyempurnaan 2019 — TIDAK TERSEDIA

Medan `translation` API Bimas untuk 3:161–165 **tidak dapat diperoleh sesi ini** (alasan yang sama, D-4569). **Tidak ada terjemahan 2019 yang dikutip di berkas ini — baik verbatim maupun parafrasa.** Perbandingan redaksi §3.7 di bawah ini hanya memuat R33 dan pra-2019; kolom 2019 dikosongkan dengan sengaja dan ditandai TIDAK TERSEDIA. Perlu pembacaan langsung ulang (live browser).

### §3.5 — Catatan kaki Bimas — TIDAK DIKETAHUI

Apakah ada catatan kaki Kemenag di 3:161–165 **tidak diketahui sesi ini** (Bimas tidak terbaca; tidak ada payload). **Jangan tulis "tidak ada catatan kaki"** — itu klaim yang belum terverifikasi. Nomor catatan kaki terakhir yang terverifikasi tetap **no. 86 (3:13)**.

### §3.6 — Terjemahan Inggris — Saheeh International (Quran.com API v4, resource 20)

#### QS 3:161

It is not [attributable] to any prophet that he would act unfaithfully [in regard to war booty]. And whoever betrays, [taking unlawfully], will come with what he took on the Day of Resurrection. Then will every soul be [fully] compensated for what it earned, and they will not be wronged.

#### QS 3:162

So is one who pursues the pleasure of Allāh like one who brings upon himself the anger of Allāh and whose refuge is Hell? And wretched is the destination.

#### QS 3:163

They are [varying] degrees in the sight of Allāh, and Allāh is Seeing of whatever they do.

#### QS 3:164

Certainly did Allāh confer [great] favor upon the believers when He sent among them a Messenger from themselves, reciting to them His verses and purifying them and teaching them the Book [i.e., the Qur’ān] and wisdom,<sup foot_note=196076>1</sup> although they had been before in manifest error.

#### QS 3:165

Why [is it that] when a [single] disaster struck you [on the day of Uḥud], although you had struck [the enemy in the battle of Badr] with one twice as great, you said, "From where is this?" Say, "It is from yourselves [i.e., due to your sin]." Indeed, Allāh is over all things competent.

`<sup>` pada Saheeh: **1 di 3:164, 0 di ayat lain**. Petik ganda `"` Saheeh: **4 di 3:165, 0 di ayat lain**. U+00AD (soft hyphen) = 0 pada kelima Saheeh (diperiksa atas payload JSON mentah).

### §3.7 — Perbandingan redaksi: 2019 (TIDAK TERSEDIA) vs Quran.com resource 33 vs pra-2019

Resource 33 (R33) adalah redaksi ketiga, bukan saksi 2019. Teks R33 diambil verbatim dari payload API Quran.com v4; pra-2019 dari AlQuranCloud edisi `id.indonesian`. **Kolom 2019 dikosongkan dengan sengaja (TIDAK TERSEDIA — D-4569).**

- **3:161** — 2019: TIDAK TERSEDIA. / R33: 'Dan tidak mungkin seorang Nabi berkhianat (dalam urusan harta rampasan perang). Barang siapa berkhianat, niscaya pada hari Kiamat dia akan datang membawa apa yang dikhianatkannya. Kemudian setiap orang akan diberi balasan yang sempurna sesuai dengan apa yang dilakukannya, dan mereka tidak dizalimi.' / pra-2019: 'Tidak mungkin seorang nabi berkhianat dalam urusan harta rampasan perang. Barangsiapa yang berkhianat dalam urusan rampasan perang itu, maka pada hari kiamat ia akan datang membawa apa yang dikhianatkannya itu, kemudian tiap-tiap diri akan diberi pembalasan tentang apa yang ia kerjakan dengan (pembalasan) setimpal, sedang mereka tidak dianiaya.'
- **3:162** — 2019: TIDAK TERSEDIA. / R33: 'Maka adakah orang yang mengikuti keridaan Allah sama dengan orang yang kembali membawa kemurkaan dari Allah dan tempatnya di neraka Jahanam? Itulah seburuk-buruk tempat kembali.' / pra-2019: 'Apakah orang yang mengikuti keridhaan Allah sama dengan orang yang kembali membawa kemurkaan (yang besar) dari Allah dan tempatnya adalah Jahannam? Dan itulah seburuk-buruk tempat kembali.'
- **3:163** — 2019: TIDAK TERSEDIA. / R33: '(Kedudukan) mereka itu bertingkat-tingkat di sisi Allah, dan Allah Maha Melihat apa yang mereka kerjakan.' / pra-2019: '(Kedudukan) mereka itu bertingkat-tingkat di sisi Allah, dan Allah Maha Melihat apa yang mereka kerjakan.'
- **3:164** — 2019: TIDAK TERSEDIA. / R33: 'Sungguh, Allah telah memberi karunia kepada orang-orang beriman ketika (Allah) mengutus seorang Rasul (Muhammad) di tengah-tengah mereka dari kalangan mereka sendiri, yang membacakan kepada mereka ayat-ayat-Nya, menyucikan (jiwa) mereka, dan mengajarkan kepada mereka Kitab (Alquran) dan Hikmah (Sunah), meskipun sebelumnya, mereka benar-benar dalam kesesatan yang nyata.' / pra-2019: 'Sungguh Allah telah memberi karunia kepada orang-orang yang beriman ketika Allah mengutus diantara mereka seorang rasul dari golongan mereka sendiri, yang membacakan kepada mereka ayat-ayat Allah, membersihkan (jiwa) mereka, dan mengajarkan kepada mereka Al Kitab dan Al Hikmah. Dan sesungguhnya sebelum (kedatangan Nabi) itu, mereka adalah benar-benar dalam kesesatan yang nyata.'
- **3:165** — 2019: TIDAK TERSEDIA. / R33: 'Dan mengapa kamu (heran) ketika ditimpa musibah (kekalahan pada Perang Uhud), padahal kamu telah menimpakan musibah dua kali lipat (kepada musuh-musuhmu pada Perang Badar) kamu berkata, "Dari mana datangnya (kekalahan) ini?" Katakanlah, "Itu dari (kesalahan) dirimu sendiri." Sungguh, Allah Mahakuasa atas segala sesuatu.' / pra-2019: 'Dan mengapa ketika kamu ditimpa musibah (pada peperangan Uhud), padahal kamu telah menimpakan kekalahan dua kali lipat kepada musuh-musuhmu (pada peperangan Badar), kamu berkata: "Darimana datangnya (kekalahan) ini?" Katakanlah: "Itu dari (kesalahan) dirimu sendiri". Sesungguhnya Allah Maha Kuasa atas segala sesuatu.'

Penanda catatan kaki inline R33: **3:161 = 0, 3:162 = 0, 3:163 = 0, 3:164 = 0, 3:165 = 0**. Petik ganda `"` R33: **4 di 3:165, 0 di ayat lain**; pra-2019: **4 di 3:165, 0 di ayat lain**. U+00AD = 0 di semua teks R33 dan pra-2019 rentang ini (diperiksa dari JSON mentah — tidak perlu pembersihan). Catatan redaksi lain: R33 3:161 memakai "Dan tidak mungkin seorang Nabi berkhianat (dalam urusan harta rampasan perang)" + "Barang siapa berkhianat" + "niscaya pada hari Kiamat dia akan datang membawa apa yang dikhianatkannya" + "Kemudian setiap orang akan diberi balasan yang sempurna sesuai dengan apa yang dilakukannya" + "dan mereka tidak dizalimi" (pra-2019: "Tidak mungkin seorang nabi berkhianat dalam urusan harta rampasan perang" + "Barangsiapa yang berkhianat dalam urusan rampasan perang itu" + "maka pada hari kiamat ia akan datang membawa apa yang dikhianatkannya itu" + "kemudian tiap-tiap diri akan diberi pembalasan tentang apa yang ia kerjakan dengan (pembalasan) setimpal" + "sedang mereka tidak dianiaya"); R33 3:162 memakai "Maka adakah orang yang mengikuti keridaan Allah" + "sama dengan orang yang kembali membawa kemurkaan dari Allah" + "dan tempatnya di neraka Jahanam" + "Itulah seburuk-buruk tempat kembali" (pra-2019: "Apakah orang yang mengikuti keridhaan Allah" + "sama dengan orang yang kembali membawa kemurkaan (yang besar) dari Allah" + "dan tempatnya adalah Jahannam" + "Dan itulah seburuk-buruk tempat kembali"); R33 3:163 dan pra-2019 **identik** ("(Kedudukan) mereka itu bertingkat-tingkat di sisi Allah, dan Allah Maha Melihat apa yang mereka kerjakan"); R33 3:164 memakai "Sungguh, Allah telah memberi karunia kepada orang-orang beriman ketika (Allah) mengutus seorang Rasul (Muhammad) di tengah-tengah mereka dari kalangan mereka sendiri" + "yang membacakan kepada mereka ayat-ayat-Nya, menyucikan (jiwa) mereka" + "dan mengajarkan kepada mereka Kitab (Alquran) dan Hikmah (Sunah)" + "meskipun sebelumnya, mereka benar-benar dalam kesesatan yang nyata" (pra-2019: "Sungguh Allah telah memberi karunia kepada orang-orang yang beriman ketika Allah mengutus diantara mereka seorang rasul dari golongan mereka sendiri" + "yang membacakan kepada mereka ayat-ayat Allah, membersihkan (jiwa) mereka" + "dan mengajarkan kepada mereka Al Kitab dan Al Hikmah" + "Dan sesungguhnya sebelum (kedatangan Nabi) itu, mereka adalah benar-benar dalam kesesatan yang nyata"); R33 3:165 memakai "Dan mengapa kamu (heran) ketika ditimpa musibah (kekalahan pada Perang Uhud)" + "padahal kamu telah menimpakan musibah dua kali lipat (kepada musuh-musuhmu pada Perang Badar) kamu berkata" + "\"Dari mana datangnya (kekalahan) ini?\"" + "Katakanlah, \"Itu dari (kesalahan) dirimu sendiri.\"" + "Sungguh, Allah Mahakuasa atas segala sesuatu" (pra-2019: "Dan mengapa ketika kamu ditimpa musibah (pada peperangan Uhud)" + "padahal kamu telah menimpakan kekalahan dua kali lipat kepada musuh-musuhmu (pada peperangan Badar), kamu berkata: \"Darimana datangnya (kekalahan) ini?\"" + "Katakanlah: \"Itu dari (kesalahan) dirimu sendiri\"" + "Sesungguhnya Allah Maha Kuasa atas segala sesuatu" — pra-2019 memakai **"Darimana"** (satu kata) dan **"Maha Kuasa"** (dua kata)).

### §3.8 — Quran.com API v4 dan Bayna.co

#### (a) Quran.com `text_uthmani` (teks Arab)

| Ayat | Tanzil (kar) | QC (kar) | Sama strict? | Tatweel QC di atas Tanzil | Catatan |
|---|---|---|---|---|---|
| 3:161 | 157 | 158 | TIDAK | kata #12 | 1 tatweel tambahan; QC total 1 vs Tanzil 0 |
| 3:162 | 117 | 117 | YA | — | identik |
| 3:163 | 67 | 68 | TIDAK | kata #2 | 1 tatweel tambahan; QC total 1 vs Tanzil 0 |
| 3:164 | 226 | 229 | TIDAK | kata #14, #17, #24 | 3 tatweel tambahan; QC total 3 vs Tanzil 0 |
| 3:165 | 166 | 168 | TIDAK | kata #2, #9 | 2 tatweel tambahan; QC total 2 vs Tanzil 0 |
| **Total** | **733** | **740** | **1/5 strict; 5/5 sesudah strip tatweel** | **7** | QC total tatweel 7 vs Tanzil 0 |

Perbandingan ketat (`strip tatweel`): 3:161 = 1 tatweel; 3:162 = 0; 3:163 = 1 tatweel; 3:164 = 3 tatweel; 3:165 = 2 tatweel. Seri Surah 3 hingga 3:165: 40/160 (39/155 + 1/5). Selain tatweel itu byte-identik (diperiksa dari JSON mentah, kata-per-kata). Waqf Quran.com = Tanzil 5/5. `words` array `word` counts = QAC 21/13/8/25/20.

**Analisis tatweel Quran.com vs Tanzil (per kata, dari JSON mentah — `text_uthmani` tingkat ayat vs Tanzil):**

- **3:161** — QC tatweel 1 vs Tanzil 0 (tambahan 1: kata #12 `l-qiyāmati` QC `ٱلْقِيَـٰمَةِ` — tatweel 1× sebelum dagger-alif).
- **3:163** — QC tatweel 1 vs Tanzil 0 (tambahan 1: kata #2 `darajātun` QC `دَرَجَـٰتٌ` — tatweel 1× sebelum dagger-alif).
- **3:164** — QC tatweel 3 vs Tanzil 0 (tambahan 3: kata #14 `āyātihi` QC `ءَايَـٰتِهِۦ`, kata #17 `l-kitāba` QC `ٱلْكِتَـٰبَ`, kata #24 `ḍalālin` QC `ضَلَـٰلٍ` — tatweel 1× sebelum dagger-alif pada ketiganya).
- **3:165** — QC tatweel 2 vs Tanzil 0 (tambahan 2: kata #2 `aṣābatkum` QC `أَصَـٰبَتْكُم`, kata #9 `hādhā` QC `هَـٰذَا` — tatweel 1× sebelum dagger-alif pada keduanya).

**Pola:** semua tatweel tambahan QC jatuh pada kata yang mengandung dagger-alif (U+0670) — konsisten dengan pola rentang-rentang sebelumnya (QC menyisipkan tatweel sebelum dagger-alif).

#### (b) AlQuranCloud `quran-uthmani` (teks Arab)

| Ayat | Sama strict? | Selisih vs Tanzil |
|---|---|---|
| 3:161 | TIDAK | **U+06E2 ×1** (kata #16 `nafsin` — U+06E2 sesudah kasratan) |
| 3:162 | TIDAK | **U+06E2 ×1** (kata #7 `bisakhaṭin` — U+06E2 sesudah kasratan) |
| 3:163 | YA | identik |
| 3:164 | TIDAK | **U+06ED ×1** (kata #9 `rasūlan` — U+06ED sesudah fatḥatan) + **U+06E2 ×1** (kata #24 `ḍalālin` — U+06E2 sesudah kasratan) |
| 3:165 | TIDAK | **U+06ED ×2** (kata #3 `muṣībatun`, #20 `qadīrun` — U+06ED sesudah ḍammatan) + **U+06E2 ×1** (kata #19 `shayin` — U+06E2 sesudah kasratan) |

**AlQuranCloud `quran-uthmani` 1/5** (3:163 identik). Waqf AQC = Tanzil 5/5. **Pola AQC rentang ini — tambahan U+06E2 ×4** (sesudah kasratan: 3:161 #16, 3:162 #7, 3:164 #24, 3:165 #19) **+ U+06ED ×3** (sesudah fatḥatan: 3:164 #9; sesudah ḍammatan: 3:165 #3, #20). **TIDAK ada pola penghapusan** (buang tatweel + ganti U+0654 dengan hamzah polos) pada rentang ini — berbeda dengan 3:151–155 (kejadian ketiga pola itu di 3:152 kata #28).

#### (c) Bayna.co — 21/13/8/25/20

Tombol mentah: 3:161 = 21, 3:162 = 13, 3:163 = 8, 3:164 = 25, 3:165 = 20. **= QAC 5/5** (tidak ada *yā* + *ayyuhā* yang perlu digabung rentang ini). **0 `data-r` mismatch vs QAC**; **0 Bayna-r pada lokus tanpa-akar QAC**. Waqf Bayna = Tanzil 5/5.

#### (d) Saheeh International — per ayat

| Ayat | Karakter | `<sup>` | Petik `"` | U+00AD |
|---|---|---|---|---|
| 3:161 | 288 | 0 | 0 | 0 |
| 3:162 | 154 | 0 | 0 | 0 |
| 3:163 | 90 | 0 | 0 | 0 |
| 3:164 | 295 | 1 | 0 | 0 |
| 3:165 | 287 | 0 | 4 | 0 |

#### (e) Quran.com resource 33 (R33) — per ayat

| Ayat | Karakter | `<sup>` | Petik `"` | U+00AD |
|---|---|---|---|---|
| 3:161 | 299 | 0 | 0 | 0 |
| 3:162 | 177 | 0 | 0 | 0 |
| 3:163 | 105 | 0 | 0 | 0 |
| 3:164 | 371 | 0 | 0 | 0 |
| 3:165 | 321 | 0 | 4 | 0 |

#### (f) Pra-2019 (AlQuranCloud `id.indonesian`) — per ayat

| Ayat | Karakter | `<sup>` | Petik `"` | U+00AD |
|---|---|---|---|---|
| 3:161 | 346 | 0 | 0 | 0 |
| 3:162 | 188 | 0 | 0 | 0 |
| 3:163 | 105 | 0 | 0 | 0 |
| 3:164 | 380 | 0 | 0 | 0 |
| 3:165 | 318 | 0 | 0 | 0 |

#### (g) Batas mushaf

| Batas | Ayat dibuka | Status rentang ini |
|---|---|---|
| Halaman | 71 (dibuka 3:158) | berlanjut (QC `page_number` + AQC `page` sepakat: 71 untuk 3:161–165; rentang sebelumnya halaman 71) |
| Rukuk | 58 (dibuka 3:156) | berlanjut (QC `ruku_number` + AQC `ruku` sepakat: 58 untuk 3:161–165; rentang sebelumnya rukuk 58) |
| Rubʿ | 28 (dibuka 3:153) | berlanjut (QC `rub_el_hizb_number` + AQC `hizbQuarter` sepakat: 28 untuk 3:161–165) |
| Juz | 4 (dibuka 3:93) | berlanjut |
| Hizb | 7 | berlanjut |

**Waqf kumulatif Tanzil s.d. 3:165 = 664** (ۖ213/ۗ181/ۚ229/ۙ6/ۘ4/ۛ4/۞27; delta rentang ini ۖ+1, ۗ+2, ۚ+3). **Surah 3 saja s.d. 3:165 = 174** (ۖ52/ۗ64/ۚ50/۞8).

## §4 — Morfologi dan anotasi

### §4.1 — Tabel morfologi

| Lokus | Kata | Morfologi (QAC) | Akar | Lema | Kelas | Catatan |
|---|---|---|---|---|---|---|
| 3:161:1 | wamā | REM+NEG | — | — | fungsi |  |
| 3:161:2 | kāna | V | k-w-n | kāna | berkonten (T) |  |
| 3:161:3 | linabiyyin | P+N | n-b-ʾ | nabī | berkonten (T) |  |
| 3:161:4 | an | SUB | — | — | fungsi |  |
| 3:161:5 | yaghulla | V | gh-l-l | ghalla | berkonten (T) | **akar BARU** |
| 3:161:6 | waman | REM+COND | — | — | fungsi |  |
| 3:161:7 | yaghlul | V | gh-l-l | ghalla | berkonten (T) | **akar BARU** |
| 3:161:8 | yati | V | ʾ-t-y | atā | berkonten (T) |  |
| 3:161:9 | bimā | P+REL | — | — | fungsi |  |
| 3:161:10 | ghalla | V | gh-l-l | ghalla | berkonten (T) | **akar BARU** |
| 3:161:11 | yawma | N | y-w-m | yawm | berkonten (T) | **saksi 104 (DIKUNCI koordinator 2026-12-01)** (*yawma*, T berakar y-w-m — lihat §4.5, §9.2) |
| 3:161:12 | l-qiyāmati | N | q-w-m | qiyāmah | berkonten (T) | lema *qiyāmah* (preseden 3:51:8, 3:55:21) |
| 3:161:13 | thumma | CONJ | — | — | fungsi |  |
| 3:161:14 | tuwaffā | V | w-f-y | waffā | berkonten (T) | pasif → lema aktif *waffā* (bentuk II) |
| 3:161:15 | kullu | N | k-l-l | kull | berkonten (T) |  |
| 3:161:16 | nafsin | N | n-f-s | nafs | berkonten (T) |  |
| 3:161:17 | mā | REL | — | — | fungsi |  |
| 3:161:18 | kasabat | V | k-s-b | kasaba | berkonten (T) |  |
| 3:161:19 | wahum | CIRC+PRON | — | — | fungsi |  |
| 3:161:20 | lā | NEG | — | — | fungsi |  |
| 3:161:21 | yuẓ'lamūna | V+PRON | ẓ-l-m | ẓalama | berkonten (T) | pasif → lema aktif *ẓalama* (preseden 3:144:13) |
| 3:162:1 | afamani | INTG+SUP+REL | — | — | fungsi |  |
| 3:162:2 | ittabaʿa | V | t-b-ʿ | ittabaʿa | berkonten (T) |  |
| 3:162:3 | riḍ'wāna | N | r-ḍ-w | riḍwān | berkonten (T) | lema *riḍwān* (preseden 3:15:19) |
| 3:162:4 | l-lahi | PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:162:5 | kaman | P+REL | — | — | fungsi |  |
| 3:162:6 | bāa | V | b-w-ʾ | bāʾa | berkonten (T) |  |
| 3:162:7 | bisakhaṭin | P+N | s-kh-ṭ | sakhaṭ | berkonten (T) | **akar BARU** |
| 3:162:8 | mina | P | — | — | fungsi |  |
| 3:162:9 | l-lahi | PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:162:10 | wamawāhu | CONJ+N+PRON | ʾ-w-y | maʾwā | berkonten (T) | lema *maʾwā* (preseden 3:151:15) |
| 3:162:11 | jahannamu | PN | — | — | nama diri | nama diri (Jahannam) — PN tanpa akar |
| 3:162:12 | wabi'sa | REM+V | b-ʾ-s | baʾisa | berkonten (T) |  |
| 3:162:13 | l-maṣīru | N | ṣ-y-r | maṣīr | berkonten (T) |  |
| 3:163:1 | hum | PRON | — | — | fungsi |  |
| 3:163:2 | darajātun | N | d-r-j | daraja | berkonten (T) |  |
| 3:163:3 | ʿinda | LOC | ʿ-n-d | ʿinda | berkonten (T) | **saksi 105 (DIKUNCI koordinator 2026-12-01)** (*ʿinda*, LOC berakar ʿ-n-d — lihat §4.5, §9.2) |
| 3:163:4 | l-lahi | PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:163:5 | wal-lahu | REM+PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:163:6 | baṣīrun | N | b-ṣ-r | baṣīr | berkonten (T) |  |
| 3:163:7 | bimā | P+REL | — | — | fungsi |  |
| 3:163:8 | yaʿmalūna | V+PRON | ʿ-m-l | ʿamila | berkonten (T) |  |
| 3:164:1 | laqad | EMPH+CERT | — | — | fungsi |  |
| 3:164:2 | manna | V | m-n-n | manna | berkonten (T) |  |
| 3:164:3 | l-lahu | PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:164:4 | ʿalā | P | — | — | fungsi |  |
| 3:164:5 | l-mu'minīna | N | ʾ-m-n | muʾmin | berkonten (T) | lema *muʾmin* (partisip aktif bentuk IV) |
| 3:164:6 | idh | T | — | — | fungsi | lokus baru saksi 74 (aturan maju D-1509/B5, opsi b — lihat §4.5) |
| 3:164:7 | baʿatha | V | b-ʿ-th | baʿatha | berkonten (T) |  |
| 3:164:8 | fīhim | P+PRON | — | — | fungsi |  |
| 3:164:9 | rasūlan | N | r-s-l | rasūl | berkonten (T) |  |
| 3:164:10 | min | P | — | — | fungsi |  |
| 3:164:11 | anfusihim | N+PRON | n-f-s | nafs | berkonten (T) |  |
| 3:164:12 | yatlū | V | t-l-w | talā | berkonten (T) |  |
| 3:164:13 | ʿalayhim | P+PRON | — | — | fungsi |  |
| 3:164:14 | āyātihi | N+PRON | ʾ-y-y | āya | berkonten (T) |  |
| 3:164:15 | wayuzakkīhim | CONJ+V+PRON | z-k-w | zakkā | berkonten (T) |  |
| 3:164:16 | wayuʿallimuhumu | CONJ+V+PRON | ʿ-l-m | ʿallama | berkonten (T) | lema *ʿallama* bentuk II (preseden 3:79:24) |
| 3:164:17 | l-kitāba | N | k-t-b | kitāb | berkonten (T) |  |
| 3:164:18 | wal-ḥik'mata | CONJ+N | ḥ-k-m | ḥikma | berkonten (T) |  |
| 3:164:19 | wa-in | CIRC+COND | — | — | fungsi |  |
| 3:164:20 | kānū | V+PRON | k-w-n | kāna | berkonten (T) |  |
| 3:164:21 | min | P | — | — | fungsi |  |
| 3:164:22 | qablu | N | q-b-l | qabl | berkonten (T) | N (genitive noun) — berkonten, bukan saksi (preseden 3:137:4) |
| 3:164:23 | lafī | EMPH+P | — | — | fungsi |  |
| 3:164:24 | ḍalālin | N | ḍ-l-l | ḍalāl | berkonten (T) |  |
| 3:164:25 | mubīnin | ADJ | b-y-n | mubīn | berkonten (T) |  |
| 3:165:1 | awalammā | INTG+SUP+T | — | — | fungsi | CIRC+SUP+T — *lammā* bukan saksi (preseden 3:142:6) |
| 3:165:2 | aṣābatkum | V+PRON | ṣ-w-b | aṣāba | berkonten (T) | lema 1 dari 2 (lihat §4.2) |
| 3:165:3 | muṣībatun | N | ṣ-w-b | muṣība | berkonten (T) | lema 2 dari 2 (lihat §4.2) |
| 3:165:4 | qad | CERT | — | — | fungsi |  |
| 3:165:5 | aṣabtum | V+PRON | ṣ-w-b | aṣāba | berkonten (T) |  |
| 3:165:6 | mith'layhā | N+PRON | m-th-l | mithl | berkonten (T) |  |
| 3:165:7 | qul'tum | V+PRON | q-w-l | qāla | berkonten (T) |  |
| 3:165:8 | annā | INTG | ʾ-n-y | annā | berkonten (T) | berkonten (INTG berakar ʾ-n-y, aturan D-35; preseden 3:37:20, 3:40:3, 3:47:3) |
| 3:165:9 | hādhā | DEM | — | — | fungsi |  |
| 3:165:10 | qul | V | q-w-l | qāla | berkonten (T) |  |
| 3:165:11 | huwa | PRON | — | — | fungsi |  |
| 3:165:12 | min | P | — | — | fungsi |  |
| 3:165:13 | ʿindi | N | ʿ-n-d | ʿinda | berkonten (T) | N (genitive noun) — BUKAN saksi (preseden 3:7:40, 3:37:26, 3:126:14) |
| 3:165:14 | anfusikum | N+PRON | n-f-s | nafs | berkonten (T) |  |
| 3:165:15 | inna | ACC | — | — | fungsi |  |
| 3:165:16 | l-laha | PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:165:17 | ʿalā | P | — | — | fungsi |  |
| 3:165:18 | kulli | N | k-l-l | kull | berkonten (T) |  |
| 3:165:19 | shayin | N | sh-y-ʾ | shayʾ | berkonten (T) |  |
| 3:165:20 | qadīrun | N | q-d-r | qadīr | berkonten (T) |  |

Transliterasi per lokus menurut QAC; transliterasi lengkap ada di `parse-qac-3-161-165.txt` dan `morph-rows-3-161-165.json`. Tabel di atas dibangun programatis dari `morph-rows-3-161-165.json` (`gen-tabel-4-1-3-161-165.py`): transliterasi = token pertama tokenline QAC; kode morfologi = singkatan POS QAC dari tokenline; akar = akar QAC; lema = bentuk sitasi lab.

### §4.2 — Komposisi dan status

- **Total: 87 lokus = 57 berkonten + 29 fungsi + 1 nama diri.** Berkonten: 51 TERVALIDASI + 6 DRAF (semuanya ʾ-l-h: 3:162:4, 3:162:9, 3:163:4, 3:163:5, 3:164:3, 3:165:16). Per ayat: 3:161 — 13 berkonten (13 T + 0 D) + 8 fungsi; 3:162 — 9 berkonten (7 T + 2 D) + 3 fungsi + 1 nama diri; 3:163 — 6 berkonten (4 T + 2 D) + 2 fungsi; 3:164 — 16 berkonten (15 T + 1 D) + 9 fungsi; 3:165 — 13 berkonten (12 T + 1 D) + 7 fungsi.
- **42 akar berkonten berbeda, 43 lema** — 1 akar berlema 2 pada rentang ini (ṣ-w-b: *aṣāba* 3:165:2, 3:165:5, *muṣība* 3:165:3). Urutan kemunculan pertama: k-w-n *kāna*, n-b-ʾ *nabī*, gh-l-l *ghalla* (BARU), ʾ-t-y *atā*, y-w-m *yawm*, q-w-m *qiyāmah*, w-f-y *waffā*, k-l-l *kull*, n-f-s *nafs*, k-s-b *kasaba*, ẓ-l-m *ẓalama*, t-b-ʿ *ittabaʿa*, r-ḍ-w *riḍwān*, ʾ-l-h *Allāh* (D), b-w-ʾ *bāʾa*, s-kh-ṭ *sakhaṭ* (BARU), ʾ-w-y *maʾwā*, b-ʾ-s *baʾisa*, ṣ-y-r *maṣīr*, d-r-j *daraja*, ʿ-n-d *ʿinda*, b-ṣ-r *baṣīr*, ʿ-m-l *ʿamila*, m-n-n *manna*, ʾ-m-n *muʾmin*, b-ʿ-th *baʿatha*, r-s-l *rasūl*, t-l-w *talā*, ʾ-y-y *āya*, z-k-w *zakkā*, ʿ-l-m *ʿallama*, k-t-b *kitāb*, ḥ-k-m *ḥikma*, q-b-l *qabl*, ḍ-l-l *ḍalāl*, b-y-n *mubīn*, ṣ-w-b *aṣāba*, ṣ-w-b *muṣība* (lema 2), m-th-l *mithl*, q-w-l *qāla*, ʾ-n-y *annā*, sh-y-ʾ *shayʾ*, q-d-r *qadīr*.
- **Nama diri: 1** pada rentang ini — *jahannamu* 3:162:11 (Jahannam, PN tanpa akar).
- **Akar DRAF (6 lokus, 1 akar): ʾ-l-h ×6** — 3:162:4, 3:162:9, 3:163:4, 3:163:5, 3:164:3, 3:165:16 (A1, TAHAN DRAF).

### §4.3 — Akar baru

**DUA akar baru pada rentang ini** (pola eksak `| akar |` atas 633 berkas `.md` di `hidden_files` = 0 hit; verifikasi jalur 2/3 — pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat §4.7):

| Akar | Lema | Lokus pertama | Jumlah kejadian di Tanzil | Bukti (QAC + Tanzil-wide) |
|---|---|---|---|---|
| gh-l-l | ghalla | 3:161:5 | 16 tulen | QAC-verif 5:64:5, 5:64:6, 7:43:6, 69:30:2 tulen; FP 12:23:8 = gh-l-q — lihat §4.7 |
| s-kh-ṭ | sakhaṭ | 3:162:7 | 4 tulen | QAC-verif 5:80:13, 9:58:16, 47:28:5 tulen — lihat §4.7 |

**Total akar lab NAIK 554 → 556 (546 TERVALIDASI, 10 DRAF) bila dikunci koordinator.** Daftar 10 DRAF lab TIDAK berubah. Akar-akar baru diusulkan TERVALIDASI (§9 butir 1) — klasifikasi QAC di lokus pertama terverifikasi, dan klasifikasi Tanzil-wide kata-per-kata memakai morfologi QAC (lihat §4.7).

### §4.4 — Akar yang sudah ada

40 dari 42 akar rentang ini sudah ada di lab (pola eksak `| akar |` atas 633 berkas `.md` = ≥1 hit, tidak dihitung ulang; hitungan di bawah tidak termasuk tabel §4.1 rentang ini sendiri): b-w-ʾ (11), b-y-n (194), b-ʾ-s (36), b-ʿ-th (25), b-ṣ-r (38), d-r-j (8), k-l-l (93), k-s-b (51), k-t-b (222), k-w-n (318), m-n-n (12), m-th-l (83), n-b-ʾ (72), n-f-s (144), q-b-l (109), q-d-r (40), q-w-l (457), q-w-m (147), r-s-l (91), r-ḍ-w (36), sh-y-ʾ (196), t-b-ʿ (82), t-l-w (44), w-f-y (40), y-w-m (120), z-k-w (39), ʾ-l-h (721), ʾ-m-n (297), ʾ-n-y (16), ʾ-t-y (198), ʾ-w-y (3), ʾ-y-y (140), ʿ-l-m (374), ʿ-m-l (112), ʿ-n-d (112), ḍ-l-l (24), ḥ-k-m (96), ṣ-w-b (24), ṣ-y-r (13), ẓ-l-m (116) — seluruhnya TERVALIDASI (kecuali ʾ-l-h — DRAF warisan). Hit terkecil yang HIT: ʾ-w-y 3, d-r-j 8 — pencatatan akar lab yang sah, bukan akar baru.

### §4.5 — Saksi ẓarf: DUA saksi baru DIKUNCI (104, 105) + SATU lokus baru saksi 74

| Lokus | Bentuk | Label QAC | Akar | Perlakuan |
|---|---|---|---|---|
| 3:161:11 | *yawma* | N (T) | y-w-m | **saksi 104 (DIKUNCI)** — lihat bawah |
| 3:163:3 | *ʿinda* | LOC | ʿ-n-d | **saksi 105 (DIKUNCI)** — lihat bawah |
| 3:164:6 | *idh* | T | — (tanpa akar) | **lokus baru saksi 74** (aturan maju opsi b) — lihat bawah |

**Alasan:** *yawma* 3:161:11 (T, berakar y-w-m) adalah lokus ẓarf zaman yang berkonten (T) — preseden: lokus *yawma* masing-masing mendapat nomor baru (saksi 6/8, 32, 86, 92, 100 — terakhir *yawma* 3:155:5 = saksi 100, DIKUNCI) → **saksi 104 (DIKUNCI)** (§9.2). *ʿinda* 3:163:3 (LOC, berakar ʿ-n-d) adalah lokus ẓarf makan yang berkonten (T) — penomoran per-lokus B2; preseden saksi ʿinda 76/77/82 dan *ʿindanā* 3:156:19 = saksi 101 (DIKUNCI) → **saksi 105 (DIKUNCI)** (§9.2). *idh* 3:164:6 (T, tanpa akar) adalah lokus *idh* murni berikutnya — menurut aturan maju D-1509/B5 opsi b (diputuskan koordinator 2026-12-01, dossier 3:121–125) lokus *idh* murni melekat pada **saksi 74** (preseden lokus *idh* 3:8:6, 3:35:1, 3:122:1, 3:124:1, 3:152:5, 3:153:1) — **tanpa nomor baru**; D-1509 tetap TAHAN DRAF. Tidak ada lokus *wa-idh* pada rentang ini — *wa-idh* tetap tanpa nomor. **Saksi bebas berikutnya: 106.**

Lokus lain yang menyerupai ẓarf tetapi BUKAN saksi: *ʿindi* 3:165:13 dilabel QAC N (genitive noun, akar ʿ-n-d) — berkonten biasa, BUKAN saksi (preseden *ʿindi* 3:7:40, 3:37:26, 3:126:14); *awalammā* 3:165:1 (INTG+SUP+T) — *lammā* bukan saksi (preseden *walammā* 3:142:6, D-1509); *qablu* 3:164:22 dilabel QAC N (genitive noun, akar q-b-l) — berkonten biasa, BUKAN saksi (preseden *qablikum* 3:137:4).

### §4.6 — Catatan akar dan nama diri

- **ʾ-l-h — enam lokus DRAF** (3:162:4, 3:162:9, 3:163:4, 3:163:5, 3:164:3, 3:165:16) — TAHAN DRAF sesuai A1 (D-4586).
- **ṣ-w-b — dua lema** (D-4598): *aṣāba* (fiʿil bentuk IV, 3:165:2, 3:165:5) dan *muṣība* (nomina/partisip aktif bentuk IV, 3:165:3) — satu akar, dua lema.
- **Lema lain:** *nabī* untuk *linabiyyin* 3:161:3 (preseden 3:80:6); *qiyāmah* untuk *l-qiyāmati* 3:161:12 (preseden 3:51:8, 3:55:21); *riḍwān* untuk *riḍwāna* 3:162:3 (preseden 3:15:19); *maʾwā* untuk *wamawāhu* 3:162:10 (preseden 3:151:15); *ʿallama* bentuk II untuk *wayuʿallimuhumu* 3:164:16 (preseden 3:79:24); *muʾmin* untuk *l-muʾminīna* 3:164:5 (partisip aktif bentuk IV); *annā* untuk *annā* 3:165:8 (berkonten, INTG berakar ʾ-n-y, aturan D-35; preseden 3:37:20, 3:40:3, 3:47:3); *ʿinda* untuk *ʿindi* 3:165:13 (N, genitive noun — berkonten biasa, bukan saksi).
- **Bentuk pasif → lema aktif:** *tuwaffā* 3:161:14 → *waffā* (bentuk II); *yuẓlamūna* 3:161:21 → *ẓalama* (preseden 3:144:13) (D-4605).
- **Bayna.co: tombol mentah 21/13/8/25/20 = QAC** — **0 mismatch** Bayna vs QAC; **0 Bayna-r pada lokus tanpa-akar QAC**.

### §4.7 — Verifikasi akar baru

Metode: **verifikasi jalur 2/3** (pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat `verifikasi-akar-baru-3-161-165.py` / `.txt`). Peta karakter-karakter akar (setelah normalisasi *alif*/*hamzah*/*tāʾ marbūṭah* dan strip diacritics) digunakan untuk menghitung kandidat; tiap kandidat diklasifikasi **tulen/FP** dari morfologi QAC (bukan dari heuristik huruf). Klasifikasi QAC atas lokus-lokus di luar rentang ini diverifikasi langsung dari halaman `wordmorphology.jsp` (`qac-verif-akar-3-161-165/`, 8 halaman):

- **gh-l-l** — *yaghulla* 3:161:5, *yaghlul* 3:161:7, *ghalla* 3:161:10; **17 kandidat subsekuens, 16 tulen, 1 FP**. Tulen terverifikasi QAC = gh-l-l: 3:161:5, 3:161:7, 3:161:10 (rentang ini), **5:64:5 *maghlūlah***, **5:64:6 *ghullat***, **7:43:6 *ghill***, **69:30:2 *faghullūhu*** (keempatnya diverifikasi langsung), 7:157:27, 13:5:17, 15:47:6, 17:29:4, 34:33:24, 36:8:5, 40:71:2, 59:10:17, 76:4:5 — **16 tulen di seluruh Tanzil**. FP terverifikasi QAC: **12:23:8 *ghallaqat* = gh-l-q** (syaddah pada lām membuat subsekuens غلل cocok, tetapi akarnya gh-l-q).
- **s-kh-ṭ** — *bisakhaṭin* 3:162:7; **4 kandidat subsekuens, semuanya tulen**. Tulen terverifikasi QAC = s-kh-ṭ: 3:162:7 (rentang ini), **5:80:13 *sakhiṭa***, **9:58:16 *yaskhaṭūna***, **47:28:5 *askhaṭa*** (ketiganya diverifikasi langsung) — **4 tulen di seluruh Tanzil**.

**QAC 87/87 halaman morfologi berhasil di-fetch tanpa kekurangan** (lengkap tanpa head/tokenline hilang — D-4597). **Bayna.co: 0 `data-r` mismatch vs QAC**; **0 Bayna-r pada lokus tanpa-akar QAC** (D-4596).

### §4.8 — Terjemahan lema (DIKUNCI koordinator 2026-12-01)

| Akar | Lema | Terjemahan |
|---|---|---|
| gh-l-l | ghalla | berkhianat (dalam urusan harta rampasan perang)/berbuat curang |
| s-kh-ṭ | sakhaṭ | kemurkaan |

Dasar terjemahan yang DIKUNCI: gh-l-l — R33 3:161 "Dan tidak mungkin seorang Nabi berkhianat (dalam urusan harta rampasan perang)"; Saheeh "act unfaithfully [in regard to war booty]". s-kh-ṭ — R33 3:162 "kembali membawa kemurkaan dari Allah"; Saheeh "brings upon himself the anger of Allāh".

## §5 — Tafsir

### §5.1 — Hamka (Tafsir Al-Azhar), 5/5 SEIMBANG

#### §5.1.1 — Batas segmen dan ukuran

| Ayat | Offset norm (hamka02.txt) | Panjang segmen | Ekor kutipan | Komentar proper | Halaman (inferensi DRAF) |
|---|---|---|---|---|---|
| 3:161 | 737000–746899 | 9.898 kar | 107 kar | 9.723 kar | 978–979 |
| 3:162 | 746899–747812 | 912 kar | 64 kar | 814 kar | 981 |
| 3:163 | 747812–751291 | 3.478 kar | 69 kar | 3.390 kar | 982 |
| 3:164 | 751291–756106 | 4.814 kar | 51 kar | 3.391 kar | 983 |
| 3:165 | 756106–757894 | 1.787 kar | 93 kar | 1.660 kar | 985 |
| **Total** | | **20.889 kar** | **384 kar** | **18.978 kar** | |

Header halaman dalam segmen: 185 kar (7 penanda halaman: "978 Tafsir Al-Azhar" 19 kar @738333, "Surat Ali Imran (Ayat 161) 979" 30 kar @741363, "980 Tafsir Al-Azhar" 19 kar @744206, "Surat Ali Imran (Ayat 162-164) 981" 34 kar @747061, "982 Tafsir Al-Azhar" 19 kar @749977, "Surat Ali Imran (Ayat 164) 983" 30 kar @752640, "Surat Ali Imran (Ayat 165-167) 985" 34 kar @756489). Per segmen: 161: 3 item 68 kar; 162: 1 item 34 kar; 163: 1 item 19 kar; 164: 1 item 30 kar; 165: 1 item 34 kar. Arab chars = 0 di kelima segmen (diperiksa programatis). Penanda batas segmen: `(pangkal ayat 161)` di 737000, `(pangkal ayat 162)` di 746899, `(pangkal ayat 163)` di 747812, `(pangkal ayat 164)` di 751291, `(pangkal ayat 165)` di 756106; `(pangkal ayat 166)` di 757894 adalah batas akhir segmen 165 (awal segmen 166, di luar rentang ini). **Penanda halaman 984 TIDAK tertangkap regex header** — angka "984" hanya muncul di dalam blok derau segmen 164 (lihat D-4625: "ES 984" di tengah derau OCR), bukan sebagai penanda "984 Tafsir Al-Azhar". Halaman pada rentang ini 978–985 (penanda 978 ada di dalam segmen 161; penanda 985 di dalam segmen 165). Inferensi halaman per ayat di atas adalah DRAF (dari posisi penanda halaman dalam teks): segmen 161 dimulai di halaman 978 dan mencapai 980; segmen 162 dimulai di 980/981; segmen 163 dimulai di 981 dan mencapai 982; segmen 164 dimulai di 982 dan mencapai 983; segmen 165 dimulai di 983 dan mencapai 985.

**`(pangkal ayat 161)` = 2 di SELURUH `hamka02.txt`** — di norm 737000 (penanda segmen Ali 'Imran) dan di norm 2246271, kutipan silang QS 4:161 di pembahasan an-Nisa' ("An-Nisa' (Ayat 161) 1551 "Dan dengan sebab mereka makan riba...") — **bukan penanda segmen Ali 'Imran** (D-4623). **`(pangkal ayat 162)` = 2 di seluruh berkas** (746899 penanda segmen; 2252288 QS 4:162 kutipan silang — bukan penanda segmen). **`(pangkal ayat 163)` = 2 di seluruh berkas** (747812 penanda segmen; 2257221 QS 4:163 kutipan silang — bukan penanda segmen). **`(pangkal ayat 164)` = 2 di seluruh berkas** (751291 penanda segmen; 2263561 QS 4:164 kutipan silang — bukan penanda segmen). **`(pangkal ayat 165)` = 2 di seluruh berkas** (756106 penanda segmen; 2271538 QS 4:165 kutipan silang — bukan penanda segmen). **`(pangkal ayat 166)` = 2 di seluruh berkas** (757894 batas akhir segmen 165; 2273124 QS 4:166 kutipan silang — bukan penanda segmen). **Penanda halaman 901 = 0 di SELURUH berkas** (D-3902/D-3903 tetap TERBUKA).

**Caveat segmen 164 (D-4625):** angka proper 3.391 kar untuk 3:164 **sudah mengurangkan blok kutip + derau OCR sepanjang 1.342 kar** (rel 3338–4680) berisi terjemahan ayat 165–168 beserta derau OCR berat (termasuk penanda "984" di dalamnya; penanda (165) di 3338, (166) di tengah blok, (167) (168) sebelum "Tafsir Al-Azhar (Juzu' 4)"; derau "dog 2 2 s1 Dim has Li A 3 ne SAS..." di ujung blok) — bukan komentar atas 164. Komentar murni 0–3338 dan 4680–4814 dikurangi header 30 kar dan ekor kutipan 51 kar = 3.391 kar. Pola ini sejajar dengan blok 1.353 kar di segmen 3:160 (D-4531, terjemahan 3:161–164).

**Catatan derau kecil (tidak dikurangkan):** "TEIM" di dalam segmen 163 ("telah diperlihatkan kepada kita TEIM sifat kemuliaan Nabi" — derau OCR); tanda baca ", " sebelum kutipan 3:164 di ekor segmen 163 ("Maka berfirmanlah Tuhan selanjutnya: , "Sesungguhnya Allah telah berkenan...").

#### §5.1.2 — Muqaddimah Juz 4

Muqaddimah Juz 4 (10.644 kar) sudah tercatat di dossier 3:91–95 — **dirujuk ulang di sini, jangan hitung ganda**.

#### §5.1.3 — Ringkasan isi (kata-kata sendiri)

**3:161 (9.723 kar proper).** Di dalam ayat ini terdapat kalimat *yaghulla* dan *yaghlul*, yang diterjemahkan dengan kata curang. Dalam kamus Arab, *ghalla — yaghullu — ghallan* ialah seseorang mengambil sesuatu lalu memasukkannya dengan sembunyi ke dalam kumpulan barang-barangnya yang lain; dipakai untuk orang yang mendapat harta rampasan perang (ghanimah), lalu sebelum dibagi dengan adil oleh Kepala Perang telah lebih dahulu disembunyikannya — sama dengan mencuri, sebab menurut peraturan perang harta rampasan dikumpulkan menjadi satu terlebih dahulu, besar ataupun kecil, lalu dibagi menurut adilnya (empat perlima untuk segenap pejuang — sekian untuk yang berjalan kaki dan sekian untuk yang berkuda; seperlima dinamai "Untuk Allah dan Rasul-Nya", QS al-Anfal ayat 41, juga untuk keluarga terdekat, anak yatim, orang miskin dan orang terlantar dalam perjalanan) — tetapi yang terlebih dahulu hendaklah semuanya dijadikan hak Baitul-Maal. Diceritakan kaum Bani Israil berperang di bawah pimpinan Nabi Musa: ada yang menyembunyikan rampasan ke dalam ikat pinggangnya karena takut tidak dibagikan; Nabi Musa berseru memanggil barang-barang yang dicuri itu, maka berloncatanlah barang-barang tersebut dari ikat pinggang si curang. Ditegaskan seorang Nabi tidak akan berlaku sehina itu, terutama Nabi Muhammad saw. — rampasan dikumpulkan dan beliau bagi dengan adil kepada lima bahagian; bahkan dari seperlima yang beliau berhak mengambilnya pun tidak beliau ambil dengan sembunyi. Ayat ini penangkis serangan atau fitnah orang yang tidak jujur terhadap Rasul. Ada berbagai riwayat tentang sebab turunnya ayat ini (lihat §5.8): riwayat Abu Dawud, at-Tirmidzi, Ibn Jarir dari Ibn Abbas — sehelai *khathifah* (selendang wol merah, penutup kepala musim dingin) hilang di Badar, ada yang berkata "Mungkin Rasulullah sendiri yang mengambil untuk beliau" (bukan dengan maksud menuduh, melainkan merasa itu hak beliau) — tetapi riwayat ini didha'ifkan oleh setengah ahli tafsir, sebab riwayat Ibn Abbas ini mengenai perang Uhud; riwayat yang dikuatkan al-Kalbi dan Muqatil — di perang Uhud itu juga: pemanah-pemanah yang dipandang salah karena meninggalkan posnya menyangka harta rampasan tidak akan dibagikan kepada mereka sebagaimana di Badar, Nabi bersabda "Apakah kamu sangka kami akan berbuat curang dan tidak akan membaginya kepada kamu?" — karena itu turunlah ayat ini; riwayat Ibn Jarir dari al-Dhahhak — Rasul mengirim beberapa pengintai, daerah itu diperangi dan dikalahkan serta rampasan dibagi-bagi, tetapi para pengintai tidak hadir ketika rampasan dibagi; ada yang menyangka mereka tidak akan dapat pembahagian, ternyata bahagian untuk mereka ada disediakan — maka turunlah ayat ini menegur persangkaan buruk itu. Saripati untuk i'tibar: jika mendapat kedudukan mulia sebagai Kepala Perang atau Kepala Pemerintahan, janganlah mencurangi kekayaan negara, jangan berbuat korupsi dengan harta negara. "Dan barangsiapa yang berlaku curang, maka akan datanglah dia dengan barang yang dicuranginya itu pada hari Kiamat" — rahasia akan terbuka, sebab dia datang sendiri membawa barang yang dicuranginya. Diberi contoh korupsi yang merajalela: dari Kepala Negara sampai Menteri dan Pejabat Tinggi hidup mewah mengumpul kekayaan negara, rakyat mati kelaparan, pegawai kecil yang gajinya hanya cukup makan empat hari dalam sebulan dipaksa berbuat korupsi pula — bahkan mengkorupsi waktu. Di dalam sejarah Islam: Khalifah Umar bin Khathab mengangkat Abu Hurairah jadi pemungut zakat; setoran baik, tetapi di tangannya ada satu barang yang tidak diserahkan — hadiah dari pembayar zakat — Khalifah memerintahkan supaya diserahkan juga, karena kalau bukan dia diutus memungut zakat, tidak ada sebab baginya menerima hadiah itu; sejak itu kalimat "Anna laka hadza, dari mana kau dapat ini" jadi kata bersayap untuk pemeriksaan kekayaan pejabat. Pada masa Umar bin Abdul Aziz: pengawas Baitul Maal menghadiahkan kalung emas untuk puteri Khalifah; Khalifah bertanya "Anna laki hadza?" dan menyuruh tanggalkan serta kembalikan ke Baitul Maal, sambil mengancam dengan ayat ini. Maka komisi yang diterima seorang menteri karena menandatangani kontrak dengan penguasa luar negeri, menurut rasa halus iman dan Islam, adalah korupsi juga — lebih baik bersih dari kecurigaan ummat; dengan semata-mata fiqh kita dapat mencari kiyai untuk jadi pokrol, tetapi rasa iman yang mendalam akan selalu mengetuk memberi ingat kesalahan itu. Ekor segmen mengutip 3:162 (107 kar).

**3:162 (814 kar proper — segmen terpendek Hamka rentang ini).** Apakah orang yang jujur, yang taat, menyerah kepada pimpinan berapa patut diberi atau dibagi harta rampasan, karena dia turut berperang semata-mata karena mengharapkan ridha Allah, akan sama dengan orang yang pulang dengan murka Tuhan karena mencuri, karena curang, karena menggelapkan harta rampasan — "menggunting dalam lipatan, menohok kawan seiring, telunjuk lurus kelingking berkait, menangguk di air keruh"? Niscaya tidak sama! Orang yang berjuang mengharapkan ridha Allah, syurgalah tempatnya, sedang si curang: "Dan tempat kembali mereka adalah neraka jahannam; itulah seburuk-buruk tempat kembali." Orang-orang yang curang ini laksana "kanker" perusak: di dunia dia kena kutuk dari manusia dan di akhirat neraka tempatnya. Ekor segmen mengutip 3:163 (64 kar).

**3:163 (3.390 kar proper).** Yaitu mereka yang berjuang itu: ada yang baik, jujur dan mulia hatinya, berjuang karena cita-cita, bukan karena loba akan harta. Derajat iman mereka itupun bertingkat-tingkat di sisi Allah, sebab Allah yang mengetahui pertingkatan itu. Si Curang tadipun berderajat-bertingkat pula; kemurkaan Tuhan yang akan mereka terima menurut berat-ringan kesalahan pula. "Dan Allah memandang apapun yang mereka kerjakan" — jangan disangka akan tersembunyi kejujuran ataupun kecurangan, mentang-mentang tidak kelihatan oleh orang lain. Orang beriman sama saja baik budi dan tinggi kesopanannya, baik di tempat ramai ataupun ketika sendiri — misalnya bangun tengah malam, tahajjud dan munajat dengan tekun dan khusyu' padahal tidak ada yang melihat, karena yakin Tuhan melihat; orang munafik sangat akur tampaknya, laksana kucing dibawakan lidi di hadapan orang banyak, dan setelah terpencil terbukalah segala topeng yang menutup kepalsuan mukanya, kadang-kadang nyatalah nafsu binatangnya. Di ayat-ayat di atas telah diperlihatkan sifat kemuliaan Nabi: lemah-lembut, tidak kasar, tidak berlaku semau-maunya, pemaaf, sudi memohonkan ampun atas kealpaan ummatnya, suka mengajak bermusyawarat dan memimpin dengan tawakkal menuju kemenangan; dan apabila kemenangan telah tercapai, tidak satu potong juapun beliau mencurangi harta rampasan, malahan beliau bagikan dengan adil. Seperlima persediaan untuk beliau — dinamai untuk beliau, padahal supaya jangan diganggu orang, untuk dibagikannya kepada orang-orang miskin atau lemah yang tidak sanggup berperang. Beliau sendiri, menurut riwayat hidup beliau yang shahih, tinggal dalam kemiskinan — menurut Aisyah, pernah sebulan lamanya dapur mereka tidak berasap, padahal sudah zaman Madinah; ketika beliau wafat, salah satu peninggalan beliau ialah sebuah tombak, tetapi sedang tergadai di rumah seorang Yahudi. Puteri beliau Fatimah mendesak Khalifah Abu Bakar agar membagikan tirkah beliau — apa yang akan dibagikan, padahal harta beliau tidak ada? Harta seperlima yang dijadikan cadangan negara bukanlah beliau punya, tetapi negara yang punya. Pernah beliau diziarahi Umar waktu beliau di puncak kemenangan, sedang hidup beliau di rumahnya masih tetap seperti dahulu, miskin tidak punya apa-apa, sehingga Umar menangis; beliau jawab: "Hai Umar, ini adalah Nubuwwat, ini bukan Kisra seperti di Persia dan bukan Kaisar seperti di Roma." Bahkan isteri-isterinya sendiri pernah menuntut kenaikan belanja dan perhiasan yang pantas — sudah patut, sebab beliau sudah berjaya. Inilah yang menyebabkan turunnya ayat Khiyar: isteri-isteri itu disuruh memilih, maukan duniakah atau maukan Allah dan Rasul; lalu semuanya menyesal dan maukan Allah dan Rasul, biar hidup sederhana (QS al-Ahzab, ayat 28-29). Inilah Nabi kita! Ekor segmen mengutip 3:164 (69 kar).

**3:164 (3.391 kar proper — sesudah kurangi blok derau 1.342 kar).** Allah telah memberikan kurnia yang tiada terpermanai betapa mulia kurnia itu kepada mereka. "Tatkala Dia bangkitkan seorang Rasul dari antara mereka" — mereka yang mula-mula didatangi itu adalah bangsa Arab dan Rasul yang dibangkitkan itu antara mereka sendiri, orang Arab juga, keluarga mereka yang terdekat, memakai bahasa mereka sendiri yang dapat mereka fahami. "Yang membacakan kepada mereka ayat-ayat-Nya," yaitu perintah-perintah Allah, supaya faham dan tahu memperbedakan yang buruk dengan yang baik, yang terpuji dengan yang tercela, yang manfaat dengan yang mudharat, yang tersuruh dengan yang terlarang. "Dan membersihkan mereka," yaitu kebersihan jasmani dan ruhani: disuruh berwudhu' ketika akan shalat, mandi sehabis bersetubuh, berhias ketika memasuki mesjid, serta pembersihan jiwa dari hasad, dengki, takabbur, riya' dan 'ujub serta bakhil — semua ajaran kebersihan itu berpokok kepada satu ajaran, yaitu Tauhid. "Serta mengajari mereka kitab dan hikmat": diajarkan kitab, yaitu menulis dan membaca — ayat yang mulai turun saja di Gua Hira ialah menyuruh membaca dan mempergunakan kalam, pena; tulis dan baca adalah pengikat dan pencatat berbagai macam ilmu, supaya jangan tinggal bodoh dan buta huruf; buta huruf akan mengakibatkan buta agama; bahkan satu Surat dimulai dengan sumpah: NUN, demi kalam dan apa yang mereka tuliskan! (Surat 68 al-Qalam). Kemudian hikmat, yaitu kesanggupan memandang jauh, menilik yang tersirat di balik yang tersurat; kepala (puncak) segala hikmat ialah takut akan Allah. "Meskipun mereka sebelum itu," yaitu sebelum Rasul itu dibangkitkan, "di dalam kesesatan yang nyata" — sudah bersuluh dengan matahari, bergelanggang di mata orang banyak: yang disembah ialah berhala, yang penting asal mengumpul harta walaupun dengan makan riba, berperang suku dengan suku karena kebanggaan dunia yang fana, malu karena mendapat anak perempuan sehingga ada yang menguburkan anak itu hidup-hidup — itulah kesesatan mereka yang nyata, sehingga zaman sebelum Islam dinamai Zaman Jahiliyah. Sekarang Nabi itu datang, demikian tinggi budinya, dipuji Tuhan: "Bahwa sesungguhnya pada engkau ada budi yang amat luhur" (Surat 68, al-Qalam, ayat 4). Bukankah ini satu kurnia yang melebihi segala kurnia untuk kamu, wahai ummat Muhammad? Dengan bimbingan dan pimpinan utusan inilah kamu akan mencapai bahagia tertinggi di dalam alam. Sehingga dengan sebab yang demikian, kekalahan sekali di perang Uhud belumlah berapa artinya, jika dibandingkan dengan perjalanan jauh yang akan kamu tempuh lagi di bawah pimpinannya itu, sewaktu hidupnya dan setelah matinyapun. Kembali lagi tentang kekecewaan kaum Muslimin karena malapetaka perang Uhud itu. Ekor segmen mengutip 3:165 (51 kar).

**3:165 (1.660 kar proper).** Karena terbunuh tujuhpuluh orang mujahid Islam. "Padahal kamu telah menang dua kali" — yaitu di peperangan Badar kamu mendapat kemenangan dua kali itu: tujuhpuluh musyrikin yang tewas dan tujuhpuluh orang pula yang tertawan, sedang dalam perang Uhud ini yang tewas di kalangan kamu hanya tujuhpuluh orang, tidak ada yang tertawan. Di pihak Musyrikinpun pada hakikatnya tewas pula hampir sebanyak jumlah itu (tigapuluh orang yang mati kena pedang Hamzah dan delapanbelas orang saja yang diketahui jelas). Lantaran itu kemenangan musuh di peperangan Uhud belum lagi meningkat; kemenangan kamu dalam perang Badar masih dua kali lebih menang. "Kamu berkata: Dari manakah ini?" — yaitu keluhan mereka tersebab kalah, dari manakah kekalahannya itu, apa sebab mereka jadi kalah. "Katakanlah: Dia adalah dari sisi diri kamu sendiri" — artinya kekalahan kamu di Uhud bukanlah salah orang lain, tetapi dari sebab kealpaan kamu jua. "Sesungguhnya Allah Maha Kuasa atas tiap-tiap sesuatu." Karena dari bermula ketika musyawarat akan berperang, fikiran Nabi kamu yang menyatakan lebih baik mengokohkan pertahanan kota Madinah dan bertahan diri daripada menyerbu ke luar, maka pendapat Nabi itu tidak kamu acuhkan, padahal itulah pendapat yang benar; dan sampai di medan perang, siasat perang yang telah digariskan oleh Nabi kamu tidak pula kamu turuti, sehingga yang menjaga pertahanan lereng bukit dengan panah meninggalkan posnya. Oleh sebab itu kalau kamu kalah adalah itu dari kesalahan yang timbul dari dirimu sendiri. Allah Maha Kuasa untuk memperhatikan akibat dari kesia-siaanmu. Ekor segmen mengutip 3:166 (93 kar).

### §5.2 — Quraish Shihab (Tafsir Al-Mishbah), 4 blok untuk 5 ayat (162–163 GABUNG — TIDAK SEIMBANG penuh)

#### §5.2.1 — Batas blok

| Blok | Offset raw (mishbah2.txt) | Norm | Baris | Folio (kalibrasi, DRAF) | Derau kepala | Header halaman | Komentar proper |
|---|---|---|---|---|---|---|---|
| AYAT 161 (sendiri) | 585809–590754 | 4.825 kar | 12910 | ~235,20 | 98 kar | 88 kar (2 item) | ≈ 4.639 kar |
| AYAT 162-163 (GABUNG) | 590754–593959 | 3.133 kar | 13027 | ~237,37 | 127 kar | 42 kar (1 item) | ≈ 2.964 kar |
| AYAT 164 (sendiri) | 593959–600226 | 6.125 kar | 13096 | ~238,65 | 187 kar | 126 kar (3 item) | ≈ 5.812 kar |
| AYAT 165 (sendiri) | 600226–603090 | 2.800 kar | 13233 | ~241,19 | 59 kar | 45 kar (1 item) | ≈ 2.696 kar |
| **Total** | | **16.883 kar** | | | **471 kar** | **301 kar** | **≈ 16.111 kar** |

**KELOMPOK VIII (dibuka 139) BERLANJUT** melalui seluruh rentang ini — tidak ada kelompok baru yang dibuka di 161–165. **3:162 dan 3:163 TIDAK punya blok sendiri** — kepala blok berbunyi harfiah "AYAT 162-163"; penanda AYAT 163 = 0 di `mishbah2.txt` wilayah Ali 'Imran [:700000] — **TIDAK SEIMBANG penuh** (seperti 157–158 pada rentang sebelumnya — D-4630). Header "Surah Al 'Imran (3) Kelompok VIII ayat 162-163" tercetak di tengah blok AYAT 161 (di posisi 3992); header "Kelompok VIII ayat 164 Surah Al 'Imran (3)" tercetak di tengah blok AYAT 162-163 (di posisi 1336); header "Surah Al 'Imran (3) Kelompok VIII ayat 165" tercetak di tengah blok AYAT 164 (di posisi 5425); header "Kelompok VIII ayat 166-167 Surah Al Imran (3)" tercetak di tengah blok AYAT 165 (di posisi 1389). Folio kalibrasi (~235,20 / ~237,37 / ~238,65 / ~241,19) adalah inferensi dari kalibrasi lama (lihat dossier 3:116–120) — DRAF. Konvensi hitung header: baris header penuh ("Surah Al 'Imran (3)" + "Kelompok VIII ayat N" beserta spasinya), tanpa artefak "$"/"4" di ujungnya; lihat D-4626–D-4629.

**Caveat kepala blok (D-4626–D-4629):** keempat blok dibuka derau kepala OCR berat (161: 98 kar; 162-163: 127 kar; 164: 187 kar; 165: 59 kar) sebelum kutipan ayat yang bermakna; derau itu sudah dikurangkan dari proper di atas. Blok 162-163 mengutip terjemahan 3:162 dan 3:163 dalam SATU kutipan pembuka, sehingga proper 2.964 kar TIDAK dapat dipisah per ayat seperti pada 157–158 rentang sebelumnya (di sana 3:158 dikutip terpisah di tengah segmen).

#### §5.2.2 — Ringkasan isi (kata-kata sendiri)

**3:161 (4.639 kar proper — blok sendiri).** Ayat ini masih berhubungan erat dengan ayat yang lalu. Ayat di atas berbicara tentang khianat, sedang sifat ini merupakan salah satu sebab utama ketidakhadiran pertolongan Allah; sebaliknya menjauhi khianat merupakan syarat utama bagi kehadiran pertolongan-Nya. Sementara ulama menyebutkan bahwa salah satu sebab petaka dalam perang Uhud adalah apa yang dinamakan khianat oleh ayat ini: pasukan pemanah meninggalkan posisi mereka untuk mengambil harta rampasan perang, karena mereka khawatir jangan sampai harta rampasan itu dimonopoli oleh anggota pasukan lain yang bebas berkeliaran di medan perang setelah terlihat tanda-tanda kekalahan kaum musyrikin pada awal peperangan. Dalam konteks ini, diriwayatkan bahwa Rasul saw. menyindir para pemanah itu dengan sabdanya: "Apakah kami akan berkhianat dan tidak membagi buat kalian ghanimah (harta rampasan perang)?" Memang, tulis al-Biqa'i, para pemanah itu bergegas meninggalkan posisi mereka untuk mengambil harta rampasan perang sebelum waktunya, disebabkan oleh beberapa kemungkinan: boleh jadi dengan maksud menyembunyikan apa atau sebagian yang diambilnya; boleh jadi juga karena khawatir jangan sampai pimpinan mereka tidak membaginya, atau khawatir adanya khianat yang mengakibatkan Nabi saw. tidak membaginya dengan adil; kalau bukan hal-hal ini penyebabnya, maka tentu saja ketergesaan itu adalah suatu kecerobohan yang tidak dapat dibenarkan oleh akal sehat. Mutawalli asy-Sya'rawi mengemukakan pandangan yang sedikit berbeda: dalam perang Badar Rasul saw. mengumumkan bahwa "Siapa yang membunuh seseorang maka harta rampasan perang yang ditemukan bersama sang terbunuh, menjadi miliknya" — kebijaksanaan ini beliau tetapkan untuk mendorong semangat juang kaum muslimin; ketika perang Uhud, para pemanah menduga ketentuan Rasul di atas tetap berlaku, bahkan ada yang menduga mereka tidak akan diberi harta rampasan; tentu saja tidak membagi harta rampasan untuk semua pasukan adalah tidak adil — ia merupakan salah satu bentuk pengkhianatan, maka karena itu ayat ini berbicara tentang pengkhianatan. Ayat ini menegaskan: tidak mungkin dalam satu waktu atau keadaan seorang nabi berkhianat, karena salah satu sifat mutlak nabi adalah amanah, termasuk tidak mungkin berkhianat dalam urusan harta rampasan perang — hal itu tidak mungkin bagi semua nabi, apalagi Nabi Muhammad saw., penghulu para nabi; umatnya pun tidak wajar melakukan pengkhianatan. Barang siapa berkhianat dalam urusan rampasan perang, atau dalam hal apa pun, maka pada hari Kiamat dia akan datang membawa apa yang dikhianatkannya itu, kemudian setiap diri akan diberi pembalasan sempurna lagi setimpal tentang apa yang dia kerjakan baik atau buruk, sedang mereka tidak dianiaya sedikit pun; bahkan yang berbuat baik diberi ganjaran yang berlebih. Kata *yaghulla* yang diterjemahkan "berkhianat", oleh sementara ulama dipahami dalam arti bergegas mengambil sesuatu yang berharga dari rampasan perang, karena itu mereka memahaminya terbatas pada rampasan perang; tetapi bahasa menggunakan kata tersebut dalam pengertian khianat secara umum, baik pengkhianatan dalam amanah yang diserahkan masyarakat, maupun pribadi demi pribadi. Firman-Nya "Pada hari Kiamat dia akan datang membawa apa yang dikhianatkannya" dipahami oleh sementara ulama dalam arti membawa dosa akibat khianatnya, dan ulama lain memahaminya dalam arti hakikat, yakni benar-benar memikul di punggungnya apa yang dia ambil secara khianat; dia sangat tersiksa dengan bebannya itu; ketika itu dia dipermalukan karena semua mata tertuju kepadanya, tidak ubahnya dengan seorang yang memikul seekor unta yang mengeluarkan suara. Karena khianat dinamai juga *al-fāḍiḥah*, yakni sesuatu yang mencemarkan dan memalukan. Memang, mengambil sesuatu secara tidak hak dan dalam peperangan pula, merupakan sesuatu yang sangat buruk dan bertentangan sepenuhnya dengan prinsip berjuang di jalan Allah: yang ini mengambil sesuatu yang tidak bernilai, sedangkan berjuang bukan saja bersedia untuk tidak mengambil, tetapi bersedia untuk memberi sesuatu yang paling berharga, yaitu jiwa raga. Kata *thumma* yang diterjemahkan "kemudian" memberi isyarat betapa jauh nilai barang yang disembunyikan atau dikhianatinya dengan balasan yang diterimanya: dia bagaikan minum seteguk air, tetapi akibatnya binasa — ini karena air yang diminumnya itu mengandung setetes racun.

**3:162–163 (2.964 kar proper — blok GABUNG).** Setelah ayat yang lalu diakhiri dengan menegaskan bahwa pada hari Kemudian tidak akan ada sedikit penganiayaan pun, dan semua akan mendapat balasan, maka tentu saja balasan itu pasti akan adil: apakah orang yang mengikuti dengan beramal secara sungguh-sungguh guna mendapatkan keridhaan Allah sehingga dia mendapat surga sama dengan orang yang berupaya untuk mendapat kebahagiaan tetapi dia gagal karena ulahnya sendiri sehingga terpaksa membawa kemurkaan besar dari Allah dan tempatnya adalah Jahannam? Dan itulah seburuk-buruk tempat kembali, yakni tempat tinggal. Kedudukan mereka itu, yakni penghuni surga bertingkat-tingkat, yakni berbeda-beda, serupa dengan perbedaan tingkat, tetapi bukan atas tolok ukur tingkat yang dikenal oleh manusia, tetapi tingkat-tingkat yang di sisi Allah, yang antara lain menyatakan bahwa yang paling mulia di sisi-Nya adalah yang paling bertakwa. Hal tersebut tidak sulit bagi-Nya karena Allah Maha Melihat, yakni Maha Mengetahui apa yang mereka kerjakan, baik ucapan, perbuatan, maupun amal-amal hati, seperti motivasi, dengki, pamrih dan sebagainya. Firman-Nya "Mengikuti keridhaan Allah" menggambarkan kesungguhan pelakunya seperti halnya seorang pemburu yang mengikuti binatang buruannya dengan tekun, memperhatikan gerak-geriknya, dan begitu mendapat kesempatan, dia tidak menyia-nyiakannya tetapi dengan sigap dan cepat menangkapnya. Ridha Allah yang diupayakan meraihnya itulah yang menjadikan seseorang rela untuk berkorban, bukannya berupaya mengambil sesuatu yang bukan haknya; ridha itulah yang menjadikan segala sesuatu menjadi kecil dan remeh saat disandingkan dengannya. Ridha Allah, anugerah ganjaran dan kasih sayang-Nya, yang hanya dapat diraih dengan amal saleh. Dalam literatur tasawuf disebutkan bahwa Nabi Musa as. pernah bertanya kepada Allah bagaimana mencapai ridha-Nya; Allah menjawab: keridhaan-Ku kepadamu tergantung pada keridhaanmu atas putusan-Ku. Seorang mukmin yang ridha antara lain adalah: kekayaan tidak menjadikan dia lengah, kemiskinan tidak menjadikannya lupa nikmat yang lain, tugas tidak menjadikannya menggerutu, dan petaka tidak menjadikannya putus asa. Di atas ketika menguraikan mereka yang bertingkat-tingkat derajatnya, penulis kemukakan bahwa mereka yang ditunjuk itu adalah para penghuni surga — ini berdasarkan penggunaan kata *darajāt*: al-Qur'an menggunakan kata ini dalam arti tangga untuk menuju jalan ke atas, karena memang surga dilukiskan sebagai tempat yang tinggi. Adapun neraka, maka al-Qur'an menggunakan kata *ad-darak*, sebagaimana firman-Nya: "Sesungguhnya orang-orang munafik itu di tempatkan pada ad-darak, yakni tingkatan yang paling bawah dari neraka" (QS an-Nisa' [4]:145).

**3:164 (5.812 kar proper — blok sendiri).** Setelah selesai tuntunan-tuntunan yang lalu, dan jelas juga melalui peristiwa Uhud betapa berharga bimbingan Nabi Muhammad saw. dan dampak pelanggaran tuntunan beliau, ayat ini mengingatkan mereka, bahkan seluruh manusia betapa besar anugerah Allah swt., yang antara lain telah memberi karunia kepada orang-orang mukmin kapan dan di mana pun mereka berada, yaitu ketika Allah mengutus di antara mereka, yakni untuk mereka seorang rasul dari kalangan mereka sendiri, yakni jenis manusia, yang mereka kenal kejujuran dan amanahnya, kecerdasan kemuliaan sebelum kenabian, yang berfungsi terus-menerus membacakan kepada mereka ayat-ayat Allah, berfungsi baik yang dalam bentuk wahyu yang Engkau turunkan, maupun alam raya yang Engkau Ciptakan, dan terus menyucikan jiwa mereka dari segala macam kekotoran, kemunafikan dan penyakit-penyakit jiwa melalui bimbingan dan tuntunan, lagi terus mengajarkan kepada mereka kandungan al-Kitab, yakni al-Qur'an atau tulis baca, dan al-Hikmah, yakni as-Sunnah atau kebijakan dan kemahiran melaksanakan hal yang mendatangkan manfaat serta menampik mudharat. Kata "terus" pada terjemahan di atas dipahami dari bentuk kata kerja masa kini dan datang yang digunakannya. "Dan sesungguhnya keadaan mereka sebelum itu, adalah benar-benar dalam kesesatan yang nyata" — sedemikian nyata, sehingga jelas bagi setiap orang yang menggunakan walau secercah akal atau nuraninya. Ayat ini dapat juga dihubungkan dengan ayat yang lalu dengan menyatakan bahwa pada ayat yang lalu Allah swt. telah menyucikan Nabi-Nya dari segala jenis pengkhianatan, maka dalam ayat ini menetapkan buat beliau aneka kemuliaan dan keutamaan beliau. Allah swt. mengutus Nabi Muhammad saw. kepada seluruh manusia, tetapi karena yang meraih manfaat dari kehadiran dan memperoleh anugerah dari pengutusan beliau sebagai Rasul Allah hanyalah orang-orang mukmin, maka ayat di atas — yang memang dalam konteks pembicaraan tentang anugerah Ilahi — menggarisbawahi secara khusus orang-orang mukmin. Sementara ulama memahami kata *min anfusihim* yang diterjemahkan "dari kalangan mereka sendiri", bukan dalam arti dari jenis manusia, tetapi dari golongan mereka, yakni orang Arab; jika demikian, maka ayat ini berbicara dan ditujukan kepada orang-orang Arab — diutusnya beliau kepada mereka merupakan nikmat buat mereka, karena kedekatan darah, persamaan bahasa dan tempat tinggal; tentu saja hal ini tidak dapat diingkari. Namun demikian, karena al-Qur'an dan Rasul saw. sendiri tidak menekankan dalam ajarannya soal ras, maka sungguh lebih tepat memahami kata tersebut dalam arti jenis manusia. Anugerah Allah dengan kehadiran rasul dari jenis manusia adalah anugerah yang sangat besar: antara lain bahwa mereka berkomunikasi dan melihat beliau dengan kasat mata sebagaimana keadaan sebenarnya. Karena itu ketika kaum musyrikin menuntut agar yang diturunkan sebagai rasul itu malaikat, Allah menjelaskan bahwa "Dan kalau Kami jadikan rasul itu (dari) malaikat, tentulah Kami jadikan dia berupa manusia..." (QS al-An'am [6]:9). Di tempat lain Allah berfirman: "Katakanlah: 'Kalau seandainya ada malaikat-malaikat yang berjalan-jalan sebagai penghuni di bumi, niscaya Kami turunkan dari langit kepada mereka malaikat menjadi rasul'" (QS al-Isra' [17]:95). Di sisi lain, pengutusan rasul dari jenis manusia menjadikan beliau mampu diteladani: pada saat beliau berkata "Lakukan seperti yang aku lakukan", maka tidak seorang pun yang akan berkata "Kami tak mampu, Anda berbeda dengan kami, Anda dari jenis malaikat, atau jin, atau apa pun, sedang kami adalah manusia, dari darah dan daging, akal, jiwa dan nafsu." Karena itu siapa yang menjadikan seorang nabi bukan dari jenis manusia — apakah dijadikannya memiliki sifat ketuhanan, atau kebinatangan atau apa pun — maka ketika itu, dia telah menjadikannya tidak dapat diteladani oleh manusia. Ada juga yang memahami kata *anfusihim* dalam pengertian yang seluas-luasnya: pertama dari lingkungan mereka, sehingga nabi yang diutus itu dikenal sejak kecil hingga dewasa, pengenalan yang sangat luas, serta pengenal sifat-sifatnya yang terpuji; kedua dari ras mereka, sehingga beliau dapat berbicara dengan bahasa yang mudah mereka mengerti; dan yang ketiga adalah dari jenis manusia dengan keistimewaan yang dikemukakan di atas. Sayyid Qutb dalam tafsirnya mengemukakan kesan yang sangat dalam dari penggunaan kata *anfus* itu: kata *anfus* berarti jiwa; Allah tidak melukiskan kehadiran Rasul saw. dengan kata *minhum*, yakni dari mereka, karena Allah bermaksud melukiskan bahwa hubungan rasul dengan orang-orang mukmin adalah hubungan jiwa dengan jiwa, bukan hubungan seseorang dengan salah satu yang berada di lingkungannya atau ras dan jenisnya. Ada juga yang membaca ayat di atas — walaupun bacaan itu tidak populer, bahkan syadz — dengan *anfasihim* (dengan huruf a setelah huruf f), yakni yang termulia di antara mereka (lihat D-4632 — qiraat syadz, DRAF). Sekali lagi kalau kata mereka dipahami dalam arti masyarakat Arab pada masa beliau, maka yang dimaksud adalah ketika suku yang termulia adalah suku Quraisy, yang merupakan suku Nabi Muhammad saw.; sedang jika yang dimaksud adalah manusia, maka jelas pula bahwa beliau adalah manusia teragung yang dikenal oleh sejarah kemanusiaan — tolok ukur apa pun yang digunakan, baik pengaruh, hasil karya, maupun sifat terpuji sebagaimana dikemukakan oleh banyak sejarawan dan ilmuwan.

**3:165 (2.696 kar proper — blok sendiri).** Ayat yang lalu telah meluruskan pandangan terhadap rasul, mengikis keraguan yang boleh jadi timbul terhadap diri beliau, kini dan dalam ayat ini, keraguan lain dikikis pula: boleh jadi ada yang berkata, "Seandainya Muhammad saw. seorang nabi, maka tentulah beliau dan sahabat-sahabatnya tidak mengalami apa yang dialaminya pada perang Uhud, tentulah mereka akan terus-menerus meraih kemenangan." Untuk menangkis pandangan itu, ayat ini mengajukan pertanyaan yang mengandung kecaman: Dan apakah kamu melakukan kesalahan dan meninggalkan tuntunan rasul, lalu ketika kamu ditimpa musibah pada perang Uhud — padahal kamu telah menimpakan kekalahan dua kali lipat kepada musuh-musuhmu pada perang Badar, yang ketika itu keadaan kamu tidak seperti keadaan dalam perang Uhud — apakah kini kamu berkata: "Dari mana datangnya kegagalan ini dan bagaimana ia bisa terjadi?" Katakanlah: "Itu dari kesalahan dirimu sendiri." Sesungguhnya Allah Maha Kuasa atas segala sesuatu. Firman-Nya "Menimpakan kekalahan dua kali lipat kepada musuh-musuhmu" menunjuk kepada hasil perang Badar, di mana kaum muslimin membunuh tujuh puluh orang musyrik dan menawan tujuh puluh lainnya, sedang di Uhud, memang yang terbunuh dari kaum muslimin tujuh puluh orang, tetapi tidak seorang yang ditawan. Di Badar kaum muslimin berhasil membawa pulang rampasan perang, sedang di Uhud, tidak sedikit pun yang diperoleh kaum musyrikin. Firman-Nya "Dari mana ini?" merupakan inti kecaman yang dikandung ayat di atas: maksudnya, kamu tidak mengikuti pendapat Rasul yang memilih tinggal bertahan di Madinah, kamu telah melanggar perintahnya agar jangan meninggalkan posisi, kamu yang bergegas mengambil rampasan perang, kamu yang kocar-kacir setelah datangnya serangan kedua kaum musyrikin — mestinya itu yang kamu pertanyakan karena kegagalan yang menimpa adalah karena kesalahan kalian sendiri. Seharusnya kalian tidak menanyakan hal ini, karena Allah telah menetapkan *sunan*, yakni hukum-hukum kemasyarakatan: siapa yang mengindahkan ia akan berhasil dan yang mengabaikannya akan gagal; kalian mengabaikan *sunnan* itu, sehingga kalian gagal. Sesungguhnya Allah Maha Kuasa atas segala sesuatu, Dia dapat menjadikan kamu meraih kemenangan, walau jumlah kamu sedikit, dan perlengkapan kamu terbatas; Dia kuasa memenangkan kamu dengan menganugerahkan madad-Nya menurunkan malaikat, tetapi kalian tidak memenuhi syarat yang ditetapkan-Nya, yaitu ketakwaan sehingga kemenangan itu tidak kalian raih.

#### §5.2.3 — pdftotext bukan saksi pengganti

Hitungan penanda AYAT di `mishbah2_pdftotext.txt` wilayah Ali 'Imran (`pd[:716816]`): **AYAT 161 = 0, AYAT 162 = 0, AYAT 162-163 = 0, AYAT 163 = 0, AYAT 164 = 1, AYAT 165 = 0, AYAT 166 = 1**. Isi AYAT 161/162-163/164/165 **ada** di `mishbah2.txt` — pdftotext **BUKAN** saksi pengganti (D-4631). Hit-hit pdftotext sesudah pos. 1450901 dan wilayah `mishbah2.txt` ~1,28M adalah Surah an-Nisa' — abaikan.

**Derau kecil (D-4650):** "C9S. al-Isra" (kutipan QS 17:95 di blok AYAT 164 — OCR "QS" menjadi "C9S") dan "OS. an-Nisa" (kutipan QS 4:145 di blok AYAT 162-163 — OCR "QS" menjadi "OS") — derau OCR, teks sumber TIDAK diubah.

### §5.3 — Kemenag tahlili (surahquran vs equran), 5/5

| Ayat | surahquran (kar) | equran (kar) | Arab sq / eq | Selisih |
|---|---|---|---|---|
| 3:161 | 2.900 | 2.044 | 690 / 0 | norm-tidak-sama (eq menghilangkan 2 hadith Arab + terjemahannya diringkas ulang) |
| 3:162 | 1.906 | 1.579 | 272 / 0 | norm-tidak-sama (eq menghilangkan 2 kutipan ayat Arab) |
| 3:163 | 1.477 | 1.471 | 0 / 0 | norm-tidak-sama (hanya gaya transliterasi/spasi) |
| 3:164 | 1.015 | 1.009 | 0 / 0 | norm-tidak-sama (hanya gaya transliterasi/spasi) |
| 3:165 | 981 | 982 | 0 / 0 | norm-sama |
| **Total** | **9.279** | **8.085** | **962 / 0** | **selisih netto 1.194 kar** |

**Pola equran menghilangkan matn Arab MUNCUL rentang ini** (D-4638) — berbeda dengan rentang 3:156–160 (pola TIDAK MUNCUL: eq 0 vs sq 0 kar Arab di kelima ayat). Rincian: 3:161 — sq memuat 690 kar Arab (hadith Muslim tentang ghulul: "يَا أَيُّهَا النَّاسُ، مَنْ عَمِلَ لَنَا مِنْكُمْ عَمَلاً..." beserta terjemahannya; dan hadith Umar/Khaibar tentang burdah yang dicuri beserta terjemahannya), eq menghilangkan keduanya (eq 2.044 vs sq 2.900); 3:162 — sq memuat 272 kar Arab (QS ar-Ra'd 13:19 dan QS al-Qasas 28:61 beserta nomor ayatnya), eq menghilangkan keduanya (eq 1.579 vs sq 1.906); 3:163 — 0 kar Arab di kedua sumber; selisih 6 kar hanya gaya transliterasi (sq memakai *nabātāt/ḥayawānāt/jamādāt* bermakron + spasi dalam kurung, eq memakai "nabatat (tumbuh-tumbuhan)" tanpa makron); 3:164 — 0 kar Arab di kedua sumber; selisih 6 kar hanya gaya transliterasi/spasi yang sama; 3:165 — norm-sama (selisih mentah 1 kar adalah spasi akhir).

#### Ringkasan isi tahlili (kata-kata sendiri)

**3:161 (2.900 kar).** Dalam Perang Badar ada selembar selimut merah dari barang rampasan hilang sebelum dibagi-bagi. Sebagian dari orang munafik mengatakan bahwa selimut itu mungkin diambil oleh Rasulullah saw. atau pasukan pemanah. Tidak pantas dan tidak mungkin Rasulullah saw. berbuat khianat mengambil barang ghanimah (rampasan dalam peperangan) — hal itu bertentangan dengan sifat-sifat kemaksuman Nabi (terpeliharanya dari perbuatan yang tercela), akhlaknya yang tinggi yang menjadi contoh utama. Barang siapa berbuat khianat serupa itu maka ia pada hari kiamat akan datang membawa barang hasil pengkhianatannya dan tidak akan disembunyikannya. Setiap orang akan menerima balasan atas amal perbuatannya baik atau buruk, dan dalam hal balasan itu ia tidak akan teraniaya — seperti orang yang berbuat baik dikurangi pahalanya atau orang yang berbuat buruk ditambah siksaannya. Yang dimaksud dengan *gulul* pada ayat 161 ialah mengambil secara sembunyi-sembunyi milik orang banyak; jadi pengambilan itu sifatnya semacam mencuri. Seorang rasul sifatnya antara lain amanah, dapat dipercaya. Karena itu sangat tidak mungkin Rasulullah saw. berbuat *gulul*, bahkan dalam masalah *gulul* ini Rasulullah saw. pernah bersabda (hadith Muslim): "Wahai sekalian manusia! Barang siapa di antaramu mengerjakan sesuatu untuk kita, kemudian ia menyembunyikan sehelai barang jahitan atau lebih dari itu, maka perbuatan itu *gulul* (korupsi) harus dipertanggungjawabkan nanti pada hari Kiamat." Umar bin Khattab pernah meriwayatkan (hadith Muslim): setelah selesai perang Khaibar beberapa sahabat menghadap Rasulullah saw. seraya mengatakan, "Si A mati syahid, si B mati syahid" sampai mereka menyebut si C mati syahid; Rasul menjawab, "Tidak, saya lihat si C ada di neraka, karena ia mencuri selimut atau sehelai baju." Kemudian Rasul bersabda, "Hai Umar pergilah engkau lalu umumkan kepada orang banyak bahwa si C tidak akan masuk surga, kecuali orang-orang mukmin." Umar berkata, lalu aku keluar, maka aku menyeru, "Ketahuilah bahwa si C tidak akan masuk surga kecuali orang-orang mukmin."

**3:162 (1.906 kar).** Orang yang mencari keridaan Allah dengan beribadah dan beramal saleh tidak sama dengan orang yang memperoleh murka Allah, karena berbuat maksiat, melanggar larangan-larangan-Nya dan meninggalkan kewajibannya. Orang yang memperoleh murka Allah itu tempatnya di neraka jahanam, dan itu adalah tempat kembali yang terjelek. Dalam Al-Qur'an banyak terdapat ayat yang dirangkaikan menyebut dua golongan yang berbeda yang memang sifat-sifat mereka berbeda dan berlawanan, misalnya QS ar-Ra'd (13):19 ("Maka apakah orang yang mengetahui bahwa apa yang diturunkan Tuhan kepadamu adalah kebenaran, sama dengan orang yang buta?...") dan QS al-Qasas (28):61 ("Maka apakah sama orang yang Kami janjikan kepadanya suatu janji yang baik (surga) lalu dia memperolehnya, dengan orang yang Kami berikan kepadanya kesenangan hidup duniawi..."). Kedua golongan itu masing-masing mempunyai tingkatan, karena pada hari Kiamat nanti yang merupakan hari pembalasan, kedua golongan itu akan dibalas sesuai dengan amal perbuatannya di dunia: orang yang banyak berbuat baik akan tinggi tingkatannya dan orang yang banyak kejahatannya akan berada di tingkat yang paling rendah. Tingkatan golongan manusia yang tertinggi biasa disebut *ar-rāfi'ul a'lā*, yaitu tingkat yang dicapai oleh Nabi Muhammad saw., dan yang terendah disebut *ad-darkul asfal*. Hal ini dijelaskan dalam Al-Qur'an bahwa manusia di sisi Allah, apakah ia baik ataukah jelek, adalah bertingkat-tingkat kebaikan dan kejelekannya. Allah Maha Mengetahui akan tingkat-tingkat amal perbuatan mereka dan memberi balasan sesuai dengan amal perbuatan masing-masing.

**3:163 (1.477 kar).** Segenap makhluk Allah yang tampak dibagi kepada 3 macam jenis, ialah jenis *nabātāt* (tumbuh-tumbuhan), jenis *ḥayawānāt* (binatang) dan jenis *jamādāt* (benda-benda mati). Jenis *nabātāt* ialah jenis tumbuh-tumbuhan baik yang tumbuh pada tanah atau air maupun yang tumbuh di tempat-tempat lain, misalnya pada dahan atau batang-batang kayu. Jenis *ḥayawānāt* ialah jenis makhluk yang hidup bernyawa. Jenis *jamādāt* ialah selain dari jenis *nabātāt* dan *ḥayawānāt*. Makhluk jenis *ḥayawānāt* ada yang untuk kepentingan hidupnya dikaruniai akal dan pengertian, misalnya manusia, dan ada yang tidak, ialah jenis *nabātāt*. Manusia semestinya dengan mempergunakan akal pikiran dan pengertiannya dapat membedakan antara yang baik dan yang buruk, antara yang bermanfaat dan yang mudarat, kemudian ia dapat memilih mana yang baik untuk kemaslahatan dirinya. Tetapi karena manusia itu juga diberi hawa nafsu, bila ia tidak pandai-pandai mengendalikannya, akan lebih banyak mengajak kepada keburukan dan kejahatan. Oleh karena itu jika manusia dalam mengarungi bahtera hidup dan kehidupannya tanpa pimpinan dan tuntunan seorang rasul, maka akan mengalami kekacauan, kerusakan dan kehancuran. Hal ini telah dibuktikan oleh sejarah Nabi Adam: setiap zaman *fatrah* (zaman vakum antara seorang rasul dengan rasul sesudahnya) manusia di bumi ini selalu mengalami kekacauan, keributan dan kehancuran, maka diutusnya seorang rasul adalah merupakan nikmat dan kebahagiaan bagi masyarakat manusia.

**3:164 (1.015 kar).** Allah benar-benar memberi keuntungan dan nikmat kepada semua orang mukmin umumnya dan kepada orang-orang yang beriman bersama-sama Rasulullah khususnya, karena Allah mengutus seorang rasul dari kalangan mereka sendiri, sehingga mereka mudah memahami tutur katanya dan dapat menyaksikan tingkah lakunya untuk diikuti dan dicontoh amal-amal perbuatannya. Nabi Muhammad langsung membacakan ayat-ayat kebesaran Allah, menyucikan mereka dalam amal dan iktikad, dan mengajarkan kepada mereka al-Kitab dan al-Hikmah. Adapun yang dimaksud al-Kitab adalah suatu kompendium semua pengetahuan yang diwahyukan (*revealed knowledge*), sedangkan al-Hikmah adalah mencakup semua pengetahuan perolehan (*acquired knowledge*). Jika dihubungkan dengan keberadaan kalam dan falsafah, maka kalam lebih berat ke al-Kitab sedangkan falsafah lebih berat ke al-Hikmah, meskipun kedua-duanya mengagungkan satu dengan lainnya dengan tingkat keserasian tertentu yang tinggi. Keduanya bertemu dalam kesamaan iman dan kedalaman rasa keagamaan.

**3:165 (981 kar).** Ayat ini masih ada hubungannya dengan ayat tentang kisah Perang Uhud. Pada waktu Perang Uhud 70 dari pasukan Muslimin gugur sebagai syuhada. Di antara mereka ada yang berkata dari manakah dan sebab apakah kita mengalami musibah sedemikian besar? Sedangkan pasukan Muslimin pada Perang Badar telah memperoleh kemenangan besar dengan menjadikan musuh lari kocar-kacir dan dapat menewaskan 70 orang musuh dan menawan 70 orang lagi. Terhadap pertanyaan itu Rasulullah dapat perintah untuk menjawab bahwa malapetaka itu adalah karena kesalahan mereka sendiri. Pasukan pemanah oleh Rasulullah diperintahkan bertahan di atas bukit dan tidak boleh meninggalkannya sebelum ada perintah dari beliau, tetapi mereka telah melanggar perintah itu dan turun meninggalkan bukit untuk ikut mengambil barang ganimah. Dari atas bukit yang ditinggalkan pasukan pemanah itulah musuh menyerbu tentara Islam, sehingga akhirnya mereka mengalami kekalahan. Sesungguhnya Allah Mahakuasa atas segala sesuatu.

### §5.4 — Kemenag ringkas (qurano) vs Wajiz (surahquran), 5/5

| Ayat | qurano (kar) | Wajiz (kar) | Verbatim? | Selisih |
|---|---|---|---|---|
| 3:161 | 680 | 680 | YA | identik (norm-sama) |
| 3:162 | 401 | 401 | YA | identik (norm-sama) |
| 3:163 | 233 | 231 | YA | 2 kar: 2× spasi sebelum koma di qurano ("itu ,", "Allah ,") |
| 3:164 | 798 | 797 | YA | 1 kar netto: qurano memakai apostrof lurus `'` ("Al-Qur'an") + spasi sebelum koma ("hikmah ,") vs Wajiz apostrof tipografis `’` tanpa spasi |
| 3:165 | 714 | 716 | YA | 2 kar netto: gaya tanda kutip — qurano `"` ASCII vs Wajiz “ ” tipografis (4 tempat) |
| **Total** | **2.826** | **2.825** | **5/5** | hanya artefak |

**F-334: TIDAK ADA temuan — 0 8-gram bersama di semua ayat** (D-4644). Rincian (Wajiz vs blok Mishbah masing-masing ayat; 3:163 diperiksa terhadap blok Mishbah AYAT 162-163 yang sama):

- **3:161 — 0 8-gram bersama** (Wajiz 680 kar vs blok Mishbah AYAT 161 4.825 kar).
- **3:162 — 0 8-gram bersama** (Wajiz 401 kar vs blok Mishbah AYAT 162-163 3.133 kar).
- **3:163 — 0 8-gram bersama** (Wajiz 231 kar vs blok Mishbah AYAT 162-163 3.133 kar).
- **3:164 — 0 8-gram bersama** (Wajiz 797 kar vs blok Mishbah AYAT 164 6.125 kar).
- **3:165 — 0 8-gram bersama** (Wajiz 716 kar vs blok Mishbah AYAT 165 2.800 kar).

**Ringkas = Wajiz verbatim 5/5** (hanya artefak spasi/kutip/apostrof — D-4643). Tidak ada jendela 8-gram bersama yang perlu diadjudikasi rentang ini; **F-334 sebagai temuan lab ("ringkas = Wajiz verbatim") tetap berdiri** tanpa catatan adjudikasi baru.

### §5.5 — Jalalayn dan Mokhtasar, 5/5

| Ayat | Jalalayn (kar) | Mokhtasar (kar) |
|---|---|---|
| 3:161 | 612 | 640 |
| 3:162 | 326 | 365 |
| 3:163 | 377 | 261 |
| 3:164 | 658 | 469 |
| 3:165 | 816 | 778 |
| **Total** | **2.789** | **2.513** |

#### Ringkasan isi (kata-kata sendiri)

**Jalalayn 3:161 (612 kar).** "(Tidaklah mungkin) atau patut (bagi seorang Nabi itu akan berkhianat dalam urusan harta rampasan perang) maka janganlah kamu menyangka hal yang demikian itu! Menurut satu qiraat dibaca '*yughalla*' yang berarti dinisbatkan kepada pengkhianatan. (Barang siapa yang berkhianat dalam urusan harta rampasan perang itu, maka ia akan datang pada hari kiamat membawa barang yang dikhianatkannya itu) dengan memikulnya di atas pundaknya (kemudian setiap diri akan diberi balasan) baik yang berkhianat maupun yang tidak berkhianat (atas apa yang dikerjakannya sedangkan mereka tidaklah dianiaya) sedikit pun juga.

**Jalalayn 3:162 (326 kar).** "(Apakah orang yang mengikuti keridaan Allah) lalu ia taat dan tak berkhianat dalam soal rampasan perang (akan sama dengan orang yang kembali dengan kemurkaan dari Allah) karena perbuatan maksiat dan kecurangannya? (Tempatnya ialah neraka Jahanam dan itulah seburuk-buruk tempat kembali) jawabannya tentu saja tidak sama.

**Jalalayn 3:163 (377 kar).** "(Mereka itu bertingkat-tingkat) maksudnya mempunyai tingkat masing-masing (di sisi Allah) artinya mempunyai kedudukan yang berbeda-beda. Maka orang yang mengikuti keridaan-Nya akan beroleh pahala atau surga sedangkan yang membawa amarah murka-Nya akan mendapat siksa atau neraka (dan Allah Maha Melihat apa yang mereka kerjakan) hingga akan mendapat balasan daripada-Nya.

**Jalalayn 3:164 (658 kar).** "(Sesungguhnya Allah telah memberi karunia kepada orang-orang beriman ketika Dia mengirim kepada mereka seorang rasul dari kalangan mereka sendiri) maksudnya seorang Arab seperti mereka untuk mengawasi dan memberi pengertian, jadi bukan dari kalangan malaikat dan tidak pula dari bangsa asing (yang membacakan kepada mereka ayat-ayat-Nya) yakni Alquran (dan menyucikan mereka) membersihkan mereka dari dosa (serta mengajarkan kepada mereka Alkitab) yakni Alquran (dan hikmah) yakni sunah (dan sesungguhnya mereka) ditakhfifkan dari *wainnahum* (adalah sebelumnya) yakni sebelum kebangkitannya (benar-benar dalam kesesatan yang nyata) atau jelas.

**Jalalayn 3:165 (816 kar — terpanjang Jalalayn rentang ini).** "(Mengapa ketika kamu ditimpa musibah) yaitu di Uhud dengan gugurnya 70 orang di antara kamu (padahal kamu telah menimpakan kekalahan dua kali lipat kepada musuh-musuhmu) yakni di Badar dengan membunuh 70 orang dan menawan 70 di antara mereka (kamu berkata) dengan keheran-heranan ("Dari mana datangnya ini?") maksudnya kekalahan ini padahal kita adalah orang-orang muslim dan Rasulullah berada bersama kita. Kalimat terakhir merupakan pertanyaan yang berarti sanggahan. (Katakanlah) kepada mereka ("Itu dari dirimu sendiri) karena kamu meninggalkan markas sehingga mengalami kegagalan. (Sesungguhnya Allah Maha Kuasa atas segala sesuatu.") dan daripada-Nyalah datang kemenangan atau terhalangnya kemenangan itu; dan kamu mendapat balasan daripada-Nya disebabkan pelanggaran terhadap perintah Rasul-Nya.

**Mokhtasar 3:161 (640 kar).** Tidak pantas bagi seorang Nabi berkhianat dengan cara mengambil ganimah (harta rampasan perang) selain apa yang Allah tetapkan baginya. Maka siapa saja di antara kalian yang berkhianat dengan cara mengambil sesuatu dari ganimah (secara ilegal), ia akan dihukum dan dipermalukan di muka umum kelak pada hari Kiamat. Ia akan datang dengan memikul apa yang diambilnya dari harta ganimah di depan mata semua makhluk. Kemudian setiap orang akan diberi balasan yang setimpal dengan apa yang telah diperbuatnya secara penuh, tanpa dikurangi sedikit pun. Mereka tidak akan dizalimi dengan cara ditambah keburukannya atau dikurangi kebaikannya.

**Mokhtasar 3:162 (365 kar).** Tidaklah sama di sisi Allah status orang yang melakukan perbuatan yang mengundang rida Allah, yaitu iman serta amal saleh dan orang yang kafir kepada Allah serta berbuat buruk. Karena orang kafir akan mendapatkan murka Allah yang dahsyat dan tempat tinggalnya adalah neraka Jahanam. Dan neraka Jahanam itu adalah tempat kembali dan tempat tinggal yang paling buruk.

**Mokhtasar 3:163 (261 kar).** Derajat mereka di sisi Allah di dunia dan akhirat berbeda-beda. Dan Allah Maha Mengetahui apa yang mereka perbuat. Tidak ada sesuatupun yang luput dari pengetahuan-Nya. Dan Dia akan memberikan balasan kepada setiap orang menurut amal perbuatannya masing-masing.

**Mokhtasar 3:164 (469 kar).** Sungguh Allah telah melimpahkan karunia dan kebaikan-Nya kepada orang-orang mukmin tatkala Dia mengirimkan kepada mereka seorang rasul dari bangsa mereka sendiri untuk membacakan Al-Qur`ān kepada mereka, membersihkan diri mereka dari noda kemusyrikan serta dari akhlak yang tercela, dan mengajarkan Al-Qur`ān dan Sunah kepada mereka. Sementara dahulu sebelum diutusnya rasul tersebut mereka berada di dalam kesesatan yang nyata, jauh dari petunjuk dan jalan yang benar.

**Mokhtasar 3:165 (778 kar).** Apabila kalian —wahai orang-orang mukmin— ditimpa musibah, ketika kalian mengalami kekalahan dalam perang Uhud dan sebagian dari kalian tebunuh dalam perang tersebut, sesungguhnya kalian telah mendapatkan dua kali lipat dari musuh kalian, dalam hal jumlah korban tewas dan tawanan perang dalam perang Badar. Lalu kalian berkata, "Dari mana datangnya musibah (kekalahan) ini, sedangkan kita adalah orang-orang beriman, dan Nabiyyullāh berada di tengah-tengah kita?" Katakanlah —wahai Nabi—, "Musibah (kekalahan) itu datang dari diri kamu sendiri. Yaitu tatkala kalian berselisih paham dan tidak patuh pada perintah Rasulullah. Sesungguhnya Allah Mahakuasa atas segala sesuatu. Dia menolong siapa saja yang Dia kehendaki, dan dapat menelantarkan siapa saja yang Dia kehendaki.

**Wajiz — catatan tambahan (D-4642).** Wajiz 3:161: ketika pasukan pemanah dalam Perang Uhud melihat ganimah yang ditinggalkan oleh pasukan kafir, mereka bergegas turun dari bukit untuk mengambilnya; sebagian mereka mengira dan khawatir Nabi Muhammad tidak membagikan ganimah kepada mereka; lalu Allah menegaskan bahwa tidak mungkin seorang nabi berkhianat dalam urusan harta rampasan perang atau yang lainnya; barang siapa berkhianat, dalam urusan apa pun, niscaya pada hari kiamat dia akan datang membawa dosa apa yang dikhianatkannya itu, dia akan sangat tersiksa karenanya; kemudian setiap orang akan diberi balasan yang sempurna sesuai dengan apa yang dilakukannya ketika di dunia, dan mereka tidak dizalimi walau sedikit pun. Wajiz 3:162: di akhirat tidak ada sedikit pun perbuatan aniaya; semua akan mendapat balasan amal perbuatannya secara adil; maka adakah orang yang mengikuti keridaan Allah, sungguh-sungguh menjalankan perintah-Nya dan menjauhi larangan-Nya, sama dengan orang yang kembali dengan membawa kemurkaan besar dari Allah dan tempatnya di neraka Jahanam? Pasti tidak sama; neraka Jahanam itulah seburuk-buruk tempat kembali. Wajiz 3:163: kedudukan mereka itu, yakni orang yang mengikuti keridaan Allah dan menghuni surga bertingkat-tingkat di sisi Allah, sesuai dengan tingkat ketakwaan mereka, dan Allah Maha Melihat apa yang mereka kerjakan, ucapkan, dan sembunyikan. Wajiz 3:164: usai menjelaskan anugerah-Nya berupa tingkatan penghuni surga, dalam ayat ini Allah menyebut anugerah-Nya kepada kaum mukmin di dunia; sungguh, Allah telah memberi karunia kepada orang-orang beriman ketika Allah mengutus seorang Rasul di tengah-tengah mereka dari kalangan mereka sendiri, yakni dari jenis manusia dan dari bangsa Arab; dialah Nabi Muhammad yang membacakan kepada mereka ayat-ayat-Nya, baik dalam bentuk wahyu yang diturunkan maupun yang terbentang di alam raya, menyucikan jiwa mereka dari berbagai penyakit hati, dan mengajarkan kepada mereka Kitab Al-Qur'an dan hikmah, yakni sunah atau kemahiran melakukan hal yang bermanfaat dan menolak mudarat, meskipun sebelumnya, yakni sebelum pengutusan Nabi Muhammad, mereka benar-benar dalam kesesatan yang nyata, yakni dalam kekafiran. Wajiz 3:165: setelah dijelaskan bahwa diutusnya Nabi Muhammad adalah karunia Allah yang sangat besar bagi umat manusia, lalu dijelaskan tentang adanya kemenangan dan kekalahan dalam peperangan sesuai dengan ketaatan terhadap hukum kemasyarakatan; dan mengapa kamu heran ketika ditimpa musibah kegagalan pada Perang Uhud dengan gugurnya 70 orang dari pasukan mukmin, padahal kamu telah menimpakan musibah dua kali lipat kepada musuh-musuhmu pada Perang Badar, kini kamu berkata, "Dari mana datangnya kekalahan ini?" Katakanlah, "Itu dari kesalahan dirimu sendiri karena kamu meninggalkan tuntunan Rasulullah agar pasukan pemanah tidak meninggalkan tempat hingga peperangan selesai." Sungguh, Allah Mahakuasa atas segala sesuatu.

### §5.6 — Shihab vs Muntakhab (D-1472)

| Ayat | Shihab (kar) | Muntakhab (kar) | Verbatim? |
|---|---|---|---|
| 3:161 | 531 | 532 | TIDAK (strong) |
| 3:162 | 258 | 259 | TIDAK (strong) |
| 3:163 | 188 | 189 | TIDAK (strong) |
| 3:164 | 411 | 412 | TIDAK (strong) |
| 3:165 | 559 | 561 | TIDAK (strong) |
| **Total** | **1.947** | **1.953** | **5/5 strong** |

**D-1472 kini 199/199 strong** (194+5). Selisih verbatim di 3:161–3:164 hanya titik akhir "." di Muntakhab (Shihab tanpa titik akhir) — dikupas strong-normalizer; di 3:165 selisih 2 kar (Shihab tanpa titik akhir DAN tanpa tanda petik penutup `"`, Muntakhab berakhir `."`) — keduanya dikupas strong-normalizer.

### §5.7 — Ujaran malaikat 3:47 (E8) — TETAP TERBUKA

Hitung "malaikat" (case-insensitive) per tafsir per ayat:

| Tafsir | 3:161 | 3:162 | 3:163 | 3:164 | 3:165 | Total |
|---|---|---|---|---|---|---|
| Hamka | 0 | 0 | 0 | 0 | 0 | 0 |
| Mishbah | 0 | 0 | 0 | 6 | 1 | 7 |
| Tahlili | 0 | 0 | 0 | 0 | 0 | 0 |
| Jalalayn | 0 | 0 | 0 | 1 | 0 | 1 |
| Mokhtasar | 0 | 0 | 0 | 0 | 0 | 0 |
| Wajiz | 0 | 0 | 0 | 0 | 0 | 0 |
| Shihab | 0 | 0 | 0 | 0 | 0 | 0 |
| Muntakhab | 0 | 0 | 0 | 0 | 0 | 0 |
| Ringkas | 0 | 0 | 0 | 0 | 0 | 0 |

"Jibril" (case-insensitive) = **0 di semua tafsir rentang ini**. **E8 tetap TERBUKA s.d. 3:165** (D-4651). **Delapan hit "malaikat" baru rentang ini — semuanya BUKAN kelanjutan/penutup ujaran malaikat 3:47:**

- **Mishbah AYAT 164 ×6:** (1–2) "ketika kaum musyrikin menuntut agar yang diturunkan sebagai rasul itu malaikat" + kutipan QS al-An'am (6):9 "Dan kalau Kami jadikan rasul itu (dari) malaikat, tentulah Kami jadikan dia berupa manusia..."; (3–5) kutipan QS al-Isra' (17):95 "Kalau seandainya ada malaikat-malaikat yang berjalan-jalan sebagai penghuni di bumi, niscaya Kami turunkan dari langit kepada mereka malaikat menjadi rasul"; (6) "Anda berbeda dengan kami, Anda dari jenis malaikat, atau jin, atau apa pun" — pembahasan rasul dari jenis manusia vs malaikat, bukan ujaran malaikat 3:47.
- **Mishbah AYAT 165 ×1:** "Dia kuasa memenangkan kamu dengan menganugerahkan madad-Nya menurunkan malaikat" — madad (bantuan) malaikat di medan perang, bukan ujaran malaikat 3:47.
- **Jalalayn 3:164 ×1:** "jadi bukan dari kalangan malaikat dan tidak pula dari bangsa asing" — penjelasan "dari kalangan mereka sendiri", bukan ujaran malaikat 3:47.

Tidak ada ujaran malaikat yang ditutup pada rentang ini.

### §5.8 — Asbab al-nuzul (10 pola)

Kesepuluh pola diterapkan pada Hamka, Mishbah, tahlili (equran + surahquran), ringkas/Wajiz, Jalalayn, Mokhtasar, Shihab, Muntakhab: "asbab", "sebab turun", "turun berkenaan dengan", "diturunkanlah ayat ini", "turunnya ayat", "sebab", "diturunkan", "turunlah ayat", "ayat ini turun", "turun ketika". **ADA klaim asbab formal baru pada rentang ini — untuk 3:161** (D-4645, D-4647). Ini adalah tindak lanjut rujukan maju dari dossier 3:156–160 (D-4555): ekor Jalalayn 3:160 memuat asbab 3:161 (permadani merah hilang di Uhud).

**Klaim asbab formal 3:161 — TAHAN DRAF, adjudikasi diserahkan ke koordinator (D-4645):**

1. **Hamka 3:161 — TIGA riwayat sebab turun (pola "sebab turun" ×2, "turunnya ayat" ×1, "ayat ini turun" ×1, "turunlah ayat" ×2):** (a) riwayat Abu Dawud, at-Tirmidzi, Ibn Jarir dari Ibn Abbas — "ayat ini turun karena seketika terjadi peperangan Badar setelah harta rampasan dikumpulkan, ternyata hilang sehelai *Khathifah*, yaitu sehelai selendang bulu (wol) berwarna merah" — ada yang berkata "Mungkin Rasulullah sendiri yang mengambil untuk beliau" (bukan maksud menuduh, melainkan merasa itu hak beliau) — **tetapi riwayat ini didha'ifkan oleh setengah ahli tafsir, sebab riwayat Ibn Abbas ini mengenai perang Uhud** (catatan Hamka sendiri); (b) riwayat yang dikuatkan al-Kalbi dan Muqatil — di perang Uhud: pemanah-pemanah yang dipandang salah karena meninggalkan posnya menyangka harta rampasan tidak akan dibagikan kepada mereka sebagaimana di Badar; Nabi bersabda "Apakah kamu sangka kami akan berbuat curang dan tidak akan membaginya kepada kamu?" — "Karena itu, turunlah ayat ini"; (c) riwayat Ibn Jarir dari al-Dhahhak — Rasul mengirim beberapa pengintai kepada suatu daerah musuh; daerah itu diperangi dan dikalahkan serta harta rampasan dibagi-bagi, tetapi para pengintai tidak hadir ketika rampasan dibagi; ada yang menyangka mereka tidak akan dapat pembahagian; setelah mereka datang ternyata bahagian untuk mereka ada disediakan — "Maka turunlah ayat ini menegur persangkaan mereka yang buruk itu".
2. **Rujukan maju Jalalayn 3:160 — DITINDAKLANJUTI (D-4647):** "Ayat berikut ini diturunkan ketika hilangnya sehelai permadani merah di waktu perang Uhud lalu sebagian orang mengatakan barangkali Nabilah yang mengambilnya" — klaim asbab 3:161 yang sama (permadani/selimut merah), dengan latar **Uhud** (berbeda dengan latar Badar pada riwayat (a) Hamka dan tahlili 3:161 — lihat D-4646).

**Narasi implisit / latar berbeda — BUKAN klaim asbab formal, dicatat sebagai bahan pembanding (D-4646):**

- **Tahlili 3:161 — narasi selimut merah Badar tanpa frasa "turun":** "Dalam Perang Badar ada selembar selimut merah dari barang rampasan hilang sebelum dibagi-bagi. Sebagian dari orang munafik mengatakan bahwa selimut itu mungkin diambil oleh Rasulullah saw. atau pasukan pemanah." — narasi asbab yang sama (selimut merah hilang), tetapi disajikan **tanpa satu pun dari kesepuluh pola** (0 hit "sebab"/"turun"/"diturunkan" di tahlili 3:161) — dicatat sebagai narasi nuzul implisit, bukan klaim asbab formal.
- **Wajiz 3:161 — latar Uhud:** "Ketika pasukan pemanah dalam Perang Uhud melihat ganimah yang ditinggalkan oleh pasukan kafir, mereka bergegas turun dari bukit untuk mengambilnya. Sebagian mereka mengira dan khawatir Nabi Muhammad tidak membagikan ganimah kepada mereka." — latar **Uhud** (sejalan dengan riwayat (b) Hamka dan Jalalayn 3:160), tanpa frasa "turun" — narasi implisit.
- **Mishbah AYAT 161 — konteks Uhud tanpa narasi selimut merah:** membahas khianat para pemanah di Uhud (al-Biqa'i, asy-Sya'rawi) tanpa menyebut selimut/permadani merah dan tanpa frasa "turun" (hit "sebab" ×3 semuanya kausal: "salah satu sebab utama ketidakhadiran pertolongan Allah", "salah satu sebab petaka dalam perang Uhud").

**Hit-hit lain yang diadjudikasi — semuanya BUKAN klaim asbab:**

- Hamka — "sebab" (ci): 161: 11 (termasuk "Ada berbagai riwayat tentang sebab turunnya ayat ini" — klaim formal di atas — selebihnya kausal: "tidak adalah ada suatu sebab baginya menerima hadiah itu", "sebab-sebab timbul kesalahanpun akan masuk dalam pertimbangan"), 162: 1 (kausal: "Sebab orang yang berjuang mengharapkan ridha Allah..."), 163: 3 (kausal: "sebab Allah yang mengetahui pertingkatan itu"; "Sudah patut, sebab beliau sudah berjaya"), 164: 1 (kausal: "dengan sebab yang demikian, kekalahan sekali di perang Uhud belumlah berapa artinya"), 165: 4 (kausal: "Apa sebab mereka jadi kalah", "dari sebab kealpaan kamu jua"). "turun" (ci): 161: 5 (2× "turunlah ayat ini" + 1× "ayat ini turun" + 1× "sebab turunnya ayat" + 1× "turun" dalam "turunnya ayat" — semuanya klaim formal di atas); 163: 1 ("menyebabkan turunnya ayat Khiyar" — rujukan silang QS 33:28-29, lihat bawah); 164: 1 ("ayat yang mulai turun saja di Gua Hira" — tentang QS 96, bukan 3:164).
- Hamka 3:163 — "Inilah yang menyebabkan turunnya ayat Khiyar, isteri-isteri itu disuruh memilih, maukan duniakah atau maukan Allah dan Rasul. Lalu semuanya menyesal dan maukan Allah dan Rasul, biar hidup sederhana. (Lihat Surat al-Ahzab, ayat 28-29)" — klaim turunnya **ayat Khiyar (QS 33:28-29)**, BUKAN asbab 3:163 (D-4648).
- Mishbah — "sebab" (ci): AYAT 161 ×3 (kausal, lihat atas); "diturunkan" (ci): AYAT 164 ×1 ("ketika kaum musyrikin menuntut agar yang diturunkan sebagai rasul itu malaikat" — kutipan QS 6:9/17:95, bukan asbab 3:164).
- Surahquran — Shihab 3:161 "sebab" ×1 (kausal: "Sebab, perbuatan curang atau khianat bertentangan dengan kenabian"); Muntakhab 3:161 "sebab" ×1 (sama); tahlili 3:162 "diturunkan" ×1 (kutipan QS 13:19: "apa yang diturunkan Tuhan kepadamu adalah kebenaran"); Wajiz 3:164 "diturunkan" ×1 ("wahyu yang diturunkan maupun yang terbentang di alam raya" — isi ayat); ringkas 3:164 "diturunkan" ×1 (sama); tahlili 3:165 "sebab" ×1 ("dari manakah dan sebab apakah kita mengalami musibah" — isi ayat); Jalalayn 3:165 "sebab" ×1 ("kamu mendapat balasan daripada-Nya disebabkan pelanggaran terhadap perintah Rasul-Nya" — isi ayat).
- Pola "asbab", "turun berkenaan dengan", "diturunkanlah ayat ini", "turunlah ayat" (di luar Hamka 161), "ayat ini turun" (di luar Hamka 161), "turun ketika" = **0 hit** di luar klaim Hamka 3:161 di atas.

**Perbedaan latar Badar vs Uhud — dicatat untuk koordinator (D-4646):** riwayat (a) Hamka (Ibn Abbas) dan tahlili 3:161 menempatkan hilangnya selimut merah di **Badar**; Jalalayn 3:160, riwayat (b) Hamka (al-Kalbi/Muqatil), Wajiz 3:161, dan Mishbah 3:161 menempatkan konteks pengkhianatan/pembagian rampasan di **Uhud**. Hamka sendiri mencatat perselisihan ini (riwayat (a) didha'ifkan sebab "riwayat Ibn Abbas ini mengenai perang Uhud"). Perbedaan ini TIDAK diputus sesi ini; semua klaim TAHAN DRAF.

Semua asbab tetap TAHAN DRAF sampai verifikasi dari sumber asbab primer (§11 C).

## §6 — Keputusan dan status akhir

| Butir | Status |
|---|---|
| Token | 87 (21/13/8/25/20); kumulatif Surah 3 = 2.842; Juz 4 = 1.265; total lab = 8.958 + 29 Fatihah |
| Akar baru | 2 (gh-l-l, s-kh-ṭ); total lab 554 → 556 (546 T, 10 D) — DIKUNCI koordinator 2026-12-01 |
| Saksi ẓarf baru | *yawma* 3:161:11 → saksi 104; *ʿinda* 3:163:3 → saksi 105; *idh* 3:164:6 → lokus baru saksi 74 (tanpa nomor baru); saksi bebas berikutnya 106 |
| Halaman | 71 berlanjut — TIDAK ADA halaman baru |
| Rukuk | 58 berlanjut — TIDAK ADA rukuk baru |
| Rubʿ | 28 berlanjut (dibuka 3:153) |
| Bimas | GAGAL ke-33; lubang 150 ayat (3:16–165); 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Hamka | 5/5 SEIMBANG (20.889 kar; proper 18.978 kar; halaman 978–985 DRAF; segmen 164 memuat blok derau 1.342 kar; `(pangkal ayat 161–166)` kedua = kutipan silang QS 4:161–166, bukan penanda segmen) |
| Mishbah | 4 blok untuk 5 ayat (162–163 GABUNG — TIDAK SEIMBANG penuh); KELOMPOK VIII berlanjut |
| Tahlili | 5/5 (pola Arab MUNCUL di 161–162: eq 0 vs sq 690/272 kar Arab; 163/164 hanya gaya transliterasi; 165 norm-sama) |
| Ringkas | 5/5 (= Wajiz verbatim; F-334 TIDAK ADA temuan — 0 8-gram bersama) |
| Jalalayn | 5/5 (qiraat *yughalla* 161; *wainnahum* 164) |
| Mokhtasar | 5/5 |
| D-1472 | 199/199 strong |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah) |
| E8 | TERBUKA s.d. 3:165 (8 hit "malaikat" baru — pembahasan rasul-malaikat/madad malaikat, bukan penutup ujaran; "Jibril" = 0) |
| Asbab | KLAIM FORMAL baru 3:161 (Hamka, 3 riwayat, TAHAN DRAF; latar Badar vs Uhud berbeda antar sumber); tahlili 3:161 narasi implisit (Badar, selimut merah); Wajiz 3:161 latar Uhud; rujukan maju Jalalayn 3:160 DITINDAKLANJUTI; Hamka 3:163 "ayat Khiyar" (QS 33:28-29) BUKAN asbab 3:163 |
| Nomor D berikutnya | D-4660 |

## §7 — Butir-butir keputusan (D-4565–D-4659; D berikutnya D-4660)

### §7.1 — Teks & terjemahan (D-4565–D-4585)

- **D-4565** — Token rentang 87 (3:161=21, 3:162=13, 3:163=8, 3:164=25, 3:165=20). Kumulatif: Surah 3 = 2.842 (naif 3.020 − 174 waqf − 4 basmalah = 2.842 ✓); Juz 4 = 1.265; total lab = 8.958 + 29 kata Fatihah. Ayat terpanjang 3:164 (25 tok, 226 kar); terpendek 3:163 (8 tok, 67 kar).
- **D-4566** — Jumlah codepoint rentang ini: syaddah 27, dagger 12, waslah 12, maddah 2, sukun 41, U+06DF 2, fathatan 1, dammatan 4, kasratan 6, U+06E2 2, U+06E6 1, U+06E5 0, U+06E7 0, U+06ED 0, U+0654 0, tatweel 0, U+06D5 0. TIDAK ADA codepoint baru dibanding Surah 2.
- **D-4567** — QC `text_uthmani`: strict 1/5 (hanya 3:162); 5/5 setelah strip tatweel; seri Surah 3 = 40/160.
- **D-4568** — Tatweel QC 7 total, semuanya sebelum dagger-alif: 3:161 #12 *l-qiyāmati*; 3:163 #2 *darajātun*; 3:164 #14 *āyātihi*, #17 *l-kitāba*, #24 *ḍalālin*; 3:165 #2 *aṣābatkum*, #9 *hādhā*.
- **D-4569** — AQC `quran-uthmani`: strict 1/5 (hanya 3:163 identik). Tambahan U+06E2 ×4 (3:161 #16 *nafsin*, 3:162 #7 *bisakhaṭin*, 3:164 #24 *ḍalālin*, 3:165 #19 *shayin* — semua setelah kasratan) + U+06ED ×3 (3:164 #9 *rasūlan* setelah fatḥatan; 3:165 #3 *muṣībatun*, #20 *qadīrun* setelah ḍammatan). TIDAK ADA pola penghapusan.
- **D-4570** — Bimas GAGAL ke-33 (API 403, badan 34 byte `{"code":403,"message":"Forbidden"}`; shell situs 4.999 byte). Lubang kini 150 ayat (3:16–165). Terjemahan 2019/latin/catatan kaki/waqf TIDAK TERSEDIA; catatan kaki terakhir yang terverifikasi tetap no. 86 (3:13).
- **D-4571** — Terjemahan Saheeh (resource 20) rentang ini: 288/154/90/295/287 kar; `<sup>` 1 di 3:164 saja (foot_note=196076); tanda kutip 4 di 3:165 saja; U+00AD 0.
- **D-4572** — Terjemahan R33 Quran.com API v4: 299/177/105/371/321 kar; `<sup>` 0; tanda kutip 4 di 3:165; U+00AD 0. 3:163 identik dengan pra-2019.
- **D-4573** — Terjemahan pra-2019 (qurano): 346/188/105/380/318 kar; `<sup>` 0; tanda kutip 4 di 3:165; U+00AD 0. Pra-2019 memakai "Darimana" (satu kata) dan "Maha Kuasa" (dua kata) di 3:165.
- **D-4574** — Waqf per ayat: 3:161 ۚ setelah QAC #5, #12; 3:162 ۚ setelah #11; 3:163 ۗ setelah #4; 3:164 TIDAK ADA; 3:165 ۖ setelah #9, ۗ setelah #14.
- **D-4575** — Halaman mushaf 71 berlanjut (dibuka 3:158) — TIDAK ADA halaman baru. Rukuk 58 berlanjut (dibuka 3:156) — TIDAK ADA rukuk baru. Rubʿ 28 berlanjut (dibuka 3:153).
- **D-4576** — Waqf kumulatif mushaf s.d. 3:165 = 664 (ۖ213/ۗ181/ۚ229/ۙ6/ۘ4/ۛ4/۞27; delta ۖ+1, ۗ+2, ۚ+3). Surah 3 sendiri = 174 (ۖ52/ۗ64/ۚ50/۞8).
- **D-4577** — Bayna: 0 ketidaksesuaian data-r; 0 Bayna-r di lokus tanpa akar; waqf Bayna = Tanzil. Tombol 21/13/8/25/20 = QAC.
- **D-4578** — R33 vs pra-2019: 3:163 identik; 3:165 pra-2019 memakai "Darimana" (satu kata) dan "Maha Kuasa" (dua kata).
- **D-4579** — Jumlah codepoint kumulatif Surah 3 s.d. 3:165: syaddah 917, dagger 354, waslah 613, maddah 183, sukun 1.337, U+06DF 155, U+0654 29, tatweel 35, fathatan 92, dammatan 100, kasratan 67, U+06E2 31, U+06E5 22, U+06E6 27, U+06E7 6, U+06ED 1, U+06D5 0.
- **D-4580** — Posisi codepoint: tambahan AQC U+06E2 selalu setelah kasratan (4 lokus); tambahan AQC U+06ED setelah fatḥatan (1) / ḍammatan (2); tatweel QC selalu sebelum dagger-alif (7 lokus).
- **D-4581** — Array kata QC: 7 penambahan tatweel tercatat per lokus pada D-4568; tidak ada perubahan urutan kata antara QC dan Tanzil.
- **D-4582** — Metadata AQC: semua ayat halaman 71, rukuk 58, hizbQuarter 28, juz 4 — TIDAK ADA batas mushaf baru.
- **D-4583** — Total karakter QC 740 (158/117/68/229/168) vs Tanzil 733; selisih 7 kar = tatweel. Waqf QC = Tanzil 5/5.
- **D-4584** — Bimas TIDAK TERSEDIA; catatan kaki terakhir yang terverifikasi tetap no. 86 (3:13).
- **D-4585** — SHA-256 per ayat Tanzil (verifikasi akhir setelah substitusi placeholder): 3:161 `9376a1452149dda06d1ded0623bb245de53ffe8cb0916a059c7d23705114f2da`; 3:162 `8fd50d98ccccc601b0e696097b13abd588b27b4ba6f568efbc78ee2df9e51971`; 3:163 `d2d5ff9302df42cdb3b809cdda7ac09e5a2ab3c72fdefb2015f6db3659d2c1be`; 3:164 `ef1c624e84b158b526e925fd55bd410079518774b81059889db9d850407649d6`; 3:165 `abff038d9c0fb9eaadf75e887c3d40f7e0648e52175d1a9c9e9268d8e44a9d5d`.

### §7.2 — Anotasi (D-4586–D-4617)

- **D-4586** — Akar ʾ-l-h DRAF ×6: 3:162:4, 3:162:9, 3:163:4, 3:163:5, 3:164:3, 3:165:16 — status DRAF dipertahankan (bukan TERVALIDASI).
- **D-4587** — Akar baru **gh-l-l** (*ghalla* "berkhianat/curang", lokus 3:161:5,7,10) — 17 kandidat subsekven, 16 asli, 1 positif palsu 12:23:8 *ghallaqat* = gh-l-q (diverifikasi QAC).
- **D-4588** — Akar baru **s-kh-ṭ** (*sakhaṭ* "kemurkaan", lokus 3:162:7) — 4 kandidat, semuanya asli (3:162:7; 5:80:13 *sakhiṭa*; 9:58:16 *yaskhaṭūna*; 47:28:5 *askhaṭa* — ketiganya di luar lokus diverifikasi QAC).
- **D-4589** — Total akar lab 554 → **556 (546 TERVALIDASI, 10 DRAF)** — DIKUNCI koordinator 2026-12-01.
- **D-4590** — *yawma* 3:161:11 → saksi ẓarf **104 (DIKUNCI)** (T, akar y-w-m; preseden: lokus *yawma* masing-masing dinomori tersendiri — saksi 6/8, 32, 86, 92, 100).
- **D-4591** — *ʿinda* 3:163:3 → saksi ẓarf **105 (DIKUNCI)** (LOC, akar ʿ-n-d; per-lokus B2; preseden saksi ʿinda 76/77/82, 101).
- **D-4592** — *idh* 3:164:6 (T, tanpa akar) = lokus baru **saksi 74** (aturan maju D-1509/B5 opsi b, diputuskan koordinator 2026-12-01 dalam dossier 3:121–125; tanpa nomor baru; D-1509 tetap TAHAN DRAF).
- **D-4593** — *ʿindi* 3:165:13 (N, nomina genitif, akar ʿ-n-d) BUKAN saksi (preseden 3:7:40, 3:37:26, 3:126:14).
- **D-4594** — *awalammā* 3:165:1 (*lammā*) BUKAN saksi (preseden *walammā* 3:142:6).
- **D-4595** — *qablu* 3:164:22 (N) BUKAN saksi (preseden *qablikum* 3:137:4).
- **D-4596** — Bayna 0 ketidaksesuaian (lihat D-4577) — anotasi Bayna konsisten dengan QAC.
- **D-4597** — Morfologi QAC 87/87 (semua token terverifikasi; bad=[]).
- **D-4598** — Akar ṣ-w-b 2 lemas: *aṣāba* (3:165:2,5) dan *muṣība* (3:165:3).
- **D-4599** — Komposisi rentang: 57 berkonten (51 T + 6 D) + 29 fungsi + 1 nama diri (Jahannam 3:162:11) = 87.
- **D-4600** — Terjemahan lema (DIKUNCI koordinator 2026-12-01): gh-l-l *ghalla* "berkhianat (dalam urusan harta rampasan perang)/berbuat curang" (dasar R33 3:161; Saheeh "act unfaithfully [in regard to war booty]"); s-kh-ṭ *sakhaṭ* "kemurkaan" (R33 3:162; Saheeh "the anger of Allāh").
- **D-4601** — Pemeriksaan 0-hit: 2 akar baru (gh-l-l, s-kh-ṭ) dengan pola `| akar |` di 633 berkas .md; hit terkecil di akar yang sudah ada: ʾ-w-y 3, d-r-j 8.
- **D-4602** — Lema *qiyāmah* (3:51:8, 3:55:21), *riḍwān* (3:15:19), *maʾwā* (3:151:15) dikonfirmasi.
- **D-4603** — Lema *ʿallama* bentuk II (3:79:24) dikonfirmasi.
- **D-4604** — Lema *nabī* (3:80:6), *muʾmin* dan *nafs* dikonfirmasi.
- **D-4605** — Lema pasif → aktif: *tuwaffā* 3:161:14 → *waffā* (bentuk II); *yuẓlamūna* 3:161:21 → *ẓalama* (preseden 3:144:13).
- **D-4606** — *annā* 3:165:8 berkonten (INTG, berakar ʾ-n-y, aturan D-35; preseden 3:37:20, 3:40:3, 3:47:3).
- **D-4607** — Jahannam 3:162:11 = nama diri (1 dari 87 token).
- **D-4608** — TIDAK ADA lokus *kullamā*, ṣ-l-w, f-ʾ-y, *nidāʾ*, n-w-s, ʾ-kh-r, dh-w-y pada rentang ini.
- **D-4609** — Verifikasi gh-l-l: 17 kandidat, 16 asli; positif palsu 12:23:8 *ghallaqat* = gh-l-q (diverifikasi QAC).
- **D-4610** — Verifikasi s-kh-ṭ: 4/4 asli.
- **D-4611** — Lokus verifikasi QAC gh-l-l: 5:64:5 *maghlūlah*, 5:64:6 *ghullat*, 7:43:6 *ghill*, 69:30:2 *faghullūhu* — asli.
- **D-4612** — Lokus verifikasi QAC s-kh-ṭ di luar rentang: 5:80:13 *sakhiṭa*, 9:58:16 *yaskhaṭūna*, 47:28:5 *askhaṭa* — asli.
- **D-4613** — Lema *ghalla* dan *sakhaṭ* diusulkan (lihat D-4600).
- **D-4614** — Saksi ẓarf bebas berikutnya **106**.
- **D-4615** — TIDAK ADA lokus *wa-idh* pada rentang ini.
- **D-4616** — 42 akar, 43 lemas; urutan kemunculan pertama tercatat di §4.1.
- **D-4617** — Daftar 16 lokus asli gh-l-l: 3:161:5,7,10; 5:64:5,6; 7:43:6; 7:157:27; 13:5:17; 15:47:6; 17:29:4; 34:33:24; 36:8:5; 40:71:2; 59:10:17; 69:30:2; 76:4:5.

### §7.3 — Tafsir (D-4618–D-4650)

- **D-4618** — Hamka 3:161: segmen norm 9.898 kar, ekor kutip 107 kar, proper 9.723 kar, halaman 978–980 (DRAF); isi: *yaghulla* = khianat harta rampasan, pembagian 4/5 + 1/5 (QS 8:41), 3 riwayat asbab, korupsi, Umar–Abu Hurairah, Umar bin Abdul Aziz.
- **D-4619** — Hamka 3:162: segmen norm 912 kar, ekor 64 kar, proper 814 kar, halaman 981 (DRAF); segmen terpendek rentang ini; isi: jujur vs curang, ridha vs murka, "kanker" perusak.
- **D-4620** — Hamka 3:163: segmen norm 3.478 kar, ekor 69 kar, proper 3.390 kar, halaman 982 (DRAF); isi: derajat bertingkat, Nabi lemah-lembut/pemaaf/bermusyawarat, ayat Khiyar (QS 33:28-29).
- **D-4621** — Hamka 3:164: segmen norm 4.814 kar, ekor 51 kar, proper 3.391 kar, halaman 983 (DRAF); blok derau 1.342 kar sudah dikurangkan; isi: rasul dari kalangan mereka, kitab/hikmat, Jahiliyah.
- **D-4622** — Hamka 3:165: segmen norm 1.787 kar, ekor 93 kar, proper 1.660 kar, halaman 985 (DRAF); isi: 70 syahid Uhud vs 70 tewas + 70 tawanan Badar, "dari sisi diri kamu sendiri".
- **D-4623** — Kemunculan kedua `(pangkal ayat 161–166)` di seluruh `hamka02.txt` (norm 2246271, 2252288, 2257221, 2263561, 2271538, 2273124) = kutipan silang QS 4:161–166 (an-Nisa'), BUKAN penanda segmen Ali 'Imran.
- **D-4624** — Header/ekor Hamka: total norm 20.889 kar, header 185 kar (7 penanda), ekor kutip 384 kar, proper total 18.978 kar; halaman 978–985 (inferensi DRAF); Arab chars = 0 di kelima segmen; D-3902/D-3903 tetap TERBUKA (penanda halaman 901 = 0).
- **D-4625** — Blok derau segmen Hamka 3:164: 1.342 kar (rel 3338–4680) berisi terjemahan 3:165–168 + derau OCR berat — sudah dikurangkan dari proper; penanda "984" di dalam blok adalah derau, bukan penanda halaman.
- **D-4626** — Mishbah AYAT 161 (blok sendiri): raw 585809–590754, norm 4.825 kar, derau kepala 98 kar, header 88 kar, proper ≈ 4.639 kar, baris 12910, folio ~235,20 (DRAF); isi: khianat pemanah Uhud, al-Biqa'i, asy-Sya'rawi, *al-fāḍiḥah*.
- **D-4627** — Mishbah AYAT 162-163 (GABUNG): raw 590754–593959, norm 3.133 kar, derau 127 kar, header 42 kar, proper ≈ 2.964 kar, baris 13027, folio ~237,37 (DRAF); proper tidak dapat dipisah per ayat (kutipan pembuka bergabung).
- **D-4628** — Mishbah AYAT 164 (blok sendiri): raw 593959–600226, norm 6.125 kar, derau 187 kar, header 126 kar, proper ≈ 5.812 kar, baris 13096, folio ~238,65 (DRAF); isi: *min anfusihim*, rasul-malaikat (QS 6:9, 17:95), Sayyid Qutb, syadz *anfasihim*.
- **D-4629** — Mishbah AYAT 165 (blok sendiri): raw 600226–603090, norm 2.800 kar, derau 59 kar, header 45 kar, proper ≈ 2.696 kar, baris 13233, folio ~241,19 (DRAF); isi: 70+70 Badar, 70 Uhud, *sunan*, madad malaikat.
- **D-4630** — Mishbah TIDAK SEIMBANG penuh: 4 blok untuk 5 ayat (AYAT 162-163 GABUNG; AYAT 163 = 0 di `mishbah2.txt` wilayah Ali 'Imran); KELOMPOK VIII berlanjut.
- **D-4631** — pdftotext BUKAN saksi pengganti: AYAT 161=0, 162=0, 162-163=0, 163=0, 164=1, 165=0, 166=1 di `mishbah2_pdftotext.txt` wilayah Ali 'Imran.
- **D-4632** — Mishbah 3:164 qiraat syadz *anfasihim* ("yang termulia di antara mereka") — syadz, DRAF.
- **D-4633** — Tahlili 3:161: sq 2.900 kar vs eq 2.044 kar; ringkasan: selimut merah Badar, *gulul* = korupsi, 2 hadith Muslim.
- **D-4634** — Tahlili 3:162: sq 1.906 kar vs eq 1.579 kar; ringkasan: dua golongan (QS 13:19, 28:61), *ar-rāfi'ul a'lā* / *ad-darkul asfal*.
- **D-4635** — Tahlili 3:163: sq 1.477 kar vs eq 1.471 kar; ringkasan: 3 jenis makhluk (*nabātāt*/*ḥayawānāt*/*jamādāt*), *fatrah*.
- **D-4636** — Tahlili 3:164: sq 1.015 kar vs eq 1.009 kar; ringkasan: al-Kitab = *revealed knowledge*, al-Hikmah = *acquired knowledge*.
- **D-4637** — Tahlili 3:165: sq 981 kar vs eq 982 kar, norm-sama; ringkasan: 70 syahid Uhud, pemanah turun dari bukit.
- **D-4638** — Pola equran menghilangkan matn Arab MUNCUL rentang ini: 3:161 eq 0 vs sq 690 kar Arab (2 hadith Muslim); 3:162 eq 0 vs sq 272 kar Arab (QS 13:19 + 28:61); 3:163/164 0/0; 3:165 norm-sama.
- **D-4639** — Jalalayn 5/5: 612/326/377/658/816 = 2.789 kar; qiraat *yughalla* 3:161; *wainnahum* takhfif 3:164.
- **D-4640** — Mokhtasar 5/5: 640/365/261/469/778 = 2.513 kar.
- **D-4641** — Shihab vs Muntakhab: 531/258/188/411/559 = 1.947 kar vs 532/259/189/412/561 = 1.953 kar; 5/5 strong (lihat D-4655).
- **D-4642** — Wajiz 5/5: 680/401/231/797/716 = 2.825 kar; Wajiz 3:161 menempatkan konteks pemanah di Uhud.
- **D-4643** — Ringkas = Wajiz verbatim 5/5 (hanya artefak spasi/kutip/apostrof: 163 spasi sebelum koma ×2; 164 apostrof lurus + spasi sebelum koma; 165 gaya tanda kutip ASCII vs tipografis).
- **D-4644** — F-334: 0 8-gram bersama di semua ayat — TIDAK ADA temuan; status F-334 TIDAK BERUBAH; adjudikasi diserahkan ke koordinator.
- **D-4645** — Asbab 3:161 — KLAIM FORMAL baru: Hamka 3:161 memuat TIGA riwayat (Ibn Abbas/Badar *khathifah* merah — didha'ifkan; al-Kalbi/Muqatil/Uhud pemanah — dikuatkan; al-Dhahhak/pengintai) — TAHAN DRAF sampai verifikasi sumber asbab primer (§11 C).
- **D-4646** — Perbedaan latar Badar vs Uhud: riwayat (a) Hamka (Ibn Abbas) + tahlili 3:161 = Badar (selimut merah hilang); Jalalayn 3:160 + riwayat (b) Hamka (al-Kalbi/Muqatil) + Wajiz 3:161 + Mishbah 3:161 = Uhud. TIDAK diputus sesi ini; semua TAHAN DRAF.
- **D-4647** — Rujukan maju Jalalayn 3:160 DITINDAKLANJUTI: "Ayat berikut ini diturunkan ketika hilangnya sehelai permadani merah di waktu perang Uhud lalu sebagian orang mengatakan barangkali Nabilah yang mengambilnya" — klaim asbab 3:161 yang sama, latar Uhud.
- **D-4648** — Hamka 3:163 "ayat Khiyar" = rujukan silang QS 33:28-29 (istri-istri Nabi memilih), BUKAN asbab 3:163.
- **D-4649** — Inventaris hit pola asbab rentang ini: Hamka 161 "sebab turun" ×2, "turunnya ayat" ×1, "sebab" ×11, "turunlah ayat" ×2, "ayat ini turun" ×1; Hamka 163 "turunnya ayat" ×1 (Khiyar); hit lain diadjudikasi kausal/kutipan ayat/rujukan surah lain (Mishbah 164 "diturunkan" ×1 tentang rasul-malaikat QS 6:9; tahlili 162 "diturunkan" ×1 kutipan QS 13:19; tahlili 165 "sebab" ×1; Jalalayn 165 "sebab" ×1).
- **D-4650** — Derau kecil OCR (teks sumber TIDAK diubah): "C9S. al-Isra" (QS 17:95, Mishbah 164) dan "OS. an-Nisa" (QS 4:145, Mishbah 162-163) = "QS."; Hamka 163 "TEIM" dan tanda baca ", " sebelum kutipan 3:164.

### §7.4 — Validasi (D-4651–D-4659)

- **D-4651** — E8 tetap TERBUKA s.d. 3:165: 8 hit "malaikat" baru (Mishbah 164 ×6, Mishbah 165 ×1, Jalalayn 164 ×1) — pembahasan rasul-malaikat (QS 6:9, 17:95) / madad malaikat, BUKAN kelanjutan/penutup ujaran malaikat 3:47; "Jibril" = 0.
- **D-4652** — 2 akar baru (gh-l-l, s-kh-ṭ) — DIKUNCI koordinator 2026-12-01 (lihat D-4587–D-4589).
- **D-4653** — Saksi ẓarf 104 (*yawma* 3:161:11) dan 105 (*ʿinda* 3:163:3) — DIKUNCI; *idh* 3:164:6 = lokus baru saksi 74; saksi bebas berikutnya 106.
- **D-4654** — Bimas GAGAL ke-33; lubang 150 ayat (3:16–165); 2019/latin/catatan kaki/waqf TIDAK TERSEDIA (lihat D-4570).
- **D-4655** — D-1472 = **199/199 strong** (194+5).
- **D-4656** — D-1503 TIDAK BERUBAH: 98/773 (strip-۞) / 97/772 (keep-۞); 69 frasa unik (2-kata 28, 3-kata 41).
- **D-4657** — TIDAK ADA batas mushaf baru (halaman 71, rukuk 58, rubʿ 28 berlanjut — lihat D-4575, D-4582).
- **D-4658** — Status tafsir: Hamka 5/5 SEIMBANG; Mishbah TIDAK SEIMBANG penuh (4 blok/5 ayat, 162–163 GABUNG); tahlili 5/5; ringkas 5/5; Jalalayn 5/5; Mokhtasar 5/5.
- **D-4659** — Ringkas = Wajiz verbatim 5/5; F-334 TIDAK ADA temuan (0 8-gram bersama).

## §8 — Paralelisme

(D-1503 = 98/773 [strip-۞] / 97/772 [keep-۞] — TIDAK BERUBAH pada rentang ini; ukuran grup = 1 untuk kelima ayat.)

### §8.1 — Frasa unik rentang ini (69 frasa)

**3:161 — 17 frasa** (2-kata 7, 3-kata 10):
- 2-kata: *an yaghulla* (3:161:4); *yaghulla waman* (3:161:5); *waman yaghlul* (3:161:6); *yaghlul yati* (3:161:7); *yati bimā* (3:161:8); *bimā ghalla* (3:161:9); *ghalla yawma* (3:161:10).
- 3-kata: *wamā kāna linabiyyin* (3:161:1); *linabiyyin an yaghulla* (3:161:3); *an yaghulla waman* (3:161:4); *yaghulla waman yaghlul* (3:161:5); *waman yaghlul yati* (3:161:6); *yaghlul yati bimā* (3:161:7); *yati bimā ghalla* (3:161:8); *bimā ghalla yawma* (3:161:9); *ghalla yawma l-qiyāmati* (3:161:10); *l-qiyāmati thumma tuwaffā* (3:161:12).

**3:162 — 13 frasa** (2-kata 6, 3-kata 7):
- 2-kata: *afamani ittabaʿa* (3:162:1); *ittabaʿa riḍ'wāna* (3:162:2); *l-lahi kaman* (3:162:4); *kaman bāa* (3:162:5); *bāa bisakhaṭin* (3:162:6); *bisakhaṭin mina* (3:162:7).
- 3-kata: *afamani ittabaʿa riḍ'wāna* (3:162:1); *ittabaʿa riḍ'wāna l-lahi* (3:162:2); *riḍ'wāna l-lahi kaman* (3:162:3); *l-lahi kaman bāa* (3:162:4); *kaman bāa bisakhaṭin* (3:162:5); *bāa bisakhaṭin mina* (3:162:6); *bisakhaṭin mina l-lahi* (3:162:7).

**3:163 — 3 frasa** (2-kata 1, 3-kata 2):
- 2-kata: *hum darajātun* (3:163:1).
- 3-kata: *hum darajātun ʿinda* (3:163:1); *darajātun ʿinda l-lahi* (3:163:2).

**3:164 — 15 frasa** (2-kata 5, 3-kata 10):
- 2-kata: *laqad manna* (3:164:1); *idh baʿatha* (3:164:6); *baʿatha fīhim* (3:164:7); *rasūlan min* (3:164:9); *anfusihim yatlū* (3:164:11).
- 3-kata: *laqad manna l-lahu* (3:164:1); *manna l-lahu ʿalā* (3:164:2); *ʿalā l-mu'minīna idh* (3:164:4); *l-mu'minīna idh baʿatha* (3:164:5); *idh baʿatha fīhim* (3:164:6); *baʿatha fīhim rasūlan* (3:164:7); *fīhim rasūlan min* (3:164:8); *rasūlan min anfusihim* (3:164:9); *min anfusihim yatlū* (3:164:10); *anfusihim yatlū ʿalayhim* (3:164:11).

**3:165 — 21 frasa** (2-kata 9, 3-kata 12):
- 2-kata: *awalammā aṣābatkum* (3:165:1); *muṣībatun qad* (3:165:3); *qad aṣabtum* (3:165:4); *aṣabtum mith'layhā* (3:165:5); *mith'layhā qul'tum* (3:165:6); *qul'tum annā* (3:165:7); *annā hādhā* (3:165:8); *hādhā qul* (3:165:9); *ʿindi anfusikum* (3:165:13).
- 3-kata: *awalammā aṣābatkum muṣībatun* (3:165:1); *aṣābatkum muṣībatun qad* (3:165:2); *muṣībatun qad aṣabtum* (3:165:3); *qad aṣabtum mith'layhā* (3:165:4); *aṣabtum mith'layhā qul'tum* (3:165:5); *mith'layhā qul'tum annā* (3:165:6); *qul'tum annā hādhā* (3:165:7); *annā hādhā qul* (3:165:8); *hādhā qul huwa* (3:165:9); *qul huwa min* (3:165:10); *min ʿindi anfusikum* (3:165:12); *ʿindi anfusikum inna* (3:165:13).

Catatan: daftar frasa di atas mengikuti keluaran skrip `paralel-3-161-165.py` (69 frasa: 2-kata 28, 3-kata 41; per ayat 161:17, 162:13, 163:3, 164:15, 165:21). Transliterasi mengikuti keluaran skrip (mis. *riḍ'wāna*, *mith'layhā*, *qul'tum*). Hitungan "kata-murni=1 (1 ayat)" pada setiap frasa berarti frasa itu hanya muncul di ayat tersebut (unik dalam korpus yang diperiksa); beberapa frasa memiliki hitungan substring lebih tinggi (mis. *ittabaʿa riḍ'wāna* substring=2, *hum darajātun* substring=3, *rasūlan min* substring=5) — lihat keluaran skrip lengkap di `paralel-3-161-165.txt`.

### §8.2 — Tautan paralel terkuat

- **3:161 ≡ QS 2:281** — *thumma tuwaffā kullu nafsin mā kasabat* (2/2); *wahum lā yuẓlamūna* (11/11).
- **3:162 ≡ QS 8:16** — *l-lahi wamawāhu jahannamu* (2/2).
- **3:163 ≡ QS 2:96 / QS 5:71** — *baṣīrun bimā yaʿmalūna* (3/3).
- **3:164 ≡ QS 62:2** — *yatlū ʿalayhim āyātihi wayuzakkīhim wayuʿallimuhumu l-kitāba wal-ḥikmata* (2/2); *wa-in kānū min qablu lafī ḍalālin mubīnin* (2/2).
- **3:164 ≡ QS 2:129** — *fīhim rasūlan* (3/3); *wayuʿallimuhumu l-kitāba* (3/3).
- **3:165 ≡ QS 4:29 / QS 24:61** — *anfusikum inna* (3/3).
- **3:165 — frasa rumusan** — *l-laha ʿalā kulli shayin qadīrun* (11/11, kata murni; substring 22).

## §9 — Putusan koordinator (DIKUNCI koordinator 2026-12-01)

### §9.1 — Putusan umum

1. 2 akar baru gh-l-l dan s-kh-ṭ DIKUNCI sebagai TERVALIDASI (total lab 554 → 556; 546 TERVALIDASI, 10 DRAF) — beserta terjemahan lema §4.8 (gh-l-l *ghalla* "berkhianat (dalam urusan harta rampasan perang)/berbuat curang"; s-kh-ṭ *sakhaṭ* "kemurkaan"). 0-hit pola eksak diverifikasi ulang koordinator.
2. Saksi ẓarf 104 (*yawma* 3:161:11) dan 105 (*ʿinda* 3:163:3) DIKUNCI; *idh* 3:164:6 DIKONFIRMASI sebagai lokus baru saksi 74 (tanpa nomor baru).
3. Klaim asbab 3:161 (Hamka, tiga riwayat) DIKUNCI sebagai TAHAN DRAF (§11 C); perbedaan latar Badar vs Uhud DIKUNCI sebagai KONFLIK SUMBER TERBUKA — TIDAK diputus: latar Badar (riwayat (a) Hamka — Ibn Abbas, didha'ifkan oleh setengah ahli tafsir sebab riwayat itu mengenai Uhud, catatan Hamka sendiri — + tahlili 3:161, narasi implisit) vs latar Uhud (riwayat (b) Hamka — al-Kalbi/Muqatil, dikuatkan — + Jalalayn 3:160, Wajiz 3:161, Mishbah 3:161); riwayat (c) Hamka (al-Dhahhak, pengintai) tanpa latar peperangan yang tegas. Rujukan maju Jalalayn 3:160 DITINDAKLANJUTI (D-4647). Konflik ini dieskalasi ke agen induk sebagai butir keputusan pengguna (verifikasi dari sumber asbab primer) — bukan diputus sepihak (D-4646).
4. D-1472 = 199/199 strong DIKONFIRMASI; D-1503 tidak berubah — DIKUNCI.
5. Bimas gagal ke-33; lubang 150 ayat (3:16–165) — TERBUKA, eskalasi ke agen induk — DIKUNCI.
6. Mishbah TIDAK SEIMBANG penuh (162–163 GABUNG); Hamka 5/5 SEIMBANG — DIKUNCI.
7. Pola equran menghilangkan matn Arab MUNCUL kembali (3:161–162) — DIKUNCI.
8. E8 tetap TERBUKA s.d. 3:165 — DIKUNCI.
9. F-334: 0 8-gram bersama — TIDAK ADA temuan rentang ini — DIKUNCI.

### §9.2 — Putusan saksi ẓarf (DIKUNCI koordinator 2026-12-01)

- **saksi 104 (DIKUNCI)** — *yawma* 3:161:11 (T, akar y-w-m). Preseden: lokus *yawma* masing-masing dinomori tersendiri (saksi 6/8, 32, 86, 92, 100).
- **saksi 105 (DIKUNCI)** — *ʿinda* 3:163:3 (LOC, akar ʿ-n-d). Per-lokus B2; preseden saksi ʿinda 76/77/82, 101.
- ***idh* 3:164:6 (T, tanpa akar) = lokus baru saksi 74** (aturan maju D-1509/B5 opsi b; tanpa nomor baru; D-1509 tetap TAHAN DRAF).
- **Saksi ẓarf bebas berikutnya: 106.**
