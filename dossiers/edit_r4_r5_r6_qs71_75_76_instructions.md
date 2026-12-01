# Instruksi edit prototipe — R4/R5/R5b/R6 (QS 71, 75, 76) — UNTUK PARENT (artifact.edit)

**Status:** blok model SUDAH dibangun + terverifikasi penuh (lihat “Hasil verifikasi” di bawah). **Penyisipan ke prototipe BELUM dilakukan** — JANGAN edit `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html` langsung (aturan lab + tugas ini); terapkan edit-edit di bawah via `artifact.edit` pada artefak slug `prototipe-geometri-al-qur-an`.

**Dasar keputusan:** rekomendasi `hidden_files/verifikasi-diagram-ho-33-61-70-71-75-76-85.md` §3.4–§3.6, §4 R4/R5/R5b/R6. Keputusan pengguna 2026-12-01 11:54 PST: **TERAPKAN SEMUA** (dicatat §9A butir 27) — termasuk R5b (label “cermin” QS 75).

**Berkas blok (siap sisip):**
- `~/workspace/goals/qur-an-corpus-lab/hidden_files/model_qs71_ho_block.js` — 1 kunci: `nuhHO` (QS 71, 6 segmen, `pivotIndex: -1`); format sama persis dengan `model_qs57_block.js` (key, `pivotIndex`, `title`/`source`/`modelNote` trilingual id/en/ar, `segments` dengan `pair`/`lab`/`ref`/`mirror`/`theme`/`ar`/`trans`/`note`).
- `~/workspace/goals/qur-an-corpus-lab/hidden_files/model_qs75_corrected_segments.js` — 2 objek segmen pengganti untuk model `qiyamah`: B′ (22–35) dan A′ (36–40), urutan itu.

**PERINGATAN KONVENSI `ar` (baca dulu — koreksi 2026-12-01 12:00 PST):** field `ar` tiap segmen = **teks Tanzil AYAT PERTAMA dari rentang ref-nya saja, SATU ayat, byte-identik** — BUKAN gabungan semua ayat segmen. Terbukti dari berkas yang sudah mendarat: `model_qs57_block.js` segmen 57:1–6 ar-nya hanya ayat 1; `model_qs32_block.js` segmen 32:1–3 ar-nya hanya “الٓمٓ”; `model_qs75_sra_block.js` segmen 75:6–15 ar-nya hanya ayat 6. Field `trans` tetap terjemahan PENUH segmen. **Builder JANGAN “melengkapi” `ar` dengan ayat-ayat berikutnya.** Basmalah dibuang dari ayat 1 (preseden model `nuh`: ar 71:1 tanpa basmalah; hash 71:1 di bawah dihitung setelah pembuangan basmalah).

**Nomor baris** yang disebut di bawah adalah keadaan prototipe saat berkas ini ditulis (model `nuh` baris 3060, `qiyamah` 3202, `insan` 3435; segmen lama B′ 75:22–30 baris 3228, A′ 75:31–40 baris 3233). Tim paralel lain dapat menggesernya — **jangkar teks (Lama) yang berlaku, bukan nomor baris**. Setiap string “Lama” di bawah sudah dicek cocok tepat 1× di prototipe.

**Hitungan model TIDAK diubah di berkas ini** — ditangani terpusat (seperti pola QS 57: Edit 6 di sana). Jangan sertakan perubahan hitungan dari edit-edit ini.

## Edit 1 — Sisipkan model `nuhHO` (setelah `nuh`, sebelum `jinn`)

Anchor lama (unik):
```
        ]
      },
      jinn: {
```
Ganti menjadi: `        ]\n      },\n` + **seluruh isi `model_qs71_ho_block.js`** (verbatim, sudah berakhiran `      },\n`) + `      jinn: {`.

## Edit 2 — `MODEL_NAMES` (tambah 1 entri setelah `nuh`)

**MODEL_NAMES — Lama** (teks eksak, harus cocok 1× di prototipe):
```
nuh:"Nuh (71) — cincin AyahGuide (DRAF)", jinn:
```
**MODEL_NAMES — Baru:**
```
nuh:"Nuh (71) — cincin AyahGuide (DRAF)", nuhHO:"Nuh (71) — cermin Heavenly Order, tanpa pusat (DRAF)", jinn:
```

## Edit 3 — `RING_FOR_SURAH[71]` — TIDAK BERUBAH

Tidak ada edit: `71:"nuh"` tetap — `nuh` (AyahGuide) tetap MODEL UTAMA QS 71; `nuhHO` hanya varian. Jangan ubah menjadi `nuhHO`.

## Edit 4 — Tombol model `nuhHO` (tepat setelah tombol `nuh`, sebelum tombol `jinn`)

**Tombol — Lama** (teks eksak, harus cocok 1× di prototipe):
```
<button type="button" data-model="nuh" aria-pressed="false" data-i18n="btnNuh">Nuh (71) — cincin AyahGuide, pusat D 13–20 (DRAF)</button>
```
**Tombol — Baru:**
```
<button type="button" data-model="nuh" aria-pressed="false" data-i18n="btnNuh">Nuh (71) — cincin AyahGuide, pusat D 13–20 (DRAF)</button>
          <button type="button" data-model="nuhHO" aria-pressed="false" data-i18n="btnNuhHO">Nuh (71) — cermin Heavenly Order, tanpa pusat (DRAF)</button>
```

## Edit 5 — Label tombol i18n `btnNuhHO` (sisipkan sesudah entri `btnNuh` di tiap objek I18N)

- ID (sesudah `btnNuh: "Nuh (71) — cincin AyahGuide, pusat D 13–20 (DRAF)"`):
```
, btnNuhHO: "Nuh (71) — cermin Heavenly Order, tanpa pusat (DRAF)"
```
- EN (sesudah `btnNuh: "Nuh (71) — AyahGuide ring, centre D 13–20 (DRAFT)"`):
```
, btnNuhHO: "Nuh (71) — Heavenly Order mirror, no centre (DRAFT)"
```
- AR (sesudah `btnNuh: "نوح (71) — حلقة AyahGuide، المركز D ‏13–20 (مسودة)"`):
```
, btnNuhHO: "نوح (71) — مرآة Heavenly Order، بلا مركز (مسودة)"
```

## Edit 6 — modelNote `nuh`: rentang HO kini terbaca (hapus “belum terbaca”)

Ganti SATU kalimat berikut di dalam `modelNote` `nuh` (ketiga bahasa; sisa modelNote tidak disentuh):

### Kalimat label HO di modelNote `nuh`

