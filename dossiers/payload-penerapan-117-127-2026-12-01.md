# Payload penerapan §9A 117–127 (Gelombang 2)

Terapkan op demi op dengan pencarian string persis (byte-exact) pada prototipe `prototipe-geometri-al-qur-an`, sesuai urutan nomor op. Jangkar lama 1x sebelum diganti, 0x sesudahnya; string baru tepat 1x per lokasi. Op perpanjangan: string baru mengandung jangkar lama sebagai awalan — uji: jangkar lama 1x sebelum, string baru 1x sesudah, jangkar lama tersisa tepat 1x dan hanya sebagai awalan string baru.

Batch penerapan (artifact.edit, berurutan):
1. Batch A — 117, 127, 119 (21 op).
2. Batch B — 120 naziat (21 op).
3. Batch C — 123 ikhlasCuypers (6 op) + 118 stat1 (4 op) + hero 117→118 (17 op) = 27 op.

## 117-qiyamahSRA-mapstatus — butir 117, model `qiyamahSRA`, field mapStatus (RING_MODELS)

OLD:
```
      qiyamahSRA: {
        pivotIndex: [2, 3],
```

NEW:
```
      qiyamahSRA: {
        mapStatus: "validated",
        pivotIndex: [2, 3],
```

## 117-qiyamahSRA-title-id — butir 117, model `qiyamahSRA`, field title (id)

OLD:
```
Struktur cermin — Al-Qiyamah (QS 75), Asnawi 2018 (SRA): ABC/C′B′A′ — 6 piece, 2 part, 1 passage; pusat konsentris CC′ 16–25, cermin tanpa pusat tunggal (DRAF)
```

NEW:
```
Struktur cermin — Al-Qiyamah (QS 75), Asnawi 2018 (SRA): ABC/C′B′A′ — 6 piece, 2 part, 1 passage; pusat konsentris CC′ 16–25, cermin tanpa pusat tunggal (TERVALIDASI atribusi; skema tetap DRAF)
```

## 117-qiyamahSRA-title-en — butir 117, model `qiyamahSRA`, field title (en)

OLD:
```
Mirror structure — Al-Qiyamah (QS 75), Asnawi 2018 (SRA): ABC/C′B′A′ — 6 pieces, 2 parts, 1 passage; concentric centre CC′ 16–25, mirror with no single centre (DRAFT)
```

NEW:
```
Mirror structure — Al-Qiyamah (QS 75), Asnawi 2018 (SRA): ABC/C′B′A′ — 6 pieces, 2 parts, 1 passage; concentric centre CC′ 16–25, mirror with no single centre (VALIDATED attribution; scheme stays DRAFT)
```

## 117-qiyamahSRA-title-ar — butir 117, model `qiyamahSRA`, field title (ar)

OLD:
```
البنية المرآتية — القيامة (75)، أسناوي 2018 (SRA): ABC/C′B′A′ — 6 قطع، وجزآن، ومقطع واحد؛ والمركز المتحد CC′ 16–25، والمرآة بلا مركز واحد (مسودة)
```

NEW:
```
البنية المرآتية — القيامة (75)، أسناوي 2018 (SRA): ABC/C′B′A′ — 6 قطع، وجزآن، ومقطع واحد؛ والمركز المتحد CC′ 16–25، والمرآة بلا مركز واحد (موثّقة النسبة؛ المخطط يبقى مسودة)
```

## 117-qiyamahSRA-btn-html — butir 117, model `qiyamahSRA`, field button (html)

OLD:
```
data-i18n="btnQiyamahSRA">Al-Qiyamah (75) — Varian SRA Asnawi 2018 — DRAF</button>
```

NEW:
```
data-i18n="btnQiyamahSRA">Al-Qiyamah (75) — Varian SRA Asnawi 2018 — (TERVALIDASI atribusi; skema tetap DRAF)</button>
```

## 117-qiyamahSRA-btn-id — butir 117, model `qiyamahSRA`, field button (id)

OLD:
```
btnQiyamahSRA: "Al-Qiyamah (75) — Varian SRA Asnawi 2018 — DRAF"
```

NEW:
```
btnQiyamahSRA: "Al-Qiyamah (75) — Varian SRA Asnawi 2018 — (TERVALIDASI atribusi; skema tetap DRAF)"
```

## 117-qiyamahSRA-btn-en — butir 117, model `qiyamahSRA`, field button (en)

OLD:
```
btnQiyamahSRA: "Al-Qiyamah (75) — Asnawi 2018 SRA variant — DRAFT"
```

NEW:
```
btnQiyamahSRA: "Al-Qiyamah (75) — Asnawi 2018 SRA variant — (VALIDATED attribution; scheme stays DRAFT)"
```

## 117-qiyamahSRA-btn-ar — butir 117, model `qiyamahSRA`, field button (ar)

OLD:
```
btnQiyamahSRA: "القيامة (75) — صيغة SRA أسناوي 2018 — مسودة"
```

NEW:
```
btnQiyamahSRA: "القيامة (75) — صيغة SRA أسناوي 2018 — (موثّقة النسبة؛ المخطط يبقى مسودة)"
```

## 117-qiyamahSRA-modelnames — butir 117, model `qiyamahSRA`, field MODEL_NAMES (MODEL_NAMES)

OLD:
```
qiyamahSRA:"Al-Qiyamah (75) — Varian SRA Asnawi 2018, cermin ABC/C′B′A′ (DRAF)"
```

NEW:
```
qiyamahSRA:"Al-Qiyamah (75) — Varian SRA Asnawi 2018, cermin ABC/C′B′A′ (TERVALIDASI atribusi)"
```

## 127-maryamGokkir-mapstatus — butir 127, model `maryamGokkir`, field mapStatus (RING_MODELS)

OLD:
```
      maryamGokkir: {
        pivotIndex: -1,
```

NEW:
```
      maryamGokkir: {
        mapStatus: "validated",
        pivotIndex: -1,
```

## 127-maryamGokkir-title-id — butir 127, model `maryamGokkir`, field title (id)

OLD:
```
Maryam (QS 19) — varian Gökkir 2006: I Naratif 2–58 / II Polemik 59–98, jeda utama 58|59 (DRAF)
```

NEW:
```
Maryam (QS 19) — varian Gökkir 2006: I Naratif 2–58 / II Polemik 59–98, jeda utama 58|59 (TERVALIDASI atribusi; skema tetap DRAF)
```

## 127-maryamGokkir-title-en — butir 127, model `maryamGokkir`, field title (en)

OLD:
```
Maryam (QS 19) — Gökkir 2006 variant: I Narrative 2–58 / II Polemic 59–98, main break at 58|59 (DRAFT)
```

NEW:
```
Maryam (QS 19) — Gökkir 2006 variant: I Narrative 2–58 / II Polemic 59–98, main break at 58|59 (VALIDATED attribution; scheme stays DRAFT)
```

## 127-maryamGokkir-title-ar — butir 127, model `maryamGokkir`, field title (ar)

OLD:
```
مريم (19) — صيغة غوكير 2006: ‏I القصص 2–58 / II الجدل 59–98، القطع الرئيس عند 58|59 ‏(مسودة)
```

NEW:
```
مريم (19) — صيغة غوكير 2006: ‏I القصص 2–58 / II الجدل 59–98، القطع الرئيس عند 58|59 ‏(موثّقة النسبة؛ المخطط يبقى مسودة)
```

## 127-maryamGokkir-btn-html — butir 127, model `maryamGokkir`, field button (html)

OLD:
```
data-i18n="btnMaryamGokkir">Maryam (19) — varian Gökkir 2006, jeda utama 58|59 (DRAF)</button>
```

NEW:
```
data-i18n="btnMaryamGokkir">Maryam (19) — varian Gökkir 2006, jeda utama 58|59 (TERVALIDASI atribusi; skema tetap DRAF)</button>
```

## 127-maryamGokkir-btn-id — butir 127, model `maryamGokkir`, field button (id)

OLD:
```
btnMaryamGokkir: "Maryam (19) — varian Gökkir 2006, jeda utama 58|59 (DRAF)"
```

NEW:
```
btnMaryamGokkir: "Maryam (19) — varian Gökkir 2006, jeda utama 58|59 (TERVALIDASI atribusi; skema tetap DRAF)"
```

