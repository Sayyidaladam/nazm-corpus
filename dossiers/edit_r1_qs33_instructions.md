# Instruksi edit prototipe — R1 QS 33 al-Ahzab (2 sub-model mikro) — UNTUK PARENT (artifact.edit)

**Status:** blok model SUDAH dibangun + terverifikasi penuh (lihat bawah). **Penyisipan ke
prototipe BELUM dilakukan** — JANGAN edit `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html`
langsung; terapkan edit di bawah via `artifact.edit` pada artefak slug `prototipe-geometri-al-qur-an`.

**Berkas blok (siap sisip):** `~/workspace/goals/qur-an-corpus-lab/hidden_files/model_qs33_micro_block.js`
(43.903 byte; 2 kunci: `ahzabBattle`, `ahzabKeluarga`; format sama persis dengan
`model_qs57_block.js` — key, `pivotIndex`, `title`/`source`/`modelNote` trilingual id/en/ar,
`segments` dengan `pair`/`lab`/`ref`/`mirror`/`theme`/`ar`/`trans`/`note`).

**PERHATIAN NAMA KUNCI (koreksi terhadap tugas):** prototipe TIDAK punya kunci `ahzab`.
Kunci yang ada adalah `ahzab2` (MODEL UTAMA Skema 2 Kiradoh), `ahzab1` (varian Skema 1 Samin),
`ahzabWak` (varian W–AK). Semua operasi catatan di bawah memakai nama kunci itu.
`RING_FOR_SURAH[33]` saat ini `"ahzab2"` — **TIDAK BERUBAH** (sub-model tidak mengubahnya).

**TIDAK ADA perubahan hitungan model dalam berkas ini** — hitungan ditangani terpusat
oleh parent. Jangan ubah angka model, hero stat, atau teks `stat1` di sini.

**Sumber:** `hidden_files/verifikasi-diagram-ho-33-61-70-71-75-76-85.md` §3.1 dan §4 R1
(diagram heavenlyorder.app/surah/33 dibaca visual 2026-12-01).

---

## Edit 1 — Sisipkan kedua sub-model (setelah `ahzabWak`, sebelum `qalam`)

Anchor lama (unik — akhir blok `ahzabWak`):
```
        ]
      },
      qalam: {
```
Ganti menjadi: `        ]\n      },\n` + **seluruh isi `model_qs33_micro_block.js`** (verbatim, sudah
berakhiran `      },\n`) + `      qalam: {`.

## Edit 2 — `MODEL_NAMES` (tambah 2 entri setelah `ahzabWak`)

Lama: `ahzabWak:"Al-Ahzab (33) — varian W–AK (DRAF)", qalam:`
Baru: `ahzabWak:"Al-Ahzab (33) — varian W–AK (DRAF)", ahzabBattle:"Al-Ahzab (33) — sub-model Micro Ring “The Battle” 9–27, pusat 21 (DRAF)", ahzabKeluarga:"Al-Ahzab (33) — sub-model Micro Mirror “Prophet's Family” 53–59, tanpa pusat (DRAF)", qalam:`

## Edit 3 — `RING_FOR_SURAH[33]`

**TIDAK ADA PERUBAHAN.** Nilai saat ini `33:"ahzab2"` tetap. (Tugas menyebut `"ahzab"`;
kunci itu tidak ada di prototipe — yang benar `ahzab2`.)

## Edit 4 — Tombol model (tepat setelah tombol `ahzabWak`, baris 591)

Lama:
`<button type="button" data-model="ahzabWak" aria-pressed="false" data-i18n="btnAhzabWak">Al-Ahzab (33) — varian W–AK: cermin W–AK, pusat AK/AK′ 41–44 (DRAF)</button>`
Baru: tombol lama + 2 tombol berikut (tepat sesudahnya):
```
          <button type="button" data-model="ahzabBattle" aria-pressed="false" data-i18n="btnAhzabBattle">Al-Ahzab (33) — sub-model Micro Ring “The Battle” 9–27, pusat ay. 21 (DRAF)</button>
          <button type="button" data-model="ahzabKeluarga" aria-pressed="false" data-i18n="btnAhzabKeluarga">Al-Ahzab (33) — sub-model Micro Mirror “Prophet's Family” 53–59, tanpa pusat (DRAF)</button>
```

## Edit 5 — Label tombol i18n (3 bahasa; sisipkan sesudah entri `btnAhzabWak` di tiap objek I18N)

- ID (sesudah `btnAhzabWak: "Al-Ahzab (33) — varian W–AK: cermin W–AK, pusat AK/AK′ 41–44 (DRAF)"`):
  `, btnAhzabBattle: "Al-Ahzab (33) — sub-model Micro Ring “The Battle” 9–27, pusat ay. 21 (DRAF)", btnAhzabKeluarga: "Al-Ahzab (33) — sub-model Micro Mirror “Prophet's Family” 53–59, tanpa pusat (DRAF)"`
