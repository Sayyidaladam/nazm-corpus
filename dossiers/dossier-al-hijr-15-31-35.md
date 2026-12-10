# Dossier Al-Hijr (QS 15) — Rentang 15:31–35

**Surah:** Al-Hijr (QS 15) · **Rentang:** 15:31–35 (5 ayat) · **Tanggal kerja:** 2026-12-10
**Pekerja:** subagent dossier QS 15 (rentang 15:31–35) · **Koordinator:** parent orchestrator
**Alokasi nomor rentang ini:** D-20921–D-20980 (terpakai D-20921–D-20958; D-20959–D-20980 tidak terpakai) · P1927–P1934 · Q805–Q808 · saksi ẓarf 1394–1403 (semuanya tidak terpakai — §4.4)
**Status berkas:** SELESAI — siap diserahkan ke koordinator. JANGAN push (instruksi tugas). JANGAN bangun prototipe. Prompt cross-check hanya ditulis, tidak dikirim.

## §1 Pendahuluan

Rentang 15:31–35 adalah lima ayat QS 15 (ayat 31–35 dari 99 ayat). Isinya: penolakan Iblis untuk sujud bersama para malaikat yang sujud (15:31), pertanyaan Allah kepada Iblis mengapa ia tidak ikut sujud (15:32), jawaban Iblis bahwa ia tidak akan sujud kepada manusia yang diciptakan dari tanah liat kering dari lumpur hitam yang diberi bentuk (15:33), perintah Allah agar Iblis keluar karena ia terkutuk/terusir (15:34), serta laknat Allah atas Iblis sampai hari pembalasan (15:35). Ayat 15:32 membuka halaman baru (264); tidak ada pergantian rukuk, hizb, rubʿ, atau juz di rentang ini (D-20937).

Baseline QS 15 dihitung programatis dari berkas Tanzil: mentah 668 kata − 9 tanda waqf − 4 basmalah = **655 token harapan** (D-20921, §3.1). QS 15 PUNYA basmalah (hanya di 15:1; rentang ini bukan pembuka surah). Rentang ini menyumbang **37 token** (D-20922).

Hamka dan Mishbah **TIDAK ADA** untuk QS 15 (§5.1, §5.2; P1928, P1929). Bimas gagal (403 + 000) dan Bayna.co mati (404) — keduanya direkam buktinya, bukan dikarang (§3.2, §3.3; P1927). Terjemahan Kemenag 2019 (§3.5) berstatus **DRAF** karena sumber terjemahan resmi (Bimas) tidak dapat diakses; teks R33 yang dipakai berasal dari Quran.com (tr33) dan disilang dengan pra-2019 (AQC id.indonesian).

CATATAN: dossier paralel **15:26–30 BELUM ADA** saat rentang ini dikerjakan — tidak ada angka pembuka dari pekerja paralel. Batas mushaf 15:30 (halaman 263, rukuk 220, rubʿ 105, Juz 14) dibaca langsung dari API QC/AQC tanpa menulis berkas (D-20937).

### Tabel ringkasan angka rentang

| Ukuran | 15:31 | 15:32 | 15:33 | 15:34 | 15:35 | Total |
|---|---|---|---|---|---|---|
| Token QAC (NTOK) | 7 | 8 | 11 | 5 | 6 | **37** |
| Karakter Arab (Tanzil) | 56 | 62 | 87 | 41 | 51 | **297** |
| Tanda waqf | 0 | 0 | 0 | 0 | 0 | **0** |
| Token berkonten (T/D) | 4 (3/0 + 1 nama diri) | 4 (3/0 + 1 nama diri) | 8 (8/0) | 3 (3/0) | 3 (3/0) | **22 (20/0 + 2 nama diri)** |
| Token fungsi | 3 | 4 | 3 | 2 | 3 | **15** |
| Akar berbeda | — | — | — | — | — | **14** |
| Lema berbeda | — | — | — | — | — | **15** |
| Akar baru | 0 | 0 | 0 | 0 | 0 | **0** |
| Saksi ẓarf baru | 0 | 0 | 0 | 0 | 0 | **0** |
| D-1472 terjemahan-saja | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | **5/5** |
| D-1472 teks-utuh | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | **5/5** |
| Saheeh bersih (kar) | 58 | 98 | 101 | 65 | 63 | **385** |
| Kemenag 2019 R33 (kar) | 74 | 90 | 163 | 95 | 65 | **487** |
| Tahlili (kar/kata) | 3.397/453 † | 3.397/453 † | 3.397/453 † | 1.083/153 † | 1.083/153 † | **12.357/1.665 †** |
| Wajiz (kar/kata) | 81/12 | 276/40 | 347/54 | 339/47 † | 339/47 † | **1.382/200 †** |
| Jalalayn (kar/kata) | 159/29 | 194/36 | 210/34 | 126/19 | 90/14 | **779/132** |
| Mokhtasar (kar/kata) | 144/25 | 184/26 | 145/22 | 88/12 | 58/7 | **619/92** |
| Shihab (kar/kata) | 120/18 | 132/20 | 161/23 | 164/24 | 199/29 | **776/114** |
| Muntakhab (kar/kata) | 121/18 | 134/20 | 163/23 | 165/24 | 201/29 | **784/114** |

† Tahlili dan Wajiz disajikan surahquran sebagai **blok gabungan per pasal**, bukan per ayat (D-20957; §5, §9.4): Tahlili 15:31 = 15:32 = 15:33 byte-identik (SHA c253a963f46c6b82) dan 15:34 = 15:35 byte-identik (SHA fd1b66dc1ed5de70); Wajiz 15:34 = 15:35 byte-identik (SHA 6cee1598128959dd). Total **unik**: Tahlili 4.480 kar / 606 kata (3.397 + 1.083); Wajiz 1.043 kar / 153 kata (81 + 276 + 347 + 339). Total per-ayat di tabel adalah jumlah apa adanya dari teks yang disajikan per ayat.

Angka kumulatif di dossier ini (total lab, Juz 14, Bimas kumulatif, D-1472 kumulatif, waqf kumulatif) semuanya **turunan lokal bertag "REKONSILIASI KOORDINATOR"** — koordinator yang menetapkan angka resmi.

## §2 Metode

Sumber dan prosedur mengikuti pola dossier QS 14 (contoh: `dossier-ibrahim-14-31-35.md`, §1–§9 + Berkas kerja) dan standar lab:

1. **Teks Arab** hanya dari `tanzil/quran-uthmani-txt2.txt`, SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — **COCOK** (terverifikasi 2026-12-10). Diambil programatis; SHA-256 per ayat tercantum di §3.1. Arab tidak diketik tangan; encoding Tanzil tidak dinormalisasi; tatweel tidak disalin dari Quran.com.
2. **Morfologi** dari QAC Leeds (rute `wordmorphology.jsp`), fetch 37/37, bad=[]; disilang Bayna.co/Quran.com bila tersedia — keduanya tidak tersedia untuk rentang ini (Bayna 404; Quran.com tidak dipakai sebagai sumber Arab). Nomor kata AQC dikonversi ke nomor morph bila ada waqf sebelumnya — di rentang ini TIDAK ADA waqf, jadi indeks mentah == indeks QAC.
3. **Terjemahan terkunci:** Kemenag 2019 + Saheeh International. Transliterasi SKB 1987; bentuk yang dipakai adalah bentuk QAC (9 selisih skrip-vs-QAC dicatat di §3.1).
4. **Status jujur:** TERVALIDASI atau DRAF. Kartu tafsir kosong tidak diisi dari tafsir lain. Qiraat non-Hafs seluruhnya DRAF, tanpa tabel varian dari ingatan.
5. **Token = token QAC.** Tanda waqf (ۚ U+06DA, ۖ U+06D6, ۗ U+06D7, ۞ U+06DE, ۘ U+06D8) dihitung sebagai waqf, BUKAN token.
6. **Cek akar baru ORDER-AWARE** atas SEMUA morph-table/morph-rows QS 3–14 + morph-rows-15 paralel + cek pola eksak atas berkas `.md` (kecuali `dossier-al-hijr-15-*.md` yang ditulis paralel). Sebutan FP di dossier lain BUKAN atestasi (pelajaran QS 12 K2).
7. **Kriteria saksi:** lokus ẓarf berakar TERVALIDASI → saksi; T murni fungsi tanpa akar → BUKAN saksi; nama diri tanpa akar → 'nama diri' (R-QS11-11).
8. **REF_PAT** untuk rujukan Tahlili — pola REF_PAT2 memuat ‘ U+2018 (perbaikan QS 14). Di rentang ini pola menangkap 1 rujukan bernomor per blok (D-20955).
9. **D-1472** diukur terjemahan-saja (D-7540) + teks-utuh per ayat dengan skrip `d1472-ulang-15-31-35.py`; direkam apa adanya, tidak diputuskan sendiri bila ada kegagalan.
10. **D-1503** cek paralelisme ayat-utuh (`paralel-15-31-35.py`); angka skrip sama dengan angka resmi R-QS14-07 (98/773; 97/772) — tidak ada selisih (D-20954, §8).
11. Perintah verifikasi aman exit code (`grep -c ... || true`, `diff ... || true`); nilai dari hitungan/output, bukan exit code.

