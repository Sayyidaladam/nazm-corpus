# Dossier QS 9 At-Tawbah 9:121–125

**Rentang:** 9:121–125 (5 ayat, Juz 11) · **Juz:** 11 · **Surah:** At-Tawbah (9)
**Tanggal kerja:** 8–9 Desember 2026 · **Status:** SELESAI (dossier) — crosscheck BELUM DIKIRIM

## §1 Pendahuluan

Rentang ini berisi pahala jihad dan pembagian tugas ilmu: ayat 121 (tidak ada nafkah kecil maupun besar dan tidak ada lembah yang dilintasi melainkan ditulis bagi mereka, untuk dibalas yang lebih baik), 122 (tidak sepatutnya semua mukmin pergi berperang; hendaknya ada segolongan yang memperdalam agama lalu memberi peringatan kepada kaumnya ketika kembali), 123 (perangilah kafir yang di sekitar kalian; hendaklah mereka menemui kekerasan darimu; Allah beserta orang-orang yang bertakwa), 124 (apabila diturunkan suatu surah, munafik mengejek “siapakah yang bertambah imannya dengan surah ini?” — adapun mukmin, surah itu menambah iman mereka dan mereka bergembira), 125 (adapun yang di hatinya ada penyakit, surah itu menambah kekafiran mereka di samping kekafirannya, dan mereka mati dalam keadaan kafir).

**Ringkasan angka rentang ini:**

| Ukuran | Nilai |
|---|---|
| Token (NTOK) | 18 / 22 / 16 / 18 / 12 = **86** |
| Karakter Arab (Tanzil) | 139 / 196 / 147 / 154 / 99 = **735** |
| Akar berbeda | 39 (42 lema; 2 akar berlema ganda: n-f-q, ʾ-m-n) |
| Akar BARU | **0 — tidak ada** |
| Total akar lab | **REKONSILIASI KOORDINATOR** |
| Lokus DRAF | **2** (ʾ-l-h 2×) |
| Saksi ẓarf BARU | **0 — tidak ada**; 508–510 dialokasikan, 3 tidak terpakai |
| Waqf | 4 (ۚ ×3, ۞ ×1); tanpa ۞ = 3, dengan ۞ = 4 (۞ 1); kumulatif total **REKONSILIASI KOORDINATOR** |
| Mushaf | halaman **[206, 207]**; rukuk **[170, 171]**; hizb **21**, rubʿ **[82, 83]**, juz **11** |
| F-334 | **95** (tetap; TIDAK TERUKUR untuk rentang ini — bukan +0) |
| D-1472 | rentang-lokal **5/5 strong** (terjemahan-saja) dan teks utuh **5/5**; kumulatif **REKONSILIASI KOORDINATOR** |
| D-1503 | **tidak berubah** (98/773, 97/772); paralel ayat-utuh baru: **TIDAK ADA** di rentang ini |
| Bimas | **gagal ke-213**; lubang **1051 ayat** (REKONSILIASI KOORDINATOR) |
| Bayna.co | MATI (404; md5 `1fced7ea1fbb97d1dfcd9526421ed3a0`) |
| Nomor D | **D-15062–D-15100** (39 butir); D-15101–D-15121 tidak terpakai (21 nomor) |

## §2 Metode

Sama seperti rentang lalu (dossier 8:1–5), dengan penekanan:

- **Teks Arab HANYA dari** `hidden_files/tanzil/quran-uthmani-txt2.txt`, diverifikasi SHA-256 byte-per-byte per ayat; salinan warisan tidak dipercaya, tidak ada transkripsi tangan. Berkas Tanzil SHA-256: `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (COCOK). **§3.1 disalin programatis dari Tanzil** (digest dibangkitkan skrip, lalu diverifikasi byte-per-byte — pelajaran QS 7: 34 sel Arab ketikan tangan harus diperbaiki koordinator).
- **NTOK dihitung sendiri dari Tanzil dan disilang QC v4 SEBELUM fetch QAC; token waqf BUKAN kata; QS 9 TIDAK ADA basmalah** (baris Tanzil 9:1 dimulai *barāʾah*) — tidak ada pengurang basmalah; NTOK 18/22/16/18/12 = 86. QAC Leeds `wordmorphology.jsp` per lokus (86/86, bad = []), mentah disimpan di `qac-9-121-125/`, diparse ke `morph-rows-9-121-125.json`. Parser QAC menangani akar kuadriliteral — di rentang ini 0 lokus kuadriliteral, tetapi cabang parser tetap ada.
- **Terjemahan:** Kemenag 2019 + Saheeh International. Bimas dibaca langsung dan bukti gagalnya disimpan (403 terus). Quran.com resource 33 (R33) adalah redaksi ketiga, bukan Bimas 2019 — §3.5 diberi label DRAF. Transliterasi SKB 1987 (gabungan kata QAC, D-12925; tidak ada selisih skrip-vs-QAC yang dihitung terpisah untuk QS 9 — transliterasi ADALAH bentuk QAC).
- **Tafsir** Hamka/Quraish Shihab/Kemenag diringkas dengan kata sendiri; uraian tafsir kosong TIDAK diisi dari tafsir lain. Status TERVALIDASI/DRAF per akar. Saksi ẓarf per-lokus (kriteria R-QS8-06, diputuskan pengguna: lokus ẓarf berakar TERVALIDASI kelas LOC/T + N-temporal → saksi; T murni fungsi tanpa akar → BUKAN saksi; DRAF-bentuk → bukan; N-kelas ẓarf-makan yang berfungsi genitif → BUKAN saksi). Asbab TAHAN DRAF bila belum terverifikasi dari sumber primer (ILL ditunda atas keputusan pengguna 2026-12-08). Qiraat selain Hafs DRAF tanpa tabel varian (pola grep mencakup “membaca” selain “dibaca”). Akar baru diverifikasi 0-hit pola eksak `| akar |` (string count, BUKAN regex — jebakan ṣ/ṭ QS 7) atas seluruh berkas .md di hidden_files (KECUALI `dossier-al-taubah-9-*.md` yang ditulis paralel oleh pekerja lain) DAN dicek vs `morph-table-*.json` rentang lain (kunci `akar`) DAN `morph-rows-3-*.json` (kunci `root` — perbaikan bug warisan `roots_in_jsons`).
- **F-334** metode TERKUNCI (sensitif-tanda-baca, atas blok Mishbah UTUH termasuk terjemahan dan komentar — jangan hitung ulang rentang lalu). Tidak ada blok Mishbah untuk rentang ini, sehingga F-334 tidak dapat diukur; dicatat “tidak terukur”, BUKAN +0. **Normalisasi AQC** U+0621→U+0654 hanya per-lokus, tidak pernah global (D-5839/D-6039). Prosedur strip AQC: strip U+06ED + U+06E2; difflib autojunk=False.
- **D-1472 normalizer DIPERLUAS (putusan koordinator D-7482, 2026-12-02):** kupas apostrof/tanda kutip AWAL (`'`, `‘`, `"`, `“`) di samping koma penutup (D-7237) — berlaku ke depan; normalizer juga menyatukan `'` lurus → `’` kurva dan mengupas `“”"` di mana saja. D-1472 diukur atas teks Shihab/Muntakhab surahquran APA ADANYA dan atas bagian terjemahan saja (putusan D-7540) — di rentang ini "( 1)" 4× (9:122: sh=2, mu=2); teks utuh dipotong sebelum "( 1)" pertama (R-QS7-04); lihat `d1472-ulang-9-121-125.py`.
- **Jebakan adaptasi skrip (T5/D-8663, rentang 6:26–30; T13/D-8727, rentang 6:31–35; T11, rentang 6:161–165; T11, rentang 7:1–5; T11, rentang 8:1–5):** (a) skrip QS 8 yang diadaptasi semula masih membaca `surahquran-8-{a}.html` / `qurano-8-{a}.html` — pola nama itu TIDAK tercakup penggantian string; (b) dict NTOK hardcoded — pola dengan spasi itu TIDAK tercakup penggantian string, sehingga run mati KeyError; (c) tuple tag Mishbah / daftar uji ukuran grup D-1503 / nilai dict NTOK di badan skrip — ketiganya tidak tercakup penggantian string bila hanya kunci yang diganti. **Diperiksa di rentang ini:** adaptasi dilakukan dengan transformasi Python eksplisit (bukan sed buta) + grep verifikasi `surahquran-8|qurano-8|aqc-8|qac-8|qc-8|QS 8|Surah 8` = 0 sisa di skrip baru; NTOK ditulis baru (bukan hasil sed). Dua bug generator tertangkap di rentang ini: (i) `.format()` atas templat berisi `{http_code}` melempar KeyError sesudah `open('w')` memotong berkas (berkas 0-byte) — diperbaiki dengan `.replace()` placeholder; (ii) `{{v}}`/`{{i}}` ganda lolos ke skrip hasil (nama berkas literal `{v}`) — diperbaiki dan skrip dibangkitkan ulang. QC-words sempat salah hitung (memakai `text_uthmani` yang None pada objek kata + menyertakan penanda `end`) — diperbaiki ke `char_type_name=='word'`. Lihat T-jebakan di §6.
- **Angka kumulatif:** rentang QS 9 lain berjalan paralel, sehingga total lab, total akar lab, D-1472 kumulatif, waqf kumulatif, dan Juz 11 TIDAK dapat diketahui dari rentang ini saja — semuanya ditulis **REKONSILIASI KOORDINATOR** dan hanya angka rentang-lokal yang dilaporkan. Keadaan berjalan sebelum QS 9 (untuk referensi, dari tugas): total lab 23.780 token (23.751 + 29 Fatihah); akar lab 855 (845 TERVALIDASI, 10 DRAF); D-1472 kumulatif terjemahan-saja 975/976, teks-utuh 278/279 (mentah 278/280); waqf total 1.717; Juz 10 s.d. 8:75 = 644; Bimas gagal kumulatif 188, lubang 926 ayat; F-334 = 95; E8 TERBUKA; D-48 KONFLIK. **Turunan rentang-lokal untuk koordinator (bukan klaim kumulatif):** +86 token; +0 akar baru; D-1472 lokal 5/5 (→ 980/981 terjemahan-saja bila diterima); waqf +4 (→ 1721 bila diterima).
- Perintah verifikasi exit-code-safe (`grep -c ... || true`, `diff ... || true` bila perbedaan diharapkan); nilai dari hitungan/output, bukan exit code.

