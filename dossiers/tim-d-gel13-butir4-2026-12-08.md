# Tim D Gelombang 13 — Butir 4: Paket Penggantian 42 Kalimat Tombol Pemilih Kedaluwarsa

**Tanggal:** 2026-12-08 (PST) · **Status:** PAKET SIAP DITERAPKAN KOORDINATOR (Tim D hanya menyiapkan, tidak menerapkan)
**Sumber:** `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html` (dibaca saja; tidak diedit)
**Payload:** `hidden_files/payload-butir4-tombol-2026-12-08.txt` (43 entri, 129 penggantian: 43 model × 3 bahasa)

## 1. Ringkasan

Kalimat kedaluwarsa di `modelNote` — tombol pemilih disebut 'perbaikan terpisah (§9A 142)' — padahal tombol pemilih sudah ditambahkan pada perbaikan pemilih Gelombang 11 (E2) dan semua 204 model kini dapat dipilih dari switcher. Paket ini mengganti klausa tersebut dengan pola yang sudah live di `nisaIslahi`/`rahmanIslahi` (2026-12-08), hanya kunci `btn...` yang disesuaikan per model.

**Temuan hitungan (terverifikasi dari berkas live, bukan ditebak):** kalimat standar ID terverifikasi ulang **42×** sesuai pengarahan. Namun pemindaian penuh menemukan **43 model** yang memuat fakta kedaluwarsa yang sama — 42 dengan redaksi standar + **1 pengecualian** (`shamsAlsulaimi`, redaksi 'Catatan UI / UI note / ملاحظة الواجهة' di ketiga bahasa). Payload mencakup ke-43-nya; pengecualian dicatat tersendiri di §4 dan tidak dipaksakan ke pola standar.

## 2. Hitungan sebelum penerapan (per bahasa)

| Bahasa | String lama persis (dari berkas live) | Hitungan |
|---|---|---|
| ID | `Lapisan data saja; tombol pemilih = perbaikan terpisah (§9A 142).` | **42×** |
| EN | `Data layer only; the selector button is a separate fix (§9A 142).` | **42×** |
| AR (varian A1) | `طبقة بيانات فحسب؛ وزر الاختيار إصلاح منفصل (§9A البند NNN).` | **31×** |
| AR (varian A2) | `طبقة بيانات فقط؛ وزر الاختيار إصلاح مستقل (§9A البند 142).` | **11×** |
| ID/EN/AR (pengecualian) | `Catatan UI: payload ini lapisan data saja; tombol pemilih model = perbaikan terpisah (§9A 142).` / `UI note: this payload is a data layer only; the model-picker button is a separate fix (§9A 142).` / `ملاحظة الواجهة: هذه الحمولة طبقة بيانات فحسب؛ وزر اختيار النموذج إصلاح مستقل (§9A 142).` | **1× tiap bahasa** |
| **Total klausa kedaluwarsa** | | **43 model × 3 bahasa = 129** |

Rincian varian AR A1 (angka `البند` di dalam klausa — **berbeda per model**, jangan diseragamkan saat menerapkan):

- `البند 142`: 24 model — nur, furqan, shuara, naml, rum, luqman, fatir, yasin, saffat, zumar, ghafir, fussilat, shura, sad, qaf, yunus, hud, rad, ibrahim, nahl, isra, taha, anbiya, hajj (semua `*Islahi`).
- `البند 188`: baqarahIslahi · `البند 180`: maidahIslahi · `البند 189`: anamIslahi · `البند 190`: arafIslahi · `البند 191`: anfalIslahi · `البند 186`: sabaIslahi · `البند 185`: sajdahIslahi.
- Varian A2 (11 model): kahf, muminun, qasas, tur, najm, waqiah, qamar, ghashiyah, maarij, ala, hijr (semua `*Islahi`).

Klausa BARU yang sudah live sebagai acuan (disalin byte-persis dari `nisaIslahi`/`rahmanIslahi`, hanya kunci `btn...` diganti):

