# Dossier QS 9 At-Tawbah 9:126–129

**Rentang:** 9:126–129 (4 ayat, Juz 11) · **Juz:** 11 · **Surah:** At-Tawbah (9) — **RENTANG PENUTUP SURAH**
**Tanggal kerja:** 8–9 Desember 2026 · **Status:** SELESAI (dossier) — crosscheck BELUM DIKIRIM

## §1 Pendahuluan

Rentang ini adalah **penutup Surah At-Taubah**: ayat 126 (tidakkah mereka memperhatikan bahwa mereka diuji sekali atau dua kali setiap tahun, namun tidak juga bertobat dan tidak mengambil pelajaran), 127 (apabila diturunkan suatu surah, sebagian munafik saling berpandangan lalu pergi sembunyi-sembunyi — Allah telah memalingkan hati mereka karena mereka kaum yang tidak mengerti), 128 (sungguh telah datang kepada kalian seorang rasul dari kaum kalian sendiri — berat terasa olehnya penderitaan kalian, sangat menginginkan kebaikan bagimu, amat belas kasihan lagi penyayang terhadap mukmin), 129 (jika mereka berpaling, katakanlah: cukuplah Allah bagiku, tidak ada tuhan selain Dia, hanya kepada-Nya aku bertawakal, dan Dia adalah Rabb yang memiliki ʿArsy yang agung). **Tidak ada basmalah di awal surah ini** (baris Tanzil 9:1 dimulai dengan *barāʾah*); **tidak ada tanda sajdah** (U+06E9 ×0 di seluruh QS 9).

**Ringkasan angka rentang ini:**

| Ukuran | Nilai |
|---|---|
| Token (NTOK) | 16 / 21 / 14 / 15 = **66** |
| Karakter Arab (Tanzil) | 111 / 152 / 113 / 109 = **485** |
| Akar berbeda | 33 (36 lema; 3 akar berlema ganda: r-ʾ-y, ʾ-l-h, ṣ-r-f) |
| Akar BARU | **0 — tidak ada** |
| Total akar lab | **REKONSILIASI KOORDINATOR** |
| Lokus DRAF | **3** (ʾ-l-h 3×) |
| Saksi ẓarf BARU | **0 — tidak ada**; 511–513 dialokasikan, 3 tidak terpakai |
| Waqf | 3 (ۖ ×2, ۚ ×1); tanpa ۞ = 3, dengan ۞ = 3 (۞ 0); kumulatif total **REKONSILIASI KOORDINATOR** |
| Mushaf | halaman **207**; rukuk **171**; hizb **21**, rubʿ **83**, juz **11** |
| F-334 | **95** (tetap; TIDAK TERUKUR untuk rentang ini — bukan +0) |
| D-1472 | rentang-lokal **4/4 strong** (terjemahan-saja) dan teks utuh **4/4**; kumulatif **REKONSILIASI KOORDINATOR** |
| D-1503 | **tidak berubah** (98/773, 97/772); paralel ayat-utuh baru: **TIDAK ADA** di rentang ini |
| Bimas | **gagal ke-214**; lubang **1055 ayat** (REKONSILIASI KOORDINATOR) |
| Bayna.co | MATI (404; md5 `bd307140aef77e7f4d0a975058218b11`) |
| Nomor D | **D-15122–D-15160** (39 butir); D-15161–D-15181 tidak terpakai (21 nomor) |

## §2 Metode

Sama seperti rentang lalu (dossier 8:1–5), dengan penekanan:

- **Teks Arab HANYA dari** `hidden_files/tanzil/quran-uthmani-txt2.txt`, diverifikasi SHA-256 byte-per-byte per ayat; salinan warisan tidak dipercaya, tidak ada transkripsi tangan. Berkas Tanzil SHA-256: `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (COCOK). **§3.1 disalin programatis dari Tanzil** (digest dibangkitkan skrip, lalu diverifikasi byte-per-byte — pelajaran QS 7: 34 sel Arab ketikan tangan harus diperbaiki koordinator).
- **NTOK dihitung sendiri dari Tanzil dan disilang QC v4 SEBELUM fetch QAC; token waqf BUKAN kata; QS 9 TIDAK ADA basmalah** (baris Tanzil 9:1 dimulai *barāʾah*) — tidak ada pengurang basmalah; NTOK 16/21/14/15 = 66. QAC Leeds `wordmorphology.jsp` per lokus (66/66, bad = []), mentah disimpan di `qac-9-126-129/`, diparse ke `morph-rows-9-126-129.json`. Parser QAC menangani akar kuadriliteral — di rentang ini 0 lokus kuadriliteral, tetapi cabang parser tetap ada.
- **Terjemahan:** Kemenag 2019 + Saheeh International. Bimas dibaca langsung dan bukti gagalnya disimpan (403 terus). Quran.com resource 33 (R33) adalah redaksi ketiga, bukan Bimas 2019 — §3.5 diberi label DRAF. Transliterasi SKB 1987 (gabungan kata QAC, D-12925; tidak ada selisih skrip-vs-QAC yang dihitung terpisah untuk QS 9 — transliterasi ADALAH bentuk QAC).
- **Tafsir** Hamka/Quraish Shihab/Kemenag diringkas dengan kata sendiri; uraian tafsir kosong TIDAK diisi dari tafsir lain. Status TERVALIDASI/DRAF per akar. Saksi ẓarf per-lokus (kriteria R-QS8-06, diputuskan pengguna: lokus ẓarf berakar TERVALIDASI kelas LOC/T + N-temporal → saksi; T murni fungsi tanpa akar → BUKAN saksi; DRAF-bentuk → bukan; N-kelas ẓarf-makan yang berfungsi genitif → BUKAN saksi). Asbab TAHAN DRAF bila belum terverifikasi dari sumber primer (ILL ditunda atas keputusan pengguna 2026-12-08). Qiraat selain Hafs DRAF tanpa tabel varian (pola grep mencakup “membaca” selain “dibaca”). Akar baru diverifikasi 0-hit pola eksak `| akar |` (string count, BUKAN regex — jebakan ṣ/ṭ QS 7) atas seluruh berkas .md di hidden_files (KECUALI `dossier-al-taubah-9-*.md` yang ditulis paralel oleh pekerja lain) DAN dicek vs `morph-table-*.json` rentang lain (kunci `akar`) DAN `morph-rows-3-*.json` (kunci `root` — perbaikan bug warisan `roots_in_jsons`).
- **F-334** metode TERKUNCI (sensitif-tanda-baca, atas blok Mishbah UTUH termasuk terjemahan dan komentar — jangan hitung ulang rentang lalu). Tidak ada blok Mishbah untuk rentang ini, sehingga F-334 tidak dapat diukur; dicatat “tidak terukur”, BUKAN +0. **Normalisasi AQC** U+0621→U+0654 hanya per-lokus, tidak pernah global (D-5839/D-6039). Prosedur strip AQC: strip U+06ED + U+06E2; difflib autojunk=False.
- **D-1472 normalizer DIPERLUAS (putusan koordinator D-7482, 2026-12-02):** kupas apostrof/tanda kutip AWAL (`'`, `‘`, `"`, `“`) di samping koma penutup (D-7237) — berlaku ke depan; normalizer juga menyatukan `'` lurus → `’` kurva dan mengupas `“”"` di mana saja. D-1472 diukur atas teks Shihab/Muntakhab surahquran APA ADANYA dan atas bagian terjemahan saja (putusan D-7540) — di rentang ini "( 1)" 0×, sehingga teks utuh = terjemahan; lihat `d1472-ulang-9-126-129.py`.
- **Jebakan adaptasi skrip (T5/D-8663, rentang 6:26–30; T13/D-8727, rentang 6:31–35; T11, rentang 6:161–165; T11, rentang 7:1–5; T11, rentang 8:1–5):** (a) skrip QS 8 yang diadaptasi semula masih membaca `surahquran-8-{a}.html` / `qurano-8-{a}.html` — pola nama itu TIDAK tercakup penggantian string; (b) dict NTOK hardcoded — pola dengan spasi itu TIDAK tercakup penggantian string, sehingga run mati KeyError; (c) tuple tag Mishbah / daftar uji ukuran grup D-1503 / nilai dict NTOK di badan skrip — ketiganya tidak tercakup penggantian string bila hanya kunci yang diganti. **Diperiksa di rentang ini:** adaptasi dilakukan dengan transformasi Python eksplisit (bukan sed buta) + grep verifikasi `surahquran-8|qurano-8|aqc-8|qac-8|qc-8|QS 8|Surah 8` = 0 sisa di skrip baru; NTOK ditulis baru (bukan hasil sed). Dua bug generator tertangkap di rentang ini: (i) `.format()` atas templat berisi `{http_code}` melempar KeyError sesudah `open('w')` memotong berkas (berkas 0-byte) — diperbaiki dengan `.replace()` placeholder; (ii) `{{v}}`/`{{i}}` ganda lolos ke skrip hasil (nama berkas literal `{v}`) — diperbaiki dan skrip dibangkitkan ulang. QC-words sempat salah hitung (memakai `text_uthmani` yang None pada objek kata + menyertakan penanda `end`) — diperbaiki ke `char_type_name=='word'`. Lihat T-jebakan di §6.
- **Angka kumulatif:** rentang QS 9 lain berjalan paralel, sehingga total lab, total akar lab, D-1472 kumulatif, waqf kumulatif, dan Juz 11 TIDAK dapat diketahui dari rentang ini saja — semuanya ditulis **REKONSILIASI KOORDINATOR** dan hanya angka rentang-lokal yang dilaporkan. Keadaan berjalan sebelum QS 9 (untuk referensi, dari tugas): total lab 23.780 token (23.751 + 29 Fatihah); akar lab 855 (845 TERVALIDASI, 10 DRAF); D-1472 kumulatif terjemahan-saja 975/976, teks-utuh 278/279 (mentah 278/280); waqf total 1.717; Juz 10 s.d. 8:75 = 644; Bimas gagal kumulatif 188, lubang 926 ayat; F-334 = 95; E8 TERBUKA; D-48 KONFLIK. **Turunan rentang-lokal untuk koordinator (bukan klaim kumulatif):** +66 token; +0 akar baru; D-1472 lokal 4/4 (→ 979/980 terjemahan-saja bila diterima); waqf +3 (→ 1720 bila diterima).
- Perintah verifikasi exit-code-safe (`grep -c ... || true`, `diff ... || true` bila perbedaan diharapkan); nilai dari hitungan/output, bukan exit code.

