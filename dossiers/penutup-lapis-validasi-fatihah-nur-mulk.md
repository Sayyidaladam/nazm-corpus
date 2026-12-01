# Penutup Lapis Validasi — Al-Fatihah, An-Nur, Al-Mulk

**Tanggal:** 30 November 2026
**Tim:** Muse — penutup lapis validasi Prototipe Geometri Al-Qur'an
**Ruang lingkup:** Al-Fatihah (7 posisi), An-Nur (linear L1–L6 + mikro-cincin 24:35), Al-Mulk (hipotesis 6 bagian)
**Aturan yang dipatuhi:** teks Arab dari Tanzil v1.1; terjemahan Kemenag 2019 Redaksi B (Edisi Penyempurnaan 2019); status TERVALIDASI/DRAF per segmen dengan bukti sumber primer yang dibaca langsung; tidak ada nomor halaman yang dikarang; tidak ada segmen yang diisi dari tafsir lain.

**Sumber yang dibaca langsung untuk tugas ini:**
- Raymond Farrin, *Structure and Qur'anic Interpretation* (White Cloud Press, 2014) — PDF pengguna, `workspace/user/files/Structure_and_Quranic_Interpretation-A_Study_of_Symmetry_and_Coherence_in_Islams_Holy_Text.pdf` (179 hlm.), via ekstraksi `/tmp/farrin.txt` (5.363 baris) **dan** pengecekan visual halaman PDF (render `pdftoppm`, dibaca sebagai gambar).
- `dossier-geometri-farrin-buku-2014.md`, `validasi-sisa-semua.md`, `crosscheck-gemini-geometri.md` (ketiganya dibaca penuh).
- Heavenly Order, "Sūrah al-Mulk" (Substack, 2020-07-10) — teks artikel dibaca penuh + ketiga gambar diagram diunduh dan dibaca secara visual.
- Prototipe Geometri Al-Qur'an (`~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html`) — model `fatihah` (baris 678–902), `nur` (903–944), `mulk` (945–1010) dibaca langsung untuk membandingkan segmen prototipe dengan sumber.

**Catatan nomor halaman:** nomor halaman buku di bawah memakai pemetaan dossier Farrin (halaman cetak = nomor halaman PDF − 17, toleransi ±3; PDF ini edisi ebook). Nomor halaman PDF disebut eksplisit agar dapat dicek ulang tanpa bergantung pada pemetaan itu. Khusus catatan 14: PDF hlm. 153; hitungan cetak ~136; Indeks buku menulis "133n14" — selisih ini sudah dicatat di dossier Farrin dan **tidak** diselesaikan di sini (perlu edisi cetak).

---

## 1. Al-Fatihah — pasangan internal cincin kecil TERVALIDASI dari diagram, tetapi TIDAK sama dengan pasangan skema 7 posisi

### 1.1 Yang dilakukan: cek visual ketiga diagram Bab 1

Ketiga diagram Al-Fatihah blank di ekstraksi teks. Semuanya berhasil dibaca secara visual dari PDF **hlm. 23–24** (cetak ~6–7). Isinya, disalin persis:

**Diagram 1 — cincin kecil pertama (PDF hlm. 23), sesudah kalimat "The first three verses constitute a small ring:":**

> Praise of God, Lord of all peoples — (Awesomeness)
>
> Merciful and Compassionate — (Mercy stressed twice)
>
> Master of the Day of Reckoning — (Awesomeness)

**Diagram 2 — cincin kecil kedua (PDF hlm. 23), sesudah kalimat "Verses 5-6 then constitute a second small ring:":**

> Show us the Straight Path — (Guidance)
>
> Path of those You favored, / Not of those who incurred wrath — (Mercy emphasized) / (God not associated with wrath: Mercy emphasized)
>
> Nor those who went astray — (Lack of Guidance)

**Diagram 3 — ringkasan keseluruhan (PDF hlm. 24), sesudah kalimat "The overall structure of The Opening may be summarized as follows:":**

> Ring: Worship — (Mercy centered and stressed twice)
>
> Center: Worship and Supplication
>
> Ring: Supplication — (Mercy centered and stressed twice)

Prosa pengiring (sudah ada di dossier, dikonfirmasi ulang): *"We observe also that the second small ring above corresponds to the first — mercy is emphasized twice in the center of each — and that the fourth verse contains the main ideas of both rings."*

