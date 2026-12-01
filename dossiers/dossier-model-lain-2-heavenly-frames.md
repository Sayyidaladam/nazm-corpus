# Dossier Model Lain 2 — Heavenly Order & Frames of Quran

**Tanggal:** 30 November 2026
**Penambang:** Tim riset Muse (subagent)
**Status berkas:** DRAF — catatan penelitian, bukan validasi

## Ringkasan eksekutif

- **Heavenly Order** (aplikasi web `heavenlyorder.app` + Substack `heavenlyorder.substack.com`):
  aplikasi web memuat **diagram struktur untuk 75 surah**; Substack memuat uraian prosa per surah
  (sebagian multi-bagian). Dari 24 surah prioritas lab, **17 ada di aplikasi**, **7 tidak ada
  modelnya sama sekali** (69, 15, 38, 20, 72, 34, 46).
- **Temuan kunci yang membatasi:** pada KEDUA sumber Heavenly Order, **rentang ayat per segmen
  TIDAK terbaca sebagai teks** — rentang hanya ada di dalam diagram/gambar (SVG interaktif di
  aplikasi; gambar PNG di Substack). Yang terbaca verbatim hanyalah label segmen + tema tiap
  segmen + pusat/poros. Pengecualian: **QS 108** (3 ayat, terbaca penuh dari prosa) dan
  **QS 114** (pasangan dengan QS 113, pemetaan ayat terbaca dari prosa).
- **Frames of Quran** (`framesofquran.com`): aplikasi **belum rilis** (waitlist, "coming soon",
  dibuka bertahap untuk pendukung dulu). Tidak ada satu pun skema cincin per surah dengan
  rentang ayat yang bisa dibaca publik saat ini. Satu-satunya isi struktur konkret yang
  terbaca: hitungan refrein QS 55 (Ar-Rahman) dan teaser titik tengah Al-Qur'an di Al-Kahf.
- **Hasil status:** (a) siap masuk prototipe **2 surah** (108, 114 — sebagai DRAF);
  (b) butuh baca primer dulu **15 surah**; (c) hanya catatan penelitian **7 surah**
  (tidak ada model di kedua sumber).
- **Dikecualikan dari tugas ini:** QS 68 dan QS 51 (ditugaskan tim lain) — tidak digarap.

## Metode & batasan pembacaan

1. `heavenlyorder.app` dibuka dan dibaca (beranda + 13 halaman detail surah). Setiap halaman
   detail memuat "STRUCTURE VIEW" (label segmen A/B/C… + tema) dan "QURANIC TEXT" (ayat
   dikelompokkan per segmen) — tetapi **nomor ayat per segmen tidak muncul dalam teks hasil
   crawl**; pengelompokan ayat hanya terlihat lewat interaksi (klik ▼ / diagram SVG).