## §3 Teks dan terjemahan

### §3.1 Teks Arab (Tanzil) dan transliterasi (D-15122–D-15124)

| Ayat | Arab (Tanzil, UTF-8) |
|---|---|
| 9:126 | أَوَلَا يَرَوْنَ أَنَّهُمْ يُفْتَنُونَ فِى كُلِّ عَامٍ مَّرَّةً أَوْ مَرَّتَيْنِ ثُمَّ لَا يَتُوبُونَ وَلَا هُمْ يَذَّكَّرُونَ |
| 9:127 | وَإِذَا مَآ أُنزِلَتْ سُورَةٌ نَّظَرَ بَعْضُهُمْ إِلَىٰ بَعْضٍ هَلْ يَرَىٰكُم مِّنْ أَحَدٍ ثُمَّ ٱنصَرَفُوا۟ ۚ صَرَفَ ٱللَّهُ قُلُوبَهُم بِأَنَّهُمْ قَوْمٌ لَّا يَفْقَهُونَ |
| 9:128 | لَقَدْ جَآءَكُمْ رَسُولٌ مِّنْ أَنفُسِكُمْ عَزِيزٌ عَلَيْهِ مَا عَنِتُّمْ حَرِيصٌ عَلَيْكُم بِٱلْمُؤْمِنِينَ رَءُوفٌ رَّحِيمٌ |
| 9:129 | فَإِن تَوَلَّوْا۟ فَقُلْ حَسْبِىَ ٱللَّهُ لَآ إِلَٰهَ إِلَّا هُوَ ۖ عَلَيْهِ تَوَكَّلْتُ ۖ وَهُوَ رَبُّ ٱلْعَرْشِ ٱلْعَظِيمِ |

SHA-256 per ayat (dari berkas Tanzil, hex penuh — D-15122):
- 9:126 `71927a4f649c55eb2a120d87574ebd369799d0305e031ee8cca36253149fbe3f`
- 9:127 `a4909cd67239a6ae033d9691706c9952010345ce0a343e8cdd0d999ae9e41207`
- 9:128 `b5e59ac9ed25370a6bb55e9cb99a503d9c308147677c661fc7762ecdf808591e`
- 9:129 `d092088d1d0436efe40f6cf2cc5d4929647a4b2566e2ea98055997f9d7da367f`

NTOK: 9:126 = 16 / 9:127 = 21 / 9:128 = 14 / 9:129 = 15 — **total 66** (D-15123; QS 9 TIDAK ADA basmalah — tidak ada pengurang; token waqf bukan kata).
Karakter Arab (Tanzil): 9:126 = 111 / 9:127 = 152 / 9:128 = 113 / 9:129 = 109 — **total 485**.
Surah 9 s.d. 9:129, Juz 11 s.d. 9:129, dan total lab = **REKONSILIASI KOORDINATOR**.

**Transliterasi (SKB 1987; bentuk token QAC dipakai — D-15124):**
- 9:126: *awalā yarawna annahum yuf'tanūna fī kulli ʿāmin marratan aw marratayni thumma lā yatūbūna walā hum yadhakkarūna*
- 9:127: *wa-idhā mā unzilat sūratun naẓara baʿḍuhum ilā baʿḍin hal yarākum min aḥadin thumma inṣarafū ṣarafa l-lahu qulūbahum bi-annahum qawmun lā yafqahūna*
- 9:128: *laqad jāakum rasūlun min anfusikum ʿazīzun ʿalayhi mā ʿanittum ḥarīṣun ʿalaykum bil-mu'minīna raūfun raḥīmun*
- 9:129: *fa-in tawallaw faqul ḥasbiya l-lahu lā ilāha illā huwa ʿalayhi tawakkaltu wahuwa rabbu l-ʿarshi l-ʿaẓīmi*

**Waqf (D-15125):** 3 — ۖ ×2, ۚ ×1.
- 9:126: tidak ada.
- 9:127: ۚ ×1.
- 9:128: tidak ada.
- 9:129: ۖ ×2.
Total waqf kumulatif = REKONSILIASI KOORDINATOR. Tanpa ۞ = 3; dengan ۞ = 3 (۞ 0 di rentang ini).

**Codepoint total rentang ini (D-15126):** syaddah 22, dagger-alif 3, waslah 6, maddah 3, sukun 32, U+06DF 2, fathatan 1, dammatan 7, kasratan 3, U+0621 2. **U+06E0 (dagger alif, R-06): 0** — tidak ada lokus U+06E0 di rentang ini (sudah masuk daftar CPS skrip analisis; hitungan 0 terverifikasi, bukan terlewat). U+06ED / U+06E2 / U+06E7 = 0 di Tanzil.
- 9:126: syaddah 8, sukun 6, fathatan 1, kasratan 1.
- 9:127: syaddah 6, dagger-alif 2, waslah 2, maddah 1, sukun 9, U+06DF 1, dammatan 2, kasratan 2.
- 9:128: syaddah 3, waslah 1, maddah 1, sukun 9, dammatan 5, U+0621 2.
- 9:129: syaddah 5, dagger-alif 1, waslah 3, maddah 1, sukun 8, U+06DF 1.
Codepoint baru vs Surah 2: **[] (tidak ada)**. Rincian per kata: lihat `analisis-9-126-129.out` ("codepoint per kata").

### §3.2 Bimas (D-15127)

| Ukuran | Nilai |
|---|---|
| Bimas web-api verses (`/api/verses/9/1`) | 403, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — IDENTIK dengan rentang lalu |
| Bimas web-api quran (`/api/quran/9/1`) | 403, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — IDENTIK |
| Bimas attempt/site | 200, 4999 byte, md5 `1caa43f0912bba57f94bc772dec7c13a` — IDENTIK dengan rentang lalu |

**Bimas gagal ke-214**; **lubang 1055 ayat** (REKONSILIASI KOORDINATOR). Terjemahan Kemenag 2019 tetap TIDAK dapat dibaca dari sumber primer; §3.5 memakai R33 (DRAF).

### §3.3 Bayna.co (D-15128)

Bayna.co MATI: 404, 5417 byte, md5 `bd307140aef77e7f4d0a975058218b11` — sama di semua rentang QS 9 (bukti `bayna-9-126-129.html`).

### §3.4 Saheeh International (D-15129)

Mentah 110 / 213 / 194 / 163 = **680 kar**; bersih sesudah strip `<sup>` sama **680 kar**; `<sup>` 0.
- 9:126: "Do they not see that they are tried every year once or twice but then they do not repent nor do they remember?"
- 9:127: "And whenever a sūrah is revealed, they look at each other, [as if saying], "Does anyone see you?" and then they dismiss themselves. Allāh has dismissed their hearts because they are a people who do not understand."
- 9:128: "There has certainly come to you a Messenger from among yourselves. Grievous to him is what you suffer; [he is] concerned over you [i.e., your guidance] and to the believers is kind and merciful."
- 9:129: "But if they turn away, [O Muḥammad], say, "Sufficient for me is Allāh; there is no deity except Him. On Him I have relied, and He is the Lord of the Great Throne.""

### §3.5 Terjemahan Kemenag 2019 (DRAF — Bimas tidak dapat dibaca) (D-15130–D-15134)