## 127-maryamGokkir-btn-en — butir 127, model `maryamGokkir`, field button (en)

OLD:
```
btnMaryamGokkir: "Maryam (19) — Gökkir 2006 variant, main break 58|59 (DRAFT)"
```

NEW:
```
btnMaryamGokkir: "Maryam (19) — Gökkir 2006 variant, main break 58|59 (VALIDATED attribution; scheme stays DRAFT)"
```

## 127-maryamGokkir-btn-ar — butir 127, model `maryamGokkir`, field button (ar)

OLD:
```
btnMaryamGokkir: "مريم (19) — صيغة غوكير 2006، الفاصل الرئيس 58|59 (مسودة)"
```

NEW:
```
btnMaryamGokkir: "مريم (19) — صيغة غوكير 2006، الفاصل الرئيس 58|59 (موثّقة النسبة؛ المخطط يبقى مسودة)"
```

## 127-maryamGokkir-modelnames — butir 127, model `maryamGokkir`, field MODEL_NAMES (MODEL_NAMES)

OLD:
```
maryamGokkir:"Maryam (19) — varian Gökkir 2006 (DRAF)"
```

NEW:
```
maryamGokkir:"Maryam (19) — varian Gökkir 2006 (TERVALIDASI atribusi)"
```

## 119-muddaththirCuypers-note-tail-id — butir 119, model `muddaththirCuypers`, field modelNote (tail-id)

OLD:
```
Atribusi TERVALIDASI (PDF StRBS 37 dibaca penuh); skema tetap DRAF — keputusan pengguna atas pertanyaan B-06 (apakah satu primer cukup untuk TERVALIDASI atribusi) masih menunggu. Peringatan Sinai (2017) berlaku.
```

NEW:
```
Atribusi TERVALIDASI (PDF StRBS 37 dibaca penuh; §9A 38; ambang B-06 diputuskan §9A 39, 2026-12-01); skema tetap DRAF. Peringatan Sinai (2017) berlaku.
```

## 119-muddaththirCuypers-note-tail-en — butir 119, model `muddaththirCuypers`, field modelNote (tail-en)

OLD:
```
Attribution VALIDATED (the StRBS 37 PDF read in full); the scheme remains DRAFT — the user's decision on question B-06 (whether one primary source suffices for VALIDATED attribution) is still pending. Sinai's (2017) caution applies.
```

NEW:
```
Attribution VALIDATED (the StRBS 37 PDF read in full; §9A 38; the B-06 threshold decided in §9A 39, 2026-12-01); the scheme remains DRAFT. Sinai's (2017) caution applies.
```

## 119-muddaththirCuypers-note-tail-ar — butir 119, model `muddaththirCuypers`, field modelNote (tail-ar)

OLD:
```
والنسبة موثّقة (ملف StRBS 37 مقروء كاملًا)؛ والمخطط يبقى مسودة — وقرار المستخدم في السؤال B-06 (هل يكفي مصدر أولي واحد للنسبة الموثّقة) ما زال معلّقًا. وتحذير سيناي (2017) سارٍ.
```

NEW:
```
والنسبة موثّقة (ملف StRBS 37 مقروء كاملًا؛ §9A 38؛ وعتبة السؤال B-06 حُسمت في §9A 39، 2026-12-01)؛ والمخطط يبقى مسودة. وتحذير سيناي (2017) سارٍ.
```

## 120-naziat-mapstatus — butir 120, model `naziat`, field mapStatus (RING_MODELS)

OLD:
```
      naziat: {
        pivotIndex: -1,
```

NEW:
```
      naziat: {
        mapStatus: "validated",
        pivotIndex: -1,
```

## 120-naziat-title-id — butir 120, model `naziat`, field title (id)

OLD:
```
Struktur cermin — An-Nazi'at (QS 79), Heavenly Order: A 1–14 / B 15–26 / B′ 27–33 / A′ 34–46, tanpa poros tengah (DRAF)
```

NEW:
```
Struktur cermin — An-Nazi'at (QS 79), Heavenly Order: A 1–14 / B 15–26 / B′ 27–33 / A′ 34–46, tanpa poros tengah (TERVALIDASI atribusi; skema tetap DRAF)
```

## 120-naziat-title-en — butir 120, model `naziat`, field title (en)

OLD:
```
Mirror structure — An-Nazi'at (QS 79), Heavenly Order: A 1–14 / B 15–26 / B′ 27–33 / A′ 34–46, with no central pivot (DRAFT)
```

NEW:
```
Mirror structure — An-Nazi'at (QS 79), Heavenly Order: A 1–14 / B 15–26 / B′ 27–33 / A′ 34–46, with no central pivot (VALIDATED attribution; scheme stays DRAFT)
```

## 120-naziat-title-ar — butir 120, model `naziat`, field title (ar)

OLD:
```
البنية المرآتية — النازعات (79)، Heavenly Order: A ‏1–14 / B ‏15–26 / B′ ‏27–33 / A′ ‏34–46، بلا محور أوسط (مسودة)
```

NEW:
```
البنية المرآتية — النازعات (79)، Heavenly Order: A ‏1–14 / B ‏15–26 / B′ ‏27–33 / A′ ‏34–46، بلا محور أوسط (موثّقة النسبة؛ المخطط يبقى مسودة)
```

## 120-naziat-source-id — butir 120, model `naziat`, field source (id)

OLD:
```
Heavenly Order, aplikasi web (heavenlyorder.app/surah/79) — struktur cermin AB/B′A′ dari data aplikasi, sumber 'Author's own analysis'; status model DRAF
```

NEW:
```
Hamdi Putra Ahmad, 'Thematic and Structural Unity of Q 79 (al-Nāziʿāt): An Intratextual and Intertextual Analysis', QiST: Journal of Quran and Tafseer Studies 4(1) (2025), hlm. 41–55, DOI 10.23917/qist.v4i1.6698 — dibaca penuh (906/906 baris) dari situs penerbit (journals2.ums.ac.id); struktur tripartit Bagian I 1–14 / Bagian II 15–33 / Bagian III 34–46 berimpit persis dengan segmen live A 1–14 / B 15–26 / B′ 27–33 / A′ 34–46; label 'cermin' dari Heavenly Order (heavenlyorder.app/surah/79); atribusi TERVALIDASI (butir 120), skema tetap DRAF.
```

## 120-naziat-source-en — butir 120, model `naziat`, field source (en)

OLD:
```
Heavenly Order, web app (heavenlyorder.app/surah/79) — the AB/B′A′ mirror structure from the app data, source 'Author's own analysis'; DRAFT model status
```

NEW:
```
Hamdi Putra Ahmad, 'Thematic and Structural Unity of Q 79 (al-Nāziʿāt): An Intratextual and Intertextual Analysis', QiST: Journal of Quran and Tafseer Studies 4(1) (2025), pp. 41–55, DOI 10.23917/qist.v4i1.6698 — read in full (906/906 lines) from the publisher's site (journals2.ums.ac.id); the tripartite structure Part I 1–14 / Part II 15–33 / Part III 34–46 coincides exactly with the live segments A 1–14 / B 15–26 / B′ 27–33 / A′ 34–46; the 'mirror' label from Heavenly Order (heavenlyorder.app/surah/79); attribution VALIDATED (item 120), scheme remains DRAFT.
```

## 120-naziat-source-ar — butir 120, model `naziat`, field source (ar)

OLD:
```
Heavenly Order، التطبيق الإلكتروني ‏(heavenlyorder.app/surah/79) — البنية المرآتية AB/B′A′ من بيانات التطبيق، والمصدر «تحليل المؤلف نفسه»؛ حالة النموذج مسودة
```

NEW:
```
حمدي بوترا أحمد، «Thematic and Structural Unity of Q 79 (al-Nāziʿāt): An Intratextual and Intertextual Analysis»، ‏QiST: Journal of Quran and Tafseer Studies ‏4(1) (2025)، ص 41–55، ‏DOI ‏10.23917/qist.v4i1.6698 — مقروء كاملًا (906/906 سطور) من موقع الناشر (‏journals2.ums.ac.id‏)؛ والبنية الثلاثية الجزء I ‏1–14 / الجزء II ‏15–33 / الجزء III ‏34–46 تطابق تمامًا مقاطع النموذج الحي A ‏1–14 / B ‏15–26 / B′ ‏27–33 / A′ ‏34–46؛ وتسمية «المرآة» من Heavenly Order (‏heavenlyorder.app/surah/79‏)؛ والنسبة موثّقة (البند 120)، والمخطط يبقى مسودة.
```