## §3 Teks dan terjemahan

### §3.1 Teks Arab (Tanzil) dan transliterasi (D-15062–D-15064)

| Ayat | Arab (Tanzil, UTF-8) |
|---|---|
| 9:121 | وَلَا يُنفِقُونَ نَفَقَةً صَغِيرَةً وَلَا كَبِيرَةً وَلَا يَقْطَعُونَ وَادِيًا إِلَّا كُتِبَ لَهُمْ لِيَجْزِيَهُمُ ٱللَّهُ أَحْسَنَ مَا كَانُوا۟ يَعْمَلُونَ |
| 9:122 | ۞ وَمَا كَانَ ٱلْمُؤْمِنُونَ لِيَنفِرُوا۟ كَآفَّةً ۚ فَلَوْلَا نَفَرَ مِن كُلِّ فِرْقَةٍ مِّنْهُمْ طَآئِفَةٌ لِّيَتَفَقَّهُوا۟ فِى ٱلدِّينِ وَلِيُنذِرُوا۟ قَوْمَهُمْ إِذَا رَجَعُوٓا۟ إِلَيْهِمْ لَعَلَّهُمْ يَحْذَرُونَ |
| 9:123 | يَٰٓأَيُّهَا ٱلَّذِينَ ءَامَنُوا۟ قَٰتِلُوا۟ ٱلَّذِينَ يَلُونَكُم مِّنَ ٱلْكُفَّارِ وَلْيَجِدُوا۟ فِيكُمْ غِلْظَةً ۚ وَٱعْلَمُوٓا۟ أَنَّ ٱللَّهَ مَعَ ٱلْمُتَّقِينَ |
| 9:124 | وَإِذَا مَآ أُنزِلَتْ سُورَةٌ فَمِنْهُم مَّن يَقُولُ أَيُّكُمْ زَادَتْهُ هَٰذِهِۦٓ إِيمَٰنًا ۚ فَأَمَّا ٱلَّذِينَ ءَامَنُوا۟ فَزَادَتْهُمْ إِيمَٰنًا وَهُمْ يَسْتَبْشِرُونَ |
| 9:125 | وَأَمَّا ٱلَّذِينَ فِى قُلُوبِهِم مَّرَضٌ فَزَادَتْهُمْ رِجْسًا إِلَىٰ رِجْسِهِمْ وَمَاتُوا۟ وَهُمْ كَٰفِرُونَ |

SHA-256 per ayat (dari berkas Tanzil, hex penuh — D-15062):
- 9:121 `3a537b2872e55b21481e74efdf26aed26f2432b2e46b551b7a2fad8ade67282e`
- 9:122 `4a4403d4c63f04d4ea80e5c43b03708b4ea1b3dc95519fd2e8d0d96b01cd4f2e`
- 9:123 `6f7e0513423bb49b6b31cb9108053e6b10079f2b23ac4ce56886ecabd0bf3c21`
- 9:124 `f785ca089dbee1e2b3f3c320e3a02ac20fa4000f23bffe74e16e5707ed8d52d0`
- 9:125 `971226b564416293c776ec78252a7b11a1071fd61a51e363e57f0292f29eeff8`

NTOK: 9:121 = 18 / 9:122 = 22 / 9:123 = 16 / 9:124 = 18 / 9:125 = 12 — **total 86** (D-15063; QS 9 TIDAK ADA basmalah — tidak ada pengurang; token waqf bukan kata).
Karakter Arab (Tanzil): 9:121 = 139 / 9:122 = 196 / 9:123 = 147 / 9:124 = 154 / 9:125 = 99 — **total 735**.
Surah 9 s.d. 9:125, Juz 11 s.d. 9:125, dan total lab = **REKONSILIASI KOORDINATOR**.

**Transliterasi (SKB 1987; bentuk token QAC dipakai — D-15064):**
- 9:121: *walā yunfiqūna nafaqatan ṣaghīratan walā kabīratan walā yaqṭaʿūna wādiyan illā kutiba lahum liyajziyahumu l-lahu aḥsana mā kānū yaʿmalūna*
- 9:122: *wamā kāna l-mu'minūna liyanfirū kāffatan falawlā nafara min kulli fir'qatin min'hum ṭāifatun liyatafaqqahū fī l-dīni waliyundhirū qawmahum idhā rajaʿū ilayhim laʿallahum yaḥdharūna*
- 9:123: *yāayyuhā alladhīna āmanū qātilū alladhīna yalūnakum mina l-kufāri walyajidū fīkum ghil'ẓatan wa-iʿ'lamū anna l-laha maʿa l-mutaqīna*
- 9:124: *wa-idhā mā unzilat sūratun famin'hum man yaqūlu ayyukum zādathu hādhihi īmānan fa-ammā alladhīna āmanū fazādathum īmānan wahum yastabshirūna*
- 9:125: *wa-ammā alladhīna fī qulūbihim maraḍun fazādathum rij'san ilā rij'sihim wamātū wahum kāfirūna*

**Waqf (D-15065):** 4 — ۚ ×3, ۞ ×1.
- 9:121: tidak ada.
- 9:122: ۚ ×1, ۞ ×1.
- 9:123: ۚ ×1.
- 9:124: ۚ ×1.
- 9:125: tidak ada.
Total waqf kumulatif = REKONSILIASI KOORDINATOR. Tanpa ۞ = 3; dengan ۞ = 4 (۞ 1 di rentang ini: 9:122).

**Codepoint total rentang ini (D-15066):** syaddah 24, dagger-alif 7, waslah 11, maddah 7, sukun 38, U+06DF 11, fathatan 9, dammatan 3, kasratan 1, U+06E6 1, U+0621 2. **U+06E0 (dagger alif, R-06): 0** — tidak ada lokus U+06E0 di rentang ini (sudah masuk daftar CPS skrip analisis; hitungan 0 terverifikasi, bukan terlewat). U+06ED / U+06E2 / U+06E7 = 0 di Tanzil.
- 9:121: syaddah 2, waslah 1, sukun 5, U+06DF 1, fathatan 4.
- 9:122: syaddah 7, waslah 2, maddah 3, sukun 12, U+06DF 4, fathatan 1, dammatan 1, kasratan 1.
- 9:123: syaddah 8, dagger-alif 2, waslah 6, maddah 2, sukun 6, U+06DF 4, fathatan 1, U+0621 1.
- 9:124: syaddah 4, dagger-alif 3, waslah 1, maddah 2, sukun 9, U+06DF 1, fathatan 2, dammatan 1, U+06E6 1, U+0621 1.
- 9:125: syaddah 3, dagger-alif 2, waslah 1, sukun 6, U+06DF 1, fathatan 1, dammatan 1.
Codepoint baru vs Surah 2: **[] (tidak ada)**. Rincian per kata: lihat `analisis-9-121-125.out` ("codepoint per kata").

### §3.2 Bimas (D-15067)

| Ukuran | Nilai |
|---|---|
| Bimas web-api verses (`/api/verses/9/1`) | 403, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — IDENTIK dengan rentang lalu |
| Bimas web-api quran (`/api/quran/9/1`) | 403, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — IDENTIK |
| Bimas attempt/site | 200, 4999 byte, md5 `1caa43f0912bba57f94bc772dec7c13a` — IDENTIK dengan rentang lalu |

**Bimas gagal ke-213**; **lubang 1051 ayat** (REKONSILIASI KOORDINATOR). Terjemahan Kemenag 2019 tetap TIDAK dapat dibaca dari sumber primer; §3.5 memakai R33 (DRAF).

### §3.3 Bayna.co (D-15068)

Bayna.co MATI: 404, 5417 byte, md5 `1fced7ea1fbb97d1dfcd9526421ed3a0` — sama di semua rentang QS 9 (bukti `bayna-9-121-125.html`).

### §3.4 Saheeh International (D-15069)

Mentah 167 / 273 / 159 / 221 / 192 = **1012 kar**; bersih sesudah strip `<sup>` sama **983 kar**; `<sup>` 1.
- 9:121: "Nor do they spend an expenditure, small or large, or cross a valley but that it is registered for them that Allāh may reward them for the best of what they were doing."
- 9:122: "And it is not for the believers to go forth [to battle] all at once. For there should separate from every division of them a group [remaining] to obtain understanding in the religion and warn [i.e., advise] their people when they return to them that they might be cautious."
- 9:123: "O you who have believed, fight against those adjacent to you of the disbelievers and let them find in you harshness. And know that Allāh is with the righteous."
- 9:124: "And whenever a sūrah is revealed, there are among them [i.e., the hypocrites] those who say, "Which of you has this increased in faith?" As for those who believed, it has increased them in faith, while they are rejoicing."
- 9:125: "But as for those in whose hearts is disease, it has [only] increased them in evil [in addition] to their evil.<sup foot_note=196429>1</sup> And they will have died while they are disbelievers."

### §3.5 Terjemahan Kemenag 2019 (DRAF — Bimas tidak dapat dibaca) (D-15070–D-15074)

Karena Bimas gagal, teks di bawah ini adalah Quran.com resource 33 (R33) — redaksi ketiga, BUKAN Kemenag 2019 primer. **Status: DRAF** (P1143).

**R33 (tr33):** mentah 283 / 296 / 184 / 268 / 199 = **1230 kar**; bersih sama **1201 kar** (`<sup>` 1) (D-15070).
- 9:121: "dan tidaklah mereka memberikan infak, baik yang kecil maupun yang besar dan tidak (pula) melintasi suatu lembah (berjihad), kecuali akan dituliskan bagi mereka (sebagai amal kebajikan), untuk diberi balasan oleh Allah (dengan) yang lebih baik daripada apa yang telah mereka kerjakan."
- 9:122: "Dan tidak sepatutnya orang-orang mukmin itu semuanya pergi (ke medan perang). Mengapa sebagian dari setiap golongan di antara mereka tidak pergi untuk memperdalam pengetahuan agama mereka dan untuk memberi peringatan kepada kaumnya apabila mereka telah kembali, agar mereka dapat menjaga dirinya."
- 9:123: "Wahai orang-orang beriman! Perangilah orang-orang kafir yang di sekitar kamu, dan hendaklah mereka merasakan sikap tegas darimu, dan ketahuilah bahwa Allah bersama orang yang bertakwa."
- 9:124: "Dan apabila diturunkan suatu surah, maka di antara mereka (orang-orang munafik) ada yang berkata, "Siapakah di antara kamu yang bertambah imannya dengan (turunnya) surah ini?" Adapun orang-orang yang beriman, maka surah ini menambah imannya, dan mereka merasa gembira."
- 9:125: "Dan adapun orang-orang yang di dalam hatinya ada penyakit,<sup foot_note=135334>1</sup> maka (dengan surah itu) akan menambah kekafiran mereka yang telah ada dan mereka akan mati dalam keadaan kafir."

