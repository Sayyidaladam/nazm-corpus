# Dossier — QS 34 Saba' (54 ayat): model cincin AyahGuide, masuk prototipe sebagai DRAF

**Tanggal:** 2026-12-01. **Status: SELESAI — siap masuk prototipe sebagai DRAF (status (a)).**
**Prototipe TIDAK diedit di sini** — `artifact.edit` tidak tersedia di tingkat
subagent ini; naskah edit lengkap ada di §6 untuk koordinator/orang tua
(AGENTS.md ruang prototipe melarang edit langsung; jangan edit
`index.html` langsung).
**Data model (sumber kebenaran):** `hidden_files/models_qs34.py` (field `ar` diisi
programatik dari Tanzil; blok JS hasil render: `hidden_files/model_qs34_block.js`).

## 0. Ringkasan putusan

| Butir | Isi |
|---|---|
| Surah | QS 34 Saba' — 54 ayat, Juz 22, Makkiyah |
| Skema | A 1–9 / B 10–14 / **C 15–21 (pusat)** / B′ 22–42 / A′ 43–54 |
| Titik balik | Ay. 20–21: *wa-laqad ṣaddaqa ʿalayhim Iblīsu ẓannahu fa-ittabaʿūhu* |
| Sumber | AyahGuide, “Surah Saba: Reflection & Tadabbur”, `ayahguide.com/surahs/saba` |
| Status | **DRAF** — sumber tadabbur anonim, bukan otoritas ilmiah; jangan naikkan ke TERVALIDASI |
| Utang yang dilunasi | Status (a) dari `dossier-geometri-model-lain-2.md` §2.8 (survei 2026-11-30); verifikasi ulang dari primer selesai sesi ini (2026-12-01). |

## 1. Sumber primer yang dibaca langsung (verifikasi ulang 2026-12-01)

**AyahGuide, “Surah Saba: Reflection & Tadabbur”** — `https://ayahguide.com/surahs/saba`,
dibaca langsung via `browser.open`, perayapan 2026-12-01 18:29 UTC, 402 baris.
Diterbitkan 2026-03-18, diperbarui 2026-09-02.

Kepala halaman (baris 2–3):

> “This is a tadabbur — a contemplative reflection. It is not a fatwā.”

**Tidak ada nama penulis di halaman.** Ini basis yang sama dengan skema AyahGuide
QS 91, 61, 32, 69, 85 (varian), 68 (varian), 44 — semuanya DRAF di prototipe.

Bagian **“The Ring”** (baris 264–280), verbatim sama persis dengan dossier
pendahulu (`dossier-geometri-model-lain-2.md` §2.8):

- **A (1-9):** Divine knowledge, power, and the denial of the Hour — cosmological frame
- **B (10-14):** Blessings given to the grateful — Dawud and Sulayman
- **C (15-21):** Blessings given to the ungrateful — Saba, and Iblis's wager confirmed
- **B' (22-42):** The confrontation — every false support exposed, wealth revealed as test
- **A' (43-54):** The Hour arrives, the denial is proven wrong — eschatological frame
- “The center of the ring — the Saba narrative and the Iblis verse — is the gravitational core. Everything before it builds toward the question of gratitude; everything after it explores the consequences of ingratitude.”

Bagian **“The Turning Point”** (baris 257–262):

> “The pivot falls at ayah 20-21: *wa laqad saddaqa 'alayhim Iblis zannahu fa-ittaba'uhu* — ‘And Iblis had already confirmed his assumption about them, and they followed him.’ Everything before this verse has been narrative. … Everything after this verse is argumentative.”

Judul-judul **“Walking Through the Surah”** mengonfirmasi tiap batas secara independen
dari bagian ring: “The Praise and the Denial (Ayahs 1-9)”, “The Grateful Dynasty:
Dawud and Sulayman (Ayahs 10-14)”, “The Ungrateful Nation: Saba (Ayahs 15-21)”,
“The Confrontation: Stripping Away False Supports (Ayahs 22-33)”, “The Reckoning:
Every Support Collapses (Ayahs 34-42)”, “The Final Question (Ayahs 43-54)”.
B′ 22–42 terbelah menjadi dua sub-bagian (22–33 + 34–42) — keduanya di dalam B′,
tidak melintasi batas ring. Cakupan penuh 1–54, tanpa ayat hilang dan tanpa
tumpang tindih.

Peta empat tahap di **“The Surah at a Glance”** (baris 18–23) konsisten:
1–9, 10–21 (= B+C), 22–42, 43–54.

### 1.1 Dua nuansa halaman — dicatat, bukan dirapikan

1. **“The Parallel Dynasties”** (baris 243–255) menyebut pasangan B↔C sebagai
   “the mirrored pair at its center: Dawud-Sulayman (10-14) and Saba (15-21)”,
   dengan tiga paralel eksplisit (nikmat luar biasa; perintah “Work in
   gratitude” 34:13 / “Eat … and be grateful” 34:15; akhir yang menyingkap
   realitas tersembunyi — ketidaktahuan jin atas kematian Sulaiman /
   terbuktinya sangkaan Iblis). Sementara bagian “The Ring” menempatkan C
   sebagai pusat dengan B bercermin pada B′. **Model ini mengikuti “The Ring”
   verbatim**; pasangan B↔C dicatat di note segmen C sebagai pengamatan
   tambahan AyahGuide, bukan skema tandingan dan bukan hibrida (QS34-D3).
2. Ringkasan **“With more granularity”** (baris 25–31) menyebut “the closing
   sequence (42-54)” — pengelompokan prosa yang melintasi batas B′/A′ 42|43.
   Bukan klaim struktural; batas ring tetap mengikuti “The Ring” + judul
   “Walking Through the Surah” (QS34-D4).

## 2. Verifikasi tiap rentang terhadap teks Tanzil v1.1 (programatik)

Berkas: `hidden_files/tanzil/quran-uthmani-txt2.txt`.
SHA-256 berkas: `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`
— **sama dengan hash yang tercatat di dossier QS 50 dan QS 44** (berkas tidak berubah).
QS 34 = **54 ayat** (terkonfirmasi programatik). Cakupan segmen: 1–54 lengkap,
tanpa celah dan tanpa tumpang tindih (dicek programatik).

Pembuka tiap segmen cocok dengan klaim skema:

| Segmen | Rentang | Ayat pembuka (Tanzil) | Ayat penutup |
|---|---|---|---|
| A | 1–9 | 34:1 *al-ḥamdu lillāh* (sesudah basmalah berkas) | 34:9 *…li-kulli ʿabdin munīb* |
| B | 10–14 | 34:10 *wa-laqad ātaynā Dāwūda minnā faḍlan* | 34:14 jin sadar tidak tahu gaib |
| C (pusat) | 15–21 | 34:15 *laqad kāna li-Sabaʾin fī maskanihim āyah* | 34:21 *wa-rabbuka ʿalā kulli shayʾin ḥafīẓ* |
| B′ | 22–42 | 34:22 *quli idʿū alladhīna zaʿamtum min dūni Allāh* | 34:42 *dhūqū ʿadhāba al-nār* |
| A′ | 43–54 | 34:43 *wa-idhā tutlā ʿalayhim āyātunā bayyināt* | 34:54 *…fī shakkin murīb* |

### 2.1 Catatan encoding (penting untuk koordinator)

- **34:1 — basmalah berkas dilepas.** Baris Tanzil 34:1 berbunyi
  `بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ ٱلْحَمْدُ لِلَّهِ …` (basmalah sebagai prefiks baris,
  format baku Tanzil txt2 untuk tiap surah kecuali 1 dan 9). Nilai `ar` segmen A
  adalah teks ayat tanpa basmalah — preseden Seksi I / gelombang 78–80 dan QS 44.
- **34:10 — penanda rubʿ dilepas.** Baris Tanzil 34:10 diawali penanda `۞`
  (U+06DE + spasi). Nilai `ar` segmen B adalah teks ayat tanpa penanda itu —
  preseden model adiyat dan QS 44 (44:17).
- **Penanda rubʿ lain di surah ini (bukan pembuka segmen, tidak dilepas):**
  34:24 dan 34:46 juga diawali `۞` di Tanzil — keduanya berada di tengah
  segmen (B′ dan A′) dan tidak menyentuh field `ar` mana pun.
- **34:54 — tanda akhir ayat U+06ED.** Baris Tanzil 34:54 berakhir
  `…مُّرِيبٍۭ` (U+06ED sesudah *murīb*). Kata terakhir surah tetap *murīb*,
  sesuai klaim AyahGuide (“its last word is *murib*”).
- **Teks `ar` tiap segmen = ayat pertama segmen, byte-identik dengan Tanzil
  (sesudah dua pelepasan di atas).** Kelima nilai `ar` diisi programatik oleh
  `models_qs34.py: fill_ar()` dan lolos perbandingan byte-per-byte terhadap
  berkas (lihat §8). Jangan ketik ulang tangan.

### 2.2 Jangkar leksikal pasangan cermin — terverifikasi programatik dari teks

Semua pengecekan fragmen di bawah ini **OK** terhadap berkas Tanzil
(substring persis, encoding Tanzil). Dua butir sempat “GAGAL” pada
pengecekan pertama karena string uji yang terlalu ketat, lalu terkonfirmasi
dengan string yang benar — dicatat di sini agar tidak dibaca sebagai masalah:

| Jangkar | Ayat | Teks (Tanzil) | Pasangan |
|---|---|---|---|
| *mithqāl dharratin* (atom) | 3 ↔ 22 | 3: *lā yaʿzubu ʿanhu mithqālu dharratin* ↔ 22: *lā yamlikūna mithqāla dharratin* — leksem sama, i'rab berbeda (nominatif ↔ akusatif) | A ↔ B′ |
| *shukr* | 13 ↔ 15 | 13: *iʿmalū āla Dāwūda shukran* + *wa-qalīlun min ʿibādiya al-shakūr* ↔ 15: *wa-shkurū lahu* | B ↔ C |
| *jannatān* | 15 ↔ 16 | 15: *jannatāni ʿan yamīnin wa-shimāl* ↔ 16: *baddalnāhum bi-jannatayhim jannatayni* | dalam C |
| *mazzaqnāhum* | 19 | *wa-mazzaqnāhum kulla mumazzaq* — peribahasa Arab (AyahGuide) | dalam C |
| *ṣabbārin shakūr* | 19 | *inna fī dhālika la-āyātin li-kulli ṣabbārin shakūr* — kompas moral surah | dalam C |
| *ṣaddaqa Iblīs* | 20 | *wa-laqad ṣaddaqa ʿalayhim Iblīsu ẓannahu* — ayat poros | C (poros) |
| *qul* pembuka ayat | 22–42, 43–54 | 13 ayat berawalan *qul* di surah ini: 8 di B′ (22, 24, 25, 26, 27, 30, 36, 39) + 5 di A′ (46, 47, 48, 49, 50); ditambah *qul* di tengah ay. 3 — cocok dengan klaim AyahGuide “roughly a dozen times … concentrated heavily in the confrontation section (22-42)” | B′ / A′ |
| *yabsuṭu al-rizq wa-yaqdiru* | 36 ↔ 39 | 36: *qul inna rabbī yabsuṭu al-rizqa li-man yashāʾu wa-yaqdiru* ↔ 39: *qul inna rabbī yabsuṭu al-rizqa li-man yashāʾu min ʿibādihī wa-yaqdiru lahu* | dalam B′ |
| *dhūqū* | 42 | *dhūqū ʿadhāba al-nār* — “rasakanlah azab neraka” | penutup B′ |
| *qul innamā aʿiẓukum* | 46 | *qul innamā aʿiẓukum bi-wāḥidah* — satu-satunya resep surah | dalam A′ |
| *tanāwush* | 52 | *wa-annā lahumu al-tanāwush min makānin baʿīd* — tangan menggapai dari jauh | dalam A′ |
| *ḥīla baynahum* + *murīb* | 54 | *wa-ḥīla baynahum wa-bayna mā yashtahūn … innahum kānū fī shakkin murīb* | penutup A′ |
| *al-ḥamdu* ↔ *murīb* | 1 ↔ 54 | 1: *al-ḥamdu lillāh* ↔ 54: kata terakhir *murīb* — bingkai pujian vs keraguan (AyahGuide, “The Character of This Surah”) | A ↔ A′ |