### 1.2 Pasangan internal menurut Farrin (penomoran Farrin: basmalah di luar hitungan; ayat Farrin 1–3 = 1:1–3, ayat 4 = 1:5, ayat 5–6 = 1:6–7)

| Cincin | Pasangan luar | Pusat | Bukti |
|---|---|---|---|
| Cincin kecil 1 (ibadah/pujian) | **1:1 ↔ 1:3** — keduanya berlabel "(Awesomeness)": *al-ḥamdu lillāhi rabb al-ʿālamīn* ↔ *māliki yawm al-dīn* | **1:2** — "(Mercy stressed twice)": *al-Raḥmān al-Raḥīm* (dua nama rahmat) | Diagram 1, PDF hlm. 23 |
| Cincin kecil 2 (permohonan) | **1:6 ↔ 1:7c** — "(Guidance)" ↔ "(Lack of Guidance)": *ihdinā al-ṣirāṭ al-mustaqīm* ↔ *wa-lā al-ḍāllīn* | **1:7a–b** — "(Mercy emphasized)" dua kali: *ṣirāṭ al-ladhīna anʿamta ʿalayhim* + *ghayr al-maghḍūbi ʿalayhim* | Diagram 2, PDF hlm. 23 |
| Keseluruhan | **Cincin 1 (Worship) ↔ Cincin 2 (Supplication)** — keduanya "(Mercy centered and stressed twice)" | **1:5** — "Center: Worship and Supplication": *iyyāka naʿbudu wa-iyyāka nastaʿīn* | Diagram 3, PDF hlm. 24 + prosa hlm. ~6–7 |

**Kesimpulan 1.2: pertanyaan tugas ini ("bisakah pasangan internal tiap cincin kecil divalidasi?") dijawab YA.** Pasangan internal kedua cincin kecil kini TERVALIDASI dari buku Farrin sendiri — bukan dari wawancara, resensi, atau tebakan. Yang kurang sebelumnya (isi diagram yang blank) sudah tertutup oleh cek visual ini.

### 1.3 Tetapi: pasangan Farrin TIDAK sama dengan pasangan skema 7 posisi prototipe

Skema 7 posisi prototipe (QuranCodex) adalah: A 1:2 ↔ A′ 1:7b; B 1:3 ↔ B′ 1:7a; C 1:4 ↔ C′ 1:6; D 1:5 (poros). Perbandingan langsung dengan §1.2:

| Posisi prototipe (QuranCodex) | Pasangan menurut QuranCodex | Yang dikatakan Farrin | Status |
|---|---|---|---|
| A ↔ A′ | 1:2 ↔ 1:7b | 1:2 adalah **pusat** cincin 1 (bukan pasangan); 1:7b adalah **bagian dari pusat** cincin 2 | **Tetap DRAF** — dan bertentangan dengan Farrin; jangan dilabeli Farrin |
| B ↔ B′ | 1:3 ↔ 1:7a | 1:3 berpasangan dengan **1:1**; 1:7a adalah **bagian dari pusat** cincin 2 | **Tetap DRAF** — dan bertentangan dengan Farrin; jangan dilabeli Farrin |
| C ↔ C′ | 1:4 ↔ 1:6 | 1:4 adalah **poros** (ayat pusat); 1:6 berpasangan dengan **1:7c** | **Tetap DRAF** — dan bertentangan dengan Farrin; jangan dilabeli Farrin |
| D (poros) | 1:5 | 1:5 (ayat 4 Farrin) adalah **pusat** surah — "Center: Worship and Supplication" | **TERVALIDASI** sebagai poros Farrin (bukan sebagai "D" QuranCodex) |

### 1.4 Keputusan status Al-Fatihah