**Pra-2019 (AQC id.indonesian):** 266 / 320 / 203 / 268 / 189 = **1246 kar** (D-15071).
- 9:121: "dan mereka tiada menafkahkan suatu nafkah yang kecil dan tidak (pula) yang besar dan tidak melintasi suatu lembah, melainkan dituliskan bagi mereka (amal saleh pula) karena Allah akan memberi balasan kepada mereka yang lebih baik dari apa yang telah mereka kerjakan."
- 9:122: "Tidak sepatutnya bagi mukminin itu pergi semuanya (ke medan perang). Mengapa tidak pergi dari tiap-tiap golongan di antara mereka beberapa orang untuk memperdalam pengetahuan mereka tentang agama dan untuk memberi peringatan kepada kaumnya apabila mereka telah kembali kepadanya, supaya mereka itu dapat menjaga dirinya."
- 9:123: "Hai orang-orang yang beriman, perangilah orang-orang kafir yang di sekitar kamu itu, dan hendaklah mereka menemui kekerasan daripadamu, dan ketahuilah, bahwasanya Allah bersama orang-orang yang bertakwa."
- 9:124: "Dan apabila diturunkan suatu surat, maka di antara mereka (orang-orang munafik) ada yang berkata: "Siapakah di antara kamu yang bertambah imannya dengan (turannya) surat ini?" Adapun orang-orang yang beriman, maka surat ini menambah imannya, dan mereka merasa gembira."
- 9:125: "Dan adapun orang-orang yang di dalam hati mereka ada penyakit, maka dengan surat itu bertambah kekafiran mereka, disamping kekafirannya (yang telah ada) dan mereka mati dalam keadaan kafir."

**Rasio difflib R33-bersih vs pra-2019 (kata, autojunk=False):** 0.5366 / 0.6824 / 0.549 / 0.8684 / 0.6182 (D-15072). Metode: `difflib.SequenceMatcher(None, r33_bersih.split(), pra.split(), autojunk=False).ratio()` atas kata — CATATAN: dossier QS 8/9 awal memakai rasio karakter; angka di sini adalah rasio kata dan TIDAK dapat dibandingkan langsung dengan rasio karakter dossier 8:1–5.
**Tanda akhir ayat (6 karakter terakhir):** 9:121 `jakan.` vs `jakan.` / 9:122 `rinya.` vs `rinya.` / 9:123 `takwa.` vs `takwa.` / 9:124 `mbira.` vs `mbira.` / 9:125 `kafir.` vs `kafir.` (D-15073).

Perbedaan pokok R33 vs pra-2019 per ayat:
- 9:121: R33 “tidaklah” vs pra (tidak ada); R33 “memberikan infak, baik” vs pra “tiada menafkahkan suatu nafkah”; R33 “maupun” vs pra “dan tidak (pula)”; R33 “(pula)” vs pra (tidak ada); R33 “lembah (berjihad), kecuali akan” vs pra “lembah, melainkan”.
- 9:122: R33 “Dan tidak” vs pra “Tidak”; R33 “orang-orang mukmin” vs pra “bagi mukminin”; R33 (tidak ada) vs pra “pergi”; R33 “pergi” vs pra (tidak ada); R33 “sebagian” vs pra “tidak pergi”.
- 9:123: R33 “Wahai” vs pra “Hai”; R33 “beriman! Perangilah” vs pra “yang beriman, perangilah”; R33 “kamu,” vs pra “kamu itu,”; R33 “merasakan sikap tegas darimu,” vs pra “menemui kekerasan daripadamu,”; R33 “ketahuilah bahwa” vs pra “ketahuilah, bahwasanya”.
- 9:124: R33 “surah,” vs pra “surat,”; R33 “berkata,” vs pra “berkata:”; R33 “(turunnya) surah” vs pra “(turannya) surat”; R33 “surah” vs pra “surat”.
- 9:125: R33 “hatinya” vs pra “hati mereka”; R33 “penyakit,<sup foot_note=135334>1</sup>” vs pra “penyakit,”; R33 “(dengan surah itu) akan menambah” vs pra “dengan surat itu bertambah”; R33 “mereka yang” vs pra “mereka, disamping kekafirannya (yang”; R33 “ada” vs pra “ada)”.

### §3.6 QC v4 dan AQC (D-15075–D-15078)

**QC v4 (D-15075):** kata murni COCOK 5/5; strict 2/5; **5/5 sesudah strip tatweel**. Tatweel QC total 6 vs Tanzil 0.
- 9:121: QC tatweel=0 TNZ tatweel=0 strict=True strip-tatweel=True.
- 9:122: QC tatweel=0 TNZ tatweel=0 strict=True strip-tatweel=True.
- 9:123: QC tatweel=2 TNZ tatweel=0 strict=False strip-tatweel=True; kata 1 *يَـٰٓأَيُّهَا*, 4 *قَـٰتِلُوا۟*.
- 9:124: QC tatweel=3 TNZ tatweel=0 strict=False strip-tatweel=True; kata 10 *هَـٰذِهِۦٓ*, 11 *إِيمَـٰنًا*, 16 *إِيمَـٰنًا*.
- 9:125: QC tatweel=1 TNZ tatweel=0 strict=False strip-tatweel=True; kata 12 *كَـٰفِرُونَ*.

**AQC (D-15076):** U+06ED **10 vs 0**; U+06E2 **1 vs 0**; U+06E6 1 vs 1; tatweel 0 vs 0; U+0621 **2 vs 2**; U+0654 0 vs 0; U+06DF 11 vs 11; **U+06E0 0 vs 0**. Strip-06ED **4/5**; strip-06ED+06E2 **5/5**; +tatweel 5/5; normBOTH 5/5. **Residu pasca-strip: TIDAK ADA**.
- 9:121: AQC strip-06ED=True strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=3 06E2=0 0621=0 tat=0 0654=0 | TNZ 06ED=0 06E2=0 0621=0 tat=0 0654=0 06E6=0).
- 9:122: AQC strip-06ED=False strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=2 06E2=1 0621=0 tat=0 0654=0 | TNZ 06ED=0 06E2=0 0621=0 tat=0 0654=0 06E6=0).
- 9:123: AQC strip-06ED=True strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=1 06E2=0 0621=1 tat=0 0654=0 | TNZ 06ED=0 06E2=0 0621=1 tat=0 0654=0 06E6=0).
- 9:124: AQC strip-06ED=True strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=3 06E2=0 0621=1 tat=0 0654=0 | TNZ 06ED=0 06E2=0 0621=1 tat=0 0654=0 06E6=1).
- 9:125: AQC strip-06ED=True strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=1 06E2=0 0621=0 tat=0 0654=0 | TNZ 06ED=0 06E2=0 0621=0 tat=0 0654=0 06E6=0).

**D-5839/D-6039 HIDUP di 2 lokus (D-15077):** normalisasi satu-arah U+0621→U+0654 atas AQC saja akan MERUSAK lokus ini, karena kedua sumber sepakat memakai U+0621: 9:123 kata 3 *āmanū*; 9:124 kata 15 *fazādathum*.

**Batas mushaf (D-15078):** QC + AQC sepakat 5/5 — 9:121: halaman 206, ruku 170, hizb 21, rubʿ 82, juz 11; 9:122: halaman 206, ruku 170, hizb 21, rubʿ 83, juz 11; 9:123: halaman 207, ruku 171, hizb 21, rubʿ 83, juz 11; 9:124: halaman 207, ruku 171, hizb 21, rubʿ 83, juz 11; 9:125: halaman 207, ruku 171, hizb 21, rubʿ 83, juz 11.

## §4 Morfologi (QAC Leeds)

### §4.1 Ringkasan morfologi (D-15079–D-15080)

**86/86 kata dimorfologi; mismatch kata-vs-tokenline []; mismatch fungsi-vs-akar [].**
- 9:121: berkonten 12 (T11 D1), fungsi 6.
- 9:122: berkonten 14 (T14 D0), fungsi 8.
- 9:123: berkonten 9 (T8 D1), fungsi 7.
- 9:124: berkonten 9 (T9 D0), fungsi 9.
- 9:125: berkonten 7 (T7 D0), fungsi 5.
**Total: 51 berkonten (49 T + 2 D) + 35 fungsi = 86.**

**39 akar berbeda; 42 lema; 2 akar berlema ganda:** n-f-q (anfaqa, nafaqah), ʾ-m-n (muʾmin, āmana, īmān).

Kelas berkonten: ADJ 1, N 21, PN 2, V 27. Kelas fungsi: ACC 2, CIRC 2, CONJ 5, DEM 1, INTG 1, LOC 1, P 9, REL 7, REM 4, RES 1, T 1, VOC 1.

### §4.2 Akar baru: 0 (D-15081)

**Akar BARU: 0.** Verifikasi 3 lapis: tidak ada akar rentang ini yang 0-hit pola eksak `| akar |` atas berkas .md (kecuali dossier-al-taubah-9-*.md paralel) DAN tidak ada di morph-table JSON QS 3–8 maupun morph-rows-3.

### §4.3 Lokus DRAF (D-15082)

**Lokus DRAF: 2.**
- 121:14 *l-lahu* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 123:14 *l-laha* (ʾ-l-h, PN, lema Allāh) — DRAF.
49 lokus berkonten lainnya TERVALIDASI.

### §4.4 Saksi ẓarf (D-15083)

**Saksi ẓarf BARU: 0.**
**Bukan saksi:** 123:15 *maʿa* = LOC fungsi (tanpa akar QAC).
Saksi 508–510 dialokasikan; 3 tidak terpakai; bebas berikutnya 511.

### §4.5 Lema tanpa preseden di tabel morfologi QS 3–4 (D-15084)