2. Substack Heavenly Order dibaca lewat pencarian + `browser.open` (QS 61 penuh; QS 85, 75, 19,
   108, 114 lewat cuplikan pencarian + halaman terkait). Prosa Substack menjelaskan tema tiap
   segmen dan kadang mengutip ayat, tetapi **rentang segmen dinyatakan dalam gambar diagram**,
   bukan teks (contoh eksplisit: QS 19 Part 1 — "organized in a ring composition as shown
   below, with āyah numbers given in parenthesis" — angka itu ada di gambar, tidak di teks).
3. **Rate limit:** setelah ~15 halaman, `browser.open` mengembalikan 429 dan halaman detail
   aplikasi QS 19, 112, 108, 114 **tidak berhasil dibaca ulang dalam sesi ini**. Untuk
   keempatnya, yang dipakai adalah cuplikan pencarian Substack (QS 108 dan 114 terbaca
   verbatim; QS 19 terbaca sebagian; QS 112 tidak sempat terbaca isinya).
4. Aturan lab dipatuhi: **tidak ada rentang ayat yang dikarang**. Di mana-mana tertulis
   "rentang hanya di gambar, belum dibaca verbatim", kecuali QS 108 dan QS 114 yang
   rentangnya memang terbaca dari prosa. Kolom "petunjuk verifikasi" berisi hipotesis
   bermarkah jelas (bukan bacaan) untuk mempercepat kerja tim berikut — wajib dicek
   visual ke diagram sebelum dipakai.
5. Status memakai definisi tugas: (a) siap masuk prototipe; (b) butuh baca primer dulu;
   (c) hanya catatan penelitian.

## Cakupan Heavenly Order (verifikasi)

- Aplikasi web (`https://heavenlyorder.app/`, dibaca 30 Nov 2026) memuat 75 surah:
  1, 2, 12, 17, 18, 19, 28, 30, 31, 32, 33, 36, 41, 43, 48, 49, 50, 51, 54, 56, 57, 58, 59,
  60, 61, 62, 64, 65, 66, 67, 68, 70, 71, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85,
  86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106,
  107, 108, 109, 110, 111, 112, 113, 114.
- Daftar isi Substack (`https://heavenlyorder.substack.com/p/table-of-contents`, dibaca
  30 Nov 2026) menunjukkan seri multi-bagian untuk QS 17 (13 bag.), 19 (11 bag.), 36 (4 bag.),
  57 (12 bag.), dan posting tunggal untuk sebagian besar Juz 'Amma (75–114) serta QS 61, 85,
  32, 30, 31, 49, 59, 62–67, 70, 71, 73–76, 78–84, 86–100, 102–107, 109–111, 113/114 (pasangan),
  plus seri grup surah (105–114, 62–64, 99–102, 91/92, 93/94, 75/76, 1/114, 55/56).
- **Tanpa posting Substack dan tanpa di aplikasi** (dari TOC + daftar aplikasi): QS 15, 20, 34,
  38, 46, 69, 72. QS 15 disebut eksplisit oleh penulis (posting "5 Year Anniversary", 2025)
  dalam daftar "suwar I have not even looked into yet" (bersama QS 6, 11, 14, 16, 21, 22, 26,
  40). QS 60 ada di aplikasi tetapi tidak ada posting Substack (TOC tanpa tautan) — jadi
  aplikasi memuat struktur yang tidak ada di Substack.
- Klaim App Store: "Quran structure diagrams for 75 surahs… Multiple scholarly analyses per
  surah" — konsisten dengan daftar 75 di atas.

## Kandidat per surah prioritas

### (a) Siap masuk prototipe — 2 surah

#### QS 108 — Al-Kawthar (3 ayat) — STATUS (a), masuk sebagai DRAF
- **Sumber persis:** Heavenly Order Substack, "Sūrah Group: The Last Ten Suwar (Part 2)"
  (`https://heavenlyorder.substack.com/p/surah-group-the-last-ten-suwar-part-de4`) — dibaca
  lewat cuplikan pencarian, prosa terbaca verbatim.
- **Skema (cermin kecil, 3 ayat):** A = 108:1 ("Kami telah memberimu Al-Kawthar" — janji
  kemenangan); **pusat = 108:2** (perintah shalat dan berkurban sebagai syukur — dua ibadah
  yang paling terkait warisan Ibrahim); A' = 108:3 (musuhmulah yang "terputus"/kalah).
- **Cara baca:** langsung dari prosa (bukan parafrasa) — tiap ayat dipetakan eksplisit.
- **Alasan (a):** skema trivially verifiable (hanya 3 ayat), sumber Heavenly Order sendiri
  konsisten dengan isi ayat; tetap masuk sebagai **DRAF** (bukan TERVALIDASI) karena sumbernya
  blog/aplikasi populer, bukan literatur primer peer-review, dan perlu validasi manusia
  sesuai standar lab.

#### QS 114 — An-Nas (6 ayat) — STATUS (a), masuk sebagai DRAF (berpasangan dengan QS 113)
- **Sumber persis:** Heavenly Order Substack, "Sūrah al-Falaq and Sūrah an-Nās"
  (`https://heavenlyorder.substack.com/p/surah-al-falaq-and-surah-an-naas`) — dibaca lewat
  cuplikan pencarian, prosa terbaca verbatim. Struktur ini **digariskan al-Razi** dan dikutip
  Heavenly Order dari **Farrin, *Structure and Quranic Interpretation*, hlm. 24**
  (mengutip Fakhr ad-Din ar-Razi, *Mafatih al-Ghayb* 16:200).
- **Skema (pasangan cermin 113/114):** tiap surah dua bagian: paruh pertama "Katakanlah:
  Aku berlindung kepada Tuhan…" dan paruh kedua "Dari kejahatan…". QS 113 menyebut
  **1 sifat Allah + 3 ancaman**; QS 114 menyebut **3 sifat Allah + 1 ancaman**.
  Pemetaan ayat terbaca dari prosa: 114:1–3 = tiga sifat (Tuhan, Raja, Sembahan manusia);
  114:4 = satu ancaman ("pembisik"); 114:5–6 = tiga penjelasan ancaman itu. QS 113:
  113:1 = satu sifat (Tuhan fajar), 113:2 = ancaman umum ("apa yang Dia ciptakan"),
  113:3–5 = tiga contoh spesifik.
- **Cara baca:** langsung dari prosa (bukan parafrasa); atribusi klasik (al-Razi via Farrin)
  membuat ini kandidat terkuat dari seluruh penambangan ini.
- **Alasan (a):** rentang terbaca verbatim + sumber klasik yang dapat dilacak; tetap masuk
  sebagai **DRAF** sampai validasi manusia (cek teks Razi/Farrin langsung) — dan karena
  prototipe sudah punya QS 113/114? (Belum — prototipe belum punya 113/114; pasangan ini
  bisa masuk bersama.)

### (b) Butuh baca primer dulu — 15 surah

Semua entri di bawah ini: **skema (label + tema + pusat) dibaca langsung dari halaman
aplikasi/dari prosa Substack; rentang ayat per segmen HANYA DI GAMBAR, belum dibaca verbatim.**
Yang dibutuhkan: baca visual diagram (aplikasi web / gambar Substack) atau sumber primer
yang dirujuk (buku Zubairi untuk QS 19; Instagram Kiradoh untuk QS 61; Ammar Ljevaković
untuk QS 75; dsb.), lalu tetapkan rentang ayat sebelum masuk prototipe.

#### QS 91 — Ash-Shams (15 ayat, Makki) — STATUS (b)
- Sumber: `https://heavenlyorder.app/surah/91` (dibaca langsung).
- Skema: cincin **A / B-CTR / A'**. A = sumpah atas matahari, bulan, siang, malam, langit,
  bumi — "semua dalam harmoni sempurna". **Pusat B = jiwa** — diilhamkan kefasikan dan
  ketakwaan; beruntung yang menyucikannya, merugi yang mengotorinya. A' = Thamud mendustakan
  nabi mereka, menyembelih unta betina — Tuhan membinasakan mereka semua.
- Rentang: hanya di gambar, belum dibaca verbatim.
- Petunjuk verifikasi (hipotesis, bukan bacaan): tema A/B/A' sejajar dengan urutan ayat
  1–6 / 7–10 / 11–15 — cek visual.

#### QS 61 — As-Saff (14 ayat, Madani) — STATUS (b)
- Sumber: `https://heavenlyorder.app/surah/61` (dibaca langsung) +
  `https://heavenlyorder.substack.com/p/surat-as-saff` (dibaca penuh, terbit 2024-06-14).
- Skema utama (prosa + aplikasi): **paralel A–D / A'–D'** (tanpa pusat tunggal).
  A/A' = kekuatan kata-kata (jangan katakan yang tidak kau lakukan; mereka ingin memadamkan
  cahaya Allah); B/B' = Allah mencintai yang berperang di jalan-Nya / berjuang dengan harta
  dan jiwa; C/C' = akibat menolak petunjuk (kaum Musa menyimpang) vs akibat menerima
  (ampunan, surga); D/D' = Isa dan Bani Israil (ditolak/dituduh sihir) vs murid-murid Isa
  ("Kami penolong Allah").
