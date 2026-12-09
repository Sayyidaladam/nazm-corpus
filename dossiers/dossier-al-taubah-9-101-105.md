# Dossier QS 9 At-Tawbah 9:101–105

**Rentang:** 9:101–105 (5 ayat, Juz 11) · **Juz:** 11 · **Surah:** At-Tawbah (9)
**Tanggal kerja:** 8–9 Desember 2026 · **Status:** SELESAI (dossier) — crosscheck BELUM DIKIRIM

## §1 Pendahuluan

Rentang ini melanjutkan uraian tentang golongan-golongan manusia sesudah Tabuk: ayat 101 (munafik Badui di sekitar Madinah dan munafik Madinah yang pandai menyembunyikan kemunafikannya — Allah akan menyiksa mereka dua kali, lalu dikembalikan kepada azab yang besar), 102 (golongan keempat: mukmin yang berdosa, mengakui dosanya dan mencampur amal saleh dengan amal buruk — masih ada harapan tobatnya diterima), 103 (perintah mengambil zakat/sedekah dari harta mereka sebagai penyuci, dan doa Nabi menenangkan jiwa mereka), 104 (Allah menerima tobat dan sedekah hamba-Nya — pertanyaan sebagai penegasan/taqrīr), 105 (perintah beramal: Allah, Rasul, dan kaum mukmin akan melihat amal itu, lalu mereka dikembalikan kepada Yang Maha Mengetahui gaib dan nyata).

**Ringkasan angka rentang ini:**

| Ukuran | Nilai |
|---|---|
| Token (NTOK) | 22 / 17 / 16 / 16 / 16 = **87** |
| Karakter Arab (Tanzil) | 193 / 138 / 130 / 128 / 158 = **747** |
| Akar berbeda | 41 (49 lema; 6 akar berlema ganda: n-f-q, t-w-b, ʿ-dh-b, ʿ-l-m, ʿ-m-l, ṣ-l-w) |
| Akar BARU | **1 — ʿ-r-b** |
| Total akar lab | **REKONSILIASI KOORDINATOR** (+1 bila diterima) |
| Lokus DRAF | **7** (ʾ-l-h 6×, ṣ-l-w 1×) |
| Saksi ẓarf BARU | **0 — tidak ada**; 496–498 dialokasikan, 3 tidak terpakai |
| Waqf | 8 (ۖ ×5, ۗ ×1, ۚ ×2); tanpa ۞ = 8, dengan ۞ = 8 (۞ 0); kumulatif total **REKONSILIASI KOORDINATOR** |
| Mushaf | halaman **203**; rukuk **168**; hizb **21**, rubʿ **81**, juz **11** |
| F-334 | **95** (tetap; TIDAK TERUKUR untuk rentang ini — bukan +0) |
| D-1472 | rentang-lokal **5/5 strong** (terjemahan-saja) dan teks utuh **5/5**; kumulatif **REKONSILIASI KOORDINATOR** |
| D-1503 | **tidak berubah** (98/773, 97/772); paralel ayat-utuh baru: **TIDAK ADA** di rentang ini |
| Bimas | **gagal ke-209**; lubang **1031 ayat** (REKONSILIASI KOORDINATOR) |
| Bayna.co | MATI (404; md5 `233ad7e81c3b5b6aeaaa5eb37dc19820`) |
| Nomor D | **D-14822–D-14860** (39 butir); D-14861–D-14881 tidak terpakai (21 nomor) |

## §2 Metode

Sama seperti rentang lalu (dossier 8:1–5), dengan penekanan:

- **Teks Arab HANYA dari** `hidden_files/tanzil/quran-uthmani-txt2.txt`, diverifikasi SHA-256 byte-per-byte per ayat; salinan warisan tidak dipercaya, tidak ada transkripsi tangan. Berkas Tanzil SHA-256: `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` (COCOK). **§3.1 disalin programatis dari Tanzil** (digest dibangkitkan skrip, lalu diverifikasi byte-per-byte — pelajaran QS 7: 34 sel Arab ketikan tangan harus diperbaiki koordinator).
- **NTOK dihitung sendiri dari Tanzil dan disilang QC v4 SEBELUM fetch QAC; token waqf BUKAN kata; QS 9 TIDAK ADA basmalah** (baris Tanzil 9:1 dimulai *barāʾah*) — tidak ada pengurang basmalah; NTOK 22/17/16/16/16 = 87. QAC Leeds `wordmorphology.jsp` per lokus (87/87, bad = []), mentah disimpan di `qac-9-101-105/`, diparse ke `morph-rows-9-101-105.json`. Parser QAC menangani akar kuadriliteral — di rentang ini 0 lokus kuadriliteral, tetapi cabang parser tetap ada.
- **Terjemahan:** Kemenag 2019 + Saheeh International. Bimas dibaca langsung dan bukti gagalnya disimpan (403 terus). Quran.com resource 33 (R33) adalah redaksi ketiga, bukan Bimas 2019 — §3.5 diberi label DRAF. Transliterasi SKB 1987 (gabungan kata QAC, D-12925; tidak ada selisih skrip-vs-QAC yang dihitung terpisah untuk QS 9 — transliterasi ADALAH bentuk QAC).
- **Tafsir** Hamka/Quraish Shihab/Kemenag diringkas dengan kata sendiri; uraian tafsir kosong TIDAK diisi dari tafsir lain. Status TERVALIDASI/DRAF per akar. Saksi ẓarf per-lokus (kriteria R-QS8-06, diputuskan pengguna: lokus ẓarf berakar TERVALIDASI kelas LOC/T + N-temporal → saksi; T murni fungsi tanpa akar → BUKAN saksi; DRAF-bentuk → bukan; N-kelas ẓarf-makan yang berfungsi genitif → BUKAN saksi). Asbab TAHAN DRAF bila belum terverifikasi dari sumber primer (ILL ditunda atas keputusan pengguna 2026-12-08). Qiraat selain Hafs DRAF tanpa tabel varian (pola grep mencakup “membaca” selain “dibaca”). Akar baru diverifikasi 0-hit pola eksak `| akar |` (string count, BUKAN regex — jebakan ṣ/ṭ QS 7) atas seluruh berkas .md di hidden_files (KECUALI `dossier-al-taubah-9-*.md` yang ditulis paralel oleh pekerja lain) DAN dicek vs `morph-table-*.json` rentang lain (kunci `akar`) DAN `morph-rows-3-*.json` (kunci `root` — perbaikan bug warisan `roots_in_jsons`).
- **F-334** metode TERKUNCI (sensitif-tanda-baca, atas blok Mishbah UTUH termasuk terjemahan dan komentar — jangan hitung ulang rentang lalu). Tidak ada blok Mishbah untuk rentang ini, sehingga F-334 tidak dapat diukur; dicatat “tidak terukur”, BUKAN +0. **Normalisasi AQC** U+0621→U+0654 hanya per-lokus, tidak pernah global (D-5839/D-6039). Prosedur strip AQC: strip U+06ED + U+06E2; difflib autojunk=False.
- **D-1472 normalizer DIPERLUAS (putusan koordinator D-7482, 2026-12-02):** kupas apostrof/tanda kutip AWAL (`'`, `‘`, `"`, `“`) di samping koma penutup (D-7237) — berlaku ke depan; normalizer juga menyatukan `'` lurus → `’` kurva dan mengupas `“”"` di mana saja. D-1472 diukur atas teks Shihab/Muntakhab surahquran APA ADANYA dan atas bagian terjemahan saja (putusan D-7540) — di rentang ini "( 1)" 0×, sehingga teks utuh = terjemahan; lihat `d1472-ulang-9-101-105.py`.
- **Jebakan adaptasi skrip (T5/D-8663, rentang 6:26–30; T13/D-8727, rentang 6:31–35; T11, rentang 6:161–165; T11, rentang 7:1–5; T11, rentang 8:1–5):** (a) skrip QS 8 yang diadaptasi semula masih membaca `surahquran-8-{a}.html` / `qurano-8-{a}.html` — pola nama itu TIDAK tercakup penggantian string; (b) dict NTOK hardcoded — pola dengan spasi itu TIDAK tercakup penggantian string, sehingga run mati KeyError; (c) tuple tag Mishbah / daftar uji ukuran grup D-1503 / nilai dict NTOK di badan skrip — ketiganya tidak tercakup penggantian string bila hanya kunci yang diganti. **Diperiksa di rentang ini:** adaptasi dilakukan dengan transformasi Python eksplisit (bukan sed buta) + grep verifikasi `surahquran-8|qurano-8|aqc-8|qac-8|qc-8|QS 8|Surah 8` = 0 sisa di skrip baru; NTOK ditulis baru (bukan hasil sed). Dua bug generator tertangkap di rentang ini: (i) `.format()` atas templat berisi `{http_code}` melempar KeyError sesudah `open('w')` memotong berkas (berkas 0-byte) — diperbaiki dengan `.replace()` placeholder; (ii) `{{v}}`/`{{i}}` ganda lolos ke skrip hasil (nama berkas literal `{v}`) — diperbaiki dan skrip dibangkitkan ulang. QC-words sempat salah hitung (memakai `text_uthmani` yang None pada objek kata + menyertakan penanda `end`) — diperbaiki ke `char_type_name=='word'`. Lihat T-jebakan di §6.
- **Angka kumulatif:** rentang QS 9 lain berjalan paralel, sehingga total lab, total akar lab, D-1472 kumulatif, waqf kumulatif, dan Juz 11 TIDAK dapat diketahui dari rentang ini saja — semuanya ditulis **REKONSILIASI KOORDINATOR** dan hanya angka rentang-lokal yang dilaporkan. Keadaan berjalan sebelum QS 9 (untuk referensi, dari tugas): total lab 23.780 token (23.751 + 29 Fatihah); akar lab 855 (845 TERVALIDASI, 10 DRAF); D-1472 kumulatif terjemahan-saja 975/976, teks-utuh 278/279 (mentah 278/280); waqf total 1.717; Juz 10 s.d. 8:75 = 644; Bimas gagal kumulatif 188, lubang 926 ayat; F-334 = 95; E8 TERBUKA; D-48 KONFLIK. **Turunan rentang-lokal untuk koordinator (bukan klaim kumulatif):** +87 token; +1 akar baru (ʿ-r-b — ʿ-r-b dan r-ḥ-b juga diklaim pekerja paralel, lokus pertama REKONSILIASI KOORDINATOR); D-1472 lokal 5/5 (→ 980/981 terjemahan-saja bila diterima); waqf +8 (→ 1725 bila diterima).
- Perintah verifikasi exit-code-safe (`grep -c ... || true`, `diff ... || true` bila perbedaan diharapkan); nilai dari hitungan/output, bukan exit code.

