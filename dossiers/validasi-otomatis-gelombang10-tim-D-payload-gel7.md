# Validasi Otomatis — Gelombang 10, Tim D: Payload Terjemahan 20 Model Islahi Gelombang 7 + Daftar Koreksi 14 Model Lama

**Tanggal:** 2026-12-02 · **Status: proposal-only** (tidak ada edit prototipe, tanpa push GitHub, tanpa email, tanpa Agent37, tanpa butir §9A — penomoran di tangan koordinator sintesis).
**Workspace:** `~/workspace/goals/qur-an-corpus-lab/hidden_files/`
**Baseline:** hero 200, hijau 135, DRAF 63, §9A terakhir 222.

## 1. Ringkasan eksekutif

| Butir | Hasil |
|---|---|
| Model target (`trans` kosong) terisi | **20/20** |
| Segmen terisi | **100/100** (200 string `trans.id` + `trans.en`; `trans.ar` tetap `""`) |
| Segmen tidak terisi | **0** |
| Normalisasi (artefak Tanzil) | **0 instans** di semua 20 surah target |
| Round-trip per surah (partisi tanpa kehilangan) | **20/20 lolos** |
| Byte-identitas payload vs blok live | **lolos** — diff hanya pada baris `trans` (100) + baris `modelNote` (20) |
| `node --check` berkas JS berisi 20 blok payload | **lolos** |
| Perbandingan koreksi 14 model lama | **124** perbandingan (62 segmen × 2 bahasa): COCOK 4, COCOK-KUTIP 1, COCOK-ISI 12, HAMPIR 14, BEDA-SEDANG 35, BEDA-BESAR 58 |

**Koreksi terhadap angka brief:** brief menulis total segmen “7+5+5+6+9+4+6+4+6+3+2+6+2+3+8+4+6+5+4+5 = 104”. Penjumlahan yang benar atas deret yang sama adalah **100**, dan angka itu cocok dengan tiga sumber independen: blok live tiap model, inventaris koordinator (`w10-inventaris-trans-target.json`), dan hitungan segmen payload ini. Tidak ada segmen yang hilang — angka 104-nya yang keliru hitung, bukan cakupannya.

## 2. Acuan dan metode

| Acuan | Berkas | SHA-256 | Isi |
|---|---|---|---|
| ID — Kemenag 2019 (PDF resmi Pustaka Lajnah, LPMQ) | `hidden_files/terjemahan-kemenag2019-per-ayat.txt` | `a580c35ae8196a765e50ce634b7da2ef017955cc511bcdb735b6e8132c643f7a` | 6.236 ayat, urutan Tanzil |
| EN — Saheeh International (Tanzil `en.sahih`) | `hidden_files/terjemahan-saheeh-per-ayat.txt` | `84ba3ca605427b0c40b4d6238f81a227ee712dc0f3b8a8e88626bcca7f41a8f0` | 6.236 ayat, urutan Tanzil |

Dibaca dulu: `sumber-terjemahan-gelombang10.md` (Tim A), `w10-inventaris-trans-target.json`, `w10-inventaris-trans-saudara.json`. Keputusan koordinator yang mengikat diterapkan: EN diiris dari Saheeh verbatim (Tanzil `en.sahih`, bukan Quran.com resource 20); ID diiris dari Kemenag 2019 verbatim; setiap segmen lama yang string live-nya berbeda dari acuan verbatim masuk daftar koreksi (§6) — koreksinya sendiri usulan §9A terpisah, bukan diterapkan di payload ini. Yang dilarang tidak dipakai: Quran.com resource 33 / Tanzil `id.indonesian`, Quran.com resource 20, Bimas, string live sebagai acuan.

**Cara mengiris (per segmen):** `trans.id` = gabungan teks ID acuan per-ayat dalam rentang segmen (satu spasi antar-ayat), dibungkus kutip kurva `“…”` + sitasi `(a–b)` untuk rentang dan `(a)` untuk satu ayat (mengikuti konvensi live `alaIslahi` dan segmen satu-ayat live, mis. `alaqIslahi` 96:19 `(19)`); `trans.en` sama dari acuan EN; `trans.ar` tetap `""`. Tanda baca tiap ayat dipakai verbatim dari acuan (termasuk titik akhir ayat bila ada); tidak ada titik yang ditambah/dihapus. Tanda kutip lurus `"` di dalam string EN di-escape menjadi `\"` sesuai konvensi string JS live (540 kemunculan `\"` di live) — escape JS ini, bukan perubahan terjemahan; string hasil evaluasi JS sama persis dengan acuan.

**Kalimat terjemahan di `modelNote` (3 locale):** kalimat lama “Terjemahan belum diisi … / Translation not yet filled … / الترجمة لم تُملأ بعد …” (dengan varian per model, termasuk varian “tidak dapat diiris ulang” pada `mulkIslahi`, `haqqahIslahi`, `muddaththirIslahi`, `takwirIslahi`, `mutaffifinIslahi`, `burujIslahi`) diganti — tepat satu kali per locale — dengan:

- ID: “TERJEMAHAN: diiris verbatim per-ayat dari terjemahan Kemenag 2019 (PDF resmi Pustaka Lajnah, LPMQ) dan Saheeh International (Tanzil en.sahih) — terverifikasi terhadap acuan per-ayat Gelombang 10.”
- EN: “TRANSLATION: sliced verbatim verse-by-verse from the Kemenag 2019 translation (official Pustaka Lajnah PDF, LPMQ) and Saheeh International (Tanzil en.sahih) — verified against the Wave 10 per-verse reference files.”
- AR: “الترجمة: مقتطعة حرفيًا آيةً بآية من ترجمة Kemenag 2019 (ملف PDF الرسمي لمكتبة اللجنة، LPMQ) وSaheeh International (Tanzil en.sahih) — وقد تحقَّق منها مقابل ملفَّي مرجع الآيات في الموجة 10.”

Sisa `modelNote` (termasuk nomor butir §9A tiap model) tidak disentuh. Tidak ada klausa normalisasi di kalimat itu karena normalisasi berjumlah 0 (§5).

## 3. Payload per model (20 berkas)

Blok live tiap model diekstrak utuh dari `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/.space-build/index.html` (build 2026-12-02 23:02) dan terbukti identik byte-per-byte dengan berkas `payload-prototipe-<kunci>-2026-12-02.txt` lama (kecuali koma pemisah objek di akhir blok live — berkas payload berakhir `}` + baris baru, seperti berkas lama). Rentang live cocok 20/20 dengan inventaris koordinator; tiap model mempartisi surahnya penuh tanpa celah/tumpang-tindih (mulai ay. 1, berakhir di ay. terakhir surah).

| Model | QS | Segmen | Rentang segmen | Normalisasi | Berkas payload |
|---|---|---|---|---|---|
| `zukhrufIslahi` | 43 | 7/7 | 43:1–8, 43:9–15, 43:16–25, 43:26–28, 43:29–45, 43:46–65, 43:66–89 | 0 | `payload-w10-trans-zukhrufIslahi.txt` |
| `jathiyahIslahi` | 45 | 5/5 | 45:1–6, 45:7–11, 45:12–15, 45:16–20, 45:21–37 | 0 | `payload-w10-trans-jathiyahIslahi.txt` |
| `ahqafIslahi` | 46 | 5/5 | 46:1–14, 46:15–20, 46:21–28, 46:29–32, 46:33–35 | 0 | `payload-w10-trans-ahqafIslahi.txt` |
| `muhammadIslahi` | 47 | 6/6 | 47:1–3, 47:4–12, 47:13–15, 47:16–19, 47:20–31, 47:32–38 | 0 | `payload-w10-trans-muhammadIslahi.txt` |
| `fathIslahi` | 48 | 9/9 | 48:1–7, 48:8–10, 48:11–16, 48:17, 48:18–21, 48:22–25, 48:26, 48:27, 48:28–29 | 0 | `payload-w10-trans-fathIslahi.txt` |
| `hujuratIslahi` | 49 | 4/4 | 49:1–5, 49:6–10, 49:11–13, 49:14–18 | 0 | `payload-w10-trans-hujuratIslahi.txt` |
| `mujadalahIslahi` | 58 | 6/6 | 58:1–4, 58:5–8, 58:9–10, 58:11–12, 58:13, 58:14–22 | 0 | `payload-w10-trans-mujadalahIslahi.txt` |
| `hashrIslahi` | 59 | 4/4 | 59:1–4, 59:5–10, 59:11–17, 59:18–24 | 0 | `payload-w10-trans-hashrIslahi.txt` |
| `mumtahinahIslahi` | 60 | 6/6 | 60:1–3, 60:4–7, 60:8–9, 60:10–11, 60:12, 60:13 | 0 | `payload-w10-trans-mumtahinahIslahi.txt` |
| `jumuahIslahi` | 62 | 3/3 | 62:1–4, 62:5–8, 62:9–11 | 0 | `payload-w10-trans-jumuahIslahi.txt` |
| `munafiqunIslahi` | 63 | 2/2 | 63:1–8, 63:9–11 | 0 | `payload-w10-trans-munafiqunIslahi.txt` |
| `taghabunIslahi` | 64 | 6/6 | 64:1–4, 64:5–7, 64:8–10, 64:11–13, 64:14–15, 64:16–18 | 0 | `payload-w10-trans-taghabunIslahi.txt` |
| `talaqIslahi` | 65 | 2/2 | 65:1–7, 65:8–12 | 0 | `payload-w10-trans-talaqIslahi.txt` |
| `tahrimIslahi` | 66 | 3/3 | 66:1–5, 66:6–8, 66:9–12 | 0 | `payload-w10-trans-tahrimIslahi.txt` |
| `mulkIslahi` | 67 | 8/8 | 67:1–5, 67:6–11, 67:12–14, 67:15–18, 67:19–21, 67:22–24, 67:25–27, 67:28–30 | 0 | `payload-w10-trans-mulkIslahi.txt` |
| `haqqahIslahi` | 69 | 4/4 | 69:1–12, 69:13–18, 69:19–37, 69:38–52 | 0 | `payload-w10-trans-haqqahIslahi.txt` |
| `muddaththirIslahi` | 74 | 6/6 | 74:1–10, 74:11–17, 74:18–25, 74:26–31, 74:32–48, 74:49–56 | 0 | `payload-w10-trans-muddaththirIslahi.txt` |
| `takwirIslahi` | 81 | 5/5 | 81:1–6, 81:7–14, 81:15–21, 81:22–26, 81:27–29 | 0 | `payload-w10-trans-takwirIslahi.txt` |
| `mutaffifinIslahi` | 83 | 4/4 | 83:1–6, 83:7–17, 83:18–28, 83:29–36 | 0 | `payload-w10-trans-mutaffifinIslahi.txt` |
| `burujIslahi` | 85 | 5/5 | 85:1–4, 85:5–11, 85:12–16, 85:17–18, 85:19–22 | 0 | `payload-w10-trans-burujIslahi.txt` |

