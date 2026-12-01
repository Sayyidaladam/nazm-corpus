# Payload edit R2 — catatan model Ma'idah (§9A butir 29, 2026-12-01)

**Status: BELUM DITERAPKAN ke artefak.** Subagent ini tidak memiliki tool `artifact.edit` / `artifact.status` / `artifact.send_input` (namespace `artifact` yang ter-load hanya berisi `restore`, `share`, `unshare`), dan tugas melarang edit `index.html` langsung. Payload ini disiapkan agar parent agent (yang memiliki tool artefak) dapat menerapkan edit dalam 3 langkah `artifact.edit` — satu per bahasa — pada slug `prototipe-geometri-al-qur-an`.

## Kunci model

- Kunci: `maidah` (terverifikasi dari `index.html`, blok mulai offset 962819; `pivotIndex: -1`, `mapStatus: "validated"`).
- Lokasi: akhir string `modelNote` model `maidah`, ketiga bahasa (`id` / `en` / `ar`).
- Tidak ada perubahan rentang/status/pivot; hero tetap 110 model; tidak ada model lain yang disentuh; `standar-korpus.md` tidak disentuh.

## Cara pakai (per bahasa)

Lakukan 3× `artifact.edit` pada slug `prototipe-geometri-al-qur-an`, masing-masing dengan `old_text` = ekor modelNote bahasa itu (160 karakter terakhir, UNIK — masing-masing muncul tepat 1× di `index.html`, sudah dicek) dan `new_text` = ekor yang sama + `\n\n` + catatan bahasa itu. Catatan tidak mengandung tanda kutip ganda (`"`) maupun backslash, jadi aman disisipkan dalam string JS berdelimitasi `"`.

### ID

**old_text (160 karakter terakhir modelNote saat ini):**

```
cetak ulang Peeters 2017; terjemahan Arab Dar al-Mashriq, Beirut, 2016 (terj. ʿA. Salih); AbeBooks bekas mulai USD 48,21. Peringatan Sinai (2017) tetap berlaku.
```

**Catatan yang disisipkan (setelah `\n\n`):**

```
CATATAN (2026-12-01, §9A butir 29; Cuypers, The Banquet, edisi Arab Dar al-Mashriq 2016 — dibaca langsung, TERVALIDASI atribusi): (a) Pengelompokan level surah (Bab 14 hlm. 479): [a] = [a1+a2] 1–26 + [a3+a4] 27–50 + [a5] 51–71; [b] = [b1] 72–86 + [b2] 87–108 + [b3] 109–120 — simetri 3↔3 sub-bagian. (b) [b] konsentris: b2 (87–108) adalah al-silsilah al-markaziyyah (Lamḥah hlm. 44). (c) Pusat perikop 20–26 = 5:23c-e («ادخلوا عليهم الباب…») — TEGAS: pusat PERIKOP, BUKAN poros surah; perikop 20–26 diparalelkan dengan QS 110 keseluruhan, 5:3l-n ↔ 110:2, dan 5:3 ↔ 20–26 (Bab 14 hlm. 481–491). (d) Tautan 5:117 ↔ QS 112: kedua unit berakhir dengan syahadat tauhid + kesaksian Isa (Bab 14 hlm. 490–491). (e) Salah cetak edisi Arab hlm. 481: tertulis ayat 23 soal kutipan Mishnah; yang benar 5:32 (edisi Inggris: 'v. 5:32, quotation from the Mishnah'). Bab 5 dan Bab 13 sendiri belum terbaca (berkas Arab parsial 88 hlm.); edisi Inggris Bab 13 disetujui sebagai primer (§9A butir 29) dan diminta via ILL.
```

Panjang modelNote ID: 2281 → 3285 karakter.

### EN

**old_text (160 karakter terakhir modelNote saat ini):**

```
reprint 2017; Arabic translation, Dar al-Mashriq, Beirut, 2016 (trans. ʿA. Salih); used copies on AbeBooks from USD 48.21. Sinai's (2017) warning still applies.
```

**Catatan yang disisipkan (setelah `\n\n`):**

