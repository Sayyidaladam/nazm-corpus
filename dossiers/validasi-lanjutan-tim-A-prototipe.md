# Catatan kerja — Tim A (prototipe & verifikasi), putaran lanjutan validasi geometri

**Tanggal:** 2026-12-01 · **Butir:** 1, 2, 11, 12, 13 · **Prototipe:** `prototipe-geometri-al-qur-an`
**Cermin kerja (baca-saja):** `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html`
(3.166.625 byte, diubah 2026-12-02 00:24; hero 117 model)
**Audit live yang dipakai:** `audits/latest/` = 2026-12-02T00-24-33Z (desktop 1440 + mobile 390 + fullpage,
`document-text.txt`, `report.json`) — tangkapan live pasca-perbaikan layout 13:30/13:38 PST.

**BATASAN ALAT (dinyatakan eksplisit):** namespace `artifact` yang termuat di tingkat subagen ini hanya berisi
`restore`/`share`/`unshare` — **`artifact.edit` dan `artifact.inspect` TIDAK tersedia** (sama seperti
ronde-ronde sebelumnya; lih. `payload-prototipe-gharnathi-draf-2026-12-01.md` §6.6). Karena itu:
- **Tidak ada satu pun edit diterapkan ke prototipe live oleh Tim A.** `index.html` cermin TIDAK diedit langsung
  (sesuai larangan + `AGENTS.md` ruang ts-spaces).
- Butir 1, 12, 13 = verifikasi atas keadaan live (lewat cermin + teks audit live). Butir 11 = perbaikan berkas
  dossier (bukan prototipe) — DITERAPKAN langsung + terverifikasi. Butir 2 = payload siap-terap + uji-terap penuh
  pada salinan scratch (`/tmp/timA/index-test.html`, ephemeral) — penerapan live menunggu koordinator/parent
  dengan `artifact.edit`.
- Semua hitungan "sebelum/sesudah" di bawah ini adalah (a) keadaan cermin/audit live vs (b) salinan uji-terap.

---

## Butir 1 — QS 109/111: label "PARALEL"→"CERMIN" + notasi QS 111 — SUDAH MENDARAT (terverifikasi)

