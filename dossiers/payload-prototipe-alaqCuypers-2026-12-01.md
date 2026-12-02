# Payload prototipe — alaqCuypers atribusi → TERVALIDASI (butir 81)

**Status: DISETUJUI PENGGUNA 2026-12-01 18:22 PST (butir 81) — SIAP DITERAPKAN.**

**Sifat perubahan:** atribusi SAJA (mapStatus, title, source, modelNote, tombol, MODEL_NAMES). Segmen, pivotIndex (1), Arab, dan RING_FOR_SURAH TIDAK berubah; skema tetap DRAF; dissent Zellentin + Asnawi tetap dicatat. Preseden: QS 51 SRA (Batch 3, §9A 70) + haqqahCuypers.

**Verifikasi wajib sesudah terap:** tiap anchor lama 0x; tiap string baru 1x; `mapStatus: "validated"` pada blok alaqCuypers; hero 117; RING_MODELS 117 kunci; pivotIndex total 73; `node --check` lolos; tidak ada kunci/model lain berubah.

### Operasi 81-1 mapStatus

**Anchor (lama, unik 1x):**
```
      alaqCuypers: {
        pivotIndex: 1,
```

**Baru:**
```
      alaqCuypers: {
        mapStatus: "validated",
        pivotIndex: 1,
```

### Operasi 81-2 title.id

**Anchor (lama, unik 1x):**
```
(DRAF; primer tidak dibaca langsung putaran ini)
```

**Baru:**
```
(TERVALIDASI atribusi; skema tetap DRAF)
```

### Operasi 81-3 title.en

**Anchor (lama, unik 1x):**
```
(DRAFT; primary not read directly in this round)
```

**Baru:**
```
(VALIDATED attribution; scheme stays DRAFT)
```

### Operasi 81-4 title.ar

**Anchor (lama, unik 1x):**
```
(مسودة؛ المصدر الأولي لم يُقرأ مباشرة في هذه الجولة)
```

**Baru:**
```
(موثّقة النسبة؛ المخطط يبقى مسودة)
```

### Operasi 81-5 source.id

**Anchor (lama, unik 1x):**
```
Michel Cuypers, «L'analyse rhétorique de la sourate 96», dalam C. A. Segovia & B. Lourié (eds.), The Coming of the Comforter (Gorgias, 2012), hlm. 343–367 (analisis hlm. 348–362); juga The Composition of the Qur'an, hlm. 162–66 — PRIMER TIDAK DIBACA LANGSUNG putaran ini; skema dikutip dari dua ringkasan sekunder independen yang bersesuaian: Zellentin 2021, Bab 3 dan Asnawi 2021, §3/Tabel 8 (keduanya dibaca penuh). Skema DRAF.
```

**Baru:**
```
Michel Cuypers, «L'analyse rhétorique de la sourate 96», dalam C. A. Segovia & B. Lourié (eds.), The Coming of the Comforter (Gorgias, 2012), hlm. 343–370 (analisis hlm. 348–362); juga The Composition of the Qur'an, hlm. 162–66 — PRIMER DIBACA PENUH via ResearchGate (2128/2128 baris, 2026-12-02; pengunggah tak terverifikasi — caveat provenans); skema sebelumnya dikutip dari dua ringkasan sekunder independen yang bersesuaian: Zellentin 2021, Bab 3 dan Asnawi 2021, §3/Tabel 8 (keduanya dibaca penuh). Skema DRAF; atribusi TERVALIDASI (butir 81).
```

### Operasi 81-6 source.en

**Anchor (lama, unik 1x):**
```
Michel Cuypers, “L'analyse rhétorique de la sourate 96”, in C. A. Segovia & B. Lourié (eds.), The Coming of the Comforter (Gorgias, 2012), pp. 343–367 (analysis pp. 348–362); also The Composition of the Qur'an, pp. 162–66 — PRIMARY NOT READ DIRECTLY in this round; the scheme is cited from two agreeing independent secondary summaries: Zellentin 2021, Ch. 3 and Asnawi 2021, §3/Table 8 (both read in full). Scheme DRAFT.
```

**Baru:**
```
Michel Cuypers, “L'analyse rhétorique de la sourate 96”, in C. A. Segovia & B. Lourié (eds.), The Coming of the Comforter (Gorgias, 2012), pp. 343–370 (analysis pp. 348–362); also The Composition of the Qur'an, pp. 162–66 — PRIMARY READ IN FULL via ResearchGate (2128/2128 lines, 2026-12-02; uploader unverified — provenance caveat); the scheme was previously cited from two agreeing independent secondary summaries: Zellentin 2021, Ch. 3 and Asnawi 2021, §3/Table 8 (both read in full). Scheme DRAFT; attribution VALIDATED (item 81).
```

