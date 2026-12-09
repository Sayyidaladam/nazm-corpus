# Dossier QS 9 At-Tawbah 9:116–120

**Rentang:** 9:116–120 (5 ayat, Juz 11) · **Juz:** 11 · **Surah:** At-Tawbah (9)
**Tanggal kerja:** 8–9 Desember 2026 · **Status:** SELESAI (dossier) — crosscheck BELUM DIKIRIM

## §1 Pendahuluan

Rentang ini menutup kisah Tabuk: ayat 116 (kepunyaan Allahlah kerajaan langit dan bumi; Dia menghidupkan dan mematikan; tidak ada pelindung dan penolong selain Allah), 117 (Allah menerima tobat Nabi, Muhajirin, dan Ansar yang mengikutinya dalam masa sulit — Tabuk — sesudah hati segolongan mereka hampir berpaling), 118 (tiga orang yang ditangguhkan — Kaʿb, Murarah, Hilal — bumi terasa sempit bagi mereka padahal luas, sampai Allah menerima tobat mereka), 119 (seruan bertakwa dan bersama orang-orang yang benar/jujur), 120 (tidak patut penduduk Madinah dan Badui sekitarnya tidak menyertai Rasul dan lebih mencintai diri sendiri; setiap haus, payah, lapar, injakan, dan bencana yang ditimpakan kepada musuh di jalan Allah ditulis sebagai amal saleh).

**Ringkasan angka rentang ini:**

| Ukuran | Nilai |
|---|---|
| Token (NTOK) | 17 / 27 / 31 / 8 / 52 = **135** |
| Karakter Arab (Tanzil) | 113 / 203 / 243 / 74 / 373 = **1006** |
| Akar berbeda | 55 (60 lema; 5 akar berlema ganda: kh-l-f, n-y-l, n-ṣ-r, t-w-b, w-ṭ-ʾ) |
| Akar BARU | **6 — l-j-ʾ, r-ḥ-b, w-ṭ-ʾ, z-y-gh, ʿ-r-b, ẓ-m-ʾ** |
| Total akar lab | **REKONSILIASI KOORDINATOR** (+6 bila diterima) |
| Lokus DRAF | **9** (ʾ-l-h 9×) |
| Saksi ẓarf BARU | **0 — tidak ada**; 505–507 dialokasikan, 3 tidak terpakai |
| Waqf | 6 (ۖ ×1, ۚ ×5); tanpa ۞ = 6, dengan ۞ = 6 (۞ 0); kumulatif total **REKONSILIASI KOORDINATOR** |
| Mushaf | halaman **[205, 206]**; rukuk **[169, 170]**; hizb **21**, rubʿ **82**, juz **11** |
| F-334 | **95** (tetap; TIDAK TERUKUR untuk rentang ini — bukan +0) |
| D-1472 | rentang-lokal **5/5 strong** (terjemahan-saja) dan teks utuh **5/5**; kumulatif **REKONSILIASI KOORDINATOR** |
| D-1503 | **tidak berubah** (98/773, 97/772); paralel ayat-utuh baru: **TIDAK ADA** di rentang ini |
| Bimas | **gagal ke-212**; lubang **1046 ayat** (REKONSILIASI KOORDINATOR) |
| Bayna.co | MATI (404; md5 `cc5012268acf4e8eaede28aa49b8292f`) |
| Nomor D | **D-15002–D-15040** (39 butir); D-15041–D-15061 tidak terpakai (21 nomor) |

## §2 Metode

Sama seperti rentang lalu (dossier 8:1–5), dengan penekanan:

- **Teks Arab HANYA dari** `hidden_files/tanzil/quran-uthmani-txt2.txt`, diverifikasi SHA-256 byte-per-byte per ayat; salinan warisan tidak dipercaya, tidak ada transkripsi tangan. Berkas Tanzil SHA-256: `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (COCOK). **§3.1 disalin programatis dari Tanzil** (digest dibangkitkan skrip, lalu diverifikasi byte-per-byte — pelajaran QS 7: 34 sel Arab ketikan tangan harus diperbaiki koordinator).
- **NTOK dihitung sendiri dari Tanzil dan disilang QC v4 SEBELUM fetch QAC; token waqf BUKAN kata; QS 9 TIDAK ADA basmalah** (baris Tanzil 9:1 dimulai *barāʾah*) — tidak ada pengurang basmalah; NTOK 17/27/31/8/52 = 135. QAC Leeds `wordmorphology.jsp` per lokus (135/135, bad = []), mentah disimpan di `qac-9-116-120/`, diparse ke `morph-rows-9-116-120.json`. Parser QAC menangani akar kuadriliteral — di rentang ini 0 lokus kuadriliteral, tetapi cabang parser tetap ada.
- **Terjemahan:** Kemenag 2019 + Saheeh International. Bimas dibaca langsung dan bukti gagalnya disimpan (403 terus). Quran.com resource 33 (R33) adalah redaksi ketiga, bukan Bimas 2019 — §3.5 diberi label DRAF. Transliterasi SKB 1987 (gabungan kata QAC, D-12925; tidak ada selisih skrip-vs-QAC yang dihitung terpisah untuk QS 9 — transliterasi ADALAH bentuk QAC).
- **Tafsir** Hamka/Quraish Shihab/Kemenag diringkas dengan kata sendiri; uraian tafsir kosong TIDAK diisi dari tafsir lain. Status TERVALIDASI/DRAF per akar. Saksi ẓarf per-lokus (kriteria R-QS8-06, diputuskan pengguna: lokus ẓarf berakar TERVALIDASI kelas LOC/T + N-temporal → saksi; T murni fungsi tanpa akar → BUKAN saksi; DRAF-bentuk → bukan; N-kelas ẓarf-makan yang berfungsi genitif → BUKAN saksi). Asbab TAHAN DRAF bila belum terverifikasi dari sumber primer (ILL ditunda atas keputusan pengguna 2026-12-08). Qiraat selain Hafs DRAF tanpa tabel varian (pola grep mencakup “membaca” selain “dibaca”). Akar baru diverifikasi 0-hit pola eksak `| akar |` (string count, BUKAN regex — jebakan ṣ/ṭ QS 7) atas seluruh berkas .md di hidden_files (KECUALI `dossier-al-taubah-9-*.md` yang ditulis paralel oleh pekerja lain) DAN dicek vs `morph-table-*.json` rentang lain (kunci `akar`) DAN `morph-rows-3-*.json` (kunci `root` — perbaikan bug warisan `roots_in_jsons`).
- **F-334** metode TERKUNCI (sensitif-tanda-baca, atas blok Mishbah UTUH termasuk terjemahan dan komentar — jangan hitung ulang rentang lalu). Tidak ada blok Mishbah untuk rentang ini, sehingga F-334 tidak dapat diukur; dicatat “tidak terukur”, BUKAN +0. **Normalisasi AQC** U+0621→U+0654 hanya per-lokus, tidak pernah global (D-5839/D-6039). Prosedur strip AQC: strip U+06ED + U+06E2; difflib autojunk=False.
- **D-1472 normalizer DIPERLUAS (putusan koordinator D-7482, 2026-12-02):** kupas apostrof/tanda kutip AWAL (`'`, `‘`, `"`, `“`) di samping koma penutup (D-7237) — berlaku ke depan; normalizer juga menyatukan `'` lurus → `’` kurva dan mengupas `“”"` di mana saja. D-1472 diukur atas teks Shihab/Muntakhab surahquran APA ADANYA dan atas bagian terjemahan saja (putusan D-7540) — di rentang ini "( 1)" 4× (9:117: sh=2, mu=2); teks utuh dipotong sebelum "( 1)" pertama (R-QS7-04); lihat `d1472-ulang-9-116-120.py`.
- **Jebakan adaptasi skrip (T5/D-8663, rentang 6:26–30; T13/D-8727, rentang 6:31–35; T11, rentang 6:161–165; T11, rentang 7:1–5; T11, rentang 8:1–5):** (a) skrip QS 8 yang diadaptasi semula masih membaca `surahquran-8-{a}.html` / `qurano-8-{a}.html` — pola nama itu TIDAK tercakup penggantian string; (b) dict NTOK hardcoded — pola dengan spasi itu TIDAK tercakup penggantian string, sehingga run mati KeyError; (c) tuple tag Mishbah / daftar uji ukuran grup D-1503 / nilai dict NTOK di badan skrip — ketiganya tidak tercakup penggantian string bila hanya kunci yang diganti. **Diperiksa di rentang ini:** adaptasi dilakukan dengan transformasi Python eksplisit (bukan sed buta) + grep verifikasi `surahquran-8|qurano-8|aqc-8|qac-8|qc-8|QS 8|Surah 8` = 0 sisa di skrip baru; NTOK ditulis baru (bukan hasil sed). Dua bug generator tertangkap di rentang ini: (i) `.format()` atas templat berisi `{http_code}` melempar KeyError sesudah `open('w')` memotong berkas (berkas 0-byte) — diperbaiki dengan `.replace()` placeholder; (ii) `{{v}}`/`{{i}}` ganda lolos ke skrip hasil (nama berkas literal `{v}`) — diperbaiki dan skrip dibangkitkan ulang. QC-words sempat salah hitung (memakai `text_uthmani` yang None pada objek kata + menyertakan penanda `end`) — diperbaiki ke `char_type_name=='word'`. Lihat T-jebakan di §6.
- **Angka kumulatif:** rentang QS 9 lain berjalan paralel, sehingga total lab, total akar lab, D-1472 kumulatif, waqf kumulatif, dan Juz 11 TIDAK dapat diketahui dari rentang ini saja — semuanya ditulis **REKONSILIASI KOORDINATOR** dan hanya angka rentang-lokal yang dilaporkan. Keadaan berjalan sebelum QS 9 (untuk referensi, dari tugas): total lab 23.780 token (23.751 + 29 Fatihah); akar lab 855 (845 TERVALIDASI, 10 DRAF); D-1472 kumulatif terjemahan-saja 975/976, teks-utuh 278/279 (mentah 278/280); waqf total 1.717; Juz 10 s.d. 8:75 = 644; Bimas gagal kumulatif 188, lubang 926 ayat; F-334 = 95; E8 TERBUKA; D-48 KONFLIK. **Turunan rentang-lokal untuk koordinator (bukan klaim kumulatif):** +135 token; +6 akar baru (l-j-ʾ, r-ḥ-b, w-ṭ-ʾ, z-y-gh, ʿ-r-b, ẓ-m-ʾ — ʿ-r-b dan r-ḥ-b juga diklaim pekerja paralel, lokus pertama REKONSILIASI KOORDINATOR); D-1472 lokal 5/5 (→ 980/981 terjemahan-saja bila diterima); waqf +6 (→ 1723 bila diterima).
- Perintah verifikasi exit-code-safe (`grep -c ... || true`, `diff ... || true` bila perbedaan diharapkan); nilai dari hitungan/output, bukan exit code.

## §3 Teks dan terjemahan

### §3.1 Teks Arab (Tanzil) dan transliterasi (D-15002–D-15004)