## 120-naziat-note-head-id — butir 120, model `naziat`, field modelNote (head-id)

OLD:
```
MASUK PROTOTIPE sebagai DRAF — dengan CATATAN BENTUK:
```

NEW:
```
MASUK PROTOTIPE sebagai DRAF — ATRIBUSI TERVALIDASI 2026-12-01 (butir 120); dengan CATATAN BENTUK:
```

## 120-naziat-note-head-en — butir 120, model `naziat`, field modelNote (head-en)

OLD:
```
ENTERED INTO THE PROTOTYPE as DRAFT — with a NOTE ON FORM:
```

NEW:
```
ENTERED INTO THE PROTOTYPE as DRAFT — ATTRIBUTION VALIDATED 2026-12-01 (item 120); with a NOTE ON FORM:
```

## 120-naziat-note-head-ar — butir 120, model `naziat`, field modelNote (head-ar)

OLD:
```
أُدخل النموذج في النموذج الأولي بصفة مسودة — مع ملاحظة على الشكل:
```

NEW:
```
أُدخل النموذج في النموذج الأولي بصفة مسودة — والنسبة موثّقة 2026-12-01 (البند 120)؛ مع ملاحظة على الشكل:
```

## 120-naziat-note-point1-id — butir 120, model `naziat`, field modelNote (point1-id)

OLD:
```
menurutnya adalah 79:40–41. CATATAN KEJUJURAN: (1) Heavenly Order sumber populer (analisis penulis sendiri) — menurut ambang §9 (K4) tidak cukup untuk TERVALIDASI; model ini DRAF.
```

NEW:
```
menurutnya adalah 79:40–41. CATATAN KEJUJURAN: (1) Atribusi kini TERVALIDASI dari primer QiST 2025 (butir 120); Heavenly Order (analisis penulis sendiri, sumber populer K4) tetap menjadi sumber label 'cermin' saja, bukan saksi atribusi.
```

## 120-naziat-note-point1-en — butir 120, model `naziat`, field modelNote (point1-en)

OLD:
```
its 'verse at the heart of the surah' is 79:40–41. HONESTY NOTES: (1) Heavenly Order is a popular source (the author's own analysis) — under the §9 threshold (K4) it does not suffice for VALIDATED; this model is DRAFT.
```

NEW:
```
its 'verse at the heart of the surah' is 79:40–41. HONESTY NOTES: (1) Attribution is now VALIDATED from the QiST 2025 primary source (item 120); Heavenly Order (the author's own analysis, a popular K4 source) remains only the source of the 'mirror' label, not an attribution witness.
```

## 120-naziat-note-point1-ar — butir 120, model `naziat`, field modelNote (point1-ar)

OLD:
```
عنده 79:40–41. ملاحظات الأمانة: (1) Heavenly Order مصدر شعبي (تحليل المؤلف نفسه) — فهو بحسب عتبة §9 ‏(K4) لا يكفي للتوثيق؛ والنموذج مسودة.
```

NEW:
```
عنده 79:40–41. ملاحظات الأمانة: (1) النسبة الآن موثّقة من المصدر الأولي QiST 2025 (البند 120)؛ وHeavenly Order (تحليل المؤلف نفسه، مصدر شعبي K4) يبقى مصدر تسمية «المرآة» فقط، لا شاهد نسبة.
```

## 120-naziat-note-tail-id — butir 120, model `naziat`, field modelNote (tail-id)

OLD:
```
(5) Terjemahan ID/EN tiap segmen ditulis mengikuti Kemenag 2019 / Saheeh International dan masih DRAF untuk verifikasi akhir ke cetakan resmi.
```

NEW:
```
(5) Terjemahan ID/EN tiap segmen ditulis mengikuti Kemenag 2019 / Saheeh International dan masih DRAF untuk verifikasi akhir ke cetakan resmi. ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 120): Hamdi Putra Ahmad, QiST 4(1) (2025), hlm. 41–55, DOI 10.23917/qist.v4i1.6698, dibaca penuh (906/906 baris) dari situs penerbit — struktur tripartit Bagian I 1–14 / Bagian II 15–33 / Bagian III 34–46 berimpit persis dengan segmen live A 1–14 / B 15–26 / B′ 27–33 / A′ 34–46, beserta kaitan intratekstual antar-bagian (pengulangan leksem al-kubrā 20/34, ṭaghā 17/37, yasʿā/saʿā 22/35, arā/yarā 20/36; 'argumentative bracketing' awal–akhir surah; pembelaan ay. 33 sebagai bagian integral melawan klaim interpolasi Neuwirth); artikel itu membingkai struktur sebagai kesatuan tripartit, bukan sebagai cermin eksplisit — label cermin tetap bacaan Heavenly Order; saksi kedua (Alharthi 2019) belum terbaca; skema tetap DRAF. TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema.
```

## 120-naziat-note-tail-en — butir 120, model `naziat`, field modelNote (tail-en)

OLD:
```
(5) The ID/EN translations of each segment follow Kemenag 2019 / Saheeh International and remain DRAFT pending final verification against the official prints.
```

NEW:
```
(5) The ID/EN translations of each segment follow Kemenag 2019 / Saheeh International and remain DRAFT pending final verification against the official prints. ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 120): Hamdi Putra Ahmad, QiST 4(1) (2025), pp. 41–55, DOI 10.23917/qist.v4i1.6698, read in full (906/906 lines) from the publisher's site — the tripartite structure Part I 1–14 / Part II 15–33 / Part III 34–46 coincides exactly with the live segments A 1–14 / B 15–26 / B′ 27–33 / A′ 34–46, together with the intratextual links between parts documented in the article (the repeated lexemes al-kubrā 20/34, ṭaghā 17/37, yasʿā/saʿā 22/35, arā/yarā 20/36; the 'argumentative bracketing' of the surah's opening and close; the defence of v. 33 as an integral part against Neuwirth's interpolation claim); the article frames the structure as a tripartite unity, not as an explicit mirror — the mirror label remains a Heavenly Order reading; the second witness (Alharthi 2019) has not been read; the scheme stays DRAFT. VALIDATED here means attribution verified from primary evidence, not the truth of the scheme.
```

## 120-naziat-note-tail-ar — butir 120, model `naziat`, field modelNote (tail-ar)

OLD:
```
(5) ترجمات كل مقطع بالإندونيسية والإنجليزية كُتبت على نمط Kemenag 2019 وSaheeh International وتبقى مسودة حتى التحقق النهائي من الطبعات الرسمية.
```

NEW:
```
(5) ترجمات كل مقطع بالإندونيسية والإنجليزية كُتبت على نمط Kemenag 2019 وSaheeh International وتبقى مسودة حتى التحقق النهائي من الطبعات الرسمية. رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 120): حمدي بوترا أحمد، ‏QiST ‏4(1) (2025)، ص 41–55، ‏DOI ‏10.23917/qist.v4i1.6698، مقروء كاملًا (906/906 سطور) من موقع الناشر — البنية الثلاثية الجزء I ‏1–14 / الجزء II ‏15–33 / الجزء III ‏34–46 تطابق تمامًا مقاطع النموذج الحي A ‏1–14 / B ‏15–26 / B′ ‏27–33 / A′ ‏34–46، مع الروابط النصية بين الأجزاء الموثقة في المقال (تكرار مفردات الكبرى 20/34، طغى 17/37، يسعى/سعى 22/35، أرى/يرى 20/36؛ والتأطير الجدلي لبداية السورة وخاتمتها؛ والدفاع عن الآية 33 كجزء أصيل ضد دعوى الإدراج عند نويفيرت)؛ والمقال يؤطر البنية بوصفها وحدة ثلاثية، لا مرآة صريحة — وتسمية المرآة تبقى قراءة Heavenly Order؛ والشاهد الثاني (الحارثي 2019) لم يُقرأ بعد؛ والمخطط يبقى مسودة. و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط.
```

