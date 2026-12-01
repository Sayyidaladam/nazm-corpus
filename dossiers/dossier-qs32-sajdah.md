# Dossier — QS 32 As-Sajdah (30 ayat): model cincin AyahGuide, masuk prototipe sebagai DRAF

**Tanggal:** 2026-12-01. **Status: SELESAI — siap masuk prototipe sebagai DRAF.**
**Prototipe TIDAK diedit di sini** — `artifact.edit` tidak tersedia di tingkat
subagent ini (namespace `artifact` yang ter-load hanya menyediakan
`restore`/`share`/`unshare`); naskah edit lengkap ada di §6 untuk koordinator.
**Data model (sumber kebenaran):** `hidden_files/models_qs32.py` (field `ar` diisi
programatik dari Tanzil; blok JS hasil render: `hidden_files/model_qs32_block.js`).

## 0. Ringkasan putusan

| Butir | Isi |
|---|---|
| Surah | QS 32 As-Sajdah — 30 ayat, Juz 21, Makkiyah, pembuka Alif-Lām-Mīm |
| Skema | A 1–3 / B 4–6 / C 7–9 / D 10–14 / **E 15–17 (pusat)** / D′ 18–22 / C′ 23 / B′ 24–27 / A′ 28–30 |
| Titik balik | Ay. 15 (ayat sajdah) — engsel menurut bagian “The Turning Point” |
| Sumber | AyahGuide, “Surah As-Sajdah: Reflection & Tadabbur”, `ayahguide.com/surahs/as-sajda` |
| Status | **DRAF** — sumber tadabbur anonim, bukan otoritas ilmiah; jangan naikkan ke TERVALIDASI |
| Pendahulu | Survei `dossier-geometri-model-lain-2.md` §2.3 (status (a)); diverifikasi ulang dari primer sesi ini (2026-12-01) |

## 1. Sumber primer yang dibaca langsung (verifikasi ulang 2026-12-01)

**AyahGuide, “Surah As-Sajdah: Reflection & Tadabbur”** — `https://www.ayahguide.com/surahs/as-sajda`,
dibaca langsung via `browser.open`, perayapan 2026-12-01 18:29 UTC, 403 baris.

Kepala halaman (baris 2–3):

> “This is a tadabbur — a contemplative reflection. It is not a fatwā.”

**Tidak ada nama penulis di halaman.** Ini basis yang sama dengan skema AyahGuide
QS 91, 61, 69, 85 (varian), 68 (varian), 44 — semuanya DRAF di prototipe.

Bagian **“The Ring”** (baris 249–262), verbatim sama persis dengan dossier
survei (`dossier-geometri-model-lain-2.md` §2.3):

- **A — The Book's divine origin** (1–3)
- **B — Cosmic creation** (4–6)
- **C — Human creation** (7–9)
- **D — Denial and reckoning** (10–14)
- **E — THE NIGHT WORSHIPPERS** (15–17)
- **D′ — Separation and warning** (18–22)
- **C′ — Musa and the precedent** (23)
- **B′ — Patient leaders and historical signs** (24–27)
- **A′ — The challenge and the waiting** (28–30)
- “The center — ayahs 15–17 — is the portrait of the night worshippers.”
- “The correspondence between C and C' deserves attention. In C (ayahs 7–9),
  Allah creates the human being and gives him the Book of his own body —
  hearing, sight, understanding. In C' (ayah 23), Allah gives Musa the Book
  of revelation. The external Book mirrors the internal one.”

Bagian **“The Turning Point”** (baris 267–275):

> “Ayah 15 — the sajdah verse — is the hinge. Everything before it moves
> downward: from the throne through creation to denial to the shame of the
> guilty bowing their heads. Everything after it moves outward: from the
> hidden reward to the separation of peoples to the historical precedent to
> the open future.”

Judul-judul **“Walking Through the Surah”** mengonfirmasi tiap batas secara
independen dari bagian ring:

| Judul | Rentang | Segmen |
|---|---|---|
| The Declaration | 1–3 | A |
| The Cosmic Creation | 4–6 | B |
| The Human Creation | 7–9 | C |
| The Denial (10–11) + The Scene of Reckoning (12–14) | 10–14 | D |
| The Night Worshippers | 15–17 | E (pusat) |
| The Separation | 18–22 | D′ |
| Musa and the Precedent | 23 | C′ |
| Patient Leaders (24) + The Day of Decision and the Ruined Generations (25–27) | 24–27 | B′ |
| The Challenge and the Closing | 28–30 | A′ |

Cakupan penuh 1–30, tanpa ayat hilang dan tanpa tumpang tindih. Peta empat
ruangan di awal halaman (baris 17–20: penciptaan 1–9; pengingkaran 10–14;
ahli sujud 15–22; saksi sejarah 23–30) dan peta rinci (baris 22–29) konsisten
dengan pembagian yang sama.

Konteks tambahan dari halaman (bukan bukti cincin): surah dibaca Nabi ﷺ
bersama Al-Mulk setiap malam Jumat; ay. 15 adalah satu dari empat belas ayat
sujud; frasa *wa nafakha fīhi min rūḥih* (ay. 9) hanya muncul sekali lagi di
QS 38:72 (bagian “The Cool Connection”).

## 2. Verifikasi tiap rentang terhadap teks Tanzil v1.1 (programatik)

Berkas: `hidden_files/tanzil/quran-uthmani-txt2.txt`.
SHA-256 berkas: `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`
— **sama dengan hash yang tercatat di dossier QS 50 dan QS 44** (berkas tidak berubah).
QS 32 = **30 ayat** (terkonfirmasi programatik). Cakupan segmen: 1–30 lengkap,
tanpa celah dan tanpa tumpang tindih (dicek programatik).

Pembuka tiap segmen cocok dengan klaim skema:

| Segmen | Rentang | Ayat pembuka (Tanzil) | Ayat penutup |
|---|---|---|---|
| A | 1–3 | 32:1 *Alif-Lām-Mīm* (sesudah basmalah berkas) | 32:3 *laʿallahum yahtadūn* |
| B | 4–6 | 32:4 *Allāh alladhī khalaqa al-samāwāt wa-l-arḍ* | 32:6 *al-ʿAzīz al-Raḥīm* |
| C | 7–9 | 32:7 *alladhī aḥsana kulla shayʾin khalaqah* | 32:9 *qalīlan mā tashkurūn* |
| D | 10–14 | 32:10 *wa-qālū aʾidhā ḍalalnā fī al-arḍ* | 32:14 *ʿadhāb al-khuld* |
| E (pusat) | 15–17 | 32:15 *innamā yuʾminu bi-āyātinā* (ayat sajdah, ۩) | 32:17 *qurrat aʿyun* |
| D′ | 18–22 | 32:18 *a-fa-man kāna muʾminan ka-man kāna fāsiqan* | 32:22 *inna min al-mujrimīn muntaqimūn* |
| C′ | 23 | 32:23 *wa-laqad ātaynā Mūsā al-kitāb* | 32:23 (satu ayat) |
| B′ | 24–27 | 32:24 *wa-jaʿalnā minhum aʾimmatan yahdūn* | 32:27 *a-fa-lā yubṣirūn* |
| A′ | 28–30 | 32:28 *wa-yaqūlūn matā hādhā al-fatḥ* | 32:30 *innahum muntaẓirūn* |

### 2.1 Catatan encoding (penting untuk koordinator)

- **32:1 — basmalah berkas dilepas.** Baris Tanzil 32:1 berbunyi
  `بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ الٓمٓ` (basmalah sebagai prefiks baris,
  format baku Tanzil txt2 untuk tiap surah kecuali 1 dan 9). Nilai `ar` segmen A
  adalah `الٓمٓ` saja — preseden Seksi I / gelombang 78–80 dan QS 44
  (“basmalah dihilangkan untuk ay. 1”).
- **32:11 — penanda rubʿ ۞ TIDAK dilepas** karena bukan pembuka segmen
  (berada di dalam D, 10–14); nilai `ar` hanya memakai ayat pertama tiap
  segmen, jadi penanda itu tidak muncul di blok model.
- **32:15 — tanda sajdah ۩ dipertahankan.** Tanda itu adalah bagian dari
  baris Tanzil ay. 15 (akhir ayat) dan nilai `ar` segmen E adalah teks ayat
  penuh — byte-identik, tanpa penghapusan.
- **32:19 — bukan anomali.** Tampilan awal perintah `grep` sempat menunjukkan
  `��` sebelum `َنَّٰتُ`; dicek programatik (Python, `repr` + kode poin):
  tidak ada U+FFFD di baris itu; ayat diawali U+0623 U+064E … (“أَمَّا”) —
  murni artefak tampilan terminal. Ay. 19 bukan pembuka segmen, jadi tidak
  berdampak apa pun pada blok model.
- **Teks `ar` tiap segmen = ayat pertama segmen, byte-identik dengan Tanzil
  (sesudah pelepasan basmalah 32:1 di atas).** Kesembilan nilai `ar` diisi
  programatik oleh `models_qs32.py: first_ayah()` dan lolos perbandingan
  byte-per-byte terhadap berkas (lihat §8). Jangan ketik ulang tangan.