Karena Bimas gagal, teks di bawah ini adalah Quran.com resource 33 (R33) — redaksi ketiga, BUKAN Kemenag 2019 primer. **Status: DRAF** (P1151).

**R33 (tr33):** mentah 182 / 275 / 235 / 223 = **915 kar**; bersih sama **915 kar** (`<sup>` 0) (D-15130).
- 9:126: "Dan tidaklah mereka (orang-orang munafik) memperhatikan bahwa mereka diuji sekali atau dua kali setiap tahun, namun mereka tidak (juga) bertobat dan tidak (pula) mengambil pelajaran?"
- 9:127: "Dan apabila diturunkan suatu surah, satu sama lain di antara mereka saling berpandangan (sambil berkata), "Adakah seseorang (dari kaum muslimin) yang melihat kamu?" Setelah itu mereka pun pergi. Allah memalingkan hati mereka disebabkan mereka adalah kaum yang tidak memahami."
- 9:128: "Sungguh, telah datang kepadamu seorang rasul dari kaummu sendiri, berat terasa olehnya penderitaan yang kamu alami, (dia) sangat menginginkan (keimanan dan keselamatan) bagimu, penyantun dan penyayang terhadap orang-orang yang beriman."
- 9:129: "Maka jika mereka berpaling (dari keimanan), maka katakanlah (Muhammad), "Cukuplah Allah bagiku; tidak ada tuhan selain Dia. Hanya kepada-Nya aku bertawakal, dan Dia adalah Tuhan yang memiliki Arasy (singgasana) yang agung.""

**Pra-2019 (AQC id.indonesian):** 181 / 275 / 218 / 194 = **868 kar** (D-15131).
- 9:126: "Dan tidaklah mereka (orang-orang munafik) memperhatikan bahwa mereka diuji sekali atau dua kali setiap tahun, dan mereka tidak (juga) bertaubat dan tidak (pula) mengambil pelajaran?"
- 9:127: "Dan apabila diturunkan satu surat, sebagian mereka memandang kepada yang lain (sambil berkata): "Adakah seorang dari (orang-orang muslimin) yang melihat kamu?" Sesudah itu merekapun pergi. Allah telah memalingkan hati mereka disebabkan mereka adalah kaum yang tidak mengerti."
- 9:128: "Sungguh telah datang kepadamu seorang Rasul dari kaummu sendiri, berat terasa olehnya penderitaanmu, sangat menginginkan (keimanan dan keselamatan) bagimu, amat belas kasihan lagi penyayang terhadap orang-orang mukmin."
- 9:129: "Jika mereka berpaling (dari keimanan), maka katakanlah: "Cukuplah Allah bagiku; tidak ada Tuhan selain Dia. Hanya kepada-Nya aku bertawakkal dan Dia adalah Tuhan yang memiliki 'Arsy yang agung"."

**Rasio difflib R33-bersih vs pra-2019 (kata, autojunk=False):** 0.92 / 0.6053 / 0.6667 / 0.7458 (D-15132). Metode: `difflib.SequenceMatcher(None, r33_bersih.split(), pra.split(), autojunk=False).ratio()` atas kata — CATATAN: dossier QS 8/9 awal memakai rasio karakter; angka di sini adalah rasio kata dan TIDAK dapat dibandingkan langsung dengan rasio karakter dossier 8:1–5.
**Tanda akhir ayat (6 karakter terakhir):** 9:126 `jaran?` vs `jaran?` / 9:127 `ahami.` vs `gerti.` / 9:128 `riman.` vs `ukmin.` / 9:129 `gung."` vs `gung".` (D-15133).

Perbedaan pokok R33 vs pra-2019 per ayat:
- 9:126: R33 “namun” vs pra “dan”; R33 “bertobat” vs pra “bertaubat”.
- 9:127: R33 “suatu surah,” vs pra (tidak ada); R33 “sama” vs pra “surat, sebagian mereka memandang kepada yang”; R33 “di antara mereka saling berpandangan” vs pra (tidak ada); R33 “berkata),” vs pra “berkata):”; R33 “seseorang (dari kaum” vs pra “seorang dari (orang-orang”.
- 9:128: R33 “Sungguh,” vs pra “Sungguh”; R33 “rasul” vs pra “Rasul”; R33 “penderitaan yang kamu alami, (dia)” vs pra “penderitaanmu,”; R33 “penyantun dan” vs pra “amat belas kasihan lagi”; R33 “yang beriman.” vs pra “mukmin.”.
- 9:129: R33 “Maka jika” vs pra “Jika”; R33 “katakanlah (Muhammad),” vs pra “katakanlah:”; R33 “tuhan” vs pra “Tuhan”; R33 “bertawakal,” vs pra “bertawakkal”; R33 “Arasy (singgasana)” vs pra “'Arsy”.

### §3.6 QC v4 dan AQC (D-15135–D-15138)

**QC v4 (D-15135):** kata murni COCOK 4/4; strict 3/4; **4/4 sesudah strip tatweel**. Tatweel QC total 1 vs Tanzil 0.
- 9:126: QC tatweel=0 TNZ tatweel=0 strict=True strip-tatweel=True.
- 9:127: QC tatweel=0 TNZ tatweel=0 strict=True strip-tatweel=True.
- 9:128: QC tatweel=0 TNZ tatweel=0 strict=True strip-tatweel=True.
- 9:129: QC tatweel=1 TNZ tatweel=0 strict=False strip-tatweel=True; kata 7 *إِلَـٰهَ*.

**AQC (D-15136):** U+06ED **5 vs 0**; U+06E2 **2 vs 0**; U+06E6 0 vs 0; tatweel 0 vs 0; U+0621 **2 vs 2**; U+0654 0 vs 0; U+06DF 2 vs 2; **U+06E0 0 vs 0**. Strip-06ED **2/4**; strip-06ED+06E2 **4/4**; +tatweel 4/4; normBOTH 4/4. **Residu pasca-strip: TIDAK ADA**.
- 9:126: AQC strip-06ED=False strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=0 06E2=1 0621=0 tat=0 0654=0 | TNZ 06ED=0 06E2=0 0621=0 tat=0 0654=0 06E6=0).
- 9:127: AQC strip-06ED=False strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=2 06E2=1 0621=0 tat=0 0654=0 | TNZ 06ED=0 06E2=0 0621=0 tat=0 0654=0 06E6=0).
- 9:128: AQC strip-06ED=True strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=3 06E2=0 0621=2 tat=0 0654=0 | TNZ 06ED=0 06E2=0 0621=2 tat=0 0654=0 06E6=0).
- 9:129: AQC strip-06ED=True strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=0 06E2=0 0621=0 tat=0 0654=0 | TNZ 06ED=0 06E2=0 0621=0 tat=0 0654=0 06E6=0).

**D-5839/D-6039 HIDUP di 2 lokus (D-15137):** normalisasi satu-arah U+0621→U+0654 atas AQC saja akan MERUSAK lokus ini, karena kedua sumber sepakat memakai U+0621: 9:128 kata 2 *jāakum*; 9:128 kata 13 *raūfun*.

**Batas mushaf (D-15138):** QC + AQC sepakat 4/4 — 9:126: halaman 207, ruku 171, hizb 21, rubʿ 83, juz 11; 9:127: halaman 207, ruku 171, hizb 21, rubʿ 83, juz 11; 9:128: halaman 207, ruku 171, hizb 21, rubʿ 83, juz 11; 9:129: halaman 207, ruku 171, hizb 21, rubʿ 83, juz 11.
**Ini penutup Surah At-Taubah — halaman 207, ruku 171, hizb 21, rubʿ 83, Juz 11 adalah batas akhir surah; ayat terakhir surah adalah 9:129.** Tidak ada tanda sajdah di ayat penutup (U+06E9 ×0).

## §4 Morfologi (QAC Leeds)

### §4.1 Ringkasan morfologi (D-15139–D-15140)

**66/66 kata dimorfologi; mismatch kata-vs-tokenline []; mismatch fungsi-vs-akar [].**
- 9:126: berkonten 8 (T8 D0), fungsi 8.
- 9:127: berkonten 13 (T12 D1), fungsi 8.
- 9:128: berkonten 9 (T9 D0), fungsi 5.
- 9:129: berkonten 9 (T7 D2), fungsi 6.
**Total: 39 berkonten (36 T + 3 D) + 27 fungsi = 66.**

**33 akar berbeda; 36 lema; 3 akar berlema ganda:** r-ʾ-y (raʾā, rāʾā), ʾ-l-h (Allāh, ilāh), ṣ-r-f (inṣarafa, ṣarafa).

Kelas berkonten: ADJ 2, N 20, PN 2, V 15. Kelas fungsi: ACC 1, CONJ 5, EMPH 1, INTG 2, NEG 3, P 8, PRON 2, REL 2, REM 2, RES 1.

### §4.2 Akar baru: 0 (D-15141)

