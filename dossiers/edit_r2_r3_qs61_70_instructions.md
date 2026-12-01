# Instruksi edit prototipe — R2 (QS 61) + R3 (QS 70) — UNTUK BUILDER (artifact.edit)

**Status:** blok model QS 70 SUDAH dibangun + terverifikasi penuh (lihat "Hasil verifikasi blok" di bawah).
**Penyisipan ke prototipe BELUM dilakukan** — `artifact.edit` TIDAK tersedia untuk subagent ini.
JANGAN edit `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html` langsung;
terapkan edit di bawah via `artifact.edit` pada artefak slug `prototipe-geometri-al-qur-an`.

**Dasar:** `hidden_files/verifikasi-diagram-ho-33-61-70-71-75-76-85.md` §3.2, §3.3, §4 R2 dan R3
(diagram heavenlyorder.app/surah/61 dan /surah/70 dibaca visual 2026-12-01).
Keputusan pengguna §9A butir 27 (2026-12-01 11:54 PST): TERAPKAN SEMUA.
Semua model baru/perubahan di sini berstatus **DRAF**; tidak ada kenaikan status.

**Berkas blok (siap sisip):** `~/workspace/goals/qur-an-corpus-lab/hidden_files/model_qs70_ho_block.js`
(27.088 byte; 1 kunci: `maarijHO`; format sama persis dengan `model_qs57_block.js` —
key, `pivotIndex`, `title`/`source`/`modelNote` trilingual id/en/ar, `segments` dengan
`pair`/`lab`/`ref`/`mirror`/`theme`/`ar`/`trans`/`note`).

## KONVENSI `ar` — PENTING, JANGAN DILANGGAR

**`ar` tiap segmen = teks Tanzil ayat PERTAMA dari rentang `ref`-nya saja, SATU ayat,
byte-identik.** BUKAN gabungan semua ayat segmen. Terbukti dari berkas yang sudah mendarat:
`model_qs57_block.js` segmen 57:1–6 `ar`-nya hanya ayat 1; `model_qs32_block.js` segmen 32:1–3
`ar`-nya hanya "الٓمٓ"; `model_qs75_sra_block.js` segmen 75:6–15 `ar`-nya hanya ayat 6.
Field `trans` tetap terjemahan PENUH segmen (itu konvensinya).
**Jangan "melengkapi" `ar` `maarijHO` menjadi teks penuh segmen.**
Basmalah pada 70:1 dipertahankan seperti baris Tanzil mentah (preseden QS 57);
tanda rubʿ ۞ pada 70:19 dipertahankan. Jangan lakukan normalisasi Unicode apa pun (NFC/NFD
merusak urutan diakritik Tanzil).

## TIDAK DICAKUP BERKAS INI (ditangani terpusat)

- Perubahan **hitungan model** (hero, mmSub, mmEsub, laySub, layFoot, dsb.) — JANGAN ubah di sini.
- Teks `stat1` "terbaru" — JANGAN ubah di sini.
- Model utama QS 61 `saff` (AyahGuide) — TIDAK diubah.

---

## Edit R2-1 — Varian QS 61: ganti `modelNote` (pensiunkan "menunggu pembacaan diagram")

**Model:** varian Heavenly Order / Kiradoh QS 61 — model TERPISAH dari model utama `saff`;
**JANGAN gabung dengan `saff`, JANGAN ubah `saff`.**
Kunci model varian ini TIDAK tercatat di dossier (edit QS 61 mendarat dalam build gabungan
2026-12-01 10:39 PST; kunci kemungkinan `saffHO`/`saffKiradoh` atau sejenis).
**Builder: temukan model varian dengan membaca kartu QS 61 yang judulnya menyebut
"Heavenly Order" dan/atau "Kiradoh" (bukan kartu utama AyahGuide `saff`); catat kunci
yang ditemukan di laporan pasca-edit. Bila varian tidak ditemukan di prototipe, HENTIKAN
Edit R2-1 s.d. R2-3 dan laporkan — jangan membuat model varian baru dari berkas ini.**