| Ayat | Arab (Tanzil, UTF-8) |
|---|---|
| 9:116 | إِنَّ ٱللَّهَ لَهُۥ مُلْكُ ٱلسَّمَٰوَٰتِ وَٱلْأَرْضِ ۖ يُحْىِۦ وَيُمِيتُ ۚ وَمَا لَكُم مِّن دُونِ ٱللَّهِ مِن وَلِىٍّ وَلَا نَصِيرٍ |
| 9:117 | لَّقَد تَّابَ ٱللَّهُ عَلَى ٱلنَّبِىِّ وَٱلْمُهَٰجِرِينَ وَٱلْأَنصَارِ ٱلَّذِينَ ٱتَّبَعُوهُ فِى سَاعَةِ ٱلْعُسْرَةِ مِنۢ بَعْدِ مَا كَادَ يَزِيغُ قُلُوبُ فَرِيقٍ مِّنْهُمْ ثُمَّ تَابَ عَلَيْهِمْ ۚ إِنَّهُۥ بِهِمْ رَءُوفٌ رَّحِيمٌ |
| 9:118 | وَعَلَى ٱلثَّلَٰثَةِ ٱلَّذِينَ خُلِّفُوا۟ حَتَّىٰٓ إِذَا ضَاقَتْ عَلَيْهِمُ ٱلْأَرْضُ بِمَا رَحُبَتْ وَضَاقَتْ عَلَيْهِمْ أَنفُسُهُمْ وَظَنُّوٓا۟ أَن لَّا مَلْجَأَ مِنَ ٱللَّهِ إِلَّآ إِلَيْهِ ثُمَّ تَابَ عَلَيْهِمْ لِيَتُوبُوٓا۟ ۚ إِنَّ ٱللَّهَ هُوَ ٱلتَّوَّابُ ٱلرَّحِيمُ |
| 9:119 | يَٰٓأَيُّهَا ٱلَّذِينَ ءَامَنُوا۟ ٱتَّقُوا۟ ٱللَّهَ وَكُونُوا۟ مَعَ ٱلصَّٰدِقِينَ |
| 9:120 | مَا كَانَ لِأَهْلِ ٱلْمَدِينَةِ وَمَنْ حَوْلَهُم مِّنَ ٱلْأَعْرَابِ أَن يَتَخَلَّفُوا۟ عَن رَّسُولِ ٱللَّهِ وَلَا يَرْغَبُوا۟ بِأَنفُسِهِمْ عَن نَّفْسِهِۦ ۚ ذَٰلِكَ بِأَنَّهُمْ لَا يُصِيبُهُمْ ظَمَأٌ وَلَا نَصَبٌ وَلَا مَخْمَصَةٌ فِى سَبِيلِ ٱللَّهِ وَلَا يَطَـُٔونَ مَوْطِئًا يَغِيظُ ٱلْكُفَّارَ وَلَا يَنَالُونَ مِنْ عَدُوٍّ نَّيْلًا إِلَّا كُتِبَ لَهُم بِهِۦ عَمَلٌ صَٰلِحٌ ۚ إِنَّ ٱللَّهَ لَا يُضِيعُ أَجْرَ ٱلْمُحْسِنِينَ |

SHA-256 per ayat (dari berkas Tanzil, hex penuh — D-15002):
- 9:116 `bcf852fadaf56f34c4fccfebd096f055f601814b7a417c6fef4b7e4f6335d0c6`
- 9:117 `63ccd8e6026adeb50a52a30d4a88c4f060ef0e426dbea632654f62aa230cd274`
- 9:118 `26c46325029dc1ec25f982ec5a381a29d50f4979e2f26e82721423946e47174b`
- 9:119 `9e70e3f982ea76c6c260fb6c3092d44f8bf1cc48221985a16c792aa288de7c00`
- 9:120 `3283ce53bc32c5a6d9f86dc598ff3329ad6e8911fd453dce79a62a6d228b34d8`

NTOK: 9:116 = 17 / 9:117 = 27 / 9:118 = 31 / 9:119 = 8 / 9:120 = 52 — **total 135** (D-15003; QS 9 TIDAK ADA basmalah — tidak ada pengurang; token waqf bukan kata).
Karakter Arab (Tanzil): 9:116 = 113 / 9:117 = 203 / 9:118 = 243 / 9:119 = 74 / 9:120 = 373 — **total 1006**.
Surah 9 s.d. 9:120, Juz 11 s.d. 9:120, dan total lab = **REKONSILIASI KOORDINATOR**.

**Transliterasi (SKB 1987; bentuk token QAC dipakai — D-15004):**
- 9:116: *inna l-laha lahu mul'ku l-samāwāti wal-arḍi yuḥ'yī wayumītu wamā lakum min dūni l-lahi min waliyyin walā naṣīrin*
- 9:117: *laqad tāba l-lahu ʿalā l-nabiyi wal-muhājirīna wal-anṣāri alladhīna ittabaʿūhu fī sāʿati l-ʿus'rati min baʿdi mā kāda yazīghu qulūbu farīqin min'hum thumma tāba ʿalayhim innahu bihim raūfun raḥīmun*
- 9:118: *waʿalā l-thalāthati alladhīna khullifū ḥattā idhā ḍāqat ʿalayhimu l-arḍu bimā raḥubat waḍāqat ʿalayhim anfusuhum waẓannū an lā malja-a mina l-lahi illā ilayhi thumma tāba ʿalayhim liyatūbū inna l-laha huwa l-tawābu l-raḥīmu*
- 9:119: *yāayyuhā alladhīna āmanū ittaqū l-laha wakūnū maʿa l-ṣādiqīna*
- 9:120: *mā kāna li-ahli l-madīnati waman ḥawlahum mina l-aʿrābi an yatakhallafū ʿan rasūli l-lahi walā yarghabū bi-anfusihim ʿan nafsihi dhālika bi-annahum lā yuṣībuhum ẓama-on walā naṣabun walā makhmaṣatun fī sabīli l-lahi walā yaṭaūna mawṭi-an yaghīẓu l-kufāra walā yanālūna min ʿaduwwin naylan illā kutiba lahum bihi ʿamalun ṣāliḥun inna l-laha lā yuḍīʿu ajra l-muḥ'sinīna*

**Waqf (D-15005):** 6 — ۖ ×1, ۚ ×5.
- 9:116: ۖ ×1, ۚ ×1.
- 9:117: ۚ ×1.
- 9:118: ۚ ×1.
- 9:119: tidak ada.
- 9:120: ۚ ×2.
Total waqf kumulatif = REKONSILIASI KOORDINATOR. Tanpa ۞ = 6; dengan ۞ = 6 (۞ 0 di rentang ini).

**Codepoint total rentang ini (D-15006):** syaddah 49, dagger-alif 9, waslah 29, maddah 5, sukun 46, U+06DF 8, fathatan 2, dammatan 7, kasratan 4, U+06E2 1, U+06E5 2, U+06E6 3, U+0621 2, U+0654 1, tatweel 1. **U+06E0 (dagger alif, R-06): 0** — tidak ada lokus U+06E0 di rentang ini (sudah masuk daftar CPS skrip analisis; hitungan 0 terverifikasi, bukan terlewat). U+06ED / U+06E2 / U+06E7 = 0 di Tanzil.
- 9:116: syaddah 6, dagger-alif 2, waslah 4, sukun 4, kasratan 2, U+06E5 1, U+06E6 1.
- 9:117: syaddah 11, dagger-alif 1, waslah 7, sukun 10, dammatan 2, kasratan 1, U+06E2 1, U+06E5 1, U+0621 1.
- 9:118: syaddah 14, dagger-alif 2, waslah 7, maddah 4, sukun 13, U+06DF 3.
- 9:119: syaddah 5, dagger-alif 2, waslah 4, maddah 1, U+06DF 3, U+0621 1.
- 9:120: syaddah 13, dagger-alif 2, waslah 7, sukun 19, U+06DF 2, fathatan 2, dammatan 5, kasratan 1, U+06E6 2, U+0654 1, tatweel 1.
Codepoint baru vs Surah 2: **[] (tidak ada)**. Rincian per kata: lihat `analisis-9-116-120.out` ("codepoint per kata").

### §3.2 Bimas (D-15007)

| Ukuran | Nilai |
|---|---|
| Bimas web-api verses (`/api/verses/9/1`) | 403, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — IDENTIK dengan rentang lalu |
| Bimas web-api quran (`/api/quran/9/1`) | 403, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — IDENTIK |
| Bimas attempt/site | 200, 4999 byte, md5 `1caa43f0912bba57f94bc772dec7c13a` — IDENTIK dengan rentang lalu |

**Bimas gagal ke-212**; **lubang 1046 ayat** (REKONSILIASI KOORDINATOR). Terjemahan Kemenag 2019 tetap TIDAK dapat dibaca dari sumber primer; §3.5 memakai R33 (DRAF).

### §3.3 Bayna.co (D-15008)

Bayna.co MATI: 404, 5417 byte, md5 `cc5012268acf4e8eaede28aa49b8292f` — sama di semua rentang QS 9 (bukti `bayna-9-116-120.html`).

### §3.4 Saheeh International (D-15009)

Mentah 159 / 250 / 447 / 67 / 569 = **1492 kar**; bersih sesudah strip `<sup>` sama **1405 kar**; `<sup>` 3.
- 9:116: "Indeed, to Allāh belongs the dominion of the heavens and the earth; He gives life and causes death. And you have not besides Allāh any protector or any helper."
- 9:117: "Allāh has already forgiven the Prophet and the Muhājireen and the Anṣār who followed him in the hour of difficulty after the hearts of a party of them had almost inclined [to doubt], and then He forgave them. Indeed, He was to them Kind and Merciful."
- 9:118: "And [He also forgave] the three who were left alone [i.e., boycotted, regretting their error] to the point that the earth closed in on them in spite of its vastness<sup foot_note=196427>1</sup> and their souls confined [i.e., anguished] them and they were certain that there is no refuge from Allāh except in Him. Then He turned to them so they could repent. Indeed, Allāh is the Accepting of Repentance,<sup foot_note=196426>2</sup> the Merciful."
- 9:119: "O you who have believed, fear Allāh and be with those who are true."
- 9:120: "It was not [proper] for the people of Madīnah and those surrounding them of the bedouins that they remain behind after [the departure of] the Messenger of Allāh or that they prefer themselves over his self.<sup foot_note=196428>1</sup> That is because they are not afflicted by thirst or fatigue or hunger in the cause of Allāh, nor do they tread on any ground that enrages the disbelievers, nor do they inflict upon an enemy any infliction but that it is registered for them as a righteous deed. Indeed, Allāh does not allow to be lost the reward of the doers of good."

### §3.5 Terjemahan Kemenag 2019 (DRAF — Bimas tidak dapat dibaca) (D-15010–D-15014)

Karena Bimas gagal, teks di bawah ini adalah Quran.com resource 33 (R33) — redaksi ketiga, BUKAN Kemenag 2019 primer. **Status: DRAF** (P1135).

**R33 (tr33):** mentah 140 / 284 / 433 / 108 / 618 = **1583 kar**; bersih sama **1554 kar** (`<sup>` 1) (D-15010).
- 9:116: "Sesungguhnya Allah memiliki kekuasaan langit dan bumi. Dia menghidupkan dan mematikan. Tidak ada pelindung dan penolong bagimu selain Allah."
- 9:117: "Sungguh, Allah telah menerima tobat Nabi, orang-orang Muhajirin dan orang-orang Ansar, yang mengikuti Nabi pada masa-masa sulit, setelah hati segolongan dari mereka hampir berpaling, kemudian Allah menerima tobat mereka. Sesungguhnya Allah Maha Pengasih, Maha Penyayang kepada mereka,"
- 9:118: "dan terhadap tiga orang<sup foot_note=135333>1</sup> yang ditinggalkan. Hingga ketika bumi terasa sempit bagi mereka, padahal bumi itu luas dan jiwa mereka pun telah (pula terasa) sempit bagi mereka, serta mereka telah mengetahui bahwa tidak ada tempat lari dari (siksaan) Allah, melainkan kepada-Nya saja, kemudian Allah menerima tobat mereka agar mereka tetap dalam tobatnya. Sesungguhnya Allah Maha Penerima tobat, Maha Penyayang."
- 9:119: "Wahai orang-orang yang beriman! Bertakwalah kepada Allah, dan bersamalah kamu dengan orang-orang yang benar."
- 9:120: "Tidak pantas bagi penduduk Madinah dan orang-orang Arab Badui yang berdiam di sekitar mereka, tidak turut menyertai Rasulullah (pergi berperang) dan tidak pantas (pula) bagi mereka lebih mencintai diri mereka daripada (mencintai) diri Rasul. Yang demikian itu karena mereka tidak ditimpa kehausan, kepayahan dan kelaparan di jalan Allah, dan tidak (pula) menginjak suatu tempat yang membangkitkan amarah orang-orang kafir, dan tidak menimpakan suatu bencana kepada musuh, kecuali (semua) itu dituliskan bagi mereka sebagai suatu amal kebajikan. Sungguh, Allah tidak menyia-nyiakan pahala orang-orang yang berbuat baik,"