### 2.2 Jangkar leksikal pasangan cermin — terverifikasi programatik dari teks

Semua pengecekan fragmen di bawah ini **OK** terhadap berkas Tanzil
(substring persis, encoding Tanzil) — 22/22 lolos (`models_qs32.py`):

| Jangkar | Ayat | Teks (Tanzil) | Pasangan |
|---|---|---|---|
| *kh-l-q* (AyahGuide menunjuk langsung: “saturates the first nine ayahs”) | 4, 7, 10 | 4: *khalaqa* · 7: *khalaqahū* + *khalqa* · 10: *khalqin jadīd* | B–C–D |
| *l-q-y* (pertemuan; AyahGuide: “threads through the surah's argument”) | 10 ↔ 14 ↔ 23 | 10: *bi-liqāʾi rabbihim* · 14: *liqāʾa yawmikum* · 23: *li-qāʾihī* | D ↔ C′ |
| *dh-k-r* (peringatan; AyahGuide: tiga respons) | 4 ↔ 15 ↔ 22 | 4: *a-fa-lā tatadhakkarūn* · 15: *dhukkirū* · 22: *dhukkira* | B ↔ E ↔ D′ |
| *al-kitāb* | 2 ↔ 23 | 2: *tanzīl al-kitāb* · 23: *ātaynā Mūsā al-kitāb* | A ↔ C′ |
| pendengaran/penglihatan | 9 ↔ 12 | 9: *al-samʿa wa-l-abṣār* · 12: *abṣarnā wa-samiʿnā* | C ↔ D |
| *dhūq* (“rasakanlah”, tiga kali) | 14 ↔ 20 ↔ 21 | 14: *dhūqū* · 20: *dhūqū ʿadhāb al-nār* · 21: *la-nudhīqannahum* | D ↔ D′ |
| *lā rayba* ↔ *intaẓir* | 2 ↔ 30 | 2: *lā rayba fīh* · 30: *wa-ntaẓir … muntaẓirūn* | A ↔ A′ |
| *ṣabr* (sabar, syarat pemimpin) | 24 | *lammā ṣabarū* | dalam B′ |
| air ke bumi tandus | 27 | *nasūq al-māʾa ilā al-arḍ al-juruz* | dalam B′ (gema penciptaan B) |
| tanda sajdah ۩ | 15 | akhir ay. 15 | E (pusat) |

Koreksi atas draf awal tim ini (dicatat jujur): draf pertama mencantumkan
jangkar *kh-l-q* pada ay. 8 — **salah**: ay. 8 (*thumma jaʿala naslahū min
sulālatin min māʾin mahīn*) tidak mengandung akar kh-l-q sama sekali.
Jangkar yang benar adalah 4, 7, 10 (skrip menolak ay. 8, lalu diperbaiki;
catatan di `note` segmen B sudah dikoreksi ke “ay. 4, 7, 10”). AyahGuide
sendiri hanya menunjuk *khalaqa* (ay. 4), *khalq* (ay. 7), dan *khalaqa*
lagi — tanpa menyebut ay. 8.

## 3. Terjemahan per segmen — status DRAF

Teks lengkap ID + EN tiap segmen ada di field `trans` blok model (§7) —
disalin dari sumber di bawah ini, ayat demi ayat, dan **masih DRAF**
(belum diverifikasi ke cetakan; lihat §5 butir QS32-D1/D2).

- **Indonesia — Kemenag 2019 (Edisi Penyempurnaan, LPMQ):** dibaca langsung
  dari Bimas Islam Kemenag, `bimasislam.kemenag.go.id/al-quran/as-sajdah`,
  2026-12-01, seluruh 30 ayat. **Teks Arab Bimas TIDAK dipakai** (ortografi
  imla'i yang disederhanakan, bukan rasm Uthmani Tanzil — preseden dossier QS 50).
  Sisipan dalam kurung pada Bimas adalah tafsir, bukan terjemahan harfiah
  (standar §4) — dipertahankan apa adanya di field `trans` karena itulah bunyi
  Bimas: “(orang kafir)” (ay. 3), “(Nabi Muhammad)” (ay. 3, 23),
  “(Lailatulqadar)” tidak ada di surah ini; contoh di QS 32: “(air mani)”
  (ay. 8), “(ciptaan)-Nya” dan “(tubuh)-nya” (ay. 9), “(hancur)” (ay. 10),
  “(tugas)” dan “(mencabut nyawa)” (ay. 11), “(ke dunia)” (ay. 12),
  “(di dunia)” (ay. 21), “(kaum kafir Makkah)” (ay. 26),
  “(awan yang mengandung)” (ay. 27), “(juga)” (ay. 30). Perhatian: Bimas
  menerjemahkan *al-fatḥ* (ay. 28–29) sebagai “kemenangan” — dipertahankan
  verbatim; jangan diganti “pembukaan/keputusan” tanpa rujukan.
- **Inggris — Saheeh International:** dibaca langsung dari
  `api.alquran.cloud/v1/surah/32/en.sahih`, 2026-12-01, seluruh 30 ayat
  (edition.identifier `en.sahih`, name “Saheeh International”). Ini agregator
  API, bukan situs resmi penerbit — edisi Saheeh tetap DRAF menurut standar
  §10 butir 3 sampai verifikasi edisi selesai. Catatan: API menandai ay. 15
  `sajda: {obligatory: true}` — menguatkan penandaan ayat sajdah sebagai
  poros (bukan bukti cincin).
- **Terjemahan Arab (`trans.ar`): kosong** (`""`) mengikuti preseden semua
  model prototipe (mis. `burujAyahGuide`, `dukhan`); yang trilingual adalah
  `theme` / `note` / `title` / `source` / `modelNote` (ID/EN/AR).

## 4. Mengapa TETAP DRAF (bukan TERVALIDASI)

1. Halaman AyahGuide menyatakan sendiri: *“This is a tadabbur — a contemplative
   reflection. It is not a fatwā.”* **Tidak ada nama penulis di halaman.**
   Ini basis yang sama persis dengan skema AyahGuide QS 91, 61, 69, 85
   (varian), 68 (varian), 44 — yang dalam dossier semuanya berstatus (a), yaitu
   masuk prototipe sebagai DRAF, bukan TERVALIDASI. Menaikkan QS 32 ke
   TERVALIDASI atas dasar yang sama akan melanggar preseden lab sendiri.
2. **Tidak ada pembanding akademik independen untuk skema ini:**
   Farrin 2014 Appendix A (dibaca langsung dari PDF pengguna, 179 hlm.)
   tidak memuat QS 32 — dicek programatik: 13 ringkasan bab, QS 32 tidak ada,
   dan kata “Sajdah” tidak muncul sama sekali di seluruh buku. Belum ditemukan
   pembahasan Cuypers atas QS 32 (artikel AnIsl 33/34/35/37 yang dibaca
   mencakup QS 81–104 dan 85–90; *A Qur'anic Apocalypse* membahas QS 81–114).
   Bila kelak ditemukan sumber akademik atas QS 32, status dapat ditinjau
   ulang — bukan sekarang.
3. Jangkar leksikal yang kuat (khususnya *l-q-y* 10↔14↔23 dan *dhūqū*
   14↔20↔21, keduanya persis secara leksikal) mendukung *koherensi internal*
   skema, bukan otoritas sumbernya. Keduanya dicatat sebagai jangkar, bukan
   sebagai alasan naik status.
4. Asimetri C′ (1 ayat vs 3 ayat pada C) adalah kelemahan struktural yang
   diakui halaman itu sendiri — dicatat, bukan disembunyikan (lihat §5
   dan `note` segmen C′).

## 5. Butir terbuka (bernombor, untuk validasi manusia)

| Butir | Isi | Status |
|---|---|---|
| QS32-D1 | Terjemahan ID 9 segmen (Kemenag 2019 via Bimas) belum dicek ke PDF/cetakan resmi 2019. | Terbuka — cek akhir ke cetakan |
| QS32-D2 | Terjemahan EN 9 segmen (Saheeh International via alquran.cloud) belum dicek ke cetakan; edisi Saheeh masih DRAF (§10 butir 3). | Terbuka — cek edisi + cetakan |
| QS32-D3 | Tidak ada pembanding akademik independen (lihat §4 butir 2). Bila ditemukan (Farrin/Cuypers/SRA/tesis), status dapat ditinjau ulang. | Terbuka — pantau |
| QS32-D4 | Heavenly Order memberi cincin A–F/F′–A′ atas surah yang sama (rentang hanya di gambar) — konvergen, bukan konflik. Rentang HO **tidak** diverifikasi ulang dari primer HO putaran ini (pencarian web tidak menemukan halaman HO QS 32; gambar tidak dibaca) dan **tidak** dimasukkan ke prototipe. | Terbuka — baca primer HO bila diperlukan |
| QS32-D5 | Klaim halaman bahwa ay. 15 adalah “satu dari empat belas ayat sujud” belum diverifikasi hitungannya (jumlah ayat sajdah diperselisihkan antar mazhab: 14/15); API alquran.cloud menandai ay. 15 `sajda obligatory: true`, tetapi itu bukan hitungan independen. Klaim ini tidak memengaruhi skema. | Terbuka — bukan penghalang masuk |

## 6. Naskah edit untuk koordinator (prototipe TIDAK diedit di sini)

Berkas prototipe: `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html`
(84 model; hitungan terakhir Fase 2 Gelombang 1, 2026-12-01).
**Ikuti AGENTS.md ruang prototipe + preseden gelombang 78–80 dan QS 44**
(backup pra-edit, skrip apply bera-assertion, `node --check`, harness
verifikasi, render check). **Jangan ketik ulang nilai `ar` dari dossier ini**
— ambil dari `hidden_files/model_qs32_block.js` (hasil render
`models_qs32.py`) atau regenerasi dengan `python3 models_qs32.py`.

> CATATAN TINGKAT: `artifact.edit` **tidak tersedia** di tingkat subagent ini
> (namespace `artifact` yang ter-load hanya menyediakan `restore`/`share`/
> `unshare`). Karena itu tidak ada edit prototipe yang dilakukan di sini,
> dan berkas `index.html` **tidak** disentuh langsung — sesuai larangan tugas.
> Brief di bawah ini lengkap untuk koordinator/agen induk yang memiliki
> `artifact.edit`.

### 6.1 Entri model `sajdah` — sisipkan di `RING_MODELS`

Blok lengkap ada di §7 (53 baris, `pivotIndex: 4`, 9 segmen, cermin involusi
0↔8, 1↔7, 2↔6, 3↔5, pivot 4 = E tanpa `mirror`). Tanpa `mapStatus` (default
DRAF — preseden gelombang 78–80 dan QS 44). Posisi sisip disarankan sebelum
`buruj: {` mengikuti preseden QS 44; koordinator boleh menyesuaikan —
yang penting kunci `sajdah` ada dan unik (periksa tidak ada kunci `sajdah`
yang sudah ada).

### 6.2 `MODEL_NAMES` — tambah

```js
sajdah:"As-Sajdah (32) — cincin AyahGuide (DRAF)",
```

### 6.3 `RING_FOR_SURAH` — tambah `32:"sajdah"`

Letakkan di kelompok yang sama dengan `44:"dukhan"` dkk. (urutan di dalam
objek tidak fungsional; yang penting kunci 32 ada dan bernilai `"sajdah"`).

### 6.4 Tombol — sisipkan sebelum tombol `buruj`

```html
<button type="button" data-model="sajdah" aria-pressed="false" data-i18n="btnSajdah">As-Sajdah (32) — cincin AyahGuide, pusat 15–17 (DRAF)</button>
```

### 6.5 Kunci i18n `btnSajdah` — tambah ke ketiga dict (ID, EN, AR)

- ID: `btnSajdah: "As-Sajdah (32) — cincin AyahGuide, pusat 15–17 (DRAF)"`
- EN: `btnSajdah: "As-Sajdah (32) — AyahGuide ring, centre 15–17 (DRAFT)"`
- AR: `btnSajdah: "السجدة (32) — حلقة AyahGuide، المركز 15–17 (مسودة)"`

### 6.6 Hitungan 84 → 85 — VERIFIKASI DULU DI PROTOTIPE

Hitungan terakhir yang terkonfirmasi adalah **84 model** (Fase 2 Gelombang 1,
2026-12-01). **Tetapi:** keputusan pengguna 2026-12-01 10:30 PST memasukkan
QS 77 al-Mursalat (dua varian DRAF) dan pendelegasian entrinya sedang berjalan
paralel — entri Gelombang 2 lain bisa mendarat lebih dulu. **Koordinator
WAJIB menghitung jumlah model aktual di prototipe pada saat apply dan
menyesuaikan angka (84→85 hanya bila 84 masih benar); jangan mengubah angka
berdasarkan dossier ini saja.** Jangan ubah kemunculan `84` lain yang bukan
hitungan model (mis. nomor ayat/surah/halaman).

Klausa `stat1` (ID, EN, AR) tidak mengandung angka hitungan, tetapi teks
“terbaru”-nya harus diperbarui — dahulukan klausa baru berikut (tanggal
tetap 2026-12-01) di depan rantai “Sebelumnya: …” yang sudah ada:

- ID: `model cincin — terbaru (2026-12-01): 1 model baru masuk sebagai DRAF — As-Sajdah (32) cincin AyahGuide ABCD/E/D′C′B′A′, pusat E 15–17, titik balik ay. 15 (ayat sajdah); asimetri C′ 1 ayat dicatat. Sebelumnya: …`
- EN: `ring models — newest (2026-12-01): 1 new model entered as DRAFT — As-Sajdah (32), AyahGuide ring ABCD/E/D′C′B′A′, centre E 15–17, turning point v. 15 (sajdah verse); the single-verse C′ asymmetry is recorded. Previously: …`
- AR: `نموذجًا حلقيًا — الأحدث (2026-12-01): دخل نموذج جديد واحد بصفة مسودة — السجدة (32)، حلقة AyahGuide ‏ABCD/E/D′C′B′A′، المركز E ‏15–17، ونقطة التحول الآية 15 (آية السجدة)؛ ولاتناسق C′ بآية واحدة مسجَّل. سابقًا: …`

Tabel validasi ter-generate otomatis dari `RING_MODELS` (preseden gelombang
78–80) — mestinya bertambah satu baris tanpa edit manual; verifikasi di harness.

## 7. Blok model lengkap (siap tempel — hasil render `models_qs32.py`)

> PERINGATAN PENYALINAN: blok di bawah ini di-render programatik dari
> `models_qs32.py` (nilai `ar` dari Tanzil). Bila koordinator menyalin dari
> berkas ini, jalankan verifikasi §8 sesudah apply; bila ada selisih byte
> pada `ar`, ambil ulang dari `hidden_files/model_qs32_block.js` (bukan dari
> ketikan tangan).

```js
<!-- BLOK-MODEL-QS32-AWAL -->
      sajdah: {
        pivotIndex: 4,
        title: { id:"Struktur cermin — As-Sajdah (QS 32), AyahGuide: ABCD/E/D′C′B′A′ — pusat E 15–17, ayat sajdah 15 (DRAF)", en:"Mirror structure — As-Sajdah (QS 32), AyahGuide: ABCD/E/D′C′B′A′ — centre E 15–17, sajdah verse 15 (DRAFT)", ar:"البنية المرآتية — السجدة (32)، AyahGuide: ‏ABCD/E/D′C′B′A′ — المركز E ‏15–17، آية السجدة 15 (مسودة)" },
        source: { id:"AyahGuide, «Surah As-Sajdah: Reflection & Tadabbur», ayahguide.com/surahs/as-sajda — dibaca langsung 2026-12-01 (perayapan 18:29 UTC): bagian «The Ring» verbatim + bagian «The Turning Point» (engsel ay. 15) + judul-judul «Walking Through the Surah» mengonfirmasi tiap batas; halaman menyatakan «This is a tadabbur — a contemplative reflection. It is not a fatwā.»; tanpa nama penulis; status DRAF", en:"AyahGuide, 'Surah As-Sajdah: Reflection & Tadabbur', ayahguide.com/surahs/as-sajda — read directly 2026-12-01 (crawl 18:29 UTC): the 'Ring' section verbatim + the 'Turning Point' section (hinge v. 15) + the 'Walking Through the Surah' headings confirm each boundary; the page states: 'This is a tadabbur — a contemplative reflection. It is not a fatwā.'; no author name; DRAFT status", ar:"AyahGuide، «Surah As-Sajdah: Reflection & Tadabbur»، ayahguide.com/surahs/as-sajda — مقروء مباشرة 2026-12-01 (الزحف 18:29 UTC): قسم «The Ring» حرفيًا + قسم «The Turning Point» (المفصل الآية 15) + عناوين «Walking Through the Surah» تؤكد كل حد؛ والصفحة تصرح: «This is a tadabbur — a contemplative reflection. It is not a fatwā.»؛ وبلا اسم كاتب؛ والحالة مسودة" },
        modelNote: { id:"MASUK PROTOTIPE sebagai DRAF — skema dari survei dossier-geometri-model-lain-2.md §2.3, kini diverifikasi ulang dari primer 2026-12-01. Skema: A 1–3 / B 4–6 / C 7–9 / D 10–14 / E 15–17 (PUSAT) / D′ 18–22 / C′ 23 / B′ 24–27 / A′ 28–30; titik balik ay. 15 (ayat sajdah). CATATAN KEJUJURAN: (1) satu-satunya sumber adalah AyahGuide — tadabbur kontemplatif anonim, bukan otoritas ilmiah; tidak ada pembanding akademik independen untuk skema ini (Appendix A Farrin 2014 tidak memuat QS 32 — dicek langsung dari PDF buku, 13 ringkasan bab, QS 32 tidak ada; “Sajdah” tidak muncul sama sekali di buku itu; belum ditemukan pembahasan Cuypers atas QS 32) — karena itu status tetap DRAF dan TIDAK naik ke TERVALIDASI; (2) asimetri C′ hanya 1 ayat (23) diakui halaman itu sendiri (“A single ayah pivots the entire surah…”) dan dicatat apa adanya; (3) Heavenly Order memberi cincin A–F/F′–A′ atas surah yang sama (rentang hanya di gambar) — konvergen pada struktur, bukan konflik; rentang HO TIDAK diverifikasi ulang dari primer HO putaran ini dan TIDAK dimasukkan ke prototipe; (4) jangkar leksikal terverifikasi dari teks Tanzil v1.1, bukan dari klaim halaman saja; (5) terjemahan ID/EN tiap segmen masih DRAF — dibaca dari Bimas Islam Kemenag (domain resmi) dan API alquran.cloud (en.sahih), belum dicek ke cetakan. Peringatan Sinai (2017) atas metode cincin tetap berlaku.", en:"ENTERS THE PROTOTYPE as DRAFT — scheme from the survey dossier-geometri-model-lain-2.md §2.3, now re-verified from the primary source 2026-12-01. Scheme: A 1–3 / B 4–6 / C 7–9 / D 10–14 / E 15–17 (CENTRE) / D′ 18–22 / C′ 23 / B′ 24–27 / A′ 28–30; turning point v. 15 (sajdah verse). HONESTY NOTE: (1) the sole source is AyahGuide — anonymous contemplative tadabbur, not a scholarly authority; there is no independent academic corroboration for this scheme (Farrin 2014 Appendix A has no QS 32 — checked directly from the book PDF, 13 chapter summaries, QS 32 absent; “Sajdah” does not occur in the book at all; no Cuypers treatment of QS 32 has been found) — hence the status stays DRAFT and does NOT rise to VALIDATED; (2) the C′ asymmetry of a single verse (23) is acknowledged by the page itself (“A single ayah pivots the entire surah…”) and is recorded as it is; (3) Heavenly Order gives an A–F/F′–A′ ring for the same surah (ranges only in the image) — convergent on structure, not a conflict; the HO ranges were NOT re-verified from the HO primary this round and are NOT entered into the prototype; (4) the lexical anchors are verified from the Tanzil v1.1 text, not from the page's claim alone; (5) the ID/EN translations of each segment remain DRAFT — read from Bimas Islam Kemenag (official domain) and the alquran.cloud API (en.sahih), not checked against print. Sinai's (2017) warning on the ring method still applies.", ar:"يدخل النموذج مسودةً — المخطط من مسح dossier-geometri-model-lain-2.md §2.3، وقد أُعيد التحقق منه من الأوليات 2026-12-01. والمخطط: A ‏1–3 / B ‏4–6 / C ‏7–9 / D ‏10–14 / E ‏15–17 (المركز) / D′ ‏18–22 / C′ ‏23 / B′ ‏24–27 / A′ ‏28–30؛ ونقطة التحول الآية 15 (آية السجدة). وملاحظة صدق: (1) المصدر الوحيد AyahGuide — تدبر تأملي بلا اسم كاتب، لا سلطة علمية؛ ولا مقارنة أكاديمية مستقلة لهذا المخطط (الملحق A عند فارين 2014 لا يحوي سورة 32 — فُحص مباشرة من ملف الكتاب، 13 ملخصًا، وسورة 32 غائبة؛ ولفظة «Sajdah» لا ترد في الكتاب أصلًا؛ ولم يُعثر على تناول لكويبرس لسورة 32) — ولذا تبقى الحالة مسودة ولا ترتقي إلى موثّقة؛ (2) ولاتناسق C′ بآية واحدة (23) يقر به الصفحة نفسها («A single ayah pivots the entire surah…») وهو مسجَّل كما هو؛ (3) وHeavenly Order يعطي حلقة A–F/F′–A′ للسورة نفسها (المدى في الصورة فقط) — متقارب في البنية لا متعارض؛ ومدى HO لم يُعَد التحقق منه من أوليات HO في هذه الجولة ولم يُدخَل إلى النموذج الأولي؛ (4) والمراسي اللفظية موثّقة من نص تنزيل v1.1، لا من زعم الصفحة وحده؛ (5) وترجمتا ID/EN لكل مقطع ما زالتا مسودة — قُرئتا من Bimas Islam Kemenag (نطاق رسمي) ومن واجهة alquran.cloud ‏(en.sahih)، دون فحص للطبعة المطبوعة. وتحذير سيناي (2017) من منهج الحلقات سارٍ." },
        segments: [
          { pair:"A", lab:"A", ref:"32:1–3", mirror:8,
            theme:{ id:"A: asal ilahi Kitab — turunnya Kitab yang tidak ada keraguan di dalamnya; tuduhan “diada-adakan” dijawab", en:"A: the Book's divine origin — the sending-down of the Book about which there is no doubt; the charge of fabrication answered", ar:"A: الأصل الإلهي للكتاب — تنزيل الكتاب الذي لا ريب فيه؛ والرد على تهمة الافتراء" },
            ar:"الٓمٓ",
            trans:{ id:"“Alif Lām Mīm. Turunnya Al-Qur'an yang tidak ada keraguan di dalamnya berasal dari Tuhan semesta alam. Akan tetapi, mengapa mereka (orang kafir) mengatakan, “Dia (Nabi Muhammad) telah mengada-adakannya.” Sebaliknya, Al-Qur'an itulah kebenaran (yang datang) dari Tuhanmu agar engkau memberi peringatan kepada kaum yang sama sekali belum pernah didatangi seorang pemberi peringatan sebelum engkau. (Demikian ini) agar mereka mendapat petunjuk.” (1–3)", en:"“Alif, Lam, Meem. [This is] the revelation of the Book about which there is no doubt from the Lord of the worlds. Or do they say, \"He invented it\"? Rather, it is the truth from your Lord, [O Muhammad], that you may warn a people to whom no warner has come before you [so] perhaps they will be guided.” (1–3)", ar:"" },
            note:{ id:"Sisi A skema AyahGuide: huruf muqaṭṭaʿah Alif-Lām-Mīm (ay. 1) + deklarasi turunnya Kitab “tidak ada keraguan di dalamnya” (ay. 2); tuduhan “diada-adakan” (ay. 3) dijawab oleh seluruh isi surah. Bingkai A↔A′: kepastian “lā rayba” (ay. 2) ↔ perintah “tunggulah” (ay. 30) — yakin dan menunggu adalah dua disiplin yang sama.", en:"Side A of the AyahGuide scheme: the muqaṭṭaʿah letters Alif-Lām-Mīm (v. 1) + the declaration of the Book's sending-down “about which there is no doubt” (v. 2); the charge “he invented it” (v. 3) is answered by the whole surah. The A↔A′ frame: the certainty of “lā rayba” (v. 2) ↔ the command “wait” (v. 30) — conviction and waiting are the same discipline.", ar:"طرف A في مخطط AyahGuide: الحروف المقطعة ألف لام ميم (الآية 1) + إعلان تنزيل الكتاب «لا ريب فيه» (الآية 2)؛ وتهمة «افتراه» (الآية 3) يجيب عنها كل السورة. والإطار A↔A′: يقين «لا ريب» (الآية 2) ↔ الأمر «وانتظر» (الآية 30) — اليقين والانتظار انضباط واحد." } },
          { pair:"B", lab:"B", ref:"32:4–6", mirror:7,
            theme:{ id:"B: penciptaan kosmik — langit-bumi dalam enam masa, ‘Arasy, pengaturan segala urusan; Yang Maha Mengetahui gaib dan nyata", en:"B: cosmic creation — the heavens and the earth in six days, the Throne, the management of all affairs; the Knower of the unseen and the witnessed", ar:"B: الخلق الكوني — السماوات والأرض في ستة أيام، والعرش، وتدبير الأمر؛ وعالم الغيب والشهادة" },
            ar:"ٱللَّهُ ٱلَّذِى خَلَقَ ٱلسَّمَٰوَٰتِ وَٱلْأَرْضَ وَمَا بَيْنَهُمَا فِى سِتَّةِ أَيَّامٍ ثُمَّ ٱسْتَوَىٰ عَلَى ٱلْعَرْشِ ۖ مَا لَكُم مِّن دُونِهِۦ مِن وَلِىٍّ وَلَا شَفِيعٍ ۚ أَفَلَا تَتَذَكَّرُونَ",
            trans:{ id:"“Allah adalah Zat yang menciptakan langit dan bumi serta apa yang ada di antara keduanya dalam enam masa, kemudian Dia bersemayam di atas ‘Arasy. Bagimu tidak ada seorang pun pelindung dan pemberi syafaat selain Dia. Maka, apakah kamu tidak memperhatikan? Dia mengatur segala urusan dari langit ke bumi, kemudian (segala urusan) itu naik kepada-Nya pada hari yang kadarnya (lamanya) adalah seribu tahun menurut perhitunganmu. Itu adalah (Tuhan) yang mengetahui yang gaib dan yang nyata, Yang Maha Perkasa lagi Maha Penyayang.” (4–6)", en:"“It is Allah who created the heavens and the earth and whatever is between them in six days; then He established Himself above the Throne. You have not besides Him any protector or any intercessor; so will you not be reminded? He arranges [each] matter from the heaven to the earth; then it will ascend to Him in a Day, the extent of which is a thousand years of those which you count. That is the Knower of the unseen and the witnessed, the Exalted in Might, the Merciful,” (4–6)", ar:"" },
            note:{ id:"Sisi B: bukaan terlebar surah — enam masa, ‘Arasy, urusan yang naik dalam sehari seukuran seribu tahun (ay. 5), ditutup dua sifat: al-ʿAzīz ar-Raḥīm (ay. 6). Akar kh-l-q menjenuhkan sembilan ayat pertama (ay. 4, 7, 10 — lihat jangkar dossier §2.2). Cerminnya B′ (24–27): dari penciptaan kosmik ke tanda-tanda sejarah — pemimpin yang sabar, umat-umat yang dibinasakan, dan air yang digiring ke bumi tandus sehingga menumbuhkan tanaman — kebangkitan yang terlihat di ladang setiap musim.", en:"Side B: the surah's widest aperture — six days, the Throne, affairs ascending in a day of a thousand years (v. 5), closed by two attributes: al-ʿAzīz ar-Raḥīm (v. 6). The root kh-l-q saturates the first nine verses (vv. 4, 7, 10 — see the anchors in dossier §2.2). Its mirror B′ (24–27): from cosmic creation to historical signs — patient leaders, destroyed generations, and water driven to barren land so crops grow — resurrection visible in the fields every season.", ar:"طرف B: أوسع فتحة في السورة — ستة أيام، والعرش، وتصعد الأمور في يوم مقداره ألف سنة (الآية 5)، ويُختم بصفتين: العزيز الرحيم (الآية 6). وجذر خ-ل-ق يشبع الآيات التسع الأولى (الآيات 4، 7، 10 — انظر المراسي في §2.2 من الملف). ومرآته B′ ‏(24–27): من الخلق الكوني إلى العلامات التاريخية — قادة صابرون، وأمم مُهلَكة، وماء يُساق إلى الأرض الجرز فينبت زرعًا — والبعث يُرى في الحقول كل موسم." } },
          { pair:"C", lab:"C", ref:"32:7–9", mirror:6,
            theme:{ id:"C: penciptaan manusia — dari tanah, sari pati air yang hina, ditiupkan roh; pendengaran, penglihatan, hati — “sedikit sekali kamu bersyukur”", en:"C: human creation — from clay, the extract of a despised liquid, the breathing of the spirit; hearing, sight, hearts — “little are you grateful”", ar:"C: خلق الإنسان — من طين، ومن سلالة ماء مهين، ونفخ الروح؛ والسمع والأبصار والأفئدة — «قليلًا ما تشكرون»" },
            ar:"ٱلَّذِىٓ أَحْسَنَ كُلَّ شَىْءٍ خَلَقَهُۥ ۖ وَبَدَأَ خَلْقَ ٱلْإِنسَٰنِ مِن طِينٍ",
            trans:{ id:"“(Dia juga) yang memperindah segala sesuatu yang Dia ciptakan dan memulai penciptaan manusia dari tanah. Kemudian, Dia menjadikan keturunannya dari sari pati air yang hina (air mani). Kemudian, Dia menyempurnakannya dan meniupkan roh (ciptaan)-Nya ke dalam (tubuh)-nya. Dia menjadikan pendengaran, penglihatan, dan hati nurani untukmu. Sedikit sekali kamu bersyukur.” (7–9)", en:"“Who perfected everything which He created and began the creation of man from clay. Then He made his posterity out of the extract of a liquid disdained. Then He proportioned him and breathed into him from His [created] soul and made for you hearing and vision and hearts; little are you grateful.” (7–9)", ar:"" },
            note:{ id:"Sisi C: runtuhnya kosmik ke intim — dari takhta ke tubuh: tanah (ay. 7), air yang hina (ay. 8), lalu puncak ay. 9: disempurnakan, ditiupkan roh-Nya, diberi pendengaran, penglihatan, dan hati. AyahGuide: “In C, Allah creates the human being and gives him the Book of his own body — hearing, sight, understanding. In C′ (v. 23), Allah gives Musa the Book of revelation. The external Book mirrors the internal one.” Jangkar pendengaran/penglihatan: ay. 9 ↔ ay. 12 — para pendosa berkata “kami telah melihat dan mendengar” dengan indra yang diberikan ay. 9, di tempat yang sudah tidak berguna.", en:"Side C: the collapse from cosmic to intimate — from the throne to the body: clay (v. 7), despised water (v. 8), then the summit of v. 9: proportioned, breathed into with His spirit, given hearing, sight, and hearts. AyahGuide: “In C, Allah creates the human being and gives him the Book of his own body — hearing, sight, understanding. In C′ (v. 23), Allah gives Musa the Book of revelation. The external Book mirrors the internal one.” The hearing/sight anchor: v. 9 ↔ v. 12 — the guilty say “we have seen and heard” with the senses given in v. 9, where it no longer helps.", ar:"طرف C: الانهيار من الكوني إلى الحميمي — من العرش إلى الجسد: طين (الآية 7)، وماء مهين (الآية 8)، ثم قمة الآية 9: سوَّاه ونفخ فيه من روحه، وجعل السمع والأبصار والأفئدة. ويقول AyahGuide: «In C, Allah creates the human being and gives him the Book of his own body — hearing, sight, understanding. In C′ (v. 23), Allah gives Musa the Book of revelation. The external Book mirrors the internal one.» ومرساة السمع والبصر: الآية 9 ↔ الآية 12 — المجرمون يقولون «أبصرنا وسمعنا» بالحواس الموهوبة في الآية 9، حيث لا تنفع." } },
          { pair:"D", lab:"D", ref:"32:10–14", mirror:5,
            theme:{ id:"D: pengingkaran dan hisab — “apabila kami telah lenyap di dalam tanah?”; malaikat maut; kepala tertunduk; “rasakanlah, karena kamu melalaikan pertemuan”", en:"D: denial and reckoning — “when we are lost within the earth?”; the angel of death; heads hung low; “taste, because you forgot the meeting”", ar:"D: الإنكار والحساب — «أإذا ضللنا في الأرض؟»؛ وملك الموت؛ ورؤوس منكَّسة؛ و«ذوقوا بما نسيتم اللقاء»" },
            ar:"وَقَالُوٓا۟ أَءِذَا ضَلَلْنَا فِى ٱلْأَرْضِ أَءِنَّا لَفِى خَلْقٍ جَدِيدٍۭ ۚ بَلْ هُم بِلِقَآءِ رَبِّهِمْ كَٰفِرُونَ",
            trans:{ id:"“Mereka berkata, “Apakah apabila kami telah lenyap (hancur) di dalam tanah, kami akan (kembali) dalam ciptaan yang baru?” Bahkan (bukan hanya itu), mereka pun mengingkari pertemuan dengan Tuhannya. Katakanlah, “Malaikat maut yang diserahi (tugas) untuk (mencabut nyawa)-mu akan mematikanmu, kemudian kepada Tuhanmulah kamu akan dikembalikan.” Sekiranya kamu melihat orang-orang yang berdosa itu menundukkan kepalanya di hadapan Tuhannya, (kamu akan melihat sesuatu yang sangat luar biasa dan mereka berkata,) “Ya Tuhan kami, kami telah melihat (hari Kiamat yang kami ingkari) dan mendengar (dari-Mu kebenaran ucapan rasul-rasul-Mu). Maka, kembalikanlah kami (ke dunia), niscaya kami akan beramal saleh. Sesungguhnya kami (sekarang) adalah orang-orang yang yakin (akan adanya hari Kiamat).” Seandainya Kami menghendaki, niscaya Kami menganugerahkan kepada setiap jiwa petunjuk (bagi)-nya, tetapi telah berlaku ketetapan dari-Ku (bahwa) sungguh Aku pasti akan memenuhi (neraka) Jahanam dengan jin dan manusia bersama-sama. Rasakanlah olehmu (azab ini) karena kamu melalaikan pertemuan dengan harimu ini (hari Kiamat). Sesungguhnya Kami pun melalaikanmu. Rasakanlah azab yang kekal karena apa yang selalu kamu kerjakan!” (10–14)", en:"“And they say, \"When we are lost within the earth, will we indeed be [recreated] in a new creation?\" Rather, they are, in [the matter of] the meeting with their Lord, disbelievers. Say, \"The angel of death will take you who has been entrusted with you. Then to your Lord you will be returned.\" If you could but see when the criminals are hanging their heads before their Lord, [saying], \"Our Lord, we have seen and heard, so return us [to the world]; we will work righteousness. Indeed, we are [now] certain.\" And if We had willed, We could have given every soul its guidance, but the word from Me will come into effect [that] \"I will surely fill Hell with jinn and people all together.\" So taste [punishment] because you forgot the meeting of this, your Day; indeed, We have [accordingly] forgotten you. And taste the punishment of eternity for what you used to do.” (10–14)", ar:"" },
            note:{ id:"Sisi D: suara pengingkar (ay. 10–11: lenyap di tanah, malaikat maut), lalu adegan hisab (ay. 12: kepala tertunduk, “kembalikanlah kami”), ketetapan ilahi (ay. 13: Jahanam dipenuhi jin dan manusia), dan penutup ay. 14: “rasakanlah karena kamu melalaikan pertemuan dengan harimu ini”. Akar l-q-y (pertemuan) mengikat ay. 10 ↔ ay. 14 ↔ ay. 23 (lihat dossier §2.2). Cerminnya D′ (18–22): pemisahan mukmin/fasik, dua tempat kembali, azab yang dekat sebelum azab yang lebih besar, dan pendusta yang berpaling setelah diperingatkan — kata “rasakanlah” (dhūqū) bergema dari ay. 14 ke ay. 20.", en:"Side D: the deniers' voice (vv. 10–11: lost in the earth, the angel of death), then the reckoning scene (v. 12: heads hung low, “return us”), the divine decree (v. 13: Hell filled with jinn and people), and the close of v. 14: “taste, because you forgot the meeting of this Day”. The root l-q-y (meeting) binds v. 10 ↔ v. 14 ↔ v. 23 (see dossier §2.2). Its mirror D′ (18–22): the separation of believer and defiantly disobedient, two abodes, the nearer punishment before the greater, and the one who turns away after being reminded — the word “taste” (dhūqū) echoes from v. 14 to v. 20.", ar:"طرف D: صوت المنكرين (الآيتان 10–11: الضلال في الأرض، وملك الموت)، ثم مشهد الحساب (الآية 12: رؤوس منكَّسة، «ارجعنا»)، والقضاء الإلهي (الآية 13: ملء جهنم من الجنة والناس)، وخاتمة الآية 14: «ذوقوا بما نسيتم لقاء يومكم هذا». وجذر ل-ق-ي (اللقاء) يربط الآية 10 ↔ الآية 14 ↔ الآية 23 (انظر §2.2 من الملف). ومرآته D′ ‏(18–22): الفصل بين المؤمن والفاسق، والمأويان، والعذاب الأدنى قبل الأكبر، والمعرِض بعد التذكير — ولفظة «ذوقوا» يتردد صداها من الآية 14 إلى الآية 20." } },
          { pair:"E", lab:"E", ref:"32:15–17",
            theme:{ id:"POROS E: ahli ibadah malam — yang apabila diperingatkan, mereka menyungkur sujud; lambung jauh dari tempat tidur; pahala yang disembunyikan", en:"CENTRE E: the night worshippers — who, when reminded, fall down in prostration; sides forsaking their beds; a hidden reward", ar:"المركز E: عُبَّاد الليل — الذين إذا ذُكِّروا خرُّوا سجَّدًا؛ وتتجافى جنوبهم عن المضاجع؛ وجزاء مخفي" },
            ar:"إِنَّمَا يُؤْمِنُ بِـَٔايَٰتِنَا ٱلَّذِينَ إِذَا ذُكِّرُوا۟ بِهَا خَرُّوا۟ سُجَّدًا وَسَبَّحُوا۟ بِحَمْدِ رَبِّهِمْ وَهُمْ لَا يَسْتَكْبِرُونَ ۩",
            trans:{ id:"“Sesungguhnya orang-orang yang beriman dengan ayat-ayat Kami, hanyalah orang-orang yang apabila diperingatkan dengannya (ayat-ayat Kami), mereka menyungkur (dalam keadaan) sujud dan bertasbih serta memuji Tuhannya dan mereka pun tidak menyombongkan diri. Lambung (tubuh) mereka jauh dari tempat tidur (untuk salat malam) seraya berdoa kepada Tuhannya dengan rasa takut (akan siksa-Nya) dan penuh harap (akan rahmat-Nya) dan mereka menginfakkan sebagian dari rezeki yang Kami anugerahkan kepada mereka. Tidak seorang pun mengetahui apa yang disembunyikan untuk mereka berupa (macam-macam nikmat) yang menyenangkan hati sebagai balasan terhadap apa yang selalu mereka kerjakan.” (15–17)", en:"“Only those believe in Our verses who, when they are reminded by them, fall down in prostration and exalt [Allah] with praise of their Lord, and they are not arrogant. They arise from [their] beds; they supplicate their Lord in fear and aspiration, and from what We have provided them, they spend. And no soul knows what has been hidden for them of comfort for eyes as reward for what they used to do.” (15–17)", ar:"" },
            note:{ id:"POROS surah menurut AyahGuide: “The center — ayahs 15–17 — is the portrait of the night worshippers.” Ay. 15 adalah ayat sajdah — satu dari empat belas ayat sujud dalam Qur'an; nama surah diambil dari perbuatan ini (halaman: “A surah named after prostration that embeds the command to prostrate within its own body”). Titik balik menurut halaman (“The Turning Point”): ay. 15 adalah engsel — sebelum itu gerak menurun (takhta → penciptaan → pengingkaran → kepala tertunduk), sesudah itu gerak melebar (pahala tersembunyi → pemisahan → preseden sejarah → masa depan terbuka). Ay. 16: tatajāfā junūbuhum — lambung menjauhi tempat tidur (tahajud); ay. 17: pahala disembunyikan seperti tersembunyinya ibadah itu. Tanda sajdah ۩ pada akhir ay. 15 dalam teks Tanzil menguatkan penandaan ini.", en:"The surah's CENTRE in AyahGuide: “The center — ayahs 15–17 — is the portrait of the night worshippers.” Verse 15 is the sajdah verse — one of the Qur'an's fourteen prostration verses; the surah's name is drawn from this act (the page: “A surah named after prostration that embeds the command to prostrate within its own body”). The turning point in the page's “The Turning Point” section: v. 15 is the hinge — before it the movement descends (throne → creation → denial → hung heads), after it the movement widens (hidden reward → separation → historical precedent → open future). Verse 16: tatajāfā junūbuhum — sides forsaking their beds (tahajjud); v. 17: the reward hidden as the worship was hidden. The sajdah mark ۩ at the end of v. 15 in the Tanzil text corroborates this marking.", ar:"مركز السورة عند AyahGuide: «The center — ayahs 15–17 — is the portrait of the night worshippers.» والآية 15 آية سجدة — إحدى آيات السجود الأربع عشرة في القرآن؛ واسم السورة مأخوذ من هذا الفعل (الصفحة: «A surah named after prostration that embeds the command to prostrate within its own body»). ونقطة التحول في قسم «The Turning Point»: الآية 15 هي المفصل — قبلها الحركة تنزل (العرش ← الخلق ← الإنكار ← الرؤوس المنكَّسة)، وبعدها تتسع (الجزاء المخفي ← الفصل ← السابقة التاريخية ← المستقبل المفتوح). والآية 16: تتجافى جنوبهم عن المضاجع (التهجد)؛ والآية 17: الجزاء مخفي كما خفيت العبادة. وعلامة السجدة ۩ في آخر الآية 15 من نص تنزيل تؤكد هذا التحديد." } },
          { pair:"D", lab:"D′", ref:"32:18–22", mirror:3,
            theme:{ id:"D′: pemisahan dan peringatan — mukmin dan fasik “tidak sama”; surga tempat kediaman ↔ neraka; azab yang dekat agar kembali", en:"D′: separation and warning — believer and defiantly disobedient “are not equal”; Gardens of Refuge ↔ the Fire; the nearer punishment so they may return", ar:"D′: الفصل والتحذير — المؤمن والفاسق «لا يستوون»؛ وجنات المأوى ↔ النار؛ والعذاب الأدنى لعلهم يرجعون" },
            ar:"أَفَمَن كَانَ مُؤْمِنًا كَمَن كَانَ فَاسِقًا ۚ لَّا يَسْتَوُۥنَ",
            trans:{ id:"“Apakah orang mukmin sama dengan orang fasik (kafir)? (Pastilah) mereka tidak sama. Adapun orang-orang yang beriman dan mengerjakan amal saleh, mereka akan mendapat surga-surga (sebagai) tempat kediaman sebagai balasan atas apa yang selalu mereka kerjakan. Adapun orang-orang yang fasik (kafir), tempat kediaman mereka adalah neraka. Setiap kali mereka hendak keluar darinya, mereka dikembalikan (lagi) ke dalamnya dan dikatakan kepada mereka, “Rasakanlah azab neraka yang dahulu selalu kamu dustakan.” Kami pasti akan menimpakan kepada mereka sebagian azab yang dekat (di dunia) sebelum azab yang lebih besar (di akhirat) agar mereka kembali (ke jalan yang benar). Siapakah yang lebih zalim daripada orang yang telah diperingatkan dengan ayat-ayat Tuhannya, kemudian dia berpaling darinya? Sesungguhnya Kami akan memberikan balasan kepada para pendosa.” (18–22)", en:"“Then is one who was a believer like one who was defiantly disobedient? They are not equal. As for those who believed and did righteous deeds, for them will be the Gardens of Refuge as accommodation for what they used to do. But as for those who defiantly disobeyed, their refuge is the Fire. Every time they wish to emerge from it, they will be returned to it while it is said to them, \"Taste the punishment of the Fire which you used to deny.\" And we will surely let them taste the nearer punishment short of the greater punishment that perhaps they will repent. And who is more unjust than one who is reminded of the verses of his Lord; then he turns away from them? Indeed We, from the criminals, will take retribution.” (18–22)", ar:"" },
            note:{ id:"Cermin D: ay. 18 menolak perbandingan (“apakah orang mukmin sama dengan orang fasik? Mereka tidak sama”); ay. 19–20 dua tempat kembali; ay. 21 azab yang dekat (adnā) sebelum azab yang lebih besar — dibingkai sebagai rahmat agar kembali; ay. 22 menamai kezaliman terburuk: diperingatkan lalu berpaling. Akar dh-k-r mengikat tiga respons terhadap peringatan yang sama: sujud (ay. 15), lalai (ay. 4: “apakah kamu tidak memperhatikan?”), dan berpaling (ay. 22) — lihat dossier §2.2.", en:"Mirror of D: v. 18 refuses the comparison (“is one who was a believer like one who was defiantly disobedient? They are not equal”); vv. 19–20 the two abodes; v. 21 the nearer punishment (adnā) before the greater — framed as mercy so they may return; v. 22 names the worst wrongdoing: reminded, then turning away. The root dh-k-r binds three responses to the same reminder: prostration (v. 15), heedlessness (v. 4: “will you not be reminded?”), and turning away (v. 22) — see dossier §2.2.", ar:"مرآة D: الآية 18 ترفض المقارنة («أفمن كان مؤمنًا كمن كان فاسقًا؟ لا يستوون»)؛ والآيتان 19–20 المأويان؛ والآية 21 العذاب الأدنى قبل الأكبر — مؤطَّر رحمةً لعلهم يرجعون؛ والآية 22 تسمي أظلم الظلم: التذكير ثم الإعراض. وجذر ذ-ك-ر يربط ثلاثة ردود على التذكير نفسه: السجود (الآية 15)، والغفلة (الآية 4: «أفلا تتذكرون؟»)، والإعراض (الآية 22) — انظر §2.2 من الملف." } },
          { pair:"C", lab:"C′", ref:"32:23", mirror:2,
            theme:{ id:"C′: Musa dan preseden — Kitab dianugerahkan kepada Musa; “janganlah engkau ragu menerimanya”; petunjuk bagi Bani Israil", en:"C′: Musa and the precedent — the Book given to Musa; “do not be in doubt over receiving it”; guidance for the Children of Israel", ar:"C′: موسى والسابقة — الكتاب أُوتي موسى؛ و«لا تكن في مرية من لقائه»؛ وهدى لبني إسرائيل" },
            ar:"وَلَقَدْ ءَاتَيْنَا مُوسَى ٱلْكِتَٰبَ فَلَا تَكُن فِى مِرْيَةٍ مِّن لِّقَآئِهِۦ ۖ وَجَعَلْنَٰهُ هُدًى لِّبَنِىٓ إِسْرَٰٓءِيلَ",
            trans:{ id:"“Sungguh, Kami benar-benar telah menganugerahkan Kitab (Taurat) kepada Musa. Maka, janganlah engkau (Nabi Muhammad) ragu-ragu menerimanya (Al-Qur'an) dan Kami menjadikan Kitab (Taurat) itu sebagai petunjuk bagi Bani Israil.” (23)", en:"“And We certainly gave Moses the Scripture, so do not be in doubt over his meeting. And we made the Torah guidance for the Children of Israel.” (23)", ar:"" },
            note:{ id:"ASIMETRI YANG DIAKUI HALAMAN: C′ hanya satu ayat (23) — pasangan cermin bagi C yang tiga ayatnya (7–9) — dan halaman itu sendiri yang mencatatnya: “A single ayah pivots the entire surah from theology to history” dan “Where Surah Al-A'raf devotes over a hundred ayahs to Musa's story, As-Sajdah gives it one verse. The precedent is the point.” Isi cermin: Kitab lahiriah (Taurat bagi Musa) ↔ Kitab batiniah (pendengaran, penglihatan, hati pada C). Akar l-q-y: “liqā'ih” (ay. 23) menggemakan “liqā'i rabbihim” (ay. 10) — pertemuan yang diingkari di D menjadi pertemuan/penerimaan wahyu di C′. Asimetri ini dicatat apa adanya, bukan diratakan.", en:"ASYMMETRY ACKNOWLEDGED BY THE PAGE ITSELF: C′ is a single verse (23) — the mirror partner of C's three verses (7–9) — and the page says so itself: “A single ayah pivots the entire surah from theology to history” and “Where Surah Al-A'raf devotes over a hundred ayahs to Musa's story, As-Sajdah gives it one verse. The precedent is the point.” The mirror's content: the external Book (the Torah for Musa) ↔ the internal Book (hearing, sight, hearts in C). The root l-q-y: “liqā'ih” (v. 23) echoes “liqā'i rabbihim” (v. 10) — the meeting denied in D becomes the meeting/receiving of revelation in C′. This asymmetry is recorded as it is, not smoothed over.", ar:"لاتناسق يقر به الصفحة نفسها: C′ آية واحدة (23) — شريكة مرآة C ذي الآيات الثلاث (7–9) — والصفحة تقول ذلك بنفسها: «A single ayah pivots the entire surah from theology to history» و«Where Surah Al-A'raf devotes over a hundred ayahs to Musa's story, As-Sajdah gives it one verse. The precedent is the point.» ومضمون المرآة: الكتاب الخارجي (التوراة لموسى) ↔ الكتاب الداخلي (السمع والأبصار والأفئدة في C). وجذر ل-ق-ي: «لقائه» (الآية 23) يردّد «بلقاء ربهم» (الآية 10) — اللقاء المنكَر في D يصير لقاءً/تلقّي وحي في C′. وهذا اللاتناسق مسجَّل كما هو، دون تمليس." } },
          { pair:"B", lab:"B′", ref:"32:24–27", mirror:1,
            theme:{ id:"B′: pemimpin yang sabar dan tanda-tanda sejarah — sabar dan yakin; Hari Keputusan; umat-umat yang dibinasakan; air ke bumi tandus", en:"B′: patient leaders and historical signs — patience and certainty; the Day of Decision; destroyed generations; water to barren land", ar:"B′: القادة الصابرون والعلامات التاريخية — الصبر واليقين؛ ويوم الفصل؛ والأمم المهلكة؛ والماء إلى الأرض الجرز" },
            ar:"وَجَعَلْنَا مِنْهُمْ أَئِمَّةً يَهْدُونَ بِأَمْرِنَا لَمَّا صَبَرُوا۟ ۖ وَكَانُوا۟ بِـَٔايَٰتِنَا يُوقِنُونَ",
            trans:{ id:"“Kami menjadikan di antara mereka itu pemimpin-pemimpin yang memberi petunjuk dengan perintah Kami selama mereka bersabar. Mereka selalu meyakini ayat-ayat Kami. Sesungguhnya Tuhanmu, Dialah yang memutuskan di antara mereka pada hari Kiamat apa yang dahulu selalu mereka perselisihkan. Tidakkah menjadi petunjuk bagi mereka (kaum kafir Makkah), betapa banyak umat sebelum mereka yang telah Kami binasakan, sedangkan mereka sendiri berjalan di tempat-tempat kediaman mereka itu. Sesungguhnya pada yang demikian itu terdapat tanda-tanda (kekuasaan Allah). Apakah mereka tidak mendengarkan (memperhatikan)? Tidakkah mereka memperhatikan bahwa Kami mengarahkan (awan yang mengandung) air ke bumi yang tandus, lalu Kami menumbuhkan dengannya (air hujan) tanam-tanaman, sehingga hewan-hewan ternak mereka dan mereka sendiri dapat makan darinya. Maka, mengapa mereka tidak memperhatikan?” (24–27)", en:"“And We made from among them leaders guiding by Our command when they were patient and [when] they were certain of Our signs. Indeed, your Lord will judge between them on the Day of Resurrection concerning that over which they used to differ. Has it not become clear to them how many generations We destroyed before them, [as] they walk among their dwellings? Indeed in that are signs; then do they not hear? Have they not seen that We drive the water [in clouds] to barren land and bring forth thereby crops from which their livestock eat and [they] themselves? Then do they not see?” (24–27)", ar:"" },
            note:{ id:"Cermin B: ay. 24 — pemimpin yang memberi petunjuk dengan perintah Allah “selama mereka bersabar” dan “selalu meyakini ayat-ayat Kami” (ṣabr + yaqīn); ay. 25 Hari Keputusan (yawm al-faṣl); ay. 26 umat-umat yang dibinasakan yang rumah-rumahnya masih dilalui; ay. 27 air digiring ke bumi tandus lalu menumbuhkan tanaman — bukti kebangkitan yang sama dengan argumen penciptaan di B. Dua syarat kepemimpinan (sabar dan yakin) dicatat AyahGuide sebagai pasangan yang disengaja.", en:"Mirror of B: v. 24 — leaders guiding by Allah's command “when they were patient” and “certain of Our signs” (ṣabr + yaqīn); v. 25 the Day of Decision (yawm al-faṣl); v. 26 destroyed generations whose dwellings are still walked through; v. 27 water driven to barren land, growing crops — the same resurrection proof as the creation argument in B. The two conditions of leadership (patience and certainty) are noted by AyahGuide as a deliberate pair.", ar:"مرآة B: الآية 24 — أئمة يهدون بأمر الله «لما صبروا» و«كانوا بآياتنا يوقنون» (الصبر + اليقين)؛ والآية 25 يوم الفصل؛ والآية 26 الأمم المهلكة التي ما زالت مساكنها تُمشى؛ والآية 27 الماء يُساق إلى الأرض الجرز فينبت زرعًا — دليل البعث نفسه كحجة الخلق في B. وشرطا القيادة (الصبر واليقين) يلاحظ AyahGuide أنهما زوج مقصود." } },
          { pair:"A", lab:"A′", ref:"32:28–30", mirror:0,
            theme:{ id:"A′: tantangan dan penantian — “kapankah kemenangan ini?”; jawabannya: pada hari kemenangan, iman tak lagi berguna; “berpalinglah dan tunggulah”", en:"A′: the challenge and the waiting — “when will this conquest be?”; the answer: on the Day of Conquest, belief will not benefit them; “turn away and wait”", ar:"A′: التحدي والانتظار — «متى هذا الفتح؟»؛ والجواب: يوم الفتح لا ينفع الذين كفروا إيمانهم؛ و«فأعرض عنهم وانتظر»" },
            ar:"وَيَقُولُونَ مَتَىٰ هَٰذَا ٱلْفَتْحُ إِن كُنتُمْ صَٰدِقِينَ",
            trans:{ id:"“Mereka bertanya, “Kapankah kemenangan itu (datang) jika engkau orang yang benar?” Katakanlah, “Pada hari kemenangan itu tidak berguna lagi bagi orang-orang kafir keimanan mereka dan mereka tidak diberi penangguhan.” Maka, berpalinglah dari mereka dan tunggulah! Sesungguhnya mereka (juga) menunggu.” (28–30)", en:"“And they say, \"When will be this conquest, if you should be truthful?\" Say, [O Muhammad], \"On the Day of Conquest the belief of those who had disbelieved will not benefit them, nor will they be reprieved.\" So turn away from them and wait. Indeed, they are waiting.” (28–30)", ar:"" },
            note:{ id:"Cermin A: tantangan Quraisy “kapankah kemenangan ini?” (ay. 28) dijawab tanpa tanggal — pada Hari Kemenangan, iman orang kafir tak berguna dan mereka tak diberi penangguhan (ay. 29); surah ditutup ay. 30: “berpalinglah dari mereka dan tunggulah; sesungguhnya mereka (juga) menunggu” — kata kerja yang sama (intaẓara) untuk kedua pihak, dengan yang ditunggu yang sama sekali berbeda. AyahGuide: “The surah began with certainty ('no doubt') and ends with waiting.” Cincin tertutup; status tetap DRAF.", en:"Mirror of A: the Quraysh's challenge “when will this conquest be?” (v. 28) is answered without a date — on the Day of Conquest, the disbelievers' belief will not benefit them and they will not be reprieved (v. 29); the surah closes at v. 30: “turn away from them and wait; indeed, they are waiting” — the same verb (intaẓara) for both parties, awaiting wholly different things. AyahGuide: “The surah began with certainty ('no doubt') and ends with waiting.” The ring closes; its status remains DRAFT.", ar:"مرآة A: تحدي قريش «متى هذا الفتح؟» (الآية 28) يُجاب دون تاريخ — يوم الفتح لا ينفع الذين كفروا إيمانهم ولا هم يُنظَرون (الآية 29)؛ وتُختم السورة بالآية 30: «فأعرض عنهم وانتظر إنهم منتظرون» — الفعل نفسه (انتظر) للطرفين، وما ينتظرانه مختلف تمامًا. ويقول AyahGuide: «The surah began with certainty ('no doubt') and ends with waiting.» والحلقة تُغلق؛ والحالة تبقى مسودة." } }
        ]
      },
<!-- BLOK-MODEL-QS32-AKHIR -->
```

## 8. Verifikasi yang sudah lolos (sesi ini)

1. AyahGuide dibaca langsung 2026-12-01 (perayapan 18:29 UTC, 403 baris):
   skema “The Ring” verbatim = dossier survei §2.3; titik balik ay. 15 dari
   bagian “The Turning Point”; tiap batas dikonfirmasi independen oleh judul
   “Walking Through the Surah” (termasuk D 10–14 dari dua judul 10–11 + 12–14
   dan B′ 24–27 dari dua judul 24 + 25–27).
2. Tanzil v1.1: QS 32 = 30 ayat; SHA-256 berkas sama dengan hash tercatat
   dossier QS 50 dan QS 44 (`4b91f9e6…22e26f`); cakupan segmen 1–30 lengkap
   tanpa celah/tumpang tindih (programatik).
3. Jangkar leksikal: 22 pengecekan fragmen substring terhadap Tanzil — semua
   OK (§2.2; termasuk koreksi jangkar kh-l-q ay. 8 yang salah → 4, 7, 10).
4. Blok JS: `node --check` lolos (53 baris, dibungkus `const RING_MODELS`);
   cermin involusi OK (0↔8, 1↔7, 2↔6, 3↔5, pivot 4 = E); semua field
   `theme`/`trans`/`note`/`title`/`source`/`modelNote` terisi ID/EN/AR
   (`trans.ar` kosong mengikuti preseden); 9/9 nilai `ar` byte-identik
   dengan Tanzil (sesudah lepas basmalah 32:1).
5. **Verifikasi salinan dossier: LOLOS.** Blok §7 di-diff programatik terhadap
   `hidden_files/model_qs32_block.js` (hasil render `models_qs32.py`) —
   **identik byte-per-byte**; kesembilan nilai `ar` di dalam dossier juga
   dibandingkan langsung dengan berkas Tanzil — **9/9 byte-identik**.
6. Farrin 2014 Appendix A dicek langsung dari PDF pengguna (179 hlm.,
   `pdftotext`): 13 ringkasan bab, QS 32 tidak ada; kata “Sajdah” tidak muncul
   sama sekali di buku — mendukung §4 butir 2.
7. Heavenly Order QS 32: pencarian web putaran ini tidak menemukan halaman
   HO QS 32; rentang A–F/F′–A′ (hanya di gambar, menurut survei) tidak
   diverifikasi ulang dan tidak dimasukkan — dicatat jujur di QS32-D4.

### Daftar periksa koordinator (sebelum/sesudah apply)

- [ ] Backup pra-edit `index.html` (preseden gelombang 78–80).
- [ ] Hitung jumlah model aktual di prototipe; sesuaikan §6.6 (jangan asumsi 84).
- [ ] Apply lewat `artifact.edit` (bukan edit berkas langsung); `node --check`
      pada blok `<script>` utuh sesudah edit.
- [ ] Harness: model bertambah 1; `sajdah` di `RING_MODELS` + `MODEL_NAMES` +
      `RING_FOR_SURAH[32]`; tombol + kunci `btnSajdah` di ketiga dict;
      tiling QS 32 = 1–30; cermin involusi; `pivotIndex` 4; hitungan
      `<b>N</b>` baru; tidak ada sisa hitungan lama; tabel validasi +1 baris.
- [ ] Render check: model `sajdah` me-render 9 baris / 1 pivot; model lama
      (khususnya tetangga) tetap identik dengan backup.
- [ ] Catat hasil apply + nomor backup di dossier ini atau di berkas gelombang.

## 9. Sumber

- AyahGuide, “Surah As-Sajdah: Reflection & Tadabbur”,
  https://www.ayahguide.com/surahs/as-sajda (dibaca langsung 2026-12-01).
- Tanzil Project, *Tanzil Quran Text (Uthmani, Version 1.1)* — berkas lokal
  `hidden_files/tanzil/quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`).
- Bimas Islam Kemenag, *Al-Qur'an dan Terjemahannya: Edisi Penyempurnaan 2019* —
  https://bimasislam.kemenag.go.id/al-quran/as-sajdah (dibaca langsung 2026-12-01).
- Saheeh International (EN) — https://api.alquran.cloud/v1/surah/32/en.sahih
  (dibaca langsung 2026-12-01).
- Farrin, *Structure and Quranic Interpretation* (2014) — PDF pengguna,
  `workspace/user/files/Structure_and_Quranic_Interpretation-A_Study_of_Symmetry_and_Coherence_in_Islams_Holy_Text.pdf`
  (179 hlm.; Appendix A dicek programatik: 13 ringkasan, QS 32 tidak ada).
- Pendahulu: `hidden_files/dossier-geometri-model-lain-2.md` §2.3 (QS 32,
  status (a)).
- Standar: `standar-korpus.md` §1–§2 (Tanzil; Kemenag 2019 + Saheeh), §9/§9A
  (ambang validasi; AyahGuide anonim = DRAF), §10 butir 3 (edisi Saheeh DRAF).
- Format model: preseden `hidden_files/juz-29-qs44.md` §6–§7 dan
  `hidden_files/model_qs44_block.js` — hanya dibaca sebagai referensi format;
  prototipe tidak diedit.
