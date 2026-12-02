# Payload penerapan — §9A 90–93 (Gelombang 1 validasi otomatis, Tim B §C1–C4)

**Status: USULAN — MENUNGGU PERSETUJUAN PENGGUNA. JANGAN DITERAPKAN sebelum butir 90–93 disetujui.**

**Sifat perubahan:** atribusi SAJA (`mapStatus`, `title`, `source`, `modelNote`, tombol, `MODEL_NAMES`). Segmen, `pivotIndex`, Arab, dan `RING_FOR_SURAH` TIDAK berubah; skema tetap DRAF. Model utama `ala` (Farrin 2020, QS 87) sudah TERVALIDASI dan TIDAK disentuh. Pola: §9A 70/81/82 (lih. `payload-prototipe-alaqCuypers-2026-12-01.md`, `payload-prototipe-layl-2026-12-01.md`).

**Sumber primer (keempat model):** Michel Cuypers, “Structures rhétoriques des sourates 85 à 90”, *Annales islamologiques* 35 (2001), hlm. 27–99, IFAO (http://www.ifao.egnet.net/anisl/35/3) — dibaca penuh 7.337 baris.

## Teks usulan putusan (otoritatif, disalin dari `validasi-otomatis-gelombang1-kelompok-B.md`)

**§9A 90:** “Atribusi model `tariq` (QS 86, A 1–7 / x 8–10 / A′ 11–17) naik menjadi TERVALIDASI: tiga bagian konsentris dengan pusat 8–10 (segmen trimember aba′, 'Le jugement est placé au centre') terverifikasi dari Michel Cuypers, *Annales islamologiques* 35 (2001) §2, dibaca penuh dari situs penerbit IFAO; Cuypers secara eksplisit menolak pembagian dua bagian paralel (1–10 / 11–17); skema tetap DRAF.”

**§9A 91:** “Atribusi varian `alaCuypers` (QS 87, A 1–8 / x 9 / A′ 10–19) naik menjadi TERVALIDASI: struktur berpusat dengan ay. 9 sebagai pusat — unimember yang dibatasi istilah seakar dh-k-r di kedua ujungnya — terverifikasi dari Michel Cuypers, *Annales islamologiques* 35 (2001) §4, dibaca penuh dari situs penerbit IFAO; model utama `ala` (Farrin 2020) sudah TERVALIDASI dan tidak berubah; skema varian tetap DRAF dan modelNote mencatat hipotesis interpolasi atas ay. 7 dan ay. 16–19 sebagaimana dicatat Cuypers sendiri.”

**§9A 92:** “Atribusi model `fajr` (QS 89, A 1–5 / B 6–14 / C 15–20 / B′ 21–26 / A′ 27–30) naik menjadi TERVALIDASI: pembagian tiga bagian konsentris 1–14 / 15–20 / 21–30 dengan bagian pertama bermorceau 1–5 / 6–14 terverifikasi dari Michel Cuypers, *Annales islamologiques* 35 (2001) §7, dibaca penuh dari situs penerbit IFAO; skema tetap DRAF dan modelNote mencatat bahwa perincian B′ 21–26 / A′ 27–30 adalah perincian live yang tidak dirinci Cuypers pada titik ini.”

**§9A 93:** “Atribusi model `balad` (QS 90, A 1–11 / x 12 / A′ 13–20) naik menjadi TERVALIDASI: dua bagian yang dihubungkan anggota pusat ay. 12 ('Et qu'est-ce qui te fera connaître ce qu'est la montée?') terverifikasi dari Michel Cuypers, *Annales islamologiques* 35 (2001) §8, dibaca penuh dari situs penerbit IFAO; skema tetap DRAF.”

## Catatan hitungan live (verifikasi awal, 2026-12-01)

- Hero menampilkan **117** (`<b>117</b>`, baris 487); `117 model` muncul di Bagian 1 dan peta pikiran.
- `RING_MODELS`: **117 kunci** = 114 kunci berindentasi 6 spasi + 3 kunci berindentasi 0 spasi (`duha` baris 4664, `sharh` baris 4682, `tin` baris 4705). `MODEL_NAMES`: 117 entri.
- `pivotIndex` di wilayah `RING_MODELS`: **73 kemunculan** = 69 bernilai skalar (jumlah nilai 94) + 4 bernilai larik (`[4, 5, 6]`, `[2, 3]` ×2, `[9, 10]`). Angka 73 pada payload 81/82 adalah hitungan kemunculan, bukan jumlah nilai. Ketiganya harus tetap sesudah terap.
- Keempat model target saat ini **tanpa** `mapStatus` (blok langsung diawali `pivotIndex:`); `mapStatus: "validated"` di wilayah `RING_MODELS` saat ini 24, `validatedAttr` 4.
- `RING_FOR_SURAH`: 86→`tariq`, 87→`ala` (utama, tidak berubah), 89→`fajr`, 90→`balad` — TIDAK disentuh.
- `modelNote` keempat model sudah memuat kalimat kejujuran revisi buku Inggris 2018; kalimat itu dipertahankan, dan paragraf tambahan menegaskan kembali dalam satu kalimat (lihat operasi modelNote).
- Nilai `btn*.id` muncul 2× (tombol statis HTML + entri i18n); jangkar dibedakan dengan `</button>` (statis) dan awalan `btnX: "` (i18n), masing-masing unik 1×.

## Lokasi ekstraksi live (salinan baca-saja `~/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html`)

| Model | Blok `RING_MODELS` | Tombol statis | `btn` i18n (id/en/ar) | `MODEL_NAMES` |
|---|---|---|---|---|
| `tariq` (QS 86) | baris 4487–4489 (`title`/`source`/`modelNote`) | baris 653 | baris 1145 / 1250 / 1355 | baris 7947 |
| `alaCuypers` (QS 87) | baris 4510–4512 (`title`/`source`/`modelNote`) | baris 679 | baris 1145 / 1250 / 1355 | baris 7947 |
| `fajr` (QS 89) | baris 4533–4535 (`title`/`source`/`modelNote`) | baris 654 | baris 1145 / 1250 / 1355 | baris 7947 |
| `balad` (QS 90) | baris 4566–4568 (`title`/`source`/`modelNote`) | baris 655 | baris 1145 / 1250 / 1355 | baris 7947 |

## Operasi

Tiap operasi: jangkar lama harus tepat 1× sebelum diganti dan 0× sesudahnya; string baru tepat 1×. Semua jangkar di bawah diverifikasi 1× pada salinan live dan lolos uji cermin (lihat § Verifikasi cermin).

### Butir 90 — `tariq` (QS 86, AnIsl 35 §2)

#### Operasi 90-1 mapStatus tariq

**Jangkar (lama, unik 1×):**
```
      tariq: {
        pivotIndex: 1,
```

**Baru:**
```
      tariq: {
        mapStatus: "validated",
        pivotIndex: 1,
```

#### Operasi 90 2 title.id

**Jangkar (lama, unik 1×):**
```
Struktur konsentris — At-Tariq (QS 86), Cuypers 2001: A 1–7 / x 8–10 / A′ 11–17, pusat kuasa Allah atas 'kembalinya' manusia (DRAF)
```

**Baru:**
```
Struktur konsentris — At-Tariq (QS 86), Cuypers 2001: A 1–7 / x 8–10 / A′ 11–17, pusat kuasa Allah atas 'kembalinya' manusia (TERVALIDASI atribusi; skema tetap DRAF)
```

#### Operasi 90 3 title.en

**Jangkar (lama, unik 1×):**
```
Concentric structure — At-Tariq (QS 86), Cuypers 2001: A 1–7 / x 8–10 / A′ 11–17, centre Allah's power over man's 'return' (DRAFT)
```

**Baru:**
```
Concentric structure — At-Tariq (QS 86), Cuypers 2001: A 1–7 / x 8–10 / A′ 11–17, centre Allah's power over man's 'return' (VALIDATED attribution; scheme stays DRAFT)
```

#### Operasi 90 4 title.ar

**Jangkar (lama, unik 1×):**
```
بنية متحدة المركز — الطارق (86)، كويبرس 2001: A ‏1–7 / x ‏8–10 / A′ ‏11–17، المركز قدرة الله على «رجع» الإنسان (مسودة)
```

**Baru:**
```
بنية متحدة المركز — الطارق (86)، كويبرس 2001: A ‏1–7 / x ‏8–10 / A′ ‏11–17، المركز قدرة الله على «رجع» الإنسان (موثّقة النسبة؛ المخطط يبقى مسودة))
```

#### Operasi 90 5 source.id

**Jangkar (lama, unik 1×):**
```
Michel Cuypers, « Structures rhétoriques des sourates 85 à 90 », Annales islamologiques 35 (2001), hlm. 27–99, IFAO — §2 QS 86, teks primer PDF IFAO dibaca langsung (http://www.ifao.egnet.net/anisl/35/3); status model DRAF
```

**Baru:**
```
Michel Cuypers, « Structures rhétoriques des sourates 85 à 90 », Annales islamologiques 35 (2001), hlm. 27–99, IFAO — §2 QS 86, teks primer PDF IFAO dibaca langsung (http://www.ifao.egnet.net/anisl/35/3); status model: atribusi TERVALIDASI; skema DRAF
```

#### Operasi 90 6 source.en

**Jangkar (lama, unik 1×):**
```
Michel Cuypers, 'Structures rhétoriques des sourates 85 à 90', Annales islamologiques 35 (2001), pp. 27–99, IFAO — §2 on QS 86, the IFAO PDF primary text read directly (http://www.ifao.egnet.net/anisl/35/3); DRAFT model status
```

**Baru:**
```
Michel Cuypers, 'Structures rhétoriques des sourates 85 à 90', Annales islamologiques 35 (2001), pp. 27–99, IFAO — §2 on QS 86, the IFAO PDF primary text read directly (http://www.ifao.egnet.net/anisl/35/3); model status: attribution VALIDATED; scheme DRAFT
```

#### Operasi 90 7 source.ar

**Jangkar (lama, unik 1×):**
```
ميشيل كويبرس، «Structures rhétoriques des sourates 85 à 90»، Annales islamologiques ‏35 (2001)، ص 27–99، IFAO — الفقرة 2 عن سورة 86، والنص الأولي من ملف IFAO مقروء مباشرة (http://www.ifao.egnet.net/anisl/35/3)؛ حالة النموذج مسودة
```

**Baru:**
```
ميشيل كويبرس، «Structures rhétoriques des sourates 85 à 90»، Annales islamologiques ‏35 (2001)، ص 27–99، IFAO — الفقرة 2 عن سورة 86، والنص الأولي من ملف IFAO مقروء مباشرة (http://www.ifao.egnet.net/anisl/35/3)؛ حالة النموذج: النسبة موثّقة؛ المخطط مسودة
```

#### Operasi 90 8 modelNote.id

**Jangkar (lama, unik 1×):**
```
MASUK PROTOTIPE sebagai DRAF. Skema TERVALIDASI sebagai atribusi Cuypers (AnIsl 35, 2001, §2): konsentris 1–7 / 8–10 / 11–17; pusat 8–10 — trimember aba′: kuasa Allah atas 'kembalinya' (raj'ihi) manusia / Hari ketika rahasia diuji / manusia tanpa kekuatan maupun penolong. Akar R-J-' mengikat surah: raj'ihi (8) ↔ langit 'dhāt ar-raj'' (11) dan bumi 'dhāt aṣ-ṣad'' (12). CATATAN KEJUJURAN: skema dari artikel Prancis 2001; revisi edisi buku Inggris 2018 belum terverifikasi (teks lengkap buku tidak tersedia gratis secara legal). Peringatan Sinai (2017) tetap berlaku.
```

**Baru:**
```
MASUK PROTOTIPE sebagai DRAF — ATRIBUSI TERVALIDASI 2026-12-01 (butir 90). Skema TERVALIDASI sebagai atribusi Cuypers (AnIsl 35, 2001, §2): konsentris 1–7 / 8–10 / 11–17; pusat 8–10 — trimember aba′: kuasa Allah atas 'kembalinya' (raj'ihi) manusia / Hari ketika rahasia diuji / manusia tanpa kekuatan maupun penolong. Akar R-J-' mengikat surah: raj'ihi (8) ↔ langit 'dhāt ar-raj'' (11) dan bumi 'dhāt aṣ-ṣad'' (12). CATATAN KEJUJURAN: skema dari artikel Prancis 2001; revisi edisi buku Inggris 2018 belum terverifikasi (teks lengkap buku tidak tersedia gratis secara legal). Peringatan Sinai (2017) tetap berlaku. ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 90): AnIsl 35 (2001) §2 dibaca penuh dari situs penerbit IFAO (http://www.ifao.egnet.net/anisl/35/3; 7.337 baris); Cuypers secara eksplisit menolak pembagian dua bagian paralel (1–10 / 11–17) dan memilih tiga bagian konsentris 1–7 / 8–10 / 11–17. Revisi buku Inggris A Qur’anic Apocalypse (2018) atas artikel ini belum terverifikasi, sebagaimana sudah dicatat di atas. Skema tetap DRAF. TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema.
```

#### Operasi 90 9 modelNote.en

**Jangkar (lama, unik 1×):**
```
ENTERS THE PROTOTYPE as DRAFT. The scheme is VALIDATED as a Cuypers attribution (AnIsl 35, 2001, §2): concentric 1–7 / 8–10 / 11–17; centre 8–10 — a trimember aba′: Allah's power over man's 'return' (raj'ihi) / the Day when secrets are tested / man with no power and no helper. The root R-J-' binds the surah: raj'ihi (8) ↔ the heaven 'dhāt ar-raj'' (11) and the earth 'dhāt aṣ-ṣad'' (12). HONESTY NOTE: the scheme is from the 2001 French article; the 2018 English book edition's revisions are unverified (the book's full text is not legally available free of charge). Sinai's (2017) warning still applies.
```

**Baru:**
```
ENTERS THE PROTOTYPE as DRAFT — ATTRIBUTION VALIDATED 2026-12-01 (item 90). The scheme is VALIDATED as a Cuypers attribution (AnIsl 35, 2001, §2): concentric 1–7 / 8–10 / 11–17; centre 8–10 — a trimember aba′: Allah's power over man's 'return' (raj'ihi) / the Day when secrets are tested / man with no power and no helper. The root R-J-' binds the surah: raj'ihi (8) ↔ the heaven 'dhāt ar-raj'' (11) and the earth 'dhāt aṣ-ṣad'' (12). HONESTY NOTE: the scheme is from the 2001 French article; the 2018 English book edition's revisions are unverified (the book's full text is not legally available free of charge). Sinai's (2017) warning still applies. ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 90): AnIsl 35 (2001) §2 read in full from the publisher’s IFAO site (http://www.ifao.egnet.net/anisl/35/3; 7,337 lines); Cuypers explicitly rejects the division into two parallel parts (1–10 / 11–17) and opts for three concentric parts 1–7 / 8–10 / 11–17. The revisions of the English book A Qur’anic Apocalypse (2018) for this article are unverified, as already recorded above. The scheme stays DRAFT. VALIDATED here means attribution verified from primary evidence, not the truth of the scheme.
```

#### Operasi 90 10 modelNote.ar

**Jangkar (lama, unik 1×):**
```
يدخل النموذج مسودةً. والمخطط موثّق بوصفه نسبةً إلى كويبرس (AnIsl ‏35، 2001، §2): متحد المركز 1–7 / 8–10 / 11–17؛ ومركزه 8–10 — ثلاثي aba′: قدرة الله على «رجع» الإنسان (رجعه) / يوم تُبلى السرائر / الإنسان بلا قوة ولا ناصر. وجذر R-J-ʿ يربط السورة: رجعه (8) ↔ السماء «ذات الرجع» (11) والأرض «ذات الصدع» (12). وملاحظة صدق: المخطط من المقال الفرنسي 2001؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة (نص الكتاب الكامل غير متاح مجانًا بصورة قانونية). وتحذير سيناي (2017) سارٍ.
```

**Baru:**
```
يدخل النموذج مسودةً — والنسبة موثّقة 2026-12-01 (البند 90). والمخطط موثّق بوصفه نسبةً إلى كويبرس (AnIsl ‏35، 2001، §2): متحد المركز 1–7 / 8–10 / 11–17؛ ومركزه 8–10 — ثلاثي aba′: قدرة الله على «رجع» الإنسان (رجعه) / يوم تُبلى السرائر / الإنسان بلا قوة ولا ناصر. وجذر R-J-ʿ يربط السورة: رجعه (8) ↔ السماء «ذات الرجع» (11) والأرض «ذات الصدع» (12). وملاحظة صدق: المخطط من المقال الفرنسي 2001؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة (نص الكتاب الكامل غير متاح مجانًا بصورة قانونية). وتحذير سيناي (2017) سارٍ. رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 90): ‏AnIsl ‏35 (2001) مقروء كاملاً من موقع الناشر ‏IFAO (‏http://www.ifao.egnet.net/anisl/35/3؛ 7337 سطرًا) ؛ الفقرة 2 عن سورة 86؛ ويرفض كويبرس صراحةً تقسيم السورة إلى جزأين متوازيين (1–10 / 11–17) ويختار ثلاثة أجزاء متحدة المركز 1–7 / 8–10 / 11–17. ومراجعات كتاب A Qur’anic Apocalypse الإنجليزي (2018) لهذا المقال غير موثّقة، كما سُجّل أعلاه. والمخطط يبقى مسودة. و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط.
```

#### Operasi 90-11 button static tariq

**Jangkar (lama, unik 1×):**
```
>At-Tariq (86) — konsentris, pusat 8–10 (DRAF)</button>
```

**Baru:**
```
>At-Tariq (86) — konsentris, pusat 8–10 (TERVALIDASI atribusi; skema tetap DRAF)</button>
```

#### Operasi 90 12 btn.id btnTariq

**Jangkar (lama, unik 1×):**
```
btnTariq: "At-Tariq (86) — konsentris, pusat 8–10 (DRAF)"
```

**Baru:**
```
btnTariq: "At-Tariq (86) — konsentris, pusat 8–10 (TERVALIDASI atribusi; skema tetap DRAF)"
```

#### Operasi 90 13 btn.en btnTariq

**Jangkar (lama, unik 1×):**
```
btnTariq: "At-Tariq (86) — concentric, centre 8–10 (DRAFT)"
```

**Baru:**
```
btnTariq: "At-Tariq (86) — concentric, centre 8–10 (VALIDATED attribution; scheme stays DRAFT)"
```

#### Operasi 90 14 btn.ar btnTariq

**Jangkar (lama, unik 1×):**
```
btnTariq: "الطارق (86) — متحدة المركز، المركز 8–10 (مسودة)"
```

**Baru:**
```
btnTariq: "الطارق (86) — متحدة المركز، المركز 8–10 (موثّقة النسبة؛ المخطط يبقى مسودة))"
```

#### Operasi 90-15 MODEL_NAMES tariq

**Jangkar (lama, unik 1×):**
```
tariq:"At-Tariq (86) — Cuypers 2001 (DRAF)"
```

**Baru:**
```
tariq:"At-Tariq (86) — Cuypers 2001 (TERVALIDASI atribusi)"
```

### Butir 91 — `alaCuypers` (QS 87, AnIsl 35 §4)

#### Operasi 91-1 mapStatus alaCuypers

**Jangkar (lama, unik 1×):**
```
      alaCuypers: {
        pivotIndex: 1,
```

**Baru:**
```
      alaCuypers: {
        mapStatus: "validated",
        pivotIndex: 1,
```

#### Operasi 91 2 title.id

**Jangkar (lama, unik 1×):**
```
Struktur berpusat — Al-A'la (QS 87), varian Cuypers 2001: A 1–8 / x 9 / A′ 10–19, pusat perintah 'sampaikanlah peringatan' (DRAF — varian bersaing dengan Farrin 2020)
```

**Baru:**
```
Struktur berpusat — Al-A'la (QS 87), varian Cuypers 2001: A 1–8 / x 9 / A′ 10–19, pusat perintah 'sampaikanlah peringatan' (TERVALIDASI atribusi; skema tetap DRAF — varian bersaing dengan Farrin 2020)
```

#### Operasi 91 3 title.en

**Jangkar (lama, unik 1×):**
```
Centred structure — Al-A'la (QS 87), Cuypers 2001 variant: A 1–8 / x 9 / A′ 10–19, centre the command 'remind' (DRAFT — competing variant with Farrin 2020)
```

**Baru:**
```
Centred structure — Al-A'la (QS 87), Cuypers 2001 variant: A 1–8 / x 9 / A′ 10–19, centre the command 'remind' (VALIDATED attribution; scheme stays DRAFT — competing variant with Farrin 2020)
```

#### Operasi 91 4 title.ar

**Jangkar (lama, unik 1×):**
```
بنية متمركزة — الأعلى (87)، صيغة كويبرس 2001: A ‏1–8 / x ‏9 / A′ ‏10–19، المركز الأمر «فذكّر» (مسودة — صيغة منافسة لفارين 2020)
```

**Baru:**
```
بنية متمركزة — الأعلى (87)، صيغة كويبرس 2001: A ‏1–8 / x ‏9 / A′ ‏10–19، المركز الأمر «فذكّر» (موثّقة النسبة؛ المخطط يبقى مسودة) — صيغة منافسة لفارين 2020)
```

#### Operasi 91 5 source.id

**Jangkar (lama, unik 1×):**
```
Michel Cuypers, « Structures rhétoriques des sourates 85 à 90 », Annales islamologiques 35 (2001), hlm. 27–99, IFAO — §4 QS 87, teks primer PDF IFAO dibaca langsung (http://www.ifao.egnet.net/anisl/35/3); status varian DRAF
```

**Baru:**
```
Michel Cuypers, « Structures rhétoriques des sourates 85 à 90 », Annales islamologiques 35 (2001), hlm. 27–99, IFAO — §4 QS 87, teks primer PDF IFAO dibaca langsung (http://www.ifao.egnet.net/anisl/35/3); status varian: atribusi TERVALIDASI; skema DRAF
```

#### Operasi 91 6 source.en

**Jangkar (lama, unik 1×):**
```
Michel Cuypers, 'Structures rhétoriques des sourates 85 à 90', Annales islamologiques 35 (2001), pp. 27–99, IFAO — §4 on QS 87, the IFAO PDF primary text read directly (http://www.ifao.egnet.net/anisl/35/3); DRAFT variant status
```

**Baru:**
```
Michel Cuypers, 'Structures rhétoriques des sourates 85 à 90', Annales islamologiques 35 (2001), pp. 27–99, IFAO — §4 on QS 87, the IFAO PDF primary text read directly (http://www.ifao.egnet.net/anisl/35/3); variant status: attribution VALIDATED; scheme DRAFT
```

#### Operasi 91 7 source.ar

**Jangkar (lama, unik 1×):**
```
ميشيل كويبرس، «Structures rhétoriques des sourates 85 à 90»، Annales islamologiques ‏35 (2001)، ص 27–99، IFAO — الفقرة 4 عن سورة 87، والنص الأولي من ملف IFAO مقروء مباشرة (http://www.ifao.egnet.net/anisl/35/3)؛ حالة الصيغة مسودة
```

**Baru:**
```
ميشيل كويبرس، «Structures rhétoriques des sourates 85 à 90»، Annales islamologiques ‏35 (2001)، ص 27–99، IFAO — الفقرة 4 عن سورة 87، والنص الأولي من ملف IFAO مقروء مباشرة (http://www.ifao.egnet.net/anisl/35/3)؛ حالة الصيغة: النسبة موثّقة؛ المخطط مسودة
```

#### Operasi 91 8 modelNote.id

**Jangkar (lama, unik 1×):**
```
VARIAN BERSAING — DRAF. Skema TERVALIDASI sebagai atribusi Cuypers (AnIsl 35, 2001, §4): struktur berpusat 1–8 / 9 / 10–19 dengan pusat satu ayat, ay. 9: «Sampaikanlah peringatan, karena peringatan itu bermanfaat». Perbedaan dengan model utama Farrin 2020 (A 1–5 / B 6–8 / A′ 9–19, TERVALIDASI): Cuypers menempatkan pusat pada ay. 9 tunggal, sedangkan Farrin menempatkan pusat pada blok 6–8 — dan pemotongan bagian berbeda (di sini A 1–8; pada Farrin A 1–5 + B 6–8). Kedua skema BERSAING dan belum diputuskan mana yang dipakai; keduanya tidak digabung menjadi hibrida; varian ini tidak mengubah status model utama Farrin 2020. Cuypers mencatat ay. 16–19 sebagai tambahan belakangan namun terintegrasi; struktur berlaku dengan atau tanpa 16–19 — surah 1–15 dibingkai oleh 'nama Tuhanmu / nama Tuhannya' (1, 15). CATATAN KEJUJURAN: skema dari artikel Prancis 2001; revisi edisi buku Inggris 2018 belum terverifikasi. Peringatan Sinai (2017) tetap berlaku.
```

**Baru:**
```
VARIAN BERSAING — DRAF — ATRIBUSI TERVALIDASI 2026-12-01 (butir 91). Skema TERVALIDASI sebagai atribusi Cuypers (AnIsl 35, 2001, §4): struktur berpusat 1–8 / 9 / 10–19 dengan pusat satu ayat, ay. 9: «Sampaikanlah peringatan, karena peringatan itu bermanfaat». Perbedaan dengan model utama Farrin 2020 (A 1–5 / B 6–8 / A′ 9–19, TERVALIDASI): Cuypers menempatkan pusat pada ay. 9 tunggal, sedangkan Farrin menempatkan pusat pada blok 6–8 — dan pemotongan bagian berbeda (di sini A 1–8; pada Farrin A 1–5 + B 6–8). Kedua skema BERSAING dan belum diputuskan mana yang dipakai; keduanya tidak digabung menjadi hibrida; varian ini tidak mengubah status model utama Farrin 2020. Cuypers mencatat ay. 16–19 sebagai tambahan belakangan namun terintegrasi; struktur berlaku dengan atau tanpa 16–19 — surah 1–15 dibingkai oleh 'nama Tuhanmu / nama Tuhannya' (1, 15). CATATAN KEJUJURAN: skema dari artikel Prancis 2001; revisi edisi buku Inggris 2018 belum terverifikasi. Peringatan Sinai (2017) tetap berlaku. ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 91): AnIsl 35 (2001) §4 dibaca penuh dari situs penerbit IFAO (http://www.ifao.egnet.net/anisl/35/3; 7.337 baris); Cuypers mencatat hipotesis interpolasi atas ay. 7 dan menganggap ay. 16–19 tambahan belakangan yang terintegrasi dalam redaksi final (ay. 16–19 sudah dicatat di atas). Revisi buku Inggris A Qur’anic Apocalypse (2018) atas artikel ini belum terverifikasi, sebagaimana sudah dicatat di atas. Skema tetap DRAF. TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema.
```

#### Operasi 91 9 modelNote.en

**Jangkar (lama, unik 1×):**
```
COMPETING VARIANT — DRAFT. The scheme is VALIDATED as a Cuypers attribution (AnIsl 35, 2001, §4): a centred structure 1–8 / 9 / 10–19 with a single-verse centre, v. 9: 'Remind, for the reminder benefits'. Difference from the main Farrin 2020 model (A 1–5 / B 6–8 / A′ 9–19, VALIDATED): Cuypers places the centre on v. 9 alone, while Farrin places it on the block 6–8 — and the parts are cut differently (here A 1–8; in Farrin A 1–5 + B 6–8). The two schemes COMPETE and it has not been decided which one is used; they are not merged into a hybrid; this variant does not change the main Farrin 2020 model's status. Cuypers records vv. 16–19 as a later addition yet integrated; the structure holds with or without 16–19 — the surah 1–15 is framed by 'the name of your Lord / the name of his Lord' (1, 15). HONESTY NOTE: the scheme is from the 2001 French article; the 2018 English book edition's revisions are unverified. Sinai's (2017) warning still applies.
```

**Baru:**
```
COMPETING VARIANT — DRAFT — ATTRIBUTION VALIDATED 2026-12-01 (item 91). The scheme is VALIDATED as a Cuypers attribution (AnIsl 35, 2001, §4): a centred structure 1–8 / 9 / 10–19 with a single-verse centre, v. 9: 'Remind, for the reminder benefits'. Difference from the main Farrin 2020 model (A 1–5 / B 6–8 / A′ 9–19, VALIDATED): Cuypers places the centre on v. 9 alone, while Farrin places it on the block 6–8 — and the parts are cut differently (here A 1–8; in Farrin A 1–5 + B 6–8). The two schemes COMPETE and it has not been decided which one is used; they are not merged into a hybrid; this variant does not change the main Farrin 2020 model's status. Cuypers records vv. 16–19 as a later addition yet integrated; the structure holds with or without 16–19 — the surah 1–15 is framed by 'the name of your Lord / the name of his Lord' (1, 15). HONESTY NOTE: the scheme is from the 2001 French article; the 2018 English book edition's revisions are unverified. Sinai's (2017) warning still applies. ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 91): AnIsl 35 (2001) §4 read in full from the publisher’s IFAO site (http://www.ifao.egnet.net/anisl/35/3; 7,337 lines); Cuypers records the interpolation hypothesis for v. 7 and treats vv. 16–19 as a later addition integrated into the final redaction (vv. 16–19 are already recorded above). The revisions of the English book A Qur’anic Apocalypse (2018) for this article are unverified, as already recorded above. The scheme stays DRAFT. VALIDATED here means attribution verified from primary evidence, not the truth of the scheme.
```

#### Operasi 91 10 modelNote.ar

**Jangkar (lama, unik 1×):**
```
صيغة متنافسة — مسودة. والمخطط موثّق بوصفه نسبةً إلى كويبرس (AnIsl ‏35، 2001، §4): بنية متمركزة 1–8 / 9 / 10–19 ومركزها آية واحدة، الآية 9: «فذكّر إن نفعت الذكرى». وفرقها عن نموذج فارين 2020 الرئيس (A ‏1–5 / B ‏6–8 / A′ ‏9–19، موثّق): كويبرس يضع المركز على الآية 9 وحدها، وفارين يضعه على الكتلة 6–8 — وتقطيع الأجزاء مختلف (هنا A ‏1–8؛ وعند فارين A ‏1–5 + B ‏6–8). والمخططان متنافسان ولم يُحسم أيهما يُعتمد؛ ولا يُدمجان في هجين؛ وهذه الصيغة لا تغيّر حالة نموذج فارين 2020 الرئيس. وكويبرس يسجل الآيات 16–19 إضافةً لاحقة لكنها مندمجة؛ والبنية تصح معها أو دونها — فالسورة 1–15 مؤطرة بـ«اسم ربك / اسم ربه» (1، 15). وملاحظة صدق: المخطط من المقال الفرنسي 2001؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة. وتحذير سيناي (2017) سارٍ.
```

**Baru:**
```
صيغة متنافسة — مسودة — والنسبة موثّقة 2026-12-01 (البند 91). والمخطط موثّق بوصفه نسبةً إلى كويبرس (AnIsl ‏35، 2001، §4): بنية متمركزة 1–8 / 9 / 10–19 ومركزها آية واحدة، الآية 9: «فذكّر إن نفعت الذكرى». وفرقها عن نموذج فارين 2020 الرئيس (A ‏1–5 / B ‏6–8 / A′ ‏9–19، موثّق): كويبرس يضع المركز على الآية 9 وحدها، وفارين يضعه على الكتلة 6–8 — وتقطيع الأجزاء مختلف (هنا A ‏1–8؛ وعند فارين A ‏1–5 + B ‏6–8). والمخططان متنافسان ولم يُحسم أيهما يُعتمد؛ ولا يُدمجان في هجين؛ وهذه الصيغة لا تغيّر حالة نموذج فارين 2020 الرئيس. وكويبرس يسجل الآيات 16–19 إضافةً لاحقة لكنها مندمجة؛ والبنية تصح معها أو دونها — فالسورة 1–15 مؤطرة بـ«اسم ربك / اسم ربه» (1، 15). وملاحظة صدق: المخطط من المقال الفرنسي 2001؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة. وتحذير سيناي (2017) سارٍ. رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 91): ‏AnIsl ‏35 (2001) مقروء كاملاً من موقع الناشر ‏IFAO (‏http://www.ifao.egnet.net/anisl/35/3؛ 7337 سطرًا) ؛ الفقرة 4 عن سورة 87؛ ويسجل كويبرس فرضية إقحام الآية 7 ويعدّ الآيات 16–19 إضافةً لاحقة مندمجة في الصياغة النهائية (الآيات 16–19 مسجلة أعلاه). ومراجعات كتاب A Qur’anic Apocalypse الإنجليزي (2018) لهذا المقال غير موثّقة، كما سُجّل أعلاه. والمخطط يبقى مسودة. و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط.
```

#### Operasi 91-11 button static alaCuypers

**Jangkar (lama, unik 1×):**
```
>Al-A'la (87) — varian Cuypers, pusat ay. 9 (DRAF, bersaing dengan Farrin)</button>
```

**Baru:**
```
>Al-A'la (87) — varian Cuypers, pusat ay. 9 (TERVALIDASI atribusi; skema tetap DRAF, bersaing dengan Farrin)</button>
```

#### Operasi 91 12 btn.id btnAlaCuypers

**Jangkar (lama, unik 1×):**
```
btnAlaCuypers: "Al-A'la (87) — varian Cuypers, pusat ay. 9 (DRAF, bersaing dengan Farrin)"
```

**Baru:**
```
btnAlaCuypers: "Al-A'la (87) — varian Cuypers, pusat ay. 9 (TERVALIDASI atribusi; skema tetap DRAF, bersaing dengan Farrin)"
```

#### Operasi 91 13 btn.en btnAlaCuypers

**Jangkar (lama, unik 1×):**
```
btnAlaCuypers: "Al-A'la (87) — Cuypers variant, centre v. 9 (DRAFT, competing with Farrin)"
```

**Baru:**
```
btnAlaCuypers: "Al-A'la (87) — Cuypers variant, centre v. 9 (VALIDATED attribution; scheme stays DRAFT, competing with Farrin)"
```

#### Operasi 91 14 btn.ar btnAlaCuypers

**Jangkar (lama, unik 1×):**
```
btnAlaCuypers: "الأعلى (87) — صيغة كويبرس، المركز الآية 9 (مسودة، منافسة لفارين)"
```

**Baru:**
```
btnAlaCuypers: "الأعلى (87) — صيغة كويبرس، المركز الآية 9 (موثّقة النسبة؛ المخطط يبقى مسودة)، منافسة لفارين)"
```

#### Operasi 91-15 MODEL_NAMES alaCuypers

**Jangkar (lama, unik 1×):**
```
alaCuypers:"Al-A'la (87) — varian Cuypers 2001 (DRAF)"
```

**Baru:**
```
alaCuypers:"Al-A'la (87) — varian Cuypers 2001 (TERVALIDASI atribusi)"
```

### Butir 92 — `fajr` (QS 89, AnIsl 35 §7)

#### Operasi 92-1 mapStatus fajr

**Jangkar (lama, unik 1×):**
```
      fajr: {
        pivotIndex: 2,
```

**Baru:**
```
      fajr: {
        mapStatus: "validated",
        pivotIndex: 2,
```

#### Operasi 92 2 title.id

**Jangkar (lama, unik 1×):**
```
Struktur cermin — Al-Fajr (QS 89), Cuypers 2001: AB / C / B′A′ — pusat C 15–20, ujian manusia: dimuliakan vs disempitkan (DRAF)
```

**Baru:**
```
Struktur cermin — Al-Fajr (QS 89), Cuypers 2001: AB / C / B′A′ — pusat C 15–20, ujian manusia: dimuliakan vs disempitkan (TERVALIDASI atribusi; skema tetap DRAF)
```

#### Operasi 92 3 title.en

**Jangkar (lama, unik 1×):**
```
Mirror structure — Al-Fajr (QS 89), Cuypers 2001: AB / C / B′A′ — centre C 15–20, man's trial: honoured vs straitened (DRAFT)
```

**Baru:**
```
Mirror structure — Al-Fajr (QS 89), Cuypers 2001: AB / C / B′A′ — centre C 15–20, man's trial: honoured vs straitened (VALIDATED attribution; scheme stays DRAFT)
```

#### Operasi 92 4 title.ar

**Jangkar (lama, unik 1×):**
```
البنية المرآتية — الفجر (89)، كويبرس 2001: AB / C / B′A′ — المركز C ‏15–20، ابتلاء الإنسان: الإكرام والتضييق (مسودة)
```

**Baru:**
```
البنية المرآتية — الفجر (89)، كويبرس 2001: AB / C / B′A′ — المركز C ‏15–20، ابتلاء الإنسان: الإكرام والتضييق (موثّقة النسبة؛ المخطط يبقى مسودة))
```

#### Operasi 92 5 source.id

**Jangkar (lama, unik 1×):**
```
Michel Cuypers, « Structures rhétoriques des sourates 85 à 90 », Annales islamologiques 35 (2001), hlm. 27–99, IFAO — §7 QS 89, teks primer PDF IFAO dibaca langsung (http://www.ifao.egnet.net/anisl/35/3); status model DRAF
```

**Baru:**
```
Michel Cuypers, « Structures rhétoriques des sourates 85 à 90 », Annales islamologiques 35 (2001), hlm. 27–99, IFAO — §7 QS 89, teks primer PDF IFAO dibaca langsung (http://www.ifao.egnet.net/anisl/35/3); status model: atribusi TERVALIDASI; skema DRAF
```

#### Operasi 92 6 source.en

**Jangkar (lama, unik 1×):**
```
Michel Cuypers, 'Structures rhétoriques des sourates 85 à 90', Annales islamologiques 35 (2001), pp. 27–99, IFAO — §7 on QS 89, the IFAO PDF primary text read directly (http://www.ifao.egnet.net/anisl/35/3); DRAFT model status
```

**Baru:**
```
Michel Cuypers, 'Structures rhétoriques des sourates 85 à 90', Annales islamologiques 35 (2001), pp. 27–99, IFAO — §7 on QS 89, the IFAO PDF primary text read directly (http://www.ifao.egnet.net/anisl/35/3); model status: attribution VALIDATED; scheme DRAFT
```

#### Operasi 92 7 source.ar

**Jangkar (lama, unik 1×):**
```
ميشيل كويبرس، «Structures rhétoriques des sourates 85 à 90»، Annales islamologiques ‏35 (2001)، ص 27–99، IFAO — الفقرة 7 عن سورة 89، والنص الأولي من ملف IFAO مقروء مباشرة (http://www.ifao.egnet.net/anisl/35/3)؛ حالة النموذج مسودة
```

**Baru:**
```
ميشيل كويبرس، «Structures rhétoriques des sourates 85 à 90»، Annales islamologiques ‏35 (2001)، ص 27–99، IFAO — الفقرة 7 عن سورة 89، والنص الأولي من ملف IFAO مقروء مباشرة (http://www.ifao.egnet.net/anisl/35/3)؛ حالة النموذج: النسبة موثّقة؛ المخطط مسودة
```

#### Operasi 92 8 modelNote.id

**Jangkar (lama, unik 1×):**
```
MASUK PROTOTIPE sebagai DRAF. Skema TERVALIDASI sebagai atribusi Cuypers (AnIsl 35, 2001, §7): konsentris AB / C / B′A′ — A 1–5 / B 6–14 / C 15–20 / B′ 21–26 / A′ 27–30. Pusat C 15–20: ujian manusia — dimuliakan dan dilapangkan rezekinya, ia berkata 'Tuhanku telah memuliakanku'; disempitkan rezekinya, ia berkata 'Tuhanku telah menghinakanku' — dikoreksi 'sekali-kali tidak!' (kallā, 17–20): tidak memuliakan anak yatim, tidak menganjurkan memberi makan orang miskin, memakan harta warisan dengan rakus, mencintai harta dengan cinta yang berlebihan. CATATAN KEJUJURAN: skema dari artikel Prancis 2001; revisi edisi buku Inggris 2018 belum terverifikasi. Peringatan Sinai (2017) tetap berlaku.
```

**Baru:**
```
MASUK PROTOTIPE sebagai DRAF — ATRIBUSI TERVALIDASI 2026-12-01 (butir 92). Skema TERVALIDASI sebagai atribusi Cuypers (AnIsl 35, 2001, §7): konsentris AB / C / B′A′ — A 1–5 / B 6–14 / C 15–20 / B′ 21–26 / A′ 27–30. Pusat C 15–20: ujian manusia — dimuliakan dan dilapangkan rezekinya, ia berkata 'Tuhanku telah memuliakanku'; disempitkan rezekinya, ia berkata 'Tuhanku telah menghinakanku' — dikoreksi 'sekali-kali tidak!' (kallā, 17–20): tidak memuliakan anak yatim, tidak menganjurkan memberi makan orang miskin, memakan harta warisan dengan rakus, mencintai harta dengan cinta yang berlebihan. CATATAN KEJUJURAN: skema dari artikel Prancis 2001; revisi edisi buku Inggris 2018 belum terverifikasi. Peringatan Sinai (2017) tetap berlaku. ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 92): AnIsl 35 (2001) §7 dibaca penuh dari situs penerbit IFAO (http://www.ifao.egnet.net/anisl/35/3; 7.337 baris); Perincian B′ 21–26 / A′ 27–30 adalah perincian live yang tidak dirinci Cuypers pada titik ini; yang terverifikasi dari Cuypers adalah pembagian tiga bagian konsentris 1–14 / 15–20 / 21–30 beserta morceau 1–5 / 6–14 pada bagian pertama. Revisi buku Inggris A Qur’anic Apocalypse (2018) atas artikel ini belum terverifikasi, sebagaimana sudah dicatat di atas. Skema tetap DRAF. TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema.
```

#### Operasi 92 9 modelNote.en

**Jangkar (lama, unik 1×):**
```
ENTERS THE PROTOTYPE as DRAFT. The scheme is VALIDATED as a Cuypers attribution (AnIsl 35, 2001, §7): concentric AB / C / B′A′ — A 1–5 / B 6–14 / C 15–20 / B′ 21–26 / A′ 27–30. Centre C 15–20: man's trial — honoured and given ample provision, he says 'my Lord has honoured me'; straitened in provision, he says 'my Lord has humiliated me' — corrected with 'No! (kallā, 17–20)': not honouring the orphan, not urging the feeding of the poor, devouring inheritance greedily, loving wealth with excessive love. HONESTY NOTE: the scheme is from the 2001 French article; the 2018 English book edition's revisions are unverified. Sinai's (2017) warning still applies.
```

**Baru:**
```
ENTERS THE PROTOTYPE as DRAFT — ATTRIBUTION VALIDATED 2026-12-01 (item 92). The scheme is VALIDATED as a Cuypers attribution (AnIsl 35, 2001, §7): concentric AB / C / B′A′ — A 1–5 / B 6–14 / C 15–20 / B′ 21–26 / A′ 27–30. Centre C 15–20: man's trial — honoured and given ample provision, he says 'my Lord has honoured me'; straitened in provision, he says 'my Lord has humiliated me' — corrected with 'No! (kallā, 17–20)': not honouring the orphan, not urging the feeding of the poor, devouring inheritance greedily, loving wealth with excessive love. HONESTY NOTE: the scheme is from the 2001 French article; the 2018 English book edition's revisions are unverified. Sinai's (2017) warning still applies. ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 92): AnIsl 35 (2001) §7 read in full from the publisher’s IFAO site (http://www.ifao.egnet.net/anisl/35/3; 7,337 lines); The subdivision B′ 21–26 / A′ 27–30 is a live detail not specified by Cuypers at this point; what is verified from Cuypers is the three-part concentric division 1–14 / 15–20 / 21–30 together with the 1–5 / 6–14 morceaux of the first part. The revisions of the English book A Qur’anic Apocalypse (2018) for this article are unverified, as already recorded above. The scheme stays DRAFT. VALIDATED here means attribution verified from primary evidence, not the truth of the scheme.
```

#### Operasi 92 10 modelNote.ar

**Jangkar (lama, unik 1×):**
```
يدخل النموذج مسودةً. والمخطط موثّق بوصفه نسبةً إلى كويبرس (AnIsl ‏35، 2001، §7): متحد المركز AB / C / B′A′ ‏— A ‏1–5 / B ‏6–14 / C ‏15–20 / B′ ‏21–26 / A′ ‏27–30. والمركز C ‏15–20: ابتلاء الإنسان — يُكرم ويُوسَّع رزقه فيقول «ربي أكرمن»؛ ويُضيَّق رزقه فيقول «ربي أهانن» — ويُصحَّح بـ«كلّا» (17–20): لا يكرم اليتيم، ولا يحض على طعام المسكين، ويأكل التراث أكلًا لمًّا، ويحب المال حبًّا جمًّا. وملاحظة صدق: المخطط من المقال الفرنسي 2001؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة. وتحذير سيناي (2017) سارٍ.
```

**Baru:**
```
يدخل النموذج مسودةً — والنسبة موثّقة 2026-12-01 (البند 92). والمخطط موثّق بوصفه نسبةً إلى كويبرس (AnIsl ‏35، 2001، §7): متحد المركز AB / C / B′A′ ‏— A ‏1–5 / B ‏6–14 / C ‏15–20 / B′ ‏21–26 / A′ ‏27–30. والمركز C ‏15–20: ابتلاء الإنسان — يُكرم ويُوسَّع رزقه فيقول «ربي أكرمن»؛ ويُضيَّق رزقه فيقول «ربي أهانن» — ويُصحَّح بـ«كلّا» (17–20): لا يكرم اليتيم، ولا يحض على طعام المسكين، ويأكل التراث أكلًا لمًّا، ويحب المال حبًّا جمًّا. وملاحظة صدق: المخطط من المقال الفرنسي 2001؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة. وتحذير سيناي (2017) سارٍ. رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 92): ‏AnIsl ‏35 (2001) مقروء كاملاً من موقع الناشر ‏IFAO (‏http://www.ifao.egnet.net/anisl/35/3؛ 7337 سطرًا) ؛ الفقرة 7 عن سورة 89؛ وتفصيل B′ ‏21–26 / A′ ‏27–30 من النموذج الحيّ لم يفصّله كويبرس في هذا الموضع؛ وما ثبت عن كويبرس هو التقسيم إلى ثلاثة أجزاء متحدة المركز 1–14 / 15–20 / 21–30 مع المقطعين 1–5 / 6–14 في الجزء الأول. ومراجعات كتاب A Qur’anic Apocalypse الإنجليزي (2018) لهذا المقال غير موثّقة، كما سُجّل أعلاه. والمخطط يبقى مسودة. و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط.
```

#### Operasi 92-11 button static fajr

**Jangkar (lama, unik 1×):**
```
>Al-Fajr (89) — AB/C/B′A′, pusat 15–20 (DRAF)</button>
```

**Baru:**
```
>Al-Fajr (89) — AB/C/B′A′, pusat 15–20 (TERVALIDASI atribusi; skema tetap DRAF)</button>
```

#### Operasi 92 12 btn.id btnFajr

**Jangkar (lama, unik 1×):**
```
btnFajr: "Al-Fajr (89) — AB/C/B′A′, pusat 15–20 (DRAF)"
```

**Baru:**
```
btnFajr: "Al-Fajr (89) — AB/C/B′A′, pusat 15–20 (TERVALIDASI atribusi; skema tetap DRAF)"
```

#### Operasi 92 13 btn.en btnFajr

**Jangkar (lama, unik 1×):**
```
btnFajr: "Al-Fajr (89) — AB/C/B′A′, centre 15–20 (DRAFT)"
```

**Baru:**
```
btnFajr: "Al-Fajr (89) — AB/C/B′A′, centre 15–20 (VALIDATED attribution; scheme stays DRAFT)"
```

#### Operasi 92 14 btn.ar btnFajr

**Jangkar (lama, unik 1×):**
```
btnFajr: "الفجر (89) — AB/C/B′A′، المركز 15–20 (مسودة)"
```

**Baru:**
```
btnFajr: "الفجر (89) — AB/C/B′A′، المركز 15–20 (موثّقة النسبة؛ المخطط يبقى مسودة))"
```

#### Operasi 92-15 MODEL_NAMES fajr

**Jangkar (lama, unik 1×):**
```
fajr:"Al-Fajr (89) — Cuypers 2001 (DRAF)"
```

**Baru:**
```
fajr:"Al-Fajr (89) — Cuypers 2001 (TERVALIDASI atribusi)"
```

### Butir 93 — `balad` (QS 90, AnIsl 35 §8)

#### Operasi 93-1 mapStatus balad

**Jangkar (lama, unik 1×):**
```
      balad: {
        pivotIndex: 1,
```

**Baru:**
```
      balad: {
        mapStatus: "validated",
        pivotIndex: 1,
```

#### Operasi 93 2 title.id

**Jangkar (lama, unik 1×):**
```
Struktur berpusat — Al-Balad (QS 90), Cuypers 2001: A 1–11 / x 12 / A′ 13–20, pusat pertanyaan 'tahukah kamu apakah al-'aqabah itu?' (DRAF)
```

**Baru:**
```
Struktur berpusat — Al-Balad (QS 90), Cuypers 2001: A 1–11 / x 12 / A′ 13–20, pusat pertanyaan 'tahukah kamu apakah al-'aqabah itu?' (TERVALIDASI atribusi; skema tetap DRAF)
```

#### Operasi 93 3 title.en

**Jangkar (lama, unik 1×):**
```
Centred structure — Al-Balad (QS 90), Cuypers 2001: A 1–11 / x 12 / A′ 13–20, centre the question 'what can make you know what al-'aqabah is?' (DRAFT)
```

**Baru:**
```
Centred structure — Al-Balad (QS 90), Cuypers 2001: A 1–11 / x 12 / A′ 13–20, centre the question 'what can make you know what al-'aqabah is?' (VALIDATED attribution; scheme stays DRAFT)
```

#### Operasi 93 4 title.ar

**Jangkar (lama, unik 1×):**
```
بنية متمركزة — البلد (90)، كويبرس 2001: A ‏1–11 / x ‏12 / A′ ‏13–20، المركز السؤال «وما أدراك ما العقبة؟» (مسودة)
```

**Baru:**
```
بنية متمركزة — البلد (90)، كويبرس 2001: A ‏1–11 / x ‏12 / A′ ‏13–20، المركز السؤال «وما أدراك ما العقبة؟» (موثّقة النسبة؛ المخطط يبقى مسودة))
```

#### Operasi 93 5 source.id

**Jangkar (lama, unik 1×):**
```
Michel Cuypers, « Structures rhétoriques des sourates 85 à 90 », Annales islamologiques 35 (2001), hlm. 27–99, IFAO — §8 QS 90, teks primer PDF IFAO dibaca langsung (http://www.ifao.egnet.net/anisl/35/3); status model DRAF
```

**Baru:**
```
Michel Cuypers, « Structures rhétoriques des sourates 85 à 90 », Annales islamologiques 35 (2001), hlm. 27–99, IFAO — §8 QS 90, teks primer PDF IFAO dibaca langsung (http://www.ifao.egnet.net/anisl/35/3); status model: atribusi TERVALIDASI; skema DRAF
```

#### Operasi 93 6 source.en

**Jangkar (lama, unik 1×):**
```
Michel Cuypers, 'Structures rhétoriques des sourates 85 à 90', Annales islamologiques 35 (2001), pp. 27–99, IFAO — §8 on QS 90, the IFAO PDF primary text read directly (http://www.ifao.egnet.net/anisl/35/3); DRAFT model status
```

**Baru:**
```
Michel Cuypers, 'Structures rhétoriques des sourates 85 à 90', Annales islamologiques 35 (2001), pp. 27–99, IFAO — §8 on QS 90, the IFAO PDF primary text read directly (http://www.ifao.egnet.net/anisl/35/3); model status: attribution VALIDATED; scheme DRAFT
```

#### Operasi 93 7 source.ar

**Jangkar (lama, unik 1×):**
```
ميشيل كويبرس، «Structures rhétoriques des sourates 85 à 90»، Annales islamologiques ‏35 (2001)، ص 27–99، IFAO — الفقرة 8 عن سورة 90، والنص الأولي من ملف IFAO مقروء مباشرة (http://www.ifao.egnet.net/anisl/35/3)؛ حالة النموذج مسودة
```

**Baru:**
```
ميشيل كويبرس، «Structures rhétoriques des sourates 85 à 90»، Annales islamologiques ‏35 (2001)، ص 27–99، IFAO — الفقرة 8 عن سورة 90، والنص الأولي من ملف IFAO مقروء مباشرة (http://www.ifao.egnet.net/anisl/35/3)؛ حالة النموذج: النسبة موثّقة؛ المخطط مسودة
```

#### Operasi 93 8 modelNote.id

**Jangkar (lama, unik 1×):**
```
MASUK PROTOTIPE sebagai DRAF. Skema TERVALIDASI sebagai atribusi Cuypers (AnIsl 35, 2001, §8): dua bagian 1–11 / 13–20 dihubungkan anggota pusat ay. 12: «Dan tahukah kamu apakah al-'aqabah (pendakian yang terjal) itu?» — A 1–11 / x 12 / A′ 13–20. Bagian 1: sumpah atas negeri ini dan manusia yang diciptakan dalam kesusahan, dengan dua jalan (mata, lidah, dua bibir; dua jalan pendakian — najdayn, 10). Bagian 3 menjawab pertanyaan pusat: al-'aqabah adalah memerdekakan budak, memberi makan pada hari kelaparan — anak yatim kerabat atau orang miskin yang tergeletak di tanah — lalu beriman dan saling berpesan dengan kesabaran dan kasih sayang. CATATAN KEJUJURAN: skema dari artikel Prancis 2001; revisi edisi buku Inggris 2018 belum terverifikasi. Peringatan Sinai (2017) tetap berlaku.
```

**Baru:**
```
MASUK PROTOTIPE sebagai DRAF — ATRIBUSI TERVALIDASI 2026-12-01 (butir 93). Skema TERVALIDASI sebagai atribusi Cuypers (AnIsl 35, 2001, §8): dua bagian 1–11 / 13–20 dihubungkan anggota pusat ay. 12: «Dan tahukah kamu apakah al-'aqabah (pendakian yang terjal) itu?» — A 1–11 / x 12 / A′ 13–20. Bagian 1: sumpah atas negeri ini dan manusia yang diciptakan dalam kesusahan, dengan dua jalan (mata, lidah, dua bibir; dua jalan pendakian — najdayn, 10). Bagian 3 menjawab pertanyaan pusat: al-'aqabah adalah memerdekakan budak, memberi makan pada hari kelaparan — anak yatim kerabat atau orang miskin yang tergeletak di tanah — lalu beriman dan saling berpesan dengan kesabaran dan kasih sayang. CATATAN KEJUJURAN: skema dari artikel Prancis 2001; revisi edisi buku Inggris 2018 belum terverifikasi. Peringatan Sinai (2017) tetap berlaku. ATRIBUSI NAIK KE TERVALIDASI — keputusan pengguna 2026-12-01 (butir 93): AnIsl 35 (2001) §8 dibaca penuh dari situs penerbit IFAO (http://www.ifao.egnet.net/anisl/35/3; 7.337 baris); Ay. 12 adalah anggota pusat — pertanyaan stereotip Cuypers: «Et qu’est-ce qui te fera connaître ce qu’est la montée?» — yang menjadi poros antara bagian pertama (1–11) dan kedua (13–20). Revisi buku Inggris A Qur’anic Apocalypse (2018) atas artikel ini belum terverifikasi, sebagaimana sudah dicatat di atas. Skema tetap DRAF. TERVALIDASI di sini berarti atribusi terverifikasi dari bukti primer, bukan kebenaran skema.
```

#### Operasi 93 9 modelNote.en

**Jangkar (lama, unik 1×):**
```
ENTERS THE PROTOTYPE as DRAFT. The scheme is VALIDATED as a Cuypers attribution (AnIsl 35, 2001, §8): two parts 1–11 / 13–20 joined by the central member v. 12: 'And what can make you know what al-'aqabah (the steep ascent) is?' — A 1–11 / x 12 / A′ 13–20. Part 1: the oath by this city and man created in hardship, with the two paths (eyes, tongue, two lips; the two ways of ascent — najdayn, 10). Part 3 answers the central question: al-'aqabah is freeing a slave, feeding on a day of hunger — an orphan of kin or a poor man lying in the dust — then believing and enjoining one another to patience and mercy. HONESTY NOTE: the scheme is from the 2001 French article; the 2018 English book edition's revisions are unverified. Sinai's (2017) warning still applies.
```

**Baru:**
```
ENTERS THE PROTOTYPE as DRAFT — ATTRIBUTION VALIDATED 2026-12-01 (item 93). The scheme is VALIDATED as a Cuypers attribution (AnIsl 35, 2001, §8): two parts 1–11 / 13–20 joined by the central member v. 12: 'And what can make you know what al-'aqabah (the steep ascent) is?' — A 1–11 / x 12 / A′ 13–20. Part 1: the oath by this city and man created in hardship, with the two paths (eyes, tongue, two lips; the two ways of ascent — najdayn, 10). Part 3 answers the central question: al-'aqabah is freeing a slave, feeding on a day of hunger — an orphan of kin or a poor man lying in the dust — then believing and enjoining one another to patience and mercy. HONESTY NOTE: the scheme is from the 2001 French article; the 2018 English book edition's revisions are unverified. Sinai's (2017) warning still applies. ATTRIBUTION RAISED TO VALIDATED — user decision 2026-12-01 (item 93): AnIsl 35 (2001) §8 read in full from the publisher’s IFAO site (http://www.ifao.egnet.net/anisl/35/3; 7,337 lines); V. 12 is the central member — Cuypers’ stereotyped question: ‘Et qu’est-ce qui te fera connaître ce qu’est la montée?’ — the pivot between the first part (1–11) and the second (13–20). The revisions of the English book A Qur’anic Apocalypse (2018) for this article are unverified, as already recorded above. The scheme stays DRAFT. VALIDATED here means attribution verified from primary evidence, not the truth of the scheme.
```

#### Operasi 93 10 modelNote.ar

**Jangkar (lama, unik 1×):**
```
يدخل النموذج مسودةً. والمخطط موثّق بوصفه نسبةً إلى كويبرس (AnIsl ‏35، 2001، §8): جزءان 1–11 / 13–20 يربطهما العضو المركزي الآية 12: «وما أدراك ما العقبة؟» — A ‏1–11 / x ‏12 / A′ ‏13–20. والجزء 1: القسم بهذا البلد والإنسان المخلوق في كبد، مع الطريقين (عينان ولسان وشفتان؛ وطريقا الصعود — النجدان، 10). والجزء 3 يجيب السؤال المركزي: العقبة فكّ رقبة، وإطعام في يوم ذي مسغبة — يتيمًا ذا مقربة أو مسكينًا ذا متربة — ثم الإيمان والتواصي بالصبر والمرحمة. وملاحظة صدق: المخطط من المقال الفرنسي 2001؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة. وتحذير سيناي (2017) سارٍ.
```

**Baru:**
```
يدخل النموذج مسودةً — والنسبة موثّقة 2026-12-01 (البند 93). والمخطط موثّق بوصفه نسبةً إلى كويبرس (AnIsl ‏35، 2001، §8): جزءان 1–11 / 13–20 يربطهما العضو المركزي الآية 12: «وما أدراك ما العقبة؟» — A ‏1–11 / x ‏12 / A′ ‏13–20. والجزء 1: القسم بهذا البلد والإنسان المخلوق في كبد، مع الطريقين (عينان ولسان وشفتان؛ وطريقا الصعود — النجدان، 10). والجزء 3 يجيب السؤال المركزي: العقبة فكّ رقبة، وإطعام في يوم ذي مسغبة — يتيمًا ذا مقربة أو مسكينًا ذا متربة — ثم الإيمان والتواصي بالصبر والمرحمة. وملاحظة صدق: المخطط من المقال الفرنسي 2001؛ ومراجعات طبعة الكتاب الإنجليزية 2018 غير موثّقة. وتحذير سيناي (2017) سارٍ. رُفعت النسبة إلى موثّقة — قرار المستخدم 2026-12-01 (البند 93): ‏AnIsl ‏35 (2001) مقروء كاملاً من موقع الناشر ‏IFAO (‏http://www.ifao.egnet.net/anisl/35/3؛ 7337 سطرًا) ؛ الفقرة 8 عن سورة 90؛ والآية 12 هي العضو المركزي — سؤال كويبرس النمطي: «Et qu’est-ce qui te fera connaître ce qu’est la montée?» — وهي محور بين الجزء الأول (1–11) والثاني (13–20). ومراجعات كتاب A Qur’anic Apocalypse الإنجليزي (2018) لهذا المقال غير موثّقة، كما سُجّل أعلاه. والمخطط يبقى مسودة. و«موثّقة» هنا تعني أن النسبة موثقة بدليل أولي، لا صحة المخطط.
```

#### Operasi 93-11 button static balad

**Jangkar (lama, unik 1×):**
```
>Al-Balad (90) — berpusat, pertanyaan al-'aqabah ay. 12 (DRAF)</button>
```

**Baru:**
```
>Al-Balad (90) — berpusat, pertanyaan al-'aqabah ay. 12 (TERVALIDASI atribusi; skema tetap DRAF)</button>
```

#### Operasi 93 12 btn.id btnBalad

**Jangkar (lama, unik 1×):**
```
btnBalad: "Al-Balad (90) — berpusat, pertanyaan al-'aqabah ay. 12 (DRAF)"
```

**Baru:**
```
btnBalad: "Al-Balad (90) — berpusat, pertanyaan al-'aqabah ay. 12 (TERVALIDASI atribusi; skema tetap DRAF)"
```

#### Operasi 93 13 btn.en btnBalad

**Jangkar (lama, unik 1×):**
```
btnBalad: "Al-Balad (90) — centred, the al-'aqabah question, v. 12 (DRAFT)"
```

**Baru:**
```
btnBalad: "Al-Balad (90) — centred, the al-'aqabah question, v. 12 (VALIDATED attribution; scheme stays DRAFT)"
```

#### Operasi 93 14 btn.ar btnBalad

**Jangkar (lama, unik 1×):**
```
btnBalad: "البلد (90) — متمركزة، سؤال العقبة، الآية 12 (مسودة)"
```

**Baru:**
```
btnBalad: "البلد (90) — متمركزة، سؤال العقبة، الآية 12 (موثّقة النسبة؛ المخطط يبقى مسودة))"
```

#### Operasi 93-15 MODEL_NAMES balad

**Jangkar (lama, unik 1×):**
```
balad:"Al-Balad (90) — Cuypers 2001 (DRAF)"
```

**Baru:**
```
balad:"Al-Balad (90) — Cuypers 2001 (TERVALIDASI atribusi)"
```

## Verifikasi cermin (`/tmp/mirror-90-93-index.html`)

- Salinan live disalin ke `/tmp`, seluruh 60 operasi diterapkan via skrip Python (`/tmp/build_payload_90_93.py`): tiap jangkar lama tepat 1× sebelum diganti, 0× sesudahnya; tiap string baru tepat 1×.
- `<script>` diekstrak (1 blok) dan `node --check` **lolos** untuk semuanya.
- Hero tetap **117**; kunci `RING_MODELS` tetap **117** (114 + 3); `MODEL_NAMES` tetap 117; `pivotIndex` tetap 73 kemunculan (69 skalar jumlah 94 + 4 larik).
- `mapStatus: "validated"` di wilayah `RING_MODELS`: 24 → 28 (tepat +4 model target); `validatedAttr` tetap 4.
- `diff` live vs cermin: hanya baris yang dimaksud yang berubah — 12 baris `title`/`source`/`modelNote`, 4 baris tombol statis, 3 baris i18n `btn`, 1 baris `MODEL_NAMES` (masing-masing -/+) ditambah 4 baris sisipan `mapStatus`; tidak ada perubahan segmen, `pivotIndex`, Arab, `RING_FOR_SURAH`, atau model lain.
- Model utama `ala` (QS 87, Farrin 2020) tidak disentuh: tidak ada operasi yang menyentuh kunci `ala`, `btnAla`, atau entri `ala` di `MODEL_NAMES`.

## Verifikasi wajib sesudah terap (oleh pelaksana)

Tiap jangkar lama 0×; tiap string baru 1×; `mapStatus: "validated"` pada keempat blok; hero 117; kunci `RING_MODELS` 117; `pivotIndex` 73 kemunculan (69 skalar jumlah 94 + 4 larik); `node --check` lolos; tidak ada kunci/model lain berubah.

