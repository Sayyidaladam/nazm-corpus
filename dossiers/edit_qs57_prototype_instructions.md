# Instruksi edit prototipe — QS 57 al-Hadid (4 model) — UNTUK PARENT (artifact.edit)

**Status:** blok model SUDAH dibangun + terverifikasi penuh (lihat bawah). **Penyisipan ke
prototipe BELUM dilakukan** — `artifact.edit` TIDAK tersedia untuk subagent ini
(namespace `artifact` yang ter-load hanya berisi `restore`/`share`/`unshare`).
JANGAN edit `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html` langsung
(aturan lab + tugas ini); terapkan 6 edit di bawah via `artifact.edit` pada artefak
slug `prototipe-geometri-al-qur-an`.

**PERINGATAN BUILD:** MEMORY.md mencatat delegasi 2026-12-01 11:40 PST — perluasan
lapisan al-Gharnathi (rantai penuh QS 1–114) ke prototipe. Cek dulu apakah ada build
yang sedang berjalan; bila ya, pakai `artifact.send_input` / tunggu selesai sebelum
edit ini, agar tidak bentrok.

**Berkas blok (siap sisip):** `~/workspace/goals/qur-an-corpus-lab/hidden_files/model_qs57_block.js`
(119.720 byte; 4 kunci: `hadid`, `hadidS2`, `hadidS3`, `hadidMini`; format sama persis
dengan `model_qs75_sra_block.js` — key, `pivotIndex`, `title`/`source`/`modelNote`
trilingual id/en/ar, `segments` dengan `pair`/`lab`/`ref`/`mirror`/`theme`/`ar`/`trans`/`note`).

---

## Edit 1 — Sisipkan keempat model (setelah `qiyamahSRA`, sebelum `insan`)

Anchor lama (unik — akhir blok `qiyamahSRA`):
```
        ]
      },
      insan: {
```
Ganti menjadi: `        ]\n      },\n` + **seluruh isi `model_qs57_block.js`** (verbatim, sudah
berakhiran `      },\n`) + `      insan: {`.

## Edit 2 — `MODEL_NAMES` (tambah 4 entri setelah `waqiah`)

Lama: `waqiah:"Al-Waqi'ah (56)", imran:`
Baru: `waqiah:"Al-Waqi'ah (56)", hadid:"Al-Hadid (57) — MODEL UTAMA Struktur 1 A–C–A′, pusat 16–17 (DRAF)", hadidS2:"Al-Hadid (57) — varian Struktur 2 D–F, pusat 12–15 (DRAF)", hadidS3:"Al-Hadid (57) — varian Struktur 3 H–J, pasangan pusat 12–15 ↔ 16–20 (DRAF)", hadidMini:"Al-Hadid (57) — mini-ring 57:1–6, pusat 4a (DRAF)", imran:`

## Edit 3 — `RING_FOR_SURAH[57]`

Lama: `56:"waqiah", 61:"saff"`
Baru: `56:"waqiah", 57:"hadid", 61:"saff"`

## Edit 4 — Tombol model (setelah tombol `waqiah`, sebelum `dukhan`)

Lama (perhatikan: berkas memakai `Al-Waqi\'ah` dengan backslash literal):
`<button type="button" data-model="waqiah" aria-pressed="false" data-i18n="btnWaqiah">Al-Waqi\'ah (56) — tripartit Farrin 2014</button>`
Baru: tombol lama + 4 tombol berikut (tepat sesudahnya):
```
          <button type="button" data-model="hadid" aria-pressed="false" data-i18n="btnHadid">Al-Hadid (57) — cincin Heavenly Order Struktur 1, pusat 16–17 (DRAF, MODEL UTAMA)</button>
          <button type="button" data-model="hadidS2" aria-pressed="false" data-i18n="btnHadidS2">Al-Hadid (57) — varian Struktur 2, pusat 12–15 (DRAF)</button>
          <button type="button" data-model="hadidS3" aria-pressed="false" data-i18n="btnHadidS3">Al-Hadid (57) — varian Struktur 3, pasangan pusat 12–15 ↔ 16–20 (DRAF)</button>
          <button type="button" data-model="hadidMini" aria-pressed="false" data-i18n="btnHadidMini">Al-Hadid (57) — mini-ring 57:1–6, pusat 4a (DRAF)</button>
```

## Edit 5 — Label tombol i18n (3 bahasa; sisipkan sesudah entri `btnWaqiah` di tiap objek I18N)