- ID: `TOMBOL PEMILIH: tombol + kunci i18n 'btn<Key>' ditambahkan pada perbaikan pemilih Gelombang 11 (E2); cacat §9A 142 tidak terulang.`
- EN: `SELECTOR BUTTON: the button + i18n key 'btn<Key>' were added in the Wave 11 selector fix (E2); the §9A 142 defect is not repeated.`
- AR: `زر الاختيار: أُضيف الزر + مفتاح i18n 'btn<Key>' في إصلاح المحدد في الموجة 11 (E2) حتى لا يتكرر عيب §9A البند 142.`
- Sudah live sebelum paket ini: 4 model (`nisaIslahi`, `rahmanIslahi` pola E2; `taubahIslahi`, `ankabutIslahi` pola 'bersama lapisan data §9A 231/232'). Pola E2 dipakai untuk ke-43 model paket ini karena tombol ke-43 model itu memang ditambahkan oleh perbaikan E2 — bukan bersama lapisan datanya.

## 3. Daftar 43 kunci model (urutan kemunculan di berkas live)

| # | Kunci model | Kunci i18n | Varian AR lama | `btn...` di live |
|---|---|---|---|---|
| 1 | `baqarahIslahi` | `btnBaqarahIslahi` | A1 (البند 188) | 4× |
| 2 | `kahfIslahi` | `btnKahfIslahi` | A2 | 4× |
| 3 | `nurIslahi` | `btnNurIslahi` | A1 (البند 142) | 4× |
| 4 | `furqanIslahi` | `btnFurqanIslahi` | A1 (البند 142) | 4× |
| 5 | `shuaraIslahi` | `btnShuaraIslahi` | A1 (البند 142) | 4× |
| 6 | `namlIslahi` | `btnNamlIslahi` | A1 (البند 142) | 4× |
| 7 | `rumIslahi` | `btnRumIslahi` | A1 (البند 142) | 4× |
| 8 | `luqmanIslahi` | `btnLuqmanIslahi` | A1 (البند 142) | 4× |
| 9 | `fatirIslahi` | `btnFatirIslahi` | A1 (البند 142) | 4× |
| 10 | `yasinIslahi` | `btnYasinIslahi` | A1 (البند 142) | 4× |
| 11 | `saffatIslahi` | `btnSaffatIslahi` | A1 (البند 142) | 4× |
| 12 | `zumarIslahi` | `btnZumarIslahi` | A1 (البند 142) | 4× |
| 13 | `ghafirIslahi` | `btnGhafirIslahi` | A1 (البند 142) | 4× |
| 14 | `fussilatIslahi` | `btnFussilatIslahi` | A1 (البند 142) | 4× |
| 15 | `shuraIslahi` | `btnShuraIslahi` | A1 (البند 142) | 4× |
| 16 | `muminunIslahi` | `btnMuminunIslahi` | A2 | 4× |
| 17 | `qasasIslahi` | `btnQasasIslahi` | A2 | 4× |
| 18 | `sadIslahi` | `btnSadIslahi` | A1 (البند 142) | 4× |
| 19 | `qafIslahi` | `btnQafIslahi` | A1 (البند 142) | 4× |
| 20 | `turIslahi` | `btnTurIslahi` | A2 | 4× |
| 21 | `najmIslahi` | `btnNajmIslahi` | A2 | 4× |
| 22 | `waqiahIslahi` | `btnWaqiahIslahi` | A2 | 4× |
| 23 | `maidahIslahi` | `btnMaidahIslahi` | A1 (البند 180) | 4× |
| 24 | `anamIslahi` | `btnAnamIslahi` | A1 (البند 189) | 4× |
| 25 | `arafIslahi` | `btnArafIslahi` | A1 (البند 190) | 4× |
| 26 | `anfalIslahi` | `btnAnfalIslahi` | A1 (البند 191) | 4× |
| 27 | `yunusIslahi` | `btnYunusIslahi` | A1 (البند 142) | 4× |
| 28 | `hudIslahi` | `btnHudIslahi` | A1 (البند 142) | 4× |
| 29 | `radIslahi` | `btnRadIslahi` | A1 (البند 142) | 4× |
| 30 | `ibrahimIslahi` | `btnIbrahimIslahi` | A1 (البند 142) | 4× |
| 31 | `nahlIslahi` | `btnNahlIslahi` | A1 (البند 142) | 4× |
| 32 | `israIslahi` | `btnIsraIslahi` | A1 (البند 142) | 4× |
| 33 | `tahaIslahi` | `btnTahaIslahi` | A1 (البند 142) | 4× |
| 34 | `anbiyaIslahi` | `btnAnbiyaIslahi` | A1 (البند 142) | 4× |
| 35 | `hajjIslahi` | `btnHajjIslahi` | A1 (البند 142) | 4× |
| 36 | `qamarIslahi` | `btnQamarIslahi` | A2 | 4× |
| 37 | `ghashiyahIslahi` | `btnGhashiyahIslahi` | A2 | 4× |
| 38 | `maarijIslahi` | `btnMaarijIslahi` | A2 | 4× |
| 39 | `sabaIslahi` | `btnSabaIslahi` | A1 (البند 186) | 4× |
| 40 | `alaIslahi` | `btnAlaIslahi` | A2 | 4× |
| 41 | `shamsAlsulaimi` | `btnShamsAlsulaimi` | PENGECUALIAN (§4) | 4× |
| 42 | `sajdahIslahi` | `btnSajdahIslahi` | A1 (البند 185) | 4× |
| 43 | `hijrIslahi` | `btnHijrIslahi` | A2 | 4× |

