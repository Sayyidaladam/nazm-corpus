# Dossier QS 11 Hud 11:31–35 (Rentang 7)

| Butir | Isi |
|---|---|
| Surah / ayat | 11:31–35 (Hud), 5 ayat, Juz 12 |
| NTOK (QAC = Tanzil) | **84** (31 + 13 + 10 + 18 + 12); split Tanzil 33 + 13 + 10 + 19 + 13 = 88, dikurangi 4 waqf |
| Karakter Arab | **713** (265 + 115 + 77 + 143 + 113) |
| Akar baru | **1** — **z-r-y** (31:17 *tazdarī*, lema *izdarā*, V, TERVALIDASI); total akar lab **898** (888 T, 10 D) bila diterima — REKONSILIASI KOORDINATOR |
| Lokus DRAF | **5** — ʾ-l-h ×5 (31:6, 31:21, 31:23, 33:5, 34:11 — semuanya *l-lahi*/*l-lahu*) |
| Saksi ẓarf baru | **1** — **761** *ʿindī* 31:4 (LOC, lema *ʿinda*, akar ʿ-n-d TERVALIDASI); 762–770 tidak terpakai |
| Waqf | **4** (ۖ ×3: 11:31 ×2, 11:35; ۚ ×1: 11:34); tanpa ۞ = 4, dengan ۞ = 4 — **TIDAK ADA ۞** di rentang ini |
| Batas mushaf | Halaman 225 (kelima ayat); rukuk 185; hizb 23; rubʿ 90; Juz 12 (QC + AQC sepakat 5/5) |
| D-1472 | Terjemahan-saja **5/5**; teks utuh **5/5**; semua tanpa-catatan-kaki; kumulatif **REKONSILIASI KOORDINATOR** |
| Bimas | Gagal ke-**237** (web-api verses + quran 403, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — identik QS 7/8/9/10); lubang **1.169 ayat**; attempt 200, 4.999 byte, md5 `1caa43f0912bba57f94bc772dec7c13a` |
| Bayna | 404, 5.419 byte, md5 `0bad1d8f22cb811b9935e5ee95e17fd9` |
| Qurano | Slug `11-hud` terverifikasi; rasio 0,9900 / **0,9581** / 0,8889 / 0,9580 / 0,9091 — **semua TERUKUR, TIDAK ADA bleed** |
| Tahlili | TIDAK ADA geser/duplikat terdeteksi; rujukan BENAR (7:188, 11:25–26) |
| Asbab | **0 kandidat** — hanya hit 'sebab' kausal (Tahlili 33 ×1, 34 ×1; Wajiz 34 ×1); 'Sabab' kapital 0×, 'asbab' 0×, 'diturunkan' 0× |
| Qiraat | **TIDAK ADA** catatan varian ('qiraat' 0×, 'dibaca' 0×, 'nasakh' 0×) |
| E8 | Tetap **TERBUKA** — 'malaikat' 7× semuanya di 11:31 (Tahlili ×2, Jalalayn ×1, Mokhtasar ×1, Wajiz ×1, Shihab ×1, Muntakhab ×1 — penolakan Nuh "aku bukan malaikat", bukan pembahasan malaikat), 'Jibril' 0× |
| D-1503 | Tidak berubah (98/773, 97/772); **TIDAK ADA paralel ayat-utuh baru** (kelima ayat group size 1) |
| Hamka / Mishbah | **TIDAK ADA** (hamka02.txt berakhir di penutup QS 4; mishbah2.txt berakhir di tengah AYAT 153 QS 4); F-334 tetap 95, tidak terukur |

## §2 Metode dan sumber (D-16841–D-16843)

**Teks Arab HANYA dari Tanzil** `tanzil/quran-uthmani-txt2.txt` (SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — COCOK, dicek 2026-12-09). Tidak ada Arab yang diketik tangan; semua teks Arab di dossier ini disalin programatis dari Tanzil dan diverifikasi SHA-256 per ayat byte-per-byte. QS 11 basmalah hanya di 11:1 — tidak ada di rentang ini, tidak ada pengurang basmalah; QS 11 tidak punya muqatta'at.

**Fetch (D-16841):** QC (api.quran.com v4, words=true, terjemahan 20+33) 200 untuk kelima ayat; AQC (api.alquran.cloud quran-uthmani + id.indonesian) 200; surahquran 200; qurano 200 (slug `11-hud` terverifikasi dari isi halaman — `11-hud` 41× per halaman); Bayna 404 (5.419 byte, md5 `0bad1d8f22cb811b9935e5ee95e17fd9`); Bimas web-api 403 (34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — identik dengan QS 7/8/9/10), attempt 200 (4.999 byte, md5 `1caa43f0912bba57f94bc772dec7c13a`). QAC Leeds: **84/84, bad=[]** (31/31, 13/13, 10/10, 18/18, 12/12; hitung split 33/13/10/19/13).

**D-1472 normalizer DIPERLUAS (putusan koordinator D-7482, 2026-12-02):** kupas apostrof/tanda kutip AWAL (`'`, `‘`, `\"`, `“`) di samping koma penutup (D-7237) — berlaku ke depan; normalizer juga menyatukan `'` lurus → `’` kurva dan mengupas `“”\"` di mana saja. D-1472 diukur atas teks Shihab/Muntakhab surahquran APA ADANYA dan atas bagian terjemahan saja (putusan D-7540) — di rentang ini kelima ayat memakai metode tanpa-catatan-kaki (awal-teks; `( 1)` 0×); lihat `d1472-ulang-11-31-35.py`.

**Kriteria saksi (R-QS8-06 + R-QS8-08, diputuskan pengguna 2026-12-09; R-QS9-02; R-QS10-07):** lokus ẓarf berakar TERVALIDASI (kelas LOC/T + N-temporal) → saksi; T murni fungsi tanpa akar → bukan; DRAF-bentuk → bukan; N-kelas ẓarf-makan berfungsi genitif DINOMORI per lema (R-QS8-08); *baʿda* kelas T DITERIMA sebagai saksi (R-QS9-02(2), preseden R-QS7-12); *abadan* DITOLAK; *yawm* N, *dūn* N, *ʿāmin* DITOLAK (R-QS9-02). Lokus meragukan dicatat sebagai kandidat Q untuk pengguna, tidak diputuskan sendiri.

## §3 Teks, transliterasi, dan terjemahan

### §3.1 Teks Arab (Tanzil, SHA-256 per ayat) (D-16844)

| Ayat | NTOK | Split | Kar | Waqf | SHA-256 |
|---|---|---|---|---|---|
| 11:31 | 31 | 33 | 265 | ۖ ×2 | `a0e19c93ecd31fdd569fb257c5ebdd2719f6e82f27556aaf58383ec6089e383c` |
| 11:32 | 13 | 13 | 115 | 0 | `004afa85641e9d74d6ecf5dab4696b3645da9cfb4ca323c19415de110b231350` |
| 11:33 | 10 | 10 | 77 | 0 | `7b0d1e98fd9ad6b1c2e8c263fb66e479aea29110b95d75042735e795fbaf8a83` |
| 11:34 | 18 | 19 | 143 | ۚ ×1 | `0c093fdb5cb8f7f503844a96515f22c20b202b3bec485c46e0437f61ec1f6857` |
| 11:35 | 12 | 13 | 113 | ۖ ×1 | `6b6f535387bd3212d165114088ed4ac10abd3b98d4e04f1a817c445e72e6e842` |

**Total: 84 token, 713 karakter, waqf 4.** Selisih split-vs-NTOK = jumlah waqf per ayat (11:31: 2; 11:32: 0; 11:33: 0; 11:34: 1; 11:35: 1) — tidak ada selisih lain; QAC 84/84 cocok dengan Tanzil.

<!-- ARAB-11-31-35-START -->
- **11:31:** وَلَآ أَقُولُ لَكُمْ عِندِى خَزَآئِنُ ٱللَّهِ وَلَآ أَعْلَمُ ٱلْغَيْبَ وَلَآ أَقُولُ إِنِّى مَلَكٌ وَلَآ أَقُولُ لِلَّذِينَ تَزْدَرِىٓ أَعْيُنُكُمْ لَن يُؤْتِيَهُمُ ٱللَّهُ خَيْرًا ۖ ٱللَّهُ أَعْلَمُ بِمَا فِىٓ أَنفُسِهِمْ ۖ إِنِّىٓ إِذًا لَّمِنَ ٱلظَّٰلِمِينَ
- **11:32:** قَالُوا۟ يَٰنُوحُ قَدْ جَٰدَلْتَنَا فَأَكْثَرْتَ جِدَٰلَنَا فَأْتِنَا بِمَا تَعِدُنَآ إِن كُنتَ مِنَ ٱلصَّٰدِقِينَ
- **11:33:** قَالَ إِنَّمَا يَأْتِيكُم بِهِ ٱللَّهُ إِن شَآءَ وَمَآ أَنتُم بِمُعْجِزِينَ
- **11:34:** وَلَا يَنفَعُكُمْ نُصْحِىٓ إِنْ أَرَدتُّ أَنْ أَنصَحَ لَكُمْ إِن كَانَ ٱللَّهُ يُرِيدُ أَن يُغْوِيَكُمْ ۚ هُوَ رَبُّكُمْ وَإِلَيْهِ تُرْجَعُونَ
- **11:35:** أَمْ يَقُولُونَ ٱفْتَرَىٰهُ ۖ قُلْ إِنِ ٱفْتَرَيْتُهُۥ فَعَلَىَّ إِجْرَامِى وَأَنَا۠ بَرِىٓءٌ مِّمَّا تُجْرِمُونَ
<!-- ARAB-11-31-35-END -->

### §3.2 Transliterasi SKB 1987 (D-16845)

Transliterasi skrip (`translit-11-31-35.py`, adaptasi `translit-10-31-35.py`) — hitungan kata cocok NTOK 84 (31/13/10/18/12). **Selisih skrip-vs-QAC: 21** (11:31: 6; 11:32: 1; 11:33: 4; 11:34: 4; 11:35: 6) — semua hifen/apostrof/hamzah/dagger-alif semata, kecuali 11:35 kata 7 dan kata 10 (lihat bawah):
- 11:31: (5) skrip `khazāʾinu` vs QAC `khazāinu`; (6) `llāhi` vs `l-lahi`; (20) `yuʾtiyahumu` vs `yu'tiyahumu`; (21) `llāhu` vs `l-lahu`; (23) `llāhu` vs `l-lahu`; (31) `lẓālimīna` vs `l-ẓālimīna`.
- 11:32: (13) `lṣādiqīna` vs `l-ṣādiqīna`.
- 11:33: (3) `yaʾtīkum` vs `yatīkum`; (5) `llāhu` vs `l-lahu`; (7) `shāʾa` vs `shāa`; (10) `bimuʿjizīna` vs `bimuʿ'jizīna`.
- 11:34: (3) `nuṣḥī` vs `nuṣ'ḥī`; (11) `llāhu` vs `l-lahu`; (14) `yughwiyakum` vs `yugh'wiyakum`; (18) `turjaʿūna` vs `tur'jaʿūna`.
- 11:35: (3) `iftarāhu` vs `if'tarāhu`; (6) `iftaraytuhu` vs `if'taraytuhu`; (7) `faʿalā` vs `faʿalayya`; (8) `ijrāmī` vs `ij'rāmī`; (10) `barīʾun` vs `barīon`; (12) `tujrimūna` vs `tuj'rimūna`.

Catatan: skrip menulis 11:35 kata 7 *faʿalayya* sebagai `faʿalā` — gugus -yya (syaddah + yāʾ) luruh dalam transliterasi skrip; dan kata 10 *barīʾun* sebagai `barīʾun` sementara QAC menulis `barīon` (QAC memakai `o` untuk ḍammah + hamzah akhir). Bukan selisih makna, melainkan keterbatasan skrip dan konvensi QAC.

### §3.3 Waqf dan codepoint (D-16846)

**Waqf (D-16846):** 4 — ۖ ×3 (11:31 ×2, 11:35), ۚ ×1 (11:34). Tanpa ۞ = 4, dengan ۞ = 4 — **TIDAK ADA ۞** di rentang ini.

**Codepoint total rentang 11:31–35:** syaddah 17, dagger-alif 6, waslah 10, maddah 13, sukun 35, U+06DF 1, U+06E5 1, U+06E0 1, U+0621 2, fathatan 2, dammatan 2. **Tatweel: 0. Kasratan: 0. U+06E2/U+06E6/U+06E7/U+06ED/U+0654: 0.**
- 11:31: syaddah 8, dagger-alif 1, waslah 5, maddah 8, sukun 11, fathatan 2, dammatan 1.
- 11:32: syaddah 1, dagger-alif 4, waslah 1, maddah 1, sukun 5, U+06DF 1.
- 11:33: syaddah 2, waslah 1, maddah 2, sukun 2, U+0621 1.
- 11:34: syaddah 3, waslah 1, maddah 1, sukun 10.
- 11:35: syaddah 3, dagger-alif 1, waslah 2, maddah 1, sukun 7, dammatan 1, U+06E5 1, U+06E0 1, U+0621 1.

### §3.4 Sumber daring — status per ayat (D-16847)

| Ayat | QC v4 | AQC uthmani | AQC id | surahquran | qurano |
|---|---|---|---|---|---|
| 11:31 | 200 (10.929 byte) | 200 (1.008 byte) | 200 (979 byte) | 200 (76.242 byte) | 200 (27.039 byte) |
| 11:32 | 200 (4.992 byte) | 200 (724 byte) | 200 (706 byte) | 200 (69.890 byte) | 200 (17.735 byte) |
| 11:33 | 200 (3.857 byte) | 200 (651 byte) | 200 (610 byte) | 200 (67.803 byte) | 200 (14.865 byte) |
| 11:34 | 200 (6.433 byte) | 200 (774 byte) | 200 (655 byte) | 200 (69.019 byte) | 200 (17.931 byte) |
| 11:35 | 200 (4.688 byte) | 200 (722 byte) | 200 (680 byte) | 200 (69.652 byte) | 200 (17.099 byte) |

QC `verse_key` terverifikasi 11:31–11:35; AQC surah 11 Hud. Bimas: web-api verses + quran **403, 34 byte** (md5 `733f2b119fcb5a31e3b9656575ebee4a`); attempt/quran-attempt/site **200, 4.999 byte** (md5 `1caa43f0912bba57f94bc772dec7c13a`). Bayna: **404, 5.419 byte** (md5 `0bad1d8f22cb811b9935e5ee95e17fd9`).

### §3.5 Terjemahan Kemenag 2019 (DRAF — Bimas tidak dapat dibaca) (D-16848–D-16852)

Karena Bimas gagal ke-237, teks di bawah ini adalah Quran.com resource 33 (R33) — redaksi ketiga, BUKAN Kemenag 2019 primer. **Status: DRAF** (P1207).

**R33 (tr33):** mentah 475 / 224 / 134 / 183 / 189 = **1.205 kar**; bersih sama (tanpa `<sup>`) (D-16848).
- 11:31: "Dan aku tidak mengatakan kepadamu, bahwa aku mempunyai gudang-gudang rezeki dan kekayaan dari Allah, dan aku tidak mengetahui yang gaib, dan tidak (pula) mengatakan bahwa sesungguhnya aku adalah malaikat, dan aku tidak (juga) mengatakan kepada orang yang dipandang hina oleh penglihatanmu, "Bahwa Allah tidak akan memberikan kebaikan kepada mereka. Allah lebih mengetahui apa yang ada pada diri mereka. Sungguh, jika demikian aku benar-benar termasuk orang-orang yang zalim.""
- 11:32: "Mereka berkata, "Wahai Nuh! Sungguh, engkau telah berbantah dengan kami, dan engkau telah memperpanjang bantahanmu terhadap kami, maka datangkanlah kepada kami azab yang engkau ancamkan, jika kamu termasuk orang yang benar.""
- 11:33: "Dia (Nuh) menjawab, "Hanya Allah yang akan mendatangkan azab kepadamu jika Dia menghendaki, dan kamu tidak akan dapat melepaskan diri."
- 11:34: "Dan nasihatku tidak akan bermanfaat bagimu sekalipun aku ingin memberi nasihat kepadamu, kalau Allah hendak menyesatkan kamu. Dia adalah Tuhanmu, dan kepada-Nyalah kamu dikembalikan.""
- 11:35: "Bahkan mereka (orang kafir) berkata, "Dia cuma mengada-ada saja." Katakanlah (Muhammad), "Jika aku mengada-ada, akulah yang akan memikul dosanya, dan aku bebas dari dosa yang kamu perbuat.""

**Pra-2019 (AQC id.indonesian):** 506 / 237 / 142 / 187 / 209 = **1.281 kar** (D-16849).
- 11:31: "Dan aku tidak mengatakan kepada kamu (bahwa): "Aku mempunyai gudang-gudang rezeki dan kekayaan dari Allah, dan aku tiada mengetahui yang ghaib", dan tidak (pula) aku mengatakan: "Bahwa sesungguhnya aku adalah malaikat", dan tidak juga aku mengatakan kepada orang-orang yang dipandang hina oleh penglihatanmu: "Sekali-kali Allah tidak akan mendatangkan kebaikan kepada mereka". Allah lebih mengetahui apa yang ada pada diri mereka; sesungguhnya aku, kalau begitu benar-benar termasuk orang-orang yang zalim."
- 11:32: "Mereka berkata "Hai Nuh, sesungguhnya kamu telah berbantah dengan kami, dan kamu telah memperpanjang bantahanmu terhadap kami, maka datangkanlah kepada kami azab yang kamu ancamkan kepada kami, jika kamu termasuk orang-orang yang benar"."
- 11:33: "Nuh menjawab: "Hanyalah Allah yang akan mendatangkan azab itu kepadamu jika Dia menghendaki, dan kamu sekali-kali tidak dapat melepaskan diri."
- 11:34: "Dan tidaklah bermanfaat kepadamu nasehatku jika aku hendak memberi nasehat kepada kamu, sekiranya Allah hendak menyesatkan kamu, Dia adalah Tuhanmu, dan kepada-Nya-lah kamu dikembalikan"."
- 11:35: "Malahan kaum Nuh itu berkata: "Dia cuma membuat-buat nasihatnya saja". Katakanlah: "Jika aku membuat-buat nasihat itu, maka hanya akulah yang memikul dosaku, dan aku berlepas diri dari dosa yang kamu perbuat"."

**Rasio difflib R33-bersih vs pra-2019 (karakter, autojunk=False):** 0,8950 / 0,8980 / 0,8841 / 0,8216 / 0,6935 (D-16850). Metode sama seperti dossier 9:21–25 dan 9:26–30 (karakter, autojunk=False).
**Tanda akhir ayat:** 11:31 `."` vs `.` (beda); 11:32 `."` vs `".` (beda); 11:33 `.` vs `.` (sama); 11:34 `."` vs `".` (beda); 11:35 `."` vs `".` (beda) (D-16851).

Perbedaan pokok R33 vs pra-2019 per ayat:
- 11:31: R33 "Dan aku tidak mengatakan kepadamu, bahwa aku mempunyai..." vs pra "Dan aku tidak mengatakan kepada kamu (bahwa): ..."; pra "tiada mengetahui yang ghaib" (ejaan lama *ghaib*) vs R33 "tidak mengetahui yang gaib"; pra "Sekali-kali Allah tidak akan mendatangkan kebaikan kepada mereka" vs R33 "Bahwa Allah tidak akan memberikan kebaikan kepada mereka"; pra "...pada diri mereka; sesungguhnya aku, kalau begitu benar-benar termasuk orang-orang yang zalim." vs R33 "Sungguh, jika demikian aku benar-benar termasuk orang-orang yang zalim.""
- 11:32: R33 "Wahai Nuh! Sungguh, engkau telah berbantah dengan kami..." vs pra "Hai Nuh, sesungguhnya kamu telah berbantah dengan kami..."; R33 "azab yang engkau ancamkan" vs pra "azab yang kamu ancamkan kepada kami"; R33 "jika kamu termasuk orang yang benar" vs pra "jika kamu termasuk orang-orang yang benar".
- 11:33: R33 "Dia (Nuh) menjawab, ..." vs pra "Nuh menjawab: ..."; R33 "Hanya Allah yang akan mendatangkan azab kepadamu jika Dia menghendaki" vs pra "Hanyalah Allah yang akan mendatangkan azab itu kepadamu jika Dia menghendaki"; R33 "kamu tidak akan dapat melepaskan diri" vs pra "kamu sekali-kali tidak dapat melepaskan diri".
- 11:34: R33 "Dan nasihatku tidak akan bermanfaat bagimu sekalipun aku ingin memberi nasihat kepadamu, kalau Allah hendak menyesatkan kamu" vs pra "Dan tidaklah bermanfaat kepadamu nasehatku [sic, ejaan lama] jika aku hendak memberi nasehat kepada kamu, sekiranya Allah hendak menyesatkan kamu"; R33 "kepada-Nyalah kamu dikembalikan" vs pra "kepada-Nya-lah kamu dikembalikan".
- 11:35: R33 "Bahkan mereka (orang kafir) berkata, "Dia cuma mengada-ada saja."" vs pra "Malahan kaum Nuh itu berkata: "Dia cuma membuat-buat nasihatnya saja"" — pra menambahkan "nasihatnya" (tidak ada padanannya di R33 maupun di Saheeh); R33 "Jika aku mengada-ada, akulah yang akan memikul dosanya, dan aku bebas dari dosa yang kamu perbuat" vs pra "Jika aku membuat-buat nasihat itu, maka hanya akulah yang memikul dosaku, dan aku berlepas diri dari dosa yang kamu perbuat".

**Saheeh International (QC tr20):** mentah 365 / 161 / 92 / 165 / 186 = **969 kar**; bersih sama (`<sup>` 0) (D-16852). Teks lengkap tersimpan di `qc-11-31-35/qc-11-{v}.json`. Catatan: Saheeh 11:33 berakhir tanpa tanda kutip penutup (`...cause [Him] failure.`), sementara keempat ayat lain ditutup `"` atau `]"`.

### §3.6 QC v4 dan AQC (D-16853–D-16856)

**QC v4 (D-16853):** kata murni COCOK 5/5; strict 3/5 (11:33, 11:34, 11:35); **5/5 sesudah strip tatweel**. Tatweel QC total 4 vs Tanzil 0 — 11:31 kata 31 (*l-ẓālimīna*), 11:32 kata 2 (*yānūḥu*), kata 4 (*jādaltanā*), kata 13 (*l-ṣādiqīna*).

**AQC (D-16854):** **AQC == Tanzil 3/5 strict** (11:32, 11:33, 11:34) — U+06ED **3 vs 0** (11:31 ×2: *malakun*, *idhan*; 11:35 ×1: *barīon*); U+06E2 **0 vs 0**; U+06E6 0 vs 0; tatweel 0 vs 0; U+0621 2 vs 2; U+0654 0 vs 0; U+06DF 1 vs 1; **U+06E0 1 vs 1**. Strip-06ED **5/5**; strip-06ED+06E2 **5/5**; normBOTH **5/5**. **Residu pasca-strip: TIDAK ADA.**

**D-5839/D-6039 HIDUP di 2 lokus (D-16855):** normalisasi satu-arah U+0621→U+0654 atas AQC saja akan MERUSAK kedua lokus ini, karena kedua sumber sepakat memakai U+0621: 11:33 kata 7 *shāa* (AQCnorm 'شَآَٔ' vs TNZ 'شَآءَ') dan 11:35 kata 10 *barīon* (AQCnorm 'بَرِىٌٓٔ' vs TNZ 'بَرِىٓءٌ'; nomor morph 10 — AQC split-kata 11 karena token waqf ۖ sebelumnya).

**Batas mushaf (D-16856):** QC + AQC sepakat 5/5 — halaman **225** (kelima ayat); rukuk **185** (kelima ayat); hizb **23** (kelima ayat); rubʿ **90** (kelima ayat); juz **12**. Juz 12 berjalan s.d. 11:35 = **515** (431 token 11:6–30 dari morph-rows paralel + 84; 431 cocok dengan hitungan Tanzil) — REKONSILIASI KOORDINATOR; Juz 11 FINAL = 2.586 + 71 (11:1–5; 10 + 9 + 25 + 8 + 19, basmalah 11:1 sudah dikurangi) = **2.657**.

## §4 Morfologi (QAC Leeds)

### §4.1 Ringkasan morfologi (D-16857–D-16858)

**84/84 kata dimorfologi; mismatch kata-vs-tokenline []; mismatch fungsi-vs-akar [31:4 *ʿindī* — lihat P1384].**
- 11:31: berkonten 18 (T15 D3), fungsi 13, khusus 0.
- 11:32: berkonten 8 (T8 D0), fungsi 4, khusus 1.
- 11:33: berkonten 5 (T4 D1), fungsi 5, khusus 0.
- 11:34: berkonten 10 (T9 D1), fungsi 8, khusus 0.
- 11:35: berkonten 7 (T7 D0), fungsi 5, khusus 0.
**Total: 48 berkonten (43 T + 5 D) + 35 fungsi + 1 khusus = 84.**

**28 akar berbeda menurut QAC (29 di morph-table sesudah tambalan ʿ-n-d untuk 31:4 — lihat §4.2); 34 lema; 5 akar berlema ganda:** ʿ-l-m (ʿalima, aʿlam), ʾ-t-y (atā, ātā), j-d-l (jādala, jidāl), n-ṣ-ḥ (naṣaḥa, nuṣḥ), j-r-m (ajrama, ijrām).

Kelas berkonten: V 27, N 13, PN 5, ADJ 2, LOC 1. Kelas fungsi: P 11, CONJ 8, COND 5, ACC 3, PRON 2, SUB 2, NEG 1, ANS 1, EMPH 1, CERT 1. Kelas khusus: PN 1 (nama diri — *yānūḥu* 32:2).

### §4.2 Akar baru: 1 — z-r-y (D-16859)

**Akar BARU: 1 — z-r-y** (31:17 *tazdarī*, lema *izdarā*, V, TERVALIDASI). Verifikasi 3 lapis + sapuan tambahan:
- 0-hit pola eksak `| z-r-y |` atas 1.419 berkas .md di hidden_files (string count, bukan regex — bebas jebakan ṣ/ṭ QS 7; dossier-al-hud-11-*.md belum ada saat cek); 27 akar lain semuanya ≥1 hit (terendah: kh-z-n 1 hit, n-ṣ-ḥ 1 hit, j-r-m 2 hit, gh-w-y 4 hit, ʿ-j-z 4 hit).
- **z-r-y TIDAK ADA di `morph-table-*.json` QS 3–10** — dan sapuan tambahan: z-r-y tidak ada di SELURUH morph-table/morph-rows hidden_files kecuali `morph-table-11-31-35.json` dan `morph-rows-11-31-35.json` milik rentang ini sendiri; tidak ada di `morph-table-11-121-123.json` (rentang paralel); tidak ada di `morph-rows-11-1-30` maupun `morph-rows-11-101-123`.
- z-r-y TIDAK ADA di `morph-rows-3-*.json` (kunci `root`).
- Total akar lab **897 + 1 = 898 (888 T, 10 D)** bila diterima koordinator — REKONSILIASI KOORDINATOR.

**BUKAN akar baru (kontrol terdekat):**
- **kh-z-n** (31:5 *khazāinu*): 1 hit .md (`dossier-al-anam-6-46-50.md`); sudah ada 6:50:6.
- **n-ṣ-ḥ** (34:3 *nuṣ'ḥī*, 34:7 *anṣaḥa*): 1 hit .md (`dossier-al-araf-7-66-70.md`).
- **j-r-m** (35:8 *ij'rāmī*, 35:12 *tuj'rimūna*): 2 hit .md.
- **gh-w-y** (34:14 *yugh'wiyakum*): 4 hit .md.
- **ʿ-j-z** (33:10 *bimuʿ'jizīna*): 4 hit .md.

**Tambalan morph-table: 1 lokus** — 31:4 *ʿindī*: QAC tanpa akar (''), morph-table ditambal akar **ʿ-n-d** (preseden 6:50:5; lihat Q534). `morph-rows-11-31-35.json` dipakai apa adanya (tanpa tambalan). Parser kuadriliteral tidak terpicu di rentang ini (0 lokus kuadriliteral), tetapi cabangnya terverifikasi ada di `parse-qac-11-31-35.py`.

### §4.3 Lokus DRAF (D-16860)

**Lokus DRAF: 5 — semuanya ʾ-l-h.**
- 31:6 *l-lahi* (ʾ-l-h, PN, lema Allāh) — DRAF (§10: Allah a-l-h vs ism ʿalam).
- 31:21 *l-lahu* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 31:23 *l-lahu* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 33:5 *l-lahu* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 34:11 *l-lahu* (ʾ-l-h, PN, lema Allāh) — DRAF.
43 lokus berkonten lainnya TERVALIDASI.

### §4.4 Saksi ẓarf (D-16861)

**Saksi ẓarf BARU: 1 — 761 *ʿindī* 31:4 (LOC, lema *ʿinda*, akar ʿ-n-d TERVALIDASI).** Kelas LOC berakar TERVALIDASI → saksi per R-QS8-06; preseden: *ʿindī* 6:50:5 LOC TERVALIDASI (lema *ʿinda*, akar ʿ-n-d); *ʿindi* 8:10:13 dinomori saksi 515 per R-QS8-08 (kelas N di QS 8, akar ʿ-n-d); *ʿindakum* 10:68:16 saksi 647 (LOC, ʿ-n-d). **762–770 tidak terpakai; bebas berikutnya 762.**

**Bukan saksi:** tidak ada lokus LOC/*fawq*/*taḥt*/*bayna*/*ʿinda* lain di rentang ini; tidak ada *yawm*/*dūn*/*baʿda*/*qabla*/*abadan*/*ʿāmin*. *idhan* 31:29 (ANS, tanpa akar) adalah partikel jawab, bukan ẓarf — bukan saksi. *lamina* 31:30 (EMPH, tanpa akar) bukan saksi.

### §4.5 Lema tanpa preseden di tabel morfologi QS 3–4 (D-16862)

**14 lema tanpa preseden di tabel morfologi QS 3–4:** aghwā, ajrama, akthara, ijrām, izdarā, jidāl, khazīnah, muʿʾjiz, nafaʿa, naṣaḥa, nuṣḥ, rajaʿa, ʿayn, ṣādiq. Sudah ada di QS 5–6 (6): ajrama, khazīnah (6:50:6), nafaʿa, rajaʿa, ʿayn, ṣādiq. Sudah ada di QS 7–10 (2): aghwā (7:16:3), naṣaḥa (7:62:4, 7:79:9, 7:93:9, 9:91:16). **Benar-benar baru vs QS 3–10 (6):** akthara (32:5), ijrām (35:8), izdarā (31:17), jidāl (32:6), muʿʾjiz (33:10), nuṣḥ (34:3).

### §4.6 Keputusan kelas (D-16863)

- 31:1 *walā* CONJ; 31:2 *aqūlu* V lema *qāla*; 31:3 *lakum* P; 31:4 *ʿindī* LOC lema *ʿinda* — **SAKSI 761** (lihat Q534); 31:5 *khazāinu* N lema *khazīnah* (preseden 6:50:6); 31:6 *l-lahi* PN lema Allāh DRAF; 31:7 *walā* CONJ; 31:8 *aʿlamu* V lema *ʿalima*; 31:9 *l-ghayba* N lema *ghayb* (preseden 6:50:10, 7:188:15); 31:10 *walā* CONJ; 31:11 *aqūlu* V lema *qāla*; 31:12 *innī* ACC; 31:13 *malakun* N lema *malak* (preseden 6:50:15, 6:8:5); 31:14 *walā* CONJ; 31:15 *aqūlu* V lema *qāla*; 31:16 *lilladhīna* P (P+REL → P); 31:17 *tazdarī* V lema *izdarā* (akar BARU z-r-y; bentuk VIII); 31:18 *aʿyunukum* N lema *ʿayn*; 31:19 *lan* NEG; 31:20 *yu'tiyahumu* V lema *ātā* (bentuk IV); 31:21 *l-lahu* PN lema Allāh DRAF; 31:22 *khayran* ADJ lema *khayr* (lihat Q533); 31:23 *l-lahu* PN lema Allāh DRAF; 31:24 *aʿlamu* ADJ lema *aʿlam* (lihat Q535); 31:25 *bimā* P; 31:26 *fī* P; 31:27 *anfusihim* N lema *nafs*; 31:28 *innī* ACC; 31:29 *idhan* ANS (preseden 6× ANS fungsi); 31:30 *lamina* EMPH (preseden 10:83:21, 5:106:50, 5:107:25, 7:114:4, 7:21:4); 31:31 *l-ẓālimīna* N lema *ẓālim*.
- 32:1 *qālū* V lema *qāla*; 32:2 *yānūḥu* PN nama diri (VOC+PN → PN nama diri; preseden *yāmūsā*, *yāʿīsā*, *yāshuʿaybu*); 32:3 *qad* CERT (preseden 45× CERT fungsi); 32:4 *jādaltanā* V lema *jādala* (bentuk III); 32:5 *fa-aktharta* V lema *akthara* (CONJ+V → V; lema *akthara* tanpa preseden kata); 32:6 *jidālanā* N lema *jidāl* (lema *jidāl* tanpa preseden); 32:7 *fatinā* V lema *atā* (REM+V → V; preseden kata 7:70:11 lema *atā*); 32:8 *bimā* P; 32:9 *taʿidunā* V lema *waʿada* (preseden 7:70:13, 7:77:11); 32:10 *in* COND; 32:11 *kunta* V lema *kāna*; 32:12 *mina* P; 32:13 *l-ṣādiqīna* N lema *ṣādiq*.
- 33:1 *qāla* V lema *qāla*; 33:2 *innamā* ACC (preseden 10:20:9, 10:23:12, 10:24:1); 33:3 *yatīkum* V lema *ātā* (preseden kata 6:46:15 lema *ātā*); 33:4 *bihi* P; 33:5 *l-lahu* PN lema Allāh DRAF; 33:6 *in* COND; 33:7 *shāa* V lema *shāʾa* (lema *shāʾa* mayoritas 10× vs *shā'a* 3×, *shāa* 1×); 33:8 *wamā* CONJ (81× CONJ vs 38× REM); 33:9 *antum* PRON (19×); 33:10 *bimuʿ'jizīna* N lema *muʿʾjiz* (P+N → N, D-7271; preseden 10:53:11 lema *muʿʾjiz*).
- 34:1 *walā* CONJ; 34:2 *yanfaʿukum* V lema *nafaʿa*; 34:3 *nuṣ'ḥī* N lema *nuṣḥ* (lema *nuṣḥ* tanpa preseden); 34:4 *in* COND; 34:5 *aradttu* V lema *arāda* (bentuk IV); 34:6 *an* SUB; 34:7 *anṣaḥa* V lema *naṣaḥa* (preseden 7:62:4, 7:79:9, 7:93:9, 9:91:16); 34:8 *lakum* P; 34:9 *in* COND; 34:10 *kāna* V lema *kāna*; 34:11 *l-lahu* PN lema Allāh DRAF; 34:12 *yurīdu* V lema *arāda*; 34:13 *an* SUB; 34:14 *yugh'wiyakum* V lema *aghwā* (bentuk IV; preseden lema *aghwā* 7:16:3); 34:15 *huwa* PRON (44×); 34:16 *rabbukum* N lema *rabb*; 34:17 *wa-ilayhi* P (preseden 10:56:4 P vs 5:18:29 CONJ; diambil P); 34:18 *tur'jaʿūna* V lema *rajaʿa*.
- 35:1 *am* CONJ (12×); 35:2 *yaqūlūna* V lema *qāla*; 35:3 *if'tarāhu* V lema *iftarā* (bentuk VIII; preseden 10:38:3); 35:4 *qul* V lema *qāla*; 35:5 *ini* COND (3× COND vs 1× NEG); 35:6 *if'taraytuhu* V lema *iftarā*; 35:7 *faʿalayya* P (lihat Q536); 35:8 *ij'rāmī* N lema *ijrām* (lema *ijrām* tanpa preseden; bentuk IV verbal noun); 35:9 *wa-anā* CONJ (3× CONJ vs 2× REM); 35:10 *barīon* N lema *barīʾ* (lema *barīʾ* 3× vs *barī'* 2×; N 4× vs ADJ 1×); 35:11 *mimmā* P; 35:12 *tuj'rimūna* V lema *ajrama* (bentuk IV; *jarama* bentuk I 2×).

### §4.7 Tabel morfologi per lokus (kata | lema | kelas | status)

**11:31:** 1 walā | — | CONJ | F; 2 aqūlu | qāla | V | T; 3 lakum | — | P | F; 4 ʿindī | ʿinda | LOC | T; 5 khazāinu | khazīnah | N | T; 6 l-lahi | Allāh | PN | D; 7 walā | — | CONJ | F; 8 aʿlamu | ʿalima | V | T; 9 l-ghayba | ghayb | N | T; 10 walā | — | CONJ | F; 11 aqūlu | qāla | V | T; 12 innī | — | ACC | F; 13 malakun | malak | N | T; 14 walā | — | CONJ | F; 15 aqūlu | qāla | V | T; 16 lilladhīna | — | P | F; 17 tazdarī | izdarā | V | T; 18 aʿyunukum | ʿayn | N | T; 19 lan | — | NEG | F; 20 yu'tiyahumu | ātā | V | T; 21 l-lahu | Allāh | PN | D; 22 khayran | khayr | ADJ | T; 23 l-lahu | Allāh | PN | D; 24 aʿlamu | aʿlam | ADJ | T; 25 bimā | — | P | F; 26 fī | — | P | F; 27 anfusihim | nafs | N | T; 28 innī | — | ACC | F; 29 idhan | — | ANS | F; 30 lamina | — | EMPH | F; 31 l-ẓālimīna | ẓālim | N | T
**11:32:** 1 qālū | qāla | V | T; 2 yānūḥu | — | PN | nama diri; 3 qad | — | CERT | F; 4 jādaltanā | jādala | V | T; 5 fa-aktharta | akthara | V | T; 6 jidālanā | jidāl | N | T; 7 fatinā | atā | V | T; 8 bimā | — | P | F; 9 taʿidunā | waʿada | V | T; 10 in | — | COND | F; 11 kunta | kāna | V | T; 12 mina | — | P | F; 13 l-ṣādiqīna | ṣādiq | N | T
**11:33:** 1 qāla | qāla | V | T; 2 innamā | — | ACC | F; 3 yatīkum | ātā | V | T; 4 bihi | — | P | F; 5 l-lahu | Allāh | PN | D; 6 in | — | COND | F; 7 shāa | shāʾa | V | T; 8 wamā | — | CONJ | F; 9 antum | — | PRON | F; 10 bimuʿ'jizīna | muʿʾjiz | N | T
**11:34:** 1 walā | — | CONJ | F; 2 yanfaʿukum | nafaʿa | V | T; 3 nuṣ'ḥī | nuṣḥ | N | T; 4 in | — | COND | F; 5 aradttu | arāda | V | T; 6 an | — | SUB | F; 7 anṣaḥa | naṣaḥa | V | T; 8 lakum | — | P | F; 9 in | — | COND | F; 10 kāna | kāna | V | T; 11 l-lahu | Allāh | PN | D; 12 yurīdu | arāda | V | T; 13 an | — | SUB | F; 14 yugh'wiyakum | aghwā | V | T; 15 huwa | — | PRON | F; 16 rabbukum | rabb | N | T; 17 wa-ilayhi | — | P | F; 18 tur'jaʿūna | rajaʿa | V | T
**11:35:** 1 am | — | CONJ | F; 2 yaqūlūna | qāla | V | T; 3 if'tarāhu | iftarā | V | T; 4 qul | qāla | V | T; 5 ini | — | COND | F; 6 if'taraytuhu | iftarā | V | T; 7 faʿalayya | — | P | F; 8 ij'rāmī | ijrām | N | T; 9 wa-anā | — | CONJ | F; 10 barīon | barīʾ | N | T; 11 mimmā | — | P | F; 12 tuj'rimūna | ajrama | V | T

Kelas per ayat: 11:31 berkonten V 6, N 6, PN 3, ADJ 2, LOC 1; fungsi CONJ 4, P 4, ACC 2, NEG 1, ANS 1, EMPH 1 — 11:32 berkonten V 6, N 2; fungsi CERT 1, P 2, COND 1; khusus PN 1 — 11:33 berkonten V 3, N 1, PN 1; fungsi ACC 1, P 1, COND 1, CONJ 1, PRON 1 — 11:34 berkonten V 7, N 2, PN 1; fungsi CONJ 1, P 2, COND 2, SUB 2, PRON 1 — 11:35 berkonten V 5, N 2; fungsi CONJ 2, COND 1, P 2. (D-16864)

Sumber: `morph-table-11-31-35.json` (84 baris; berasal dari `morph-rows-11-31-35.json` dengan 1 tambalan: 31:4 akar '' → 'ʿ-n-d', lihat §4.2). Kelas mengikuti tag pertama QAC; lema mengikuti lema QAC dengan keputusan §4.6. (D = DRAF, T = TERVALIDASI, F = fungsi.)

## §5 Perbandingan tafsir (Hamka / Quraish Shihab / Kemenag)

### §5.1 Hamka: TIDAK ADA (D-16865)

`hamka02.txt` len 2.399.280, BERAKHIR di penutup QS 4. Tag 31–35 semuanya wilayah QS 2–4 (posisi < 2.398.060):
- '(pangkal ayat 31)' 1× [1291590]; '(ujung ayat 31)' 1×; '(ayat 31).' 1×.
- '(pangkal ayat 32)' 1× [163783]; '(ujung ayat 32)' 1×; '(ayat 32).' 0×.
- '(pangkal ayat 33)' 1× [1321303]; '(ujung ayat 33)' 0×; '(ayat 33).' 1×.
- '(pangkal ayat 34)' 0×; '(ujung ayat 34)' 1×; '(ayat 34).' 1×.
- '(pangkal ayat 35)' 2× [174939, 1355628]; '(ujung ayat 35)' 2×; '(ayat 35).' 0×.
- 'Tawbah' 0× sesudah RAW 2398060 (akhir QS 4); 'Surat al-Anfal (Ayat' 0×.

§5.1 KOSONG — jangan diisi dari tafsir lain (P1000).

### §5.2 Quraish Shihab (Mishbah): TIDAK ADA (D-16866)

`mishbah2.txt` len 1.385.717, BERAKHIR di tengah AYAT 153 QS 4 (D-5330):
- 'AYAT 31' 2× [179125, 915717]; 'AYAT 32' 2× [187952, 918695]; 'AYAT 33' 3× [192422, 192442, 929229]; 'AYAT 34' 0×; 'AYAT 35' 1× [196220].

§5.2 KOSONG — jangan diisi dari tafsir lain (P1001). **F-334 tetap 95, TIDAK TERUKUR** untuk rentang ini.

### §5.3 Tafsir Kemenag — Tahlili (D-16867)

Total **7.683 kar / 1.091 kata** (3.567 / 1.467 / 805 / 857 / 987 kar; 494 / 224 / 106 / 124 / 143 kata); kar Arab 478 (320 / 158 / 0 / 0 / 0).

- **11:31 (3.567 kar; Arab 320):** Ayat ini menjelaskan jawaban Nuh kepada kaumnya atas ketidakpercayaan mereka kepada kenabiannya, walaupun ia mengaku menjadi nabi. Ia tidak mengatakan bahwa ia mempunyai gudang-gudang rezeki dan kekayaan dari Allah yang bisa ia keluarkan untuk menutupi kebutuhan dirinya dan seluruh pengikutnya — ia sama saja seperti orang lain, memerlukan usaha yang wajar, karena soal jaminan rezeki tidak termasuk urusan kenabian; sekiranya urusan itu dijadikan bagian kerasulan, tentu banyak orang mengikuti nabi hanya karena ingin jaminan rezeki dan harta. Padahal pokok tugas kerasulan ialah menyucikan jiwa manusia dari pengaruh kebendaan dengan ibadah dan makrifat kepada Allah sebagai persiapan masuk surga dan memperoleh keridaan-Nya pada hari Kiamat; harta dan anak-anak tidak bermanfaat lagi, dan yang menghadap Allah hanya mereka yang berhati bersih. Nuh juga tidak mengetahui yang gaib — ia tidak melebihi orang lain dengan ilmu gaib yang dapat mengungkapkan benda tersembunyi untuk menambah kekayaan atau memperoleh kemanfaatan dan menolak kemudaratan. Firman Allah: **al-Aʿrāf 7:188** (Arab + terjemahan, dikutip penuh: "Katakanlah ( Muhammad ) , "Aku tidak kuasa mendatangkan manfaat maupun menolak mudarat bagi diriku kecuali apa yang dikehendaki Allah. Sekiranya aku mengetahui yang gaib, niscaya aku membuat kebajikan sebanyak-banyaknya dan tidak akan ditimpa bahaya. Aku hanyalah pemberi peringatan, dan pembawa berita gembira bagi orang-orang yang beriman.""). Nuh juga mengatakan bahwa ia bukanlah malaikat yang diutus kepada mereka, melainkan manusia seperti mereka yang ditugaskan menyeru kepada ketauhidan — bantahan terhadap anggapan orang kafir bahwa seorang rasul semestinya malaikat, tidak makan, tidak minum, tidak mondar-mandir keluar-masuk pasar, harus mengetahui semua yang gaib, dan mempunyai banyak kelebihan daripada manusia biasa. Ia juga tidak mengatakan kepada orang beriman yang mereka hinakan itu bahwa Allah tidak akan memberikan kebaikan kepada mereka di akhirat — pandangan Allah berbeda sekali dengan pandangan manusia. Sebagaimana diterangkan dalam beberapa hadis sahih (Muslim dari Abu Hurairah): "Allah tidak memandang rupa atau tubuh kamu, akan tetapi Allah memandang kepada hati kamu." Allah lebih mengetahui apa yang terkandung dalam hati mereka, bagaimana murninya keimanan dan keikhlasan mereka dalam menjalankan ketaatan — tidak seperti pandangan mereka yang menuduh orang mukmin berpandangan picik. Jika Nabi menilai seperti penilaian orang kafir, niscaya ia termasuk orang-orang yang zalim.
- **11:32 (1.467 kar; Arab 158):** Ayat-ayat ini menerangkan tantangan kaum Nuh yang menolak kebenaran Nuh sebagai utusan Allah untuk memberi petunjuk demi keselamatan dan kebahagiaan mereka di dunia dan akhirat. Ucapan menentang itu pada hakikatnya pembangkangan, karena mereka sudah kehabisan alasan — mereka tidak dapat lagi memberikan bantahan dengan alasan wajar yang dapat diterima akal sehat, kecuali mengatakan, "Hai Nuh, kamu telah demikian banyaknya berdebat dengan kami, tidak ada suatu alasan dari kami yang tidak kamu bantah, sehingga kami merasa jemu dan bosan, dan tidak ada yang kami katakan lagi kecuali suatu hal, yaitu kalau memang benar apa yang kamu katakan itu semua, datangkanlah segera azab yang kamu peringatkan itu di dunia ini sebelum azab akhirat." Tantangan ini adalah jawaban mereka terhadap perkataan Nuh seperti yang telah diterangkan pada permulaan kisah ini, yaitu: **Hūd 11:25–26** (Arab + terjemahan, dikutip penuh: "Dan sungguh, Kami telah mengutus Nuh kepada kaumnya, ( dia berkata ) , "Sungguh, aku ini adalah pemberi peringatan yang nyata bagi kamu, agar kamu tidak menyembah selain Allah. Aku benar-benar khawatir kamu akan ditimpa azab ( pada ) hari yang sangat pedih."").
- **11:33 (805 kar; Arab 0):** Allah menerangkan jawaban Nuh terhadap tantangan kaumnya yang kafir itu: urusan mendatangkan azab tidak berada dalam kekuasaannya, melainkan dalam kekuasaan Allah Yang Mahakuasa, yang menciptakan alam semesta dan berbuat segala sesuatu menurut iradah-Nya. Mereka semestinya tidak perlu tergesa-gesa, bahkan tidak wajar meminta dipercepat datangnya azab Allah itu — sebab apabila azab itu datang sebagaimana yang mereka minta, niscaya mereka tidak akan mampu menolak dan mencegahnya. Sebaliknya, permintaan yang wajar dari mereka ialah supaya azab Allah itu tidak datang; untuk itu hendaklah mereka beriman kepada Allah dan mematuhi perintah-perintah-Nya dan meninggalkan larangan-larangan-Nya, sebagaimana yang disampaikan kepada mereka.
- **11:34 (857 kar; Arab 0):** Allah menerangkan lanjutan jawaban dan penjelasan Nuh kepada kaumnya yang membangkang itu: apa pun nasihat yang disampaikan dalam rangka mengajak kepada jalan yang benar dan memperingatkan mereka supaya terhindar dari azab Allah di dunia dan akhirat, tidak akan ada manfaatnya jika mereka masih tetap disesatkan oleh bujukan hawa nafsu mereka. Itulah yang menjadi sebab kebinasaan mereka di dunia dan azab yang abadi di akhirat. Selanjutnya Nuh menjelaskan bahwa Allah adalah Tuhan mereka yang memiliki dan mengatur dunia ini, sehingga segala sesuatu terjadi menurut ketentuan, ukuran, dan kehendak-Nya. Semuanya akan kembali kepada-Nya di akhirat, untuk menerima balasan amalnya dengan balasan yang baik atau buruk, sesuai dengan amal perbuatannya di dunia.
- **11:35 (987 kar; Arab 0):** Menurut pendapat Ibnu Kaṡīr, ayat ini merupakan kelanjutan dari kisah kaum Nuh yang menerangkan bahwa mereka menuduh Nuh memberikan nasihat-nasihat dan peringatan-peringatan yang tidak benar dan hanya dibuat-buat saja. Maka Allah mengajari Nuh supaya mengatakan kepada mereka bahwa andaikata ia membuat-buat, tentu dia sendirilah yang memikul dosanya — tuduhan itu sama sekali tidak benar. Menurut pendapat sebagian mufasir lain, ayat ini bukanlah lanjutan dari kisah kaum Nuh, tetapi kalimat sisipan (*jumlah muʿtariḍah*): maksudnya, setelah orang-orang kafir Mekah mendengar kisah kaum Nuh ini dari Muhammad saw, lalu mereka menuduhnya mengada-adakan kisah itu; oleh karena itu Allah mengajari Nabi Muhammad saw supaya mengatakan bahwa andaikata ia mengada-adakannya, dia sendiri yang akan memikul dosanya. Tetapi yang mereka tuduhkan itu sama sekali tidak benar, dan ia bebas dari perbuatan yang mereka tuduhkan.

**Rujukan Tahlili BENAR (D-16868):** 7:188 (11:31, dikutip penuh — teks Tanzil ternormalisasi adalah substring kutipan sesudah normalisasi rasm; satu-satunya selisih ' ࣖ ١٨٨' — penanda akhir ayat + nomor ayat), 11:25–26 (11:32, dikutip penuh — rasio 0,9641 vs gabungan 11:25+11:26 ternormalisasi; satu-satunya selisih U+0656 yang tertinggal + nomor ayat ' ٢٥' ' ٢٦'). Semua kutipan Arab memakai rasm imla'i (alif penuh vs ٱ/أ/إ; yāʾ vs alif maqṣūrah; tāʾ marbūṭah vs tāʾ Uthmani pada *kalimatu*-sejenis; lihat P1386). Hadis Muslim dari Abu Hurairah (11:31) dikutip dengan teks Arab yang urutan katanya TERACAK dalam berkas surahquran (artefak rendering RTL — lihat P1386); terjemahannya utuh dan benar.

**Pemeriksaan geser blok Tahlili (P675): TIDAK ADA geser terdeteksi di rentang ini** — kelima blok Tahlili sesuai dengan ayatnya masing-masing menurut isi (11:31 jawaban Nuh soal gudang rezeki/gaib/malaikat/pengikut yang dihina; 11:32 tantangan "datangkan azab"; 11:33 azab hanya di tangan Allah; 11:34 nasihat tak berguna bila Allah hendak menyesatkan; 11:35 dua pendapat tentang *iftarāhu*). Tidak ada duplikat blok (panjang kelima blok berbeda: 3.567 / 1.467 / 805 / 857 / 987 kar).

### §5.4 Tafsir Kemenag — Wajiz

Total **3.235 kar / 462 kata** (1.414 / 571 / 232 / 444 / 574 kar; 200 / 83 / 37 / 59 / 83 kata).

- **11:31 (1.414 kar):** Dan selanjutnya Nabi Nuh menyampaikan jawaban lagi atas tuduhan mereka seraya berkata, aku tidak mengatakan kepadamu sesuatu yang bohong seperti pernyataan, bahwa aku mempunyai gudang-gudang perbendaharaan rezeki dan kekayaan dari Allah yang dapat kami berikan sesuai keinginanku. Dan aku tidak mengetahui sesuatu yang gaib tanpa bantuan informasi dari Allah. Dan tidak pula kami mengatakan bahwa sesungguhnya aku adalah malaikat yang tidak makan dan minum, dan tidak memiliki kebutuhan manusiawi serta naluri kemanusiaan, melainkan kami adalah manusia biasa seperti kalian, hanya saja kami adalah rasul utusan Allah yang mendapat bimbingan wahyu dari-Nya. Setelah berbicara tentang dirinya, Nabi Nuh menyampaikan perihal pengikutnya. Dan aku tidak juga mengatakan kepada orang yang dipandang hina oleh penglihatanmu karena kalian hanya memandang mulia orang yang memiliki harta dan kedudukan, "Bahwa Allah tidak akan memberikan ganjaran atas amal kebaikan kepada mereka selama di dunia. Hal ini karena aku tidak mengetahui sesuatu yang gaib dan tidak pula mengetahui apa yang tersembunyi dalam hati mereka, Allah lebih mengetahui apa yang ada pada diri mereka tentang keimanannya yang tulus. Sungguh, jika aku mengatakan sesuatu yang tidak benar atas nama Allah, maka dengan demikian aku benar-benar termasuk orang-orang yang zalim terhadap diriku dan orang lain, karena menempatkan sesuatu bukan pada tempatnya."
- **11:32 (571 kar):** Setelah Nabi Nuh memberikan jawaban-jawaban atas tuduhan dan dakwaan kaumnya, sehingga mereka tidak mampu lagi memberikan sanggahan walau mereka telah berpikir panjang, lalu mereka berkata, "Wahai Nuh! Sungguh, engkau telah banyak berbantah dengan kami, karena semua alasan telah kamu bantah dan engkau telah memperpanjang bantahanmu terhadap kami dan kami pun merasa jemu dan bosan maka dari itu lebih baik hentikan saja perdebatan ini, tapi datangkanlah kepada kami azab yang engkau ancamkan, jika kamu termasuk orang yang benar dalam ucapan yang engkau sampaikan itu."
- **11:33 (232 kar):** Mendengar jawaban kaumnya, Dia ( Nabi Nuh ) menjawab, "Hanya Allah yang berwenang dan kuasa akan mendatangkan azab itu kepadamu jika Dia menghendaki, dan kamu tidak akan dapat melepaskan diri dari azab Allah, ketika azab itu datang.
- **11:34 (444 kar):** Nabi Nuh lalu menekankan lagi, "Dan jika Allah hendak menyesatkanmu, itu adalah akibat ulahmu sendiri, maka nasihatku tidak akan bermanfaat lagi bagimu sekalipun aku ingin memberi nasihat kepadamu lagi. Semua itu tidak bermanfaat bagimu kalau Allah hendak menyesatkanmu disebabkan karena kamu terus-menerus menolak tuntunan-Nya, padahal Dia adalah Tuhanmu yang memelihara dan membimbingmu. Dan hanya kepada-Nyalah kamu semua akan dikembalikan."
- **11:35 (574 kar):** Allah menceritakan kisah Nabi Nuh untuk meneguhkan hati Rasulullah dan sebagai pelajaran bagi masyarakat. Namun demikian, ternyata kaum kafir Mekah tetap enggan percaya bahkan mereka kelompok orang kafir itu berkata, "Dia Muhammad cuma mengada-ada saja tentang Al-Qur'an." Katakanlah, wahai Nabi Muhammad, "Jika aku mengada-ada, akulah yang akan memikul dosanya, sedang kalian bebas dari tanggung jawab. Akan tetapi, jika tuduhanmu itu tidak benar dan Al-Qur'an benar-benar bersumber dari Allah, maka kalian akan memikul dosanya dan aku bebas dari dosa yang kamu perbuat."

**Rujukan Wajiz:** tidak ada rujukan bernomor di rentang ini.

### §5.5 Tafsir Jalalayn

Total **2.110 kar / 320 kata** (693 / 311 / 279 / 407 / 420 kar; 107 / 50 / 41 / 57 / 65 kata).

- **11:31 (693 kar):** ( Dan aku tidak mengatakan kepada kalian, bahwa, 'Aku mempunyai gudang-gudang rezeki dan kekayaan dari Allah dan tiada pula ) aku ( mengetahui yang gaib dan tidak pula aku mengatakan bahwa sesungguhnya aku adalah malaikat.' ) akan tetapi sesungguhnya aku adalah manusia biasa sama dengan kalian ( dan tidak juga aku mengatakan kepada orang-orang yang dipandang hina ) dipandang remeh ( oleh penglihatan kalian, "Sekali-kali Allah tidak akan mendatangkan kebaikan kepada mereka." Allah lebih mengetahui apa yang ada pada diri mereka ) yang terpendam di dalam kalbu mereka ( sesungguhnya aku kalau begitu ) maksudnya jika aku mengatakan demikian ( benar-benar termasuk orang-orang yang lalim ) .
- **11:32 (311 kar):** ( Mereka berkata, "Hai Nuh! Sesungguhnya kamu telah berbantah dengan kami ) telah memusuhi kami ( dan kamu memperpanjang bantahanmu terhadap kami, maka datangkanlah kepada kami apa yang kamu ancamkan kepada kami ) yaitu azab ( jika kamu termasuk orang-orang yang benar" ) di dalam ancaman yang kamu katakan itu.
- **11:33 (279 kar):** ( Nuh menjawab, "Hanyalah Allah yang akan mendatangkan azab itu kepada kalian jika Dia menghendaki ) supaya azab itu disegerakan terhadap kalian karena sesungguhnya urusan penurunan azab itu kembali kepada-Nya ( dan kalian sekali-kali tidak dapat melepaskan diri ) dari azab-Nya.
- **11:34 (407 kar):** ( Dan tidaklah bermanfaat kepada kalian nasihatku jika aku hendak memberi nasihat kepada kalian sekiranya Allah hendak menyesatkan kalian ) artinya berkehendak untuk membuat kalian sesat. Jawab syarat tersirat dari makna yang terkandung di dalam kalimat, 'Dan tidaklah bermanfaat kepada kalian nasihatku.' ( Dia adalah Rabb kalian dan kepada-Nyalah kalian dikembalikan" ) . Selanjutnya Allah swt. berfirman:
- **11:35 (420 kar):** ( Bahkan ) malahan ( mereka mengatakan ) yang dimaksud adalah orang-orang kafir Mekah ( "Dia cuma membuat-buatnya saja." ) artinya Muhammad hanya membuat-buat Alquran saja ( Katakanlah, "Jika aku membuat-buatnya, maka hanya akulah yang memikul dosanya ) azab sebagai akibat dari perbuatan itu ( dan aku berlepas diri dari dosa yang kalian lakukan." ) yaitu dosa tuduhan kalian yang mencap diriku sebagai pembuat Alquran.

**Rujukan Jalalayn:** tidak ada rujukan bernomor di rentang ini. Catatan: Jalalayn 11:34 berakhir dengan "Selanjutnya Allah swt. berfirman:" — kalimat transisi ke ayat berikutnya (11:35); lihat P1387. Jalalayn 11:35 menegaskan yang dimaksud "mereka mengatakan" adalah orang-orang kafir Mekah (sejalan dengan pendapat kedua di Tahlili 11:35).

### §5.6 Tafsir Mokhtasar

Total **2.192 kar / 324 kata** (730 / 327 / 274 / 454 / 407 kar; 108 / 50 / 38 / 63 / 65 kata).

- **11:31 (730 kar):** Dan aku tidak mengatakan kepada kalian, wahai kaumku!, bahwa aku mempunyai gudang-gudang rezeki Allah yang akan kubagikan kepada kalian jika kalian mau beriman. Aku juga tidak mengatakan kepada kalian, bahwa aku mengetahui perkara yang gaib. Aku pun tidak mengatakan kepada kalian, bahwa aku adalah Malaikat. Tetapi aku adalah manusia biasa seperti kalian. Dan aku pun tidak mengatakan tentang orang-orang miskin yang kalian hina dan remehkan itu, bahwa Allah tidak akan memberi mereka bimbingan atau petunjuk ke jalan yang benar. Karena Allah Maha Mengetahui niat dan keadaan mereka. Sesungguhnya jika aku mengatakan hal itu, niscaya aku akan termasuk ke dalam golongan orang-orang zalim yang pantas mendapatkan azab dari Allah."
- **11:32 (327 kar):** Mereka berkata dengan nada sombong dan angkuh, "Wahai Nuh! Sungguh kamu telah berdebat dan beradu argumen dengan kami. Bahkan kamu sudah terlalu banyak berdebat dan beradu argumen dengan kami. Maka datangkanlah kepada kami azab yang kamu janjikan kepada kami, jika kamu termasuk orang-orang yang benar dalam pengakuanmu itu!"
- **11:33 (274 kar):** Nuh berkata kepada mereka, "Aku tidak bisa mendatangkan azab itu kepada kalian. Sesungguhnya Allah-lah yang akan mendatangkannya kepada kalian, jika Dia menghendakinya. Dan kalian tidak akan bisa lolos dari azab Allah jika Dia berkehendak menjatuhkan azab-Nya kepada kalian.
- **11:34 (454 kar):** Tidak ada gunanya nasihat dan peringatan yang kuberikan kepada kalian jika Allah berkehendak menyesatkan kalian dari jalan yang lurus dan membiarkan kalian berjalan tanpa petunjuk akibat keangkuhan kalian. Dia adalah Tuhan kalian. Dia lah yang memegang urusan kalian, sehingga Dia menyesatkan kalian sesuai kehendak-Nya. Dan hanya kepada-Nya lah kalian akan dikembalikan di Hari Kiamat untuk mendapatkan balasan yang sesuai dengan amal perbuatan kalian."
- **11:35 (407 kar):** Penyebab kafirnya kaum Nuh ialah mereka beranggapan bahwa Nuh telah membuat sendiri agama yang dibawanya itu atas nama Allah. Katakanlah -wahai Rasul- kepada mereka, "Jika aku membuat sendiri agama itu maka aku telah berdosa, dan hanya akulah yang akan menanggung hukuman atas dosaku. Dan aku sama sekali tidak ikut menanggung akibat dari dosa pendustaan kalian itu. Jadi aku bersih dari dosa kalian itu."

### §5.7 Quraish Shihab dan Muntakhab (D-16869)

**Kolom Shihab/Muntakhab bernada tafsir/parafrasa — kelanjutan P1002** (P1383). Shihab total **2.492 kar / 347 kata** (981 / 277 / 303 / 361 / 570 kar; 131 / 41 / 48 / 48 / 79 kata); Muntakhab total **2.501 kar / 347 kata** (983 / 279 / 304 / 363 / 572 kar; 131 / 41 / 48 / 48 / 79 kata) — Muntakhab **+2/+2/+1/+2/+2 kar** vs Shihab (menutup kalimat dengan `.` atau `."`; Shihab tidak menutup kalimatnya sendiri di kelima ayat) (lihat P1388).

**Shihab (ringkasan dengan kata sendiri; teks sumber sudah dibaca penuh):**
- **11:31** — "Aku tidak mengatakan kepada kalian — karena aku hanyalah seorang Rasul — bahwa aku memiliki rezeki yang dapat aku keluarkan sekehendak hatiku sehingga aku dapat menjadikan pengikut-pengikutku sebagai hartawan": Nuh tidak mengatakan bahwa ia mengetahui hal-hal gaib sehingga dapat memberi tahu mereka sesuatu yang hanya diketahui Allah; ia juga tidak pernah menganggap dirinya sebagai malaikat untuk menjawab keberatan mereka yang menyatakan bahwa ia hanyalah manusia biasa seperti mereka. Demikian pula ia tidak pernah mengatakan bahwa orang-orang yang mereka pandang hina itu tidak diberikan kebaikan oleh Allah, sekadar mengamini keinginan mereka — karena hanya Allahlah yang mengetahui keikhlasan hati mereka. Sesungguhnya jika ia mengatakan kepada mereka sesuatu yang mereka inginkan, perkataannya hanya sekadar mengikuti kemauan mereka, niscaya ia termasuk golongan orang-orang yang zalim, baik kepada diri mereka sendiri maupun orang lain. (Shihab 11:31 memuat typo **"Sesunguhnya"** (sic) — lihat P1388; Muntakhab memakai teks yang sama persis kecuali penutup `."`.)
- **11:32** — "Mereka berkata, 'Wahai Nûh, sungguh kamu telah mendebat kami agar beriman kepadamu dan debatmu itu sudah terlampau banyak dan membosankan sehingga kami tak bersedia lagi mendengar ucapanmu'": datangkan saja azab yang telah engkau ancamkan kepada kami ini, kalau kamu memang benar. (Muntakhab memakai teks yang sama persis kecuali penutup `."`.)
- **11:33** — "Nûh pun berkata, 'Perkara ini hanya ada di tangan Allah semata'": Dialah yang akan menimpakan pada kalian sesuatu yang dikehendaki-Nya, sesuai dengan kebijakan-Nya (*hikmah*). Kalian tidak akan lolos jika azab-Nya datang, karena Dia tidak dapat ditundukkan oleh sesuatu pun, baik di langit maupun di bumi. (Muntakhab memakai teks yang sama persis kecuali penutup `.`.)
- **11:34** — "Nasihatku tidak akan berguna bagi kalian jika semata-mata karena keinginan baikku kepada kalian, sementara Allah — karena ilmu dan takdir-Nya mengetahui kebobrokan hati kalian sehingga tidak dapat menerima kebenaran — menghendaki kalian sesat": Dialah Tuhanmu Yang Mahasuci, tempat kembali kalian di hari kiamat, dan Dia akan membalas apa yang telah kalian lakukan. (Muntakhab memakai teks yang sama persis kecuali penutup `."`.)
- **11:35** — "Semua ini merupakan kisah yang benar-benar terjadi. Lalu bagaimana orang-orang musyrik menyikapi kisah ini? Apakah mereka berkata, 'Itu hanya omong kosong belaka'": jika mereka menganggap demikian, maka katakanlah wahai Rasul, "Jika aku hanya mengarang-ngarang sesuatu yang tidak benar mengenai Allah seperti dugaan kalian, sungguh hal itu merupakan tindak kejahatan yang besar, dan biar aku sendiri yang menanggung dosanya. Tapi jika ternyata aku benar, maka kalianlah yang melakukan kejahatan, dan aku tidak bertanggung jawab atas akibat-akibat kejahatan kalian itu." (Muntakhab memakai teks yang sama persis kecuali penutup `."`.)

**Rasio Shihab vs R33-bersih (karakter, difflib):** 2,0653 / 1,2366 / 2,2612 / 1,9727 / 3,0159 (parafrasa tone, P1002 continuation — P1383).

**D-1472 (D-16869):** Terjemahan-saja **5/5**; teks-utuh **5/5**; **semua ayat tanpa-catatan-kaki** (awal-teks method); `( 1)` **0×**, `( 2)` **0×** di Shihab dan Muntakhab; panjang terj/utuh identik (tidak ada catatan kaki yang terpotong): 981/983, 277/279, 303/304, 361/363, 570/572. Jumlah baris Shihab/Muntakhab 5/5. Metode terjemahan-saja (D-7540) + teks-utuh (putusan R-QS7-05/08-04); D-1472 rentang-lokal **5/5 + 5/5**.

### §5.8 Asbab nuzul: 0 kandidat (D-16870)

Pencarian kata 'sebab' / 'diturunkan' / 'turun berkenaan' / 'Sabab' kapital atas rentang surahquran 11:31–35: **0 kandidat asbab**. Hit 'sebab' seluruhnya kausal (bukan asbab):
- 11:33: Tahlili ×1 ('...tidak wajar meminta dipercepat datangnya azab Allah itu, sebab apabila azab itu datang...' — frasa kausal).
- 11:34: Tahlili ×1 ('Itulah yang menjadi sebab kebinasaan mereka di dunia...' — frasa kausal), Wajiz ×1 ('...kalau Allah hendak menyesatkanmu disebabkan karena kamu terus-menerus menolak tuntunan-Nya...' — frasa kausal).
Tidak ada 'Sabab' kapital (0×), 'asbab' (0×), 'diturunkan' (0×), 'turun berkenaan', atau penyebutan peristiwa nuzul.

### §5.9 Qiraat dan E8 (D-16871–D-16872)

**Qiraat (D-16871):** **TIDAK ADA** catatan varian di surahquran untuk rentang ini — 'qiraat' 0×, 'kiraah' 0×, 'dibaca' 0×, 'bacaan' 0×, 'membaca' 0×, 'nasakh' 0×, 'menasakh' 0×. Qiraat non-Hafs seluruhnya DRAF, tanpa tabel varian dari ingatan.

**E8 (D-16872):** Tetap **TERBUKA**. 'Malaikat' 7× — semuanya di 11:31 (Tahlili ×2, Jalalayn ×1, Mokhtasar ×1, Wajiz ×1, Shihab ×1, Muntakhab ×1): penolakan Nuh bahwa ia malaikat dan bantahan anggapan kafir bahwa rasul semestinya malaikat — bukan pembahasan tentang malaikat. 'Jibril' 0× di seluruh tafsir rentang ini.

## §6 Paralelisme antar-ayat (D-16873–D-16875)

**D-1503 (D-16873):** strip-rub 98/773; keep-rub 97/772 — **TIDAK BERUBAH** oleh rentang ini. Kelima ayat group size 1: (11,31) 1, (11,32) 1, (11,33) 1, (11,34) 1, (11,35) 1. **TIDAK ADA paralel ayat-utuh baru** — setiap ayat adalah maximal unik 4+ sepanjang ayat penuh (11:31 1–31, 11:32 1–13, 11:33 1–10, 11:34 1–18, 11:35 1–12).

**Frasa unik (D-16874):** 2-kata 34 (11:31: 11; 11:32: 6; 11:33: 2; 11:34: 11; 11:35: 4); 3-kata 51 (11:31: 17; 11:32: 6; 11:33: 7; 11:34: 16; 11:35: 5); **total unik 85.** Rincian per ayat tersimpan di `paralel-11-31-35.out`.

**Tautan bermakna ≥2 ayat (2–3 kata, kata-murni) (D-16875):**
- 11:31 ↔ 6:50 — *walā aqūlu lakum ʿindī khazāinu l-lahi* (2 ayat; rantai 3-kata berlanjut s.d. *l-ghayba walā aqūlu*, 9 rantai 3-kata bersama); *aʿlamu l-ghayba* (3 ayat: 6:50, 7:188, 11:31); *innī malakun* (2 ayat: 6:50, 11:31); *lakum ʿindī* (3 ayat: 6:50, 11:31, 12:60); *l-lahu aʿlamu bimā* (3 ayat: 11:31, 18:26, 22:68); *idhan lamina l-ẓālimīna* (3 ayat: 2:145, 5:107, 11:31); *innī idhan* (2 ayat: 11:31, 36:24).
- 11:32 ↔ 7:70 / 7:77 / 46:22 — *fatinā bimā taʿidunā* (3 ayat: 7:70, 11:32, 46:22); *bimā taʿidunā in kunta mina l-ṣādiqīna* (rantai 3-kata; *kunta mina l-ṣādiqīna* di 9 ayat); *in kunta* (15 ayat).
- 11:33 ↔ 6:134 / 10:53 / 29:22 / 42:31 — *wamā antum bimuʿ'jizīna* (5 ayat: 6:134, 10:53, 11:33, 29:22, 42:31); *yatīkum bihi* (2 ayat: 6:46, 11:33).
- 11:34 ↔ 10:56 / 28:70 / 36:22 — *wa-ilayhi tur'jaʿūna* (9 ayat); *l-lahu yurīdu* (3 ayat: 3:108, 11:34, 40:31).
- 11:35 ↔ 46:8 — *if'tarāhu qul ini if'taraytuhu* (2 ayat; rantai 3-kata); *am yaqūlūna if'tarāhu* (5 ayat: 10:38, 11:13, 11:35, 32:3, 46:8); 11:35 ↔ 10:41 — *wa-anā barīon mimmā* (2 ayat); *barīon mimmā* (6 ayat: 6:19, 6:78, 10:41, 11:35, 11:54, 26:216).

## §7 Daftar Q baru (Q533–Q536)

- **Q533:** *khayran* 31:22 — ADJ (dipakai; QAC head "adjective") vs N (10×: 4:19:33, 4:46:28, 4:66:24, 4:149:3, 4:171:33, 6:158:33, 8:23:5, 8:70:14/16, 9:74:28; ADJ 1×: 4:170:10). Diambil ADJ mengikuti kepala QAC (preseden *aḥaqqu* 10:35:17, Q448); pengguna boleh membalik ke N dengan konsekuensi kelas berkonten berubah di 1 lokus.
- **Q534:** *ʿindī* 31:4 — LOC + akar ʿ-n-d + saksi 761 (dipakai; preseden 6:50:5 LOC TERVALIDASI, lema *ʿinda*, akar ʿ-n-d) vs LOC fungsi tanpa akar (6:57:10, 6:58:4 — QAC juga tanpa akar di kedua lokus itu) vs N (8:10:13 *ʿindi*, saksi 515 per R-QS8-08). QAC tidak memberi akar untuk *ʿindī* di lokus ini (kepala: "location adverb and possessive pronoun" tanpa akar) — QAC sendiri tidak konsisten untuk kata ini (6:50:5 berakar, 6:57:10/6:58:4 tanpa akar). Diambil LOC TERVALIDASI + saksi; bila pengguna menolak akar/saksi, morph-table 31:4 dan saksi 761 harus dikoreksi.
- **Q535:** *aʿlamu* 31:24 — ADJ (dipakai; QAC head "adjective"; preseden 10:40:11 ADJ) vs N (7×: 4:25:18, 4:45:2, 5:61:13, 6:117:4/10, 6:119:29, 6:124:15). Diambil ADJ mengikuti kepala QAC; pengguna boleh membalik ke N.
- **Q536:** *faʿalayya* 35:7 — P (dipakai; analog *wa-ilayhi* P 10:56:4) vs REM (tag pertama QAC) vs CONJ. Tanpa preseden kata langsung. Diambil P; pengguna boleh membalik ke REM/CONJ dengan konsekuensi kelas fungsi berubah di 1 lokus.

## §8 Pembelajaran (P1383–P1390)

- **P1383 (lanjutan P1002):** Kolom Shihab/Muntakhab QS 11 bernada tafsir/parafrasa — rasio Shihab/R33 1,2366–3,0159 (11:32 terendah 1,2366; 11:35 tertinggi 3,0159).
- **P1384:** *ʿindī* LOC dengan akar QAC kosong — satu-satunya lokus `mismatch fungsi-vs-akar` di rentang ini (31:4). QAC tidak konsisten untuk *ʿindī* (6:50:5 berakar ʿ-n-d, 6:57:10/6:58:4 tanpa akar); lab menetapkan akar ʿ-n-d per 6:50:5 dan menambal morph-table (lihat Q534). Jangan dipaksakan menjadi fungsi; akar tetap dicatat di baris JSON.
- **P1385:** Lema ʾ-t-y dieja ganda di lab (*atā* 35× vs *ātā* 76×, plus *ʾatā* 9×, *ʾātā* 5×) dan lema *shāa* dieja tiga macam (*shāʾa* 42× vs *shā'a* 3× vs *shāa* 5×); rentang ini memakai preseden kata-eksak (*fatinā* → *atā* per 7:70:11; *yatīkum* → *ātā* per 6:46:15; *shāa* → *shāʾa* mayoritas). Penyeragaman ejaan lema lintas-surah adalah pekerjaan tersendiri (lanjutan R-QS10-08).
- **P1386:** Tahlili 11:31 merujuk 7:188 dan 11:32 merujuk 11:25–26 — kedua kutipan BENAR sesudah normalisasi rasm (rasio 0,9776-substring dan 0,9641); penanda rasm imla'i Tahlili (alif penuh, yāʾ vs alif maqṣūrah, tāʾ marbūṭah → tāʾ, nomor ayat ١٨٨/٢٥/٢٦) harus selalu dinormalisasi sebelum membandingkan kutipan. Hadis Muslim dari Abu Hurairah di Tahlili 11:31: teks Arabnya TERACAK urutan katanya dalam berkas surahquran (artefak rendering RTL); terjemahannya utuh — jangan kutip Arab hadis itu dari berkas ini tanpa memeriksa sumber hadis langsung.
- **P1387:** Jalalayn 11:34 berakhir dengan "Selanjutnya Allah swt. berfirman:" — kalimat transisi ke ayat berikutnya (11:35), bukan bagian tafsir 11:34; dicatat agar tidak dihitung sebagai isi 11:34. Jalalayn 11:35 menegaskan "mereka mengatakan" = orang-orang kafir Mekah (sejalan dengan pendapat kedua Tahlili 11:35, *jumlah muʿtariḍah*).
- **P1388:** Shihab/Muntakhab 11:31 memuat typo "Sesunguhnya" (sic, 2× — Shihab + Muntakhab); Shihab tidak menutup kalimatnya sendiri di kelima ayat (11:31, 11:32, 11:34, 11:35 tanpa tanda akhir; 11:33 tanpa titik); Muntakhab menutup dengan `.`/`."` — +2/+2/+1/+2/+2 kar per ayat.
- **P1389:** AQC == Tanzil 3/5 strict (11:32, 11:33, 11:34); selisih hanya U+06ED (11:31 ×2, 11:35 ×1); strip-06ED 5/5, residu pasca-strip TIDAK ADA. D-5839/D-6039 HIDUP di 2 lokus (11:33 kata 7 *shāa*, 11:35 kata 10 *barīon* — nomor morph; AQC split-kata 11 untuk yang kedua karena token waqf ۖ sebelumnya) — normalisasi satu-arah U+0621→U+0654 atas AQC saja akan merusak kedua lokus ini.
- **P1390:** TIDAK ADA paralel ayat-utuh baru di rentang ini (kelima ayat group size 1); paralel bermakna terkuat 11:31 ↔ 6:50 (rantai 9 frasa 3-kata bersama — hampir paralel penuh di 6:50:1–9) dan 11:35 ↔ 46:8 (*if'tarāhu qul ini if'taraytuhu*) serta 11:35 ↔ 10:41 (*wa-anā barīon mimmā*).

## §9 Berkas kerja

| Berkas | Isi |
|---|---|
| `fetch-11-31-35-web.py` / `.out` | Fetch QC v4, AQC, surahquran, qurano, Bimas, Bayna |
| `qc-11-31-35/qc-11-{31..35}.json` | QC v4 mentah per ayat |
| `aqc-11-{31..35}.json`, `aqc-id-11-{31..35}.json` | AQC uthmani + id per ayat |
| `surahquran-11-{31..35}.html` | Surahquran mentah per ayat |
| `qurano-11-{31..35}.html` | Qurano mentah per ayat |
| `bayna-11-31-35.html`, `bimas-11-31-35-*.json/.html` | Bukti Bayna 404 + Bimas 403 |
| `fetch-11-31-35-qac.py` / `.log` | Fetch QAC wordmorphology.jsp (84/84) |
| `qac-11-31-35/` | 84 HTML QAC mentah |
| `parse-qac-11-31-35.py` / `.out` | Parse QAC → `morph-rows-11-31-35.json` |
| `analisis-tafsir-11-31-35.py` / `.out` | Ukur tafsir, D-1472 awal, asbab, qiraat, E8, rujukan Tahlili |
| `surahquran-11-31-35-parsed.json` (+ `.bak`) | Tafsir terurai per ayat (dibuat baru oleh run ini; `.bak` salinan pengaman) |
| `d1472-ulang-11-31-35.py` / `.out` / `.json` | D-1472 ulang: terjemahan-saja 5/5, teks-utuh 5/5 |
| `analisis-11-31-35.py` / `.out` | Morfologi, akar baru, saksi, codepoint, QC/AQC, mushaf |
| `morph-table-11-31-35.json` | Tabel morfologi 84 baris (1 tambalan: 31:4 akar '' → 'ʿ-n-d') |
| `translit-11-31-35.py` / `.out` | Transliterasi SKB 1987 (21 selisih skrip-vs-QAC) |
| `paralel-11-31-35.py` / `.out` | Paralel D-1503 (98/773, 97/772), unik 34/51, tautan |
| `prompt-crosscheck-gemini-11-31-35.md` | Prompt cross-check Gemini (10 klaim; TIDAK dikirim) |
| `prompt-crosscheck-openclaw-11-31-35.md` | Prompt cross-check OpenClaw (10 klaim; TIDAK dikirim) |
| `dossier-al-hud-11-31-35.md` | Dossier ini |

**Nomor maks terpakai:** D-16875, Q536, P1390, saksi 761. Nomor tidak terpakai: D-16876–D-16900, Q (semua terpakai), P (semua terpakai), saksi 762–770.
