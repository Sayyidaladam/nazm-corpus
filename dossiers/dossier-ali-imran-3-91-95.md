# Dossier Ali 'Imran — QS 3:91–95

**Rentang:** QS 3:91–95 (5 ayat). **Butir DRAF:** D-3493–D-3565 (73 butir, §7).
**Status dossier:** SELESAI, menunggu verifikasi koordinator 2026-12-01.
**Berkas kerja:** `analisis-teks-3-91-95.py` + `analisis-teks-3-91-95.json` / `-posisi.json` (teks), `fetch-3-91-95-qac.py` + `qac-3-91-95/` (85 halaman morfologi) + `parse-qac-3-91-95.py` / `morph-rows-3-91-95.json` (anotasi), `bayna-3-91-95.py` / `.json` (Bayna), `fetch-3-91-95.py` + `qc-3-91-95/` + `aqc-3-9{1..5}.json` + `qc-3-91-95.py` / `banding-3-91-95.py` / `.txt` (QC/AQC), `analisis-tafsir-3-91-95.py` / `.txt` + `hamka-3-91-95-segments.json` / `.txt` + `mishbah-3-91-95-segments.json` / `.txt` + `surahquran-3-91-95-parsed.json` (tafsir), `paralel-3-91-95.py` / `.txt`.

## Ringkasan eksekutif

- **Rentang: 3:91–95, 5 ayat.** Token: **85** (3:91 = 24; 3:92 = 15; 3:93 = 24; 3:94 = 11; 3:95 = 11). QAC = Quran.com API v4 (kata saja) = Bayna.co = Tanzil = 85, selisih 0. **Kumulatif Surah 3 s.d. 3:95 = 1.623 token; Juz 3 = 2.622 token (FINAL — Juz 3 berakhir di 3:92); total lab 7.739 token + 29 kata Fatihah**. Token spasi mentah 90 − 5 tanda mandiri = 85. 3:91 dan 3:93 ayat terpanjang rentang ini (24 token; 3:91 199 kar, 3:93 213 kar); 3:94 dan 3:95 ayat terpendek rentang ini (11 token; 3:94 94 kar, 3:95 97 kar). Tanda mandiri rentang ini 5 (ۗ×3, ۚ×1, ۞×1).
- **Teks Arab 5/5 byte-identik Tanzil** (SHA-256 per ayat dihitung programatis dari berkas Tanzil). Syaddah 26, dagger 15, waslah 16, maddah 7, U+06DF 9, U+0654 0, tatweel 0, U+06E2 1, U+06E5 0, **U+06E6 3**, U+06E7 0, U+06ED 0, U+06D5 0. **Tidak ada codepoint baru vs Surah 2.** **U+06E2 kumulatif Surah 3 NAIK 17 → 18** (3:94:6 `min`); **U+06E6 kumulatif Surah 3 NAIK 12 → 15** (3:91:16 `bihī`, 3:92:14 `bihī`, 3:93:12 `nafsihī`); U+06E5 tetap 15; U+06E7 tetap 6; U+0654 = 0 di rentang ini (kumulatif Surah 3 = 18). Quran.com `text_uthmani` strict 2/5 (3:92, 3:95; 5 sisipan tatweel pada 5 kata), 5/5 setelah strip tatweel; seri Surah 3: 25/95. AlQuranCloud `quran-uthmani` 1/5 (3:94; tambahan mīm kecil U+06ED ×6 + U+06E2 ×1 — lihat §3.8). Bayna.co **200**; tombol 24/15/24/11/11 = QAC 5/5, tanpa pemecahan kata.
- **Akar baru: 0 (nol). Total akar lab TETAP 502 (492 TERVALIDASI, 10 DRAF).** Rentang: 38 akar berkonten berbeda, 41 lema (3 akar berlema >1: k-f-r 2, q-b-l 2, ṣ-d-q 2); lokus DRAF 3 (ʾ-l-h ×3). Komposisi: **47 berkonten (44 T + 3 D) + 33 fungsi + 5 nama diri = 85**. Verifikasi keberadaan: **38/38 akar HIT** pola eksak `| akar |` atas 563 berkas `.md` di `hidden_files` (hit terkecil: m-l-ʾ 2, n-y-l 2, f-r-y 2, dh-h-b 3, ḥ-n-f 5 — semuanya tercatat TERVALIDASI di dossier-dossier lama: m-l-ʾ 2:246:4, n-y-l 2:124:17, f-r-y 3:24:15, dh-h-b 2:17:10 dan 3:14:11, ḥ-n-f 2:135:11 dan 3:67:9).
- **Ẓarf: TIDAK ADA saksi baru.** Tidak ada lokus T/LOC pada rentang ini. *baʿdi* 3:94:7 (N) dan *qabli* 3:93:14 (N) **BUKAN** saksi (preseden *baʿdi* 3:89:5). Saksi bebas berikutnya **tetap 91**.
- **Batas mushaf BARU — EMPAT.** **Halaman 62 DIBUKA 3:92** (3:91 masih 61); **rukuk 51 DIBUKA 3:92** (3:91 masih 50); **rubʿ 25 DIBUKA 3:93** (۞ di awal 3:93; 3:91–92 masih 24); **Juz 4 DIBUKA 3:93 — Juz 3 BERAKHIR di 3:92** (QC juz 3:91–92 = 3, 3:93–95 = 4; AQC sepakat). Total Juz 3 FINAL = **2.622 token**. Waqf kumulatif Tanzil s.d. 3:95 = 581 (ۖ192/ۗ150/ۚ201/ۙ6/ۘ4/ۛ4/۞24; delta ۗ+3, ۚ+1, ۞+1).
- **Lubang Bimas berlanjut (kesembilan belas kalinya):** API 403, shell Angular 4.999 byte (ukuran sama persis dengan lubang ke-13 s.d. ke-18). Terjemahan 2019, latin, catatan kaki, waqf 3:91–95 TIDAK TERSEDIA (kosong, bukan DRAF-dari-payload). Catatan kaki terakhir terverifikasi tetap no. 86 (3:13).
- **Tafsir TIDAK SEIMBANG — Mishbah 3:93–94 KOSONG (celah sumber).** Hamka 5/5 (total segmen 36.696 kar; komentar 3:91–95 proper ≈ 25.519 kar bersih — segmen 91 memuat Muqaddimah Juz 4 10.644 kar; 3:92 terpanjang 18.814 kar; sampah OCR ≈533 kar — header halaman 204 kar + derau ekor segmen 92 ≈329 kar), **Mishbah 2/5 penuh + 1 ekor** (3:91 2.493 kar; 3:92 1.556 kar PULIHAN dari `mishbah2_pdftotext.txt`, parsial — terputus di tengah kalimat; 3:93–94 KOSONG di kedua berkas lab; 3:95 ekor saja 462 kar), tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5. **Pola equran menghilangkan matn Arab KEMBALI — tiga kali rentang ini:** 3:91: 131 huruf Arab (blok kutipan 152 kar: QS 57:15); 3:92: 252 huruf (blok 289 kar: QS 2:267; plus penanda "¦"); 3:93: 508 huruf (blok 275 + 302 kar: QS 6:146 + QS 4:160–161). **Pola ringkas–Mishbah (F-334): 0/5 mentah** (tidak perlu adjudikasi; nol 3:93/3:94 trivial karena Mishbah kosong); ringkas = Wajiz verbatim 5/5 (selisih hanya artefak spasi/kutip/pemenggalan baris qurano). **D-1472 kini 129/129** (124+5 — hanya artefak tepi `.`/`"` yang sudah dikenal; tidak ada pola selisih baru).
- **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi** di 3:47–3:95 (TERBUKA) — "malaikat"/"Jibril" = 0 di semua sumber rentang ini.
- **Asbab baru — SATU, MASUK DRAF** (§9.2 butir 7): **3:93** (Jalalayn ekor 3:92 — bantahan Yahudi soal daging/susu unta dan agama Ibrahim; latar nazar Ya'qub karena sakit — Jalalayn 3:93, Wajiz 3:93, tahlili 3:93).
- **Paralelisme: D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞).** Tidak ada ayat-identik baru (kelima ayat grup ukuran 1). Tautan terkuat: 3:91 ≡ 2:161 pada dua frasa (`alladhīna kafarū wa-mātū`, `kafarū wa-mātū wa-hum kuffār`, keduanya 2/2); `falan yuqbala` 2/2 (dengan 3:85); 3:93 `libanī isrāʾīla` 5/5; 3:94 `iftarā ʿalā Allāhi al-kadhiba` 2/2 (dengan 61:7); 3:95 `millata ibrāhīma ḥanīfan` 4/4 dan `ḥanīfan wa-mā kāna mina al-mushrikīn` 4/4. Frasa unik (1/1) rentang ini: **35** — terbanyak dari 3:93 (17).
- **73 butir DRAF baru D-3493–D-3565** (§7 sekuensial).

## §1 — Metadata

| Butir | Isi |
|---|---|
| Rentang | QS 3:91–95 (5 ayat) |
| Juz | Juz 3 berakhir 3:92; Juz 4 dibuka 3:93 |
| Token | 85 (24/15/24/11/11) |
| Kumulatif Surah 3 | 1.623 (1.538 s.d. 3:90 + 85) |
| Kumulatif Juz 3 | 2.622 FINAL (2.583 + 24 + 15 — hanya 3:91–92 yang masuk Juz 3) |
| Total lab | 7.739 token + 29 kata Fatihah (7.654 + 85) |
| Akar lab | 502 (492 TERVALIDASI, 10 DRAF) — TIDAK BERUBAH (0 akar baru) |
| Akar rentang | 38 berbeda, 41 lema (35 T + 3 D) |
| Lokus DRAF | 3 (ʾ-l-h ×3) |
| Nama diri | 5 (Isrāʾīl ×2, al-Tawrāh ×2, Ibrāhīm ×1) |
| Saksi ẓarf baru | 0 — saksi bebas berikutnya tetap 91 |
| Halaman mushaf | 62 BARU (dibuka 3:92); 3:91 masih 61 |
| Rukuk | 51 BARU (dibuka 3:92); 3:91 masih 50 |
| Rubʿ / hizb | 25 (hizb 7) BARU (dibuka 3:93); 3:91–92 masih 24 (hizb 6) |
| Catatan kaki terakhir terverifikasi | no. 86 (3:13) |
| Bimas | GAGAL ke-19 (403 + shell Angular 4.999 byte) — 2019/latin/catatan kaki/waqf TIDAK TERSEDIA |
| Tafsir | Hamka 5/5, **Mishbah 2/5 penuh + 1 ekor (3:93–94 KOSONG — celah sumber)**, tahlili 5/5, ringkas 5/5, Jalalayn 5/5, Mokhtasar 5/5 |
| F-334 | 0/5 mentah (tidak perlu adjudikasi); ringkas = Wajiz verbatim 5/5 |
| D-1472 | 129/129 (124+5) |
| D-1503 | 98/773 strip-۞, 97/772 keep-۞ (tidak berubah); tidak ada ayat-identik baru |
| Nomor D berikutnya | D-3566 |

## §2 — Standar edisi

Sama seperti dossier 3:86–90 dan seluruh seri Ali 'Imran (standar-korpus.md): teks Arab dari berkas Tanzil Uthmani v1.1 yang diunduh (SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — terverifikasi cocok sesi ini); morfologi QAC Leeds `wordmorphology.jsp` disilang Quran.com API v4 dan Bayna.co; terjemahan Kemenag 2019 dari bacaan langsung Bimas (GAGAL — lubang ke-19, lihat §3.4); Inggris Saheeh International (Quran.com resource 20); transliterasi SKB 1987; tafsir Hamka/Quraish Shihab/Kemenag diringkas kata-kata sendiri; **uraian kosong TIDAK BOLEH diisi dari tafsir lain**; qiraat selain Hafs seluruhnya DRAF; rasm Utsmani lapis utama, imla'i belum diputuskan; klasifikasi ẓarf per lokus dari halaman morfologi QAC; definisi token = token QAC; tanda waqf mandiri bukan token (D-62); **semua nomor lokus memakai penomoran kata QAC, BUKAN penomoran spasi-mentah**. Putusan validasi 2026-12-01 (standar-korpus.md §11) dipatuhi: A1–A10/A12 TAHAN DRAF (ʾ-l-h ×3 pada rentang ini tetap DRAF, tidak diputus); A11 cakupan ṣ-l-w (DRAF hanya lema *aṣ-ṣalāh* — tidak ada lokus ṣ-l-w pada rentang ini, tidak terpicu); B1 D-48 tetap KONFLIK; B2 tolak konsolidasi saksi ʿinda (diterapkan sebagai prinsip per-lokus — tidak ada saksi baru rentang ini, jadi tidak terpicu); B3 terima n-d-y untuk 2:171:12 (tidak ada lokus *nidāʾ* pada rentang ini); B4 *kullamā* TAHAN DRAF untuk 2:87:17/2:100:1 (tidak ada lokus *kullamā* pada rentang ini); B5 D-1509 TAHAN DRAF (tidak ada lokus *idh* pada rentang ini); C semua asbab TAHAN DRAF sampai verifikasi primer (satu asbab baru 3:93 masuk DRAF, tidak diputus); F4 penilaian koordinator Juz 3 diterima, klausul f-ʾ-y MOOT (tidak ada lokus f-ʾ-y pada rentang ini); F5 F-334 DITERIMA sebagai temuan lab (ringkas = Wajiz verbatim); E8 ujaran malaikat 3:47 tetap TERBUKA.

## §3 — Teks dan terjemahan

### §3.1 — Teks Arab (Tanzil, verbatim) dan hitungan token

Berkas Tanzil `hidden_files/tanzil/quran-uthmani-txt2.txt` terverifikasi SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (cocok) sebelum ekstraksi. Teks di bawah ini diekstrak programatis dari berkas itu, bukan disalin dari web.

**3:91** — إِنَّ ٱلَّذِينَ كَفَرُوا۟ وَمَاتُوا۟ وَهُمْ كُفَّارٌ فَلَن يُقْبَلَ مِنْ أَحَدِهِم مِّلْءُ ٱلْأَرْضِ ذَهَبًا وَلَوِ ٱفْتَدَىٰ بِهِۦٓ ۗ أُو۟لَٰٓئِكَ لَهُمْ عَذَابٌ أَلِيمٌ وَمَا لَهُم مِّن نَّٰصِرِينَ

**3:92** — لَن تَنَالُوا۟ ٱلْبِرَّ حَتَّىٰ تُنفِقُوا۟ مِمَّا تُحِبُّونَ ۚ وَمَا تُنفِقُوا۟ مِن شَىْءٍ فَإِنَّ ٱللَّهَ بِهِۦ عَلِيمٌ

**3:93** — ۞ كُلُّ ٱلطَّعَامِ كَانَ حِلًّا لِّبَنِىٓ إِسْرَٰٓءِيلَ إِلَّا مَا حَرَّمَ إِسْرَٰٓءِيلُ عَلَىٰ نَفْسِهِۦ مِن قَبْلِ أَن تُنَزَّلَ ٱلتَّوْرَىٰةُ ۗ قُلْ فَأْتُوا۟ بِٱلتَّوْرَىٰةِ فَٱتْلُوهَآ إِن كُنتُمْ صَٰدِقِينَ

**3:94** — فَمَنِ ٱفْتَرَىٰ عَلَى ٱللَّهِ ٱلْكَذِبَ مِنۢ بَعْدِ ذَٰلِكَ فَأُو۟لَٰٓئِكَ هُمُ ٱلظَّٰلِمُونَ

**3:95** — قُلْ صَدَقَ ٱللَّهُ ۗ فَٱتَّبِعُوا۟ مِلَّةَ إِبْرَٰهِيمَ حَنِيفًا وَمَا كَانَ مِنَ ٱلْمُشْرِكِينَ