- Skema alternatif (Substack): **cincin E/F/G** dengan **pusat G** = kezaliman kaum kafir
  (setiap ayat diakhiri dengan sifat berbeda: zalim, kafir, musyrik; mereka ingin memadamkan
  cahaya Allah). Sumber alternatif: Kiradoh, S. [@suudkiradoh] (2024, April), ilustrasi
  Instagram "Surah 61: The Row" — **bukan sumber primer akademik**.
- Rentang: hanya di gambar (dua diagram), belum dibaca verbatim.
- Catatan: dua skema bersaing (paralel vs cincin) untuk satu surah — perlu keputusan
  manusia seperti kasus QS 33/QS 101 di prototipe.

#### QS 32 — As-Sajdah (30 ayat, Makki) — STATUS (b)
- Sumber: `https://heavenlyorder.app/surah/32` (dibaca langsung).
- Skema: cincin **A–F / F'–A'** (12 segmen, tanpa pusat tunggal; pasangan tengah F/F').
  A/A' = integritas risalah / janji kemenangan ("kapan (hari keputusan)?");
  B/B' = kekuasaan Allah (langit-bumi) / hujan dan tumbuhan; C/C' = penciptaan manusia dari
  tanah liat / kehancuran manusia (hujan ke bumi tandus); D/D' = ejekan kebangkitan /
  kejelasan Hari Keputusan; E/E' = kaum kafir direndahkan ("kembalikan kami!") / umat Musa
  yang sabar diberi pemimpin; **F/F' (tengah) = kaum mukmin dan ganjaran (sujud, dibalas
  amal) vs kaum kafir dan hukuman**.
- Rentang: hanya di gambar, belum dibaca verbatim.

#### QS 77 — Al-Mursalat (50 ayat, Makki) — STATUS (b)
- Sumber: `https://heavenlyorder.app/surah/77` (dibaca langsung).
- Skema: **paralel A–C / A'–C'** (tanpa pusat). A/A' = kendali Allah di dunia (angin
  diutus; yang dijanjikan pasti terjadi) vs di akhirat (tak ada yang bicara; tak ada alasan);
  B/B' = peringatan umum (bintang terhapus, langit terbuka; "begitulah Kami memperlakukan
  para pendosa") vs yang mengindahkan peringatan (orang bertakwa dalam naungan, mata air,
  buah); C/C' = ancaman langsung (dicipta dari air hina; bumi sebagai wadah; masuklah ke
  api tiga cabang) vs yang mengabaikan ancaman (makan dan bersenang sebentar; enggan rukuk;
  "perkataan apa lagi setelah Al-Qur'an yang mereka imani?").
- Rentang: hanya di gambar, belum dibaca verbatim.

#### QS 85 — Al-Buruj (22 ayat, Makki) — STATUS (b)
- Sumber: `https://heavenlyorder.app/surah/85` (dibaca langsung) +
  Substack `https://heavenlyorder.substack.com/p/surat-al-buruj` (cuplikan pencarian).
