# Dossier Ali 'Imran — QS 3:146–150

**Rentang:** QS 3:146–150 (5 ayat). **Butir DRAF:** D-4302–D-4374 (73 butir, §7).
**Status dossier:** SELESAI, menunggu verifikasi koordinator 2026-12-01.
**Berkas kerja:** `analisis-teks-3-146-150.py` + `analisis-teks-3-146-150.json` / `-posisi.json` (teks), `fetch-3-146-150-qac.py` + `qac-3-146-150/` (68 halaman morfologi) + `parse-qac-3-146-150.py` / `.txt` + `morph-rows-3-146-150.json` (anotasi), `bayna-3-146-150.py` / `.json` / `.txt` (Bayna), `fetch-3-146-150.py` + `qc-3-146-150/` + `aqc-3-{146..150}.json` + `aqc-id-3-{146..150}.json` + `banding-3-146-150.py` / `.txt` (QC/AQC), `analisis-tafsir-3-146-150.py` / `.txt` + `hamka-3-146-150-segments.json` / `.txt` + `mishbah-3-146-150-segments.json` / `.txt` + `surahquran-3-146-150-parsed.json` (tafsir), `verifikasi-akar-baru-3-146-150.py` / `.txt` + `qac-verif-akar-3-146-150/` (akar baru), `paralel-3-146-150.py` / `.txt`, `followup-3-146-150.txt` (F-334/diff/E8/asbab lanjutan).

## Ringkasan eksekutif