## 120-naziat-btn-html — butir 120, model `naziat`, field button (html)

OLD:
```
data-i18n="btnNaziat">An-Nazi'at (79) — cermin, tanpa poros (DRAF)</button>
```

NEW:
```
data-i18n="btnNaziat">An-Nazi'at (79) — cermin, tanpa poros (TERVALIDASI atribusi; skema tetap DRAF)</button>
```

## 120-naziat-btn-id — butir 120, model `naziat`, field button (id)

OLD:
```
btnNaziat: "An-Nazi'at (79) — cermin, tanpa poros (DRAF)"
```

NEW:
```
btnNaziat: "An-Nazi'at (79) — cermin, tanpa poros (TERVALIDASI atribusi; skema tetap DRAF)"
```

## 120-naziat-btn-en — butir 120, model `naziat`, field button (en)

OLD:
```
btnNaziat: "An-Nazi'at (79) — mirror, no pivot (DRAFT)"
```

NEW:
```
btnNaziat: "An-Nazi'at (79) — mirror, no pivot (VALIDATED attribution; scheme stays DRAFT)"
```

## 120-naziat-btn-ar — butir 120, model `naziat`, field button (ar)

OLD:
```
btnNaziat: "النازعات (79) — مرآة، بلا محور (مسودة)"
```

NEW:
```
btnNaziat: "النازعات (79) — مرآة، بلا محور (موثّقة النسبة؛ المخطط يبقى مسودة)"
```

## 120-naziat-modelnames — butir 120, model `naziat`, field MODEL_NAMES (MODEL_NAMES)

OLD:
```
naziat:"An-Nazi'at (79) — cermin Heavenly Order (DRAF)"
```

NEW:
```
naziat:"An-Nazi'at (79) — cermin Heavenly Order (TERVALIDASI atribusi)"
```

## 123-ikhlasCuypers-insert — butir 123, model `ikhlasCuypers`, field RING_MODELS (RING_MODELS)

OLD:
```
egel cincin; juga bingkai Marasid Suyuti.",
              "en": "Mirror of A: the closing word aḥad — 'one' of many lesser beings. The rhyme aḥad↔aḥad seals the ring; also the Marasid frame of al-Suyuti.",
              "ar": "مرآة A: كلمة الختام أحد — «واحد» من كثير من المخلوقات الأدنى. وقافية أحد↔أحد تختم الحلقة؛ وهي أيضًا إطار مراصد المطالع للسيوطي."
            }
          }
        ]
      },
      falaq: {
```