**Pra-2019 (AQC id.indonesian):** 160 / 298 / 452 / 105 / 636 = **1651 kar** (D-15011).
- 9:116: "Sesungguhnya kepunyaan Allah-lah kerajaan langit dan bumi. Dia menghidupkan dan mematikan. Dan sekali-kali tidak ada pelindung dan penolong bagimu selain Allah."
- 9:117: "Sesungguhnya Allah telah menerima taubat Nabi, orang-orang muhajirin dan orang-orang anshar yang mengikuti Nabi dalam masa kesulitan, setelah hati segolongan dari mereka hampir berpaling, kemudian Allah menerima taubat mereka itu. Sesungguhnya Allah Maha Pengasih lagi Maha Penyayang kepada mereka,"
- 9:118: "dan terhadap tiga orang yang ditangguhkan (penerimaan taubat) mereka, hingga apabila bumi telah menjadi sempit bagi mereka, padahal bumi itu luas dan jiwa merekapun telah sempit (pula terasa) oleh mereka, serta mereka telah mengetahui bahwa tidak ada tempat lari dari (siksa) Allah, melainkan kepada-Nya saja. Kemudian Allah menerima taubat mereka agar mereka tetap dalam taubatnya. Sesungguhnya Allah-lah Yang maha Penerima taubat lagi Maha Penyayang."
- 9:119: "Hai orang-orang yang beriman bertakwalah kepada Allah, dan hendaklah kamu bersama orang-orang yang benar."
- 9:120: "Tidaklah sepatutnya bagi penduduk Madinah dan orang-orang Arab Badwi yang berdiam di sekitar mereka, tidak turut menyertai Rasulullah (berperang) dan tidak patut (pula) bagi mereka lebih mencintai diri mereka daripada mencintai diri Rasul. Yang demikian itu ialah karena mereka tidak ditimpa kehausan, kepayahan dan kelaparan pada jalan Allah, dan tidak (pula) menginjak suatu tempat yang membangkitkan amarah orang-orang kafir, dan tidak menimpakan sesuatu bencana kepada musuh, melainkan dituliskanlah bagi mereka dengan yang demikian itu suatu amal saleh. Sesungguhnya Allah tidak menyia-nyiakan pahala orang-orang yang berbuat baik,"

**Rasio difflib R33-bersih vs pra-2019 (kata, autojunk=False):** 0.75 / 0.7105 / 0.6992 / 0.6429 / 0.807 (D-15012). Metode: `difflib.SequenceMatcher(None, r33_bersih.split(), pra.split(), autojunk=False).ratio()` atas kata — CATATAN: dossier QS 8/9 awal memakai rasio karakter; angka di sini adalah rasio kata dan TIDAK dapat dibandingkan langsung dengan rasio karakter dossier 8:1–5.
**Tanda akhir ayat (6 karakter terakhir):** 9:116 `Allah.` vs `Allah.` / 9:117 `ereka,` vs `ereka,` / 9:118 `ayang.` vs `ayang.` / 9:119 `benar.` vs `benar.` / 9:120 ` baik,` vs ` baik,` (D-15013).

Perbedaan pokok R33 vs pra-2019 per ayat:
- 9:116: R33 “Allah memiliki kekuasaan” vs pra “kepunyaan Allah-lah kerajaan”; R33 “Tidak” vs pra “Dan sekali-kali tidak”.
- 9:117: R33 “Sungguh,” vs pra “Sesungguhnya”; R33 “tobat” vs pra “taubat”; R33 “Muhajirin” vs pra “muhajirin”; R33 “Ansar,” vs pra “anshar”; R33 “pada masa-masa sulit,” vs pra “dalam masa kesulitan,”.
- 9:118: R33 “orang<sup foot_note=135333>1</sup>” vs pra “orang”; R33 “ditinggalkan. Hingga ketika” vs pra “ditangguhkan (penerimaan taubat) mereka, hingga apabila”; R33 “terasa” vs pra “telah menjadi”; R33 “mereka pun” vs pra “merekapun”; R33 (tidak ada) vs pra “sempit”.
- 9:119: R33 “Wahai” vs pra “Hai”; R33 “beriman! Bertakwalah” vs pra “beriman bertakwalah”; R33 “bersamalah” vs pra “hendaklah”; R33 “dengan” vs pra “bersama”.
- 9:120: R33 “Tidak pantas” vs pra “Tidaklah sepatutnya”; R33 “Badui” vs pra “Badwi”; R33 “(pergi berperang)” vs pra “(berperang)”; R33 “pantas” vs pra “patut”; R33 “(mencintai)” vs pra “mencintai”.

### §3.6 QC v4 dan AQC (D-15015–D-15018)

**QC v4 (D-15015):** kata murni COCOK 5/5; strict 0/5; **5/5 sesudah strip tatweel**. Tatweel QC total 7 vs Tanzil 1.
- 9:116: QC tatweel=1 TNZ tatweel=0 strict=False strip-tatweel=True; kata 5 *ٱلسَّمَـٰوَٰتِ*.
- 9:117: QC tatweel=1 TNZ tatweel=0 strict=False strip-tatweel=True; kata 6 *وَٱلْمُهَـٰجِرِينَ*.
- 9:118: QC tatweel=1 TNZ tatweel=0 strict=False strip-tatweel=True; kata 2 *ٱلثَّلَـٰثَةِ*.
- 9:119: QC tatweel=2 TNZ tatweel=0 strict=False strip-tatweel=True; kata 1 *يَـٰٓأَيُّهَا*, 8 *ٱلصَّـٰدِقِينَ*.
- 9:120: QC tatweel=2 TNZ tatweel=1 strict=False strip-tatweel=True; kata 32 *يَطَـُٔونَ*, 46 *صَـٰلِحٌ*.

**AQC (D-15016):** U+06ED **7 vs 0**; U+06E2 **5 vs 1**; U+06E6 3 vs 3; tatweel 1 vs 1; U+0621 **2 vs 2**; U+0654 1 vs 1; U+06DF 8 vs 8; **U+06E0 0 vs 0**. Strip-06ED **2/5**; strip-06ED+06E2 **5/5**; +tatweel 5/5; normBOTH 5/5. **Residu pasca-strip: TIDAK ADA**.
- 9:116: AQC strip-06ED=False strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=0 06E2=2 0621=0 tat=0 0654=0 | TNZ 06ED=0 06E2=0 0621=0 tat=0 0654=0 06E6=1).
- 9:117: AQC strip-06ED=False strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=2 06E2=2 0621=1 tat=0 0654=0 | TNZ 06ED=0 06E2=1 0621=1 tat=0 0654=0 06E6=0).
- 9:118: AQC strip-06ED=True strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=0 06E2=0 0621=0 tat=0 0654=0 | TNZ 06ED=0 06E2=0 0621=0 tat=0 0654=0 06E6=0).
- 9:119: AQC strip-06ED=True strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=0 06E2=0 0621=1 tat=0 0654=0 | TNZ 06ED=0 06E2=0 0621=1 tat=0 0654=0 06E6=0).
- 9:120: AQC strip-06ED=False strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=5 06E2=1 0621=0 tat=1 0654=1 | TNZ 06ED=0 06E2=0 0621=0 tat=1 0654=1 06E6=2).

**D-5839/D-6039 HIDUP di 2 lokus (D-15017):** normalisasi satu-arah U+0621→U+0654 atas AQC saja akan MERUSAK lokus ini, karena kedua sumber sepakat memakai U+0621: 9:117 kata 27 *raḥīmun*; 9:119 kata 3 *āmanū*.

**Batas mushaf (D-15018):** QC + AQC sepakat 5/5 — 9:116: halaman 205, ruku 169, hizb 21, rubʿ 82, juz 11; 9:117: halaman 205, ruku 169, hizb 21, rubʿ 82, juz 11; 9:118: halaman 206, ruku 169, hizb 21, rubʿ 82, juz 11; 9:119: halaman 206, ruku 170, hizb 21, rubʿ 82, juz 11; 9:120: halaman 206, ruku 170, hizb 21, rubʿ 82, juz 11.

## §4 Morfologi (QAC Leeds)

### §4.1 Ringkasan morfologi (D-15019–D-15020)

**135/135 kata dimorfologi; mismatch kata-vs-tokenline []; mismatch fungsi-vs-akar [].**
- 9:116: berkonten 10 (T8 D2), fungsi 7.
- 9:117: berkonten 16 (T15 D1), fungsi 11.
- 9:118: berkonten 15 (T13 D2), fungsi 16.
- 9:119: berkonten 5 (T4 D1), fungsi 3.
- 9:120: berkonten 31 (T28 D3), fungsi 21.
**Total: 77 berkonten (68 T + 9 D) + 58 fungsi = 135.**

**55 akar berbeda; 60 lema; 5 akar berlema ganda:** kh-l-f (khallafa, takhallafa), n-y-l (nayl, nāla), n-ṣ-r (naṣīr, nāṣir), t-w-b (tawwāb, tāba), w-ṭ-ʾ (mawṭiʾ, waṭiʾa).

Kelas berkonten: ADJ 4, N 38, PN 9, V 26. Kelas fungsi: ACC 4, CONJ 10, DEM 1, EMPH 1, LOC 1, NEG 3, P 25, PRON 1, REL 5, REM 1, RES 2, SUB 2, T 1, VOC 1.

### §4.2 Akar baru lokus-pertama: 2 (D-15021)

**Akar BARU lokus-pertama: 2 — **z-y-gh** (117:17 *yazīghu*, lema *zāgha*, kelas V, TERVALIDASI), **ẓ-m-ʾ** (120:23 *ẓama-on*, lema *ẓamaʾ*, kelas N, TERVALIDASI).** (l-j-ʾ 118:18, r-ḥ-b 118:11, w-ṭ-ʾ 120:32–33, ʿ-r-b 120:8 BUKAN baru di rentang ini — lokus pertama masing-masing 57:3, 25:20, 37:14, 90:4; koreksi koordinator K7.) Verifikasi 3 lapis:
- 0-hit pola eksak `| l-j-ʾ |`, `| r-ḥ-b |`, `| w-ṭ-ʾ |`, `| z-y-gh |`, `| ʿ-r-b |`, `| ẓ-m-ʾ |` atas berkas .md di hidden_files (string count, bukan regex — bebas jebakan ṣ/ṭ QS 7; KECUALI `dossier-al-taubah-9-*.md` yang ditulis paralel oleh pekerja lain).
- TIDAK ADA di `morph-table-*.json` rentang lain (cek silang atas seluruh JSON morfologi QS 3–8, kunci `akar`; total 857 akar berbeda di sana).
- TIDAK ADA di `morph-rows-3-*.json` (kunci `root`, 465 akar berbeda; juga dicek vs `morph-rows-4..8`, 854 akar — 0 hit).
- **l-j-ʾ**: 9:118:18 *malja-a* (lema maljaʾ, N, TERVALIDASI).
- **r-ḥ-b**: 9:118:11 *raḥubat* (lema raḥuba, V, TERVALIDASI).
- **w-ṭ-ʾ**: 9:120:32 *yaṭaūna* (lema waṭiʾa, V, TERVALIDASI), 9:120:33 *mawṭi-an* (lema mawṭiʾ, N, TERVALIDASI).
- **z-y-gh**: 9:117:17 *yazīghu* (lema zāgha, V, TERVALIDASI).
- **ʿ-r-b**: 9:120:8 *l-aʿrābi* (lema aʿrāb, N, TERVALIDASI).
- **ẓ-m-ʾ**: 9:120:23 *ẓama-on* (lema ẓamaʾ, N, TERVALIDASI).
- DIPUTUSKAN koordinator (K7): lokus pertama l-j-ʾ = 57:3 (rentang 12), r-ḥ-b = 25:20 (rentang 5), w-ṭ-ʾ = 37:14 (rentang 8), ʿ-r-b = 90:4 (rentang 18); akar baru lokus-pertama rentang ini = 2 (z-y-gh, ẓ-m-ʾ).
- Total akar lab menjadi REKONSILIASI KOORDINATOR (total akhir QS 9: 890 — lihat rekonsiliasi-qs9.md §1).

### §4.3 Lokus DRAF (D-15022)

