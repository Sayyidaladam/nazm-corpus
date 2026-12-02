# Dossier Validasi Geometri — Al-Fatihah, Ayat Kursi, Al-Baqarah Makro

**Prototipe:** Prototipe Geometri Al-Qur'an (slug `prototipe-geometri-al-qur-an`)
**Tanggal:** 2026-11-30
**Tim:** Muse — tiga peneliti paralel (Fatihah; Ayat Kursi; Al-Baqarah makro)
**Status keseluruhan: 10 TERVALIDASI / 23 segmen, 13 DRAF**

| Model | TERVALIDASI | DRAF |
|---|---|---|
| Al-Fatihah (7 segmen) | 0 | 7 |
| Ayat Kursi 2:255 (9 frase) | 9 | 0 |
| Al-Baqarah makro (7 rentang) | 1 | 6 |
| **Total** | **10** | **13** |

Aturan yang dipakai: TERVALIDASI hanya bila sumber yang dibaca langsung menyatakan skema/pasangan itu. Dukungan tematik umum tidak menaikkan status. Nomor halaman tidak boleh dikarang. Teks Arab memakai Tanzil Uthmani, terjemahan memakai Kemenag 2019.

---

## 1. Al-Fatihah (QS 1) — 0 TERVALIDASI / 7 DRAF

### Temuan utama: pemetaan prototipe bergeser satu ayat

Pemetaan prototipe (dibaca langsung dari `index.html`, model `fatihah`): A 1:1, B 1:2, C 1:3, **D (poros) 1:4**, C' 1:5, B' 1:6, A' 1:7. Sumber yang dikutip prototipe: "QuranCodex, Hidden Architecture: Ring Composition; Farrin (2014)".