**Angka awal rentang ini (dari tugas koordinator):** D-20921, P1927, Q805, saksi 1394, waqf 2.394, token lab 33.488, akar 997 (987 T, 10 D), Juz 14 berjalan 0 (Juz 13 FINAL 2.613), Bimas 304/1.493, D-1472 1.539/1.543 (terjemahan-saja) dan 833/844 (teks-utuh). F-334 = 95. E8 TERBUKA. D-48 KONFLIK. **D-1503 resmi 98/773 strip / 97/772 keep (SUDAH dikoreksi R-QS14-07 — jangan pakai 99/774).** QS 15 PUNYA basmalah (hanya QS 9 yang tidak); batas Juz 14/15 ada DI DALAM QS 15 — ditentukan koordinator QS 15 dari QC, jangan diasumsikan; di rentang ini kelima ayat masih Juz 14.

**Jebakan adaptasi skrip rentang ini (D-20956; pelajaran untuk pekerja berikutnya):**
- (a) `translit-15-31-35.py`: sed `14→15` TIDAK mengenai `translit-4-131-135.py` (helper bersama tetap benar) — diverifikasi dengan grep sebelum jalan.
- (b) `paralel-15-31-35.py`: docstring hasil sed membawa "QAC 83/83" (angka QS 14) — diperbaiki ke "QAC 37/37" sebelum jalan; tiga dict NTOK bawah diperbaiki ke `{31: 7, 32: 8, 33: 11, 34: 5, 35: 6}` (pelajaran D-20296(d)).
- (c) `d1472-ulang-15-31-35.py` dan `analisis-tafsir-15-31-35.py`: sed `14→15` mengenai "1472" sehingga "D-1472" menjadi "D-1572" (juga nama berkas keluaran `d1572-ulang-15-31-35.json`) — diperbaiki ke "1472" dan berkas salah nama dihapus sebelum run final; `.out`/`.json` final sudah benar. (Skrip QS 14 sendiri memuat "D-1572" dari mekanisme yang sama di rantai adaptasinya.)
- (d) `analisis-15-31-35.py`: dua f-string "lokus DRAF/nama-diri" hasil sed masih "14:" — diperbaiki ke "15:" sebelum run final.
- (e) `parse-qac-15-31-35.py`: sed pola tuple waqf kumulatif merusak baris menjadi `if p[0] in X:` — diperbaiki manual ke surah 1–14 sebelum jalan.
- (f) Bimas attempt endpoints (`quran.kemenag.go.id/api/v1/*` + site) mengembalikan **000 tanpa berkas** (sama seperti QS 14) — dicatat apa adanya, bukan dikarang.

## §3 Teks dan terjemahan

### §3.1 Arab Tanzil + transliterasi (D-20921, D-20922, D-20923, D-20924, D-20925)

Teks Arab di bawah ini disalin programatis dari berkas Tanzil (bukan ketikan tangan) dan diverifikasi SHA-256 per ayat. Transliterasi memakai bentuk QAC (SKB 1987).

| Ayat | Token | Kar Arab | Waqf | SHA-256 (Tanzil) |
|---|---|---|---|---|
| 15:31 | 7 | 56 | — (0) | `bbd28992555441b4d4c477cc6fe08d7c1c749f2dd50d15ef094ea7b71f319650` |
| 15:32 | 8 | 62 | — (0) | `bdbf42bf9d5a11efdef28404487b14603b836a32cc4db953d7f0c2cf962a1c53` |
| 15:33 | 11 | 87 | — (0) | `04bb4806d6b06b2703417914f6d0deca34095387382dee379d582924325b3b17` |
| 15:34 | 5 | 41 | — (0) | `9a4202650c3884442863a1c0aea00c57ac3070003d059ec86137c37de8dae673` |
| 15:35 | 6 | 51 | — (0) | `9e3ee712ec44a13141cd6b8173593df83cf553fcff3c505b46f5a10ee2de2f79` |
| **Total** | **37** | **297** | **0** | — |

Waqf rentang: **0** — tidak ada tanda waqf mandiri di kelima ayat. Waqf kumulatif s.d. 14:52 = 2.394 (terverifikasi programatis dari Tanzil — cocok dengan rekonsiliasi) → turunan lokal +0 = **2.394** (REKONSILIASI KOORDINATOR).

**15:31 (7 token):**
إِلَّآ إِبْلِيسَ أَبَىٰٓ أَن يَكُونَ مَعَ ٱلسَّٰجِدِينَ

Transliterasi (QAC): illā ib'līsa abā an yakūna maʿa l-sājidīna

**15:32 (8 token):**
قَالَ يَٰٓإِبْلِيسُ مَا لَكَ أَلَّا تَكُونَ مَعَ ٱلسَّٰجِدِينَ

Transliterasi (QAC): qāla yāib'līsu mā laka allā takūna maʿa l-sājidīna

**15:33 (11 token):**
قَالَ لَمْ أَكُن لِّأَسْجُدَ لِبَشَرٍ خَلَقْتَهُۥ مِن صَلْصَٰلٍ مِّنْ حَمَإٍ مَّسْنُونٍ

Transliterasi (QAC): qāla lam akun li-asjuda libasharin khalaqtahu min ṣalṣālin min ḥama-in masnūnin

**15:34 (5 token):**
قَالَ فَٱخْرُجْ مِنْهَا فَإِنَّكَ رَجِيمٌ

Transliterasi (QAC): qāla fa-ukh'ruj min'hā fa-innaka rajīmun

**15:35 (6 token):**
وَإِنَّ عَلَيْكَ ٱللَّعْنَةَ إِلَىٰ يَوْمِ ٱلدِّينِ

Transliterasi (QAC): wa-inna ʿalayka l-laʿnata ilā yawmi l-dīni

**Baseline QS 15 (D-20921):** raw split total QS 15 = 668; tanda waqf standalone 9; basmalah 4 kata (15:1). 668 − 9 − 4 = **655 token harapan** (hitungan programatis atas Tanzil; konfirmasi QAC per-ayat penuh se-surah adalah pekerjaan koordinator QS 15 — rentang ini sendiri 37/37 cocok dengan QC dan QAC).

