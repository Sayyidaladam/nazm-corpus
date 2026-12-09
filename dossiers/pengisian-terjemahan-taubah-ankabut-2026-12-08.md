# Pengisian Terjemahan taubahIslahi + ankabutIslahi & Berita Hero Gelombang 12 — 2026-12-08

**Tanggal:** 2026-12-08. **Status:** SELESAI DIVERIFIKASI, dengan 1 temuan terbuka (modelNote kedaluwarsa — lihat §7.1, belum diperbaiki karena belum ada otorisasi perbaikan).
**Cakupan:** (a) isi `trans` ID + EN untuk 34 segmen dua model Islahi Gelombang 11 yang terjemahannya masih KOSONG by design; (b) [tugas tambahan, putusan pengguna 2026-12-08 15:38 PST: "Tambahkan"] prepend berita hero Gelombang 12 (stat1). Bukan riset baru, bukan putusan validasi baru. Tanpa push GitHub, email, ILL/PTIQ, portal geometryqu, main chat.
**Prototipe:** `prototipe-geometri-al-qur-an` (edit hanya via `artifact.edit`).

## 1. Metode pengisian terjemahan (mengikuti Gelombang 10)

- **Sumber ID:** `hidden_files/terjemahan-kemenag2019-per-ayat.txt` (Kemenag 2019, SHA-256 `a580c35ae819…643f7a`, 6.236 baris).
- **Sumber EN:** `hidden_files/terjemahan-saheeh-per-ayat.txt` (Tanzil `en.sahih`, SHA-256 `84ba3ca60542…41a8f0`, 6.236 baris).
- Kedua berkas adalah baris per ayat dalam urutan mushaf (tanpa kunci ayat); offset dihitung dari Tanzil lokal (`hidden_files/tanzil/quran-uthmani-txt2.txt`, 114 surah, 6.236 ayat): QS 9 mulai baris data 1236, QS 29 mulai baris data 3341.
- **Format field `trans` (persis Gelombang 10):** `trans:{ id:"“<ID gabung>” (X–Y)", en:"“<EN gabung>” (X–Y)", ar:"" }` — ayat-ayat tiap segmen digabung dengan satu spasi; sufiks rentang memakai en dash `(X–Y)`, segmen satu ayat memakai `(X)` (bukti live: maidahIslahi 5:14 → `(14)`); `"` di dalam teks di-Escape menjadi `\"` (konvensi live; EN QS 9: 26 baris, EN QS 29: 23 baris mengandung `"`; ID: 0); `ar` tetap `""` (teks Arab ayat sudah ada di field `ar` segmen, dari Tanzil — jangan diubah).
- **Generator:** `hidden_files/gen-terjemahan-taubah-ankabut-2026-12-08.py` (tersimpan; dapat dijalankan ulang).
- **Payload:** `hidden_files/payload-terjemahan-taubahIslahi-2026-12-08.txt` (105.427 karakter / 116.249 byte di disk) dan `hidden_files/payload-terjemahan-ankabutIslahi-2026-12-08.txt` (41.350 karakter / 45.525 byte di disk).

## 2. Verifikasi pra-edit (programatik, sebelum edit live)

- **Validasi metode — rekonstruksi 5 segmen live Gelombang 10 cocok byte-exact (5/5, 0 beda):** maidahIslahi S1 (5:1–5), S2 (5:6–7), S3 (5:8–11); zukhrufIslahi S1 (43:1–8); baqarahIslahi S1 (2:1–39). Metode terbukti mereproduksi isi live persis.
- **Tiling dari field `ref` blok live:** taubahIslahi 26 segmen (1–4 … 123–129) menutup **129/129 ayat QS 9** tanpa celah/tumpang-tindih; ankabutIslahi 8 segmen varian B (1–6 … 61–69) menutup **69/69 ayat QS 29**. Total **198 ayat / 34 segmen**.
- **Karakter bermasalah:** 0 karakter kontrol / U+2028 / U+2029 / backslash / spasi akhir di QS 9 + QS 29 (kedua bahasa).
- **Diff payload vs blok lama:** taubahIslahi 139 baris → 139 baris, 52 baris berubah (26 + 26) — semuanya baris `trans`, 0 baris lain; ankabutIslahi 49 → 49 baris, 16 baris berubah (8 + 8) — semuanya baris `trans`, 0 baris lain.

