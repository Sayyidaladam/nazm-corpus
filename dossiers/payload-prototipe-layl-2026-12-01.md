# Payload prototipe — QS 92 (layl) atribusi → TERVALIDASI (butir 82)

**Status: DISETUJUI PENGGUNA 2026-12-01 18:22 PST (butir 82) — SIAP DITERAPKAN.**

**Sifat perubahan:** atribusi SAJA (mapStatus, title, source, modelNote, tombol, MODEL_NAMES). Segmen, pivotIndex (4), Arab, dan RING_FOR_SURAH TIDAK berubah; skema tetap DRAF. Preseden: QS 85 (Cuypers 2001, TERVALIDASI) + QS 51 SRA (Batch 3). Hanya QS 92 — QS 86–90/82–84/93–98 tetap DRAF, jangan sentuh. Sitasi benar: AnIsl 34 (2000), hlm. 95–138 (BUKAN "Annales islamologiques (MIDÉO)").

**Verifikasi wajib sesudah terap:** tiap anchor lama 0x; tiap string baru 1x; `mapStatus: "validated"` pada blok layl; hero 117; RING_MODELS 117 kunci; pivotIndex total 73; `node --check` lolos; tidak ada kunci/model lain berubah.

### Operasi 82-1 mapStatus

**Anchor (lama, unik 1x):**
```
      layl: {
        pivotIndex: 4,
```

**Baru:**
```
      layl: {
        mapStatus: "validated",
        pivotIndex: 4,
```

### Operasi 82-2 title.id

**Anchor (lama, unik 1x):**
```
pusat 12–13 'sungguh, Kamilah yang memberi petunjuk' (DRAF)
```

**Baru:**
```
pusat 12–13 'sungguh, Kamilah yang memberi petunjuk' (TERVALIDASI atribusi; skema tetap DRAF)
```

### Operasi 82-3 title.en

**Anchor (lama, unik 1x):**
```
centre 12–13 'indeed, upon Us is guidance' (DRAFT)
```

**Baru:**
```
centre 12–13 'indeed, upon Us is guidance' (VALIDATED attribution; scheme stays DRAFT)
```

### Operasi 82-4 title.ar

**Anchor (lama, unik 1x):**
```
المركز 12–13 «إن علينا للهدى» (مسودة)
```

**Baru:**
```
المركز 12–13 «إن علينا للهدى» (موثّقة النسبة؛ المخطط يبقى مسودة)
```

### Operasi 82-5 source.id

**Anchor (lama, unik 1x):**
```
Michel Cuypers, « Structures rhétoriques des sourates 92 à 98 », Annales islamologiques 34 (2000), hlm. 95–138, IFAO — §1 QS 92, teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/034/06); status model DRAF
```

**Baru:**
```
Michel Cuypers, « Structures rhétoriques des sourates 92 à 98 », Annales islamologiques 34 (2000), hlm. 95–138, IFAO — §1 QS 92, teks primer PDF IFAO dibaca langsung (https://www.ifao.egnet.net/anisl/034/06); status model: atribusi TERVALIDASI; skema DRAF
```

### Operasi 82-6 source.en

**Anchor (lama, unik 1x):**
```
Michel Cuypers, 'Structures rhétoriques des sourates 92 à 98', Annales islamologiques 34 (2000), pp. 95–138, IFAO — §1 on QS 92, the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/034/06); DRAFT model status
```

**Baru:**
```
Michel Cuypers, 'Structures rhétoriques des sourates 92 à 98', Annales islamologiques 34 (2000), pp. 95–138, IFAO — §1 on QS 92, the IFAO PDF primary text read directly (https://www.ifao.egnet.net/anisl/034/06); model status: attribution VALIDATED; scheme DRAFT
```

### Operasi 82-7 source.ar

**Anchor (lama, unik 1x):**
```
ميشيل كويبرس، «Structures rhétoriques des sourates 92 à 98»، Annales islamologiques ‏34 (2000)، ص 95–138، IFAO — الفقرة 1 عن سورة 92، والنص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/034/06)؛ حالة النموذج مسودة
```

**Baru:**
```
ميشيل كويبرس، «Structures rhétoriques des sourates 92 à 98»، Annales islamologiques ‏34 (2000)، ص 95–138، IFAO — الفقرة 1 عن سورة 92، والنص الأولي من ملف IFAO مقروء مباشرة (https://www.ifao.egnet.net/anisl/034/06)؛ حالة النموذج: النسبة موثّقة؛ المخطط مسودة
```

### Operasi 82-8+11 modelNote.id