**Akar BARU: 0.** Verifikasi 3 lapis: tidak ada akar rentang ini yang 0-hit pola eksak `| akar |` atas berkas .md (kecuali dossier-al-taubah-9-*.md paralel) DAN tidak ada di morph-table JSON QS 3–8 maupun morph-rows-3.

### §4.3 Lokus DRAF (D-15142)

**Lokus DRAF: 3.**
- 127:16 *l-lahu* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 129:5 *l-lahu* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 129:7 *ilāha* (ʾ-l-h, N, lema ilāh) — DRAF.
36 lokus berkonten lainnya TERVALIDASI.

### §4.4 Saksi ẓarf (D-15143)

**Saksi ẓarf BARU: 0.**
**Bukan saksi:** tidak ada lokus ẓarf lain di rentang ini; 126:7 *ʿāmin* = N (lema *ʿām*, TERVALIDASI) — kelas N-temporal, KANDIDAT saksi, TIDAK dinomori (lihat Q418). DIPUTUSKAN pengguna 2026-12-08 (R-QS9-02(3)): TOLAK penomoran — 511 tetap tak dipakai.
Saksi 511–513 dialokasikan; 3 tidak terpakai; bebas berikutnya 514.

### §4.5 Lema tanpa preseden di tabel morfologi QS 3–4 (D-15144)

**12 lema tanpa preseden di tabel morfologi QS 3–4:** faqiha, inṣarafa, marrah, raʾūf, sūrah, tadhakkara, ʿanita, ʿarsh, ʿām, ḥarīṣ, ḥasb, ṣarafa.
Sudah ada di QS 5–8 (1): ʿarsh. **Benar-benar baru vs QS 3–8 (6):** inṣarafa, raʾūf, sūrah, ʿanita, ʿām, ḥarīṣ.

### §4.6 Keputusan kelas (D-15145)

- 126:1 *awalā* — INTG; 126:2 *yarawna* raʾā V; 126:3 *annahum* — ACC; 126:4 *yuf'tanūna* fatana V; 126:5 *fī* — P; 126:6 *kulli* kull N; 126:7 *ʿāmin* ʿām N (N-temporal ʿ-w-m TERVALIDASI — BUKAN saksi; DIPUTUSKAN pengguna 2026-12-08 — R-QS9-02(3); 511 tetap tak dipakai); 126:8 *marratan* marrah N; 126:9 *aw* — CONJ; 126:10 *marratayni* marrah N; 126:11 *thumma* — CONJ; 126:12 *lā* — NEG; 126:13 *yatūbūna* tāba V; 126:14 *walā* — CONJ; 126:15 *hum* — PRON; 126:16 *yadhakkarūna* tadhakkara V.
- 127:1 *wa-idhā* — REM; 127:2 *mā* — REL; 127:3 *unzilat* anzala V; 127:4 *sūratun* sūrah N; 127:5 *naẓara* naẓara V; 127:6 *baʿḍuhum* baʿḍ N; 127:7 *ilā* — P; 127:8 *baʿḍin* baʿḍ N; 127:9 *hal* — INTG; 127:10 *yarākum* rāʾā V; 127:11 *min* — P; 127:12 *aḥadin* aḥad N; 127:13 *thumma* — CONJ; 127:14 *inṣarafū* inṣarafa V; 127:15 *ṣarafa* ṣarafa V; 127:16 *l-lahu* Allāh PN; 127:17 *qulūbahum* qalb N; 127:18 *bi-annahum* — P; 127:19 *qawmun* qawm N; 127:20 *lā* — NEG; 127:21 *yafqahūna* faqiha V.
- 128:1 *laqad* — EMPH; 128:2 *jāakum* jāʾa V; 128:3 *rasūlun* rasūl N; 128:4 *min* — P; 128:5 *anfusikum* anfus N; 128:6 *ʿazīzun* ʿazīz N; 128:7 *ʿalayhi* — P; 128:8 *mā* — REL; 128:9 *ʿanittum* ʿanita V; 128:10 *ḥarīṣun* ḥarīṣ N; 128:11 *ʿalaykum* — P; 128:12 *bil-mu'minīna* muʾmin N; 128:13 *raūfun* raʾūf N; 128:14 *raḥīmun* raḥīm ADJ.
- 129:1 *fa-in* — REM; 129:2 *tawallaw* tawallā V; 129:3 *faqul* qāla V; 129:4 *ḥasbiya* ḥasb N; 129:5 *l-lahu* Allāh PN; 129:6 *lā* — NEG; 129:7 *ilāha* ilāh N (lema ilāh N DRAF); 129:8 *illā* — RES; 129:9 *huwa* — PRON; 129:10 *ʿalayhi* — P; 129:11 *tawakkaltu* tawakkala V; 129:12 *wahuwa* — CONJ; 129:13 *rabbu* rabb N; 129:14 *l-ʿarshi* ʿarsh N; 129:15 *l-ʿaẓīmi* ʿaẓīm ADJ.

### §4.7 Tabel morfologi per lokus (kata | lema | kelas | status) (D-15146)

**9:126:** 1 awalā | — | INTG | F; 2 yarawna | raʾā | V | T; 3 annahum | — | ACC | F; 4 yuf'tanūna | fatana | V | T; 5 fī | — | P | F; 6 kulli | kull | N | T; 7 ʿāmin | ʿām | N | T; 8 marratan | marrah | N | T; 9 aw | — | CONJ | F; 10 marratayni | marrah | N | T; 11 thumma | — | CONJ | F; 12 lā | — | NEG | F; 13 yatūbūna | tāba | V | T; 14 walā | — | CONJ | F; 15 hum | — | PRON | F; 16 yadhakkarūna | tadhakkara | V | T
**9:127:** 1 wa-idhā | — | REM | F; 2 mā | — | REL | F; 3 unzilat | anzala | V | T; 4 sūratun | sūrah | N | T; 5 naẓara | naẓara | V | T; 6 baʿḍuhum | baʿḍ | N | T; 7 ilā | — | P | F; 8 baʿḍin | baʿḍ | N | T; 9 hal | — | INTG | F; 10 yarākum | rāʾā | V | T; 11 min | — | P | F; 12 aḥadin | aḥad | N | T; 13 thumma | — | CONJ | F; 14 inṣarafū | inṣarafa | V | T; 15 ṣarafa | ṣarafa | V | T; 16 l-lahu | Allāh | PN | D; 17 qulūbahum | qalb | N | T; 18 bi-annahum | — | P | F; 19 qawmun | qawm | N | T; 20 lā | — | NEG | F; 21 yafqahūna | faqiha | V | T
**9:128:** 1 laqad | — | EMPH | F; 2 jāakum | jāʾa | V | T; 3 rasūlun | rasūl | N | T; 4 min | — | P | F; 5 anfusikum | anfus | N | T; 6 ʿazīzun | ʿazīz | N | T; 7 ʿalayhi | — | P | F; 8 mā | — | REL | F; 9 ʿanittum | ʿanita | V | T; 10 ḥarīṣun | ḥarīṣ | N | T; 11 ʿalaykum | — | P | F; 12 bil-mu'minīna | muʾmin | N | T; 13 raūfun | raʾūf | N | T; 14 raḥīmun | raḥīm | ADJ | T
**9:129:** 1 fa-in | — | REM | F; 2 tawallaw | tawallā | V | T; 3 faqul | qāla | V | T; 4 ḥasbiya | ḥasb | N | T; 5 l-lahu | Allāh | PN | D; 6 lā | — | NEG | F; 7 ilāha | ilāh | N | D; 8 illā | — | RES | F; 9 huwa | — | PRON | F; 10 ʿalayhi | — | P | F; 11 tawakkaltu | tawakkala | V | T; 12 wahuwa | — | CONJ | F; 13 rabbu | rabb | N | T; 14 l-ʿarshi | ʿarsh | N | T; 15 l-ʿaẓīmi | ʿaẓīm | ADJ | T

Kelas per ayat: 9:126 berkonten N 4, V 4; fungsi ACC 1, CONJ 3, INTG 1, NEG 1, P 1, PRON 1 — 9:127 berkonten N 6, PN 1, V 6; fungsi CONJ 1, INTG 1, NEG 1, P 3, REL 1, REM 1 — 9:128 berkonten ADJ 1, N 6, V 2; fungsi EMPH 1, P 3, REL 1 — 9:129 berkonten ADJ 1, N 4, PN 1, V 3; fungsi CONJ 1, NEG 1, P 1, PRON 1, REM 1, RES 1. (D-15146)

Sumber: `morph-table-9-126-129.json` (66 baris; berasal dari `morph-rows-9-126-129.json` tanpa tambalan). Kelas mengikuti mayoritas preseden per kata (bukan tag pertama QAC semata — lihat §4.6); lema mengikuti lema QAC dengan keputusan §4.6. (D = DRAF, T = TERVALIDASI, F = fungsi.)

## §5 Perbandingan tafsir (Hamka / Quraish Shihab / Kemenag)