**Total: 100/100 segmen terisi; 0 segmen tidak terisi.** Segmen satu ayat memakai sitasi `(a)`: `fathIslahi` 48:17, 48:26, 48:27; `mumtahinahIslahi` 60:12; `mujadalahIslahi` 58:13.

## 4. Verifikasi payload (semua lolos)

Skrip verifikasi independen (baca ulang berkas payload dari disk, bukan dari memori build):

1. **`node --check` lolos** pada berkas JS rakitan berisi ke-20 blok payload (`const RING_MODELS = { … };`).
2. **Evaluasi JS lolos:** 20 model, 100 segmen, 100 `trans.id` terisi, 100 `trans.en` terisi, 100 `trans.ar` kosong (`""`).
3. **Cocok persis vs acuan: 200/200.** Setiap `trans.id`/`trans.en` payload (sesudah buang kutip kurva + sitasi, dan unescape `\"` → `"`) sama persis dengan gabungan ayat acuan dalam rentangnya.
4. **Round-trip per surah: 20/20.** Gabungan teks per-ayat acuan untuk semua segmen model (tanpa kutip/sitasi) sama persis dengan seluruh ayat acuan surah itu — partisi tanpa kehilangan, tanpa duplikasi.
5. **Byte-identitas vs blok live: lolos.** Per model, jumlah baris yang berbeda antara payload dan blok live tepat `nSeg + 1` (n baris `trans` + 1 baris `modelNote`); tidak ada baris lain yang berubah. Perintah diff/grep dipakai exit-code-safe (nilai dari hitungan/output, bukan dari exit code).
6. **Kalimat `modelNote` baru muncul tepat 1× per locale** di tiap berkas; tidak ada sisa frasa “belum diisi / BELUM DIISI / NOT BEEN FILLED IN / لم تُملأ بعد / لم تُعبَّأ بعد” di payload mana pun.
7. **Berkas lama tidak disentuh:** `payload-prototipe-*.txt` lama tidak ditulis ulang; prototipe (`index.html`) hanya dibaca.

Per model (baris diff = segmen + 1 modelNote; trans cocok persis vs acuan):

| Model | Baris diff | Trans cocok | Round-trip |
|---|---|---|---|
| `zukhrufIslahi` | 8 | 14/14 | QS 43 lolos |
| `jathiyahIslahi` | 6 | 10/10 | QS 45 lolos |
| `ahqafIslahi` | 6 | 10/10 | QS 46 lolos |
| `muhammadIslahi` | 7 | 12/12 | QS 47 lolos |
| `fathIslahi` | 10 | 18/18 | QS 48 lolos |
| `hujuratIslahi` | 5 | 8/8 | QS 49 lolos |
| `mujadalahIslahi` | 7 | 12/12 | QS 58 lolos |
| `hashrIslahi` | 5 | 8/8 | QS 59 lolos |
| `mumtahinahIslahi` | 7 | 12/12 | QS 60 lolos |
| `jumuahIslahi` | 4 | 6/6 | QS 62 lolos |
| `munafiqunIslahi` | 3 | 4/4 | QS 63 lolos |
| `taghabunIslahi` | 7 | 12/12 | QS 64 lolos |
| `talaqIslahi` | 3 | 4/4 | QS 65 lolos |
| `tahrimIslahi` | 4 | 6/6 | QS 66 lolos |
| `mulkIslahi` | 9 | 16/16 | QS 67 lolos |
| `haqqahIslahi` | 5 | 8/8 | QS 69 lolos |
| `muddaththirIslahi` | 7 | 12/12 | QS 74 lolos |
| `takwirIslahi` | 6 | 10/10 | QS 81 lolos |
| `mutaffifinIslahi` | 5 | 8/8 | QS 83 lolos |
| `burujIslahi` | 6 | 10/10 | QS 85 lolos |

## 5. Temuan dan catatan

1. **Jumlah segmen brief keliru (104 → 100).** Lihat §1 — deret per-model di brief sendiri berjumlah 100; live, inventaris, dan payload ketiganya 100. Bukan kehilangan cakupan.
2. **Normalisasi: 0 instans di semua 20 surah target.** Ketiga artefak Tanzil `en.sahih` yang diizinkan — `al- Masjid` → `al-Masjid`, `Allah 's` → `Allah's`, spasi hilang sebelum tanda kutip buka — tidak muncul satu pun di QS 43, 45–49, 58–60, 62–67, 69, 74, 81, 83, 85. Karena itu tidak ada normalisasi yang diterapkan dan tidak ada klausa normalisasi di `modelNote`. (Pemeriksaan pola kutip mencakup huruf maupun tanda baca tepat sebelum `"` + huruf kapital.)
3. **Kirks acuan dipertahankan verbatim (bukan dinormalisasi).** Contoh: QS 43:13 EN “`…and say. "Exalted is He who has subjected this to us…`” — titik sesudah “say” dan kutip yang membentang 43:13–14 adalah isi berkas `en.sahih` apa adanya; pola itu tidak masuk daftar normalisasi yang diizinkan, jadi dibiarkan. QS 43:26–27 EN juga membiarkan kutip ujaran Ibrahim membentang dua ayat — sama seperti pola kutip membentang 5:20–21 yang dicatat Tim A.
4. **Tanda RLM (U+200F) di `modelNote` AR live.** 14 model (`mujadalahIslahi` s.d. `burujIslahi`, kecuali 6 pertama) memakai RLM di dalam kalimat terjemahan AR lama (mis. “Kemenag ‏2019”, “Saheeh International‏.”); pola pengganti dibuat toleran terhadap RLM itu. Satu RLM tersisa di payload `muddaththirIslahi` — pada teks yang TIDAK diganti (“StRBS ‏37”), dipertahankan byte-identik sebagai bagian dari `modelNote` asli.
5. **Berkas payload tim saudara.** Di direktori yang sama sudah ada 37 berkas `payload-w10-trans-*.txt` lain (model Islahi di luar 20 target Tim D, ditulis 2026-12-02 23:58 oleh tim Gelombang 10 lain) — total 57 berkas. Tim D hanya menulis 20 berkasnya sendiri (23:59:18) dan tidak menyentuh 37 berkas itu.
6. **Inventaris saudara (`w10-inventaris-trans-saudara.json`) tidak dipakai untuk koreksi** — isinya model-model saudara per surah target, bukan 14 model lama Gelombang 7; daftar koreksi §6 dibangun langsung dari blok live 14 model itu.

## 6. Daftar koreksi — 14 model Gelombang 7 yang sudah terisi `trans`

**Metode:** tiap segmen terisi (62 segmen × 2 bahasa = 124 perbandingan) dibandingkan dengan gabungan ayat acuan dalam rentangnya. String live dibersihkan dulu dari kutip kurva luar `“…”` dan sitasi akhir `(a–b)`/`(a)` (semua 124 string live punya sitasi akhir; pola sitasi konsisten), lalu unescape `\"` → `"`. Rasio kata = `difflib.SequenceMatcher` atas kata (autojunk=False); rasio isi = rasio yang sama sesudah buang semua tanda baca + huruf kecil. **Kelas:** COCOK = identik persis; COCOK-KUTIP = identik sesudah samakan gaya kutip kurva↔lurus; COCOK-ISI = rasio isi 1,00 (isi kata identik, hanya tanda baca/kapitalisasi); HAMPIR = rasio isi ≥0,95; BEDA-SEDANG = 0,80–0,95; BEDA-BESAR = <0,80. **Tidak ada blok live yang diubah** — ini daftar koreksi saja; string acuan pengganti lengkap (live + acuan utuh per segmen) ada di berkas pendamping `koreksi-w10-trans-gel7.json` (124 records). Koreksi live itu sendiri adalah usulan §9A terpisah di sintesis, bukan diterapkan di sini.

### 6.1 Ringkasan per model