- ID (sesudah `btnWaqiah: "Al-Waqi'ah (56) — tripartit Farrin 2014"`):
  `, btnHadid: "Al-Hadid (57) — cincin Heavenly Order Struktur 1, pusat 16–17 (DRAF, MODEL UTAMA)", btnHadidS2: "Al-Hadid (57) — varian Struktur 2, pusat 12–15 (DRAF)", btnHadidS3: "Al-Hadid (57) — varian Struktur 3, pasangan pusat 12–15 ↔ 16–20 (DRAF)", btnHadidMini: "Al-Hadid (57) — mini-ring 57:1–6, pusat 4a (DRAF)"`
- EN (sesudah `btnWaqiah: "Al-Waqi'ah (56) — tripartite, Farrin 2014"`):
  `, btnHadid: "Al-Hadid (57) — Heavenly Order Structure 1 ring, centre 16–17 (DRAFT, MAIN MODEL)", btnHadidS2: "Al-Hadid (57) — Structure 2 variant, centre 12–15 (DRAFT)", btnHadidS3: "Al-Hadid (57) — Structure 3 variant, centre pair 12–15 ↔ 16–20 (DRAFT)", btnHadidMini: "Al-Hadid (57) — mini-ring 57:1–6, centre 4a (DRAFT)"`
- AR (sesudah `btnWaqiah: "الواقعة (56) — ثلاثية فارين 2014"`):
  `, btnHadid: "الحديد (57) — حلقة Heavenly Order البنية 1، المركز 16–17 (مسودة، النموذج الرئيس)", btnHadidS2: "الحديد (57) — صيغة البنية 2، المركز 12–15 (مسودة)", btnHadidS3: "الحديد (57) — صيغة البنية 3، زوج المركز 12–15 ↔ 16–20 (مسودة)", btnHadidMini: "الحديد (57) — حلقة مصغرة 57:1–6، المركز 4أ (مسودة)"`

## Edit 6 — Hitungan model 99 → 103 (semua kemunculan hitungan, BUKAN “99 dari 114 surah” cakupan Marasid)

| Lokasi | Lama | Baru |
|---|---|---|
| Hero stat `<b>99</b>` | `<b>99</b>` | `<b>103</b>` |
| HTML + I18N id `mmSub` | `dan 99 model cincin per surah (Bagian 1)` | `dan 103 model cincin per surah (Bagian 1)` |
| SVG + I18N id `mmEsub` | `99 model di Bagian 1 — klik untuk membuka` | `103 model di Bagian 1 — klik untuk membuka` |
| HTML + I18N id `laySub` | `tidak masuk hitungan 99 model di Bagian 1` | `tidak masuk hitungan 103 model di Bagian 1` |
| HTML + I18N id `layFoot` | `tabel itu khusus untuk 99 model cincin` | `tabel itu khusus untuk 103 model cincin` |
| I18N en `mmSub` | `the 99 per-surah ring models` | `the 103 per-surah ring models` |
| I18N en `mmEsub` | `99 models in Section 1 — click to open` | `103 models in Section 1 — click to open` |
| I18N en `laySub` | `not counted among the 99 models in Section 1` | `not counted among the 103 models in Section 1` |
| I18N en `layFoot` | `covers only the 99 ring models` | `covers only the 103 ring models` |
| I18N ar `mmSub` | `النماذج الحلقية الـ99 لكل سورة` | `النماذج الحلقية الـ103 لكل سورة` |
| I18N ar `mmEsub` | `99 نموذجًا في القسم 1 — انقر للفتح` | `103 نموذجًا في القسم 1 — انقر للفتح` |
| I18N ar `laySub` | `ولا تدخل في عدّ النماذج الـ99 في القسم 1` | `ولا تدخل في عدّ النماذج الـ103 في القسم 1` |
| I18N ar `layFoot` | `لأنه خاص بالنماذج الحلقية الـ99` | `لأنه خاص بالنماذج الحلقية الـ103` |

### 6b — Teks `stat1` “terbaru” (ganti kalimat pembuka saja, sampai “Sebelumnya: ” / “Previously: ” / “وقبل ذلك: ”; sisanya dipertahankan)

