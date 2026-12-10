# Dossier QS 11 Hud — Ayat 11:76–80

**Rentang:** QS 11 (Hūd), ayat 76–80 (5 ayat) — Juz 12
**Berkas kerja:** `hidden_files/dossier-al-hud-11-76-80.md`
**Status:** SELESAI (draf kerja; menunggu keputusan pengguna atas butir Q)
**Tanggal kerja:** 2026-12-09
**Template:** `dossier-al-yunus-10-76-80.md` (struktur dicerminkan persis)

---

## §1 Pendahuluan

Rentang 11:76–80 adalah lanjutan kisah Lūṭ: malaikat menolak permohonan Ibrāhīm agar azab kaum Lūṭ ditunda (11:76), kedatangan para utusan kepada Lūṭ dan kesusahannya (11:77), kaum Lūṭ bergegas datang dan tawaran Lūṭ agar mereka menikahi puteri-puterinya (11:78), jawaban kaum yang menolak (11:79), dan keluhan Lūṭ tentang ketidakberdayaannya (11:80). Rentang ini berada di Juz 12 (Juz 12 dimulai di 11:6; Juz 11 FINAL = 2.586 token, s.d. 11:5).

**Ringkasan hasil (lokal rentang):**

| Ukuran | Nilai |
|---|---|
| Token (QAC) | 77 (14 / 13 / 26 / 13 / 11) |
| Karakter Arab (Tanzil) | 628 (126 / 101 / 239 / 92 / 70) |
| Akar berbeda | 36 |
| Lema berbeda | 37 (1 akar berlema ganda: s-w-ʾ → sāʾa, sayyiʾah) |
| Akar BARU | **5** — dh-r-ʿ, h-r-ʿ, ʿ-ṣ-b, ḍ-y-f, r-k-n (D-17400) |
| Lokus DRAF | **1** — 11:78:18 `l-laha` (akar ʾ-l-h) |
| Saksi baru | **1** — saksi **851** (`qablu`, 11:78:6) |
| Waqf (Tanzil) | **5** — ۖ×4, ۚ×1 |
| Mushaf (QC + AQC sepakat 5/5) | halaman **230**, rukuk **189**, hizb **23**, rubʿ **92**, juz **12** |
| D-1472 lokal | terjemahan-saja **5/5**, teks-utuh **5/5** (D-17410) |
| Bimas | web-api 403 (34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — IDENTIK QS 7/8/9/10); attempt/site 200 (4.999 byte, md5 `1caa43f0912bba57f94bc772dec7c13a` — IDENTIK QS 10) |
| Bayna.co | 404 (5.419 byte, md5 `17b41d35b6fa91a7650a8f093f582c01` — BERBEDA dari QS 10 `e991c4d97fb43780cc034e6d2d4c76f9`; halaman galat tidak stabil) |
| Hamka / Mishbah | **TIDAK ADA** untuk QS 11 (§5.1/§5.2 KOSONG); F-334 tetap **95** |
| Asbab | **0 kandidat** |
| Qiraat | **TIDAK ADA** catatan varian (semua DRAF bila ada) |
| D-1503 (§8) | strip-rub 98/773, keep-rub 97/772 — TIDAK BERUBAH; kelima ayat grup ukuran 1 |
| Rujukan bernomor | 1 — Tahlili 11:78 → al-Ankabūt 29:29 (**BENAR** isi; ortografi kutipan imla'i, bukan Uthmani) |

**Turunan lokal (REKONSILIASI KOORDINATOR — bukan angka dossier):** +77 token → total lab 28.111 + 77 = **28.188** bila diterima; +5 akar baru → akar lab 897 + 5 = **902 (892 T, 10 D)** bila diterima; D-1472 lokal 5/5 → terjemahan-saja 1.212 + 5 = **1.217/1.219**, teks-utuh 511 + 5 = **516/520** bila diterima; waqf +5 → **2.016** bila diterima; Bimas gagal 236 + 1 = **237**, lubang 1.164 + 5 = **1.169 ayat**; Juz 12 s.d. 11:80 = **1.226 token** (Tanzil 11:6–80; terverifikasi silang: morph-table QS 11 ayat 6–75 = 1.149 + 77 = 1.226). Angka kumulatif surah QS 11 s.d. 11:80 (1.301 token Tanzil 11:1–80, termasuk basmalah 4 kata di 11:1) juga REKONSILIASI KOORDINATOR.

---

## §2 Metode

### §2.1 Sumber dan alat

- **Arab:** `hidden_files/tanzil/quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — COCOK). Disalin programatis; tidak ada Arab yang diketik tangan; tidak ada normalisasi encoding Tanzil; AlQuranCloud quran-uthmani TIDAK dipakai sebagai sumber Arab; tatweel Quran.com TIDAK disalin.
- **Terjemahan terkunci:** Kemenag 2019 (R33) + Saheeh International (tr20). Pra-2019 (`id.indonesian`, AQC) hanya pembanding §3.5.
- **Transliterasi:** SKB 1987, via fungsi `translit_word` dari `translit-4-131-135.py` atas bentuk tokenline QAC.
- **Morfologi:** QAC Leeds `wordmorphology.jsp` (77/77 terambil, `bad=[]`), disilang dengan Bayna.co/Quran.com bila tersedia (Bayna 404 — silang morfologi tidak tersedia untuk rentang ini; dicatat jujur di §3.3).
- **Token = token QAC.** Tanda waqf mandiri BUKAN token. ۞ (U+06DE) dan ۘ (U+06D8) dihitung sebagai waqf (0× di rentang ini; 0× keduanya).
- **Qurano:** slug `11-hud`, halaman per ayat `qurano-11-76.html` s.d. `qurano-11-80.html`.
- **D-1472:** `d1472-ulang-11-76-80.py` (template `d1472-ulang-10-76-80.py`); `.bak` dari `surahquran-11-76-80-parsed.json` disimpan SEBELUM menjalankan apa pun yang membaca/menulis berkas parsed (md5 `.bak` = md5 berkas parsed, `f7c9e3c2bfad72fc9568887f69e31983` — berkas tidak berubah oleh d1472).
- **D-1503:** `paralel-11-76-80.py` — DIJALANKAN (R12 QS 10 melewatkannya; tidak diulangi di sini).

### §2.2 Pelajaran pola QS 10 (rekonsiliasi-qs10.md §5) — diterapkan

1. Arab tidak diketik tangan — semua Arab di dossier ini berasal dari ekstraksi programatis Tanzil (SHA per ayat di §3.1).
2. Akar baru dicek silang atas SEMUA morph-table QS 3–10 + morph-rows-3 dengan memperhatikan urutan lokus — lihat §4.2 dan T11 (jebakan kontaminasi-diri pada run pertama).
3. ۞ dan ۘ dihitung sebagai waqf — keduanya 0× di rentang ini.
4. Angka kumulatif HANYA di rekonsiliasi, dossier melaporkan turunan lokal bertag "REKONSILIASI KOORDINATOR".
5. Nomor P/Q dipakai di dalam blok yang ditugaskan (D 17381–17440, P 1455–1462, Q 569–572, saksi 851–860).
6. Diperiksa: blok Tahlili ganda (TIDAK ADA — satu blok per ayat), Qurano BLEED (TIDAK ADA — tiap halaman kanonis ke ayatnya sendiri), kontaminasi XML Word (TIDAK ADA — `w:` 0×, `mso` 0×; 2× "Word" di tiap halaman qurano hanyalah kata "Word by Word" pada meta description).
7. Nomor kata AQC ≠ nomor dossier bila waqf mendahului — dikonversi ke indeks QAC (§3.6, D-17396).
8. Transliterasi akar mengikuti huruf Arab sebenarnya.
9. Grep asbab menangkap 'Sabab' kapital — 0× (lihat §5.8).
10. Batas bukti QAC dicatat jujur — QAC HTML untuk rentang ini memuat kata Arab penuh (tidak seperti R9/R15 QS 10); tidak ada batas yang perlu dicatat.

### §2.3 Blok nomor yang ditugaskan

D 17381–17440, P 1455–1462, Q 569–572, saksi 851–860. Pemakaian: D-17381 s.d. D-17418 (38 nomor); **tidak terpakai D-17419 s.d. D-17440 (22 nomor)**. P 1455–1462 terpakai semua (8). Q 569–572 terpakai semua (4). Saksi 851 terpakai; **852–860 tidak terpakai (9 nomor)**. Blok tidak habis; tidak ada peminjaman nomor rentang lain.

---

## §3 Teks dan Terjemahan

### §3.1 Arab (Tanzil) — D-17381, D-17382, D-17383, D-17384, D-17385

Berkas Tanzil SHA-256 COCOK (`4b91f9e6…22e26f`). SHA-256 per ayat (dihitung atas teks ayat persis dari Tanzil, tanpa nomor surah/ayat):

| Ayat | SHA-256 |
|---|---|
| 11:76 | `6b9792024c694aefc9baa3431fdab47d6cd581cb9f5f6b998c5f43d511e538ad` |
| 11:77 | `6945b8a0e8f6e9519a49759fa460e569ff5070e6d80984dbef1cc490d4884c09` |
| 11:78 | `79645fb0d1a58608d5ee314fed39790f15e5d47c01364e2ad6fac90ec87f9010` |
| 11:79 | `52d936e6a5919cd33a4103306fb1e0fd726509aee1db9e9ea8e399c7c2803e0b` |
| 11:80 | `c52d28e567025b67018cbf661baa298c2970e211983cbcd1c08ca85a255d46fa` |

**11:76** — يَٰٓإِبْرَٰهِيمُ أَعْرِضْ عَنْ هَٰذَآ ۖ إِنَّهُۥ قَدْ جَآءَ أَمْرُ رَبِّكَ ۖ وَإِنَّهُمْ ءَاتِيهِمْ عَذَابٌ غَيْرُ مَرْدُودٍ

**11:77** — وَلَمَّا جَآءَتْ رُسُلُنَا لُوطًا سِىٓءَ بِهِمْ وَضَاقَ بِهِمْ ذَرْعًا وَقَالَ هَٰذَا يَوْمٌ عَصِيبٌ

**11:78** — وَجَآءَهُۥ قَوْمُهُۥ يُهْرَعُونَ إِلَيْهِ وَمِن قَبْلُ كَانُوا۟ يَعْمَلُونَ ٱلسَّيِّـَٔاتِ ۚ قَالَ يَٰقَوْمِ هَٰٓؤُلَآءِ بَنَاتِى هُنَّ أَطْهَرُ لَكُمْ ۖ فَٱتَّقُوا۟ ٱللَّهَ وَلَا تُخْزُونِ فِى ضَيْفِىٓ ۖ أَلَيْسَ مِنكُمْ رَجُلٌ رَّشِيدٌ

**11:79** — قَالُوا۟ لَقَدْ عَلِمْتَ مَا لَنَا فِى بَنَاتِكَ مِنْ حَقٍّ وَإِنَّكَ لَتَعْلَمُ مَا نُرِيدُ

**11:80** — قَالَ لَوْ أَنَّ لِى بِكُمْ قُوَّةً أَوْ ءَاوِىٓ إِلَىٰ رُكْنٍ شَدِيدٍ

**NTOK (D-17382):** 14 / 13 / 26 / 13 / 11 = **77**. **Karakter:** 126 / 101 / 239 / 92 / 70 = **628**.

**Transliterasi SKB 1987 (D-17383)** — bentuk skrip (dari `translit_word` atas kata Tanzil); bentuk QAC dipakai di §4 dan dicantumkan selisihnya di bawah:

- 11:76 — `yāibrāhīmu aʿriḍ ʿan hādhā innahu qad jāʾa amru rabbika wa-innahum ātīhim ʿadhābun ghayru mardūdin`
- 11:77 — `walammā jāʾat rusulunā lūṭan sīʾa bihim waḍāqa bihim dharʿan waqāla hādhā yawmun ʿaṣībun`
- 11:78 — `wajāʾahu qawmuhu yuhraʿūna ilayhi wamin qablu kānū yaʿmalūna lsayyiāti qāla yāqawmi hāʾulāʾi banātī hunna aṭharu lakum fa-ttaqū llāha walā tukhzūni fī ḍayfī alaysa minkum rajulun rashīdun`
- 11:79 — `qālū laqad ʿalimta mā lanā fī banātika min ḥaqqin wa-innaka lataʿlamu mā nurīdu`
- 11:80 — `qāla law anna lī bikum quwwatan aw āwī ilā ruknin shadīdin`

**Selisih skrip-vs-QAC (13 lokus)** — bentuk QAC-lah yang dipakai di morph-table dan di seluruh dossier:

| Lokus | Skrip | QAC |
|---|---|---|
| 76:1 | yāibrāhīmu | yāib'rāhīmu |
| 76:7 | jāʾa | jāa |
| 77:2 | jāʾat | jāat |
| 77:5 | sīʾa | sīa |
| 78:1 | wajāʾahu | wajāahu |
| 78:3 | yuhraʿūna | yuh'raʿūna |
| 78:9 | lsayyiāti | l-sayiāti |
| 78:12 | hāʾulāʾi | hāulāi |
| 78:17 | fa-ttaqū | fa-ittaqū |
| 78:18 | llāha | l-laha |
| 78:20 | tukhzūni | tukh'zūni |
| 79:3 | ʿalimta | ʿalim'ta |
| 80:10 | ruknin | ruk'nin |

Pola: QAC menulis hamzah sebagai `'` (76:1, 78:3, 78:20, 79:3, 80:10), menghilangkan hamzah setelah maddah (76:7, 77:2, 77:5, 78:1, 78:12), dan memakai tanda hubung untuk artikel/prefiks (78:9, 78:17, 78:18).

**Waqf (D-17384, dari Tanzil):** total **5** — ۖ (U+06D6) ×4, ۚ (U+06DA) ×1; ۞ 0, ۘ 0, ۛ 0, ۗ 0, ۙ 0. Per ayat: 11:76 ۖ×2 (sesudah kata 4 dan 9); 11:77 tidak ada; 11:78 ۚ×1 (sesudah kata 9), ۖ×2 (sesudah kata 16 dan 22); 11:79 tidak ada; 11:80 tidak ada.

**Codepoint (D-17385, Tanzil):** total — syaddah 14, dagger-alif 7, waslah 3, maddah 10, sukun 35, U+06DF 3, fathatan 3, dammatan 5, kasratan 4, U+06E5 3, U+0654 1, tatweel 1, U+0621 7; **U+06E0 0**. Codepoint baru vs Surah 2: TIDAK ADA. Tanzil bertatweel di 1 lokus: 78:9 `l-sayyiāti` (ٱلسَّيِّـَٔاتِ). Per ayat: 76 {dagger-alif 3, maddah 3, sukun 10, syaddah 3, U+06E5 1, U+0621 2, dammatan 1, kasratan 1}; 77 {syaddah 1, maddah 2, sukun 5, U+0621 2, fathatan 2, dagger-alif 1, dammatan 2}; 78 {maddah 4, U+06E5 2, U+0621 2, sukun 12, U+06DF 2, syaddah 6, waslah 3, U+0654 1, tatweel 1, dagger-alif 2, dammatan 2}; 79 {U+06DF 1, sukun 4, syaddah 2, kasratan 1}; 80 {sukun 4, syaddah 2, fathatan 1, maddah 1, U+0621 1, dagger-alif 1, kasratan 2}.

### §3.2 Bimas — D-17386

- `bimas web-api verses + quran`: **403**, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — **IDENTIK** dengan QS 7/8/9/10.
- `bimas attempt/site`: **200**, 4.999 byte, md5 `1caa43f0912bba57f94bc772dec7c13a` — **IDENTIK** dengan QS 10.
- Kesimpulan: Bimas tetap tidak dapat dipakai sebagai sumber untuk rentang ini (pola gagal yang sama seperti empat rentang sebelumnya). Turunan lokal: gagal 236 + 1 = 237 (REKONSILIASI KOORDINATOR).

### §3.3 Bayna.co — D-17387

- `bayna.co`: **404**, 5.419 byte, md5 `17b41d35b6fa91a7650a8f093f582c01` — **BERBEDA** dari QS 10 (`e991c4d97fb43780cc034e6d2d4c76f9`); halaman galat Bayna tidak stabil antar-rentang, jadi md5 ini dicatat sebagai bukti rentang-spesifik, bukan sebagai pola tetap.
- Kesimpulan: silang morfologi Bayna/Quran.com TIDAK tersedia untuk rentang ini. Morfologi bersandar penuh pada QAC (77/77 terambil).

### §3.4 Saheeh International (tr20) — D-17388

Mentah (dengan `<sup>` catatan kaki) 167 / 175 / 316 / 153 / 89 = **900 kar**; bersih-sup 167 / 146 / 258 / 153 / 89 = **813 kar** (`<sup>` 0 / 1 / 2 / 0 / 0).

- **11:76** — "[The angels said], "O Abraham, give up this [plea]. Indeed, the command of your Lord has come, and indeed, there will reach them a punishment that cannot be repelled.""
- **11:77** — "And when Our messengers, [the angels], came to Lot, he was anguished for them and felt for them great discomfort and said, "This is a trying day.""
- **11:78** — "And his people came hastening to him, and before [this] they had been doing evil deeds. He said, "O my people, these are my daughters; they are purer for you. So fear Allāh and do not disgrace me concerning my guests. Is there not among you a man of reason?""
- **11:79** — "They said, "You have already known that we have not concerning your daughters [i.e., women] any claim [i.e., desire], and indeed, you know what we want.""
- **11:80** — "He said, "If only I had against you some power or could take refuge in a strong support.""

### §3.5 Kemenag 2019 (R33) — D-17389, D-17390, D-17391, D-17392, D-17393

R33 mentah 148 / 212 / 316 / 185 / 144 = **1.005 kar**; bersih-sup 148 / 183 / 316 / 185 / 144 = **976 kar** (`<sup>` 0 / 1 / 0 / 0 / 0). Pra-2019 (`id.indonesian`, AQC) 161 / 191 / 342 / 185 / 150 = **1.029 kar**.

**R33 (bersih):**

- **11:76** — Wahai Ibrahim! Tinggalkanlah (perbincangan) ini, sungguh, ketetapan Tuhanmu telah datang, dan mereka itu akan ditimpa azab yang tidak dapat ditolak.
- **11:77** — Dan ketika para utusan Kami (para malaikat) itu datang kepada Luṭ, dia merasa curiga dan dadanya merasa sempit karena (kedatangan)nya. Dia (Luṭ) berkata, "Ini hari yang sangat sulit."
- **11:78** — Dan kaumnya segera datang kepadanya. Dan sejak dahulu mereka selalu melakukan perbuatan keji. Luṭ berkata, "Wahai kaumku! Inilah puteri-puteri (negeri)ku mereka lebih suci bagimu, maka bertakwalah kepada Allah dan janganlah kamu mencemarkan (nama)ku terhadap tamuku ini. Tidak adakah di antaramu orang yang berakal?"
- **11:79** — Mereka menjawab, "Sesungguhnya engkau pasti tahu bahwa kami tidak mempunyai hasrat (syahwat) terhadap puteri-puterimu; dan engkau tentu mengetahui apa yang (sebenarnya) kami kehendaki."
- **11:80** — Dia (Luṭ) berkata, "Sekiranya aku mempunyai kekuatan (untuk menolakmu) atau aku dapat berlindung kepada keluarga yang kuat (tentu aku lakukan)."

**Pra-2019 (AQC):**

- **11:76** — Hai Ibrahim, tinggalkanlah soal jawab ini, sesungguhnya telah datang ketetapan Tuhanmu, dan sesungguhnya mereka itu akan didatangi azab yang tidak dapat ditolak.
- **11:77** — Dan tatkala datang utusan-utusan Kami (para malaikat) itu kepada Luth, dia merasa susah dan merasa sempit dadanya karena kedatangan mereka, dan dia berkata: "Ini adalah hari yang amat sulit".
- **11:78** — Dan datanglah kepadanya kaumnya dengan bergegas-gegas. Dan sejak dahulu mereka selalu melakukan perbuatan-perbuatan yang keji. Luth berkata: "Hai kaumku, inilah puteri-puteriku, mereka lebih suci bagimu, maka bertakwalah kepada Allah dan janganlah kamu mencemarkan (nama)ku terhadap tamuku ini. Tidak adakah di antaramu seorang yang berakal?"
- **11:79** — Mereka menjawab: "Sesungguhnya kamu telah tahu bahwa kami tidak mempunyai keinginan terhadap puteri-puterimu; dan sesungguhnya kamu tentu mengetahui apa yang sebenarnya kami kehendaki".
- **11:80** — Luth berkata: "Seandainya aku ada mempunyai kekuatan (untuk menolakmu) atau kalau aku dapat berlindung kepada keluarga yang kuat (tentu aku lakukan)".

**Rasio difflib (kata, R33-bersih vs pra-2019) — D-17391:** 0,5238 / 0,5263 / 0,7126 / 0,6522 / 0,7317. Jauh lebih rendah daripada QS 10 (≈0,81–0,89): redaksi R33 di rentang ini berbeda substansial dari pra-2019, bukan sekadar penyuntingan ringan.

**Perbedaan pokok R33 vs pra-2019:**

- 11:76 — R33 "Wahai Ibrahim! Tinggalkanlah (perbincangan) ini, sungguh," vs pra "Hai Ibrahim, tinggalkanlah soal jawab ini, sesungguhnya"; R33 "mereka itu akan ditimpa azab" vs pra "mereka itu akan didatangi azab".
- 11:77 — R33 "Dan ketika para utusan Kami (para malaikat) itu datang kepada Luṭ, dia merasa curiga dan dadanya merasa sempit karena (kedatangan)nya. Dia (Luṭ) berkata" vs pra "Dan tatkala datang utusan-utusan Kami (para malaikat) itu kepada Luth, dia merasa susah dan merasa sempit dadanya karena kedatangan mereka, dan dia berkata"; R33 "Ini hari yang sangat sulit." vs pra "Ini adalah hari yang amat sulit".
- 11:78 — R33 "Dan kaumnya segera datang kepadanya. Dan sejak dahulu mereka selalu melakukan perbuatan keji. Luṭ berkata" vs pra "Dan datanglah kepadanya kaumnya dengan bergegas-gegas. Dan sejak dahulu mereka selalu melakukan perbuatan-perbuatan yang keji. Luth berkata"; R33 "puteri-puteri (negeri)ku" vs pra "puteri-puteriku".
- 11:79 — R33 "Mereka menjawab, "Sesungguhnya engkau pasti tahu bahwa kami tidak mempunyai hasrat (syahwat) terhadap puteri-puterimu; dan engkau tentu mengetahui apa yang (sebenarnya) kami kehendaki."" vs pra "Mereka menjawab: "Sesungguhnya kamu telah tahu bahwa kami tidak mempunyai keinginan terhadap puteri-puterimu; dan sesungguhnya kamu tentu mengetahui apa yang sebenarnya kami kehendaki"."
- 11:80 — R33 "Dia (Luṭ) berkata, "Sekiranya aku mempunyai kekuatan (untuk menolakmu) atau aku dapat berlindung kepada keluarga yang kuat (tentu aku lakukan)."" vs pra "Luth berkata: "Seandainya aku ada mempunyai kekuatan (untuk menolakmu) atau kalau aku dapat berlindung kepada keluarga yang kuat (tentu aku lakukan)"."

**Tanda akhir ayat (D-17392):** 11:76 SAMA (`lak.` vs `lak.`); 11:77 BERBEDA (`it."` vs `it".`); 11:78 SAMA (`al?"` vs `al?"`); 11:79 BERBEDA (`ki."` vs `ki".`); 11:80 BERBEDA (`n)."` vs `n)".`).

**Status §3.5: DRAF — D-17393 (P1455).** Alasan: Bimas tidak dapat dipakai sebagai pembanding ketiga (403, pola gagal yang sama seperti QS 7/8/9/10); perbandingan R33 vs pra-2019 bersandar pada AQC saja. Rasio rendah (0,52–0,73) dicatat apa adanya, bukan sebagai cacat.

### §3.6 Quran.com QC v4 + AQC — D-17394, D-17395, D-17396, D-17397

**QC v4 (D-17394):** strict 2/5 (11:79, 11:80); **5/5 setelah strip tatweel**. QC tatweel total 6 vs Tanzil 1: 11:76 kata 1 (`yāib'rāhīmu`) dan kata 4 (`hādhā`); 11:77 kata 11 (`hādhā`); 11:78 kata 9 (`l-sayyiāti`, ada juga di Tanzil), kata 11 (`yāqawmi`), kata 12 (`hāulāi`). QC TIDAK menambah tatweel di luar pola yang sudah dikenal; selisihnya murni tatweel presentasi Quran.com.

**AQC (D-17395):** berbeda dari Tanzil di kelima ayat. U+06ED total 5 (11:77×3, 11:78×2), U+06E2 total 4 (11:76×1, 11:79×1, 11:80×2); U+0621 7 vs 7; U+0654 1 vs 1; tatweel 1 vs 1; U+06E0 0 vs 0. Strip-06ED+06E2: 5/5; strip+tatweel: 5/5; normBOTH: 5/5; **residu pasca-strip: TIDAK ADA**.

**D-5839/D-6039 HIDUP di 7 lokus (D-17396, P1462 — indeks QAC, sudah dikonversi dari indeks belah mentah AQC/Tanzil karena token waqf mandiri menggeser indeks):** 76:7 `jāa`, 76:11 `ātīhim`, 77:2 `jāat`, 77:5 `sīa`, 78:1 `wajāahu`, 78:12 `hāulāi`, 80:8 `āwī`. Kedua sumber sepakat pada U+0621 (7 kemunculan); normalisasi satu arah U+0621→U+0654 pada AQC saja akan merusak ketujuh lokus ini (kasus norm-rusak: 76:7, 76:11, 77:2, 77:5, 78:1, 78:12, 80:8 dalam indeks QAC). Konversi indeks yang dipakai: 11:76 waqf sesudah kata QAC 4 dan 9; 11:78 waqf sesudah kata QAC 9, 16, 22 — indeks mentah 8/13 (76), 13 (78) dikurangi jumlah waqf yang mendahului.

**Batas mushaf (D-17397):** QC + AQC sepakat 5/5 — kelima ayat: halaman **230**, rukuk **189**, hizb **23**, rubʿ **92**, juz **12** (AQC `juz_number` 12 terverifikasi untuk kelima ayat). Batas baru vs penutup QS 10 (221 / 182 / 22 / 88 / 11): halaman 230 (dari 221), rukuk 189 (dari 182), hizb 23 (dari 22), rubʿ 92 (dari 88), juz **12** (dari 11 — **juz BARU**, dimulai di 11:6).

---

## §4 Morfologi

### §4.1 Gambaran umum — D-17398

77 token QAC (14 / 13 / 26 / 13 / 11), semuanya terpetakan. **Berkonten 45 (T44 D1) + fungsi 32 = 77.**

Per ayat berkonten: 11:76 8 (T8 D0), fungsi 6; 11:77 8 (T8), fungsi 5; 11:78 18 (T17 D1), fungsi 8; 11:79 6 (T6), fungsi 7; 11:80 5 (T5), fungsi 6.

**Kelas berkonten:** V 20, N 21, ADJ 3, PN 1. **Kelas fungsi:** P 13, CONJ 6, DEM 3, ACC 2, PN 2, CERT 1, PRON 1, EMPH 1, NEG 1, REL 1, COND 1.

Tidak ada mismatch fungsi-vs-akar dan tidak ada mismatch kata-vs-tokenline (analisis: `mismatch fungsi-vs-akar []`, `kata-vs-tokenline []`).

### §4.2 Akar dan lema — D-17399, D-17400

**36 akar berbeda, 37 lema. 1 akar berlema ganda: s-w-ʾ (sāʾa, sayyiʾah).**

**AKAR BARU: 5 (D-17400)** — masing-masing 0-hit pola eksak `| akar |` atas berkas `.md` (1.419 berkas diperiksa, tidak termasuk `dossier-al-hud-11-*.md`) DAN tidak ada di morph-table QS 3–10 + morph-rows-3:

| Akar | Lokus pertama | Kata | Lema | Kelas |
|---|---|---|---|---|
| dh-r-ʿ | 11:77:9 | dharʿan | dharʿ | N |
| h-r-ʿ | 11:78:3 | yuh'raʿūna | haraʿa | V |
| ʿ-ṣ-b | 11:77:13 | ʿaṣībun | ʿaṣīb | ADJ |
| ḍ-y-f | 11:78:22 | ḍayfī | ḍayf | N |
| r-k-n | 11:80:10 | ruk'nin | rukn | N |

**Catatan r-k-n (Q572):** akar `r-k-n` sudah ada di `morph-table-11-111-115.json` pada 11:113:2 (`tarkanū`, V, lema `rakana`) — tetapi 80:10 LEBIH AWAL dalam urutan surah, sehingga lokus pertama adalah milik rentang ini. Run pertama analisis keliru mengecualikan r-k-n karena glob QS 11-nya mencakup morph-table rentang ini sendiri yang baru ditulis (bug kontaminasi-diri) dan rentang-rentang kemudian. Skrip diperbaiki agar hanya menghitung lokus QS 11 dengan ayat < 76 sebagai "lama" (baik morph-table-11 maupun morph-rows-11); run ulang mengonfirmasi FINAL = 5. Belum ada dossier Hud yang menyebut r-k-n (`dossier-al-hud-11-21-25.md` dan `dossier-al-hud-11-121-123.md` ada; dossier 111–115 belum ada) — **koordinator QS 11: rentang 111–115 TIDAK BOLEH mengklaim r-k-n sebagai akar baru.**

Kontrol (bukan akar baru): `ḍ-y-q` 1 hit `.md`, `ʾ-w-y` 11 hit, `r-sh-d` 9 hit. Pekerja QS 11 paralel menulis morph-table-11-*.json untuk semua rentang secara bersamaan (saat pemeriksaan terakhir, ke-25 berkas rentang ada); aturan urutan-lokuslah yang melindungi klaim ini.

### §4.3 Lokus DRAF — D-17401

**1 lokus DRAF:**

| Lokus | Kata | Akar | Lema | Keterangan |
|---|---|---|---|---|
| 11:78:18 | l-laha | ʾ-l-h | Allāh | PN, DRAF — akar ʾ-l-h adalah salah satu dari 10 akar DRAF lab; preseden QS 10: `l-laha` PN DRAF |

Semua 44 lokus berkonten lainnya TERVALIDASI.

### §4.4 Saksi — D-17402

**Saksi baru: 1 — saksi 851.**

| Saksi | Lokus | Kata | Akar | Lema | Keterangan |
|---|---|---|---|---|---|
| **851** | 11:78:6 | qablu | q-b-l | qabl | N-temporal, akar TERVALIDASI; preseden saksi 658 (`qablu`, 74:17, N) dan 697 (`qablu`, 91:4, T). Bentuk bersufiks `qablihi`/`qablikum`/`qablihim` adalah DRAF dan TIDAK dinomori (R-QS10-07). |

**Bukan saksi:**

- 77:12 `yawmun` (N, y-w-m TERVALIDASI) — ditolak per R-QS9-02(3) / R-QS10-07(c): `yawm` sebagai N bukan saksi.
- 77:1 `walammā` (CONJ/T, tanpa akar) — T murni fungsi tanpa akar bukan saksi.
- Tidak ada lokus LOC / `fawq` / `taḥt` / `bayna` lain di rentang ini.

Saksi 852–860 tidak terpakai. Nomor saksi berikutnya: 852.

### §4.5 Lema tanpa preseden — D-17403

**14 lema tanpa preseden QS 3–4:** aṭhar, dharʿ, haraʿa, mardūd, quwwah, rashīd, rukn, shadīd, ʾakhzā, ʾawā, ʾātī, ʿaṣīb, ḍayf, ḍāqa. Dari jumlah itu, **11 benar-benar baru vs QS 3–9:** aṭhar, dharʿ, haraʿa, mardūd, rashīd, rukn, ʾakhzā, ʾawā, ʾātī, ʿaṣīb, ḍayf.

Lema lain yang dipakai mengikuti preseden yang sudah terkonfirmasi: `amr` (bukan `ʾamr`) untuk 76:8; `banāt` untuk 78:13/79:7; `sayyiʾah` untuk 78:9; `ʾaʿraḍa` (76:2); `ittaqā` (78:17); `ʿamila` (78:8); `ḍāqa` (77:7); `quwwah` (80:6); `shadīd` (80:11); `rabb` (76:9); `ʿadhāb` (76:12); `ghayr` (76:13); `rasūl` (77:3); `qawm` (78:2, 78:11); `yawm` (77:12).

Lema tanpa preseden QS 3–10 yang bukan akar baru (akarnya sudah ada, lemanya baru): `ʾātī` (76:11), `aṭhar` (78:15), `mardūd` (76:14), `rashīd` (78:26), `ʾakhzā` (78:20), `ʾawā` (80:8).

### §4.6 Keputusan kelas — D-17404

- **76:1 `yāib'rāhīmu` — PN fungsi** (vokatif + PN). Ketegangan dicatat: preseden QS 5/7 (`yāmūsā`) memakai PN 'nama diri', tetapi rentang template 10:76–80 memakai PN fungsi. Diajukan sebagai Q571.
- **76:5 `innahu` — ACC fungsi.**
- **76:10 `wa-innahum` — CONJ fungsi** (tag QAC pertama).
- **76:11 `ātīhim` — N, lema `ʾātī`** (tanpa preseden di morph-table QS 3–10).
- **77:1 `walammā` — CONJ fungsi** (tag pertama CONJ, kedua T — menyimpang dari preseden REM untuk `falammā`). Diajukan sebagai Q570.
- **77:5 `sīa` — V, lema `sāʾa`.**
- **78:6 `qablu` — N, lema `qabl`, TERVALIDASI** → saksi 851 (lihat §4.4).
- **78:11 `yāqawmi` — N, lema `qawm`** (preseden 10:71:8, 10:84:3).
- **78:17 `fa-ittaqū` — V, lema `ittaqā`** (D-7271; preseden 8:1:8, 5:100:10).
- **78:18 `l-laha` — PN, lema `Allāh`, DRAF** (akar ʾ-l-h; preseden QS 10 `l-laha` PN DRAF).
- **78:23 `alaysa` — V, lema `laysa`** (preseden QS 6 `alaysa` V).
- **79:2 `laqad` — EMPH fungsi.**
- **79:4 `mā` — NEG fungsi.**
- **79:11 `lataʿlamu` — V** (EMPH + konten, D-7271).
- **79:12 `mā` — REL fungsi.**
- **80:2 `law` — COND fungsi.**
- **80:8 `āwī` — V, lema `ʾawā`** (tanpa preseden).

### §4.7 Tabel per lokus — D-17405

| Lokus | Kata | Kelas | Akar | Lema | Status |
|---|---|---|---|---|---|
| 76:1 | yāib'rāhīmu | PN | — | — | fungsi |
| 76:2 | aʿriḍ | V | ʿ-r-ḍ | ʾaʿraḍa | TERVALIDASI |
| 76:3 | ʿan | P | — | — | fungsi |
| 76:4 | hādhā | DEM | — | — | fungsi |
| 76:5 | innahu | ACC | — | — | fungsi |
| 76:6 | qad | CERT | — | — | fungsi |
| 76:7 | jāa | V | j-y-ʾ | jāʾa | TERVALIDASI |
| 76:8 | amru | N | ʾ-m-r | amr | TERVALIDASI |
| 76:9 | rabbika | N | r-b-b | rabb | TERVALIDASI |
| 76:10 | wa-innahum | CONJ | — | — | fungsi |
| 76:11 | ātīhim | N | ʾ-t-y | ʾātī | TERVALIDASI |
| 76:12 | ʿadhābun | N | ʿ-dh-b | ʿadhāb | TERVALIDASI |
| 76:13 | ghayru | N | gh-y-r | ghayr | TERVALIDASI |
| 76:14 | mardūdin | N | r-d-d | mardūd | TERVALIDASI |
| 77:1 | walammā | CONJ | — | — | fungsi |
| 77:2 | jāat | V | j-y-ʾ | jāʾa | TERVALIDASI |
| 77:3 | rusulunā | N | r-s-l | rasūl | TERVALIDASI |
| 77:4 | lūṭan | PN | — | — | fungsi |
| 77:5 | sīa | V | s-w-ʾ | sāʾa | TERVALIDASI |
| 77:6 | bihim | P | — | — | fungsi |
| 77:7 | waḍāqa | V | ḍ-y-q | ḍāqa | TERVALIDASI |
| 77:8 | bihim | P | — | — | fungsi |
| 77:9 | dharʿan | N | dh-r-ʿ | dharʿ | TERVALIDASI |
| 77:10 | waqāla | V | q-w-l | qāla | TERVALIDASI |
| 77:11 | hādhā | DEM | — | — | fungsi |
| 77:12 | yawmun | N | y-w-m | yawm | TERVALIDASI |
| 77:13 | ʿaṣībun | ADJ | ʿ-ṣ-b | ʿaṣīb | TERVALIDASI |
| 78:1 | wajāahu | V | j-y-ʾ | jāʾa | TERVALIDASI |
| 78:2 | qawmuhu | N | q-w-m | qawm | TERVALIDASI |
| 78:3 | yuh'raʿūna | V | h-r-ʿ | haraʿa | TERVALIDASI |
| 78:4 | ilayhi | P | — | — | fungsi |
| 78:5 | wamin | CONJ | — | — | fungsi |
| 78:6 | qablu | N | q-b-l | qabl | TERVALIDASI |
| 78:7 | kānū | V | k-w-n | kāna | TERVALIDASI |
| 78:8 | yaʿmalūna | V | ʿ-m-l | ʿamila | TERVALIDASI |
| 78:9 | l-sayiāti | N | s-w-ʾ | sayyiʾah | TERVALIDASI |
| 78:10 | qāla | V | q-w-l | qāla | TERVALIDASI |
| 78:11 | yāqawmi | N | q-w-m | qawm | TERVALIDASI |
| 78:12 | hāulāi | DEM | — | — | fungsi |
| 78:13 | banātī | N | b-n-y | banāt | TERVALIDASI |
| 78:14 | hunna | PRON | — | — | fungsi |
| 78:15 | aṭharu | N | ṭ-h-r | aṭhar | TERVALIDASI |
| 78:16 | lakum | P | — | — | fungsi |
| 78:17 | fa-ittaqū | V | w-q-y | ittaqā | TERVALIDASI |
| 78:18 | l-laha | PN | ʾ-l-h | Allāh | DRAF |
| 78:19 | walā | CONJ | — | — | fungsi |
| 78:20 | tukh'zūni | V | kh-z-y | ʾakhzā | TERVALIDASI |
| 78:21 | fī | P | — | — | fungsi |
| 78:22 | ḍayfī | N | ḍ-y-f | ḍayf | TERVALIDASI |
| 78:23 | alaysa | V | l-y-s | laysa | TERVALIDASI |
| 78:24 | minkum | P | — | — | fungsi |
| 78:25 | rajulun | N | r-j-l | rajul | TERVALIDASI |
| 78:26 | rashīdun | ADJ | r-sh-d | rashīd | TERVALIDASI |
| 79:1 | qālū | V | q-w-l | qāla | TERVALIDASI |
| 79:2 | laqad | EMPH | — | — | fungsi |
| 79:3 | ʿalim'ta | V | ʿ-l-m | ʿalima | TERVALIDASI |
| 79:4 | mā | NEG | — | — | fungsi |
| 79:5 | lanā | P | — | — | fungsi |
| 79:6 | fī | P | — | — | fungsi |
| 79:7 | banātika | N | b-n-y | banāt | TERVALIDASI |
| 79:8 | min | P | — | — | fungsi |
| 79:9 | ḥaqqin | N | ḥ-q-q | ḥaqq | TERVALIDASI |
| 79:10 | wa-innaka | CONJ | — | — | fungsi |
| 79:11 | lataʿlamu | V | ʿ-l-m | ʿalima | TERVALIDASI |
| 79:12 | mā | REL | — | — | fungsi |
| 79:13 | nurīdu | V | r-w-d | ʾarāda | TERVALIDASI |
| 80:1 | qāla | V | q-w-l | qāla | TERVALIDASI |
| 80:2 | law | COND | — | — | fungsi |
| 80:3 | anna | ACC | — | — | fungsi |
| 80:4 | lī | P | — | — | fungsi |
| 80:5 | bikum | P | — | — | fungsi |
| 80:6 | quwwatan | N | q-w-y | quwwah | TERVALIDASI |
| 80:7 | aw | CONJ | — | — | fungsi |
| 80:8 | āwī | V | ʾ-w-y | ʾawā | TERVALIDASI |
| 80:9 | ilā | P | — | — | fungsi |
| 80:10 | ruk'nin | N | r-k-n | rukn | TERVALIDASI |
| 80:11 | shadīdin | ADJ | sh-d-d | shadīd | TERVALIDASI |

---

## §5 Tafsir

Panjang tafsir (kar / kata) — D-17408:

| Tafsir | 11:76 | 11:77 | 11:78 | 11:79 | 11:80 | Total |
|---|---|---|---|---|---|---|
| Tahlili | 820 / 79 | 455 / 69 | 1.337 / 175 | 390 / 57 | 418 / 86 | **3.420 / 466** |
| Wajiz | 472 / 72 | 683 / 101 | 803 / 110 | 463 / 51 | 237 / 47 | **2.658 / 381** |
| Jalalayn | 318 / 51 | 448 / 72 | 697 / 95 | 262 / 43 | 364 / 50 | **2.089 / 311** |
| Mokhtasar | 311 / 48 | 364 / 57 | 735 / 79 | 214 / 34 | 174 / 39 | **1.798 / 257** |
| Shihab | 245 / 34 | 318 / 47 | 575 / 75 | 189 / 28 | 263 / 38 | **1.590 / 222** |
| Muntakhab | 247 / 34 | 320 / 47 | 576 / 75 | 191 / 28 | 265 / 38 | **1.599 / 222** |

Arab dalam tafsir: Tahlili 0 / 0 / **100** / 0 / 0 kar — kutipan al-Ankabūt 29:29 di 11:78 (lihat §6 T7); kelima tafsir lain 0 kar Arab di seluruh rentang.

### §5.1 Hamka — KOSONG — D-17406 (P1456)

Hamka TIDAK ADA untuk QS 11 di sumber lokal (`hamka02.txt` berakhir di penutup QS 4). Pencarian: 'Hud' 0× setelah RAW 2398060; 'Surat Hud (Ayat' 0×; semua hit '(pangkal ayat 76–80)' berada di posisi 1648722–1670947, yaitu wilayah QS 2–4. Kartu KOSONG — tidak diisi dari tafsir lain.

### §5.2 Mishbah — KOSONG — D-17407 (P1457)

Mishbah TIDAK ADA untuk QS 11 di sumber lokal (`mishbah2.txt` berakhir di pertengahan ayat 153 QS 4). Semua hit 'AYAT 76–80' berada di wilayah QS 4. Kartu KOSONG — tidak diisi dari tafsir lain. **F-334 tetap 95** (tidak terukur, BUKAN +0).

### §5.3 Tahlili

- **11:76** — Para malaikat dengan tegas menolak permohonan Ibrāhīm yang sungguh-sungguh: jangan lagi membicarakan nasib kaum Lūṭ, serahkan kepada keputusan Tuhan. Allah telah memutuskan mereka ditimpa azab yang tak dapat ditolak karena ingkar, berdosa, dan bermaksiat keji dan menjijikkan; dosa mereka tak dapat diampuni lagi — kesempatan bertobat dan seruan dakwah selalu mereka tolak dengan cemoohan dan ejekan. Itulah keputusan Tuhan yang Maha Adil; mereka dan negeri mereka akan dimusnahkan dengan ditenggelamkan ke dalam tanah.
- **11:77** — Tatkala malaikat Allah datang kepada Lūṭ dalam wujud pemuda rupawan, Lūṭ susah karena kedatangan tamu itu — ia khawatir kaumnya pasti mengganggu mereka karena tertarik kepada lelaki, bukan wanita. Dadanya sesak, lalu ia berkata, "Inilah hari yang paling menyulitkan dan paling berbahaya."
- **11:78** — Kaum Lūṭ datang bergegas-gegas seperti didorong hawa nafsu jahat; sejak dahulu mereka mengerjakan perbuatan keji yang dicela tabiat wajar, lebih-lebih syariat — homoseksual, hubungan kelamin sesama lelaki bukan wanita, terang-terangan melakukan kemungkaran di balai pertemuan. Dikutip firman Allah (al-Ankabūt 29:29) tentang mendatangi lelaki, menyamun, dan mengerjakan kemungkaran di tempat pertemuan. Lūṭ berkata: "Wahai kaumku, inilah puteri-puteriku dan puteri-puteri kaumku, silakan kawin dengan mereka; mereka lebih suci bagimu, bergaul halal dan baik lebih baik daripada homoseksual yang keji dan merusak moral dan kesehatan. Bertakwalah kepada Allah, hindari azab-Nya, jangan cemarkan namaku dengan memperkosa tamuku — menghinakan tamu sama dengan menghinakan tuan rumah. Tidakkah ada di antaramu orang berakal sehat dan bijaksana yang dapat mencegah perbuatan keji?"
- **11:79** — Mereka menjawab: kamu sejak dahulu sudah tahu kami sama sekali tidak berhasrat mengawini anak-anak perempuanmu dan anak-anak perempuan kaummu; jangan coba alihkan perhatian kami dari pemuda-pemuda itu dengan menyodorkan anak-anak perempuanmu, karena kamu tentu tahu apa yang sebenarnya kami inginkan.
- **11:80** — Lūṭ berkata ketika kaumnya tetap ingin melaksanakan kejahatan homoseksual terhadap tamu-tamunya dan ia putus harapan menghentikan mereka: "Seandainya aku mempunyai kekuatan dan daya untuk menghalangi kamu, atau seandainya aku dapat menjumpai sekumpulan orang kuat yang dapat menolongku dari kejahatan-kejahatanmu, tentulah akan aku lakukan."

### §5.4 Wajiz

- **11:76** — Kemudian para malaikat berkata: "Wahai Ibrāhīm! Tinggalkanlah perbincangan ini — yakni agar azab kaum Nabi Lūṭ ditunda — karena sungguh ketetapan Tuhanmu untuk membinasakan kaum Nabi Lūṭ telah datang. Dia lebih tahu perihal keadaan mereka, dan mereka akan ditimpa azab yang tidak dapat ditolak siapa pun. Apabila Allah membuat ketetapan mengazab kaum yang membangkang terhadap utusan-Nya, tidak ada satu pun yang dapat menolak ketetapan itu."
- **11:77** — Setelah para malaikat utusan Allah menyampaikan berita kepada Nabi Ibrāhīm, para malaikat yang menyamar sebagai laki-laki tampan bertamu ke rumah Nabi Lūṭ. Ketika para utusan Kami — para malaikat — datang kepada Nabi Lūṭ, dia curiga atas kedatangan mereka dan dadanya sempit karena kehadiran mereka akan menarik perhatian kaumnya sehingga khawatir diganggu. Lalu Nabi Lūṭ berkata: "Sungguh, ini hari yang sangat sulit," karena ia tidak bisa menolak kehadiran tamunya yang rupawan dan merasa tidak sanggup melindungi mereka jika diganggu kaumnya.
- **11:78** — Tak lama setelah tamu tiba, kaumnya segera datang dan bermaksud melakukan perbuatan keji terhadap tamu Nabi Lūṭ; sejak dahulu mereka selalu melakukan perbuatan keji itu, yaitu menyukai sesama laki-laki. Menyaksikan itu, Nabi Lūṭ berkata: "Wahai kaumku! Inilah putri-putriku yang ada di negeri ini yang sudah kamu kenal, mereka lebih suci bagimu untuk kamu jadikan istri; bertakwalah kepada Allah agar terhindar dari murka-Nya, jangan cemarkan nama baikku dengan perbuatan keji dan jahat terhadap tamuku ini. Tidak adakah di antaramu orang pandai yang menggunakan akalnya untuk berpikir mana yang baik dan mana yang buruk, serta berusaha menghindari segala bentuk perbuatan munkar?"
- **11:79** — Mendengar seruan Nabi Lūṭ agar menjadikan perempuan sebagai istri, mereka menjawab: "Sesungguhnya engkau pasti tahu bahwa sejak dahulu hingga sekarang kami tidak mempunyai keinginan atau ketertarikan terhadap putri-putrimu yang ada di negeri ini yang sudah kami kenal; dan engkau tentu mengetahui apa yang sebenarnya kami kehendaki untuk menyalurkan nafsu? Kami hanya menginginkan lelaki, bukan perempuan. Karena itu, jangan minta kami menikahi perempuan!"
- **11:80** — Kemudian dia (Nabi Lūṭ) berkata: "Sekiranya aku mempunyai kekuatan atau kedudukan untuk menolak perbuatan jahatmu, atau aku dapat berlindung kepada keluarga yang kuat, tentu akan aku lakukan, agar aku dapat melindungi tamu-tamuku ini."

### §5.5 Jalalayn

- **11:76** — Tatkala Nabi Ibrāhīm berkepanjangan bertanya-jawab dengan mereka, mereka mengatakan: ("Hai Ibrāhīm! Tinggalkanlah soal jawab ini) — perbantahan ini — (sesungguhnya telah datang ketetapan Rabbmu) untuk membinasakan mereka (dan sesungguhnya mereka itu akan didatangi azab yang tidak dapat ditolak.")
- **11:77** — (Dan tatkala datang utusan-utusan Kami itu kepada Lūṭ, dia merasa susah) — repot dengan kedatangan mereka — (dan merasa sempit dadanya karena kedatangan mereka) — mereka datang dalam rupa tampan menyamar sebagai tamu. Hal inilah yang membuat Nabi Lūṭ takut terhadap kaumnya yang tentunya akan berlaku tidak senonoh terhadap tamu-tamunya (dan dia berkata, "Ini adalah hari yang amat berat") — hari yang sangat keras.
- **11:78** — (Datanglah kepadanya kaumnya) ketika mereka mengetahui tentang tamu-tamunya itu (dengan bergegas-gegas) — dengan segera — (menuju kepadanya. Dan sejak dahulu) — sebelum kedatangan para tetamu itu — (mereka selalu mengerjakan perbuatan-perbuatan keji) — yaitu menyetubuhi anus laki-laki. (Ia pernah berkata) — yakni Nabi Lūṭ — ("Hai kaumku! Inilah putri-putriku) maka kawinilah mereka (mereka lebih suci bagi kalian, maka bertakwalah kepada Allah dan janganlah kalian membuat malu) — mempermalukan diriku — (terhadap tamuku ini) — tamu-tamu ini. (Tidak adakah di antara kalian seorang yang berakal?") — yang memerintahkan kalian berbuat kebajikan dan melarang kalian melakukan perbuatan mungkar.
- **11:79** — (Mereka menjawab, "Sesungguhnya kamu telah mengetahui bahwa kami tak mempunyai keinginan terhadap putri-putrimu itu) — kami tidak membutuhkannya — (dan sesungguhnya kamu tentu mengetahui apa yang sekiranya kami kehendaki") — yaitu suka menyetubuhi anus laki-laki.
- **11:80** — (Lūṭ berkata, "Seandainya aku mempunyai kekuatan untuk menolak kalian) — kemampuan menolak keinginan kalian — (atau kalau aku dapat berlindung kepada keluarga yang kuat") — yakni keluarga yang mau menolongku — tentu aku akan menghajar kalian atas kekurangajaran kalian itu. Maka tatkala para malaikat itu melihat hal tersebut, lalu mereka mengatakan: **[TERPOTONG — kalimat berlanjut ke ayat 81; tafsir Jalalayn untuk 11:80 berakhir di tengah kalimat.]**

### §5.6 Mokhtasar

- **11:76** — Para malaikat berkata: "Wahai Ibrāhīm! Hentikanlah perdebatan tentang kaum Lūṭ ini. Karena perintah Tuhanmu telah datang untuk menimpakan azab yang telah Dia tetapkan untuk mereka. Sesungguhnya kaum Lūṭ itu akan ditimpa azab yang sangat besar. Dan azab itu tidak mungkin ditolak dengan perdebatan maupun doa."
- **11:77** — Dan tatkala para malaikat itu datang kepada Lūṭ dalam wujud laki-laki, Lūṭ merasa sedih dan dadanya terasa sesak karena khawatir terhadap kaumnya yang gemar menyalurkan syahwat dengan sesama laki-laki bukan dengan wanita. Maka Lūṭ berkata: "Ini adalah hari yang sangat sulit," karena dia mengira kaumnya akan menyerangnya untuk mendapatkan tamu-tamunya.
- **11:78** — Tiba-tiba kaum Lūṭ berdatangan ke rumah Lūṭ dengan tergopoh-gopoh. Mereka ingin melampiaskan syahwat mereka kepada tamu-tamunya. Sebelum itu mereka biasa menyalurkan hasrat seksual dengan sesama lelaki bukan dengan wanita. Lūṭ menolak keinginan kaumnya dan membela diri di hadapan tamu-tamunya: "Wahai kaumku! Mereka adalah putri-putriku yang merupakan bagian dari wanita-wanita kalian, maka nikahilah mereka! Karena wanita-wanita itu lebih suci bagi kalian daripada perbuatan keji (homoseksual). Takutlah kalian kepada Allah! Jangan mempermalukan aku di depan tamuku! Tidak adakah di antara kalian orang waras yang bisa melarang kalian melakukan perbuatan keji itu?!"
- **11:79** — Kaumnya menjawab: "Kamu sudah tahu — wahai Lūṭ — bahwa kami tidak tertarik dengan putri-putrimu dan juga wanita-wanita dari kaummu. Sesungguhnya kamu tahu apa yang kami inginkan. Kami hanya menginginkan laki-laki."
- **11:80** — Lūṭ berkata: "Seandainya aku mempunyai kekuatan untuk melawan kalian, atau mempunyai keluarga yang bisa melindungiku sehingga aku bisa menghalangi kalian dari tamu-tamuku."

### §5.7 D-1472 — D-17410

**Terjemahan-saja: 5/5. Teks-utuh: 5/5.** Strong-baru 5/5, strong-D7237 5/5, strong-UTUH-baru 5/5. "( 1)" 0× di semua kolom — aturan potong "( 1)" pertama (R-QS7-04) TIDAK berlaku. Metode: tanpa-catatan-kaki (awal-teks). Shihab vs Muntakhab utuh: 245/247, 318/320, 575/576, 189/191, 263/265 — Muntakhab lebih panjang +2 / +2 / +1 / +2 / +2 kar (total +9): di 76/77/79/80 Muntakhab menutup kutipan dengan `."` yang tidak ditutup Shihab; di 78 Muntakhab menambahkan `?` di akhir kalimat.

Rasio Shihab/R33-bersih: 1,6554 / 1,7377 / 1,8196 / 1,0216 / 1,8264. Shihab dan Muntakhab di rentang ini bernada tafsir/parafrasa, bukan terjemahan harfiah (P1458): 11:76 Shihab "janganlah kamu mengajukan keberatan dan memohon belas kasih untuk mereka" memperluas "Tinggalkanlah (perbincangan) ini"; 11:77 menambahkan "dalam bentuk pemuda-pemuda tampan" dan "khawatir... perilaku jelek kaumnya akan tertuju kepada mereka"; 11:78 menambahkan "Setelah mengetahui tetamu Nabi Lūṭ itu" dan penjelasan "sama dengan menghinakan tuan rumahnya". Apostrof: U+2019 0× dan U+0027 0× di kedua kolom (tidak ada masalah apostrof kurva/lurus seperti QS 10); keduanya memakai sirkumfleks yang sama (`Ibrâhîm`, `Lûth`).

Turunan lokal: terjemahan-saja 1.212 + 5 = **1.217/1.219**; teks-utuh 511 + 5 = **516/520** (REKONSILIASI KOORDINATOR, bila diterima).

### §5.8 Asbab — D-17411 (P1461)

**0 kandidat.** Hitungan atas seluruh `surahquran-11-76-80-parsed.json`: 'sebab' 1×, 'Sabab' 0×, 'turun' 0×, 'diturunkan' 0×, 'asbab' 0× (case-insensitive). Satu-satunya 'sebab' adalah kausal biasa di Tahlili 11:78 ("sebab menghinakan tamu sama dengan menghinakan tuan rumahnya") — BUKAN sabab nuzul. Tidak ada kandidat asbab untuk rentang ini.

### §5.9 Qiraat — D-17412 (P1460), D-17413

**TIDAK ADA catatan varian.** 'qiraat', 'kiraah', 'dibaca', 'bacaan', 'membaca', 'nasakh', 'menasakh' semuanya 0× di surahquran JSON. Qiraat non-Hafs tetap DRAF bila ada; tidak ada tabel varian dari ingatan.

**E8 tetap TERBUKA (D-17413).** E8 = "Ujaran malaikat 3:47 tanpa tutup (D-3105) — TAHAN DRAF". Hitungan di rentang: 'malaikat' 10×, 'Jibril' 0×. Malaikat memang pelaku di 11:76–77, tetapi E8 menyangkut QS 3:47 secara spesifik — rentang ini tidak menyentuh dan tidak menutup E8.

---

## §6 Temuan

- **T1 — Akar baru: 5.** dh-r-ʿ (77:9), h-r-ʿ (78:3), ʿ-ṣ-b (77:13), ḍ-y-f (78:22), r-k-n (80:10). Bukti cek silang penuh di §4.2 (0-hit `.md` + tidak ada di morph-table QS 3–10 + morph-rows-3).
- **T2 — Lokus DRAF: 1.** 78:18 `l-laha` (ʾ-l-h) — satu-satunya DRAF di rentang; 44 lokus berkonten lain TERVALIDASI.
- **T3 — Saksi baru: 1 (851).** `qablu` 78:6. `yawmun` 77:12 ditolak sebagai saksi per R-QS10-07(c); `walammā` 77:1 ditolak (T fungsi tanpa akar).
- **T4 — D-5839/D-6039 HIDUP di 7 lokus.** 76:7, 76:11, 77:2, 77:5, 78:1, 78:12, 80:8 (indeks QAC) — kedua sumber sepakat pada U+0621; normalisasi satu arah akan merusak ketujuhnya.
- **T5 — QC v4 strict 2/5, 5/5 setelah strip tatweel.** QC tatweel 6 vs Tanzil 1 (76:1, 76:4, 77:11, 78:9, 78:11, 78:12).
- **T6 — AQC strip 5/5, residu TIDAK ADA.** U+06ED 5, U+06E2 4; U+0621 7 vs 7; U+0654 1 vs 1; tatweel 1 vs 1.
- **T7 — Rujukan bernomor BENAR: 1.** Tahlili 11:78 mengutip al-Ankabūt 29:29 ("أَئِنَّكُمْ لَتَأْتُونَ الرِّجَالَ وَتَقْطَعُونَ السَّبِيلَ وَتَأْتُونَ فِي نَادِيكُمُ الْمُنكَرَ") — isi cocok dengan Tanzil 29:29, tetapi ortografi kutipan imla'i (mis. اَىِٕنَّكُمْ, السَّبِيْلَ) dan tanda waqf penutupnya ۗ, sedangkan Tanzil 29:29 memakai Uthmani (أَئِنَّكُمْ, ٱلسَّبِيلَ) dan ۖ sesudah الْمُنكَرَ. Tidak ada rujukan bernomor lain di rentang ini ('Surat' 0×, 'Lihat' 0× di seluruh parsed JSON).
- **T8 — Shihab/Muntakhab bernada tafsir.** Rasio terhadap R33-bersih 1,66 / 1,74 / 1,82 / 1,02 / 1,83; keduanya memperluas dengan penjelasan dan konteks yang tidak ada di terjemahan harfiah (lihat §5.7).
- **T9 — Qiraat TIDAK ADA, asbab 0 kandidat.** E8 tetap TERBUKA.
- **T10 — Lema baru: 11 vs QS 3–9** (14 vs QS 3–4). Daftar di §4.5.
- **T11 — Jebakan adaptasi skrip (dicatat agar tidak terulang).** (a) Run pertama analisis mengecualikan r-k-n secara keliru karena glob QS 11 mencakup morph-table rentang ini sendiri yang baru ditulis — diperbaiki: hanya lokus QS 11 ayat < 76 yang dihitung "lama". (b) Indeks kata mentah AQC/Tanzil ≠ indeks QAC bila waqf mendahului — D-5839/D-6039 harus dikonversi (76: waqf sesudah kata 4 dan 9; 78: sesudah kata 9, 16, 22). (c) Nama berkas adaptasi yang sempat tertinggal dan sudah diperbaiki: `bimas-site-10-76-80.html`, `qc-10-`/`aqc-10-`/`aqc-id-10-`/`sora-10`, regex `Chapter \(10\)`, label cetak `10:`, cek Hamka yang menghitung "Yunus" bukan "Hud", label Tahlili `9:{a}` → `11:{a}`. (d) Ketegangan status PN: `yāib'rāhīmu` dicatat PN fungsi mengikuti template 10:76–80, padahal preseden QS 5/7 memakai 'nama diri' — lihat Q571.
- **T12 — Rentang tengah surah, Juz 12.** Juz 12 dimulai di 11:6; Juz 12 s.d. 11:80 = 1.226 token (Tanzil 11:6–80). Verifikasi silang: morph-table QS 11 ayat 6–75 = 1.149 + 77 = 1.226. Selisih morph-table QS 11 ayat 1–75 (1.220) vs Tanzil 11:1–75 (1.224) = 4, persis basmalah di 11:1 (morph-table-11-1-5 mencatat 10 baris untuk ayat 1, bukan 14) — BUKAN selisih.

---

## §7 Qurano — D-17409 (P1459)

Rasio (kata, Qurano vs Wajiz): 0,9640 / 0,9347 / 0,9702 / 0,9677 / **0,8116**. Panjang kar Qurano vs Wajiz: 473/472, 686/683, 804/803, 463/463, 236/237.

Selisih semuanya berupa kutip/spasi/tokenisasi, bukan isi:

- 11:76 — `"Wahai` vs `“Wahai`; `datang .` vs `datang.`
- 11:77 — `Kami ,` vs `Kami,`; `kehadiran- nya` vs `kehadiran-nya`; `berkata , "Sungguh,` vs `berkata, “Sungguh,`; `sulit,"` vs `sulit,”`
- 11:78 — `"Wahai` vs `“Wahai`; `baik ku` vs `baikku`; `munkar?"` vs `munkar?”`
- 11:79 — `"Sesungguhnya` vs `“Sesungguhnya`; `nafsu?"` vs `nafsu?”`
- 11:80 — `(Nabi Lut)` vs `( Nabi Lut )` (spasi di dalam kurung — penyebab utama rasio terendah); `"Sekiranya` vs `“Sekiranya`; `kuat ,` vs `kuat,`; `ini."` vs `ini.”`

**BLEED: TIDAK ADA.** Tiap halaman qurano kanonis ke ayatnya sendiri (`https://qurano.com/id/11-hud/ayat-76/` s.d. `ayat-80/`), dan isi ringkasnya cocok dengan ayatnya. **Kontaminasi XML Word: TIDAK ADA** (`w:` 0×, `mso` 0× di kelima halaman; 2× "Word" per halaman hanyalah frasa "Word by Word" pada meta description). **P1459:** rasio 11:80 (0,8116) adalah yang terendah di rentang ini, tetapi penyebabnya hanya spasi kurung `( Nabi Lut )` dan tanda kutip — bukan BLEED dan bukan selisih isi.

---

## §8 Paralelisme D-1503 — D-17414

Dijalankan penuh (`paralel-11-76-80.py`). **Strip-rub: groups 98, pairs 773. Keep-rub: groups 97, pairs 772 — TIDAK BERUBAH** dari baseline QS 10.

Kelima ayat masing-masing grup ukuran 1: (11,76), (11,77), (11,78), (11,79), (11,80) — tidak ada pasangan paralel baru di dalam rentang.

Frasa unik per ayat (2-kata / 3-kata): 11:76 9/10; 11:77 3/4; 11:78 17/23; 11:79 8/10; 11:80 7/8 — total 44/55. Frasa unik maksimal 4+: tiap ayat utuh (14, 13, 26, 13, 11 kata).

Tautan ≥2 ayat (2–3 kata) yang menonjol:

- **11:77 ↔ 29:33 (kisah Lūṭ yang sama):** `jāat rusulunā lūṭan`, `rusulunā lūṭan sīa`, `lūṭan sīa bihim`, `sīa bihim waḍāqa`, `bihim waḍāqa bihim`, `waḍāqa bihim dharʿan` — rantai 3-kata yang sama persis di kedua ayat (juga `jāat rusulunā` dengan 11:69 dan 29:31; `walammā jāat` dengan 29:31).
- **11:78 ↔ 15:69 (kisah Lūṭ di al-Ḥijr):** `hāulāi banātī`, `walā tukh'zūni`, `l-laha walā tukh'zūni`.
- **11:76 ↔ 11:101:** `jāa amru rabbika`; **11:76 ↔ 12:29:** `aʿriḍ ʿan hādhā`; **11:78 ↔ 12:80:** `wamin qablu`.
- **11:79 ↔ 17:102 / 21:65:** `laqad ʿalim'ta mā`. **11:80 ↔ 39:58:** `law anna lī`.

---

## §9 Penutup

### §9.1 Tabel verifikasi

| Butir | D | Hasil |
|---|---|---|
| Arab Tanzil + SHA per ayat | D-17381 | Berkas COCOK; 5 SHA tercatat |
| NTOK 77; karakter 628 | D-17382 | 14/13/26/13/11; 126/101/239/92/70 |
| Transliterasi SKB 1987 | D-17383 | Skrip + 13 selisih vs QAC |
| Waqf 5 (ۖ×4, ۚ×1) | D-17384 | Per ayat tercatat |
| Codepoint; tatweel 1 lokus | D-17385 | U+06E0 0; codepoint baru 0 |
| Bimas 403 / 200 | D-17386 | md5 IDENTIK QS 7–10 / QS 10 |
| Bayna 404 | D-17387 | md5 BERBEDA dari QS 10 |
| Saheeh 900 mentah / 813 bersih | D-17388 | sup 0/1/2/0/0 |
| R33 1.005 mentah / 976 bersih | D-17389 | sup 0/1/0/0/0 |
| Pra-2019 1.029 kar | D-17390 | — |
| Rasio difflib 0,52–0,73 | D-17391 | — |
| Tanda akhir ayat | D-17392 | sama 76, 78; beda 77, 79, 80 |
| §3.5 DRAF | D-17393 | P1455 |
| QC v4 strict 2/5, strip 5/5 | D-17394 | tatweel QC 6 vs Tanzil 1 |
| AQC strip 5/5, residu 0 | D-17395 | U+06ED 5, U+06E2 4 |
| D-5839/D-6039 7 lokus | D-17396 | P1462 |
| Mushaf 230/189/23/92/12 | D-17397 | QC + AQC sepakat 5/5 |
| Morfologi 77 token | D-17398 | berkonten 45 (T44 D1) + fungsi 32 |
| 36 akar / 37 lema | D-17399 | s-w-ʾ berlema ganda |
| 5 akar baru | D-17400 | dh-r-ʿ, h-r-ʿ, ʿ-ṣ-b, ḍ-y-f, r-k-n |
| 1 lokus DRAF | D-17401 | 78:18 l-laha |
| Saksi 851 | D-17402 | qablu 78:6 |
| 14 lema tanpa preseden QS 3–4 | D-17403 | 11 baru vs QS 3–9 |
| Keputusan kelas | D-17404 | 17 keputusan tercatat |
| Tabel per lokus 77 baris | D-17405 | — |
| Hamka KOSONG | D-17406 | P1456 |
| Mishbah KOSONG; F-334 95 | D-17407 | P1457 |
| Panjang tafsir | D-17408 | Tahlili 3.420/466 dst. |
| Qurano 0,96/0,93/0,97/0,97/0,81 | D-17409 | P1459; BLEED 0; XML 0 |
| D-1472 5/5 + 5/5 | D-17410 | "( 1)" 0× |
| Asbab 0 kandidat | D-17411 | P1461 |
| Qiraat 0; E8 TERBUKA | D-17412, D-17413 | P1460 |
| D-1503 98/773, 97/772 | D-17414 | TIDAK BERUBAH |
| Rujukan 29:29 BENAR | D-17415 | ortografi kutipan imla'i |
| Jebakan adaptasi skrip | D-17416 | T11 |
| Kasus khusus rentang | D-17417 | T12 |
| Rekap serah terima | D-17418 | §9.3 |

### §9.2 Pertanyaan terbuka

- **P1455** — §3.5 tetap DRAF: Bimas tidak dapat dipakai sebagai pembanding ketiga (403). Apakah perbandingan R33 vs pra-2019 dengan AQC saja cukup, atau §3.5 menunggu sumber ketiga?
- **P1456** — Hamka TIDAK ADA untuk QS 11 (sumber lokal berakhir di QS 4). Apakah ada sumber Hamka lain, atau §5.1 tetap KOSONG untuk seluruh QS 11?
- **P1457** — Mishbah TIDAK ADA untuk QS 11 (sumber lokal berakhir di pertengahan 4:153). Sama seperti P1456; F-334 tetap 95.
- **P1458** — Shihab/Muntakhab bernada tafsir/parafrasa (rasio 1,66–1,83, kecuali 11:79 1,02). Apakah kolom ini tetap dipakai untuk D-1472 teks-utuh, atau perlu penanda nada?
- **P1459** — Qurano 11:80 rasio 0,8116 (terendah) — penyebab hanya spasi kurung dan tanda kutip. Apakah ambang rasio Qurano perlu diturunkan untuk kasus seperti ini, atau tetap dicatat sebagai anomali?
- **P1460** — Qiraat: TIDAK ADA catatan varian di rentang ini. Tetap DRAF bila muncul di rentang lain?
- **P1461** — Asbab: 0 kandidat; satu-satunya 'sebab' adalah kausal biasa. Apakah perlu pencarian asbab di luar surahquran untuk kisah Lūṭ ini?
- **P1462** — D-5839/D-6039 HIDUP di 7 lokus. Apakah ketujuh lokus ini perlu ditandai di morph-table, atau cukup di dossier?
- **Q569** — Saksi 851 untuk `qablu` 11:78:6 (N-temporal, akar q-b-l TERVALIDASI; preseden saksi 658 dan 697). Disetujui?
- **Q570** — `walammā` 77:1 dicatat CONJ fungsi (tag pertama CONJ, kedua T), menyimpang dari preseden REM untuk `falammā`. Apakah CONJ dipertahankan, atau diseragamkan ke REM/T?
- **Q571** — `yāib'rāhīmu` 76:1 dicatat PN fungsi mengikuti template 10:76–80, sedangkan preseden QS 5/7 memakai PN 'nama diri'. Mana yang menjadi standar lab untuk nama diri bervokatif?
- **Q572** — Akar `r-k-n`: lokus pertama 11:80:10 (`ruk'nin`, N, lema `rukn`), BUKAN 11:113:2 (`tarkanū`, V, lema `rakana`). Disetujui bahwa rentang 111–115 TIDAK BOLEH mengklaim r-k-n sebagai akar baru?

### §9.3 Serah terima

- **Rentang berikutnya:** 11:81–85.
- **Nomor berikutnya (dalam blok tugas ini):** D-17419 (D-17419–17440 tidak terpakai, 22 nomor); P1463; Q573; saksi bebas 852.
- **Angka awal untuk rentang berikutnya (turunan lokal, REKONSILIASI KOORDINATOR):** total lab 28.188 token (bila 11:76–80 diterima); akar lab 902 (892 T, 10 D); saksi bebas 852; waqf 2.016; D-1472 terjemahan-saja 1.217/1.219, teks-utuh 516/520; Bimas gagal 237, lubang 1.169 ayat; Juz 12 s.d. 11:80 = 1.226 token.
- **Peringatan koordinator:** (1) rentang 11:111–115 TIDAK BOLEH mengklaim r-k-n sebagai akar baru (lokus pertama 80:10); (2) morph-table-11-111-115.json sudah mencatat `r-k-n` di 11:113:2 — perlu penanda bahwa itu BUKAN lokus pertama; (3) Bimas dan Bayna tetap gagal dengan pola yang sama — jangan andalkan keduanya untuk rentang berikutnya tanpa bukti baru.

### §9.4 Koreksi

Tidak ada koreksi terhadap dossier rentang lain dalam pekerjaan ini. Satu catatan untuk koordinator: morph-table QS 11 ayat 1–75 berjumlah 1.220 baris vs Tanzil 1.224 token — selisih 4 adalah basmalah di 11:1 (bukan kesalahan), terverifikasi di T12.

---

## Berkas kerja

- `dossier-al-hud-11-76-80.md` — dossier ini
- `morph-table-11-76-80.json` — 77 baris, satu per token QAC
- `morph-rows-11-76-80.json` — baris mentah hasil parse QAC
- `d1472-ulang-11-76-80.py` + `d1472-ulang-11-76-80.out` + `d1472-ulang-11-76-80.json` — D-1472 ulang
- `surahquran-11-76-80-parsed.json` + `surahquran-11-76-80-parsed.json.bak` — tafsir terurai (`.bak` byte-identik, md5 `f7c9e3c2bfad72fc9568887f69e31983`)
- `fetch-11-76-80-web.py` + `fetch-11-76-80-web.out` — fetch QC/AQC/surahquran/Qurano/Bimas/Bayna
- `fetch-11-76-80-qac.py` + `fetch-11-76-80-qac.log` — fetch QAC 77/77
- `parse-qac-11-76-80.py` + `parse-qac-11-76-80.out` — parse QAC + QC/AQC
- `translit-11-76-80.py` + `translit-11-76-80.out` — transliterasi SKB 1987
- `analisis-11-76-80.py` + `analisis-11-76-80.out` — morfologi + akar baru + saksi
- `analisis-tafsir-11-76-80.py` + `analisis-tafsir-11-76-80.out` — panjang tafsir, asbab, qiraat
- `paralel-11-76-80.py` + `paralel-11-76-80.out` — D-1503
- `prompt-crosscheck-gemini-11-76-80.md` — 10 klaim verifikasi (ditulis saja, TIDAK dikirim)
- `prompt-crosscheck-openclaw-11-76-80.md` — 10 klaim verifikasi (ditulis saja, TIDAK dikirim)
