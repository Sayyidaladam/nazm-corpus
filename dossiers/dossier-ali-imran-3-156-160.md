# Dossier Ali 'Imran — QS 3:156–160

**Rentang:** QS 3:156–160 (5 ayat). **Butir DRAF:** D-4470–D-4564 (95 butir, §7).
**Status dossier:** SELESAI, menunggu verifikasi koordinator 2026-12-01.
**Berkas kerja:** `analisis-teks-3-156-160.py` + `analisis-teks-3-156-160.json` / `-posisi.json` (teks), `fetch-3-156-160-qac.py` + `qac-3-156-160/` (105 halaman morfologi) + `parse-qac-3-156-160.py` / `.txt` + `morph-rows-3-156-160.json` (anotasi), `bayna-3-156-160.py` / `.json` / `.txt` (Bayna), `fetch-3-156-160.py` + `qc-3-156-160/` + `aqc-3-{156..160}.json` + `aqc-id-3-{156..160}.json` + `banding-3-156-160.py` / `.txt` (QC/AQC), `analisis-tafsir-3-156-160.py` / `.txt` + `hamka-3-156-160-segments.json` / `.txt` + `mishbah-3-156-160-segments.json` / `.txt` + `surahquran-3-156-160-parsed.json` (tafsir), `verifikasi-akar-baru-3-156-160.py` / `.txt` + `qac-verif-akar-3-156-160/` (akar baru), `paralel-3-156-160.py` / `.txt`, `gen-tabel-4-1-3-156-160.py` (generator tabel §4.1).

## Ringkasan eksekutif

- **Rentang: 3:156–160, 5 ayat.** Token: **105** (3:156 = 36; 3:157 = 14; 3:158 = 7; 3:159 = 30; 3:160 = 18). QAC = Quran.com API v4 (kata saja) = Bayna.co (sesudah gabung *yā* + *ayyuhā*) = Tanzil = 105, selisih 0. **Kumulatif Surah 3 s.d. 3:160 = 2.755 token; Juz 4 s.d. 3:160 = 1.178 token; total lab 8.871 token + 29 kata Fatihah**. Token spasi mentah 113 − 8 tanda mandiri = 105. 3:156 ayat terpanjang rentang ini (36 token, 321 kar); 3:158 ayat terpendek rentang ini (7 token, 60 kar). Tanda mandiri rentang ini 8 (3:156 ۗ×2; 3:159 ۖ×3, ۚ×1; 3:160 ۖ×1, ۗ×1).
- **Teks Arab 5/5 byte-identik Tanzil** (SHA-256 per ayat dihitung programatis dari berkas Tanzil). Syaddah 32, dagger-alif 3, waslah 22, maddah 1, U+06DF 10, U+0654 0, tatweel 0, U+06E2 1, U+06E6 2, U+06E5 0, U+06E7 0, U+06ED 0, U+06D5 0. **Tidak ada codepoint baru vs Surah 2.** **Kumulatif Surah 3: U+06E2 NAIK 28 → 29; U+06E6 NAIK 24 → 26; dagger NAIK 339 → 342; syaddah NAIK 858 → 890; waslah NAIK 579 → 601; maddah NAIK 180 → 181; U+06DF NAIK 143 → 153; sukun NAIK 1.242 → 1.296; U+06E5 tetap 22; U+06E7 tetap 6; U+06ED tetap 1; U+0654 tetap 29; tatweel tetap 35.** Quran.com `text_uthmani` strict **4/5**, 5/5 setelah strip tatweel; seri Surah 3: 39/155. AlQuranCloud `quran-uthmani` **2/5** — **tambahan U+06ED ×5, U+06E2 ×1**; **TIDAK ada pola penghapusan** rentang ini. Bayna.co **37/14/7/30/18** tombol mentah; sesudah gabung *yā* + *ayyuhā*, 3:156 = 36 = QAC.
- **Akar baru: LIMA (f-ẓ-ẓ, gh-l-ẓ, gh-z-w, kh-dh-l, l-y-n). Total akar lab NAIK 549 → 554 (544 TERVALIDASI, 10 DRAF) bila dikunci koordinator.** Rentang: 39 akar berkonten berbeda, 43 lema (4 akar berlema 2: ʾ-m-n *āmana*/*muʾmin*; m-w-t *māta*/*amāta*; gh-f-r *maghfirah*/*istaghfara*; w-k-l *tawakkala*/*mutawakkil*); lokus DRAF 11 (semuanya ʾ-l-h). Komposisi: **64 berkonten (53 T + 11 D) + 41 fungsi + 0 nama diri = 105**. Verifikasi keberadaan: **34/39 akar HIT** pola eksak `| akar |` atas 628 berkas `.md` di `hidden_files`; 5 akar 0-hit diverifikasi jalur 2/3 (pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat §4.7). **Nama diri: 0** pada rentang ini. **Koreksi pencatatan:** hitungan awal sesi ini (10 lokus DRAF) dikoreksi saat pembangunan tabel §4.1 — *l-lahi* 3:159:4 adalah lokus DRAF ke-11 (ʾ-l-h), bukan TERVALIDASI — lihat §4.2, D-4509.
- **Ẓarf: TIGA saksi baru DIKUNCI.** *ʿindanā* 3:156:19 (LOC, berakar ʿ-n-d) = **saksi 101 (DIKUNCI)** (penomoran per-lokus B2; preseden saksi ʿinda 76/77/82). *idhā* 3:156:10 (T, tanpa akar) = **saksi 102 (DIKUNCI)** (preseden saksi 9 *wa-idhā* 2:117:4, 26 *idhā* 2:156:2, 96/97 *wa-idhā* 3:119:9/13, 98 *idhā* 3:135:2, 99 *idhā* 3:152:9). *fa-idhā* 3:159:22 (REM+T, tanpa akar) = **saksi 103 (DIKUNCI)** (preseden *fa-idhā* saksi 49, 2:196:34). Tidak ada lokus *idh* atau *wa-idh* pada rentang ini (aturan maju D-1509/B5 tidak terpicu). Saksi bebas berikutnya 104.
- **Batas mushaf baru: DUA — halaman 71 (dibuka 3:158) dan rukuk 58 (dibuka 3:156).** 3:156–157 halaman 70, 3:158–160 halaman 71; 3:156–160 rukuk 58; rubʿ 28 berlanjut (dibuka 3:153); juz 4, hizb 7 berlanjut (QC + AQC sepakat). Waqf kumulatif Tanzil s.d. 3:160 = 658 (ۖ212/ۗ179/ۚ226/ۙ6/ۘ4/ۛ4/۞27; delta ۖ+4, ۗ+3, ۚ+1). Surah 3 saja s.d. 3:160 = 168 (ۖ51/ۗ62/ۚ47/۞8).
- **Lubang Bimas berlanjut (ketiga puluh dua kalinya):** API 403 (34 byte, `{"code":403,"message":"Forbidden"}`), shell Angular 4.999 byte (ukuran sama persis dengan lubang ke-13 s.d. ke-31; 4.999 byte). Terjemahan 2019, latin, catatan kaki, waqf 3:156–160 TIDAK TERSEDIA (kosong, bukan DRAF-dari-payload). Catatan kaki terakhir terverifikasi tetap no. 86 (3:13). Lubang kini 145 ayat (3:16–160).
- **Tafsir 5/5 HADIR — TIDAK SEIMBANG penuh: Mishbah 157–158 GABUNG satu blok (dan Hamka 157–158 juga gabung satu segmen).** Hamka 5/5 (total segmen 40.952 kar; komentar proper 38.930 kar; halaman 962–977), **Mishbah 4 blok untuk 5 ayat** (norm 4.043/2.934/19.287/1.858 kar; proper ≈ 3.884/2.802/18.963/1.775 kar; total proper ≈ 27.424 kar), tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5. **Pola equran menghilangkan matn Arab TIDAK MUNCUL rentang ini** (eq 0 vs sq 0 kar Arab di kelima ayat; 157, 158, 159, 160 norm-sama; 156 hanya gaya kutip). **Pola ringkas–Mishbah (F-334): TEMUAN — 1 jendela 8-gram bersama di 3:159** ("dan bermusyawarahlah dengan mereka dalam urusan itu, yakni") — 7 kata pertama adalah frasa terjemahan Kemenag atas 3:159 itu sendiri (pengecualian kutipan terjemahan) dan kata ke-8 "yakni" membuka glos masing-masing yang kemudian berbeda (glos bersama) — BUKAN sinyal peminjaman; dicatat dengan nomor D sendiri, status F-334 TIDAK BERUBAH, adjudikasi diserahkan ke koordinator (lihat §5.4). **Ringkas = Wajiz verbatim 5/5** (hanya artefak: spasi sebelum koma di qurano 156/157/159; "M aka" terbelah di qurano 159; 158 dan 160 norm-identik). **D-1472 kini 194/194 strong** (189+5).
- **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi** di 3:47–3:160 (TERBUKA) — "malaikat" (case-insensitive) = **1 hit baru rentang ini, di Hamka 3:159** ("diapun keturunan Adam sama dengan kita, bukan malaikat yang diutus dari langit dan bukan bangsajin") — penegasan bahwa Nabi adalah manusia, bukan malaikat yang diutus dari langit; BUKAN penutup/kelanjutan ujaran malaikat 3:47; "Jibril" (case-insensitive) = **0 di semua tafsir rentang ini**.
- **Asbab baru — TIDAK ADA klaim formal baru; TIGA butir nuzul TAHAN DRAF.** Kesepuluh pola diterapkan + pembacaan manual konteks hit "sebab"/"turun"/"diturunkan". Hit-hit lain adalah pemakaian kausal ("Sebab itu...", "sebab ibu Abdullah...", "Oleh sebab itu..."), kutipan isi ayat ("Maka disebabkan rahmat..." — isi 3:159; "mati dengan sebab apa pun" — isi 3:157; "dengan sebab apa saja" — isi 3:158), idiom ("Tuhan akan turun tangan"), atau cuaca ("hujan terlalu banyak turun", Hamka 3:160). Tiga butir nuzul TAHAN DRAF: (1) Mishbah 3:159 "walaupun dari segi konteks turunnya ayat, mempunyai makna tersendiri yang berkaitan dengan perang Uhud" — keterangan konteks turunnya ayat (Uhud), bukan narasi peristiwa pemicu tertentu; (2) Hamka 3:159 "Jika ayat perintah mengajak bermusyawarat itu baru turun sesudah perang Uhud" — klaim kronologi nuzul; (3) Hamka 3:159 "Ayat ini diamalkan oleh Rasul sebelum diturunkan" — klaim Nabi mengamalkan ayat sebelum diturunkan. Pola "asbab", "sebab turun", "turun berkenaan dengan", "diturunkanlah ayat ini", "turunlah ayat", "ayat ini turun", "turun ketika" = **0 hit**. Catatan rujukan maju: Jalalayn 3:160 memuat asbab ayat BERIKUTNYA (3:161, permadani merah hilang di Uhud) — diteruskan ke dossier 3:161–165, bukan klaim asbab untuk 3:160.
- **Paralelisme: D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Tidak ada ayat-identik baru (kelima ayat grup ukuran 1). Tautan terkuat: 3:156 ≡ 33:69 (*āmanū lā takūnū* 2/2, *lā takūnū ka-alladhīna* 2/2, *takūnū ka-alladhīna* 6/6); ≡ 3:167 (*fī qulūbihim wal-lahu* 2/2, *sabīli l-lahi aw* 2/2 via 157); ≡ 2:258/7:158/9:116/10:56/23:80/40:68/44:8/57:2 (*yuḥyī wayumītu* 9/9); ≡ 2:110/2:233/2:237/2:265/8:72/11:112/34:11/41:40/57:4/60:3/64:2 (*bimā taʿmalūna baṣīrun* 12/12). 3:157 ≡ 10:58/43:32 (*khayrun mimmā yajmaʿūna* 3/3). 3:159 ≡ 27:79 (*fatawakkal ʿalā l-lahi* 2/2); ≡ 4:64/24:62 (*wa-istaghfir lahum* 3/3); ≡ 3:152/8:43/22:67 (*fī l-amri* 4/4); ≡ 2:195/2:222/5:13/5:42/9:4/9:7/49:9/60:8/61:4 (*inna l-laha yuḥibbu* 10/10). 3:160 ≡ 3:122/5:11/9:51/14:11/58:10/64:13 (*falyatawakkali l-mu'minūna* 7/7, juga chunk penutup utuh *waʿalā l-lahi falyatawakkali l-mu'minūna* 7/7); ≡ 8:48 (*ghāliba lakum* 2/2); ≡ 67:20 (*yanṣurukum min* 2/2). Frasa unik (1/1) rentang ini: **138** — 2-kata 59 + 3-kata 79 (3:156 = 46, 3:157 = 16, 3:158 = 11, 3:159 = 43, 3:160 = 22).
- **95 butir DRAF baru D-4470–D-4564** (§7 sekuensial).

## §1 — Metadata

| Butir | Isi |
|---|---|
| Rentang | QS 3:156–160 (5 ayat) |
| Juz | Juz 4 (dibuka 3:93; s.d. 3:160 = 1.178 token) |
| Token | 105 (36/14/7/30/18) |
| Kumulatif Surah 3 | 2.755 (2.650 s.d. 3:155 + 105) |
| Kumulatif Juz 4 | 1.178 (1.073 s.d. 3:155 + 105) |
| Total lab | 8.871 token + 29 kata Fatihah (8.766 + 105) |
| Akar lab | **554 (544 TERVALIDASI, 10 DRAF)** — NAIK dari 549 (5 akar baru, DIKUNCI koordinator 2026-12-01) |
| Akar rentang | 39 berbeda, 43 lema (4 akar berlema 2) |
| Lokus DRAF | 11 (semuanya ʾ-l-h) |
| Nama diri | 0 |
| Saksi ẓarf baru | **saksi 101 (*ʿindanā* 3:156:19) + saksi 102 (*idhā* 3:156:10) + saksi 103 (*fa-idhā* 3:159:22); saksi bebas berikutnya 104** |
| Halaman mushaf | **71 (BARU; dibuka 3:158)** — 3:156–157 halaman 70, 3:158–160 halaman 71 |
| Rukuk | **58 (BARU; dibuka 3:156)** |
| Rubʿ / hizb | 28 (berlanjut; dibuka 3:153); hizb 7 |
| Catatan kaki terakhir terverifikasi | no. 86 (3:13) |
| Bimas | GAGAL ke-32 (403 + shell Angular 4.999 byte) — 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Tafsir | Hamka 5/5, **Mishbah 4 blok untuk 5 ayat (157–158 GABUNG — TIDAK SEIMBANG penuh)**, tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5 |
| F-334 | **TEMUAN: 1 jendela 8-gram bersama di 3:159** — pengecualian kutipan terjemahan + glos bersama (DIADJUDIKASI koordinator 2026-12-01); status TIDAK BERUBAH |
| D-1472 | **194/194 strong** (189+5) |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah); tidak ada ayat-identik baru |
| Nomor D berikutnya | D-4565 |

## §2 — Standar edisi

Sama seperti dossier 3:151–155 dan seluruh seri Ali 'Imran (standar-korpus.md): teks Arab dari berkas Tanzil Uthmani v1.1 yang diunduh (SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — terverifikasi cocok sesi ini); morfologi QAC Leeds `wordmorphology.jsp` disilang Quran.com API v4 dan Bayna.co; terjemahan Kemenag 2019 dari bacaan langsung Bimas (GAGAL — lubang ke-32, lihat §3.4); Inggris Saheeh International (Quran.com resource 20); transliterasi SKB 1987; tafsir Hamka/Quraish Shihab/Kemenag diringkas kata-kata sendiri; **uraian kosong TIDAK BOLEH diisi dari tafsir lain**; qiraat selain Hafs seluruhnya DRAF; rasm Utsmani lapis utama, imla'i belum diputuskan; klasifikasi ẓarf per lokus dari halaman morfologi QAC; definisi token = token QAC; tanda waqf mandiri bukan token (D-62); **semua nomor lokus memakai penomoran kata QAC, BUKAN penomoran spasi-mentah**. Putusan validasi 2026-12-01 (standar-korpus.md §11) dipatuhi: A1 ʾ-l-h TAHAN DRAF (11 lokus pada rentang ini tetap DRAF, tidak diputus; tidak ada lokus ʾ-kh-r, n-w-r, dh-w-y pada rentang ini); A2 n-w-s TAHAN DRAF (tidak ada lokus n-w-s pada rentang ini); A11 cakupan ṣ-l-w (DRAF hanya lema *aṣ-ṣalāh* — tidak ada lokus ṣ-l-w pada rentang ini, tidak terpicu); B1 D-48 tetap KONFLIK; B2 tolak konsolidasi saksi ʿinda (diterapkan sebagai prinsip per-lokus — *ʿindanā* 3:156:19 dinomori tersendiri sebagai saksi 101 (DIKUNCI), bukan digabung ke saksi ʿinda yang sudah ada; lihat §4.5); B3 terima n-d-y untuk 2:171:12 (tidak ada lokus *nidāʾ* pada rentang ini); B4 *kullamā* TAHAN DRAF untuk 2:87:17/2:100:1 (tidak ada lokus *kullamā* pada rentang ini); B5 D-1509 TAHAN DRAF (aturan maju opsi b — tidak ada lokus *idh* atau *wa-idh* pada rentang ini, tidak terpicu; lihat §4.5); C semua asbab TAHAN DRAF sampai verifikasi primer (TIDAK ADA klaim asbab formal baru pada rentang ini, tetapi TIGA butir nuzul TAHAN DRAF — lihat §5.8); F4 penilaian koordinator Juz 3 diterima, klausul f-ʾ-y MOOT (tidak ada lokus f-ʾ-y pada rentang ini); F5 F-334 DITERIMA sebagai temuan lab (temuan 1 jendela di 3:159 dicatat dengan nomor D sendiri dan DIADJUDIKASI koordinator 2026-12-01 sebagai pengecualian kutipan terjemahan + glos bersama — status F-334 TIDAK BERUBAH, lihat §5.4); E8 ujaran malaikat 3:47 tetap TERBUKA (1 hit "malaikat" di Hamka 3:159 diadjudikasi sebagai penegasan Nabi manusia, bukan penutup ujaran — lihat §5.7). **Muqaddimah Juz 4 (10.644 kar) sudah tercatat di dossier 3:91–95** (standar-korpus.md §11, catatan koordinator — cetakan Al-Azhar memulai Juz 4 pada 3:92, mushaf standar pada 3:93) — **dirujuk ulang di sini (§5.1.2), jangan hitung ganda**. **Metode yang berlaku:** strong-normalizer D-1472 kupas "?", ’/', ".", '"', "!" di ujung (berulang, bersama spasi); pemeriksaan E8 case-insensitive ("malaikat" DAN "Malaikat"). **Metode yang berlaku (diputuskan koordinator 2026-12-01): set pola pencarian asbab = 10 frasa** — "asbab", "sebab turun", "turun berkenaan dengan", "diturunkanlah ayat ini", "turunnya ayat", "sebab", "diturunkan", "turunlah ayat", "ayat ini turun", "turun ketika". Kesepuluh pola diterapkan pada rentang ini (§5.8); hit baru tetap diadjudikasi manual. Narasi implisit tanpa frasa "turun" dicatat sebagai narasi nuzul implisit, bukan klaim asbab formal; klaim kronologi ("mula-mula/pertama diturunkan tentang ...") dicatat sebagai klaim kronologi nuzul, TAHAN DRAF sampai verifikasi dari sumber tartīb al-nuzūl. **Pengecualian kutipan terjemahan F-334 (adjudikasi koordinator D-4214, dossier 3:136–140; ditegaskan D-4290, dossier 3:141–145 dan D-4363, dossier 3:146–150):** 8-gram bersama yang merupakan frasa terjemahan Kemenag atas ayat itu sendiri (kutipan/render ayat yang dipakai kedua tafsir) BUKAN sinyal peminjaman — dicatat dengan nomor D sendiri sebagai catatan metode, status F-334 TIDAK BERUBAH sepihak; adjudikasi diserahkan ke koordinator. **Preseden adjudikasi glos bersama (D-4454–D-4456, dossier 3:151–155, DIKUNCI):** 8-gram bersama yang terdiri dari (i) wording ayat dan/atau (ii) glos kanonis yang merupakan penjelasan baku atas unsur ayat — yang akan dipakai tafsir mana pun atas ayat yang sama dengan kata-kata yang hampir identik — adalah penjelasan konvergen, BUKAN sinyal peminjaman; sinyal peminjaman yang sejati memerlukan wording komentar yang distintif/idiosinkratis yang sama persis di luar wording ayat dan glos baku.

## §3 — Teks dan terjemahan

### §3.1 — Teks Arab (Tanzil, verbatim) dan hitungan token

Berkas Tanzil `hidden_files/tanzil/quran-uthmani-txt2.txt` terverifikasi SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (cocok) sebelum ekstraksi. Teks di bawah ini diekstrak programatis dari berkas itu, bukan disalin dari web (baris Arab disisipkan programatis dari berkas Tanzil; SHA-256 per ayat di bawah dihitung programatis dari berkas yang sama).

**3:156** — يَٰٓأَيُّهَا ٱلَّذِينَ ءَامَنُوا۟ لَا تَكُونُوا۟ كَٱلَّذِينَ كَفَرُوا۟ وَقَالُوا۟ لِإِخْوَٰنِهِمْ إِذَا ضَرَبُوا۟ فِى ٱلْأَرْضِ أَوْ كَانُوا۟ غُزًّى لَّوْ كَانُوا۟ عِندَنَا مَا مَاتُوا۟ وَمَا قُتِلُوا۟ لِيَجْعَلَ ٱللَّهُ ذَٰلِكَ حَسْرَةً فِى قُلُوبِهِمْ ۗ وَٱللَّهُ يُحْىِۦ وَيُمِيتُ ۗ وَٱللَّهُ بِمَا تَعْمَلُونَ بَصِيرٌ

**3:157** — وَلَئِن قُتِلْتُمْ فِى سَبِيلِ ٱللَّهِ أَوْ مُتُّمْ لَمَغْفِرَةٌ مِّنَ ٱللَّهِ وَرَحْمَةٌ خَيْرٌ مِّمَّا يَجْمَعُونَ

**3:158** — وَلَئِن مُّتُّمْ أَوْ قُتِلْتُمْ لَإِلَى ٱللَّهِ تُحْشَرُونَ

**3:159** — فَبِمَا رَحْمَةٍ مِّنَ ٱللَّهِ لِنتَ لَهُمْ ۖ وَلَوْ كُنتَ فَظًّا غَلِيظَ ٱلْقَلْبِ لَٱنفَضُّوا۟ مِنْ حَوْلِكَ ۖ فَٱعْفُ عَنْهُمْ وَٱسْتَغْفِرْ لَهُمْ وَشَاوِرْهُمْ فِى ٱلْأَمْرِ ۖ فَإِذَا عَزَمْتَ فَتَوَكَّلْ عَلَى ٱللَّهِ ۚ إِنَّ ٱللَّهَ يُحِبُّ ٱلْمُتَوَكِّلِينَ

**3:160** — إِن يَنصُرْكُمُ ٱللَّهُ فَلَا غَالِبَ لَكُمْ ۖ وَإِن يَخْذُلْكُمْ فَمَن ذَا ٱلَّذِى يَنصُرُكُم مِّنۢ بَعْدِهِۦ ۗ وَعَلَى ٱللَّهِ فَلْيَتَوَكَّلِ ٱلْمُؤْمِنُونَ

| Ayat | Token | Karakter | Byte | SHA-256 |
|---|---|---|---|---|
| 3:156 | 36 | 321 | 605 | `ad555870254393817c8ced9e9bd3704411522aa82b0517fb596323f95421aeed` |
| 3:157 | 14 | 116 | 219 | `d0efb463f12a0ee9896c782510e395902425c367cb815929c700be9797c7e798` |
| 3:158 | 7 | 60 | 114 | `f887f4d3521ef40e001294c820158df45037123d94b3de93e74c348ef7ae15f7` |
| 3:159 | 30 | 265 | 497 | `ee8242de033279250083431f82e4b63da8a00066a723e409574404f6e64dfa27` |
| 3:160 | 18 | 159 | 299 | `68d332ec0fd5ef04a9a31602fb64b46386e1b3d82a8750c9ba7f4c2b87322b71` |