**Selisih skrip-vs-QAC (D-20923): 9 selisih** dihitung programatis (perbandingan baris transliterasi `translit-15-31-35.out` dengan bentuk pertama `tokenline` tiap baris `morph-rows-15-31-35.json`). Dossier memakai bentuk QAC. Daftar lengkap (skrip → QAC):
- 15:31 (2): 31:2 `iblīsa` → `ib'līsa`; 31:7 `lsājidīna` → `l-sājidīna`.
- 15:32 (2): 32:2 `yāiblīsu` → `yāib'līsu`; 32:8 `lsājidīna` → `l-sājidīna`.
- 15:33 (1): 33:10 `ḥamaʾin` → `ḥama-in`.
- 15:34 (2): 34:2 `fa-khruj` → `fa-ukh'ruj`; 34:3 `minhā` → `min'hā`.
- 15:35 (2): 35:3 `llaʿnata` → `l-laʿnata`; 35:6 `ldīni` → `l-dīni`.
- Pola selisih: (i) skrip menulis hamzah sebagai ʾ (U+02BE) sedangkan QAC memakai apostrof lurus (') (`iblīsa` → `ib'līsa`, `yāiblīsu` → `yāib'līsu`, `ḥamaʾin` → `ḥama-in`, `fa-khruj` → `fa-ukh'ruj` dengan hamzah awal bentuk IV, `minhā` → `min'hā`); (ii) skrip menggabung prefiks l- (`lsājidīna`, `llaʿnata`, `ldīni`) sedangkan QAC memakai tanda hubung (`l-sājidīna`, `l-laʿnata`, `l-dīni`).

**Codepoint rentang (D-20925; dari `analisis-15-31-35.out`):** syaddah 11, dagger-alif 6, waslah 5, maddah 3, sukun 14, kasratan 4, dammatan 1, U+06E5 1; fathatan 0, U+06DF 0, U+06E6 0, U+0621 0, U+06E2 0, U+06ED 0, U+0654 0, tatweel 0, U+06E0 0, U+06E7 0. Per ayat:
- 15:31: syaddah 2, maddah 2, sukun 1, dagger-alif 2, waslah 1.
- 15:32: dagger-alif 2, maddah 1, sukun 1, syaddah 2, waslah 1.
- 15:33: sukun 6, syaddah 3, kasratan 4, U+06E5 1, dagger-alif 1.
- 15:34: waslah 1, sukun 3, syaddah 1, dammatan 1.
- 15:35: syaddah 3, sukun 3, waslah 2, dagger-alif 1.
- Codepoint baru vs Surah 2: **[] (tidak ada)**.
- Tanzil rentang ini **tanpa tatweel** (0 lokus) — sama seperti QS 14.
- Catatan: U+06E5 ×1 di 15:33:6 *khalaqtahu* (ۥ, waw kecil sesudah hāʾ).

### §3.2 Bimas (D-20926; P1927)

**GAGAL — direkam buktinya, bukan dikarang.** Fetch `fetch-15-31-35-web.py`:
- Bimas web-api: **403**, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — **identik** dengan rentang QS 14 (berkas `bimas-15-31-35-webapi-verses.json`, `bimas-15-31-35-webapi-quran.json`; isi `{"code":403,"message":"Forbidden"}`).
- Bimas attempt/site (`quran.kemenag.go.id/api/v1/ayat/15/31`, `/api/v1/quran/15/31`, `/quran/15/31`): **000, tanpa berkas** (curl gagal koneksi; tidak ada berkas yang tertulis) — sama seperti QS 14.
- Konsekuensi: terjemahan Kemenag 2019 tidak dapat diukur dari sumber resmi; §3.5 berstatus **DRAF** dan memakai teks R33 dari Quran.com (tr33) yang disilang pra-2019 (AQC id.indonesian). Bimas kumulatif tetap 304 gagal / 1.493 ayat (tidak bertambah angka baru; rentang ini 5 ayat gagal — REKONSILIASI KOORDINATOR).

### §3.3 Bayna.co (D-20927)

**MATI — 404**, 5.419 byte, md5 `fd3fe0b0a3afba66fc75e5d95dbddbda` (berkas `bayna-15-31-35.html`; halaman `404: Not Found`). Tidak dapat dipakai sebagai silang morfologi QAC untuk rentang ini.

### §3.4 Saheeh International (D-20928)

Teks dari Quran.com tr20 (berkas `qc-15-31-35/qc-15-*.json`). Mentah 87 / 98 / 101 / 94 / 63 = **443 kar**; bersih sesudah strip `<sup>` 58 / 98 / 101 / 65 / 63 = **385 kar**. `<sup>` 2: 15:31 ×1 (fn 196591), 15:34 ×1 (fn 196592). Teks bersih per ayat:

- **15:31:** "Except Iblees; he refused to be with those who prostrated."
- **15:32:** "[Allāh] said, "O Iblees, what is [the matter] with you that you are not with those who prostrate?""
- **15:33:** "He said, "Never would I prostrate to a human whom You created out of clay from an altered black mud.""
- **15:34:** "[Allāh] said, "Then depart from it, for indeed, you are expelled."
- **15:35:** "And indeed, upon you is the curse until the Day of Recompense.""

### §3.5 Kemenag 2019 (D-20929, D-20930, D-20931, D-20932, D-20933; P1927)

**Status: DRAF** — sumber resmi (Bimas) gagal (§3.2). Teks R33 dari Quran.com tr33; pra-2019 dari AQC id.indonesian (`aqc-id-15-*.json`).

| Ayat | R33 (kar) | Pra-2019 (kar) | Rasio difflib R33 vs pra | Tanda akhir R33 | Tanda akhir pra |
|---|---|---|---|---|---|
| 15:31 | 74 | 68 | 0,9437 | sujud itu. | sujud itu. (sama) |
| 15:32 | 90 | 102 | 0,7812 | bersama mereka?" | sujud itu?" (**BEDA**) |
| 15:33 | 163 | 172 | 0,8896 | diberi bentuk." | diberi bentuk" (**BEDA**) |
| 15:34 | 95 | 74 | 0,8639 | terkutuk, | terkutuk, (sama) |
| 15:35 | 65 | 65 | 0,9692 | Kiamat." | kiamat". (**BEDA**) |
| **Total** | **487** | **481** | — | — | — |

`<sup>` R33: 0 di kelima ayat. R33 bersih = R33 mentah.

**Perbedaan pokok R33 vs pra-2019 per ayat (D-20931):**
- **15:31 (0,9437):** R33 "Iblis" vs pra "iblis" (kapital); pra mengandung salah ketik "besama-sama" (untuk "bersama-sama") — anomali teks pra, dicatat apa adanya; R33 "ikut bersama-sama para (malaikat)" vs pra "ikut besama-sama (malaikat)".
- **15:32 (0,7812 — rasio terendah):** R33 "Dia (Allah) berfirman" vs pra "Allah berfirman:"; R33 "Wahai Iblis!" vs pra "Hai iblis,"; R33 "(tidak ikut) sujud bersama mereka?" vs pra "tidak (ikut sujud) bersama-sama mereka yang sujud itu?".
- **15:33 (0,8896):** R33 "Ia (Iblis) berkata" vs pra "Berkata Iblis:"; R33 "dari tanah liat kering dari lumpur hitam" vs pra "dari tanah liat kering (yang berasal) dari lumpur hitam"; R33 berakhir "bentuk.\"" vs pra "bentuk\"" (tanpa titik).
- **15:34 (0,8639):** R33 "Dia (Allah) berfirman, \"(Kalau begitu) keluarlah dari surga" vs pra "Allah berfirman: \"Keluarlah dari surga"; **kedua versi berakhir koma** — kalimat berlanjut ke 15:35 (Q808).
- **15:35 (0,9692):** R33 "sampai hari Kiamat.\"" vs pra "sampai hari kiamat\"."; hanya beda kapital + titik.

### §3.6 QC v4 dan AQC (D-20934, D-20935, D-20936, D-20937)

**QC v4 (D-20934):** kata murni **COCOK 5/5** (words 7/8/11/5/6 = NTOK); strict 2/5 (hanya 15:34, 15:35 True; 15:31, 15:32, 15:33 False — semata-mata tatweel); **5/5 sesudah strip tatweel**. Tatweel QC 4 vs Tanzil 0 — tambahan QC: 15:31 kata 7 *l-sājidīna*; 15:32 kata 2 *yāib'līsu*, kata 8 *l-sājidīna*; 15:33 kata 8 *ṣalṣālin* (QC memakai tatweel; Tanzil tidak).

**AQC (D-20935):** U+06ED 1 vs 0 (15:34 *rajīmun*ۭ); U+06E2 3 vs 0 (15:33 kata 8 *ṣalṣālin*ۢ, kata 10 *ḥama-in*ۢ, kata 11 *masnūnin*ۢ); U+06E6 0 vs 0; tatweel 0 vs 0; U+0621 0 vs 0; U+0654 0 vs 0; U+06DF 0 vs 0; U+06E0 0 vs 0. Strip-06ED: 4/5 (hanya 15:33 False — karena U+06E2 tersisa). Strip-06ED+06E2: 5/5 T. Strip-06ED+06E2+tatweel: 5/5 T. **normBOTH 5/5.**

**D-5839/D-6039 TIDAK HIDUP di rentang ini (D-20936):** U+0621 0× di Tanzil maupun AQC di kelima ayat — tidak ada lokus yang memakai U+0621, sehingga normalisasi U+0621→U+0654 tidak relevan di sini.

**DIVERGENSI: 0 lokus.** Residu pasca-strip (06ED+06E2+tatweel) kosong di kelima ayat; pasca-norm-per-lokus == TNZ strip: True 5/5.

**Batas mushaf (D-20937; QC + AQC sepakat 5/5):** halaman 263 (15:31) → 264 (15:32–35); rukuk 220; hizb 27; rubʿ 105; Juz 14 (kelima ayat). (۞ penanda rubʿ ada di 15:49, di luar rentang ini.) Batas 15:30 (dibaca langsung dari API QC/AQC, tanpa berkas): halaman 263, rukuk 220, rubʿ 105, Juz 14 — jadi **tidak ada pergantian batas di 15:31**; pergantian halaman terjadi di 15:32. **Batas Juz 14/15 belum tercapai di rentang ini** — kelima ayat masih Juz 14; koordinator yang menentukan dari data QC.

## §4 Morfologi

### §4.1 Ringkasan (D-20938, D-20945)

| Ayat | Berkonten (T/D) | Fungsi | PN | V | N | Kelas fungsi |
|---|---|---|---|---|---|---|
| 15:31 | 4 (3/0 + 1 nama diri) | 3 | 1 | 2 | 1 | RES 1, SUB 1, LOC 1 |
| 15:32 | 4 (3/0 + 1 nama diri) | 4 | 1 | 2 | 1 | REL 1, P 1, SUB 1, LOC 1 |
| 15:33 | 8 (8/0) | 3 | 0 | 4 | 4 | NEG 1, P 2 |
| 15:34 | 3 (3/0) | 2 | 0 | 2 | 1 | P 1, REM 1 |
| 15:35 | 3 (3/0) | 3 | 0 | 0 | 3 | CONJ 1, P 2 |
| **Total** | **22 (20/0 + 2 nama diri)** | **15** | **2** | **10** | **10** | RES 1, SUB 2, LOC 2, REL 1, P 6, NEG 1, REM 1, CONJ 1 |

Nama diri: **2** — 15:31:2 *ib'līsa* dan 15:32:2 *yāib'līsu* (keduanya PN tanpa akar QAC; R-QS11-11). Mismatch fungsi-vs-akar [] dan kata-vs-tokenline [] (dari `analisis-15-31-35.out`).

### §4.2 Akar baru (D-20939, D-20940)

**Akar berbeda 14; lema berbeda 15.** Akar berlema ganda 1: s-j-d (*sajada*, *sājid*).

**Akar baru: 0.** Kedua akar yang sempat diduga baru — ṣ-l-ṣ-l (15:33:8 *ṣalṣālin*, lema *ṣalṣāl*) dan ḥ-m-ʾ (15:33:10 *ḥama-in*, lema *ḥamaʾ*) — ternyata sudah teratestasi LEBIH AWAL di rentang paralel 15:26–30: lokus pertama **15:26:5 *ṣalṣālin*** dan **15:26:7 *ḥama-in*** (`morph-table-15-26-30.json`; juga 15:28:9 dan 15:28:11). Kronologi: run `analisis-15-31-35.py` pertama selesai 18:08 (morph-table ditulis 18:08:02) dan saat itu tabel paralel belum ada, sehingga cek 0-hit memberi 2 akar baru; tabel paralel 15-26-30 mendarat 18:10:50, dan cek ulang ORDER-AWARE atas berkas terkini memberi **0 akar baru** (re-run analisis mengonfirmasi `AKAR BARU FINAL: []`; morph-table rentang ini tidak berubah). Aturan urutan ayat yang menang (K1 QS 12, K4 QS 14): lokus 15:26 menang atas 15:33. Lokus rentang ini (15:33:8, 15:33:10) adalah atestasi lanjutan, keduanya TERVALIDASI. Turunan lokal: akar lab **997 tetap** (tidak +2 — klaim +2 menjadi milik rentang paralel 15:26–30; REKONSILIASI KOORDINATOR).

### §4.3 Lokus DRAF (D-20941)

**0 lokus DRAF.** Tidak ada lokus DRAF di rentang ini — semua akar/lema berkonten TERVALIDASI, dan kedua nama diri berstatus 'nama diri' (bukan DRAF).

### §4.4 Saksi ẓarf (D-20942)

**Saksi ẓarf baru: 0. Saksi 1394–1403 semuanya tidak terpakai** (dicatat sebagai tidak terpakai; saksi bebas berikutnya tetap 1394 — §9.3).

- **15:31:6 *maʿa*** (LOC, tanpa akar QAC, tanpa lema) **BUKAN saksi** — T murni fungsi tanpa akar (kriteria R-QS7-10/11/12). Preseden *maʿa* LOC fungsi puluhan kali (mis. 11:42:18, 9:119:7, 4:146:11). Q806: apakah LOC tanpa akar tetap bukan saksi bila R-QS8-08 menomori ẓarf-makan bergenitif? — R-QS8-08 hanya menomori yang berakar (baynikum, ʿindi, ʿindika); *maʿa* tanpa akar tidak masuk.
- **15:32:7 *maʿa*** — sama, BUKAN saksi.
- **15:35:5 *yawmi*** (N, lema *yawm*, y-w-m TERVALIDASI) **BUKAN saksi** per R-QS9-02 (yawm/dūn N BUKAN saksi).

### §4.5 Lema tanpa preseden (D-20943)

**Lema tanpa preseden QS 3–4: 7** — *abā, bashar, laʿnah, masnūn, rajīm, ḥamaʾ, ṣalṣāl*.

**Benar-benar baru vs QS 3–14: 4** — *masnūn* (15:33:11), *rajīm* (15:34:5), *ḥamaʾ* (15:33:10), *ṣalṣāl* (15:33:8). **TETAPI vs QS 3–15 (termasuk paralel): 0** — keempatnya sudah teratestasi di rentang paralel QS 15 (*rajīm* di 15:17:5; *ṣalṣāl*, *ḥamaʾ*, *masnūn* di 15:26/15:28). Jadi keempat lema ini baru bagi QS 3–14, bukan baru bagi lab setelah paralel QS 15 diperhitungkan (cek ulang atas berkas terkini; D-20957).

### §4.6 Keputusan kelas (D-20944)

Keputusan kelas penting beserta preseden (dipakai tag pertama QAC bila terbelah; yang terbelah dijadikan Q):

- **15:31:1 *illā* RES** — fungsi; preseden 160× RES fungsi (mis. 10:3:20).
- **15:31:2 *ib'līsa* PN nama diri** — tanpa akar QAC (R-QS11-11); Iblis belum pernah muncul di morph-table lab (0 hit).
- **15:31:3 *abā* V, lema *abā*** — preseden *abā* T 2× (9:32:7 *wayabā*).
- **15:31:5 *yakūna* V, lema *kāna*** — preseden *kāna* T 457×.
- **15:31:6 *maʿa* LOC fungsi** — tanpa akar/lema; preseden puluhan kali (Q806).
- **15:31:7 *l-sājidīna* N, lema *sājid*** — preseden *sājid* T 7× (12:4:15).
- **15:32:2 *yāib'līsu* PN nama diri** — VOC+PN tanpa akar QAC (R-QS11-11); preseden *yānūḥu* nama diri (11:32:2, 11:46:2, 11:48:2) dan *yāshuʿaybu* nama diri (11:86:2) — TETAPI preseden terbelah: *yāib'rāhīmu* 'fungsi' (11:76:1) dan *yālūṭu* 'fungsi' (11:81:2) (Q805).
- **15:32:4 *laka* P** — P+PRON → fungsi.
- **15:32:5 *allā* SUB** — tag pertama QAC; preseden *allā* SUB fungsi (9:92:20, 9:97:6).
- **15:33:3 *akun* V, lema *kāna*** — bentuk jussive; *kāna* T 457×.
- **15:33:4 *li-asjuda* V, lema *sajada*** — PRP+V → konten; preseden *sajada* T 6×.
- **15:33:5 *libasharin* N, lema *bashar*** — P+N → konten; preseden *bashar* T 6×.
- **15:33:6 *khalaqtahu* V, lema *khalaqa*** — preseden *khalaqa* T 30×.
- **15:33:8 *ṣalṣālin* N, lema *ṣalṣāl*** — akar baru ṣ-l-ṣ-l (kuadriliteral).
- **15:33:10 *ḥama-in* N, lema *ḥamaʾ*** — akar baru ḥ-m-ʾ.
- **15:33:11 *masnūnin* N, lema *masnūn*** — lema baru; akar s-n-n sudah ada (T 4×: *sunan, sinn, sunnah*).
- **15:34:2 *fa-ukh'ruj* V, lema *kharaja*** — REM+V → konten; preseden *kharaja* T 15× (12:31:15 *ukh'ruj*).
- **15:34:3 *min'hā* P** — P+PRON → fungsi (preseden 14:32:11 *bihi*).
- **15:34:4 *fa-innaka* REM** — fungsi; preseden *fa-innaka* REM fungsi (10:106:13).
- **15:34:5 *rajīmun* N, lema *rajīm*** — lema baru; akar r-j-m sudah ada (T 1×: 11:91:14 *larajamnāka*, lema *rajama*).
- **15:35:1 *wa-inna* CONJ** — tag pertama QAC; preseden *wa-inna* CONJ fungsi (9:49:12).
- **15:35:2 *ʿalayka* P** — P+PRON → fungsi.
- **15:35:3 *l-laʿnata* N, lema *laʿnah*** — preseden *laʿnah* T 5×.
- **15:35:5 *yawmi* N, lema *yawm*** — BUKAN saksi (R-QS9-02).
- **15:35:6 *l-dīni* N, lema *dīn*** — preseden *dīn* T 31×.