- EN (sesudah `btnAhzabWak: "Al-Ahzab (33) — variant W–AK: W–AK mirror, centre AK/AK′ 41–44 (DRAFT)"`):
  `, btnAhzabBattle: "Al-Ahzab (33) — “The Battle” micro-ring sub-model 9–27, centre v. 21 (DRAFT)", btnAhzabKeluarga: "Al-Ahzab (33) — “Prophet's Family” micro-mirror sub-model 53–59, no centre (DRAFT)"`
- AR (sesudah `btnAhzabWak: "الأحزاب (33) — صيغة W–AK: مرآة W–AK، المركز AK/AK′ ‏41–44 (مسودة)"`):
  `, btnAhzabBattle: "الأحزاب (33) — الحلقة المصغرة «The Battle» ‏9–27، المركز الآية 21 (مسودة)", btnAhzabKeluarga: "الأحزاب (33) — المرآة المصغرة «Prophet's Family» ‏53–59، بلا مركز (مسودة)"`

## Edit 6 — Tambahkan kalimat konfirmasi aplikasi ke modelNote `ahzab2` dan `ahzab1`

Tempelkan di AKHIR tiap bahasa modelNote yang bersangkutan, setelah kalimat penutup yang
sama pada ketiganya: `…Skema 1 vs Skema 2 sepakat pada 13 batas internal yang sama (awal segmen:
1, 4, 9, 28, 36, 41, 45, 49, 53, 60, 69, 70, 72).` (dan padanannya EN/AR — akhir modelNote
`ahzab2` dan `ahzab1` identik pada kalimat ini; diverifikasi 2026-12-01).

### 6a — modelNote `ahzab2` (MODEL UTAMA Skema 2 Kiradoh)

- ID — tambah: ` KONFIRMASI APLIKASI (2026-12-01): Ring Structure V1 di heavenlyorder.app/surah/33 terkonfirmasi identik 25/25 segmen dengan skema ini, dari diagram aplikasi yang dibaca visual 2026-12-01.`
- EN — tambah: ` APP CONFIRMATION (2026-12-01): the Ring Structure V1 at heavenlyorder.app/surah/33 is confirmed identical to this scheme in 25/25 segments, from the app diagram read visually on 2026-12-01.`
- AR — tambah: ` تأكيد التطبيق (2026-12-01): البنية الحلقية V1 في heavenlyorder.app/surah/33 مطابقة لهذا المخطط في 25/25 مقطعًا، من مخطط التطبيق المقروء بصريًّا في 2026-12-01.`

### 6b — modelNote `ahzab1` (varian Skema 1 Samin)

- ID — tambah: ` KONFIRMASI APLIKASI (2026-12-01): Thematic Summary di heavenlyorder.app/surah/33 terkonfirmasi identik 17/17 segmen dengan skema ini, dari diagram aplikasi yang dibaca visual 2026-12-01.`
- EN — tambah: ` APP CONFIRMATION (2026-12-01): the Thematic Summary at heavenlyorder.app/surah/33 is confirmed identical to this scheme in 17/17 segments, from the app diagram read visually on 2026-12-01.`
- AR — tambah: ` تأكيد التطبيق (2026-12-01): الملخص الموضوعي في heavenlyorder.app/surah/33 مطابق لهذا المخطط في 17/17 مقطعًا، من مخطط التطبيق المقروء بصريًّا في 2026-12-01.`

## Edit 7 — Koreksi catatan “tampilan Part 1/3/4/5” (operasi cari-dan-ganti; baca catatan di bawah)

**Hasil pencarian 2026-12-01: frasa persis `Part 1/3/4/5` TIDAK DITEMUKAN di `index.html`
prototipe (0 kemunculan) — tidak ada kalimat itu di modelNote `ahzab2`, `ahzab1`, maupun
`ahzabWak`.** Jadi builder: cari frasa `Part 1/3/4/5` pada semua teks QS 33 di prototipe;
**hanya bila ditemukan** kalimat yang menyatakan aplikasi menampilkan tampilan bernama itu,
ganti kalimat itu dengan kalimat berikut (trilingual, sesuai bahasa teks yang ditemukan):

- ID: `Aplikasi heavenlyorder.app/surah/33 TIDAK menampilkan tampilan bernama “Part 1/3/4/5” — aplikasi menampilkan Ring Structure V1 + Thematic Summary + model mikro; “Part 1/3/4/5” adalah nomor bagian artikel Substack sumber diagram, bukan tampilan aplikasi.`
- EN: `The heavenlyorder.app/surah/33 app does NOT show a view named “Part 1/3/4/5” — the app shows Ring Structure V1 + Thematic Summary + micro models; “Part 1/3/4/5” are the part numbers of the Substack articles that sourced the diagrams, not app views.`
- AR: `تطبيق heavenlyorder.app/surah/33 لا يعرض عرضًا اسمه «Part 1/3/4/5» — بل يعرض البنية الحلقية V1 + الملخص الموضوعي + النماذج المصغّرة؛ و«Part 1/3/4/5» أرقام أجزاء مقالات Substack مصدر المخططات، لا عروض التطبيق.`