Verifikasi kunci `btn...`: tiap kunci muncul **4×** di live sebelum penerapan — 1× `<button data-model="..." data-i18n="btn...">` di switcher + 1× label i18n di tiap kamus ID/EN/AR. Sesudah penerapan menjadi **7×** (tambah 3 sitasi di `modelNote`). Tidak ada kunci yang hilang; tidak ada pemetaan kunci yang menyimpang dari pola `btn` + kapital awal kunci model.

## 4. Pengecualian: `shamsAlsulaimi` (model ke-41 dalam urutan berkas)

Satu-satunya model dengan redaksi lama berbeda dari pola — ditemukan lewat pemindaian penuh, bukan asumsi. Ketiga bahasanya memakai gaya 'catatan UI' (bukan kalimat 'Lapisan data saja...' standar):

- ID lama: `Catatan UI: payload ini lapisan data saja; tombol pemilih model = perbaikan terpisah (§9A 142).` (1× global)
- EN lama: `UI note: this payload is a data layer only; the model-picker button is a separate fix (§9A 142).` (1× global)
- AR lama: `ملاحظة الواجهة: هذه الحمولة طبقة بيانات فحسب؛ وزر اختيار النموذج إصلاح مستقل (§9A 142).` (1× global)

Penggantinya memakai pola BARU yang sama dengan kunci `btnShamsAlsulaimi` (terverifikasi 4× di live: tombol switcher + 3 label i18n — tombol ini termasuk dalam 84 tombol perbaikan E2). Entri lengkapnya ada di payload sebagai MODEL 41/43.

## 5. Contoh penggantian lengkap (3 model)

### 1. `baqarahIslahi` — STANDAR — varian AR: A1 (البند 188)

- **ID lama:** `Lapisan data saja; tombol pemilih = perbaikan terpisah (§9A 142).`
- **ID baru:** `TOMBOL PEMILIH: tombol + kunci i18n 'btnBaqarahIslahi' ditambahkan pada perbaikan pemilih Gelombang 11 (E2); cacat §9A 142 tidak terulang.`
- **EN lama:** `Data layer only; the selector button is a separate fix (§9A 142).`
- **EN baru:** `SELECTOR BUTTON: the button + i18n key 'btnBaqarahIslahi' were added in the Wave 11 selector fix (E2); the §9A 142 defect is not repeated.`
- **AR lama:** `طبقة بيانات فحسب؛ وزر الاختيار إصلاح منفصل (§9A البند 188).`
- **AR baru:** `زر الاختيار: أُضيف الزر + مفتاح i18n 'btnBaqarahIslahi' في إصلاح المحدد في الموجة 11 (E2) حتى لا يتكرر عيب §9A البند 142.`

### 2. `kahfIslahi` — STANDAR — varian AR: A2

