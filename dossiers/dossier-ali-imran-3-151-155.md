# Dossier Ali 'Imran — QS 3:151–155

**Rentang:** QS 3:151–155 (5 ayat). **Butir DRAF:** D-4375–D-4469 (95 butir, §7).
**Status dossier:** SELESAI, menunggu verifikasi koordinator 2026-12-01.
**Berkas kerja:** `analisis-teks-3-151-155.py` + `analisis-teks-3-151-155.json` / `-posisi.json` (teks), `fetch-3-151-155-qac.py` + `qac-3-151-155/` (180 halaman morfologi) + `parse-qac-3-151-155.py` / `.txt` + `morph-rows-3-151-155.json` (anotasi), `bayna-3-151-155.py` / `.json` / `.txt` (Bayna), `fetch-3-151-155.py` + `qc-3-151-155/` + `aqc-3-{151..155}.json` + `aqc-id-3-{151..155}.json` + `banding-3-151-155.py` / `.txt` (QC/AQC), `analisis-tafsir-3-151-155.py` / `.txt` + `hamka-3-151-155-segments.json` / `.txt` + `mishbah-3-151-155-segments.json` / `.txt` + `surahquran-3-151-155-parsed.json` (tafsir), `verifikasi-akar-baru-3-151-155.py` / `.txt` + `qac-verif-akar-3-151-155/` (akar baru), `paralel-3-151-155.py` / `.txt`, `followup-3-151-155.txt` (F-334/diff/E8/asbab lanjutan), `gen-tabel-4-1-3-151-155.py` (generator tabel §4.1).

## Ringkasan eksekutif