**17 lema tanpa preseden di tabel morfologi QS 3–4:** andhara, firqah, ghilẓah, istabshara, kāffah, maraḍ, muttaqī, nafaqah, qaṭaʿa, rajaʿa, rijs, sūrah, tafaqquh, waliya, wādin, ḥadhira, ṣaghīr.
Sudah ada di QS 5–8 (0): —. **Benar-benar baru vs QS 3–8 (10):** firqah, ghilẓah, istabshara, kāffah, nafaqah, sūrah, tafaqquh, waliya, wādin, ṣaghīr.

### §4.6 Keputusan kelas (D-15085)

- 121:1 *walā* — CONJ; 121:2 *yunfiqūna* anfaqa V; 121:3 *nafaqatan* nafaqah N; 121:4 *ṣaghīratan* ṣaghīr ADJ; 121:5 *walā* — CONJ; 121:6 *kabīratan* kabīr N; 121:7 *walā* — CONJ; 121:8 *yaqṭaʿūna* qaṭaʿa V; 121:9 *wādiyan* wādin N; 121:10 *illā* — RES; 121:11 *kutiba* kataba V; 121:12 *lahum* — P; 121:13 *liyajziyahumu* jazā V; 121:14 *l-lahu* Allāh PN; 121:15 *aḥsana* aḥsana V; 121:16 *mā* — REL; 121:17 *kānū* kāna V; 121:18 *yaʿmalūna* ʿamila V.
- 122:1 *wamā* — CONJ; 122:2 *kāna* kāna V; 122:3 *l-mu'minūna* muʾmin N; 122:4 *liyanfirū* nafara V; 122:5 *kāffatan* kāffah N; 122:6 *falawlā* — REM; 122:7 *nafara* nafara V; 122:8 *min* — P; 122:9 *kulli* kull N; 122:10 *fir'qatin* firqah N; 122:11 *min'hum* — P; 122:12 *ṭāifatun* ṭāifah N; 122:13 *liyatafaqqahū* tafaqquh V; 122:14 *fī* — P; 122:15 *l-dīni* dīn N; 122:16 *waliyundhirū* andhara V; 122:17 *qawmahum* qawm N; 122:18 *idhā* — T; 122:19 *rajaʿū* rajaʿa V; 122:20 *ilayhim* — P; 122:21 *laʿallahum* — ACC; 122:22 *yaḥdharūna* ḥadhira V.
- 123:1 *yāayyuhā* — VOC; 123:2 *alladhīna* — REL; 123:3 *āmanū* āmana V; 123:4 *qātilū* qātala V; 123:5 *alladhīna* — REL; 123:6 *yalūnakum* waliya V; 123:7 *mina* — P; 123:8 *l-kufāri* kāfir N; 123:9 *walyajidū* wajada V; 123:10 *fīkum* — P; 123:11 *ghil'ẓatan* ghilẓah N; 123:12 *wa-iʿ'lamū* ʿalima V; 123:13 *anna* — ACC; 123:14 *l-laha* Allāh PN; 123:15 *maʿa* — LOC (LOC tanpa akar — BUKAN saksi); 123:16 *l-mutaqīna* muttaqī N.
- 124:1 *wa-idhā* — REM; 124:2 *mā* — REL; 124:3 *unzilat* anzala V; 124:4 *sūratun* sūrah N; 124:5 *famin'hum* — REM; 124:6 *man* — REL; 124:7 *yaqūlu* qāla V; 124:8 *ayyukum* — INTG; 124:9 *zādathu* zāda V; 124:10 *hādhihi* — DEM; 124:11 *īmānan* īmān N; 124:12 *fa-ammā* — REM; 124:13 *alladhīna* — REL; 124:14 *āmanū* āmana V; 124:15 *fazādathum* zāda V; 124:16 *īmānan* īmān N; 124:17 *wahum* — CIRC; 124:18 *yastabshirūna* istabshara V.
- 125:1 *wa-ammā* — CONJ; 125:2 *alladhīna* — REL; 125:3 *fī* — P; 125:4 *qulūbihim* qalb N; 125:5 *maraḍun* maraḍ N; 125:6 *fazādathum* zāda V; 125:7 *rij'san* rijs N; 125:8 *ilā* — P; 125:9 *rij'sihim* rijs N; 125:10 *wamātū* māta V; 125:11 *wahum* — CIRC; 125:12 *kāfirūna* kāfir N.

### §4.7 Tabel morfologi per lokus (kata | lema | kelas | status) (D-15086)

**9:121:** 1 walā | — | CONJ | F; 2 yunfiqūna | anfaqa | V | T; 3 nafaqatan | nafaqah | N | T; 4 ṣaghīratan | ṣaghīr | ADJ | T; 5 walā | — | CONJ | F; 6 kabīratan | kabīr | N | T; 7 walā | — | CONJ | F; 8 yaqṭaʿūna | qaṭaʿa | V | T; 9 wādiyan | wādin | N | T; 10 illā | — | RES | F; 11 kutiba | kataba | V | T; 12 lahum | — | P | F; 13 liyajziyahumu | jazā | V | T; 14 l-lahu | Allāh | PN | D; 15 aḥsana | aḥsana | V | T; 16 mā | — | REL | F; 17 kānū | kāna | V | T; 18 yaʿmalūna | ʿamila | V | T
**9:122:** 1 wamā | — | CONJ | F; 2 kāna | kāna | V | T; 3 l-mu'minūna | muʾmin | N | T; 4 liyanfirū | nafara | V | T; 5 kāffatan | kāffah | N | T; 6 falawlā | — | REM | F; 7 nafara | nafara | V | T; 8 min | — | P | F; 9 kulli | kull | N | T; 10 fir'qatin | firqah | N | T; 11 min'hum | — | P | F; 12 ṭāifatun | ṭāifah | N | T; 13 liyatafaqqahū | tafaqquh | V | T; 14 fī | — | P | F; 15 l-dīni | dīn | N | T; 16 waliyundhirū | andhara | V | T; 17 qawmahum | qawm | N | T; 18 idhā | — | T | F; 19 rajaʿū | rajaʿa | V | T; 20 ilayhim | — | P | F; 21 laʿallahum | — | ACC | F; 22 yaḥdharūna | ḥadhira | V | T
**9:123:** 1 yāayyuhā | — | VOC | F; 2 alladhīna | — | REL | F; 3 āmanū | āmana | V | T; 4 qātilū | qātala | V | T; 5 alladhīna | — | REL | F; 6 yalūnakum | waliya | V | T; 7 mina | — | P | F; 8 l-kufāri | kāfir | N | T; 9 walyajidū | wajada | V | T; 10 fīkum | — | P | F; 11 ghil'ẓatan | ghilẓah | N | T; 12 wa-iʿ'lamū | ʿalima | V | T; 13 anna | — | ACC | F; 14 l-laha | Allāh | PN | D; 15 maʿa | — | LOC | F; 16 l-mutaqīna | muttaqī | N | T
**9:124:** 1 wa-idhā | — | REM | F; 2 mā | — | REL | F; 3 unzilat | anzala | V | T; 4 sūratun | sūrah | N | T; 5 famin'hum | — | REM | F; 6 man | — | REL | F; 7 yaqūlu | qāla | V | T; 8 ayyukum | — | INTG | F; 9 zādathu | zāda | V | T; 10 hādhihi | — | DEM | F; 11 īmānan | īmān | N | T; 12 fa-ammā | — | REM | F; 13 alladhīna | — | REL | F; 14 āmanū | āmana | V | T; 15 fazādathum | zāda | V | T; 16 īmānan | īmān | N | T; 17 wahum | — | CIRC | F; 18 yastabshirūna | istabshara | V | T
**9:125:** 1 wa-ammā | — | CONJ | F; 2 alladhīna | — | REL | F; 3 fī | — | P | F; 4 qulūbihim | qalb | N | T; 5 maraḍun | maraḍ | N | T; 6 fazādathum | zāda | V | T; 7 rij'san | rijs | N | T; 8 ilā | — | P | F; 9 rij'sihim | rijs | N | T; 10 wamātū | māta | V | T; 11 wahum | — | CIRC | F; 12 kāfirūna | kāfir | N | T

Kelas per ayat: 9:121 berkonten ADJ 1, N 3, PN 1, V 7; fungsi CONJ 3, P 1, REL 1, RES 1 — 9:122 berkonten N 7, V 7; fungsi ACC 1, CONJ 1, P 4, REM 1, T 1 — 9:123 berkonten N 3, PN 1, V 5; fungsi ACC 1, LOC 1, P 2, REL 2, VOC 1 — 9:124 berkonten N 3, V 6; fungsi CIRC 1, DEM 1, INTG 1, REL 3, REM 3 — 9:125 berkonten N 5, V 2; fungsi CIRC 1, CONJ 1, P 2, REL 1. (D-15086)

Sumber: `morph-table-9-121-125.json` (86 baris; berasal dari `morph-rows-9-121-125.json` tanpa tambalan). Kelas mengikuti mayoritas preseden per kata (bukan tag pertama QAC semata — lihat §4.6); lema mengikuti lema QAC dengan keputusan §4.6. (D = DRAF, T = TERVALIDASI, F = fungsi.)

## §5 Perbandingan tafsir (Hamka / Quraish Shihab / Kemenag)

### §5.1 Hamka: TIDAK ADA (D-15087)

