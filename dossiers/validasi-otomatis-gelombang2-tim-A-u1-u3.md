# Validasi Otomatis — Gelombang 2, Tim A: Identifikasi Sumber U1–U3 (QS 44, 73, 107)

**Ronde:** riset + usulan putusan ONLY (proposal-only).
**Tanggal riset:** 2026-12-02 (01:46–07:00 UTC ≈ 2026-12-01 17:46–23:00 PST).
**Penulis:** Tim A Gelombang 2 (subagen depth-2).
**Status berkas:** PROPOSAL — bukan putusan. Tidak ada edit prototipe, tidak ada perubahan status, tanpa push GitHub, tanpa email, tanpa Agent37.
**Salinan live yang dibaca (READ-ONLY):** `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html` (8.593 baris; hero live **117 model**).
**Acuan inventaris:** `hidden_files/validasi-otomatis-gelombang1-inventaris.md` §BELUM TERKUNCI (baris ~196–202); inventaris-C §21.

## §0. Ringkasan eksekutif

| No | Surah | Kunci terkonfirmasi (live) | Sumber pemetaan teridentifikasi | Kelas | SATU rekomendasi putusan |
|---|---|---|---|---|---|
| U1 | QS 44 Ad-Dukhan | `dukhan` | AyahGuide (tadabbur anonim, tanpa nama penulis) — satu-satunya sumber cincin | K4 | **TAHAN DRAF** |
| U2 | QS 73 Al-Muzzammil | `muzzammil` | Heavenly Order (analisis penulis sendiri) + cermin islamicneekah.com | K4 | **TAHAN DRAF** (model HO); baca SRA 2025 OA sebagai langkah berikut, bukan putusan ronde ini |
| U3 | QS 107 Al-Ma'un | `maun` | Heavenly Order + Quran Architecture (dua tahap 1–3/4–7) | K4 | **TAHAN DRAF** |

**Hasil utama ronde ini:** ketiga kunci "diduga" **terkonfirmasi dari live** (`RING_FOR_SURAH`, baris 8395: `44:"dukhan"`, `73:"muzzammil"`, `107:"maun"`), dan — berlawanan dengan catatan inventaris Gelombang 1 — **sumber pemetaan ketiganya ternyata SUDAH tercantum eksplisit di teks live** (medan `source` + `modelNote` tiap blok model). Yang belum teridentifikasi di Gelombang 1 bukan kuncinya, melainkan karena inventaris-C §21 hanya mendaftar QS 44/73/107 dari tabel audit DRAF live tanpa membaca blok modelnya. Koreksi ini dicatat di §5.

**Ketiganya K4** (sumber populer: Heavenly Order / AyahGuide / Quran Architecture — non-peer-review). Sesuai instruksi tugas: bila sumbernya hanya HO/AyahGuide/QuranClub (K4), rekomendasi TAHAN DRAF — jangan paksakan naik. Ketiga rekomendasi di bawah mengikuti aturan itu. Tidak satu pun dari ketiganya diusulkan naik ke TERVALIDASI (atribusi).

## §1. Bukti live (ekstraksi verbatim, salinan READ-ONLY)

### 1.0 Mekanisme status: mengapa `mapStatus` ketiganya "unset"

Ketiga blok model **tidak memiliki medan `mapStatus` sama sekali**. Yang ada hanya label "(DRAF)" di judul/tombol/`MODEL_NAMES`. Penghitung live (`renderValSummary`, baris ~8009: `var ms = RING_MODELS[k].mapStatus;`) memperlakukan `mapStatus` yang tidak ada sebagai cabang `else` → DRAF. Jadi "unset" di inventaris Gelombang 1 = tidak ada medan `mapStatus` di blok model, bukan status yang hilang.

Caveat hitungan (jujur): hitung-ulang mekanis saya atas literal `RING_MODELS` menemukan 114 kunci (38 `validated` + 4 `validatedAttr` + 2 `draft` + 2 `mixed` + 68 unset), sedangkan hero live menampilkan 117 model — selisih 3 kunci hidup di store JSON kedua (baris ~6010–7791, mis. `adiyat`, `takathur`, `asr`, `humazah`, `fil`, `ikhlas`, `falaq`, `nas`). Angka hero 117 dan pembagian 50 TERVALIDASI / 65 DRAF dari pengarahan tugas saya pakai apa adanya; saya **tidak** mengklaim memverifikasi ulang pembagian 50/65 itu dari hitungan saya sendiri.

### 1.1 U1 — `dukhan` (QS 44)