### §4.7 Tabel morfologi per lokus

Sumber: `morph-table-15-31-35.json` (37 baris {v, i, kata, lema, akar, kelas, status}). Format ringkas per ayat: `i. kata — lema — akar — kelas — status`. Status: T = TERVALIDASI, D = DRAF, F = fungsi, ND = nama diri.

**15:31 (7):** 1. illā — — — RES — F · 2. ib'līsa — — — PN — ND · 3. abā — abā — ʾ-b-y — V — T · 4. an — — — SUB — F · 5. yakūna — kāna — k-w-n — V — T · 6. maʿa — — — LOC — F · 7. l-sājidīna — sājid — s-j-d — N — T

**15:32 (8):** 1. qāla — qāla — q-w-l — V — T · 2. yāib'līsu — — — PN — ND · 3. mā — — — REL — F · 4. laka — — — P — F · 5. allā — — — SUB — F · 6. takūna — kāna — k-w-n — V — T · 7. maʿa — — — LOC — F · 8. l-sājidīna — sājid — s-j-d — N — T

**15:33 (11):** 1. qāla — qāla — q-w-l — V — T · 2. lam — — — NEG — F · 3. akun — kāna — k-w-n — V — T · 4. li-asjuda — sajada — s-j-d — V — T · 5. libasharin — bashar — b-sh-r — N — T · 6. khalaqtahu — khalaqa — kh-l-q — V — T · 7. min — — — P — F · 8. ṣalṣālin — ṣalṣāl — ṣ-l-ṣ-l — N — T · 9. min — — — P — F · 10. ḥama-in — ḥamaʾ — ḥ-m-ʾ — N — T · 11. masnūnin — masnūn — s-n-n — N — T

**15:34 (5):** 1. qāla — qāla — q-w-l — V — T · 2. fa-ukh'ruj — kharaja — kh-r-j — V — T · 3. min'hā — — — P — F · 4. fa-innaka — — — REM — F · 5. rajīmun — rajīm — r-j-m — N — T

**15:35 (6):** 1. wa-inna — — — CONJ — F · 2. ʿalayka — — — P — F · 3. l-laʿnata — laʿnah — l-ʿ-n — N — T · 4. ilā — — — P — F · 5. yawmi — yawm — y-w-m — N — T · 6. l-dīni — dīn — d-y-n — N — T

## §5 Perbandingan tafsir

Teks penuh keenam kolom surahquran ada di `teks-tafsir-15-31-35.txt`. **Duplikat tafsir: ADA — blok gabungan per pasal, bukan kesalahan salin** (cek pairwise SHA-256 per kolom; D-20957): Tahlili 15:31 = 15:32 = 15:33 (SHA `c253a963f46c6b82`, 3.397 kar) dan Tahlili 15:34 = 15:35 (SHA `fd1b66dc1ed5de70`, 1.083 kar); Wajiz 15:34 = 15:35 (SHA `6cee1598128959dd`, 339 kar). Surahquran menyajikan satu blok tafsir untuk satu pasal, bukan satu blok per ayat — blok A membahas penciptaan Adam dan penolakan Iblis (materi 15:28–33), blok B membahas pengusiran dan laknat (materi 15:34–35, plus rujukan ke depan ke permohonan penangguhan Iblis di 15:36). Total per-ayat di §1 dijumlahkan apa adanya; total **unik** dicatat di §1 dan §5.3–§5.4. Pemeriksaan geser blok Tahlili: **TIDAK ADA geser** (isi sesuai pasal: 31–33 penciptaan Adam/perintah sujud/penolakan Iblis; 34–35 pengusiran/laknat). Pemeriksaan bleed kolom Shihab/Muntakhab: **TIDAK ADA bleed** (isi sesuai ayat masing-masing). Tahlili: **2 rujukan bernomor unik** (D-20955) + **0 label nama-surah tanpa nomor** + **1 kutipan ﴿﴾** (7:13 di blok B; kutipan Arab 2:30 di blok A tanpa tanda ﴿﴾); karakter Arab unik 318 (223 blok A + 95 blok B; jumlah per-ayat 859).