- hamka02 len raw=2399280 len norm=2341705
- Hamka 'Taubah' sesudah RAW 2398060 (akhir QS 4): 0 | 'Tawbah': 0 | 'At-Taubah': 0
- Hamka '(pangkal ayat 1)' seluruh berkas: 1 | posisi: [949933]
- Hamka '(pangkal ayat 121)' seluruh berkas: 0 | '(ujung ayat 121)' : 1 | '(ayat 121).' : 1
-    posisi '(pangkal ayat 121)': [] (semua harus < 2398060 = akhir QS 4)
- Hamka '(pangkal ayat 122)' seluruh berkas: 1 | '(ujung ayat 122)' : 1 | '(ayat 122).' : 1
-    posisi '(pangkal ayat 122)': [2002193] (semua harus < 2398060 = akhir QS 4)
- Hamka '(pangkal ayat 123)' seluruh berkas: 2 | '(ujung ayat 123)' : 2 | '(ayat 123).' : 0
-    posisi '(pangkal ayat 123)': [599792, 2006126] (semua harus < 2398060 = akhir QS 4)
- Hamka '(pangkal ayat 124)' seluruh berkas: 1 | '(ujung ayat 124)' : 1 | '(ayat 124).' : 0
-    posisi '(pangkal ayat 124)': [2010126] (semua harus < 2398060 = akhir QS 4)
- Hamka '(pangkal ayat 125)' seluruh berkas: 1 | '(ujung ayat 125)' : 0 | '(ayat 125).' : 1
-    posisi '(pangkal ayat 125)': [2015074] (semua harus < 2398060 = akhir QS 4)
- Hamka 'Surat At-Taubah (Ayat' seluruh berkas: 0 | 'Surat at-Taubah': 2
- Hamka 'Taubah' seluruh berkas: 6 | posisi: [75436, 372600, 722296, 722656, 723688, 1613050]
- mishbah2.txt len=1385717 (berakhir di tengah AYAT 153 QS 4; Mishbah QS 9 TIDAK ADA di sumber lokal)
- Mishbah 'AYAT 121' (batas kata) di seluruh berkas: 2 | posisi: [447189, 447211]
- Mishbah 'AYAT 122' (batas kata) di seluruh berkas: 2 | posisi: [452983, 1287215]
- Mishbah 'AYAT 123' (batas kata) di seluruh berkas: 2 | posisi: [455832, 1289307]
- Mishbah 'AYAT 124' (batas kata) di seluruh berkas: 0 | posisi: []
- Mishbah 'AYAT 125' (batas kata) di seluruh berkas: 1 | posisi: [1296484]
- F-334: TIDAK TERUKUR untuk rentang 9:121-125 (tidak ada blok Mishbah; D-5330) — TETAP 95, BUKAN +0

§5.1 KOSONG — jangan diisi dari tafsir lain (P1144).

### §5.2 Quraish Shihab (Mishbah): TIDAK ADA (D-15088)

- mishbah2.txt len=1385717 (berakhir di tengah AYAT 153 QS 4; Mishbah QS 9 TIDAK ADA di sumber lokal)
- Mishbah 'AYAT 121' (batas kata) di seluruh berkas: 2 | posisi: [447189, 447211]
- Mishbah 'AYAT 122' (batas kata) di seluruh berkas: 2 | posisi: [452983, 1287215]
- Mishbah 'AYAT 123' (batas kata) di seluruh berkas: 2 | posisi: [455832, 1289307]
- Mishbah 'AYAT 124' (batas kata) di seluruh berkas: 0 | posisi: []
- Mishbah 'AYAT 125' (batas kata) di seluruh berkas: 1 | posisi: [1296484]

§5.2 KOSONG — jangan diisi dari tafsir lain (P1145). **F-334 tetap 95, TIDAK TERUKUR** untuk rentang ini.

### §5.3 Tafsir Kemenag — Tahlili (D-15089)

Total **16668 kar / 2286 kata** (1889 / 5019 / 6585 / 2565 / 610 kar; 267 / 694 / 896 / 346 / 83 kata); kar Arab 620.

- **9:121 (1889 kar; Arab 48):** Mereka yang tinggal di rumah dan tidak berangkat bersama Rasul tentu tidak ikut menyumbang bagi perjuangan dan tidak merasakan kepayahan melintasi lembah dan padang pasir; lain halnya yang ikut berperang — apa pun yang mereka perbuat dan alami niscaya dituliskan sebagai amal saleh, karena Allah memberi balasan jauh lebih tinggi nilainya daripada yang mereka sumbangkan dan perbuat. Yang ikut berperang serta menyumbangkan hartanya telah melakukan dua pengorbanan mulia — harta dan jiwa; pengorbanan paling mulia berhak diberi ganjaran paling mulia, bahkan lebih tinggi daripada pengorbanannya. Dikutip ketentuan 6:160 — siapa berbuat kebaikan mendapat balasan sepuluh kali lipat amalnya. Pahala besar itu tidak hanya bagi mukmin yang mengorbankan harta dan jiwa dalam peperangan, melainkan juga bagi mukmin yang beramal kebajikan dalam bidang lain; namun pengorbanan dalam jihad membela agama lebih mulia daripada pengorbanan untuk kepentingan lain — sehingga harta sedikit untuk jihad sama nilainya dengan harta banyak untuk kebajikan lain, dan penderitaan sedikit dalam jihad sama nilainya dengan penderitaan besar dalam amal lain.
- **9:122 (5019 kar; Arab 86):** Tidak semua mukmin harus berangkat ke medan perang bila peperangan dapat dilakukan sebagian saja; harus ada pembagian tugas — sebagian berangkat berperang, sebagian menuntut ilmu dan mendalami agama Islam supaya ajaran agama dapat diajarkan merata dan dakwah dilakukan efektif sehingga kecerdasan umat meningkat. Perang bertujuan mengalahkan musuh serta mengamankan jalan dakwah; menuntut ilmu bertujuan mencerdaskan umat dan mengembangkan agama agar disebarluaskan dan dipahami semua lapisan masyarakat. Tugas ulama: mempelajari agama, mengamalkannya, lalu menyampaikan kepada yang belum mengetahuinya — tugas umat dan setiap pribadi muslim sesuai kemampuan, karena Rasul bersabda “ballighū ʿannī wa law āyah” (al-Bukhārī). Tidak setiap muslim mendapat kesempatan menuntut ilmu karena sibuk berperang, di ladang, pabrik, toko, dan sebagainya; karena itu harus ada sebagian yang menggunakan waktu dan tenaganya menuntut dan mendalami ilmu agama, agar sesudah selesai dan kembali ke masyarakat mereka dapat menyebarkan ilmu itu serta menjalankan dakwah dengan metode baik. Bila umat memahami ajaran agama, mengerti halal-haram dan perintah-larangan, mereka lebih dapat menjaga diri dari kesesatan dan kemaksiatan. Bila peperangan memerlukan banyak tenaga, seluruh umat harus dikerahkan; bila selesai, masing-masing kembali ke tugas semula, kecuali yang diberi tugas khusus menjaga keamanan. Fungsi ilmu adalah mencerdaskan umat — tidak dibenarkan menuntut ilmu hanya untuk pangkat, kedudukan, keuntungan pribadi, atau kebanggaan; yang berilmu harus menjadi pelita dan pembimbing, menyebarluaskan ilmunya dan mengamalkannya sebagai teladan. Tiga kewajiban dalam ilmu: menuntut, mengamalkan, dan mengajarkannya. Yang ditekankan di sini adalah ilmu agama, tetapi agama adalah sistem hidup yang mencakup seluruh aspek kehidupan — setiap ilmu yang berguna dan tidak bertentangan dengan norma agama wajib dipelajari; kaidah “mā lā yatimmu l-wājibu illā bihi fahuwa wājib”. Disebut beberapa negara Islam membebaskan ulama dan mahasiswa perguruan agama dari wajib militer agar pengajaran berjalan lancar, kecuali bila negara menghadapi bahaya besar.
- **9:123 (6585 kar; Arab 179):** Pedoman berperang: lebih dahulu memerangi musuh Islam yang berada pada lingkaran terdekat dengan pusat kedudukan umat Islam, kemudian yang lebih jauh — karena peperangan hanya untuk mengamankan dakwah dan melindungi keselamatan umat, sedang dakwah juga dimulai dari yang terdekat; terlihat keselarasan antara dakwah dan peperangan. Rasul melaksanakan ini dalam dakwah — lebih dahulu keluarga terdekat dan sahabat karib — dikutip 26:214 dan 6:92 — lalu masyarakat lebih luas, bahkan raja-raja dan bangsa-bangsa sekitar Jazirah Arab; demikian pula peperangan, dimulai dari musuh terdekat yang selalu menipu daya menghalangi dakwah, lalu suku-suku Arab yang lebih jauh, dan sesudah Rasul wafat para khalifah meneruskannya ke Syam, Irak, Afrika, Persia, Khurasan, sampai Hindukush. Musuh terdekat ketika itu: kafir Yahudi di Madinah, lalu Khaibar, lalu yang memerangi kaum Muslimin di Tabuk, lalu Syam di bawah Romawi Timur berpusat di Bizantium. Strategi mulai dari yang terdekat tepat dari segi pengangkutan, perbekalan, dan biaya — semakin dekat semakin mudah dan murah. Perang dalam Islam adalah perjuangan yang dipersiapkan untuk menciptakan perdamaian — pepatah “as-silmu l-musallaḥ” (perdamaian yang dipersenjatai); bila tidak siap perang, musuh setiap saat dapat menyerang, tetapi bila siap, musuh tidak berani menyerang. Kaum Muslimin diperintah bersikap adil, kasih sayang, ramah tamah kepada bukan Islam; bila mereka tetap mengganggu dakwah, gunakan kekuatan — dikutip 9:73 tentang berjihad melawan kafir dan munafik dan bersikap keras terhadap mereka. Dua sikap: diplomasi luwes bila mau berdamai (kafir muʿāhidī atau żimmī), tegas bahkan dengan kekuatan bila tidak mau hidup berdampingan damai (kafir ḥarbī). Pada akhir ayat Allah meyakinkan orang bertakwa bahwa Dia senantiasa bersama mereka — jaminan bantuan dan pertolongan-Nya. Kemenangan memerlukan persiapan kekuatan fisik (prajurit sehat kuat, senjata efektif, kubu pertahanan tangguh, perbekalan cukup) dan kekuatan mental (niat ikhlas, semangat tinggi, kesabaran dan keuletan, siasat jitu, disiplin kuat, persatuan kokoh), termasuk etika perang — tidak zalim terhadap wanita, anak-anak, orang tua lemah, dan tidak kejam terhadap yang sudah menyerah atau tertawan selama tidak membahayakan Islam dan umat Islam — dengan iman kokoh, ingat, dan tawakal kepada Allah.
- **9:124 (2565 kar; Arab 307):** Sikap munafik di masa Nabi: apabila ayat-ayat Al-Qur'an diturunkan dan disampaikan kepada mereka, di antara mereka ada yang bertanya kepada teman-temannya — baik sesama munafik maupun Muslimin yang lemah imannya — siapakah di antara mereka yang bertambah imannya dengan turunnya surah ini. Pertanyaan itu bukan untuk menanyakan yang tidak diketahui, melainkan menunjukkan isi hati mereka: mereka belum percaya kepada Rasul walau mulut mengakuinya, bahkan ingin Muslimin yang lemah imannya menjadi seperti mereka. Seandainya tidak ada penyakit di hati mereka, pasti mereka mengetahui iman yang sesungguhnya — disertai ketundukan dan penghambaan kepada Allah karena merasakan dan meyakini kekuasaan-Nya — pasti bertambah dengan mendengar dan membaca ayat-ayat Al-Qur'an, apalagi langsung dari Rasul sendiri. Dikutip 2:9–10 tentang mereka menipu Allah dan mukmin padahal hanya menipu diri sendiri, dalam hati mereka ada penyakit lalu Allah menambah penyakitnya, dan mereka mendapat azab pedih karena berdusta. Adapun kesan ayat-ayat itu dalam hati mukmin diterangkan dalam 29:49 — Al-Qur'an itu ayat-ayat yang jelas di dalam dada orang-orang yang berilmu; hanya orang-orang zalim yang mengingkari ayat-ayat Kami. Pertanyaan munafik itu dijawab Allah: orang-orang beriman, surah ini menambah iman mereka dan mereka merasa gembira.
- **9:125 (610 kar; Arab 0):** Jawaban atas pertanyaan mereka: adapun orang-orang yang hatinya ragu-ragu dan munafik — yang hatinya penuh kekafiran sedang mulutnya menyatakan iman — setiap ayat yang disampaikan selalu menimbulkan keragu-raguan dan kemunafikan dalam hati mereka. Hal itu selalu bertambah kuat pengaruhnya pada diri mereka, sehingga akhirnya mereka mati sebagai munafik yang kafir. Hal yang mereka alami ini akan dialami orang-orang sesudah mereka yang sama hatinya dengan hati mereka — mereka akan mati sebagai orang kafir.