## §3 Teks dan terjemahan

### §3.1 Teks Arab (Tanzil) dan transliterasi (D-14822–D-14824)

| Ayat | Arab (Tanzil, UTF-8) |
|---|---|
| 9:101 | وَمِمَّنْ حَوْلَكُم مِّنَ ٱلْأَعْرَابِ مُنَٰفِقُونَ ۖ وَمِنْ أَهْلِ ٱلْمَدِينَةِ ۖ مَرَدُوا۟ عَلَى ٱلنِّفَاقِ لَا تَعْلَمُهُمْ ۖ نَحْنُ نَعْلَمُهُمْ ۚ سَنُعَذِّبُهُم مَّرَّتَيْنِ ثُمَّ يُرَدُّونَ إِلَىٰ عَذَابٍ عَظِيمٍ |
| 9:102 | وَءَاخَرُونَ ٱعْتَرَفُوا۟ بِذُنُوبِهِمْ خَلَطُوا۟ عَمَلًا صَٰلِحًا وَءَاخَرَ سَيِّئًا عَسَى ٱللَّهُ أَن يَتُوبَ عَلَيْهِمْ ۚ إِنَّ ٱللَّهَ غَفُورٌ رَّحِيمٌ |
| 9:103 | خُذْ مِنْ أَمْوَٰلِهِمْ صَدَقَةً تُطَهِّرُهُمْ وَتُزَكِّيهِم بِهَا وَصَلِّ عَلَيْهِمْ ۖ إِنَّ صَلَوٰتَكَ سَكَنٌ لَّهُمْ ۗ وَٱللَّهُ سَمِيعٌ عَلِيمٌ |
| 9:104 | أَلَمْ يَعْلَمُوٓا۟ أَنَّ ٱللَّهَ هُوَ يَقْبَلُ ٱلتَّوْبَةَ عَنْ عِبَادِهِۦ وَيَأْخُذُ ٱلصَّدَقَٰتِ وَأَنَّ ٱللَّهَ هُوَ ٱلتَّوَّابُ ٱلرَّحِيمُ |
| 9:105 | وَقُلِ ٱعْمَلُوا۟ فَسَيَرَى ٱللَّهُ عَمَلَكُمْ وَرَسُولُهُۥ وَٱلْمُؤْمِنُونَ ۖ وَسَتُرَدُّونَ إِلَىٰ عَٰلِمِ ٱلْغَيْبِ وَٱلشَّهَٰدَةِ فَيُنَبِّئُكُم بِمَا كُنتُمْ تَعْمَلُونَ |

SHA-256 per ayat (dari berkas Tanzil, hex penuh — D-14822):
- 9:101 `f89c1cac77974de9b4fc267aed98b8df60327015f5adec266e2b500cddd173e5`
- 9:102 `e814f3603d59d24457910db8591d9070a5c52395cd6059eca1d291064403f17d`
- 9:103 `a55953a37fb765523914effa1e98fc6e4f5a497faf11f85689d75cab233d981e`
- 9:104 `9364a5c3b62524fd9c26cb70de8101be8aab4200ace93efa0b262c7687462c49`
- 9:105 `6fcc64d4c49c76d5fbb0548da361e694a8e92b449112848c75371fbd1d983981`

NTOK: 9:101 = 22 / 9:102 = 17 / 9:103 = 16 / 9:104 = 16 / 9:105 = 16 — **total 87** (D-14823; QS 9 TIDAK ADA basmalah — tidak ada pengurang; token waqf bukan kata).
Karakter Arab (Tanzil): 9:101 = 193 / 9:102 = 138 / 9:103 = 130 / 9:104 = 128 / 9:105 = 158 — **total 747**.
Surah 9 s.d. 9:105, Juz 11 s.d. 9:105, dan total lab = **REKONSILIASI KOORDINATOR**.

**Transliterasi (SKB 1987; bentuk token QAC dipakai — D-14824):**
- 9:101: *wamimman ḥawlakum mina l-aʿrābi munāfiqūna wamin ahli l-madīnati maradū ʿalā l-nifāqi lā taʿlamuhum naḥnu naʿlamuhum sanuʿadhibuhum marratayni thumma yuraddūna ilā ʿadhābin ʿaẓīmin*
- 9:102: *waākharūna iʿ'tarafū bidhunūbihim khalaṭū ʿamalan ṣāliḥan waākhara sayyi-an ʿasā l-lahu an yatūba ʿalayhim inna l-laha ghafūrun raḥīmun*
- 9:103: *khudh min amwālihim ṣadaqatan tuṭahhiruhum watuzakkīhim bihā waṣalli ʿalayhim inna ṣalataka sakanun lahum wal-lahu samīʿun ʿalīmun*
- 9:104: *alam yaʿlamū anna l-laha huwa yaqbalu l-tawbata ʿan ʿibādihi wayakhudhu l-ṣadaqāti wa-anna l-laha huwa l-tawābu l-raḥīmu*
- 9:105: *waquli iʿ'malū fasayarā l-lahu ʿamalakum warasūluhu wal-mu'minūna wasaturaddūna ilā ʿālimi l-ghaybi wal-shahādati fayunabbi-ukum bimā kuntum taʿmalūna*

**Waqf (D-14825):** 8 — ۖ ×5, ۗ ×1, ۚ ×2.
- 9:101: ۖ ×3, ۚ ×1.
- 9:102: ۚ ×1.
- 9:103: ۖ ×1, ۗ ×1.
- 9:104: tidak ada.
- 9:105: ۖ ×1.
Total waqf kumulatif = REKONSILIASI KOORDINATOR. Tanpa ۞ = 8; dengan ۞ = 8 (۞ 0 di rentang ini).

**Codepoint total rentang ini (D-14826):** syaddah 32, dagger-alif 9, waslah 18, maddah 1, sukun 39, U+06DF 5, fathatan 4, dammatan 5, kasratan 2, U+06E5 1, U+06E6 1, U+0621 2. **U+06E0 (dagger alif, R-06): 0** — tidak ada lokus U+06E0 di rentang ini (sudah masuk daftar CPS skrip analisis; hitungan 0 terverifikasi, bukan terlewat). U+06ED / U+06E2 / U+06E7 = 0 di Tanzil.
- 9:101: syaddah 8, dagger-alif 2, waslah 3, sukun 13, U+06DF 1, kasratan 2.
- 9:102: syaddah 5, dagger-alif 1, waslah 3, sukun 4, U+06DF 2, fathatan 3, dammatan 2, U+0621 2.
- 9:103: syaddah 6, dagger-alif 2, waslah 1, sukun 8, fathatan 1, dammatan 3.
- 9:104: syaddah 9, dagger-alif 1, waslah 6, maddah 1, sukun 6, U+06DF 1, U+06E6 1.
- 9:105: syaddah 4, dagger-alif 3, waslah 5, sukun 8, U+06DF 1, U+06E5 1.
Codepoint baru vs Surah 2: **[] (tidak ada)**. Rincian per kata: lihat `analisis-9-101-105.out` ("codepoint per kata").

### §3.2 Bimas (D-14827)

