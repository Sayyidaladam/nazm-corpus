# Dossier QS 10 Yunus 10:31–35 (Rentang 7)

| Butir | Isi |
|---|---|
| Surah / ayat | 10:31–35 (Yunus), 5 ayat, Juz 11 |
| NTOK (QAC = Tanzil) | **94** (27 + 11 + 10 + 17 + 29); split Tanzil 29 + 13 + 10 + 19 + 32 = 103, dikurangi 9 waqf |
| Karakter Arab | **809** (246 + 107 + 87 + 147 + 222) |
| Akar baru | **0** — total akar lab tetap **890** (880 T, 10 D) bila diterima — REKONSILIASI KOORDINATOR |
| Lokus DRAF | **5** — s-m-w ×1 (31:5 *l-samāi*) + ʾ-l-h ×4 (31:24, 32:2, 34:11, 35:10 *l-lahu*) |
| Saksi ẓarf baru | **1** — **577** *baʿda* 32:6 (T, b-ʿ-d, TERVALIDASI); 578–586 tidak terpakai |
| Waqf | **9** (ۚ ×4: 10:31 ×2, 10:34, 10:35; ۖ ×4: 10:32 ×2, 10:34, 10:35; ۗ ×1: 10:35); tanpa ۞ = 9, dengan ۞ = 9 — **TIDAK ADA ۞** di rentang ini |
| Batas mushaf | Halaman 212 (10:31–33) → 213 (10:34–35); rukuk 175; hizb 22; rubʿ 85; Juz 11 (QC + AQC sepakat 5/5) |
| D-1472 | Terjemahan-saja **5/5**; teks utuh **5/5**; semua tanpa-catatan-kaki; kumulatif **REKONSILIASI KOORDINATOR** (terjemahan-saja 1.109/1.110; teks-utuh 410/412) |
| Bimas | Gagal ke-**215** (web-api verses + quran 403, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — identik QS 7/8/9); lubang **1.060 ayat**; attempt 200, 4.999 byte |
| Bayna | 404, 5.419 byte, md5 `89050d5b15a92d54602d6494c606c475` |
| Qurano | Slug `10-yunus` terverifikasi; rasio 0,8926 / **0,9455** / 0,9655 / 0,8889 / 0,9661 — **semua TERUKUR, TIDAK ADA bleed** |
| Tahlili | TIDAK ADA geser/duplikat terdeteksi; rujukan BENAR (39:21, 10:96–97, 20:50) |
| Asbab | **0 kandidat** — hanya hit 'sebab' kausal (Tahlili 31 ×2, 32 ×1, 33 ×1; Jalalayn 31 ×1, 33 ×1; Shihab/Muntakhab 33 ×1) |
| Qiraat | **TIDAK ADA** catatan varian ('qiraat' 0×, 'dibaca' 0×, 'nasakh' 0×) |
| E8 | Tetap **TERBUKA** — 'malaikat' 1× di Tahlili 10:34 (daftar sembahan, bukan pembahasan malaikat), 'Jibril' 0× |
| D-1503 | Tidak berubah (98/773, 97/772); **TIDAK ADA paralel ayat-utuh baru** (kelima ayat group size 1) |
| Hamka / Mishbah | **TIDAK ADA** (hamka02.txt berakhir di penutup QS 4; mishbah2.txt berakhir di tengah AYAT 153 QS 4); F-334 tetap 95, tidak terukur |

## §2 Metode dan sumber (D-15543–D-15545)

**Teks Arab HANYA dari Tanzil** `tanzil/quran-uthmani-txt2.txt` (SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — COCOK, dicek 2026-12-09). Tidak ada Arab yang diketik tangan; semua teks Arab di dossier ini disalin programatis dari Tanzil dan diverifikasi SHA-256 per ayat byte-per-byte. QS 10 basmalah hanya di 10:1 — tidak ada di rentang ini, tidak ada pengurang basmalah; QS 10 tidak punya muqatta'at.

**Fetch (D-15543):** QC (api.quran.com v4, words=true, terjemahan 20+33) 200 untuk kelima ayat; AQC (api.alquran.cloud quran-uthmani + id.indonesian) 200; surahquran 200; qurano 200 (slug `10-yunus` terverifikasi dari isi halaman — memuat ayat QS 10 yang benar); Bayna 404 (5.419 byte, md5 `89050d5b15a92d54602d6494c606c475`); Bimas web-api 403 (34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — identik dengan QS 7/8/9), attempt 200 (4.999 byte). QAC Leeds: **94/94, bad=[]** (27/27, 11/11, 10/10, 17/17, 29/29; hitung split 29/13/10/19/32).

**D-1472 normalizer DIPERLUAS (putusan koordinator D-7482, 2026-12-02):** kupas apostrof/tanda kutip AWAL (`'`, `‘`, `\"`, `“`) di samping koma penutup (D-7237) — berlaku ke depan; normalizer juga menyatukan `'` lurus → `’` kurva dan mengupas `“”\"` di mana saja. D-1472 diukur atas teks Shihab/Muntakhab surahquran APA ADANYA dan atas bagian terjemahan saja (putusan D-7540) — di rentang ini kelima ayat memakai metode tanpa-catatan-kaki (awal-teks; `( 1)` 0×); lihat `d1472-ulang-10-31-35.py`.

**Kriteria saksi (R-QS8-06 + R-QS8-08, diputuskan pengguna 2026-12-09; R-QS9-02):** lokus ẓarf berakar TERVALIDASI (kelas LOC/T + N-temporal) → saksi; T murni fungsi tanpa akar → bukan; DRAF-bentuk → bukan; N-kelas ẓarf-makan berfungsi genitif DINOMORI per lema (R-QS8-08); *baʿda* kelas T DITERIMA sebagai saksi (R-QS9-02(2), preseden R-QS7-12); *abadan* DITOLAK; *yawm* N, *dūn* N, *ʿāmin* DITOLAK (R-QS9-02). Lokus meragukan dicatat sebagai kandidat Q untuk pengguna, tidak diputuskan sendiri.

## §3 Teks, transliterasi, dan terjemahan

### §3.1 Teks Arab (Tanzil, SHA-256 per ayat) (D-15546)

| Ayat | NTOK | Split | Kar | Waqf | SHA-256 |
|---|---|---|---|---|---|
| 10:31 | 27 | 29 | 246 | ۚ ×2 | `9bb9bc0af4576b0481d6aa005b754a9e7f367d7964dd1aab71cf09587829e6e9` |
| 10:32 | 11 | 13 | 107 | ۖ ×2 | `9e47dd158774367fd6c3851542c2b55470f57c2888e9f794536a9785159a2722` |
| 10:33 | 10 | 10 | 87 | 0 | `4353ddf576263fa9b3c8c9f9328bf778c96a24b5e246277199023679bb7a2b58` |
| 10:34 | 17 | 19 | 147 | ۚ ×1, ۖ ×1 | `77b0ff56a96f55af3f986c3146f99d1fa8971b3345b05726083c0c1d66355327` |
| 10:35 | 29 | 32 | 222 | ۚ ×1, ۗ ×1, ۖ ×1 | `f2a884a5da650f5f549781253fbefd198166e896617682f567cb73a658a45a83` |

**Total: 94 token, 809 karakter, waqf 9.** Selisih split-vs-NTOK = jumlah waqf per ayat (10:31: 2; 10:32: 2; 10:33: 0; 10:34: 2; 10:35: 3) — tidak ada selisih lain; QAC 94/94 cocok dengan Tanzil.

<!-- ARAB-10-31-35-START -->
- **10:31:** قُلْ مَن يَرْزُقُكُم مِّنَ ٱلسَّمَآءِ وَٱلْأَرْضِ أَمَّن يَمْلِكُ ٱلسَّمْعَ وَٱلْأَبْصَٰرَ وَمَن يُخْرِجُ ٱلْحَىَّ مِنَ ٱلْمَيِّتِ وَيُخْرِجُ ٱلْمَيِّتَ مِنَ ٱلْحَىِّ وَمَن يُدَبِّرُ ٱلْأَمْرَ ۚ فَسَيَقُولُونَ ٱللَّهُ ۚ فَقُلْ أَفَلَا تَتَّقُونَ
- **10:32:** فَذَٰلِكُمُ ٱللَّهُ رَبُّكُمُ ٱلْحَقُّ ۖ فَمَاذَا بَعْدَ ٱلْحَقِّ إِلَّا ٱلضَّلَٰلُ ۖ فَأَنَّىٰ تُصْرَفُونَ
- **10:33:** كَذَٰلِكَ حَقَّتْ كَلِمَتُ رَبِّكَ عَلَى ٱلَّذِينَ فَسَقُوٓا۟ أَنَّهُمْ لَا يُؤْمِنُونَ
- **10:34:** قُلْ هَلْ مِن شُرَكَآئِكُم مَّن يَبْدَؤُا۟ ٱلْخَلْقَ ثُمَّ يُعِيدُهُۥ ۚ قُلِ ٱللَّهُ يَبْدَؤُا۟ ٱلْخَلْقَ ثُمَّ يُعِيدُهُۥ ۖ فَأَنَّىٰ تُؤْفَكُونَ
- **10:35:** قُلْ هَلْ مِن شُرَكَآئِكُم مَّن يَهْدِىٓ إِلَى ٱلْحَقِّ ۚ قُلِ ٱللَّهُ يَهْدِى لِلْحَقِّ ۗ أَفَمَن يَهْدِىٓ إِلَى ٱلْحَقِّ أَحَقُّ أَن يُتَّبَعَ أَمَّن لَّا يَهِدِّىٓ إِلَّآ أَن يُهْدَىٰ ۖ فَمَا لَكُمْ كَيْفَ تَحْكُمُونَ
<!-- ARAB-10-31-35-END -->

### §3.2 Transliterasi SKB 1987 (D-15547)