- **Rentang: 3:151–155, 5 ayat.** Token: **180** (3:151 = 19; 3:152 = 40; 3:153 = 25; 3:154 = 75; 3:155 = 21). QAC = Quran.com API v4 (kata saja) = Bayna.co (tombol mentah, tanpa gabung — tidak ada *yā* + *ayyuhā* pada rentang ini) = Tanzil = 180, selisih 0. **Kumulatif Surah 3 s.d. 3:155 = 2.650 token; Juz 4 s.d. 3:155 = 1.073 token; total lab 8.766 token + 29 kata Fatihah**. Token spasi mentah 199 − 19 tanda mandiri = 180. 3:154 ayat terpanjang rentang ini (75 token, 639 kar); 3:151 ayat terpendek rentang ini (19 token, 175 kar). Tanda mandiri rentang ini 19 (3:151 ۖ×1, ۚ×1; 3:152 ۖ×2, ۚ×2, ۗ×1; 3:153 ۞×1, ۗ×1; 3:154 ۖ×4, ۗ×4; 3:155 ۖ×1, ۗ×1).
- **Teks Arab 5/5 byte-identik Tanzil** (SHA-256 per ayat dihitung programatis dari berkas Tanzil). Syaddah 54, dagger-alif 16, waslah 32, maddah 10, U+06DF 5, U+0654 1, tatweel 1, U+06E2 5, U+06E6 2, U+06E5 3, U+06E7 0, U+06ED 0, U+06D5 0. **Tidak ada codepoint baru vs Surah 2.** **Kumulatif Surah 3: U+06E2 NAIK 23 → 28; U+06E5 NAIK 19 → 22; U+06E6 NAIK 22 → 24; U+0654 NAIK 28 → 29; tatweel NAIK 34 → 35; dagger NAIK 323 → 339; syaddah NAIK 804 → 858; waslah NAIK 547 → 579; maddah NAIK 170 → 180; U+06DF NAIK 138 → 143; sukun NAIK 1.149 → 1.242; U+06E7 tetap 6; U+06ED tetap 1.** Quran.com `text_uthmani` strict **0/5**, 5/5 setelah strip tatweel; seri Surah 3: 35/150. AlQuranCloud `quran-uthmani` **0/5** — **tambahan U+06ED ×7, U+06E2 ×3** (volume tambahan terbesar sejauh ini dalam satu rentang) **+ pola penghapusan tatweel+U+0654 → hamzah polos di 3:152 kata #28 (kejadian ketiga pola itu, setelah 3:145 kata #20 dan 3:148 kata #7)**. Bayna.co **200**; tombol mentah 19/40/25/75/21 = QAC 5/5.
- **Akar baru: SEMBILAN (f-w-t, gh-sh-w, n-ʿ-s, r-ʿ-b, s-l-ṭ, th-w-y, ʾ-w-y, ḍ-j-ʿ, ṣ-ʿ-d). Total akar lab NAIK 540 → 549 (539 TERVALIDASI, 10 DRAF).** Rentang: 77 akar berkonten berbeda, 84 lema (7 akar berlema 2: l-q-y *alqā*/*iltaqā*; n-z-l *nazzala*/*anzala*; ʾ-kh-r *ākhir*/*ukhrā*; ʾ-m-n *muʾmin*/*amana*; ẓ-n-n *ẓanna*/*ẓann*; dh-w-y *dhū*/*dhāt*; q-t-l *qatala*/*qatl*); lokus DRAF 15 (ʾ-l-h ×10, ʾ-kh-r ×2, n-w-r ×1, dh-w-y ×2). Komposisi: **111 berkonten (96 T + 15 D) + 69 fungsi + 0 nama diri = 180**. Verifikasi keberadaan: **68/77 akar HIT** pola eksak `| akar |` atas 624 berkas `.md` di `hidden_files`; 9 akar 0-hit diverifikasi jalur 2/3 (pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat §4.7). **Nama diri: 0** pada rentang ini. **Koreksi pencatatan:** komposisi awal sesi ini (110 berkonten + 70 fungsi) dan lema awal (82) dikoreksi saat pembangunan tabel §4.1 — *bidhāti* 3:154:74 adalah lokus berkonten DRAF (dh-w-y), bukan fungsi, sehingga komposisi menjadi 111 + 69; lema menjadi 84 karena dh-w-y berlema 2 (*dhū*/*dhāt*) dan q-t-l berlema 2 (*qatala*/*qatl*, maṣdar lema tersendiri, preseden D-725) — lihat §4.2, D-4423.
- **Ẓarf: DUA lokus *idh* melekat pada saksi 74; DUA saksi baru DIKUNCI.** *idh* 3:152:5 dan *idh* 3:153:1 (T, tanpa akar) = lokus baru saksi 74 (aturan maju D-1509/B5, opsi b). *idhā* 3:152:9 (T, tanpa akar) = **saksi 99 (DIKUNCI)** (*idhā* kata berbeda dari *idh* — penomoran per lokus, B2). *yawma* 3:155:5 (T, berakar y-w-m) = **saksi 100 (DIKUNCI)**. Saksi bebas berikutnya 101. *baʿdi* 3:152:16 dan 3:154:5 (N genitif, berakar b-ʿ-d) = berkonten, bukan saksi; *hāhunā* 3:154:50 (VOC + DEM, tanpa akar) = fungsi.
- **Batas mushaf baru: DUA — halaman 70 (dibuka 3:154) dan rubʿ 28 (dibuka 3:153).** 3:151–153 halaman 69, 3:154–155 halaman 70; 3:151–152 rubʿ 27, 3:153–155 rubʿ 28; rukuk 57 berlanjut (dibuka 3:149); juz 4, hizb 7 berlanjut (QC + AQC sepakat). Waqf kumulatif Tanzil s.d. 3:155 = 650 (ۖ208/ۗ176/ۚ225/ۙ6/ۘ4/ۛ4/۞27; delta ۖ+8, ۗ+7, ۚ+3, ۞+1). Surah 3 saja s.d. 3:155 = 160 (ۖ47/ۗ59/ۚ46/۞8).
- **Lubang Bimas berlanjut (ketiga puluh satu kalinya):** API 403 (34 byte, `{"code":403,"message":"Forbidden"}`), shell Angular 4.999 byte (ukuran sama persis dengan lubang ke-13 s.d. ke-30; 4.999 byte). Terjemahan 2019, latin, catatan kaki, waqf 3:151–155 TIDAK TERSEDIA (kosong, bukan DRAF-dari-payload). Catatan kaki terakhir terverifikasi tetap no. 86 (3:13). Lubang kini 140 ayat (3:16–155).
- **Tafsir 5/5 HADIR — SEIMBANG penuh: Mishbah 151/152/153/154/155 masing-masing blok sendiri.** Hamka 5/5 (total segmen 27.492 kar; komentar proper 22.880 kar; halaman 951–962), **Mishbah 5/5 hadir, kelima blok terpisah** (norm 4.819/3.703/3.818/7.653/3.400 kar; proper ≈ 4.585/3.488/3.611/7.299/3.280 kar; total proper ≈ 22.263 kar), tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5. **Pola equran menghilangkan matn Arab TIDAK MUNCUL rentang ini** (eq 0 vs sq 0 kar Arab di kelima ayat; 151 dan 153 norm-sama; 152 hanya spasi/apostrof; 154 hanya gaya kutip; 155 hanya diakritik/spasi/kutip + equran menulis "melampoi"/"melampui" vs surahquran "melampaui"). **Pola ringkas–Mishbah (F-334): TEMUAN — 4 jendela 8-gram bersama** (3:152 ×1, 3:154 ×2, 3:155 ×1) — 3:154 adalah frasa terjemahan Kemenag atas ayat itu sendiri (pengecualian kutipan terjemahan); 3:152 dan 3:155 adalah glos komentar bersama, BUKAN kutipan terjemahan — ketiganya dicatat dengan nomor D sendiri, status F-334 TIDAK BERUBAH, DIADJUDIKASI koordinator 2026-12-01 (lihat §5.4). **Ringkas = Wajiz verbatim 5/5** (hanya artefak: spasi sebelum koma di qurano 152/153/154/155; gaya kutip di 154; 151 norm-identik). **D-1472 kini 189/189 strong** (184+5).
- **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi** di 3:47–3:155 (TERBUKA) — "malaikat" (case-insensitive) = **1 hit baru rentang ini, di tahlili 3:152** ("Janji Allah akan menolong kaum mukminin dalam Perang Uhud dengan mengirimkan bala bantuan sebanyak lima ribu malaikat, kalau mereka sabar dan bertakwa") — sebutan janji bala bantuan malaikat, BUKAN penutup/kelanjutan ujaran malaikat 3:47; "Jibril" (case-insensitive) = **0 di semua tafsir rentang ini**.
- **Asbab baru — TIDAK ADA klaim formal baru.** Kesepuluh pola diterapkan + pembacaan manual konteks hit "sebab"/"turun"/"diturunkan". Semua hit adalah pemakaian kausal ("sebab perjuangan mereka tidak berdasar", "disebabkan mereka mempersekutukan Allah", "sebab kegagalan dalam Perang Uhud" = sebab kekalahan, bukan sebab turunnya ayat), kutipan terjemahan ayat itu sendiri ("dengan sebab satu kesusahan hati" — isi 3:153; "sebab sebagian dari yang mereka usahakan sendiri" — isi 3:155), kutipan terjemahan 3:154 di dalam blok tengah Hamka 3:153 ("Kemudian diturunkanNyalah..."), atau cuaca ("turun hujan", malam sebelum Badar, Hamka 3:154). Pola "asbab", "sebab turun", "turun berkenaan dengan", "diturunkanlah ayat ini", "turunnya ayat", "turunlah ayat", "ayat ini turun", "turun ketika" = **0 hit**. Klaim kronologi nuzul baru yang terpisah: tidak ada.
- **Paralelisme: D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Tidak ada ayat-identik baru (kelima ayat grup ukuran 1). Tautan terkuat: 3:151 ≡ 8:12 (*fī qulūbi l-ladhīna kafarū l-ruʿba* 2/2; *lam yunazzil bihi sulṭānan* 4/4 dengan 6:81/7:33/22:71); 3:152 ≡ 3:174 (*wal-lahu dhū faḍlin* 2/2), 8:67 (*yurīdu l-ākhirata* 2/2), 3:155 (*walaqad ʿafā* 2/2); 3:153 ≡ 57:23 (*mā fātakum walā mā aṣābakum* 2/2), 9:16/58:13/63:11 (*wal-lahu khabīrun bimā taʿmalūna* 4/4); 3:154 ≡ 64:4 (*wal-lahu ʿalīmun bidhāti l-ṣudūri* 2/2), 3:29 (*mā fī ṣudūrikum* 2/2), 33:51 (*mā fī qulūbikum* 2/2); 3:155 ≡ 3:166/8:41 (*yawma l-taqā l-jamʿāni* 3/3), 2:225/2:235/5:101 (*ghafūrun ḥalīmun* 4/4). Frasa unik (1/1) rentang ini: **232** — 2-kata 90 + 3-kata 142 (3:151 = 17, 3:152 = 58, 3:153 = 34, 3:154 = 99, 3:155 = 24).
- **95 butir DRAF baru D-4375–D-4469** (§7 sekuensial).

## §1 — Metadata

| Butir | Isi |
|---|---|
| Rentang | QS 3:151–155 (5 ayat) |
| Juz | Juz 4 (dibuka 3:93; s.d. 3:155 = 1.073 token) |
| Token | 180 (19/40/25/75/21) |
| Kumulatif Surah 3 | 2.650 (2.470 s.d. 3:150 + 180) |
| Kumulatif Juz 4 | 1.073 (893 s.d. 3:150 + 180) |
| Total lab | 8.766 token + 29 kata Fatihah (8.586 + 180) |
| Akar lab | **549 (539 TERVALIDASI, 10 DRAF)** — NAIK dari 540 (9 akar baru) |
| Akar rentang | 77 berbeda, 84 lema (7 akar berlema 2) |
| Lokus DRAF | 15 (ʾ-l-h ×10, ʾ-kh-r ×2, n-w-r ×1, dh-w-y ×2) |
| Nama diri | 0 |
| Saksi ẓarf baru | **2 lokus *idh* → saksi 74; saksi 99 (*idhā* 3:152:9) + saksi 100 (*yawma* 3:155:5); saksi bebas berikutnya 101** |
| Halaman mushaf | **70 (BARU; dibuka 3:154)** — 3:151–153 halaman 69, 3:154–155 halaman 70 |
| Rukuk | 57 (berlanjut; dibuka 3:149) |
| Rubʿ / hizb | **28 (BARU; dibuka 3:153)** — 3:151–152 rubʿ 27, 3:153–155 rubʿ 28; hizb 7 |
| Catatan kaki terakhir terverifikasi | no. 86 (3:13) |
| Bimas | GAGAL ke-31 (403 + shell Angular 4.999 byte) — 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Tafsir | Hamka 5/5, **Mishbah 5/5 hadir, kelima blok terpisah — SEIMBANG penuh**, tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5 |
| F-334 | **TEMUAN: 4 jendela 8-gram bersama** (3:152 ×1, 3:154 ×2, 3:155 ×1) — 3:154 pengecualian kutipan terjemahan; 3:152 dan 3:155 glos bersama; status TIDAK BERUBAH (DIADJUDIKASI koordinator 2026-12-01) |
| D-1472 | **189/189 strong** (184+5) |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah); tidak ada ayat-identik baru |
| Nomor D berikutnya | D-4470 |

## §2 — Standar edisi

Sama seperti dossier 3:146–150 dan seluruh seri Ali 'Imran (standar-korpus.md): teks Arab dari berkas Tanzil Uthmani v1.1 yang diunduh (SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — terverifikasi cocok sesi ini); morfologi QAC Leeds `wordmorphology.jsp` disilang Quran.com API v4 dan Bayna.co; terjemahan Kemenag 2019 dari bacaan langsung Bimas (GAGAL — lubang ke-31, lihat §3.4); Inggris Saheeh International (Quran.com resource 20); transliterasi SKB 1987; tafsir Hamka/Quraish Shihab/Kemenag diringkas kata-kata sendiri; **uraian kosong TIDAK BOLEH diisi dari tafsir lain**; qiraat selain Hafs seluruhnya DRAF; rasm Utsmani lapis utama, imla'i belum diputuskan; klasifikasi ẓarf per lokus dari halaman morfologi QAC; definisi token = token QAC; tanda waqf mandiri bukan token (D-62); **semua nomor lokus memakai penomoran kata QAC, BUKAN penomoran spasi-mentah**. Putusan validasi 2026-12-01 (standar-korpus.md §11) dipatuhi: A1 ʾ-l-h TAHAN DRAF (10 lokus pada rentang ini tetap DRAF, tidak diputus); A2 n-w-s TAHAN DRAF (tidak ada lokus n-w-s pada rentang ini); A11 cakupan ṣ-l-w (DRAF hanya lema *aṣ-ṣalāh* — tidak ada lokus ṣ-l-w pada rentang ini, tidak terpicu); B1 D-48 tetap KONFLIK; B2 tolak konsolidasi saksi ʿinda (diterapkan sebagai prinsip per-lokus — *idhā* 3:152:9 dinomori tersendiri sebagai saksi 99 (DIKUNCI), bukan digabung ke saksi *idh*; lihat §4.5); B3 terima n-d-y untuk 2:171:12 (tidak ada lokus *nidāʾ* pada rentang ini); B4 *kullamā* TAHAN DRAF untuk 2:87:17/2:100:1 (tidak ada lokus *kullamā* pada rentang ini); B5 D-1509 TAHAN DRAF (aturan maju opsi b diterapkan — lokus *idh* 3:152:5 dan 3:153:1 melekat pada saksi 74; *wa-idh* tetap tanpa nomor — tidak ada lokus *wa-idh* pada rentang ini; lihat §4.5); C semua asbab TAHAN DRAF sampai verifikasi primer (TIDAK ADA klaim asbab baru pada rentang ini, lihat §5.8); F4 penilaian koordinator Juz 3 diterima, klausul f-ʾ-y MOOT (tidak ada lokus f-ʾ-y pada rentang ini); F5 F-334 DITERIMA sebagai temuan lab (temuan 4 jendela dicatat dengan nomor D sendiri dan DIADJUDIKASI koordinator 2026-12-01: 3:154 pengecualian kutipan terjemahan, 3:152 dan 3:155 glos bersama — status F-334 TIDAK BERUBAH, lihat §5.4); E8 ujaran malaikat 3:47 tetap TERBUKA (1 hit "malaikat" di tahlili 3:152 diadjudikasi sebagai sebutan janji bala bantuan, bukan penutup ujaran — lihat §5.7). **Muqaddimah Juz 4 (10.644 kar) sudah tercatat di dossier 3:91–95** (standar-korpus.md §11, catatan koordinator — cetakan Al-Azhar memulai Juz 4 pada 3:92, mushaf standar pada 3:93) — **dirujuk ulang di sini (§5.1.2), jangan hitung ganda**. **Metode yang berlaku:** strong-normalizer D-1472 kupas "?", ’/', ".", '"', "!" di ujung (berulang, bersama spasi); pemeriksaan E8 case-insensitive ("malaikat" DAN "Malaikat"). **Makna lema-lemma dari 7 akar baru 3:101–105 (ʿ-ṣ-m, ḥ-b-l, ṣ-b-ḥ, sh-f-w, ḥ-f-r, n-q-dh, n-k-r) belum diputus** — tidak satu pun muncul pada rentang ini, tidak terpicu. **Metode yang berlaku (diputuskan koordinator 2026-12-01): set pola pencarian asbab = 10 frasa** — "asbab", "sebab turun", "turun berkenaan dengan", "diturunkanlah ayat ini", "turunnya ayat", "sebab", "diturunkan", "turunlah ayat", "ayat ini turun", "turun ketika". Kesepuluh pola diterapkan pada rentang ini (§5.8); hit baru tetap diadjudikasi manual. Narasi implisit tanpa frasa "turun" dicatat sebagai narasi nuzul implisit, bukan klaim asbab formal; klaim kronologi ("mula-mula/pertama diturunkan tentang ...") dicatat sebagai klaim kronologi nuzul, TAHAN DRAF sampai verifikasi dari sumber tartīb al-nuzūl. **Pengecualian kutipan terjemahan F-334 (adjudikasi koordinator D-4214, dossier 3:136–140; ditegaskan D-4290, dossier 3:141–145 dan D-4363, dossier 3:146–150):** 8-gram bersama yang merupakan frasa terjemahan Kemenag atas ayat itu sendiri (kutipan/render ayat yang dipakai kedua tafsir) BUKAN sinyal peminjaman — dicatat dengan nomor D sendiri sebagai catatan metode, status F-334 TIDAK BERUBAH sepihak; adjudikasi diserahkan ke koordinator.

## §3 — Teks dan terjemahan

### §3.1 — Teks Arab (Tanzil, verbatim) dan hitungan token

Berkas Tanzil `hidden_files/tanzil/quran-uthmani-txt2.txt` terverifikasi SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (cocok) sebelum ekstraksi. Teks di bawah ini diekstrak programatis dari berkas itu, bukan disalin dari web (baris Arab disisipkan programatis dari berkas Tanzil; SHA-256 per ayat di bawah dihitung programatis dari berkas yang sama).

**3:151** — سَنُلْقِى فِى قُلُوبِ ٱلَّذِينَ كَفَرُوا۟ ٱلرُّعْبَ بِمَآ أَشْرَكُوا۟ بِٱللَّهِ مَا لَمْ يُنَزِّلْ بِهِۦ سُلْطَٰنًا ۖ وَمَأْوَىٰهُمُ ٱلنَّارُ ۚ وَبِئْسَ مَثْوَى ٱلظَّٰلِمِينَ

**3:152** — وَلَقَدْ صَدَقَكُمُ ٱللَّهُ وَعْدَهُۥٓ إِذْ تَحُسُّونَهُم بِإِذْنِهِۦ ۖ حَتَّىٰٓ إِذَا فَشِلْتُمْ وَتَنَٰزَعْتُمْ فِى ٱلْأَمْرِ وَعَصَيْتُم مِّنۢ بَعْدِ مَآ أَرَىٰكُم مَّا تُحِبُّونَ ۚ مِنكُم مَّن يُرِيدُ ٱلدُّنْيَا وَمِنكُم مَّن يُرِيدُ ٱلْـَٔاخِرَةَ ۚ ثُمَّ صَرَفَكُمْ عَنْهُمْ لِيَبْتَلِيَكُمْ ۖ وَلَقَدْ عَفَا عَنكُمْ ۗ وَٱللَّهُ ذُو فَضْلٍ عَلَى ٱلْمُؤْمِنِينَ

**3:153** — ۞ إِذْ تُصْعِدُونَ وَلَا تَلْوُۥنَ عَلَىٰٓ أَحَدٍ وَٱلرَّسُولُ يَدْعُوكُمْ فِىٓ أُخْرَىٰكُمْ فَأَثَٰبَكُمْ غَمًّۢا بِغَمٍّ لِّكَيْلَا تَحْزَنُوا۟ عَلَىٰ مَا فَاتَكُمْ وَلَا مَآ أَصَٰبَكُمْ ۗ وَٱللَّهُ خَبِيرٌۢ بِمَا تَعْمَلُونَ

**3:154** — ثُمَّ أَنزَلَ عَلَيْكُم مِّنۢ بَعْدِ ٱلْغَمِّ أَمَنَةً نُّعَاسًا يَغْشَىٰ طَآئِفَةً مِّنكُمْ ۖ وَطَآئِفَةٌ قَدْ أَهَمَّتْهُمْ أَنفُسُهُمْ يَظُنُّونَ بِٱللَّهِ غَيْرَ ٱلْحَقِّ ظَنَّ ٱلْجَٰهِلِيَّةِ ۖ يَقُولُونَ هَل لَّنَا مِنَ ٱلْأَمْرِ مِن شَىْءٍ ۗ قُلْ إِنَّ ٱلْأَمْرَ كُلَّهُۥ لِلَّهِ ۗ يُخْفُونَ فِىٓ أَنفُسِهِم مَّا لَا يُبْدُونَ لَكَ ۖ يَقُولُونَ لَوْ كَانَ لَنَا مِنَ ٱلْأَمْرِ شَىْءٌ مَّا قُتِلْنَا هَٰهُنَا ۗ قُل لَّوْ كُنتُمْ فِى بُيُوتِكُمْ لَبَرَزَ ٱلَّذِينَ كُتِبَ عَلَيْهِمُ ٱلْقَتْلُ إِلَىٰ مَضَاجِعِهِمْ ۖ وَلِيَبْتَلِىَ ٱللَّهُ مَا فِى صُدُورِكُمْ وَلِيُمَحِّصَ مَا فِى قُلُوبِكُمْ ۗ وَٱللَّهُ عَلِيمٌۢ بِذَاتِ ٱلصُّدُورِ

**3:155** — إِنَّ ٱلَّذِينَ تَوَلَّوْا۟ مِنكُمْ يَوْمَ ٱلْتَقَى ٱلْجَمْعَانِ إِنَّمَا ٱسْتَزَلَّهُمُ ٱلشَّيْطَٰنُ بِبَعْضِ مَا كَسَبُوا۟ ۖ وَلَقَدْ عَفَا ٱللَّهُ عَنْهُمْ ۗ إِنَّ ٱللَّهَ غَفُورٌ حَلِيمٌ

| Ayat | Token | Karakter | Byte | SHA-256 |
|---|---|---|---|---|
| 3:151 | 19 | 175 | 330 | `566e39705a2b016dfe63f18e6f45d14dfc1e4423f5b5a4f393262b14ae5cc19c` |
| 3:152 | 40 | 366 | 688 | `a4b5fbca86b854e46662085c84ee543236870bf6b9d8791f5a9ff83246c5c66c` |
| 3:153 | 25 | 228 | 430 | `7315a4907f065cc11bf34fd94eaf64ac4fef5dd01d7eef85a104df5eb26b17f6` |
| 3:154 | 75 | 639 | 1196 | `e7cbb3431cbeb994323a9fa46ce4b89d1e40776c216a37f21d046cbb37caae51` |
| 3:155 | 21 | 190 | 358 | `ec860cc14f886534a82c70b6cec459d0c19c0f0dbafbcf5ca7ae2db9978e8f16` |

**Total rentang: 180 token** (19 + 40 + 25 + 75 + 21). **Kumulatif Surah 3 s.d. 3:155 = 2.650 token** (2.470 s.d. 3:150 + 180). **Kumulatif Juz 4 s.d. 3:155 = 1.073 token** (893 s.d. 3:150 + 180). **Total lab = 8.766 token + 29 kata Fatihah** (8.586 + 180). 3:154 ayat terpanjang rentang ini (75 token, 639 kar); 3:151 ayat terpendek rentang ini (19 token, 175 kar). Tanda mandiri rentang ini: 3:151 — ۖ×1 (sesudah kata QAC #14), ۚ×1 (sesudah kata QAC #16); 3:152 — ۖ×1 (sesudah kata QAC #7), ۚ×1 (sesudah kata QAC #20), ۚ×1 (sesudah kata QAC #28), ۖ×1 (sesudah kata QAC #32), ۗ×1 (sesudah kata QAC #35); 3:153 — ۞×1 (di awal ayat, sebelum kata QAC #1), ۗ×1 (sesudah kata QAC #21); 3:154 — ۖ×1 (sesudah kata QAC #11), ۖ×1 (sesudah kata QAC #21), ۗ×1 (sesudah kata QAC #28), ۗ×1 (sesudah kata QAC #33), ۖ×1 (sesudah kata QAC #40), ۗ×1 (sesudah kata QAC #50), ۖ×1 (sesudah kata QAC #62), ۗ×1 (sesudah kata QAC #71); 3:155 — ۖ×1 (sesudah kata QAC #13), ۗ×1 (sesudah kata QAC #17) — total 19 tanda mandiri.

| Ayat | QAC | Token spasi mentah Tanzil | Tanda mandiri (bukan token) | Selisih QAC vs naif |
|---|---|---|---|---|
| 3:151 | 19 | 21 | 2 (ۖ×1, ۚ×1) | 0 |
| 3:152 | 40 | 45 | 5 (ۖ×2, ۚ×2, ۗ×1) | 0 |
| 3:153 | 25 | 27 | 2 (۞×1, ۗ×1) | 0 |
| 3:154 | 75 | 83 | 8 (ۖ×4, ۗ×4) | 0 |
| 3:155 | 21 | 23 | 2 (ۖ×1, ۗ×1) | 0 |
| **Total** | **180** | **199** | **19** | **0** |

Selisih token spasi mentah (199) vs QAC (180) = 19, sepenuhnya dijelaskan 19 tanda mandiri. QAC = kata berjenis `word` pada array `words` Quran.com API v4 (19/40/25/75/21 — kata berjenis `end` di akhir tiap ayat dikeluarkan, konvensi yang sama seperti rentang sebelumnya); Bayna.co (tombol mentah 19/40/25/75/21, tanpa gabung — lihat §3.8; meta Bayna = hitungan tombol mentah). Hitung naif atas seluruh Surah 3 s.d. 3:155: 2.814 token spasi − 160 tanda mandiri − 4 kata basmalah 3:1 (D-2086) = **2.650** — cocok dengan kumulatif (dihitung ulang sesi ini dari berkas Tanzil).

### §3.2 — Syaddah, tatweel, dan codepoint khusus (Tanzil)

**Syaddah 54; dagger-alif 16; waslah 32; maddah 10; sukun bundar U+06DF 5; hamzah-di-atas U+0654 1; tatweel 1; U+06E2 5; U+06E6 2; U+06E5 3; U+06E7 0; U+06ED 0; tanwin fathatan 5, dammatan 6, kasratan 4; sukun U+0652 93.** Per ayat (nomor kata = penomoran QAC — diverifikasi programatis dari berkas Tanzil, `analisis-teks-3-151-155-posisi.json`):

- **3:151** — syaddah 6 (kata QAC #4, #6, #9, #12, #16, #19), dagger 3 (kata #14 `sulṭānan`, #15 `wamawāhumu`, #19 `l-ẓālimīna`), waslah 5 (kata #4, #6, #9, #16, #19), maddah 1 (kata #7 `bimā`), sukun 9 (kata #1, #6, #8, #11, #12, #14, #15, #17, #18), **U+06DF 2 (kata #5 `kafarū`, #8 `ashrakū`)**, fathatan 1 (kata #14 `sulṭānan`), **U+06E6 1 (kata #13 `bihi`)**.
- **3:152** — syaddah 11 (kata #3, #6, #8, #15, #19, #20, #22, #24, #26, #29, #36), dagger 3 (kata #8 `ḥattā`, #11 `watanāzaʿtum`, #18 `arākum`), waslah 6 (kata #3, #13, #24, #28, #36, #40), maddah 3 (kata #4 `waʿdahu`, #8 `ḥattā`, #17 `mā`), sukun 24 (kata #1, #4, #5, #7, #10 ×2, #11 ×2, #13 ×2, #14, #16, #24, #28, #30, #31 ×2, #32 ×2, #33, #35, #38, #40 ×2), **U+0654 1 (kata #28 `l-ākhirata`)**, **tatweel 1 (kata #28 `l-ākhirata`)**, kasratan 1 (kata #38 `faḍlin`), **U+06E2 1 (kata #15 `min`)**, **U+06E5 1 (kata #4 `waʿdahu`)**, **U+06E6 1 (kata #7 `bi-idhnihi`)**.
- **3:153** — syaddah 5 (kata #7, #12, #13, #14, #22), dagger 5 (kata #5 `ʿalā`, #10 `ukhrākum`, #11 `fa-athābakum`, #16 `ʿalā`, #21 `aṣābakum`), waslah 2 (kata #7, #22), maddah 3 (kata #5 `ʿalā`, #9 `fī`, #20 `mā`), sukun 13 (kata #1, #2, #4, #8 ×2, #10 ×2, #11, #14, #15, #18, #21, #25), **U+06DF 1 (kata #15 `taḥzanū`)**, fathatan 1 (kata #12 `ghamman`), dammatan 1 (kata #23 `khabīrun`), kasratan 2 (kata #6 `aḥadin`, #13 `bighammin`), **U+06E2 2 (kata #12 `ghamman`, #23 `khabīrun`)**, **U+06E5 1 (kata #4 `talwūna`)**.
- **3:154** — syaddah 23 (kata #1, #4, #6, #8, #11, #14, #16, #17, #19, #20, #21, #24, #30, #32, #33, #37, #48, #52, #57, #64, #68, #72, #75), dagger 4 (kata #9 `yaghshā`, #21 `l-jāhiliyati`, #50 `hāhunā`, #61 `ilā`), waslah 12 (kata #6, #17, #19, #21, #26, #31, #46, #57, #60, #64, #72, #75), maddah 3 (kata #10 `ṭāifatan`, #12 `waṭāifatun`, #35 `fī`), sukun 35 (kata #3, #5, #6, #9, #11, #13, #14 ×2, #15, #18, #19, #21, #26 ×2, #28, #29, #31 ×2, #34, #39, #42, #46 ×2, #47, #49, #52, #53, #55, #59, #60 ×2, #62, #63, #67, #71), fathatan 3 (kata #7 `amanatan`, #8 `nuʿāsan`, #10 `ṭāifatan`), dammatan 3 (kata #12 `waṭāifatun`, #47 `shayon`, #73 `ʿalīmun`), kasratan 1 (kata #28 `shayin`), **U+06E2 2 (kata #4 `min`, #73 `ʿalīmun`)**, **U+06E5 1 (kata #32 `kullahu`)**.
- **3:155** — syaddah 9 (kata #1, #2, #3, #8, #9, #10, #16, #18, #19), dagger 1 (kata #10 `l-shayṭānu`), waslah 7 (kata #2, #6, #7, #9, #10, #16, #19), sukun 12 (kata #3, #4, #5, #6, #7 ×2, #9, #10, #11, #14, #17 ×2), **U+06DF 2 (kata #3 `tawallaw`, #13 `kasabū`)**, dammatan 2 (kata #20 `ghafūrun`, #21 `ḥalīmun`).

**Tidak ada codepoint baru vs Surah 2** (himpunan codepoint rentang ini ⊆ himpunan Surah 2 — diverifikasi programatis atas seluruh 6.236 baris Tanzil). U+06D5 di teks Tanzil rentang ini = 0; **U+06D5 = 0 di seluruh berkas Tanzil** (dihitung ulang sesi ini). **Kumulatif Surah 3 s.d. 3:155: U+06E2 NAIK 23 → 28** (3:152 kata #15 `min`; 3:153 kata #12 `ghamman`, #23 `khabīrun`; 3:154 kata #4 `min`, #73 `ʿalīmun`); **U+06E5 NAIK 19 → 22** (3:152 kata #4 `waʿdahu`; 3:153 kata #4 `talwūna`; 3:154 kata #32 `kullahu`); **U+06E6 NAIK 22 → 24** (3:151 kata #13 `bihi`; 3:152 kata #7 `bi-idhnihi`); **U+0654 NAIK 28 → 29** (3:152 kata #28 `l-ākhirata`); **tatweel Tanzil NAIK 34 → 35** (3:152 kata #28 `l-ākhirata` — tatweel memang ada di dalam berkas Tanzil sendiri pada kata ini, bukan tambahan QC/AQC); **dagger NAIK 323 → 339; syaddah NAIK 804 → 858; waslah NAIK 547 → 579; maddah NAIK 170 → 180; U+06DF NAIK 138 → 143; sukun NAIK 1.149 → 1.242; U+06E7 tetap 6; U+06ED tetap 1** (tidak satu pun yang berubah).

### §3.3 — Transliterasi Latin Bimas — TIDAK TERSEDIA

Medan `latin` API Bimas untuk 3:151–155 **tidak dapat diperoleh sesi ini**: live re-fetch GAGAL (D-4381) dan tidak ada payload tersimpan untuk ayat-ayat ini. **Tidak ada latin yang dikutip di berkas ini.** Jangan isi dari Quran.com atau dari ingatan. Perlu pembacaan langsung ulang (live browser) seperti D-2106.

### §3.4 — Terjemahan Kemenag Edisi Penyempurnaan 2019 — TIDAK TERSEDIA

Medan `translation` API Bimas untuk 3:151–155 **tidak dapat diperoleh sesi ini** (alasan yang sama, D-4381). **Tidak ada terjemahan 2019 yang dikutip di berkas ini — baik verbatim maupun parafrasa.** Perbandingan redaksi §3.7 di bawah ini hanya memuat R33 dan pra-2019; kolom 2019 dikosongkan dengan sengaja dan ditandai TIDAK TERSEDIA. Perlu pembacaan langsung ulang (live browser).

### §3.5 — Catatan kaki Bimas — TIDAK DIKETAHUI

Apakah ada catatan kaki Kemenag di 3:151–155 **tidak diketahui sesi ini** (Bimas tidak terbaca; tidak ada payload). **Jangan tulis "tidak ada catatan kaki"** — itu klaim yang belum terverifikasi. Nomor catatan kaki terakhir yang terverifikasi tetap **no. 86 (3:13)**.

### §3.6 — Terjemahan Inggris — Saheeh International (Quran.com API v4, resource 20)

#### QS 3:151

We will cast terror into the hearts of those who disbelieve for what they have associated with Allāh of which He had not sent down [any] authority.<sup foot_note=196074>1</sup> And their refuge will be the Fire, and wretched is the residence of the wrongdoers.

#### QS 3:152

And Allāh had certainly fulfilled His promise to you when you were killing them [i.e., the enemy] by His permission until [the time] when you lost courage and fell to disputing about the order [given by the Prophet (ﷺ)] and disobeyed after He had shown you that which you love.<sup foot_note=196075>1</sup> Among you are some who desire this world, and among you are some who desire the Hereafter. Then He turned you back from them [defeated] that He might test you. And He has already forgiven you, and Allāh is the possessor of bounty for the believers.

#### QS 3:153

[Remember] when you [fled and] climbed [the mountain] without looking aside at anyone while the Messenger was calling you from behind. So Allāh repaid you with distress upon distress so you would not grieve for that which had escaped you [of victory and spoils of war] or [for] that which had befallen you [of injury and death]. And Allāh is [fully] Aware of what you do.

#### QS 3:154

Then after distress, He sent down upon you security [in the form of] drowsiness, overcoming a faction of you, while another faction worried about themselves, thinking of Allāh other than the truth - the thought of ignorance, saying, "Is there anything for us [to have done] in this matter?" Say, "Indeed, the matter belongs completely to Allāh." They conceal within themselves what they will not reveal to you. They say, "If there was anything we could have done in the matter, we [i.e., some of us] would not have been killed right here." Say, "Even if you had been inside your houses, those decreed to be killed would have come out to their death beds." [It was] so that Allāh might test what is in your breasts and purify what is in your hearts. And Allāh is Knowing of that within the breasts.

#### QS 3:155

Indeed, those of you who turned back on the day the two armies met [at Uḥud] - it was Satan who caused them to slip because of some [blame] they had earned. But Allāh has already forgiven them. Indeed, Allāh is Forgiving and Forbearing.

`<sup>` pada Saheeh: **1 di 3:151, 1 di 3:152, 0 di 3:153/3:154/3:155**. Petik ganda `"` Saheeh: **8 di 3:154, 0 di ayat lain**. U+00AD (soft hyphen) = 0 pada kelima Saheeh (diperiksa atas payload JSON mentah). Catatan: Saheeh 3:154 memuat 4 pasang petik (2 ucapan munafik + 2 jawaban "Katakanlah").

### §3.7 — Perbandingan redaksi: 2019 (TIDAK TERSEDIA) vs Quran.com resource 33 vs pra-2019

Resource 33 (R33) adalah redaksi ketiga, bukan saksi 2019. Teks R33 diambil verbatim dari payload API Quran.com v4; pra-2019 dari AlQuranCloud edisi `id.indonesian`. **Kolom 2019 dikosongkan dengan sengaja (TIDAK TERSEDIA — D-4381).**

- **3:151** — 2019: TIDAK TERSEDIA. / R33: 'Akan Kami masukkan rasa takut ke dalam hati orang-orang kafir, karena mereka mempersekutukan Allah dengan sesuatu yang Allah tidak menurunkan keterangan tentang itu. Dan tempat kembali mereka ialah neraka. Dan (itulah) seburuk-buruk tempat tinggal (bagi) orang-orang zalim.' / pra-2019: 'Akan Kami masukkan ke dalam hati orang-orang kafir rasa takut, disebabkan mereka mempersekutukan Allah dengan sesuatu yang Allah sendiri tidak menurunkan keterangan tentang itu. Tempat kembali mereka ialah neraka; dan itulah seburuk-buruk tempat tinggal orang-orang yang zalim.'
- **3:152** — 2019: TIDAK TERSEDIA. / R33: 'Dan sungguh, Allah telah memenuhi janji-Nya kepadamu, ketika kamu membunuh mereka dengan izin-Nya sampai pada saat kamu lemah dan berselisih dalam urusan itu<sup foot_note=135102>1</sup> dan mengabaikan perintah Rasul setelah Allah memperlihatkan kepadamu apa yang kamu sukai.<sup foot_note=135103>2</sup> Di antara kamu ada orang yang menghendaki dunia dan di antara kamu ada (pula) orang yang menghendaki akhirat. Kemudian Allah memalingkan kamu dari mereka<sup foot_note=135104>3</sup> untuk mengujimu, tetapi Dia benar-benar telah memaafkan kamu. Dan Allah mempunyai karunia (yang diberikan) kepada orang-orang mukmin.' / pra-2019: 'Dan sesungguhnya Allah telah memenuhi janji-Nya kepada kamu, ketika kamu membunuh mereka dengan izin-Nya sampai pada saat kamu lemah dan berselisih dalam urusan itu dan mendurhakai perintah (Rasul) sesudah Allah memperlihatkan kepadamu apa yang kamu sukai. Di antaramu ada orang yang menghendaki dunia dan diantara kamu ada orang yang menghendaki akhirat. Kemudian Allah memalingkan kamu dari mereka untuk menguji kamu, dan sesunguhnya Allah telah memaafkan kamu. Dan Allah mempunyai karunia (yang dilimpahkan) atas orang orang yang beriman.'
- **3:153** — 2019: TIDAK TERSEDIA. / R33: '(Ingatlah) ketika kamu lari dan tidak menoleh kepada siapa pun, sedang Rasul (Muhammad) yang berada di antara (kawan-kawan)mu yang lain memanggil kamu (kelompok yang lari), karena itu Allah menimpakan kepadamu kesedihan demi kesedihan,<sup foot_note=135105>1</sup> agar kamu tidak bersedih hati (lagi) terhadap apa yang luput dari kamu dan terhadap apa yang menimpamu. Dan Allah Mahateliti atas apa yang kamu kerjakan.' / pra-2019: '(Ingatlah) ketika kamu lari dan tidak menoleh kepada seseorangpun, sedang Rasul yang berada di antara kawan-kawanmu yang lain memanggil kamu, karena itu Allah menimpakan atas kamu kesedihan atas kesedihan, supaya kamu jangan bersedih hati terhadap apa yang luput dari pada kamu dan terhadap apa yang menimpa kamu. Allah Maha Mengetahui apa yang kamu kerjakan.'
- **3:154** — 2019: TIDAK TERSEDIA. / R33: 'Kemudian setelah kamu ditimpa kesedihan, Dia menurunkan rasa aman kepadamu (berupa) kantuk yang meliputi segolongan dari kamu,<sup foot_note=135106>1</sup> sedangkan segolongan lagi<sup foot_note=135107>2</sup> telah dicemaskan oleh diri mereka sendiri; mereka menyangka yang tidak benar terhadap Allah seperti sangkaan jahiliah.<sup foot_note=135108>3</sup> Mereka berkata, "Adakah sesuatu yang dapat kita perbuat dalam urusan ini?" Katakanlah (Muhammad), "Sesungguhnya segala urusan itu di tangan Allah." Mereka menyembunyikan dalam hatinya apa yang tidak mereka terangkan kepadamu. Mereka berkata, "Sekiranya ada sesuatu yang dapat kita perbuat dalam urusan ini, niscaya kita tidak akan dibunuh (dikalahkan) di sini." Katakanlah (Muhammad), "Meskipun kamu ada di rumahmu, niscaya orang-orang yang telah ditetapkan akan mati terbunuh itu keluar (juga) ke tempat mereka terbunuh." Allah (berbuat demikian) untuk menguji apa yang ada dalam dadamu dan untuk membersihkan apa yang ada dalam hatimu. Dan Allah Maha Mengetahui isi hati.' / pra-2019: 'Kemudian setelah kamu berdukacita, Allah menurunkan kepada kamu keamanan (berupa) kantuk yang meliputi segolongan dari pada kamu, sedang segolongan lagi telah dicemaskan oleh diri mereka sendiri, mereka menyangka yang tidak benar terhadap Allah seperti sangkaan jahiliyah. Mereka berkata: "Apakah ada bagi kita barang sesuatu (hak campur tangan) dalam urusan ini?". Katakanlah: "Sesungguhnya urusan itu seluruhnya di tangan Allah". Mereka menyembunyikan dalam hati mereka apa yang tidak mereka terangkan kepadamu; mereka berkata: "Sekiranya ada bagi kita barang sesuatu (hak campur tangan) dalam urusan ini, niscaya kita tidak akan dibunuh (dikalahkan) di sini". Katakanlah: "Sekiranya kamu berada di rumahmu, niscaya orang-orang yang telah ditakdirkan akan mati terbunuh itu keluar (juga) ke tempat mereka terbunuh". Dan Allah (berbuat demikian) untuk menguji apa yang ada dalam dadamu dan untuk membersihkan apa yang ada dalam hatimu. Allah Maha Mengetahui isi hati.'
- **3:155** — 2019: TIDAK TERSEDIA. / R33: 'Sesungguhnya orang-orang yang berpaling di antara kamu ketika terjadi pertemuan (pertempuran) antara dua pasukan itu,<sup foot_note=135109>1</sup> sesungguhnya mereka digelincirkan oleh setan, disebabkan sebagian kesalahan (dosa) yang telah mereka perbuat (pada masa lampau), tetapi Allah benar-benar telah memaafkan mereka. Sungguh, Allah Maha Pengampun, Maha Penyantun.' / pra-2019: 'Sesungguhnya orang-orang yang berpaling di antaramu pada hari bertemu dua pasukan itu, hanya saja mereka digelincirkan oleh syaitan, disebabkan sebagian kesalahan yang telah mereka perbuat (di masa lampau) dan sesungguhnya Allah telah memberi maaf kepada mereka. Sesungguhnya Allah Maha Pengampun lagi Maha Penyantun.'

Penanda catatan kaki inline R33: **3:151 = 0, 3:152 = 3, 3:153 = 1, 3:154 = 3, 3:155 = 1**. Petik ganda `"` R33: **8 di 3:154, 0 di ayat lain**; pra-2019: **8 di 3:154, 0 di ayat lain**. U+00AD = 0 di semua teks R33 dan pra-2019 rentang ini (diperiksa dari JSON mentah — tidak perlu pembersihan). Catatan redaksi lain: R33 3:151 memakai "Akan Kami masukkan rasa takut ke dalam hati orang-orang kafir" + "Dan (itulah) seburuk-buruk tempat tinggal (bagi) orang-orang zalim" (pra-2019: "Akan Kami masukkan ke dalam hati orang-orang kafir rasa takut" + "Allah sendiri tidak menurunkan" + "Tempat kembali mereka ialah neraka; dan itulah seburuk-buruk tempat tinggal orang-orang yang zalim"); R33 3:152 memakai "Dan sungguh" + "mengabaikan perintah Rasul" + "ada (pula) orang yang menghendaki akhirat" + "untuk mengujimu, tetapi Dia benar-benar telah memaafkan kamu" + "karunia (yang diberikan) kepada orang-orang mukmin" (pra-2019: "Dan sesungguhnya" + "mendurhakai perintah (Rasul)" + "diantara kamu" + "untuk menguji kamu, dan sesunguhnya Allah telah memaafkan kamu" + "karunia (yang dilimpahkan) atas orang orang yang beriman" — pra-2019 memuat **"sesunguhnya"** (kemungkinan salah ketik untuk "sesungguhnya"), **"diantara"** (tanpa spasi) dan **"orang orang"** (tanpa tanda hubung)); R33 3:153 memakai "tidak menoleh kepada siapa pun" + "Rasul (Muhammad)" + "memanggil kamu (kelompok yang lari)" + "kesedihan demi kesedihan" + "agar kamu tidak bersedih hati (lagi)" + "Dan Allah Mahateliti" (pra-2019: "tidak menoleh kepada seseorangpun" + "Rasul" tanpa "(Muhammad)" + "memanggil kamu" tanpa "(kelompok yang lari)" + "kesedihan atas kesedihan" + "supaya kamu jangan bersedih hati" + "Allah Maha Mengetahui"); R33 3:154 memakai "Kemudian setelah kamu ditimpa kesedihan, Dia menurunkan rasa aman kepadamu" + "Mereka berkata, \"Adakah sesuatu...\" Katakanlah (Muhammad)" + "Sesungguhnya segala urusan itu di tangan Allah" + "dalam hatinya" + "Meskipun kamu ada di rumahmu" + "orang-orang yang telah ditetapkan akan mati terbunuh" + "Dan Allah Maha Mengetahui isi hati" (pra-2019: "Kemudian setelah kamu berdukacita, Allah menurunkan kepada kamu keamanan" + "Mereka berkata: \"Apakah ada bagi kita barang sesuatu (hak campur tangan) dalam urusan ini?\". Katakanlah:" + "Sesungguhnya urusan itu seluruhnya di tangan Allah" + "dalam hati mereka" + "Sekiranya kamu berada di rumahmu" + "orang-orang yang telah ditakdirkan akan mati terbunuh" + "Allah Maha Mengetahui isi hati"); R33 3:155 memakai "ketika terjadi pertemuan (pertempuran) antara dua pasukan itu" + "oleh setan" + "kesalahan (dosa)" + "(pada masa lampau)" + "tetapi Allah benar-benar telah memaafkan mereka. Sungguh, Allah Maha Pengampun, Maha Penyantun" (pra-2019: "pada hari bertemu dua pasukan itu" + "oleh syaitan" + "kesalahan" tanpa "(dosa)" + "(di masa lampau)" + "dan sesungguhnya Allah telah memberi maaf kepada mereka. Sesungguhnya Allah Maha Pengampun lagi Maha Penyantun").

### §3.8 — Quran.com API v4 dan Bayna.co

#### (a) Quran.com `text_uthmani` (teks Arab)

| Ayat | Tanzil (kar) | QC (kar) | Sama strict? | Tatweel QC di atas Tanzil | Catatan |
|---|---|---|---|---|---|
| 3:151 | 175 | 177 | TIDAK | kata #14, #19 | 2 tatweel tambahan; QC total 2 vs Tanzil 0 |
| 3:152 | 366 | 367 | TIDAK | kata #11 | 1 tatweel tambahan; QC total 1 vs Tanzil 0 |
| 3:153 | 228 | 230 | TIDAK | kata #11, #21 | 2 tatweel tambahan; QC total 2 vs Tanzil 0 |
| 3:154 | 639 | 641 | TIDAK | kata #21, #50 | 2 tatweel tambahan; QC total 2 vs Tanzil 0 |
| 3:155 | 190 | 191 | TIDAK | kata #10 | 1 tatweel tambahan; QC total 1 vs Tanzil 0 |
| **Total** | **1.598** | **1.606** | **0/5 strict; 5/5 sesudah strip tatweel** | **8** | QC total tatweel 8 vs Tanzil 1 |

Perbandingan ketat (`strip tatweel`): 3:151 = 2 tatweel; 3:152 = 1 tatweel; 3:153 = 2 tatweel; 3:154 = 2 tatweel; 3:155 = 1 tatweel. Seri Surah 3 hingga 3:155: 35/150 (35/150 + 0/5). Seluruh perbedaan QC vs Tanzil rentang ini adalah tatweel; selain itu byte-identik (diperiksa dari JSON mentah, kata-per-kata). Waqf Quran.com = Tanzil 5/5. `words` array `word` counts = QAC 19/40/25/75/21.

**Analisis tatweel Quran.com vs Tanzil (per kata, dari JSON mentah — `text_uthmani` tingkat ayat vs Tanzil):**

- **3:151** — QC tatweel 2 vs Tanzil 0 (tambahan 2: kata #14 `sulṭānan` QC `سُلْطَـٰنًا`, kata #19 `l-ẓālimīna` QC `ٱلظَّـٰلِمِينَ` — tatweel 1× masing-masing).
- **3:152** — QC tatweel 1 vs Tanzil 0 (tambahan 1: kata #11 `watanāzaʿtum` QC `وَتَنَـٰزَعْتُمْ` — tatweel 1×).
- **3:153** — QC tatweel 2 vs Tanzil 0 (tambahan 2: kata #11 `fa-athābakum` QC `فَأَثَـٰبَكُمْ`, kata #21 `aṣābakum` QC `أَصَـٰبَكُمْ` — tatweel 1× masing-masing).
- **3:154** — QC tatweel 2 vs Tanzil 0 (tambahan 2: kata #21 `l-jāhiliyati` QC `ٱلْجَـٰهِلِيَّةِ`, kata #50 `hāhunā` QC `هَـٰهُنَا` — tatweel 1× masing-masing).
- **3:155** — QC tatweel 1 vs Tanzil 0 (tambahan 1: kata #10 `l-shayṭānu` QC `ٱلشَّيْطَـٰنُ` — tatweel 1×).

**Pola:** semua 8 tatweel tambahan QC jatuh pada kata yang mengandung dagger-alif (U+0670) — konsisten dengan pola rentang-rentang sebelumnya (QC menyisipkan tatweel sebelum dagger-alif).

#### (b) AlQuranCloud `quran-uthmani` (teks Arab)

| Ayat | Sama strict? | Selisih vs Tanzil |
|---|---|---|
| 3:151 | TIDAK | **U+06ED ×1** (kata #14 `sulṭānan` — U+06ED sesudah fatḥatan) |
| 3:152 | TIDAK | kata #28 `l-ākhirati`: AQC membuang tatweel + mengganti U+0654 dengan hamzah polos (Tanzil `ٱلْـَٔاخِرَةِ` → AQC `ٱلْءَاخِرَةَ`) |
| 3:153 | TIDAK | **U+06E2 ×2** (kata #6 `aḥadin`, kata #13 `bighammin` — U+06E2 sesudah kasratan) |
| 3:154 | TIDAK | **U+06ED ×5** (kata #7 `amanatan`, #8 `nuʿāsan`, #10 `ṭāifatan` — sesudah fatḥatan; kata #12 `waṭāifatun`, #47 `shayʾun` — sesudah ḍammatan) **+ U+06E2 ×1** (kata #28 `shayʾin` — sesudah kasratan) |
| 3:155 | TIDAK | **U+06ED ×1** (kata #21 `ḥalīmun` — U+06ED sesudah ḍammatan) |

**AlQuranCloud `quran-uthmani` 0/5** (tidak satu ayat pun identik). Waqf AQC = Tanzil 5/5. **Pola AQC rentang ini** — volume tambahan terbesar sejauh ini dalam satu rentang: **7 tambahan U+06ED** (4 sesudah fatḥatan: 3:151 #14, 3:154 #7, #8, #10; 3 sesudah ḍammatan: 3:154 #12, #47; 3:155 #21) **+ 3 tambahan U+06E2** (semua sesudah kasratan: 3:153 #6, #13; 3:154 #28), ditambah **penghapusan tatweel+U+0654 → hamzah polos** di 3:152 kata #28 — pola penghapusan yang sama seperti 3:145 kata #20 dan 3:148 kata #7 (kini kejadian ketiga pola itu).

#### (c) Bayna.co — 200

Tombol mentah: 3:151 = 19, 3:152 = 40, 3:153 = 25, 3:154 = 75, 3:155 = 21. **Tombol mentah = QAC 5/5** (tanpa gabung — tidak ada *yā* + *ayyuhā* pada rentang ini; meta Bayna = hitungan tombol mentah). **0 `data-r` mismatch vs QAC**; **0 Bayna-r pada lokus tanpa-akar QAC**. Waqf Bayna = Tanzil 5/5.

#### (d) Saheeh International — per ayat

| Ayat | Karakter | `<sup>` | Petik `"` | U+00AD |
|---|---|---|---|---|
| 3:151 | 260 | 1 | 0 | 0 |
| 3:152 | 555 | 1 | 0 | 0 |
| 3:153 | 371 | 0 | 0 | 0 |
| 3:154 | 797 | 0 | 8 | 0 |
| 3:155 | 236 | 0 | 0 | 0 |

#### (e) Quran.com resource 33 (R33) — per ayat

| Ayat | Karakter | `<sup>` | Petik `"` | U+00AD |
|---|---|---|---|---|
| 3:151 | 273 | 0 | 0 | 0 |
| 3:152 | 622 | 3 | 0 | 0 |
| 3:153 | 418 | 1 | 0 | 0 |
| 3:154 | 1.032 | 3 | 8 | 0 |
| 3:155 | 371 | 1 | 0 | 0 |

#### (f) Pra-2019 (AlQuranCloud `id.indonesian`) — per ayat

| Ayat | Karakter | `<sup>` | Petik `"` | U+00AD |
|---|---|---|---|---|
| 3:151 | 277 | 0 | 0 | 0 |
| 3:152 | 541 | 0 | 0 | 0 |
| 3:153 | 359 | 0 | 0 | 0 |
| 3:154 | 968 | 0 | 8 | 0 |
| 3:155 | 317 | 0 | 0 | 0 |

#### (g) Batas mushaf

| Batas | Ayat dibuka | Status rentang ini |
|---|---|---|
| Halaman | **70 (dibuka 3:154)** | **BARU** (QC `page_number` + AQC `page` sepakat: 69 untuk 3:151–153, 70 untuk 3:154–155; rentang sebelumnya halaman 69) |
| Rukuk | 57 (dibuka 3:149) | berlanjut (QC `ruku_number` + AQC `ruku` sepakat: 57 untuk 3:151–155) |
| Rubʿ | **28 (dibuka 3:153)** | **BARU** (QC `rub_el_hizb_number` + AQC `hizbQuarter` sepakat: 27 untuk 3:151–152, 28 untuk 3:153–155; rentang sebelumnya rubʿ 27) |
| Juz | 4 (dibuka 3:93) | berlanjut |
| Hizb | 7 | berlanjut |

**Waqf kumulatif Tanzil s.d. 3:155 = 650** (ۖ208/ۗ176/ۚ225/ۙ6/ۘ4/ۛ4/۞27; delta rentang ini ۖ+8, ۗ+7, ۚ+3, ۞+1). **Surah 3 saja s.d. 3:155 = 160** (ۖ47/ۗ59/ۚ46/۞8).

## §4 — Morfologi dan anotasi

### §4.1 — Tabel morfologi

| Lokus | Kata | Morfologi (QAC) | Akar | Lema | Kelas | Catatan |
|---|---|---|---|---|---|---|
| 3:151:1 | sanul'qī | FUT+V | l-q-y | alqā | berkonten (T) | lema 1 dari 2 (lihat §4.2) |
| 3:151:2 | fī | P | — | — | fungsi |  |
| 3:151:3 | qulūbi | N | q-l-b | qalb | berkonten (T) |  |
| 3:151:4 | alladhīna | REL | — | — | fungsi |  |
| 3:151:5 | kafarū | V+PRON | k-f-r | kafara | berkonten (T) |  |
| 3:151:6 | l-ruʿ'ba | N | r-ʿ-b | ruʿb | berkonten (T) | **akar BARU** |
| 3:151:7 | bimā | P+SUB | — | — | fungsi |  |
| 3:151:8 | ashrakū | V+PRON | sh-r-k | ashraka | berkonten (T) |  |
| 3:151:9 | bil-lahi | P+PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:151:10 | mā | REL | — | — | fungsi |  |
| 3:151:11 | lam | NEG | — | — | fungsi |  |
| 3:151:12 | yunazzil | V | n-z-l | nazzala | berkonten (T) | lema 1 dari 2 (lihat §4.2) |
| 3:151:13 | bihi | P+PRON | — | — | fungsi |  |
| 3:151:14 | sul'ṭānan | N | s-l-ṭ | sulṭān | berkonten (T) | **akar BARU** |
| 3:151:15 | wamawāhumu | REM+N+PRON | ʾ-w-y | maʾwā | berkonten (T) | **akar BARU** |
| 3:151:16 | l-nāru | N | n-w-r | nār | berkonten (D) | DRAF — A1 (n-w-r) |
| 3:151:17 | wabi'sa | REM+V | b-ʾ-s | biʾsa | berkonten (T) |  |
| 3:151:18 | mathwā | N | th-w-y | mathwā | berkonten (T) | **akar BARU** |
| 3:151:19 | l-ẓālimīna | N | ẓ-l-m | ẓālim | berkonten (T) |  |
| 3:152:1 | walaqad | REM+EMPH+CERT | — | — | fungsi |  |
| 3:152:2 | ṣadaqakumu | V+PRON | ṣ-d-q | ṣadaqa | berkonten (T) |  |
| 3:152:3 | l-lahu | PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:152:4 | waʿdahu | N+PRON | w-ʿ-d | waʿd | berkonten (T) |  |
| 3:152:5 | idh | T | — | — | fungsi | **lokus baru saksi 74** (aturan maju D-1509/B5, lihat §4.5) |
| 3:152:6 | taḥussūnahum | V+PRON+PRON | ḥ-s-s | ḥassa | berkonten (T) |  |
| 3:152:7 | bi-idh'nihi | P+N+PRON | ʾ-dh-n | idhn | berkonten (T) |  |
| 3:152:8 | ḥattā | INC | — | — | fungsi |  |
| 3:152:9 | idhā | T | — | — | fungsi | **saksi 99 (DIKUNCI koordinator 2026-12-01)** (lihat §4.5, §9.2) |
| 3:152:10 | fashil'tum | V+PRON | f-sh-l | fashila | berkonten (T) |  |
| 3:152:11 | watanāzaʿtum | CONJ+V+PRON | n-z-ʿ | tanāzaʿa | berkonten (T) |  |
| 3:152:12 | fī | P | — | — | fungsi |  |
| 3:152:13 | l-amri | N | ʾ-m-r | amr | berkonten (T) |  |
| 3:152:14 | waʿaṣaytum | CONJ+V+PRON | ʿ-ṣ-y | ʿaṣā | berkonten (T) |  |
| 3:152:15 | min | P | — | — | fungsi |  |
| 3:152:16 | baʿdi | N | b-ʿ-d | baʿd | berkonten (T) | N genitif (bukan T) — berkonten, bukan saksi |
| 3:152:17 | mā | SUB | — | — | fungsi |  |
| 3:152:18 | arākum | V+PRON | r-ʾ-y | arā | berkonten (T) |  |
| 3:152:19 | mā | REL | — | — | fungsi |  |
| 3:152:20 | tuḥibbūna | V+PRON | ḥ-b-b | aḥabba | berkonten (T) |  |
| 3:152:21 | minkum | P+PRON | — | — | fungsi |  |
| 3:152:22 | man | REL | — | — | fungsi |  |
| 3:152:23 | yurīdu | V | r-w-d | arāda | berkonten (T) |  |
| 3:152:24 | l-dun'yā | N | d-n-w | dunyā | berkonten (T) |  |
| 3:152:25 | waminkum | CONJ+P+PRON | — | — | fungsi |  |
| 3:152:26 | man | REL | — | — | fungsi |  |
| 3:152:27 | yurīdu | V | r-w-d | arāda | berkonten (T) |  |
| 3:152:28 | l-ākhirata | N | ʾ-kh-r | ākhir | berkonten (D) | DRAF — A1 (ʾ-kh-r); lema 1 dari 2 (lihat §4.2) |
| 3:152:29 | thumma | CONJ | — | — | fungsi |  |
| 3:152:30 | ṣarafakum | V+PRON | ṣ-r-f | ṣarafa | berkonten (T) |  |
| 3:152:31 | ʿanhum | P+PRON | — | — | fungsi |  |
| 3:152:32 | liyabtaliyakum | PRP+V+PRON | b-l-w | ibtalā | berkonten (T) |  |
| 3:152:33 | walaqad | REM+EMPH+CERT | — | — | fungsi |  |
| 3:152:34 | ʿafā | V | ʿ-f-w | ʿafā | berkonten (T) |  |
| 3:152:35 | ʿankum | P+PRON | — | — | fungsi |  |
| 3:152:36 | wal-lahu | REM+PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:152:37 | dhū | N | dh-w-y | dhū | berkonten (D) | DRAF — QAC tanpa akar, dh-w-y hanya dugaan kamus (preseden 2:105:23, 3:4:17); lema 1 dari 2 (lihat §4.2) |
| 3:152:38 | faḍlin | N | f-ḍ-l | faḍl | berkonten (T) |  |
| 3:152:39 | ʿalā | P | — | — | fungsi |  |
| 3:152:40 | l-mu'minīna | N | ʾ-m-n | muʾmin | berkonten (T) | lema 1 dari 2 (lihat §4.2) |
| 3:153:1 | idh | T | — | — | fungsi | **lokus baru saksi 74** (aturan maju D-1509/B5, lihat §4.5) |
| 3:153:2 | tuṣ'ʿidūna | V+PRON | ṣ-ʿ-d | aṣʿada | berkonten (T) | **akar BARU** |
| 3:153:3 | walā | CIRC+NEG | — | — | fungsi |  |
| 3:153:4 | talwūna | V+PRON | l-w-y | lawā | berkonten (T) |  |
| 3:153:5 | ʿalā | P | — | — | fungsi |  |
| 3:153:6 | aḥadin | N | ʾ-ḥ-d | aḥad | berkonten (T) |  |
| 3:153:7 | wal-rasūlu | CIRC+N | r-s-l | rasūl | berkonten (T) |  |
| 3:153:8 | yadʿūkum | V+PRON | d-ʿ-w | daʿā | berkonten (T) |  |
| 3:153:9 | fī | P | — | — | fungsi |  |
| 3:153:10 | ukh'rākum | N+PRON | ʾ-kh-r | ukhrā | berkonten (D) | DRAF — A1 (ʾ-kh-r); lema 2 dari 2 (lihat §4.2) |
| 3:153:11 | fa-athābakum | REM+V+PRON | th-w-b | athāba | berkonten (T) |  |
| 3:153:12 | ghamman | N | gh-m-m | ghamm | berkonten (T) |  |
| 3:153:13 | bighammin | P+N | gh-m-m | ghamm | berkonten (T) |  |
| 3:153:14 | likaylā | P+SUB | — | — | fungsi |  |
| 3:153:15 | taḥzanū | V+PRON | ḥ-z-n | ḥazina | berkonten (T) |  |
| 3:153:16 | ʿalā | P | — | — | fungsi |  |
| 3:153:17 | mā | REL | — | — | fungsi |  |
| 3:153:18 | fātakum | V+PRON | f-w-t | fāta | berkonten (T) | **akar BARU** |
| 3:153:19 | walā | CONJ+NEG | — | — | fungsi |  |
| 3:153:20 | mā | REL | — | — | fungsi |  |
| 3:153:21 | aṣābakum | V+PRON | ṣ-w-b | aṣāba | berkonten (T) |  |
| 3:153:22 | wal-lahu | REM+PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:153:23 | khabīrun | N | kh-b-r | khabīr | berkonten (T) |  |
| 3:153:24 | bimā | P+REL | — | — | fungsi |  |
| 3:153:25 | taʿmalūna | V+PRON | ʿ-m-l | ʿamila | berkonten (T) |  |
| 3:154:1 | thumma | CONJ | — | — | fungsi |  |
| 3:154:2 | anzala | V | n-z-l | anzala | berkonten (T) | lema 2 dari 2 (lihat §4.2) |
| 3:154:3 | ʿalaykum | P+PRON | — | — | fungsi |  |
| 3:154:4 | min | P | — | — | fungsi |  |
| 3:154:5 | baʿdi | N | b-ʿ-d | baʿd | berkonten (T) | N genitif (bukan T) — berkonten, bukan saksi |
| 3:154:6 | l-ghami | N | gh-m-m | ghamm | berkonten (T) |  |
| 3:154:7 | amanatan | N | ʾ-m-n | amana | berkonten (T) | lema 2 dari 2 (lihat §4.2); lema kata benda *amana* (bukan *amān*) — lihat §4.6 |
| 3:154:8 | nuʿāsan | N | n-ʿ-s | nuʿās | berkonten (T) | **akar BARU** |
| 3:154:9 | yaghshā | V | gh-sh-w | ghashiya | berkonten (T) | **akar BARU** |
| 3:154:10 | ṭāifatan | N | ṭ-w-f | ṭāifa | berkonten (T) |  |
| 3:154:11 | minkum | P+PRON | — | — | fungsi |  |
| 3:154:12 | waṭāifatun | CIRC+N | ṭ-w-f | ṭāifa | berkonten (T) |  |
| 3:154:13 | qad | CERT | — | — | fungsi |  |
| 3:154:14 | ahammathum | V+PRON | h-m-m | ahamma | berkonten (T) |  |
| 3:154:15 | anfusuhum | N+PRON | n-f-s | nafs | berkonten (T) |  |
| 3:154:16 | yaẓunnūna | V+PRON | ẓ-n-n | ẓanna | berkonten (T) | lema 1 dari 2 (lihat §4.2) |
| 3:154:17 | bil-lahi | P+PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:154:18 | ghayra | N | gh-y-r | ghayr | berkonten (T) |  |
| 3:154:19 | l-ḥaqi | N | ḥ-q-q | ḥaqq | berkonten (T) |  |
| 3:154:20 | ẓanna | N | ẓ-n-n | ẓann | berkonten (T) | lema 2 dari 2 (lihat §4.2) |
| 3:154:21 | l-jāhiliyati | N | j-h-l | jāhiliyya | berkonten (T) |  |
| 3:154:22 | yaqūlūna | V+PRON | q-w-l | qāla | berkonten (T) |  |
| 3:154:23 | hal | INTG | — | — | fungsi |  |
| 3:154:24 | lanā | P+PRON | — | — | fungsi |  |
| 3:154:25 | mina | P | — | — | fungsi |  |
| 3:154:26 | l-amri | N | ʾ-m-r | amr | berkonten (T) |  |
| 3:154:27 | min | P | — | — | fungsi |  |
| 3:154:28 | shayin | N | sh-y-ʾ | shayʾ | berkonten (T) |  |
| 3:154:29 | qul | V | q-w-l | qāla | berkonten (T) |  |
| 3:154:30 | inna | ACC | — | — | fungsi |  |
| 3:154:31 | l-amra | N | ʾ-m-r | amr | berkonten (T) |  |
| 3:154:32 | kullahu | N+PRON | k-l-l | kull | berkonten (T) |  |
| 3:154:33 | lillahi | P+PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:154:34 | yukh'fūna | V+PRON | kh-f-y | akhfā | berkonten (T) |  |
| 3:154:35 | fī | P | — | — | fungsi |  |
| 3:154:36 | anfusihim | N+PRON | n-f-s | nafs | berkonten (T) |  |
| 3:154:37 | mā | REL | — | — | fungsi |  |
| 3:154:38 | lā | NEG | — | — | fungsi |  |
| 3:154:39 | yub'dūna | V+PRON | b-d-w | abdā | berkonten (T) |  |
| 3:154:40 | laka | P+PRON | — | — | fungsi |  |
| 3:154:41 | yaqūlūna | V+PRON | q-w-l | qāla | berkonten (T) |  |
| 3:154:42 | law | COND | — | — | fungsi |  |
| 3:154:43 | kāna | V | k-w-n | kāna | berkonten (T) |  |
| 3:154:44 | lanā | P+PRON | — | — | fungsi |  |
| 3:154:45 | mina | P | — | — | fungsi |  |
| 3:154:46 | l-amri | N | ʾ-m-r | amr | berkonten (T) |  |
| 3:154:47 | shayon | N | sh-y-ʾ | shayʾ | berkonten (T) |  |
| 3:154:48 | mā | NEG | — | — | fungsi |  |
| 3:154:49 | qutil'nā | V+PRON | q-t-l | qatala | berkonten (T) | pasif → lema aktif *qatala* (preseden 3:144:13); lema 1 dari 2 (lihat §4.2) |
| 3:154:50 | hāhunā | VOC+DEM | — | — | fungsi | VOC + DEM, tanpa akar — fungsi |
| 3:154:51 | qul | V | q-w-l | qāla | berkonten (T) |  |
| 3:154:52 | law | COND | — | — | fungsi |  |
| 3:154:53 | kuntum | V+PRON | k-w-n | kāna | berkonten (T) |  |
| 3:154:54 | fī | P | — | — | fungsi |  |
| 3:154:55 | buyūtikum | N+PRON | b-y-t | bayt | berkonten (T) |  |
| 3:154:56 | labaraza | EMPH+V | b-r-z | baraza | berkonten (T) |  |
| 3:154:57 | alladhīna | REL | — | — | fungsi |  |
| 3:154:58 | kutiba | V | k-t-b | kataba | berkonten (T) | pasif → lema aktif *kataba* (preseden D-725) |
| 3:154:59 | ʿalayhimu | P+PRON | — | — | fungsi |  |
| 3:154:60 | l-qatlu | N | q-t-l | qatl | berkonten (T) | maṣdar — lema tersendiri dari *qatala* (preseden D-725); lema 2 dari 2 (lihat §4.2) |
| 3:154:61 | ilā | P | — | — | fungsi |  |
| 3:154:62 | maḍājiʿihim | N+PRON | ḍ-j-ʿ | maḍjaʿ | berkonten (T) | **akar BARU** |
| 3:154:63 | waliyabtaliya | REM+PRP+V | b-l-w | ibtalā | berkonten (T) |  |
| 3:154:64 | l-lahu | PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:154:65 | mā | REL | — | — | fungsi |  |
| 3:154:66 | fī | P | — | — | fungsi |  |
| 3:154:67 | ṣudūrikum | N+PRON | ṣ-d-r | ṣadr | berkonten (T) |  |
| 3:154:68 | waliyumaḥḥiṣa | CONJ+PRP+V | m-ḥ-ṣ | maḥḥaṣa | berkonten (T) |  |
| 3:154:69 | mā | REL | — | — | fungsi |  |
| 3:154:70 | fī | P | — | — | fungsi |  |
| 3:154:71 | qulūbikum | N+PRON | q-l-b | qalb | berkonten (T) |  |
| 3:154:72 | wal-lahu | REM+PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:154:73 | ʿalīmun | N | ʿ-l-m | ʿalīm | berkonten (T) |  |
| 3:154:74 | bidhāti | P+N | dh-w-y | dhāt | berkonten (D) | DRAF — QAC tanpa akar, dh-w-y hanya dugaan kamus (preseden 3:119:26); lema 2 dari 2 (lihat §4.2) |
| 3:154:75 | l-ṣudūri | N | ṣ-d-r | ṣadr | berkonten (T) |  |
| 3:155:1 | inna | ACC | — | — | fungsi |  |
| 3:155:2 | alladhīna | REL | — | — | fungsi |  |
| 3:155:3 | tawallaw | V+PRON | w-l-y | tawallā | berkonten (T) |  |
| 3:155:4 | minkum | P+PRON | — | — | fungsi |  |
| 3:155:5 | yawma | T | y-w-m | yawm | berkonten (T) | **saksi 100 (DIKUNCI koordinator 2026-12-01)** (ẓarf zaman, lihat §4.5, §9.2) |
| 3:155:6 | l-taqā | V | l-q-y | iltaqā | berkonten (T) | lema 2 dari 2 (lihat §4.2) |
| 3:155:7 | l-jamʿāni | N | j-m-ʿ | jamʿ | berkonten (T) |  |
| 3:155:8 | innamā | ACC+PREV | — | — | fungsi |  |
| 3:155:9 | is'tazallahumu | V+PRON | z-l-l | istazalla | berkonten (T) |  |
| 3:155:10 | l-shayṭānu | PN | sh-ṭ-n | shayṭān | berkonten (T) | PN berakar — TERVALIDASI, bukan nama diri |
| 3:155:11 | bibaʿḍi | P+N | b-ʿ-ḍ | baʿḍ | berkonten (T) |  |
| 3:155:12 | mā | REL | — | — | fungsi |  |
| 3:155:13 | kasabū | V+PRON | k-s-b | kasaba | berkonten (T) |  |
| 3:155:14 | walaqad | REM+EMPH+CERT | — | — | fungsi |  |
| 3:155:15 | ʿafā | V | ʿ-f-w | ʿafā | berkonten (T) |  |
| 3:155:16 | l-lahu | PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:155:17 | ʿanhum | P+PRON | — | — | fungsi |  |
| 3:155:18 | inna | ACC | — | — | fungsi |  |
| 3:155:19 | l-laha | PN | ʾ-l-h | Allāh | berkonten (D) | DRAF — A1 |
| 3:155:20 | ghafūrun | N | gh-f-r | ghafūr | berkonten (T) |  |
| 3:155:21 | ḥalīmun | ADJ | ḥ-l-m | ḥalīm | berkonten (T) |  |

Transliterasi per lokus menurut QAC; transliterasi lengkap ada di `parse-qac-3-151-155.txt` dan `morph-rows-3-151-155.json`. Tabel di atas dibangun programatis dari `morph-rows-3-151-155.json` (`gen-tabel-4-1-3-151-155.py`): transliterasi = token pertama tokenline QAC; kode morfologi = singkatan POS QAC dari tokenline; akar = akar QAC (kecuali *dhū*/*bidhāti* — lihat bawah); lema = bentuk sitasi lab.