- **Dalam model 7 posisi yang sekarang: 0/7 → 1/7.** Hanya poros 1:5 yang bisa dihijaukan, dengan label yang jujur: "poros TERVALIDASI sebagai pusat Farrin (Bab 1, diagram PDF hlm. 24); skema 7 posisi di sekelilingnya tetap QuranCodex, DRAF". Ketiga pasangan (A/A′, B/B′, C/C′) tetap DRAF — bukan karena buktinya kurang, melainkan karena bukti yang kini ada (diagram Farrin) justru memasangkan ayat-ayat itu secara berbeda.
- **Jalan menuju hijau penuh:** restrukturisasi model dari skema 7 posisi QuranCodex menjadi **skema dua cincin kecil + poros Farrin** (cincin 1: 1:1–3; poros: 1:5; cincin 2: 1:6–7). Bila direstrukturisasi, **seluruh struktur menjadi TERVALIDASI** dari Bab 1 Farrin 2014 (diagram PDF hlm. 23–24 + prosa): pasangan 1:1↔1:3, pusat 1:2, pasangan 1:6↔1:7c, pusat 1:7a–b, korespondensi kedua cincin, dan poros 1:5. Ini **keputusan pengguna/lab**, bukan keputusan tim validasi — prototipe saat ini sengaja memakai skema QuranCodex, dan mengubahnya berarti mengganti model, bukan sekadar mengganti label status.
- **Yang tidak berubah:** kedudukan basmalah di luar struktur tetap TERVALIDASI (F-03); skema 7 posisi tetap BUKAN Farrin (sudah benar dilabeli QuranCodex di prototipe); peringatan Sinai (2017) tetap berlaku.
- **Yang dibutuhkan untuk menutup sisa DRAF dalam model 7 posisi:** tidak ada bukti Farrin yang bisa menutupnya — Farrin tidak pernah menulis pasangan 1:2↔1:7b, 1:3↔1:7a, atau 1:4↔1:6. Penutupannya hanya mungkin lewat (a) restrukturisasi ke skema Farrin (di atas), atau (b) sumber primer lain yang secara eksplisit menulis ketiga pasangan QuranCodex itu (mis. teks QuranCodex sendiri dibaca langsung sebagai sumber primer skemanya — yang akan memvalidasi pasangan itu *sebagai skema QuranCodex*, bukan sebagai Farrin).

---

## 2. An-Nur — mikro-cincin 24:35 NAIK ke TERVALIDASI (catatan 14 Farrin); linear L1–L6 dan kaitan 1↔64 tidak berubah

### 2.1 Verifikasi catatan 14 dari PDF (teks + visual)

Catatan 14, Notes Bab Two, diverifikasi dua lapis: teks ekstraksi (`/tmp/farrin.txt` baris 4192–4217) **dan** visual PDF **hlm. 153** (render dibaca sebagai gambar — teksnya lengkap, tanpa diagram). Isi yang relevan, disalin persis:

> "14. This verse itself consists of a ring, which may be represented as follows:
> a There is no god but God, the Living, the Eternal
> b Slumber never overtakes Him
> c All things in the heavens and on earth belong to Him
> d Who may intercede in His presence except with His permission?
> e He knows what lies before His creatures and what lies behind them
> d' They grasp nothing of His knowledge except as He wills
> c' His Throne extends over the heavens and the earth
> b' Supporting them does not fatigue Him
> a' He is the Exalted, the Great
>
> This structure has recently been highlighted by Mehdi Azaiez. Cf. 'The Throne Verse (ayat-l-kursi) in Light of Rhetorical Analysis,' International Qur'anic Studies Project, 4 Mar. 2013, Web, 1 Aug. 2013.
>
> Incidentally, another greatly beloved verse, the Light Verse (24:35), also features a ring structure. Thus:
> a God is the Light of the heavens and the earth
> b The example of His Light is like a niche wherein there is a lamp
> c The lamp is enclosed in glass like a glittering star
> d Lit from a blessed olive tree, neither of East nor of West, whose oil nearly glows though untouched by fire
> c' Light upon Light
> b' God guides to His Light whom He wills, and God gives examples for people
> a' God knows all things
>
> The author would like to thank Omer Abid for pointing out the concentric arrangement of this verse."

**Verifikasi selesai.** Tiga hal dipastikan: (1) skema 24:35 a–b–c–d–c′–b′–a′ **ditulis Farrin sendiri di dalam catatan** (bukan sekadar dirujuk); (2) atribusi: "The author would like to thank Omer Abid for pointing out the concentric arrangement of this verse" — Omer Abid yang menunjukkan susunan konsentrisnya; (3) catatan ini adalah catatan yang **sama** dengan catatan skema Kursi (keduanya dalam catatan 14), sehingga preseden status Kursi berlaku langsung.