### §5.1 Hamka: TIDAK ADA (D-15147)

- hamka02 len raw=2399280 len norm=2341705
- Hamka 'Taubah' sesudah RAW 2398060 (akhir QS 4): 0 | 'Tawbah': 0 | 'At-Taubah': 0
- Hamka '(pangkal ayat 1)' seluruh berkas: 1 | posisi: [949933]
- Hamka '(pangkal ayat 126)' seluruh berkas: 1 | '(ujung ayat 126)' : 1 | '(ayat 126).' : 1
-    posisi '(pangkal ayat 126)': [2025068] (semua harus < 2398060 = akhir QS 4)
- Hamka '(pangkal ayat 127)' seluruh berkas: 1 | '(ujung ayat 127)' : 1 | '(ayat 127).' : 1
-    posisi '(pangkal ayat 127)': [2031156] (semua harus < 2398060 = akhir QS 4)
- Hamka '(pangkal ayat 128)' seluruh berkas: 1 | '(ujung ayat 128)' : 1 | '(ayat 128).' : 1
-    posisi '(pangkal ayat 128)': [2036154] (semua harus < 2398060 = akhir QS 4)
- Hamka '(pangkal ayat 129)' seluruh berkas: 2 | '(ujung ayat 129)' : 1 | '(ayat 129).' : 1
-    posisi '(pangkal ayat 129)': [607441, 2046208] (semua harus < 2398060 = akhir QS 4)
- Hamka 'Surat At-Taubah (Ayat' seluruh berkas: 0 | 'Surat at-Taubah': 2
- Hamka 'Taubah' seluruh berkas: 6 | posisi: [75436, 372600, 722296, 722656, 723688, 1613050]
- mishbah2.txt len=1385717 (berakhir di tengah AYAT 153 QS 4; Mishbah QS 9 TIDAK ADA di sumber lokal)
- Mishbah 'AYAT 126' (batas kata) di seluruh berkas: 1 | posisi: [1301143]
- Mishbah 'AYAT 127' (batas kata) di seluruh berkas: 3 | posisi: [456898, 1302471, 1302490]
- Mishbah 'AYAT 128' (batas kata) di seluruh berkas: 2 | posisi: [460220, 1307293]
- Mishbah 'AYAT 129' (batas kata) di seluruh berkas: 1 | posisi: [1314506]
- F-334: TIDAK TERUKUR untuk rentang 9:126-129 (tidak ada blok Mishbah; D-5330) — TETAP 95, BUKAN +0

§5.1 KOSONG — jangan diisi dari tafsir lain (P1152).

### §5.2 Quraish Shihab (Mishbah): TIDAK ADA (D-15148)

- mishbah2.txt len=1385717 (berakhir di tengah AYAT 153 QS 4; Mishbah QS 9 TIDAK ADA di sumber lokal)
- Mishbah 'AYAT 126' (batas kata) di seluruh berkas: 1 | posisi: [1301143]
- Mishbah 'AYAT 127' (batas kata) di seluruh berkas: 3 | posisi: [456898, 1302471, 1302490]
- Mishbah 'AYAT 128' (batas kata) di seluruh berkas: 2 | posisi: [460220, 1307293]
- Mishbah 'AYAT 129' (batas kata) di seluruh berkas: 1 | posisi: [1314506]

§5.2 KOSONG — jangan diisi dari tafsir lain (P1153). **F-334 tetap 95, TIDAK TERUKUR** untuk rentang ini.

### §5.3 Tafsir Kemenag — Tahlili (D-15149)

Total **6299 kar / 893 kata** (785 / 1163 / 3446 / 905 kar; 109 / 155 / 494 / 135 kata); kar Arab 388.

- **9:126 (785 kar; Arab 0):** Allah tidak membenarkan bahkan mencela sikap munafik yang tetap membangkang, tidak mau bertobat dan tidak pula mengambil pelajaran dari berbagai peristiwa yang telah mereka alami. Padahal kepada mereka setiap tahun telah didatangkan cobaan dan pengalaman pahit serta kekalahan yang seharusnya dapat menambah kuat iman seseorang sehingga mampu membedakan antara yang benar dan yang salah. Berbagai cobaan, ujian, dan pengalaman itu, jika mereka mau merenungkannya dengan baik, tentu akan menyampaikan mereka kepada kesimpulan bahwa Muhammad benar-benar Rasulullah yang diutus Allah. Akan tetapi mereka tetap ingkar, tidak mau bertobat dan mengambil pelajaran; bahkan hati mereka bertambah sesat dan bertambah ingkar.
- **9:127 (1163 kar; Arab 0):** Ayat ini menerangkan sikap dan tindakan munafik di majelis Rasul waktu diturunkan ayat-ayat Al-Qur'an: bila diturunkan satu ayat atau satu surah, mereka saling berpandangan satu sama lain dan mengedipkan mata sebagai isyarat memandang enteng apa yang diturunkan itu — menunjukkan pengaruh kekafiran telah berurat-berakar dalam jiwa mereka. Mereka sebenarnya tidak ingin mendengarkan ayat-ayat itu dari Rasul, dan tidak ingin orang lain mendapat petunjuk darinya. Sikap mereka lainnya: secara diam-diam meninggalkan majelis Rasul seraya saling bertanya kepada sesama temannya, “Apakah ada orang yang melihat kepergian kita meninggalkan majelis itu?” Sedangkan mukmin mendengar dan memperhatikan ayat-ayat itu dengan tunduk dan penuh perhatian. Sikap munafik inilah yang membuat Allah memalingkan hati mereka dari iman dan dari petunjuk-petunjuk dalam ayat-ayat Al-Qur'an — Allah melakukan demikian karena mereka lebih dulu mengingkari seruan Nabi dan tidak menghiraukan petunjuk-petunjuk Al-Qur'an.
- **9:128 (3446 kar; Arab 388):** Ayat ini sekalipun khusus ditujukan kepada bangsa Arab di masa Nabi, tetapi juga ditujukan kepada seluruh umat manusia — semula kepada orang Arab karena kepada merekalah Al-Qur'an pertama kali disampaikan, dalam bahasa Arab, sehingga merekalah yang paling dapat memahami dan merasakan ketinggian sastra Al-Qur'an, dan mudah pula menyampaikan kepada selain Arab; jika orang Arab sendiri tidak mempercayai Muhammad dan Al-Qur'an, tentu selain Arab lebih sukar mempercayainya. Ayat ini seakan mengingatkan orang-orang Arab: telah diutus seorang rasul dari bangsamu sendiri yang kamu ketahui sepenuhnya asal-usul dan kepribadiannya. Sebagian mufassir menafsirkan “rasūlun min anfusikum” dengan hadis: “innā llāha iṣṭafā Kinānah min waladi Ismāʿīl…” (Muslim dan at-Tirmiżī dari Waṡilah bin Asqāʿ) — Allah memilih Bani Kinanah dari keturunan Ismail, Quraisy dari Kinanah, Bani Hasyim dari Quraisy, dan memilihku dari Bani Hasyim — menunjukkan kesucian keturunan Nabi dari suku-suku pilihan bangsa Arab. Nabi mempunyai sifat-sifat mulia: (1) merasa tidak senang jika umatnya ditimpa sesuatu yang tidak diinginkan — dihina karena dijajah dan diperhamba musuh, maupun azab pedih di akhirat; (2) sangat menginginkan umatnya mendapat taufik, bertambah kuat imannya, dan bertambah baik keadaannya — dikutip 16:37 dan 12:103; (3) selalu belas kasihan dan amat penyayang kepada kaum Muslimin — tujuan risalahnya agar manusia hidup bahagia di dunia dan akhirat. Allah memberikan kepada Nabi dua sifat yang juga sifat Allah sendiri di antara asmāʾul ḥusnā — “raʾūf” (amat belas kasihan) dan “raḥīm” (penyayang) — dikutip 2:143; pemberian kedua sifat itu menunjukkan Allah menjadikan Muhammad Rasul yang dimuliakan-Nya.
- **9:129 (905 kar; Arab 0):** Ayat ini memerintahkan kepada Nabi dan umatnya: jika kafir dan munafik itu tidak juga mau beriman sesudah didatangkan petunjuk, katakanlah, “Cukuplah Allah bagiku, dan Dia akan menolongku; tidak ada Tuhan lain yang disembah selain Dia, hanya kepada-Nyalah aku bertawakal dan menyerahkan diri, dan hanya Dialah yang mengatur dan mengurus alam semesta, Dia memiliki ʿArsy yang Agung.” Diriwayatkan dari Zaid bin Ṡabit — yang ditugaskan ʿUmar untuk mengumpulkan Al-Qur'an yang masih belum terkumpul di masa Abu Bakar — bahwa Zaid berkata, “…Hingga aku memperoleh dua ayat terakhir dari Surah at-Taubah pada catatan Khuzaimah bin Ṡabit al-Anṣari, aku tidak memperolehnya sebelumnya dari seorang pun, sedang kedua ayat itu dihafal dan dikenal oleh orang banyak.” (al-Bukhārī, at-Tirmiżī, an-Nasāʾī, dan perawi-perawi lain).