NEW:
```
egel cincin; juga bingkai Marasid Suyuti.",
              "en": "Mirror of A: the closing word aḥad — 'one' of many lesser beings. The rhyme aḥad↔aḥad seals the ring; also the Marasid frame of al-Suyuti.",
              "ar": "مرآة A: كلمة الختام أحد — «واحد» من كثير من المخلوقات الأدنى. وقافية أحد↔أحد تختم الحلقة؛ وهي أيضًا إطار مراصد المطالع للسيوطي."
            }
          }
        ]
      },
      ikhlasCuypers: {
        "mapStatus": "draft",
        "pivotIndex": -1,
        "title": {
            "id": "Struktur PARALEL — Al-Ikhlas (QS 112), Cuypers 2004: dua segmen bimember paralel sinonimik yang antithetis (1–2 // 3–4), BUKAN cincin (DRAF)",
            "en": "PARALLEL structure — Al-Ikhlas (QS 112), Cuypers 2004: two synonymous bimember parallel segments, antithetical to each other (1–2 // 3–4), NOT a ring (DRAFT)",
            "ar": "بنية متوازية — الإخلاص (112)، كويبرس 2004: مقطعان ثنائيا الأعضاء متوازيان مترادفان متضادان (1–2 // 3–4)، ليست حلقة (مسودة)"
          },
        "source": {
            "id": "Michel Cuypers, « Une lecture rhétorique et intertextuelle de la sourate al-Ikhlāṣ », MIDEO 25–26 (2004), hlm. 141–175, §2 « La rhétorique interne de la sourate al-Ikhlāṣ », dibaca penuh (2186/2186 baris) dari salinan gratis almuslih.org (https://almuslih.org/wp-content/uploads/2024/10/Cuypers-M-Une-lecture-rhetorique-et-intertextuelle-.pdf). Catatan provenance: salinan dihosting situs pihak ketiga, bukan situs penerbit (Peeters/IDEO) atau unggahan penulis yang terverifikasi; status hak ciptanya tidak dapat dipastikan — ILL butir 11 tetap berlaku untuk salinan terverifikasi penerbit. Model DRAF (putusan baru yang diajukan).",
            "en": "Michel Cuypers, 'Une lecture rhétorique et intertextuelle de la sourate al-Ikhlāṣ', MIDEO 25–26 (2004), pp. 141–175, §2 'La rhétorique interne de la sourate al-Ikhlāṣ', read in full (2186/2186 lines) from the free copy on almuslih.org (https://almuslih.org/wp-content/uploads/2024/10/Cuypers-M-Une-lecture-rhetorique-et-intertextuelle-.pdf). Provenance note: the copy is hosted by a third-party site, not the publisher (Peeters/IDEO) or a verified author upload; its copyright status cannot be confirmed — ILL item 11 still stands for a publisher-verified copy. DRAFT model (new decision proposed).",
            "ar": "ميشيل كويبرس، «قراءة بلاغية وتناصّية لسورة الإخلاص»، MIDEO ‏25–26 (2004)، ص 141–175، §2 «البلاغة الداخلية لسورة الإخلاص»، مقروء كاملًا (2186/2186 سطرًا) من نسخة مجانية على almuslih.org (‏https://almuslih.org/wp-content/uploads/2024/10/Cuypers-M-Une-lecture-rhetorique-et-intertextuelle-.pdf‏). ملاحظة المصدر: النسخة مستضافة على موقع طرف ثالث، لا موقع الناشر (Peeters/IDEO) ولا رفع موثّق للمؤلف؛ ولا يمكن التأكد من وضع حقوق نشرها — ويبقى بند الإعارة بين المكتبات 11 ساريًا لنسخة موثّقة من الناشر. نموذج مسودة (قرار جديد مقترح)."
          },
        "modelNote": {
            "id": "MODEL PARALEL QS 112 (Cuypers 2004) — DRAF. Dua segmen bimember paralel sinonimik yang antithetis: segmen pertama (1–2) berkata secara POSITIF apa Allah itu — Allah (diulang di kedua anggota) adalah Esa dan al-ṣamad; segmen kedua (3–4) berkata secara NEGATIF apa yang bukan Allah — bukan pemberi anak, bukan yang diperanakkan, bukan tandingan siapa pun. BUKAN cincin: Cuypers secara eksplisit menolak pembacaan kiasme ('nous ne la retiendrons pas') dan menilai hipotesis kiasmenya sendiri 'peu sûre, à la fois sémantiquement, et rhétoriquement'. CATATAN KEJUJURAN: (1) Korespondensi yang dinyatakan eksplisit oleh Cuypers adalah anggota ekstrem 1↔4 (keduanya berakhiran aḥad; keduanya memakai pronomina orang ketiga huwa/la-hu dengan Allah sebagai rujukan) — 'bouclent à merveille l'ensemble des quatre membres' — serta paralelisme sinonimik di dalam tiap distikh (1//2 dan 3//4); pemasangan posisional A↔A′ (1↔3) / B↔B′ (2↔4) adalah figur paralelisme antithetis itu sendiri, bukan pasangan yang dirinci satu per satu oleh Cuypers (preseden pencatatan: model 'nas'). (2) Makna al-ṣamad menurut Cuypers dekat/melengkapi 'Un' (kebanyakan penerjemah: 'l'Éternel'); usulannya 'le Rocher' (Batu Karang) adalah tesisnya sendiri dan TIDAK diadopsi lab — terjemahan ID segmen mengikuti Kemenag. (3) Rima tunggal -ad mengharmoniskan keempat anggota. (4) Model ini tidak menggantikan model cincin 'ikhlas' (Varian 2, poros 3a) dan 'ikhlasHO' (Varian 1, pasangan pusat 3a↔3b) — keduanya tetap DRAF (§9A 108–109). (5) Lapisan antar-surah dalam artikel yang sama — pasangan 111//112 (paronomasia masad↔ṣamad), sekuensi 105–112, kaitan 112↔113–114 — bukan bagian model intra-surah ini. (6) Salinan artikel dari almuslih.org (pihak ketiga, provenance tidak terverifikasi); ILL butir 11 tetap berlaku. (7) Terjemahan AR model ini (judul, sumber, catatan, tema) adalah draf tim, belum ditinjau penutur asli.",
            "en": "PARALLEL MODEL of QS 112 (Cuypers 2004) — DRAFT. Two synonymous bimember parallel segments, antithetical to each other: the first segment (1–2) says in the POSITIVE what God is — Allah (repeated in both members) is One and al-ṣamad; the second segment (3–4) says in the NEGATIVE what God is not — neither begetter, nor begotten, nor equal of anyone. NOT a ring: Cuypers explicitly rejects the chiastic reading ('nous ne la retiendrons pas') and judges his own earlier chiasm hypothesis 'peu sûre, à la fois sémantiquement, et rhétoriquement'. HONESTY NOTES: (1) The correspondences Cuypers states explicitly are the extreme members 1↔4 (both ending in aḥad; both using the third-person pronoun huwa/la-hu with God as referent) — 'bouclent à merveille l'ensemble des quatre membres' — and the synonymous parallelism inside each distich (1//2 and 3//4); the positional pairing A↔A′ (1↔3) / B↔B′ (2↔4) is the antithetical parallelism figure itself, not pairings spelled out one by one by Cuypers (precedent: the 'nas' model). (2) For Cuypers the sense of al-ṣamad is close/complementary to 'One' (most translators: 'the Eternal'); his proposal 'le Rocher' (the Rock) is his own thesis and is NOT adopted by the lab — the Indonesian segment rendering follows Kemenag. (3) The single -ad rhyme harmonises the four members. (4) This model does not replace the ring models 'ikhlas' (Variant 2, pivot 3a) and 'ikhlasHO' (Variant 1, centre pair 3a↔3b) — both stay DRAFT (§9A 108–109). (5) The inter-surah layers in the same article — the 111//112 pair (masad↔ṣamad paronomasia), the 105–112 sequence, the 112↔113–114 link — are not part of this intra-surah model. (6) Article copy from almuslih.org (third party, unverified provenance); ILL item 11 still stands. (7) The Arabic rendering of this model (title, source, note, themes) is a team draft, not yet reviewed by a native speaker.",
            "ar": "نموذج متوازٍ لسورة 112 (كويبرس 2004) — مسودة. مقطعان ثنائيا الأعضاء متوازيان مترادفان متضادان: المقطع الأول (1–2) يقول إيجابًا ما الله عليه — الله (مكرر في العضوين) أحد والصمد؛ والمقطع الثاني (3–4) يقول سلبًا ما ليس الله عليه — لا والد ولا مولود ولا كفؤ لأحد. وليست حلقة: كويبرس يرفض صراحة القراءة التقابلية («nous ne la retiendrons pas») ويحكم على فرضيته التقابلية السابقة بأنها «peu sûre» دلاليًا وبلاغيًا. وملاحظات الصدق: (1) المقابلات التي يذكرها كويبرس صراحة هي العضوان الطرفان 1↔4 (كلاهما ينتهي بـ«أحد»؛ وكلاهما يستعمل ضمير الغائب هو/له والمرجع الله) — «bouclent à merveille l'ensemble des quatre membres» — والتوازي الترادفي داخل كل بيت (1//2 و3//4)؛ أما المقابلة الموضعية A↔A′ ‏(1↔3) / B↔B′ ‏(2↔4) فهي صورة التوازي المتضاد نفسها، لا مقابلات فصّلها كويبرس واحدًا واحدًا (سابقة التدوين: نموذج «الناس»). (2) معنى الصمد عند كويبرس قريب/مكمّل لـ«أحد» (وأغلب المترجمين: «الأزلي»)؛ واقتراحه «الصخرة» أطروحته الخاصة ولا يتبناه المختبر — والترجمة الإندونيسية للمقاطع تتبع Kemenag. (3) القافية الوحيدة -ad تنسّق الأعضاء الأربعة. (4) هذا النموذج لا يحل محل نموذجي الحلقة «ikhlas» (الصيغة 2، المحور 3أ) و«ikhlasHO» (الصيغة 1، زوج المركز 3أ↔3ب) — وكلاهما يبقى مسودة (§9A ‏108–109). (5) طبقات ما بين السور في المقال نفسه — زوج 111//112 (جناس مسد↔صمد)، وتسلسل 105–112، وصلة 112↔113–114 — ليست جزءًا من هذا النموذج داخل السورة. (6) نسخة المقال من almuslih.org (طرف ثالث، مصدر غير موثّق)؛ ويبقى بند الإعارة 11 ساريًا. (7) الترجمة العربية لهذا النموذج (العنوان والمصدر والملاحظة والموضوعات) مسودة الفريق، ولم يراجعها متحدث أصلي بعد."
          },
        "segments": [
          {
            "pair": "A",
            "lab": "A",
            "ref": "112:1",
            "mirror": 2,
            "theme": {
                "id": "Segmen pertama, anggota 1: Allah Maha Esa — aḥad",
                "en": "First segment, member 1: Allah is Uniquely One — aḥad",
                "ar": "المقطع الأول، العضو 1: الله أحد متفرد"
              },
            "ar": "قُلْ هُوَ ٱللَّهُ أَحَدٌ",
            "trans": {
                "id": "'Katakanlah: Dialah Allah, Yang Maha Esa' (112:1).",
                "en": "'Say: He is Allah, [who is] One' (112:1).",
                "ar": ""
              },
            "note": {
                "id": "Anggota ekstrem pertama; berbingkai dengan ay. 4 (aḥad…aḥad; huwa/la-hu) — 'bouclent à merveille l'ensemble des quatre membres' (Cuypers). Di dalam segmen 1–2, anggota ini paralel sinonimik dengan ay. 2.",
                "en": "First extreme member; framed with v. 4 (aḥad…aḥad; huwa/la-hu) — 'bouclent à merveille l'ensemble des quatre membres' (Cuypers). Inside segment 1–2, this member is synonymously parallel with v. 2.",
                "ar": "العضو الطرف الأول؛ يُؤطَّر مع الآية 4 (أحد…أحد؛ هو/له) — «bouclent à merveille l'ensemble des quatre membres» (كويبرس). وداخل المقطع 1–2، هذا العضو متوازٍ ترادفيًا مع الآية 2."
              }
          },
          {
            "pair": "B",
            "lab": "B",
            "ref": "112:2",
            "mirror": 3,
            "theme": {
                "id": "Segmen pertama, anggota 2: Allah tempat bergantung — al-ṣamad",
                "en": "First segment, member 2: Allah, the One upon whom all depend — al-ṣamad",
                "ar": "المقطع الأول، العضو 2: الله الصمد الذي يُقصد في الحوائج"
              },
            "ar": "ٱللَّهُ ٱلصَّمَدُ",
            "trans": {
                "id": "'Allah adalah Tuhan yang bergantung kepada-Nya segala sesuatu' (112:2).",
                "en": "'Allah, the Eternal Refuge' (112:2).",
                "ar": ""
              },
            "note": {
                "id": "Paralel sinonimik dengan ay. 1: Allah (diulang di kedua anggota) adalah Esa dan al-ṣamad; makna ṣamad menurut Cuypers dekat/melengkapi 'Un' (kebanyakan penerjemah: 'l'Éternel'); usulan 'le Rocher' adalah tesis Cuypers sendiri dan tidak diadopsi lab.",
                "en": "Synonymously parallel with v. 1: Allah (repeated in both members) is One and al-ṣamad; for Cuypers the sense of ṣamad is close/complementary to 'One' (most translators: 'the Eternal'); the 'le Rocher' proposal is Cuypers' own thesis and is not adopted by the lab.",
                "ar": "متوازٍ ترادفيًا مع الآية 1: الله (مكرر في العضوين) أحد والصمد؛ ومعنى الصمد عند كويبرس قريب/مكمّل لـ«أحد» (وأغلب المترجمين: «الأزلي»)؛ واقتراح «الصخرة» أطروحة كويبرس الخاصة ولا يتبناها المختبر."
              }
          },
          {
            "pair": "A",
            "lab": "A′",
            "ref": "112:3",
            "mirror": 0,
            "theme": {
                "id": "Segmen kedua, anggota 1: tidak beranak dan tidak diperanakkan",
                "en": "Second segment, member 1: He neither begets nor is begotten",
                "ar": "المقطع الثاني، العضو 1: لم يلد ولم يولد"
              },
            "ar": "لَمْ يَلِدْ وَلَمْ يُولَدْ",
            "trans": {
                "id": "'Dia tidak beranak dan tidak pula diperanakkan' (112:3). [DRAF — dicek ke Kemenag 2019 daring; 'tiada' draf tim dikoreksi ke 'tidak'; cek cetakan masih menunggu.]",
                "en": "'He neither begets nor is born' (112:3). [DRAFT — checked against Saheeh; final print check pending.]",
                "ar": ""
              },
            "note": {
                "id": "Segmen kedua berkata secara negatif apa yang bukan Allah: bukan pemberi anak (bapa), bukan yang diperanakkan (anak). Paralel sinonimik dengan ay. 4 di dalam segmen 3–4; berpasangan posisional (antithetis) dengan ay. 1.",
                "en": "The second segment says in the negative what God is not: neither begetter (father) nor begotten (son). Synonymously parallel with v. 4 inside segment 3–4; positionally (antithetically) paired with v. 1.",
                "ar": "المقطع الثاني يقول سلبًا ما ليس الله عليه: لا والد (أب) ولا مولود (ابن). متوازٍ ترادفيًا مع الآية 4 داخل المقطع 3–4؛ ومقترن موضعيًا (تضاديًا) مع الآية 1."
              }
          },
          {
            "pair": "B",
            "lab": "B′",
            "ref": "112:4",
            "mirror": 1,
            "theme": {
                "id": "Segmen kedua, anggota 2: tidak ada yang setara — kufuwan aḥad",
                "en": "Second segment, member 2: none equal to Him — kufuwan aḥad",
                "ar": "المقطع الثاني، العضو 2: لا كفؤ له — أحد"
              },
            "ar": "وَلَمْ يَكُن لَّهُۥ كُفُوًا أَحَدٌۢ",
            "trans": {
                "id": "'Dan tidak ada sesuatu pun yang setara dengan Dia' (112:4). [DRAF — dicek ke Kemenag 2019 daring; 'seorang pun' draf tim dikoreksi ke 'sesuatu pun'; cek cetakan masih menunggu.]",
                "en": "'Nor is there to Him any equivalent' (112:4). [DRAFT — checked against Saheeh; final print check pending.]",
                "ar": ""
              },
            "note": {
                "id": "Penutup negatif: bukan tandingan siapa pun. Anggota ekstrem kedua yang membingkai keseluruhan bersama ay. 1 (aḥad…aḥad; huwa/la-hu). Berpasangan posisional (antithetis) dengan ay. 2.",
                "en": "Negative close: equal of no one. Second extreme member, framing the whole together with v. 1 (aḥad…aḥad; huwa/la-hu). Positionally (antithetically) paired with v. 2.",
                "ar": "خاتمة سلبية: لا كفؤ لأحد. العضو الطرف الثاني، يؤطر الكل مع الآية 1 (أحد…أحد؛ هو/له). ومقترن موضعيًا (تضاديًا) مع الآية 2."
              }
          }
        ]
      },
      falaq: {
```