**ID — Lama** (teks eksak, harus cocok 1× di prototipe):
```
label Heavenly Order (A/B/C/C′/B′/A′) bersesuaian isinya — C/C′ langit ↔ bumi di dalam isi D 13–20 — tetapi rentangnya belum terbaca, jadi HO bukan saksi batas independen.
```
**ID — Baru:**
```
label Heavenly Order (A/B/C/C′/B′/A′) kini TERBACA rentangnya dari diagram (heavenlyorder.app/surah/71, dibaca visual 2026-12-01) dan masuk sebagai varian terpisah `nuhHO`: A 1–2 / B 3–14 / C 15–16 / C′ 17–20 / B′ 21–25 / A′ 26–28 — cermin tanpa pusat; C/C′ langit ↔ bumi duduk di dalam isi D 13–20; selisih batas vs cincin ini dicatat di modelNote `nuhHO`.
```

**EN — Lama** (teks eksak, harus cocok 1× di prototipe):
```
Heavenly Order's labels (A/B/C/C′/B′/A′) match in content — its C/C′ heaven ↔ earth inside the content of D 13–20 — but its ranges have not been read, so HO is no independent boundary witness.
```
**EN — Baru:**
```
Heavenly Order's labels (A/B/C/C′/B′/A′) now have their ranges READ from the diagram (heavenlyorder.app/surah/71, read visually 2026-12-01) and enter as the separate variant `nuhHO`: A 1–2 / B 3–14 / C 15–16 / C′ 17–20 / B′ 21–25 / A′ 26–28 — a mirror with no centre; its C/C′ heaven ↔ earth sits inside the content of D 13–20; the boundary differences from this ring are recorded in the `nuhHO` model note.
```

**AR — Lama** (teks eksak, harus cocok 1× di prototipe):
```
وعلامات Heavenly Order ‏(A/B/C/C′/B′/A′) موافقة في المضمون — سماؤه وأرضه داخل مضمون D ‏13–20 — لكن مدياتها لم تُقرأ فليست شاهد حدود مستقلًا.
```
**AR — Baru:**
```
وعلامات Heavenly Order ‏(A/B/C/C′/B′/A′) صارت مدياتها مقروءة من المخطط (heavenlyorder.app/surah/71، مقروءًا بصريًّا 2026-12-01) ودخلت صيغة مستقلة `nuhHO`: ‏A ‏1–2 / B ‏3–14 / C ‏15–16 / C′ ‏17–20 / B′ ‏21–25 / A′ ‏26–28 — مرآة بلا مركز؛ وسماؤه وأرضه قابعتان داخل مضمون D ‏13–20؛ واختلاف الحدود عن هذه الحلقة مسجل في ملاحظة نموذج `nuhHO`.
```

## Edit 7 — catatan segmen D `nuh` (konsekuensial dari Edit 6; kalimat yang sama kedaluwarsanya)

Ganti SATU kalimat berikut di dalam `note` segmen D (71:13–20) model `nuh`:

### Kalimat label HO di note segmen D `nuh`

**ID — Lama** (teks eksak, harus cocok 1× di prototipe):
```
Label Heavenly Order C/C′ (langit ↔ bumi) bersesuaian dengan isi blok ini, tetapi pada granularitas berbeda dan tanpa rentang yang terbaca — bukan konfirmasi independen atas batas 13|14 atau 16|17.
```
**ID — Baru:**
```
Label Heavenly Order C/C′ (langit ↔ bumi) bersesuaian dengan isi blok ini, tetapi pada granularitas berbeda — rentangnya kini terbaca dari diagram (C 15–16 | C′ 17–20, varian `nuhHO`) dan justru MEMECAH blok ini pada 14|15 dan 16|17; bukan konfirmasi atas batas 13|14.
```

**EN — Lama** (teks eksak, harus cocok 1× di prototipe):
```
Heavenly Order's C/C′ labels (heaven ↔ earth) match this block's content, but at a different granularity and with no ranges read — not an independent confirmation of the 13|14 or 16|17 boundaries.
```
**EN — Baru:**
```
Heavenly Order's C/C′ labels (heaven ↔ earth) match this block's content, but at a different granularity — their ranges are now read from the diagram (C 15–16 | C′ 17–20, variant `nuhHO`) and they SPLIT this block at 14|15 and 16|17; not a confirmation of the 13|14 boundary.
```

**AR — Lama** (teks eksak, harus cocok 1× di prototipe):
```
وعلامتا Heavenly Order ‏C/C′ (السماء ↔ الأرض) توافقان مضمون هذه الكتلة، لكن بتفصيل مختلف وبلا مديات مقروءة — فليستا تأكيدًا مستقلًا لحدّي 13|14 أو 16|17.
```
**AR — Baru:**
```
وعلامتا Heavenly Order ‏C/C′ (السماء ↔ الأرض) توافقان مضمون هذه الكتلة، لكن بتفصيل مختلف — ومدياتهما صارت مقروءة من المخطط (C ‏15–16 | C′ ‏17–20، الصيغة `nuhHO`) وهما يقسّمان هذه الكتلة عند 14|15 و16|17؛ فليستا تأكيدًا للحد 13|14.
```

## Edit 8 — Judul model `qiyamah` (R5b: “cincin” → “cermin”, + rentang baru)

Ganti ketiga nilai `title` model `qiyamah` (nilai lama diambil verbatim dari prototipe):

### Judul `qiyamah`

**ID — Lama** (teks eksak, harus cocok 1× di prototipe):
```
Struktur cincin — Al-Qiyamah (QS 75), Heavenly Order: A 1–6 / B 7–15 / C 16–19 / C′ 20–21 / B′ 22–30 / A′ 31–40, pusat pasangan tergesa 16–21 (DRAF)
```
**ID — Baru:**
```
Struktur cermin — Al-Qiyamah (QS 75), Heavenly Order: A 1–6 / B 7–15 / C 16–19 / C′ 20–21 / B′ 22–35 / A′ 36–40, pasangan terdalam C/C′ 16–21 (DRAF)
```

**EN — Lama** (teks eksak, harus cocok 1× di prototipe):
```
Ring structure — Al-Qiyamah (QS 75), Heavenly Order: A 1–6 / B 7–15 / C 16–19 / C′ 20–21 / B′ 22–30 / A′ 31–40, centre the hastening pair 16–21 (DRAFT)
```
**EN — Baru:**
```
Mirror structure — Al-Qiyamah (QS 75), Heavenly Order: A 1–6 / B 7–15 / C 16–19 / C′ 20–21 / B′ 22–35 / A′ 36–40, innermost pair C/C′ 16–21 (DRAFT)
```

**AR — Lama** (teks eksak, harus cocok 1× di prototipe):
```
البنية الحلقية — القيامة (75)، Heavenly Order: A ‏1–6 / B ‏7–15 / C ‏16–19 / C′ ‏20–21 / B′ ‏22–30 / A′ ‏31–40، المركز زوج العجلة 16–21 (مسودة)
```
**AR — Baru:**
```
البنية المرآتية — القيامة (75)، Heavenly Order: A ‏1–6 / B ‏7–15 / C ‏16–19 / C′ ‏20–21 / B′ ‏22–35 / A′ ‏36–40، الزوج الأعمق C/C′ ‏16–21 (مسودة)
```