### Operasi 81-7 source.ar

**Anchor (lama, unik 1x):**
```
ميشيل كويبرس، «L'analyse rhétorique de la sourate 96»، في C. A. Segovia وB. Lourié (محرران)، ‏The Coming of the Comforter ‏(Gorgias، 2012)، ص 343–367 (التحليل ص 348–362)؛ وأيضًا ‏The Composition of the Qur'an، ص 162–66 — المصدر الأولي لم يُقرأ مباشرة في هذه الجولة؛ والمخطط منقول عن خلاصتين ثانويتين مستقلتين متفقتين: زيلنتين 2021، الفصل 3 وأشناوي 2021، §3/الجدول 8 (كلتاهما مقروءتان كاملًا). المخطط مسودة.
```

**Baru:**
```
ميشيل كويبرس، «L'analyse rhétorique de la sourate 96»، في C. A. Segovia وB. Lourié (محرران)، ‏The Coming of the Comforter ‏(Gorgias، 2012)، ص 343–370 (التحليل ص 348–362)؛ وأيضًا ‏The Composition of the Qur'an، ص 162–66 — المصدر الأولي مقروء كاملًا عبر ‏ResearchGate (2128/2128 سطرًا، 2026-12-02؛ ورافع الملف غير موثّق — تحفظ المصدر)؛ والمخطط كان منقولًا عن خلاصتين ثانويتين مستقلتين متفقتين: زيلنتين 2021، الفصل 3 وأشناوي 2021، §3/الجدول 8 (كلتاهما مقروءتان كاملًا). المخطط مسودة؛ والنسبة موثّقة (البند 81).
```

### Operasi 81-8+11 modelNote.id

**Anchor (lama, unik 1x):**
```
MASUK PROTOTIPE sebagai varian DRAF — keputusan pengguna 2026-12-01 (P-02). Cuypers (bab Gorgias 2012): tiga bagian konsentris — Bagian 1 = 1–5 (dua seksi, paralel); Bagian 2 = 6–8 (tiga sendi, konsentris, ay. 7 poros); Bagian 3 = 9–19 (10 ayat, ay. 14 poros; tiga seksi: 9–13 paralel, 14 seksi poros, 15–19 konsentris). Seluruh surah konsentris dengan Bagian 2 (6–8) sebagai poros. DASAR POROS: pengulangan inna (ay. 6, 8). TAFSIR CUYPERS (diperselisihkan): iqra' (ay. 1) = seruan untuk berdoa/salat (bukan perintah membaca), berdasar asonansi iqra'/iqtarib (ay. 1/19) — seluruh surah bingkai ajakan berdoa; «mā lam ya'lam» (ay. 5) = «bahwa Allah melihat» (ay. 14); iqra' bi-smi diklaim salinan dari «qara'a bi-shm» («memanggil dengan nama»). PENOLAKAN ZELLENTIN 2021 (Bab 3, dibaca penuh): «Cuypers does not offer much support for his division»; ia mengabaikan skema rima (berubah antara ay. 5 dan 6, bukan antara 8 dan 9); pengulangan satu partikel (inna, ay. 6 dan 8) bukan dasar memadai untuk unit 6–8; poros ay. 14 «quite problematic on formal grounds» — mengabaikan kallā pertama (ay. 6) dan pengulangan r-'-y lima kali (ay. 7, 9, 11, 13, 14) yang membentuk konsentris ABBBA' tersendiri; «Cuypers' proposed structure, in my view, does not ultimately convince, nor does it enhance our understanding of the surah's message.» PENOLAKAN ASNAWI 2021 (dibaca penuh): Bagian 3 tidak merinci sendi/cabang (melanggar aturan SRA sendiri); ay. 14 sebagai seksi poros satu ayat tidak seimbang; tripartisi yang sama sudah ada pada Richard Bell; iqra'-sebagai-doa bertentangan dengan bahasa, konteks, dan hadis. KOREKSI SITASI: klaim inventaris C §19 bahwa sumber ini adalah «StRBS 20» TIDAK terkonfirmasi — StRBS 27b adalah makalah teori umum, bukan analisis QS 96; sumber yang benar adalah bab Gorgias 2012 di atas. CATATAN: trans ID/EN tiap segmen di bawah ini adalah ringkasan isi (DRAF), BUKAN terjemahan ayat. Varian ini tetap DRAF sampai primer dibaca langsung dan/atau keputusan ambang SRA diambil.
```

