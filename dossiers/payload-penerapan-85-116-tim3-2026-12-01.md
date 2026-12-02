# Payload penerapan — §9A 94–98 (Gelombang 1, Tim 3: duha / sharh / tin / qadr / bayyinah)

**Status: USULAN — BELUM DISETUJUI PENGGUNA. Payload penerapan saja; TIDAK ada edit live.**

**Sumber primer (kelima model):** Michel Cuypers, « Structures rhétoriques des sourates 92 à 98 »,
*Annales islamologiques* 34 (2000), hlm. 95–138, IFAO — dibaca penuh 4.055 baris dari situs penerbit
IFAO (https://www.ifao.egnet.net/anisl/034/06). Lab mengutip 2000 (kaki halaman PDF: “Annales islamologiques 34—2000”).
Teks putusan otoritatif: `hidden_files/validasi-otomatis-gelombang1-kelompok-B.md` §D1–§D5 (butir §9A 94–98).

**Sifat perubahan:** atribusi SAJA (`mapStatus`, judul, sumber, `modelNote`, tombol, `MODEL_NAMES`).
Segmen, `pivotIndex`, teks Arab, dan `RING_FOR_SURAH` TIDAK berubah; skema tetap DRAF. Preseden: §9A 70/81/82
(khususnya `layl` butir 82 — `mapStatus: "validated"`, judul/sumber/modelNote/tombol/`MODEL_NAMES` — lihat
`hidden_files/payload-prototipe-layl-2026-12-01.md`). Hanya kelima model ini — model lain jangan disentuh.

**Temuan ekstraksi (penting):** kelima model **TIDAK memiliki field `mapStatus`** di live
(bukan nilai `"draft"` eksplisit). Tanpa field itu `mapBadge()` mengembalikan lencana DRAF. Karena itu operasi `mapStatus` berupa
**penyisipan** satu baris `mapStatus: "validated",` tepat sebelum `pivotIndex`, mengikuti pola `layl`
(di `layl`, `mapStatus` mendahului `pivotIndex`). Nilai yang dipakai `"validated"` — BUKAN
`"validatedAttr"` — sesuai instruksi tugas dan preseden butir 82 (butir 81 `alaqCuypers` juga `"validated"`).

**Caveat umum 2018:** kalimat caveat sudah ada verbatim dalam `modelNote` live tiap model
(ID: “CATATAN KEJUJURAN: skema dari artikel Prancis 2000; revisi edisi buku Inggris 2018 belum terverifikasi.”;
EN: “HONESTY NOTE: the scheme is from the 2000 French article; the 2018 English book edition's revisions are
unverified.”; AR: “وملاحظة صدق: المخطط من المقال الفرنسي 2000؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة.”).
Kalimat atribusi yang ditambahkan di akhir tiap `modelNote` tetap menyebut caveat itu satu kali (klausa
“revisi buku Inggris 2018 belum terverifikasi” / setara EN/AR), sesuai instruksi tugas — peninjau dapat
mencoret klausa itu bila menganggap pengulangan tidak perlu, tanpa mengubah operasi lain.

**Tidak disentuh payload ini:** teks `stat1` hero (“terbaru … QS 92 Al-Layl …”) — setelah butir 85–102
diterapkan, baris “terbaru” itu menjadi kedaluwarsa; pembaruannya diserahkan kepada koordinator (satu baris,
terakhir-menang) dan BUKAN bagian dari operasi di bawah. Kaitan antar-surah Lapisan 5 (mis. “92→93 — Layl → Duha”,
“93→94 — Duha → Sharh”, sudah TERVALIDASI sebagai LINK) juga tidak disentuh — itu status kaitan, bukan status model.

**Verifikasi wajib sesudah terap:** tiap jangkar lama 0×; tiap string baru 1× per lokasi; `mapStatus: "validated"`
pada blok kelima model; hero 117; kunci `RING_MODELS` 117; total `pivotIndex` tidak berubah; `node --check` lolos;
tidak ada kunci/model lain berubah (diff hanya 16 hunk di lokasi yang terdaftar di bawah).

## Butir 94 — `duha` (QS 93 Ad-Duha, AnIsl 34 §3)

**Lokasi live:** RING_MODELS baris 4664–4681; tombol statis baris 658; btn i18n baris 1145 (id) / 1250 (en) / 1355 (ar); `MODEL_NAMES` baris 7947 (satu baris raksasa);
`RING_FOR_SURAH` baris 8374 (`93:"duha"`, `94:"sharh"`, `95:"tin"`, `97:"qadr"`, `98:"bayyinah"` — TIDAK berubah).
**Nilai live saat ini:** `mapStatus` TIDAK ADA; `pivotIndex: -1` (tidak berubah).

### Operasi 94-1 mapStatus (sisip — field belum ada di live)

**Jangkar (lama, unik 1× di live):**
```
duha: {
  pivotIndex: -1,
```

**Baru:**
```
duha: {
  mapStatus: "validated",
  pivotIndex: -1,
```

### Operasi 94-2 title.id

**Jangkar (lama, unik 1× di live):**
```
Struktur paralel — Ad-Duha (QS 93), Cuypers 2000: dua morceau sejajar 1–5 // 6–11, masing-masing dua segmen — BUKAN cincin tingkat surah (DRAF)
```

**Baru:**
```
Struktur paralel — Ad-Duha (QS 93), Cuypers 2000: dua morceau sejajar 1–5 // 6–11, masing-masing dua segmen — BUKAN cincin tingkat surah (TERVALIDASI atribusi; skema tetap DRAF)
```

### Operasi 94-3 title.en

**Jangkar (lama, unik 1× di live):**
```
Parallel structure — Ad-Duha (QS 93), Cuypers 2000: two parallel morceaux 1–5 // 6–11, each of two segments — NOT a surah-level ring (DRAFT)
```

**Baru:**
```
Parallel structure — Ad-Duha (QS 93), Cuypers 2000: two parallel morceaux 1–5 // 6–11, each of two segments — NOT a surah-level ring (VALIDATED attribution; scheme stays DRAFT)
```

### Operasi 94-4 title.ar

**Jangkar (lama, unik 1× di live):**
```
بنية متوازية — الضحى (93)، كويبرس 2000: مقطعان متوازيان 1–5 // 6–11، وكل منهما من مقطعين — ليست حلقة على مستوى السورة (مسودة)
```

**Baru:**
```
بنية متوازية — الضحى (93)، كويبرس 2000: مقطعان متوازيان 1–5 // 6–11، وكل منهما من مقطعين — ليست حلقة على مستوى السورة (موثّقة النسبة؛ المخطط يبقى مسودة)
```

### Operasi 94-5 source.id

**Jangkar (lama, unik 1× di live):**
```
Michel Cuypers, « Structures rhétoriques des sourates 92 à 98 », Annales islamologiques 34 (2000), hlm. 95–138, IFAO — §3 QS 93, teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/034/06); status model DRAF
```

**Baru:**
```
Michel Cuypers, « Structures rhétoriques des sourates 92 à 98 », Annales islamologiques 34 (2000), hlm. 95–138, IFAO — §3 QS 93, teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/034/06); status model: atribusi TERVALIDASI; skema DRAF
```

### Operasi 94-6 source.en

**Jangkar (lama, unik 1× di live):**
```
Michel Cuypers, 'Structures rhétoriques des sourates 92 à 98', Annales islamologiques 34 (2000), pp. 95–138, IFAO — §3 on QS 93, the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/034/06); DRAFT model status
```

**Baru:**
```
Michel Cuypers, 'Structures rhétoriques des sourates 92 à 98', Annales islamologiques 34 (2000), pp. 95–138, IFAO — §3 on QS 93, the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/034/06); model status: attribution VALIDATED; scheme DRAFT
```

### Operasi 94-7 source.ar

**Jangkar (lama, unik 1× di live):**
```
ميشيل كويبرس، «Structures rhétoriques des sourates 92 à 98»، Annales islamologiques ‏34 (2000)، ص 95–138، IFAO — الفقرة 3 عن سورة 93، والنص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/034/06)؛ حالة النموذج مسودة
```

**Baru:**
```
ميشيل كويبرس، «Structures rhétoriques des sourates 92 à 98»، Annales islamologiques ‏34 (2000)، ص 95–138، IFAO — الفقرة 3 عن سورة 93، والنص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/034/06)؛ حالة النموذج: النسبة موثّقة؛ المخطط مسودة
```

### Operasi 94-8 modelNote.id (pembuka + kalimat atribusi)

**Jangkar (lama, unik 1× di live):**
```
MASUK PROTOTIPE sebagai DRAF — dengan CATATAN BENTUK yang wajib dibaca: surah ini BUKAN cincin tingkat surah menurut Cuypers (AnIsl 34, 2000, §3), melainkan DUA MORCEAU PARALEL 1–5 // 6–11; morceau pertama: sumpah (1–3) + janji (4–5); morceau kedua: tiga pertolongan masa lalu (6–8) + tiga perintah (9–11), berkorespondensi anggota-ke-anggota (6↔9 yatim, 7↔10 yang tersesat/peminta, 8↔11 dicukupi → ceritakan nikmat). Model ini ditampilkan sebagai dua sisi sejajar, bukan cincin — jangan dibaca sebagai struktur konsentris. CATATAN TAFSIR: Cuypers membaca 93:4 secara non-eskatologis ('yang kemudian lebih baik daripada yang permulaan (misi)'), berbeda dari terjemahan eskatologis Kemenag/Saheeh — lihat catatan segmen A. CATATAN KEJUJURAN: skema dari artikel Prancis 2000; revisi edisi buku Inggris 2018 belum terverifikasi. Peringatan Sinai (2017) tetap berlaku.
```

**Baru:**
```
MASUK PROTOTIPE sebagai DRAF — ATRIBUSI TERVALIDASI 2026-12-01 (butir 94) — dengan CATATAN BENTUK yang wajib dibaca: surah ini BUKAN cincin tingkat surah menurut Cuypers (AnIsl 34, 2000, §3), melainkan DUA MORCEAU PARALEL 1–5 // 6–11; morceau pertama: sumpah (1–3) + janji (4–5); morceau kedua: tiga pertolongan masa lalu (6–8) + tiga perintah (9–11), berkorespondensi anggota-ke-anggota (6↔9 yatim, 7↔10 yang tersesat/peminta, 8↔11 dicukupi → ceritakan nikmat). Model ini ditampilkan sebagai dua sisi sejajar, bukan cincin — jangan dibaca sebagai struktur konsentris. CATATAN TAFSIR: Cuypers membaca 93:4 secara non-eskatologis ('yang kemudian lebih baik daripada yang permulaan (misi)'), berbeda dari terjemahan eskatologis Kemenag/Saheeh — lihat catatan segmen A. CATATAN KEJUJURAN: skema dari artikel Prancis 2000; revisi edisi buku Inggris 2018 belum terverifikasi. Peringatan Sinai (2017) tetap berlaku. ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 94): AnIsl 34 (2000) §3 dibaca penuh dari situs penerbit IFAO (https://www.ifao.egnet.net/anisl/034/06); dua morceau paralel 1–5 // 6–11, masing-masing dua segmen (1–3 / 4–5 // 6–8 / 9–11), korespondensi 6↔9, 7↔10, 8↔11 dan simetri penutup 5↔11 terverifikasi; bacaan Cuypers atas 93:4 yang non-eskatologis dicatat sebagai tafsir penulis, bukan putusan lab; revisi buku Inggris 2018 belum terverifikasi; skema tetap DRAF sebagai struktur paralel, bukan cincin. TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema.
```

### Operasi 94-9 modelNote.en (pembuka + kalimat atribusi)

**Jangkar (lama, unik 1× di live):**
```
ENTERS THE PROTOTYPE as DRAFT — with a MANDATORY FORM NOTE: this surah is NOT a surah-level ring in Cuypers (AnIsl 34, 2000, §3), but TWO PARALLEL MORCEAUX 1–5 // 6–11; the first morceau: oaths (1–3) + promise (4–5); the second: three past helps (6–8) + three commands (9–11), corresponding member by member (6↔9 orphan, 7↔10 the lost one / the asker, 8↔11 enriched → proclaim the favour). This model is shown as two parallel sides, not a ring — do not read it as a concentric structure. INTERPRETATION NOTE: Cuypers reads 93:4 non-eschatologically ('what comes later is better than the beginning (of the mission)'), unlike the eschatological Kemenag/Saheeh renderings — see the note on segment A. HONESTY NOTE: the scheme is from the 2000 French article; the 2018 English book edition's revisions are unverified. Sinai's (2017) warning still applies.
```

**Baru:**
```
ENTERS THE PROTOTYPE as DRAFT — ATTRIBUTION VALIDATED 2026-12-01 (item 94) — with a MANDATORY FORM NOTE: this surah is NOT a surah-level ring in Cuypers (AnIsl 34, 2000, §3), but TWO PARALLEL MORCEAUX 1–5 // 6–11; the first morceau: oaths (1–3) + promise (4–5); the second: three past helps (6–8) + three commands (9–11), corresponding member by member (6↔9 orphan, 7↔10 the lost one / the asker, 8↔11 enriched → proclaim the favour). This model is shown as two parallel sides, not a ring — do not read it as a concentric structure. INTERPRETATION NOTE: Cuypers reads 93:4 non-eschatologically ('what comes later is better than the beginning (of the mission)'), unlike the eschatological Kemenag/Saheeh renderings — see the note on segment A. HONESTY NOTE: the scheme is from the 2000 French article; the 2018 English book edition's revisions are unverified. Sinai's (2017) warning still applies. ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 94): AnIsl 34 (2000) §3 read in full from the publisher's IFAO site (https://www.ifao.egnet.net/anisl/034/06); the two parallel morceaux 1–5 // 6–11, each of two segments (1–3 / 4–5 // 6–8 / 9–11), the correspondences 6↔9, 7↔10, 8↔11 and the closing symmetry 5↔11 verified; Cuypers' non-eschatological reading of 93:4 is recorded as the author's interpretation, not a lab ruling; the 2018 English book edition's revisions are unverified; the scheme stays DRAFT as a parallel structure, not a ring. VALIDATED here means attribution verified from primary evidence, not the truth of the scheme.
```

### Operasi 94-10 modelNote.ar (pembuka + kalimat atribusi)

**Jangkar (lama, unik 1× di live):**
```
يدخل النموذج مسودةً — مع ملاحظة شكل إلزامية: هذه السورة ليست حلقة على مستوى السورة عند كويبرس (AnIsl ‏34، 2000، §3)، بل مقطعان متوازيان 1–5 // 6–11؛ المقطع الأول: قسمان (1–3) + وعد (4–5)؛ والثاني: ثلاث معونات ماضية (6–8) + ثلاثة أوامر (9–11)، وتتقابل عضوًا بعضو (6↔9 اليتيم، 7↔10 الضال / السائل، 8↔11 أُغني ← حدّث بالنعمة). ويُعرض هذا النموذج طرفين متوازيين، لا حلقة — فلا يُقرأ بنيةً متحدة المركز. وملاحظة تفسيرية: يقرأ كويبرس 93:4 قراءة غير أخروية («الآخر خير من الأولى (في الدعوة)»)، خلافًا لترجمتي Kemenag وSaheeh الأخرويتين — انظر ملاحظة المقطع A. وملاحظة صدق: المخطط من المقال الفرنسي 2000؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة. وتحذير سيناي (2017) سارٍ.
```

**Baru:**
```
يدخل النموذج مسودةً — والنسبة موثّقة 2026-12-01 (البند 94) — مع ملاحظة شكل إلزامية: هذه السورة ليست حلقة على مستوى السورة عند كويبرس (AnIsl ‏34، 2000، §3)، بل مقطعان متوازيان 1–5 // 6–11؛ المقطع الأول: قسمان (1–3) + وعد (4–5)؛ والثاني: ثلاث معونات ماضية (6–8) + ثلاثة أوامر (9–11)، وتتقابل عضوًا بعضو (6↔9 اليتيم، 7↔10 الضال / السائل، 8↔11 أُغني ← حدّث بالنعمة). ويُعرض هذا النموذج طرفين متوازيين، لا حلقة — فلا يُقرأ بنيةً متحدة المركز. وملاحظة تفسيرية: يقرأ كويبرس 93:4 قراءة غير أخروية («الآخر خير من الأولى (في الدعوة)»)، خلافًا لترجمتي Kemenag وSaheeh الأخرويتين — انظر ملاحظة المقطع A. وملاحظة صدق: المخطط من المقال الفرنسي 2000؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة. وتحذير سيناي (2017) سارٍ. رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 94): ‏AnIsl 34 (2000) مقروء كاملًا من موقع الناشر ‏IFAO (‏https://www.ifao.egnet.net/anisl/034/06)؛ والفقرة 3 عن سورة 93 موثّقة (المقطعان المتوازيان 1–5 // 6–11، وكل منهما من مقطعين 1–3 / 4–5 // 6–8 / 9–11، والمقابلات ‏6↔9 و‏7↔10 و‏8↔11، والتناظر الختامي ‏5↔11)؛ وقراءة كويبرس غير الأخروية للآية 93:4 مسجلة تفسيرًا للمؤلف لا قرارًا للمختبر؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة؛ والمخطط يبقى مسودة بوصفه بنية متوازية لا حلقة. و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط.
```

### Operasi 94-11 button statis (HTML)

**Jangkar (lama, unik 1× di live):**
```
Ad-Duha (93) — dua morceau paralel, BUKAN cincin (DRAF)</button>
```

**Baru:**
```
Ad-Duha (93) — dua morceau paralel, BUKAN cincin (TERVALIDASI atribusi; skema tetap DRAF)</button>
```

### Operasi 94-12 btn.id

**Jangkar (lama, unik 1× di live):**
```
btnDuha: "Ad-Duha (93) — dua morceau paralel, BUKAN cincin (DRAF)"
```

**Baru:**
```
btnDuha: "Ad-Duha (93) — dua morceau paralel, BUKAN cincin (TERVALIDASI atribusi; skema tetap DRAF)"
```

### Operasi 94-13 btn.en

**Jangkar (lama, unik 1× di live):**
```
btnDuha: "Ad-Duha (93) — two parallel morceaux, NOT a ring (DRAFT)"
```

**Baru:**
```
btnDuha: "Ad-Duha (93) — two parallel morceaux, NOT a ring (VALIDATED attribution; scheme stays DRAFT)"
```

### Operasi 94-14 btn.ar

**Jangkar (lama, unik 1× di live):**
```
btnDuha: "الضحى (93) — مقطعان متوازيان، ليست حلقة (مسودة)"
```

**Baru:**
```
btnDuha: "الضحى (93) — مقطعان متوازيان، ليست حلقة (موثّقة النسبة؛ المخطط يبقى مسودة)"
```

### Operasi 94-15 MODEL_NAMES

**Jangkar (lama, unik 1× di live):**
```
duha:"Ad-Duha (93) — paralel Cuypers 2000 (DRAF)"
```

**Baru:**
```
duha:"Ad-Duha (93) — paralel Cuypers 2000 (TERVALIDASI atribusi)"
```


## Butir 95 — `sharh` (QS 94 Asy-Syarh, AnIsl 34 §4)

**Lokasi live:** RING_MODELS baris 4682–4704; tombol statis baris 659; btn i18n baris 1145 (id) / 1250 (en) / 1355 (ar); `MODEL_NAMES` baris 7947 (satu baris raksasa);
`RING_FOR_SURAH` baris 8374 (`93:"duha"`, `94:"sharh"`, `95:"tin"`, `97:"qadr"`, `98:"bayyinah"` — TIDAK berubah).
**Nilai live saat ini:** `mapStatus` TIDAK ADA; `pivotIndex: 1` (tidak berubah).

### Operasi 95-1 mapStatus (sisip — field belum ada di live)

**Jangkar (lama, unik 1× di live):**
```
sharh: {
  pivotIndex: 1,
```

**Baru:**
```
sharh: {
  mapStatus: "validated",
  pivotIndex: 1,
```

### Operasi 95-2 title.id

**Jangkar (lama, unik 1× di live):**
```
Struktur konsentris — Asy-Syarh (QS 94), Cuypers 2000: A 1–4 / x 5–6 / A′ 7–8, pusat 'bersama kesulitan ada kemudahan' (DRAF)
```

**Baru:**
```
Struktur konsentris — Asy-Syarh (QS 94), Cuypers 2000: A 1–4 / x 5–6 / A′ 7–8, pusat 'bersama kesulitan ada kemudahan' (TERVALIDASI atribusi; skema tetap DRAF)
```

### Operasi 95-3 title.en

**Jangkar (lama, unik 1× di live):**
```
Concentric structure — Ash-Sharh (QS 94), Cuypers 2000: A 1–4 / x 5–6 / A′ 7–8, centre 'with hardship there is ease' (DRAFT)
```

**Baru:**
```
Concentric structure — Ash-Sharh (QS 94), Cuypers 2000: A 1–4 / x 5–6 / A′ 7–8, centre 'with hardship there is ease' (VALIDATED attribution; scheme stays DRAFT)
```

### Operasi 95-4 title.ar

**Jangkar (lama, unik 1× di live):**
```
بنية متحدة المركز — الشرح (94)، كويبرس 2000: A ‏1–4 / x ‏5–6 / A′ ‏7–8، المركز «إن مع العسر يسرًا» (مسودة)
```

**Baru:**
```
بنية متحدة المركز — الشرح (94)، كويبرس 2000: A ‏1–4 / x ‏5–6 / A′ ‏7–8، المركز «إن مع العسر يسرًا» (موثّقة النسبة؛ المخطط يبقى مسودة)
```

### Operasi 95-5 source.id

**Jangkar (lama, unik 1× di live):**
```
Michel Cuypers, « Structures rhétoriques des sourates 92 à 98 », Annales islamologiques 34 (2000), hlm. 95–138, IFAO — §4 QS 94, teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/034/06); status model DRAF
```

**Baru:**
```
Michel Cuypers, « Structures rhétoriques des sourates 92 à 98 », Annales islamologiques 34 (2000), hlm. 95–138, IFAO — §4 QS 94, teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/034/06); status model: atribusi TERVALIDASI; skema DRAF
```

### Operasi 95-6 source.en

**Jangkar (lama, unik 1× di live):**
```
Michel Cuypers, 'Structures rhétoriques des sourates 92 à 98', Annales islamologiques 34 (2000), pp. 95–138, IFAO — §4 on QS 94, the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/034/06); DRAFT model status
```

**Baru:**
```
Michel Cuypers, 'Structures rhétoriques des sourates 92 à 98', Annales islamologiques 34 (2000), pp. 95–138, IFAO — §4 on QS 94, the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/034/06); model status: attribution VALIDATED; scheme DRAFT
```

### Operasi 95-7 source.ar

**Jangkar (lama, unik 1× di live):**
```
ميشيل كويبرس، «Structures rhétoriques des sourates 92 à 98»، Annales islamologiques ‏34 (2000)، ص 95–138، IFAO — الفقرة 4 عن سورة 94، والنص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/034/06)؛ حالة النموذج مسودة
```

**Baru:**
```
ميشيل كويبرس، «Structures rhétoriques des sourates 92 à 98»، Annales islamologiques ‏34 (2000)، ص 95–138، IFAO — الفقرة 4 عن سورة 94، والنص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/034/06)؛ حالة النموذج: النسبة موثّقة؛ المخطط مسودة
```

### Operasi 95-8 modelNote.id (pembuka + kalimat atribusi)

**Jangkar (lama, unik 1× di live):**
```
MASUK PROTOTIPE sebagai DRAF. Skema TERVALIDASI sebagai atribusi Cuypers (AnIsl 34, 2000, §4): 'deux morceaux (1-4 / 7-8) encadrent le segment central (5-6)' — dua morceau mengapit segmen pusat 5–6. Pusat adalah hikmah ganda yang diulang: 'bersama kesulitan ada kemudahan' (5–6); ay. 5 dibaca sebagai penutup morceau pertama dan ay. 6 sebagai pembuka morceau terakhir (§4.4). Jangkar: kiasme internal 1↔4 dan paralelisme 1↔3, 2↔4 di morceau pertama; paronomase faraghta / fa-rghab di morceau terakhir. CATATAN KEJUJURAN: skema dari artikel Prancis 2000; revisi edisi buku Inggris 2018 belum terverifikasi. Peringatan Sinai (2017) tetap berlaku. Lapisan pasangan dengan QS 93 (Cuypers §5) dicatat di dossier, bukan sebagai model tersendiri.
```

**Baru:**
```
MASUK PROTOTIPE sebagai DRAF — ATRIBUSI TERVALIDASI 2026-12-01 (butir 95). Skema TERVALIDASI sebagai atribusi Cuypers (AnIsl 34, 2000, §4): 'deux morceaux (1-4 / 7-8) encadrent le segment central (5-6)' — dua morceau mengapit segmen pusat 5–6. Pusat adalah hikmah ganda yang diulang: 'bersama kesulitan ada kemudahan' (5–6); ay. 5 dibaca sebagai penutup morceau pertama dan ay. 6 sebagai pembuka morceau terakhir (§4.4). Jangkar: kiasme internal 1↔4 dan paralelisme 1↔3, 2↔4 di morceau pertama; paronomase faraghta / fa-rghab di morceau terakhir. CATATAN KEJUJURAN: skema dari artikel Prancis 2000; revisi edisi buku Inggris 2018 belum terverifikasi. Peringatan Sinai (2017) tetap berlaku. Lapisan pasangan dengan QS 93 (Cuypers §5) dicatat di dossier, bukan sebagai model tersendiri. ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 95): AnIsl 34 (2000) §4 dibaca penuh dari situs penerbit IFAO (https://www.ifao.egnet.net/anisl/034/06); struktur konsentris A 1–4 / x 5–6 / A′ 7–8 — dua morceau (1–4 / 7–8) membingkai segmen pusat (5–6) — terverifikasi; revisi buku Inggris 2018 belum terverifikasi; skema tetap DRAF. TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema.
```

### Operasi 95-9 modelNote.en (pembuka + kalimat atribusi)

**Jangkar (lama, unik 1× di live):**
```
ENTERS THE PROTOTYPE as DRAFT. The scheme is VALIDATED as a Cuypers attribution (AnIsl 34, 2000, §4): 'deux morceaux (1-4 / 7-8) encadrent le segment central (5-6)' — two morceaux frame the central segment 5–6. The centre is the doubled wisdom saying: 'with hardship there is ease' (5–6); v. 5 is read as the close of the first morceau and v. 6 as the opening of the last morceau (§4.4). Anchors: the internal chiasmus 1↔4 and the parallelisms 1↔3, 2↔4 in the first morceau; the paronomasia faraghta / fa-rghab in the last morceau. HONESTY NOTE: the scheme is from the 2000 French article; the 2018 English book edition's revisions are unverified. Sinai's (2017) warning still applies. The pair layer with QS 93 (Cuypers §5) is recorded in the dossier, not as a separate model.
```

**Baru:**
```
ENTERS THE PROTOTYPE as DRAFT — ATTRIBUTION VALIDATED 2026-12-01 (item 95). The scheme is VALIDATED as a Cuypers attribution (AnIsl 34, 2000, §4): 'deux morceaux (1-4 / 7-8) encadrent le segment central (5-6)' — two morceaux frame the central segment 5–6. The centre is the doubled wisdom saying: 'with hardship there is ease' (5–6); v. 5 is read as the close of the first morceau and v. 6 as the opening of the last morceau (§4.4). Anchors: the internal chiasmus 1↔4 and the parallelisms 1↔3, 2↔4 in the first morceau; the paronomasia faraghta / fa-rghab in the last morceau. HONESTY NOTE: the scheme is from the 2000 French article; the 2018 English book edition's revisions are unverified. Sinai's (2017) warning still applies. The pair layer with QS 93 (Cuypers §5) is recorded in the dossier, not as a separate model. ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 95): AnIsl 34 (2000) §4 read in full from the publisher's IFAO site (https://www.ifao.egnet.net/anisl/034/06); the concentric structure A 1–4 / x 5–6 / A′ 7–8 — two morceaux (1–4 / 7–8) framing the central segment (5–6) — verified; the 2018 English book edition's revisions are unverified; the scheme stays DRAFT. VALIDATED here means attribution verified from primary evidence, not the truth of the scheme.
```

### Operasi 95-10 modelNote.ar (pembuka + kalimat atribusi)

**Jangkar (lama, unik 1× di live):**
```
يدخل النموذج مسودةً. والمخطط موثّق بوصفه نسبةً إلى كويبرس (AnIsl ‏34، 2000، §4): «deux morceaux (1-4 / 7-8) encadrent le segment central (5-6)» — مقطعان يؤطران المقطع المركزي 5–6. والمركز حكمة مضاعفة مكررة: «إن مع العسر يسرًا» (5–6)؛ والآية 5 خاتمة المقطع الأول والآية 6 فاتحة المقطع الأخير (§4.4). والمراسي: الكياسما الداخلي 1↔4 والتوازيان 1↔3 و2↔4 في المقطع الأول؛ والجناس فرغت / فارغب في المقطع الأخير. وملاحظة صدق: المخطط من المقال الفرنسي 2000؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة. وتحذير سيناي (2017) سارٍ. وطبقة الزوج مع سورة 93 (كويبرس §5) مسجلة في الملف، لا نموذجًا مستقلًا.
```

**Baru:**
```
يدخل النموذج مسودةً — والنسبة موثّقة 2026-12-01 (البند 95). والمخطط موثّق بوصفه نسبةً إلى كويبرس (AnIsl ‏34، 2000، §4): «deux morceaux (1-4 / 7-8) encadrent le segment central (5-6)» — مقطعان يؤطران المقطع المركزي 5–6. والمركز حكمة مضاعفة مكررة: «إن مع العسر يسرًا» (5–6)؛ والآية 5 خاتمة المقطع الأول والآية 6 فاتحة المقطع الأخير (§4.4). والمراسي: الكياسما الداخلي 1↔4 والتوازيان 1↔3 و2↔4 في المقطع الأول؛ والجناس فرغت / فارغب في المقطع الأخير. وملاحظة صدق: المخطط من المقال الفرنسي 2000؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة. وتحذير سيناي (2017) سارٍ. وطبقة الزوج مع سورة 93 (كويبرس §5) مسجلة في الملف، لا نموذجًا مستقلًا. رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 95): ‏AnIsl 34 (2000) مقروء كاملًا من موقع الناشر ‏IFAO (‏https://www.ifao.egnet.net/anisl/034/06)؛ والفقرة 4 عن سورة 94 موثّقة (البنية المتحدة المركز A ‏1–4 / x ‏5–6 / A′ ‏7–8: مقطعان 1–4 / 7–8 يؤطران المقطع المركزي 5–6)؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة؛ والمخطط يبقى مسودة. و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط.
```

### Operasi 95-11 button statis (HTML)

**Jangkar (lama, unik 1× di live):**
```
Asy-Syarh (94) — cincin konsentris, pusat 5–6 (DRAF)</button>
```

**Baru:**
```
Asy-Syarh (94) — cincin konsentris, pusat 5–6 (TERVALIDASI atribusi; skema tetap DRAF)</button>
```

### Operasi 95-12 btn.id

**Jangkar (lama, unik 1× di live):**
```
btnSharh: "Asy-Syarh (94) — cincin konsentris, pusat 5–6 (DRAF)"
```

**Baru:**
```
btnSharh: "Asy-Syarh (94) — cincin konsentris, pusat 5–6 (TERVALIDASI atribusi; skema tetap DRAF)"
```

### Operasi 95-13 btn.en

**Jangkar (lama, unik 1× di live):**
```
btnSharh: "Ash-Sharh (94) — concentric ring, centre 5–6 (DRAFT)"
```

**Baru:**
```
btnSharh: "Ash-Sharh (94) — concentric ring, centre 5–6 (VALIDATED attribution; scheme stays DRAFT)"
```

### Operasi 95-14 btn.ar

**Jangkar (lama, unik 1× di live):**
```
btnSharh: "الشرح (94) — حلقة متحدة المركز، المركز 5–6 (مسودة)"
```

**Baru:**
```
btnSharh: "الشرح (94) — حلقة متحدة المركز، المركز 5–6 (موثّقة النسبة؛ المخطط يبقى مسودة)"
```

### Operasi 95-15 MODEL_NAMES

**Jangkar (lama, unik 1× di live):**
```
sharh:"Asy-Syarh (94) — Cuypers 2000 (DRAF)"
```

**Baru:**
```
sharh:"Asy-Syarh (94) — Cuypers 2000 (TERVALIDASI atribusi)"
```


## Butir 96 — `tin` (QS 95 At-Tin, AnIsl 34 §6)

**Lokasi live:** RING_MODELS baris 4705–4732; tombol statis baris 660; btn i18n baris 1145 (id) / 1250 (en) / 1355 (ar); `MODEL_NAMES` baris 7947 (satu baris raksasa);
`RING_FOR_SURAH` baris 8374 (`93:"duha"`, `94:"sharh"`, `95:"tin"`, `97:"qadr"`, `98:"bayyinah"` — TIDAK berubah).
**Nilai live saat ini:** `mapStatus` TIDAK ADA; `pivotIndex: 2` (tidak berubah).

### Operasi 96-1 mapStatus (sisip — field belum ada di live)

**Jangkar (lama, unik 1× di live):**
```
tin: {
  pivotIndex: 2,
```

**Baru:**
```
tin: {
  mapStatus: "validated",
  pivotIndex: 2,
```

### Operasi 96-2 title.id

**Jangkar (lama, unik 1× di live):**
```
Pendahuluan + konsentrisme kecil — At-Tin (QS 95), Cuypers 2000: pendahuluan 1–3 + A 4–5 / x 6 / A′ 7–8, pusat 'kecuali orang-orang yang beriman dan beramal saleh' (DRAF — konsentrisme kecil; ay. 6 diduga tambahan belakangan)
```

**Baru:**
```
Pendahuluan + konsentrisme kecil — At-Tin (QS 95), Cuypers 2000: pendahuluan 1–3 + A 4–5 / x 6 / A′ 7–8, pusat 'kecuali orang-orang yang beriman dan beramal saleh' (TERVALIDASI atribusi; skema tetap DRAF — konsentrisme kecil; ay. 6 diduga tambahan belakangan)
```

### Operasi 96-3 title.en

**Jangkar (lama, unik 1× di live):**
```
Introduction + small concentricism — At-Tin (QS 95), Cuypers 2000: introduction 1–3 + A 4–5 / x 6 / A′ 7–8, centre 'except those who believe and do righteous deeds' (DRAFT — slight concentricism; v. 6 suspected to be a later addition)
```

**Baru:**
```
Introduction + small concentricism — At-Tin (QS 95), Cuypers 2000: introduction 1–3 + A 4–5 / x 6 / A′ 7–8, centre 'except those who believe and do righteous deeds' (VALIDATED attribution; scheme stays DRAFT — slight concentricism; v. 6 suspected to be a later addition)
```

### Operasi 96-4 title.ar

**Jangkar (lama, unik 1× di live):**
```
مقدمة + تمركز صغير — التين (95)، كويبرس 2000: مقدمة 1–3 + A ‏4–5 / x ‏6 / A′ ‏7–8، المركز «إلا الذين آمنوا وعملوا الصالحات» (مسودة — تمركز صغير؛ والآية 6 يُظن أنها إضافة لاحقة)
```

**Baru:**
```
مقدمة + تمركز صغير — التين (95)، كويبرس 2000: مقدمة 1–3 + A ‏4–5 / x ‏6 / A′ ‏7–8، المركز «إلا الذين آمنوا وعملوا الصالحات» (موثّقة النسبة؛ المخطط يبقى مسودة — تمركز صغير؛ والآية 6 يُظن أنها إضافة لاحقة)
```

### Operasi 96-5 source.id

**Jangkar (lama, unik 1× di live):**
```
Michel Cuypers, « Structures rhétoriques des sourates 92 à 98 », Annales islamologiques 34 (2000), hlm. 95–138, IFAO — §6 QS 95, teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/034/06); status model DRAF
```

**Baru:**
```
Michel Cuypers, « Structures rhétoriques des sourates 92 à 98 », Annales islamologiques 34 (2000), hlm. 95–138, IFAO — §6 QS 95, teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/034/06); status model: atribusi TERVALIDASI; skema DRAF
```

### Operasi 96-6 source.en

**Jangkar (lama, unik 1× di live):**
```
Michel Cuypers, 'Structures rhétoriques des sourates 92 à 98', Annales islamologiques 34 (2000), pp. 95–138, IFAO — §6 on QS 95, the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/034/06); DRAFT model status
```

**Baru:**
```
Michel Cuypers, 'Structures rhétoriques des sourates 92 à 98', Annales islamologiques 34 (2000), pp. 95–138, IFAO — §6 on QS 95, the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/034/06); model status: attribution VALIDATED; scheme DRAFT
```

### Operasi 96-7 source.ar

**Jangkar (lama, unik 1× di live):**
```
ميشيل كويبرس، «Structures rhétoriques des sourates 92 à 98»، Annales islamologiques ‏34 (2000)، ص 95–138، IFAO — الفقرة 6 عن سورة 95، والنص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/034/06)؛ حالة النموذج مسودة
```

**Baru:**
```
ميشيل كويبرس، «Structures rhétoriques des sourates 92 à 98»، Annales islamologiques ‏34 (2000)، ص 95–138، IFAO — الفقرة 6 عن سورة 95، والنص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/034/06)؛ حالة النموذج: النسبة موثّقة؛ المخطط مسودة
```

### Operasi 96-8 modelNote.id (pembuka + kalimat atribusi)

**Jangkar (lama, unik 1× di live):**
```
MASUK PROTOTIPE sebagai DRAF — DENGAN DUA BATAS YANG HARUS DIBACA. (1) Cuypers hanya menyebut 'léger concentrisme' (konsentrisme KECIL) — dan hanya untuk morceau 4–8, bukan untuk surah secara keseluruhan; pendahuluan 1–3 berdiri di luar konsentrisme itu (seperti pendahuluan 1–4 pada QS 92). Model ini BUKAN cincin tingkat surah penuh. (2) Cuypers mencatat (mengutip Blachère) bahwa ay. 6 — pusat model ini — 'hampir sama persis dengan [QS] 84:25' dan diduga TAMBAHAN BELAKANGAN untuk memasukkan pengecualian atas kutukan umum ay. 5; sebelum interpolasi itu, morceau 4–8 hanyalah dua bimembre (4–5 // 7–8) tanpa pusat. Status pusat ay. 6 bergantung pada penerimaan teks sebagaimana adanya. CATATAN KEJUJURAN: skema dari artikel Prancis 2000; revisi edisi buku Inggris 2018 belum terverifikasi. Peringatan Sinai (2017) tetap berlaku.
```

**Baru:**
```
MASUK PROTOTIPE sebagai DRAF — ATRIBUSI TERVALIDASI 2026-12-01 (butir 96) — DENGAN DUA BATAS YANG HARUS DIBACA. (1) Cuypers hanya menyebut 'léger concentrisme' (konsentrisme KECIL) — dan hanya untuk morceau 4–8, bukan untuk surah secara keseluruhan; pendahuluan 1–3 berdiri di luar konsentrisme itu (seperti pendahuluan 1–4 pada QS 92). Model ini BUKAN cincin tingkat surah penuh. (2) Cuypers mencatat (mengutip Blachère) bahwa ay. 6 — pusat model ini — 'hampir sama persis dengan [QS] 84:25' dan diduga TAMBAHAN BELAKANGAN untuk memasukkan pengecualian atas kutukan umum ay. 5; sebelum interpolasi itu, morceau 4–8 hanyalah dua bimembre (4–5 // 7–8) tanpa pusat. Status pusat ay. 6 bergantung pada penerimaan teks sebagaimana adanya. CATATAN KEJUJURAN: skema dari artikel Prancis 2000; revisi edisi buku Inggris 2018 belum terverifikasi. Peringatan Sinai (2017) tetap berlaku. ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 96): AnIsl 34 (2000) §6 dibaca penuh dari situs penerbit IFAO (https://www.ifao.egnet.net/anisl/034/06); 'léger concentrisme' dengan segmen pusat (6) diapit segmen ekstrem simetris 4–5 / 7–8 terverifikasi — bukan cincin penuh; hipotesis Blachère bahwa ay. 6 diduga tambahan belakangan dicatat sebagaimana dicatat Cuypers sendiri; revisi buku Inggris 2018 belum terverifikasi; skema tetap DRAF. TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema.
```

### Operasi 96-9 modelNote.en (pembuka + kalimat atribusi)

**Jangkar (lama, unik 1× di live):**
```
ENTERS THE PROTOTYPE as DRAFT — WITH TWO LIMITS THAT MUST BE READ. (1) Cuypers speaks only of a 'léger concentrisme' (SLIGHT concentricism) — and only for morceau 4–8, not for the surah as a whole; the introduction 1–3 stands outside that concentricism (as the introduction 1–4 does in QS 92). This model is NOT a full surah-level ring. (2) Cuypers records (quoting Blachère) that v. 6 — this model's centre — is 'almost identical to [QS] 84:25' and is suspected to be a LATER ADDITION introducing an exception to the general condemnation of v. 5; before that interpolation, morceau 4–8 was simply two bimembers (4–5 // 7–8) with no centre. The status of v. 6 as centre depends on accepting the text as it stands. HONESTY NOTE: the scheme is from the 2000 French article; the 2018 English book edition's revisions are unverified. Sinai's (2017) warning still applies.
```

**Baru:**
```
ENTERS THE PROTOTYPE as DRAFT — ATTRIBUTION VALIDATED 2026-12-01 (item 96) — WITH TWO LIMITS THAT MUST BE READ. (1) Cuypers speaks only of a 'léger concentrisme' (SLIGHT concentricism) — and only for morceau 4–8, not for the surah as a whole; the introduction 1–3 stands outside that concentricism (as the introduction 1–4 does in QS 92). This model is NOT a full surah-level ring. (2) Cuypers records (quoting Blachère) that v. 6 — this model's centre — is 'almost identical to [QS] 84:25' and is suspected to be a LATER ADDITION introducing an exception to the general condemnation of v. 5; before that interpolation, morceau 4–8 was simply two bimembers (4–5 // 7–8) with no centre. The status of v. 6 as centre depends on accepting the text as it stands. HONESTY NOTE: the scheme is from the 2000 French article; the 2018 English book edition's revisions are unverified. Sinai's (2017) warning still applies. ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 96): AnIsl 34 (2000) §6 read in full from the publisher's IFAO site (https://www.ifao.egnet.net/anisl/034/06); the 'léger concentrisme' with the central segment (6) flanked by the symmetrical extreme segments 4–5 / 7–8 verified — not a full ring; Blachère's hypothesis that v. 6 is suspected to be a later addition is recorded as Cuypers himself records it; the 2018 English book edition's revisions are unverified; the scheme stays DRAFT. VALIDATED here means attribution verified from primary evidence, not the truth of the scheme.
```

### Operasi 96-10 modelNote.ar (pembuka + kalimat atribusi)

**Jangkar (lama, unik 1× di live):**
```
يدخل النموذج مسودةً — مع حدّين واجبي القراءة. (1) يتكلم كويبرس عن «léger concentrisme» (تمركز صغير) فحسب — وللمقطع 4–8 فقط، لا للسورة كلها؛ والمقدمة 1–3 خارجة عن ذلك التمركز (كما هي المقدمة 1–4 في سورة 92). وهذا النموذج ليس حلقة كاملة على مستوى السورة. (2) ويسجل كويبرس (نقلًا عن Blachère) أن الآية 6 — مركز هذا النموذج — «تكاد تطابق [سورة] 84:25» ويُظن أنها إضافة لاحقة تُدخل استثناءً على الإدانة العامة في الآية 5؛ وقبل تلك الإضافة كان المقطع 4–8 ثنائيتين فحسب (4–5 // 7–8) بلا مركز. فمكانة الآية 6 مركزًا تتوقف على قبول النص كما هو. وملاحظة صدق: المخطط من المقال الفرنسي 2000؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة. وتحذير سيناي (2017) سارٍ.
```

**Baru:**
```
يدخل النموذج مسودةً — والنسبة موثّقة 2026-12-01 (البند 96) — مع حدّين واجبي القراءة. (1) يتكلم كويبرس عن «léger concentrisme» (تمركز صغير) فحسب — وللمقطع 4–8 فقط، لا للسورة كلها؛ والمقدمة 1–3 خارجة عن ذلك التمركز (كما هي المقدمة 1–4 في سورة 92). وهذا النموذج ليس حلقة كاملة على مستوى السورة. (2) ويسجل كويبرس (نقلًا عن Blachère) أن الآية 6 — مركز هذا النموذج — «تكاد تطابق [سورة] 84:25» ويُظن أنها إضافة لاحقة تُدخل استثناءً على الإدانة العامة في الآية 5؛ وقبل تلك الإضافة كان المقطع 4–8 ثنائيتين فحسب (4–5 // 7–8) بلا مركز. فمكانة الآية 6 مركزًا تتوقف على قبول النص كما هو. وملاحظة صدق: المخطط من المقال الفرنسي 2000؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة. وتحذير سيناي (2017) سارٍ. رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 96): ‏AnIsl 34 (2000) مقروء كاملًا من موقع الناشر ‏IFAO (‏https://www.ifao.egnet.net/anisl/034/06)؛ والفقرة 6 عن سورة 95 موثّقة («léger concentrisme»: المقطع المركزي 6 تحيط به المقطعان الطرفيان المتناظران 4–5 / 7–8 — وليس حلقة كاملة)؛ وفرضية بلاشير أن الآية 6 يُظن أنها إضافة لاحقة مسجلة كما سجلها كويبرس نفسه؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة؛ والمخطط يبقى مسودة. و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط.
```

### Operasi 96-11 button statis (HTML)

**Jangkar (lama, unik 1× di live):**
```
At-Tin (95) — pendahuluan + konsentrisme kecil, pusat ay. 6 (DRAF)</button>
```

**Baru:**
```
At-Tin (95) — pendahuluan + konsentrisme kecil, pusat ay. 6 (TERVALIDASI atribusi; skema tetap DRAF)</button>
```

### Operasi 96-12 btn.id

**Jangkar (lama, unik 1× di live):**
```
btnTin: "At-Tin (95) — pendahuluan + konsentrisme kecil, pusat ay. 6 (DRAF)"
```

**Baru:**
```
btnTin: "At-Tin (95) — pendahuluan + konsentrisme kecil, pusat ay. 6 (TERVALIDASI atribusi; skema tetap DRAF)"
```

### Operasi 96-13 btn.en

**Jangkar (lama, unik 1× di live):**
```
btnTin: "At-Tin (95) — introduction + slight concentricism, centre v. 6 (DRAFT)"
```

**Baru:**
```
btnTin: "At-Tin (95) — introduction + slight concentricism, centre v. 6 (VALIDATED attribution; scheme stays DRAFT)"
```

### Operasi 96-14 btn.ar

**Jangkar (lama, unik 1× di live):**
```
btnTin: "التين (95) — مقدمة + تمركز صغير، المركز الآية 6 (مسودة)"
```

**Baru:**
```
btnTin: "التين (95) — مقدمة + تمركز صغير، المركز الآية 6 (موثّقة النسبة؛ المخطط يبقى مسودة)"
```

### Operasi 96-15 MODEL_NAMES

**Jangkar (lama, unik 1× di live):**
```
tin:"At-Tin (95) — Cuypers 2000 (DRAF)"
```

**Baru:**
```
tin:"At-Tin (95) — Cuypers 2000 (TERVALIDASI atribusi)"
```


## Butir 97 — `qadr` (QS 97 Al-Qadr, AnIsl 34 §9)

**Lokasi live:** RING_MODELS baris 4922–4939; tombol statis baris 664; btn i18n baris 1145 (id) / 1250 (en) / 1355 (ar); `MODEL_NAMES` baris 7947 (satu baris raksasa);
`RING_FOR_SURAH` baris 8374 (`93:"duha"`, `94:"sharh"`, `95:"tin"`, `97:"qadr"`, `98:"bayyinah"` — TIDAK berubah).
**Nilai live saat ini:** `mapStatus` TIDAK ADA; `pivotIndex: -1` (tidak berubah).

### Operasi 97-1 mapStatus (sisip — field belum ada di live)

**Jangkar (lama, unik 1× di live):**
```
      qadr: {
        pivotIndex: -1,
```

**Baru:**
```
      qadr: {
        mapStatus: "validated",
        pivotIndex: -1,
```

### Operasi 97-2 title.id

**Jangkar (lama, unik 1× di live):**
```
Dua segmen paralel — Al-Qadr (QS 97), Cuypers 2000: (1–3) / (4–5), BUKAN cincin (DRAF)
```

**Baru:**
```
Dua segmen paralel — Al-Qadr (QS 97), Cuypers 2000: (1–3) / (4–5), BUKAN cincin (TERVALIDASI atribusi; skema tetap DRAF)
```

### Operasi 97-3 title.en

**Jangkar (lama, unik 1× di live):**
```
Two parallel segments — Al-Qadr (QS 97), Cuypers 2000: (1–3) / (4–5), NOT a ring (DRAFT)
```

**Baru:**
```
Two parallel segments — Al-Qadr (QS 97), Cuypers 2000: (1–3) / (4–5), NOT a ring (VALIDATED attribution; scheme stays DRAFT)
```

### Operasi 97-4 title.ar

**Jangkar (lama, unik 1× di live):**
```
مقطعان متوازيان — القدر (97)، كويبرس 2000: (1–3) / (4–5)، ليست حلقة (مسودة)
```

**Baru:**
```
مقطعان متوازيان — القدر (97)، كويبرس 2000: (1–3) / (4–5)، ليست حلقة (موثّقة النسبة؛ المخطط يبقى مسودة)
```

### Operasi 97-5 source.id

**Jangkar (lama, unik 1× di live):**
```
Michel Cuypers, « Structures rhétoriques des sourates 92 à 98 », Annales islamologiques 34 (2000), hlm. 95–138, IFAO — §9 QS 97 (hlm. 125–127), teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/034/06); status model DRAF
```

**Baru:**
```
Michel Cuypers, « Structures rhétoriques des sourates 92 à 98 », Annales islamologiques 34 (2000), hlm. 95–138, IFAO — §9 QS 97 (hlm. 125–127), teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/034/06); status model: atribusi TERVALIDASI; skema DRAF
```

### Operasi 97-6 source.en

**Jangkar (lama, unik 1× di live):**
```
Michel Cuypers, 'Structures rhétoriques des sourates 92 à 98', Annales islamologiques 34 (2000), pp. 95–138, IFAO — §9 on QS 97 (pp. 125–127), the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/034/06); DRAFT model status
```

**Baru:**
```
Michel Cuypers, 'Structures rhétoriques des sourates 92 à 98', Annales islamologiques 34 (2000), pp. 95–138, IFAO — §9 on QS 97 (pp. 125–127), the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/034/06); model status: attribution VALIDATED; scheme DRAFT
```

### Operasi 97-7 source.ar

**Jangkar (lama, unik 1× di live):**
```
ميشيل كويبرس، «Structures rhétoriques des sourates 92 à 98»، Annales islamologiques ‏34 (2000)، ص 95–138، IFAO — الفقرة 9 عن سورة 97 (ص 125–127)، والنص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/034/06)؛ حالة النموذج مسودة
```

**Baru:**
```
ميشيل كويبرس، «Structures rhétoriques des sourates 92 à 98»، Annales islamologiques ‏34 (2000)، ص 95–138، IFAO — الفقرة 9 عن سورة 97 (ص 125–127)، والنص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/034/06)؛ حالة النموذج: النسبة موثّقة؛ المخطط مسودة
```

### Operasi 97-8 modelNote.id (pembuka + kalimat atribusi)

**Jangkar (lama, unik 1× di live):**
```
MASUK PROTOTIPE sebagai DRAF — BUKAN cincin. Skema TERVALIDASI sebagai atribusi Cuypers (AnIsl 34, 2000, §9): 'un petit morceau en deux segments trimembres parallèles' (1–3) / (4–5); term ekstrem antitetik 'menurunkan' (ay. 1) / 'terbit' (ay. 5), 'malam' / 'fajar'. Tidak ada pusat, tidak ada poros (pivotIndex −1; preseden inshiqaq). Hipotesis Blachère (ay. 4 tambahan belakangan → dua segmen bimember 1–2 / 3–5) dicatat Cuypers sebagai kemungkinan, TIDAK diadopsi. CATATAN KEJUJURAN: revisi edisi buku Inggris 2018 belum terverifikasi.
```

**Baru:**
```
MASUK PROTOTIPE sebagai DRAF — ATRIBUSI TERVALIDASI 2026-12-01 (butir 97) — BUKAN cincin. Skema TERVALIDASI sebagai atribusi Cuypers (AnIsl 34, 2000, §9): 'un petit morceau en deux segments trimembres parallèles' (1–3) / (4–5); term ekstrem antitetik 'menurunkan' (ay. 1) / 'terbit' (ay. 5), 'malam' / 'fajar'. Tidak ada pusat, tidak ada poros (pivotIndex −1; preseden inshiqaq). Hipotesis Blachère (ay. 4 tambahan belakangan → dua segmen bimember 1–2 / 3–5) dicatat Cuypers sebagai kemungkinan, TIDAK diadopsi. CATATAN KEJUJURAN: revisi edisi buku Inggris 2018 belum terverifikasi. ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 97): AnIsl 34 (2000) §9 dibaca penuh dari situs penerbit IFAO (https://www.ifao.egnet.net/anisl/034/06); 'petit morceau en deux segments trimembres parallèles' (1–3) / (4–5) beserta korespondensi 2↔4b dan 3↔5 terverifikasi; hipotesis Blachère bahwa ay. 4 diduga tambahan belakangan dicatat, dengan penilaian Cuypers bahwa redaksi final 'rhétoriquement tout à fait satisfaisante'; revisi buku Inggris 2018 belum terverifikasi; skema tetap DRAF sebagai struktur paralel, bukan cincin. TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema.
```

### Operasi 97-9 modelNote.en (pembuka + kalimat atribusi)

**Jangkar (lama, unik 1× di live):**
```
ENTERS THE PROTOTYPE as DRAFT — NOT a ring. The scheme is VALIDATED as a Cuypers attribution (AnIsl 34, 2000, §9): 'un petit morceau en deux segments trimembres parallèles' (1–3) / (4–5); antithetical extreme terms 'descending' (v. 1) / 'rising' (v. 5), 'night' / 'dawn'. No centre, no pivot (pivotIndex −1; inshiqaq precedent). Blachère's hypothesis (v. 4 a later addition → two bimember segments 1–2 / 3–5) is noted by Cuypers as a possibility, NOT adopted. HONESTY NOTE: the 2018 English book edition's revisions are unverified.
```

**Baru:**
```
ENTERS THE PROTOTYPE as DRAFT — ATTRIBUTION VALIDATED 2026-12-01 (item 97) — NOT a ring. The scheme is VALIDATED as a Cuypers attribution (AnIsl 34, 2000, §9): 'un petit morceau en deux segments trimembres parallèles' (1–3) / (4–5); antithetical extreme terms 'descending' (v. 1) / 'rising' (v. 5), 'night' / 'dawn'. No centre, no pivot (pivotIndex −1; inshiqaq precedent). Blachère's hypothesis (v. 4 a later addition → two bimember segments 1–2 / 3–5) is noted by Cuypers as a possibility, NOT adopted. HONESTY NOTE: the 2018 English book edition's revisions are unverified. ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 97): AnIsl 34 (2000) §9 read in full from the publisher's IFAO site (https://www.ifao.egnet.net/anisl/034/06); the 'petit morceau en deux segments trimembres parallèles' (1–3) / (4–5), with the correspondences 2↔4b and 3↔5, verified; Blachère's hypothesis that v. 4 is suspected to be a later addition is recorded, with Cuypers' judgment that the final redaction is 'rhétoriquement tout à fait satisfaisante'; the 2018 English book edition's revisions are unverified; the scheme stays DRAFT as a parallel structure, not a ring. VALIDATED here means attribution verified from primary evidence, not the truth of the scheme.
```

### Operasi 97-10 modelNote.ar (pembuka + kalimat atribusi)

**Jangkar (lama, unik 1× di live):**
```
يدخل النموذج مسودةً — وليس حلقة. والمخطط موثّق بوصفه نسبةً إلى كويبرس (AnIsl ‏34، 2000، §9): «مقطع صغير في جزأين متوازيين ثلاثيي الأعضاء» (1–3) / (4–5)؛ وحدّاه الطرفيان متقابلان «النزول» (الآية 1) / «المطلع» (الآية 5)، و«الليل» / «الفجر». ولا مركز ولا محور (pivotIndex ‏−1؛ سابقة الانشقاق). وفرضية بلاشير (الآية 4 مضافة متأخرة ← جزءان ثنائيا الأعضاء 1–2 / 3–5) ذكرها كويبرس احتمالًا، ولم يعتمدها. وملاحظة صدق: مراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة.
```

**Baru:**
```
يدخل النموذج مسودةً — والنسبة موثّقة 2026-12-01 (البند 97) — وليس حلقة. والمخطط موثّق بوصفه نسبةً إلى كويبرس (AnIsl ‏34، 2000، §9): «مقطع صغير في جزأين متوازيين ثلاثيي الأعضاء» (1–3) / (4–5)؛ وحدّاه الطرفيان متقابلان «النزول» (الآية 1) / «المطلع» (الآية 5)، و«الليل» / «الفجر». ولا مركز ولا محور (pivotIndex ‏−1؛ سابقة الانشقاق). وفرضية بلاشير (الآية 4 مضافة متأخرة ← جزءان ثنائيا الأعضاء 1–2 / 3–5) ذكرها كويبرس احتمالًا، ولم يعتمدها. وملاحظة صدق: مراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة. رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 97): ‏AnIsl 34 (2000) مقروء كاملًا من موقع الناشر ‏IFAO (‏https://www.ifao.egnet.net/anisl/034/06)؛ والفقرة 9 عن سورة 97 موثّقة («مقطع صغير في جزأين متوازيين ثلاثيي الأعضاء» 1–3 / 4–5، مع المقابلتين ‏2↔4b و‏3↔5)؛ وفرضية بلاشير أن الآية 4 يُظن أنها إضافة لاحقة مسجلة، مع حكم كويبرس بأن الصياغة النهائية «rhétoriquement tout à fait satisfaisante»؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة؛ والمخطط يبقى مسودة بوصفه بنية متوازية لا حلقة. و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط.
```

### Operasi 97-11 button statis (HTML)

**Jangkar (lama, unik 1× di live):**
```
Al-Qadr (97) — dua segmen paralel, BUKAN cincin (DRAF)</button>
```

**Baru:**
```
Al-Qadr (97) — dua segmen paralel, BUKAN cincin (TERVALIDASI atribusi; skema tetap DRAF)</button>
```

### Operasi 97-12 btn.id

**Jangkar (lama, unik 1× di live):**
```
btnQadr: "Al-Qadr (97) — dua segmen paralel, BUKAN cincin (DRAF)"
```

**Baru:**
```
btnQadr: "Al-Qadr (97) — dua segmen paralel, BUKAN cincin (TERVALIDASI atribusi; skema tetap DRAF)"
```

### Operasi 97-13 btn.en

**Jangkar (lama, unik 1× di live):**
```
btnQadr: "Al-Qadr (97) — two parallel segments, NOT a ring (DRAFT)"
```

**Baru:**
```
btnQadr: "Al-Qadr (97) — two parallel segments, NOT a ring (VALIDATED attribution; scheme stays DRAFT)"
```

### Operasi 97-14 btn.ar

**Jangkar (lama, unik 1× di live):**
```
btnQadr: "القدر (97) — مقطعان متوازيان، ليست حلقة (مسودة)"
```

**Baru:**
```
btnQadr: "القدر (97) — مقطعان متوازيان، ليست حلقة (موثّقة النسبة؛ المخطط يبقى مسودة)"
```

### Operasi 97-15 MODEL_NAMES

**Jangkar (lama, unik 1× di live):**
```
qadr:"Al-Qadr (97) — paralel Cuypers 2000 (DRAF)"
```

**Baru:**
```
qadr:"Al-Qadr (97) — paralel Cuypers 2000 (TERVALIDASI atribusi)"
```


## Butir 98 — `bayyinah` (QS 98 Al-Bayyinah, AnIsl 34 §10)

**Lokasi live:** RING_MODELS baris 4940–4957; tombol statis baris 665; btn i18n baris 1145 (id) / 1250 (en) / 1355 (ar); `MODEL_NAMES` baris 7947 (satu baris raksasa);
`RING_FOR_SURAH` baris 8374 (`93:"duha"`, `94:"sharh"`, `95:"tin"`, `97:"qadr"`, `98:"bayyinah"` — TIDAK berubah).
**Nilai live saat ini:** `mapStatus` TIDAK ADA; `pivotIndex: -1` (tidak berubah).

### Operasi 98-1 mapStatus (sisip — field belum ada di live)

**Jangkar (lama, unik 1× di live):**
```
      bayyinah: {
        pivotIndex: -1,
```

**Baru:**
```
      bayyinah: {
        mapStatus: "validated",
        pivotIndex: -1,
```

### Operasi 98-2 title.id

**Jangkar (lama, unik 1× di live):**
```
Dua bagian paralel — Al-Bayyinah (QS 98), Cuypers 2000: (1–5) / (6–8), BUKAN cincin (DRAF)
```

**Baru:**
```
Dua bagian paralel — Al-Bayyinah (QS 98), Cuypers 2000: (1–5) / (6–8), BUKAN cincin (TERVALIDASI atribusi; skema tetap DRAF)
```

### Operasi 98-3 title.en

**Jangkar (lama, unik 1× di live):**
```
Two parallel parts — Al-Bayyinah (QS 98), Cuypers 2000: (1–5) / (6–8), NOT a ring (DRAFT)
```

**Baru:**
```
Two parallel parts — Al-Bayyinah (QS 98), Cuypers 2000: (1–5) / (6–8), NOT a ring (VALIDATED attribution; scheme stays DRAFT)
```

### Operasi 98-4 title.ar

**Jangkar (lama, unik 1× di live):**
```
جزآن متوازيان — البينة (98)، كويبرس 2000: (1–5) / (6–8)، ليست حلقة (مسودة)
```

**Baru:**
```
جزآن متوازيان — البينة (98)، كويبرس 2000: (1–5) / (6–8)، ليست حلقة (موثّقة النسبة؛ المخطط يبقى مسودة)
```

### Operasi 98-5 source.id

**Jangkar (lama, unik 1× di live):**
```
Michel Cuypers, « Structures rhétoriques des sourates 92 à 98 », Annales islamologiques 34 (2000), hlm. 95–138, IFAO — §10 QS 98 (hlm. 128–132), teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/034/06); status model DRAF
```

**Baru:**
```
Michel Cuypers, « Structures rhétoriques des sourates 92 à 98 », Annales islamologiques 34 (2000), hlm. 95–138, IFAO — §10 QS 98 (hlm. 128–132), teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/034/06); status model: atribusi TERVALIDASI; skema DRAF
```

### Operasi 98-6 source.en

**Jangkar (lama, unik 1× di live):**
```
Michel Cuypers, 'Structures rhétoriques des sourates 92 à 98', Annales islamologiques 34 (2000), pp. 95–138, IFAO — §10 on QS 98 (pp. 128–132), the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/034/06); DRAFT model status
```

**Baru:**
```
Michel Cuypers, 'Structures rhétoriques des sourates 92 à 98', Annales islamologiques 34 (2000), pp. 95–138, IFAO — §10 on QS 98 (pp. 128–132), the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/034/06); model status: attribution VALIDATED; scheme DRAFT
```

### Operasi 98-7 source.ar

**Jangkar (lama, unik 1× di live):**
```
ميشيل كويبرس، «Structures rhétoriques des sourates 92 à 98»، Annales islamologiques ‏34 (2000)، ص 95–138، IFAO — الفقرة 10 عن سورة 98 (ص 128–132)، والنص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/034/06)؛ حالة النموذج مسودة
```

**Baru:**
```
ميشيل كويبرس، «Structures rhétoriques des sourates 92 à 98»، Annales islamologiques ‏34 (2000)، ص 95–138، IFAO — الفقرة 10 عن سورة 98 (ص 128–132)، والنص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/034/06)؛ حالة النموذج: النسبة موثّقة؛ المخطط مسودة
```

### Operasi 98-8 modelNote.id (pembuka + kalimat atribusi)

**Jangkar (lama, unik 1× di live):**
```
MASUK PROTOTIPE sebagai DRAF — BUKAN cincin. Skema TERVALIDASI sebagai atribusi Cuypers (AnIsl 34, 2000, §10): 'deux parties parallèles (v. 1–5 / 6–8), chacune composée de deux morceaux, également parallèles'; term awal identik ('orang-orang kafir dari Ahli Kitab dan musyrikin', ay. 1 dan 6a) dan term akhir sama ('itulah', dhalika, ay. 5c dan 8d); masing-masing bagian 9 anggota. Tidak ada pusat, tidak ada poros (pivotIndex −1; preseden inshiqaq). Morceau dalam: (1–3)/(4–5) dan (6)/(7–8). Saksi pembanding: Quran Architecture QS 98 (linear 4 tahap 1–3 / 4 / 5 / 6–8) konsisten dengan morceau Cuypers. CATATAN KEJUJURAN: revisi edisi buku Inggris 2018 belum terverifikasi.
```

**Baru:**
```
MASUK PROTOTIPE sebagai DRAF — ATRIBUSI TERVALIDASI 2026-12-01 (butir 98) — BUKAN cincin. Skema TERVALIDASI sebagai atribusi Cuypers (AnIsl 34, 2000, §10): 'deux parties parallèles (v. 1–5 / 6–8), chacune composée de deux morceaux, également parallèles'; term awal identik ('orang-orang kafir dari Ahli Kitab dan musyrikin', ay. 1 dan 6a) dan term akhir sama ('itulah', dhalika, ay. 5c dan 8d); masing-masing bagian 9 anggota. Tidak ada pusat, tidak ada poros (pivotIndex −1; preseden inshiqaq). Morceau dalam: (1–3)/(4–5) dan (6)/(7–8). Saksi pembanding: Quran Architecture QS 98 (linear 4 tahap 1–3 / 4 / 5 / 6–8) konsisten dengan morceau Cuypers. CATATAN KEJUJURAN: revisi edisi buku Inggris 2018 belum terverifikasi. ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 98): AnIsl 34 (2000) §10 dibaca penuh dari situs penerbit IFAO (https://www.ifao.egnet.net/anisl/034/06); 'deux parties parallèles (v. 1-5 / 6-8), chacune composée de deux morceaux, également parallèles' terverifikasi; revisi buku Inggris 2018 belum terverifikasi; skema tetap DRAF sebagai struktur paralel, bukan cincin. TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema.
```

### Operasi 98-9 modelNote.en (pembuka + kalimat atribusi)

**Jangkar (lama, unik 1× di live):**
```
ENTERS THE PROTOTYPE as DRAFT — NOT a ring. The scheme is VALIDATED as a Cuypers attribution (AnIsl 34, 2000, §10): 'deux parties parallèles (v. 1–5 / 6–8), chacune composée de deux morceaux, également parallèles'; identical opening terms ('the disbelievers among the People of the Book and the polytheists', vv. 1 and 6a) and the same closing term ('that is', dhalika, vv. 5c and 8d); nine members per part. No centre, no pivot (pivotIndex −1; inshiqaq precedent). Inner morceaux: (1–3)/(4–5) and (6)/(7–8). Corroborating witness: Quran Architecture QS 98 (linear 4 stages 1–3 / 4 / 5 / 6–8) is consistent with Cuypers' morceaux. HONESTY NOTE: the 2018 English book edition's revisions are unverified.
```

**Baru:**
```
ENTERS THE PROTOTYPE as DRAFT — ATTRIBUTION VALIDATED 2026-12-01 (item 98) — NOT a ring. The scheme is VALIDATED as a Cuypers attribution (AnIsl 34, 2000, §10): 'deux parties parallèles (v. 1–5 / 6–8), chacune composée de deux morceaux, également parallèles'; identical opening terms ('the disbelievers among the People of the Book and the polytheists', vv. 1 and 6a) and the same closing term ('that is', dhalika, vv. 5c and 8d); nine members per part. No centre, no pivot (pivotIndex −1; inshiqaq precedent). Inner morceaux: (1–3)/(4–5) and (6)/(7–8). Corroborating witness: Quran Architecture QS 98 (linear 4 stages 1–3 / 4 / 5 / 6–8) is consistent with Cuypers' morceaux. HONESTY NOTE: the 2018 English book edition's revisions are unverified. ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 98): AnIsl 34 (2000) §10 read in full from the publisher's IFAO site (https://www.ifao.egnet.net/anisl/034/06); the 'deux parties parallèles (v. 1-5 / 6-8), chacune composée de deux morceaux, également parallèles' verified; the 2018 English book edition's revisions are unverified; the scheme stays DRAFT as a parallel structure, not a ring. VALIDATED here means attribution verified from primary evidence, not the truth of the scheme.
```

### Operasi 98-10 modelNote.ar (pembuka + kalimat atribusi)

**Jangkar (lama, unik 1× di live):**
```
يدخل النموذج مسودةً — وليس حلقة. والمخطط موثّق بوصفه نسبةً إلى كويبرس (AnIsl ‏34، 2000، §10): «جزآن متوازيان (الآيات 1–5 / 6–8)، كل منهما من مقطعين متوازيين أيضًا»؛ وحدّاه الافتتاحيان متطابقان («الذين كفروا من أهل الكتاب والمشركين»، الآيتان 1 و6أ) والحدّ الختامي واحد («ذلك»، الآيتان 5ج و8د)؛ وتسعة أعضاء في كل جزء. ولا مركز ولا محور (pivotIndex ‏−1؛ سابقة الانشقاق). والمقطعان الداخليان: (1–3)/(4–5) و(6)/(7–8). وشاهد مؤيد: Quran Architecture للسورة 98 (خطي 4 مراحل 1–3 / 4 / 5 / 6–8) متوافق مع مقطعي كويبرس. وملاحظة صدق: مراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة.
```

**Baru:**
```
يدخل النموذج مسودةً — والنسبة موثّقة 2026-12-01 (البند 98) — وليس حلقة. والمخطط موثّق بوصفه نسبةً إلى كويبرس (AnIsl ‏34، 2000، §10): «جزآن متوازيان (الآيات 1–5 / 6–8)، كل منهما من مقطعين متوازيين أيضًا»؛ وحدّاه الافتتاحيان متطابقان («الذين كفروا من أهل الكتاب والمشركين»، الآيتان 1 و6أ) والحدّ الختامي واحد («ذلك»، الآيتان 5ج و8د)؛ وتسعة أعضاء في كل جزء. ولا مركز ولا محور (pivotIndex ‏−1؛ سابقة الانشقاق). والمقطعان الداخليان: (1–3)/(4–5) و(6)/(7–8). وشاهد مؤيد: Quran Architecture للسورة 98 (خطي 4 مراحل 1–3 / 4 / 5 / 6–8) متوافق مع مقطعي كويبرس. وملاحظة صدق: مراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة. رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 98): ‏AnIsl 34 (2000) مقروء كاملًا من موقع الناشر ‏IFAO (‏https://www.ifao.egnet.net/anisl/034/06)؛ والفقرة 10 عن سورة 98 موثّقة («جزآن متوازيان، الآيات 1–5 / 6–8، كل منهما من مقطعين متوازيين أيضًا»)؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة؛ والمخطط يبقى مسودة بوصفه بنية متوازية لا حلقة. و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط.
```

### Operasi 98-11 button statis (HTML)

**Jangkar (lama, unik 1× di live):**
```
Al-Bayyinah (98) — dua bagian paralel, BUKAN cincin (DRAF)</button>
```

**Baru:**
```
Al-Bayyinah (98) — dua bagian paralel, BUKAN cincin (TERVALIDASI atribusi; skema tetap DRAF)</button>
```

### Operasi 98-12 btn.id

**Jangkar (lama, unik 1× di live):**
```
btnBayyinah: "Al-Bayyinah (98) — dua bagian paralel, BUKAN cincin (DRAF)"
```

**Baru:**
```
btnBayyinah: "Al-Bayyinah (98) — dua bagian paralel, BUKAN cincin (TERVALIDASI atribusi; skema tetap DRAF)"
```

### Operasi 98-13 btn.en

**Jangkar (lama, unik 1× di live):**
```
btnBayyinah: "Al-Bayyinah (98) — two parallel parts, NOT a ring (DRAFT)"
```

**Baru:**
```
btnBayyinah: "Al-Bayyinah (98) — two parallel parts, NOT a ring (VALIDATED attribution; scheme stays DRAFT)"
```

### Operasi 98-14 btn.ar

**Jangkar (lama, unik 1× di live):**
```
btnBayyinah: "البينة (98) — جزءان متوازيان، ليست حلقة (مسودة)"
```

**Baru:**
```
btnBayyinah: "البينة (98) — جزءان متوازيان، ليست حلقة (موثّقة النسبة؛ المخطط يبقى مسودة)"
```

### Operasi 98-15 MODEL_NAMES

**Jangkar (lama, unik 1× di live):**
```
bayyinah:"Al-Bayyinah (98) — paralel Cuypers 2000 (DRAF)"
```

**Baru:**
```
bayyinah:"Al-Bayyinah (98) — paralel Cuypers 2000 (TERVALIDASI atribusi)"
```


## Hasil uji cermin (seluruh 75 penggantian diterapkan pada salinan di /tmp)

- Salinan cermin: `/tmp/mirror-94-98/index.html` (salinan live, diterapkan via skrip Python; live TIDAK tersentuh — diverifikasi byte-identik sesudah uji).
- Tiap jangkar lama: tepat 1× sebelum diganti, 0× sesudahnya; tiap string baru: tepat 1× per lokasi yang dimaksud. Semua 75 operasi lolos pemeriksaan ini.
- `node --check` atas blok `<script>` hasil ekstraksi: LOLOS (live 1 blok + cermin 1 blok).
- Hero: kemunculan `117` 55× → 55×; `117 model` 10× → 10× (tetap 117).
- Kunci `RING_MODELS` (evaluasi Node atas literal): 117 → 117 (tetap 117).
- `pivotIndex` (evaluasi Node atas `RING_MODELS`): 85 model berpivotIndex, jumlah 116 → 85 model, jumlah 116 (tidak berubah).
- Literal `pivotIndex: ` di seluruh berkas: 69×, jumlah 94 → 69×, jumlah 94 (tidak berubah).
  Catatan: angka “73” pada payload `layl` adalah hitungan kemunculan literal `pivotIndex: ` (73×), bukan jumlah;
  invarian yang dipakai di sini adalah nilai terukur di atas (evaluasi Node + hitungan literal), keduanya tidak berubah.
- `mapStatus: "validated"`: 24 → 29 (+5, tepat kelima model); `"validatedAttr"` tetap 4.
- `diff` live vs cermin (exit-code-safe, `diff ... || true`): 16 hunk, 53 baris berubah (24 baris lama `<` + 29 baris baru `>` = 24 penggantian baris + 5 sisipan `mapStatus`).
  Lokasi hunk: tombol statis (658–660, 664–665); i18n (1145, 1250, 1355); blok model (4664–4681, 4682–4704, 4705–4732,
  4922–4939, 4940–4957, termasuk 5 sisipan `mapStatus`); `MODEL_NAMES` (7947). Tidak ada baris lain berubah —
  khususnya tidak ada baris segmen Arab (`ar:"…"`) yang tersentuh.

## Penghambat

Tidak ada. Semua 75 jangkar ditemukan persis 1× di live; tidak ada yang ditebak atau dipaksa.