- ID — lama: `model cincin — terbaru (2026-12-01): 1 model baru masuk — QS 75 Al-Qiyamah varian SRA Asnawi 2018 (DRAF): cermin ABC/C′B′A′, 6 piece — A 1–5 / B 6–15 / C 16–19 / C′ 20–25 / B′ 26–33 / A′ 34–40; pusat konsentris CC′ 16–25 (dalam pembacaan cermin tidak ada satu pusat tunggal); teks penuh artikel (Mutawatir 8/1, 2018) dibaca langsung, atribusi TERVALIDASI; model utama Heavenly Order tidak berubah. Sebelumnya: `
  Baru: `model cincin — terbaru (2026-12-01): 4 model baru masuk — QS 57 Al-Hadid (DRAF): Struktur 1 A–C–A′ MODEL UTAMA pusat 16–17 + varian Struktur 2 D–F pusat 12–15 (cakupan 1–27; 28–29 di luar cincin) + varian Struktur 3 H–J pasangan pusat 12–15 ↔ 16–20 (ay. 20 dibelah 20d/20e, batas potong tidak dijelaskan sumber) + mini-ring 57:1–6 pusat 4a; ketiganya dari satu penulis Heavenly Order (Parts 1, 7, 12), bukan tiga saksi independen; ay. 25 hanya klaim tematik TafsirLab (AI), bukan pusat struktural. Sebelumnya: QS 75 Al-Qiyamah varian SRA Asnawi 2018 (DRAF): cermin ABC/C′B′A′, 6 piece — A 1–5 / B 6–15 / C 16–19 / C′ 20–25 / B′ 26–33 / A′ 34–40; pusat konsentris CC′ 16–25 (dalam pembacaan cermin tidak ada satu pusat tunggal); teks penuh artikel (Mutawatir 8/1, 2018) dibaca langsung, atribusi TERVALIDASI; model utama Heavenly Order tidak berubah. Sebelumnya: `
  (Teks statis HTML baris 473 memakai teks ID yang sama — terapkan penggantian yang sama di sana.)
- EN — lama: `ring models — newest (2026-12-01): 1 new model entered — QS 75 Al-Qiyamah, the Asnawi 2018 SRA variant (DRAFT): mirror ABC/C′B′A′, 6 pieces — A 1–5 / B 6–15 / C 16–19 / C′ 20–25 / B′ 26–33 / A′ 34–40; concentric centre CC′ 16–25 (in the mirror reading there is no single centre); the article's full text (Mutawatir 8/1, 2018) read directly, attribution VALIDATED; the Heavenly Order main model is unchanged. Previously: `
  Baru: `ring models — newest (2026-12-01): 4 new models entered — QS 57 Al-Hadid (DRAFT): Structure 1 A–C–A′ MAIN MODEL, centre 16–17 + Structure 2 D–F variant, centre 12–15 (coverage 1–27; 28–29 outside the ring) + Structure 3 H–J variant, centre pair 12–15 ↔ 16–20 (v. 20 split 20d/20e, cut unexplained in the source) + mini-ring 57:1–6, centre 4a; all three from one Heavenly Order author (Parts 1, 7, 12), not three independent witnesses; v. 25 is only a thematic TafsirLab (AI) claim, not a structural centre. Previously: QS 75 Al-Qiyamah, the Asnawi 2018 SRA variant (DRAFT): mirror ABC/C′B′A′, 6 pieces — A 1–5 / B 6–15 / C 16–19 / C′ 20–25 / B′ 26–33 / A′ 34–40; concentric centre CC′ 16–25 (in the mirror reading there is no single centre); the article's full text (Mutawatir 8/1, 2018) read directly, attribution VALIDATED; the Heavenly Order main model is unchanged. Previously: `
- AR — lama: `نموذجًا حلقيًا — الأحدث (2026-12-01): دخل نموذج جديد واحد — سورة 75 القيامة صيغة SRA أسناوي 2018 (مسودة): مرآة ABC/C′B′A′، 6 قطع — A ‏1–5 / B ‏6–15 / C ‏16–19 / C′ ‏20–25 / B′ ‏26–33 / A′ ‏34–40؛ المركز المتحد CC′ ‏16–25 (وفي قراءة المرآة لا مركز واحد)؛ النص الكامل للمقال (Mutawatir ‏8/1، 2018) مقروء مباشرة، والنسبة موثّقة؛ والنموذج الرئيس Heavenly Order لم يتغير. وقبل ذلك: `
  Baru: `نموذجًا حلقيًا — الأحدث (2026-12-01): دخلت 4 نماذج جديدة — سورة 57 الحديد (مسودة): البنية 1 ‏A–C–A′ النموذج الرئيس، المركز 16–17 + صيغة البنية 2 ‏D–F، المركز 12–15 (التغطية 1–27؛ 28–29 خارج الحلقة) + صيغة البنية 3 ‏H–J، زوج المركز 12–15 ↔ 16–20 (الآية 20 مشطورة 20د/20هـ، وحد الشطر غير موضح في المصدر) + حلقة مصغرة 57:1–6، المركز 4أ؛ والثلاث من مؤلف Heavenly Order واحد (الأجزاء 1 و7 و12)، لا من ثلاثة شهود مستقلين؛ والآية 25 ادعاء موضوعي فقط من TafsirLab (ذكاء اصطناعي)، لا مركز بنيوي. وقبل ذلك: سورة 75 القيامة صيغة SRA أسناوي 2018 (مسودة): مرآة ABC/C′B′A′، 6 قطع — A ‏1–5 / B ‏6–15 / C ‏16–19 / C′ ‏20–25 / B′ ‏26–33 / A′ ‏34–40؛ المركز المتحد CC′ ‏16–25 (وفي قراءة المرآة لا مركز واحد)؛ النص الكامل للمقال (Mutawatir ‏8/1، 2018) مقروء مباشرة، والنسبة موثّقة؛ والنموذج الرئيس Heavenly Order لم يتغير. وقبل ذلك: `