### §5.1 Hamka (D-20946; P1928)

**KOSONG — Hamka TIDAK ADA untuk QS 15.** `hamka02.txt` berakhir di penutup QS 4. Bukti posisi tag (semua < akhir QS 4, RAW 2398060): '(pangkal ayat 31)' 1× pos 1291590; '(pangkal ayat 32)' 1× pos 163783; '(pangkal ayat 33)' 1× pos 1321303; '(pangkal ayat 34)' 0×; '(pangkal ayat 35)' 2× pos 174939, 1355628; '(ujung ayat 31)' 1×; '(ujung ayat 32)' 1×; '(ujung ayat 33)' 0×; '(ujung ayat 34)' 1×; '(ujung ayat 35)' 2×; '(ayat 31).' 1×; '(ayat 32).' 0×; '(ayat 33).' 1×; '(ayat 34).' 1×; '(ayat 35).' 0×; 'Surat Ibrahim (Ayat' 0×; 'Ibrahim' sesudah RAW 2398060: 0. Kartu kosong — **tidak diisi dari tafsir lain**.

### §5.2 Mishbah (D-20947; P1929)

**KOSONG — Mishbah TIDAK ADA untuk QS 15.** `mishbah2.txt` berakhir di tengah AYAT 153 QS 4. Bukti posisi tag (semua < akhir QS 4): 'AYAT 31' 2× pos 179125, 915717; 'AYAT 32' 2× pos 187952, 918695; 'AYAT 33' 3× pos 192422, 192442, 929229; 'AYAT 34' 0×; 'AYAT 35' 1× pos 196220. Kartu kosong — **tidak diisi dari tafsir lain**. **F-334 tetap 95, tidak terukur** (konsekuensi langsung: perbandingan tiga sumber Hamka/Mishbah/Kemenag tidak dapat dilakukan untuk QS 15).

### §5.3 Tahlili (D-20948)

Total per-ayat 12.357 kar / 1.665 kata (mentah); **unik 4.480 kar / 606 kata** (blok A 3.397/453 + blok B 1.083/153) — MURNI sesudah 15:32, 15:33, dan 15:35 dikosongkan (DIPUTUSKAN pengguna 2026-12-10, R-QS15-02); Arab unik 318 kar; rujukan bernomor unik 2 (D-20955).

- **Blok A — 15:31, 15:32, 15:33 (3.397 kar / 453 kata, teks yang sama untuk ketiga ayat):** Allah memerintahkan Nabi Muhammad mengingatkan umatnya: Allah memberitahu para malaikat maksud-Nya menciptakan Adam dari tanah kering dari lumpur hitam; bila bentuknya disempurnakan, ditiupkan roh ciptaan-Nya dan malaikat serta Iblis diperintah sujud sebagai penghormatan. Malaikat patuh dan khidmat, kecuali Iblis — ia enggan karena merasa lebih tinggi derajatnya (ia dari api, Adam dari tanah). Kebanyakan ahli tafsir: peristiwa ini menggambarkan watak tiga macam makhluk — malaikat selalu tunduk dan patuh, dijadikan pengawal dan pengatur bumi dengan izin Allah serta diperintah tunduk kepada Adam dan keturunannya; manusia terdiri dari unsur jasmani dan rohani, sehingga dengan ilmu yang dianugerahkan Allah ia dapat memanfaatkan bumi seluruhnya (air, udara, barang tambang, tumbuh-tumbuhan, binatang ternak, garis edar planet, listrik, atom). Kelebihan manusia atas malaikat dan setan dipahami dari jawaban Allah kepada malaikat waktu Adam akan diciptakan — kutipan Arab + terjemahan **2:30** (tanpa tanda ﴿﴾): "Aku hendak menjadikan khalifah di bumi..." / "Sungguh, Aku mengetahui apa yang tidak kamu ketahui." (al-Baqarah/2: 30). Keingkaran Iblis menunjukkan kebodohan dan kefasikannya karena 4 alasan: (1) menentang perintah Tuhannya; (2) alasan-alasannya sangat lemah; (3) tidak mau mengikuti perintah dengan mengatakan ia lebih baik dari Adam; (4) alasan "lebih baik" itu pendapatnya sendiri tanpa alasan yang dapat diterima akal. — Tahlili 15:32 dan 15:33 DIKOSONGKAN (duplikat byte-identik 15:31) — DIPUTUSKAN pengguna 2026-12-10 (R-QS15-02); isi tersimpan di 15:31.
- **Blok B — 15:34, 15:35 (1.083 kar / 153 kata, teks yang sama untuk kedua ayat):** Allah menjawab keingkaran Iblis dengan memerintahkannya keluar dari surga atau dari golongan malaikat; Iblis jauh dari rahmat Allah, dikenai hukuman, dan terus mendapat kutukan sampai hari pembalasan. Dalam firman lain, Iblis diusir dari surga karena menyombongkan diri dan termasuk orang-orang hina — kutipan **﴿7:13﴾** (al-A‘rāf/7: 13): "Maka turunlah kamu darinya (surga); karena kamu tidak sepatutnya menyombongkan diri di dalamnya. Keluarlah! Sesungguhnya kamu termasuk makhluk yang hina." Setelah mendengar keputusan itu, Iblis menyatakan menerima hukuman, tetapi mohon umurnya dipanjangkan sampai hari manusia dibangkitkan dari kubur — permohonan itu dikabulkan Allah dan ia hidup terus sampai akhir zaman hingga tiupan sangkakala. **Catatan:** permohonan penangguhan ini adalah materi 15:36, bukan 15:34–35 — blok B merujuk ke depan (D-20957). — Tahlili 15:35 DIKOSONGKAN (duplikat byte-identik 15:34) — DIPUTUSKAN pengguna 2026-12-10 (R-QS15-02); isi tersimpan di 15:34.

### §5.4 Wajiz (D-20948)

Total per-ayat 1.382 kar / 200 kata (mentah); **unik 1.043 kar / 153 kata** (81 + 276 + 347 + 339) — MURNI sesudah Wajiz 15:35 dikosongkan (DIPUTUSKAN pengguna 2026-12-10, R-QS15-02).

- **15:31 (81 kar / 12 kata):** Kecuali Iblis; ia enggan ikut bersujud bersama-sama para malaikat yang sujud itu.
- **15:32 (276 kar / 40 kata):** Melihat keengganan dan pembangkangan Iblis untuk bersujud kepada Nabi Adam meski mendapat perintah langsung dari Allah, Dia berfirman, "Wahai Iblis, apa sebabnya kamu tidak mau ikut sujud bersama mereka, yakni para malaikat yang sujud dengan penuh kepatuhan dan ketaatan itu?"
- **15:33 (347 kar / 54 kata):** Mendapat pertanyaan demikian dari Allah, ia (Iblis) berkata dengan pongah, "Aku sekali-kali tidak akan pernah sujud kepada manusia yang Engkau telah menciptakannya dari tanah liat kering yang berasal dari lumpur hitam yang diberi bentuk." Aku lebih mulia daripadanya karena Engkau telah menciptakan aku dari api. (Lihat: Surah al-A’raf /7: 12)
- **15:34 (339 kar / 47 kata):** Mendengar jawaban Iblis yang bernada angkuh, Dia (Allah) berfirman, "Kalau begitu keluarlah dari surga, wahai Iblis, karena sesungguhnya kamu 
- **15:35 (0 kar) — DIKOSONGKAN (DIPUTUSKAN pengguna 2026-12-10, R-QS15-02):** duplikat byte-identik Wajiz 15:34; isi tersimpan di 15:34.terkutuk. Engkau tidak pantas menerima rahmat-Ku, apalagi tinggal di surga-Ku. Dan sesungguhnya kutukan itu, yakni keterjauhan engkau dari rahmat-Ku, tetap menimpamu di dunia sampai hari Kiamat." — Blok gabungan yang mencakup materi kedua ayat sekaligus.

### §5.5 Jalalayn (D-20948)

Total 779 kar / 132 kata.

