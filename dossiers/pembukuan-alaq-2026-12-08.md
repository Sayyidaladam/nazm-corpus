# Pembukuan `alaq` (QS 96) — `validatedAttr` dengan sengketa dijelaskan

**Tanggal:** 2026-12-08 (PST) · **Agen:** pembukuan `alaq` (subagen)
**Putusan pengguna:** 2026-12-08 21:30 PST — "Tervalidasi tapi sengketanya dijelaskan" (model utama `alaq` ditandai TERVALIDASI (atribusi) TETAPI sengketanya dijelaskan dalam catatan model).
**Dasar:** §9A 40 (2026-12-01) — QS 96 tidak punya model utama; varian DRAF `alaqAsnawi` + `alaqCuypers` dimasukkan tanpa model utama; kedua sumber dibaca penuh dan menolak/mengualifikasi cincin Cuypers (Zellentin 2021 Bab 3; Asnawi 2021 QURANICA — dua bagian paralel 1–8 / 9–19, bukan cincin).

## 0. Keadaan awal (terverifikasi dari berkas live)

- Hero 204 model: 142 hijau (50 `validated` + 92 `validatedAttr`), 60 DRAF (53 tanpa `mapStatus` + 7 `draft`), 2 SEBAGIAN (Nur 6/8, Mu'minun 5/8).
- Hitungan `mapStatus` pra-edit (pola `mapStatus: "X"` / `"mapStatus": "X"`): `validatedAttr` 92, `validated` 50, `draft` 7, `mixed` 2; tanpa `mapStatus` 53 (204 − 151).
- Blok model utama `alaq`: baris 8545–8669; `RING_FOR_SURAH[96]` → `"alaq"` (baris 12655); `pivotIndex: 3`; tanpa `mapStatus` (DRAF).
- Kepala modelNote lama (awalan, terverifikasi 1× per bahasa dari berkas live):
  - ID: `MASUK PROTOTIPE sebagai DRAF. Skema TERVALIDASI sebagai atribusi Cuypers (AnIsl 34, 2000, §7):`
  - EN: `ENTERS THE PROTOTYPE as DRAFT. The scheme is VALIDATED as a Cuypers attribution (AnIsl 34, 2000, §7):`
  - AR: `يدخل النموذج مسودةً. والمخطط موثّق بوصفه نسبةً إلى كويبرس (AnIsl ‏34، 2000، §7):` — memuat U+200F (RLM) sebelum "34".
- Label lama: judul `(DRAF, DISENGKETAKAN)` / `(DRAFT, DISPUTED)` / `(مسودة، متنازع عليها)`; tombol statis baris 662 + kunci i18n `btnAlaq` (baris 1233 ID / 1359 EN / 1485 AR); `MODEL_NAMES` baris 12228: `Al-'Alaq (96) — Cuypers 2000 (DRAF, DISENGKETAKAN)`.
- Salinan pra-edit: `/tmp/index-pre-alaq.html`, SHA-256 `7cf37ee3edad36651d3c5c4018c884fe08bd9ea3c0f191e64b146bad86b1d0c7`.
- Payload string persis (byte-exact, JSON): `hidden_files/payload-pembukuan-alaq-2026-12-08.json` (1 jangkar `mapStatus` + 10 pasangan).

## 1. Penerapan (via `artifact.edit`, slug `prototipe-geometri-al-qur-an`)

Builder melaporkan SUCCEEDED (handoff 2026-12-09 05:34 UTC; kartu `web-artifact-build-completed-b55176fb-26b6-4c37-a64f-dc82b61ae2af`):

- `mapStatus: "validatedAttr"` disisipkan sebagai field pertama blok `alaq` (sisipan baris 8546).
- Kepala modelNote baru ID/EN/AR mengganti HANYA klausa pembuka (sisa isi verbatim), string diambil byte-exact dari payload JSON (termasuk U+200F Arab):
  - ID: `STATUS PEMBUKUAN (putusan pengguna 2026-12-08): ATRIBUSI TERVALIDASI — skema tetap DISPUTED (mapStatus: validatedAttr). Atribusi ke Cuypers terverifikasi dari sumber primer yang dibaca langsung (AnIsl 34, 2000, §7); skema TETAP DISPUTED — Zellentin (2021, Bab 3) menolak struktur konsentris, Asnawi (2021) membaca dua bagian paralel (1–8 / 9–19) bukan cincin, tidak ada model utama per §9A 40, dan pusat QS 96 tetap DISPUTED. Rincian skema:`
  - EN: `BOOKKEEPING STATUS (user decision 2026-12-08): ATTRIBUTION VALIDATED — scheme remains DISPUTED (mapStatus: validatedAttr). Attribution to Cuypers is verified from the primary source read directly (AnIsl 34, 2000, §7); the scheme REMAINS DISPUTED — Zellentin (2021, ch. 3) rejects the concentric structure, Asnawi (2021) reads two parallel parts (1–8 / 9–19), not a ring, there is no main model per §9A 40, and the centre of QS 96 remains DISPUTED. Scheme in detail:`
  - AR: `حالة التوثيق (قرار المستخدم 2026-12-08): النسبة موثّقة — والمخطط يبقى متنازعًا عليه (mapStatus: validatedAttr). نسبة المخطط إلى كويبرس موثّقة من المصدر الأولي المقروء مباشرة (AnIsl ‏34، 2000، §7)؛ والمخطط يبقى متنازعًا عليه — زيلنتين (2021، الفصل 3) يرفض البنية متحدة المركز، وأشناوي (2021) يقرأ جزأين متوازيين (1–8 / 9–19) لا حلقة، ولا نموذج رئيسي وفق البند 40 من §9A، ومركز السورة 96 ما زال متنازعًا عليه. تفصيل المخطط:`
- Label diselaraskan (judul baris 8548 + tombol statis baris 662 + kunci i18n `btnAlaq` baris 1233/1359/1485 + `MODEL_NAMES` baris 12229): `(DRAF, DISENGKETAKAN)` → `(TERVALIDASI atribusi; skema tetap DRAF, DISENGKETAKAN)` dan sejajarannya EN/AR; DISPUTED dipertahankan.
- Tidak diubah: segmen, `pivotIndex: 3`, `RING_FOR_SURAH[96]`, varian `alaqAsnawi`/`alaqCuypers`/`alaqIslahi`, model lain, hero (`<b>204</b>`).
- Sengaja TIDAK diubah: field `source` yang masih menulis "status model DRAF" (sesuai preseden Gelombang 13 yang tidak menyentuh field source; kepala modelNote baru kini yang mengatur status — lihat §4).
- Kepala berita hero (`stat1`) TIDAK diubah dalam edit ini (di luar brief) — lihat §5: kepala hero masih berhenti pada Gelombang 13.

## 2. Verifikasi

### 2.1 Verifikasi builder (pasca-edit, dari berkas di disk)

- Pra-edit: jangkar `mapStatus` 1×; tiap string lama 1× kecuali tombol + `btnAlaq` ID 2×.
- Pasca-edit: string lama 0×; string baru 1× per bahasa (2× untuk tombol ID).
- Hitungan `mapStatus` (pola luas termasuk varian JSON): `validatedAttr` 92 → **93**, `validated` tetap 50, `draft` tetap 7, `mixed` tetap 2.
- Diff terhadap salinan pra-edit: hanya 8 hunk pada baris yang diharapkan (662, 1233, 1359, 1485, sisipan 8546, judul 8548, modelNote 8550, `MODEL_NAMES` 12229).
- `node --check` skrip inline lolos.
- Dampak hero (deduktif dari hitungan `mapStatus`): hijau 142 → **143**, DRAF 60 → **59**, hero tetap 204.

### 2.2 Verifikasi independen (inspeksi `4c8ceff5`, repair_authorized: false)

- **Terverifikasi langsung dari sumber:** blok `alaq` berbunyi `mapStatus: "validatedAttr"`, `pivotIndex: 3`; judul ID `(TERVALIDASI atribusi; skema tetap DRAF, DISENGKETAKAN)`; kepala modelNote ID/EN/AR verbatim sesuai §1.
- **Terverifikasi dari render:** label tombol pemilih berbunyi `Al-'Alaq (96) — konsentris, pusat ay. 14 (TERVALIDASI atribusi; skema tetap DRAF, DISENGKETAKAN)`; kunci i18n EN `btnAlaq` berbunyi sama dalam bahasa Inggris.
- **Spot-check bersih:** `alaqAsnawi` dan `alaqCuypers` berlabel tidak berubah (`(TERVALIDASI atribusi; skema tetap DRAF)`); `baqarahFarrin2010` tetap `(TERVALIDASI atribusi)`; `zalzalah` utama tetap `(DRAF, pusat DIPERSELISIHKAN)`; `zalzalahCuypers` tetap `(TERVALIDASI atribusi; skema tetap DRAF, bersaing dengan Heavenly Order)`.
- **Konsol:** 0 error, 0 warning; hanya 2 kegagalan muat Google Fonts (ERR_SOCKS_CONNECTION_FAILED, egress sandbox diblokir — sudah lama ada, fallback dipakai). Mobile overflow 0 px.
- **Tidak terverifikasi langsung (keterbatasan inspektur, bukan cacat penerapan):**
  - Tampilan `#valBar` + modelNote dengan model `alaq` TERPILIH (klik tombol lalu baca bilah validasi) — inspektur tanpa browser langsung; yang terverifikasi adalah definisi sumber + label tombol di render default.
  - Teks literal render Bagian 4 — document-text terpotong pada 118.689 karakter, berakhir di tengah Bagian 3; ini kegagalan ke-7 yang diketahui untuk penangkapan literal Bagian 4. Angka 143/59 di Bagian 4 hanya disimpulkan dari mekanisme `renderValSummary` (terverifikasi di sumber: menghitung dari `mapStatus`), bukan dari teks render.
  - Label tombol AR (`btnAlaq` kamus AR) tidak dibaca langsung — hanya disimpulkan dari `title.ar` + kunci EN.
  - Definisi sumber varian `alaqCuypers` tidak terlokasikan inspektur (berkas memakai dua penyimpanan model); ketidakberubahannya hanya terverifikasi dari label render.
- **Temuan yang belum diselesaikan (bukan cacat penerapan):**
  - Kepala berita hero (`stat1`) masih berhenti pada Gelombang 13 (hijau 139 → 142, DRAF 63 → 60; tanpa butir alaq, tanpa angka 143/59) — ia string changelog statis yang tidak ikut berubah ketika `mapStatus` berubah. Lihat §5.
  - Field `source` model `alaq` masih berakhir "status model DRAF" (ID/EN/AR) — bertentangan dengan `mapStatus: validatedAttr` yang baru. Lihat §4/§5.

## 5. Tindak lanjut yang diserahkan ke parent (di luar brief ini)

1. **Kepala berita hero (`stat1`)** — inspektur merekomendasikan prepend satu butir baru ID/EN/AR tentang putusan alaq 2026-12-08 (mis. ID: "terbaru (2026-12-08): atribusi Al-'Alaq (QS 96) naik ke TERVALIDASI (mapStatus validatedAttr) — skema tetap DISPUTED (Zellentin/Asnawi, tanpa model utama); hijau 142 → 143, DRAF 60 → 59, hero tetap 204 model"). Tanpa ini, teks berita hero masih menyebut 142/60 sementara ringkasan Bagian 4 (otomatis) menunjukkan 143/59. Keputusan ada di parent/pengguna; edit ini TIDAK dilakukan di sini karena di luar brief dan laporan inspeksi ini tidak mengotorisasi perbaikan.
2. **Ekor basi field `source`** ("status model DRAF" → status atribusi TERVALIDASI, skema DRAF, tiga bahasa) — perbaikan kecil yang bisa digabung dengan butir 1.
3. **Verifikasi ulang lewat agen browser** bila parent menghendaki: pilih Al-'Alaq (96), baca #valBar + modelNote tiga bahasa, dan tangkap teks literal Bagian 4 (yang harus menampilkan 143/204 TERVALIDASI dan 59 DRAF).
4. **§9A:** teks butir di §3 siap ditempel parent dengan nomor berikutnya yang masih kosong (diusulkan 244; §9A 243 dikerjakan koordinator mursalatUIN). Bila parent menambahkan kepala hero (butir 1), satu kalimat tentang itu bisa ditambahkan ke teks §9A.

## 3. Teks butir §9A yang disiapkan (JANGAN ditambahkan sendiri ke standar)

> Parent yang menambahkan dengan nomor berikutnya yang masih kosong (diusulkan 244, karena §9A 243 dikerjakan koordinator mursalatUIN di berkas yang sama). Teks di bawah ini disiapkan untuk ditempel apa adanya.

**244. Model utama `alaq` (QS 96) ke `validatedAttr` — atribusi TERVALIDASI, skema tetap DISPUTED dan sengketanya dijelaskan dalam catatan model (DISETUJUI pengguna 2026-12-08 21:30 PST; putusan "Tervalidasi tapi sengketanya dijelaskan").** Atribusi skema ke Cuypers terverifikasi dari sumber primer yang dibaca langsung (AnIsl 34, 2000, §7; PDF IFAO); skema TETAP DISPUTED — Zellentin (2021, Bab 3) menolak struktur konsentris, Asnawi (2021) membaca dua bagian paralel (1–8 / 9–19) bukan cincin, tidak ada model utama per §9A 40, dan pusat QS 96 tetap DISPUTED. Penerapan: `mapStatus: "validatedAttr"` ditambahkan ke blok `alaq` + kepala modelNote baru ID/EN/AR yang menjelaskan kedua hal itu + label judul/tombol/kunci i18n `btnAlaq`/`MODEL_NAMES` diselaraskan (DRAF → TERVALIDASI atribusi; DISPUTED dipertahankan); segmen, `pivotIndex`, dan `RING_FOR_SURAH[96]` tidak berubah; varian `alaqAsnawi`/`alaqCuypers` tidak disentuh. Hero 142 → 143; DRAF 60 → 59. Laporan: `hidden_files/pembukuan-alaq-2026-12-08.md`.

## 4. Catatan kejujuran

- Field `source` blok `alaq` masih menulis "status model DRAF" (ID/EN/AR) — sengaja tidak diubah mengikuti preseden Gelombang 13; kepala modelNote baru yang mengatur status. Bila parent menghendaki, perbaikan satu baris ini bisa masuk gelombang berikut.
- Kepala lama modelNote Arab memuat U+200F (RLM) sebelum "34" pada "AnIsl 34" (dan 9 RLM di seluruh catatan Arab); kepala baru Arab mempertahankan RLM itu pada "AnIsl ‏34" sesuai konvensi berkas.
- Sengketa pusat QS 96 TIDAK diselesaikan butir ini; tidak ada model utama yang dipilih; varian `alaqCuypers` berstatus `validated` (koreksi Gelombang 13 atas klaim persiapan §1.4) — tidak disentuh.