**Anchor (lama, unik 1x):**
```
MASUK PROTOTIPE sebagai DRAF. Skema TERVALIDASI sebagai atribusi Cuypers (AnIsl 34, 2000, §1): pendahuluan 1–4 (sumpah malam, siang, dan penciptaan laki-laki–perempuan); dua bagian 5–11 / 14–21 konsentris mengelilingi segmen pusat 12–13: «Sungguh, Kamilah yang memberi petunjuk; dan sungguh, Kamilah (yang memiliki) akhirat dan dunia». Kiasme dalam 5–21: A 5–7 / B 8–10 / C 11 / x 12–13 / C′ 14 / B′ 15–16 / A′ 17–18, ditambah morceau penutup 19–21. CATATAN TEKS: judul §1.4 dalam hasil crawl PDF tertulis 'Le centre (12-19)' — jelas salah ketik untuk 12–13 (isi pasal membahas 12–13 sebagai pusat). CATATAN KEJUJURAN: skema dari artikel Prancis 2000; revisi edisi buku Inggris 2018 belum terverifikasi. Peringatan Sinai (2017) tetap berlaku.
```

**Baru:**
```
MASUK PROTOTIPE sebagai DRAF — ATRIBUSI TERVALIDASI 2026-12-01 (butir 82). Skema TERVALIDASI sebagai atribusi Cuypers (AnIsl 34, 2000, §1): pendahuluan 1–4 (sumpah malam, siang, dan penciptaan laki-laki–perempuan); dua bagian 5–11 / 14–21 konsentris mengelilingi segmen pusat 12–13: «Sungguh, Kamilah yang memberi petunjuk; dan sungguh, Kamilah (yang memiliki) akhirat dan dunia». Kiasme dalam 5–21: A 5–7 / B 8–10 / C 11 / x 12–13 / C′ 14 / B′ 15–16 / A′ 17–18, ditambah morceau penutup 19–21. CATATAN TEKS: judul §1.4 dalam hasil crawl PDF tertulis 'Le centre (12-19)' — jelas salah ketik untuk 12–13 (isi pasal membahas 12–13 sebagai pusat). CATATAN KEJUJURAN: skema dari artikel Prancis 2000; revisi edisi buku Inggris 2018 belum terverifikasi. Peringatan Sinai (2017) tetap berlaku. ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 82): AnIsl 34 (2000) dibaca penuh dari situs penerbit IFAO (https://www.ifao.egnet.net/anisl/034/06; §1 QS 92, pusat 12–13 terverifikasi; sitasi benar AnIsl 34 (2000), hlm. 95–138); skema tetap DRAF. TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema.
```

### Operasi 82-9+12 modelNote.en

**Anchor (lama, unik 1x):**
```
ENTERS THE PROTOTYPE as DRAFT. The scheme is VALIDATED as a Cuypers attribution (AnIsl 34, 2000, §1): an introduction 1–4 (oaths by the night, the day, and the creation of male and female); two parts 5–11 / 14–21 concentric around the central segment 12–13: 'Indeed, upon Us is guidance; and indeed, to Us belong the Hereafter and the first (life)'. The chiasmus within 5–21: A 5–7 / B 8–10 / C 11 / x 12–13 / C′ 14 / B′ 15–16 / A′ 17–18, plus a closing morceau 19–21. TEXT NOTE: the heading of §1.4 in the PDF crawl reads 'Le centre (12-19)' — plainly a typo for 12–13 (the section discusses 12–13 as the centre). HONESTY NOTE: the scheme is from the 2000 French article; the 2018 English book edition's revisions are unverified. Sinai's (2017) warning still applies.
```

**Baru:**
```
ENTERS THE PROTOTYPE as DRAFT — ATTRIBUTION VALIDATED 2026-12-01 (item 82). The scheme is VALIDATED as a Cuypers attribution (AnIsl 34, 2000, §1): an introduction 1–4 (oaths by the night, the day, and the creation of male and female); two parts 5–11 / 14–21 concentric around the central segment 12–13: 'Indeed, upon Us is guidance; and indeed, to Us belong the Hereafter and the first (life)'. The chiasmus within 5–21: A 5–7 / B 8–10 / C 11 / x 12–13 / C′ 14 / B′ 15–16 / A′ 17–18, plus a closing morceau 19–21. TEXT NOTE: the heading of §1.4 in the PDF crawl reads 'Le centre (12-19)' — plainly a typo for 12–13 (the section discusses 12–13 as the centre). HONESTY NOTE: the scheme is from the 2000 French article; the 2018 English book edition's revisions are unverified. Sinai's (2017) warning still applies. ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 82): AnIsl 34 (2000) read in full from the publisher's IFAO site (https://www.ifao.egnet.net/anisl/034/06; §1 on QS 92, centre 12–13 verified; correct citation AnIsl 34 (2000), pp. 95–138); the scheme stays DRAFT. VALIDATED here means attribution verified from primary evidence, not the truth of the scheme.
```