Transliterasi skrip (`translit-10-31-35.py`, adaptasi `translit-9-31-35.py`) — hitungan kata cocok NTOK 94 (27/11/10/17/29). **Selisih skrip-vs-QAC: 27** (10:31: 10; 10:32: 5; 10:33: 1; 10:34: 5; 10:35: 6) — semua hifen/apostrof/hamzah/dagger-alif semata, kecuali 10:31 kata 13/19 (lihat bawah):
- 10:31: (5) skrip `lsamāʾi` vs QAC `l-samāi`; (9) `lsamʿa` vs `l-samʿa`; (12) `yukhriju` vs `yukh'riju`; (13) `l-ḥā` vs `l-ḥaya`; (15) `l-mayyiti` vs `l-mayiti`; (16) `wayukhriju` vs `wayukh'riju`; (17) `l-mayyita` vs `l-mayita`; (19) `l-ḥā` vs `l-ḥayi`; (22) `lamra` vs `l-amra`; (24) `llāhu` vs `l-lahu`.
- 10:32: (2) `llāhu` vs `l-lahu`; (4) `l-ḥaqqu` vs `l-ḥaqu`; (7) `l-ḥaqqi` vs `l-ḥaqi`; (9) `lḍalālu` vs `l-ḍalālu`; (11) `tuṣrafūna` vs `tuṣ'rafūna`.
- 10:33: (10) `yuʾminūna` vs `yu'minūna`.
- 10:34: (4) `shurakāʾikum` vs `shurakāikum`; (6) `yabdaʾuā` vs `yabda-u`; (11) `llāhu` vs `l-lahu`; (12) `yabdaʾuā` vs `yabda-u`; (17) `tuʾfakūna` vs `tu'fakūna`.
- 10:35: (4) `shurakāʾikum` vs `shurakāikum`; (8) `l-ḥaqqi` vs `l-ḥaqi`; (10) `llāhu` vs `l-lahu`; (12) `lil-ḥaqqi` vs `lil'ḥaqqi`; (16) `l-ḥaqqi` vs `l-ḥaqi`; (25) `yuhdā` vs `yuh'dā`.

Catatan: skrip menulis 10:31 kata 13 *l-ḥaya* dan kata 19 *l-ḥayi* sebagai `l-ḥā` — yāʾ ganda (ḥayy) luruh dalam transliterasi skrip karena dagger-alif; QAC membedakan keduanya (`l-ḥaya` vs `l-ḥayi`). Bukan selisih makna, melainkan keterbatasan skrip pada dagger-alif.

### §3.3 Waqf dan codepoint (D-15548)

**Waqf (D-15548):** 9 — ۚ ×4 (10:31 ×2, 10:34, 10:35), ۖ ×4 (10:32 ×2, 10:34, 10:35), ۗ ×1 (10:35). Tanpa ۞ = 9, dengan ۞ = 9 — **TIDAK ADA ۞** di rentang ini.

**Codepoint total rentang 10:31–35:** syaddah 38, dagger-alif 7, waslah 21, maddah 8, sukun 45, U+06DF 3, U+06E5 2, U+0621 1. **U+06E0: 0. Tatweel: 0. Fathatan/dammatan/kasratan: 0. U+06E2/U+06E6/U+06E7/U+06ED/U+0654: 0.**
- 10:31: syaddah 11, dagger-alif 1, waslah 10, maddah 1, sukun 17, U+0621 1.
- 10:32: syaddah 7, dagger-alif 3, waslah 4, sukun 4.
- 10:33: syaddah 4, dagger-alif 1, waslah 1, maddah 1, sukun 3, U+06DF 1.
- 10:34: syaddah 5, dagger-alif 1, waslah 3, maddah 1, sukun 9, U+06DF 2, U+06E5 2.
- 10:35: syaddah 11, dagger-alif 1, waslah 3, maddah 5, sukun 12.

### §3.4 Sumber daring — status per ayat (D-15549)

| Ayat | QC v4 | AQC uthmani | AQC id | surahquran | qurano |
|---|---|---|---|---|---|
| 10:31 | 200 (9.590 byte) | 200 (978 byte) | 200 (859 byte) | 200 (76.605 byte) | 200 (29.081 byte) |
| 10:32 | 200 (4.273 byte) | 200 (716 byte) | 200 (652 byte) | 200 (69.268 byte) | 200 (17.327 byte) |
| 10:33 | 200 (3.908 byte) | 200 (679 byte) | 200 (589 byte) | 200 (68.810 byte) | 200 (21.203 byte) |
| 10:34 | 200 (6.194 byte) | 200 (790 byte) | 200 (798 byte) | 200 (69.151 byte) | 200 (20.334 byte) |
| 10:35 | 200 (9.966 byte) | 200 (927 byte) | 200 (852 byte) | 200 (73.650 byte) | 200 (25.586 byte) |

QC `verse_key` terverifikasi 10:31–10:35; AQC surah 10 Yunus. Bimas: web-api verses + quran **403, 34 byte** (md5 `733f2b119fcb5a31e3b9656575ebee4a`); attempt/quran-attempt/site **200, 4.999 byte**. Bayna: **404, 5.419 byte** (md5 `89050d5b15a92d54602d6494c606c475`).

### §3.5 Terjemahan Kemenag 2019 (DRAF — Bimas tidak dapat dibaca) (D-15550–D-15554)

Karena Bimas gagal ke-215, teks di bawah ini adalah Quran.com resource 33 (R33) — redaksi ketiga, BUKAN Kemenag 2019 primer. **Status: DRAF** (P1207).

**R33 (tr33):** mentah 393 / 150 / 116 / 262 / 357 = **1.278 kar**; bersih sama (tanpa `<sup>`) (D-15550).
- 10:31: "Katakanlah (Muhammad), "Siapakah yang memberi rezeki kepadamu dari langit dan bumi, atau siapakah yang kuasa (menciptakan) pendengaran dan penglihatan, dan siapakah yang mengeluarkan yang hidup dari yang mati, dan mengeluarkan yang mati dari yang hidup, dan siapakah yang mengatur segala urusan?" Maka mereka akan menjawab, "Allah." Maka katakanlah, "Mengapa kamu tidak bertakwa (kepada-Nya)?""
- 10:32: "Maka itulah Allah, Tuhan kamu yang sebenarnya; maka tidak ada setelah kebenaran itu melainkan kesesatan. Maka mengapa kamu berpaling (dari kebenaran)?"
- 10:33: "Demikianlah telah tetap (hukuman) Tuhanmu terhadap orang-orang yang fasik, karena sesungguhnya mereka tidak beriman."
- 10:34: "Katakanlah, "Adakah di antara sekutumu yang dapat memulai penciptaan (makhluk), kemudian mengulanginya (menghidupkannya) kembali?" Katakanlah, "Allah memulai (penciptaan) makhluk, kemudian mengulanginya. Maka bagaimana kamu dipalingkan (menyembah selain Allah)?""
- 10:35: "Katakanlah, "Apakah di antara sekutumu ada yang membimbing kepada kebenaran?" Katakanlah, "Allahlah yang membimbing kepada kebenaran." Maka manakah yang lebih berhak diikuti, Tuhan yang membimbing kepada kebenaran, ataukah orang yang tidak mampu membimbing bahkan perlu dibimbing? Maka mengapa kamu (berbuat demikian)? Bagaimanakah kamu mengambil keputusan?"

**Pra-2019 (AQC id.indonesian):** 378 / 177 / 114 / 319 / 373 = **1.361 kar** (D-15551).
- 10:31: "Katakanlah: "Siapakah yang memberi rezeki kepadamu dari langit dan bumi, atau siapakah yang kuasa (menciptakan) pendengaran dan penglihatan, dan siapakah yang mengeluarkan yang hidup dari yang mati dan mengeluarkan yang mati dari yang hidup dan siapakah yang mengatur segala urusan?" Maka mereka akan menjawab: "Allah". Maka katakanlah "Mangapa kamu tidak bertakwa kepada-Nya)?""
- 10:32: "Maka (Zat yang demikian) itulah Allah Tuhan kamu yang sebenarnya; maka tidak ada sesudah kebenaran itu, melainkan kesesatan. Maka bagaimanakah kamu dipalingkan (dari kebenaran)?"
- 10:33: "Demikianlah telah tetap hukuman Tuhanmu terhadap orang-orang yang fasik, karena sesungguhnya mereka tidak beriman."
- 10:34: "Katakanlah: "Apakah di antara sekutu-sekutumu ada yang dapat memulai penciptaan makhluk, kemudian mengulanginya (menghidupkannya) kembali?" katakanlah: "Allah-lah yang memulai penciptaan makhluk, kemudian mengulanginya (menghidupkannya) kembali; maka bagaimanakah kamu dipalingkan (kepada menyembah yang selain Allah)?""
- 10:35: "Katakanlah: "Apakah di antara sekutu-sekuturmu ada yang menunjuki kepada kebenaran?" Katakanlah "Allah-lah yang menunjuki kepada kebenaran". Maka apakah orang-orang yang menunjuki kepada kebenaran itu lebih berhak diikuti ataukah orang yang tidak dapat memberi petunjuk kecuali (bila) diberi petunjuk? Mengapa kamu (berbuat demikian)? Bagaimanakah kamu mengambil keputusan?"

**Rasio difflib R33-bersih vs pra-2019 (karakter, autojunk=False):** 0,9702 / 0,8502 / 0,9913 / 0,8675 / 0,7425 (D-15552). Metode sama seperti dossier 9:21–25 dan 9:26–30 (karakter, autojunk=False).
**Tanda akhir ayat:** 10:31 `)?"` vs `)?"` (sama); 10:32 `)?` vs `)?` (sama); 10:33 `an.` vs `an.` (sama); 10:34 `)?"` vs `)?"` (sama); 10:35 `an?` vs `an?` (sama) (D-15553).

Perbedaan pokok R33 vs pra-2019 per ayat:
- 10:31: R33 "Katakanlah (Muhammad), ..." vs pra "Katakanlah: ..." (tanpa "(Muhammad)"); pra menulis "Mangapa" (sic) dan "...kepada-Nya)?"" dengan tanda kurung tutup berlebih.
- 10:32: R33 "Maka itulah Allah, Tuhan kamu yang sebenarnya; maka tidak ada setelah kebenaran itu melainkan kesesatan. Maka mengapa kamu berpaling (dari kebenaran)?" vs pra "Maka (Zat yang demikian) itulah Allah Tuhan kamu yang sebenarnya; maka tidak ada sesudah kebenaran itu, melainkan kesesatan. Maka bagaimanakah kamu dipalingkan (dari kebenaran)?"
- 10:33: R33 "Demikianlah telah tetap (hukuman) Tuhanmu..." vs pra "Demikianlah telah tetap hukuman Tuhanmu..." — hanya sisipan "(hukuman)".
- 10:34: R33 "Adakah di antara sekutumu yang dapat memulai penciptaan (makhluk), kemudian mengulanginya (menghidupkannya) kembali?" vs pra "Apakah di antara sekutu-sekutumu ada yang dapat memulai penciptaan makhluk, kemudian mengulanginya (menghidupkannya) kembali?"; R33 "Allah memulai (penciptaan) makhluk, kemudian mengulanginya. Maka bagaimana kamu dipalingkan (menyembah selain Allah)?" vs pra "Allah-lah yang memulai penciptaan makhluk, kemudian mengulanginya (menghidupkannya) kembali; maka bagaimanakah kamu dipalingkan (kepada menyembah yang selain Allah)?"
- 10:35: R33 "Apakah di antara sekutumu ada yang membimbing kepada kebenaran?" vs pra "Apakah di antara sekutu-sekuturmu [sic] ada yang menunjuki kepada kebenaran?"; R33 "Maka manakah yang lebih berhak diikuti, Tuhan yang membimbing kepada kebenaran, ataukah orang yang tidak mampu membimbing bahkan perlu dibimbing?" vs pra "Maka apakah orang-orang yang menunjuki kepada kebenaran itu lebih berhak diikuti ataukah orang yang tidak dapat memberi petunjuk kecuali (bila) diberi petunjuk?"