Farrin, Mustansir Mir (1999), dan QuranCodex semuanya **tidak menghitung basmalah sebagai posisi cincin**: basmalah adalah 1:1 dalam hitungan Kufi, tetapi dikeluarkan dari cincin. Penomoran Farrin: 1:1 = *al-ḥamdu* (Kufi 1:2), porosnya adalah *iyyāka naʿbudu* (Kufi 1:5). Prototipe menjadikan basmalah sebagai segmen A dan menggeser seluruh cincin satu ayat ke bawah, sehingga poros jatuh pada 1:4 (*māliki yawmi'd-dīn*), padahal 1:4 masih orang ketiga — peralihan ke orang kedua ("Engkau") baru terjadi di 1:5. Catatan prototipe pada segmen D ("di poros inilah arah surah berbalik — dari memuji Allah menjadi berbicara kepada-Nya") secara faktual menggambarkan 1:5, bukan 1:4.

### Per segmen (pemetaan prototipe)

Teks Arab dari situs Bimas Kemenag (rasm Uthmani); terjemahan Kemenag 2019 dari sumber yang sama.

| Segmen | Ayat | Pasangan diklaim | Status | Bukti |
|---|---|---|---|---|
| A | 1:1, basmalah | A' 1:7 | **DRAF** | Tidak ada sumber yang dibaca menyatakan basmalah berpasangan dengan 1:7. QuranCodex (dibaca langsung): "Bismillah itself is not a position in this ring: Farrin's own analysis likewise does not count it as part of the sura's structure." Resensi Farrin di Dergipark menguatkan: "Farrin does not count the invocation (basmala) as a verse for it does not contribute the structure of the sura (p. 3)" — nomor halaman dari resensi, bukan buku langsung. |
| B | 1:2, *al-ḥamdu lillāhi rabbi'l-ʿālamīn* | B' 1:6 | **DRAF** | QuranCodex memasangkan 1:2 dengan klausa akhir 1:7, bukan 1:6. Diagram Farrin (sebagaimana diringkas blog Qur'anic Musings) memasangkan *rabb al-ʿālamīn* (1:2) dengan *mālik yawm ad-dīn* (1:4) dalam khiasmus pertama — juga bukan 1:6. |
| C | 1:3, *ar-Raḥmān ar-Raḥīm* | C' 1:5 | **DRAF** | QuranCodex memasangkan 1:3 dengan klausa pertama 1:7 (*ṣirāṭ allażīna anʿamta ʿalayhim*), bukan 1:5. Farrin memasangkan *ar-Raḥmān* dengan *ar-Raḥīm* (keduanya di dalam 1:2–1:3) — bukan dengan 1:5. |
| D (poros) | 1:4, *māliki yawmi'd-dīn* | — | **DRAF — bertentangan dengan sumber** | Ketiga sumber modern sepakat porosnya adalah 1:5: QuranCodex ("D Q 1:5 — The pivot, unpaired: where the grammatical person turns from third to second"); Mir 1999 (ayat 4 dalam penomorannya tanpa basmalah = Kufi 1:5 adalah "intermediary or link verse" yang berdiri sendiri); ringkasan Farrin di IslamiCity ("the central āyah of the surah contains the main ideas of both rings", penomoran tanpa basmalah sehingga ayat tengah = Kufi 1:5). |
| C' | 1:5, *iyyāka naʿbudu wa iyyāka nastaʿīn* | C 1:3 | **DRAF sebagai C'** | Ayat ini terkonfirmasi kuat sebagai **poros**, bukan pasangan C. Farrin (via Qur'anic Musings) malah membelah ayat ini menjadi dua: C *iyyāka naʿbudu* ↔ C' *wa iyyāka nastaʿīn* sebagai pusat dari dua khiasmus, bukan pasangan 1:3↔1:5. |
| B' | 1:6, *ihdinā'ṣ-ṣirāṭ al-mustaqīm* | B 1:2 | **DRAF** | QuranCodex memasangkan 1:6 dengan 1:4 ("The Master of the Day and the plea for guidance"), bukan dengan 1:2. |
| A' | 1:7, tiga jalan manusia | A 1:1 | **DRAF** | QuranCodex membelah 1:7 menjadi dua klausa: klausa pertama ↔ 1:3, klausa terakhir ↔ 1:2. Tidak ada sumber yang memasangkannya dengan basmalah. |

### Pemetaan koreksi menurut QuranCodex (bukan klaim prototipe)

A 1:2 ↔ A' 1:7 klausa akhir; B 1:3 ↔ B' 1:7 klausa pertama; C 1:4 ↔ C' 1:6; D 1:5 poros; 7 posisi, 6 ayat. Pasangan-pasangan ini **dinyatakan langsung** di halaman QuranCodex — tetapi halaman itu sendiri menegaskan: "This diagram is inspired by Farrin's method but is the site's own arrangement, not a verbatim copy of his book." Jadi kalaupun diadopsi, statusnya tetap tidak boleh naik menjadi "menurut Farrin"; sumbernya adalah QuranCodex (susunan situs), dan skema Farrin yang sebenarnya adalah **dua khiasmus** (bukan satu cincin 7 segmen per ayat), dengan pusat C–C' di dalam 1:5.

### Klasik

Al-Biqa'i dan al-Suyuti **belum terverifikasi sebagai bukti cincin ini** — hanya dukungan tematik umum. QuranCodex menyebut ketiganya (Biqa'i, *Nazm al-Durar*; Suyuti, *al-Itqan*; Razi) sebagai kajian *munasabah* secara umum, tanpa satu pun pasangan cincin Al-Fatihah. Sumber sekunder hanya mencatat kaitan **antar-surah** — akhir Al-Fatihah (permohonan hidayah, 1:6) dijawab pembuka Al-Baqarah 2:2 — bukan pasangan intra-surah. Cuplikan teks al-Biqa'i atas 1:6 yang dibaca adalah tafsir ayat itu, bukan pernyataan skema cincin.

### Sumber terkuat (dibaca langsung)

- QuranCodex, "Hidden Architecture — Ring Composition" (https://www.qurancodex.com/en/arac/halka-kompozisyon) — dibaca penuh.
- IslamiCity berbasis Farrin + Mir 1999 (https://www.islamicity.org/insights/insight/54/497) — dibaca penuh.

### Belum terverifikasi (F-01–F-03)

- **F-01:** Buku Farrin (2014) sendiri belum dibaca langsung. Google Books hanya metadata (163 hlm., White Cloud Press, tanpa preview isi). Blog Qur'anic Musings gagal dibuka langsung (HTTP 429); isinya dikutip dari cuplikan hasil pencarian.
- **F-02:** Teks langsung *Nazm al-Durar* dan *Tanasuq al-Durar*/*al-Itqan* untuk Al-Fatihah belum dibaca — tidak ditemukan pernyataan pasangan cincin di sumber yang dapat diakses.
- **F-03:** Klaim QuranCodex bahwa "Farrin's own analysis likewise does not count [basmala]" terkonfirmasi secara sekunder lewat resensi Dergipark, tetapi belum lewat halaman buku Farrin itu sendiri.

### Rekomendasi

Perbaiki model Al-Fatihah di prototipe: keluarkan basmalah dari cincin, pindahkan poros ke 1:5, dan putuskan apakah yang dipakai adalah (a) susunan QuranCodex (A 1:2↔1:7b, B 1:3↔1:7a, C 1:4↔1:6, D 1:5) dengan atribusi eksplisit ke QuranCodex, atau (b) model dua-khiasmus Farrin/Mir. Sampai buku Farrin diperiksa langsung, seluruh model ini tetap **DRAF** — dan klaim sumber "Farrin (2014)" pada model saat ini harus dicabut karena bertentangan dengan isi yang dirujuk.

---

## 2. Ayat Kursi (QS 2:255) — 9 TERVALIDASI / 0 DRAF (sebagai skema Farrin)

### Sumber terkuat — dan batasnya

**Raymond Farrin, dalam wawancara Alukah** ("Raymond Farrin and Abdur-Rahman Abou Almajd around Structure and Quranic Interpretation", en.alukah.net — dibaca langsung, teks lengkap). Farrin menyatakan pembagian 9 bagian, keempat pasangan, dan pusatnya (ilmu Allah):

> "The Throne Verse (2:255) has a concentric structure that emphasizes God's knowledge in the center. Here is a summary of its form: a There is no god but God, the Living, the Eternal; b Slumber never overtakes Him; c All things in the heavens and on earth belong to Him; d Who may intercede except by His permission?; e He knows what lies before His creatures and what lies behind them; d' His creatures grasp nothing of His knowledge except by His permission; c' His Throne extends over the heavens and the earth; b' Supporting the heavens and the earth does not fatigue Him; a' He is the Exalted, the Great."

Karena itu, menurut aturan tugas, kesembilan segmen berstatus **TERVALIDASI sebagai skema Farrin**.

**Kualifikasi penting (jangan dihapus):**
1. Yang dibaca adalah **wawancara**, bukan buku *Structure and Quranic Interpretation* (2014) itu sendiri. **Nomor halaman buku belum terverifikasi.** Jika standar lab menuntut buku dibaca langsung, status kesembilan segmen turun menjadi DRAF sampai halaman buku diperiksa.
2. Frase Inggris Farrin tidak harfiah pada dua titik: (a) *al-Qayyūm* diterjemahkan "the Eternal" — longgar; (b) pasangan d' ditulis "except by His permission", padahal Arabnya *illā bimā shā'* ("kecuali apa yang Dia kehendaki"), bukan *bi-idhnih*. Pasangan d↔d' bertumpu pada gagasan izin/kehendak Allah sebagai syarat, bukan pada kata yang sama.
3. Pembagian 9 bukan satu-satunya: TafsirLab membagi ayat ini menjadi **10 kalimat** — memisah *lā ilāha illā hū* dan *al-Ḥayyu al-Qayyūm* — dan video-video populer yang mengutip Ibn Kathir (10 kalimat) mengklaim "pusatnya tidak bergerak", klaim yang secara matematis meragukan (pada hitungan 10, pusat jatuh di antara kalimat 5–6, bukan pada kalimat 6). Klaim Ibn Kathir itu sendiri belum diverifikasi langsung dari *Tafsir Ibn Kathir* — hanya laporan sekunder.
4. MiraculousQuran menegaskan hal yang sama: pembagian 9 ini "not the only possible division", "thematic boundaries involve judgment", "not a mathematically unique arrangement", "not an established scholarly consensus".

### Sembilan segmen

Teks Arab memakai rasm Uthmani sebagaimana tampil di sumber yang dibaca (surahquran.com / halaman Biqa'i); **verifikasi byte-per-byte terhadap berkas Tanzil v1.1 belum dilakukan** (tidak ada berkas Tanzil lokal yang ditemukan), jadi perlu dicek sebelum masuk prototipe. Terjemahan memakai Kemenag *Edisi Penyempurnaan 2019* sebagaimana dikutip myislam.org dan sebuah PDF yang mengutip edisi 2019 — **catatan varian**: situs aplikita/arrahmah menampilkan redaksi Kemenag yang berbeda ("Dia tidak dilanda oleh kantuk…", "Dialah yang Mahatinggi lagi Mahaagung", "Kursi-Nya (ilmu dan kekuasaan-Nya)"), yang tampaknya revisi aplikasi Kemenag yang lebih baru, bukan edisi cetak 2019. Situs quran.kemenag.go.id sendiri tidak berhasil dibuka sesi ini.

| No | Teks Arab (Uthmani) | Terjemahan Kemenag 2019 | Tema | Pasangan | Status |
|---|---|---|---|---|---|
| 1 (a) | ٱللَّهُ لَآ إِلَٰهَ إِلَّا هُوَ ٱلْحَىُّ ٱلْقَيُّومُ | Allah, tidak ada tuhan selain Dia. Yang Maha Hidup, yang terus-menerus mengurus (makhluk-Nya) | Tauhid; al-Ḥayy, al-Qayyūm | ↔ 9 (a') | **TERVALIDASI** (Farrin) |
| 2 (b) | لَا تَأْخُذُهُۥ سِنَةٌۭ وَلَا نَوْمٌۭ | tidak mengantuk dan tidak tidur | Penafian kantuk & tidur | ↔ 8 (b') | **TERVALIDASI** (Farrin) |
| 3 (c) | لَّهُۥ مَا فِى ٱلسَّمَـٰوَٰتِ وَمَا فِى ٱلْأَرْضِ | Milik-Nya apa yang ada di langit dan apa yang ada di bumi | Kepemilikan langit & bumi | ↔ 7 (c') | **TERVALIDASI** (Farrin) |
| 4 (d) | مَن ذَا ٱلَّذِى يَشْفَعُ عِندَهُۥٓ إِلَّا بِإِذْنِهِۦ | Tidak ada yang dapat memberi syafaat di sisi-Nya tanpa izin-Nya | Syafaat hanya dengan izin | ↔ 6 (d') | **TERVALIDASI** (Farrin, dengan catatan parafrase) |
| 5 (e) — PUSAT | يَعْلَمُ مَا بَيْنَ أَيْدِيهِمْ وَمَا خَلْفَهُمْ | Dia mengetahui apa yang di hadapan mereka dan apa yang di belakang mereka | **Pusat: ilmu Allah meliputi depan & belakang** | — (mengandung pasangan dalam: "di hadapan" / "di belakang") | **TERVALIDASI** (Farrin) |
| 6 (d') | وَلَا يُحِيطُونَ بِشَىْءٍۢ مِّنْ عِلْمِهِۦٓ إِلَّا بِمَا شَآءَ | dan mereka tidak mengetahui sesuatu apa pun tentang ilmu-Nya melainkan apa yang Dia kehendaki | Ilmu makhluk terbatas pada kehendak-Nya | ↔ 4 (d) | **TERVALIDASI** (Farrin, dengan catatan parafrase) |
| 7 (c') | وَسِعَ كُرْسِيُّهُ ٱلسَّمَـٰوَٰتِ وَٱلْأَرْضَ | Kursi-Nya meliputi langit dan bumi | Kursi meliputi langit & bumi | ↔ 3 (c) | **TERVALIDASI** (Farrin) |
| 8 (b') | وَلَا يَـُٔودُهُۥ حِفْظُهُمَا | Dan Dia tidak merasa berat memelihara keduanya | Pemeliharaan tanpa berat/lelah | ↔ 2 (b) | **TERVALIDASI** (Farrin) |
| 9 (a') | وَهُوَ ٱلْعَلِىُّ ٱلْعَظِيمُ | dan Dia Maha Tinggi, Maha Besar | al-ʿAlī, al-ʿAẓīm | ↔ 1 (a) | **TERVALIDASI** (Farrin) |

### Sumber lain — hasil jujur

- **al-Biqa'i, *Naẓm al-Durar* 2:255** (teks lengkap via quranpedia.net): **tidak menyatakan skema cincin 9 bagian.** Yang ia lakukan adalah rantai *munāsabah* sekuensial: tiap kalimat menjadi *bayān* bagi sebelumnya. Satu-satunya kait eksplisit penutup↔pembuka: "وقد ختمت الآية بما بدئت به" ("ayat ini ditutup dengan apa yang ia dibuka dengannya") — pembuka dengan nama *Allah*, penutup dengan *al-ʿAlī al-ʿAẓīm*. Ini **dukungan tematik untuk pasangan 1↔9 saja, bukan validasi skema**; untuk pasangan 2↔8, 3↔7, 4↔6, Biqa'i tetap **DRAF / tidak ada bukti cermin**. Biqa'i menempatkan kalimat ilmu (no. 5) sebagai penjelas "seluruh yang telah lalu", selaras dengan peran sentralnya tetapi bukan klaim cermin.
- **al-Suyuti**: tidak ditemukan pembahasan cincin internal 2:255. **Belum terverifikasi — DRAF.**
- **QuranCodex** (halaman "Hidden Architecture — Ring Composition", dibaca langsung): menyebut Ayat Kursi di judul/deskripsi dan mengutip Farrin 2014 serta *Divine Speech* (2016) sebagai "primary source for the Āyat al-Kursī… rings" — tetapi **teks halaman yang terambil tidak memuat uraian 9 bagian Ayat Kursi sama sekali** (hanya cincin Al-Fatihah yang diurai). Jadi QuranCodex **bukan bukti independen untuk pasangan mana pun**; hanya penunjuk ke Farrin + *Divine Speech*. **DRAF.**
- **Mehdi Azaiez (2015)**: hanya disebut dalam kredit video media sosial. Teks primernya tidak dibuka/baca. **Belum terverifikasi.**
- ***Divine Speech* (Nouman Ali Khan & Sharif Randhawa, 2016)**: dikutip QuranCodex sebagai sumber primer cincin Ayat Kursi. Buku tidak dibuka langsung. **Belum terverifikasi.**
- **Buku Farrin 2014**: tidak dibuka langsung. **Nomor halaman tidak ada — jangan diisi.**

### Belum terverifikasi (K-01–K-04)

- **K-01:** Halaman buku Farrin 2014.
- **K-02:** Cek byte-per-byte teks Arab terhadap berkas Tanzil v1.1.
- **K-03:** Redaksi Kemenag 2019 terhadap edisi cetak (ada varian redaksi Kemenag yang beredar).
- **K-04:** Apakah *Divine Speech* memuat uraian 9 bagian yang sama persis atau berbeda batas segmennya.

### Rekomendasi penyajian

Tampilkan sebagai "model Farrin (2014)" — bukan konsensus klasik — dengan pusat ilmu Allah, dan beri catatan bahwa Biqa'i mendukung bingkai buka–tutup (1↔9) secara tematik, bukan keseluruhan skema cermin. Label dossier yang jujur: "TERVALIDASI (Farrin — wawancara Alukah; verifikasi halaman buku 2014 masih terbuka)".

---

## 3. Al-Baqarah Makro (QS 2) — 1 TERVALIDASI / 6 DRAF

### Temuan kunci: Farrin punya DUA skema — prototipe adalah skema KETIGA

| Skema | Jumlah bagian | Batas ayat |
|---|---|---|
| **Farrin, artikel 2010** — *Surat al-Baqara: A Structural Analysis*, The Muslim World 100 (2010): 17–32 — **dibaca langsung penuh (PDF archive.org)** | **9 bagian** A–B–C–D–**E**–D′–C′–B′–A′ | A 1–20 · B 21–39 · C 40–103 · D 104–141 · **E 142–152** · D′ 153–177 · C′ 178–253 · B′ 254–284 · A′ 285–286 |
| **Farrin, buku 2014** — Bab 2, hlm. 10 (menurut resensi Kabakci yang dibaca langsung; teks buku sendiri tidak berhasil dibuka langsung) + wawancara Alukah (dibaca langsung) | **7 bagian** A–B–C–**D**–C′–B′–A′ | A 1–39 · B 40–112 · C 113–141 · **D 142–152** · C′ 153–177 · B′ 178–242 · A′ 243–286 |
| **Prototipe** (RING_MODELS `baqarah` dalam `index.html`, dibaca langsung) | **7 bagian** A–B–C–**D**–C′–B′–A′ | A 1–20 · B 21–39 · C 40–141 · **D 142–152** · C′ 153–242 · B′ 243–283 · A′ 284–286 |

Prototipe mengambil batas luar A/B dari **artikel** (1–20, 21–39), tetapi menggabungkan C+D artikel menjadi satu blok C (40–141), menggabungkan D′+C′ menjadi C′ (153–242, terpotong di 242), dan membuat B′ (243–283) yang tidak ada di versi Farrin mana pun. Jadi **"7 rentang" prototipe ≠ "7 bagian" buku Farrin** — jumlahnya sama, isinya berbeda. Atribusi sumber prototipe ("Farrin (2014) — analisis cincin Al-Baqarah") benar sebagai gagasan, salah sebagai atribusi rentang.

**[KOREKSI 2026-12-01 — klaim di atas berlaku untuk prototipe LAMA saat dossier ini ditulis (2026-11-30), BUKAN untuk prototipe live saat ini:** pembacaan live 2026-12-01 oleh builder utama membuktikan model utama `baqarah` live ADALAH skema buku Farrin 2014 (7 bagian: A 1–39 / B 40–112 / C 113–141 / D 142–152 / C′ 153–177 / B′ 178–242 / A′ 243–286, dibaca dari PDF buku pengguna) — bukan komposit 7 rentang lama (A 1–20 / B 21–39 / C 40–141 / D 142–152 / C′ 153–242 / B′ 243–283 / A′ 284–286) yang diurai §3 ini. Ketujuh rentang lama itu sudah tidak ada di live; skema 9-bagian Farrin 2010 kini diawetkan sebagai varian DRAF `baqarahFarrin2010` (hero 117 model). Isi §3 di bawah ini dipertahankan sebagai arsip analisis prototipe lama — jangan dipakai untuk menilai model live saat ini. Lihat §9A butir 47.]

Hipotesis provenance (bukan validasi): batas C′ 153–242 dan B′ 243–283 **persis sama dengan skema linear Neal Robinson** yang dikutip Farrin sendiri dalam artikelnya ("Legislation for the new nation: 153–242"; "The struggle to liberate the Ka'ba: 243–83"). Robinson/Islahi adalah skema **linear 6 bagian, bukan cincin** — jadi batas-batas itu tampak diambil dari tradisi Islahi/Robinson, lalu dipasangkan secara cincin ala Farrin.

**QuranCodex: tidak memuat cincin Al-Baqarah.** Halaman *Hidden Architecture* (dibuka penuh) hanya memuat cincin Al-Fatihah secara penuh, ditambah Al-Mu'minun 23:1–11, teori pasangan Islahi, Ar-Rahman ↔ Al-Waqi'ah, sepuluh surah terakhir, dan cincin seluruh Qur'an Farrin. QuranCodex harus dihapus sebagai sumber model Baqarah di prototipe.

### Per segmen (7 rentang prototipe)

#### A — 2:1–20 ↔ A′ 2:284–286 · "Pembuka: tiga golongan manusia" → **DRAF**

- Farrin terdekat (artikel, dibaca langsung): A 1–20, "Faith vs. unbelief" — dua cincin kecil: mukmin (1–5) vs kafir/munafik (6–20). Tabel paralel Farrin: 1–5 (mukmin) ↔ **285** (mukmin); 6–20 (kafir) ↔ **286.9** (kafir, akhir ayat 286). Rentang + tema A **cocok persis** dengan Farrin artikel.
- Mengapa tetap DRAF: pasangan prototipe memakai A′ = **284–286**, sedangkan Farrin artikel A′ = **285–286 saja**; ayat **284 adalah ayat penutup B′** (254–284). Glosa prototipe "satu golongan berdoa" juga bukan rumusan Farrin.
- Al-Biqa'i (dibaca langsung, Forghan QS 2): dukungan tematik awal–akhir yang kuat, bukan pasangan blok. Pada 2:286 ia menulis penutup surah "menjelaskan firman awal surah: *ulā'ika 'alā hudan min rabbihim*" (2:5), dan merangkum: **"بداية هذه السورة هداية وخاتمتها خلافة"** — awal surah ini hidayah, akhirnya khilafah.

#### B — 2:21–39 ↔ B′ 2:243–283 · "Seruan ibadah & kisah Adam" → **DRAF**

- Farrin terdekat (artikel): B 21–39 — seruan "wahai manusia, sembahlah Tuhanmu", tantangan membuat surah, penciptaan Adam, tobat, penutup api bagi kafir. Rentang + tema **cocok persis**.
- Bukti paralel Farrin (tabel, dibaca langsung): 2:28 "Allah menghidupkanmu lalu mematikanmu" ↔ 2:258–260; 2:29–30, 32–33 "Allah Maha Mengetahui segala" ↔ 2:255–256, 261, 268, 270–271, 273, 282–284.
- Mengapa tetap DRAF: pasangan prototipe B′ = 243–283, sedangkan Farrin B′ = **254–284**. Prototipe B′ dimulai 11 ayat terlalu dini — 243–253 adalah *latch* (penutup kedua) bagian C′ menurut Farrin (Talut–Jalut, Daud membunuh Jalut, persiapan Badar) — dan berakhir di 283, membuang ayat penutup 284. Tema prototipe mencampur isi *latch* (perang) dengan isi B′ (infak, riba, utang).

#### C — 2:40–141 ↔ C′ 2:153–242 · "Bani Israil, Ibrahim, Ka'bah" → **DRAF — berbeda dari Farrin**

- Farrin terdekat (artikel): blok ini **dipecah menjadi dua bagian berbeda** — C 40–103 (Musa menyampaikan hukum kepada Bani Israil; perumpamaan sapi 67–74 sebagai pusat; penutup 97–103) dan D 104–141 (Ibrahim diuji, Ka'bah dibangun Ibrahim–Ismail; jawaban terhadap Ahlul Kitab). Masing-masing punya cermin sendiri: C ↔ C′ 178–253; D ↔ D′ 153–177. Buku 2014 juga memecah: B 40–112 + C 113–141.
- Tidak ada versi Farrin yang menjadikan 40–141 satu bagian.
- Al-Biqa'i: 2:40 dibaca langsung — awal seruan baru kepada Bani Israil, disusul hujah panjang; mendukung 40 sebagai awal blok, bukan akhir 141 dan bukan pasangan cermin.

#### D — POROS 2:142–152 · "Kiblat baru & umat pertengahan" → **TERVALIDASI**

- Farrin artikel (E 142–152, dibaca langsung): "In the center of the sura one finds verses about the qibla… Mecca… becomes the religious pole of Islam. The change tests the faith… In the center section also the Muslims are identified as a median community" (*ummatan wasatan*, 2:143). Struktur internal E: 142–143 (perubahan kiblat; umat pertengahan; ujian iman); 144–146 (perintah menghadap Masjidil Haram); **147–148 (tengah bagian: kebenaran dari Tuhanmu, jangan ragu; tiap umat punya arahnya, berlombalah dalam kebaikan)**; 149–150 (perintah); 151–152 (rasul mengajarkan Kitab dan hikmah; ingatlah Aku).
- Farrin buku (D 142–152): sama persis rentangnya (wawancara Alukah; Kabakci: Farrin menaruh D di pusat, "the prayer direction for Muslims change").
- Al-Biqa'i (2:142–143, dibaca langsung): dukungan sekuensial yang menguatkan, bukan pengesahan poros: 2:142 dikaitkan balik ke 2:13 (*sufahā'*) dan 2:130; 2:143 dibuka "ولما بين استقامة القبلة التي وجههم إليها عرف أنها وسط لا جور فيها" — setelah dijelaskan kelurusan kiblat, diketahui ia *wasat* tanpa kezaliman — "ومثل ما جعلنا قبلتكم وسطاً لأنها إلى البيت العتيق الذي هو وسط الأرض وهو بناء إبراهيم… وهو أوسط الأنبياء". Ia juga mencatat *wasat* berarti "عين ما بين طرفي الشيء كمركز الدائرة" — persis tengah sesuatu seperti pusat lingkaran. Ini kosakata klasik terdekat dengan gagasan pusat — tetapi al-Biqa'i tidak menyebut 142–152 poros/cincin surah.
- **Keputusan:** rentang + tema + posisi pusat dinyatakan langsung oleh Farrin dalam dua versi. Perbedaan label (D prototipe vs E artikel) bersifat kosmetik. **Satu-satunya segmen TERVALIDASI.**
- Nuansa: Farrin menaruh "tengah dari tengah" pada **147–148** (kebenaran + berlomba dalam kebaikan; ia mengaitkan 147–148 dengan QS 5:48), sementara 143 adalah pusat numerik surah (286 ayat). Prototipe menekankan 143 sebagai poros — tidak bertentangan dengan Farrin, tetapi bukan satu-satunya penekanan pusat yang ia berikan.

#### C′ — 2:153–242 ↔ C · "Hukum umat baru: sabar sampai keluarga" → **DRAF — berbeda dari Farrin**

- Farrin terdekat (artikel): dua bagian — D′ 153–177 (muslim akan diuji; sabar dan salat; Safa–Marwa; hukum makanan) dan C′ 178–253 (hukum bagi muslim: qisas, puasa, jihad, haji, keluarga/talak; *latch* 243–253). Buku 2014: C′ 153–177 + B′ 178–242. Prototipe menggabung keduanya dan memotong di 242 (membuang *latch* 243–253).
- Rentang ini persis sama dengan "Legislation for the new nation: 153–242" versi **Robinson** (skema linear, bukan cincin).
- Al-Biqa'i (2:153, dibaca langsung): kaitan lokal yang mendukung kontras umat lama/baru secara tematik, bukan pasangan blok: 2:153 dibuka setelah perintah syukur pasca-kiblat dan merujuk ke Fatihah 1:5 (*iyyāka na'budu wa iyyāka nasta'īn*), lalu ia membandingkan — Bani Israil dulu diperintah hal yang sama di awal kisah mereka (2:43–45) dan durhaka; umat baru diperintah sabar–salat.

#### B′ — 2:243–283 ↔ B · "Ujian pengorbanan: perang, infak, riba, utang" → **DRAF — berbeda dari Farrin**

- Farrin terdekat (artikel): B′ 254–284 (infak sebelum Hari Kiamat; Ayat Kursi 255–260 sebagai tengah; perumpamaan infak; riba; utang 282). Ayat 243–253 adalah *latch* C′ (seruan jihad 243–245; Talut–Jalut–Daud 246–251; penegasan kerasulan 252–253; persiapan Badar). Buku 2014: A′ 243–286 (satu blok akhir yang berbeda sama sekali).
- Prototipe 243–283 = awal *latch* C′ + B′ minus ayat penutup 284. Tidak cocok dengan versi Farrin mana pun. Tema "perang" berasal dari *latch*, bukan dari B′ Farrin.

#### A′ — 2:284–286 ↔ A · "Penutup: kepemilikan Allah & doa" → **DRAF**

- Farrin terdekat (artikel): A′ 285–286 saja — cincin kecil: mukmin (285) ↔ kafir (286.9), dua doa pengampunan, "Allah tidak membebani jiwa melebihi kesanggupannya". Ayat 284 adalah penutup B′. Buku 2014: A′ 243–286 (blok yang jauh lebih besar).
- Prototipe 284–286 memasukkan ayat milik B′ ke dalam A′. Glosa "satu golongan berdoa" menyederhanakan Farrin.
- Al-Biqa'i (2:286, dibaca langsung): kaitan awal–akhir eksplisit — 2:284 dibalas dengan keringanan 2:286, kontras dengan Bani Israil "سمعنا وعصينا" (2:93); dan 2:286 "menjelaskan firman awal surah: *ulā'ika 'alā hudan min rabbihim*" (2:5). Dukungan tematik awal–akhir yang kuat — tetapi untuk ayat-ayat individual, bukan untuk blok 284–286 sebagai kesatuan bercermin dengan 1–20.

### Sumber terkuat

1. **Farrin 2010 (artikel), dibaca langsung penuh** — satu-satunya sumber primer yang menyatakan skema cincin Al-Baqarah lengkap dengan nomor ayat dan tabel paralel leksikal (A 1–5 ↔ 285; B 2:28 ↔ 2:258–260; C *kutiba* 2:43, 87 ↔ 2:178, 180, 183, 216; D 2:124 "Ibrahim diuji" ↔ 2:155 "Allah akan menguji kalian" — akar B-L-W yang sama; D 2:127 ↔ 2:158 Safa–Marwa).
2. **Farrin 2014 via Kabakci (resensi dibaca langsung) + wawancara Alukah dengan Farrin (dibaca langsung)** — memastikan buku memakai 7 bagian dengan D 142–152 sebagai pusat, dan Appendix A (hlm. 75–99) memuat ringkasan struktural QS 2.
3. **Al-Biqa'i, *Nazm al-Durar* QS 2 (Forghan, dibaca langsung: pendahuluan/*maqsud*, ayat 40, 142–143, 153, 286)** — *maqsud* surah: "إقامة الدليل على أن الكتاب هدى ليتبع… وأعظم ما يهدي إليه الإيمان بالغيب، ومجمعه الإيمان بالآخرة، فمداره الإيمان بالبعث". Dukungannya selalu sekuensial (*walammā…*) dan kaitan awal–akhir, **bukan** skema cincin.
4. **Al-Suyuti** — *Asrar Tartib al-Qur'an* (Ghayb.com, dibaca langsung bagian Baqarah): hanya antar-surah — Baqarah memuat *qawā'id al-dīn*, Ali 'Imran menyempurnakan maksudnya. **Tidak ada dukungan untuk struktur internal atau poros 142–152.**

### Belum terverifikasi (B-01–B-05)

- **B-01:** Teks buku Farrin 2014 Bab 2 hlm. 10–21 tidak dibaca langsung. Skema 7-bagian buku diketahui lewat resensi Kabakci + wawancara Alukah.
- **B-02:** Pilih satu skema acuan. Artikel 9-bagian (paling rinci, paralel leksikal lengkap) vs buku 7-bagian (lebih kasar). Keduanya tidak dapat dipakai bersamaan; prototipe saat ini mencampur keduanya dengan Robinson/Islahi.
- **B-03:** Batas-batas yang harus diputuskan manusia: A′ mulai 284 atau 285; B′ mulai 243, 254, atau 261; C berakhir 103, 112, atau 121; C′ berakhir 242 atau 253 (*latch* 243–253 masuk ke mana); poros menekankan 143, 147–148, atau seluruh 142–152.
- **B-04:** Status pasangan C↔C′ sebagai "sejarah umat lama ↔ hukum umat baru". Gagasan kontrasnya didukung Farrin artikel (C 40–103 ↔ C′ 178–253, paralel *kutiba*) dan al-Biqa'i (2:153 ↔ 2:43–45), tetapi pasangan blok prototipe 40–141 ↔ 153–242 tidak dinyatakan sumber mana pun.
- **B-05:** Teks Arab & terjemahan ayat jangkar tidak diverifikasi dalam tugas ini (fokus tugas: pemetaan). Catatan kecil: field Arab segmen D prototipe hanya berisi potongan frasa "وَكَذَٰلِكَ جَعَلْنَٰكُمْ أُمَّةً وَسَطًا", bukan ayat 2:143 utuh — tim teks perlu memeriksa kutipan Arab per segmen seperti pada dossier Yusuf–Mulk (D-11 di sana).

### Rekomendasi

1. **Naikkan D (2:142–152) menjadi TERVALIDASI** sebagai poros, dengan nuansa Farrin: tengah-dari-tengah 147–148, dan 143 sebagai pusat numerik.
2. **Enam segmen lain tetap DRAF**, dengan atribusi diperbaiki: ganti "Farrin (2014)" menjadi **"Versi Lab Korpus (DRAF) — komposit Farrin artikel 2010 + Robinson/Islahi; bukan skema Farrin mana pun"**, atau selaraskan prototipe ke salah satu skema Farrin (disarankan artikel 9-bagian karena paralel leksikalnya paling lengkap dan sudah dibaca langsung).
3. **Hapus QuranCodex** sebagai sumber model Baqarah; ia tidak memuat cincin surah ini.
4. **Jangan isi pasangan dari tafsir lain** — Hamka/Quraish Shihab/Kemenag tidak dipakai sebagai bukti struktur.

---

## Ringkasan akhir untuk koordinator / prototipe

- **Al-Fatihah: 0/7 TERVALIDASI.** Model prototipe salah poros dan salah hitung basmalah. Perbaiki: keluarkan basmalah dari cincin, poros ke 1:5, pilih susunan QuranCodex (dengan atribusi ke QuranCodex, bukan Farrin) atau model dua-khiasmus Farrin/Mir. Cabut klaim sumber "Farrin (2014)" pada model ini.
- **Ayat Kursi: 9/9 TERVALIDASI (Farrin — wawancara Alukah; verifikasi halaman buku 2014 masih terbuka).** Model terkuat dari ketiganya, dengan pusat ilmu Allah. Tampilkan sebagai "model Farrin (2014)", bukan konsensus klasik.
- **Al-Baqarah makro: 1/7 TERVALIDASI (hanya poros D 142–152).** Enam segmen lain adalah komposit lab (Farrin artikel + Robinson/Islahi), bukan skema Farrin mana pun. Putuskan satu skema acuan (disarankan artikel 2010, 9 bagian) sebelum menaikkan status segmen lain.
- **Total: 10/23 TERVALIDASI, 13 DRAF.**
- **Butir terbuka:** F-01–F-03 (Fatihah), K-01–K-04 (Kursi), B-01–B-05 (Baqarah). Yang paling mendesak: membaca langsung buku Farrin 2014 (Bab 2 + Appendix A), cek byte-per-byte teks Arab Ayat Kursi terhadap Tanzil v1.1, dan keputusan manusia atas skema acuan Al-Baqarah.