**Lokus DRAF: 9.**
- 116:2 *l-laha* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 116:13 *l-lahi* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 117:3 *l-lahu* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 118:20 *l-lahi* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 118:28 *l-laha* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 119:5 *l-laha* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 120:13 *l-lahi* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 120:30 *l-lahi* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 120:48 *l-laha* (ʾ-l-h, PN, lema Allāh) — DRAF.
68 lokus berkonten lainnya TERVALIDASI.

### §4.4 Saksi ẓarf (D-15023)

**Saksi ẓarf BARU: 0.**
**Bukan saksi:** 119:7 *maʿa* = LOC fungsi (tanpa akar QAC); 120:6 *ḥawlahum* = N (lema *ḥawl*, TERVALIDASI) — N-kelas ẓarf-makan genitif (R-QS8-06). 116:12 *dūni* = N (lema *dūn*, TERVALIDASI) — genitif sesudah *min*, BUKAN saksi. DIPUTUSKAN pengguna 2026-12-08 (R-QS9-02(3)).
Saksi 505–507 dialokasikan; 3 tidak terpakai; bebas berikutnya 508.

### §4.5 Lema tanpa preseden di tabel morfologi QS 3–4 (D-15024)

**28 lema tanpa preseden di tabel morfologi QS 3–4:** aghāẓa, amāta, aʿrāb, aḍāʿa, aḥyā, khallafa, madīnah, makhmaṣah, maljaʾ, mawṭiʾ, nayl, naṣab, nāla, nāṣir, raʾūf, raḥuba, sāʿah, takhallafa, thalāthah, waṭiʾa, zāgha, ʿamal, ʿusrah, ḍāqa, ḥawl, ṣādiq, ẓamaʾ, ẓanna.
Sudah ada di QS 5–8 (4): amāta, aḍāʿa, madīnah, ẓanna. **Benar-benar baru vs QS 3–8 (16):** aghāẓa, aʿrāb, khallafa, maljaʾ, mawṭiʾ, nayl, naṣab, raʾūf, raḥuba, takhallafa, waṭiʾa, zāgha, ʿusrah, ḍāqa, ḥawl, ẓamaʾ.

### §4.6 Keputusan kelas (D-15025)

- 116:1 *inna* — ACC; 116:2 *l-laha* Allāh PN; 116:3 *lahu* — P; 116:4 *mul'ku* mulk N; 116:5 *l-samāwāti* samāwāt N; 116:6 *wal-arḍi* arḍ N; 116:7 *yuḥ'yī* aḥyā V; 116:8 *wayumītu* amāta V; 116:9 *wamā* — CONJ; 116:10 *lakum* — P; 116:11 *min* — P; 116:12 *dūni* dūn N; 116:13 *l-lahi* Allāh PN; 116:14 *min* — P; 116:15 *waliyyin* walī N; 116:16 *walā* — CONJ; 116:17 *naṣīrin* naṣīr N.
- 117:1 *laqad* — EMPH; 117:2 *tāba* tāba V; 117:3 *l-lahu* Allāh PN; 117:4 *ʿalā* — P; 117:5 *l-nabiyi* nabī N; 117:6 *wal-muhājirīna* muhājir N; 117:7 *wal-anṣāri* nāṣir N; 117:8 *alladhīna* — REL; 117:9 *ittabaʿūhu* ittabaʿa V; 117:10 *fī* — P; 117:11 *sāʿati* sāʿah N; 117:12 *l-ʿus'rati* ʿusrah N; 117:13 *min* — P; 117:14 *baʿdi* baʿd N; 117:15 *mā* — REL; 117:16 *kāda* kāda V; 117:17 *yazīghu* zāgha V; 117:18 *qulūbu* qalb N; 117:19 *farīqin* farīq N; 117:20 *min'hum* — P; 117:21 *thumma* — CONJ; 117:22 *tāba* tāba V; 117:23 *ʿalayhim* — P; 117:24 *innahu* — ACC; 117:25 *bihim* — P; 117:26 *raūfun* raʾūf N; 117:27 *raḥīmun* raḥīm ADJ.
- 118:1 *waʿalā* — CONJ; 118:2 *l-thalāthati* thalāthah N; 118:3 *alladhīna* — REL; 118:4 *khullifū* khallafa V; 118:5 *ḥattā* — P; 118:6 *idhā* — T; 118:7 *ḍāqat* ḍāqa V; 118:8 *ʿalayhimu* — P; 118:9 *l-arḍu* arḍ N; 118:10 *bimā* — P; 118:11 *raḥubat* raḥuba V; 118:12 *waḍāqat* ḍāqa V; 118:13 *ʿalayhim* — P; 118:14 *anfusuhum* nafs N; 118:15 *waẓannū* ẓanna V; 118:16 *an* — SUB; 118:17 *lā* — NEG; 118:18 *malja-a* maljaʾ N; 118:19 *mina* — P; 118:20 *l-lahi* Allāh PN; 118:21 *illā* — RES; 118:22 *ilayhi* — P; 118:23 *thumma* — CONJ; 118:24 *tāba* tāba V; 118:25 *ʿalayhim* — P; 118:26 *liyatūbū* tāba V; 118:27 *inna* — ACC; 118:28 *l-laha* Allāh PN; 118:29 *huwa* — PRON; 118:30 *l-tawābu* tawwāb N; 118:31 *l-raḥīmu* raḥīm ADJ.
- 119:1 *yāayyuhā* — VOC; 119:2 *alladhīna* — REL; 119:3 *āmanū* āmana V; 119:4 *ittaqū* ittaqā V; 119:5 *l-laha* Allāh PN; 119:6 *wakūnū* kāna V; 119:7 *maʿa* — LOC (LOC tanpa akar — BUKAN saksi); 119:8 *l-ṣādiqīna* ṣādiq N.
- 120:1 *mā* — REL; 120:2 *kāna* kāna V; 120:3 *li-ahli* ahl N; 120:4 *l-madīnati* madīnah N; 120:5 *waman* — REM; 120:6 *ḥawlahum* ḥawl N (N ḥ-w-l — BUKAN saksi (ẓarf-makan genitif, R-QS8-06)); 120:7 *mina* — P; 120:8 *l-aʿrābi* aʿrāb N; 120:9 *an* — SUB; 120:10 *yatakhallafū* takhallafa V; 120:11 *ʿan* — P; 120:12 *rasūli* rasūl N; 120:13 *l-lahi* Allāh PN; 120:14 *walā* — CONJ; 120:15 *yarghabū* raghiba V; 120:16 *bi-anfusihim* nafs N; 120:17 *ʿan* — P; 120:18 *nafsihi* nafs N; 120:19 *dhālika* — DEM; 120:20 *bi-annahum* — P; 120:21 *lā* — NEG; 120:22 *yuṣībuhum* aṣāba V; 120:23 *ẓama-on* ẓamaʾ N; 120:24 *walā* — CONJ; 120:25 *naṣabun* naṣab N; 120:26 *walā* — CONJ; 120:27 *makhmaṣatun* makhmaṣah N; 120:28 *fī* — P; 120:29 *sabīli* sabīl N; 120:30 *l-lahi* Allāh PN; 120:31 *walā* — CONJ; 120:32 *yaṭaūna* waṭiʾa V; 120:33 *mawṭi-an* mawṭiʾ N; 120:34 *yaghīẓu* aghāẓa V; 120:35 *l-kufāra* kāfir N; 120:36 *walā* — CONJ; 120:37 *yanālūna* nāla V; 120:38 *min* — P; 120:39 *ʿaduwwin* ʿaduww ADJ; 120:40 *naylan* nayl N; 120:41 *illā* — RES; 120:42 *kutiba* kataba V; 120:43 *lahum* — P; 120:44 *bihi* — P; 120:45 *ʿamalun* ʿamal N; 120:46 *ṣāliḥun* ṣāliḥ ADJ; 120:47 *inna* — ACC; 120:48 *l-laha* Allāh PN; 120:49 *lā* — NEG; 120:50 *yuḍīʿu* aḍāʿa V; 120:51 *ajra* ajr N; 120:52 *l-muḥ'sinīna* muḥsin N.

### §4.7 Tabel morfologi per lokus (kata | lema | kelas | status) (D-15026)

**9:116:** 1 inna | — | ACC | F; 2 l-laha | Allāh | PN | D; 3 lahu | — | P | F; 4 mul'ku | mulk | N | T; 5 l-samāwāti | samāwāt | N | T; 6 wal-arḍi | arḍ | N | T; 7 yuḥ'yī | aḥyā | V | T; 8 wayumītu | amāta | V | T; 9 wamā | — | CONJ | F; 10 lakum | — | P | F; 11 min | — | P | F; 12 dūni | dūn | N | T; 13 l-lahi | Allāh | PN | D; 14 min | — | P | F; 15 waliyyin | walī | N | T; 16 walā | — | CONJ | F; 17 naṣīrin | naṣīr | N | T
**9:117:** 1 laqad | — | EMPH | F; 2 tāba | tāba | V | T; 3 l-lahu | Allāh | PN | D; 4 ʿalā | — | P | F; 5 l-nabiyi | nabī | N | T; 6 wal-muhājirīna | muhājir | N | T; 7 wal-anṣāri | nāṣir | N | T; 8 alladhīna | — | REL | F; 9 ittabaʿūhu | ittabaʿa | V | T; 10 fī | — | P | F; 11 sāʿati | sāʿah | N | T; 12 l-ʿus'rati | ʿusrah | N | T; 13 min | — | P | F; 14 baʿdi | baʿd | N | T; 15 mā | — | REL | F; 16 kāda | kāda | V | T; 17 yazīghu | zāgha | V | T; 18 qulūbu | qalb | N | T; 19 farīqin | farīq | N | T; 20 min'hum | — | P | F; 21 thumma | — | CONJ | F; 22 tāba | tāba | V | T; 23 ʿalayhim | — | P | F; 24 innahu | — | ACC | F; 25 bihim | — | P | F; 26 raūfun | raʾūf | N | T; 27 raḥīmun | raḥīm | ADJ | T
**9:118:** 1 waʿalā | — | CONJ | F; 2 l-thalāthati | thalāthah | N | T; 3 alladhīna | — | REL | F; 4 khullifū | khallafa | V | T; 5 ḥattā | — | P | F; 6 idhā | — | T | F; 7 ḍāqat | ḍāqa | V | T; 8 ʿalayhimu | — | P | F; 9 l-arḍu | arḍ | N | T; 10 bimā | — | P | F; 11 raḥubat | raḥuba | V | T; 12 waḍāqat | ḍāqa | V | T; 13 ʿalayhim | — | P | F; 14 anfusuhum | nafs | N | T; 15 waẓannū | ẓanna | V | T; 16 an | — | SUB | F; 17 lā | — | NEG | F; 18 malja-a | maljaʾ | N | T; 19 mina | — | P | F; 20 l-lahi | Allāh | PN | D; 21 illā | — | RES | F; 22 ilayhi | — | P | F; 23 thumma | — | CONJ | F; 24 tāba | tāba | V | T; 25 ʿalayhim | — | P | F; 26 liyatūbū | tāba | V | T; 27 inna | — | ACC | F; 28 l-laha | Allāh | PN | D; 29 huwa | — | PRON | F; 30 l-tawābu | tawwāb | N | T; 31 l-raḥīmu | raḥīm | ADJ | T
**9:119:** 1 yāayyuhā | — | VOC | F; 2 alladhīna | — | REL | F; 3 āmanū | āmana | V | T; 4 ittaqū | ittaqā | V | T; 5 l-laha | Allāh | PN | D; 6 wakūnū | kāna | V | T; 7 maʿa | — | LOC | F; 8 l-ṣādiqīna | ṣādiq | N | T
**9:120:** 1 mā | — | REL | F; 2 kāna | kāna | V | T; 3 li-ahli | ahl | N | T; 4 l-madīnati | madīnah | N | T; 5 waman | — | REM | F; 6 ḥawlahum | ḥawl | N | T; 7 mina | — | P | F; 8 l-aʿrābi | aʿrāb | N | T; 9 an | — | SUB | F; 10 yatakhallafū | takhallafa | V | T; 11 ʿan | — | P | F; 12 rasūli | rasūl | N | T; 13 l-lahi | Allāh | PN | D; 14 walā | — | CONJ | F; 15 yarghabū | raghiba | V | T; 16 bi-anfusihim | nafs | N | T; 17 ʿan | — | P | F; 18 nafsihi | nafs | N | T; 19 dhālika | — | DEM | F; 20 bi-annahum | — | P | F; 21 lā | — | NEG | F; 22 yuṣībuhum | aṣāba | V | T; 23 ẓama-on | ẓamaʾ | N | T; 24 walā | — | CONJ | F; 25 naṣabun | naṣab | N | T; 26 walā | — | CONJ | F; 27 makhmaṣatun | makhmaṣah | N | T; 28 fī | — | P | F; 29 sabīli | sabīl | N | T; 30 l-lahi | Allāh | PN | D; 31 walā | — | CONJ | F; 32 yaṭaūna | waṭiʾa | V | T; 33 mawṭi-an | mawṭiʾ | N | T; 34 yaghīẓu | aghāẓa | V | T; 35 l-kufāra | kāfir | N | T; 36 walā | — | CONJ | F; 37 yanālūna | nāla | V | T; 38 min | — | P | F; 39 ʿaduwwin | ʿaduww | ADJ | T; 40 naylan | nayl | N | T; 41 illā | — | RES | F; 42 kutiba | kataba | V | T; 43 lahum | — | P | F; 44 bihi | — | P | F; 45 ʿamalun | ʿamal | N | T; 46 ṣāliḥun | ṣāliḥ | ADJ | T; 47 inna | — | ACC | F; 48 l-laha | Allāh | PN | D; 49 lā | — | NEG | F; 50 yuḍīʿu | aḍāʿa | V | T; 51 ajra | ajr | N | T; 52 l-muḥ'sinīna | muḥsin | N | T