## 3. Edit 1 — pengisian terjemahan (builder artefak, SUCCEEDED)

- Satu `artifact.edit`: ganti byte-exact blok `taubahIslahi` dan `ankabutIslahi` dengan kedua payload.
- Verifikasi builder: kedua blok live byte-identik dengan payload (cmp OK); diff terhadap blok lama hanya baris trans (taubahIslahi +26/−26, ankabutIslahi +8/−8, 0 baris lain; diff seluruh berkas +34/−34 semuanya baris trans); `node --check` atas skrip inline lolos; tidak ada `trans` kosong tersisa: **34/34 terisi ID + EN (26/26 dan 8/8)**.
- Card: `web-artifact-build-completed-85bde949-a24d-43f6-9a12-a8f850403cdb`.

## 4. Edit 2 — berita hero Gelombang 12 (builder artefak, SUCCEEDED)

- Satu `artifact.edit` (tugas tambahan): **PREPEND** kepala baru di 4 lokasi stat1 (span HTML statis `data-i18n="stat1"` teks ID + blok i18n ID/EN/AR) dengan pemisah riwayat yang dilokalkan (ID "Sebelumnya: ", EN "Previously: ", AR "وقبل ذلك: ") sebelum kepala Gelombang 11 — bukan replace-only.
- Kepala baru dipakai verbatim persis seperti brief (ID/EN/AR, termasuk "L1 42 → 43 pasangan/pairs" dan AR "L1 42 ← 43 زوجًا" + «pair»).
- Verifikasi builder: jangkar Gelombang 11 cocok persis di berkas live sebelum edit (ID 2×, EN 1×, AR 1×; Gelombang 12 belum ada); sesudah edit kepala Gelombang 12 tepat ID 2×/EN 1×/AR 1×, kepala Gelombang 11 tetap utuh tepat sesudah pemisah dengan hitungan sama; urutan rentang putusan 234–237 → 231–233 → 223–230 → 188–222 terkonfirmasi di keempat lokasi stat1 (rantai 12 → 11 → 10 → 9); diff hanya 4 baris stat1 (488, 1229, 1355, 1481), 0 baris lain, dan menghapus keempat sisipan mengembalikan berkas asli persis; hero `<b>204</b>` tidak berubah; `node --check` lolos.
- Card: `web-artifact-build-completed-90c19ba0-4c2b-438b-92b6-68b31264cde0`.

## 5. Standar

- Catatan penerapan singkat bertanggal 2026-12-08 ditambahkan tepat sesudah "**Penyimpangan penerapan Gelombang 12:** tidak ada." di `standar-korpus.md` (baris ~845). Bukan butir §9A baru; butir §9A 234–237 tidak diubah. Isi catatan: 34 segmen (26 QS 9 + 8 QS 29), 198 ayat, acuan Kemenag 2019 + Saheeh/Tanzil en.sahih, format Gelombang 10, validasi metode 5 segmen byte-exact, tiling 129/129 + 69/69, angka tetap 204/139/63/2.
- Catatan standar ini (dan laporan ini) menunggu didorong ke GitHub oleh parent — bukan bagian run ini.

## 6. Verifikasi independen (dua inspeksi, `repair_authorized: false`)

### 6.1 Inspeksi 1 — terjemahan saja (ID 681c65b9-3ee1-4875-801d-42e6f2eb0d76)

- **taubahIslahi TERVERIFIKASI:** 26/26 segmen `trans.id` + `trans.en` non-empty; spot-check S1 (9:1–4) dan S26 (9:123–129) cocok persis (awal + akhir ID/EN).
- **ankabutIslahi TERVERIFIKASI:** 8/8 segmen non-empty; spot-check S1 (29:1–6) dan S8 (29:61–69) cocok persis.
- **Hero 204 TERVERIFIKASI** dari teks render audit (berita Gelombang 11: hijau 137 → 139, DRAF 63, hero 202 → 204); 2 SEBAGIAN konsisten aritmetik (139+2+63=204).
- **Model lain:** tidak ada tanda perubahan pada 204 tombol pemilih; `nisaIslahi` tetap kosong sesuai catatan Gelombang 10 (keadaan lama, by-design).

### 6.2 Inspeksi 2 — gabungan akhir, hero + terjemahan (ID 95550485-6049-45e1-9f31-d8292a239cfd)