| Model | QS | Segmen | COCOK | COCOK-KUTIP | COCOK-ISI | HAMPIR | BEDA-SEDANG | BEDA-BESAR |
|---|---|---|---|---|---|---|---|---|
| `naziatIslahi` | 79 | 6 | 0 | 0 | 2 | 3 | 4 | 3 |
| `dukhanIslahi` | 44 | 4 | 1 | 1 | 4 | 2 | 0 | 0 |
| `saffIslahi` | 61 | 4 | 1 | 0 | 2 | 1 | 3 | 1 |
| `muzzammilIslahi` | 73 | 3 | 0 | 0 | 1 | 2 | 2 | 1 |
| `qiyamahIslahi` | 75 | 5 | 1 | 0 | 2 | 2 | 4 | 1 |
| `dahrIslahi` | 76 | 4 | 1 | 0 | 1 | 2 | 0 | 4 |
| `infitarIslahi` | 82 | 5 | 0 | 0 | 0 | 0 | 4 | 6 |
| `inshiqaqIslahi` | 84 | 4 | 0 | 0 | 0 | 0 | 2 | 6 |
| `tariqIslahi` | 86 | 5 | 0 | 0 | 0 | 0 | 2 | 8 |
| `fajrIslahi` | 89 | 5 | 0 | 0 | 0 | 0 | 5 | 5 |
| `baladIslahi` | 90 | 4 | 0 | 0 | 0 | 0 | 1 | 7 |
| `laylIslahi` | 92 | 5 | 0 | 0 | 0 | 0 | 3 | 7 |
| `alaqIslahi` | 96 | 5 | 0 | 0 | 0 | 2 | 4 | 4 |
| `bayyinahIslahi` | 98 | 3 | 0 | 0 | 0 | 0 | 1 | 5 |

| **Total** | | **62** | **4** | **1** | **12** | **14** | **35** | **58** |

Per bahasa: **ID** (62 perbandingan) — COCOK 0, COCOK-KUTIP 1, COCOK-ISI 1, HAMPIR 2, BEDA-SEDANG 27, BEDA-BESAR 31. **EN** (62 perbandingan) — COCOK 4, COCOK-KUTIP 0, COCOK-ISI 11, HAMPIR 12, BEDA-SEDANG 8, BEDA-BESAR 27.

**Pola utama yang terbaca dari daftar ini:**

- **ID hampir semuanya redaksi lama, bukan Kemenag 2019 verbatim** (58/62 menyimpang sedang/besar) — konsisten dengan temuan Tim A §6 untuk QS 87/91. Contoh: `naziatIslahi` 79:1–5 ID memakai “(malaikat-malaikat) … dengan cepat” / “mendahului dengan kencang” di tempat acuan “(malaikat) yang cepat (menunaikan tugasnya) dengan mudah” / “(malaikat) yang bergegas (melaksanakan perintah Allah) dengan cepat”; `naziatIslahi` 79:6–14 ID menyisipkan “(Sungguh, kamu akan dibangkitkan)” yang tidak ada di acuan.
- **EN terbagi dua kelompok.** (a) Enam model pertama (`naziatIslahi`, `dukhanIslahi`, `saffIslahi`, `muzzammilIslahi`, `qiyamahIslahi`, `dahrIslahi`) EN-nya Saheeh yang dirapikan kalimatnya — isi kata hampir identik (rasio isi 0,94–1,00), bedanya tanda baca akhir ayat, “And” kapital → “and” kecil, dan penghilangan glosa `[by]`/`[each]`; contoh `naziatIslahi` 79:15–26 EN rasio isi 1,00. (b) Delapan model sisanya (`infitarIslahi`, `inshiqaqIslahi`, `tariqIslahi`, `fajrIslahi`, `baladIslahi`, `laylIslahi`, `alaqIslahi`, `bayyinahIslahi`) EN-nya parafrase/redaksi lain yang jauh dari Saheeh Tanzil — contoh `baladIslahi` 90:5–7 EN “Does man think no one has power over him? … I have spent abundant wealth.” vs acuan “Does he think that never will anyone overcome him? He says, \"I have spent wealth in abundance.\" …”; `inshiqaqIslahi` 84:1–5 EN “listens to its Lord — as it must” vs acuan “has responded to its Lord and was obligated [to do so]”.
- **Empat yang COCOK persis:** `dukhanIslahi` 44:58–59 EN, `saffIslahi` 61:1–4 EN, `qiyamahIslahi` 75:20–25 EN, `dahrIslahi` 76:1–3 EN. Satu COCOK-KUTIP: `dukhanIslahi` 44:58–59 ID — bedanya hanya gaya apostrof (`Al-Qur’an` kurva di live vs lurus di acuan).
- **Cacat format kecil (bukan isi):** 5 string live diawali huruf kecil (`inshiqaqIslahi` 84:1–5 ID+EN, 84:6–15 ID, 84:22–25 ID+EN) — awal kalimat tidak kapital. 25 string live memakai pemisah “ — ” antar-ayat (dicatat di ringkasan tiap segmen bila relevan).
- **Sitasi:** semua 124 string live sudah memakai sitasi akhir `(a–b)`/`(a)` yang benar rentangnya — tidak ada koreksi sitasi.

### 6.2 Rincian per segmen (124 perbandingan)

Kolom “Ringkasan perbedaan” mengutip kata-kata yang berubah dari kedua sisi (live → acuan); string lengkap live + acuan ada di `koreksi-w10-trans-gel7.json`.

#### `naziatIslahi` (QS 79)

| Ref | Bhs | Rasio kata | Rasio isi | Klasifikasi | Ringkasan perbedaan (live → acuan) |
|---|---|---|---|---|---|
| 79:1–5 | id | 0.395 | 0.526 | BEDA-BESAR | “(malaikat-malaikat)” → “(malaikat)”; “(nyawa)” → “(nyawa orang kafir)”; “keras. Dan (malaikat-malaikat)” → “keras, demi (malaikat)”; “(nyawa)” → “(nyawa orang mukmin)”; “lembut. Dan (malaikat-malaikat)” → “lembut, demi (malaikat)”; “turun dari langit” → “cepat (menunaikan tugasnya) dengan mudah, (malaikat) yang bergegas (melaksanakan perintah Allah)”; …(masih ada perbedaan lain) |
| 79:1–5 | en | 0.694 | 0.972 | HAMPIR | “violence, and” → “violence And [by]”; “ease, and” → “ease And [by]”; “swimming, and” → “swimming And”; “race, and” → “race And”; “each matter.” → “[each] matter,” |
| 79:6–14 | id | 0.477 | 0.658 | BEDA-BESAR | “(Sungguh, kamu” → “(kamu benar-benar”; “mengguncangkan alam,” → “mengguncang (alam semesta). (Tiupan pertama) itu diiringi oleh”; “kedua mengikutinya.” → “kedua.”; “takut,” → “sangat takut;”; “tunduk. (Orang-orang kafir)” → “tertunduk. Mereka (di dunia)”; “'Apakah” → ““Apakah”; …(masih ada perbedaan lain) |
| 79:6–14 | en | 0.849 | 0.945 | BEDA-SEDANG | “there” → “There”; “their” → “Their”; “say, 'Will” → “are [presently] saying, "Will”; “had been” → “should be”; “bones?'” → “bones?”; “'That,” → “"That,”; …(masih ada perbedaan lain) |
| 79:15–26 | id | 0.594 | 0.831 | BEDA-SEDANG | “Sudahkah sampai” → “Sudah sampaikah”; “(Muhammad)” → “(Nabi Muhammad)”; “Ketika” → “(Ingatlah) ketika”; “memanggilnya” → “menyeru dia (Musa)”; “lembah Tuwa; (Allah berfirman), 'Pergilah” → “Lembah Tuwa, “Pergilah”; “Fir'aun!” → “Fir‘aun!”; …(masih ada perbedaan lain) |
| 79:15–26 | en | 0.914 | 1.000 | COCOK-ISI | Hanya tanda baca/kapitalisasi/gaya kutip; isi kata identik. |
| 79:27–33 | id | 0.537 | 0.704 | BEDA-BESAR | “penciptaanmu” → “penciptaan kamu”; acuan tambah (tak ada di live): “telah”; “bangunannya” → “bangunannya,”; “menyempurnakannya, dan” → “menyempurnakannya.”; “gelap gulita,” → “(gelap gulita)”; “terang benderang. Dan” → “(terang benderang). Setelah itu,”; …(masih ada perbedaan lain) |
| 79:27–33 | en | 0.941 | 0.983 | HAMPIR | “He” → “Allah”; “and” → “And”; “— as” → “As” |
| 79:34–41 | id | 0.693 | 0.866 | BEDA-SEDANG | “Maka” → “Maka,”; “yang sangat besar” → “terbesar”; “kiamat)” → “Kiamat)”; “(ketika)” → “(itu)”; live hapus/hilang di acuan: “akan”; “dikerjakannya,” → “dikerjakannya”; …(masih ada perbedaan lain) |
| 79:34–41 | en | 0.882 | 1.000 | COCOK-ISI | Hanya tanda baca/kapitalisasi/gaya kutip; isi kata identik. Live memakai pemisah “ — ” antar-ayat. |
| 79:42–46 | id | 0.684 | 0.825 | BEDA-SEDANG | “(Muhammad)” → “(Nabi Muhammad)”; “'Kapankah terjadinya?' Siapakah” → ““Kapankah terjadinya?” Untuk apa”; “(sehingga) dapat” → “perlu”; “(waktunya)?” → “(waktu)-nya?”; “kesudahannya” → “kesudahan”; “waktunya).” → “waktu)-nya.”; …(masih ada perbedaan lain) |
| 79:42–46 | en | 0.937 | 0.984 | HAMPIR | “you” → “you, [O Muhammad],”; “'When” → “when”; “arrival?'” → “arrival?” |