## Edit 9 — modelNote `qiyamah`: tiga kalimat (R5 + R5b)

Ganti ketiga kalimat berikut di dalam `modelNote` `qiyamah` (sisa modelNote tidak disentuh):

### 9a — Kalimat skema (cincin → cermin; B′/A′ baru; pivotPair sebagai penanda pasangan terdalam)

**ID — Lama** (teks eksak, harus cocok 1× di prototipe):
```
Skema cincin Heavenly Order (analisis penulis sendiri): A 1–6 (sumpah, sanggahan a-yaḥsabu, 'kapan Hari Kiamat?') / B 7–15 (guncangan kosmis, tiada tempat lari, manusia saksi atas dirinya) / C 16–19 (jangan tergesa menggerakkan lidah) / C′ 20–21 (kamu mencintai yang segera) / B′ 22–30 (dua kelompok wajah, lalu sakaratul maut) / A′ 31–40 (pendusta yang sombong, a-yaḥsabu kedua, bukti penciptaan pertama). Pusat = PASANGAN C/C′ (poros ganda, preseden Qari'ah/Kahf).
```
**ID — Baru:**
```
Skema cermin Heavenly Order (analisis penulis sendiri): A 1–6 (sumpah, sanggahan a-yaḥsabu, 'kapan Hari Kiamat?') / B 7–15 (guncangan kosmis, tiada tempat lari, manusia saksi atas dirinya) / C 16–19 (jangan tergesa menggerakkan lidah) / C′ 20–21 (kamu mencintai yang segera) / B′ 22–35 (dua kelompok wajah, lalu sakaratul maut, lalu pendusta yang sombong dan celaka) / A′ 36–40 (a-yaḥsabu kedua, bukti penciptaan pertama). CERMIN TANPA PUSAT TUNGGAL; pasangan terdalam = C/C′ 16–21 (preseden Qari'ah/Kahf; preseden label QS 109 PARALEL → CERMIN). `pivotPair: [2,3]` dipertahankan sebagai penanda pasangan terdalam, bukan pusat tunggal.
```

**EN — Lama** (teks eksak, harus cocok 1× di prototipe):
```
Heavenly Order ring scheme (the author's own analysis): A 1–6 (oaths, the a-yaḥsabu objection, 'when is the Day of Resurrection?') / B 7–15 (cosmic upheaval, no refuge, man a witness against himself) / C 16–19 (do not move your tongue in haste) / C′ 20–21 (you love the immediate) / B′ 22–30 (two groups of faces, then the throes of death) / A′ 31–40 (the swaggering denier, the second a-yaḥsabu, proof from first creation). Centre = the PAIR C/C′ (double pivot, Qari'ah/Kahf precedent).
```
**EN — Baru:**
```
Heavenly Order mirror scheme (the author's own analysis): A 1–6 (oaths, the a-yaḥsabu objection, 'when is the Day of Resurrection?') / B 7–15 (cosmic upheaval, no refuge, man a witness against himself) / C 16–19 (do not move your tongue in haste) / C′ 20–21 (you love the immediate) / B′ 22–35 (two groups of faces, then the throes of death, then the swaggering denier and woe) / A′ 36–40 (the second a-yaḥsabu, proof from first creation). A MIRROR WITH NO SINGLE CENTRE; innermost pair = C/C′ 16–21 (Qari'ah/Kahf precedent; QS 109 PARALLEL → MIRROR label precedent). `pivotPair: [2,3]` is kept as the marker of the innermost pair, not a single centre.
```

**AR — Lama** (teks eksak, harus cocok 1× di prototipe):
```
مخطط Heavenly Order الحلقي (تحليل المؤلف نفسه): A ‏1–6 (قسمان، واعتراض «أيحسب»، و«متى يوم القيامة؟») / B ‏7–15 (الزلزال الكوني، ولا مفر، والإنسان شاهد على نفسه) / C ‏16–19 (لا تحرك لسانك عجلة) / C′ ‏20–21 (تحبون العاجلة) / B′ ‏22–30 (طائفتا الوجوه، ثم سكرات الموت) / A′ ‏31–40 (المكذب المختال، و«أيحسب» الثانية، ودليل الخلق الأول). المركز = الزوج C/C′ (محور مزدوج، بسابقة القارعة والكهف).
```
**AR — Baru:**
```
مخطط Heavenly Order المرآتي (تحليل المؤلف نفسه): A ‏1–6 (قسمان، واعتراض «أيحسب»، و«متى يوم القيامة؟») / B ‏7–15 (الزلزال الكوني، ولا مفر، والإنسان شاهد على نفسه) / C ‏16–19 (لا تحرك لسانك عجلة) / C′ ‏20–21 (تحبون العاجلة) / B′ ‏22–35 (طائفتا الوجوه، ثم سكرات الموت، ثم المكذب المختال والويل) / A′ ‏36–40 («أيحسب» الثانية، ودليل الخلق الأول). مرآة بلا مركز واحد؛ والزوج الأعمق = C/C′ ‏16–21 (بسابقة القارعة والكهف؛ وبسابقة تسمية سورة 109 من متوازية إلى مرآة). و`pivotPair: [2,3]` باقٍ علامةً على الزوج الأعمق، لا مركزًا واحدًا.
```

### 9b — Kalimat Quran Architecture (batas 35|36 sepakat QA; 30|31 rekonstruksi prosa)

**ID — Lama** (teks eksak, harus cocok 1× di prototipe):
```
Quran Architecture: tujuh tahap linear 1–6 / 7–15 / 16–19 / 20–25 / 26–30 / 31–35 / 36–40 — batas 6|7, 15|16, 19|20 SAMA dengan cincin HO; batas HO 21|22 dan 30|31 HANYA dari HO (QA menggabungkan 20–25 dan memisah 31–35/36–40).
```
**ID — Baru:**
```
Quran Architecture: tujuh tahap linear 1–6 / 7–15 / 16–19 / 20–25 / 26–30 / 31–35 / 36–40 — batas 6|7, 15|16, 19|20 SAMA dengan cermin HO; batas HO 21|22 HANYA dari HO (QA menggabungkan 20–25); batas 35|36 SEPAKAT dengan QA (tahap 31–35 / 36–40); batas lama 30|31 adalah rekonstruksi prosa yang dikoreksi diagram.
```