- Skema: cermin **A–J / J'–A'** (20 segmen — hampir satu segmen per ayat).
  A/A' = langit berbenteng-benteng / Lauh Mahfuz; B/B' = Hari yang Dijanjikan / di dalam
  Lauh yang Terjaga; C/C' = saksi dan yang disaksikan / Al-Qur'an yang mulia; D/D' =
  terkutuk Ashab al-Ukhdud / Allah meliputi mereka dari belakang; E/E' = api berbahan
  bakar, mereka menyaksikan siksaan / kaum kafir dalam pendustaan; F/F' = mereka menyiksa
  hanya karena beriman / "sudahkah sampai kabar pasukan Fir'aun dan Thamud?";
  G/G' = milik-Nya langit-bumi, Dia Maha Menyaksikan / Maha Berbuat apa yang dikehendaki;
  H/H' = Allah pemilik langit-bumi / Maha Pengampun, Maha Penyayang, Pemilik Arsy yang
  mulia; I/I' = Dia Maha Menyaksikan atas segalanya / Dia Maha Pencipta dan Pengulang;
  **J/J' (pusat) = neraka bagi penganiaya, surga bagi mukmin — kemenangan besar /
  sesungguhnya genggaman Tuhanmu amat keras**.
- Rentang: hanya di gambar, belum dibaca verbatim (Substack menyebut "the entire sūrah
  forming a single structure" tanpa rentang teks).
- Petunjuk verifikasi (hipotesis): karena 20 label untuk 22 ayat, pemetaan hampir pasti
  per ayat (A=85:1, B=85:2, C=85:3, D=85:4, …) dengan beberapa segmen 2 ayat — cek visual;
  pusat J/J' kemungkinan 85:11/85:12.

#### QS 57 — Al-Hadid (29 ayat, Madani) — STATUS (b)
- Sumber: `https://heavenlyorder.app/surah/57` (dibaca langsung); Substack seri 12 bagian
  (TOC) belum dibaca isinya.
- Skema: cincin **A / B / C-CTR / B' / A'**. A = Allah pemilik langit-bumi, kekuasaan
  menyeluruh; B = beriman kepada Rasul dan berinfak — kebangkitan spiritual, dari kegelapan
  ke cahaya; **pusat C = cahaya dan kegelapan di Hari Kiamat** (mukmin dibimbing ke surga;
  munafik ditinggalkan dalam kegelapan); B' = urgensi khusyuk di hadapan pesan; berinfak;
  kebangkitan spiritual dan jasmani; A' = berlomba menuju ampunan; para Rasul; Ahli Kitab
  tak berkuasa atas karunia Allah.
- Rentang: hanya di gambar, belum dibaca verbatim. Seri Substack 12 bagian kemungkinan
  memuat rentang di gambar-gambarnya juga — baca visual sebelum masuk prototipe.

#### QS 60 — Al-Mumtahanah (13 ayat, Madani) — STATUS (b)
- Sumber: `https://heavenlyorder.app/surah/60` (dibaca langsung). **Tidak ada posting
  Substack** (TOC tanpa tautan) — struktur ini hanya ada di aplikasi.
- Skema: cincin **A / B / C / D-CTR / C' / B' / A'**. A/A' = seruan agar mukmin tidak
  menjadikan musuh Allah sebagai sekutu; B/B' = meninggalkan kerabat musyrik / menampung
  kembali perempuan pengungsi; C/C' = teladan Ibrahim dalam menghadapi keluarga / peperangan
  menghalangi hubungan baik; **pusat D = kemungkinan kasih sayang terhadap musuh**.
- Rentang: hanya di gambar, belum dibaca verbatim.

#### QS 75 — Al-Qiyamah (40 ayat, Makki) — STATUS (b)
- Sumber: `https://heavenlyorder.app/surah/75` (dibaca langsung) +
  Substack `https://heavenlyorder.substack.com/p/surat-al-qiyamah` (cuplikan pencarian).
- Skema (aplikasi & Substack selaras): cincin **A / B / C / C' / B' / A'** (pasangan pusat,
  tanpa pusat tunggal). A/A' = pengingkaran kebangkitan ("apakah manusia mengira…");
  B/B' = Hari Kiamat (penglihatan terbelalak, bulan gelap, matahari-bulan bergabung /
  wajah berseri memandang Tuhan, wajah muram, kematian mendekat); **C/C' (pusat) =
  jangan tergesa-gesa terhadap Al-Qur'an (Allah yang akan mengumpulkan dan membacakannya)
  vs kalian mencintai yang segera dan meninggalkan akhirat**.
- Skema alternatif (Substack, dari Ammar Ljevaković): cincin lain dengan paralel antar
  segmen — isi tidak terbaca dalam cuplikan; perlu baca halaman penuh.
- Rentang: hanya di gambar, belum dibaca verbatim.

#### QS 81 — At-Takwir (29 ayat, Makki) — STATUS (b)
- Sumber: `https://heavenlyorder.app/surah/81` (dibaca langsung).
- Skema: cincin **A / B-CTR / A'**. A = kendali penuh Allah di Hari Kiamat (matahari
  digulung, bintang jatuh, gunung digerakkan, binatang dikumpulkan, laut diluapkan,
  jiwa dipasangkan, lembaran dibuka); **pusat B = integritas risalah** (sumpah atas
  tahap-tahap malam; Malaikat Jibril yang mulia; Rasul bukan orang gila; Al-Qur'an bukan
  perkataan setan); A' = tak ada jalan lari dari kendali Allah ("ke mana kalian pergi?";
  Al-Qur'an peringatan; kalian tidak berkehendak kecuali Allah berkehendak).