## 123-ikhlasCuypers-btn-html — butir 123, model `ikhlasCuypers`, field button (html)

OLD:
```
data-i18n="btnIkhlasHO">Al-Ikhlas (112) — Varian 1 (Heavenly Order) — DRAF</button>
```

NEW:
```
data-i18n="btnIkhlasHO">Al-Ikhlas (112) — Varian 1 (Heavenly Order) — DRAF</button>
          <button type="button" data-model="ikhlasCuypers" aria-pressed="false" data-i18n="btnIkhlasCuypers">Al-Ikhlas (112) — Varian Cuypers 2004, paralel 1–2 // 3–4, BUKAN cincin (DRAF)</button>
```

## 123-ikhlasCuypers-btn-id — butir 123, model `ikhlasCuypers`, field button (i18n-id)

OLD:
```
btnIkhlasHO: "Al-Ikhlas (112) — Varian 1 (Heavenly Order) — DRAF"
```

NEW:
```
btnIkhlasHO: "Al-Ikhlas (112) — Varian 1 (Heavenly Order) — DRAF", btnIkhlasCuypers: "Al-Ikhlas (112) — Varian Cuypers 2004, paralel 1–2 // 3–4, BUKAN cincin (DRAF)"
```

## 123-ikhlasCuypers-btn-en — butir 123, model `ikhlasCuypers`, field button (i18n-en)

OLD:
```
btnIkhlasHO: "Al-Ikhlas (112) — Variant 1 (Heavenly Order) — DRAFT"
```

NEW:
```
btnIkhlasHO: "Al-Ikhlas (112) — Variant 1 (Heavenly Order) — DRAFT", btnIkhlasCuypers: "Al-Ikhlas (112) — Cuypers 2004 variant, parallel 1–2 // 3–4, NOT a ring (DRAFT)"
```

## 123-ikhlasCuypers-btn-ar — butir 123, model `ikhlasCuypers`, field button (i18n-ar)

OLD:
```
btnIkhlasHO: "الإخلاص (112) — الصيغة 1 (Heavenly Order) — مسودة"
```

NEW:
```
btnIkhlasHO: "الإخلاص (112) — الصيغة 1 (Heavenly Order) — مسودة", btnIkhlasCuypers: "الإخلاص (112) — صيغة كويبرس 2004، متوازية 1–2 // 3–4، ليست حلقة (مسودة)"
```

## 123-ikhlasCuypers-modelnames — butir 123, model `ikhlasCuypers`, field MODEL_NAMES (MODEL_NAMES)

OLD:
```
ikhlasHO:"Al-Ikhlas (112) — Varian 1 (Heavenly Order) (DRAF)"
```

NEW:
```
ikhlasHO:"Al-Ikhlas (112) — Varian 1 (Heavenly Order) (DRAF)", ikhlasCuypers:"Al-Ikhlas (112) — varian Cuypers 2004, paralel 1–2 // 3–4 (DRAF)"
```

## 118-stat1-html — butir 118, model `stat1`, field stat1 (html)

OLD:
```
<span data-i18n="stat1">model cincin — terbaru (2026-12-01): atribusi QS 92 Al-Layl naik ke TERVALIDASI (skema tetap DRAF) — Cuypers, Annales islamologiques 34 (2000), dibaca penuh di IFAO — beserta putusan 79–84: catatan bobot saksi QS 68 ditambahkan (79; tepi pusat tetap DISPUTED, 80), atribusi QS 96 Al-'Alaq (Cuypers) naik ke TERVALIDASI, skema tetap DRAF (81), 6 ringkasan parsial QS 69/74 ditangguhkan (83), bacaan mayoritas butir 16 dipertahankan (84) — keputusan pengguna 2026-12-01 (§9A butir 79–84).
```

