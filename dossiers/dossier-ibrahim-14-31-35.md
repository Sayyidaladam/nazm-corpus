# Dossier Ibrahim (QS 14) — Rentang 14:31–35

**Surah:** Ibrahim (QS 14) · **Rentang:** 14:31–35 (5 ayat) · **Tanggal kerja:** 2026-12-10
**Pekerja:** subagent dossier QS 14 (rentang 14:31–35) · **Koordinator:** parent orchestrator
**Alokasi nomor rentang ini:** D-20261–D-20320 (terpakai D-20261–D-20298; D-20299–D-20320 tidak terpakai) · P1839–P1846 · Q761–Q764 · saksi ẓarf 1284–1293 (semuanya tidak terpakai — §4.4)
**Status berkas:** SELESAI — siap diserahkan ke koordinator. JANGAN push (instruksi tugas). JANGAN bangun prototipe. Prompt cross-check hanya ditulis, tidak dikirim.

## §1 Pendahuluan

Rentang 14:31–35 adalah lima ayat QS 14 (ayat 31–35 dari 52 ayat). Isinya: perintah mendirikan salat dan berinfak sebelum datang hari yang tak ada lagi jual beli dan persahabatan (14:31), nikmat Allah — penciptaan langit dan bumi, hujan, buah-buahan, kapal, dan sungai (14:32), penundukan matahari, bulan, malam, dan siang (14:33), pemberian Allah atas segala yang dimohon dan nikmat yang tak terhitung, sedang manusia sangat zalim dan sangat ingkar (14:34), serta doa Nabi Ibrahim agar Mekah dijadikan negeri yang aman dan ia beserta anak cucunya dijauhkan dari menyembah berhala (14:35). Ayat 14:34 membuka halaman baru (260); pergantian rukuk terjadi di 14:35 (D-20277).

Baseline QS 14 dihitung programatis dari berkas Tanzil: mentah 889 kata − 55 tanda waqf − 4 basmalah = **830 token harapan** (D-20261, §3.1). QS 14 PUNYA basmalah (hanya di 14:1; rentang ini bukan pembuka surah). Rentang ini menyumbang **83 token** (D-20262).

Hamka dan Mishbah **TIDAK ADA** untuk QS 14 (§5.1, §5.2; P1840, P1841). Bimas gagal (403 + 000) dan Bayna.co mati (404) — keduanya direkam buktinya, bukan dikarang (§3.2, §3.3; P1839). Terjemahan Kemenag 2019 (§3.5) berstatus **DRAF** karena sumber terjemahan resmi (Bimas) tidak dapat diakses; teks R33 yang dipakai berasal dari Quran.com (tr33) dan disilang dengan pra-2019 (AQC id.indonesian).

### Tabel ringkasan angka rentang

| Ukuran | 14:31 | 14:32 | 14:33 | 14:34 | 14:35 | Total |
|---|---|---|---|---|---|---|
| Token QAC (NTOK) | 21 | 25 | 9 | 15 | 13 | **83** |
| Karakter Arab (Tanzil) | 179 | 231 | 92 | 132 | 115 | **749** |
| Tanda waqf | 0 | 2 | 1 | 2 | 0 | **5** |
| Token berkonten (T/D) | 14 (11/3) | 17 (15/2) | 7 (7/0) | 10 (9/1) | 10 (9/0 + 1 nama diri) | **58 (51/6 + 1 nama diri)** |
| Token fungsi | 7 | 8 | 2 | 5 | 3 | **25** |
| Akar berbeda | — | — | — | — | — | **46** |
| Lema berbeda | — | — | — | — | — | **51** |
| Akar baru | 0 | 0 | 0 | 1 (ḥ-ṣ-y) | 0 | **1** |
| Saksi ẓarf baru | 0 | 0 | 0 | 0 | 0 | **0** |
| D-1472 terjemahan-saja | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | **5/5** |
| D-1472 teks-utuh | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | **5/5** |
| Saheeh bersih (kar) | 225 | 240 | 114 | 193 | 145 | **917** |
| Kemenag 2019 R33 (kar) | 257 | 314 | 142 | 227 | 168 | **1.108** |
| Tahlili (kar/kata) | 8.218/1.165 | 7.339/1.010 | 2.922/400 | 1.305/177 | 8.719/1.202 | **28.503/3.954** |
| Wajiz (kar/kata) | 545/72 | 704/100 | 377/54 | 416/57 | 364/53 | **2.406/336** |
| Jalalayn (kar/kata) | 358/50 | 473/72 | 317/52 | 503/75 | 460/69 | **2.111/318** |
| Mokhtasar (kar/kata) | 496/69 | 410/55 | 206/29 | 380/52 | 378/54 | **1.870/259** |
| Shihab (kar/kata) | 322/41 | 466/65 | 238/34 | 378/54 | 284/38 | **1.688/232** |
| Muntakhab (kar/kata) | 323/41 | 467/65 | 239/34 | 379/54 | 285/38 | **1.693/232** |

Angka kumulatif di dossier ini (total lab, Juz 13, Bimas kumulatif, D-1472 kumulatif, waqf kumulatif) semuanya **turunan lokal bertag "REKONSILIASI KOORDINATOR"** — koordinator yang menetapkan angka resmi.

## §2 Metode

Sumber dan prosedur mengikuti pola dossier QS 13 (contoh: `dossier-ar-ra-d-13-31-35.md`, §1–§9 + Berkas kerja) dan standar lab:

1. **Teks Arab** hanya dari `tanzil/quran-uthmani-txt2.txt`, SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — **COCOK** (terverifikasi 2026-12-10). Diambil programatis; SHA-256 per ayat tercantum di §3.1. Arab tidak diketik tangan; encoding Tanzil tidak dinormalisasi; tatweel tidak disalin dari Quran.com.
2. **Morfologi** dari QAC Leeds (rute `wordmorphology.jsp`), fetch 83/83, bad=[]; disilang Bayna.co/Quran.com bila tersedia — keduanya tidak tersedia untuk rentang ini (Bayna 404; Quran.com tidak dipakai sebagai sumber Arab). Nomor kata AQC dikonversi ke nomor morph bila ada waqf sebelumnya.
3. **Terjemahan terkunci:** Kemenag 2019 + Saheeh International. Transliterasi SKB 1987; bentuk yang dipakai adalah bentuk QAC (26 selisih skrip-vs-QAC dicatat di §3.1).
4. **Status jujur:** TERVALIDASI atau DRAF. Kartu tafsir kosong tidak diisi dari tafsir lain. Qiraat non-Hafs seluruhnya DRAF, tanpa tabel varian dari ingatan.
5. **Token = token QAC.** Tanda waqf (ۚ U+06DA, ۖ U+06D6, ۗ U+06D7, ۞ U+06DE, ۘ U+06D8) dihitung sebagai waqf, BUKAN token.
6. **Cek akar baru ORDER-AWARE** atas SEMUA morph-table/morph-rows QS 3–13 + morph-rows-14 paralel + cek pola eksak atas berkas `.md` (kecuali `dossier-14-*.md` yang ditulis paralel). Sebutan FP di dossier lain BUKAN atestasi (pelajaran QS 12 K2).
7. **Kriteria saksi:** lokus temporal/ẓarf berakar TERVALIDASI → saksi; T murni fungsi tanpa akar → BUKAN saksi; nama diri tanpa akar → 'nama diri' (R-QS11-11).
8. **REF_PAT** untuk rujukan Tahlili — **PERBAIKAN WAJIB diterapkan:** pola menangkap ‘ U+2018 (QS 13 melewatkan "( al-‘Ankabūt/29: 65)" karena pola lama tak memuat U+2018; disertakan ʿ U+02BF / ʾ U+02BE / ‘ U+2018). Di rentang ini pola baru menangkap 6 rujukan bernomor, termasuk "( al-‘Ankabūt/29: 45 )" (D-20295).
9. **D-1472** diukur terjemahan-saja (D-7540) + teks-utuh per ayat dengan skrip `d1472-ulang-14-31-35.py`; direkam apa adanya, tidak diputuskan sendiri bila ada kegagalan.
10. **D-1503** cek paralelisme ayat-utuh (`paralel-14-31-35.py`); header historis skrip dicatat sebagai baseline, bukan angka baru — **namun ada selisih 1 grup/pasangan vs rekonsiliasi QS 13 §8; TIDAK dikoreksi, diserahkan ke koordinator (P1846, §8)**.
11. Perintah verifikasi aman exit code (`grep -c ... || true`, `diff ... || true`); nilai dari hitungan/output, bukan exit code.

**Angka awal rentang ini (dari rekonsiliasi QS 13 §8, tugas koordinator):** D-19901, P1791, Q737, saksi 1224, waqf 2.339, token lab 32.658, akar 981 (971 T, 10 D), Juz 13 berjalan 1.783, Bimas 293/1.441, D-1472 1.488/1.491 (terjemahan-saja) dan 783/789 (teks-utuh). F-334 = 95. E8 TERBUKA. D-48 KONFLIK. **QS 14 PUNYA basmalah** (hanya QS 9 yang tidak); batas Juz 13/14 ada DI DALAM QS 14 — ditentukan koordinator QS 14 dari QC, jangan diasumsikan.

**Jebakan adaptasi skrip rentang ini (D-20296; pelajaran untuk pekerja berikutnya):**
- (a) `fetch-14-31-35-qac.py` hasil sed dari pola QS 13 mengubah NTOK 32:13 → 32:14 (sed `13→14` mengenai angka 13) — diperbaiki manual ke `{31:21, 32:25, 33:9, 34:15, 35:13}` sebelum fetch; fetch 83/83.
- (b) `fetch-14-31-35-web.py` hasil sed membawa slug Qurano artefak `14-ar-ra-d` — diganti `14-ibrahim` sebelum fetch; langsung 200 kelima ayat (tanpa 404 percobaan).
- (c) `translit-14-31-35.py`: sed mengubah referensi ke `translit-4-141-145.py` (berkas QS 4 lain yang strukturnya beda — SyntaxError saat `exec`) — diperbaiki ke `translit-4-131-135.py`.
- (d) `paralel-14-31-35.py`: tiga dict NTOK bawah masih QS 13 (`{31: 51, 32: 14, 33: 39, 34: 14, 35: 19}`) — IndexError pada `WQ`; diperbaiki ke QS 14, `.out` diulang penuh. Angka di dossier ini dari run yang sudah benar.
- (e) Bimas attempt endpoints (`quran.kemenag.go.id/api/v1/*` + site) mengembalikan **000 tanpa berkas** (berbeda dari QS 13 yang 200, 4.999 byte) — dicatat apa adanya, bukan dikarang.
- (f) `analisis-tafsir-14-31-35.py`: REF_PAT2 diperbaiki (tambah ‘ U+2018) — menangkap 6 rujukan bernomor termasuk pola yang dilewatkan QS 13; lihat §9.4(b) untuk implikasi ke dossier QS 13.