**EN — Lama** (teks eksak, harus cocok 1× di prototipe):
```
Quran Architecture: seven linear stages 1–6 / 7–15 / 16–19 / 20–25 / 26–30 / 31–35 / 36–40 — the boundaries 6|7, 15|16, 19|20 MATCH the HO ring; HO's boundaries 21|22 and 30|31 are HO-ONLY (QA groups 20–25 together and splits 31–35/36–40).
```
**EN — Baru:**
```
Quran Architecture: seven linear stages 1–6 / 7–15 / 16–19 / 20–25 / 26–30 / 31–35 / 36–40 — the boundaries 6|7, 15|16, 19|20 MATCH the HO mirror; HO’s boundary 21|22 is HO-ONLY (QA groups 20–25 together); the 35|36 boundary AGREES with QA (stages 31–35 / 36–40); the old 30|31 boundary was a prose reconstruction corrected by the diagram.
```

**AR — Lama** (teks eksak, harus cocok 1× di prototipe):
```
Quran Architecture: سبع مراحل خطية 1–6 / 7–15 / 16–19 / 20–25 / 26–30 / 31–35 / 36–40 — والحدود 6|7 و15|16 و19|20 تطابق حلقة HO؛ وحدا HO ‏21|22 و30|31 من HO وحدها (QA يجمع 20–25 ويفصل 31–35/36–40).
```
**AR — Baru:**
```
Quran Architecture: سبع مراحل خطية 1–6 / 7–15 / 16–19 / 20–25 / 26–30 / 31–35 / 36–40 — والحدود 6|7 و15|16 و19|20 تطابق مرآة HO؛ والحد 21|22 من HO وحدها (QA يجمع 20–25)؛ والحد 35|36 يوافق QA (المرحلتان 31–35 / 36–40)؛ والحد القديم 30|31 كان إعادة بناء نثرية صححها المخطط.
```

### 9c — Catatan kejujuran (2) (verifikasi visual selesai; koreksi B′/A′)

**ID — Lama** (teks eksak, harus cocok 1× di prototipe):
```
Rentang segmen HO TIDAK terbaca sebagai teks (diagram/gambar aplikasi + Substack); rentang di sini diturunkan dari deskripsi isi tiap segmen dalam prosa HO yang mengutip isi ayat yang khas (mis. C′ = 20–21 karena hanya dua ayat itu berisi 'mencintai al-ʿājilah dan meninggalkan akhirat'; B′ = 22–30 karena wajah-wajah 22–25 + sakarat 26–30) dan dikuatkan batas tahap QA yang berhimpit — VERIFIKASI VISUAL atas diagram HO masih diminta sebelum model ini dianggap final; bila diagram berbeda, koreksi model ini.
```
**ID — Baru:**
```
Rentang segmen HO semula TIDAK terbaca sebagai teks (diagram/gambar aplikasi + Substack); rentang di sini diturunkan dari deskripsi isi tiap segmen dalam prosa HO yang mengutip isi ayat yang khas (mis. C′ = 20–21 karena hanya dua ayat itu berisi 'mencintai al-ʿājilah dan meninggalkan akhirat'; B′ = 22–30 karena wajah-wajah 22–25 + sakarat 26–30) dan dikuatkan batas tahap QA yang berhimpit — VERIFIKASI VISUAL atas diagram HO SELESAI 2026-12-01 (heavenlyorder.app/surah/75 dibaca visual): A/B/C/C′ identik 4/6; B′ dikoreksi 22–30 → 22–35 dan A′ 31–40 → 36–40 (batas lama 30|31 adalah rekonstruksi prosa yang dikoreksi diagram; batas baru 35|36 sepakat dengan QA); batas 21|22 tetap HO saja.
```

**EN — Lama** (teks eksak, harus cocok 1× di prototipe):
```
The HO segment ranges were NOT read as text (app + Substack diagrams/images); the ranges here are derived from the content descriptions of each segment in HO's prose, which quote verse content unique to those verses (e.g. C′ = 20–21 because only those two verses contain 'loving the immediate and leaving the Hereafter'; B′ = 22–30 because faces 22–25 + death throes 26–30), and are strengthened by the coinciding QA stage boundaries — VISUAL verification against the HO diagram is still requested before this model is treated as final; if the diagram differs, correct this model.
```
**EN — Baru:**
```
The HO segment ranges were originally NOT read as text (app + Substack diagrams/images); the ranges here are derived from the content descriptions of each segment in HO's prose, which quote verse content unique to those verses (e.g. C′ = 20–21 because only those two verses contain 'loving the immediate and leaving the Hereafter'; B′ = 22–30 because faces 22–25 + death throes 26–30), and are strengthened by the coinciding QA stage boundaries — VISUAL verification against the HO diagram is COMPLETE 2026-12-01 (heavenlyorder.app/surah/75 read visually): A/B/C/C′ identical, 4/6; B′ corrected 22–30 → 22–35 and A′ 31–40 → 36–40 (the old 30|31 boundary was a prose reconstruction corrected by the diagram; the new 35|36 boundary agrees with QA); the 21|22 boundary remains HO-only.
```

**AR — Lama** (teks eksak, harus cocok 1× di prototipe):
```
نطاقات مقاطع HO لم تُقرأ كنص (مخططات/صور التطبيق وSubstack)؛ والنطاقات هنا مستنتجة من أوصاف مضمون كل مقطع في نثر HO التي تقتبس مضمون آيات خاص بتلك الآيات (مثلًا C′ = ‏20–21 لأن هاتين الآيتين وحدهما فيهما «تحبون العاجلة وتذرون الآخرة»؛ وB′ = ‏22–30 لأن الوجوه 22–25 ثم السكرات 26–30)، وتعززها حدود مراحل QA المتطابقة — ويُطلب التحقق البصري من مخطط HO قبل اعتبار هذا النموذج نهائيًّا؛ وإن اختلف المخطط صُحّح النموذج.
```
**AR — Baru:**
```
نطاقات مقاطع HO لم تُقرأ أصلًا كنص (مخططات/صور التطبيق وSubstack)؛ والنطاقات هنا مستنتجة من أوصاف مضمون كل مقطع في نثر HO التي تقتبس مضمون آيات خاص بتلك الآيات (مثلًا C′ = ‏20–21 لأن هاتين الآيتين وحدهما فيهما «تحبون العاجلة وتذرون الآخرة»؛ وB′ = ‏22–30 لأن الوجوه 22–25 ثم السكرات 26–30)، وتعززها حدود مراحل QA المتطابقة — والتحقق البصري من مخطط HO تمّ 2026-12-01 ‏(heavenlyorder.app/surah/75 مقروءًا بصريًّا): A/B/C/C′ متطابقة 4/6؛ وصُحّحت B′ من 22–30 إلى 22–35 وA′ من 31–40 إلى 36–40 (والحد القديم 30|31 كان إعادة بناء نثرية صححها المخطط؛ والحد الجديد 35|36 يوافق QA)؛ والحد 21|22 باقٍ من HO وحدها.
```

