# Dossier QS 9 At-Tawbah 9:106–110

**Rentang:** 9:106–110 (5 ayat, Juz 11) · **Juz:** 11 · **Surah:** At-Tawbah (9)
**Tanggal kerja:** 8–9 Desember 2026 · **Status:** SELESAI (dossier) — crosscheck BELUM DIKIRIM

## §1 Pendahuluan

Rentang ini berisi kisah tiga orang yang ditangguhkan tobatnya dan Masjid Dirar: ayat 106 (tiga orang — Kaʿb bin Malik, Murarah bin Rabiʿ, Hilal bin Umayyah — ditangguhkan keputusannya: mungkin diazab, mungkin diterima tobatnya), 107 (orang-orang munafik mendirikan masjid untuk memudaratkan, menguatkan kekafiran, memecah belah mukmin, dan menjadi pos pantau bagi yang memerangi Allah dan Rasul-Nya — mereka bersumpah hanya menghendaki kebaikan, padahal berdusta), 108 (larangan salat di masjid itu selama-lamanya; masjid yang didirikan atas dasar takwa sejak hari pertama — Quba/Nabi — lebih berhak, di dalamnya ada orang-orang yang suka bersuci), 109 (perumpamaan: bangunan atas takwa vs bangunan di tepi jurang yang runtuh bersama pembangunnya ke neraka Jahanam), 110 (bangunan itu senantiasa menjadi pangkal keraguan dalam hati mereka sampai hati mereka tercabik-cabik).

**Ringkasan angka rentang ini:**

| Ukuran | Nilai |
|---|---|
| Token (NTOK) | 12 / 24 / 23 / 27 / 15 = **101** |
| Karakter Arab (Tanzil) | 105 / 221 / 168 / 192 / 113 = **799** |
| Akar berbeda | 47 (51 lema; 4 akar berlema ganda: b-n-y, h-w-r, q-w-m, ṭ-h-r) |
| Akar BARU | **4 — h-w-r, j-r-f, r-ṣ-d, ʾ-s-s** |
| Total akar lab | **REKONSILIASI KOORDINATOR** (+4 bila diterima) |
| Lokus DRAF | **10** (n-w-r 1×, ʾ-l-h 8×, ʾ-w-l 1×) |
| Saksi ẓarf BARU | **2 — saksi 499, saksi 500**; 499–501 dialokasikan, 1 tidak terpakai |
| Waqf | 8 (ۖ ×1, ۗ ×3, ۚ ×4); tanpa ۞ = 8, dengan ۞ = 8 (۞ 0); kumulatif total **REKONSILIASI KOORDINATOR** |
| Mushaf | halaman **[203, 204]**; rukuk **168**; hizb **21**, rubʿ **81**, juz **11** |
| F-334 | **95** (tetap; TIDAK TERUKUR untuk rentang ini — bukan +0) |
| D-1472 | rentang-lokal **5/5 strong** (terjemahan-saja) dan teks utuh **5/5**; kumulatif **REKONSILIASI KOORDINATOR** |
| D-1503 | **tidak berubah** (98/773, 97/772); paralel ayat-utuh baru: **TIDAK ADA** di rentang ini |
| Bimas | **gagal ke-210**; lubang **1036 ayat** (REKONSILIASI KOORDINATOR) |
| Bayna.co | MATI (404; md5 `00514ea2a0a6142db3d54b21966fa355`) |
| Nomor D | **D-14882–D-14920** (39 butir); D-14921–D-14941 tidak terpakai (21 nomor) |

## §2 Metode

Sama seperti rentang lalu (dossier 8:1–5), dengan penekanan:

- **Teks Arab HANYA dari** `hidden_files/tanzil/quran-uthmani-txt2.txt`, diverifikasi SHA-256 byte-per-byte per ayat; salinan warisan tidak dipercaya, tidak ada transkripsi tangan. Berkas Tanzil SHA-256: `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (COCOK). **§3.1 disalin programatis dari Tanzil** (digest dibangkitkan skrip, lalu diverifikasi byte-per-byte — pelajaran QS 7: 34 sel Arab ketikan tangan harus diperbaiki koordinator).
- **NTOK dihitung sendiri dari Tanzil dan disilang QC v4 SEBELUM fetch QAC; token waqf BUKAN kata; QS 9 TIDAK ADA basmalah** (baris Tanzil 9:1 dimulai *barāʾah*) — tidak ada pengurang basmalah; NTOK 12/24/23/27/15 = 101. QAC Leeds `wordmorphology.jsp` per lokus (101/101, bad = []), mentah disimpan di `qac-9-106-110/`, diparse ke `morph-rows-9-106-110.json`. Parser QAC menangani akar kuadriliteral — di rentang ini 0 lokus kuadriliteral, tetapi cabang parser tetap ada.
- **Terjemahan:** Kemenag 2019 + Saheeh International. Bimas dibaca langsung dan bukti gagalnya disimpan (403 terus). Quran.com resource 33 (R33) adalah redaksi ketiga, bukan Bimas 2019 — §3.5 diberi label DRAF. Transliterasi SKB 1987 (gabungan kata QAC, D-12925; tidak ada selisih skrip-vs-QAC yang dihitung terpisah untuk QS 9 — transliterasi ADALAH bentuk QAC).
- **Tafsir** Hamka/Quraish Shihab/Kemenag diringkas dengan kata sendiri; uraian tafsir kosong TIDAK diisi dari tafsir lain. Status TERVALIDASI/DRAF per akar. Saksi ẓarf per-lokus (kriteria R-QS8-06, diputuskan pengguna: lokus ẓarf berakar TERVALIDASI kelas LOC/T + N-temporal → saksi; T murni fungsi tanpa akar → BUKAN saksi; DRAF-bentuk → bukan; N-kelas ẓarf-makan yang berfungsi genitif → BUKAN saksi). Asbab TAHAN DRAF bila belum terverifikasi dari sumber primer (ILL ditunda atas keputusan pengguna 2026-12-08). Qiraat selain Hafs DRAF tanpa tabel varian (pola grep mencakup “membaca” selain “dibaca”). Akar baru diverifikasi 0-hit pola eksak `| akar |` (string count, BUKAN regex — jebakan ṣ/ṭ QS 7) atas seluruh berkas .md di hidden_files (KECUALI `dossier-al-taubah-9-*.md` yang ditulis paralel oleh pekerja lain) DAN dicek vs `morph-table-*.json` rentang lain (kunci `akar`) DAN `morph-rows-3-*.json` (kunci `root` — perbaikan bug warisan `roots_in_jsons`).
- **F-334** metode TERKUNCI (sensitif-tanda-baca, atas blok Mishbah UTUH termasuk terjemahan dan komentar — jangan hitung ulang rentang lalu). Tidak ada blok Mishbah untuk rentang ini, sehingga F-334 tidak dapat diukur; dicatat “tidak terukur”, BUKAN +0. **Normalisasi AQC** U+0621→U+0654 hanya per-lokus, tidak pernah global (D-5839/D-6039). Prosedur strip AQC: strip U+06ED + U+06E2; difflib autojunk=False.
- **D-1472 normalizer DIPERLUAS (putusan koordinator D-7482, 2026-12-02):** kupas apostrof/tanda kutip AWAL (`'`, `‘`, `"`, `“`) di samping koma penutup (D-7237) — berlaku ke depan; normalizer juga menyatukan `'` lurus → `’` kurva dan mengupas `“”"` di mana saja. D-1472 diukur atas teks Shihab/Muntakhab surahquran APA ADANYA dan atas bagian terjemahan saja (putusan D-7540) — di rentang ini "( 1)" 4× (9:107: sh=2, mu=2); teks utuh dipotong sebelum "( 1)" pertama (R-QS7-04); lihat `d1472-ulang-9-106-110.py`.
- **Jebakan adaptasi skrip (T5/D-8663, rentang 6:26–30; T13/D-8727, rentang 6:31–35; T11, rentang 6:161–165; T11, rentang 7:1–5; T11, rentang 8:1–5):** (a) skrip QS 8 yang diadaptasi semula masih membaca `surahquran-8-{a}.html` / `qurano-8-{a}.html` — pola nama itu TIDAK tercakup penggantian string; (b) dict NTOK hardcoded — pola dengan spasi itu TIDAK tercakup penggantian string, sehingga run mati KeyError; (c) tuple tag Mishbah / daftar uji ukuran grup D-1503 / nilai dict NTOK di badan skrip — ketiganya tidak tercakup penggantian string bila hanya kunci yang diganti. **Diperiksa di rentang ini:** adaptasi dilakukan dengan transformasi Python eksplisit (bukan sed buta) + grep verifikasi `surahquran-8|qurano-8|aqc-8|qac-8|qc-8|QS 8|Surah 8` = 0 sisa di skrip baru; NTOK ditulis baru (bukan hasil sed). Dua bug generator tertangkap di rentang ini: (i) `.format()` atas templat berisi `{http_code}` melempar KeyError sesudah `open('w')` memotong berkas (berkas 0-byte) — diperbaiki dengan `.replace()` placeholder; (ii) `{{v}}`/`{{i}}` ganda lolos ke skrip hasil (nama berkas literal `{v}`) — diperbaiki dan skrip dibangkitkan ulang. QC-words sempat salah hitung (memakai `text_uthmani` yang None pada objek kata + menyertakan penanda `end`) — diperbaiki ke `char_type_name=='word'`. Lihat T-jebakan di §6.
- **Angka kumulatif:** rentang QS 9 lain berjalan paralel, sehingga total lab, total akar lab, D-1472 kumulatif, waqf kumulatif, dan Juz 11 TIDAK dapat diketahui dari rentang ini saja — semuanya ditulis **REKONSILIASI KOORDINATOR** dan hanya angka rentang-lokal yang dilaporkan. Keadaan berjalan sebelum QS 9 (untuk referensi, dari tugas): total lab 23.780 token (23.751 + 29 Fatihah); akar lab 855 (845 TERVALIDASI, 10 DRAF); D-1472 kumulatif terjemahan-saja 975/976, teks-utuh 278/279 (mentah 278/280); waqf total 1.717; Juz 10 s.d. 8:75 = 644; Bimas gagal kumulatif 188, lubang 926 ayat; F-334 = 95; E8 TERBUKA; D-48 KONFLIK. **Turunan rentang-lokal untuk koordinator (bukan klaim kumulatif):** +101 token; +4 akar baru (h-w-r, j-r-f, r-ṣ-d, ʾ-s-s); D-1472 lokal 5/5 (→ 980/981 terjemahan-saja bila diterima); waqf +8 (→ 1725 bila diterima).
- Perintah verifikasi exit-code-safe (`grep -c ... || true`, `diff ... || true` bila perbedaan diharapkan); nilai dari hitungan/output, bukan exit code.

## §3 Teks dan terjemahan

### §3.1 Teks Arab (Tanzil) dan transliterasi (D-14882–D-14884)