## §3 Teks dan terjemahan

### §3.1 Arab Tanzil + transliterasi (D-20261, D-20262, D-20263, D-20264, D-20265)

Teks Arab di bawah ini disalin programatis dari berkas Tanzil (bukan ketikan tangan) dan diverifikasi SHA-256 per ayat. Transliterasi memakai bentuk QAC (SKB 1987).

| Ayat | Token | Kar Arab | Waqf | SHA-256 (Tanzil) |
|---|---|---|---|---|
| 14:31 | 21 | 179 | — (0) | `29306dfdeb2559fb0e29ad6c5e9bdaa08a297e2d6075fa47d895edd0c1a98365` |
| 14:32 | 25 | 231 | ۖ×2 (2) | `e25dec4c06bd97591110e63993b851597bd87639e9baab03a605b75b4256018b` |
| 14:33 | 9 | 92 | ۖ×1 (1) | `9b62e1f2b584bf5f05d40d1c338f4bc22f89e9e8f7d17a6255177fd3ebd4580b` |
| 14:34 | 15 | 132 | ۚ×1, ۗ×1 (2) | `f4171acba30916c9bb0ebf8ebe7dfd93743a4e0aa700aaeaa00033976c4f477b` |
| 14:35 | 13 | 115 | — (0) | `a8cbb3c3b5384f2c434eb3e6393f2a68ed307534c197071425c610f527023373` |
| **Total** | **83** | **749** | **5** | — |

Waqf rentang (dari `parse-qac-14-31-35.out`): ۖ 3, ۚ 1, ۗ 1 — **total 5**. Waqf kumulatif s.d. 13:43 = 2.339 (terverifikasi programatis dari Tanzil — cocok dengan rekonsiliasi) → turunan lokal +5 = **2.344** (REKONSILIASI KOORDINATOR).

**14:31 (21 token):**
قُل لِّعِبَادِىَ ٱلَّذِينَ ءَامَنُوا۟ يُقِيمُوا۟ ٱلصَّلَوٰةَ وَيُنفِقُوا۟ مِمَّا رَزَقْنَٰهُمْ سِرًّا وَعَلَانِيَةً مِّن قَبْلِ أَن يَأْتِىَ يَوْمٌ لَّا بَيْعٌ فِيهِ وَلَا خِلَٰلٌ

Transliterasi (QAC): qul liʿibādiya alladhīna āmanū yuqīmū l-ṣalata wayunfiqū mimmā razaqnāhum sirran waʿalāniyatan min qabli an yatiya yawmun lā bayʿun fīhi walā khilālun

**14:32 (25 token):**
ٱللَّهُ ٱلَّذِى خَلَقَ ٱلسَّمَٰوَٰتِ وَٱلْأَرْضَ وَأَنزَلَ مِنَ ٱلسَّمَآءِ مَآءً فَأَخْرَجَ بِهِۦ مِنَ ٱلثَّمَرَٰتِ رِزْقًا لَّكُمْ ۖ وَسَخَّرَ لَكُمُ ٱلْفُلْكَ لِتَجْرِىَ فِى ٱلْبَحْرِ بِأَمْرِهِۦ ۖ وَسَخَّرَ لَكُمُ ٱلْأَنْهَٰرَ

Transliterasi (QAC): al-lahu alladhī khalaqa l-samāwāti wal-arḍa wa-anzala mina l-samāi māan fa-akhraja bihi mina l-thamarāti riz'qan lakum wasakhara lakumu l-ful'ka litajriya fī l-baḥri bi-amrihi wasakhara lakumu l-anhāra

**14:33 (9 token):**
وَسَخَّرَ لَكُمُ ٱلشَّمْسَ وَٱلْقَمَرَ دَآئِبَيْنِ ۖ وَسَخَّرَ لَكُمُ ٱلَّيْلَ وَٱلنَّهَارَ

Transliterasi (QAC): wasakhara lakumu l-shamsa wal-qamara dāibayni wasakhara lakumu al-layla wal-nahāra

**14:34 (15 token):**
وَءَاتَىٰكُم مِّن كُلِّ مَا سَأَلْتُمُوهُ ۚ وَإِن تَعُدُّوا۟ نِعْمَتَ ٱللَّهِ لَا تُحْصُوهَآ ۗ إِنَّ ٱلْإِنسَٰنَ لَظَلُومٌ كَفَّارٌ

Transliterasi (QAC): waātākum min kulli mā sa-altumūhu wa-in taʿuddū niʿ'mata l-lahi lā tuḥ'ṣūhā inna l-insāna laẓalūmun kaffārun

**14:35 (13 token):**
وَإِذْ قَالَ إِبْرَٰهِيمُ رَبِّ ٱجْعَلْ هَٰذَا ٱلْبَلَدَ ءَامِنًا وَٱجْنُبْنِى وَبَنِىَّ أَن نَّعْبُدَ ٱلْأَصْنَامَ

Transliterasi (QAC): wa-idh qāla ib'rāhīmu rabbi ij'ʿal hādhā l-balada āminan wa-uj'nub'nī wabaniyya an naʿbuda l-aṣnāma

**Baseline QS 14 (D-20261):** raw split total QS 14 = 889; tanda waqf standalone 55; basmalah 4 kata (14:1). 889 − 55 − 4 = **830 token harapan** (hitungan programatis atas Tanzil; konfirmasi QAC per-ayat penuh se-surah adalah pekerjaan koordinator QS 14 — rentang ini sendiri 83/83 cocok dengan QC dan QAC).

**Selisih skrip-vs-QAC (D-20263): 26 selisih** dihitung programatis (perbandingan baris transliterasi `translit-14-31-35.out` dengan bentuk pertama `tokenline` tiap baris `morph-rows-14-31-35.json`). Dossier memakai bentuk QAC. Daftar lengkap (skrip → QAC):
- 14:31 (2): 31:6 `lṣalawāta` → `l-ṣalata`; 31:15 `yaʾtiya` → `yatiya`.
- 14:32 (10): 32:1 `llāhu` → `al-lahu`; 32:4 `lsamāwāti` → `l-samāwāti`; 32:8 `lsamāʾi` → `l-samāi`; 32:9 `māʾan` → `māan`; 32:13 `lthamarāti` → `l-thamarāti`; 32:14 `rizqan` → `riz'qan`; 32:16 `wasakhkhara` → `wasakhara`; 32:18 `l-fulka` → `l-ful'ka`; 32:23 `wasakhkhara` → `wasakhara`; 32:25 `lanhāra` → `l-anhāra`.
- 14:33 (5): 33:1 `wasakhkhara` → `wasakhara`; 33:3 `lshamsa` → `l-shamsa`; 33:5 `dāʾibayni` → `dāibayni`; 33:6 `wasakhkhara` → `wasakhara`; 33:8 `allayla` → `al-layla`.
- 14:34 (6): 34:5 `saʾaltumūhu` → `sa-altumūhu`; 34:8 `niʿmata` → `niʿ'mata`; 34:9 `llāhi` → `l-lahi`; 34:11 `tuḥṣūhā` → `tuḥ'ṣūhā`; 34:13 `linsāna` → `l-insāna`.
- 14:35 (4): 35:3 `ibrāhīmu` → `ib'rāhīmu`; 35:5 `ijʿal` → `ij'ʿal`; 35:9 `wa-jnubnī` → `wa-uj'nub'nī`; 35:13 `laṣnāma` → `l-aṣnāma`.
- Pola selisih: (i) skrip menulis hamzah sebagai ʾ (U+02BE) sedangkan QAC memakai apostrof lurus (') atau menghilangkannya (`yaʾtiya` → `yatiya`, `māʾan` → `māan`, `dāʾibayni` → `dāibayni`); (ii) skrip menggabung prefiks l- (`lsamāwāti`, `lanhāra`, `llāhu`) sedangkan QAC memakai tanda hubung (`l-samāwāti`, `l-anhāra`, `al-lahu`); (iii) skrip menggandakan syaddah asimilasi (`wasakhkhara` vs QAC `wasakhara` — 4×, semuanya *sakhkhara*); (iv) `lṣalawāta` (skrip, dari wazan ṣalāh) vs `l-ṣalata` (QAC); (v) `wa-jnubnī` vs `wa-uj'nub'nī` (hamzah awal bentuk IV).

**Codepoint rentang (D-20265; dari `analisis-14-31-35.out`):** syaddah 29, dagger-alif 11, waslah 21, maddah 4, sukun 37, U+06DF 4, fathatan 5, dammatan 5, U+06E6 2, U+0621 5; kasratan 0, U+06E2 0, U+06E5 0, U+06ED 0, U+0654 0, tatweel 0, U+06E0 0, U+06E7 0. Per ayat:
- 14:31: syaddah 7, waslah 2, U+06DF 3, U+0621 1, dagger-alif 3, sukun 6, fathatan 2, dammatan 3.
- 14:32: syaddah 8, waslah 9, dagger-alif 4, sukun 13, maddah 2, U+0621 2, fathatan 2, U+06E6 2.
- 14:33: syaddah 5, waslah 4, sukun 4, maddah 1.
- 14:34: dagger-alif 2, U+0621 1, syaddah 6, sukun 4, U+06DF 1, waslah 2, maddah 1, dammatan 2.
- 14:35: sukun 10, dagger-alif 2, syaddah 3, waslah 4, fathatan 1, U+0621 1.
- Codepoint baru vs Surah 2: **[] (tidak ada)**.
- Tanzil rentang ini **tanpa tatweel** (0 lokus) — berbeda dari QS 13 yang bertatweel 3 lokus.

### §3.2 Bimas (D-20266; P1839)

**GAGAL — direkam buktinya, bukan dikarang.** Fetch `fetch-14-31-35-web.py`:
- Bimas web-api: **403**, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — **identik** dengan rentang lalu (berkas `bimas-14-31-35-webapi-verses.json`, `bimas-14-31-35-webapi-quran.json`; isi `{"code":403,"message":"Forbidden"}`).
- Bimas attempt/site (`quran.kemenag.go.id/api/v1/ayat/14/31`, `/api/v1/quran/14/31`, `/quran/14/31`): **000, tanpa berkas** (curl gagal koneksi; tidak ada berkas yang tertulis) — **berbeda** dari QS 13 yang 200, 4.999 byte (D-20296(e)).
- Konsekuensi: terjemahan Kemenag 2019 tidak dapat diukur dari sumber resmi; §3.5 berstatus **DRAF** dan memakai teks R33 dari Quran.com (tr33) yang disilang pra-2019 (AQC id.indonesian). Bimas kumulatif tetap 293 gagal / 1.441 ayat (tidak bertambah angka baru; rentang ini 5 ayat gagal — REKONSILIASI KOORDINATOR).

### §3.3 Bayna.co (D-20267)

**MATI — 404**, 5.419 byte, md5 `b5175b214c2861308ccc3db22cc3e815` (berkas `bayna-14-31-35.html`; halaman `404: Not Found`). Tidak dapat dipakai sebagai silang morfologi QAC untuk rentang ini.

### §3.4 Saheeh International (D-20268)

Teks dari Quran.com tr20 (berkas `qc-14-31-35/qc-14-*.json`). Mentah 225 / 269 / 114 / 251 / 145 = **1.004 kar**; bersih sesudah strip `<sup>` 225 / 240 / 114 / 193 / 145 = **917 kar**. `<sup>` 3: 14:32 ×1 (fn 196575), 14:34 ×2 (fn 196577, 196576). Teks bersih per ayat:

- **14:31:** "[O Muḥammad], tell My servants who have believed to establish prayer and spend from what We have provided them, secretly and publicly, before a Day comes in which there will be no exchange [i.e., ransom], nor any friendships."
- **14:32:** "It is Allāh who created the heavens and the earth and sent down rain from the sky and produced thereby some fruits as provision for you and subjected for you the ships to sail through the sea by His command and subjected for you the rivers."
- **14:33:** "And He subjected for you the sun and the moon, continuous [in orbit], and subjected for you the night and the day."
- **14:34:** "And He gave you from all you asked of Him. And if you should count the favor [i.e., blessings] of Allāh, you could not enumerate them. Indeed, mankind is [generally] most unjust and ungrateful."
- **14:35:** "And [mention, O Muḥammad], when Abraham said, "My Lord, make this city [i.e., Makkah] secure and keep me and my sons away from worshipping idols."

### §3.5 Kemenag 2019 (D-20269, D-20270, D-20271, D-20272, D-20273; P1839)

**Status: DRAF** — sumber resmi (Bimas) gagal (§3.2). Teks R33 dari Quran.com tr33; pra-2019 dari AQC id.indonesian (`aqc-id-14-*.json`).

| Ayat | R33 (kar) | Pra-2019 (kar) | Rasio difflib R33 vs pra | Tanda akhir R33 | Tanda akhir pra |
|---|---|---|---|---|---|
| 14:31 | 257 | 277 | 0,7378 | persahabatan." | persahabatan. (**BEDA**) |
| 14:32 | 314 | 334 | 0,5988 | bagimu. | sungai-sungai. (**BEDA**) |
| 14:33 | 142 | 149 | 0,8797 | bagimu. | siang. (**BEDA**) |
| 14:34 | 227 | 247 | 0,7257 | Allah). | Allah). (sama) |
| 14:35 | 168 | 176 | 0,9244 | berhala. | berhala-berhala. (**BEDA**) |
| **Total** | **1.108** | **1.183** | — | — | — |

