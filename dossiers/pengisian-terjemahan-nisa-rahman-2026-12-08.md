# Pengisian Terjemahan nisaIslahi + rahmanIslahi — 2026-12-08

**Tanggal:** 2026-12-08. **Status:** SELESAI DIVERIFIKASI (keyakinan probable — lihat §5.3).
**Cakupan:** (a) isi `trans` ID + EN untuk 34 segmen terakhir yang masih kosong by-design (nisaIslahi QS 4: 31 segmen, 176 ayat; rahmanIslahi QS 55: 3 segmen, 78 ayat — total 254 ayat); (b) dalam run yang sama, mutakhirkan `modelNote` kedua model (pelajaran run taubah/ankabut: jangan tinggalkan klausa KOSONG). Bukan riset baru, bukan putusan validasi baru. Pilihan pengguna 2026-12-08 16:27 PST, urutan pertama dari tiga. Tanpa push GitHub, email, ILL/PTIQ, portal geometryqu, main chat.
**Prototipe:** `prototipe-geometri-al-qur-an` (edit hanya via `artifact.edit`).

## 1. Metode pengisian terjemahan (mengikuti Gelombang 10)

- **Sumber ID:** `hidden_files/terjemahan-kemenag2019-per-ayat.txt` (Kemenag 2019, SHA-256 `a580c35ae819…643f7a`, 6.236 baris).
- **Sumber EN:** `hidden_files/terjemahan-saheeh-per-ayat.txt` (Tanzil `en.sahih`, SHA-256 `84ba3ca60542…41a8f0`, 6.236 baris).
- Kedua berkas adalah baris per ayat dalam urutan mushaf (tanpa kunci ayat); offset dihitung dari Tanzil lokal (`hidden_files/tanzil/quran-uthmani-txt2.txt`, 114 surah, 6.236 ayat): QS 4 mulai baris data 549, QS 55 mulai baris data 4957 (offset 0-based; diverifikasi silang dengan nomor baris inspeksi §5).
- **Format field `trans` (persis Gelombang 10):** `trans:{ id:"“<ID gabung>” (X–Y)", en:"“<EN gabung>” (X–Y)", ar:"" }` — ayat-ayat tiap segmen digabung dengan satu spasi; sufiks rentang memakai en dash `(X–Y)`, segmen satu ayat memakai `(X)`; `"` di dalam teks di-Escape menjadi `\"` (konvensi live; EN QS 4: 25 baris mengandung `"`; ID: 0); `ar` tetap `""` (teks Arab ayat sudah ada di field `ar` segmen, dari Tanzil — jangan diubah).
- **Generator:** `hidden_files/gen-terjemahan-nisa-rahman-2026-12-08.py` (tersimpan; dapat dijalankan ulang).
- **Payload:** `hidden_files/payload-terjemahan-nisaIslahi-2026-12-08.txt` (140.455 byte di disk) dan `hidden_files/payload-terjemahan-rahmanIslahi-2026-12-08.txt` (21.429 byte di disk).

## 2. Verifikasi pra-edit (programatik, sebelum edit live)

- **Validasi metode — rekonstruksi 5 segmen live Gelombang 10 cocok byte-exact (5/5, 0 beda):** maidahIslahi S1 (5:1–5), S2 (5:6–7), S3 (5:8–11); zukhrufIslahi S1 (43:1–8); baqarahIslahi S1 (2:1–39). Metode terbukti mereproduksi isi live persis.
- **Tiling dari field `ref` blok live:** nisaIslahi 31 segmen (4:1–6 … 4:176) menutup **176/176 ayat QS 4** tanpa celah/tumpang-tindih; rahmanIslahi 3 segmen (55:1–30, 55:31–45, 55:46–78) menutup **78/78 ayat QS 55**. Total **254 ayat / 34 segmen**.
- **Karakter bermasalah:** 0 karakter kontrol / U+2028 / U+2029 / backslash / spasi akhir di QS 4 + QS 55 (kedua bahasa). EN QS 4: 25 baris mengandung `"` (di-escape); ID QS 4, ID/EN QS 55: 0.
- **Diff payload vs blok lama:** nisaIslahi 32 baris berubah (31 baris `trans` + 1 baris `modelNote`); rahmanIslahi 4 baris berubah (3 + 1). Tidak ada baris lain.

## 3. Edit — pengisian terjemahan + modelNote (builder artefak, SUCCEEDED)