| Ayat | Token | Karakter | Byte | SHA-256 |
|---|---|---|---|---|
| 3:91 | 24 | 199 | 374 | `6b45dbe37e2d711aecb13b2123cae55a8f3c9b73dab486a4f7e41cfe65c9467b` |
| 3:92 | 15 | 120 | 225 | `26aa9e32d86e7fada29e5cce84948c474ee96de16a95260a7b5b4ea7d7c88b94` |
| 3:93 | 24 | 213 | 401 | `79fca470c529c6c307ed294e6521504ec141aaeb6071e32812187368cd588854` |
| 3:94 | 11 | 94 | 178 | `fc0df56817817f3e48f8f6edb9f6c97b1e26461756f136494847ce9bf4fc1b53` |
| 3:95 | 11 | 97 | 183 | `df3ff997f70213febdc6972548dbfd85cae5b51b8fd11d9c23d20783b0dcf387` |

**Total rentang: 85 token** (24 + 15 + 24 + 11 + 11). **Kumulatif Surah 3 s.d. 3:95 = 1.623 token** (1.538 s.d. 3:90 + 85). **Kumulatif Juz 3 = 2.622 token FINAL** (2.583 + 24 + 15 — hanya 3:91 dan 3:92 yang masuk Juz 3; 3:93–95 sudah Juz 4). **Total lab = 7.739 token + 29 kata Fatihah** (7.654 + 85). 3:91 dan 3:93 ayat terpanjang rentang ini (24 token; 3:91 199 kar, 3:93 213 kar); 3:94 dan 3:95 ayat terpendek rentang ini (11 token; 3:94 94 kar, 3:95 97 kar). Tanda mandiri rentang ini: 3:91 ۗ×1 (sesudah kata QAC #16); 3:92 ۚ×1 (sesudah kata QAC #7); 3:93 ۞×1 (di awal ayat, sebelum kata QAC #1) dan ۗ×1 (sesudah kata QAC #17); 3:95 ۗ×1 (sesudah kata QAC #3) — total 5 tanda mandiri (3 waqf + 1 penanda hizb ۞ + 1 waqf; 3:94 tanpa tanda mandiri).

| Ayat | QAC | Token spasi mentah Tanzil | Tanda mandiri (bukan token) | Selisih QAC vs naif |
|---|---|---|---|---|
| 3:91 | 24 | 25 | 1 (ۗ×1) | 0 |
| 3:92 | 15 | 16 | 1 (ۚ×1) | 0 |
| 3:93 | 24 | 26 | 2 (۞×1, ۗ×1) | 0 |
| 3:94 | 11 | 11 | 0 | 0 |
| 3:95 | 11 | 12 | 1 (ۗ×1) | 0 |
| **Total** | **85** | **90** | **5** | **0** |

Selisih token spasi mentah (90) vs QAC (85) = 5, sepenuhnya dijelaskan 5 tanda mandiri. QAC = kata berjenis `word` pada array `words` Quran.com API v4 (24/15/24/11/11 — kata berjenis `end` di akhir tiap ayat dikeluarkan, konvensi yang sama seperti rentang sebelumnya); Bayna.co (tombol 24/15/24/11/11 = QAC 5/5 — lihat §3.8; tanpa pemecahan kata pada rentang ini). Hitung naif atas seluruh Surah 3 s.d. 3:95: 1.718 token spasi − 91 tanda mandiri − 4 kata basmalah 3:1 (D-2086) = **1.623** — cocok dengan kumulatif (dihitung ulang sesi ini dari berkas Tanzil).

### §3.2 — Syaddah, tatweel, dan codepoint khusus (Tanzil)

**Syaddah 26; dagger-alif 15; waslah 16; maddah 7; sukun bundar U+06DF 9; hamzah-di-atas U+0654 0; tatweel 0; U+06E2 1; U+06E5 0; U+06E6 3; U+06E7 0; U+06ED 0; tanwin fathatan 3, dammatan 4, kasratan 1; sukun U+0652 27.** Per ayat (nomor kata = penomoran QAC — diverifikasi programatis dari berkas Tanzil, `analisis-teks-3-91-95-posisi.json`):

- **3:91** — syaddah 6 (kata QAC #1 `inna`, #2 `alladhīna`, #6 `kuffārun`, #11 `milʾu`, #23 `min`, #24 `nāṣirīna`), dagger 3 (kata #15 `iftadā`, #17 `ulāika`, #24), waslah 3 (kata #2, #12 `l-arḍi`, #15), maddah 2 (kata #16 `bihī`, #17), sukun 8 (kata #5 `wa-hum`, #8 `yuqbala`, #9 `min`, #11, #12×2, #15, #18 `lahum`), U+06DF 3 (kata #3 `kafarū`, #4 `wa-mātū`, #17), fathatan 1 (kata #13 `dhahaban`), dammatan 3 (kata #6, #19 `ʿadhābun`, #20 `alīmun`), **U+06E6 1 (kata #16 `bihī`)**.
- **3:92** — syaddah 6 (kata #3 `l-birra`, #4 `ḥattā`, #6 `mimmā`, #7 `tuḥibbūna`, #12 `fa-inna`, #13 `l-laha`), dagger 1 (kata #4), waslah 2 (kata #3, #13), sukun 2 (kata #3, #11 `shayʾin`), U+06DF 3 (kata #2 `tanālū`, #5 `tunfiqū`, #9 `tunfiqū`), dammatan 1 (kata #15 `ʿalīmun`), kasratan 1 (kata #11), **U+06E6 1 (kata #14 `bihī`)**.
- **3:93** — syaddah 9 (kata #1 `kullu`, #2 `l-ṭaʿāmi`, #4 `ḥillan`, #5 `libanī`, #7 `illā`, #9 `ḥarrama`, #16 `tunazzala`, #17 `l-tawrātu`, #20 `bil-tawrāti`), dagger 6 (kata #6 `isrāʾīla`, #10 `isrāʾīlu`, #11 `ʿalā`, #17, #20, #24 `ṣādiqīna`), waslah 4 (kata #2, #17, #20, #21 `fa-itlūhā`), maddah 4 (kata #5, #6, #10, #21), sukun 10 (kata #6, #10, #12 `nafsihī`, #14 `qabli`, #17, #18 `qul`, #19 `fa-tū`, #20, #21, #23 `kuntum`), U+06DF 1 (kata #19), fathatan 1 (kata #4), **U+06E6 1 (kata #12 `nafsihī`)**.
- **3:94** — syaddah 2 (kata #4 `l-lahi`, #11 `l-ẓālimūna`), dagger 4 (kata #2 `iftarā`, #8 `dhālika`, #9 `fa-ulāika`, #11), waslah 4 (kata #2, #4, #5 `l-kadhiba`, #11), maddah 1 (kata #9), sukun 3 (kata #2, #5, #7 `baʿdi`), U+06DF 1 (kata #9), **U+06E2 1 (kata #6 `min`)**.
- **3:95** — syaddah 3 (kata #3 `l-lahu`, #4 `fa-ittabiʿū`, #5 `millata`), dagger 1 (kata #6 `ibʾrāhīma`), waslah 3 (kata #3, #4, #11 `l-mushrikīna`), sukun 4 (kata #1 `qul`, #6, #11×2), U+06DF 1 (kata #4), fathatan 1 (kata #7 `ḥanīfan`).

**Tidak ada codepoint baru vs Surah 2** (himpunan codepoint rentang ini ⊆ himpunan Surah 2 — diverifikasi programatis atas seluruh 6.236 baris Tanzil). U+06D5 di teks Tanzil rentang ini = 0; **U+06D5 = 0 di seluruh berkas Tanzil** (dihitung ulang sesi ini). Daftar Bimas "3:4:6 (berikutnya 3:49, 3:97)" tetap DRAF sisi Bimas — **3:49 tetap TIDAK TERVERIFIKASI** karena Bimas tidak terbaca (sisi Tanzil 3:49 = 0). U+06E2 = 1 di Tanzil rentang ini (3:94:6 `min`); **kumulatif Surah 3 s.d. 3:95 NAIK 17 → 18**. U+06E6 = 3 di Tanzil rentang ini (3:91:16 `bihī`, 3:92:14 `bihī`, 3:93:12 `nafsihī` — ketiganya yāʾ kecil sesudah kasrah pada ḍamīr *-hī*); **kumulatif Surah 3 s.d. 3:95 NAIK 12 → 15**. U+06E5 = 0 di Tanzil rentang ini; kumulatif Surah 3 s.d. 3:95 tetap 15. U+06E7 = 0 di rentang ini; kumulatif Surah 3 tetap 6. **U+0654 = 0 di rentang ini**; kumulatif Surah 3 s.d. 3:95 = 18. U+06ED = 0 di Tanzil rentang ini; kumulatif Surah 3 s.d. 3:95 = 1 (dari rentang sebelumnya).

### §3.3 — Transliterasi Latin Bimas — TIDAK TERSEDIA

Medan `latin` API Bimas untuk 3:91–95 **tidak dapat diperoleh sesi ini**: live re-fetch GAGAL (D-3501) dan tidak ada payload tersimpan untuk ayat-ayat ini. **Tidak ada latin yang dikutip di berkas ini.** Jangan isi dari Quran.com atau dari ingatan. Perlu pembacaan langsung ulang (live browser) seperti D-2106.

### §3.4 — Terjemahan Kemenag Edisi Penyempurnaan 2019 — TIDAK TERSEDIA

Medan `translation` API Bimas untuk 3:91–95 **tidak dapat diperoleh sesi ini** (alasan yang sama, D-3501/D-3502). **Tidak ada terjemahan 2019 yang dikutip di berkas ini — baik verbatim maupun parafrasa.** Perbandingan redaksi §3.7 di bawah ini hanya memuat R33 dan pra-2019; kolom 2019 dikosongkan dengan sengaja dan ditandai TIDAK TERSEDIA. Perlu pembacaan langsung ulang (live browser).

### §3.5 — Catatan kaki Bimas — TIDAK DIKETAHUI

Apakah ada catatan kaki Kemenag di 3:91–95 **tidak diketahui sesi ini** (Bimas tidak terbaca; tidak ada payload). **Jangan tulis "tidak ada catatan kaki"** — itu klaim yang belum terverifikasi. Nomor catatan kaki terakhir yang terverifikasi tetap **no. 86 (3:13)**.

### §3.6 — Terjemahan Inggris — Saheeh International (Quran.com API v4, resource 20)

#### QS 3:91

Indeed, those who disbelieve and die while they are disbelievers - never would the [whole] capacity of the earth in gold be accepted from one of them if he would [seek to] ransom himself with it. For those there will be a painful punishment, and they will have no helpers.

#### QS 3:92

Never will you attain the good [reward]<sup foot_note=196065>1</sup> until you spend [in the way of Allāh] from that which you love. And whatever you spend - indeed, Allāh is Knowing of it.

#### QS 3:93

All food was lawful to the Children of Israel except what Israel [i.e., Jacob] had made unlawful to himself before the Torah was revealed. Say, [O Muḥammad], "So bring the Torah and recite it, if you should be truthful."

#### QS 3:94

And whoever invents about Allāh untruth after that - then those are [truly] the wrongdoers.

#### QS 3:95

Say, "Allāh has told the truth. So follow the religion of Abraham, inclining toward truth; and he was not of the polytheists."<sup foot_note=196066>1</sup>

`<sup>` pada Saheeh: **2 di kelima ayat** — pada 3:92 (`<sup foot_note=196065>1</sup>` sesudah "[reward]") dan 3:95 (`<sup foot_note=196066>1</sup>` di akhir ayat); 3:91, 3:93, dan 3:94 = 0 (isi catatan kaki Saheeh tidak diambil — payload hanya memuat penanda, bukan isi catatan). U+00AD (soft hyphen) = 0 pada kelima Saheeh (diperiksa atas payload JSON mentah). Hitung petik ganda `"` Saheeh: **3:91 = 0, 3:92 = 0, 3:93 = 2, 3:94 = 0, 3:95 = 2**. **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi** di 3:47–3:95 (TERBUKA) — tidak ada ujaran malaikat baru maupun penutupnya pada rentang ini. Catatan E8: tidak ada kata "malaikat"/"Jibril" pada Saheeh rentang ini. **Tim tafsir yang memutus** status ujaran 3:47.

### §3.7 — Perbandingan redaksi: 2019 (TIDAK TERSEDIA) vs Quran.com resource 33 vs pra-2019

Resource 33 (R33) adalah redaksi ketiga, bukan saksi 2019. Teks R33 diambil verbatim dari payload API Quran.com v4; pra-2019 dari AlQuranCloud edisi `id.indonesian`. **Kolom 2019 dikosongkan dengan sengaja (TIDAK TERSEDIA — D-3502).**

- **3:91** — 2019: TIDAK TERSEDIA. / R33: 'Sungguh, orang-orang yang kafir dan mati dalam kekafiran, tidak akan diterima (tebusan) dari seseorang di antara mereka sekalipun (berupa) emas sepenuh bumi, sekiranya dia hendak menebus diri dengannya. Mereka itulah orang-orang yang mendapat azab yang pedih dan tidak memperoleh penolong.' / pra-2019: 'Sesungguhnya orang-orang yang kafir dan mati sedang mereka tetap dalam kekafirannya, maka tidaklah akan diterima dari seseorang diantara mereka emas sepenuh bumi, walaupun dia menebus diri dengan emas (yang sebanyak) itu. Bagi mereka itulah siksa yang pedih dan sekali-kali mereka tidak memperoleh penolong.'
- **3:92** — 2019: TIDAK TERSEDIA. / R33: 'Kamu tidak akan memperoleh kebajikan, sebelum kamu menginfakkan sebagian harta yang kamu cintai. Dan apa pun yang kamu infakkan, tentang hal itu sungguh, Allah Maha Mengetahui.' / pra-2019: 'Kamu sekali-kali tidak sampai kepada kebajikan (yang sempurna), sebelum kamu menafkahkan sehahagian harta yang kamu cintai. Dan apa saja yang kamu nafkahkan maka sesungguhnya Allah mengetahuinya.'
- **3:93** — 2019: TIDAK TERSEDIA. / R33: 'Semua makanan itu halal bagi Bani Israil, kecuali makanan yang diharamkan oleh Israil (Yakub) atas dirinya sebelum Taurat diturunkan.<sup foot_note=135082>1</sup> Katakanlah (Muhammad), "Maka bawalah Taurat lalu bacalah, jika kamu orang-orang yang benar."' / pra-2019: 'Semua makanan adalah halal bagi Bani Israil melainkan makanan yang diharamkan oleh Israil (Ya\'qub) untuk dirinya sendiri sebelum Taurat diturunkan. Katakanlah: "(Jika kamu mengatakan ada makanan yang diharamkan sebelum turun Taurat), maka bawalah Taurat itu, lalu bacalah dia jika kamu orang-orang yang benar".'
- **3:94** — 2019: TIDAK TERSEDIA. / R33: 'Maka barang siapa mengada-adakan kebohongan terhadap Allah<sup foot_note=135083>1</sup> setelah itu, maka mereka itulah orang-orang zalim.' / pra-2019: 'Maka barangsiapa mengada-adakan dusta terhadap Allah sesudah itu, maka merekalah orang-orang yang zalim.'
- **3:95** — 2019: TIDAK TERSEDIA. / R33: 'Katakanlah (Muhammad), "Benarlah (segala yang difirmankan) Allah." Maka ikutilah agama Ibrahim yang lurus, dan dia tidaklah termasuk orang musyrik.' / pra-2019: 'Katakanlah: "Benarlah (apa yang difirmankan) Allah". Maka ikutilah agama Ibrahim yang lurus, dan bukanlah dia termasuk orang-orang yang musyrik.'

Penanda catatan kaki inline R33: **2 di kelima ayat** — 3:93 (`<sup foot_note=135082>1</sup>` sesudah "diturunkan.") dan 3:94 (`<sup foot_note=135083>1</sup>` sesudah "Allah"); 3:91, 3:92, 3:95 = 0. U+00AD = 0 di semua teks R33 rentang ini (diperiksa dari JSON mentah — tidak perlu pembersihan). Hitung petik ganda `"` R33: **3:91 = 0, 3:92 = 0, 3:93 = 2, 3:94 = 0, 3:95 = 2**; pra-2019: **3:91 = 0, 3:92 = 0, 3:93 = 2, 3:94 = 0, 3:95 = 2**. Catatan redaksi lain: pra-2019 3:91 memakai "diantara" (tanpa spasi) + "walaupun dia menebus diri dengan emas (yang sebanyak) itu" + "siksa yang pedih" (R33: "di antara" + "sekiranya dia hendak menebus diri dengannya" + "azab yang pedih"); pra-2019 3:92 memakai "tidak sampai kepada kebajikan (yang sempurna)" + "menafkahkan sehahagian harta" + "maka sesungguhnya Allah mengetahuinya" (R33: "tidak akan memperoleh kebajikan" + "menginfakkan sebagian harta" + "tentang hal itu sungguh, Allah Maha Mengetahui"); pra-2019 3:93 memakai "melainkan" + sisipan panjang "(Jika kamu mengatakan ada makanan yang diharamkan sebelum turun Taurat)" + "bacalah dia" (R33: "kecuali" + tanpa sisipan + "bacalah"); pra-2019 3:94 memakai "barangsiapa" (tanpa spasi) + "dusta" + "sesudah itu" (R33: "barang siapa" + "kebohongan" + "setelah itu"); pra-2019 3:95 memakai "bukanlah dia termasuk orang-orang yang musyrik" (R33: "dia tidaklah termasuk orang musyrik").

### §3.8 — Quran.com `text_uthmani` vs Tanzil; AlQuranCloud vs Tanzil; batas mushaf

**Quran.com `text_uthmani`: 2/5 identik strict** (3:92, 3:95) — ketiga ayat lain berbeda hanya oleh tatweel. Beda tatweel QC (posisi kata QAC — perhatikan: 3:91 punya 25 token mentah karena tanda ۗ mandiri sesudah kata QAC #16, sehingga indeks mentah #18 = kata QAC #17 dan #25 = kata QAC #24; 3:93 punya 26 token mentah karena ۞ di awal + ۗ sesudah kata QAC #17, sehingga indeks mentah #26 = kata QAC #24; 3:94 tanpa tanda mandiri, indeks mentah = kata QAC): 3:91 kata #17 `ulāika` ×1, kata #24 `nāṣirīna` ×1 (QC `ـٰ` vs Tanzil `ٰ` pada keduanya); 3:93 kata #24 `ṣādiqīna` ×1; 3:94 kata #9 `fa-ulāika` ×1, kata #11 `l-ẓālimūna` ×1. Total sisipan tatweel QC di atas Tanzil = **5 sisipan pada 5 kata**. **5/5 identik setelah strip tatweel.** Seri identik Surah 3 s.d. 3:95: **25/95** strict (23/90 + 2/5). Waqf Quran.com = Tanzil 5/5 (3:91 ۗ×1; 3:92 ۚ×1; 3:93 ۞×1 + ۗ×1; 3:95 ۗ×1).

**AlQuranCloud edisi `quran-uthmani` eksplisit (saksi sekunder, D-138): 1/5 identik** (3:94). Beda pada 3:91, 3:92, 3:93, 3:95: tambahan mīm kecil **U+06ED ×6 di atas Tanzil, semuanya sesudah fathatan/dammatan** — 3:91 kata #6 `kuffārun` (AQC `كُفَّارٌۭ`), kata #13 `dhahaban` (AQC `ذَهَبًۭا`), kata #20 `alīmun` (AQC `أَلِيمٌۭ`); 3:92 kata #15 `ʿalīmun` (AQC `عَلِيمٌۭ`); 3:93 kata #4 `ḥillan` (AQC `حِلًّۭا`); 3:95 kata #7 `ḥanīfan` (AQC `حَنِيفًۭا`); **plus tambahan mīm kecil U+06E2 ×1 — 3:92 kata #11 `shayʾin` (AQC `شَىْءٍۢ`) — sesudah kasratan, BUKAN sesudah fathatan/dammatan** (pola baru: pada rentang-rentang sebelumnya semua tambahan AQC sesudah fathatan/dammatan). U+06E6 AQC ×1 pada 3:91 kata #16 `bihī`, 3:92 kata #14 `bihī`, 3:93 kata #12 `nafsihī` **sama dengan Tanzil, bukan tambahan** — yāʾ kecil itu sudah ada di Tanzil (lihat §3.2). Total AQC rentang ini: U+06ED ×6 tambahan, U+06E2 ×1 tambahan, dan 0 substitusi. Waqf AQC = Tanzil 5/5. Perbedaan-perbedaan ini sistematis (edisi), bukan alasan mengubah saksi utama (Tanzil); dicatat sebagai perbedaan edisi.

**Bayna.co — 200** (`bayna.co/en/koran/3/`, halaman utama surah). Jumlah tombol kata mentah `class="w"` per ayat: 24/15/24/11/11 — **sama persis dengan QAC, tanpa pemecahan kata pada rentang ini**; tombol = QAC **5/5 (24/15/24/11/11)**. Meta per ayat "24/15/24/11/11 words" = hitungan tombol mentah. Teks Arab cocok dengan Tanzil 5/5 (ortografi sederhana); waqf = Tanzil 5/5 (3:91 ۗ×1; 3:92 ۚ×1; 3:93 ۞×1 + ۗ×1; 3:95 ۗ×1). Tanpa morfologi per kata sebagai saksi — Bayna bukan saksi morfologi (verifikasi `data-r` Bayna vs QAC menjadi bagian tim anotasi).

**Batas mushaf (tiga saksi: QC + AQC + Tanzil): EMPAT BATAS BARU rentang ini.**

- **Halaman 62 BARU (dibuka 3:92).** QC `page_number` + AQC `page` sepakat: **61 untuk 3:91; 62 untuk 3:92–3:95**. Halaman 61 (dibuka 3:84) berakhir di 3:91.
- **Rukuk 51 BARU (dibuka 3:92).** QC `ruku_number` + AQC `ruku` sepakat: **50 untuk 3:91; 51 untuk 3:92–3:95**. Rukuk 50 (dibuka 3:81) berakhir di 3:91.
- **Rubʿ 25 (hizb 7) BARU (dibuka 3:93).** QC `rub_el_hizb_number` + AQC `hizbQuarter` sepakat: **24 untuk 3:91–92; 25 untuk 3:93–95**. Rubʿ 24 (hizb 6, dibuka 3:75) berakhir di 3:92; ۞ baru di awal 3:93 (Tanzil).
- **Juz 4 DIBUKA 3:93 (Juz 3 BERAKHIR 3:92).** QC `juz_number` + AQC `juz` sepakat: **3 untuk 3:91–92; 4 untuk 3:93–95**. Total Juz 3 FINAL = **2.622 token** (2.583 s.d. 3:90 + 24 + 15).

## §4 — Anotasi

**Sumber morfologi:** QAC Leeds `wordmorphology.jsp` (85 lokus, `location=(3:V:I)`), disilang Quran.com API v4 dan Bayna.co. **Semua nomor lokus memakai penomoran kata QAC** (bukan penomoran spasi-mentah). Status: TERVALIDASI = akar sudah ada di lab dan terverifikasi; DRAF = akar menunggu putusan manusia (ʾ-l-h — TIDAK diputus di sini); BARU = akar baru 0-hit (**0 akar baru sesi ini**); F = fungsi (tanpa akar); N = nama diri (tanpa akar). Berkas kerja: `morph-rows-3-91-95.json` (85 baris).

### §4.1 — QS 3:91 (24 kata: 12 berkonten + 12 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:91:1 | إِنَّ | inna | ACC (accusative particle) | — | F |
| 3:91:2 | ٱلَّذِينَ | alladhīna | REL (mpl) | — | F |
| 3:91:3 | كَفَرُوا۟ | kafarū | V (perfect, 3mpl) + PRON | k-f-r | TERVALIDASI |
| 3:91:4 | وَمَاتُوا۟ | wamātū | CONJ + V (perfect, 3mpl) + PRON | m-w-t | TERVALIDASI |
| 3:91:5 | وَهُمْ | wahum | CIRC + PRON (3mpl) | — | F |
| 3:91:6 | كُفَّارٌ | kuffārun | N (nominative, masc, pl, indef.) | k-f-r | TERVALIDASI |
| 3:91:7 | فَلَن | falan | REM + NEG | — | F |
| 3:91:8 | يُقْبَلَ | yuq'bala | V (passive, imperfect, 3ms, subjunctive) | q-b-l | TERVALIDASI |
| 3:91:9 | مِنْ | min | P | — | F |
| 3:91:10 | أَحَدِهِم | aḥadihim | N (genitive, masc) + PRON (3mpl) | ʾ-ḥ-d | TERVALIDASI |
| 3:91:11 | مِّلْءُ | mil'u | N (nominative, masc) | m-l-ʾ | TERVALIDASI |
| 3:91:12 | ٱلْأَرْضِ | l-arḍi | N (genitive, fem) | ʾ-r-ḍ | TERVALIDASI |
| 3:91:13 | ذَهَبًا | dhahaban | N (accusative, masc, indef.) | dh-h-b | TERVALIDASI |
| 3:91:14 | وَلَوِ | walawi | CIRC + COND | — | F |
| 3:91:15 | ٱفْتَدَىٰ | if'tadā | V (form VIII, perfect, 3msg) | f-d-y | TERVALIDASI |
| 3:91:16 | بِهِۦٓ | bihi | P + PRON (3msg) | — | F |
| 3:91:17 | أُو۟لَٰٓئِكَ | ulāika | DEM (plural) | — | F |
| 3:91:18 | لَهُمْ | lahum | P + PRON (3mpl) | — | F |
| 3:91:19 | عَذَابٌ | ʿadhābun | N (nominative, masc, indef.) | ʿ-dh-b | TERVALIDASI |
| 3:91:20 | أَلِيمٌ | alīmun | ADJ (nominative, masc, sg, indef.) | ʾ-l-m | TERVALIDASI |
| 3:91:21 | وَمَا | wamā | CONJ + NEG | — | F |
| 3:91:22 | لَهُم | lahum | P + PRON (3mpl) | — | F |
| 3:91:23 | مِّن | min | P | — | F |
| 3:91:24 | نَّٰصِرِينَ | nāṣirīna | N (genitive, masc, pl, active participle) | n-ṣ-r | TERVALIDASI |

### §4.2 — QS 3:92 (15 kata: 8 berkonten + 7 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:92:1 | لَن | lan | NEG | — | F |
| 3:92:2 | تَنَالُوا۟ | tanālū | V (imperfect, 2mpl, subjunctive) + PRON | n-y-l | TERVALIDASI |
| 3:92:3 | ٱلْبِرَّ | l-bira | N (accusative, masc) | b-r-r | TERVALIDASI |
| 3:92:4 | حَتَّىٰ | ḥattā | P | — | F |
| 3:92:5 | تُنفِقُوا۟ | tunfiqū | V (form IV, imperfect, 2mpl, subjunctive) + PRON | n-f-q | TERVALIDASI |
| 3:92:6 | مِمَّا | mimmā | P + REL | — | F |
| 3:92:7 | تُحِبُّونَ | tuḥibbūna | V (form IV, imperfect, 2mpl) + PRON | ḥ-b-b | TERVALIDASI |
| 3:92:8 | وَمَا | wamā | REM + COND | — | F |
| 3:92:9 | تُنفِقُوا۟ | tunfiqū | V (form IV, imperfect, 2mpl, jussive) + PRON | n-f-q | TERVALIDASI |
| 3:92:10 | مِن | min | P | — | F |
| 3:92:11 | شَىْءٍ | shayin | N (genitive, masc, indef.) | sh-y-ʾ | TERVALIDASI |
| 3:92:12 | فَإِنَّ | fa-inna | RSLT + ACC (accusative particle) | — | F |
| 3:92:13 | ٱللَّهَ | l-laha | PN (accusative) | ʾ-l-h | **DRAF** |
| 3:92:14 | بِهِۦ | bihi | P + PRON (3msg) | — | F |
| 3:92:15 | عَلِيمٌ | ʿalīmun | N (nominative, masc, sg, indef.) | ʿ-l-m | TERVALIDASI |

### §4.3 — QS 3:93 (24 kata: 14 berkonten + 6 fungsi + 4 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:93:1 | كُلُّ | kullu | N (nominative, masc) | k-l-l | TERVALIDASI |
| 3:93:2 | ٱلطَّعَامِ | l-ṭaʿāmi | N (genitive, masc) | ṭ-ʿ-m | TERVALIDASI |
| 3:93:3 | كَانَ | kāna | V (perfect, 3msg) | k-w-n | TERVALIDASI |
| 3:93:4 | حِلًّا | ḥillan | N (accusative, masc, indef.) | ḥ-l-l | TERVALIDASI |
| 3:93:5 | لِّبَنِىٓ | libanī | P + N (genitive, masc, pl) | b-n-y | TERVALIDASI |
| 3:93:6 | إِسْرَٰٓءِيلَ | is'rāīla | PN (genitive) | — | N |
| 3:93:7 | إِلَّا | illā | EXP (exceptive particle) | — | F |
| 3:93:8 | مَا | mā | REL | — | F |
| 3:93:9 | حَرَّمَ | ḥarrama | V (form II, perfect, 3msg) | ḥ-r-m | TERVALIDASI |
| 3:93:10 | إِسْرَٰٓءِيلُ | is'rāīlu | PN (nominative) | — | N |
| 3:93:11 | عَلَىٰ | ʿalā | P | — | F |
| 3:93:12 | نَفْسِهِۦ | nafsihi | N (genitive, fem, sg) + PRON (3msg) | n-f-s | TERVALIDASI |
| 3:93:13 | مِن | min | P | — | F |
| 3:93:14 | قَبْلِ | qabli | N (genitive) | q-b-l | TERVALIDASI |
| 3:93:15 | أَن | an | SUB (subordinating conjunction) | — | F |
| 3:93:16 | تُنَزَّلَ | tunazzala | V (form II, passive, imperfect, 3fs, subjunctive) | n-z-l | TERVALIDASI |
| 3:93:17 | ٱلتَّوْرَىٰةُ | l-tawrātu | PN (nominative) | — | N |
| 3:93:18 | قُلْ | qul | V (imperative, 2msg) | q-w-l | TERVALIDASI |
| 3:93:19 | فَأْتُوا۟ | fatū | REM + V (imperative, 2mpl) + PRON | ʾ-t-y | TERVALIDASI |
| 3:93:20 | بِٱلتَّوْرَىٰةِ | bil-tawrāti | P + PN (genitive) | — | N |
| 3:93:21 | فَٱتْلُوهَآ | fa-it'lūhā | CONJ + V (imperative, 2mpl) + PRON + PRON (3fs) | t-l-w | TERVALIDASI |
| 3:93:22 | إِن | in | COND | — | F |
| 3:93:23 | كُنتُمْ | kuntum | V (perfect, 2mpl) + PRON | k-w-n | TERVALIDASI |
| 3:93:24 | صَٰدِقِينَ | ṣādiqīna | N (accusative, masc, pl, active participle) | ṣ-d-q | TERVALIDASI |

### §4.4 — QS 3:94 (11 kata: 5 berkonten + 6 fungsi + 0 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:94:1 | فَمَنِ | famani | REM + COND | — | F |
| 3:94:2 | ٱفْتَرَىٰ | if'tarā | V (form VIII, perfect, 3msg) | f-r-y | TERVALIDASI |
| 3:94:3 | عَلَى | ʿalā | P | — | F |
| 3:94:4 | ٱللَّهِ | l-lahi | PN (genitive) | ʾ-l-h | **DRAF** |
| 3:94:5 | ٱلْكَذِبَ | l-kadhiba | N (accusative, masc) | k-dh-b | TERVALIDASI |
| 3:94:6 | مِنۢ | min | P | — | F |
| 3:94:7 | بَعْدِ | baʿdi | N (genitive) | b-ʿ-d | TERVALIDASI |
| 3:94:8 | ذَٰلِكَ | dhālika | DEM (msg) | — | F |
| 3:94:9 | فَأُو۟لَٰٓئِكَ | fa-ulāika | RSLT + DEM (plural) | — | F |
| 3:94:10 | هُمُ | humu | PRON (3mpl) | — | F |
| 3:94:11 | ٱلظَّٰلِمُونَ | l-ẓālimūna | N (nominative, masc, pl, active participle) | ẓ-l-m | TERVALIDASI |

### §4.5 — QS 3:95 (11 kata: 8 berkonten + 2 fungsi + 1 nama diri)

| No. | Kata | Transliterasi (QAC) | Bentuk (QAC) | Akar | Status |
|---|---|---|---|---|---|
| 3:95:1 | قُلْ | qul | V (imperative, 2msg) | q-w-l | TERVALIDASI |
| 3:95:2 | صَدَقَ | ṣadaqa | V (perfect, 3msg) | ṣ-d-q | TERVALIDASI |
| 3:95:3 | ٱللَّهُ | l-lahu | PN (nominative) | ʾ-l-h | **DRAF** |
| 3:95:4 | فَٱتَّبِعُوا۟ | fa-ittabiʿū | REM + V (form VIII, imperative, 2mpl) + PRON | t-b-ʿ | TERVALIDASI |
| 3:95:5 | مِلَّةَ | millata | N (accusative, fem) | m-l-l | TERVALIDASI |
| 3:95:6 | إِبْرَٰهِيمَ | ib'rāhīma | PN (genitive, masc) | — | N |
| 3:95:7 | حَنِيفًا | ḥanīfan | N (accusative, masc, indef.) | ḥ-n-f | TERVALIDASI |
| 3:95:8 | وَمَا | wamā | REM + NEG | — | F |
| 3:95:9 | كَانَ | kāna | V (perfect, 3msg) | k-w-n | TERVALIDASI |
| 3:95:10 | مِنَ | mina | P | — | F |
| 3:95:11 | ٱلْمُشْرِكِينَ | l-mush'rikīna | N (genitive, masc, pl, active participle) | sh-r-k | TERVALIDASI |

### §4.6 — Rekap akar (38 akar berkonten berbeda; 41 lema; 35 TERVALIDASI + 3 DRAF)

| # | Akar | Lema dalam rentang | Lokus (rentang ini) | Status |
|---|---|---|---|---|
| 1 | k-f-r | kafara; kuffār | 3:91:3, 3:91:6 | TERVALIDASI |
| 2 | m-w-t | māta | 3:91:4 | TERVALIDASI |
| 3 | q-b-l | qabila; qabl | 3:91:8; 3:94:7 | TERVALIDASI |
| 4 | ʾ-ḥ-d | aḥad | 3:91:10 | TERVALIDASI |
| 5 | m-l-ʾ | milʾ | 3:91:11 | TERVALIDASI |
| 6 | ʾ-r-ḍ | arḍ | 3:91:12 | TERVALIDASI |
| 7 | dh-h-b | dhahab | 3:91:13 | TERVALIDASI |
| 8 | f-d-y | iftadā | 3:91:15 | TERVALIDASI |
| 9 | ʿ-dh-b | ʿadhāb | 3:91:19 | TERVALIDASI |
| 10 | ʾ-l-m | alīm | 3:91:20 | TERVALIDASI |
| 11 | n-ṣ-r | nāṣir | 3:91:24 | TERVALIDASI |
| 12 | n-y-l | nāla | 3:92:2 | TERVALIDASI |
| 13 | b-r-r | birr | 3:92:3 | TERVALIDASI |
| 14 | n-f-q | anfaqa | 3:92:5, 3:92:9 | TERVALIDASI |
| 15 | ḥ-b-b | aḥabba | 3:92:7 | TERVALIDASI |
| 16 | sh-y-ʾ | shayʾ | 3:92:11 | TERVALIDASI |
| 17 | ʾ-l-h | Allāh | 3:92:13, 3:94:4, 3:95:3 | **DRAF** |
| 18 | ʿ-l-m | ʿalīm | 3:92:15 | TERVALIDASI |
| 19 | k-l-l | kull | 3:93:1 | TERVALIDASI |
| 20 | ṭ-ʿ-m | ṭaʿām | 3:93:2 | TERVALIDASI |
| 21 | k-w-n | kāna | 3:93:3, 3:93:23, 3:95:9 | TERVALIDASI |
| 22 | ḥ-l-l | ḥill | 3:93:4 | TERVALIDASI |
| 23 | b-n-y | banū | 3:93:5 | TERVALIDASI |
| 24 | ḥ-r-m | ḥarrama | 3:93:9 | TERVALIDASI |
| 25 | n-f-s | nafs | 3:93:12 | TERVALIDASI |
| 26 | n-z-l | nazzala | 3:93:16 | TERVALIDASI |
| 27 | q-w-l | qāla | 3:93:18, 3:95:1 | TERVALIDASI |
| 28 | ʾ-t-y | atā | 3:93:19 | TERVALIDASI |
| 29 | t-l-w | talā | 3:93:21 | TERVALIDASI |
| 30 | ṣ-d-q | ṣādiq; ṣadaqa | 3:93:24; 3:95:2 | TERVALIDASI |
| 31 | f-r-y | iftarā | 3:94:2 | TERVALIDASI |
| 32 | k-dh-b | kadhib | 3:94:5 | TERVALIDASI |
| 33 | b-ʿ-d | baʿd | 3:94:7 | TERVALIDASI |
| 34 | ẓ-l-m | ẓālim | 3:94:11 | TERVALIDASI |
| 35 | t-b-ʿ | ittabaʿa | 3:95:4 | TERVALIDASI |
| 36 | m-l-l | millah | 3:95:5 | TERVALIDASI |
| 37 | ḥ-n-f | ḥanīf | 3:95:7 | TERVALIDASI |
| 38 | sh-r-k | mushrik | 3:95:11 | TERVALIDASI |

Perincian lema: 41 lema — 35 akar berlema 1 di rentang ini; 3 akar berlema >1 (k-f-r: *kafara* + *kuffār*; q-b-l: *qabila* + *qabl*; ṣ-d-q: *ṣādiq* + *ṣadaqa*). **Komposisi total: 47 berkonten (44 TERVALIDASI + 3 DRAF) + 33 fungsi + 5 nama diri = 85.** Per ayat: 3:91 = 12+12+0 nama diri; 3:92 = 8+7+0 nama diri; 3:93 = 14+6+4 nama diri; 3:94 = 5+6+0 nama diri; 3:95 = 8+2+1 nama diri. **Kumulatif Surah 3 s.d. 3:95 = 1.623 token** (1.538 s.d. 3:90 + 85).

Di luar rekap berkonten: **5 lokus nama diri** pada rentang ini — *Isrāʾīl* 3:93:6 (genitif) dan 3:93:10 (nominatif), *al-Tawrāh* 3:93:17 (nominatif) dan 3:93:20 (genitif sesudah *bi*), *Ibrāhīm* 3:95:6 (genitif) — semuanya PN QAC tanpa akar (diptot, majrūr dengan fatḥah sebagai ganti kasrah pada 3:93:6 dan 3:95:6). Ketiga lokus *Allāh* (3:92:13, 3:94:4, 3:95:3) dihitung **berkonten DRAF** mengikuti preseden 3:66–70 (§6: *wal-lahu* 3:66:15 dkk. berkonten DRAF), bukan nama diri.

### §4.7 — Akar baru — 0 (nol)

**Total akar lab TETAP 502 (492 TERVALIDASI, 10 DRAF)** — tidak berubah dari 502. Daftar 10 DRAF tidak berubah (a-l-h, n-w-s, y-q-n, ʾ-kh-r, ʾ-w-l, dh-w-y, w-y-l, ʿ-l-n, ṣ-r-ṭ, n-w-r).

Verifikasi keberadaan (pola eksak `| akar |` atas 563 berkas `.md` di `hidden_files`, sebelum berkas rentang ini ditulis): k-f-r 79, m-w-t 31, q-b-l 46, ʾ-ḥ-d 18, m-l-ʾ 2, ʾ-r-ḍ 33, dh-h-b 3, f-d-y 8, ʿ-dh-b 37, ʾ-l-m 11, n-ṣ-r 32, n-y-l 2, b-r-r 7, n-f-q 18, ḥ-b-b 27, sh-y-ʾ 69, ʾ-l-h 90, ʿ-l-m 115, k-l-l 38, ṭ-ʿ-m 8, k-w-n 91, ḥ-l-l 12, b-n-y 34, ḥ-r-m 22, n-f-s 54, n-z-l 43, q-w-l 109, ʾ-t-y 71, t-l-w 18, ṣ-d-q 36, f-r-y 2, k-dh-b 12, b-ʿ-d 59, ẓ-l-m 43, t-b-ʿ 33, m-l-l 11, ḥ-n-f 5, sh-r-k 14 — **38 dari 38 akar HIT, 0 akar 0-hit**. Hit terkecil diverifikasi sebagai pencatatan akar lab yang sah (bukan sekadar sebutan kata): m-l-ʾ 2 (anotasi + dossier 2:242–246, *al-malaʾ* 2:246:4 — lema *malaʾ*; lema *milʾ* 3:91:11 adalah lema kedua akar ini di lab); n-y-l 2 (anotasi + dossier 2:121–125, *yanālu* 2:124:17); f-r-y 2 (anotasi + dossier 3:21–25, *yaftarūna* 3:24:15); dh-h-b 3 (dossier 3:11–15, *al-dhahabi* 3:14:11; dossier 2:16–20, *dhahaba* 2:17:10); ḥ-n-f 5 (anotasi + dossier 2:131–135, *ḥanīfan* 2:135:11; dossier 3:66–70, *ḥanīfan* 3:67:9). **Tidak ada jalur 2/3 yang perlu dibuktikan** — tidak ada kandidat akar baru sesi ini.

### §4.8 — DRAF (3 lokus)

- **ʾ-l-h ×3** (3:92:13, 3:94:4, 3:95:3) — DRAF warisan, tidak diputus sesi ini (perdebatan Allah a-l-h vs ism ʿalam; standar-korpus.md §11 A1 TAHAN DRAF).

### §4.9 — ẓarf — TIDAK ADA saksi baru; *baʿdi* dan *qabli* BUKAN saksi

- **Tidak ada lokus T/LOC pada rentang ini** (diperiksa atas seluruh 85 baris morfologi QAC — tidak ada label *time adverb* maupun *locative adverb*). **Tidak ada saksi ẓarf baru yang diusulkan.** Saksi bebas berikutnya **tetap 91**.
- ***baʿdi* 3:94:7 — BUKAN saksi.** Label QAC **N** (genitive noun), berakar b-ʿ-d → berkonten, tetapi bukan ẓarf (bukan T/LOC). Kata yang sama dengan *baʿda* dalam bentuk genitif sesudah *min*; klasifikasi mengikuti label QAC per lokus, bukan kata (preseden *baʿdi* 3:89:5).
- ***qabli* 3:93:14 — BUKAN saksi.** Label QAC **N** (genitive noun), berakar q-b-l → berkonten, tetapi bukan ẓarf (bukan T/LOC). Kata yang sama dengan *qabla* dalam bentuk genitif sesudah *min*; klasifikasi mengikuti label QAC per lokus (preseden *qablu* 2:108:10 — QAC: N, bukan ẓarf; M-04).
- **Bukan saksi:** `inna` 3:91:1 (ACC); `alladhīna` 3:91:2 (REL); `wa-hum` 3:91:5 (CIRC + PRON); `fa-lan` 3:91:7 (REM + NEG); `min` 3:91:9, 3:91:23, 3:92:10 (P); `wa-lawi` 3:91:14 (CIRC + COND); `bihī` 3:91:16, 3:92:14 (P + PRON); `ulāika` 3:91:17 (DEM); `lahum` 3:91:18, 3:91:22 (P + PRON); `wa-mā` 3:91:21, 3:92:8, 3:95:8 (CONJ/REM + NEG/COND); `lan` 3:92:1 (NEG); `ḥattā` 3:92:4 (P); `mimmā` 3:92:6 (P + REL); `fa-inna` 3:92:12 (RSLT + ACC); `illā` 3:93:7 (EXP); `mā` 3:93:8 (REL); `ʿalā` 3:93:11, 3:94:3 (P); `min` 3:93:13, 3:94:6, 3:95:10 (P); `an` 3:93:15 (SUB); `in` 3:93:22 (COND); `dhālika` 3:94:8 (DEM); `fa-ulāika` 3:94:9 (RSLT + DEM); `humu` 3:94:10 (PRON). **0 lokus T; 0 lokus LOC** pada rentang ini.
- **Tidak ada perubahan atas klasifikasi 2:61–65** (B1 D-48 tetap KONFLIK) dan tidak ada putusan atas akar DRAF yang menunggu manusia (ṣ-l-w — tidak ada lokus ṣ-l-w pada rentang ini, jadi putusan cakupan A11 tidak terpicu; n-w-r, y-q-n, ʾ-w-l; klausul f-ʾ-y MOOT per F4 — tidak ada lokus f-ʾ-y pada rentang ini; B3 n-d-y — tidak ada lokus *nidāʾ* pada rentang ini; dh-w-y — tidak ada lokus *dhū* pada rentang ini; B4 *kullamā* — tidak ada lokus *kullamā* pada rentang ini; B5 D-1509 — tidak ada lokus *idh* pada rentang ini).

### §4.10 — Catatan khusus anotasi

- **Keluarga *baʿda*/*baʿdi* dan *qabla*/*qabli* (N, bukan T):** *baʿdi* 3:94:7 dan *qabli* 3:93:14 keduanya N (genitif sesudah *min*) → berkonten, bukan saksi. Label QAC mengikuti iʿrāb lokus, bukan kata.
- **Lema ganda (3 akar berlema >1):** k-f-r (*kafara* 3:91:3 + *kuffār* 3:91:6); q-b-l (*qabila* 3:91:8 + *qabl* 3:94:7 — ejaan *qabila* mengikuti dossier 3:86–90; anotasi Baqarah memakai ejaan *qabala* untuk 2:123:10 — varian ejaan dicatat, bukan dua lema); ṣ-d-q (*ṣādiq* 3:93:24 + *ṣadaqa* 3:95:2). Preseden rekap 2:111–115 (ʿ-l-m: *ʿalima*; *ʿalīm*).
- **Lema baru untuk akar lama (2):** m-l-ʾ — *milʾ* 3:91:11 adalah lema kedua akar ini di lab (lema pertama *malaʾ* 2:246:4); ḥ-l-l — *ḥill* 3:93:4 adalah lema keempat akar ini di lab (sebelumnya *ḥalāl* 2:168:7, *aḥalla* 2:187:1, *maḥill* 2:196:17). Keduanya dicatat sebagai perluasan inventaris lema, bukan akar baru.
- **Catatan leksikal 3:91:11:** *milʾu al-arḍi dhahaban* (m-l-ʾ) — satu-satunya kemunculan frasa ini di Quran (1/1, lihat §8).
- **Catatan leksikal 3:92:2:** *tanālū* (n-y-l) — kata yang sama dengan *yanālu* 2:124:17 (dossier 2:121–125, akar baru sesi itu).
- **Catatan leksikal 3:93:5:** *libanī* (b-n-y) — lema *banū* (jamak *ibn*), preseden 2:47:1, 2:122:1, 2:132:4.
- **Catatan leksikal 3:93:6/10:** *Isrāʾīl* dua kali (genitif lalu nominatif) — nama diri yang sama dalam dua iʿrāb; *al-Tawrāh* dua kali (3:93:17 nominatif, 3:93:20 genitif sesudah *bi*).
- **Catatan leksikal 3:93:21:** *fa-itlūhā* (t-l-w) — dua ḍamīr: subjek *-ū* (2mpl) + objek *-hā* (3fs, merujuk *al-Tawrāh*).
- **Bayna.co `data-r` vs QAC — 0 mismatch.** Tombol 24/15/24/11/11 = QAC 5/5; Bayna **tidak memecah token apa pun** sesi ini (meta 24/15/24/11/11); **0 mismatch** pada lokus berkonten; waqf Bayna = Tanzil 5/5 (3:91 ۗ×1; 3:92 ۚ×1; 3:93 ۞×1 + ۗ×1; 3:95 ۗ×1). Tidak ada lokus QAC-tanpa-akar yang diberi `data-r` oleh Bayna.
- **QAC `wordmorphology.jsp` 85/85 lokus 200** via parameter `location=(3:V:I)`. Tidak ada lokus tanpa halaman morfologi; **tidak diperlukan pengganti** (wordbyword/kamus) sesi ini — batas D-1561 tidak terpicu. (Halaman kamus QAC tidak dipakai sesi ini — tidak ada kandidat akar baru.)
- **Quran.com API v4 kata (jenis `word`) = QAC 5/5** (24/15/24/11/11; halaman 61/62; rukuʿ 50/51; juz 3/4). `text_uthmani` **2/5 identik strict**, **5/5 identik setelah strip tatweel** (QC 2/0/1/2/0 vs Tanzil 0/0/0/0/0 — **5 sisipan tatweel QC di atas Tanzil pada 5 kata**: 3:91 kata #17, #24; 3:93 kata #24; 3:94 kata #9, #11). Waqf Quran.com = Tanzil 5/5.
- **Tanda mandiri rentang ini: 5** — 3:91 ۗ×1 (sesudah kata QAC #16); 3:92 ۚ×1 (sesudah kata QAC #7); 3:93 ۞×1 (di awal ayat, sebelum kata QAC #1) + ۗ×1 (sesudah kata QAC #17); 3:95 ۗ×1 (sesudah kata QAC #3). Token spasi mentah 90 − 5 tanda mandiri = 85 token QAC.
- **Nama diri 5 (lima)** — *Isrāʾīl* ×2, *al-Tawrāh* ×2, *Ibrāhīm* ×1 (lihat §4.6); ketiga lokus *Allāh* dihitung berkonten DRAF (§4.6).

## §5 — Tafsir

### §5.1 — Hamka — 5/5

**Segmen Hamka yang dipakai (diambil dari `hamka02.txt` versi normalisasi lab):** segmen 91 = kar norm 371069–384184 (13.114 kar) dengan label `(pangkal ayat 91)`; segmen 92 = 384184–402999 (18.814 kar) dengan label `(pangkal ayat 92)`; segmen 93 = 402999–405512 (2.512 kar) dengan label `(pangkal ayat 93)`; segmen 94 = 405512–405977 (464 kar) dengan label `(pangkal ayat 94)`; segmen 95 = 405977–407770 (1.792 kar) dengan label `(pangkal ayat 95)`; segmen 96 dimulai di 407770 dengan label `(pangkal ayat 96)`. Semua segmen rantai tersambung (akhir segmen N = awal segmen N+1, diverifikasi programatis atas berkas `hamka02.txt`). Semua berlabel `(pangkal ayat N)`; **tidak ada** marker `(ayat N)` pada rentang ini. **Jumlah karakter Arab = 0** pada kelima segmen (diperiksa programatis; kutipan ayat memakai transliterasi Latin dalam teks Hamka). **Header halaman** total 204 kar atas 12 marker halaman (1 marker di segmen 91, 5 di segmen 92, 1 di segmen 93, 0 di segmen 94, 5 di segmen 95).

#### §5.1.1 — Ringkasan isi Hamka per ayat (kata-kata sendiri)

**3:91 — macam kafir yang ketiga dan tebusan yang sia-sia.** Hamka memulainya dengan membedakan macam kafir yang ketiga — yang kafir terus sejak semula (bukan yang kafir sesudah beriman atau yang murtad) — lalu menafsirkan *milʾu al-arḍi dhahaban* sebagai gambaran bahwa harta tidak dapat menutupi kebobrokan jiwa. Orang yang dalam hidupnya mencintai harta dan berani menebus dengan emas sepenuh bumi, di akhirat baru tahu bahwa tidak ada yang dapat menebus jiwa kecuali *bi qalbin salim* (hati yang selamat, bersih) — dan hati yang demikian hanya diperoleh dengan iman dan amal saleh. Hamka membandingkan mahkamah dunia (ada penuduh, pembela, dan hakim; penolong masih mungkin) dengan mahkamah Tuhan (jiwa ditelanjangi; tidak perlu pembela; tidak ada yang dapat menolong). Hamka menyambung ayat ini dengan ayat-ayat sebelumnya tentang kafir yang tidak diterima taubatnya — satu rangkaian peringatan kepada yang tetap dalam kekafiran sampai mati. **Muqaddimah Juz 4 (10.644 kar) ikut masuk dalam segmen 91** — bukan komentar 3:91 (lihat §5.1.2). **Ekor segmen 91 memuat kutipan ayat 92 (115 kar)** — kutipan pembuka untuk ayat berikutnya.

**3:92 — kebajikan dan kisah-kisah orang yang menginfakkan yang dicintai.** Hamka membaca *al-birr* sebagai kebajikan yang sempurna — yang dicapai bila orang menginfakkan harta yang dicintainya, bukan harta sisa atau yang dibenci. Bagian terbesar segmen ini adalah kisah-kisah: **Abu Thalhah** dan kebun Bairuha' — kebun yang paling dicintainya, diserahkan setelah turun ayat ini; Rasulullah menyuruh membagikannya kepada karib kerabat (Zaid bin Tsabit dan Ubay bin Ka'ab — riwayat Muslim); **Zaid bin Haritsah** menyerahkan kuda "Subul" — kuda yang paling dicintainya — kepada Usamah; **Abu Thalhah kedua** (bukan yang berkebun — Hamka menegaskan keduanya orang berbeda) yang menjamu tamu dengan mengorbankan makan malam keluarganya — Hamka menghubungkannya dengan QS 59:9 (*īthār*); **Umar bin Khattab** yang memerdekakan dayang Persia; **Abdullah bin Umar** yang memerdekakan dayang Rum lalu ditawarkan kepada Nafi' — Hamka meriwayatkan kisah Abdullah bin Umar yang ingin memberikan ikan yang disukainya, lalu roti dan dirham, sebagai contoh menginfakkan yang dicintai; **kepala kambing berputar tujuh rumah** (riwayat Abu Talib al-Makki dalam Qut al-Qulub, dikutip al-Ghazali) — sedekah yang berputar karena tiap rumah merasa tetangganya lebih membutuhkan; **Abu Hasan al-Anthaki** dan tiga puluh sufi yang berbagi roti; **Abdullah bin Ja'far** dan budak hitam yang memberi makan anjing — Hamka mengutipnya sebagai contoh dermawan yang memberi apa yang dicintainya; **Rasulullah** memberi baju dan gamis kepada yang meminta. Hamka menutup dengan catatan bahasa: kata *hobby* (Inggris) berasal dari *ḥubb* (cinta) — orang yang menginfakkan yang dicintainya adalah orang yang "hobby" terhadap kebajikan.

**3:93 — makanan yang halal dan sanggahan Yahudi.** Hamka membaca ayat ini sebagai jawaban atas dua sanggahan Yahudi: (1) mengapa orang Islam memakan unta padahal Taurat mengharamkannya — Hamka menegaskan semua makanan halal bagi Bani Israil termasuk unta, kecuali yang diharamkan Ya'qub atas dirinya sendiri; (2) klaim bahwa agama Ibrahim melarang daging unta. Hamka menjelaskan *Isrāʾīl* = Ya'qub, dan mengisahkan pergumulan Ya'qub (Kejadian 32:25–28 — urat pangkal paha) sebagai latar nazar Ya'qub mengharamkan daging dan susu unta atas dirinya karena sakit. Hamka mencatat Taurat yang ada sekarang tidak dapat dipercaya sebagai saksi (sudah berubah) — tantangan "bawalah Taurat" tidak dijawab Yahudi. Hamka mengutip Ulangan 14:7 (footnote) dan menegaskan Isa menghalalkan kembali makanan yang diharamkan (merujuk 3:50). Segmen ini terpendek kedua (2.512 kar).

**3:94 — dusta yang didakwakan sebagai wahyu.** Segmen terpendek rentang ini (464 kar). Hamka membaca ayat ini sebagai penutup sanggahan: siapa yang mengada-adakan dusta atas Allah sesudah bukti terbuka — yakni mendakwakan adat dan pantangan buatan sendiri sebagai wahyu Allah — itulah orang-orang zalim. Hamka menegaskan pantangan makanan Yahudi itu adat nenek moyang, bukan wahyu.

**3:95 — millah Ibrahim, pokok dan ranting.** Hamka membaca perintah *ittabiʿū millata Ibrāhīm* sebagai ajakan mengikuti agama Ibrahim yang lurus (*ḥanīf*) — tauhid murni, bukan cabang-cabang (ranting) yang diperselisihkan Yahudi dan Nasrani. Ibrahim adalah pokok; Yahudi dan Nasrani adalah ranting yang menyimpang — Yahudi dengan klaim Uzair anak Allah, Nasrani dengan klaim Isa anak Allah (Hamka menyebut keduanya dalam segmen ini sebagai latar). Hamka menutup segmen dengan beralih ke ayat 96 (Bakkah) — segmen 95 berakhir tepat di pangkal ayat 96.

#### §5.1.2 — Muqaddimah Juz 4 dalam segmen 91 — temuan pembagian juz Hamka vs QC/AQC

Segmen 91 (13.114 kar) = komentar 3:91 (2.356 kar) + **Muqaddimah Juz 4 (10.644 kar)** + ekor kutipan 3:92 (115 kar). Muqaddimah Juz 4 dimulai dengan tajuk **"JUZ 4 — Ayat 92 hingga 200"** — yakni cetakan Tafsir Al-Azhar memulai Juz 4 pada **ayat 92**, sedangkan QC/AQC/Tanzil memulai Juz 4 pada **ayat 93** (lihat §3.8). Perbedaan ini dicatat sebagai **temuan, bukan putusan** — pembagian juz dalam cetakan Al-Azhar (juz dimulai dari 3:92) berbeda satu ayat dari pembagian mushaf standar (juz dimulai dari 3:93). Muqaddimah itu sendiri berisi ringkasan isi Juz 4 (dari 3:92 sampai akhir Ali 'Imran) — bukan komentar 3:91; karena itu hitungan komentar proper 3:91 adalah 2.356 kar, bukan 13.114 kar. Total komentar 3:91–95 proper ≈ 25.519 kar bersih (36.696 − 10.644 Muqaddimah − 204 header − 329 derau ekor segmen 92). **Perlu putusan koordinator** apakah Muqaddimah Juz 4 dicatat sebagai bagian dari dossier 3:91–95 atau dipindahkan ke dossier 3:96–100 (lihat §9.2 butir 8).

#### §5.1.3 — Derau OCR Hamka

- **Header halaman 204 kar** atas 12 marker (segmen 91: 1; segmen 92: 5; segmen 93: 1; segmen 94: 0; segmen 95: 5) — dikeluarkan dari hitungan komentar.
- **Derau ekor segmen 92 ≈ 329 kar** — derau OCR murni di akhir segmen 92, termasuk fragmen header "Surat Ali Imran (Ayat 93-94) 849" dan potongan kutipan ayat 93–97 (965 kar terbaca) yang merupakan pengantar segmen 93, bukan komentar 3:92. Dikeluarkan dari hitungan komentar proper.
- **Rujukan "ayat 176" untuk al-Baqarah tentang *birr*** — diduga salah cetak/OCR; yang dimaksud hampir pasti **QS 2:177** (ayat tentang *birr*). Dicatat DRAF (preseden D-2769 — rujukan ayat yang perlu verifikasi cetak). Rujukan 2:267 (infak harta yang baik) benar.

#### §5.1.4 — Halaman Hamka — inferensi DRAF

Halaman cetak Hamka (inferensi dari marker halaman + kalibrasi dossier-dossier sebelumnya — DRAF, belum diverifikasi terhadap cetakan): **3:91: 836–842; 3:92: 843–849; 3:93: 849–850; 3:94: 850; 3:95: 850–851**. Marker halaman yang terdeteksi: segmen 91 memuat halaman 836–842; segmen 92 memuat 843–849 (termasuk fragmen "Surat Ali Imran (Ayat 93-94) 849" di ekor); segmen 93 memuat 849–850; segmen 94 tanpa marker (850); segmen 95 memuat 850–851. Halaman 849 dipakai bersama oleh 3:92 (ekor), 3:93, dan 3:94 (awal) — halaman yang sama memuat tiga ayat, seperti pola sebelumnya (3:90 di 835–836).

### §5.2 — Al-Mishbah (Quraish Shihab) — TIDAK SEIMBANG (2/5 penuh + 1 ekor; 3:93–94 KOSONG)

**Temuan utama rentang ini: Mishbah TIDAK SEIMBANG.** Berkas `mishbah2.txt` (ekstraksi lab dari PDF) memuat blok "AYAT 91" (raw 352849–355895, baris 7835 s.d. AYAT 96 baris 7932; norm 2.955 kar) yang hanya memuat komentar 3:91 (2.493 kar, kepala rusak ±98 kar) + ekor 3:95 (462 kar). **3:92–3:94 TIDAK ADA di `mishbah2.txt`** — 0 kemunculan penanda AYAT 92/93/94/95 di wilayah Ali 'Imran berkas itu (kar 0–716816). Berkas `mishbah2_pdftotext.txt` (ekstraksi mentah lab sendiri, pdftotext atas PDF yang sama) memuat blok "AYAT 92-95" (kar 394987–398744) yang MEMUAT komentar 3:92 (**parsial**, norm 1.556 kar, kepala rusak ±91 kar, terputus di tengah kalimat "…kecintaan yang demikian besar terhadap kehidupan dunia" + nomor halaman 151) + ekor 3:95 yang sama (451 kar). **3:93 dan 3:94 KOSONG di kedua berkas** — celah sumber: halaman cetak ±152–156 tidak terekstrak; pdftotext melompat dari halaman 151 (3:92) ke halaman 157 (3:96). Salinan kedua di `mishbah2.txt` (offset ±1,0 jt) adalah **Surah an-Nisa'**, bukan Ali 'Imran — jangan dipakai. Preseden: Mishbah 3:54–55 KOSONG (D-2934/D-2955/D-3088, tindak lanjut D9 — baca ulang dari cetakan/PDF gambar).

**Keputusan yang diambil sesi ini (dicatat untuk koordinator):** pulihkan 3:92 dari `mishbah2_pdftotext.txt` — buku yang sama, ekstraksi mentah lab sendiri, **bukan tafsir lain**; beri label asal eksplisit (§5.2.2). 3:93–3:94 **KOSONG, jangan isi dari tafsir lain** (standar lab). 3:95 **ekor saja** (462 kar dari `mishbah2.txt`; 451 kar dari pdftotext — selisih 11 kar artefak spasi/OCR, isi sama).

#### §5.2.1 — Ringkasan isi Mishbah per ayat (kata-kata sendiri)

**3:91 — taubat sesudah mati tidak diterima.** Mishbah membaca ayat ini sebagai lanjutan peringatan: orang yang enggan bertaubat semasa hidup akan menjumpai kematian dalam keadaan kafir; taubat sesudah mati tidak diterima walau tulus. Di dunia dosa dapat dihapus lewat sedekah dan amal, di akhirat tidak ada lagi jalan itu. Mishbah menggarisbawahi *lām* pada *lahum* (bagi mereka) sebagai penanda kepemilikan/kelengketan siksa — siksa itu melekat pada mereka. Mishbah menyebut keyakinan Ahlul Kitab tentang tebusan tawanan (merujuk QS 2:85) sebagai latar: mereka yang biasa menebus tawanan dengan harta mengira akhirat pun dapat ditebus. Derau OCR pada blok ini: "emas sepenuh bone" (= bumi), "OS. al-Baqarah |2): 85" (= QS), "huruf /4m… bum (labur)" (= *lām… hum/lahum*).

**3:92 — kapan dan bagaimana nafkah bermanfaat (PULIHAN, parsial).** Mishbah membaca ayat ini sebagai penjelasan syarat nafkah yang bermanfaat: harta yang dicintai, cara yang baik, dan motivasi yang benar. Mishbah mengutip Thabathaba'i dalam al-Mizan: hubungan ayat ini dengan ayat sebelumnya tidak jelas — mungkin masih ditujukan kepada Bani Isra'il. **Komentar terputus di tengah kalimat** ("…kecintaan yang demikian besar terhadap kehidupan dunia") — sisa uraian 3:92 tidak tersedia di berkas lab (halaman cetak 151 terpotong).

**3:93 — KOSONG (celah sumber).** Tidak ada uraian Mishbah untuk 3:93 di kedua berkas lab. Jangan isi dari tafsir lain.

**3:94 — KOSONG (celah sumber).** Tidak ada uraian Mishbah untuk 3:94 di kedua berkas lab. Jangan isi dari tafsir lain.

**3:95 — ekor saja.** Ekor 3:95 (462 kar): Ibrahim adalah teladan yang dihormati Yahudi dan Nasrani; pengajaran ayat ini untuk semua muslim/mukmin — ikutilah millah Ibrahim. Uraian penuh 3:95 tidak tersedia (hanya ekor yang terekstrak; kepala blok hilang bersama 3:93–94).

#### §5.2.2 — Asal dan keadaan blok Mishbah

| Ayat | Berkas | Keadaan | Panjang (norm) |
|---|---|---|---|
| 3:91 | `mishbah2.txt` blok AYAT 91 | penuh; kepala rusak ±98 kar | 2.493 kar |
| 3:92 | `mishbah2_pdftotext.txt` blok AYAT 92-95 | PULIHAN, parsial; kepala rusak ±91 kar; terputus di tengah kalimat; folio cetak 151 | 1.556 kar |
| 3:93 | — | **KOSONG di kedua berkas** (celah sumber, halaman ±152–156) | 0 kar |
| 3:94 | — | **KOSONG di kedua berkas** (celah sumber, halaman ±152–156) | 0 kar |
| 3:95 | `mishbah2.txt` blok AYAT 91 (ekor) / pdftotext blok AYAT 92-95 (ekor) | ekor saja (462 kar / 451 kar — selisih 11 kar artefak) | 462 kar |

Folio: AYAT 91 baris 7835 ≈ folio 141,02 menurut kalibrasi lama (inferensi — DRAF). Nomor halaman tercetak pdftotext (148 untuk 3:90, 151 untuk 3:92, 157 untuk 3:96) mengisyaratkan kalibrasi itu mungkin rendah ±8–10 — tandai untuk koordinator (D8 TAHAN DRAF — kalibrasi folio Mishbah perlu ditinjau ulang; lihat §9.2 butir 9).

### §5.3 — Kemenag Tahlili (surahquran + equran) — 5/5

**Surahquran (Tafsir Al-tahlili):** 3:91 = 1.506 kar; 3:92 = 1.439 kar; 3:93 = 3.475 kar; 3:94 = 956 kar; 3:95 = 1.249 kar — **total 8.625 kar**. **Equran (teks mentah):** 3:91 = 1.356 kar; 3:92 = 1.153 kar; 3:93 = 2.880 kar; 3:94 = 957 kar; 3:95 = 1.248 kar — **total 7.594 kar**.

**Pola equran menghilangkan matn Arab KEMBALI — tiga kali rentang ini** (selisih equran vs surahquran sesudah normalisasi — di luar artefak spasi/kutip/transliterasi):

- **3:91:** surahquran memuat matn Arab QS 57:15 (131 huruf Arab; blok kutipan 152 kar termasuk spasi) — **equran menghilangkan seluruh blok itu** (selisih total 150 kar; sisanya artefak: tanda kutip `"` vs `”`, transliterasi "hadi" vs "Ḥadī").
- **3:92:** surahquran memuat matn Arab QS 2:267 (252 huruf Arab; blok kutipan 289 kar) — **equran menghilangkan seluruh blok itu** (selisih total 286 kar; sisanya artefak: penanda "¦" di equran menggantikan "…" di surahquran, transliterasi "thalh" vs "Ṭalḥ", "sha" vs "ṣā", "ththa" vs "ṭṭā").
- **3:93:** surahquran memuat matn Arab QS 6:146 (blok 275 kar) + QS 4:160–161 (blok 302 kar) — total 508 huruf Arab, 577 kar blok — **equran menghilangkan kedua blok itu** (selisih total 595 kar; sisanya artefak spasi/kutip/transliterasi "a'" vs "ā’").
- **3:94:** norm-equal (mentah berbeda 1 kar — spasi).
- **3:95:** norm-equal modulo spasi ("( Yahudi)" di surahquran vs "(Yahudi)" di equran; mentah berbeda 1 kar).

Total matn Arab yang hilang di equran rentang ini: **891 huruf Arab** (131 + 252 + 508). Pola ini sudah tercatat pada rentang-rentang sebelumnya (equran menghilangkan matn Arab) — **tahlili yang dikutip di dossier ini adalah versi surahquran** (lengkap dengan matn Arab), bukan equran.

#### Ringkasan isi tahlili per ayat (kata-kata sendiri)

**3:91 — tebusan emas sepenuh bumi tidak menyelamatkan.** Tahlili membaca ayat ini sebagai penegasan bahwa orang kafir yang mati dalam kekafiran tidak dapat menebus dirinya dengan apa pun — emas sepenuh bumi pun tidak diterima. Yang dihargai di sisi Allah hanyalah iman dan amal saleh; kesucian jiwa adalah bekal akhirat. Tahlili mengutip QS 57:15 (pada hari itu tidak diterima tebusan dari orang kafir) sebagai penguat.

**3:92 — infak harta yang dicintai.** Tahlili membaca *al-birr* sebagai kebajikan yang sempurna — dicapai dengan menginfakkan harta yang dicintai, bukan harta yang tidak disukai. Tahlili merujuk QS 2:267 (infakkanlah sebagian dari hasil usahamu yang baik-baik) dan meriwayatkan kisah Abu Thalhah (kebun kurma yang paling dicintainya, dibagikan kepada karib kerabat) dan Umar (kebun Khaibar yang diwakafkan hasilnya) sebagai contoh.

**3:93 — semua makanan halal, kecuali yang diharamkan Ya'qub atas dirinya.** Tahlili membaca ayat ini sebagai jawaban atas klaim Yahudi: semua makanan halal bagi Bani Israil dan Ibrahim, termasuk unta (Imamat 11:4 dikutip sebagai rujukan Taurat tentang unta). Ya'qub mengharamkan daging dan susu unta atas dirinya sendiri karena sakit dan nazar — sebelum Taurat diturunkan. Pengharaman sesudah Taurat adalah hukuman atas kezaliman Bani Israil (QS 4:160–161 dan QS 6:146 dikutip). Tantangan "bawalah Taurat" tidak dijawab Yahudi — tahlili membacanya sebagai bukti kenabian Muhammad.

**3:94 — yang mengada-adakan dusta sesudah bukti terbuka adalah orang zalim.** Tahlili membaca ayat ini sebagai penutup: siapa yang mengada-adakan dusta atas Allah sesudah penjelasan yang terang — yakni mendakwakan pantangan buatan sebagai wahyu — ia zalim terhadap dirinya sendiri dan menyesatkan orang lain.

**3:95 — perintah mengikuti agama Ibrahim.** Tahlili membaca ayat ini sebagai perintah mengikuti agama Ibrahim — tauhid murni. Yahudi mengklaim Uzair anak Allah; Nasrani mengklaim Isa anak Allah — keduanya menyimpang dari millah Ibrahim yang lurus.

### §5.4 — Kemenag ringkas vs Wajiz — verbatim 5/5; F-334: 0/5 mentah

**Ringkas (qurano):** 3:91 = 631 kar; 3:92 = 882 kar; 3:93 = 1.450 kar; 3:94 = 460 kar; 3:95 = 502 kar — **total 3.925 kar**. **Wajiz (surahquran):** 3:91 = 628 kar; 3:92 = 882 kar; 3:93 = 1.451 kar; 3:94 = 459 kar; 3:95 = 499 kar — **total 3.919 kar**. **Ringkas = Wajiz verbatim 5/5** — selisih per ayat hanya artefak spasi/kutip/pemenggalan baris qurano (3:91: 631 vs 628 — spasi; 3:92: 882 vs 882 — identik; 3:93: 1.450 vs 1.451 — 1 kar; 3:94: 460 vs 459 — 1 kar; 3:95: 502 vs 499 — 3 kar), didiff per ayat (F5: F-334 DITERIMA sebagai temuan lab).

**Pola ringkas–Mishbah (F-334): 0/5 mentah** — tidak ada 8-gram ringkas yang cocok dengan Mishbah pada rentang ini (3:93/3:94 nol trivial karena Mishbah kosong; 3:91/3:92/3:95 nol karena ringkas memang Wajiz, bukan Mishbah). **Tidak perlu adjudikasi.**

#### Ringkasan isi Wajiz per ayat (kata-kata sendiri)

**3:91 — infak tidak diterima bila amalnya menghapus pahala.** Wajiz membaca ayat ini sebagai peringatan bahwa infak dan amal orang kafir tidak diterima — syirik menghapus pahala amal. Tebusan emas sepenuh bumi tidak menyelamatkan orang yang mati dalam kekafiran.

**3:92 — infak yang bermanfaat.** Wajiz membaca ayat ini sebagai syarat infak yang bermanfaat: harta yang dicintai, cara yang baik, dan tujuan yang benar. Infak yang disertai riya' atau sum'ah tidak bermanfaat; yang ikhlas karena Allah bermanfaat.

**3:93 — Ya'qub sakit dan bernazar.** Wajiz membaca ayat ini sebagai penjelasan bahwa Ya'qub mengharamkan daging dan susu unta atas dirinya karena sakit dan nazar — sebelum Taurat. Pengharaman sesudah Taurat adalah hukuman atas kezaliman Bani Israil. Tidak seorang pun dari Yahudi mampu menunjukkan ayat Taurat yang mengharamkan makanan itu sebelum Taurat.

**3:94 — dusta soal makanan dan hal lain sesudah penjelasan adalah kezaliman.** Wajiz membaca ayat ini sebagai penegasan bahwa siapa yang mengada-adakan dusta atas Allah — soal makanan atau hal lain — sesudah penjelasan yang terang, ia termasuk orang-orang zalim.

**3:95 — Ibrahim penyerahan diri yang tulus, teladan umat manusia.** Wajiz membaca ayat ini sebagai perintah mengikuti millah Ibrahim — penyerahan diri yang tulus kepada Allah, teladan bagi umat manusia.

### §5.5 — Jalalayn dan Mokhtasar — 5/5

**Jalalayn (surahquran):** 3:91 = 606 kar; 3:92 = 454 kar; 3:93 = 667 kar; 3:94 = 265 kar; 3:95 = 375 kar — **total 2.367 kar**. **Mokhtasar (surahquran):** 3:91 = 351 kar; 3:92 = 373 kar; 3:93 = 665 kar; 3:94 = 383 kar; 3:95 = 395 kar — **total 2.167 kar**. Terjemahan Shihab (surahquran): 347/446/706/203/273 (total 1.975 kar). Terjemahan Muntakhab (surahquran): 348/447/707/204/275 (total 1.981 kar) — lihat D-1472 di §5.6.

#### Ringkasan isi Jalalayn per ayat (kata-kata sendiri)

**3:91 — tebusan tidak diterima.** Jalalayn membaca ayat ini secara harfiah: orang kafir yang mati dalam kekafiran — emas sepenuh bumi tidak diterima sebagai tebusan dari mereka walau mereka hendak menebus diri dengannya; bagi mereka siksa yang pedih dan tidak ada penolong.

**3:92 — infak harta yang dicintai.** Jalalayn membaca *al-birr* sebagai kebajikan yang sempurna (pahala surga) — tidak dicapai kecuali dengan menginfakkan harta yang dicintai; Allah Maha Mengetahui apa yang diinfakkan.

**3:93 — makanan halal dan nazar Ya'qub; ekor 3:92 memuat asbab (lihat §5.8).** Jalalayn membaca ayat ini sebagai penjelasan bahwa semua makanan halal bagi Bani Israil kecuali yang diharamkan Ya'qub atas dirinya (daging dan susu unta) karena sakit — sebelum Taurat diturunkan. Tantangan "bawalah Taurat dan bacalah" ditujukan kepada Yahudi yang mengklaim sebaliknya. **Ekor Jalalayn 3:93** mencatat bahwa Yahudi kebingungan dan tidak mengemukakan Taurat — tergabung dalam peristiwa yang sama dengan asbab 3:93.

**3:94 — dusta sesudah bukti.** Jalalayn membaca ayat ini secara harfiah: siapa yang mengada-adakan dusta atas Allah sesudah penjelasan itu — mereka itulah orang-orang zalim.

**3:95 — perintah mengikuti millah Ibrahim; ekor 3:95 menunjuk sabab 3:96.** Jalalayn membaca ayat ini sebagai perintah mengikuti agama Ibrahim yang lurus (*ḥanīf*) — bukan Yahudi, bukan Nasrani. **Ekor Jalalayn 3:95** menunjuk sabab 3:96 (soal kiblat) — di luar rentang ini; dicatat sebagai penunjuk saja (lihat §5.8).

#### Ringkasan isi Mokhtasar per ayat (kata-kata sendiri)

**3:91 — tebusan tidak diterima.** Mokhtasar membaca ayat ini sebagai penegasan bahwa orang kafir yang mati dalam kekafiran tidak dapat menebus dirinya dengan emas sepenuh bumi; bagi mereka siksa yang pedih dan tidak ada penolong.

**3:92 — infak harta yang dicintai.** Mokhtasar membaca ayat ini sebagai dorongan menginfakkan harta yang dicintai — itulah jalan mencapai kebajikan yang sempurna; Allah Maha Mengetahui setiap infak.

**3:93 — makanan halal dan nazar Ya'qub.** Mokhtasar membaca ayat ini sebagai penjelasan bahwa semua makanan halal bagi Bani Israil kecuali yang diharamkan Ya'qub atas dirinya karena sakit — sebelum Taurat; tantangan "bawalah Taurat" membuktikan kebenaran Nabi Muhammad.

**3:94 — dusta sesudah bukti.** Mokhtasar membaca ayat ini sebagai penegasan bahwa siapa yang mengada-adakan dusta atas Allah sesudah bukti yang terang — mereka itulah orang-orang zalim.

**3:95 — perintah mengikuti millah Ibrahim.** Mokhtasar membaca ayat ini sebagai perintah mengikuti agama Ibrahim yang lurus — tauhid murni, bukan jalan Yahudi dan Nasrani.

### §5.6 — D-1472 (Terjemahan Shihab vs Muntakhab) — 129/129

**D-1472 kini 129/129 (124+5)** — kelima ayat rentang ini **strong verbatim**: 3:91 (Shihab 347 kar vs Muntakhab 348 kar), 3:92 (446 vs 447), 3:93 (706 vs 707), 3:94 (203 vs 204), 3:95 (273 vs 275). Selisih hanya artefak tepi yang sudah dikenal: "." di akhir Muntakhab (3:91, 3:92, 3:94), gaya kutip + "." (3:93), '."' (3:95; Shihab 273 kar vs Muntakhab 275 kar). **Tidak ada pola selisih baru.** (Perincian diff ada di `banding-3-91-95.txt`.)

### §5.7 — E8: ujaran malaikat 3:47 — TETAP TERBUKA s.d. 3:95

**"malaikat"/"Jibril" = 0** di semua sumber rentang ini — Hamka 3:91–95, Mishbah blok AYAT 91, Mishbah 3:92-pdftotext, tahlili 3:91–95, Jalalayn 3:91–95, Mokhtasar 3:91–95. **Ujaran malaikat 3:47 TETAP tanpa tutup yang dapat diidentifikasi di 3:47–3:95 (TERBUKA).** Tim tafsir yang memutus status ujaran 3:47.

### §5.8 — Asbab an-nuzul — SATU klaim baru, MASUK DRAF

**Satu klaim asbab 3:93 — MASUK DRAF** (perlu verifikasi dari sumber asbab primer; standar-korpus.md §11 C — semua asbab TAHAN DRAF sampai verifikasi primer):

- **3:93 — bantahan Yahudi soal daging/susu unta dan agama Ibrahim.** "Ketika orang-orang Yahudi mengatakan kepada Nabi saw., 'Anda mengakui diri Anda dalam agama Ibrahim padahal ia tidak memakan daging unta dan susunya,' turunlah ayat" — **Jalalayn ekor 3:92** (sumber: Jalalayn, tafsir sekunder — bukan sumber asbab primer). Latar: nazar Ya'qub karena sakit (Jalalayn 3:93, Wajiz 3:93, tahlili 3:93 — ketiganya sepakat Ya'qub mengharamkan daging dan susu unta atas dirinya karena sakit, sebelum Taurat). **3:94 tergabung dalam peristiwa yang sama** (Jalalayn ekor 3:93: Yahudi kebingungan, tidak mengemukakan Taurat — satu rangkaian bantahan). Kisah Abu Thalhah/Umar di tahlili 3:92 adalah **aplikasi pasca-turun — BUKAN asbab** (jangan dicatat sebagai asbab). Jalalayn ekor 3:95 menunjuk sabab 3:96 (soal kiblat) — **di luar rentang ini**; dicatat sebagai penunjuk saja, bukan klaim asbab rentang ini.

## §6 — Waqf (Tanzil) dan kumulatif

**Waqf rentang ini (Tanzil, tanda mandiri maupun menempel — dihitung programatis atas berkas Tanzil):** ۗ×3 (3:91 sesudah kata QAC #16; 3:93 sesudah kata QAC #17; 3:95 sesudah kata QAC #3), ۚ×1 (3:92 sesudah kata QAC #7), ۞×1 (di awal 3:93) — **total 5 tanda**. 3:94 tanpa tanda waqf maupun ۞.

**Waqf kumulatif awal mushaf s.d. 3:95 = 581** (ۖ192/ۗ150/ۚ201/ۙ6/ۘ4/ۛ4/۞24; delta rentang ini: ۗ+3, ۚ+1, ۞+1 — dihitung ulang sesi ini dari berkas Tanzil). **Surah 3 saja s.d. 3:95 = 91** (ۖ31/ۗ33/ۚ22/ۙ0/ۘ0/ۛ0/۞5). Waqf Bimas **tetap 647** (tidak terbaca — Bimas gagal; bukan hitungan baru).

## §7 — Daftar DRAF (butir baru, sekuensial D-3493–D-3565)

### §7.1 — Teks dan terjemahan (D-3493–D-3515; 23 butir)

| No. | Butir | Status |
|---|---|---|
| D-3493 | **Token rentang = 85 (24/15/24/11/11); kumulatif Surah 3 s.d. 3:95 = 1.623; Juz 3 FINAL = 2.622; total lab 7.739 + 29 Fatihah** | TERVALIDASI |
| D-3494 | SHA-256 per ayat (Tanzil) — 3:91 `6b45dbe3…c9467b`; 3:92 `26aa9e32…c88b94`; 3:93 `79fca470…8854`; 3:94 `fc0df568…1b53`; 3:95 `df3ff997…0387` (lihat §3.1) | TERVALIDASI |
| D-3495 | Codepoint rentang: syaddah 26, dagger 15, waslah 16, maddah 7, sukun 27, U+06DF 9, U+0654 0, tatweel 0, fathatan 3, dammatan 4, kasratan 1, U+06E2 1, U+06E5 0, U+06E6 3, U+06E7 0, U+06ED 0, U+06D5 0 | TERVALIDASI |
| D-3496 | **Tidak ada codepoint baru vs Surah 2** (himpunan codepoint rentang ini ⊆ himpunan Surah 2 — diverifikasi atas seluruh 6.236 baris Tanzil) | TERVALIDASI |
| D-3497 | **QC `text_uthmani` strict 2/5 (3:92, 3:95); 5/5 setelah strip tatweel; 5 sisipan tatweel QC pada 5 kata** (3:91:17, 3:91:24, 3:93:24, 3:94:9, 3:94:11); seri strict Surah 3 s.d. 3:95 = 25/95 | TERVALIDASI |
| D-3498 | **AQC `quran-uthmani` strict 1/5 (hanya 3:94); tambahan U+06ED ×6 + U+06E2 ×1** — U+06E2 tambahan 3:92:11 sesudah kasratan (pola baru: sebelumnya selalu sesudah fathatan/dammatan) | TERVALIDASI |
| D-3499 | **QC `words` array = QAC 5/5 (24/15/24/11/11)**; token 85 dikonfirmasi tim teks | TERVALIDASI |
| D-3500 | **Bayna.co 200; tombol 24/15/24/11/11 = QAC 5/5**; teks Arab cocok dengan Tanzil 5/5; waqf = Tanzil 5/5 | TERVALIDASI |
| D-3501 | **Bimas GAGAL ke-19** (403 ×2; shell Angular 4.999 byte — ukuran sama persis dengan lubang ke-13 s.d. ke-18); payload 403 = `{"code":403,"message":"Forbidden"}` (34 byte) | TERVALIDASI |
| D-3502 | **Terjemahan Kemenag 2019 3:91–95 TIDAK TERSEDIA** (kosong, bukan DRAF-dari-payload); jangan isi dari R33 | TERVALIDASI |
| D-3503 | **Latin Bimas 3:91–95 TIDAK TERSEDIA** (kosong, bukan DRAF-dari-payload); jangan isi dari Quran.com atau ingatan | TERVALIDASI |
| D-3504 | **Catatan kaki Bimas 3:91–95 TIDAK DIKETAHUI** (jangan tulis "tidak ada catatan kaki"); nomor terakhir terverifikasi tetap no. 86 (3:13) | TERVALIDASI |
| D-3505 | **Waqf Bimas 3:91–95 TIDAK TERSEDIA** (kosong, bukan DRAF-dari-payload); waqf Bimas kumulatif tetap 647 | TERVALIDASI |
| D-3506 | Saheeh 5/5; `<sup>` total 2 (3:92 foot_note=196065 sesudah "[reward]"; 3:95 foot_note=196066 di akhir); petik ganda 3:93=2, 3:95=2; U+00AD 0; **E8 tetap TERBUKA s.d. 3:95** | TERVALIDASI |
| D-3507 | R33 5/5; `<sup>` total 2 (3:93 foot_note=135082; 3:94 foot_note=135083); petik ganda 3:93=2, 3:95=2; U+00AD 0 | TERVALIDASI |
| D-3508 | Pra-2019 5/5 + catatan redaksi (3:91 "diantara"/"siksa"; 3:92 "menafkahkan sehahagian"; 3:93 "melainkan" + sisipan panjang; 3:94 "barangsiapa"/"dusta"; 3:95 "bukanlah dia termasuk orang-orang yang musyrik") | TERVALIDASI |
| D-3509 | **Batas mushaf BARU: halaman 62 dibuka 3:92; rukuk 51 dibuka 3:92; rubʿ 25 dibuka 3:93; Juz 4 dibuka 3:93 (Juz 3 berakhir 3:92)** — QC + AQC + Tanzil sepakat | TERVALIDASI |
| D-3510 | **Waqf Tanzil kumulatif s.d. 3:95 = 581** (ۖ192/ۗ150/ۚ201/ۙ6/ۘ4/ۛ4/۞24; delta ۗ+3, ۚ+1, ۞+1); Surah 3 saja = 91 (ۖ31/ۗ33/ۚ22/۞5) | TERVALIDASI |
| D-3511 | **U+06D5 = 0 di seluruh Tanzil** (dihitung ulang sesi ini); daftar Bimas "3:4:6 (berikutnya 3:49, 3:97)" tetap DRAF sisi Bimas; **3:49 tetap TIDAK TERVERIFIKASI** | TERVALIDASI |
| D-3512 | **U+06E2 kumulatif Surah 3 NAIK 17 → 18** (3:94:6 `min`); **U+06E6 kumulatif Surah 3 NAIK 12 → 15** (3:91:16, 3:92:14, 3:93:12 — ketiganya yāʾ kecil sesudah kasrah pada ḍamīr *-hī*); U+06E5 tetap 15; U+06E7 tetap 6; U+0654 kumulatif Surah 3 = 18; U+06ED kumulatif Surah 3 = 1 | TERVALIDASI |
| D-3513 | **D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞)** — dihitung ulang sesi ini (metode kanonik waslah→alif dahulu); tidak ada ayat-identik baru (kelima ayat grup ukuran 1) | TERVALIDASI |
| D-3514 | Paralel frasa baru (lihat §8) — 35 frasa 1/1; tautan terkuat 3:91 ≡ 2:161 (dua frasa 2/2); `falan yuqbala` 2/2; `libanī isrāʾīla` 5/5; `iftarā ʿalā Allāhi al-kadhiba` 2/2; `millata ibrāhīma ḥanīfan` 4/4 | TERVALIDASI |
| D-3515 | **Qiraat DRAF** (seluruh qiraat selain Hafs DRAF — tidak ada varian qiraat yang diputus sesi ini); rasm Utsmani lapis utama, imla'i belum diputuskan | DRAF |

### §7.2 — Anotasi (D-3516–D-3534; 19 butir)

| No. | Butir | Status |
|---|---|---|
| D-3516 | **Komposisi anotasi: 47 berkonten (44 TERVALIDASI + 3 DRAF) + 33 fungsi + 5 nama diri = 85**; per ayat 3:91 = 12+12+0; 3:92 = 8+7+0; 3:93 = 14+6+4; 3:94 = 5+6+0; 3:95 = 8+2+1 | TERVALIDASI |
| D-3517 | **38 akar berkonten berbeda, 41 lema** (35 akar berlema 1; 3 akar berlema >1: k-f-r 2, q-b-l 2, ṣ-d-q 2) | TERVALIDASI |
| D-3518 | **Total akar lab TETAP 502 (492 TERVALIDASI, 10 DRAF)** — 0 akar baru | TERVALIDASI |
| D-3519 | Verifikasi keberadaan: **38/38 akar HIT** pola eksak `\| akar \|` atas 563 berkas `.md` di `hidden_files`; hit terkecil terverifikasi sebagai pencatatan akar lab yang sah: m-l-ʾ 2 (2:246:4 *al-malaʾ*), n-y-l 2 (2:124:17 *yanālu*), f-r-y 2 (3:24:15 *yaftarūna*), dh-h-b 3 (2:17:10, 3:14:11), ḥ-n-f 5 (2:135:11, 3:67:9) | TERVALIDASI |
| D-3520 | **Lokus DRAF: 3** (ʾ-l-h ×3: 3:92:13, 3:94:4, 3:95:3) | DRAF |
| D-3521 | **ʾ-l-h ×3 DRAF** (a-l-h vs ism ʿalam — perdebatan warisan; standar-korpus.md §11 A1 TAHAN DRAF) | DRAF |
| D-3522 | **Ẓarf: TIDAK ADA saksi baru; saksi bebas berikutnya tetap 91** (0 lokus T/LOC pada rentang ini — diperiksa atas seluruh 85 baris morfologi QAC) | TERVALIDASI |
| D-3523 | ***baʿdi* 3:94:7 (N) BUKAN saksi** — genitif sesudah *min*; label QAC mengikuti iʿrāb lokus (preseden *baʿdi* 3:89:5) | TERVALIDASI |
| D-3524 | ***qabli* 3:93:14 (N) BUKAN saksi** — genitif sesudah *min*; label QAC mengikuti iʿrāb lokus (preseden *qablu* 2:108:10 — M-04) | TERVALIDASI |
| D-3525 | Bukan saksi: daftar fungsi lengkap di §4.9 (ACC/REL/CIRC/NEG/P/COND/DEM/PRON/SUB/EXP/RSLT) — **0 lokus T; 0 lokus LOC** | TERVALIDASI |
| D-3526 | **Nama diri 5**: Isrāʾīl 3:93:6, 3:93:10; al-Tawrāh 3:93:17, 3:93:20; Ibrāhīm 3:95:6 — semuanya PN QAC tanpa akar | TERVALIDASI |
| D-3527 | **Bayna `data-r` vs QAC — 0 mismatch**; Bayna tidak memecah token apa pun sesi ini; tidak ada lokus QAC-tanpa-akar yang diberi `data-r` oleh Bayna | TERVALIDASI |
| D-3528 | **QAC `wordmorphology.jsp` 85/85 lokus 200**; tidak ada lokus tanpa halaman morfologi; **tidak diperlukan pengganti** (batas D-1561 tidak terpicu) | TERVALIDASI |
| D-3529 | **QC kata = QAC 5/5; token 85 dikonfirmasi tim teks** (lihat D-3499) | TERVALIDASI |
| D-3530 | **Catatan leksikal:** lema baru untuk akar lama — *milʾ* (m-l-ʾ, lema ke-2) dan *ḥill* (ḥ-l-l, lema ke-4); *qabila* mengikuti dossier 3:86–90 (varian ejaan *qabala* di Baqarah dicatat); *milʾu al-arḍi dhahaban* 1/1; *tanālū* = kata yang sama dengan *yanālu* 2:124:17; *libanī* lema *banū*; *fa-itlūhā* dua ḍamīr | TERVALIDASI |
| D-3531 | Lema: k-f-r 2, q-b-l 2, ṣ-d-q 2; konvensi F3 TAHAN DRAF (tidak ada lema yang diputus sesi ini) | TERVALIDASI |
| D-3532 | **Pertanyaan tim anotasi untuk koordinator:** (a) 0 akar baru — konfirmasi total akar lab tetap 502; (b) 0 saksi ẓarf baru — konfirmasi saksi bebas berikutnya tetap 91; (c) token 85 — konfirmasi kumulatif Surah 3 = 1.623, Juz 3 FINAL = 2.622; (d) nama diri 5 — konfirmasi klasifikasi PN; (e) ejaan *qabila* vs *qabala* — varian ejaan dicatat, bukan dua lema | DRAF |
| D-3533 | **Hamka: Juz 4 dibuka 3:92 menurut cetakan Al-Azhar vs QC/AQC Juz 4 dibuka 3:93** — perbedaan pembagian juz (temuan, bukan putusan; lihat §5.1.2) | DRAF |
| D-3534 | **Rujukan Hamka "ayat 176" diduga 2:177** (salah cetak/OCR; preseden D-2769) — perlu verifikasi cetak | DRAF |

### §7.3 — Tafsir (D-3535–D-3554; 20 butir)

| No. | Butir | Status |
|---|---|---|
| D-3535 | **Hamka 5/5, total segmen 36.696 kar** (13.114/18.814/2.512/464/1.792); komentar proper ≈ 25.519 kar bersih (minus Muqaddimah Juz 4 10.644 + header 204 + derau ekor 92 ≈329); karakter Arab 0; semua segmen berlabel `(pangkal ayat N)`, tanpa marker `(ayat N)` | TERVALIDASI |
| D-3536 | **Hamka 3:91** (komentar 2.356 kar + Muqaddimah Juz 4 10.644 kar + ekor kutipan 3:92 115 kar) — macam kafir ketiga; emas tidak menutupi kebobrokan jiwa; *bi qalbin salim*; mahkamah dunia vs mahkamah Tuhan | TERVALIDASI |
| D-3537 | **Hamka 3:92** (18.814 kar — terpanjang rentang ini) — *birr*; Abu Thalhah/Bairuha' → Zaid bin Tsabit & Ubay bin Ka'ab (Muslim); Zaid bin Haritsah/Subul → Usamah; Abu Thalhah kedua (tamu, QS 59:9); Umar/dayang Persia; Abdullah bin Umar/dayang Rum → Nafi' (ikan/roti/dirham); kepala kambing 7 rumah (Abu Talib al-Makki, Ghazali); Abu Hasan al-Anthaki 30 sufi/roti; Abdullah bin Ja'far/budak/anjing; Rasulullah/baju; *hobby* dari *ḥubb* | TERVALIDASI |
| D-3538 | **Hamka 3:93** (2.512 kar) — dua sanggahan Yahudi; Ya'qub bergumul (Kejadian 32:25–28); Taurat tidak dipercaya; Ulangan 14:7 (footnote); Isa menghalalkan kembali makanan (rujuk 3:50) | TERVALIDASI |
| D-3539 | **Hamka 3:94** (464 kar — terpendek rentang ini) — adat/pantangan buatan sendiri didakwakan sebagai wahyu | TERVALIDASI |
| D-3540 | **Hamka 3:95** (1.792 kar) — millah Ibrahim, pokok vs ranting; Yahudi (Uzair) dan Nasrani (Isa); beralih ke 3:96 (Bakkah) | TERVALIDASI |
| D-3541 | Pemotongan segmen Hamka (rantai tersambung 371069 → 407770; segmen 95 berakhir di pangkal 96) | TERVALIDASI |
| D-3542 | **Halaman Hamka — inferensi DRAF:** 3:91 836–842; 3:92 843–849; 3:93 849–850; 3:94 850; 3:95 850–851 (belum diverifikasi terhadap cetakan; halaman 849 dipakai bersama 3:92 ekor, 3:93, 3:94 awal) | DRAF |
| D-3543 | **Mishbah TIDAK SEIMBANG** — 3:91 penuh 2.493 kar; 3:92 PULIHAN pdftotext 1.556 kar (parsial); **3:93–94 KOSONG di kedua berkas** (celah sumber, halaman cetak ±152–156 tidak terekstrak); 3:95 ekor saja 462 kar | TERVALIDASI |
| D-3544 | **Mishbah 3:91** (2.493 kar; kepala rusak ±98 kar) — taubat sesudah mati tak diterima; di dunia dosa dihapus lewat sedekah, di akhirat tidak; *lām* pada *lahum* = kepemilikan/kelengketan siksa; Ahlul Kitab percaya tebusan tawanan (rujuk QS 2:85); derau OCR: "emas sepenuh bone", "OS. al-Baqarah \|2): 85", "huruf /4m… bum (labur)" | TERVALIDASI |
| D-3545 | **Mishbah 3:92 PULIHAN** (`mishbah2_pdftotext.txt`, 1.556 kar; kepala rusak ±91 kar; terputus di tengah kalimat "…kecintaan yang demikian besar terhadap kehidupan dunia"; folio cetak 151) — kapan/bagaimana nafkah bermanfaat; Thabathaba'i/al-Mizan: hubungan ayat tak jelas, mungkin masih ditujukan kepada Bani Isra'il | TERVALIDASI |
| D-3546 | **Mishbah 3:93–94 KOSONG** (celah sumber; 0 penanda AYAT 93/94 di wilayah Ali 'Imran kedua berkas; pdftotext melompat 151→157) — **jangan isi dari tafsir lain** | TERVALIDASI |
| D-3547 | **Mishbah 3:95 ekor** (462 kar `mishbah2.txt` / 451 kar pdftotext — selisih 11 kar artefak) — Ibrahim teladan yang dihormati Yahudi/Nasrani; pengajaran untuk semua muslim/mukmin | TERVALIDASI |
| D-3548 | **Folio Mishbah: AYAT 91 ≈ 141,02 (kalibrasi lama, inferensi — DRAF)**; nomor halaman tercetak pdftotext (148 untuk 3:90, 151 untuk 3:92, 157 untuk 3:96) mengisyaratkan kalibrasi itu mungkin rendah ±8–10 — D8 TAHAN DRAF (kalibrasi folio perlu ditinjau ulang) | DRAF |
| D-3549 | **Tahlili 5/5** (surahquran 8.625 kar; equran 7.594 kar); **pola equran menghilangkan matn Arab KEMBALI 3×** — 3:91: 131 huruf (QS 57:15, blok 152 kar); 3:92: 252 huruf (QS 2:267, blok 289 kar; plus penanda "¦"); 3:93: 508 huruf (QS 6:146 blok 275 kar + QS 4:160–161 blok 302 kar); total **891 huruf Arab** hilang di equran; 3:94 norm-equal; 3:95 norm-equal modulo spasi | TERVALIDASI |
| D-3550 | **Wajiz 5/5; ringkas = Wajiz verbatim 5/5** (qurano 3.925 kar; Wajiz 3.919 kar; selisih hanya artefak spasi/kutip/pemenggalan baris); **F-334: 0/5 mentah** (tidak perlu adjudikasi; nol 3:93/3:94 trivial karena Mishbah kosong) | TERVALIDASI |
| D-3551 | **Jalalayn 5/5** (606/454/667/265/375, total 2.367 kar); **Mokhtasar 5/5** (351/373/665/383/395, total 2.167 kar); Terjemahan Shihab 347/446/706/203/273 (total 1.975); Muntakhab 348/447/707/204/275 (total 1.981) | TERVALIDASI |
| D-3552 | **D-1472 = 129/129** (124+5 — hanya artefak tepi `.`/`"` yang sudah dikenal; tidak ada pola selisih baru) | TERVALIDASI |
| D-3553 | **E8: "malaikat"/"Jibril" = 0 di semua sumber rentang ini** — ujaran malaikat 3:47 **TETAP TERBUKA s.d. 3:95** | TERVALIDASI |
| D-3554 | **Asbab 3:93 MASUK DRAF** — bantahan Yahudi soal daging/susu unta dan agama Ibrahim (Jalalayn ekor 3:92; latar nazar Ya'qub karena sakit — Jalalayn/Wajiz/tahlili 3:93 sepakat); 3:94 tergabung dalam peristiwa yang sama; kisah Abu Thalhah/Umar di tahlili 3:92 adalah aplikasi pasca-turun, BUKAN asbab; Jalalayn ekor 3:95 menunjuk sabab 3:96 (di luar rentang) | DRAF |

### §7.4 — Validasi (D-3555–D-3565; 11 butir)

| No. | Butir | Status |
|---|---|---|
| D-3555 | **Batas mushaf BARU — EMPAT:** halaman 62 (dibuka 3:92); rukuk 51 (dibuka 3:92); rubʿ 25 (dibuka 3:93); Juz 4 dibuka 3:93 — **Juz 3 berakhir 3:92 (total Juz 3 FINAL = 2.622 token)** | TERVALIDASI |
| D-3556 | **Waqf Tanzil s.d. 3:95 = 581** (ۖ192/ۗ150/ۚ201/ۙ6/ۘ4/ۛ4/۞24; delta ۗ+3, ۚ+1, ۞+1); Surah 3 saja = 91 | TERVALIDASI |
| D-3557 | **Waqf Bimas tetap 647** (tidak terbaca — Bimas gagal; bukan hitungan baru) | TERVALIDASI |
| D-3558 | **Bimas gagal ke-19; eskalasi live-browser re-read 3:16–95** (lubang 2019/latin/catatan kaki/waqf kini mencakup 80 ayat) | DRAF |
| D-3559 | **E8 tetap TERBUKA s.d. 3:95** (ujaran malaikat 3:47 — tidak ada penutup yang dapat diidentifikasi) | DRAF |
| D-3560 | **D-1472 = 129/129** (124+5) | TERVALIDASI |
| D-3561 | **D-1503 TIDAK BERUBAH** (98/773 strip-۞, 97/772 keep-۞); tidak ada ayat-identik baru | TERVALIDASI |
| D-3562 | **Paralel frasa baru** (lihat §8) — 35 frasa 1/1; tautan terkuat 3:91 ≡ 2:161 | TERVALIDASI |
| D-3563 | **Ẓarf: 0 saksi baru; saksi bebas berikutnya tetap 91** | TERVALIDASI |
| D-3564 | **Total akar lab tetap 502 (492 TERVALIDASI, 10 DRAF); 0 akar baru** | TERVALIDASI |
| D-3565 | **Asbab 3:93 MASUK DRAF; Mishbah 3:93–94 KOSONG — celah sumber** (tindak lanjut: baca ulang dari cetakan/PDF gambar, preseden tindak lanjut D9 untuk 3:54–55) | DRAF |

## §8 — Paralelisme

**D-1503 TIDAK BERUBAH: 98/773 (strip-۞), 97/772 (keep-۞)** — dihitung ulang sesi ini dari berkas Tanzil (metode kanonik: waslah→alif dahulu). Tidak ada ayat-identik baru: kelima ayat rentang ini masing-masing grup ukuran 1 (tidak ada ayat lain yang identik penuh dengan 3:91, 3:92, 3:93, 3:94, maupun 3:95).

**Frasa unik (1/1) rentang ini: 35** — 3:91 = 6; 3:92 = 7; 3:93 = 17; 3:94 = 3; 3:95 = 2. (Daftar lengkap frasa ada di `paralel-3-91-95.txt`.)

Paralel kunci (frasa ≥2 kata, hitungan atas seluruh Quran — Tanzil, waslah→alif):

- **3:91** — `alladhīna kafarū wa-mātū` **2/2** (2:161, 3:91); `kafarū wa-mātū wa-hum kuffār` **2/2** (2:161, 3:91); `falan yuqbala` **2/2** (3:85, 3:91); `wa-mā lahum min nāṣirīn` **5/5** (3:22, 3:56, 3:91, 16:37, 30:29); `ʿadhābun alīm` **37/37**; `milʾu al-arḍi dhahaban` **1/1**; `min aḥadihim` **1/1**.
- **3:92** — `wa-mā tunfiqū min shayʾin` **2/2** (3:92, 8:60); `fa-inna Allāha bihī ʿalīm` **3/3** (2:215, 2:273, 3:92); `lan tanālū l-birra` **1/1**; `mimmā tuḥibbūn` **1/1**.
- **3:93** — `libanī isrāʾīla` **5/5**; `in kuntum ṣādiqīn` **28/28**; `kullu l-ṭaʿāmi` **1/1**; `mā ḥarrama isrāʾīlu ʿalā nafsihī` **1/1**; `min qabli an tunazzala l-tawrātu` **1/1**; `fa-tū bil-tawrāti fa-itlūhā` **1/1**.
- **3:94** — `iftarā ʿalā Allāhi al-kadhiba` **2/2** (3:94, 61:7); `ʿalā Allāhi al-kadhiba` **10** (9 ayat); `min baʿdi dhālika` **12/12**; `baʿdi dhālika` **23/23**; `fa-ulāika humu al-ẓālimūn` **6/6**; `humu al-ẓālimūn` **8/8**.
- **3:95** — `millata ibrāhīma ḥanīfan` **4/4**; `ḥanīfan wa-mā kāna mina al-mushrikīn` **4/4** (2:135, 3:95, 6:161, 16:123); `wa-mā kāna mina al-mushrikīn` **5/5** (+3:67); `mina al-mushrikīn` **17/17**; `ṣadaqa Allāhu` **2/2 kata-murni** (3:95, 48:27); `fī al-ākhirati` **24/24** (dikonfirmasi ulang); `baʿda dhālika` **23/23** (dikonfirmasi ulang).

**Tautan antar-ayat terkuat rentang ini:** 3:91 ≡ 2:161 (dua frasa 2/2 — `alladhīna kafarū wa-mātū` dan `kafarū wa-mātū wa-hum kuffār`); 3:91 ≡ 3:85 (`falan yuqbala` 2/2); 3:92 ≡ 8:60 (`wa-mā tunfiqū min shayʾin` 2/2) dan ≡ 2:215/2:273 (`fa-inna Allāha bihī ʿalīm` 3/3); 3:94 ≡ 61:7 (`iftarā ʿalā Allāhi al-kadhiba` 2/2); 3:95 ≡ 2:135/6:161/16:123 (`ḥanīfan wa-mā kāna mina al-mushrikīn` 4/4) dan ≡ 3:67 (`wa-mā kāna mina al-mushrikīn` 5/5).

## §9 — Kumulatif dan putusan koordinator

### §9.1 — Kumulatif

| Butir | Sebelum (s.d. 3:90) | Sesudah (s.d. 3:95) |
|---|---|---|
| Token Surah 3 | 1.538 | **1.623** (+85) |
| Token Juz 3 | 2.583 | **2.622 FINAL** (+39 — hanya 3:91–92; Juz 3 berakhir 3:92) |
| Total lab | 7.654 + 29 Fatihah | **7.739 + 29 Fatihah** (+85) |
| Akar lab | 502 (492 T, 10 D) | **502 (492 T, 10 D)** — tidak berubah |
| Saksi ẓarf bebas berikutnya | 91 | **91** — tidak berubah |
| Halaman mushaf | 61 (dibuka 3:84) | **62 (dibuka 3:92)** |
| Rukuk | 50 (dibuka 3:81) | **51 (dibuka 3:92)** |
| Rubʿ | 24 (dibuka 3:75) | **25 (dibuka 3:93)** |
| Juz | 3 | **4 (dibuka 3:93)** |
| Bimas gagal | ke-18 | **ke-19** |
| Waqf Tanzil (awal mushaf) | 576 | **581** (delta ۗ+3, ۚ+1, ۞+1) |
| U+06E2 Surah 3 | 17 | **18** |
| U+06E6 Surah 3 | 12 | **15** |
| QC strict Surah 3 | 23/90 | **25/95** |
| D-1472 | 124/124 | **129/129** |
| D-1503 | 98/773, 97/772 | **98/773, 97/772** — tidak berubah |
| E8 (ujaran malaikat 3:47) | TERBUKA s.d. 3:90 | **TERBUKA s.d. 3:95** |
| Nomor D berikutnya | D-3493 | **D-3566** |

### §9.2 — Putusan koordinator (12 butir — DIKUNCI koordinator 2026-12-01)

1. **Batas mushaf baru — DIKUNCI:** halaman 62 dibuka 3:92; rukuk 51 dibuka 3:92; rubʿ 25 dibuka 3:93; **Juz 4 dibuka 3:93 — Juz 3 berakhir 3:92 (total Juz 3 FINAL = 2.622 token)**. Masuk peta mushaf lab.
2. **Saksi ẓarf: TIDAK ADA saksi baru — DIKUNCI** (0 lokus T/LOC; *baʿdi* 3:94:7 dan *qabli* 3:93:14 = N, bukan saksi). Saksi bebas berikutnya **tetap 91**.
3. **Akar lab tetap 502; 0 akar baru — DIKUNCI** (D-3518/D-3564). Kumulatif token: Surah 3 = 1.623; Juz 3 FINAL = 2.622; total lab = 7.739 + 29 Fatihah.
4. **Asbab 3:93 MASUK DRAF — DIKUNCI sebagai DRAF** (D-3554) — bantahan Yahudi soal daging/susu unta dan agama Ibrahim (Jalalayn ekor 3:92). Perlu verifikasi dari sumber asbab primer sebelum naik status (§11 C).
5. **Mishbah 3:93–94 KOSONG — celah sumber — DIKUNCI** (D-3546/D-3565). Tindak lanjut: baca ulang dari cetakan/PDF gambar (preseden tindak lanjut D9 untuk 3:54–55). Dossier 3:93–94 tetap kosong di kolom Mishbah — **jangan isi dari tafsir lain**.
6. **Mishbah 3:92 PULIHAN dari `mishbah2_pdftotext.txt` — DITERIMA sebagai saksi Mishbah parsial — DIKUNCI** (D-3545). Buku yang sama, ekstraksi mentah lab sendiri — bukan tafsir lain. Beri label asal eksplisit di prototipe ("pulihan dari pdftotext — parsial, terputus di tengah kalimat").
7. **Folio Mishbah — kalibrasi mungkin rendah ±8–10 — TAHAN DRAF — DIKUNCI** (D-3548): AYAT 91 ≈ 141,02 (kalibrasi lama) vs nomor halaman tercetak pdftotext (148 untuk 3:90, 151 untuk 3:92, 157 untuk 3:96). D8 TAHAN DRAF — kalibrasi folio Mishbah perlu ditinjau ulang.
8. **Muqaddimah Juz 4 — DIKUNCI** (D-3533/§5.1.2): (a) Muqaddimah Juz 4 (10.644 kar) **tetap tercatat di dossier 3:91–95** — posisinya di segmen 91, sesudah ujung ayat 91 dan sebelum ayat 92 (terverifikasi dari hamka-3-91-95.txt); dirujuk ulang di dossier 3:96–100. (b) Perbedaan pembagian juz dicatat sebagai temuan tetap di standar-korpus.md §11: cetakan Al-Azhar memulai Juz 4 pada **3:92** ("Ayat 92 hingga 200"), sedangkan mushaf standar (Tanzil/QC/AQC) pada **3:93**; peta mushaf lab memakai batas standar.
9. **Rujukan Hamka "ayat 176" diduga 2:177 — DRAF — DIKUNCI sebagai DRAF** (D-3534) — perlu verifikasi cetak (preseden D-2769).
10. **Bimas gagal ke-19 — TERBUKA, eskalasi ke agen induk — DIKUNCI** (D-3558): lubang 2019/latin/catatan kaki/waqf kini mencakup 80 ayat (3:16–95). Live-browser re-read quran.kemenag.go.id/quran/3.
11. **AQC U+06E2 tambahan sesudah kasratan (3:92:11 `shayʾin`) — DIKUNCI sebagai perbedaan edisi** (D-3498) — pola baru vs rentang sebelumnya; tidak mengubah saksi utama (Tanzil).
12. **E8 tetap TERBUKA s.d. 3:95 — DIKUNCI** (D-3553/D-3559) — ujaran malaikat 3:47 tanpa tutup yang dapat diidentifikasi.