**Rujukan Tahlili BENAR (D-15096):** Tidak ada kutipan ayat Al-Qurʾan yang terverifikasi huruf-per-huruf di rentang ini. Rujukan silang (6:160 di Tahlili 9:121; 2:9–10, 29:49 di Tahlili 9:124) dicatat sebagai rujukan, bukan verifikasi.

**Pemeriksaan geser blok Tahlili (D-15098): TIDAK ADA geser terdeteksi di rentang ini** — kelima blok Tahlili sesuai dengan ayatnya masing-masing menurut isi (diperiksa head/tail semua ayat).

### §5.4 Tafsir Kemenag — Wajiz

Total **2549 kar / 346 kata** (321 / 727 / 529 / 673 / 299 kar; 47 / 96 / 69 / 91 / 43 kata).

- **9:121 (321 kar):** Tidaklah mereka memberikan infak, baik yang kecil maupun yang besar, dan tidak pula melintasi suatu lembah dalam rangka pengabdian kepada Allah, kecuali akan dituliskan bagi mereka sebagai amal kebajikan, untuk diberi balasan oleh Allah dengan yang lebih baik dan berlipat ganda daripada apa yang telah mereka kerjakan.
- **9:122 (727 kar):** Pada ayat sebelumnya dijelaskan tentang pahala yang dijanjikan Allah kepada orang-orang yang berbuat baik. Pada ayat ini dijelaskan tentang pentingnya pembagian tugas kerja dalam kehidupan bersama, dengan penegasan tidak sepatutnya orang-orang mukmin itu semuanya pergi ke medan perang sehingga hal yang lainnya terabaikan. Mengapa tidak ada sebagian dari setiap golongan di antara mereka yang pergi untuk bersungguh-sungguh memperdalam pengetahuan agama mereka dan untuk memberi peringatan dengan menyebarluaskan pengetahuan tersebut kepada kaumnya apabila mereka telah kembali dari berperang atau tugas apa pun — pengetahuan agama ini penting agar mereka dapat menjaga dirinya dan berhati-hati agar tidak melakukan pelanggaran.
- **9:123 (529 kar):** Setelah dijelaskan pentingnya memperdalam pengetahuan agama dan menyebarluaskannya kepada masyarakat luas, lalu dijelaskan sikap ketika menghadapi orang kafir yang memusuhi orang mukmin: wahai orang-orang yang beriman! Perangilah orang-orang kafir yang di sekitar kamu apabila mereka memerangi kamu, dan hendaklah mereka merasakan, mengetahui, dan menyaksikan sikap tegas dan semangat juang yang tinggi darimu; dan ketahuilah bahwa Allah beserta orang-orang yang bertakwa. Oleh karena itu jangan pernah putus asa apalagi menyerah.
- **9:124 (673 kar):** Setelah dijelaskan kebolehan orang mukmin memerangi orang yang melakukan penyerangan, lalu dijelaskan perbedaan antara orang munafik dengan orang yang beriman apabila mendengar bacaan Al-Qur'an: apabila diturunkan suatu surah dari Al-Qur'an yang berisi ajakan beriman, maka di antara mereka — yakni orang-orang munafik — ada yang berkata dengan nada ejekan, “Siapakah di antara kamu, sesama munafik, yang bertambah imannya dengan turunnya surah ini?” Adapun orang-orang yang beriman, maka surah yang diturunkan ini menambah imannya yang selama ini sudah tertanam di dada mereka, dan mereka merasa gembira dengan bertambahnya pengetahuan mereka lantaran ayat-ayat tersebut.
- **9:125 (299 kar):** Adapun orang-orang yang di dalam hatinya ada penyakit batin — seperti kekafiran, kemunafikan, keragu-raguan, dan sebagainya — maka dengan turunnya surah itu akan menambah kekotoran rohani, yakni kekafiran mereka yang telah ada selama ini dalam hati mereka, dan mereka akan mati dalam keadaan kafir.

**Rujukan Wajiz:** tidak ada rujukan bernomor di rentang ini.

### §5.5 Tafsir Jalalayn

Total **2932 kar / 445 kata** (390 / 1312 / 438 / 503 / 289 kar; 66 / 194 / 61 / 76 / 48 kata).

- **9:121 (390 kar):** Dan mereka tiada menafkahkan — dalam rangka melaksanakan hal tersebut — suatu nafkah yang kecil, sekali pun berupa sebiji buah kurma, dan tidak pula yang besar, dan tidak melintasi suatu lembah dengan berjalan kaki, melainkan dituliskan bagi mereka amal saleh pula, karena Allah memberi balasan kepada mereka yang lebih baik dari apa yang telah mereka kerjakan sebagai pahalanya.
- **9:122 (1312 kar):** Tatkala kaum Mukminin dicela oleh Allah bila tidak ikut ke medan perang, kemudian Nabi mengirimkan sariyahnya, akhirnya mereka berangkat ke medan perang semua tanpa ada seorang pun yang tinggal, maka turunlah firman-Nya berikut ini: tidak sepatutnya bagi orang-orang yang mukmin itu pergi ke medan perang semuanya. Mengapa tidak pergi dari tiap-tiap golongan — suatu kabilah — di antara mereka beberapa orang — beberapa golongan saja, kemudian sisanya tetap tinggal di tempat — untuk memperdalam pengetahuan mereka — yakni tetap tinggal di tempat — mengenai agama, dan untuk memberi peringatan kepada kaumnya apabila mereka telah kembali kepadanya dari medan perang, yaitu dengan mengajarkan kepada mereka hukum-hukum agama yang telah dipelajarinya, supaya mereka itu dapat menjaga dirinya dari siksaan Allah, yaitu dengan melaksanakan perintah-Nya dan menjauhi larangan-Nya. Sehubungan dengan ayat ini Ibnu Abbas memberikan penakwilannya bahwa ayat ini penerapannya hanya khusus untuk sariyah-sariyah — yakni bilamana pasukan itu dalam bentuk sariyah lantaran Nabi tidak ikut; sedangkan ayat sebelumnya yang juga melarang seseorang tetap tinggal di tempatnya dan tidak ikut berangkat ke medan perang, maka pengertiannya tertuju kepada bila Nabi berangkat ke suatu ghazwah.
- **9:123 (438 kar):** Hai orang-orang yang beriman, perangilah orang-orang kafir yang ada di sekitar kalian itu — yakni mereka yang tinggal berdekatan dengan kalian, kemudian mereka yang dibilang tinggal berdekatan dengan kalian — dan hendaklah mereka menemui kekerasan daripada kalian — artinya berlaku keraslah kalian terhadap mereka — dan ketahuilah bahwasanya Allah beserta orang-orang yang bertakwa — bantuan dan pertolongan-Nya akan selalu menyertainya.
- **9:124 (503 kar):** Dan apabila diturunkan suatu surah dari Al-Qur'an, maka di antara mereka — orang-orang munafik — ada yang berkata kepada teman-temannya dengan nada mengejek, “Siapakah di antara kalian yang bertambah imannya dengan turunnya surah ini?” — yakni kepercayaannya. Maka Allah langsung berfirman menjawab perkataan mereka: adapun orang-orang yang beriman, maka surah ini menambah imannya karena mereka benar-benar percaya kepadanya, sedangkan mereka merasa gembira dengan turunnya surah ini.
- **9:125 (289 kar):** Dan adapun orang-orang yang di dalam hati mereka ada penyakit — lemah keyakinan — maka dengan surah ini bertambah kekafiran mereka di samping kekafirannya — kekafiran mereka makin bertambah karena pada mulanya mereka sudah kafir kepada surah itu — dan mereka mati dalam keadaan kafir.

**Rujukan Jalalayn:** qiraat (lihat §5.9); tidak ada rujukan ayat bernomor di rentang ini.

### §5.6 Tafsir Mokhtasar

Total **2642 kar / 361 kata** (325 / 832 / 476 / 564 / 445 kar; 48 / 110 / 60 / 84 / 59 kata).