**Baru:**
```
MASUK PROTOTIPE sebagai varian DRAF — keputusan pengguna 2026-12-01 (P-02); ATRIBUSI TERVALIDASI 2026-12-01 (butir 81). Cuypers (bab Gorgias 2012): tiga bagian konsentris — Bagian 1 = 1–5 (dua seksi, paralel); Bagian 2 = 6–8 (tiga sendi, konsentris, ay. 7 poros); Bagian 3 = 9–19 (10 ayat, ay. 14 poros; tiga seksi: 9–13 paralel, 14 seksi poros, 15–19 konsentris). Seluruh surah konsentris dengan Bagian 2 (6–8) sebagai poros. DASAR POROS: pengulangan inna (ay. 6, 8). TAFSIR CUYPERS (diperselisihkan): iqra' (ay. 1) = seruan untuk berdoa/salat (bukan perintah membaca), berdasar asonansi iqra'/iqtarib (ay. 1/19) — seluruh surah bingkai ajakan berdoa; «mā lam ya'lam» (ay. 5) = «bahwa Allah melihat» (ay. 14); iqra' bi-smi diklaim salinan dari «qara'a bi-shm» («memanggil dengan nama»). PENOLAKAN ZELLENTIN 2021 (Bab 3, dibaca penuh): «Cuypers does not offer much support for his division»; ia mengabaikan skema rima (berubah antara ay. 5 dan 6, bukan antara 8 dan 9); pengulangan satu partikel (inna, ay. 6 dan 8) bukan dasar memadai untuk unit 6–8; poros ay. 14 «quite problematic on formal grounds» — mengabaikan kallā pertama (ay. 6) dan pengulangan r-'-y lima kali (ay. 7, 9, 11, 13, 14) yang membentuk konsentris ABBBA' tersendiri; «Cuypers' proposed structure, in my view, does not ultimately convince, nor does it enhance our understanding of the surah's message.» PENOLAKAN ASNAWI 2021 (dibaca penuh): Bagian 3 tidak merinci sendi/cabang (melanggar aturan SRA sendiri); ay. 14 sebagai seksi poros satu ayat tidak seimbang; tripartisi yang sama sudah ada pada Richard Bell; iqra'-sebagai-doa bertentangan dengan bahasa, konteks, dan hadis. KOREKSI SITASI: klaim inventaris C §19 bahwa sumber ini adalah «StRBS 20» TIDAK terkonfirmasi — StRBS 27b adalah makalah teori umum, bukan analisis QS 96; sumber yang benar adalah bab Gorgias 2012 di atas. CATATAN: trans ID/EN tiap segmen di bawah ini adalah ringkasan isi (DRAF), BUKAN terjemahan ayat. ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 81): bab Gorgias 2012 dibaca penuh via ResearchGate (2128/2128 baris, 2026-12-02; hlm. 343–370, analisis 348–362) — pengunggah ResearchGate belum terverifikasi (caveat provenans); skema tetap DRAF karena diperselisihkan Zellentin 2021 + Asnawi 2021 (dissent di atas tetap dicatat). TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema.
```

### Operasi 81-9+12 modelNote.en