**Status: TERSELESAIKAN — tidak ada edit yang kurang; tidak ada payload.** Perbaikan yang dulu QUEUED via
`send_input` ternyata SUDAH mendarat di live (klaim `hidden_files/koreksi-gemini-109-111.md` — "SELESAI,
terverifikasi SUCCEEDED, handoff builder 2026-12-01 10:38 PST" — TERKONFIRMASI dari dua sisi independen).

**Bukti live (teks audit live 2026-12-02 00:24Z, `document-text.txt`):**
- `CERMIN AB/B′A′` QS 109 muncul 1×; `Paralel AB/B′A′` 0×; `ABC/CB` 0×; `ABC/B` 4×.
- Ringkasan gelombang Minggu 6 di teks live: "Al-Kafirun (109) CERMIN AB/B′A′ — cermin genap, tanpa pusat;
  … Al-Lahab (111) cincin ABC/B′A′, pusat ay. 3".

**Bukti cermin (programatik):**
- Tombol: `kafirun` = "Al-Kafirun (109) — cermin Heavenly Order (DRAF)"; `masad` =
  "Al-Lahab (111) — cincin ABC/B′A′, pusat ay. 3 (DRAF)".
- Judul `kafirun` ID/EN/AR: "Struktur cermin / Mirror structure / بنية مرآتية — … cermin genap tanpa poros /
  even mirror without a centre / مرآة زوجية بلا مركز (DRAF)".
- Judul `masad` ID/EN/AR: "… ABC/B′A′ — A 1 / B 2 / C 3 / B′ 4 / A′ 5, pusat api yang bergejolak (DRAF)".
- `modelNote` `kafirun` ID/EN memuat koreksi terminologi 2026-12-01 ("label lama 'paralel' salah — paralel adalah
  dua panel dengan urutan sama (AB // A′B′, seperti QS 107) …") + catatan kejujuran A↔A′ lemah; AR memuat
  padanannya. `modelNote` `masad` ID/EN/AR memuat "ABC/B′A′ — A 1 / B 2 / C 3 / B′ 4 / A′ 5" + koreksi label
  HO "in Hell".
- `ABC/CB` 0× di seluruh berkas (dulu 18 kemunculan, per dossier koreksi). `pivotIndex` tidak berubah
  (kafirun −1, masad 2). Segmen tidak berubah.
- Sisa kemunculan "paralel/PARALEL" (19 + 12) semuanya milik surah lain (QS 107, 114, 93, 97, 98, 96, 77, 84,
  dst.) + penyebutan label lama di dalam catatan koreksi `kafirun` sendiri — tidak ada yang melekat pada QS 109
  sebagai label model.
- MODEL_NAMES: `kafirun:"Al-Kafirun (109) — cermin Heavenly Order (DRAF)"`.

**Catatan provenance:** tidak ditemukan entri §9A yang mencatat koreksi ini sebagai keputusan pengguna; dossier
koreksi hanya mencatat "Keputusan: koreksi DITERIMA" tanpa stempel DISETUJUI. Diusulkan dicatat sebagai §9A butir
65 (catatan penerapan faktual, BUKAN klaim DISETUJUI) — lihat § "Usulan §9A" di bawah.

## Butir 2 — 14 butir non-tautan Lapisan 6 — INVENTARIS LENGKAP; 12 SIAP TERAP; 2 SUDAH BERTANDA

**Status: PAYLOAD SIAP — uji-terap lolos penuh; penerapan live MENUNGGU `artifact.edit` (parent/koordinator).**

**Inventaris (kartu Lapisan 6, 127 butir `<li>` per bahasa; indeks 0–126):**

| idx | Butir | Sudah bertanda? |
|---|---|---|
| 0 | Sifat karya | BELUM → payload |
| 1 | Pernyataan tujuan pengarang (Muqaddimah hlm. 180; memuat kutipan primer panjang) | BELUM → payload |
| 2 | Bab QS 1 al-Fatihah (hlm. 186–188; memuat kutipan primer) | BELUM → payload |
| 13 | Perpanjangan rantai penuh (pengantar) | **SUDAH** (ID/EN/AR) |
| 14 | Judul Blok A — QS 11–25 | BELUM → payload |
| 29 | Judul Blok B — QS 26–40 | BELUM → payload |
| 45 | Judul Blok C — QS 41–54 | BELUM → payload |
| 60 | Judul Blok D — QS 55–77 | BELUM → payload |
| 84 | Judul Blok E — QS 78–114 | BELUM → payload |
| 122 | Temuan blok (a)–(d) — termasuk (d) "Rangkuman penutup mushaf" | **SUDAH** (ID/EN/AR) |
| 123 | Daftar bab lengkap kitab (116 entri) | BELUM → payload |
| 124 | Catatan anomali nomor ayat (38 selisih) | BELUM → payload |
| 125 | Kesenjangan yang tersisa (8 butir) | BELUM → payload |
| 126 | Yang tetap DRAF | BELUM → payload |

- Fase 3 (§2 payload Gharnathi, 339 ringkasan tautan) SUDAH mendarat: penanda ID 230×, EN 115×, AR 115× di
  cermin (113 tautan × situs + idx 13 + idx 122: ID 113×2+2+2=230; EN/AR 113+1+1=115 — cocok persis).
- Verifikasi kesamaan situs ID: teks statis `<ul>` == kamus I18N `id` untuk ke-14 butir (setelah unescape);
  ke-12 butir payload tidak mengandung `"` maupun backslash, jadi bentuk raw statis = bentuk raw kamus.
- Penempatan penanda: akhir butir, sesudah titik terakhir (atau sesudah `</b>` untuk judul blok A–E yang
  tidak bertitik). Kutipan primer di butir 1–2 dan fragmen ayat (mis. `«وإياك نستعين»` di akhir butir 2)
  TIDAK disentuh. Header `TERVALIDASI (atribusi)` butir 1–2 tidak diubah (seperti Fase 3).
- **Payload:** `hidden_files/payload-prototipe-timA-butir2-2026-12-01.md` (445 baris; 12 butir × 3 bahasa,
  OLD/NEW lengkap + §4 hitungan + §5 rencana verifikasi).

**Uji-terap (salinan `/tmp/timA/index-test.html`, ephemeral):**
- 48/48 penggantian cocok (ID 24 = 12 butir × 2 situs; EN 12; AR 12); tiap jangkar LAMA unik di situsnya
  (ID 2×, EN/AR 1×).
- Penanda sesudah: ID 230→254, EN 115→127, AR 115→127.
- Kutipan primer hash-identik: 2392 span `«…»`, SHA-256 `d45782ed…` sebelum = sesudah.
- `pivotIndex:` 73→73; hero `117 model` 10→10; di luar wilayah `lay6` identik byte-per-byte.
- `node --check` atas blok `<script>` (1 blok, 2.509.906 karakter): LOLOS.
- Ke-14 butir non-tautan bertanda di salinan uji-terap (12 baru + 13/122 yang sudah ada).

## Butir 11 — Tabel jangkar Arab B-04 — DITERAPKAN KE BERKAS + TERVERIFIKASI 24/24

**Status: TERSELESAIKAN (perbaikan berkas `hidden_files/penutup-geometri-sisa.md`; prototipe TIDAK disentuh).**

**Temuan (pemeriksaan programatik penuh ke-24 entri vs berkas Tanzil v1.1 terverifikasi SHA-256
`4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`):**
- **22 dari 24 entri menyimpang — semuanya satu pola yang sama:** urutan harakat-lalu-syaddah
  (U+064E/U+064F/U+0650 sebelum U+0651), sedangkan Tanzil memakai syaddah-lalu-harakat (U+0651 sebelum harakat).
  Perbedaan murni urutan diakritik, tak terlihat visual; panjang karakter sama. Pola kegagalan yang sama
  seperti yang pernah dicatat dossier 2:101-105 (88 posisi, teks draf dari sumber web).
- **2:178** juga memuat satu dagger-alif (U+0670) ekstra sesudah ٱلْقَتْلَىٰ yang tidak ada di Tanzil
  (357 → 356 karakter — satu-satunya perubahan panjang).
- 2 entri sudah benar sejak awal: 2:1 (konvensi: الٓمٓ saja, tanpa basmalah) dan 2:152.
- Daftar 22 yang diperbaiki: 2:20, 2:21, 2:39, 2:40, 2:103, 2:104, 2:141, 2:142, 2:143, 2:147, 2:148,
  2:153, 2:177, 2:178, 2:242, 2:243, 2:253, 2:254, 2:283, 2:284, 2:285, 2:286.
- **Koreksi terhadap singkat butir ini:** singkat tugas menyebut "8 ayat jangkar" — hitungan itu ternyata
  kurang; pemeriksaan penuh menemukan 22. Semua 22 diperbaiki (bukan hanya 8), karena aturan lab menuntut
  byte-identik Tanzil untuk seluruh teks Arab; membiarkan 14 sisanya menyimpang akan mempertahankan kesalahan
  yang sama polanya. Tidak ada ayat yang ditambah/dikurangi di luar ke-22 itu.
- Konvensi yang didokumentasikan tetap dipertahankan: 2:1 tanpa basmalah; penanda rub' ۞ di awal baris Tanzil
  (2:142, 2:177, 2:243, 2:253, 2:283) dihilangkan dari jangkar.

**Perbaikan:** ke-22 entri diganti secara programatis dengan byte persis Tanzil (bukan diketik ulang).
Diff vs pra-perbaikan: hanya 14 baris tabel yang berubah (baris berisi 2 entri), tidak ada baris non-Arab yang
berubah. Salinan pra-perbaikan: `/tmp/timA/penutup-geometri-sisa-pre-B04-fix.md` (ephemeral).
Catatan koreksi bertanggal ditambahkan sesudah baris "Status B-04:" di berkas yang sama.

**Verifikasi sesudah perbaikan: 24/24 entri byte-identik Tanzil** (dengan dua konvensi di atas).

**Blok P-09 TIDAK disentuh — dan terbukti tidak perlu disentuh:** segmen `ar` model `baqarahFarrin2010`
di prototipe = 9/9 byte-identik Tanzil (2:1, 2:21, 2:40, 2:104, 2:142, 2:153, 2:178, 2:254, 2:285 —
dengan konvensi basmalah/rub' yang sama). Satu-satunya kemunculan urutan harakat-lalu-syaddah di blok itu
adalah di dalam label tema Arab "الربا والدَّين" (teks lab, bukan kutipan ayat) — bukan ayat, tidak disentuh.

**Catatan samping (TIDAK disentuh — ranah korpus utama/main chat):** string urutan-lama yang sama
(mis. كُلَّمَآ pada 2:20) juga muncul di `dossier-al-baqarah-2-16-20.md` dan
`dossier-teks-terjemahan-qs-2-16-20.md`. Flag B-04 soal dossier 2:16-20 (tatweel 2:20) tetap berlaku.

## Butir 12 — Rentang per segmen skema kasar QS 69 & QS 74 — TERVERIFIKASI COCOK, tanpa koreksi

**Status: TERSELESAIKAN — tidak ada rentang yang salah; tidak ada edit.**

**Live (cermin, kunci `haqqah` / `muddaththir`):**
- QS 69 `haqqah` — 4 segmen: E (Judul) 69:1–3; A 69:4–12; D (B, pusat) 69:13–37; A (A′) 69:38–52.
  Mengubin penuh 1–52 tanpa celah/tumpang tindih; `pivotIndex: 2` (segmen 13–37). Judul ID:
  "… judul 1–3 + badan ABA′ 4–12 / 13–37 / 38–52 (DRAF)".
- QS 74 `muddaththir` — 3 segmen: A 74:1–30; D (X, pusat) 74:31; A (A′) 74:32–56. Mengubin penuh 1–56;
  `pivotIndex: 1`. Judul ID: "… AXA′ — A 1–30 / X 31 / A′ 32–56 (DRAF)".

**Verifikasi ulang dari primer (dibaca kembali ronde ini):**
- `hidden_files/cuypers-69-primer.md`: struktur penuh = Passage 1 judul 1–3 + Passage 2 ABA′ 4–12 / 13–37 /
  38–52 (cakupan 52 ayat; §3.1–3.4 TERVALIDASI). Catatan penting primer: JANGAN tulis surah terbagi langsung
  1–12 / 13–37 / 38–52 — 1–3 adalah passage judul tersendiri, Bagian 1 retorika adalah 4–12. Model live
  sudah benar dalam hal ini (segmen E 1–3 terpisah sebagai Judul).
- `hidden_files/cuypers-74-primer.md`: AXA′ tiga bagian, pusat ay. 31 — A 1–30 / X 31 / A′ 32–56 (cakupan
  56 ayat; kutipan Prancis hlm. 3). Model live cocok persis.
- `hidden_files/dossier-geometri-cuypers-69-85-74.md` §5: tabel yang sama (69: judul 1–3 + ABA′; 74: AXA′).
- Konsisten dengan §9A butir 64 (koreksi faktual inventaris-C §15) dan butir 54 (label "inti ganda" dipensiunkan).

## Butir 13 — Cek visual live (desktop 1440 + mobile 390, 3 bahasa) — LAPORAN TEMUAN SAJA

**Status: DILAPORKAN — tidak ada perbaikan diam-diam (sesuai tugas).**

**Dasar:** audit live 2026-12-02 00:24Z (`report.json` + `screenshot.png` + `screenshot-mobile.png` +
`screenshot-full.png` 1440×39471) + inspeksi visual atas screenshot-screenshot itu + pemindaian programatik
pita kosong pada fullpage. **Keterbatasan:** audit berjalan dalam bahasa ID (default); EN/AR belum diperiksa
visual ronde ini — butuh `artifact.inspect` segar dengan ganti bahasa (tidak tersedia di tingkat ini).

**Temuan:**

1. **Desktop — 10× `text_truncated` menurut mesin audit (Peta Pikiran + Peta Konsep, y 2390–3820),**
   **TETAPI tidak terlihat terpotong pada screenshot yang sama.** Rinci: 6 label simpul Peta Pikiran
   (Islahi 119px; "7 kelompok & ʿamud TERVALIDASI" 61px; Tanasuq 83px; "kaitan antar-surah — 114 surah
   berurutan" 114px; Marasid 91px; "bingkai awal ↔ akhir surah" 18px) + 4 butir Peta Konsep (header
   "Kelompok Appendix C · QS 50–56" 108px; simpul Qaf 3 baris 12–45px). Inspeksi visual crop y 2300–3950:
   semua teks tampil utuh di dalam kotaknya; simpul Qaf menampilkan 3 baris penuh ("Allah lebih dekat dari
   urat / leher — pencatatan, / kematian & pengadilan"). **Dugaan:** artefak pengukuran teks SVG (teks diukur
   terhadap kotak jangkarnya sementara render penuh karena SVG tidak memotong). **Usulan:** ukur ulang
   `getComputedTextLength` vs lebar simpul pada build live; bila nyata, lebarkan simpul Peta Pikiran ±120px
   atau persingkat 3 label; JANGAN perbaiki buta berdasarkan angka audit saja.
2. **Mobile 390 — audit LULUS** (overflow 0px, 0 clipped, 0 horizontal scroller, 0 kontrol tak terjangkau).
   **Namun visual:** paragraf pembuka hero memakai `text-align: justify` sehingga pada lebar 390px muncul
   celah antar-kata yang besar ("rivers", mis. "Dua   cara   melihat   Al-Qur'an   sebagai"). **Usulan:**
   rata-kiri paragraf hero pada mobile (≤600px) — perbaikan CSS kecil, satu tempat.
3. **Ruang kosong: TIDAK ADA pita kosong ≥200px di seluruh halaman** (pemindaian programatik fullpage
   39.471px: pita datar terbesar 120px di y 2240–2360 — spasi antar-bagian yang normal; berikutnya 80px).
   Celah raksasa Bagian 3 (perbaikan 13:30 PST) terkonfirmasi tertutup pada screenshot: kartu Lapisan 6
   penuh, kartu 19↔42 berdampingan dengan Biqa'i.
4. **Tidak ada teks tumpang tindih yang terlihat** pada wilayah yang disampel (hero desktop, Peta Pikiran,
   Peta Konsep, kartu Lapisan 6, tabel validasi Bagian 4). `text_issues: 0`, `console_errors: 0` pada audit.
5. **Dua butir lama yang dulu belum terkonfirmasi — kini TERJAWAB dari audit pasca-perbaikan ini:**
   - "Dangling '1' sesudah simpul Al-Fatihah di Peta Konsep": **TIDAK ADA** — baris bawah Peta Konsep
     (Al-Falaq 113, An-Nas 114, Al-Fatihah 1) tampil bersih; teks "1" pada snapshot aria adalah lencana nomor
     bagian "① Komposisi Cincin" di bawahnya, bukan karakter nyasar.
   - "Hero justified → left-align": hero desktop memakai justify dan tampil rapi pada 1440px; masalahnya
     hanya di mobile (butir 2 di atas). Keputusan rata-kiri vs justify tetap di tangan pengguna/parent.

---

## Usulan §9A (penomoran lanjut dari 65 — untuk parent; TANPA klaim DISETUJUI)

Tidak ada butir ronde ini yang membawa putusan pengguna baru, jadi tidak ada entri §9A yang ditulis dengan
stempel DISETUJUI oleh Tim A. Bila parent mencatat hasil ronde ini ke §9A, usulan redaksi:

- **65. Koreksi label QS 109/111 (CERMIN + ABC/B′A′) — TERKONFIRMASI mendarat di live.** (Catatan penerapan
  faktual, bukan putusan baru.) Bukti: teks audit live 2026-12-02 00:24Z + cermin; "ABC/CB" 0×; `pivotIndex`
  tidak berubah; kedua model tetap DRAF. Catatan: koreksi ini belum pernah tercatat di §9A sebelumnya.
- **66. Penandaan DRAF 12 butir non-tautan Lapisan 6 — PAYLOAD SIAP, penerapan live menunggu `artifact.edit`.**
  (Bukan putusan ambang; mengikuti pola Fase 3 yang sudah berlaku.) Bukti: payload Tim A butir 2 + uji-terap
  48/48, `node --check` lolos, kutipan hash-identik.
- **67. Koreksi tabel jangkar Arab B-04 — DITERAPKAN ke berkas 2026-12-01.** 22 entri diperbaiki ke byte
  Tanzil (pola urutan syaddah/harakat) + dagger-alif ekstra 2:178 dihapus; verifikasi 24/24. Bukan kenaikan
  status; blok P-09 tidak disentuh (9/9 sudah byte-identik Tanzil).
- **68. Rentang segmen QS 69/74 — DIVERIFIKASI COCOK, tanpa perubahan.** (1–3/4–12/13–37/38–52;
  1–30/31/32–56 — cocok dengan primer Cuypers yang dibaca ulang.)
- **69. Audit visual 2026-12-02 00:24Z — DILAPORKAN.** 10 flag truncasi mesin vs visual utuh (butuh ukur
  ulang); mobile lulus audit tapi hero justify bergaris-sungai; tidak ada pita kosong ≥200px; "dangling 1"
  terjawab (lencana bagian ①). Tindak lanjut visual (rata-kiri hero mobile; ukur ulang SVG Peta Pikiran)
  diserahkan sebagai pekerjaan perbaikan, bukan putusan validasi.

## Hal yang TIDAK dilakukan (sesuai disiplin)

- Tidak ada push GitHub; tidak ada email; tidak ada percobaan Agent37; tidak ada perubahan ambang §9;
  tidak ada kenaikan status; tidak ada sentuhan ke dossier Ali 'Imran / korpus utama (main chat);
  tidak ada pengisian heading Marasid yang kosong; tidak ada kutipan istinbat Shurbaji sebagai Suyuti;
  tidak ada pemakaian AlQuranCloud/quran-uthmani atau penyalinan tatweel dari Quran.com.