| Ukuran | Nilai |
|---|---|
| Bimas web-api verses (`/api/verses/9/1`) | 403, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — IDENTIK dengan rentang lalu |
| Bimas web-api quran (`/api/quran/9/1`) | 403, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a` — IDENTIK |
| Bimas attempt/site | 200, 4999 byte, md5 `1caa43f0912bba57f94bc772dec7c13a` — IDENTIK dengan rentang lalu |

**Bimas gagal ke-209**; **lubang 1031 ayat** (REKONSILIASI KOORDINATOR). Terjemahan Kemenag 2019 tetap TIDAK dapat dibaca dari sumber primer; §3.5 memakai R33 (DRAF).

### §3.3 Bayna.co (D-14828)

Bayna.co MATI: 404, 5417 byte, md5 `233ad7e81c3b5b6aeaaa5eb37dc19820` — sama di semua rentang QS 9 (bukti `bayna-9-101-105.html`).

### §3.4 Saheeh International (D-14829)

Mentah 281 / 250 / 224 / 197 / 225 = **1177 kar**; bersih sesudah strip `<sup>` sama **1119 kar**; `<sup>` 2.
- 9:101: "And among those around you of the bedouins are hypocrites, and [also] from the people of Madīnah. They have persisted in hypocrisy. You, [O Muḥammad], do not know them, [but] We know them. We will punish them twice [in this world]; then they will be returned to a great punishment."
- 9:102: "And [there are] others who have acknowledged their sins. They had mixed [i.e., polluted] a righteous deed with another that was bad.<sup foot_note=196423>1</sup> Perhaps Allāh will turn to them in forgiveness. Indeed, Allāh is Forgiving and Merciful."
- 9:103: "Take, [O Muḥammad], from their wealth a charity by which you purify them and cause them increase, and invoke [Allāh's blessings] upon them. Indeed, your invocations are reassurance for them. And Allāh is Hearing and Knowing."
- 9:104: "Do they not know that it is Allāh who accepts repentance from His servants and receives charities and that it is Allāh who is the Accepting of Repentance,<sup foot_note=196424>1</sup> the Merciful?"
- 9:105: "And say, "Do [as you will], for Allāh will see your deeds, and [so will] His Messenger and the believers. And you will be returned to the Knower of the unseen and the witnessed, and He will inform you of what you used to do.""

### §3.5 Terjemahan Kemenag 2019 (DRAF — Bimas tidak dapat dibaca) (D-14830–D-14834)

Karena Bimas gagal, teks di bawah ini adalah Quran.com resource 33 (R33) — redaksi ketiga, BUKAN Kemenag 2019 primer. **Status: DRAF** (P1111).

**R33 (tr33):** mentah 361 / 229 / 267 / 148 / 264 = **1269 kar**; bersih sama **1211 kar** (`<sup>` 2) (D-14830).
- 9:101: "Dan di antara orang-orang Arab Badui yang (tinggal) di sekitarmu, ada orang-orang munafik. Dan di antara penduduk Madinah (ada juga orang-orang munafik), mereka keterlaluan dalam kemunafikannya. Engkau (Muhammad) tidak mengetahui mereka, tetapi Kami mengetahuinya. Nanti mereka akan Kami siksa dua kali, kemudian mereka akan dikembalikan kepada azab yang besar."
- 9:102: "Dan (ada pula) orang lain yang mengakui dosa-dosa mereka, mereka mencampuradukkan pekerjaan yang baik dengan pekerjaan lain yang buruk. Mudah-mudahan Allah menerima tobat mereka. Sesungguhnya Allah Maha Pengampun, Maha Penyayang."
- 9:103: "Ambillah zakat dari harta mereka, guna membersihkan<sup foot_note=135327>1</sup> dan menyucikan<sup foot_note=135328>2</sup> mereka, dan berdoalah untuk mereka. Sesungguhnya doamu itu (menumbuhkan) ketenteraman jiwa bagi mereka. Allah Maha Mendengar, Maha Mengetahui."
- 9:104: "Tidakkah mereka mengetahui, bahwa Allah menerima tobat hamba-hamba-Nya dan menerima zakat(nya), dan bahwa Allah Maha Penerima tobat, Maha Penyayang?"
- 9:105: "Dan katakanlah, "Bekerjalah kamu, maka Allah akan melihat pekerjaanmu, begitu juga Rasul-Nya dan orang-orang mukmin, dan kamu akan dikembalikan kepada (Allah) Yang Mengetahui yang gaib dan yang nyata, lalu diberitakan-Nya kepada kamu apa yang telah kamu kerjakan.""

**Pra-2019 (AQC id.indonesian):** 341 / 240 / 241 / 163 / 266 = **1251 kar** (D-14831).
- 9:101: "Di antara orang-orang Arab Badwi yang di sekelilingmu itu, ada orang-orang munafik; dan (juga) di antara penduduk Madinah. Mereka keterlaluan dalam kemunafikannya. Kamu (Muhammad) tidak mengetahui mereka, (tetapi) Kamilah yang mengetahui mereka. Nanti mereka akan Kami siksa dua kali kemudian mereka akan dikembalikan kepada azab yang besar."
- 9:102: "Dan (ada pula) orang-orang lain yang mengakui dosa-dosa mereka, mereka mencampurbaurkan pekerjaan yang baik dengan pekerjaan lain yang buruk. Mudah-mudahan Allah menerima taubat mereka. Sesungguhnya Allah Maha Pengampun lagi maha Penyayang."
- 9:103: "Ambillah zakat dari sebagian harta mereka, dengan zakat itu kamu membersihkan dan mensucikan mereka dan mendoalah untuk mereka. Sesungguhnya doa kamu itu (menjadi) ketenteraman jiwa bagi mereka. Dan Allah Maha Mendengar lagi Maha Mengetahui."
- 9:104: "Tidaklah mereka mengetahui, bahwasanya Allah menerima taubat dari hamba-hamba-Nya dan menerima zakat dan bahwasanya Allah Maha Penerima taubat lagi Maha Penyayang?"
- 9:105: "Dan Katakanlah: "Bekerjalah kamu, maka Allah dan Rasul-Nya serta orang-orang mukmin akan melihat pekerjaanmu itu, dan kamu akan dikembalikan kepada (Allah) Yang Mengetahui akan yang ghaib dan yang nyata, lalu diberitakan-Nya kepada kamu apa yang telah kamu kerjakan."

**Rasio difflib R33-bersih vs pra-2019 (kata, autojunk=False):** 0.6458 / 0.8197 / 0.6557 / 0.65 / 0.72 (D-14832). Metode: `difflib.SequenceMatcher(None, r33_bersih.split(), pra.split(), autojunk=False).ratio()` atas kata — CATATAN: dossier QS 8/9 awal memakai rasio karakter; angka di sini adalah rasio kata dan TIDAK dapat dibandingkan langsung dengan rasio karakter dossier 8:1–5.
**Tanda akhir ayat (6 karakter terakhir):** 9:101 `besar.` vs `besar.` / 9:102 `ayang.` vs `ayang.` / 9:103 `tahui.` vs `tahui.` / 9:104 `ayang?` vs `ayang?` / 9:105 `akan."` vs `jakan.` (D-14833).

Perbedaan pokok R33 vs pra-2019 per ayat:
- 9:101: R33 “Dan di” vs pra “Di”; R33 “Badui” vs pra “Badwi”; R33 “(tinggal)” vs pra (tidak ada); R33 “sekitarmu,” vs pra “sekelilingmu itu,”; R33 “munafik. Dan” vs pra “munafik; dan (juga)”.
- 9:102: R33 “orang” vs pra “orang-orang”; R33 “mencampuradukkan” vs pra “mencampurbaurkan”; R33 “tobat” vs pra “taubat”; R33 “Pengampun, Maha” vs pra “Pengampun lagi maha”.
- 9:103: R33 (tidak ada) vs pra “sebagian”; R33 “guna membersihkan<sup foot_note=135327>1</sup>” vs pra “dengan zakat itu kamu membersihkan”; R33 “menyucikan<sup foot_note=135328>2</sup> mereka,” vs pra “mensucikan mereka”; R33 “berdoalah” vs pra “mendoalah”; R33 “doamu” vs pra “doa kamu”.
- 9:104: R33 “Tidakkah” vs pra “Tidaklah”; R33 “bahwa” vs pra “bahwasanya”; R33 “tobat” vs pra “taubat dari”; R33 “zakat(nya),” vs pra “zakat”; R33 “bahwa” vs pra “bahwasanya”.
- 9:105: R33 “katakanlah,” vs pra “Katakanlah:”; R33 (tidak ada) vs pra “dan Rasul-Nya serta orang-orang mukmin”; R33 “pekerjaanmu, begitu juga Rasul-Nya dan orang-orang mukmin,” vs pra “pekerjaanmu itu,”; R33 (tidak ada) vs pra “akan”; R33 “gaib” vs pra “ghaib”.

### §3.6 QC v4 dan AQC (D-14835–D-14838)

**QC v4 (D-14835):** kata murni COCOK 5/5; strict 1/5; **5/5 sesudah strip tatweel**. Tatweel QC total 5 vs Tanzil 0.
- 9:101: QC tatweel=1 TNZ tatweel=0 strict=False strip-tatweel=True; kata 5 *مُنَـٰفِقُونَ*.
- 9:102: QC tatweel=1 TNZ tatweel=0 strict=False strip-tatweel=True; kata 6 *صَـٰلِحًا*.
- 9:103: QC tatweel=0 TNZ tatweel=0 strict=True strip-tatweel=True.
- 9:104: QC tatweel=1 TNZ tatweel=0 strict=False strip-tatweel=True; kata 11 *ٱلصَّدَقَـٰتِ*.
- 9:105: QC tatweel=2 TNZ tatweel=0 strict=False strip-tatweel=True; kata 10 *عَـٰلِمِ*, 12 *وَٱلشَّهَـٰدَةِ*.

**AQC (D-14836):** U+06ED **5 vs 0**; U+06E2 **1 vs 0**; U+06E6 1 vs 1; tatweel 0 vs 0; U+0621 **2 vs 2**; U+0654 0 vs 0; U+06DF 5 vs 5; **U+06E0 0 vs 0**. Strip-06ED **4/5**; strip-06ED+06E2 **5/5**; +tatweel 5/5; normBOTH 5/5. **Residu pasca-strip: TIDAK ADA**.
- 9:101: AQC strip-06ED=False strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=0 06E2=1 0621=0 tat=0 0654=0 | TNZ 06ED=0 06E2=0 0621=0 tat=0 0654=0 06E6=0).
- 9:102: AQC strip-06ED=True strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=3 06E2=0 0621=2 tat=0 0654=0 | TNZ 06ED=0 06E2=0 0621=2 tat=0 0654=0 06E6=0).
- 9:103: AQC strip-06ED=True strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=2 06E2=0 0621=0 tat=0 0654=0 | TNZ 06ED=0 06E2=0 0621=0 tat=0 0654=0 06E6=0).
- 9:104: AQC strip-06ED=True strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=0 06E2=0 0621=0 tat=0 0654=0 | TNZ 06ED=0 06E2=0 0621=0 tat=0 0654=0 06E6=1).
- 9:105: AQC strip-06ED=True strip-06ED+06E2=True strip-06ED+06E2+tatweel=True normBOTH+strip=True (AQC 06ED=0 06E2=0 0621=0 tat=0 0654=0 | TNZ 06ED=0 06E2=0 0621=0 tat=0 0654=0 06E6=0).

**D-5839/D-6039 HIDUP di 2 lokus (D-14837):** normalisasi satu-arah U+0621→U+0654 atas AQC saja akan MERUSAK lokus ini, karena kedua sumber sepakat memakai U+0621: 9:102 kata 1 *waākharūna*; 9:102 kata 7 *waākhara*.

**Batas mushaf (D-14838):** QC + AQC sepakat 5/5 — 9:101: halaman 203, ruku 168, hizb 21, rubʿ 81, juz 11; 9:102: halaman 203, ruku 168, hizb 21, rubʿ 81, juz 11; 9:103: halaman 203, ruku 168, hizb 21, rubʿ 81, juz 11; 9:104: halaman 203, ruku 168, hizb 21, rubʿ 81, juz 11; 9:105: halaman 203, ruku 168, hizb 21, rubʿ 81, juz 11.

## §4 Morfologi (QAC Leeds)

### §4.1 Ringkasan morfologi (D-14839–D-14840)

**87/87 kata dimorfologi; mismatch kata-vs-tokenline []; mismatch fungsi-vs-akar [].**
- 9:101: berkonten 14 (T14 D0), fungsi 8.
- 9:102: berkonten 14 (T12 D2), fungsi 3.
- 9:103: berkonten 11 (T9 D2), fungsi 5.
- 9:104: berkonten 10 (T8 D2), fungsi 6.
- 9:105: berkonten 14 (T13 D1), fungsi 2.
**Total: 63 berkonten (56 T + 7 D) + 24 fungsi = 87.**

**41 akar berbeda; 49 lema; 6 akar berlema ganda:** n-f-q (munāfiq, nifāq), t-w-b (tawbah, tawwāb, tāba), ʿ-dh-b (ʿadhdhaba, ʿadhāb), ʿ-l-m (ʿalima, ʿalīm, ʿālim), ʿ-m-l (ʿamal, ʿamila), ṣ-l-w (ṣallā, ṣalāh).

Kelas berkonten: ADJ 4, N 30, PN 6, V 23. Kelas fungsi: ACC 3, CONJ 3, INTG 1, NEG 1, P 11, PRON 3, REM 1, SUB 1.

### §4.2 Akar baru lokus-pertama: 0 (D-14841)