`<sup>` R33: 0 di kelima ayat. R33 bersih = R33 mentah.

**Perbedaan pokok R33 vs pra-2019 per ayat (D-20271):**
- **14:31 (0,7378):** R33 "(Muhammad)" vs pra tanpa "(Muhammad)"; R33 "melaksanakan salat" vs pra "mendirikan shalat"; R33 "menginfakkan sebagian rezeki yang Kami berikan" vs pra "menafkahkan sebahagian rezeki yang Kami berikan kepada mereka"; R33 "secara sembunyi atau terang-terangan" vs pra "secara sembunyi ataupun terang-terangan"; R33 tanpa "(kiamat)" — pra "sebelum datang hari (kiamat)"; R33 "ketika tidak ada lagi jual beli dan persahabatan" vs pra "yang pada **bari** itu tidak ada jual beli dan persahabatan" — pra-2019 mengandung salah ketik "bari" (untuk "hari") — anomali teks pra, dicatat apa adanya.
- **14:32 (0,5988 — rasio terendah):** R33 "Allah lah" vs pra "Allah-lah"; R33 "air (hujan)" vs pra "air hujan"; R33 "Dia mengeluarkan berbagai buah-buahan sebagai rezeki untukmu" vs pra "Dia mengeluarkan dengan air hujan itu berbagai buah-buahan menjadi rezeki untukmu"; R33 "kapal" vs pra "bahtera"; R33 "agar berlayar di lautan dengan kehendak-Nya" vs pra "supaya bahtera itu, berlayar di lautan dengan kehendak-Nya"; R33 tanpa "(pula)" — pra "dan Dia telah menundukkan (pula) bagimu sungai-sungai".
- **14:33 (0,8797):** R33 tanpa "(pula)" — pra "Dan Dia telah menundukkan (pula) bagimu matahari dan bulan"; R33 "telah menundukkan matahari dan bulan bagimu" vs pra "telah menundukkan (pula) bagimu matahari dan bulan"; R33 "dan telah menundukkan malam dan siang bagimu" vs pra "dan telah menundukkan bagimu malam dan siang".
- **14:34 (0,7257):** R33 tanpa "(keperluanmu)" — pra "Dan Dia telah memberikan kepadamu (keperluanmu) dan segala apa yang kamu mohonkan kepadanya"; R33 "niscaya kamu tidak dapat menghitungnya" vs pra "tidaklah dapat kamu menghinggakannya"; R33 "Sungguh, manusia itu sangat zalim" vs pra "Sesungguhnya manusia itu, sangat zalim".
- **14:35 (0,9244):** R33 "ketika Ibrahim berdoa" vs pra "ketika Ibrahim berkata"; R33 "Ya Tuhan" vs pra "Ya Tuhanku"; R33 "(Mekkah)" vs pra "(Mekah)"; R33 "agar tidak menyembah berhala" vs pra "daripada menyembah berhala-berhala".

### §3.6 QC v4 dan AQC (D-20274, D-20275, D-20276, D-20277)

**QC v4 (D-20274):** kata murni **COCOK 5/5** (words 21/25/9/15/13 = NTOK); strict 1/5 (hanya 14:33 True; 14:31, 14:32, 14:34, 14:35 False — semata-mata tatweel); **5/5 sesudah strip tatweel**. Tatweel QC 6 vs Tanzil 0 — tambahan QC: 14:31 kata 9 *razaqnāhum*, kata 21 *khilālun*; 14:32 kata 4 *l-samāwāti*, kata 25 *l-anhāra*; 14:34 kata 13 *l-insāna*; 14:35 kata 6 *hādhā* (QC memakai tatweel; Tanzil tidak).

**AQC (D-20275):** U+06ED 9 vs 0 (Tanzil); U+06E2 0 vs 0; U+06E6 2 vs 2; tatweel 0 vs 0; U+0621 5 vs 5; U+0654 0 vs 0; U+06DF 4 vs 4; U+06E0 0 vs 0. Per ayat U+06ED: 31: 4, 32: 2, 33: 0, 34: 2, 35: 1 (= 9). Strip-06ED: 5/5 T. Strip-06ED+06E2: 5/5 T. Strip-06ED+06E2+tatweel: 5/5 T. **normBOTH 5/5.**

**D-5839/D-6039 HIDUP di 5 lokus (D-20276; indeks QAC = indeks mentah di rentang ini, karena token waqf hanya sesudah kata 15/22 di 14:32 dan sesudah kata 6/12 di 14:34):** 14:31:4 *āmanū*, 14:32:8 *l-samāi*, 14:32:9 *māan*, 14:34:1 *waātākum*, 14:35:8 *āminan* — kedua sumber sepakat memakai U+0621. Normalisasi satu-arah U+0621→U+0654 atas AQC saja akan **MERUSAK** kelima lokus ini (norm0621+strip=False di 14:31, 14:32, 14:34, 14:35; hanya 14:33 True karena tanpa U+0621).

**DIVERGENSI: 0 lokus.** Residu pasca-strip (06ED+06E2+tatweel) kosong di kelima ayat; pasca-norm-per-lokus == TNZ strip: True 5/5.

**Batas mushaf (D-20277; QC + AQC sepakat 5/5):** halaman 259 (14:31–33) → 260 (14:34–35); rukuk 215 (14:31–34) → 216 (14:35); hizb 26; rubʿ 104; Juz 13 (kelima ayat). Batas 14:30 (dari `aqc-14-30.json`, berkas pekerja paralel — hanya dibaca): halaman 259, rukuk 215, rubʿ 104, Juz 13 — jadi **tidak ada pergantian batas di 14:31**; pergantian halaman terjadi di 14:34, pergantian rukuk di 14:35. **Batas Juz 13/14 belum tercapai di rentang ini** — kelima ayat masih Juz 13; koordinator yang menentukan dari data QC.

## §4 Morfologi

### §4.1 Ringkasan (D-20278, D-20285)

| Ayat | Berkonten (T/D) | Fungsi | PN | V | N | ADJ | Kelas fungsi |
|---|---|---|---|---|---|---|---|
| 14:31 | 14 (11/3) | 7 | 0 | 6 | 8 | 0 | P 3, REL 1, SUB 1, NEG 1, CONJ 1 |
| 14:32 | 17 (15/2) | 8 | 1 | 6 | 10 | 0 | P 7, REL 1 |
| 14:33 | 7 (7/0) | 2 | 0 | 2 | 5 | 0 | P 2 |
| 14:34 | 10 (9/1) | 5 | 1 | 4 | 4 | 1 | P 1, REL 1, CONJ 1, PRO 1, ACC 1 |
| 14:35 | 10 (9/0 + 1 nama diri) | 3 | 1 | 4 | 5 | 0 | CONJ 1, DEM 1, SUB 1 |
| **Total** | **58 (51/6 + 1 nama diri)** | **25** | **3** | **22** | **32** | **1** | P 13, REL 3, SUB 2, NEG 1, CONJ 3, PRO 1, ACC 1, DEM 1 |

Nama diri: **1** — 14:35:3 *ib'rāhīmu* (PN tanpa akar QAC; R-QS11-11). Mismatch fungsi-vs-akar [] dan kata-vs-tokenline [] (dari `analisis-14-31-35.out`).

### §4.2 Akar baru (D-20279, D-20280)

**Akar berbeda 46; lema berbeda 51.** Akar berlema ganda 5: ʿ-b-d (*ʿabada*, *ʿabd*); ʾ-m-n (*āmana*, *āmin*); r-z-q (*razaqa*, *rizq*); ʾ-t-y (*atā*, *ātā*); n-h-r (*nahr*, *nahār*).

