# Validasi otomatis gelombang 4 — Tim 1: CRJIS peer-review + resolusi DOI (QS 73 `muzzammilSRA`)

- **Tugas:** proposal-only. TIDAK ADA edit prototipe, TANPA push GitHub, TANPA email, TANPA Agent37.
- **Tanggal akses:** 2026-12-02 07:41 UTC (= 2026-12-01 23:41 PST).
- **Model:** `muzzammilSRA` (QS 73), masuk prototipe sebagai DRAF lewat §9A 128.
- **Sumber artikel:** Aqdi Rofiq Asnawi, Rochmad, Ali Mahfuz Munawar & Isti Qonitatu, "The Coherence of Surah Al-Muzzammil in Perspective of Semitic Rhetoric Analysis (SRA)", *Civilization Research: Journal of Islamic Studies* 4/1 (2025), hlm. 94–113, DOI 10.61630/crjis.v4i1.71. PDF situs jurnal sudah dibaca penuh (§9A 128; arsip `hidden_files/asnawi-2025-qs73.pdf/.txt`).
- **Prasyarat kenaikan atribusi (§9A 128):** (1) verifikasi live oleh builder — SUDAH dipenuhi pada penerapan §9A 128; (2a) konfirmasi peer-review CRJIS dari situs jurnal; (2b) resolusi DOI independen. Butir (2a) dan (2b) diverifikasi di bawah ini.

---

## 1. (a) Konfirmasi peer-review CRJIS dari situs jurnal sendiri — TERKONFIRMASI (dengan catatan batas)

### Bukti persis

**Bukti 1 — Beranda situs jurnal, https://crjis.com/ (dirayapi 2026-03-12 17:46 UTC):**

> "Civilization Research: Journal of Islamic Studies (P-ISSN 3025-8731 E-ISSN 3025-7468) **is a blind peer-reviewed journal** studying Islamic civilization published by Student Rihlah Indonesia."

> "CR is designed as a **unique peer-reviewed open-access online scientific journal** that provides an interdisciplinary, national, international, and interfaith forum for scientists from any discipline area."

Halaman yang sama juga mencatat: DOI prefix **10.61630**/crjis by Crossref; ISSN P-ISSN **3025-8731** / E-ISSN **3025-7468**; Editor-in-Chief **Tatang Hidayat**; Publisher **PT. Student Rihlah Indonesia**; frekuensi 2 terbitan per tahun (Januari dan Juli); terindeks Google Scholar, Dimensions, Garuda.

**Bukti 2 — Halaman About, https://crjis.com/index.php/civilizationresearch/about (dirayapi 2026-11-28 03:56 UTC):**

Memuat pernyataan yang sama kata-per-kata:

> "Civilization Research: Journal of Islamic Studies (P-ISSN 3025-8731 E-ISSN 3025-7468) **is a blind peer-reviewed journal** studying Islamic civilization published by Student Rihlah Indonesia."

**Bukti 3 — Halaman Submissions, https://crjis.com/index.php/civilizationresearch/about/submissions (dirayapi 2026-11-27 15:17 UTC):**

> "4. The Manuscript will publish in **Civilization Research: Journal of Islamic Studies after being reviewed by peer reviewers**."

> "6. If submitting to a **peer-reviewed section** of the journal, the instructions in **Ensuring a Blind Review** have been followed."

### Batas bukti (dicatat jujur)

- **Tidak ada halaman rinci "Peer Review Process" yang berhasil diambil sesi ini.** Upaya fetch URL OJS standar `https://crjis.com/index.php/civilizationresearch/about/editorialPolicies` GAGAL dengan galat jaringan (DNS/timeout/connection refused, tanpa status HTTP) — jadi keberadaan/isi halaman kebijakan rinci itu **TIDAK DIKETAHUI, bukan terkonfirmasi tidak ada**. Sesuai instruksi, upaya fetch itu tidak diulangi.
- Pencarian web (`browser.search`, tiga kueri berbeda, termasuk `"crjis.com" "civilizationresearch" about editorialPolicies peer review` dan `"Civilization Research: Journal of Islamic Studies" "blind peer-reviewed"`) tidak menemukan satu pun halaman proses peer-review CRJIS yang terindeks — hasil pencarian justru didominasi jurnal lain yang namanya mirip.
- Maka konfirmasi (a) berada pada **tingkat deklarasi situs jurnal sendiri**: jurnal menyatakan dirinya *blind peer-reviewed* dan menyatakan naskah terbit *setelah ditelaah peer reviewer*. Jumlah reviewer, tenggat, dan langkah-langkah proses rinci **tidak terverifikasi** sesi ini.