**Akar BARU lokus-pertama: 0 — ʿ-r-b** (101:4 *l-aʿrābi*) BUKAN baru di rentang ini; lokus pertama QS 9 adalah 90:4 (rentang 18). Verifikasi 3 lapis (berlaku vs QS 3–8):
- 0-hit pola eksak `| ʿ-r-b |` atas berkas .md di hidden_files (string count, bukan regex — bebas jebakan ṣ/ṭ QS 7; KECUALI `dossier-al-taubah-9-*.md` yang ditulis paralel oleh pekerja lain).
- TIDAK ADA di `morph-table-*.json` rentang lain (cek silang atas seluruh JSON morfologi QS 3–8, kunci `akar`; total 857 akar berbeda di sana).
- TIDAK ADA di `morph-rows-3-*.json` (kunci `root`, 465 akar berbeda; juga dicek vs `morph-rows-4..8`, 854 akar — 0 hit).
- **ʿ-r-b**: 9:101:4 *l-aʿrābi* (lema aʿrāb, N, TERVALIDASI) — lokus kedua di QS 9.
- DIPUTUSKAN koordinator (K7): lokus pertama ʿ-r-b adalah 90:4 (rentang 18); akar baru lokus-pertama rentang ini = 0.
- Total akar lab menjadi REKONSILIASI KOORDINATOR (total akhir QS 9: 890 — lihat rekonsiliasi-qs9.md §1).

### §4.3 Lokus DRAF (D-14842)

**Lokus DRAF: 7.**
- 102:10 *l-lahu* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 102:15 *l-laha* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 103:11 *ṣalataka* (ṣ-l-w, N, lema ṣalāh) — DRAF.
- 103:14 *wal-lahu* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 104:4 *l-laha* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 104:13 *l-laha* (ʾ-l-h, PN, lema Allāh) — DRAF.
- 105:4 *l-lahu* (ʾ-l-h, PN, lema Allāh) — DRAF.
56 lokus berkonten lainnya TERVALIDASI.

### §4.4 Saksi ẓarf (D-14843)

**Saksi ẓarf BARU: 0.**
**Bukan saksi:** 101:2 *ḥawlakum* = N (lema *ḥawl*, TERVALIDASI) — N-kelas ẓarf-makan genitif (R-QS8-06).
Saksi 496–498 dialokasikan; 3 tidak terpakai; bebas berikutnya 499.

### §4.5 Lema tanpa preseden di tabel morfologi QS 3–4 (D-14844)

**17 lema tanpa preseden di tabel morfologi QS 3–4:** aʿrāb, dhanb, iʿtarafa, khalaṭa, madīnah, marada, marrah, nabbaʾa, nifāq, qabila, sakan, sayyiʾ, shahādah, ʿamal, ʿālim, ḥawl, ṭahhara.
Sudah ada di QS 5–8 (1): madīnah. **Benar-benar baru vs QS 3–8 (8):** aʿrāb, iʿtarafa, khalaṭa, marada, nifāq, qabila, sayyiʾ, ḥawl.

### §4.6 Keputusan kelas (D-14845)

- 101:1 *wamimman* — REM; 101:2 *ḥawlakum* ḥawl N; 101:3 *mina* — P; 101:4 *l-aʿrābi* aʿrāb N; 101:5 *munāfiqūna* munāfiq N; 101:6 *wamin* — CONJ; 101:7 *ahli* ahl N; 101:8 *l-madīnati* madīnah N; 101:9 *maradū* marada V; 101:10 *ʿalā* — P; 101:11 *l-nifāqi* nifāq N; 101:12 *lā* — NEG; 101:13 *taʿlamuhum* ʿalima V; 101:14 *naḥnu* — PRON; 101:15 *naʿlamuhum* ʿalima V; 101:16 *sanuʿadhibuhum* ʿadhdhaba V; 101:17 *marratayni* marrah N; 101:18 *thumma* — CONJ; 101:19 *yuraddūna* radda V; 101:20 *ilā* — P; 101:21 *ʿadhābin* ʿadhāb N; 101:22 *ʿaẓīmin* ʿaẓīm ADJ.
- 102:1 *waākharūna* ākhar N (OV-manual TERVALIDASI (mayoritas akar-lema DRAF — OV menang)); 102:2 *iʿ'tarafū* iʿtarafa V; 102:3 *bidhunūbihim* dhanb N; 102:4 *khalaṭū* khalaṭa V; 102:5 *ʿamalan* ʿamal N; 102:6 *ṣāliḥan* ṣāliḥ N; 102:7 *waākhara* ākhar N (OV-manual TERVALIDASI (mayoritas akar-lema DRAF — OV menang)); 102:8 *sayyi-an* sayyiʾ ADJ; 102:9 *ʿasā* ʿasā V; 102:10 *l-lahu* Allāh PN; 102:11 *an* — SUB; 102:12 *yatūba* tāba V; 102:13 *ʿalayhim* — P; 102:14 *inna* — ACC; 102:15 *l-laha* Allāh PN; 102:16 *ghafūrun* ghafūr N; 102:17 *raḥīmun* raḥīm ADJ.
- 103:1 *khudh* akhadha V; 103:2 *min* — P; 103:3 *amwālihim* amwāl N; 103:4 *ṣadaqatan* ṣadaqah N; 103:5 *tuṭahhiruhum* ṭahhara V; 103:6 *watuzakkīhim* zakkā V; 103:7 *bihā* — P; 103:8 *waṣalli* ṣallā V; 103:9 *ʿalayhim* — P; 103:10 *inna* — ACC; 103:11 *ṣalataka* ṣalāh N (lema ṣalāh N DRAF (perluasan A11)); 103:12 *sakanun* sakan N; 103:13 *lahum* — P; 103:14 *wal-lahu* Allāh PN; 103:15 *samīʿun* samīʿ N; 103:16 *ʿalīmun* ʿalīm N.
- 104:1 *alam* — INTG; 104:2 *yaʿlamū* ʿalima V; 104:3 *anna* — ACC; 104:4 *l-laha* Allāh PN; 104:5 *huwa* — PRON; 104:6 *yaqbalu* qabila V; 104:7 *l-tawbata* tawbah N; 104:8 *ʿan* — P; 104:9 *ʿibādihi* ʿabd N; 104:10 *wayakhudhu* akhadha V; 104:11 *l-ṣadaqāti* ṣadaqah N; 104:12 *wa-anna* — CONJ; 104:13 *l-laha* Allāh PN; 104:14 *huwa* — PRON; 104:15 *l-tawābu* tawwāb N; 104:16 *l-raḥīmu* raḥīm ADJ.
- 105:1 *waquli* qāla V; 105:2 *iʿ'malū* ʿamila V; 105:3 *fasayarā* raʾā V; 105:4 *l-lahu* Allāh PN; 105:5 *ʿamalakum* ʿamal N; 105:6 *warasūluhu* rasūl N; 105:7 *wal-mu'minūna* muʾmin N; 105:8 *wasaturaddūna* radda V; 105:9 *ilā* — P; 105:10 *ʿālimi* ʿālim N; 105:11 *l-ghaybi* ghayb N; 105:12 *wal-shahādati* shahādah N; 105:13 *fayunabbi-ukum* nabbaʾa V; 105:14 *bimā* — P; 105:15 *kuntum* kāna V; 105:16 *taʿmalūna* ʿamila V.

### §4.7 Tabel morfologi per lokus (kata | lema | kelas | status) (D-14846)

**9:101:** 1 wamimman | — | REM | F; 2 ḥawlakum | ḥawl | N | T; 3 mina | — | P | F; 4 l-aʿrābi | aʿrāb | N | T; 5 munāfiqūna | munāfiq | N | T; 6 wamin | — | CONJ | F; 7 ahli | ahl | N | T; 8 l-madīnati | madīnah | N | T; 9 maradū | marada | V | T; 10 ʿalā | — | P | F; 11 l-nifāqi | nifāq | N | T; 12 lā | — | NEG | F; 13 taʿlamuhum | ʿalima | V | T; 14 naḥnu | — | PRON | F; 15 naʿlamuhum | ʿalima | V | T; 16 sanuʿadhibuhum | ʿadhdhaba | V | T; 17 marratayni | marrah | N | T; 18 thumma | — | CONJ | F; 19 yuraddūna | radda | V | T; 20 ilā | — | P | F; 21 ʿadhābin | ʿadhāb | N | T; 22 ʿaẓīmin | ʿaẓīm | ADJ | T
**9:102:** 1 waākharūna | ākhar | N | T; 2 iʿ'tarafū | iʿtarafa | V | T; 3 bidhunūbihim | dhanb | N | T; 4 khalaṭū | khalaṭa | V | T; 5 ʿamalan | ʿamal | N | T; 6 ṣāliḥan | ṣāliḥ | N | T; 7 waākhara | ākhar | N | T; 8 sayyi-an | sayyiʾ | ADJ | T; 9 ʿasā | ʿasā | V | T; 10 l-lahu | Allāh | PN | D; 11 an | — | SUB | F; 12 yatūba | tāba | V | T; 13 ʿalayhim | — | P | F; 14 inna | — | ACC | F; 15 l-laha | Allāh | PN | D; 16 ghafūrun | ghafūr | N | T; 17 raḥīmun | raḥīm | ADJ | T
**9:103:** 1 khudh | akhadha | V | T; 2 min | — | P | F; 3 amwālihim | amwāl | N | T; 4 ṣadaqatan | ṣadaqah | N | T; 5 tuṭahhiruhum | ṭahhara | V | T; 6 watuzakkīhim | zakkā | V | T; 7 bihā | — | P | F; 8 waṣalli | ṣallā | V | T; 9 ʿalayhim | — | P | F; 10 inna | — | ACC | F; 11 ṣalataka | ṣalāh | N | D; 12 sakanun | sakan | N | T; 13 lahum | — | P | F; 14 wal-lahu | Allāh | PN | D; 15 samīʿun | samīʿ | N | T; 16 ʿalīmun | ʿalīm | N | T
**9:104:** 1 alam | — | INTG | F; 2 yaʿlamū | ʿalima | V | T; 3 anna | — | ACC | F; 4 l-laha | Allāh | PN | D; 5 huwa | — | PRON | F; 6 yaqbalu | qabila | V | T; 7 l-tawbata | tawbah | N | T; 8 ʿan | — | P | F; 9 ʿibādihi | ʿabd | N | T; 10 wayakhudhu | akhadha | V | T; 11 l-ṣadaqāti | ṣadaqah | N | T; 12 wa-anna | — | CONJ | F; 13 l-laha | Allāh | PN | D; 14 huwa | — | PRON | F; 15 l-tawābu | tawwāb | N | T; 16 l-raḥīmu | raḥīm | ADJ | T
**9:105:** 1 waquli | qāla | V | T; 2 iʿ'malū | ʿamila | V | T; 3 fasayarā | raʾā | V | T; 4 l-lahu | Allāh | PN | D; 5 ʿamalakum | ʿamal | N | T; 6 warasūluhu | rasūl | N | T; 7 wal-mu'minūna | muʾmin | N | T; 8 wasaturaddūna | radda | V | T; 9 ilā | — | P | F; 10 ʿālimi | ʿālim | N | T; 11 l-ghaybi | ghayb | N | T; 12 wal-shahādati | shahādah | N | T; 13 fayunabbi-ukum | nabbaʾa | V | T; 14 bimā | — | P | F; 15 kuntum | kāna | V | T; 16 taʿmalūna | ʿamila | V | T