- Rentang: hanya di gambar, belum dibaca verbatim.
- Petunjuk verifikasi (hipotesis): tema A/B/A' sejajar dengan 81:1–14 / 81:15–29? —
  perhatikan B mencakup sumpah malam (81:15–18) sampai akhir bagian (81:19–29); cek visual,
  jangan jadikan rentang tanpa verifikasi.

#### QS 96 — Al-'Alaq (19 ayat, Makki) — STATUS (b)
- Sumber: `https://heavenlyorder.app/surah/96` (dibaca langsung).
- Skema: **paralel A / B / B' / A'** (tanpa pusat). A = "Bacalah dengan nama Tuhanmu" —
  Dia menciptakan manusia, mengajar dengan pena; B = manusia melampaui batas, merasa
  cukup — si sombong yang melarang hamba shalat; B' = "Sekali-kali tidak! Jangan taati dia";
  A' = "Sujudlah dan dekatkanlah (dirimu kepada Allah)".
- Rentang: hanya di gambar, belum dibaca verbatim.
- Catatan: ayat 19 terbelah ke dua segmen (B' dan A') — pembelahan intra-ayat ini perlu
  dicek visual; jangan ditiru tanpa verifikasi.

#### QS 19 — Maryam (98 ayat, Makki) — STATUS (b)
- Sumber: aplikasi `heavenlyorder.app/surah/19` (terdaftar; halaman detail **tidak sempat
  dibaca — rate limit 429**) + Substack seri 11 bagian (Part 1, 5, 7 terbaca lewat cuplikan
  pencarian). Seri ini adalah **yang paling detail yang pernah ditulis Heavenly Order**
  ("the most detailed we've ever gone into a sūrah").
- Skema makro: **komposisi cincin** (Part 1: "organized in a ring composition as shown
  below, with āyah numbers given in parenthesis" — angka di gambar, bukan teks; ayat 1
  sengaja dikeluarkan dari skema dan dibahas di akhir). Sub-cincin: Zakariyya
  (A1–A5, pusat A5 = sifat "diridhai"/raḍiyā), Yahya (A6…), Bagian [C] "Para Pendahulu
  dalam Iman" (C1/C1' = keturunan Israil ↔ Musa-Harun; C2/C2' = keturunan Ibrahim ↔
  Ismail; C3/C3' = Idris ↔ Nuh; **pusat C4 = Adam** — manusia pertama, paling eksplisit
  kaitannya dengan Isa, QS 3:59); Bagian [A'] penutup (A18/A18', pusat A19 = ganjaran
  mukmin diapit kesombongan kafir; A19.1/A19.1' = sombong karena harta-anak; A19.2 =
  nasib mukmin).
- **Sumber primer yang dirujuk:** apendiks analisis struktural dalam tafsir Inggris
  QS Maryam karya **Shaykh Furhan Zubairi** (buku terbit; apendiks ditulis oleh tim
  Heavenly Order). Ini sumber paling "primer" di antara temuan Heavenly Order — tetapi
  tetap perlu dibaca bukunya langsung sebelum masuk prototipe.
- Rentang: hanya di gambar (11 posting), belum dibaca verbatim. **Butuh baca primer dulu**
  — baca apendiks buku Zubairi dan/atau baca visual seluruh diagram seri.

#### QS 92 — Al-Layl (21 ayat, Makki) — STATUS (b)
- Sumber: `https://heavenlyorder.app/surah/92` (dibaca langsung). Ada juga posting pasangan
  91/92 di TOC (belum dibaca).
- Skema: cincin **A / B / C / D-CTR / C' / B' / A'**. A/A' = sumpah malam, siang, dan
  apa yang Dia ciptakan — usaha kalian beragam / bukan untuk balasan, hanya mencari wajah
  Tuhan; B/B' = yang memberi, bertakwa, membenarkan balasan terbaik — dimudahkan ke jalan
  mudah / orang bertakwa menjauhinya — memberi hartanya untuk menyucikan diri; C/C' =
  yang menahan, merasa cukup, mendustakan yang terbaik — dimudahkan ke jalan sulit /
  peringatan api menyala bagi yang paling celaka; **pusat D = "Sesungguhnya Kamilah yang
  memberi petunjuk; milik Kamilah akhirat dan dunia"** (tema 92:12–13 — petunjuk verifikasi,
  bukan bacaan).
- Rentang: hanya di gambar, belum dibaca verbatim.

#### QS 36 — Ya-Sin (83 ayat, Makki) — STATUS (b)
- Sumber: `https://heavenlyorder.app/surah/36` (dibaca langsung); Substack seri 4 bagian
  (TOC) belum dibaca isinya.