**Operasi:** ganti SELURUH field `modelNote` varian (id/en/ar) dengan teks baru di bawah ini.
Teks lama yang diganti adalah catatan varian yang memuat frasa-frasa berikut (kutipan persis
dari dossier `dossier-qs61-saff.md` §2a–2c dan §4 butir 5 — bila redaksi prototipe sedikit
berbeda, cari kalimat yang memuat makna yang sama):

- Lama (ID): "Batasan jujur: rentang ayat numerik pasangan paralel ini TIDAK tercantum dalam
  prosa HO — rentangnya hanya ada pada diagram gambar di halaman (1212×494 px) yang tidak
  terbaca lewat fetch teks." / "Jangan tampilkan rentang angka untuk pasangan paralel ini
  sampai diagram dibaca langsung (browser visual / pembacaan gambar)."
- Lama (ID): "Label kejujuran: identifikasi 7–9 ini berasal dari isi kutipan prosa, bukan dari
  angka rentang yang dinyatakan eksplisit; gambar Instagram Kiradoh (tiga gambar, April 2024)
  belum dibaca langsung, dan rentang E/E′ serta F/F′ tidak dinyatakan dalam prosa HO."
- Lama (ID): varian masuk "dengan catatan "rentang numerik menunggu pembacaan diagram"" dan
  "Tampilkan pasangan secara kualitatif sesuai §2a–2b tanpa angka rentang (kecuali pusat G =
  7–9 yang teridentifikasi dari isi kutipan, dengan label "identifikasi isi, bukan rentang
  eksplisit dari diagram"), plus catatan: "Rentang numerik pasangan paralel dan E/E′–F/F′
  hanya ada pada diagram gambar HO / gambar Instagram Kiradoh — belum dibaca; jangan diisi
  dari tebakan.""

**Baru — `modelNote.id`:**
> VARIAN QS 61 — DRAF, model terpisah; JANGAN digabung dengan model utama AyahGuide `saff`. Dua struktur Heavenly Order / Kiradoh atas surah yang sama, keduanya DRAF. (1) PARALEL: A 1–3 / B 4 / C 5 / D 6 / A′ 7–8 / B′ 9–11 / C′ 12–13 / D′ 14 — tanpa pusat. PENYEMPITAN: A′ = 7–8, BUKAN 7–9 (ay. 9 masuk B′ 9–11); B′ = 9–11 (bukan hanya ay. 11); C′ = 12–13 (bukan hanya ay. 12). Ubin penuh 1–14 tanpa tumpang tindih. (2) CINCIN ALTERNATIF Kiradoh: E 1–4 / F 5–6 / G 7–9 (PUSAT) / F′ 10–13 / E′ 14. KONVERGENSI PUSAT: G 7–9 = poros D 7–9 model AyahGuide — kini TERVERIFIKASI dari diagram, bukan lagi sekadar identifikasi isi: cincin Kiradoh adalah cincin AyahGuide pada granularitas lebih kasar (E 1–4 = A 1–3 + B 4; F 5–6 = C 5–6; F′ 10–13 = C′ 10–12 + B′ 13; E′ 14 = A′ 14); batasnya sama pada 4|5, 6|7, 9|10, 13|14. CATATAN ASAL: rentang numerik kedua struktur ini kini terverifikasi dari diagram Heavenly Order (heavenlyorder.app/surah/61, dibaca visual 2026-12-01); catatan lama "rentang numerik menunggu pembacaan diagram" DIPENSIUNKAN. Sumber: Heavenly Order, "Sūrat aṣ-Ṣaff" (Substack, 2024-06-14); cincin Kiradoh via Kiradoh, S. [@suudkiradoh] (April 2024, Instagram, tiga gambar) dikutip HO. Status: DRAF (skema); atribusi DRAF (Heavenly Order/Kiradoh, K4). Peringatan Sinai (2017) atas metode cincin tetap berlaku.