**Saheeh International (QC tr20):** mentah 267 / 107 / 127 / 154 / 250 = **905 kar**; bersih sama (`<sup>` 0) (D-15554). Teks lengkap tersimpan di `qc-10-31-35/qc-10-{v}.json`.

### §3.6 QC v4 dan AQC (D-15555–D-15558)

**QC v4 (D-15555):** kata murni COCOK 5/5; strict 3/5 (10:33, 10:34, 10:35); **5/5 sesudah strip tatweel**. Tatweel QC total 2 vs Tanzil 0 — 10:31 kata 10 (*wal-abṣāra*), 10:32 kata 9 (*l-ḍalālu*).

**AQC (D-15556):** **AQC == Tanzil 5/5 strict** — U+06ED **0 vs 0**; U+06E2 **0 vs 0**; U+06E6 0 vs 0; tatweel 0 vs 0; U+0621 1 vs 1; U+0654 0 vs 0; U+06DF 3 vs 3; **U+06E0 0 vs 0**. Strip-06ED **5/5**; strip-06ED+06E2 **5/5**; normBOTH **5/5**. **Residu pasca-strip: TIDAK ADA.**

**D-5839/D-6039 HIDUP di 1 lokus (D-15557):** normalisasi satu-arah U+0621→U+0654 atas AQC saja akan MERUSAK lokus ini, karena kedua sumber sepakat memakai U+0621: 10:31 kata 5 *l-samāi* (AQCnorm 'ٱلسَّمَآِٔ' vs TNZ 'ٱلسَّمَآءِ').

**Batas mushaf (D-15558):** QC + AQC sepakat 5/5 — halaman **212** (10:31–33) → **213** (10:34–35); rukuk **175** (kelima ayat); hizb **22** (kelima ayat); rubʿ **85** (kelima ayat); juz **11**. Batas baru vs 10:30: halaman 213 (dari 212), rukuk 175 (tetap), hizb 22 (tetap), rubʿ 85 (tetap); juz 11 tetap.

## §4 Morfologi (QAC Leeds)

### §4.1 Ringkasan morfologi (D-15559–D-15560)

**94/94 kata dimorfologi; mismatch kata-vs-tokenline []; mismatch fungsi-vs-akar [35:28 *kayfa* — lihat P1208].**
- 10:31: berkonten 19 (T17 D2), fungsi 8, khusus 0.
- 10:32: berkonten 7 (T6 D1), fungsi 4, khusus 0.
- 10:33: berkonten 5 (T5 D0), fungsi 5, khusus 0.
- 10:34: berkonten 11 (T10 D1), fungsi 6, khusus 0.
- 10:35: berkonten 15 (T14 D1), fungsi 14, khusus 0.
**Total: 57 berkonten (52 T + 5 D) + 37 fungsi + 0 khusus = 94.**

**31 akar berbeda; 33 lema; 2 akar berlema ganda:** ḥ-q-q (ḥaqq, ḥaqqa, aḥaqq), h-d-y (hadā, ihtadā).

Kelas berkonten: V 29, N 22, PN 4, T 1, ADJ 1. Kelas fungsi: P 10, CONJ 6, INTG 5, REL 4, REM 4, RES 2, NEG 2, SUB 2, DEM 1, ACC 1. Kelas khusus: (tidak ada — tidak ada nama diri di rentang ini).

### §4.2 Akar baru: 0 (D-15561)