### §4.2 — Komposisi dan status

- **Total: 180 lokus = 111 berkonten + 69 fungsi + 0 nama diri.** Berkonten: 96 TERVALIDASI + 15 DRAF (ʾ-l-h ×10: 3:151:9, 3:152:3, 3:152:36, 3:153:22, 3:154:17, 3:154:33, 3:154:64, 3:154:72, 3:155:16, 3:155:19; ʾ-kh-r ×2: 3:152:28, 3:153:10; n-w-r ×1: 3:151:16; dh-w-y ×2: 3:152:37, 3:154:74). Per ayat: 3:151 — 13 berkonten (11 T + 2 D) + 6 fungsi; 3:152 — 23 berkonten (19 T + 4 D) + 17 fungsi; 3:153 — 15 berkonten (13 T + 2 D) + 10 fungsi; 3:154 — 47 berkonten (42 T + 5 D) + 28 fungsi; 3:155 — 13 berkonten (11 T + 2 D) + 8 fungsi.
- **77 akar berkonten berbeda, 84 lema** — 7 akar berlema 2 pada rentang ini (l-q-y: *alqā* 3:151:1, *iltaqā* 3:155:6; n-z-l: *nazzala* 3:151:12, *anzala* 3:154:2; ʾ-kh-r: *ākhir* 3:152:28, *ukhrā* 3:153:10; ʾ-m-n: *muʾmin* 3:152:40, *amana* 3:154:7; ẓ-n-n: *ẓanna* 3:154:16, *ẓann* 3:154:20; dh-w-y: *dhū* 3:152:37, *dhāt* 3:154:74; q-t-l: *qatala* 3:154:49, *qatl* 3:154:60). Urutan kemunculan pertama: l-q-y *alqā*, q-l-b *qalb*, k-f-r *kafara*, r-ʿ-b *ruʿb* (BARU), sh-r-k *ashraka*, ʾ-l-h *Allāh* (D), n-z-l *nazzala*, s-l-ṭ *sulṭān* (BARU), ʾ-w-y *maʾwā* (BARU), n-w-r *nār* (D), b-ʾ-s *biʾsa*, th-w-y *mathwā* (BARU), ẓ-l-m *ẓālim*, ṣ-d-q *ṣadaqa*, w-ʿ-d *waʿd*, ḥ-s-s *ḥassa*, ʾ-dh-n *idhn*, f-sh-l *fashila*, n-z-ʿ *tanāzaʿa*, ʾ-m-r *amr*, ʿ-ṣ-y *ʿaṣā*, b-ʿ-d *baʿd*, r-ʾ-y *arā*, ḥ-b-b *aḥabba*, r-w-d *arāda*, d-n-w *dunyā*, ʾ-kh-r *ākhir* (D), ṣ-r-f *ṣarafa*, b-l-w *ibtalā*, ʿ-f-w *ʿafā*, dh-w-y *dhū* (D), f-ḍ-l *faḍl*, ʾ-m-n *muʾmin*, ṣ-ʿ-d *aṣʿada* (BARU), l-w-y *lawā*, ʾ-ḥ-d *aḥad*, r-s-l *rasūl*, d-ʿ-w *daʿā*, ʾ-kh-r *ukhrā* (D, lema 2), th-w-b *athāba*, gh-m-m *ghamm*, ḥ-z-n *ḥazina*, f-w-t *fāta* (BARU), ṣ-w-b *aṣāba*, kh-b-r *khabīr*, ʿ-m-l *ʿamila*, n-z-l *anzala* (lema 2), ʾ-m-n *amana* (lema 2), n-ʿ-s *nuʿās* (BARU), gh-sh-w *ghashiya* (BARU), ṭ-w-f *ṭāifa*, h-m-m *ahamma*, n-f-s *nafs*, ẓ-n-n *ẓanna*, gh-y-r *ghayr*, ḥ-q-q *ḥaqq*, ẓ-n-n *ẓann* (lema 2), j-h-l *jāhiliyya*, q-w-l *qāla*, sh-y-ʾ *shayʾ*, k-l-l *kull*, kh-f-y *akhfā*, b-d-w *abdā*, k-w-n *kāna*, q-t-l *qatala*, b-r-z *baraza*, k-t-b *kataba*, q-t-l *qatl* (lema 2), ḍ-j-ʿ *maḍjaʿ* (BARU), ṣ-d-r *ṣadr*, m-ḥ-ṣ *maḥḥaṣa*, ʿ-l-m *ʿalīm*, dh-w-y *dhāt* (D, lema 2), b-y-t *bayt*, w-l-y *tawallā*, y-w-m *yawm*, l-q-y *iltaqā* (lema 2), j-m-ʿ *jamʿ*, z-l-l *istazalla*, sh-ṭ-n *shayṭān*, b-ʿ-ḍ *baʿḍ*, k-s-b *kasaba*, gh-f-r *ghafūr*, ḥ-l-m *ḥalīm*.
- **Nama diri: 0** pada rentang ini.
- **Akar DRAF (15 lokus, 4 akar): ʾ-l-h ×10** — 3:151:9, 3:152:3, 3:152:36, 3:153:22, 3:154:17, 3:154:33, 3:154:64, 3:154:72, 3:155:16, 3:155:19 (A1, TAHAN DRAF); **ʾ-kh-r ×2** — 3:152:28, 3:153:10 (A1); **n-w-r ×1** — 3:151:16 (A1); **dh-w-y ×2** — 3:152:37, 3:154:74 (A1; QAC tanpa akar — lihat §4.6).
- **Koreksi pencatatan (D-4423):** hitungan awal sesi ini — 110 berkonten (95 T + 15 D) + 70 fungsi, 82 lema — **dikoreksi** saat pembangunan tabel §4.1 dari `morph-rows-3-151-155.json`. (a) Komposisi: *bidhāti* 3:154:74 adalah lokus berkonten DRAF di bawah dh-w-y (preseden *dhū* 2:105:23, 3:4:17 dan *bidhāti* 3:119:26), bukan fungsi — sehingga 3:154 = 47 berkonten + 28 fungsi, dan total = **111 berkonten (96 T + 15 D) + 69 fungsi**. Daftar 15 lokus DRAF sendiri sudah memuat *bidhāti*; hitungan awal yang mengeluarkannya dari berkonten adalah inkonsistensi aritmetik, bukan keputusan klasifikasi. (b) Lema: 82 → **84** — dh-w-y berlema 2 (*dhū* 3:152:37, *dhāt* 3:154:74; preseden lema *dhū* dossier 3:1-5 dan lema *dhāt* dossier 3:116-120) dan q-t-l berlema 2 (*qatala* 3:154:49, *qatl* 3:154:60 — maṣdar dihitung lema tersendiri, preseden D-725 dan q-w-l *qawl*/*qāla* dossier 3:146-150). Kedua koreksi ini bersifat pencatatan atas data yang sama, bukan perubahan klasifikasi; koordinator diminta mencatatnya (§9.1 butir 12).

### §4.3 — Akar baru

**SEMBILAN akar baru pada rentang ini** (pola eksak `| akar |` atas 624 berkas `.md` di `hidden_files` = 0 hit; verifikasi jalur 2/3 — pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat §4.7):

| Akar | Lema | Lokus pertama | Jumlah kejadian di Tanzil | Bukti (QAC + Tanzil-wide) |
|---|---|---|---|---|
| f-w-t | fāta | 3:153:18 | 3 tulen | QAC-verif 34:51:6 *fawta*, 67:3:12 *tafāwut* tulen; FP 5:30:1 = ṭ-w-ʿ, 35:36:9 = m-w-t, 48:10:23 = ʾ-t-y, 100:2:1 = w-r-y — lihat §4.7 |
| gh-sh-w | ghashiya | 3:154:9 | 4 tulen | QAC-verif 2:7:9 *ghishāwah*, 11:5:9 *yastaghshūna* tulen — lihat §4.7 |
| n-ʿ-s | nuʿās | 3:154:8 | 2 tulen | QAC-verif 8:11:3 tulen — lihat §4.7 |
| r-ʿ-b | ruʿb | 3:151:6 | 5 tulen | QAC-verif 8:12:16, 18:18:22 tulen — lihat §4.7 |
| s-l-ṭ | sulṭān | 3:151:14 | 39 tulen | QAC-verif 4:91:31, 17:65:6, 59:6:16 tulen — lihat §4.7 |
| th-w-y | mathwā | 3:151:18 | 14 tulen | QAC-verif 12:21:8, 28:45:9 tulen — lihat §4.7 |
| ʾ-w-y | maʾwā | 3:151:15 | 30 tulen | QAC-verif 3:162:10, 18:10:2, 12:69:5, 8:26:12 tulen; FP 3:7:26 = ʾ-w-l, 2:5:1 = tanpa akar, 2:136:16 = ʾ-t-y, 4:163:2 = w-ḥ-y — lihat §4.7 |
| ḍ-j-ʿ | maḍjaʿ | 3:154:62 | 3 tulen | QAC-verif 4:34:28, 32:16:4 tulen — lihat §4.7 |
| ṣ-ʿ-d | aṣʿada | 3:153:2 | 9 tulen | QAC-verif 4:43:39 *ṣaʿīdan*, 72:17:10 *ṣaʿadan* tulen — lihat §4.7 |

**Total akar lab NAIK 540 → 549 (539 TERVALIDASI, 10 DRAF).** Daftar 10 DRAF lab TIDAK berubah. Akar-akar baru diusulkan TERVALIDASI (§9 butir 1) — klasifikasi QAC di lokus pertama terverifikasi, dan klasifikasi Tanzil-wide kata-per-kata memakai morfologi QAC (lihat §4.7).

### §4.4 — Akar yang sudah ada

68 dari 77 akar rentang ini sudah ada di lab (pola eksak `| akar |` atas 624 berkas `.md` = ≥1 hit, tidak dihitung ulang): l-q-y (31), q-l-b (61), k-f-r (213), sh-r-k (34), ʾ-l-h (689), n-z-l (99), n-w-r (67), b-ʾ-s (35), ẓ-l-m (115), ṣ-d-q (73), w-ʿ-d (19), ḥ-s-s (4), ʾ-dh-n (39), f-sh-l (3), n-z-ʿ (2), ʾ-m-r (67), ʿ-ṣ-y (10), b-ʿ-d (132), r-ʾ-y (53), ḥ-b-b (68), r-w-d (33), d-n-w (65), ʾ-kh-r (105), ṣ-r-f (3), b-l-w (15), ʿ-f-w (30), dh-w-y (20), f-ḍ-l (48), ʾ-m-n (291), l-w-y (9), ʾ-ḥ-d (40), r-s-l (90), d-ʿ-w (51), th-w-b (13), gh-m-m (8), ḥ-z-n (22), ṣ-w-b (23), kh-b-r (10), ʿ-m-l (109), ṭ-w-f (17), h-m-m (3), n-f-s (142), ẓ-n-n (15), gh-y-r (41), ḥ-q-q (113), j-h-l (8), q-w-l (451), sh-y-ʾ (194), k-l-l (92), kh-f-y (18), b-d-w (15), k-w-n (308), q-t-l (95), b-r-z (4), k-t-b (221), ṣ-d-r (5), m-ḥ-ṣ (5), ʿ-l-m (373), b-y-t (28), w-l-y (117), y-w-m (118), j-m-ʿ (27), z-l-l (5), sh-ṭ-n (20), b-ʿ-ḍ (68), k-s-b (50), gh-f-r (73), ḥ-l-m (14) — seluruhnya TERVALIDASI (kecuali ʾ-l-h, ʾ-kh-r, n-w-r, dh-w-y — DRAF warisan). Hit terkecil yang HIT: n-z-ʿ 2 — pencatatan akar lab yang sah, bukan akar baru; f-sh-l 3, h-m-m 3, ṣ-r-f 3, ḥ-s-s 4, b-r-z 4, ṣ-d-r 5, m-ḥ-ṣ 5, z-l-l 5.

### §4.5 — Saksi ẓarf: dua lokus *idh* → saksi 74; saksi 99 (*idhā*) + saksi 100 (*yawma*) — DIKUNCI koordinator 2026-12-01

| Lokus | Bentuk | Label QAC | Akar | Perlakuan |
|---|---|---|---|---|
| 3:152:5 | *idh* | T | — (tanpa akar) | **lokus baru saksi 74** (aturan maju D-1509/B5, opsi b) |
| 3:152:9 | *idhā* | T | — (tanpa akar) | **saksi 99 (DIKUNCI)** — lihat bawah |
| 3:152:16 | *baʿdi* | N | b-ʿ-d | berkonten (genitif), bukan saksi |
| 3:153:1 | *idh* | T | — (tanpa akar) | **lokus baru saksi 74** (aturan maju D-1509/B5, opsi b) |
| 3:154:5 | *baʿdi* | N | b-ʿ-d | berkonten (genitif), bukan saksi |
| 3:154:50 | *hāhunā* | VOC + DEM | — (tanpa akar) | fungsi, bukan saksi |
| 3:155:5 | *yawma* | T | y-w-m | **saksi 100 (DIKUNCI)** — lihat bawah |

**Alasan:** *idh* 3:152:5 dan *idh* 3:153:1 adalah lokus *idh* murni (tanpa *wa-*) berikutnya sesudah saksi 74 — keduanya melekat pada saksi 74 menurut aturan maju opsi b (D-1509/B5): preseden lokus *idh* 3:8:6, 3:35:1, 3:122:1, 3:124:1. Tidak ada lokus *wa-idh* pada rentang ini (*wa-idh* tetap tanpa nomor). *idhā* 3:152:9 adalah kata yang berbeda dari *idh* — penomoran per lokus (B2; preseden saksi 9 *wa-idhā* 2:117:4, saksi 26 *idhā* 2:156:2, saksi 96/97 *wa-idhā* 3:119:9/13, saksi 98 *idhā* 3:135:2) → *idhā* 3:152:9 **DIKUNCI sebagai saksi 99**. *yawma* 3:155:5 (T, berakar y-w-m) **DIKUNCI sebagai saksi 100** — preseden: lokus *yawma* masing-masing mendapat nomor baru (saksi 6/8, 32, 86, 92). *baʿdi* 3:152:16 dan 3:154:5 dilabel QAC N (genitif), bukan T — berkonten di bawah b-ʿ-d, bukan saksi. *hāhunā* 3:154:50 (VOC + DEM, tanpa akar) = fungsi. **Saksi bebas berikutnya: 101.**

### §4.6 — Catatan akar dan nama diri

- **ʾ-l-h — sepuluh lokus DRAF** (3:151:9, 3:152:3, 3:152:36, 3:153:22, 3:154:17, 3:154:33, 3:154:64, 3:154:72, 3:155:16, 3:155:19) — TAHAN DRAF sesuai A1 (D-4396).
- **ʾ-kh-r — dua lokus DRAF** (3:152:28 *ākhir*, 3:153:10 *ukhrā*) — TAHAN DRAF sesuai A1 (D-4397); dua lema *ākhir*/*ukhrā* (D-4418).
- **n-w-r — satu lokus DRAF** (3:151:16 *l-nāru*) — TAHAN DRAF sesuai A1 (D-4398).
- **dh-w-y — dua lokus DRAF** (3:152:37 *dhū*, 3:154:74 *bidhāti*) — TAHAN DRAF sesuai A1; QAC tanpa akar pada kedua lokus; "QAC tanpa akar, dh-w-y hanya dugaan kamus" (D-4399); preseden *dhū* 2:105:23 dan 3:4:17, *bidhāti* 3:119:26; dua lema *dhū*/*dhāt* (D-4421).
- **l-q-y — dua lema** (D-4416): *alqā* (bentuk IV, 3:151:1) dan *iltaqā* (bentuk VIII, 3:155:6) — satu akar, dua lema.
- **n-z-l — dua lema** (D-4417): *nazzala* (bentuk II, 3:151:12) dan *anzala* (bentuk IV, 3:154:2) — satu akar, dua lema.
- **ʾ-m-n — dua lema** (D-4419): *muʾmin* (partisip aktif bentuk IV, 3:152:40) dan *amana* (kata benda, 3:154:7 *amanatan*) — satu akar, dua lema. **Catatan lema:** bentuk sitasi kata benda 3:154:7 adalah *amana* (ʾamana = keamanan, rasa aman), bukan *amān* — kata *amanatan* (أَمَنَةً) adalah nomina ʾamana, bukan bentuk *amān* (أَمَان); tidak ada preseden *amanatan* di dossier-dossier sebelumnya (0 hit) — pilihan lema ini DIKONFIRMASI koordinator 2026-12-01 (§9.1 butir 2).
- **ẓ-n-n — dua lema** (D-4420): *ẓanna* (fiʿil, 3:154:16) dan *ẓann* (nomina/maṣdar, 3:154:20) — satu akar, dua lema.
- **q-t-l — dua lema** (D-4422): *qatala* (fiʿil, 3:154:49 *qutilʾnā* — bentuk pasif, lema aktif *qatala*, preseden 3:144:13) dan *qatl* (maṣdar, 3:154:60 *l-qatlu* — maṣdar dihitung lema tersendiri, preseden D-725 dan q-w-l *qawl*/*qāla* dossier 3:146-150) — satu akar, dua lema.
- **Bentuk pasif → lema aktif:** *qutilʾnā* 3:154:49 → *qatala* (preseden 3:144:13); *kutiba* 3:154:58 → *kataba* (preseden D-725 — *kutiba* adalah kemunculan pertama lema fiʿil *kataba* di samping nomina *kitāb*).
- **sh-ṭ-n — TERVALIDASI, bukan nama diri** (D-4426): *l-shayṭānu* 3:155:10 adalah PN berakar (QAC: akar sh-ṭ-n) — berkonten TERVALIDASI; nama diri = PN tanpa akar (mis. Badr 3:123:4). **Tidak ada nama diri pada rentang ini.**
- **Bayna.co: tombol mentah = QAC 5/5** — tidak ada senyawa yang perlu digabung pada rentang ini; **0 mismatch** Bayna vs QAC; **0 Bayna-r pada lokus tanpa-akar QAC**.

