# Dossier Ali 'Imran — QS 3:141–145

**Rentang:** QS 3:141–145 (5 ayat). **Butir DRAF:** D-4229–D-4301 (73 butir, §7).
**Status dossier:** SELESAI, menunggu verifikasi koordinator 2026-12-01.
**Berkas kerja:** `analisis-teks-3-141-145.py` + `analisis-teks-3-141-145.json` / `-posisi.json` (teks), `fetch-3-141-145-qac.py` + `qac-3-141-145/` (82 halaman morfologi) + `parse-qac-3-141-145.py` / `.txt` + `morph-rows-3-141-145.json` (anotasi), `bayna-3-141-145.py` / `.json` / `.txt` (Bayna), `fetch-3-141-145.py` + `qc-3-141-145/` + `aqc-3-{141..145}.json` + `aqc-id-3-{141..145}.json` + `banding-3-141-145.py` / `.txt` (QC/AQC), `analisis-tafsir-3-141-145.py` / `.txt` + `hamka-3-141-145-segments.json` / `.txt` + `mishbah-3-141-145-segments.json` / `.txt` + `surahquran-3-141-145-parsed.json` (tafsir), `verifikasi-akar-baru-3-141-145.py` / `.txt` + `qac-verif-akar-3-141-145/` (akar baru), `paralel-3-141-145.py` / `.txt`, `followup-3-141-145.txt` (F-334/diff/E8/asbab lanjutan).

## Ringkasan eksekutif