**Rujukan Tahlili BENAR (D-15156):** 9:128 (dalam Tahlili 9:128, “rasūlun min anfusikum”) — cocok sesudah strip tashkeel/tatweel (pemeriksaan kerangka). Rujukan silang lain (16:37, 12:103, 2:143 di Tahlili 9:128) dicatat sebagai rujukan, bukan verifikasi.

**Pemeriksaan geser blok Tahlili (D-15158): TIDAK ADA geser terdeteksi di rentang ini** — kelima blok Tahlili sesuai dengan ayatnya masing-masing menurut isi (diperiksa head/tail semua ayat).

### §5.4 Tafsir Kemenag — Wajiz

Total **2322 kar / 320 kata** (372 / 733 / 806 / 411 kar; 53 / 99 / 110 / 58 kata).

- **9:126 (372 kar):** Tidakkah mereka — orang-orang munafik dan kafir — memperhatikan dengan saksama bahwa mereka diuji berupa penyakit, paceklik, dan bencana alam yang terjadi sekali atau dua kali setiap tahun, namun mereka tidak juga bertobat dari kemunafikan dan kekafiran, dan tidak pula mengambil pelajaran dari berbagai ujian yang sudah mereka rasakan? Mereka tidak pernah introspeksi.
- **9:127 (733 kar):** Cemoohan orang munafik dan orang kafir tidak hanya dengan lisan tetapi juga perbuatan: apabila diturunkan suatu surah dari Al-Qur'an yang menggambarkan isi hati mereka dan membeberkan rahasia mereka, maka satu sama lain di antara mereka saling berpandangan dengan lirikan mata tanda mengejek sambil berkata, “Adakah seseorang dari kaum Muslim yang melihat kamu ketika melakukan hal-hal yang kita rahasiakan, sehingga Muhammad mengetahui semuanya?” Setelah itu mereka pun pergi meninggalkan majelis Nabi secara sembunyi-sembunyi. Mereka selalu ingin berpaling dari kebenaran, sehingga Allah memalingkan hati mereka dari mendengar dan mengikuti tuntunan Allah disebabkan mereka adalah kaum yang tidak memahami tuntunan tersebut.
- **9:128 (806 kar):** Ayat yang lalu diakhiri dengan penegasan bahwa hati orang munafik dipalingkan dari kebenaran karena sesungguhnya mereka tidak mau memahami kebenaran, walaupun yang membawa kebenaran tersebut adalah Nabi Muhammad yang sangat penyantun dan penyayang sebagaimana disebutkan dalam ayat berikut ini: demi kebesaran dan keagungan Tuhan, sungguh, telah datang kepadamu seorang rasul yang mulia dari kaummu sendiri sehingga tidak asing bagi kamu — sangat berat terasa olehnya penderitaan yang kamu alami, baik derita lahir maupun batin; dia sangat menginginkan kebaikan, kebahagiaan, dan keselamatan bagimu — yakni bagi kamu semua, baik yang muslim maupun yang kafir; dia sangat penyantun dan penyayang — yakni memberi kebaikan secara melimpah melebihi kebutuhan maupun sesuai kebutuhan — terhadap orang-orang yang beriman.
- **9:129 (411 kar):** Maka jika mereka berpaling dari keimanan dan menolak mengikuti ajaranmu wahai Nabi Muhammad, maka katakanlah kepada mereka: “Cukuplah Allah bagiku, Dia yang akan membela dan melindungiku; tidak ada tuhan yang berhak disembah selain Dia. Hanya kepada-Nya aku bertawakal — yakni berserah diri setelah berusaha sekuat tenagaku — dan Dia adalah Tuhan yang memiliki, mencipta, dan mengatur ʿArsy, singgasana yang agung.”

**Rujukan Wajiz:** tidak ada rujukan bernomor di rentang ini.

### §5.5 Tafsir Jalalayn

Total **2474 kar / 381 kata** (395 / 862 / 498 / 719 kar; 61 / 131 / 78 / 111 kata).

- **9:126 (395 kar):** Dan tidakkah mereka memperhatikan — bila dibaca *yarauna*, faʿilnya adalah orang-orang munafik, dan bila dibaca *tarauna*, faʿilnya adalah orang-orang mukmin — bahwa mereka diuji — dicoba — sekali atau dua kali setiap tahun dengan musim paceklik dan wabah penyakit, kemudian mereka tidak juga bertobat dari kemunafikannya, dan tidak pula mengambil pelajaran — artinya pelajaran buat dirinya.
- **9:127 (862 kar):** Dan apabila diturunkan satu surah yang di dalamnya menyebutkan tentang perihal mereka, kemudian surah tersebut dibacakan oleh Nabi, sebagian mereka memandang kepada sebagian yang lain dengan maksud untuk lari dari tempat itu seraya berkata, “Adakah seorang dari orang-orang Muslimin yang melihat kalian?” bilamana kalian pergi dari tempat ini; jika ternyata tidak ada seorang pun dari kalangan kaum Muslimin yang melihat mereka, maka mereka segera beranjak pergi dari tempat itu; apabila ternyata ada seseorang dari kalangan kaum Muslimin yang melihat mereka, maka mereka tetap di tempatnya. Sesudah itu mereka pun pergi dengan membawa kekafirannya. Allah telah memalingkan hati mereka dari hidayah disebabkan mereka adalah kaum yang tidak mengerti akan kebenaran, lantaran mereka tidak mau menggunakan pikirannya guna merenungkan kebenaran itu.
- **9:128 (498 kar):** Sesungguhnya telah datang kepada kalian seorang rasul dari kaum kalian sendiri — dari kalangan kalian sendiri, yaitu Nabi Muhammad. Berat terasa olehnya apa yang kalian derita — yaitu penderitaan kalian, yang dimaksud ialah penderitaan dan musibah yang menimpa diri kalian — sangat menginginkan bagi kalian hidayah dan keselamatan, lagi terhadap orang-orang mukmin amat belas kasihan — sangat belas kasihan — lagi penyayang — ia selalu mengharapkan kebaikan bagi mereka.
- **9:129 (719 kar):** Jika mereka berpaling dari iman kepadamu, maka katakanlah, “Cukuplah bagiku — maksudnya cukup untukku — Allah; tidak ada Tuhan selain Dia. Hanya kepada-Nya aku bertawakal — percaya dan bukan kepada selain-Nya — dan Dia adalah Rabb yang memiliki Arasy — yakni al-Kursiy — yang agung.” Arasy disebutkan secara khusus karena ia makhluk yang paling besar. Imam Hakim di dalam kitab Al-Mustadrak meriwayatkan sebuah atsar yang bersumber dari Ubay bin Kaab, bahwasanya Ubay bin Kaab telah mengatakan, “Ayat yang diturunkan paling akhir ialah firman-Nya, ‘Sesungguhnya telah datang kepada kalian seorang rasul’” (Q.S. At-Taubah 128–129). Kedua ayat akhir surah At-Taubah itulah ayat yang paling terakhir diturunkan.

**Rujukan Jalalayn:** qiraat (lihat §5.9); tidak ada rujukan ayat bernomor di rentang ini.

### §5.6 Tafsir Mokhtasar

Total **1659 kar / 244 kata** (519 / 499 / 362 / 279 kar; 76 / 71 / 54 / 43 kata).

- **9:126 (519 kar):** Tidakkah orang-orang munafik itu mau mengambil pelajaran dari cobaan yang Allah berikan kepada mereka dengan membuka kedok mereka dan mengungkap kemunafikan mereka setiap tahun satu atau dua kali? Kemudian meskipun mereka tahu bahwa hanya Allah — Taʿālā — yang melakukan hal itu kepada mereka, tetapi mereka tidak mau bertobat dari kekafiran mereka dan menanggalkan kemunafikan mereka, dan mereka pun enggan mengambil pelajaran dari apa yang sedang menimpa mereka dan tidak mau mengakui bahwa itu semua berasal dari Allah.
- **9:127 (499 kar):** Apabila Allah menurunkan kepada rasul-Nya — ṣallallāhu ʿalaihi wa sallam — suatu surah yang menceritakan hal ihwal orang-orang munafik, maka sebagian dari mereka memandang sebagian yang lain seraya berkata, “Apakah ada orang yang melihat kalian?” Jika tidak ada orang yang melihat mereka, maka mereka langsung pergi meninggalkan tempat itu. Ketahuilah bahwa Allah telah memalingkan hati mereka dari jalan kebenaran dan kebaikan, dan menghinakan mereka, karena mereka adalah kaum yang tidak mengerti.
- **9:128 (362 kar):** Sungguh telah datang kepada kalian — wahai bangsa Arab — seorang rasul yang berasal dari bangsa kalian sendiri, ia orang Arab seperti kalian; ia merasa berat dengan sesuatu yang terasa berat bagi kalian pula, ia sangat peduli agar kalian mendapat hidayah serta ia sangat memperhatikan kalian, dan ia sangat penyantun lagi penyayang kepada orang-orang yang beriman.
- **9:129 (279 kar):** Jika mereka berpaling darimu dan tidak mau beriman kepada ajaran yang kamu bawa, maka katakanlah — wahai Rasul — kepada mereka, “Cukuplah bagiku Allah yang tiada tuhan yang berhak disembah selain Dia. Hanya kepada-Nya aku bersandar, dan Dia — Subḥānahu — Penguasa ʿArsy yang agung.”