## Edit 10 — Ganti objek segmen B′ dan A′ model `qiyamah` (R5)

Dalam model `qiyamah` (mulai baris 3202 saat berkas ini ditulis):
- Ganti objek segmen lama B′ — dari baris 3228 (`{ pair:"B", lab:"B′", ref:"75:22–30", mirror:1,`) sampai baris 3232 (baris tepat sebelum objek A′ lama) — dengan **objek pertama** dari `model_qs75_corrected_segments.js` (B′ 22–35), verbatim.
- Ganti objek segmen lama A′ — dari baris 3233 (`{ pair:"A", lab:"A′", ref:"75:31–40", mirror:0,`) sampai baris 3237 (baris ` } }` penutup objek, tepat sebelum baris `        ]`) — dengan **objek kedua** dari berkas yang sama (A′ 36–40), verbatim.
- Segmen A, B, C, C′ TIDAK disentuh. `pivotPair: [2,3]` TIDAK diubah. Jangan gabung dengan `qiyamahSRA`.

## Edit 11 — Catatan segmen A, B, C′ model `qiyamah` (konsekuensial dari Edit 8–10)

Tiga kalimat penyebut rentang lama / “verifikasi diminta” berikut ikut kedaluwarsa; ganti masing-masing (sisa note tidak disentuh):

### 11a — Note segmen B (75:7–15): “Cerminnya B′ (22–30)” → (22–35)

**ID — Lama** (teks eksak, harus cocok 1× di prototipe):
```
Cerminnya B′ (22–30): dua kelompok wajah (22–25) + sakarat (26–30) yang ditutup ilā rabbika al-masāq (30).
```
**ID — Baru:**
```
Cerminnya B′ (22–35): dua kelompok wajah (22–25) + sakarat (26–30) yang ditutup ilā rabbika al-masāq (30) + potret pendusta (31–35).
```

**EN — Lama** (teks eksak, harus cocok 1× di prototipe):
```
Its mirror B′ (22–30): two groups of faces (22–25) + the death throes (26–30) closed by 'to your Lord is the procession' (30).
```
**EN — Baru:**
```
Its mirror B′ (22–35): two groups of faces (22–25) + the death throes (26–30) closed by 'to your Lord is the procession' (30) + the denier's portrait (31–35).
```

**AR — Lama** (teks eksak, harus cocok 1× di prototipe):
```
ومرآته B′ ‏(22–30): طائفتا الوجوه (22–25) + السكرات (26–30) مختومة بـ«إلى ربك المساق» (30).
```
**AR — Baru:**
```
ومرآته B′ ‏(22–35): طائفتا الوجوه (22–25) + السكرات (26–30) مختومة بـ«إلى ربك المساق» (30) + صورة المكذب (31–35).
```

### 11b — Note segmen A (75:1–6): “Cerminnya A′ (31–40)” → (36–40)

**ID — Lama** (teks eksak, harus cocok 1× di prototipe):
```
Cerminnya A′ (31–40): a-yaḥsabu kembali (36), penciptaan dari nutfah–ʿalaqah (37–39), pertanyaan penutup (40).
```
**ID — Baru:**
```
Cerminnya A′ (36–40): a-yaḥsabu kembali (36), penciptaan dari nutfah–ʿalaqah (37–39), pertanyaan penutup (40).
```

**EN — Lama** (teks eksak, harus cocok 1× di prototipe):
```
Its mirror A′ (31–40): a-yaḥsabu returns (36), creation from drop and clot (37–39), the closing question (40).
```
**EN — Baru:**
```
Its mirror A′ (36–40): a-yaḥsabu returns (36), creation from drop and clot (37–39), the closing question (40).
```

**AR — Lama** (teks eksak, harus cocok 1× di prototipe):
```
ومرآته A′ ‏(31–40): «أيحسب» تعود (36)، والخلق من النطفة والعلقة (37–39)، والسؤال الخاتم (40).
```
**AR — Baru:**
```
ومرآته A′ ‏(36–40): «أيحسب» تعود (36)، والخلق من النطفة والعلقة (37–39)، والسؤال الخاتم (40).
```

### 11c — Note segmen C′ (75:20–21): batas 21|22 tetap HO saja; verifikasi selesai

**ID — Lama** (teks eksak, harus cocok 1× di prototipe):
```
Batas 21|22 adalah batas HO: Quran Architecture menggabungkan 20–25 dalam satu tahap (dua kelompok wajah), jadi pemisahan C′/B′ di 21|22 hanya dari HO — verifikasi visual atas diagram HO diminta.
```
**ID — Baru:**
```
Batas 21|22 adalah batas HO: Quran Architecture menggabungkan 20–25 dalam satu tahap (dua kelompok wajah), jadi pemisahan C′/B′ di 21|22 hanya dari HO — verifikasi visual atas diagram HO selesai 2026-12-01 dan batas ini tetap HO saja.
```

**EN — Lama** (teks eksak, harus cocok 1× di prototipe):
```
The 21|22 boundary is HO's: Quran Architecture groups 20–25 in one stage (two groups of faces), so the C′/B′ split at 21|22 is HO-only — visual verification against the HO diagram is requested.
```
**EN — Baru:**
```
The 21|22 boundary is HO's: Quran Architecture groups 20–25 in one stage (two groups of faces), so the C′/B′ split at 21|22 is HO-only — visual verification against the HO diagram is complete 2026-12-01 and this boundary remains HO-only.
```

**AR — Lama** (teks eksak, harus cocok 1× di prototipe):
```
والحد 21|22 من HO: فـQuran Architecture يجمع 20–25 في مرحلة واحدة (طائفتا الوجوه)، ففصل C′/B′ عند 21|22 من HO وحدها — والتحقق البصري من مخطط HO مطلوب.
```
**AR — Baru:**
```
والحد 21|22 من HO: فـQuran Architecture يجمع 20–25 في مرحلة واحدة (طائفتا الوجوه)، ففصل C′/B′ عند 21|22 من HO وحدها — والتحقق البصري من مخطط HO تمّ 2026-12-01 وبقي هذا الحد من HO وحدها.
```

## Edit 12 — modelNote `qiyamahSRA`: kalimat pembanding vs model utama HO (konsekuensial dari Edit 10; JANGAN ubah segmen SRA)

Ganti SATU kalimat berikut di dalam `modelNote` `qiyamahSRA` (segmen-segmen SRA, judul, dan `pivotIndex: [2, 3]`-nya TIDAK disentuh):

### Kalimat pembanding HO di modelNote `qiyamahSRA`

