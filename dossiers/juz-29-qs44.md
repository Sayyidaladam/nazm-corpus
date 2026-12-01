# Dossier — QS 44 Ad-Dukhan (59 ayat): model cincin AyahGuide, masuk prototipe sebagai DRAF

**Tanggal:** 2026-12-01. **Status: SELESAI — siap masuk prototipe sebagai DRAF (status (a)).**
**Prototipe TIDAK diedit di sini** — itu tugas koordinator (AGENTS.md ruang prototipe
melarang edit langsung oleh non-builder; naskah edit lengkap ada di §7).
**Data model (sumber kebenaran):** `hidden_files/models_qs44.py` (field `ar` diisi
programatik dari Tanzil; blok JS hasil render: `hidden_files/model_qs44_block.js`).

## 0. Ringkasan putusan

| Butir | Isi |
|---|---|
| Surah | QS 44 Ad-Dukhan — 59 ayat, Juz 25, Makkiyah, keluarga Ha-Mim (QS 40–46) |
| Skema | A 1–9 / B 10–16 / C 17–33 / **D 34–42 (pusat)** / C′ 43–50 / B′ 51–57 / A′ 58–59 |
| Titik balik | Ay. 38: *wa-mā khalaqnā al-samāwāti wa-l-arḍa wa-mā baynahumā lāʿibīn* |
| Sumber | AyahGuide, “Surah Ad-Dukhan: Reflection & Tadabbur”, `ayahguide.com/surahs/ad-dukhan` |
| Status | **DRAF** — sumber tadabbur anonim, bukan otoritas ilmiah; jangan naikkan ke TERVALIDASI |
| Utang yang dilunasi | Status (b) → (a) dari putaran penghijauan 2026-11-30 (`penutup-hijau-44-85.md` §1; sintesis `penutup-hijau-cepat.md` butir 7: “QS 44 Ad-Dukhan — siap masuk prototipe sebagai DRAF (status (b) → (a)), menunggu persetujuan masuk”). Verifikasi ulang dari primer selesai sesi ini (2026-12-01). |

## 1. Sumber primer yang dibaca langsung (verifikasi ulang 2026-12-01)

**AyahGuide, “Surah Ad-Dukhan: Reflection & Tadabbur”** — `https://www.ayahguide.com/surahs/ad-dukhan`,
dibaca langsung via `browser.open`, perayapan 2026-12-01 18:02 UTC, 436 baris.

Kepala halaman (baris 2–3):

> “This is a tadabbur — a contemplative reflection. It is not a fatwā.”

**Tidak ada nama penulis di halaman.** Ini basis yang sama dengan skema AyahGuide
QS 91, 61, 32, 69, 85 (varian), 68 (varian) — semuanya DRAF di prototipe.

Bagian **“Ring Composition”** (baris 261–281), verbatim sama persis dengan dossier
pendahulu (`dossier-geometri-model-lain-2.md` §2.10; `penutup-hijau-44-85.md` §1.1):

- **A — The Quran descends on a Blessed Night (1–9)**
- **B — The smoke: punishment and false repentance (10–16)**
- **C — Pharaoh's arrogance and destruction (17–33)**
- **D — The thesis: creation is not play; the Day of Judgment is appointed (34–42)**
- **C' — The arrogant in Hell: Zaqqum and sarcastic address (43–50)**
- **B' — The God-conscious in Paradise: security and bounty (51–57)**
- **A' — The Quran made easy; watch and wait (58–59)**
- “The center is section D, ayahs 34–42. It carries the surah's thesis.”
- “The C/C' correspondence is the most structurally charged. … The word *karim* bridges both.”

Bagian **“The Turning Point”** (baris 291–299):

> “The pivot falls at ayah 38: *Wama khalaqna al-samawati wal-arda wama baynahuma la'ibin* — ‘We did not create the heavens and the earth and what is between them in play.’”

Judul-judul **“Walking Through the Surah”** mengonfirmasi tiap batas secara independen
dari bagian ring: “The Night of Decree (Ayahs 1–9)”, “The Smoke and the Reckoning
(Ayahs 10–16)”, “The Pharaoh Narrative (Ayahs 17–33)”, “The Qurayshi Denial and the
Afterlife (Ayahs 34–42)”, “The Tree of Zaqqum (Ayahs 43–50)”, “The Gardens of the
God-Conscious (Ayahs 51–57)”, “The Return to the Quran (Ayahs 58–59)”.
Cakupan penuh 1–59, tanpa ayat hilang dan tanpa tumpang tindih.

Konteks keluarga (baris 49–53): “Ad-Dukhan belongs to the family of the Ha-Mim
surahs. These are seven surahs in a row (40 through 46)… Within this family,
Ad-Dukhan is the shortest and the most concentrated.” — konteks, bukan bukti cincin.

## 2. Verifikasi tiap rentang terhadap teks Tanzil v1.1 (programatik)

Berkas: `hidden_files/tanzil/quran-uthmani-txt2.txt`.
SHA-256 berkas: `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`
— **sama dengan hash yang tercatat di dossier QS 50** (berkas tidak berubah).
QS 44 = **59 ayat** (terkonfirmasi programatik). Cakupan segmen: 1–59 lengkap,
tanpa celah dan tanpa tumpang tindih (dicek programatik).

Pembuka tiap segmen cocok dengan klaim skema:

| Segmen | Rentang | Ayat pembuka (Tanzil) | Ayat penutup |
|---|---|---|---|
| A | 1–9 | 44:1 ḥā-mīm (sesudah basmalah berkas) | 44:9 *bal hum fī shakkin yalʿabūn* |
| B | 10–16 | 44:10 *fartaqib yawma taʾtī al-samāʾ bi-dukhānin mubīn* | 44:16 *yawma nabṭishu al-baṭshata al-kubrā* |
| C | 17–33 | 44:17 *wa-laqad fatannā qablahum qawma Firʿawn… rasūlun karīm* | 44:33 tanda-tanda yang di dalamnya cobaan nyata |
| D (pusat) | 34–42 | 44:34 *inna hāʾulāʾi la-yaqūlūn* | 44:42 *innahū huwa al-ʿAzīz al-Raḥīm* |
| C′ | 43–50 | 44:43 *inna shajarata al-zaqqūm* | 44:50 *inna hādhā mā kuntum bihī tamtarūn* |
| B′ | 51–57 | 44:51 *inna al-muttaqīna fī maqāmin amīn* | 44:57 *dhālika huwa al-fawzu al-ʿaẓīm* |
| A′ | 58–59 | 44:58 *fa-innamā yassarnāhu bi-lisānika* | 44:59 *fartaqib innahum murtaqibūn* |

### 2.1 Catatan encoding (penting untuk koordinator)

- **44:1 — basmalah berkas dilepas.** Baris Tanzil 44:1 berbunyi
  `بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ حمٓ` (basmalah sebagai prefiks baris,
  format baku Tanzil txt2 untuk tiap surah kecuali 1 dan 9). Nilai `ar` segmen A
  adalah `حمٓ` saja — preseden Seksi I / gelombang 78–80 (“basmalah dihilangkan
  untuk ay. 1”).