**YANG TIDAK BOLEH DIUBAH (jebakan — ketiganya benar dan harus dipertahankan):**

1. Daftar sumber baris 1056: `Rentang ketiga skema kini terverifikasi dari diagram PNG sumber
   (Part 1, 3, 4/5, dibaca langsung sebagai gambar, dicek programatik)` — ini tentang diagram
   PNG **Substack**, bukan tampilan aplikasi. Jangan ubah.
2. modelNote `ahzabWak`: `Rentang terverifikasi dari diagram PNG Part 4/5` — W–AK tetap
   bersumber dari diagram Substack Part 4/5 (terverifikasi 2026-11-30), bukan dari aplikasi.
   Jangan ubah.
3. modelNote `ahzab2` (`diagram PNG Part 3`) dan `ahzab1` (`diagram PNG Part 1`) — sitasi
   sumber Substack yang benar. Jangan ubah.

Catatan: frasa `Part 1/3/4/5` masih muncul di beberapa berkas dossier lama di `hidden_files`
(`penutup-hijau-101-33-112-108.md`, `penutup-hijau-cepat.md`, `validasi-draft-101-33-68-51.md`,
`instruksi-edit-101-33-68-51.md`) — itu di luar cakupan edit prototipe ini; perbaikan dossier
bukan tugas builder ini.

---

## Hasil verifikasi blok (sudah lolos — tidak perlu diulang, kecuali cek akhir pasca-edit)

- `node --check` pada berkas terbungkus (`var RING_MODELS = { … };`): **OK**.
- Struktur: 2 kunci (`ahzabBattle`, `ahzabKeluarga`); `pivotIndex` 2 / −1;
  semua `title`/`source`/`modelNote`/`theme`/`trans`/`note` trilingual id/en/ar lengkap
  (`trans.ar` kosong mengikuti preseden QS 57 — terjemahan Arab bukan bagian konvensi blok);
  semua `mirror` simetris (pusat R3 menunjuk dirinya sendiri, preseden `ikhlas`/QS 57;
  pasangan terdalam Keluarga S2↔S2′ simetris).
- Tiling: `ahzabBattle` menutup 9–27 (19 ayat) tanpa tumpang tindih; `ahzabKeluarga`
  menutup 53–59 (7 ayat) tanpa tumpang tindih.
- Hash SHA-256 `ar` vs Tanzil v1.1: **9/9** field byte-identik (hash cocok). `ar` tiap segmen
  = AYAT PERTAMA segmen saja, mengikuti konvensi prototipe (blok QS 57, QS 32, QS 75-SRA —
  dikoreksi 2026-12-01 dari draf awal yang memakai ayat-penuh); `trans` tetap terjemahan
  PENUH segmen. Tanpa normalisasi Unicode (generator membaca berkas sebagai byte UTF-8
  dan menulis kembali tanpa NFC/NFD).
  Hash (12 digit awal): Battle R1 `57035d280795`, R2 `c271496080ac`, R3 `ff5426d58410`,
  R2′ `08bd372f766d`, R1′ `2690ffa9a852`; Keluarga S1 `b7975d6fec83`, S2 `d8affd168e3c`,
  S2′ `fb77f2b6adcb`, S1′ `3882f9bbbeee`.
- Terjemahan: ID Kemenag 2019, EN Saheeh International, per segmen, semua berstatus
  DRAF (cek cetakan) — ditandai di tiap `modelNote` trilingual + penanda DRAF di tiap
  `trans` (preseden QS 57). Tidak ada sumber terjemahan per-ayat yang dikutip dari dossier,
  jadi terjemahan ditulis dari kedua edisi itu — jangan diklaim terverifikasi.

## Keputusan representasi (untuk laporan)

1. **`ar` = ayat pertama segmen saja (konvensi prototipe).** Blok QS 57, QS 32, dan QS 75-SRA
   memakai `ar` = teks Tanzil ayat pertama segmen; blok ini mengikuti konvensi itu
   (9/9 hash cocok; dikoreksi 2026-12-01 dari draf awal ayat-penuh). `trans` tetap
   terjemahan penuh segmen. Builder: jangan "melengkapi" `ar` menjadi ayat-penuh saat menyisip.
2. **Tema segmen Battle memakai tema D–H model utama** (sudah ada di prototipe) dengan label
   R1/R2/R3/R2′/R1′; tema Keluarga ditulis baru untuk S1/S2/S2′ (S2′ menggabung tema H′+G′).
3. **Kunci `ahzab` tidak ada** — instruksi ini memakai `ahzab2`/`ahzab1`/`ahzabWak` dan
   `RING_FOR_SURAH[33]` tetap `"ahzab2"`.
4. **Edit 7 bersifat kondisional** — frasa target tidak ditemukan di prototipe; bila builder
   menemukannya di tempat yang tidak saya periksa, terapkan penggantian di atas; bila tidak
   ditemukan, lewati Edit 7 dan laporkan “tidak ditemukan”.