- **9:121 (325 kar):** Setiap mereka mengeluarkan harta, baik sedikit maupun banyak, dan setiap kali mereka melewati lembah pasti pengorbanan dan perjalanan mereka itu akan dicatat sebagai amal baik mereka untuk diberikan balasan yang setimpal, dan kelak di Akhirat Allah akan memberi mereka ganjaran yang terbaik atas apa yang telah mereka perbuat.
- **9:122 (832 kar):** Tidak semestinya orang-orang mukmin itu berangkat semua ke medan perang, karena mereka bisa ditumpas habis apabila musuh mereka berhasil mengalahkan mereka. Semestinya sebagian dari mereka pergi ke medan jihad dan sisanya tinggal di rumah untuk menemani Rasulullah — ṣallallāhu ʿalaihi wa sallam — dan memperdalam ilmu agama melalui ayat-ayat Al-Qurʾān dan ketentuan-ketentuan hukum syariat yang mereka dengar dari nabi — ṣallallāhu ʿalaihi wa sallam — kemudian mereka bisa mengajarkan ilmu yang telah mereka pelajari kepada kaum mereka setelah kembali ke rumah mereka, agar mereka dapat menghindari azab dan hukuman Allah dengan cara menjalankan perintah-perintah-Nya dan menjauhi larangan-larangan-Nya. Hal ini terkait dengan pasukan-pasukan yang dikirim oleh Rasulullah ke berbagai daerah dan beranggotakan sejumlah sahabat pilihan.
- **9:123 (476 kar):** Allah — Taʿālā — memerintahkan kepada orang-orang mukmin agar memerangi orang-orang kafir yang ada di dekat mereka, karena keberadaan orang-orang kafir di dekat mereka itu merupakan ancaman bagi mereka. Allah juga memerintahkan kepada orang-orang mukmin agar memperlihatkan kekuatan dan ketangguhan mereka untuk menakut-nakuti orang-orang kafir dan melawan kejahatan mereka. Dan Allah — Taʿālā — bersama dengan orang-orang mukmin yang bertakwa dengan pertolongan dan dukungan-Nya.
- **9:124 (564 kar):** Apabila Allah menurunkan sebuah surah (Al-Qurʾān) kepada rasul-Nya — ṣallallāhu ʿalaihi wa sallam — maka sebagian orang munafik akan bertanya dengan nada mengejek dan menghina, “Siapa di antara kalian yang imannya kepada ajaran yang dibawa Muhammad bertambah karena surah itu?” Sedangkan orang-orang yang beriman kepada Allah dan percaya kepada rasul-Nya pasti turunnya surah itu akan menambah iman mereka yang sudah ada sebelumnya. Mereka pasti gembira dengan turunnya wahyu dari Allah, karena wahyu itu membawa banyak manfaat bagi mereka di dunia dan Akhirat.
- **9:125 (445 kar):** Sementara bagi orang-orang munafik turunnya ayat-ayat Al-Qurʾān yang berisi ketentuan-ketentuan hukum dan kisah-kisah nyata justru membuat mereka bertambah sakit hati dan keji, karena mereka mendustakan ayat-ayat tersebut. Maka sakit hati mereka akan bertambah dengan bertambahnya ayat-ayat Al-Qurʾān yang turun. Karena setiap ada ayat Al-Qurʾān yang turun mereka selalu meragukan apa yang terkandung di dalamnya dan mereka mati dalam kekafiran.

### §5.7 Tafsir Kemenag — Shihab dan Muntakhab (D-1472) (D-15091)

Shihab total **2281 kar / 317 kata** (290 / 834 / 356 / 534 / 267 kar; 41 / 122 / 46 / 72 / 36 kata); Muntakhab total **2286 kar / 317 kata** (291 / 835 / 357 / 535 / 268 kar; 41 / 122 / 46 / 72 / 36 kata). Muntakhab +1 kar/ayat (titik penutup; Shihab tidak menutup kalimatnya sendiri). "( 1)" 4× di rentang ini. Rasio Shihab/R33 (bersih): 1.0247 / 2.8176 / 1.9348 / 1.9925 / 1.5706 — bagian Shihab/Muntakhab QS 9 bernada tafsir/parafrasa, bukan terjemahan kata-per-kata — lihat P1146 (lanjutan P834/P506/P498/P474/P428).

- **9:121 Shihab (290 kar):** Dan juga, mujahidin itu tidak mengeluarkan harta, baik kecil maupun besar, dan juga tidak bepergian di jalan Allah, melainkan telah dicatat oleh Allah dalam lembaran amal saleh mereka. Dengan demikian, mereka menerima pahala terbaik yang berhak diterima oleh orang-orang yang mengerjakannya.
- **9:122 Shihab (834 kar):** Tidak seharusnya semua orang-orang Mukmin itu mendatangi Rasulullah apabila keadaan tidak menuntut untuk itu. Tetapi hendaknya ada satu golongan yang memenuhi seruan Rasul untuk memperdalam pengetahuan agama dan berdakwah dengan memberi peringatan dan kabar gembira kepada kaum mereka saat mereka kembali, agar kaum mereka itu tetap dalam kebenaran dan menjaga diri dari kebatilan dan kesesatan. Catatan kaki (1): pada ayat suci ini terdapat keterangan tentang satu kaidah penting dalam Al-Qurʾān, yaitu bahwa orang-orang Mukmin tidak patut pergi semuanya ke medan perang atau pergi semua untuk menuntut ilmu, sebagaimana tidak dibenarkan pula untuk berfrustasi; maka dari itu, sebaiknya ada dari setiap golongan satu kelompok yang menuntut ilmu dan memperdalam pengetahuan agama, dan kemudian kembali untuk memberi petunjuk kepada kaumnya.
- **9:123 Shihab (356 kar):** Wahai orang-orang Mukmin, perangilah orang-orang kafir yang ada di sekitar kalian, agar mereka tidak menjadi sumber malapetaka bagi kalian. Dan jadilah kalian orang-orang yang tegas kepada mereka dalam pertempuran, dan jangan merasa iba kepada mereka. Ketahuilah bahwa sesungguhnya Allah bersama orang-orang yang bertakwa kepada-Nya, dengan pertolongan-Nya.
- **9:124 Shihab (534 kar):** Dan apabila suatu surat Al-Qurʾān diturunkan dan didengar oleh orang-orang munafik, mereka mengolok-olok dan mengejek, dan sebagian dari mereka berkata kepada sebagian yang lain, “Siapakah di antara kalian yang bertambah imannya karena oleh surat ini?” Allah menjawab mereka bahwa di situlah letak perbedaan antara orang-orang munafik dan orang-orang Mukmin: orang-orang Mukmin yang melihat cahaya dan mengetahui kebenaran akan bertambah keimanan mereka dengan ayat-ayat Allah, dan mereka akan bergembira dengan turunnya ayat-ayat itu.
- **9:125 Shihab (267 kar):** Sedangkan orang-orang munafik yang hatinya sakit dan penglihatannya buta terhadap kebenaran, setelah mendengar ayat-ayat ini kekufuran mereka akan semakin bertumpuk dengan kekufuran yang telah ada dalam diri mereka sebelumnya, dan mereka akan mati dalam keadaan kafir.

**D-1472 rentang-lokal = 5/5 strong** (baru dan D-7237; terjemahan-saja; teks utuh 5/5 — mentah 5/5). Kumulatif D-1472 = REKONSILIASI KOORDINATOR.

**Kasus 9:122 (catatan kaki “( 1 )”, D-15091):** kolom Shihab/Muntakhab 9:122 = terjemahan (402 kar) + catatan kaki (1) (432/433 kar) tentang kaidah pembagian tugas: tidak semua mukmin pergi berperang atau menuntut ilmu. Aturan potong R-QS7-04 diterapkan (potong sebelum “( 1 )” pertama); terjemahan 402/402 strong, teks utuh 834/835 strong (selisih hanya titik penutup Muntakhab).

**Pemeriksaan bleed kolom Shihab/Muntakhab (D-15099): TIDAK ADA bleed terdeteksi di rentang ini** — semua kolom sesuai dengan ayatnya masing-masing menurut isi (rasio difflib antar-ayat berdekatan ≤ 0,3).

### §5.8 Asbab nuzul: 0 kandidat TAHAN DRAF (D-15092)

**Tidak ada kandidat asbab di rentang ini.** Hit 'sebab'/'diturunkan' yang ada hanya kausal/umum (mis. “Oleh sebab itu”, “disebabkan”), bukan asbab.

### §5.9 Qiraat dan E8 (D-15093–D-15094)

**Qiraat: tidak ada lokus di rentang ini** (D-15093).
'qiraat' 0×, 'kiraah' 0×, 'dibaca' 0×, 'bacaan' 1×, 'membaca' 1×, 'nasakh' 0×, 'menasakh' 0× di seluruh surahquran rentang ini.

**E8 tetap TERBUKA** (D-15094): 'malaikat' 0× dan 'Jibril' 0× di seluruh surahquran rentang ini.

## §6 Temuan (T1–T5)

- **T1 — Pembagian tugas (122): tidak semua mukmin pergi berperang; segolongan memperdalam agama lalu memberi peringatan — kaidah fard kifayah ilmu vs jihad.** (D-15089)
- **T2 — Perangilah kafir terdekat dahulu (123); kekerasan terhadap kafir ḥarbī vs diplomasi terhadap muʿāhid/żimmī (Tahlili).** (D-15089)
- **T3 — Surah menambah iman mukmin, menambah kekafiran munafik (124–125).** (D-15089)
- **T4 — Tidak ada akar baru di rentang ini; baʿda (115:6, rentang 111–115) T berkonten — BUKAN saksi (D-7525).** (D-15081)
- **T5 — ۞ kedua QS 9 di 9:122; Bimas gagal ke-213; Bayna 404.** (D-15065)

## §7 Qurano (D-15090)

Qurano (slug QS 9 `9-at-taubah`, terverifikasi dari isi halaman — memuat `at-taubah/ayat-{v}/`) **TERUKUR** — 200 untuk semua ayat. Ringkas Kemenag = Wajiz, hanya selisih tanda baca/spasi dan apostrof/kutip. Rasio difflib kata: **1.0 / 1.0 / 0.9571 / 0.9239 / 1.0**; qurano 321 / 727 / 531 / 675 / 299 kar vs Wajiz 321 / 727 / 529 / 673 / 299 kar. Selisih:
- 9:121 (1.0): identik sesudah normalisasi spasi/tanda baca.
- 9:122 (1.0): identik sesudah normalisasi spasi/tanda baca.
- 9:123 (0.9571): spasi sebelum koma/titik + apostrof lurus vs kurva.
- 9:124 (0.9239): spasi sebelum koma/titik + apostrof lurus vs kurva.
- 9:125 (1.0): identik sesudah normalisasi spasi/tanda baca.

## §8 Paralelisme (D-1503) (D-15095)