**Anchor (lama, unik 1x):**
```
ENTERS THE PROTOTYPE as a DRAFT variant — user decision 2026-12-01 (P-02). Cuypers (Gorgias 2012 chapter): three concentric parts — Part 1 = 1–5 (two sections, parallel); Part 2 = 6–8 (three joints, concentric, v. 7 the pivot); Part 3 = 9–19 (ten verses, v. 14 the pivot; three sections: 9–13 parallel, 14 a pivot section, 15–19 concentric). The whole surah is concentric with Part 2 (6–8) as the pivot. BASIS OF THE PIVOT: the repetition of inna (vv. 6, 8). CUYPERS' INTERPRETATION (disputed): iqra' (v. 1) = a call to prayer (not a command to read), based on the assonance iqra'/iqtarib (vv. 1/19) — the whole surah a frame of invitation to prayer; “mā lam yaʿlam” (v. 5) = “that God sees” (v. 14); iqra' bi-smi claimed as a copy of Arabic “qara'a bi-shm” (“call by the name”). ZELLENTIN'S REJECTION 2021 (Ch. 3, read in full): “Cuypers does not offer much support for his division”; he ignores the rhyme scheme (which changes between vv. 5 and 6, not between vv. 8 and 9); the repetition of a single particle (inna, vv. 6 and 8) is no adequate basis for a 6–8 unit; the v. 14 pivot is “quite problematic on formal grounds” — it ignores the first kallā (v. 6) and the fivefold r-'-y repetition (vv. 7, 9, 11, 13, 14) forming its own ABBBA' concentric structure; “Cuypers' proposed structure, in my view, does not ultimately convince, nor does it enhance our understanding of the surah's message.” ASNAWI'S REJECTION 2021 (read in full): Part 3 does not specify its joints/branches (violating SRA's own rule); v. 14 as a one-verse pivot section is unbalanced; the same tripartition already exists in Richard Bell; iqra'-as-prayer contradicts language, context, and ḥadīth. CITATION CORRECTION: the inventory C §19 claim that this source is “StRBS 20” is NOT confirmed — StRBS 27b is a general theory paper, not a QS 96 analysis; the correct source is the Gorgias 2012 chapter above. NOTE: the ID/EN trans of each segment below is a content summary (DRAFT), NOT a verse translation. This variant remains DRAFT until the primary is read directly and/or the SRA-threshold decision is taken.
```

**Baru:**
```
ENTERS THE PROTOTYPE as a DRAFT variant — user decision 2026-12-01 (P-02); ATTRIBUTION VALIDATED 2026-12-01 (item 81). Cuypers (Gorgias 2012 chapter): three concentric parts — Part 1 = 1–5 (two sections, parallel); Part 2 = 6–8 (three joints, concentric, v. 7 the pivot); Part 3 = 9–19 (ten verses, v. 14 the pivot; three sections: 9–13 parallel, 14 a pivot section, 15–19 concentric). The whole surah is concentric with Part 2 (6–8) as the pivot. BASIS OF THE PIVOT: the repetition of inna (vv. 6, 8). CUYPERS' INTERPRETATION (disputed): iqra' (v. 1) = a call to prayer (not a command to read), based on the assonance iqra'/iqtarib (vv. 1/19) — the whole surah a frame of invitation to prayer; “mā lam yaʿlam” (v. 5) = “that God sees” (v. 14); iqra' bi-smi claimed as a copy of Arabic “qara'a bi-shm” (“call by the name”). ZELLENTIN'S REJECTION 2021 (Ch. 3, read in full): “Cuypers does not offer much support for his division”; he ignores the rhyme scheme (which changes between vv. 5 and 6, not between vv. 8 and 9); the repetition of a single particle (inna, vv. 6 and 8) is no adequate basis for a 6–8 unit; the v. 14 pivot is “quite problematic on formal grounds” — it ignores the first kallā (v. 6) and the fivefold r-'-y repetition (vv. 7, 9, 11, 13, 14) forming its own ABBBA' concentric structure; “Cuypers' proposed structure, in my view, does not ultimately convince, nor does it enhance our understanding of the surah's message.” ASNAWI'S REJECTION 2021 (read in full): Part 3 does not specify its joints/branches (violating SRA's own rule); v. 14 as a one-verse pivot section is unbalanced; the same tripartition already exists in Richard Bell; iqra'-as-prayer contradicts language, context, and ḥadīth. CITATION CORRECTION: the inventory C §19 claim that this source is “StRBS 20” is NOT confirmed — StRBS 27b is a general theory paper, not a QS 96 analysis; the correct source is the Gorgias 2012 chapter above. NOTE: the ID/EN trans of each segment below is a content summary (DRAFT), NOT a verse translation. ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 81): the Gorgias 2012 chapter read in full via ResearchGate (2128/2128 lines, 2026-12-02; pp. 343–370, analysis 348–362) — the ResearchGate uploader is unverified (provenance caveat); the scheme stays DRAFT because it is disputed by Zellentin 2021 + Asnawi 2021 (dissent recorded above). VALIDATED here means attribution verified from primary evidence, not the truth of the scheme.
```

### Operasi 81-10+13 modelNote.ar