### 2.2 Perbandingan dengan segmen M prototipe

Segmen M prototipe ("Cincin mikro: Allah, Cahaya langit dan bumi (24:35)") mendeskripsikan "citra konsentris miskat, pelita, kaca, bintang berkilau, pohon zaitun, dan minyak, hingga 'cahaya di atas cahaya'" — **cocok penuh** dengan skema Farrin di atas (b = miskat/pelita; c = kaca seperti bintang berkilau; d = pohon zaitun; c′ = "Light upon Light"). Tidak ada selisih isi antara model prototipe dan skema catatan 14.

### 2.3 Keputusan status An-Nur

| Butir | Status lama | Status baru | Bukti |
|---|---|---|---|
| Mikro-cincin 24:35 (segmen M) | DRAF (esai blog "observations") | **TERVALIDASI** | Farrin 2014, Notes Bab Two, catatan 14 (PDF hlm. 153; hitungan cetak ~136; Indeks: 133n14) — skema a–b–c–d–c′–b′–a′ ditulis Farrin, atribusi Omer Abid |
| Kaitan awal–akhir 24:1 ↔ 24:64 | TERVALIDASI | **Tetap TERVALIDASI** (tidak berubah) | al-Biqa'i, Nazm al-Durar 24:64 (Forghan, dibaca langsung di sesi validasi-sisa): "faqad radda al-khitām ʿalā al-mabdaʾ, wa-iltaḥama al-ākhir bi-al-awwal wa-al-athnā" |
| Blok linear L1–L6 | Linear (bukan cincin) | **Tidak berubah** | Bukan klaim cincin; tidak ada skema cincin surah-utuh Nur dari sumber mana pun yang terbaca |
| Poros 35–40 (DRAF) | DRAF | **Tetap DRAF** | Dukungan klasik terkuat (al-Biqa'i: 24:35 sebagai taʿlīl) tetap bukan klaim "poros cincin" |

**Kualifikasi wajib untuk label TERVALIDASI mikro-cincin** (paralel dengan Kursi): "skema dalam Farrin 2014, Notes Bab Two, catatan 14; susunan konsentris ditunjukkan oleh Omer Abid; **bukan** analisis Farrin di tubuh bab". Prototipe sudah menulis atribusi ini di catatan segmen M — yang berubah hanya statusnya, dari DRAF menjadi TERVALIDASI dengan kualifikasi tersebut.

**Dukungan klasik untuk mikro-cincin?** Tidak ditemukan — dan ini dicatat dengan jujur, bukan ditutup-tutupi:
- al-Biqa'i membahas 24:35 sebagai *taʿlīl* (penjelasan alasan) dan mengaitkannya dengan bara'ah 'Aisyah, **bukan** sebagai cincin internal ayat (dossier N-02, validasi-sisa §4).
- al-Suyuti (*Tanasuq al-Durar*, *al-Itqan* nauʿ 62): tidak ada pembahasan struktural internal Nur; 24:35 tidak disebut sebagai pusat (dossier N-01).
- Kaitan 24:1↔24:64 yang sudah TERVALIDASI (al-Biqa'i) adalah kaitan **awal–akhir surah**, bukan dukungan untuk cincin internal 24:35 — keduanya tidak boleh dicampur.
- Jadi TERVALIDASI mikro-cincin ini berdiri di atas **satu kaki**: catatan Farrin (modern, via Omer Abid). Itu kaki yang sama persis dengan Kursi (catatan Farrin via Azaiez) — konsisten dengan preseden lab. Bila lab kelak menetapkan standar bahwa catatan kaki saja tidak cukup tanpa dukungan klasik, maka Kursi dan Nur harus turun bersama; selama Kursi TERVALIDASI atas dasar catatan 14, Nur berhak atas status yang sama.

**Yang dibutuhkan untuk memperkuat lebih jauh (opsional, bukan syarat):** dukungan klasik eksplisit untuk struktur konsentris 24:35 (mis. pembahasan miskat–pelita–kaca sebagai susunan berlapis dalam tafsir klasik), atau publikasi modern lain yang independen dari Omer Abid/Farrin dan menulis skema yang sama.

### 2.4 Catatan atas cross-check Gemini

Gemini (crosscheck-gemini-geometri.md) sudah menaikkan mikro-cincin 24:35 ke TERVALIDASI lebih dulu — tetapi tanpa bukti primer (mengutip sumber sekunder dan nomor halaman yang tidak diverifikasi). Kenaikan status di sini **bukan** mengikuti Gemini; ia mengikuti pembacaan langsung catatan 14 dari PDF. Gemini benar dalam kesimpulan ini, tetapi kesimpulannya baru sah setelah verifikasi primer ini.

---

## 3. Al-Mulk — rentang 6 bagian TERVERIFIKASI VERBATIM dari diagram Heavenly Order (D-06 tertutup); tidak ada segmen yang naik ke TERVALIDASI

### 3.1 Yang dilakukan: baca diagram Heavenly Order secara visual

Artikel Heavenly Order "Sūrah al-Mulk" (Substack, 2020-07-10; sumber: Nouman Ali Khan, "06. Al-Mulk – A Deeper Look", Bayyinah TV) menyatakan "The relevant āyah numbers are shown in parenthesis" — tetapi nomor-nomor itu hanya ada di dalam **gambar diagram**, bukan di teks artikel. Ketiga gambar artikel diunduh dan dibaca secara visual (2026-11-30):

**Diagram 1 — skema cincin penuh (gambar utama artikel):**

> A – Allah's power and constancy (1-4)
> B – Heaven and hell (5-15)
> C – Immediate threat (16-22)
> C' – Mortality; Short life (23-24)
> B' – When is it? (25-27)
> A' – You are weak (28-30)

**Diagram 2 & 3 — struktur internal C dan C′:** C tersusun Listen–See–Listen–See (67:16, 17 → 67:19 → 67:20, 21 → 67:22), dan C′ diberi label "Conclusion" dengan kutipan 67:23 ("He is the One who has originated you, and made for you ears and eyes and hearts").

**Teks artikel (prosa) mengonfirmasi hal yang sama:** "Allah ﷻ concludes Section C with the question, 'Who is guided: the one who crawls face-down or the one who walks upright on the Straight Path?'" (67:22 sebagai penutup C); "Section C' immediately follows this up with, 'Say, He is the One who has originated you, and made for you ears and eyes and hearts'" (67:23 sebagai awal C′).

**Hasil: rentang prototipe sama persis dengan diagram Heavenly Order** — A 1–4, B 5–15, C 16–22, C′ 23–24, B′ 25–27, A′ 28–30. Butir D-06 yang terbuka ("rentang ayat numerik persis hanya ada di gambar diagram") kini **TERTUTUP**: rentang-rentang itu sudah dibaca verbatim dari gambar sumbernya sendiri, bukan ditebak dari prosa.

### 3.2 Temuan baru dari Farrin 2014 — saksi ketiga untuk kaitan A↔A′ (motif penglihatan)

Farrin tidak memuat skema intra-surah Al-Mulk — dikonfirmasi ulang dari teks penuh buku: QS 67 hanya muncul sebagai anggota **pasangan 67–68** (Appendix B) dan **kelompok 67–72** (Appendix C). Tetapi di Appendix C ada observasi **intra-surah** yang belum dicatat di dossier-dossier sebelumnya:

> "Chapter 67 introduces the theme of sight in verses 3-4, telling humankind to look at God's creation. At the end of the chapter, in verses 28 and 30, the question twice occurs, Do you see? with regard first to the torment awaiting disbelievers and then to God's being the source of life." (Appendix C, "Chapters 67-72")

Farrin menghubungkan pembuka surah (67:3–4, motif "lihatlah ciptaan") dengan penutupnya (67:28 dan 67:30, "apakah kamu melihat?") — **di dalam QS 67 sendiri**. Ini adalah saksi ketiga untuk kaitan A↔A′ (segmen A memuat 3–4; segmen A′ memuat 28–30), di samping dua saksi yang sudah ada:
1. al-Biqa'i, Nazm al-Durar 67:30 — pembuka (tabārak, kuasa, mencipta mati-hidup) ↔ penutup (air sebagai sebab hidup/mati) — TERVALIDASI (D-07).
2. al-Suyuti, Marasid al-Mataliʿ hlm. 73 — "badʾat bi-waṣf al-qudrah, wa-khutimat bi-maʿnāh" — TERVALIDASI (D-07).
3. **(baru) Farrin 2014, Appendix C** — motif penglihatan 67:3–4 ↔ 67:28, 30.

Korespondensi Appendix B 67–68 (antar-surah, bukan cincin intra-surah) dicatat untuk kelengkapan: 67:4 ↔ 68:5 (penglihatan), 67:27 ↔ 68:43 (wajah muram menunduk), 68:28–29 mengingatkan 67:1. Ketiganya **tidak** memvalidasi segmen cincin; mereka hanya mengonfirmasi bahwa ayat-ayat 67:1, 4, 27–28 memang menonjol sebagai jangkar tematik — konsisten dengan, tetapi bukan bukti bagi, pembagian 6 bagian.

### 3.3 Keputusan status Al-Mulk: tidak ada segmen yang naik

| Segmen | Status | Alasan |
|---|---|---|
| A 67:1–4 | Tetap **DRAF** | Rentang kini terverifikasi verbatim dari diagram Heavenly Order (§3.1), dan kaitan A↔A′ punya 3 saksi (§3.2) — tetapi **segmen sebagai bagian cincin** hanya bersumber dari Heavenly Order (Substack, non-peer-review, dari kuliah Bayyinah TV). Tidak ada sumber Farrin/QuranCodex/klasik yang menulis pembagian 6 bagian ini. |
| B 67:5–15 | Tetap **DRAF** | Sama: rentang terverifikasi verbatim dari diagram Heavenly Order; skema cincinnya tetap tanpa sumber primer ilmiah/klasik. |
| C 67:16–22 | Tetap **DRAF** | Rentang terverifikasi verbatim (diagram + prosa artikel: 67:22 penutup C). Batas ini justru yang paling kuat di antara keenamnya — tetapi tetap DRAF sebagai segmen cincin karena sumbernya Heavenly Order semata. Sengketa lama (16–21 vs 16–22 vs 22 saja) **diputuskan untuk sisi Heavenly Order**: 22 masuk C, bukan C′. |
| C′ 67:23–24 | Tetap **DRAF** | Rentang terverifikasi verbatim dari diagram + prosa (67:23 "Conclusion"). Tetap DRAF sebagai segmen cincin. |
| B′ 67:25–27 | Tetap **DRAF** | Rentang terverifikasi verbatim dari diagram. Tetap DRAF sebagai segmen cincin. |
| A′ 67:28–30 | Tetap **DRAF** (sebagai segmen) | Rentang terverifikasi verbatim dari diagram. **Kaitan A↔A′ (67:1–2 ↔ 67:30) tetap TERVALIDASI tematik** — kini dengan 3 saksi (al-Biqa'i, al-Suyuti, Farrin Appendix C). Yang TERVALIDASI adalah kaitannya, bukan blok 28–30 sebagai segmen cincin. |
| Kaitan 67:1–2 ↔ 67:30 | **Tetap TERVALIDASI** (tematik) | Tidak berubah; bertambah saksi ketiga (Farrin Appendix C, motif penglihatan 3–4 ↔ 28, 30). |

**Mengapa verifikasi rentang tidak menaikkan status segmen?** Preseden lab: model QS 28 Heavenly Order tetap DRAF meski rentang makronya terverifikasi verbatim dari diagram Heavenly Order — karena Heavenly Order sendiri bukan sumber primer ilmiah (Substack populer + kuliah video, bukan peer-review). Standar yang sama berlaku di sini. Menaikkan Mulk ke TERVALIDASI hanya karena rentangnya kini terbaca akan melanggar preseden Qasas dan mengaburkan arti TERVALIDASI di prototipe ("skema sebagaimana ditulis sumber primer yang dibaca langsung" — Heavenly Order bukan sumber primer yang dimaksud standar itu). Yang naik adalah **kepastian atribusi dan rentang** (D-06 tertutup penuh), bukan status cincinnya.

### 3.4 Yang dibutuhkan untuk menutup Al-Mulk

1. **Sumber primer ilmiah/klasik untuk struktur 6 bagian itu sendiri** — mis. analisis struktur QS 67 yang diterbitkan (jurnal/prosiding), atau pembahasan al-Biqa'i/al-Suyuti tentang pembagian internal surah (yang ditemukan selama ini hanya: maqsud surah, kaitan 1↔30, dan penempatan antar-surah — bukan pembagian 6 bagian).
2. **Atau keputusan standar lab**: menerima Heavenly Order/Bayyinah sebagai sumber yang cukup untuk TERVALIDASI. Ini keputusan kebijakan, bukan kekurangan bukti — dan bila diambil, ia harus diterapkan konsisten ke QS 28 (yang juga Heavenly Order) serta dicatat eksplisit di standar-korpus.md. Tim validasi **tidak** mengambil keputusan ini sendiri.
3. **Yang tidak lagi dibutuhkan:** verifikasi rentang numerik dari diagram (sudah tertutup §3.1); saksi tambahan untuk kaitan awal–akhir (sudah 3 saksi).

---

## 4. Ringkasan status akhir dan perubahan yang diusulkan ke prototipe

### 4.1 Tabel status

| Model | Segmen | Sebelum | Sesudah | Bukti penentu |
|---|---|---|---|---|
| Al-Fatihah | D (poros 1:5) | DRAF | **TERVALIDASI** (sebagai poros Farrin) | Farrin 2014 Bab 1, diagram 3 (PDF hlm. 24): "Center: Worship and Supplication" |
| Al-Fatihah | A/A′, B/B′, C/C′ | DRAF (0/7) | **Tetap DRAF** | Diagram Farrin (PDF hlm. 23) justru memasangkan ayat-ayat itu berbeda (§1.3) |
| Al-Fatihah | Struktur dua cincin kecil + poros (bila direstrukturisasi) | — | **TERVALIDASI penuh** (menunggu keputusan restrukturisasi) | Farrin 2014 Bab 1, diagram 1–3 (PDF hlm. 23–24) |
| An-Nur | M (mikro-cincin 24:35) | DRAF | **TERVALIDASI** (catatan 14, atribusi Omer Abid) | Farrin 2014, Notes Bab Two, catatan 14 (PDF hlm. 153) |
| An-Nur | Kaitan 24:1↔24:64 | TERVALIDASI | Tetap TERVALIDASI | al-Biqa'i (sudah ada) |
| An-Nur | L1–L6 (linear) | Linear | Tidak berubah | Bukan klaim cincin |
| Al-Mulk | A, B, C, C′, B′, A′ | DRAF | **Tetap DRAF** | Hanya Heavenly Order (non-peer-review); rentang kini terverifikasi verbatim (§3.1) |
| Al-Mulk | Kaitan 67:1–2↔67:30 | TERVALIDASI (tematik, 2 saksi) | Tetap TERVALIDASI (tematik, **3 saksi**) | + Farrin 2014, Appendix C (motif penglihatan 67:3–4 ↔ 67:28, 30) |
| Al-Mulk | D-06 (rentang numerik) | TERVALIDASI SEBAGIAN | **TERTUTUP penuh** | Diagram Heavenly Order dibaca visual (§3.1) |

**Skor hijau sesi ini: 2 segmen naik (Fatihah D/poros 1:5; Nur M/24:35) + 1 butir terbuka tertutup (Mulk D-06 rentang) + 1 saksi baru (Farrin Appendix C untuk Mulk A↔A′).** Fatihah bergerak 0/7 → 1/7 dalam model 7 posisi yang sekarang; Nur bergerak dari model "linear + mikro-cincin DRAF" menjadi "linear + mikro-cincin TERVALIDASI"; Mulk tetap 0/6 sebagai segmen cincin, dengan fondasi atribusi yang kini lengkap.

### 4.2 Perubahan yang diusulkan ke prototipe (untuk diterapkan oleh koordinator — bukan dilakukan dalam tugas ini)

1. **Fatihah, segmen D (1:5):** ubah status menjadi TERVALIDASI dengan catatan: "Poros TERVALIDASI sebagai pusat Farrin (Farrin 2014, Bab 1; diagram ringkasan PDF hlm. 24: 'Center: Worship and Supplication'); skema 7 posisi di sekelilingnya tetap QuranCodex, DRAF." Perbarui `modelNote` Fatihah: ganti "Status pemetaan tetap DRAF (0/7 TERVALIDASI)" menjadi "1/7 TERVALIDASI (poros 1:5 sebagai pusat Farrin); tiga pasangan QuranCodex tetap DRAF dan terbukti berbeda dari pasangan Farrin (diagram Bab 1, PDF hlm. 23)". Perbarui juga anotasi lab "1:5 — poros" dari DRAF menjadi TERVALIDASI (sebagai poros Farrin).
2. **Fatihah (opsional, perlu keputusan pengguna):** restrukturisasi model menjadi skema dua cincin kecil + poros Farrin — bila diputuskan, seluruh model menjadi TERVALIDASI dari Bab 1 Farrin 2014.
3. **Nur, segmen M (24:35):** ubah status dari DRAF menjadi TERVALIDASI dengan catatan: "Skema a–b–c–d–c′–b′–a′ dalam Farrin 2014, Notes Bab Two, catatan 14 (PDF hlm. 153; hitungan cetak ~136; Indeks: 133n14); susunan konsentris ditunjukkan oleh Omer Abid; bukan analisis tubuh bab Farrin — paralel dengan status Kursi (Azaiez 2013, catatan yang sama)." Perbarui `source` dan `modelNote` Nur yang masih menulis "berstatus DRAF".
4. **Mulk:** perbarui `modelNote`/`source` — hapus catatan "rentang numerik belum tervalidasi verbatim": rentang A 1–4, B 5–15, C 16–22, C′ 23–24, B′ 25–27, A′ 28–30 kini **terverifikasi verbatim dari diagram Heavenly Order** (artikel Substack "Sūrah al-Mulk", diagram utama, dibaca visual 2026-11-30). Tambahkan saksi ketiga kaitan A↔A′: Farrin 2014, Appendix C (motif penglihatan 67:3–4 ↔ 67:28, 30). Status keenam segmen tetap DRAF.
5. **Tidak ada perubahan** pada teks Arab (Tanzil) atau terjemahan (Kemenag 2019) ketiga model dalam tugas ini.

### 4.3 Yang tetap terbuka setelah sesi ini

| Butir | Yang dibutuhkan |
|---|---|
| Fatihah A/A′, B/B′, C/C′ (model 7 posisi) | Keputusan restrukturisasi ke skema Farrin, atau sumber primer lain yang menulis ketiga pasangan QuranCodex itu |
| Fatihah: nomor halaman cetak pasti diagram Bab 1 | Edisi cetak White Cloud Press 2014 (hitungan ebook: PDF hlm. 23–24 ≈ cetak ~6–7) |
| Nur: dukungan klasik untuk struktur konsentris 24:35 | Pembahasan klasik yang membaca miskat–pelita–kaca sebagai susunan berlapis (opsional; bukan syarat status saat ini) |
| Nur/catatan 14: nomor halaman cetak pasti | Edisi cetak (PDF hlm. 153; hitungan ~136; Indeks: 133n14) |
| Mulk: status cincin 6 bagian | Sumber primer ilmiah/klasik untuk struktur itu, atau keputusan standar lab tentang Heavenly Order (lihat §3.4) |
| Mulk: Farrin intra-surah | Tidak ada — sudah dipastikan nihil dari teks penuh buku; jangan dicari lagi di Farrin 2014 |

### 4.4 Catatan metodologi sesi ini

- **Diagram yang blank di ekstraksi teks ternyata bukan hilang — hanya berupa teks yang tidak terekstrak.** Ketiga diagram Fatihah dan diagram Heavenly Order Mulk semuanya berhasil dibaca dengan merender halaman/gambar sebagai PNG dan membacanya secara visual. Pelajaran untuk lapis validasi berikutnya: "blank di ekstraksi" ≠ "tidak ada di sumber"; cek visual sebelum menyatakan tertutup.
- **Preseden Kursi menentukan Nur.** Karena lab sudah menetapkan bahwa skema dalam catatan akhir Farrin (atribusi pihak ketiga) berstatus TERVALIDASI — Kursi via Azaiez — maka skema 24:35 dalam catatan yang sama (via Omer Abid) wajib diperlakukan sama. Konsistensi ini dicatat eksplisit agar keputusan ini dapat diaudit.
- **Verifikasi rentang ≠ validasi skema.** Mulk membuktikan pemisahan itu: rentang 6 bagian kini 100% terverifikasi dari sumbernya, tetapi skemanya tetap DRAF karena sumbernya bukan primer ilmiah. Kedua lapis itu harus dicatat terpisah di prototipe.