- **Tombol (baris 636):** `Ad-Dukhan (44) — cincin AyahGuide, pusat 34–42 (DRAF)`
- **Blok model (baris 4012–~4035):** `pivotIndex: 3` (baris 4013).
- **Judul (baris 4014):** "Struktur cermin — Ad-Dukhan (QS 44), AyahGuide: ABC/D/C′B′A′ — pusat D 34–42, titik balik ay. 38 (DRAF)".
- **Segmen (7):** A 44:1–9 / B 44:10–16 / C 44:17–33 / **D 44:34–42 (PUSAT)** / C′ 44:43–50 / B′ 44:51–57 / A′ 44:58–59.
- **Source (baris 4015, ID, verbatim):**
  > "AyahGuide, «Surah Ad-Dukhan: Reflection & Tadabbur», ayahguide.com/surahs/ad-dukhan — dibaca langsung 2026-12-01 (perayapan 18:02 UTC): bagian «Ring Composition» verbatim + bagian «The Turning Point» (poros ay. 38) + judul-judul «Walking Through the Surah» mengonfirmasi tiap batas; halaman menyatakan «This is a tadabbur — a contemplative reflection. It is not a fatwā.»; tanpa nama penulis; status DRAF"
- **ModelNote (baris 4016, ID, ringkas):** masuk prototipe sebagai DRAF — status (a) putaran penghijauan 2026-11-30 (dossier `penutup-hijau-44-85.md` §1; sintesis `penutup-hijau-cepat.md` butir 7), diverifikasi ulang dari primer 2026-12-01. **CATATAN KEJUJURAN: (1) satu-satunya sumber adalah AyahGuide — tadabbur kontemplatif anonim, bukan otoritas ilmiah; tidak ada pembanding akademik independen untuk skema ini (Appendix A Farrin 2014 tidak memuat QS 44; belum ditemukan pembahasan Cuypers atas QS 44) — karena itu status tetap DRAF dan TIDAK naik ke TERVALIDASI;** (2) jangkar leksikal terverifikasi dari teks Tanzil v1.1; (3) terjemahan ID/EN tiap segmen masih DRAF; (4) konteks keluarga Ha-Mim (QS 40–46).
- **`MODEL_NAMES` (baris 7968):** `dukhan:"Ad-Dukhan (44) — cincin AyahGuide (DRAF)"`.

**Jejak dossier (konsisten dengan live):**
- `dossier-geometri-model-lain-2.md` §2.10: QS 44 (b) "nyaris (a)" — sumber AyahGuide, skema terlihat lengkap dalam cuplikan pencarian; verifikasi baris tertunda karena rate-limit 429.
- `penutup-hijau-44-85.md` §1: verifikasi baris SELESAI 2026-12-01 — (b) → (a), siap masuk sebagai DRAF. Halaman AyahGuide diterbitkan 2026-03-18, diperbarui 2026-08-16, dibaca 2026-12-01 00:17 UTC. Pembuka tiap segmen cocok dengan klaim skema (dicek terhadap `hidden_files/tanzil/quran-uthmani-txt2.txt`, QS 44 = 59 ayat). Jangkar leksikal: *karīm* 44:17 ↔ 44:49; *jannātin wa-ʿuyūn* 44:25 ↔ 44:52; *laʿiba* 44:9 ↔ 44:38; *dhāqa* 44:49 ↔ 44:56; Kitab 44:2 ↔ 44:58. Putusan dossier: "Menaikkan QS 44 ke TERVALIDASI atas dasar yang sama akan melanggar preseden lab sendiri" (skema AyahGuide QS 91, 61, 32, 69 semuanya (a) = DRAF, bukan TERVALIDASI).

### 1.2 U2 — `muzzammil` (QS 73)

- **Tombol (baris 606):** `Al-Muzzammil (73) — cincin Heavenly Order, pusat B 9–19 (DRAF)`
- **Blok model (baris 3631–~3660):** `pivotIndex: 1` (baris 3632).
- **Judul (baris 3633):** "Struktur cincin — Al-Muzzammil (QS 73), Heavenly Order: A 1–8 / B 9–19 / A′ 20, pusat tawakal dan peringatan 9–19 (DRAF)".
- **Segmen (3):** A 73:1–8 / **B 73:9–19 (PUSAT)** / A′ 73:20.
- **Source (baris 3634, ID, verbatim):**
  > "Heavenly Order, «Sūrat al-Muzzammil», heavenlyorder.app/surah/73 dan islamicneekah.com (seri Structural Cohesion, 30 Agt 2023, analisis yang sama, rentang ayat eksplisit A 1–8 / B 9–19 / A′ 20) — analisis penulis sendiri; status model DRAF"