- **(A) Hero Gelombang 12 TERVERIFIKASI dari render:** "204 model cincin — terbaru (2026-12-08): validasi otomatis gelombang 12, putusan 234–237 — pasangan Islahi baru 109–110 dari kata “pair” di pembuka QS 110 (L1 42 → 43 pasangan); QS 1 dan QS 3 tetap terblokir (booklet Fatiha lending-only; tamhid Urdu QS 3 prosa tanpa nomor); tidak ada model baru, hero tetap 204 model — keputusan pengguna 2026-12-08 (§9A butir 234–237)." Rantai berlanjut 12 → 11 → 10 → 9. Audit ok:true, nav 200, 0 console error; satu-satunya kegagalan fetch eksternal adalah Google Fonts (SOCKS-blocked/policy-denied, sudah ada sebelumnya).
- **(B) Terjemahan TERVERIFIKASI penuh:** taubahIslahi S1–S26 dan ankabutIslahi S1–S8 seluruhnya dibaca dari built HTML, tiap segmen `trans.id` + `trans.en` non-kosong; keempat spot-check cocok verbatim termasuk frasa pembuka/penutup. `trans.ar` tetap `""` pada ke-34 segmen (pola model Islahi yang berlaku; bukan bagian permintaan).
- **(C) Ringkasan Bagian 4 TERVERIFIKASI (deduktif):** rantai hero ter-render (hijau 139, DRAF 63, total 204) + fungsi `renderValSummary` yang deterministik menghitung dari `RING_MODELS` yang sama → **139/204 TERVALIDASI, 2 SEBAGIAN, 63 DRAF**. Batas: baris literal ringkasan Bagian 4 tidak tertangkap audit (document-text terpotong sebelum Bagian 4; aria snapshot terpotong 20.000 karakter) — batas yang sama dengan inspeksi Gelombang 11.
- **(D) Model lain:** sapuan sampel luas (model Islahi maupun cincin) tidak menunjukkan tanda perubahan selain kedua model target dan berita hero. Daftar pasangan Bagian 3 ter-render "43 pasangan eksplisit + 7 suplemen (§9A butir 34, 233, 236)" termasuk 109–110 (dari Gelombang 12, bukan run ini).

## 7. Temuan belum terselesaikan

### 7.1 modelNote kedua model masih menyatakan "TERJEMAHAN: KOSONG" (TERBUKA — belum diperbaiki, tanpa otorisasi perbaikan)

- Kedua inspeksi menemukan hal yang sama: `modelNote` taubahIslahi dan ankabutIslahi masih memuat klausa kedaluwarsa padahal ke-34 segmen kini terisi. `modelNote` ditampilkan di valBar saat model dipilih, sehingga pengguna yang membuka kedua model akan membaca bahwa terjemahannya kosong padahal sudah terisi.
- **Teks saat ini (verbatim, dari payload Gelombang 11 — sama dengan live, karena edit run ini hanya menyentuh `trans`):**
  - ID (taubahIslahi): "TERJEMAHAN: KOSONG — pengisian menunggu verifikasi ke cetakan Kemenag 2019 / Saheeh International; jangan mengarang." (ankabutIslahi: klausa identik.)
  - EN: "TRANSLATION: EMPTY — filling awaits verification against the Kemenag 2019 / Saheeh International prints; do not invent."
  - AR: "الترجمة: فاغة — فالملء بانتظار التحقق من طبعتي Kemenag 2019 وSaheeh International؛ ولا يُختلق شيء." (dieja apa adanya; "فاغة" tampaknya salah ketik untuk "فارغة".)
- **Perbaikan yang diusulkan (BELUM diterapkan — butuh otorisasi; bila disetujui pengguna, jalankan via `artifact.inspect` dengan `repair_authorized: true` atau edit yang disetujui):** ganti hanya klausa tersebut di `modelNote` kedua model (ID/EN/AR), tanpa menyentuh nilai `trans`, tema, catatan segmen, judul, status, atau model lain. Usulan redaksi:
  - ID taubahIslahi: "TERJEMAHAN: TERISI — terjemahan ID (Kemenag 2019) dan EN (Saheeh International / Tanzil en.sahih) sudah terisi verbatim untuk seluruh 26 segmen, 2026-12-08." (ankabutIslahi: "seluruh 8 segmen".)
  - EN: "TRANSLATION: FILLED — the ID (Kemenag 2019) and EN (Saheeh International / Tanzil en.sahih) translations are filled verbatim for all 26 segments (QS 9) / 8 segments (QS 29), 2026-12-08."
  - AR: "الترجمة: مملوءة — ترجمتا ID (Kemenag 2019) وEN (Saheeh International / Tanzil en.sahih) مملوءتان حرفيًا لجميع الأقسام الستة والعشرين (السورة 9) / الثمانية (السورة 29)، 2026-12-08."