Kelas per ayat: 9:101 berkonten ADJ 1, N 8, V 5; fungsi CONJ 2, NEG 1, P 3, PRON 1, REM 1 — 9:102 berkonten ADJ 2, N 6, PN 2, V 4; fungsi ACC 1, P 1, SUB 1 — 9:103 berkonten N 6, PN 1, V 4; fungsi ACC 1, P 4 — 9:104 berkonten ADJ 1, N 4, PN 2, V 3; fungsi ACC 1, CONJ 1, INTG 1, P 1, PRON 2 — 9:105 berkonten N 6, PN 1, V 7; fungsi P 2. (D-14846)

Sumber: `morph-table-9-101-105.json` (87 baris; berasal dari `morph-rows-9-101-105.json` tanpa tambalan). Kelas mengikuti mayoritas preseden per kata (bukan tag pertama QAC semata — lihat §4.6); lema mengikuti lema QAC dengan keputusan §4.6. (D = DRAF, T = TERVALIDASI, F = fungsi.)

## §5 Perbandingan tafsir (Hamka / Quraish Shihab / Kemenag)

### §5.1 Hamka: TIDAK ADA (D-14847)

- hamka02 len raw=2399280 len norm=2341705
- Hamka 'Taubah' sesudah RAW 2398060 (akhir QS 4): 0 | 'Tawbah': 0 | 'At-Taubah': 0
- Hamka '(pangkal ayat 1)' seluruh berkas: 1 | posisi: [949933]
- Hamka '(pangkal ayat 101)' seluruh berkas: 2 | '(ujung ayat 101)' : 2 | '(ayat 101).' : 0
-    posisi '(pangkal ayat 101)': [447350, 1844672] (semua harus < 2398060 = akhir QS 4)
- Hamka '(pangkal ayat 102)' seluruh berkas: 2 | '(ujung ayat 102)' : 2 | '(ayat 102).' : 0
-    posisi '(pangkal ayat 102)': [449443, 1886947] (semua harus < 2398060 = akhir QS 4)
- Hamka '(pangkal ayat 103)' seluruh berkas: 1 | '(ujung ayat 103)' : 1 | '(ayat 103).' : 0
-    posisi '(pangkal ayat 103)': [1893270] (semua harus < 2398060 = akhir QS 4)
- Hamka '(pangkal ayat 104)' seluruh berkas: 2 | '(ujung ayat 104)' : 2 | '(ayat 104).' : 0
-    posisi '(pangkal ayat 104)': [457441, 1919810] (semua harus < 2398060 = akhir QS 4)
- Hamka '(pangkal ayat 105)' seluruh berkas: 2 | '(ujung ayat 105)' : 1 | '(ayat 105).' : 0
-    posisi '(pangkal ayat 105)': [492280, 1935806] (semua harus < 2398060 = akhir QS 4)
- Hamka 'Surat At-Taubah (Ayat' seluruh berkas: 0 | 'Surat at-Taubah': 2
- Hamka 'Taubah' seluruh berkas: 6 | posisi: [75436, 372600, 722296, 722656, 723688, 1613050]
- mishbah2.txt len=1385717 (berakhir di tengah AYAT 153 QS 4; Mishbah QS 9 TIDAK ADA di sumber lokal)
- Mishbah 'AYAT 101' (batas kata) di seluruh berkas: 2 | posisi: [1222863, 1222885]
- Mishbah 'AYAT 102' (batas kata) di seluruh berkas: 2 | posisi: [381060, 1226366]
- Mishbah 'AYAT 103' (batas kata) di seluruh berkas: 2 | posisi: [384877, 1230840]
- Mishbah 'AYAT 104' (batas kata) di seluruh berkas: 2 | posisi: [393035, 1233848]
- Mishbah 'AYAT 105' (batas kata) di seluruh berkas: 3 | posisi: [403113, 1236038, 1236060]
- F-334: TIDAK TERUKUR untuk rentang 9:101-105 (tidak ada blok Mishbah; D-5330) — TETAP 95, BUKAN +0

§5.1 KOSONG — jangan diisi dari tafsir lain (P1112).

### §5.2 Quraish Shihab (Mishbah): TIDAK ADA (D-14848)

- mishbah2.txt len=1385717 (berakhir di tengah AYAT 153 QS 4; Mishbah QS 9 TIDAK ADA di sumber lokal)
- Mishbah 'AYAT 101' (batas kata) di seluruh berkas: 2 | posisi: [1222863, 1222885]
- Mishbah 'AYAT 102' (batas kata) di seluruh berkas: 2 | posisi: [381060, 1226366]
- Mishbah 'AYAT 103' (batas kata) di seluruh berkas: 2 | posisi: [384877, 1230840]
- Mishbah 'AYAT 104' (batas kata) di seluruh berkas: 2 | posisi: [393035, 1233848]
- Mishbah 'AYAT 105' (batas kata) di seluruh berkas: 3 | posisi: [403113, 1236038, 1236060]

§5.2 KOSONG — jangan diisi dari tafsir lain (P1113). **F-334 tetap 95, TIDAK TERUKUR** untuk rentang ini.

### §5.3 Tafsir Kemenag — Tahlili (D-14849)

Total **13004 kar / 1805 kata** (1897 / 3782 / 3067 / 1512 / 2746 kar; 261 / 532 / 426 / 206 / 380 kata); kar Arab 62.

- **9:101 (1897 kar; Arab 0):** Sesudah menyebut tiga golongan mukmin sejati, ayat ini menyebut golongan munafik — dari Badui sekitar Madinah maupun dari penduduk Madinah sendiri — sebagai lawan yang kontras. Menurut al-Baghawī, munafik Badui itu dari Bani Muzainah, Juhainah, Asyjaʿ, Aslam, dan Ghifār; munafik Madinah dari Aus dan Khazraj. Mereka sangat keterlaluan dan sangat pandai menyembunyikan kemunafikannya sehingga sulit diketahui Rasul dan kaum Muslimin; Nabi pun tidak mengetahui mereka, tetapi Allah mengetahuinya. Azab dua kali: di dunia berupa kesengsaraan batin dan pedihnya kematian, di akhirat azab dahsyat di kerak Jahanam. Disimpulkan dua kelompok munafik: yang dapat diketahui dari sikap/ucapan, dan yang sangat pandai menyembunyikan sehingga sukar diketahui.
- **9:102 (3782 kar; Arab 0):** Golongan keempat: mukmin yang berdosa, bukan munafik, bukan pula as-Sābiqūnal Awwalūn maupun pengikut mereka — mereka mengakui dosanya dengan jujur dan mencampur amal baik dengan amal buruk. Keburukan mereka antara lain mangkir dari Tabuk tanpa uzur yang dibenarkan, bukan karena lemah/sakit, tanpa alasan bohong seperti munafik, dan tanpa minta izin seperti orang ragu — namun mereka menyadari kesalahan itu dan takut kepada Allah. Tobat yang benar menuntut pengetahuan akan buruknya dosa, rasa takut akan murka Allah, tekad tidak mengulangi, dan usaha berbuat kebajikan. Masih ada harapan tobat mereka diterima karena Allah Maha Pengampun lagi Maha Penyayang. Menurut satu riwayat, ayat ini turun tentang enam orang yang mangkir dari Tabuk — Abu Lubabah, Aus bin Ṡaʿlabah, Wadīʿah bin Ḥażżam, Kaʿab bin Malik, Murarah bin Rabiʿ, Hilal bin Umayyah — tiga di antaranya (Abu Lubabah, Aus, Ṡaʿlabah) mengikatkan diri pada tiang masjid sampai Nabi melepaskan mereka sesudah ayat ini turun. Ibnu Kaṡir: isinya berlaku umum bagi semua pendosa yang mencampur amal baik-buruk lalu bertobat.
- **9:103 (3067 kar; Arab 62):** Perintah kepada Rasul sebagai pemimpin untuk mengambil sebagian harta mereka sebagai sedekah/zakat — bukti kebenaran tobat mereka, membersihkan diri dari dosa mangkir dan dari sifat cinta harta, kikir, dan tamak; zakat juga membersihkan harta dari hak orang lain yang tercampur di dalamnya dan mendatangkan keberkahan. Walaupun perintah ini lahirnya ditujukan kepada Rasul dan turunnya berkenaan dengan Abu Lubabah dan kawan-kawannya, hukumnya berlaku bagi semua pemimpin/penguasa untuk memungut dan membagi zakat. Sesudah itu Rasul (dan setiap pemimpin) diperintahkan mendoakan pembayar zakat — doa itu menenangkan jiwa mereka dan menumbuhkan keyakinan bahwa tobat mereka diterima; dikutip doa “ājaraka llāhu fīmā aʿṭayta wa bāraka laka fīmā abqayta”. Allah Maha Mendengar ucapan dan Maha Mengetahui isi hati mereka, termasuk penyesalan dan kegelisahan mereka.
- **9:104 (1512 kar; Arab 0):** Dorongan bagi hamba yang menyadari kesalahannya untuk bertobat dan bersedekah guna menghapus dosa; siapa bertobat, Allah menerima tobatnya, dan siapa bersedekah ikhlas, Allah menerima sedekahnya sebagai amal saleh dan memberinya ganjaran. Bentuk pertanyaan di sini adalah kebiasaan bahasa Arab untuk menetapkan dan menegaskan suatu pengertian — kepastian bahwa Allah menerima tobat orang yang insaf dan sedekah yang diberikan karena mengharap rida-Nya semata. Ayat ini juga celaan keras terhadap orang bersalah yang tidak mengakui kesalahannya, tidak mau bertobat, dan tidak mau berbuat kebajikan untuk menghapus dosanya. Allah Maha Penerima Tobat lagi Maha Pengasih — sifat yang tetap bagi-Nya, Sunnah yang berlaku selama-lamanya.
- **9:105 (2746 kar; Arab 0):** Perintah kepada Rasul agar mengatakan kepada kaum Muslimin yang mau bertobat dan membersihkan diri dengan sedekah, zakat, dan amal saleh sebanyak-banyaknya: Allah, Rasul-Nya, dan kaum mukmin lainnya akan melihat dan menilai amal-amal itu, lalu mereka dikembalikan ke akhirat untuk diberi ganjaran. Jangan merasa cukup dengan tobat, zakat, sedekah, dan salat semata — kerjakan semua yang diperintahkan. Amal kebajikan yang dilihat kaum Muslimin akan dicontoh, dan yang menjadi panutan mendapat pahala berlipat tanpa mengurangi pahala yang mencontoh; kaum Muslimin akan menjadi saksi di hadapan Allah pada Hari Kiamat — persaksian berdasarkan penglihatan mata kepala lebih kuat dan lebih dapat dipercaya. Ayat ini juga peringatan keras bagi yang menyalahi agama: amal mereka akan diperlihatkan kepada Rasul dan kaum Muslimin kelak, tersingkaplah aib mereka. Disebut riwayat bahwa amalan orang hidup diperlihatkan kepada keluarga yang telah mati di alam barzakh.