**ID — Lama** (teks eksak, harus cocok 1× di prototipe):
```
PEMBANDING DENGAN MODEL UTAMA HO: sepakat pada batas 15|16 dan 19|20; berbeda pada 5|6 (HO A 1–6 vs SRA Piece 1 1–5), 21|22 (HO C′ 20–21 | B′ 22–30 vs SRA Piece 4 20–25), 30|31 (HO B′ berakhir 30 vs SRA Piece 5 26–33), 33|34 (HO A′ mulai 31 vs SRA Piece 6 34–40); pusat HO adalah pasangan C/C′ 16–21, sedangkan pusat konsentris SRA adalah CC′ 16–25.
```
**ID — Baru:**
```
PEMBANDING DENGAN MODEL UTAMA HO: sepakat pada batas 15|16 dan 19|20; berbeda pada 5|6 (HO A 1–6 vs SRA Piece 1 1–5), 21|22 (HO C′ 20–21 | B′ 22–35 vs SRA Piece 4 20–25), 33|34 (HO A′ 36–40 vs SRA Piece 6 34–40; B′ HO kini memuat ekor Piece 5, 31–33, dan kepala Piece 6, 34–35); pusat HO adalah pasangan terdalam C/C′ 16–21 (cermin, tanpa pusat tunggal), sedangkan pusat konsentris SRA adalah CC′ 16–25.
```

**EN — Lama** (teks eksak, harus cocok 1× di prototipe):
```
COMPARISON WITH THE HO MAIN MODEL: agreement on the boundaries 15|16 and 19|20; differences at 5|6 (HO A 1–6 vs SRA Piece 1 1–5), 21|22 (HO C′ 20–21 | B′ 22–30 vs SRA Piece 4 20–25), 30|31 (HO B′ ends at 30 vs SRA Piece 5 26–33), 33|34 (HO A′ begins at 31 vs SRA Piece 6 34–40); the HO centre is the pair C/C′ 16–21, while the SRA concentric centre is CC′ 16–25.
```
**EN — Baru:**
```
COMPARISON WITH THE HO MAIN MODEL: agreement on the boundaries 15|16 and 19|20; differences at 5|6 (HO A 1–6 vs SRA Piece 1 1–5), 21|22 (HO C′ 20–21 | B′ 22–35 vs SRA Piece 4 20–25), 33|34 (HO A′ 36–40 vs SRA Piece 6 34–40; HO’s B′ now contains the tail of Piece 5, 31–33, and the head of Piece 6, 34–35); the HO innermost pair is C/C′ 16–21 (a mirror with no single centre), while the SRA concentric centre is CC′ 16–25.
```

**AR — Lama** (teks eksak, harus cocok 1× di prototipe):
```
ومقارنة بالنموذج الرئيس HO: اتفاق على الحدين 15|16 و19|20؛ واختلاف عند 5|6 (HO ‏A ‏1–6 مقابل القطعة 1 في SRA ‏1–5)، و21|22 (HO ‏C′ ‏20–21 | B′ ‏22–30 مقابل القطعة 4 في SRA ‏20–25)، و30|31 (B′ عند HO تنتهي 30 مقابل القطعة 5 في SRA ‏26–33)، و33|34 (A′ عند HO تبدأ 31 مقابل القطعة 6 في SRA ‏34–40)؛ ومركز HO هو الزوج C/C′ ‏16–21، بينما مركز SRA المتحد هو CC′ ‏16–25.
```
**AR — Baru:**
```
ومقارنة بالنموذج الرئيس HO: اتفاق على الحدين 15|16 و19|20؛ واختلاف عند 5|6 (HO ‏A ‏1–6 مقابل القطعة 1 في SRA ‏1–5)، و21|22 (HO ‏C′ ‏20–21 | B′ ‏22–35 مقابل القطعة 4 في SRA ‏20–25)، و33|34 (A′ عند HO ‏36–40 مقابل القطعة 6 في SRA ‏34–40؛ وB′ عند HO تحوي الآن ذيل القطعة 5، 31–33، ورأس القطعة 6، 34–35)؛ والزوج الأعمق عند HO هو C/C′ ‏16–21 (مرآة بلا مركز واحد)، بينما مركز SRA المتحد هو CC′ ‏16–25.
```

## Edit 13 — Label model `qiyamah` menjadi “cermin” di MODEL_NAMES + tombol + i18n (R5b)

**MODEL_NAMES `qiyamah` — Lama** (teks eksak, harus cocok 1× di prototipe):
```
qiyamah:"Al-Qiyamah (75) — cincin Heavenly Order (DRAF)", qiyamahSRA:
```
**MODEL_NAMES `qiyamah` — Baru:**
```
qiyamah:"Al-Qiyamah (75) — cermin Heavenly Order (DRAF)", qiyamahSRA:
```

**Tombol `qiyamah` (teks HTML statis) — Lama** (teks eksak, harus cocok 1× di prototipe):
```
<button type="button" data-model="qiyamah" aria-pressed="false" data-i18n="btnQiyamah">Al-Qiyamah (75) — cincin Heavenly Order, pusat pasangan C/C′ 16–21 (DRAF)</button>
```
**Tombol `qiyamah` (teks HTML statis) — Baru:**
```
<button type="button" data-model="qiyamah" aria-pressed="false" data-i18n="btnQiyamah">Al-Qiyamah (75) — cermin Heavenly Order, pasangan terdalam C/C′ 16–21 (DRAF)</button>
```

- ID i18n — Lama: `btnQiyamah: "Al-Qiyamah (75) — cincin Heavenly Order, pusat pasangan C/C′ 16–21 (DRAF)"`
  Baru: `btnQiyamah: "Al-Qiyamah (75) — cermin Heavenly Order, pasangan terdalam C/C′ 16–21 (DRAF)"`
- EN i18n — Lama: `btnQiyamah: "Al-Qiyamah (75) — Heavenly Order ring, centre pair C/C′ 16–21 (DRAFT)"`
  Baru: `btnQiyamah: "Al-Qiyamah (75) — Heavenly Order mirror, innermost pair C/C′ 16–21 (DRAFT)"`
- AR i18n — Lama: `btnQiyamah: "القيامة (75) — حلقة Heavenly Order، المركز الزوج C/C′ ‏16–21 (مسودة)"`
  Baru: `btnQiyamah: "القيامة (75) — مرآة Heavenly Order، الزوج الأعمق C/C′ ‏16–21 (مسودة)"`

## Edit 14 — modelNote `insan` (R6): verifikasi visual selesai; sub-cincin B′ tetap prosa

Ganti SATU kalimat berikut di dalam `modelNote` `insan` (rentang, judul, segmen, dan `source` TIDAK disentuh — tidak ada perubahan rentang QS 76):

### Catatan kejujuran (2) di modelNote `insan`