- **Catatan kedua (observasi koordinator, bukan temuan inspeksi):** kalimat rencana tombol di `modelNote` yang sama juga kedaluwarsa — "TOMBOL PEMILIH: rencana tombol + kunci i18n `btnTaubahIslahi` tercantum di laporan Tim A Gelombang 11 (§5); tambahkan bersama penerapan lapisan data agar cacat §9A 142 tidak terulang." — padahal tombol sudah ditambahkan pada penerapan Gelombang 11 (E2). Bila modelNote diperbaiki, kalimat ini sebaiknya ikut dimutakhirkan (mis. "TOMBOL PEMILIH: sudah ditambahkan bersama penerapan lapisan data Gelombang 11; cacat §9A 142 tidak terulang.").
- **Konteks metode:** pengisian Gelombang 10 memutakhirkan `modelNote` bersama `trans` (diff E4: 100 trans + 20 modelNote); run ini hanya mengganti `trans`, sehingga klausa kedaluwarsa tertinggal. Ini celah penerapan run ini, bukan cacat data terjemahan.

### 7.2 Baris literal ringkasan Bagian 4 tidak teramati langsung dari render

- Dua inspeksi sama-sama tidak menangkap teks Bagian 4 (trunkasi capture). Angka 139/2/63 terverifikasi deduktif (rantai hero ter-render + `renderValSummary` deterministik) dan konsisten aritmetik (139+2+63=204). Bukan cacat; dicatat sebagai batas bukti, sama seperti Gelombang 11.

### 7.3 Nuansa redaksi catatan (f) Bagian 3 (bukan bagian run ini)

- Inspeksi akhir mencatat redaksi catatan (f) "QS 109 LINK → P; QS 110 LINK → P" tetap seperti yang sudah ditandai sebelumnya — tabel per-surah dossier mempertahankan QS 109 sebagai LINK, hanya QS 110 yang menjadi P (sesuai preseden QS 42). Penyelarasan redaksi ini adalah langkah audit berikutnya yang terpisah, bukan perbaikan run ini.

## 8. Berkas yang ditulis / diubah run ini

- `hidden_files/gen-terjemahan-taubah-ankabut-2026-12-08.py` — generator + validasi (baru).
- `hidden_files/payload-terjemahan-taubahIslahi-2026-12-08.txt` — blok baru taubahIslahi (baru).
- `hidden_files/payload-terjemahan-ankabutIslahi-2026-12-08.txt` — blok baru ankabutIslahi (baru).
- `hidden_files/pengisian-terjemahan-taubah-ankabut-2026-12-08.md` — laporan ini (baru).
- `standar-korpus.md` — catatan penerapan 2026-12-08 sesudah "Penyimpangan penerapan Gelombang 12" (diubah; belum didorong ke GitHub).
- Prototipe `prototipe-geometri-al-qur-an` — 2 build edit (pengisian terjemahan + berita hero Gelombang 12).
- **Tidak diubah:** `nisaIslahi`/`rahmanIslahi` tetap kosong by-design (Gelombang 10, §9A 223); tidak ada perubahan status/rentang/judul/model lain.

## 9. Angka akhir

- Hero **204 model** (tidak berubah); hijau **139** (50 `validated` + 89 `validatedAttr`); **SEBAGIAN 2** (Nur 6/8, Mu'minun 5/8); **DRAF 63**; L1 **43 pasangan** (dari Gelombang 12, tidak berubah oleh run ini); RING_FOR_SURAH 76 kunci (tidak berubah).
- Terjemahan terisi run ini: **34 segmen, 198 ayat** (QS 9: 129 ayat; QS 29: 69 ayat). Segmen kosong `trans` yang tersisa di prototipe: 34 (nisaIslahi 31 + rahmanIslahi 3, by-design Gelombang 10) dari total 1.214 segmen terisi + 34 kosong yang teramati sebelumnya (1.180 terisi + 68 kosong sebelum run ini → 1.214 terisi + 34 kosong sesudah run ini).