**Baru — `modelNote.en`:**
> VARIANT of QS 61 — DRAFT, a separate model; do NOT merge with the AyahGuide main model `saff`. Two Heavenly Order / Kiradoh structures on the same surah, both DRAFT. (1) PARALLEL: A 1–3 / B 4 / C 5 / D 6 / A′ 7–8 / B′ 9–11 / C′ 12–13 / D′ 14 — no centre. NARROWING: A′ = 7–8, NOT 7–9 (v. 9 belongs to B′ 9–11); B′ = 9–11 (not only v. 11); C′ = 12–13 (not only v. 12). Full tiling 1–14 without overlap. (2) ALTERNATIVE RING (Kiradoh): E 1–4 / F 5–6 / G 7–9 (CENTRE) / F′ 10–13 / E′ 14. CENTRE CONVERGENCE: G 7–9 = pivot D 7–9 of the AyahGuide model — now VERIFIED from the diagram, no longer mere content identification: the Kiradoh ring is the AyahGuide ring at coarser granularity (E 1–4 = A 1–3 + B 4; F 5–6 = C 5–6; F′ 10–13 = C′ 10–12 + B′ 13; E′ 14 = A′ 14); the boundaries agree at 4|5, 6|7, 9|10, 13|14. PROVENANCE NOTE: the numeric ranges of both structures are now verified from the Heavenly Order diagram (heavenlyorder.app/surah/61, read visually 2026-12-01); the old note "numeric ranges await reading of the diagram" is RETIRED. Sources: Heavenly Order, "Sūrat aṣ-Ṣaff" (Substack, 14 June 2024); the Kiradoh ring via Kiradoh, S. [@suudkiradoh] (April 2024, Instagram, three images) as cited by HO. Status: DRAFT (scheme); attribution DRAFT (Heavenly Order/Kiradoh, K4). Sinai's (2017) warning on the ring method still applies.

**Baru — `modelNote.ar`:**
> صيغة منافسة لسورة 61 — مسودة، نموذج منفصل؛ فلا تُدمج مع النموذج الرئيس AyahGuide ‏`saff`. وهما بنيتان لـ Heavenly Order / Kiradoh على السورة نفسها، وكلتاهما مسودة. (1) المتوازي: ‏A ‏1–3 / B ‏4 / C ‏5 / D ‏6 / A′ ‏7–8 / B′ ‏9–11 / C′ ‏12–13 / D′ ‏14 — بلا مركز. والتضييق: A′ ‏= ‏7–8 لا 7–9 (فالآية 9 في B′ ‏9–11)؛ وB′ ‏= ‏9–11 (لا الآية 11 وحدها)؛ وC′ ‏= ‏12–13 (لا الآية 12 وحدها). وتغطية كاملة 1–14 دون تداخل. (2) الحلقة البديلة (Kiradoh): ‏E ‏1–4 / F ‏5–6 / G ‏7–9 (المركز) / F′ ‏10–13 / E′ ‏14. وتقارب المركز: G ‏7–9 = المحور D ‏7–9 في نموذج AyahGuide — وهو الآن موثّق من المخطط، لا مجرد تحديد من المضمون: فحلقة Kiradoh هي حلقة AyahGuide بتحبيب أخشن (E ‏1–4 = A ‏1–3 + B ‏4؛ وF ‏5–6 = C ‏5–6؛ وF′ ‏10–13 = C′ ‏10–12 + B′ ‏13؛ وE′ ‏14 = A′ ‏14)؛ والحدود متفقة عند 4|5 و6|7 و9|10 و13|14. وملاحظة المصدر: المدى الرقمي للبنيتين موثّق الآن من مخطط Heavenly Order ‏(heavenlyorder.app/surah/61، مقروء بصريًّا 2026-12-01)؛ والملاحظة القديمة «المدى الرقمي بانتظار قراءة المخطط» متقاعَدة. والمصدران: Heavenly Order، «Sūrat aṣ-Ṣaff» ‏(Substack، 14 يونيو 2024)؛ وحلقة Kiradoh عن Kiradoh, S. ‏[@suudkiradoh] ‏(أبريل 2024، Instagram، ثلاث صور) كما نقلها HO. والحالة: مسودة (المخطط)؛ والنسبة مسودة (Heavenly Order/Kiradoh، K4). وتحذير سيناي (2017) من منهج الحلقات سارٍ.

## Edit R2-2 — Varian QS 61: ganti `title` (cantumkan kedua struktur + rentang pusat)

**Operasi:** ganti SELURUH field `title` varian (id/en/ar) dengan teks baru di bawah ini
(teks lama: judul varian yang menyebut Heavenly Order/Kiradoh tanpa angka rentang —
bila judul lama sudah memuat angka, tetap ganti seluruhnya dengan teks baru ini).