Total pengecekan jangkar: **13/13 OK** (11 langsung OK; 2 terkonfirmasi
sesudah koreksi string uji: *mithqāl* — i'rab berbeda; *murīb* — ada U+06ED
di akhir baris Tanzil).

## 3. Terjemahan per segmen — status DRAF

Teks lengkap ID + EN tiap segmen ada di field `trans` blok model (§7) —
disalin dari sumber di bawah ini, ayat demi ayat, dan **masih DRAF**
(belum diverifikasi ke cetakan; lihat §5 butir QS34-D1/D2).

- **Indonesia — Kemenag 2019 (Edisi Penyempurnaan, LPMQ):** dibaca langsung
  dari Bimas Islam Kemenag, `bimasislam.kemenag.go.id/al-quran/saba`,
  2026-12-01, seluruh 54 ayat. **Teks Arab Bimas TIDAK dipakai** (ortografi
  imla'i yang disederhanakan, bukan rasm Uthmani Tanzil — preseden dossier QS 50
  dan QS 44). Sisipan dalam kurung pada Bimas adalah tafsir, bukan terjemahan
  harfiah (standar §4) — dipertahankan apa adanya di field `trans` karena
  itulah bunyi Bimas, dan dicatat di sini agar tidak dibaca sebagai terjemahan
  harfiah: “(Nabi Muhammad)” (ay. 3, 6, 7, 24, 26, 28, 30, 31, 34, 36, 39,
  44, 46, 47, 48), “(Lauhulmahfuz)” (ay. 3), “(Syam)” (ay. 18),
  “(Al-Qur’an)” (ay. 31, 43), “(kitab)” (ay. 31), “(para rasul)”,
  “(kafir Makkah)”, “(nikmat)” (ay. 45), “(dunia fana)” (ay. 52),
  “(untuk diseret ke neraka)” (ay. 51), dan sisipan penjelas lain dalam
  kurung di sepanjang surah.
- **Artefak perayapan Bimas (tidak memengaruhi terjemahan ID):** dua baris
  Arab/transliterasi Bimas tampil dengan mojibake “��” pada halaman yang
  dibaca — ay. 21 (*ḥafī��ẓ*) dan ay. 37 (*ʿa��ilū*) — tetapi teks
  terjemahan Indonesianya bersih. Karena teks Arab Bimas memang tidak dipakai,
  artefak ini tidak masuk ke model; dicatat di sini saja.
- **Inggris — Saheeh International:** dibaca langsung dari
  `api.alquran.cloud/v1/surah/34/en.sahih`, 2026-12-01, seluruh 54 ayat
  (edition.identifier `en.sahih`, name “Saheeh International”). Ini agregator
  API, bukan situs resmi penerbit — edisi Saheeh tetap DRAF menurut standar
  §10 butir 3 sampai verifikasi edisi selesai. Tanda kutip lurus `"` dari API
  dikonversi ke ‘ ’ mengikuti preseden QS 44 (fungsi `js_str` melarang `"`).
  Kejanggalan API dipertahankan apa adanya: ay. 3 berakhir “clear register -”
  (tanda hubung gantung, lanjutan ke ay. 4); ay. 10 berakhir koma (“…iron,”);
  ay. 31 mengandung elipsis “…”. Kutipan yang merentang ay. 7–8
  dipertahankan persis seperti tanda baca API: buka ‘ di ay. 7 (“Shall we
  direct you…”), tutup ’ di akhir ay. 7, dan tutup ’ kedua di akhir klausa
  pertama ay. 8 (“…or is there in him madness?’”) — tanpa menambah tanda
  buka yang tidak ada di API.
- **Terjemahan Arab (`trans.ar`): kosong** (`""`) mengikuti preseden semua
  model prototipe (mis. `burujAyahGuide`); yang trilingual adalah
  `theme` / `note` / `title` / `source` / `modelNote` (ID/EN/AR).

## 4. Mengapa TETAP DRAF (bukan TERVALIDASI)

1. Halaman AyahGuide menyatakan sendiri: *“This is a tadabbur — a contemplative
   reflection. It is not a fatwā.”* **Tidak ada nama penulis di halaman.**
   Ini basis yang sama persis dengan skema AyahGuide QS 91, 61, 32, 69, 85
   (varian), 68 (varian), 44 — yang dalam dossier semuanya berstatus (a), yaitu
   masuk prototipe sebagai DRAF, bukan TERVALIDASI. Menaikkan QS 34 ke
   TERVALIDASI atas dasar yang sama akan melanggar preseden lab sendiri.