| Ayat | Arab (Tanzil, UTF-8) |
|---|---|
| 9:106 | وَءَاخَرُونَ مُرْجَوْنَ لِأَمْرِ ٱللَّهِ إِمَّا يُعَذِّبُهُمْ وَإِمَّا يَتُوبُ عَلَيْهِمْ ۗ وَٱللَّهُ عَلِيمٌ حَكِيمٌ |
| 9:107 | وَٱلَّذِينَ ٱتَّخَذُوا۟ مَسْجِدًا ضِرَارًا وَكُفْرًا وَتَفْرِيقًۢا بَيْنَ ٱلْمُؤْمِنِينَ وَإِرْصَادًا لِّمَنْ حَارَبَ ٱللَّهَ وَرَسُولَهُۥ مِن قَبْلُ ۚ وَلَيَحْلِفُنَّ إِنْ أَرَدْنَآ إِلَّا ٱلْحُسْنَىٰ ۖ وَٱللَّهُ يَشْهَدُ إِنَّهُمْ لَكَٰذِبُونَ |
| 9:108 | لَا تَقُمْ فِيهِ أَبَدًا ۚ لَّمَسْجِدٌ أُسِّسَ عَلَى ٱلتَّقْوَىٰ مِنْ أَوَّلِ يَوْمٍ أَحَقُّ أَن تَقُومَ فِيهِ ۚ فِيهِ رِجَالٌ يُحِبُّونَ أَن يَتَطَهَّرُوا۟ ۚ وَٱللَّهُ يُحِبُّ ٱلْمُطَّهِّرِينَ |
| 9:109 | أَفَمَنْ أَسَّسَ بُنْيَٰنَهُۥ عَلَىٰ تَقْوَىٰ مِنَ ٱللَّهِ وَرِضْوَٰنٍ خَيْرٌ أَم مَّنْ أَسَّسَ بُنْيَٰنَهُۥ عَلَىٰ شَفَا جُرُفٍ هَارٍ فَٱنْهَارَ بِهِۦ فِى نَارِ جَهَنَّمَ ۗ وَٱللَّهُ لَا يَهْدِى ٱلْقَوْمَ ٱلظَّٰلِمِينَ |
| 9:110 | لَا يَزَالُ بُنْيَٰنُهُمُ ٱلَّذِى بَنَوْا۟ رِيبَةً فِى قُلُوبِهِمْ إِلَّآ أَن تَقَطَّعَ قُلُوبُهُمْ ۗ وَٱللَّهُ عَلِيمٌ حَكِيمٌ |

SHA-256 per ayat (dari berkas Tanzil, hex penuh — D-14882):
- 9:106 `7efc4199d939fbf5dc437e25a92cef0d035c0528ad5adc2e091268966cdd5427`
- 9:107 `cdadb0b2ef3c32ee064331ce42c97aee39ceec304fdd6bf4f4aa5c244ac3253d`
- 9:108 `ae587b3a151b29eba8e51b040130cf8aaf605ab45102ce5b6152a27290e85d26`
- 9:109 `55511ad945880e9e787c882179e24a580575daa4c00a89772558fea4aa6d7929`
- 9:110 `c19f227e7aa90c59f90182e220deeff664ba09110f3b0fba8028522df1486dd7`

NTOK: 9:106 = 12 / 9:107 = 24 / 9:108 = 23 / 9:109 = 27 / 9:110 = 15 — **total 101** (D-14883; QS 9 TIDAK ADA basmalah — tidak ada pengurang; token waqf bukan kata).
Karakter Arab (Tanzil): 9:106 = 105 / 9:107 = 221 / 9:108 = 168 / 9:109 = 192 / 9:110 = 113 — **total 799**.
Surah 9 s.d. 9:110, Juz 11 s.d. 9:110, dan total lab = **REKONSILIASI KOORDINATOR**.

**Transliterasi (SKB 1987; bentuk token QAC dipakai — D-14884):**
- 9:106: *waākharūna mur'jawna li-amri l-lahi immā yuʿadhibuhum wa-immā yatūbu ʿalayhim wal-lahu ʿalīmun ḥakīmun*
- 9:107: *wa-alladhīna ittakhadhū masjidan ḍirāran wakuf'ran watafrīqan bayna l-mu'minīna wa-ir'ṣādan liman ḥāraba l-laha warasūlahu min qablu walayaḥlifunna in aradnā illā l-ḥus'nā wal-lahu yashhadu innahum lakādhibūna*
- 9:108: *lā taqum fīhi abadan lamasjidun ussisa ʿalā l-taqwā min awwali yawmin aḥaqqu an taqūma fīhi fīhi rijālun yuḥibbūna an yataṭahharū wal-lahu yuḥibbu l-muṭahirīna*
- 9:109: *afaman assasa bun'yānahu ʿalā taqwā mina l-lahi wariḍ'wānin khayrun am man assasa bun'yānahu ʿalā shafā jurufin hārin fa-in'hāra bihi fī nāri jahannama wal-lahu lā yahdī l-qawma l-ẓālimīna*
- 9:110: *lā yazālu bun'yānuhumu alladhī banaw rībatan fī qulūbihim illā an taqaṭṭaʿa qulūbuhum wal-lahu ʿalīmun ḥakīmun*

**Waqf (D-14885):** 8 — ۖ ×1, ۗ ×3, ۚ ×4.
- 9:106: ۗ ×1.
- 9:107: ۖ ×1, ۚ ×1.
- 9:108: ۚ ×3.
- 9:109: ۗ ×1.
- 9:110: ۗ ×1.
Total waqf kumulatif = REKONSILIASI KOORDINATOR. Tanpa ۞ = 8; dengan ۞ = 8 (۞ 0 di rentang ini).

**Codepoint total rentang ini (D-14886):** syaddah 35, dagger-alif 11, waslah 18, maddah 2, sukun 43, U+06DF 3, fathatan 7, dammatan 7, kasratan 4, U+06E2 1, U+06E5 3, U+06E6 1, U+0621 1. **U+06E0 (dagger alif, R-06): 0** — tidak ada lokus U+06E0 di rentang ini (sudah masuk daftar CPS skrip analisis; hitungan 0 terverifikasi, bukan terlewat). U+06ED / U+06E2 / U+06E7 = 0 di Tanzil.
- 9:106: syaddah 5, waslah 2, sukun 6, dammatan 2, U+0621 1.
- 9:107: syaddah 8, dagger-alif 2, waslah 6, maddah 1, sukun 16, U+06DF 1, fathatan 5, U+06E2 1, U+06E5 1.
- 9:108: syaddah 11, dagger-alif 1, waslah 3, sukun 6, U+06DF 1, fathatan 1, dammatan 2, kasratan 1.
- 9:109: syaddah 7, dagger-alif 7, waslah 5, sukun 11, dammatan 1, kasratan 3, U+06E5 2, U+06E6 1.
- 9:110: syaddah 4, dagger-alif 1, waslah 2, maddah 1, sukun 4, U+06DF 1, fathatan 1, dammatan 2.
Codepoint baru vs Surah 2: **[] (tidak ada)**. Rincian per kata: lihat `analisis-9-106-110.out` ("codepoint per kata").

### §3.2 Bimas (D-14887)

| Ukuran | Nilai |
|---|---|
| Bimas web-api verses (`/api/verses/9/1`) | 403, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — IDENTIK dengan rentang lalu |
| Bimas web-api quran (`/api/quran/9/1`) | 403, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — IDENTIK |
| Bimas attempt/site | 200, 4999 byte, md5 `1caa43f0912bba57f94bc772dec7c13a` — IDENTIK dengan rentang lalu |

**Bimas gagal ke-210**; **lubang 1036 ayat** (REKONSILIASI KOORDINATOR). Terjemahan Kemenag 2019 tetap TIDAK dapat dibaca dari sumber primer; §3.5 memakai R33 (DRAF).

### §3.3 Bayna.co (D-14888)

Bayna.co MATI: 404, 5417 byte, md5 `00514ea2a0a6142db3d54b21966fa355` — sama di semua rentang QS 9 (bukti `bayna-9-106-110.html`).

### §3.4 Saheeh International (D-14889)

Mentah 152 / 316 / 255 / 309 / 167 = **1199 kar**; bersih sesudah strip `<sup>` sama **1170 kar**; `<sup>` 1.
- 9:106: "And [there are] others deferred until the command of Allāh - whether He will punish them or whether He will forgive them. And Allāh is Knowing and Wise."
- 9:107: "And [there are] those [hypocrites] who took for themselves a mosque for causing harm and disbelief and division among the believers and as a station for whoever had warred against Allāh and His Messenger before. And they will surely swear, "We intended only the best." And Allāh testifies that indeed they are liars."
- 9:108: "Do not stand [for prayer] within it - ever. A mosque founded on righteousness from the first day<sup foot_note=196425>1</sup> is more worthy for you to stand in. Within it are men who love to purify themselves; and Allāh loves those who purify themselves."
- 9:109: "Then is one who laid the foundation of his building on righteousness [with fear] from Allāh and [seeking] His approval better or one who laid the foundation of his building on the edge of a bank about to collapse, so it collapsed with him into the fire of Hell? And Allāh does not guide the wrongdoing people."
- 9:110: "Their building which they built will not cease to be a [cause of] skepticism in their hearts until their hearts are cut [i.e., stopped]. And Allāh is Knowing and Wise."

### §3.5 Terjemahan Kemenag 2019 (DRAF — Bimas tidak dapat dibaca) (D-14890–D-14894)

Karena Bimas gagal, teks di bawah ini adalah Quran.com resource 33 (R33) — redaksi ketiga, BUKAN Kemenag 2019 primer. **Status: DRAF** (P1119).

**R33 (tr33):** mentah 196 / 464 / 289 / 333 / 186 = **1468 kar**; bersih sama **1410 kar** (`<sup>` 2) (D-14890).
- 9:106: "Dan ada (pula) orang-orang lain yang ditangguhkan sampai ada keputusan Allah; mungkin Allah akan mengazab mereka dan mungkin Allah akan menerima tobat mereka. Allah Maha Mengetahui, Mahabijaksana."
- 9:107: "Dan (di antara orang-orang munafik itu) ada yang mendirikan masjid untuk menimbulkan bencana (pada orang-orang yang beriman), untuk kekafiran dan untuk memecah belah di antara orang-orang yang beriman, serta untuk menunggu kedatangan orang-orang yang telah memerangi Allah dan Rasul-Nya sejak dahulu.<sup foot_note=135329>1</sup> Mereka dengan pasti bersumpah, "Kami hanya menghendaki kebaikan." Dan Allah menjadi saksi bahwa mereka itu pendusta (dalam sumpahnya)."
- 9:108: "Janganlah engkau melaksanakan salat dalam masjid itu selama-lamanya. Sungguh, masjid yang didirikan atas dasar takwa, sejak hari pertama adalah lebih pantas engkau melaksanakan salat di dalamnya. Di sana ada orang-orang yang ingin membersihkan diri. Allah menyukai orang-orang yang bersih."
- 9:109: "Maka apakah orang-orang yang mendirikan bangunan (masjid) atas dasar takwa kepada Allah dan keridaan(-Nya) itu lebih baik, ataukah orang-orang yang mendirikan bangunannya di tepi jurang yang runtuh, lalu (bangunan) itu roboh bersama-sama dengan dia ke dalam neraka Jahanam? Allah tidak memberi petunjuk kepada orang-orang yang zalim."
- 9:110: "Bangunan yang mereka dirikan itu senantiasa menjadi penyebab keraguan dalam hati mereka, sampai hati mereka hancur.<sup foot_note=135330>1</sup> Dan Allah Maha Mengetahui, Mahabijaksana."

