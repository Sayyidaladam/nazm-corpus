# Instruksi edit prototipe — QS 51 adh-Dhariyat, model Farahi (1 model sekuensial) — UNTUK PARENT (artifact.edit)

**Status:** blok model SUDAH dibangun + terverifikasi penuh (lihat bawah). **Penyisipan ke
prototipe BELUM dilakukan.** Tidak ada build yang sedang berjalan (artifact.status:
build null, live v55 = cek atestasi al-Biqa'i QS 68, tanpa perubahan hitungan).
Terapkan 7 edit di bawah via `artifact.edit` pada artefak slug
`prototipe-geometri-al-qur-an`. JANGAN edit `index.html` langsung.

**Keputusan pengguna:** Opsi A, 2026-12-01 11:51 PST, §9A butir 26 — model sekuensial
terpisah, TERVALIDASI (atribusi), pivotIndex −1, label "BUKAN cincin".

**Berkas blok (siap sisip):** `~/workspace/goals/qur-an-corpus-lab/hidden_files/model_qs51_farahi_block.js`
(38.426 byte; 1 kunci: `dharriyatFarahi`; format sama persis dengan
`model_qs75_sra_block.js` — key, `pivotIndex`, `title`/`source`/`modelNote` trilingual
id/en/ar, `segments` dengan `pair`/`lab`/`ref`/`mirror`/`theme`/`ar`/`trans`/`note`).
Sumber: `~/workspace/goals/qur-an-corpus-lab/hidden_files/dossier-qs51-farahi.md`
(236 baris) — semua rentang, fungsi bagian, ʿamūd, dan catatan kejujuran dari dossier itu.

**PERINGATAN KUNCI QS 51:** kunci model QS 51 yang sudah ada di prototipe (model utama
Farrin + varian SRA) TIDAK ditemukan di dossier mana pun — konvensi (`dharriyat` /
`dharriyatSRA`, mengikuti `qiyamah`/`qiyamahSRA`) belum terkonfirmasi. **Builder WAJIB
mengonfirmasi kunci aktual kedua model QS 51 dari sumber prototipe sebelum
mengedit**, dan memakai kunci aktual itu untuk Edit 1 (penempatan), Edit 2, Edit 4,
Edit 5, dan Edit 7. Jangan menebak kunci.

**PERINGATAN HITUNGAN:** hero saat ini **103** (QS 57 mendarat 2026-12-01 11:51 PST;
cek atestasi al-Biqa'i v55 tidak mengubah hitungan; tidak ada build penambah model
yang mendarat sesudahnya). Edit ini menambah **+1 → 104**. Builder WAJIB mengonfirmasi
angka hero saat ini dari sumber sebelum mengubah: bila hero menunjukkan angka lain
(N), pakai N+1 untuk semua lokasi hitungan dan laporkan selisihnya dalam hasil build.

---

## Edit 1 — Sisipkan model `dharriyatFarahi` (setelah model QS 51 terakhir, sebelum model QS 52)

Sisipkan **seluruh isi `model_qs51_farahi_block.js` verbatim** (sudah berakhiran `      },`)
tepat setelah blok model QS 51 terakhir (model SRA — kunci aktual dikonfirmasi dari
sumber) dan sebelum blok model QS 52 (At-Tur). Model baru: 7 segmen S1–S7
(1–14 / 15–19 / 20–23 / 24–37 / 38–46 / 47–51 / 52–60), `pivotIndex: -1`,
`mirror` = indeks sendiri (tidak ada pasangan — preseden `maarij` QS 70).

## Edit 2 — `MODEL_NAMES` (tambah 1 entri setelah entri QS 51 yang sudah ada)

Setelah entri QS 51 terakhir, tambahkan:
`dharriyatFarahi:"Adh-Dhariyat (51) — Farahi, nazm linear 7 bagian — BUKAN cincin (TERVALIDASI atribusi)"`

## Edit 3 — `RING_FOR_SURAH[51]` — TIDAK BERUBAH

Tetap memetakan ke model utama Farrin QS 51. Jangan ubah.

## Edit 4 — Tombol model (setelah tombol QS 51 terakhir, sebelum tombol QS 52)

Tambahkan tepat sesudah tombol QS 51 terakhir:
```
          <button type="button" data-model="dharriyatFarahi" aria-pressed="false" data-i18n="btnDharriyatFarahi">Adh-Dhariyat (51) — Farahi, nazm linear 7 bagian — BUKAN cincin (TERVALIDASI atribusi)</button>
```

## Edit 5 — Label tombol i18n (3 bahasa; sisipkan sesudah entri tombol QS 51 di tiap objek I18N)

- ID: `, btnDharriyatFarahi: "Adh-Dhariyat (51) — Farahi, nazm linear 7 bagian — BUKAN cincin (TERVALIDASI atribusi)"`
- EN: `, btnDharriyatFarahi: "Adh-Dhariyat (51) — Farahi, linear nazm in 7 sections — NOT a ring (VALIDATED attribution)"`
- AR: `, btnDharriyatFarahi: "الذاريات (51) — فراهي، نظم خطي في 7 أقسام — ليست حلقة (النسبة موثّقة)"`

## Edit 6 — Hitungan model 103 → 104 (semua kemunculan hitungan)

| Lokasi | Lama | Baru |
|---|---|---|
| Hero stat `<b>103</b>` | `<b>103</b>` | `<b>104</b>` |
| HTML + I18N id `mmSub` | `dan 103 model cincin per surah (Bagian 1)` | `dan 104 model cincin per surah (Bagian 1)` |
| SVG + I18N id `mmEsub` | `103 model di Bagian 1 — klik untuk membuka` | `104 model di Bagian 1 — klik untuk membuka` |
| HTML + I18N id `laySub` | `tidak masuk hitungan 103 model di Bagian 1` | `tidak masuk hitungan 104 model di Bagian 1` |
| HTML + I18N id `layFoot` | `tabel itu khusus untuk 103 model cincin` | `tabel itu khusus untuk 104 model cincin` |
| I18N en `mmSub` | `the 103 per-surah ring models` | `the 104 per-surah ring models` |
| I18N en `mmEsub` | `103 models in Section 1 — click to open` | `104 models in Section 1 — click to open` |
| I18N en `laySub` | `not counted among the 103 models in Section 1` | `not counted among the 104 models in Section 1` |
| I18N en `layFoot` | `covers only the 103 ring models` | `covers only the 104 ring models` |
| I18N ar `mmSub` | `النماذج الحلقية الـ103 لكل سورة` | `النماذج الحلقية الـ104 لكل سورة` |
| I18N ar `mmEsub` | `103 نموذجًا في القسم 1 — انقر للفتح` | `104 نموذجًا في القسم 1 — انقر للفتح` |
| I18N ar `laySub` | `ولا تدخل في عدّ النماذج الـ103 في القسم 1` | `ولا تدخل في عدّ النماذج الـ104 في القسم 1` |
| I18N ar `layFoot` | `لأنه خاص بالنماذج الحلقية الـ103` | `لأنه خاص بالنماذج الحلقية الـ104` |

### 6b — Teks `stat1` "terbaru" (ganti kalimat pembuka saja, sampai "Sebelumnya: " / "Previously: " / "وقبل ذلك: "; sisanya dipertahankan — teks QS 57 tetap sebagai "Sebelumnya: ...")

- ID — baru: `model cincin — terbaru (2026-12-01): 1 model baru masuk — QS 51 Adh-Dhariyat, Farahi: nazm linear 7 bagian (TERVALIDASI atribusi) — BUKAN cincin: 1–14 / 15–19 / 20–23 / 24–37 / 38–46 / 47–51 / 52–60, ʿamūd pembalasan, ayat tesis 51:5; tujuh rentangnya identik dengan varian SRA (SRA memasang cermin, Farahi sekuensial); batas 37|38 kini punya dua saksi (Farahi + SRA) melawan Farrin — Farrin tetap TERVALIDASI sebagai atribusi. Sebelumnya: `
  (Teks statis HTML memakai teks ID yang sama — terapkan penggantian yang sama di sana.)
- EN — baru: `ring models — newest (2026-12-01): 1 new model entered — QS 51 Adh-Dhariyat, Farahi: linear nazm in 7 sections (VALIDATED attribution) — NOT a ring: 1–14 / 15–19 / 20–23 / 24–37 / 38–46 / 47–51 / 52–60, ʿamūd of retribution, thesis verse 51:5; its seven ranges are identical to the SRA variant (the SRA mirrors, Farahi sequences); boundary 37|38 now has two witnesses (Farahi + SRA) against Farrin — Farrin stays VALIDATED as attribution. Previously: `
- AR — baru: `نموذجًا حلقيًا — الأحدث (2026-12-01): دخل نموذج جديد واحد — سورة 51 الذاريات، فراهي: نظم خطي في 7 أقسام (النسبة موثّقة) — ليست حلقة: 1–14 / 15–19 / 20–23 / 24–37 / 38–46 / 47–51 / 52–60، والعمود الجزاء، وآية الأطروحة 51:5؛ ومدى أقسامها السبعة مطابق لصيغة SRA (‏SRA تضع مرآة، وفراهي يضع تتابعًا)؛ والحد 37|38 صار له شاهدان (فراهي + ‏SRA) ضد فارين — ويبقى فارين موثّقًا نسبةً. وقبل ذلك: `

## Edit 7 — Catatan silang WAJIB (tambahkan di AKHIR modelNote, ketiga bahasa; JANGAN ubah status/rentang/pivot model Farrin atau SRA)

### 7a — Di modelNote model utama Farrin QS 51 (kunci aktual dikonfirmasi dari sumber)

- ID: `CATATAN SILANG (2026-12-01, §9A butir 26): batas 37|38 kini punya DUA saksi independen — Farahi (model sekuensial dharriyatFarahi, TERVALIDASI atribusi) dan SRA (varian Asnawi dkk. 2023) — yang keduanya memisahkan 24–37 dari 38–46, melawan pembagian Farrin yang menempatkan 37|38 di dalam B 24–46. Farrin TETAP TERVALIDASI sebagai atribusi: inilah yang ditulis Farrin (Appendix A). Sengketa ini dicatat, bukan diputuskan.`
- EN: `CROSS-NOTE (2026-12-01, §9A item 26): boundary 37|38 now has TWO independent witnesses — Farahi (sequential model dharriyatFarahi, VALIDATED attribution) and the SRA (Asnawi et al. 2023 variant) — both separating 24–37 from 38–46, against Farrin's division, which places 37|38 inside B 24–46. Farrin stays VALIDATED as attribution: that is what Farrin wrote (Appendix A). This dispute is recorded, not decided.`
- AR: `ملاحظة متقاطعة (2026-12-01، البند 26 من §9A): الحد 37|38 صار له شاهدان مستقلان — فراهي (النموذج المتتابع dharriyatFarahi، النسبة موثّقة) وSRA (صيغة أسناوي وآخرين 2023) — وكلاهما يفصل 24–37 عن 38–46، ضد تقسيم فارين الذي يضع 37|38 داخل B ‏24–46. ويبقى فارين موثّقًا نسبةً: فهذا ما كتبه فارين (الملحق أ). وهذا النزاع مسجَّل لا محسوم.`

### 7b — Di modelNote varian SRA QS 51 (kunci aktual dikonfirmasi dari sumber)

- ID: `CATATAN SILANG (2026-12-01, §9A butir 26): tujuh rentang bagian model ini IDENTIK dengan tujuh bagian Farahi (model sekuensial dharriyatFarahi, TERVALIDASI atribusi) — SRA memasang hubungan cermin di atas pembagian itu, Farahi memasang hubungan sekuensial; sepakat soal rentang, berbeda soal relasi. Masalah 15–19 'tanpa pasangan' pada pemetaan aksial model ini terjelaskan oleh Farahi: dalam pembacaan sekuensial 15–19 berfungsi sebagai kontras terhadap 8–14 (ganjaran mukmin vs nasib pendusta) dan tidak butuh pasangan cermin. Batas internal 4|5 TETAP DRAF (§9A butir 13): Farahi tidak memberi bukti baru (Bagian 1 Farahi = 1–14 utuh); al-Biqa'i malah mengikat 1–5 sebagai satu kesatuan retoris.`
- EN: `CROSS-NOTE (2026-12-01, §9A item 26): the seven section ranges of this model are IDENTICAL to Farahi's seven sections (sequential model dharriyatFarahi, VALIDATED attribution) — the SRA puts a mirror relation on that division, Farahi puts a sequential relation; agreement on ranges, disagreement on relations. The 15–19 'unpaired' problem in this model's axial mapping is explained by Farahi: in the sequential reading 15–19 functions as a contrast to 8–14 (the believers' reward vs the deniers' fate) and needs no mirror pair. The internal boundary 4|5 stays DRAFT (§9A item 13): Farahi gives no new evidence (Farahi's Section 1 = 1–14 whole); al-Biqa'i even binds 1–5 as one rhetorical unit.`
- AR: `ملاحظة متقاطعة (2026-12-01، البند 26 من §9A): مدى الأقسام السبعة لهذا النموذج مطابق لأقسام فراهي السبعة (النموذج المتتابع dharriyatFarahi، النسبة موثّقة) — فـSRA تضع علاقة مرآة على التقسيم نفسه، وفراهي يضع علاقة متتابعة؛ اتفاق على المدى واختلاف على العلاقة. ومشكلة 15–19 «بلا زوج» في التخطيط المحوري لهذا النموذج يفسرها فراهي: في القراءة المتتابعة تعمل 15–19 مقابلةً للآيات 8–14 (جزاء المؤمنين مقابل مصير المكذبين) ولا تحتاج زوجًا مرآتيًا. والحد الداخلي 4|5 يبقى مسودة (البند 13 من §9A): ففراهي لا يقدم دليلًا جديدًا (القسم 1 عند فراهي = 1–14 كاملًا)؛ بل البقاعي يربط 1–5 وحدة بلاغية واحدة.`

### 7c — Larangan

- Jangan ubah status model Farrin atau SRA (Farrin tetap TERVALIDASI atribusi; SRA tetap DRAF).
- Jangan ubah rentang, pivot, atau teks Arab/terjemahan model mana pun.
- Jangan tulis pasangan cermin "menurut Farahi"; jangan tampilkan 51:5 sebagai "pusat".
- Batas internal 4|5 tetap DRAF di semua model (§9A butir 13).

---

## Verifikasi pasca-edit (wajib dilaporkan)

- node --check lolos.
- Hero menampilkan 104 (atau N+1 bila angka awal bukan 103 — laporkan).
- Tombol `dharriyatFarahi` tampil dan membuka model (7 segmen, pivotIndex −1).
- Kunci model QS 51 aktual yang dipakai dilaporkan (konfirmasi dari sumber).
- Model lain tidak berubah (khususnya model Farrin + SRA QS 51 selain dua catatan silang di atas).
- `RING_FOR_SURAH[51]` tetap ke model utama Farrin.

## Hasil verifikasi blok (sudah lolos — tidak perlu diulang, kecuali cek akhir pasca-edit)

- `node --check` pada berkas terbungkus (`const RING_MODELS = { … };`): **OK**; node mengeksekusi:
  key `dharriyatFarahi`, 7 segmen. (Catatan: `node --check` langsung pada berkas blok
  GAGAL seperti pada `model_qs75_sra_block.js` — berkas blok adalah fragmen, bukan
  skrip utuh; cek terbungkus adalah cara yang benar.)
- Struktur: 1 kunci (`dharriyatFarahi`); `pivotIndex` −1; semua `title`/`source`/
  `modelNote`/`theme`/`trans`/`note` trilingual id/en/ar lengkap; label "BUKAN cincin"
  di judul; `mirror` = indeks sendiri (7/7).
- Tiling: 1–14 / 15–19 / 20–23 / 24–37 / 38–46 / 47–51 / 52–60 = 60/60 tanpa
  tumpang-tindih dan tanpa celah.
- Hash SHA-256 `ar` vs Tanzil v1.1: **7/7** field byte-identik (hash cocok dengan
  dossier §3): 51:1 `0f2c3c84e706ce34`, 51:15 `c30b617c04b8d9ac`, 51:20 `2dcd5300446ba014`,
  51:24 `84bb2bd31e31cda9`, 51:38 `39fd7e820a4aa880`, 51:47 `e9bf558c749bdd13`,
  51:52 `f8232e66e21e44a2`. Konvensi lab terverifikasi vs blok QS 57 + QS 75: `ar`
  ayat pertama surah MEMAKAI prefiks basmalah mentah dari baris Tanzil (hash 51:1
  adalah hash baris penuh termasuk basmalah — upaya awal menghapus basmalah sempat
  gagal dan sudah dikoreksi).
- Terjemahan: ID Kemenag 2019 (QuranEnc v1.0.1, dibaca 2026-12-01 dari awqatly.com;
  typo halaman "bekata" di ay. 29 dikoreksi menjadi "berkata"; penanda catatan kaki
  811)/812)/813)/814) dihapus), EN Saheeh International (alquran.cloud `en.sahih`,
  dibaca 2026-12-01); 7/7 pasangan trans, rentang benar; keduanya DRAF (cek cetakan)
  — dinyatakan di modelNote trilingual.
- modelNote memuat: ʿamūd pembalasan + ayat tesis 51:5 (di DALAM Bagian 1, bukan
  tengah surah); larangan menampilkan 51:5 sebagai pusat; perbandingan 6 butir vs
  Farrin/SRA; SATU butir DRAF (naskah Urdu asli Majmūʿah hlm. 93–145 / Dalāʾil
  al-Niẓām belum dibaca langsung); larangan label "Farahi–Islahi" untuk QS 51;
  peringatan Sinai 2017.