---

## Hasil verifikasi blok (sudah lolos — tidak perlu diulang, kecuali cek akhir pasca-edit)

- `node --check` pada berkas terbungkus (`var RING_MODELS = { … };`): **OK**.
- Struktur: 4 kunci (`hadid`, `hadidS2`, `hadidS3`, `hadidMini`); `pivotIndex` 3 / 2 / [2,3] / 3;
  semua `title`/`source`/`modelNote`/`theme`/`trans`/`note` trilingual id/en/ar lengkap;
  semua `mirror` simetris (pusat tunggal menunjuk dirinya sendiri, preseden `ikhlas`).
- Tiling: `hadid` 1–29 tanpa tumpang-tindih; `hadidS2` 1–27, 28–29 dinyatakan di luar
  (judul + modelNote + catatan D′); `hadidS3` 1–29 dengan SATU tumpang-tindih (ay. 20,
  disengaja + didokumentasikan); `hadidMini` 1–6 dengan belahan 4a/4b dan 6a/6b.
- Hash SHA-256 `ar` vs Tanzil v1.1: **25/25** field ayat-utuh byte-identik (hash cocok);
  **3/3** field klausa adalah substring Tanzil yang persis:
  4a `03249ee8…` (sampai `ٱلْعَرْشِ`), 4b `eaa95119…` (sisa ay. 4),
  6b `94898adc…`; 4a + ` ۚ ` + 4b merekonstruksi ay. 4 utuh secara persis.
  (Satu “gagal” sempat muncul saat verifikasi — itu bug checker saya sendiri:
  `split(" ۚ ")` tanpa batas pada ay. 4 yang punya dua tanda ۚ; sudah dikoreksi dan
  diverifikasi ulang dengan `indexOf` — berkasnya benar.)
- Terjemahan: ID Kemenag 2019, EN Saheeh International, per segmen, semua berstatus
  DRAF (cek cetakan) — ditandai di tiap `modelNote` trilingual + penanda DRAF di tiap
  `trans` (preseden `asrHO`).

## Keputusan representasi segmen belah-ayat (untuk laporan)

1. **QS 57 S3, ay. 20 (J′/I′):** dossier hanya memberi label 20d/20e TANPA penanda klausa
   yang dijelaskan. Saya TIDAK mengarang batas potong: ref `57:16–20` (J′) dan
   `57:20–23` (I′), `ar` = ayat 16 dan ayat 20 UTUH (byte-identik) pada masing-masing
   segmen, sehingga tumpang-tindih tampil terbuka; modelNote + catatan kedua segmen
   menyatakan eksplisit bahwa batas 20d/20e tidak dijelaskan sumbernya.
2. **Mini-ring, ay. 4 dan 6:** dossier menggloss pusat 4a sebagai klausa istawā dan
   rantai leksikalnya memetakan 6a = malam-siang, 6b = isi hati. Mengikuti preseden
   prototipe (QS 112 pusat 3a, QS 103 klausa 3a–3d: `ar` = klausa saja), `ar` memakai
   klausa: 4a = teks ay. 4 sampai `ٱلْعَرْشِ`, 4b = sisanya, 6b = `وَهُوَ عَلِيمٌۢ بِذَاتِ ٱلصُّدُورِ`;
   batas belah = tanda waqf ۚ pada teks Tanzil itu sendiri (bukan karangan), dan
   modelNote menyatakan pilihan ini eksplisit beserta peringatan koreksi bila diagram
   dibaca ulang dan potongannya berbeda. Ay. 4 dan 6 ter-ubin penuh tanpa celah.
3. **Hadid utama, B1/B2:** sempat ada kesalahan `mirror` saya sendiri (B1→5, B2→4 —
   tertukar); sudah diperbaiki ke B1→4 (B1′), B2→5 (B2′) dan lolos cek simetri.
4. **Ay. 25:** tidak dijadikan model/varian; hanya dicatat di modelNote model utama
   (+ catatan segmen B2′) sebagai klaim tematik TafsirLab (AI), bukan pusat struktural.