- **44:17 — penanda rubʿ dilepas.** Baris Tanzil 44:17 diawali penanda `۞`
  (U+06DE + spasi). Nilai `ar` segmen C adalah teks ayat tanpa penanda itu —
  preseden model adiyat: “Penanda rub' ۞ di awal ay. 9 dilepas mengikuti data
  dossier (penanda mushaf, bukan teks ayat).”
- **Teks `ar` tiap segmen = ayat pertama segmen, byte-identik dengan Tanzil
  (sesudah dua pelepasan di atas).** Ketujuh nilai `ar` diisi programatik oleh
  `models_qs44.py: fill_ar()` dan lolos perbandingan byte-per-byte terhadap
  berkas (lihat §8). Jangan ketik ulang tangan.

### 2.2 Jangkar leksikal pasangan cermin — terverifikasi programatik dari teks

Semua pengecekan fragmen di bawah ini **OK** terhadap berkas Tanzil
(substring persis, encoding Tanzil):

| Jangkar | Ayat | Teks (Tanzil) | Pasangan |
|---|---|---|---|
| *karīm* (AyahGuide menunjuk langsung) | 17 ↔ 49 | 17: *rasūlun karīm* ↔ 49: *al-ʿazīz al-karīm* (sarkasme: “rasakanlah!”) | C ↔ C′ |
| *jannātin wa-ʿuyūn* (AyahGuide: “exact vocabulary”) | 25 ↔ 52 | 25: *kam tarakū min jannātin wa-ʿuyūn* ↔ 52: *fī jannātin wa-ʿuyūn* | C ↔ B′ |
| *laʿiba* (AyahGuide menunjuk langsung) | 9 ↔ 38 | 9: *yalʿabūn* ↔ 38: *lāʿibīn* | A ↔ D (poros) |
| *dhāqa* (AyahGuide menunjuk langsung) | 49 ↔ 56 | 49: *dhūq* (“rasakanlah”, neraka) ↔ 56: *lā yadhūqūna fīhā al-mawta* (surga) | C′ ↔ B′ |
| Kitab / dimudahkan | 2 ↔ 58 | 2: *wa-l-kitāb al-mubīn* ↔ 58: *yassarnāhu bi-lisānika* | A ↔ A′ |
| *fartaqib* / *murtaqibūn* (tambahan lab) | 10 ↔ 59 | 10: *fartaqib* ↔ 59: *innahum murtaqibūn* | B ↔ A′ (bingkai tunggu) |
| *maqām karīm* (tambahan lab) | 26 | *wa-zurūʿin wa-maqāmin karīm* — *karīm* ketiga di surah | dalam C |
| *fa-mā bakat* (AyahGuide: frasa unik) | 29 | *fa-mā bakat ʿalayhim al-samāʾ wa-l-arḍ* | dalam C — klaim keunikan: QS44-D3 |

## 3. Terjemahan per segmen — status DRAF

Teks lengkap ID + EN tiap segmen ada di field `trans` blok model (§7) —
disalin dari sumber di bawah ini, ayat demi ayat, dan **masih DRAF**
(belum diverifikasi ke cetakan; lihat §6 butir QS44-D1/D2).