- Satu `artifact.edit`: ganti byte-exact blok `nisaIslahi` dan `rahmanIslahi` dengan kedua payload.
- Verifikasi builder: kedua blok live byte-identik dengan payload (cmp exit 0); diff terhadap blok lama tepat 32 baris (nisaIslahi) dan 4 baris (rahmanIslahi), semuanya baris trans + 1 baris modelNote per model; `node --check` atas skrip inline lolos; **trans terisi 34/34**; modelNote berbunyi TERISI/FILLED/مملوءة; klausa KOSONG/EMPTY/فارغة 0× di kedua model; **trans kosong global 0×** — sesudah run ini tidak ada lagi trans kosong di prototipe; hero tetap **204**.
- Card: `web-artifact-build-completed-e045e2e1-64c7-4df9-8567-ec795ea35f98`.

### 3.1 modelNote — klausa yang diganti (dalam run yang sama)

- **Klausa KOSONG → TERISI** (ID/EN/AR, per model):
  - ID nisaIslahi: "TERJEMAHAN: TERISI — terjemahan ID (Kemenag 2019) dan EN (Saheeh International / Tanzil en.sahih) sudah terisi verbatim untuk seluruh 31 segmen, 2026-12-08." (rahmanIslahi: "seluruh 3 segmen".)
  - EN: "TRANSLATION: FILLED — the ID (Kemenag 2019) and EN (Saheeh International / Tanzil en.sahih) translations are filled verbatim for all 31 segments (QS 4) / 3 segments (QS 55), 2026-12-08."
  - AR: "الترجمة: مملوءة — ترجمتا ID (Kemenag 2019) وEN (Saheeh International / Tanzil en.sahih) مملوءتان حرفيًا لجميع الأقسام الواحد والثلاثين (السورة 4) / الثلاثة (السورة 55)، 2026-12-08."
- **Kalimat tombol pemilih** (kedaluwarsa di kedua model — "Lapisan data saja; tombol pemilih = perbaikan terpisah (§9A 142)") dimutakhirkan: "TOMBOL PEMILIH: tombol + kunci i18n `btnNisaIslahi` / `btnRahmanIslahi` ditambahkan pada perbaikan pemilih Gelombang 11 (E2); cacat §9A 142 tidak terulang." (EN/AR padanannya.) Kunci `btnNisaIslahi` / `btnRahmanIslahi` terverifikasi ada di live (4× masing-masing) sebelum edit.
- **Koreksi terhadap brief (penting):** brief menyebut jangkar klausa KOSONG didahului "RING_FOR_SURAH[4]" (nisaIslahi) dan "RING_FOR_SURAH[55]" (rahmanIslahi) — **tidak akurat**: modelNote nisaIslahi TIDAK memuat "RING_FOR_SURAH[4]" sama sekali, dan pada rahmanIslahi frasa itu jauh dari klausa (mendahului catatan hubungan, bukan klausa). Metode yang dipakai: penggantian klausa eksak dalam lingkup blok model yang diekstrak, dengan asersi tiap string lama tepat 1× dalam blok. Tidak ada model lain yang tersentuh.

## 4. Standar

- Kalimat bertanggal 2026-12-08 ditambahkan ke catatan "Pengisian terjemahan taubahIslahi + ankabutIslahi" (standar-korpus.md), sesudah kalimat audit: pengisian 34 segmen / 254 ayat, modelNote dimutakhirkan dalam run yang sama, trans kosong 0×, angka tetap 204/139/63/2. Bukan butir §9A baru; butir §9A mana pun tidak diubah. Menunggu parent verifikasi + push ke GitHub — bukan bagian run ini.

## 5. Verifikasi independen (inspeksi `d7c2559f`, `repair_authorized: false`)

### 5.1 Hasil — LOLOS (probable)

- **(1) Terisi penuh:** nisaIslahi 31/31 segmen dan rahmanIslahi 3/3 segmen memiliki `trans.id` + `trans.en` non-kosong — dibaca langsung dari sumber `index.html` (~baris 3690 dan ~5200).
- **(2) Spot-check verbatim 8/8 lolos** terhadap berkas acuan: nisa S1 ID 4:1–4:6 (Kemenag baris 549–554) + EN (Saheeh baris 507–512); nisa S31 ID 4:176 (Kemenag baris 724) + EN (Saheeh baris 682); rahman S1 ID 55:1 (baris 4957) & 55:30 (baris 4986) + EN 55:1 (baris 4915) & 55:30 (baris 4944); rahman S3 ID 55:46 (baris 5002) & 55:78 (baris 5034) + EN 55:46 (baris 4960) & 55:78 (baris 4992). Penyambungan antar-ayat satu spasi, dibungkus “…” + akhiran ` (ref)`.
- **(3) modelNote TERISI** di kedua model, tiga bahasa, tanpa KOSONG/EMPTY/فارغة (dikutip verbatim di laporan inspeksi).
- **(4) Model lain tidak berubah** (sapuan sampel): maidah (Cuypers) utuh; modelNote an'amIslahi, hajjIslahi, qamarIslahi masih berwording Gelombang 10; model rahman (Farrin) utuh; segmen anfalIslahi terisi; daftar tombol render memuat 'An-Nisa' (4) — sekuensial Islahi, 31 bagian' dan 'Ar-Rahman (55) — sekuensial Islahi, 3 bagian'.
- **(5) Hero 204 terkonfirmasi verbatim** dari render audit terbaru 2026-12-09T01:12:43Z (nav 200, overflow mobile 0 px); rantai hero memuat Gelombang 11 ('hijau 137 → 139, DRAF tetap 63, hero 202 → 204 model').
- **Build terbitan sinkron:** `.space-build/index.html` identik dengan sumber pada offset nisaIslahi (12.852 baris vs 12.851 sumber).
- **Tidak ada yang perlu diperbaiki** (rekomendasi inspektor: hanya tindak lanjut opsional, lihat §6).