- Skema: cincin **A / B / C / D-CTR / C' / B' / A'**. A/A' = sumpah demi Al-Qur'an, Rasul
  di jalan lurus / Kami menghidupkan yang mati dan mencatat segala amal; B/B' = engkau
  beri peringatan kepada kaum yang nenek moyangnya tak diberi peringatan / engkau hanya
  dapat memperingatkan yang takut kepada Allah — beri mereka kabar gembira; C/C' =
  ketetapan berlaku atas kebanyakan — mereka tidak beriman / sama saja kau peringatkan
  atau tidak — mereka tidak beriman; **pusat D = belenggu di leher, penghalang di depan
  dan belakang — mereka tidak dapat melihat** (tema 36:8–9 — petunjuk verifikasi, bukan
  bacaan).
- Rentang: hanya di gambar, belum dibaca verbatim.

#### QS 17 — Al-Isra' (111 ayat, Makki) — STATUS (b)
- Sumber: `https://heavenlyorder.app/surah/17` (dibaca langsung); Substack seri 13 bagian
  (TOC) belum dibaca isinya.
- Skema: cincin **A–F / F'–A'** (12 segmen, tanpa pusat tunggal; pasangan tengah F/F').
  A/A' = pujian, rasul, wahyu (Isra' Mi'raj; Musa diberi Kitab) / pujian, Rasul, Al-Qur'an
  (diturunkan bertahap; ulama tersungkur sujud); B/B' = sejarah Bani Israil (dua periode
  kerusakan dan hukuman) / Musa menerima sembilan tanda, Fir'aun dibinasakan; C/C' =
  Al-Qur'an dan pengadilan (peran Al-Qur'an; neraka bagi kafir; ganjaran mukmin) /
  perhitungan Hari Kiamat, Al-Qur'an sebagai penyembuh dan rahmat, ruh, shalat; D/D' =
  karunia Allah dan akibatnya (karunia dunia-akhirat; petunjuk vs kesesatan; pembinasaan
  kota yang adil) / Allah mengendalikan kapal dan daratan, memuliakan manusia; E/E' =
  cincin perintah moral — jauhi perbuatan setan (tauhid, orang tua, sedekah, anak, zina,
  pembunuhan) / setan musuh nyata — permusuhannya sejak penciptaan, para nabi yang
  diutamakan; **F/F' (tengah) = pujian kepada Allah dan penolakan (kafir berpaling dari
  Al-Qur'an; segala makhluk bertasbih) / kafir mengejek kebangkitan; semua akan memuji
  Allah di akhirat**.
- Rentang: hanya di gambar, belum dibaca verbatim. Seri 13 bagian adalah yang terpanjang
  kedua setelah QS 19 — baca visual sebelum masuk prototipe.

#### QS 112 — Al-Ikhlas (4 ayat, Makki) — STATUS (b)
- Sumber: terdaftar di aplikasi (`heavenlyorder.app/surah/112`) dan ada posting individu di
  Substack (TOC bertautan). **Isi keduanya tidak sempat dibaca dalam sesi ini** (halaman
  aplikasi kena rate limit 429; URL posting Substack tidak diperoleh).
- Skema: belum dibaca — tidak boleh dikarang. Posting grup "The Last Ten Suwar" hanya
  menyebut QS 112 dalam daftar, tanpa uraian struktur.
- Yang dibutuhkan: baca halaman aplikasi + posting Substack individu QS 112 (kemungkinan
  skema sangat pendek, 4 ayat — sekali baca visual langsung selesai).

### (c) Hanya catatan penelitian — 7 surah (tidak ada model di kedua sumber)

| Surah | Bukti ketiadaan model |
|---|---|
| QS 69 Al-Haqqah | Tidak ada di daftar 75 aplikasi; TOC Substack tanpa tautan (tanpa posting). |
| QS 15 Al-Hijr | Tidak ada di daftar 75 aplikasi; TOC tanpa tautan; penulis menyebut eksplisit QS 15 dalam daftar surah yang "belum diteliti sama sekali" (posting 5 Year Anniversary, 2025). |
| QS 38 Sad | Tidak ada di daftar 75 aplikasi; TOC tanpa tautan. |
| QS 20 Taha | Tidak ada di daftar 75 aplikasi; TOC tanpa tautan. |
| QS 72 Al-Jinn | Tidak ada di daftar 75 aplikasi; TOC tanpa tautan. |
| QS 34 Saba' | Tidak ada di daftar 75 aplikasi; TOC tanpa tautan. |
| QS 46 Al-Ahqaf | Tidak ada di daftar 75 aplikasi; TOC tanpa tautan. |

- Ketujuh surah ini **tidak bisa** masuk prototipe dari Heavenly Order — perlu sumber lain
  (Farrin, Cuypers, Robinson, Gold Mine Initiative, dsb.) atau analisis lab sendiri.
- Catatan: QS 69, 20, 38, 34, 46, 72 juga tidak ada dalam daftar "belum diteliti" penulis
  (daftar itu hanya contoh); yang pasti adalah tidak ada posting dan tidak ada di aplikasi
  per 30 Nov 2026.

## Frames of Quran — hasil penambangan

- **Situs:** `https://framesofquran.com/` (dibaca lewat pencarian; beranda adalah landing page
  + demo interaktif aplikasi di dalam ponsel).
- **Status produk:** aplikasi **belum rilis** — "Coming soon · join the waitlist",
  "The app opens in small groups, supporters first", "Help us finish it… releasing it
  before Ramadan, insha'Allah". Struktur per surah diklaim ("See how each of the 114 surahs
  is built, verse by verse, and the patterns inside it, counted") tetapi **tidak dapat
  diakses publik** saat ini.