### Operasi 82-10+13 modelNote.ar

**Anchor (lama, unik 1x):**
```
يدخل النموذج مسودةً. والمخطط موثّق بوصفه نسبةً إلى كويبرس (AnIsl ‏34، 2000، §1): مقدمة 1–4 (القسم بالليل والنهار وخلق الذكر والأنثى)؛ وجزآن 5–11 / 14–21 متحدا المركز حول المقطع المركزي 12–13: «إن علينا للهدى؛ وإن لنا للآخرة والأولى». والكياسما داخل 5–21: A ‏5–7 / B ‏8–10 / C ‏11 / x ‏12–13 / C′ ‏14 / B′ ‏15–16 / A′ ‏17–18، مع مقطع ختامي 19–21. وملاحظة نصية: عنوان §1.4 في زحف PDF مكتوب «Le centre (12-19)» — وهو خطأ مطبعي واضح لـ12–13 (فالمقطع يبحث 12–13 مركزًا). وملاحظة صدق: المخطط من المقال الفرنسي 2000؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة. وتحذير سيناي (2017) سارٍ.
```

**Baru:**
```
يدخل النموذج مسودةً — والنسبة موثّقة 2026-12-01 (البند 82). والمخطط موثّق بوصفه نسبةً إلى كويبرس (AnIsl ‏34، 2000، §1): مقدمة 1–4 (القسم بالليل والنهار وخلق الذكر والأنثى)؛ وجزآن 5–11 / 14–21 متحدا المركز حول المقطع المركزي 12–13: «إن علينا للهدى؛ وإن لنا للآخرة والأولى». والكياسما داخل 5–21: A ‏5–7 / B ‏8–10 / C ‏11 / x ‏12–13 / C′ ‏14 / B′ ‏15–16 / A′ ‏17–18، مع مقطع ختامي 19–21. وملاحظة نصية: عنوان §1.4 في زحف PDF مكتوب «Le centre (12-19)» — وهو خطأ مطبعي واضح لـ12–13 (فالمقطع يبحث 12–13 مركزًا). وملاحظة صدق: المخطط من المقال الفرنسي 2000؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة. وتحذير سيناي (2017) سارٍ. رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 82): ‏AnIsl 34 (2000) مقروء كاملًا من موقع الناشر ‏IFAO (‏https://www.ifao.egnet.net/anisl/034/06؛ الفقرة 1 عن سورة 92، والمركز 12–13 موثّق؛ والاستشهاد الصحيح ‏AnIsl 34 (2000)، ص 95–138)؛ والمخطط يبقى مسودة. و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط.
```

### Operasi 82-14 button static

**Anchor (lama, unik 1x):**
```
Al-Layl (92) — konsentris, pusat 12–13 (DRAF)</button>
```

**Baru:**
```
Al-Layl (92) — konsentris, pusat 12–13 (TERVALIDASI atribusi; skema tetap DRAF)</button>
```

### Operasi 82-15 btn.id

**Anchor (lama, unik 1x):**
```
btnLayl: "Al-Layl (92) — konsentris, pusat 12–13 (DRAF)"
```

**Baru:**
```
btnLayl: "Al-Layl (92) — konsentris, pusat 12–13 (TERVALIDASI atribusi; skema tetap DRAF)"
```

### Operasi 82-16 btn.en

**Anchor (lama, unik 1x):**
```
btnLayl: "Al-Layl (92) — concentric, centre 12–13 (DRAFT)"
```

**Baru:**
```
btnLayl: "Al-Layl (92) — concentric, centre 12–13 (VALIDATED attribution; scheme stays DRAFT)"
```

### Operasi 82-17 btn.ar

**Anchor (lama, unik 1x):**
```
btnLayl: "الليل (92) — متحدة المركز، المركز 12–13 (مسودة)"
```

**Baru:**
```
btnLayl: "الليل (92) — متحدة المركز، المركز 12–13 (موثّقة النسبة؛ المخطط يبقى مسودة)"
```

### Operasi 82-18 MODEL_NAMES

**Anchor (lama, unik 1x):**
```
layl:"Al-Layl (92) — Cuypers 2000 (DRAF)"
```

**Baru:**
```
layl:"Al-Layl (92) — Cuypers 2000 (TERVALIDASI atribusi)"
```