- **ID lama:** `Lapisan data saja; tombol pemilih = perbaikan terpisah (§9A 142).`
- **ID baru:** `TOMBOL PEMILIH: tombol + kunci i18n 'btnKahfIslahi' ditambahkan pada perbaikan pemilih Gelombang 11 (E2); cacat §9A 142 tidak terulang.`
- **EN lama:** `Data layer only; the selector button is a separate fix (§9A 142).`
- **EN baru:** `SELECTOR BUTTON: the button + i18n key 'btnKahfIslahi' were added in the Wave 11 selector fix (E2); the §9A 142 defect is not repeated.`
- **AR lama:** `طبقة بيانات فقط؛ وزر الاختيار إصلاح مستقل (§9A البند 142).`
- **AR baru:** `زر الاختيار: أُضيف الزر + مفتاح i18n 'btnKahfIslahi' في إصلاح المحدد في الموجة 11 (E2) حتى لا يتكرر عيب §9A البند 142.`

### 41. `shamsAlsulaimi` — PENGECUALIAN (redaksi lama berbeda di ketiga bahasa)

- **ID lama:** `Catatan UI: payload ini lapisan data saja; tombol pemilih model = perbaikan terpisah (§9A 142).`
- **ID baru:** `TOMBOL PEMILIH: tombol + kunci i18n 'btnShamsAlsulaimi' ditambahkan pada perbaikan pemilih Gelombang 11 (E2); cacat §9A 142 tidak terulang.`
- **EN lama:** `UI note: this payload is a data layer only; the model-picker button is a separate fix (§9A 142).`
- **EN baru:** `SELECTOR BUTTON: the button + i18n key 'btnShamsAlsulaimi' were added in the Wave 11 selector fix (E2); the §9A 142 defect is not repeated.`
- **AR lama:** `ملاحظة الواجهة: هذه الحمولة طبقة بيانات فحسب؛ وزر اختيار النموذج إصلاح مستقل (§9A 142).`
- **AR baru:** `زر الاختيار: أُضيف الزر + مفتاح i18n 'btnShamsAlsulaimi' في إصلاح المحدد في الموجة 11 (E2) حتى لا يتكرر عيب §9A البند 142.`

Sisa 40 model mengikuti pola yang sama persis (hanya kunci `btn...` dan — untuk AR A1 — angka `البند` yang berbeda); seluruhnya tercantum di payload dengan string lama/baru persis per bahasa.

## 6. Pernyataan kesiapan paket

- [x] **String lama tepat 1× per blok model, per bahasa, untuk semua 43 model** — diverifikasi dengan parser JS-string atas `modelNote` tiap blok DAN atas seluruh teks blok model (tidak ada kemunculan kedua di segmen/catatan lain). Asersi ini memungkinkan Koordinator menerapkan via `artifact.edit` dengan jangkar klausa eksak di dalam blok model yang diekstrak — sesuai pelajaran AGENTS.md, **tidak ada jangkar `RING_FOR_SURAH[N]` yang diasumsikan atau dipakai**.
- [x] **Tidak ada ambiguitas**: tiap entri payload memuat kunci model, kunci `btn...` terverifikasi, string lama persis dan string baru persis per bahasa; varian AR (A1 dengan angka `البند`-nya / A2 / pengecualian) dicantumkan eksplisit per model.
- [x] **Kunci `btn...` terverifikasi** untuk ke-43 model (4× di live: switcher + 3 label i18n).
- [x] **Tidak ada model lain yang terlewat**: pemindaian global `tombol pemilih` = 43× (42 standar + 1 shamsAlsulaimi); `TOMBOL PEMILIH` = 4× (hanya yang sudah diperbaiki); tidak ada redaksi kedaluwarsa lain di luar 43 model ini.
- [x] **Lingkup terjaga**: hanya klausa kedaluwarsa yang diganti; kalimat penutup `Keputusan pengguna ... (§9A butir NNN).` dan seluruh isi `modelNote` lainnya tidak disentuh; status/rentang/hero/segmen tidak berubah.

## 7. Hitungan sesudah penerapan (yang diharapkan — bila menyimpang, hentikan dan laporkan)