### 5.2 Batas bukti

- **Lencana ringkasan Bagian 4 (139/204 · 2 SEBAGIAN · 63 DRAF) tetap tidak teramati langsung** — kegagalan ke-5 (Gelombang 11, Gelombang 12, e7ae75ba, 50fe9f11, d7c2559f). Penyebab struktural: document-text audit terpotong di Lapisan 6 Bagian 3 sebelum mencapai Bagian 4. Angka didukung deduktif (`renderValSummary` menghitung live dari `mapStatus` yang tidak berubah oleh run ini + teks hero Gelombang 11/12) — status probable, bukan confirmed. Utang tangkapan untuk agen berkemampuan browser (navigasi langsung ke jangkar #validasi).
- **Ayat-ayat tengah hanya diperiksa non-kekosongan, bukan verbatim penuh** (rahman S1 55:2–29, S3 55:47–77, nisa S2–S30). Basis keverbatimannya: konstruksi deterministik dari berkas acuan oleh generator yang sama dengan yang mereproduksi 5 segmen live byte-exact (§2) + spot-check 8/8 (§5.1). Sapuan verbatim penuh atas ayat tengah disarankan inspektor untuk gelombang berikutnya.

## 6. Temuan / observasi terbuka

1. **Kalimat tombol pemilih lama masih 44× secara global.** "Lapisan data saja; tombol pemilih = perbaikan terpisah (§9A 142)" (ID) muncul 44× di live (EN padanannya juga 44×) — backlog modelNote Gelombang 10-era lainnya. Run ini hanya memperbaiki 2 model dalam lingkup; 42 model lainnya di luar lingkup dan tidak disentuh. Calon batch kecil berikutnya (bukan putusan validasi).
2. **Teks literal Bagian 4 belum tertangkap langsung** (lihat §5.2) — utang struktural yang sama sejak Gelombang 11.
3. **Sapuan verbatim penuh ayat tengah** (lihat §5.2) — tindak lanjut gelombang berikutnya.
4. **Keterbatasan inspeksi:** blok sumber taubahIslahi/ankabutIslahi tidak berhasil dilokasikan lewat probing offset dalam inspeksi ini (urutan berkas bukan urutan surah — peringatan audit Gelombang 12); keutuhan isinya tidak diperiksa langsung di sini, hanya tombol pemilihnya yang merender benar. Pengisian keduanya sudah terverifikasi penuh pada run sebelumnya; bukan temuan baru.

## 7. Berkas yang ditulis / diubah run ini

- `hidden_files/gen-terjemahan-nisa-rahman-2026-12-08.py` — generator + validasi (baru).
- `hidden_files/payload-terjemahan-nisaIslahi-2026-12-08.txt` — blok baru nisaIslahi (baru).
- `hidden_files/payload-terjemahan-rahmanIslahi-2026-12-08.txt` — blok baru rahmanIslahi (baru).
- `hidden_files/pengisian-terjemahan-nisa-rahman-2026-12-08.md` — laporan ini (baru).
- `standar-korpus.md` — kalimat bertanggal 2026-12-08 pada catatan pengisian terjemahan (diubah; belum didorong ke GitHub).
- Prototipe `prototipe-geometri-al-qur-an` — 1 build edit (pengisian terjemahan + modelNote).
- **Tidak diubah:** model lain, status, rentang, hero, portal geometryqu, main chat.

## 8. Angka akhir

- Hero **204 model** (tidak berubah); hijau **139** (50 `validated` + 89 `validatedAttr`); **SEBAGIAN 2** (Nur 6/8, Mu'minun 5/8); **DRAF 63**; L1 **43 pasangan** (tidak berubah oleh run ini); RING_FOR_SURAH 76 kunci (tidak berubah).
- Terjemahan terisi run ini: **34 segmen, 254 ayat** (QS 4: 176 ayat; QS 55: 78 ayat). Segmen dengan `trans` kosong di prototipe: **0** (sebelum run ini 34; total segmen terisi kini 1.248 — 1.214 + 34).