- Baru — `title.id`: "Paralel + cincin alternatif — As-Saff (QS 61), Heavenly Order / Kiradoh: paralel A–D/A′–D′ dan cincin E/F/G, pusat G 7–9 — VARIAN (DRAF)"
- Baru — `title.en`: "Parallel + alternative ring — As-Saff (QS 61), Heavenly Order / Kiradoh: parallel A–D/A′–D′ and ring E/F/G, centre G 7–9 — VARIANT (DRAFT)"
- Baru — `title.ar`: "المتوازي + الحلقة البديلة — الصف (61)، Heavenly Order / Kiradoh: متوازٍ ‏A–D/A′–D′ وحلقة E/F/G، المركز G ‏7–9 — صيغة منافسة (مسودة)"

## Edit R2-3 — Varian QS 61: perbarui `ref` segmen (HANYA bila varian memiliki `segments`)

Varian ini menggabungkan DUA struktur yang tumpang tindih (paralel 8 segmen + cincin 5 segmen),
sehingga satu larik `segments` TIDAK dapat memuat keduanya sebagai ubin.
**Aturan:** bila varian TIDAK memiliki `segments` (rentang hanya hidup di `modelNote`/`title`),
lewati edit ini — JANGAN membuat segmen baru. Bila varian memiliki `segments` untuk SATU
struktur saja, perbarui `ref` segmen-segmen itu menurut tabel struktur yang bersangkutan;
bila `ref` suatu segmen berubah, salin ulang field `ar`-nya dari Tanzil v1.1
(`hidden_files/tanzil/quran-uthmani-txt2.txt`) sebagai **ayat pertama rentang baru saja**
(lihat konvensi `ar` di atas) — jangan mengetik Arab dari ingatan dan jangan menormalisasi
Unicode. Bila varian ternyata memiliki segmen untuk KEDUA struktur, laporkan dan JANGAN
mengubah `ref` sebelum arahan lanjut (risiko tumpang tindih tampil sebagai ubin).

| Struktur | Segmen | `ref` baru |
|---|---|---|
| Paralel | A | 61:1–3 |
| Paralel | B | 61:4 |
| Paralel | C | 61:5 |
| Paralel | D | 61:6 |
| Paralel | A′ | 61:7–8 |
| Paralel | B′ | 61:9–11 |
| Paralel | C′ | 61:12–13 |
| Paralel | D′ | 61:14 |
| Cincin | E | 61:1–4 |
| Cincin | F | 61:5–6 |
| Cincin | G (pusat) | 61:7–9 |
| Cincin | F′ | 61:10–13 |
| Cincin | E′ | 61:14 |

Periksa pasca-edit: kartu varian menampilkan A′ = 7–8 (bukan 7–9) dan pusat G = 7–9;
tidak ada lagi frasa "menunggu pembacaan diagram" / "tanpa angka rentang" /
"identifikasi isi" pada kartu varian.

---

## Edit R3-1 — Sisipkan model `maarijHO` (setelah `maarij`)

Anchor lama (akhir blok `maarij`, tepat sebelum model berikutnya — kemungkinan `nuh: {`;
bila kunci berikutnya berbeda, sesuaikan: sisipkan tepat sesudah penutup blok `maarij`):
```
        ]
      },
      nuh: {
```
Ganti menjadi: `        ]\n      },\n` + **seluruh isi `model_qs70_ho_block.js`** (verbatim, sudah
berakhiran `      },\n`) + `      nuh: {`.

## Edit R3-2 — `MODEL_NAMES` (tambah 1 entri setelah `maarij`)

Cari entri `maarij` di `MODEL_NAMES` (teksnya tidak tercatat di dossier — temukan dari
prototipe) dan sisipkan tepat sesudahnya:
`maarijHO:"Al-Ma'arij (70) — cermin Heavenly Order A–E/E′–A′, tanpa pusat (DRAF)"`

## Edit R3-3 — `RING_FOR_SURAH[70]` — TIDAK BERUBAH (hanya verifikasi)