| Pemeriksaan | Sebelum | Sesudah (harap) |
|---|---|---|
| ID standar `Lapisan data saja; tombol pemilih = perbaikan terpisah` | 42× | **0×** |
| EN standar `Data layer only; the selector button is a separate fix` | 42× | **0×** |
| AR A1 `طبقة بيانات فحسب؛ وزر الاختيار إصلاح منفصل` | 31× | **0×** |
| AR A2 `طبقة بيانات فقط؛ وزر الاختيار إصلاح مستقل` | 11× | **0×** |
| shams `Catatan UI: payload ini lapisan data saja` / `UI note: this payload is a data layer only` / `ملاحظة الواجهة: هذه الحمولة طبقة بيانات فحسب` | 1× tiap bahasa | **0×** |
| `TOMBOL PEMILIH` | 4× | **47×** |
| `SELECTOR BUTTON` | 4× | **47×** |
| `زر الاختيار:` | 4× | **47×** |
| `cacat §9A 142 tidak terulang` | 4× | **47×** |
| Tiap kunci `btn<Key>` | 4× | **7×** |
| Literal `§9A 142` | 96× | **95×** (hanya literal AR-B shams yang hilang; ID/EN net 0 karena klausa baru juga memuatnya; sisa 1× adalah sitasi pasangan `waqiahIslahi` ID — lihat §8) |
| `§9A البند 142` | 41× | **49×** (43 klausa baru AR + 4 yang sudah live + 2 sitasi lain yang tetap — lihat §8) |

## 8. Catatan batas & hal yang TIDAK disentuh paket ini

- **Dua sitasi `§9A 142` yang sah dan tetap ada sesudah penerapan** (jangan 'diperbaiki' saat verifikasi): (1) catatan pasangan `waqiahIslahi` — ID `QS 57 menyatakan QS 56 pasangannya (§9A 142)` dan AR `السورة 57 تذكر أن السورة 56 زوجها (§9A البند 142)` — ini sitasi dossier pasangan, bukan klausa tombol; (2) sitasi keputusan `hadidIslahi` — `Keputusan pengguna 2026-12-02 (§9A butir 142)` / `User decision 2026-12-02 (§9A item 142)` / `قرار المستخدم 2026-12-02 (§9A البند 142)` — `hadidIslahi` tidak memuat klausa tombol kedaluwarsa sama sekali, jadi tidak ada yang diganti di model itu.
- **Perintah verifikasi aman-kode-keluar** (nilai dari hitungan/output, bukan exit code — `grep -c` keluar 1 bila 0 kecocokan, dan itu hasil yang diharapkan untuk string lama):

```bash
F=~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html  # atau berkas hasil artifact.edit
grep -c 'Lapisan data saja; tombol pemilih = perbaikan terpisah' "$F" || true   # harap 0
grep -c 'Data layer only; the selector button is a separate fix' "$F" || true   # harap 0
grep -c 'طبقة بيانات فحسب؛ وزر الاختيار إصلاح منفصل' "$F" || true   # harap 0
grep -c 'طبقة بيانات فقط؛ وزر الاختيار إصلاح مستقل' "$F" || true   # harap 0
grep -c 'Catatan UI: payload ini lapisan data saja' "$F" || true   # harap 0
grep -c 'UI note: this payload is a data layer only' "$F" || true   # harap 0
grep -c 'ملاحظة الواجهة: هذه الحمولة طبقة بيانات فحسب' "$F" || true   # harap 0
grep -c 'TOMBOL PEMILIH' "$F" || true   # harap 47
grep -c 'SELECTOR BUTTON' "$F" || true   # harap 47
grep -c 'زر الاختيار:' "$F" || true   # harap 47
grep -c 'cacat §9A 142 tidak terulang' "$F" || true   # harap 47
grep -c '§9A 142' "$F" || true   # harap 95
grep -c '§9A البند 142' "$F" || true   # harap 49
```

- Tim D **tidak** mengedit prototipe/standar, tidak push GitHub, tidak mengubah status model, dan tidak mengarang kalimat baru di luar pola `nisaIslahi`/`rahmanIslahi` yang sudah live. Satu-satunya keputusan faktual yang dipakai: tombol ke-43 model ditambahkan pada perbaikan pemilih Gelombang 11 (E2) — konsisten dengan catatan perbaikan E2 (84 tombol ditambahkan, termasuk `shamsAlsulaimi`; semua 204 model dapat dipilih).

## 9. Berkas yang dihasilkan

- Laporan ini: `hidden_files/tim-d-gel13-butir4-2026-12-08.md`
- Payload penggantian: `hidden_files/payload-butir4-tombol-2026-12-08.txt` (624 baris, 52.240 byte, 43 entri × 3 bahasa, masing-masing LAMA + BARU persis)