#### `dukhanIslahi` (QS 44)

| Ref | Bhs | Rasio kata | Rasio isi | Klasifikasi | Ringkasan perbedaan (live → acuan) |
|---|---|---|---|---|---|
| 44:1–16 | id | 0.939 | 1.000 | COCOK-ISI | Hanya tanda baca/kapitalisasi/gaya kutip; isi kata identik. |
| 44:1–16 | en | 0.943 | 1.000 | COCOK-ISI | Hanya tanda baca/kapitalisasi/gaya kutip; isi kata identik. Live memakai pemisah “ — ” antar-ayat. |
| 44:17–33 | id | 0.925 | 0.984 | HAMPIR | “Fir'aun” → “Fir‘aun”; “mereka: ‘Kembalikanlah” → “mereka. (Musa berkata,) “Kembalikanlah”; “Tuhanku).’” → “Tuhanku).””; “Tuhannya, ‘Sesungguhnya” → “Tuhannya (seraya berkata,) “Sesungguhnya”; “pendurhaka.’” → “pendurhaka.””; “‘Berjalanlah” → ““Oleh karena itu, berjalanlah”; …(masih ada perbedaan lain) |
| 44:17–33 | en | 0.934 | 1.000 | COCOK-ISI | Hanya tanda baca/kapitalisasi/gaya kutip; isi kata identik. Live memakai pemisah “ — ” antar-ayat. |
| 44:34–57 | id | 0.953 | 0.988 | HAMPIR | “‘Tidak” → ““Tidak”; “benar.’” → “benar.””; “pendurhaka.” → “pendusta.”; “Maha Perkasa” → “Mahaperkasa”; “dosa — (zaqum” → “dosa. (Zaqum”; “‘Peganglah” → “Peganglah”; …(masih ada perbedaan lain) |
| 44:34–57 | en | 0.931 | 1.000 | COCOK-ISI | Hanya tanda baca/kapitalisasi/gaya kutip; isi kata identik. Live memakai pemisah “ — ” antar-ayat. |
| 44:58–59 | id | 0.955 | 1.000 | COCOK-KUTIP | Hanya tanda baca/kapitalisasi/gaya kutip; isi kata identik. |
| 44:58–59 | en | 1.000 | 1.000 | COCOK | Identik dengan acuan. |

#### `saffIslahi` (QS 61)

| Ref | Bhs | Rasio kata | Rasio isi | Klasifikasi | Ringkasan perbedaan (live → acuan) |
|---|---|---|---|---|---|
| 61:1–4 | id | 0.866 | 0.882 | BEDA-SEDANG | “Allah;” → “Allah.”; “Maha Perkasa” → “Mahaperkasa”; “Maha Bijaksana.” → “Mahabijaksana.”; “dibenci” → “besarlah kemurkaan”; “jika” → “bahwa”; “apa-apa” → “apa”; …(masih ada perbedaan lain) |
| 61:1–4 | en | 1.000 | 1.000 | COCOK | Identik dengan acuan. |
| 61:5–9 | id | 0.752 | 0.861 | BEDA-SEDANG | “Dan (ingatlah)” → “(Ingatlah)”; “'Wahai” → ““Wahai”; “menyakitiku, padahal” → “menyakitiku? Padahal,”; “kepadamu?' Maka” → “kepadamu.” Maka,”; “kebenaran),” → “perintah Allah),”; “mereka.” → “mereka (dari kebenaran).”; …(masih ada perbedaan lain) |
| 61:5–9 | en | 0.944 | 0.987 | HAMPIR | “[mention]” → “[mention, O Muhammad],”; “'O” → “"O”; “you?'” → “you?"”; “'O” → “"O”; “Ahmad.'” → “Ahmad."”; “'This” → “"This”; …(masih ada perbedaan lain) |
| 61:10–13 | id | 0.829 | 0.891 | BEDA-SEDANG | “dapat” → “(dapat)”; “(Yaitu)” → “(Caranya)”; “Itulah yang” → “Yang demikian itu”; “bagi kamu” → “bagimu”; “Niscaya” → “(Jika kamu beriman dan berjihad,) niscaya”; “memasukkan kamu” → “memasukkanmu”; …(masih ada perbedaan lain) |
| 61:10–13 | en | 0.990 | 1.000 | COCOK-ISI | Hanya tanda baca/kapitalisasi/gaya kutip; isi kata identik. Live memakai pemisah “ — ” antar-ayat. |
| 61:14 | id | 0.699 | 0.764 | BEDA-BESAR | live hapus/hilang di acuan: “telah”; “'Siapakah yang akan menjadi” → ““Siapakah para”; “(untuk menegakkan agama) Allah?' Pengikut-pengikutnya” → “menuju kepada (pertolongan) Allah?” Para pengikutnya”; “'Kamilah” → ““Kamilah”; “Allah.' Lalu” → “Allah.” Maka,”; “kafir. Maka” → “kufur. Lalu,”; …(masih ada perbedaan lain) |
| 61:14 | en | 0.933 | 1.000 | COCOK-ISI | Hanya tanda baca/kapitalisasi/gaya kutip; isi kata identik. |

#### `muzzammilIslahi` (QS 73)

| Ref | Bhs | Rasio kata | Rasio isi | Klasifikasi | Ringkasan perbedaan (live → acuan) |
|---|---|---|---|---|---|
| 73:1–14 | id | 0.702 | 0.809 | BEDA-SEDANG | “berselimut (Muhammad)! Bangunlah” → “berkelumun (Nabi Muhammad), bangunlah”; “separuhnya atau” → “seperduanya,”; “(separuh)” → “(seperdua)”; “Dan bacalah Al-Qur'an” → “Bacalah Al-Qur’an”; “Sungguh,” → “Sesungguhnya”; “(mengisi” → “(pengaruhnya terhadap”; …(masih ada perbedaan lain) |
| 73:1–14 | en | 0.984 | 1.000 | COCOK-ISI | Hanya tanda baca/kapitalisasi/gaya kutip; isi kata identik. |
| 73:15–19 | id | 0.603 | 0.767 | BEDA-BESAR | “Rasul (Muhammad) kepada kamu” → “rasul (Nabi Muhammad) kepadamu”; “terhadapmu,” → “atasmu,”; “Rasul” → “rasul”; “Fir'aun. Namun Fir'aun” → “Fir‘aun. Namun, Fir‘aun”; “Rasul itu, maka” → “rasul itu sehingga”; “Lalu” → “Lalu,”; …(masih ada perbedaan lain) |
| 73:15–19 | en | 0.980 | 0.980 | HAMPIR | “white-haired?” → “white- haired?” |
| 73:20 | id | 0.777 | 0.880 | BEDA-SEDANG | “(Muhammad)” → “(Nabi Muhammad)”; “menentukan batas-batas waktu” → “menghitungnya (secara terperinci waktu-waktu tersebut sehingga menyulitkanmu dalam melaksanakan salat malam). Maka, Dia kembali (memberi keringanan) kepadamu. Oleh karena”; live hapus/hilang di acuan: “maka Dia memberi keringanan kepadamu. Karena itu”; “apa” → “(ayat) Al-Qur’an”; “(bagimu) dari Al-Qur'an.” → “(bagimu).”; “Allah, dan” → “Allah serta”; …(masih ada perbedaan lain) |
| 73:20 | en | 0.969 | 0.981 | HAMPIR | “two-thirds” → “two thirds”; “it, so He” → “it and”; “–” → “-” |

#### `qiyamahIslahi` (QS 75)