**Akar baru: 1 — ḥ-ṣ-y (TERVALIDASI).** Lokus pertama (dan satu-satunya se-QS 14 sejauh cakupan lab): **14:34:11 *tuḥ'ṣūhā***, lema *aḥṣā* (V). Verifikasi: 0-hit pola eksak `| ḥ-ṣ-y |` atas 1.611 berkas `.md` (kecuali berkas `-14-`), dan tidak ada di morph-table JSON lain + morph-rows-3 + morph-rows-13 + morph-rows-14 paralel. Turunan lokal: akar lab 981 → **982** bila diterima (REKONSILIASI KOORDINATOR). Catatan: frasa yang sama ("wa-in taʿuddū niʿmata llāhi lā tuḥṣūhā") muncul pula di 16:18 — di luar cakupan lab saat ini (QS 16 belum dikerjakan); akar ini baru bagi lab, bukan baru bagi mushaf.

### §4.3 Lokus DRAF (D-20281)

**6 lokus DRAF:**

| Lokus | Kata (QAC) | Lema | Akar | Kelas | Alasan |
|---|---|---|---|---|---|
| 14:31:6 | *l-ṣalata* | *ṣalāh* | ṣ-l-w | N | Lema *ṣalāh* DRAF 11× (A11 Ali 'Imran — hanya lema aṣ-ṣalāh yang DRAF) |
| 14:31:11 | *waʿalāniyatan* | *ʿalāniyah* | ʿ-l-n | N | Lema *ʿalāniyah* DRAF — "akar diperdebatkan" (preseden 2:274:7, 13:22:12) |
| 14:31:13 | *qabli* | *qabl* | q-b-l | N | DRAF-bentuk bersufiks D-7320/D-8410; R-QS12-09 — BUKAN saksi |
| 14:32:1 | *al-lahu* | *Allāh* | ʾ-l-h | PN | Standar §3 — semua PN ʾ-l-h DRAF |
| 14:32:8 | *l-samāi* | *samāʾ* | s-m-w | N | Lema *samāʾ* singular terbelah 10 DRAF vs 14 T; preseden mutakhir QS 13 17:3 DRAF (Q761; Q713; R-QS13-09: dibiarkan apa adanya) |
| 14:34:9 | *l-lahi* | *Allāh* | ʾ-l-h | PN | Standar §3 |

### §4.4 Saksi ẓarf (D-20282)

**Saksi ẓarf baru: 0. Saksi 1284–1293 semuanya tidak terpakai** (dicatat sebagai tidak terpakai; saksi bebas berikutnya tetap 1284 — §9.3). Tidak ada lokus kelas LOC di rentang ini.

- **14:31:16 *yawmun*** (N, lema *yawm*, y-w-m TERVALIDASI) **BUKAN saksi** per R-QS9-02 (yawm/dūn N BUKAN saksi).
- **14:31:13 *qabli*** DRAF — **BUKAN saksi** (R-QS12-09).
- **14:35:1 *wa-idh*** (CONJ+T, tanpa akar) **BUKAN saksi** — T murni fungsi tanpa akar (kriteria R-QS7-10/11/12).

### §4.5 Lema tanpa preseden (D-20283)

**Lema tanpa preseden QS 3–4: 24** — *ajnaba, aḥṣā, balad, banī, bayʿ, baḥr, dāʾib, fulk, kaffār, khilāl, layl, nahār, niʿmah, qamar, rizq, sakhkhara, shams, sirr, thamar, āmin, ʿadda, ʿalāniyah, ṣanam, ẓalūm*.

**Benar-benar baru vs QS 3–13: 7** — *ajnaba* (14:35:9), *aḥṣā* (14:34:11), *dāʾib* (14:33:5), *kaffār* (14:34:15), *āmin* (14:35:8), *ʿadda* (14:34:7), *ẓalūm* (14:34:14).

### §4.6 Keputusan kelas (D-20284)

Keputusan kelas penting beserta preseden (dipakai tag pertama QAC bila terbelah; yang terbelah dijadikan Q):

- **14:31:2 *liʿibādiya* N** — P+N → konten (preseden 13:32:3 *birusulin*).
- **14:31:5 *yuqīmū* V, lema *aqāma*** — bentuk IV; *aqāma* T 19× vs *qāma* 9×.
- **14:31:6 *l-ṣalata* N DRAF** — lema *ṣalāh* DRAF 11× (A11).
- **14:31:11 *waʿalāniyatan* N DRAF** — lema *ʿalāniyah* DRAF (2:274:7, 13:22:12).
- **14:31:13 *qabli* N DRAF** — bentuk bersufiks (R-QS12-09).
- **14:31:15 *yatiya* V, lema *atā*** — preseden 13:31:44 *atā* 3× vs *ātā* 1×.
- **14:31:16 *yawmun* N T** — BUKAN saksi (R-QS9-02).
- **14:32:4 *l-samāwāti* N T** — bentuk jamak; semua lokus jamak T.
- **14:32:8 *l-samāi* N DRAF** — singular terbelah 10 DRAF vs 14 T; preseden mutakhir QS 13 17:3 DRAF (Q761).
- **14:32:10 *fa-akhraja* V** — REM+V → konten.
- **14:32:13 *l-thamarāti* N, lema *thamar*** — preseden 5× vs *thamarah* 0×.
- **14:32:18 *l-ful'ka* N, lema *fulk*** — preseden 5×.
- **14:32:19 *litajriya* V** — PRP+V → konten.
- **14:32:22 *bi-amrihi* N** — P+N → konten.
- **14:32:25 *l-anhāra* N, lema *nahr*** — preseden 9× vs *anhār* 2× (QS 13 13:35:9).
- **14:33:5 *dāibayni* N, lema *dāʾib*** — baru; QAC N active participle.
- **14:33:9 *wal-nahāra* N, lema *nahār*** — akar n-h-r berlema ganda dengan *nahr*.
- **14:34:1 *waātākum* V, lema *ātā*** — preseden T 83×.
- **14:34:6 *wa-in* CONJ** — tag pertama QAC.
- **14:34:10 *lā* PRO** — QAC "prohibition particle" (Q762; *lā* lain di rentang ini NEG).
- **14:34:14 *laẓalūmun* N, lema *ẓalūm*** — baru vs *ẓālim* 20×+ (Q764).
- **14:34:15 *kaffārun* ADJ, lema *kaffār*** — baru.
- **14:35:1 *wa-idh* CONJ** — T tanpa akar → fungsi.
- **14:35:3 *ib'rāhīmu* PN nama diri** — tanpa akar QAC (R-QS11-11).
- **14:35:8 *āminan* N, lema *āmin*** — baru.
- **14:35:9 *wa-uj'nub'nī* V, lema *ajnaba*** — baru, bentuk IV (Q763).
- **14:35:10 *wabaniyya* N, lema *banī*** — preseden *banī* 6× (bentuk jamak; vs *ibn* 26×).

### §4.7 Tabel morfologi per lokus

Sumber: `morph-table-14-31-35.json` (83 baris {v, i, kata, lema, akar, kelas, status}). Format ringkas per ayat: `i. kata — lema — akar — kelas — status`. Status: T = TERVALIDASI, D = DRAF, F = fungsi, ND = nama diri.

**14:31 (21):** 1. qul — qāla — q-w-l — V — T · 2. liʿibādiya — ʿabd — ʿ-b-d — N — T · 3. alladhīna — — — REL — F · 4. āmanū — āmana — ʾ-m-n — V — T · 5. yuqīmū — aqāma — q-w-m — V — T · 6. l-ṣalata — ṣalāh — ṣ-l-w — N — D · 7. wayunfiqū — anfaqa — n-f-q — V — T · 8. mimmā — — — P — F · 9. razaqnāhum — razaqa — r-z-q — V — T · 10. sirran — sirr — s-r-r — N — T · 11. waʿalāniyatan — ʿalāniyah — ʿ-l-n — N — D · 12. min — — — P — F · 13. qabli — qabl — q-b-l — N — D · 14. an — — — SUB — F · 15. yatiya — atā — ʾ-t-y — V — T · 16. yawmun — yawm — y-w-m — N — T · 17. lā — — — NEG — F · 18. bayʿun — bayʿ — b-y-ʿ — N — T · 19. fīhi — — — P — F · 20. walā — — — CONJ — F · 21. khilālun — khilāl — kh-l-l — N — T

**14:32 (25):** 1. al-lahu — Allāh — ʾ-l-h — PN — D · 2. alladhī — — — REL — F · 3. khalaqa — khalaqa — kh-l-q — V — T · 4. l-samāwāti — samāʾ — s-m-w — N — T · 5. wal-arḍa — arḍ — ʾ-r-ḍ — N — T · 6. wa-anzala — anzala — n-z-l — V — T · 7. mina — — — P — F · 8. l-samāi — samāʾ — s-m-w — N — D · 9. māan — māʾ — m-w-h — N — T · 10. fa-akhraja — akhraja — kh-r-j — V — T · 11. bihi — — — P — F · 12. mina — — — P — F · 13. l-thamarāti — thamar — th-m-r — N — T · 14. riz'qan — rizq — r-z-q — N — T · 15. lakum — — — P — F · 16. wasakhara — sakhkhara — s-kh-r — V — T · 17. lakumu — — — P — F · 18. l-ful'ka — fulk — f-l-k — N — T · 19. litajriya — jarā — j-r-y — V — T · 20. fī — — — P — F · 21. l-baḥri — baḥr — b-ḥ-r — N — T · 22. bi-amrihi — amr — ʾ-m-r — N — T · 23. wasakhara — sakhkhara — s-kh-r — V — T · 24. lakumu — — — P — F · 25. l-anhāra — nahr — n-h-r — N — T

**14:33 (9):** 1. wasakhara — sakhkhara — s-kh-r — V — T · 2. lakumu — — — P — F · 3. l-shamsa — shams — sh-m-s — N — T · 4. wal-qamara — qamar — q-m-r — N — T · 5. dāibayni — dāʾib — d-ʾ-b — N — T · 6. wasakhara — sakhkhara — s-kh-r — V — T · 7. lakumu — — — P — F · 8. al-layla — layl — l-y-l — N — T · 9. wal-nahāra — nahār — n-h-r — N — T

**14:34 (15):** 1. waātākum — ātā — ʾ-t-y — V — T · 2. min — — — P — F · 3. kulli — kull — k-l-l — N — T · 4. mā — — — REL — F · 5. sa-altumūhu — saʾala — s-ʾ-l — V — T · 6. wa-in — — — CONJ — F · 7. taʿuddū — ʿadda — ʿ-d-d — V — T · 8. niʿ'mata — niʿmah — n-ʿ-m — N — T · 9. l-lahi — Allāh — ʾ-l-h — PN — D · 10. lā — — — PRO — F · 11. tuḥ'ṣūhā — aḥṣā — ḥ-ṣ-y — V — T · 12. inna — — — ACC — F · 13. l-insāna — insān — ʾ-n-s — N — T · 14. laẓalūmun — ẓalūm — ẓ-l-m — N — T · 15. kaffārun — kaffār — k-f-r — ADJ — T

**14:35 (13):** 1. wa-idh — — — CONJ — F · 2. qāla — qāla — q-w-l — V — T · 3. ib'rāhīmu — — — PN — ND · 4. rabbi — rabb — r-b-b — N — T · 5. ij'ʿal — jaʿala — j-ʿ-l — V — T · 6. hādhā — — — DEM — F · 7. l-balada — balad — b-l-d — N — T · 8. āminan — āmin — ʾ-m-n — N — T · 9. wa-uj'nub'nī — ajnaba — j-n-b — V — T · 10. wabaniyya — banī — b-n-y — N — T · 11. an — — — SUB — F · 12. naʿbuda — ʿabada — ʿ-b-d — V — T · 13. l-aṣnāma — ṣanam — ṣ-n-m — N — T

## §5 Perbandingan tafsir

Teks penuh keenam kolom surahquran ada di `teks-tafsir-14-31-35.txt`. Duplikat tafsir: **TIDAK ADA** (cek pairwise SHA-256 per kolom di rentang ini — 0 duplikat). Pemeriksaan geser blok Tahlili: **TIDAK ADA geser** (isi sesuai ayat: 31 salat/infak; 32 penciptaan, hujan, kapal, sungai; 33 matahari/bulan/malam/siang; 34 nikmat tak terhitung; 35 doa Ibrahim). Pemeriksaan bleed kolom Shihab/Muntakhab: **TIDAK ADA bleed** (isi sesuai ayat masing-masing). Tahlili: **6 rujukan bernomor** (D-20295) + **12 label nama-surah tanpa nomor** + **13 kutipan ﴿﴾** (12 Qur'an + 1 hadis); karakter Arab 2.771 (879/562/313/0/1.017).

### §5.1 Hamka (D-20286; P1840)

**KOSONG — Hamka TIDAK ADA untuk QS 14.** `hamka02.txt` berakhir di penutup QS 4. Bukti posisi tag (semua < akhir QS 4, RAW 2398060): '(pangkal ayat 31)' 1× pos 1291590; '(pangkal ayat 32)' 1× pos 163783; '(pangkal ayat 33)' 1× pos 1321303; '(pangkal ayat 34)' 0×; '(pangkal ayat 35)' 2× pos 174939, 1355628; '(ujung ayat 31)' 1×; '(ujung ayat 32)' 1×; '(ujung ayat 33)' 0×; '(ujung ayat 34)' 1×; '(ujung ayat 35)' 2×; '(ayat 31).' 1×; '(ayat 32).' 0×; '(ayat 33).' 1×; '(ayat 34).' 1×; '(ayat 35).' 0×; 'Surat Ibrahim (Ayat' 0×; 'Ibrahim' sesudah RAW 2398060: 0. Kartu kosong — **tidak diisi dari tafsir lain**.

### §5.2 Mishbah (D-20287; P1841)

**KOSONG — Mishbah TIDAK ADA untuk QS 14.** `mishbah2.txt` berakhir di tengah AYAT 153 QS 4. Bukti posisi tag (semua < akhir QS 4): 'AYAT 31' 2× pos 179125, 915717; 'AYAT 32' 2× pos 187952, 918695; 'AYAT 33' 3× pos 192422, 192442, 929229; 'AYAT 34' 0×; 'AYAT 35' 1× pos 196220. Kartu kosong — **tidak diisi dari tafsir lain**. **F-334 tetap 95, tidak terukur** (konsekuensi langsung: perbandingan tiga sumber Hamka/Mishbah/Kemenag tidak dapat dilakukan untuk QS 14).

### §5.3 Tahlili (D-20288)

Total 28.503 kar / 3.954 kata; Arab 2.771 kar; rujukan bernomor 6 (D-20295).

- **14:31 (8.218 kar / 1.165 kata — terpanjang kedua rentang ini):** Perintah mendirikan salat dan menginfakkan harta sebelum hari kiamat. Salat itu tiang agama (hadis riwayat al-Baihaqī dari Umar bin al-Khaṭṭāb: "aṣ-ṣalātu ʿimād ad-dīn..."); salat mencegah perbuatan keji dan mungkar (29:45); beruntung orang yang menyucikan diri lalu salat (87:14-15); salat adalah amalan pertama yang dihisab di hari kiamat (hadis riwayat aṭ-Ṭabrānī dari Anas bin Mālik); orang yang memelihara salat mewarisi Firdaus (23:9-11). Infak sebelum hari ketika tak ada tebusan (57:15), tak ada jual beli, persahabatan, dan syafaat (2:254); harta dan anak tak berguna kecuali hati yang bersih (26:88-89). Kikir adalah kezaliman pada diri sendiri; bentuk infak: nafkah, zakat, infak sunah; harus ikhlas, sembunyi bila khawatir ria, terang-terangan bila ingin ditiru.
- **14:32 (7.339 kar / 1.010 kata):** Nikmat Allah — penciptaan langit dan bumi yang lebih besar dan lebih sulit dari kejadian manusia; hujan dari uap air menjadi awan, menyuburkan bumi (22:5; 20:53). Penjelasan saintis: siklus biosfer; kata *sakhkhara* (menundukkan) mengisyaratkan manusia memakai akal/teknologi — kapal berongga mengapung karena daya apung (berat air yang dipindahkan sebanding dengan tekanan ke atas), mesin penggerak seperti kendaraan darat; air minum (56:68-70); kapal mengangkut keturunan dan barang (36:41-42); sungai dibendung, dialirkan untuk pertanian, kincir air, listrik, terusan antar-sungai dan antar-laut; air sungai kotor dapat dibersihkan menjadi air minum.
- **14:33 (2.922 kar / 400 kata):** Matahari dan bulan terus berjalan di garis edar, menimbulkan terang dan gelap yang bermanfaat; garis edar mencegah benturan antar-planet (36:39-40); garis edar memungkinkan manusia sampai ke bulan, menempatkan satelit (cuaca, telekomunikasi). Malam untuk istirahat, siang untuk berusaha (28:73). Kata *sakhkhara* mengandung perintah mengembangkan teknologi: kalender surya/lunar, energi surya, navigasi pelayaran/penerbangan, dan mengukur *biological clock*.
- **14:34 (1.305 kar / 177 kata — terpendek rentang ini):** Allah menyediakan segala keperluan manusia, diminta atau tidak — bahkan keperluan pokok yang manusia sendiri tidak mengetahuinya. Nikmat Allah sangat banyak sehingga tak sanggup dihitung; syukur wajib dengan menaati perintah dan menjauhi larangan. Allah Mahakaya, tidak memerlukan sesuatu pun dari manusia; tetapi kebanyakan manusia sangat zalim dan mengingkari nikmat.
- **14:35 (8.719 kar / 1.202 kata — terpanjang rentang ini):** Doa Nabi Ibrahim agar Mekah dijadikan negeri aman, tenteram, sentosa, terpelihara dari peperangan — dikabulkan; tanah haram: dilarang menumpahkan darah, menganiaya, membunuh binatang, menebang tumbuhan (29:67). Orang Arab menghormati tanah haram: penuntutan bela ditunda sampai musuh keluar dari tanah haram. Kisah Abrahah menyerang Ka'bah dengan pasukan bergajah dan kehancurannya (105:1-5). Hadis riwayat al-Bukhārī (Ṣafiyah binti Syaibah, khotbah Fathu Makkah): Mekah haram sejak penciptaan langit dan bumi sampai hari kiamat. Doa Nabi Muhammad agar Madinah dijadikan tanah haram pula (riwayat Muslim dari Abu Hurairah) — **teks Arab hadis ini diawali artefak `ktfeã` di sumber surahquran (D-20297)**. Ibrahim mohon dijauhkan dari berhala; tidak seluruh doanya dikabulkan — orang zalim, walau anak nabi, mustahil diangkat menjadi nabi/rasul (2:124); dari ayat ini dipahami kaum Muslimin dilarang mengangkat orang zalim sebagai pemimpin.

### §5.4 Wajiz (D-20288)

Total 2.406 kar / 336 kata.

- **14:31 (545 kar / 72 kata):** Wahai Nabi Muhammad, katakan dan pesankan kepada hamba-hamba-Ku yang telah beriman: untuk menyempurnakan iman, laksanakan salat dengan segala aturan-aturannya, infakkan sebagian rezeki secara sembunyi atau terang-terangan di jalan Allah, baik wajib maupun sunah, sebelum datang hari Kiamat ketika tidak ada lagi jual beli (yakni penebusan atas siksa Allah) dan tidak ada lagi persahabatan yang diharapkan dapat menyelamatkan manusia dari azab-Nya.
- **14:32 (704 kar / 100 kata):** Perhatikan dan renungkan: Allah menciptakan langit dan bumi dari ketiadaan dan tanpa model yang mendahului; menurunkan hujan dari awan, menghijaukan bumi yang semula mati dengan tumbuh-tumbuhan yang mengeluarkan berbagai buah-buahan sebagai rezeki dan penopang hidup; menundukkan kapal agar mudah berlayar di lautan dengan kehendak-Nya demi memenuhi kebutuhan hidup; menundukkan sungai-sungai agar manusia dan hewan ternak dapat minum dan memanfaatkannya untuk keperluan lain.
- **14:33 (377 kar / 54 kata):** Allah menundukkan matahari dan bulan yang terus-menerus beredar dalam orbitnya; peredaran matahari sangat dibutuhkan makhluk di bumi, demikian juga bulan; Allah menundukkan malam dan siang — istirahat tenang di malam hari, aktivitas keseharian di siang hari.
- **14:34 (416 kar / 57 kata):** Allah memberikan berbagai nikmat untuk keperluan hidup sebagai anugerah atas segala yang dimohonkan; jika berupaya menghitung nikmat Allah, niscaya tidak akan mampu; sungguh banyak nikmat yang dikaruniakan, tetapi banyak sekali manusia mengingkarinya — mereka sangat zalim dan sangat mengingkari nikmat Allah.
- **14:35 (364 kar / 53 kata):** Masih berkaitan dengan nikmat Allah: Nabi Ibrahim memohon agar anak cucunya diberi nikmat dan dihindarkan dari menyembah berhala; "Ya Tuhan, jadikanlah negeri Mekah ini negeri yang aman, dan jauhkanlah aku beserta anak cucuku hingga akhir zaman agar tidak menyembah berhala."

### §5.5 Jalalayn (D-20288)

Total 2.111 kar / 318 kata.

- **14:31 (358 kar / 50 kata):** "Katakanlah kepada hamba-hamba-Ku yang telah beriman, 'Hendaklah mereka mendirikan salat, menafkahkan sebagian rezeki yang Kami berikan kepada mereka secara sembunyi atau pun terang-terangan sebelum datang hari kiamat yang pada hari itu tidak ada jual-beli' — tebusan — 'dan persahabatan'" — persahabatan yang dapat menolong; yang dimaksud adalah hari kiamat.
- **14:32 (473 kar / 72 kata):** "Allahlah yang telah menciptakan langit dan bumi dan menurunkan air hujan dari langit kemudian Dia mengeluarkan dengan air hujan itu berbagai buah-buahan menjadi rezeki untuk kalian dan Dia telah menundukkan bahtera bagi kalian" — yang dimaksud adalah perahu — "supaya bahtera itu berlayar di lautan" sehingga kalian dapat menaikinya dan memuat barang-barang di atasnya "dengan kehendak-Nya" — dengan seizin-Nya — "dan Dia telah menundukkan pula bagi kalian sungai-sungai."
- **14:33 (317 kar / 52 kata):** "Dan Dia telah menundukkan pula bagi kalian matahari dan bulan yang terus-menerus beredar" di dalam garis edarnya secara terus-menerus dan tidak pernah berhenti "dan Dia telah menundukkan pula bagi kalian malam" supaya kalian tenang di dalamnya "dan siang" dan supaya kalian mencari kemurahan Allah di dalamnya.
- **14:34 (503 kar / 75 kata):** "Dan Dia telah memberikan kepada kalian dari segala apa yang kalian mohonkan kepada-Nya" sesuai dengan keperluan kalian. "Dan jika kalian menghitung nikmat Allah" — pemberian nikmat-Nya kepada kalian — "tidaklah dapat kalian menghitungnya" — kalian tidak akan mampu menghitung-hitungnya. "Sesungguhnya manusia itu" — yang dimaksud adalah orang kafir — "sangat lalim dan sangat ingkar" — artinya banyak berbuat aniaya terhadap dirinya dengan cara melakukan maksiat dan banyak ingkar terhadap nikmat Rabbnya.
- **14:35 (460 kar / 69 kata):** "Dan ingatlah ketika Ibrahim berkata, 'Ya Rabbku! Jadikanlah negeri ini' — yakni kota Mekah — 'negeri yang aman'" — memiliki keamanan; ternyata Allah telah memperkenankan doanya, maka Dia menjadikan Mekah sebagai kota yang suci; dilarang di dalamnya mengalirkan darah manusia, menganiaya seseorang, berburu binatang buruannya dan menebang pepohonannya. "Dan jauhkanlah aku" — hindarkanlah aku — "beserta anak cucuku" daripada "menyembah berhala-berhala."

### §5.6 Mokhtasar (D-20288)

Total 1.870 kar / 259 kata.

- **14:31 (496 kar / 69 kata):** Katakanlah — wahai Rasul — kepada orang-orang Mukmin: dirikanlah salat dengan sebaik-baiknya, infakkanlah sebagian dari apa yang telah Allah rezekikan kepada kalian, baik infak wajib maupun infak sunnah, dengan cara sembunyi-sembunyi untuk menghindari ria atau terbuka agar diikuti oleh orang lain, sebelum datang satu hari di mana jual beli dan tebusan tidak berguna lagi di depan azab Allah, tidak pula hubungan pertemanan sehingga seorang teman bisa membantu temannya.
- **14:32 (410 kar / 55 kata):** Allah yang menciptakan langit dan bumi tanpa contoh sebelumnya. Allah menurunkan hujan dari langit, lalu dengan hujan tersebut Allah mengeluarkan berbagai macam buah-buahan sebagai rezeki bagi kalian wahai manusia. Allah menundukkan bahtera-bahtera yang berjalan di atas air sesuai dengan pengaturan-Nya. Allah menundukkan sungai-sungai agar kalian bisa minum darinya dan memberi minum hewan dan ladang kalian.
- **14:33 (206 kar / 29 kata — terpendek rentang ini):** Allah menundukkan matahari dan rembulan, keduanya beredar secara terus menerus, Allah menundukkan siang dan malam bagi kalian, malam untuk tidur dan istirahat dan siang untuk aktifitas dan kehidupan kalian.
- **14:34 (380 kar / 52 kata):** Dan Dia memberi kalian segala apa yang kalian minta dan apa yang tidak kalian minta. Bila kalian menghitung nikmat-nikmat Allah niscaya kalian tidak mampu menghitungnya, karena jumlahnya yang banyak dan beraneka macam, apa yang Allah sebutkan hanya sebagai contohnya saja. Sesungguhnya manusia banyak berbuat zalim terhadap dirinya sendiri, banyak mengingkari nikmat-nikmat Allah.
- **14:35 (378 kar / 54 kata):** Ingatlah — wahai Rasul — manakala Ibrahim berkata sesudah meninggalkan putranya Ismail dan ibunya Hajar di lembah Makkah, "Ya Rabbi, jadikanlah negeri ini yang padanya aku meninggalkan keluargaku — yaitu Makkah — negeri yang aman, tidak ada darah yang ditumpahkan di sana, tidak ada seseorang yang dizalimi di sana dan jauhkanlah aku dan anak-anak turunanku dari menyembah berhala."

### §5.7 Shihab / Muntakhab (D-1472) (D-20290; P1842)

**D-1472: 5/5 strong terjemahan-saja DAN 5/5 teks-utuh** (baru dan D-7237 sama; skrip `d1472-ulang-14-31-35.py`). "( 1)" 0× di kelima ayat — teks utuh = terjemahan. Turunan lokal kumulatif: terjemahan-saja 1.488/1.491 → **1.493/1.496** bila diterima; teks-utuh 783/789 → **788/794** bila diterima (REKONSILIASI KOORDINATOR).

Shihab total 1.688 kar / 232 kata; Muntakhab total 1.693 kar / 232 kata — **Muntakhab +1 kar/ayat** (perbedaan hanya titik penutup: Shihab tanpa titik penutup pada kelima ayat — "tidak akan berguna lagi" / "mengairi tanaman" / "berusaha" / "ingkar" / "berhala" — Muntakhab memakai titik).

**Bernada tafsir/parafrasa (P1842, lanjutan pola QS 10–13):** rasio Shihab/R33-bersih per ayat: 322/257 = 1,25; 466/314 = 1,48; 238/142 = 1,68; 378/227 = 1,67; 284/168 = 1,69. Isi per ayat:
- **14:31:** Wahai Muhammad, katakan kepada hamba-hamba-Ku yang jujur, beriman, dan berbuat baik, "Kerjakanlah salat, dan sedekahkanlah sebagian harta kalian dalam macam-macam bentuk kebajikan, baik secara terang-terangan maupun secara rahasia, sebelum datangnya suatu hari, di mana perdagangan dan persaudaraan tidak akan berguna lagi."
- **14:32:** Hanya Allah yang menciptakan langit dan bumi beserta isinya masing-masing, dan menurunkan air yang deras dari awan, untuk mengeluarkan rezeki kalian berupa buah-buahan dari tanaman di kebun dan pepohonan. Hanya Dia juga yang, dengan kehendak-Nya, menundukkan perahu untuk kalian, hingga melaju di lautan, mengangkut harta dan barang dagangan kalian. Hanya Dia yang menundukkan sungai-sungai berair tawar, agar kalian memanfaatkannya untuk minum dan mengairi tanaman.
- **14:33:** Hanya Dia pula yang menundukkan matahari dan bulan untuk kalian, hingga terus berputar menerangi bumi dan membawa kelangsungan hidup bagi tetumbuhan dan hewan, dan menundukkan malam bagi kalian untuk beristirahat, dan siang untuk berusaha.
- **14:34:** Dialah satu-satunya yang menyediakan kebutuhan hidup kalian, baik yang kalian minta maupun yang kalian tidak minta. Maka dari itu, apabila kalian menghitung nikmat Allah yang pernah diberikan kepada kalian, kalian tentu tidak akan dapat mengetahui semua jenisnya, apalagi satu per satunya. Maka orang yang tidak mensyukuri nikmat Allah benar-benar telah berbuat zalim dan ingkar.
- **14:35:** Sebutkan kepada kaummu doa bapak mereka, Ibrâhîm, setelah ia membangun Kakbah, agar mereka dapat mengambil pelajaran dan meninggalkan kesyirikan, "Tuhanku, jadikanlah negeri tempat Ka'bah ini terbebas dari orang-orang zalim, dan jauhkan diriku dan anak cucuku dari penyembahan berhala."

### §5.8 Asbab nuzul (D-20291; P1844)

**0 kandidat.** Satu-satunya hit pola asbab adalah 'sebab' kausal di Tahlili 14:32 — "Oleh sebab itu, tubuh kapal dan muatannya itu mampu diangkat kekuatan ke atas hingga mengapung" (sebab fisika daya apung, bukan sebab turun ayat). 'diturunkan' di rentang ini hanya bermakna pewahyuan/penurunan hujan ("Dia menurunkan hujan"), bukan sabab nuzul. Tidak ada kandidat untuk diputuskan.

### §5.9 Qiraat dan E8 (D-20292, D-20293; P1843)

**Qiraat: 0 lokus DRAF.** 'qiraat' 0×, 'kiraah' 0×, 'dibaca' 0×, 'bacaan' 0×, 'membaca' 0×, 'nasakh' 0×, 'menasakh' 0× di seluruh surahquran rentang ini. Tidak ada tabel varian qiraat — sesuai standar (qiraat non-Hafs seluruhnya DRAF, tanpa tabel varian dari ingatan).

**E8 tetap TERBUKA (D-20293):** 'malaikat' 0×, 'Jibril' 0× di seluruh surahquran rentang ini (Tahlili, Jalalayn, Mokhtasar, Wajiz — keempat kolom 0×). (E8 = "Ujaran malaikat 3:47 tanpa tutup (D-3105) — TAHAN DRAF" per standar-korpus.md:1075.)

## §6 Temuan (T1–T13)

- **T1 — Baseline QS 14 dihitung 830.** 889 − 55 waqf − 4 basmalah = 830 token harapan (hitungan programatis Tanzil; konfirmasi QAC penuh se-surah pekerjaan koordinator). Rentang ini 83 token.
- **T2 — Waqf 5; tidak ada ۞ di rentang ini.** Halaman 259→260 di 14:34; rukuk 215→216 di 14:35; hizb 26, rubʿ 104, Juz 13 (D-20277).
- **T3 — Akar baru ḥ-ṣ-y (14:34:11 *tuḥ'ṣūhā*).** Satu-satunya lokus se-QS 14 sejauh cakupan lab; 0-hit pola eksak atas 1.611 berkas `.md`. Lab 981 → 982 bila diterima (D-20280).
- **T4 — 6 lokus DRAF + 1 nama diri.** ʾ-l-h ×2, ṣ-l-w ×1, ʿ-l-n ×1, s-m-w ×1, q-b-l ×1; nama diri Ibrāhīm 14:35:3 (D-20281).
- **T5 — Saksi 0; *yawmun* (14:31:16) BUKAN saksi.** R-QS9-02; *qabli* DRAF BUKAN saksi (R-QS12-09); *wa-idh* fungsi tanpa akar BUKAN saksi (D-20282).
- **T6 — D-5839/D-6039 hidup di 5 lokus; divergensi 0.** Normalisasi satu-arah U+0621→U+0654 atas AQC saja akan merusak 14:31:4, 14:32:8, 14:32:9, 14:34:1, 14:35:8 (D-20276).
- **T7 — QC strict 1/5 semata-mata tatweel; AQC U+06ED 9× vs 0.** QC 5/5 sesudah strip tatweel; AQC normBOTH 5/5; residu pasca-strip kosong (D-20274, D-20275).
- **T8 — Tahlili 6 rujukan bernomor + 12 label nama-surah + 13 kutipan ﴿﴾.** Pola REF_PAT2 yang diperbaiki (U+2018) menangkap "( al-‘Ankabūt/29: 45 )" — pola yang dilewatkan QS 13. Kutipan Arab 2.771 kar; 14:34 tanpa kutipan Arab (D-20295; §5).
- **T9 — Shihab/Muntakhab identik isi, +1 kar/ayat.** Perbedaan hanya titik penutup (Muntakhab memakai titik; Shihab tidak pada kelima ayat) (D-20290).
- **T10 — Qurano slug benar `14-ibrahim`; 14:32 IDENTIK (1,0000).** Slug langsung 200 tanpa percobaan 404 (D-20289; §7).
- **T11 — Asbab 0 kandidat.** Hanya 'sebab' kausal (daya apung kapal) di Tahlili 14:32 — bukan sabab nuzul (D-20291; P1844).
- **T12 — R33 14:32 rasio terendah 0,5988; akhir ayat BEDA di 4 dari 5 ayat.** Sama hanya 14:34; pra-2019 14:31 mengandung salah ketik "bari" untuk "hari" (D-20271, D-20272).
- **T13 — Bimas gagal (403 + 000) dan Bayna.co mati (404); F-334 tetap 95.** Bukti md5 tercatat; §3.5 DRAF; Hamka/Mishbah TIDAK ADA untuk QS 14; anomali artefak `ktfeã` di Tahlili 14:35 (D-20266, D-20267, D-20286, D-20287; P1839–P1841).

## §7 Qurano (D-20289; P1845)

Slug **`14-ibrahim`** — TERUKUR, **200 kelima ayat**; judul "Ibrahim Ayat 31" s.d. "Ibrahim Ayat 35"; masing-masing mengandung "Tafsir Ringkas" 1×. Isi terverifikasi ayat QS 14 — **tanpa BLEED, tanpa kontaminasi XML Word**. Slug langsung benar pada percobaan pertama (berbeda dari QS 13 yang sempat 404 di `13-ar-rad`/`13-ar-raad`).

Rasio difflib kata Qurano vs Wajiz (surahquran): 14:31 **0,9116**, 14:32 **1,0000 (IDENTIK)**, 14:33 **0,9725**, 14:34 **0,9565**, 14:35 **0,9444**. Panjang kar Qurano vs Wajiz: 548 vs 545; 704 vs 704; 378 vs 377; 417 vs 416; 366 vs 364.

Selisih kata-per-kata (Qurano vs Wajiz) — semuanya artefak tipografi Qurano, bukan perbedaan isi:
- **14:31:** "pesankan- lah" vs "pesankan-lah" (kata terbelah); "beriman ," vs "beriman," (spasi sebelum koma); "beli ," vs "beli,"; 'azab-Nya."' vs 'azab-Nya.”' (kutip lurus vs kurva).
- **14:32:** tidak ada selisih (IDENTIK).
- **14:33:** "bagimu ." vs "bagimu." (spasi sebelum titik).
- **14:34:** "itu ." vs "itu."; 'Allah."' vs 'Allah.”'.
- **14:35:** '" Ya' vs '“Ya' (kutip lurus vs kurva); "berhala ." vs "berhala.".

## §8 Paralelisme (D-1503) (D-20294; P1846)

Skrip `paralel-14-31-35.py` (cek ayat-utuh). **Angka skrip: strip-rub 98 grup / 773 pasangan; keep-rub 97 / 772 pasangan** — sama dengan run QS 13. **CATATAN (P1846):** rekonsiliasi QS 13 §8 mencatat sesudah QS 13 strip-rub **99/774** dan keep-rub **98/773** — selisih 1 grup/pasangan terhadap angka skrip ini. DIPUTUSKAN pengguna 2026-12-10 (R-QS14-07): angka yang berlaku adalah 98/773, 97/772 — hitungan live skrip sudah mencakup 11:96≡40:23 sejak awal; 99/774 adalah nilai pra-koreksi; klaim "header adalah baseline historis" TERBANTAH. Kelima ayat ukuran grup 1.

Frasa unik: **2-kata 8+5+3+6+7 = 29**; **3-kata 10+10+5+11+9 = 45**; **total 74**. Maksimal 4+ kata = masing-masing ayat itu sendiri (21/25/9/15/13 kata).

**Tautan bermakna (2–3 kata):**
- 14:31 — *mimmā razaqnāhum* (13:22, 14:31, 16:56, 35:29); *razaqnāhum sirran* (13:22, 14:31, 35:29); *sirran waʿalāniyatan* (2:274, 13:22, 14:31, 35:29); *lā bayʿun* / *bayʿun fīhi* / *fīhi walā* (2:254, 14:31); *yatiya yawmun* (2:254, 14:31, 30:43, 42:47); *an yatiya yawmun* (2:254, 14:31, 30:43, 42:47); *qabli an yatiya* (2:254, 14:31, 30:43, 42:47, 63:10).
- 14:32 — *wal-arḍa wa-anzala* (14:32, 27:60); *māan fa-akhraja* / *fa-akhraja bihi* / *mina l-thamarāti riz'qan* / *l-thamarāti riz'qan lakum* (2:22, 14:32); *wasakhara lakumu* (14:32, 14:33, 16:12, 45:13); *lakumu l-ful'ka* (14:32, 17:66); *l-baḥri bi-amrihi* (14:32, 22:65); *wa-anzala mina* (2:22, 14:32, 20:53).
- 14:33 — *l-shamsa wal-qamara* (13:2, 14:33, 29:61, 31:29, 35:13, 39:5, 55:5, 75:9); *wasakhara lakumu al-layla* (14:33, 16:12); *lakumu al-layla wal-nahāra* (14:33, 16:12, 28:73).
- 14:34 — *wa-in taʿuddū* / *lā tuḥ'ṣūhā* / *tuḥ'ṣūhā inna* (14:34, 16:18); *niʿ'mata l-lahi* (2:231, 3:103, 5:11, 14:28, 14:34, 16:83, 16:114, 35:3); *inna l-insāna* (14:34, 22:66, 43:15, 70:19, 96:6, 100:6, 103:2).
- 14:35 — *qāla ib'rāhīmu* / *wa-idh qāla ib'rāhīmu* (6:74, 14:35, 43:26); *rabbi ij'ʿal* (2:126, 3:41, 14:35, 19:10); *ij'ʿal hādhā* / *rabbi ij'ʿal hādhā* (2:126, 14:35); *an naʿbuda* (11:62, 14:35).

**Frasa umum (bukan tautan bermakna):** *alladhīna āmanū* (182 ayat); *min qabli* (92 ayat); *l-samāwāti wal-arḍa* (133 ayat); *khalaqa l-samāwāti* (29 ayat); *mina l-samāi* (50 ayat); *l-samāi māan* (20 ayat); *al-layla wal-nahāra* (17 ayat); *min kulli* (39 ayat); *l-lahi lā* (63 ayat); *wa-idh qāla* (16 ayat).

## §9 Penutup

### §9.1 Rekap verifikasi (D-20298)

| Butir | D | Hasil |
|---|---|---|
| Teks Arab + SHA per ayat | D-20261 | SHA berkas Tanzil COCOK; SHA per ayat tercantum §3.1 |
| Token (NTOK) | D-20262 | 21/25/9/15/13 = 83; baseline QS 14 dihitung 830 |
| Transliterasi | D-20263 | Bentuk QAC; 26 selisih skrip-vs-QAC terdaftar |
| Waqf | D-20264 | 5 (ۖ 3, ۚ 1, ۗ 1); kumulatif lokal 2.344 |
| Codepoint | D-20265 | Total §3.1; baru vs Surah 2: [] |
| Bimas | D-20266 | 403 (34 byte, md5 tercatat) + 000 tanpa berkas — gagal |
| Bayna.co | D-20267 | 404 (5.419 byte, md5 tercatat) — mati |
| Saheeh | D-20268 | Mentah 1.004 kar; bersih 917 kar; sup 3 |
| R33 | D-20269 | 1.108 kar; sup 0 |
| Pra-2019 | D-20270 | 1.183 kar |
| Rasio difflib | D-20271 | 0,7378 / 0,5988 / 0,8797 / 0,7257 / 0,9244 |
| Tanda akhir ayat | D-20272 | Sama hanya 14:34; BEDA 14:31, 14:32, 14:33, 14:35 |
| §3.5 DRAF | D-20273 | DRAF (Bimas gagal) — P1839 |
| QC v4 | D-20274 | Kata murni 5/5; strict 1/5; strip-tatweel 5/5 |
| AQC | D-20275 | 06ED 9 vs 0; 06E2 0 vs 0; normBOTH 5/5 |
| D-5839/D-6039 + divergensi | D-20276 | Hidup 5 lokus; divergensi 0 |
| Batas mushaf | D-20277 | Hal. 259→260; rukuk 215→216; rubʿ 104; Juz 13 |
| Morfologi ringkasan | D-20278 | 58 berkonten (51 T + 6 D + 1 nama diri) + 25 fungsi |
| Akar/lema/berlema ganda | D-20279 | 46 akar; 51 lema; 5 akar berlema ganda |
| Akar baru | D-20280 | 1 — ḥ-ṣ-y (14:34:11) |
| Lokus DRAF | D-20281 | 6 lokus (§4.3) |
| Saksi ẓarf | D-20282 | 0 baru; 1284–1293 tidak terpakai |
| Lema tanpa preseden | D-20283 | 24 (QS 3–4); 7 benar-benar baru (QS 3–13) |
| Keputusan kelas | D-20284 | §4.6 (26 keputusan) |
| Hitungan kelas | D-20285 | §4.1 |
| Hamka TIDAK ADA | D-20286 | KOSONG — P1840 |
| Mishbah TIDAK ADA + F-334 | D-20287 | KOSONG; F-334 tetap 95 — P1841 |
| Panjang tafsir | D-20288 | §5.3–§5.6 |
| Qurano | D-20289 | Slug 14-ibrahim; 200; 14:32 IDENTIK — P1845 |
| D-1472 | D-20290 | 5/5 + 5/5 |
| Asbab | D-20291 | 0 kandidat — P1844 |
| Qiraat | D-20292 | 0 lokus — P1843 |
| E8 | D-20293 | Tetap TERBUKA |
| D-1503 | D-20294 | 98/773; 97/772 — DIPUTUSKAN pengguna 2026-12-10 (R-QS14-07: angka yang berlaku; selisih vs rekonsiliasi pra-koreksi — P1846) |
| Rujukan Tahlili 6 | D-20295 | 6 bernomor (terverifikasi) + 12 label nama-surah |
| Jebakan adaptasi skrip | D-20296 | §2 (a)–(f) |
| Kasus khusus rentang | D-20297 | `ktfeã` 14:35; slug Qurano; ḥ-ṣ-y; Juz 13/14 belum tercapai |
| Rekap serah terima | D-20298 | §9.3 |

### §9.2 Pertanyaan terbuka

**P (butir terbuka, P1839–P1846):**
- **P1839 — §3.5 DRAF (Bimas).** Terjemahan Kemenag 2019 rentang ini DRAF karena Bimas gagal (403 + 000). Apakah R33 dari Quran.com (tr33) cukup sebagai pengganti sementara, atau menunggu Bimas pulih?
- **P1840 — Hamka QS 14 TIDAK ADA.** `hamka02.txt` berakhir di penutup QS 4. Apakah ada sumber Hamka lain untuk QS 14, atau kartu tetap kosong?
- **P1841 — Mishbah QS 14 TIDAK ADA.** `mishbah2.txt` berakhir di tengah AYAT 153 QS 4. Apakah ada sumber Mishbah lain untuk QS 14, atau kartu tetap kosong? F-334 tetap 95 tidak terukur.
- **P1842 — Shihab/Muntakhab bernada tafsir.** Rasio Shihab/R33-bersih 1,25–1,69; Muntakhab +1 kar/ayat (titik penutup). Lanjutan pola QS 10–13 — dicatat saja.
- **P1843 — Qiraat 0 lokus.** Tidak ada lokus qiraat di rentang ini ('qiraat' 0×, 'kiraah' 0×, 'dibaca' 0×, 'bacaan' 0×, 'membaca' 0×, 'nasakh' 0×). Apakah cukup dicatat, atau perlu pemeriksaan sumber qiraat lain?
- **P1844 — Asbab 0 kandidat.** Hanya 'sebab' kausal (daya apung kapal) di Tahlili 14:32. Apakah cukup dicatat, atau perlu pemeriksaan sumber asbab lain?
- **P1845 — Qurano 14:31 rasio 0,9116.** Seluruh selisih spasi sebelum tanda baca, kata terbelah, dan kutip lurus vs kurva — artefak Qurano, bukan perbedaan isi. Dicatat saja.
- **P1846 — D-1503: angka skrip vs rekonsiliasi selisih 1.** Skrip `paralel-14-31-35.py` mencetak strip-rub 98/773 dan keep-rub 97/772 (sama dengan run QS 13), sementara rekonsiliasi QS 13 §8 mencatat sesudah QS 13 strip-rub 99/774 dan keep-rub 98/773. Tidak dikoreksi di rentang ini; koordinator menetapkan angka resmi. DIPUTUSKAN pengguna 2026-12-10 (R-QS14-07): angka resmi adalah 98/773, 97/772; 99/774 adalah nilai pra-koreksi.

**Q (butir pertanyaan, Q761–Q764):**
- **Q761 — *l-samāi* (14:32:8) DRAF vs T terbelah.** Lema *samāʾ* singular terbelah 10 DRAF vs 14 T; preseden mutakhir QS 13 17:3 DRAF; R-QS13-09 (DIPUTUSKAN: dibiarkan apa adanya). Apakah DRAF dipertahankan?
- **Q762 — *lā* (14:34:10) PRO vs NEG.** QAC menyatakan PRO (prohibition particle); *lā* lain di rentang ini NEG. Apakah kelas PRO dipertahankan?
- **Q763 — *wa-uj'nub'nī* (14:35:9) lema *ajnaba* (bentuk IV) tanpa preseden.** Apakah lema *ajnaba* dipertahankan (vs *janaba*)?
- **Q764 — *laẓalūmun* (14:34:14) lema *ẓalūm* (baru) vs *ẓālim* (preseden 20×+).** Apakah lema *ẓalūm* dipertahankan, atau diseragamkan ke *ẓālim*?

### §9.3 Serah terima (D-20298)

- **Rentang berikutnya:** 14:36–40.
- **Saksi bebas berikutnya:** tetap **1284** (1284–1293 tidak terpakai di rentang ini).
- **Nomor D berikutnya:** **D-20321** (blok rentang ini D-20261–D-20320; terakhir terpakai D-20298; D-20299–D-20320 tidak terpakai).
- **Nomor P/Q berikutnya:** **P1847, Q765.**
- **Batas mushaf akhir rentang ini:** halaman **260**, rukuk **216**, hizb **26**, rubʿ **104**, Juz **13**.
- **Turunan lokal untuk koordinator (REKONSILIASI KOORDINATOR):** +83 token (lab 32.658 → 32.741 bila diterima); +1 akar baru (981 → 982 bila diterima, TERVALIDASI); D-1472 lokal 5/5 + 5/5 (→ 1.493/1.496 dan 788/794 bila diterima); waqf +5 (→ 2.344 bila diterima); Juz 13 s.d. 14:35 = 1.783 + token 14:1–30 (dossier paralel) + 83 — koordinator yang merekonsiliasi; dossier ini TIDAK mengklaim angka Juz sendiri.
- **Tidak ada push, tidak ada prototipe, prompt cross-check hanya ditulis** (sesuai instruksi tugas).

### §9.4 Koreksi atas dossier lalu

**Satu koreksi metode atas dossier QS 13 yang ditemukan** dalam pekerjaan rentang ini, plus dua catatan terkait:
- (a) **REF_PAT2 QS 13 melewatkan rujukan berpola "( al-‘Ankabūt/29: 65)"** karena pola lama tak memuat ‘ U+2018 — pola yang diperbaiki di rentang ini menangkap 6 rujukan bernomor, termasuk "( al-‘Ankabūt/29: 45 )" yang berpola sama. Klaim QS 13 "Tahlili 0 rujukan bernomor" (D-19755) perlu dicek ulang oleh koordinator dengan pola baru atas rentang QS 13 — dossier ini TIDAK mengubah angka QS 13, hanya melaporkan temuan metodenya.
- (b) **Selisih D-1503 1 grup/pasangan** antara angka skrip (98/773; 97/772) dan rekonsiliasi QS 13 §8 (99/774; 98/773) — DIPUTUSKAN pengguna 2026-12-10 (R-QS14-07): angka skrip yang berlaku; 99/774 adalah nilai pra-koreksi.
- (c) **Tidak ada koreksi isi lain atas dossier QS 13 yang ditemukan** dalam pekerjaan rentang ini. Slug Qurano QS 14 (`14-ibrahim`) langsung 200 tanpa percobaan 404 — berbeda dari QS 13 yang sempat 404 di dua varian slug.

## Berkas kerja

Semua di `~/workspace/goals/qur-an-corpus-lab/hidden_files/`:

- `dossier-ibrahim-14-31-35.md` — dossier ini.
- `morph-table-14-31-35.json` — 83 baris {v, i, kata, lema, akar, kelas, status}.
- `morph-rows-14-31-35.json` — 83 baris parse QAC (tanpa tambalan).
- `teks-tafsir-14-31-35.txt` — teks penuh tafsir surahquran rentang ini (§5.3–§5.6).
- `fetch-14-31-35-web.py` / `fetch-14-31-35-web.out` — fetch QC/AQC/surahquran/qurano/Bimas/Bayna (slug Qurano `14-ibrahim`).
- `fetch-14-31-35-qac.py` / `fetch-14-31-35-qac.log` — fetch QAC 83/83.
- `parse-qac-14-31-35.py` / `parse-qac-14-31-35.out` — parse QAC → morph-rows.
- `analisis-14-31-35.py` / `analisis-14-31-35.out` — analisis teks/waqf/codepoint → morph-table.
- `translit-14-31-35.py` / `translit-14-31-35.out` — transliterasi SKB 1987 (26 selisih skrip-vs-QAC; daftar lengkap di §3.1).
- `analisis-tafsir-14-31-35.py` / `analisis-tafsir-14-31-35.out` — parse tafsir → `surahquran-14-31-35-parsed.json` (+ `.mine` + `.bak`).
- `d1472-ulang-14-31-35.py` / `d1472-ulang-14-31-35.out` / `d1472-ulang-14-31-35.json` — D-1472 (5/5 + 5/5).
- `paralel-14-31-35.py` / `paralel-14-31-35.out` — paralelisme D-1503 (98/773; 97/772 — DIPUTUSKAN pengguna 2026-12-10, R-QS14-07; lihat P1846).
- `prompt-crosscheck-gemini-14-31-35.md` — 10 klaim (ditulis saja, tidak dikirim).
- `prompt-crosscheck-openclaw-14-31-35.md` — 10 klaim (ditulis saja, tidak dikirim).
- `qc-14-31-35/` — 5 berkas `qc-14-*.json` (Quran.com: teks + terjemahan tr20/tr33).
- `qac-14-31-35/` — 83 berkas `morph-14-*.html` (QAC Leeds).
- `aqc-14-31.json`–`aqc-14-35.json`, `aqc-id-14-31.json`–`aqc-id-14-35.json` — AQC + pra-2019.
- `surahquran-14-31.html`–`surahquran-14-35.html` — terverifikasi QS 14 (judul "Tafsir surat Ibrahim ayat …").
- `qurano-14-31.html`–`qurano-14-35.html` — slug `14-ibrahim`, terverifikasi QS 14.
- `bayna-14-31-35.html`, `bimas-14-31-35-webapi-verses.json`, `bimas-14-31-35-webapi-quran.json` — bukti Bimas/Bayna (attempt endpoints 000 tanpa berkas).