- **ModelNote (baris 3635, ID, ringkas):** skema cincin Heavenly Order (analisis penulis sendiri): A 1–8 / B 9–19 (PUSAT) / A′ 20. **Bingkai klasik (bukan bukti cincin):** al-Biqa'i, *Nazm al-Durar* (j. 20, QS 73) — maqsud surah + penutup «لما ختمت المزمل بالبشارة لأرباب البصارة بعد ما بدئت بالاجتهاد في الخدمة»; kaitan ke QS 74 (seruan «يا أيها المزمل» / «يا أيها المدثر», perintah bangkit). al-Suyuti, *Marasid al-Matali'* (terj. Inggris Yaqeen, dari cetakan Dar al-Minhaj 1426 H): surah "dimulai dengan salat malam (73:2) dan ditutup dengan hal yang sama (73:20)". **PEMBANDING MODERN: Asnawi, Rochmad, Munawar & Qonitatu, «The Coherence of Surah Al-Muzzammil in Perspective of SRA», *Civilization Research* 4/1 (2025), hlm. 94–113 — analisis SRA akademik: 3 part, 7 piece, konstruksi konsentris-paralel AB/x/A′B′ (Piece 1: 1–7 ↔ Piece 5–6: 20a–20d; Piece 2: 8–11 ↔ Piece 7: 20e–20g; pusat Piece 3–4: 12–19) — DICATAT sebagai varian bersaing, TIDAK dimasukkan sebagai model (piece 5–7 memecah ay. 20 pada tingkat sub-ayat; pusat SRA 12–19 berbeda dengan pusat HO 9–19; jangan digabung jadi hibrida).** Farrin 2014, Appendix B: pasangan 73–74; Appendix C: kelompok 73–80 konsentris. Quran Architecture: tiga gerakan linear 1–9 / 10–19 / 20 (batas 8|9 BERBEDA dengan HO 1–8/9–19 — sengketa batas dicatat). AyahGuide: tanpa cincin; "ayat di jantung surah" menurutnya 73:5 (*qawlan thaqīlan*). **CATATAN KEJUJURAN: (1) Heavenly Order sumber populer (analisis penulis sendiri) — menurut ambang §9 (K4) tidak cukup untuk TERVALIDASI; model ini DRAF. (2) Tidak ada skema cincin Cuypers atas QS 73 (*A Qur'anic Apocalypse* 2018 hanya membahas QS 81–114) maupun Farrin Appendix A. (3) Terjemahan ID/EN tiap segmen masih DRAF.**
- **`MODEL_NAMES` (baris 7968):** `muzzammil:"Al-Muzzammil (73) — cincin Heavenly Order (DRAF)"`.
- **Jejak dossier:** TIDAK ADA dossier geometri khusus QS 73 (grep atas `dossier-geometri-*.md` menghasilkan nol hit untuk "Muzzammil"/"QS 73" sebagai subjek). Satu-satunya jejak adalah inventaris-C §21 (daftar DRAF live, tanpa rincian) dan modelNote live di atas. Artinya seluruh substansi QS 73 di lab saat ini hanya ada di blok live itu sendiri.

### 1.3 U3 — `maun` (QS 107)

- **Tombol (baris 668):** `Al-Ma'un (107) — dua paruh paralel, BUKAN cincin (DRAF)`
- **Blok model (baris 5021–5048):** `pivotIndex: -1` (baris 5022 — tanpa pusat).
- **Judul (baris 5023):** "Struktur paralel — Al-Ma'un (QS 107), Heavenly Order: A 1 / B 2–3 / A′ 4–6 / B′ 7, dua paruh sejajar — BUKAN cincin tingkat surah (DRAF)".
- **Segmen (4):** A 107:1 / B 107:2–3 // A′ 107:4–6 / B′ 107:7.
- **Source (baris 5024, ID, verbatim):**
  > "Heavenly Order, aplikasi web (heavenlyorder.app/surah/107, 'STRUCTURE VIEW', dibaca langsung 2026-12-01) + Heavenly Order Substack ('Sūrat al-Māʿūn and Sūrat al-Kawthar' + 'Last Ten Suwar Part 1', 'sūrah of two halves', dibaca langsung) + Quran Architecture (quranarchitecture.com/en/structures/al-maun/, dua tahap 1–3/4–7, dibaca langsung); status model DRAF"
- **ModelNote (baris 5024, ID, ringkas):** BUKAN cincin tingkat surah menurut Heavenly Order, melainkan DUA PARUH PARALEL AB/A′B′. Paruh pertama: satu kejahatan terhadap Allah (ay. 1) + dua terhadap masyarakat (2–3); paruh kedua terbalik: dua terhadap Allah (4–6) + satu terhadap masyarakat (7). Paruh pertama tunggal (pemimpin), paruh kedua jamak (pengikut). Quran Architecture mengonfirmasi batas 3|4 (dua tahap 1–3/4–7) dan jangkar *araʾayta* (1) ↔ *yurāʾūn* (6). **CATATAN KEJUJURAN: sumber hanya Heavenly Order (populer) + Quran Architecture (tadabbur modern); primer akademik (Cuypers, MIDEO 23, 1997; buku 2018, hlm. 263 dst.) BELUM terbaca isinya.** Lapisan pasangan 107↔108: ar-Razi, *Mafatih al-Ghayb* (QS 108, dibaca langsung via tafsir.app) — empat sifat pendusta agama di 107 dijawab empat sifat berurutan di 108; al-Biqa'i (*Nazm al-Durar*, QS 107:1) mengikat 107 ke 106. Peringatan Sinai (2017) tetap berlaku.
- **`MODEL_NAMES` (baris 7968):** `maun:"Al-Ma'un (107) — paralel Heavenly Order (DRAF)"`.
- **Jejak dossier:** `dossier-geometri-model-lain-2.md` baris 177 + 215 + 234: QS 107 ada di aplikasi Heavenly Order (75 surah) — label + tema terbaca, rentang hanya di gambar; butuh baca visual diagram; masuk daftar baca visual Juz 'Amma (…102–104, **107**, 109–111). `dossier-geometri-model-lain.md` baris 519: pasangan 107–108 (salat & sedekah) dicatat di lapisan pasangan. Inventaris-C §21: QS 107 terdaftar DRAF live; butir yang sama menyebut "QS 105: Cuypers, MIDÉO 23 (1997) — belum terbaca (lihat §23)" — rujukan MIDEO 23 yang sama dengan yang dicatat modelNote QS 107.

## §2. Analisis sumber + rute perolehan primer + SATU rekomendasi per model

### 2.1 U1 — QS 44 `dukhan`: TAHAN DRAF (K4)

**Sumber pemetaan:** AyahGuide saja — "Surah Ad-Dukhan: Reflection & Tadabbur", ayahguide.com/surahs/ad-dukhan (terbit 2026-03-18, diperbarui 2026-08-16). Tanpa nama penulis; halaman menyatakan sendiri "This is a tadabbur — a contemplative reflection. It is not a fatwā." Bukan otoritas ilmiah, bukan peer-review.

**Pemeriksaan tambahan ronde ini (saksi kedua populer):** Quran Architecture, "Surah Ad-Dukhān (44): Structure and Analysis" (quranarchitecture.com/en/structures/ad-dukhan/, dibaca langsung via teks 2026-12-02 06:46 UTC) — **enam tahap linear** 1–9 / 10–16 / 17–33 / 34–42 / 43–57 / 58–59. QA menguatkan batas-batas AyahGuide (A/B/C/D dan A′ identik, termasuk blok 34–42 sebagai satu unit) dan jangkar-jangkarnya (mis. *jannātin wa-ʿuyūn* 44:25 ↔ 44:52; *laʿiba* 44:9 ↔ 44:38; *dhūq* 44:49 ↔ 44:56 — "Threads" QA). TAPI: QA **menggabungkan C′+B′ menjadi satu tahap 43–57** dan menyajikan struktur sebagai perjalanan linear 6 tahap, **bukan cincin** — jadi QA mengonfirmasi batas, bukan pasangan cermin C′↔C / B′↔B. QA sendiri juga sumber populer (K4). Dua saksi populer yang sepakat soal batas ≠ satu saksi akademik atas cincin.

**Pencarian sumber akademik (ronde ini):** tidak ditemukan. Farrin 2014 Appendix A tidak memuat QS 44 (modelNote live + dossier); tidak ditemukan pembahasan Cuypers atas QS 44 (modelNote live); pencarian web ronde ini ("Ad-Dukhan ring composition / ring structure Farrin Cuypers") hanya mengembalikan QA + artikel-artikel umum tentang metode SRA — **tidak satu pun skema cincin akademik atas QS 44**. Ketidakadaan ini bukan bukti ketiadaan mutlak (tidak dapat dibuktikan dari pencarian), tetapi setelah dossier + live + pencarian web, tidak ada kandidat akademik yang dapat dirujuk.

**Rute perolehan primer:** TIDAK ADA rute naik yang tersedia. Tidak ada artikel/buku akademik yang dapat dibaca (gratis/ILL/kontak/beli) untuk skema ini, karena sumbernya memang hanya AyahGuide. Satu-satunya "rute" adalah pencarian literatur lanjutan yang belum membuahkan kandidat — bukan rute perolehan.

**SATU rekomendasi putusan — TAHAN DRAF (K4).**
Alasan: (1) satu-satunya sumber cincin adalah tadabbur anonim non-peer-review — ambang §9 (K4) menghalangi naik; (2) saksi kedua yang ditemukan ronde ini (Quran Architecture) mengonfirmasi batas, bukan cincin, dan ia sendiri K4; (3) menaikkan akan melanggar preseden lab sendiri (penutup-hijau-44-85.md §1: skema AyahGuide QS 91/61/32/69 semuanya tetap DRAF); (4) modelNote live sendiri sudah menyatakan "status tetap DRAF dan TIDAK naik ke TERVALIDASI". Bukti: source live baris 4015 + modelNote baris 4016 + QA 6 tahap (dibaca 2026-12-02). Tidak ada tindak lanjut status yang diusulkan; tindak lanjut riset (opsional, bukan putusan): bila di masa depan ditemukan pembahasan akademik atas QS 44, ajukan sebagai varian baru, jangan menaikkan model AyahGuide ini.

### 2.2 U2 — QS 73 `muzzammil`: TAHAN DRAF (K4) — dengan rute akademik konkret untuk ronde berikut

**Sumber pemetaan:** Heavenly Order saja — «Sūrat al-Muzzammil», heavenlyorder.app/surah/73, "analisis penulis sendiri" (tanpa nama sarjana, tanpa peer-review), dicerminkan islamicneekah.com (seri Structural Cohesion, 30 Agt 2023, analisis yang sama — satu sumber, bukan saksi kedua independen).

**Konflik yang menghalangi naik (sudah tercatat di live, diringkas di §1.2):**
- **Pusat berselisih:** HO 9–19 vs SRA Asnawi dkk. 2025 pusat Piece 3–4 = 12–19. Dua pusat berbeda → atribusi cincin HO tidak dapat naik sementara varian akademik yang bersaing belum dimasukkan/dibandingkan.
- **Batas berselisih:** HO 1–8/9–19 vs Quran Architecture linear 1–9/10–19/20 (batas 8|9) vs SRA Piece 1: 1–7 / Piece 2: 8–11.
- **Bentuk berselisih:** SRA = konsentris-paralel AB/x/A′B′ 3 part 7 piece (piece 5–7 memecah ay. 20 sub-ayat); AyahGuide = tanpa cincin, "ayat di jantung surah" 73:5.
- **Bingkai klasik bukan bukti cincin:** al-Biqa'i (maqsud + penutup surah) dan al-Suyuti (buka–tutup salat malam 73:2 ↔ 73:20) mendukung inklusio buka–tutup, bukan skema cincin HO; Farrin App. B/C hanya pasangan antar-surah (73–74; kelompok 73–80), bukan struktur internal QS 73. Tidak ada skema cincin Cuypers atas QS 73 (buku 2018 hanya QS 81–114) maupun Farrin Appendix A.

**Rute perolehan primer (TERVERIFIKASI ronde ini — gratis-legal):**
Asnawi, Rochmad, Munawar & Qonitatu, "The Coherence of Surah Al-Muzzammil in Perspective of Semitic Rhetoric Analysis (SRA)", *Civilization Research: Journal of Islamic Studies* 4/1 (2025), hlm. 94–113 — **OPEN ACCESS, CC BY-SA 4.0**, PDF langsung dari situs jurnal: https://www.crjis.com/index.php/civilizationresearch/article/download/71/65/634 (terverifikasi dari hasil pencarian 2026-12-02; abstrak terkonfirmasi: "3 parts and 7 pieces… parallel concentric construction (A B/ x / A' B')", Piece 1: 1–7, Piece 2: 8–11, Piece 3: 12–16, Piece 4: 17–19, pusat Piece 3–4). Rute alternatif: kontak penulis — Aqdi Rofiq Asnawi (UNIDA Gontor) sudah menjadi kontak lab (membalas permintaan PDF QS 75 pada 2026-12-01; ucapan terima kasih sudah terkirim) — tetapi **tidak diperlukan** karena PDF OA sudah tersedia. TIDAK perlu ILL, TIDAK perlu beli.

**SATU rekomendasi putusan — TAHAN DRAF (K4) untuk model `muzzammil` (HO).**
Alasan: (1) sumber pemetaan model ini hanya Heavenly Order — ambang §9 (K4); (2) pusat HO (9–19) bertentangan langsung dengan pusat varian akademik SRA (12–19) dan batas 8|9 diperselisihkan QA — menaikkan atribusi HO berarti memihak satu sisi konflik tanpa membaca primer akademiknya; (3) modelNote live sendiri menyatakan K4 tidak cukup untuk TERVALIDASI. Bukti: source live baris 3634 + modelNote baris 3635 + abstrak SRA 2025 (OA).
**Langkah berikut yang diusulkan (bukan putusan ronde ini, untuk Gelombang 3 / tim dossier):** baca teks penuh SRA 2025 dari PDF OA di atas, verifikasi rentang 7 piece + pusat 12–19 dari primer, lalu ajukan SRA sebagai **model varian terpisah** (`muzzammilSRA`, DRAF dulu) — mengikuti preseden varian SRA lab (`qiyamahSRA`, `dhariyatSra`, `alaqAsnawi`); putusan atribusi varian itu diputuskan setelah teks penuh dibaca, bukan sekarang. Jangan gabungkan SRA + HO menjadi hibrida (modelNote sudah melarang). Catatan kehati-hatian: `qiyamahSRA` sendiri sedang dalam status lencana tidak selaras (atribusi TERVALIDASI §9A 39 vs lencana DRAF — caveat §9A 85); preseden itu tidak boleh dipakai untuk menaikkan varian SRA QS 73 secara otomatis.

### 2.3 U3 — QS 107 `maun`: TAHAN DRAF (K4) — rute ILL sudah terdaftar, tidak perlu butir baru

**Sumber pemetaan:** Heavenly Order (aplikasi web + dua tulisan Substack: "Sūrat al-Māʿūn and Sūrat al-Kawthar" + "Last Ten Suwar Part 1", frasa "sūrah of two halves") + Quran Architecture (dua tahap 1–3/4–7). Keduanya populer (K4). Quran Architecture hanya mengonfirmasi **batas 3|4** dan jangkar *araʾayta* (1) ↔ *yurāʾūn* (6) — bukan struktur paralel AB/A′B′ sebagai skema akademik. **Catatan bentuk:** model ini BUKAN cincin tingkat surah (pivotIndex −1); yang dipetakan adalah dua paruh paralel. Lapisan pasangan 107↔108 (ar-Razi via tafsir.app; al-Biqa'i QS 107:1 → QS 106) adalah munasabah antar-surah, bukan bukti struktur internal QS 107.

**Rute perolehan primer (sudah terdaftar — TIDAK perlu butir ILL baru):**
1. **Primer utama — Cuypers, "Structures rhétoriques des sourates 105 à 114", *MIDÉO* 23 (1997), hlm. 157–196** (mencakup QS 107; bibliografi resmi IDEO: ideo-cairo.org). **Rute: ILL butir 10** — sudah ditambahkan Tim B 2026-12-02 (§9A 73; `standar-korpus.md` baris 471/473). Alasan ILL: tidak ada koleksi MIDEO di Persée; OpenEdition MIDEO online sejak ~2016 (edisi 1997 tidak tercakup); tidak ditemukan PDF gratis. Verifikasi ulang ronde ini: pencarian "MIDEO 23 Cuypers Persée" mengonfirmasi sitasi (hlm. 157–196) tanpa menemukan akses gratis.
2. **Alternatif — Cuypers, *A Qur'anic Apocalypse* (2018), hlm. 263 dst.** (revisi Inggris atas artikel-artikel Prancis; modelNote live). **Rute: ILL butir 2** — ebook JSTOR terkonfirmasi lewat katalog USF (ISBN 9781948480994; JSTOR/Lockwood Press; unduh per bab), butuh langganan institusi, BUKAN akses terbuka (§9A 73). Meneruskan daftar ILL ke PTIQ tetap tugas pengguna (bukan tim ini).
3. **Bukan rute:** kontak penulis (Cuypers) — opsi email penulis sudah diperluas Tim B mencakup MIDEO 23 + MIDEO 25–26 (§9A 73); tetap cadangan, bukan pengganti ILL.

**Peringatan dari preseden (§9A 108, QS 112):** Cuypers, *MIDEO* 25–26 (2004), hlm. 141–175 — setelah dibaca penuh — ternyata **menolak** pembacaan kiasme QS 112 ("nous ne la retiendrons pas", hipotesis kiasme "peu sûre") dan memberi struktur paralel 1–2 // 3–4 tanpa pusat; model `ikhlas` pun TAHAN DRAF. Pelajaran untuk QS 107: **MIDEO 23 bisa saja tidak mendukung (atau bahkan menolak) struktur paralel HO** — isinya wajib dibaca dulu; tidak boleh berasumsi Cuypers mengonfirmasi HO. Preseden paralel: §9A 103 (QS 91) — model tetap DRAF karena analisis rinci Cuypers ada di MIDEO 22 yang belum terbaca; QS 107 berada di posisi yang sama persis terhadap MIDEO 23.

**SATU rekomendasi putusan — TAHAN DRAF (K4).**
Alasan: (1) sumber pemetaan hanya HO + QA — ambang §9 (K4); (2) primer akademik yang dirujuk (MIDEO 23) belum terbaca isinya — atribusi tidak dapat naik atas dasar rujukan yang belum dibaca; (3) model ini bahkan bukan cincin (paralel dua paruh, pivotIndex −1), sehingga "kenaikan atribusi" pun harus menunggu kejelasan apakah Cuypers mengusulkan struktur yang sama, berbeda, atau menolaknya. Bukti: source live baris 5024 + modelNote baris 5024 + §9A 73 (ILL butir 10) + §9A 108 (preseden penolakan Cuypers atas QS 112). **Tidak ada butir ILL baru yang diusulkan** — U3 sudah tercakup ILL butir 10 (primer) dan butir 2 (alternatif buku).

## §3. Klasifikasi akhir U1–U3

| No | Kunci | Kelas | Dasar |
|---|---|---|---|
| U1 | `dukhan` | **K4** | AyahGuide (populer, anonim) — satu-satunya sumber cincin; QA hanya saksi batas, juga K4 |
| U2 | `muzzammil` | **K4** | Heavenly Order (populer, analisis penulis sendiri); islamicneekah = cermin sumber yang sama |
| U3 | `maun` | **K4** | Heavenly Order + Quran Architecture (keduanya populer) |

Ketiganya DRAF di live dan tetap DRAF menurut rekomendasi ronde ini. Tidak ada yang naik. Tidak ada model yang dipindahkan antar-kelas selain U1–U3 keluar dari "BELUM TERKUNCI" menjadi K4 (klasifikasi sumber, bukan perubahan status live — status live tetap DRAF dan tidak disentuh).

## §4. Yang tetap tidak teridentifikasi — beserta alasannya

1. **Nama penulis halaman AyahGuide QS 44.** Tidak teridentifikasi karena halaman memang anonim (tidak mencantumkan penulis; hanya pernyataan "tadabbur, bukan fatwa"). Bukan kegagalan riset — ini sifat sumbernya. Implikasi: atribusi tidak dapat diperkuat lewat kredensial penulis.
2. **Nama/identitas di balik "analisis penulis sendiri" Heavenly Order (QS 73, QS 107).** HO adalah proyek populer satu penulis (aplikasi + Substack); analisisnya tidak ditandatangani sarjana peer-review dan tidak dapat dilacak ke publikasi akademik. Alasan: sumbernya memang demikian; bukan karena kurang pencarian.
3. **Isi Cuypers, MIDEO 23 (1997), hlm. 157–196, bagian QS 107.** Belum teridentifikasi (apakah mendukung / berbeda / menolak paralel HO) karena artikel belum terbaca — tidak ada akses gratis; menunggu ILL butir 10. Ini satu-satunya "belum teridentifikasi" yang memiliki rute penyelesaian jelas.
4. **Ada-tidaknya pembahasan cincin akademik atas QS 44.** Tidak ditemukan (Farrin App. A: tidak ada; Cuypers: tidak ditemukan; pencarian web ronde ini: nihil). Alasan kehati-hatian: ini adalah hasil negatif pencarian, bukan bukti ketiadaan mutlak — tidak dapat dinyatakan "tidak ada di dunia" tanpa tinjauan literatur sistematis.
5. **Pembagian hitungan live 50 TERVALIDASI / 65 DRAF.** Tidak berhasil direkonsiliasi penuh dari hitung-ulang mekanis (114 kunci di literal `RING_MODELS` vs hero 117; selisih 3 kunci di store JSON kedua). Alasan: dua store model di satu berkas; angka 50/65 dari pengarahan tugas dipakai apa adanya. Tidak memengaruhi putusan U1–U3 (ketiganya dipastikan DRAF dari tombol/judul/`MODEL_NAMES` + ketiadaan `mapStatus`).
6. **Teks penuh SRA QS 73 (Asnawi dkk. 2025).** Abstrak + ringkasan live terverifikasi; teks penuh (7 piece, pusat 12–19, pemecahan sub-ayat ay. 20) **belum dibaca** ronde ini — PDF OA sudah ditemukan dan dirujuk (§2.2), pembacaan penuh diserahkan ke ronde berikut. Alasan: ronde ini proposal-only identifikasi sumber; membaca + memverifikasi artikel penuh adalah pekerjaan dossier tersendiri.

## §5. Koreksi terhadap catatan Gelombang 1

Inventaris Gelombang 1 (§BELUM TERKUNCI) menyatakan sumber pemetaan U1–U3 "belum teridentifikasi — inventaris-C §21 hanya mendaftar QS 44 sebagai DRAF live tanpa rincian sumber". **Koreksi:** sumber ketiganya sudah ada di teks live sejak awal (medan `source` + `modelNote` tiap blok: AyahGuide QS 44; HO QS 73; HO + QA QS 107). Inventaris-C §21 memang hanya mendaftar dari tabel audit DRAF tanpa membaca blok model — itulah sumber kesenjangan, bukan ketiadaan data di live. Rekomendasi pencatatan: baris U1–U3 di inventaris Gelombang 1 dapat diperbarui menjadi K4 dengan merujuk berkas ini; **tanpa** mengubah status live apa pun.

## §6. Disiplin ronde ini (pernyataan kepatuhan)

- Salinan live hanya dibaca (grep/Python read-only + satu `browser.open` teks atas halaman Quran Architecture QS 44, yang bukan prototipe). **Tidak ada edit** pada `index.html` atau berkas lain di luar berkas laporan ini.
- Tidak ada push GitHub, tidak ada email, tidak ada Agent37, tidak ada kontak penulis.
- Model yang putusannya sudah diputuskan pengguna **tidak disentuh**: Mulk (QS 67), Al-'Alaq (QS 96), Az-Zalzalah (QS 99), dan seluruh batch 85–116 — tidak satu pun dibahas sebagai usulan perubahan.
- Tidak dipakai: AlQuranCloud/quran-uthmani; tidak ada salinan tatweel dari Quran.com. Satu-satunya teks Arab yang dikutip di berkas ini berasal dari kutipan yang sudah ada di live/dossier (al-Biqa'i, al-Suyuti via live) — tidak ada verifikasi Arab baru yang dilakukan.
- Bahasa laporan: Indonesia, mengikuti preferensi pengguna.

## Lampiran — rujukan berkas & baris

- Live: `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html` — tombol U1 baris 636, U2 baris 606, U3 baris 668; blok U1 baris 4012–4035, U2 baris 3631–3660, U3 baris 5021–5048; `RING_FOR_SURAH` baris 8395; `MODEL_NAMES` baris 7968; `renderValSummary` baris ~8009.
- Dossier: `hidden_files/dossier-geometri-model-lain-2.md` §2.10 (QS 44), baris 177/215/234 (QS 107 di HO); `hidden_files/penutup-hijau-44-85.md` §1 (QS 44, verifikasi baris selesai); `hidden_files/validasi-menyeluruh-inventaris-C.md` §21 (daftar DRAF live).
- Standar: `standar-korpus.md` §9A 72 (Cuypers IFAO; MIDEO 23/25–26 → ILL 10–11), §9A 73 (daftar ILL; butir 2 Apocalypse JSTOR, butir 10 MIDEO 23, butir 11 MIDEO 25–26), §9A 85 (caveat `qiyamahSRA`), §9A 103 (QS 91 TAHAN — MIDEO 22 belum terbaca), §9A 108 (QS 112 TAHAN — Cuypers menolak kiasme).
- Rute OA U2: Asnawi dkk. 2025, *Civilization Research* 4/1: 94–113 — PDF: https://www.crjis.com/index.php/civilizationresearch/article/download/71/65/634 (CC BY-SA 4.0; terverifikasi via pencarian 2026-12-02).
- Rute U1 tambahan: Quran Architecture QS 44 — https://quranarchitecture.com/en/structures/ad-dukhan/ (6 tahap linear; dibaca 2026-12-02 06:46 UTC).
- Bibliografi U3: Cuypers, "Structures rhétoriques des sourates 105 à 114", *MIDÉO* 23 (1997), hlm. 157–196 — https://ideo-cairo.org/en/ideos-member/michel-cuypers/ (daftar bibliografi resmi IDEO).