2. **Tidak ada pembanding akademik independen untuk skema ini:**
   Farrin 2014 Appendix A (PDF pengguna, dibaca langsung — kata “Saba”
   **0 kali di seluruh buku**; Appendix A hanya memuat QS 2, 3, 13, 50, 51,
   52, 53, 56) tidak memuat QS 34; tidak ada model QS 34 di Heavenly Order
   (survei `dossier-geometri-model-lain-2.md` §2.8 + pencarian web 2026-12-01
   tidak menemukan artikel HO tentang Saba' — hasil pencarian hanya
   menampilkan artikel HO lain, Quran Architecture, dan teks Qur'an).
   Bila kelak ditemukan sumber akademik atas QS 34, status dapat ditinjau
   ulang — bukan sekarang.
3. Jangkar leksikal yang kuat (khususnya *mithqāl dharratin* 3↔22 dan
   *ṣabbārin shakūr* 19, keduanya persis secara leksikal) mendukung
   *koherensi internal* skema, bukan otoritas sumbernya. Keduanya dicatat
   sebagai jangkar, bukan sebagai alasan naik status.
4. **ASIMETRI B′ vs B dicatat, bukan disembunyikan:** B′ 21 ayat vs B 5 ayat
   adalah asimetri pasangan cermin terbesar di model ini. AyahGuide sendiri
   tidak menyembunyikannya (B′ dijabarkan sebagai konfrontasi panjang
   22–42); model ini mencatatnya eksplisit di `modelNote` dan di note
   segmen B′.

## 5. Butir terbuka (bernombor, untuk validasi manusia)

| Butir | Isi | Status |
|---|---|---|
| QS34-D1 | Terjemahan ID 5 segmen (Kemenag 2019 via Bimas) belum dicek ke PDF/cetakan resmi 2019. | Terbuka — cek akhir ke cetakan |
| QS34-D2 | Terjemahan EN 5 segmen (Saheeh International via alquran.cloud) belum dicek ke cetakan; edisi Saheeh masih DRAF (§10 butir 3). | Terbuka — cek edisi + cetakan |
| QS34-D3 | Bagian “The Parallel Dynasties” menyebut pasangan B↔C (10–14 ↔ 15–21) sebagai “the mirrored pair at its center”, sementara bagian “The Ring” menempatkan C sebagai pusat dengan B bercermin pada B′. Dicatat di note segmen C; model mengikuti “The Ring” verbatim. Bukan penghalang masuk; jangan jadikan hibrida tanpa keputusan pengguna. | Terbuka — bukan penghalang masuk |
| QS34-D4 | Ringkasan “With more granularity” menyebut “the closing sequence (42–54)” yang melintasi batas B′/A′ 42|43. Dicatat sebagai pengelompokan prosa; batas ring tetap mengikuti “The Ring” + judul “Walking Through the Surah”. | Terbuka — bukan penghalang masuk |
| QS34-D5 | Tidak ada pembanding akademik independen (lihat §4 butir 2). Bila ditemukan (Farrin/Cuypers/SRA/tesis), status dapat ditinjau ulang. | Terbuka — pantau |
| QS34-D6 | Quran Architecture (`quranarchitecture.com/en/structures/saba/`) punya halaman struktur QS 34 bertahap (vv. 1–9 / 10–21 / …), bukan cincin — situs lain, bukan Heavenly Order. Dicatat sebagai catatan penelitian saja; TIDAK dimasukkan dan TIDAK dicampur. Bila lab kelak ingin pembanding, baca halaman itu penuh dulu. | Terbuka — catatan penelitian |


## 6. Naskah edit untuk koordinator (prototipe TIDAK diedit di sini)

Berkas prototipe: artefak slug `prototipe-geometri-al-qur-an` (edit WAJIB lewat
`artifact.edit`).
**Salinan lokal hanya referensi format, JANGAN diedit:**
`~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html`
(84 model; hitungan terakhir Fase 2 Gelombang 1, QS 44 + Juz 29).
**Ikuti AGENTS.md ruang prototipe + preseden QS 44**
(`hidden_files/juz-29-qs44.md` §6–§8: backup pra-edit, skrip apply
bera-assertion, `node --check`, harness verifikasi, render check).
**Jangan ketik ulang nilai `ar` dari dossier ini** — ambil dari
`hidden_files/model_qs34_block.js` (hasil render `models_qs34.py`)
atau regenerasi dengan `python3 models_qs34.py`.

**PERINGATAN HITUNGAN:** angka 84→85 di bawah ini berlaku terhadap salinan
lokal per 2026-12-01 18:30 UTC. Keputusan pengguna 2026-12-01 10:30 PST
memasukkan model-model QS 77 (AyahGuide utama + varian tesis UIN + pembanding
HO) dan pendelegasian entrinya sedang berjalan — **bila gelombang QS 77 sudah
masuk lebih dulu, hitungan dasar berubah** (mis. 87→88). Koordinator WAJIB
re-grep hitungan saat apply dan menyesuaikan angka 84→85 menjadi
N→N+1 yang benar; klausa `stat1` QS 34 di bawah tetap didahulukan di depan
rantai yang ada, apa pun hitungannya. Nomor baris di bawah juga dari salinan
lokal — verifikasi ulang dengan grep sebelum apply.

### 6.1 Entri model `saba` — sisipkan sesudah `dukhan`, sebelum `buruj: {` di `RING_MODELS`

Blok lengkap ada di §7 (33 baris, `pivotIndex: 2`, 5 segmen, cermin involusi
A↔A′/B↔B′, C tanpa `mirror`). Tanpa `mapStatus` (default DRAF —
preseden gelombang 78–80 dan QS 44). Titik sisip: akhir entri `dukhan`
(baris 2687–2729 salinan lokal), tepat sebelum `buruj: {` (baris 2730).

### 6.2 `MODEL_NAMES` (baris 5385) — tambah sesudah `dukhan`

```js
saba:"Saba' (34) — cincin AyahGuide (DRAF)",
```

Sisipkan sesudah `dukhan:"Ad-Dukhan (44) — cincin AyahGuide (DRAF)",`
(sebelum `takwir:`).

### 6.3 `RING_FOR_SURAH` (baris 5752) — tambah `34:"saba"`

Sisipkan sesudah `44:"dukhan",` (sebelum `69:"haqqah",`).
Urutan di dalam objek tidak fungsional; yang penting kunci 34 ada dan
bernilai `"saba"`.

### 6.4 Tombol — sisipkan sesudah tombol `dukhan` (baris 529), sebelum tombol `buruj`

```html
<button type="button" data-model="saba" aria-pressed="false" data-i18n="btnSaba">Saba' (34) — cincin AyahGuide, pusat 15–21 (DRAF)</button>
```

### 6.5 Kunci i18n `btnSaba` — tambah ke ketiga dict (ID baris 839, EN 924, AR 1009), sesudah `btnDukhan`

- ID: `btnSaba: "Saba' (34) — cincin AyahGuide, pusat 15–21 (DRAF)"`
- EN: `btnSaba: "Saba' (34) — AyahGuide ring, centre 15–21 (DRAFT)"`
- AR: `btnSaba: "سبأ (34) — حلقة AyahGuide، المركز 15–21 (مسودة)"`

### 6.6 Hitungan 84 → 85 (17 tempat — verifikasi dengan grep sesudah edit)

Angka `84` yang merujuk ke hitungan model ada di baris: **423** (`<b>84</b>`),
**435** (mmSub HTML), **466** (mmEsub HTML), **634** (laySub HTML),
**718** (layFoot HTML), **875** (laySub ID), **888** (layFoot ID),
**891** (mmSub ID), **897** (mmEsub ID), **960** (laySub EN),
**973** (layFoot EN), **976** (mmSub EN), **982** (mmEsub EN),
**1045** (laySub AR), **1058** (layFoot AR), **1061** (mmSub AR),
**1067** (mmEsub AR) — ganti `84` → `85` di ketujuh belas tempat itu.
**Jangan** ubah: “QS 81–84” di klausa `stat1` (baris 835 ID, 920 EN,
1005 AR — itu rentang surah, bukan hitungan); “Al-Inshiqaq (84)” (baris
538 — nomor surah); “81–84” di baris 703 (rentang surah); baris CSS
`@media (max-width:840px)`; dan jangan ubah kemunculan `84` lain di dalam
isi model (mis. nomor ayat/halaman).
Klausa `stat1` (span HTML baris 423 + ID baris 835, EN baris 920, AR baris
1005) tidak mengandung angka hitungan 84, tetapi teks “terbaru”-nya harus
diperbarui — dahulukan klausa baru berikut (tanggal tetap 2026-12-01) di
depan rantai “Sebelumnya: …” / “Previously: …” / “سابقًا: …” yang sudah ada
(terapkan ke keempat tempat: span HTML 423 dan ketiga dict):

- ID: `model cincin — terbaru (2026-12-01): 1 model baru masuk sebagai DRAF — Saba' (34) cincin AyahGuide AB/C/B′A′, pusat C 15–21, titik balik ay. 20–21 (Fase 2 Gelombang 2; status (a) dari dossier-geometri-model-lain-2.md §2.8). Sebelumnya: …`
- EN: `ring models — newest (2026-12-01): 1 new model entered as DRAFT — Saba' (34), AyahGuide ring AB/C/B′A′, centre C 15–21, turning point vv. 20–21 (Phase 2 Wave 2; status (a) from dossier-geometri-model-lain-2.md §2.8). Previously: …`
- AR: `نموذجًا حلقيًا — الأحدث (2026-12-01): دخل نموذج جديد واحد بصفة مسودة — سبأ (34)، حلقة AyahGuide ‏AB/C/B′A′، المركز C ‏15–21، ونقطة التحول الآيتان 20–21 (المرحلة 2 الموجة 2؛ الحالة (أ) من dossier-geometri-model-lain-2.md ‏§2.8). سابقًا: …`

Tabel validasi ter-generate otomatis dari `RING_MODELS` (preseden gelombang
78–80 dan QS 44) — mestinya menjadi 85 baris tanpa edit manual; verifikasi
di harness.

## 7. Blok model lengkap (siap tempel — hasil render `models_qs34.py`)

> PERINGATAN PENYALINAN: blok di bawah ini di-render programatik dari
> `models_qs34.py` (nilai `ar` dari Tanzil). Bila koordinator menyalin dari
> berkas ini, jalankan verifikasi §8 sesudah apply; bila ada selisih byte
> pada `ar`, ambil ulang dari `hidden_files/model_qs34_block.js` (bukan dari
> ketikan tangan).

```js
      saba: {
        pivotIndex: 2,
        title: { id:"Struktur cermin — Saba' (QS 34), AyahGuide: AB/C/B′A′ — pusat C 15–21, titik balik ay. 20–21 (DRAF)", en:"Mirror structure — Saba' (QS 34), AyahGuide: AB/C/B′A′ — centre C 15–21, turning point vv. 20–21 (DRAFT)", ar:"البنية المرآتية — سبأ (34)، AyahGuide: ‏AB/C/B′A′ — المركز C ‏15–21، ونقطة التحول الآيتان 20–21 (مسودة)" },
        source: { id:"AyahGuide, «Surah Saba: Reflection & Tadabbur», ayahguide.com/surahs/saba — dibaca langsung 2026-12-01 (perayapan 18:29 UTC): bagian «The Ring» verbatim + bagian «The Turning Point» (poros ay. 20–21) + judul-judul «Walking Through the Surah» mengonfirmasi tiap batas; halaman menyatakan «This is a tadabbur — a contemplative reflection. It is not a fatwā.»; tanpa nama penulis; status DRAF", en:"AyahGuide, 'Surah Saba: Reflection & Tadabbur', ayahguide.com/surahs/saba — read directly 2026-12-01 (crawl 18:29 UTC): the 'The Ring' section verbatim + the 'The Turning Point' section (pivot vv. 20–21) + the 'Walking Through the Surah' headings confirm each boundary; the page states: 'This is a tadabbur — a contemplative reflection. It is not a fatwā.'; no author name; DRAFT status", ar:"AyahGuide، «Surah Saba: Reflection & Tadabbur»، ayahguide.com/surahs/saba — مقروء مباشرة 2026-12-01 (الزحف 18:29 UTC): قسم «The Ring» حرفيًا + قسم «The Turning Point» (المحور الآيتان 20–21) + عناوين «Walking Through the Surah» تؤكد كل حد؛ والصفحة تصرح: «This is a tadabbur — a contemplative reflection. It is not a fatwā.»؛ وبلا اسم كاتب؛ والحالة مسودة" },
        modelNote: { id:"MASUK PROTOTIPE sebagai DRAF — status (a) dari dossier-geometri-model-lain-2.md §2.8, kini diverifikasi ulang dari primer 2026-12-01. Skema: A 1–9 / B 10–14 / C 15–21 (PUSAT) / B′ 22–42 / A′ 43–54; titik balik ay. 20–21. CATATAN KEJUJURAN: (1) satu-satunya sumber adalah AyahGuide — tadabbur kontemplatif anonim, bukan otoritas ilmiah; halaman menyatakan sendiri “This is a tadabbur — a contemplative reflection. It is not a fatwā.” dan tanpa nama penulis — karena itu status tetap DRAF dan TIDAK naik ke TERVALIDASI; (2) tidak ada pembanding akademik independen untuk skema ini: Farrin 2014 Appendix A (PDF pengguna, dibaca langsung — kata “Saba” 0 kali di seluruh buku; Appendix A hanya memuat QS 2, 3, 13, 50, 51, 52, 53, 56) tidak memuat QS 34; tidak ada model QS 34 di Heavenly Order (survei + pencarian web 2026-12-01 tidak menemukan artikel HO tentang Saba'); (3) ASIMETRI: B′ 21 ayat vs B 5 ayat — asimetri terbesar di antara pasangan cermin model ini, dicatat eksplisit, bukan disembunyikan; (4) jangkar leksikal terverifikasi programatik dari teks Tanzil v1.1, bukan dari klaim halaman saja; (5) terjemahan ID/EN tiap segmen masih DRAF — dibaca dari Bimas Islam Kemenag (domain resmi) dan API alquran.cloud (en.sahih), belum dicek ke cetakan; (6) dua nuansa halaman dicatat, bukan dirapikan: (a) bagian “The Parallel Dynasties” menyebut pasangan B↔C (10–14 ↔ 15–21) sebagai “the mirrored pair at its center”, sementara bagian “The Ring” menempatkan C sebagai pusat dengan B bercermin pada B′ — model ini mengikuti “The Ring” verbatim; (b) ringkasan “With more granularity” menyebut “the closing sequence (42–54)” yang melintasi batas B′/A′ 42|43 — pengelompokan prosa, bukan klaim struktural; batas ring tetap mengikuti “The Ring” + judul “Walking Through the Surah”. (7) Quran Architecture (situs lain, quranarchitecture.com) punya halaman struktur QS 34 bertahap, bukan cincin — dicatat sebagai catatan penelitian, TIDAK dimasukkan dan TIDAK dicampur. Peringatan Sinai (2017) atas metode cincin tetap berlaku.", en:"ENTERS THE PROTOTYPE as DRAFT — status (a) from dossier-geometri-model-lain-2.md §2.8, now re-verified from the primary source 2026-12-01. Scheme: A 1–9 / B 10–14 / C 15–21 (CENTRE) / B′ 22–42 / A′ 43–54; turning point vv. 20–21. HONESTY NOTE: (1) the sole source is AyahGuide — anonymous contemplative tadabbur, not a scholarly authority; the page states of itself 'This is a tadabbur — a contemplative reflection. It is not a fatwā.', and carries no author name — hence the status stays DRAFT and does NOT rise to VALIDATED; (2) there is no independent academic corroboration for this scheme: Farrin 2014 Appendix A (the user's PDF, read directly — the word 'Saba' occurs 0 times in the whole book; Appendix A covers only QS 2, 3, 13, 50, 51, 52, 53, 56) has no QS 34; there is no QS 34 model in Heavenly Order (survey + web search 2026-12-01 found no HO article on Saba'); (3) ASYMMETRY: B′ 21 verses vs B 5 verses — the largest mirror-pair asymmetry in this model, stated explicitly, not hidden; (4) the lexical anchors are verified programmatically from the Tanzil v1.1 text, not from the page's claim alone; (5) the ID/EN translations of each segment remain DRAFT — read from Bimas Islam Kemenag (official domain) and the alquran.cloud API (en.sahih), not checked against print; (6) two nuances of the page are recorded, not smoothed over: (a) the 'The Parallel Dynasties' section calls the B↔C pair (10–14 ↔ 15–21) 'the mirrored pair at its center', while the 'The Ring' section makes C the centre with B mirroring B′ — this model follows 'The Ring' verbatim; (b) the 'With more granularity' summary names 'the closing sequence (42–54)', crossing the B′/A′ boundary at 42|43 — a prose grouping, not a structural claim; the ring boundaries still follow 'The Ring' + the 'Walking Through the Surah' headings. (7) Quran Architecture (a different site, quranarchitecture.com) has a stage-structure QS 34 page, not a ring — recorded as a research note, NOT entered and NOT mixed in. Sinai's (2017) warning on the ring method still applies.", ar:"يدخل النموذج مسودةً — الحالة (أ) من dossier-geometri-model-lain-2.md ‏§2.8، وقد أُعيد التحقق منه من الأوليات 2026-12-01. والمخطط: A ‏1–9 / B ‏10–14 / C ‏15–21 (المركز) / B′ ‏22–42 / A′ ‏43–54؛ ونقطة التحول الآيتان 20–21. وملاحظة صدق: (1) المصدر الوحيد AyahGuide — تدبر تأملي بلا اسم كاتب، لا سلطة علمية؛ والصفحة تصرح بنفسها «This is a tadabbur — a contemplative reflection. It is not a fatwā.» — ولذا تبقى الحالة مسودة ولا ترتقي إلى موثّقة؛ (2) ولا مقارنة أكاديمية مستقلة لهذا المخطط: الملحق A عند فارين 2014 (ملف PDF للمستخدم، مقروء مباشرة — وكلمة «Saba» صفر في الكتاب كله؛ والملحق A يحوي السور 2 و3 و13 و50 و51 و52 و53 و56 فقط) لا يحوي سورة 34؛ ولا نموذج لسورة 34 عند Heavenly Order (المسح + البحث على الويب 2026-12-01 لم يعثرا على مقال HO عن سبأ)؛ (3) واللاتناسق: ‏B′ ‏21 آية مقابل B ‏5 آيات — أكبر لاتناسق بين زوجي المرآة في هذا النموذج، مصرّح به صراحة لا مخفيًا؛ (4) والمراسي اللفظية موثّقة برمجيًا من نص تنزيل v1.1، لا من زعم الصفحة وحده؛ (5) وترجمتا ID/EN لكل مقطع ما زالتا مسودة — قُرئتا من Bimas Islam Kemenag (نطاق رسمي) ومن واجهة alquran.cloud ‏(en.sahih)، دون فحص للطبعة المطبوعة؛ (6) ونقطتان من الصفحة مدونتان لا مُسوّاتان: (أ) قسم «The Parallel Dynasties» يسمي زوج B↔C ‏(10–14 ↔ 15–21) «the mirrored pair at its center»، بينما قسم «The Ring» يجعل C مركزًا وB مرآةً لـB′ — والنموذج يتبع «The Ring» حرفيًا؛ (ب) وخلاصة «With more granularity» تسمي «the closing sequence (42–54)» عابرةً حد B′/A′ عند 42|43 — تجميع نثري لا زعم بنيوي؛ وحدود الحلقة تبقى تابعةً لـ«The Ring» + عناوين «Walking Through the Surah». (7) وQuran Architecture (موقع آخر، quranarchitecture.com) له صفحة بنية مرحلية لسورة 34، لا حلقة — مدونة ملاحظة بحث لا غير، لم تُدخل ولم تُخلط. وتحذير سيناي (2017) من منهج الحلقات سارٍ." },
        segments: [
          { pair:"A", lab:"A", ref:"34:1–9", mirror:4,
            theme:{ id:"A: ilmu dan kuasa Allah yang total, dan pengingkaran Hari Kiamat — bingkai kosmologis: pujian pembuka al-ḥamdu lillāh", en:"A: God's total knowledge and power, and the denial of the Hour — cosmological frame: the opening praise al-ḥamdu lillāh", ar:"A: علم الله وقدرته الكليان وإنكار الساعة — الإطار الكوني: حمد الافتتاح «الحمد لله»" },
            ar:"ٱلْحَمْدُ لِلَّهِ ٱلَّذِى لَهُۥ مَا فِى ٱلسَّمَٰوَٰتِ وَمَا فِى ٱلْأَرْضِ وَلَهُ ٱلْحَمْدُ فِى ٱلْـَٔاخِرَةِ ۚ وَهُوَ ٱلْحَكِيمُ ٱلْخَبِيرُ",
            trans:{ id:"“Segala puji bagi Allah yang memiliki segala yang di langit dan yang di bumi serta bagi-Nya segala puji di akhirat. Dialah Yang Maha Bijaksana lagi Maha Teliti. Dia mengetahui apa yang masuk ke dalam bumi, apa yang keluar darinya, apa yang turun dari langit dan apa yang naik kepadanya. Dialah Yang Maha Penyayang lagi Maha Pengampun. Orang-orang yang kufur berkata, “Hari Kiamat itu tidak akan datang kepada kami.” Katakanlah (Nabi Muhammad), “Pasti datang. Demi Tuhanku yang mengetahui yang gaib, kiamat itu pasti mendatangi kamu. Tidak ada yang tersembunyi bagi-Nya sekalipun seberat atom, baik yang di langit maupun yang di bumi, yang lebih kecil daripada itu atau yang lebih besar, kecuali semuanya ada dalam kitab yang jelas (Lauhulmahfuz).” Supaya Dia memberi balasan kepada orang-orang yang beriman dan beramal saleh. Mereka itulah orang-orang yang memperoleh ampunan dan rezeki yang mulia. Orang-orang yang berusaha untuk (menentang) ayat-ayat Kami dengan anggapan dapat melemahkan (Kami), mereka itulah orang-orang yang memperoleh azab, yaitu siksa yang sangat pedih. Orang-orang yang diberi ilmu berpendapat bahwa (wahyu) yang diturunkan kepadamu (Nabi Muhammad) dari Tuhanmu itulah yang benar dan memberi petunjuk ke jalan (Allah) Yang Maha Perkasa lagi Maha Terpuji. Orang-orang yang kufur berkata (kepada teman-temannya), “Maukah kami tunjukkan kepadamu seorang laki-laki (Nabi Muhammad) yang memberitakan kepadamu bahwa apabila badanmu telah dihancurkan sehancur-hancurnya, sesungguhnya kamu pasti (akan dibangkitkan kembali) dalam ciptaan yang baru. Apakah dia mengada-adakan kebohongan besar terhadap Allah atau gila?” (Tidak), tetapi orang-orang yang tidak beriman kepada akhirat itu dalam siksaan dan kesesatan yang jauh. Tidakkah mereka memperhatikan langit dan bumi yang ada di hadapan dan di belakang mereka? Jika menghendakinya, niscaya Kami membenamkan mereka di bumi atau menjatuhkan kepingan-kepingan (benda-benda angkasa) dari langit di atas mereka. Sesungguhnya pada yang demikian itu benar-benar terdapat tanda (kebesaran dan kekuasaan Allah) bagi setiap hamba yang kembali (kepada-Nya).” (1–9)", en:"“[All] praise is [due] to Allah, to whom belongs whatever is in the heavens and whatever is in the earth, and to Him belongs [all] praise in the Hereafter. And He is the Wise, the Acquainted. He knows what penetrates into the earth and what emerges from it and what descends from the heaven and what ascends therein. And He is the Merciful, the Forgiving. But those who disbelieve say, ‘The Hour will not come to us.’ Say, ‘Yes, by my Lord, it will surely come to you. [Allah is] the Knower of the unseen.’ Not absent from Him is an atom's weight within the heavens or within the earth or [what is] smaller than that or greater, except that it is in a clear register - That He may reward those who believe and do righteous deeds. Those will have forgiveness and noble provision. But those who strive against Our verses [seeking] to cause failure - for them will be a painful punishment of foul nature. And those who have been given knowledge see that what is revealed to you from your Lord is the truth, and it guides to the path of the Exalted in Might, the Praiseworthy. But those who disbelieve say, ‘Shall we direct you to a man who will inform you [that] when you have disintegrated in complete disintegration, you will [then] be [recreated] in a new creation?’ Has he invented about Allah a lie or is there in him madness?’ Rather, they who do not believe in the Hereafter will be in the punishment and [are in] extreme error. Then, do they not look at what is before them and what is behind them of the heaven and earth? If We should will, We could cause the earth to swallow them or [could] let fall upon them fragments from the sky. Indeed in that is a sign for every servant turning back [to Allah].” (1–9)", ar:"" },
            note:{ id:"Sisi A skema AyahGuide: pujian total (ay. 1–2 — ilmu Allah atas yang masuk ke bumi, keluar darinya, turun dari langit, naik kepadanya); pengingkaran Kiamat (ay. 3 — “Hari Kiamat tidak akan datang kepada kami”) dijawab dengan sumpah “Demi Tuhanku, pasti datang”; penutup ay. 9 — “jika Kami menghendaki, Kami benamkan mereka ke bumi atau Kami jatuhkan kepingan langit”. Bingkai A↔A′: ilmu dan kuasa di awal (ay. 1–3) ↔ Hari yang tiba dan pengakuan yang terlambat di akhir (ay. 51–54). Jangkar atom: “mithqāl dharratin” ay. 3 ↔ ay. 22 (B′).", en:"Side A of the AyahGuide scheme: total praise (vv. 1–2 — God's knowledge of what enters the earth, emerges from it, descends from heaven, ascends into it); the denial of the Hour (v. 3 — 'The Hour will not come to us') answered by the oath 'Yes, by my Lord, it will surely come to you'; it closes at v. 9 — 'if We should will, We could cause the earth to swallow them or let fall fragments from the sky'. The A↔A′ frame: knowledge and power at the start (vv. 1–3) ↔ the Hour arrived and belief too late at the end (vv. 51–54). The atom anchor: 'mithqāl dharratin' v. 3 ↔ v. 22 (B′).", ar:"طرف A في مخطط AyahGuide: حمد كلي (الآيتان 1–2 — علم الله بما يدخل الأرض ويخرج منها وينزل من السماء ويعرج فيها)؛ وإنكار الساعة (الآية 3 — «لا تأتينا الساعة») يُجاب بالقسم «بلى وربي لتأتينكم»؛ ويُختم المقطع بالآية 9 — «إن نشأ نخسف بهم الأرض أو نسقط عليهم كسفًا من السماء». والإطار A↔A′: العلم والقدرة في الافتتاح (الآيات 1–3) ↔ الساعة الآتية والإيمان المتأخر في الختام (الآيات 51–54). ومرساة الذرة: «مثقال ذرة» في الآية 3 ↔ الآية 22 (في B′)." } },
          { pair:"B", lab:"B", ref:"34:10–14", mirror:3,
            theme:{ id:"B: nikmat bagi yang bersyukur — Dawud dan Sulaiman: besi dilunakkan, angin ditundukkan, jin bekerja", en:"B: blessings given to the grateful — Dawud and Sulayman: iron made soft, the wind subjected, the jinn at work", ar:"B: النعم للشاكرين — داود وسليمان: الحديد يُلَيَّن والريح تُسَخَّر والجن يعملون" },
            ar:"وَلَقَدْ ءَاتَيْنَا دَاوُۥدَ مِنَّا فَضْلًا ۖ يَٰجِبَالُ أَوِّبِى مَعَهُۥ وَٱلطَّيْرَ ۖ وَأَلَنَّا لَهُ ٱلْحَدِيدَ",
            trans:{ id:"“Sungguh, benar-benar telah Kami anugerahkan kepada Daud karunia dari Kami. (Kami berfirman), “Wahai gunung-gunung dan burung-burung, bertasbihlah berulang kali bersama Daud!” Kami telah melunakkan besi untuknya. Buatlah baju-baju besi besar dan ukurlah anyamannya serta kerjakanlah amal saleh. Sesungguhnya Aku Maha Melihat apa yang kamu kerjakan. Bagi Sulaiman (Kami tundukkan) angin yang (jarak tempuh) perjalanannya pada waktu pagi sama dengan perjalanan sebulan dan perjalanannya pada waktu sore sama dengan perjalanan sebulan (pula) serta Kami alirkan cairan tembaga baginya. Sebagian dari jin ada yang bekerja di hadapannya dengan izin Tuhannya. Siapa yang menyimpang di antara mereka dari perintah Kami, Kami rasakan kepadanya azab (neraka) Sa‘ir (yang apinya menyala-nyala). Mereka (para jin) selalu bekerja untuk Sulaiman sesuai dengan kehendaknya. Di antaranya (membuat) gedung-gedung tinggi, patung-patung, piring-piring (besarnya) seperti kolam dan periuk-periuk yang tetap (di atas tungku). Bekerjalah wahai keluarga Daud untuk bersyukur. Sedikit sekali dari hamba-hamba-Ku yang banyak bersyukur. Maka, ketika telah Kami tetapkan kematian (Sulaiman), tidak ada yang menunjukkan kepada mereka kematiannya itu, kecuali rayap yang memakan tongkatnya. Ketika dia telah tersungkur, jin menyadari bahwa sekiranya mengetahui yang gaib, tentu mereka tidak berada dalam siksa yang menghinakan.” (10–14)", en:"“And We certainly gave David from Us bounty. [We said], ‘O mountains, repeat [Our] praises with him, and the birds [as well].’ And We made pliable for him iron, [Commanding him], ‘Make full coats of mail and calculate [precisely] the links, and work [all of you] righteousness. Indeed I, of what you do, am Seeing.’ And to Solomon [We subjected] the wind - its morning [journey was that of] a month - and its afternoon [journey was that of] a month, and We made flow for him a spring of [liquid] copper. And among the jinn were those who worked for him by the permission of his Lord. And whoever deviated among them from Our command - We will make him taste of the punishment of the Blaze. They made for him what he willed of elevated chambers, statues, bowls like reservoirs, and stationary kettles. [We said], ‘Work, O family of David, in gratitude.’ And few of My servants are grateful. And when We decreed for Solomon death, nothing indicated to the jinn his death except a creature of the earth eating his staff. But when he fell, it became clear to the jinn that if they had known the unseen, they would not have remained in humiliating punishment.” (10–14)", ar:"" },
            note:{ id:"Sisi B: Dawud diberi karunia — gunung dan burung bertasbih bersamanya, besi dilunakkan (ay. 10–11); Sulaiman diberi angin, cairan tembaga, dan jin yang bekerja (ay. 12–13); perintah “Bekerjalah wahai keluarga Daud untuk bersyukur” (ay. 13) diikuti tesis surah dalam lima kata: “wa-qalīlun min ʿibādiya al-shakūr” — “sedikit sekali dari hamba-hamba-Ku yang banyak bersyukur” (ay. 13); kematian Sulaiman yang tak diketahui jin (ay. 14) — ironi: yang dikira tahu yang gaib ternyata tidak tahu kematian di depan mereka. Cerminnya B′ (22–42): nikmat yang disyukuri di B ↔ nikmat yang dijadikan bukti dalam konfrontasi di B′; jangkar syukur: “shukran” (ay. 13) ↔ “wa-shkurū lahu” (ay. 15, C).", en:"Side B: Dawud is given bounty — the mountains and birds repeat praises with him, iron is made soft for him (vv. 10–11); Sulayman is given the wind, flowing copper, and jinn at work (vv. 12–13); the command 'Work, O family of David, in gratitude' (v. 13) is followed by the surah's thesis in five words: 'wa-qalīlun min ʿibādiya al-shakūr' — 'and few of My servants are grateful' (v. 13); Sulayman's death unknown to the jinn (v. 14) — the irony: those thought to know the unseen did not know a death before their eyes. Its mirror B′ (22–42): blessings received with gratitude in B ↔ blessings turned into evidence in the confrontation in B′; the gratitude anchor: 'shukran' (v. 13) ↔ 'wa-shkurū lahu' (v. 15, C).", ar:"طرف B: داود يُعطى الفضل — الجبال والطير تؤوّب معه، والحديد يُلان له (الآيتان 10–11)؛ وسليمان يُعطى الريح وعين القطر والجن يعملون (الآيتان 12–13)؛ والأمر «اعملوا آل داود شكرًا» (الآية 13) تليه أطروحة السورة في خمس كلمات: «وقليل من عبادي الشكور» (الآية 13)؛ وموت سليمان الذي لم تعلمه الجن (الآية 14) — سخرية: من ظُنّ بهم علم الغيب لم يعلموا موتًا أمامهم. ومرآته B′ ‏(22–42): النعمة المشكورة في B ↔ النعمة حجة في المواجهة في B′؛ ومرساة الشكر: «شكرًا» (الآية 13) ↔ «واشكروا له» (الآية 15، في C)." } },
          { pair:"C", lab:"C", ref:"34:15–21",
            theme:{ id:"Pusat C: nikmat bagi yang tidak bersyukur — Saba': dua kebun, banjir bendungan, dan taruhan Iblis yang terbukti", en:"Centre C: blessings given to the ungrateful — Saba': two gardens, the flood of the dam, and Iblis's wager confirmed", ar:"المركز C: النعم لغير الشاكرين — سبأ: جنتان وسيل العرم ورِهان إبليس الذي تحقّق" },
            ar:"لَقَدْ كَانَ لِسَبَإٍ فِى مَسْكَنِهِمْ ءَايَةٌ ۖ جَنَّتَانِ عَن يَمِينٍ وَشِمَالٍ ۖ كُلُوا۟ مِن رِّزْقِ رَبِّكُمْ وَٱشْكُرُوا۟ لَهُۥ ۚ بَلْدَةٌ طَيِّبَةٌ وَرَبٌّ غَفُورٌ",
            trans:{ id:"“Sungguh, pada (kaum) Saba’ benar-benar ada suatu tanda (kebesaran dan kekuasaan Allah) di tempat kediaman mereka, yaitu dua bidang kebun di sebelah kanan dan kiri. (Kami berpesan kepada mereka,) “Makanlah rezeki (yang dianugerahkan) Tuhanmu dan bersyukurlah kepada-Nya. (Negerimu) adalah negeri yang baik (nyaman), sedangkan (Tuhanmu) Tuhan Yang Maha Pengampun.” Akan tetapi, mereka berpaling sehingga Kami datangkan kepada mereka banjir besar dan Kami ganti kedua kebun mereka dengan dua kebun yang ditumbuhi (pohon-pohon) berbuah pahit, pohon asal (sejenis cemara) dan sedikit pohon sidir (bidara). Demikianlah, Kami balas mereka karena kekafirannya. Kami tidak menjatuhkan azab, kecuali hanya kepada orang-orang yang sangat kufur. Kami jadikan antara mereka dan negeri-negeri yang Kami berkahi (Syam) beberapa negeri yang berdekatan dan Kami tetapkan antara negeri-negeri itu (jarak) perjalanan. Berjalanlah kamu di negeri-negeri itu pada malam dan siang hari dengan aman. Mereka berkata, “Ya Tuhan kami, jauhkanlah jarak perjalanan kami,” dan (mereka) menzalimi diri sendiri. Kami jadikan mereka buah bibir dan Kami hancurkan mereka sehancur-hancurnya. Sesungguhnya pada yang demikian itu benar-benar terdapat tanda-tanda (kebesaran dan kekuasaan Allah) bagi setiap orang yang sangat sabar lagi sangat bersyukur. Sungguh, Iblis benar-benar telah meyakinkan mereka terhadap kebenaran sangkaannya. Lalu, mereka mengikutinya, kecuali sebagian dari orang-orang mukmin. Tidak ada kekuasaan (Iblis) terhadap mereka, kecuali agar Kami dapat membedakan siapa yang beriman pada akhirat dan siapa yang ragu-ragu tentang (akhirat) itu. Tuhanmu Maha Memelihara segala sesuatu.” (15–21)", en:"“There was for [the tribe of] Saba' in their dwelling place a sign: two [fields of] gardens on the right and on the left. [They were told], ‘Eat from the provisions of your Lord and be grateful to Him. A good land [have you], and a forgiving Lord.’ But they turned away [refusing], so We sent upon them the flood of the dam, and We replaced their two [fields of] gardens with gardens of bitter fruit, tamarisks and something of sparse lote trees. [By] that We repaid them because they disbelieved. And do We [thus] repay except the ungrateful? And We placed between them and the cities which We had blessed [many] visible cities. And We determined between them the [distances of] journey, [saying], ‘Travel between them by night or day in safety.’ But [insolently] they said, ‘Our Lord, lengthen the distance between our journeys,’ and wronged themselves, so We made them narrations and dispersed them in total dispersion. Indeed in that are signs for everyone patient and grateful. And Iblees had already confirmed through them his assumption, so they followed him, except for a party of believers. And he had over them no authority except [it was decreed] that We might make evident who believes in the Hereafter from who is thereof in doubt. And your Lord, over all things, is Guardian.” (15–21)", ar:"" },
            note:{ id:"POROS surah menurut AyahGuide: “The center of the ring — the Saba narrative and the Iblis verse — is the gravitational core.” Titik balik ay. 20–21: “wa-laqad ṣaddaqa ʿalayhim Iblīsu ẓannahu fa-ittabaʿūhu” — “Iblis benar-benar telah meyakinkan mereka terhadap kebenaran sangkaannya, lalu mereka mengikutinya” — “The pivot falls at ayah 20-21”. Saba' diberi dua kebun di kanan dan kiri dengan perintah “makanlah rezeki Tuhanmu dan bersyukurlah” (ay. 15); mereka berpaling — banjir bendungan, dua kebun diganti kebun berbuah pahit (ay. 16); “wa-mazzaqnāhum kulla mumazzaq” — “Kami hancurkan mereka sehancur-hancurnya” (ay. 19) menjadi peribahasa Arab; ay. 19 menutup dengan kompas moral surah: “ṣabbārin shakūr” — sangat sabar lagi sangat bersyukur. Ay. 21: Iblis tidak punya kekuasaan atas mereka — ujian ini hanya untuk membedakan siapa yang beriman pada akhirat. AyahGuide juga mencatat pasangan cermin B↔C (“The Parallel Dynasties”) — Dawud-Sulaiman (10–14) ↔ Saba' (15–21): nikmat yang sama luar biasanya, perintah yang sama (“bekerjalah dalam syukur” / “makanlah dan bersyukurlah”), akhir yang berlawanan; pasangan itu dicatat di sini sebagai pengamatan tambahan AyahGuide, bukan skema tandingan — model ini mengikuti bagian “The Ring” halaman itu verbatim.", en:"The surah's PIVOT in AyahGuide: 'The center of the ring — the Saba narrative and the Iblis verse — is the gravitational core.' The turning point is vv. 20–21: 'wa-laqad ṣaddaqa ʿalayhim Iblīsu ẓannahu fa-ittabaʿūhu' — 'And Iblees had already confirmed through them his assumption, so they followed him' — 'The pivot falls at ayah 20-21'. Saba' is given two gardens on the right and on the left, with the command 'Eat from the provisions of your Lord and be grateful to Him' (v. 15); they turn away — the flood of the dam, the two gardens replaced by gardens of bitter fruit (v. 16); 'wa-mazzaqnāhum kulla mumazzaq' — 'We dispersed them in total dispersion' (v. 19) became an Arabic proverb; v. 19 closes with the surah's moral compass: 'ṣabbārin shakūr' — patient and grateful. Verse 21: Iblis has no authority over them — this test only distinguishes who believes in the Hereafter. AyahGuide also records a mirrored pair B↔C ('The Parallel Dynasties') — Dawud-Sulayman (10–14) ↔ Saba' (15–21): blessings equally extraordinary, the same command ('work in gratitude' / 'eat and be grateful'), opposite endings; that pair is recorded here as an additional AyahGuide observation, not a competing scheme — this model follows the page's 'The Ring' section verbatim.", ar:"محور السورة عند AyahGuide: «The center of the ring — the Saba narrative and the Iblis verse — is the gravitational core.» ونقطة التحول الآيتان 20–21: «ولقد صدّق عليهم إبليس ظنه فاتبعوه» — «The pivot falls at ayah 20-21». وسُبأ تُعطى جنتين عن اليمين والشمال مع الأمر «كلوا من رزق ربكم واشكروا له» (الآية 15)؛ فأعرضوا — فسيل العرم، واستُبدلت الجنتان بجنتين ذواتي أكل خمط (الآية 16)؛ و«ومزقناهم كل ممزق» (الآية 19) صار مثلًا عربيًا؛ وتختم الآية 19 ببوصلة السورة الأخلاقية: «صبّار شكور». والآية 21: ليس لإبليس سلطان عليهم — والابتلاء ليميز من يؤمن بالآخرة. ويسجل AyahGuide أيضًا زوجًا متوازيًا B↔C ‏(10–14 ↔ 15–21) بعنوان «The Parallel Dynasties» — داود وسليمان ↔ سبأ: النعمة نفسها عظيمة، والأمر نفسه («اعملوا شكرًا» / «كلوا واشكروا»)، والنهاية متعاكسة؛ وهذا الزوج مدوّن هنا ملاحظة إضافية من AyahGuide، لا مخططًا منافسًا — والنموذج يتبع قسم «The Ring» في الصفحة حرفيًا." } },
          { pair:"B", lab:"B′", ref:"34:22–42", mirror:1,
            theme:{ id:"B′: konfrontasi — setiap sandaran palsu dilucuti, harta terungkap sebagai ujian", en:"B′: the confrontation — every false support exposed, wealth revealed as test", ar:"B′: المواجهة — كل سند باطل يُعرَّى والمال يُكشَف اختبارًا" },
            ar:"قُلِ ٱدْعُوا۟ ٱلَّذِينَ زَعَمْتُم مِّن دُونِ ٱللَّهِ ۖ لَا يَمْلِكُونَ مِثْقَالَ ذَرَّةٍ فِى ٱلسَّمَٰوَٰتِ وَلَا فِى ٱلْأَرْضِ وَمَا لَهُمْ فِيهِمَا مِن شِرْكٍ وَمَا لَهُۥ مِنْهُم مِّن ظَهِيرٍ",
            trans:{ id:"“Katakanlah (Nabi Muhammad), “Serulah mereka yang kamu anggap (sebagai tuhan) selain Allah! Mereka tidak memiliki (kekuasaan) seberat zarah pun di langit dan di bumi. Mereka juga sama sekali tidak mempunyai peran serta dalam (penciptaan) langit dan bumi dan tidak ada di antara mereka yang menjadi pembantu bagi-Nya.” Tidaklah berguna syafaat (pertolongan) di sisi-Nya, kecuali bagi orang yang diizinkan-Nya sehingga apabila telah dihilangkan ketakutan dari hatinya, mereka berkata, “Apa yang difirmankan Tuhanmu?” Mereka menjawab, “Kebenaran.” Dialah Yang Maha Tinggi lagi Maha Besar. Katakanlah (Nabi Muhammad), “Siapakah yang menganugerahkan rezeki kepadamu dari langit dan bumi?” Katakanlah, “Allah.” Sesungguhnya kami atau kamu (orang-orang musyrik) benar-benar berada di dalam petunjuk atau dalam kesesatan yang nyata. Katakanlah, “Kamu tidak akan dimintai pertanggungjawaban atas apa yang kami kerjakan dan kami tidak akan dimintai pertanggungjawaban atas apa yang kamu kerjakan.” Katakanlah, “Tuhan kita (pada hari Kiamat) akan mengumpulkan kita, kemudian memutuskan (perkara) di antara kita dengan hak. Dialah Yang Maha Pemberi keputusan lagi Maha Mengetahui.” Katakanlah, “Perlihatkanlah kepadaku (sesembahan) yang kamu sertakan dengan-Nya sebagai sekutu-sekutu. Tidaklah (sama). Akan tetapi, Dialah Allah Yang Maha Perkasa lagi Maha Bijaksana.” Tidaklah Kami mengutus engkau (Nabi Muhammad), kecuali kepada seluruh manusia sebagai pembawa berita gembira dan pemberi peringatan. Akan tetapi, kebanyakan manusia tidak mengetahuinya. Mereka berkata, “Kapankah (datangnya) janji ini jika kamu orang-orang benar?” Katakanlah (Nabi Muhammad), “Bagimu ada hari yang telah dijanjikan (hari Kiamat). Kamu tidak dapat meminta penundaan sesaat pun dan tidak pula percepatan.” Orang-orang yang kufur berkata, “Kami tidak akan pernah beriman kepada Al-Qur’an ini dan tidak (pula) kepada (kitab) yang sebelumnya.” (Alangkah mengerikan) jika engkau (Nabi Muhammad) melihat orang-orang zalim ketika mereka dihadapkan kepada Tuhannya (saat) sebagian mereka mengembalikan perkataan kepada sebagian yang lain (saling berbantah). (Para pengikut) yang dianggap lemah berkata kepada (para pemimpin) yang menyombongkan diri, “Seandainya bukan karenamu, niscaya kami menjadi orang-orang mukmin.” (Para pemimpin) yang menyombongkan diri berkata kepada (para pengikut) yang dianggap lemah, “Kamikah yang telah menghalangimu untuk memperoleh petunjuk setelah ia datang kepadamu? (Tidak!) Sebenarnya kamulah para pendurhaka.” Orang-orang yang dianggap lemah berkata kepada orang-orang yang menyombongkan diri, “(Tidak!) Sebenarnya tipu daya(-mu) pada waktu malam dan siang (yang menghalangi kami) ketika kamu menyuruh kami agar kufur kepada Allah dan menjadikan tandingan-tandingan bagi-Nya.” (Kedua kelompok itu) menyembunyikan penyesalan ketika melihat azab dan Kami pasangkan belenggu di leher orang-orang yang kufur. Bukankah mereka (tidak) akan dibalas, melainkan (sesuai dengan) apa yang telah mereka kerjakan? Tidaklah Kami utus pemberi peringatan ke suatu negeri, kecuali orang-orang yang hidup mewah (di negeri itu) berkata, “Sesungguhnya kami ingkar pada kerasulanmu.” Mereka berkata, “Kami memiliki lebih banyak harta dan anak (daripadamu) dan kami tidak akan diazab.” Katakanlah (Nabi Muhammad), “Sesungguhnya Allah melapangkan rezeki kepada siapa yang Dia kehendaki dan menyempitkan(-nya). Akan tetapi, kebanyakan manusia tidak mengetahui(-nya).” Bukanlah harta atau anak-anakmu yang mendekatkan kamu kepada Kami sedekat-dekatnya, melainkan orang yang beriman dan beramal saleh. Mereka itulah yang memperoleh balasan yang berlipat ganda atas apa yang mereka kerjakan. Mereka aman sentosa di tempat-tempat yang tinggi (dalam surga). Orang-orang yang berusaha (menentang) ayat-ayat Kami untuk melemahkan (kemauan untuk beriman), mereka itu dihadirkan di dalam azab (neraka). Katakanlah (Nabi Muhammad), “Sesungguhnya Tuhanku melapangkan rezeki kepada siapa yang Dia kehendaki di antara hamba-hamba-Nya dan menyempitkannya.” Suatu apa pun yang kamu infakkan pasti Dia akan menggantinya. Dialah sebaik-baik pemberi rezeki. (Ingatlah) pada hari ketika Dia mengumpulkan mereka semua, kemudian berfirman kepada malaikat, “Apakah hanya kepadamu selama ini mereka menyembah?” Malaikat menjawab, “Maha Suci Engkau. Engkaulah pelindung kami, bukan mereka. Sebenarnya, mereka selalu menyembah jin (dan) kebanyakan mereka beriman kepadanya.” Pada hari ini sebagian kamu tidak kuasa (mendatangkan) manfaat dan (menolak) mudarat kepada sebagian yang lain. Kami katakan kepada orang-orang yang zalim, “Rasakanlah olehmu azab neraka yang selalu kamu dustakan!”” (22–42)", en:"“Say, [O Muhammad], ‘Invoke those you claim [as deities] besides Allah.’ They do not possess an atom's weight [of ability] in the heavens or on the earth, and they do not have therein any partnership [with Him], nor is there for Him from among them any assistant. And intercession does not benefit with Him except for one whom He permits. [And those wait] until, when terror is removed from their hearts, they will say [to one another], ‘What has your Lord said?’ They will say, ‘The truth.’ And He is the Most High, the Grand. Say, ‘Who provides for you from the heavens and the earth?’ Say, ‘Allah. And indeed, we or you are either upon guidance or in clear error.’ Say, ‘You will not be asked about what we committed, and we will not be asked about what you do.’ Say, ‘Our Lord will bring us together; then He will judge between us in truth. And He is the Knowing Judge.’ Say, ‘Show me those whom you have attached to Him as partners. No! Rather, He [alone] is Allah, the Exalted in Might, the Wise.’ And We have not sent you except comprehensively to mankind as a bringer of good tidings and a warner. But most of the people do not know. And they say, ‘When is this promise, if you should be truthful?’ Say, ‘For you is the appointment of a Day [when] you will not remain thereafter an hour, nor will you precede [it].’ And those who disbelieve say, ‘We will never believe in this Qur'an nor in that before it.’ But if you could see when the wrongdoers are made to stand before their Lord, refuting each other's words... Those who were oppressed will say to those who were arrogant, ‘If not for you, we would have been believers.’ Those who were arrogant will say to those who were oppressed, ‘Did we avert you from guidance after it had come to you? Rather, you were criminals.’ Those who were oppressed will say to those who were arrogant, ‘Rather, [it was your] conspiracy of night and day when you were ordering us to disbelieve in Allah and attribute to Him equals.’ But they will [all] confide regret when they see the punishment; and We will put shackles on the necks of those who disbelieved. Will they be recompensed except for what they used to do? And We did not send into a city any warner except that its affluent said, ‘Indeed we, in that with which you were sent, are disbelievers.’ And they said, ‘We are more [than the believers] in wealth and children, and we are not to be punished.’ Say, ‘Indeed, my Lord extends provision for whom He wills and restricts [it], but most of the people do not know.’ And it is not your wealth or your children that bring you nearer to Us in position, but it is [by being] one who has believed and done righteousness. For them there will be the double reward for what they did, and they will be in the upper chambers [of Paradise], safe [and secure]. And the ones who strive against Our verses to cause [them] failure - those will be brought into the punishment [to remain]. Say, ‘Indeed, my Lord extends provision for whom He wills of His servants and restricts [it] for him. But whatever thing you spend [in His cause] - He will compensate it; and He is the best of providers.’ And [mention] the Day when He will gather them all and then say to the angels, ‘Did these [people] used to worship you?’ They will say, ‘Exalted are You! You, [O Allah], are our benefactor not them. Rather, they used to worship the jinn; most of them were believers in them.’ But today you do not hold for one another [the power of] benefit or harm, and We will say to those who wronged, ‘Taste the punishment of the Fire, which you used to deny.’” (22–42)", ar:"" },
            note:{ id:"Cermin B: konfrontasi panjang (21 ayat — segmen terpanjang surah; ASIMETRI: B′ 21 ayat vs B 5 ayat, dicatat eksplisit di sini). Dua sub-bagian menurut judul “Walking Through the Surah”: “The Confrontation” (22–33) — seruan kepada sesembahan selain Allah (ay. 22), syafaat (ay. 23), rentetan “qul” (ay. 22, 24–27, 30, 36, 39 — 8 dari 13 “qul” pembuka ayat di surah ini), utusan untuk seluruh manusia (ay. 28), janji Hari yang dijanjikan (ay. 30), perdebatan orang lemah vs orang sombong (ay. 31–33) — dan “The Reckoning” (34–42) — orang mewah menolak (ay. 34–35), “Tuhanku melapangkan rezeki dan menyempitkannya” (ay. 36, diulang ay. 39 — jangkar yabsuṭu/yaqdiru), “bukan harta atau anakmu yang mendekatkanmu kepada Kami” (ay. 37), kesaksian malaikat (ay. 40–41), “pada hari ini sebagian kamu tidak kuasa memberi manfaat atau mudarat” (ay. 42). Jangkar “qul” — perintah “katakanlah” berdentum belasan kali, terkonsentrasi di segmen ini (AyahGuide, “The Grammatical Architecture”). Jangkar atom: ay. 22 “mithqāl dharratin” menjawab ay. 3.", en:"Mirror of B: a long confrontation (21 verses — the surah's longest segment; ASYMMETRY: B′ 21 verses vs B 5 verses, stated explicitly here). Two sub-sections in the 'Walking Through the Surah' headings: 'The Confrontation' (22–33) — the call upon deities besides Allah (v. 22), intercession (v. 23), the drumbeat of 'qul' (vv. 22, 24–27, 30, 36, 39 — 8 of the surah's 13 verse-initial 'qul's), the messenger to all mankind (v. 28), the appointed Day (v. 30), the debate of the oppressed vs the arrogant (vv. 31–33) — and 'The Reckoning' (34–42) — the affluent refuse (vv. 34–35), 'my Lord extends provision and restricts it' (v. 36, repeated in v. 39 — the yabsuṭu/yaqdiru anchor), 'it is not your wealth or children that bring you nearer to Us' (v. 37), the angels' testimony (vv. 40–41), 'today you do not hold for one another benefit or harm' (v. 42). The 'qul' anchor — the command 'say' drums roughly a dozen times, concentrated in this segment (AyahGuide, 'The Grammatical Architecture'). The atom anchor: v. 22 'mithqāl dharratin' answers v. 3.", ar:"مرآة B: مواجهة طويلة (21 آية — أطول مقطع في السورة؛ واللاتناسق: ‏B′ ‏21 آية مقابل B ‏5 آيات، مصرّح به هنا صراحة). وقسمان فرعيان بحسب عناوين «Walking Through the Surah»: «المواجهة» (22–33) — الدعاء إلى ما زُعم من دون الله (الآية 22)، والشفاعة (الآية 23)، وسلسلة «قل» (الآيات 22، 24–27، 30، 36، 39 — 8 من 13 «قل» افتتاحية في السورة)، والرسول إلى الناس كافة (الآية 28)، وميعاد اليوم (الآية 30)، وجدال المستضعفين والمستكبرين (الآيات 31–33) — و«الحساب» (34–42) — المترفون يرفضون (الآيتان 34–35)، و«ربي يبسط الرزق ويقدر» (الآية 36، وتتكرر في الآية 39 — مرساة يبسط/يقدر)، و«ما أموالكم ولا أولادكم بالتي تقربكم عندنا زلفى» (الآية 37)، وشهادة الملائكة (الآيتان 40–41)، و«فاليوم لا يملك بعضكم لبعض نفعًا ولا ضرًا» (الآية 42). ومرساة «قل» — الأمر «قل» يتردد نحو اثنتي عشرة مرة، مركّزًا في هذا المقطع (AyahGuide، «The Grammatical Architecture»). ومرساة الذرة: الآية 22 «مثقال ذرة» تجيب الآية 3." } },
          { pair:"A", lab:"A′", ref:"34:43–54", mirror:0,
            theme:{ id:"A′: Hari itu tiba, pengingkaran terbukti salah — pertanyaan terakhir: apa yang akan kamu lakukan dengan kebenaran ini?", en:"A′: the Hour arrives, the denial is proven wrong — the final question: what will you do with this truth?", ar:"A′: الساعة تأتي والإنكار يثبت باطلًا — السؤال الأخير: ماذا تفعل بهذه الحقيقة؟" },
            ar:"وَإِذَا تُتْلَىٰ عَلَيْهِمْ ءَايَٰتُنَا بَيِّنَٰتٍ قَالُوا۟ مَا هَٰذَآ إِلَّا رَجُلٌ يُرِيدُ أَن يَصُدَّكُمْ عَمَّا كَانَ يَعْبُدُ ءَابَآؤُكُمْ وَقَالُوا۟ مَا هَٰذَآ إِلَّآ إِفْكٌ مُّفْتَرًى ۚ وَقَالَ ٱلَّذِينَ كَفَرُوا۟ لِلْحَقِّ لَمَّا جَآءَهُمْ إِنْ هَٰذَآ إِلَّا سِحْرٌ مُّبِينٌ",
            trans:{ id:"“Apabila dibacakan kepada mereka ayat-ayat Kami yang terang, mereka berkata, “Orang ini tidak lain hanya ingin menghalang-halangi kamu dari apa yang biasa disembah oleh nenek moyangmu.” Mereka berkata, “(Al-Qur’an) ini tidak lain hanyalah kebohongan yang diada-adakan saja.” Orang-orang yang kufur berkata tentang kebenaran (Al-Qur’an) ketika ia datang kepada mereka, “Ini tidak lain hanyalah sihir yang nyata.” Tidaklah Kami berikan kepada mereka kitab apa pun yang mereka pelajari dan tidak (pula) Kami utus seorang pemberi peringatan kepada mereka sebelum engkau (Nabi Muhammad). Orang-orang sebelum mereka (kafir Makkah) telah mendustakan (para rasul). Padahal, mereka (kafir Makkah) itu belum sampai (menerima) sepersepuluh dari apa (nikmat) yang telah Kami anugerahkan kepada orang-orang terdahulu itu, lalu mereka mendustakan para rasul-Ku. Maka, (lihatlah) bagaimana dahsyatnya akibat kemurkaan-Ku. Katakanlah (Nabi Muhammad), “Aku hendak menasihatimu dengan satu hal saja, (yaitu) agar kamu bangkit karena Allah, baik berdua-dua maupun sendiri-sendiri, kemudian memikirkan (perihal Nabi Muhammad). Kawanmu itu tidak gila sedikit pun. Dia tidak lain hanyalah pemberi peringatan bagi kamu bahwa di hadapanmu ada azab yang keras.” Katakanlah (Nabi Muhammad), “Imbalan yang aku minta kepadamu (dari dakwah ini) hanya untuk kamu (sendiri). Imbalanku hanyalah dari Allah dan Dia Maha Menyaksikan segala sesuatu.” Katakanlah (Nabi Muhammad), “Sesungguhnya Tuhanku melempar (kebatilan) dengan kebenaran. Dia Maha Mengetahui segala yang gaib.” Katakanlah, “Kebenaran telah datang dan yang batil itu tidak akan memulai dan tidak (pula) akan mengulangi.” Katakanlah, “Jika aku sesat, sesungguhnya aku sesat untuk diriku sendiri dan jika aku mendapat petunjuk, hal itu disebabkan apa yang diwahyukan Tuhanku kepadaku. Sesungguhnya Dia Maha Mendengar lagi Maha Dekat.” (Alangkah mengerikan) seandainya engkau melihat ketika mereka (orang-orang kafir) terperanjat ketakutan (pada hari Kiamat). Mereka tidak dapat melepaskan diri dan ditangkap dari tempat yang dekat (untuk diseret ke neraka). (Ketika melihat azab) mereka berkata, “Kami beriman kepadanya (kebenaran).” Namun, bagaimana mungkin (di akhirat) mereka dapat mencapai keimanan (dengan mudah) dari tempat yang jauh (dunia fana)? Sungguh, mereka telah kufur terhadap kebenaran sebelum itu (ketika di dunia) dan melontarkan (keraguan) tentang yang gaib dari tempat yang jauh. Diberilah penghalang antara mereka dan apa yang mereka inginkan sebagaimana yang dilakukan terhadap orang-orang terdahulu yang serupa dengan mereka. Sesungguhnya mereka dahulu (di dunia) dalam keraguan yang mendalam.” (43–54)", en:"“And when our verses are recited to them as clear evidences, they say, ‘This is not but a man who wishes to avert you from that which your fathers were worshipping.’ And they say, ‘This is not except a lie invented.’ And those who disbelieve say of the truth when it has come to them, ‘This is not but obvious magic.’ And We had not given them any scriptures which they could study, and We had not sent to them before you, [O Muhammad], any warner. And those before them denied, and the people of Makkah have not attained a tenth of what We had given them. But the former peoples denied My messengers, so how [terrible] was My reproach. Say, ‘I only advise you of one [thing] - that you stand for Allah, [seeking truth] in pairs and individually, and then give thought.’ There is not in your companion any madness. He is only a warner to you before a severe punishment. Say, ‘Whatever payment I might have asked of you - it is yours. My payment is only from Allah, and He is, over all things, Witness.’ Say, ‘Indeed, my Lord projects the truth. Knower of the unseen.’ Say, ‘The truth has come, and falsehood can neither begin [anything] nor repeat [it].’ Say, ‘If I should err, I would only err against myself. But if I am guided, it is by what my Lord reveals to me. Indeed, He is Hearing and near.’ And if you could see when they are terrified but there is no escape, and they will be seized from a place nearby. And they will [then] say, ‘We believe in it!’ But how for them will be the taking [of faith] from a place far away? And they had already disbelieved in it before and would assault the unseen from a place far away. And prevention will be placed between them and what they desire, as was done with their kind before. Indeed, they were in disquieting denial.” (43–54)", ar:"" },
            note:{ id:"Cermin A: surah ditutup dengan tuduhan terhadap Nabi (ay. 43 — “orang ini hanya ingin menghalangimu dari sesembahan nenek moyangmu”; “ini sihir yang nyata”), jawaban “berdirilah karena Allah, berdua-dua atau sendiri-sendiri, lalu pikirkanlah” (ay. 46 — satu-satunya resep surah: kesendirian dan ketulusan), rentetan “qul” penutup (ay. 46–50), lalu adegan pembalikan: “seandainya engkau melihat ketika mereka terperanjat ketakutan” (ay. 51), “kami beriman kepadanya!” — “bagaimana mungkin mereka mencapai keimanan dari tempat yang jauh?” (ay. 52 — tanāwush, tangan yang menggapai dari jauh), dan penutup ay. 54: “diberilah penghalang antara mereka dan apa yang mereka inginkan” — kata terakhir surah “murīb” (keraguan yang mendalam). Bingkai A↔A′: pujian pembuka al-ḥamdu lillāh (ay. 1) ↔ keraguan penutup (ay. 54); pengingkaran Kiamat (ay. 3, 7–8) ↔ pengakuan yang terlambat (ay. 52–53). Cincin tertutup; status tetap DRAF.", en:"Mirror of A: the surah closes with the accusations against the Prophet (v. 43 — 'This is not but a man who wishes to avert you from that which your fathers were worshipping'; 'This is not but obvious magic'), the answer 'stand for Allah, in pairs and individually, and then give thought' (v. 46 — the surah's single prescription: solitude and sincerity), the closing drumbeat of 'qul' (vv. 46–50), then the scene of reversal: 'if you could see when they are terrified' (v. 51), 'We believe in it!' — 'But how for them will be the taking [of faith] from a place far away?' (v. 52 — tanāwush, the hand reaching from afar), and the close of v. 54: 'prevention will be placed between them and what they desire' — the surah's last word 'murīb' (disquieting doubt). The A↔A′ frame: the opening praise al-ḥamdu lillāh (v. 1) ↔ the closing doubt (v. 54); the denial of the Hour (vv. 3, 7–8) ↔ the belated confession (vv. 52–53). The ring closes; its status remains DRAFT.", ar:"مرآة A: تُختم السورة باتهام النبي (الآية 43 — «ما هذا إلا رجل يريد أن يصدكم عما كان يعبد آباؤكم»؛ «إن هذا إلا سحر مبين»)، وبالجواب «أن تقوموا لله مثنى وفرادى ثم تتفكروا» (الآية 46 — وصفة السورة الوحيدة: الخلوة والصدق)، وسلسلة «قل» الختامية (الآيات 46–50)، ثم مشهد الانقلاب: «ولو ترى إذ فزعوا» (الآية 51)، و«وقالوا آمنا به!» — «وأنى لهم التناوش من مكان بعيد» (الآية 52 — التناوش، اليد تمتد من بعيد)، وتختم الآية 54: «وحيل بينهم وبين ما يشتهون» — والكلمة الأخيرة للسورة «مريب» (شك مريب). والإطار A↔A′: حمد الافتتاح «الحمد لله» (الآية 1) ↔ الشك الختامي (الآية 54)؛ وإنكار الساعة (الآيات 3، 7–8) ↔ الإيمان المتأخر (الآيتان 52–53). والحلقة تُغلق؛ والحالة تبقى مسودة." } }
        ]
      },
```

## 8. Verifikasi yang sudah lolos (sesi ini)

1. AyahGuide dibaca langsung 2026-12-01 (perayapan 18:29 UTC, 402 baris):
   skema “The Ring” verbatim = dossier pendahulu; poros ay. 20–21 dari bagian
   “The Turning Point”; tiap batas dikonfirmasi independen oleh judul
   “Walking Through the Surah” (B′ terbelah 22–33 + 34–42 di dalam B′).
2. Tanzil v1.1: QS 34 = 54 ayat; SHA-256 berkas sama dengan hash tercatat
   dossier QS 50 dan QS 44 (`4b91f9e6…22e26f`); cakupan segmen 1–54 lengkap
   tanpa celah/tumpang tindih (programatik).
3. Jangkar leksikal: 13 pengecekan fragmen substring terhadap Tanzil — semua
   OK (§2.2; termasuk *mithqāl* 3↔22 dengan i'rab berbeda, *murīb* akhir
   34:54 dengan U+06ED, dan hitungan *qul* pembuka ayat: 13 total — 8 di B′,
   5 di A′ — cocok dengan “roughly a dozen” AyahGuide).
4. Farrin 2014: kata “Saba” 0 kali di seluruh PDF pengguna (5.363 baris teks
   hasil `pdftotext`); Appendix A hanya memuat QS 2, 3, 13, 50, 51, 52, 53,
   56 — tidak ada QS 34. Heavenly Order: pencarian web 2026-12-01 tidak
   menemukan artikel HO tentang Saba'.
5. Blok JS: `node --check` lolos (33 baris, dibungkus `var RING_MODELS`);
   cermin involusi OK (0↔4, 1↔3, pivot 2 = C); semua field `theme`/`trans`/
   `note`/`title`/`source`/`modelNote` terisi ID/EN/AR (`trans.ar` kosong
   mengikuti preseden); 5/5 nilai `ar` byte-identik dengan Tanzil (sesudah
   lepas basmalah 34:1 dan penanda rubʿ 34:10); RLM (U+200F) hadir 2 kali
   di `title.ar` mengikuti preseden QS 44.
6. **Verifikasi salinan dossier: LOLOS.** Blok §7 di-diff programatik terhadap
   `hidden_files/model_qs34_block.js` (hasil render `models_qs34.py`) —
   **identik byte-per-byte**; kelima nilai `ar` di dalam dossier juga
   dibandingkan langsung dengan berkas Tanzil — **5/5 byte-identik**.

### Daftar periksa koordinator (sebelum/sesudah apply)

- [ ] Backup pra-edit artefak (preseden gelombang 78–80 dan QS 44).
- [ ] Apply lewat `artifact.edit` (bukan edit berkas langsung); `node --check`
      pada blok `<script>` utuh sesudah edit.
- [ ] Harness: 85 model (atau N+1 bila QS 77 sudah masuk — lihat peringatan
      §6); `saba` di `RING_MODELS` + `MODEL_NAMES` + `RING_FOR_SURAH[34]`;
      tombol + kunci `btnSaba` di ketiga dict; tiling QS 34 = 1–54; cermin
      involusi; `pivotIndex` 2; hitungan `<b>85</b>` (atau N+1); tidak ada
      sisa “84 model”; tabel validasi 85 baris (atau N+1).
- [ ] Render check: model `saba` me-render 5 baris / 1 pivot; model lama
      (khususnya `dukhan`/`buruj` tetangga) tetap identik dengan backup.
- [ ] Catat hasil apply + nomor backup di dossier ini atau di berkas gelombang.

## 9. Sumber

- AyahGuide, “Surah Saba: Reflection & Tadabbur”,
  https://ayahguide.com/surahs/saba (dibaca langsung 2026-12-01;
  diterbitkan 2026-03-18, diperbarui 2026-09-02).