Kelas per ayat: 9:116 berkonten N 6, PN 2, V 2; fungsi ACC 1, CONJ 2, P 4 — 9:117 berkonten ADJ 1, N 9, PN 1, V 5; fungsi ACC 1, CONJ 1, EMPH 1, P 6, REL 2 — 9:118 berkonten ADJ 1, N 5, PN 2, V 7; fungsi ACC 1, CONJ 2, NEG 1, P 7, PRON 1, REL 1, RES 1, SUB 1, T 1 — 9:119 berkonten N 1, PN 1, V 3; fungsi LOC 1, REL 1, VOC 1 — 9:120 berkonten ADJ 2, N 17, PN 3, V 9; fungsi ACC 1, CONJ 5, DEM 1, NEG 2, P 8, REL 1, REM 1, RES 1, SUB 1. (D-15026)

Sumber: `morph-table-9-116-120.json` (135 baris; berasal dari `morph-rows-9-116-120.json` tanpa tambalan). Kelas mengikuti mayoritas preseden per kata (bukan tag pertama QAC semata — lihat §4.6); lema mengikuti lema QAC dengan keputusan §4.6. (D = DRAF, T = TERVALIDASI, F = fungsi.)

## §5 Perbandingan tafsir (Hamka / Quraish Shihab / Kemenag)

### §5.1 Hamka: TIDAK ADA (D-15027)

- hamka02 len raw=2399280 len norm=2341705
- Hamka 'Taubah' sesudah RAW 2398060 (akhir QS 4): 0 | 'Tawbah': 0 | 'At-Taubah': 0
- Hamka '(pangkal ayat 1)' seluruh berkas: 1 | posisi: [949933]
- Hamka '(pangkal ayat 116)' seluruh berkas: 2 | '(ujung ayat 116)' : 2 | '(ayat 116).' : 0
-    posisi '(pangkal ayat 116)': [548049, 1976292] (semua harus < 2398060 = akhir QS 4)
- Hamka '(pangkal ayat 117)' seluruh berkas: 1 | '(ujung ayat 117)' : 2 | '(ayat 117).' : 0
-    posisi '(pangkal ayat 117)': [1983793] (semua harus < 2398060 = akhir QS 4)
- Hamka '(pangkal ayat 118)' seluruh berkas: 2 | '(ujung ayat 118)' : 2 | '(ayat 118).' : 0
-    posisi '(pangkal ayat 118)': [554090, 1986969] (semua harus < 2398060 = akhir QS 4)
- Hamka '(pangkal ayat 119)' seluruh berkas: 2 | '(ujung ayat 119)' : 1 | '(ayat 119).' : 0
-    posisi '(pangkal ayat 119)': [557321, 1988278] (semua harus < 2398060 = akhir QS 4)
- Hamka '(pangkal ayat 120)' seluruh berkas: 1 | '(ujung ayat 120)' : 2 | '(ayat 120).' : 0
-    posisi '(pangkal ayat 120)': [565869] (semua harus < 2398060 = akhir QS 4)
- Hamka 'Surat At-Taubah (Ayat' seluruh berkas: 0 | 'Surat at-Taubah': 2
- Hamka 'Taubah' seluruh berkas: 6 | posisi: [75436, 372600, 722296, 722656, 723688, 1613050]
- mishbah2.txt len=1385717 (berakhir di tengah AYAT 153 QS 4; Mishbah QS 9 TIDAK ADA di sumber lokal)
- Mishbah 'AYAT 116' (batas kata) di seluruh berkas: 2 | posisi: [430727, 1272105]
- Mishbah 'AYAT 117' (batas kata) di seluruh berkas: 2 | posisi: [433134, 1274598]
- Mishbah 'AYAT 118' (batas kata) di seluruh berkas: 1 | posisi: [436460]
- Mishbah 'AYAT 119' (batas kata) di seluruh berkas: 2 | posisi: [441016, 1278918]
- Mishbah 'AYAT 120' (batas kata) di seluruh berkas: 2 | posisi: [445168, 1283116]
- F-334: TIDAK TERUKUR untuk rentang 9:116-120 (tidak ada blok Mishbah; D-5330) — TETAP 95, BUKAN +0

§5.1 KOSONG — jangan diisi dari tafsir lain (P1136).

### §5.2 Quraish Shihab (Mishbah): TIDAK ADA (D-15028)

- mishbah2.txt len=1385717 (berakhir di tengah AYAT 153 QS 4; Mishbah QS 9 TIDAK ADA di sumber lokal)
- Mishbah 'AYAT 116' (batas kata) di seluruh berkas: 2 | posisi: [430727, 1272105]
- Mishbah 'AYAT 117' (batas kata) di seluruh berkas: 2 | posisi: [433134, 1274598]
- Mishbah 'AYAT 118' (batas kata) di seluruh berkas: 1 | posisi: [436460]
- Mishbah 'AYAT 119' (batas kata) di seluruh berkas: 2 | posisi: [441016, 1278918]
- Mishbah 'AYAT 120' (batas kata) di seluruh berkas: 2 | posisi: [445168, 1283116]

§5.2 KOSONG — jangan diisi dari tafsir lain (P1137). **F-334 tetap 95, TIDAK TERUKUR** untuk rentang ini.

### §5.3 Tafsir Kemenag — Tahlili (D-15029)

Total **9551 kar / 1301 kata** (725 / 2698 / 1172 / 2451 / 2505 kar; 102 / 373 / 160 / 322 / 344 kata); kar Arab 464.

- **9:116 (725 kar; Arab 0):** Allah menjelaskan Dialah pemilik kekuasaan di langit maupun di bumi, menguasai semua yang ada di alam ini; Dialah yang mematikan hamba-Nya bila ajalnya sampai, dan Sunnah-Nyalah yang berlaku di alam semesta. Tidak ada yang mengurus dan menguasai kepentingan mukmin, dan tidak ada pula yang menolong mereka terhadap musuh, kecuali Allah. Oleh sebab itu mukmin tidak boleh menyimpang dari ketentuan Allah — terutama larangan memohonkan ampun bagi musyrik, walau kerabat yang patut diurus dan ditolong — demikian pula ketentuan-ketentuan lain, baik larangan maupun perintah-Nya.
- **9:117 (2698 kar; Arab 0):** Ayat ini lanjutan tentang tobat orang-orang yang mangkir dari Tabuk — menjadi kebiasaan Al-Qur'an menghentikan suatu pembicaraan, mengemukakan pembicaraan lain, lalu kembali ke pembicaraan semula, agar pengertian lebih mantap dan tidak membosankan; ada pula hubungan dengan larangan memohonkan ampun bagi musyrik, karena kedua masalah ini terdapat kesalahan yang perlu ditebus dengan bertobat. Allah menerima tobat Nabi, Muhajirin, Ansar, dan mukmin lainnya yang mengikuti Nabi dalam masa-masa sulit, yaitu Perang Tabuk — kesulitan makanan (musim paceklik, sebutir kurma dimakan satu-dua orang), kesulitan air (menyembelih unta untuk mengambil air dari lambungnya, padahal unta sangat diperlukan; seekor unta dipakai sepuluh orang), udara sangat panas. Penerimaan tobat itu terjadi sesudah hampir berpalingnya hati segolongan mereka sehingga pergi berperang dengan perasaan enggan dan berat, bahkan ada yang sengaja mangkir; kemudian Allah menerima tobat mereka sesudah mereka menyadari kesalahan. Menurut Ibnu ʿAbbas, tobat Nabi adalah atas kekeliruan beliau mengizinkan beberapa orang tidak ikut berperang padahal tanpa uzur yang dibenarkan; tobat Muhajirin dan Ansar adalah dari keberatan keluar ke medan perang padahal mereka dipandang paling kuat imannya, dan sebagian karena suka mendengarkan pembicaraan munafik yang dimaksudkan menimbulkan fitnah.
- **9:118 (1172 kar; Arab 0):** Kembali diungkapkan hal ihwal tiga orang mukmin yang mangkir dari Tabuk — Kaʿab bin Malik, Hilal bin Umayyah, Murarah bin Rabiʿ: mereka semula sengaja tidak ikut berperang bersama Rasul, kemudian mengalami tekanan jiwa dan dunia terasa sempit bagi mereka, karena mukmin lainnya memandang mereka sebagai orang-orang tidak terhormat. Mereka yakin hanya Allah tempat berlindung dari segala siksaan-Nya; setelah datang kesadaran dan penyesalan, mereka bertobat, dan Allah menerima tobat itu agar mereka tetap dalam keinsafan kembali kepada agama Allah dengan bimbingan Rasul-Nya. Allah Maha Penerima Tobat serta Maha Pengasih — senantiasa menerima tobat hamba yang benar-benar bertobat dan mengampuni dosa serta melimpahkan rahmat dan nikmat-Nya, walau mereka telah terlanjur melakukan kesalahan yang menyebabkan mereka berhak dijatuhi azab.
- **9:119 (2451 kar; Arab 464):** Seruan dan bimbingan agar mukmin tetap dalam ketakwaan dan mengharapkan rida Allah — menunaikan segala kewajiban dan menjauhi segala larangan — dan senantiasa bersama orang-orang yang benar dan jujur, mengikuti ketakwaan, kebenaran, dan kejujuran mereka; jangan bergabung dengan munafik yang menutupi kemunafikan dengan kata-kata dan perbuatan bohong ditambah sumpah palsu dan alasan-alasan tidak benar. Dikutip hadis al-Baihaqī — “innā l-ṣidqa yahdī ilā l-birri…” (Muttafaq ʿAlaih): kejujuran menuntun kepada kebajikan, kebajikan menuntun kepada surga, seseorang berlaku jujur sampai ditulis di sisi Allah sebagai orang jujur; kedustaan menuntun kepada kejahatan, kejahatan menuntun kepada neraka, seseorang berdusta sampai ditulis sebagai pendusta. Berdusta selamanya terlarang kecuali bila terpaksa — tipu muslihat dalam peperangan, mendamaikan pihak yang bersengketa, atau kebohongan suami kepada istrinya untuk menyenangkan hatinya (mis. memuji kecantikannya), bukan dalam masalah keuangan dan kepentingan rumah tangga — dikutip hadis Ibnu Abi Syaibah dan Ahmad dari Asmaʾ binti Yazid.
- **9:120 (2505 kar; Arab 0):** Kaum Muslimin Madinah dan Badui sekitar Madinah seharusnya menyertai Rasul ke medan perang; tidak patut mereka tidak mencintai Rasul karena lebih mencintai diri sendiri. Tinggal di rumah berarti tidak bersedia menanggung penderitaan membela agama Allah — tidak merasakan haus, payah, lapar, tidak menginjak daerah yang dipertahankan kafir, dan tidak menimpakan bencana kepada musuh seperti yang dirasakan dan dilaksanakan yang ikut berperang; padahal bila mereka mengalami dan melaksanakan hal-hal itu niscaya dituliskan bagi mereka sebagai amal saleh dan diberi ganjaran amat besar. Yang tinggal tanpa alasan yang dibenarkan adalah orang yang mementingkan diri sendiri, tidak bersedia berkorban untuk kepentingan bersama dan membela agama, padahal kenikmatan rumah tangga mereka semata karunia dan rahmat Allah. Kesetiaan dan ketaatan kepada Rasul harus dalam segala situasi — suka maupun duka — yang memerlukan pengorbanan atas kesenangan, kenikmatan, harta, dan jiwa; bila bahaya mengancam kepentingan bersama, kehormatan bangsa dan agama, setiap mukmin harus bangkit berjuang bersama tanpa memperhitungkan laba-rugi — lebih mulia daripada hidup mewah tetapi kehilangan kehormatan diri, agama, bangsa, dan tanah air. Allah tidak menyia-nyiakan setiap amal kebajikan dan pengorbanan; ganjaran amat besar disediakan bagi yang berjuang bersama Rasul, dan selanjutnya bagi yang berjuang di jalan Allah hingga Hari Kiamat; balasan setiap kebajikan adalah kebajikan pula.