`RING_FOR_SURAH[70]` tetap `"maarij"` (model linear tetap utama).
**Tidak ada edit di sini** — builder cukup memverifikasi nilainya tetap `"maarij"` setelah
Edit R3-1 s.d. R3-5.

## Edit R3-4 — Tombol model (tepat setelah tombol `maarij`)

Cari tombol `maarij` di prototipe (teksnya tidak tercatat di dossier — temukan dari prototipe)
dan sisipkan tombol berikut tepat sesudahnya:
```
          <button type="button" data-model="maarijHO" aria-pressed="false" data-i18n="btnMaarijHO">Al-Ma'arij (70) — cermin Heavenly Order, tanpa pusat (DRAF)</button>
```

## Edit R3-5 — Label tombol i18n (3 bahasa; sisipkan sesudah entri `btnMaarij` di tiap objek I18N)

- ID (sesudah entri `btnMaarij`):
  `, btnMaarijHO: "Al-Ma'arij (70) — cermin Heavenly Order, tanpa pusat (DRAF)"`
- EN (sesudah entri `btnMaarij`):
  `, btnMaarijHO: "Al-Ma'arij (70) — Heavenly Order mirror, no centre (DRAFT)"`
- AR (sesudah entri `btnMaarij`):
  `, btnMaarijHO: "المعارج (70) — مرآة Heavenly Order، بلا مركز (مسودة)"`

## Edit R3-6 — Perbarui `modelNote` model linear `maarij` (skema 10 label HO kini terbaca)

**Operasi:** pada model `maarij` (linear, MODEL UTAMA — jangan ubah `title`, `segments`, atau
`pivotIndex`-nya), ganti KALIMAT tentang Heavenly Order di `modelNote` (id/en/ar) dengan
kalimat baru di bawah ini. Teks lama (kutipan persis dari dossier `juz-29-70-71-72.md`
§3.1 — bila redaksi prototipe sedikit berbeda, cari kalimat yang memuat makna yang sama):

- Lama (ID): "Heavenly Order mengajukan 10 label cincin (A–E/E′–A′) tetapi rentang ayatnya
  hanya ada di diagram dan belum terbaca — tidak dimasukkan."
- Lama (EN): "Heavenly Order proposes ten ring labels (A–E/E′–A′) but their verse ranges
  exist only in the diagram and have not been read — not entered."
- Lama (AR): "حلقة Heavenly Order ذات العلامات العشر لم تُدخَل لأن مدى آياتها لم يُقرأ."

**Baru — ganti kalimat itu dengan (ID):**
> Heavenly Order mengajukan cermin 10 label (A–E/E′–A′); rentang ayatnya kini terverifikasi dari diagram (heavenlyorder.app/surah/70, dibaca visual 2026-12-01) dan masuk sebagai model terpisah `maarijHO` (DRAF, tanpa pusat); model linear ini tetap yang utama.

**Baru — (EN):**
> Heavenly Order proposes a ten-label mirror (A–E/E′–A′); its verse ranges are now verified from the diagram (heavenlyorder.app/surah/70, read visually 2026-12-01) and enter as the separate model `maarijHO` (DRAFT, no centre); this linear model stays the main model.

**Baru — (AR):**
> مرآة Heavenly Order ذات العلامات العشر (A–E/E′–A′)؛ مدى آياتها موثّق الآن من المخطط (heavenlyorder.app/surah/70، مقروء بصريًّا 2026-12-01) وتدخل نموذجًا منفصلًا `maarijHO` (مسودة، بلا مركز)؛ وهذا النموذج الخطي يبقى الرئيس.