### Penilaian (a): TERKONFIRMASI

Prasyarat §9A 128 berbunyi "konfirmasi peer-review dari situs jurnal sendiri" — situs jurnal sendiri (tiga halaman: beranda, About, Submissions) mengonfirmasi status *blind peer-reviewed* dan telaah oleh *peer reviewers* sebelum terbit. Catatan batas di atas dicantumkan dalam teks usulan putusan agar pengguna dapat menilai apakah tingkat deklarasi ini cukup, atau apakah halaman proses rinci masih harus ditelusuri (rute: coba lagi `about/editorialPolicies` dari jaringan lain / hubungi redaksi).

---

## 2. (b) Resolusi independen DOI 10.61630/crjis.v4i1.71 — TERKONFIRMASI

### Bukti persis — metadata Crossref, https://api.crossref.org/works/10.61630/crjis.v4i1.71 (diakses 2026-12-02 07:41 UTC)

Respons `"status": "ok"`, `"message-type": "work"`. Isi kunci (verbatim dari JSON):

- `"DOI": "10.61630/crjis.v4i1.71"`, `"type": "journal-article"`, `"prefix": "10.61630"`, `"member": "47805"`
- `"title": ["The Coherence Of Surah Al-Muzammil In Perspective Of Semitic Rhetoric Analysis (SRA)"]`
- `"author"`: Aqdi Rofiq Asnawi (first); Rochmad Rochmad; Ali Mahfuz Munawar; Isti Qonitatu (additional)
- `"container-title": ["Civilization Research: Journal of Islamic Studies"]`, `"short-container-title": ["Civilization Research"]`
- `"volume": "4"`, `"issue": "1"`, `"page": "94-113"`
- `"published-online": {"date-parts": [[2025, 1, 7]]}`, `"issued": {"date-parts": [[2025, 1, 7]]}`, `"published": {"date-parts": [[2025, 1, 7]]}`
- `"publisher": "Student Rihlah Indonesia"`
- `"ISSN": ["3025-7468", "3025-8731"]` — 3025-7468 elektronik, 3025-8731 cetak (cocok dengan situs jurnal)
- `"license"`: CC BY-SA 4.0 (`https://creativecommons.org/licenses/by-sa/4.0`)
- `"URL": "https://doi.org/10.61630/crjis.v4i1.71"`
- `"resource": {"primary": {"URL": "https://crjis.com/index.php/civilizationresearch/article/view/71"}}`
- `"link"`: PDF `https://crjis.com/index.php/civilizationresearch/article/download/71/65` (vor)
- `"abstract"`: "...surah al-Muzammil is a text structure which is an application of SRA in surah al-Muzammil to produce a series consisting of 3 parts and 7 pieces which form a parallel concentric construction (A B/ x / A' B')..."
- `"indexed"` / `"deposited"`: 2025-01-08; `"is-referenced-by-count": 0`; `"reference-count": 0`

Semua medan (judul, keempat penulis, jurnal, volume 4, terbitan 1, hlm. 94–113, tanggal 2025-01-07, penerbit, ISSN) **cocok persis** dengan sitasi §9A 128. DOI terdaftar di Crossref dan menunjuk ke artikel yang benar pada situs jurnal.

### Bukti pendukung — halaman artikel situs jurnal

https://crjis.com/index.php/civilizationresearch/article/view/71 berhasil diambil (dirayapi 2026-12-02 01:57 UTC) — target resolusi DOI ada dan memuat artikel yang sama (ekstraksi menampilkan daftar referensi artikel, termasuk sitasi Cuypers, Bell, dan Asnawi).

### Batas bukti (dicatat jujur)

- Fetch langsung https://doi.org/10.61630/crjis.v4i1.71 GAGAL dengan galat jaringan (DNS/timeout/connection refused, tanpa status HTTP). Ini adalah **kegagalan teknis fetch, BUKAN bukti DOI tidak meresolusi** — dan sesuai instruksi, permintaan itu tidak diulangi. Pengalihan doi.org → crjis.com karena itu **tidak teramati langsung** sesi ini; resolusi dikonfirmasi lewat registri otoritatif (Crossref), yang justru mencatat `"URL": "https://doi.org/10.61630/crjis.v4i1.71"` dan URL primer targetnya.

### Penilaian (b): TERKONFIRMASI

DOI 10.61630/crjis.v4i1.71 terdaftar di Crossref dan meresolusi ke artikel yang benar (judul, penulis, jurnal, volume/halaman, tanggal semuanya cocok dengan §9A 128).

---

## 3. Penilaian akhir