**Total rentang: 105 token** (36 + 14 + 7 + 30 + 18). **Kumulatif Surah 3 s.d. 3:160 = 2.755 token** (2.650 s.d. 3:155 + 105). **Kumulatif Juz 4 s.d. 3:160 = 1.178 token** (1.073 s.d. 3:155 + 105). **Total lab = 8.871 token + 29 kata Fatihah** (8.766 + 105). 3:156 ayat terpanjang rentang ini (36 token, 321 kar); 3:158 ayat terpendek rentang ini (7 token, 60 kar). Tanda mandiri rentang ini: 3:156 — ۗ×2 (sesudah kata QAC #29, #32); 3:157 — tidak ada; 3:158 — tidak ada; 3:159 — ۖ×3 (sesudah kata QAC #6, #14, #21), ۚ×1 (sesudah kata QAC #26); 3:160 — ۖ×1 (sesudah kata QAC #6), ۗ×1 (sesudah kata QAC #14) — total 8 tanda mandiri.

| Ayat | QAC | Token spasi mentah Tanzil | Tanda mandiri (bukan token) | Selisih QAC vs naif |
|---|---|---|---|---|
| 3:156 | 36 | 38 | 2 (ۗ×2) | 0 |
| 3:157 | 14 | 14 | 0 | 0 |
| 3:158 | 7 | 7 | 0 | 0 |
| 3:159 | 30 | 34 | 4 (ۖ×3, ۚ×1) | 0 |
| 3:160 | 18 | 20 | 2 (ۖ×1, ۗ×1) | 0 |
| **Total** | **105** | **113** | **8** | **0** |

Selisih token spasi mentah (113) vs QAC (105) = 8, sepenuhnya dijelaskan 8 tanda mandiri. QAC = kata berjenis `word` pada array `words` Quran.com API v4 (36/14/7/30/18 — kata berjenis `end` di akhir tiap ayat dikeluarkan, konvensi yang sama seperti rentang sebelumnya); Bayna.co (tombol mentah 37/14/7/30/18, sesudah gabung *yā* + *ayyuhā* 36/14/7/30/18 — lihat §3.8; meta Bayna = hitungan tombol mentah). Hitung naif atas seluruh Surah 3 s.d. 3:160: 2.927 token spasi − 168 tanda mandiri − 4 kata basmalah 3:1 (D-2086) = **2.755** — cocok dengan kumulatif (dihitung ulang sesi ini dari berkas Tanzil).

### §3.2 — Syaddah, tatweel, dan codepoint khusus (Tanzil)

**Syaddah 32; dagger-alif 3; waslah 22; maddah 1; sukun bundar U+06DF 10; hamzah-di-atas U+0654 0; tatweel 0; U+06E2 1; U+06E6 2; U+06E5 0; U+06E7 0; U+06ED 0; tanwin fathatan 3, dammatan 4, kasratan 1; sukun U+0652 54.** Per ayat (nomor kata = penomoran QAC — diverifikasi programatis dari berkas Tanzil, `analisis-teks-3-156-160-posisi.json`):

- **3:156** — syaddah 8 (kata QAC #1, #2, #6, #16, #17, #25, #30, #33), dagger 3 (kata #1 `yāayyuhā`, #9 `li-ikhwānihim`, #26 `dhālika`), waslah 6 (kata #2, #6, #13, #25, #30, #33), maddah 1 (kata #1 `yāayyuhā`), sukun 11 (kata #9 ×2, #13 ×2, #14, #17, #24, #27, #29, #31, #35), **U+06DF 9 (kata #3, #5, #7, #8, #11, #15, #18, #21, #23)**, fathatan 2 (kata #16 `ghuzzan`, #27 `ḥasratan`), dammatan 1 (kata #36 `baṣīrun`), **U+06E6 1 (kata #31 `yuḥyī`)**.
- **3:157** — syaddah 6 (kata #5, #7, #9, #10, #13 ×2), waslah 2 (kata #5, #10), sukun 8 (kata #2 ×2, #6, #7, #8, #11, #12, #14), dammatan 3 (kata #8 `lamaghfiratun`, #11 `waraḥmatun`, #12 `khayrun`).
- **3:158** — syaddah 3 (kata #2 ×2, #6), waslah 1 (kata #6), sukun 5 (kata #2, #3, #4 ×2, #7).
- **3:159** — syaddah 10 (kata #3, #4, #9, #12, #24, #26, #27, #28, #29, #30), waslah 9 (kata #4, #11, #12, #15, #17, #21, #26, #28, #30), sukun 21 (kata #2, #6, #7, #11 ×2, #13, #14, #15, #16 ×2, #17 ×3, #18, #19 ×2, #21 ×2, #23, #24, #30), **U+06DF 1 (kata #12 `la-infaḍḍū`)**, fathatan 1 (kata #9 `faẓẓan`), kasratan 1 (kata #2 `raḥmatin`).
- **3:160** — syaddah 5 (kata #3, #11, #13, #16, #17), waslah 4 (kata #3, #11, #16, #18), sukun 9 (kata #2, #6, #8 ×3, #14, #17, #18 ×2), **U+06E2 1 (kata #13 `min`)**, **U+06E6 1 (kata #14 `baʿdihi`)**.

**Tidak ada codepoint baru vs Surah 2** (himpunan codepoint rentang ini ⊆ himpunan Surah 2 — diverifikasi programatis atas seluruh 6.236 baris Tanzil). U+06D5 di teks Tanzil rentang ini = 0; **U+06D5 = 0 di seluruh berkas Tanzil** (dihitung ulang sesi ini). **Kumulatif Surah 3 s.d. 3:160: U+06E2 NAIK 28 → 29** (3:160 kata #13 `min`); **U+06E6 NAIK 24 → 26** (3:156 kata #31 `yuḥyī`; 3:160 kata #14 `baʿdihi`); **dagger NAIK 339 → 342** (3:156 kata #1, #9, #26); **syaddah NAIK 858 → 890; waslah NAIK 579 → 601; maddah NAIK 180 → 181; U+06DF NAIK 143 → 153; sukun NAIK 1.242 → 1.296; U+06E5 tetap 22; U+06E7 tetap 6; U+06ED tetap 1; U+0654 tetap 29; tatweel tetap 35** (tidak satu pun yang berubah).

### §3.3 — Transliterasi Latin Bimas — TIDAK TERSEDIA

Medan `latin` API Bimas untuk 3:156–160 **tidak dapat diperoleh sesi ini**: live re-fetch GAGAL (D-4474) dan tidak ada payload tersimpan untuk ayat-ayat ini. **Tidak ada latin yang dikutip di berkas ini.** Jangan isi dari Quran.com atau dari ingatan. Perlu pembacaan langsung ulang (live browser) seperti D-2106.

### §3.4 — Terjemahan Kemenag Edisi Penyempurnaan 2019 — TIDAK TERSEDIA

Medan `translation` API Bimas untuk 3:156–160 **tidak dapat diperoleh sesi ini** (alasan yang sama, D-4474). **Tidak ada terjemahan 2019 yang dikutip di berkas ini — baik verbatim maupun parafrasa.** Perbandingan redaksi §3.7 di bawah ini hanya memuat R33 dan pra-2019; kolom 2019 dikosongkan dengan sengaja dan ditandai TIDAK TERSEDIA. Perlu pembacaan langsung ulang (live browser).

### §3.5 — Catatan kaki Bimas — TIDAK DIKETAHUI

Apakah ada catatan kaki Kemenag di 3:156–160 **tidak diketahui sesi ini** (Bimas tidak terbaca; tidak ada payload). **Jangan tulis "tidak ada catatan kaki"** — itu klaim yang belum terverifikasi. Nomor catatan kaki terakhir yang terverifikasi tetap **no. 86 (3:13)**.

### §3.6 — Terjemahan Inggris — Saheeh International (Quran.com API v4, resource 20)

#### QS 3:156

O you who have believed, do not be like those who disbelieved and said about their brothers when they traveled through the land or went out to fight, "If they had been with us, they would not have died or have been killed," so Allāh makes that [misconception] a regret within their hearts. And it is Allāh who gives life and causes death, and Allāh is Seeing of what you do.

#### QS 3:157

And if you are killed in the cause of Allāh or die - then forgiveness from Allāh and mercy are better than whatever they accumulate [in this world].

#### QS 3:158

And whether you die or are killed, unto Allāh you will be gathered.

#### QS 3:159

So by mercy from Allāh, [O Muḥammad], you were lenient with them. And if you had been rude [in speech] and harsh in heart, they would have disbanded from about you. So pardon them and ask forgiveness for them and consult them in the matter. And when you have decided, then rely upon Allāh. Indeed, Allāh loves those who rely [upon Him].

#### QS 3:160

If Allāh should aid you, no one can overcome you; but if He should forsake you, who is there that can aid you after Him? And upon Allāh let the believers rely.

`<sup>` pada Saheeh: **0 di kelima ayat**. Petik ganda `"` Saheeh: **2 di 3:156, 0 di ayat lain**. U+00AD (soft hyphen) = 0 pada kelima Saheeh (diperiksa atas payload JSON mentah).

### §3.7 — Perbandingan redaksi: 2019 (TIDAK TERSEDIA) vs Quran.com resource 33 vs pra-2019

Resource 33 (R33) adalah redaksi ketiga, bukan saksi 2019. Teks R33 diambil verbatim dari payload API Quran.com v4; pra-2019 dari AlQuranCloud edisi `id.indonesian`. **Kolom 2019 dikosongkan dengan sengaja (TIDAK TERSEDIA — D-4474).**

- **3:156** — 2019: TIDAK TERSEDIA. / R33: 'Wahai orang-orang yang beriman! Janganlah kamu seperti orang-orang kafir yang mengatakan kepada saudara-saudaranya apabila mereka mengadakan perjalanan di bumi atau berperang, "Sekiranya mereka tetap bersama kita, tentulah mereka tidak mati dan tidak terbunuh." (Dengan perkataan) yang demikian itu, karena Allah hendak menimbulkan rasa penyesalan di hati mereka. Allah menghidupkan dan mematikan, dan Allah Maha Melihat apa yang kamu kerjakan.' / pra-2019: 'Hai orang-orang yang beriman, janganlah kamu seperti orang-orang kafir (orang-orang munafik) itu, yang mengatakan kepada saudara-saudara mereka apabila mereka mengadakan perjalanan di muka bumi atau mereka berperang: "Kalau mereka tetap bersama-sama kita tentulah mereka tidak mati dan tidak dibunuh". Akibat (dari perkataan dan keyakinan mereka) yang demikian itu, Allah menimbulkan rasa penyesalan yang sangat di dalam hati mereka. Allah menghidupkan dan mematikan. Dan Allah melihat apa yang kamu kerjakan.'
- **3:157** — 2019: TIDAK TERSEDIA. / R33: 'Dan sungguh, sekiranya kamu gugur di jalan Allah atau mati,<sup foot_note=135110>1</sup> sungguh, pastilah ampunan Allah dan rahmat-Nya lebih baik (bagimu) daripada apa (harta rampasan) yang mereka kumpulkan.' / pra-2019: 'Dan sungguh kalau kamu gugur di jalan Allah atau meninggal, tentulah ampunan Allah dan rahmat-Nya lebih baik (bagimu) dari harta rampasan yang mereka kumpulkan.'
- **3:158** — 2019: TIDAK TERSEDIA. / R33: 'Dan sungguh, sekiranya kamu mati atau gugur, pastilah kepada Allah kamu dikumpulkan.' / pra-2019: 'Dan sungguh jika kamu meninggal atau gugur, tentulah kepada Allah saja kamu dikumpulkan.'
- **3:159** — 2019: TIDAK TERSEDIA. / R33: 'Maka berkat rahmat Allah engkau (Muhammad) berlaku lemah lembut terhadap mereka. Sekiranya engkau bersikap keras dan berhati kasar, tentulah mereka menjauhkan diri dari sekitarmu. Karena itu maafkanlah mereka dan mohonkanlah ampunan untuk mereka, dan bermusyawarahlah dengan mereka dalam urusan itu.<sup foot_note=135111>1</sup> Kemudian, apabila engkau telah membulatkan tekad, maka bertawakallah kepada Allah. Sungguh, Allah mencintai orang yang bertawakal.' / pra-2019: 'Maka disebabkan rahmat dari Allah-lah kamu berlaku lemah lembut terhadap mereka. Sekiranya kamu bersikap keras lagi berhati kasar, tentulah mereka menjauhkan diri dari sekelilingmu. Karena itu maafkanlah mereka, mohonkanlah ampun bagi mereka, dan bermusyawaratlah dengan mereka dalam urusan itu. Kemudian apabila kamu telah membulatkan tekad, maka bertawakkallah kepada Allah. Sesungguhnya Allah menyukai orang-orang yang bertawakkal kepada-Nya.'
- **3:160** — 2019: TIDAK TERSEDIA. / R33: 'Jika Allah menolong kamu, maka tidak ada yang dapat mengalahkanmu, tetapi jika Allah membiarkan kamu (tidak memberi pertolongan), maka siapa yang dapat menolongmu setelah itu? Karena itu, hendaklah kepada Allah saja orang-orang mukmin bertawakal.' / pra-2019: 'Jika Allah menolong kamu, maka tak adalah orang yang dapat mengalahkan kamu; jika Allah membiarkan kamu (tidak memberi pertolongan), maka siapakah gerangan yang dapat menolong kamu (selain) dari Allah sesudah itu? Karena itu hendaklah kepada Allah saja orang-orang mukmin bertawakkal.'

Penanda catatan kaki inline R33: **3:156 = 0, 3:157 = 1, 3:158 = 0, 3:159 = 1, 3:160 = 0**. Petik ganda `"` R33: **2 di 3:156, 0 di ayat lain**; pra-2019: **2 di 3:156, 0 di ayat lain**. U+00AD = 0 di semua teks R33 dan pra-2019 rentang ini (diperiksa dari JSON mentah — tidak perlu pembersihan). Catatan redaksi lain: R33 3:156 memakai "Wahai orang-orang yang beriman!" + "mengatakan kepada saudara-saudaranya" + "apabila mereka mengadakan perjalanan di bumi atau berperang" + "(Dengan perkataan) yang demikian itu, karena Allah hendak menimbulkan rasa penyesalan di hati mereka" + "Allah Maha Melihat apa yang kamu kerjakan" (pra-2019: "Hai orang-orang yang beriman," + "orang-orang kafir (orang-orang munafik) itu" + "mengatakan kepada saudara-saudara mereka" + "apabila mereka mengadakan perjalanan di muka bumi atau mereka berperang" + "Kalau mereka tetap bersama-sama kita" + "Akibat (dari perkataan dan keyakinan mereka) yang demikian itu, Allah menimbulkan rasa penyesalan yang sangat di dalam hati mereka" + "Dan Allah melihat apa yang kamu kerjakan"); R33 3:157 memakai "Dan sungguh, sekiranya kamu gugur di jalan Allah atau mati," + "sungguh, pastilah ampunan Allah dan rahmat-Nya lebih baik (bagimu) daripada apa (harta rampasan) yang mereka kumpulkan" (pra-2019: "Dan sungguh kalau kamu gugur di jalan Allah atau meninggal, tentulah ampunan Allah dan rahmat-Nya lebih baik (bagimu) dari harta rampasan yang mereka kumpulkan" — tanpa "sungguh, pastilah" dan tanpa "apa"); R33 3:158 memakai "Dan sungguh, sekiranya kamu mati atau gugur, pastilah kepada Allah kamu dikumpulkan" (pra-2019: "Dan sungguh jika kamu meninggal atau gugur, tentulah kepada Allah saja kamu dikumpulkan"); R33 3:159 memakai "Maka berkat rahmat Allah engkau (Muhammad) berlaku lemah lembut" + "Sekiranya engkau bersikap keras dan berhati kasar" + "tentulah mereka menjauhkan diri dari sekitarmu" + "Karena itu maafkanlah mereka dan mohonkanlah ampunan untuk mereka, dan bermusyawarahlah dengan mereka dalam urusan itu" + "Kemudian, apabila engkau telah membulatkan tekad, maka bertawakallah kepada Allah. Sungguh, Allah mencintai orang yang bertawakal" (pra-2019: "Maka disebabkan rahmat dari Allah-lah kamu berlaku lemah lembut" tanpa "(Muhammad)" + "Sekiranya kamu bersikap keras lagi berhati kasar" + "tentulah mereka menjauhkan diri dari sekelilingmu" + "Karena itu maafkanlah mereka, mohonkanlah ampun bagi mereka, dan bermusyawaratlah dengan mereka dalam urusan itu" + "Kemudian apabila kamu telah membulatkan tekad, maka bertawakkallah kepada Allah. Sesungguhnya Allah menyukai orang-orang yang bertawakkal kepada-Nya" — pra-2019 memakai **"bermusyawaratlah"** (satu *h*, bukan "bermusyawarahlah") dan **"bertwakkal"** (satu *a*, bukan "bertawakkal")); R33 3:160 memakai "Jika Allah menolong kamu, maka tidak ada yang dapat mengalahkanmu" + "tetapi jika Allah membiarkan kamu (tidak memberi pertolongan), maka siapa yang dapat menolongmu setelah itu?" + "Karena itu, hendaklah kepada Allah saja orang-orang mukmin bertawakal" (pra-2019: "Jika Allah menolong kamu, maka tak adalah orang yang dapat mengalahkan kamu" + "jika Allah membiarkan kamu (tidak memberi pertolongan), maka siapakah gerangan yang dapat menolong kamu (selain) dari Allah sesudah itu?" + "Karena itu hendaklah kepada Allah saja orang-orang mukmin bertawakkal").

### §3.8 — Quran.com API v4 dan Bayna.co

#### (a) Quran.com `text_uthmani` (teks Arab)

| Ayat | Tanzil (kar) | QC (kar) | Sama strict? | Tatweel QC di atas Tanzil | Catatan |
|---|---|---|---|---|---|
| 3:156 | 321 | 322 | TIDAK | kata #1 | 1 tatweel tambahan; QC total 1 vs Tanzil 0 |
| 3:157 | 116 | 116 | YA | — | identik |
| 3:158 | 60 | 60 | YA | — | identik |
| 3:159 | 265 | 265 | YA | — | identik |
| 3:160 | 159 | 159 | YA | — | identik |
| **Total** | **921** | **922** | **4/5 strict; 5/5 sesudah strip tatweel** | **1** | QC total tatweel 1 vs Tanzil 0 |

Perbandingan ketat (`strip tatweel`): 3:156 = 1 tatweel; 3:157–3:160 = 0. Seri Surah 3 hingga 3:160: 39/155 (35/150 + 4/5). Selain tatweel itu byte-identik (diperiksa dari JSON mentah, kata-per-kata). Waqf Quran.com = Tanzil 5/5. `words` array `word` counts = QAC 36/14/7/30/18.

**Analisis tatweel Quran.com vs Tanzil (per kata, dari JSON mentah — `text_uthmani` tingkat ayat vs Tanzil):**

- **3:156** — QC tatweel 1 vs Tanzil 0 (tambahan 1: kata #1 `yāayyuhā` QC `يَـٰٓأَيُّهَا` — tatweel 1× sebelum dagger-alif).

**Pola:** satu-satunya tatweel tambahan QC jatuh pada kata yang mengandung dagger-alif (U+0670) — konsisten dengan pola rentang-rentang sebelumnya (QC menyisipkan tatweel sebelum dagger-alif).

#### (b) AlQuranCloud `quran-uthmani` (teks Arab)

| Ayat | Sama strict? | Selisih vs Tanzil |
|---|---|---|
| 3:156 | TIDAK | **U+06ED ×3** (kata #16 `ghuzzan`, #27 `ḥasratan`, #36 `baṣīrun` — U+06ED sesudah fatḥatan) |
| 3:157 | TIDAK | **U+06ED ×2** (kata #8 `lamaghfiratun`, #12 `khayrun` — U+06ED sesudah ḍammatan) |
| 3:158 | YA | identik |
| 3:159 | TIDAK | **U+06E2 ×1** (kata #2 `raḥmatin` — U+06E2 sesudah kasratan) |
| 3:160 | YA | identik |

**AlQuranCloud `quran-uthmani` 2/5** (3:158 dan 3:160 identik). Waqf AQC = Tanzil 5/5. **Pola AQC rentang ini — tambahan U+06ED ×5** (3 sesudah fatḥatan: 3:156 #16, #27, #36; 2 sesudah ḍammatan: 3:157 #8, #12) **+ U+06E2 ×1** (sesudah kasratan: 3:159 #2). **TIDAK ada pola penghapusan** (buang tatweel + ganti U+0654 dengan hamzah polos) pada rentang ini — berbeda dengan 3:151–155 (kejadian ketiga pola itu di 3:152 kata #28).

#### (c) Bayna.co — 37/14/7/30/18

Tombol mentah: 3:156 = 37, 3:157 = 14, 3:158 = 7, 3:159 = 30, 3:160 = 18. **Sesudah gabung *yā* + *ayyuhā*, 3:156 = 36 = QAC 5/5** (meta Bayna = hitungan tombol mentah, 37 untuk 3:156). **0 `data-r` mismatch vs QAC**; **0 Bayna-r pada lokus tanpa-akar QAC**. Waqf Bayna = Tanzil 5/5.

#### (d) Saheeh International — per ayat

| Ayat | Karakter | `<sup>` | Petik `"` | U+00AD |
|---|---|---|---|---|
| 3:156 | 374 | 0 | 2 | 0 |
| 3:157 | 148 | 0 | 0 | 0 |
| 3:158 | 67 | 0 | 0 | 0 |
| 3:159 | 336 | 0 | 0 | 0 |
| 3:160 | 159 | 0 | 0 | 0 |

#### (e) Quran.com resource 33 (R33) — per ayat

| Ayat | Karakter | `<sup>` | Petik `"` | U+00AD |
|---|---|---|---|---|
| 3:156 | 444 | 0 | 2 | 0 |
| 3:157 | 208 | 1 | 0 | 0 |
| 3:158 | 84 | 0 | 0 | 0 |
| 3:159 | 459 | 1 | 0 | 0 |
| 3:160 | 246 | 0 | 0 | 0 |

#### (f) Pra-2019 (AlQuranCloud `id.indonesian`) — per ayat

| Ayat | Karakter | `<sup>` | Petik `"` | U+00AD |
|---|---|---|---|---|
| 3:156 | 509 | 0 | 2 | 0 |
| 3:157 | 160 | 0 | 0 | 0 |
| 3:158 | 88 | 0 | 0 | 0 |
| 3:159 | 445 | 0 | 0 | 0 |
| 3:160 | 284 | 0 | 0 | 0 |

#### (g) Batas mushaf

| Batas | Ayat dibuka | Status rentang ini |
|---|---|---|
| Halaman | **71 (dibuka 3:158)** | **BARU** (QC `page_number` + AQC `page` sepakat: 70 untuk 3:156–157, 71 untuk 3:158–160; rentang sebelumnya halaman 70) |
| Rukuk | **58 (dibuka 3:156)** | **BARU** (QC `ruku_number` + AQC `ruku` sepakat: 58 untuk 3:156–160; rentang sebelumnya rukuk 57) |
| Rubʿ | 28 (dibuka 3:153) | berlanjut (QC `rub_el_hizb_number` + AQC `hizbQuarter` sepakat: 28 untuk 3:156–160) |
| Juz | 4 (dibuka 3:93) | berlanjut |
| Hizb | 7 | berlanjut |

**Waqf kumulatif Tanzil s.d. 3:160 = 658** (ۖ212/ۗ179/ۚ226/ۙ6/ۘ4/ۛ4/۞27; delta rentang ini ۖ+4, ۗ+3, ۚ+1). **Surah 3 saja s.d. 3:160 = 168** (ۖ51/ۗ62/ۚ47/۞8).

## §4 — Morfologi dan anotasi

### §4.1 — Tabel morfologi

| Lokus | Kata | Morfologi (QAC) | Akar | Lema | Kelas | Catatan |
|---|---|---|---|---|---|---|
| 3:156:1 | yāayyuhā | VOC+N | — | — | fungsi | VOC + N satu kata QAC (*yāayyuhā*); Bayna 2 tombol digabung — fungsi |
| 3:156:2 | alladhīna | REL | — | — | fungsi |  |
| 3:156:3 | āmanū | V+PRON | ʾ-m-n | āmana | berkonten (T) | lema 1 dari 2 (lihat §4.2) |
| 3:156:4 | lā | PRO | — | — | fungsi |  |
| 3:156:5 | takūnū | V+PRON | k-w-n | kāna | berkonten (T) |  |
| 3:156:6 | ka-alladhīna | P+REL | — | — | fungsi |  |
| 3:156:7 | kafarū | V+PRON | k-f-r | kafara | berkonten (T) |  |
| 3:156:8 | waqālū | CONJ+V+PRON | q-w-l | qāla | berkonten (T) |  |
| 3:156:9 | li-ikh'wānihim | P+N+PRON | ʾ-kh-w | akh | berkonten (T) |  |
| 3:156:10 | idhā | T | — | — | fungsi | **saksi 102 (DIKUNCI koordinator 2026-12-01)** (*idhā*, T tanpa akar — lihat §4.5, §9.2) |
| 3:156:11 | ḍarabū | V+PRON | ḍ-r-b | ḍaraba | berkonten (T) |  |
| 3:156:12 | fī | P | — | — | fungsi |  |
| 3:156:13 | l-arḍi | N | ʾ-r-ḍ | arḍ | berkonten (T) |  |
| 3:156:14 | aw | CONJ | — | — | fungsi |  |
| 3:156:15 | kānū | V+PRON | k-w-n | kāna | berkonten (T) |  |
| 3:156:16 | ghuzzan | N | gh-z-w | ghāzin | berkonten (T) | lema *ghāzin* (partisip aktif bentuk I; *ghuzzan* jamak dari *ghāzin*) — lihat §4.6 |
| 3:156:17 | law | COND | — | — | fungsi |  |
| 3:156:18 | kānū | V+PRON | k-w-n | kāna | berkonten (T) |  |
| 3:156:19 | ʿindanā | LOC+PRON | ʿ-n-d | ʿinda | berkonten (T) | **saksi 101 (DIKUNCI koordinator 2026-12-01)** (*ʿindanā*, LOC berakar ʿ-n-d — lihat §4.5, §9.2) |
| 3:156:20 | mā | NEG | — | — | fungsi |  |
| 3:156:21 | mātū | V+PRON | m-w-t | māta | berkonten (T) | lema 1 dari 2 (lihat §4.2) |
| 3:156:22 | wamā | CONJ+NEG | — | — | fungsi |  |
| 3:156:23 | qutilū | V+PRON | q-t-l | qatala | berkonten (T) | pasif → lema aktif *qatala* (preseden 3:144:13) |
| 3:156:24 | liyajʿala | PRP+V | j-ʿ-l | jaʿala | berkonten (T) |  |
| 3:156:25 | l-lahu | PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:156:26 | dhālika | DEM | — | — | fungsi |  |
| 3:156:27 | ḥasratan | N | ḥ-s-r | ḥasra | berkonten (T) |  |
| 3:156:28 | fī | P | — | — | fungsi |  |
| 3:156:29 | qulūbihim | N+PRON | q-l-b | qalb | berkonten (T) |  |
| 3:156:30 | wal-lahu | REM+PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:156:31 | yuḥ'yī | V | ḥ-y-y | aḥyā | berkonten (T) |  |
| 3:156:32 | wayumītu | CONJ+V | m-w-t | amāta | berkonten (T) | lema 2 dari 2 (lihat §4.2) |
| 3:156:33 | wal-lahu | CONJ+PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:156:34 | bimā | P+REL | — | — | fungsi |  |
| 3:156:35 | taʿmalūna | V+PRON | ʿ-m-l | ʿamila | berkonten (T) |  |
| 3:156:36 | baṣīrun | N | b-ṣ-r | baṣīr | berkonten (T) |  |
| 3:157:1 | wala-in | REM+EMPH+COND | — | — | fungsi |  |
| 3:157:2 | qutil'tum | V+PRON | q-t-l | qatala | berkonten (T) | pasif → lema aktif *qatala* (preseden 3:144:13) |
| 3:157:3 | fī | P | — | — | fungsi |  |
| 3:157:4 | sabīli | N | s-b-l | sabīl | berkonten (T) |  |
| 3:157:5 | l-lahi | PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:157:6 | aw | CONJ | — | — | fungsi |  |
| 3:157:7 | muttum | V+PRON | m-w-t | māta | berkonten (T) |  |
| 3:157:8 | lamaghfiratun | EMPH+N | gh-f-r | maghfirah | berkonten (T) | lema 1 dari 2 (lihat §4.2) |
| 3:157:9 | mina | P | — | — | fungsi |  |
| 3:157:10 | l-lahi | PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:157:11 | waraḥmatun | CONJ+N | r-ḥ-m | raḥma | berkonten (T) |  |
| 3:157:12 | khayrun | N | kh-y-r | khayr | berkonten (T) |  |
| 3:157:13 | mimmā | P+REL | — | — | fungsi |  |
| 3:157:14 | yajmaʿūna | V+PRON | j-m-ʿ | jamaʿa | berkonten (T) |  |
| 3:158:1 | wala-in | CONJ+EMPH+COND | — | — | fungsi |  |
| 3:158:2 | muttum | V+PRON | m-w-t | māta | berkonten (T) |  |
| 3:158:3 | aw | CONJ | — | — | fungsi |  |
| 3:158:4 | qutil'tum | V+PRON | q-t-l | qatala | berkonten (T) | pasif → lema aktif *qatala* (preseden 3:144:13) |
| 3:158:5 | la-ilā | EMPH+P | — | — | fungsi |  |
| 3:158:6 | l-lahi | PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:158:7 | tuḥ'sharūna | V+PRON | ḥ-sh-r | ḥashara | berkonten (T) | pasif → lema aktif *ḥashara* |
| 3:159:1 | fabimā | REM+P+SUP | — | — | fungsi |  |
| 3:159:2 | raḥmatin | N | r-ḥ-m | raḥma | berkonten (T) |  |
| 3:159:3 | mina | P | — | — | fungsi |  |
| 3:159:4 | l-lahi | PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:159:5 | linta | V+PRON | l-y-n | lāna | berkonten (T) | pasif → lema aktif *lāna* |
| 3:159:6 | lahum | P+PRON | — | — | fungsi |  |
| 3:159:7 | walaw | REM+COND | — | — | fungsi |  |
| 3:159:8 | kunta | V+PRON | k-w-n | kāna | berkonten (T) |  |
| 3:159:9 | faẓẓan | N | f-ẓ-ẓ | faẓẓ | berkonten (T) | **akar BARU** |
| 3:159:10 | ghalīẓa | N | gh-l-ẓ | ghalīẓ | berkonten (T) | **akar BARU** |
| 3:159:11 | l-qalbi | N | q-l-b | qalb | berkonten (T) |  |
| 3:159:12 | la-infaḍḍū | EMPH+V+PRON | f-ḍ-ḍ | infaḍḍa | berkonten (T) |  |
| 3:159:13 | min | P | — | — | fungsi |  |
| 3:159:14 | ḥawlika | N+PRON | ḥ-w-l | ḥawl | berkonten (T) |  |
| 3:159:15 | fa-uʿ'fu | REM+V | ʿ-f-w | ʿafā | berkonten (T) |  |
| 3:159:16 | ʿanhum | P+PRON | — | — | fungsi |  |
| 3:159:17 | wa-is'taghfir | CONJ+V | gh-f-r | istaghfara | berkonten (T) | lema 2 dari 2 (lihat §4.2) |
| 3:159:18 | lahum | P+PRON | — | — | fungsi |  |
| 3:159:19 | washāwir'hum | CONJ+V+PRON | sh-w-r | shāwara | berkonten (T) |  |
| 3:159:20 | fī | P | — | — | fungsi |  |
| 3:159:21 | l-amri | N | ʾ-m-r | amr | berkonten (T) |  |
| 3:159:22 | fa-idhā | REM+T | — | — | fungsi | **saksi 103 (DIKUNCI koordinator 2026-12-01)** (*fa-idhā*, T tanpa akar; preseden *fa-idhā* saksi 49 — lihat §4.5, §9.2) |
| 3:159:23 | ʿazamta | V+PRON | ʿ-z-m | ʿazama | berkonten (T) |  |
| 3:159:24 | fatawakkal | RSLT+V | w-k-l | tawakkala | berkonten (T) | lema 1 dari 2 (lihat §4.2) |
| 3:159:25 | ʿalā | P | — | — | fungsi |  |
| 3:159:26 | l-lahi | PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:159:27 | inna | ACC | — | — | fungsi |  |
| 3:159:28 | l-laha | PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:159:29 | yuḥibbu | V | ḥ-b-b | aḥabba | berkonten (T) |  |
| 3:159:30 | l-mutawakilīna | N | w-k-l | mutawakkil | berkonten (T) | lema 2 dari 2 (lihat §4.2) |
| 3:160:1 | in | COND | — | — | fungsi |  |
| 3:160:2 | yanṣur'kumu | V+PRON | n-ṣ-r | naṣara | berkonten (T) |  |
| 3:160:3 | l-lahu | PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:160:4 | falā | RSLT+NEG | — | — | fungsi |  |
| 3:160:5 | ghāliba | N | gh-l-b | ghālib | berkonten (T) |  |
| 3:160:6 | lakum | P+PRON | — | — | fungsi |  |
| 3:160:7 | wa-in | CONJ+COND | — | — | fungsi |  |
| 3:160:8 | yakhdhul'kum | V+PRON | kh-dh-l | khadhala | berkonten (T) | **akar BARU** |
| 3:160:9 | faman | RSLT+INTG | — | — | fungsi |  |
| 3:160:10 | dhā | DEM | — | — | fungsi |  |
| 3:160:11 | alladhī | REL | — | — | fungsi |  |
| 3:160:12 | yanṣurukum | V+PRON | n-ṣ-r | naṣara | berkonten (T) |  |
| 3:160:13 | min | P | — | — | fungsi |  |
| 3:160:14 | baʿdihi | N+PRON | b-ʿ-d | baʿd | berkonten (T) |  |
| 3:160:15 | waʿalā | REM+P | — | — | fungsi |  |
| 3:160:16 | l-lahi | PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:160:17 | falyatawakkali | REM+IMPV+V | w-k-l | tawakkala | berkonten (T) |  |
| 3:160:18 | l-mu'minūna | N | ʾ-m-n | muʾmin | berkonten (T) | lema 2 dari 2 (lihat §4.2) |

Transliterasi per lokus menurut QAC; transliterasi lengkap ada di `parse-qac-3-156-160.txt` dan `morph-rows-3-156-160.json`. Tabel di atas dibangun programatis dari `morph-rows-3-156-160.json` (`gen-tabel-4-1-3-156-160.py`): transliterasi = token pertama tokenline QAC; kode morfologi = singkatan POS QAC dari tokenline; akar = akar QAC; lema = bentuk sitasi lab.

### §4.2 — Komposisi dan status

- **Total: 105 lokus = 64 berkonten + 41 fungsi + 0 nama diri.** Berkonten: 53 TERVALIDASI + 11 DRAF (semuanya ʾ-l-h: 3:156:25, 3:156:30, 3:156:33, 3:157:5, 3:157:10, 3:158:6, 3:159:4, 3:159:26, 3:159:28, 3:160:3, 3:160:16). Per ayat: 3:156 — 23 berkonten (20 T + 3 D) + 13 fungsi; 3:157 — 9 berkonten (7 T + 2 D) + 5 fungsi; 3:158 — 4 berkonten (3 T + 1 D) + 3 fungsi; 3:159 — 19 berkonten (16 T + 3 D) + 11 fungsi; 3:160 — 9 berkonten (7 T + 2 D) + 9 fungsi.
- **39 akar berkonten berbeda, 43 lema** — 4 akar berlema 2 pada rentang ini (ʾ-m-n: *āmana* 3:156:3, *muʾmin* 3:160:18; m-w-t: *māta* 3:156:21, 3:157:7, 3:158:2, *amāta* 3:156:32; gh-f-r: *maghfirah* 3:157:8, *istaghfara* 3:159:17; w-k-l: *tawakkala* 3:159:24, 3:160:17, *mutawakkil* 3:159:30). Urutan kemunculan pertama: ʾ-m-n *āmana*, k-w-n *kāna*, k-f-r *kafara*, q-w-l *qāla*, ʾ-kh-w *akh*, ḍ-r-b *ḍaraba*, ʾ-r-ḍ *arḍ*, gh-z-w *ghāzin* (BARU), ʿ-n-d *ʿinda*, m-w-t *māta*, q-t-l *qatala*, j-ʿ-l *jaʿala*, ʾ-l-h *Allāh* (D), ḥ-s-r *ḥasra*, q-l-b *qalb*, ḥ-y-y *aḥyā*, m-w-t *amāta* (lema 2), b-ṣ-r *baṣīr*, ʿ-m-l *ʿamila*, s-b-l *sabīl*, gh-f-r *maghfirah*, r-ḥ-m *raḥma*, kh-y-r *khayr*, j-m-ʿ *jamaʿa*, ḥ-sh-r *ḥashara*, r-ḥ-m *raḥma* (sudah), l-y-n *lāna* (BARU), f-ẓ-ẓ *faẓẓ* (BARU), gh-l-ẓ *ghalīẓ* (BARU), f-ḍ-ḍ *infaḍḍa*, ḥ-w-l *ḥawl*, ʿ-f-w *ʿafā*, gh-f-r *istaghfara* (lema 2), sh-w-r *shāwara*, ʾ-m-r *amr*, ʿ-z-m *ʿazama*, w-k-l *tawakkala*, ḥ-b-b *aḥabba*, w-k-l *mutawakkil* (lema 2), n-ṣ-r *naṣara*, gh-l-b *ghālib*, kh-dh-l *khadhala* (BARU), b-ʿ-d *baʿd*, ʾ-m-n *muʾmin* (lema 2).
- **Nama diri: 0** pada rentang ini.
- **Akar DRAF (11 lokus, 1 akar): ʾ-l-h ×11** — 3:156:25, 3:156:30, 3:156:33, 3:157:5, 3:157:10, 3:158:6, 3:159:4, 3:159:26, 3:159:28, 3:160:3, 3:160:16 (A1, TAHAN DRAF).
- **Koreksi pencatatan (D-4509):** hitungan awal sesi ini — 10 lokus DRAF — **dikoreksi** saat pembangunan tabel §4.1 dari `morph-rows-3-156-160.json`. *l-lahi* 3:159:4 adalah lokus berkonten DRAF di bawah ʾ-l-h (A1), bukan TERVALIDASI — sehingga lokus DRAF menjadi **11** dan komposisi menjadi **64 berkonten (53 T + 11 D) + 41 fungsi**. Koreksi ini bersifat pencatatan atas data yang sama, bukan perubahan klasifikasi; koordinator diminta mencatatnya (§9.1 butir 12).

### §4.3 — Akar baru

**LIMA akar baru pada rentang ini** (pola eksak `| akar |` atas 628 berkas `.md` di `hidden_files` = 0 hit; verifikasi jalur 2/3 — pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat §4.7):

| Akar | Lema | Lokus pertama | Jumlah kejadian di Tanzil | Bukti (QAC + Tanzil-wide) |
|---|---|---|---|---|
| f-ẓ-ẓ | faẓẓ | 3:159:9 | 1 tulen | hanya 3:159:9 di seluruh Tanzil — lihat §4.7 |
| gh-l-ẓ | ghalīẓ | 3:159:10 | 13 tulen | QAC-verif 9:73:6 *waghluz*, 48:29:36 *fastaghlaz* tulen — lihat §4.7 |
| gh-z-w | ghāzin | 3:156:16 | 1 tulen | hanya satu kata ber-غز di seluruh Qur'an (3:156:16 *ghuzzan*); FP 83:30:4 = gh-m-z — lihat §4.7 |
| kh-dh-l | khadhala | 3:160:8 | 3 tulen | QAC-verif 17:22:9 *makhdhūlan*, 25:29:11 *khadhūlan* tulen — lihat §4.7 |
| l-y-n | lāna | 3:159:5 | 4 tulen | QAC-verif 20:44:4 *layyinan*, 39:23:15 *talīnu*, 59:5:4 *līnah* tulen — lihat §4.7 |

**Total akar lab NAIK 549 → 554 (544 TERVALIDASI, 10 DRAF) bila dikunci koordinator.** Daftar 10 DRAF lab TIDAK berubah. Akar-akar baru diusulkan TERVALIDASI (§9 butir 1) — klasifikasi QAC di lokus pertama terverifikasi, dan klasifikasi Tanzil-wide kata-per-kata memakai morfologi QAC (lihat §4.7).

### §4.4 — Akar yang sudah ada

34 dari 39 akar rentang ini sudah ada di lab (pola eksak `| akar |` atas 628 berkas `.md` = ≥1 hit, tidak dihitung ulang; hitungan di bawah tidak termasuk tabel §4.1 rentang ini sendiri): ʾ-m-n (293), k-w-n (310), k-f-r (214), q-w-l (455), ʾ-kh-w (10), ḍ-r-b (20), ʾ-r-ḍ (75), ʿ-n-d (109), m-w-t (80), q-t-l (97), j-ʿ-l (53), ʾ-l-h (699), ḥ-s-r (3), q-l-b (63), ḥ-y-y (80), b-ṣ-r (36), ʿ-m-l (110), s-b-l (59), gh-f-r (74), r-ḥ-m (86), kh-y-r (101), j-m-ʿ (28), ḥ-sh-r (11), sh-w-r (6), ʾ-m-r (71), ʿ-z-m (10), w-k-l (3), ḥ-b-b (69), n-ṣ-r (72), gh-l-b (8), b-ʿ-d (136), f-ḍ-ḍ (2), ḥ-w-l (11), ʿ-f-w (32) — seluruhnya TERVALIDASI (kecuali ʾ-l-h — DRAF warisan). Hit terkecil yang HIT: f-ḍ-ḍ 2, ḥ-s-r 3, w-k-l 3 — pencatatan akar lab yang sah, bukan akar baru.

### §4.5 — Saksi ẓarf: TIGA saksi baru DIKUNCI (101, 102, 103)

| Lokus | Bentuk | Label QAC | Akar | Perlakuan |
|---|---|---|---|---|
| 3:156:10 | *idhā* | T | — (tanpa akar) | **saksi 102 (DIKUNCI)** — lihat bawah |
| 3:156:19 | *ʿindanā* | LOC+PRON | ʿ-n-d | **saksi 101 (DIKUNCI)** — lihat bawah |
| 3:159:22 | *fa-idhā* | REM+T | — (tanpa akar) | **saksi 103 (DIKUNCI)** — lihat bawah |

**Alasan:** *ʿindanā* 3:156:19 (LOC, berakar ʿ-n-d) adalah lokus ẓarf makan yang berkonten (T) — seperti *yawma* 3:155:5 = saksi 100 (DIKUNCI) — dan dinomori tersendiri sebagai **saksi 101 (DIKUNCI)** (penomoran per-lokus B2; preseden saksi ʿinda 76/77/82 — saksi ʿinda TIDAK dikonsolidasi, §11 B2). *idhā* 3:156:10 (T, tanpa akar) adalah kata yang berbeda dari *idh* — penomoran per lokus (B2; preseden saksi 9 *wa-idhā* 2:117:4, 26 *idhā* 2:156:2, 96/97 *wa-idhā* 3:119:9/13, 98 *idhā* 3:135:2, 99 *idhā* 3:152:9) → **saksi 102 (DIKUNCI)**. *fa-idhā* 3:159:22 (REM+T, tanpa akar) → **saksi 103 (DIKUNCI)** (preseden *fa-idhā* saksi 49, 2:196:34). Tidak ada lokus *idh* atau *wa-idh* pada rentang ini — aturan maju D-1509/B5 tidak terpicu. **Saksi bebas berikutnya: 104.**

### §4.6 — Catatan akar dan nama diri

- **ʾ-l-h — sebelas lokus DRAF** (3:156:25, 3:156:30, 3:156:33, 3:157:5, 3:157:10, 3:158:6, 3:159:4, 3:159:26, 3:159:28, 3:160:3, 3:160:16) — TAHAN DRAF sesuai A1 (D-4491).
- **ʾ-m-n — dua lema** (D-4504): *āmana* (fiʿil bentuk IV, 3:156:3) dan *muʾmin* (partisip aktif bentuk IV, 3:160:18) — satu akar, dua lema (preseden w-q-y *ittaqā*/*muttaqī*, dossier 3:131–135).
- **m-w-t — dua lema** (D-4505): *māta* (fiʿil bentuk I, 3:156:21, 3:157:7, 3:158:2) dan *amāta* (fiʿil bentuk IV, 3:156:32 *wayumītu*) — satu akar, dua lema.
- **gh-f-r — dua lema** (D-4506): *maghfirah* (nomina, 3:157:8) dan *istaghfara* (fiʿil bentuk X, 3:159:17) — satu akar, dua lema (preseden gh-f-r tiga lema *maghfirah*/*istaghfara*/*ghafara*, dossier 3:131–135).
- **w-k-l — dua lema** (D-4507): *tawakkala* (fiʿil bentuk V, 3:159:24, 3:160:17) dan *mutawakkil* (partisip aktif bentuk V, 3:159:30) — satu akar, dua lema (preseden w-q-y *ittaqā*/*muttaqī*; w-k-l sudah ada di lab dari 3:122:11 *falyatawakkali* → *tawakkala*, dossier 3:121–125).
- **Lema partisip untuk jamak partisip:** *ghāzin* untuk *ghuzzan* 3:156:16 (D-4512) — *ghuzzan* adalah jamak dari partisip aktif *ghāzin*; lema partisip mengikuti preseden *muʾmin*/*muttaqī*.
- **Lema lain:** *akh* untuk *li-ikhwānihim* 3:156:9 (preseden 3:103:19); *ʿinda* untuk *ʿindanā* 3:156:19; *aḥyā* untuk *yuḥyī* 3:156:31 (bentuk IV); *lāna* untuk pasif *linta* 3:159:5; *infaḍḍa* untuk *la-infaḍḍū* 3:159:12 (f-ḍ-ḍ sudah ada di lab dari 3:14:12 *fiḍḍah*; QAC dictionary 9×: VII *infaḍḍa* 3×, nomina *fiḍḍah* 6× — dossier 3:11–15); *ḥashara* untuk pasif *tuḥsharūna* 3:158:7 (D-4514).
- **Bentuk pasif → lema aktif:** *qutilū* 3:156:23, *qutiltum* 3:157:2, 3:158:4 → *qatala* (preseden 3:144:13) (D-4515).
- **Bayna.co: tombol mentah 37/14/7/30/18; sesudah gabung *yā* + *ayyuhā*, 3:156 = 36 = QAC** — **0 mismatch** Bayna vs QAC; **0 Bayna-r pada lokus tanpa-akar QAC**.

### §4.7 — Verifikasi akar baru

Metode: **verifikasi jalur 2/3** (pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat `verifikasi-akar-baru-3-156-160.py` / `.txt`). Peta karakter-karakter akar (setelah normalisasi *alif*/*hamzah*/*tāʾ marbūṭah* dan strip diacritics) digunakan untuk menghitung kandidat; tiap kandidat diklasifikasi **tulen/FP** dari morfologi QAC (bukan dari heuristik huruf). Klasifikasi QAC atas lokus-lokus di luar rentang ini diverifikasi langsung dari halaman `wordmorphology.jsp` (`qac-verif-akar-3-156-160/`, 7 halaman):

- **f-ẓ-ẓ** — *faẓẓan* 3:159:9; **1 kandidat subsekuens, tulen**. Tulen terverifikasi QAC = f-ẓ-ẓ: 3:159:9 (rentang ini) — **1 tulen di seluruh Tanzil**, satu-satunya kata ber-فظظ dalam Qur'an.
- **gh-l-ẓ** — *ghalīẓa* 3:159:10; **13 kandidat subsekuens, semuanya tulen**. Tulen terverifikasi QAC = gh-l-ẓ: 3:159:10 (rentang ini), **9:73:6 *waghluz***, **48:29:36 *fastaghlaz*** (keduanya diverifikasi langsung), 4:21:11, 4:154:19, 9:123:11, 11:58:14, 14:17:16, 31:24:7, 33:7:17, 41:50:32, 66:6:13, 66:9:6 — **13 tulen di seluruh Tanzil**.
- **gh-z-w** — *ghuzzan* 3:156:16; **pencarian subsekuens melewatkan lokus ini** (wāw lemah terealisasi sebagai alif maqṣūra dalam *ghuzzan*). Pencarian bertarget: hanya SATU kata di seluruh Qur'an yang mengandung غز, yaitu 3:156:16 *ghuzzan*; satu-satunya kandidat subsekuens 83:30:4 *yataghāmazūna* adalah FP (gh-m-z). **1 tulen di seluruh Tanzil.**
- **kh-dh-l** — *yakhdhul'kum* 3:160:8; **3 kandidat subsekuens, semuanya tulen**. Tulen terverifikasi QAC = kh-dh-l: 3:160:8 (rentang ini), **17:22:9 *makhdhūlan***, **25:29:11 *khadhūlan*** (keduanya diverifikasi langsung) — **3 tulen di seluruh Tanzil**.
- **l-y-n** — *linta* 3:159:5; **pencarian subsekuens tidak berguna (2.994 kandidat, huruf terlalu umum)**. Verifikasi QAC bertarget: **4 tulen** (3:159:5 *linta*; **20:44:4 *layyinan***, **39:23:15 *talīnu***, **59:5:4 *līnah*** — ketiganya diverifikasi langsung dari halaman QAC).

**QAC 105/105 halaman morfologi berhasil di-fetch tanpa kekurangan** (lengkap tanpa head/tokenline hilang — D-4503). **Bayna.co: 0 `data-r` mismatch vs QAC**; **0 Bayna-r pada lokus tanpa-akar QAC** (D-4502).

### §4.8 — Terjemahan lema (DIKUNCI koordinator 2026-12-01)

| Akar | Lema | Terjemahan |
|---|---|---|
| f-ẓ-ẓ | faẓẓ | kasar (dalam ucapan) |
| gh-l-ẓ | ghalīẓ | kasar/keras (hati) |
| gh-z-w | ghāzin | pejuang (yang berperang) |
| kh-dh-l | khadhala | membiarkan (tidak menolong)/mengecewakan |
| l-y-n | lāna | lemah lembut |

Dasar terjemahan yang DIKUNCI: f-ẓ-ẓ — R33 3:159 "bersikap keras dan berhati kasar"; Saheeh "rude [in speech] and harsh in heart". gh-l-ẓ — R33 3:159 "bersikap keras dan berhati kasar"; Saheeh "rude [in speech] and harsh in heart". gh-z-w — R33 3:156 "atau berperang"; Saheeh "went out to fight". kh-dh-l — R33 3:160 "jika Allah membiarkan kamu (tidak memberi pertolongan)"; Saheeh "if He should forsake you". l-y-n — R33 3:159 "berlaku lemah lembut"; Saheeh "you were lenient".

## §5 — Tafsir

### §5.1 — Hamka (Tafsir Al-Azhar), 5/5

#### §5.1.1 — Batas segmen dan ukuran

| Ayat | Offset norm (hamka02.txt) | Panjang segmen | Ekor kutipan | Komentar proper | Halaman (inferensi DRAF) |
|---|---|---|---|---|---|
| 3:156 | 696044–699179 | 3.134 kar | 65 kar | 3.035 kar | 962–963 |
| 3:157–158 (GABUNG) | 699179–702983 | 3.803 kar | 82 kar | 1.794 + 1.777 kar | 963–965 |
| 3:159 | 702983–726455 | 23.471 kar | 76 kar | 23.200 kar | 965–973 |
| 3:160 | 726455–737000 | 10.544 kar | 47 kar | 9.124 kar | 973–977 |
| **Total** | | **40.952 kar** | **270 kar** | **38.930 kar** | |

Header halaman dalam segmen: 377 kar (15 penanda halaman: "Surat Ali Imran (Ayat 156-158) 963" 34 kar @697365, "964 Tafsir Al-Azhar" 19 kar @700348, "Surat Ali Imran (Ayat 159) 965" 30 kar @702870, "966 Tafsir Al-Azhar" 19 kar @705469, "Surat Ali Imran (Ayat 159) 967" 30 kar @708517, "968 Tafsir Al-Azhar" 19 kar @710977, "Surat Ali Imran (Ayat 159) 969" 30 kar @713774, "970 Tafsir Al-Azhar" 19 kar @716799, "Surat Ali Imran (Ayat 159) 971" 30 kar @719791, "972 Tafsir Al-Azhar" 19 kar @722785, "Surat Ali Imran (Ayat 160) 973" 30 kar @725708, "974 Tafsir Al-Azhar" 19 kar @728505, "Surat Ali Imran (Ayat 160) 975" 30 kar @731290, "976 Tafsir Al-Azhar" 19 kar @734180, "Surat Ali Imran (Ayat 161) 977" 30 kar @736341). Per segmen: 156: 1 item 34 kar; 157–158: 2 item 49 kar (964: 19 kar; 965: 30 kar); 159: 8 item 196 kar; 160: 4 item 98 kar (974: 19 kar; 975: 30 kar; 976: 19 kar; 977: 30 kar — penanda 977 berada di dalam blok kutip 160, lihat caveat di bawah). Arab chars = 0 di keempat segmen (diperiksa programatis). Penanda batas segmen: `(pangkal ayat 156)` di 696044, `(pangkal ayat 157)` di 699179, `(pangkal ayat 159)` di 702983, `(pangkal ayat 160)` di 726455; `(pangkal ayat 161)` di 737000 adalah batas akhir segmen 160 (awal segmen 161, di luar rentang ini). **Catatan selisih 1 kar:** panjang irisan mentah tiap segmen adalah 1 kar lebih panjang dari panjang norm skrip (3.135/3.804/23.472/10.545 = 40.956) — selisihnya adalah spasi akhir yang dikupas `norm().strip()`; angka proper di atas memakai panjang norm skrip dikurangi header dan ekor. **`(pangkal ayat 157)` = 2 di SELURUH `hamka02.txt`** — di norm 699179 (penanda segmen Ali 'Imran) dan di norm 2124184, kutipan silang QS 4:157 di pembahasan lain ("Sesungguhnya kami telah membunuh Almasih Isa...") — **bukan penanda segmen Ali 'Imran** (D-4527). **`(pangkal ayat 158)` = 1 di SELURUH berkas** (2130647, QS 4:158 kutipan silang "Bahkan dia telah diangkat Allah kepadaNya" — BUKAN penanda segmen Ali 'Imran). **Penanda halaman 901 = 0 di SELURUH berkas** (D-3902/D-3903 tetap TERBUKA). Halaman pada rentang ini 962–977 (penanda 962 ada di dalam segmen 155; penanda 963 di norm 697365 di dalam segmen 156). Inferensi halaman per ayat di atas adalah DRAF (dari posisi penanda halaman dalam teks): segmen 156 dimulai di halaman 962 dan mencapai 963; segmen 157–158 dimulai di 963 dan mencapai 965; segmen 159 dimulai di 965 dan mencapai 973; segmen 160 dimulai di 973 dan mencapai 977.

**Caveat segmen gabung 157–158 (D-4530):** tidak ada `(pangkal ayat 158)` di wilayah Ali 'Imran — 157 dan 158 dibahas dalam SATU segmen 699179–702983 (3.803 kar), dengan heading cetak "Surat Ali Imran (Ayat 156-158) 963" di 697365. Ayat 3:158 dikutip di tengah segmen (rel 1813–1915, blok kutip 102 kar: "“Dan sesungguhnya jika kamu mati ataupun terbunuh, kepada Allahlah kamu akan dikumpulkan.” (ayat 158)."). Pembagian proper: porsi 157 = 1.813 kar (rel 0–1813) − header 964 (19 kar) = **1.794 kar**; porsi 158 = 1.889 kar (rel 1915–3804) − header 965 (30 kar) − ekor kutipan 82 kar = **1.777 kar**. Ekor kutipan 82 kar adalah kutipan 3:159 di ujung segmen.

**Caveat segmen 160 (D-4531):** angka proper 9.124 kar untuk 3:160 **sudah mengurangkan blok kutip + derau OCR sepanjang 1.353 kar** (rel 9192–10545) berisi terjemahan ayat 161–164 yang dicetak bersama (dengan derau OCR berat, termasuk penanda halaman "977" di dalamnya; penanda (161) di 9192, (162) di 9645, (163) di 9917, (164) di 10067; derau "Korupsi" di 10490 sebelum ekor kutipan) — bukan komentar atas 160. Komentar murni 0–9192 dikurangi header 68 kar (974/975/976) = 9.124 kar. Ekor kutipan 47 kar (kutipan 3:161 "Tidaklah ada seorang Nabipun berlaku curang.") adalah ujung segmen sesudah blok kutip itu.

**Catatan derau kecil (tidak dikurangkan):** kutipan silang QS 9:128 di dalam segmen 159 (rel 972–1208, "Sesungguhnya telah datang kepada kamu seorang Rasul..." (at-Taubah: 128), dikutip sebagai pendukung — BUKAN klaim asbab untuk 159).

#### §5.1.2 — Muqaddimah Juz 4

Muqaddimah Juz 4 (10.644 kar) sudah tercatat di dossier 3:91–95 — **dirujuk ulang di sini, jangan hitung ganda**.

#### §5.1.3 — Ringkasan isi (kata-kata sendiri)

**3:156 (3.035 kar proper).** Artinya kufur ialah tidak mau menerima kenyataan kebenaran, walaupun orangnya masih mengaku beriman. Ucapan orang-orang yang lemah imannya — "kalau saja dia tidak pergi berdagang atau berperang, tentu dia tidak akan mati" — adalah kata-kata yang mengandung kufur, sebab ajal sudah tertulis (bandingkan 3:145). Allah yang menghidupkan dan mematikan; mati di medan perang dengan niat jihad yang benar adalah syahid, begitu pula mati di perantauan dalam keadaan beriman, bahkan seorang perempuan yang mati karena melahirkan ("mati bungkus") — dan akhirnya yang penting adalah husnul khatimah. Ekor segmen mengutip 3:157 (65 kar).

**3:157–158 (1.794 + 1.777 kar proper — segmen gabung).** Yaitu para mujahidin yang mati dalam pertempuran di medan perang, atau mati bukan dalam pertempuran — di perantauan, dalam keadaan melahirkan, bahkan dalam kecelakaan pesawat — semuanya sama-sama mati; yang membedakan adalah tujuannya. Ampunan dan rahmat Allah lebih baik daripada apa yang mereka kumpulkan (harta dunia). Nilai hidup terletak pada tujuannya ("membina tujuan hidup" = jihad fi-sabilillah dalam arti luas — misalnya seorang guru sekolah dasar di desa terpencil yang mengabdi); sebab-sebab mati bermacam-macam, tetapi putusnya nyawa hanya satu; jasad kembali ke tanah, ruh kembali kepada Allah. Dikutip syair Iqbal: "Sehari hidup singa di rimba, seribu tahun hitungan domba." Kemudian beralih ke ajaran kepemimpinan: umat tidak semuanya sematang Abu Bakar dan Umar — ada yang perlu ketegasan, ada yang perlu dibujuk. Ekor segmen mengutip 3:159 (82 kar).

**3:159 (23.200 kar proper — segmen terpanjang rentang ini).** Di dalam ayat ini bertemulah pujian yang tinggi dari Tuhan terhadap Rasul-Nya, karena sikapnya yang lemah-lembut — kelembutan itu adalah rahmat Allah yang ditanamkan dalam diri beliau. Dikutip QS 9:128 serta gelar Ra'uf dan Rahim (dari al-Asma'ul Husna); *min anfusikum* — Nabi adalah "salah seorang dari kamu sendiri": saudara sedarah bagi Quraisy, anak kemenakan (khal) bagi Anshar sebab ibu Abdullah berasal dari Bani Najjar, keturunan Adam sama seperti kita, "bukan malaikat yang diutus dari langit dan bukan bangsajin". Disebut "Al-Musyarakatil Wijdaniyah" (perasaan bersama). Kemudian "Ilmu Memimpin": pemimpin yang keras dan berhati kasar membuat orang berpencar ("akan menggantang asap" sendirian); ketegasan dan kelembutan ada tempatnya masing-masing (ketegasan di Hudaibiyah, kelembutan di Uhud); "maafkanlah mereka dan pohonkan ampun"; syura sebagai inti kepemimpinan dan masyarakat Islam; urusan agama dan urusan dunia dibedakan (perang/damai, ekonomi, hubungan manusia — dimusyawarahkan; ibadah/hukum — dari Allah). Didahului contoh-contoh: musyawarah sebelum Badar (Muhajirin lalu Anshar), al-Habbab bin al-Mundzir tentang posisi air di Badar ("Cuma pendapat sendiri, dalam rangka berperang dan siasat" — "Usulmu itu sangat tepat"), tawanan Badar (Abu Bakar/Umar), musyawarah Uhud (bertahan di Madinah vs keluar; mayoritas menang; "pantang bagi seorang Nabi menanggalkan pakaian perangnya"); QS 42:38 (as-Syura); syura dari Makkah (kelompok-kelompok kecil) ke Madinah (jamaah besar, masjid) ke masa penaklukan, amir perjalanan, kepala desa; sesudah Nabi: para gubernur khalifah (Usaid bin Hudhair di Makkah, Mu'awiyah di Syam, Amr bin Ash di Mesir); perbandingan dengan demokrasi Yunani; tidak ada wasiat politik yang rinci — ijtihad pada tekniknya (pemilu, DPR, MPR, dan sebagainya); "menteri-menteri Utama" Nabi (Abu Bakar, Umar; lapis kedua Usman, Ali; enam menteri Sa'ad bin Abu Waqqash, Abu Ubaidah, Zubair bin Awwam, Thalhah bin Ubaidillah, Abdurrahman bin Auf, Said bin al-Ash; penasihat Anshar Sa'ad bin Ubadah, Sa'ad bin Mu'az, Ka'ab bin Malik); kritik terhadap Mu'awiyah yang membekukan syura untuk dinasti Umayyah, ucapan Hasan al-Basri, pengaruh Iran pada Bani Abbas, Midhat Pasha dan Abdulhamid, pemecatan 1908, Jamaluddin al-Afghani dan Muhammad Abduh sebagai pelopor kembalinya syura; "Apabila telah bulat hatimu, maka tawakkallah kepada Allah" — *'azam* adalah ketetapan hati yang tegas, "ya" atau "tidak", tanggung jawab pemimpin; "Ayat ini diamalkan oleh Rasul sebelum diturunkan" (Nabi mengamalkan isi ayat ini sebelum diturunkan — musyawarah Uhud); 700 orang yang setia sesudah 300 orang Abdullah bin Ubay menarik diri; tawakkal disertai syukur dan sabar dalam tasawuf. Ekor segmen mengutip 3:160 (76 kar).

**3:160 (9.124 kar proper).** Kepada kita sudah diajarkan bahwa Yang Maha Kuasa atas seluruh alam ini adalah Allah. Medan perang, cuaca, dan musim pun turut menentukan kalah-menang sebagai ketentuan Allah: Napoleon di Rusia (800.000 menjadi 25.000, musim dingin dan bumi hangus), Waterloo (Marshal Ney, jurang), Hitler di Rusia, dan kudeta komunis 30 September 1965 di Indonesia (enam jenderal dibunuh; Jenderal Soeharto; Soekarno membela komunis; lebih dari 500.000 orang mati; "Mesjid dan Gereja akan dijadikan kandang kuda"). Tawakkal adalah berserah diri SERTA berikhtiar (QS 8:60 — dikutip dalam teks sebagai "Surat 8 (al-A'raf ayat 60)", lihat D-4532 — misalnya mengunci kandang ayam; merencanakan sawah dengan tawakkal (kekeringan/banjir di luar kuasa manusia); orang yang tidak beriman tidak mengenal tawakkal dan menyalahkan orang lain bila gagal. Ekor segmen mengutip 3:161 (47 kar).

### §5.2 — Quraish Shihab (Tafsir Al-Mishbah), 4 blok untuk 5 ayat (157–158 GABUNG — TIDAK SEIMBANG penuh)

#### §5.2.1 — Batas blok

| Blok | Offset raw (mishbah2.txt) | Norm | Baris | Folio (kalibrasi, DRAF) | Derau kepala | Header halaman | Komentar proper |
|---|---|---|---|---|---|---|---|
| AYAT 156 (sendiri) | 557044–561186 | 4.043 kar | 12289 | ~223,68 | 95 kar | 64 kar (2 item) | ≈ 3.884 kar |
| AYAT 157-158 (GABUNG) | 561186–564182 | 2.934 kar | 12383 | ~225,42 | 132 kar | 0 kar | ≈ 2.802 kar |
| AYAT 159 (sendiri) | 564182–583904 | 19.287 kar | 12444 | ~226,55 | 108 kar | 216 kar (8 item) | ≈ 18.963 kar |
| AYAT 160 (sendiri) | 583904–585809 | 1.858 kar | 12864 | ~234,35 | 61 kar | 22 kar (1 item) | ≈ 1.775 kar |
| **Total** | | **28.122 kar** | | | **396 kar** | **302 kar** | **≈ 27.424 kar** |

**KELOMPOK VIII (dibuka 139) BERLANJUT** melalui seluruh rentang ini — tidak ada kelompok baru yang dibuka di 156–160. **3:157 dan 3:158 TIDAK punya blok sendiri** — kepala blok berbunyi harfiah "AYAT 157-158"; penanda AYAT 158 = 0 di `mishbah2.txt` wilayah Ali 'Imran [:700000] — **TIDAK SEIMBANG penuh** (berbeda dengan 151–155 yang kelima blok terpisah — D-4538). Header "Kelompok VIII ayat 156" tercetak di tengah blok AYAT 156 (di posisi 987); header "Surah Al ‘Imran (3) Kelompok VIII ayat 157" tercetak di tengah blok AYAT 156 (di posisi 3567); header "Kelompok VIII ayat 161" tercetak di tengah blok AYAT 160 (di posisi 1202). Folio kalibrasi (~223,68 / ~225,42 / ~226,55 / ~234,35) adalah inferensi dari kalibrasi lama (lihat dossier 3:116–120) — DRAF.

**Caveat kepala blok (D-4534–D-4537):** keempat blok dibuka derau kepala OCR berat (156: 95 kar; 157–158: 132 kar; 159: 108 kar; 160: 61 kar) sebelum kutipan ayat yang bermakna; derau itu sudah dikurangkan dari proper di atas.

#### §5.2.2 — Ringkasan isi (kata-kata sendiri)

**3:156 (3.884 kar proper — blok sendiri).** Setelah menjelaskan sekelumit peristiwa perang Uhud, ayat di atas dan ayat berikut memberi tuntunan kepada kaum muslimin dengan menjadikan beberapa hal dari peristiwa itu sebagai titik tolak tuntunan. Tuntunan itu dimulai dengan sisi akidah, yakni meluruskan sangkaan buruk terhadap Allah — lebih-lebih karena ada di antara keluarga para korban yang sedemikian sedih oleh gugurnya keluarga mereka, atau boleh jadi berbekas dalam hati mereka ucapan orang-orang munafik. Nasihat pertama: wahai orang-orang yang mengaku beriman, buktikan kebenaran iman kamu; janganlah kamu menjadi seperti orang-orang kafir hatinya walau lidahnya berkata beriman, yakni seperti orang-orang munafik itu, yang mengatakan kepada saudara-saudara seketurunan mereka atau saudara sekelompok dan sesama ide dan pandangan, apabila mereka mengadakan perjalanan di bumi untuk tujuan apa pun atau mereka keluar rumah pergi berperang, lalu mereka mati atau gugur — sekali-kali jangan terlintas dalam benak kamu dan jangan katakan, "Seandainya mereka tetap bersama-sama kita, yakni tidak meninggalkan tempat, tentulah mereka tidak mati dan tidak dibunuh." Ini adalah satu hal yang tidak benar. Akibatnya, yakni akibat perkataan dan keyakinan mereka yang demikian itu, Allah menimbulkan rasa penyesalan besar di dalam hati mereka. Allah menghidupkan siapa yang dikehendaki-Nya dan mematikan siapa yang dikehendaki-Nya masing-masing sesuai ketetapan-Nya baik menyangkut sebab, waktu maupun tempatnya. Dan Allah melihat apa yang kamu kerjakan. Kata *ikhwānihim* diterjemahkan "kepada saudara-saudara mereka" yang tentu saja masih hidup; ada juga yang memahaminya dalam arti disebabkan saudara-saudara mereka yang telah mati — yakni ucapan mereka lahir dan disebabkan oleh kematian saudara-saudara mereka; tidak disebutkannya mitra bicara di sini mengisyaratkan bahwa ucapan tersebut merupakan isu yang mereka sebarluaskan untuk mengeruhkan jiwa orang-orang yang beriman. Firman-Nya *liyajʿala Allāh* diterjemahkan "akibatnya Allah..." — kata "akibat" dipahami dari huruf *lām* yang oleh para pakar bahasa dinamai *lām al-ʿāqibah* (lām akibat, bukan "agar supaya"); huruf semacam ini cukup banyak dalam al-Qur'an walau sering disalahpahami; contoh lain adalah firman-Nya QS al-Qaṣaṣ (28):8, "Maka dipungutlah ia oleh keluarga Fir'aun yang akibatnya dia menjadi musuh dan kesedihan bagi mereka." Penyebutan "dalam hati mereka" pada rasa penyesalan — walaupun penyesalan pasti berada dalam hati — bertujuan menggambarkan bahwa penyesalan itu demikian dalam, sehingga akan sangat lama mereka derita.

**3:157–158 (2.802 kar proper — blok GABUNG).** Setelah ayat yang lalu melarang mengikuti orang-orang kafir dan/atau munafik, serta menjelaskan kekeliruan ucapan-ucapan mereka tentang kematian, dan keengganan mereka berjihad karena takut menemui kematian, di sini Allah menjelaskan ganjaran gugur di jalan Allah serta apa yang diraih setelah kematian. Dengan menggunakan kata yang mengandung makna penekanan tentang kebenaran apa yang akan diberitakan, yaitu "sungguh", ayat ini menyatakan bahwa sungguh demi Allah, wahai orang-orang benar-benar beriman, kalau kamu gugur di jalan Allah memperjuangkan nilai-nilai-Nya atau meninggal dengan cara apa pun yang ditetapkan-Nya, maka tentulah ampunan Allah terhadap dosa dan kesalahan kamu dan rahmat-Nya akan dianugerahkan kepada kamu, dan tentu saja ampunan dan rahmat itu lebih baik bagimu dari apa yang mereka kumpulkan, baik yang dikumpulkan itu harta benda termasuk harta rampasan perang atau selainnya yang berkaitan dengan gemerlapan duniawi. Dan sungguh jika kamu meninggal baik dalam keadaan Islam maupun tidak atau gugur, baik demi karena Allah atau bukan, maka pasti kepada Allah saja — bukan kepada selain-Nya — kamu dikumpulkan, untuk kemudian diberi balasan sesuai dengan niat dan amal kamu. Perhatikan pada kedua ayat di atas dan ayat sebelumnya, kata mati dan gugur terbunuh terulang masing-masing tiga kali. Hanya saja pada ayat 156 kata mati mendahului kata terbunuh; sedang pada ayat 157, kata gugur terbunuh mendahului kata mati; dan ayat 158, kembali kata mati mendahului kata gugur terbunuh. Para ulama tafsir berusaha mencari rahasia susunan itu. Salah satu jawaban adalah mendahulukan mati memang lebih wajar dari mendahulukan gugur terbunuh, karena yang meninggal dunia bukan karena gugur dalam medan juang atau bukan karena pembunuhan lebih banyak dari yang meninggal karena terbunuh, karena itu pula yang meninggal karena terbunuh dinilai banyak orang sebagai meninggal secara tidak normal. Dengan demikian, mendahulukan baik pada ayat 156 maupun 158 adalah pada tempatnya. Adapun mendahulukan kata gugur atas mati pada ayat 157, maka ini karena meninggal karena gugur lebih mulia dari meninggal bukan karena gugur — mereka itu lebih dekat kepada rahmat Allah; dan karena ayat 157 penekanannya pada anugerah maghfirah dan rahmat Ilahi, maka sangat pada tempatnya untuk mendahulukan penyebutan mereka yang lebih dekat serta wajar memperoleh maghfirah dan rahmat Allah itu.

**3:159 (18.963 kar proper — blok sendiri, terpanjang Mishbah rentang ini).** Setelah dalam ayat-ayat yang lalu Allah membimbing dan menuntun kaum muslimin secara umum, kini tuntunan diarahkan kepada Nabi Muhammad saw., sambil menyebutkan sikap lemah lembut Nabi kepada kaum muslimin khususnya mereka yang telah melakukan kesalahan dan pelanggaran dalam perang Uhud. Sebenarnya cukup banyak hal dalam peristiwa perang Uhud yang dapat mengundang emosi manusia untuk marah; namun demikian, cukup banyak pula bukti yang menunjukkan kelemahlembutan Nabi saw. — beliau bermusyawarah dengan mereka sebelum memutuskan berperang, beliau menerima usul mayoritas mereka walau beliau sendiri kurang berkenan; beliau tidak memaki dan mempersalahkan para pemanah yang meninggalkan markas mereka, tetapi hanya menegurnya dengan halus, dan lain-lain. Jika demikian, maka disebabkan rahmat yang amat besar dari Allah — sebagaimana dipahami dari bentuk infinitif (nakirah) dan kata rahmat, bukan oleh satu sebab yang lain sebagaimana dipahami dari huruf *bāʾ* yang digunakan di sini dalam konteks penetapan rahmat-Nya — disebabkan karena rahmat Allah itu, engkau berlaku lemah-lembut terhadap mereka. Sekiranya engkau berlaku keras, buruk perangai, kasar kata lagi berhati kasar, tidak peka terhadap keadaan orang lain, tentulah mereka menjauhkan diri dari sekelilingmu, disebabkan oleh antipati terhadapmu. Karena perangaimu tidak seperti itu, maka maafkanlah kesalahan-kesalahan mereka yang kali ini mereka lakukan, mohonkanlah ampun kepada Allah bagi mereka atas dosa-dosa yang mereka lakukan, dan bermusyawarahlah dengan mereka dalam urusan itu, yakni dalam urusan peperangan dan urusan dunia, bukan urusan syariat atau agama. Kemudian apabila engkau telah melakukan hal-hal di atas dan telah membulatkan tekad, melaksanakan hasil musyawarah kamu, maka laksanakan sambil bertawakkallah kepada Allah. Sesungguhnya Allah menyukai orang-orang yang bertawakkal kepada-Nya, dan dengan demikian Dia akan membantu dan membimbing mereka ke arah apa yang mereka harapkan. Firman-Nya "Maka disebabkan rahmat Allah engkau berlaku lemah lembut terhadap mereka" dapat menjadi salah satu bukti bahwa Allah swt. sendiri yang mendidik dan membentuk kepribadian Nabi Muhammad saw., sebagaimana sabda beliau: "Aku dididik oleh Tuhanku, maka sungguh baik hasil pendidikan-Nya." Kepribadian beliau dibentuk sehingga bukan hanya pengetahuan yang Allah limpahkan kepada beliau melalui wahyu-wahyu al-Qur'an, tetapi juga kalbu beliau disinari, bahkan totalitas wujud beliau merupakan rahmat bagi seluruh alam. Ayah beliau meninggal sebelum beliau lahir, beliau dibawa jauh dari ibunya sejak kecil, beliau tidak pandai membaca dan menulis, dan beliau hidup di lingkungan yang belum disentuh oleh peradaban manusia yang telah terkena polusi — memang ayah, ibu, bacaan dan lingkungan merupakan empat faktor yang membentuk kepribadian manusia, dan keempatnya hampir dapat dikatakan tidak menyentuh Nabi Muhammad saw. Firman-Nya "Sekiranya engkau bersikap keras lagi berhati kasar..." mengandung makna bahwa engkau wahai Muhammad bukanlah seorang yang berhati keras — ini dipahami dari kata *law* yang diterjemahkan "sekiranya", yang digunakan untuk menggambarkan sesuatu yang bersyarat tetapi syarat tersebut tidak dapat wujud (seperti seseorang yang ayahnya telah meninggal berkata "Sekiranya ayah saya hidup, maka saya akan menamatkan kuliah" — kehidupan yang diandaikannya pada hakikatnya tidak ada). Jika demikian, ketika ayat ini menyatakan sekiranya engkau bersikap keras lagi berhati kasar, tentulah mereka menjauhkan diri dari sekelilingmu, maka itu berarti sikap keras lagi berhati kasar tidak ada wujudnya, dan karena itu tentulah mereka menjauhkan diri dari sekelilingmu tidak pernah akan terjadi. Memang sahabat-sahabat Nabi saw. selalu berada di sekeliling beliau, senang bersama beliau, dan tidak jemu-jemu mendengar sabda-sabda beliau; semua merasa mendapat kehangatan beliau, dan walau semua merasa mendapatkannya, tidak seorang pun merasa kehangatan yang diperoleh orang lain mengurangi kehangatan yang didambakannya — persis seperti kehangatan matahari. "Berlaku keras lagi berhati kasar" menggambarkan sisi luar dan sisi dalam manusia: berlaku keras menunjukkan sisi luar, berhati kasar menunjukkan sisi dalamnya; keduanya perlu dinafikan secara bersamaan, karena boleh jadi ada yang berlaku keras tapi hatinya lembut, atau hatinya lembut tapi tidak mengetahui sopan santun. Penggalan ayat di atas serupa dengan firman-Nya QS at-Taubah (9):128, "Sesungguhnya telah datang kepadamu seorang rasul dari kaummu sendiri, berat terasa olehnya penderitaanmu, sangat menginginkan (keimanan dan keselamatan) bagimu, amat belas kasihan lagi penyayang terhadap orang-orang mukmin." Salah satu penekanan pokok ayat ini adalah perintah melakukan musyawarah — ini penting, karena petaka yang terjadi di Uhud didahului oleh musyawarah serta disetujui oleh mayoritas, kendati demikian hasilnya adalah kegagalan; hasil ini boleh jadi mengantar seseorang untuk berkesimpulan bahwa musyawarah tidak perlu diadakan. Karena itu ayat ini dipahami sebagai pesan untuk melakukan musyawarah: kesalahan yang dilakukan setelah musyawarah tidak sebesar kesalahan yang dilakukan tanpa musyawarah, dan kebenaran yang diraih sendirian tidak sebaik kebenaran yang diraih bersama. Kata musyawarah terambil dari akar kata *syawara* yang pada mulanya bermakna mengeluarkan madu dari sarang lebah — makna ini kemudian berkembang sehingga mencakup segala sesuatu yang dapat diambil/dikeluarkan dari yang lain (termasuk pendapat); kata musyawarah pada dasarnya hanya digunakan untuk hal-hal yang baik, sejalan dengan makna dasar di atas. Madu bukan saja manis, tetapi ia adalah obat bagi banyak penyakit sekaligus sumber kesehatan dan kekuatan; yang bermusyawarah bagaikan lebah, makhluk yang sangat disiplin, kerjasamanya mengagumkan, makanannya sari kembang, hasilnya madu, di mana pun ia hinggap tidak pernah merusak, tidak mengganggu kecuali diganggu, sengatannya pun obat. Tidak heran jika Nabi saw. menyamakan seorang mukmin dengan lebah. Pada ayat ini disebutkan tiga sifat dan sikap secara berurutan yang diperintahkan kepada Nabi Muhammad saw. untuk beliau laksanakan sebelum bermusyawarah. Penyebutan ketiga hal itu walaupun dari segi konteks turunnya ayat mempunyai makna tersendiri yang berkaitan dengan perang Uhud (lihat §5.8 — keterangan konteks nuzul, TAHAN DRAF). Namun dari segi pelaksanaan dan esensi musyawarah, ia perlu menghiasi diri Nabi saw. dan setiap orang yang melakukan musyawarah. Setelah itu disebutkan lagi satu sikap yang harus diambil setelah adanya hasil musyawarah dan bulatnya tekad. Pertama adalah berlaku lemah-lembut, tidak kasar dan tidak berhati keras — seorang yang melakukan musyawarah, apalagi yang berada dalam posisi pemimpin, yang pertama ia harus hindari ialah tutur kata yang kasar serta sikap keras kepala, karena jika tidak, maka mitra musyawarah akan bertebaran pergi; petunjuk ini dikandung oleh penggalan awal ayat di atas sampai firman-Nya *wa law kunta faẓẓan ghalīẓ al-qalb lanfaḍḍū min ḥawlik*. Kedua, memberi maaf dan membuka lembaran baru — "maaf" secara harfiah berarti "menghapus"; memaafkan adalah menghapus bekas luka hati akibat perlakuan pihak lain yang dinilai tidak wajar; ini perlu karena tiada musyawarah tanpa pihak lain, sedangkan kecerahan pikiran hanya hadir bersamaan dengan sirnanya kekeruhan hati; di sisi lain yang bermusyawarah harus menyiapkan mentalnya untuk selalu bersedia memberi maaf, karena boleh jadi ketika melakukan musyawarah terjadi perbedaan pendapat, atau keluar dari pihak lain kalimat atau pendapat yang menyinggung, dan bila mampir ke hati akan mengeruhkan pikiran, bahkan boleh jadi mengubah musyawarah menjadi pertengkaran. Kemudian yang melakukan musyawarah harus menyadari bahwa kecerahan pikiran atau ketajaman analisis saja belum cukup — "Akal memang mengagumkan, ia mampu membatalkan satu argumen dengan argumen lain. Akibatnya ia dapat mengantar kita kepada keraguan yang mengguncangkan etika dan nilai-nilai hidup kita" (begitu tulis William James). Kalau demikian, kita masih membutuhkan "sesuatu" bersama akal — terserah Anda apa nama "sesuatu" itu: namailah "indera keenam" sebagaimana filosof dan psikolog menamainya, atau "bisikan/gerak hati" kata orang kebanyakan, atau "ilham, hidayah dan firasat" menurut agamawan. Biasanya "sesuatu" itu mengunjungi orang-orang yang jiwanya dihiasi oleh kesucian; "Allah tidak memberi hidayah orang yang berlaku aniaya" (QS al-Baqarah [2]:258); "kafir" (QS al-Baqarah [2]:264); "bergelimang dalam dosa" (QS al-Mā'idah [5]:108); "berfoya-foya" (QS al-Mu'min [40]:28); "penghianat" (QS Yūsuf [12]:52); dan "pembohong" (QS az-Zumar [39]:3). Kalau demikian, untuk mencapai yang terbaik dari hasil musyawarah, hubungan dengan Tuhan pun harus harmonis — itu sebabnya hal ketiga yang harus mengiringi musyawarah adalah permohonan maghfirah dan ampunan Ilahi, sebagaimana ditegaskan oleh pesan QS Āli 'Imrān (3):159, *wa istaghfir lahum*. Pesan terakhir Ilahi dalam konteks musyawarah adalah setelah musyawarah usai, yaitu *fa idhā ʿazamta fa tawakkal ʿalā Allāh* — apabila telah bulat tekad, (laksanakanlah) dan berserah dirilah kepada Allah; sesungguhnya Allah menyukai orang-orang yang berserah diri kepada-Nya. Ayat di atas juga mengisyaratkan tentang lapangan musyawarah, yaitu *fī al-amr* yang diterjemahkan "dalam urusan itu"; dari segi konteks ayat ini dipahami bahwa urusan dimaksud adalah urusan peperangan, karena itu ada ulama yang membatasi musyawarah yang diperintahkan kepada Nabi saw. terbatas dalam urusan tersebut. Pandangan ini tidak didukung oleh praktek Nabi saw., bahkan tidak sejalan dengan sekian ayat al-Qur'an. Dari al-Qur'an ditemukan dua ayat lain yang menggunakan akar kata musyawarah yang dapat diangkat di sini guna memahami lapangan musyawarah. Pertama, QS al-Baqarah (2):223 — ayat ini membicarakan bagaimana seharusnya hubungan suami-istri dalam mengambil keputusan yang berkaitan dengan rumah tangga dan anak-anak, seperti soal menyapih anak; di sana Allah memberi petunjuk agar persoalan itu (dan juga persoalan-persoalan rumah tangga lainnya) dimusyawarahkan antara suami-istri (lihat D-4540 — diduga salah cetak: ayat tentang musyawarah suami-istri soal menyapih adalah 2:233, bukan 2:223). Ayat kedua adalah QS asy-Syūrā (42):38, yang menjanjikan bagi orang mukmin ganjaran yang lebih baik dan kekal di sisi Allah; orang-orang mukmin dimaksud memiliki sifat-sifat, antara lain *amruhum syūrā baynahum* — urusan mereka diputuskan dengan musyawarah antar mereka. Dalam soal *amr* atau urusan, dari al-Qur'an ditemukan adanya urusan yang hanya menjadi wewenang Allah semata-mata, bukan wewenang manusia betapapun agungnya: antara lain terlihat dalam jawaban Allah tentang ruh (QS al-Isrā' [17]:85), datangnya Kiamat (QS an-Nāzi'āt [79]:42), demikian juga soal taubat (QS Āli 'Imrān [3]:128) serta ketentuan syariat agama (QS al-An'ām [6]:57), dan lain-lain. Dalam konteks ketetapan Allah dan ketetapan Rasul yang bersumber dari wahyu, maka secara tegas al-Qur'an menyatakan: "Tidaklah patut bagi laki-laki yang mukmin dan tidak (pula) bagi perempuan yang mukmin, apabila Allah dan Rasul-Nya telah menetapkan suatu ketetapan, akan ada bagi mereka pilihan (yang lain) tentang urusan mereka. Dan barang siapa mendurhakai Allah dan Rasul-Nya maka sungguh, dia telah sesat, sesat yang nyata" (QS al-Aḥzāb [33]:36). Nah, jika demikian, lapangan musyawarah adalah persoalan-persoalan kemasyarakatan, seperti yang dipahami dari QS asy-Syūrā di atas. Para sahabat Nabi saw. menyadari benar hal ini, sehingga mereka tidak mengajukan saran menyangkut hal-hal yang telah mereka ketahui adanya petunjuk Ilahi. Ketika Nabi saw. memilih satu lokasi untuk pasukan kaum muslimin dalam perang Badar, sahabat beliau al-Khubbāb ibn al-Mundzir terlebih dahulu bertanya: "Apakah ini tempat yang diperintahkan Allah kepadamu untuk engkau tempati, atau pilihan ini adalah pilihanmu berdasarkan strategi perang dan tipu muslihat?" Ketika Nabi menjawab bahwa pilihan itu adalah pilihan berdasarkan pertimbangan beliau, barulah al-Khubbāb menyarankan lokasi lain, yang ternyata disetujui oleh Nabi saw. Sebaliknya, dalam perundingan Hudaibiyah beberapa syarat yang disetujui Nabi tidak berkenan di hati banyak sahabat beliau; 'Umar ibn Khaṭṭāb menggerutu dan menolak, "Mengapa kita harus menerima syarat-syarat ini yang merendahkan agama kita" — demikian lebih kurang ucap 'Umar, tetapi begitu Nabi saw. menyampaikan bahwa "Aku adalah Rasul Allah", 'Umar ra. dan sahabat-sahabat lainnya terdiam dan menerima putusan Rasul saw. itu. Dari sini dapat disimpulkan bahwa persoalan-persoalan yang telah ada petunjuknya dari Allah swt. secara tegas dan jelas, baik langsung maupun melalui Rasul saw., maka persoalan itu tidak termasuk lagi yang dapat dimusyawarahkan; musyawarah hanya dilakukan dalam hal-hal yang belum ditentukan petunjuknya, serta soal-soal kehidupan duniawi baik yang petunjuknya bersifat global maupun yang tanpa petunjuk dan yang mengalami perubahan. Nabi saw. bermusyawarah dalam urusan masyarakat, bahkan beliau dalam beberapa hal bermusyawarah dan menerima saran menyangkut beberapa urusan keluarga beliau atau pribadi beliau. Salah satu kasus keluarga yang beliau mintakan saran adalah kasus rumor yang menimpa istri beliau, 'Ā'isyah ra., dan yang pada akhirnya turun ayat yang menampik segala rumor itu (QS an-Nūr). Di atas dikemukakan bahwa ada tiga ayat bersama ayat yang ditafsirkan ini yang menggunakan akar kata musyawarah. Kalau melihat kepada tiga ayat saja, maka sepintas diduga bahwa al-Qur'an tidak memberikan perhatian yang cukup terhadap persoalan musyawarah. Namun dugaan tersebut akan sirna jika disadari cara al-Qur'an memberi petunjuk, serta bila digali lebih jauh kandungan ayat-ayat tersebut. Secara umum dapat dikatakan bahwa petunjuk al-Qur'an yang rinci dikemukakannya menyangkut persoalan-persoalan yang tidak dapat terjangkau oleh nalar serta yang tidak mengalami perkembangan atau perubahan. Dari sini dipahami mengapa uraian al-Qur'an menyangkut persoalan metafisika seperti surga dan neraka demikian rinci; demikian juga soal mahram, yakni mereka yang terlarang dinikahi, karena seseorang — kapan pun dan di mana pun selama jiwanya normal — tidak mungkin akan mengalami birahi terhadap orang tuanya, saudara atau keluarga dekat tertentu, demikian seterusnya. Ini adalah naluri yang tidak dapat berubah sepanjang hayat manusia dan kemanusiaan, kecuali bagi yang abnormal. Adapun persoalan yang dapat mengalami perkembangan atau pengembangan dan perubahan, maka al-Qur'an menghidangkan petunjuknya dalam bentuk prinsip-prinsip umum agar petunjuk itu dapat menampung perubahan dan perkembangan sosial budaya manusia. Memang amat sulit jika rincian satu persoalan yang diterapkan pada satu masa atau masyarakat tertentu dengan ciri kondisi sosial budayanya harus diterapkan pula dengan rincian yang sama untuk masyarakat lain, baik di tempat yang sama pada masa yang berbeda, apalagi di tempat yang lain. Musyawarah adalah salah satu contohnya, karena itu pula petunjuk kitab suci al-Qur'an menyangkut hal ini amat singkat dan hanya mengandung prinsip-prinsip umum saja. Jangankan al-Qur'an, Nabi saw. saja, yang dalam banyak hal seringkali merinci petunjuk-petunjuk umum al-Qur'an, tidak meletakkan perincian dalam soal musyawarah ini, bahkan tidak juga pola tertentu yang harus diikuti. Itu sebabnya cara suksesi yang dilakukan oleh empat khalifah beliau — Abu Bakar, 'Umar, 'Utsmān dan 'Alī ra. — berbeda antara satu dengan lainnya. Demikian, Rasul saw. tidak meletakkan petunjuk tegas yang rinci tentang cara dan pola syura, karena jika beliau sendiri yang meletakkannya maka itu bertentangan dengan prinsip syura yang diperintahkan al-Qur'an, sedang bila beliau bersama yang lain yang menetapkannya, maka itu pun hanya berlaku untuk masa beliau saja — tidak berlaku untuk masa sesudahnya. Sungguh tepat keterangan pakar tafsir Muhammad Rasyīd Riḍā ketika menyatakan bahwa "Allah telah menganugerahkan kepada kita kemerdekaan penuh dan kebebasan yang sempurna dalam urusan dunia dan kepentingan masyarakat, dengan jalan memberi petunjuk untuk melakukan musyawarah, yakni yang dilakukan oleh orang-orang cakap dan terpandang yang kita percayai, guna menetapkan bagi kita (masyarakat) pada setiap periode hal-hal yang bermanfaat dan membahagiakan masyarakat. Kita seringkali mengikat diri kita sendiri dengan berbagai ikatan (syarat) yang kita ciptakan, kemudian kita namakan syarat itu ajaran agama, tetapi pada akhirnya syarat-syarat itu membelenggu diri kita sendiri." Demikian komentarnya ketika menafsirkan QS an-Nisā' (4):59.

**3:160 (1.775 kar proper — blok sendiri).** Ayat 159 diakhiri dengan perintah menyerahkan diri kepada Allah swt., yakni penyerahan diri yang sebelumnya telah didahului oleh aneka upaya manusia (lihat D-4541 — teks blok menulis "Ayat 158 diakhiri...", diduga salah cetak: yang diakhiri perintah tawakkal adalah ayat 159, bukan 158). Kebulatan tekad yang mendahului perintah bertawakkal menuntut upaya maksimal manusia, menuntut penggunaan segala sebab atau sarana pencapaian tujuan. Dengan demikian, ia adalah kekuatan, sedang tawakkal adalah kesadaran akan kelemahan diri di hadapan Allah dan habisnya upaya, disertai kesadaran bahwa Allah adalah Penyebab yang menentukan keberhasilan dan kegagalan manusia. Dengan demikian, upaya dan tawakkal adalah gabungan sebab dan penyebab. Allah mensyaratkan melalui sunnatullah bahwa penyebab baru akan turun tangan jika sebab telah dilaksanakan. Karena itu perintah bertawakkal dalam al-Qur'an selalu didahului oleh perintah berupaya sekuat kemampuan. Hakikat yang disyaratkan di atas dikemukakan secara lebih jelas dengan firman-Nya: jika Allah hendak menolong kamu, maka tak ada manusia atau jin atau makhluk apa pun yang dapat mengalahkan kamu betapapun besarnya kemampuannya; jika Allah membiarkan kamu, yakni tidak memberimu pertolongan, maka siapakah gerangan yang dapat menolong kamu sesudah-Nya, yakni selain Allah? Jelas tak ada! Kamu mengaku percaya kepada Allah, maka berupaya dan berserah dirilah kepada-Nya. Karena itu pula hendaklah kepada Allah saja — bukan kepada nabi, wali atau penguasa, atau kekuatan apa pun — orang-orang mukmin bertawakkal. Karena itu pula mereka yang tidak berserah diri kepada Allah, maka pasti ada sesuatu yang kurang dalam imannya.

#### §5.2.3 — pdftotext bukan saksi pengganti

Hitungan penanda AYAT di `mishbah2_pdftotext.txt` wilayah Ali 'Imran (`pd[:716816]`): **AYAT 156 = 0, AYAT 157 = 0, AYAT 157-158 = 0, AYAT 158 = 0, AYAT 159 = 1, AYAT 160 = 1, AYAT 161 = 0**. Isi AYAT 156/157-158/159/160 **ada** di `mishbah2.txt` — pdftotext **BUKAN** saksi pengganti (D-4539). Hit-hit pdftotext sesudah pos. 1450901 dan wilayah `mishbah2.txt` ~1,28M adalah Surah an-Nisa' — abaikan.

### §5.3 — Kemenag tahlili (surahquran vs equran), 5/5

| Ayat | surahquran (kar) | equran (kar) | Arab sq / eq | Selisih |
|---|---|---|---|---|
| 3:156 | 661 | 660 | 0 / 0 | norm-tidak-sama (hanya gaya kutip) |
| 3:157 | 343 | 343 | 0 / 0 | norm-sama |
| 3:158 | 595 | 596 | 0 / 0 | norm-sama |
| 3:159 | 963 | 964 | 0 / 0 | norm-sama |
| 3:160 | 594 | 594 | 0 / 0 | norm-sama |
| **Total** | **3.156** | **3.157** | **0 / 0** | **selisih netto 1 kar** |

**Pola equran menghilangkan matn Arab TIDAK MUNCUL rentang ini** (D-4547) — berbeda dengan rentang 3:141–145 (pola Arab MUNCUL di 3:145: eq 0 vs sq 198 kar Arab). Rincian: 3:156 — norm-tidak-sama hanya karena gaya tanda kutip (eq memakai `"` ASCII di 2 tempat, sq memakai “ ” tipografis); 3:157 — norm-sama; 3:158 — norm-sama; 3:159 — norm-sama; 3:160 — norm-sama. Kedua sumber memuat **0 kar Arab** di kelima ayat.

#### Ringkasan isi tahlili (kata-kata sendiri)

**3:156 (661 kar).** Tentang semangat berjihad pada orang-orang yang beriman yang sudah tertanam, Allah melarang mereka menganut kepercayaan seperti kepercayaan orang-orang kafir yang berkata mengenai teman-temannya yang mati sewaktu dalam perjalanan atau berperang. "Kalau mereka, orang-orang mukmin itu tetap bersama kita, tidak pergi berperang, tentulah mereka tidak mati dan tidak dibunuh." Kepercayaan dan perkataan itu, bukan saja tidak benar, tetapi juga menimbulkan rasa penyesalan yang sangat dalam, padahal soal hidup dan mati adalah di tangan Allah. Dialah yang menghidupkan dan mematikan semua makhluk-makhluk-Nya menurut waktu, tempat dan sebab yang telah ditetapkan.

**3:157 (343 kar).** Kemudian ayat itu menerangkan bahwa tidak ada hal yang perlu ditakuti oleh orang yang beriman apabila mereka berjihad di jalan Allah, karena andaikata mereka gugur atau mati, niscaya mereka akan memperoleh ampunan dan rahmat dari Allah. Itu adalah jauh lebih baik bagi mereka daripada harta rampasan perang atau kekayaan duniawi yang fana ini.

**3:158 (595 kar).** Semua orang akan mati atau gugur dengan sebab apa saja, baik karena meninggal di dalam peperangan dalam bepergian atau di tempatnya sendiri. Mereka pasti akan dikembalikan kepada Allah dan akan diperhitungkan segala amal perbuatannya di akhirat nanti. Kalau jahat dibalas dengan siksa neraka dan kalau baik dibalas dengan masuk surga. Oleh karena itu orang mukmin hendaklah memilih dan menempuh jalan yang dapat mendekatkan dirinya kepada Allah, agar memperoleh ampunan dan rahmat-Nya. Untuk itu, janganlah seorang Muslim merasa enggan berjihad di jalan Allah, untuk mendekatkan diri kepada-Nya.

**3:159 (963 kar).** Meskipun dalam keadaan genting, seperti terjadinya pelanggaran-pelanggaran yang dilakukan oleh sebagian kaum Muslimin dalam Perang Uhud sehingga menyebabkan kaum Muslimin menderita, tetapi Rasulullah tetap bersikap lemah lembut dan tidak marah terhadap para pelanggar itu, bahkan memaafkannya, dan memohonkan ampunan dari Allah untuk mereka. Andaikata Nabi Muhammad saw. bersikap keras, berhati kasar tentulah mereka akan menjauhkan diri dari beliau. Di samping itu Nabi Muhammad saw. selalu bermusyawarah dengan mereka dalam segala hal, apalagi dalam urusan peperangan. Oleh karena itu kaum Muslimin patuh melaksanakan keputusan-keputusan musyawarah itu karena keputusan itu merupakan keputusan mereka sendiri bersama Nabi. Mereka tetap berjuang dan berjihad di jalan Allah dengan tekad yang bulat tanpa menghiraukan bahaya dan kesulitan yang mereka hadapi. Mereka bertawakal sepenuhnya kepada Allah, karena tidak ada yang dapat membela kaum Muslimin selain Allah.

**3:160 (594 kar).** Apabila Allah hendak menolong pasukan Muslimin, maka tidak ada sesuatu pun yang dapat menghalanginya sebagaimana Allah menolong pasukan Muslimin pada Perang Badar karena mereka berserah diri kepada Allah. Demikian pula apabila Allah hendak menghina atau hendak menimpakan malapetaka kepada mereka maka tidak ada sesuatu pun yang dapat menghalang-halanginya, apa yang terjadi dalam Perang Uhud akibat kurang patuh dan tidak disiplin terhadap komando Rasul. Oleh karena itu, setiap mukmin hendaklah bertawakal sepenuhnya kepada Allah, karena tidak ada yang dapat membela kaum Muslimin selain Allah.

### §5.4 — Kemenag ringkas (qurano) vs Wajiz (surahquran), 5/5

| Ayat | qurano (kar) | Wajiz (kar) | Verbatim? | Selisih |
|---|---|---|---|---|
| 3:156 | 744 | 742 | YA | 2 kar: 2× spasi sebelum koma di qurano ("kita,", "terbunuh.\"") |
| 3:157 | 329 | 327 | YA | 2 kar: 2× spasi sebelum koma di qurano ("apa,", "kumpulkan.") |
| 3:158 | 180 | 180 | YA | identik (norm-sama) |
| 3:159 | 988 | 984 | YA | 4 kar netto: "M aka" terbelah di qurano + 3× spasi sebelum koma ("Allah,", "maafkanlah,", "Allah,") |
| 3:160 | 481 | 481 | YA | identik (norm-sama) |
| **Total** | **2.722** | **2.714** | **5/5** | hanya artefak |

**F-334: TEMUAN — 1 jendela 8-gram bersama di 3:159** (D-4552; **DIADJUDIKASI koordinator 2026-12-01 — pengecualian kutipan terjemahan + glos bersama; status F-334 TIDAK BERUBAH**, lihat §9.1 butir 2). Rincian (Wajiz vs blok Mishbah masing-masing ayat):

- **3:159 — 1 8-gram** (Wajiz 984 kar vs blok Mishbah AYAT 159 19.287 kar): "dan bermusyawarahlah dengan mereka dalam urusan itu, yakni" — Wajiz posisi kata ~77, Mishbah posisi kata ~324. Tujuh kata pertama adalah **frasa terjemahan Kemenag atas 3:159 itu sendiri** (bandingkan R33 3:159: "dan bermusyawarahlah dengan mereka dalam urusan itu"), yang dikutip kedua tafsir sebagai render ayat — pengecualian kutipan terjemahan (preseden D-4214, D-4290, D-4363). Kata ke-8 "yakni" membuka glos masing-masing yang kemudian **berbeda**: Wajiz: "yakni urusan peperangan dan hal-hal duniawi lainnya, seperti urusan politik, ekonomi, dan kemasyarakatan"; Mishbah: "yakni dalam urusan peperangan dan urusan dunia, bukan urusan syariat atau agama". Jadi jendela ini adalah **pengecualian kutipan terjemahan + glos bersama** (preseden D-4454–D-4456), BUKAN sinyal peminjaman. Dicatat dengan nomor D sendiri (D-4552); adjudikasi diserahkan ke koordinator.
- **3:156 — 0 8-gram bersama. 3:157 — 0 8-gram bersama. 3:158 — 0 8-gram bersama** (diperiksa terhadap blok Mishbah AYAT 157-158 yang sama). **3:160 — 0 8-gram bersama.**

**Ringkas = Wajiz verbatim 5/5** (hanya artefak spasi/kutip — D-4553). Hitungan mentah 1 jendela pada 3:159 tetap tercatat di atas sebagai catatan metode; **F-334 sebagai temuan lab ("ringkas = Wajiz verbatim") tetap berdiri**, dengan catatan adjudikasi yang diusulkan ini sebagai **pengecualian kutipan terjemahan + glos bersama** (D-4552, D-4564) — sejalan dengan preseden adjudikasi 3:41–45 (render ayat bukan peminjaman), D-3781 (3:108, parafrase konvergen), D-4214 (3:140, kutipan terjemahan Kemenag), D-4290 (3:141/3:144/3:145, kutipan terjemahan Kemenag), dan D-4454–D-4456 (3:152/3:155, glos bersama).

### §5.5 — Jalalayn dan Mokhtasar, 5/5

| Ayat | Jalalayn (kar) | Mokhtasar (kar) |
|---|---|---|
| 3:156 | 772 | 874 |
| 3:157 | 552 | 351 |
| 3:158 | 269 | 178 |
| 3:159 | 1.093 | 741 |
| 3:160 | 577 | 507 |
| **Total** | **3.263** | **2.651** |

#### Ringkasan isi (kata-kata sendiri)

**Jalalayn 3:156 (772 kar).** "(Hai orang-orang yang beriman! Janganlah kamu seperti orang-orang kafir)" maksudnya orang-orang munafik "(yang mengatakan kepada kawan-kawan mereka)" mengenai keadaan mereka "(apabila mereka bepergian di muka bumi)" lalu mati "(atau mereka berperang)" lalu terbunuh "("Sekiranya mereka berada bersama kita tidaklah mereka akan mati dan tidak pula terbunuh.")" maksudnya janganlah kamu berkata seperti demikian. "(Allah menjadikan demikian itu)" sebagai akibat dari ucapan mereka tadi "(suatu penyesalan dalam hati mereka. Allah menghidupkan dan mematikan)" hingga tinggalnya seseorang di rumahnya sama sekali tidak menghalangi kematiannya "(dan terhadap apa yang kamu kerjakan)" dengan memakai ta atau ya "(Maha Melihat)" maka kelak Dia akan membalaskannya kepada kalian.

**Jalalayn 3:157 (552 kar).** "(Sungguh sekiranya)" lam menunjukkan sumpah "(kamu dibunuh di jalan Allah)" maksudnya dalam berjihad "(atau meninggal)" dibaca *muttum* atau *mittum* berasal dari *maata-yamuutu*; artinya didatangi oleh kematian di dalam berjihad "(maka ampunan)" yang kamu peroleh "(dari Allah)" terhadap dosa-dosamu "(dan rahmat)" daripada-Nya bagi kamu atas demikian itu. Lam serta kalimat yang dimasukinya menjadi jawab qasam di samping menjadi mubtada yang khabarnya ialah: "(benar-benar lebih baik dari apa yang mereka kumpulkan)" dari harta dunia; memakai ya atau ta.

**Jalalayn 3:158 (269 kar).** "(Sungguh sekiranya)" lam berarti sumpah "(kamu meninggal)" dibaca *muttum* atau *mittum* "(atau terbunuh)" dalam peperangan atau lainnya "(maka hanya kepada Allahlah)" dan bukan kepada selain-Nya "(kamu akan dihimpun)" di akhirat di mana amal perbuatanmu akan dibalas-Nya.

**Jalalayn 3:159 (1.093 kar — terpanjang Jalalayn rentang ini).** "(Maka berkat)" ma merupakan tambahan "(rahmat dari Allah kamu menjadi lemah lembut)" hai Muhammad "(kepada mereka)" sehingga kamu hadapi pelanggaran mereka terhadap perintahmu itu dengan sikap lunak "(dan sekiranya kamu bersikap keras)" artinya akhlakmu jelek tidak terpuji "(dan berhati kasar)" hingga kamu mengambil tindakan keras terhadap mereka "(tentulah mereka akan menjauhkan diri dari sekelilingmu, maka maafkanlah mereka)" atas kesalahan yang mereka perbuat "(dan mintakanlah ampunan bagi mereka)" atas kesalahan-kesalahan itu hingga Kuampuni "(serta berundinglah dengan mereka)" artinya mintalah pendapat atau buah pikiran mereka "(mengenai urusan itu)" yakni urusan peperangan dan lain-lain demi mengambil hati mereka, dan agar umat meniru sunah dan jejak langkahmu, maka Rasulullah saw. banyak bermusyawarah dengan mereka. "(Kemudian apabila kamu telah berketetapan hati)" untuk melaksanakan apa yang kamu kehendaki setelah bermusyawarah itu "(maka bertawakallah kepada Allah)" artinya percayalah kepada-Nya. "(Sesungguhnya Allah menyukai orang-orang yang bertawakal)" kepada-Nya.

**Jalalayn 3:160 (577 kar).** "(Jika Allah menolong kamu)" terhadap musuhmu seperti di perang Badar "(maka tak ada orang yang akan mengalahkan kamu, sebaliknya jika Dia membiarkan kamu)" tanpa memberikan pertolongan seperti waktu perang Uhud "(maka siapakah lagi yang dapat menolongmu setelah itu)" artinya setelah kekalahan itu, maksudnya tak ada lagi. "(Hanya kepada Allahlah)" bukan kepada lain-Nya "(orang-orang beriman itu harus bertawakal)". **Ekor Jalalayn 3:160 memuat asbab ayat BERIKUTNYA (3:161), bukan asbab 3:160:** "Ayat berikut ini diturunkan ketika hilangnya sehelai permadani merah di waktu perang Uhud lalu sebagian orang mengatakan barangkali Nabilah yang mengambilnya" — lihat §5.8 (rujukan maju ke dossier 3:161–165).

**Mokhtasar 3:156 (874 kar).** Wahai orang-orang yang beriman dengan Allah dan mengikuti Rasul-Nya, janganlah kalian menjadi seperti orang kafir dari golongan munafik. Mereka mengatakan kepada sanak kerabat mereka yang bepergian untuk mencari rezeki atau berperang kemudian meninggal atau terbunuh, "Seandainya mereka berada di sisi kami dan tidak pergi ke sana, niscaya mereka tidak akan mati dan tidak akan terbunuh." Allah meletakkan keyakinan ini di dalam hati mereka agar penyesalan mereka semakin kuat. Hanya Allah sajalah yang dapat menghidupkan dan mematikan menurut kehendak-Nya. Takdir Allah tidak dapat dihalang-halangi oleh duduknya seseorang di rumahnya, dan tidak dapat dipercepat oleh keberangkatannya ke medan perang. Allah Maha Melihat apa yang kalian perbuat. Tidak ada satu pun perbuatan kalian yang luput dari pengawasan-Nya. Dan Dia akan memberi kalian balasan yang setimpal dengannya.

**Mokhtasar 3:157 (351 kar).** Dan sungguh jika kalian — wahai orang-orang mukmin — terbunuh atau meninggal dunia di jalan Allah, niscaya Allah akan memberikan ampunan yang sangat besar bagi kalian, dan akan melimpahkan kasih sayang-Nya kepada kalian. Dan itu lebih baik bagi kalian dibanding dunia ini beserta seluruh kenikmatan sementara yang bisa dikumpulkan oleh para penduduknya.

**Mokhtasar 3:158 (178 kar).** Dan sungguh jika kalian mati dalam kondisi apa pun atau terbunuh, maka kepada Allah kalian semua akan dikembalikan untuk diberi balasan yang setimpal dengan amal perbuatan kalian.

**Mokhtasar 3:159 (741 kar).** Maka disebabkan oleh rahmat yang besar dari Allah-lah akhlak kamu — wahai Nabi — menjadi lunak kepada sahabat-sahabatmu. Seandainya engkau menunjukkan sikap kasar dalam ucapan dan tindakanmu, serta mempunyai hati yang keras, niscaya mereka akan pergi meninggalkanmu. Oleh karena itu maafkanlah kekurangan mereka dalam bersikap kepadamu. Mohonkanlah ampunan untuk mereka dan Allah. Bermusyawarahlah dengan mereka untuk membahas masalah-masalah yang perlu dimusyawarahkan. Kemudian apabila kamu sudah bertekad melakukan sebuah keputusan setelah bermusyawarah, maka kerjakanlah dan berserah dirilah kepada Allah. Sesungguhnya Allah menyukai orang-orang yang berserah diri kepada-Nya, dan Dia memberikan bimbingan serta dukungan-Nya kepada mereka.

**Mokhtasar 3:160 (507 kar).** Apabila Allah mendukung kalian dengan memberikan bantuan dan pertolongan-Nya, maka tidak ada seorang pun yang dapat mengalahkan kalian, sekalipun seluruh penduduk bumi bergabung untuk melawan kalian. Dan apabila Dia tidak menolong kalian dan menyerahkan urusan kalian kepada diri kalian sendiri, maka tidak ada seorang pun yang dapat menolong kalian selain Allah. Karena kemenangan ada di tangan Allah semata, maka hanya kepada Allah-lah hendaknya orang-orang yang beriman bersandar, bukan kepada yang lain.

**Wajiz — catatan tambahan (D-4551).** Wajiz 3:156: usai menjelaskan peristiwa Perang Uhud, Allah lalu menjabarkan tuntunan yang harus diikuti oleh orang yang beriman. Wahai orang-orang yang beriman! Janganlah kamu seperti orang-orang kafir, yakni orang munafik yang mengatakan kepada saudara-saudaranya seketurunan maupun seiman, apabila mereka mengadakan perjalanan di bumi atau pergi berperang, "Sekiranya mereka tetap bersama kita, tidak ikut berperang, tentulah mereka tidak mati dan tidak terbunuh." Akibat perkataan yang demikian itu, Allah hendak menimbulkan rasa penyesalan yang besar di hati mereka. Allah menghidupkan dan mematikan siapa yang dikehendaki-Nya sesuai dengan ketetapan-Nya, dan Allah Maha Melihat apa yang kamu kerjakan, yang kamu tampakkan maupun yang kamu sembunyikan. Wajiz 3:157: setelah diberikan tuntunan secara umum, ayat ini memberikan penegasan kepada orang-orang yang beriman, dan sungguh, sekiranya kamu gugur di jalan Allah atau mati dengan sebab apa pun, sungguh, pastilah ampunan Allah dan rahmat-Nya lebih baik bagimu daripada apa, yakni harta rampasan, yang mereka, orang-orang kafir kumpulkan. Wajiz 3:158: dan sungguh, sekiranya kamu mati di rumah atau di mana pun, atau gugur dalam peperangan, pastilah kepada Allah kamu dikumpulkan untuk diberi balasan sesuai amal yang kamu kerjakan. Wajiz 3:159: setelah memberi kaum mukmin tuntunan secara umum, Allah lalu memberi tuntunan secara khusus dengan menyebutkan karunia-Nya kepada Nabi Muhammad. Maka berkat rahmat yang besar dari Allah, engkau berlaku lemah lembut terhadap mereka yang melakukan pelanggaran dalam Perang Uhud. Sekiranya engkau bersikap keras, buruk perangai, dan berhati kasar, tidak toleran dan tidak peka terhadap kondisi dan situasi orang lain, tentulah mereka menjauhkan diri dari sekitarmu. Karena itu maafkanlah, hapuslah kesalahan-kesalahan mereka dan mohonkanlah ampunan kepada Allah untuk mereka, dan bermusyawarahlah dengan mereka dalam urusan itu, yakni urusan peperangan dan hal-hal duniawi lainnya, seperti urusan politik, ekonomi, dan kemasyarakatan. Kemudian, apabila engkau telah membulatkan tekad untuk melaksanakan hasil musyawarah, maka bertawakallah kepada Allah, dan akuilah kelemahan dirimu di hadapan Allah setelah melakukan usaha secara maksimal. Sungguh, Allah mencintai orang yang bertawakal. Wajiz 3:160: ayat sebelumnya diakhiri dengan perintah bertawakal kepada Allah, satu-satunya penentu keberhasilan dan kegagalan. Jika Allah menolong kamu, maka tidak ada siapa pun dan apa pun yang dapat mengalahkanmu, tetapi jika Allah membiarkan kamu, tidak memberi pertolongan, maka siapa yang dapat menolongmu setelah itu? Pasti tidak ada. Karena itu, hendaklah kepada Allah saja orang-orang mukmin bertawakal, mengakui kelemahan diri di hadapan Allah setelah melakukan usaha secara maksimal.

### §5.6 — Shihab vs Muntakhab (D-1472)

| Ayat | Shihab (kar) | Muntakhab (kar) | Verbatim? |
|---|---|---|---|
| 3:156 | 568 | 569 | TIDAK (strong) |
| 3:157 | 217 | 218 | TIDAK (strong) |
| 3:158 | 211 | 212 | TIDAK (strong) |
| 3:159 | 2.080 | 2.081 | TIDAK (strong) |
| 3:160 | 410 | 411 | TIDAK (strong) |
| **Total** | **3.486** | **3.491** | **5/5 strong** |

**D-1472 kini 194/194 strong** (189+5). Selisih verbatim di kelima ayat hanya titik akhir "." di Muntakhab (Shihab tanpa titik akhir) — dikupas strong-normalizer.

### §5.7 — Ujaran malaikat 3:47 (E8) — TETAP TERBUKA

Hitung "malaikat" (case-insensitive) per tafsir per ayat:

| Tafsir | 3:156 | 3:157 | 3:158 | 3:159 | 3:160 | Total |
|---|---|---|---|---|---|---|
| Hamka | 0 | 0 | 0 | 1 | 0 | 1 |
| Mishbah | 0 | 0 | 0 | 0 | 0 | 0 |
| Tahlili | 0 | 0 | 0 | 0 | 0 | 0 |
| Jalalayn | 0 | 0 | 0 | 0 | 0 | 0 |
| Mokhtasar | 0 | 0 | 0 | 0 | 0 | 0 |
| Wajiz | 0 | 0 | 0 | 0 | 0 | 0 |
| Shihab | 0 | 0 | 0 | 0 | 0 | 0 |
| Muntakhab | 0 | 0 | 0 | 0 | 0 | 0 |
| Ringkas | 0 | 0 | 0 | 0 | 0 | 0 |

"Jibril" (case-insensitive) = **0 di semua tafsir rentang ini**. **E8 tetap TERBUKA s.d. 3:160** (D-4556). **Satu hit "malaikat" baru rentang ini — di Hamka 3:159:** "diapun keturunan Adam sama dengan kita, bukan malaikat yang diutus dari langit dan bukan bangsajin" — konteksnya adalah penegasan bahwa Nabi Muhammad adalah manusia biasa (keturunan Adam), bukan malaikat yang diutus dari langit. **Bukan kelanjutan/penutup ujaran malaikat 3:47.** Tidak ada ujaran malaikat yang ditutup pada rentang ini.

### §5.8 — Asbab al-nuzul (10 pola)

Kesepuluh pola diterapkan pada Hamka, Mishbah, tahlili (equran + surahquran), ringkas/Wajiz, Jalalayn, Mokhtasar, Shihab, Muntakhab: "asbab", "sebab turun", "turun berkenaan dengan", "diturunkanlah ayat ini", "turunnya ayat", "sebab", "diturunkan", "turunlah ayat", "ayat ini turun", "turun ketika". **TIDAK ADA klaim asbab formal baru pada rentang ini** (D-4554).

**Hit-hit yang diadjudikasi — semuanya BUKAN klaim asbab, kecuali tiga butir nuzul TAHAN DRAF di bawah:**

- Hamka — "sebab" (ci): 156: 4, 157: 4, 159: 24, 160: 11 — semuanya kausal ("Sebab itu dalam sambungan ayat, Tuhan berfirman..."; "Sebab-musabab orang mati bermacam-macam, tetapi putusnya nyawa hanya satu"; "sebab ibu Abdullah (nenek Nabi s.a.w.) berasal dari Bani Najjar"; "Sebab itulah..."; "Itu sebabnya di dalam perang dipentingkan benar menyelidiki medan"; "Oleh sebab itu, maka komandan wajib..."). "diturunkan" (ci): 159: 2 — satu adalah "Surat as-Syura diturunkan di Makkah" (tentang QS 42, bukan 3:159); satu lagi adalah klaim nuzul "Ayat ini diamalkan oleh Rasul sebelum diturunkan" (butir nuzul 2b di bawah). "turun" (ci): 159: 7 — sebagian besar substring "keturunan" (×2: "keturunan Adam", "dinasti keturunan Umaiyah") + "Ilham Ilahi telah turun" (ilham saat Khandaq) + "hidayatNya selalu turun" + klaim nuzul "baru turun sesudah perang Uhud" (butir nuzul 2a di bawah) + 2 hit "diturunkan" yang sama (substring); 160: 2 — "Tuhan akan turun tangan" (idiom) dan "hujan terlalu banyak turun" (cuaca).
- Mishbah — "sebab" (ci): 156: 3 (kutipan terjemahan "sesuai ketetapan-Nya baik menyangkut sebab, waktu maupun tempatnya" + uraian kausal), 159: 9 (kutipan ayat "Maka disebabkan rahmat dari Allahlah..." + uraian kausal), 160: 3 ("menuntut penggunaan segala sebab atau sarana pencapaian tujuan" + uraian kausal); "turun"/"diturunkan" (ci) = 0 di kelima blok, kecuali "turunnya ayat" ×1 di blok 159 (butir nuzul 1 di bawah).
- Surahquran — tahlili 156 "sebab" ×1 ("menurut waktu, tempat dan sebab yang telah ditetapkan" — isi ayat); Wajiz 157 "sebab" ×1 ("mati dengan sebab apa pun" — isi ayat); ringkas 157 "sebab" ×1 (sama); tahlili 158 "sebab" ×1 ("mati atau gugur dengan sebab apa saja" — isi ayat); Mokhtasar 159 "sebab" ×1 ("Maka disebabkan oleh rahmat yang besar dari Allah-lah..." — isi ayat); Shihab 159 "sebab" ×2 ("Sebagai wujud kasih sayang Allah..." + "Oleh sebab itu, lupakanlah kesalahan mereka" — kutipan terjemahan + kausal); Muntakhab 159 "sebab" ×2 (sama); Jalalayn 160 "diturunkan" ×1 (rujukan maju asbab 3:161, lihat bawah).
- Pola "asbab", "sebab turun", "turun berkenaan dengan", "diturunkanlah ayat ini", "turunlah ayat", "ayat ini turun", "turun ketika" = **0 hit** di semua tafsir rentang ini.

**TIGA butir nuzul — TAHAN DRAF, adjudikasi diserahkan ke koordinator (D-4555):**

1. **Mishbah 3:159 — pola "turunnya ayat" ×1:** "...walaupun dari segi konteks turunnya ayat, mempunyai makna tersendiri yang berkaitan dengan perang Uhud." Keterangan konteks turunnya ayat (Uhud), BUKAN narasi peristiwa pemicu tertentu. Dicatat sebagai keterangan konteks nuzul, TAHAN DRAF; koordinator memutuskan apakah ini dihitung klaim asbab formal.
2. **Hamka 3:159 — DUA klaim nuzul:** (a) "Jika ayat perintah mengajak bermusyawarat itu baru turun sesudah perang Uhud" — klaim kronologi (ayat perintah musyawarah itu baru turun sesudah Uhud); (b) "Ayat ini diamalkan oleh Rasul sebelum diturunkan" — klaim Nabi mengamalkan isi ayat sebelum ayat itu diturunkan. Keduanya klaim nuzul terpisah, TAHAN DRAF.
3. **Jalalayn 3:160 ekor — asbab untuk ayat BERIKUTNYA (3:161), bukan untuk 3:160:** "Ayat berikut ini diturunkan ketika hilangnya sehelai permadani merah di waktu perang Uhud lalu sebagian orang mengatakan barangkali Nabilah yang mengambilnya" — asbab masyhur ghulūl/permadani merah untuk 3:161. Dicatat sebagai rujukan maju untuk dossier 3:161–165; BUKAN klaim asbab untuk 3:160.

**Narasi implisit (tanpa frasa "turun") — tidak ada yang baru rentang ini.**

Semua asbab tetap TAHAN DRAF sampai verifikasi dari sumber asbab primer (§11 C).

## §6 — Keputusan dan status akhir

| Butir | Status |
|---|---|
| Token | 105 (36/14/7/30/18); kumulatif Surah 3 = 2.755; Juz 4 = 1.178; total lab = 8.871 + 29 Fatihah |
| Akar baru | 5 (f-ẓ-ẓ, gh-l-ẓ, gh-z-w, kh-dh-l, l-y-n); total lab 549 → 554 (544 T, 10 D) — DIKUNCI koordinator 2026-12-01 |
| Saksi ẓarf baru | *ʿindanā* 3:156:19 → saksi 101; *idhā* 3:156:10 → saksi 102; *fa-idhā* 3:159:22 → saksi 103; saksi bebas berikutnya 104 |
| Halaman | **71 BARU (dibuka 3:158)** |
| Rukuk | **58 BARU (dibuka 3:156)** |
| Rubʿ | 28 berlanjut (dibuka 3:153) |
| Bimas | GAGAL ke-32; lubang 145 ayat (3:16–160); 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Hamka | 5/5 (40.952 kar; proper 38.930 kar; halaman 962–977 DRAF; segmen 157–158 GABUNG; blok kutip 160: 1.353 kar; `(pangkal ayat 157)` kedua = kutipan silang QS 4:157, bukan penanda segmen) |
| Mishbah | 4 blok untuk 5 ayat (157–158 GABUNG — TIDAK SEIMBANG penuh); KELOMPOK VIII berlanjut |
| Tahlili | 5/5 (pola Arab TIDAK MUNCUL; 157, 158, 159, 160 norm-sama; 156 hanya gaya kutip) |
| Ringkas | 5/5 (= Wajiz verbatim; F-334 TEMUAN 1 jendela di 3:159 — pengecualian kutipan terjemahan + glos bersama; status TIDAK BERUBAH, DIADJUDIKASI) |
| Jalalayn | 5/5 (ekor 3:160 memuat asbab 3:161 — rujukan maju) |
| Mokhtasar | 5/5 |
| D-1472 | 194/194 strong |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah) |
| E8 | TERBUKA s.d. 3:160 (1 hit "malaikat" baru di Hamka 3:159 — penegasan Nabi manusia, bukan penutup ujaran; "Jibril" = 0) |
| Asbab | TIDAK ADA klaim formal baru; TIGA butir nuzul TAHAN DRAF (Mishbah 159 "konteks turunnya ayat"; Hamka 159 "baru turun sesudah perang Uhud" + "diamalkan sebelum diturunkan"); rujukan maju asbab 3:161 (Jalalayn, permadani merah) |
| Nomor D berikutnya | D-4565 |

## §7 — Butir DRAF (D-4470–D-4564, 95 butir)

### §7.1 — Teks dan terjemahan (D-4470–D-4490)

| No. | Butir | Bukti |
|---|---|---|
| D-4470 | Token 36/14/7/30/18 = 105; kumulatif Surah 3 = 2.755; Juz 4 = 1.178; total lab = 8.871 + 29 Fatihah; spasi mentah 113 − 8 tanda mandiri = 105; 3:156 terpanjang (36 token, 321 kar), 3:158 terpendek (7 token, 60 kar) | §3.1 |
| D-4471 | Codepoint rentang ini + kumulatif Surah 3 (U+06E2 28→29, U+06E6 24→26, U+06E5 22, U+06E7 6, U+06ED 1, U+0654 29, tatweel 35; syaddah 32, dagger 3, waslah 22, maddah 1, U+06DF 10, sukun 54, fathatan 3, dammatan 4, kasratan 1, U+06E2 1, U+06E6 2; U+06D5 = 0 di seluruh berkas Tanzil) | §3.2; `analisis-teks-3-156-160-posisi.json` |
| D-4472 | QC tatweel 3:156 kata #1 `yāayyuhā` (+1); QC strict 4/5 (5/5 sesudah strip tatweel); total 1 tatweel tambahan; seri Surah 3: 39/155 | §3.8(a) |
| D-4473 | AQC tambahan U+06ED ×5 (3:156 #16, #27, #36 — sesudah fatḥatan; 3:157 #8, #12 — sesudah ḍammatan) + U+06E2 ×1 (3:159 #2 — sesudah kasratan); AQC strict 2/5 (3:158, 3:160 identik); waqf AQC = Tanzil 5/5; TIDAK ada pola penghapusan rentang ini | §3.8(b) |
| D-4474 | Bimas gagal ke-32 (403 ×2, badan 34 byte `{"code":403,"message":"Forbidden"}`; shell Angular 4.999 byte — ukuran sama dengan lubang ke-13 s.d. ke-31); lubang 145 ayat (3:16–160); 2019/latin/catatan kaki/waqf TIDAK TERSEDIA | §3.3–§3.5; `bimas-3-156-attempt.json`, `bimas-quran-3-156-attempt.json`, `bimas-site-3-attempt-156-160.html` |
| D-4475 | Saheeh: panjang 374/148/67/336/159 kar; `<sup>` 0 semua; petik `"` 2 di 3:156, 0 di ayat lain | §3.6 |
| D-4476 | R33: panjang 444/208/84/459/246 kar; `<sup>` 0/1/0/1/0; petik 2 di 3:156, 0 di ayat lain; pra-2019 (AQC id.indonesian): panjang 509/160/88/445/284 kar; `<sup>` 0 semua; petik 2 di 3:156, 0 di ayat lain; U+00AD = 0 di mana-mana | §3.7 |
| D-4477 | Waqf 3:156 ۗ sesudah kata QAC #29, ۗ sesudah kata QAC #32 | §3.1 |
| D-4478 | Waqf 3:157 tidak ada; 3:158 tidak ada | §3.1 |
| D-4479 | Waqf 3:159 ۖ sesudah kata QAC #6, ۖ sesudah kata QAC #14, ۖ sesudah kata QAC #21, ۚ sesudah kata QAC #26 | §3.1 |
| D-4480 | Waqf 3:160 ۖ sesudah kata QAC #6, ۗ sesudah kata QAC #14 | §3.1 |
| D-4481 | Halaman 71 BARU (dibuka 3:158); 3:156–157 halaman 70, 3:158–160 halaman 71 | §3.8(g) |
| D-4482 | Rukuk 58 BARU (dibuka 3:156); 3:156–160 rukuk 58 | §3.8(g) |
| D-4483 | Rubʿ 28 berlanjut (dibuka 3:153); juz 4, hizb 7 berlanjut | §3.8(g) |
| D-4484 | Waqf kumulatif 658 (ۖ212/ۗ179/ۚ226/ۙ6/ۘ4/ۛ4/۞27; delta ۖ+4, ۗ+3, ۚ+1); Surah 3 saja 168 (ۖ51/ۗ62/ۚ47/۞8) | §3.8(g) |
| D-4485 | Bayna tombol mentah 37/14/7/30/18; sesudah gabung *yā* + *ayyuhā*, 3:156 = 36 = QAC 5/5; meta Bayna = hitungan tombol mentah (37 untuk 3:156); 0 data-r mismatch vs QAC; 0 Bayna-r pada lokus QAC-tanpa-akar; waqf Bayna = Tanzil 5/5 | §3.8(c) |
| D-4486 | R33 vs pra-2019: 156 R33 "Wahai orang-orang yang beriman!" + "mengatakan kepada saudara-saudaranya" + "apabila mereka mengadakan perjalanan di bumi atau berperang" + "(Dengan perkataan) yang demikian itu, karena Allah hendak menimbulkan rasa penyesalan di hati mereka" + "Allah Maha Melihat apa yang kamu kerjakan" vs pra-2019 "Hai orang-orang yang beriman," + "orang-orang kafir (orang-orang munafik) itu" + "mengatakan kepada saudara-saudara mereka" + "apabila mereka mengadakan perjalanan di muka bumi atau mereka berperang" + "Kalau mereka tetap bersama-sama kita" + "Akibat (dari perkataan dan keyakinan mereka) yang demikian itu, Allah menimbulkan rasa penyesalan yang sangat di dalam hati mereka" + "Dan Allah melihat apa yang kamu kerjakan"; 157 R33 "Dan sungguh, sekiranya kamu gugur di jalan Allah atau mati," + "sungguh, pastilah ampunan Allah dan rahmat-Nya lebih baik (bagimu) daripada apa (harta rampasan) yang mereka kumpulkan" vs pra-2019 "Dan sungguh kalau kamu gugur di jalan Allah atau meninggal, tentulah ampunan Allah dan rahmat-Nya lebih baik (bagimu) dari harta rampasan yang mereka kumpulkan"; 158 R33 "Dan sungguh, sekiranya kamu mati atau gugur, pastilah kepada Allah kamu dikumpulkan" vs pra-2019 "Dan sungguh jika kamu meninggal atau gugur, tentulah kepada Allah saja kamu dikumpulkan"; 159 R33 "Maka berkat rahmat Allah engkau (Muhammad) berlaku lemah lembut" + "Sekiranya engkau bersikap keras dan berhati kasar" + "tentulah mereka menjauhkan diri dari sekitarmu" + "Karena itu maafkanlah mereka dan mohonkanlah ampunan untuk mereka, dan bermusyawarahlah dengan mereka dalam urusan itu" + "Kemudian, apabila engkau telah membulatkan tekad, maka bertawakallah kepada Allah. Sungguh, Allah mencintai orang yang bertawakal" vs pra-2019 "Maka disebabkan rahmat dari Allah-lah kamu berlaku lemah lembut" + "Sekiranya kamu bersikap keras lagi berhati kasar" + "tentulah mereka menjauhkan diri dari sekelilingmu" + "Karena itu maafkanlah mereka, mohonkanlah ampun bagi mereka, dan bermusyawaratlah dengan mereka dalam urusan itu" + "Kemudian apabila kamu telah membulatkan tekad, maka bertawakkallah kepada Allah. Sesungguhnya Allah menyukai orang-orang yang bertawakkal kepada-Nya" — pra-2019 memuat **"bermusyawaratlah"** (satu *h*) dan **"bertwakkal"** (satu *a*); 160 R33 "Jika Allah menolong kamu, maka tidak ada yang dapat mengalahkanmu" + "tetapi jika Allah membiarkan kamu (tidak memberi pertolongan), maka siapa yang dapat menolongmu setelah itu?" + "Karena itu, hendaklah kepada Allah saja orang-orang mukmin bertawakal" vs pra-2019 "Jika Allah menolong kamu, maka tak adalah orang yang dapat mengalahkan kamu" + "jika Allah membiarkan kamu (tidak memberi pertolongan), maka siapakah gerangan yang dapat menolong kamu (selain) dari Allah sesudah itu?" + "Karena itu hendaklah kepada Allah saja orang-orang mukmin bertawakkal" | §3.7; `banding-3-156-160.txt` |
| D-4487 | Hitungan codepoint rentang: syaddah 32, dagger 3, waslah 22, maddah 1, U+06DF 10, sukun 54, fathatan 3, dammatan 4, kasratan 1, U+06E2 1, U+06E6 2, U+06E5 0, U+06E7 0, U+06ED 0, U+06D5 0, U+0654 0, tatweel 0 | §3.2 |
| D-4488 | Posisi codepoint per kata QAC (§3.2): 156 — syaddah #1,2,6,16,17,25,30,33; dagger #1,9,26; waslah #2,6,13,25,30,33; maddah #1; sukun #9×2,#13×2,#14,#17,#24,#27,#29,#31,#35; U+06DF #3,5,7,8,11,15,18,21,23; fathatan #16,27; dammatan #36; U+06E6 #31; 157 — syaddah #5,7,9,10,13×2; waslah #5,10; sukun #2×2,#6,#7,#8,#11,#12,#14; dammatan #8,11,12; 158 — syaddah #2×2,#6; waslah #6; sukun #2,#3,#4×2,#7; 159 — syaddah #3,4,9,12,24,26,27,28,29,30; waslah #4,11,12,15,17,21,26,28,30; sukun #2,#6,#7,#11×2,#13,#14,#15,#16×2,#17×3,#18,#19×2,#21×2,#23,#24,#30; U+06DF #12; fathatan #9; kasratan #2; 160 — syaddah #3,11,13,16,17; waslah #3,11,16,18; sukun #2,#6,#8×3,#14,#17,#18×2; U+06E2 #13; U+06E6 #14 | §3.2; `analisis-teks-3-156-160-posisi.json` |
| D-4489 | QAC `words` array = 36/14/7/30/18 = QAC; waqf QC = Tanzil 5/5; QC total kar 922 vs Tanzil 921 (selisih 1 tatweel) | §3.8(a) |
| D-4490 | AQC `quran-uthmani` strict 2/5 (3:158, 3:160 identik); waqf AQC = Tanzil 5/5; AQC page 70/71, ruku 58, hizbQuarter 28, juz 4 — sepakat dengan QC | §3.8(b), §3.8(g) |

### §7.2 — Anotasi (D-4491–D-4522)

| No. | Butir | Bukti |
|---|---|---|
| D-4491 | ʾ-l-h ×11 DRAF (3:156:25, 3:156:30, 3:156:33, 3:157:5, 3:157:10, 3:158:6, 3:159:4, 3:159:26, 3:159:28, 3:160:3, 3:160:16) — A1 TAHAN DRAF | §4.1–§4.2 |
| D-4492 | Akar baru f-ẓ-ẓ (*faẓẓan* 3:159:9; tulen 1 di Tanzil — hanya 3:159:9) | §4.3, §4.7 |
| D-4493 | Akar baru gh-l-ẓ (*ghalīẓa* 3:159:10; tulen 13 di Tanzil — QAC-verifikasi 9:73:6, 48:29:36) | §4.3, §4.7 |
| D-4494 | Akar baru gh-z-w (*ghuzzan* 3:156:16; tulen 1 di Tanzil — hanya satu kata ber-غز di seluruh Qur'an; FP 83:30:4 = gh-m-z) | §4.3, §4.7 |
| D-4495 | Akar baru kh-dh-l (*yakhdhul'kum* 3:160:8; tulen 3 di Tanzil — QAC-verifikasi 17:22:9, 25:29:11) | §4.3, §4.7 |
| D-4496 | Akar baru l-y-n (*linta* 3:159:5; tulen 4 di Tanzil — QAC-verifikasi 20:44:4, 39:23:15, 59:5:4) | §4.3, §4.7 |
| D-4497 | Total akar lab 549 → 554 (544 T, 10 D) bila 5 akar baru dikunci koordinator | §4.3 |
| D-4498 | *ʿindanā* 3:156:19 (LOC, akar ʿ-n-d) = saksi 101 (DIKUNCI koordinator 2026-12-01; berkonten T; penomoran per-lokus B2; preseden saksi ʿinda 76/77/82) | §4.5, §9.2 |
| D-4499 | *idhā* 3:156:10 (T, tanpa akar) = saksi 102 (DIKUNCI koordinator 2026-12-01; kata berbeda dari *idh*; penomoran per-lokus B2; preseden saksi 9 *wa-idhā* 2:117:4, 26 *idhā* 2:156:2, 96/97 *wa-idhā* 3:119:9/13, 98 *idhā* 3:135:2, 99 *idhā* 3:152:9) | §4.5, §9.2 |
| D-4500 | *fa-idhā* 3:159:22 (REM+T, tanpa akar) = saksi 103 (DIKUNCI koordinator 2026-12-01; preseden *fa-idhā* saksi 49, 2:196:34) | §4.5, §9.2 |
| D-4501 | Tidak ada lokus *idh* atau *wa-idh* pada rentang ini; aturan maju D-1509/B5 tidak terpicu | §4.5 |
| D-4502 | Bayna: 0 mismatch; 0 Bayna-r pada lokus QAC-tanpa-akar | §3.8(c), §4.7 |
| D-4503 | QAC 105/105 halaman morfologi berhasil (tanpa kekurangan); 0 tanpa head, 0 tanpa tokenline, 41 tanpa akar | §4.7 |
| D-4504 | ʾ-m-n dua lema (*āmana* 3:156:3; *muʾmin* 3:160:18) | §4.2 |
| D-4505 | m-w-t dua lema (*māta* 3:156:21, 3:157:7, 3:158:2; *amāta* 3:156:32) | §4.2 |
| D-4506 | gh-f-r dua lema (*maghfirah* 3:157:8; *istaghfara* 3:159:17) | §4.2 |
| D-4507 | w-k-l dua lema (*tawakkala* 3:159:24, 3:160:17; *mutawakkil* 3:159:30) | §4.2 |
| D-4508 | Komposisi 64 berkonten (53 T + 11 D) + 41 fungsi + 0 nama diri = 105; per ayat: 156 — 23 (20 T + 3 D) + 13 fungsi; 157 — 9 (7 T + 2 D) + 5 fungsi; 158 — 4 (3 T + 1 D) + 3 fungsi; 159 — 19 (16 T + 3 D) + 11 fungsi; 160 — 9 (7 T + 2 D) + 9 fungsi; 39 akar berbeda, 43 lema | §4.2 |
| D-4509 | **Koreksi pencatatan (bukan perubahan klasifikasi):** hitungan awal 10 lokus DRAF salah — *l-lahi* 3:159:4 adalah lokus DRAF ke-11 (ʾ-l-h, A1), bukan TERVALIDASI; komposisi menjadi 64 berkonten (53 T + 11 D) + 41 fungsi | §4.2 |
| D-4510 | Terjemahan lema §4.8 (DIKUNCI koordinator 2026-12-01): f-ẓ-ẓ *faẓẓ* "kasar (dalam ucapan)"; gh-l-ẓ *ghalīẓ* "kasar/keras (hati)"; gh-z-w *ghāzin* "pejuang (yang berperang)"; kh-dh-l *khadhala* "membiarkan (tidak menolong)/mengecewakan"; l-y-n *lāna* "lemah lembut" | §4.8 |
| D-4511 | 0-hit pola eksak `| akar |` atas 628 berkas `.md` di hidden_files: hanya 5 akar baru 0-hit; 34 akar lain HIT (terkecil HIT: f-ḍ-ḍ 2, ḥ-s-r 3, w-k-l 3) | §4.3–§4.4 |
| D-4512 | Lema *ghāzin* untuk *ghuzzan* 3:156:16 (jamak dari partisip aktif *ghāzin*; preseden lema partisip *muʾmin*/*muttaqī*) | §4.2, §4.6 |
| D-4513 | Lema *akh* untuk *li-ikhwānihim* 3:156:9 (preseden 3:103:19); *ʿinda* untuk *ʿindanā* 3:156:19; *aḥyā* untuk *yuḥyī* 3:156:31 (bentuk IV) | §4.2, §4.6 |
| D-4514 | Lema *lāna* untuk pasif *linta* 3:159:5; *infaḍḍa* untuk *la-infaḍḍū* 3:159:12 (f-ḍ-ḍ sudah ada dari 3:14:12 *fiḍḍah*; QAC dictionary 9×: VII *infaḍḍa* 3×, nomina *fiḍḍah* 6× — dossier 3:11–15); *ḥashara* untuk pasif *tuḥsharūna* 3:158:7 | §4.2, §4.6 |
| D-4515 | Pasif → lema aktif *qatala*: *qutilū* 3:156:23, *qutiltum* 3:157:2, 3:158:4 (preseden 3:144:13) | §4.2, §4.6 |
| D-4516 | Tidak ada nama diri pada rentang ini; tidak ada lokus ʾ-kh-r/n-w-r/dh-w-y (A1 tidak terpicu selain ʾ-l-h) | §4.2 |
| D-4517 | Tidak ada lokus *kullamā*/*ṣ-l-w*/*f-ʾ-y*/*nidāʾ* pada rentang ini (B4, A11, F4, B3 tidak terpicu) | §2 |
| D-4518 | Verifikasi f-ẓ-ẓ: 1 kandidat subsekuens, 1 tulen (3:159:9) — satu-satunya kata ber-فظظ dalam Qur'an | §4.7 |
| D-4519 | Verifikasi gh-l-ẓ: 13 kandidat subsekuens, 13 tulen (3:159:10; 4:21:11, 4:154:19, 9:73:6, 9:123:11, 11:58:14, 14:17:16, 31:24:7, 33:7:17, 41:50:32, 48:29:36, 66:6:13, 66:9:6 — QAC-verif 9:73:6, 48:29:36) | §4.7 |
| D-4520 | Verifikasi gh-z-w: pencarian subsekuens melewatkan lokus (wāw lemah terealisasi sebagai alif maqṣūra dalam *ghuzzan*); pencarian bertarget: hanya satu kata ber-غز di seluruh Qur'an (3:156:16); kandidat 83:30:4 *yataghāmazūna* = FP (gh-m-z) | §4.7 |
| D-4521 | Verifikasi kh-dh-l: 3 kandidat subsekuens, 3 tulen (3:160:8; 17:22:9 *makhdhūlan*, 25:29:11 *khadhūlan* — QAC-verif) | §4.7 |
| D-4522 | Verifikasi l-y-n: pencarian subsekuens tidak berguna (2.994 kandidat); verifikasi QAC bertarget: 4 tulen (3:159:5 *linta*; 20:44:4 *layyinan*, 39:23:15 *talīnu*, 59:5:4 *līnah* — QAC-verif) | §4.7 |

### §7.3 — Tafsir (D-4523–D-4555)

| No. | Butir | Bukti |
|---|---|---|
| D-4523 | Hamka 3:156 — kufur = tidak mau menerima kenyataan kebenaran; ucapan "kalau saja dia tidak pergi, tentu dia tidak akan mati" mengandung kufur; ajal sudah tertulis (bandingkan 3:145); mati di medan perang dengan niat jihad = syahid; mati di perantauan dalam iman; perempuan mati melahirkan ("mati bungkus"); husnul khatimah; 3.134 kar, proper 3.035, hal. 962–963 | §5.1.1, §5.1.3 |
| D-4524 | Hamka 3:157–158 (segmen GABUNG) — mujahidin mati di medan perang, di perantauan, saat melahirkan, dalam kecelakaan pesawat; ampunan dan rahmat lebih baik dari yang mereka kumpulkan; nilai hidup pada tujuannya ("membina tujuan hidup" = jihad fi-sabilillah dalam arti luas — guru SD di desa terpencil); sebab mati bermacam-macam, putusnya nyawa satu; jasad kembali ke tanah, ruh kembali kepada Allah; syair Iqbal "Sehari hidup singa di rimba, seribu tahun hitungan domba"; peralihan ke ajaran kepemimpinan (umat tidak sematang Abu Bakar/Umar); 3.803 kar, proper 1.794 + 1.777, hal. 963–965 | §5.1.1, §5.1.3 |
| D-4525 | Hamka 3:159 — pujian atas kelembutan Nabi sebagai rahmat Allah; QS 9:128, gelar Ra'uf dan Rahim; *min anfusikum* — Nabi "salah seorang dari kamu sendiri" (saudara sedarah Quraisy, anak kemenakan Anshar, keturunan Adam, "bukan malaikat yang diutus dari langit dan bukan bangsajin"); "Al-Musyarakatil Wijdaniyah"; "Ilmu Memimpin" (pemimpin keras membuat orang berpencar — "akan menggantang asap"); ketegasan Hudaibiyah vs kelembutan Uhud; maaf dan mohon ampun; syura inti kepemimpinan dan masyarakat; agama vs dunia; contoh Badar (al-Habbab bin al-Mundzir), tawanan Badar, musyawarah Uhud ("pantang bagi seorang Nabi menanggalkan pakaian perangnya"); QS 42:38; syura Makkah–Madinah–penaklukan; gubernur khalifah; demokrasi Yunani; tanpa wasiat politik rinci (pemilu, DPR, MPR); "menteri-menteri Utama" Nabi; kritik Mu'awiyah membekukan syura, Hasan al-Basri, Bani Abbas, Midhat Pasha/Abdulhamid 1908, Jamaluddin al-Afghani dan Muhammad Abduh; *'azam* = ketetapan hati ("ya"/"tidak"); "Ayat ini diamalkan oleh Rasul sebelum diturunkan"; 700 setia sesudah 300 Abdullah bin Ubay mundur; tawakkal + syukur + sabar; 23.471 kar, proper 23.200, hal. 965–973 | §5.1.1, §5.1.3 |
| D-4526 | Hamka 3:160 — kuasa Allah atas seluruh alam; medan/cuaca/musim menentukan kalah-menang; Napoleon di Rusia (800.000 → 25.000), Waterloo (Marshal Ney, jurang), Hitler di Rusia, kudeta 30 September 1965 (enam jenderal dibunuh; Jenderal Soeharto; Soekarno membela komunis; >500.000 mati; "Mesjid dan Gereja akan dijadikan kandang kuda"); tawakkal = berserah diri SERTA berikhtiar (QS 8:60 — dikutip sebagai "Surat 8 (al-A'raf ayat 60)", lihat D-4532); mengunci kandang ayam; merencanakan sawah dengan tawakkal; orang tak beriman tak kenal tawakkal; 10.544 kar, proper 9.124, hal. 973–977 | §5.1.1, §5.1.3 |
| D-4527 | Hamka: `(pangkal ayat 157)` = 2 di seluruh berkas (699179 penanda segmen; 2124184 kutipan silang QS 4:157 — bukan penanda segmen); `(pangkal ayat 158)` = 1 di seluruh berkas (2130647, QS 4:158 kutipan silang — bukan penanda segmen); D-3902/D-3903 tetap TERBUKA (penanda halaman 901 = 0) | §5.1.1 |
| D-4528 | Hamka: header halaman 377 kar (15 penanda); ekor kutipan 65/82/76/47 = 270 kar; Arab 0; total 40.952 kar, proper 38.930 kar; selisih 1 kar per segmen antara irisan mentah dan norm skrip (spasi akhir dikupas `.strip()`) | §5.1.1 |
| D-4529 | Hamka: halaman 962–977 (inferensi DRAF) | §5.1.1 |
| D-4530 | Hamka segmen 157–158 GABUNG (tidak ada `(pangkal ayat 158)` di wilayah Ali 'Imran; heading cetak "Surat Ali Imran (Ayat 156-158) 963" di 697365); ayat 3:158 dikutip di tengah segmen (rel 1813–1915, blok kutip 102 kar); porsi 157 proper 1.794 kar (1.813 − header 964 19 kar); porsi 158 proper 1.777 kar (1.889 − header 965 30 kar − ekor 82 kar) | §5.1.1 |
| D-4531 | Hamka 3:160 blok kutip + derau 1.353 kar (rel 9192–10545: terjemahan 3:161–164, termasuk penanda halaman "977" di dalamnya; penanda (161) 9192, (162) 9645, (163) 9917, (164) 10067; derau "Korupsi" di 10490) — bukan komentar atas 160; proper 9.124 kar sudah dikurangkan | §5.1.1 |
| D-4532 | Hamka 3:160 mengutip "Surat 8 (al-A'raf ayat 60)" untuk ayat persiapan perang — diduga salah cetak/OCR dalam teks sumber: Surah 8 adalah al-Anfal, dan ayat persiapan perang adalah 8:60; dicatat sebagai dugaan, teks sumber TIDAK diubah | §5.1.3 |
| D-4533 | Hamka 3:159 memuat DUA klaim nuzul — "Jika ayat perintah mengajak bermusyawarat itu baru turun sesudah perang Uhud" (klaim kronologi) dan "Ayat ini diamalkan oleh Rasul sebelum diturunkan" — keduanya TAHAN DRAF (lihat D-4555) | §5.1.3, §5.8 |
| D-4534 | Mishbah AYAT 156 blok sendiri (norm 4.043 kar; derau kepala 95 kar; header 64 kar; proper ≈ 3.884 kar; folio ~223,68; akidah — luruskan sangkaan buruk terhadap Allah; *ikhwānihim* masih hidup vs disebabkan yang telah mati; *lām al-ʿāqibah* — QS 28:8; "dalam hati mereka" = penyesalan yang dalam dan lama) | §5.2.1–§5.2.2 |
| D-4535 | Mishbah AYAT 157-158 blok GABUNG (norm 2.934 kar; derau kepala 132 kar; header 0 kar; proper ≈ 2.802 kar; folio ~225,42; ganjaran gugur di jalan Allah; maghfirah + rahmat lebih baik dari yang dikumpulkan; dikumpulkan kepada Allah saja; rahasia susunan mati/gugur pada 156/157/158 — 157 mendahulukan gugur karena penekanan maghfirah/rahmat) | §5.2.1–§5.2.2 |
| D-4536 | Mishbah AYAT 159 blok sendiri (norm 19.287 kar; derau kepala 108 kar; header 216 kar; proper ≈ 18.963 kar; folio ~226,55; kelembutan Nabi di Uhud; rahmat yang amat besar (nakirah) + *bāʾ* penetapan; "Aku dididik oleh Tuhanku..."; empat faktor pembentuk kepribadian; *law* = syarat yang tidak wujud; kehangatan seperti matahari; *faẓẓ* (luar) + *ghalīẓ al-qalb* (dalam); QS 9:128; musyawarah dari *syawara* (madu dari sarang lebah); mukmin bagaikan lebah; tiga sikap sebelum musyawarah (lemah lembut, maaf, mohon ampun — kutipan William James tentang "sesuatu" bersama akal); *fa idhā ʿazamta fa tawakkal*; lapangan musyawarah *fī al-amr* — urusan peperangan dan dunia, bukan syariat/agama; QS 2:223 (lihat D-4540) dan QS 42:38; urusan wewenang Allah saja (17:85, 79:42, 3:128, 6:57); QS 33:36; al-Khubbāb di Badar; Hudaibiyah — 'Umar menggerutu, "Aku adalah Rasul Allah"; kasus rumor 'Ā'isyah (QS an-Nūr); tiga ayat musyawarah; prinsip umum vs rincian; empat khalifah berbeda cara suksesi; kutipan Muhammad Rasyīd Riḍā atas QS 4:59) | §5.2.1–§5.2.2 |
| D-4537 | Mishbah AYAT 160 blok sendiri (norm 1.858 kar; derau kepala 61 kar; header 22 kar; proper ≈ 1.775 kar; folio ~234,35; tawakkal sesudah upaya maksimal (*'azam*); tawakkal = kesadaran kelemahan diri + Allah Penyebab penentu; berserah hanya kepada Allah, bukan nabi/wali/penguasa/kekuatan apa pun; yang tidak berserah diri ada yang kurang dalam imannya) | §5.2.1–§5.2.2 |
| D-4538 | Mishbah 4 blok untuk 5 ayat — TIDAK SEIMBANG penuh (157–158 GABUNG, kepala blok harfiah "AYAT 157-158"; AYAT 158 = 0 di `mishbah2.txt` wilayah Ali 'Imran); KELOMPOK VIII berlanjut | §5.2.1 |
| D-4539 | Mishbah pdftotext AYAT 156 = 0, 157 = 0, 157-158 = 0, 158 = 0, 159 = 1, 160 = 1, 161 = 0 — pdftotext BUKAN saksi pengganti | §5.2.3 |
| D-4540 | Mishbah 3:159 merujuk "QS. al-Baqarah (2): 223" untuk ayat musyawarah suami-istri soal menyapih anak — diduga salah cetak/OCR dalam teks sumber: ayat itu adalah 2:233, bukan 2:223 (2:223 tentang istri sebagai ladang); dicatat sebagai dugaan, teks sumber TIDAK diubah | §5.2.2 |
| D-4541 | Mishbah blok AYAT 160 dibuka "Ayat 158 diakhiri dengan perintah menyerahkan diri kepada Allah swt..." — diduga salah cetak/OCR dalam teks sumber: yang diakhiri perintah tawakkal adalah ayat 159, bukan 158 (3:158 diakhiri "kamu dikumpulkan"); dicatat sebagai dugaan, teks sumber TIDAK diubah | §5.2.2 |
| D-4542 | Tahlili 3:156 (661 kar; larangan menganut kepercayaan kafir tentang kawan yang mati dalam perjalanan/perang; "Kalau mereka tetap bersama kita..."; hidup-mati di tangan Allah menurut waktu, tempat dan sebab yang ditetapkan) | §5.3 |
| D-4543 | Tahlili 3:157 (343 kar; tidak ada yang perlu ditakuti orang beriman bila berjihad; gugur/mati → ampunan dan rahmat, jauh lebih baik dari harta rampasan perang/kekayaan duniawi yang fana) | §5.3 |
| D-4544 | Tahlili 3:158 (595 kar; semua orang mati/gugur dengan sebab apa saja → dikembalikan kepada Allah, amal diperhitungkan di akhirat; jahat → neraka, baik → surga; pilih jalan yang mendekatkan diri kepada Allah; jangan enggan berjihad) | §5.3 |
| D-4545 | Tahlili 3:159 (963 kar; meski genting karena pelanggaran Uhud, Rasul tetap lemah lembut, memaafkan, memohonkan ampun; andai keras mereka menjauh; beliau selalu bermusyawarah, apalagi urusan peperangan; Muslimin patuh karena keputusan musyawarah adalah keputusan mereka sendiri bersama Nabi; berjuang dengan tekad bulat dan bertawakal penuh) | §5.3 |
| D-4546 | Tahlili 3:160 (594 kar; bila Allah menolong pasukan Muslimin, tak ada yang dapat menghalangi — seperti Badar; bila Allah hendak menghina/menimpakan malapetaka, tak ada yang dapat menghalang-halangi — seperti Uhud akibat kurang patuh/disiplin; setiap mukmin hendaklah bertawakal sepenuhnya) | §5.3 |
| D-4547 | Tahlili eq vs sq: pola Arab TIDAK MUNCUL rentang ini (eq 0 vs sq 0 kar Arab di kelima ayat; 157, 158, 159, 160 norm-sama; 156 hanya gaya kutip — eq `"` ASCII ×2, sq “ ” tipografis) | §5.3 |
| D-4548 | Jalalayn 156–160 (772/552/269/1093/577; total 3.263; qiraat *muttum*/*mittum* 157/158; *ta*/*ya* pada "apa yang kamu kerjakan" 156 dan "apa yang mereka kumpulkan" 157; ekor 3:160 memuat asbab 3:161 — permadani merah, lihat D-4555) | §5.5 |
| D-4549 | Mokhtasar 156–160 (874/351/178/741/507; total 2.651) | §5.5 |
| D-4550 | Shihab (Terjemahan Quraish Shihab) 156–160 (568/217/211/2080/410; total 3.486) vs Muntakhab (569/218/212/2081/411; total 3.491) — lihat D-1472 §5.6 | §5.5, §5.6 |
| D-4551 | Wajiz 3:156 (tuntunan sesudah Uhud; kafir = munafik; saudara seketurunan/seiman; penyesalan besar; Allah Maha Melihat yang tampak maupun tersembunyi) + 3:157 (penegasan: gugur/mati dengan sebab apa pun → ampunan dan rahmat lebih baik dari harta rampasan) + 3:158 (mati di rumah/di mana pun atau gugur → dikumpulkan untuk dibalas sesuai amal) + 3:159 (karunia kepada Nabi Muhammad; lemah lembut kepada pelanggar Uhud; keras/kasar → mereka menjauh; maafkan, hapus kesalahan, mohonkan ampun, bermusyawarahlah dalam urusan peperangan dan hal-hal duniawi — politik, ekonomi, kemasyarakatan; bulatkan tekad → bertawakal dengan mengakui kelemahan diri sesudah usaha maksimal) + 3:160 (ayat sebelumnya diakhiri perintah bertawakal; Allah satu-satunya penentu keberhasilan/kegagalan) | §5.5 |
| D-4552 | F-334 TEMUAN: 1 8-gram bersama ringkas–Mishbah di 3:159 ("dan bermusyawarahlah dengan mereka dalam urusan itu, yakni" — Wajiz kata ~77, Mishbah kata ~324) — 7 kata pertama frasa terjemahan Kemenag atas 3:159 itu sendiri (pengecualian kutipan terjemahan, preseden D-4214/D-4290/D-4363); kata ke-8 "yakni" membuka glos masing-masing yang kemudian berbeda (Wajiz: "yakni urusan peperangan dan hal-hal duniawi lainnya, seperti urusan politik, ekonomi, dan kemasyarakatan"; Mishbah: "yakni dalam urusan peperangan dan urusan dunia, bukan urusan syariat atau agama") — glos bersama (preseden D-4454–D-4456); BUKAN sinyal peminjaman; status F-334 TIDAK BERUBAH; DIADJUDIKASI koordinator 2026-12-01 | §5.4 |
| D-4553 | Ringkas = Wajiz verbatim 5/5 (artefak: 156 2× spasi sebelum koma di qurano; 157 2× spasi sebelum koma; 158 norm-identik; 159 "M aka" terbelah + 3× spasi sebelum koma; 160 norm-identik) | §5.4 |
| D-4554 | Asbab: TIDAK ADA klaim asbab formal baru pada rentang ini (10 pola diterapkan pada semua tafsir; hit "sebab"/"diturunkan"/"turun" diadjudikasi: kausal, kutipan isi ayat, idiom "turun tangan", cuaca "hujan terlalu banyak turun" di Hamka 160, "Surat as-Syura diturunkan di Makkah" tentang QS 42) | §5.8 |
| D-4555 | Asbab butir nuzul TAHAN DRAF + rujukan maju: (1) Mishbah 3:159 "turunnya ayat" ×1 — "walaupun dari segi konteks turunnya ayat, mempunyai makna tersendiri yang berkaitan dengan perang Uhud" (keterangan konteks nuzul, bukan narasi peristiwa pemicu); (2) Hamka 3:159 DUA klaim nuzul — "Jika ayat perintah mengajak bermusyawarat itu baru turun sesudah perang Uhud" (kronologi) dan "Ayat ini diamalkan oleh Rasul sebelum diturunkan"; (3) Jalalayn 3:160 ekor — asbab 3:161 (permadani merah hilang di Uhud) — rujukan maju ke dossier 3:161–165, BUKAN klaim asbab untuk 3:160; pola "asbab"/"sebab turun"/"turun berkenaan dengan"/"diturunkanlah ayat ini"/"turunlah ayat"/"ayat ini turun"/"turun ketika" = 0 hit | §5.8 |

### §7.4 — Validasi (D-4556–D-4564)

| No. | Butir | Bukti |
|---|---|---|
| D-4556 | E8 tetap TERBUKA s.d. 3:160 (1 hit "malaikat" baru di Hamka 3:159 diadjudikasi sebagai penegasan Nabi manusia — "bukan malaikat yang diutus dari langit" — bukan penutup ujaran malaikat 3:47; "Jibril" = 0 di semua tafsir) | §5.7 |
| D-4557 | 5 akar baru (f-ẓ-ẓ, gh-l-ẓ, gh-z-w, kh-dh-l, l-y-n); total lab 549 → 554 (544 T, 10 D) bila dikunci koordinator | §4.3 |
| D-4558 | Ẓarf: *ʿindanā* 3:156:19 → saksi 101; *idhā* 3:156:10 → saksi 102; *fa-idhā* 3:159:22 → saksi 103; saksi bebas berikutnya 104 | §4.5, §9.2 |
| D-4559 | Bimas gagal ke-32; lubang 145 ayat (3:16–160) | §3.4, §6 |
| D-4560 | D-1472 194/194 strong | §5.6 |
| D-4561 | D-1503 tidak berubah (98/773 strip-۞, 97/772 keep-۞); 138 frasa unik (2-kata 59 + 3-kata 79) | §8 |
| D-4562 | Batas mushaf baru: halaman 71 (dibuka 3:158), rukuk 58 (dibuka 3:156); rubʿ 28 berlanjut | §3.8(g) |
| D-4563 | Mishbah 4 blok untuk 5 ayat — TIDAK SEIMBANG penuh (157–158 GABUNG); Hamka 157–158 juga GABUNG; KELOMPOK VIII berlanjut | §5.2 |
| D-4564 | Ringkas = Wajiz verbatim 5/5; F-334 temuan 1 jendela di 3:159 (pengecualian kutipan terjemahan + glos bersama; status tidak berubah — DIADJUDIKASI) | §5.4 |

## §8 — Paralelisme (D-1503)

**D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Kelima ayat grup ukuran 1 (tidak ada ayat-identik baru). Frasa unik (kata-murni, 1/1) rentang ini: **138** — 2-kata 59 + 3-kata 79 (3:156 = 46, 3:157 = 16, 3:158 = 11, 3:159 = 43, 3:160 = 22). Semua chunk 4+-kata 1/1 kecuali chunk penutup 3:160 (7/7). Tautan terkuat:

- **3:156** ≡ 33:69 — *āmanū lā takūnū* 2/2; *lā takūnū ka-alladhīna* 2/2; *takūnū ka-alladhīna* 6/6; ≡ 3:167 — *fī qulūbihim wal-lahu* 2/2; *sabīli l-lahi aw* 2/2 (via 157); ≡ 2:258/7:158/9:116/10:56/23:80/40:68/44:8/57:2 — *yuḥyī wayumītu* 9/9; ≡ 2:110/2:233/2:237/2:265/8:72/11:112/34:11/41:40/57:4/60:3/64:2 — *bimā taʿmalūna baṣīrun* 12/12.
- **3:157** ≡ 10:58/43:32 — *khayrun mimmā yajmaʿūna* 3/3; *mimmā yajmaʿūna* 3/3.
- **3:159** ≡ 27:79 — *fatawakkal ʿalā l-lahi* 2/2; ≡ 4:64/24:62 — *wa-istaghfir lahum* 3/3; ≡ 3:152/8:43/22:67 — *fī l-amri* 4/4; ≡ 2:195/2:222/5:13/5:42/9:4/9:7/49:9/60:8/61:4 — *inna l-laha yuḥibbu* 10/10.
- **3:160** ≡ 3:122/5:11/9:51/14:11/58:10/64:13 — *falyatawakkali l-mu'minūna* 7/7; *l-lahi falyatawakkali l-mu'minūna* 7/7; *waʿalā l-lahi falyatawakkali l-mu'minūna* 7/7 (chunk penutup utuh); ≡ 8:48 — *ghāliba lakum* 2/2; ≡ 67:20 — *yanṣurukum min* 2/2.

## §9 — Putusan koordinator (DIKUNCI koordinator 2026-12-01)

### §9.1 — Putusan umum

1. **Lima akar baru — DIKUNCI sebagai TERVALIDASI** — f-ẓ-ẓ (*faẓẓ*, 3:159:9), gh-l-ẓ (*ghalīẓ*, 3:159:10), gh-z-w (*ghāzin*, 3:156:16), kh-dh-l (*khadhala*, 3:160:8), l-y-n (*lāna*, 3:159:5); total lab 549 → **554** (544 T, 10 D) — **beserta terjemahan lema §4.8** ("kasar (dalam ucapan)"; "kasar/keras (hati)"; "pejuang (yang berperang)"; "membiarkan (tidak menolong)/mengecewakan"; "lemah lembut"). 0-hit pola eksak diverifikasi ulang koordinator (D-4511); verifikasi Tanzil-wide: f-ẓ-ẓ tulen 1 (3:159:9); gh-l-ẓ tulen 13; gh-z-w tulen 1 (hanya satu kata ber-غز; FP 83:30:4 = gh-m-z); kh-dh-l tulen 3; l-y-n tulen 4 (D-4492–D-4496, D-4518–D-4522, D-4557).
2. **F-334 temuan 1 jendela di 3:159 — DIADJUDIKASI: BUKAN sinyal peminjaman; status F-334 TIDAK BERUBAH.** 8-gram "dan bermusyawarahlah dengan mereka dalam urusan itu, yakni" (Wajiz kata ~77, Mishbah kata ~324): 7 kata pertama adalah **frasa terjemahan Kemenag atas 3:159 itu sendiri** (bandingkan R33 3:159), dikutip kedua tafsir sebagai render ayat — pengecualian kutipan terjemahan (preseden D-4214, D-4290, D-4363); kata ke-8 "yakni" membuka glos masing-masing yang kemudian berbeda (Wajiz: "yakni urusan peperangan dan hal-hal duniawi lainnya, seperti urusan politik, ekonomi, dan kemasyarakatan"; Mishbah: "yakni dalam urusan peperangan dan urusan dunia, bukan urusan syariat atau agama") — **glos bersama** (preseden D-4454–D-4456). Jendela ini adalah hibrida: 7/8 kutipan terjemahan + kata pengantar glos generik ("yakni") — sejalan dengan preseden D-4290 (8-gram keenam 3:145: 6 kata kutipan + 2 kata lanjutan generik). Hitungan mentah 1 jendela tetap tercatat di §5.4 sebagai catatan metode (D-4552); **F-334 sebagai temuan lab ("ringkas = Wajiz verbatim") tetap berdiri**, dengan catatan adjudikasi ini sebagai **pengecualian kutipan terjemahan + glos bersama** (D-4552, D-4564). **DIADJUDIKASI koordinator 2026-12-01.**
3. **Bimas gagal ke-32 (lubang 145 ayat, 3:16–160) — TERBUKA, eskalasi ke agen induk — DIKUNCI** (perlu pembacaan langsung Bimas — live browser — untuk 2019/latin/catatan kaki/waqf 3:156–160) (D-4559).
4. **Tahlili eq vs sq: pola Arab TIDAK MUNCUL rentang ini — DIKUNCI** (eq 0 vs sq 0 kar Arab di kelima ayat; 157, 158, 159, 160 norm-sama; 156 hanya gaya kutip) (D-4547).
5. **Mishbah 156–160 — TIDAK SEIMBANG penuh — DIKUNCI** (157–158 GABUNG satu blok "AYAT 157-158"; AYAT 158 = 0 di `mishbah2.txt` wilayah Ali 'Imran; berbeda dengan 151–155 yang kelima blok terpisah); KELOMPOK VIII berlanjut. Hamka 157–158 juga GABUNG satu segmen (D-4538, D-4530).
6. **Hamka `(pangkal ayat 157)` kedua — DIKUNCI** (2124184, kutipan silang QS 4:157, bukan penanda segmen); `(pangkal ayat 158)` = 1 di seluruh berkas (2130647, QS 4:158 kutipan silang, bukan penanda segmen); D-3902/D-3903 tetap TERBUKA (D-4527).
7. **Hamka caveat segmen — DIKUNCI:** segmen 157–158 GABUNG dengan pembagian proper 1.794 kar (157) + 1.777 kar (158) + blok kutip 3:158 102 kar (D-4530); segmen 160 memuat blok kutip + derau 1.353 kar (terjemahan 3:161–164, termasuk penanda halaman "977") — komentar murni 9.124 kar (D-4531).
8. **E8 tetap TERBUKA s.d. 3:160 — DIKUNCI** (1 hit "malaikat" baru di Hamka 3:159 diadjudikasi sebagai penegasan Nabi manusia, bukan penutup ujaran malaikat 3:47; "Jibril" = 0) (D-4556).
9. **Pola AQC — DIKUNCI** (tambahan U+06ED ×5 + U+06E2 ×1; TIDAK ada pola penghapusan rentang ini; QC strict 4/5, seri Surah 3: 39/155; AQC strict 2/5) (D-4472–D-4473).
10. **Batas mushaf baru — DIKUNCI:** halaman 71 (dibuka 3:158), rukuk 58 (dibuka 3:156); rubʿ 28 berlanjut (D-4562).
11. **Tiga butir nuzul TAHAN DRAF — DIKUNCI** (Mishbah 3:159 "konteks turunnya ayat" — keterangan konteks nuzul Uhud, bukan narasi peristiwa pemicu; Hamka 3:159 "baru turun sesudah perang Uhud" — klaim kronologi; Hamka 3:159 "diamalkan oleh Rasul sebelum diturunkan"); **rujukan maju asbab 3:161** (Jalalayn 3:160 ekor, permadani merah hilang di Uhud) diteruskan ke dossier 3:161–165 (D-4555).
12. **Koreksi pencatatan (bukan perubahan klasifikasi) — DIKUNCI:** hitungan awal 10 lokus DRAF → **11 lokus DRAF** (*l-lahi* 3:159:4 adalah lokus DRAF ʾ-l-h, bukan TERVALIDASI) (D-4509).
13. **Tiga dugaan salah cetak/OCR dalam teks sumber tafsir — DIKUNCI sebagai dugaan (teks sumber TIDAK diubah):** Hamka "Surat 8 (al-A'raf ayat 60)" → al-Anfal 8:60 (D-4532); Mishbah "QS. al-Baqarah (2): 223" → 2:233, ayat musyawarah suami-istri soal menyapih (D-4540); Mishbah "Ayat 158 diakhiri dengan perintah menyerahkan diri..." → "Ayat 159" (D-4541).
14. **Hamka halaman 962–977 dan Mishbah folio ~223,68/225,42/226,55/234,35 adalah inferensi DRAF** dari posisi penanda dalam teks OCR, bukan verifikasi cetak (D-4529, D-4534–D-4537).

### §9.2 — Putusan ẓarf (DIKUNCI koordinator 2026-12-01)

1. ***ʿindanā* 3:156:19 (LOC, akar ʿ-n-d) → saksi 101 (DIKUNCI)** (berkonten T; penomoran per-lokus B2; preseden saksi ʿinda 76/77/82; saksi ʿinda TIDAK dikonsolidasi, §11 B2) (D-4498).
2. ***idhā* 3:156:10 (T, tanpa akar) → saksi 102 (DIKUNCI)** (kata berbeda dari *idh*; penomoran per-lokus B2; preseden saksi 9 *wa-idhā* 2:117:4, 26 *idhā* 2:156:2, 96/97 *wa-idhā* 3:119:9/13, 98 *idhā* 3:135:2, 99 *idhā* 3:152:9) (D-4499).
3. ***fa-idhā* 3:159:22 (REM+T, tanpa akar) → saksi 103 (DIKUNCI)** (preseden *fa-idhā* saksi 49, 2:196:34) (D-4500).
4. **Tidak ada lokus *idh* atau *wa-idh* pada rentang ini** — aturan maju D-1509/B5 tidak terpicu (D-4501).
5. **Saksi ẓarf bebas berikutnya: 104** (D-4558).

---
*Dossier selesai 2026-12-01; DIKUNCI koordinator 2026-12-01. Nomor D berikutnya: D-4565. Saksi ẓarf bebas berikutnya: 104.*