| Ref | Bhs | Rasio kata | Rasio isi | Klasifikasi | Ringkasan perbedaan (live → acuan) |
|---|---|---|---|---|---|
| 75:1–6 | id | 0.791 | 0.923 | BEDA-SEDANG | “Kiamat, dan” → “Kiamat.”; “selalu” → “sangat”; “mengira,” → “mengira”; “(Bahkan)” → “Tentu, (bahkan)”; “Tetapi” → “Akan tetapi,”; “membuat” → “berbuat”; …(masih ada perbedaan lain) |
| 75:1–6 | en | 0.962 | 1.000 | COCOK-ISI | Hanya tanda baca/kapitalisasi/gaya kutip; isi kata identik. |
| 75:7–15 | id | 0.712 | 0.833 | BEDA-SEDANG | “Maka apabila” → “Apabila”; live hapus/hilang di acuan: “dan”; “dan” → “serta”; “'Ke” → ““Ke”; “lari?'” → “lari?””; “berlindung! Hanya” → “berlindung. (Hanya)”; …(masih ada perbedaan lain) |
| 75:7–15 | en | 0.972 | 1.000 | COCOK-ISI | Hanya tanda baca/kapitalisasi/gaya kutip; isi kata identik. |
| 75:16–19 | id | 0.514 | 0.676 | BEDA-BESAR | “Janganlah” → “Jangan”; “(Muhammad)” → “(Nabi Muhammad)”; “Al-Qur'an)” → “Al-Qur’an)”; “cepat-cepat (menguasai)nya.” → “tergesa-gesa (menguasai)-nya.”; “Kami yang akan mengumpulkannya (di dadamu)” → “tugas Kamilah untuk mengumpulkan (dalam hatimu)”; “Apabila” → “Maka, apabila”; …(masih ada perbedaan lain) |
| 75:16–19 | en | 0.961 | 0.980 | HAMPIR | live hapus/hilang di acuan: “it [i.e.,”; “Qur'an].” → “Qur'an.” |
| 75:20–25 | id | 0.734 | 0.835 | BEDA-SEDANG | “Bahkan” → “Bahkan,”; live hapus/hilang di acuan: “(manusia)”; “meninggalkan” → “mengabaikan”; “berseri-seri. Kepada Tuhanmulah mereka melihat. Dan wajah-wajah” → “berseri-seri (karena) memandang Tuhannya. Wajah-wajah”; “muram,” → “muram (karena)”; live hapus/hilang di acuan: “bahwa”; …(masih ada perbedaan lain) |
| 75:20–25 | en | 1.000 | 1.000 | COCOK | Identik dengan acuan. |
| 75:26–40 | id | 0.691 | 0.851 | BEDA-SEDANG | “ke” → “di”; “'Siapa” → ““Siapa”; “dapat menyembuhkan?' Dan dia” → “(dapat) menyembuhkan?” Dia pun”; “(kanan), kepada” → “(kanan). Kepada”; “dihalau. Karena dia (dahulu)” → “digiring. Dia”; live hapus/hilang di acuan: “mau”; …(masih ada perbedaan lain) |
| 75:26–40 | en | 0.950 | 0.993 | HAMPIR | “'Who” → “"Who”; “[him]?'” → “[him]?"”; “he [the” → “the”; “one]” → “one”; “he [the disbeliever]” → “the disbeliever” |

#### `dahrIslahi` (QS 76)

| Ref | Bhs | Rasio kata | Rasio isi | Klasifikasi | Ringkasan perbedaan (live → acuan) |
|---|---|---|---|---|---|
| 76:1–3 | id | 0.689 | 0.770 | BEDA-BESAR | “atas” → “kepada”; “satu” → “suatu”; “masa, sedang dia ketika itu” → “masa yang ia”; “Sungguh,” → “Sesungguhnya”; “bercampur (benih laki-laki dengan perempuan) yang” → “bercampur.”; “larangan), karena itu Kami jadikan dia” → “larangan) sehingga menjadikannya dapat”; …(masih ada perbedaan lain) |
| 76:1–3 | en | 1.000 | 1.000 | COCOK | Identik dengan acuan. |
| 76:4–22 | id | 0.618 | 0.736 | BEDA-BESAR | “Sungguh,” → “Sesungguhnya”; “belenggu” → “belenggu,”; “neraka yang menyala-nyala. Sungguh,” → “api (neraka) Sa‘ir (yang menyala-nyala). Sesungguhnya”; acuan tambah (tak ada di live): “(khamar)”; live hapus/hilang di acuan: “(berisi minuman)”; live hapus/hilang di acuan: “adalah”; …(masih ada perbedaan lain) |
| 76:4–22 | en | 0.963 | 0.991 | HAMPIR | “'We” → “"We”; “distressful.” → “distressful."”; “Day,” → “Day”; “[as] glass,” → “[as glass],”; “Salsabil.” → “Salsabeel.”; “[as]” → “[as beautiful as]”; …(masih ada perbedaan lain) |
| 76:23–28 | id | 0.674 | 0.787 | BEDA-BESAR | acuan tambah (tak ada di live): “benar-benar”; “Al-Qur'an” → “Al-Qur’an”; “(Muhammad)” → “(Nabi Muhammad)”; “Maka” → “Maka,”; “Tuhanmu,” → “Tuhanmu”; “janganlah engkau” → “jangan”; …(masih ada perbedaan lain) |
| 76:23–28 | en | 0.969 | 0.979 | HAMPIR | “remember” → “mention”; acuan tambah (tak ada di live): “[in prayer]”; “[Him]” → “Him” |
| 76:29–31 | id | 0.673 | 0.769 | BEDA-BESAR | live hapus/hilang di acuan: “(ayat-ayat)”; “suatu peringatan, maka barangsiapa” → “peringatan. Maka, siapa yang”; live hapus/hilang di acuan: “dia”; “Tetapi kamu” → “Kamu”; “mampu (menempuh jalan itu)” → “menghendaki (sesuatu)”; “Sungguh,” → “Sesungguhnya”; …(masih ada perbedaan lain) |
| 76:29–31 | en | 0.981 | 1.000 | COCOK-ISI | Hanya tanda baca/kapitalisasi/gaya kutip; isi kata identik. |

#### `infitarIslahi` (QS 82)

| Ref | Bhs | Rasio kata | Rasio isi | Klasifikasi | Ringkasan perbedaan (live → acuan) |
|---|---|---|---|---|---|
| 82:1–5 | id | 0.824 | 0.902 | BEDA-SEDANG | “meluap,” → “diluapkan,”; “dibongkar” → “dibongkar,”; “dikerjakannya” → “dikerjakan”; live hapus/hilang di acuan: “apa”; “dilalaikannya” → “dilalaikan(-nya).” |
| 82:1–5 | en | 0.595 | 0.676 | BEDA-BESAR | “is split open,” → “breaks apart And”; “fall scattered,” → “fall, scattering, And”; “overflow, and” → “are erupted And”; acuan tambah (tak ada di live): “[contents of]”; “overturned every” → “scattered, A”; acuan tambah (tak ada di live): “[then]”; …(masih ada perbedaan lain) |
| 82:6–8 | id | 0.781 | 0.906 | BEDA-SEDANG | “menciptakanmu,” → “menciptakanmu”; “menyeimbangkan” → “menjadikan”; “tubuhmu), dalam” → “tubuh)-mu seimbang? Dalam”; “Dia kehendaki,” → “dikehendaki,”; “tubuhmu?” → “(tubuh)-mu.” |
| 82:6–8 | en | 0.643 | 0.786 | BEDA-BESAR | “man,” → “mankind,”; live hapus/hilang di acuan: “Most”; “who” → “Who”; live hapus/hilang di acuan: “you, fashioned”; “in” → “and balanced you? In”; “willed,” → “willed has”; …(masih ada perbedaan lain) |
| 82:9–12 | id | 0.590 | 0.787 | BEDA-BESAR | “Sekali-kali tidak! Bahkan” → “Jangan sekali-kali begitu! Bahkan,”; “Pembalasan (ad-dīn). Dan sungguh, atas” → “Pembalasan. Sesungguhnya bagi”; “yang mengawasi (pekerjaanmu),” → “pengawas”; “perbuatanmu), mereka” → “perbuatanmu). Mereka”; “kerjakan” → “kerjakan.” |
| 82:9–12 | en | 0.512 | 0.651 | BEDA-BESAR | “Rather,” → “But”; “Day of Recompense (ad-dīn).” → “Recompense.”; acuan tambah (tak ada di live): “[appointed]”; “watchers, noble recorders, who” → “keepers, Noble and recording; They”; “what” → “whatever”; “do” → “do.”; …(masih ada perbedaan lain) |
| 82:13–16 | id | 0.638 | 0.812 | BEDA-SEDANG | “Sungguh,” → “Sesungguhnya”; “kenikmatan; dan sungguh,” → “kenikmatan. Sesungguhnya”; “neraka” → “(neraka) Jahim.”; “masuk ke dalam neraka itu” → “memasukinya”; “Pembalasan; dan mereka” → “Pembalasan. Mereka”; “neraka itu” → “(neraka) itu.”; …(masih ada perbedaan lain) |
| 82:13–16 | en | 0.597 | 0.746 | BEDA-BESAR | “Indeed” → “Indeed,”; “bliss; and indeed” → “pleasure, And indeed,”; “the Fire” → “Hellfire.”; acuan tambah (tak ada di live): “[enter to]”; “in it” → “therein”; “and” → “And never therefrom will”; …(masih ada perbedaan lain) |
| 82:17–19 | id | 0.716 | 0.836 | BEDA-SEDANG | “Dan tahukah kamu” → “Tahukah engkau”; “Sekali lagi,” → “Kemudian,”; “kamu” → “engkau”; “(Yaitu)” → “(Itulah)”; “pun; dan segala” → “pun. Segala”; “Allah” → “Allah.”; …(masih ada perbedaan lain) |
| 82:17–19 | en | 0.583 | 0.708 | BEDA-BESAR | acuan tambah (tak ada di live): “is”; “Recompense is? Again,” → “Recompense? Then,”; acuan tambah (tak ada di live): “is”; “Recompense is? A” → “Recompense? It is the”; “no” → “a”; “have power over” → “not possess for”; …(masih ada perbedaan lain) |

#### `inshiqaqIslahi` (QS 84)