- **Rentang: 3:146–150, 5 ayat.** Token: **68** (3:146 = 21; 3:147 = 19; 3:148 = 10; 3:149 = 12; 3:150 = 6). QAC = Quran.com API v4 (kata saja) = Bayna.co (tombol mentah, sesudah gabung *yā* + *ayyuhā* di 3:149) = Tanzil = 68, selisih 0. **Kumulatif Surah 3 s.d. 3:150 = 2.470 token; Juz 4 s.d. 3:150 = 893 token; total lab 8.586 token + 29 kata Fatihah**. Token spasi mentah 71 − 3 tanda mandiri = 68. 3:146 ayat terpanjang rentang ini (21 token, 185 kar); 3:150 ayat terpendek rentang ini (6 token, 55 kar). Tanda mandiri rentang ini 3 (3:146 ۗ×1; 3:148 ۗ×1; 3:150 ۖ×1); 3:147 dan 3:149 tanpa tanda waqf mandiri.
- **Teks Arab 5/5 byte-identik Tanzil** (SHA-256 per ayat dihitung programatis dari berkas Tanzil). Syaddah 23, dagger 10, waslah 17, maddah 6, U+06DF 8, U+0654 2, tatweel 2, U+06E2 0, U+06E6 0, U+06E5 1, U+06E7 0, U+06ED 0, U+06D5 0. **Tidak ada codepoint baru vs Surah 2.** **Kumulatif Surah 3: U+06E5 NAIK 18 → 19** (3:146 kata #5 *maʿahu*); **U+0654 NAIK 26 → 28** (3:148 kata #1, #7); **tatweel Tanzil 32 → 34** (3:148 kata #1, #7); U+06E2 tetap 23; U+06E6 tetap 22; U+06E7 tetap 6; U+06ED tetap 1. Quran.com `text_uthmani` strict **1/5** (hanya 3:148), 5/5 setelah strip tatweel; seri Surah 3: 35/150. AlQuranCloud `quran-uthmani` **3/5** (147, 149, 150 identik) — **pola AQC BARU: U+06E2 ×1** (3:146 kata #3, sesudah kasratan) **+ U+06ED ×1** (3:146 kata #7, sesudah ḍammatan) **+ penghapusan tatweel+U+0654 → hamzah polos** di 3:148 kata #7 (pola yang sama seperti 3:145 kata #20). Bayna.co **200**; tombol mentah 21/19/10/13/6, sesudah gabung *yā* + *ayyuhā* = QAC 5/5.
- **Akar baru: DUA (k-y-n di 3:146; s-r-f di 3:147). Total akar lab NAIK 538 → 540 (530 TERVALIDASI, 10 DRAF).** Rentang: 36 akar berkonten berbeda, 41 lema (5 akar berlema 2: q-w-l *qawl*/*qāla*; r-b-b *ribbiyy*/*rabb*; ḥ-s-n *ḥusn*/*muḥsin*; n-ṣ-r *unṣur*/*nāṣir*; k-f-r *kāfir*/*kafara*); lokus DRAF 5 (ʾ-l-h ×5). Komposisi: **47 berkonten (42 T + 5 D) + 21 fungsi + 0 nama diri = 68**. Verifikasi keberadaan: **34/36 akar HIT** pola eksak `| akar |` atas 620 berkas `.md` di `hidden_files`; 2 akar 0-hit (k-y-n, s-r-f) diverifikasi jalur 2/3 (pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat §4.7). **Nama diri: 0** pada rentang ini.
- **Ẓarf: TIDAK ADA saksi baru.** *maʿahu* 3:146:5 (LOC, tanpa akar) = fungsi, **bukan saksi** (preseden *maʿahum* 2:89:9, 2:91:20, 2:101:9 — LOC tanpa akar → fungsi). *waka-ayyin* 3:146:1 (N, tanpa akar) = fungsi. **Tidak ada lokus *idh*/*wa-idh* pada rentang ini** — aturan maju D-1509/B5 (opsi b) tidak terpicu. Saksi bebas berikutnya tetap **99**.
- **Batas mushaf baru: DUA — halaman 69 (dibuka 3:149) dan rukuk 57 (dibuka 3:149).** 3:146–148 halaman 68, 3:149–150 halaman 69; 3:146–148 rukuk 56, 3:149–150 rukuk 57; rubʿ 27 berlanjut (dibuka 3:133); juz 4, hizb 7 berlanjut (QC + AQC sepakat). Waqf kumulatif Tanzil s.d. 3:150 = 631 (ۖ200/ۗ169/ۚ222/ۙ6/ۘ4/ۛ4/۞26; delta ۖ+1, ۗ+2).
- **Lubang Bimas berlanjut (ketiga puluh kalinya):** API 403 (34 byte, `{"code":403,"message":"Forbidden"}`), shell Angular 4.999 byte (ukuran sama persis dengan lubang ke-13 s.d. ke-29; 4.999 byte). Terjemahan 2019, latin, catatan kaki, waqf 3:146–150 TIDAK TERSEDIA (kosong, bukan DRAF-dari-payload). Catatan kaki terakhir terverifikasi tetap no. 86 (3:13). Lubang kini 135 ayat (3:16–150).
- **Tafsir 5/5 HADIR — Mishbah 146/147/148 masing-masing blok sendiri; 149–150 BLOK GABUNG (TIDAK seimbang penuh).** Hamka 5/5 (total segmen 15.355 kar; komentar proper formula 12.561 kar; halaman 945–951), **Mishbah 5/5 hadir** — 146 blok sendiri (norm 3.266 kar), 147 blok sendiri (norm 2.300 kar), 148 blok sendiri (norm 3.749 kar), 149–150 blok gabung AYAT 149-150 (norm 2.638 kar, bersama 149+150), tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5. **Pola equran menghilangkan matn Arab TIDAK MUNCUL rentang ini** (eq 0 vs sq 0 kar Arab di kelima ayat; 146 dan 148 norm-sama; 147/149/150 hanya selisih diakritik/gaya kutip/spasi). **Pola ringkas–Mishbah (F-334): TEMUAN BARU — 1 8-gram bersama** (di 3:147) — **frasa terjemahan Kemenag atas ayat itu sendiri; pengecualian kutipan terjemahan diterapkan; status F-334 TIDAK BERUBAH sepihak** (lihat §5.4). **Ringkas = Wajiz verbatim 5/5** (hanya artefak: spasi sebelum koma di qurano 146/147/148/149; "kam i" dan "d an" di qurano 147/148; 150 norm-sama). **D-1472 kini 184/184 strong** (179+5).
- **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi** di 3:47–3:150 (TERBUKA) — "malaikat" (case-insensitive) = **0 hit baru rentang ini** di semua tafsir; "Jibril" (case-insensitive) = **0 di semua tafsir rentang ini**.
- **Asbab baru — DUA klaim formal baru.** Kesepuluh pola diterapkan + pembacaan manual konteks hit "sebab"/"turun"/"diturunkan". (1) **Hamka 3:147**: "Inilah nasihat kepada pejuang menegakkan agama sepanjang zaman, yang turunnya disebabkan oleh kekecewaan pertama dalam perang Uhud" — klaim asbab formal baru untuk 3:147 (varian morfologis pola "turunnya ayat", anteseden "nasihat" = isi ayat 147), **TAHAN DRAF**. (2) **Tahlili 3:149**: "Menurut Ali bin Abi Talib, ayat ini diturunkan sehubungan dengan peristiwa orang-orang mukmin ketika mendapat pukulan berat dalam Perang Uhud sehingga orang-orang munafik berkata kepada mereka, 'Kembalilah kamu kepada saudara-saudara kamu dan masuklah agama mereka.'" — klaim asbab formal baru untuk 3:149, **TAHAN DRAF**. Semua TAHAN DRAF sampai verifikasi dari sumber asbab primer (§11 C). Hit "turunnya pimpinan" di Hamka 3:148 BUKAN klaim asbab (pimpinan = bimbingan Tuhan, bukan turunnya ayat); hit "diturunkan" di Hamka 3:148 dan 3:150 adalah isi kutipan terjemahan 3:151 (blok/ekor kutip), bukan klaim asbab. Klaim kronologi nuzul baru yang terpisah: tidak ada.
- **Paralelisme: D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Tidak ada ayat-identik baru (kelima ayat grup ukuran 1). Tautan terkuat: 3:147 ≡ 2:250 (*wathabbit aqdāmanā wa-unṣur'nā ʿalā l-qawmi* 4/4; *ʿalā l-qawmi l-kāfirīna* 4/4); 3:148 ≡ 3:134/5:93 (*wal-lahu yuḥibbu l-muḥsinīna* 3/3); 3:149 ≡ 3:100 (*in tuṭīʿū* 2/2; *āmanū in tuṭīʿū* 2/2) dan 5:21 (*fatanqalibū khāsirīna* 2/2) dan 3:144 (*ʿalā aʿqābikum* 3/3); 3:146 ≡ 12:105/22:48/29:60/47:13/65:8 (*waka-ayyin min* 6/6). Frasa unik (1/1) rentang ini: **73** — 2-kata 27 + 3-kata 46 (3:146 = 33, 3:147 = 16, 3:148 = 9, 3:149 = 10, 3:150 = 5).
- **73 butir DRAF baru D-4302–D-4374** (§7 sekuensial).

## §1 — Metadata

| Butir | Isi |
|---|---|
| Rentang | QS 3:146–150 (5 ayat) |
| Juz | Juz 4 (dibuka 3:93; s.d. 3:150 = 893 token) |
| Token | 68 (21/19/10/12/6) |
| Kumulatif Surah 3 | 2.470 (2.402 s.d. 3:145 + 68) |
| Kumulatif Juz 4 | 893 (825 s.d. 3:145 + 68) |
| Total lab | 8.586 token + 29 kata Fatihah (8.518 + 68) |
| Akar lab | **540 (530 TERVALIDASI, 10 DRAF)** — NAIK dari 538 (2 akar baru) |
| Akar rentang | 36 berbeda, 41 lema (5 akar berlema 2) |
| Lokus DRAF | 5 (ʾ-l-h ×5) |
| Nama diri | 0 |
| Saksi ẓarf baru | **0 — *maʿahu* 3:146:5 (LOC, tanpa akar) = fungsi, bukan saksi; bukan *idh*/*wa-idh* (D-1509 tidak terpicu); saksi bebas berikutnya tetap 99** |
| Halaman mushaf | **69 (BARU; dibuka 3:149)** — 3:146–148 halaman 68, 3:149–150 halaman 69 |
| Rukuk | **57 (BARU; dibuka 3:149)** — 3:146–148 rukuk 56, 3:149–150 rukuk 57 |
| Rubʿ / hizb | 27 (berlanjut; dibuka 3:133); hizb 7 |
| Catatan kaki terakhir terverifikasi | no. 86 (3:13) |
| Bimas | GAGAL ke-30 (403 + shell Angular 4.999 byte) — 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Tafsir | Hamka 5/5, **Mishbah 5/5 hadir (146/147/148 masing-masing blok sendiri; 149–150 blok gabung AYAT 149-150 — TIDAK seimbang penuh)**, tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5 |
| F-334 | **TEMUAN BARU: 1 8-gram bersama** (di 3:147) — frasa terjemahan Kemenag atas ayat itu sendiri; pengecualian kutipan terjemahan diterapkan; status TIDAK BERUBAH sepihak (DIADJUDIKASI koordinator); 3:146/148/149/150 tetap 0 |
| D-1472 | **184/184 strong** (179+5) |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah); tidak ada ayat-identik baru |
| Nomor D berikutnya | D-4375 |

## §2 — Standar edisi

Sama seperti dossier 3:141–145 dan seluruh seri Ali 'Imran (standar-korpus.md): teks Arab dari berkas Tanzil Uthmani v1.1 yang diunduh (SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — terverifikasi cocok sesi ini); morfologi QAC Leeds `wordmorphology.jsp` disilang Quran.com API v4 dan Bayna.co; terjemahan Kemenag 2019 dari bacaan langsung Bimas (GAGAL — lubang ke-30, lihat §3.4); Inggris Saheeh International (Quran.com resource 20); transliterasi SKB 1987; tafsir Hamka/Quraish Shihab/Kemenag diringkas kata-kata sendiri; **uraian kosong TIDAK BOLEH diisi dari tafsir lain**; qiraat selain Hafs seluruhnya DRAF; rasm Utsmani lapis utama, imla'i belum diputuskan; klasifikasi ẓarf per lokus dari halaman morfologi QAC; definisi token = token QAC; tanda waqf mandiri bukan token (D-62); **semua nomor lokus memakai penomoran kata QAC, BUKAN penomoran spasi-mentah**. Putusan validasi 2026-12-01 (standar-korpus.md §11) dipatuhi: A1 ʾ-l-h TAHAN DRAF (5 lokus pada rentang ini tetap DRAF, tidak diputus); A2 n-w-s TAHAN DRAF (tidak ada lokus n-w-s pada rentang ini); A11 cakupan ṣ-l-w (DRAF hanya lema *aṣ-ṣalāh* — tidak ada lokus ṣ-l-w pada rentang ini, tidak terpicu); B1 D-48 tetap KONFLIK; B2 tolak konsolidasi saksi ʿinda (diterapkan sebagai prinsip per-lokus — tidak ada lokus ẓarf baru pada rentang ini; lihat §4.5); B3 terima n-d-y untuk 2:171:12 (tidak ada lokus *nidāʾ* pada rentang ini); B4 *kullamā* TAHAN DRAF untuk 2:87:17/2:100:1 (tidak ada lokus *kullamā* pada rentang ini); B5 D-1509 TAHAN DRAF (tidak ada lokus *idh*/*wa-idh* pada rentang ini — aturan maju opsi b tidak terpicu — lihat §4.5); C semua asbab TAHAN DRAF sampai verifikasi primer (DUA klaim asbab baru pada rentang ini — Hamka 3:147, tahlili 3:149 — dicatat dan DITAHAN, lihat §5.8); F4 penilaian koordinator Juz 3 diterima, klausul f-ʾ-y MOOT (tidak ada lokus f-ʾ-y pada rentang ini); F5 F-334 DITERIMA sebagai temuan lab (temuan baru 1 8-gram dicatat dengan nomor D sendiri dan DIADJUDIKASI koordinator: BUKAN sinyal peminjaman — pengecualian kutipan terjemahan; status F-334 TIDAK BERUBAH sepihak, lihat §5.4); E8 ujaran malaikat 3:47 tetap TERBUKA. **Muqaddimah Juz 4 (10.644 kar) sudah tercatat di dossier 3:91–95** (standar-korpus.md §11, catatan koordinator — cetakan Al-Azhar memulai Juz 4 pada 3:92, mushaf standar pada 3:93) — **dirujuk ulang di sini (§5.1.2), jangan hitung ganda**. **Metode yang berlaku:** strong-normalizer D-1472 kupas "?", ’/', ".", '"', "!" di ujung (berulang, bersama spasi); pemeriksaan E8 case-insensitive ("malaikat" DAN "Malaikat"). **Makna lema-lemma dari 7 akar baru 3:101–105 (ʿ-ṣ-m, ḥ-b-l, ṣ-b-ḥ, sh-f-w, ḥ-f-r, n-q-dh, n-k-r) belum diputus** — tidak satu pun muncul pada rentang ini, tidak terpicu. **Metode yang berlaku (diputuskan koordinator 2026-12-01): set pola pencarian asbab = 10 frasa** — "asbab", "sebab turun", "turun berkenaan dengan", "diturunkanlah ayat ini", "turunnya ayat", "sebab", "diturunkan", "turunlah ayat", "ayat ini turun", "turun ketika". Kesepuluh pola diterapkan pada rentang ini (§5.8); hit baru tetap diadjudikasi manual. Narasi implisit tanpa frasa "turun" dicatat sebagai narasi nuzul implisit, bukan klaim asbab formal; klaim kronologi ("mula-mula/pertama diturunkan tentang ...") dicatat sebagai klaim kronologi nuzul, TAHAN DRAF sampai verifikasi dari sumber tartīb al-nuzūl. **Pengecualian kutipan terjemahan F-334 (adjudikasi koordinator D-4214, dossier 3:136–140; ditegaskan D-4290, dossier 3:141–145):** 8-gram bersama yang merupakan frasa terjemahan Kemenag atas ayat itu sendiri (kutipan/render ayat yang dipakai kedua tafsir) BUKAN sinyal peminjaman — dicatat dengan nomor D sendiri sebagai catatan metode, status F-334 TIDAK BERUBAH sepihak; adjudikasi diserahkan ke koordinator.

## §3 — Teks dan terjemahan

### §3.1 — Teks Arab (Tanzil, verbatim) dan hitungan token

Berkas Tanzil `hidden_files/tanzil/quran-uthmani-txt2.txt` terverifikasi SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (cocok) sebelum ekstraksi. Teks di bawah ini diekstrak programatis dari berkas itu, bukan disalin dari web (baris Arab disisipkan programatis dari berkas Tanzil; SHA-256 per ayat di bawah dihitung programatis dari berkas yang sama).

**3:146** — وَكَأَيِّن مِّن نَّبِىٍّ قَٰتَلَ مَعَهُۥ رِبِّيُّونَ كَثِيرٌ فَمَا وَهَنُوا۟ لِمَآ أَصَابَهُمْ فِى سَبِيلِ ٱللَّهِ وَمَا ضَعُفُوا۟ وَمَا ٱسْتَكَانُوا۟ ۗ وَٱللَّهُ يُحِبُّ ٱلصَّٰبِرِينَ

**3:147** — وَمَا كَانَ قَوْلَهُمْ إِلَّآ أَن قَالُوا۟ رَبَّنَا ٱغْفِرْ لَنَا ذُنُوبَنَا وَإِسْرَافَنَا فِىٓ أَمْرِنَا وَثَبِّتْ أَقْدَامَنَا وَٱنصُرْنَا عَلَى ٱلْقَوْمِ ٱلْكَٰفِرِينَ

**3:148** — فَـَٔاتَىٰهُمُ ٱللَّهُ ثَوَابَ ٱلدُّنْيَا وَحُسْنَ ثَوَابِ ٱلْـَٔاخِرَةِ ۗ وَٱللَّهُ يُحِبُّ ٱلْمُحْسِنِينَ

**3:149** — يَٰٓأَيُّهَا ٱلَّذِينَ ءَامَنُوٓا۟ إِن تُطِيعُوا۟ ٱلَّذِينَ كَفَرُوا۟ يَرُدُّوكُمْ عَلَىٰٓ أَعْقَٰبِكُمْ فَتَنقَلِبُوا۟ خَٰسِرِينَ

**3:150** — بَلِ ٱللَّهُ مَوْلَىٰكُمْ ۖ وَهُوَ خَيْرُ ٱلنَّٰصِرِينَ

| Ayat | Token | Karakter | Byte | SHA-256 |
|---|---|---|---|---|
| 3:146 | 21 | 185 | 349 | `c79345564631e1649d9e030077d5612d0247f2da0af007ea4e0de3a9b99ee27c` |
| 3:147 | 19 | 172 | 326 | `9d7949d92f5abc1016ec29ecb6c9f1eec912668cbb37e1feaaacf77c1e273604` |
| 3:148 | 10 | 107 | 204 | `de2b37d7abca0fdea5fdc7ec036cc07ea58ec5022935746e4a624d747ca1ddd6` |
| 3:149 | 12 | 130 | 249 | `082a898b63abe31e79790082a0cf69b2849c1451a160915b86064b5b88d38115` |
| 3:150 | 6 | 55 | 104 | `8e4c4c6c05dd5866189776a2fd77f7d7729d8494ecf1cae285e7eef0d1ea943c` |

**Total rentang: 68 token** (21 + 19 + 10 + 12 + 6). **Kumulatif Surah 3 s.d. 3:150 = 2.470 token** (2.402 s.d. 3:145 + 68). **Kumulatif Juz 4 s.d. 3:150 = 893 token** (825 s.d. 3:145 + 68). **Total lab = 8.586 token + 29 kata Fatihah** (8.518 + 68). 3:146 ayat terpanjang rentang ini (21 token, 185 kar); 3:150 ayat terpendek rentang ini (6 token, 55 kar). Tanda mandiri rentang ini: 3:146 — ۗ×1 (sesudah kata QAC #18), 3:147 — (tidak ada), 3:148 — ۗ×1 (sesudah kata QAC #7), 3:149 — (tidak ada), 3:150 — ۖ×1 (sesudah kata QAC #3) — total 3 tanda mandiri.

| Ayat | QAC | Token spasi mentah Tanzil | Tanda mandiri (bukan token) | Selisih QAC vs naif |
|---|---|---|---|---|
| 3:146 | 21 | 22 | 1 (ۗ×1) | 0 |
| 3:147 | 19 | 19 | 0 | 0 |
| 3:148 | 10 | 11 | 1 (ۗ×1) | 0 |
| 3:149 | 12 | 12 | 0 | 0 |
| 3:150 | 6 | 7 | 1 (ۖ×1) | 0 |
| **Total** | **68** | **71** | **3** | **0** |

Selisih token spasi mentah (71) vs QAC (68) = 3, sepenuhnya dijelaskan 3 tanda mandiri. QAC = kata berjenis `word` pada array `words` Quran.com API v4 (21/19/10/12/6 — kata berjenis `end` di akhir tiap ayat dikeluarkan, konvensi yang sama seperti rentang sebelumnya); Bayna.co (tombol mentah 21/19/10/13/6, sesudah gabung *yā* + *ayyuhā* di 3:149 = 12 — lihat §3.8; meta Bayna 3:149 = "13 words" = hitungan tombol mentah). Hitung naif atas seluruh Surah 3 s.d. 3:150: 2.615 token spasi − 141 tanda mandiri − 4 kata basmalah 3:1 (D-2086) = **2.470** — cocok dengan kumulatif (dihitung ulang sesi ini dari berkas Tanzil).

### §3.2 — Syaddah, tatweel, dan codepoint khusus (Tanzil)

**Syaddah 23; dagger-alif 10; waslah 17; maddah 6; sukun bundar U+06DF 8; hamzah-di-atas U+0654 2; tatweel 2; U+06E2 0; U+06E6 0; U+06E5 1; U+06E7 0; U+06ED 0; tanwin fathatan 0, dammatan 1, kasratan 1; sukun U+0652 25.** Per ayat (nomor kata = penomoran QAC — diverifikasi programatis dari berkas Tanzil, `analisis-teks-3-146-150-posisi.json`):

- **3:146** — syaddah 10 (kata QAC #1, #2, #3 ×2, #6 ×2, #14, #19, #20, #21), dagger 2 (kata #4 `qātala`, #21 `l-ṣābirīna`), waslah 4 (kata #14, #18, #19, #21), maddah 1 (kata #10 `limā`), sukun 2 (kata #11, #18), **U+06DF 3 (kata #9 `wahanū`, #16 `ḍaʿufū`, #18 `istakānū`)**, **U+06E5 1 (kata #5 `maʿahu`)**, dammatan 1 (kata #7 `kathīrun`), kasratan 1 (kata #3 `nabiyyin`).
- **3:147** — syaddah 3 (kata #4, #7, #14), dagger 1 (kata #19 `l-kāfirīna`), waslah 4 (kata #8, #16, #18, #19), maddah 2 (kata #4 `illā`, #12 `fī`), sukun 12 (kata #3 ×2, #8 ×2, #11, #13, #14, #15, #16, #18 ×2, #19), **U+06DF 1 (kata #6 `qālū`)**.
- **3:148** — syaddah 4 (kata #2, #4, #8, #9), dagger 1 (kata #1 `fa-ātāhumu`), waslah 5 (kata #2, #4, #7, #8, #10), sukun 5 (kata #4, #5, #7, #10 ×2), **U+0654 2 (kata #1 `fa-ātāhumu`, #7 `l-ākhirati`)**, **tatweel 2 (kata #1 `fa-ātāhumu`, #7 `l-ākhirati`)**.
- **3:149** — syaddah 4 (kata #1, #2, #6, #8), dagger 4 (kata #1 `yāayyuhā`, #9 `ʿalā`, #10 `aʿqābikum`, #12 `khāsirīna`), waslah 2 (kata #2, #6), maddah 3 (kata #1, #3, #9), sukun 3 (kata #8, #10 ×2), **U+06DF 4 (kata #3 `āmanū`, #5 `tuṭīʿū`, #7 `kafarū`, #11 `fatanqalibū`)**.
- **3:150** — syaddah 2 (kata #2, #6), dagger 2 (kata #3 `mawlākum`, #6 `l-nāṣirīna`), waslah 2 (kata #2, #6), sukun 3 (kata #3 ×2, #5).

**Tidak ada codepoint baru vs Surah 2** (himpunan codepoint rentang ini ⊆ himpunan Surah 2 — diverifikasi programatis atas seluruh 6.236 baris Tanzil). U+06D5 di teks Tanzil rentang ini = 0; **U+06D5 = 0 di seluruh berkas Tanzil** (dihitung ulang sesi ini). **Kumulatif Surah 3 s.d. 3:150: U+06E5 NAIK 18 → 19** (3:146 kata #5); **U+0654 NAIK 26 → 28** (3:148 kata #1, #7); **U+06E2 tetap 23; U+06E6 tetap 22; U+06E7 tetap 6; U+06ED tetap 1** (tidak satu pun yang berubah); **tatweel Tanzil Surah 3 NAIK 32 → 34** (3:148 kata #1 `fa-ātāhumu`, #7 `l-ākhirati` — tatweel memang ada di dalam berkas Tanzil sendiri pada kedua kata ini, bukan tambahan QC/AQC). **Tatweel 2 di Tanzil rentang ini** (bandingkan §3.8: Quran.com menambah tatweel di atasnya di kata-kata lain).

### §3.3 — Transliterasi Latin Bimas — TIDAK TERSEDIA

Medan `latin` API Bimas untuk 3:146–150 **tidak dapat diperoleh sesi ini**: live re-fetch GAGAL (D-4308) dan tidak ada payload tersimpan untuk ayat-ayat ini. **Tidak ada latin yang dikutip di berkas ini.** Jangan isi dari Quran.com atau dari ingatan. Perlu pembacaan langsung ulang (live browser) seperti D-2106.

### §3.4 — Terjemahan Kemenag Edisi Penyempurnaan 2019 — TIDAK TERSEDIA

Medan `translation` API Bimas untuk 3:146–150 **tidak dapat diperoleh sesi ini** (alasan yang sama, D-4308). **Tidak ada terjemahan 2019 yang dikutip di berkas ini — baik verbatim maupun parafrasa.** Perbandingan redaksi §3.7 di bawah ini hanya memuat R33 dan pra-2019; kolom 2019 dikosongkan dengan sengaja dan ditandai TIDAK TERSEDIA. Perlu pembacaan langsung ulang (live browser).

### §3.5 — Catatan kaki Bimas — TIDAK DIKETAHUI

Apakah ada catatan kaki Kemenag di 3:146–150 **tidak diketahui sesi ini** (Bimas tidak terbaca; tidak ada payload). **Jangan tulis "tidak ada catatan kaki"** — itu klaim yang belum terverifikasi. Nomor catatan kaki terakhir yang terverifikasi tetap **no. 86 (3:13)**.

### §3.6 — Terjemahan Inggris — Saheeh International (Quran.com API v4, resource 20)

#### QS 3:146

And how many a prophet [fought in battle and] with him fought many religious scholars. But they never lost assurance due to what afflicted them in the cause of Allāh, nor did they weaken or submit. And Allāh loves the steadfast.

#### QS 3:147

And their words were not but that they said, "Our Lord, forgive us our sins and the excess [committed] in our affairs and plant firmly our feet and give us victory over the disbelieving people."

#### QS 3:148

So Allāh gave them the reward of this world and the good reward of the Hereafter. And Allāh loves the doers of good.

#### QS 3:149

O you who have believed, if you obey those who disbelieve, they will turn you back on your heels, and you will [then] become losers.

#### QS 3:150

But Allāh is your protector, and He is the best of helpers.

`<sup>` pada Saheeh: **0 di kelima ayat**. Petik ganda `"` Saheeh: **2 di 3:147, 0 di ayat lain**. U+00AD (soft hyphen) = 0 pada kelima Saheeh (diperiksa atas payload JSON mentah). Catatan: Saheeh 3:147 **berakhir dengan tanda petik `"`** sesudah titik ("...disbelieving people.\""); Saheeh 3:146/3:148/3:149/3:150 berakhir dengan titik ".".

### §3.7 — Perbandingan redaksi: 2019 (TIDAK TERSEDIA) vs Quran.com resource 33 vs pra-2019

Resource 33 (R33) adalah redaksi ketiga, bukan saksi 2019. Teks R33 diambil verbatim dari payload API Quran.com v4; pra-2019 dari AlQuranCloud edisi `id.indonesian`. **Kolom 2019 dikosongkan dengan sengaja (TIDAK TERSEDIA — D-4308).**

- **3:146** — 2019: TIDAK TERSEDIA. / R33: 'Dan betapa banyak nabi yang berperang didampingi sejumlah besar dari pengikut(nya) yang bertakwa. Mereka tidak (menjadi) lemah karena bencana yang menimpanya di jalan Allah, tidak patah semangat dan tidak (pula) menyerah (kepada musuh). Dan Allah mencitai orang-orang yang sabar.' / pra-2019: 'Dan berapa banyaknya nabi yang berperang bersama-sama mereka sejumlah besar dari pengikut(nya) yang bertakwa. Mereka tidak menjadi lemah karena bencana yang menimpa mereka di jalan Allah, dan tidak lesu dan tidak (pula) menyerah (kepada musuh). Allah menyukai orang-orang yang sabar.'
- **3:147** — 2019: TIDAK TERSEDIA. / R33: 'Dan tidak lain ucapan mereka hanyalah doa, "Ya Tuhan kami, ampunilah dosa-dosa kami dan tindakan-tindakan kami yang berlebihan (dalam) urusan kami<sup foot_note=135100>1</sup> dan tetapkanlah pendirian kami, dan tolonglah kami terhadap orang-orang kafir."' / pra-2019: 'Tidak ada doa mereka selain ucapan: "Ya Tuhan kami, ampunilah dosa-dosa kami dan tindakan-tindakan kami yang berlebih-lebihan dalam urusan kami dan tetapkanlah pendirian kami, dan tolonglah kami terhadap kaum yang kafir".'
- **3:148** — 2019: TIDAK TERSEDIA. / R33: 'Maka Allah memberi mereka pahala di dunia<sup foot_note=135101>1</sup> dan pahala yang baik di akhirat. Dan Allah mencintai orang-orang yang berbuat kebaikan.' / pra-2019: 'Karena itu Allah memberikan kepada mereka pahala di dunia dan pahala yang baik di akhirat. Dan Allah menyukai orang-orang yang berbuat kebaikan.'
- **3:149** — 2019: TIDAK TERSEDIA. / R33: 'Wahai orang-orang yang beriman! Jika kamu menaati orang-orang yang kafir, niscaya mereka akan mengembalikan kamu ke belakang (murtad), maka kamu akan kembali menjadi orang yang rugi.' / pra-2019: 'Hai orang-orang yang beriman, jika kamu mentaati orang-orang yang kafir itu, niscaya mereka mengembalikan kamu ke belakang (kepada kekafiran), lalu jadilah kamu orang-orang yang rugi.'
- **3:150** — 2019: TIDAK TERSEDIA. / R33: 'Tetapi hanya Allahlah pelindungmu, dan Dia Penolong yang terbaik.' / pra-2019: 'Tetapi (ikutilah Allah), Allahlah Pelindungmu, dan Dialah sebaik-baik Penolong.'

Penanda catatan kaki inline R33: **3:146 = 0, 3:147 = 1, 3:148 = 1, 3:149 = 0, 3:150 = 0**. Petik ganda `"` R33: **2 di 3:147, 0 di ayat lain**; pra-2019: **2 di 3:147, 0 di ayat lain**. U+00AD = 0 di semua teks R33 dan pra-2019 rentang ini (diperiksa dari JSON mentah — tidak perlu pembersihan). Catatan redaksi lain: R33 3:146 memakai "Dan betapa banyak nabi yang berperang didampingi" + "tidak (menjadi) lemah karena bencana yang menimpanya" + "tidak patah semangat" + **"mencitai" (kemungkinan salah ketik untuk "mencintai")** (pra-2019: "Dan berapa banyaknya nabi yang berperang bersama-sama mereka" + "tidak menjadi lemah karena bencana yang menimpa mereka" + "tidak lesu" + "Allah menyukai"); R33 3:147 memakai "Dan tidak lain ucapan mereka hanyalah doa" + "yang berlebihan (dalam) urusan kami" + "terhadap orang-orang kafir" (pra-2019: "Tidak ada doa mereka selain ucapan" + "yang berlebih-lebihan dalam urusan kami" + "terhadap kaum yang kafir"); R33 3:148 memakai "Maka Allah memberi mereka pahala di dunia" + "mencintai" (pra-2019: "Karena itu Allah memberikan kepada mereka pahala di dunia" + "menyukai"); R33 3:149 memakai "Wahai orang-orang yang beriman!" + "niscaya mereka akan mengembalikan kamu ke belakang (murtad), maka kamu akan kembali menjadi orang yang rugi" (pra-2019: "Hai orang-orang yang beriman," + "niscaya mereka mengembalikan kamu ke belakang (kepada kekafiran), lalu jadilah kamu orang-orang yang rugi"); R33 3:150 memakai "Tetapi hanya Allahlah pelindungmu, dan Dia Penolong yang terbaik" (pra-2019: "Tetapi (ikutilah Allah), Allahlah Pelindungmu, dan Dialah sebaik-baik Penolong").

### §3.8 — Quran.com API v4 dan Bayna.co

#### (a) Quran.com `text_uthmani` (teks Arab)

| Ayat | Tanzil (kar) | QC (kar) | Sama strict? | Tatweel QC di atas Tanzil | Catatan |
|---|---|---|---|---|---|
| 3:146 | 185 | 187 | TIDAK | kata #4, #21 | 2 tatweel tambahan; QC total 2 vs Tanzil 0 |
| 3:147 | 172 | 173 | TIDAK | kata #19 | 1 tatweel tambahan; QC total 1 vs Tanzil 0 |
| 3:148 | 107 | 107 | YA | — | identik |
| 3:149 | 130 | 133 | TIDAK | kata #1, #10, #12 | 3 tatweel tambahan; QC total 3 vs Tanzil 0 |
| 3:150 | 55 | 56 | TIDAK | kata #6 | 1 tatweel tambahan; QC total 1 vs Tanzil 0 |
| **Total** | **649** | **656** | **1/5 strict; 5/5 sesudah strip tatweel** | **7** | QC total tatweel 9 vs Tanzil 2 |

Perbandingan ketat (`strip tatweel`): 3:146 = 2 tatweel; 3:147 = 1 tatweel; 3:148 = 0; 3:149 = 3 tatweel; 3:150 = 1 tatweel. Seri Surah 3 hingga 3:150: 35/150 (34/145 + 1/5). Seluruh perbedaan QC vs Tanzil rentang ini adalah tatweel; selain itu byte-identik (diperiksa dari JSON mentah, kata-per-kata). Waqf Quran.com = Tanzil 5/5. `words` array `word` counts = QAC 21/19/10/12/6.

**Analisis tatweel Quran.com vs Tanzil (per kata, dari JSON mentah — `text_uthmani` tingkat ayat vs Tanzil):**

- **3:146** — QC tatweel 2 vs Tanzil 0 (tambahan 2: kata #4 `qātala` QC `قَـٰتَلَ`, kata #21 `l-ṣābirīna` QC `ٱلصَّـٰبِرِينَ` — tatweel 1× masing-masing).
- **3:147** — QC tatweel 1 vs Tanzil 0 (tambahan 1: kata #19 `l-kāfirīna` QC `ٱلْكَـٰفِرِينَ` — tatweel 1×).
- **3:148** — QC tatweel 0 vs Tanzil 2 (strict-identik; kata #1 `fa-ātāhumu` dan #7 `l-ākhirati` sudah bertatweel di Tanzil sendiri, QC tidak menambah).
- **3:149** — QC tatweel 3 vs Tanzil 0 (tambahan 3: kata #1 `yāayyuhā` QC `يَـٰٓأَيُّهَا`, kata #10 `aʿqābikum` QC `أَعْقَـٰبِكُمْ`, kata #12 `khāsirīna` QC `خَـٰسِرِينَ` — tatweel 1× masing-masing).
- **3:150** — QC tatweel 1 vs Tanzil 0 (tambahan 1: kata #6 `l-nāṣirīna` QC `ٱلنَّـٰصِرِينَ` — tatweel 1×).

**Pola:** semua 7 tatweel tambahan QC jatuh pada kata yang mengandung dagger-alif (U+0670) — konsisten dengan pola rentang-rentang sebelumnya (QC menyisipkan tatweel sebelum dagger-alif).

#### (b) AlQuranCloud `quran-uthmani` (teks Arab)

| Ayat | Sama strict? | Selisih vs Tanzil |
|---|---|---|
| 3:146 | TIDAK | **U+06E2 ×1** (kata #3 `nabiyyin` — U+06E2 sesudah kasratan) **+ U+06ED ×1** (kata #7 `kathīrun` — U+06ED sesudah ḍammatan) |
| 3:147 | YA | identik |
| 3:148 | TIDAK | kata #7 `l-ākhirati`: AQC membuang tatweel + mengganti U+0654 dengan hamzah polos (Tanzil `ٱلْـَٔاخِرَةِ` → AQC `ٱلْءَاخِرَةِ`) |
| 3:149 | YA | identik |
| 3:150 | YA | identik |

**AlQuranCloud `quran-uthmani` 3/5** (147, 149, 150 identik). Waqf AQC = Tanzil 5/5. **Pola AQC BARU rentang ini** — berbeda dengan pola U+06ED rentang 3:141–145 (4 tambahan U+06ED, 3 sesudah fatḥatan + 1 sesudah ḍammatan): rentang ini **1 tambahan U+06E2 (sesudah kasratan — codepoint U+06E2 baru muncul sebagai tambahan AQC)** + **1 tambahan U+06ED (sesudah ḍammatan)**, ditambah **penghapusan tatweel+U+0654 → hamzah polos** di 3:148 kata #7 — pola penghapusan yang sama seperti 3:145 kata #20 pada rentang lalu (kini kejadian kedua pola itu).

#### (c) Bayna.co — 200

Tombol mentah: 3:146 = 21, 3:147 = 19, 3:148 = 10, 3:149 = 13, 3:150 = 6. **Tombol mentah = QAC 5/5 sesudah gabung *yā* + *ayyuhā* di 3:149** (tombol mentah 13 → 12 sesudah gabung; meta Bayna 3:149 = "13 words" = hitungan tombol mentah). **0 `data-r` mismatch vs QAC**; **0 Bayna-r pada lokus tanpa-akar QAC**. Waqf Bayna = Tanzil 5/5.

#### (d) Saheeh International — per ayat

| Ayat | Karakter | `<sup>` | Petik `"` | U+00AD |
|---|---|---|---|---|
| 3:146 | 228 | 0 | 0 | 0 |
| 3:147 | 194 | 0 | 2 | 0 |
| 3:148 | 116 | 0 | 0 | 0 |
| 3:149 | 132 | 0 | 0 | 0 |
| 3:150 | 59 | 0 | 0 | 0 |

#### (e) Quran.com resource 33 (R33) — per ayat

| Ayat | Karakter | `<sup>` | Petik `"` | U+00AD |
|---|---|---|---|---|
| 3:146 | 279 | 0 | 0 | 0 |
| 3:147 | 255 | 1 | 2 | 0 |
| 3:148 | 158 | 1 | 0 | 0 |
| 3:149 | 182 | 0 | 0 | 0 |
| 3:150 | 65 | 0 | 0 | 0 |

#### (f) Batas mushaf

| Batas | Ayat dibuka | Status rentang ini |
|---|---|---|
| Halaman | **69 (dibuka 3:149)** | **BARU** (QC `page_number` + AQC `page` sepakat: 68 untuk 3:146–148, 69 untuk 3:149–150; rentang sebelumnya halaman 68) |
| Rukuk | **57 (dibuka 3:149)** | **BARU** (QC `ruku_number` + AQC `ruku` sepakat: 56 untuk 3:146–148, 57 untuk 3:149–150; rentang sebelumnya rukuk 56) |
| Rubʿ | 27 (dibuka 3:133) | berlanjut (QC `rub_el_hizb_number` + AQC `hizbQuarter` sepakat: 27 untuk 3:146–150) |
| Juz | 4 (dibuka 3:93) | berlanjut |
| Hizb | 7 | berlanjut |

**Waqf kumulatif Tanzil s.d. 3:150 = 631** (ۖ200/ۗ169/ۚ222/ۙ6/ۘ4/ۛ4/۞26; delta rentang ini ۖ+1, ۗ+2). **Surah 3 saja s.d. 3:150 = 141** (ۖ39/ۗ52/ۚ43/۞7).

## §4 — Morfologi dan anotasi

### §4.1 — Tabel morfologi

| Lokus | Kata | Morfologi (QAC) | Akar | Lema | Kelas | Catatan |
|---|---|---|---|---|---|---|
| 3:146:1 | waka-ayyin | REM+N | — | — | fungsi | tanpa akar (kinayah "betapa banyak") |
| 3:146:2 | min | P | — | — | fungsi | |
| 3:146:3 | nabiyyin | N | n-b-ʾ | nabiyy | berkonten (T) | |
| 3:146:4 | qātala | V | q-t-l | qātala | berkonten (T) | |
| 3:146:5 | maʿahu | LOC+PRON | — | — | fungsi | **ẓarf makān tanpa akar — bukan saksi** (lihat §4.5) |
| 3:146:6 | ribbiyyūna | N | r-b-b | ribbiyy | berkonten (T) | lema 1 dari 2 (lihat §4.2) |
| 3:146:7 | kathīrun | ADJ | k-th-r | kathīr | berkonten (T) | |
| 3:146:8 | famā | CONJ+NEG | — | — | fungsi | |
| 3:146:9 | wahanū | V+PRON | w-h-n | wahana | berkonten (T) | |
| 3:146:10 | limā | P+REL | — | — | fungsi | |
| 3:146:11 | aṣābahum | V+PRON | ṣ-w-b | aṣāba | berkonten (T) | |
| 3:146:12 | fī | P | — | — | fungsi | |
| 3:146:13 | sabīli | N | s-b-l | sabīl | berkonten (T) | |
| 3:146:14 | l-lahi | PN | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:146:15 | wamā | CONJ+NEG | — | — | fungsi | |
| 3:146:16 | ḍaʿufū | V+PRON | ḍ-ʿ-f | ḍaʿufa | berkonten (T) | |
| 3:146:17 | wamā | CONJ+NEG | — | — | fungsi | |
| 3:146:18 | is'takānū | V+PRON | k-y-n | istakāna | berkonten (T) | **akar BARU** |
| 3:146:19 | wal-lahu | REM+PN | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:146:20 | yuḥibbu | V | ḥ-b-b | aḥabba | berkonten (T) | |
| 3:146:21 | l-ṣābirīna | N | ṣ-b-r | ṣābir | berkonten (T) | |
| 3:147:1 | wamā | REM+NEG | — | — | fungsi | |
| 3:147:2 | kāna | V | k-w-n | kāna | berkonten (T) | |
| 3:147:3 | qawlahum | N+PRON | q-w-l | qawl | berkonten (T) | lema 1 dari 2 (lihat §4.2) |
| 3:147:4 | illā | RES | — | — | fungsi | |
| 3:147:5 | an | SUB | — | — | fungsi | |
| 3:147:6 | qālū | V+PRON | q-w-l | qāla | berkonten (T) | lema 2 dari 2 (lihat §4.2) |
| 3:147:7 | rabbanā | N+PRON | r-b-b | rabb | berkonten (T) | lema 2 dari 2 (lihat §4.2) |
| 3:147:8 | igh'fir | V | gh-f-r | ghafara | berkonten (T) | |
| 3:147:9 | lanā | P+PRON | — | — | fungsi | |
| 3:147:10 | dhunūbanā | N+PRON | dh-n-b | dhanb | berkonten (T) | |
| 3:147:11 | wa-is'rāfanā | CONJ+N+PRON | s-r-f | isrāf | berkonten (T) | **akar BARU** |
| 3:147:12 | fī | P | — | — | fungsi | |
| 3:147:13 | amrinā | N+PRON | ʾ-m-r | amr | berkonten (T) | |
| 3:147:14 | wathabbit | CONJ+V | th-b-t | thabbata | berkonten (T) | |
| 3:147:15 | aqdāmanā | N+PRON | q-d-m | qadam | berkonten (T) | |
| 3:147:16 | wa-unṣur'nā | CONJ+V+PRON | n-ṣ-r | naṣara | berkonten (T) | lema 1 dari 2 (lihat §4.2) |
| 3:147:17 | ʿalā | P | — | — | fungsi | |
| 3:147:18 | l-qawmi | N | q-w-m | qawm | berkonten (T) | |
| 3:147:19 | l-kāfirīna | ADJ | k-f-r | kāfir | berkonten (T) | lema 1 dari 2 (lihat §4.2) |
| 3:148:1 | faātāhumu | REM+V+PRON | ʾ-t-y | ātā | berkonten (T) | |
| 3:148:2 | l-lahu | PN | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:148:3 | thawāba | N | th-w-b | thawāb | berkonten (T) | |
| 3:148:4 | l-dun'yā | N | d-n-w | dunyā | berkonten (T) | |
| 3:148:5 | waḥus'na | CONJ+N | ḥ-s-n | ḥusn | berkonten (T) | lema 1 dari 2 (lihat §4.2) |
| 3:148:6 | thawābi | N | th-w-b | thawāb | berkonten (T) | |
| 3:148:7 | l-ākhirati | N | ʾ-kh-r | ākhir | berkonten (T) | |
| 3:148:8 | wal-lahu | REM+PN | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:148:9 | yuḥibbu | V | ḥ-b-b | aḥabba | berkonten (T) | |
| 3:148:10 | l-muḥ'sinīna | N | ḥ-s-n | muḥsin | berkonten (T) | lema 2 dari 2 (lihat §4.2) |
| 3:149:1 | yāayyuhā | VOC+N | — | — | fungsi | *yā* + *ayyuhā* satu token QAC |
| 3:149:2 | alladhīna | REL | — | — | fungsi | |
| 3:149:3 | āmanū | V+PRON | ʾ-m-n | āmana | berkonten (T) | |
| 3:149:4 | in | COND | — | — | fungsi | |
| 3:149:5 | tuṭīʿū | V+PRON | ṭ-w-ʿ | aṭāʿa | berkonten (T) | |
| 3:149:6 | alladhīna | REL | — | — | fungsi | |
| 3:149:7 | kafarū | V+PRON | k-f-r | kafara | berkonten (T) | lema 2 dari 2 (lihat §4.2) |
| 3:149:8 | yaruddūkum | V+PRON+PRON | r-d-d | radda | berkonten (T) | |
| 3:149:9 | ʿalā | P | — | — | fungsi | |
| 3:149:10 | aʿqābikum | N+PRON | ʿ-q-b | ʿaqib | berkonten (T) | |
| 3:149:11 | fatanqalibū | CONJ+V+PRON | q-l-b | inqalaba | berkonten (T) | |
| 3:149:12 | khāsirīna | N | kh-s-r | khāsir | berkonten (T) | |
| 3:150:1 | bali | RET | — | — | fungsi | |
| 3:150:2 | l-lahu | PN | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:150:3 | mawlākum | N+PRON | w-l-y | mawlā | berkonten (T) | |
| 3:150:4 | wahuwa | REM+PRON | — | — | fungsi | |
| 3:150:5 | khayru | N | kh-y-r | khayr | berkonten (T) | |
| 3:150:6 | l-nāṣirīna | N | n-ṣ-r | nāṣir | berkonten (T) | lema 2 dari 2 (lihat §4.2) |

Transliterasi per lokus menurut QAC; transliterasi lengkap ada di `parse-qac-3-146-150.txt` dan `morph-rows-3-146-150.json`.

### §4.2 — Komposisi dan status

- **Total: 68 lokus = 47 berkonten + 21 fungsi + 0 nama diri.** Berkonten: 42 TERVALIDASI + 5 DRAF (ʾ-l-h ×5: 3:146:14, 3:146:19, 3:148:2, 3:148:8, 3:150:2). Per ayat: 3:146 — 13 berkonten (11 T + 2 D) + 8 fungsi; 3:147 — 13 berkonten (13 T) + 6 fungsi; 3:148 — 10 berkonten (8 T + 2 D) + 0 fungsi; 3:149 — 7 berkonten (7 T) + 5 fungsi; 3:150 — 4 berkonten (3 T + 1 D) + 2 fungsi.
- **36 akar berkonten berbeda, 41 lema** — 5 akar berlema 2 pada rentang ini (q-w-l: *qawl* 3:147:3, *qāla* 3:147:6; r-b-b: *ribbiyy* 3:146:6, *rabb* 3:147:7; ḥ-s-n: *ḥusn* 3:148:5, *muḥsin* 3:148:10; n-ṣ-r: *unṣur*/*naṣara* 3:147:16, *nāṣir* 3:150:6; k-f-r: *kāfir* 3:147:19, *kafara* 3:149:7). Urutan kemunculan pertama: n-b-ʾ *nabiyy*, q-t-l *qātala*, r-b-b *ribbiyy* (BARU lema, akar lama), k-th-r *kathīr*, w-h-n *wahana*, ṣ-w-b *aṣāba*, s-b-l *sabīl*, ʾ-l-h *Allāh* (D), ḍ-ʿ-f *ḍaʿufa*, k-y-n *istakāna* (BARU), ḥ-b-b *aḥabba*, ṣ-b-r *ṣābir*, k-w-n *kāna*, q-w-l *qawl*, gh-f-r *ghafara*, dh-n-b *dhanb*, s-r-f *isrāf* (BARU), ʾ-m-r *amr*, th-b-t *thabbata*, q-d-m *qadam*, n-ṣ-r *naṣara*, q-w-m *qawm*, k-f-r *kāfir*, ʾ-t-y *ātā*, th-w-b *thawāb*, d-n-w *dunyā*, ḥ-s-n *ḥusn*, ʾ-kh-r *ākhir*, ʾ-m-n *āmana*, ṭ-w-ʿ *aṭāʿa*, r-d-d *radda*, ʿ-q-b *ʿaqib*, q-l-b *inqalaba*, kh-s-r *khāsir*, w-l-y *mawlā*, kh-y-r *khayr*.
- **Nama diri: 0** pada rentang ini.
- **Akar DRAF (5 lokus, 1 akar): ʾ-l-h ×5** — 3:146:14, 3:146:19, 3:148:2, 3:148:8, 3:150:2 (A1, TAHAN DRAF).

### §4.3 — Akar baru

**DUA akar baru pada rentang ini** (pola eksak `| akar |` atas 620 berkas `.md` di `hidden_files` = 0 hit; verifikasi jalur 2/3 — pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat §4.7):

| Akar | Lema | Lokus pertama | Jumlah kejadian di Tanzil | Bukti (QAC + Tanzil-wide) |
|---|---|---|---|---|
| k-y-n | istakāna | 3:146:18 | 1 tulen | QAC-verif FP 2:184:19 = s-k-n, 12:54:13 = m-k-n, 12:28:10 = k-y-d, 7:195:24 = k-y-d, 2:248:11 = s-k-n; sisa 283 kandidat kelas yang sama (kāfirīn k-f-r, mushrikīn sh-r-k, miskīn s-k-n, makīn m-k-n, kayd k-y-d, sakīnah s-k-n, ka-ayyin tanpa akar) — lihat §4.7 |
| s-r-f | isrāf | 3:147:11 | 23 tulen | QAC-verif 4:6:16, 20:127:4, 39:53:4 tulen; FP 7:146:1 = ṣ-r-f — lihat §4.7 |

**Total akar lab NAIK 538 → 540 (530 TERVALIDASI, 10 DRAF).** Daftar 10 DRAF lab TIDAK berubah. Akar-akar baru diusulkan TERVALIDASI (§9 butir 1) — klasifikasi QAC di lokus pertama terverifikasi, dan klasifikasi Tanzil-wide kata-per-kata memakai morfologi QAC (lihat §4.7).

### §4.4 — Akar yang sudah ada

34 dari 36 akar rentang ini sudah ada di lab (pola eksak `| akar |` atas 620 berkas `.md` = ≥1 hit, tidak dihitung ulang): n-b-ʾ (71), q-t-l (94), r-b-b (218), k-th-r (29), w-h-n (3), ṣ-w-b (22), s-b-l (58), ʾ-l-h (684), ḍ-ʿ-f (22), ḥ-b-b (66), ṣ-b-r (33), k-w-n (307), q-w-l (449), gh-f-r (72), dh-n-b (12), ʾ-m-r (66), th-b-t (8), q-d-m (16), n-ṣ-r (70), q-w-m (146), k-f-r (211), ʾ-t-y (197), th-w-b (11), d-n-w (64), ḥ-s-n (59), ʾ-kh-r (104), ʾ-m-n (290), ṭ-w-ʿ (39), r-d-d (21), ʿ-q-b (20), q-l-b (60), kh-s-r (11), w-l-y (116), kh-y-r (100) — seluruhnya TERVALIDASI (kecuali ʾ-l-h — DRAF warisan). Hit terkecil yang HIT: w-h-n 3 — pencatatan akar lab yang sah dari dossier 3:136–140 (w-h-n TERVALIDASI, DIKUNCI koordinator 2026-12-01, lokus pertama 3:139:2; verifikasi Tanzil-wide-nya bahkan sudah mencakup 3:146:9 *wahanū*), bukan akar baru; th-b-t 8, th-w-b 11, kh-s-r 11, dh-n-b 12.

### §4.5 — Saksi ẓarf: TIDAK ADA saksi baru — *maʿahu* bukan saksi; tidak ada lokus *idh*/*wa-idh*

| Lokus | Bentuk | Label QAC | Akar | Perlakuan |
|---|---|---|---|---|
| 3:146:1 | *waka-ayyin* | REM + N | — (tanpa akar) | fungsi (kinayah "betapa banyak"), bukan saksi |
| 3:146:5 | *maʿahu* | LOC + PRON | — (tanpa akar) | **fungsi, BUKAN saksi** — lihat bawah |

**Alasan:** *maʿahu* 3:146:5 dilabel QAC LOC (accusative location adverb, ẓarf makān) tetapi halaman morfologinya **tidak menyatakan akar** ("A location adverb and possessive pronoun"). Preseden lab yang konsisten dan berulang: *maʿahum* 2:89:9 (LOC, tanpa akar → fungsi), *maʿahum* 2:91:20 (P, tanpa akar → fungsi), *maʿahum* 2:101:9 (LOC, tanpa akar → fungsi) — ketiganya dihitung fungsi, bukan saksi, dengan alasan yang sama: label LOC saja tidak menentukan; bukti akar per lokus yang menentukan (kontras: *warāʾa* 2:91:15 LOC berakar w-r-y → berkonten; *bayna*/*khalfa* LOC berakar → berkonten). **Tidak ada lokus *idh*/*wa-idh* pada rentang ini** — aturan maju D-1509/B5 (opsi b — lokus *idh* murni berikutnya melekat pada saksi 74; *wa-idh* tetap tanpa nomor) **tidak terpicu**. **Saksi bebas berikutnya tetap 99.** *waka-ayyin* 3:146:1 adalah kata benda kinayah (tanpa akar menurut QAC) — fungsi, bukan lokus ẓarf.

### §4.6 — Catatan akar dan nama diri

- **ʾ-l-h — lima lokus DRAF** (3:146:14, 3:146:19, 3:148:2, 3:148:8, 3:150:2) — TAHAN DRAF sesuai A1 (D-4322).
- **q-w-l — dua lema** (D-4330): *qawl* (nomina verbal, 3:147:3) dan *qāla* (verba, 3:147:6) — satu akar, dua lema.
- **r-b-b — dua lema** (D-4331): *ribbiyy* (jamak *ribbiyyūn*, 3:146:6) dan *rabb* (3:147:7) — satu akar, dua lema.
- **ḥ-s-n — dua lema** (D-4332): *ḥusn* (nomina, 3:148:5) dan *muḥsin* (partisip aktif bentuk IV, 3:148:10) — satu akar, dua lema.
- **n-ṣ-r — dua lema** (D-4333): *naṣara* (imperatif *unṣur*, 3:147:16) dan *nāṣir* (partisip aktif, 3:150:6) — satu akar, dua lema.
- **k-f-r — dua lema** (D-4333): *kāfir* (partisip aktif, 3:147:19) dan *kafara* (verba *kafarū*, 3:149:7) — satu akar, dua lema.
- **Ḥ-b-b dan th-w-b — dua lokus, satu lema masing-masing** (D-4334): *aḥabba* (3:146:20, 3:148:9), *thawāb* (3:148:3, 3:148:6); ʾ-l-h *Allāh* lima lokus (DRAF).
- **Bayna.co: tombol mentah = QAC 5/5 sesudah gabung** — senyawa *yā* + *ayyuhā* di 3:149:1 digabung (tombol mentah 13 → 12); **0 mismatch** Bayna vs QAC; **0 Bayna-r pada lokus tanpa-akar QAC**.

### §4.7 — Verifikasi akar baru

Metode: **verifikasi jalur 2/3** (pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat `verifikasi-akar-baru-3-146-150.py` / `.txt`). Peta karakter-karakter akar (setelah normalisasi *alif*/*hamzah*/*tāʾ marbūṭah* dan strip diacritics) digunakan untuk menghitung kandidat; tiap kandidat diklasifikasi **tulen/FP** dari morfologi QAC (bukan dari heuristik huruf). Klasifikasi QAC atas lokus-lokus di luar rentang ini diverifikasi langsung dari halaman `wordmorphology.jsp` (`qac-verif-akar-3-146-150/`):

- **k-y-n** — *istakānū* 3:146:18; **288 kandidat subsekuens**. Tulen terverifikasi QAC = k-y-n: 3:146:18 (rentang ini) saja — **satu-satunya kejadian tulen di seluruh Tanzil**. FP terverifikasi: **2:184:19 *miskīnin* — QAC = s-k-n**; **12:54:13 *makīnun* — QAC = m-k-n**; **12:28:10 *kaydikinna* — QAC = k-y-d**; **7:195:24 *kīdūnī* — QAC = k-y-d**; **2:248:11 *sakīnatin* — QAC = s-k-n**. Sisa 283 kandidat adalah kelas-kelas FP yang sama: *kāfirīn/mushrikīn* (k-f-r / sh-r-k — subsekuens kāf + yāʾ jamak + nūn), *miskīn/sakīnah* (s-k-n), *makīn* (m-k-n), *kayd* (k-y-d), *ka-ayyin* (tanpa akar menurut QAC, 3:146:1 dan 5 kemunculan lain: 12:105:1, 22:45:1, 22:48:1, 29:60:1, 47:13:1, 65:8:1).
- **s-r-f** — *isrāfanā* 3:147:11; **24 kandidat subsekuens**. Tulen terverifikasi QAC = s-r-f: 3:147:11 (rentang ini) dan **4:6:16 *isrāfan* (QAC = s-r-f, diverifikasi langsung)**, **20:127:4 *asrafa* (QAC = s-r-f, diverifikasi langsung)**, **39:53:4 *asrafū* (QAC = s-r-f, diverifikasi langsung)** — dan 20 kandidat lain yang sama polanya (*musrifūn/musrifīn/tusrifū/asrafa* — seluruhnya bentuk-bentuk s-r-f). FP terverifikasi: **7:146:1 *sa-aṣrifu* — QAC = ṣ-r-f** (bukan s-r-f; ṣād vs sīn).

**QAC 68/68 halaman morfologi berhasil di-fetch tanpa kekurangan** (lengkap tanpa head/tokenline hilang — D-4329). **Bayna.co: 0 `data-r` mismatch vs QAC**; **0 Bayna-r pada lokus tanpa-akar QAC** (D-4328).

### §4.8 — Terjemahan lema (DIKUNCI koordinator 2026-12-01)

| Akar | Lema | Terjemahan |
|---|---|---|
| k-y-n | istakāna | tunduk / menyerah (dengan merendahkan diri) |
| s-r-f | isrāf | berlebih-lebihan / melampaui batas |

Dasar terjemahan yang DIKUNCI: k-y-n — R33 3:146 "tidak (pula) menyerah (kepada musuh)"; Saheeh "nor did they weaken or submit"; Hamka "tidaklah mereka pernah mundur"; Mishbah "tidak pula mereka menyerah kepada musuh". s-r-f — R33 3:147 "tindakan-tindakan kami yang berlebihan"; Saheeh "the excess [committed] in our affairs"; Jalalayn "keterlaluan kami ... tindakan kami yang melampaui batas"; Hamka (3:147) "pelanggaran-pelanggaran".

## §5 — Tafsir

### §5.1 — Hamka (Tafsir Al-Azhar), 5/5

#### §5.1.1 — Batas segmen dan ukuran

| Ayat | Offset norm (hamka02.txt) | Panjang segmen | Ekor kutipan | Komentar proper (formula) | Halaman (inferensi DRAF) |
|---|---|---|---|---|---|
| 3:146 | 653187–656346 | 3.158 kar | 206 kar | 2.933 kar | 945–946 |
| 3:147 | 656346–657901 | 1.554 kar | 88 kar | 1.466 kar | 946–947 |
| 3:148 | 657901–665571 | 7.669 kar | 182 kar | 5.466 kar | 947–950 |
| 3:149 | 665571–666705 | 1.133 kar | 71 kar | 1.062 kar | 950–951 |
| 3:150 | 666705–668547 | 1.841 kar | 173 kar | 1.634 kar | 951– |
| **Total** | | **15.355 kar** | **720 kar** | **12.561 kar** | |

Header halaman dalam segmen: 121 kar (5 penanda halaman: "946 Tafsir Al-Azhar" 19 kar, "Surat Ali Imran (Ayat 148) 947" 30 kar, "948 Tafsir Al-Azhar" 19 kar, "950 Tafsir Al-Azhar" 19 kar, "Surat Ali Imran (Ayat 151-152) 951" 34 kar). Arab chars = 0 di kelima segmen (diperiksa programatis). Penanda batas segmen: `(pangkal ayat 146)` di 653187, `(ayat 147)` di 656346, `(pangkal ayat 148)` di 657901, `(ayat 149)` di 665571, `(ayat 150)` di 666705; `(pangkal ayat 151)` di 668547 adalah batas akhir segmen 150 (awal segmen 151, di luar rentang ini). **Tidak ada penanda `(ayat 146)`, `(pangkal ayat 147)`, `(ayat 148)`, `(pangkal ayat 149)`, `(pangkal ayat 150)`, `(ayat 151)` di wilayah ini.** **`(pangkal ayat 146)` = 2 di SELURUH `hamka02.txt`** — di norm 653187 (penanda segmen Ali 'Imran) dan di norm 2072300, kutipan silang QS 4:146 di pembahasan lain (""Kecuali orang-orang yang telah taubat." (pangkal ayat 146)") — **bukan penanda segmen Ali 'Imran** (D-4345). **Penanda halaman 901 = 0 di SELURUH berkas** (D-3902/D-3903 tetap TERBUKA). Halaman pada rentang ini 945–951 (penanda 945 di norm 652956 di dalam segmen 145; penanda 951 di norm 667421 di dalam segmen 150). Inferensi halaman per ayat di atas adalah DRAF (dari posisi penanda halaman dalam teks): segmen 146 dimulai di halaman 945 (marker 946 muncul 2.608 kar sesudah awal segmen) dan mencapai 946; segmen 147 dimulai di 946 dan mencapai 947; segmen 148 dimulai di 947 dan mencapai 950; segmen 149 dimulai di 950 dan mencapai 951; segmen 150 dimulai di 951.

**Caveat segmen 148 (D-4342):** angka proper formula 5.466 kar untuk 3:148 **sudah mengurangkan blok kutip tengah + derau OCR sepanjang 1.953 kar** (norm 662700–664653) berisi terjemahan ayat 149–153 yang dicetak bersama (dengan derau OCR berat, diawali "Jikalau kamu ikuti orangorang yang kafir itu, niscaya eh nan aZ zot 22 ulun..." dan diakhiri derau halaman 949 yang tidak terbaca — penanda "949 Tafsir Al-Azhar" TIDAK muncul sebagai teks terbaca, hanya angka "949" telanjang di tengah derau) — bukan komentar atas 148. Tanpa pengurangan itu proper formula 148 adalah 7.419 kar. Ekor kutipan 182 kar (kutipan 3:149) adalah ujung segmen sesudah blok kutip tengah itu.

#### §5.1.2 — Muqaddimah Juz 4

Muqaddimah Juz 4 (10.644 kar) sudah tercatat di dossier 3:91–95 — **dirujuk ulang di sini, jangan hitung ganda**.

#### §5.1.3 — Ringkasan isi (kata-kata sendiri)

**3:146 (2.933 kar proper).** Ayat ini diterangkan sebagai perbandingan bagi umat Muhammad — khusus yang dituju ialah yang turut berperang di perang Uhud, umum buat seluruh yang percaya akan risalah Nabi — bahwasanya sebelum Nabi Muhammad diutus telah ada pula nabi-nabi yang dahulu; di samping orang yang tidak mau percaya, ada orang yang setia kepada Tuhan, menjadi keluarga ketuhanan, berdiri bersanding bahu dengan nabi-nabi mereka: tidaklah mereka merasa lemah lantaran musibah yang menimpa mereka di jalan Allah, tidaklah mereka merasa lesu dan tidaklah mereka pernah mundur, sedang Allah bersama orang-orang yang sabar. Banyak diceritakan dalam al-Quran tentang perjuangan nabi-nabi besar menegakkan agama dalam kalangan kaumnya; di samping kaum yang menentang, ada juga yang setia, sehidup semati dengan rasul, menerima apa yang diajarkan, bersedia ditimpa berbagai malapetaka karena menegakkan keyakinan, tidak pernah mengeluh, tidak pernah patah semangat, tidak pernah lesu dan tidak pernah mundur — sebagai Nabi Shalih yang kurang dari separuh kaum Tsamud yang percaya, sedang yang lain menentang; umat yang percaya itu menurutkan beliau meninggalkan kampung halaman dengan hati tabah dan sepenuh kesabaran sampai berhasil. Meskipun dalam al-Quran pernah diceritakan ada nabi yang tewas dalam pertempuran dengan musuh-musuh Tuhan dan umat yang setia tidak pernah patah hati karena kematian nabinya, namun al-Quran ada menyebutkan beberapa nabi yang mati terbunuh, terutama dalam kalangan Bani Israil. Cerita ini memberi ingat kepada umat Muhammad bahwasanya dahulu dari mereka ada juga umat yang setia, tidak patah hati, tidak lesu dan merasa lemah karena kematian nabi ataupun karena sedikit jumlah mereka. Di ujung ayat diberikan peringatan Tuhan bahwasanya Allah sangat cinta kepada orang-orang yang sabar — orang yang tahan hati menanti, karena kadang-kadang kemenangan rasanya terlalu lama baru datang dan kita sudah bosan menanti; perjuangan yang hebat menuju cita-cita yang tinggi selalu meminta pengurbanan tenaga, raga dan jiwa. Kadang-kadang terdapat hal yang amat menyedihkan hati, sebagaimana kekalahan di Uhud itu; namun dalam perjuangan, kemenangan yang sejati ialah kemenangan terakhir; kekalahan di Uhud adalah hal yang wajar dalam perjuangan jangka lama. Bagi kaum Quraisy kemenangan Uhud adalah permulaan keruntuhan; meskipun mereka mulanya menang, tidak jugalah peristiwa Uhud akan dapat menebus kekalahan mereka di Badar. Sebab itu tiang kemenangan ialah kesabaran, keteguhan hati dan tidak pernah merasa kalah: memukul sekeras-kerasnya ketika jadi palu dan menahan sekuat-kuatnya ketika jadi landasan. Ekor segmen mengutip 3:147 (206 kar).

**3:147 (1.466 kar proper — segmen tersingkat kedua rentang ini).** Pada ayat di atas diberikan kunci kemenangan, yaitu sabar; kemudian datang ayat ini sebagai lanjutan, yaitu ayat tentang orang-orang yang telah menyatakan setia dan bersandar teguh kepada Tuhan di samping nabi mereka yang mereka cintai itu. Mereka tidak patah semangat karena percobaan, tidak jadi lesu dan berdiam diri, melainkan sabar menanti hasil perjuangan; kemudian mereka memohon ampun kalau mereka ada bersalah. Artinya dalam perjuangan itu tidak boleh alpa mengadakan penyelidikan atau koreksi kepada diri sendiri dan seluruh angkatan yang turut berjuang: mana kekurangan dan mana kesalahan wajib diperbaiki — baik dosa masing-masing peribadi, karena dosa bisa merontokkan pertahanan batin, atau dosa karena pelanggaran-pelanggaran atas disiplin dari Tuhan atau dari pimpinan. Dalam pada itu tidak pula berhenti memohon kepada Tuhan agar peperangan ini dimenangkan-Nya. Ayat ini memberikan petunjuk bahwa manusia harus berusaha menyelidiki mana kesalahan dan mana kekurangan; di samping itu bertawakkal kepada Tuhan, sebab sepandai-pandai manusia mengatur, ada lagi kekuasaan tertinggi yang menentukan; sehingga apabila segala sesuatu telah dipersiapkan dengan teliti, kalau masih kalah juga, tidaklah menyesal lagi, karena kekuatan manusia terbatas dan rahasia Allah amat dalam, kadang-kadang tidak dapat diajuk. Inilah nasihat kepada pejuang menegakkan agama sepanjang zaman, yang turunnya disebabkan oleh kekecewaan pertama dalam perang Uhud. Ekor segmen mengutip 3:148 (88 kar).

**3:148 (5.466 kar proper — segmen terpanjang rentang ini).** Ayat ini menjelaskan bahwa akhirnya permohonan mereka dikabulkan Tuhan, lalu setelah mereka isi syarat-syarat tadi: (1) tidak mengeluh karena percobaan, (2) tidak lesu, patah semangat, (3) tidak mundur barang setapak, (4) sabar menanti hasil walaupun rasanya lama, (5) senantiasa mengadakan koreksi dan penyelidikan atas dosa terhadap Tuhan atau pelanggaran-pelanggaran atas disiplin, lalu memperbaikinya, (6) selalu memohon pertolongan kepada Tuhan. Dengan memenuhi keenam syarat ini ganjaran Tuhan pun datang; permohonan mereka tidak disia-siakan; mereka diberi kebahagiaan dunia, yaitu kemerdekaan sesudah perbudakan, cahaya jiwa sesudah kegelapan fikiran, dan dapat mengatur nasib sendiri dalam menegakkan agama; kelak akan dapat pula kebahagiaan akhirat, karena di dunia telah menegakkan keadilan dan kebenaran. Di sini sebagai kunci ayat diterangkan bahwa Allah amat suka, amat kasih kepada orang-orang yang berbuat baik, berbuat kebajikan, atau memperbaiki mana pekerjaan yang belum baik, melebih-sempurnakan mana yang belum sempurna. Jatuh dan gagal yang pertama belumlah kegagalan; kegagalan ialah jika jatuh juga karena sebab yang serupa di tempat yang sama. Kita bertemu dengan tiga ayat berturut-turut menyebut tiga hal yang penting dijadikan pegangan hidup berjuang: (1) bersyukur (Syakirin), (2) bersabar (Sabirin), (3) selalu memperbaiki dan mempertinggi mutu (Muhsinin), sehingga baik dalam iman atau dalam amal, tidak bertambah mundur, tetapi bertambah maju. Dengan ayat ini dapat kita melengkapi maksud ayat 145 di atas tadi, yaitu bahwa di kalangan kamu ada yang menginginkan dunia dan ada yang menginginkan akhirat; tujuan sebenarnya ialah akhirat; kelak kalau cita-cita tercapai karena menginginkan akhirat itu, Tuhan pun tidak akan menyia-nyiakan hamba-Nya yang berjuang; Allah akan memberikan juga kepadanya pahala dunia dan sebaik-baik pahala akhirat. Artinya yang akan mereka terima di akhirat pahala yang didapatnya di dunia sekarang ini — misalnya kita bangsa Indonesia berjuang menegakkan jalan Allah, memberantas kezaliman dan kebatilan penjajah, lalu tercapai kemerdekaan; kemerdekaan tanah air dan bangsa adalah pahala dunia, dan kalau mati, maka kelak di akhirat akan menerima pula pahala yang berganda-ganda yang tidak dapat digambarkan betapa bahagianya, jika dibandingkan dengan kebahagiaan dunia yang terbatas ini. Tampaklah di sini bahwa kekalahan dan kekecewaan di perang Uhud, meskipun membawa hasil yang pahit, tetapi menyebabkan turunnya pimpinan yang demikian lengkap dan penuh kasih dari Tuhan; yang terutama sekali ialah menjelaskan kembali tujuan perjuangan, untuk menghilangkan keraguan pada zaman depan. Tuhan membayangkan umat yang dahulu yang berjuang dengan setia di bawah pimpinan nabi-nabi mereka; mereka berjuang menuju ridha Allah semata-mata; kalau ada yang salah mohonlah ampun, kalau ada pelanggaran segeralah taubat; mana yang kurang, seterusnya diperbaiki; Allah pun tidak melupakan mereka. Apabila ridha Allah yang dituju, sambil lalu dunia akan dapat juga, yaitu kemerdekaan dan kemuliaan; dan di akhirat akan dapat lebih berlipat ganda dari itu. Dengan begitu maka kepahitan pengalaman di Jabal Uhud tidak akan terulang lagi. Yang penting sekali ialah jamaah wajib taat dan patuh kepada satu komando: kalau nabi ditaati sebagai seorang nabi, dia pun wajib ditaati sebagai kepala perang; kalau komando bukan satu, semua ingin menjadi pemimpin, pasti perang akan kalah; terutama dalam susunan ketentaraan, sejak dahulu sampai sekarang, intinya ialah disiplin, menurut dengan membuta, walaupun disuruh mati — memang tentara untuk mati; tentara yang baik dengan komando yang baik; memang suatu perintah diberikan oleh panglimanya dengan penuh bijaksana dan perhitungan, namun melaksanakan perintah itu wajib dengan meniadakan diri; tentara tewas tidak mengapa, malahan itulah yang dihadang sejak semula; tetapi keuntungan bukan untuk perseorangan, melainkan untuk jamaah — kalau secara sekarang ialah untuk negara. Ada lagi beberapa ayat lanjutan tentang pengalaman di Uhud yang pahit ini: sehari saja sesampai di Madinah, kembali dari perang Uhud itu, dalam kepenatan, kepayahan, dukacita karena kematian, Rasulullah mengerahkan segala tentara yang ikut perang Uhud itu segera keluar kota, semua, yaitu pergi mengejar kaum musyrikin itu, supaya jangan mereka pulang ke Makkah membawa kesan bahwa kaum Muslimin telah patah semangat lantaran kekalahan itu; mereka kejar sampai ke suatu tempat yang bernama Hamraul Asad; sampai di sana terjadi ancam-mengancam, main bisik desus dengan spion kedua belah pihak, tetapi akhirnya Quraisylah yang mundur, segera pulang ke Makkah — kalah semangat. Kemudian datang blok kutip tengah terjemahan 149–153 (1.953 kar, dengan derau OCR berat — lihat §5.1.1), lalu komentar berlanjut: masih peringatan tentang Uhud — melihat kaum Muslimin telah hampir terdesak, malahan tersebar pula berita bahwa Rasulullah telah mati terbunuh, memang ada orang yang goncang fikiran, sehingga terangan-angan oleh mereka kalau-kalau dapat mengutus beberapa orang dari antara mereka untuk menemui kembali Abdullah bin Ubay yang telah pulang ke Madinah bersama dengan 300 orang pengikutnya itu, supaya dapat Abdullah bin Ubay itu menjadi perantara meminta damai kepada Abu Sufyan sebagai pemimpin kaum musyrikin; syukurnya bahwa orang-orang yang lemah iman ini tidak seberapa jumlahnya; sayang sekali Saiyidina Usman bin Affan nyaris pula tergoncang oleh perasaan ini; maka datanglah teguran ayat ini. Ekor segmen mengutip 3:149 (182 kar).

**3:149 (1.062 kar proper — segmen tersingkat rentang ini).** Sebagai yang telah dikatakan pada beberapa ayat yang telah lalu, hari bergilir antara manusia: hari ini menggembirakan dan besok mungkin mengecewakan. Tetapi apabila baru dapat sedikit marabahaya telah ada yang ingin berdamai saja, mencari orang perantara pula, sedang perantara itu orang yang mengkhianati — apalah jadinya? Niscaya yang menang akan menekan dan menginjak; niscaya yang kalah akan disuruh memutar tumit, kembali kepada zaman jahiliyah, maka terpalinglah mereka dari tujuan yang telah lama mereka perjuangkan, yaitu menegakkan kalimat Allah dan menempuh jalan Allah di bumi. Yang rugi tentu mereka — rugi dunia dan akhirat. Ayat ini adalah teguran kepada yang lemah atau tergoncang perasaan melihat pihak Islam telah terdesak. Adapun dalam pimpinan tertinggi, Nabi s.a.w. dengan kira-kira 30 orang yang inti, termasuk Abu Bakar, Umar, Ali, Sa'ad bin Ubadah, Abu Ubaidah dan lain-lain sekali-kali tidaklah terbayang keinginan hendak mengaku tunduk; bahkan ada lagi beberapa perempuan yang ikut berperang, telah berjuang dengan bersemangat. Ekor segmen mengutip 3:150 (71 kar).

**3:150 (1.634 kar proper).** Setelah selesai perang, telah bergelimpangan mayat syuhada; Abu Sufyan berdiri di puncak sebuah bukit dan bersorak-sorak memanggil nama-nama pahlawan-pahlawan Islam yang disangkanya telah tewas. Dipanggilnya Abu Bakar, kemudian dipanggilnya Umar; kalau tidak menjawab, tentu pengikutnya bergirang hati, sebab mereka menyangka bahwa yang tidak menyahut itu pun telah mati. Tetapi Umar bin Khathab tidak tahan mendengarkannya, lalu disahutinya: "Kami semuanya masih hidup sihat wal'afiat." Akhirnya Abu Sufyan membanggakan lambang perjuangannya: "Kami mempunyai Uzza dan tak ada Uzza padamu!" Mendengar itu Rasulullah menyuruh Umar menyahut: "Pelindung kami Allah dan tidak ada pelindung bagi kamu!" Abu Sufyan terdiam, sebab Uzza itu hanyalah berhala yang mereka lindungi, sebab itulah mereka banggakan; sedang Allah mereka perangi karena mempertahankan Uzza. Penangkisan Umar atas sorak Abu Sufyan inilah yang dikuatkan oleh ayat ini: "Bahkan Allahlah Pelindung kamu, wahai umat yang beriman." Sebab yang kami perjuangkan dengan menyambung nyawa ini tidak lain daripada kebenaran Allah; bukanlah Abdullah bin Ubay yang mengkhianati kamu dan meninggalkan medan perang sebelum bertempur dan bukan pula Abu Sufyan yang membanggakan diri dalam perjuangan, bahwa dia mempunyai berhala Uzza; bukan itu pelindung kamu dan bukan itu penolong kamu. Apabila Allah telah menjanjikan bahwa Dialah Pelindung dan Dia yang akan memberikan pertolongan kepada hamba-Nya yang benar-benar berjuang atas nama-Nya, pastilah janji-Nya itu akan dipenuhi-Nya. Kalau sekarang kamu dikecewakan, tidak lain hanyalah karena kesalahanmu sendiri. Ekor segmen mengutip 3:151 (173 kar).

### §5.2 — Quraish Shihab (Tafsir Al-Mishbah), 5/5 HADIR (146/147/148 masing-masing blok sendiri; 149–150 blok gabung)

#### §5.2.1 — Batas blok

| Blok | Offset raw (mishbah2.txt) | Norm | Baris | Folio (kalibrasi, DRAF) | Derau kepala | Header halaman | Komentar proper |
|---|---|---|---|---|---|---|---|
| AYAT 146 (sendiri) | 520854–524198 | 3.266 kar | 11488 | ~208,81 | 164 kar | 42 kar ("Surah Al ‘Imran (3) Kelompok VIII ayat 147") | ≈ 3.060 kar |
| AYAT 147 (sendiri) | 524198–526557 | 2.300 kar | 11563 | ~210,20 | 65 kar | 41 kar ("Kelompok VII! ayat 148 Surah Al Imran (3)" — OCR untuk VIII) | ≈ 2.194 kar |
| AYAT 148 (sendiri) | 526557–530405 | 3.749 kar | 11621 | ~211,28 | 93 kar | 87 kar (42 + 45) | ≈ 3.569 kar |
| AYAT 149-150 (gabung, dipakai 3:149 dan 3:150) | 530405–533106 | 2.638 kar | 11713 | ~212,99 | 127 kar | 41 kar ("Surah Al Imran (3) Kelompok VIII ayat 151") | ≈ 2.470 kar (bersama 149+150) |
| **Total** | | **11.953 kar** | | | **449 kar** | **211 kar** | **≈ 11.293 kar** |

**KELOMPOK VIII (dibuka 139) BERLANJUT** melalui seluruh rentang ini — tidak ada kelompok baru yang dibuka di 146–150. **3:146, 3:147, 3:148 masing-masing punya blok sendiri** (penanda AYAT 146 = 1 di raw 520854, AYAT 147 = 1 di raw 524198, AYAT 148 = 1 di raw 526557, AYAT 149-150 = 1 di raw 530405, AYAT 151 = 1 di raw 533106). **Tidak ada penanda AYAT 150 tersendiri di `mishbah2.txt` wilayah Ali 'Imran — 0** (satu-satunya "AYAT 150" di seluruh berkas ada di raw 1373161, di wilayah Surah an-Nisa' — abaikan); **3:149 dan 3:150 memakai blok gabung AYAT 149-150** (tidak seimbang penuh — D-4351). Header "Kelompok VIII ayat 147" tercetak di tengah blok AYAT 146; header "Kelompok VII! ayat 148" tercetak di tengah blok AYAT 147 — tanda seru "!" di situ adalah salah baca OCR untuk "VIII" (D-4353); header "Surah Al ‘Imran (3) Kelompok VIII ayat 148" tercetak di tengah blok AYAT 148 dan header "Kelompok VIII ayat 149-150 Surah Al Imran (3)" tercetak di ekor blok AYAT 148; header "Surah Al Imran (3) Kelompok VIII ayat 151" tercetak di tengah blok AYAT 149-150. Folio kalibrasi (~208,81 / ~210,20 / ~211,28 / ~212,99) adalah inferensi dari kalibrasi lama (lihat dossier 3:116–120) — DRAF.

**Caveat kepala blok (D-4348–D-4351):** keempat blok dibuka derau kepala OCR berat (146: 164 kar; 147: 65 kar; 148: 93 kar; 149-150: 127 kar) sebelum kutipan ayat yang bermakna; derau itu sudah dikurangkan dari proper di atas. Komentar proper AYAT 149-150 (2.470 kar) adalah untuk 149 dan 150 bersama — tidak dapat dipisah per ayat dari berkas ini.

#### §5.2.2 — Ringkasan isi (kata-kata sendiri)

**3:146 (3.060 kar proper — blok sendiri).** Ayat ini masih merupakan lanjutan kecaman, kali ini dengan membandingkan keadaan mereka dengan umat-umat yang lalu. Dan berapa banyak, yakni banyak nabi yang berperang bersama-sama mereka sejumlah besar dari pengikutnya yang bertakwa yang juga luka dan terbunuh sebagaimana yang kamu alami wahai kaum muslimin di Uhud, tetapi kendati demikian mereka — yakni pengikut-pengikut itu, bukan nabi mereka, karena nabi selalu menjadi teladan yang baik — tidak menjadi lemah, yakni fisik mereka karena bencana yang menimpa mereka di jalan Allah, seperti luka atau pembunuhan rekan-rekan seperjuangan mereka, dan tidak lesu, yakni mengendor mental mereka, dan tidak pula mereka menyerah kepada musuh, atau berusaha meminta perlindungan kepada mereka sebagaimana usul sebagian yang lemah imannya setelah malapetaka di Uhud yang mengusulkan agar meminta perlindungan kepada tokoh musyrik ketika itu, Abu Sufyan. Dan Allah menyukai, yakni mendukung dan memberi anugerah kepada orang-orang yang sabar, yakni tabah dalam melaksanakan kewajiban, menderita ujian serta dalam peperangan menghadapi musuh. Redaksi ayat di atas adalah *qātala* yang diterjemahkan di atas dengan berperang; ada juga bacaan *qutila*, yakni dibunuh. Tidak dijelaskan oleh ayat ini, atau ayat lain, berapa banyak nabi yang diutus, dan berapa banyak mereka yang terbunuh; yang jelas ada di antara nabi-nabi yang diutus Allah, yang disampaikan kepada Rasul saw., ada juga yang tidak dikisahkan-Nya sama sekali, sebagaimana firman-Nya dalam QS. an-Nisa' (4):164. Dari sekian riwayat, disebutkan beberapa nama nabi yang terbunuh, antara lain Nabi Armiya', Hazqiyal, Asy'iya', Zakariyya dan Yahya. Kata *ribbiyyūn* adalah bentuk jamak dari kata *ribbī* yang setara dengan kata *rabb*; dengan demikian maknanya adalah yang mengikuti syariat Tuhan; adapun yang dimaksud di sini adalah para pengikut nabi-nabi itu. Firman-Nya "Mereka tidak menjadi lemah, dan tidak lesu dan tidak menyerah" adalah tiga hal yang bertingkat: lemah berkaitan dengan jasmani, dan ini dapat mengantar kepada kelesuan dan mengendornya tekad, selanjutnya yang kedua ini mengantar kepada penyerahan diri. Begitu tulis asy-Sya'rawi, sedang Muhammad Sayyid Thanthawi menjadikan kata *wahn* dalam arti melemahnya tekad dan guncangnya kalbu, sedang yang kedua adalah kelemahan yang dihasilkan oleh *wahn*, dan yang ketiga adalah penyerahan diri kepada musuh, tunduk menerima kehinaan dari mereka. Betapapun, masing-masing dapat dibenarkan karena kata *wahn* dan *ḍuʿf* memiliki makna yang sangat mirip; al-Quran juga menggunakan keduanya sekali untuk kelemahan jasmani, dan kedua kelemahan mental.

**3:147 (2.194 kar proper — blok sendiri).** Kalau pada ayat yang lalu Allah memuji pengikut para nabi bahwa mereka tidak menjadi lemah karena bencana yang menimpa mereka di jalan Allah, dan tidak lesu dan tidak menyerah, dan Allah menyukai orang-orang yang sabar, maka pada ayat ini dijelaskan sikap batin yang dicerminkan oleh ucapan-ucapan mereka. Ini menunjukkan bahwa walau ujian sedemikian berat, tetapi mereka tetap tabah, sehingga mereka tidak goyah pendirian, tidak pula mengucapkan kecuali kalimat-kalimat yang wajar dan permohonan yang sesuai. Bahkan karena kehati-hatian, mereka khawatir jangan sampai apa yang mereka alami itu adalah akibat dosa dan kesalahan; mereka tidak ada ucapan, yakni doa dan permohonan yang mereka panjatkan selain ucapan: "Tuhan kami," demikian mereka menyeru-Nya tanpa menggunakan kata "ya" yang merupakan panggilan untuk yang jauh, guna mengisyaratkan betapa dekatnya mereka kepada Allah. Mereka berdoa: "ampunilah dosa-dosa kami khususnya yang antara lain dapat menyebabkan kami menderita kekalahan atau tidak meraih sukses dan tindakan-tindakan kami yang berlebih-lebihan dalam urusan kami termasuk optimisme yang berlebihan yang menjadikan kami tidak mempersiapkan diri menghadapi lawan." Setelah berdoa menyangkut apa yang dapat mengakibatkan kegagalan, mereka berdoa menyangkut apa yang mengantar kepada keberhasilan, yaitu "tetapkanlah pendirian kami, sehingga kami tidak merasa takut menghadapi tantangan, tidak juga berubah motivasi kami atau berpaling tujuan kami dan menangkanlah kami atas kaum yang kafir." Firman-Nya "Tidak ada ucapan mereka selain ucapan" dan seterusnya adalah untuk mengisyaratkan bahwa itu dan berkisar itulah ucapan mereka: tidak ada gerutu, ucapan penyesalan, juga keraguan yang terlontar dari mereka.

**3:148 (3.569 kar proper — blok sendiri, terpanjang Mishbah rentang ini).** Ayat ini menggambarkan sambutan Allah atas permohonan mereka. Mereka sedemikian tulus berdoa, optimis kepada pertolongan, bersungguh-sungguh berjuang dan taat kepada Allah dan rasul mereka, maka karena itu Allah menganugerahi mereka pahala di dunia, berupa kemenangan, kecukupan, ketenangan batin, nama baik dan lain-lain, dan pahala yang baik di akhirat, yaitu surga, keridhaan Allah dan lain-lain yang tidak dapat dilukiskan dengan kata-kata atau terbetik dalam benak. Dan Allah menyukai, yakni memberi anugerah kepada orang-orang yang berbuat kebaikan. Anda lihat dalam ayat di atas, anugerah di dunia tidak disertai dengan kata *ḥusn*/baik, tetapi untuk akhirat dilukiskannya dengan yang baik di akhirat; ini mengisyaratkan bahwa betapapun baiknya anugerah duniawi, ia tidak akan sebaik anugerah ukhrawi, karena anugerah duniawi boleh jadi disertai sedikit atau banyak, sebelum atau sesudahnya beberapa kekeruhan, berbeda dengan anugerah ukhrawi. Di sisi lain, kalau Anda melihat kembali ayat 145 surah ini, di sana disebutkan bahwa mereka diberi sebagian dari pahala dunia, sedang dalam ayat ini kata "sebagian" tidak disebut; ini menurut al-Biqa'i karena pada ayat 145 harapan mereka tertuju kepada ganjaran duniawi, sedang pada ayat yang ditafsirkan ini, tujuan mereka semata-mata karena Allah swt., sehingga anugerah Allah di sini lebih sempurna dibanding dengan anugerah-Nya di sana. Ayat-ayat yang menguraikan sikap dan ucapan para pengikut nabi terdahulu, berkaitan erat dengan tuntunan kepada pengikut Nabi Muhammad saw. khususnya mereka yang terlibat dalam perang Uhud. Al-Biqa'i dalam tafsirnya mengemukakan bahwa: dinafikannya kelemahan dari umat nabi-nabi yang lalu adalah sindiran kepada peserta perang Uhud yang tadinya mengharapkan pertemuan dengan kematian (peperangan) yang disinggung dalam ayat 143; cinta Allah kepada orang-orang yang bersabar merupakan sindiran kepada mereka yang tak bersabar yang disyaratkan oleh kandungan firman-Nya "Dia mengetahui orang-orang yang bersabar" (ayat 142); pujian atas ucapan dan doa mereka adalah anjuran agar mengucapkan yang serupa seperti kandungan firman-Nya "Memohon ampun atas dosa-dosa mereka" (ayat 135); ketetapan pendirian adalah isyarat dari kandungan "Kamulah orang-orang yang paling tinggi (derajatnya)" (ayat 139); dan ketetapan pendirian menunjukkan bahwa mereka tidak terpengaruh kepada sesuatu selain Allah, serta sindiran kepada mereka yang meninggalkan medan juang/markas yang ditetapkan rasul karena ingin meraih rampasan perang/pahala duniawi, sebagaimana disyaratkan oleh "Barang siapa menghendaki pahala dunia," ayat 145; anugerah pahala duniawi dan ukhrawi berhadapan dengan larangan riba (ayat 130) dan lain-lain seperti perintah bergegas meraih surga dan pengampunan. Selanjutnya, al-Biqa'i menyimpulkan bahwa tujuan dari kandungan ayat di atas, yakni adanya anugerah ganjaran — duniawi dan ukhrawi — adalah untuk menggarisbawahi bahwa hal yang terpenting dan yang harus dimulai pertama kali adalah upaya untuk menghiasi diri dengan kandungan tuntunan ayat-ayat yang lalu — sebelum uraian kisah; dan tentu saja memuji umat-umat terdahulu merupakan dorongan yang lebih besar kepada umat ini agar menjadi lebih hebat dari umat terdahulu, lebih kukuh, lebih tabah, lebih mendambakan apa yang berada di sisi Allah, dan lebih banyak berzikir, karena umat ini adalah umat terbaik di antara umat-umat yang diciptakan Allah.

**3:149–150 (2.470 kar proper — blok gabung, untuk 149 dan 150 bersama).** Dalam ayat yang lalu, setelah Allah memerintahkan untuk taat kepada-Nya agar mereka dapat meraih kemenangan dan anugerah-Nya, maka ayat ini memperingatkan mereka agar jangan mengikuti orang-orang kafir, karena hal tersebut dapat mengakibatkan kegagalan. Wahai orang-orang yang mengaku beriman, jika kamu menaati dan meminta perlindungan kepada orang-orang yang kafir termasuk munafik, baik yang memerangi kamu di Uhud maupun selain mereka, baik saat atau beberapa saat ketika malapetaka Uhud menimpa kamu maupun setelah itu, jangan juga menaati dalam arti tunduk menerima saran dan ucapan mereka yang bertentangan dengan tuntunan Allah dan Rasul saw.; niscaya mereka mengembalikan kamu ke belakang, yakni kepada kekufuran dan kezaliman, lalu jika itu kamu lakukan jadilah kamu orang-orang yang rugi, dalam segala urusan kamu di dunia dan di akhirat. Sekali lagi, jangan ikuti mereka tetapi ikutilah Allah dalam segala perintah dan larangan-Nya; Allah adalah Pelindungmu, dan Dialah sebaik-baik Penolong. Bukti kebenaran ayat ini dalam perang Uhud tersebut adalah ucapan Abu Sufyan, pemimpin kaum musyrikin dalam peperangan itu, yang ketika perang telah usai, dia berteriak: "Hubal, jayalah berhala Hubal"; mendengar itu Nabi saw. mengajarkan sahabat-sahabat beliau mengumandangkan "Allahu akbar wa ajall" (Allah Maha Besar dan Maha Agung); Abu Sufyan kemudian meneriakkan "kami memiliki berhala Uzza, dan kalian tidak memiliki Uzza", lalu Nabi saw. mengajarkan jawaban: "Allahu mawlana wa la mawla lakum" (Allah Pelindung kami, dan kalian tidak memiliki Pelindung). Firman-Nya "Dialah sebaik-baik Penolong" menunjukkan bahwa boleh jadi ada penolong selain-Nya, tetapi siapa pun mereka, tidak memiliki kemampuan dari dirinya sendiri; kemampuan memberi bantuan justru datang dari Allah swt. Bahkan kalau penolong itu adalah orang-orang kafir, maka pertolongannya bersifat semu, bahkan apa yang diduga pertolongan, justru akan mengakibatkan kerugian dan kekecewaan di masa datang. Kata *mawlā* terambil dari akar kata *waliya* yang berarti dekat; kedekatan tersebut menghasilkan perlindungan, pertolongan, cinta kasih dan sebagainya.

#### §5.2.3 — pdftotext bukan saksi pengganti

Hitungan penanda AYAT di `mishbah2_pdftotext.txt` wilayah Ali 'Imran (`pd[:716816]`): **AYAT 146 = 1, AYAT 147 = 0, AYAT 148 = 0, AYAT 149 = 1, AYAT 150 = 0, AYAT 151 = 0**. Isi AYAT 146/147/148/149-150 **ada** di `mishbah2.txt` — pdftotext **BUKAN** saksi pengganti (D-4352). Hit-hit pdftotext sesudah pos. 1450901 dan wilayah `mishbah2.txt` ~1,28M adalah Surah an-Nisa' — abaikan.

### §5.3 — Kemenag tahlili (surahquran vs equran), 5/5

| Ayat | surahquran (kar) | equran (kar) | Arab sq / eq | Selisih |
|---|---|---|---|---|
| 3:146 | 381 | 381 | 0 / 0 | norm-sama |
| 3:147 | 293 | 293 | 0 / 0 | norm-tidak-sama (hanya diakritik transliterasi) |
| 3:148 | 280 | 280 | 0 / 0 | norm-sama |
| 3:149 | 736 | 735 | 0 / 0 | norm-tidak-sama (hanya gaya tanda kutip) |
| 3:150 | 360 | 357 | 0 / 0 | norm-tidak-sama (hanya diakritik transliterasi + spasi) |
| **Total** | **2.050** | **2.046** | **0 / 0** | **selisih netto 4 kar** |

**Pola equran menghilangkan matn Arab TIDAK MUNCUL rentang ini** (D-4359) — berbeda dengan rentang 3:141–145 (pola Arab MUNCUL di 3:145: eq 0 vs sq 198 kar Arab). Rincian: 3:146 — norm-sama; 3:147 — selisih hanya diakritik transliterasi (sq "fīsabīlillāh" vs eq "fisabilillah"); 3:148 — norm-sama; 3:149 — selisih hanya gaya tanda kutip (eq `"... "` vs sq `"... "`, spasi di dalam tanda kutip); 3:150 — selisih hanya diakritik transliterasi (sq "Abū Sufyān" / "‘Abdullāh" vs eq "Abu Sufyan" / "'Abdullah") dan spasi (sq "( pada waktu itu ) ," vs eq "(pada waktu itu),"). Kedua sumber memuat **0 kar Arab** di kelima ayat.

#### Ringkasan isi tahlili (kata-kata sendiri)

**3:146 (381 kar).** Allah kembali memberikan koreksi kepada sebagian pengikut Nabi Muhammad saw yang lemah dan tidak setia dalam Perang Uhud dengan mengemukakan keadaan umat nabi-nabi sebelumnya bahwa dalam jihad fisabilillah, semangat dan iman mereka tetap kuat, tidak lemah, tidak lesu dan tidak menyerah di kala menderita bencana. Orang-orang semacam itulah yang dicintai Allah karena kesabarannya.

**3:147 (293 kar).** Mereka di samping kesabaran dan ketabahan berjihad fisabilillah bersama Nabi, tidak lupa mengadakan hubungan langsung dengan Allah swt dengan berdoa agar dosanya dan tindakan yang berlebih-lebihan diampuni oleh Tuhan, pendiriannya ditetapkan agar mereka dimenangkan terhadap orang-orang kafir.

**3:148 (280 kar).** Oleh karena kesungguhan, keikhlasan, keteguhan iman dan kesabaran para pengikut nabi-nabi yang terdahulu dalam menghadapi segala macam penderitaan dalam memperjuangkan kebenaran di jalan Allah, maka Allah memberikan kepada mereka balasan dunia dan pahala yang setimpal di akhirat.

**3:149 (736 kar — terpanjang tahlili rentang ini).** Menurut Ali bin Abi Talib, ayat ini diturunkan sehubungan dengan peristiwa orang-orang mukmin ketika mendapat pukulan berat dalam Perang Uhud sehingga orang-orang munafik berkata kepada mereka, "Kembalilah kamu kepada saudara-saudara kamu dan masuklah agama mereka." Dengan demikian yang dimaksud dengan orang-orang kafir dalam ayat ini ialah orang-orang munafik. Ayat ini memperingatkan setiap orang beriman kepada Allah baik yang telah mengalami penderitaan dalam Perang Uhud maupun lainnya di setiap masa dan tempat, tetap selalu waspada agar tidak terperosok kepada sikap lemah, menyerah dan mengikuti bujukan berbisa dari orang-orang kafir, munafik Yahudi, karena akibatnya akan menimbulkan bahaya dan kerugian yang sangat besar. **(Klaim asbab formal baru — lihat §5.8.)**

**3:150 (360 kar).** Kaum Muslimin agar taat kepada Allah karena Dialah Pelindung mereka yang terbaik. Janganlah mereka mengikuti orang-orang kafir seperti Abu Sufyan dan kawan-kawannya (pada waktu itu), atau orang-orang munafik seperti 'Abdullah bin Ubai atau orang-orang kafir dan munafik lainnya yang akan menyesatkan dan menjerumuskan mereka ke jurang yang sangat berbahaya.

### §5.4 — Kemenag ringkas (qurano) vs Wajiz (surahquran), 5/5

| Ayat | qurano (kar) | Wajiz (kar) | Verbatim? | Selisih |
|---|---|---|---|---|
| 3:146 | 658 | 656 | YA | 2 kar: spasi sebelum koma di qurano ("mencintai ,") |
| 3:147 | 588 | 586 | YA | 2 kar: "kam i" (qurano, spasi di dalam kata) + spasi sebelum koma ("tolonglah ,") + gaya tanda kutip |
| 3:148 | 293 | 291 | YA | 2 kar: "d an" ×2 di qurano (spasi di dalam kata) + spasi sebelum koma ("akhirat ,") |
| 3:149 | 517 | 516 | YA | 1 kar: spasi sebelum koma di qurano ("ke belakang ,") |
| 3:150 | 139 | 139 | YA | identik (norm-sama) |
| **Total** | **2.195** | **2.188** | **5/5** | hanya artefak |

**F-334: TEMUAN BARU — 1 8-gram bersama** (D-4363; **DIADJUDIKASI koordinator 2026-12-01: BUKAN sinyal peminjaman — pengecualian kutipan terjemahan; status F-334 TIDAK BERUBAH**, lihat §9.1 butir 3). Rincian (Wajiz vs blok Mishbah masing-masing ayat):

- **3:147 — 1 8-gram** (Wajiz 586 kar vs blok Mishbah AYAT 147 2.300 kar): "kami, ampunilah dosa-dosa kami dan tindakan-tindakan kami yang" — Wajiz posisi kata 27–34, Mishbah posisi kata 14–21. Rangkaian ini adalah **frasa terjemahan Kemenag atas 3:147 itu sendiri** (bandingkan R33 3:147: "Ya Tuhan kami, ampunilah dosa-dosa kami dan tindakan-tindakan kami yang berlebihan (dalam) urusan kami..."), yang dikutip kedua tafsir sebagai render doa dalam ayat — bukan uraian komentar yang disalin kata-per-kata. Sesudah kata "yang" keduanya berpisah (Wajiz: "berlebihan dan melampaui batas hukum yang ditetapkan Allah dalam urusan kami"; Mishbah: "berlebih-lebihan dalam urusan kami termasuk optimisme yang berlebihan...").
- **3:146 — 0 8-gram bersama. 3:148 — 0 8-gram bersama. 3:149 — 0 8-gram bersama. 3:150 — 0 8-gram bersama.**

**Ringkas = Wajiz verbatim 5/5** (hanya artefak spasi/kutip — D-4364). Hitungan mentah 1 8-gram pada 3:147 tetap tercatat di atas sebagai catatan metode; **F-334 sebagai temuan lab ("ringkas = Wajiz verbatim") tetap berdiri**, dengan catatan adjudikasi ini sebagai **pengecualian kutipan terjemahan** (D-4363, D-4374) — sejalan dengan preseden adjudikasi 3:41–45 (render ayat bukan peminjaman), D-3781 (3:108, parafrase konvergen), D-4214 (3:140, kutipan terjemahan Kemenag), dan D-4290 (3:141/3:144/3:145, kutipan terjemahan Kemenag).

### §5.5 — Jalalayn dan Mokhtasar, 5/5

| Ayat | Jalalayn (kar) | Mokhtasar (kar) |
|---|---|---|
| 3:146 | 804 | 417 |
| 3:147 | 534 | 341 |
| 3:148 | 260 | 323 |
| 3:149 | 256 | 351 |
| 3:150 | 148 | 331 |
| **Total** | **2.002** | **1.763** |

#### Ringkasan isi (kata-kata sendiri)

**Jalalayn 3:146 (804 kar — terpanjang Jalalayn rentang ini).** "Dan berapa banyaknya" — *ka-ayyin* sama artinya dengan *kam* — "nabi-nabi yang berperang"; menurut satu qiraat *qutila* yang berarti "yang dibunuh", pelakunya ialah dhamir yang kembali kepada nabi; "bersama mereka" menjadi khabar sedangkan mubtadanya ialah "pengikut-pengikutnya yang amat banyak", yakni yang bertakwa; "maka mereka tidak menjadi lemah" atau merasa takut "karena hal-hal yang menimpa mereka di jalan Allah" seperti mendapat luka dan terbunuhnya nabi-nabi dan para sahabat mereka; "dan tidak menjadi lelah" menghadapi perjuangan; "dan tidak pula menyerah" atau tunduk kepada musuh-musuh sebagaimana kamu lakukan ketika disiarkan orang berita bahwa Nabimu telah gugur; "Allah menyukai orang-orang yang sabar" dalam menerima bala hingga Allah berkenan memberikan imbalan kepadanya.

**Jalalayn 3:147 (534 kar).** "Tak ada ucapan mereka" — yakni ketika nabi mereka dibunuh yang mereka terima dengan penuh kesabaran dan ketabahan itu — "melainkan dengan berdoa, 'Wahai Tuhan kami! Ampunilah dosa kami dan keterlaluan kami'" artinya tindakan kami yang melanggar batas "dalam urusan kami" sebagai pengakuan bahwa musibah yang menimpa mereka itu ialah karena jeleknya perbuatan mereka yang berarti menghancurkan diri mereka sendiri; "dan tetapkanlah hati kami" dengan kekuatan menghadapi perjuangan "serta tolonglah kami terhadap kaum yang kafir."

**Jalalayn 3:148 (260 kar).** "Maka Allah pun memberi mereka pahala di dunia" berupa kemenangan dan harta rampasan; "dan pahala yang baik di akhirat" maksudnya surga; pahala yang baik ialah anugerah yang melebihi dari selayaknya; "dan Allah menyukai orang-orang yang berbuat kebaikan".

**Jalalayn 3:149 (256 kar).** "Hai orang-orang yang beriman, jika kamu menaati orang-orang yang kafir" mengenai apa yang mereka perintahkan kepada kamu "tentulah mereka akan mengembalikan kamu ke belakang" maksudnya kepada kekafiran "hingga jadilah kamu orang-orang yang merugi".

**Jalalayn 3:150 (148 kar — tersingkat Jalalayn rentang ini).** "Tetapi Allahlah yang menjadi pelindungmu", pembelamu, "dan Dialah sebaik-baik pembela", maka patuhlah kamu kepada-Nya dan bukan kepada selain-Nya.

**Mokhtasar 3:146 (417 kar).** Betapa banyak nabi yang berperang bersama para pengikutnya dalam jumlah banyak, dan mereka tidak takut untuk pergi berjihad tatkala mereka terbunuh atau mengalami luka-luka di jalan Allah. Mereka juga tidak menjadi lemah semangat untuk berperang melawan musuh dan tidak tunduk kepadanya. Mereka tetap sabar dan tegar. Dan Allah menyukai orang-orang yang sabar terhadap berbagai kesulitan dan penderitaan di jalan-Nya.

**Mokhtasar 3:147 (341 kar).** Tidak ada yang diucapkan oleh orang-orang yang sabar itu tatkala mereka ditimpa ujian kecuali doa mereka, "Ya Rabb kami, ampunilah dosa-dosa kami dan kelancangan kami dalam melanggar batas-batas urusan kami. Teguhkanlah hati kami ketika kami berjumpa dengan musuh kami. Dan tolonglah kami untuk mengalahkan orang-orang yang kafir kepada-Mu."

**Mokhtasar 3:148 (323 kar).** Maka Allah memberi mereka ganjaran dunia dengan memberikan kemenangan dan kejayaan. Dan juga memberi mereka ganjaran yang baik di akhirat dengan meridai mereka dan melimpahkan kenikmatan yang tiada tara di dalam surga yang penuh kenikmatan. Dan Allah menyukai orang-orang yang berbuat baik dalam ibadah dan muamalah mereka.

**Mokhtasar 3:149 (351 kar).** Wahai orang-orang yang beriman kepada Allah dan mengikuti Rasul-Nya, jika kalian patuh kepada orang-orang kafir dari kalangan Yahudi, Nasrani dan musyrik dalam mengikuti jalan yang sesat, niscaya mereka akan membuat kalian kembali kepada kekafiran setelah kalian beriman. Maka kalian akan kembali dengan membawa kerugian besar di dunia dan di akhirat.

**Mokhtasar 3:150 (331 kar).** Orang-orang kafir itu tetap tidak akan menolong meskipun kalian patuh kepada mereka. Tetapi Allah lah yang akan menolong kalian untuk mengalahkan musuh-musuh kalian. Maka patuhlah kalian kepada-Nya, karena Dia adalah sebaik-baik penolong, sehingga kalian tidak membutuhkan pertolongan siapa pun setelah mendapatkan pertolongan-Nya.

**Wajiz — catatan tambahan (D-4362).** Wajiz 3:146: ayat ini masih berisi kritikan terhadap pasukan Islam yang tidak taat kepada perintah Rasulullah dalam Perang Uhud dengan memaparkan keadaan nabi dan umat terdahulu; betapa banyak nabi yang berperang didampingi sejumlah besar dari pengikutnya yang bertakwa juga terluka dan terbunuh, tetapi mereka tidak menjadi lemah kondisi fisiknya karena bencana kekalahan yang menimpanya di jalan Allah, tidak patah semangat dan tidak pula menyerah kepada musuh dengan meminta perlindungan kepada mereka; dan Allah mencintai, serta memberi anugerah kepada orang-orang yang sabar dalam menjalankan kewajiban dan menghadapi musuh. Wajiz 3:147: setelah pada ayat sebelumnya Allah menjelaskan kondisi fisik dan semangat pantang menyerah pengikut nabi terdahulu, lalu dalam ayat ini Dia menjelaskan situasi batin mereka yang tercermin pada ungkapan mereka; dan tidak lain ucapan mereka hanyalah doa, "Ya Tuhan kami, ampunilah dosa-dosa kami dan tindakan-tindakan kami yang berlebihan dan melampaui batas hukum yang ditetapkan Allah dalam urusan kami berkaitan dengan persiapan perang, dan tetapkanlah pendirian kami supaya tidak berubah niat dan tujuan kami, dan tolonglah, anugerahkan kemenangan kepada kami atas orang-orang kafir." Wajiz 3:148: maka Allah mengabulkan doa mereka dan memberi mereka pahala di dunia berupa kemenangan, memperoleh harta rampasan perang, nama baik dan kehormatan, dan pahala yang baik di akhirat, yaitu surga dan keridaan Allah; dan Allah mencintai, memberi anugerah kepada orang-orang yang berbuat kebaikan. Wajiz 3:149: setelah dijelaskan bahwa orang yang berbuat kebaikan akan mendapatkan anugerah di dunia maupun akhirat, ayat ini mengingatkan bahwa mengikuti orang-orang kafir akan mengakibatkan kerugian bahkan kegagalan; wahai orang-orang yang beriman, jika kamu menaati dan tunduk pada saran orang-orang yang kafir yang bertentangan dengan tuntunan Allah dan Rasul-Nya, niscaya mereka akan mengembalikan kamu ke belakang, yaitu murtad; jika hal itu kamu lakukan maka kamu akan kembali menjadi orang yang rugi di dunia dan akhirat. Wajiz 3:150: jangan kamu ikuti saran orang-orang kafir, tetapi ikutilah aturan Allah, karena hanya Allah-lah pelindungmu, dan Dia penolong yang terbaik.

### §5.6 — Shihab vs Muntakhab (D-1472)

| Ayat | Shihab (kar) | Muntakhab (kar) | Verbatim? |
|---|---|---|---|
| 3:146 | 378 | 379 | TIDAK (strong) |
| 3:147 | 305 | 307 | TIDAK (strong) |
| 3:148 | 202 | 203 | TIDAK (strong) |
| 3:149 | 284 | 285 | TIDAK (strong) |
| 3:150 | 118 | 119 | TIDAK (strong) |
| **Total** | **1.287** | **1.293** | **5/5 strong** |

**D-1472 kini 184/184 strong** (179+5). Selisih verbatim di kelima ayat hanya titik akhir "." di Muntakhab (Shihab tanpa titik akhir; 3:147 Muntakhab juga menutup kutipan dengan `."` sedangkan Shihab tanpa titik akhir sebelum tanda kutip) — dikupas strong-normalizer. Catatan: Shihab 3:147 memuat "meraka" (bukan "mereka") — ada di Shihab DAN di Muntakhab (strong match dipertahankan).

### §5.7 — Ujaran malaikat 3:47 (E8) — TETAP TERBUKA

Hitung "malaikat" (case-insensitive) per tafsir per ayat:

| Tafsir | 3:146 | 3:147 | 3:148 | 3:149 | 3:150 | Total |
|---|---|---|---|---|---|---|
| Hamka | 0 | 0 | 0 | 0 | 0 | 0 |
| Mishbah | 0 | 0 | 0 | 0 | 0 | 0 |
| Tahlili | 0 | 0 | 0 | 0 | 0 | 0 |
| Jalalayn | 0 | 0 | 0 | 0 | 0 | 0 |
| Mokhtasar | 0 | 0 | 0 | 0 | 0 | 0 |
| Wajiz | 0 | 0 | 0 | 0 | 0 | 0 |

"Jibril" (case-insensitive) = **0 di semua tafsir rentang ini**. **E8 tetap TERBUKA s.d. 3:150** (D-4366). **Tidak ada hit "malaikat" baru rentang ini.**

### §5.8 — Asbab al-nuzul (10 pola)

Kesepuluh pola diterapkan pada Hamka, Mishbah, tahlili (equran + surahquran), ringkas/Wajiz, Jalalayn, Mokhtasar, Shihab, Muntakhab: "asbab", "sebab turun", "turun berkenaan dengan", "diturunkanlah ayat ini", "turunnya ayat", "sebab", "diturunkan", "turunlah ayat", "ayat ini turun", "turun ketika". **DUA klaim formal baru ditemukan:**

1. **Hamka 3:147 — "Inilah nasihat kepada pejuang menegakkan agama sepanjang zaman, yang turunnya disebabkan oleh kekecewaan pertama dalam perang Uhud"** (pola "turunnya" dalam "yang turunnya disebabkan oleh..." — varian morfologis pola "turunnya ayat", sejajar preseden Hamka 3:145 "Ayat ini pada permulaan turunnya disebabkan oleh..."). Klaim asbab formal baru untuk **3:147**, dicatat sebagai **TAHAN DRAF** sampai verifikasi dari sumber asbab primer (§11 C) (D-4365). Catatan adjudikasi: anteseden "yang turunnya" adalah "nasihat" — yakni isi/kandungan ayat 147 (doa dan koreksi diri para pengikut nabi) — sehingga kalimat ini mengatribusikan turunnya ayat 147 kepada kekecewaan pertama dalam perang Uhud; diserahkan ke koordinator apakah bobotnya asbab atau semata konteks sejarah.
2. **Tahlili 3:149 — "Menurut Ali bin Abi Talib, ayat ini diturunkan sehubungan dengan peristiwa orang-orang mukmin ketika mendapat pukulan berat dalam Perang Uhud sehingga orang-orang munafik berkata kepada mereka, 'Kembalilah kamu kepada saudara-saudara kamu dan masuklah agama mereka.'"** (pola "diturunkan" ×1). Klaim asbab formal baru untuk **3:149**, dicatat sebagai **TAHAN DRAF** (§11 C) (D-4365). Catatan: kalimat lanjutannya ("Dengan demikian yang dimaksud dengan orang-orang kafir dalam ayat ini ialah orang-orang munafik") adalah identifikasi rujukan, bukan klaim asbab tambahan.

**Narasi implisit (tanpa frasa "turun") — tidak ada yang baru rentang ini.**

**Hit-hit lain adalah pemakaian biasa, BUKAN klaim asbab:** "sebab" di Hamka (146: 1, 147: 2, 148: 2, 149: 0, 150: 4) semuanya kausal ("Sebab itu tiang kemenangan, ialah kesabaran..."; "Sebab sepandai-pandai manusia mengatur, ada lagi kekuasaan tertinggi yang menentukan"; "karena sebab yang serupa di tempat yang sama"; "sebab mereka menyangka bahwa yang tidak menyahut itupun telah mati"; "Sebab Uzza itu hanyalah berhala..."; "Sebab yang kami perjuangkan dengan menyambung nyawa ini tidak lain daripada kebenaran Allah"); "sebab" di Shihab/Muntakhab 3:146 ×1 ("Hal itu disebabkan karena mereka selalu berada dalam lingkup ketaatan kepad-Nya" — kausal); "turun" di Hamka 3:148 ×2: (a) "menyebabkan turunnya pimpinan yang demikian lengkap dan penuh kasih dari Tuhan" — "turunnya pimpinan" (bimbingan Tuhan), BUKAN turunnya ayat, jadi bukan klaim asbab; (b) "barang yang tidak diturunkan keterangan untuknya" — isi kutipan terjemahan 3:151 di dalam blok kutip tengah, bukan klaim asbab untuk 3:148; "turun" di Hamka 3:150 ×1 ("barang yang tidak diturunkan keterangan untuknya") — isi kutipan terjemahan 3:151 di ekor segmen, bukan klaim asbab untuk 3:150. "sebab"/"turun"/"diturunkan" di Mishbah = **0 di keempat blok** (146/147/148/149-150). "diturunkan" (case-insensitive) di Jalalayn/Mokhtasar/Wajiz = **0 di semua ayat**. Pola "asbab", "sebab turun", "turun berkenaan dengan" (bentuk eksak), "diturunkanlah ayat ini", "turunnya ayat" (bentuk eksak), "diturunkan", "turunlah ayat", "ayat ini turun", "turun ketika" = **0 hit** di semua tafsir rentang ini — kecuali "diturunkan" ×1 di tahlili 3:149 (klaim di atas) dan ×1 di Hamka 3:148 + ×1 di Hamka 3:150 (keduanya kutipan 3:151, lihat atas).

**Klaim kronologi nuzul baru yang terpisah: tidak ada** (butir Hamka 3:147 di atas dicatat sebagai klaim asbab dengan catatan anteseden, bukan sebagai klaim kronologi terpisah).

Semua asbab tetap TAHAN DRAF sampai verifikasi dari sumber asbab primer (§11 C).

## §6 — Keputusan dan status akhir

| Butir | Status |
|---|---|
| Token | 68 (21/19/10/12/6); kumulatif Surah 3 = 2.470; Juz 4 = 893; total lab = 8.586 + 29 Fatihah |
| Akar baru | 2 (k-y-n, s-r-f); total lab 538 → 540 (530 T, 10 D) |
| Saksi ẓarf baru | 0 — *maʿahu* 3:146:5 (LOC, tanpa akar) = fungsi, bukan saksi; saksi bebas berikutnya tetap 99 |
| Halaman | **69 BARU (dibuka 3:149)** |
| Rukuk | **57 BARU (dibuka 3:149)** |
| Rubʿ | 27 berlanjut (dibuka 3:133) |
| Bimas | GAGAL ke-30; lubang 135 ayat (3:16–150); 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Hamka | 5/5 (15.355 kar; proper formula 12.561 kar; halaman 945–951; `(pangkal ayat 146)` kedua = kutipan silang QS 4:146, bukan penanda segmen) |
| Mishbah | 5/5 HADIR (146/147/148 masing-masing blok sendiri; 149–150 blok gabung AYAT 149-150 — TIDAK seimbang penuh); KELOMPOK VIII berlanjut |
| Tahlili | 5/5 (pola Arab TIDAK MUNCUL; 146 dan 148 norm-sama; 147/149/150 hanya selisih diakritik/kutip/spasi) |
| Ringkas | 5/5 (= Wajiz verbatim; F-334 TEMUAN BARU 1 8-gram — pengecualian kutipan terjemahan; status TIDAK BERUBAH sepihak) |
| Jalalayn | 5/5 |
| Mokhtasar | 5/5 |
| D-1472 | 184/184 strong |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah) |
| E8 | TERBUKA s.d. 3:150 (0 hit "malaikat" baru; "Jibril" = 0) |
| Asbab | 2 klaim formal baru (Hamka 3:147, tahlili 3:149 — TAHAN DRAF) |
| Nomor D berikutnya | D-4375 |

## §7 — Butir DRAF (D-4302–D-4374, 73 butir)

### §7.1 — Teks dan terjemahan (D-4302–D-4321)

| No. | Butir | Bukti |
|---|---|---|
| D-4302 | Token 21/19/10/12/6 = 68; kumulatif Surah 3 = 2.470; Juz 4 = 893; total lab = 8.586 + 29 Fatihah; spasi mentah 71 − 3 tanda mandiri = 68 | §3.1 |
| D-4303 | Codepoint rentang ini + kumulatif Surah 3 (U+06E2 23, U+06E6 22, U+0654 26→28, U+06E5 18→19, U+06E7 6, U+06ED 1; syaddah 23, dagger 10, waslah 17, maddah 6, U+06DF 8, sukun 25, fathatan 0, dammatan 1, kasratan 1, tatweel 2, U+06E5 1) | §3.2; `analisis-teks-3-146-150-posisi.json` |
| D-4304 | QC tatweel 3:146 kata #4 `qātala`, #21 `l-ṣābirīna` (+2); 3:147 kata #19 `l-kāfirīna` (+1) | §3.8(a) |
| D-4305 | QC tatweel 3:149 kata #1 `yāayyuhā`, #10 `aʿqābikum`, #12 `khāsirīna` (+3); 3:150 kata #6 `l-nāṣirīna` (+1); QC strict 1/5 (hanya 3:148); total 7 tatweel tambahan; seri Surah 3: 35/150 | §3.8(a) |
| D-4306 | AQC U+06E2 3:146 kata #3 `nabiyyin` (+1, sesudah kasratan); U+06ED 3:146 kata #7 `kathīrun` (+1, sesudah ḍammatan) | §3.8(b) |
| D-4307 | AQC 3:148 kata #7 `l-ākhirati`: AQC membuang tatweel + mengganti U+0654 dengan hamzah polos (pola penghapusan yang sama seperti 3:145 kata #20 — kejadian kedua); AQC strict 3/5 (147, 149, 150) | §3.8(b) |
| D-4308 | Bimas gagal ke-30 (403 ×2, badan 34 byte `{"code":403,"message":"Forbidden"}`; shell Angular 4.999 byte); lubang 135 ayat (3:16–150) | §3.3–§3.5; `bimas-3-146-attempt.json`, `bimas-quran-3-146-attempt.json`, `bimas-site-3-attempt-146-150.html` |
| D-4309 | Saheeh `<sup>` 0 semua ayat; petik 2 di 3:147 (berakhir `."`), 0 di ayat lain; 3:146/3:148/3:149/3:150 berakhir "." | §3.6, §3.8(d) |
| D-4310 | R33 `<sup>`: 147 = 1, 148 = 1, lain 0; petik 2 di 3:147, 0 di ayat lain; pra-2019: 0 sup, petik 2 di 3:147 | §3.7, §3.8(e) |
| D-4311 | Waqf 3:146 ۗ sesudah kata QAC #18 | §3.1 |
| D-4312 | Waqf 3:148 ۗ sesudah kata QAC #7 | §3.1 |
| D-4313 | Waqf 3:150 ۖ sesudah kata QAC #3 | §3.1 |
| D-4314 | Waqf 3:147/3:149 — tidak ada tanda mandiri | §3.1 |
| D-4315 | Halaman 69 BARU (dibuka 3:149); 3:146–148 halaman 68, 3:149–150 halaman 69 | §3.8(f) |
| D-4316 | Rukuk 57 BARU (dibuka 3:149); 3:146–148 rukuk 56, 3:149–150 rukuk 57 | §3.8(f) |
| D-4317 | Rubʿ 27 berlanjut; hizb 7 berlanjut | §3.8(f) |
| D-4318 | Waqf kumulatif 631 (ۖ200/ۗ169/ۚ222/ۙ6/ۘ4/ۛ4/۞26); Surah 3 saja 141 | §3.8(f) |
| D-4319 | Bayna tombol mentah = QAC 5/5 sesudah gabung *yā* + *ayyuhā* di 3:149 (13 → 12; meta "13 words" = tombol mentah) | §3.8(c) |
| D-4320 | R33 vs pra-2019: 146 "Dan betapa banyak nabi yang berperang didampingi/tidak (menjadi) lemah karena bencana yang menimpanya/tidak patah semangat/**mencitai**" vs "Dan berapa banyaknya nabi yang berperang bersama-sama mereka/tidak menjadi lemah karena bencana yang menimpa mereka/tidak lesu/Allah menyukai"; 147 "Dan tidak lain ucapan mereka hanyalah doa/yang berlebihan (dalam) urusan kami/terhadap orang-orang kafir" vs "Tidak ada doa mereka selain ucapan/yang berlebih-lebihan dalam urusan kami/terhadap kaum yang kafir"; 148 "Maka Allah memberi mereka pahala di dunia/mencintai" vs "Karena itu Allah memberikan kepada mereka pahala di dunia/menyukai"; 149 "Wahai orang-orang yang beriman!/niscaya mereka akan mengembalikan kamu ke belakang (murtad), maka kamu akan kembali menjadi orang yang rugi" vs "Hai orang-orang yang beriman,/niscaya mereka mengembalikan kamu ke belakang (kepada kekafiran), lalu jadilah kamu orang-orang yang rugi"; 150 "Tetapi hanya Allahlah pelindungmu, dan Dia Penolong yang terbaik" vs "Tetapi (ikutilah Allah), Allahlah Pelindungmu, dan Dialah sebaik-baik Penolong" | §3.7 |
| D-4321 | Hitungan codepoint rentang: syaddah 23, dagger 10, waslah 17, maddah 6, U+06DF 8, sukun 25, fathatan 0, dammatan 1, kasratan 1, U+0654 2, tatweel 2, U+06E5 1 | §3.2 |

### §7.2 — Anotasi (D-4322–D-4339)

| No. | Butir | Bukti |
|---|---|---|
| D-4322 | ʾ-l-h ×5 DRAF (3:146:14, 3:146:19, 3:148:2, 3:148:8, 3:150:2) — A1 TAHAN DRAF | §4.1–§4.2 |
| D-4323 | Akar baru k-y-n (*istakāna*, 3:146:18; satu-satunya kejadian tulen di Tanzil; FP 2:184:19 = s-k-n, 12:54:13 = m-k-n, 12:28:10 = k-y-d, 7:195:24 = k-y-d, 2:248:11 = s-k-n) | §4.3, §4.7 |
| D-4324 | Akar baru s-r-f (*isrāf*, 3:147:11; QAC-verif 4:6:16, 20:127:4, 39:53:4 tulen; FP 7:146:1 = ṣ-r-f) | §4.3, §4.7 |
| D-4325 | *waka-ayyin* 3:146:1 (REM + N, tanpa akar) = fungsi (kinayah "betapa banyak"), bukan saksi | §4.1, §4.5 |
| D-4326 | *maʿahu* 3:146:5 (LOC + PRON, tanpa akar) = fungsi, bukan saksi (preseden *maʿahum* 2:89:9, 2:91:20, 2:101:9 — LOC tanpa akar → fungsi) | §4.5 |
| D-4327 | Tidak ada lokus *idh*/*wa-idh* pada rentang ini; aturan maju D-1509/B5 tidak terpicu; saksi bebas tetap 99 | §4.5 |
| D-4328 | Bayna: 0 mismatch; 0 Bayna-r pada lokus QAC-tanpa-akar | §3.8(c), §4.7 |
| D-4329 | QAC 68/68 halaman morfologi berhasil (tanpa kekurangan) | §4.7 |
| D-4330 | q-w-l dua lema (*qawl* 3:147:3; *qāla* 3:147:6) | §4.2 |
| D-4331 | r-b-b dua lema (*ribbiyy* 3:146:6; *rabb* 3:147:7) | §4.2 |
| D-4332 | ḥ-s-n dua lema (*ḥusn* 3:148:5; *muḥsin* 3:148:10) | §4.2 |
| D-4333 | n-ṣ-r dua lema (*naṣara* 3:147:16; *nāṣir* 3:150:6); k-f-r dua lema (*kāfir* 3:147:19; *kafara* 3:149:7) | §4.2 |
| D-4334 | Dua lokus satu lema: ḥ-b-b *aḥabba* (3:146:20, 3:148:9); th-w-b *thawāb* (3:148:3, 3:148:6) | §4.2 |
| D-4335 | 36 akar berbeda, 41 lema; komposisi 47 berkonten (42 T + 5 D) + 21 fungsi + 0 nama diri | §4.2 |
| D-4336 | Terjemahan lema k-y-n *istakāna* "tunduk / menyerah (dengan merendahkan diri)" dan s-r-f *isrāf* "berlebih-lebihan / melampaui batas" (DIKUNCI koordinator 2026-12-01 — §4.8) | §4.8 |
| D-4337 | w-h-n sudah ada (TERVALIDASI, 3:139:2, DIKUNCI koordinator 2026-12-01; verifikasi Tanzil-wide-nya sudah mencakup 3:146:9) — bukan akar baru | §4.4 |
| D-4338 | 0-hit pola eksak atas 620 berkas `.md`: hanya k-y-n dan s-r-f 0-hit; 34 akar lain HIT | §4.3–§4.4 |
| D-4339 | Tidak ada lokus *kullamā*/*ṣ-l-w*/*f-ʾ-y*/*nidāʾ* pada rentang ini (B4, A11, F4, B3 tidak terpicu) | §2 |

### §7.3 — Tafsir (D-4340–D-4365)

| No. | Butir | Bukti |
|---|---|---|
| D-4340 | Hamka 3:146 — perbandingan umat Muhammad dengan nabi-nabi terdahulu; ribbiyyun setia; Nabi Shalih dan Tsamud; nabi terbunuh Bani Israil; kemenangan sejati = kemenangan terakhir; tiang kemenangan sabar; 3.158 kar, proper 2.933, hal. 945–946 | §5.1.3 |
| D-4341 | Hamka 3:147 — kunci kemenangan sabar; doa sebagai koreksi diri; tawakkal; "nasihat ... yang turunnya disebabkan oleh kekecewaan pertama dalam perang Uhud" (klaim asbab, lihat D-4365); 1.554 kar, proper 1.466, hal. 946–947 | §5.1.1, §5.1.3, §5.8 |
| D-4342 | Hamka 3:148 — enam syarat terkabulnya permohonan; tiga ayat berturut-turut (syakirin, sabirin, muhsinin); contoh Indonesia merdeka; satu komando; Hamra'ul Asad; blok kutip tengah + derau 1.953 kar (terjemahan 149–153); "Masih peringatan tentang Uhud!" (Abdullah bin Ubay; Usman nyaris tergoncang); 7.669 kar, proper 5.466, hal. 947–950 | §5.1.1, §5.1.3 |
| D-4343 | Hamka 3:149 — hari bergilir; jangan cari damai lewat pengkhianat; kembali ke jahiliyah = rugi dunia-akhirat; Nabi + ~30 inti tak terbayang tunduk; perempuan ikut berperang; 1.133 kar, proper 1.062, hal. 950–951 | §5.1.3 |
| D-4344 | Hamka 3:150 — Abu Sufyan bersorak di bukit; Umar menjawab; "Kami mempunyai Uzza" vs "Pelindung kami Allah"; ayat menguatkan penangkisan Umar; 1.841 kar, proper 1.634, hal. 951– | §5.1.3 |
| D-4345 | Hamka: `(pangkal ayat 146)` = 2 di seluruh berkas (653187 penanda segmen; 2072300 kutipan silang QS 4:146 — bukan penanda segmen); D-3902/D-3903 tetap TERBUKA (halaman 901 = 0) | §5.1.1 |
| D-4346 | Hamka: header halaman 121 kar (5 marker); ekor kutipan 720 kar; Arab 0; total 15.355 kar, proper formula 12.561 kar | §5.1.1 |
| D-4347 | Hamka: halaman 945–951 (inferensi DRAF); penanda "949 Tafsir Al-Azhar" TIDAK terbaca (hanya angka "949" telanjang di tengah derau OCR blok 148) | §5.1.1 |
| D-4348 | Mishbah AYAT 146 blok sendiri (norm 3.266 kar; derau kepala 164 kar; header 42 kar; proper ≈ 3.060 kar; qiraat *qātala*/*qutila*; nabi terbunuh Armiya', Hazqiyal, Asy'iya', Zakariyya, Yahya; *ribbiyyūn* = pengikut syariat Tuhan; Sya'rawi vs Thanthawi soal *wahn*/*ḍuʿf*) | §5.2.1–§5.2.2 |
| D-4349 | Mishbah AYAT 147 blok sendiri (norm 2.300 kar; derau kepala 65 kar; header 41 kar; proper ≈ 2.194 kar; doa tanpa "ya"; israf termasuk optimisme berlebihan; tidak ada gerutu/penyesalan/keraguan) | §5.2.1–§5.2.2 |
| D-4350 | Mishbah AYAT 148 blok sendiri (norm 3.749 kar; derau kepala 93 kar; header 87 kar; proper ≈ 3.569 kar; *ḥusn* hanya untuk akhirat; al-Biqa'i: 145 "sebagian" vs di sini tanpa "sebagian"; kaitan 142/135/139/145/130; umat terbaik) | §5.2.1–§5.2.2 |
| D-4351 | Mishbah AYAT 149-150 BLOK GABUNG (norm 2.638 kar; derau kepala 127 kar; header 41 kar; proper ≈ 2.470 kar bersama 149+150 — TIDAK seimbang penuh; tidak ada penanda AYAT 150 tersendiri; Abu Sufyan "Hubal"/"Uzza" vs jawaban Nabi; *mawlā* dari *waliya* = dekat) | §5.2.1–§5.2.2 |
| D-4352 | Mishbah pdftotext AYAT 146 = 1, 147 = 0, 148 = 0, 149 = 1, 150 = 0, 151 = 0 — pdftotext BUKAN saksi pengganti | §5.2.3 |
| D-4353 | Mishbah: header "Kelompok VII! ayat 148" di blok AYAT 147 = salah baca OCR untuk "Kelompok VIII ayat 148"; KELOMPOK VIII berlanjut sepanjang rentang | §5.2.1 |
| D-4354 | Tahlili 3:146 (381 kar; koreksi bagi yang lemah/tidak setia di Uhud) | §5.3 |
| D-4355 | Tahlili 3:147 (293 kar; sabar + jihad + doa) | §5.3 |
| D-4356 | Tahlili 3:148 (280 kar; balasan dunia + akhirat setimpal) | §5.3 |
| D-4357 | Tahlili 3:149 (736 kar — terpanjang; Ali bin Abi Talib; klaim asbab baru; kafir di sini = munafik; waspada setiap masa/tempat) | §5.3, §5.8 |
| D-4358 | Tahlili 3:150 (360 kar; taat kepada Allah; Abu Sufyan; Abdullah bin Ubai) | §5.3 |
| D-4359 | Tahlili eq vs sq: pola Arab TIDAK MUNCUL rentang ini (eq 0 vs sq 0 kar Arab di kelima ayat; 146 dan 148 norm-sama; 147 hanya diakritik; 149 hanya gaya kutip; 150 hanya diakritik/spasi) | §5.3 |
| D-4360 | Jalalayn 146–150 (804/534/260/256/148; total 2.002; qiraat *qutila* 146) | §5.5 |
| D-4361 | Mokhtasar 146–150 (417/341/323/351/331; total 1.763) | §5.5 |
| D-4362 | Wajiz 3:146 (kritikan; pengikut nabi terluka/terbunuh) + 3:147 (situasi batin; doa) + 3:148 (doa dikabulkan; kemenangan/rampasan/nama baik) + 3:149 (mengikuti kafir = kerugian/kegagalan; murtad) + 3:150 (ikuti aturan Allah; pelindung/penolong terbaik) | §5.5 |
| D-4363 | F-334 TEMUAN BARU: 1 8-gram bersama ringkas–Mishbah (di 3:147: "kami, ampunilah dosa-dosa kami dan tindakan-tindakan kami yang" — Wajiz kata 27–34, Mishbah kata 14–21) — frasa terjemahan Kemenag atas ayat itu sendiri; pengecualian kutipan terjemahan diterapkan; status F-334 TIDAK BERUBAH (DIADJUDIKASI koordinator 2026-12-01) | §5.4 |
| D-4364 | Ringkas = Wajiz verbatim 5/5 (artefak: 146/147/148/149 spasi sebelum koma di qurano; 147 "kam i"; 148 "d an" ×2; 150 norm-sama) | §5.4 |
| D-4365 | Asbab: DUA klaim formal baru — Hamka 3:147 ("Inilah nasihat kepada pejuang menegakkan agama sepanjang zaman, yang turunnya disebabkan oleh kekecewaan pertama dalam perang Uhud" — anteseden "nasihat" = isi ayat 147); tahlili 3:149 ("Menurut Ali bin Abi Talib, ayat ini diturunkan sehubungan dengan peristiwa orang-orang mukmin ketika mendapat pukulan berat dalam Perang Uhud...") — keduanya TAHAN DRAF (§11 C) | §5.8 |

### §7.4 — Validasi (D-4366–D-4374)

| No. | Butir | Bukti |
|---|---|---|
| D-4366 | E8 tetap TERBUKA s.d. 3:150 (0 hit "malaikat" baru di semua tafsir rentang ini; "Jibril" = 0) | §5.7 |
| D-4367 | 2 akar baru (k-y-n, s-r-f); total lab 538 → 540 (530 T, 10 D) | §4.3 |
| D-4368 | Tidak ada saksi ẓarf baru; *maʿahu* bukan saksi; saksi bebas tetap 99 | §4.5 |
| D-4369 | Bimas gagal ke-30; lubang 135 ayat (3:16–150) | §3.4, §6 |
| D-4370 | D-1472 184/184 strong | §5.6 |
| D-4371 | D-1503 tidak berubah (98/773 strip-۞, 97/772 keep-۞); 73 frasa unik (2-kata 27 + 3-kata 46) | §8 |
| D-4372 | Batas mushaf baru: halaman 69 (dibuka 3:149), rukuk 57 (dibuka 3:149); rubʿ 27 berlanjut | §3.8(f) |
| D-4373 | Mishbah 5/5 HADIR (146/147/148 masing-masing blok sendiri; 149–150 blok gabung AYAT 149-150 — TIDAK seimbang penuh) | §5.2 |
| D-4374 | Ringkas = Wajiz verbatim 5/5; F-334 temuan baru 1 8-gram (pengecualian kutipan terjemahan; status tidak berubah — DIADJUDIKASI) | §5.4 |

## §8 — Paralelisme (D-1503)

**D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Kelima ayat grup ukuran 1 (tidak ada ayat-identik baru). Frasa unik (kata-murni, 1/1) rentang ini: **73** — 2-kata 27 + 3-kata 46 (3:146 = 33, 3:147 = 16, 3:148 = 9, 3:149 = 10, 3:150 = 5). Tautan terkuat:

- **3:146** ≡ 12:105/22:48/29:60/47:13/65:8 — *waka-ayyin min* 6/6; ≡ 7:94/43:6/43:7 — *min nabiyyin* 4/4.
- **3:147** ≡ 2:250 — *wathabbit aqdāmanā wa-unṣur'nā ʿalā l-qawmi* 4/4; *ʿalā l-qawmi l-kāfirīna* 4/4; *wa-unṣur'nā ʿalā l-qawmi* 2/2; *aqdāmanā wa-unṣur'nā* 2/2; ≡ 59:10 — *rabbanā ighfir lanā* 2/2; *ighfir lanā* 2/2 (substring 9/9); ≡ 14:41 — *rabbanā ighfir* 3/3; ≡ 3:16/3:193/12:97 — *lanā dhunūbanā* 4/4; ≡ 2:250/2:286/5:68 — *l-qawmi l-kāfirīna* 9/9.
- **3:148** ≡ 3:134/5:93 — *wal-lahu yuḥibbu l-muḥsinīna* 3/3; *yuḥibbu l-muḥsinīna* 5/5; *wal-lahu yuḥibbu* 5/5; ≡ 4:134 — *l-lahu thawāba l-dun'yā* 2/2; *thawāba l-dun'yā* 4/4 (3:145, 3:148, 4:134); ≡ 3:145 — *thawābi l-ākhirati* 2/2.
- **3:149** ≡ 3:100 — *in tuṭīʿū* 2/2; *āmanū in tuṭīʿū* 2/2; *alladhīna āmanū in* 12/12; ≡ 5:21 — *fatanqalibū khāsirīna* 2/2; ≡ 3:144/23:66 — *ʿalā aʿqābikum* 3/3; ≡ 3:100/3:102/3:118/3:130/3:156/3:200 — *yāayyuhā alladhīna āmanū* 89/89.
- **3:150** ≡ 8:40 — *l-lahu mawlākum* 2/2; ≡ 66:2 — *mawlākum wahuwa* 2/2; ≡ 2:216/6:57/7:87/10:109/12:80/23:72/34:39 — *wahuwa khayru* 8/8; ≡ 4:49/39:66/49:17 — *bali l-lahu* 4/4.

## §9 — Putusan koordinator (DIKUNCI koordinator 2026-12-01)

### §9.1 — Putusan umum

1. **Dua akar baru — DIKUNCI sebagai TERVALIDASI** — k-y-n (*istakāna*, 3:146:18) dan s-r-f (*isrāf*, 3:147:11); total lab 538 → **540** (530 T, 10 D) — **beserta terjemahan lema §4.8** ("tunduk / menyerah (dengan merendahkan diri)" dan "berlebih-lebihan / melampaui batas"). 0-hit pola eksak diverifikasi ulang koordinator (D-4323, D-4324, D-4338); verifikasi Tanzil-wide: k-y-n tulen hanya 3:146:18 (FP 2:184:19 = s-k-n, 12:54:13 = m-k-n, 12:28:10 = k-y-d, 7:195:24 = k-y-d, 2:248:11 = s-k-n); s-r-f tulen 4:6:16, 20:127:4, 39:53:4 (FP 7:146:1 = ṣ-r-f).
2. **Asbab baru — TAHAN DRAF (2 klaim) — DIKUNCI.** Hamka 3:147 ("Inilah nasihat kepada pejuang menegakkan agama sepanjang zaman, yang turunnya disebabkan oleh kekecewaan pertama dalam perang Uhud" — **putusan bobot: dicatat sebagai klaim asbab (TAHAN DRAF)** — konstruksi "yang turunnya disebabkan oleh..." adalah atribusi sebab turun yang eksplisit, sejajar preseden Hamka 3:145 ("Ayat ini pada permulaan turunnya disebabkan oleh..."); anteseden "nasihat" = isi ayat 147; bingkai "nasihat kepada pejuang ... sepanjang zaman" adalah aplikasi komentator, bukan alasan menurunkan bobot ke konteks sejarah semata; tidak ada komponen kronologi terpisah seperti pada Hamka 3:144); tahlili 3:149 ("Menurut Ali bin Abi Talib, ayat ini diturunkan sehubungan dengan peristiwa orang-orang mukmin ketika mendapat pukulan berat dalam Perang Uhud..."). Keduanya TAHAN DRAF sampai verifikasi dari sumber asbab primer (§11 C) (D-4365).
3. **F-334 temuan baru — DIADJUDIKASI: BUKAN sinyal peminjaman; status F-334 TIDAK BERUBAH.** 1 8-gram bersama ringkas–Mishbah (di 3:147: "kami, ampunilah dosa-dosa kami dan tindakan-tindakan kami yang") adalah **frasa terjemahan Kemenag atas ayat itu sendiri** (bandingkan R33 3:147), dikutip kedua tafsir sebagai render doa dalam ayat, bukan uraian komentar yang disalin. Buktinya: sesudah rangkaian bersama keduanya berpisah dengan wording mandiri (sesudah "yang": Wajiz "berlebihan dan melampaui batas hukum yang ditetapkan Allah dalam urusan kami" vs Mishbah "berlebih-lebihan dalam urusan kami termasuk optimisme yang berlebihan..."). Sejalan dengan preseden adjudikasi 3:41–45 (render ayat bukan peminjaman), D-3781 (3:108, parafrase konvergen), D-4214 (3:140, kutipan terjemahan Kemenag), dan D-4290 (3:141/3:144/3:145, kutipan terjemahan Kemenag). Hitungan mentah 1 8-gram tetap tercatat di §5.4 sebagai catatan metode (D-4363); **F-334 sebagai temuan lab ("ringkas = Wajiz verbatim") tetap berdiri**, dengan catatan adjudikasi ini sebagai **pengecualian kutipan terjemahan** (D-4363, D-4374). **DIADJUDIKASI koordinator 2026-12-01.**
4. **Bimas gagal ke-30 (lubang 135 ayat, 3:16–150) — TERBUKA, eskalasi ke agen induk — DIKUNCI** (perlu pembacaan langsung Bimas — live browser — untuk 2019/latin/catatan kaki/waqf 3:146–150) (D-4369).
5. **Tahlili eq vs sq: pola Arab TIDAK MUNCUL rentang ini — DIKUNCI** (eq 0 vs sq 0 kar Arab di kelima ayat; 146 dan 148 norm-sama; 147 hanya diakritik; 149 hanya gaya kutip; 150 hanya diakritik/spasi) — variasi sumber, bukan kesalahan lab (D-4359).
6. **Mishbah 146–150 — DIKUNCI** sebagai 5/5 HADIR dengan caveat (146/147/148 masing-masing blok sendiri; 149–150 blok gabung AYAT 149-150 — TIDAK seimbang penuh); KELOMPOK VIII berlanjut (D-4373).
7. **Hamka `(pangkal ayat 146)` kedua — DIKUNCI** (2072300, kutipan silang QS 4:146, bukan penanda segmen); D-3902/D-3903 tetap TERBUKA (D-4345).
8. **Hamka 3:148 blok kutip tengah + derau 1.953 kar — DIKUNCI** (komentar murni 5.466 kar, bukan 7.419 kar formula; blok berisi terjemahan 149–153 + derau OCR berat; penanda "949 Tafsir Al-Azhar" tidak terbaca — hanya angka "949" telanjang) (D-4342, D-4347).
9. **E8 tetap TERBUKA s.d. 3:150 — DIKUNCI** (0 hit "malaikat" baru di semua tafsir rentang ini; "Jibril" = 0) (D-4366).
10. **Pola AQC BARU — DIKUNCI** (1 tambahan U+06E2 di 3:146 kata #3, sesudah kasratan — codepoint U+06E2 baru muncul sebagai tambahan AQC; 1 tambahan U+06ED di 3:146 kata #7, sesudah ḍammatan; plus 3:148 kata #7 AQC membuang tatweel + mengganti U+0654 dengan hamzah polos — kejadian kedua pola penghapusan itu setelah 3:145 kata #20) (D-4306–D-4307).
11. **Batas mushaf baru — DIKUNCI:** halaman 69 (dibuka 3:149), rukuk 57 (dibuka 3:149); rubʿ 27 berlanjut (D-4372).

### §9.2 — Putusan ẓarf (DIKUNCI koordinator 2026-12-01)

**TIDAK ADA saksi ẓarf baru pada rentang ini — DIKUNCI.** *maʿahu* 3:146:5 (LOC, tanpa akar) = fungsi, **bukan saksi** (preseden *maʿahum* 2:89:9, 2:91:20, 2:101:9 — LOC tanpa akar → fungsi) (D-4326). *waka-ayyin* 3:146:1 (REM + N, tanpa akar) = fungsi (D-4325). **Tidak ada lokus *idh*/*wa-idh*** — aturan maju D-1509/B5 (opsi b) tidak terpicu. **Saksi bebas berikutnya tetap 99** (D-4327, D-4368).

---
*Dossier selesai 2026-12-01. Nomor D berikutnya: D-4375. Saksi ẓarf bebas berikutnya: 99.*