**Rujukan Tahlili BENAR (D-14856):** Tidak ada kutipan ayat Al-Qurʾan yang terverifikasi huruf-per-huruf di rentang ini. Rujukan silang (mis. 8:50 di Wajiz 9:101; hadis Abu Lubabah) dicatat sebagai rujukan, bukan verifikasi.

**Pemeriksaan geser blok Tahlili (D-14858): TIDAK ADA geser terdeteksi di rentang ini** — kelima blok Tahlili sesuai dengan ayatnya masing-masing menurut isi (diperiksa head/tail semua ayat).

### §5.4 Tafsir Kemenag — Wajiz

Total **2987 kar / 414 kata** (728 / 527 / 798 / 362 / 572 kar; 104 / 74 / 108 / 49 / 79 kata).

- **9:101 (728 kar):** Di antara orang-orang Arab Badui yang tinggal di sekitarmu ada orang-orang munafik; dan di antara penduduk Madinah (Yahudi) ada juga orang-orang munafik — mereka sudah terbiasa licik dan berdusta sehingga keterlaluan dan melampaui batas dalam kemunafikannya. Engkau wahai Nabi tidak mengetahui siapa mereka karena begitu lihainya dan terlatihnya mereka dengan kemunafikan, tetapi Kami mengetahuinya. Nanti mereka akan Kami siksa dua kali: pertama ketika terbongkarnya kemunafikan mereka sehingga mereka malu dan terhina, kedua ketika malaikat mencabut nyawa mereka dengan cara yang sangat kasar (lihat Surah al-Anfal/8:50), kemudian mereka dikembalikan kepada azab yang besar kelak di akhirat.
- **9:102 (527 kar):** Ada pula orang lain di sekeliling kamu yang mengakui dosa-dosa mereka lalu bertobat, tetapi masih mencampuradukkan pekerjaan baik dengan pekerjaan buruk — taat dan beramal saleh pada waktu tertentu, masih berbuat jahat dan maksiat pada waktu lain. Mudah-mudahan Allah menerima tobat mereka jika mereka bertobat sungguh-sungguh; Allah Maha Pengampun atas segala dosa, Maha Penyayang kepada yang berusaha tidak mengulangi kesalahannya.
- **9:103 (798 kar):** Pada ayat sebelumnya dijelaskan adanya sekelompok orang yang mengakui dosa lalu bertobat; karena penyebab dosa mereka adalah kecintaan kepada harta, ayat ini menjelaskan wujud tobat dan ketaatan di antaranya dengan menunaikan zakat. Diperintahkan kepada Nabi: ambillah zakat dari harta mereka guna membersihkan jiwa mereka dari kekikiran dan cinta berlebihan terhadap harta, dan menyucikan hati agar tumbuh subur sifat-sifat kebaikan mereka, dan berdoalah untuk mereka — sesungguhnya doamu menumbuhkan ketenteraman jiwa bagi mereka yang sudah lama gelisah dan cemas akibat dosa-dosa mereka. Sampaikan bahwa Allah Maha Mendengar permohonan ampun hamba-Nya, Maha Mengetahui tulus atau tidaknya tobat mereka.
- **9:104 (362 kar):** Allah menegaskan dalam bentuk pertanyaan: tidakkah mereka mengetahui bahwa Allah menerima tobat yang tulus dari hamba-hamba-Nya dan menerima zakat mereka dengan memberinya pahala, dan bahwa Allah Maha Penerima tobat orang-orang yang menyesali dosa yang telah mereka lakukan, lagi Maha Penyayang kepada mereka yang benar dalam tobatnya?
- **9:105 (572 kar):** Katakanlah kepada mereka yang bertobat: bekerjalah kamu dengan berbagai pekerjaan yang mendatangkan manfaat, maka Allah akan melihat pekerjaanmu — yakni memberi penghargaan atas pekerjaanmu — begitu juga Rasul-Nya dan orang-orang mukmin akan menyaksikan dan menilai pekerjaanmu; dan kamu akan dikembalikan — yakni meninggal dunia, dan pada hari kebangkitan semua makhluk akan kembali — kepada Allah Yang Mengetahui yang gaib dan yang nyata, lalu diberitakan-Nya kepadamu apa yang telah kamu kerjakan di dunia, baik yang kamu tampakkan atau yang kamu sembunyikan.

**Rujukan Wajiz:** tidak ada rujukan bernomor di rentang ini.

### §5.5 Tafsir Jalalayn

Total **3119 kar / 477 kata** (715 / 1094 / 473 / 407 / 430 kar; 113 / 163 / 73 / 59 / 69 kata).

- **9:101 (715 kar):** Di antara orang-orang yang di sekeliling kalian — hai penduduk Madinah — dari kalangan orang-orang Arab Badui ada orang-orang munafik, seperti kabilah Aslam, Asyjaʿ, dan Ghiffar; dan juga di antara penduduk Madinah ada orang-orang munafik pula. Mereka keterlaluan dalam kemunafikannya — artinya kemunafikan mereka telah mendalam dan sudah mengakar di hati mereka. Kamu tidak mengetahui mereka, hai Muhammad, tetapi Kamilah yang mengetahui mereka. Nanti mereka akan Kami siksa dua kali — dengan terungkapnya kemunafikan mereka, atau dibunuh di dunia dan disiksa di alam kubur — kemudian mereka akan dikembalikan di akhirat nanti kepada azab yang besar, yaitu siksa neraka.
- **9:102 (1094 kar):** Ada pula suatu kaum yang lain — lafal ayat ini menjadi mubtada — mereka mengakui dosa-dosa mereka karena tidak ikut berangkat ke medan perang — lafal ayat ini menjadi khabarnya. Mereka mencampur-baurkan pekerjaan yang baik — yaitu jihad yang telah mereka lakukan sebelum peristiwa ini, atau pengakuan mereka atas dosa-dosa mereka, atau dosa-dosa lainnya — dengan pekerjaan lain yang buruk, yaitu ketidakikutan mereka dalam berjihad kali ini. Mudah-mudahan Allah menerima tobat mereka; sesungguhnya Allah Maha Pengampun lagi Maha Penyayang. Ayat ini diturunkan berkenaan dengan apa yang dilakukan Abu Lubabah dan segolongan orang lainnya: mereka mengikatkan diri mereka di tiang-tiang masjid, hal ini mereka lakukan ketika mendengar firman Allah yang diturunkan berkenaan dengan orang-orang yang tidak berangkat berjihad, sedangkan mereka tidak ikut berangkat; lalu mereka bersumpah ikatan mereka itu tidak akan dibuka melainkan oleh Nabi sendiri; kemudian setelah ayat ini diturunkan Nabi melepaskan ikatan mereka.
- **9:103 (473 kar):** Ambillah sedekah dari sebagian harta mereka — dengan sedekah itu kamu membersihkan dan menyucikan mereka dari dosa-dosa mereka — maka Nabi mengambil sepertiga harta mereka kemudian menyedekahkannya; dan berdoalah untuk mereka. Sesungguhnya doa kamu itu menjadi ketenangan jiwa — rahmat — bagi mereka; menurut suatu pendapat yang dimaksud dengan *sakanun* ialah ketenangan batin lantaran tobat mereka diterima. Dan Allah Maha Mendengar lagi Maha Mengetahui.
- **9:104 (407 kar):** Tidakkah mereka mengetahui bahwasanya Allah menerima tobat dari hamba-hamba-Nya dan mengambil — maksudnya menerima — zakat, dan bahwasanya Allah Maha Penerima tobat hamba-hamba-Nya — yakni dengan menerima tobat mereka — lagi Maha Penyayang kepada mereka. Kata tanya pada awal ayat ini bermakna taqrīr; pengertian yang dimaksud ialah untuk menggugah mereka agar mau bertobat dan berzakat atau bersedekah.
- **9:105 (430 kar):** Dan katakanlah kepada mereka — atau kepada manusia secara umum: “Bekerjalah kalian sesuka hati kalian, maka Allah dan Rasul-Nya serta orang-orang mukmin akan melihat pekerjaan kalian itu, dan kalian akan dikembalikan — melalui dibangkitkan dari kubur — kepada Yang Mengetahui alam gaib dan alam nyata, yakni Allah, lalu diberikan-Nya kepada kalian apa yang telah kalian kerjakan” — lalu Dia akan membalasnya kepada kalian.

**Rujukan Jalalayn:** qiraat (lihat §5.9); tidak ada rujukan ayat bernomor di rentang ini.

### §5.6 Tafsir Mokhtasar

Total **2736 kar / 386 kata** (686 / 537 / 375 / 468 / 670 kar; 97 / 76 / 53 / 63 / 97 kata).