- **Rentang: 3:141–145, 5 ayat.** Token: **82** (3:141 = 6; 3:142 = 13; 3:143 = 12; 3:144 = 27; 3:145 = 24). QAC = Quran.com API v4 (kata saja) = Bayna.co (tombol mentah, tanpa gabung apa pun) = Tanzil = 82, selisih 0. **Kumulatif Surah 3 s.d. 3:145 = 2.402 token; Juz 4 s.d. 3:145 = 825 token; total lab 8.518 token + 29 kata Fatihah**. Token spasi mentah 87 − 5 tanda mandiri = 82. 3:144 ayat terpanjang rentang ini (27 token, 234 kar); 3:141 ayat terpendek rentang ini (6 token, 67 kar). Tanda mandiri rentang ini 5 (3:144 ۚ×2 + ۗ×1; 3:145 ۗ×1 + ۚ×1); 3:141, 3:142, dan 3:143 tanpa tanda waqf mandiri.
- **Teks Arab 5/5 byte-identik Tanzil** (SHA-256 per ayat dihitung programatis dari berkas Tanzil). Syaddah 23, dagger 9, waslah 17, maddah 1, U+06DF 4, U+0654 2, tatweel 2, U+06E2 0, U+06E6 2, U+06E5 0, U+06E7 0, U+06ED 0, U+06D5 0. **Tidak ada codepoint baru vs Surah 2.** **Kumulatif Surah 3: U+06E6 NAIK 20 → 22** (3:145 kata #15, #21); **U+0654 NAIK 24 → 26** (3:144 kata #24, 3:145 kata #20); U+06E2 tetap 23; U+06E5 tetap 18; U+06E7 tetap 6; U+06ED tetap 1; tatweel Tanzil 30 → 32 (3:144 kata #24, 3:145 kata #20). Quran.com `text_uthmani` strict **1/5** (hanya 3:143), 5/5 setelah strip tatweel; seri Surah 3: 34/145. AlQuranCloud `quran-uthmani` **3/5** (141, 142, 143 identik) — **pola BARU: U+06ED ×4 sesudah fatḥatan** (3:144 kata #24, 3:145 kata #9/#10) **+ AQC mengganti tatweel+U+0654 dengan hamzah polos di 3:145 kata #20**. Bayna.co **200**; tombol mentah 6/13/12/27/24 = QAC 5/5, tanpa gabung apa pun.
- **Akar baru: SATU (m-ḥ-ṣ di 3:141). Total akar lab NAIK 537 → 538 (528 TERVALIDASI, 10 DRAF).** Rentang: 36 akar berkonten berbeda, 37 lema (m-w-t 2 lema: *mawt*/*māta*); lokus DRAF 5 (ʾ-l-h ×5). Komposisi: **52 berkonten (47 T + 5 D) + 29 fungsi + 1 nama diri = 82**. Verifikasi keberadaan: **35/36 akar HIT** pola eksak `| akar |` atas 616 berkas `.md` di `hidden_files`; 1 akar 0-hit (m-ḥ-ṣ) diverifikasi jalur 2/3 (pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat §4.7). **Nama diri: 1** (*muḥammadun* 3:144:2, PN tanpa akar; Bayna-r ḥ-m-d dicatat).
- **Ẓarf: TIDAK ADA saksi baru.** *walammā* 3:142:6 (CIRC + T, tanpa akar) = fungsi, **bukan saksi** (D-1509; preseden 2:246:44, 3:36:1, 3:52:1). *qabli* 3:143:6 dan *qablihi* 3:144:8 adalah kata benda genitif, bukan LOC — bukan lokus ẓarf. *bi-idhni* 3:145:7 (ʾ-dh-n) berkonten — **bukan** lokus *idh* ẓarf. **Tidak ada lokus *idh*/*wa-idh* pada rentang ini** — aturan maju D-1509/B5 (opsi b) tidak terpicu. Saksi bebas berikutnya tetap **99**.
- **Batas mushaf baru: DUA — halaman 68 (dibuka 3:141) dan rukuk 56 (dibuka 3:144).** 3:141–145 semua halaman 68; 3:141–143 rukuk 55, 3:144–145 rukuk 56; rubʿ 27 berlanjut (dibuka 3:133); juz 4, hizb 7 berlanjut (QC + AQC sepakat). Waqf kumulatif Tanzil s.d. 3:145 = 628 (ۖ199/ۗ167/ۚ222/ۙ6/ۘ4/ۛ4/۞26; delta ۗ+2, ۚ+3).
- **Lubang Bimas berlanjut (kedua puluh sembilan kalinya):** API 403 (34 byte, `{"code":403,"message":"Forbidden"}`), shell Angular 4.999 byte (ukuran sama persis dengan lubang ke-13 s.d. ke-28; 4.997 karakter). Terjemahan 2019, latin, catatan kaki, waqf 3:141–145 TIDAK TERSEDIA (kosong, bukan DRAF-dari-payload). Catatan kaki terakhir terverifikasi tetap no. 86 (3:13). Lubang kini 130 ayat (3:16–145).
- **Tafsir 5/5 HADIR — Mishbah 141–145 SEIMBANG PENUH untuk 142–145 (masing-masing blok sendiri).** Hamka 5/5 (total segmen 27.814 kar; komentar proper formula 26.885 kar; halaman 934–945), **Mishbah 5/5 hadir** — 141 memakai blok gabung AYAT 139-141 (norm 8.224 kar, bersama 139+140; KELOMPOK VIII), 142 blok sendiri (norm 2.545 kar), 143 blok sendiri (norm 2.216 kar), 144 blok sendiri (norm 6.406 kar), 145 blok sendiri (norm 6.166 kar), tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5. **Pola equran menghilangkan matn Arab MUNCUL rentang ini — di 3:145** (eq 0 vs sq 198 kar Arab; eq menggantinya dengan "..." + "(Ali 'Imran/3:145)" + artefak "¦"); 3:141–143 hanya selisih diakritik/tanda kutip; 3:144 norm-sama. **Pola ringkas–Mishbah (F-334): TEMUAN BARU — 9 8-gram bersama** (2 di 3:141, 1 di 3:144, 6 di 3:145) — **semuanya frasa terjemahan Kemenag atas ayat itu sendiri; DIADJUDIKASI koordinator 2026-12-01: BUKAN sinyal peminjaman (pengecualian kutipan terjemahan, D-4214); status F-334 TIDAK BERUBAH** (lihat §5.4). **Ringkas = Wajiz verbatim 5/5** (hanya artefak: 143/144 spasi sebelum koma di qurano; 145 "kepadany a" + gaya apostrof/kurung). **D-1472 kini 179/179 strong** (174+5).
- **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi** di 3:47–3:145 (TERBUKA) — "malaikat" (case-insensitive) = **3 hit baru rentang ini, ketiganya BUKAN tutup 3:47**: Hamka 3:144 ×1 ("Maka bukanlah dia malaikat, atau jin" — Muhammad manusia, bukan malaikat); Mishbah AYAT 145 ×2 ("malaikat maut" — pencabut nyawa atas izin Allah). Hit Mishbah blok 139–141 ×1 sudah tercatat di dossier 3:136–140 (pembahasan *syuhadāʾ* 3:140) — **bukan hit baru, jangan hitung ganda**. "Jibril" (case-insensitive) = **0 di semua tafsir rentang ini**.
- **Asbab baru — TIGA klaim formal baru.** Kesepuluh pola diterapkan + pembacaan manual konteks hit "sebab"/"turun". (1) **Jalalayn 3:143**: "Dan mengenai kekalahan itu turun ayat bahwa sebabnya ialah tatkala disebarkan berita bahwa Nabi saw. telah terbunuh sementara orang-orang munafik meneriakkan, 'Karena ia telah terbunuh maka kembalilah kalian kepada agama kalian!'" — klaim asbab formal baru untuk 3:143, **TAHAN DRAF**. (2) **Hamka 3:144** (pola "ayat ini turun" ×1): "Setelah beberapa tahun sesudah ayat ini turun, karena peperangan Uhud, memang Rasulullah s.a.w. wafat" — klaim asbab formal baru untuk 3:144 (atribusi turun kepada Uhud di dalam kalimat yang titik beratnya kronologis), **TAHAN DRAF**. (3) **Hamka 3:145**: "Ayat ini pada permulaan turunnya disebabkan oleh dua macam pejuang di peperangan Uhud itu" — klaim asbab formal baru untuk 3:145, **TAHAN DRAF**. Semua TAHAN DRAF sampai verifikasi dari sumber asbab primer (§11 C). Hit "turun" di Hamka 3:145 ×1 lain adalah substring "keturunan". Klaim kronologi nuzul baru: tidak ada yang terpisah (butir 3:144 di atas dicatat sebagai asbab dengan catatan kronologis — lihat §5.8).
- **Paralelisme: D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Tidak ada ayat-identik baru (kelima ayat grup ukuran 1). Tautan terkuat: 3:142 ≡ 2:214 (*am ḥasib'tum an tadkhulū l-jannata* 3/3) dan 9:16 (*alladhīna jāhadū minkum* 2/2); 3:143 ≡ 2:50/2:55 (*wa-antum tanẓurūna* 3/3); 3:144 ≡ 5:75 (*rasūlun qad khalat min qablihi* 2/2; *illā rasūlun* 2/2) dan 2:143 (*yanqalib ʿalā ʿaqibayhi* 2/2); 3:145 ≡ 10:100 (*wamā kāna linafsin an tamūta* 2/2) dan 42:20 (*nu'tihi min'hā* 3/3). Frasa unik (1/1) rentang ini: **86** — 2-kata 36 + 3-kata 50 (3:141 = 6, 3:142 = 5, 3:143 = 16, 3:144 = 35, 3:145 = 24).
- **73 butir DRAF baru D-4229–D-4301** (§7 sekuensial).

## §1 — Metadata

| Butir | Isi |
|---|---|
| Rentang | QS 3:141–145 (5 ayat) |
| Juz | Juz 4 (dibuka 3:93; s.d. 3:145 = 825 token) |
| Token | 82 (6/13/12/27/24) |
| Kumulatif Surah 3 | 2.402 (2.320 s.d. 3:140 + 82) |
| Kumulatif Juz 4 | 825 (743 s.d. 3:140 + 82) |
| Total lab | 8.518 token + 29 kata Fatihah (8.436 + 82) |
| Akar lab | **538 (528 TERVALIDASI, 10 DRAF)** — NAIK dari 537 (1 akar baru) |
| Akar rentang | 36 berbeda, 37 lema (m-w-t 2 lema: *mawt*/*māta*) |
| Lokus DRAF | 5 (ʾ-l-h ×5) |
| Nama diri | 1 (*muḥammadun* 3:144:2) |
| Saksi ẓarf baru | **0 — *walammā* 3:142:6 = fungsi, bukan saksi (D-1509); bukan *idh*/*wa-idh* (D-1509 tidak terpicu); saksi bebas berikutnya tetap 99** |
| Halaman mushaf | **68 (BARU; dibuka 3:141)** — 3:141–145 semua halaman 68 |
| Rukuk | **56 (BARU; dibuka 3:144)** — 3:141–143 rukuk 55, 3:144–145 rukuk 56 |
| Rubʿ / hizb | 27 (berlanjut; dibuka 3:133); hizb 7 |
| Catatan kaki terakhir terverifikasi | no. 86 (3:13) |
| Bimas | GAGAL ke-29 (403 + shell Angular 4.999 byte) — 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Tafsir | Hamka 5/5, **Mishbah 5/5 hadir (141 blok gabung 139–141; 142/143/144/145 masing-masing blok sendiri — SEIMBANG penuh untuk 142–145)**, tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5 |
| F-334 | **TEMUAN BARU: 9 8-gram bersama** (2 di 3:141, 1 di 3:144, 6 di 3:145) — semuanya frasa terjemahan Kemenag atas ayat itu sendiri; pengecualian kutipan terjemahan diterapkan; status TIDAK BERUBAH (DIADJUDIKASI koordinator); 3:142–143 tetap 0 |
| D-1472 | **179/179 strong** (174+5) |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah); tidak ada ayat-identik baru |
| Nomor D berikutnya | D-4302 |

## §2 — Standar edisi

Sama seperti dossier 3:136–140 dan seluruh seri Ali 'Imran (standar-korpus.md): teks Arab dari berkas Tanzil Uthmani v1.1 yang diunduh (SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — terverifikasi cocok sesi ini); morfologi QAC Leeds `wordmorphology.jsp` disilang Quran.com API v4 dan Bayna.co; terjemahan Kemenag 2019 dari bacaan langsung Bimas (GAGAL — lubang ke-29, lihat §3.4); Inggris Saheeh International (Quran.com resource 20); transliterasi SKB 1987; tafsir Hamka/Quraish Shihab/Kemenag diringkas kata-kata sendiri; **uraian kosong TIDAK BOLEH diisi dari tafsir lain**; qiraat selain Hafs seluruhnya DRAF; rasm Utsmani lapis utama, imla'i belum diputuskan; klasifikasi ẓarf per lokus dari halaman morfologi QAC; definisi token = token QAC; tanda waqf mandiri bukan token (D-62); **semua nomor lokus memakai penomoran kata QAC, BUKAN penomoran spasi-mentah**. Putusan validasi 2026-12-01 (standar-korpus.md §11) dipatuhi: A1 ʾ-l-h TAHAN DRAF (5 lokus pada rentang ini tetap DRAF, tidak diputus); A2 n-w-s TAHAN DRAF (tidak ada lokus n-w-s pada rentang ini); A11 cakupan ṣ-l-w (DRAF hanya lema *aṣ-ṣalāh* — tidak ada lokus ṣ-l-w pada rentang ini, tidak terpicu); B1 D-48 tetap KONFLIK; B2 tolak konsolidasi saksi ʿinda (diterapkan sebagai prinsip per-lokus — tidak ada lokus ẓarf baru pada rentang ini; lihat §4.5); B3 terima n-d-y untuk 2:171:12 (tidak ada lokus *nidāʾ* pada rentang ini); B4 *kullamā* TAHAN DRAF untuk 2:87:17/2:100:1 (tidak ada lokus *kullamā* pada rentang ini); B5 D-1509 TAHAN DRAF (tidak ada lokus *idh*/*wa-idh* pada rentang ini — aturan maju opsi b tidak terpicu — lihat §4.5); C semua asbab TAHAN DRAF sampai verifikasi primer (TIGA klaim asbab baru pada rentang ini — Jalalayn 3:143, Hamka 3:144, Hamka 3:145 — dicatat dan DITAHAN, lihat §5.8); F4 penilaian koordinator Juz 3 diterima, klausul f-ʾ-y MOOT (tidak ada lokus f-ʾ-y pada rentang ini); F5 F-334 DITERIMA sebagai temuan lab (temuan baru 9 8-gram dicatat dengan nomor D sendiri dan DIADJUDIKASI koordinator 2026-12-01: BUKAN sinyal peminjaman — pengecualian kutipan terjemahan; status F-334 TIDAK BERUBAH, lihat §5.4); E8 ujaran malaikat 3:47 tetap TERBUKA. **Muqaddimah Juz 4 (10.644 kar) sudah tercatat di dossier 3:91–95** (standar-korpus.md §11, catatan koordinator — cetakan Al-Azhar memulai Juz 4 pada 3:92, mushaf standar pada 3:93) — **dirujuk ulang di sini (§5.1.2), jangan hitung ganda**. **Metode yang berlaku:** strong-normalizer D-1472 kupas "?", ’/', ".", '"', "!" di ujung (berulang, bersama spasi); pemeriksaan E8 case-insensitive ("malaikat" DAN "Malaikat"). **Makna lema-lemma dari 7 akar baru 3:101–105 (ʿ-ṣ-m, ḥ-b-l, ṣ-b-ḥ, sh-f-w, ḥ-f-r, n-q-dh, n-k-r) belum diputus** — tidak satu pun muncul pada rentang ini, tidak terpicu. **Metode yang berlaku (diputuskan koordinator 2026-12-01): set pola pencarian asbab = 10 frasa** — "asbab", "sebab turun", "turun berkenaan dengan", "diturunkanlah ayat ini", "turunnya ayat", "sebab", "diturunkan", "turunlah ayat", "ayat ini turun", "turun ketika". Kesepuluh pola diterapkan pada rentang ini (§5.8); hit baru tetap diadjudikasi manual. Narasi implisit tanpa frasa "turun" dicatat sebagai narasi nuzul implisit, bukan klaim asbab formal; klaim kronologi ("mula-mula/pertama diturunkan tentang ...") dicatat sebagai klaim kronologi nuzul, TAHAN DRAF sampai verifikasi dari sumber tartīb al-nuzūl. **Pengecualian kutipan terjemahan F-334 (adjudikasi koordinator D-4214, dossier 3:136–140):** 8-gram bersama yang merupakan frasa terjemahan Kemenag atas ayat itu sendiri (kutipan/render ayat yang dipakai kedua tafsir) BUKAN sinyal peminjaman — dicatat dengan nomor D sendiri sebagai catatan metode, status F-334 TIDAK BERUBAH.

## §3 — Teks dan terjemahan

### §3.1 — Teks Arab (Tanzil, verbatim) dan hitungan token

Berkas Tanzil `hidden_files/tanzil/quran-uthmani-txt2.txt` terverifikasi SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (cocok) sebelum ekstraksi. Teks di bawah ini diekstrak programatis dari berkas itu, bukan disalin dari web.

**3:141** — وَلِيُمَحِّصَ ٱللَّهُ ٱلَّذِينَ ءَامَنُوا۟ وَيَمْحَقَ ٱلْكَٰفِرِينَ

**3:142** — أَمْ حَسِبْتُمْ أَن تَدْخُلُوا۟ ٱلْجَنَّةَ وَلَمَّا يَعْلَمِ ٱللَّهُ ٱلَّذِينَ جَٰهَدُوا۟ مِنكُمْ وَيَعْلَمَ ٱلصَّٰبِرِينَ

**3:143** — وَلَقَدْ كُنتُمْ تَمَنَّوْنَ ٱلْمَوْتَ مِن قَبْلِ أَن تَلْقَوْهُ فَقَدْ رَأَيْتُمُوهُ وَأَنتُمْ تَنظُرُونَ

**3:144** — وَمَا مُحَمَّدٌ إِلَّا رَسُولٌ قَدْ خَلَتْ مِن قَبْلِهِ ٱلرُّسُلُ ۚ أَفَإِي۟ن مَّاتَ أَوْ قُتِلَ ٱنقَلَبْتُمْ عَلَىٰٓ أَعْقَٰبِكُمْ ۚ وَمَن يَنقَلِبْ عَلَىٰ عَقِبَيْهِ فَلَن يَضُرَّ ٱللَّهَ شَيْـًٔا ۗ وَسَيَجْزِى ٱللَّهُ ٱلشَّٰكِرِينَ

**3:145** — وَمَا كَانَ لِنَفْسٍ أَن تَمُوتَ إِلَّا بِإِذْنِ ٱللَّهِ كِتَٰبًا مُّؤَجَّلًا ۗ وَمَن يُرِدْ ثَوَابَ ٱلدُّنْيَا نُؤْتِهِۦ مِنْهَا وَمَن يُرِدْ ثَوَابَ ٱلْـَٔاخِرَةِ نُؤْتِهِۦ مِنْهَا ۚ وَسَنَجْزِى ٱلشَّٰكِرِينَ

| Ayat | Token | Karakter | Byte | SHA-256 |
|---|---|---|---|---|
| 3:141 | 6 | 67 | 129 | `98ab59865ba01d38a79facd31fb59ecac2ad08965f10102d3f442d3ab37534d3` |
| 3:142 | 13 | 122 | 232 | `116d7e870b95a03a5435482930fc82854732ad8feeb8776d0eeca522387acea8` |
| 3:143 | 12 | 106 | 201 | `6ea0f43eac55e390cc27803572af5b93f3c0c37f7e63e27a6ecb6f23cfedde3c` |
| 3:144 | 27 | 234 | 439 | `fbc125ecefb9ebf030a13df01335a548004aeb204b2b4c84e4bd4f37bd0b2fff` |
| 3:145 | 24 | 210 | 395 | `f06e1c91e52696255a77268f5c263559a376a12a50db5ad6baf0a59c73864564` |

**Total rentang: 82 token** (6 + 13 + 12 + 27 + 24). **Kumulatif Surah 3 s.d. 3:145 = 2.402 token** (2.320 s.d. 3:140 + 82). **Kumulatif Juz 4 s.d. 3:145 = 825 token** (743 s.d. 3:140 + 82). **Total lab = 8.518 token + 29 kata Fatihah** (8.436 + 82). 3:144 ayat terpanjang rentang ini (27 token, 234 kar); 3:141 ayat terpendek rentang ini (6 token, 67 kar). Tanda mandiri rentang ini: 3:141 — (tidak ada), 3:142 — (tidak ada), 3:143 — (tidak ada), 3:144 — ۚ×1 (sesudah kata QAC #9), ۚ×1 (sesudah kata QAC #16), ۗ×1 (sesudah kata QAC #24), 3:145 — ۗ×1 (sesudah kata QAC #10), ۚ×1 (sesudah kata QAC #22) — total 5 tanda mandiri.

| Ayat | QAC | Token spasi mentah Tanzil | Tanda mandiri (bukan token) | Selisih QAC vs naif |
|---|---|---|---|---|
| 3:141 | 6 | 6 | 0 | 0 |
| 3:142 | 13 | 13 | 0 | 0 |
| 3:143 | 12 | 12 | 0 | 0 |
| 3:144 | 27 | 30 | 3 (ۚ×2, ۗ×1) | 0 |
| 3:145 | 24 | 26 | 2 (ۗ×1, ۚ×1) | 0 |
| **Total** | **82** | **87** | **5** | **0** |

Selisih token spasi mentah (87) vs QAC (82) = 5, sepenuhnya dijelaskan 5 tanda mandiri. QAC = kata berjenis `word` pada array `words` Quran.com API v4 (6/13/12/27/24 — kata berjenis `end` di akhir tiap ayat dikeluarkan, konvensi yang sama seperti rentang sebelumnya); Bayna.co (tombol mentah 6/13/12/27/24 = QAC 5/5 — lihat §3.8; tidak ada senyawa yang perlu digabung). Hitung naif atas seluruh Surah 3 s.d. 3:145: 2.544 token spasi − 138 tanda mandiri − 4 kata basmalah 3:1 (D-2086) = **2.402** — cocok dengan kumulatif (dihitung ulang sesi ini dari berkas Tanzil).

### §3.2 — Syaddah, tatweel, dan codepoint khusus (Tanzil)

**Syaddah 23; dagger-alif 9; waslah 17; maddah 1; sukun bundar U+06DF 4; hamzah-di-atas U+0654 2; tatweel 2; U+06E2 0; U+06E6 2; U+06E5 0; U+06E7 0; U+06ED 0; tanwin fathatan 3, dammatan 2, kasratan 1; sukun U+0652 44.** Per ayat (nomor kata = penomoran QAC — diverifikasi programatis dari berkas Tanzil, `analisis-teks-3-141-145-posisi.json`):

- **3:141** — syaddah 3 (kata QAC #1, #2, #3), dagger 1 (kata #6 `l-kāfirīna`), waslah 3 (kata #2, #3, #6), sukun 2 (kata #5, #6), **U+06DF 1 (kata #4 `āmanū`)**.
- **3:142** — syaddah 5 (kata #5, #6, #8, #9, #13), dagger 2 (kata #10 `jāhadū`, #13 `l-ṣābirīna`), waslah 4 (kata #5, #8, #9, #13), sukun 8 (kata #1, #2 ×2, #4, #5, #7, #11, #12), **U+06DF 2 (kata #4 `tadkhulū`, kata #10 `jāhadū`)**.
- **3:143** — syaddah 1 (kata #3 `tamannawna`), waslah 1 (kata #4 `l-mawta`), sukun 11 (kata #1, #2, #3, #4 ×2, #6, #8 ×2, #9, #10, #11).
- **3:144** — syaddah 8 (kata #2, #3, #9, #11, #22, #23, #26, #27), dagger 4 (kata #15 `ʿalā`, #16 `aʿqābikum`, #19 `ʿalā`, #27 `l-shākirīna`), waslah 5 (kata #9, #14, #23, #26, #27), maddah 1 (kata #15 `ʿalā`), sukun 12 (kata #5, #6, #8, #12, #14 ×2, #16 ×2, #18, #20, #24, #25), **U+06DF 1 (kata #10 `afa-in`)**, **U+0654 1 (kata #24 `shayʾan`)**, **tatweel 1 (kata #24 `shayʾan`)**, fathatan 1 (kata #24), dammatan 2 (kata #2 `muḥammadun`, #4 `rasūlun`).
- **3:145** — syaddah 6 (kata #6, #8, #10 ×2, #14, #24), dagger 2 (kata #9 `kitāban`, #24 `l-shākirīna`), waslah 4 (kata #8, #14, #20, #24), sukun 11 (kata #3, #7, #12, #14, #15, #16, #18, #20, #21, #22, #23), **U+0654 1 (kata #20 `l-ākhirati`)**, **tatweel 1 (kata #20 `l-ākhirati`)**, fathatan 2 (kata #9, #10), kasratan 1 (kata #3 `linafsin`), **U+06E6 2 (kata #15 `nuʾtihi`, kata #21 `nuʾtihi`)**.

**Tidak ada codepoint baru vs Surah 2** (himpunan codepoint rentang ini ⊆ himpunan Surah 2 — diverifikasi programatis atas seluruh 6.236 baris Tanzil). U+06D5 di teks Tanzil rentang ini = 0; **U+06D5 = 0 di seluruh berkas Tanzil** (dihitung ulang sesi ini). **Kumulatif Surah 3 s.d. 3:145: U+06E6 NAIK 20 → 22** (3:145 kata #15, #21); **U+0654 NAIK 24 → 26** (3:144 kata #24, 3:145 kata #20); **U+06E2 tetap 23; U+06E5 tetap 18; U+06E7 tetap 6; U+06ED tetap 1** (tidak satu pun yang berubah); **tatweel Tanzil Surah 3 NAIK 30 → 32** (3:144 kata #24 `shayʾan`, 3:145 kata #20 `l-ākhirati` — tatweel memang ada di dalam berkas Tanzil sendiri pada kedua kata ini, bukan tambahan QC/AQC). **Tatweel 2 di Tanzil rentang ini** (bandingkan §3.8: Quran.com menambah tatweel di atasnya di kata-kata lain).

### §3.3 — Transliterasi Latin Bimas — TIDAK TERSEDIA

Medan `latin` API Bimas untuk 3:141–145 **tidak dapat diperoleh sesi ini**: live re-fetch GAGAL (D-4235) dan tidak ada payload tersimpan untuk ayat-ayat ini. **Tidak ada latin yang dikutip di berkas ini.** Jangan isi dari Quran.com atau dari ingatan. Perlu pembacaan langsung ulang (live browser) seperti D-2106.

### §3.4 — Terjemahan Kemenag Edisi Penyempurnaan 2019 — TIDAK TERSEDIA

Medan `translation` API Bimas untuk 3:141–145 **tidak dapat diperoleh sesi ini** (alasan yang sama, D-4235). **Tidak ada terjemahan 2019 yang dikutip di berkas ini — baik verbatim maupun parafrasa.** Perbandingan redaksi §3.7 di bawah ini hanya memuat R33 dan pra-2019; kolom 2019 dikosongkan dengan sengaja dan ditandai TIDAK TERSEDIA. Perlu pembacaan langsung ulang (live browser).

### §3.5 — Catatan kaki Bimas — TIDAK DIKETAHUI

Apakah ada catatan kaki Kemenag di 3:141–145 **tidak diketahui sesi ini** (Bimas tidak terbaca; tidak ada payload). **Jangan tulis "tidak ada catatan kaki"** — itu klaim yang belum terverifikasi. Nomor catatan kaki terakhir yang terverifikasi tetap **no. 86 (3:13)**.

### §3.6 — Terjemahan Inggris — Saheeh International (Quran.com API v4, resource 20)

#### QS 3:141

And that Allāh may purify the believers [through trials] and destroy the disbelievers.

#### QS 3:142

Or do you think that you will enter Paradise while Allāh has not yet made evident those of you who fight in His cause and made evident those who are steadfast?

#### QS 3:143

And you had certainly wished for death [i.e., martyrdom] before you encountered it, and you have [now] seen it [before you] while you were looking on.

#### QS 3:144

Muḥammad is not but a messenger. [Other] messengers have passed on before him. So if he was to die or be killed, would you turn back on your heels [to unbelief]? And he who turns back on his heels will never harm Allāh at all; but Allāh will reward the grateful.

#### QS 3:145

And it is not [possible] for one to die except by permission of Allāh at a decree determined. And whoever desires the reward of this world - We will give him thereof; and whoever desires the reward of the Hereafter - We will give him thereof. And We will reward the grateful.

`<sup>` pada Saheeh: **0 di kelima ayat**. Petik ganda `"` Saheeh: **0 di kelima ayat**. U+00AD (soft hyphen) = 0 pada kelima Saheeh (diperiksa atas payload JSON mentah). Catatan: Saheeh 3:142 **berakhir dengan tanda tanya "?"** ("...those who are steadfast?"); Saheeh 3:145 memuat dua strip "-" di tengah kalimat ("this world - We will give him thereof; and whoever desires the reward of the Hereafter - We will give him thereof."); Saheeh 3:141/3:143/3:144/3:145 berakhir dengan titik ".".

### §3.7 — Perbandingan redaksi: 2019 (TIDAK TERSEDIA) vs Quran.com resource 33 vs pra-2019

Resource 33 (R33) adalah redaksi ketiga, bukan saksi 2019. Teks R33 diambil verbatim dari payload API Quran.com v4; pra-2019 dari AlQuranCloud edisi `id.indonesian`. **Kolom 2019 dikosongkan dengan sengaja (TIDAK TERSEDIA — D-4235).**

- **3:141** — 2019: TIDAK TERSEDIA. / R33: 'dan agar Allah membersihkan orang-orang yang beriman (dari dosa mereka) dan membinasakan orang-orang kafir.' / pra-2019: 'Dan agar Allah membersihkan orang-orang yang beriman (dari dosa mereka) dan membinasakan orang-orang yang kafir.'
- **3:142** — 2019: TIDAK TERSEDIA. / R33: 'Apakah kamu mengira bahwa kamu akan masuk surga, padahal belum nyata bagi Allah orang-orang yang berjihad<sup foot_note=135098>1</sup> di antara kamu, dan belum nyata orang-orang yang sabar.' / pra-2019: 'Apakah kamu mengira bahwa kamu akan masuk surga, padahal belum nyata bagi Allah orang-orang yang berjihad diantaramu dan belum nyata orang-orang yang sabar.'
- **3:143** — 2019: TIDAK TERSEDIA. / R33: 'Dan kamu benar-benar mengharapkan mati (syahid) sebelum kamu menghadapinya; maka (sekarang) kamu sungguh, telah melihatnya dan kamu menyaksikannya.' / pra-2019: 'Sesungguhnya kamu mengharapkan mati (syahid) sebelum kamu menghadapinya; (sekarang) sungguh kamu telah melihatnya dan kamu menyaksikannya.'
- **3:144** — 2019: TIDAK TERSEDIA. / R33: 'Dan Muhammad hanyalah seorang Rasul; sebelumnya telah berlalu beberapa Rasul.<sup foot_note=135099>1</sup> Apakah jika dia wafat atau dibunuh, kamu berbalik ke belakang (murtad)? Barang siapa berbalik ke belakang, maka ia tidak akan merugikan Allah sedikit pun. Allah akan memberi balasan kepada orang yang bersyukur.' / pra-2019: 'Muhammad itu tidak lain hanyalah seorang rasul, sungguh telah berlalu sebelumnya beberapa orang rasul. Apakah Jika dia wafat atau dibunuh kamu berbalik ke belakang (murtad)? Barangsiapa yang berbalik ke belakang, maka ia tidak dapat mendatangkan mudharat kepada Allah sedikitpun, dan Allah akan memberi balasan kepada orang-orang yang bersyukur.'
- **3:145** — 2019: TIDAK TERSEDIA. / R33: 'Dan setiap yang bernyawa tidak akan mati kecuali dengan izin Allah, sebagai ketetapan yang telah ditentukan waktunya. Barang siapa menghendaki pahala dunia, niscaya Kami berikan kepadanya pahala (dunia) itu, dan barang siapa menghendaki pahala akhirat, Kami berikan (pula) kepadanya pahala (akhirat) itu, dan Kami akan memberi balasan kepada orang-orang yang bersyukur.' / pra-2019: 'Sesuatu yang bernyawa tidak akan mati melainkan dengan izin Allah, sebagai ketetapan yang telah ditentukan waktunya. Barang siapa menghendaki pahala dunia, niscaya Kami berikan kepadanya pahala dunia itu, dan barang siapa menghendaki pahala akhirat, Kami berikan (pula) kepadanya pahala akhirat itu. Dan kami akan memberi balasan kepada orang-orang yang bersyukur.'

Penanda catatan kaki inline R33: **3:141 = 0, 3:142 = 1, 3:143 = 0, 3:144 = 1, 3:145 = 0**. Petik ganda `"` R33: **0 di kelima ayat**; pra-2019: **0 di kelima ayat**. U+00AD = 0 di semua teks R33 dan pra-2019 rentang ini (diperiksa dari JSON mentah — tidak perlu pembersihan). Catatan redaksi lain: R33 3:141 memakai huruf kecil "dan agar" di awal (pra-2019: "Dan agar"); R33 3:142 memakai "di antara kamu" (pra-2019: "diantaramu"); R33 3:143 memakai "Dan kamu benar-benar" + titik-koma + "maka (sekarang) kamu sungguh," (pra-2019: "Sesungguhnya kamu" + titik-koma + "(sekarang) sungguh kamu"); R33 3:144 memakai "Dan Muhammad hanyalah seorang Rasul; sebelumnya telah berlalu beberapa Rasul" + "Barang siapa" + "maka ia tidak akan merugikan Allah sedikit pun. Allah akan memberi balasan kepada orang yang bersyukur." (pra-2019: "Muhammad itu tidak lain hanyalah seorang rasul, sungguh telah berlalu sebelumnya beberapa orang rasul" + "Barangsiapa yang" + "maka ia tidak dapat mendatangkan mudharat kepada Allah sedikitpun, dan Allah akan memberi balasan kepada orang-orang yang bersyukur."; pra-2019 memakai "Apakah Jika" dengan J besar); R33 3:145 memakai "Dan setiap yang bernyawa tidak akan mati kecuali" + "pahala (dunia) itu" + "pahala (akhirat) itu, dan Kami" (pra-2019: "Sesuatu yang bernyawa tidak akan mati melainkan" + "pahala dunia itu" + "pahala akhirat itu. Dan kami").

### §3.8 — Quran.com API v4 dan Bayna.co

#### (a) Quran.com `text_uthmani` (teks Arab)

| Ayat | Tanzil (kar) | QC (kar) | Sama strict? | Tatweel QC di atas Tanzil | Catatan |
|---|---|---|---|---|---|
| 3:141 | 67 | 68 | TIDAK | kata #6 | 1 tatweel tambahan; QC total 1 vs Tanzil 0 |
| 3:142 | 122 | 124 | TIDAK | kata #10, #13 | 2 tatweel tambahan; QC total 2 vs Tanzil 0 |
| 3:143 | 106 | 106 | YA | — | identik |
| 3:144 | 234 | 236 | TIDAK | kata #16, #27 | 2 tatweel tambahan; QC total 2 vs Tanzil 1 |
| 3:145 | 210 | 212 | TIDAK | kata #9, #24 | 2 tatweel tambahan; QC total 2 vs Tanzil 1 |
| **Total** | **739** | **746** | **1/5 strict; 5/5 sesudah strip tatweel** | **7** | QC total tatweel 9 vs Tanzil 2 |

Perbandingan ketat (`strip tatweel`): 3:141 = 1 tatweel; 3:142 = 2 tatweel; 3:143 = 0; 3:144 = 2 tatweel; 3:145 = 2 tatweel. Seri Surah 3 hingga 3:145: 34/145 (33/140 + 1/5). Seluruh perbedaan QC vs Tanzil rentang ini adalah tatweel; selain itu byte-identik (diperiksa dari JSON mentah, kata-per-kata). Waqf Quran.com = Tanzil 5/5. `words` array `word` counts = QAC 6/13/12/27/24.

**Analisis tatweel Quran.com vs Tanzil (per kata, dari JSON mentah — `text_uthmani` tingkat ayat vs Tanzil):**

- **3:141** — QC tatweel 1 vs Tanzil 0 (tambahan 1: kata #6 `l-kāfirīna` QC `ٱلْكَـٰفِرِينَ` — tatweel 1×).
- **3:142** — QC tatweel 2 vs Tanzil 0 (tambahan 2: kata #10 `jāhadū` QC `جَـٰهَدُوا۟`, kata #13 `l-ṣābirīna` QC `ٱلصَّـٰبِرِينَ` — tatweel 1× masing-masing).
- **3:143** — QC tatweel 0 vs Tanzil 0 (strict-identik).
- **3:144** — QC tatweel 2 vs Tanzil 1 (tambahan 2: kata #16 `aʿqābikum` QC `أَعْقَـٰبِكُمْ`, kata #27 `l-shākirīna` QC `ٱلشَّـٰكِرِينَ` — tatweel 1× masing-masing; kata #24 `shayʾan` sudah bertatweel di Tanzil sendiri, QC tidak menambah).
- **3:145** — QC tatweel 2 vs Tanzil 1 (tambahan 2: kata #9 `kitāban` QC `كِتَـٰبًا`, kata #24 `l-shākirīna` QC `ٱلشَّـٰكِرِينَ` — tatweel 1× masing-masing; kata #20 `l-ākhirati` sudah bertatweel di Tanzil sendiri, QC tidak menambah).

**Pola:** semua 7 tatweel tambahan QC jatuh pada kata yang mengandung dagger-alif (U+0670) — konsisten dengan pola rentang-rentang sebelumnya (QC menyisipkan tatweel sebelum dagger-alif).

#### (b) AlQuranCloud `quran-uthmani` (teks Arab)

| Ayat | Sama strict? | Selisih vs Tanzil |
|---|---|---|
| 3:141 | YA | identik |
| 3:142 | YA | identik |
| 3:143 | YA | identik |
| 3:144 | TIDAK | **U+06ED ×2** (kata #4 `rasūlun` — U+06ED sesudah ḍammatan; kata #24 `shayʾan` — U+06ED sesudah fatḥatan) |
| 3:145 | TIDAK | **U+06ED ×2** (kata #9 `kitāban`, kata #10 `muʾajjalan` — U+06ED sesudah fatḥatan) **+ kata #20 `l-ākhirati`: AQC membuang tatweel + mengganti U+0654 dengan hamzah polos** (Tanzil `ٱلْـَٔاخِرَةِ` → AQC `ٱلْءَاخِرَةِ`) |

**AlQuranCloud `quran-uthmani` 3/5** (141, 142, 143 identik). Waqf AQC = Tanzil 5/5. **Pola AQC BARU rentang ini** — berbeda dengan pola U+06ED rentang 3:136–140 (8 tambahan, 7 sesudah ḍammatan + 1 sesudah fatḥatan): rentang ini **4 tambahan U+06ED, 3 sesudah fatḥatan + 1 sesudah ḍammatan**, ditambah **satu penggantian tatweel+U+0654 → hamzah polos** di 3:145 kata #20 (satu-satunya perbedaan AQC vs Tanzil yang bukan penambahan U+06ED — AQC justru MENGHAPUS dua codepoint Tanzil di kata itu).

#### (c) Bayna.co — 200

Tombol mentah: 3:141 = 6, 3:142 = 13, 3:143 = 12, 3:144 = 27, 3:145 = 24. **Tombol mentah = QAC 5/5 tanpa gabung apa pun** (tidak ada pemecahan senyawa *yā-* pada rentang ini; meta "6/13/12/27/24 words" = hitungan tombol mentah). **0 `data-r` mismatch vs QAC**; **1 Bayna-r pada lokus tanpa-akar QAC** (3:144:2 *muḥammadun*, Bayna-r ḥ-m-d — lihat §4.6). Waqf Bayna = Tanzil 5/5.

#### (d) Saheeh International — per ayat

| Ayat | Karakter | `<sup>` | Petik `"` | U+00AD |
|---|---|---|---|---|
| 3:141 | 86 | 0 | 0 | 0 |
| 3:142 | 159 | 0 | 0 | 0 |
| 3:143 | 150 | 0 | 0 | 0 |
| 3:144 | 262 | 0 | 0 | 0 |
| 3:145 | 275 | 0 | 0 | 0 |

#### (e) Quran.com resource 33 (R33) — per ayat

| Ayat | Karakter | `<sup>` | Petik `"` | U+00AD |
|---|---|---|---|---|
| 3:141 | 107 | 0 | 0 | 0 |
| 3:142 | 190 | 1 | 0 | 0 |
| 3:143 | 147 | 0 | 0 | 0 |
| 3:144 | 317 | 1 | 0 | 0 |
| 3:145 | 369 | 0 | 0 | 0 |

#### (f) Batas mushaf

| Batas | Ayat dibuka | Status rentang ini |
|---|---|---|
| Halaman | **68 (dibuka 3:141)** | **BARU** (QC `page_number` + AQC `page` sepakat: 68 untuk 3:141–145; rentang sebelumnya halaman 67) |
| Rukuk | **56 (dibuka 3:144)** | **BARU** (QC `ruku_number` + AQC `ruku` sepakat: 55 untuk 3:141–143, 56 untuk 3:144–145; rentang sebelumnya rukuk 55) |
| Rubʿ | 27 (dibuka 3:133) | berlanjut (QC `rub_el_hizb_number` + AQC `hizbQuarter` sepakat: 27 untuk 3:141–145) |
| Juz | 4 (dibuka 3:93) | berlanjut |
| Hizb | 7 | berlanjut |

**Waqf kumulatif Tanzil s.d. 3:145 = 628** (ۖ199/ۗ167/ۚ222/ۙ6/ۘ4/ۛ4/۞26; delta rentang ini ۗ+2, ۚ+3). **Surah 3 saja s.d. 3:145 = 138** (ۖ38/ۗ50/ۚ43/۞7).

## §4 — Morfologi dan anotasi

### §4.1 — Tabel morfologi

| Lokus | Kata | Morfologi (QAC) | Akar | Lema | Kelas | Catatan |
|---|---|---|---|---|---|---|
| 3:141:1 | waliyumaḥḥiṣa | m-ḥ-ṣ | m-ḥ-ṣ | yumaḥḥiṣu | berkonten (T) | **akar BARU** |
| 3:141:2 | l-lahu | ʾ-l-h | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:141:3 | alladhīna | REL | — | — | fungsi | |
| 3:141:4 | āmanū | ʾ-m-n | ʾ-m-n | āmana | berkonten (T) | |
| 3:141:5 | wayamḥaqa | m-ḥ-q | m-ḥ-q | maḥaqa | berkonten (T) | |
| 3:141:6 | l-kāfirīna | k-f-r | k-f-r | kāfir | berkonten (T) | |
| 3:142:1 | am | CONJ | — | — | fungsi | |
| 3:142:2 | ḥasib'tum | ḥ-s-b | ḥ-s-b | ḥasiba | berkonten (T) | |
| 3:142:3 | an | SUB | — | — | fungsi | |
| 3:142:4 | tadkhulū | d-kh-l | d-kh-l | dakhala | berkonten (T) | |
| 3:142:5 | l-janata | j-n-n | j-n-n | jannah | berkonten (T) | PN berakar → berkonten (lihat §4.6) |
| 3:142:6 | walammā | CIRC+T | — | — | fungsi | **bukan saksi ẓarf** (D-1509) — lihat §4.5 |
| 3:142:7 | yaʿlami | ʿ-l-m | ʿ-l-m | ʿalima | berkonten (T) | |
| 3:142:8 | l-lahu | ʾ-l-h | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:142:9 | alladhīna | REL | — | — | fungsi | |
| 3:142:10 | jāhadū | j-h-d | j-h-d | jāhada | berkonten (T) | |
| 3:142:11 | minkum | P+PRON | — | — | fungsi | |
| 3:142:12 | wayaʿlama | ʿ-l-m | ʿ-l-m | ʿalima | berkonten (T) | |
| 3:142:13 | l-ṣābirīna | ṣ-b-r | ṣ-b-r | ṣābir | berkonten (T) | |
| 3:143:1 | walaqad | REM+EMPH+CERT | — | — | fungsi | |
| 3:143:2 | kuntum | k-w-n | k-w-n | kāna | berkonten (T) | |
| 3:143:3 | tamannawna | m-n-y | m-n-y | tamannā | berkonten (T) | |
| 3:143:4 | l-mawta | m-w-t | m-w-t | mawt | berkonten (T) | lema 1 dari 2 (lihat §4.2) |
| 3:143:5 | min | P | — | — | fungsi | |
| 3:143:6 | qabli | q-b-l | q-b-l | qabl | berkonten (T) | kata benda (genitif), bukan label LOC — bukan saksi ẓarf |
| 3:143:7 | an | SUB | — | — | fungsi | |
| 3:143:8 | talqawhu | l-q-y | l-q-y | laqiya | berkonten (T) | |
| 3:143:9 | faqad | REM+CERT | — | — | fungsi | |
| 3:143:10 | ra-aytumūhu | r-ʾ-y | r-ʾ-y | raʾā | berkonten (T) | |
| 3:143:11 | wa-antum | CIRC+PRON | — | — | fungsi | |
| 3:143:12 | tanẓurūna | n-ẓ-r | n-ẓ-r | naẓara | berkonten (T) | |
| 3:144:1 | wamā | REM+NEG | — | — | fungsi | |
| 3:144:2 | muḥammadun | PN | — | — | **nama diri** | tanpa akar; Bayna-r ḥ-m-d (lihat §4.6) |
| 3:144:3 | illā | RES | — | — | fungsi | |
| 3:144:4 | rasūlun | r-s-l | r-s-l | rasūl | berkonten (T) | |
| 3:144:5 | qad | CERT | — | — | fungsi | |
| 3:144:6 | khalat | kh-l-w | kh-l-w | khalā | berkonten (T) | |
| 3:144:7 | min | P | — | — | fungsi | |
| 3:144:8 | qablihi | q-b-l | q-b-l | qabl | berkonten (T) | kata benda (genitif), bukan label LOC — bukan saksi ẓarf |
| 3:144:9 | l-rusulu | r-s-l | r-s-l | rasūl | berkonten (T) | |
| 3:144:10 | afa-in | INTG+SUP+COND | — | — | fungsi | |
| 3:144:11 | māta | m-w-t | m-w-t | māta | berkonten (T) | lema 2 dari 2 (lihat §4.2) |
| 3:144:12 | aw | CONJ | — | — | fungsi | |
| 3:144:13 | qutila | q-t-l | q-t-l | qatala | berkonten (T) | |
| 3:144:14 | inqalabtum | q-l-b | q-l-b | inqalaba | berkonten (T) | |
| 3:144:15 | ʿalā | P | — | — | fungsi | |
| 3:144:16 | aʿqābikum | ʿ-q-b | ʿ-q-b | ʿaqib | berkonten (T) | |
| 3:144:17 | waman | REM+COND | — | — | fungsi | |
| 3:144:18 | yanqalib | q-l-b | q-l-b | inqalaba | berkonten (T) | |
| 3:144:19 | ʿalā | P | — | — | fungsi | |
| 3:144:20 | ʿaqibayhi | ʿ-q-b | ʿ-q-b | ʿaqib | berkonten (T) | |
| 3:144:21 | falan | RSLT+NEG | — | — | fungsi | |
| 3:144:22 | yaḍurra | ḍ-r-r | ḍ-r-r | ḍarra | berkonten (T) | |
| 3:144:23 | l-laha | ʾ-l-h | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:144:24 | shayan | sh-y-ʾ | sh-y-ʾ | shayʾ | berkonten (T) | |
| 3:144:25 | wasayajzī | j-z-y | j-z-y | jazā | berkonten (T) | |
| 3:144:26 | l-lahu | ʾ-l-h | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:144:27 | l-shākirīna | sh-k-r | sh-k-r | shākir | berkonten (T) | |
| 3:145:1 | wamā | REM+NEG | — | — | fungsi | |
| 3:145:2 | kāna | k-w-n | k-w-n | kāna | berkonten (T) | |
| 3:145:3 | linafsin | n-f-s | n-f-s | nafs | berkonten (T) | |
| 3:145:4 | an | SUB | — | — | fungsi | |
| 3:145:5 | tamūta | m-w-t | m-w-t | māta | berkonten (T) | |
| 3:145:6 | illā | RES | — | — | fungsi | |
| 3:145:7 | bi-idh'ni | ʾ-dh-n | ʾ-dh-n | idhn | berkonten (T) | **bukan** lokus *idh* ẓarf — lihat §4.5 |
| 3:145:8 | l-lahi | ʾ-l-h | ʾ-l-h | Allāh | berkonten (**D**) | DRAF — A1 |
| 3:145:9 | kitāban | k-t-b | k-t-b | kitāb | berkonten (T) | |
| 3:145:10 | mu-ajjalan | ʾ-j-l | ʾ-j-l | ajal | berkonten (T) | |
| 3:145:11 | waman | REM+COND | — | — | fungsi | |
| 3:145:12 | yurid | r-w-d | r-w-d | arāda | berkonten (T) | |
| 3:145:13 | thawāba | th-w-b | th-w-b | thawāb | berkonten (T) | |
| 3:145:14 | l-dun'yā | d-n-w | d-n-w | dunyā | berkonten (T) | |
| 3:145:15 | nu'tihi | ʾ-t-y | ʾ-t-y | ātā | berkonten (T) | |
| 3:145:16 | min'hā | P+PRON | — | — | fungsi | |
| 3:145:17 | waman | CONJ+COND | — | — | fungsi | |
| 3:145:18 | yurid | r-w-d | r-w-d | arāda | berkonten (T) | |
| 3:145:19 | thawāba | th-w-b | th-w-b | thawāb | berkonten (T) | |
| 3:145:20 | l-ākhirati | ʾ-kh-r | ʾ-kh-r | ākhir | berkonten (T) | |
| 3:145:21 | nu'tihi | ʾ-t-y | ʾ-t-y | ātā | berkonten (T) | |
| 3:145:22 | min'hā | P+PRON | — | — | fungsi | |
| 3:145:23 | wasanajzī | j-z-y | j-z-y | jazā | berkonten (T) | |
| 3:145:24 | l-shākirīna | sh-k-r | sh-k-r | shākir | berkonten (T) | |

Transliterasi per lokus menurut QAC; transliterasi lengkap ada di `parse-qac-3-141-145.txt` dan `morph-rows-3-141-145.json`.

### §4.2 — Komposisi dan status

- **Total: 82 lokus = 52 berkonten + 29 fungsi + 1 nama diri.** Berkonten: 47 TERVALIDASI + 5 DRAF (ʾ-l-h ×5: 3:141:2, 3:142:8, 3:144:23, 3:144:26, 3:145:8). Per ayat: 3:141 — 5 berkonten (4 T + 1 D) + 1 fungsi; 3:142 — 8 berkonten (7 T + 1 D) + 5 fungsi; 3:143 — 7 berkonten (7 T) + 5 fungsi; 3:144 — 15 berkonten (13 T + 2 D) + 11 fungsi + 1 nama diri; 3:145 — 17 berkonten (16 T + 1 D) + 7 fungsi.
- **36 akar berkonten berbeda, 37 lema** — 1 akar berlema >1 pada rentang ini (m-w-t: *mawt* 3:143:4, *māta* 3:144:11, 3:145:5). Urutan kemunculan pertama: m-ḥ-ṣ *yumaḥḥiṣu* (BARU), ʾ-l-h *Allāh* (D), ʾ-m-n *āmana*, m-ḥ-q *maḥaqa*, k-f-r *kāfir*, ḥ-s-b *ḥasiba*, d-kh-l *dakhala*, j-n-n *jannah*, ʿ-l-m *ʿalima*, j-h-d *jāhada*, ṣ-b-r *ṣābir*, k-w-n *kāna*, m-n-y *tamannā*, m-w-t *mawt*, q-b-l *qabl*, l-q-y *laqiya*, r-ʾ-y *raʾā*, n-ẓ-r *naẓara*, r-s-l *rasūl*, kh-l-w *khalā*, q-t-l *qatala*, q-l-b *inqalaba*, ʿ-q-b *ʿaqib*, ḍ-r-r *ḍarra*, sh-y-ʾ *shayʾ*, j-z-y *jazā*, sh-k-r *shākir*, n-f-s *nafs*, ʾ-dh-n *idhn*, k-t-b *kitāb*, ʾ-j-l *ajal*, r-w-d *arāda*, th-w-b *thawāb*, d-n-w *dunyā*, ʾ-t-y *ātā*, ʾ-kh-r *ākhir*.
- **Nama diri: 1** pada rentang ini — *muḥammadun* 3:144:2 (PN tanpa akar).
- **Akar DRAF (5 lokus, 1 akar): ʾ-l-h ×5** — 3:141:2, 3:142:8, 3:144:23, 3:144:26, 3:145:8 (A1, TAHAN DRAF).

### §4.3 — Akar baru

**SATU akar baru pada rentang ini** (pola eksak `| akar |` atas 616 berkas `.md` di `hidden_files` = 0 hit; verifikasi jalur 2/3 — pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat §4.7):

| Akar | Lema | Lokus pertama | Jumlah kejadian di Tanzil | Bukti (QAC + Tanzil-wide) |
|---|---|---|---|---|
| m-ḥ-ṣ | yumaḥḥiṣu | 3:141:1 | 2 tulen | QAC-verif 3:154:68 tulen; FP 4:24:1 = ḥ-ṣ-n, 4:121:7 = ḥ-y-ṣ, 59:14:7 = ḥ-ṣ-n — lihat §4.7 |

**Total akar lab NAIK 537 → 538 (528 TERVALIDASI, 10 DRAF).** Daftar 10 DRAF lab TIDAK berubah. Akar baru diusulkan TERVALIDASI (§9 butir 1) — klasifikasi QAC di lokus pertama terverifikasi, dan klasifikasi Tanzil-wide kata-per-kata memakai morfologi QAC (lihat §4.7).

### §4.4 — Akar yang sudah ada

35 dari 36 akar rentang ini sudah ada di lab (pola eksak `| akar |` atas 616 berkas `.md` = ≥1 hit, tidak dihitung ulang): ʾ-l-h (101), ʾ-m-n (105), m-ḥ-q (2), k-f-r (88), ḥ-s-b (17), d-kh-l (13), j-n-n (13), ʿ-l-m (124), j-h-d (2), ṣ-b-r (15), k-w-n (99), m-n-y (7), m-w-t (34), q-b-l (48), l-q-y (17), r-ʾ-y (24), n-ẓ-r (21), r-s-l (40), kh-l-w (13), q-t-l (36), q-l-b (28), ʿ-q-b (10), ḍ-r-r (21), sh-y-ʾ (72), j-z-y (10), sh-k-r (15), n-f-s (57), ʾ-dh-n (17), k-t-b (78), ʾ-j-l (7), r-w-d (13), th-w-b (5), d-n-w (31), ʾ-t-y (75), ʾ-kh-r (52) — seluruhnya TERVALIDASI (kecuali ʾ-l-h — DRAF warisan). Hit terkecil yang HIT: j-h-d 2 dan m-ḥ-q 2 — keduanya pencatatan akar lab yang sah dari dossier-dossier Baqarah (j-h-d TERVALIDASI sesi 2:217–221, lokus 2:218:6; m-ḥ-q TERVALIDASI sesi 2:273–277, lokus 2:276:1), bukan akar baru; th-w-b 5.

### §4.5 — Saksi ẓarf: TIDAK ADA saksi baru — *walammā* bukan saksi; tidak ada lokus *idh*/*wa-idh*

| Lokus | Bentuk | Label QAC | Akar | Perlakuan |
|---|---|---|---|---|
| 3:142:6 | *walammā* | CIRC + T (time adverb) | — (tanpa akar) | **fungsi, BUKAN saksi** (D-1509) |
| 3:143:6 | *qabli* | N (genitif) | q-b-l | kata benda, bukan LOC — bukan lokus ẓarf |
| 3:144:8 | *qablihi* | N (genitif) | q-b-l | kata benda, bukan LOC — bukan lokus ẓarf |
| 3:145:7 | *bi-idhni* | P + N | ʾ-dh-n | berkonten (*idhn* = izin) — **bukan** lokus *idh* ẓarf |

**Alasan:** *walammā* 3:142:6 dilabel QAC CIRC + T (time adverb, tanpa akar → fungsi). Preseden lab yang konsisten: *lammā* dinyatakan "bukan saksi" (D-1509, praktik 2:242–246); *falammā* 3:36:1 dan 3:52:1 bukan saksi; *walammā* 2:101:1 tanpa akar → fungsi. *walammā* adalah partikel subordinasi waktu, bukan kata ẓarf penuh (kontras: *hunālika* 3:38:1 = saksi 79, kata ẓarf penuh). **Tidak ada lokus *idh*/*wa-idh* pada rentang ini** — aturan maju D-1509/B5 (opsi b — lokus *idh* murni berikutnya melekat pada saksi 74; *wa-idh* tetap tanpa nomor) **tidak terpicu**. **Saksi bebas berikutnya tetap 99.** *bi-idhni* 3:145:7 adalah kata *idhn* (izin, akar ʾ-dh-n) dengan preposisi *bi-* — bukan kata ẓarf *idh*; tidak dihitung sebagai lokus *idh*.

### §4.6 — Catatan akar dan nama diri

- **Bayna-r pada lokus QAC-tanpa-akar ×1** (D-4257). Bayna.co memberi `data-r='حمد'` (ḥ-m-d) pada *muḥammadun* 3:144:2, sedangkan QAC tidak memberi akar (PN tanpa akar). Standar lab adalah morfologi QAC Leeds (`wordmorphology.jsp`); *muḥammadun* tetap **nama diri** tanpa akar, dan Bayna-r ḥ-m-d dicatat sebagai perbedaan analisis — lihat §9 butir 11.
- **ʾ-l-h — lima lokus DRAF** (3:141:2, 3:142:8, 3:144:23, 3:144:26, 3:145:8) — TAHAN DRAF sesuai A1 (D-4249).
- **j-n-n 3:142:5 — PN berakar → berkonten** (D-4259). QAC melabel *l-jannata* "feminine proper noun → Paradise" dengan akar j-n-n. Mengikuti konvensi lab (nama diri = tanpa akar; PN berakar seperti *Allāh* dihitung berkonten), *l-jannata* dihitung **berkonten (TERVALIDASI)**, bukan nama diri.
- **m-w-t — dua lema** (D-4251): *mawt* (nomina, 3:143:4) dan *māta* (verba, 3:144:11, 3:145:5) — satu akar, dua lema.
- **r-s-l, q-l-b, ʿ-q-b, ʿ-l-m, k-w-n, r-w-d, th-w-b, ʾ-t-y, j-z-y, sh-k-r — dua lokus, satu lema masing-masing** (D-4260): *rasūl* (3:144:4, 3:144:9), *inqalaba* (3:144:14, 3:144:18), *ʿaqib* (3:144:16, 3:144:20), *ʿalima* (3:142:7, 3:142:12), *kāna* (3:143:2, 3:145:2), *arāda* (3:145:12, 3:145:18), *thawāb* (3:145:13, 3:145:19), *ātā* (3:145:15, 3:145:21), *jazā* (3:144:25, 3:145:23), *shākir* (3:144:27, 3:145:24).
- **Bayna.co: tombol mentah = QAC 5/5 tanpa gabung** — tidak ada senyawa *yā-* pada rentang ini; **0 mismatch** Bayna vs QAC.

### §4.7 — Verifikasi akar baru

Metode: **verifikasi jalur 2/3** (pencarian bebas + klasifikasi kata-per-kata Tanzil-wide — lihat `verifikasi-akar-baru-3-141-145.py` / `.txt`). Peta karakter-karakter akar (setelah normalisasi *alif*/*hamzah*/*tāʾ marbūṭah* dan strip diacritics) digunakan untuk menghitung kandidat; tiap kandidat diklasifikasi **tulen/FP** dari morfologi QAC (bukan dari heuristik huruf). Klasifikasi QAC atas lokus-lokus di luar rentang ini diverifikasi langsung dari halaman `wordmorphology.jsp` (`qac-verif-akar-3-141-145/`):

- **m-ḥ-ṣ** — *waliyumaḥḥiṣa* 3:141:1; **18 kandidat subsekuens**. Tulen terverifikasi QAC = m-ḥ-ṣ: 3:141:1 (rentang ini) dan **3:154:68 *waliyumaḥḥiṣa*** (QAC = m-ḥ-ṣ, diverifikasi langsung). FP terverifikasi: **4:24:1 *wa-l-muḥṣanātu* — QAC = ḥ-ṣ-n** (bukan m-ḥ-ṣ); **4:121:7 *maḥīṣan* — QAC = ḥ-y-ṣ** (bukan m-ḥ-ṣ); **59:14:7 *muḥaṣṣanatin* — QAC = ḥ-ṣ-n** (bukan m-ḥ-ṣ). Sisa 13 kandidat adalah bentuk-bentuk *muḥṣanāt/muḥṣinīn* (ḥ-ṣ-n) dan *maḥīṣ* (ḥ-y-ṣ) yang sama polanya — seluruhnya FP kelas yang sama (subsekuens م-ح-ص dari prefiks *mu-* + akar ḥ-ṣ-n, atau dari *maḥīṣ* ḥ-y-ṣ).

**QAC 82/82 halaman morfologi berhasil di-fetch tanpa kekurangan** (lengkap tanpa head/tokenline hilang — D-4258). **Bayna.co: 0 `data-r` mismatch vs QAC**; **1 Bayna-r pada lokus tanpa-akar QAC** (3:144:2, lihat §4.6) (D-4257).

### §4.8 — Terjemahan lema (DIKUNCI koordinator 2026-12-01)

| Akar | Lema | Terjemahan |
|---|---|---|
| m-ḥ-ṣ | yumaḥḥiṣu | membersihkan / menyaring (dengan ujian) |

Terjemahan lema di atas **DIKUNCI koordinator 2026-12-01** (D-4262). Dasar usulan: R33 3:141 "agar Allah membersihkan orang-orang yang beriman (dari dosa mereka)"; Saheeh "purify the believers [through trials]"; Jalalayn "menyucikan ... membersihkan mereka dari dosa dengan musibah"; Hamka "disaring ... pembeda antara yang kuat iman dan yang lemah".

## §5 — Tafsir

### §5.1 — Hamka (Tafsir Al-Azhar), 5/5

#### §5.1.1 — Batas segmen dan ukuran

| Ayat | Offset norm (hamka02.txt) | Panjang segmen | Ekor kutipan | Komentar proper (formula) | Halaman (inferensi DRAF) |
|---|---|---|---|---|---|
| 3:141 | 625368–632004 | 6.635 kar | 203 kar | 6.372 kar | 934–937 |
| 3:142 | 632004–635055 | 3.050 kar | 171 kar | 2.860 kar | 937–938 |
| 3:143 | 635055–636980 | 1.924 kar | 92 kar | 1.798 kar | 938–939 |
| 3:144 | 636980–643927 | 6.946 kar | 90 kar | 6.803 kar | 939–941 |
| 3:145 | 643927–653187 | 9.259 kar | 105 kar | 9.052 kar | 941–945 |
| **Total** | | **27.814 kar** | **661 kar** | **26.885 kar** | |

Header halaman dalam segmen: 268 kar (10 penanda halaman: "Surat Ali Imran (Ayat 141) 935" 30 kar, "Surat Ali Imran (Ayat 142) 937" 30 kar, "938 Tafsir Al-Azhar" 19 kar, "Surat Ali Imran (Ayat 143-144) 939" 34 kar, "940 Tafsir Al-Azhar" 19 kar, "Surat Ali Imran (Ayat 144-145) 941" 34 kar, "942 Tafsir Al-Azhar" 19 kar, "Surat Ali Imran (Ayat 145) 943" 30 kar, "944 Tafsir Al-Azhar" 19 kar, "Surat Ali Imran (Ayat 146-148) 945" 34 kar). Arab chars = 0 di kelima segmen (diperiksa programatis). Penanda batas segmen: `(ayat 141)` di 625368, `(ayat 142)` di 632004, `(ayat 143)` di 635055, `(pangkal ayat 144)` di 636980, `(pangkal ayat 145)` di 643927, `(pangkal ayat 146)` di 653187. **Tidak ada penanda `(pangkal ayat 141)`, `(pangkal ayat 142)`, `(pangkal ayat 143)`, `(ayat 144)`, `(ayat 145)`, `(ayat 146)` di wilayah ini.** **`(pangkal ayat 141)` = 1 di SELURUH `hamka02.txt`** — di norm 2053534, kutipan silang QS 4:141 di pembahasan lain ("(Mereka itu ialah) orang-orang yang menunggu-nunggu (perobahan) atas kamu." (pangkal ayat 141)) — **bukan penanda segmen Ali 'Imran** (D-4273). **Penanda halaman 901 = 0 di SELURUH berkas** (D-3902/D-3903 tetap TERBUKA). Halaman pada rentang ini 934–945 (penanda 934 di norm 623348 di dalam segmen 140; penanda 945 di norm 652956 di dalam segmen 145). Inferensi halaman per ayat di atas adalah DRAF (dari posisi penanda halaman dalam teks): segmen 141 dimulai di halaman 934 (marker 935 muncul 992 kar sesudah awal segmen) dan mencapai 937; segmen 142 dimulai di 937 (marker 937 muncul sebelum awal segmen 142) dan mencapai 938; segmen 143 dimulai di 938 dan mencapai 939; segmen 144 dimulai di 939 dan mencapai 941; segmen 145 dimulai di 941 dan mencapai 945.

**Caveat segmen 141 (D-4268):** angka proper formula 6.372 kar untuk 3:141 **melebih-lebihkan komentar atas 141 sendiri**. Segmen 141 memuat blok kutip tengah sepanjang **2.661 kar** (norm 629342–632004) berisi terjemahan ayat 142–148 yang dicetak bersama (dengan derau OCR berat, diawali "936 (142) (143) (144) (145) (146) Tafsir Al-Azhar (Juzu' 4)") — bukan komentar atas 141. Komentar 141 yang sebenarnya ≈ **3.944 kar** (3.974 kar sebelum blok kutip tengah, dikurangi marker halaman 935 30 kar). Ekor kutipan 203 kar (kutipan 3:142) adalah ujung blok kutip tengah itu.

**Anomali segmen 142 (D-4269):** di tengah segmen 142 tercetak "Ayat 148 ini membuktikan, bahwasanya syurga yang begitu tinggi..." — nomor "148" tidak cocok dengan konteks (segmen 142 membahas ayat 142); kemungkinan salah cetak/OCR untuk "Ayat 142" (atau "Ayat ini"). Dicatat sebagai anomali, tidak diputus.

#### §5.1.2 — Muqaddimah Juz 4

Muqaddimah Juz 4 (10.644 kar) sudah tercatat di dossier 3:91–95 — **dirujuk ulang di sini, jangan hitung ganda**.

#### §5.1.3 — Ringkasan isi (kata-kata sendiri)

**3:141 (komentar murni ≈ 3.944 kar).** Dengan ayat ini bertambah kecil kekecewaan, kelemahan semangat dan dukacita yang menyerang hati mereka. Program Tuhan tetap berjalan: orang beriman akan terus disaring oleh kejadian-kejadian yang akan datang, dan orang-orang kafir akan tetap disapu habis — artinya faham kekafiran tidak akan berganti lagi, meskipun orang-orangnya masih hidup; kekafiran tidak akan dapat mengalahkan kebenaran; kenaikannya hanya hendak mencapai puncak, lalu di puncak itu dia runtuh dan hancur-lebur. Perjalanan ini masih berujung, belum selesai hingga Uhud saja. Uhud yang membawa kerugian besar itu adalah suatu saringan, pembeda antara yang kuat iman dan yang lemah, dan pengalaman mahal yang dibayar dengan 70 jiwa syuhada tetapi menjadi pengajaran yang amat tinggi nilainya. Orang munafik mungkin mundur lantaran percobaan ini, tetapi orang mukmin yang tinggal di sekeliling Nabi menjadi lebih pekat hatinya dan tidak akan mau tertimpa keadaan serupa sampai dua kali. Orang yang berjuang hanya mengharapkan harta rampasan (ghanimah), lantaran teguran ayat yang keras ini, dapat meninjau diri: kalau memang berjuang karena menuntut harta, mereka akan mundur dengan sendirinya; tetapi siapa yang telah insaf akan kekalahan, mulai saat itu akan segera bertaubat dan memperbaiki pendirian. Pada perjuangan-perjuangan selanjutnya sesudah Uhud, berpuluh kali telah perang, bahkan sampai berperang dengan tentara kerajaan besar, Romawi dan Persia; tentara Islam telah menjadi tentara yang kuat dan ditakuti, karena intinya ialah kaum beriman yang telah disaring oleh pengalaman. Adapun Allah akan menyapu habis orang-orang kafir, yaitu menyapu habis kekuatan mereka sehingga akhirnya mereka pasti tunduk. Kemenangan mereka di Uhud menyebabkan mereka pada mulanya menjadi sombong; lantaran sombong mereka jadi lalai; keberanian mereka kian lama kian habis, sebab tidak terang kebenaran apa yang mereka pertahankan. Kemenangan Uhud yang bagi hati kecil mereka tidak memuaskan — karena tidak seimbang dengan kekalahan di Badar — menjadi permulaan langkah menurun bagi mereka: sejak itu, baik pengepungan atas Madinah dalam peperangan al-Ahzab, perjanjian Hudaibiyah, pemungkiran janji itu, sampai Makkah ditaklukkan, mereka terus kalah saja — kalah dalam siasat perang, kalah dalam perundingan, kalah karena tidak memenuhi janji. Apalagi sebelumnya: pemuda-pemuda yang mereka harapkan, seperti Khalid bin Walid, Amr bin Ash, Usman bin Mazh'un dan lain-lain, satu demi satu menyeberangi batas demarkasi lalu menggabungkan diri kepada Rasulullah di Madinah. Di sinilah terlihat betapa pentingnya satu kejadian sejarah yang kadang menjadi titik-tolak perubahan baru. Itulah sebabnya ayat di atas melarang orang Islam merasa hina dan dukacita ditimpa bala-bencana: selama masih beriman, mereka tetap paling atas dan mempunyai kekuatan tertinggi, sebab iman menimbulkan ilham dari Tuhan untuk bergerak terus. Ekor segmen mengutip 3:142 (203 kar; ujung blok kutip tengah terjemahan 142–148).

**3:142 (2.860 kar proper).** Pertanyaan ini bermaksud sebagai bantahan: jangan menyangka akan mudah saja masuk syurga sebelum Allah membuktikan dengan jelas siapa pejuang yang sungguh-sungguh dan siapa yang sabar, siapa yang tahan dan siapa yang tabah. Syurga tidaklah semudah yang disangka; dia meminta kesungguh-sungguhan, semangat, entusias dan kesabaran, sebab syurga meminta pengurbanan. Jihad, kesungguhan, kerja keras — itulah syarat pertama perjuangan; syarat kedua ialah sabar, tahan menderita dan tabah. Kalimat *walammā yaʿlamillāh* yang arti aslinya "dan sebelum Allah mengetahui" (atau di ayat lain "supaya Allah mengetahui") diartikan di sini "membuktikan": pada hakikatnya, sebelum manusia tahu siapa yang lemah dan siapa yang kuat imannya, Tuhan sendiri telah tahu — ilmu Allah tidak diikat ruang ataupun waktu — tetapi manusia tidak senantiasa tahu sesuatu sebelum kejadian. Banyak manusia, bahkan saudara sendiri, sebelum malapetaka merasa akan kuat; setelah malapetaka datang, barulah sadar bahwa dirinya lemah; di situ Allah membuktikan dengan kudrat-iradat-Nya kepada kita bahwa kita sesungguhnya lemah. Dikisahkan seorang guru Islam yang banyak muridnya, selalu memberi fatwa supaya berjuang sungguh-sungguh dan sabar; tiba-tiba dia sendiri ditimpa malapetaka, difitnah lalu ditahan polisi karena tuduhan yang tidak diperbuatnya; ketika seorang murid menziarahinya dalam tahanan, dia berkata: "Dahulu saya memberikan fatwa supaya sabar ditimpa cobaan. Sekarang diri saya sendirilah yang saya beri fatwa setiap hari, supaya sabar! Dan sekarang saya sudah dapat membuktikan kelemahan atau kekurangan saya." Ayat ini membuktikan bahwa syurga yang begitu tinggi, mulia dan mahal tidak dapat dibeli kalau hanya dengan mulut. Orang berbudi tinggi dan berfikiran cerdas, jika masuk ke toko besar, malu menawar barang mahal kalau dompetnya kosong. Begitu pula pada waktu aman tanpa percobaan, banyak yang berani bersuara lantang, berfatwa menyuruh orang berjuang dan sabar; mudah semua orang berkata demikian sebelum menyaksikan sendiri betapa payahnya berjuang dan betapa pahitnya sabar. Ekor segmen mengutip 3:143 (171 kar).

**3:143 (1.798 kar proper — segmen tersingkat rentang ini).** Ayat ini membayangkan betapa semangatnya orang yang sebelum tampil ke medan perang bersuara lantang bahwa dia berani menghadapi maut: setengahnya benar-benar berani karena menginginkan mati di medan perang sebagai pahlawan, tetapi setengahnya lagi berkata lantang karena belum mengalami. Dibandingkan dengan keadaan sahabat-sahabat Rasulullah yang 700 orang pergi ke medan perang Uhud, dapat diketahui bahwa banyak antara mereka yang menyatakan berani karena dalam perang Badar mereka menang; mereka sangka di Uhud akan begitu juga, sehingga pemuda-pemuda berkeras minta keluar kota, tidak mau bertahan dalam kota, karena ingin bertempur. Sekarang mereka menyaksikan sendiri peperangan hebat itu dan menyaksikan apa mati itu: pahlawan-pahlawan mereka gugur satu demi satu, antaranya Hamzah bin Abdul Muthalib yang selama ini tiap bertempur selalu menang saja sampai diberi gelar "Singa Islam" — dia tewas, perutnya dibelah, dadanya dirobek, jantungnya dikeluarkan lalu digigit oleh Hindun binti Uthbah, isteri Abu Sufyan; bersama Hamzah tewas pula di hadapan mata kepala mereka sendiri 69 orang mujahid yang lain. Kemudian Nabi Muhammad s.a.w. sendiri nyaris tewas, terperosok kakinya pada lubang yang sengaja digali oleh pengkhianat, Abu Amir; lalu tersebar berita bahwa beliau telah mati, mereka pun ribut, nyaris pecah perangnya, dan ada di antara mereka yang goncang iman mendengar berita itu. Maka datanglah ayat seterusnya: kalau mereka beriman teguh, seyogianya berita itu tidaklah menggoncangkan hati mereka, sebab: "Tidak lain Muhammad itu, hanyalah seorang Rasul dan telah lalu beberapa Rasul sebelumnya." Ekor segmen mengutip 3:144 (92 kar).

**3:144 (6.803 kar proper).** Pangkal ayat ini menjelaskan bahwa Muhammad itu tidak lain hanyalah seorang Rasul, seperti juga rasul-rasul lain yang terdahulu: manusia yang dipilih Allah untuk menjadi utusan-Nya dalam kalangan manusia sendiri — bukanlah dia malaikat, atau jin. Dahulu daripadanya telah berlalu rasul-rasul lain; mulanya mereka lahir ke dunia, kemudian diangkat menjadi Rasul, dan bila tiba waktunya, mereka pun wafat. "Apakah apabila dia mati atau terbunuh, kamu akan berpaling di atas kedua tumit kamu?" Sekarang dihembus-hembuskan berita di medan perang bahwa Nabi mereka telah mati, mereka pun bergoncang — padahal setiap Rasul, termasuk Muhammad s.a.w., suatu waktu pasti mati, bahkan mungkin mati terbunuh dalam perang. Kalau dia mati atau terbunuh, apakah mereka akan memutar kedua tumit, dari maju ke muka, lari ke belakang? Kalau demikian, nyatalah mereka tidak memegang teguh ajaran yang dibawa Nabi, yaitu bertawakkal penuh kepada Tuhan, melainkan telah menggantungkan cita-cita mereka hanya kepada peribadi Nabi — inilah kesalahan besar dalam perjuangan, yang pada zaman ini dinamai pemujaan orang seorang. Ayat ini memberi petunjuk bagi Muslimin bahwa dalam peperangan menegakkan agama, sekali-kali jangan peperangan itu digantungkan kepada keperibadian seseorang; yang amat penting ialah tujuan peperangan, bukan bergantung kepada Panglima Perang. Dalam peperangan zaman purbakala, panglima itu sendiri yang bersosoh menghadapi lawan sampai salah seorang tewas; kalau Panglima telah mati, artinya perang telah kalah dan tentaranya yang masih hidup menjadi tawanan dan budak belaka. Maka ayat ini telah memberikan tuntunan sesuai dengan peperangan zaman moden sekarang: hilangnya seorang Panglima belum berarti kekalahan, melainkan harus tampil penggantinya. Dalam Islam hal ini telah dijalankan dalam peperangan Mu'tah: kepala perangnya Zaid bin Haritsah, kalau dia tewas penggantinya Ja'far bin Abu Thalib, kalau dia tewas pula penggantinya Abdullah bin Rawahah; kemudian tewaslah berturut-turut ketiga panglima itu, namun tentara Islam tidak juga kucar-kacir, sebab atas kesepakatan bersama tampil ke muka Khalid bin Walid mengambil pimpinan dan memimpin peperangan itu, sehingga tentara Muslimin dapat diselamatkan dan mengundurkan diri dengan teratur — tidak sampai hancur, karena 3.000 kaum Muslimin berhadapan dengan ratusan ribu tentara Romawi. Lalu datang ancaman Tuhan: "Barangsiapa yang berpaling atas kedua tumitnya, maka sekali-kali tidaklah dia akan membahayakan bagi Allah sedikitpun." Belum tentu roboh-tegaknya, belum pasti Rasul wafat, mereka telah memutar tumit, ada yang lari karena takut. Apakah mereka sangka dengan memutar tumit itu rencana Tuhan akan gagal? Tidak, sekali-kali tidak! Tuhan tidak akan rugi karena kehilangan mereka; kehilangan mereka bagi Tuhan tidak sama nilainya dengan kepecahan telur sebuah. "Allah akan memberi ganjaran bagi siapa-siapa yang bersyukur." Ada beberapa orang sahabat Rasulullah yang demi mendengar berita bahwa Rasulullah telah tewas, terus menyerbu dengan tekad: kalau benar Rasulullah telah wafat, tak ada gunanya lagi hidup; lebih baik mati berkalang tanah sebagai beliau dan menuruti beliau. Orang-orang seperti itulah yang mengembalikan semangat sehingga tentara Rasul tidak menghadapi keruntuhannya, dan merekalah yang patut disebut bersyukur kepada Allah: tidak meratap dan mundur karena berita Rasulullah telah tewas, tetapi tampil menyerbu menghadapi kematian demi mempertahankan yang diajarkan Rasul — merekalah yang akan mendapat ganjaran sepenuhnya dari Allah. Sesungguhnya memang payah bagi manusia menyelesaikan perasaan terharunya apabila seseorang yang amat dicintainya mati atau terbunuh; cinta yang mendalam bisa saja menimbulkan pemujaan kepada orang seorang. Setelah beberapa tahun sesudah ayat ini turun, karena peperangan Uhud, memang Rasulullah s.a.w. wafat; maka Saiyidina Umar bin Khathab demikian terharu sehingga tidak dapat mengendalikan perasaan lagi, sampai dia marah-marah dalam mesjid dan mengancam: "Barangsiapa yang mengatakan bahwa Rasulullah telah wafat, akan kupotong lehernya," sambil menyentak pedang dari sarungnya. Bukankah ini satu gejala pemujaan atas seorang yang menyerupai pemujaan kepada Allah, padahal sudah terang bahwa Rasulullah telah wafat? Untunglah kekacauan perasaan itu segera dapat diatasi sedatangnya Abu Bakar yang sengaja dijemput dari rumahnya; selesai shalat subuh Abu Bakar segera pulang karena menyangka Rasulullah agak sembuh, tetapi belum lama dia sampai di rumah, orang segera menyusul dan menyampaikan berita itu; dengan segera dia kembali ke mesjid, langsung masuk kamar anak perempuannya Aisyah, karena di sana jenazah itu telah terbaring; beliau membuka kain yang menutup wajah Nabi, dilihatnya mayat itu sebentar dengan tenang, kemudian diciumnya keningnya, lalu berkata: "Tetap harum engkau, ya Rasulullah, baik pada waktu hidupmu ataupun setelah matimu." Perkataan itu menghilangkan segala keraguan atas wafatnya Rasulullah. Lalu beliau keluar, masuk ke mesjid, naik ke mimbar, dan yang mula-mula sekali dibacanya ialah ayat yang tengah ditafsirkan ini; beliau sambung dengan perkataan yang lebih tegas yang menjadi pokok pendirian pertama bagi tiap orang beriman setelah Rasul yang mereka cintai wafat: "Barangsiapa yang menyembah Muhammad, sesungguhnya Muhammad telah mati. Tetapi barangsiapa yang menyembah Allah, maka sesungguhnya Allah tetap hidup dan tidak akan pernah mati." Di sinilah Umar sadar akan dirinya yang nyaris tenggelam karena dipengaruhi cinta. Abu Bakar juga cinta kepada Nabi, tidak kurang dari cinta Umar dan seluruh ummat Muhammad — sampai Nabi pernah mengatakan bahwa jika ditimbang iman Abu Bakar dengan iman seluruh makhluk mukmin di dunia ini, iman Abu Bakar masih tetap lebih berat — tetapi cinta Abu Bakar tidak berhenti karena matinya Rasul, melainkan terus mempertahankan ajaran Rasul sampai dia sendiri pun mati pula. Ekor segmen mengutip 3:145 (90 kar).

**3:145 (9.052 kar proper — segmen terpanjang rentang ini).** Pangkal ayat ini mengandung dua tafsir dan maksud. Pertama, sebagai peringatan keras kepada orang-orang yang bergoncang imannya karena mendengar Rasulullah telah mati: mengapa iman jadi goncang, padahal menentukan hidup dan mati seseorang bukanlah di tangan orang itu sendiri, melainkan di tangan Allah? Sejak bertahun-tahun mereka telah diajar dan dididik supaya memusatkan seluruh kepercayaan kepada Allah, bukan kepada makhluk dan bukan kepada Muhammad s.a.w. sendiri. Andaikan Allah menentukan bahwa Muhammad mati atau terbunuh dalam peperangan Uhud itu, mengapa mereka akan mundur memperjuangkan jalan Allah karena kematian Muhammad? Betapa kalau itu hanya kabar buatan musuh dalam siasat perang dan Muhammad ternyata hidup? Bukankah itu menunjukkan kelemahan mereka dan tidak teguhnya memegang ajaran Rasul tentang kebenaran Allah? Isi tafsir yang kedua ialah, ayat ini perangsang yang paling kuat untuk meneguhkan hati orang beriman dalam menghadapi tugasnya, baik membina dan memajukan agamanya ataupun menangkis serangan musuh-musuhnya. Orang tak usah ragu dan takut menghadapi maut, sebab maut itu adalah kitab yang telah tertulis. "Barangsiapa yang tidak mati karena pedang, akan mati karena sebab yang lainnya." Berbagai ragam sebab datang, namun mati sekali hanya... Berapa banyak orang gagah berani menyeburkan diri ke hadapan musuh, bahkan ke tengah-tengah musuh, dia tidak mati malahan keluar dari medan perang sebagai pahlawan; dan berapa pula orang yang menyingkir-nyingkir menyembunyikan diri di belakang tempat tersembunyi, tiba-tiba melayang sebuah peluru menembus otaknya dan dia mati sesaat itu juga. Berapa banyak orang yang kemarin kita temui masih sehat walafiat, besok paginya waktu subuh, kawan mengatakan bahwa dia telah mati; dan berapa pula orang yang terlantar sakit bertahun-tahun tidak juga mati. Maka soal mati adalah suratan yang telah ditentukan Tuhan sendiri. Oleh sebab itu, takut atau berani menghadapi maut adalah sama saja: datang waktu yang ditentukan, orang mesti mati. Yang harus menjadi pokok pemikiran ialah bagaimana kita menilai tujuan hidup, sehingga mati yang hanya pasti sekali itu kita hadapi ada artinya: "Sekali berarti, sudah itu mati." Untuk menjawab pertanyaan itu datanglah lanjutan ayat: "Barangsiapa yang menghendaki upah dunia, niscaya akan Kami berikan daripadanya dan barangsiapa yang menghendaki pahala akhirat, Kami berikan juga. Dan akan Kami beri pahala orang-orang yang bersyukur." Di dalam ayat ini diberitahulah kunci yang menentukan nilai hidup kita: *wa man yurid* — barangsiapa yang menghendaki; *yuridu* berasal dari kata *iradah*, yang berarti kemauan, keinginan, kehendak atau cita-cita, dan juga boleh disebut tujuan hidup. Apakah kehendak seseorang dalam hidup itu? Kalau tujuan hidup sudah ada, niscaya dia berjuang guna mencapai apa yang dia kehendaki, dan niscaya akan tercapai, akan diberikan oleh Allah sekedar yang dia cita-citakan. Kalau yang dia kehendaki semata-mata dunia dan dia berjuang untuk itu, niscaya akan dia dapat apa yang ada dari dunia, tidak lebih: dia mau kaya, kekayaan akan diberikan; dia mau pangkat, pangkat pun akan diberikan; dia ingin kemegahan, kebesaran, kedudukan dan sebagainya dalam dunia ini, itu pun akan diberikan. Begitu pula kalau iradatnya lebih tinggi daripada semata-mata dunia, yaitu akhirat atau hari depan, itu pun akan diberikan pula. Banyak yang dikehendaki dan banyak pula usaha dan perjuangan, niscaya banyak pula akan didapat. Iradah hendak mencapai salah satu dari kedua tujuan ini — baik tujuan dunia semata, ataupun tujuan akhirat yang kekal dengan melalui dunia — itulah kelak yang menentukan nilai hidup dan nilai mati. Kalau hati seseorang semata-mata tertuju keinginan dunia, niscaya dia akan takut mati, sebab hatinya terpaut kepada dunia. Pilihlah apakah kemauanmu, kehendakmu yang akan menentukan nilai hidupmu. Seseorang telah ditakdirkan akan mencapai baka dan khulud; di belakang hidup yang sekarang ada lagi hidup yang lebih panjang, panjang sangat tak ada ujung; kebahagiaannya dalam dua kehidupan itu ditentukan oleh apa yang dia kehendaki dan cita-citakan. Usaha manusia dalam hidup ini berbagai ragam, tetapi kesulitan dalam mencapai sesuatu yang dicita-citakan adalah sama antara sekalian orang. Cita-cita hidup bukanlah jalan yang selalu datar bertabur bunga, melainkan kadang-kadang disiram dengan air mata dan juga dengan darah. Maka nilai itu ditentukan oleh iradat tadi dan oleh tujuan: bagaimana cara mencapainya dan apa yang akan dicapai, jaya atau gagal, semuanya bergantung pula kepada bersih atau tidaknya jiwa, tinggi atau tidaknya akal budi, halus atau kasarnya perasaan — itulah yang menentukan harga manusia. Cobalah lihat! Satu kaum berperang karena mengharapkan harta rampasan: menjajah, mengadakan ekspansi, membunuh, membakar dan menaklukkan negeri orang; kalau mereka menang, mereka pun berbuat onar dan kerusakan di atas bumi Allah, merusakkan tanam-tanaman dan anak keturunan. Sebaliknya suatu kaum lagi berperang karena membela kebenaran, menegakkan keadilan; dan jika mereka menang, mereka membangunkan dunia yang lebih baik, menyuruh berbuat ma'ruf dan mencegah perbuatan munkar, menegakkan yang hak dan memberantas yang batil. Keduanya sama-sama berperang, sama kelihatan dari luar dan serupa kelihatan pada permulaan, tetapi tujuan dan iradah bersimpang jauh. Cobalah lihat! Seorang manusia maju dengan gagah perkasa ke medan hidup; pada mulanya kelihatan baik, tetapi lama-lama terbuka rahasianya: setelah didapatnya kekuasaan untuk memerintah orang lain, akhirnya dia tidak dapat menguasai dirinya lagi, sehingga dia diperintah oleh nafsunya, dikendalikan oleh syahwatnya; timbullah penyakit loba tamak, berbagai tipu daya dilakukannya asal dia tetap berkuasa; kekayaan bertumpuk-tumpuk, tiada dikaji lagi dari mana sumbernya, baik halal atau haram, atau dengan memeras keringat si miskin dan mengisap darah si melarat; kalau dia kaya, kekayaannya disertai bakhil; kalau dia berderma, hanya reklame untuk dirinya. Bandingkanlah keadaan orang ini dengan seorang pemimpin yang sengsara karena cita-cita, yang menjadi berdaulat di hati manusia meskipun tidak mendapat kursi kemegahan tempatnya bersemayam. Orang yang pertama menjadi takut menghadapi maut; orang yang kedua memandang bahwa maut adalah bukti cinta sejati. Ada orang kaya membulut harta lalu bakhil; ada orang kaya mengumpul harta lalu mengeluarkannya untuk pembangunan amal shalih. Yang pertama semata mengejar kekayaan dunia; yang kedua mengirimkan hartanya lebih dahulu untuk bekalnya di akhirat. Kedua macam yang berbeda itu ditentukan oleh apa yang dikehendaki dalam hidup: dunia sajakah atau dunia menuju akhirat. Iradah atau kemauan atau tujuan hidup bisa mengecilkan orang besar dan bisa pula membesarkan orang kecil; bisa membuat hina orang mulia dan bisa pula membuat mulia orang yang dipandang hina. Dengan iradah itulah ditentukan perkembangan sesuatu peribadi, menjadi kecil sempit mengerucut atau menjadi besar meliputi bumi: jika dia mati, maka matinya itu adalah kesaksian bagi hidupnya. Ada orang yang besar sebesar-besarnya dalam sebutan dunia, tetapi setelah dia mati namanya diinjak-injak oleh sejarah, karena dunia itu telah membuatnya jadi gila — gila kekuasaan, gila pangkat, gila perempuan dan segala macam gila — dia mati dalam kehinaan. Kehidupan seperti ini dicontohkan di dalam al-Quran dengan Fir'aun. Dan ada orang yang dalam hidup duniawi ini hanya sederhana saja, tetapi setelah dia mati, dia meninggalkan jejak yang baik untuk dunia — dicontohkan oleh kehidupan rasul-rasul dan nabi-nabi serta kehidupan yang mewarisi rasul-rasul dan nabi-nabi itu. Ayat ini pada permulaan turunnya disebabkan oleh dua macam pejuang di peperangan Uhud itu: yang setengah berjuang terus karena mengharap dunia, lalu ditinggalkannya pos tempat berjaga karena mengejar keuntungan benda; yang setengah lagi kucar-kacir mendengar berita bahwa Rasulullah telah mati — itulah mengejar dunia; dan yang setengah lagi tegak di sisi Rasul, membela dan mempertahankan Rasul, menamengkan dirinya, biar dia luka dahulu sebelum Rasul yang luka. Kemudian datanglah ujung ayat memberikan penghargaan istimewa bagi orang-orang yang menentukan tujuan hidupnya, yaitu akhirat, tidak memilih jalan lain: orang-orang itu disebut orang-orang yang bersyukur atas nikmat Tuhan, mereka akan diberi pahala dan ganjaran setimpal dengan kesyukurannya. Mereka itu antaranya Anas bin Nadhr, tersebut di kisah dahulu itu, dan orang-orang yang mengikuti jejaknya: setelah mendengar berita bahwa Rasulullah telah mati, terus menyerbu musuh, sehingga musuh yang nyaris menang terpaksa mengundurkan diri melihat keberanian kaum Muslimin telah bangkit kembali. Ekor segmen mengutip 3:146 (105 kar).

### §5.2 — Quraish Shihab (Tafsir Al-Mishbah), 5/5 HADIR (141 blok gabung 139–141; 142/143/144/145 masing-masing blok sendiri)

#### §5.2.1 — Batas blok

| Blok | Offset raw (mishbah2.txt) | Norm | Baris | Folio (kalibrasi, DRAF) | Derau kepala | Header halaman | Komentar proper |
|---|---|---|---|---|---|---|---|
| AYAT 139–141 (gabung, dipakai 3:141) | 494709–503130 | 8.224 kar | 10923 | ~198,33 | 166 kar | 133 kar (46 + 45 + 42) | ≈ 7.925 kar (bersama 139+140+141; DIKUNCI dossier lalu) |
| AYAT 142 (sendiri) | 503130–505733 | 2.545 kar | 11111 | ~201,82 | 102 kar | 0 kar di kepala (header "Kelompok VIII ayat 143" 45 kar ada di tengah blok) | ≈ 2.435 kar |
| AYAT 143 (sendiri) | 505733–508003 | 2.216 kar | 11168 | ~202,87 | 53 kar | 45 kar ("Kelompok VIII ayat 144 Surah Al Imran (3)") | ≈ 2.110 kar |
| AYAT 144 (sendiri) | 508003–514556 | 6.406 kar | 11219 | ~203,82 | 72 kar | 45 kar ("Surah Al ‘Imran (3) Kelompok VIII ayat 144") | ≈ 6.279 kar |
| AYAT 145 (sendiri) | 514556–520854 | 6.166 kar | 11359 | ~206,42 | 139 kar | 45 kar di ekor ("Kelompok VIII ayat 146 Surah Al Imran (3)") + " 4" 2 kar | ≈ 5.980 kar |

**KELOMPOK VIII (dibuka 139) BERLANJUT** melalui seluruh rentang ini — tidak ada kelompok baru yang dibuka di 142–145. **3:141 masih dalam blok gabung AYAT 139-141** (tidak ada penanda AYAT 141 tersendiri di `mishbah2.txt` wilayah Ali 'Imran — 0); **3:142, 3:143, 3:144, 3:145 masing-masing punya blok sendiri** (penanda AYAT 142 = 1 di raw 503130, AYAT 143 = 1 di raw 505733, AYAT 144 = 1 di raw 508003, AYAT 145 = 1 di raw 514556, AYAT 146 = 1 di raw 520854). Nomor halaman cetak "226" tercetak di dalam blok AYAT 139-141 (di muka header "Kelompok VIII ayat 139-141 Surah Al ‘Imran (3)"); header "Kelompok VIII ayat 142" tercetak di tengah blok 139–141 (menjelang akhir uraian 141); header "Kelompok VIII ayat 143" tercetak di tengah blok AYAT 142 (sesudah kutipan ayat); header "Kelompok VIII ayat 144" tercetak di kepala blok AYAT 143 dan dua kali lagi di tengah blok AYAT 144; header "Kelompok VIII ayat 145" tercetak di tengah blok AYAT 144 ("Demikian Surah Al ‘Imran (3) Kelompok VIII ayat 145 penjelasan Muhammad Sayyid Thanthawi...") dan di tengah blok AYAT 145; header "Kelompok VIII ayat 146" tercetak di ekor blok AYAT 145. Folio kalibrasi (~201,82 / ~202,87 / ~203,82 / ~206,42) adalah inferensi dari kalibrasi lama (lihat dossier 3:116–120) — DRAF.

**Caveat ekor blok AYAT 145 (D-4279):** kalimat terakhir sebelum header "Kelompok VIII ayat 146" adalah "Bukankah" yang terputus; kalimat itu berlanjut sesudah header menjadi "Allah mengajarkan kita agar berdoa meraih basanah (kebaikan) di dunia dan basanah di akhirat?" — dibaca sebagai penutup uraian 145 (pertanyaan retoris tentang meraih kebaikan dunia dan akhirat), bukan awal uraian 146, karena uraian 146 baru dimulai sesudah penanda "AYAT 146" (raw 520854) dengan kutipan ayat 146 ("Dan berapa banyak nabi yang berperang..."). Header "Kelompok VIII ayat 146" di sini adalah header halaman berjalan, bukan batas blok. **Caveat ekor blok AYAT 144:** ekor blok ditutup angka " 4" yang terpisah (fragmen nomor halaman) sesudah kutipan "lihatlah apa yang dikatakannya janganlah engkau melihat siapa yang mengatakannya" — sudah dikurangkan dari proper di atas.

#### §5.2.2 — Ringkasan isi (kata-kata sendiri)

**3:141 (blok gabung 139–141, ≈ 7.925 kar proper — untuk 139, 140 dan 141 bersama; lihat dossier 3:136–140 §5.2.2 untuk uraian 139–140).** Uraian 141 di dalam blok gabung itu: peristiwa Uhud itu juga adalah agar Allah membersihkan orang-orang yang beriman dari dosa mereka, menghilangkan noda-noda yang menyelubungi jiwa mereka, atau menyingkirkan dari kelompok mereka orang-orang munafik, dan membinasakan sedikit demi sedikit orang-orang yang kafir, baik dengan membunuh mereka maupun dengan mengurangi dan menghabiskan pengaruh mereka.

**3:142 (2.435 kar proper — blok sendiri).** Setelah ayat yang lalu menjelaskan beberapa hal yang berkaitan dengan perang Uhud, kini dijelaskan prinsip umum yang berkaitan dengan perjuangan meraih surga, sekaligus menjelaskan bahwa malapetaka dan cobaan yang dialami kaum muslimin itu adalah untuk mengantar mereka masuk surga. Karena itu, wahai kaum muslimin, tidak pada tempatnya kalian larut dalam kesedihan, tidak juga wajar kamu kehilangan semangat dan melemah. Atau apakah kamu mengira bahwa kamu akan memperoleh anugerah Allah dan masuk surga, padahal belum Allah ketahui dengan pengetahuan yang terbukti dalam dunia nyata siapa orang-orang yang berjihad dengan sungguh-sungguh di antara kamu, sebelum mengetahui bersama itu pula orang-orang yang sabar? Firman-Nya *wa lammā yaʿlamillāh* — "padahal belum Allah ketahui orang-orang yang berjihad" — bermakna padahal kamu belum berjihad, karena pengetahuan itu berkaitan dengan sesuatu yang diketahui; anda tidak memiliki pengetahuan kalau tidak ada sesuatu yang anda ketahui. Allah mengetahui segala sesuatu, sehingga dinafikannya pengetahuan Allah di sini berarti dinafikannya wujud sesuatu itu: yang dinafikan dari ilmu Allah adalah adanya orang-orang yang berjihad — itu berarti belum ada yang berjihad; dengan demikian yang dinafikan adalah tidak adanya jihad. Selanjutnya kata *lammā* digunakan oleh bahasa untuk menafikan sesuatu pada masa lalu, tetapi diharapkan wujudnya pada masa datang; dengan demikian, ayat ini pada saat menafikan keberadaan orang-orang yang berjihad pada masa lampau, pada saat itu juga menetapkan bahwa mereka itu diharapkan ada wujud pada masa-masa yang akan datang. Firman-Nya *wa yaʿlama aṣ-ṣābirīn* — huruf waw yang biasa diterjemahkan "dan", oleh sementara ulama dipahami dalam arti "bersama"; dengan demikian, pengetahuan tentang jihad menjadi menyatu bersama pengetahuan tentang kesabaran/ketabahan. Apakah kamu mengira akan masuk surga padahal Allah belum mengetahui hakikat jihad kamu yang menyatu dengan kesabaran kamu? Ini karena kesabaran adalah syarat keberhasilan jihad. Di sisi lain, jihad dapat terjadi tanpa kesabaran, tetapi jika tidak disertai dengan kesabaran, maka jihad itu akan gagal, sebagaimana yang terjadi pada perang Uhud.

**3:143 (2.110 kar proper — blok sendiri).** Selanjutnya, ayat ini dan ayat-ayat berikutnya mengecam mereka yang meninggalkan medan perang, dengan mengingatkan bahwa apa yang mereka lakukan itu bertentangan dengan apa yang pernah mereka harapkan: sesungguhnya beberapa waktu yang lalu kamu mengharapkan pertemuan dengan kematian, yakni berperang hingga kamu mati syahid. Harapan itu dicetuskan oleh sebagian di antara kamu yang tidak ikut berpartisipasi dalam perang Badar, dengan berkata: "Seandainya kami juga dapat ikut berperang," atau tecermin dalam sikap kaum muda yang ketika Nabi saw. memusyawarahkan bagaimana menghadapi rencana serangan kaum musyrikin, para pemuda kaum muslimin menggebu-gebu ingin menghadapi musuh di luar kota walau Nabi tidak sepenuhnya setuju. Itu terjadi sebelum kamu menghadapinya, dalam perang Uhud. Harapan itu lahir dari keinginan kamu memperoleh kemuliaan di dunia dan kebahagiaan di akhirat. Dan kini dalam perang Uhud sungguh kamu telah melihatnya, yakni apa yang kamu harapkan itu, serta melihat jalan dan sebab-sebab yang mengantar kamu meraih kemuliaan itu — melihatnya melalui peperangan, luka dan gugurnya sebagian dari rekan-rekan kamu, bahkan kamu menyaksikan kematian itu dengan mata kepala kamu. Atau: dahulu kamu mengharapkan pertemuan dengan kematian, dan melalui perang Uhud itu kamu telah melihatnya dengan pandangan mata, tetapi ternyata kamu tidak tampil sebagaimana yang kamu ucapkan dan harapkan sebelum ini. Di sini, mereka dikecam karena mengharapkan pertemuan dengan musuh tetapi ternyata ketika kesempatan telah diberikan, mereka berpaling. Sikap mereka — ingin bertemu dengan lawan — dikecam sebagaimana dikecam juga keengganan mereka berjuang. Itu sebabnya, dalam satu riwayat Rasul saw. mengingatkan: "Wahai manusia, janganlah mengharapkan pertemuan dengan musuh (peperangan), mohonkanlah perlindungan Allah, tetapi kalau bertemu mereka (dalam perang) maka sabar/tabahlah, dan ketahuilah bahwa surga di bawah bayang-bayang/naungan pedang" (HR. Bukhari dan Muslim).

**3:144 (6.279 kar proper — blok sendiri, terpanjang kedua rentang ini).** Ayat ini masih merupakan lanjutan kecaman terhadap sebagian besar yang terlibat dalam perang Uhud itu, bahkan kini kritikan tersebut lebih tajam lagi. Seperti diketahui, ketika para pemanah meninggalkan pos mereka terdorong untuk mendapat rampasan perang, kaum musyrikin di bawah pimpinan Khalid Ibn al-Walid — yang ketika itu belum memeluk Islam — mengambil kesempatan untuk mengatur barisannya dan menyerang balik kaum muslimin. Akibatnya terjadi kekacauan, dan ketika itu muncul isu bahwa Nabi Muhammad saw. telah gugur. Mendengar isu tersebut, pasukan kaum muslimin yang memang telah kacau bertambah kacau, dan sebagian besar mereka meninggalkan medan tempur; yang tinggal bertahan bersama Rasul saw. hanya beberapa orang saja — berbeda-beda riwayat yang menyebutkan jumlahnya, antara sepuluh sampai tiga puluh orang. Sikap mereka itulah yang ditegur dan dikecam Allah swt.: kamu menduga bahwa Nabi Muhammad saw. telah wafat, sehingga kamu berpaling meninggalkannya, seakan-akan kamu tidak menyembah Tuhan Yang Maha Hidup, dan tidak pula berjuang untuk menegakkan nilai-nilai-Nya. Ketahuilah bahwa suatu ketika beliau pasti meninggalkan dunia ini, karena Nabi Muhammad yang selama ini berada bersama kamu tidak lain hanyalah seorang rasul, yakni manusia yang diutus Allah kepada kamu sebagaimana rasul-rasul yang lain yang diutus kepada kaum mereka. Dia adalah makhluk sebagaimana makhluk lain yang pasti akan direnggut nyawanya oleh kematian, sebagaimana yang dialami oleh rasul-rasul yang lain. Sungguh telah berlalu dengan kematian mereka sebelumnya, yakni sebelum Nabi Muhammad saw., beberapa orang rasul. Apakah jika dia wafat — yakni meninggal secara normal, misalnya karena sakit, nyawanya berpisah dengan tubuhnya — atau karena ulah manusia, misalnya karena dibunuh, sehingga dia tidak berada lagi di tengah-tengah kamu, apakah bila itu terjadi kamu berbalik ke belakang meninggalkan pula agamanya dan menjadi murtad? Barang siapa berbalik ke belakang, dengan meninggalkan agama Allah dan tuntunan-tuntunan Nabi-Nya, maka dia sendiri yang rugi dan celaka; dia tidak dapat mendatangkan mudarat kepada Allah sedikit pun, karena kedurhakaan makhluk tidak mengurangi sedikit kekuasaan-Nya dan tidak juga ketaatan mereka menambah setetes pun dari kerajaan-Nya; dan Allah akan memberi balasan kepada orang-orang yang bersyukur, serta menyiksa orang-orang yang kafir. "Muhammad tidak lain kecuali seorang rasul." Dalam al-Quran nama Nabi Muhammad saw., bila disebut selalu dirangkaikan dengan gelar beliau, kecuali sekali, yaitu dalam surah yang menyandang nama beliau (QS. Muhammad [47]: 2), berbeda dengan nama nabi dan rasul-rasul yang lain, yang biasanya disebut tanpa gelar mereka. Redaksi ayat ini menonjolkan sifat kerasulan Nabi Muhammad saw. yang serupa dengan rasul-rasul yang lalu dari sisi keniscayaan kematian, untuk membantah mereka yang boleh jadi menduga bahwa sifat kerasulan bertentangan dengan kematian, atau menduga bahwa kerasulan Nabi Muhammad saw. memiliki kelebihan dibanding dengan kerasulan yang lain dalam hal keabadian hidup. Ini, kalau pun tidak terbetik dalam hati para sahabat beliau, tetapi sikap mereka meninggalkan Rasul saw. ketika itu dapat dinilai sebagai sikap yang menduga seperti itu. Bahkan boleh jadi ada yang menduga bahwa usia beliau akan sedemikian panjang sehingga tidak akan percaya bila satu saat beliau wafat, sebagaimana yang kemudian dialami oleh Sayyidina Umar ra. yang baru sadar tentang wafatnya Nabi saw. setelah Sayyidina Abu Bakar ra. membacakan ayat ini kepadanya. Dalam satu riwayat dikemukakan ucapan Umar Ibn al-Khaththab ra. setelah membaiat Abu Bakar ra. menjadi khalifah — sehari setelah wafatnya Nabi saw. — bahwa: "Aku tadinya mengharap Rasul saw. hidup, sehingga menjadi manusia yang paling belakang wafat di antara kita semua, tetapi Allah memilihkan untuk Rasul-Nya apa yang ada di sisi-Nya, bukan apa yang ada di sisi kita...." Firman-Nya *inqalabtum ʿalā aʿqābikum* yang diterjemahkan di atas dengan "berbalik ke belakang" adalah satu istilah yang digunakan untuk menggambarkan sesuatu yang sangat buruk: seorang yang meninggalkan kebenaran dan petunjuk Ilahi dan menggantinya dengan kesesatan diibaratkan keadaannya seperti seorang yang mundur ke belakang sedang matanya mengarah ke depan; sedangkan kata *aʿqāb* jamak dari *ʿaqib*, yakni tumit, yang menuntun dia ke belakang, sehingga dia dalam keadaan berbalik, kepalanya di bawah dan kakinya di atas. Demikian penjelasan Muhammad Sayyid Thanthawi dalam tafsirnya. Firman-Nya "Allah akan memberi balasan kepada orang-orang yang bersyukur" mengisyaratkan bahwa sebagian dari kaum muslimin yang terlibat dalam perang Uhud telah melaksanakan tugas mereka dengan baik, bertahan dan berjuang walau situasi yang mereka hadapi sudah sedemikian gawat, membahayakan dan mengancam jiwa mereka. Ayat ini dipahami juga oleh sementara ilmuwan sebagai petunjuk untuk tidak menjadikan penilaian baik-buruk satu ide berdasarkan pencetus ide itu, atau faktor-faktor luar lainnya seperti keuntungan materi, tetapi hendaknya didasarkan oleh nilai-nilai ide itu sendiri. Sementara itu sahabat Nabi saw. memeluk Islam karena terkagum-kagum kepada Nabi saw., dan memang kepribadian beliau merupakan salah satu faktor sedemikian mengagumkan sehingga mereka memeluk Islam. Melalui kecaman ini, Allah meluruskan sikap para sahabat itu. Hemat penulis, pendapat ini baik, tetapi itu bukan berarti larangan mengagumi Nabi saw. atau larangan menjadikan beliau teladan dan idola kaum muslimin. Yang dimaksud adalah jangan menjadikan seseorang sebagai tolak ukur kebenaran, tetapi hendaknya tolak ukur kebenaran adalah kebenaran itu sendiri, siapa pun yang menyampaikannya — *unẓur ilā al-maqāl wa lā tanẓur man qāla* ("lihatlah apa yang dikatakannya, janganlah engkau melihat siapa yang mengatakannya").

**3:145 (5.980 kar proper — blok sendiri).** Ayat ini dapat dipahami sebagai lanjutan kecaman terhadap mereka yang kocar-kacir setelah mendengar isu wafatnya Rasul saw. Mereka dikecam karena melupakan dan lengah terhadap janji Allah yang menegakkan bahwa Yang Maha Kuasa itu akan memelihara Rasul-Nya, dan tidak akan mengalami sesuatu yang menghambat suksesnya risalah beliau, sebagaimana dinyatakan dalam firman-Nya: "Wahai Rasul, sampaikanlah apa yang diturunkan kepadamu dari Tuhanmu. Dan jika tidak kamu kerjakan (apa yang diperintahkan itu, berarti) kamu tidak menyampaikan amanah-Nya. Allah memelihara kamu dari (gangguan) manusia. Sesungguhnya Allah tidak memberi petunjuk kepada orang-orang yang kafir" (QS. al-Ma'idah [5]: 67). Dapat juga ayat ini merupakan kecaman kepada mereka karena tidak bertahan menghadapi serangan orang-orang musyrik karena khawatir gugur di medan juang, padahal kematian tidak akan menjemput kecuali seizin Allah dan Allah pun telah menentukan waktunya bagi masing-masing. Al-Biqa'i menghubungkan ayat ini dengan ayat sebelumnya dengan berkata bahwa kematian pimpinan pendukung-pendukung suatu agama tidak wajar dijadikan sebab untuk mengelak dari pertempuran dan meninggalkan medannya, kecuali jika kematian itu terjadi tanpa izin Tuhan, Pemilik agama itu. Di sisi lain, meninggalkan medan perang tidak akan ada manfaatnya kecuali jika itu menjadi sebab keselamatan; kalau tidak demikian — dalam arti kalau kematiannya tidak dapat terjadi kecuali atas izin-Nya, dan lari dari medan perang tidak menjadi sebab panjang atau pendeknya usia — maka apa yang dilakukan oleh sebagian peserta perang Uhud adalah sesuatu yang sangat tidak pada tempatnya. Inilah pesan yang dikandung oleh ayat ini, yakni sesuatu yang bernyawa — makhluk apa pun ia, dan setinggi apa pun kedudukan dan kemampuannya — tidak akan mati dengan satu dan lain sebab melainkan dengan izin Allah, yang memerintahkan kepada malaikat maut untuk mencabut nyawanya, sebagai ketetapan yang telah ditentukan waktunya, sehingga tidak akan bertambah usia itu dengan lari dari peperangan, tidak juga berkurang bila bertahan dan melanjutkan perjuangan. Firman-Nya *wa mā kāna* dari segi bahasa pada mulanya berarti "tidak wajar". Ketika kata itu dikaitkan dengan kematian satu jiwa — *anafsin an tamūt* — terjemahannya secara harfiah adalah "Tidak wajar satu jiwa mati..." Redaksi ini menimbulkan pertanyaan: jika anda berkata "Tidak wajar yang ini", maka akan timbul pertanyaan, "Apa yang wajar?" — dan ketika itu terkesan adanya pilihan. Nah, sekali lagi timbul pertanyaan: "Apakah ada yang wajar atau tidak wajar untuk menentukan datangnya kematian? Adakah pilihan bagi seseorang menyangkut kematian?" Tentu saja jawabnya: "Tidak ada!" Jika demikian, mengapa redaksi ayat itu berbunyi seperti itu? Syekh Mutawalli asy-Sya'rawi memberi jawaban sebagai berikut: "Seandainya ada seseorang yang akan membunuh dirinya, maka dia tidak akan mati — walau usahanya telah maksimal — kecuali sudah izin Allah kepada malaikat maut untuk mencabut nyawanya. Kalau yang mau membunuh diri saja tidak dapat mati kecuali seizin-Nya, maka lebih-lebih mereka yang memelihara dirinya. Hal tersebut demikian, karena ajal telah ditentukan Allah, dan dengan demikian, tidak wajar seseorang menghindar dari peperangan karena takut mati." Selanjutnya, karena motivasi yang lari dari perang Uhud itu adalah keinginan meraih materi, dan motivasi yang bertahan melanjutkan perjuangan mengharapkan ganjaran Ilahi, maka ditegaskan-Nya bahwa barang siapa menghendaki dengan usahanya pahala dunia saja tanpa menghendaki pahala akhirat, niscaya Kami berikan kepadanya sebagian pahala dunia itu — apa yang Kami kehendaki bagi siapa yang Kami kehendaki; kata "sebagian" dipahami dari *minhā*. Dan barang siapa menghendaki pahala akhirat, maka Kami berikan pula kepadanya pahala akhirat sebagai anugerah dari Kami atas upaya menggunakan nikmat yang telah Kami berikan kepadanya sesuai dengan apa yang Kami gariskan, dan memang Kami akan memberi balasan kepada orang-orang yang bersyukur. Ayat ini dijelaskan lebih rinci maknanya oleh QS. al-Isra' [17]: 18–19: "Barang siapa menghendaki kehidupan sekarang (duniawi), maka Kami segerakan baginya di dunia itu apa yang Kami kehendaki bagi orang yang Kami kehendaki dan Kami tentukan baginya Jahannam; dia akan memasukinya dalam keadaan tercela dan terusir. Dan barang siapa menghendaki kehidupan akhirat dan berusaha ke arah itu dengan sungguh-sungguh sedang dia adalah mukmin, maka mereka itu adalah orang-orang yang usahanya dibalas dengan baik." Ini berarti bahwa sukses duniawi dapat diraih oleh mereka yang tidak beriman, tetapi sukses itu tidak terlepas dari kehendak Ilahi juga, yang telah menetapkan sunnah-sunnah-Nya, yakni hukum-hukum kemasyarakatan yang berlaku umum bagi siapa pun dalam kehidupan dunia ini. Tetapi, sukses tersebut tidak akan berlanjut hingga hari Kemudian. Ayat ini bukan berarti bahwa yang menghendaki pahala duniawi tidak akan memperoleh pahala ukhrawi, jika ia berusaha ke arah sana. Cukup banyak ayat yang menunjukkan bahwa keduanya dapat diraih oleh seorang muslim, selama dia berusaha untuk itu. Bukankah dunia ladang untuk akhirat — semakin banyak yang diraih di sini dan digunakan untuk kepentingan akhirat, semakin banyak pula ganjaran yang diperoleh di akhirat? Bukankah Allah mengajarkan kita agar berdoa meraih *ḥasanah* (kebaikan) di dunia dan *ḥasanah* di akhirat?

#### §5.2.3 — pdftotext bukan saksi pengganti

Hitungan penanda AYAT di `mishbah2_pdftotext.txt` wilayah Ali 'Imran (`pd[:716816]`): **AYAT 141 = 0, AYAT 142 = 1, AYAT 143 = 0, AYAT 144 = 1, AYAT 145 = 0, AYAT 146 = 1**. Isi AYAT 141/142/143/144/145 **ada** di `mishbah2.txt` — pdftotext **BUKAN** saksi pengganti (D-4280). Hit-hit pdftotext sesudah pos. 1450901 dan wilayah `mishbah2.txt` ~1,28M adalah Surah an-Nisa' — abaikan.

### §5.3 — Kemenag tahlili (surahquran vs equran), 5/5

| Ayat | surahquran (kar) | equran (kar) | Arab sq / eq | Selisih |
|---|---|---|---|---|
| 3:141 | 1.836 | 1.837 | 0 / 0 | norm-tidak-sama (hanya "Hamra’ul Asad" sq vs "Hamraul Asad" eq — apostrof) |
| 3:142 | 2.522 | 2.525 | 0 / 0 | norm-tidak-sama (hanya diakritik transliterasi + gaya tanda kutip) |
| 3:143 | 1.073 | 1.069 | 0 / 0 | norm-tidak-sama (hanya diakritik transliterasi + gaya tanda kutip/spasi kurung) |
| 3:144 | 1.091 | 1.092 | 0 / 0 | norm-sama (selisih mentah 1 kar) |
| 3:145 | 1.442 | 1.203 | 198 / 0 | **pola Arab MUNCUL: sq memuat matn 3:145 (198 kar), eq menggantinya dengan "..." + "(Ali 'Imran/3:145)"** |
| **Total** | **7.964** | **7.726** | **198 / 0** | **selisih netto 238 kar** |

**Pola equran menghilangkan matn Arab MUNCUL rentang ini — di 3:145** (D-4286) — berbeda dengan rentang 3:136–140 (eq 0 vs sq 0 kar Arab di kelima ayat) dan sama polanya dengan rentang 3:131–135 (eq 0 vs sq 437 kar Arab di 3:134; eq 0 vs sq 85 kar Arab di 3:135). Rincian: 3:141 — satu-satunya selisih adalah "Hamra’ul Asad" (sq, dengan ’) vs "Hamraul Asad" (eq, tanpa apostrof), dua kali; 3:142 — selisih hanya diakritik transliterasi nama (sq "Abū Dujanah, Ṭalḥah bin ‘Ubaidillāh, Ḥamzah bin ‘Abdul Muṭalib" vs eq "Abu Dujanah, thalhah bin 'Ubaidillah, Hamzah bin 'Abdul Muthalib") dan gaya tanda kutip (sq “...” vs eq "..."); 3:143 — selisih yang sama (sq "‘Abdullah bin Ubai, Abū Sufyān, Anas bin an-Naḍar" vs eq "'Abdullah bin Ubai, Abu Sufyan, Anas bin an-Nadhar") dan gaya tanda kutip/spasi kurung (sq "( Anas bin an-Naḍar )" vs eq "(Anas bin an-Nadhar)"); 3:144 — norm-sama (selisih mentah 1 kar); 3:145 — sq memuat matn Arab 3:145 lengkap 198 kar dalam ejaan imla'i (tanpa dagger-alif, "اَنْ تَمُوْتَ اِلَّا بِاِذْنِ اللّٰهِ كِتٰبًا مُّؤَجَّلًا" dst.) + nomor ayat Arab "١٤٥" + "( اٰل عمران )", sedangkan eq menggantinya dengan "..." lalu "(Ali 'Imran/3:145)" — dengan artefak karakter "¦" di eq ("...(dunia) itu,¦(Ali 'Imran/3:145)"); selebihnya 3:145 hanya selisih gaya tanda kutip/spasi kurung yang sama seperti ayat-ayat lain. Kedua sumber memuat **0 kar Arab** di 3:141–144.

#### Ringkasan isi tahlili (kata-kata sendiri)

**3:141 (1.836 kar).** Peristiwa musibah kaum Muslimin pada Perang Uhud sesudah mereka menang dalam Perang Badar sebelumnya, adalah juga dimaksudkan untuk membedakan orang yang benar-benar beriman dari kaum munafik dan untuk membersihkan hati orang mukmin yang masih lemah, sehingga benar-benar menjadi orang yang ikhlas, bersih dari dosa. Derajat keimanan seseorang itu masih tersamar, dan tidak jelas hakikatnya kecuali melalui ujian berat; kalau ia lulus dalam ujian itu, maka ia bisa dikatakan sebagai orang yang bersih dan suci, sebagaimana halnya emas, baru dapat diketahui keasliannya sesudah diasah, dibakar dan diuji dengan air keras. Pasukan pemanah melanggar perintah Nabi saw dalam Perang Uhud dengan meninggalkan posnya di atas gunung, lalu turut memperebutkan harta rampasan; karena itu pasukan Muslimin akhirnya terpukul mundur, dikocar-kacirkan oleh musuh. Peristiwa ini menjadi satu pelajaran bagi kaum Muslimin untuk menyadarkan mereka bahwa umat Islam diciptakan bukanlah untuk bermain-main, berfoya-foya, bermalas-malasan, menimbun kekayaan, melainkan harus bersungguh-sungguh beramal, menaati perintah Nabi saw dan tidak melanggarnya, apa pun yang akan terjadi. Keikhlasan hati kaum Muslimin dan ketaatannya kepada perintah Nabi dapat dibuktikan ketika terjadi perang Hamra'ul Asad sesudah terpukul dalam Perang Uhud: Nabi saw memerintahkan bahwa orang-orang yang dibolehkan ikut pada perang Hamra'ul Asad ialah orang-orang yang pernah ikut dalam Perang Uhud; mereka dengan segala senang hati mematuhi perintah Nabi dengan kemauan yang sungguh-sungguh dan ikhlas sekalipun di antara mereka masih ada yang mengalami luka-luka yang parah, hati yang sedih dan gelisah. Sebaliknya orang-orang kafir menderita kehancuran karena hati mereka kotor, masih bercokol di dalamnya sifat-sifat sombong dan takabur, akibat kemenangan yang diperolehnya.

**3:142 (2.522 kar — terpanjang rentang ini).** Ulama-ulama tafsir menerangkan bahwa setelah Nabi saw mengetahui persiapan pihak Quraisy berupa pasukan yang berjumlah besar untuk menyerang kaum Muslimin sebagai balasan atas kekalahan mereka dalam Perang Badar, maka Nabi saw bermusyawarah dengan para sahabatnya, apakah mereka akan bertahan saja di kota Medinah ataukah akan keluar untuk bertempur di luar kota. Meskipun Nabi sendiri lebih condong untuk bertahan di kota Medinah, namun beliau mengikuti pendapat terbanyak yang menghendaki agar menyerang musuh di luar kota. Dengan demikian Rasulullah saw keluar kota ke bukit Uhud dengan pasukan sebanyak 1.000 orang untuk melawan orang Quraisy yang berjumlah lebih dari 3.000 orang. Pasukan Muslimin yang jauh lebih sedikit ini hampir memperoleh kemenangan, tetapi akhirnya suasana berbalik menjadi kegagalan disebabkan kurang sabar mematuhi perintah Rasulullah sebagai komandan dalam peperangan itu. Banyak korban berguguran di sana-sini dan ada pula yang lari ketakutan; Nabi sendiri terdesak dan terancam, bahkan tersiar berita bahwa Nabi saw telah terbunuh. Yang terbunuh sebagai syuhada ialah para sahabatnya seperti Abu Dujanah, Talhah bin 'Ubaidillah, Ummu 'Imarah dan lain-lain yang telah mengorbankan diri dan nyawa mereka sebagai perisai Rasulullah. Terbunuh juga dalam Perang Uhud, Hamzah bin 'Abdul Mutalib, paman Rasul yang dicintainya. Pada ayat 142, Allah mengatakan: "Apakah kamu mengira bahwa kamu akan masuk surga padahal belum nyata bagi Allah orang-orang yang berjihad di antara kamu, dan belum nyata orang-orang yang sabar." Ini adalah satu celaan dan koreksi Tuhan terhadap sebagian kaum Muslimin yang turut dalam Perang Uhud itu, yaitu kepada orang-orang yang semula ingin berperang dengan semangat berapi-api dan mendorong Rasulullah agar keluar kota untuk memerangi pihak Quraisy dan jangan hanya bertahan di kota Medinah saja. Mereka dengan tegas menyatakan sanggup berbuat segala sesuatu untuk menghadapi musuh meskipun mereka akan mati seperti pahlawan-pahlawan Badar. Tetapi nyatanya setelah mereka berada dalam suasana yang sulit dan keadaan gawat, bukan saja mereka kehilangan semangat dan tidak dapat melaksanakan apa yang tadinya mereka nyatakan kepada Rasulullah, bahkan kebanyakan dari mereka sudah kehilangan pegangan, terkecuali sebagian yang memang semangat tempur dan juangnya bernyala-nyala terus, karena keteguhan keyakinan dan keimanan yang tidak dapat digoyahkan oleh keadaan dan suasana apa pun juga. Mereka inilah pembela-pembela Rasulullah, pembela Islam dan kebenaran.

**3:143 (1.073 kar).** Kaum Muslimin sebelum terjadi Perang Uhud berjanji akan mati syahid mengikuti jejak para syuhada Badar. Tetapi mereka tidak menepati janji itu ketika melihat dahsyatnya pertempuran. Sebagai puncak dari kesukaran yang dihadapi oleh kaum Muslimin dalam Perang Uhud, ialah tersiarnya berita Rasulullah telah terbunuh. Ketika itu orang-orang yang lemah imannya ingin memperoleh jasa-jasa baik dari 'Abdullah bin Ubai, kepala kaum munafik di Medinah, agar dia berusaha mendapat perlindungan dari Abu Sufyan, bahkan ada pula yang berteriak seraya berkata: "Kalau Muhammad sudah mati, marilah kita kembali saja kepada agama kita semula." Dalam keadaan kalut sahabat Nabi (Anas bin an-Nadhar) berbicara: "Andaikata Muhammad telah terbunuh, maka Tuhan Muhammad tidak akan terbunuh. Untuk apa kamu hidup sesudah terbunuhnya Rasulullah? Marilah kita terus berperang, meskipun beliau telah mati." Kemudian Anas bin an-Nadhar berdoa meminta ampun kepada Tuhan karena perkataan orang-orang yang lemah iman itu, lalu ia mengambil pedangnya dan terus bertempur sehingga ia mati syahid.

**3:144 (1.091 kar).** Muhammad hanyalah seorang Rasul Allah. Kalau dia mati terbunuh, maka itu adalah hal biasa sebagaimana telah terjadi pula pada nabi-nabi dan rasul-rasul sebelumnya; ada yang mati biasa dan ada yang terbunuh. Mengapa ada di antara kaum Muslimin yang murtad disebabkan mendengar berita Muhammad telah mati terbunuh? Ketahuilah bahwa orang yang murtad tidak akan menimbulkan sesuatu mudarat kepada Allah. Dan Allah akan memberi balasan kepada orang-orang yang bersyukur kepada-Nya. Pengertian bersyukur biasa diartikan terima kasih. Berterima kasih dalam ayat ini bukanlah sekedar ucapan, tetapi dengan suatu perbuatan dan bukti yang nyata. Bersyukur kepada manusia ialah berbuat baik kepadanya sebagai balas jasa, sedang bersyukur kepada Allah ialah berbakti kepada-Nya, sesuai dengan perintah-Nya. Di dalam menegakkan kebenaran, kita harus berusaha dengan sungguh-sungguh, berjuang dengan penuh iman dan kesabaran dan rela menerima segala macam cobaan dan penderitaan. Orang-orang semacam inilah yang benar-benar bersyukur kepada Allah dan yang pasti akan mendapat balasan yang dijanjikan-Nya.

**3:145 (1.442 kar).** Allah menyatakan: "Semua yang bernyawa tidak akan mati melainkan dengan izin-Nya, tepat pada waktunya sesuai dengan yang telah ditetapkan-Nya." Artinya: persoalan mati itu hanya di tangan Tuhan, bukan di tangan siapa-siapa atau di tangan musuh yang ditakuti. Ini merupakan teguran kepada orang-orang mukmin yang lari dari medan Perang Uhud karena takut mati, dan juga merupakan petunjuk bagi setiap umat Islam yang sedang berjuang di jalan Allah. Seterusnya Allah memberikan bimbingan kepada umat Islam bagaimana seharusnya berjuang di jalan Allah dengan firman-Nya (matn 3:145 dikutip lengkap dalam sq, 198 kar Arab — lihat atas). Barang siapa menghendaki pahala dunia, niscaya Kami berikan kepadanya pahala (dunia) itu. Ini berarti setiap orang Islam harus meluruskan dan membetulkan niatnya dalam melaksanakan setiap perjuangan: kalau niatnya hanya sekedar untuk memperoleh balasan dunia, maka biar bagaimanapun besar perjuangannya, maka balasannya hanya sekedar yang bersifat dunia saja. Dan barang siapa yang niatnya untuk mendapat pahala akhirat, maka Allah akan membalasnya dengan pahala akhirat. Allah akan memberi balasan kepada orang-orang yang bersyukur, yaitu orang-orang yang mematuhi perintah-Nya dan selalu mendampingi Nabi-Nya.

### §5.4 — Kemenag ringkas (qurano) vs Wajiz (surahquran), 5/5

| Ayat | qurano (kar) | Wajiz (kar) | Verbatim? | Selisih |
|---|---|---|---|---|
| 3:141 | 206 | 206 | YA | identik (norm-sama) |
| 3:142 | 623 | 623 | YA | identik (norm-sama) |
| 3:143 | 383 | 381 | YA | 2 kar: spasi sebelum koma di qurano ("melihatnya ," / "menyaksikannya ,") |
| 3:144 | 864 | 862 | YA | 2 kar: spasi sebelum koma di qurano ("berlalu ," / "sedikit pun ,") |
| 3:145 | 812 | 812 | YA | "kepadany a" (qurano, spasi di dalam kata) + gaya apostrof/kurung ("al-Isra '/17" qurano vs "al-Isra’/17" Wajiz; "(Lihat:" vs "( Lihat:") |
| **Total** | **2.888** | **2.884** | **5/5** | hanya artefak |

**F-334: TEMUAN BARU — 9 8-gram bersama** (D-4290; **DIADJUDIKASI koordinator 2026-12-01: BUKAN sinyal peminjaman — pengecualian kutipan terjemahan; status F-334 TIDAK BERUBAH**, lihat §9.1 butir 3). Rincian (Wajiz vs blok Mishbah masing-masing ayat):

- **3:141 — 2 8-gram** (Wajiz 206 kar vs blok Mishbah AYAT 139-141 8.224 kar): dua 8-gram yang bertumpang-tindih membentuk **satu rangkaian 9 kata yang sama persis**: "adalah agar Allah membersihkan orang-orang yang beriman dari dosa" — Wajiz posisi kata 8–16, Mishbah posisi kata 566–574 ("...Peristiwa yang terjadi di Uhud itu juga adalah agar Allah membersihkan orang-orang yang beriman dari dosa mereka..."). Rangkaian ini adalah **frasa terjemahan Kemenag atas 3:141 itu sendiri** (bandingkan R33 3:141: "dan agar Allah membersihkan orang-orang yang beriman (dari dosa mereka)"), yang dikutip kedua tafsir sebagai render ayat — bukan uraian komentar yang disalin kata-per-kata. Sesudah kata "dosa" keduanya berpisah (Wajiz: "dan kesalahan mereka"; Mishbah: "mereka, menghilangkan noda-noda...").
- **3:142 — 0 8-gram bersama. 3:143 — 0 8-gram bersama.**
- **3:144 — 1 8-gram** (Wajiz 862 kar vs blok Mishbah AYAT 144 6.406 kar): "dan menjadi murtad? Barang siapa berbalik ke belakang," — Wajiz posisi kata 76–83, Mishbah posisi kata 359–366. Rangkaian ini adalah **render terjemahan Kemenag atas 3:144 itu sendiri** (bandingkan R33 3:144: "...kamu berbalik ke belakang (murtad)? Barang siapa berbalik ke belakang, maka ia tidak akan merugikan Allah sedikit pun."): Wajiz "...lalu kamu berbalik ke belakang meninggalkan Islam dan menjadi murtad? Barang siapa berbalik ke belakang, maka ia tidak akan merugikan Allah sedikit pun..."; Mishbah "...berbalik ke belakang meninggalkan pula agamanya dan menjadi murtad? Barang siapa berbalik ke belakang, dengan meninggalkan agama Allah...". Sesudah koma keduanya berpisah (Wajiz: "maka ia tidak akan merugikan Allah sedikit pun"; Mishbah: "dengan meninggalkan agama Allah...").
- **3:145 — 6 8-gram** (Wajiz 812 kar vs blok Mishbah AYAT 145 6.166 kar), membentuk **dua rangkaian**: (a) rangkaian render ayat "dengan izin Allah, sebagai ketetapan yang telah ditentukan waktunya" (Wajiz kata 26–33, Mishbah kata 54–61) + 8-gram "sebagai ketetapan yang telah ditentukan waktunya sehingga tidak" (Wajiz kata 29–36; Mishbah kata 391–398 — kemunculan kedua di Mishbah, dalam pembahasan malaikat maut); (b) rangkaian "menghendaki pahala dunia, niscaya Kami berikan kepadanya sebagian pahala dunia" (Wajiz kata 57–66, Mishbah kata 65–74) + "dan barang siapa menghendaki pahala akhirat, Kami berikan" (Wajiz kata 73–80, Mishbah kata 76–83). Semuanya adalah **frasa terjemahan Kemenag atas 3:145 itu sendiri** (bandingkan R33 3:145: "...tidak akan mati kecuali dengan izin Allah, sebagai ketetapan yang telah ditentukan waktunya. Barang siapa menghendaki pahala dunia, niscaya Kami berikan kepadanya pahala (dunia) itu, dan barang siapa menghendaki pahala akhirat, Kami berikan (pula) kepadanya pahala (akhirat) itu..."). Nuansa: pada 8-gram keenam ("...waktunya sehingga tidak"), 6 kata pertama adalah frasa terjemahan, sedangkan 2 kata terakhir ("sehingga tidak") adalah lanjutan masing-masing penulis yang kebetulan sama (Wajiz: "sehingga tidak bisa disegerakan..."; Mishbah: "sehingga tidak akan bertambah usia itu...") — rangkaian itu tetap berpusat pada kutipan terjemahan.

**Ringkas = Wajiz verbatim 5/5** (hanya artefak spasi/apostrof — D-4291). Hitungan mentah 9 8-gram pada 3:141/3:144/3:145 tetap tercatat di atas sebagai catatan metode; **F-334 sebagai temuan lab ("ringkas = Wajiz verbatim") tetap berdiri**, dengan catatan adjudikasi ini sebagai **pengecualian kutipan terjemahan** (D-4290, D-4301) — sejalan dengan preseden adjudikasi 3:41–45 (render ayat bukan peminjaman), D-3781 (3:108, parafrase konvergen), dan D-4214 (3:140, kutipan terjemahan Kemenag).

### §5.5 — Jalalayn dan Mokhtasar, 5/5

| Ayat | Jalalayn (kar) | Mokhtasar (kar) |
|---|---|---|
| 3:141 | 180 | 179 |
| 3:142 | 248 | 247 |
| 3:143 | 771 | 396 |
| 3:144 | 595 | 714 |
| 3:145 | 747 | 551 |
| **Total** | **2.541** | **2.087** |

#### Ringkasan isi (kata-kata sendiri)

**Jalalayn 3:141 (180 kar — tersingkat rentang ini, bersama Mokhtasar 179 kar).** "Agar Allah menyucikan orang-orang yang beriman" artinya membersihkan mereka dari dosa dengan musibah yang menimpa diri mereka itu, "serta membinasakan orang-orang yang kafir".

**Jalalayn 3:142 (248 kar).** "Atau" artinya apakah "kamu mengira bahwa kamu akan masuk surga padahal belumlah diketahui oleh Allah orang-orang yang berjihad di antara kamu" — yakni secara lahirnya — "dan belum diketahui-Nya orang-orang yang sabar" dalam menghadapi kesusahan.

**Jalalayn 3:143 (771 kar — terpanjang Jalalayn rentang ini).** "Sesungguhnya dulu kamu mengharapkan" — asalnya *tatamannauna*, lalu salah satu dari ta-nya dibuang — "kematian sebelum kamu menemuinya", artinya kamu pernah mengatakan dulu: "Wahai kiranya kami dapat menemui suatu hari seperti hari perang Badar agar kami menemui mati syahid sebagaimana dialami oleh kawan-kawan kami dulu." "Sekarang kamu telah melihatnya" maksudnya yang menjadi sebab dan asal usulnya yaitu peperangan itu sendiri; "sedangkan kamu menyaksikannya" — dapat merenungkannya bagaimana seharusnya, lalu kenapa kamu dapat dikalahkan? "Dan mengenai kekalahan itu turun ayat bahwa sebabnya ialah tatkala disebarkan berita bahwa Nabi saw. telah terbunuh sementara orang-orang munafik meneriakkan, 'Karena ia telah terbunuh maka kembalilah kalian kepada agama kalian!'" **(Klaim asbab formal baru — lihat §5.8.)**

**Jalalayn 3:144 (595 kar).** "Muhammad itu tidak lain hanyalah seorang rasul yang sebelumnya telah berlalu beberapa orang rasul. Apakah jika ia wafat atau terbunuh" seperti lainnya "kamu berbalik ke belakang" maksudnya kembali menjadi kafir. Kalimat akhir merupakan pertanyaan yang berarti sanggahan, artinya bukankah ia bukan sembahan, kenapa kamu kembali? "Barang siapa yang berbalik ke belakang, murtad, maka tidaklah ia memberi mudarat kepada Allah sedikit pun" — sebaliknya hanya memberi mudarat kepada dirinya sendiri — "dan Allah akan memberi balasan kepada orang-orang yang bersyukur" terhadap nikmat-karunia-Nya.

**Jalalayn 3:145 (747 kar).** "Setiap diri tidaklah akan mati kecuali dengan izin Allah" artinya dengan kada daripada-Nya; "sebagai ketentuan" — mashdar, artinya ketentuan yang telah ditetapkan oleh Allah — "yang telah ditetapkan waktunya" hingga tidak dapat dimajukan atau diundurkan. Lalu kenapa kamu menderita kekalahan, padahal kekalahan itu tidak dapat menolak kematian dan ketabahan takkan dapat mengakhiri kehidupan? "Barang siapa yang menghendaki" dengan amalannya "pahala dunia" artinya balasannya, "Kami berikan itu kepadanya" artinya bagiannya di dunia tetapi di akhirat ia tidak mendapat apa-apa. "Dan barang siapa menghendaki pahala akhirat Kami berikan pula kepadanya" artinya pahalanya; "dan Kami akan memberi balasan kepada orang-orang yang bersyukur".

**Mokhtasar 3:141 (179 kar).** Salah satu hikmahnya ialah membersihkan dosa-dosa orang-orang mukmin, membersihkan barisan mereka dari orang-orang munafik, dan membinasakan serta menyingkirkan orang-orang kafir.

**Mokhtasar 3:142 (247 kar).** Apakah kalian — wahai orang-orang mukmin — mengira bahwa kalian akan masuk surga tanpa ujian dan kesabaran yang memperlihatkan siapa orang-orang yang benar-benar berjihad di jalan Allah dan bersabar terhadap cobaan yang mereka hadapi di medan jihad?

**Mokhtasar 3:143 (396 kar).** Kalian — wahai orang-orang mukmin — pernah berharap untuk bertemu dengan orang-orang kafir supaya kalian bisa menjadi syahid di jalan Allah seperti saudara-saudara kalian yang gugur dalam perang Badar, sebelum kalian bertemu dengan situasi yang memaksa kalian bertaruh nyawa. Nah, dalam perang Uhud ini kalian benar-benar bertemu dengan apa yang kalian harapkan, dan kalian melihatnya secara nyata.

**Mokhtasar 3:144 (714 kar — terpanjang Mokhtasar rentang ini).** Muhammad itu tidak lain hanyalah seorang Rasul sebagaimana rasul-rasul sebelumnya yang telah meninggal dunia atau terbunuh. Apakah jika dia meninggal atau terbunuh maka kalian akan keluar dari agama kalian dan meninggalkan jihad?! Barangsiapa di antara kalian yang keluar dari agamanya, maka ia tidak akan menimpakan mudarat sedikit pun kepada Allah, karena Dia Mahakuat lagi Maha Perkasa; tetapi ia akan mendatangkan mudarat bagi dirinya sendiri dengan menjerumuskan dirinya ke dalam kerugian dunia dan akhirat. Dan Allah akan memberikan balasan yang terbaik kepada orang-orang yang bersyukur kepada-Nya, yaitu dengan meneguhkan hati mereka untuk memegang teguh agama-Nya dan melanjutkan jihad mereka di jalan-Nya.

**Mokhtasar 3:145 (551 kar).** Setiap jiwa tidak akan mati kecuali dengan ketentuan Allah setelah memenuhi jangka waktu yang telah ditetapkan oleh Allah dan Dia jadikan sebagai ajal baginya, tidak lebih dan tidak kurang. Barangsiapa menghendaki ganjaran di dunia dengan amal perbuatannya, Kami akan memberikannya menurut kadar yang telah ditetapkan untuknya, dan tidak ada bagian untuknya di akhirat. Dan barangsiapa menghendaki ganjaran Allah di akhirat, Kami akan memberikannya. Dan Kami akan memberikan balasan yang sangat besar bagi orang-orang yang bersyukur kepada Rabb mereka.

**Wajiz — catatan tambahan (D-4289).** Wajiz 3:141: kegagalan umat Islam dalam Perang Uhud adalah agar Allah membersihkan orang-orang yang beriman dari dosa dan kesalahan mereka, dan membinasakan, mengurangi sedikit demi sedikit jumlah orang-orang kafir. Wajiz 3:142: prinsip umum perjuangan untuk mendapatkan surga; jihad ada empat macam — berperang untuk menegakkan Islam dan melindungi orang Islam; memerangi hawa nafsu; mendermakan harta benda untuk kebaikan Islam dan umat Islam; atau memberantas kejahatan dan menegakkan kebenaran — dan sabar dalam berjihad adalah syarat keberhasilan. Wajiz 3:143: kritik bagi orang-orang yang meninggalkan medan Perang Uhud padahal telah berjanji siap mati syahid sebagaimana syuhada Badar; mereka benar-benar mengharapkan mati syahid sebelum menghadapinya dalam Perang Uhud, maka sekarang mereka sungguh telah melihatnya, yakni apa yang mereka harapkan itu, dan menyaksikannya, yakni kematian itu dengan mata kepala. Wajiz 3:144: ketika beredar berita Nabi gugur dalam Perang Uhud, pasukan muslim yang imannya lemah meninggalkan medan perang, bahkan ada yang kembali kafir dan minta perlindungan Abu Sufyan; Nabi Muhammad hanyalah seorang Rasul yang suatu saat pasti akan meninggal dunia sebagaimana sebelumnya telah berlalu beberapa rasul, baik karena terbunuh atau sakit biasa; barang siapa berbalik ke belakang, ia tidak akan merugikan Allah sedikit pun, tetapi ia sendiri yang akan rugi dan celaka karena kembali kepada kesesatan; Allah akan memberi balasan kepada orang yang bersyukur, yang tetap mempertahankan iman dan melaksanakan tugas dengan baik dalam situasi terancam sekalipun. Wajiz 3:145: sebagian pasukan muslim lari dari medan Perang Uhud karena takut mati; mereka lupa bahwa setiap yang bernyawa tidak akan mati dengan sebab apa pun kecuali dengan izin Allah, sebagai ketetapan yang telah ditentukan waktunya, sehingga tidak bisa disegerakan dengan tetap bertahan dalam medan pertempuran atau ditunda dengan meninggalkan medan perang; barang siapa berperang dan berusaha karena menghendaki pahala dunia, niscaya Kami berikan kepadanya sebagian pahala dunia itu bagi siapa yang Kami kehendaki; dan barang siapa menghendaki pahala akhirat, Kami berikan pula kepadanya pahala akhirat itu sebagai anugerah Kami atas syukur mereka yang telah menggunakan nikmat Kami sebagaimana seharusnya; dan pasti Kami akan memberi balasan kebaikan kepada orang-orang yang bersyukur (Lihat: Surah al-Isra'/17: 18-19).

### §5.6 — Shihab vs Muntakhab (D-1472)

| Ayat | Shihab (kar) | Muntakhab (kar) | Verbatim? |
|---|---|---|---|
| 3:141 | 323 | 324 | TIDAK (strong) |
| 3:142 | 213 | 214 | TIDAK (strong) |
| 3:143 | 241 | 242 | TIDAK (strong) |
| 3:144 | 740 | 741 | TIDAK (strong) |
| 3:145 | 390 | 391 | TIDAK (strong) |
| **Total** | **1.907** | **1.912** | **5/5 strong** |

**D-1472 kini 179/179 strong** (174+5). Selisih verbatim di kelima ayat hanya titik akhir "." di Muntakhab (Shihab tanpa titik akhir) — dikupas strong-normalizer. Catatan: Shihab 3:144 memuat "para perang Uhud" (bukan "pada perang Uhud") — ada di Shihab DAN di Muntakhab (strong match dipertahankan).

### §5.7 — Ujaran malaikat 3:47 (E8) — TETAP TERBUKA

Hitung "malaikat" (case-insensitive) per tafsir per ayat:

| Tafsir | 3:141 | 3:142 | 3:143 | 3:144 | 3:145 | Total |
|---|---|---|---|---|---|---|
| Hamka | 0 | 0 | 0 | 1 | 0 | 1 |
| Mishbah | 0* | 0 | 0 | 0 | 2 | 2 |
| Tahlili | 0 | 0 | 0 | 0 | 0 | 0 |
| Jalalayn | 0 | 0 | 0 | 0 | 0 | 0 |
| Mokhtasar | 0 | 0 | 0 | 0 | 0 | 0 |
| Wajiz | 0 | 0 | 0 | 0 | 0 | 0 |

\* Hit Mishbah blok gabung AYAT 139-141 ×1 sudah tercatat di dossier 3:136–140 (pembahasan *syuhadāʾ* 3:140: "para malaikat menghadiri kematiannya") — **bukan hit baru rentang ini, jangan hitung ganda**.

"Jibril" (case-insensitive) = **0 di semua tafsir rentang ini**. **E8 tetap TERBUKA s.d. 3:145** (D-4293). Tiga hit "malaikat" baru rentang ini diperiksa konteksnya satu per satu — ketiganya BUKAN tutup ujaran 3:47: (a) Hamka 3:144: "Maka bukanlah dia malaikat, atau jin" — penegasan Muhammad manusia biasa, bukan malaikat; (b) Mishbah AYAT 145 ×2: "malaikat maut" — malaikat yang diperintahkan Allah mencabut nyawa atas izin-Nya (sekali dalam uraian ajal, sekali dalam jawaban Sya'rawi tentang bunuh diri) — pembahasan kematian/ajal 3:145, bukan ujaran 3:47.

### §5.8 — Asbab al-nuzul (10 pola)

Kesepuluh pola diterapkan pada Hamka, Mishbah, tahlili (equran + surahquran), ringkas/Wajiz, Jalalayn, Mokhtasar, Shihab, Muntakhab: "asbab", "sebab turun", "turun berkenaan dengan", "diturunkanlah ayat ini", "turunnya ayat", "sebab", "diturunkan", "turunlah ayat", "ayat ini turun", "turun ketika". **TIGA klaim formal baru ditemukan:**

1. **Jalalayn 3:143 — "Dan mengenai kekalahan itu turun ayat bahwa sebabnya ialah tatkala disebarkan berita bahwa Nabi saw. telah terbunuh sementara orang-orang munafik meneriakkan, 'Karena ia telah terbunuh maka kembalilah kalian kepada agama kalian!'"** (pola "sebab" ×2 — "yang menjadi sebab dan asal usulnya" dan "bahwa sebabnya ialah..."; konstruksi "turun ayat" menyatakan turunnya ayat berkenaan dengan kekalahan). Klaim asbab formal baru untuk **3:143**, dicatat sebagai **TAHAN DRAF** sampai verifikasi dari sumber asbab primer (§11 C) (D-4292).
2. **Hamka 3:144 — "Setelah beberapa tahun sesudah ayat ini turun, karena peperangan Uhud, memang Rasulullah s.a.w. wafat"** (pola "ayat ini turun" ×1). Klaim asbab formal baru untuk **3:144**, dicatat sebagai **TAHAN DRAF** (§11 C) (D-4292). Catatan adjudikasi: kalimat ini titik beratnya kronologis (jarak bertahun-tahun antara turunnya ayat dan wafatnya Rasulullah, dalam uraian reaksi Umar) — tetapi anak kalimatnya mengatribusikan turunnya ayat kepada peperangan Uhud ("karena peperangan Uhud"); dicatat sebagai klaim asbab dengan catatan kronologis ini, dan diserahkan ke koordinator apakah bobotnya asbab atau semata kronologi.
3. **Hamka 3:145 — "Ayat ini pada permulaan turunnya disebabkan oleh dua macam pejuang di peperangan Uhud itu: yang setengah berjuang terus karena mengharap dunia, lalu ditinggalkannya pos tempat berjaga, karena mengejar keuntungan benda. Yang setengah lagi kucar-kacir mendengar berita, bahwa Rasulullah telah mati."** (pola "turunnya" dalam "permulaan turunnya disebabkan oleh..." — varian morfologis pola "turunnya ayat"; "disebabkan oleh" menyatakan sebab turun). Klaim asbab formal baru untuk **3:145**, dicatat sebagai **TAHAN DRAF** (§11 C) (D-4292). Catatan: "dua macam pejuang" di sini adalah dua motif (mengejar dunia vs tegak membela Rasul) — uraian sesudahnya menyebut tiga kelompok (pemburu dunia yang meninggalkan pos; yang kocar-kacir mendengar berita; yang tegak membela Rasul), dengan dua kelompok pertama digolongkan "mengejar dunia".

**Narasi implisit (tanpa frasa "turun") — tidak ada yang baru rentang ini.**

**Hit-hit lain adalah pemakaian biasa, BUKAN klaim asbab:** "sebab" di Hamka (141: 4, 142: 2, 143: 1, 144: 2, 145: 6) semuanya kausal ("Apa sebab jadi demikian? Kemenangan mereka dalam peperangan Uhud itu menyebabkan mereka pada mulanya menjadi sombong"; "Sebab syurga itu meminta pengurbanan"; "sebab: 'Tidak lain Muhammad itu...'"; "Sebab atas kesepakatan bersama tampil ke muka Khalid bin Walid..."; "sebab maut itu adalah kitab yang telah tertulis"; "akan mati karena sebab yang lainnya"); "sebab" di Mishbah AYAT 143 ×3 ("sebab-sebab yang mengantar kamu meraih kemuliaan itu" — kausal) dan AYAT 145 ×4 ("dijadikan sebab untuk mengelak dari pertempuran", "menjadi sebab keselamatan", "tidak menjadi sebab panjang atau pendeknya usia", "dengan satu dan lain sebab" — kausal); "sebab" di tahlili 3:142 ×1 ("disebabkan kurang sabar mematuhi perintah Rasulullah" — kausal) dan 3:144 ×1 ("disebabkan mendengar berita Muhammad telah mati terbunuh" — kausal); "sebab" di Wajiz 3:145 ×1 dan ringkas 3:145 ×1 ("tidak akan mati dengan sebab apa pun kecuali dengan izin Allah" — kausal). Hit "turun" di Hamka 3:145 ×1 lain adalah substring **"keturunan"** ("merusakkan tanam-tanaman dan anak keturunan") — bukan kata nuzul. "diturunkan" (case-insensitive) = **0 di seluruh segmen Hamka rentang ini**. Pola "asbab", "sebab turun", "turun berkenaan dengan" (bentuk eksak), "diturunkanlah ayat ini", "turunnya ayat" (bentuk eksak), "diturunkan", "turunlah ayat", "turun ketika" = **0 hit** di semua tafsir rentang ini.

**Klaim kronologi nuzul baru yang terpisah: tidak ada** (butir Hamka 3:144 di atas dicatat sebagai klaim asbab dengan catatan kronologis, bukan sebagai klaim kronologi terpisah).

Semua asbab tetap TAHAN DRAF sampai verifikasi dari sumber asbab primer (§11 C).

## §6 — Keputusan dan status akhir

| Butir | Status |
|---|---|
| Token | 82 (6/13/12/27/24); kumulatif Surah 3 = 2.402; Juz 4 = 825; total lab = 8.518 + 29 Fatihah |
| Akar baru | 1 (m-ḥ-ṣ); total lab 537 → 538 (528 T, 10 D) |
| Saksi ẓarf baru | 0 — *walammā* 3:142:6 = fungsi, bukan saksi (D-1509); saksi bebas berikutnya tetap 99 |
| Halaman | **68 BARU (dibuka 3:141)** |
| Rukuk | **56 BARU (dibuka 3:144)** |
| Rubʿ | 27 berlanjut (dibuka 3:133) |
| Bimas | GAGAL ke-29; lubang 130 ayat (3:16–145); 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Hamka | 5/5 (27.814 kar; proper formula 26.885 kar; halaman 934–945; `(pangkal ayat 141)` = 1 — kutipan silang QS 4:141, bukan penanda segmen) |
| Mishbah | 5/5 HADIR (141 blok gabung 139–141; 142/143/144/145 masing-masing blok sendiri — SEIMBANG penuh untuk 142–145); KELOMPOK VIII berlanjut |
| Tahlili | 5/5 (pola Arab MUNCUL di 3:145: eq 0 vs sq 198 kar Arab; 141–143 hanya selisih diakritik/kutip; 144 norm-sama) |
| Ringkas | 5/5 (= Wajiz verbatim; F-334 TEMUAN BARU 9 8-gram — pengecualian kutipan terjemahan; status TIDAK BERUBAH, DIADJUDIKASI) |
| Jalalayn | 5/5 |
| Mokhtasar | 5/5 |
| D-1472 | 179/179 strong |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah) |
| E8 | TERBUKA s.d. 3:145 (3 hit "malaikat" baru, ketiganya bukan tutup 3:47; "Jibril" = 0) |
| Asbab | 3 klaim formal baru (Jalalayn 3:143, Hamka 3:144, Hamka 3:145 — TAHAN DRAF) |
| Nomor D berikutnya | D-4302 |

## §7 — Butir DRAF (D-4229–D-4301, 73 butir)

### §7.1 — Teks dan terjemahan (D-4229–D-4248)

| No. | Butir | Bukti |
|---|---|---|
| D-4229 | Token 6/13/12/27/24 = 82; kumulatif Surah 3 = 2.402; Juz 4 = 825; total lab = 8.518 + 29 Fatihah; spasi mentah 87 − 5 tanda mandiri = 82 | §3.1 |
| D-4230 | Codepoint rentang ini + kumulatif Surah 3 (U+06E2 23, U+06E6 20→22, U+0654 24→26, U+06E5 18, U+06E7 6, U+06ED 1; syaddah 23, dagger 9, waslah 17, maddah 1, U+06DF 4, sukun 44, fathatan 3, dammatan 2, kasratan 1, tatweel 2) | §3.2; `analisis-teks-3-141-145-posisi.json` |
| D-4231 | QC tatweel 3:141 kata #6 `l-kāfirīna` (+1); 3:142 kata #10 `jāhadū`, #13 `l-ṣābirīna` (+2) | §3.8(a) |
| D-4232 | QC tatweel 3:144 kata #16 `aʿqābikum`, #27 `l-shākirīna` (+2); 3:145 kata #9 `kitāban`, #24 `l-shākirīna` (+2); QC strict 1/5 (hanya 3:143); total 7 tatweel tambahan; seri Surah 3: 34/145 | §3.8(a) |
| D-4233 | AQC U+06ED 3:144 kata #4 `rasūlun` (+1, sesudah ḍammatan), kata #24 `shayʾan` (+1, sesudah fatḥatan) | §3.8(b) |
| D-4234 | AQC U+06ED 3:145 kata #9 `kitāban`, kata #10 `muʾajjalan` (+2, sesudah fatḥatan); kata #20 `l-ākhirati`: AQC membuang tatweel + mengganti U+0654 dengan hamzah polos; AQC strict 3/5 (141, 142, 143) | §3.8(b) |
| D-4235 | Bimas gagal ke-29 (403 ×2, badan 34 byte `{"code":403,"message":"Forbidden"}`; shell Angular 4.999 byte); lubang 130 ayat (3:16–145) | §3.3–§3.5; `bimas-3-141-attempt.json`, `bimas-quran-3-141-attempt.json`, `bimas-site-3-attempt-136-140.html` (nama berkas warisan skrip; isi = percobaan sesi ini) |
| D-4236 | Saheeh `<sup>` 0 semua ayat; petik 0 semua ayat; 3:142 berakhir "?" (tanda tanya) | §3.6, §3.8(d) |
| D-4237 | R33 `<sup>`: 142 = 1, 144 = 1, lain 0; petik 0; pra-2019: 0 sup, 0 petik | §3.7, §3.8(e) |
| D-4238 | Waqf 3:144 ۚ sesudah kata QAC #9; ۚ sesudah kata QAC #16; ۗ sesudah kata QAC #24 | §3.1 |
| D-4239 | Waqf 3:145 ۗ sesudah kata QAC #10; ۚ sesudah kata QAC #22 | §3.1 |
| D-4240 | Waqf 3:141/3:142/3:143 — tidak ada tanda mandiri | §3.1 |
| D-4241 | Halaman 68 BARU (dibuka 3:141); 3:141–145 semua halaman 68 | §3.8(f) |
| D-4242 | Rukuk 56 BARU (dibuka 3:144); 3:141–143 rukuk 55, 3:144–145 rukuk 56 | §3.8(f) |
| D-4243 | Rubʿ 27 berlanjut; hizb 7 berlanjut | §3.8(f) |
| D-4244 | Waqf kumulatif 628 (ۖ199/ۗ167/ۚ222/ۙ6/ۘ4/ۛ4/۞26); Surah 3 saja 138 | §3.8(f) |
| D-4245 | Bayna tombol mentah = QAC 5/5 tanpa gabung (6/13/12/27/24) | §3.8(c) |
| D-4246 | R33 vs pra-2019: 141 "dan agar" vs "Dan agar"; 142 "di antara kamu" vs "diantaramu"; 143 "Dan kamu benar-benar/maka (sekarang) kamu sungguh," vs "Sesungguhnya kamu/(sekarang) sungguh kamu"; 144 "Dan Muhammad hanyalah seorang Rasul; sebelumnya telah berlalu beberapa Rasul/Barang siapa/maka ia tidak akan merugikan Allah sedikit pun. Allah akan memberi balasan kepada orang yang bersyukur." vs "Muhammad itu tidak lain hanyalah seorang rasul, sungguh telah berlalu sebelumnya beberapa orang rasul/Barangsiapa yang/maka ia tidak dapat mendatangkan mudharat kepada Allah sedikitpun, dan Allah akan memberi balasan kepada orang-orang yang bersyukur."; 145 "Dan setiap yang bernyawa tidak akan mati kecuali/pahala (dunia) itu/pahala (akhirat) itu, dan Kami" vs "Sesuatu yang bernyawa tidak akan mati melainkan/pahala dunia itu/pahala akhirat itu. Dan kami" | §3.7 |
| D-4247 | Hitungan codepoint rentang: syaddah 23, dagger 9, waslah 17, maddah 1, U+06DF 4, sukun 44, fathatan 3, dammatan 2, kasratan 1, U+0654 2, tatweel 2, U+06E6 2 | §3.2 |
| D-4248 | Tatweel Tanzil 2 pada rentang ini (3:144 kata #24 `shayʾan`, 3:145 kata #20 `l-ākhirati`); tatweel Tanzil Surah 3 NAIK 30 → 32 | §3.2 |

### §7.2 — Anotasi (D-4249–D-4266)

| No. | Butir | Bukti |
|---|---|---|
| D-4249 | ʾ-l-h ×5 DRAF (3:141:2, 3:142:8, 3:144:23, 3:144:26, 3:145:8) — A1 TAHAN DRAF | §4.1–§4.2 |
| D-4250 | Akar baru m-ḥ-ṣ (*yumaḥḥiṣu*, 3:141:1; QAC-verif 3:154:68 tulen; FP 4:24:1 = ḥ-ṣ-n, 4:121:7 = ḥ-y-ṣ, 59:14:7 = ḥ-ṣ-n) | §4.3, §4.7 |
| D-4251 | m-w-t dua lema (mawt 3:143:4; māta 3:144:11, 3:145:5) | §4.2 |
| D-4252 | *muḥammadun* 3:144:2 = nama diri (PN tanpa akar); Bayna-r ḥ-m-d dicatat | §4.1, §4.6 |
| D-4253 | *walammā* 3:142:6 (CIRC + T, tanpa akar) = fungsi, bukan saksi (D-1509; preseden 2:246:44, 3:36:1, 3:52:1) | §4.5 |
| D-4254 | *qabli* 3:143:6 dan *qablihi* 3:144:8 = kata benda genitif, bukan LOC — bukan lokus ẓarf | §4.5 |
| D-4255 | *bi-idhni* 3:145:7 (ʾ-dh-n) berkonten; bukan lokus *idh* ẓarf | §4.5 |
| D-4256 | Tidak ada lokus *idh*/*wa-idh* pada rentang ini; aturan maju D-1509/B5 tidak terpicu; saksi bebas tetap 99 | §4.5 |
| D-4257 | Bayna: 0 mismatch; 1 Bayna-r pada lokus QAC-tanpa-akar (3:144:2 ḥ-m-d) | §3.8(c), §4.7 |
| D-4258 | QAC 82/82 halaman morfologi berhasil (tanpa kekurangan) | §4.7 |
| D-4259 | j-n-n 3:142:5 (*l-jannata*) PN berakar → berkonten (preseden *Allāh* PN berakar) | §4.6 |
| D-4260 | Dua lokus satu lema: r-s-l *rasūl* (3:144:4, 3:144:9); q-l-b *inqalaba* (3:144:14, 3:144:18); ʿ-q-b *ʿaqib* (3:144:16, 3:144:20); ʿ-l-m *ʿalima* (3:142:7, 3:142:12); k-w-n *kāna* (3:143:2, 3:145:2); r-w-d *arāda* (3:145:12, 3:145:18); th-w-b *thawāb* (3:145:13, 3:145:19); ʾ-t-y *ātā* (3:145:15, 3:145:21); j-z-y *jazā* (3:144:25, 3:145:23); sh-k-r *shākir* (3:144:27, 3:145:24) | §4.2 |
| D-4261 | 36 akar berbeda, 37 lema; komposisi 52 berkonten (47 T + 5 D) + 29 fungsi + 1 nama diri | §4.2 |
| D-4262 | Terjemahan lema m-ḥ-ṣ (DIKUNCI koordinator 2026-12-01): "membersihkan / menyaring (dengan ujian)" | §4.8 |
| D-4263 | m-ḥ-q sudah ada (TERVALIDASI, Baqarah 2:276:1, dossier 2:273–277); j-h-d sudah ada (TERVALIDASI, 2:218:6, dossier 2:217–221) — bukan akar baru | §4.4 |
| D-4264 | 0-hit pola eksak atas 616 berkas `.md`: hanya m-ḥ-ṣ 0-hit; 35 akar lain HIT | §4.3–§4.4 |
| D-4265 | Hit terkecil yang HIT: j-h-d 2, m-ḥ-q 2, th-w-b 5 — ketiganya pencatatan akar lab yang sah | §4.4 |
| D-4266 | Tidak ada lokus *kullamā*/*ṣ-l-w*/*f-ʾ-y*/*nidāʾ* pada rentang ini (B4, A11, F4, B3 tidak terpicu) | §2 |

### §7.3 — Tafsir (D-4267–D-4292)

| No. | Butir | Bukti |
|---|---|---|
| D-4267 | Hamka 3:141 — seleksi sejarah; saringan mukmin, sapu habis kafir; 70 syuhada; 6.635 kar, proper formula 6.372, hal. 934–937 | §5.1.3 |
| D-4268 | Hamka 3:141 blok kutip tengah 2.661 kar (terjemahan 142–148 + derau OCR + marker 937); komentar murni ≈ 3.944 kar, bukan 6.372 kar formula | §5.1.1 |
| D-4269 | Hamka 3:142 — syurga meminta jihad + sabar; *walammā yaʿlamillāh* = membuktikan; guru yang difitnah; anomali "Ayat 148"; 3.050 kar, proper 2.860, hal. 937–938 | §5.1.1, §5.1.3 |
| D-4270 | Hamka 3:143 — semangat sebelum perang vs kenyataan; Hamzah + 69 mujahid; Abu Amir; 1.924 kar, proper 1.798, hal. 938–939 | §5.1.3 |
| D-4271 | Hamka 3:144 — Muhammad bukan malaikat/jin; pemujaan orang; Mu'tah (Zaid, Ja'far, Abdullah bin Rawahah, Khalid); Umar + Abu Bakar; 6.946 kar, proper 6.803, hal. 939–941 | §5.1.3, §5.7 |
| D-4272 | Hamka 3:145 — dua tafsir (peringatan + perangsang); iradah menentukan nilai hidup/mati; dua macam pejuang; Anas bin Nadhr; 9.259 kar, proper 9.052, hal. 941–945 | §5.1.3, §5.8 |
| D-4273 | Hamka: `(pangkal ayat 141)` = 1 di seluruh berkas (2053534, kutipan silang QS 4:141 — bukan penanda segmen); D-3902/D-3903 tetap TERBUKA (halaman 901 = 0) | §5.1.1 |
| D-4274 | Hamka: header halaman 268 kar (10 marker); ekor kutipan 661 kar; Arab 0; total 27.814 kar, proper formula 26.885 kar | §5.1.1 |
| D-4275 | Mishbah 3:141 memakai blok gabung 139–141 (norm 8.224 kar; proper ≈ 7.925 kar bersama 139+140+141 — DIKUNCI dossier lalu) | §5.2.1–§5.2.2 |
| D-4276 | Mishbah AYAT 142 blok sendiri (norm 2.545 kar; kepala 110; proper ≈ 2.435 kar; *lammā* = menafikan masa lalu, diharapkan masa datang; waw = bersama; sabar syarat jihad) | §5.2.1–§5.2.2 |
| D-4277 | Mishbah AYAT 143 blok sendiri (norm 2.216 kar; kepala 106; proper ≈ 2.110 kar; kecaman; hadis jangan mengharap bertemu musuh, HR. Bukhari dan Muslim) | §5.2.1–§5.2.2 |
| D-4278 | Mishbah AYAT 144 blok sendiri (norm 6.406 kar; kepala 125; ekor " 4"; proper ≈ 6.279 kar; 10–30 orang bertahan; Umar–Abu Bakar; *inqalabtum ʿalā aʿqābikum*; Thanthawi; *unẓur ilā al-maqāl*) | §5.2.1–§5.2.2 |
| D-4279 | Mishbah AYAT 145 blok sendiri (norm 6.166 kar; kepala 139; ekor header 146 45 kar + " 4"; proper ≈ 5.980 kar; al-Biqa'i; Sya'rawi; malaikat maut ×2; al-Isra' 17:18–19; dunia ladang akhirat; caveat kalimat "Bukankah" terputus header) | §5.2.1–§5.2.2 |
| D-4280 | Mishbah pdftotext AYAT 141 = 0, 142 = 1, 143 = 0, 144 = 1, 145 = 0, 146 = 1 — pdftotext BUKAN saksi pengganti | §5.2.3 |
| D-4281 | Tahlili 3:141 (1.836 kar; emas diuji; Hamra'ul Asad) | §5.3 |
| D-4282 | Tahlili 3:142 (2.522 kar — terpanjang; musyawarah; 1.000 vs 3.000+; Abu Dujanah, Talhah, Ummu Imarah; Hamzah) | §5.3 |
| D-4283 | Tahlili 3:143 (1.073 kar; Abdullah bin Ubai; Anas bin an-Nadhar) | §5.3 |
| D-4284 | Tahlili 3:144 (1.091 kar; syukur = perbuatan) | §5.3 |
| D-4285 | Tahlili 3:145 (1.442 kar; matn Arab 198 kar — pola Arab MUNCUL) | §5.3 |
| D-4286 | Tahlili eq vs sq: pola Arab MUNCUL di 3:145 (eq 0 vs sq 198 kar Arab; eq "..." + "(Ali 'Imran/3:145)" + artefak "¦"); 141–143 hanya selisih diakritik/kutip; 144 norm-sama | §5.3 |
| D-4287 | Jalalayn 141–145 (180/248/771/595/747; 143 klaim asbab baru; 141 tersingkat 180 kar) | §5.5, §5.8 |
| D-4288 | Mokhtasar 141–145 (179/247/396/714/551) | §5.5 |
| D-4289 | Wajiz 3:141 (membersihkan + membinasakan) + 3:142 (jihad 4 macam; sabar syarat jihad) + 3:143 (kritik; kematian dengan mata kepala) + 3:144 (berita Nabi gugur; murtad; syukur) + 3:145 (takut mati; pahala dunia/akhirat; al-Isra' 17:18–19) | §5.5 |
| D-4290 | F-334 TEMUAN BARU: 9 8-gram bersama ringkas–Mishbah (2 di 3:141, 1 di 3:144, 6 di 3:145) — semuanya frasa terjemahan Kemenag atas ayat itu sendiri; pengecualian kutipan terjemahan diterapkan; status F-334 TIDAK BERUBAH (DIADJUDIKASI koordinator 2026-12-01) | §5.4 |
| D-4291 | Ringkas = Wajiz verbatim 5/5 (artefak: 143/144 spasi sebelum koma di qurano; 145 "kepadany a" + gaya apostrof/kurung) | §5.4 |
| D-4292 | Asbab: TIGA klaim formal baru — Jalalayn 3:143 ("Dan mengenai kekalahan itu turun ayat bahwa sebabnya ialah tatkala disebarkan berita bahwa Nabi saw. telah terbunuh..."); Hamka 3:144 ("Setelah beberapa tahun sesudah ayat ini turun, karena peperangan Uhud..."); Hamka 3:145 ("Ayat ini pada permulaan turunnya disebabkan oleh dua macam pejuang di peperangan Uhud itu") — ketiganya TAHAN DRAF (§11 C) | §5.8 |

### §7.4 — Validasi (D-4293–D-4301)

| No. | Butir | Bukti |
|---|---|---|
| D-4293 | E8 tetap TERBUKA s.d. 3:145 (3 hit "malaikat" baru — Hamka 3:144 ×1, Mishbah 145 ×2 — ketiganya bukan tutup 3:47; "Jibril" = 0; hit Mishbah 139–141 sudah tercatat dossier lalu) | §5.7 |
| D-4294 | 1 akar baru (m-ḥ-ṣ); total lab 537 → 538 (528 T, 10 D) | §4.3 |
| D-4295 | Tidak ada saksi ẓarf baru; *walammā* bukan saksi; saksi bebas tetap 99 | §4.5 |
| D-4296 | Bimas gagal ke-29; lubang 130 ayat (3:16–145) | §3.4, §6 |
| D-4297 | D-1472 179/179 strong | §5.6 |
| D-4298 | D-1503 tidak berubah (98/773 strip-۞, 97/772 keep-۞); 86 frasa unik (2-kata 36 + 3-kata 50) | §8 |
| D-4299 | Batas mushaf baru: halaman 68 (dibuka 3:141), rukuk 56 (dibuka 3:144); rubʿ 27 berlanjut | §3.8(f) |
| D-4300 | Mishbah 5/5 HADIR (141 blok gabung 139–141; 142/143/144/145 masing-masing blok sendiri — SEIMBANG penuh untuk 142–145) | §5.2 |
| D-4301 | Ringkas = Wajiz verbatim 5/5; F-334 temuan baru 9 8-gram (pengecualian kutipan terjemahan; status tidak berubah — DIADJUDIKASI) | §5.4 |

## §8 — Paralelisme (D-1503)

**D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Kelima ayat grup ukuran 1 (tidak ada ayat-identik baru). Frasa unik (kata-murni, 1/1) rentang ini: **86** — 2-kata 36 + 3-kata 50 (3:141 = 6, 3:142 = 5, 3:143 = 16, 3:144 = 35, 3:145 = 24). Tautan terkuat:

- **3:141** ≡ 3:140 — *alladhīna āmanū* 184/184 (182 ayat); *waliyumaḥḥiṣa l-lahu alladhīna āmanū wayamḥaqa l-kāfirīna* 1/1 (seluruh ayat unik).
- **3:142** ≡ 2:214 — *am ḥasib'tum an tadkhulū l-jannata* 3/3 (2:214, 3:142, 9:16); *tadkhulū l-jannata walammā* 2/2; ≡ 9:16 — *alladhīna jāhadū minkum* 2/2; *walammā yaʿlami l-lahu* 2/2; *yaʿlami l-lahu* 6/6 (3:142, 4:63, 8:70, 9:16, 24:63, 33:18).
- **3:143** ≡ 2:50/2:55 — *wa-antum tanẓurūna* 3/3; ≡ 14:17 — *l-mawta min* 2/2; *min qabli* 92/92 (92 ayat).
- **3:144** ≡ 5:75 — *rasūlun qad khalat min qablihi* 2/2; *illā rasūlun* 2/2; *min qablihi l-rusulu* 2/2; ≡ 2:143 — *yanqalib ʿalā ʿaqibayhi* 2/2; *ʿalā ʿaqibayhi* 3/3 (2:143, 3:144, 8:48); *ʿalā aʿqābikum* 3/3 (3:144, 3:149, 23:66).
- **3:145** ≡ 10:100 — *wamā kāna linafsin an tamūta* 2/2; *kāna linafsin an* 2/2; ≡ 42:20 — *nu'tihi min'hā* 3/3 (3:145, 42:20 — kata-murni 3/3, 2 ayat); *l-dun'yā nu'tihi min'hā* 2/2; *thawāba l-dun'yā* 4/4 (3:145, 3:148, 4:134); *thawāba l-ākhirati* 2/2 (3:145, 3:148); *waman yurid thawāba* 2/2 dalam 1 ayat (3:145, dua kemunculan).

## §9 — Putusan koordinator (DIKUNCI koordinator 2026-12-01)

### §9.1 — Putusan umum

1. **Satu akar baru — DIKUNCI sebagai TERVALIDASI** — m-ḥ-ṣ (*yumaḥḥiṣu*, 3:141:1; total lab 537 → **538**; 528 T, 10 D) — **beserta terjemahan lema §4.8** ("membersihkan / menyaring (dengan ujian)"). 0-hit pola eksak diverifikasi ulang koordinator (D-4250, D-4264); verifikasi Tanzil-wide: tulen 3:154:68; FP 4:24:1 = ḥ-ṣ-n, 4:121:7 = ḥ-y-ṣ, 59:14:7 = ḥ-ṣ-n (D-4250).
2. **Asbab baru — TAHAN DRAF (3 klaim) — DIKUNCI.** Jalalayn 3:143 ("Dan mengenai kekalahan itu turun ayat bahwa sebabnya ialah tatkala disebarkan berita bahwa Nabi saw. telah terbunuh..."); Hamka 3:144 ("Setelah beberapa tahun sesudah ayat ini turun, karena peperangan Uhud..." — **putusan bobot: dicatat sebagai klaim asbab (TAHAN DRAF) DENGAN catatan bobot kronologis** — kalimat ini memang mengatribusikan turunnya ayat kepada peperangan Uhud ("karena peperangan Uhud"), sehingga termasuk daftar asbab; komponen kronologisnya ("Setelah beberapa tahun sesudah ayat ini turun ... wafat") dicatat juga sebagai klaim kronologi nuzul (TAHAN DRAF) dalam entri D-4292 yang sama); Hamka 3:145 ("Ayat ini pada permulaan turunnya disebabkan oleh dua macam pejuang di peperangan Uhud itu"). Ketiganya TAHAN DRAF sampai verifikasi dari sumber asbab primer (§11 C) (D-4292).
3. **F-334 temuan baru — DIADJUDIKASI: BUKAN sinyal peminjaman; status F-334 TIDAK BERUBAH.** 9 8-gram bersama ringkas–Mishbah (2 di 3:141, 1 di 3:144, 6 di 3:145) semuanya adalah **frasa terjemahan Kemenag atas ayat itu sendiri** (bandingkan R33 3:141/3:144/3:145), dikutip kedua tafsir sebagai render ayat, bukan uraian komentar yang disalin. Buktinya: sesudah rangkaian bersama keduanya berpisah dengan wording mandiri (3:141 sesudah "dosa": Wajiz "dan kesalahan mereka" vs Mishbah "mereka, menghilangkan noda-noda..."; 3:144 sesudah koma: Wajiz "maka ia tidak akan merugikan Allah sedikit pun" vs Mishbah "dengan meninggalkan agama Allah..."; 3:145 rangkaian (b) sesudah "dunia itu": Wajiz "bagi siapa yang Kami kehendaki" vs Mishbah "apa yang Kami kehendaki bagi siapa yang Kami kehendaki"). Sejalan dengan preseden adjudikasi 3:41–45 (render ayat bukan peminjaman), D-3781 (3:108, parafrase konvergen), dan D-4214 (3:140, kutipan terjemahan Kemenag). Hitungan mentah 9 8-gram tetap tercatat di §5.4 sebagai catatan metode (D-4290); **F-334 sebagai temuan lab ("ringkas = Wajiz verbatim") tetap berdiri**, dengan catatan adjudikasi ini sebagai **pengecualian kutipan terjemahan** (D-4290, D-4301). Nuansa: 8-gram keenam 3:145 ("...waktunya sehingga tidak") — **DIKONFIRMASI dalam pengecualian** — 6 kata pertama adalah frasa terjemahan Kemenag, 2 kata lanjutan ("sehingga tidak") adalah kata penghubung generik yang kebetulan sama, bukan wording komentar yang distintif.
4. **Bimas gagal ke-29 (lubang 130 ayat, 3:16–145) — TERBUKA, eskalasi ke agen induk — DIKUNCI** (perlu pembacaan langsung Bimas — live browser — untuk 2019/latin/catatan kaki/waqf 3:141–145) (D-4296).
5. **Tahlili eq vs sq: pola Arab MUNCUL di 3:145 — DIKUNCI** (sq memuat matn 3:145 198 kar Arab ejaan imla'i + "١٤٥ ( اٰل عمران )"; eq menggantinya dengan "..." + "(Ali 'Imran/3:145)" + artefak "¦"; 141–143 hanya selisih diakritik/tanda kutip; 144 norm-sama) — variasi sumber, bukan kesalahan lab (D-4286).
6. **Mishbah 141–145 — DIKUNCI** sebagai 5/5 HADIR dengan caveat (141 blok gabung 139–141; 142/143/144/145 masing-masing blok sendiri — SEIMBANG penuh untuk 142–145); KELOMPOK VIII berlanjut (D-4300).
7. **Hamka `(pangkal ayat 141)` = 1 — DIKUNCI** (2053534, kutipan silang QS 4:141, bukan penanda segmen); D-3902/D-3903 tetap TERBUKA (D-4273).
8. **Hamka 3:141 blok kutip tengah 2.661 kar — DIKUNCI** (komentar murni ≈ 3.944 kar, bukan 6.372 kar formula; blok berisi terjemahan 142–148 + derau OCR + marker 937) (D-4268).
9. **E8 tetap TERBUKA s.d. 3:145 — DIKUNCI** (3 hit "malaikat" baru — Hamka 3:144 "bukanlah dia malaikat, atau jin", Mishbah 145 "malaikat maut" ×2 — ketiganya bukan tutup 3:47; "Jibril" = 0; hit Mishbah 139–141 sudah tercatat dossier lalu, bukan hit baru) (D-4293).
10. **Bayna-r ḥ-m-d pada *muḥammadun* 3:144:2 — DIKUNCI** (QAC tanpa akar → nama diri dipertahankan sebagai standar lab; Bayna ḥ-m-d dicatat sebagai perbedaan analisis akar) (D-4252, D-4257).
11. **Pola AQC BARU — DIKUNCI** (4 tambahan U+06ED rentang ini, 3 sesudah fatḥatan + 1 sesudah ḍammatan; plus 3:145 kata #20 AQC membuang tatweel + mengganti U+0654 dengan hamzah polos — satu-satunya perbedaan AQC vs Tanzil yang berupa penghapusan, bukan penambahan) — pola AQC baru, berbeda dari pola U+06ED rentang 3:136–140 (D-4233–D-4234).
12. **Batas mushaf baru — DIKUNCI:** halaman 68 (dibuka 3:141), rukuk 56 (dibuka 3:144); rubʿ 27 berlanjut (D-4299).

### §9.2 — Putusan ẓarf (DIKUNCI koordinator 2026-12-01)

**TIDAK ADA saksi ẓarf baru pada rentang ini — DIKUNCI.** *walammā* 3:142:6 (CIRC + T, tanpa akar) = fungsi, **bukan saksi** (D-1509; preseden 2:246:44, 3:36:1, 3:52:1) — DIKONFIRMASI koordinator (D-4253). *qabli* 3:143:6 dan *qablihi* 3:144:8 = kata benda genitif, bukan LOC — bukan lokus ẓarf (D-4254). *bi-idhni* 3:145:7 (ʾ-dh-n) berkonten — bukan lokus *idh* ẓarf (D-4255). **Tidak ada lokus *idh*/*wa-idh*** — aturan maju D-1509/B5 (opsi b) tidak terpicu. **Saksi bebas berikutnya tetap 99** (D-4256, D-4295).

---
*Dossier selesai 2026-12-01. Nomor D berikutnya: D-4302. Saksi ẓarf bebas berikutnya: 99.*