**Rujukan Tahlili BENAR (D-15036):** 9:73 (dalam Tahlili 9:123, “yā-ayyuhā l-nabiyyu jāhidi l-kuffāra wa-l-munāfiqīn…”) — cocok sesudah strip tashkeel/tatweel (pemeriksaan kerangka). Rujukan silang lain (26:214, 6:92, 6:160 di 9:121 — rentang lain) tidak diverifikasi huruf-per-huruf di sini.

**Pemeriksaan geser blok Tahlili (D-15038): TIDAK ADA geser terdeteksi di rentang ini** — kelima blok Tahlili sesuai dengan ayatnya masing-masing menurut isi (diperiksa head/tail semua ayat).

### §5.4 Tafsir Kemenag — Wajiz

Total **3012 kar / 418 kata** (290 / 637 / 732 / 313 / 1040 kar; 40 / 89 / 107 / 38 / 144 kata).

- **9:116 (290 kar):** Sesungguhnya Allah memiliki kekuasaan di langit dan bumi serta apa yang ada di antara keduanya. Dia yang menciptakan, menghidupkan, memelihara, dan mematikan bila ajalnya sudah sampai. Tidak ada pelindung yang menghindarkan mudarat dan penolong yang mendatangkan manfaat bagimu selain Allah.
- **9:117 (637 kar):** Pada ayat ini dijelaskan salah satu wujud rahmat Allah: sungguh, Allah telah menerima tobat Nabi, orang-orang Muhajirin dan orang-orang Ansar, yang mengikuti Nabi pada masa-masa sulit ketika Perang Tabuk — antara kaum Muslim dengan orang-orang Romawi pada tahun ke-10 H, saat itu lagi musim paceklik dan cuaca sangat panas — setelah hati segolongan dari mereka hampir berpaling dari kebenaran akibat masa sulit yang mereka alami, kemudian Allah menerima tobat mereka. Sesungguhnya Allah Maha Pengasih kepada semua hamba-Nya, terlebih kepada orang-orang yang bertobat, Maha Penyayang — yakni mencurahkan rahmat-Nya kepada mereka.
- **9:118 (732 kar):** Allah juga memberi pengampunan terhadap tiga orang yang tidak mau ikut perang — yaitu Kaʿb bin Malik, Hilal bin Umayyah, Murarah bin Rabiʿah — yang ditinggalkan atas perintah Allah, yakni tidak diajak bicara oleh Rasulullah dan kaum Muslim. Hingga ketika bumi terasa sempit bagi mereka, padahal mereka tahu bumi itu luas, dan jiwa mereka pun telah pula terasa sempit bagi mereka, serta mereka telah mengetahui dan yakin bahwa tidak ada tempat lari dari cobaan Allah melainkan berlindung dan kembali kepada-Nya saja, ketika itulah kemudian Allah menerima tobat mereka agar mereka tetap dalam tobatnya. Sesungguhnya Allah Maha Penerima tobat orang yang sungguh-sungguh menyesali kesalahannya, Maha Penyayang terhadap semua hamba-Nya.
- **9:119 (313 kar):** Penegasan bahwa Allah Maha Penerima tobat diikuti dengan perintah: wahai orang-orang yang beriman! Bertakwalah kepada Allah dengan sungguh-sungguh berupaya melaksanakan perintah-Nya dan menjauhi larangan-Nya, dan hendaklah kamu bersama dengan orang-orang yang benar — jujur dalam ucapan, perilaku, dan perbuatannya.
- **9:120 (1040 kar):** Ayat ini berisi kecaman terhadap orang-orang yang tidak ikut berperang dan memilih bersenang-senang di rumah mereka: tidak pantas bagi penduduk Madinah dan orang-orang Arab Badui yang berdiam di sekitar mereka — yaitu di sekitar kota Madinah — tidak turut menyertai Rasulullah pergi berperang, dan tidak pantas pula bagi mereka lebih mencintai diri mereka daripada mencintai diri Rasul. Yang demikian itu tidak wajar, karena mereka tidak ditimpa kehausan karena panas terik dan sulitnya mendapatkan air, tidak kepayahan dan kelaparan karena terbatasnya makanan ketika berjuang di jalan Allah, dan tidak pula menginjak atau menduduki suatu tempat yang membangkitkan amarah orang-orang kafir lantaran keberanian dalam menegakkan kalimat Allah, dan tidak menimpakan suatu bencana kepada musuh — yakni menyebabkan musuh terluka atau terbunuh — kecuali semua itu akan dituliskan oleh malaikat bagi mereka sebagai suatu amal kebajikan yang layak mendapatkan pahala dari Allah. Sungguh, Allah tidak menyia-nyiakan pahala orang-orang yang berbuat baik.

**Rujukan Wajiz:** tidak ada rujukan bernomor di rentang ini.

### §5.5 Tafsir Jalalayn

Total **3756 kar / 574 kata** (296 / 943 / 914 / 246 / 1357 kar; 46 / 143 / 144 / 35 / 206 kata).

- **9:116 (296 kar):** Sesungguhnya kepunyaan Allahlah kerajaan langit dan bumi. Dia menghidupkan dan mematikan. Dan sekali-kali tiada bagi kalian — hai umat manusia — selain dari Allah yang melindungi — kalian daripada-Nya — dan yang memberikan pertolongan — yang dapat mencegah diri kalian dari kepastian Allah.
- **9:117 (943 kar):** Sesungguhnya Allah telah menerima tobat — artinya Dia menerima tobat untuk selamanya — Nabi, orang-orang Muhajirin dan orang-orang Ansar yang mengikuti Nabi dalam masa kesulitan — yakni sewaktu keadaan sedang sulit-sulitnya; hal ini terjadi sewaktu perang Tabuk: sebiji buah kurma dimakan oleh dua orang, dan sepuluh orang pasukan saling bergantian menaiki satu hewan kendaraan di antara sesama mereka, dan panas pada saat itu terik sekali sehingga mereka meminum air yang ada dalam perut unta karena persediaan air habis — setelah hampir berpaling — dapat dibaca *yaziighu* atau *taziighu*, artinya cenderung — hati segolongan dari mereka dari mengikuti Nabi, kemudian mereka bermaksud untuk kembali dan tidak ikut berperang lantaran kesulitan yang sedang mereka alami pada saat itu — kemudian Allah menerima tobat mereka itu dengan memberikan keteguhan dan kesabaran kepada mereka. Sesungguhnya Allah Maha Pengasih lagi Maha Penyayang.
- **9:118 (914 kar):** Dan Allah menerima tobat pula terhadap tiga orang yang ditangguhkan — penerimaan tobat mereka melalui bukti yang menunjukkan hal itu — sehingga apabila bumi terasa sempit oleh mereka padahal bumi itu luas — sekalipun kenyataannya bumi itu luas, lantaran mereka tidak dapat menemukan tempat yang dapat mengganti hati mereka — dan jika hati mereka pun terasa sempit pula — yakni hati mereka menjadi sempit lantaran susah dan asing disebabkan tobat mereka ditangguhkan penerimaannya sehingga hati mereka tidak gembira dan selalu tidak tenteram — serta mereka menduga — dan merasa yakin — bahwasanya — dibaca dengan takhfif, yaitu *an* — tidak ada tempat lari dari siksa Allah melainkan kepada-Nya saja. Kemudian Allah menerima tobat mereka — Allah memberikan taufik dan kekuatan kepada mereka untuk bertobat — agar mereka tetap dalam tobatnya. Sesungguhnya Allahlah Yang Maha Penerima tobat lagi Maha Penyayang.
- **9:119 (246 kar):** Hai orang-orang yang beriman, bertakwalah kalian kepada Allah dengan meninggalkan perbuatan-perbuatan maksiat, dan hendaklah kalian bersama orang-orang yang benar dalam hal iman dan menepati janji; untuk itu kalian harus menetapi kebenaran.
- **9:120 (1357 kar):** Tidaklah patut bagi penduduk Madinah dan orang-orang Arab Badui yang berdiam di sekitarnya tidak turut menyertai Rasulullah bilamana beliau pergi berperang, dan tidak patut pula bagi mereka lebih mencintai diri mereka daripada mencintai diri Rasul — yaitu dengan cara mendahulukan kepentingan apa yang menjadi keridaan-Nya daripada kemaslahatan diri sendiri di dalam menghadapi saat-saat yang sulit. Ungkapan ayat ini merupakan nahi atau larangan, akan tetapi diungkapkan dalam bentuk kalimat khabar atau kalimat berita. Yang demikian itu — yaitu larangan untuk tidak pergi bersama Rasulullah ke medan perang — ialah karena mereka disebabkan tidak ditimpa kehausan — rasa dahaga — kepayahan — keletihan — dan kelaparan — yakni rasa lapar — pada jalan Allah, dan tidak pula menginjak suatu tempat — lafal *mawṭiʾan* adalah mashdar akan tetapi maknanya sama dengan lafal *waṭʾan* — yang membangkitkan amarah — artinya yang membuat marah — orang-orang kafir, dan tidak menimpakan kepada musuh Allah sesuatu bencana — membunuh, menawan, atau membegal musuh — melainkan dituliskan bagi mereka dengan yang demikian itu suatu amal saleh, dimaksud supaya mereka mau melaksanakan hal tersebut. Sesungguhnya Allah tidak menyia-nyiakan pahala orang-orang yang berbuat baik — pahala mereka tidak akan disia-siakan-Nya, bahkan Dia akan memberi mereka pahala.

**Rujukan Jalalayn:** qiraat (lihat §5.9); tidak ada rujukan ayat bernomor di rentang ini.

### §5.6 Tafsir Mokhtasar

Total **3557 kar / 491 kata** (503 / 803 / 855 / 352 / 1044 kar; 70 / 113 / 122 / 41 / 145 kata).