```
NOTE (2026-12-01, §9A item 29; Cuypers, The Banquet, Arabic ed. Dar al-Mashriq 2016 — read directly, VALIDATED attribution): (a) Surah-level grouping (Ch. 14, p. 479): [a] = [a1+a2] 1–26 + [a3+a4] 27–50 + [a5] 51–71; [b] = [b1] 72–86 + [b2] 87–108 + [b3] 109–120 — a 3↔3 symmetry of sub-sections. (b) [b] is concentric: b2 (87–108) is al-silsilah al-markaziyyah (Lamḥah, p. 44). (c) Centre of pericope 20–26 = 5:23c-e ('Enter upon them by the gate…') — EXPLICITLY a PERICOPE centre, NOT a surah pivot; pericope 20–26 is paralleled with QS 110 as a whole, 5:3l-n ↔ 110:2, and 5:3 ↔ 20–26 (Ch. 14, pp. 481–491). (d) Link 5:117 ↔ QS 112: both units end with the testimony of tawhid + Isa's testimony (Ch. 14, pp. 490–491). (e) Misprint in the Arabic edition, p. 481: verse 23 is written for the Mishnah quotation; the correct verse is 5:32 (English ed.: 'v. 5:32, quotation from the Mishnah'). Chapters 5 and 13 themselves remain unread (the Arabic file is a partial 88-page file); the English edition of Ch. 13 is approved as primer (§9A item 29) and requested via ILL.
```

Panjang modelNote EN: 2257 → 3326 karakter.

### AR

**old_text (160 karakter terakhir modelNote saat ini):**

```
: Le Festin إعادة طبع Peeters ‏2017؛ والترجمة العربية دار المشرق، بيروت، 2016 (ترجمة ع. صالح)؛ ونسخ مستعملة في AbeBooks من USD ‏48.21. وتحذير سيناي (2017) سارٍ.
```

**Catatan yang disisipkan (setelah `\n\n`):**

```
ملاحظة (2026-12-01، البند 29 من §9A؛ كويبرس، المائدة، الطبعة العربية دار المشرق 2016 — قُرئت مباشرة، النسبة موثّقة): (أ) تجميع مستوى السورة (الفصل 14، ص 479): [أ] = [أ1+أ2] 1–26 + [أ3+أ4] 27–50 + [أ5] 51–71؛ [ب] = [ب1] 72–86 + [ب2] 87–108 + [ب3] 109–120 — تناظر 3↔3 بين الشعب الفرعية. (ب) [ب] محورية: ب2 (87–108) هي السلسلة المركزية (اللمحة، ص 44). (ج) مركز المقطع 20–26 = 5:23ج-ه («ادخلوا عليهم الباب…») — صراحةً: مركز مقطع، وليس محور السورة؛ المقطع 20–26 موازٍ لسورة النصر كلها، و5:3ل-ن ↔ 110:2، و5:3 ↔ 20–26 (الفصل 14، ص 481–491). (د) ارتباط 5:117 ↔ سورة الإخلاص (112): الوحدتان تنتهيان بشهادة التوحيد + شهادة عيسى (الفصل 14، ص 490–491). (هـ) خطأ مطبعي في الطبعة العربية ص 481: كُتبت الآية 23 لاقتباس المشناه؛ والصواب 5:32 (الطبعة الإنجليزية: 'v. 5:32, quotation from the Mishnah'). الفصلان 5 و13 نفسيهما لم يُقرأا بعد (الملف العربي جزئي، 88 صفحة)؛ الطبعة الإنجليزية للفصل 13 معتمدة كمصدر أولي (البند 29 من §9A) ومطلوبة عبر الإعارة بين المكتبات.
```

Panjang modelNote AR: 1945 → 2895 karakter.

## Verifikasi pasca-edit (wajib)

1. `node --check` lolos pada skrip hasil edit (baseline sebelum edit: lolos — skrip inline tunggal 2.310.369 karakter di `index.html`, dicek 2026-12-01).
2. Hero tetap menyebut 110 model (teks hero saat ini: "110 model cincin per surah (Bagian 1)…").
3. Hanya model `maidah` yang berubah — bandingkan byte model lain sebelum/sesudah.
4. Catatan hadir di ujung `modelNote` ID, EN, dan AR model `maidah`.

## Baseline yang sudah dicek subagent (2026-12-01)

- Dossier sumber dibaca penuh: `hidden_files/dossier-banquet-bab13-arab.md` (322 baris) — isinya sesuai ringkasan tugas; notasi anggota Latin abjad (23c-e, 3l-n) dipakai dalam catatan, sesuai §9.2 dossier.
- `modelNote` ID saat ini 2.281 karakter, EN 2.257, AR 1.945; ekor ketiganya berakhir pada kalimat peringatan Sinai (2017) — catatan baru disisipkan setelahnya.
- `index.html` lokal: `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html` (2.907.961 byte, tidak diedit).