- **9:101 (686 kar):** Ada di antara orang-orang Badui yang tinggal di sekitar Madinah ada orang-orang munafik, dan di antara penduduk Madinah ada orang-orang munafik yang gigih mempertahankan kemunafikan mereka. Kamu tidak mengetahui perihal mereka, wahai Rasul; Allahlah yang mengetahui perihal mereka. Allah akan menimpakan azab kepada mereka sebanyak dua kali: pertama, Allah akan menimpakan azab-Nya di dunia dengan mengungkap kemunafikan mereka, membunuh mereka, dan menjadikan mereka sebagai tawanan perang; kedua, Allah akan menimpakan azab kepada mereka di Akhirat dalam bentuk azab kubur. Kemudian pada hari Kiamat kelak mereka akan dikembalikan kepada azab yang sangat besar di dalam kerak Neraka.
- **9:102 (537 kar):** Ada di antara penduduk Madinah, kaum lain yang tidak pergi ke medan perang tanpa alasan yang dibenarkan, kemudian mereka mengakui bahwa mereka tidak mempunyai alasan apa pun, dan mereka tidak mengemukakan alasan-alasan palsu. Mereka mencampur amal saleh di masa lalu — seperti taat kepada Allah, memegang teguh syariat-Nya, dan berjihad di jalan-Nya — dengan amal buruk. Mereka berharap Allah akan menerima tobat mereka dan memaafkan kesalahan mereka; sesungguhnya Allah Maha Pengampun lagi Maha Penyayang bagi hamba-hamba-Nya yang bertobat.
- **9:103 (375 kar):** Ambillah — wahai Rasul — dari harta mereka sebagai zakat yang akan membersihkan mereka dari noda-noda maksiat serta dosa dan mengembangkan kebaikan mereka. Dan panjatkanlah doa untuk mereka setelah kamu mengambil zakat dari mereka; sesungguhnya doamu adalah rahmat dan ketentraman bagi mereka. Dan Allah Maha Mendengar doamu lagi Maha Mengetahui amal perbuatan dan niat mereka.
- **9:104 (468 kar):** Hendaklah orang-orang yang tidak pergi ke medan jihad dan orang-orang yang bertobat kepada Allah itu tahu bahwa Allah menerima tobat dari hamba-hamba-Nya yang bertobat kepada-Nya, dan (hendaklah mereka tahu) bahwa Allah menerima sedekah-sedekah kendati Dia sama sekali tidak membutuhkannya, dan memberikan pahala kepada orang-orang yang bersedekah sesuai dengan sedekahnya. Allah — Subḥānahu — Maha Menerima tobat lagi Maha Penyayang bagi hamba-hamba-Nya yang bertobat.
- **9:105 (670 kar):** Katakanlah — wahai Rasul — kepada orang-orang yang tidak pergi ke medan jihad dan bertobat dari dosanya: “Tutupilah kerugian yang timbul dari kesalahan kalian di masa lalu, ikhlaskanlah amal kalian kepada Allah, dan lakukanlah hal-hal yang diridai-Nya. Maka Allah, rasul-Nya, dan orang-orang mukmin akan melihat amal perbuatan kalian, dan kelak di hari Kiamat kalian akan dikembalikan kepada Tuhan kalian yang Maha Mengetahui segala sesuatu. Dia mengetahui apa saja yang kalian sembunyikan dan apa saja yang kalian perlihatkan. Dia akan memberitahukan kepada kalian apa yang telah kalian perbuat di dunia dan Dia akan memberikan balasan sesuai dengan amal perbuatan kalian.”

### §5.7 Tafsir Kemenag — Shihab dan Muntakhab (D-1472) (D-14851)

Shihab total **2383 kar / 316 kata** (776 / 380 / 393 / 251 / 583 kar; 107 / 49 / 54 / 33 / 73 kata); Muntakhab total **2388 kar / 316 kata** (777 / 381 / 394 / 252 / 584 kar; 107 / 49 / 54 / 33 / 73 kata). Muntakhab +1 kar/ayat (titik penutup; Shihab tidak menutup kalimatnya sendiri). "( 1)" 0× di rentang ini. Rasio Shihab/R33 (bersih): 2.1496 / 1.6594 / 1.8804 / 1.6959 / 2.2083 — bagian Shihab/Muntakhab QS 9 bernada tafsir/parafrasa, bukan terjemahan kata-per-kata — lihat P1114 (lanjutan P834/P506/P498/P474/P428).

- **9:101 Shihab (776 kar):** Di antara orang-orang Arab Badui di sekitar Madinah terdapat orang-orang munafik yang menyembunyikan kekufuran; dan di antara penduduk Madinah ada suatu kaum yang terbiasa bersikap munafik — begitu terbiasanya sehingga sangat lihai melakukannya hingga tidak diketahui orang lain, sampai-sampai engkau pun, Muhammad, tidak dapat melihat dan mengetahuinya; tetapi Allah mengetahui hakikat diri mereka. Dia akan menyiksa mereka di dunia dua kali: pertama dengan memberi kemenangan kepada kalian melawan mereka — sesuatu yang membangkitkan amarah mereka — dan kedua dengan menampakkan keburukan dan membongkar kemunafikan mereka; kemudian di akhirat kelak mereka dikembalikan kepada azab neraka dan siksanya yang sangat keras.
- **9:102 Shihab (380 kar):** Selain itu, terdapat pula kelompok lain yang menyakiti kalian tetapi kemudian mengakui dosa-dosa mereka dan berjalan pada jalan kebenaran; dengan demikian mereka telah melakukan perbuatan baik dan buruk, sehingga diharapkan pertobatan mereka akan diterima. Sesungguhnya Allah Maha Pengasih terhadap hamba-hamba-Nya; Dia akan menerima pertobatan dan mengampuni mereka.
- **9:103 Shihab (393 kar):** Wahai Rasulullah, ambillah sedekah dari harta orang-orang yang bertobat itu, yang dapat membersihkan mereka dari dosa dan kekikiran dan dapat mengangkat derajat mereka di sisi Allah. Doakanlah mereka dengan kebaikan dan hidayah, karena sesungguhnya doamu dapat menenangkan jiwa dan menenteramkan kalbu mereka. Allah Maha Mendengar doa dan Maha Mengetahui orang-orang yang ikhlas dalam bertobat.
- **9:104 Shihab (251 kar):** Camkan, hendaknya orang-orang yang bertobat itu mengetahui bahwa hanya Allah satu-satunya yang menerima pertobatan yang ikhlas dan sedekah yang baik. Karunia-Nya dalam menerima tobat sungguh amat luas dan rahmat-Nya kepada hamba-hamba-Nya sangat besar.
- **9:105 Shihab (583 kar):** Katakan kepada manusia, wahai Rasulullah: “Bekerjalah kalian dan jangan segan-segan melakukan perbuatan baik dan melaksanakan kewajiban. Sesungguhnya Allah mengetahui segala pekerjaan kalian, dan Rasulullah serta orang-orang Mukmin akan melihatnya. Mereka akan menimbangnya dengan timbangan keimanan dan bersaksi dengan perbuatan-perbuatan itu. Kemudian setelah mati, kalian akan dikembalikan kepada Yang Maha Mengetahui lahir dan batin kalian, lalu mengganjar dengan perbuatan-perbuatan kalian setelah Dia memberitahu kalian segala hal yang kecil dan besar dari perbuatan kalian itu.”

**D-1472 rentang-lokal = 5/5 strong** (baru dan D-7237; terjemahan-saja; teks utuh 5/5 — mentah 5/5). Kumulatif D-1472 = REKONSILIASI KOORDINATOR.

**Pemeriksaan bleed kolom Shihab/Muntakhab (D-14859): TIDAK ADA bleed terdeteksi di rentang ini** — semua kolom sesuai dengan ayatnya masing-masing menurut isi (rasio difflib antar-ayat berdekatan ≤ 0,3).

### §5.8 Asbab nuzul: 2 kandidat TAHAN DRAF (D-14852)

**Kandidat asbab — TAHAN DRAF** (ILL ditunda atas keputusan pengguna 2026-12-08; belum terverifikasi dari sumber primer):
- **9:102:** Enam orang yang mangkir dari Tabuk — Abu Lubabah, Aus bin Ṡaʿlabah, Wadīʿah bin Ḥażżam, Kaʿab bin Malik, Murarah bin Rabiʿ, Hilal bin Umayyah — mengikatkan diri pada tiang masjid (Tahlili).
- **9:103:** Abu Lubabah dan kawan-kawannya — zakat sebagai wujud tobat (Tahlili).

### §5.9 Qiraat dan E8 (D-14853–D-14854)

**Qiraat: tidak ada lokus di rentang ini** (D-14853).
'qiraat' 0×, 'kiraah' 0×, 'dibaca' 0×, 'bacaan' 0×, 'membaca' 0×, 'nasakh' 0×, 'menasakh' 0× di seluruh surahquran rentang ini.

**E8 tetap TERBUKA** (D-14854): 'malaikat' 1× (Wajiz 9:101 — malaikat mencabut nyawa dengan cara yang sangat kasar, rujuk 8:50) dan 'Jibril' 0× di seluruh surahquran rentang ini.

## §6 Temuan (T1–T7)

- **T1 — QS 9 tanpa basmalah: NTOK tanpa pengurang basmalah; QAC = Tanzil = QC-words (0 selisih).** (D-14823)
- **T2 — Empat golongan sesudah Tabuk: munafik Badui/Madinah (101), mukmin berdosa yang mengakui dosa (102), zakat sebagai penyuci tobat (103–104), perintah beramal yang disaksikan (105).** (D-14849)
- **T3 — ḥawlakum (101:2) N ḥ-w-l — ẓarf-makan genitif, BUKAN saksi (R-QS8-06).** (D-14843)
- **T4 — ṣalataka (103:11) lema ṣalāh N DRAF — perluasan A11 (ṣalāh DRAF di samping aṣ-ṣalāh).** (D-14842)
- **T5 — ʿ-r-b (101:4 l-aʿrābi) BUKAN akar baru di rentang ini — lokus pertama 90:4 (rentang 18); akar baru lokus-pertama rentang ini = 0 (K7).** (D-14841)
- **T6 — Bimas gagal ke-209; Bayna 404; R33 DRAF sebagai pengganti Kemenag 2019.** (D-14827)
- **T7 — E8: “malaikat” 1× di Wajiz 9:101 (malaikat mencabut nyawa dengan kasar, rujuk 8:50); “Jibril” 0×. E8 tetap TERBUKA.** (D-14854)

## §7 Qurano (D-14850)

Qurano (slug QS 9 `9-at-taubah`, terverifikasi dari isi halaman — memuat `at-taubah/ayat-{v}/`) **TERUKUR** — 200 untuk semua ayat. Ringkas Kemenag = Wajiz, hanya selisih tanda baca/spasi dan apostrof/kutip. Rasio difflib kata: **0.9029 / 0.9799 / 1.0 / 1.0 / 0.8889**; qurano 726 / 528 / 798 / 362 / 575 kar vs Wajiz 728 / 527 / 798 / 362 / 572 kar. Selisih:
- 9:101 (0.9029): spasi sebelum koma/titik + apostrof lurus vs kurva.
- 9:102 (0.9799): spasi sebelum koma/titik + apostrof lurus vs kurva.
- 9:103 (1.0): identik sesudah normalisasi spasi/tanda baca.
- 9:104 (1.0): identik sesudah normalisasi spasi/tanda baca.
- 9:105 (0.8889): spasi sebelum koma/titik + apostrof lurus vs kurva.

## §8 Paralelisme (D-1503) (D-14855)

D-1503 **tidak berubah**: strip-rub 98 grup / 773 pasangan; keep-rub 97 / 772. Semua ayat ukuran grup 1.
Frasa unik: 2-kata 13+7+10+4+6 = **40**; 3-kata 20+10+13+6+7 = **56**; total **96**. Frasa unik maksimal 4+ kata = masing-masing ayat itu sendiri. **Paralel ayat-utuh baru: TIDAK ADA di rentang ini.**