- **Satu-satunya isi struktur konkret yang terbaca (verbatim dari beranda):**
  - **QS 55 Ar-Rahman (78 ayat):** satu ayat kembali **31 kali**
    (فَبِأَيِّ آلَاءِ رَبِّكُمَا تُكَذِّبَانِ); pola hitungan: **7 kali sesudah (bagian) Api,
    8 kali sesudah tiap pasang taman** — satu bacaan dari **Zakariyya al-Ansari**: 7 sesuai
    tujuh pintu neraka, 8 sesuai delapan pintu surga. (Ini hitungan refrein, bukan skema
    cincin — dan QS 55 sudah ada di prototipe.)
  - **Titik tengah seluruh Al-Qur'an:** ditandai emas pada **Al-Kahf** ("gold is Al-Kahf,
    where the middle of the whole Quran falls"); tengah dihitung per kata dari teks Hafs;
    hitungan Kufi seperti mushaf standar; total 6.236 ayat.
  - **Teaser buku "The Hundred and Fourteen":** "Count Al-Fatihah by verses, then by words.
    Where does each middle fall?" — pertanyaan tanpa jawaban di halaman.
  - **Teaser buku "The Mirrors":** "Where does a dream come true ninety-six verses later,
    in echoing words?" — ayat tidak disebutkan.
- **Video media sosial Frames of Quran** (Instagram/Facebook, Okt 2026) hanya mengulang
  **skema Farrin 2010 sembilan bagian untuk QS 2** (A–E–A', pusat kiblat 2:143) — sudah ada
  di prototipe sebagai varian; **tidak ada model baru**.
- **Status untuk semua surah prioritas dari Frames of Quran: (c) hanya catatan penelitian.**
  Tidak satu pun skema cincin per surah dengan rentang ayat yang bisa dibaca. Tindak lanjut:
  daftar waitlist / pantau rilis aplikasi; jangan jadikan klaim "114 surah" sebagai model
  sebelum isinya bisa dibaca dan diverifikasi.
- **Catatan metodologi Frames (positif, untuk referensi lab):** teks Arab dari teks Uthmani
  riwayat Hafs (bukan ketik manual); hitungan dijalankan ulang di atas Quranic Arabic Corpus
  dengan aturan yang dicetak; tafsir per ayat dari al-Sa'di dan Ibn Kathir (al-Razi bila
  membantu) dengan sumber disebut di bawah tiap ayat. Standar keterlacakan ini sejalan
  dengan standar lab.

## Bonus: sempat terbaca di luar daftar prioritas (catatan singkat)

- **QS 78 An-Naba'** (Substack): cincin A/B/C, **pusat C** = keniscayaan Hari Kiamat;
  mini-cincin dalam B (D/E/F; pusat F = tidur — manusia akan "bangun" di Hari Kiamat).
  Sumber: Nouman Ali Khan (YouTube, Bayyinah 2017). Rentang hanya di gambar. Status (b).
- **QS 30 Ar-Rum** (Substack): cincin A–H, **pusat H** = ringkasan keesaan Allah. Sumber:
  The Gold Mine Initiative (2018). Rentang hanya di gambar. Status (b).
- **QS 76 Al-Insan** (Substack): cincin A/B/C, pusat C = kriteria pemisah; sub-cincin B1–B3
  dalam B'. Sumber: korespondensi Nouman Ali Khan + Ammar Ljevaković. Rentang hanya di
  gambar. Status (b).