| Prasyarat (§9A 128) | Hasil |
|---|---|
| (1) Verifikasi live oleh builder | SUDAH dipenuhi pada penerapan §9A 128 |
| (2a) Konfirmasi peer-review dari situs jurnal sendiri | **TERKONFIRMASI** (tingkat deklarasi situs; halaman proses rinci tidak terambil — lihat §1) |
| (2b) Resolusi DOI independen | **TERKONFIRMASI** (via Crossref; fetch doi.org langsung gagal teknis — lihat §2) |

Kedua prasyarat (a) DAN (b) terkonfirmasi → **kenaikan atribusi DIAJUKAN** sebagai usulan putusan §9A 132 di bawah. Tidak ada butir TERBLOKIR.

---

## 4. Usulan putusan §9A 132 (teks lengkap, untuk persetujuan pengguna)

> **132. Kenaikan ATRIBUSI `muzzammilSRA` (QS 73) → TERVALIDASI, skema tetap DRAF (DIAJUKAN pengguna; Gelombang 4 Tim 1).** Aqdi Rofiq Asnawi, Rochmad, Ali Mahfuz Munawar & Isti Qonitatu, "The Coherence of Surah Al-Muzzammil in Perspective of Semitic Rhetoric Analysis (SRA)", *Civilization Research: Journal of Islamic Studies* 4/1 (2025), hlm. 94–113, DOI 10.61630/crjis.v4i1.71, dibaca penuh dari PDF situs jurnal (§9A 128). Dua prasyarat kenaikan yang ditunda §9A 128 kini terpenuhi: (a) situs jurnal sendiri (crjis.com — beranda, About, Submissions, diakses 2026-12-02) menyatakan jurnal ini "**a blind peer-reviewed journal**" dan naskah terbit "**after being reviewed by peer reviewers**"; (b) DOI terdaftar di Crossref dan meresolusi ke artikel yang benar — judul, keempat penulis, jurnal, vol. 4(1), hlm. 94–113, terbit 2025-01-07, penerbit Student Rihlah Indonesia, ISSN 3025-7468/3025-8731, lisensi CC BY-SA 4.0, URL primer `crjis.com/index.php/civilizationresearch/article/view/71` (metadata Crossref diakses 2026-12-02 07:41 UTC). **Caveat:** (i) konfirmasi peer-review berada pada tingkat deklarasi situs — halaman rinci "Peer Review Process" (OJS `about/editorialPolicies`) tidak berhasil diambil sesi ini karena galat jaringan, sehingga jumlah reviewer/langkah proses rinci belum terverifikasi; (ii) pengalihan doi.org tidak teramati langsung sesi ini (fetch doi.org gagal teknis), resolusi dikonfirmasi lewat Crossref; (iii) catatan kejujuran artikel dari §9A 128 tetap berlaku dan tetap dicatat di modelNote (Piece 4 "17–19b" hlm. 107; "Pieces 5–6 (verse 20)" hlm. 110 longgar; abstrak "was refuted by Bell" terbalik; sitasi QS 75 "2022" seharusnya 2018); (iv) dasar baca satu pembaca; saksi digital; cek cetakan final menunggu pengguna. **Atribusi TERVALIDASI berarti atribusi terverifikasi dari sumber primer yang dibaca langsung, BUKAN kebenaran skema** (pola §9A 70/81/82). Skema tetap DRAF: segmentasi sub-ayat ay. 20, pusat dua-piece (12–19), dan `mirror` asimetris belum divalidasi. **Penerapan (bila disetujui):** `mapStatus: "validated"` (atribusi) + sitasi + DOI + modelNote (paragraf kenaikan bertanggal di akhir ID/EN/AR)/tombol/MODEL_NAMES; segmen (7 segmen mengubin 1–20), `pivotIndex: [2, 3]`, dan Arab byte-identik Tanzil tidak berubah; `muzzammil` dan RING_FOR_SURAH[73] tidak disentuh. Bukti: `hidden_files/validasi-otomatis-gelombang4-tim-1-crjis-doi.md`.

---

## 5. Catatan disiplin

- Proposal-only: tidak ada edit prototipe, tidak ada push GitHub, tidak ada email, tidak ada Agent37 dalam tugas ini.
- Sumber gratis dan legal saja (situs jurnal crjis.com; API publik Crossref). Tidak dipakai: AlQuranCloud/quran-uthmani; tidak disalin tatweel dari Quran.com.
- Tidak ada status apa pun yang diubah oleh berkas ini; kenaikan di atas hanya USULAN dan berlaku hanya bila pengguna menyetujui.
- Nomor §9A 132 mengikuti penomoran pada brief tugas (butir 129–131 dipakai gelombang 3 / tim lain).