**Paralel bermakna:**
- **9:101 ↔ 9:126** — *marratayni thumma* (2 ayat).
- **9:102 ↔ 3:128 / 9:106 / 33:24** — *yatūba ʿalayhim* (4 ayat).
- **9:102 ↔ 18:110 / 25:70** — *ʿamalan ṣāliḥan* (3 ayat).
- **9:103 ↔ 9:47 / 49:5** — *lahum wal-lahu* (3 ayat).
- **9:104 ↔ 2:37 / 2:54 / 9:118** — *huwa l-tawābu* (4 ayat).
- **9:104 ↔ 2:37 / 2:54 / 9:118** — *huwa l-tawābu l-raḥīmu* (4 ayat).
- **9:104 ↔ 9:63 / 9:78** — *alam yaʿlamū* (3 ayat).
- **9:105 ↔ 9:94 / 62:8** — *ilā ʿālimi* (3 ayat).
- **9:105 ↔ 9:94 / 62:8** — *wal-shahādati fayunabbi-ukum* (3 ayat).
- **9:105 ↔ 9:94 / 62:8** — *ilā ʿālimi l-ghaybi* (3 ayat).

Detail lengkap di `paralel-9-101-105.out`.

## §9 Penutup

### §9.1 Rekap verifikasi (D-14822–D-14860)

| D | Butir | Hasil |
|---|---|---|
| D-14822 | Teks Arab (SHA per ayat; berkas COCOK) | ✓ |
| D-14823 | NTOK | 22 / 17 / 16 / 16 / 16 = 87 |
| D-14824 | Transliterasi (bentuk QAC dipakai) | ✓ (bentuk QAC dipakai) |
| D-14825 | Waqf | 8 |
| D-14826 | Codepoint (U+06E0 ×0, R-06) | U+06E0 ×0, R-06; Tanzil tatweel ×0 |
| D-14827 | Bimas (gagal) | gagal ke-209 |
| D-14828 | Bayna (404) | 404 |
| D-14829 | Saheeh | 1177 kar |
| D-14830 | R33 | 1269 kar |
| D-14831 | Pra-2019 | 1251 kar |
| D-14832 | Rasio difflib (kata) | ✓ (kata) |
| D-14833 | Tanda akhir ayat | ✓ |
| D-14834 | §3.5 DRAF | DRAF |
| D-14835 | QC v4 | kata 5/5; strict 1/5; strip-tatweel 5/5 |
| D-14836 | AQC | strip-06ED 4/5; strip-06ED+06E2 5/5; residu TIDAK ADA |
| D-14837 | D-5839/D-6039 | 2 lokus |
| D-14838 | Batas mushaf | halaman 203, rukuk 168 |
| D-14839 | Morfologi | 87/87 |
| D-14840 | Akar/lema/berlema ganda | 41 akar; 49 lema |
| D-14841 | Akar baru lokus-pertama 0 (ʿ-r-b lokus pertama 90:4 — K7) |
| D-14842 | Lokus DRAF | 7 |
| D-14843 | Saksi ẓarf | 0 |
| D-14844 | Lema tanpa preseden QS 3–4 | 17 (QS 3–4); baru vs QS 3–8: 8 |
| D-14845 | Keputusan kelas | ✓ |
| D-14846 | Hitungan kelas | ✓ |
| D-14847 | Hamka TIDAK ADA | TIDAK ADA |
| D-14848 | Mishbah TIDAK ADA + F-334 | TIDAK ADA + F-334 95 |
| D-14849 | Panjang tafsir | Tahlili 13004 kar |
| D-14850 | Qurano | TERUKUR |
| D-14851 | D-1472 | 5/5 strong |
| D-14852 | Asbab (kandidat DRAF) | 2 kandidat DRAF |
| D-14853 | Qiraat (lokus DRAF) | 0 lokus DRAF |
| D-14854 | E8 tetap TERBUKA | tetap TERBUKA |
| D-14855 | D-1503 | tidak berubah |
| D-14856 | Rujukan BENAR | ✓ |
| D-14857 | Jebakan adaptasi skrip | ✓ |
| D-14858 | Geser blok Tahlili | TIDAK ADA |
| D-14859 | Bleed Shihab/Muntakhab | TIDAK ADA |
| D-14860 | Rekap serah terima | ✓ |

**Nomor D terakhir terpakai: D-14860; D-14861–D-14881 tidak terpakai (21 nomor).**

### §9.2 Pertanyaan terbuka

- **P1111 — §3.5 DRAF (Bimas): Kemenag 2019 tetap tidak dapat dibaca dari sumber primer (Bimas gagal ke-209); §3.5 memakai R33 (DRAF). Apakah status DRAF ini sudah cukup, atau ada sumber primer lain yang perlu dicoba?**
- **P1112 — Hamka QS 9 TIDAK ADA: hamka02.txt berakhir di penutup QS 4. Apakah ada sumber Hamka lain untuk QS 9, atau §5.1 tetap KOSONG?**
- **P1113 — Mishbah QS 9 TIDAK ADA: mishbah2.txt berakhir di tengah AYAT 153 QS 4. Apakah ada sumber Mishbah lain untuk QS 9, atau §5.2 tetap KOSONG?**
- **P1114 — Shihab/Muntakhab QS 9 bernada tafsir (lanjutan P834/P506/P498/P474/P428): rasio Shihab/R33-bersih rentang ini 2,1496 / 1,6594 / 1,8804 / 1,6959 / 2,2083 — parafrasa/tafsir, bukan terjemahan kata-per-kata. Dicatat saja, atau D-1472 perlu ditandai berbeda untuk QS 9?**
- **P1115 — Qurano 9:101–105 selisih kecil vs Wajiz: rasio 0,9029 / 0,9799 / 1,0000 / 1,0000 / 0,8889 — seluruh selisih hanya spasi/tanda baca. Dicatat saja, atau Qurano perlu ditandai berbeda dari “ringkas = Wajiz”?**
- **P1116 — (tidak terpakai di rentang ini — tidak ada lokus qiraat).**
- **P1117 — (tidak terpakai di rentang ini).**
- **P1118 — (tidak terpakai di rentang ini).**
- **Q403 — ākhar: status campuran di lab (4 DRAF vs 3 T). Perlu standardisasi lema ākhar, atau dibiarkan per-lokus?**
- **Q404 — bil-maʿrūfi (lokus 112:8, rentang 111–115, memakai N per D-7271; lab terbelah 3 P / 1 N): N atau P?**
- **Q405 — ṣalāh DRAF (perluasan A11): ṣalataka 103:11 lema ṣalāh N DRAF. Setuju ṣalāh DRAF di samping aṣ-ṣalāh?**

### §9.3 Serah terima — QS 9 rentang 101–105 selesai

**Surah At-Tawbah (QS 9) rentang 101–105 selesai.** Rentang berikutnya: 9:106–110.
Hamka/Mishbah tetap KOSONG untuk QS 9; F-334 tetap 95.
Batas mushaf akhir rentang ini: halaman **203**, rukuk **168**, hizb **21**, rubʿ **81**, Juz **11**.
Slug Qurano `9-at-taubah` — 200 di rentang ini.
Saksi ẓarf bebas berikutnya: **499**. Nomor D berikutnya: **D-14882** (blok D-14822–D-14881; terakhir terpakai D-14860). Nomor P/Q berikutnya: **P1119, Q406**.
**Rekap angka:** NTOK 87 (22/17/16/16/16); karakter Arab 747; akar baru 1 (ʿ-r-b); lokus DRAF 7; saksi baru 0 (—); waqf 8; D-1472 5/5 strong (terjemahan-saja) dan 5/5 (teks-utuh); Bimas gagal ke-209; Qurano TERUKUR.

### §9.4 Koreksi atas dossier lalu

Tidak ada koreksi atas dossier QS 8 maupun dossier QS 7. Catatan: ʿ-r-b juga diklaim pekerja paralel 9:86–90 dan 9:96–100; lokus pertama REKONSILIASI KOORDINATOR.

Nilai awal yang dipakai (dari tugas): total lab 23.780 token (23.751 + 29 Fatihah); akar lab 855 (845 TERVALIDASI, 10 DRAF); D-1472 kumulatif terjemahan-saja 975/976, teks-utuh 278/279 (mentah 278/280); waqf total 1.717; Juz 10 s.d. 8:75 = 644; Bimas gagal kumulatif 188, lubang 926 ayat; F-334 = 95; E8 TERBUKA; D-48 KONFLIK. Semua angka kumulatif ditulis REKONSILIASI KOORDINATOR.

## Berkas kerja

- `fetch-9-101-105-web.py` / `fetch-9-101-105-web.out` — fetch QC/AQC/surahquran/qurano/Bimas/Bayna
- `fetch-9-101-105-qac.py` / `fetch-9-101-105-qac.log` — fetch QAC 87/87
- `parse-qac-9-101-105.py` / `parse-qac-9-101-105.out` — parse QAC → `morph-rows-9-101-105.json`
- `analisis-9-101-105.py` / `analisis-9-101-105.out` — analisis teks/waqf/codepoint → `morph-table-9-101-105.json`
- `analisis-tafsir-9-101-105.py` / `analisis-tafsir-9-101-105.out` — parse tafsir → `surahquran-9-101-105-parsed.json`
- `paralel-9-101-105.py` / `paralel-9-101-105.out` — paralelisme D-1503
- `d1472-ulang-9-101-105.py` / `d1472-ulang-9-101-105.out` / `d1472-ulang-9-101-105.json` — D-1472
- `qc-9-101-105/` — QC v4 (5 ayat)
- `qac-9-101-105/` — QAC mentah (87 lokus)
- `aqc-9-101.json`–`aqc-9-105.json`, `aqc-id-9-101.json`–`aqc-id-9-105.json` — AQC + pra-2019
- `surahquran-9-101.html`–`surahquran-9-105.html` — surahquran mentah
- `qurano-9-101.html`–`qurano-9-105.html` — Qurano mentah
- `bayna-9-101-105.html`, `bimas-9-101-105-webapi-verses.json`, `bimas-9-101-105-webapi-quran.json`, `bimas-9-101-105-attempt.json`, `bimas-site-9-101-105.html` — bukti Bimas/Bayna
- `morph-rows-9-101-105.json` (tanpa tambalan), `morph-table-9-101-105.json`, `surahquran-9-101-105-parsed.json`
- `prompt-crosscheck-gemini-9-101-105.md`, `prompt-crosscheck-openclaw-9-101-105.md` — prompt crosscheck (DITULIS saja, BELUM DIKIRIM)