**Anchor (lama, unik 1x):**
```
تدخل النموذج صيغةَ مسودة — قرار المستخدم 2026-12-01 (P-02). كويبرس (فصل Gorgias 2012): ثلاثة أجزاء متحدة المركز — الجزء 1 = 1–5 (قسمان، متوازيان)؛ الجزء 2 = 6–8 (ثلاثة مفاصل، متحد المركز، الآية 7 المحور)؛ الجزء 3 = 9–19 (عشر آيات، الآية 14 المحور؛ ثلاثة أقسام: 9–13 متوازٍ، 14 قسمًا محوريًّا، 15–19 متحد المركز). والسورة كلها متحدة المركز والجزء 2 (6–8) محورها. وأساس المحور: تكرار «إنّ» (الآيتان 6، 8). وتفسير كويبرس (متنازع فيه): «اقرأ» (الآية 1) = دعوة إلى الصلاة (لا أمر بالقراءة)، بناءً على الجناس «اقرأ»/«اقترب» (الآيتان 1/19) — فالسورة كلها إطار دعوة إلى الصلاة؛ و«ما لم يعلم» (الآية 5) = «أن الله يرى» (الآية 14)؛ و«اقرأ باسم» منقولة عن «قرأ بشم» («دعا بالاسم»). ورفض زيلنتين 2021 (الفصل 3، مقروء كاملًا): «كويبرس لا يقدم دعمًا كافيًا لتقسيمه»؛ ويهمل مخطط القافية (الذي يتغير بين الآيتين 5 و6 لا بين 8 و9)؛ وتكرار حرف واحد («إنّ»، الآيتان 6 و8) ليس أساسًا كافيًا لوحدة 6–8؛ ومحور الآية 14 «إشكالي جدًّا من الناحية الشكلية» — فهو يهمل «كلّا» الأولى (الآية 6) وتكرار ر-أ-ي خمس مرات (الآيات 7، 9، 11، 13، 14) الذي يكوّن بنية متحدة المركز ABBBA' مستقلة؛ و«بنية كويبرس المقترحة، في رأيي، لا تقنع في النهاية، ولا تعمّق فهمنا لرسالة السورة». ورفض أشناوي 2021 (مقروء كاملًا): الجزء 3 لا يحدد مفاصله وفروعه (مخالفًا قاعدة التحليل البلاغي نفسه)؛ والآية 14 قسمًا محوريًّا من آية واحدة غير متوازن؛ والتقسيم الثلاثي نفسه موجود أصلًا عند ريتشارد بل؛ و«اقرأ» بمعنى الدعاء يتعارض مع اللغة والسياق والحديث. وتصحيح الاستشهاد: ادعاء الجرد C §19 بأن هذا المصدر هو «StRBS 20» غير مؤكد — فـStRBS 27b ورقة نظرية عامة لا تحليل لسورة 96؛ والمصدر الصحيح فصل Gorgias 2012 أعلاه. وتنبيه: ترجمتا ID/EN لكل مقطع أدناه خلاصة مضمون (مسودة)، لا ترجمة آية. وتبقى هذه الصيغة مسودة حتى يُقرأ المصدر الأولي مباشرة و/أو يُتخذ قرار عتبة التحليل البلاغي.
```

