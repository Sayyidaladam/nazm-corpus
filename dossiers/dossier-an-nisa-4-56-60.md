# Dossier An-Nisa' QS 4:56–60

**Rentang:** QS 4:56–60 (5 ayat) · **Tanggal kerja:** 2 Desember 2026 · **Tim dossier:** rentang 4:56–60 (lanjutan Surah 4)
**Berkas sumber:** `hidden_files/tanzil/quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — COCOK) · QAC Leeds (`wordmorphology.jsp`, 123/123 halaman) · Quran.com API v4 · Bayna.co (MATI — 404) · `hamka02.txt` · `mishbah2.txt` + `mishbah2_pdftotext.txt` · surahquran/qurano (equran TIDAK TERSEDIA untuk Surah 4)
**Nomor D rentang ini:** D-6027–D-6095 · **Nomor D berikutnya:** D-6096 · **Saksi ẓarf bebas berikutnya:** 124 (SATU saksi baru pada rentang ini: saksi 123 = *wa-idhā* 4:58:9)

## §1. Pendahuluan

Dossier ini melanjutkan Surah An-Nisa' (QS 4:56–60) setelah dossier 4:51–55 DIKUNCI koordinator (D-5962–D-6026 + §9.1). Keadaan awal yang diwariskan: nomor D berikutnya D-6027; saksi ẓarf bebas berikutnya 123; Surah 4 s.d. 4:55 = 1.265 token; Juz 5 s.d. 4:55 = 663; total lab 10.862 + 29 kata Fatihah; total akar lab 607 (597 TERVALIDASI, 10 DRAF); D-1472 289/289 strong; D-1503 98/773, 97/772; E8 (ujaran malaikat 3:47 tanpa tutup) tetap TERBUKA; Bimas gagal ke-51, lubang 240 ayat (3:16–200 + 4:1–55); Bayna.co MATI (404); D-48 tetap KONFLIK; F-334 = 26 DIKONFIRMASI koordinator 2026-12-02 — metode terkunci: hitung atas blok Mishbah UTUH termasuk terjemahan, sensitif-tanda-baca (observasi tak-sensitif-tanda-baca hanya DRAF, JANGAN ubah metrik/cakupan); kelas ʾ-l-h: ikuti QAC tokenline (PN untuk bentuk telanjang), catat selisih dengan preseden "?" sebagai DRAF (pola D-5332) tanpa mengubah rentang lalu; celah Mishbah 4:154–176 tidak ada di sumber lokal (D-5330); celah Mishbah D-5735 (komentar AYAT 34–35).

**Pelajaran dari rentang lalu — diterapkan di sini.** NTOK dihitung sendiri dari Tanzil secara programatis (131 token spasi − 8 tanda waqf mandiri − 0 basmalah = 123), lalu disilang dengan jumlah kata QC v4 per ayat (20/20/25/28/30 kata murni — COCOK 5/5), BARU kemudian fetch QAC `wordmorphology.jsp` per lokus (123/123, bad = []). Nomor ayat di semua URL skrip fetch diperiksa SEBELUM dijalankan (insiden D-5567). Teks Arab ditulis programatis dari berkas Tanzil (SHA-256 per ayat diverifikasi ulang) — tidak ada transkripsi tangan. Semua rasio difflib dihitung kata demi kata dengan `autojunk=False` (D-5960).

**Kekhususan rentang ini.** Ayat 56–57 menutup celaan atas kafir dan membuka janji bagi mukmin: orang kafir kepada ayat-ayat Kami akan dibakar di neraka, kulit diganti setiap kali hangus agar terus merasakan azab (4:56); orang beriman dan beramal saleh akan dimasukkan ke surga yang mengalir sungai-sungainya, kekal, berpasangan suci, dalam naungan yang teduh (4:57). Ayat 58–59 adalah dua ayat pokok pemerintahan: perintah menunaikan amanat kepada yang berhak dan menetapkan hukum dengan adil (4:58), serta taat kepada Allah, Rasul, dan ulil amri — perselisihan dikembalikan kepada Allah dan Rasul (4:59). Ayat 60 mencela orang yang mengaku beriman tetapi bertahkim kepada thaghut (4:60). Ayat 4:60 terpanjang (30 token); ayat 4:56 dan 4:57 terpendek (20 token). **ADA klaim asbab formal pada rentang ini (§5.8)** — dua versi tentang kunci Ka'bah untuk 4:58 (Hamka via Ibnu Katsir vs Jalalayn), dan kisah sengketa Yahudi-munafik untuk 4:60 (Jalalayn di ujung komentar 4:59); semua TAHAN DRAF. Ketegangan Ka'ab bin Asyraf MELUAS: kini Jalalayn 4:60 dan Tahlili 4:60 menyebut tagut sebagai Ka'ab bin Asyraf — atribusi keempat dan kelima di samping Jalalayn 4:50, Mishbah 50–52, Hamka 4:51 — dicatat, tidak diputuskan.

**Kekhususan sumber pada rentang ini.** (1) **ADA batas mushaf baru** — rubʿ **35** mulai 4:58 (sebelumnya 34), halaman **88** mulai 4:60 (sebelumnya 87), dan rukuk **70** mulai 4:60 (sebelumnya 69); hizb 9, juz 5 berlanjut (QC + AQC sepakat 5/5). (2) **Prosedur strip AQC: strip-U+06ED saja 3/5; strip-U+06ED+U+06E2 4/5** — 4:57 menguji prosedur dua-codepoint (AQC punya U+06E2 ekstra di *jannātin*; strip-06ED saja gagal, strip-keduanya lolos); **4:59 gagal di semua tahap** karena lokus *l-ākhiri* #24 (AQC U+0621 vs Tanzil tatweel+U+0654) — normalisasi global U+0621→U+0654 GAGAL karena merusak lokus yang sepakat (#3, #14); hanya normalisasi per-lokus yang akan merekonsiliasi (D-6039). (3) **TIGA akar baru** (j-l-d, n-ḍ-j, z-ʿ-m); total akar lab menjadi 610. (4) **SATU saksi ẓarf baru** — saksi 123 = *wa-idhā* 4:58:9 (REM, tanpa akar; preseden B2 per-lokus). (5) **F-334 NAIK 26 → 28** — 4:57 berbagi 2 delapan-gram dengan Mishbah (metode sensitif-tanda-baca yang dikunci, blok utuh termasuk terjemahan); dicatat sebagai putusan D-6076 untuk konfirmasi koordinator (§9). (6) **KELOMPOK VII (AYAT 44–57) BERAKHIR di 4:57** — KELOMPOK VIII (AYAT 58–59 + komentar 60–61) dibuka mentah 1039476. (7) **Terjemahan Mishbah: tr56/tr57/tr58 ADA** (271/293/296 kar); **tr59 TIDAK ADA di `mishbah2.txt`** — tersedia di pdftotext, 338 kar (perumusan terkunci: "TIDAK ADA di mishbah2.txt (tersedia di pdftotext, 338 kar)"); **tr60/tr61 TIDAK ADA di kedua sumber lokal**; blok VIII kehilangan ≈2.995 kar dari `mishbah2.txt` yang terselamatkan di pdftotext (lubang A ≈2.124 kar + lubang B ≈871 kar). (8) **Folio Mishbah DRAF — ketegangan metode:** formula lama (372 + seg − 385) memberi AYAT 56 → 474, AYAT 57 → 475, KELOMPOK VIII → 476; kalibrasi form-feed pdftotext memberi AYAT 56 → **476**, AYAT 57 → **477**, KELOMPOK VIII → **479** — selisih sistematis +2/+2/+3; diajukan ke koordinator (§9). (9) **Derau Hamka = 0** — 9 bentang garbled matn di tengah komentar + 1 di dalam ekor 59 semuanya artefak DI DALAM kutipan matn (hadis/ayat), TIDAK diukur sebagai derau (preseden 4:27/4:48). (10) **Rujukan salah nomor (pola D-5958): SATU kejadian** — Hamka 4:59 mengutip ayat musyawarah sebagai "(Surat 42, asy-Syura, ayat 28)"; seharusnya **38**. (11) **Bimas gagal ke-52** — API tetap 403 (34 byte, md5 identik dengan rentang lalu); ketiga endpoint situs/api-v1 mengembalikan shell 4.999 byte yang sama (md5 identik dengan rentang lalu). (12) **R33 4:56–60 semuanya berakhir titik** — tidak ada yang berakhir koma seperti 4:53 rentang lalu. (13) **Pola Shihab VARIAN LEMAH TIDAK berlanjut sebagai pembeda** — "( 1)" di 4:56 ada di kedua teks (Shihab dan Muntakhab), bukan Shihab-saja; rasio Shihab vs R33 1,16–2,95×.

**Hitungan ayat surah.** Standar mushaf: An-Nisa' **176 ayat** (sudah dicatat di dossier 4:1–5; Hamka menulis "177 ayat" di muqaddimah — dicatat apa adanya, BUKAN putusan lab; pada rentang ini "177 ayat" 0× di wilayah).

**Celah sumber yang diketahui.** `mishbah2.txt` BERAKHIR di tengah 4:153 — Mishbah 4:154–176 TIDAK ADA di sumber lokal (D-5330; bukan rentang ini, dicatat ulang untuk kelengkapan).

**Batas mushaf (QC + AQC sepakat 5/5):** 4:56–57 halaman **87**, rukuk **69**, rubʿ **34**; 4:58–59 halaman **87**, rukuk **69**, rubʿ **35**; 4:60 halaman **88**, rukuk **70**, rubʿ **35**; kelima ayat hizb **9**, juz **5** — batas baru: rubʿ 35 (dari 4:58), halaman 88 dan rukuk 70 (dari 4:60).

Rentang 4:56–60 adalah: ayat 56 menyatakan sesungguhnya orang-orang yang kafir kepada ayat-ayat Kami, kelak akan Kami masukkan ke dalam neraka. Setiap kali kulit mereka hangus, Kami ganti dengan kulit yang lain, agar mereka merasakan azab. Sungguh, Allah Mahaperkasa, Mahabijaksana; ayat 57 menyatakan adapun orang-orang yang beriman dan mengerjakan kebajikan, kelak akan Kami masukkan ke dalam surga yang mengalir di bawahnya sungai-sungai, mereka kekal di dalamnya selama-lamanya. Di sana mereka mempunyai pasangan-pasangan yang suci, dan Kami masukkan mereka ke tempat yang teduh lagi nyaman; ayat 58 menyatakan sungguh, Allah menyuruhmu menyampaikan amanat kepada yang berhak menerimanya, dan apabila kamu menetapkan hukum di antara manusia hendaknya kamu menetapkannya dengan adil. Sungguh, Allah sebaik-baik yang memberi pengajaran kepadamu. Sungguh, Allah Maha Mendengar, Maha Melihat; ayat 59 menyatakan wahai orang-orang yang beriman! Taatilah Allah dan taatilah Rasul (Muhammad), dan Ulil Amri (pemegang kekuasaan) di antara kamu. Kemudian, jika kamu berbeda pendapat tentang sesuatu, maka kembalikanlah kepada Allah (Alquran) dan Rasul (sunahnya), jika kamu beriman kepada Allah dan hari kemudian. Yang demikian itu, lebih utama (bagimu) dan lebih baik akibatnya; ayat 60 menyatakan tidakkah engkau (Muhammad) memperhatikan orang-orang yang mengaku bahwa mereka telah beriman kepada apa yang diturunkan kepadamu dan kepada apa yang diturunkan sebelummu? Tetapi mereka masih menginginkan ketetapan hukum kepada Tagut, padahal mereka telah diperintahkan untuk mengingkari Tagut itu. Dan setan bermaksud menyesatkan mereka (dengan) kesesatan yang sejauh-jauhnya.

---

## §2. Ringkasan eksekutif

- **Token: 20/20/25/28/30 = 123 (dihitung sendiri dari Tanzil; tidak ada angka warisan).** Kumulatif: Surah 4 s.d. 4:60 = **1.388** (1.265 + 123); Juz 5 s.d. 4:60 = **786** (663 + 123); Juz 4 FINAL tetap **2.606**; total lab = **10.985 + 29 kata Fatihah** (10.862 + 123). Ayat terpanjang 4:60 (30 token); terpendek 4:56 dan 4:57 (20 token). Kar per ayat 193/208/220/273/259 = 1.153.
- **Akar baru: 3 — j-l-d (*julūduhum* 4:56:10), n-ḍ-j (*naḍijat* 4:56:9), z-ʿ-m (*yazʿumūna* 4:60:5)** (0-hit pola eksak `| j-l-d |`, `| n-ḍ-j |`, `| z-ʿ-m |` atas 750 berkas `.md` di `hidden_files`). **Total akar lab menjadi 610 (600 TERVALIDASI, 10 DRAF).** *naḍijat* satu-satunya bentuk n-ḍ-j di mushaf (1×); *julūduhum* kemunculan pertama j-l-d (hit lain hanya 24:2, 24:4); *yazʿumūna* kemunculan pertama z-ʿ-m (15 hit total). BUKAN baru: t-ḥ-t (2:266:12 *taḥtihā*, TERVALIDASI; 18 hit).
- **Komposisi: 84 berkonten (76 TERVALIDASI + 8 DRAF) + 39 fungsi = 123.** Per ayat: 4:56 — 16 (15 T + 1 D) + 4; 4:57 — 15 (15 T + 0 D) + 5; 4:58 — 17 (14 T + 3 D) + 8; 4:59 — 20 (17 T + 3 D) + 8; 4:60 — 16 (15 T + 1 D) + 14. Lokus DRAF 8: ʾ-l-h ×7 (4:56:17 *l-laha* PN; 4:58:2, 4:58:17, 4:58:22 *l-laha* PN; 4:59:5 *l-laha* PN; 4:59:17 *l-lahi* PN; 4:59:22 *bil-lahi* P — semua mengikuti QAC tokenline, pola D-5332) + sh-ṭ-n ×1 (4:60:26 *l-shayṭānu* PN DRAF — preseden 4:38:14 + standar-korpus §11 A12 TAHAN DRAF). **57 akar berbeda, 64 lema** (6 akar berlema ganda: ḥ-k-m: *taḥākama*/*ḥakama*/*ḥakīm*; ʾ-m-n: *amānah*/*āmana*; ẓ-l-l: *ẓalīl*/*ẓill*; ʾ-m-r: *amara*/*amr*; ʾ-w-l: *taʾwīl*/*ūlū*; ḍ-l-l: *aḍalla*/*ḍalāl*).
- **Ẓarf: SATU saksi baru — saksi 123 = *wa-idhā* 4:58:9** (REM, tanpa akar; preseden B2 per-lokus: *wa-idhā* 2:170:1 = 31, 4:8:1 = 117, 3:119:9/13 = 96/97). **Saksi ẓarf bebas berikutnya 124.** *kullamā* 4:56:8 (T berakar k-l-l) → berkonten, BUKAN saksi; *abadan* 4:57:13 (T berakar ʾ-b-d) → berkonten, lokus baru saksi *abadan* (2:95); *bayna* 4:58:11 (LOC berakar b-y-n) → berkonten, BUKAN saksi; *taḥtihā* 4:57:9 (N berakar t-ḥ-t) → berkonten, BUKAN saksi. D-1509 TIDAK terpicu (*idhā* ≠ *idh*; *wa-idhā* ≠ *wa-idh*). Tidak ada mismatch fungsi-vs-akar.
- **Batas mushaf: ADA yang baru** — rubʿ **35** mulai 4:58; halaman **88** dan rukuk **70** mulai 4:60 (4:56–59 halaman 87, rukuk 69); hizb 9, juz 5 berlanjut; QC + AQC sepakat 5/5.
- **Bimas GAGAL ke-52** (API 403, 34 byte, md5 identik dengan rentang lalu; ketiga endpoint situs/api-v1 mengembalikan shell 4.999 byte yang sama, md5 identik dengan rentang lalu). Lubang kini **245 ayat (3:16–200 + 4:1–60)**. Terjemahan 2019 / Latin / catatan kaki / waqf 4:56–60 TIDAK TERSEDIA — tidak diisi dari R33.
- **Bayna.co MATI untuk rentang ini** — `bayna.co/quran/4/56` mengembalikan 404 (5.418 byte, md5 `d9f57f8c49651ac767f456a8fc113ec6`); morfologi bersandar pada QAC + Quran.com API v4 saja; tidak ada klaim "Bayna sepakat" yang dapat dibuat.
- **Tafsir: Hamka 5 segmen untuk 5 ayat** (proper 73.323 kar — segmen 4:59 terpanjang 30.244 kar; derau 0; 9 bentang garbled matn di tengah komentar + 1 di dalam ekor 59 tidak diukur sebagai derau, preseden 4:27/4:48); **Mishbah 3 blok** (proper 16.005 kar, komentar 15.145 kar; KELOMPOK VII berakhir di 4:57; KELOMPOK VIII dibuka 4:58–59 + komentar 60–61; **terjemahan tr56/tr57/tr58 ADA** — 271/293/296 kar; **tr59 TIDAK ADA di `mishbah2.txt`** — tersedia di pdftotext, 338 kar; **tr60/tr61 TIDAK ADA di kedua sumber lokal**; lubang blok VIII ≈2.995 kar hanya di pdftotext).
- **Asbab: ADA klaim formal pada rentang ini (§5.8)** — Hamka 4:58 (via Ibnu Katsir: Nabi sendiri meminta kunci Ka'bah dari Usman bin Thalhah) vs Jalalayn 4:58 (Ali hendak mengambil kunci dari Usman bin Thalhah) — dua versi, TAHAN DRAF; Jalalayn di ujung komentar 4:59 menaruh asbab 4:60 (sengketa Yahudi-munafik; munafik meminta Ka'ab bin Asyraf jadi hakim; Umar membunuh munafik itu) — TAHAN DRAF. Ketegangan Ka'ab bin Asyraf kini LIMA atribusi (Jalalayn 4:50 / Mishbah 50–52 / Hamka 4:51 / Jalalayn 4:59–60 / Tahlili 4:60) — semua TAHAN DRAF; D-4646 TIDAK DISENTUH.
- **F-334: NAIK 26 → 28** (4:57 = 2 delapan-gram bersama Wajiz vs Mishbah, metode sensitif-tanda-baca yang dikunci — satu dari restatement tr57 yang bersih "Kami", satu dari parafrase pembuka komentar; 4:56/58/59/60 = 0). Ringkas = Wajiz verbatim 5/5 (difflib karakter autojunk=False 1,0000 / 0,9984 / 0,9985 / 0,9975 / 0,9982; hanya artefak spasi/tanda kutip/hubung).
- **D-1472 = 294/294 strong** (289+5; kelima ayat COCOK, selisih verbatim +1 "." penutup di Muntakhab pada kelima ayat). **Pola Shihab VARIAN LEMAH TIDAK berlanjut sebagai pembeda:** catatan "( 1)" di 4:56 ada di kedua teks (Shihab dan Muntakhab), bukan Shihab-saja; rasio Shihab vs R33 1,16–2,95×.
- **E8 tetap TERBUKA** s.d. 4:60 ("malaikat" ×0 dan "Jibril" ×0 di seluruh rentang — Hamka, Mishbah, maupun teks surahquran).
- **Rujukan salah nomor (pola D-5958): SATU kejadian** — Hamka 4:59 mengutip ayat musyawarah sebagai "(Surat 42, asy-Syura, ayat 28)"; seharusnya **38** (42:28 tentang hujan/rahmat; 42:38 tentang musyawarah). Rujukan lain yang diperiksa COCOK dari Tanzil (Mishbah 33:72, 4:105; Tahlili 16:44; Hamka 3:159, 42:38, 39:18, 49:9).


## §3. Teks dan terjemahan

### §3.1 Teks Arab (Tanzil, verbatim programatis)

| Ayat | Token | Kar | SHA-256 (Tanzil) |
|---|---|---|---|
| 4:56 | 20 | 193 | `19c1be9b1d966729aa65b40ae548f3115681305cb51c9b337b8e59950494a6b2` |
| 4:57 | 20 | 208 | `5ea83fb6ea5a67cdfe511b3be737d88cc01d42a0ebc2b00c21b6a87329e911a4` |
| 4:58 | 25 | 220 | `32e7a4397c2df9f825d6ec21520411deb2688bbeaef76882a6bdbd26bfad6607` |
| 4:59 | 28 | 273 | `1c31e8fa538943be36726717dadda61fabd05eb611ed12b484e83962e688b549` |
| 4:60 | 30 | 259 | `45cff9c6c07d878e9e369e92e60983ce238c1cea83068315c3e91d67511dad35` |

SHA-256 dihitung atas teks ayat Tanzil (bukan baris penuh beserta prefix `4|56|`). Tidak ada basmalah pada rentang ini (basmalah hanya di baris 4:1).

**4:56** — إِنَّ ٱلَّذِينَ كَفَرُوا۟ بِـَٔايَٰتِنَا سَوْفَ نُصْلِيهِمْ نَارًا كُلَّمَا نَضِجَتْ جُلُودُهُم بَدَّلْنَٰهُمْ جُلُودًا غَيْرَهَا لِيَذُوقُوا۟ ٱلْعَذَابَ ۗ إِنَّ ٱللَّهَ كَانَ عَزِيزًا حَكِيمًا

*Transliterasi (SKB 1987):* inna alladhīna kafarū biāyātinā sawfa nuṣlīhim nāran kullamā naḍijat julūduhum baddalnāhum julūdan ghayrahā liyadhūqū lʿadhāba inna llāha kāna ʿazīzan ḥakīman.

**4:57** — وَٱلَّذِينَ ءَامَنُوا۟ وَعَمِلُوا۟ ٱلصَّٰلِحَٰتِ سَنُدْخِلُهُمْ جَنَّٰتٍ تَجْرِى مِن تَحْتِهَا ٱلْأَنْهَٰرُ خَٰلِدِينَ فِيهَآ أَبَدًا ۖ لَّهُمْ فِيهَآ أَزْوَٰجٌ مُّطَهَّرَةٌ ۖ وَنُدْخِلُهُمْ ظِلًّا ظَلِيلًا

*Transliterasi (SKB 1987):* walladhīna āmanū waʿamilū lṣāliḥāti sanudkhiluhum jannātin tajrī min taḥtihā lanhāru khālidīna fīhā abadan lahum fīhā azwājun muṭahharatun wanudkhiluhum ẓillan ẓalīlan.

**4:58** — ۞ إِنَّ ٱللَّهَ يَأْمُرُكُمْ أَن تُؤَدُّوا۟ ٱلْأَمَٰنَٰتِ إِلَىٰٓ أَهْلِهَا وَإِذَا حَكَمْتُم بَيْنَ ٱلنَّاسِ أَن تَحْكُمُوا۟ بِٱلْعَدْلِ ۚ إِنَّ ٱللَّهَ نِعِمَّا يَعِظُكُم بِهِۦٓ ۗ إِنَّ ٱللَّهَ كَانَ سَمِيعًۢا بَصِيرًا

*Transliterasi (SKB 1987):* inna llāha yamurukum an tuʾaddū lamānāti ilā ahlihā wa-idhā ḥakamtum bayna nnāsi an taḥkumū bil-ʿadli inna llāha niʿimmā yaʿiẓukum bihi inna llāha kāna samīʿan baṣīran.

**4:59** — يَٰٓأَيُّهَا ٱلَّذِينَ ءَامَنُوٓا۟ أَطِيعُوا۟ ٱللَّهَ وَأَطِيعُوا۟ ٱلرَّسُولَ وَأُو۟لِى ٱلْأَمْرِ مِنكُمْ ۖ فَإِن تَنَٰزَعْتُمْ فِى شَىْءٍ فَرُدُّوهُ إِلَى ٱللَّهِ وَٱلرَّسُولِ إِن كُنتُمْ تُؤْمِنُونَ بِٱللَّهِ وَٱلْيَوْمِ ٱلْـَٔاخِرِ ۚ ذَٰلِكَ خَيْرٌ وَأَحْسَنُ تَأْوِيلًا

*Transliterasi (SKB 1987):* yāʾayyuhā alladhīna āmanū aṭīʿū llāha wa-aṭīʿū lrasūla wa-ulī l-amri minkum fa-in tanāzaʿtum fī shayʾin faruddūhu ilā llāhi wal-rasūli in kuntum tuʾminūna billāhi wal-yawmi lākhiri dhālika khayrun wa-aḥsanu tawīlan.

**4:60** — أَلَمْ تَرَ إِلَى ٱلَّذِينَ يَزْعُمُونَ أَنَّهُمْ ءَامَنُوا۟ بِمَآ أُنزِلَ إِلَيْكَ وَمَآ أُنزِلَ مِن قَبْلِكَ يُرِيدُونَ أَن يَتَحَاكَمُوٓا۟ إِلَى ٱلطَّٰغُوتِ وَقَدْ أُمِرُوٓا۟ أَن يَكْفُرُوا۟ بِهِۦ وَيُرِيدُ ٱلشَّيْطَٰنُ أَن يُضِلَّهُمْ ضَلَٰلًۢا بَعِيدًا

*Transliterasi (SKB 1987):* alam tara ilā alladhīna yazʿumūna annahum āmanū bimā unzila ilayka wamā unzila min qablika yurīdūna an yataḥākamū ilā aṭ-ṭāghūti waqad umirū an yakfurū bihi wayurīdu ash-shayṭānu an yuḍillahum ḍalālan baʿīdan.

**Hitungan token.** Per ayat 20/20/25/28/30 = **123**. Kumulatif: Surah 4 s.d. 4:60 = 1.265 + 123 = **1.388**; Juz 5 s.d. 4:60 = 663 + 123 = **786** (4:56–60 = 123, diverifikasi); Juz 4 FINAL tetap **2.606**; total lab = 10.862 + 123 = **10.985 + 29 kata Fatihah**. Pemeriksaan naif: 131 token spasi (4:56 = 21; 4:57 = 22; 4:58 = 28; 4:59 = 30; 4:60 = 30) − 8 tanda waqf mandiri − 0 basmalah = 123 ✓. Kar per ayat: 193/208/220/273/259 = 1.153.

**Hitungan codepoint rentang ini** (dari berkas Tanzil, programatis, atas baris penuh): syaddah 35, dagger-alif 17, waslah 24, maddah 10, sukun 50, U+06DF 14, fathatan 12, dammatan 3, kasratan 2, U+06E2 2, U+06E5 0, U+06E6 2, U+06E7 0, U+06ED 0, U+0654 2, tatweel 2. **Tidak ada codepoint baru** vs Surah 2. Tatweel Tanzil 2× pada rentang ini (4:56 #4 *biāyātinā* ×1; 4:59 #24 *l-ākhiri* ×1). U+0621 (hamzah mandiri) 4×: 4:57 #2 *āmanū*; 4:59 #3 *āmanū*, #14 *shayin*; 4:60 #7 *āmanū*.

**Tanda waqf mandiri rentang ini: 8** — 4:56: ۗ sesudah kata #15; 4:57: ۖ sesudah kata #13 dan #17; 4:58: ۞ di awal, ۚ sesudah kata #15, ۗ sesudah kata #20; 4:59: ۖ sesudah kata #10, ۚ sesudah kata #24; 4:60: tidak ada. **Kumulatif mushaf s.d. 4:60 = 810** (ۛ 4 / ۖ 246 / ۗ 216 / ۚ 300 / ۙ 6 / ۞ 33 / ۘ 5); Surah 4 saja s.d. 4:60 = 104 (ۚ 60 / ۖ 22 / ۗ 18 / ۞ 4).

**Transliterasi SKB 1987 (D-6042).** Diturunkan dari tokenline QAC dengan aturan yang sama seperti §3.1 dossier 4:46–50 (didokumentasikan di `translit-4-56-60.py`, diverifikasi 123/123 kata, tanpa apostrof QAC tersisa): apostrof QAC menandai sukun dan digugurkan, KECUALI bila sukun itu pada hamzah → ʾ (*tuʾaddū* 4:58:5; *tuʾminūna* 4:59:21; *shayʾin* 4:59:14 — preseden *yuʾminūna* 4:51:9); asimilasi syamsiah l-n → n- (*l-nāsi* → *nnāsi* 4:58:12 — preseden translit 3:37:4 'n-nāsa'), l-ṭ → ṭ- (*l-ṭāghūti* → *aṭ-ṭāghūti* 4:60:19 — preseden 2:256:12), l-sh → sh- (*l-shayṭānu* → *ash-shayṭānu* 4:60:26), l-ṣ → ṣ- (*l-ṣāliḥāti* → *lṣāliḥāti* 4:57:4, tanpa hubung seperti *lṣāliḥāti*); *l-laha* → *llāha*, *l-lahi* → *llāhi*, *bil-lahi* → *billāhi*; *l-amānāti* → *lamānāti*, *l-anhāru* → *lanhāru*, *l-rasūla* → *lrasūla*, *l-ākhiri* → *lākhiri* (qamariah l- tanpa hubung); *wa-alladhīna* → *walladhīna* (preseden 4:33); *yāayyuhā* → *yāʾayyuhā*; *sanud'khiluhum* → *sanudkhiluhum*, *wanud'khiluhum* → *wanudkhiluhum*; *nuṣ'līhim* → *nuṣlīhim*; *l-ʿadhāba* → *lʿadhāba*.

### §3.2 Posisi codepoint per kata (nomor lokus QAC)

| Ayat | Codepoint | Kata (lokus QAC) | Jumlah |
|---|---|---|---|
| 4:56 | syaddah | #1 *inna*, #2 *alladhīna*, #8 *kullamā*, #11 *baddalnāhum*, #16 *inna*, #17 *l-laha* | 6 |
| 4:56 | waslah | #2 *alladhīna*, #15 *l-ʿadhāba*, #17 *l-laha* | 3 |
| 4:56 | U+06DF | #3 *kafarū*, #14 *liyadhūqū* | 2 |
| 4:56 | tatweel | #4 *biāyātinā* | 1 |
| 4:56 | U+0654 | #4 *biāyātinā* | 1 |
| 4:56 | dagger-alif | #4 *biāyātinā*, #11 *baddalnāhum* | 2 |
| 4:56 | sukun | #5 *sawfa*, #6 *nuṣ'līhim* ×2, #9 *naḍijat*, #11 *baddalnāhum* ×2, #13 *ghayrahā*, #15 *l-ʿadhāba* | 8 |
| 4:56 | fathatan | #7 *nāran*, #12 *julūdan*, #19 *ʿazīzan*, #20 *ḥakīman* | 4 |
| 4:57 | waslah | #1 *wa-alladhīna*, #4 *l-ṣāliḥāti*, #10 *l-anhāru* | 3 |
| 4:57 | syaddah | #1 *wa-alladhīna*, #4 *l-ṣāliḥāti*, #6 *jannātin*, #14 *lahum*, #17 *muṭahharatun* ×2, #19 *ẓillan* | 7 |
| 4:57 | U+0621 | #2 *āmanū* | 1 |
| 4:57 | U+06DF | #2 *āmanū*, #3 *waʿamilū* | 2 |
| 4:57 | dagger-alif | #4 *l-ṣāliḥāti* ×2, #6 *jannātin*, #10 *l-anhāru*, #11 *khālidīna*, #16 *azwājun* | 6 |
| 4:57 | sukun | #5 *sanud'khiluhum* ×2, #7 *tajrī*, #9 *taḥtihā*, #10 *l-anhāru* ×2, #14 *lahum*, #16 *azwājun*, #18 *wanud'khiluhum* ×2 | 10 |
| 4:57 | kasratan | #6 *jannātin* | 1 |
| 4:57 | maddah | #12 *fīhā*, #15 *fīhā* | 2 |
| 4:57 | fathatan | #13 *abadan*, #19 *ẓillan*, #20 *ẓalīlan* | 3 |
| 4:57 | dammatan | #16 *azwājun*, #17 *muṭahharatun* | 2 |
| 4:58 | syaddah | #1 *inna*, #2 *l-laha*, #5 *tu-addū*, #12 *l-nāsi*, #16 *inna*, #17 *l-laha*, #18 *niʿimmā*, #21 *inna*, #22 *l-laha* | 9 |
| 4:58 | waslah | #2 *l-laha*, #6 *l-amānāti*, #12 *l-nāsi*, #15 *bil-ʿadli*, #17 *l-laha*, #22 *l-laha* | 6 |
| 4:58 | sukun | #3 *yamurukum* ×2, #6 *l-amānāti*, #8 *ahlihā*, #10 *ḥakamtum*, #11 *bayna*, #14 *taḥkumū*, #15 *bil-ʿadli* ×2 | 9 |
| 4:58 | U+06DF | #5 *tu-addū*, #14 *taḥkumū* | 2 |
| 4:58 | dagger-alif | #6 *l-amānāti* ×2, #7 *ilā* | 3 |
| 4:58 | maddah | #7 *ilā*, #20 *bihi* | 2 |
| 4:58 | U+06E6 | #20 *bihi* | 1 |
| 4:58 | fathatan | #24 *samīʿan*, #25 *baṣīran* | 2 |
| 4:58 | U+06E2 | #24 *samīʿan* | 1 |
| 4:59 | dagger-alif | #1 *yāayyuhā*, #12 *tanāzaʿtum*, #25 *dhālika* | 3 |
| 4:59 | maddah | #1 *yāayyuhā*, #3 *āmanū* | 2 |
| 4:59 | syaddah | #1 *yāayyuhā*, #2 *alladhīna*, #5 *l-laha*, #7 *l-rasūla*, #15 *faruddūhu*, #17 *l-lahi*, #18 *wal-rasūli*, #22 *bil-lahi* | 8 |
| 4:59 | waslah | #2 *alladhīna*, #5 *l-laha*, #7 *l-rasūla*, #9 *l-amri*, #17 *l-lahi*, #18 *wal-rasūli*, #22 *bil-lahi*, #23 *wal-yawmi*, #24 *l-ākhiri* | 9 |
| 4:59 | U+0621 | #3 *āmanū*, #14 *shayin* | 2 |
| 4:59 | U+06DF | #3 *āmanū*, #4 *aṭīʿū*, #6 *wa-aṭīʿū*, #8 *wa-ulī* | 4 |
| 4:59 | sukun | #9 *l-amri* ×2, #10 *minkum*, #12 *tanāzaʿtum* ×2, #14 *shayin*, #20 *kuntum*, #21 *tu'minūna*, #23 *wal-yawmi* ×2, #24 *l-ākhiri*, #26 *khayrun*, #27 *wa-aḥsanu*, #28 *tawīlan* | 14 |
| 4:59 | kasratan | #14 *shayin* | 1 |
| 4:59 | tatweel | #24 *l-ākhiri* | 1 |
| 4:59 | U+0654 | #24 *l-ākhiri* | 1 |
| 4:59 | dammatan | #26 *khayrun* | 1 |
| 4:59 | fathatan | #28 *tawīlan* | 1 |
| 4:60 | sukun | #1 *alam*, #5 *yazʿumūna*, #6 *annahum*, #10 *ilayka*, #14 *qablika*, #20 *waqad*, #23 *yakfurū*, #26 *l-shayṭānu*, #28 *yuḍillahum* | 9 |
| 4:60 | waslah | #4 *alladhīna*, #19 *l-ṭāghūti*, #26 *l-shayṭānu* | 3 |
| 4:60 | syaddah | #4 *alladhīna*, #6 *annahum*, #19 *l-ṭāghūti*, #26 *l-shayṭānu*, #28 *yuḍillahum* | 5 |
| 4:60 | U+0621 | #7 *āmanū* | 1 |
| 4:60 | U+06DF | #7 *āmanū*, #17 *yataḥākamū*, #21 *umirū*, #23 *yakfurū* | 4 |
| 4:60 | maddah | #8 *bimā*, #11 *wamā*, #17 *yataḥākamū*, #21 *umirū* | 4 |
| 4:60 | dagger-alif | #19 *l-ṭāghūti*, #26 *l-shayṭānu*, #29 *ḍalālan* | 3 |
| 4:60 | U+06E6 | #24 *bihi* | 1 |
| 4:60 | fathatan | #29 *ḍalālan*, #30 *baʿīdan* | 2 |
| 4:60 | U+06E2 | #29 *ḍalālan* | 1 |
| 4:56 | waqf mandiri | ۗ sesudah #15 | 1 |
| 4:57 | waqf mandiri | ۖ sesudah #13 | 1 |
| 4:57 | waqf mandiri | ۖ sesudah #17 | 1 |
| 4:58 | waqf mandiri | ۞ di awal | 1 |
| 4:58 | waqf mandiri | ۚ sesudah #15 | 1 |
| 4:58 | waqf mandiri | ۗ sesudah #20 | 1 |
| 4:59 | waqf mandiri | ۖ sesudah #10 | 1 |
| 4:59 | waqf mandiri | ۚ sesudah #24 | 1 |

### §3.3 Bimas (Kemenag 2019)

**Bimas GAGAL ke-52 (DRAF).** API 403, 34 byte: `{"code":403,"message":"Forbidden"}` (`bimas-4-56-webapi-verses.json`, `bimas-4-56-webapi-quran.json` — md5 `733f2b119fcb5a31e3b9656575ebee4a` untuk keduanya, **identik** dengan rentang lalu); ketiga endpoint situs/api-v1 (`bimas-4-56-attempt.json`, `bimas-quran-4-56-attempt.json`, `bimas-site-4-attempt-56-60.html`) mengembalikan shell 4.999 byte yang sama (md5 `1caa43f0912bba57f94bc772dec7c13a`, **identik** dengan rentang lalu — pola yang sama dengan rentang 4:36–40, 4:46–50 dan 4:51–55). Terjemahan 2019 / Latin / catatan kaki / waqf 4:56–60 TIDAK TERSEDIA — tidak diisi dari R33. Lubang kini **245 ayat (3:16–200 + 4:1–60)**.

**INSIDEN (dicatat, sudah dipulihkan).** Eksekusi pertama `fetch-4-56-60-web.py` menimpa berkas Bimas 4:51 karena nama berkas keluaran tidak ikut di-sed (nama berkas keluaran masih `bimas-4-51-*`). Isi yang tertimpa dipulihkan karena md5-nya identik dengan nilai 4:51 yang tercatat di dossier 4:51–55, lalu disalin ke nama `bimas-4-56-*` yang benar dan skrip diperbaiki. Tidak ada berkas rentang 4:51–55 lain yang tertimpa.

### §3.4 Saheeh (Quran.com API v4, translation 20)

Panjang teks Saheeh (karakter): 4:56 = 241; 4:57 = 213; 4:58 = 208; 4:59 = 256; 4:60 = 280. **Total 1.198 kar.** Catatan kaki `<sup>`: 0/0/0/0/1 = 1 (4:60 — `196121`).

- **4:56:** Indeed, those who disbelieve in Our verses - We will drive them into a fire. Every time their skins are roasted through, We will replace them with other skins so they may taste the punishment. Indeed, Allāh is ever Exalted in Might and Wise.
- **4:57:** But those who believe and do righteous deeds - We will admit them to gardens beneath which rivers flow, wherein they abide forever. For them therein are purified spouses, and We will admit them to deepening shade.
- **4:58:** Indeed, Allāh commands you to render trusts to whom they are due and when you judge between people to judge with justice. Excellent is that which Allāh instructs you. Indeed, Allāh is ever Hearing and Seeing.
- **4:59:** O you who have believed, obey Allāh and obey the Messenger and those in authority among you. And if you disagree over anything, refer it to Allāh and the Messenger, if you should believe in Allāh and the Last Day. That is the best [way] and best in result.
- **4:60:** Have you not seen those who claim to have believed in what was revealed to you, [O Muḥammad], and what was revealed before you? They wish to refer legislation to ṭāghūt,<sup foot_note=196121>1</sup> while they were commanded to reject it; and Satan wishes to lead them far astray.

### §3.5 Kemenag R33 vs pra-2019 (AlQuranCloud id.indonesian)

Panjang teks R33 (karakter): 4:56 = 235; 4:57 = 293; 4:58 = 277; 4:59 = 391; 4:60 = 405. **Total 1.601 kar.** Catatan kaki `<sup>`: 0/0/0/1/1 = 2 (4:59 — `135154`; 4:60 — `135155`). Panjang pra-2019 (AQC-id): 271/298/311/351/337 = **1.568 kar** (tanpa `<sup>`).

**Selisih yang perlu dicatat (D-6036).** Tidak ada pembalikan makna seperti D-5560 (4:25) pada rentang ini; selisih terjemahan dicatat: (a) Pada 4:56, R33 menulis "Kami ganti dengan kulit yang lain" sementara pra-2019 menulis "Kami ganti kulit mereka dengan kulit yang lain" — R33 menggugurkan "kulit mereka"; "agar" vs "supaya"; "Sungguh," vs "Sesungguhnya"; "Mahaperkasa, Mahabijaksana." vs "Maha Perkasa lagi Maha Bijaksana." (b) Pada 4:57, R33 menulis "Adapun orang-orang yang beriman dan mengerjakan kebajikan" sementara pra-2019 menulis "Dan orang-orang yang beriman dan mengerjakan amalan-amalan yang shaleh" — "Adapun" vs "Dan"; "kebajikan" vs "amalan-amalan yang shaleh"; "pasangan-pasangan" vs "isteri-isteri"; "mengalir di bawahnya sungai-sungai, mereka kekal di dalamnya selama-lamanya. Di sana" vs "di dalamnya mengalir sungai-sungai; kekal mereka di dalamnya; mereka di dalamnya". (c) Pada 4:58, R33 menulis "Sungguh, Allah menyuruhmu menyampaikan amanat" sementara pra-2019 menulis "Sesungguhnya Allah menyuruh kamu menyampaikan amanat" — "menyuruhmu" vs "menyuruh kamu"; "(menyuruh kamu)" hanya pra-2019; "hendaknya" vs "supaya"; "Sungguh, Allah sebaik-baik yang memberi pengajaran kepadamu" vs "Sesungguhnya Allah memberi pengajaran yang sebaik-baiknya kepadamu". (d) Pada 4:59, R33 menulis "Wahai orang-orang yang beriman! Taatilah Allah dan taatilah Rasul (Muhammad), dan Ulil Amri (pemegang kekuasaan) di antara kamu" sementara pra-2019 menulis "Hai orang-orang yang beriman, taatilah Allah dan taatilah Rasul (Nya), dan ulil amri di antara kamu" — "Wahai" vs "Hai"; "(Muhammad)" vs "(Nya)"; "Ulil Amri (pemegang kekuasaan)" vs "ulil amri"; "berbeda" vs "berlainan"; "benar-benar" hanya pra-2019; "Yang demikian itu, lebih utama (bagimu)" vs "Yang demikian itu lebih utama (bagimu)". (e) Pada 4:60, R33 menulis "Tidakkah engkau (Muhammad) memperhatikan orang-orang yang mengaku bahwa mereka telah beriman" sementara pra-2019 menulis "Apakah kamu tidak memperhatikan orang-orang yang mengaku dirinya telah beriman" — "Tidakkah engkau (Muhammad)" vs "Apakah kamu tidak"; "bahwa mereka" vs "dirinya"; "masih menginginkan ketetapan hukum kepada Tagut" vs "hendak berhakim kepada thaghut"; "setan" vs "syaitan"; "kesesatan" vs "penyesatan". Selisih lain seluruhnya stilistik (pilihan kata, tanda baca, ejaan). **Catatan: teks R33 4:56–60 semuanya berakhir titik (".")** — tidak ada yang berakhir koma seperti 4:53 rentang lalu.

**Teks R33 lengkap:**

- **4:56:** Sungguh, orang-orang yang kafir kepada ayat-ayat Kami, kelak akan Kami masukkan ke dalam neraka. Setiap kali kulit mereka hangus, Kami ganti dengan kulit yang lain, agar mereka merasakan azab. Sungguh, Allah Mahaperkasa, Mahabijaksana.
- **4:57:** Adapun orang-orang yang beriman dan mengerjakan kebajikan, kelak akan Kami masukkan ke dalam surga yang mengalir di bawahnya sungai-sungai, mereka kekal di dalamnya selama-lamanya. Di sana mereka mempunyai pasangan-pasangan yang suci, dan Kami masukkan mereka ke tempat yang teduh lagi nyaman.
- **4:58:** Sungguh, Allah menyuruhmu menyampaikan amanat kepada yang berhak menerimanya, dan apabila kamu menetapkan hukum di antara manusia hendaknya kamu menetapkannya dengan adil. Sungguh, Allah sebaik-baik yang memberi pengajaran kepadamu. Sungguh, Allah Maha Mendengar, Maha Melihat.
- **4:59:** Wahai orang-orang yang beriman! Taatilah Allah dan taatilah Rasul (Muhammad), dan Ulil Amri (pemegang kekuasaan)<sup foot_note=135154>1</sup> di antara kamu. Kemudian, jika kamu berbeda pendapat tentang sesuatu, maka kembalikanlah kepada Allah (Alquran) dan Rasul (sunahnya), jika kamu beriman kepada Allah dan hari kemudian. Yang demikian itu, lebih utama (bagimu) dan lebih baik akibatnya.
- **4:60:** Tidakkah engkau (Muhammad) memperhatikan orang-orang yang mengaku bahwa mereka telah beriman kepada apa yang diturunkan kepadamu dan kepada apa yang diturunkan sebelummu? Tetapi mereka<sup foot_note=135155>1</sup> masih menginginkan ketetapan hukum kepada Tagut, padahal mereka telah diperintahkan untuk mengingkari Tagut itu. Dan setan bermaksud menyesatkan mereka (dengan) kesesatan yang sejauh-jauhnya.

**Teks pra-2019 lengkap:**

- **4:56:** Sesungguhnya orang-orang yang kafir kepada ayat-ayat Kami, kelak akan Kami masukkan mereka ke dalam neraka. Setiap kali kulit mereka hangus, Kami ganti kulit mereka dengan kulit yang lain, supaya mereka merasakan azab. Sesungguhnya Allah Maha Perkasa lagi Maha Bijaksana.
- **4:57:** Dan orang-orang yang beriman dan mengerjakan amalan-amalan yang shaleh, kelak akan Kami masukkan mereka ke dalam surga yang di dalamnya mengalir sungai-sungai; kekal mereka di dalamnya; mereka di dalamnya mempunyai isteri-isteri yang suci, dan Kami masukkan mereka ke tempat yang teduh lagi nyaman.
- **4:58:** Sesungguhnya Allah menyuruh kamu menyampaikan amanat kepada yang berhak menerimanya, dan (menyuruh kamu) apabila menetapkan hukum di antara manusia supaya kamu menetapkan dengan adil. Sesungguhnya Allah memberi pengajaran yang sebaik-baiknya kepadamu. Sesungguhnya Allah adalah Maha Mendengar lagi Maha Melihat.
- **4:59:** Hai orang-orang yang beriman, taatilah Allah dan taatilah Rasul (Nya), dan ulil amri di antara kamu. Kemudian jika kamu berlainan pendapat tentang sesuatu, maka kembalikanlah ia kepada Allah (Al Quran) dan Rasul (sunnahnya), jika kamu benar-benar beriman kepada Allah dan hari kemudian. Yang demikian itu lebih utama (bagimu) dan lebih baik akibatnya.
- **4:60:** Apakah kamu tidak memperhatikan orang-orang yang mengaku dirinya telah beriman kepada apa yang diturunkan kepadamu dan kepada apa yang diturunkan sebelum kamu? Mereka hendak berhakim kepada thaghut, padahal mereka telah diperintah mengingkari thaghut itu. Dan syaitan bermaksud menyesatkan mereka (dengan) penyesatan yang sejauh-jauhnya.

**Selisih R33 vs pra-2019 per ayat (difflib, kata demi kata, teks mentah termasuk `<sup>`, autojunk=False):** 4:56 (rasio 0,7778) — "**Sungguh,**" vs "**Sesungguhnya**"; "**mereka**" hanya pra-2019; "**kulit mereka**" hanya pra-2019; "**agar**" vs "**supaya**"; "**Mahaperkasa, Mahabijaksana.**" vs "**Maha Perkasa lagi Maha Bijaksana.**"; 4:57 (rasio 0,6905) — "**Adapun**" vs "**Dan**"; "**kebajikan,**" vs "**amalan-amalan yang shaleh,**"; "**mereka**" hanya pra-2019; "**mengalir di bawahnya sungai-sungai, mereka kekal**" vs "**mengalir sungai-sungai; kekal**"; "**selama-lamanya. Di sana**" vs "**mengalir sungai-sungai; kekal**"; "**di dalamnya; mereka di dalamnya**" hanya pra-2019; "**pasangan-pasangan**" vs "**isteri-isteri**"; 4:58 (rasio 0,6757) — "**Sungguh,**" vs "**Sesungguhnya**"; "**menyuruhmu**" vs "**menyuruh kamu**"; "**(menyuruh kamu)**" hanya pra-2019; "**kamu**" hanya R33; "**hendaknya**" vs "**supaya**"; "**menetapkannya**" vs "**menetapkan**"; "**sebaik-baik yang**" hanya R33; "**yang sebaik-baiknya**" hanya pra-2019; "**adalah**" hanya pra-2019; "**Mendengar,**" vs "**Mendengar lagi**"; 4:59 (rasio 0,7308) — "**Wahai**" vs "**Hai**"; "**beriman! Taatilah**" vs "**beriman, taatilah**"; "**(Muhammad),**" vs "**(Nya),**"; "**Ulil Amri (pemegang kekuasaan)<sup foot_note=135154>1</sup>**" vs "**ulil amri**"; "**Kemudian,**" vs "**Kemudian**"; "**berbeda**" vs "**berlainan**"; "**ia**" hanya pra-2019; "**(Alquran)**" vs "**(Al Quran)**"; "**(sunahnya),**" vs "**(sunnahnya),**"; "**benar-benar**" hanya pra-2019; "**itu,**" vs "**itu**"; 4:60 (rasio 0,6374) — "**Tidakkah engkau (Muhammad)**" vs "**Apakah kamu tidak**"; "**bahwa mereka**" vs "**dirinya**"; "**sebelummu? Tetapi mereka<sup foot_note=135155>1</sup> masih menginginkan ketetapan hukum**" vs "**sebelum kamu? Mereka hendak berhakim**"; "**Tagut,**" vs "**thaghut,**"; "**diperintahkan untuk**" vs "**diperintah**"; "**Tagut**" vs "**thaghut**"; "**setan**" vs "**syaitan**"; "**kesesatan**" vs "**penyesatan**".

### §3.6 Quran.com v4 / AlQuranCloud / Bayna.co / batas mushaf

**QC v4 — jumlah kata.** QC `text_uthmani` per ayat: 20/20/25/28/30 kata murni = **123** — COCOK 5/5 dengan hitungan Tanzil (sebelum fetch QAC). Kata per ayat 4:56–4:60: 20, 20, 25, 28, 30.

**QC v4 — strict vs strip.** `text_uthmani` ketat: **0/5** (kelima ayat berbeda hanya karena tatweel); **5/5 setelah strip tatweel** (U+0640). Total tatweel QC: **16** (4:56 = 3; 4:57 = 5; 4:58 = 2; 4:59 = 3; 4:60 = 3) vs Tanzil: **2**. Posisi tatweel QC: 4:56 #4 *biāyātinā* ×2, #11 *baddalnāhum* ×1; 4:57 #4 *l-ṣāliḥāti* ×2, #6 *jannātin*, #10 *l-anhāru*, #11 *khālidīna*; 4:58 #6 *l-amānāti* ×2; 4:59 #1 *yāayyuhā*, #12 *tanāzaʿtum*, #24 *l-ākhiri*; 4:60 #19 *l-ṭāghūti*, #26 *l-shayṭānu*, #29 *ḍalālan*. (Pola lama: tatweel QC hanya pada kata ber-alif panjang/dagger-alif; pada rentang ini ke-16 tatweel QC duduk pada kata ber-dagger-alif.)

**AQC — strict vs strip.** Strict: **0/5**. U+06ED total **9** (2/4/1/1/1) vs Tanzil **0**; U+06E2 AQC **4** (0/1/1/1/1) vs Tanzil **2** (0/0/1/0/1); U+06E6 2 = 2; tatweel AQC 1 vs Tanzil 2. Per ayat AQC (06ED/06E2/0621/tat): 4:56 2/0/0/1; 4:57 4/1/1/0; 4:58 1/1/0/0; 4:59 1/1/3/0; 4:60 1/1/1/0. TNZ 0621: 0/1/0/2/1. **Strip-U+06ED saja: 3/5** (4:57, 4:59 gagal); **strip-U+06ED+U+06E2: 4/5** (4:59 gagal); **strip + tatweel: 4/5** (4:59 gagal). 4:57 menguji prosedur dua-codepoint (AQC punya U+06E2 ekstra di *jannātin*; strip-06ED saja gagal, strip-keduanya lolos). **4:59 berbeda di satu lokus**: *l-ākhiri* #24 — AQC U+0621 vs Tanzil tatweel+U+0654; normalisasi global U+0621→U+0654 GAGAL (merusak lokus yang sepakat #3, #14); hanya normalisasi per-lokus yang akan merekonsiliasi. Kesimpulan: normalisasi U+0621→U+0654 HANYA sah bila kedua sumber berbeda pada lokus itu (aturan D-5839); pada rentang ini lokus yang berbeda hanya *l-ākhiri* 4:59:24 (D-6039).

**Bayna.co MATI (DRAF).** `bayna.co/quran/4/56` → 404, 5.418 byte (`bayna-4-56-60.html`, md5 `d9f57f8c49651ac767f456a8fc113ec6`). Tidak ada verifikasi Bayna; morfologi bersandar pada QAC + Quran.com API v4 saja.

**Batas mushaf (QC + AQC sepakat 5/5).** 4:56–57 halaman **87**, rukuk **69**, rubʿ **34**; 4:58–59 halaman **87**, rukuk **69**, rubʿ **35**; 4:60 halaman **88**, rukuk **70**, rubʿ **35**; kelima ayat hizb **9**, juz **5** — **batas baru: rubʿ 35 (dari 4:58), halaman 88 dan rukuk 70 (dari 4:60)**. Catatan: `hizbQuarter` AQC adalah nomor rubʿ 1–240, BUKAN nomor hizb 1–60 — perbandingan `rub_el_hizb_number` QC dengan `hizbQuarter` AQC (COCOK 5/5).


---

## §4. Morfologi (QAC Leeds)

### §4.1 Tabel 123 lokus (penomoran kata QAC; lema mengikuti bentuk kata yang tertera, preseden D-4419)
| Lokus | Kata | Lema | Akar | Kelas | Status |
|---|---|---|---|---|---|
| 4:56:1 | inna | — |  | ACC | fungsi |
| 4:56:2 | alladhīna | — |  | REL | fungsi |
| 4:56:3 | kafarū | kafara | k-f-r | V | TERVALIDASI |
| 4:56:4 | biāyātinā | āyah | ʾ-y-y | P | TERVALIDASI |
| 4:56:5 | sawfa | — |  | FUT | fungsi |
| 4:56:6 | nuṣ'līhim | aṣlā | ṣ-l-y | V | TERVALIDASI |
| 4:56:7 | nāran | nār | n-w-r | N | TERVALIDASI |
| 4:56:8 | kullamā | kullamā | k-l-l | T | TERVALIDASI |
| 4:56:9 | naḍijat | naḍija | n-ḍ-j | V | TERVALIDASI |
| 4:56:10 | julūduhum | jild | j-l-d | N | TERVALIDASI |
| 4:56:11 | baddalnāhum | baddala | b-d-l | V | TERVALIDASI |
| 4:56:12 | julūdan | jild | j-l-d | N | TERVALIDASI |
| 4:56:13 | ghayrahā | ghayr | gh-y-r | N | TERVALIDASI |
| 4:56:14 | liyadhūqū | dhāqa | dh-w-q | PRP | TERVALIDASI |
| 4:56:15 | l-ʿadhāba | ʿadhāb | ʿ-dh-b | N | TERVALIDASI |
| 4:56:16 | inna | — |  | ACC | fungsi |
| 4:56:17 | l-laha | Allāh | ʾ-l-h | PN | DRAF |
| 4:56:18 | kāna | kāna | k-w-n | V | TERVALIDASI |
| 4:56:19 | ʿazīzan | ʿazīz | ʿ-z-z | N | TERVALIDASI |
| 4:56:20 | ḥakīman | ḥakīm | ḥ-k-m | ADJ | TERVALIDASI |
| 4:57:1 | wa-alladhīna | — |  | CONJ | fungsi |
| 4:57:2 | āmanū | āmana | ʾ-m-n | V | TERVALIDASI |
| 4:57:3 | waʿamilū | ʿamila | ʿ-m-l | CONJ | TERVALIDASI |
| 4:57:4 | l-ṣāliḥāti | ṣāliḥ | ṣ-l-ḥ | N | TERVALIDASI |
| 4:57:5 | sanud'khiluhum | adkhala | d-kh-l | FUT | TERVALIDASI |
| 4:57:6 | jannātin | jannah | j-n-n | N | TERVALIDASI |
| 4:57:7 | tajrī | jarā | j-r-y | V | TERVALIDASI |
| 4:57:8 | min | — |  | P | fungsi |
| 4:57:9 | taḥtihā | taḥt | t-ḥ-t | N | TERVALIDASI |
| 4:57:10 | l-anhāru | nahr | n-h-r | N | TERVALIDASI |
| 4:57:11 | khālidīna | khālid | kh-l-d | N | TERVALIDASI |
| 4:57:12 | fīhā | — |  | P | fungsi |
| 4:57:13 | abadan | abad | ʾ-b-d | T | TERVALIDASI |
| 4:57:14 | lahum | — |  | P | fungsi |
| 4:57:15 | fīhā | — |  | P | fungsi |
| 4:57:16 | azwājun | zawj | z-w-j | N | TERVALIDASI |
| 4:57:17 | muṭahharatun | muṭahhar | ṭ-h-r | ADJ | TERVALIDASI |
| 4:57:18 | wanud'khiluhum | adkhala | d-kh-l | CONJ | TERVALIDASI |
| 4:57:19 | ẓillan | ẓill | ẓ-l-l | N | TERVALIDASI |
| 4:57:20 | ẓalīlan | ẓalīl | ẓ-l-l | ADJ | TERVALIDASI |
| 4:58:1 | inna | — |  | ACC | fungsi |
| 4:58:2 | l-laha | Allāh | ʾ-l-h | PN | DRAF |
| 4:58:3 | yamurukum | amara | ʾ-m-r | V | TERVALIDASI |
| 4:58:4 | an | — |  | SUB | fungsi |
| 4:58:5 | tu-addū | addā | ʾ-d-y | V | TERVALIDASI |
| 4:58:6 | l-amānāti | amānah | ʾ-m-n | N | TERVALIDASI |
| 4:58:7 | ilā | — |  | P | fungsi |
| 4:58:8 | ahlihā | ahl | ʾ-h-l | N | TERVALIDASI |
| 4:58:9 | wa-idhā | — |  | REM | fungsi |
| 4:58:10 | ḥakamtum | ḥakama | ḥ-k-m | V | TERVALIDASI |
| 4:58:11 | bayna | bayn | b-y-n | LOC | TERVALIDASI |
| 4:58:12 | l-nāsi | nās | n-w-s | N | TERVALIDASI |
| 4:58:13 | an | — |  | SUB | fungsi |
| 4:58:14 | taḥkumū | ḥakama | ḥ-k-m | V | TERVALIDASI |
| 4:58:15 | bil-ʿadli | ʿadl | ʿ-d-l | P | TERVALIDASI |
| 4:58:16 | inna | — |  | ACC | fungsi |
| 4:58:17 | l-laha | Allāh | ʾ-l-h | PN | DRAF |
| 4:58:18 | niʿimmā | niʿma | n-ʿ-m | V | TERVALIDASI |
| 4:58:19 | yaʿiẓukum | waʿaẓa | w-ʿ-ẓ | V | TERVALIDASI |
| 4:58:20 | bihi | — |  | P | fungsi |
| 4:58:21 | inna | — |  | ACC | fungsi |
| 4:58:22 | l-laha | Allāh | ʾ-l-h | PN | DRAF |
| 4:58:23 | kāna | kāna | k-w-n | V | TERVALIDASI |
| 4:58:24 | samīʿan | samīʿ | s-m-ʿ | N | TERVALIDASI |
| 4:58:25 | baṣīran | baṣīr | b-ṣ-r | ADJ | TERVALIDASI |
| 4:59:1 | yāayyuhā | — |  | VOC | fungsi |
| 4:59:2 | alladhīna | — |  | REL | fungsi |
| 4:59:3 | āmanū | āmana | ʾ-m-n | V | TERVALIDASI |
| 4:59:4 | aṭīʿū | aṭāʿa | ṭ-w-ʿ | V | TERVALIDASI |
| 4:59:5 | l-laha | Allāh | ʾ-l-h | PN | DRAF |
| 4:59:6 | wa-aṭīʿū | aṭāʿa | ṭ-w-ʿ | CONJ | TERVALIDASI |
| 4:59:7 | l-rasūla | rasūl | r-s-l | N | TERVALIDASI |
| 4:59:8 | wa-ulī | ūlū | ʾ-w-l | CONJ | TERVALIDASI |
| 4:59:9 | l-amri | amr | ʾ-m-r | N | TERVALIDASI |
| 4:59:10 | minkum | — |  | P | fungsi |
| 4:59:11 | fa-in | — |  | REM | fungsi |
| 4:59:12 | tanāzaʿtum | tanāzaʿa | n-z-ʿ | V | TERVALIDASI |
| 4:59:13 | fī | — |  | P | fungsi |
| 4:59:14 | shayin | shayʾ | sh-y-ʾ | N | TERVALIDASI |
| 4:59:15 | faruddūhu | radda | r-d-d | RSLT | TERVALIDASI |
| 4:59:16 | ilā | — |  | P | fungsi |
| 4:59:17 | l-lahi | Allāh | ʾ-l-h | PN | DRAF |
| 4:59:18 | wal-rasūli | rasūl | r-s-l | CONJ | TERVALIDASI |
| 4:59:19 | in | — |  | COND | fungsi |
| 4:59:20 | kuntum | kāna | k-w-n | V | TERVALIDASI |
| 4:59:21 | tu'minūna | āmana | ʾ-m-n | V | TERVALIDASI |
| 4:59:22 | bil-lahi | Allāh | ʾ-l-h | P | DRAF |
| 4:59:23 | wal-yawmi | yawm | y-w-m | CONJ | TERVALIDASI |
| 4:59:24 | l-ākhiri | ākhir | ʾ-kh-r | ADJ | TERVALIDASI |
| 4:59:25 | dhālika | — |  | DEM | fungsi |
| 4:59:26 | khayrun | khayr | kh-y-r | N | TERVALIDASI |
| 4:59:27 | wa-aḥsanu | aḥsan | ḥ-s-n | CONJ | TERVALIDASI |
| 4:59:28 | tawīlan | taʾwīl | ʾ-w-l | N | TERVALIDASI |
| 4:60:1 | alam | — |  | INTG | fungsi |
| 4:60:2 | tara | raʾā | r-ʾ-y | V | TERVALIDASI |
| 4:60:3 | ilā | — |  | P | fungsi |
| 4:60:4 | alladhīna | — |  | REL | fungsi |
| 4:60:5 | yazʿumūna | zaʿama | z-ʿ-m | V | TERVALIDASI |
| 4:60:6 | annahum | — |  | ACC | fungsi |
| 4:60:7 | āmanū | āmana | ʾ-m-n | V | TERVALIDASI |
| 4:60:8 | bimā | — |  | P | fungsi |
| 4:60:9 | unzila | anzala | n-z-l | V | TERVALIDASI |
| 4:60:10 | ilayka | — |  | P | fungsi |
| 4:60:11 | wamā | — |  | CONJ | fungsi |
| 4:60:12 | unzila | anzala | n-z-l | V | TERVALIDASI |
| 4:60:13 | min | — |  | P | fungsi |
| 4:60:14 | qablika | qabl | q-b-l | N | TERVALIDASI |
| 4:60:15 | yurīdūna | arāda | r-w-d | V | TERVALIDASI |
| 4:60:16 | an | — |  | SUB | fungsi |
| 4:60:17 | yataḥākamū | taḥākama | ḥ-k-m | V | TERVALIDASI |
| 4:60:18 | ilā | — |  | P | fungsi |
| 4:60:19 | l-ṭāghūti | ṭāghūt | ṭ-gh-y | N | TERVALIDASI |
| 4:60:20 | waqad | — |  | REM | fungsi |
| 4:60:21 | umirū | amara | ʾ-m-r | V | TERVALIDASI |
| 4:60:22 | an | — |  | SUB | fungsi |
| 4:60:23 | yakfurū | kafara | k-f-r | V | TERVALIDASI |
| 4:60:24 | bihi | — |  | P | fungsi |
| 4:60:25 | wayurīdu | arāda | r-w-d | CONJ | TERVALIDASI |
| 4:60:26 | l-shayṭānu | shayṭān | sh-ṭ-n | PN | DRAF |
| 4:60:27 | an | — |  | SUB | fungsi |
| 4:60:28 | yuḍillahum | aḍalla | ḍ-l-l | V | TERVALIDASI |
| 4:60:29 | ḍalālan | ḍalāl | ḍ-l-l | N | TERVALIDASI |
| 4:60:30 | baʿīdan | baʿīd | b-ʿ-d | ADJ | TERVALIDASI |

### §4.2 Komposisi

**84 berkonten (76 TERVALIDASI + 8 DRAF) + 39 fungsi = 123.** Per ayat: 4:56 — 16 (15 T + 1 D) + 4; 4:57 — 15 (15 T + 0 D) + 5; 4:58 — 17 (14 T + 3 D) + 8; 4:59 — 20 (17 T + 3 D) + 8; 4:60 — 16 (15 T + 1 D) + 14. Lokus DRAF 8: ʾ-l-h ×7 (4:56:17 *l-laha* PN; 4:58:2, 4:58:17, 4:58:22 *l-laha* PN; 4:59:5 *l-laha* PN; 4:59:17 *l-lahi* PN; 4:59:22 *bil-lahi* P — 4:59:22 *bil-lahi* kelas P, bukan PN) + sh-ṭ-n ×1 (4:60:26 *l-shayṭānu* PN DRAF — preseden 4:38:14 + standar-korpus §11 A12 TAHAN DRAF). Semua mengikuti QAC tokenline; selisih dengan preseden dicatat sebagai DRAF untuk putusan penyelarasan di masa depan; angka rentang ini tidak diubah.

**57 akar berbeda, 64 lema.** Enam akar berlema ganda: ḥ-k-m (*taḥākama*/*ḥakama*/*ḥakīm*), ʾ-m-n (*amānah*/*āmana*), ẓ-l-l (*ẓalīl*/*ẓill*), ʾ-m-r (*amara*/*amr*), ʾ-w-l (*taʾwīl*/*ūlū*), ḍ-l-l (*aḍalla*/*ḍalāl*).

### §4.3 Akar baru (3)

**TIGA akar baru — j-l-d, n-ḍ-j, z-ʿ-m** — 0-hit pola eksak `| j-l-d |`, `| n-ḍ-j |`, `| z-ʿ-m |` atas seluruh berkas `.md` di `hidden_files` (750 berkas, tidak termasuk berkas kerja rentang ini):

- **j-l-d** — *julūduhum* 4:56:10, lema *jild* (N); *julūdan* 4:56:12 bentuk kedua. Bentuk *julūduhum* adalah kemunculan pertama akar j-l-d di mushaf. Bentuk-bentuk j-l-d yang asli menurut urutan mushaf: *julūduhum* 4:56, *julūdan* 4:56, lalu 24:2, 24:4 — hit lain hanya 24:2 dan 24:4.
- **n-ḍ-j** — *naḍijat* 4:56:9, lema *naḍija* (V). Bentuk *naḍijat* adalah kemunculan pertama — dan satu-satunya bentuk n-ḍ-j — di mushaf (1×).
- **z-ʿ-m** — *yazʿumūna* 4:60:5, lema *zaʿama* (V). Bentuk *yazʿumūna* adalah kemunculan pertama akar z-ʿ-m di mushaf. Bentuk-bentuk z-ʿ-m yang asli: 15 hit total di mushaf, pertama 4:60:5.

**BUKAN akar baru (verifikasi varian bebas):** **t-ḥ-t** — *taḥtihā* 4:57:9; akar ini sudah masuk lab lewat *taḥtihā* 2:266:12 (TERVALIDASI, A-1683; pola eksak `| t-ḥ-t |` 18 hit). Bentuk-bentuk t-ḥ-t muncul 18× di mushaf (pertama 2:266).

**Total akar lab menjadi 610 (600 TERVALIDASI, 10 DRAF).**

**Peringatan metode.** Pencarian substring akar di Tanzil ternormalisasi BERISIK — banyak positif palsu dari akar lain yang berbagi huruf. Klaim "kemunculan pertama" di atas memakai penyaringan manual atas bentuk-bentuk yang asli, bukan hitungan substring mentah.

### §4.4 Daftar akar (57 akar berbeda; hitungan lokus rentang ini)

| Akar | Lokus | Lema |
|---|---|---|
| ʾ-b-d | 1 | abad |
| ʾ-d-y | 1 | addā |
| ʾ-h-l | 1 | ahl |
| ʾ-kh-r | 1 | ākhir |
| ʾ-l-h | 7 | Allāh |
| ʾ-m-n | 5 | āmana, amānah |
| ʾ-m-r | 3 | amara, amr |
| ʾ-w-l | 2 | taʾwīl, ūlū |
| ʾ-y-y | 1 | āyah |
| b-d-l | 1 | baddala |
| b-y-n | 1 | bayn |
| b-ʿ-d | 1 | baʿīd |
| b-ṣ-r | 1 | baṣīr |
| d-kh-l | 2 | adkhala |
| dh-w-q | 1 | dhāqa |
| gh-y-r | 1 | ghayr |
| j-l-d | 2 | jild |
| j-n-n | 1 | jannah |
| j-r-y | 1 | jarā |
| k-f-r | 2 | kafara |
| k-l-l | 1 | kullamā |
| k-w-n | 3 | kāna |
| kh-l-d | 1 | khālid |
| kh-y-r | 1 | khayr |
| n-h-r | 1 | nahr |
| n-w-r | 1 | nār |
| n-w-s | 1 | nās |
| n-z-l | 2 | anzala |
| n-z-ʿ | 1 | tanāzaʿa |
| n-ʿ-m | 1 | niʿma |
| n-ḍ-j | 1 | naḍija |
| q-b-l | 1 | qabl |
| r-d-d | 1 | radda |
| r-s-l | 2 | rasūl |
| r-w-d | 2 | arāda |
| r-ʾ-y | 1 | raʾā |
| s-m-ʿ | 1 | samīʿ |
| sh-y-ʾ | 1 | shayʾ |
| sh-ṭ-n | 1 | shayṭān |
| t-ḥ-t | 1 | taḥt |
| w-ʿ-ẓ | 1 | waʿaẓa |
| y-w-m | 1 | yawm |
| z-w-j | 1 | zawj |
| z-ʿ-m | 1 | zaʿama |
| ʿ-d-l | 1 | ʿadl |
| ʿ-dh-b | 1 | ʿadhāb |
| ʿ-m-l | 1 | ʿamila |
| ʿ-z-z | 1 | ʿazīz |
| ḍ-l-l | 2 | aḍalla, ḍalāl |
| ḥ-k-m | 4 | taḥākama, ḥakama, ḥakīm |
| ḥ-s-n | 1 | aḥsan |
| ṣ-l-y | 1 | aṣlā |
| ṣ-l-ḥ | 1 | ṣāliḥ |
| ṭ-gh-y | 1 | ṭāghūt |
| ṭ-h-r | 1 | muṭahhar |
| ṭ-w-ʿ | 2 | aṭāʿa |
| ẓ-l-l | 2 | ẓalīl, ẓill |

### §4.5 Ẓarf — SATU saksi baru (saksi 123 = *wa-idhā* 4:58:9; saksi bebas berikutnya 124)

**SATU saksi ẓarf baru pada rentang ini: *wa-idhā* 4:58:9 → saksi 123** (REM + T, tanpa akar; preseden B2 per-lokus: *wa-idhā* 2:170:1 = saksi 31, 4:8:1 = saksi 117, 3:119:9/13 = saksi 96/97). Saksi ẓarf bebas berikutnya **124**.

*Kullamā* 4:56:8 (T berakar k-l-l) → berkonten, BUKAN saksi (preseden 3:37:10; B4 TAHAN DRAF hanya untuk lokus lama 2:87:17/2:100:1). *Abadan* 4:57:13 (T berakar ʾ-b-d) → berkonten, lokus baru saksi *abadan* (2:95). *Bayna* 4:58:11 (LOC berakar b-y-n) → berkonten, BUKAN saksi (preseden 4:23:44, 4:29:7, 4:35:17). *Taḥtihā* 4:57:9 (N berakar t-ḥ-t) → berkonten, BUKAN saksi (label N; preseden *ladunhu*/*baynihimā*/*ʿindi*).

D-1509 TIDAK terpicu (*idhā* ≠ *idh*; *wa-idhā* ≠ *wa-idh*). Kelas *wa-idhā* diputus REM (konvensi segmen pertama 4:51–55, preseden 4:8:1) — ketegangan dengan *fa-idhā* 4:25:35 yang dikelas T dicatat.

### §4.6 Catatan lema

- *julūduhum* 4:56:10 / *julūdan* 4:56:12 — j-l-d; lema *jild* (N); akar baru.
- *naḍijat* 4:56:9 — n-ḍ-j; lema *naḍija* (V); akar baru; satu-satunya bentuk n-ḍ-j di mushaf.
- *yazʿumūna* 4:60:5 — z-ʿ-m; lema *zaʿama* (V); akar baru.
- *l-ṭāghūti* 4:60:19 — ṭ-gh-y; lema *ṭāghūt* (N); BUKAN akar baru (preseden 2:256:12).
- *l-shayṭānu* 4:60:26 — sh-ṭ-n; lema *shayṭān* (PN DRAF; preseden 4:38:14 + standar-korpus §11 A12 TAHAN DRAF).
- *taḥtihā* 4:57:9 — t-ḥ-t; lema *taḥt* (N); BUKAN akar baru (preseden 2:266:12, A-1683).
- *sanud'khiluhum* 4:57:5 — d-kh-l; lema *adkhala* (FUT; preseden *sayuṭawwaqūna* 3:180:17); *wanud'khiluhum* 4:57:18 — CONJ (preseden *wasayaṣlawna* 4:10:12, lema ṣalā, ṣ-l-y).
- *liyadhūqū* 4:56:14 — dh-w-q; lema *dhāqa* (PRP); *faruddūhu* 4:59:15 — r-d-d; lema *radda* (RSLT); *niʿimmā* 4:58:18 — n-ʿ-m; lema *niʿma* (V) TERVALIDASI; *qablika* 4:60:14 — q-b-l; lema *qabl* TERVALIDASI (4:26:9, 4:47:12); *l-nāsi* 4:58:12 — n-w-s; lema *nās* TERVALIDASI mengikuti 4:51–55 (ketegangan dengan DRAF 4:36–40 dicatat).
- *kullamā* 4:56:8 — k-l-l; lema *kullamā* (T; preseden 3:37:10); *abadan* 4:57:13 — ʾ-b-d; lema *abad* (T); *bayna* 4:58:11 — b-y-n; lema *bayn* (LOC; preseden 4:23:44, 4:29:7, 4:35:17).
- *wa-idhā* 4:58:9 — REM tanpa akar = saksi 123 (preseden B2 per-lokus); ketegangan dengan *fa-idhā* 4:25:35 (T) dicatat.
- *tu-addū* 4:58:5 — ʾ-d-y; lema *addā* (V); *nuṣ'līhim* 4:56:6 — ṣ-l-y; lema *aṣlā* (V); *baddalnāhum* 4:56:11 — b-d-l; lema *baddala* (V).
- *yataḥākamū* 4:60:17 — ḥ-k-m; lema *taḥākama* (V); *ḥakamtum* 4:58:10 / *taḥkumū* 4:58:14 — ḥ-k-m; lema *ḥakama*; *ḥakīman* 4:56:20 — ḥ-k-m; lema *ḥakīm* (ADJ).
- *l-amānāti* 4:58:6 — ʾ-m-n; lema *amānah* (N); *wa-ulī* 4:59:8 — ʾ-w-l; lema *ūlū* (CONJ); *tawīlan* 4:59:28 — ʾ-w-l; lema *taʾwīl* (N); *ẓillan* 4:57:19 — ẓ-l-l; lema *ẓill* (N); *ẓalīlan* 4:57:20 — ẓ-l-l; lema *ẓalīl* (ADJ); *l-amri* 4:59:9 — ʾ-m-r; lema *amr* (N); *yamurukum* 4:58:3 / *umirū* 4:60:21 — ʾ-m-r; lema *amara*; *yuḍillahum* 4:60:28 — ḍ-l-l; lema *aḍalla* (V); *ḍalālan* 4:60:29 — ḍ-l-l; lema *ḍalāl* (N).
- *l-laha* / *l-lahi* / *bil-lahi* — lihat §4.2 (kelas ʾ-l-h, pola D-5332): *l-laha* 4:56:17, 4:58:2, 4:58:17, 4:58:22, 4:59:5 PN; *l-lahi* 4:59:17 PN; *bil-lahi* 4:59:22 P.
- *fa-in* 4:59:11 — REM fungsi (segmen pertama fa konjungsi + partikel syarat; tidak berakar); *waqad* 4:60:20 — REM fungsi.

### §4.7 Verifikasi

- QAC `wordmorphology.jsp`: **123/123** halaman terambil, bad = [].
- Mismatch fungsi-vs-akar: **0** — tidak ada lokus fungsi yang QAC-nya berakar dan tidak ada lokus berkonten yang QAC-nya tanpa akar pada rentang ini.
- Komposisi dihitung programatis atas `morph-rows-4-56-60.json` (123 baris; berkonten = berakar, mengikuti konvensi dossier 3:196–200) dan disamakan urutan tabel §4.1 dengan JSON.
- Verifikasi akar baru: pola eksak `| j-l-d |`, `| n-ḍ-j |`, `| z-ʿ-m |` atas 750 berkas `.md` di `hidden_files` (tidak termasuk berkas kerja rentang ini) — ketiganya 0 hit; varian bebas diperiksa: `| t-ḥ-t |` 18 hit — BUKAN baru.
- Verifikasi kemunculan pertama/terakhir dari Tanzil ternormalisasi (dengan penyaringan manual atas positif palsu): *julūduhum* pertama 4:56 (hit lain hanya 24:2, 24:4); *naḍijat* 1× (4:56 — pertama dan satu-satunya); *yazʿumūna* pertama 4:60 (15 hit total); *taḥtihā* pertama 2:266 (18 hit).
- Token: 20/20/25/28/30 = 123 (Tanzil programatis; QC v4 kata murni COCOK 5/5 sebelum fetch QAC).


---
erahkan Amanat Sebelum kita terus kepada penafsiran, terlebih dahulu kita lihat sebab turun ayat yang akan kita tafsirkan ini. "Sesungguhnya Allah memerintahkan kamu supaya menunaikan amant kepada ahlinya.""). Ekor 4:58 = kutipan matn ayat 59 semata (142 kar: "Wahai orang-orang yang beriman! Taatlah kamu kepada Allah dan taalah kamu kepada Rasul dan kepada orang-orang yang berkuasa di antara kamu."). Ekor 4:59 = matn 60–63 (1.720 kar, dari "(60) Tidakkah engkau lihat" di 1548581; tag "(pangkal ayat 60)" di dalam ekor korup menjadi "gkal ayat 60)"; ekor berakhir pada kutipan ulang matn 4:60). Ekor 4:60 = kutipan matn ayat 63 (95 kar: "Mereka itu adalah orang-orang yang telah diketahui oleh Allah apa yang ada dalam hati mereka."); segmen 60 berakhir di tag "(pangkal ayat 63)" 1555185 — Hamka mengelompokkan 60–62 dalam satu segmen. Header yang dikurangkan: 4:57 "(Ayat 57) 1263" 29 kar (header "(Ayat 58) 1265" DI DALAM ekor, tidak ganda); 4:58 "(Ayat 58) 1267/1269/1271/1273/1275" 145 kar; 4:59 "(Ayat 59) 1277/1279/1281/1283/1285/1287" 174 kar; 4:60 "(Ayat 60-62) 1289" 32 kar. Footer "Tafsir Al-Azhar (Juzu' 5)" TIDAK dikurangkan (preseden rentang lalu). **Halaman ≈1263–1289 (DRAF, inferensi dari header).** Tag "(pangkal ayat 61)" 0× di wilayah QS 4 (satu-satunya kemunculan di hamka02.txt ada di norm 251939, QS 3:61 — mubahalah); "(Ayat 60)" 0×; header "(Ayat 60-62) 1289" di 1550458 ada di dalam segmen 60.

**Derau Hamka = 0 (D-6056).** Pemindaian menemukan 9 bentang garbled matn di tengah komentar + 1 di dalam ekor — semuanya artefak DI DALAM kutipan matn (hadis/ayat), TIDAK diukur sebagai derau per preseden 4:27/4:48 (seperti bentang 457 kar di segmen 51): 4:57 rel 5584–5637 (53 kar, matn hadis pohon syurga); 4:58 rel 1923–1975 (52 kar, khutbah Fathu Makkah), 12328–12364 (36 kar, hadis al-Hakim), 19428–19482 (54 kar, sebelum "Dirawikan oleh Bukhari"), 28671–28716 (45 kar, hadis tiga tanda munafik), 28910–28935 (25 kar, hadis "Tidak ada iman..."); 4:59 rel 4363–4390 (27 kar, matn 3:159), 4529–4555 (26 kar, matn 42:38), 5179–5215 (36 kar, hadis agama/dunia); 4:59 rel 31602–31865 (263 kar, matn 4:60) DI DALAM ekor 1.720 kar — sudah terkandung dalam ekor, tidak ganda. Total garbled matn tidak-diukur: 53 + 212 + 89 + 263. Tidak ada karakter Arab di segmen mana pun (0×); token digit di 58/59 semuanya normal (halaman 1266–1287, rujukan ayat, nomor urut).

**Ringkasan Hamka (kata-kata sendiri):**

**4:56 (3.129 kar) — Ganti kulit, bidang ghaib.** Kufur = menampik kebenaran; ayat = tanda Tuhan di alam + perintah Allah; pokok kedua kepercayaan = hidup kedua kali (setelah mati, hidup kembali). Ganti kulit masuk bidang ghaib/*sam'iyat* — tak usah dikaji caranya, karena memang tidak bisa; yang wajib dikaji: jangan menampik ayat Allah. Maha Gagah + Maha Bijaksana — pintu taubat tetap terbuka.

**4:57 (6.005 kar) — Syurga, kekal, dan bidadari.** Iman + amal shalih tak terpisah; syurga indah subur tenteram; kekal tanpa batas; maut sekali sebagai pintu gerbang dari *al-Hayah al-Faniyah* (kehidupan fana) ke *al-Hayah al-Baqiyah* (kehidupan kekal). Isteri suci (bidadari) suci dari haid/nifas dan cacat duniawi. Kisah pengembala hitam Habsyi di Khaibar: masuk Islam, mengembalikan kambing gembalaannya, syahid sebelum sempat shalat, disambut dua bidadari. "Lindungan yang melindungi" = Rahmat Ilahi (Jalaluddin Rumi: tingkat terakhir evolusi hidup). Hadis pohon syurga: pengendara 100 tahun tak habis mengelilinginya (Bukhari-Muslim).

**4:58 (29.202 kar) — Amanat dan adil.** Asbab Ibnu Katsir: Usman bin Thalhah, kunci Ka'bah, Fathu Makkah; riwayat Ibnu Ishak (tawaf, hancurkan berhala, khutbah, Ali meminta kunci, dikembalikan ke Usman); Ibnu Jarir; as-Suyuti (turun di dalam Ka'bah); Umar (belum pernah dengar sebelumnya); Ibnu Mardawaihi (Abbas yang meminta); Rasyid Ridha menyangsikan — Umar juga berkata begitu tentang 3:144; tidak jadi soal kapan turun, yang penting isi. Tiga kalimat: "sesungguhnya" / nama Allah / "memerintahkan". Nabi berhak sebagai penakluk tetapi mengembalikan kunci. Latar *siqayah-hijabah* (Qushaiy, Darun-Nadwah, al-Liwaa', pembagian Abdi-Manaf vs Abdid-Daar, Hasyim). Tujuan umum: Muhammad bin Ka'ab, Zaid bin Aslam, Syahr bin Hausyab (untuk amir-amir); Ibnu Abbas (umum). Imam Malik (harta musafir). Ibnu Taimiyah *as-Siyasah asy-Syar'iyyah*: wajib serahkan tugas kepada yang cakap; hadis al-Hakim; Umar (pilih-kasih = khianat); dari amir sampai qadhi/panglima/menteri/pemungut bea/imam/muazin/guru/amirul haj; jangan beri jabatan kepada yang memintanya (Bukhari). Bernegara = bagian agama; umat membentuk pimpinan; syahadat = serahkan pimpinan. Musyawarah memilih Khalifah: Abu Bakar; Khalid di Yarmuk (Umar tak setuju, Abu Bakar bertanggung jawab); Umar menurunkan Khalid, ganti Abu Ubaidah; Khalid taat; Umar kemudian mengakui. "Orang baik" belum tentu ahli: Abu Zar; Abdullah bin Umar ditolak ayahnya jadi Khalifah. Hadis Bukhari: amanat disia-siakan → tunggulah saatnya. Amanat meluas: tukang, petani, buruh, ulama, guru, ibu-bapa, suami-isteri. Amanat se-rumpun dengan aman dan bersaudara dengan iman; amanat Allah kepada insan (33:72). Pokok kedua: keadilan — pidato Abu Bakar; Fatimah mencuri pun dipotong tangannya; isteri Nabi hukum dua kali lipat; Ali vs Yahudi di hadapan Qadhi Syuraih (5 kaidah kesamaan sikap); Imam Syafi'i (samakan sikap bukan rasa hati); hakim tak boleh jamu pihak berperkara. Dua pedoman: amanat + adil. Perempuan berjalan sendiri Hirah → Makkah tanpa gangguan. Pembagian amanat tiga: hamba-Tuhan; sesama hamba; insan-diri (ar-Razi). Kesehatan: suntikan TCD, jangan minum air mentah saat kolera. Hadis tiga tanda munafik; hadis "Tidak ada iman tanpa amanat" (Ahmad, Ibnu Hibban dari Anas).

**4:59 (30.244 kar) — Ulil Amri dan musyawarah.** Taat Allah (puncak; undang-undang negara saja tak menjamin keamanan); taat Rasul (contoh teladan; shalat/haji; taat Allah+Rasul = pegang al-Quran dan as-Sunnah); taat Ulil Amri *minkum* (dua arti: di antara / daripada kamu). Pemerintahan sejak hijrah: 4 pembantu utama + 6 orang; pelanggaran penjaga lereng Uhud. Urusan dibagi dua: agama (tunggu wahyu); umum (Syura; 3:159, 42:38; hasil musyawarah wajib ditaati). Hadis "kamu lebih tahu urusan dunia kamu". Uhud: Nabi (bertahan di kota); musyawarah (keluar) — Nabi tunduk; setelah azam, bertawakkal. Tiga pokok pembangunan kekuasaan. Contoh haji (kapal) dan pertahanan negara (fardhu 'ain bila musuh masuk). Bentuk Ulil Amri tidak dicampuri agama (*self-determination*; Ibnu Khaldun, *Muqaddimah* — Toynbee mengakuinya sebagai guru). Suksesi: Abu Bakar, Umar, Usman via panitia enam orang Abdurrahman bin Auf, Ali, Mu'awiyah, Daumatul Jandal, Hasan, Yazid. *Amiril Mu'minin* (gelar baru zaman Umar). *Ahlul-Halli wal-Aqdi* (Muhajirin, Anshar, Badar, panglima; Wali/gubernur). Mu'awiyah/*'ashabiyah* (Hasan Basri: syura rusak; pembela: tak dapat berbuat lain). Ulil Amri bukan hanya ulama agama (Muhammad Abduh: direktur, profesor, sarjana, wartawan). Mengembalikan perselisihan kepada Allah dan Rasul (nash, ruh syari'at, pendapat ulama terdahulu, qiyas). Imam al-A'zham memutuskan bila selisih karena hawa nafsu. Pintu ijtihad tidak tertutup (bukan hanya ibadat; 39:18). Contoh Sultan Mahmud II (1223–1255 H / 1808–1839 M; Janissari kolot vs ilmu perang Eropa; opsir Prancis pensiunan Napoleon; propaganda "meniru kafir"; demonstrasi 50.000 Janissari; Bendera Jihad Pusaka Nabi; 5 meriam, ~40.000 mayat). Kesimpulan 58–59 = dasar mendirikan kekuasaan: amanat → keadilan; bai'at; trias politika tidak dibicarakan al-Quran (Umar mengangkat Qadhi Syuraih terpisah); sumber hukum: al-Quran, Sunnah, ijtihad → ijma' dan qiyas. Ulil Amri *minkum* (berkuasa karena dipercayai/dipilih). Musyawarah pokok prinsip (42:38 — Hamka menulis "ayat 28", SALAH NOMOR, lihat §5.8). *Bughat* (49:9). ar-Razi (Ali: kewajiban imam + kewajiban rakyat); az-Zamakhsyari (amir zalim tidak wajib ditaati). Hadis Ahmad dari Ali: sariyah Anshar memerintahkan masuk api — Nabi: taat hanya kepada yang ma'ruf. Jawaban Tabi'in kepada Amir Bani Umaiyah; at-Thaibi (pengulangan "taat" untuk Rasul, tidak untuk Ulil Amri).

**4:60 (4.743 kar) — Iman separuh-separuh.** Rangkaian: jibt/thaghut → amanat+adil → taat → celaan iman separuh-separuh. Mengaku beriman kepada Taurat/Zabur/Injil/al-Quran (= mengaku Islam) tetapi minta hukum kepada thaghut (undang-undang buatan manusia sewenang-wenang); syaitan ingin jiwa belah/porak-poranda; agama bukan hanya hubungan pribadi; syaitan bisa manusia; negeri penjajah jadi syaitan. Ayat 61: munafik berpaling; hanya mau kembali bila menguntungkan. Ayat 62: bila bahaya menimpa, bersumpah "maksud kami hanya kebaikan dan perdamaian". Taat harus keseluruhan — contoh: shalat ikut Allah tetapi bersimpuh di kubur, minta tolong tukang tenung, undang-undang Romawi/Kristen. Akibat celaka, "nasi sudah jadi bubur".

### §5.2 Mishbah — Tafsir Al-Mishbah

| Blok | Segmen (mentah) | Panjang norm | Derau awal | Header | Derau tengah | Proper | Terjemahan | Komentar |
|---|---|---|---|---|---|---|---|---|
| AYAT 56 | 1032962–1036035 | 3.006 | 88 | 39 | 0 | **2.879** | 271 | 2.608 |
| AYAT 57 | 1036035–1039476 | 3.356 | 168 | 39 | 0 | **3.149** | 293 | 2.856 |
| KELOMPOK VIII (AYAT 58–59 + komentar 60–61) | 1039476–1050437 | 10.683 | 190 | 120 | 396 | **9.977** | 296 | 9.681 |
| **Total** | | **17.045** | **446** | **198** | **396** | **16.005** | **860** | **15.145** |

**KELOMPOK VII (AYAT 44–57) BERAKHIR di 4:57 (D-6064).** KELOMPOK VIII (AYAT 58–59) dibuka mentah 1039476 dan berakhir di tag AYAT 62 (1050437); komentar blok VIII membahas ayat 58–59 dan berlanjut ke 60–61 (tanpa kutipan terjemahan tersendiri untuk 59/60/61 — seperti tr50 di 4:46–50).

**Folio DRAF (D-6065) — ketegangan metode.** Formula lama (372 + seg − 385) memberi AYAT 56 → 474, AYAT 57 → 475, KELOMPOK VIII → 476; kalibrasi form-feed pdftotext (footer tercetak '479' di baris 18515; page-break \x0c di baris 18301/18345/18383/18423/18462/18492/18516/…) memberi AYAT 56 → **476**, AYAT 57 → **477**, KELOMPOK VIII (tr58, halaman pembuka) → **479**. Selisih sistematis +2/+2/+3; formula lama untuk AYAT 53-55 (473) vs ff (474) masih dalam ±1 yang dinyatakan. Penomoran seg formula tidak dapat direkonstruksi (tag AYAT/KELOMPOK di `mishbah2.txt` hanya 331; AYAT 56 adalah tag #240, bukan #487). Jangkar '372' ada di `mishbah2.txt` baris 18084, tepat sebelum header "Kelompok III ayat 15-16 Surah an-Nisa' (4)". Baris pdftotext: AYAT 56 baris 18385, AYAT 57 baris 18435, AYAT 59 baris 18612, AYAT 62 baris 18725; pdftotext 'AYAT 58' 0×, 'KELOMPOK VIII' 2×. Tag AYAT 59/60/61 di awal `mishbah2.txt` (255065/261150/263388) dan pdftotext (4666/4709) adalah QS 3:59–61 (Ali 'Imran), BUKAN 4:59–61. 'AYAT 60-61' gabungan 0× di `mishbah2.txt`. **Diajukan ke koordinator (§9, pertanyaan 3): metode folio mana yang dipakai, dan apakah folio 473 dossier 4:51–55 (AYAT 53-55) dikoreksi ke 474.**

**Terjemahan Mishbah (D-6066).** tr56 ADA 271 kar (tanpa kutip; 273 dengan kutip — konvensi tanpa kutip dikonfirmasi: tr53 4:51–55 = 131 tanpa kutip); tr57 ADA 293 kar (kutip pembuka '‘' korup; teks mengandung artefak OCR "didalamya", "sudi" [= suci], "Kdmi" [= Kami], dicatat apa adanya); tr58 ADA 296 kar (tanpa kutip; 298 dengan kutip); **tr59 TIDAK ADA di `mishbah2.txt` (tersedia di pdftotext, 338 kar)** — "Wahai orang-orang yang beriman, taatilah Allah dan taatilah Rasul (Nya), dan ulil amri di antara kamu. Maka jika kamu tarik menarik pendapat tentang sesuatu, maka kembalikanlah ia kepada Allah (al-Qur'an) dan Rasul (Sunnahnya), jika kamu benar-benar beriman kepada Allah dan hari Kemudian. Yang demikian itu baik dan lebih baik akibatnya." (pdftotext baris 18624–18628, dengan artefak OCR "orang-orangyang", "Makajik a", "tank menarik"); **tr60/tr61 TIDAK ADA di kedua sumber lokal.** Ayat 59/60/61 dibahas komentarnya tanpa kutipan terjemahan tersendiri (seperti tr50 di 4:46–50).

**Celah primer blok VIII (D-6067, DRAF).** `mishbah2.txt` kehilangan isi antara "mempersalahkan " (rel 6772) dan "Wewenang yang diperoleh" (rel 6921) — di pdftotext (baris 18604–18650, ≈2.124 kar ternormalisasi) berisi: kutipan 4:105 + hadis doa orang teraniaya + tag AYAT 59 + matn garbled + tr59 + pembuka komentar 59 ("Ayat ini dan ayat-ayat sesudahnya masih berhubungan erat..." + "Secara khusus dapat dikatakan..."). Juga kehilangan ujung blok (derau span B): di pdftotext (baris 18707–18721, ≈871 kar) berisi lanjutan qiyas + lembaga eksekutif/yudikatif/legislatif + pesan utama mengembalikan kepada Allah dan Rasul + bahasan 60–61. Total yang hilang dari `mishbah2.txt` ≈ 2.995 kar, terselamatkan di pdftotext. **Diajukan ke koordinator (§9, pertanyaan 4): apakah komentar 59/60/61 dihitung dari pdftotext atau tetap dicatat sebagai celah `mishbah2.txt`.**

**Derau Mishbah (D-6068).** Derau awal 56 = 88 (tag + matn garbled s.d. '“' tr56); derau awal 57 = 168 (tag + matn garbled s.d. '‘' tr57); derau awal VIII = 190 (tag + matn garbled s.d. '“' tr58). Derau tengah VIII = 396 (span A rel 6772–6921 = 149 kar, dari sesudah "mempersalahkan " s.d. sebelum "Wewenang"; span B rel 10395–10642 = 247 kar, dari "n'lai-g'" s.d. header IX). Header yang dihitung: blok 56 "Kelompok Vil ayat 57 Surah an-Nisa’ (4)" 39 kar (rel 2232, tengah); blok 57 "Surah an-Nisd’ (4) Kelompok VII ayat 57" 39 kar (rel 1606, tengah); blok VIII 120 kar = 38 kar rel 1597 ("Surah an-Nisa’ (4) Kelompok yu ayat 58") + 41 kar rel 9437 ("Surah an-Nisda’ (4) Kelompok VIII ayat 59") + 41 kar ekor rel 10642 ("Surah an-Nisa’ (4) Kelompok IX ayat 62-63"). TIDAK dihitung: 40 kar rel 4226 ("Kelompok VIII ayat 58 Surah an-Nisa’ (4)") karena DI DALAM kutipan hadis [4194:4286]; 40 kar rel 6878 karena DI DALAM derau tengah span A (preseden D-5921). ' $ ' 0× di blok 56/57; 3× di blok VIII (rel 126, 4266, 6795 — dua di dalam garble, satu di dalam kutipan hadis).

**Ringkasan Mishbah (kata-kata sendiri):**

**4:56 (komentar 2.608 kar) — Bukan hanya Yahudi.** Bukan hanya Yahudi tetapi semua kafir; kafir = menutupi kebenaran dan bukti keesaan Allah serta kebenaran utusan-Nya. Kulit diganti setiap kali hangus sehingga pedih tak berhenti — karena di dunia tak berhenti durhaka. Maha Perkasa + Maha Bijaksana (balasan disesuaikan perilaku). "Kami ganti kulit" — ada yang memahami majazi, tetapi hakiki lebih baik: riwayat Mu'adz bin Jabal ("Kulit mereka diganti setiap saat seratus kali") dibenarkan Umar; ditunjang hakikat ilmiah (saraf kulit paling sensitif terhadap panas/dingin; mukjizat ilmiah).

**4:57 (komentar 2.856 kar) — Lawan dan janji.** Kebiasaan al-Qur'an menyebut sesuatu lalu lawannya agar manusia memilih yang terbaik. "Beriman dengan iman yang benar dan mengerjakan amal saleh sebagai bukti dan buah keimanan". Surga di bawah pohon-pohon dan sekitar istana. Pasangan disucikan berulang-ulang — bukan hanya haid, tetapi dengki, cemburu, kebohongan, keculasan, pengkhianatan. "Tempat yang teduh berkesinambungan" — tidak terik, tidak dingin. *Sin* (sa-) pada janji surga vs *saufa* pada ancaman neraka: *saufa* = waktu relatif lebih lama — kafir diberi waktu lebih lama untuk insaf/taubat; mukmin dihibur — segera masuk surga, penantian Mahsyar tak terlalu lama. *Ẓillan ẓalīlan* — pengulangan akar kata untuk kesempurnaan.

**4:58–61 (komentar 9.681 kar) — Prinsip-prinsip pokok kekuasaan.** Setelah kesudahan mukmin/kafir, kini ketetapan hukum: jiwa benci siksa, mendamba nikmat; perintah dikaitkan dengan tujuan/dampak agar mudah dilaksanakan; perintah tidak sekaligus dan tidak berdiri sendiri. Setelah keburukan Yahudi (tidak menunaikan amanah kitab suci), tuntunan bagi Muslimin — sangat ditekankan karena ayat langsung menyebut nama Allah. Amanah = diserahkan untuk dipelihara dan dikembalikan; lawan khianat; asas keimanan (hadis "Tidak ada iman bagi yang tidak memiliki amanah"); sendi utama interaksi, melahirkan ketenangan batin lalu keyakinan. Bentuk jamak karena amanah bukan hanya material: manusia-Allah, manusia-manusia, manusia-lingkungan, manusia-diri. "Apabila kamu menetapkan hukum" (tidak semua orang berwenang — syarat: pengetahuan hukum, tatacara, kasus) vs perintah amanah (setiap manusia menerima amanah secara potensial sebelum lahir dan aktual sejak akil baligh — 33:72). Adil tanpa membedakan agama/keturunan/ras. Teguran kepada Nabi yang hampir teperdaya dalih muslim munafik (4:105 — hanya di pdftotext). Wewenang dari masyarakat (pemilihan umum), Pemerintah yang sah, atau — Thahir Ibn Asyur — dari sifat/kriteria terpuji (ulama/cendekiawan jujur punya otoritas tanpa penunjukan). 58–59 = prinsip-prinsip pokok kekuasaan/pemerintahan (Rasyid Ridha: "Seandainya tidak ada ayat lain yang berbicara tentang pemerintahan, maka kedua ayat ini telah memadai"). Taat kepada ulil amri dengan garis bawah "tidak dibenarkan taat kepada makhluk dalam kemaksiatan kepada Khaliq" (hadis Bukhari-Muslim via Ibn Umar; contoh lampu lalu lintas). Taat = tunduk, menerima dengan tulus, menemani (ikut berpartisipasi). Hadis "agama adalah nasihat" (HR Muslim via Tamim ad-Dari) — nasihat = dukungan positif termasuk kontrol sosial. Dalil syariat: (1) al-Qur'an, (2) sunnah, (3) ijma' (dari "ulī al-amri minkum"), (4) qiyas (dari perintah mengembalikan kepada nilai-nilai al-Qur'an dan as-Sunnah, dengan berijtihad). Lembaga eksekutif/yudikatif/legislatif (hanya pdftotext). Pesan utama: mengembalikan segala sesuatu kepada Allah dan Rasul. Ayat-ayat sesudahnya mengecam yang mencari sumber hukum selain Rasul (4:60–61).

**Rujukan Mishbah TERVALIDASI:** 33:72 (amanah ditawarkan kepada langit/bumi/gunung-gunung — "innā ʿaraḍnā al-amānah...") COCOK dari Tanzil; 4:105 ("wa lā takun lil-khā'inīna khaṣīmā" — hanya di pdftotext) COCOK dari Tanzil.

### §5.3 Tahlili (Kemenag)

Panjang (kar) / kata: 4:56 = 418/59; 4:57 = 535/77; 4:58 = 2.869/394; 4:59 = 2.371/328; 4:60 = 1.161/162. **Total 7.354 kar / 1.020 kata.** Arab di Tahlili 0/0/129/124/0 = **253 kar (4:58 — kutipan 4:58 sendiri + hadis Fatimah; 4:59 — kutipan 16:44 + hadis taat)**. Rujukan silang terverifikasi: 16:44 COCOK (kutipan Arab "wa-anzalnā ilayka adh-dhikra li-tubayyina lin-nāsi mā nuzzila ilayhim", dilabel "(an-Naḥl/16:44)").

**Ringkasan Tahlili (kata-kata sendiri):**

**4:56:** Allah tak membiarkan kafir; kulit diganti setiap kali hangus sampai tak merasakan lagi, agar senantiasa menderita.

**4:57:** Beruntung orang beriman yang ditandai amal saleh, taat dan patuh, menjauhi larangan walau mempertaruhkan jiwa; dianugerahi segala nikmat surga, kekal.

**4:58:** Amanat = sesuatu yang dipercayakan untuk dilaksanakan sebaik-baiknya; luas: amanat Allah kepada hamba (laksanakan perintah, jauhi larangan, manfaatkan nikmat untuk *taqarrub*), amanat sesama (kembalikan titipan tanpa kurang, tidak menipu, pelihara rahasia; a. adil penguasa terhadap rakyat tanpa membeda-bedakan, sekalipun keluarga/anak sendiri — hadis Fatimah, "law saraqat Fāṭimah bint Muḥammad la-qaṭaʿtu yadahā", *rawāhu ash-shaykhān ʿan ʿĀ'ishah*; b. adil ulama terhadap awam — akidah benar, amal bermanfaat, pendidikan baik, usaha halal, nasihat, fatwa; c. adil suami-istri — kewajiban masing-masing, tidak membeberkan rahasia), amanat terhadap diri (berbuat yang menguntungkan dunia-agama); jangan sekali-kali diabaikan.

**4:59:** Taat kepada Allah, Rasul, dan ulil amri agar tercipta kemaslahatan umum; a. taat perintah Allah dengan mengamalkan al-Qur'an sekalipun berat (perintah mengandung maslahat, larangan mengandung mudarat); b. laksanakan ajaran Rasul — ditugaskan menjelaskan al-Qur'an (16:44); c. patuh kepada ulil amri — bila sepakat, wajib laksanakan dengan syarat tidak bertentangan dengan al-Qur'an dan hadis; bila bertentangan, tidak wajib bahkan wajib menentang (hadis "tidak dibenarkan taat kepada makhluk dalam maksiat kepada Khaliq", riwayat Ahmad); d. bila diperselisihkan dan tak tercapai kata sepakat, kembalikan kepada al-Qur'an dan hadis; bila tidak terdapat di dalamnya, dikiaskan kepada yang ada persamaannya — hanya oleh orang berilmu.

**4:60:** Allah memerintahkan Rasul memperhatikan orang yang mengaku beriman kepada al-Qur'an dan kitab-kitab sebelumnya tetapi bertahkim kepada Tagut; Tagut = Ka'ab bin al-Asyraf (Yahudi yang selalu memusuhi Nabi dan kaum Muslimin); ada yang mengatakan Abu Barzah al-Aslami (tukang tenung di masa Nabi); termasuk berhala-berhala dan setiap orang yang membuat/menetapkan hukum secara tidak benar; disesatkan setan dengan penyesatan yang sangat jauh.

### §5.4 Wajiz / Ringkas + F-334

Panjang (kar) / kata: Wajiz (surahquran) 456/634/671/1004/821 = **3.586 kar / 490 kata**; Ringkas (qurano) 456/634/671/1005/822 = **3.588 kar**.

**Ringkas = Wajiz verbatim 5/5 (D-6075).** Selisih semata-mata artefak spasi/tanda kutip/hubung: 4:56 same-norm True; 4:57 False (hanya ' vs ’: Al-Qur'an vs Al-Qur’an); 4:58 False (sama, "AlQur'an" vs "Al-Qur’an" — qurano menghilangkan hubung); 4:59 False (1005 vs 1004 — ' vs ’ + spasi ekstra ringkas sebelum koma, "Allah," vs "Allah,"); 4:60 False (822 vs 821 — ' vs ’ + spasi ekstra ringkas sebelum koma, "kepadamu," vs "kepadamu,"). Difflib karakter autojunk=False: 1,0000 / 0,9984 / 0,9985 / 0,9975 / 0,9982.

**F-334 = 28, NAIK dari 26 (D-6076).** 4:57 berbagi **2 delapan-gram** dengan Mishbah (metode sensitif-tanda-baca yang dikunci, blok utuh termasuk terjemahan; 4:56/58/59/60 = 0):
- "dan Kami masukkan mereka ke tempat yang teduh"
- "yang beriman dengan iman yang benar dan mengerjakan"

Keduanya dari komentar blok 57: yang pertama restatement tr57 yang bersih "Kami" (bukan dari kutipan tr57 yang ber-OCR "Kdmi"); yang kedua parafrase pembuka komentar ("Orang-orang yang beriman dengan iman yang benar dan mengerjakan amal-amal saleh..."). **Ini perubahan kedua F-334 sejak dikunci di 24 (24→26→28)** — metode yang dikunci menghitung delapan-gram bersama atas blok Mishbah utuh (termasuk terjemahan) tanpa kecuali; dossier ini mencatat kenaikan 26 → 28 sebagai putusan D-6076 dan mengajukan konfirmasi ke koordinator (§9, pertanyaan 1).

**Ringkasan Wajiz (kata-kata sendiri):**

**4:56:** Usai menjelaskan pembangkangan kaum Yahudi, pada ayat ini Allah lalu menjelaskan adanya kaum selain Yahudi yang juga durhaka. Sungguh, orang-orang yang kafir kepada ayat-ayat Kami, siapa pun mereka, kelak akan Kami masukkan ke dalam neraka sebagai ganjaran atas kekafiran mereka. Setiap kali kulit mereka sudah terbakar hangus, Kami ganti dengan kulit baru yang lain, agar mereka merasakan azab yang sangat pedih. Sungguh, Allah Mahaperkasa, Mahabijaksana.

**4:57:** Sudah menjadi kebiasaan Al-Qur’an untuk menyebut sesuatu lalu menyebut lawannya. Setelah menjelaskan apa yang menimpa orang kafir, ayat ini lalu menjelaskan apa yang didapatkan oleh orang beriman. Adapun orang-orang yang beriman dengan iman yang benar dan mengerjakan kebajikan sebagai bukti dari keimanan mereka, kelak akan Kami masukkan mereka ke dalam surga yang mengalir di bawahnya sungai-sungai, dan mereka kekal di dalamnya selama-lamanya. Di sana, di dalam surga itu, mereka mempunyai pasangan-pasangan yang suci, dan Kami masukkan mereka ke tempat yang teduh lagi nyaman yang tidak terlalu panas dan tidak pula terlalu dingin.

**4:58:** Dua ayat terakhir dijelaskan kesudahan dari dua kelompok mukmin dan kafir, yakni tentang kenikmatan dan siksaan, maka sekarang AlQur’an mengajarkan suatu tuntunan hidup yakni tentang amanah. Sungguh, Allah Yang Mahaagung menyuruhmu menyampaikan amanat secara sempurna dan tepat waktu kepada yang berhak menerimanya, dan Allah juga menyuruh apabila kamu menetapkan hukum di antara manusia yang berselisih hendaknya kamu menetapkannya dengan keputusan yang adil. Sungguh, Allah yang telah memerintahkan agar memegang teguh amanah serta menyuruh berlaku adil adalah sebaik-baik yang memberi pengajaran kepadamu. Sungguh, Allah adalah Tuhan Yang Maha Mendengar, Maha Melihat.

**4:59:** Agar penetapan hukum dengan adil tersebut dapat dijalankan dengan baik, maka diperlukan ketaatan terhadap siapa penetap hukum itu. Ayat ini memerintahkan kaum muslim agar menaati putusan hukum, yang secara hirarkis dimulai dari penetapan hukum Allah. Wahai orang-orang yang beriman! Taatilah perintah-perintah Allah dalam AlQur’an, dan taatilah pula perintah-perintah Rasul Muhammad, dan juga ketetapan-ketetapan yang dikeluarkan oleh Ulil Amri pemegang kekuasaan di antara kamu selama ketetapan-ketetapan itu tidak melanggar ketentuan Allah dan Rasul-Nya. Kemudian, jika kamu berbeda pendapat tentang sesuatu masalah yang tidak dapat dipertemukan, maka kembalikanlah kepada nilai-nilai dan jiwa firman Allah, yakni Al-Qur’an, dan juga nilai-nilai dan jiwa tuntunan Rasul dalam bentuk sunahnya, sebagai bukti jika kamu benar-benar beriman kepada Allah dan hari Kemudian. Yang demikian itu lebih utama bagimu dan lebih baik akibatnya, baik untuk kehidupan dunia kamu, maupun untuk kehidupan akhirat kelak.

**4:60:** Setelah menjelaskan bagaimana sikap yang harus diperankan oleh orang-orang beriman, maka ayat berikutnya menjelaskan sifat buruk yang dimiliki oleh orang-orang munafik. Tidakkah engkau, wahai Nabi Muhammad dan kaum muslim, memperhatikan dengan seksama dan cermat, bagaimana orang-orang yang mengaku bahwa mereka telah beriman kepada apa yang diturunkan kepadamu, yakni Al-Qur’an, dan juga beriman kepada apa yang diturunkan sebelummu, yakni Taurat, Zabur, dan Injil? Tetapi mereka, orang-orang munafik itu, masih menginginkan ketetapan hukum kepada Tagut, padahal mereka telah diperintahkan oleh Yang Mahakuasa melalui kitab yang diturunkan-Nya, untuk mengingkari Tagut itu. Dan sikap mereka seperti itu telah dipengaruhi oleh setan yang bermaksud menyesatkan mereka dari jalan Allah dengan kesesatan yang sejauh-jauhnya.

### §5.5 Jalalayn / Mokhtasar + qiraat

Panjang (kar) / kata: Jalalayn 425/424/1379/1229/487 = **3.944 kar / 584 kata**; Mokhtasar 436/451/497/703/569 = **2.656 kar / 369 kata**.

**Qiraat: TIDAK ADA catatan qiraat pada rentang ini (D-6079).** Grep "qiraat"/"kiraah" di semua teks: Hamka 0 hit; Mishbah 0 hit; teks surahquran 0 hit. Hit "dibaca"/"bacaan" semuanya generik, bukan varian bacaan: Hamka 4:58 "satu ayat Tuhan yang dibaca pada satu kejadian yang bertepatan" dan "dibaca Nabi kembali pada waktu itu" (membaca ulang ayat, bukan qiraat); "dalam bacaan ayat ini bahwasanya Usmanlah yang lebih ahli" (bacaan = pembacaan makna); Mishbah 4:57 "huruf sin yang dibaca sa" (huruf sa-/saufa, bukan qiraat); Jalalayn 4:58 "dibacakannya ayat tersebut sehingga Usman pun masuk Islamlah" (membacakan ayat). Berbeda dengan 4:42 (*tusawwā* pasif/aktif) dan 4:43 (*lāmastum* tanpa alif).

**Ringkasan Jalalayn (kata-kata sendiri):** 4:56 — kafir akan ayat-ayat Kami akan Kami masukkan ke neraka, terbakar hangus; setiap matang kulit diganti dengan kulit lain (dikembalikan ke keadaannya). 4:57 — orang beriman dan beramal saleh akan Kami masukkan ke surga yang mengalir sungai-sungai, kekal, pasangan suci, tempat teduh. 4:58 — "ayat ini turun ketika Ali r.a. hendak mengambil kunci Kakbah dari Usman bin Thalhah Al-Hajabi penjaganya secara paksa, yakni ketika Nabi saw. datang ke Makkah pada tahun pembebasan; Usman tidak mau memberikannya: 'Seandainya saya tahu bahwa ia Rasulullah tentulah saya tidak akan menghalanginya.' Maka Rasulullah menyuruh mengembalikan kunci itu padanya seraya bersabda, 'Terimalah ini untuk selama-lamanya...'" — ditambah catatan *niʿimmā* (idgham mim ke ma, *nakirah maushufah* = *niʿma shay'an*). 4:59 — taat Allah, Rasul, dan ulil amri; bila berselisih kembalikan kepada Allah dan Rasul; "Ayat berikut ini turun tatkala terjadi sengketa di antara seorang Yahudi dengan seorang munafik. Orang munafik ini meminta kepada Kaab bin Asyraf agar menjadi hakim di antara mereka sedangkan Yahudi meminta kepada Nabi saw. lalu kedua orang yang bersengketa itu pun datang kepada Nabi saw. yang memberikan kemenangan kepada orang Yahudi. Orang munafik itu tidak rela menerimanya lalu mereka mendatangi Umar dan si Yahudi pun menceritakan persoalannya. Kata Umar kepada si munafik, 'Benarkah demikian?' 'Benar,' jawabnya. Maka orang itu pun dibunuh oleh Umar." 4:60 — "mereka hendak bertahkim kepada tagut, artinya orang yang banyak berbuat kedurhakaan, yaitu Kaab bin Asyraf (padahal mereka sudah dititahkan untuk mengingkarinya)... Dan setan bermaksud menyesatkan mereka dengan kesesatan yang sejauh-jauhnya, yakni dari kebenaran."

**Ringkasan Mokhtasar (kata-kata sendiri):**

**4:56:** Sesungguhnya orang-orang yang kafir kepada ayat-ayat Kami kelak pada hari Kiamat akan Kami masukkan ke dalam api Neraka yang akan meliputi mereka. Setiap kali api Neraka itu membakar kulit mereka, Kami ganti kulit yang hangus itu dengan kulit yang baru agar mereka terus-menerus merasakan azab tersebut. Sesungguhnya Allah Maha Perkasa, tidak ada yang mengalahkan-Nya, lagi Maha Bijaksana dalam semua hal yang Dia urus dan Dia tetapkan.

**4:57:** Sedangkan orang-orang yang beriman kepada Allah, mengikuti rasul-Nya, dan mengerjakan amal saleh kelak pada hari Kiamat akan Kami masukkan ke dalam Surga yang di bawah istana-istananya mengalir sungai-sungai, dan mereka akan menetap di dalamnya untuk selama-lamanya. Di dalam Surga itu mereka memiliki istri-istri yang suci dari semua kotoran. Dan Kami akan memasukkan mereka ke dalam naungan yang rindang dan lebat, yang tidak panas dan tidak dingin.

**4:58:** Sesungguhnya Allah menyuruh kalian menunaikan amanat kepada pemiliknya. Dan Dia menyuruh kalian, apabila kalian memutuskan perkara di antara manusia dalam semua urusan mereka, maka putuskanlah perkara mereka dengan adil, jangan memihak atau zalim dalam memutuskan. Sesungguhnya Allah mengingatkan dan memberi bimbingan yang sebaik-baiknya ke arahnya (menjaga amanat) dalam setiap kondisi kalian. Sesungguhnya Allah Maha Mendengar ucapan-ucapan kalian dan Maha Melihat perbuatan-perbuatan kalian.

**4:59:** Wahai orang-orang yang beriman kepada Allah dan mengikuti rasul-Nya! Taatlah kalian kepada Allah dan taatlah kalian kepada rasul-Nya dengan menjalankan apa yang Dia perintahkan dan menjauhi apa yang Dia larang, dan taatlah kalian kepada para pemimpin kalian sepanjang mereka tidak menyuruh kalian berbuat maksiat. Apabila kalian berselisih paham tentang sesuatu, kembalilah kepada kitabullah dan sunah nabi-Nya terkait masalah itu, jikalau kalian benar-benar beriman kepada Allah dan hari Akhir. Sikap kembali kepada kitab suci dan sunah itu lebih baik bagi kalian daripada mempertahankan perselisihan itu dan mengandalkan pendapat akal, serta lebih baik akibatnya bagimu.

**4:60:** Tidakkah kamu -wahai Rasul- melihat pertentangan yang ditunjukkan oleh orang-orang munafik dari kalangan Yahudi yang bohong dan mengaku beriman kepada kitab suci yang diturunkan kepadamu dan kitab suci yang diturunkan kepada rasul-rasul sebelummu, mereka itu ingin mencari ketentuan hukum, saat mereka berselisih paham di luar syariat Allah, yakni putusan-putusan hukum yang dibuat oleh manusia. Padahal mereka diperintahkan ingkar kepadanya. Dan setan ingin menjauhkan mereka dari kebenaran dengan sejauh-jauhnya, sehingga mereka tidak bisa menemukan jalan yang benar.

### §5.6 "Terjemahan Shihab" vs Tafseer Muntakhab — D-1472

Panjang (kar) / kata: "Terjemahan Shihab" 693/387/606/920/468 = **3.074 kar / 393 kata**; Muntakhab 694/388/607/921/469 = **3.079 kar / 393 kata**. Rasio Shihab vs R33: 2,95× / 1,32× / 2,19× / 2,35× / 1,16× → **1,16–2,95×** (rentang melebar dari 0,99–1,83× di 4:51–55, didorong teks catatan kaki 4:56 dan parafrase panjang 4:59).

| Ayat | Shihab vs Muntakhab — verbatim | strong |
|---|---|---|
| 4:56 | False | True |
| 4:57 | False | True |
| 4:58 | False | True |
| 4:59 | False | True |
| 4:60 | False | True |

**D-1472 = 294/294 strong** (289 + 5): kelima ayat COCOK setelah normalizer-kuat; selisih verbatim: Muntakhab +1 "." penutup tiap ayat — Shihab berakhir tanpa titik ("...pengaruh panas dan dingin" / "...kenyamanan yang abadi" / "...mendapatkan ganjarannya" / "...pertengkaran dan kesesatan" / "...menjadi sangat tersesat") sedangkan Muntakhab berakhir "." ("...panas dan dingin." / "...abadi." / "...ganjarannya." / "...kesesatan." / "...tersesat.").

**Pola Shihab VARIAN LEMAH TIDAK berlanjut sebagai pembeda (D-6083).** Shihab 4:56 mengandung "( 1)" ×2 (penanda catatan kaki + teks catatan "Ayat ini merupakan bukti betapa dahsyatnya siksaan...") — tetapi Muntakhab JUGA mengandung "( 1)" ×2; 4:57–60 "( 1)" 0× di keduanya. Klasifikasi: "Terjemahan Shihab" rentang ini tetap **Muntakhab yang sama** (bukan varian lemah) — catatan "( 1)" di 4:56 ada di kedua teks, bukan Shihab-saja.

**Isi "Terjemahan Shihab" (parafrasa, kata-kata sendiri — sama dengan Muntakhab):** 4:56 — orang yang mengingkari bukti-bukti yang jelas dan mendustakan para nabi, kelak Kami masukkan ke api neraka yang menghanguskan kulit; setiap kali rasa pedih hilang, Allah menggantinya dengan kulit baru agar rasa sakit berlanjut; Allah Mahaperkasa dan Mahabijaksana; siksaan bagi yang sampai mati tetap mengingkari-Nya + catatan kaki (urat saraf kulit paling sensitif terhadap panas/dingin). 4:57 — orang beriman dan beramal saleh akan Kami masukkan ke surga yang mengalir sungai-sungai, kekal, pasangan suci, kehidupan yang teduh dan kenyamanan abadi. 4:58 — Allah menyuruh menyampaikan amanat kepada yang berhak dan menetapkan hukum dengan adil; masing-masing akan mendapatkan ganjarannya, adil atau zalim. 4:59 — taat Allah, Rasul, ulil amri; bila berbeda pendapat kembalikan kepada Allah dan Rasul; demikian itu lebih baik dan lebih baik akibatnya; perselisihan menjurus kepada pertengkaran dan kesesatan. 4:60 — orang yang mengaku beriman kepada yang diturunkan kepadamu dan sebelummu tetapi hendak bertahkim kepada tagut; setan hendak menyesatkan mereka dari jalan yang benar dan lurus sehingga sangat tersesat.

### §5.7 E8 — Ujaran malaikat 3:47

**E8 tetap TERBUKA (D-6084).** Hitungan "malaikat" (case-insensitive) / "Jibril" (case-insensitive) per segmen: Hamka 4:56–4:60 = 0/0 di kelima segmen; Mishbah 56/57/VIII = 0/0; teks surahquran (Tahlili/Jalalayn/Mokhtasar/Wajiz/Shihab/Muntakhab): "malaikat" 0 dan "Jibril" 0 di semua ayat. Tidak ada ujaran malaikat baru pada rentang ini; ujaran malaikat 3:47 tetap tanpa penutup.

### §5.8 Asbab — ADA klaim formal; ketegangan atribusi meluas (semua TAHAN DRAF)

**ADA klaim asbab formal pada rentang ini** — dua versi untuk 4:58 dan satu untuk 4:60. Semua TAHAN DRAF (belum terverifikasi dari sumber asbab primer):

- **Hamka 4:58 — versi Nabi sendiri (via Ibnu Katsir):** "Sebab turunnya ayat ini ialah seketika Rasulullah s.a.w. meminta kunci Ka'bah daripadanya sewaktu penaklukan Makkah lalu menyerahkannya pula kepadanya kembali." Ibnu Katsir: "Banyak ahli-ahli tafsir telah memperkatakan bahwasanya ayat ini diturunkan berkenaan dengan diri Usman bin Thalhah bin Abu Thalhah." Hamka juga mencatat varian: Ibnu Mardawaihi (Abbas yang meminta kunci); as-Suyuti (turun di dalam Ka'bah); Umar (belum pernah dengar sebelumnya); Rasyid Ridha menyangsikan. **TAHAN DRAF.**
- **Jalalayn 4:58 — versi Ali:** "ayat ini turun ketika Ali r.a. hendak mengambil kunci Kakbah dari Usman bin Thalhah Al-Hajabi penjaganya secara paksa yakni ketika Nabi saw. datang ke Makkah pada tahun pembebasan." — peminta kunci: **Ali**, bukan Nabi sendiri. "Ayat ini walaupun datang dengan sebab khusus tetapi umumnya berlaku disebabkan persamaan di antaranya." **TAHAN DRAF.** Dua versi (peminta kunci: Nabi sendiri vs Ali) tidak diputuskan di sini.
- **Jalalayn 4:59 (ujung komentar) — asbab 4:60:** "Ayat berikut ini turun tatkala terjadi sengketa di antara seorang Yahudi dengan seorang munafik. Orang munafik ini meminta kepada Kaab bin Asyraf agar menjadi hakim di antara mereka sedangkan Yahudi meminta kepada Nabi saw. lalu kedua orang yang bersengketa itu pun datang kepada Nabi saw. yang memberikan kemenangan kepada orang Yahudi. Orang munafik itu tidak rela menerimanya lalu mereka mendatangi Umar dan si Yahudi pun menceritakan persoalannya. Kata Umar kepada si munafik, 'Benarkah demikian?' 'Benar,' jawabnya. Maka orang itu pun dibunuh oleh Umar." — klaim asbab 4:60 dilekatkan Jalalayn di ujung komentar 4:59. **TAHAN DRAF.**
- **Ketegangan Ka'ab bin Asyraf meluas — atribusi keempat dan kelima:** Jalalayn 4:60 menyebut tagut sebagai Ka'ab bin Asyraf ("yaitu Kaab bin Asyraf"); Tahlili 4:60 juga menyebut Ka'ab bin al-Asyraf sebagai Tagut (dengan alternatif Abu Barzah al-Aslami, tukang tenung di masa Nabi). Kisah Ka'ab bin Asyraf di Mekah kini dilekatkan pada **lima** atribusi menurut sumber yang berbeda — Jalalayn 4:50, Mishbah blok 50-52 (komentar atas 51–52), Hamka 4:51, Jalalayn 4:59–60, Tahlili 4:60. **JANGAN diputuskan.** D-5951/D-6017 tetap TAHAN DRAF; D-4646 (asbab 3:161) TIDAK DISENTUH.
- Catatan: frasa "sebab turun ayat yang akan kita tafsirkan ini" di ujung segmen 57 Hamka adalah pembuka bahasan asbab 4:58 (di dalam blok matn ekor segmen 57), bukan klaim asbab 4:57.

**Bukan asbab (penalaran/kronologi/idiom/substring):** Hamka 'sebab' (ci) / 'diturunkan' (ci) / 'turun' (ci) per segmen: 4:56 = 2/0/0 (penalaran: "Oleh sebab itu hal ini telah termasuk dalam bidang yang ghaib"); 4:57 = 4/0/1 ("sebab memang yang demikianlah yang benar" — penalaran); 4:58 = 20/3/23 (termasuk kutipan Ibnu Katsir — klaim formal di atas — dan "ayat itu baru turun pada waktu itu" — penalaran tentang waktu turun); 4:59 = 20/6/8 (termasuk kutipan ar-Razi [Ali: kewajiban imam menghukum dengan apa yang diturunkan Allah] dan az-Zamakhsyari — bukan riwayat sabab); 4:60 = 0/4/4 ("apa yang diturunkan kepada Muhammad" — kutipan isi ayat, bukan sabab). Mishbah blok VIII 'sebab' ×1 adalah penalaran ("Itu sebabnya sehingga perintah dan larangan-Nya hampir selalu dikaitkan dengan alasan..."). Tahlili 4:56 'diturunkan' ×1, 4:60 'diturunkan' ×2; Wajiz 4:60 'diturunkan' ×3; Jalalayn 4:60 'diturunkan' ×2; Mokhtasar 4:60 'diturunkan' ×2; Shihab/Muntakhab 4:60 'diturunkan' ×2 — semuanya kutipan isi ayat ("apa yang diturunkan kepadamu"), bukan sabab. Konteks hit asbab lengkap ada di `analisis-tafsir-4-56-60.out` (baris ASBAB).

**Rujukan salah nomor (pola D-5958) — SATU kejadian (D-6086).** Hamka 4:59 mengutip ayat musyawarah sebagai "(Surat 42, asy-Syura, ayat 28)" — **SALAH; seharusnya 38**. Terverifikasi dari Tanzil: 42:28 = "wa-huwa alladhī yunazzilu al-ghayth min baʿdi mā qanaṭū..." (tentang hujan/rahmat, bukan musyawarah); 42:38 = "wa-alladhīna istajābū li-rabbihim wa-aqāmū aṣ-ṣalāh wa-amruhum shūrā baynahum..." (inilah ayat yang dikutip: "orang-orang yang patuh akan panggilan Tuhan, mendirikan sembahyang dan segala urusan mereka musyawaratkan di antara mereka, dan merekapun suka mengurbankan hartabenda untuk kebajikan"). Dicatat sebagai temuan D (bukan koreksi teks Hamka).

**Rujukan silang TERVALIDASI (D-6087):** Mishbah 33:72 (amanah ditawarkan kepada langit/bumi/gunung-gunung — "innā ʿaraḍnā al-amānah...") COCOK; Mishbah 4:105 ("wa lā takun lil-khā'inīna khaṣīmā") COCOK; Tahlili 16:44 ("wa-anzalnā ilayka adh-dhikra li-tubayyina lin-nāsi mā nuzzila ilayhim") COCOK; Hamka 3:159 ("wa shāwirhum fī al-amr" — "Dan musyawaratilah mereka pada urusan itu", Ali Imran: 159) COCOK; Hamka 42:38 (isi kutipan "Dan urusan-urusan mereka, mereka musyawaratkan di antara mereka" — nomornya yang salah, isinya benar) COCOK; Hamka 49:9 (*bughat*: "fa-in baghat iḥdāhumā ʿalā al-ukhrā...") COCOK; Hamka 39:18 ("alladhīna yastamiʿūna al-qawl fa-yattabiʿūna aḥsanah") COCOK; Hamka 33:72 ("Lihat Surat 33, al-Ahzab ayat 72") COCOK. Semua dari Tanzil.


---

## §6. Tabel putusan (D-6027–D-6095)

| D | Klaim | Status | Bukti |
|---|---|---|---|
| D-6027 | Teks Arab + SHA per ayat | TERVALIDASI | Tanzil; SHA berkas COCOK |
| D-6028 | Token 123 + kumulatif (S4 1.388, J5 786, total 10.985+29) | TERVALIDASI | 20/20/25/28/30 |
| D-6029 | Pemeriksaan naif 131−8−0 | TERVALIDASI | 131 spasi − 8 waqf − 0 basmalah = 123 |
| D-6030 | Codepoint rentang ini | TERVALIDASI | Syaddah 35, dagger 17, waslah 24, maddah 10, sukun 50, U+06DF 14, fathatan 12, dammatan 3, kasratan 2, U+06E2 2, U+06E5 0, U+06E6 2, U+06E7 0, U+06ED 0, U+0654 2, tatweel 2, U+0621 4; tidak ada codepoint baru |
| D-6031 | Waqf (mushaf 810, S4 104) | TERVALIDASI | 8 mandiri; ۗ 2×, ۖ 3×, ۞ 1×, ۚ 2× |
| D-6032 | Bimas gagal ke-52, lubang 245 | DRAF | API 403, 34 byte, md5 identik rentang lalu |
| D-6033 | Saheeh 1.198 kar, sup 1 | TERVALIDASI | 241/213/208/256/280 |
| D-6034 | R33 1.601 kar, sup 2 | TERVALIDASI | 235/293/277/391/405 |
| D-6035 | Pra-2019 1.568 kar | TERVALIDASI | 271/298/311/351/337 |
| D-6036 | Selisih R33 vs pra-2019 | TERVALIDASI | Rasio kata 0,7778/0,6905/0,6757/0,7308/0,6374 |
| D-6037 | QC v4 COCOK 5/5, strict 0/5 | TERVALIDASI | Kata murni 20/20/25/28/30 |
| D-6038 | Tatweel QC ×16 | TERVALIDASI | 4:56 #4 ×2, #11; 4:57 #4 ×2, #6, #10, #11; 4:58 #6 ×2; 4:59 #1, #12, #24; 4:60 #19, #26, #29 |
| D-6039 | AQC strip dua-codepoint 4/5; 4:59 gagal (lokus *l-ākhiri*) | DRAF | U+06ED 9, U+06E2 4; normalisasi global GAGAL; hanya per-lokus |
| D-6040 | Bayna.co MATI | DRAF | 404, 5.418 byte |
| D-6041 | Batas mushaf BARU (rubʿ 35, halaman 88, rukuk 70) | TERVALIDASI | 4:56–57 p87 r69 rub34; 4:58–59 p87 r69 rub35; 4:60 p88 r70 rub35 |
| D-6042 | Transliterasi SKB 1987 | TERVALIDASI | 123/123 kata, 0 apostrof |
| D-6043 | QAC 123/123 | TERVALIDASI | bad=[] |
| D-6044 | Komposisi 84+39 | TERVALIDASI | 76 T + 8 D + 39 fungsi |
| D-6045 | Komposisi per ayat | TERVALIDASI | 16/15/17/20/16 berkonten |
| D-6046 | Lokus DRAF 8 (ʾ-l-h ×7 + sh-ṭ-n ×1) | DRAF | Pola D-5332; 4:59:22 *bil-lahi* P |
| D-6047 | Tiga akar baru, total 610 | TERVALIDASI | j-l-d, n-ḍ-j, z-ʿ-m; 0-hit pola eksak |
| D-6048 | 57 akar, 64 lema | TERVALIDASI | 6 akar berlema ganda |
| D-6049 | Ẓarf: saksi baru 123 (*wa-idhā* 4:58:9); saksi bebas berikutnya 124 | TERVALIDASI | Preseden B2 per-lokus |
| D-6050 | Keputusan lema §4.6 | TERVALIDASI | Preseden dicatat per lokus |
| D-6051 | D-1503 tidak berubah | TERVALIDASI | 98/773, 97/772 |
| D-6052 | Verifikasi §4.7 | TERVALIDASI | QAC 123/123; 0 mismatch |
| D-6053 | Hamka proper per segmen | TERVALIDASI | 3.129/6.005/29.202/30.244/4.743 |
| D-6054 | Hamka total 73.323 | TERVALIDASI | 76.829 − 3.126 − 380 − 0 |
| D-6055 | Hamka halaman ≈1263–1289; "(pangkal ayat 61)" 0× di QS 4 | DRAF | Inferensi header |
| D-6056 | Derau Hamka = 0; garbled matn tidak diukur (9 tengah + 1 ekor) | TERVALIDASI | Preseden 4:27/4:48 |
| D-6057 | Ringkasan Hamka 4:56 | TERVALIDASI | Ganti kulit, bidang ghaib |
| D-6058 | Ringkasan Hamka 4:57 | TERVALIDASI | Syurga, kekal, bidadari |
| D-6059 | Ringkasan Hamka 4:58 | TERVALIDASI | Amanat dan adil |
| D-6060 | Ringkasan Hamka 4:59 | TERVALIDASI | Ulil Amri dan musyawarah |
| D-6061 | Ringkasan Hamka 4:60 | TERVALIDASI | Iman separuh-separuh |
| D-6062 | Mishbah proper blok 56/57/VIII | TERVALIDASI | 2.879/3.149/9.977 |
| D-6063 | Mishbah total 16.005, komentar 15.145 | TERVALIDASI | 17.045 − 446 − 198 − 396 |
| D-6064 | KELOMPOK VII berakhir di 4:57; KELOMPOK VIII dibuka 4:58–59 | TERVALIDASI | VIII berakhir di tag AYAT 62 |
| D-6065 | Folio DRAF (ff 476/477/479 vs formula 474/475/476) | DRAF | Selisih +2/+2/+3 |
| D-6066 | Terjemahan Mishbah tr56/57/58 + tr59 pdftotext; tr60/tr61 TIDAK ADA | TERVALIDASI | 271/293/296; tr59 338 kar pdftotext |
| D-6067 | Celah primer blok VIII (≈2.995 kar hanya di pdftotext) | DRAF | Lubang A ≈2.124 kar; lubang B ≈871 kar |
| D-6068 | Derau Mishbah blok 56/57/VIII | TERVALIDASI | Awal 88/168/190; tengah 396; header 39/39/120 |
| D-6069 | Ringkasan Mishbah 4:56 | TERVALIDASI | Bukan hanya Yahudi |
| D-6070 | Ringkasan Mishbah 4:57 | TERVALIDASI | Lawan dan janji |
| D-6071 | Ringkasan Mishbah 4:58–61 | TERVALIDASI | Prinsip pokok kekuasaan |
| D-6072 | Tahlili 7.354 kar, Arab 253 | TERVALIDASI | 418/535/2869/2371/1161 |
| D-6073 | Ringkasan Tahlili | TERVALIDASI | Per ayat |
| D-6074 | Wajiz 3.586 kar, Ringkas 3.588 kar | TERVALIDASI | 456/634/671/1004/821; 456/634/671/1005/822 |
| D-6075 | Ringkas = Wajiz verbatim 5/5 | TERVALIDASI | Selisih spasi/tanda kutip/hubung |
| D-6076 | F-334 = 28, NAIK dari 26 | TERVALIDASI | 2 delapan-gram 4:57 |
| D-6077 | Ringkasan Wajiz | TERVALIDASI | Per ayat |
| D-6078 | Jalalayn 3.944 kar, Mokhtasar 2.656 kar | TERVALIDASI | 425/424/1379/1229/487; 436/451/497/703/569 |
| D-6079 | Qiraat TIDAK ADA | TERVALIDASI | Grep 0 hit relevan |
| D-6080 | Ringkasan Jalalayn | TERVALIDASI | Per ayat |
| D-6081 | Ringkasan Mokhtasar | TERVALIDASI | Per ayat |
| D-6082 | D-1472 = 294/294 | TERVALIDASI | Strong 5/5; Muntakhab +1 "." tiap ayat |
| D-6083 | Pola Shihab VARIAN LEMAH TIDAK berlanjut sebagai pembeda | TERVALIDASI | "( 1)" 4:56 ada di kedua teks; rasio 1,16–2,95× |
| D-6084 | E8 tetap TERBUKA | TERBUKA | "malaikat" ×0, "Jibril" ×0 |
| D-6085 | Asbab: klaim formal 4:58 dua versi; Ka'ab meluas (lima atribusi) | TAHAN DRAF | D-4646 tidak disentuh |
| D-6086 | Rujukan salah nomor Hamka 4:59 (asy-Syura 28 → 38) | TERVALIDASI | 42:28 hujan; 42:38 musyawarah |
| D-6087 | Rujukan silang TERVALIDASI | TERVALIDASI | COCOK Tanzil |
| D-6088 | Paralelisme | TERVALIDASI | 129 frasa unik; terkuat 4:57 ↔ 4:122 |
| D-6089 | D-48 tetap KONFLIK | KONFLIK | Tidak berubah |
| D-6090 | D-3902/D-3903 tetap TERBUKA | TERBUKA | Tidak berubah |
| D-6091 | D-4646 tidak disentuh | TERBUKA | Asbab 3:161 |
| D-6092 | Celah Mishbah 4:154–176 (D-5330) dikunci ulang | DRAF | Tidak ada di sumber lokal |
| D-6093 | Equran tidak tersedia untuk Surah 4 | TERVALIDASI | Hanya Surah 3 |
| D-6094 | Observasi terjemahan (tr56/tr57/tr58/tr59 vs R33) | TERVALIDASI | Dicatat, bukan putusan |
| D-6095 | Pemeriksaan rujukan salah nomor (pola D-5958): 1 kejadian | TERVALIDASI | Hamka 42:28 → 38 |

## §7. Butir D

- **D-6027** — Teks Arab QS 4:56–60 ditulis programatis dari Tanzil; SHA-256 berkas COCOK; SHA-256 per ayat tercatat di §3.1.
- **D-6028** — Token 20/20/25/28/30 = 123; kumulatif Surah 4 = 1.388, Juz 5 = 786, total lab = 10.985 + 29 kata Fatihah.
- **D-6029** — Pemeriksaan naif: 131 token spasi − 8 tanda waqf mandiri − 0 basmalah = 123.
- **D-6030** — Codepoint rentang ini: syaddah 35, dagger-alif 17, waslah 24, maddah 10, sukun 50, U+06DF 14, fathatan 12, dammatan 3, kasratan 2, U+06E2 2, U+06E5 0, U+06E6 2, U+06E7 0, U+06ED 0, U+0654 2, tatweel 2, U+0621 4. Tidak ada codepoint baru vs Surah 2.
- **D-6031** — Tanda waqf mandiri 8 (4:56 ۗ #15; 4:57 ۖ #13, #17; 4:58 ۞ awal, ۚ #15, ۗ #20; 4:59 ۖ #10, ۚ #24); kumulatif mushaf 810; Surah 4 saja 104.
- **D-6032** — Bimas GAGAL ke-52 (API 403, 34 byte, md5 identik rentang lalu); ketiga endpoint situs/api-v1 shell 4.999 byte yang sama; lubang 245 ayat (3:16–200 + 4:1–60). DRAF.
- **D-6033** — Saheeh (res. 20) 1.198 kar; `<sup>` 1 (4:60: 196121).
- **D-6034** — R33 (res. 33) 1.601 kar; `<sup>` 2 (4:59: 135154; 4:60: 135155).
- **D-6035** — Pra-2019 (AQC-id) 1.568 kar, tanpa `<sup>`.
- **D-6036** — Selisih R33 vs pra-2019: rasio kata 0,7778/0,6905/0,6757/0,7308/0,6374; selisih terjemahan dicatat di §3.5; tidak ada pembalikan makna seperti D-5560; R33 4:56–60 semuanya berakhir titik.
- **D-6037** — QC v4 jumlah kata 20/20/25/28/30 = 123, COCOK 5/5 dengan Tanzil sebelum fetch QAC; strict 0/5.
- **D-6038** — Tatweel QC ×16 (4:56 #4 ×2, #11; 4:57 #4 ×2, #6, #10, #11; 4:58 #6 ×2; 4:59 #1, #12, #24; 4:60 #19, #26, #29) vs Tanzil 2; 5/5 setelah strip tatweel.
- **D-6039** — AQC: strict 0/5; strip-U+06ED saja 3/5 (4:57, 4:59 gagal); strip-U+06ED+U+06E2 4/5 (4:59 gagal); strip+tatweel 4/5 (4:59 gagal); lokus pembeda 4:59:24 *l-ākhiri* (AQC U+0621 vs Tanzil tatweel+U+0654); normalisasi global U+0621→U+0654 GAGAL. DRAF.
- **D-6040** — Bayna.co MATI: `bayna.co/quran/4/56` → 404, 5.418 byte, md5 `d9f57f8c49651ac767f456a8fc113ec6`. DRAF.
- **D-6041** — Batas mushaf BARU: rubʿ 35 mulai 4:58; halaman 88 dan rukuk 70 mulai 4:60; 4:56–57 p87 r69 rub34; 4:58–59 p87 r69 rub35; 4:60 p88 r70 rub35; QC + AQC sepakat 5/5.
- **D-6042** — Transliterasi SKB 1987: 123/123 kata, 0 apostrof tersisa.
- **D-6043** — QAC `wordmorphology.jsp`: 123/123 halaman, bad=[].
- **D-6044** — Komposisi: 84 berkonten (76 TERVALIDASI + 8 DRAF) + 39 fungsi = 123.
- **D-6045** — Komposisi per ayat: 4:56 16+4; 4:57 15+5; 4:58 17+8; 4:59 20+8; 4:60 16+14.
- **D-6046** — Lokus DRAF 8: ʾ-l-h ×7 + sh-ṭ-n ×1 (pola D-5332; 4:59:22 *bil-lahi* kelas P, bukan PN). DRAF.
- **D-6047** — Tiga akar baru: j-l-d (*julūduhum* 4:56:10, pertama; hit lain hanya 24:2, 24:4), n-ḍ-j (*naḍijat* 4:56:9, pertama dan satu-satunya, 1×), z-ʿ-m (*yazʿumūna* 4:60:5, pertama; 15 hit total). Total akar lab 610 (600 TERVALIDASI, 10 DRAF).
- **D-6048** — 57 akar berbeda, 64 lema; 6 akar berlema ganda (ḥ-k-m, ʾ-m-n, ẓ-l-l, ʾ-m-r, ʾ-w-l, ḍ-l-l).
- **D-6049** — Ẓarf: saksi baru 123 = *wa-idhā* 4:58:9 (REM, tanpa akar; preseden B2 per-lokus); saksi bebas berikutnya 124; D-1509 tidak terpicu.
- **D-6050** — Keputusan lema §4.6 (preseden *sayuṭawwaqūna* 3:180:17 untuk *sanud'khiluhum*; *wasayaṣlawna* 4:10:12 untuk *wanud'khiluhum*; *qablika* 4:26:9, 4:47:12; *bayna* 4:23:44, 4:29:7, 4:35:17; *taḥtihā* 2:266:12).
- **D-6051** — D-1503 TIDAK BERUBAH: 98/773 strip-۞, 97/772 keep-۞; kelima ayat grup ukuran 1.
- **D-6052** — Verifikasi §4.7: QAC 123/123; 0 mismatch fungsi-vs-akar; akar baru 0-hit pola eksak atas 750 berkas `.md`.
- **D-6053** — Hamka proper per segmen: 3.129/6.005/29.202/30.244/4.743.
- **D-6054** — Hamka total proper 73.323 (76.829 − 3.126 ekor − 380 header − 0 derau).
- **D-6055** — Hamka halaman ≈1263–1289 (DRAF, inferensi); "(pangkal ayat 61)" 0× di wilayah QS 4 (satu-satunya kemunculan di hamka02.txt ada di norm 251939, QS 3:61); "(Ayat 60)" 0×; segmen 60 berakhir di "(pangkal ayat 63)" 1555185. DRAF.
- **D-6056** — Derau Hamka = 0; 9 bentang garbled matn di tengah komentar + 1 di dalam ekor 59 (263 kar) TIDAK diukur sebagai derau (preseden 4:27/4:48 — artefak di dalam kutipan matn sendiri).
- **D-6057** — Ringkasan Hamka 4:56: ganti kulit, bidang ghaib (kufur = menampik kebenaran; pokok kedua kepercayaan = hidup kedua kali).
- **D-6058** — Ringkasan Hamka 4:57: syurga, kekal, bidadari (pengembala Habsyi di Khaibar; hadis pohon syurga).
- **D-6059** — Ringkasan Hamka 4:58: amanat dan adil (kunci Ka'bah; Ibnu Taimiyah; Ali vs Yahudi di hadapan Qadhi Syuraih).
- **D-6060** — Ringkasan Hamka 4:59: Ulil Amri dan musyawarah (Sultan Mahmud II; trias politika tidak dibicarakan al-Quran).
- **D-6061** — Ringkasan Hamka 4:60: iman separuh-separuh (thaghut = undang-undang buatan manusia; ayat 61–62).
- **D-6062** — Mishbah proper blok 56/57/VIII: 2.879/3.149/9.977.
- **D-6063** — Mishbah total proper 16.005; terjemahan 860; komentar 15.145.
- **D-6064** — KELOMPOK VII (AYAT 44–57) berakhir di 4:57; KELOMPOK VIII (AYAT 58–59 + komentar 60–61) dibuka mentah 1039476, berakhir di tag AYAT 62 (1050437).
- **D-6065** — Folio DRAF: ff-kalibrasi AYAT 56 → 476, AYAT 57 → 477, KELOMPOK VIII → 479; formula lama 474/475/476 (selisih +2/+2/+3); penomoran seg formula tidak dapat direkonstruksi (tag hanya 331; AYAT 56 = tag #240). DRAF — diajukan ke koordinator (§9, pertanyaan 3).
- **D-6066** — Terjemahan Mishbah: tr56 271 / tr57 293 / tr58 296 kar ADA; tr59 TIDAK ADA di `mishbah2.txt` (tersedia di pdftotext, 338 kar); tr60/tr61 TIDAK ADA di kedua sumber lokal.
- **D-6067** — Celah primer blok VIII: lubang A ≈2.124 kar (pdftotext baris 18604–18650: 4:105 + hadis doa + tag AYAT 59 + matn garbled + tr59 + pembuka komentar 59) + lubang B ≈871 kar (pdftotext baris 18707–18721: qiyas + lembaga + pesan utama + bahasan 60–61); total ≈2.995 kar hanya di pdftotext. DRAF — diajukan ke koordinator (§9, pertanyaan 4).
- **D-6068** — Derau Mishbah: awal 88/168/190; tengah VIII 396 (span A 149 + span B 247); header 39/39/120.
- **D-6069** — Ringkasan Mishbah 4:56: bukan hanya Yahudi (Mu'adz bin Jabal; mukjizat ilmiah saraf kulit).
- **D-6070** — Ringkasan Mishbah 4:57: lawan dan janji (sin vs saufa; *ẓillan ẓalīlan*).
- **D-6071** — Ringkasan Mishbah 4:58–61: prinsip-prinsip pokok kekuasaan (Rasyid Ridha; dalil syariat empat; lembaga tiga).
- **D-6072** — Tahlili 7.354 kar / 1.020 kata; Arab 253 kar (4:58: 129; 4:59: 124).
- **D-6073** — Ringkasan Tahlili per ayat (4:58 hadis Fatimah; 4:59 hadis taat; 4:60 Ka'ab bin al-Asyraf / Abu Barzah).
- **D-6074** — Wajiz 3.586 kar / 490 kata; Ringkas 3.588 kar.
- **D-6075** — Ringkas = Wajiz verbatim 5/5; selisih semata-mata artefak spasi/tanda kutip/hubung.
- **D-6076** — F-334 = 28, NAIK dari 26 (2 delapan-gram 4:57, satu dari restatement tr57 "Kami", satu dari parafrase komentar). Perubahan kedua sejak dikunci di 24; diajukan ke koordinator (§9, pertanyaan 1).
- **D-6077** — Ringkasan Wajiz per ayat.
- **D-6078** — Jalalayn 3.944 kar / 584 kata; Mokhtasar 2.656 kar / 369 kata.
- **D-6079** — Qiraat: TIDAK ADA catatan qiraat pada rentang ini (grep "qiraat"/"kiraah" 0 hit; "dibaca"/"bacaan" semuanya generik).
- **D-6080** — Ringkasan Jalalayn per ayat (4:58 versi Ali; 4:59 asbab 4:60; 4:60 Ka'ab bin Asyraf).
- **D-6081** — Ringkasan Mokhtasar per ayat.
- **D-6082** — D-1472 = 294/294 strong (289 + 5); kelima ayat COCOK setelah normalizer-kuat; selisih verbatim +1 "." Muntakhab tiap ayat.
- **D-6083** — Pola Shihab VARIAN LEMAH TIDAK berlanjut sebagai pembeda: "( 1)" 4:56 ada di kedua teks (Shihab dan Muntakhab); rasio vs R33 1,16–2,95×.
- **D-6084** — E8 tetap TERBUKA: "malaikat" ×0 dan "Jibril" ×0 di seluruh rentang.
- **D-6085** — Asbab: klaim formal 4:58 dua versi (Hamka via Ibnu Katsir: Nabi sendiri meminta kunci; Jalalayn: Ali hendak mengambil kunci) + asbab 4:60 (Jalalayn 4:59: sengketa Yahudi-munafik, Ka'ab bin Asyraf jadi hakim, Umar membunuh munafik); ketegangan Ka'ab kini LIMA atribusi (Jalalayn 4:50 / Mishbah 50–52 / Hamka 4:51 / Jalalayn 4:59–60 / Tahlili 4:60) — semua TAHAN DRAF; D-4646 tidak disentuh.
- **D-6086** — Rujukan salah nomor Hamka 4:59: "(Surat 42, asy-Syura, ayat 28)" SALAH; seharusnya 38 (42:28 tentang hujan/rahmat; 42:38 tentang musyawarah). Dicatat sebagai temuan D, bukan koreksi teks Hamka.
- **D-6087** — Rujukan silang TERVALIDASI dari Tanzil: Mishbah 33:72, 4:105; Tahlili 16:44; Hamka 3:159, 42:38, 39:18, 49:9, 33:72.
- **D-6088** — Paralelisme: 129 frasa unik (52 dua-kata + 77 tiga-kata); terkuat 4:57 ↔ 4:122.
- **D-6089** — D-48 tetap KONFLIK.
- **D-6090** — D-3902/D-3903 tetap TERBUKA.
- **D-6091** — D-4646 (asbab 3:161) tidak disentuh.
- **D-6092** — Celah Mishbah 4:154–176 (D-5330) dikunci ulang: tidak ada di sumber lokal.
- **D-6093** — Equran TIDAK TERSEDIA untuk Surah 4 (hanya Surah 3, 200 entri).
- **D-6094** — Observasi terjemahan: Mishbah tr56 "Kami ganti kulit mereka dengan kulit yang lain" vs R33 "Kami ganti dengan kulit yang lain"; tr57 "tempat yang teduh berkesinambungan" vs R33 "tempat yang teduh lagi nyaman"; tr58 mengikuti pra-2019 ("Sesungguhnya Allah memberi pengajaran yang sebaik-baiknya kepada kamu") bukan R33; tr59 (pdftotext) "Yang demikian itu baik dan lebih baik akibatnya" vs R33 "lebih utama (bagimu) dan lebih baik akibatnya", "tarik menarik pendapat" vs "berbeda pendapat", "taatilah Rasul (Nya)" vs "(Muhammad)". Dicatat, bukan putusan/koreksi.
- **D-6095** — Pemeriksaan rujukan salah nomor (pola D-5958): 1 kejadian pada rentang ini (Hamka 42:28 → 38); rujukan bernomor lain yang diperiksa COCOK.

## §8. Paralelisme

**D-1503 TIDAK BERUBAH: 98/773 strip-۞, 97/772 keep-۞; kelima ayat grup ukuran 1** (tidak ada ayat lain yang berbagi seluruh rangkaian kata dengan ayat rentang ini).

**Frasa unik rentang ini: 129** — 52 dua-kata (4:56 = 12; 4:57 = 4; 4:58 = 13; 4:59 = 9; 4:60 = 14) + 77 tiga-kata (4:56 = 16; 4:57 = 6; 4:58 = 20; 4:59 = 15; 4:60 = 20). Frasa maksimal unik 4+ = kelima ayat utuh (20/20/25/28/30 kata).

**Tautan terkuat: 4:57 ↔ 4:122** — *l-ṣāliḥāti sanud'khiluhum*, *sanud'khiluhum jannātin* (2 ayat); run 3-kata *waʿamilū l-ṣāliḥāti sanud'khiluhum*, *l-ṣāliḥāti sanud'khiluhum jannātin*, *sanud'khiluhum jannātin tajrī*; 4:57 ↔ 2:25 — *fīhā azwājun muṭahharatun*, *azwājun muṭahharatun* (2 ayat).

**Tautan lintas-surah lain:**

- 4:56 ↔ 17:98/90:19 — *kafarū biāyātinā* (3 ayat).
- 4:56 ↔ 4:158/4:165/48:7/48:19 — *ʿazīzan ḥakīman* (5 ayat).
- 4:58 ↔ 2:67 — *l-laha yamurukum* (2 ayat).
- 4:58 ↔ 2:231 — *yaʿiẓukum bihi* (2 ayat).
- 4:58 ↔ 4:134/76:2 — *samīʿan baṣīran* (3 ayat).
- 4:58 ↔ 2:213/2:224/3:140/4:105/4:114/38:26 — *bayna l-nāsi* (7 ayat).
- 4:59 ↔ 8:20/47:33 — *āmanū aṭīʿū* (3 ayat), *aṭīʿū l-laha wa-aṭīʿū* (3 ayat: 4:59, 24:54, 47:33).
- 4:59 ↔ 24:2 — *in kuntum tu'minūna* (2 ayat, run 3-kata *in kuntum tu'minūna bil-lahi*).
- 4:59 ↔ 3:28/6:159 — *fī shayin* (3 ayat).
- 4:59 ↔ 4:15 — *minkum fa-in* (2 ayat).
- 4:60 ↔ 2:103 — *annahum āmanū* (2 ayat).
- 4:60 ↔ 2:91 — *āmanū bimā unzila* (2 ayat).
- 4:60 ↔ 2:90 — *an yakfurū* (2 ayat).
- 4:60 ↔ 4:116/4:136/4:167 — *ḍalālan baʿīdan* (4 ayat).
- 4:60 ↔ 2:243/2:246/2:258/3:23/4:44/4:49/4:51/4:77 — *alam tara ilā* 3-kata (15 ayat); *tara ilā alladhīna* (12 ayat) — rantai "alam tara" Surah 4 (4:44, 4:49, 4:51, 4:60, 4:77).

**Hitungan umum:** 4:56 (1) *inna alladhīna* 84 kata-murni/84 ayat; (2) *alladhīna kafarū* 134/130 ayat; (16) *inna l-laha* 257/243 ayat; 4:59 (1) *yāayyuhā alladhīna* 92 ayat; (2) *alladhīna āmanū* 184/182 ayat.

## §9. Keputusan koordinator (DIKUNCI)

- Nomor D berikutnya: **D-6096**.
- Saksi ẓarf bebas berikutnya: **124** (saksi 123 = *wa-idhā* 4:58:9 DITERIMA pada rentang ini).
- Kumulatif: Surah 4 s.d. 4:60 = **1.388** token; Juz 5 s.d. 4:60 = **786**; total lab = **10.985 + 29 kata Fatihah**; akar lab = **610 (600 TERVALIDASI, 10 DRAF)**; D-1472 = **294/294 strong**; D-1503 tidak berubah (98/773, 97/772); F-334 = **28 (NAIK dari 26 — D-6076)**; E8 **TERBUKA**; D-48 **KONFLIK**; Bimas gagal ke-**52**, lubang **245 ayat** (3:16–200 + 4:1–60); Bayna.co **MATI**.
- Serah terima ke 4:61–65: Hamka segmen 60 berakhir offset norm **1555185** di tag "(pangkal ayat 63)" (Hamka mengelompokkan 60–62; "(pangkal ayat 61)" 0× di wilayah QS 4 — satu-satunya kemunculan di hamka02.txt ada di norm 251939, QS 3:61); Mishbah AYAT 62 dibuka mentah **1050437** (KELOMPOK IX ayat 62–63); rukuk 70, halaman 88, hizb 9, rubʿ 35, juz 5 berlanjut.
- Pertanyaan terbuka untuk koordinator: (1) **F-334 naik 26 → 28 (D-6076)** — konfirmasi: 2 delapan-gram 4:57 berasal dari restatement tr57 yang bersih "Kami" dan parafrase pembuka komentar blok 57 (metode yang dikunci menghitung atas blok Mishbah utuh termasuk terjemahan); (2) **ketegangan asbab kini lima atribusi** (Jalalayn 4:50 / Mishbah 50–52 / Hamka 4:51 / Jalalayn 4:59–60 / Tahlili 4:60, D-5951/D-6017/D-6085) + **klaim formal 4:58 dua versi** (Hamka via Ibnu Katsir vs Jalalayn) — tetap TAHAN DRAF, tidak diputuskan di sini; (3) **folio Mishbah** — kalibrasi form-feed (476/477/479) vs formula lama (474/475/476): metode mana yang dipakai, dan apakah folio 473 dossier 4:51–55 (AYAT 53-55) dikoreksi ke 474; (4) **celah primer blok VIII** (≈2.995 kar hanya di pdftotext) — apakah komentar 59/60/61 dihitung dari pdftotext atau tetap dicatat sebagai celah `mishbah2.txt`; (5) **perlakuan bentang garbled matn Hamka** (9 di tengah komentar + 1 di dalam ekor 59, tidak diukur sebagai derau per preseden 4:27/4:48) — konfirmasi.

### §9.1 Keputusan koordinator atas pertanyaan terbuka (2026-12-02)

1. **F-334 = 28 DIKONFIRMASI (D-6076 TERVALIDASI).** 2 delapan-gram 4:57 berasal dari restatement tr57 yang bersih "Kami" dan parafrase pembuka komentar blok 57 — dihitung atas blok Mishbah utuh termasuk terjemahan menurut metode yang dikunci (sama seperti putusan 24→26 pada 4:51–55). **F-334 = 28 tetap.**
2. **Ketegangan asbab lima atribusi (D-5951/D-6017/D-6085) + klaim formal 4:58 dua versi tetap TAHAN DRAF** — Jalalayn 4:50 / Mishbah 50–52 / Hamka 4:51 / Jalalayn 4:59–60 / Tahlili 4:60 (Ka'ab bin Asyraf); 4:58 Hamka via Ibnu Katsir (Nabi sendiri meminta kunci) vs Jalalayn (Ali hendak mengambil kunci); asbab 4:60 (Jalalayn 4:59: sengketa Yahudi-munafik, Umar membunuh munafik). Tidak diputuskan di sini; menunggu verifikasi dari sumber asbab primer (butir keputusan pengguna).
3. **Metode folio Mishbah: kalibrasi form-feed (ff) DIPAKAI mulai rentang ini.** Formula lama tidak dapat direkonstruksi penomoran seg-nya (tag AYAT/KELOMPOK di `mishbah2.txt` hanya 331; AYAT 56 adalah tag #240, bukan #487), sedangkan ff berjangkar pada bukti teramati (footer tercetak '479' pdftotext baris 18515; page-break \x0c baris 18301/18345/18383/18423/18462/18492/18516/…). **Folio rentang ini: AYAT 56 → 476, AYAT 57 → 477, KELOMPOK VIII → 479.** Koreksi folio AYAT 53–55 dossier 4:51–55 (473 → 474) dicatat bertanggal di akhir dossier tersebut; angka terkunci dossier itu tidak ditulis ulang.
4. **Celah primer blok VIII (≈2.995 kar): komentar 59/60/61 BOLEH diukur/diringkas dari pdftotext sebagai saksi sekunder berlabel, celah `mishbah2.txt` tetap tercatat.** Mengikuti rumusan terkunci tr50/tr59 ("TIDAK ADA di mishbah2.txt (tersedia di pdftotext, N kar)"): tim 4:61–65 mengukur blok VIII dari pdftotext dengan label eksplisit "pdftotext saja" pada setiap angka/ringkasan yang bersumber darinya; tr60/tr61 TIDAK ADA di kedua sumber lokal — tetap kosong, jangan diisi dari sumber lain.
5. **Perlakuan bentang garbled matn Hamka DIKONFIRMASI** — 9 bentang di tengah komentar + 1 di dalam ekor 59 TIDAK diukur sebagai derau, per preseden 4:27/4:48 (artefak DI DALAM kutipan matn hadis/ayat, bukan derau komentar). Derau Hamka rentang ini = 0.
6. **Normalisasi AQC U+0621→U+0654 hanya per-lokus (D-6039).** 4:59 gagal di semua tahap (lokus *l-ākhiri* #24: AQC U+0621 vs Tanzil tatweel+U+0654); normalisasi global GAGAL karena merusak lokus yang sepakat (#3, #14). Tim berikut hanya menormalisasi lokus yang kedua sumbernya berbeda, tidak pernah global.