**Pra-2019 (AQC id.indonesian):** 212 / 457 / 317 / 337 / 186 = **1509 kar** (D-14891).
- 9:106: "Dan ada (pula) orang-orang lain yang ditangguhkan sampai ada keputusan Allah; adakalanya Allah akan mengazab mereka dan adakalanya Allah akan menerima taubat mereka. Dan Allah Maha Mengetahui lagi Maha Bijaksana."
- 9:107: "Dan (di antara orang-orang munafik itu) ada orang-orang yang mendirikan masjid untuk menimbulkan kemudharatan (pada orang-orang mukmin), untuk kekafiran dan untuk memecah belah antara orang-orang mukmin serta menunggu kedatangan orang-orang yang telah memerangi Allah dan Rasul-Nya sejak dahulu. Mereka Sesungguhnya bersumpah: "Kami tidak menghendaki selain kebaikan". Dan Allah menjadi saksi bahwa sesungguhnya mereka itu adalah pendusta (dalam sumpahnya)."
- 9:108: "Janganlah kamu bersembahyang dalam mesjid itu selama-lamanya. Sesungguhnya mesjid yang didirikan atas dasar takwa (mesjid Quba), sejak hari pertama adalah lebih patut kamu sholat di dalamnya. Di dalamnya mesjid itu ada orang-orang yang ingin membersihkan diri. Dan sesungguhnya Allah menyukai orang-orang yang bersih."
- 9:109: "Maka apakah orang-orang yang mendirikan mesjidnya di atas dasar takwa kepada Allah dan keridhaan-(Nya) itu yang baik, ataukah orang-orang yang mendirikan bangunannya di tepi jurang yang runtuh, lalu bangunannya itu jatuh bersama-sama dengan dia ke dalam neraka Jahannam. Dan Allah tidak memberikan petunjuk kepada orang-orang yang zalim."
- 9:110: "Bangunan-bangunan yang mereka dirikan itu senantiasa menjadi pangkal keraguan dalam hati mereka, kecuali bila hati mereka itu telah hancur. Dan Allah Maha Mengetahui lagi Maha Bijaksana."

**Rasio difflib R33-bersih vs pra-2019 (kata, autojunk=False):** 0.7719 / 0.8034 / 0.6585 / 0.8172 / 0.6809 (D-14892). Metode: `difflib.SequenceMatcher(None, r33_bersih.split(), pra.split(), autojunk=False).ratio()` atas kata — CATATAN: dossier QS 8/9 awal memakai rasio karakter; angka di sini adalah rasio kata dan TIDAK dapat dibandingkan langsung dengan rasio karakter dossier 8:1–5.
**Tanda akhir ayat (6 karakter terakhir):** 9:106 `ksana.` vs `ksana.` / 9:107 `hnya).` vs `hnya).` / 9:108 `ersih.` vs `ersih.` / 9:109 `zalim.` vs `zalim.` / 9:110 `ksana.` vs `ksana.` (D-14893).

Perbedaan pokok R33 vs pra-2019 per ayat:
- 9:106: R33 “mungkin” vs pra “adakalanya”; R33 “mungkin” vs pra “adakalanya”; R33 “tobat” vs pra “taubat”; R33 (tidak ada) vs pra “Dan”; R33 “Mengetahui, Mahabijaksana.” vs pra “Mengetahui lagi Maha Bijaksana.”.
- 9:107: R33 (tidak ada) vs pra “orang-orang”; R33 “bencana” vs pra “kemudharatan”; R33 “yang beriman),” vs pra “mukmin),”; R33 “di” vs pra (tidak ada); R33 “yang beriman,” vs pra “mukmin”.
- 9:108: R33 “engkau melaksanakan salat” vs pra “kamu bersembahyang”; R33 “masjid” vs pra “mesjid”; R33 “Sungguh, masjid” vs pra “Sesungguhnya mesjid”; R33 “takwa,” vs pra “takwa (mesjid Quba),”; R33 “pantas engkau melaksanakan salat” vs pra “patut kamu sholat”.
- 9:109: R33 “bangunan (masjid)” vs pra “mesjidnya di”; R33 “keridaan(-Nya)” vs pra “keridhaan-(Nya)”; R33 “lebih” vs pra “yang”; R33 “(bangunan)” vs pra “bangunannya”; R33 “roboh” vs pra “jatuh”.
- 9:110: R33 “Bangunan” vs pra “Bangunan-bangunan”; R33 “penyebab” vs pra “pangkal”; R33 “sampai” vs pra “kecuali bila”; R33 “hancur.<sup foot_note=135330>1</sup>” vs pra “itu telah hancur.”; R33 “Mengetahui, Mahabijaksana.” vs pra “Mengetahui lagi Maha Bijaksana.”.

### §3.6 QC v4 dan AQC (D-14895–D-14898)

**QC v4 (D-14895):** kata murni COCOK 5/5; strict 2/5; **5/5 sesudah strip tatweel**. Tatweel QC total 5 vs Tanzil 0.
- 9:106: QC tatweel=0 TNZ tatweel=0 strict=True strip-tatweel=True.
- 9:107: QC tatweel=1 TNZ tatweel=0 strict=False strip-tatweel=True; kata 24 *لَكَـٰذِبُونَ*.
- 9:108: QC tatweel=0 TNZ tatweel=0 strict=True strip-tatweel=True.
- 9:109: QC tatweel=3 TNZ tatweel=0 strict=False strip-tatweel=True; kata 3 *بُنْيَـٰنَهُۥ*, 13 *بُنْيَـٰنَهُۥ*, 27 *ٱلظَّـٰلِمِينَ*.
- 9:110: QC tatweel=1 TNZ tatweel=0 strict=False strip-tatweel=True; kata 3 *بُنْيَـٰنُهُمُ*.

**AQC (D-14896):** U+06ED **8 vs 0**; U+06E2 **2 vs 1**; U+06E6 1 vs 1; tatweel 0 vs 0; U+0621 **1 vs 1**; U+0654 0 vs 0; U+06DF 3 vs 3; **U+06E0 0 vs 0**. Strip-06ED **4/5**; strip-06ED+06E2 **5/5**; +tatweel 5/5; normBOTH 5/5. **Residu pasca-strip: TIDAK ADA**.
- 9:106: AQC strip-06ED=True strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=1 06E2=0 0621=1 tat=0 0654=0 | TNZ 06ED=0 06E2=0 0621=1 tat=0 0654=0 06E6=0).
- 9:107: AQC strip-06ED=True strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=4 06E2=1 0621=0 tat=0 0654=0 | TNZ 06ED=0 06E2=1 0621=0 tat=0 0654=0 06E6=0).
- 9:108: AQC strip-06ED=True strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=2 06E2=0 0621=0 tat=0 0654=0 | TNZ 06ED=0 06E2=0 0621=0 tat=0 0654=0 06E6=0).
- 9:109: AQC strip-06ED=False strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=0 06E2=1 0621=0 tat=0 0654=0 | TNZ 06ED=0 06E2=0 0621=0 tat=0 0654=0 06E6=1).
- 9:110: AQC strip-06ED=True strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=1 06E2=0 0621=0 tat=0 0654=0 | TNZ 06ED=0 06E2=0 0621=0 tat=0 0654=0 06E6=0).

**D-5839/D-6039 HIDUP di 1 lokus (D-14897):** normalisasi satu-arah U+0621→U+0654 atas AQC saja akan MERUSAK lokus ini, karena kedua sumber sepakat memakai U+0621: 9:106 kata 1 *waākharūna*.

**Batas mushaf (D-14898):** QC + AQC sepakat 5/5 — 9:106: halaman 203, ruku 168, hizb 21, rubʿ 81, juz 11; 9:107: halaman 204, ruku 168, hizb 21, rubʿ 81, juz 11; 9:108: halaman 204, ruku 168, hizb 21, rubʿ 81, juz 11; 9:109: halaman 204, ruku 168, hizb 21, rubʿ 81, juz 11; 9:110: halaman 204, ruku 168, hizb 21, rubʿ 81, juz 11.

## §4 Morfologi (QAC Leeds)

### §4.1 Ringkasan morfologi (D-14899–D-14900)

**101/101 kata dimorfologi; mismatch kata-vs-tokenline []; mismatch fungsi-vs-akar [].**
- 9:106: berkonten 9 (T7 D2), fungsi 3.
- 9:107: berkonten 18 (T16 D2), fungsi 6.
- 9:108: berkonten 15 (T13 D2), fungsi 8.
- 9:109: berkonten 17 (T14 D3), fungsi 10.
- 9:110: berkonten 10 (T9 D1), fungsi 5.
**Total: 69 berkonten (59 T + 10 D) + 32 fungsi = 101.**