### §5.7 Tafsir Kemenag — Shihab dan Muntakhab (D-1472) (D-15151)

Shihab total **1530 kar / 209 kata** (448 / 474 / 278 / 330 kar; 59 / 66 / 39 / 45 kata); Muntakhab total **1535 kar / 209 kata** (449 / 475 / 279 / 332 kar; 59 / 66 / 39 / 45 kata). Muntakhab +1 kar/ayat (titik penutup; Shihab tidak menutup kalimatnya sendiri). "( 1)" 0× di rentang ini. Rasio Shihab/R33 (bersih): 2.4615 / 1.7236 / 1.183 / 1.4798 — bagian Shihab/Muntakhab QS 9 bernada tafsir/parafrasa, bukan terjemahan kata-per-kata — lihat P1154 (lanjutan P834/P506/P498/P474/P428).

- **9:126 Shihab (448 kar):** Apakah orang-orang munafik itu tidak mengambil pelajaran dengan berbagai ujian yang ditimpakan oleh Allah kepada mereka sekali atau berkali-kali dalam setahun — yaitu berupa terbongkarnya kedok dan tersingkapnya keburukan mereka, dan juga dengan pertolongan terhadap orang-orang Mukmin dan terbongkarnya kebatilan orang-orang munafik itu. Kemudian mereka juga tidak bertobat dari keadaan mereka dan tidak mengingat apa yang telah terjadi atas mereka.
- **9:127 Shihab (474 kar):** Dan juga apabila suatu surat diturunkan, dan mereka sedang berada di majelis Rasulullah, mereka saling mengedipkan mata dan saling berkata, “Apakah ada orang yang melihat kalian saat kalian mengedipkan mata?” Kemudian hati mereka menolak untuk taat dan beriman kepada Rasulullah. Allah menambah kesesatan mereka karena mereka terus-menerus berada dalam kebatilan dan berpaling dari kebenaran. Keadaan mereka ini adalah disebabkan karena mereka adalah kaum yang tidak mengerti.
- **9:128 Shihab (278 kar):** Wahai manusia, telah datang kepada kalian seorang rasul dari jenis manusia yang bentuknya sama seperti kalian. Ia merasa sedih melihat penderitaan yang kalian rasakan. Ia berusaha keras untuk memberi petunjuk kepada kalian, dan sangat mengasihi dan menyayangi orang-orang Mukmin.
- **9:129 Shihab (330 kar):** Apabila mereka menolak untuk beriman kepadamu, Muhammad, maka janganlah kamu bersedih dengan keadaan mereka itu. Berbanggalah dengan Tuhanmu dan katakan, “Cukuplah Allah bagiku, yang tidak ada Tuhan melainkan Dia. Kepada-Nyalah aku bertawakkal. Dan Dialah Pemilik kerajaan dan Tuhan alam semesta serta Pemilik kekuasaan yang agung.”

**D-1472 rentang-lokal = 4/4 strong** (baru dan D-7237; terjemahan-saja; teks utuh 4/4 — mentah 4/4). Kumulatif D-1472 = REKONSILIASI KOORDINATOR.

**Pemeriksaan bleed kolom Shihab/Muntakhab (D-15159): TIDAK ADA bleed terdeteksi di rentang ini** — semua kolom sesuai dengan ayatnya masing-masing menurut isi (rasio difflib antar-ayat berdekatan ≤ 0,3).

### §5.8 Asbab nuzul: 1 kandidat TAHAN DRAF (D-15152)

**Kandidat asbab — TAHAN DRAF** (ILL ditunda atas keputusan pengguna 2026-12-08; belum terverifikasi dari sumber primer):
- **9:129:** Ubay bin Kaab — 9:128–129 ayat terakhir yang diturunkan (Jalalayn; riwayat al-Ḥākim, al-Mustadrak).

### §5.9 Qiraat dan E8 (D-15153–D-15154)

**Qiraat: 1 lokus DRAF** (D-15153).
- **9:126:** yarauna vs tarauna (lokus 126:2 yarawna).
Lokus saja, TANPA tabel varian.
'qiraat' 0×, 'kiraah' 0×, 'dibaca' 3×, 'bacaan' 0×, 'membaca' 0×, 'nasakh' 0×, 'menasakh' 0× di seluruh surahquran rentang ini.

**E8 tetap TERBUKA** (D-15154): 'malaikat' 0× dan 'Jibril' 0× di seluruh surahquran rentang ini.

## §6 Temuan (T1–T6)

- **T1 — Penutup Surah At-Taubah: 9:128–129 ayat terakhir yang diturunkan (riwayat Ubay bin Kaab, al-Ḥākim).** (D-15152)
- **T2 — ʿāmin (126:7, N-temporal ʿ-w-m) KANDIDAT saksi 511 — TIDAK dinomori (Q418). DIPUTUSKAN pengguna 2026-12-08 (R-QS9-02(3)): TOLAK penomoran; 511 tetap tak dipakai.** (D-15143)
- **T3 — ilāha (129:7) lema ilāh N DRAF — latar: item terbuka QS 5 “cakupan A1 lema ilāh”.** (D-15142)
- **T4 — Tidak ada akar baru di rentang ini; tidak ada tanda sajdah di seluruh QS 9 (U+06E9 0×).** (D-15141)
- **T5 — Penutup mushaf QS 9: halaman 207, ruku 171, hizb 21, rubʿ 83, Juz 11 (QC + AQC sepakat).** (D-15138)
- **T6 — Qiraat 1 lokus DRAF: yarauna/tarauna (126:2). Bimas gagal ke-214; Bayna 404.** (D-15153)

## §7 Qurano (D-15150)

Qurano (slug QS 9 `9-at-taubah`, terverifikasi dari isi halaman — memuat `at-taubah/ayat-{v}/`) **TERUKUR** — 200 untuk semua ayat. Ringkas Kemenag = Wajiz, hanya selisih tanda baca/spasi dan apostrof/kutip. Rasio difflib kata: **1.0 / 0.9548 / 0.973 / 0.8739**; qurano 372 / 734 / 808 / 413 kar vs Wajiz 372 / 733 / 806 / 411 kar. Selisih:
- 9:126 (1.0): identik sesudah normalisasi spasi/tanda baca.
- 9:127 (0.9548): spasi sebelum koma/titik + apostrof lurus vs kurva.
- 9:128 (0.973): spasi sebelum koma/titik + apostrof lurus vs kurva.
- 9:129 (0.8739): spasi sebelum koma/titik + apostrof lurus vs kurva.

## §8 Paralelisme (D-1503) (D-15155)

D-1503 **tidak berubah**: strip-rub 98 grup / 773 pasangan; keep-rub 97 / 772. Semua ayat ukuran grup 1.
Frasa unik: 2-kata 11+10+7+2 = **30**; 3-kata 14+14+12+6 = **46**; total **76**. Frasa unik maksimal 4+ kata = masing-masing ayat itu sendiri. **Paralel ayat-utuh baru: TIDAK ADA di rentang ini.**

**Paralel bermakna:**
- **9:126 ↔ 9:101** — *marratayni thumma* (2 ayat).
- **9:127 ↔ 9:86 / 9:124 / 47:20** — *unzilat sūratun* (4 ayat).
- **9:127 ↔ 9:124 / 42:37** — *wa-idhā mā* (3 ayat).
- **9:127 ↔ 9:124** — *mā unzilat* (2 ayat).
- **9:128 ↔ 9:117 / 24:20 / 59:10** — *raūfun raḥīmun* (4 ayat).
- **9:128 ↔ 2:87 / 3:81** — *jāakum rasūlun* (3 ayat).
- **9:129 ↔ 23:86 / 27:26** — *l-ʿarshi l-ʿaẓīmi* (3 ayat).

Detail lengkap di `paralel-9-126-129.out`.

## §9 Penutup

### §9.1 Rekap verifikasi (D-15122–D-15160)