### §4.7 — Verifikasi akar baru

Metode: **verifikasi jalur 2/3** (pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat `verifikasi-akar-baru-3-151-155.py` / `.txt`). Peta karakter-karakter akar (setelah normalisasi *alif*/*hamzah*/*tāʾ marbūṭah* dan strip diacritics) digunakan untuk menghitung kandidat; tiap kandidat diklasifikasi **tulen/FP** dari morfologi QAC (bukan dari heuristik huruf). Klasifikasi QAC atas lokus-lokus di luar rentang ini diverifikasi langsung dari halaman `wordmorphology.jsp` (`qac-verif-akar-3-151-155/`, 30 halaman):

- **f-w-t** — *fātakum* 3:153:18; **6 kandidat subsekuens**. Tulen terverifikasi QAC = f-w-t: 3:153:18 (rentang ini), **34:51:6 *fawta***, **67:3:12 *tafāwut*** — **3 tulen di seluruh Tanzil**. FP terverifikasi: **5:30:1 *faṭawwaʿat* — QAC = ṭ-w-ʿ**; **35:36:9 *fayamūtū* — QAC = m-w-t**; **48:10:23 *fasayuʾtīhi* — QAC = ʾ-t-y**; **100:2:1 *fal-mūriyāt* — QAC = w-r-y**.
- **gh-sh-w** — *yaghshā* 3:154:9; **4 kandidat subsekuens, semuanya tulen**. Tulen terverifikasi QAC = gh-sh-w: 3:154:9 (rentang ini), **2:7:9 *ghishāwah***, **11:5:9 *yastaghshūna***, 45:23:17 *ghishāwatan*, 71:7:10 *wastaghshaw* — **4 tulen di seluruh Tanzil** (2:7:9 dan 11:5:9 diverifikasi langsung dari halaman QAC; 45:23:17 dan 71:7:10 bentuk yang sama polanya).
- **n-ʿ-s** — *nuʿāsan* 3:154:8; **2 kandidat subsekuens, keduanya tulen**. Tulen terverifikasi QAC = n-ʿ-s: 3:154:8 (rentang ini) dan **8:11:3 *al-nuʿās*** (diverifikasi langsung) — **2 tulen di seluruh Tanzil**.
- **r-ʿ-b** — *ruʿba* 3:151:6; **5 kandidat subsekuens, semuanya tulen**. Tulen terverifikasi QAC = r-ʿ-b: 3:151:6 (rentang ini), **8:12:16 *al-ruʿba***, **18:18:22 *ruʿban*** (keduanya diverifikasi langsung), 33:26:12 *al-ruʿba*, 59:2:32 *al-ruʿba* — **5 tulen di seluruh Tanzil**, semuanya bentuk *ruʿb*.
- **s-l-ṭ** — *sulṭānan* 3:151:14; **39 kandidat subsekuens, semuanya tulen** (*sulṭān*/*sallaṭa*). Tulen terverifikasi QAC: 3:151:14 (rentang ini), **4:91:31 *sulṭānan***, **17:65:6 *sulṭānun***, **59:6:16 *yusalliṭu*** (ketiganya diverifikasi langsung) — **39 tulen di seluruh Tanzil**.
- **th-w-y** — *mathwā* 3:151:18; **14 kandidat subsekuens, semuanya tulen** (*mathwā*/*thāwiyan*). Tulen terverifikasi QAC: 3:151:18 (rentang ini), **12:21:8 *mathwāhu***, **28:45:9 *thāwiyan*** (keduanya diverifikasi langsung) — **14 tulen di seluruh Tanzil**.
- **ʾ-w-y** — *maʾwā* 3:151:15; **525 kandidat subsekuens (rerun dengan akar 'اوي')**. **Bug ditemukan dan diperbaiki:** jalankan pertama memakai akar 'أوي' (U+0623) sehingga 0 kandidat, karena normalisasi strip mengubah U+0623 → U+0627; rerun dengan 'اوي' menghasilkan 525 kandidat. Tulen = **30** (semua bentuk *maʾwā*/*āwā*): 3:151:15, 3:162:10, 3:197:4, 4:97:24, 4:121:2, 5:72:28, 8:16:17, 8:26:12, 9:73:8, 9:95:13, 10:8:2, 11:80:8, 12:69:5, 12:99:5, 13:18:24, 17:97:22, 18:10:2, 18:63:4, 23:50:6, 24:57:8, 29:25:22, 32:19:8, 32:20:4, 45:34:9, 53:15:3, 57:15:10, 66:9:8, 79:39:4, 79:41:4, 93:6:4 — QAC-verif 3:162:10 *maʾwā*, 18:10:2 *āwā*, 12:69:5 *āwā*, 8:26:12 *fa-āwākum* tulen. FP terverifikasi: **3:7:26 *taʾwīl* = ʾ-w-l**; **2:5:1 *ūlāika* = tanpa akar** (demonstratif); **2:136:16 *ūtīya* = ʾ-t-y**; **4:163:2 *awḥaynā* = w-ḥ-y**. Sisa 495 kandidat masuk kelas-kelas FP yang sama: ʾ-w-l (*ūlāika*/*awliyāʾ*/*ūlū*/*taʾwīl*), ʾ-t-y (*ūtīya*), w-ḥ-y (*awḥā*), gh-w-y, th-w-y (*thāwiyan* 28:45:9 — akar baru rentang ini), h-w-y, kh-w-y, ʾ-b-w, ʾ-kh-w, w-d-y, r-ʾ-y, n-b-ʾ, w-z-ʿ, w-ʿ-y, ʾ-w-b.
- **ḍ-j-ʿ** — *maḍājiʿihim* 3:154:62; **3 kandidat subsekuens, semuanya tulen**. Tulen terverifikasi QAC = ḍ-j-ʿ: 3:154:62 (rentang ini), **4:34:28 *al-maḍājiʿ***, **32:16:4 *al-maḍājiʿ*** (keduanya diverifikasi langsung) — **3 tulen di seluruh Tanzil**, semuanya bentuk *maḍjaʿ*.
- **ṣ-ʿ-d** — *tuṣʿidūna* 3:153:2; **9 kandidat subsekuens, semuanya tulen**. Tulen terverifikasi QAC = ṣ-ʿ-d: 3:153:2 (rentang ini), **4:43:39 *ṣaʿīdan***, **72:17:10 *ṣaʿadan*** (keduanya diverifikasi langsung), 5:6:41, 6:125:18, 18:8:5, 18:40:14, 35:10:9, 74:17:2 — **9 tulen di seluruh Tanzil** (termasuk *ṣaʿīdan* dan *ṣaʿadan*).

**QAC 180/180 halaman morfologi berhasil di-fetch tanpa kekurangan** (lengkap tanpa head/tokenline hilang — D-4415). **Bayna.co: 0 `data-r` mismatch vs QAC**; **0 Bayna-r pada lokus tanpa-akar QAC** (D-4414).

### §4.8 — Terjemahan lema (DIKUNCI koordinator 2026-12-01)

| Akar | Lema | Terjemahan |
|---|---|---|
| f-w-t | fāta | luput |
| gh-sh-w | ghashiya | menutupi |
| n-ʿ-s | nuʿās | kantuk |
| r-ʿ-b | ruʿb | rasa takut |
| s-l-ṭ | sulṭān | kekuasaan / keterangan (hujjah) |
| th-w-y | mathwā | tempat tinggal |
| ʾ-w-y | maʾwā | tempat kembali |
| ḍ-j-ʿ | maḍjaʿ | tempat berbaring |
| ṣ-ʿ-d | aṣʿada | naik / mendaki |

Dasar terjemahan yang DIKUNCI: f-w-t — R33 3:153 "apa yang luput dari kamu"; Saheeh "that which had escaped you". gh-sh-w — R33 3:154 "kantuk yang meliputi segolongan dari kamu"; Saheeh "drowsiness, overcoming a faction of you". n-ʿ-s — R33 3:154 "(berupa) kantuk"; Saheeh "drowsiness". r-ʿ-b — R33 3:151 "rasa takut"; Saheeh "terror". s-l-ṭ — R33 3:151 "keterangan"; Saheeh "authority"; tafsir Jalalayn "wewenang". th-w-y — R33 3:151 "tempat tinggal"; Saheeh "residence". ʾ-w-y — R33 3:151 "tempat kembali mereka"; Saheeh "their refuge". ḍ-j-ʿ — R33 3:154 "ke tempat mereka terbunuh"; Saheeh "their death beds"; Jalalayn "tempat pembunuhan mereka". ṣ-ʿ-d — R33 3:153 "ketika kamu lari" (terjemahan kontekstual "mendaki"); Saheeh "[fled and] climbed [the mountain]"; Jalalayn "melarikan diri" — lema *aṣʿada* "naik/mendaki" mengikuti bentuk IV *tuṣʿidūna*.

## §5 — Tafsir

### §5.1 — Hamka (Tafsir Al-Azhar), 5/5

#### §5.1.1 — Batas segmen dan ukuran

| Ayat | Offset norm (hamka02.txt) | Panjang segmen | Ekor kutipan | Komentar proper | Halaman (inferensi DRAF) |
|---|---|---|---|---|---|
| 3:151 | 668547–670837 | 2.289 kar | 125 kar | 2.145 kar | 951–952 |
| 3:152 | 670837–679414 | 8.576 kar | 74 kar | 8.423 kar | 952–955 |
| 3:153 | 679414–683814 | 4.399 kar | 132 kar | 2.412 kar | 955–957 |
| 3:154 | 683814–690333 | 6.518 kar | 94 kar | 6.371 kar | 957–959 |
| 3:155 | 690333–696044 | 5.710 kar | 82 kar | 3.529 kar | 959–962 |
| **Total** | | **27.492 kar** | **507 kar** | **22.880 kar** | |