- Tanzil Project, *Tanzil Quran Text (Uthmani, Version 1.1)* — berkas lokal
  `hidden_files/tanzil/quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`).
- Bimas Islam Kemenag, *Al-Qur'an dan Terjemahannya: Edisi Penyempurnaan 2019* —
  https://bimasislam.kemenag.go.id/al-quran/saba (dibaca langsung 2026-12-01).
- Saheeh International (EN) — https://api.alquran.cloud/v1/surah/34/en.sahih
  (dibaca langsung 2026-12-01).
- Farrin, Raymond, *Structure and Quranic Interpretation* (2014) — PDF pengguna,
  `workspace/user/files/Structure_and_Quranic_Interpretation-A_Study_of_Symmetry_and_Coherence_in_Islams_Holy_Text.pdf`
  (teks lengkap diekstrak dengan `pdftotext`; 0 kemunculan “Saba”; Appendix A
  hlm. PDF ~2549–3312 hanya memuat QS 2, 3, 13, 50, 51, 52, 53, 56).
- Pencarian web Heavenly Order QS 34 (2026-12-01): tidak ada artikel HO
  tentang Saba'; satu-satunya halaman struktur QS 34 yang muncul adalah
  Quran Architecture (`quranarchitecture.com/en/structures/saba/`) — situs
  lain, struktur bertahap bukan cincin (QS34-D6).
- Pendahulu: `hidden_files/dossier-geometri-model-lain-2.md` §2.8 (QS 34,
  status (a)); `hidden_files/juz-29-qs44.md` + `hidden_files/models_qs44.py`
  (preseden format model dan naskah edit).
- Standar: `standar-korpus.md` §1–§2 (Tanzil; Kemenag 2019 + Saheeh), §9/§9A
  (ambang validasi; AyahGuide anonim = DRAF), §10 butir 3 (edisi Saheeh DRAF).
- Format model: `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html`
  (entri `dukhan`, baris 2687; hitungan 84 model) — hanya dibaca
  sebagai referensi format; tidak diedit.