- **9:116 (503 kar):** Sesungguhnya Allah adalah pemilik kerajaan langit dan kerajaan bumi dan tidak ada sekutu bagi-Nya dalam kedua kerajaan tersebut. Tidak ada sesuatu pun yang luput dari pengetahuan-Nya. Dia dapat menghidupkan siapa saja yang Dia kehendaki. Dia dapat mematikan siapa saja yang Dia kehendaki. Sedangkan kalian — wahai manusia — tidak mempunyai pengurus yang mengurus urusan-urusan kalian dan tidak mempunyai pelindung yang dapat melindungi kalian dari semua keburukan dan dari musuh-musuh kalian selain Allah.
- **9:117 (803 kar):** Sungguh Allah telah menerima tobat Nabi Muhammad — ṣallallāhu ʿalaihi wa sallam — tatkala ia mengizinkan orang-orang munafik untuk tidak ikut serta dalam perang Tabuk. Dan sungguh Allah telah menerima tobat kaum Muhajirin dan Ansar yang tidak mangkir darinya, melainkan ikut serta dalam perang Tabuk, meskipun cuaca sangat panas, perbekalan sangat sedikit dan musuh sangat kuat, setelah hati sebagian dari mereka berniat untuk meninggalkan perang akibat beratnya situasi yang sedang mereka hadapi. Kemudian Allah memberikan bimbingan untuk bertahan dan tetap pergi ke medan perang. Allah pun menerima tobat mereka, karena sesungguhnya Dia — Subḥānahu — Maha Penyantun lagi Maha Penyayang kepada mereka. Salah satu bentuk kasih sayang-Nya ialah Dia membimbing mereka untuk bertobat dan menerima tobat mereka.
- **9:118 (855 kar):** Sungguh Allah telah menerima tobat tiga orang — Kaʿb bin Mālik, Murārah bin Rabīʿ, dan Hilāl bin Umayyah — yang sebelumnya ditangguhkan penerimaan tobat mereka, setelah mereka tidak pergi bersama Rasulullah — ṣallallāhu ʿalaihi wa sallam — ke Tabuk; kemudian Nabi — ṣallallāhu ʿalaihi wa sallam — memerintahkan kepada para sahabat untuk menjauhi mereka, dan mereka bertiga pun didera kesedihan dan kegelisahan yang luar biasa hingga bumi yang luas ini terasa sempit bagi mereka dan dada mereka tersiksa oleh rasa kesepian yang mencekam karena dijauhi oleh semua orang. Mereka tahu bahwasanya tidak ada tempat lari dari (siksaan) Allah, melainkan kepada-Nya saja. Maka Allah memberikan belas kasih-Nya kepada mereka dengan membimbing mereka bertobat, kemudian menerima tobat mereka. Sesungguhnya Dia Maha Menerima tobat lagi Maha Penyayang bagi hamba-hamba-Nya.
- **9:119 (352 kar):** Wahai orang-orang yang beriman kepada Allah, mengikuti rasul-Nya, dan menjalankan syariat-Nya, takutlah kepada Allah dengan menjalankan perintah-perintah-Nya dan menjauhi larangan-larangan-Nya. Dan bergabunglah bersama orang-orang yang jujur dalam keimanan, ucapan, dan perbuatannya. Karena tidak ada keselamatan bagi kalian kecuali di dalam kejujuran.
- **9:120 (1044 kar):** Tidak ada hak bagi penduduk Madinah dan orang-orang Badui yang tinggal di sekitarnya untuk tidak bergabung bersama Rasulullah — ṣallallāhu ʿalaihi wa sallam — apabila beliau berangkat ke medan jihad. Tidak sepatutnya mereka menyayangi dan melindungi nyawa mereka sendiri dengan merelakan nyawa nabi — ṣallallāhu ʿalaihi wa sallam — terancam bahaya. Seharusnya mereka rela mengorbankan nyawa mereka untuk melindungi nyawa nabi. Hal itu karena setiap rasa haus, rasa letih, dan rasa lapar yang mereka rasakan di jalan Allah, setiap negeri yang mereka singgahi, yang aksi mereka itu memicu kemarahan orang-orang kafir, dan apa saja yang mereka dapatkan dari musuh, seperti keberhasilan mereka membunuh musuh atau menangkapnya, atau mengambil harta bendanya, atau kekalahan darinya, semuanya pasti dicatat oleh Allah sebagai pahala amal saleh yang diterima oleh-Nya dari mereka. Sesungguhnya Allah tidak akan menyia-nyiakan ganjaran orang-orang yang berbuat kebajikan. Dia pasti akan memberi mereka balasan yang sempurna dan bahkan memberikan tambahan.

### §5.7 Tafsir Kemenag — Shihab dan Muntakhab (D-1472) (D-15031)

Shihab total **3137 kar / 430 kata** (285 / 1118 / 880 / 164 / 690 kar; 42 / 163 / 114 / 22 / 89 kata); Muntakhab total **3141 kar / 430 kata** (286 / 1118 / 881 / 165 / 691 kar; 42 / 163 / 114 / 22 / 89 kata). Muntakhab +1 kar/ayat (titik penutup; Shihab tidak menutup kalimatnya sendiri). "( 1)" 4× di rentang ini. Rasio Shihab/R33 (bersih): 2.0357 / 3.9366 / 2.1782 / 1.5185 / 1.1165 — bagian Shihab/Muntakhab QS 9 bernada tafsir/parafrasa, bukan terjemahan kata-per-kata — lihat P1138 (lanjutan P834/P506/P498/P474/P428).

- **9:116 Shihab (285 kar):** Allahlah satu-satunya pemilik langit dan bumi serta segala yang ada di dalamnya. Dialah yang berkuasa di dalamnya untuk menghidupkan dan mematikan. Tidak ada penguasa yang dapat menjelaskan seluruh urusan dan juga tidak ada penolong yang dapat menolong dan membela kalian, selain Allah.
- **9:117 Shihab (1118 kar):** Allah telah memberikan karunia kepada Nabi-Nya dan para sahabat di kalangan Muhājirīn dan Anṣār yang benar-benar beriman, yang berjihad bersamanya di masa sulit (pada perang Tabūk). Maka Allah menguatkan dan menolong mereka dari keengganan berjihad, setelah perasaan sulit yang semakin menjadi-jadi menimpa sebagian mereka, yang membuat hati mereka hampir condong kepada keengganan untuk berjihad. Kemudian Allah mengampuni mereka atas perasaan yang timbul dalam diri mereka ini; sesungguhnya Dia sangat besar rasa kasih dan sayang-Nya kepada mereka. Catatan kaki (1): Perang Tabūk terjadi pada bulan Rajab tahun 9 Hijriyah, antara orang-orang Muslim dan Romawi; tentara Islam yang berjihad pada perang ini dinamakan “tentara sulit”, karena persiapan untuk itu dilakukan pada masa yang sulit dan pasukan tentara yang sangat sedikit. Ketika Rasulullah tiba di Tabūk, Johannes datang dan mengajukan perdamaian bersamanya dengan syarat wajib membayar jizyah; Rasulullah tinggal di Tabūk selama beberapa malam, kemudian keluar dan kembali ke Madinah. Inilah perang terakhir yang diikuti langsung oleh Rasulullah.
- **9:118 Shihab (880 kar):** Allah juga berkenan memaafkan tiga orang yang tidak turut berjihad dalam perang Tabuk yang bukan disebabkan oleh sifat munafik mereka. Perkara mereka ini ditangguhkan sampai Allah menerangkan keputusan-Nya tentang mereka. Maka pada saat pertobatan mereka benar-benar ikhlas dan penyesalan mereka sangat mendalam — sampai-sampai mereka merasakan bahwa bumi menjadi sempit bagi mereka, walaupun sebenarnya sangat luas, dan merasakan juga kesempitan jiwa akibat kesedihan yang sangat, serta mengetahui bahwa tidak ada tempat berlindung dari kemurkaan Allah kecuali dengan beristigfar kepada-Nya — pada saat itulah Allah memberi mereka petunjuk untuk bertobat. Allah pun kemudian memaafkan mereka dan memerintahkan mereka agar tetap bertobat. Sesungguhnya Allah sangat banyak menerima pertobatan orang-orang yang meminta ampunan, dan sangat besar rahmat-Nya kepada hamba-hamba-Nya.
- **9:119 Shihab (164 kar):** Wahai orang-orang yang beriman, tetaplah kalian dalam ketakwaan dan keimanan, dan jadilah kalian bersama orang-orang yang benar dalam perkataan dan perbuatan mereka.
- **9:120 Shihab (690 kar):** Tidak patut bagi penduduk Madinah dan orang-orang Arab Badui yang tinggal di sekeliling mereka untuk tidak turut berjihad bersama Rasulullah. Juga tidak layak bagi mereka untuk mementingkan diri sendiri dengan mengorbankan Rasulullah yang telah mempertaruhkan jiwanya. Karena sebenarnya mereka tidak akan merasa kehausan, kelelahan, dan kelaparan, dan juga tidak menginjakkan kaki di tempat yang membangkitkan amarah orang-orang kafir, serta tidak menerima kekalahan atau menjadi harta rampasan, melainkan telah dianggap sebagai perbuatan baik yang akan diganjar dengan sebaik-baik pahala. Sesungguhnya Allah tidak akan menghilangkan pahala orang-orang yang telah menyempurnakan perbuatannya.

**D-1472 rentang-lokal = 5/5 strong** (baru dan D-7237; terjemahan-saja; teks utuh 5/5 — mentah 5/5). Kumulatif D-1472 = REKONSILIASI KOORDINATOR.

**Kasus 9:117 (catatan kaki “( 1 )”, D-15031):** kolom Shihab/Muntakhab 9:117 = terjemahan (191 kar) + catatan kaki (1) (927/927 kar) tentang Perang Tabuk (Rajab 9 H, Muslim vs Romawi). Aturan potong R-QS7-04 diterapkan (potong sebelum “( 1 )” pertama); terjemahan 191/191 strong, teks utuh 1118/1118 strong (selisih hanya titik penutup Muntakhab).

**Pemeriksaan bleed kolom Shihab/Muntakhab (D-15039): TIDAK ADA bleed terdeteksi di rentang ini** — semua kolom sesuai dengan ayatnya masing-masing menurut isi (rasio difflib antar-ayat berdekatan ≤ 0,3).

### §5.8 Asbab nuzul: 1 kandidat TAHAN DRAF (D-15032)

**Kandidat asbab — TAHAN DRAF** (ILL ditunda atas keputusan pengguna 2026-12-08; belum terverifikasi dari sumber primer):
- **9:118:** Tiga orang Tabuk (Tahlili).

### §5.9 Qiraat dan E8 (D-15033–D-15034)

**Qiraat: 2 lokus DRAF** (D-15033).
- **9:117:** yaziighu vs taziighu (lokus 117:17 yazīghu).
- **9:118:** “dibaca dengan takhfif, yaitu an” (lokus 118:16 ʿan).
Lokus saja, TANPA tabel varian.
'qiraat' 0×, 'kiraah' 0×, 'dibaca' 2×, 'bacaan' 0×, 'membaca' 1×, 'nasakh' 0×, 'menasakh' 0× di seluruh surahquran rentang ini.

**E8 tetap TERBUKA** (D-15034): 'malaikat' 1× (Wajiz 9:120 — malaikat menuliskan amal saleh) dan 'Jibril' 0× di seluruh surahquran rentang ini.

## §6 Temuan (T1–T6)

- **T1 — Tobat Nabi, Muhajirin, Ansar dalam masa sulit Tabuk (117); tiga orang ditangguhkan akhirnya diterima tobatnya (118).** (D-15029)
- **T2 — Akar baru lokus-pertama: 2: z-y-gh (117:17), ẓ-m-ʾ (120:23).** r-ḥ-b (118:11) BUKAN baru — lokus pertama 25:20 (rentang 5); l-j-ʾ (118:18) BUKAN baru — lokus pertama 57:3 (rentang 12); ʿ-r-b (120:8) BUKAN baru — lokus pertama 90:4 (rentang 18); w-ṭ-ʾ (120:32–33) BUKAN baru — lokus pertama 37:14 (rentang 8) — semuanya koreksi koordinator K7. (D-15021)
- **T3 — ḥawlahum (120:6) N ḥ-w-l BUKAN saksi (ẓarf-makan genitif, R-QS8-06); maʿa (119:7) LOC tanpa akar BUKAN saksi.** (D-15023)
- **T4 — Qiraat 2 lokus DRAF: yaziighu/taziighu (117:17); takhfif “an” (118:16).** (D-15033)
- **T5 — E8: “malaikat” 1× di Wajiz 9:120 (malaikat menuliskan amal saleh); “Jibril” 0×. E8 tetap TERBUKA.** (D-15034)
- **T6 — Bimas gagal ke-212; Bayna 404.** (D-15007)

## §7 Qurano (D-15030)