**Akar BARU: 0.** Verifikasi 3 lapis:
- 0-hit pola eksak `| b-d-ʾ |` atas berkas .md di hidden_files (string count, bukan regex — bebas jebakan ṣ/ṭ QS 7; KECUALI `dossier-al-yunus-10-*.md` yang ditulis paralel oleh pekerja lain); b-d-ʾ adalah satu-satunya dari 31 akar rentang ini yang 0-hit; 30 akar lain semuanya ≥1 hit (terendah: ʾ-f-k 3 hit, ʿ-w-d 5 hit, k-y-f 4 hit, ṣ-r-f 4 hit).
- **b-d-ʾ ADA di `morph-table-*.json` rentang lain** — `morph-table-7-26-30.json` 7:29:15 *bada-akum* (lema *badaʾa*, V, TERVALIDASI) dan `morph-table-9-11-15.json` 9:13:10 *badaūkum* (lema *bada'a*, V, TERVALIDASI). Karena itu b-d-ʾ BUKAN akar baru — lapis (ii) menggugurkan satu-satunya kandidat 0-hit.
- Total akar lab tetap **890 (880 T, 10 D)** bila diterima koordinator — REKONSILIASI KOORDINATOR.

**BUKAN akar baru (kontrol terdekat):**
- **ʾ-f-k** (34:17 *tuʿfakūna*): 3 hit .md.
- **k-y-f** (35:28 *kayfa*): 4 hit .md (fungsi, INTG — lihat P1208).
- **ṣ-r-f** (32:11 *tuṣ'rafūna*): 4 hit .md.
- **ʿ-w-d** (34:9/15 *yuʿīduhu*): 5 hit .md.

**Tambalan morph-rows: TIDAK ADA** — QAC konsisten per lokus untuk semua akar di rentang ini; `morph-rows-10-31-35.json` dipakai apa adanya. Parser kuadriliteral tidak terpicu di rentang ini (0 lokus kuadriliteral), tetapi cabangnya terverifikasi ada di `parse-qac-10-31-35.py`.

### §4.3 Lokus DRAF (D-15562)

**Lokus DRAF: 5.**
- 31:5 *l-samāi* (s-m-w, N, lema *samāʾ*) — DRAF (lema *samāʾ* DRAF; lihat Q446 — preseden kata *l-samāi* terbelah 4 T vs 7 D; garis terbaru QS 7–8 DRAF).
- 31:24 *l-lahu* (ʾ-l-h, PN, lema Allāh) — DRAF (§10: Allah a-l-h vs ism ʿalam).
- 32:2 *l-lahu* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 34:11 *l-lahu* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 35:10 *l-lahu* (ʾ-l-h, PN, lema Allāh) — DRAF.
52 lokus berkonten lainnya TERVALIDASI.

### §4.4 Saksi ẓarf (D-15563)

**Saksi ẓarf BARU: 1 — 577 *baʿda* 32:6 (T, lema *baʿd*, akar b-ʿ-d TERVALIDASI).** Kelas T (time adverb, accusative) berakar TERVALIDASI → saksi per R-QS9-02(2) (*baʿda* T DITERIMA; preseden R-QS7-12: *baʿda* 6:68:19 saksi 210; QS 9: 452, 475, 478, 502). **578–586 tidak terpakai; bebas berikutnya 578.**

**Bukan saksi:** tidak ada lokus LOC/*fawq*/*taḥt*/*bayna*/*ʿinda* lain di rentang ini; tidak ada *yawm*/*dūn*/*abadan*/*ʿāmin*. *kayfa* 35:28 (INTG, akar QAC k-y-f) adalah kata tanya interogatif, bukan ẓarf — bukan saksi (lihat Q449). DIPUTUSKAN pengguna 2026-12-09 (R-QS10-07(c)): DITOLAK — *kayfa* 35:28 tetap bukan saksi.

### §4.5 Lema tanpa preseden di tabel morfologi QS 3–4 (D-15564)

**13 lema tanpa preseden di tabel morfologi QS 3–4:** afaka, aʿāda, aḥaqq, badaʾa, baṣar, dabbara, fasaqa, mayyit, samʿ, sharīk, ḥaqqa, ḥayy, ṣarafa. Sudah ada di QS 7–9 (9): afaka (7:117:11), aḥaqq (9:13:15, 9:108:12), badaʾa (7:29:15), baṣar (7:47:3), fasaqa (7:163:27, 7:165:18), mayyit (7:57:16), sharīk (7:190:6), ḥaqqa (7:30:4), ṣarafa (7:47:2, 7:146:1, 9:127:15). **Benar-benar baru vs QS 3–9 (4):** aʿāda (34:9), dabbara (31:21), samʿ (31:9), ḥayy (31:13). Lema *khalq* (34:7) tanpa preseden di QS 5–6, tetapi sudah ada di QS 7 (7:54:27, 7:69:21) dan QS 9 (9:69:12/14/20).

### §4.6 Keputusan kelas (D-15565)

- 31:1 *qul* V lema *qāla*; 31:2 *man* REL; 31:3 *yarzuqukum* V lema *razaqa*; 31:4 *mina* P; 31:5 *l-samāi* N lema *samāʾ* DRAF (lihat Q446); 31:6 *wal-arḍi* N lema *arḍ*; 31:7 *amman* CONJ (CONJ+INTG → CONJ, aturan tag-pertama; tanpa preseden kata — lihat Q447); 31:8 *yamliku* V lema *malaka*; 31:9 *l-samʿa* N lema *samʿ* (baru); 31:10 *wal-abṣāra* N lema *baṣar*; 31:11 *waman* CONJ (CONJ+REL → CONJ; preseden QS 9 *wamā* CONJ — lihat Q447); 31:12 *yukh'riju* V lema *akhraja*; 31:13 *l-ḥaya* N lema *ḥayy* (baru); 31:14 *mina* P; 31:15 *l-mayiti* N lema *mayyit*; 31:16 *wayukh'riju* V lema *akhraja* (CONJ+V → V); 31:17 *l-mayita* N lema *mayyit* (bentuk accusative; preseden lema *mayyit* 6:95:9/11); 31:18 *mina* P; 31:19 *l-ḥayi* N lema *ḥayy*; 31:20 *waman* CONJ; 31:21 *yudabbiru* V lema *dabbara* (baru; bentuk II — tanpa preseden lema *dabbara* di QS 3–9); 31:22 *l-amra* N lema *amr*; 31:23 *fasayaqūlūna* V lema *qāla* (REM+FUT+V → V); 31:24 *l-lahu* PN lema Allāh DRAF; 31:25 *faqul* V lema *qāla*; 31:26 *afalā* INTG (preseden 7× INTG fungsi); 31:27 *tattaqūna* V lema *ittaqā*.
- 32:1 *fadhālikumu* DEM (REM+DEM → DEM; preseden 9:35:12 *hādhā* DEM); 32:2 *l-lahu* PN lema Allāh DRAF; 32:3 *rabbukumu* N lema *rabb*; 32:4 *l-ḥaqu* N lema *ḥaqq*; 32:5 *famādhā* REM (preseden 7:110:6 REM fungsi); 32:6 *baʿda* T lema *baʿd* — **SAKSI 577**; 32:7 *l-ḥaqi* N lema *ḥaqq*; 32:8 *illā* RES; 32:9 *l-ḍalālu* N lema *ḍalāl*; 32:10 *fa-annā* REM (preseden 6:95:16 REM fungsi); 32:11 *tuṣ'rafūna* V lema *ṣarafa*.
- 33:1 *kadhālika* P (P+DEM → P; preseden 11× P fungsi); 33:2 *ḥaqqat* V lema *ḥaqqa*; 33:3 *kalimatu* N lema *kalimah*; 33:4 *rabbika* N lema *rabb*; 33:5 *ʿalā* P; 33:6 *alladhīna* REL; 33:7 *fasaqū* V lema *fasaqa*; 33:8 *annahum* ACC (preseden 14× ACC fungsi); 33:9 *lā* NEG; 33:10 *yu'minūna* V lema *āmana*.
- 34:1 *qul* V lema *qāla*; 34:2 *hal* INTG (preseden 11× INTG fungsi); 34:3 *min* P; 34:4 *shurakāikum* N lema *sharīk*; 34:5 *man* REL; 34:6 *yabda-u* V lema *badaʾa*; 34:7 *l-khalqa* N lema *khalq*; 34:8 *thumma* CONJ; 34:9 *yuʿīduhu* V lema *aʿāda* (baru; bentuk IV — analog *akhraja* bentuk IV dari kh-r-j); 34:10 *quli* V lema *qāla*; 34:11 *l-lahu* PN lema Allāh DRAF; 34:12 *yabda-u* V lema *badaʾa*; 34:13 *l-khalqa* N lema *khalq*; 34:14 *thumma* CONJ; 34:15 *yuʿīduhu* V lema *aʿāda*; 34:16 *fa-annā* REM; 34:17 *tu'fakūna* V lema *afaka*.
- 35:1 *qul* V lema *qāla*; 35:2 *hal* INTG; 35:3 *min* P; 35:4 *shurakāikum* N lema *sharīk*; 35:5 *man* REL; 35:6 *yahdī* V lema *hadā*; 35:7 *ilā* P; 35:8 *l-ḥaqi* N lema *ḥaqq*; 35:9 *quli* V lema *qāla*; 35:10 *l-lahu* PN lema Allāh DRAF; 35:11 *yahdī* V lema *hadā*; 35:12 *lil'ḥaqqi* N lema *ḥaqq* (P+N → N, D-7271); 35:13 *afaman* INTG (preseden 9:109:1 INTG fungsi); 35:14 *yahdī* V lema *hadā*; 35:15 *ilā* P; 35:16 *l-ḥaqi* N lema *ḥaqq*; 35:17 *aḥaqqu* ADJ lema *aḥaqq* (QAC: adjective; preseden 9:13:15 ADJ — lihat Q448); 35:18 *an* SUB; 35:19 *yuttabaʿa* V lema *ittabaʿa*; 35:20 *amman* CONJ; 35:21 *lā* NEG; 35:22 *yahiddī* V lema *ihtadā* (bentuk VIII; Jalalayn 10:35: "lafal *yahiddiy* asalnya *yahtadii*"); 35:23 *illā* RES; 35:24 *an* SUB; 35:25 *yuh'dā* V lema *hadā*; 35:26 *famā* REM (mayoritas REM 7× vs RSLT 4× vs CONJ 3×); 35:27 *lakum* P; 35:28 *kayfa* INTG fungsi (akar QAC k-y-f dipertahankan di baris JSON; preseden 10× INTG fungsi — lihat P1208 dan Q449); 35:29 *taḥkumūna* V lema *ḥakama*.

### §4.7 Tabel morfologi per lokus (kata | lema | kelas | status)

**10:31:** 1 qul | qāla | V | T; 2 man | — | REL | F; 3 yarzuqukum | razaqa | V | T; 4 mina | — | P | F; 5 l-samāi | samāʾ | N | D; 6 wal-arḍi | arḍ | N | T; 7 amman | — | CONJ | F; 8 yamliku | malaka | V | T; 9 l-samʿa | samʿ | N | T; 10 wal-abṣāra | baṣar | N | T; 11 waman | — | CONJ | F; 12 yukh'riju | akhraja | V | T; 13 l-ḥaya | ḥayy | N | T; 14 mina | — | P | F; 15 l-mayiti | mayyit | N | T; 16 wayukh'riju | akhraja | V | T; 17 l-mayita | mayyit | N | T; 18 mina | — | P | F; 19 l-ḥayi | ḥayy | N | T; 20 waman | — | CONJ | F; 21 yudabbiru | dabbara | V | T; 22 l-amra | amr | N | T; 23 fasayaqūlūna | qāla | V | T; 24 l-lahu | Allāh | PN | D; 25 faqul | qāla | V | T; 26 afalā | — | INTG | F; 27 tattaqūna | ittaqā | V | T
**10:32:** 1 fadhālikumu | — | DEM | F; 2 l-lahu | Allāh | PN | D; 3 rabbukumu | rabb | N | T; 4 l-ḥaqu | ḥaqq | N | T; 5 famādhā | — | REM | F; 6 baʿda | baʿd | T | T; 7 l-ḥaqi | ḥaqq | N | T; 8 illā | — | RES | F; 9 l-ḍalālu | ḍalāl | N | T; 10 fa-annā | — | REM | F; 11 tuṣ'rafūna | ṣarafa | V | T
**10:33:** 1 kadhālika | — | P | F; 2 ḥaqqat | ḥaqqa | V | T; 3 kalimatu | kalimah | N | T; 4 rabbika | rabb | N | T; 5 ʿalā | — | P | F; 6 alladhīna | — | REL | F; 7 fasaqū | fasaqa | V | T; 8 annahum | — | ACC | F; 9 lā | — | NEG | F; 10 yu'minūna | āmana | V | T
**10:34:** 1 qul | qāla | V | T; 2 hal | — | INTG | F; 3 min | — | P | F; 4 shurakāikum | sharīk | N | T; 5 man | — | REL | F; 6 yabda-u | badaʾa | V | T; 7 l-khalqa | khalq | N | T; 8 thumma | — | CONJ | F; 9 yuʿīduhu | aʿāda | V | T; 10 quli | qāla | V | T; 11 l-lahu | Allāh | PN | D; 12 yabda-u | badaʾa | V | T; 13 l-khalqa | khalq | N | T; 14 thumma | — | CONJ | F; 15 yuʿīduhu | aʿāda | V | T; 16 fa-annā | — | REM | F; 17 tu'fakūna | afaka | V | T
**10:35:** 1 qul | qāla | V | T; 2 hal | — | INTG | F; 3 min | — | P | F; 4 shurakāikum | sharīk | N | T; 5 man | — | REL | F; 6 yahdī | hadā | V | T; 7 ilā | — | P | F; 8 l-ḥaqi | ḥaqq | N | T; 9 quli | qāla | V | T; 10 l-lahu | Allāh | PN | D; 11 yahdī | hadā | V | T; 12 lil'ḥaqqi | ḥaqq | N | T; 13 afaman | — | INTG | F; 14 yahdī | hadā | V | T; 15 ilā | — | P | F; 16 l-ḥaqi | ḥaqq | N | T; 17 aḥaqqu | aḥaqq | ADJ | T; 18 an | — | SUB | F; 19 yuttabaʿa | ittabaʿa | V | T; 20 amman | — | CONJ | F; 21 lā | — | NEG | F; 22 yahiddī | ihtadā | V | T; 23 illā | — | RES | F; 24 an | — | SUB | F; 25 yuh'dā | hadā | V | T; 26 famā | — | REM | F; 27 lakum | — | P | F; 28 kayfa | — | INTG | F; 29 taḥkumūna | ḥakama | V | T

Kelas per ayat: 10:31 berkonten V 9, N 9, PN 1; fungsi P 3, CONJ 3, REL 1, INTG 1 — 10:32 berkonten V 1, N 4, PN 1, T 1; fungsi DEM 1, REM 2, RES 1 — 10:33 berkonten V 3, N 2; fungsi P 2, REL 1, ACC 1, NEG 1 — 10:34 berkonten V 7, N 3, PN 1; fungsi INTG 1, P 1, REL 1, CONJ 2, REM 1 — 10:35 berkonten V 9, N 4, PN 1, ADJ 1; fungsi INTG 2, P 4, REL 1, SUB 2, CONJ 1, NEG 1, RES 1, REM 1. (D-15566)

Sumber: `morph-table-10-31-35.json` (94 baris; berasal dari `morph-rows-10-31-35.json` tanpa tambalan). Kelas mengikuti tag pertama QAC; lema mengikuti lema QAC dengan keputusan §4.6. (D = DRAF, T = TERVALIDASI, F = fungsi.)

## §5 Perbandingan tafsir (Hamka / Quraish Shihab / Kemenag)

### §5.1 Hamka: TIDAK ADA (D-15567)

`hamka02.txt` len 2.399.280, BERAKHIR di penutup QS 4. Tag 31–35 semuanya wilayah QS 2–4 (posisi < 2.398.060):
- '(pangkal ayat 31)' 1× [1291590]; '(ujung ayat 31)' 1×; '(ayat 31).' 1×.
- '(pangkal ayat 32)' 1× [163783]; '(ujung ayat 32)' 1×; '(ayat 32).' 0×.
- '(pangkal ayat 33)' 1× [1321303]; '(ujung ayat 33)' 0×; '(ayat 33).' 1×.
- '(pangkal ayat 34)' 0×; '(ujung ayat 34)' 1×; '(ayat 34).' 1×.
- '(pangkal ayat 35)' 2× [174939, 1355628]; '(ujung ayat 35)' 2×; '(ayat 35).' 0×.
- 'Tawbah' 0× sesudah RAW 2398060 (akhir QS 4); 'Surat al-Anfal (Ayat' 0×.

§5.1 KOSONG — jangan diisi dari tafsir lain (P1000).

### §5.2 Quraish Shihab (Mishbah): TIDAK ADA (D-15568)

`mishbah2.txt` len 1.385.717, BERAKHIR di tengah AYAT 153 QS 4 (D-5330):
- 'AYAT 31' 2× [179125, 915717]; 'AYAT 32' 2× [187952, 918695]; 'AYAT 33' 3× [192422, 192442, 929229]; 'AYAT 34' 0×; 'AYAT 35' 1× [196220].

§5.2 KOSONG — jangan diisi dari tafsir lain (P1001). **F-334 tetap 95, TIDAK TERUKUR** untuk rentang ini.

### §5.3 Tafsir Kemenag — Tahlili (D-15569)

Total **11.409 kar / 1.539 kata** (5.277 / 1.569 / 1.106 / 927 / 2.530 kar; 704 / 213 / 155 / 122 / 345 kata); kar Arab 328 (131 / 0 / 133 / 0 / 64).

- **10:31 (5.277 kar; Arab 131):** Allah memerintahkan Nabi Muhammad saw agar bertanya kepada penduduk Mekah yang menentang kenabiannya: siapakah yang menurunkan rezeki dari langit dan siapa pula yang menumbuhkan tumbuh-tumbuhan di bumi yang beraneka macam untuk manusia ataupun binatang ternak? Pertanyaan ini dimaksudkan agar orang-orang musyrikin Mekah menyadari bahwa berhala-berhala itu sama sekali tidak sanggup menurunkan hujan — yang menurunkan hujan hanyalah Allah. Siapakah yang kuasa menciptakan telinga sebagai alat pendengaran dan mata sebagai alat penglihatan, sehingga dengan kedua indra itu manusia dapat mengenal alam semesta, mendengar tutur kata orang lain, menerima ilmu pengetahuan dan pengalaman, serta melihat keindahan alam dan isyarat-isyarat yang menuntun pikiran untuk mengetahui siapa pencipta alam semesta? Tanpa kedua indra ini manusia tidak dapat mengetahui dengan sempurna keadaan alam dunia. Dua indra ini disebutkan karena keduanya alat untuk menerima ilmu pengetahuan, sehingga manusia mempunyai derajat lebih tinggi dari hewan — sebab meskipun hewan mempunyai pendengaran dan penglihatan, hewan tidak diberi akal oleh Allah, sehingga binatang itu tidak dapat menerima ilmu pengetahuan kecuali sekedar instink kebinatangan. Siapakah yang berkuasa menghidupkan dan mematikan, menciptakan benda hidup dari benda mati dan benda mati dari benda hidup? Allah memberikan tamsil yang mudah dipahami — mengeluarkan benda hidup dari benda mati dan sebaliknya — untuk menyatakan kekuasaan-Nya, antara lain tumbuh-tumbuhan dari bumi yang mati setelah diberi kehidupan oleh Allah dengan menurunkan air hujan, firman Allah: **az-Zumar 39:21** (Arab + terjemahan, dikutip sebagian: "Apakah engkau tidak memperhatikan, bahwa Allah menurunkan air dari langit, lalu diaturnya menjadi sumber-sumber air di bumi, kemudian dengan air itu ditumbuhkan-Nya tanam-tanaman yang bermacam-macam warnanya."). Tanda kehidupan pada tumbuh-tumbuhan ialah terus tumbuh, berkembang, dan membesar; pada binatang ialah bergerak dan bernafas; tetapi tanda kehidupan pada biji-bijian, spora, ovum, dan sperma sukar dibayangkan dan dianalisa manusia. Apabila seseorang meneliti asal mula kejadian biji-bijian, spora, ovum, dan sperma serta segala macam asal kehidupan, ia akan sampai pada kesimpulan bahwa asal mula kehidupan makhluk di bumi berasal dari benda mati — pendapat ini berlawanan dengan pendapat para ahli biologi yang mengatakan segala jenis yang hidup tidak akan timbul kecuali dari yang hidup; pendapat itu kelihatannya benar bila ditinjau dari siklus peredaran kehidupan binatang dan tumbuh-tumbuhan, tetapi tidak tepat bila ditinjau dari asal mula kejadiannya. Siapakah yang mengendalikan segala macam urusan makhluk di muka bumi? Pengendaliannya sangat mengagumkan — segala macam kehidupan diatur dengan hukum-hukum yang serasi dan seimbang. Maka bagi orang yang mau merenungkan hukum-hukum-Nya, jawabannya ialah Allah, Tuhan seru sekalian alam, yang menciptakan segala-galanya dan mengurus serta mengendalikannya. Mengapa mereka tidak memelihara diri agar terlepas dari kesesatan? Sembahan-sembahan selain Allah itu sedikit pun tidak mempunyai kekuasaan untuk mendatangkan kemudaratan atau kemanfaatan kepada mereka.
- **10:32 (1.569 kar; Arab 0):** Ayat ini mengisyaratkan kepada orang-orang musyrikin Mekah bahwa Zat yang mempunyai sifat-sifat yang telah disebutkan terdahulu ialah Allah yang memelihara mereka, Dialah Tuhan yang hak, yang hidup dan menghidupkan, dan Dialah yang berhak disembah; tidak ada Tuhan yang mengurus segala urusan di dunia ini selain Allah. Allah menyalahkan perbuatan mereka dan meminta pertanggungjawaban mengapa mereka menyeleweng dari agama yang benar, yaitu agama tauhid, kepada sesuatu yang batil, seolah-olah mereka lari dari petunjuk Allah dan mencari jalan yang sesat, padahal mereka mengetahui bukti-bukti kebenaran adanya Allah, Tuhan yang sebenarnya. Apabila mereka telah mengetahui bukti-bukti adanya Allah Pencipta alam, seharusnya mereka tidak mau menyembah tuhan-tuhan yang lain — sebab apabila terjadi demikian, berarti pengakuan mereka berbeda dengan perbuatan, dan apa yang terbetik dalam hati mereka tidak sesuai dengan apa yang mereka kerjakan. Bagi siapa yang bersikap menghambakan dirinya kepada Allah berarti mereka telah menempuh jalan yang benar dan mendapat petunjuk-Nya; tetapi orang-orang yang menyembah tuhan-tuhan selain Allah adalah orang-orang musyrik yang bergelimang dalam kebatilan serta terjerumus dalam lembah kesesatan.
- **10:33 (1.106 kar; Arab 133):** Allah memberikan ancaman kepada orang-orang yang fasik, dengan ancaman yang tidak dapat diubah lagi, karena mereka tidak mau beriman kepada agama yang diserukan oleh Rasul, yaitu agama tauhid, dan meninggalkan pemujaan berhala. Mereka yang tidak mau percaya kepada agama tauhid bukan karena terpaksa, akan tetapi atas dasar kemauan dan ikhtiar mereka sendiri, karena mereka tidak mempunyai pandangan yang benar yang dapat melepaskan diri mereka dari belenggu kemusyrikan. Itulah sebabnya jiwa mereka tidak bisa diarahkan kepada pegangan yang dapat membedakan antara yang hak dengan yang batil. Mereka telah jauh tenggelam dalam kekafiran, sedang mereka sendiri terlalu fanatik kepada kepercayaan nenek moyang mereka. Firman Allah: **Yūnus 10:96–97** (Arab + terjemahan, dikutip penuh: "Sungguh, orang-orang yang telah dipastikan mendapat ketetapan Tuhanmu, tidaklah akan beriman, meskipun mereka mendapat tanda-tanda ( kebesaran Allah ) , hingga mereka menyaksikan azab yang pedih.").
- **10:34 (927 kar; Arab 0):** Allah memerintahkan Nabi Muhammad saw untuk menanyakan kepada mereka: adakah satu di antara tuhan-tuhan yang mereka sembah selain Allah — seperti berhala, roh nenek moyang, binatang-binatang, planet-planet, malaikat, dan jin — yang berkuasa menciptakan makhluk, kemudian menghidupkan kembali sesudah makhluk-makhluk itu mati? Sudah tentu mereka tidak akan dapat menjawab. Hal ini karena mereka mengingkari terjadinya hari kebangkitan, hari mereka dihidupkan kembali dari alam kubur. Sesudah itu Allah memberikan jawaban dengan perantaraan rasul-Nya, bahwa yang berkuasa untuk memulai kehidupan hanyalah Allah, dan Dia yang berkuasa untuk memulai kehidupan atau mengembalikannya seperti keadaannya semula. Namun mereka tetap tidak mau menerima agama yang benar, yaitu agama tauhid, dan lebih memilih menyembah berhala dan patung-patung yang mereka lakukan karena kecenderungan jiwa mereka sendiri, bukan karena terpaksa.
- **10:35 (2.530 kar; Arab 64):** Allah memerintahkan Rasulullah saw untuk mengemukakan pertanyaan kepada mereka: adakah di antara tuhan-tuhan yang mereka sekutukan dengan Allah itu dapat memberikan petunjuk kepada jalan yang benar seperti yang diterima oleh hamba-hamba-Nya yang beriman? Allah menegaskan bahwa Allah-lah yang memberikan petunjuk atau hidayah dalam arti taufik. Firman Allah: **Ṭāhā 20:50** (Arab + terjemahan, dikutip penuh: Dia ( Musa ) menjawab, " Tuhan kami ialah ( Tuhan ) yang telah memberikan bentuk kejadian kepada segala sesuatu, kemudian memberinya petunjuk. "). Setelah orang musyrikin tidak mampu memberikan jawaban — karena tidak ada seorang pun di antara mereka yang merasa dirinya mendapat petunjuk dari tuhan-tuhan yang mereka persekutukan dengan Allah, baik petunjuk yang harus diterima sebagai seorang makhluk ataupun agama yang mereka terima sebagai bimbingan hukum — Allah memerintahkan Rasulullah saw untuk menjawab bahwa Allah-lah yang memberikan petunjuk kepada kebenaran, baik petunjuk yang diberikan melalui utusan, petunjuk yang diberikan melalui kitab-kitab-Nya, petunjuk yang didapat oleh manusia karena diperintahkan oleh Allah untuk merenungi kejadian alam maupun petunjuk yang diberikan Allah melalui panca indera. Allah memerintahkan Nabi saw agar menanyakan: manakah yang lebih berhak untuk diikuti — apakah Zat yang memberikan petunjuk kepada kebenaran ataukah berhala-berhala yang tidak dapat memberikan petunjuk sedikit pun kepada mereka, bahkan tidak dapat mengetahui dirinya sendiri? Mengapa mereka menerima pilihan serupa itu? Kalaulah mereka mau menggunakan akal dan pikiran tentulah mereka akan memilih Zat yang memberikan petunjuk kepada mereka, yaitu Allah. Allah mencela perbuatan mereka dengan menanyakan apakah gerangan yang menimpa mereka, sehingga mereka menjadikan berhala-berhala itu sebagai perantara yang dapat menyampaikan ibadah mereka kepada Allah, padahal berhala-berhala itu bukanlah tuhan yang menciptakan, bukan yang memberi rezeki, serta bukan pula tuhan yang memberi petunjuk. Dari sisi ini tampaklah kesesatan orang-orang musyrikin itu dan kesalahan tindakan mereka.

**Rujukan Tahlili BENAR (D-15570):** 39:21 (10:31, dikutip sebagian — rasio 0,9697 vs awalan sama-panjang sesudah normalisasi rasm; satu-satunya selisih kata *yanābīʿa*: kutipan memakai alif penuh, Tanzil memakai dagger-alif — lihat P1210), 10:96–97 (10:33, dikutip penuh — substring True sesudah normalisasi rasm: dagger-alif dihapus, alif varian disatukan, tāʾ marbūṭah → tāʾ), 20:50 (10:35, dikutip penuh — substring True sesudah normalisasi yang sama). Semua kutipan Arab memakai rasm imla'i (alif penuh vs ٱ/أ/إ; yāʾ vs alif maqṣūrah; tāʾ marbūṭah vs tāʾ Uthmani pada *kalimatu* 10:96).

**Pemeriksaan geser blok Tahlili (P675): TIDAK ADA geser terdeteksi di rentang ini** — kelima blok Tahlili sesuai dengan ayatnya masing-masing menurut isi (10:31 rezeki/pencipta indra/hidup-mati/pengatur urusan; 10:32 itulah Allah Tuhan yang hak; 10:33 ketetapan atas orang fasik; 10:34 sekutu memulai penciptaan; 10:35 siapa memberi petunjuk ke kebenaran).

### §5.4 Tafsir Kemenag — Wajiz

Total **2.961 kar / 409 kata** (839 / 381 / 321 / 569 / 851 kar; 121 / 54 / 43 / 72 / 119 kata).

- **10:31 (839 kar):** Setelah dijelaskan bahwa tuhan sembahan orang kafir kelak di akhirat akan lenyap dan tidak mampu memberi perlindungan kepada penyembahnya, Nabi diperintahkan: katakanlah kepada orang-orang kafir, siapakah yang memberi rezeki kepadamu dari langit seperti hujan dan cahaya matahari, dan rezeki dari bumi seperti tumbuhan yang beraneka ragam? Atau siapakah yang kuasa menciptakan pendengaran dan penglihatan, dan siapakah yang mengeluarkan yang hidup dari yang mati, seperti ayam dari telur, dan mengeluarkan yang mati dari yang hidup, seperti telur dari ayam, dan siapakah yang mengatur segala urusan di alam raya ini sehingga berjalan dengan sangat teratur? Maka mereka akan menjawab, "Allah." Jika demikian jawaban mereka, maka katakanlah, "Mengapa kamu tidak bertakwa kepada-Nya?"
- **10:32 (381 kar):** Zat yang Maha Pemberi rezeki, Pencipta pendengaran dan penglihatan, yang kuasa menghidupkan dan mematikan, dan Maha Pengatur alam raya, maka itulah Allah, Dialah Tuhan kamu yang sebenarnya; maka tidak ada setelah kebenaran itu melainkan kesesatan, yakni siapa pun yang tidak berkenan mengikuti kebenaran, maka yang ada tinggal kesesatan. Maka mengapa kamu berpaling dari kebenaran?
- **10:33 (321 kar):** Meskipun orang-orang kafir mengakui bahwa Allah pencipta dan pengatur alam raya, namun mereka tetap saja ingkar, sehingga Allah menghukum mereka. Demikianlah telah tetap hukuman Tuhanmu terhadap orang-orang yang fasik, yakni keluar dari ketaatan dan tuntunan agama, karena sesungguhnya mereka terus menerus tidak beriman.
- **10:34 (569 kar):** Selanjutnya Allah memerintahkan kepada Nabi Muhammad: katakanlah kepada orang-orang kafir, adakah di antara sembahan yang kamu jadikan sekutu Allah itu yang dapat memulai penciptaan makhluk, kemudian mengulanginya, yakni menghidupkannya kembali? Jawabannya pasti tidak ada. Karena itu katakanlah, "Allah yang memulai penciptaan makhluk, kemudian mengulanginya, yakni menghidupkannya kembali pada waktu yang sudah ditetapkannya sesuai kehendak-Nya. Maka bagaimana kamu dipalingkan oleh kebohongan dan hawa nafsu, sehingga menyembah selain Allah?"
- **10:35 (851 kar):** Walaupun pada ayat sebelumnya sudah dipaparkan bukti kekuasaan Allah, namun orang kafir masih tetap menolak menyembah Allah Yang Maha Pemberi Petunjuk. Sehingga pada ayat ini kembali Nabi Muhammad diperintah: katakanlah kepada orang-orang kafir, apakah di antara sembahan yang kamu jadikan sekutu Allah itu ada yang mampu membimbing menuju kepada kebenaran? Pasti tidak ada, karena sembahan kamu adalah benda mati yang tidak mampu membimbing dirinya sendiri apalagi membimbing kamu. Karena itu katakanlah, "Allah-lah yang membimbing kepada kebenaran." Maka manakah yang lebih berhak diikuti, Tuhan yang membimbing kepada kebenaran itu, ataukah orang yang tidak mampu membimbing bahkan perlu dibimbing? Maka mengapa kamu berbuat demikian? Bagaimanakah kamu mengambil keputusan? Sungguh ini adalah keputusan yang batil dan zalim.

**Rujukan Wajiz:** tidak ada rujukan bernomor di rentang ini.

### §5.5 Tafsir Jalalayn

Total **2.787 kar / 407 kata** (637 / 572 / 378 / 386 / 814 kar; 99 / 88 / 59 / 46 / 115 kata).

- **10:31 (637 kar):** ( Katakanlah, ) kepada mereka ( "Siapakah yang memberi rezeki kepada kalian dari langit ) yaitu melalui hujan ( dan bumi ) yaitu melalui tumbuh-tumbuhan ( atau siapakah yang kuasa menciptakan pendengaran ) lafal *as-samʿu* di sini bermakna *al-asmaʿ*; artinya yang menciptakan pendengaran ( dan penglihatan dan siapakah yang mengeluarkan yang hidup dari yang mati dan mengeluarkan yang mati dari yang hidup dan siapakah yang mengatur segala urusan?" ) di antara makhluk semuanya. ( Maka mereka katakan, ) bahwa Dia ( "Allah." Maka katakanlah, ) kepada mereka ( "Mengapa kalian tidak bertakwa." ) kepada-Nya, oleh sebab itu berimanlah kalian.
- **10:32 (572 kar):** ( Maka yang demikian itu ) Zat yang menciptakan segala sesuatu itu ( adalah Allah, Rabb kalian yang sebenarnya ) yang tetap dan wajib kalian sembah ( maka tidak ada sesudah kebenaran itu melainkan kesesatan ) — istifham atau kata tanya di sini bermakna menetapkan; artinya tidak ada sesudah kebenaran itu melainkan hanya kesesatan belaka. Barang siapa yang menyimpang dari kebenaran, yaitu menyembah selain kepada Allah, berarti ia terjerumus ke dalam kesesatan ( Maka bagaimanakah ) mengapa ( kalian dipalingkan? ) dari keimanan padahal bukti-bukti kebenaran telah cukup ada.
- **10:33 (378 kar):** ( Demikianlah ) sebagaimana mereka berpaling daripada iman ( telah tetap hukuman Rabbmu terhadap orang-orang yang fasik ) yakni orang-orang kafir, seperti yang diungkapkan oleh firman Allah yang lain, yaitu: "Benar-benar Aku akan mengisi neraka Jahanam..." ( Q.S. Al-A`raf 18, Hud 119, As-Sajdah 32, Shad 85 ) , atau hukuman Allah itu disebabkan ( karena mereka tidak beriman. )
- **10:34 (386 kar):** ( Katakanlah, "Apakah di antara sekutu-sekutu kalian ada yang dapat memulai penciptaan makhluk, kemudian mengulanginya atau menghidupkannya kembali?" Katakanlah, "Allahlah yang memulai penciptaan makhluk kemudian mengulanginya atau menghidupkannya kembali; maka bagaimanakah kalian dipalingkan?" ) dari menyembah Allah swt. padahal bukti-bukti yang menunjukkan Allah disembah sudah ada.
- **10:35 (814 kar):** ( Katakanlah, "Apakah di antara sekutu-sekutu kalian ada yang dapat menunjuki kepada kebenaran?" ) dengan menegakkan hujah-hujah dan memberikan petunjuk ( Katakanlah, "Allahlah yang menunjuki kepada kebenaran." Maka apakah Zat yang menunjuki kepada kebenaran itu ) yang dimaksud adalah Allah ( lebih berhak diikuti ataukah orang yang tidak dapat memberi petunjuk ) lafal *yahiddiy* asalnya *yahtadii*; artinya mendapat petunjuk ( kecuali bila diberi petunjuk? ) lebih berhak untuk diikuti? Kata tanya di sini mengandung makna mengukuhkan dan sekaligus sebagai celaan, makna yang dimaksud ialah bahwa yang pertamalah yang lebih berhak untuk diikuti ( Mengapa kalian berbuat demikian? Bagaimanakah kalian mengambil keputusan ) dengan keputusan yang rusak ini, yaitu mengikuti orang-orang yang tidak berhak untuk diikuti.

**Rujukan Jalalayn:** 10:33 mengutip (secara parafrasa, tanpa teks Arab) "Benar-benar Aku akan mengisi neraka Jahanam..." dengan rujukan "( Q.S. Al-A`raf 18, Hud 119, As-Sajdah 32, Shad 85 )" — keempat ayat itu memuat frasa *la-amla'anna jahannama* (terverifikasi dari Tanzil: 7:18, 11:119, 32:13, 38:85). Catatan: "As-Sajdah 32" ditulis tanpa nomor ayat — yang dimaksud adalah 32:13 (lihat P1211).

### §5.6 Tafsir Mokhtasar

Total **2.580 kar / 357 kata** (880 / 270 / 256 / 516 / 658 kar; 125 / 40 / 32 / 67 / 93 kata).

- **10:31 (880 kar):** Katakanlah -wahai Rasul- kepada orang-orang musyrik itu, "Siapakah yang memberi kalian rezeki dari langit dengan cara menurunkan air hujan kepada kalian? Siapakah yang memberi kalian rezeki dari dalam bumi dengan cara menumbuhkan tumbuh-tumbuhan di permukaannya dan menyediakan aneka tambang di dalam perutnya? Siapakah yang mengeluarkan makhluk hidup dari makhluk mati, seperti manusia dari sperma dan burung dari telur? Siapakah yang mengeluarkan makhluk mati dari makhluk hidup, seperti sperma dari hewan dan telur dari burung? Dan siapakah yang mengatur urusan langit dan bumi beserta makhluk-makhluk yang ada di dalamnya?" Mereka pasti akan menjawab, "Yang melakukan itu semua ialah Allah." Maka katakanlah kepada mereka, "Tidakkah kalian menyadari hal itu dan merasa takut kepada Allah dengan cara menjalankan perintah-perintah-Nya dan menjauhi larangan-larangan-Nya?"
- **10:32 (270 kar):** Begitulah wahai manusia! Zat yang melakukan itu semua ialah Allah Yang Maha Benar, Pencipta kalian semua dan Pengatur semua urusan kalian. Apakah yang ada di luar kebenaran selain kesesatan dan kesia-siaan?! Di mana akal pikiran kalian terhadap kebenaran yang terang ini?
- **10:33 (256 kar):** Sebagaimana sifat rububiyah yang sejati dipastikan untuk Allah, begitu juga kalimah Tuhanmu -wahai Rasul- yang terkait dengan takdir-Nya pun dipastikan untuk orang-orang yang menyimpang dari kebenaran secara terang-terangan, bahwasanya mereka tidak beriman.
- **10:34 (516 kar):** Katakanlah -wahai Rasul- kepada orang-orang musyrik itu, "Apakah di antara tuhan-tuhan yang kalian sembah selain Allah itu ada yang dapat menciptakan makhluk tanpa ada contoh sebelumnya, kemudian dapat membangkitkannya kembali sesudah kematiannya?" Katakanlah kepada mereka, "Allah dapat menciptakan makhluk tanpa ada contoh sebelumnya. Kemudian Allah akan membangkitkannya kembali sesudah kematiannya. Jadi bagaimana mungkin kalian -wahai orang-orang musyrik- bisa dipalingkan dari kebenaran menuju kebatilan?!"
- **10:35 (658 kar):** Katakanlah -wahai Rasul- kepada mereka, "Apakah di antara tuhan-tuhan yang kalian sembah selain Allah itu ada yang dapat membimbing manusia kepada kebenaran?" Katakanlah kepada mereka, "Hanya Allah sajalah yang dapat membimbing manusia kepada kebenaran. Apakah Tuhan yang dapat membimbing manusia kepada kebenaran itu lebih pantas diikuti, ataukah tuhan-tuhan sesembahan kalian yang tidak dapat membawa dirinya sendiri ke jalan yang benar, kecuali apabila dibimbing oleh pihak lain?! Bagaimana mungkin kalian memutuskan sesuatu secara batil ketika kalian menganggap bahwa mereka itu adalah sekutu-sekutu Allah?! Maha Tinggi Allah dari ucapan kalian itu."

### §5.7 Quraish Shihab dan Muntakhab (D-15571)

**Kolom Shihab/Muntakhab bernada tafsir/parafrasa — kelanjutan P1002** (P1207). Shihab total **3.138 kar / 405 kata** (908 / 396 / 398 / 470 / 966 kar; 129 / 58 / 57 / 68 / 93 kata); Muntakhab total **3.145 kar / 405 kata** (909 / 397 / 400 / 472 / 967 kar; 129 / 58 / 57 / 68 / 93 kata) — Muntakhab **+1 kar/ayat** vs Shihab (menutup kalimat dengan `?`), **kecuali 10:33 dan 10:34 (+2 kar)** (menutup dengan `."` dan `?"`) (lihat P1212).

**Shihab (ringkasan dengan kata sendiri; teks sumber sudah dibaca penuh):**
- **10:31** — "Berserulah, wahai Muhammad, kepada tauhid yang murni": Nabi diperintah menyerukan tauhid yang murni dan bertanya kepada orang musyrik — siapakah yang memberi rezeki dari langit dengan menurunkan hujan, dan dari bumi dengan menumbuhkan tumbuh-tumbuhan dan buah-buahan? Siapakah yang memberi pendengaran dan penglihatan? Siapakah yang melahirkan kehidupan dari kematian, seperti tumbuh-tumbuhan yang hidup di atas tanah yang mati, dan mengeluarkan kematian dari kehidupan, seperti manusia yang kehidupannya ditiadakan? Siapakah yang mengurus dan mengatur segala urusan alam semesta dengan kekuasaan dan kebijaksanaan-Nya? Mereka pasti akan mengakui — dan tidak mungkin mengingkari — bahwa Allahlah satu-satunya yang melakukan semua itu. Maka katakanlah kepada mereka, wahai Rasul, ketika mereka mengakuinya: bukankah suatu kewajiban yang pasti bagi kalian untuk tunduk kepada kebenaran dan takut kepada Allah, Sang Pemilik kerajaan.
- **10:32** — "Itulah Allah yang kalian akui": Dialah satu-satunya Tuhan kalian yang terbukti ketuhanan-Nya dan wajib disembah, bukan selain-Nya. Tidak ada apa-apa setelah kebenaran dari ketauhidan kepada Allah dan penyembahan kepada-Nya, selain keterjerumusan dalam kesesatan, yaitu berupa penyekutuan Allah dan penyembahan kepada selain Dia. Maka, mengapa kalian berpaling dari kebenaran kepada kebatilan.
- **10:33** — "Sebagaimana terbukti ketuhanan Allah dan kewajiban untuk menyembah-Nya, terbukti pula ketentuan-Nya atas orang-orang yang keluar dari perintah-Nya dengan membangkang": ketentuannya, bahwa mereka tidak akan tunduk kepada kebenaran. Hal ini disebabkan Allah tidak akan memberi petunjuk kebenaran kecuali kepada orang-orang yang berjalan pada jalan-Nya, bukan orang-orang yang membangkang kepada-Nya.
- **10:34** — "Katakanlah, wahai Rasulullah, kepada orang-orang musyrik itu": apakah di antara sembahan-sembahan yang kalian jadikan sekutu-sekutu Allah itu ada yang dapat memulai penciptaan makhluk, kemudian mengembalikannya setelah mati? Mereka pasti tidak akan mampu menjawabnya! Maka, pada saat itu, katakan kepada mereka: Allahlah satu-satunya yang memulai penciptaan dari ketiadaan, kemudian menghidupkannya kembali setelah mati. Lalu, mengapa kalian menolak beriman kepada-Nya.
- **10:35** — "Katakanlah, wahai Rasul, kepada orang-orang musyrik itu": apakah di antara sembahan-sembahan kalian yang telah kalian jadikan sekutu-sekutu bagi Allah itu ada yang dapat membedakan antara kebenaran dan kesesatan, sehingga sekutu selain Allah itu dapat mengarahkan kalian ke jalan yang benar? Mereka, pasti, tidak akan mampu! Dan bukankah Yang Mahakuasa untuk memberi petunjuk kepada kebenaran lebih utama untuk diikuti dan disembah ketimbang yang **tidah** [sic] mampu memberi petunjuk kepada dirinya — dan tentunya tidak dapat memberi petunjuk kepada selain dirinya — kecuali apabila selain dirinya memberi petunjuk kepadanya? Sekutu-sekutu itu, misalnya, seperti para pemimpin orang-orang kafir, pendeta dan rahib yang telah kalian jadikan sebagai tuhan-tuhan selain Allah. Apakah yang membuat kalian berpaling, sehingga kalian menyekutukan mereka dengan Allah? Apakah keadaan yang mengherankan ini yang membawa kalian untuk mengambil keputusan-keputusan kalian yang aneh itu. (Shihab 10:35 memuat typo **"tidah"** (sic) — lihat P1212; Muntakhab memakai teks yang sama persis kecuali penutup `?`.)

**Rasio Shihab vs R33-bersih (karakter, difflib):** 2,3104 / 2,64 / 3,431 / 1,7939 / 2,7059 (parafrasa tone, P1002 continuation — P1207).

**D-1472 (D-15571):** Terjemahan-saja **5/5**; teks-utuh **5/5**; **semua ayat tanpa-catatan-kaki** (awal-teks method); `( 1)` **0×**, `( 2)` **0×** di Shihab dan Muntakhab; panjang terj/utuh identik (tidak ada catatan kaki yang terpotong): 908/909, 396/397, 398/400, 470/472, 966/967. Jumlah baris Shihab/Muntakhab 5/5. Metode terjemahan-saja (D-7540) + teks-utuh (putusan R-QS7-05/08-04); D-1472 rentang-lokal **5/5 + 5/5**.

### §5.8 Asbab nuzul: 0 kandidat (D-15572)

Pencarian kata 'sebab' / 'diturunkan' / 'turun berkenaan' atas rentang surahquran 10:31–35: **0 kandidat asbab**. Hit 'sebab' seluruhnya kausal (bukan asbab):
- 10:31: Tahlili ×2 ('Tidak ada Tuhan yang mengurus segala urusan di dunia ini selain Allah' — 'karena' / 'mengapa mereka menyeleweng... sebab mereka mengetahui...' — frasa kausal), Jalalayn ×1 (kausal).
- 10:32: Tahlili ×1 (kausal).
- 10:33: Tahlili ×1, Jalalayn ×1, Shihab/Muntakhab ×1 (kausal).
Tidak ada 'diturunkan', 'turun berkenaan', atau penyebutan peristiwa nuzul.

### §5.9 Qiraat dan E8 (D-15573–D-15574)

**Qiraat (D-15573):** **TIDAK ADA** catatan varian di surahquran untuk rentang ini — 'qiraat' 0×, 'kiraah' 0×, 'dibaca' 0×, 'bacaan' 0×, 'membaca' 0×, 'nasakh' 0×, 'menasakh' 0×. Qiraat non-Hafs seluruhnya DRAF, tanpa tabel varian dari ingatan.

**E8 (D-15574):** Tetap **TERBUKA**. 'Malaikat' 1× — Tahlili 10:34 (di dalam daftar makhluk yang disembah musyrikin: berhala, roh nenek moyang, binatang, planet, malaikat, jin — bukan pembahasan tentang malaikat). 'Jibril' 0× di seluruh tafsir rentang ini.

## §6 Paralelisme antar-ayat (D-15575–D-15577)

**D-1503 (D-15575):** strip-rub 98/773; keep-rub 97/772 — **TIDAK BERUBAH** oleh rentang ini. Kelima ayat group size 1: (10,31) 1, (10,32) 1, (10,33) 1, (10,34) 1, (10,35) 1. **TIDAK ADA paralel ayat-utuh baru** — setiap ayat adalah maximal unik 4+ sepanjang ayat penuh (10:31 1–27, 10:32 1–11, 10:33 1–10, 10:34 1–17, 10:35 1–29).

**Frasa unik (D-15576):** 2-kata 33 (10:31: 10; 10:32: 7; 10:33: 2; 10:34: 3; 10:35: 11); 3-kata 57 (10:31: 15; 10:32: 9; 10:33: 5; 10:34: 7; 10:35: 21); **total unik 90.** Rincian per ayat tersimpan di `paralel-10-31-35.out`.

**Tautan bermakna ≥2 ayat (2–3 kata, kata-murni) (D-15577):**
- 10:31 ↔ 34:24 — *qul man yarzuqukum* (2 ayat); *man yarzuqukum mina* (2 ayat: 10:31, 34:24); *yarzuqukum mina l-samāi* (3 ayat: 10:31, 27:64, 35:3); *mina l-samāi wal-arḍi* (5 ayat: 7:96, 10:31, 27:64, 34:9, 35:3).
- 10:31 ↔ 6:95 / 30:19 — *yukh'riju l-ḥaya mina l-mayiti* (3 ayat: 6:95, 10:31, 30:19); *l-ḥaya mina l-mayiti* (4 ayat: 3:27, 6:95, 10:31, 30:19); *mina l-mayiti wayukh'riju l-mayita* (2 ayat: 10:31, 30:19); *l-mayiti wayukh'riju* (2 ayat: 10:31, 30:19).
- 10:31 ↔ 16:78 / 23:78 / 32:9 / 67:23 — *l-samʿa wal-abṣāra* (5 ayat).
- 10:31 ↔ 10:3 / 13:2 / 32:5 — *yudabbiru l-amra* (4 ayat).
- 10:31 ↔ 7:65 / 23:23 / 23:32 / 23:87 — *afalā tattaqūna* (5 ayat).
- 10:31 ↔ 2:97 / 6:63 / 6:91 / 7:32 / 13:16 / 19:75 / 21:42 / 23:86 / 23:88 / 33:17 / 34:24 — *qul man* (12 ayat).
- 10:32 ↔ 39:6 — *fa-annā tuṣ'rafūna* (2 ayat).
- 10:32 ↔ 6:102 / 10:3 / 35:13 / 37:126 / 39:6 / 40:62 / 40:64 / 65:1 — *l-lahu rabbukumu* (9 ayat).
- 10:33 ↔ 40:6 — *ḥaqqat kalimatu rabbika* (2 ayat; rantai 3-kata: *ḥaqqat kalimatu rabbika ʿalā*, *rabbika ʿalā alladhīna*); *kalimatu rabbika* (5 ayat: 6:115, 7:137, 10:33, 10:96, 40:6).
- 10:33 ↔ 32:20 — *alladhīna fasaqū* (2 ayat).
- 10:34 ↔ 10:35 / 30:40 — *qul hal min shurakāikum man* (2 ayat: 10:34, 10:35 — rantai dalam rentang); *hal min shurakāikum* (3 ayat: 10:34, 10:35, 30:40); *min shurakāikum man* (3 ayat: 10:34, 10:35, 30:40).
- 10:34 ↔ 10:4 / 27:64 / 30:11 / 30:27 — *yabda-u l-khalqa thumma yuʿīduhu* (5–6 ayat); *l-lahu yabda-u l-khalqa* (2 ayat: 10:34, 30:11).
- 10:34 ↔ 6:95 / 35:3 / 40:62 — *fa-annā tu'fakūna* (4 ayat).
- 10:35 ↔ 46:30 — *yahdī ilā l-ḥaqi* (2 ayat; juga 72:2 untuk *yahdī ilā*).
- 10:35 ↔ 37:154 / 68:36 — *lakum kayfa taḥkumūna* (3 ayat — rantai tiga ayat); *kayfa taḥkumūna* (3 ayat: 10:35, 37:154, 68:36).
- 10:35 ↔ 4:88 / 33:49 — *famā lakum* (3 ayat).
- 10:35 ↔ 9:13 / 9:62 / 9:108 / 33:37 — *aḥaqqu an* (5 ayat).

## §7 Daftar Q baru (Q446–Q449)

- **Q446:** *l-samāi* 31:5 — DRAF (dipakai) vs TERVALIDASI. Kata *l-samāi* (split) preseden QS 3–9: 4× T (QS 4, 5, 6) vs 7× D (QS 6, 7, 8); per lema *samāʾ*: 11× T vs 7× D; garis terbaru QS 7–8 seluruhnya DRAF; Q363 QS 9 menegaskan lema *samāʾ* DRAF. Diambil DRAF mengikuti garis terbaru, ditandai untuk konfirmasi pengguna.
- **Q447:** *waman/amman* 31:7, 31:11, 31:20, 35:20 — kelas CONJ (dipakai, aturan tag-pertama QAC) vs REM. Preseden kata: *waman* 37× REM vs 25× CONJ di QS 3–9; *amman* tanpa preseden kata langsung. Preseden *wamā* QS 9 → CONJ (Q419). Diambil CONJ; pengguna boleh membalik ke REM dengan konsekuensi kelas fungsi berubah di 4 lokus.
- **Q448:** *aḥaqqu* 35:17 — ADJ (dipakai; QAC head "adjective"; preseden 9:13:15) vs N (3×: 5:107:18, 6:81:18, 9:108:12). Diambil ADJ.
- **Q449:** *kayfa* 35:28 — INTG fungsi (dipakai; preseden 10× INTG fungsi vs 3× N TERVALIDASI + 1× INTG TERVALIDASI) vs berkonten N/INTG TERVALIDASI. Diambil INTG fungsi; akar QAC k-y-f dipertahankan di baris JSON (lihat P1208). **DIPUTUSKAN pengguna 2026-12-09 (R-QS10-07(c)): DITOLAK sebagai saksi** (kelas INTG fungsi dibiarkan per R-QS10-08).

## §8 Pembelajaran (P1207–P1214)

- **P1207 (lanjutan P1002):** Kolom Shihab/Muntakhab QS 10 bernada tafsir/parafrasa — rasio Shihab/R33 1,7939–3,4310 (10:33 tertinggi 3,4310; 10:34 terendah 1,7939).
- **P1208:** *kayfa* INTG fungsi dengan akar QAC k-y-f — preseden 10× INTG fungsi vs 3× N TERVALIDASI + 1× INTG TERVALIDASI; satu-satunya lokus `mismatch fungsi-vs-akar` di rentang ini (35:28). Jangan dipaksakan menjadi N; akar tetap dicatat di baris JSON.
- **P1209:** *samāʾ* — inkonsistensi lema 4T/7D (kata *l-samāi*); garis terbaru QS 7–8 DRAF; Q446 minta konfirmasi pengguna.
- **P1210:** Tahlili 10:31 merujuk 39:21 — kutipan memakai alif penuh *yanābīʿ* vs Tanzil dagger-alif; rasio 0,9697 vs awalan sama-panjang sesudah normalisasi rasm; penanda rasm imla'i Tahlili (tāʾ marbūṭah → tāʾ, yāʾ vs alif maqṣūrah) harus selalu dinormalisasi sebelum membandingkan kutipan.
- **P1211:** Jalalayn 10:33 menulis "As-Sajdah 32" tanpa nomor ayat — yang dimaksud adalah 32:13 (frasa *la-amla'anna jahannama* terverifikasi di 7:18, 11:119, 32:13, 38:85).
- **P1212:** Shihab/Muntakhab 10:35 memuat typo "tidah" (sic); Shihab tidak menutup kalimatnya sendiri (10:31, 10:32, 10:35 tanpa tanda akhir; Muntakhab menutup dengan `?`/`."` — +1/+2 kar per ayat).
- **P1213:** AQC == Tanzil 5/5 strict — tanpa residu 06ED/06E2; D-5839/D-6039 HIDUP di 1 lokus (10:31 kata 5 *l-samāi*, kedua sumber sepakat U+0621) — normalisasi satu-arah U+0621→U+0654 atas AQC saja akan merusak lokus ini.
- **P1214:** TIDAK ADA paralel ayat-utuh baru di rentang ini (kelima ayat group size 1); paralel bermakna terkuat 10:33 ↔ 40:6 (*ḥaqqat kalimatu rabbika*) dan 10:35 ↔ 37:154/68:36 (*lakum kayfa taḥkumūna*).

## §9 Berkas kerja

| Berkas | Isi |
|---|---|
| `fetch-10-31-35-web.py` / `.out` | Fetch QC v4, AQC, surahquran, qurano, Bimas, Bayna |
| `qc-10-31-35/qc-10-{31..35}.json` | QC v4 mentah per ayat |
| `aqc-10-{31..35}.json`, `aqc-id-10-{31..35}.json` | AQC uthmani + id per ayat |
| `surahquran-10-{31..35}.html` | Surahquran mentah per ayat |
| `qurano-10-{31..35}.html` | Qurano mentah per ayat |
| `bayna-10-31-35.html`, `bimas-10-31-35-*.json/.html` | Bukti Bayna 404 + Bimas 403 |
| `fetch-10-31-35-qac.py` / `.log` | Fetch QAC wordmorphology.jsp (94/94) |
| `qac-10-31-35/` | 94 HTML QAC mentah |
| `parse-qac-10-31-35.py` / `.out` | Parse QAC → `morph-rows-10-31-35.json` |
| `analisis-tafsir-10-31-35.py` / `.out` | Ukur tafsir, D-1472 awal, asbab, qiraat, E8, rujukan Tahlili |
| `surahquran-10-31-35-parsed.json` | Tafsir terurai per ayat |
| `d1472-ulang-10-31-35.py` / `.out` / `.json` | D-1472 ulang: terjemahan-saja 5/5, teks-utuh 5/5 |
| `analisis-10-31-35.py` / `.out` | Morfologi, akar baru, saksi, codepoint, QC/AQC, mushaf |
| `morph-table-10-31-35.json` | Tabel morfologi 94 baris |
| `translit-10-31-35.py` / `.out` | Transliterasi SKB 1987 (27 selisih skrip-vs-QAC) |
| `paralel-10-31-35.py` / `.out` | Paralel D-1503 (98/773, 97/772), unik 33/57, tautan |
| `prompt-crosscheck-gemini-10-31-35.md` | Prompt cross-check Gemini (10 klaim; TIDAK dikirim) |
| `prompt-crosscheck-openclaw-10-31-35.md` | Prompt cross-check OpenClaw (10 klaim; TIDAK dikirim) |
| `dossier-al-yunus-10-31-35.md` | Dossier ini |

**Nomor maks terpakai:** D-15577, Q449, P1214, saksi 577. Nomor tidak terpakai: D-15542, D-15578–D-15601, Q (semua terpakai), P (semua terpakai), saksi 578–586.