NEW:
```
<span data-i18n="stat1">model cincin — terbaru (2026-12-01): validasi otomatis gelombang 2, putusan 117–127 — 1 atribusi naik ke TERVALIDASI (skema tetap DRAF; naziat QS 79), 1 model baru masuk sebagai DRAF (ikhlasCuypers QS 112), 2 penyeragaman lencana (qiyamahSRA QS 75, maryamGokkir QS 19), 5 model TAHAN DRAF (naba QS 78, abasa QS 80, dukhan QS 44, muzzammil QS 73, maun QS 107), 2 perbaikan catatan (stat1, ekor modelNote muddaththirCuypers); hijau 50 → 53, DRAF 65 → 63, hero 117 → 118 model — keputusan pengguna 2026-12-01 (§9A butir 117–127). Sebelumnya: model cincin — terbaru (2026-12-01): validasi otomatis gelombang 1, putusan 85–116 — 20 atribusi naik ke TERVALIDASI (skema tetap DRAF), 10 model TAHAN DRAF, 2 penyeragaman lencana (muddaththirCuypers, buruj); hijau 28 → 50, DRAF 87 → 65, hero tetap 117 model — keputusan pengguna 2026-12-01 (§9A butir 85–116). Sebelumnya: model cincin — terbaru (2026-12-01): atribusi QS 92 Al-Layl naik ke TERVALIDASI (skema tetap DRAF) — Cuypers, Annales islamologiques 34 (2000), dibaca penuh di IFAO — beserta putusan 79–84: catatan bobot saksi QS 68 ditambahkan (79; tepi pusat tetap DISPUTED, 80), atribusi QS 96 Al-'Alaq (Cuypers) naik ke TERVALIDASI, skema tetap DRAF (81), 6 ringkasan parsial QS 69/74 ditangguhkan (83), bacaan mayoritas butir 16 dipertahankan (84) — keputusan pengguna 2026-12-01 (§9A butir 79–84).
```

## 118-stat1-id — butir 118, model `stat1`, field stat1 (i18n-id)

OLD:
```
stat1: "model cincin — terbaru (2026-12-01): atribusi QS 92 Al-Layl naik ke TERVALIDASI (skema tetap DRAF) — Cuypers, Annales islamologiques 34 (2000), dibaca penuh di IFAO — beserta putusan 79–84: catatan bobot saksi QS 68 ditambahkan (79; tepi pusat tetap DISPUTED, 80), atribusi QS 96 Al-'Alaq (Cuypers) naik ke TERVALIDASI, skema tetap DRAF (81), 6 ringkasan parsial QS 69/74 ditangguhkan (83), bacaan mayoritas butir 16 dipertahankan (84) — keputusan pengguna 2026-12-01 (§9A butir 79–84).
```

NEW:
```
stat1: "model cincin — terbaru (2026-12-01): validasi otomatis gelombang 2, putusan 117–127 — 1 atribusi naik ke TERVALIDASI (skema tetap DRAF; naziat QS 79), 1 model baru masuk sebagai DRAF (ikhlasCuypers QS 112), 2 penyeragaman lencana (qiyamahSRA QS 75, maryamGokkir QS 19), 5 model TAHAN DRAF (naba QS 78, abasa QS 80, dukhan QS 44, muzzammil QS 73, maun QS 107), 2 perbaikan catatan (stat1, ekor modelNote muddaththirCuypers); hijau 50 → 53, DRAF 65 → 63, hero 117 → 118 model — keputusan pengguna 2026-12-01 (§9A butir 117–127). Sebelumnya: model cincin — terbaru (2026-12-01): validasi otomatis gelombang 1, putusan 85–116 — 20 atribusi naik ke TERVALIDASI (skema tetap DRAF), 10 model TAHAN DRAF, 2 penyeragaman lencana (muddaththirCuypers, buruj); hijau 28 → 50, DRAF 87 → 65, hero tetap 117 model — keputusan pengguna 2026-12-01 (§9A butir 85–116). Sebelumnya: model cincin — terbaru (2026-12-01): atribusi QS 92 Al-Layl naik ke TERVALIDASI (skema tetap DRAF) — Cuypers, Annales islamologiques 34 (2000), dibaca penuh di IFAO — beserta putusan 79–84: catatan bobot saksi QS 68 ditambahkan (79; tepi pusat tetap DISPUTED, 80), atribusi QS 96 Al-'Alaq (Cuypers) naik ke TERVALIDASI, skema tetap DRAF (81), 6 ringkasan parsial QS 69/74 ditangguhkan (83), bacaan mayoritas butir 16 dipertahankan (84) — keputusan pengguna 2026-12-01 (§9A butir 79–84).
```

## 118-stat1-en — butir 118, model `stat1`, field stat1 (i18n-en)

OLD:
```
stat1: "ring models — newest (2026-12-01): the attribution of QS 92 Al-Layl raised to VALIDATED (scheme remains DRAFT) — Cuypers, Annales islamologiques 34 (2000), read in full at IFAO — together with decisions 79–84: the QS 68 witness-weight note added (79; centre edges remain DISPUTED, 80), the attribution of QS 96 Al-'Alaq (Cuypers) raised to VALIDATED, scheme remains DRAFT (81), the 6 partial QS 69/74 summaries deferred (83), the majority reading of item 16 retained (84) — user decisions 2026-12-01 (§9A items 79–84).
```

NEW:
```
stat1: "ring models — newest (2026-12-01): automatic validation wave 2, decisions 117–127 — 1 attribution raised to VALIDATED (scheme remains DRAFT; naziat QS 79), 1 new model entered as DRAFT (ikhlasCuypers QS 112), 2 badge harmonisations (qiyamahSRA QS 75, maryamGokkir QS 19), 5 models HELD as DRAFT (naba QS 78, abasa QS 80, dukhan QS 44, muzzammil QS 73, maun QS 107), 2 note fixes (stat1, muddaththirCuypers modelNote tail); green 50 → 53, DRAFT 65 → 63, hero 117 → 118 models — user decisions 2026-12-01 (§9A items 117–127). Previously: ring models — newest (2026-12-01): automatic validation wave 1, decisions 85–116 — 20 attributions raised to VALIDATED (schemes remain DRAFT), 10 models HELD as DRAFT, 2 badge harmonisations (muddaththirCuypers, buruj); green 28 → 50, DRAFT 87 → 65, hero still 117 models — user decisions 2026-12-01 (§9A items 85–116). Previously: ring models — newest (2026-12-01): the attribution of QS 92 Al-Layl raised to VALIDATED (scheme remains DRAFT) — Cuypers, Annales islamologiques 34 (2000), read in full at IFAO — together with decisions 79–84: the QS 68 witness-weight note added (79; centre edges remain DISPUTED, 80), the attribution of QS 96 Al-'Alaq (Cuypers) raised to VALIDATED, scheme remains DRAFT (81), the 6 partial QS 69/74 summaries deferred (83), the majority reading of item 16 retained (84) — user decisions 2026-12-01 (§9A items 79–84).
```

## 118-stat1-ar — butir 118, model `stat1`, field stat1 (i18n-ar)

OLD:
```
stat1: "نموذجًا حلقيًا — الأحدث (2026-12-01): رُفعت نسبة سورة 92 الليل إلى موثّقة (يبقى المخطط مسودة) — كويبرس، Annales islamologiques 34 (2000)، قُرئ كاملًا في IFAO — مع القرارات 79–84: أُضيفت ملاحظة وزن الشواهد لسورة 68 (79؛ وتبقى حواف المركز متنازعًا عليها، 80)، ورُفعت نسبة سورة 96 العلق (كويبرس) إلى موثّقة مع بقاء المخطط مسودة (81)، وأُجّلت الملخّصات الجزئية الستة لسورتي 69/74 (83)، وأُبقيت قراءة الأغلبية للبند 16 (84) — قرار المستخدم 2026-12-01 (§9A البنود 79–84).
```

NEW:
```
stat1: "نموذجًا حلقيًا — الأحدث (2026-12-01): موجة التحقق الآلي الثانية، القرارات 117–127 — رُفعت نسبة واحدة إلى موثّقة (يبقى المخطط مسودة؛ naziat سورة 79)، ودخل نموذج جديد مسودة (ikhlasCuypers سورة 112)، ووُحّدت شارتا نموذجين (qiyamahSRA سورة 75، maryamGokkir سورة 19)، وأُبقي 5 نماذج مسودة (naba سورة 78، abasa سورة 80، dukhan سورة 44، muzzammil سورة 73، maun سورة 107)، وصُحّحت ملاحظتان (stat1، وذيل modelNote في muddaththirCuypers)؛ والأخضر 50 ← 53، والمسودة 65 ← 63، والبطل 117 ← 118 نموذجًا — قرار المستخدم 2026-12-01 (§9A البنود 117–127). وقبل ذلك: نموذجًا حلقيًا — الأحدث (2026-12-01): موجة التحقق الآلي الأولى، القرارات 85–116 — رُفعت 20 نسبةً إلى موثّقة (تبقى المخططات مسودة)، وأُبقي 10 نماذج مسودة، ووُحّدت شارتا نموذجين (muddaththirCuypers، buruj)؛ والأخضر 28 ← 50، والمسودة 87 ← 65، والبطل ما زال 117 نموذجًا — قرار المستخدم 2026-12-01 (§9A البنود 85–116). وقبل ذلك: نموذجًا حلقيًا — الأحدث (2026-12-01): رُفعت نسبة سورة 92 الليل إلى موثّقة (يبقى المخطط مسودة) — كويبرس، Annales islamologiques 34 (2000)، قُرئ كاملًا في IFAO — مع القرارات 79–84: أُضيفت ملاحظة وزن الشواهد لسورة 68 (79؛ وتبقى حواف المركز متنازعًا عليها، 80)، ورُفعت نسبة سورة 96 العلق (كويبرس) إلى موثّقة مع بقاء المخطط مسودة (81)، وأُجّلت الملخّصات الجزئية الستة لسورتي 69/74 (83)، وأُبقيت قراءة الأغلبية للبند 16 (84) — قرار المستخدم 2026-12-01 (§9A البنود 79–84).
```