Sisa `modelNote` `maarij` (konvergensi tiga sumber, mikro-cincin 22–34, pandangan Neuwirth,
maqsud al-Biqa'i) TIDAK diubah. Periksa pasca-edit: tidak ada lagi frasa "belum terbaca"
pada kartu `maarij`.

---

## Verifikasi pasca-edit (builder)

1. `node --check` pada berkas hasil edit: OK.
2. Baca kembali kartu QS 61 varian (ID/EN/AR, RTL): rentang paralel + cincin tampil angka penuh;
   A′ = 7–8; pusat G = 7–9; frasa "menunggu pembacaan diagram" sudah hilang; status DRAF;
   model utama `saff` tidak berubah.
3. Baca kembali kartu `maarijHO` (ID/EN/AR, RTL): 10 segmen, `pivotIndex` -1 (tanpa pusat),
   tombol `maarijHO` muncul tepat setelah tombol `maarij`, label i18n 3 bahasa tampil;
   `RING_FOR_SURAH[70]` tetap `"maarij"`.
4. Baca kembali kartu `maarij`: kalimat "belum terbaca" sudah hilang; model linear tetap utama.
5. Laporkan kunci model varian QS 61 yang ditemukan (Edit R2-1) dan hasil Edit R2-3
   (apakah varian memiliki `segments` atau tidak).

---

## Hasil verifikasi blok `maarijHO` (sudah lolos — tidak perlu diulang, kecuali cek akhir pasca-edit)

- `node --check` pada berkas terbungkus (`var RING_MODELS = { … };`): **OK**.
- Struktur: 1 kunci (`maarijHO`); `pivotIndex` -1 (tanpa pusat, pasangan terdalam E↔E′);
  semua `title`/`source`/`modelNote`/`theme`/`trans`/`note` trilingual id/en/ar lengkap
  (99 field terisi, 0 hilang — dicek programatik; `trans.ar` kosong mengikuti pola QS 57);
  semua `mirror` simetris (A↔A′, B↔B′, C↔C′, D↔D′, E↔E′).
- Tiling: `maarijHO` 1–44 tanpa tumpang tindih (A 1–3 / B 4 / C 5–18 / D 19 / E 20–35 /
  E′ 36–38 / D′ 39–41 / C′ 42 / B′ 43 / A′ 44).
- Hash SHA-256 `ar` vs Tanzil v1.1: **10/10** field byte-identik dengan ayat PERTAMA
  segmennya (konvensi prototipe — BUKAN gabungan ayat):
  70:1–3 `61795678…`, 70:4 `782f6dd4…`, 70:5–18 `c5122f25…`, 70:19 `ecda809f…`,
  70:20–35 `941b65d8…`, 70:36–38 `11869a86…`, 70:39–41 `d225e54d…`, 70:42 `5ffe0b41…`,
  70:43 `5241cba1…`, 70:44 `18b32ff7…` (awalan 12 hex; hash penuh dihitung dari baris
  Tanzil mentah tanpa normalisasi Unicode).
- Terjemahan: ID Kemenag 2019, EN Saheeh International, per segmen PENUH, semua berstatus
  DRAF (cek cetakan) — ditandai di tiap `modelNote` trilingual + penanda DRAF di tiap
  `trans` (preseden QS 57). Terjemahan disusun dari terjemahan dossier Juz 29 §5.1
  (yang juga DRAF) yang dipotong ulang mengikuti segmen cermin HO — bukan dari sumber
  terjemahan per-ayat yang dikutip verbatim; jangan klaim terverifikasi ke cetakan.
- Catatan representasi: `ar` segmen A (70:1–3) memuat basmalah mentah dari baris Tanzil
  70:1 (preseden QS 57 mempertahankan basmalah); `ar` segmen D (70:19) memuat tanda
  rubʿ ۞ dari baris Tanzil (preseden dossier Juz 29 §5).

## Yang DRAF / tidak ditemukan (untuk laporan)

- Kunci model varian QS 61 di prototipe TIDAK ditemukan di berkas dossier mana pun
  (edit QS 61 mendarat dalam build gabungan 2026-12-01 10:39 PST tanpa kunci tercatat);
  Edit R2 memakai pola "cari kartu varian" — builder wajib melaporkan kunci yang ditemukan.
- Bentuk `segments` varian QS 61 (ada/tidak, satu/dua struktur) TIDAK diketahui dari dossier;
  Edit R2-3 bersifat kondisional (lihat aturannya) — jangan mengarang segmen.
- Teks tombol / entri `MODEL_NAMES` / label `btnMaarij` model `maarij` yang ada di prototipe
  TIDAK tercatat di dossier; Edit R3-2, R3-4, R3-5 memakai pola "sisipkan sesudah entri
  `maarij`/`btnMaarij`" — builder menemukan teks lamanya sendiri di prototipe.
- Terjemahan ID/EN `maarijHO` masih DRAF (cek cetakan) — preseden QS 57.