Header halaman dalam segmen: 238 kar (10 penanda halaman: "952 Tafsir Al-Azhar" 19 kar @670332, "Surat Ali Imran (Ayat 152) 953" 30 kar @672766, "954 Tafsir Al-Azhar" 19 kar @675554, "Surat Ali Imran (Ayat 153) 955" 30 kar @678495, "956 Tafsir Al-Azhar" 19 kar @681268, "Surat Ali Imran (Ayat 154) 957" 30 kar @683180, "958 Tafsir Al-Azhar" 19 kar @685407, "Surat Ali Imran (Ayat 154-155) 959" 34 kar @688257, "960 Tafsir Al-Azhar" 19 kar @690851, "962 Tafsir Al-Azhar" 19 kar @695281). Arab chars = 0 di kelima segmen (diperiksa programatis). Penanda batas segmen: `(pangkal ayat 151)` di 668547, `(pangkal ayat 152)` di 670837, `(pangkal ayat 153)` di 679414, `(pangkal ayat 154)` di 683814, `(pangkal ayat 155)` di 690333; `(pangkal ayat 156)` di 696044 adalah batas akhir segmen 155 (awal segmen 156, di luar rentang ini). **`(pangkal ayat 151)` = 2 di SELURUH `hamka02.txt`** — di norm 668547 (penanda segmen Ali 'Imran) dan di norm 2104844, kutipan silang QS 4:151 di pembahasan lain ("Itulah orang-orang yang sebenar-benarnya kafir") — **bukan penanda segmen Ali 'Imran** (D-4433). **Penanda halaman 901 = 0 di SELURUH berkas** (D-3902/D-3903 tetap TERBUKA). **Penanda halaman 961 TIDAK terbaca** — hanya derau "961 KA ae ol..." di dalam segmen 155 (D-4435). Halaman pada rentang ini 951–962 (penanda 951 ada di dalam segmen 150; penanda 952 di norm 670332 di dalam segmen 151; penanda 962 di norm 695281 di dalam segmen 155). Inferensi halaman per ayat di atas adalah DRAF (dari posisi penanda halaman dalam teks): segmen 151 dimulai di halaman 951 dan mencapai 952; segmen 152 dimulai di 952 dan mencapai 955; segmen 153 dimulai di 955 dan mencapai 957; segmen 154 dimulai di 957 dan mencapai 959; segmen 155 dimulai di 959 dan mencapai 962.

**Caveat segmen 153 (D-4436):** angka proper 2.412 kar untuk 3:153 **sudah mengurangkan blok kutip tengah + derau OCR sepanjang 1.836 kar** (norm 2432–4268) berisi terjemahan ayat 154 dan 155 yang dicetak bersama (dengan derau OCR berat, termasuk penanda halaman "957" di dalamnya) — bukan komentar atas 153. Tanpa pengurangan itu proper formula 153 adalah 4.248 kar. Ekor kutipan 132 kar (kutipan 3:154) adalah ujung segmen sesudah blok kutip tengah itu.

**Caveat segmen 155 (D-4437):** angka proper 3.529 kar untuk 3:155 **sudah mengurangkan blok kutip tengah + derau OCR sepanjang 2.080 kar** (norm 3549–5629) berisi terjemahan ayat 156–159 dan 160 yang dicetak bersama (dengan derau OCR berat, termasuk penanda halaman "962" di dalamnya, heading "Jangan Menyesali Ajal", dan kutipan 3:156 "Kalau mereka tinggal bersama kita, tentu mereka tidak akan mati dan tidak terbunuh") — bukan komentar atas 155. Tanpa pengurangan itu proper formula 155 adalah 5.609 kar. Ekor kutipan 82 kar (kutipan 3:156 yang sama) adalah ujung segmen sesudah blok kutip tengah itu.

**Catatan derau kecil (tidak dikurangkan):** "AN YES Pd" di dalam segmen 152; subjudul berderau "ZAE ERA 3 In PN SA IA ISA PAN: PN Petaka" di dalam segmen 154.

#### §5.1.2 — Muqaddimah Juz 4

Muqaddimah Juz 4 (10.644 kar) sudah tercatat di dossier 3:91–95 — **dirujuk ulang di sini, jangan hitung ganda**.

#### §5.1.3 — Ringkasan isi (kata-kata sendiri)

**3:151 (2.145 kar proper).** Artinya, meskipun mereka telah berhasil dapat menewaskan 70 orang yang beriman, antaranya pahlawan gagah-berani Hamzah, Allah akan memasukkan rasa takut ke dalam hati orang-orang kafir itu. Mereka menyekutukan Allah dengan sesuatu yang tidak diturunkan keterangan untuknya — berhala Uzza yang mereka banggakan itu tidak dapat menolong mereka. Untuk apa saya ini berjuang? Untuk siapa kita ini mati? — pertanyaan itu dijawab ayat ini: perjuangan yang tidak berdasar kepada Allah hanya akan berakhir dengan ketakutan, dan tempat kembali mereka ialah neraka, seburuk-buruk tempat kembali orang yang zalim itu. Ekor segmen mengutip 3:152 (125 kar).

**3:152 (8.423 kar proper — segmen terpanjang rentang ini).** Yaitu pada permulaan pertempuran, baik ketika seorang sama seorang ataupun setelah bertempur bersosoh, Allah telah memenuhi janji-Nya: kaum Muslimin membunuh pemegang panji musuh dan sejumlah besar dari mereka dengan izin-Nya. Dikisahkan duel Thalhah bin Usman yang menantang ("Demi Allah! Tantanganmu aku sambut! Aku belum akan berhenti sebelum pedangku mengantarkan engkau ke neraka, atau pedangmu mengantar aku ke syurga!") dan Ali yang menyambutnya — "Tidak ada pemuda sejati selain Ali. Tidak ada pedang yang tajam selain Zulfiqar." — serta kisah Ali yang tidak meneruskan membunuh seorang Yahudi di Khaybar karena orang itu meludahi mukanya ("Tadi saya hendak membunuhmu, sebab engkau ludahi mukaku, aku sangat marah kepadamu. Tetapi aku sadar kalau aku bunuh engkau lantaran marah muka diludahi, maka..."), dan kisah Amr bin Ash di Shiffin yang menyelamatkan diri dengan membuka auratnya ("Dengan karena Allah, wahai Ali, anak pamanku. Kemaludnku terbuka!" — "Celanaku tanggal!"). Kemudian datanglah kelemahan: regu pemanah meninggalkan bukit karena mengejar harta rampasan, padahal komandan mereka Abdullah bin Jubair telah memerintahkan bertahan; terjadilah perselisihan dan durhaka sesudah diperlihatkan kemenangan yang mereka sukai. Di antara mereka ada yang menghendaki dunia dan ada yang menghendaki akhirat; kemudian Allah memalingkan mereka dari musuh sebagai percobaan, tetapi sesungguhnya telah dimaafkan mereka, karena Allah mempunyai kurnia atas orang-orang yang beriman. Hamka menutup dengan paralel perjuangan kemerdekaan Indonesia — sebagaimana kaum Muslimin di Uhud, pejuang kemerdekaan pun diuji dengan godaan dunia di tengah perjuangan. Ekor segmen mengutip 3:153 (74 kar).

**3:153 (2.412 kar proper).** Ayat ini peringatan pula kepada yang lain lagi, yaitu yang lari melihat kaum musyrikin telah maju kembali, melarikan diri dan tidak menoleh kepada seorang pun, padahal Rasul telah menghimbau mereka dari belakang: "Mari ke mari, wahai hamba Allah! Mari ke mari, sungguh aku adalah Rasulullah. Siapa yang kembali syurgalah untuk dia." Lalu Allah timpakan kepada mereka satu kesusahan hati dengan sebab satu kesusahan hati — kesusahan yang pertama karena mendengar Nabi telah tewas, kesusahan yang kedua karena takut akan dibunuh musuh — agar mereka tidak berdukacita atas keuntungan yang telah luput dari mereka dan tidak pula atas bahaya yang menimpa mereka; Allah amat mengetahui apa jua pun yang mereka kerjakan. Hamka menambahkan: lain kali harus lebih baik ("Next time better!") — kekalahan ini menjadi pelajaran agar tidak terulang. Ekor segmen mengutip 3:154 (132 kar).

**3:154 (6.371 kar proper).** Maksudnya: setelah puncak ketegangan itu terlepas, kaum Muslimin telah dapat mengumpulkan kekuatan kembali, berkat rasa aman yang diturunkan Allah berupa kantuk yang meliputi segolongan dari mereka. Dikisahkan malam sebelum Badar beberapa orang kaum Muslimin mengantuk dan tertidur, apalagi pada malam itu turun hujan — mereka terkantuk sebab hati tenteram dan gembira, karena besok akan berhadapan dengan musuh dalam keyakinan akan menang. Sekarang dalam peperangan Uhud ini, setelah pertempuran yang menewaskan 70 orang antara mereka termasuk Hamzah, segolongan yang kuat imannya pun terkantuk; sedangkan segolongan lagi telah mementingkan diri sendiri — mereka menyangka-nyangka hal yang tidak benar atas Allah, yaitu persangkaan jahiliyah: "Apakah ada kekuasaan kita agak sedikitpun dalam hal ini?" Dijawab: "Katakanlah! Sesungguhnya hal ini semuanya adalah kepunyaan Allah." Mereka menyembunyikan dalam diri mereka hal yang tidak mereka nyatakan kepada Nabi: "Kalau ada fikiran kita dalam hal ini, tentu tidak terbunuh kita di sini." Dijawab pula: "Katakanlah, walaupun kamu sedang berada dalam rumah kamu, niscaya akan keluarlah orang-orang yang telah tertulis atasnya kematian itu, menuju tempat mereka terbaring (terbunuh)." Allah berbuat demikian untuk menguji apa yang ada dalam dada masing-masing dan membersihkannya; Allah mengetahui apa yang ada dalam dada-dada itu. Dikisahkan pula Hanzalah bin Abu Amir yang baru menikah — dengan tidak mandi junub terlebih dahulu dia masuk ke dalam barisan dan gugur, lalu pedang pun jatuh dari tangan orang-orang yang mengantuk, kemudian mereka bangkit kembali. Ekor segmen mengutip 3:155 (94 kar).

**3:155 (3.529 kar proper).** Di ayat ini disebutkan, bahwa pertempuran di bukit Uhud itu disebut di dalam Surat al-Anfal (Surat 8) ayat 41 sebagai pertempuran dua angkatan — sebagaimana Badar — yaitu pertemuan dua pasukan, pasukan mukmin dan pasukan kafir. Sesungguhnya orang-orang yang berpaling, tegasnya meninggalkan tugasnya dan lari pada waktu itu, tidak lain mereka telah digelincirkan oleh syaitan, sebab sebagian dari yang mereka usahakan sendiri: mereka memperturutkan hawa nafsu yang loba akan harta rampasan. Tetapi sesungguhnya Allah telah memaafkan mereka; sesungguhnya Allah Maha Pengampun, lagi sangat sabar. Kemudian diceritakan pengejaran ke Hamra'ul Asad — sehari sesudah Uhud, pada 15–16 Syawal, Rasulullah mengerahkan pasukan mengejar Quraisy sampai ke Hamra'ul Asad dan menyalakan api unggun besar selama tiga malam, sehingga Quraisy yang semula bergirang hati karena kemenangan Uhud itu pulang dengan kegirangan yang hampa, sebab mereka sadar kaum Muslimin belum patah semangat. Ekor segmen mengutip 3:156 (82 kar).

### §5.2 — Quraish Shihab (Tafsir Al-Mishbah), 5/5 HADIR (kelima blok terpisah — SEIMBANG penuh)

#### §5.2.1 — Batas blok

| Blok | Offset raw (mishbah2.txt) | Norm | Baris | Folio (kalibrasi, DRAF) | Derau kepala | Header halaman | Komentar proper |
|---|---|---|---|---|---|---|---|
| AYAT 151 (sendiri) | 533106–538041 | 4.819 kar | 11773 | ~214,10 | 150 kar | 84 kar (42 + 42) | ≈ 4.585 kar |
| AYAT 152 (sendiri) | 538041–541847 | 3.703 kar | 11882 | ~216,12 | 132 kar | 83 kar (41 + 42) | ≈ 3.488 kar |
| AYAT 153 (sendiri) | 541847–545745 | 3.818 kar | 11976 | ~217,87 | 165 kar | 42 kar | ≈ 3.611 kar |
| AYAT 154 (sendiri) | 545745–553569 | 7.653 kar | 12053 | ~219,30 | 228 kar | 126 kar (42 × 3) | ≈ 7.299 kar |
| AYAT 155 (sendiri) | 553569–557044 | 3.400 kar | 12217 | ~222,34 | 78 kar | 42 kar | ≈ 3.280 kar |
| **Total** | | **23.393 kar** | | | **753 kar** | **377 kar** | **≈ 22.263 kar** |

**KELOMPOK VIII (dibuka 139) BERLANJUT** melalui seluruh rentang ini — tidak ada kelompok baru yang dibuka di 151–155. **3:151, 3:152, 3:153, 3:154, 3:155 masing-masing punya blok sendiri** (penanda AYAT 151 = 1 di raw 533106, AYAT 152 = 1 di raw 538041, AYAT 153 = 1 di raw 541847, AYAT 154 = 1 di raw 545745, AYAT 155 = 1 di raw 553569, AYAT 156 = 1 di raw 557044) — **SEIMBANG penuh** (berbeda dengan 149–150 blok gabung pada rentang lalu — D-4443). Header "Kelompok VIII ayat 152" tercetak di tengah blok AYAT 151; header "Kelompok VIII ayat 153" tercetak di tengah blok AYAT 152; header "Kelompok VIII ayat 154" tercetak di tengah blok AYAT 153; header "Surah Al ‘Imran (3) Kelompok VIII ayat 154" tercetak di kepala blok AYAT 154 (di DALAM derau kepala, sehingga tidak dihitung ganda) dan dua header lagi tercetak di tengah blok AYAT 154; header "Kelompok VIII ayat 155" tercetak di ekor blok AYAT 154; header "Surah Al ‘Imran (3) Kelompok VIII ayat 156" tercetak di tengah blok AYAT 155. Folio kalibrasi (~214,10 / ~216,12 / ~217,87 / ~219,30 / ~222,34) adalah inferensi dari kalibrasi lama (lihat dossier 3:116–120) — DRAF.

**Caveat kepala blok (D-4438–D-4442):** kelima blok dibuka derau kepala OCR berat (151: 150 kar; 152: 132 kar; 153: 165 kar; 154: 228 kar; 155: 78 kar) sebelum kutipan ayat yang bermakna; derau itu sudah dikurangkan dari proper di atas.

#### §5.2.2 — Ringkasan isi (kata-kata sendiri)

**3:151 (4.585 kar proper — blok sendiri).** Ayat ini menjelaskan salah satu bentuk pertolongan Allah: Allah akan memasukkan rasa takut ke dalam hati orang-orang kafir, sehingga mereka tidak sanggup berperang melawan kaum mukmin — ketakutan itu sendiri adalah perlindungan Allah bagi kaum mukmin. Sebabnya: mereka mempersekutukan Allah dengan tuhan-tuhan yang tidak dapat mendatangkan keuntungan dan kerugian, tanpa suatu bukti pun yang pernah diturunkan Allah — syirik membutuhkan bukti, baik bukti akal maupun bukti wahyu, dan keduanya tidak ada. Tentang cakupan janji ini ada dua pandangan: pertama, janji itu berlaku sejak Badar sampai akhir zaman, dengan syarat kaum mukmin tetap beriman dan taat — selama syarat itu dipenuhi, rasa takut akan tetap ditanamkan Allah ke dalam hati musuh; kedua, janji itu khusus mengenai peristiwa Uhud. Syirik itu sendiri melahirkan ketakutan: orang musyrik takut kepada banyak tuhan, sebagaimana firman-Nya dalam QS. az-Zumar (39):29 — orang yang menyembah banyak tuhan hidup dalam ketakutan dan ketidakseimbangan, sedang orang yang menyembah satu Tuhan hidup tenteram. Tempat kembali mereka ialah neraka; dan itulah seburuk-buruk tempat tinggal orang-orang yang zalim. Di ujung uraian dibedakan *maʾwā* dan *mathwā*: *maʾwā* berarti tempat kembali — boleh jadi hanya bersifat sementara — sedang *mathwā* berarti tempat kembali dan tinggal untuk waktu yang lama.

**3:152 (3.488 kar proper — blok sendiri).** Dan sungguh Allah telah memenuhi janji-Nya kepada kamu — janji itu terbukti pada awal Perang Uhud, ketika kamu membunuh pemegang panji mereka dan tujuh orang lainnya dengan izin-Nya — sampai pada saat kamu lemah dan berselisih dalam urusan itu dan mendurhakai perintah Rasul setelah Allah memperlihatkan kepadamu apa yang kamu sukai, yaitu kemenangan dan harta rampasan perang. Perselisihan itu mengenai perintah Rasul agar regu pemanah tetap bertahan pada tempat yang telah ditetapkan walau dalam situasi bagaimanapun: sebagian berpendapat kemenangan sudah diraih sehingga boleh meninggalkan pos, sebagian memilih bertahan. Di antara kamu ada orang yang menghendaki dunia berupa harta rampasan perang dan di antara kamu ada pula orang yang menghendaki akhirat dengan menaati perintah Rasulullah, seperti komandan pasukan pemanah, yaitu Abdullah bin Jubair, sehingga mereka bertahan dan melanjutkan perjuangan walau sebagian rekan mereka gugur. Kemudian Allah memalingkan kamu dari mereka dengan menggagalkan kemenangan yang sudah hampir diraih untuk mengujimu, siapa yang kuat imannya dan siapa yang lemah. Tetapi ketahuilah Dia benar-benar telah memaafkan kesalahan kamu dalam Perang Uhud — redaksi *wa-laqad ʿafā* memakai bentuk lampau yang menekankan bahwa ampunan itu sudah pasti terjadi. Dan Allah mempunyai karunia yang banyak yang diberikan kepada orang-orang mukmin yang beriman dengan sebenar-benarnya — Dia membimbing mereka kepada iman, memaafkan kesalahan mereka, dan memberi ganjaran atas musibah yang menimpa mereka.

**3:153 (3.611 kar proper — blok sendiri).** Ingatlah ketika sebagian kamu lari meninggalkan pertempuran dan tidak menoleh kepada siapa pun akibat rasa takut yang berlebihan, sedang Rasul yang berada di antara kawan-kawanmu yang lain bertahan di medan perang memanggil kamu dari belakang. Karena itu Allah menimpakan kepadamu kesedihan demi kesedihan — *fa-athābakum ghamman bi-ghammin*: kata "balasan" (*athāba*) yang biasanya dipakai untuk ganjaran dipakai di sini untuk musibah, sebagai tanda kelembutan Allah — yaitu kabar wafatnya Rasulullah, luka kamu, gugurnya sahabat-sahabat kamu, dan kegagalan meraih kemenangan; kesedihan yang satu mengikuti kesedihan yang lain. Tentang huruf *baʾ* dalam *bi-ghammin* ada beberapa tafsiran: baʾ penyertaan (kesedihan menyertai kesedihan), baʾ akibat (kesedihan sebagai akibat kesedihan sebelumnya), atau baʾ kelipatan (kesedihan berlipat ganda). Maksudnya agar kamu tidak bersedih hati lagi terhadap apa yang luput dari kamu, yaitu kemenangan dan harta rampasan perang, dan terhadap apa yang menimpamu, yakni luka dan gugurnya sahabat-sahabat kamu — kesedihan yang datang kemudian membuat kesedihan besar yang datang lebih dahulu terasa lebih ringan, bahkan terlupakan. Dan Allah Mahateliti atas apa yang kamu kerjakan — tidak ada sesuatu pun yang luput dari pengetahuan-Nya mengenai kondisi hati dan perbuatan anggota badan kamu.

**3:154 (7.299 kar proper — blok sendiri, terpanjang Mishbah rentang ini).** Kemudian setelah kamu ditimpa kesedihan, Dia menurunkan rasa aman kepadamu berupa kantuk sejenak setelah kesedihan yang meliputi segolongan dari kamu yang kuat imannya — kantuk itu adalah nikmat ketenangan: setelah ketegangan dan ketakutan, hati mereka merasa aman dan damai sehingga mereka mengantuk berat. Diriwayatkan dari Abu Thalhah bahwa pedangnya jatuh berulang kali dari tangannya karena kantuk yang sangat itu. Ibn Ashur menjelaskan bahwa tidur mengurangi duka dan mengembalikan kekuatan yang telah berkurang karena sengitnya pertempuran. Sedangkan segolongan lagi telah dicemaskan oleh diri mereka sendiri — mereka adalah orang-orang munafik yang pikirannya tidak lain hanyalah keselamatan diri mereka sendiri; mereka tetap merasa takut dan gelisah, tidak merasakan kedamaian dan tidak mengantuk. Mereka menyangka yang tidak benar terhadap Allah seperti sangkaan jahiliah — yakni sangkaan bahwa Allah tidak akan menolong utusan-Nya dan tidak akan membantu hamba-hamba-Nya, atau bahwa Nabi itu benar-benar telah terbunuh, atau kalau tidak, maka ia takkan dapat dikalahkan. Mereka berkata, "Apakah ada bagi kita barang sesuatu (hak campur tangan) dalam urusan ini?" Katakanlah, "Sesungguhnya urusan itu seluruhnya di tangan Allah" — Dialah yang menetapkan apa yang Dia kehendaki dan memutuskan apa yang Dia inginkan. Mereka menyembunyikan dalam hati mereka apa yang tidak mereka terangkan kepadamu — mereka berkata, "Sekiranya ada bagi kita barang sesuatu dalam urusan ini, niscaya kita tidak akan dibunuh di sini" — yakni seandainya Nabi mengikuti usul mereka untuk menetap di Madinah. Katakanlah, "Sekiranya kamu berada di rumahmu, niscaya orang-orang yang telah ditakdirkan akan mati terbunuh itu keluar (juga) ke tempat mereka terbunuh" — sebab kehati-hatian tidak dapat menampik datangnya ajal atau menundanya, tidak juga kecerobohan mempercepatnya, karena saat dan tempat kematian bagi setiap orang telah ditentukan Allah. Allah berbuat demikian untuk menguji apa yang ada dalam dadamu, kuat atau lemahlah imanmu, dan untuk membersihkan apa yang ada dalam hatimu. Dua prinsip ditegaskan di sini: mati syahid tidak berarti kebatilan, dan sunnatullah berlaku untuk semua tanpa membedakan siapa pun — Allah sama sekali tidak membedakan siapa pun dalam keniscayaan berlakunya hukum-hukum yang ditetapkan-Nya. Dan Allah Maha Mengetahui isi hati.

**3:155 (3.280 kar proper — blok sendiri).** Ayat ini masih merupakan lanjutan uraian tentang Perang Uhud. Sesungguhnya orang-orang yang berpaling di antara kamu pada hari bertemu dua pasukan itu, yakni pasukan mukmin dan pasukan kafir — hanya saja mereka dirayu sehingga digelincirkan oleh setan, disebabkan sebagian kesalahan yang telah mereka perbuat. Di sini dibedakan sebab batin dan sebab lahir: sebab batinnya ialah rayuan setan yang menggelincirkan mereka; sebab lahirnya ialah pelanggaran mereka terhadap perintah Rasul. Kata *istazallahum* mengandung makna rayuan setan (dosa + *taʾ* = daya tarik/rayuan) atau penguatan (setan bersungguh-sungguh menggelincirkan). Dan sesungguhnya Allah telah memberi maaf kepada mereka — *ʿafw* dibedakan dari *maghfirah*: *ʿafw* berarti Allah tidak menuntut pertanggungjawaban atas dosa itu, walaupun sebenarnya dosa atau aib itu masih ada, sedang *maghfirah* berarti penutupan dan penghapusan dosa. Sesungguhnya Allah Maha Pengampun lagi Maha Penyantun — Dia tidak tergesa-gesa menjatuhkan hukuman kepada orang yang berbuat dosa. Sebagai perbandingan dikutip QS. al-Baqarah (2):243 tentang orang-orang yang keluar dari kampung halaman mereka karena takut mati, lalu Allah mematikan mereka kemudian menghidupkan mereka kembali — bahwa ajal tidak dapat dihindari dengan lari dari medan perang.

#### §5.2.3 — pdftotext bukan saksi pengganti

Hitungan penanda AYAT di `mishbah2_pdftotext.txt` wilayah Ali 'Imran (`pd[:716816]`): **AYAT 151 = 0, AYAT 152 = 1, AYAT 153 = 0, AYAT 154 = 1, AYAT 155 = 1, AYAT 156 = 0**. Isi AYAT 151/152/153/154/155 **ada** di `mishbah2.txt` — pdftotext **BUKAN** saksi pengganti (D-4444). Hit-hit pdftotext sesudah pos. 1450901 dan wilayah `mishbah2.txt` ~1,28M adalah Surah an-Nisa' — abaikan.

### §5.3 — Kemenag tahlili (surahquran vs equran), 5/5

| Ayat | surahquran (kar) | equran (kar) | Arab sq / eq | Selisih |
|---|---|---|---|---|
| 3:151 | 434 | 435 | 0 / 0 | norm-sama |
| 3:152 | 2.293 | 2.298 | 0 / 0 | norm-tidak-sama (hanya 2 spasi + gaya apostrof) |
| 3:153 | 586 | 586 | 0 / 0 | norm-sama |
| 3:154 | 2.365 | 2.362 | 0 / 0 | norm-tidak-sama (hanya gaya tanda kutip) |
| 3:155 | 5.343 | 5.327 | 0 / 0 | norm-tidak-sama (hanya diakritik transliterasi + spasi + gaya kutip + ejaan equran) |
| **Total** | **11.021** | **11.008** | **0 / 0** | **selisih netto 13 kar** |

**Pola equran menghilangkan matn Arab TIDAK MUNCUL rentang ini** (D-4450) — berbeda dengan rentang 3:141–145 (pola Arab MUNCUL di 3:145: eq 0 vs sq 198 kar Arab). Rincian: 3:151 — norm-sama; 3:152 — selisih hanya 2 spasi tambahan di surahquran + 2 apostrof (’ vs ') — eq memakai ' (ASCII) di dua tempat, sq memakai ’ (tipografis); 3:153 — norm-sama; 3:154 — selisih hanya gaya tanda kutip (eq memakai `"` ASCII di 6 tempat, sq memakai “ ” tipografis); 3:155 — selisih diakritik transliterasi (sq "Āli ‘Imrān" / "al-Aḥzāb" vs eq "Ali 'Imran" / "al-Ahzab"), spasi, gaya kutip, dan **equran menulis "melampoi" dan "melampui" (dua kali, berbeda) vs surahquran "melampaui"** (kutipan QS 2:190: "janganlah melampaui batas... mereka yang melampaui batas") — variasi pengetikan equran, bukan perbedaan isi. Kedua sumber memuat **0 kar Arab** di kelima ayat.

#### Ringkasan isi tahlili (kata-kata sendiri)

**3:151 (434 kar).** Bentuk pertolongan Allah yang diberikan kepada orang mukmin, dengan membisikkan ke dalam hati orang kafir rasa takut untuk melanjutkan peperangan, karena mereka mempersekutukan Allah. Tempat mereka neraka dan itulah seburuk-buruk tempat tinggal bagi orang-orang yang zalim. Memang bagaimanapun hebat dan gagah perkasanya seseorang, ia akan merasa lemah dan tidak dapat berbuat sesuatu, apabila ia telah dihinggapi oleh perasaan takut.

**3:152 (2.293 kar).** Allah telah memenuhi segala apa yang telah dijanjikan kepada hamba-Nya yang beriman, di mana mereka telah sampai kepada suatu tahap kemenangan dengan menghancurkan kekuatan musuh yang jauh lebih banyak jumlah dan persiapannya. Tetapi karena mereka kurang sabar, kurang patuh dan kurang disiplin terhadap komando Muhammad yang memerintahkan agar setiap regu, terutama regu pemanah jangan meninggalkan tempatnya masing-masing sebelum ada perintah, tetapi banyak di antara mereka yang melanggarnya, bahkan mereka berselisih karena menghendaki harta dunia, yakni mengejar harta rampasan perang, maka terjadilah apa yang terjadi: musuh kembali menjadi kuat karena telah merebut tempat-tempat strategis, akhirnya kaum Muslimin menjadi lemah, sehingga mengalami penderitaan disebabkan perbuatan dan tingkah laku mereka sendiri, sebagai ujian dari Allah terhadap keimanan, kesabaran dan kedisiplinan mereka. Pada akhir ayat ini Allah menerangkan apa yang telah terjadi dan mereka telah menyesali kesalahan-kesalahan itu, dan Allah telah mengampuni mereka, karena Allah selalu memberikan karunia-Nya kepada orang-orang mukmin. Para ahli tafsir menguraikan apa yang dimaksud dengan janji Allah yang disebutkan dalam ayat ini sebagai berikut: 1. Janji Allah akan menolong kaum mukminin dalam Perang Uhud dengan mengirimkan bala bantuan sebanyak lima ribu malaikat, kalau mereka sabar dan bertakwa. 2. Janji Allah akan memberi kemenangan yang disampaikan oleh Nabi kepada regu pemanah selama mereka tidak meninggalkan tempatnya — tetapi rupanya banyak yang meninggalkan tempat. 3. Janji Allah akan menolong setiap orang mukmin yang bersabar dan bertakwa yang banyak disebutkan dalam beberapa ayat dan surah dalam Al-Qur'an. Kalau kita perhatikan tiga pendapat tersebut, tidaklah bertentangan satu dengan yang lain, hanya tinjauannya dari segi yang berlainan: pendapat pertama meninjau dari segi historisnya dan hubungan ayat 152 ini dengan ayat 125; pendapat kedua meninjau dari segi kenyataan historis tentang pelanggaran mereka terhadap taktik perang yang telah diperintahkan oleh Rasulullah; pendapat ketiga meninjau secara umum, karena di dalam Al-Qur'an banyak ayat yang menjanjikan bantuan dan pertolongan kepada orang yang beriman, sabar dan bertakwa.

**3:153 (586 kar).** Kejadian-kejadian yang penting di barisan kaum Muslimin dalam Perang Uhud, yaitu: sebab-sebab kegagalan mereka, ketika sebagian besar dari mereka lari, sedang Rasul memanggil mereka dari belakang agar jangan berbuat demikian dan kembali ke pasukan masing-masing, tetapi mereka tidak mengindahkannya. Oleh karena itu, mereka ditimpa penderitaan yang cukup berat. Kalau mereka sadari apa yang telah mereka perbuat pada waktu itu, tentulah mereka tidak akan bersedih hati atau heran, mengapa mereka menjadi gagal dalam Perang Uhud. Allah Maha Mengetahui semua apa yang akan mereka perbuat.

**3:154 (2.365 kar).** Lanjutan peristiwa setelah mereka mengalami kesulitan dan penderitaan, maka Allah memberikan kepada segolongan mereka yang kuat iman dan kesabarannya perasaan kantuk untuk menenangkan mereka dari rasa ketakutan, lelah dan kegelisahan. Dengan demikian mereka dapat mengumpulkan kembali kekuatan mereka yang telah berkurang karena sengitnya pertempuran dan kehilangan semangat. Sedang segolongan lainnya tidak menerima nikmat kantuk ini, yaitu golongan yang lemah imannya — bahkan mereka tetap merasa takut dan gelisah. Ayat ini mengutarakan bahwa pengikut-pengikut Nabi setelah selesai peperangan terbagi atas dua golongan. Pertama: golongan yang menyadari bahwa terpukulnya mereka dalam Perang Uhud disebabkan kekeliruan mereka berupa kurangnya disiplin terhadap komando Rasulullah selaku komandan pertempuran. Mereka tetap yakin dan percaya pada pertolongan Allah berupa kemenangan bagi orang-orang yang beriman — karena meskipun pada kali ini mereka mengalami malapetaka, namun Allah tetap akan membela orang-orang yang beriman. Golongan inilah yang memperoleh nikmat kantuk itu. Kedua: golongan yang lemah imannya karena diliputi rasa kekhawatiran; mereka belum begitu yakin kepada komando Rasulullah karena kemunafikan yang telah bersarang di hati mereka. Golongan kedua inilah yang menyangka yang bukan-bukan terhadap Allah dan Muhammad seperti sangkaan orang-orang jahiliah — antara lain mereka menyangka kalau Muhammad benar-benar seorang Nabi dan Rasul, tentu ia dan sahabatnya tidak akan kalah dalam Perang Uhud. Mereka berkata untuk melepaskan tanggung jawab, "Apakah kita ada hak campur tangan dalam urusan ini?" Katakanlah hai Muhammad, "Semua urusan ini adalah di tangan Allah." Mereka banyak menyembunyikan hal-hal yang tidak mereka lahirkan kepadamu; mereka berkata, "Sekiranya ada hak campur tangan pada kita, niscaya kita tidak akan dikalahkan di sini." Tetapi katakanlah kepada mereka: andaikata mereka berada di dalam rumah masing-masing dengan tidak ikut berperang, tetapi kalau sudah ditakdirkan akan mati di luar rumah, maka mereka pasti akan mati juga di tempat yang sudah ditentukan. Semua kejadian ini adalah untuk menguji apa yang tersimpan di dalam dada kaum Muslimin dan untuk membersihkan hati mereka dari keraguan yang dibisikkan oleh setan, sehingga bertambah kuatlah keimanan dalam hati mereka. Allah Maha Mengetahui isi hati mereka.

**3:155 (5.343 kar — terpanjang tahlili rentang ini).** Sewaktu pertempuran yang menentukan dalam Perang Uhud ada sebagian dari Muslimin meninggalkan tempat pertahanan yang tidak boleh ditinggalkan terutama oleh barisan pemanah, tetapi mereka tinggalkan juga. Mereka merasa musuh sudah kalah sehingga mereka meninggalkan posisi dengan maksud untuk mendapatkan harta rampasan; akhirnya musuh menempati posisi mereka dan mereka kocar-kacir dan menderita karena serangan musuh yang bertubi-tubi. Meskipun demikian akhirnya mereka sadar dan menyesali kesalahan mereka, maka Allah mengampuni mereka. Sesungguhnya Allah Maha Pengampun lagi Maha Penyantun dengan membebaskan mereka dari hukuman di akhirat. Peperangan yang terjadi dalam sejarah Islam di masa Nabi, tak ada satu pun yang dimulai oleh Muslimin: sikap Nabi dan para sahabat dalam hal ini hanya defensif, mempertahankan diri, bukan ofensif, sesuai dengan prinsip-prinsip dalam Al-Qur'an, "Perangilah di jalan Allah orang-orang yang memerangi kamu, tetapi janganlah melampaui batas. Sungguh Allah tidak menyukai mereka yang melampaui batas" (al-Baqarah/2:190). Tetapi bila pihak musuh mengajak damai, sambutlah segera (al-Anfāl/8:61). Kita harus selalu siap menerima perdamaian jika kecenderungan ke arah perdamaian di pihak lain juga demikian. Tugas kita harus menjadi pelopor perdamaian, bukan pelopor peperangan. Tak ada faedahnya berperang hanya untuk berperang. Begitulah yang terjadi dalam Perang Badar (Āli ‘Imrān/3:13, 123) pada bulan Ramadan tahun kedua setelah hijrah. Kemudian dalam Perang Ahzab (Perang Parit, al-Aḥzāb/33:9) sekitar tahun ke-5 setelah hijrah, musyrikin Mekah dengan kekuatan 10.000 orang, dengan bantuan Yahudi yang berkhianat setelah mengadakan perjanjian dengan Rasulullah — tetapi mereka kemudian lari dan kembali ke Mekah membawa kegagalan besar. Lalu yang terakhir Perang Hunain tak lama setelah Pembebasan Mekah pada tahun ke-8. Begitu juga dalam Perang Uhud (Āli ‘Imrān/3:121) yang terjadi setahun setelah Perang Badar, pihak musuh yang datang jauh-jauh dari Mekah mau menyerang Medinah: kedatangan mereka dengan kekuatan 3.000 orang datang ke Medinah hendak membalas kekalahan mereka dalam Perang Badar. Dalam perang inilah Muslimin dan Rasulullah mendapat cobaan berat. Nabi bermusyawarah dengan para sahabatnya, seperti yang sudah menjadi cara hidup Nabi yang selalu bermusyawarah: sebagian mereka ingin bertahan di dalam kota, dengan alasan musuh tidak mengenal seluk-beluk kota — bila musuh sudah memasuki kota, akan kita kepung dan kita serang, rakyat juga akan menyerang dengan batu dari atap-atap rumah; yang lain menghendaki menyongsong musuh di luar kota, sebab jika musuh sampai menginjakkan kaki ke kota Medinah, penduduk akan menjadi korban, dan mereka akan menganggap sudah mendapat kemenangan dan akan membuat mereka bertambah berani. Atas dasar keputusan dengan pertimbangan itu, kaum Muslimin berangkat ke luar kota di bawah pimpinan Rasulullah. Dalam menghadapi ancaman tersebut, Rasulullah dengan pandangannya yang jauh, berani dan penuh tanggung jawab, segera memutuskan akan mengambil tempat di kaki Gunung Uhud, yang mengintari sebagian besar kota Medinah, sekitar tiga mil ke utara. Pada 7 Syawal tahun ketiga Hijri (Januari 625) waktu subuh, ia sudah mengadakan persiapan untuk menghadapi perang itu. Medinah terkenal dengan musim dinginnya yang luar biasa, tetapi prajurit Muslimin (700 sampai 1.000 orang) subuh itu sudah siap. Di sebelah selatan mereka terdapat lembah yang curam dengan aliran air yang deras, sedang lorong-lorong bukit di belakang mereka ditempati oleh 50 orang pasukan pemanah untuk mencegah serangan musuh dari belakang. Pihak musuh sudah bersiap-siap hendak menyerang tembok Medinah, sedang pasukan Muslimin berada di belakang mereka. Pada mulanya pertempuran itu menguntungkan kaum Muslimin: pihak musuh sudah porak-poranda, tetapi barisan pemanah Muslimin, yang tidak menaati perintah Nabi meninggalkan posnya — mereka ikut mengejar dan memperebutkan rampasan perang. Perintah itu ialah: janganlah mengejar rampasan perang, dan jagalah disiplin kuat-kuat. Tidak sedikit musuh yang mati terbunuh, dan mereka sudah mulai mundur. Pada saat itu sebagian pasukan Muslimin, melanggar perintah, terus mengejar mereka karena tertarik oleh kemungkinan mendapatkan harta rampasan perang. Pihak musuh mengambil peluang yang telah ditinggalkan oleh pasukan pemanah, dan ketika itulah terjadi pertempuran satu lawan satu yang amat sengit, yang menurut laporan banyak menguntungkan pihak musuh. Sahabat-sahabat dari kaum Ansar banyak yang terbunuh — tetapi mereka tidak kenal mundur. Dalam pertempuran ini Hamzah, paman Rasulullah dari pihak bapak, terbunuh sebagai syahid. Rasulullah sendiri juga mendapat luka-luka di bagian kepala dan muka, sebuah giginya tanggal. Kalau tidak karena keteguhan hati, keberanian dan ketenangannya, niscaya pihak Muslimin akan menderita kekalahan besar. Meskipun Rasulullah dalam keadaan luka, begitu juga kaum Muslimin yang lain mengalami luka-luka, keesokan harinya mereka kembali ke medan pertempuran. Abu Sufyan dan pasukan Mekah-nya dengan hati-hati sekali segera menarik diri. Medinah dapat diselamatkan. Kaum Muslimin dapat belajar dari peristiwa ini: keimanan, kesetiaan dan ketabahan. (Diringkaskan dari Tafsir Al-Qur'an A. Yusuf Ali.)

### §5.4 — Kemenag ringkas (qurano) vs Wajiz (surahquran), 5/5

| Ayat | qurano (kar) | Wajiz (kar) | Verbatim? | Selisih |
|---|---|---|---|---|
| 3:151 | 499 | 499 | YA | identik (norm-sama) |
| 3:152 | 1.504 | 1.501 | YA | 3 kar: 3 spasi sebelum koma di qurano |
| 3:153 | 782 | 780 | YA | 2 kar: spasi sebelum koma + spasi akhir di qurano |
| 3:154 | 1.839 | 1.838 | YA | 1 kar netto: spasi + gaya tanda kutip di qurano |
| 3:155 | 527 | 523 | YA | 4 kar: 2× spasi sebelum koma di qurano |
| **Total** | **5.151** | **5.141** | **5/5** | hanya artefak |

**F-334: TEMUAN — 4 jendela 8-gram bersama** (D-4454–D-4456; **DIADJUDIKASI koordinator 2026-12-01: 3:154 pengecualian kutipan terjemahan; 3:152 dan 3:155 glos bersama — BUKAN sinyal peminjaman; status F-334 TIDAK BERUBAH**, lihat §9.1 butir 3). Rincian (Wajiz vs blok Mishbah masing-masing ayat):

- **3:152 — 1 8-gram** (Wajiz 1.501 kar vs blok Mishbah AYAT 152 3.703 kar): "harta rampasan perang dan di antara kamu ada" — Wajiz posisi kata ~74, Mishbah posisi kata ~317. Rangkaian ini **BUKAN frasa terjemahan Kemenag atas 3:152** ("harta rampasan perang" adalah glos komentar bersama — R33 3:152 tidak memakai frasa itu; R33 memakai "apa yang kamu sukai" dan "menghendaki dunia") — melainkan glos penjelasan yang sama dipakai kedua tafsir untuk menguraikan "yang menghendaki dunia". Dicatat dengan nomor D sendiri (D-4454); adjudikasi diserahkan ke koordinator.
- **3:154 — 2 8-gram** (Wajiz 1.838 kar vs blok Mishbah AYAT 154 7.653 kar) = **satu run 9 kata**: "mereka menyangka yang tidak benar terhadap Allah seperti sangkaan" — Wajiz posisi kata 64–72, Mishbah posisi kata 85–93. Rangkaian ini adalah **frasa terjemahan Kemenag atas 3:154 itu sendiri** (bandingkan R33 3:154: "mereka menyangka yang tidak benar terhadap Allah seperti sangkaan jahiliah"), yang dikutip kedua tafsir sebagai render ayat — bukan uraian komentar yang disalin kata-per-kata. Sesudah kata "sangkaan" keduanya berpisah (Wajiz: "sangkaan jahiliah, bahwa kalau Nabi Muhammad itu benar-benar nabi dan rasul Allah, tentu dia tidak akan kalah dalam peperangan"; Mishbah: "sangkaan Jahiliah. Mereka berkata: "Apakah ada bagi kita barang sesuatu..."). Pengecualian kutipan terjemahan DIADJUDIKASI koordinator 2026-12-01 (D-4455).
- **3:155 — 1 8-gram** (Wajiz 523 kar vs blok Mishbah AYAT 155 3.400 kar): "dua pasukan itu, yakni pasukan mukmin dan pasukan" — Wajiz posisi kata ~22, Mishbah posisi kata ~34. Rangkaian ini **BUKAN frasa terjemahan Kemenag atas 3:155** ("yakni pasukan mukmin dan pasukan" adalah glos penjelasan bersama — R33 3:155 memakai "antara dua pasukan itu" tanpa "yakni pasukan mukmin") — melainkan glos penjelasan yang sama dipakai kedua tafsir untuk menguraikan "dua pasukan". Dicatat dengan nomor D sendiri (D-4456); adjudikasi diserahkan ke koordinator.
- **3:151 — 0 8-gram bersama. 3:153 — 0 8-gram bersama.**

**Ringkas = Wajiz verbatim 5/5** (hanya artefak spasi/kutip — D-4457). Hitungan mentah 4 jendela pada 3:152/3:154/3:155 tetap tercatat di atas sebagai catatan metode; **F-334 sebagai temuan lab ("ringkas = Wajiz verbatim") tetap berdiri**, dengan catatan adjudikasi ini sebagai **pengecualian kutipan terjemahan** (3:154) dan **glos bersama** (3:152, 3:155) (D-4454–D-4456, D-4469) — sejalan dengan preseden adjudikasi 3:41–45 (render ayat bukan peminjaman), D-3781 (3:108, parafrase konvergen), D-4214 (3:140, kutipan terjemahan Kemenag), dan D-4290 (3:141/3:144/3:145, kutipan terjemahan Kemenag).

### §5.5 — Jalalayn dan Mokhtasar, 5/5

| Ayat | Jalalayn (kar) | Mokhtasar (kar) |
|---|---|---|
| 3:151 | 508 | 483 |
| 3:152 | 1.570 | 1.512 |
| 3:153 | 808 | 1.159 |
| 3:154 | 2.458 | 2.113 |
| 3:155 | 616 | 563 |
| **Total** | **5.960** | **5.830** |

#### Ringkasan isi (kata-kata sendiri)

**Jalalayn 3:151 (508 kar).** "(Akan Kami masukkan ke dalam hati orang-orang kafir itu rasa takut)" dibaca *ruʿb* atau *ruʿub*. Setelah berangkat dari Uhud itu sebenarnya mereka bermaksud hendak kembali untuk membasmi kaum Muslimin tetapi tiba-tiba merasa ciut dan tidak jadi kembali "(disebabkan mereka mempersekutukan Allah dengan sesuatu yang tidak diberi-Nya wewenang)" sebagai alasan dalam penyembahan terhadap berhala "(tempat tinggal mereka ialah neraka dan itulah seburuk-buruk tempat tinggal orang-orang yang aniaya)" lagi kafir itu.

**Jalalayn 3:152 (1.570 kar).** "(Dan sesungguhnya Allah telah memenuhi janji-Nya)" kepadamu dengan memberikan kemenangan "(ketika kamu membunuh mereka dengan izin-Nya)" atau dengan kehendak-Nya "(hingga saat kamu gagal)" atau takut menghadapi peperangan "(dan berselisih dalam urusan itu)" yakni mengenai perintah Nabi saw. agar tetap bertahan di lereng bukit untuk memanah musuh — di mana sebagian kamu mengatakan, "Mari kita turun, bukankah teman-teman kita sudah beroleh kemenangan?" sedangkan sebagian lagi berkata, "Tidak, kita tidak boleh melanggar perintah Nabi saw." "(dan kamu mendurhakai)" perintahnya, lalu kamu tinggalkan markas demi mengharapkan harta rampasan "(setelah diperlihatkan-Nya kepadamu)" maksudnya oleh Allah "(apa yang kamu sukai)" yakni kemenangan. Mengenai jawab *idzaa* ditunjukkan oleh kalimat yang sebelumnya, artinya kamu terhalang beroleh kemenangan dari-Nya. "(Di antaramu ada yang menghendaki dunia)" lalu ditinggalkannya markas guna merebut harta rampasan "(dan di antaramu ada yang menghendaki akhirat)" maka ia tetap bertahan di tempat sampai ia gugur seperti Abdullah bin Jubair dan sahabat-sahabatnya. "(Kemudian Allah memalingkan kamu)" dihubungkan kepada jawaban *idzaa* yang diperkirakan berbunyi, "Terpukul mundur karena menderita kekalahan" "(dari mereka)" maksudnya orang-orang kafir "(untuk mencoba kamu)" artinya menguji mana-mana yang ikhlas di antaramu dari yang bukan. "(Sesungguhnya Allah telah memaafkan kamu)" atas kesalahan yang telah kamu lakukan "(dan Allah mempunyai karunia terhadap orang-orang yang beriman)" dengan memaafkan dan mengampuni mereka.

**Jalalayn 3:153 (808 kar).** "(Ingatlah ketika kamu melarikan diri)" dalam peperangan itu "(dan tidak menoleh kepada seorang pun, sedang Rasul memanggil kamu dari belakangmu)" seraya bersabda, "Mari ke sini hai hamba-hamba Allah, marilah datang kepadaku!" "(Karena itu Allah menimpakan padamu kesedihan di atas kesedihan)" yang kamu timpakan kepada Rasulullah dengan melanggar perintahnya. Ada pula yang mengatakan '*ba*' itu berarti '*alaa*' hingga maknanya ialah 'berlipat ganda', yaitu kesedihan di balik kesedihan karena luputnya harta rampasan "(supaya kamu tidak)" berkaitan dengan Allah 'memaafkan' atau menimpakan pada kalian "(berduka cita terhadap apa yang luput dari kamu)" yakni harta rampasan "(begitu pula terhadap apa yang telah menimpamu)" berupa pembunuhan dan kekalahan "(Allah Maha Mengetahui apa yang kamu kerjakan.)"

**Jalalayn 3:154 (2.458 kar — terpanjang Jalalayn rentang ini).** "(Kemudian Allah menurunkan kepada kamu setelah kesedihan itu keamanan berupa kantuk)" menjadi badal "(yang meliputi)" ada yang membaca dengan *ya* dan ada pula dengan *ta* "(segolongan dari kamu)" yakni orang-orang beriman; mereka tertidur lelap di balik tameng sehingga pedang-pedang pun tergelincir dan jatuh ke sisi mereka "(sedangkan segolongan lagi telah dicemaskan oleh diri mereka sendiri)" maksudnya mereka merasa cemas memikirkan nasib mereka hingga mereka tak ada kemauan selain menyelamatkan diri tanpa mempedulikan Nabi saw. dan para sahabatnya. Mereka tidak dapat tidur dan mereka adalah orang-orang munafik. "(Mereka menyangka yang tidak benar terhadap Allah)" maksudnya seperti sangkaan "(jahiliah)" yang berkeyakinan bahwa Nabi itu benar-benar telah terbunuh atau kalau tidak, maka ia takkan dapat dikalahkan. "(Kata mereka, 'Apakah')" maksudnya tak ada "(bagi kita terhadap urusan ini)" maksudnya mengenai kemenangan yang telah Kami janjikan itu "(dari)" merupakan tambahan "(sesuatu.)" "(Katakanlah)" kepada mereka "('Sesungguhnya urusan ini seluruhnya')" *manshub* sebagai *taukid*, dapat pula *marfuʿ* sebagai *mubtada* sedangkan *khabar*-nya ialah: "(bagi Allah.)" maksudnya ketentuan berada di tangan-Nya — Ia berbuat apa yang dikehendaki-Nya. "(Mereka menyembunyikan dalam hati mereka apa yang tidak mereka terangkan kepadamu, maka mereka mengatakan)" ini menjadi keterangan bagi 'apa' yang sebelumnya "('Sekiranya bagi kami terhadap urusan ini ada sesuatu tidaklah kami terbunuh di sini')" maksudnya jika kita mempunyai campur tangan dalam urusan ini kita dapat saja tidak keluar sehingga tidak terbunuh tetapi apa daya kita karena kita ini dipaksa keluar. "(Katakanlah)" kepada mereka "('Sekiranya kamu berada di rumahmu')" sedangkan di antaramu ada orang yang telah ditetapkan Allah akan menemui ajalnya "(niscaya orang-orang yang telah ditakdirkan akan terbunuh itu akan keluar juga ke tempat pembunuhan mereka.)" sehingga mereka akan mati terbunuh, dan tidak akan tertolong oleh ikhtiar atau usaha mereka itu karena kada Allah tetap berlaku tanpa sesuatu pun dapat menolaknya. "(Dan)" hal itu dilakukan-Nya "(agar Allah menguji apa yang terdapat dalam dadamu)" dalam hatimu berupa keikhlasan atau kemunafikan "(dan untuk membersihkan isi hatimu. Dan Allah Maha Mengetahui akan sisi hati)" semua itu tak ada yang tersembunyi bagi-Nya tetapi maksud-Nya agar dengan ujian itu tampaklah pula bagi manusia keikhlasan dan kemunafikan di antara kalian.

**Jalalayn 3:155 (616 kar).** "(Sesungguhnya orang-orang yang berpaling di antara kamu)" dari peperangan "(di saat bertemunya dua pasukan)" yaitu pasukan kaum Muslimin dan pasukan orang-orang kafir di Uhud. Yang dituju ialah pasukan Muslimin itu kecuali dua belas orang "(sesungguhnya mereka digelincirkan oleh setan)" dengan waswas atau tipu dayanya "(disebabkan sebagian apa yang mereka perbuat)" berupa dosa yaitu melanggar perintah Nabi saw. "(dan sesungguhnya Allah telah memberi maaf kepada mereka. Sesungguhnya Allah Maha Pengampun)" terhadap orang-orang mukmin "(lagi Maha Penyantun)" sehingga menangguhkan siksa dari orang-orang durhaka.

**Mokhtasar 3:151 (483 kar).** Kami akan memasukkan ketakutan yang luar biasa ke dalam hati orang-orang yang kafir kepada Allah, sehingga mereka tidak sanggup berperang melawan kalian, karena mereka telah menyekutukan Allah dengan tuhan-tuhan yang mereka sembah menurut hawa nafsu mereka sendiri, tanpa didasari hujjah yang diturunkan kepada mereka. Dan tempat tinggal yang akan menjadi tempat kembali mereka di akhirat kelak ialah neraka. Dan seburuk-buruk tempat tinggal bagi orang-orang yang zalim ialah neraka.

**Mokhtasar 3:152 (1.512 kar).** Dan sungguh Allah benar-benar menepati apa yang dijanjikan-Nya kepada kalian, yaitu menolong kalian untuk mengalahkan musuh dalam perang Uhud ketika kalian berperang melawan mereka dengan peperangan yang sengit dengan izin Allah -Ta'ālā-. Sampai ketika kalian lemah dan tidak mau memegang teguh apa yang Rasul perintahkan kepada kalian, dan kalian berselisih paham antara tetap bertahan di posisi kalian masing-masing ataukah meninggalkan posisi itu dan bergerak untuk mengumpulkan ganimah. Dan kalian telah durhaka kepada Rasul yang memerintahkan kalian bertahan di posisi masing-masing dalam kondisi apapun. Hal itu terjadi setelah Allah memperlihatkan kepada kalian kemenangan atas musuh-musuh kalian. Sebagian dari kalian menginginkan harta rampasan perang dunia, yaitu orang-orang yang meninggalkan posisi mereka. Dan sebagian dari kalian menginginkan ganjaran akhirat, yaitu orang-orang yang bertahan di posisinya masing-masing karena mematuhi perintah Rasul. Kemudian Allah memalingkan kalian dari mereka dan membuat mereka mampu mengalahkan kalian untuk menguji kalian. Maka jelaslah siapa yang benar-benar beriman dan bersabar terhadap cobaan dan siapa yang tergelincir kakinya dan lemah jiwanya. Dan Allah telah mengampuni perbuatan kalian yang telah melanggar perintah Rasul-Nya. Dan Allah memiliki anugerah yang sangat besar bagi orang-orang yang beriman, karena Dia telah membimbing mereka kepada iman. Dia juga telah memaafkan kesalahan mereka dan memberi ganjaran atas musibah yang menimpa mereka.

**Mokhtasar 3:153 (1.159 kar).** Ingatlah — wahai orang-orang beriman — ketika kalian melarikan diri dalam perang Uhud, tatkala kalian mengalami kegagalan karena telah melanggar perintah Rasulullah, dan sebagian dari kalian tidak melihat sebagian yang lain, sementara Rasulullah memanggil kalian dari belakang, di antara kalian dan orang-orang musyrik seraya bersabda, "Kemarilah wahai hamba-hamba Allah! Kemarilah wahai hamba-hamba Allah!" Kemudian Allah membalas perbuatan kalian itu dengan kepedihan dan kesulitan karena hilangnya kesempatan untuk mendapatkan kemenangan dan rampasan perang; yang diikuti dengan kepedihan dan kesulitan lainnya karena beredarnya kabar tentang terbunuhnya Nabi. Allah melakukan hal ini supaya kalian tidak bersedih hati karena kehilangan kesempatan untuk mendapatkan kemenangan dan rampasan perang, dan tidak berduka karena terbunuh dan mengalami luka-luka, setelah kalian tahu bahwa Nabi tidak terbunuh. Karena semua musibah dan penderitaan terasa ringan (setelah tahu bahwa Nabi masih hidup). Dan Allah Maha Mengetahui apa yang kalian perbuat. Tidak ada sesuatu pun yang luput dari pengetahuan-Nya perihal kondisi hati dan perbuatan anggota badan kalian.

**Mokhtasar 3:154 (2.113 kar).** Kemudian setelah kepedihan dan kesulitan itu, Allah turunkan kepada kalian ketentraman dan ketenangan hati. Tiba-tiba satu golongan dari kalian — yaitu orang-orang yang percaya akan janji Allah — mengantuk berat karena hati mereka merasa aman dan damai. Namun golongan lainnya tidak merasakan kedamaian dan tidak mengantuk. Mereka ini adalah orang-orang munafik yang pikirannya tidak lain hanyalah keselamatan diri mereka sendiri. Mereka itu senantiasa merasakan kegelisahan dan ketakutan. Mereka berprasangka buruk kepada Allah, bahwa Allah tidak akan menolong utusan-Nya dan tidak akan membantu hamba-hamba-Nya. Sama seperti anggapan orang-orang jahiliah yang tidak menghargai Allah dengan semestinya. Orang-orang munafik yang tidak mengenal Allah dengan baik itu berkata, "Kami tidak mempunyai hak untuk menyatakan pendapat apapun tentang urusan pergi ke medan perang. Sekiranya kami mempunyai hak (untuk menyatakan pendapat tentang masalah itu) niscaya kami tidak akan pergi (ke medan perang)." Katakanlah — wahai Nabi — untuk menjawab ucapan mereka, "Sesungguhnya urusan itu sepenuhnya milik Allah. Dia lah yang menetapkan apa yang Dia kehendaki dan memutuskan apa yang Dia inginkan. Dia lah yang memutuskan kepergian kalian." Orang-orang munafik itu menyembunyikan kebimbangan dan prasangka buruk di dalam hati mereka dan tidak mereka perlihatkan kepada kalian. Di mana mereka mengatakan, "Sekiranya kami mempunyai hak untuk menyatakan pendapat tentang kepergian (ke medan perang) ini, niscaya kami tidak akan terbunuh di tempat ini." Katakanlah — wahai Nabi — untuk menjawab ucapan mereka, "Seandainya kalian berada di rumah kalian yang jauh dari medan perang dan kematian, niscaya siapapun di antara kalian yang telah ditetapkan oleh Allah akan terbunuh akan pergi ke tempat di mana ia akan dibunuh. Dan tidaklah Allah menetapkan kewajiban itu melainkan untuk menguji niat dan tujuan yang ada di dalam dada kalian, dan membedakan antara keimanan dan kemunafikan yang ada di dalamnya. Allah Maha Mengetahui apa yang tersimpan di dada hamba-hamba-Nya. Tidak ada sesuatu pun yang luput dari pengetahuan-Nya."

**Mokhtasar 3:155 (563 kar).** Sesungguhnya orang-orang yang kalah di antara kamu — wahai sahabat-sahabat Muhammad -ṣallallāhu 'alaihi wa sallam- — pada waktu pertemuan antara golongan musyrik dengan kaum muslimin di Uhud, sesungguhnya setan lah yang mendorong mereka untuk tergelincir akibat perbuatan maksiat yang mereka lakukan. Dan sungguh Allah telah memaafkan mereka dan tidak menghukum mereka sebagai wujud kemurahan dan kasih sayang-Nya. Sesungguhnya Allah Maha Pengampun bagi orang yang bertaubat lagi Maha Penyantun, tidak tergesa-gesa menjatuhkan hukuman kepada orang yang berbuat dosa.

**Wajiz — catatan tambahan (D-4453).** Wajiz 3:151: setelah ditegaskan bahwa Allah adalah penolong yang terbaik, di sini dijelaskan salah satu bentuk pertolongan dimaksud — yaitu akan Kami lindungi dan tolong kamu dengan memasukkan rasa takut ke dalam hati orang-orang kafir untuk menyerang kaum Muslimin, hal itu karena mereka mempersekutukan Allah dengan sesuatu yang Allah tidak menurunkan keterangan tentang itu; dan tempat kembali mereka setelah meninggal dunia ialah neraka; dan itulah seburuk-buruk tempat tinggal yang abadi bagi orang-orang zalim. Wajiz 3:152: setelah Rasulullah dan para sahabat kembali dari Perang Uhud, timbul pertanyaan antara mereka mengenai sebab kegagalan dalam Perang Uhud, padahal Allah sudah menjanjikan kemenangan. Dan sungguh, Allah telah memenuhi janji-Nya kepadamu sebagaimana yang terjadi pada saat awal Perang Uhud, yaitu ketika kamu membunuh pemegang panji mereka, orang kafir dan tujuh orang lainnya dengan izin-Nya, sampai pada saat kamu lemah, dan takut karena ada sebagian pasukan yang lari dari medan perang, sehingga mendahulukan meraih harta rampasan perang atas ketaatan kepada Rasulullah Muhammad dan berselisih dalam urusan berebut harta rampasan perang itu dan mengabaikan perintah Rasul agar regu pemanah tetap bertahan pada tempat yang telah ditetapkan, walau dalam situasi bagaimanapun. Peristiwa tersebut terjadi setelah Allah memperlihatkan kepadamu apa yang kamu sukai, yaitu kemenangan dan harta rampasan perang. Di antara kamu ada orang yang menghendaki dunia berupa harta rampasan perang dan di antara kamu ada pula orang yang menghendaki akhirat dengan menaati perintah Rasulullah, seperti komandan pasukan pemanah, yaitu Abdullah bin Jubair. Kemudian Allah memalingkan kamu dari mereka dengan menggagalkan kemenangan yang sudah hampir diraih untuk mengujimu siapa yang kuat imannya dan siapa yang lemah. Tetapi ketahuilah Dia benar-benar telah memaafkan kesalahan kamu dalam Perang Uhud. Dan Allah mempunyai karunia yang banyak yang diberikan kepada orang-orang mukmin yang beriman dengan sebenar-benarnya. Wajiz 3:153: setelah dijelaskan bahwa Allah memaafkan kesalahan mereka dalam Perang Uhud, lalu disebutkan kesalahan yang dimaksud. Ingatlah ketika sebagian kamu lari meninggalkan pertempuran dan tidak menoleh kepada siapa pun akibat rasa takut yang berlebihan, sedang Rasul yang berada di antara kawan-kawanmu yang lain bertahan di medan perang memanggil kamu, karena itu Allah menimpakan kepadamu kesedihan demi kesedihan, yaitu kabar wafatnya Rasulullah, luka kamu, gugurnya sahabat-sahabat kamu, dan kegagalan meraih kemenangan dalam perang, agar kamu tidak bersedih hati lagi terhadap apa yang luput dari kamu, yaitu kemenangan dan harta rampasan perang, dan terhadap apa yang menimpamu, yakni luka kamu dan gugurnya sahabat-sahabat kamu. Dan Allah Mahateliti atas apa yang kamu kerjakan. Wajiz 3:154: usai menjelaskan ampunan Allah atas kesalahan pasukan pemanah yang meninggalkan posisinya pada Perang Uhud, Allah lalu beralih menjelaskan pertolongan-Nya kepada pasukan Muslimin berupa kantuk walau dalam suasana duka. Kemudian setelah kamu ditimpa kesedihan, Dia menurunkan rasa aman kepadamu berupa kantuk yang bisa menghilangkan kepenatan yang meliputi segolongan dari kamu yang kuat imannya, sedangkan segolongan lagi, yang imannya tidak kuat, telah dicemaskan oleh diri mereka sendiri; mereka menyangka yang tidak benar terhadap Allah seperti sangkaan jahiliyah, bahwa kalau Nabi Muhammad itu benar-benar nabi dan rasul Allah, tentu dia tidak akan kalah dalam peperangan. Mereka berkata, "Adakah sesuatu yang dapat kita perbuat, yakni campur tangan kita, dalam urusan ini?" Mereka berkata demikian karena ingin lepas tanggung jawab dari kegagalan dalam Perang Uhud. Katakanlah wahai Nabi Muhammad, "Sesungguhnya segala urusan itu di tangan Allah." Dia yang menetapkan kemenangan atau kekalahan berdasarkan hukum kemasyarakatan yang berlaku. Mereka, orang-orang munafik, menyembunyikan dalam hatinya apa yang tidak mereka terangkan kepadamu. Mereka berkata, "Sekiranya ada sesuatu yang dapat kita perbuat dalam urusan ini, yakni seandainya Nabi mengikuti usul kita untuk menetap di Madinah, niscaya kita tidak akan dikalahkan dan teman-teman kita tidak akan dibunuh di sini." Katakanlah, wahai Nabi Muhammad, "Meskipun kamu ada di rumahmu, niscaya orang-orang yang telah ditetapkan akan mati terbunuh itu keluar, juga ke tempat mereka terbunuh, karena waktu dan tempat kematian sudah ditetapkan Allah." Allah berbuat demikian untuk menguji apa yang ada dalam dadamu, kuat atau lemahlah imanmu, dan untuk membersihkan berbagai macam dosa apa saja yang ada dalam hatimu. Dan Allah Maha Mengetahui isi hati walaupun tanpa melalui ujian. Wajiz 3:155: sesungguhnya orang-orang yang berpaling di antara kamu, tidak ikut berperang atau lari dari medan perang, ketika terjadi pertemuan, yaitu pertempuran, antara dua pasukan itu, yakni pasukan mukmin dan pasukan kafir dalam Perang Uhud, sesungguhnya mereka digelincirkan oleh setan, disebabkan sebagian kesalahan, dosa, yang telah mereka perbuat, pada masa lampau, tetapi Allah benar-benar telah memaafkan mereka. Sungguh, Allah Maha Pengampun atas segala dosa, Maha Penyantun tidak segera menghukum orang yang berbuat maksiat.

### §5.6 — Shihab vs Muntakhab (D-1472)

| Ayat | Shihab (kar) | Muntakhab (kar) | Verbatim? |
|---|---|---|---|
| 3:151 | 445 | 446 | TIDAK (strong) |
| 3:152 | 1.177 | 1.178 | TIDAK (strong) |
| 3:153 | 439 | 440 | TIDAK (strong) |
| 3:154 | 1.326 | 1.327 | TIDAK (strong) |
| 3:155 | 324 | 325 | TIDAK (strong) |
| **Total** | **3.711** | **3.716** | **5/5 strong** |

**D-1472 kini 189/189 strong** (184+5). Selisih verbatim di kelima ayat hanya titik akhir "." di Muntakhab (Shihab tanpa titik akhir) — dikupas strong-normalizer.

### §5.7 — Ujaran malaikat 3:47 (E8) — TETAP TERBUKA

Hitung "malaikat" (case-insensitive) per tafsir per ayat:

| Tafsir | 3:151 | 3:152 | 3:153 | 3:154 | 3:155 | Total |
|---|---|---|---|---|---|---|
| Hamka | 0 | 0 | 0 | 0 | 0 | 0 |
| Mishbah | 0 | 0 | 0 | 0 | 0 | 0 |
| Tahlili | 0 | 1 | 0 | 0 | 0 | 1 |
| Jalalayn | 0 | 0 | 0 | 0 | 0 | 0 |
| Mokhtasar | 0 | 0 | 0 | 0 | 0 | 0 |
| Wajiz | 0 | 0 | 0 | 0 | 0 | 0 |
| Shihab | 0 | 0 | 0 | 0 | 0 | 0 |
| Muntakhab | 0 | 0 | 0 | 0 | 0 | 0 |
| Ringkas | 0 | 0 | 0 | 0 | 0 | 0 |

"Jibril" (case-insensitive) = **0 di semua tafsir rentang ini**. **E8 tetap TERBUKA s.d. 3:155** (D-4461). **Satu hit "malaikat" baru rentang ini — di tahlili 3:152:** "Janji Allah akan menolong kaum mukminin dalam Perang Uhud dengan mengirimkan bala bantuan sebanyak lima ribu malaikat, kalau mereka sabar dan bertakwa." Konteksnya adalah pendapat pertama para ahli tafsir tentang "janji Allah" dalam ayat 152 (janji bala bantuan malaikat, merujuk ayat 125) — **sebutan janji bala bantuan malaikat, BUKAN kelanjutan/penutup ujaran malaikat 3:47**. Tidak ada ujaran malaikat yang ditutup pada rentang ini.

### §5.8 — Asbab al-nuzul (10 pola)

Kesepuluh pola diterapkan pada Hamka, Mishbah, tahlili (equran + surahquran), ringkas/Wajiz, Jalalayn, Mokhtasar, Shihab, Muntakhab: "asbab", "sebab turun", "turun berkenaan dengan", "diturunkanlah ayat ini", "turunnya ayat", "sebab", "diturunkan", "turunlah ayat", "ayat ini turun", "turun ketika". **TIDAK ADA klaim asbab formal baru pada rentang ini** (D-4458).

**Hit-hit yang diadjudikasi — semuanya BUKAN klaim asbab:**

- Hamka — "sebab" (ci): 151: 2, 152: 5, 153: 3, 154: 4, 155: 4 — semuanya kausal ("sebab perjuangan mereka tidak berdasar"; "Sebab itu, maka dikatakan orang pada zaman dahulu..."; "sebab engkau ludahi mukaku" — alasan Ali tidak meneruskan membunuh; "Sebab antara peribadi dengan peribadi..."; "sebab hati tenteram dan gembira"; "Sebab Tuhan adalah Rabbun..." — dan seterusnya). "diturunkan" (ci): 153: 2 — keduanya kutipan terjemahan 3:154 ("Kemudian diturunkanNyalah suatu rasa keamanan kepadamu...") di dalam blok kutip tengah dan di ekor segmen 153, bukan klaim asbab untuk 153. "turun" (ci): 153: 2 — keduanya adalah dua kemunculan "diturunkanNyalah" yang sama; 154: 1 — "turun hujan" (cuaca, malam sebelum Badar: "pada malam itu turun hujan"), bukan turunnya ayat. "sebab" di 3:153 mencakup kutipan isi ayat itu sendiri ("dengan sebab satu kesusahan hati"); "sebab" di 3:155 mencakup kutipan isi ayat itu sendiri ("sebab sebagian dari yang mereka usahakan sendiri").
- Mishbah — "sebab" (ci): 151: 2 (kutipan terjemahan pra-2019 "disebabkan mereka mempersekutukan Allah" + uraian kausal), 154: 2 ("sebab kehati-hatian tidak dapat menampik datangnya ajal"), 155: 6 (kutipan ayat "disebabkan sebagian kesalahan yang telah mereka perbuat" + uraian kausal); "turun"/"diturunkan" (ci) = 0 di kelima blok.
- Surahquran — Jalalayn 151 "sebab" ×1 ("disebabkan mereka mempersekutukan Allah" — isi ayat); Mokhtasar 151 "diturunkan" ×1 ("hujjah yang diturunkan kepada mereka" — isi ayat); Shihab 151 "diturunkan" ×1 ("tanpa suatu bukti pun yang pernah diturunkan Allah" — isi ayat); Muntakhab 151 "diturunkan" ×1 (sama); tahlili 152 "sebab" ×1 ("disebabkan perbuatan dan tingkah laku mereka sendiri" — kausal); Wajiz 152 "sebab" ×1 ("mengenai sebab kegagalan dalam Perang Uhud" — sebab kekalahan, bukan sebab turunnya ayat); ringkas 152 "sebab" ×1 (sama); tahlili 153 "sebab" ×2 ("sebab-sebab kegagalan mereka" — sebab kekalahan, bukan sebab turunnya ayat); tahlili 154 "sebab" ×1 ("disebabkan kekeliruan mereka" — kausal); tahlili 155 "sebab" ×1 ("sebab jika musuh sampai menginjakkan kaki ke kota Medinah" — kausal kondisional); Wajiz 155 "sebab" ×1 ("disebabkan sebagian kesalahan" — isi ayat); Jalalayn 155 "sebab" ×1 ("disebabkan sebagian apa yang mereka perbuat" — isi ayat); ringkas 155 "sebab" ×1 (sama).
- Pola "asbab", "sebab turun", "turun berkenaan dengan", "diturunkanlah ayat ini", "turunnya ayat", "turunlah ayat", "ayat ini turun", "turun ketika" = **0 hit** di semua tafsir rentang ini.

**Narasi implisit (tanpa frasa "turun") — tidak ada yang baru rentang ini.**

**Klaim kronologi nuzul baru yang terpisah: tidak ada.**

Semua asbab tetap TAHAN DRAF sampai verifikasi dari sumber asbab primer (§11 C).

## §6 — Keputusan dan status akhir

| Butir | Status |
|---|---|
| Token | 180 (19/40/25/75/21); kumulatif Surah 3 = 2.650; Juz 4 = 1.073; total lab = 8.766 + 29 Fatihah |
| Akar baru | 9 (f-w-t, gh-sh-w, n-ʿ-s, r-ʿ-b, s-l-ṭ, th-w-y, ʾ-w-y, ḍ-j-ʿ, ṣ-ʿ-d); total lab 540 → 549 (539 T, 10 D) — DIKUNCI koordinator 2026-12-01 |
| Saksi ẓarf baru | *idh* 3:152:5 + 3:153:1 → saksi 74 (aturan maju, tanpa nomor baru); *idhā* 3:152:9 → saksi 99; *yawma* 3:155:5 → saksi 100; saksi bebas berikutnya 101 |
| Halaman | **70 BARU (dibuka 3:154)** |
| Rukuk | 57 berlanjut (dibuka 3:149) |
| Rubʿ | **28 BARU (dibuka 3:153)** |
| Bimas | GAGAL ke-31; lubang 140 ayat (3:16–155); 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Hamka | 5/5 (27.492 kar; proper 22.880 kar; halaman 951–962 DRAF; blok kutip tengah 153: 1.836 kar; blok kutip tengah 155: 2.080 kar; `(pangkal ayat 151)` kedua = kutipan silang QS 4:151, bukan penanda segmen) |
| Mishbah | 5/5 HADIR (kelima blok terpisah — SEIMBANG penuh); KELOMPOK VIII berlanjut |
| Tahlili | 5/5 (pola Arab TIDAK MUNCUL; 151 dan 153 norm-sama; 152 hanya spasi/apostrof; 154 hanya gaya kutip; 155 diakritik/spasi/kutip + eq "melampoi"/"melampui" vs sq "melampaui") |
| Ringkas | 5/5 (= Wajiz verbatim; F-334 TEMUAN 4 jendela — 3:154 pengecualian kutipan terjemahan, 3:152 + 3:155 glos bersama; status TIDAK BERUBAH, DIADJUDIKASI) |
| Jalalayn | 5/5 |
| Mokhtasar | 5/5 |
| D-1472 | 189/189 strong |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah) |
| E8 | TERBUKA s.d. 3:155 (1 hit "malaikat" baru di tahlili 3:152 — sebutan janji bala bantuan 5.000 malaikat, bukan penutup ujaran; "Jibril" = 0) |
| Asbab | TIDAK ADA klaim formal baru |
| Nomor D berikutnya | D-4470 |

## §7 — Butir DRAF (D-4375–D-4469, 95 butir)

### §7.1 — Teks dan terjemahan (D-4375–D-4395)

| No. | Butir | Bukti |
|---|---|---|
| D-4375 | Token 19/40/25/75/21 = 180; kumulatif Surah 3 = 2.650; Juz 4 = 1.073; total lab = 8.766 + 29 Fatihah; spasi mentah 199 − 19 tanda mandiri = 180; 3:154 terpanjang (75 token, 639 kar), 3:151 terpendek (19 token, 175 kar) | §3.1 |
| D-4376 | Codepoint rentang ini + kumulatif Surah 3 (U+06E2 23→28, U+06E5 19→22, U+06E6 22→24, U+06E7 6, U+06ED 1, U+0654 28→29, tatweel 34→35; syaddah 54, dagger 16, waslah 32, maddah 10, U+06DF 5, sukun 93, fathatan 5, dammatan 6, kasratan 4, U+06E2 5, U+06E5 3, U+06E6 2; U+06D5 = 0 di seluruh berkas Tanzil) | §3.2; `analisis-teks-3-151-155-posisi.json` |
| D-4377 | QC tatweel 3:151 kata #14 `sulṭānan`, #19 `mathwā` (+2); 3:152 kata #11 `l-ākhirata` (+1) | §3.8(a) |
| D-4378 | QC tatweel 3:153 kata #11 `ukhrākum`, #21 `aṣābakum` (+2); 3:154 kata #21 `l-jāhiliyyati`, #50 `hāhunā` (+2); 3:155 kata #10 `l-shayṭānu` (+1); QC strict 0/5 (semua berbeda hanya tatweel; 5/5 sesudah strip tatweel); total 8 tatweel tambahan; seri Surah 3: 35/150 | §3.8(a) |
| D-4379 | AQC tambahan U+06ED ×7 (3:151 #14; 3:154 #7, #8, #10, #12, #47; 3:155 #21) + U+06E2 ×3 (3:153 #6, #13; 3:154 #28) — volume tambahan AQC terbesar sejauh ini dalam satu rentang | §3.8(b) |
| D-4380 | AQC 3:152 kata #28 `l-ākhirata`: AQC membuang tatweel + mengganti U+0654 dengan hamzah polos (pola penghapusan yang sama seperti 3:145 kata #20 dan 3:148 kata #7 — kejadian ketiga); AQC strict 0/5; waqf AQC = Tanzil 5/5 | §3.8(b) |
| D-4381 | Bimas gagal ke-31 (403 ×2, badan 34 byte `{"code":403,"message":"Forbidden"}`; shell Angular 4.999 byte — ukuran sama dengan lubang ke-13 s.d. ke-30); lubang 140 ayat (3:16–155); 2019/latin/catatan kaki/waqf TIDAK TERSEDIA | §3.3–§3.5; `bimas-3-151-attempt.json`, `bimas-quran-3-151-attempt.json`, `bimas-site-3-attempt-151-155.html` |
| D-4382 | Saheeh: panjang 260/555/371/797/236 kar; `<sup>` 1/1/0/0/0; petik `"` 0/0/0/8/0 (hanya 3:154) | §3.6 |
| D-4383 | R33: panjang 273/622/418/1032/371 kar; `<sup>` 0/3/1/3/1; petik 0/0/0/8/0; pra-2019 (AQC id.indonesian): panjang 277/541/359/968/317 kar; `<sup>` 0 semua; petik 0/0/0/8/0; U+00AD = 0 di mana-mana | §3.7 |
| D-4384 | Waqf 3:151 ۖ sesudah kata QAC #14, ۚ sesudah kata QAC #16 | §3.1 |
| D-4385 | Waqf 3:152 ۖ sesudah kata QAC #7, ۚ sesudah kata QAC #20, ۚ sesudah kata QAC #28, ۖ sesudah kata QAC #32, ۗ sesudah kata QAC #35 | §3.1 |
| D-4386 | Waqf 3:153 ۞ di awal ayat (sebelum kata QAC #1), ۗ sesudah kata QAC #21 | §3.1 |
| D-4387 | Waqf 3:154 ۖ sesudah kata QAC #11, ۖ sesudah kata QAC #21, ۗ sesudah kata QAC #28, ۗ sesudah kata QAC #33, ۖ sesudah kata QAC #40, ۗ sesudah kata QAC #50, ۖ sesudah kata QAC #62, ۗ sesudah kata QAC #71 | §3.1 |
| D-4388 | Waqf 3:155 ۖ sesudah kata QAC #13, ۗ sesudah kata QAC #17 | §3.1 |
| D-4389 | Halaman 70 BARU (dibuka 3:154); 3:151–153 halaman 69, 3:154–155 halaman 70 | §3.8(f) |
| D-4390 | Rubʿ 28 BARU (dibuka 3:153); 3:151–152 rubʿ 27, 3:153–155 rubʿ 28 (3:153 diawali ۞, konsisten dengan rubʿ baru dibuka di sana) | §3.8(f) |
| D-4391 | Rukuk 57 berlanjut (dibuka 3:149); juz 4, hizb 7 berlanjut | §3.8(f) |
| D-4392 | Waqf kumulatif 650 (ۖ208/ۗ176/ۚ225/ۙ6/ۘ4/ۛ4/۞27; delta ۖ+8, ۗ+7, ۚ+3, ۞+1); Surah 3 saja 160 (ۖ47/ۗ59/ۚ46/۞8) | §3.8(f) |
| D-4393 | Bayna tombol mentah = QAC 5/5 (19/40/25/75/21, tanpa gabung — tidak ada *yā* + *ayyuhā* pada rentang ini); 0 data-r mismatch vs QAC; 0 Bayna-r pada lokus QAC-tanpa-akar; waqf Bayna = Tanzil 5/5 | §3.8(c) |
| D-4394 | R33 vs pra-2019: 151 R33 "Akan Kami masukkan rasa takut ke dalam hati orang-orang kafir" + "Dan (itulah) seburuk-buruk tempat tinggal (bagi) orang-orang zalim" vs pra-2019 "Akan Kami masukkan ke dalam hati orang-orang kafir rasa takut" + "Allah sendiri tidak menurunkan" + "Tempat kembali mereka ialah neraka; dan itulah seburuk-buruk tempat tinggal orang-orang yang zalim"; 152 R33 "Dan sungguh" + "mengabaikan perintah Rasul" + "ada (pula) orang yang menghendaki akhirat" + "untuk mengujimu, tetapi Dia benar-benar telah memaafkan kamu" + "karunia (yang diberikan) kepada orang-orang mukmin" vs pra-2019 "Dan sesungguhnya" + "mendurhakai perintah (Rasul)" + "diantara kamu" + "untuk menguji kamu, dan sesunguhnya Allah telah memaafkan kamu" + "karunia (yang dilimpahkan) atas orang orang yang beriman" — pra-2019 memuat typo **"sesunguhnya"**, **"diantara"**, **"orang orang"**; 153 R33 "tidak menoleh kepada siapa pun" + "Rasul (Muhammad)" + "memanggil kamu (kelompok yang lari)" + "kesedihan demi kesedihan" + "agar kamu tidak bersedih hati (lagi)" + "Dan Allah Mahateliti" vs pra-2019 "tidak menoleh kepada seseorangpun" + "Rasul" tanpa "(Muhammad)" + "memanggil kamu" tanpa "(kelompok yang lari)" + "kesedihan atas kesedihan" + "supaya kamu jangan bersedih hati" + "Allah Maha Mengetahui"; 154 R33 "Kemudian setelah kamu ditimpa kesedihan, Dia menurunkan rasa aman kepadamu" + "Mereka berkata, \"Adakah sesuatu...\" Katakanlah (Muhammad)" + "Sesungguhnya segala urusan itu di tangan Allah" + "dalam hatinya" + "Meskipun kamu ada di rumahmu" + "orang-orang yang telah ditetapkan akan mati terbunuh" + "Dan Allah Maha Mengetahui isi hati" vs pra-2019 "Kemudian setelah kamu berdukacita, Allah menurunkan kepada kamu keamanan" + "Mereka berkata: \"Apakah ada bagi kita barang sesuatu (hak campur tangan) dalam urusan ini?\". Katakanlah:" + "Sesungguhnya urusan itu seluruhnya di tangan Allah" + "dalam hati mereka" + "Sekiranya kamu berada di rumahmu" + "orang-orang yang telah ditakdirkan akan mati terbunuh" + "Allah Maha Mengetahui isi hati"; 155 R33 "ketika terjadi pertemuan (pertempuran) antara dua pasukan itu" + "oleh setan" + "kesalahan (dosa)" + "(pada masa lampau)" + "tetapi Allah benar-benar telah memaafkan mereka. Sungguh, Allah Maha Pengampun, Maha Penyantun" vs pra-2019 "pada hari bertemu dua pasukan itu" + "oleh syaitan" + "kesalahan" tanpa "(dosa)" + "(di masa lampau)" + "dan sesungguhnya Allah telah memberi maaf kepada mereka. Sesungguhnya Allah Maha Pengampun lagi Maha Penyantun" | §3.7; `banding-3-151-155.txt` |
| D-4395 | Hitungan codepoint rentang: syaddah 54, dagger 16, waslah 32, maddah 10, U+06DF 5, sukun 93, fathatan 5, dammatan 6, kasratan 4, U+06E2 5, U+06E5 3, U+06E6 2, U+06E7 0, U+06ED 0, U+06D5 0, U+0654 1, tatweel 1 | §3.2 |

### §7.2 — Anotasi (D-4396–D-4427)

| No. | Butir | Bukti |
|---|---|---|
| D-4396 | ʾ-l-h ×10 DRAF (3:151:9, 3:152:3, 3:152:36, 3:153:22, 3:154:17, 3:154:33, 3:154:64, 3:154:72, 3:155:16, 3:155:19) — A1 TAHAN DRAF | §4.1–§4.2 |
| D-4397 | ʾ-kh-r ×2 DRAF (3:152:28 *ākhir*, 3:153:10 *ukhrā*) — A1 TAHAN DRAF | §4.1–§4.2 |
| D-4398 | n-w-r ×1 DRAF (3:151:16 *l-nāra*) — A1 TAHAN DRAF | §4.1–§4.2 |
| D-4399 | dh-w-y ×2 DRAF (3:152:37 *dhū*, 3:154:74 *bidhāti* — QAC tanpa akar; preseden *dhū* 2:105:23 dan 3:4:17, *bidhāti* 3:119:26; "QAC tanpa akar, dh-w-y hanya tebakan kamus") — A1 TAHAN DRAF | §4.1–§4.2 |
| D-4400 | Akar baru f-w-t (*fātakum* 3:153:18; tulen 3 di Tanzil: 3:153:18, 34:51:6, 67:3:12 — QAC-verifikasi) | §4.3, §4.7 |
| D-4401 | Akar baru gh-sh-w (*yaghshā* 3:154:9; tulen 4 di Tanzil — QAC-verifikasi 2:7:9, 11:5:9) | §4.3, §4.7 |
| D-4402 | Akar baru n-ʿ-s (*nuʿāsan* 3:154:8; tulen 2 di Tanzil — QAC-verifikasi 8:11:3) | §4.3, §4.7 |
| D-4403 | Akar baru r-ʿ-b (*ruʿb* 3:151:6; tulen 5 di Tanzil — QAC-verifikasi 8:12:16, 18:18:22) | §4.3, §4.7 |
| D-4404 | Akar baru s-l-ṭ (*sulṭān* 3:151:14; tulen 39 di Tanzil — QAC-verifikasi 4:91:31, 17:65:6, 59:6:16) | §4.3, §4.7 |
| D-4405 | Akar baru th-w-y (*mathwā* 3:151:18; tulen 14 di Tanzil — QAC-verifikasi 12:21:8, 28:45:9) | §4.3, §4.7 |
| D-4406 | Akar baru ʾ-w-y (*maʾwā* 3:151:15; tulen 30 di Tanzil — semua bentuk *maʾwā*/*āwā*; FP: 3:7:26 *taʾwīl* = ʾ-w-l, 2:5:1 *ūlāʾika* = tanpa akar, 2:136:16 *ūtīya* = ʾ-t-y, 4:163:2 *awḥaynā* = w-ḥ-y) | §4.3, §4.7 |
| D-4407 | Akar baru ḍ-j-ʿ (*maḍājiʿ* 3:154:62; tulen 3 di Tanzil — QAC-verifikasi 4:34:28, 32:16:4) | §4.3, §4.7 |
| D-4408 | Akar baru ṣ-ʿ-d (*tuṣʿidūna* 3:153:2; tulen 9 di Tanzil termasuk *ṣaʿīdan* 4:43:39 dan *ṣaʿadan* 72:17:10 — QAC-verifikasi) | §4.3, §4.7 |
| D-4409 | Total akar lab 540 → 549 (539 T, 10 D) bila 9 akar baru dikunci koordinator | §4.3 |
| D-4410 | *idh* 3:152:5 dan 3:153:1 (T, tanpa akar) = lokus baru saksi 74 (aturan maju opsi b, D-1509/B5; preseden *idh* 3:8:6, 3:35:1, 3:122:1, 3:124:1); tanpa nomor baru; tidak ada lokus *wa-idh* pada rentang ini | §4.5 |
| D-4411 | *idhā* 3:152:9 (T, tanpa akar) = saksi 99 (DIKUNCI koordinator 2026-12-01; kata berbeda dari *idh*; penomoran per-lokus B2; preseden saksi 9 *wa-idhā* 2:117:4, 26 *idhā* 2:156:2, 96/97 *wa-idhā* 3:119:9/13, 98 *idhā* 3:135:2) | §4.5, §9.2 |
| D-4412 | *yawma* 3:155:5 (T, akar y-w-m) = saksi 100 (DIKUNCI koordinator 2026-12-01; preseden: lokus *yawma* masing-masing dinomori tersendiri — saksi 6/8, 32, 86, 92) | §4.5, §9.2 |
| D-4413 | *baʿdi* 3:152:16 dan 3:154:5 adalah N (kata benda genitif, akar b-ʿ-d), bukan T → berkonten, bukan calon saksi; *hāhunā* 3:154:50 (VOC + DEM, tanpa akar) = fungsi | §4.1, §4.5 |
| D-4414 | Bayna: 0 mismatch; 0 Bayna-r pada lokus QAC-tanpa-akar | §3.8(c), §4.7 |
| D-4415 | QAC 180/180 halaman morfologi berhasil (tanpa kekurangan); 0 tanpa head, 0 tanpa tokenline, 71 tanpa akar | §4.7 |
| D-4416 | l-q-y dua lema (*alqā* 3:151:1; *iltaqā* 3:155:6) | §4.2 |
| D-4417 | n-z-l dua lema (*nazzala* 3:151:12; *anzala* 3:154:2) | §4.2 |
| D-4418 | ʾ-kh-r dua lema (*ākhir* 3:152:28; *ukhrā* 3:153:10 — preseden *ukhrā* lema tersendiri, dossier 3:11–15) | §4.2 |
| D-4419 | ʾ-m-n dua lema (*muʾmin* 3:152:40; *amana* 3:154:7 — lema *amana* untuk kata benda *amanatan*, bukan *amān*; belum ada preseden dalam dossier sebelumnya (0 hit "amanatan") — minta konfirmasi koordinator) | §4.2, §4.6, §4.8 |
| D-4420 | ẓ-n-n dua lema (*ẓanna* 3:154:16; *ẓann* 3:154:20) | §4.2 |
| D-4421 | dh-w-y dua lema (*dhū* 3:152:37; *dhāt* 3:154:74 — preseden lema *dhū* dossier 3:1–5 baris 270; *dhāt* dossier 3:116–120 baris 425) | §4.2 |
| D-4422 | q-t-l dua lema (*qatala* 3:154:49 — pasif *qutilnā* → lema aktif, preseden 3:144:13; *qatl* 3:154:60 — maṣdar = lema tersendiri, preseden D-725 dan q-w-l *qawl*/*qāla* dossier 3:146–150); pasif → lema aktif juga *kutiba* 3:154:58 → *kataba* (preseden D-725) | §4.2 |
| D-4423 | Komposisi 111 berkonten (96 T + 15 D) + 69 fungsi + 0 nama diri = 180; per ayat: 151 — 13 berkonten (11 T + 2 D) + 6 fungsi; 152 — 23 (19 T + 4 D) + 17 fungsi; 153 — 15 (13 T + 2 D) + 10 fungsi; 154 — 47 (42 T + 5 D) + 28 fungsi; 155 — 13 (11 T + 2 D) + 8 fungsi; 77 akar berbeda, 84 lema. **Koreksi pencatatan (bukan perubahan klasifikasi):** hitungan awal 110 berkonten + 70 fungsi salah — *bidhāti* 3:154:74 adalah lokus berkonten DRAF di bawah dh-w-y (preseden *dhū* 2:105:23, 3:4:17 dan *bidhāti* 3:119:26), bukan fungsi; hitungan lema awal 82 salah — akar ke-7 berlema ganda q-t-l terlewat, ditambah dh-w-y | §4.2 |
| D-4424 | Terjemahan lema §4.8 (DIKUNCI koordinator 2026-12-01): f-w-t *fāta* "luput"; gh-sh-w *ghashiya* "menutupi"; n-ʿ-s *nuʿās* "kantuk"; r-ʿ-b *ruʿb* "rasa takut"; s-l-ṭ *sulṭān* "kekuasaan / keterangan (hujjah)"; th-w-y *mathwā* "tempat tinggal"; ʾ-w-y *maʾwā* "tempat kembali"; ḍ-j-ʿ *maḍjaʿ* "tempat berbaring"; ṣ-ʿ-d *aṣʿada* "naik / mendaki" | §4.8 |
| D-4425 | 0-hit pola eksak `| akar |` atas 624 berkas `.md` di hidden_files: hanya 9 akar baru 0-hit; 68 akar lain HIT (terkecil HIT: n-z-ʿ 2, f-sh-l 3, h-m-m 3, ṣ-r-f 3, ḥ-s-s 4, b-r-z 4, ṣ-d-r 5, m-ḥ-ṣ 5, z-l-l 5) | §4.3–§4.4 |
| D-4426 | sh-ṭ-n (3:155:10 *l-shayṭānu*, PN dengan akar) adalah TERVALIDASI, BUKAN nama diri (nama diri = PN tanpa akar, mis. Badr 3:123:4) | §4.2, §4.6 |
| D-4427 | Tidak ada lokus *kullamā*/*ṣ-l-w*/*f-ʾ-y*/*nidāʾ* pada rentang ini (B4, A11, F4, B3 tidak terpicu) | §2 |

### §7.3 — Tafsir (D-4428–D-4460)

| No. | Butir | Bukti |
|---|---|---|
| D-4428 | Hamka 3:151 — rasa takut ditanamkan ke hati kafir meski mereka membunuh 70 mukmin termasuk Hamzah; Uzza tak menolong; "Untuk apa saya ini berjuang? / Untuk siapa kita ini mati?"; 2.289 kar, proper 2.145, hal. 951–952 | §5.1.1, §5.1.3 |
| D-4429 | Hamka 3:152 — awal Uhud: duel Thalhah bin Usman vs Ali (Zulfiqar, "Tidak ada pemuda sejati selain Ali"), Ali mengampuni Yahudi Khaybar yang meludahinya, Amr bin Ash di Shiffin ("Celanaku tanggal!"), Zubair + Miqdad, pemanah meninggalkan bukit demi rampasan, Abdullah bin Jubair, motif dunia vs akhirat, paralel perjuangan kemerdekaan Indonesia; 8.576 kar, proper 8.423, hal. 952–955 | §5.1.1, §5.1.3 |
| D-4430 | Hamka 3:153 — yang lari; seruan Nabi "Mari ke mari... aku adalah Rasulullah"; dua kesusahan (kabar Nabi wafat; takut dibunuh); "Next time better!"; 4.399 kar, proper 2.412, hal. 955–957 | §5.1.1, §5.1.3 |
| D-4431 | Hamka 3:154 — kantuk sesudah ketegangan (preseden Badar, hujan malam sebelumnya), golongan ragu dan sangkaan jahiliyah, "Katakanlah... semuanya kepunyaan Allah", Hanzalah bin Abu Amir meninggalkan pengantinnya tanpa mandi junub; 6.518 kar, proper 6.371, hal. 957–959 | §5.1.1, §5.1.3 |
| D-4432 | Hamka 3:155 — Uhud juga disebut "pertempuran dua Angkatan" seperti Badar (QS 8:41); syaitan menggelincirkan lewat loba rampasan; ampunan; pengejaran ke Hamra'ul Asad (15–16 Syawal, tiga malam api unggun besar); kegirangan Quraisy yang hampa; 5.710 kar, proper 3.529, hal. 959–962 | §5.1.1, §5.1.3 |
| D-4433 | Hamka: `(pangkal ayat 151)` = 2 di seluruh berkas (668547 penanda segmen; 2104844 kutipan silang QS 4:151 — bukan penanda segmen); D-3902/D-3903 tetap TERBUKA (penanda halaman 901 = 0) | §5.1.1 |
| D-4434 | Hamka: header halaman 238 kar (10 penanda); ekor kutipan 125/74/132/94/82 = 507 kar; Arab 0; total 27.492 kar, proper 22.880 kar | §5.1.1 |
| D-4435 | Hamka: halaman 951–962 (inferensi DRAF); penanda 961 TIDAK terbaca (hanya derau "961 KA ae ol..." di dalam segmen 155) | §5.1.1 |
| D-4436 | Hamka 3:153 blok kutip tengah + derau 1.836 kar (norm 2432–4268: terjemahan 3:154 + 3:155, termasuk penanda halaman "957" di dalamnya) — bukan komentar atas 153; proper 2.412 kar sudah dikurangkan | §5.1.1 |
| D-4437 | Hamka 3:155 blok kutip tengah + derau 2.080 kar (norm 3549–5629: terjemahan 3:156–159 + 3:160, termasuk penanda halaman "962" di dalamnya, heading "Jangan Menyesali Ajal", kutipan 3:156) — bukan komentar atas 155; proper 3.529 kar sudah dikurangkan | §5.1.1 |
| D-4438 | Mishbah AYAT 151 blok sendiri (norm 4.819 kar; derau kepala 150 kar; header 84 kar; proper ≈ 4.585 kar; folio ~214,10; ketakutan sebagai perlindungan Allah; dua pandangan cakupan janji; syirik melahirkan ketakutan, QS 39:29; *maʾwā* vs *mathwā*) | §5.2.1–§5.2.2 |
| D-4439 | Mishbah AYAT 152 blok sendiri (norm 3.703 kar; derau kepala 132 kar; header 83 kar; proper ≈ 3.488 kar; folio ~216,12; janji terpenuhi di awal Uhud; perselisihan pemanah; Abdullah bin Jubair; *wa-laqad ʿafā* bentuk lampau yang menekankan) | §5.2.1–§5.2.2 |
| D-4440 | Mishbah AYAT 153 blok sendiri (norm 3.818 kar; derau kepala 165 kar; header 42 kar; proper ≈ 3.611 kar; folio ~217,87; *fa-athābakum* — kata balasan dipakai untuk musibah, tanda kelembutan; *ghammam bi-ghammin* — baʾ penyertaan/akibat/kelipatan) | §5.2.1–§5.2.2 |
| D-4441 | Mishbah AYAT 154 blok sendiri (norm 7.653 kar; derau kepala 228 kar; header 126 kar; proper ≈ 7.299 kar; folio ~219,30; kantuk sebagai keamanan; hadis Abu Thalhah — pedang jatuh berulang kali; Ibn Ashur — tidur mengurangi duka; sangkaan jahiliyah; ajal tetap; dua prinsip: syahid ≠ kebatilan, sunnatullah berlaku untuk semua) | §5.2.1–§5.2.2 |
| D-4442 | Mishbah AYAT 155 blok sendiri (norm 3.400 kar; derau kepala 78 kar; header 42 kar; proper ≈ 3.280 kar; folio ~222,34; sebab batin (rayuan setan) vs sebab lahir (durhaka); *istazallahum*; ʿafw vs maghfirah; QS 2:243) | §5.2.1–§5.2.2 |
| D-4443 | Mishbah 5/5 blok terpisah — SEIMBANG penuh (berbeda dengan 149–150 blok gabung pada rentang lalu); KELOMPOK VIII berlanjut | §5.2.1 |
| D-4444 | Mishbah pdftotext AYAT 151 = 0, 152 = 1, 153 = 0, 154 = 1, 155 = 1, 156 = 0 — pdftotext BUKAN saksi pengganti | §5.2.3 |
| D-4445 | Tahlili 3:151 (434 kar; pertolongan Allah berupa rasa takut; orang yang dihinggapi takut menjadi tak berdaya) | §5.3 |
| D-4446 | Tahlili 3:152 (2.293 kar; janji terpenuhi; kurang sabar/patuh/disiplin; tiga pandangan tentang janji: 5.000 malaikat / janji kepada pemanah / janji umum kepada yang sabar dan bertakwa) | §5.3 |
| D-4447 | Tahlili 3:153 (586 kar; sebab-sebab kegagalan; lari; seruan Nabi dari belakang; penderitaan berat) | §5.3 |
| D-4448 | Tahlili 3:154 (2.365 kar; kantuk untuk golongan kuat iman; dua golongan sesudah perang; sangkaan jahiliyah; ujian dada; pembersihan hati) | §5.3 |
| D-4449 | Tahlili 3:155 (5.343 kar — terpanjang tahlili rentang ini; ringkasan Uhud dari A. Yusuf Ali: perang defensif, QS 2:190 dan 8:61, musyawarah, 50 pemanah, Hamzah syahid, Nabi terluka, kembali ke medan keesokan harinya, paralel Badar/Ahzab/Hunain, pelajaran iman/kesetiaan/kesabaran) | §5.3 |
| D-4450 | Tahlili eq vs sq: pola Arab TIDAK MUNCUL rentang ini (eq 0 vs sq 0 kar Arab di kelima ayat; 151 dan 153 norm-sama; 152 hanya 2 spasi + gaya apostrof; 154 hanya gaya kutip; 155 diakritik/spasi/kutip + eq "melampoi"/"melampui" vs sq "melampaui") | §5.3 |
| D-4451 | Jalalayn 151–155 (508/1570/808/2458/616; total 5.960; qiraat *ruʿb*/*ruʿub* 151; *ya*/*ta* pada *yaghshā* 154; pengecualian 12 orang yang tidak lari 155) | §5.5 |
| D-4452 | Mokhtasar 151–155 (483/1512/1159/2113/563; total 5.830) | §5.5 |
| D-4453 | Wajiz 3:151 (bentuk pertolongan = rasa takut) + 3:152 (sebab kegagalan Uhud; Abdullah bin Jubair) + 3:153 (kesalahan yang dimaksud; kabar wafat Nabi) + 3:154 (kantuk menghilangkan kepenatan; sangkaan jahiliyah; waktu dan tempat kematian sudah ditetapkan) + 3:155 (dua pasukan; setan menggelincirkan; Allah memaafkan) | §5.5 |
| D-4454 | F-334 TEMUAN: 1 8-gram bersama ringkas–Mishbah di 3:152 ("harta rampasan perang dan di antara kamu ada" — Wajiz kata ~74, Mishbah kata ~317) — glos komentar bersama, BUKAN frasa terjemahan Kemenag atas 3:152; DIADJUDIKASI koordinator 2026-12-01 (glos bersama — BUKAN sinyal peminjaman); status F-334 TIDAK BERUBAH | §5.4 |
| D-4455 | F-334 TEMUAN: 2 8-gram bersama ringkas–Mishbah di 3:154 = satu run 9 kata ("mereka menyangka yang tidak benar terhadap Allah seperti sangkaan" — Wajiz kata 64–72, Mishbah kata 85–93) — frasa terjemahan Kemenag atas 3:154 itu sendiri (bandingkan R33 3:154); pengecualian kutipan terjemahan DIADJUDIKASI koordinator 2026-12-01; status F-334 TIDAK BERUBAH | §5.4 |
| D-4456 | F-334 TEMUAN: 1 8-gram bersama ringkas–Mishbah di 3:155 ("dua pasukan itu, yakni pasukan mukmin dan pasukan" — Wajiz kata ~22, Mishbah kata ~34) — glos penjelasan bersama, BUKAN frasa terjemahan Kemenag atas 3:155; DIADJUDIKASI koordinator 2026-12-01 (glos bersama — BUKAN sinyal peminjaman); status F-334 TIDAK BERUBAH | §5.4 |
| D-4457 | Ringkas = Wajiz verbatim 5/5 (artefak: 151 norm-sama; 152 3 spasi sebelum koma di qurano; 153 spasi sebelum koma + spasi akhir; 154 spasi + gaya kutip; 155 2× spasi sebelum koma) | §5.4 |
| D-4458 | Asbab: TIDAK ADA klaim asbab formal baru pada rentang ini (10 pola diterapkan pada semua tafsir; hit "sebab"/"diturunkan"/"turun" diadjudikasi: kausal, kutipan isi ayat, kutipan terjemahan 3:154 di blok/ekor Hamka 153, "turun hujan" di Hamka 154) | §5.8 |
| D-4459 | Asbab detail Hamka: "sebab" (ci) 151:2, 152:5, 153:3, 154:4, 155:4; "diturunkan" (ci) 153:2, lain 0; "turun" (ci) 153:2, 154:1, lain 0; pola "asbab"/"sebab turun"/"turun berkenaan dengan"/"diturunkanlah ayat ini"/"turunnya ayat"/"turunlah ayat"/"ayat ini turun"/"turun ketika" = 0 | §5.8 |
| D-4460 | Asbab detail Mishbah + surahquran: Mishbah "sebab" 151:2, 154:2, 155:6; "turun"/"diturunkan" 0 di kelima blok; sq: Jalalayn 151 "sebab" ×1, Mokhtasar 151 "diturunkan" ×1, Shihab 151 "diturunkan" ×1, Muntakhab 151 "diturunkan" ×1, tahlili 152 "sebab" ×1, Wajiz 152 "sebab" ×1, ringkas 152 "sebab" ×1, tahlili 153 "sebab" ×2, tahlili 154 "sebab" ×1, tahlili 155 "sebab" ×1, Wajiz 155 "sebab" ×1, Jalalayn 155 "sebab" ×1, ringkas 155 "sebab" ×1 — semuanya isi ayat atau kausal, bukan klaim asbab | §5.8 |

### §7.4 — Validasi (D-4461–D-4469)

| No. | Butir | Bukti |
|---|---|---|
| D-4461 | E8 tetap TERBUKA s.d. 3:155 (1 hit "malaikat" baru di tahlili 3:152 diadjudikasi sebagai sebutan janji bala bantuan 5.000 malaikat, bukan penutup ujaran malaikat 3:47; "Jibril" = 0 di semua tafsir) | §5.7 |
| D-4462 | 9 akar baru (f-w-t, gh-sh-w, n-ʿ-s, r-ʿ-b, s-l-ṭ, th-w-y, ʾ-w-y, ḍ-j-ʿ, ṣ-ʿ-d); total lab 540 → 549 (539 T, 10 D) bila dikunci koordinator | §4.3 |
| D-4463 | Ẓarf: *idh* 3:152:5 + 3:153:1 → saksi 74 (aturan maju); *idhā* 3:152:9 → saksi 99; *yawma* 3:155:5 → saksi 100; saksi bebas berikutnya 101 | §4.5, §9.2 |
| D-4464 | Bimas gagal ke-31; lubang 140 ayat (3:16–155) | §3.4, §6 |
| D-4465 | D-1472 189/189 strong | §5.6 |
| D-4466 | D-1503 tidak berubah (98/773 strip-۞, 97/772 keep-۞); 232 frasa unik (2-kata 90 + 3-kata 142) | §8 |
| D-4467 | Batas mushaf baru: halaman 70 (dibuka 3:154), rubʿ 28 (dibuka 3:153); rukuk 57 berlanjut | §3.8(f) |
| D-4468 | Mishbah 5/5 HADIR (kelima blok terpisah — SEIMBANG penuh); KELOMPOK VIII berlanjut | §5.2 |
| D-4469 | Ringkas = Wajiz verbatim 5/5; F-334 temuan 4 jendela (3:154 pengecualian kutipan terjemahan; 3:152 + 3:155 glos bersama; status tidak berubah — DIADJUDIKASI) | §5.4 |

## §8 — Paralelisme (D-1503)

**D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Kelima ayat grup ukuran 1 (tidak ada ayat-identik baru). Frasa unik (kata-murni, 1/1) rentang ini: **232** — 2-kata 90 + 3-kata 142 (3:151 = 17, 3:152 = 58, 3:153 = 34, 3:154 = 99, 3:155 = 24). Tautan terkuat:

- **3:151** ≡ 8:12 — *fī qulūbi l-ladhīna kafarū l-ruʿba* 2/2; *qulūbi l-ladhīna kafarū* 2/2; ≡ 6:81/7:33/22:71 — *lam yunazzil bihi sulṭānan* 4/4; *yunazzil bihi sulṭānan* 4/4.
- **3:152** ≡ 3:174 — *wal-lahu dhū faḍlin* 2/2; *dhū faḍlin* 2/2; ≡ 8:67 — *yurīdu l-ākhirata* 2/2; ≡ 3:155 — *walaqad ʿafā* 2/2.
- **3:153** ≡ 57:23 — *mā fātakum walā mā aṣābakum* 2/2; *mā fātakum* 2/2; ≡ 9:16/58:13/63:11 — *wal-lahu khabīrun bimā taʿmalūna* 4/4; *khabīrun bimā taʿmalūna* 4/4.
- **3:154** ≡ 64:4 — *wal-lahu ʿalīmun bidhāti l-ṣudūri* 2/2; *ʿalīmun bidhāti l-ṣudūri* 2/2; ≡ 3:29 — *mā fī ṣudūrikum* 2/2; ≡ 33:51 — *mā fī qulūbikum* 2/2.
- **3:155** ≡ 3:166/8:41 — *yawma l-taqā l-jamʿāni* 3/3; *l-taqā l-jamʿāni* 3/3; ≡ 2:225/2:235/5:101 — *ghafūrun ḥalīmun* 4/4; *l-lahu ghafūrun ḥalīmun* 4/4.

## §9 — Putusan koordinator (DIKUNCI koordinator 2026-12-01)

### §9.1 — Putusan umum

1. **Sembilan akar baru — DIKUNCI sebagai TERVALIDASI** — f-w-t (*fāta*, 3:153:18), gh-sh-w (*ghashiya*, 3:154:9), n-ʿ-s (*nuʿās*, 3:154:8), r-ʿ-b (*ruʿb*, 3:151:6), s-l-ṭ (*sulṭān*, 3:151:14), th-w-y (*mathwā*, 3:151:18), ʾ-w-y (*maʾwā*, 3:151:15), ḍ-j-ʿ (*maḍjaʿ*, 3:154:62), ṣ-ʿ-d (*aṣʿada*, 3:153:2); total lab 540 → **549** (539 T, 10 D) — **beserta terjemahan lema §4.8** ("luput"; "menutupi"; "kantuk"; "rasa takut"; "kekuasaan / keterangan (hujjah)"; "tempat tinggal"; "tempat kembali"; "tempat berbaring"; "naik / mendaki"). 0-hit pola eksak diverifikasi ulang koordinator (D-4425); verifikasi Tanzil-wide: f-w-t tulen 3 (3:153:18, 34:51:6, 67:3:12); gh-sh-w tulen 4; n-ʿ-s tulen 2; r-ʿ-b tulen 5; s-l-ṭ tulen 39; th-w-y tulen 14; ʾ-w-y tulen 30; ḍ-j-ʿ tulen 3; ṣ-ʿ-d tulen 9 (D-4400–D-4408, D-4462).
2. **Lema *amana* untuk kata benda *amanatan* (3:154:7) — DIKONFIRMASI koordinator 2026-12-01** (D-4419): lema *amana* DIKUNCI — kata *amanatan* (أَمَنَةً) adalah nomina ʾamana (maṣdar *amina*), bukan bentuk *amān* (أَمَان); bentuk sitasi lema mengikuti kata yang tertera (أَمَنَة), bukan maṣdar alternatifnya; tidak ada preseden *amanatan* di dossier sebelumnya (0 hit).
3. **F-334 temuan 4 jendela — DIADJUDIKASI: BUKAN sinyal peminjaman; status F-334 TIDAK BERUBAH.** 2 8-gram di 3:154 (satu run 9 kata: "mereka menyangka yang tidak benar terhadap Allah seperti sangkaan") adalah **frasa terjemahan Kemenag atas ayat itu sendiri** (bandingkan R33 3:154), dikutip kedua tafsir sebagai render ayat — pengecualian kutipan terjemahan (preseden 3:41–45, D-3781, D-4214, D-4290, D-4363). 1 8-gram di 3:152 ("harta rampasan perang dan di antara kamu ada") dan 1 8-gram di 3:155 ("dua pasukan itu, yakni pasukan mukmin dan pasukan") adalah **glos bersama** — penjelasan kanonis atas unsur ayat yang sama dipakai kedua tafsir: 3:152 "harta rampasan perang" adalah glos standar atas "yang menghendaki dunia" (konteks Uhud — para pemanah turun merebut rampasan), selebihnya rangkaian itu wording ayat ("dan di antara kamu ada"); 3:155 "yakni pasukan mukmin dan pasukan" adalah identifikasi standar atas "dua pasukan" (pasukan mukmin vs pasukan musyrik di Uhud), selebihnya wording ayat ("dua pasukan itu"). **Preseden adjudikasi baru — glos bersama:** 8-gram bersama yang terdiri dari (i) wording ayat dan/atau (ii) glos kanonis yang merupakan penjelasan baku atas unsur ayat — yang akan dipakai tafsir mana pun atas ayat yang sama dengan kata-kata yang hampir identik — adalah penjelasan konvergen, BUKAN sinyal peminjaman; sinyal peminjaman yang sejati memerlukan wording komentar yang distintif/idiosinkratis yang sama persis di luar wording ayat dan glos baku. Hitungan mentah 4 jendela tetap tercatat di §5.4 sebagai catatan metode (D-4454–D-4456); **F-334 sebagai temuan lab ("ringkas = Wajiz verbatim") tetap berdiri**, dengan catatan adjudikasi ini sebagai **pengecualian kutipan terjemahan** (3:154) dan **glos bersama** (3:152, 3:155) (D-4454–D-4456, D-4469). **DIADJUDIKASI koordinator 2026-12-01.**
4. **Bimas gagal ke-31 (lubang 140 ayat, 3:16–155) — TERBUKA, eskalasi ke agen induk — DIKUNCI** (perlu pembacaan langsung Bimas — live browser — untuk 2019/latin/catatan kaki/waqf 3:151–155) (D-4464).
5. **Tahlili eq vs sq: pola Arab TIDAK MUNCUL rentang ini — DIKUNCI** (eq 0 vs sq 0 kar Arab di kelima ayat; 151 dan 153 norm-sama; 152 hanya 2 spasi + gaya apostrof; 154 hanya gaya kutip; 155 diakritik/spasi/kutip + eq "melampoi"/"melampui" vs sq "melampaui" — variasi pengetikan equran, bukan perbedaan isi) (D-4450).
6. **Mishbah 151–155 — DIKUNCI** sebagai 5/5 HADIR dengan kelima blok terpisah — **SEIMBANG penuh** (berbeda dengan 149–150 blok gabung pada rentang lalu); KELOMPOK VIII berlanjut (D-4468).
7. **Hamka `(pangkal ayat 151)` kedua — DIKUNCI** (2104844, kutipan silang QS 4:151, bukan penanda segmen); D-3902/D-3903 tetap TERBUKA (D-4433).
8. **Hamka blok kutip tengah — DIKUNCI:** 3:153 blok 1.836 kar (terjemahan 3:154 + 3:155 + derau OCR berat, termasuk penanda halaman "957" di dalamnya) — komentar murni 2.412 kar; 3:155 blok 2.080 kar (terjemahan 3:156–159 + 3:160 + derau OCR berat, termasuk penanda halaman "962" di dalamnya) — komentar murni 3.529 kar (D-4436–D-4437).
9. **E8 tetap TERBUKA s.d. 3:155 — DIKUNCI** (1 hit "malaikat" baru di tahlili 3:152 diadjudikasi sebagai sebutan janji bala bantuan 5.000 malaikat, bukan penutup ujaran malaikat 3:47; "Jibril" = 0) (D-4461).
10. **Pola AQC — DIKUNCI** (tambahan U+06ED ×7 + U+06E2 ×3 — volume tambahan AQC terbesar sejauh ini dalam satu rentang; plus 3:152 kata #28 AQC membuang tatweel + mengganti U+0654 dengan hamzah polos — kejadian ketiga pola penghapusan itu setelah 3:145 kata #20 dan 3:148 kata #7) (D-4379–D-4380).
11. **Batas mushaf baru — DIKUNCI:** halaman 70 (dibuka 3:154), rubʿ 28 (dibuka 3:153); rukuk 57 berlanjut (D-4467).
12. **Koreksi pencatatan (bukan perubahan klasifikasi) — DIKUNCI:** komposisi 110 berkonten + 70 fungsi → **111 berkonten + 69 fungsi** (*bidhāti* 3:154:74 adalah lokus berkonten DRAF di bawah dh-w-y, bukan fungsi); lema 82 → **84** (akar ke-7 berlema ganda q-t-l terlewat, ditambah dh-w-y) (D-4423).

### §9.2 — Putusan ẓarf (DIKUNCI koordinator 2026-12-01)

1. ***idh* 3:152:5 dan 3:153:1 (T, tanpa akar) → saksi 74** (aturan maju opsi b, D-1509/B5; preseden *idh* 3:8:6, 3:35:1, 3:122:1, 3:124:1); tanpa nomor baru; tidak ada lokus *wa-idh* pada rentang ini (D-4410).
2. ***idhā* 3:152:9 (T, tanpa akar) → saksi 99 (DIKUNCI)** (kata berbeda dari *idh*; penomoran per-lokus B2; preseden saksi 9 *wa-idhā* 2:117:4, 26 *idhā* 2:156:2, 96/97 *wa-idhā* 3:119:9/13, 98 *idhā* 3:135:2) (D-4411).
3. ***yawma* 3:155:5 (T, akar y-w-m) → saksi 100 (DIKUNCI)** (preseden: lokus *yawma* masing-masing dinomori tersendiri — saksi 6/8, 32, 86, 92) (D-4412).
4. ***baʿdi* 3:152:16 dan 3:154:5 adalah N (kata benda genitif, akar b-ʿ-d), bukan T → berkonten, bukan calon saksi; *hāhunā* 3:154:50 (VOC + DEM, tanpa akar) = fungsi** (D-4413).
5. **Saksi ẓarf bebas berikutnya: 101** (D-4463).

---
*Dossier selesai 2026-12-01; DIKUNCI koordinator 2026-12-01. Nomor D berikutnya: D-4470. Saksi ẓarf bebas berikutnya: 101.*