- **QS 101 Al-Qari'ah** (Substack, sudah ada di prototipe sebagai DRAF Cuypers): versi
  Heavenly Order adalah parafrasa Cuypers 2011 ("Semitic Rhetoric…", *Coherence in the
  Qur'an* 13.1:7–9) — cermin ABC/C'B'A', tanpa pusat tunggal (C/C' sejajar di tengah).
  Bukan model baru; dicatat agar tidak diduplikasi.
- **QS 33 Al-Ahzab** (Substack Part 1, sudah ada di prototipe 2 varian): satu varian
  cincin detail N–V dengan **pusat V** = peran mukmin sehari-hari; dikirim oleh pembaca
  "Samin" (komentar 21 Des 2021). Bukan model baru; dicatat sebagai varian ketiga yang
  mungkin perlu ditinjau lab.

## Rekomendasi untuk koordinator

1. **Masukkan sekarang (sebagai DRAF):** QS 108 dan QS 114 (pasangan 113/114) — keduanya
   rentangnya terbaca verbatim; QS 114 punya atribusi klasik (al-Razi via Farrin hlm. 24).
2. **Tugas baca visual berikutnya (cepat, Juz 'Amma dulu):** QS 91, 92, 96, 81, 77, 85, 75 —
   diagram satu halaman; buka `heavenlyorder.app/surah/<n>` di browser langsung dan salin
   rentang dari diagram/SVG, atau baca gambar posting Substack. QS 112 juga sekali baca.
3. **Tugas baca primer (lebih berat):** QS 19 (apendiks buku Zubairi — sumber terbaik),
   QS 17 dan QS 57 (seri 13 dan 12 bagian), QS 36 (4 bagian), QS 61 (dua skema bersaing —
   perlu keputusan manusia), QS 32, QS 60 (hanya ada di aplikasi).
4. **Jangan kejar Frames of Quran dulu** — belum ada isi yang bisa dibaca; pantau rilis
   aplikasi/waitlist saja.
5. **Tujuh surah tanpa model** (69, 15, 38, 20, 72, 34, 46) harus dicari dari sumber lain,
   bukan dari dua sumber ini.
6. **Peringatan kualitas sumber:** Heavenly Order adalah blog/aplikasi populer (penulis
   non-akademik; sebagian analisis dari korespondensi pribadi, Instagram, dan The Gold Mine
   Initiative). Semua modelnya — termasuk yang (a) — wajib masuk sebagai **DRAF** dan
   divalidasi manusia; tidak ada yang boleh naik ke TERVALIDASI dari sumber ini saja.
   Pengecualian parsial: QS 114 (al-Razi via Farrin) dan QS 19 (apendiks buku Zubairi)
   punya rantai atribusi yang lebih kuat.

## Daftar sumber yang dibaca langsung

- `https://heavenlyorder.app/` — beranda, daftar 75 surah (dibaca 30 Nov 2026).
- `https://heavenlyorder.app/surah/91` — QS 91 (dibaca langsung).
- `https://heavenlyorder.app/surah/61` — QS 61 (dibaca langsung).
- `https://heavenlyorder.app/surah/32` — QS 32 (dibaca langsung).
- `https://heavenlyorder.app/surah/57` — QS 57 (dibaca langsung).
- `https://heavenlyorder.app/surah/60` — QS 60 (dibaca langsung).
- `https://heavenlyorder.app/surah/77` — QS 77 (dibaca langsung).
- `https://heavenlyorder.app/surah/85` — QS 85 (dibaca langsung).
- `https://heavenlyorder.app/surah/75` — QS 75 (dibaca langsung).
- `https://heavenlyorder.app/surah/81` — QS 81 (dibaca langsung).
- `https://heavenlyorder.app/surah/96` — QS 96 (dibaca langsung).
- `https://heavenlyorder.app/surah/92` — QS 92 (dibaca langsung).
- `https://heavenlyorder.app/surah/36` — QS 36 (dibaca langsung).
- `https://heavenlyorder.app/surah/17` — QS 17 (dibaca langsung).
- `https://heavenlyorder.substack.com/p/table-of-contents` — TOC (dibaca langsung).
- `https://heavenlyorder.substack.com/p/surat-as-saff` — QS 61 (dibaca penuh).
- `https://heavenlyorder.substack.com/p/surat-al-buruj` — QS 85 (cuplikan pencarian).
- `https://heavenlyorder.substack.com/p/surat-al-qiyamah` — QS 75 (cuplikan pencarian).
- `https://heavenlyorder.substack.com/p/surah-maryam-part-1` — QS 19 Part 1 (cuplikan).
- `https://heavenlyorder.substack.com/p/surah-maryam-part-5` — QS 19 Part 5 (cuplikan).
- `https://heavenlyorder.substack.com/p/surah-maryam-part-7` — QS 19 Part 7 (cuplikan).
- `https://heavenlyorder.substack.com/p/surah-group-the-last-ten-suwar-part-de4` — QS 108 (cuplikan).
- `https://heavenlyorder.substack.com/p/surah-al-falaq-and-surah-an-naas` — QS 113/114 (cuplikan).
- `https://heavenlyorder.substack.com/p/surat-an-naba` — QS 78 (cuplikan).
- `https://heavenlyorder.substack.com/p/surat-ar-rum-part-1` — QS 30 (cuplikan).
- `https://heavenlyorder.substack.com/p/surat-al-insan` — QS 76 (cuplikan).
- `https://heavenlyorder.substack.com/p/surah-al-qaariyah` — QS 101 (cuplikan).
- `https://heavenlyorder.substack.com/p/5-year-anniversary-of-heavenly-order` — daftar surah belum diteliti (cuplikan).
- `https://framesofquran.com/` — beranda (cuplikan pencarian).
- App Store: Heavenly Order App (`https://apps.apple.com/st/app/heavenly-order/id6761402597`) — klaim 75 surah (cuplikan).

## Yang TIDAK berhasil dibaca (gap)

- Halaman detail aplikasi QS 19, 112, 108, 114 — `browser.open` mengembalikan 429
  (rate limit) dan tidak diulang dalam sesi ini sesuai instruksi. QS 108/114 tertutup lewat
  cuplikan Substack; QS 19 tertutup sebagian; QS 112 belum terbaca isinya.
- Isi seri Substack multi-bagian QS 17 (13 bag.), QS 57 (12 bag.), QS 36 (4 bag.) — hanya
  TOC yang dibaca; isi per bagian belum dibuka.
- Tab "Analysis" di aplikasi Heavenly Order — tidak terjangkau lewat text fetch.
- Seluruh isi struktur Frames of Quran — terkunci di balik aplikasi pra-rilis/waitlist.