| D | Butir | Hasil |
|---|---|---|
| D-15122 | Teks Arab (SHA per ayat; berkas COCOK) | ✓ |
| D-15123 | NTOK | 16 / 21 / 14 / 15 = 66 |
| D-15124 | Transliterasi (bentuk QAC dipakai) | ✓ (bentuk QAC dipakai) |
| D-15125 | Waqf | 3 |
| D-15126 | Codepoint (U+06E0 ×0, R-06) | U+06E0 ×0, R-06; Tanzil tatweel ×0 |
| D-15127 | Bimas (gagal) | gagal ke-214 |
| D-15128 | Bayna (404) | 404 |
| D-15129 | Saheeh | 680 kar |
| D-15130 | R33 | 915 kar |
| D-15131 | Pra-2019 | 868 kar |
| D-15132 | Rasio difflib (kata) | ✓ (kata) |
| D-15133 | Tanda akhir ayat | ✓ |
| D-15134 | §3.5 DRAF | DRAF |
| D-15135 | QC v4 | kata 4/4; strict 3/4; strip-tatweel 4/4 |
| D-15136 | AQC | strip-06ED 2/4; strip-06ED+06E2 4/4; residu TIDAK ADA |
| D-15137 | D-5839/D-6039 | 2 lokus |
| D-15138 | Batas mushaf | halaman 207, rukuk 171 |
| D-15139 | Morfologi | 66/66 |
| D-15140 | Akar/lema/berlema ganda | 33 akar; 36 lema |
| D-15141 | Akar baru | 0 |
| D-15142 | Lokus DRAF | 3 |
| D-15143 | Saksi ẓarf | 0 |
| D-15144 | Lema tanpa preseden QS 3–4 | 12 (QS 3–4); baru vs QS 3–8: 6 |
| D-15145 | Keputusan kelas | ✓ |
| D-15146 | Hitungan kelas | ✓ |
| D-15147 | Hamka TIDAK ADA | TIDAK ADA |
| D-15148 | Mishbah TIDAK ADA + F-334 | TIDAK ADA + F-334 95 |
| D-15149 | Panjang tafsir | Tahlili 6299 kar |
| D-15150 | Qurano | TERUKUR |
| D-15151 | D-1472 | 4/4 strong |
| D-15152 | Asbab (kandidat DRAF) | 1 kandidat DRAF |
| D-15153 | Qiraat (lokus DRAF) | 1 lokus DRAF |
| D-15154 | E8 tetap TERBUKA | tetap TERBUKA |
| D-15155 | D-1503 | tidak berubah |
| D-15156 | Rujukan BENAR | ✓ |
| D-15157 | Jebakan adaptasi skrip | ✓ |
| D-15158 | Geser blok Tahlili | TIDAK ADA |
| D-15159 | Bleed Shihab/Muntakhab | TIDAK ADA |
| D-15160 | Rekap serah terima | ✓ |

**Nomor D terakhir terpakai: D-15160; D-15161–D-15181 tidak terpakai (21 nomor).**

### §9.2 Pertanyaan terbuka

- **P1151 — §3.5 DRAF (Bimas): Kemenag 2019 tetap tidak dapat dibaca dari sumber primer (Bimas gagal ke-214); §3.5 memakai R33 (DRAF). Apakah status DRAF ini sudah cukup, atau ada sumber primer lain yang perlu dicoba?**
- **P1152 — Hamka QS 9 TIDAK ADA: hamka02.txt berakhir di penutup QS 4. Apakah ada sumber Hamka lain untuk QS 9, atau §5.1 tetap KOSONG?**
- **P1153 — Mishbah QS 9 TIDAK ADA: mishbah2.txt berakhir di tengah AYAT 153 QS 4. Apakah ada sumber Mishbah lain untuk QS 9, atau §5.2 tetap KOSONG?**
- **P1154 — Shihab/Muntakhab QS 9 bernada tafsir: rasio Shihab/R33-bersih rentang ini (lihat §5.7) — parafrasa/tafsir, bukan terjemahan kata-per-kata. Dicatat saja, atau D-1472 perlu ditandai berbeda untuk QS 9?**
- **P1155 — Qurano 9:126–129 selisih kecil vs Wajiz: rasio 1,0000 / 0,9548 / 0,9730 / 0,8739 — seluruh selisih hanya spasi/tanda baca. Dicatat saja?**
- **P1156 — Qiraat 9:126 (yarauna/tarauna): dicatat DRAF saja, atau dilacak ke sumber qiraat primer?**
- **P1157 — 9:128–129 sebagai ayat terakhir yang diturunkan (riwayat Ubay bin Kaab, al-Ḥākim, al-Mustadrak): TAHAN DRAF — perlu sumber primer?**
- **P1158 — (tidak terpakai di rentang ini).**
- **Q418 — ʿāmin 126:7 (N-temporal, ʿ-w-m, TERVALIDASI — “kulli ʿāmin”): dinomori sebagai saksi 511? DIPUTUSKAN pengguna 2026-12-08 (R-QS9-02(3)): TIDAK — 511 tetap tak dipakai.**
- **Q419 — ilāha 129:7 lema ilāh N DRAF — setuju? (Latar: item terbuka QS 5 “cakupan A1 lema ilāh”.)**
- **Q420 — 9:128–129 sebagai ayat terakhir yang diturunkan (riwayat Ubay bin Kaab, al-Ḥākim): TAHAN DRAF — perlu sumber primer?**

### §9.3 Serah terima — QS 9 rentang 126–129 selesai

**QS 9 SELESAI** — rentang 26/26 (penutup surah) lengkap: token 66 (16/21/14/15); akar baru 0; lokus DRAF 3; saksi baru 0; waqf 3; D-1472 4/4 (terjemahan-saja) dan 4/4 (teks-utuh); batas mushaf penutup surah halaman 207, ruku 171, hizb 21, rubʿ 83, Juz 11; Bimas gagal ke-214; Qurano TERUKUR; Hamka/Mishbah TIDAK ADA; F-334 tetap 95 tidak terukur; E8 tetap TERBUKA; D-48 tetap KONFLIK. **Total token QS 9 (Tanzil, dihitung programatis dari 129 ayat): 2498 token; tanda sajdah U+06E9: 0× di seluruh QS 9.**
**Nomor berikutnya untuk koordinator:** D-15182 (D-15122–D-15181 terpakai di dossier ini; D-15182 adalah nomor D pertama sesudah QS 9); saksi 514; P1159; Q421.

### §9.4 Koreksi atas dossier lalu

Tidak ada koreksi atas dossier QS 8 maupun dossier QS 7. Catatan: tidak ada catatan tambahan.

Nilai awal yang dipakai (dari tugas): total lab 23.780 token (23.751 + 29 Fatihah); akar lab 855 (845 TERVALIDASI, 10 DRAF); D-1472 kumulatif terjemahan-saja 975/976, teks-utuh 278/279 (mentah 278/280); waqf total 1.717; Juz 10 s.d. 8:75 = 644; Bimas gagal kumulatif 188, lubang 926 ayat; F-334 = 95; E8 TERBUKA; D-48 KONFLIK. Semua angka kumulatif ditulis REKONSILIASI KOORDINATOR.

## Berkas kerja

- `fetch-9-126-129-web.py` / `fetch-9-126-129-web.out` — fetch QC/AQC/surahquran/qurano/Bimas/Bayna
- `fetch-9-126-129-qac.py` / `fetch-9-126-129-qac.log` — fetch QAC 66/66
- `parse-qac-9-126-129.py` / `parse-qac-9-126-129.out` — parse QAC → `morph-rows-9-126-129.json`
- `analisis-9-126-129.py` / `analisis-9-126-129.out` — analisis teks/waqf/codepoint → `morph-table-9-126-129.json`
- `analisis-tafsir-9-126-129.py` / `analisis-tafsir-9-126-129.out` — parse tafsir → `surahquran-9-126-129-parsed.json`
- `paralel-9-126-129.py` / `paralel-9-126-129.out` — paralelisme D-1503
- `d1472-ulang-9-126-129.py` / `d1472-ulang-9-126-129.out` / `d1472-ulang-9-126-129.json` — D-1472
- `qc-9-126-129/` — QC v4 (4 ayat)
- `qac-9-126-129/` — QAC mentah (66 lokus)
- `aqc-9-126.json`–`aqc-9-129.json`, `aqc-id-9-126.json`–`aqc-id-9-129.json` — AQC + pra-2019
- `surahquran-9-126.html`–`surahquran-9-129.html` — surahquran mentah
- `qurano-9-126.html`–`qurano-9-129.html` — Qurano mentah
- `bayna-9-126-129.html`, `bimas-9-126-129-webapi-verses.json`, `bimas-9-126-129-webapi-quran.json`, `bimas-9-126-129-attempt.json`, `bimas-site-9-126-129.html` — bukti Bimas/Bayna
- `morph-rows-9-126-129.json` (tanpa tambalan), `morph-table-9-126-129.json`, `surahquran-9-126-129-parsed.json`
- `prompt-crosscheck-gemini-9-126-129.md`, `prompt-crosscheck-openclaw-9-126-129.md` — prompt crosscheck (DITULIS saja, BELUM DIKIRIM)