| Ref | Bhs | Rasio kata | Rasio isi | Klasifikasi | Ringkasan perbedaan (live → acuan) |
|---|---|---|---|---|---|
| 84:1–5 | id | 0.758 | 0.906 | BEDA-SEDANG | [live diawali huruf kecil] “apabila” → “Apabila”; “dan” → “serta”; live hapus/hilang di acuan: “—”; “ia patuh; apabila” → “patuh. Apabila”; “dan” → “serta”; “Tuhannya —” → “Tuhannya,”; …(masih ada perbedaan lain) |
| 84:1–5 | en | 0.368 | 0.476 | BEDA-BESAR | [live diawali huruf kecil] “when” → “When”; “is” → “has”; “open and listens” → “[open] And has responded”; “— as it must;” → “and was obligated [to do so] And”; “is spread out, casts” → “has been extended And has cast”; “what is” → “that”; …(masih ada perbedaan lain) |
| 84:6–15 | id | 0.481 | 0.637 | BEDA-BESAR | [live diawali huruf kecil] “wahai” → “Wahai”; “sungguh” → “sesungguhnya”; “berusaha dengan sungguh-sungguh” → “bekerja keras”; “Tuhanmu, maka” → “(pertemuan dengan) Tuhanmu. Maka, engkau”; live hapus/hilang di acuan: “engkau akan”; “adapun” → “Adapun”; …(masih ada perbedaan lain) |
| 84:6–15 | en | 0.483 | 0.588 | BEDA-BESAR | “man,” → “mankind,”; “have laboured hard” → “are laboring”; “Lord,” → “Lord with [great] exertion”; live hapus/hilang di acuan: “you”; “Him.” → “it. Then”; “the one” → “he who is”; …(masih ada perbedaan lain) |
| 84:16–21 | id | 0.652 | 0.727 | BEDA-BESAR | “mega” → “cahaya”; “(syafaq),” → “pada waktu senja,”; “diliputinya,” → “diselubunginya,”; “telah menjadi purnama.” → “jadi purnama,”; “keadaan” → “tingkat”; “keadaan (tabaqan 'an tabaq). maka” → “tingkat (dalam kehidupan). Maka,”; …(masih ada perbedaan lain) |
| 84:16–21 | en | 0.637 | 0.875 | BEDA-SEDANG | acuan tambah (tak ada di live): “So”; “glow, by” → “glow And [by]”; “envelops, and by” → “envelops And [by]”; “full.” → “full [That]”; “ride from” → “experience”; “to state (ṭabaqan 'an ṭabaq). so” → “after state. So”; …(masih ada perbedaan lain) |
| 84:22–25 | id | 0.526 | 0.667 | BEDA-BESAR | [live diawali huruf kecil] “kafir mendustakan (Al-Qur'an); padahal” → “yang kufur itu mendustakan(-nya).”; “Maha Mengetahui” → “lebih mengetahui”; “hati). Maka sampaikanlah kepada” → “hati mereka). Maka, berilah”; “(ancaman)” → “kabar ‘gembira’ dengan”; “pedih —” → “pedih,”; “kebajikan; mereka akan mendapat” → “kebajikan. Bagi merekalah”; …(masih ada perbedaan lain) |
| 84:22–25 | en | 0.519 | 0.658 | BEDA-BESAR | [live diawali huruf kecil] “rather, the disbelievers deny it; while” → “But those who have disbelieved deny, And”; “knows best” → “is most knowing of”; “conceal.” → “keep within themselves.”; “punishment — except” → “punishment, Except for”; “deeds; for” → “deeds. For”; “never cut off.” → “uninterrupted.”; …(masih ada perbedaan lain) |

#### `tariqIslahi` (QS 86)

| Ref | Bhs | Rasio kata | Rasio isi | Klasifikasi | Ringkasan perbedaan (live → acuan) |
|---|---|---|---|---|---|
| 86:1–4 | id | 0.821 | 0.893 | BEDA-SEDANG | “hari (at-Tāriq). Dan tahukah” → “hari. Tahukah”; “(Yaitu)” → “(Itulah)”; “jiwa” → “orang” |
| 86:1–4 | en | 0.638 | 0.776 | BEDA-BESAR | “heaven” → “sky”; “night-comer (at-Ṭāriq).” → “night comer -”; acuan tambah (tak ada di live): “is”; “night-comer is? The” → “night comer? It is the”; “star.” → “star -”; acuan tambah (tak ada di live): “over it”; …(masih ada perbedaan lain) |
| 86:5–8 | id | 0.580 | 0.754 | BEDA-BESAR | “Maka hendaklah” → “Hendaklah”; “ia diciptakan: ia” → “dia diciptakan. Dia”; “terpancar,” → “memancar,”; “punggung (sulbi)” → “sulbi (punggung)”; “dada Sungguh, Allah” → “dada. Sesungguhnya Dia (Allah)”; “Mahakuasa” → “kuasa”; …(masih ada perbedaan lain) |
| 86:5–8 | en | 0.597 | 0.746 | BEDA-BESAR | “consider” → “observe”; “created: he” → “created. He”; “gushing water, issuing” → “a fluid, ejected, Emerging”; “breastbone” → “ribs.”; “Allah is able” → “Allah,”; “(to life after death).” → “[to life], is Able.”; …(masih ada perbedaan lain) |
| 86:9–10 | id | 0.647 | 0.882 | BEDA-SEDANG | live hapus/hilang di acuan: “(Yaitu)”; “rahasia; maka manusia” → “rahasia. Maka, baginya (manusia)”; acuan tambah (tak ada di live): “ada”; live hapus/hilang di acuan: “mempunyai”; “penolong” → “penolong.” |
| 86:9–10 | en | 0.571 | 0.743 | BEDA-BESAR | “On the” → “The”; “tested; then” → “put on trial, Then”; “and no helper” → “or any helper.” |
| 86:11–14 | id | 0.576 | 0.636 | BEDA-BESAR | live hapus/hilang di acuan: “(yang kembali berulang)”; “mempunyai tumbuh-tumbuhan; sungguh, (Al-Qur'an)” → “memiliki rekahan (tempat tumbuhnya pepohonan), sesungguhnya (Al-Qur’an)”; “yang memisahkan” → “pemisah”; “benar” → “hak”; “salah);” → “batil)”; “(Al-Qur'an) bukanlah” → “(Al-Qur’an) sama sekali bukan perkataan”; …(masih ada perbedaan lain) |
| 86:11–14 | en | 0.500 | 0.731 | BEDA-BESAR | “heaven” → “sky”; “(rain) and” → “[rain] And [by]”; “splits (with growth); indeed, it (the Qur'an)” → “cracks open, Indeed, the Qur'an”; “word, and” → “statement, And”; “a jest.” → “amusement.” |
| 86:15–17 | id | 0.385 | 0.538 | BEDA-BESAR | “Sungguh,” → “Sesungguhnya”; “merencanakan” → “melakukan”; “daya yang jahat; dan” → “daya.”; “merencanakan” → “membalasnya dengan”; “daya yang jitu. Maka berilah penangguhan kepada” → “daya. Maka, tangguhkanlah”; “itu, berilah” → “itu. Biarkanlah”; …(masih ada perbedaan lain) |
| 86:15–17 | en | 0.468 | 0.553 | BEDA-BESAR | “Indeed” → “Indeed,”; live hapus/hilang di acuan: “(the disbelievers)”; “plot; and” → “plan, But”; “plot.” → “plan.”; “give respite to” → “allow time for”; “disbelievers; give” → “disbelievers. Leave”; …(masih ada perbedaan lain) |

#### `fajrIslahi` (QS 89)

| Ref | Bhs | Rasio kata | Rasio isi | Klasifikasi | Ringkasan perbedaan (live → acuan) |
|---|---|---|---|---|---|
| 89:1–5 | id | 0.844 | 0.875 | BEDA-SEDANG | acuan tambah (tak ada di live): “waktu”; “Bukankah” → “Apakah”; “bagi orang” → “oleh (orang)”; “mempunyai akal?” → “berakal?” |
| 89:1–5 | en | 0.537 | 0.806 | BEDA-SEDANG | “dawn, by the” → “dawn And [by]”; “nights, by” → “nights And [by]”; acuan tambah (tak ada di live): “[number]”; “odd, and by” → “odd And [by]”; “as” → “when”; “passes.” → “passes,”; …(masih ada perbedaan lain) |
| 89:6–14 | id | 0.624 | 0.761 | BEDA-BESAR | “(Muhammad)” → “(Nabi Muhammad)”; “'Ad —” → “‘Ad,”; acuan tambah (tak ada di live): “(ibu kota kaum ‘Ad)”; “tinggi,” → “tinggi”; “belum” → “sebelumnya tidak”; “kota)” → “kota pun)”; …(masih ada perbedaan lain) |
| 89:6–14 | en | 0.569 | 0.734 | BEDA-BESAR | “seen” → “considered”; “'Ad —” → “'Aad - [With]”; “of the” → “- who had”; “the like” → “The likes”; “which was” → “whom had”; acuan tambah (tak ada di live): “been”; …(masih ada perbedaan lain) |
| 89:15–20 | id | 0.744 | 0.810 | BEDA-SEDANG | “Tuhannya” → “Tuhan”; “kesenangan, ia berkata: Tuhanku” → “kenikmatan, berkatalah dia, “Tuhanku”; “memuliakanku. Namun” → “memuliakanku.” Sementara itu,”; “Tuhannya” → “Dia”; “ia berkata: Tuhanku” → “berkatalah dia, “Tuhanku”; “menghinakanku.” → “menghinaku.””; …(masih ada perbedaan lain) |
| 89:15–20 | en | 0.625 | 0.819 | BEDA-SEDANG | “As” → “And as”; “tests” → “tries”; “honours” → “[thus] is generous to”; “favours” → “favors”; “says: my” → “says, "My”; “honoured me.” → “honored me."”; …(masih ada perbedaan lain) |
| 89:21–26 | id | 0.418 | 0.612 | BEDA-BESAR | “Sekali-kali tidak!” → “Jangan sekali-kali begitu!”; “dihancurkan berkeping-keping; dan datanglah Tuhanmu, sedang” → “diguncangkan berturut-turut (berbenturan), Tuhanmu datang, begitu pula para”; “berbaris-baris;” → “(yang datang) berbaris-baris,”; “diperlihatkan neraka Jahannam;” → “(neraka) Jahanam didatangkan, sadarlah manusia”; “manusia teringat (akan kebaikannya), tetapi tidak berguna lagi peringatan” → “juga. Akan tetapi, bagaimana bisa kesadaran”; “baginya.” → “bermanfaat baginya?”; …(masih ada perbedaan lain) |
| 89:21–26 | en | 0.510 | 0.667 | BEDA-BESAR | “is” → “has been leveled -”; live hapus/hilang di acuan: “to pieces;”; acuan tambah (tak ada di live): “crushed - And”; “comes, with” → “has come and”; “angels” → “angels,”; “rank; and” → “rank, And brought [within view], that Day, is”; …(masih ada perbedaan lain) |
| 89:27–30 | id | 0.696 | 0.870 | BEDA-SEDANG | “tenang! Kembalilah” → “tenang, kembalilah”; live hapus/hilang di acuan: “hati yang”; “diridai-Nya. Maka” → “diridai. Lalu,”; “hamba-hamba-Ku,” → “hamba-hamba-Ku”; “surga-Ku” → “surga-Ku!” |
| 89:27–30 | en | 0.480 | 0.760 | BEDA-BESAR | “O tranquil soul!” → “[To the righteous it will be said], "O reassured soul,”; “to Him. So” → “[to Him], And”; “servants, and” → “[righteous] servants And”; “Paradise” → “Paradise."” |

#### `baladIslahi` (QS 90)

| Ref | Bhs | Rasio kata | Rasio isi | Klasifikasi | Ringkasan perbedaan (live → acuan) |
|---|---|---|---|---|---|
| 90:1–4 | id | 0.621 | 0.793 | BEDA-BESAR | “(Makkah); dan” → “(Makkah), sedangkan”; “(Muhammad)” → “(Nabi Muhammad)”; “ini;” → “(Makkah) ini. (Aku juga bersumpah)”; “anaknya. Sungguh,” → “anaknya, sungguh,”; acuan tambah (tak ada di live): “benar-benar”; “kesusahan.” → “keadaan susah payah.”; …(masih ada perbedaan lain) |
| 90:1–4 | en | 0.375 | 0.677 | BEDA-BESAR | acuan tambah (tak ada di live): “city, Makkah - And you, [O Muhammad], are free of restriction in this”; “(Makkah); and you (Muhammad) are a resident of this city; by” → “- And [by]”; “his child. Indeed,” → “that which was born [of him],”; acuan tambah (tak ada di live): “have certainly”; “in” → “into” |
| 90:5–7 | id | 0.833 | 0.933 | BEDA-SEDANG | “manusia” → “dia (manusia)”; “berkata: aku” → “mengatakan, “Aku”; “banyak.” → “banyak.””; acuan tambah (tak ada di live): “bahwa” |
| 90:5–7 | en | 0.245 | 0.612 | BEDA-BESAR | “man” → “he”; acuan tambah (tak ada di live): “that never will anyone overcome him? He says, "I have spent wealth in abundance." Does he think that”; “power over” → “seen”; live hapus/hilang di acuan: “He says: I have spent abundant wealth. Does he think no one sees him?” |
| 90:8–17 | id | 0.630 | 0.658 | BEDA-BESAR | “dua” → “sepasang”; “dua bibir? Dan” → “sepasang bibir, serta”; acuan tambah (tak ada di live): “juga”; “(pendakian) Tetapi ia tidak” → “(kebajikan dan kejahatan)? Maka, tidakkah sebaiknya dia”; acuan tambah (tak ada di live): “jalan (kebajikan) yang mendaki dan sukar? Tahukah kamu apakah”; live hapus/hilang di acuan: “(al-'aqabah) Dan tahukah kamu apakah al-'aqabah (pendakian yang terjal)”; …(masih ada perbedaan lain) |
| 90:8–17 | en | 0.594 | 0.747 | BEDA-BESAR | “eyes,” → “eyes? And”; “tongue,” → “tongue”; acuan tambah (tak ada di live): “have”; “ways (of ascent)” → “ways?”; “attempted” → “broken through”; “steep ascent (al-'aqabah)” → “difficult pass.”; …(masih ada perbedaan lain) |
| 90:18–20 | id | 0.622 | 0.756 | BEDA-BESAR | “Dan” → “Adapun”; “kafir kepada” → “kufur pada”; “mereka itulah” → “merekalah”; “kiri; mereka” → “kiri. Mereka”; “rapat (atas mereka)” → “rapat.” |
| 90:18–20 | en | 0.596 | 0.679 | BEDA-BESAR | “And those” → “But they”; “disbelieve” → “disbelieved”; “verses, they” → “signs - those”; “left; upon” → “left. Over”; “is a Fire” → “will be fire”; “over” → “in.”; …(masih ada perbedaan lain) |

#### `laylIslahi` (QS 92)

| Ref | Bhs | Rasio kata | Rasio isi | Klasifikasi | Ringkasan perbedaan (live → acuan) |
|---|---|---|---|---|---|
| 92:1–4 | id | 0.744 | 0.791 | BEDA-BESAR | acuan tambah (tak ada di live): “dan”; “perempuan; sungguh,” → “perempuan, sesungguhnya”; “(manusia) memang berbeda-beda” → “benar-benar beraneka ragam.” |
| 92:1–4 | en | 0.509 | 0.727 | BEDA-BESAR | “as” → “when”; “covers, by” → “covers And [by]”; “as” → “when”; “in brightness, by Him” → “And [by] He”; “the female; indeed,” → “female, Indeed,”; “striving is diverse” → “efforts are diverse.”; …(masih ada perbedaan lain) |
| 92:5–7 | id | 0.583 | 0.750 | BEDA-BESAR | “Adapun orang” → “Siapa”; “bertakwa, dan” → “bertakwa serta”; “(adanya)” → “adanya (balasan)”; “(surga); maka” → “(surga),”; “memudahkan” → “melapangkan”; “yang mudah (kebahagiaan)” → “kemudahan (kebahagiaan).”; …(masih ada perbedaan lain) |
| 92:5–7 | en | 0.638 | 0.809 | BEDA-SEDANG | “the one” → “he”; live hapus/hilang di acuan: “(his wealth in Allah's way)”; “Allah, and” → “Allah And”; “(reward);” → “[reward],”; “ease (happiness)” → “ease.” |
| 92:8–10 | id | 0.694 | 0.816 | BEDA-SEDANG | “Allah),” → “Allah)”; “(adanya)” → “(balasan)”; “terbaik; maka” → “terbaik,”; “memudahkan baginya” → “memudahkannya menuju”; “yang sulit (kesengsaraan)” → “kesengsaraan.” |
| 92:8–10 | en | 0.652 | 0.870 | BEDA-SEDANG | “As” → “But as”; “the one” → “he”; “need, and” → “need And”; “best;” → “best [reward],”; “difficulty (misery)” → “difficulty.” |
| 92:11–14 | id | 0.557 | 0.689 | BEDA-BESAR | “Dan hartanya” → “Hartanya”; “ia” → “dia”; “binasa (jatuh ke neraka). Sungguh,” → “binasa. Sesungguhnya”; “(berkewajiban)” → “(berhak)”; “petunjuk; dan sungguh,” → “petunjuk. Sesungguhnya milik”; live hapus/hilang di acuan: “(yang memiliki)”; …(masih ada perbedaan lain) |
| 92:11–14 | en | 0.632 | 0.763 | BEDA-BESAR | acuan tambah (tak ada di live): “what will”; live hapus/hilang di acuan: “will not”; “perishes (falls into the Fire).” → “falls?”; acuan tambah (tak ada di live): “[incumbent]”; “guidance; and” → “guidance. And”; “belong” → “belongs”; …(masih ada perbedaan lain) |
| 92:15–21 | id | 0.619 | 0.715 | BEDA-BESAR | live hapus/hilang di acuan: “ada yang”; “celaka —” → “celaka,”; “iman) Dan akan” → “keimanan). Akan”; “dari neraka itu” → “darinya (neraka)”; “bertakwa —” → “bertakwa,”; “(dirinya) Dan tidak” → “(diri dari sifat kikir dan tamak). Tidak”; …(masih ada perbedaan lain) |
| 92:15–21 | en | 0.504 | 0.591 | BEDA-BESAR | “enter it” → “[enter to] burn therein”; “— who” → “one. Who had”; live hapus/hilang di acuan: “(the truth)”; “away (from faith) And” → “away. But”; “most God-fearing” → “righteous one”; “be kept far from” → “avoid”; …(masih ada perbedaan lain) |

#### `alaqIslahi` (QS 96)

| Ref | Bhs | Rasio kata | Rasio isi | Klasifikasi | Ringkasan perbedaan (live → acuan) |
|---|---|---|---|---|---|
| 96:1–5 | id | 0.700 | 0.867 | BEDA-SEDANG | “menciptakan.” → “menciptakan!”; “'alaq (segumpal darah). Bacalah, dan Tuhanmu Maha Mulia,” → “segumpal darah. Bacalah! Tuhanmulah Yang Mahamulia,”; “diketahuinya” → “diketahuinya.” |
| 96:1–5 | en | 0.587 | 0.806 | BEDA-SEDANG | “Read,” → “Recite”; live hapus/hilang di acuan: “created. He”; acuan tambah (tak ada di live): “- Created”; “clot. Read,” → “substance. Recite,”; “Most Generous, who” → “most Generous - Who”; “pen. He taught” → “pen - Taught”; …(masih ada perbedaan lain) |
| 96:6–8 | id | 0.632 | 0.684 | BEDA-BESAR | “Sungguh,” → “Sesungguhnya”; acuan tambah (tak ada di live): “itu”; “batas, karena dia” → “batas ketika”; “cukup. Sungguh,” → “berkecukupan. Sesungguhnya”; “kembali” → “kembali(-mu).” |
| 96:6–8 | en | 0.727 | 0.970 | HAMPIR | “Indeed,” → “[But] indeed,”; “transgresses, because” → “transgresses Because”; “return” → “return.” |
| 96:9–13 | id | 0.620 | 0.676 | BEDA-BESAR | “Bagaimana pendapatmu” → “Tahukah kamu”; acuan tambah (tak ada di live): “melaksanakan”; “jika” → “kalau terbukti”; live hapus/hilang di acuan: “(yang dilarang)”; “atas petunjuk,” → “dalam kebenaran”; “bertakwa?” → “bertakwa (kepada Allah)?”; …(masih ada perbedaan lain) |
| 96:9–13 | en | 0.568 | 0.685 | BEDA-BESAR | “What do” → “Have”; “think of” → “seen the”; “a” → “A”; “What do” → “Have”; “think” → “seen”; live hapus/hilang di acuan: “(the one forbidden)”; …(masih ada perbedaan lain) |
| 96:14–18 | id | 0.705 | 0.805 | BEDA-SEDANG | “berhenti,” → “berhenti (berbuat demikian),”; “—” → “(ke dalam neraka), (yaitu)”; “lagi” → “(kebenaran) dan”; “Maka biarlah” → “Biarlah”; “menolongnya);” → “menolongnya). Kelak”; “(malaikat) Zabaniyah” → “Malaikat Zabaniah (penyiksa orang-orang yang berdosa).”; …(masih ada perbedaan lain) |
| 96:14–18 | en | 0.744 | 0.816 | BEDA-SEDANG | “sees (all he does)?” → “sees?”; “stop,” → “desist,”; “seize” → “surely drag”; “— a” → “- A”; “sinful” → “sinning”; “Zabaniyah” → “angels of Hell.”; …(masih ada perbedaan lain) |
| 96:19 | id | 0.636 | 0.636 | BEDA-BESAR | “engkau patuhi dia; sujudlah” → “patuh kepadanya, (tetapi) sujud” |
| 96:19 | en | 0.696 | 0.957 | HAMPIR | “him;” → “him. But”; “(to Allah).” → “[to Allah].” |

#### `bayyinahIslahi` (QS 98)

| Ref | Bhs | Rasio kata | Rasio isi | Klasifikasi | Ringkasan perbedaan (live → acuan) |
|---|---|---|---|---|---|
| 98:1–3 | id | 0.683 | 0.741 | BEDA-BESAR | “kafir” → “yang kufur”; “kalangan Ahli Kitab” → “golongan Ahlulkitab”; “terlepas (dari kekafiran” → “meninggalkan (kekufuran”; “nyata —” → “nyata,”; acuan tambah (tak ada di live): “(Nabi Muhammad)”; acuan tambah (tak ada di live): “suci (Al-Qur’an)”; …(masih ada perbedaan lain) |
| 98:1–3 | en | 0.526 | 0.649 | BEDA-BESAR | “The disbelievers” → “Those who disbelieved”; “Book” → “Scripture”; “would” → “were”; acuan tambah (tak ada di live): “to”; “released (from their disbelief)” → “parted [from misbelief]”; “the Clear Proof” → “there”; …(masih ada perbedaan lain) |
| 98:4–5 | id | 0.481 | 0.608 | BEDA-BESAR | “Dan tidaklah berpecah-belah” → “Tidaklah terpecah-belah”; “yang diberi Kitab kecuali” → “Ahlulkitab, melainkan”; “Padahal mereka” → “Mereka”; “diperintah” → “diperintah,”; “ikhlas menaati-Nya semata-mata karena menjalankan agama yang lurus,” → “mengikhlaskan ketaatan kepada-Nya lagi hanif (istikamah), melaksanakan salat,”; live hapus/hilang di acuan: “mendirikan salat serta”; …(masih ada perbedaan lain) |
| 98:4–5 | en | 0.583 | 0.667 | BEDA-BESAR | “And” → “Nor did”; acuan tambah (tak ada di live): “who were”; “Book did not split apart except” → “Scripture become divided until”; “the Clear Proof came” → “there had come”; “them.” → “them clear evidence.”; acuan tambah (tak ada di live): “[being]”; …(masih ada perbedaan lain) |
| 98:6–8 | id | 0.739 | 0.826 | BEDA-SEDANG | “kafir” → “yang kufur”; “kalangan Ahli Kitab” → “golongan Ahlulkitab”; “(tempatnya) di” → “(akan masuk)”; “Jahanam; mereka” → “Jahanam. Mereka”; “itu” → “itulah”; “itu” → “itulah”; …(masih ada perbedaan lain) |
| 98:6–8 | en | 0.684 | 0.756 | BEDA-BESAR | “the disbelievers” → “they who disbelieved”; “Book” → “Scripture”; “Fire” → “fire”; “therein forever.” → “eternally therein.”; “those” → “they”; “believe” → “have believed”; …(masih ada perbedaan lain) |

### 6.3 Contoh lengkap (live vs acuan)

Tiga contoh yang mewakili tiga pola di atas (string lengkap; selebihnya di JSON pendamping):

**1. EN hampir-Saheeh, hanya tanda baca — `naziatIslahi` 79:1–5 EN (rasio isi 0,972, HAMPIR):**

- Live: “By those [angels] who extract with violence, and those who remove with ease, and those who glide [as if] swimming, and those who race each other in a race, and those who arrange each matter.”
- Acuan: “By those [angels] who extract with violence And [by] those who remove with ease And [by] those who glide [as if] swimming And those who race each other in a race And those who arrange [each] matter,”

**2. ID redaksi lama — `naziatIslahi` 79:1–5 ID (rasio isi 0,526, BEDA-BESAR):**

- Live: “Demi (malaikat-malaikat) yang mencabut (nyawa) dengan keras. Dan (malaikat-malaikat) yang mencabut (nyawa) dengan lemah lembut. Dan (malaikat-malaikat) yang turun dari langit dengan cepat, dan (malaikat-malaikat) yang mendahului dengan kencang, dan (malaikat-malaikat) yang mengatur urusan (dunia).”
- Acuan: “Demi (malaikat) yang mencabut (nyawa orang kafir) dengan keras, demi (malaikat) yang mencabut (nyawa orang mukmin) dengan lemah lembut, demi (malaikat) yang cepat (menunaikan tugasnya) dengan mudah, (malaikat) yang bergegas (melaksanakan perintah Allah) dengan cepat, dan (malaikat) yang mengatur urusan (dunia),”

**3. EN parafrase lain — `baladIslahi` 90:5–7 EN (rasio isi 0,612, BEDA-BESAR):**

- Live: “Does man think no one has power over him? He says: I have spent abundant wealth. Does he think no one sees him?”
- Acuan: “Does he think that never will anyone overcome him? He says, "I have spent wealth in abundance." Does he think that no one has seen him?”

## 7. Segmen yang tidak terisi

Tidak ada — payload 20/20 model, 100/100 segmen, 200/200 string terisi. Pada 14 model lama, semua 62 segmen sudah terisi di live (0 kosong di kedua bahasa), jadi daftar koreksi §6 mencakup seluruh segmen mereka.

## 8. Yang tidak dilakukan dan batasan

- Tidak ada edit prototipe (`index.html` hanya dibaca), tanpa push GitHub, tanpa email, tanpa Agent37, tanpa butir §9A.
- Cacat tombol UI Islahi (§9A 142) tidak disentuh; kerja main chat dan portal geometryqu tidak disentuh.
- Perbandingan koreksi §6 memakai string live apa adanya (sesudah buang kutip/sitasi). Klasifikasi “BEDA-BESAR” pada EN tidak menuduh sumber tertentu — hanya menyatakan bukan Saheeh Tanzil verbatim; kemungkinan sumber parafrase itu (mis. revisi Saheeh yang lebih baru atau terjemahan lain) tidak diperiksa karena di luar acuan yang diizinkan.
- Rasio memakai `difflib` kata; angka rasio sensitif terhadap tanda baca yang menempel pada kata (mis. “violence,” vs “violence” dihitung beda pada rasio kata, tetapi sama pada rasio isi) — karena itu klasifikasi memakai rasio isi sebagai penentu utama, dengan rasio kata sebagai pelengkap.
- Verifikasi bersifat berkas + simulasi JS (`node --check` dan evaluasi); tidak ada pengecekan visual live di browser.

## Apendiks — berkas yang dihasilkan

- 20 berkas `hidden_files/payload-w10-trans-<kunci>.txt` (daftar di §3).
- `hidden_files/validasi-otomatis-gelombang10-tim-D-payload-gel7.md` (berkas ini).
- `hidden_files/koreksi-w10-trans-gel7.json` (pendamping §6: 124 records dengan string live + acuan lengkap, rasio, dan klasifikasi).
- Skrip kerja (di `/tmp`, bukan deliverable): `/tmp/build_w10.py` (build), `/tmp/verify_w10.py` (verifikasi independen), `/tmp/compare_filled.py` + `/tmp/classify_filled.py` (koreksi).