- **Indonesia — Kemenag 2019 (Edisi Penyempurnaan, LPMQ):** dibaca langsung
  dari Bimas Islam Kemenag, `bimasislam.kemenag.go.id/al-quran/ad-dukhan`,
  2026-12-01, seluruh 59 ayat. **Teks Arab Bimas TIDAK dipakai** (ortografi
  imla'i yang disederhanakan, bukan rasm Uthmani Tanzil — preseden dossier QS 50).
  Sisipan dalam kurung pada Bimas adalah tafsir, bukan terjemahan harfiah
  (standar §4): “(Lailatulqadar)” (ay. 3), “(Musa)” (ay. 17),
  “(Nabi Muhammad)” (ay. 13–14), “(wahai malaikat Zabaniyah)” (ay. 47),
  “(kehancuran mereka)” (ay. 59) — semuanya dipertahankan apa adanya di field
  `trans` karena itulah bunyi Bimas, dan dicatat di sini agar tidak dibaca
  sebagai terjemahan harfiah. Dua kejanggalan kecil Bimas dicatat apa adanya:
  ay. 5 dan ay. 56 tampil tanpa tanda titik penutup di halaman itu.
- **Inggris — Saheeh International:** dibaca langsung dari
  `api.alquran.cloud/v1/surah/44/en.sahih`, 2026-12-01, seluruh 59 ayat
  (edition.identifier `en.sahih`, name “Saheeh International”). Ini agregator
  API, bukan situs resmi penerbit — edisi Saheeh tetap DRAF menurut standar
  §10 butir 3 sampai verifikasi edisi selesai.
- **Terjemahan Arab (`trans.ar`): kosong** (`""`) mengikuti preseden semua
  model prototipe (mis. `burujAyahGuide`); yang trilingual adalah
  `theme` / `note` / `title` / `source` / `modelNote` (ID/EN/AR).

## 4. Mengapa TETAP DRAF (bukan TERVALIDASI)

1. Halaman AyahGuide menyatakan sendiri: *“This is a tadabbur — a contemplative
   reflection. It is not a fatwā.”* **Tidak ada nama penulis di halaman.**
   Ini basis yang sama persis dengan skema AyahGuide QS 91, 61, 32, 69, 85
   (varian), 68 (varian) — yang dalam dossier semuanya berstatus (a), yaitu
   masuk prototipe sebagai DRAF, bukan TERVALIDASI. Menaikkan QS 44 ke
   TERVALIDASI atas dasar yang sama akan melanggar preseden lab sendiri.
2. **Tidak ada pembanding akademik independen untuk skema ini:**
   Farrin 2014 Appendix A (dibaca langsung dari PDF pengguna) tidak memuat
   model cincin QS 44; belum ditemukan pembahasan Cuypers atas QS 44
   (artikel AnIsl 33/34/35/37 yang dibaca mencakup QS 81–104 dan 85–90;
   *A Qur'anic Apocalypse* membahas QS 81–114). Bila kelak ditemukan sumber
   akademik atas QS 44, status dapat ditinjau ulang — bukan sekarang.
3. Jangkar leksikal yang kuat (khususnya *karīm* 17↔49 dan *jannātin wa-ʿuyūn*
   25↔52, keduanya persis secara leksikal) mendukung *koherensi internal*
   skema, bukan otoritas sumbernya. Keduanya dicatat sebagai jangkar, bukan
   sebagai alasan naik status.

## 5. Butir terbuka (bernombor, untuk validasi manusia)

| Butir | Isi | Status |
|---|---|---|
| QS44-D1 | Terjemahan ID 7 segmen (Kemenag 2019 via Bimas) belum dicek ke PDF/cetakan resmi 2019. | Terbuka — cek akhir ke cetakan |
| QS44-D2 | Terjemahan EN 7 segmen (Saheeh International via alquran.cloud) belum dicek ke cetakan; edisi Saheeh masih DRAF (§10 butir 3). | Terbuka — cek edisi + cetakan |
| QS44-D3 | Klaim AyahGuide bahwa *fa-mā bakat ʿalayhim al-samāʾ wa-l-arḍ* (44:29) “unique in the Quran” (bagian “The Cool Connection”) belum dicek — frasa itu memang tidak muncul di tempat lain, tetapi klaim keunikan perlu pencarian konkordansi, bukan kutipan halaman. | Terbuka — cek konkordansi |
| QS44-D4 | Perselisihan klasik soal *dukhan* (Ibnu Mas'ud: paceklik Quraisy vs Ibnu Abbas dkk.: tanda Kiamat) dicatat AyahGuide dan dicatat di note segmen B — tidak diputuskan; bukan penentu skema. Bila lab ingin memutuskan, perlu rujukan tafsir klasik langsung. | Terbuka — bukan penghalang masuk |
| QS44-D5 | Tidak ada pembanding akademik independen (lihat §4 butir 2). Bila ditemukan (Farrin/Cuypers/SRA/tesis), status dapat ditinjau ulang. | Terbuka — pantau |

## 6. Naskah edit untuk koordinator (prototipe TIDAK diedit di sini)

Berkas prototipe: `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html`
(77 model; hitungan terakhir Gelombang Minggu 7, QS 112–114).
**Ikuti AGENTS.md ruang prototipe + preseden gelombang 78–80**
(`hidden_files/juz-amma-78-79-80.md` §3–§5: backup pra-edit, skrip apply
bera-assertion, `node --check`, harness verifikasi, render check).
**Jangan ketik ulang nilai `ar` dari dossier ini** — ambil dari
`hidden_files/model_qs44_block.js` (hasil render `models_qs44.py`)
atau regenerasi dengan `python3 models_qs44.py`.

### 6.1 Entri model `dukhan` — sisipkan sebelum `buruj: {` di `RING_MODELS`

Blok lengkap ada di §7 (44 baris, `pivotIndex: 3`, 7 segmen, cermin involusi
A↔A′/B↔B′/C↔C′, D tanpa `mirror`). Tanpa `mapStatus` (default DRAF —
preseden gelombang 78–80).

### 6.2 `MODEL_NAMES` (baris ~5117) — tambah sesudah `burujAyahGuide`

```js
dukhan:"Ad-Dukhan (44) — cincin AyahGuide (DRAF)",
```

### 6.3 `RING_FOR_SURAH` (baris ~5484) — tambah `44:"dukhan"`

Letakkan di kelompok yang sama dengan `68:"qalam"` dkk. (urutan di dalam
objek tidak fungsional; yang penting kunci 44 ada dan bernilai `"dukhan"`).

### 6.4 Tombol — sisipkan sebelum tombol `buruj` (baris ~523)

```html
<button type="button" data-model="dukhan" aria-pressed="false" data-i18n="btnDukhan">Ad-Dukhan (44) — cincin AyahGuide, pusat 34–42 (DRAF)</button>
```

### 6.5 Kunci i18n `btnDukhan` — tambah ke ketiga dict (ID baris ~832, EN ~917, AR ~1002)

- ID: `btnDukhan: "Ad-Dukhan (44) — cincin AyahGuide, pusat 34–42 (DRAF)"`
- EN: `btnDukhan: "Ad-Dukhan (44) — AyahGuide ring, centre 34–42 (DRAFT)"`
- AR: `btnDukhan: "الدخان (44) — حلقة AyahGuide، المركز 34–42 (مسودة)"`

### 6.6 Hitungan 77 → 78 (16 tempat — verifikasi dengan grep sesudah edit)

Angka `77` yang merujuk ke hitungan model ada di baris: **423** (`<b>77</b>`),
**435** (mmSub ID), **466** (mmEsub ID), **627** (laySub ID), **868** (laySub ID),
**884** (mmSub ID), **890** (mmEsub ID), **953** (laySub EN), **969** (mmSub EN),
**975** (mmEsub EN), **1038** (laySub AR), **1054** (mmSub AR), **1060**
(mmEsub AR) — ganti `77` → `78` di ketiga belas tempat itu. **Jangan** ubah
baris 5346 (data daftar surah: `["Al-Mursalat",77,…]` — itu QS 77, bukan
hitungan model) dan jangan ubah kemunculan `77` lain di dalam isi model
(mis. nomor ayat/halaman).
Klausa `stat1` (ID ~828, EN ~913, AR ~998) tidak mengandung angka 77, tetapi
teks “terbaru”-nya harus diperbarui — dahulukan klausa baru berikut (tanggal
tetap 2026-12-01) di depan rantai “Sebelumnya: …” yang sudah ada:

- ID: `model cincin — terbaru (2026-12-01): 1 model baru masuk sebagai DRAF — Ad-Dukhan (44) cincin AyahGuide ABC/D/C′B′A′, pusat D 34–42, titik balik ay. 38 (utang lama putaran penghijauan 2026-11-30, status (a)). Sebelumnya: …`
- EN: `ring models — newest (2026-12-01): 1 new model entered as DRAFT — Ad-Dukhan (44), AyahGuide ring ABC/D/C′B′A′, centre D 34–42, turning point v. 38 (a long-standing item from the 2026-11-30 greening round, status (a)). Previously: …`
- AR: `نموذجًا حلقيًا — الأحدث (2026-12-01): دخل نموذج جديد واحد بصفة مسودة — الدخان (44)، حلقة AyahGuide ‏ABC/D/C′B′A′، المركز D ‏34–42، ونقطة التحول الآية 38 (بند قديم من جولة التخضير 2026-11-30، الحالة (أ)). سابقًا: …`

Tabel validasi ter-generate otomatis dari `RING_MODELS` (preseden gelombang
78–80) — mestinya menjadi 78 baris tanpa edit manual; verifikasi di harness.

## 7. Blok model lengkap (siap tempel — hasil render `models_qs44.py`)

> PERINGATAN PENYALINAN: blok di bawah ini di-render programatik dari
> `models_qs44.py` (nilai `ar` dari Tanzil). Bila koordinator menyalin dari
> berkas ini, jalankan verifikasi §8 sesudah apply; bila ada selisih byte
> pada `ar`, ambil ulang dari `hidden_files/model_qs44_block.js` (bukan dari
> ketikan tangan).

```js
      dukhan: {
        pivotIndex: 3,
        title: { id:"Struktur cermin — Ad-Dukhan (QS 44), AyahGuide: ABC/D/C′B′A′ — pusat D 34–42, titik balik ay. 38 (DRAF)", en:"Mirror structure — Ad-Dukhan (QS 44), AyahGuide: ABC/D/C′B′A′ — centre D 34–42, turning point v. 38 (DRAFT)", ar:"البنية المرآتية — الدخان (44)، AyahGuide: ‏ABC/D/C′B′A′ — المركز D ‏34–42، ونقطة التحول الآية 38 (مسودة)" },
        source: { id:"AyahGuide, «Surah Ad-Dukhan: Reflection & Tadabbur», ayahguide.com/surahs/ad-dukhan — dibaca langsung 2026-12-01 (perayapan 18:02 UTC): bagian «Ring Composition» verbatim + bagian «The Turning Point» (poros ay. 38) + judul-judul «Walking Through the Surah» mengonfirmasi tiap batas; halaman menyatakan «This is a tadabbur — a contemplative reflection. It is not a fatwā.»; tanpa nama penulis; status DRAF", en:"AyahGuide, 'Surah Ad-Dukhan: Reflection & Tadabbur', ayahguide.com/surahs/ad-dukhan — read directly 2026-12-01 (crawl 18:02 UTC): the 'Ring Composition' section verbatim + the 'Turning Point' section (pivot v. 38) + the 'Walking Through the Surah' headings confirm each boundary; the page states: 'This is a tadabbur — a contemplative reflection. It is not a fatwā.'; no author name; DRAFT status", ar:"AyahGuide، «Surah Ad-Dukhan: Reflection & Tadabbur»، ayahguide.com/surahs/ad-dukhan — مقروء مباشرة 2026-12-01 (الزحف 18:02 UTC): قسم «Ring Composition» حرفيًا + قسم «The Turning Point» (المحور الآية 38) + عناوين «Walking Through the Surah» تؤكد كل حد؛ والصفحة تصرح: «This is a tadabbur — a contemplative reflection. It is not a fatwā.»؛ وبلا اسم كاتب؛ والحالة مسودة" },
        modelNote: { id:"MASUK PROTOTIPE sebagai DRAF — status (a) dari putaran penghijauan 2026-11-30 (dossier penutup-hijau-44-85.md §1; sintesis penutup-hijau-cepat.md butir 7), kini diverifikasi ulang dari primer 2026-12-01. Skema: A 1–9 / B 10–16 / C 17–33 / D 34–42 (PUSAT) / C′ 43–50 / B′ 51–57 / A′ 58–59; titik balik ay. 38. CATATAN KEJUJURAN: (1) satu-satunya sumber adalah AyahGuide — tadabbur kontemplatif anonim, bukan otoritas ilmiah; tidak ada pembanding akademik independen untuk skema ini (Appendix A Farrin 2014 tidak memuat QS 44; belum ditemukan pembahasan Cuypers atas QS 44) — karena itu status tetap DRAF dan TIDAK naik ke TERVALIDASI; (2) jangkar leksikal terverifikasi dari teks Tanzil v1.1, bukan dari klaim halaman saja; (3) terjemahan ID/EN tiap segmen masih DRAF — dibaca dari Bimas Islam Kemenag (domain resmi) dan API alquran.cloud (en.sahih), belum dicek ke cetakan; (4) konteks keluarga: surah-surah Ha-Mim (QS 40–46), dan QS 44 adalah yang terpendek dan terpadat menurut AyahGuide — konteks, bukan bukti cincin. Peringatan Sinai (2017) atas metode cincin tetap berlaku.", en:"ENTERS THE PROTOTYPE as DRAFT — status (a) from the 2026-11-30 greening round (dossier penutup-hijau-44-85.md §1; synthesis penutup-hijau-cepat.md item 7), now re-verified from the primary source 2026-12-01. Scheme: A 1–9 / B 10–16 / C 17–33 / D 34–42 (CENTRE) / C′ 43–50 / B′ 51–57 / A′ 58–59; turning point v. 38. HONESTY NOTE: (1) the sole source is AyahGuide — anonymous contemplative tadabbur, not a scholarly authority; there is no independent academic corroboration for this scheme (Farrin 2014 Appendix A has no QS 44; no Cuypers treatment of QS 44 has been found) — hence the status stays DRAFT and does NOT rise to VALIDATED; (2) the lexical anchors are verified from the Tanzil v1.1 text, not from the page's claim alone; (3) the ID/EN translations of each segment remain DRAFT — read from Bimas Islam Kemenag (official domain) and the alquran.cloud API (en.sahih), not checked against print; (4) family context: the Ha-Mim surahs (40–46), of which QS 44 is the shortest and densest in AyahGuide's words — context, not ring evidence. Sinai's (2017) warning on the ring method still applies.", ar:"يدخل النموذج مسودةً — الحالة (أ) من جولة التخضير 2026-11-30 (ملف penutup-hijau-44-85.md §1؛ وخلاصة penutup-hijau-cepat.md، البند 7)، وقد أُعيد التحقق منه من الأوليات 2026-12-01. والمخطط: A ‏1–9 / B ‏10–16 / C ‏17–33 / D ‏34–42 (المركز) / C′ ‏43–50 / B′ ‏51–57 / A′ ‏58–59؛ ونقطة التحول الآية 38. وملاحظة صدق: (1) المصدر الوحيد AyahGuide — تدبر تأملي بلا اسم كاتب، لا سلطة علمية؛ ولا مقارنة أكاديمية مستقلة لهذا المخطط (الملحق A عند فارين 2014 لا يحوي سورة 44؛ ولم يُعثر على تناول لكويبرس لسورة 44) — ولذا تبقى الحالة مسودة ولا ترتقي إلى موثّقة؛ (2) والمراسي اللفظية موثّقة من نص تنزيل v1.1، لا من زعم الصفحة وحده؛ (3) وترجمتا ID/EN لكل مقطع ما زالتا مسودة — قُرئتا من Bimas Islam Kemenag (نطاق رسمي) ومن واجهة alquran.cloud ‏(en.sahih)، دون فحص للطبعة المطبوعة؛ (4) والسياق العائلي: الحواميم (السور 40–46)، وسورة 44 أقصرها وأكثفها عند AyahGuide — سياق لا دليل حلقة. وتحذير سيناي (2017) من منهج الحلقات سارٍ." },
        segments: [
          { pair:"A", lab:"A", ref:"44:1–9", mirror:6,
            theme:{ id:"A: Al-Qur'an turun pada Malam yang Diberkahi — sumpah demi Kitab yang jelas; manusia dalam keraguan, bermain-main", en:"A: the Qur'an descends on the Blessed Night — the oath by the clear Book; people in doubt, amusing themselves", ar:"A: القرآن ينزل في الليلة المباركة — القسم بالكتاب المبين؛ والناس في شك يلعبون" },
            ar:"حمٓ",
            trans:{ id:"“Ḥā Mīm. Demi Kitab (Al-Qur'an) yang jelas. Sesungguhnya Kami (mulai) menurunkannya pada malam yang diberkahi (Lailatulqadar). Sesungguhnya Kamilah pemberi peringatan; pada (malam itu) dijelaskan segala urusan yang penuh hikmah, (hal itu merupakan) urusan (yang besar) dari sisi Kami. Sesungguhnya Kamilah yang mengutus (para rasul) sebagai rahmat dari Tuhanmu. Sesungguhnya Dia Maha Mendengar lagi Maha Mengetahui, (yaitu) Tuhan langit dan bumi serta apa yang ada di antara keduanya jika kamu orang-orang yang yakin. Tidak ada tuhan selain Dia (yang) menghidupkan dan mematikan. (Dialah) Tuhanmu dan Tuhan nenek moyangmu terdahulu. Akan tetapi, mereka dalam keraguan; mereka bermain-main.” (1–9)", en:"“Ha, Meem. By the clear Book. Indeed, We sent it down during a blessed night. Indeed, We were to warn [mankind]. On that night is made distinct every precise matter — [every] matter [proceeding] from Us. Indeed, We were to send [a messenger] as mercy from your Lord. Indeed, He is the Hearing, the Knowing — Lord of the heavens and the earth and that between them, if you would be certain. There is no deity except Him; He gives life and causes death. [He is] your Lord and the Lord of your first forefathers. But they are in doubt, amusing themselves.” (1–9)", ar:"" },
            note:{ id:"Sisi A skema AyahGuide: pembuka dengan huruf muqaṭṭaʿah ḥā-mīm + sumpah demi Kitab yang jelas, lalu malam turunnya wahyu; segmen ditutup ay. 9 — manusia “dalam keraguan, bermain-main” (yalʿabūn), kata yang akan dijawab poros ay. 38 (lāʿibīn). Bingkai A↔A′: Kitab yang turun (ay. 2) ↔ Kitab yang dimudahkan (ay. 58).", en:"Side A of the AyahGuide scheme: it opens with the muqaṭṭaʿah letters ḥā-mīm + the oath by the clear Book, then the night of revelation; the segment closes at v. 9 — people “in doubt, amusing themselves” (yalʿabūn), the word the pivot at v. 38 will answer (lāʿibīn). The A↔A′ frame: the Book that descends (v. 2) ↔ the Book made easy (v. 58).", ar:"طرف A في مخطط AyahGuide: يفتتح بحرفي حم + القسم بالكتاب المبين، ثم ليلة نزول الوحي؛ ويُختم المقطع بالآية 9 — الناس «في شك يلعبون»، وهي لفظة يجيب عنها المحور في الآية 38 (لاعبين). والإطار A↔A′: الكتاب النازل (الآية 2) ↔ الكتاب الميسَّر (الآية 58)." } },
          { pair:"B", lab:"B", ref:"44:10–16", mirror:5,
            theme:{ id:"B: asap — hukuman dan tobat palsu: memohon diangkat, lalu kembali ingkar; hantaman besar menanti", en:"B: the smoke — punishment and false repentance: they beg for relief, then return to denial; the greatest assault awaits", ar:"B: الدخان — العذاب والتوبة الكاذبة: يستغيثون فيُرفع عنهم ثم يعودون؛ والبطشة الكبرى تنتظر" },
            ar:"فَٱرْتَقِبْ يَوْمَ تَأْتِى ٱلسَّمَآءُ بِدُخَانٍ مُّبِينٍ",
            trans:{ id:"“Maka, nantikanlah hari (ketika) langit mendatangkan kabut asap yang tampak jelas, (yang) meliputi manusia (durhaka). Ini adalah azab yang sangat pedih. (Mereka berdoa,) ‘Wahai Tuhan kami, lenyapkanlah azab itu dari kami. Sesungguhnya kami adalah orang-orang mukmin.’ Bagaimana mereka dapat menerima peringatan (setelah turun azab), padahal (sebelumnya) seorang Rasul (Nabi Muhammad) benar-benar telah datang kepada mereka (untuk) memberi penjelasan? Kemudian, mereka berpaling darinya dan berkata, ‘Dia (Nabi Muhammad) diajari (oleh orang lain) lagi gila.’ Sesungguhnya (kalau) Kami melenyapkan azab itu sebentar saja, pasti kamu akan kembali (ingkar). (Ingatlah) pada hari (ketika) Kami menghantam mereka dengan hantaman yang besar. Sesungguhnya Kami adalah pemberi balasan.” (10–16)", en:"“Then watch for the Day when the sky will bring a visible smoke, covering the people; this is a painful torment. [They will say], ‘Our Lord, remove from us the torment; indeed, we are believers.’ How will there be for them a reminder [at that time]? And there had come to them a clear Messenger. Then they turned away from him and said, ‘[He was] taught [and is] a madman.’ Indeed, We will remove the torment for a little. Indeed, you [disbelievers] will return [to disbelief]. The Day We will strike with the greatest assault, indeed, We will take retribution.” (10–16)", ar:"" },
            note:{ id:"Sisi B: asap (dukhan) yang memberi nama surah; tobat di bawah azab ditolak — dilegakan sebentar lalu kembali ingkar (ay. 15); ditutup hantaman besar (ay. 16). Cerminnya B′ (51–57): kelegaan yang diminta sementara di B, diberikan permanen di B′ — “tempat yang aman” (maqām amīn) dan “dengan aman” (āminīn, ay. 55). Catatan tafsir: AyahGuide mencatat perselisihan klasik soal asap — Ibnu Mas'ud (paceklik Quraisy) vs Ibnu Abbas (tanda Kiamat) — tidak diputuskan di sini.", en:"Side B: the smoke (dukhān) that names the surah; repentance under torment is refused — they are relieved a little, then return to denial (v. 15); it closes with the greatest assault (v. 16). Its mirror B′ (51–57): the relief begged for temporarily in B is given permanently in B′ — “a secure station” (maqām amīn) and “safe and secure” (āminīn, v. 55). A tafsir note: AyahGuide records the classical dispute over the smoke — Ibn Masʿūd (the Quraysh famine) vs Ibn ʿAbbās (a sign of the Hour) — not decided here.", ar:"طرف B: الدخان الذي سُمّيت به السورة؛ والتوبة تحت العذاب مرفوضة — يُرفع عنهم قليلًا ثم يعودون (الآية 15)؛ ويُختم بالبطشة الكبرى (الآية 16). ومرآته B′ ‏(51–57): الراحة المطلوبة مؤقتًا في B تُعطى دائمة في B′ — «مقام أمين» و«آمنين» (الآية 55). وملاحظة تفسيرية: يسجل AyahGuide الخلاف الكلاسيكي في الدخان — ابن مسعود (مجاعة قريش) وابن عباس (علامة الساعة) — دون حسم هنا." } },
          { pair:"C", lab:"C", ref:"44:17–33", mirror:4,
            theme:{ id:"C: Fir'aun — rasul yang mulia ditolak, laut dibelah, taman dan mata air ditinggalkan; langit-bumi tak menangisi mereka", en:"C: Pharaoh — the noble messenger rejected, the sea parted, gardens and springs left behind; heaven and earth wept not for them", ar:"C: فرعون — الرسول الكريم يُرفَض، والبحر يُفرَق، والجنات والعيون تُترَك؛ والسماء والأرض لا تبكيان عليهم" },
            ar:"وَلَقَدْ فَتَنَّا قَبْلَهُمْ قَوْمَ فِرْعَوْنَ وَجَآءَهُمْ رَسُولٌ كَرِيمٌ",
            trans:{ id:"“Sungguh, Kami benar-benar telah menguji kaum Fir'aun sebelum mereka dan telah datang (pula) seorang rasul yang mulia (Musa) kepada mereka: ‘Kembalikanlah kepadaku hamba-hamba Allah (Bani Israil). Sesungguhnya aku adalah utusan (Allah) yang dapat kamu percaya. Janganlah kamu menyombongkan diri terhadap Allah karena sesungguhnya aku datang kepadamu dengan membawa bukti yang nyata. Sesungguhnya aku berlindung kepada Tuhanku dan Tuhanmu dari ancamanmu untuk merajamku. Jika kamu tidak beriman kepadaku, biarkanlah aku (menyampaikan pesan-pesan Tuhanku).’ Kemudian, dia (Musa) berdoa kepada Tuhannya, ‘Sesungguhnya mereka ini adalah kaum pendurhaka.’ (Allah berfirman,) ‘Berjalanlah dengan hamba-hamba-Ku pada malam hari. Sesungguhnya kamu akan dikejar. Biarkanlah laut itu terbelah. Sesungguhnya mereka adalah bala tentara yang akan ditenggelamkan.’ Betapa banyak taman-taman dan mata-mata air yang mereka tinggalkan — kebun-kebun serta tempat-tempat kediaman yang indah, juga kesenangan-kesenangan yang dapat mereka nikmati di sana. Demikianlah (Allah menyiksa mereka). Kami wariskan (semua) itu kepada kaum yang lain. Langit dan bumi tidak menangisi mereka dan mereka pun tidak diberi penangguhan waktu. Sungguh, Kami benar-benar telah menyelamatkan Bani Israil dari siksaan yang menghinakan — (yaitu) dari (siksaan) Fir'aun. Sesungguhnya dia adalah orang yang sombong lagi termasuk orang-orang yang melampaui batas. Sungguh, dengan (dasar) pengetahuan, Kami pilih mereka di atas seluruh alam (semua bangsa pada masa itu). Telah Kami berikan kepada mereka sebagian tanda-tanda (kebesaran Kami) sesuatu yang di dalamnya terdapat cobaan yang nyata.” (17–33)", en:"“And We had already tried before them the people of Pharaoh, and there came to them a noble messenger, [saying], ‘Render to me the servants of Allah. Indeed, I am to you a trustworthy messenger,’ and [saying], ‘Be not haughty with Allah. Indeed, I have come to you with clear authority. And indeed, I have sought refuge in my Lord and your Lord, lest you stone me. But if you do not believe me, then leave me alone.’ And [finally] he called to his Lord that these were a criminal people. [Allah said], ‘Then set out with My servants by night. Indeed, you are to be pursued. And leave the sea in stillness. Indeed, they are an army to be drowned.’ How much they left behind of gardens and springs, and crops and noble sites, and comfort wherein they were amused. Thus. And We caused to inherit it another people. And the heaven and earth wept not for them, nor were they reprieved. And We certainly saved the Children of Israel from the humiliating torment — from Pharaoh. Indeed, he was a haughty one among the transgressors. And We certainly chose them by knowledge over [all] the worlds. And We gave them of signs that in which there was a clear trial.” (17–33)", ar:"" },
            note:{ id:"Sisi C: narasi Fir'aun, segmen terpanjang surah (17 ayat). Jangkar karīm — Musa “rasul yang mulia” (ay. 17) ↔ sarkasme ay. 49 (“al-ʿazīz al-karīm”); jangkar taman — “betapa banyak taman dan mata air yang mereka tinggalkan” (ay. 25) ↔ “di dalam taman-taman dan mata air” (ay. 52, B′). Ay. 26 menambah maqām karīm (tempat kediaman yang indah). Ay. 29 — “langit dan bumi tidak menangisi mereka” — frasa yang menurut AyahGuide unik di Qur'an; klaim keunikannya perlu dicek (QS44-D3). Cerminnya C′ (43–50): kehancuran historis Fir'aun ↔ kehancuran eskatologis orang sombong.", en:"Side C: the Pharaoh narrative, the surah's longest segment (17 verses). The karīm anchor — Moses the “noble messenger” (v. 17) ↔ the sarcasm of v. 49 (“al-ʿazīz al-karīm”); the gardens anchor — “how much they left behind of gardens and springs” (v. 25) ↔ “within gardens and springs” (v. 52, B′). Verse 26 adds maqām karīm (a noble abode). Verse 29 — “the heaven and earth wept not for them” — a phrase AyahGuide calls unique in the Qur'an; that uniqueness claim still needs checking (QS44-D3). Its mirror C′ (43–50): Pharaoh's historical destruction ↔ the eschatological destruction of the arrogant.", ar:"طرف C: قصة فرعون، أطول مقاطع السورة (17 آية)؛ والمرساة «كريم» — موسى «رسول كريم» (الآية 17) ↔ السخرية في الآية 49 («العزيز الكريم»)؛ ومرساة الجنات — «كم تركوا من جنات وعيون» (الآية 25) ↔ «في جنات وعيون» (الآية 52، في B′). وتضيف الآية 26 «مقام كريم». والآية 29 — «فما بكت عليهم السماء والأرض» — عبارة يزعم AyahGuide تفردها في القرآن؛ ويحتاج زعم التفرد إلى فحص (QS44-D3). ومرآته C′ ‏(43–50): هلاك فرعون التاريخي ↔ هلاك المتكبرين الأخروي." } },
          { pair:"D", lab:"D", ref:"44:34–42",
            theme:{ id:"Pusat D: tesis — penciptaan bukan main-main; Hari Pemisah adalah waktu yang dijanjikan bagi mereka semua", en:"Centre D: the thesis — creation is not in play; the Day of Separation is the appointed time for them all", ar:"المركز D: الأطروحة — الخلق ليس لعبًا؛ ويوم الفصل ميقاتهم أجمعين" },
            ar:"إِنَّ هَٰٓؤُلَآءِ لَيَقُولُونَ",
            trans:{ id:"“Sesungguhnya mereka itu pasti akan berkata, ‘Tidak ada (kematian) selain kematian di dunia ini dan kami tidak akan dibangkitkan. Datangkanlah nenek moyang kami jika kamu orang-orang yang benar.’ Apakah mereka yang lebih baik atau kaum Tubba‘ dan orang-orang yang sebelum mereka. Kami telah membinasakan mereka karena sesungguhnya mereka adalah para pendurhaka. Tidaklah Kami ciptakan langit, bumi, dan apa yang ada di antara keduanya secara main-main. Tidaklah Kami ciptakan keduanya, kecuali dengan hak. Akan tetapi, kebanyakan dari mereka tidak mengetahui. Sesungguhnya hari keputusan (hari Kiamat) itu adalah waktu yang dijanjikan bagi mereka semuanya, (yaitu) hari (ketika) seorang teman setia sama sekali tidak dapat memberi manfaat sedikit pun kepada teman lainnya dan mereka tidak akan mendapat pertolongan, kecuali orang yang diberi rahmat oleh Allah. Sesungguhnya Dialah Yang Maha Perkasa lagi Maha Penyayang.” (34–42)", en:"“Indeed, these [disbelievers] are saying, ‘There is not but our first death, and we will not be resurrected. Then bring [back] our forefathers, if you should be truthful.’ Are they better or the people of Tubba' and those before them? We destroyed them, [for] indeed, they were criminals. And We did not create the heavens and earth and that between them in play. We did not create them except in truth, but most of them do not know. Indeed, the Day of Judgement is the appointed time for them all — the Day when no relation will avail a relation at all, nor will they be helped — except those [believers] on whom Allah has mercy. Indeed, He is the Exalted in Might, the Merciful.” (34–42)", ar:"" },
            note:{ id:"POROS surah menurut AyahGuide: “The center is section D, ayahs 34–42. It carries the surah's thesis.” Titik balik ay. 38: “We did not create the heavens and the earth and what is between them in play” — “The pivot falls at ayah 38”. Ay. 38 menjawab ay. 9 (yalʿabūn ↔ lāʿibīn). Ay. 40 menamai Hari Pemisah (yawm al-faṣl) sebagai mīqāt mereka semua; ay. 41–42: tak ada penolong kecuali yang dirahmati Allah.", en:"The surah's PIVOT in AyahGuide: “The center is section D, ayahs 34–42. It carries the surah's thesis.” The turning point is v. 38: “We did not create the heavens and the earth and what is between them in play” — “The pivot falls at ayah 38”. Verse 38 answers v. 9 (yalʿabūn ↔ lāʿibīn). Verse 40 names the Day of Separation (yawm al-faṣl) as the appointed time for them all; vv. 41–42: no helper except those on whom Allah has mercy.", ar:"محور السورة عند AyahGuide: «The center is section D, ayahs 34–42. It carries the surah's thesis.» ونقطة التحول الآية 38: «وما خلقنا السماوات والأرض وما بينهما لاعبين» — «The pivot falls at ayah 38». وتجيب الآية 38 عن الآية 9 (يلعبون ↔ لاعبين). وتسمي الآية 40 يوم الفصل ميقاتهم أجمعين؛ والآيتان 41–42: لا ناصر إلا من رحمه الله." } },
          { pair:"C", lab:"C′", ref:"44:43–50", mirror:2,
            theme:{ id:"C′: orang sombong di neraka — Zaqqum, diseret ke tengah Jahim, “rasakanlah, engkau yang perkasa lagi mulia!”", en:"C′: the arrogant in Hell — Zaqqum, dragged to the midst of the Blaze, “taste! You are the honoured, the noble!”", ar:"C′: المتكبرون في جهنم — الزقوم، يُسحَبون إلى سواء الجحيم، «ذق إنك أنت العزيز الكريم!»" },
            ar:"إِنَّ شَجَرَتَ ٱلزَّقُّومِ",
            trans:{ id:"“Sesungguhnya pohon zaqum itu adalah makanan orang yang bergelimang dosa — (zaqum itu) seperti cairan tembaga yang mendidih di dalam perut, seperti mendidihnya air yang sangat panas. ‘Peganglah dia (wahai malaikat Zabaniyah), kemudian seretlah sampai ke tengah-tengah (neraka) Jahim. Kemudian, tuangkanlah di atas kepalanya azab berupa air yang sangat panas.’ (Dikatakan kepadanya,) ‘Rasakanlah! Sesungguhnya engkau (dalam kehidupan dunia) benar-benar (merasa sebagai orang) yang perkasa lagi mulia. Sesungguhnya (azab) ini adalah sesuatu yang selalu kamu ragukan.’” (43–50)", en:"“Indeed, the tree of zaqqum is food for the sinful. Like murky oil, it boils within bellies, like the boiling of scalding water. [It will be commanded], ‘Seize him and drag him into the midst of the Hellfire, then pour over his head from the torment of scalding water.’ [It will be said], ‘Taste! Indeed, you are the honored, the noble! Indeed, this is what you used to dispute.’” (43–50)", ar:"" },
            note:{ id:"Cermin C: Zaqqum — makanan orang berdosa, mendidih seperti cairan tembaga/air panas; perintah “pegang, seret ke tengah Jahim, tuangkan air panas ke atas kepalanya”; sarkasme ay. 49 “rasakanlah, engkau yang perkasa lagi mulia” — karīm yang sama dengan ay. 17, kini diputar menjadi ejekan. Ay. 50 menutup: “inilah yang dulu kamu ragukan”.", en:"Mirror of C: Zaqqum — food for the sinful, boiling like murky oil / scalding water; the command “seize him, drag him to the midst of the Blaze, pour scalding water over his head”; the sarcasm of v. 49, “taste! You are the honoured, the noble!” — the same karīm as v. 17, now turned into mockery. Verse 50 closes: “indeed, this is what you used to dispute.”", ar:"مرآة C: الزقوم — طعام الأثيم، يغلي كالمهل وكغلي الحميم؛ والأمر «خذوه فاعتلوه إلى سواء الجحيم، ثم صبوا فوق رأسه من عذاب الحميم»؛ وسخرية الآية 49 «ذق إنك أنت العزيز الكريم» — «كريم» نفسها من الآية 17، تنقلب هنا هزءًا. وتختم الآية 50: «إن هذا ما كنتم به تمترون»." } },
          { pair:"B", lab:"B′", ref:"44:51–57", mirror:1,
            theme:{ id:"B′: orang bertakwa di surga — tempat yang aman, taman dan mata air, sutra, tidak merasakan mati", en:"B′: the God-conscious in Paradise — a secure station, gardens and springs, silk, tasting no death", ar:"B′: المتقون في الجنة — مقام أمين، وجنات وعيون، وسندس وإستبرق، لا يذوقون فيها الموت" },
            ar:"إِنَّ ٱلْمُتَّقِينَ فِى مَقَامٍ أَمِينٍ",
            trans:{ id:"“Sesungguhnya orang-orang yang bertakwa berada dalam tempat yang aman — (yaitu) di dalam taman-taman dan mata-mata air. Mereka memakai sutra yang halus dan sutra yang tebal seraya (duduk) berhadapan. Demikianlah (keadaan penghuni surga) dan Kami menjadikan mereka berpasangan dengan bidadari yang bermata elok. Di dalamnya mereka dapat meminta segala macam buah-buahan dengan aman dan tenteram. Mereka tidak akan merasakan mati di dalamnya selain kematian pertama (di dunia). Allah melindungi mereka dari azab (neraka) Jahim sebagai karunia dari Tuhanmu. Itulah kemenangan yang sangat agung.” (51–57)", en:"“Indeed, the righteous will be in a secure place; within gardens and springs, wearing [garments of] fine silk and brocade, facing each other. Thus. And We will marry them to fair women with large, [beautiful] eyes. They will call therein for every [kind of] fruit — safe and secure. They will not taste death therein except the first death, and He will have protected them from the punishment of Hellfire, as bounty from your Lord. That is what is the great attainment.” (51–57)", ar:"" },
            note:{ id:"Cermin B: balasan orang bertakwa — maqām amīn (tempat aman, ay. 51), jannāt wa-ʿuyūn (ay. 52, jangkar persis ay. 25), sutra dan berhadapan (53), pasangan bidadari (54), buah-buahan dengan aman (55), jangkar rasa — “mereka tidak akan merasakan mati” (lā yadhūqūna, ay. 56) ↔ “rasakanlah” (dhūq, ay. 49). Ditutup “itulah kemenangan yang sangat agung” (ay. 57).", en:"Mirror of B: the reward of the God-conscious — maqām amīn (a secure station, v. 51), jannāt wa-ʿuyūn (v. 52, the exact anchor of v. 25), silk and facing each other (53), fair companions (54), fruit in safety (55), the tasting anchor — “they will not taste death” (lā yadhūqūna, v. 56) ↔ “taste!” (dhūq, v. 49). It closes with “that is what is the great attainment” (v. 57).", ar:"مرآة B: جزاء المتقين — مقام أمين (الآية 51)، وجنات وعيون (الآية 52، المرساة الحرفية للآية 25)، وسندس وإستبرق متقابلين (53)، وحور عين (54)، وفاكهة بآمنين (55)، ومرساة الذوق — «لا يذوقون فيها الموت» (الآية 56) ↔ «ذق» (الآية 49). ويُختم بـ«ذلك هو الفوز العظيم» (الآية 57)." } },
          { pair:"A", lab:"A′", ref:"44:58–59", mirror:0,
            theme:{ id:"A′: Al-Qur'an dimudahkan dalam bahasamu — tunggulah, mereka pun menunggu", en:"A′: the Qur'an made easy in your tongue — so watch; they too are watching", ar:"A′: القرآن مُيسَّر بلسانك — فارتقب إنهم مرتقبون" },
            ar:"فَإِنَّمَا يَسَّرْنَٰهُ بِلِسَانِكَ لَعَلَّهُمْ يَتَذَكَّرُونَ",
            trans:{ id:"“Sesungguhnya Kami telah memudahkannya (Al-Qur'an) dengan bahasamu (Arab) supaya mereka mendapat pelajaran. Maka, tunggulah (kehancuran mereka)! Sesungguhnya mereka itu (juga sedang) menunggu.” (58–59)", en:"“And indeed, We have eased the Qur'an in your tongue that they might be reminded. So watch, [O Muhammad]; indeed, they are watching [for your end].” (58–59)", ar:"" },
            note:{ id:"Cermin A: surah ditutup dengan Kitab itu sendiri — “Kami memudahkannya dengan bahasamu” (ay. 58) menjawab sumpah “demi Kitab yang jelas” (ay. 2); kata terakhir murtaqibūn (ay. 59) menjawab fartaqib (ay. 10): Nabi menunggu, mereka pun menunggu. Cincin tertutup; status tetap DRAF.", en:"Mirror of A: the surah closes with the Book itself — “We have eased it in your tongue” (v. 58) answers the oath “by the clear Book” (v. 2); the last word murtaqibūn (v. 59) answers fartaqib (v. 10): the Prophet watches, and they too watch. The ring closes; its status remains DRAFT.", ar:"مرآة A: تُختم السورة بالكتاب نفسه — «فإنما يسرناه بلسانك» (الآية 58) تجيب القسم «والكتاب المبين» (الآية 2)؛ والكلمة الأخيرة «مرتقبون» (الآية 59) تجيب «فارتقب» (الآية 10): النبي يرتقب، وهم يرتقبون. والحلقة تُغلق؛ والحالة تبقى مسودة." } }
        ]
      },
```

## 8. Verifikasi yang sudah lolos (sesi ini)

1. AyahGuide dibaca langsung 2026-12-01 (perayapan 18:02 UTC): skema “Ring
   Composition” verbatim = dossier pendahulu; poros ay. 38 dari bagian
   “The Turning Point”; tiap batas dikonfirmasi independen oleh judul
   “Walking Through the Surah”.
2. Tanzil v1.1: QS 44 = 59 ayat; SHA-256 berkas sama dengan hash tercatat
   dossier QS 50 (`4b91f9e6…22e26f`); cakupan segmen 1–59 lengkap tanpa
   celah/tumpang tindih (programatik).
3. Jangkar leksikal: 12 pengecekan fragmen substring terhadap Tanzil — semua OK
   (§2.2; termasuk tambahan lab *fartaqib/murtaqibūn* dan *maqām karīm*).
4. Blok JS: `node` syntax check lolos (44 baris); cermin involusi OK
   (0↔6, 1↔5, 2↔4, pivot 3 = D); semua field `theme`/`trans`/`note`/
   `title`/`source`/`modelNote` terisi ID/EN/AR (`trans.ar` kosong mengikuti
   preseden); 7/7 nilai `ar` byte-identik dengan Tanzil (sesudah lepas
   basmalah 44:1 dan penanda rubʿ 44:17).
5. **Verifikasi salinan dossier: LOLOS.** Blok §7 di-diff programatik terhadap
   `hidden_files/model_qs44_block.js` (hasil render `models_qs44.py`) —
   **identik byte-per-byte**; ketujuh nilai `ar` di dalam dossier juga
   dibandingkan langsung dengan berkas Tanzil — **7/7 byte-identik**.

### Daftar periksa koordinator (sebelum/sesudah apply)

- [ ] Backup pra-edit `index.html` (preseden gelombang 78–80).
- [ ] Apply lewat skrip bera-assertion (bukan ketik tangan); `node --check`
      pada blok `<script>` utuh sesudah edit.
- [ ] Harness: 78 model; `dukhan` di `RING_MODELS` + `MODEL_NAMES` +
      `RING_FOR_SURAH[44]`; tombol + kunci `btnDukhan` di ketiga dict;
      tiling QS 44 = 1–59; cermin involusi; `pivotIndex` 3; hitungan
      `<b>78</b>`; tidak ada sisa “77 model”; tabel validasi 78 baris.
- [ ] Render check: model `dukhan` me-render 7 baris / 1 pivot; model lama
      (khususnya `buruj`/`burujAyahGuide` tetangga) tetap identik dengan backup.
- [ ] Catat hasil apply + nomor backup di dossier ini atau di berkas gelombang.

## 9. Sumber

- AyahGuide, “Surah Ad-Dukhan: Reflection & Tadabbur”,
  https://www.ayahguide.com/surahs/ad-dukhan (dibaca langsung 2026-12-01).
- Tanzil Project, *Tanzil Quran Text (Uthmani, Version 1.1)* — berkas lokal
  `hidden_files/tanzil/quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`).
- Bimas Islam Kemenag, *Al-Qur'an dan Terjemahannya: Edisi Penyempurnaan 2019* —
  https://bimasislam.kemenag.go.id/al-quran/ad-dukhan (dibaca langsung 2026-12-01).
- Saheeh International (EN) — https://api.alquran.cloud/v1/surah/44/en.sahih
  (dibaca langsung 2026-12-01).
- Pendahulu: `hidden_files/dossier-geometri-model-lain-2.md` §2.10 (QS 44, status
  (b)); `hidden_files/penutup-hijau-44-85.md` §1 (verifikasi baris pertama,
  (b) → (a)); `hidden_files/penutup-hijau-cepat.md` butir 7.
- Standar: `standar-korpus.md` §1–§2 (Tanzil; Kemenag 2019 + Saheeh), §9/§9A
  (ambang validasi; AyahGuide anonim = DRAF), §10 butir 3 (edisi Saheeh DRAF).
- Format model: `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html`
  (entri `burujAyahGuide`, baris ~2505; hitungan 77 model) — hanya dibaca
  sebagai referensi format; tidak diedit.