D-1503 **tidak berubah**: strip-rub 98 grup / 773 pasangan; keep-rub 97 / 772. Semua ayat ukuran grup 1.
Frasa unik: 2-kata 7+17+7+10+5 = **46**; 3-kata 11+20+10+13+8 = **62**; total **108**. Frasa unik maksimal 4+ kata = masing-masing ayat itu sendiri. **Paralel ayat-utuh baru: TIDAK ADA di rentang ini.**

**Paralel bermakna:**
- **9:121 ↔ 9:54** — *walā yunfiqūna* (2 ayat).
- **9:121 ↔ 9:120** — *illā kutiba* (2 ayat).
- **9:121 ↔ 9:120** — *kutiba lahum* (2 ayat).
- **9:123 ↔ 2:194 / 9:36** — *maʿa l-mutaqīna* (3 ayat).
- **9:123 ↔ 2:194 / 9:36** — *l-laha maʿa l-mutaqīna* (3 ayat).
- **9:123 ↔ 9:29** — *qātilū alladhīna* (2 ayat).
- **9:124 ↔ 9:86 / 9:127 / 47:20** — *unzilat sūratun* (4 ayat).
- **9:124 ↔ 9:127 / 42:37** — *wa-idhā mā* (3 ayat).
- **9:124 ↔ 9:127** — *mā unzilat* (2 ayat).
- **9:125 ↔ 2:161 / 3:91 / 9:84** — *wamātū wahum* (4 ayat).
- **9:125 ↔ 9:55 / 9:85** — *wahum kāfirūna* (3 ayat).

Detail lengkap di `paralel-9-121-125.out`.

## §9 Penutup

### §9.1 Rekap verifikasi (D-15062–D-15100)

| D | Butir | Hasil |
|---|---|---|
| D-15062 | Teks Arab (SHA per ayat; berkas COCOK) | ✓ |
| D-15063 | NTOK | 18 / 22 / 16 / 18 / 12 = 86 |
| D-15064 | Transliterasi (bentuk QAC dipakai) | ✓ (bentuk QAC dipakai) |
| D-15065 | Waqf | 4 |
| D-15066 | Codepoint (U+06E0 ×0, R-06) | U+06E0 ×0, R-06; Tanzil tatweel ×0 |
| D-15067 | Bimas (gagal) | gagal ke-213 |
| D-15068 | Bayna (404) | 404 |
| D-15069 | Saheeh | 1012 kar |
| D-15070 | R33 | 1230 kar |
| D-15071 | Pra-2019 | 1246 kar |
| D-15072 | Rasio difflib (kata) | ✓ (kata) |
| D-15073 | Tanda akhir ayat | ✓ |
| D-15074 | §3.5 DRAF | DRAF |
| D-15075 | QC v4 | kata 5/5; strict 2/5; strip-tatweel 5/5 |
| D-15076 | AQC | strip-06ED 4/5; strip-06ED+06E2 5/5; residu TIDAK ADA |
| D-15077 | D-5839/D-6039 | 2 lokus |
| D-15078 | Batas mushaf | halaman [206, 207], rukuk [170, 171] |
| D-15079 | Morfologi | 86/86 |
| D-15080 | Akar/lema/berlema ganda | 39 akar; 42 lema |
| D-15081 | Akar baru | 0 |
| D-15082 | Lokus DRAF | 2 |
| D-15083 | Saksi ẓarf | 0 |
| D-15084 | Lema tanpa preseden QS 3–4 | 17 (QS 3–4); baru vs QS 3–8: 10 |
| D-15085 | Keputusan kelas | ✓ |
| D-15086 | Hitungan kelas | ✓ |
| D-15087 | Hamka TIDAK ADA | TIDAK ADA |
| D-15088 | Mishbah TIDAK ADA + F-334 | TIDAK ADA + F-334 95 |
| D-15089 | Panjang tafsir | Tahlili 16668 kar |
| D-15090 | Qurano | TERUKUR |
| D-15091 | D-1472 | 5/5 strong |
| D-15092 | Asbab (kandidat DRAF) | 0 kandidat DRAF |
| D-15093 | Qiraat (lokus DRAF) | 0 lokus DRAF |
| D-15094 | E8 tetap TERBUKA | tetap TERBUKA |
| D-15095 | D-1503 | tidak berubah |
| D-15096 | Rujukan BENAR | ✓ |
| D-15097 | Jebakan adaptasi skrip | ✓ |
| D-15098 | Geser blok Tahlili | TIDAK ADA |
| D-15099 | Bleed Shihab/Muntakhab | TIDAK ADA |
| D-15100 | Rekap serah terima | ✓ |

**Nomor D terakhir terpakai: D-15100; D-15101–D-15121 tidak terpakai (21 nomor).**

### §9.2 Pertanyaan terbuka

- **P1143 — §3.5 DRAF (Bimas): Kemenag 2019 tetap tidak dapat dibaca dari sumber primer (Bimas gagal ke-213); §3.5 memakai R33 (DRAF). Apakah status DRAF ini sudah cukup, atau ada sumber primer lain yang perlu dicoba?**
- **P1144 — Hamka QS 9 TIDAK ADA: hamka02.txt berakhir di penutup QS 4. Apakah ada sumber Hamka lain untuk QS 9, atau §5.1 tetap KOSONG?**
- **P1145 — Mishbah QS 9 TIDAK ADA: mishbah2.txt berakhir di tengah AYAT 153 QS 4. Apakah ada sumber Mishbah lain untuk QS 9, atau §5.2 tetap KOSONG?**
- **P1146 — Shihab/Muntakhab QS 9 bernada tafsir: rasio Shihab/R33-bersih rentang ini (lihat §5.7) — parafrasa/tafsir, bukan terjemahan kata-per-kata. Dicatat saja, atau D-1472 perlu ditandai berbeda untuk QS 9?**
- **P1147 — Qurano 9:121–125 selisih kecil vs Wajiz: rasio 1,0000 / 1,0000 / 0,9571 / 0,9239 / 1,0000 — seluruh selisih hanya spasi/tanda baca. Dicatat saja?**
- **P1148 — (tidak terpakai di rentang ini — tidak ada lokus qiraat).**
- **P1149 — (tidak terpakai di rentang ini).**
- **P1150 — (tidak terpakai di rentang ini).**
- **Q415 — Kutipan Tahlili 9:121 atas 6:160 (sepuluh kali lipat): belum diverifikasi huruf-per-huruf di rentang ini — perlu verifikasi, atau dicatat sebagai rujukan silang saja?**
- **Q416 — Tidak ada lokus meragukan baru di rentang ini — dicatat saja.**
- **Q417 — ۞ di 9:122 (rubʿ 83, QC + AQC sepakat) — konfirmasi posisi rubʿ.**

### §9.3 Serah terima — QS 9 rentang 121–125 selesai

**Surah At-Tawbah (QS 9) rentang 121–125 selesai.** Rentang berikutnya: 9:126–130.
Hamka/Mishbah tetap KOSONG untuk QS 9; F-334 tetap 95.
Batas mushaf akhir rentang ini: halaman **207**, rukuk **171**, hizb **21**, rubʿ **83**, Juz **11**.
Slug Qurano `9-at-taubah` — 200 di rentang ini.
Saksi ẓarf bebas berikutnya: **511**. Nomor D berikutnya: **D-15122** (blok D-15062–D-15121; terakhir terpakai D-15100). Nomor P/Q berikutnya: **P1151, Q418**.
**Rekap angka:** NTOK 86 (18/22/16/18/12); karakter Arab 735; akar baru 0 (—); lokus DRAF 2; saksi baru 0 (—); waqf 4; D-1472 5/5 strong (terjemahan-saja) dan 5/5 (teks-utuh); Bimas gagal ke-213; Qurano TERUKUR.

### §9.4 Koreksi atas dossier lalu

Tidak ada koreksi atas dossier QS 8 maupun dossier QS 7. Catatan: tidak ada catatan tambahan.

Nilai awal yang dipakai (dari tugas): total lab 23.780 token (23.751 + 29 Fatihah); akar lab 855 (845 TERVALIDASI, 10 DRAF); D-1472 kumulatif terjemahan-saja 975/976, teks-utuh 278/279 (mentah 278/280); waqf total 1.717; Juz 10 s.d. 8:75 = 644; Bimas gagal kumulatif 188, lubang 926 ayat; F-334 = 95; E8 TERBUKA; D-48 KONFLIK. Semua angka kumulatif ditulis REKONSILIASI KOORDINATOR.

## Berkas kerja

- `fetch-9-121-125-web.py` / `fetch-9-121-125-web.out` — fetch QC/AQC/surahquran/qurano/Bimas/Bayna
- `fetch-9-121-125-qac.py` / `fetch-9-121-125-qac.log` — fetch QAC 86/86
- `parse-qac-9-121-125.py` / `parse-qac-9-121-125.out` — parse QAC → `morph-rows-9-121-125.json`
- `analisis-9-121-125.py` / `analisis-9-121-125.out` — analisis teks/waqf/codepoint → `morph-table-9-121-125.json`
- `analisis-tafsir-9-121-125.py` / `analisis-tafsir-9-121-125.out` — parse tafsir → `surahquran-9-121-125-parsed.json`
- `paralel-9-121-125.py` / `paralel-9-121-125.out` — paralelisme D-1503
- `d1472-ulang-9-121-125.py` / `d1472-ulang-9-121-125.out` / `d1472-ulang-9-121-125.json` — D-1472
- `qc-9-121-125/` — QC v4 (5 ayat)
- `qac-9-121-125/` — QAC mentah (86 lokus)
- `aqc-9-121.json`–`aqc-9-125.json`, `aqc-id-9-121.json`–`aqc-id-9-125.json` — AQC + pra-2019
- `surahquran-9-121.html`–`surahquran-9-125.html` — surahquran mentah
- `qurano-9-121.html`–`qurano-9-125.html` — Qurano mentah
- `bayna-9-121-125.html`, `bimas-9-121-125-webapi-verses.json`, `bimas-9-121-125-webapi-quran.json`, `bimas-9-121-125-attempt.json`, `bimas-site-9-121-125.html` — bukti Bimas/Bayna
- `morph-rows-9-121-125.json` (tanpa tambalan), `morph-table-9-121-125.json`, `surahquran-9-121-125-parsed.json`
- `prompt-crosscheck-gemini-9-121-125.md`, `prompt-crosscheck-openclaw-9-121-125.md` — prompt crosscheck (DITULIS saja, BELUM DIKIRIM)