**47 akar berbeda; 51 lema; 4 akar berlema ganda:** b-n-y (banā, bun'yān), h-w-r (hāʾir, inhāra), q-w-m (qawm, qāma), ṭ-h-r (muṭahhir, taṭahhara).

Kelas berkonten: ADJ 3, LOC 1, N 36, PN 8, T 1, V 20. Kelas fungsi: ACC 1, COND 1, CONJ 3, EXL 1, INTG 1, NEG 3, P 14, PN 1, REL 2, RES 2, SUB 3.

### §4.2 Akar baru lokus-pertama: 3 (D-14901)

**Akar BARU lokus-pertama: 3 — **h-w-r** (109:17 *hārin*, lema *hāʾir*, kelas N, TERVALIDASI), **j-r-f** (109:16 *jurufin*, lema *juruf*, kelas N, TERVALIDASI), **ʾ-s-s** (108:6 *ussisa*, lema *assasa*, kelas V, TERVALIDASI).** (r-ṣ-d 107:9 *wa-ir'ṣādan* BUKAN baru — lokus pertama 5:14, rentang 1; koreksi koordinator K7.) Verifikasi 3 lapis:
- 0-hit pola eksak `| h-w-r |`, `| j-r-f |`, `| r-ṣ-d |`, `| ʾ-s-s |` atas berkas .md di hidden_files (string count, bukan regex — bebas jebakan ṣ/ṭ QS 7; KECUALI `dossier-al-taubah-9-*.md` yang ditulis paralel oleh pekerja lain).
- TIDAK ADA di `morph-table-*.json` rentang lain (cek silang atas seluruh JSON morfologi QS 3–8, kunci `akar`; total 857 akar berbeda di sana).
- TIDAK ADA di `morph-rows-3-*.json` (kunci `root`, 465 akar berbeda; juga dicek vs `morph-rows-4..8`, 854 akar — 0 hit).
- **h-w-r**: 9:109:17 *hārin* (lema hāʾir, N, TERVALIDASI), 9:109:18 *fa-in'hāra* (lema inhāra, V, TERVALIDASI).
- **j-r-f**: 9:109:16 *jurufin* (lema juruf, N, TERVALIDASI).
- **r-ṣ-d**: 9:107:9 *wa-ir'ṣādan* (lema irṣād, N, TERVALIDASI) — lokus kedua di QS 9 (lokus pertama 5:14).
- **ʾ-s-s**: 9:108:6 *ussisa* (lema assasa, V, TERVALIDASI), 9:109:2 *assasa* (lema assasa, V, TERVALIDASI), 9:109:12 *assasa* (lema assasa, V, TERVALIDASI).
- Total akar lab menjadi REKONSILIASI KOORDINATOR (total akhir QS 9: 890 — lihat rekonsiliasi-qs9.md §1; koreksi K7: +3 lokus-pertama di rentang ini, bukan +4).

### §4.3 Lokus DRAF (D-14902)

**Lokus DRAF: 10.**
- 106:4 *l-lahi* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 106:10 *wal-lahu* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 107:12 *l-laha* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 107:21 *wal-lahu* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 108:10 *awwali* (ʾ-w-l, N, lema awwal) — DRAF.
- 108:21 *wal-lahu* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 109:7 *l-lahi* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 109:21 *nāri* (n-w-r, N, lema nār) — DRAF.
- 109:23 *wal-lahu* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 110:13 *wal-lahu* (ʾ-l-h, PN, lema Allāh) — DRAF.
59 lokus berkonten lainnya TERVALIDASI.

### §4.4 Saksi ẓarf (D-14903)

**Saksi ẓarf BARU: 2 — saksi 499 (107:7 *bayna*), saksi 500 (107:15 *qablu*).**
- **Saksi 499** — 9:107:7 *bayna*, lema *bayna*, akar b-y-n TERVALIDASI, kelas LOC.
- **Saksi 500** — 9:107:15 *qablu*, lema *qabl*, akar q-b-l TERVALIDASI, kelas N-temporal.
**Bukan saksi:** 108:4 *abadan* = T (lema *abad*, TERVALIDASI) — T berkonten BUKAN saksi (D-7525); 108:11 *yawmin* = N (lema *yawm*, TERVALIDASI) — kelas N-temporal, KANDIDAT saksi, TIDAK dinomori (lihat Q407). DIPUTUSKAN pengguna 2026-12-08 (R-QS9-02): *abadan* TOLAK penomoran (butir 1, pertahankan D-7525); *yawmin* N TOLAK penomoran (butir 3; 501 tetap tak dipakai).
Saksi 499–501 dialokasikan; 1 tidak terpakai; bebas berikutnya 502.

### §4.5 Lema tanpa preseden di tabel morfologi QS 3–4 (D-14904)

**23 lema tanpa preseden di tabel morfologi QS 3–4:** assasa, awwal, aḥaqq, banā, bun'yān, hāʾir, inhāra, irṣād, juruf, kādhib, masjid, mur'jā, muṭahhir, riḍwān, rībah, shafā, tafrīq, taqaṭṭaʿa, taqwā, taṭahhara, zāla, ḍirār, ḥāraba.
Sudah ada di QS 5–8 (0): —. **Benar-benar baru vs QS 3–8 (13):** assasa, banā, bun'yān, hāʾir, inhāra, irṣād, juruf, mur'jā, muṭahhir, rībah, shafā, tafrīq, ḍirār.

### §4.6 Keputusan kelas (D-14905)

- 106:1 *waākharūna* ākhar N (OV-manual TERVALIDASI (mayoritas akar-lema DRAF — OV menang)); 106:2 *mur'jawna* mur'jā N; 106:3 *li-amri* amr N; 106:4 *l-lahi* Allāh PN; 106:5 *immā* — EXL; 106:6 *yuʿadhibuhum* ʿadhdhaba V; 106:7 *wa-immā* — CONJ; 106:8 *yatūbu* tāba V; 106:9 *ʿalayhim* — P; 106:10 *wal-lahu* Allāh PN; 106:11 *ʿalīmun* ʿalīm N; 106:12 *ḥakīmun* ḥakīm ADJ.
- 107:1 *wa-alladhīna* — CONJ; 107:2 *ittakhadhū* ittakhadha V; 107:3 *masjidan* masjid N; 107:4 *ḍirāran* ḍirār N; 107:5 *wakuf'ran* kufr N; 107:6 *watafrīqan* tafrīq N; 107:7 *bayna* bayna LOC; 107:8 *l-mu'minīna* muʾmin N; 107:9 *wa-ir'ṣādan* irṣād N; 107:10 *liman* — P; 107:11 *ḥāraba* ḥāraba V; 107:12 *l-laha* Allāh PN; 107:13 *warasūlahu* rasūl N; 107:14 *min* — P; 107:15 *qablu* qabl N; 107:16 *walayaḥlifunna* ḥalafa V; 107:17 *in* — COND; 107:18 *aradnā* arāda V; 107:19 *illā* — RES; 107:20 *l-ḥus'nā* ḥusnā ADJ; 107:21 *wal-lahu* Allāh PN; 107:22 *yashhadu* shahida V; 107:23 *innahum* — ACC; 107:24 *lakādhibūna* kādhib N.
- 108:1 *lā* — NEG; 108:2 *taqum* qāma V; 108:3 *fīhi* — P; 108:4 *abadan* abad T; 108:5 *lamasjidun* masjid N; 108:6 *ussisa* assasa V; 108:7 *ʿalā* — P; 108:8 *l-taqwā* taqwā N; 108:9 *min* — P; 108:10 *awwali* awwal N (lema awwal N DRAF); 108:11 *yawmin* yawm N (N-temporal y-w-m TERVALIDASI — BUKAN saksi; DIPUTUSKAN pengguna 2026-12-08 — R-QS9-02(3); 501 tetap tak dipakai); 108:12 *aḥaqqu* aḥaqq N; 108:13 *an* — SUB; 108:14 *taqūma* qāma V; 108:15 *fīhi* — P; 108:16 *fīhi* — P; 108:17 *rijālun* rijāl N; 108:18 *yuḥibbūna* aḥabba V; 108:19 *an* — SUB; 108:20 *yataṭahharū* taṭahhara V; 108:21 *wal-lahu* Allāh PN; 108:22 *yuḥibbu* aḥabba V; 108:23 *l-muṭahirīna* muṭahhir N.
- 109:1 *afaman* — INTG; 109:2 *assasa* assasa V; 109:3 *bun'yānahu* bun'yān N; 109:4 *ʿalā* — P; 109:5 *taqwā* taqwā N; 109:6 *mina* — P; 109:7 *l-lahi* Allāh PN; 109:8 *wariḍ'wānin* riḍwān N; 109:9 *khayrun* khayr N; 109:10 *am* — CONJ; 109:11 *man* — REL; 109:12 *assasa* assasa V; 109:13 *bun'yānahu* bun'yān N; 109:14 *ʿalā* — P; 109:15 *shafā* shafā N; 109:16 *jurufin* juruf N; 109:17 *hārin* hāʾir N (lema hāʾir N T (judgment call)); 109:18 *fa-in'hāra* inhāra V; 109:19 *bihi* — P; 109:20 *fī* — P; 109:21 *nāri* nār N (N DRAF per mayoritas (lab 12 DRAF vs 7 T — Q406)); 109:22 *jahannama* — PN; 109:23 *wal-lahu* Allāh PN; 109:24 *lā* — NEG; 109:25 *yahdī* hadā V; 109:26 *l-qawma* qawm N; 109:27 *l-ẓālimīna* ẓālim N.
- 110:1 *lā* — NEG; 110:2 *yazālu* zāla V; 110:3 *bun'yānuhumu* bun'yān N; 110:4 *alladhī* — REL; 110:5 *banaw* banā V; 110:6 *rībatan* rībah N; 110:7 *fī* — P; 110:8 *qulūbihim* qalb N; 110:9 *illā* — RES; 110:10 *an* — SUB; 110:11 *taqaṭṭaʿa* taqaṭṭaʿa V; 110:12 *qulūbuhum* qalb N; 110:13 *wal-lahu* Allāh PN; 110:14 *ʿalīmun* ʿalīm N; 110:15 *ḥakīmun* ḥakīm ADJ.

### §4.7 Tabel morfologi per lokus (kata | lema | kelas | status) (D-14906)

**9:106:** 1 waākharūna | ākhar | N | T; 2 mur'jawna | mur'jā | N | T; 3 li-amri | amr | N | T; 4 l-lahi | Allāh | PN | D; 5 immā | — | EXL | F; 6 yuʿadhibuhum | ʿadhdhaba | V | T; 7 wa-immā | — | CONJ | F; 8 yatūbu | tāba | V | T; 9 ʿalayhim | — | P | F; 10 wal-lahu | Allāh | PN | D; 11 ʿalīmun | ʿalīm | N | T; 12 ḥakīmun | ḥakīm | ADJ | T
**9:107:** 1 wa-alladhīna | — | CONJ | F; 2 ittakhadhū | ittakhadha | V | T; 3 masjidan | masjid | N | T; 4 ḍirāran | ḍirār | N | T; 5 wakuf'ran | kufr | N | T; 6 watafrīqan | tafrīq | N | T; 7 bayna | bayna | LOC | T; 8 l-mu'minīna | muʾmin | N | T; 9 wa-ir'ṣādan | irṣād | N | T; 10 liman | — | P | F; 11 ḥāraba | ḥāraba | V | T; 12 l-laha | Allāh | PN | D; 13 warasūlahu | rasūl | N | T; 14 min | — | P | F; 15 qablu | qabl | N | T; 16 walayaḥlifunna | ḥalafa | V | T; 17 in | — | COND | F; 18 aradnā | arāda | V | T; 19 illā | — | RES | F; 20 l-ḥus'nā | ḥusnā | ADJ | T; 21 wal-lahu | Allāh | PN | D; 22 yashhadu | shahida | V | T; 23 innahum | — | ACC | F; 24 lakādhibūna | kādhib | N | T
**9:108:** 1 lā | — | NEG | F; 2 taqum | qāma | V | T; 3 fīhi | — | P | F; 4 abadan | abad | T | T; 5 lamasjidun | masjid | N | T; 6 ussisa | assasa | V | T; 7 ʿalā | — | P | F; 8 l-taqwā | taqwā | N | T; 9 min | — | P | F; 10 awwali | awwal | N | D; 11 yawmin | yawm | N | T; 12 aḥaqqu | aḥaqq | N | T; 13 an | — | SUB | F; 14 taqūma | qāma | V | T; 15 fīhi | — | P | F; 16 fīhi | — | P | F; 17 rijālun | rijāl | N | T; 18 yuḥibbūna | aḥabba | V | T; 19 an | — | SUB | F; 20 yataṭahharū | taṭahhara | V | T; 21 wal-lahu | Allāh | PN | D; 22 yuḥibbu | aḥabba | V | T; 23 l-muṭahirīna | muṭahhir | N | T
**9:109:** 1 afaman | — | INTG | F; 2 assasa | assasa | V | T; 3 bun'yānahu | bun'yān | N | T; 4 ʿalā | — | P | F; 5 taqwā | taqwā | N | T; 6 mina | — | P | F; 7 l-lahi | Allāh | PN | D; 8 wariḍ'wānin | riḍwān | N | T; 9 khayrun | khayr | N | T; 10 am | — | CONJ | F; 11 man | — | REL | F; 12 assasa | assasa | V | T; 13 bun'yānahu | bun'yān | N | T; 14 ʿalā | — | P | F; 15 shafā | shafā | N | T; 16 jurufin | juruf | N | T; 17 hārin | hāʾir | N | T; 18 fa-in'hāra | inhāra | V | T; 19 bihi | — | P | F; 20 fī | — | P | F; 21 nāri | nār | N | D; 22 jahannama | — | PN | F; 23 wal-lahu | Allāh | PN | D; 24 lā | — | NEG | F; 25 yahdī | hadā | V | T; 26 l-qawma | qawm | N | T; 27 l-ẓālimīna | ẓālim | N | T
**9:110:** 1 lā | — | NEG | F; 2 yazālu | zāla | V | T; 3 bun'yānuhumu | bun'yān | N | T; 4 alladhī | — | REL | F; 5 banaw | banā | V | T; 6 rībatan | rībah | N | T; 7 fī | — | P | F; 8 qulūbihim | qalb | N | T; 9 illā | — | RES | F; 10 an | — | SUB | F; 11 taqaṭṭaʿa | taqaṭṭaʿa | V | T; 12 qulūbuhum | qalb | N | T; 13 wal-lahu | Allāh | PN | D; 14 ʿalīmun | ʿalīm | N | T; 15 ḥakīmun | ḥakīm | ADJ | T

Kelas per ayat: 9:106 berkonten ADJ 1, N 4, PN 2, V 2; fungsi CONJ 1, EXL 1, P 1 — 9:107 berkonten ADJ 1, LOC 1, N 9, PN 2, V 5; fungsi ACC 1, COND 1, CONJ 1, P 2, RES 1 — 9:108 berkonten N 7, PN 1, T 1, V 6; fungsi NEG 1, P 5, SUB 2 — 9:109 berkonten N 11, PN 2, V 4; fungsi CONJ 1, INTG 1, NEG 1, P 5, PN 1, REL 1 — 9:110 berkonten ADJ 1, N 5, PN 1, V 3; fungsi NEG 1, P 1, REL 1, RES 1, SUB 1. (D-14906)

Sumber: `morph-table-9-106-110.json` (101 baris; berasal dari `morph-rows-9-106-110.json` tanpa tambalan). Kelas mengikuti mayoritas preseden per kata (bukan tag pertama QAC semata — lihat §4.6); lema mengikuti lema QAC dengan keputusan §4.6. (D = DRAF, T = TERVALIDASI, F = fungsi.)

## §5 Perbandingan tafsir (Hamka / Quraish Shihab / Kemenag)

### §5.1 Hamka: TIDAK ADA (D-14907)

- hamka02 len raw=2399280 len norm=2341705
- Hamka 'Taubah' sesudah RAW 2398060 (akhir QS 4): 0 | 'Tawbah': 0 | 'At-Taubah': 0
- Hamka '(pangkal ayat 1)' seluruh berkas: 1 | posisi: [949933]
- Hamka '(pangkal ayat 106)' seluruh berkas: 2 | '(ujung ayat 106)' : 2 | '(ayat 106).' : 0
-    posisi '(pangkal ayat 106)': [506036, 1938348] (semua harus < 2398060 = akhir QS 4)
- Hamka '(pangkal ayat 107)' seluruh berkas: 1 | '(ujung ayat 107)' : 0 | '(ayat 107).' : 1
-    posisi '(pangkal ayat 107)': [1943496] (semua harus < 2398060 = akhir QS 4)
- Hamka '(pangkal ayat 108)' seluruh berkas: 1 | '(ujung ayat 108)' : 1 | '(ayat 108).' : 0
-    posisi '(pangkal ayat 108)': [509742] (semua harus < 2398060 = akhir QS 4)
- Hamka '(pangkal ayat 109)' seluruh berkas: 1 | '(ujung ayat 109)' : 1 | '(ayat 109).' : 0
-    posisi '(pangkal ayat 109)': [1946480] (semua harus < 2398060 = akhir QS 4)
- Hamka '(pangkal ayat 110)' seluruh berkas: 1 | '(ujung ayat 110)' : 2 | '(ayat 110).' : 1
-    posisi '(pangkal ayat 110)': [514164] (semua harus < 2398060 = akhir QS 4)
- Hamka 'Surat At-Taubah (Ayat' seluruh berkas: 0 | 'Surat at-Taubah': 2
- Hamka 'Taubah' seluruh berkas: 6 | posisi: [75436, 372600, 722296, 722656, 723688, 1613050]
- mishbah2.txt len=1385717 (berakhir di tengah AYAT 153 QS 4; Mishbah QS 9 TIDAK ADA di sumber lokal)
- Mishbah 'AYAT 106' (batas kata) di seluruh berkas: 1 | posisi: [409891]
- Mishbah 'AYAT 107' (batas kata) di seluruh berkas: 3 | posisi: [412483, 414673, 1247922]
- Mishbah 'AYAT 108' (batas kata) di seluruh berkas: 2 | posisi: [417932, 1251320]
- Mishbah 'AYAT 109' (batas kata) di seluruh berkas: 1 | posisi: [1253317]
- Mishbah 'AYAT 110' (batas kata) di seluruh berkas: 2 | posisi: [422486, 1254633]
- F-334: TIDAK TERUKUR untuk rentang 9:106-110 (tidak ada blok Mishbah; D-5330) — TETAP 95, BUKAN +0

§5.1 KOSONG — jangan diisi dari tafsir lain (P1120).

### §5.2 Quraish Shihab (Mishbah): TIDAK ADA (D-14908)

- mishbah2.txt len=1385717 (berakhir di tengah AYAT 153 QS 4; Mishbah QS 9 TIDAK ADA di sumber lokal)
- Mishbah 'AYAT 106' (batas kata) di seluruh berkas: 1 | posisi: [409891]
- Mishbah 'AYAT 107' (batas kata) di seluruh berkas: 3 | posisi: [412483, 414673, 1247922]
- Mishbah 'AYAT 108' (batas kata) di seluruh berkas: 2 | posisi: [417932, 1251320]
- Mishbah 'AYAT 109' (batas kata) di seluruh berkas: 1 | posisi: [1253317]
- Mishbah 'AYAT 110' (batas kata) di seluruh berkas: 2 | posisi: [422486, 1254633]

§5.2 KOSONG — jangan diisi dari tafsir lain (P1121). **F-334 tetap 95, TIDAK TERUKUR** untuk rentang ini.

### §5.3 Tafsir Kemenag — Tahlili (D-14909)

Total **11763 kar / 1577 kata** (3004 / 2736 / 2545 / 1928 / 1550 kar; 406 / 371 / 345 / 259 / 196 kata); kar Arab 0.

- **9:106 (3004 kar; Arab 0):** Tiga orang yang tidak ikut ke medan perang — Murārah bin Rabīʿ, Kaʿab bin Mālik, Hilal bin Umayyah — padahal dalam hati mereka ada keinginan bergabung; ketidakikutsertaan mereka bukan karena kemunafikan. Sesudah Rasul kembali, mereka mengakui tidak punya halangan apa-apa dan kesalahan itu semata-mata kesalahan mereka, tanpa meminta maaf seperti Abu Lubabah dan kawan-kawannya. Karena tobat mereka ditangguhkan, Rasul melarang kaum Muslimin bergaul dan duduk bersama mereka, memerintahkan mereka menjauhi istri-istri mereka sampai turun firman tentang diterimanya tobat mereka. Penangguhan mengandung dua kemungkinan — diazab atau diterima tobatnya — dan mengandung hikmah: menimbulkan gelisah dan sedih sehingga mereka bertobat sungguh-sungguh, serta menjadi pelajaran bagi umat bahwa yang mementingkan kesenangan diri dan tidak peduli kepentingan umum patut mendapat pelajaran. Allah Maha Mengetahui apa yang memperbaiki hamba-Nya dan Mahabijaksana dalam menetapkan hukum.
- **9:107 (2736 kar; Arab 0):** Maksud mereka mendirikan masjid itu empat: (1) mencelakakan mukmin yang biasa beribadah di Masjid Quba — masjid yang dibangun Rasul ketika baru berhijrah, sebelum sampai ke Madinah; (2) fasilitas kekafiran — kaum munafik meninggalkan salat sembunyi-sembunyi dan bermusyawarah makar terhadap Rasul; (3) memecah belah kaum Muslimin yang berdiam di daerah itu — padahal masjid justru tempat mereka berjumpa, saling mengenal, bergotong-royong, dan bersepakat; dari sini disimpulkan masjid baru hanya kebajikan bila memang diperlukan (masjid lama rusak atau tidak muat), bukan untuk memecah belah atau karena riyaʾ dan kebanggaan golongan; (4) tempat perlindungan bagi yang memerangi agama Allah. Mereka bersumpah bangunan itu hanya untuk kebaikan — mis. memudahkan yang lemah salat Jumat dekat rumah — tetapi sumpah itu hanya menutupi maksud jahat; Allah menyaksikan mereka benar-benar pendusta.
- **9:108 (2545 kar; Arab 0):** Karena maksud jahat itu, Allah melarang Rasul-Nya selama-lamanya salat di tempat itu — salat di sana berarti merestui pendiriannya. Masjid yang dibangun sejak semula atas dasar ketakwaan lebih baik dijadikan tempat ibadah bersama untuk mempersatukan kaum Muslimin dalam segala hal yang diridai-Nya; yang dimaksud adalah Masjid Quba atau Masjid Nabi di Madinah, keduanya dibangun Nabi dan kaum Muslimin atas dasar ketakwaan. Keutamaannya karena di dalamnya ada orang-orang yang suka membersihkan diri dari segala dosa — meramaikan masjid dengan salat, zikir, dan tasbih; salat mensucikan lahir-batin karena disyaratkan sucinya badan, pakaian, tempat, serta hadirnya hati. Allah menyukai orang-orang yang sangat menjaga kebersihan jiwa dan jasmani, karena kesempurnaan manusia terletak pada kesucian lahir-batin.
- **9:109 (1928 kar; Arab 0):** Ayat dibuka dengan pertanyaan yang menunjukkan perbedaan jelas antara yang mendirikan masjid atas dasar takwa dan rida Allah dengan yang mendirikannya dengan maksud jahat — yang terakhir bukan mendapat pahala malah menambah dosa. Mereka diumpamakan mendirikan bangunan di pinggir jurang yang longsor, sehingga akhirnya terjerumus bersama masjid yang dibangunnya ke dalam neraka Jahanam; sebaliknya bangunan atas takwa ibarat bangunan kuat di atas tanah yang kuat, tangguh terhadap angin, hujan, dan panas, memberi perlindungan, keamanan, dan ketenteraman. Rasul dan mukmin sejati senantiasa mendasarkan segala perbuatan kepada ketakwaan dan rida-Nya. Allah tidak akan memberi petunjuk kepada orang-orang zalim — mereka selamanya tidak memperoleh petunjuk ke arah kebaikan, sehingga setiap langkah mereka senantiasa mengalami kegagalan dan malapetaka di dunia dan akhirat.
- **9:110 (1550 kar; Arab 0):** Masjid yang didirikan kaum munafik itu senantiasa menimbulkan keragu-raguan dalam hati mereka terhadap agama, karena mereka menggunakannya untuk rencana dan komplotan jahat terhadap Rasul dan kaum Muslimin — menunjukkan kemunafikan dan kekafiran mereka. Sesudah Rasul mengirim beberapa sahabat untuk merobohkan bangunan itu, mereka semakin ragu tentang nasib mereka dan merasakan ketakutan dan kegelisahan; keadaan itu baru berakhir setelah hati mereka seakan hancur terpotong-potong sehingga tidak dapat lagi mengetahui kebenaran — selama hidup hati mereka senantiasa dalam kebimbangan, sampai mereka mati dan jasad mereka hancur, atau sampai mereka bertobat dan menyesali kesalahan mereka. Allah Maha Mengetahui perbuatan hamba-Nya dan Mahabijaksana — di antaranya memberitahukan kepada Rasul dan kaum Muslimin kejahatan kaum munafik itu sehingga dapat diketahui dan dihindari akibatnya.

**Rujukan Tahlili BENAR (D-14916):** Tidak ada kutipan ayat Al-Qurʾan yang terverifikasi huruf-per-huruf di rentang ini.

**Pemeriksaan geser blok Tahlili (D-14918): TIDAK ADA geser terdeteksi di rentang ini** — kelima blok Tahlili sesuai dengan ayatnya masing-masing menurut isi (diperiksa head/tail semua ayat).

### §5.4 Tafsir Kemenag — Wajiz

Total **3185 kar / 429 kata** (467 / 1015 / 684 / 691 / 328 kar; 60 / 141 / 93 / 91 / 44 kata).

- **9:106 (467 kar):** Selain kelompok yang mengakui dosa lalu dianjurkan bertobat dan melakukan pekerjaan bermanfaat, ada pula orang-orang lain yang ditangguhkan sampai ada keputusan Allah: mungkin Allah akan mengazab mereka karena tetap dalam kedurhakaan, dan mungkin Allah akan menerima tobat mereka jika mereka bertobat sungguh-sungguh. Allah Maha Mengetahui orang yang bertobat secara tulus, Mahabijaksana dalam menetapkan keputusan-Nya.
- **9:107 (1015 kar):** Sebagian manusia ada yang mengakui dosa lalu bertobat dan melakukan pekerjaan bermanfaat sehingga tobatnya diterima Allah; ada yang menangguhkan tobatnya sampai ada keputusan Allah; dan ada pula yang jahat dan terus bertambah jahat, misalnya orang-orang munafik. Di antara munafik itu ada yang mendirikan masjid untuk menimbulkan bencana pada orang-orang beriman, untuk kekafiran, dan untuk memecah belah di antara orang-orang beriman yang sudah mantap imannya, serta dengan tujuan menunggu kedatangan orang-orang yang telah memerangi Allah — yakni memerangi umat Islam — dan Rasul-Nya sejak dahulu. Mereka pasti akan senantiasa bersumpah palsu: “Kami hanya menghendaki kebaikan dengan membangun masjid ini.” Mereka tidak menyadari Allah Maha Mendengar dan menjadi saksi — yakni mengetahui dengan pasti — bahwa mereka itu pendusta dalam sumpahnya; Allah Maha Mengetahui segala yang tampak maupun yang tersembunyi dalam hati setiap orang.
- **9:108 (684 kar):** Karena masjid itu dibangun dengan niat jahat, Allah melarang Nabi: janganlah engkau melaksanakan salat dan kegiatan apa pun di dalam masjid yang dibangun orang-orang munafik itu untuk selama-lamanya. Sungguh, masjid yang didirikan atas dasar takwa — yakni ketulusan semata-mata karena Allah — sejak hari pertama dimulai pembangunannya, adalah lebih pantas engkau melaksanakan salat di dalamnya. Di dalamnya ada orang-orang yang ingin — yakni senang — membersihkan diri, jasmani dengan berwudu maupun rohani dengan bertobat dari dosa dan maksiat. Allah menyukai, melimpahkan karunia-Nya kepada orang-orang yang bersih di mana pun mereka berada.
- **9:109 (691 kar):** Sesudah dijelaskan perbandingan masjid yang dibangun Rasul dengan masjid yang dibangun munafik, dijelaskan akhir riwayat kedua masjid itu dan orang-orang yang membangunnya: apakah orang-orang yang mendirikan bangunannya atas dasar takwa kepada Allah dan keridaan-Nya itu yang lebih baik, ataukah orang-orang yang mendirikan bangunannya atas dasar kedurhakaan kepada Allah, sehingga laksana mendirikan bangunan di tepi jurang yang runtuh, lalu bangunan itu roboh bersama-sama dengan dia, pembangunnya masuk ke dalam neraka Jahanam? Allah tidak memberi petunjuk, tidak memberi bimbingan kepada orang-orang yang zalim, karena mereka tidak mau menerima petunjuk.
- **9:110 (328 kar):** Sepanjang masa bangunan yang mereka dirikan itu senantiasa menjadi penyebab keraguan dalam hati mereka — yakni kemunafikan — karena niat dan motivasi mereka buruk, sampai hati mereka hancur, yaitu sampai mereka mati sehingga tidak dapat bertobat lagi. Allah Maha Mengetahui segala sesuatu, Mahabijaksana dalam ketetapan-Nya.

**Rujukan Wajiz:** tidak ada rujukan bernomor di rentang ini.

### §5.5 Tafsir Jalalayn

Total **5843 kar / 866 kata** (1187 / 1449 / 1962 / 923 / 322 kar; 178 / 221 / 282 / 137 / 48 kata).

- **9:106 (1187 kar):** Dan ada pula orang-orang lain di antara orang-orang yang tidak berangkat ke medan perang yang ditangguhkan — dapat dibaca *murjauna* dan dapat pula dibaca *murjaʾuuna*; artinya tobat mereka ditangguhkan — sampai ada keputusan Allah tentang perihal mereka sesuai dengan kehendak-Nya: adakalanya Allah akan mengazab mereka — seumpamanya mereka dimatikan oleh Allah tanpa sempat bertobat — dan adakalanya Allah akan menerima tobat mereka. Dan Allah Maha Mengetahui tentang makhluk-Nya, lagi Maha Bijaksana di dalam melakukan apa yang harus Ia lakukan terhadap mereka. Yang dimaksud dengan mereka ialah ketiga orang yang kedatangannya kepada Nabi telah disebutkan tadi — Murarah bin Rabiʿ, Kaab bin Malik, dan Hilal bin Umayyah. Mereka tidak berangkat ke medan perang hanya karena malas dan cenderung kepada hidup yang serba santai dan enak, bukannya karena munafik; dan mereka tidak mengemukakan uzur mereka kepada Nabi seperti halnya yang dilakukan orang-orang lain. Akhirnya perihal mereka ditangguhkan selama lima puluh hari, selama itu mereka hidup diasingkan oleh semuanya sehingga turunlah ayat yang menjelaskan diterimanya tobat mereka.
- **9:107 (1449 kar):** Dan di antara mereka yang munafik itu ada orang-orang yang mendirikan masjid — jumlah mereka dua belas orang, semuanya munafik — untuk menimbulkan kemudaratan kepada orang-orang mukmin di Masjid Quba, dan karena kekafiran — karena mereka membangun masjid itu berdasarkan perintah dari Abu Amir seorang rahib, dimaksud supaya menjadi basis pangkalan baginya dan bagi orang-orang yang berpihak kepadanya; sedang ia (Amir) pergi untuk mendatangkan bala tentara Kaisar Romawi guna memerangi Nabi — dan untuk memecah belah antara orang-orang mukmin yang biasa salat di Masjid Quba, diharapkan sebagian dari orang-orang mukmin melakukan salat di masjid mereka, serta menjadi tempat pemantauan — yakni tempat untuk memantau — bagi orang-orang yang memerangi Allah dan Rasul-Nya sejak dahulu sebelum masjid Dirar ini dibangun; yang dimaksud adalah Abu Amir tadi dan para pembantunya. Mereka sesungguhnya bersumpah, “Tiada lain kami menghendaki dari pembangunan masjid ini hanyalah untuk pekerjaan yang baik semata” — yaitu berlaku belas kasihan terhadap orang-orang miskin dalam musim hujan dan musim panas, serta memberikan tempat persinggahan bagi kaum Muslimin. Dan Allah menjadi saksi bahwa sesungguhnya mereka itu adalah pendusta dalam sumpahnya. Mereka pernah meminta kepada Nabi supaya melakukan salat di dalam masjidnya itu, akan tetapi kemudian turunlah firman Allah berikut ini.
- **9:108 (1962 kar):** Janganlah kamu berdiri — melakukan salat — dalam masjid itu selama-lamanya; kemudian Nabi mengirimkan segolongan para sahabatnya guna merobohkan dan membakarnya, kemudian mereka menjadikan bekas masjid itu sebagai tempat pembuangan bangkai. Sesungguhnya masjid yang didirikan — dibangun dengan berlandaskan kepada pondasi takwa — sejak hari pertama — yaitu masjid yang didirikan Nabi sewaktu pertama kali beliau menginjakkan kakinya di tempat hijrahnya itu, yang dimaksud adalah Masjid Quba, demikian menurut penjelasan Imam Bukhari — adalah lebih berhak daripada Masjid Dirar itu kamu salat di dalamnya. Di dalamnya ada orang-orang — kaum Ansar — yang ingin membersihkan diri; dan Allah menyukai orang-orang yang bersih — artinya Allah akan memberikan pahala kepada mereka. Lafal *al-muththahhiriina* asalnya ialah *al-mutathahhiriina*, kemudian huruf *ta* diidgamkan kepada huruf *tha* yang asal, kemudian jadilah *al-muththahhiriina*. Ibnu Khuzaimah di dalam kitab sahihnya meriwayatkan sebuah hadis melalui Uwaimir bin Saidah: pada suatu hari Nabi mendatangi mereka (para sahabat) di Masjid Quba, lalu bersabda, “Sesungguhnya Allah telah memuji kalian dengan baik atas pembersihan diri kalian sehubungan dengan kisah masjid kalian ini (Quba). Maka cara pembersihan apakah yang sedang kalian lakukan sekarang ini?” Mereka menjawab, “Demi Allah, wahai Rasulullah, kami tidak mengetahui apa-apa melainkan kami mempunyai tetangga-tetangga Yahudi; mereka lalu membasuh dubur mereka setelah buang air besar, maka kami pun melakukan pembasuhan seperti apa yang mereka lakukan.” Menurut hadis lain yang diriwayatkan Imam Bazzar, para sahabat mengatakan, “Akan tetapi kami memakai batu terlebih dahulu, kemudian baru kami memakai air.” Maka Nabi menjawab, “Itulah yang benar, maka peganglah cara ini oleh kalian.”
- **9:109 (923 kar):** Maka apakah orang-orang yang mendirikan masjidnya di atas dasar takwa — karena takut kepada Allah — dan selalu mengharapkan keridaan-Nya itu yang lebih baik, ataukah orang-orang yang mendirikan bangunannya di tepi — dapat dibaca *jurufin* dan dapat pula dibaca *jurfin*, artinya di pinggir — jurang, yakni hampir roboh, lalu bangunannya itu jatuh bersama-sama dengan dia — maksudnya bangunannya roboh berikut orang-orang yang membangunnya — ke dalam neraka Jahanam? Ungkapan ayat ini merupakan tamtsil/perumpamaan yang paling baik, yaitu menggambarkan pembangunan masjid yang berdasarkan bukan kepada takwa, kemudian akibat-akibat yang akan dialaminya. Kata tanya pada permulaan ayat ini mengandung makna taqrīr, artinya masjid pertamalah yang baik seperti halnya Masjid Quba; sedangkan gambaran kedua adalah perumpamaan Masjid Dirar. Dan Allah tidak memberikan petunjuk kepada orang-orang yang lalim.
- **9:110 (322 kar):** Bangunan-bangunan yang mereka dirikan itu senantiasa menjadi pangkal keraguan — yakni keragu-raguan — dalam hati mereka, kecuali bila telah hancur — tercabik-cabik — hati mereka itu lantaran mereka mati. Dan Allah Maha Mengetahui tentang makhluk-Nya, lagi Maha Bijaksana dalam perlakuan-Nya terhadap makhluk-Nya.

**Rujukan Jalalayn:** qiraat (lihat §5.9); tidak ada rujukan ayat bernomor di rentang ini.

### §5.6 Tafsir Mokhtasar

Total **2981 kar / 405 kata** (622 / 655 / 571 / 771 / 362 kar; 87 / 87 / 82 / 98 / 51 kata).

- **9:106 (622 kar):** Ada di antara orang-orang yang tidak ikut serta dalam perang Tabuk, mereka tidak punya alasan yang dibenarkan. Mereka itu ditangguhkan urusannya dan diserahkan keputusan hukumnya kepada ketentuan Allah: boleh jadi Allah akan menimpakan azab kepada mereka apabila mereka tidak bertobat, atau Allah akan menerima tobat mereka apabila mereka bertobat kepada-Nya. Allah Maha Mengetahui siapa yang pantas mendapatkan hukuman-Nya dan siapa yang pantas mendapatkan ampunan-Nya; dan Dia Maha Bijaksana dalam menetapkan syariat-Nya dan mengatur makhluk-Nya. Mereka itu adalah Murārah bin Rabīʿ, Kaʿb bin Mālik, dan Hilāl bin Umayyah.
- **9:107 (655 kar):** Salah satu golongan orang-orang munafik ialah mereka yang mendirikan masjid bukan dalam rangka taat kepada Allah, melainkan bertujuan mengganggu orang-orang Islam dan mendukung orang-orang kafir dengan cara memperkuat barisan orang-orang munafik dan memecah belah barisan orang-orang mukmin, serta dalam rangka bersiap-siap dan menunggu orang-orang yang memerangi Allah dan rasul-Nya sebelum masjid itu didirikan. Orang-orang munafik itu benar-benar akan bersumpah di hadapan kalian, “Sungguh, kami tidak punya maksud lain selain berbuat baik kepada orang-orang Islam.” Namun Allah bersaksi bahwa mereka benar-benar berdusta dengan pengakuan mereka itu.
- **9:108 (571 kar):** Janganlah kamu — wahai Nabi — memenuhi ajakan orang-orang munafik untuk menunaikan salat di masjid yang memiliki kriteria semacam itu. Karena Masjid Qubāʾ yang sejak awal didirikan atas dasar takwa lebih pantas untuk dijadikan tempat salat dibanding masjid yang didirikan atas dasar kekafiran itu. Di Masjid Qubāʾ itu ada orang-orang yang gemar bersuci dari hadas dan najis dengan menggunakan air, serta gemar membersihkan diri mereka dari noda-noda maksiat dengan tobat dan istigfar. Allah mencintai orang-orang yang gemar membersihkan dirinya dari hadas, najis, dan dosa.
- **9:109 (771 kar):** Apakah sama antara orang yang mendirikan bangunannya atas dasar takwa kepada Allah dengan menjalankan perintah-perintah-Nya dan menjauhi larangan-larangan-Nya, dan atas dasar rida kepada Allah seraya mengerjakan amal kebajikan seluas-luasnya, dengan orang yang mendirikan masjid untuk mengganggu orang-orang Islam, memperkuat barisan orang-orang kafir, dan memecah belah barisan orang-orang mukmin? Keduanya sungguh berbeda: yang pertama bangunannya kuat, kokoh, dan tidak dikhawatirkan runtuh; sedangkan yang satunya, ibarat orang yang mendirikan bangunan di tepi jurang yang rapuh, kemudian bangunan tersebut jatuh bersamanya ke dalam Neraka Jahanam. Allah tidak akan membimbing orang-orang yang zalim sebab kekafirannya, kemunafikan, dan lain-lain ke jalan yang benar.
- **9:110 (362 kar):** Masjid yang mereka bangun dengan niat jahat itu senantiasa menjadi pangkal keraguan dan kemunafikan yang menancap kuat di dalam hati mereka hingga hati mereka tercabik-cabik oleh kematian atau tewas di ujung pedang. Dan Allah Maha Mengetahui amal perbuatan hamba-hamba-Nya, lagi Maha Bijaksana dalam memutuskan balasan yang setimpal atas kebaikan atau keburukan.

### §5.7 Tafsir Kemenag — Shihab dan Muntakhab (D-1472) (D-14911)

Shihab total **3453 kar / 472 kata** (440 / 1577 / 488 / 604 / 344 kar; 59 / 216 / 66 / 84 / 47 kata); Muntakhab total **3458 kar / 472 kata** (441 / 1578 / 489 / 605 / 345 kar; 59 / 216 / 66 / 84 / 47 kata). Muntakhab +1 kar/ayat (titik penutup; Shihab tidak menutup kalimatnya sendiri). "( 1)" 4× di rentang ini. Rasio Shihab/R33 (bersih): 2.2449 / 3.6253 / 1.6886 / 1.8138 / 2.1911 — bagian Shihab/Muntakhab QS 9 bernada tafsir/parafrasa, bukan terjemahan kata-per-kata — lihat P1122 (lanjutan P834/P506/P498/P474/P428).

- **9:106 Shihab (440 kar):** Terdapat juga kelompok manusia yang lain: mereka memang terjerumus dalam dosa, seperti keengganan berjihad, tetapi dalam diri mereka tidak terdapat kemunafikan. Mereka adalah orang-orang yang menunggu keputusan Allah: apakah akan dihukum atau diampuni dan diterima tobatnya. Allah Maha Mengetahui keadaan mereka dan apa yang tersimpan dalam hati mereka; Dia juga Mahabijaksana dalam memberikan pahala atau hukuman kepada hamba-hamba-Nya.
- **9:107 Shihab (1577 kar):** Di antara munafik terdapat kelompok yang membangun masjid bukan untuk mencari keridaan Allah, tetapi untuk menimbulkan kemudaratan, kekufuran, dan perpecahan di antara orang-orang Mukmin, serta untuk memfasilitasi orang-orang yang hendak memerangi Allah dan Rasul-Nya. Mereka akan bersumpah bahwa mereka, dalam membangun masjid ini, tidak bertujuan apa-apa selain untuk kebaikan dan dalam rangka berbuat sesuatu yang lebih baik. Allah menjadi saksi atas mereka bahwa mereka berdusta dengan sumpah-sumpah itu. Catatan kaki (1): masjid yang disebut dalam ayat ini didirikan oleh sekelompok munafik di Madinah yang selalu menginginkan keburukan; pendirian Masjid Qubāʾ — yang dipuji oleh Banū ʿAmr ibn ʿAwf dan diberkahi Rasulullah dengan mengerjakan salat di dalamnya — telah mengusik mereka; lalu Ibn ʿAmr, sang pendeta, menyuruh munafik itu membangun masjid yang dapat mereka banggakan di hadapan pembangun Masjid Qubāʾ; dengan demikian objek fanatisme jahiliah adalah berbangga-bangga dengan masjid dan menjadikannya wadah perkumpulan dan rencana kejahatan kepada mukmin. Sesudah selesai mendirikan masjid itu, mereka memanggil Rasulullah untuk salat di dalamnya, untuk dijadikan alat menimbulkan perpecahan; tetapi Allah memberitahukan maksud mereka kepada Rasulullah ketika sekembalinya dari perang Tabuk, saat ia hendak memenuhi panggilan mereka; kemudian Allah melarang Rasul-Nya untuk berdiri di masjid itu, lebih-lebih lagi salat di dalamnya.
- **9:108 Shihab (488 kar):** Janganlah engkau, Muhammad, melakukan salat di masjid itu selamanya. Sesungguhnya masjid yang didirikan untuk mencari keridaan Allah sejak pertama kalinya — seperti Masjid Qubāʾ — adalah masjid yang layak dijadikan tempat untuk melakukan syiar-syiar keagamaan. Di dalam masjid itu terdapat orang-orang yang suka menyucikan jiwa dan raga mereka dengan melaksanakan ibadah yang benar. Allah mencintai dan memberi pahala kepada orang-orang yang mendekatkan diri dengan menyucikan jiwa dan raga.
- **9:109 Shihab (604 kar):** Akidah dan perbuatan orang-orang yang berdiri di atas landasan keikhlasan dan ketakwaan kepada Allah demi mencari keridaan-Nya, tidaklah sama dengan orang yang mendirikannya atas dasar kemunafikan dan kekufuran: pekerjaan orang yang bertakwa adalah lurus dan kuat di atas dasar yang kokoh, sedangkan pekerjaan orang-orang munafik bagaikan bangunan di tepi jurang yang hampir runtuh — ia lemah dan akan roboh bersama pemiliknya ke dalam neraka Jahanam. Allah tidak akan memberi petunjuk ke jalan yang benar kepada orang-orang yang bersikeras menzalimi dirinya sendiri dengan kekufuran.
- **9:110 Shihab (344 kar):** Bangunan yang didirikan oleh orang-orang munafik ini akan selalu menjadi sumber kegoncangan dan ketakutan dalam hati mereka. Hal ini tidak akan selesai sampai hati mereka tercabik-cabik dengan penyesalan dan tobat atau dengan kematian. Allah Maha Mengetahui segala sesuatu dan Mahabijaksana dalam melakukan sesuatu dan dalam memberikan ganjaran.

**D-1472 rentang-lokal = 5/5 strong** (baru dan D-7237; terjemahan-saja; teks utuh 5/5 — mentah 5/5). Kumulatif D-1472 = REKONSILIASI KOORDINATOR.

**Kasus 9:107 (catatan kaki “( 1 )”, D-14911):** kolom Shihab/Muntakhab 9:107 = terjemahan (525 kar) + catatan kaki (1) (1052/1053 kar) tentang Masjid Dirar — masjid munafik Madinah; Masjid Quba; Abu Amir sang pendeta. Aturan potong R-QS7-04 diterapkan (potong sebelum “( 1 )” pertama); terjemahan 525/525 strong, teks utuh 1577/1578 strong (selisih hanya titik penutup Muntakhab).

**Pemeriksaan bleed kolom Shihab/Muntakhab (D-14919): TIDAK ADA bleed terdeteksi di rentang ini** — semua kolom sesuai dengan ayatnya masing-masing menurut isi (rasio difflib antar-ayat berdekatan ≤ 0,3).

### §5.8 Asbab nuzul: 1 kandidat TAHAN DRAF (D-14912)

**Kandidat asbab — TAHAN DRAF** (ILL ditunda atas keputusan pengguna 2026-12-08; belum terverifikasi dari sumber primer):
- **9:106:** Tiga orang (Kaʿb, Murarah, Hilal) ditangguhkan 50 hari (Tahlili + Jalalayn).

### §5.9 Qiraat dan E8 (D-14913–D-14914)

**Qiraat: 2 lokus DRAF** (D-14913).
- **9:106:** murjauna vs murjaʾuuna (lokus 106:10 murʾjawna).
- **9:109:** jurufin vs jurfin (lokus 109:16 jurufin).
Lokus saja, TANPA tabel varian.
'qiraat' 0×, 'kiraah' 0×, 'dibaca' 5×, 'bacaan' 0×, 'membaca' 0×, 'nasakh' 0×, 'menasakh' 0× di seluruh surahquran rentang ini.

**E8 tetap TERBUKA** (D-14914): 'malaikat' 0× dan 'Jibril' 0× di seluruh surahquran rentang ini.

## §6 Temuan (T1–T7)

- **T1 — Saksi ẓarf baru: saksi 499 (107:7 bayna, LOC b-y-n) dan saksi 500 (107:15 qablu, N-temporal q-b-l).** (D-14903)
- **T2 — yawmin (108:11, N-temporal y-w-m) KANDIDAT saksi 501 — TIDAK dinomori (Q407). DIPUTUSKAN pengguna 2026-12-08 (R-QS9-02(3)): TOLAK penomoran; 501 tetap tak dipakai.** (D-14903)
- **T3 — Masjid Dirar: 12 munafik, Abu Amir sang rahib, pasukan Romawi; larangan salat di sana selama-lamanya; Masjid Quba/Nabi atas dasar takwa.** (D-14909)
- **T4 — Akar baru lokus-pertama: 3: ʾ-s-s (108:6; juga 109:2, 109:12), j-r-f (109:16), h-w-r (109:17–18).** r-ṣ-d (107:9) BUKAN baru — lokus pertama 5:14 (rentang 1; K7). (D-14901)
- **T5 — nāri (109:21) N DRAF per mayoritas — lab tidak konsisten (12 DRAF vs 7 T); kandidat Q standardisasi (Q406).** (D-14902)
- **T6 — Qiraat 2 lokus DRAF: murjauna/murjaʾuuna (106:10), jurufin/jurfin (109:16).** (D-14913)
- **T7 — Bimas gagal ke-210; Bayna 404.** (D-14887)

## §7 Qurano (D-14910)

Qurano (slug QS 9 `9-at-taubah`, terverifikasi dari isi halaman — memuat `at-taubah/ayat-{v}/`) **TERUKUR** — 200 untuk semua ayat. Ringkas Kemenag = Wajiz, hanya selisih tanda baca/spasi dan apostrof/kutip. Rasio difflib kata: **0.9508 / 0.9648 / 0.9062 / 0.9514 / 0.9011**; qurano 469 / 1016 / 690 / 694 / 331 kar vs Wajiz 467 / 1015 / 684 / 691 / 328 kar. Selisih:
- 9:106 (0.9508): spasi sebelum koma/titik + apostrof lurus vs kurva.
- 9:107 (0.9648): spasi sebelum koma/titik + apostrof lurus vs kurva.
- 9:108 (0.9062): spasi sebelum koma/titik + apostrof lurus vs kurva.
- 9:109 (0.9514): spasi sebelum koma/titik + apostrof lurus vs kurva.
- 9:110 (0.9011): spasi sebelum koma/titik + apostrof lurus vs kurva.

## §8 Paralelisme (D-1503) (D-14915)

D-1503 **tidak berubah**: strip-rub 98 grup / 773 pasangan; keep-rub 97 / 772. Semua ayat ukuran grup 1.
Frasa unik: 2-kata 8+13+17+14+9 = **61**; 3-kata 9+18+21+19+12 = **79**; total **140**. Frasa unik maksimal 4+ kata = masing-masing ayat itu sendiri. **Paralel ayat-utuh baru: TIDAK ADA di rentang ini.**

**Paralel bermakna:**
- **9:106 ↔ 3:128 / 9:102 / 33:24** — *yatūbu ʿalayhim* (4 ayat).
- **9:107 ↔ 9:42 / 29:12 / 59:11** — *innahum lakādhibūna* (4 ayat).
- **9:107 ↔ 9:74** — *warasūlahu min* (2 ayat).
- **9:107 ↔ 9:74** — *l-laha warasūlahu min* (2 ayat).
- **9:108 ↔ 27:39 / 30:25** — *an taqūma* (3 ayat).
- **9:109 ↔ 9:35 / 98:6** — *fī nāri* (3 ayat).
- **9:109 ↔ 9:35 / 98:6** — *fī nāri jahannama* (3 ayat).
- **9:109 ↔ 4:109 / 37:11 / 41:40** — *am man* (4 ayat).
- **9:110 ↔ 3:156 / 3:167 / 61:5** — *qulūbuhum wal-lahu* (4 ayat).

Detail lengkap di `paralel-9-106-110.out`.

## §9 Penutup

### §9.1 Rekap verifikasi (D-14882–D-14920)

| D | Butir | Hasil |
|---|---|---|
| D-14882 | Teks Arab (SHA per ayat; berkas COCOK) | ✓ |
| D-14883 | NTOK | 12 / 24 / 23 / 27 / 15 = 101 |
| D-14884 | Transliterasi (bentuk QAC dipakai) | ✓ (bentuk QAC dipakai) |
| D-14885 | Waqf | 8 |
| D-14886 | Codepoint (U+06E0 ×0, R-06) | U+06E0 ×0, R-06; Tanzil tatweel ×0 |
| D-14887 | Bimas (gagal) | gagal ke-210 |
| D-14888 | Bayna (404) | 404 |
| D-14889 | Saheeh | 1199 kar |
| D-14890 | R33 | 1468 kar |
| D-14891 | Pra-2019 | 1509 kar |
| D-14892 | Rasio difflib (kata) | ✓ (kata) |
| D-14893 | Tanda akhir ayat | ✓ |
| D-14894 | §3.5 DRAF | DRAF |
| D-14895 | QC v4 | kata 5/5; strict 2/5; strip-tatweel 5/5 |
| D-14896 | AQC | strip-06ED 4/5; strip-06ED+06E2 5/5; residu TIDAK ADA |
| D-14897 | D-5839/D-6039 | 1 lokus |
| D-14898 | Batas mushaf | halaman [203, 204], rukuk 168 |
| D-14899 | Morfologi | 101/101 |
| D-14900 | Akar/lema/berlema ganda | 47 akar; 51 lema |
| D-14901 | Akar baru lokus-pertama | h-w-r, j-r-f, ʾ-s-s (r-ṣ-d → 5:14 — K7) |
| D-14902 | Lokus DRAF | 10 |
| D-14903 | Saksi ẓarf | saksi 499, saksi 500 |
| D-14904 | Lema tanpa preseden QS 3–4 | 23 (QS 3–4); baru vs QS 3–8: 13 |
| D-14905 | Keputusan kelas | ✓ |
| D-14906 | Hitungan kelas | ✓ |
| D-14907 | Hamka TIDAK ADA | TIDAK ADA |
| D-14908 | Mishbah TIDAK ADA + F-334 | TIDAK ADA + F-334 95 |
| D-14909 | Panjang tafsir | Tahlili 11763 kar |
| D-14910 | Qurano | TERUKUR |
| D-14911 | D-1472 | 5/5 strong |
| D-14912 | Asbab (kandidat DRAF) | 1 kandidat DRAF |
| D-14913 | Qiraat (lokus DRAF) | 2 lokus DRAF |
| D-14914 | E8 tetap TERBUKA | tetap TERBUKA |
| D-14915 | D-1503 | tidak berubah |
| D-14916 | Rujukan BENAR | ✓ |
| D-14917 | Jebakan adaptasi skrip | ✓ |
| D-14918 | Geser blok Tahlili | TIDAK ADA |
| D-14919 | Bleed Shihab/Muntakhab | TIDAK ADA |
| D-14920 | Rekap serah terima | ✓ |

**Nomor D terakhir terpakai: D-14920; D-14921–D-14941 tidak terpakai (21 nomor).**

### §9.2 Pertanyaan terbuka

- **P1119 — §3.5 DRAF (Bimas): Kemenag 2019 tetap tidak dapat dibaca dari sumber primer (Bimas gagal ke-210); §3.5 memakai R33 (DRAF). Apakah status DRAF ini sudah cukup, atau ada sumber primer lain yang perlu dicoba?**
- **P1120 — Hamka QS 9 TIDAK ADA: hamka02.txt berakhir di penutup QS 4. Apakah ada sumber Hamka lain untuk QS 9, atau §5.1 tetap KOSONG?**
- **P1121 — Mishbah QS 9 TIDAK ADA: mishbah2.txt berakhir di tengah AYAT 153 QS 4. Apakah ada sumber Mishbah lain untuk QS 9, atau §5.2 tetap KOSONG?**
- **P1122 — Shihab/Muntakhab QS 9 bernada tafsir: rasio Shihab/R33-bersih rentang ini (lihat §5.7) — parafrasa/tafsir, bukan terjemahan kata-per-kata. Dicatat saja, atau D-1472 perlu ditandai berbeda untuk QS 9?**
- **P1123 — Qurano 9:106–110 selisih kecil vs Wajiz: rasio 0,9508 / 0,9648 / 0,9062 / 0,9514 / 0,9011 — seluruh selisih hanya spasi/tanda baca. Dicatat saja?**
- **P1124 — Qiraat 9:106 (murjauna/murjaʾuuna) dan 9:109 (jurufin/jurfin): dicatat DRAF saja, atau dilacak ke sumber qiraat primer?**
- **P1125 — (tidak terpakai di rentang ini).**
- **P1126 — (tidak terpakai di rentang ini).**
- **Q406 — nār: lab tidak konsisten (12 DRAF vs 7 TERVALIDASI); nāri 109:21 ditulis N DRAF per mayoritas. Perlu standardisasi lab?**
- **Q407 — yawmin 108:11 (N-temporal, y-w-m, TERVALIDASI — “min awwali yawmin”): dinomori sebagai saksi 501? DIPUTUSKAN pengguna 2026-12-08 (R-QS9-02(3)): TIDAK — 501 tetap tak dipakai.**
- **Q408 — awwal DRAF: awwali 108:10 lema awwal N DRAF. Setuju?**

### §9.3 Serah terima — QS 9 rentang 106–110 selesai

**Surah At-Tawbah (QS 9) rentang 106–110 selesai.** Rentang berikutnya: 9:111–115.
Hamka/Mishbah tetap KOSONG untuk QS 9; F-334 tetap 95.
Batas mushaf akhir rentang ini: halaman **204**, rukuk **168**, hizb **21**, rubʿ **81**, Juz **11**.
Slug Qurano `9-at-taubah` — 200 di rentang ini.
Saksi ẓarf bebas berikutnya: **502**. Nomor D berikutnya: **D-14942** (blok D-14882–D-14941; terakhir terpakai D-14920). Nomor P/Q berikutnya: **P1127, Q409**.
**Rekap angka:** NTOK 101 (12/24/23/27/15); karakter Arab 799; akar baru 4 (h-w-r, j-r-f, r-ṣ-d, ʾ-s-s); lokus DRAF 10; saksi baru 2 (saksi 499, saksi 500); waqf 8; D-1472 5/5 strong (terjemahan-saja) dan 5/5 (teks-utuh); Bimas gagal ke-210; Qurano TERUKUR.

### §9.4 Koreksi atas dossier lalu

Tidak ada koreksi atas dossier QS 8 maupun dossier QS 7. Catatan: tidak ada catatan tambahan.

Nilai awal yang dipakai (dari tugas): total lab 23.780 token (23.751 + 29 Fatihah); akar lab 855 (845 TERVALIDASI, 10 DRAF); D-1472 kumulatif terjemahan-saja 975/976, teks-utuh 278/279 (mentah 278/280); waqf total 1.717; Juz 10 s.d. 8:75 = 644; Bimas gagal kumulatif 188, lubang 926 ayat; F-334 = 95; E8 TERBUKA; D-48 KONFLIK. Semua angka kumulatif ditulis REKONSILIASI KOORDINATOR.

## Berkas kerja

- `fetch-9-106-110-web.py` / `fetch-9-106-110-web.out` — fetch QC/AQC/surahquran/qurano/Bimas/Bayna
- `fetch-9-106-110-qac.py` / `fetch-9-106-110-qac.log` — fetch QAC 101/101
- `parse-qac-9-106-110.py` / `parse-qac-9-106-110.out` — parse QAC → `morph-rows-9-106-110.json`
- `analisis-9-106-110.py` / `analisis-9-106-110.out` — analisis teks/waqf/codepoint → `morph-table-9-106-110.json`
- `analisis-tafsir-9-106-110.py` / `analisis-tafsir-9-106-110.out` — parse tafsir → `surahquran-9-106-110-parsed.json`
- `paralel-9-106-110.py` / `paralel-9-106-110.out` — paralelisme D-1503
- `d1472-ulang-9-106-110.py` / `d1472-ulang-9-106-110.out` / `d1472-ulang-9-106-110.json` — D-1472
- `qc-9-106-110/` — QC v4 (5 ayat)
- `qac-9-106-110/` — QAC mentah (101 lokus)
- `aqc-9-106.json`–`aqc-9-110.json`, `aqc-id-9-106.json`–`aqc-id-9-110.json` — AQC + pra-2019
- `surahquran-9-106.html`–`surahquran-9-110.html` — surahquran mentah
- `qurano-9-106.html`–`qurano-9-110.html` — Qurano mentah
- `bayna-9-106-110.html`, `bimas-9-106-110-webapi-verses.json`, `bimas-9-106-110-webapi-quran.json`, `bimas-9-106-110-attempt.json`, `bimas-site-9-106-110.html` — bukti Bimas/Bayna
- `morph-rows-9-106-110.json` (tanpa tambalan), `morph-table-9-106-110.json`, `surahquran-9-106-110-parsed.json`
- `prompt-crosscheck-gemini-9-106-110.md`, `prompt-crosscheck-openclaw-9-106-110.md` — prompt crosscheck (DITULIS saja, BELUM DIKIRIM)