**ID — Lama** (teks eksak, harus cocok 1× di prototipe):
```
Rentang segmen HO TIDAK terbaca sebagai teks (diagram/gambar aplikasi + Substack); rentang di sini diturunkan dari deskripsi isi tiap segmen dalam prosa HO yang mengutip isi ayat yang khas (mis. C = 7–10 karena hanya ayat-ayat itu berisi nazar + takut Hari + memberi makan tiga golongan; B = 5–6 karena hanya dua ayat itu berisi piala kafur) dan dikuatkan batas tahap QA yang berhimpit — VERIFIKASI VISUAL atas diagram HO masih diminta sebelum model ini dianggap final; bila diagram berbeda, koreksi model ini.
```
**ID — Baru:**
```
Rentang segmen HO semula TIDAK terbaca sebagai teks (diagram/gambar aplikasi + Substack); rentang di sini diturunkan dari deskripsi isi tiap segmen dalam prosa HO yang mengutip isi ayat yang khas (mis. C = 7–10 karena hanya ayat-ayat itu berisi nazar + takut Hari + memberi makan tiga golongan; B = 5–6 karena hanya dua ayat itu berisi piala kafur) dan dikuatkan batas tahap QA yang berhimpit — VERIFIKASI VISUAL atas diagram HO SELESAI 2026-12-01 (heavenlyorder.app/surah/76 dibaca visual): 5/5 segmen + pusat C 7–10 IDENTIK, tidak ada perubahan rentang. Sub-cincin dalam B′ (B1/B1′ 12↔22; B2/B2′ 13–14↔20–21; pusat B3/B3′ 15–16↔19) tetap berlabel asal prosa Substack, BUKAN diagram — jangan diklaim terverifikasi dari diagram.
```

**EN — Lama** (teks eksak, harus cocok 1× di prototipe):
```
The HO segment ranges were NOT read as text (app + Substack diagrams/images); the ranges here are derived from the content descriptions of each segment in HO's prose, which quote verse content unique to those verses (e.g. C = 7–10 because only those verses contain vows + fear of the Day + feeding the three groups; B = 5–6 because only those two verses contain the camphor cup), and are strengthened by the coinciding QA stage boundaries — VISUAL verification against the HO diagram is still requested before this model is treated as final; if the diagram differs, correct this model.
```
**EN — Baru:**
```
The HO segment ranges were originally NOT read as text (app + Substack diagrams/images); the ranges here are derived from the content descriptions of each segment in HO's prose, which quote verse content unique to those verses (e.g. C = 7–10 because only those verses contain vows + fear of the Day + feeding the three groups; B = 5–6 because only those two verses contain the camphor cup), and are strengthened by the coinciding QA stage boundaries — VISUAL verification against the HO diagram is COMPLETE 2026-12-01 (heavenlyorder.app/surah/76 read visually): 5/5 segments + centre C 7–10 IDENTICAL, no range changes. The sub-ring inside B′ (B1/B1′ 12↔22; B2/B2′ 13–14↔20–21; centre B3/B3′ 15–16↔19) keeps its Substack-prose origin label, NOT the diagram — do not claim it verified from the diagram.
```

**AR — Lama** (teks eksak, harus cocok 1× di prototipe):
```
نطاقات مقاطع HO لم تُقرأ كنص (مخططات/صور التطبيق وSubstack)؛ والنطاقات هنا مستنتجة من أوصاف مضمون كل مقطع في نثر HO التي تقتبس مضمون آيات خاص بتلك الآيات (مثلًا C = ‏7–10 لأن تلك الآيات وحدها فيها النذر + خوف اليوم + إطعام الفئات الثلاث؛ وB = ‏5–6 لأن هاتين الآيتين وحدهما فيهما كأس الكافور)، وتعززها حدود مراحل QA المتطابقة — ويُطلب التحقق البصري من مخطط HO قبل اعتبار هذا النموذج نهائيًّا؛ وإن اختلف المخطط صُحّح النموذج.
```
**AR — Baru:**
```
نطاقات مقاطع HO لم تُقرأ أصلًا كنص (مخططات/صور التطبيق وSubstack)؛ والنطاقات هنا مستنتجة من أوصاف مضمون كل مقطع في نثر HO التي تقتبس مضمون آيات خاص بتلك الآيات (مثلًا C = ‏7–10 لأن تلك الآيات وحدها فيها النذر + خوف اليوم + إطعام الفئات الثلاث؛ وB = ‏5–6 لأن هاتين الآيتين وحدهما فيهما كأس الكافور)، وتعززها حدود مراحل QA المتطابقة — والتحقق البصري من مخطط HO تمّ 2026-12-01 ‏(heavenlyorder.app/surah/76 مقروءًا بصريًّا): 5/5 مقاطع + المركز C ‏7–10 متطابقة، بلا تغيير في النطاقات. والحلقة الفرعية داخل B′ ‏(B1/B1′ ‏12↔22؛ B2/B2′ ‏13–14↔20–21؛ المركز B3/B3′ ‏15–16↔19) تبقى على وسم مصدرها نثر Substack، لا المخطط — فلا تُدَّعى موثّقة من المخطط.
```

### Edit 14b — catatan segmen C `insan` (konsekuensial dari Edit 14)

Ganti SATU kalimat berikut di dalam `note` segmen C (76:7–10) model `insan`:

### Kalimat batas 6|7 di note segmen C `insan`

**ID — Lama** (teks eksak, harus cocok 1× di prototipe):
```
Batas 6|7 adalah batas HO: Quran Architecture menggabungkan 5–10 dalam satu tahap (janji mata air → amal), jadi pemisahan B/C di 6|7 hanya dari HO — verifikasi visual atas diagram HO diminta.
```
**ID — Baru:**
```
Batas 6|7 adalah batas HO: Quran Architecture menggabungkan 5–10 dalam satu tahap (janji mata air → amal), jadi pemisahan B/C di 6|7 hanya dari HO — verifikasi visual atas diagram HO selesai 2026-12-01 dan batas ini terkonfirmasi dari diagram.
```

**EN — Lama** (teks eksak, harus cocok 1× di prototipe):
```
The 6|7 boundary is HO's: Quran Architecture groups 5–10 in one stage (promised spring → deeds), so the B/C split at 6|7 is HO-only — visual verification against the HO diagram is requested.
```
**EN — Baru:**
```
The 6|7 boundary is HO's: Quran Architecture groups 5–10 in one stage (promised spring → deeds), so the B/C split at 6|7 is HO-only — visual verification against the HO diagram is complete 2026-12-01 and this boundary is confirmed from the diagram.
```

**AR — Lama** (teks eksak, harus cocok 1× di prototipe):
```
والحد 6|7 من HO: فـQuran Architecture يجمع 5–10 في مرحلة واحدة (العين الموعودة ← الأعمال)، ففصل B/C عند 6|7 من HO وحدها — والتحقق البصري من مخطط HO مطلوب.
```
**AR — Baru:**
```
والحد 6|7 من HO: فـQuran Architecture يجمع 5–10 في مرحلة واحدة (العين الموعودة ← الأعمال)، ففصل B/C عند 6|7 من HO وحدها — والتحقق البصري من مخطط HO تمّ 2026-12-01 وتأكد هذا الحد من المخطط.
```