**Baru:**
```
تدخل النموذج صيغةَ مسودة — قرار المستخدم 2026-12-01 (P-02)؛ والنسبة موثّقة 2026-12-01 (البند 81). كويبرس (فصل Gorgias 2012): ثلاثة أجزاء متحدة المركز — الجزء 1 = 1–5 (قسمان، متوازيان)؛ الجزء 2 = 6–8 (ثلاثة مفاصل، متحد المركز، الآية 7 المحور)؛ الجزء 3 = 9–19 (عشر آيات، الآية 14 المحور؛ ثلاثة أقسام: 9–13 متوازٍ، 14 قسمًا محوريًّا، 15–19 متحد المركز). والسورة كلها متحدة المركز والجزء 2 (6–8) محورها. وأساس المحور: تكرار «إنّ» (الآيتان 6، 8). وتفسير كويبرس (متنازع فيه): «اقرأ» (الآية 1) = دعوة إلى الصلاة (لا أمر بالقراءة)، بناءً على الجناس «اقرأ»/«اقترب» (الآيتان 1/19) — فالسورة كلها إطار دعوة إلى الصلاة؛ و«ما لم يعلم» (الآية 5) = «أن الله يرى» (الآية 14)؛ و«اقرأ باسم» منقولة عن «قرأ بشم» («دعا بالاسم»). ورفض زيلنتين 2021 (الفصل 3، مقروء كاملًا): «كويبرس لا يقدم دعمًا كافيًا لتقسيمه»؛ ويهمل مخطط القافية (الذي يتغير بين الآيتين 5 و6 لا بين 8 و9)؛ وتكرار حرف واحد («إنّ»، الآيتان 6 و8) ليس أساسًا كافيًا لوحدة 6–8؛ ومحور الآية 14 «إشكالي جدًّا من الناحية الشكلية» — فهو يهمل «كلّا» الأولى (الآية 6) وتكرار ر-أ-ي خمس مرات (الآيات 7، 9، 11، 13، 14) الذي يكوّن بنية متحدة المركز ABBBA' مستقلة؛ و«بنية كويبرس المقترحة، في رأيي، لا تقنع في النهاية، ولا تعمّق فهمنا لرسالة السورة». ورفض أشناوي 2021 (مقروء كاملًا): الجزء 3 لا يحدد مفاصله وفروعه (مخالفًا قاعدة التحليل البلاغي نفسه)؛ والآية 14 قسمًا محوريًّا من آية واحدة غير متوازن؛ والتقسيم الثلاثي نفسه موجود أصلًا عند ريتشارد بل؛ و«اقرأ» بمعنى الدعاء يتعارض مع اللغة والسياق والحديث. وتصحيح الاستشهاد: ادعاء الجرد C §19 بأن هذا المصدر هو «StRBS 20» غير مؤكد — فـStRBS 27b ورقة نظرية عامة لا تحليل لسورة 96؛ والمصدر الصحيح فصل Gorgias 2012 أعلاه. وتنبيه: ترجمتا ID/EN لكل مقطع أدناه خلاصة مضمون (مسودة)، لا ترجمة آية. رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 81): فصل ‏Gorgias 2012 مقروء كاملًا عبر ‏ResearchGate (2128/2128 سطرًا، 2026-12-02؛ ص 343–370، التحليل 348–362) — ورافع الملف على ‏ResearchGate غير موثّق (تحفظ المصدر)؛ والمخطط يبقى مسودة لأنه متنازع فيه عند زيلنتين 2021 + أشناوي 2021 (الاعتراض مسجل أعلاه). و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط.
```

### Operasi 81-14 button static

**Anchor (lama, unik 1x):**
```
Al-'Alaq (96) — varian Cuypers, tiga bagian konsentris 1–5 / 6–8 / 9–19 (DRAF; primer tidak dibaca langsung)</button>
```

**Baru:**
```
Al-'Alaq (96) — varian Cuypers, tiga bagian konsentris 1–5 / 6–8 / 9–19 (TERVALIDASI atribusi; skema tetap DRAF)</button>
```

### Operasi 81-15 btn.id

**Anchor (lama, unik 1x):**
```
btnAlaqCuypers: "Al-'Alaq (96) — varian Cuypers, tiga bagian konsentris 1–5 / 6–8 / 9–19 (DRAF; primer tidak dibaca langsung)"
```

**Baru:**
```
btnAlaqCuypers: "Al-'Alaq (96) — varian Cuypers, tiga bagian konsentris 1–5 / 6–8 / 9–19 (TERVALIDASI atribusi; skema tetap DRAF)"
```

### Operasi 81-16 btn.en

**Anchor (lama, unik 1x):**
```
btnAlaqCuypers: "Al-'Alaq (96) — Cuypers variant, three concentric parts 1–5 / 6–8 / 9–19 (DRAFT; primary not read directly)"
```

**Baru:**
```
btnAlaqCuypers: "Al-'Alaq (96) — Cuypers variant, three concentric parts 1–5 / 6–8 / 9–19 (VALIDATED attribution; scheme stays DRAFT)"
```

### Operasi 81-17 btn.ar

**Anchor (lama, unik 1x):**
```
btnAlaqCuypers: "العلق (96) — صيغة كويبرس، ثلاثة أجزاء متحدة المركز 1–5 / 6–8 / 9–19 (مسودة؛ المصدر الأولي لم يُقرأ مباشرة)"
```

**Baru:**
```
btnAlaqCuypers: "العلق (96) — صيغة كويبرس، ثلاثة أجزاء متحدة المركز 1–5 / 6–8 / 9–19 (موثّقة النسبة؛ المخطط يبقى مسودة)"
```

### Operasi 81-18 MODEL_NAMES

**Anchor (lama, unik 1x):**
```
alaqCuypers:"Al-'Alaq (96) — varian Cuypers (DRAF)"
```

**Baru:**
```
alaqCuypers:"Al-'Alaq (96) — varian Cuypers (TERVALIDASI atribusi)"
```