- **15:31 (159 kar / 29 kata):** "(Kecuali iblis) dia adalah biangnya jin yang dahulu hidup di antara para malaikat (ia enggan) menolak untuk (ikut bersama-sama malaikat yang sujud itu.)"
- **15:32 (194 kar / 36 kata):** "(Allah berfirman) Maha Tinggi Allah ("Hai iblis! Apa sebabnya kamu) apa yang menyebabkan kamu enggan (tidak mau) huruf laa adalah zaidah (ikut sujud bersama-sama mereka yang sujud itu?")"
- **15:33 (210 kar / 34 kata):** "(Berkata iblis, "Aku sekali-kali tidak akan sujud) tidak layak bagiku untuk sujud (kepada manusia yang Engkau telah menciptakannya dari tanah liat kering yang berasal dari lumpur hitam yang diberi bentuk.")"
- **15:34 (126 kar / 19 kata):** "(Allah berfirman, "Keluarlah dari surga) menurut suatu pendapat dari langit (karena sesungguhnya kamu terkutuk.") terusir."
- **15:35 (90 kar / 14 kata):** "(Dan sesungguhnya kutukan itu tetap menimpamu sampai hari kiamat) sampai hari pembalasan."

### §5.6 Mokhtasar (D-20948)

Total 619 kar / 92 kata.

- **15:31 (144 kar / 25 kata):** Kecuali Iblis — yang saat itu bersama para Malaikat dan ia bukan salah satu dari mereka — menolak untuk sujud kepada Adam bersama para Malaikat.
- **15:32 (184 kar / 26 kata):** Allah berfirman kepada Iblis setelah ia menolak untuk sujud kepada Adam, "Apa yang membuatmu menolak untuk sujud bersama malaikat-malaikat yang telah sujud melaksanakan perintah-Ku?"
- **15:33 (145 kar / 22 kata):** Iblis menjawab dengan menyombongkan diri, "Tidak sepantasnya aku sujud kepada manusia yang Engkau ciptakan dari tanah kering hitam dan berbau."
- **15:34 (88 kar / 12 kata):** Allah berfirman kepada Iblis, "Keluarlah kamu dari Surga! Sesungguhnya kamu itu terusir."
- **15:35 (58 kar / 7 kata):** "Sesungguhnya atasmu laknat dan pengusiran dari rahmat-Ku."

### §5.7 Shihab / Muntakhab (D-1472) (D-20950; P1930)

**D-1472: 5/5 strong terjemahan-saja DAN 5/5 teks-utuh** (baru dan D-7237 sama; skrip `d1472-ulang-15-31-35.py`). "( 1)" 0× di kelima ayat — teks utuh = terjemahan. Turunan lokal kumulatif: terjemahan-saja 1.539/1.543 → **1.544/1.548** bila diterima; teks-utuh 833/844 → **838/849** bila diterima (REKONSILIASI KOORDINATOR).

Shihab total 776 kar / 114 kata; Muntakhab total 784 kar / 114 kata — **Muntakhab +1/+2 kar per ayat** (perbedaan hanya tanda penutup: 15:31 +1 ".", 15:32 +2 "?\"", 15:33 +2 ".\"", 15:34 +1 ".", 15:35 +2 ".\"").

**Bernada tafsir/parafrasa (P1930, lanjutan pola QS 10–14):** rasio Shihab/R33-bersih per ayat: 120/74 = 1,62; 132/90 = 1,47; 161/163 = 0,99; 164/95 = 1,73; 199/65 = 3,06. Isi per ayat:
- **15:31:** Tetapi Iblîs tidak mau bersujud dan merasa sombong. Ia tidak mau bersama-sama malaikat yang tunduk kepada perintah Allah.
- **15:32:** Saat itu Allah berfirman, "Wahai Iblîs, apa yang mendorongmu melanggar perintah-Ku dan tidak mau bersama mereka yang patuh dan sujud?"
- **15:33:** Iblîs menjawab, "Tak pantas aku bersujud kepada manusia yang Engkau ciptakan dari tanah kering yang dapat bersuara ketika diketuk dan dapat berubah-ubah warnanya."
- **15:34:** Allah berkata, "Kalau kamu membangkang dan tidak mau mematuhi-Ku, keluarlah dari surga ini. Kamu terusir dari naungan kasih sayang-Ku dan dari tempat yang terhormat."
- **15:35:** "Aku telah memutuskan untuk mengusirmu dari kasih sayang dan kemuliaan-Ku sampai hari kiamat, hari perhitungan dan pembalasan. Pada hari itu, kamu dan siapa saja yang mengikutimu akan memperoleh siksa." — **Rasio 3,06** (Shihab 199 kar vs R33 65 kar): Shihab menambahkan keputusan pengusiran dan ancaman siksa bagi pengikut Iblis, materi yang melampaui ayat 15:35 sendiri.

### §5.8 Asbab nuzul (D-20951; P1932)

**0 kandidat.** Satu-satunya hit pola asbab adalah 'sebab' dalam pertanyaan ayat itu sendiri — "apa sebabnya kamu tidak mau ikut sujud..." (Wajiz 15:32, Jalalayn 15:32, Qurano 15:32) — bukan sebab turun ayat. 'diturunkan' 0× di seluruh surahquran rentang ini. Tidak ada kandidat untuk diputuskan.

### §5.9 Qiraat dan E8 (D-20952, D-20953; P1931)

**Qiraat: 0 lokus DRAF.** 'qiraat' 0×, 'kiraah' 0×, 'dibaca' 0×, 'bacaan' 0×, 'membaca' 0×, 'nasakh' 0×, 'menasakh' 0× di seluruh surahquran rentang ini. Tidak ada tabel varian qiraat — sesuai standar (qiraat non-Hafs seluruhnya DRAF, tanpa tabel varian dari ingatan).

**E8 tetap TERBUKA (D-20953):** 'malaikat' muncul di rentang ini (Tahlili 9× di tiap ayat blok A, 1× di tiap ayat blok B; Jalalayn 2× di 15:31; Mokhtasar 2× di 15:31–32; Wajiz 1× di 15:31–32) — tetapi semuanya tentang malaikat yang sujud kepada Adam, **bukan** ujaran malaikat QS 3:47 (D-3105). 'Jibril' 0× di seluruh surahquran rentang ini. Tidak ada bukti baru untuk E8. (E8 = "Ujaran malaikat 3:47 tanpa tutup (D-3105) — TAHAN DRAF" per standar-korpus.md:1075.)

## §6 Temuan (T1–T13)

- **T1 — Baseline QS 15 dihitung 655.** 668 − 9 waqf − 4 basmalah = 655 token harapan (hitungan programatis Tanzil; konfirmasi QAC penuh se-surah pekerjaan koordinator). Rentang ini 37 token.
- **T2 — Waqf 0; tidak ada ۞ di rentang ini.** Halaman 263→264 di 15:32; rukuk 220, hizb 27, rubʿ 105, Juz 14 (D-20937).
- **T3 — Akar baru 0 (koreksi ORDER-AWARE).** ṣ-l-ṣ-l dan ḥ-m-ʾ pertama kali teratestasi di 15:26:5 dan 15:26:7 (rentang paralel 15-26-30), bukan di 15:33:8/15:33:10; lab 997 tetap (D-20940; §9.4(d)).
- **T4 — 0 lokus DRAF + 2 nama diri.** Nama diri Iblis 15:31:2 dan 15:32:2 (D-20941).
- **T5 — Saksi 0; *maʿa* (15:31:6, 15:32:7) BUKAN saksi.** LOC tanpa akar QAC → fungsi; *yawmi* (15:35:5) BUKAN saksi (R-QS9-02) (D-20942).
- **T6 — D-5839/D-6039 TIDAK HIDUP; divergensi 0.** U+0621 0× di kedua sumber; AQC hanya berbeda U+06E2 ×3 (15:33) dan U+06ED ×1 (15:34), hilang sesudah strip; residu kosong (D-20935, D-20936).
- **T7 — QC strict 2/5 semata-mata tatweel; AQC normBOTH 5/5.** QC 5/5 sesudah strip tatweel (tatweel QC 4 vs Tanzil 0); strip-06ED 4/5, strip-06ED+06E2 5/5 (D-20934, D-20935).
- **T8 — Tahlili 2 rujukan bernomor unik + 0 label nama-surah + 1 kutipan ﴿﴾.** (al-Baqarah/2: 30) blok A, (al-A‘rāf/7: 13) blok B; kutipan Arab 2:30 tanpa ﴿﴾ (D-20955; §5).
- **T9 — Shihab/Muntakhab identik isi, +1/+2 kar per ayat.** Perbedaan hanya tanda penutup (Muntakhab memakai ".", "?\"", ".\""; Shihab tidak) (D-20950).
- **T10 — Qurano slug benar `15-al-hijr`; 15:31 IDENTIK (1,0000).** Slug langsung 200 tanpa percobaan 404 (D-20949; §7). Artefak Qurano 15:33: "al-A’raf" terbelah menjadi "al-A'ra f/7:".
- **T11 — Asbab 0 kandidat.** Hanya 'sebab' dalam pertanyaan ayat itu sendiri ("apa sebabnya kamu...") di 15:32 — bukan sabab nuzul (D-20951; P1932). **DIPUTUSKAN pengguna 2026-12-10 (R-QS15-03).**
- **T12 — R33 15:32 rasio terendah 0,7812; akhir ayat BEDA di 3 dari 5 ayat.** Sama hanya 15:31 dan 15:34; R33 dan pra-2019 15:34 sama-sama berakhir koma (kalimat berlanjut ke 15:35); pra-2019 15:31 mengandung salah ketik "besama-sama" (D-20931, D-20932).
- **T13 — Bimas gagal (403 + 000) dan Bayna.co mati (404); F-334 tetap 95.** Bukti md5 tercatat; §3.5 DRAF; Hamka/Mishbah TIDAK ADA untuk QS 15; **Tahlili/Wajiz blok gabungan** (duplikat SHA, bukan kesalahan salin); **15:34 ≡ 38:77 ayat-utuh** (D-1503, §8). **DIPUTUSKAN pengguna 2026-12-10 (R-QS15-02).** **DIPUTUSKAN pengguna 2026-12-10 (R-QS15-09).**

## §7 Qurano (D-20949; P1933)

Slug **`15-al-hijr`** — TERUKUR, **200 kelima ayat**; judul "Al-Hijr Ayat 31" s.d. "Al-Hijr Ayat 35"; masing-masing mengandung "Tafsir Ringkas" 1×. Isi terverifikasi ayat QS 15 — **tanpa BLEED, tanpa kontaminasi XML Word**. Slug langsung benar pada percobaan pertama (sama seperti QS 14).

Rasio difflib kata Qurano vs Wajiz (surahquran): 15:31 **1,0000 (IDENTIK)**, 15:32 **0,9024**, 15:33 **0,8113**, 15:34 **0,8125**, 15:35 **0,8125**. Panjang kar Qurano vs Wajiz: 81 vs 81; 278 vs 276; 345 vs 347; 341 vs 339; 341 vs 339.

Selisih kata-per-kata (Qurano vs Wajiz) — semuanya artefak tipografi Qurano, bukan perbedaan isi:
- **15:31:** tidak ada selisih (IDENTIK).
- **15:32:** '" Wahai' vs '“Wahai' (kutip lurus vs kurva); "mereka ," vs "mereka," (spasi sebelum koma); 'itu?"' vs 'itu?”'.
- **15:33:** "(Iblis)" vs "( Iblis )" (spasi kurung); '" Aku' vs '“Aku'; 'bentuk. "' vs 'bentuk.”'; "(Lihat:" vs "( Lihat:"; **"al-A'ra f/7: 12)" vs "al-A’raf /7: 12 )"** — Qurano membelah kata "al-A’raf" menjadi "al-A'ra f" (artefak pemenggalan Qurano, bukan perbedaan isi).
- **15:34:** "(Allah) berfirman ," vs "( Allah ) berfirman,"; "surga ," vs "surga,"; "itu ," vs "itu,"; 'Kiamat. "' vs 'Kiamat.”'.
- **15:35:** sama seperti 15:34 (teks Wajiz 15:34 = 15:35, teks Qurano 15:34 = 15:35) — Wajiz 15:35 DIKOSONGKAN (DIPUTUSKAN pengguna 2026-12-10, R-QS15-02); Qurano 15:35 tetap (bukan bagian putusan R-QS15-02).

## §8 Paralelisme (D-1503) (D-20954; P1934)

Skrip `paralel-15-31-35.py` (cek ayat-utuh). **Angka skrip: strip-rub 98 grup / 773 pasangan; keep-rub 97 / 772 pasangan** — sama dengan angka resmi R-QS14-07. Tidak ada selisih vs rekonsiliasi.

**TEMUAN: 15:34 ≡ 38:77 ayat-utuh (grup ukuran 2).** "qāla fa-ukh'ruj min'hā fa-innaka rajīmun" identik dengan QS 38:77 — paralel ayat-utuh antara kisah Iblis QS 15 dan QS 38 (Sad). Kelima ayat lain ukuran grup 1.

Frasa unik: **2-kata 2+1+5+0+2 = 10**; **3-kata 4+5+6+0+3 = 18**; **total 28**. Maksimal 4+ kata = masing-masing ayat itu sendiri (7/8/11/—/6 kata) — kecuali 15:34 yang TIDAK punya frasa unik 4+ kata karena seluruh ayatnya paralel dengan 38:77.

**Tautan bermakna (2–3 kata):**
- 15:31 — *illā ib'līsa* (2:34, 7:11, 15:31, 17:61, 18:50, 20:116, 38:74); *ib'līsa abā* / *illā ib'līsa abā* (2:34, 15:31, 20:116); *maʿa l-sājidīna* (15:31, 15:32).
- 15:32 — *qāla yāib'līsu* / *yāib'līsu mā* / *qāla yāib'līsu mā* (15:32, 38:75); *allā takūna* (5:71, 15:32); *maʿa l-sājidīna* (15:31, 15:32).
- 15:33 — *lam akun* (4:72, 15:33); *min ṣalṣālin* (15:26, 15:28, 15:33, 55:14); *ṣalṣālin min* / *min ḥama-in* / *ḥama-in masnūnin* / *min ṣalṣālin min* / *ṣalṣālin min ḥama-in* / *min ḥama-in masnūnin* (15:26, 15:28, 15:33) — tautan intra-surah ke penciptaan Adam.
- 15:34 — *qāla fa-ukh'ruj* / *fa-ukh'ruj min'hā* / *min'hā fa-innaka* / *fa-innaka rajīmun* dan seluruh 3-kata (15:34, 38:77) — paralel ayat-utuh QS 15 // QS 38.
- 15:35 — *wa-inna ʿalayka* / *ilā yawmi l-dīni* (15:35, 38:78); *yawmi l-dīni* (1:4, 15:35, 26:82, 37:20, 38:78, 51:12, 56:56, 82:15, 82:17, 82:18).

**Frasa umum (bukan tautan bermakna):** *an yakūna* (11 ayat); *mā laka* (2:120, 12:11, 13:37, 15:32); *laka allā* (15:32, 20:118, 41:43, 43:58); *ilā yawmi* (23 ayat).

## §9 Penutup

### §9.1 Rekap verifikasi (D-20958)

| Butir | D | Hasil |
|---|---|---|
| Teks Arab + SHA per ayat | D-20921 | SHA berkas Tanzil COCOK; SHA per ayat tercantum §3.1 |
| Token (NTOK) | D-20922 | 7/8/11/5/6 = 37; baseline QS 15 dihitung 655 |
| Transliterasi | D-20923 | Bentuk QAC; 9 selisih skrip-vs-QAC terdaftar |
| Waqf | D-20924 | 0; kumulatif lokal 2.394 |
| Codepoint | D-20925 | Total §3.1; baru vs Surah 2: [] |
| Bimas | D-20926 | 403 (34 byte, md5 tercatat) + 000 tanpa berkas — gagal |
| Bayna.co | D-20927 | 404 (5.419 byte, md5 tercatat) — mati |
| Saheeh | D-20928 | Mentah 443 kar; bersih 385 kar; sup 2 |
| R33 | D-20929 | 487 kar; sup 0 |
| Pra-2019 | D-20930 | 481 kar |
| Rasio difflib | D-20931 | 0,9437 / 0,7812 / 0,8896 / 0,8639 / 0,9692 |
| Tanda akhir ayat | D-20932 | Sama hanya 15:31, 15:34; BEDA 15:32, 15:33, 15:35 |
| §3.5 DRAF | D-20933 | DRAF (Bimas gagal) — P1927 |
| QC v4 | D-20934 | Kata murni 5/5; strict 2/5; strip-tatweel 5/5 |
| AQC | D-20935 | 06ED 1 vs 0; 06E2 3 vs 0; normBOTH 5/5 |
| D-5839/D-6039 + divergensi | D-20936 | TIDAK HIDUP (U+0621 0×); divergensi 0 |
| Batas mushaf | D-20937 | Hal. 263→264; rukuk 220; rubʿ 105; Juz 14 |
| Morfologi ringkasan | D-20938 | 22 berkonten (20 T + 0 D + 2 nama diri) + 15 fungsi |
| Akar/lema/berlema ganda | D-20939 | 14 akar; 15 lema; 1 akar berlema ganda |
| Akar baru | D-20940 | 0 — ṣ-l-ṣ-l dan ḥ-m-ʾ sudah teratestasi 15:26:5/15:26:7 (paralel); re-run analisis: AKAR BARU FINAL [] |
| Lokus DRAF | D-20941 | 0 lokus |
| Saksi ẓarf | D-20942 | 0 baru; 1394–1403 tidak terpakai |
| Lema tanpa preseden | D-20943 | 7 (QS 3–4); 4 benar-benar baru (QS 3–14) — tetapi 0 vs QS 3–15 paralel |
| Keputusan kelas | D-20944 | §4.6 (26 keputusan) |
| Hitungan kelas | D-20945 | §4.1 |
| Hamka TIDAK ADA | D-20946 | KOSONG — P1928 |
| Mishbah TIDAK ADA + F-334 | D-20947 | KOSONG; F-334 tetap 95 — P1929 |
| Panjang tafsir | D-20948 | §5.3–§5.6 |
| Qurano | D-20949 | Slug 15-al-hijr; 200; 15:31 IDENTIK — P1933 |
| D-1472 | D-20950 | 5/5 + 5/5 |
| Asbab | D-20951 | 0 kandidat — P1932 |
| Qiraat | D-20952 | 0 lokus — P1931 |
| E8 | D-20953 | Tetap TERBUKA |
| D-1503 | D-20954 | 98/773; 97/772 — sama dengan R-QS14-07; 15:34 ≡ 38:77 |
| Rujukan Tahlili 2 | D-20955 | 2 bernomor unik (terverifikasi) + 0 label nama-surah |
| Jebakan adaptasi skrip | D-20956 | §2 (a)–(f) |
| Kasus khusus rentang | D-20957 | Blok gabungan Tahlili/Wajiz; 15:34 ≡ 38:77; R33 15:34–35 satu kalimat |
| Rekap serah terima | D-20958 | §9.3 |

### §9.2 Pertanyaan terbuka

**P (butir terbuka, P1927–P1934):**
- **P1927 — §3.5 DRAF (Bimas).** Terjemahan Kemenag 2019 rentang ini DRAF karena Bimas gagal (403 + 000). Apakah R33 dari Quran.com (tr33) cukup sebagai pengganti sementara, atau menunggu Bimas pulih?
- **P1928 — Hamka QS 15 TIDAK ADA.** `hamka02.txt` berakhir di penutup QS 4. Apakah ada sumber Hamka lain untuk QS 15, atau kartu tetap kosong?
- **P1929 — Mishbah QS 15 TIDAK ADA.** `mishbah2.txt` berakhir di tengah AYAT 153 QS 4. Apakah ada sumber Mishbah lain untuk QS 15, atau kartu tetap kosong? F-334 tetap 95 tidak terukur.
- **P1930 — Shihab/Muntakhab bernada tafsir.** Rasio Shihab/R33-bersih 0,99–3,06 (15:35 = 3,06; Shihab menambahkan ancaman siksa bagi pengikut Iblis). Lanjutan pola QS 10–14 — dicatat saja.
- **P1931 — Qiraat 0 lokus.** Tidak ada lokus qiraat di rentang ini ('qiraat' 0×, 'kiraah' 0×, 'dibaca' 0×, 'bacaan' 0×, 'membaca' 0×, 'nasakh' 0×). Apakah cukup dicatat, atau perlu pemeriksaan sumber qiraat lain? **DIPUTUSKAN pengguna 2026-12-10 (R-QS15-04).**
- **P1932 — Asbab 0 kandidat.** Hanya 'sebab' dalam pertanyaan ayat itu sendiri ("apa sebabnya kamu...") di 15:32. Apakah cukup dicatat, atau perlu pemeriksaan sumber asbab lain? **DIPUTUSKAN pengguna 2026-12-10 (R-QS15-03).**
- **P1933 — Qurano 15:33 artefak "al-A'ra f".** Qurano membelah "al-A’raf" menjadi "al-A'ra f/7:"; rasio 15:33–15:35 0,81–0,82 seluruhnya artefak spasi/kutip. Dicatat saja.
- **P1934 — Tahlili/Wajiz blok gabungan.** Tahlili disajikan per pasal (31–33 satu blok, 34–35 satu blok); Wajiz 34 = 35. Apakah total tafsir rentang ini dilaporkan per-ayat apa adanya (12.357 kar) atau dihitung unik (4.480 kar)? Dossier ini mencatat keduanya.

**Q (butir pertanyaan, Q805–Q808):**
- **Q805 — *yāib'līsu* (15:32:2) PN 'nama diri' vs 'fungsi'.** Preseden terbelah: *yānūḥu* (11:32:2, 11:46:2, 11:48:2) dan *yāshuʿaybu* (11:86:2) 'nama diri', tetapi *yāib'rāhīmu* (11:76:1) dan *yālūṭu* (11:81:2) 'fungsi'. Apakah 'nama diri' dipertahankan?
- **Q806 — *maʿa* (15:31:6, 15:32:7) LOC fungsi BUKAN saksi.** R-QS8-08 menomori ẓarf-makan bergenitif yang berakar (baynikum, ʿindi, ʿindika); *maʿa* tanpa akar QAC dan tanpa lema. Apakah BUKAN saksi dipertahankan?
- **Q807 — Total Tahlili/Wajiz: per-ayat vs unik.** Lihat P1934.
- **Q808 — R33 15:34–35 satu kalimat lintas ayat.** R33 15:34 dan pra-2019 15:34 sama-sama berakhir koma; kalimat baru selesai di 15:35. Apakah tanda akhir ayat dicatat apa adanya (koma di 15:34)?

### §9.3 Serah terima (D-20958)

- **Rentang berikutnya:** 15:36–40.
- **Saksi bebas berikutnya:** tetap **1394** (1394–1403 tidak terpakai di rentang ini).
- **Nomor D berikutnya:** **D-20981** (blok rentang ini D-20921–D-20980; terakhir terpakai D-20958; D-20959–D-20980 tidak terpakai).
- **Nomor P/Q berikutnya:** **P1935, Q809.**
- **Batas mushaf akhir rentang ini:** halaman **264**, rukuk **220**, hizb **27**, rubʿ **105**, Juz **14**.
- **Turunan lokal untuk koordinator (REKONSILIASI KOORDINATOR):** +37 token (lab 33.488 → 33.525 bila diterima); **+0 akar baru** (997 tetap — ṣ-l-ṣ-l dan ḥ-m-ʾ milik rentang paralel 15:26–30; §9.4(d)); D-1472 lokal 5/5 + 5/5 (→ 1.544/1.548 dan 838/849 bila diterima); waqf +0 (→ 2.394 bila diterima); Juz 14 s.d. 15:35 = 0 + token 15:1–30 (dossier paralel) + 37 — koordinator yang merekonsiliasi; dossier ini TIDAK mengklaim angka Juz sendiri.
- **Tidak ada push, tidak ada prototipe, prompt cross-check hanya ditulis** (sesuai instruksi tugas).

### §9.4 Koreksi atas dossier lalu

**Tidak ada koreksi isi atas dossier QS 14 yang ditemukan** dalam pekerjaan rentang ini. Dua catatan terkait:
- (a) D-1503 skrip mencetak 98/773 dan 97/772 — **sama** dengan angka resmi R-QS14-07; tidak ada selisih seperti di QS 14.
- (b) Label cetak "D-1572" di skrip `d1472-ulang-14-31-35.py` adalah hasil sed rantai adaptasi yang mengenai "1472" (bukan salah ketik isi) — diperbaiki di skrip rentang ini (D-20956(c)); dossier QS 14 sendiri menulis D-1472 dengan benar, jadi tidak ada koreksi angka.
- (c) Dossier paralel 15:26–30 belum ada saat rentang ini dikerjakan; batas 15:30 dibaca langsung dari API QC/AQC (tanpa berkas) — koordinator harap memverifikasi saat dossier 15:26–30 tersedia. **Tetapi artefak paralel 15-26-30 sudah mendarat selama pekerjaan rentang ini** (`morph-rows-15-26-30.json` 18:07:56, `morph-table-15-26-30.json` 18:10:50, `aqc-15-30.json` 18:06) — lihat (d).
- (d) **KOREKSI akar baru (ORDER-AWARE, D-20940).** Run pertama `analisis-15-31-35.py` (selesai 18:08) memberi 2 akar baru (ṣ-l-ṣ-l, ḥ-m-ʾ) karena tabel paralel 15-26-30 belum ada saat cek berjalan. Tabel paralel mendarat 18:10:50; cek ulang atas berkas terkini + re-run analisis memberi **0 akar baru** — lokus pertama kedua akar itu 15:26:5 dan 15:26:7 (paralel), dan keempat lema "benar-benar baru vs QS 3–14" (*ṣalṣāl, ḥamaʾ, masnūn, rajīm*) juga sudah teratestasi di paralel QS 15 (15:17:5, 15:26, 15:28). Dossier ini sudah diperbaiki (§1, §4.2, §4.5, §6 T3, §9.1, §9.3); `analisis-15-31-35.out` final adalah hasil re-run (morph-table tidak berubah). Pelajaran untuk pekerja berikutnya: **cek akar baru harus diulang sesudah semua artefak paralel mendarat**, bukan hanya sekali di tengah pekerjaan.

## Berkas kerja

Semua di `~/workspace/goals/qur-an-corpus-lab/hidden_files/`:

- `dossier-al-hijr-15-31-35.md` — dossier ini.
- `morph-table-15-31-35.json` — 37 baris {v, i, kata, lema, akar, kelas, status}.
- `morph-rows-15-31-35.json` — 37 baris parse QAC (tanpa tambalan).
- `teks-tafsir-15-31-35.txt` — teks penuh tafsir surahquran rentang ini (§5.3–§5.6).
- `fetch-15-31-35-web.py` / `fetch-15-31-35-web.out` — fetch QC/AQC/surahquran/qurano/Bimas/Bayna (slug Qurano `15-al-hijr`).
- `fetch-15-31-35-qac.py` / `fetch-15-31-35-qac.log` — fetch QAC 37/37.
- `parse-qac-15-31-35.py` / `parse-qac-15-31-35.out` — parse QAC → morph-rows.
- `analisis-15-31-35.py` / `analisis-15-31-35.out` — analisis teks/waqf/codepoint → morph-table.
- `translit-15-31-35.py` / `translit-15-31-35.out` — transliterasi SKB 1987 (9 selisih skrip-vs-QAC; daftar lengkap di §3.1).
- `analisis-tafsir-15-31-35.py` / `analisis-tafsir-15-31-35.out` — parse tafsir → `surahquran-15-31-35-parsed.json` (+ `.mine` + `.bak`).
- `d1472-ulang-15-31-35.py` / `d1472-ulang-15-31-35.out` / `d1472-ulang-15-31-35.json` — D-1472 (5/5 + 5/5).
- `paralel-15-31-35.py` / `paralel-15-31-35.out` — paralelisme D-1503 (98/773; 97/772; 15:34 ≡ 38:77).
- `prompt-crosscheck-gemini-15-31-35.md` — 10 klaim (ditulis saja, tidak dikirim).
- `prompt-crosscheck-openclaw-15-31-35.md` — 10 klaim (ditulis saja, tidak dikirim).
- `qc-15-31-35/` — 5 berkas `qc-15-*.json` (Quran.com: teks + terjemahan tr20/tr33).
- `qac-15-31-35/` — 37 berkas `morph-15-*.html` (QAC Leeds).
- `aqc-15-31.json`–`aqc-15-35.json`, `aqc-id-15-31.json`–`aqc-id-15-35.json` — AQC + pra-2019.
- `surahquran-15-31.html`–`surahquran-15-35.html` — terverifikasi QS 15 (judul "Tafsir surat Al-Hijr ayat …").
- `qurano-15-31.html`–`qurano-15-35.html` — slug `15-al-hijr`, terverifikasi QS 15.
- `bayna-15-31-35.html`, `bimas-15-31-35-webapi-verses.json`, `bimas-15-31-35-webapi-quran.json` — bukti Bimas/Bayna (attempt endpoints 000 tanpa berkas).