Qurano (slug QS 9 `9-at-taubah`, terverifikasi dari isi halaman — memuat `at-taubah/ayat-{v}/`) **TERUKUR** — 200 untuk semua ayat. Ringkas Kemenag = Wajiz, hanya selisih tanda baca/spasi dan apostrof/kutip. Rasio difflib kata: **0.963 / 0.9667 / 0.9674 / 0.961 / 0.9793**; qurano 291 / 639 / 733 / 314 / 1042 kar vs Wajiz 290 / 637 / 732 / 313 / 1040 kar. Selisih:
- 9:116 (0.963): spasi sebelum koma/titik + apostrof lurus vs kurva.
- 9:117 (0.9667): spasi sebelum koma/titik + apostrof lurus vs kurva.
- 9:118 (0.9674): spasi sebelum koma/titik + apostrof lurus vs kurva.
- 9:119 (0.961): spasi sebelum koma/titik + apostrof lurus vs kurva.
- 9:120 (0.9793): spasi sebelum koma/titik + apostrof lurus vs kurva.

## §8 Paralelisme (D-1503) (D-15035)

D-1503 **tidak berubah**: strip-rub 98 grup / 773 pasangan; keep-rub 97 / 772. Semua ayat ukuran grup 1.
Frasa unik: 2-kata 1+15+17+3+33 = **69**; 3-kata 2+23+24+3+42 = **94**; total **163**. Frasa unik maksimal 4+ kata = masing-masing ayat itu sendiri. **Paralel ayat-utuh baru: TIDAK ADA di rentang ini.**

**Paralel bermakna:**
- **9:116 ↔ 2:107 / 5:40** — *inna l-laha lahu* (3 ayat).
- **9:116 ↔ 2:107 / 5:40** — *l-laha lahu mul'ku* (3 ayat).
- **9:117 ↔ 5:71 / 6:54 / 9:118** — *thumma tāba* (4 ayat).
- **9:117 ↔ 9:128 / 24:20 / 59:10** — *raūfun raḥīmun* (4 ayat).
- **9:117 ↔ 9:118** — *tāba ʿalayhim* (2 ayat).
- **9:118 ↔ 5:71 / 6:54 / 9:117** — *thumma tāba* (4 ayat).
- **9:118 ↔ 2:37 / 2:54 / 9:104** — *huwa l-tawābu* (4 ayat).
- **9:118 ↔ 2:37 / 2:54 / 9:104** — *huwa l-tawābu l-raḥīmu* (4 ayat).
- **9:120 ↔ 9:121** — *illā kutiba* (2 ayat).
- **9:120 ↔ 9:121** — *kutiba lahum* (2 ayat).
- **9:120 ↔ 9:121** — *illā kutiba lahum* (2 ayat).

Detail lengkap di `paralel-9-116-120.out`.

## §9 Penutup

### §9.1 Rekap verifikasi (D-15002–D-15040)

| D | Butir | Hasil |
|---|---|---|
| D-15002 | Teks Arab (SHA per ayat; berkas COCOK) | ✓ |
| D-15003 | NTOK | 17 / 27 / 31 / 8 / 52 = 135 |
| D-15004 | Transliterasi (bentuk QAC dipakai) | ✓ (bentuk QAC dipakai) |
| D-15005 | Waqf | 6 |
| D-15006 | Codepoint (U+06E0 ×0, R-06) | U+06E0 ×0, R-06; Tanzil tatweel ×1 |
| D-15007 | Bimas (gagal) | gagal ke-212 |
| D-15008 | Bayna (404) | 404 |
| D-15009 | Saheeh | 1492 kar |
| D-15010 | R33 | 1583 kar |
| D-15011 | Pra-2019 | 1651 kar |
| D-15012 | Rasio difflib (kata) | ✓ (kata) |
| D-15013 | Tanda akhir ayat | ✓ |
| D-15014 | §3.5 DRAF | DRAF |
| D-15015 | QC v4 | kata 5/5; strict 0/5; strip-tatweel 5/5 |
| D-15016 | AQC | strip-06ED 2/5; strip-06ED+06E2 5/5; residu TIDAK ADA |
| D-15017 | D-5839/D-6039 | 2 lokus |
| D-15018 | Batas mushaf | halaman [205, 206], rukuk [169, 170] |
| D-15019 | Morfologi | 135/135 |
| D-15020 | Akar/lema/berlema ganda | 55 akar; 60 lema |
| D-15021 | Akar baru lokus-pertama | z-y-gh, ẓ-m-ʾ (l-j-ʾ → 57:3, r-ḥ-b → 25:20, w-ṭ-ʾ → 37:14, ʿ-r-b → 90:4 — K7) |
| D-15022 | Lokus DRAF | 9 |
| D-15023 | Saksi ẓarf | 0 |
| D-15024 | Lema tanpa preseden QS 3–4 | 28 (QS 3–4); baru vs QS 3–8: 16 |
| D-15025 | Keputusan kelas | ✓ |
| D-15026 | Hitungan kelas | ✓ |
| D-15027 | Hamka TIDAK ADA | TIDAK ADA |
| D-15028 | Mishbah TIDAK ADA + F-334 | TIDAK ADA + F-334 95 |
| D-15029 | Panjang tafsir | Tahlili 9551 kar |
| D-15030 | Qurano | TERUKUR |
| D-15031 | D-1472 | 5/5 strong |
| D-15032 | Asbab (kandidat DRAF) | 1 kandidat DRAF |
| D-15033 | Qiraat (lokus DRAF) | 2 lokus DRAF |
| D-15034 | E8 tetap TERBUKA | tetap TERBUKA |
| D-15035 | D-1503 | tidak berubah |
| D-15036 | Rujukan BENAR | ✓ |
| D-15037 | Jebakan adaptasi skrip | ✓ |
| D-15038 | Geser blok Tahlili | TIDAK ADA |
| D-15039 | Bleed Shihab/Muntakhab | TIDAK ADA |
| D-15040 | Rekap serah terima | ✓ |

**Nomor D terakhir terpakai: D-15040; D-15041–D-15061 tidak terpakai (21 nomor).**

### §9.2 Pertanyaan terbuka

- **P1135 — §3.5 DRAF (Bimas): Kemenag 2019 tetap tidak dapat dibaca dari sumber primer (Bimas gagal ke-212); §3.5 memakai R33 (DRAF). Apakah status DRAF ini sudah cukup, atau ada sumber primer lain yang perlu dicoba?**
- **P1136 — Hamka QS 9 TIDAK ADA: hamka02.txt berakhir di penutup QS 4. Apakah ada sumber Hamka lain untuk QS 9, atau §5.1 tetap KOSONG?**
- **P1137 — Mishbah QS 9 TIDAK ADA: mishbah2.txt berakhir di tengah AYAT 153 QS 4. Apakah ada sumber Mishbah lain untuk QS 9, atau §5.2 tetap KOSONG?**
- **P1138 — Shihab/Muntakhab QS 9 bernada tafsir: rasio Shihab/R33-bersih rentang ini (lihat §5.7) — parafrasa/tafsir, bukan terjemahan kata-per-kata. Dicatat saja, atau D-1472 perlu ditandai berbeda untuk QS 9?**
- **P1139 — Qurano 9:116–120 selisih kecil vs Wajiz: rasio 0,9630 / 0,9667 / 0,9674 / 0,9610 / 0,9793 — seluruh selisih hanya spasi/tanda baca. Dicatat saja?**
- **P1140 — Qiraat 9:117 (yaziighu/taziighu) dan 9:118 (takhfif “an”): dicatat DRAF saja, atau dilacak ke sumber qiraat primer?**
- **P1141 — (tidak terpakai di rentang ini).**
- **P1142 — (tidak terpakai di rentang ini).**
- **Q412 — ḥawlahum 120:6 (N, ḥ-w-l, TERVALIDASI) BUKAN saksi (ẓarf-makan genitif, R-QS8-06) — dicatat saja.**
- **Q413 — maʿa 119:7 (LOC tanpa akar QAC) BUKAN saksi — dicatat saja.**
- **Q414 — Qiraat 117:17 yaziighu/taziighu dan 118:16 takhfif “an”: dicatat DRAF saja, atau dilacak ke sumber qiraat primer?**

### §9.3 Serah terima — QS 9 rentang 116–120 selesai

**Surah At-Tawbah (QS 9) rentang 116–120 selesai.** Rentang berikutnya: 9:121–125.
Hamka/Mishbah tetap KOSONG untuk QS 9; F-334 tetap 95.
Batas mushaf akhir rentang ini: halaman **206**, rukuk **170**, hizb **21**, rubʿ **82**, Juz **11**.
Slug Qurano `9-at-taubah` — 200 di rentang ini.
Saksi ẓarf bebas berikutnya: **508**. Nomor D berikutnya: **D-15062** (blok D-15002–D-15061; terakhir terpakai D-15040). Nomor P/Q berikutnya: **P1143, Q415**.
**Rekap angka:** NTOK 135 (17/27/31/8/52); karakter Arab 1006; akar baru 6 (l-j-ʾ, r-ḥ-b, w-ṭ-ʾ, z-y-gh, ʿ-r-b, ẓ-m-ʾ); lokus DRAF 9; saksi baru 0 (—); waqf 6; D-1472 5/5 strong (terjemahan-saja) dan 5/5 (teks-utuh); Bimas gagal ke-212; Qurano TERUKUR.

### §9.4 Koreksi atas dossier lalu

Tidak ada koreksi atas dossier QS 8 maupun dossier QS 7. Catatan: ʿ-r-b juga diklaim pekerja paralel 9:86–90 dan 9:96–100; lokus pertama REKONSILIASI KOORDINATOR.

Nilai awal yang dipakai (dari tugas): total lab 23.780 token (23.751 + 29 Fatihah); akar lab 855 (845 TERVALIDASI, 10 DRAF); D-1472 kumulatif terjemahan-saja 975/976, teks-utuh 278/279 (mentah 278/280); waqf total 1.717; Juz 10 s.d. 8:75 = 644; Bimas gagal kumulatif 188, lubang 926 ayat; F-334 = 95; E8 TERBUKA; D-48 KONFLIK. Semua angka kumulatif ditulis REKONSILIASI KOORDINATOR.

## Berkas kerja

- `fetch-9-116-120-web.py` / `fetch-9-116-120-web.out` — fetch QC/AQC/surahquran/qurano/Bimas/Bayna
- `fetch-9-116-120-qac.py` / `fetch-9-116-120-qac.log` — fetch QAC 135/135
- `parse-qac-9-116-120.py` / `parse-qac-9-116-120.out` — parse QAC → `morph-rows-9-116-120.json`
- `analisis-9-116-120.py` / `analisis-9-116-120.out` — analisis teks/waqf/codepoint → `morph-table-9-116-120.json`
- `analisis-tafsir-9-116-120.py` / `analisis-tafsir-9-116-120.out` — parse tafsir → `surahquran-9-116-120-parsed.json`
- `paralel-9-116-120.py` / `paralel-9-116-120.out` — paralelisme D-1503
- `d1472-ulang-9-116-120.py` / `d1472-ulang-9-116-120.out` / `d1472-ulang-9-116-120.json` — D-1472
- `qc-9-116-120/` — QC v4 (5 ayat)
- `qac-9-116-120/` — QAC mentah (135 lokus)
- `aqc-9-116.json`–`aqc-9-120.json`, `aqc-id-9-116.json`–`aqc-id-9-120.json` — AQC + pra-2019
- `surahquran-9-116.html`–`surahquran-9-120.html` — surahquran mentah
- `qurano-9-116.html`–`qurano-9-120.html` — Qurano mentah
- `bayna-9-116-120.html`, `bimas-9-116-120-webapi-verses.json`, `bimas-9-116-120-webapi-quran.json`, `bimas-9-116-120-attempt.json`, `bimas-site-9-116-120.html` — bukti Bimas/Bayna
- `morph-rows-9-116-120.json` (tanpa tambalan), `morph-table-9-116-120.json`, `surahquran-9-116-120-parsed.json`
- `prompt-crosscheck-gemini-9-116-120.md`, `prompt-crosscheck-openclaw-9-116-120.md` — prompt crosscheck (DITULIS saja, BELUM DIKIRIM)