## Yang TIDAK diubah (sengaja)

- Hitungan model (hero stat, `mmSub`, `mmEsub`, `laySub`, `layFoot`, `stat1` “terbaru”) — ditangani terpusat; berkas ini tidak menyertakan perubahan hitungan.
- `RING_FOR_SURAH[71]` tetap `"nuh"` (Edit 3); `RING_FOR_SURAH[75]`/`[76]` tidak berubah.
- Model `nuh` selain Edit 6–7; model `qiyamah` selain Edit 8–11; model `qiyamahSRA` selain Edit 12 (segmennya tidak disentuh); model `insan` selain Edit 14 (segmen, judul, dan `source`-nya tidak disentuh).
- `SEG_TEXT` / `SEG_ANCHORS` (diindeks per posisi segmen, bukan per rentang) — tidak perlu diubah oleh koreksi rentang QS 75.
- Tidak ada model yang naik ke TERVALIDASI; semua yang disentuh tetap DRAF.

## Hasil verifikasi blok (sudah lolos — tidak perlu diulang, kecuali cek akhir pasca-edit)

- `node --check` pada berkas terbungkus (`var RING_MODELS = { … };` untuk `model_qs71_ho_block.js`, `var SEGS = [ … ];` untuk `model_qs75_corrected_segments.js`): **OK** (keduanya).
- Struktur: `nuhHO` 1 kunci, `pivotIndex: -1` (cermin tanpa pusat; preseden `pivotIndex: -1` sudah dipakai banyak model, mis. `naziat`); `qiyamah` tetap `pivotPair: [2,3]` sebagai penanda pasangan terdalam.
- Tiling: `nuhHO` menutup 1–28 tanpa tumpang tindih; segmen `qiyamah` yang dikoreksi menutup 1–40 tanpa tumpang tindih (A 1–6 / B 7–15 / C 16–19 / C′ 20–21 / B′ 22–35 / A′ 36–40).
- `mirror` simetris: `nuhHO` involutif 6/6 (A↔A′, B↔B′, C↔C′); `qiyamah` B′↔B, A′↔A (C/C′ pasangan terdalam, `pivotPair: [2,3]`).
- Semua field trilingual lengkap (`title`/`source`/`modelNote`/`theme`/`trans` id+en/`note`); `trans.ar == ""` (konvensi QS 57).
- Hash SHA-256 `ar` (ayat pertama segmen) vs Tanzil v1.1 — **8/8 byte-identik**:

  - `71:1–2`: `ea3db68a09efaef89d8ae6feb24d2c25e9b6756b81771afb8962ade385f783a2`

  - `71:3–14`: `77ba9e27613054749f322752d731600cccc4374dc1b420abd35f130aa81f98cc`

  - `71:15–16`: `e82ba222449d8e3485c1251329e852df4329999d8acf4430fc20db3523e630ee`

  - `71:17–20`: `1e93608fb95adac85130676cd2adef57753bbda919eb9316c4798dbc817879cb`

  - `71:21–25`: `ce4a22e39ef300d8f6ac9ec736b23d956e084ae1f593a3ec34e550ba13d3e28b`

  - `71:26–28`: `fd1af4b9df6c1a01c1a1e8e3c754b25e4de3f5d586a034994629ebf3e2d36930`

  - `75:22–35`: `5b97d4d8ec49be64890e68bc6d05dc48bb0493382c79279edf6f7f77a1413652`

  - `75:36–40`: `2323ffb152ba7526134c10682dad11c3152827a4454c0ede8865f2e7235b29d8`

  - Catatan: ar 71:1 dihitung setelah pembuangan basmalah (preseden model `nuh`); Tanzil mentah 71:1 (dengan basmalah) SHA-256 `3f2b88c772504f8402e78da092ec9d8e032d36ffb22a4a757bd2891b0c9aca21`.

- Terjemahan: `nuhHO` — tiap `trans` diiris ulang secara programatik dari terjemahan model `nuh` (dossier Juz 29 §5.3 = sumber yang sama), dengan penanda DRAF “diiris ulang dari terjemahan model `nuh`” di tiap `trans`; QS 75 B′/A′ — diiris ulang dari terjemahan model `qiyamah` saat ini (B′ lama 22–30 + ayat 31–35 dari A′ lama; A′ baru = ayat 36–40 dari A′ lama), dengan penanda DRAF yang sama. ID mengikuti Kemenag 2019, EN mengikuti Saheeh International; semua masih DRAF (cek cetakan).

## Keputusan representasi (untuk laporan)

1. **Konvensi `ar` = ayat pertama segmen** (koreksi tugas 2026-12-01 12:00 PST; tugas awal sempat menulis “gabungan ayat-ayat” — itu TIDAK dipakai, karena bertentangan dengan contoh persis `model_qs57_block.js`, dengan `model_qs32_block.js`, `model_qs75_sra_block.js`, dan dengan seluruh 100+ model yang sudah mendarat, serta dengan kriteria verifikasi hash “byte-identik” itu sendiri). Bila parent menginginkan `ar` gabungan, blok harus diregenerasi — builder jangan mengubah sendiri.
2. **Irisan terjemahan, bukan terjemahan baru:** semua `trans` baru adalah irisan dari terjemahan model yang sudah mendarat (bukan karangan baru), dipotong tepat pada batas ayat dengan jangkar kalimat yang diasertikan di generator (`/tmp/gen_r4r5r6.py`); satu-satunya penyesuaian redaksi adalah kapitalisasi awal irisan (“(Yaitu) sembahlah Allah…” di B 3–14) dan penanda kutip penutup yang disesuaikan dengan gaya model asal (QS 71 memakai ‘…’/“…”, QS 75 memakai ‘…’ lurus).
3. **Edit 7, 11, 12, 14b adalah konsekuensial** (kalimat di luar `modelNote` utama yang ikut kedaluwarsa oleh R4/R5/R6: note segmen D `nuh`, note segmen A/B/C′ `qiyamah`, kalimat pembanding di modelNote `qiyamahSRA`, note segmen C `insan`). Bila parent menghendaki cakupan ketat (hanya yang disebut tugas), keempat edit itu dapat dicoret tanpa merusak edit utama — tetapi membiarkannya berarti membiarkan kalimat “rentang belum terbaca” / “verifikasi diminta” yang kini salah di dalam model yang sama.
4. **QS 75 A′ baru (36–40) memuat pusat SRA ay. 36** — dicatat di note A′ sebagai konvergensi parsial, bukan kesepakatan segmentasi (SRA P6 = 34–40).