## 118-hero-num — butir 118, model `hero`, field count (hero-num)

OLD:
```
<b>117</b>
```

NEW:
```
<b>118</b>
```

## 118-hero-mmSub-html — butir 118, model `hero`, field count (hero-mmSub-html)

OLD:
```
data-i18n="mmSub">Seluruh halaman dalam satu gambar: tujuh lapisan munasabah (Bagian 3) dan 117 model cincin per surah (Bagian 1)
```

NEW:
```
data-i18n="mmSub">Seluruh halaman dalam satu gambar: tujuh lapisan munasabah (Bagian 3) dan 118 model cincin per surah (Bagian 1)
```

## 118-hero-mmEsub-html — butir 118, model `hero`, field count (hero-mmEsub-html)

OLD:
```
data-i18n="mmEsub">117 model di Bagian 1 — klik untuk membuka</text>
```

NEW:
```
data-i18n="mmEsub">118 model di Bagian 1 — klik untuk membuka</text>
```

## 118-hero-laySub-html — butir 118, model `hero`, field count (hero-laySub-html)

OLD:
```
data-i18n-html="laySub">Tujuh lapisan di bawah ini <b>bukan model cincin</b> dan tidak masuk hitungan 117 model di Bagian 1
```

NEW:
```
data-i18n-html="laySub">Tujuh lapisan di bawah ini <b>bukan model cincin</b> dan tidak masuk hitungan 118 model di Bagian 1
```

## 118-hero-sec4-html — butir 118, model `hero`, field count (hero-sec4-html)

OLD:
```
karena tabel itu khusus untuk 117 model cincin. Lapisan 7 (pasangan al-Biqa'i 19↔42) berstatus DRAF sebagai lapisan.</p>
```

NEW:
```
karena tabel itu khusus untuk 118 model cincin. Lapisan 7 (pasangan al-Biqa'i 19↔42) berstatus DRAF sebagai lapisan.</p>
```

## 118-hero-laySub-id — butir 118, model `hero`, field count (hero-laySub-id)

OLD:
```
laySub: "Tujuh lapisan di bawah ini <b>bukan model cincin</b> dan tidak masuk hitungan 117 model di Bagian 1
```

NEW:
```
laySub: "Tujuh lapisan di bawah ini <b>bukan model cincin</b> dan tidak masuk hitungan 118 model di Bagian 1
```

## 118-hero-sec4-id — butir 118, model `hero`, field count (hero-sec4-id)

OLD:
```
karena tabel itu khusus untuk 117 model cincin. Lapisan 7 (pasangan al-Biqa'i 19↔42) berstatus DRAF sebagai lapisan.",
```

NEW:
```
karena tabel itu khusus untuk 118 model cincin. Lapisan 7 (pasangan al-Biqa'i 19↔42) berstatus DRAF sebagai lapisan.",
```

## 118-hero-mmSub-id — butir 118, model `hero`, field count (hero-mmSub-id)

OLD:
```
mmSub: "Seluruh halaman dalam satu gambar: tujuh lapisan munasabah (Bagian 3) dan 117 model cincin per surah (Bagian 1)
```

NEW:
```
mmSub: "Seluruh halaman dalam satu gambar: tujuh lapisan munasabah (Bagian 3) dan 118 model cincin per surah (Bagian 1)
```

## 118-hero-mmEsub-id — butir 118, model `hero`, field count (hero-mmEsub-id)

OLD:
```
mmEsub: "117 model di Bagian 1 — klik untuk membuka"
```

NEW:
```
mmEsub: "118 model di Bagian 1 — klik untuk membuka"
```

## 118-hero-laySub-en — butir 118, model `hero`, field count (hero-laySub-en)

OLD:
```
laySub: "The seven layers below are <b>not ring models</b> and are not counted among the 117 models in Section 1
```

NEW:
```
laySub: "The seven layers below are <b>not ring models</b> and are not counted among the 118 models in Section 1
```

## 118-hero-sec4-en — butir 118, model `hero`, field count (hero-sec4-en)

OLD:
```
which covers only the 117 ring models. Layer 7 (al-Biqa'i's 19↔42 pair)
```

NEW:
```
which covers only the 118 ring models. Layer 7 (al-Biqa'i's 19↔42 pair)
```

## 118-hero-mmSub-en — butir 118, model `hero`, field count (hero-mmSub-en)

OLD:
```
mmSub: "The whole page in one picture: the seven munasabah layers (Section 3) and the 117 per-surah ring models (Section 1)
```

NEW:
```
mmSub: "The whole page in one picture: the seven munasabah layers (Section 3) and the 118 per-surah ring models (Section 1)
```

## 118-hero-mmEsub-en — butir 118, model `hero`, field count (hero-mmEsub-en)

OLD:
```
mmEsub: "117 models in Section 1 — click to open"
```

NEW:
```
mmEsub: "118 models in Section 1 — click to open"
```

## 118-hero-laySub-ar — butir 118, model `hero`, field count (hero-laySub-ar)

OLD:
```
laySub: "الطبقات السبع أدناه <b>ليست نماذج حلقية</b> ولا تدخل في عدّ النماذج الـ117 في القسم 1
```

NEW:
```
laySub: "الطبقات السبع أدناه <b>ليست نماذج حلقية</b> ولا تدخل في عدّ النماذج الـ118 في القسم 1
```

## 118-hero-sec4-ar — butir 118, model `hero`, field count (hero-sec4-ar)

OLD:
```
لأنه خاص بالنماذج الحلقية الـ117. والطبقة 7 (زوج البقاعي 19↔42)
```

NEW:
```
لأنه خاص بالنماذج الحلقية الـ118. والطبقة 7 (زوج البقاعي 19↔42)
```

## 118-hero-mmSub-ar — butir 118, model `hero`, field count (hero-mmSub-ar)

OLD:
```
mmSub: "الصفحة كلها في صورة واحدة: طبقات المناسبة السبع (القسم 3) والنماذج الحلقية الـ117 لكل سورة (القسم 1)
```

NEW:
```
mmSub: "الصفحة كلها في صورة واحدة: طبقات المناسبة السبع (القسم 3) والنماذج الحلقية الـ118 لكل سورة (القسم 1)
```

## 118-hero-mmEsub-ar — butir 118, model `hero`, field count (hero-mmEsub-ar)

OLD:
```
mmEsub: "117 نموذجًا في القسم 1 — انقر للفتح"
```

NEW:
```
mmEsub: "118 نموذجًا في القسم 1 — انقر للفتح"
```

## Catatan

- Arab live ikhlas 112:1-4 == Tanzil mentah (byte-exact) — dipakai untuk blok ikhlasCuypers, BUKAN bentuk NFC draf tim.
- stat1 lama: kepala QS 92/79-84 terkonfirmasi di 4 tempat (HTML + ID/EN/AR); '85–116' TIDAK ada di stat1 live — kepala gelombang 1 memang belum pernah diterapkan.
- Butir 123: Arab blok baru = byte Tanzil (dari segmen live ikhlas); ID 112:3 'tiada'->'tidak', ID 112:4 'seorang pun'->'sesuatu pun' (cek Kemenag 2019 daring); EN cocok Saheeh; butir (7) AR-draf ditambahkan ke modelNote.
