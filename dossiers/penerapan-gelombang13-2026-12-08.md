# Penerapan Gelombang 13 — Butir 1–4 (2026-12-08)

**Tanggal penerapan:** 2026-12-08 (PST) · **Koordinator:** Gelombang 13 (subagen, sesi 2026-12-08)
**Persetujuan pengguna:** 2026-12-08 20:11 PST ("Setujui Butir 1–4").
**Sintesis riset:** `hidden_files/validasi-otomatis-gelombang13-2026-12-08.md`
**Standar:** `standar-korpus.md` §9A butir 239–242 (baris 849–855), "Hasil akhir gelombang 13" (baris 857), "Penyimpangan penerapan Gelombang 13" (baris 859).

## 0. Keadaan awal dan akhir

| Hitungan | Sebelum | Sesudah |
|---|---|---|
| Model | 204 | 204 (tidak ada model baru) |
| Hijau | 139 (50 `validated` + 89 `validatedAttr`) | **142 (50 `validated` + 92 `validatedAttr`)** |
| DRAF | 63 (56 tanpa `mapStatus` + 7 `draft`) | **60 (53 tanpa `mapStatus` + 7 `draft`)** |
| SEBAGIAN | 2 (Nur 6/8, Mu'minun 5/8) | 2 (tidak berubah) |
| L1 pasangan Islahi | 43 + 7 suplemen | Tidak berubah |
| RING_FOR_SURAH | 76 kunci | Tidak berubah |

## 1. Edit prototipe (via `artifact.edit`, slug `prototipe-geometri-al-qur-an`)

Semua edit lewat builder artifact; berkas `index.html` tidak pernah diedit langsung. Tiap edit diverifikasi builder dengan hitungan dari berkas di disk + `node --check` (semua lolos).

### Edit A — Butir 1 + Butir 2 (3 model → `validatedAttr`)

- `dharriyatFarahi` (blok baris 5921): `mapStatus: "validatedAttr"` ditambahkan sebagai field pertama; kepala modelNote baru ID/EN/AR (§9A 239); judul / `MODEL_NAMES` / tombol sudah "(TERVALIDASI atribusi)" — tidak diubah.
- `baqarahFarrin2010` (blok baris 1747): `mapStatus: "validatedAttr"` ditambahkan; kepala modelNote baru ID/EN/AR (§9A 239); label "(DRAF)" → "(TERVALIDASI atribusi)" di judul blok (baris 1749), `MODEL_NAMES` (baris 12225), tombol statis (baris 580), kunci i18n `btnBaqarahFarrin2010` (baris 1232 ID / 1358 EN / 1484 AR).
- `zalzalahCuypers` (blok baris 10983, gaya kunci ber-tanda-kutip): `"mapStatus": "validatedAttr"` ditambahkan; modelNote diganti utuh ID/EN/AR (§9A 240, mengutip §1.1.4); label "(DRAF)" → "(TERVALIDASI atribusi; skema tetap DRAF)" di judul blok (baris 10986–10988), `MODEL_NAMES`, tombol statis (baris 684), kunci i18n `btnZalzalahCuypers` (baris 1233 / 1359 / 1485).
- Verifikasi builder: 26 pasangan penggantian (28 kemunculan); `validatedAttr` 89 → **92** (91 tanpa kutip + 1 ber-kutip `zalzalahCuypers`), `validated` tetap 50, tanpa `mapStatus` 56 → **53**; kepala baru `dharriyatFarahi` dan `baqarahFarrin2010` masing-masing 1× per bahasa; "Status: DRAF. Varian bersaing" 0×; "Atribusi TERVALIDASI — artikel dibaca penuh dari Persée" 1× (EN/AR sejajar 1×); label (DRAF)/(DRAFT)/(مسودة) pada judul/tombol kedua varian 0×.
- Catatan jangkar (AGENTS.md): string lama EN `zalzalahCuypers` di berkas live berbunyi "Status: DRAF." (brief mengutip "DRAFT") — jangkar diambil dari berkas live, termasuk U+200F pada string AR lama (baris 10998, tepat setelah "Heavenly Order "). Sisa "poros 142–152 (DRAF)" 2× ID / 1× EN / 1× AR berada di rantai riwayat hero stat1 dan sengaja tidak disentuh.
- Model utama `baqarah` dan `zalzalah`, segmen, `pivotIndex`, `RING_FOR_SURAH`, hero tidak disentuh.

### Edit B1–B3 — Butir 4 (43 model × 3 bahasa = 129 penggantian)

Sumber: `hidden_files/payload-butir4-tombol-2026-12-08.txt` (string persis, backtick asli di sekitar kunci `btn...`; laporan tim hanya contoh tampilan dengan kutip tunggal). Diterapkan per model di dalam blok modelNote itu saja, asersi string lama tepat 1× per blok per bahasa sebelum mengganti.

| Edit | Model | Hitungan sesudah (semua sesuai target) |
|---|---|---|
| B1 | 01–15 (`baqarahIslahi` s.d. `shuraIslahi`) | `TOMBOL PEMILIH` 19×; ID lama 27×; EN lama 27×; AR A1 17×; AR A2 10×; tiap `btn<Key>` 7× |
| B2 | 16–30 (`muminunIslahi` s.d. `ibrahimIslahi`) | `TOMBOL PEMILIH` 34×; ID lama 12×; EN lama 12×; AR A1 7×; AR A2 5×; tiap `btn<Key>` 7×; sitasi pasangan `waqiahIslahi` tetap 1×; selisih panjang berkas +3.014 karakter = 45 klausa payload |
| B3 | 31–43 (`nahlIslahi` s.d. `hijrIslahi`, termasuk pengecualian `shamsAlsulaimi`) | `TOMBOL PEMILIH` **47×**; ID/EN/AR lama **0×**; tiga string lama shams 0×; literal `§9A 142` **95×**; `§9A البند 142` **49×**; tiap `btn<Key>` 7×; asersi 39/39 lulus, tidak ada yang dilewati |

- Dua sitasi `§9A 142` yang sah tidak disentuh (catatan pasangan `waqiahIslahi`, sitasi keputusan `hadidIslahi`); rantai riwayat hero stat1 tidak disentuh; tidak ada perubahan status/rentang/hero/segmen.

### Edit C — Kepala berita hero Gelombang 13 (PREPEND, bukan replace-only)

- Kepala baru di-prepend di 4 lokasi stat1 (span statis ID baris 488, i18n ID baris 1229, i18n EN baris 1355, i18n AR baris 1481) dengan pemisah riwayat terlokalisasi ("Sebelumnya: " / "Previously: " / "وقبل ذلك: ") + seluruh rantai lama utuh.
- Kepala baru ID: "model cincin — terbaru (2026-12-08): validasi otomatis gelombang 13, putusan 239–242 — 3 model naik ke TERVALIDASI (atribusi): dharriyatFarahi (QS 51, Farahi sekuensial), baqarahFarrin2010 (varian Farrin 2010), zalzalahCuypers (varian Cuypers QS 99); hijau 139 → 142, DRAF 63 → 60, hero tetap 204 model; sapuan verbatim terjemahan nisa/rahman 254/254 cocok; 43 kalimat tombol pemilih kedaluwarsa diperbaiki — keputusan pengguna 2026-12-08 (§9A butir 239–242)." (EN/AR sejajar; AR memakai ← untuk → mengikuti konvensi AR Gelombang 12.)
- Verifikasi builder: kepala Gelombang 13 ID 2× (span + i18n), EN 1×, AR 1×; kepala Gelombang 12 tetap ada sebagai entri riwayat pertama (ID 2×, EN 1×, AR 1×); rantai Gelombang 11/10/9 utuh; `<b>204</b>` tidak berubah.

### Butir 3 — tidak ada edit prototipe

Sapuan verbatim 254/254 cocok; tidak ada koreksi; tidak ada payload koreksi; tidak ada perubahan status. (Laporan Tim C.)

## 2. Standar

Butir §9A 239 (Butir 1), 240 (Butir 2), 241 (Butir 3), 242 (Butir 4) + "Hasil akhir gelombang 13" + "Penyimpangan penerapan Gelombang 13" disisipkan sesudah butir 238 (baris 849–859). Tidak ada butir §9A lain yang diubah. Standar kini 1.111 baris (dari 1.099).

## 3. Verifikasi independen (inspeksi `b589c0f5`, repair_authorized: false)

Inspektur independen memeriksa prototipe hasil penerapan (read-only, tanpa perbaikan). Hasil:

**Terverifikasi langsung:**
- Hero 204; head Wave 13 verbatim ID/EN/AR; head Wave 12 sebagai entri riwayat pertama; rantai penuh sampai Gelombang 1.
- `baqarahFarrin2010` terverifikasi penuh di source: `mapStatus: "validatedAttr"`, judul "(TERVALIDASI atribusi)", modelNote dibuka kepala pembukuan Gelombang 13 (§9A butir 239); 9 segmen + poros E 142–152 hadir.
- Model utama tidak berubah: `baqarah` (`validated`, Farrin 2014, 7 seksi) dan `zalzalah` (tanpa `mapStatus` = DRAF, pusat DIPERSELISIHKAN); `RING_FOR_SURAH` tetap 51 → `dhariyat`, 55 → `rahman`, 99 → `zalzalah`.
- Switcher hasil render memuat `dharriyatFarahi` "(TERVALIDASI atribusi)" dan `zalzalahCuypers` "(TERVALIDASI atribusi; skema tetap DRAF, bersaing dengan Heavenly Order)".
- Terjemahan `nisaIslahi` S15 (4:58–59) hadir penuh ID (Kemenag) dan EN (Saheeh).
- Konsol 0 error, 0 warning, overflow mobile 0 px; hanya kegagalan fetch eksternal Google Fonts di sandbox (sudah ada sebelumnya, fallback dipakai).
- Audit pembanding pra-Gelombang 13 (2026-12-08T20:31:37Z) menunjukkan hero 202 dengan head Gelombang 10 — mengonfirmasi head + hitungan 139→142 / 63→60 adalah perubahan Gelombang 13, bukan yang lebih lama.

**Tidak terlokasikan langsung oleh inspektur (corroborated-but-unverified — keterbatasan inspektur, bukan cacat penerapan):**
- Definisi model `dharriyatFarahi` dan `zalzalahCuypers` (nilai `mapStatus` + kepala modelNote) tidak ditemukan inspektur di bundle built 37.408 baris meski ~40 offset diprobe (urutan model acak; inspektur tanpa shell/grep). **Tetapi** kedua catatan itu terverifikasi langsung oleh builder penerapan dari berkas sumber: kepala baru 1× per bahasa, "Status: DRAF. Varian bersaing" 0×, "Atribusi TERVALIDASI — artikel dibaca penuh dari Persée" 1×, `validatedAttr` 92× (§1 Edit A) — dan dikuatkan label switcher hasil render + hitungan hero (tepat +3). Inspektur menilai kepercayaan "probable", bukan "confirmed", atas dasar keterbatasan itu; parent dapat mengulang pencarian teks langsung bila menghendaki.
- `rahmanIslahi` S1 tidak terlokasikan inspektur; bukti rahman adalah sapuan byte-exact Tim C atas 34/34 segmen dari berkas sumber + `nisaIslahi` S15 yang terverifikasi langsung.

**Dua selisih yang direkonsiliasi (bukan cacat penerapan):**
1. Hero menyebut 43 kalimat tombol vs 42 di laporan persiapan — **43 benar** (§9A 242: 42 standar + pengecualian `shamsAlsulaimi`); tidak ada yang perlu dikoreksi.
2. Head AR memakai panah ← ("139 ← 142") — **mengikuti konvensi AR Gelombang 12** ("L1 42 ← 43"), sengaja ditulis demikian. Apakah ← dipertahankan atau diganti → menjadi **pertanyaan pengguna**; bukan perbaikan dalam gelombang ini (laporan inspeksi ini tidak mengotorisasi perbaikan; bila pengguna menghendaki, perbaikan lewat inspeksi dengan `repair_authorized: true`).

**Utang struktural yang tetap ada:**
- Teks literal kartu ringkasan Bagian 4 (#valSummary) tetap tidak tertangkap langsung — **kegagalan ke-6** (document-text audit terpotong di Bagian 3; screenshot full-page 64 MiB tidak terbaca). Namun inspektur menemukan mekanismenya di sumber (sumNote: hitungan dihitung otomatis dari `mapStatus` tiap model) sehingga angka yang ditampilkannya mengikuti hero (142 hijau / 60 DRAF / 2 SEBAGIAN dari 204). Utang tangkapan literal tetap ada; bukan penghalang penerapan. Klik live tombol pemilih juga belum dilakukan (utang yang sama).

## 4. Catatan kejujuran tambahan

- `zalzalahCuypers` dibukukan `validatedAttr` sesuai brief yang disetujui, sejajar `hijr` — sementara saudara AnIsl 33-nya memakai `validated` dengan judul atribusi yang sama; dampak hero identik. Inkonsistensi ini dicatat di §9A dan tidak diperbaiki dalam gelombang ini.
- Klaim persiapan §1.4 (`alaqCuypers`, `qalam` = `validatedAttr`) dan §3.2 (Persée hanya sampai jilid 22) terbukti salah — dikoreksi di §9A 239–240 dan sintesis.
- Tidak ada yang dikerjakan di luar Butir 1–4 yang disetujui (lihat §6 sintesis).

## 5. Yang diserahkan ke parent (belum dilakukan koordinator)

- Verifikasi laporan ini, lalu push ke GitHub: standar (`standar-korpus.md` §9A 239–242) + laporan sintesis + laporan penerapan + 4 laporan tim + payload Butir 4 (sesuai konvensi manifest snapshot; pre-flight wajib — remote head terakhir yang diketahui koordinator: `486532d3`, blob standar `d3e99131`, sebelum push ini; bila remote sudah bergerak, rekonsiliasi dulu — jangan timpa standar dari base lama).
- Pertanyaan pengguna yang masih terbuka dari inspeksi: panah AR ← vs → di head hero (lihat §3 butir 2).
- Pertanyaan §7 laporan persiapan yang masih tertunda (mursalatUIN, `alaq`, visual Urdu QS 29) — tetap menunggu putusan pengguna.
