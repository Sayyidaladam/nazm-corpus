# Payload — Entri §9A butir 34 + 35 ke prototipe geometri (pair-list Islahi → TERVALIDASI atribusi + koreksi daftar Mir)

**Tanggal:** 2026-12-01 | **Status:** SIAP TERAPKAN, TERVERIFIKASI PADA SALINAN — **BELUM diterapkan ke prototipe live**
**Alasan:** sesi subagent ini TIDAK memiliki `artifact.edit` (dan dilarang mengedit salinan prototipe di `~/workspace/ts-spaces/` secara langsung — lihat `AGENTS.md` folder tersebut). Yang dilakukan: seluruh edit disiapkan sebagai payload eksak di bawah ini + diuji pada salinan `/tmp/index-test-islahi.html` (semua verifikasi lolos — lihat §5). Agen dengan akses `artifact.edit` tinggal menerapkan operasi-operasi di §2–§4 apa adanya (anchor + jumlah kemunculan sudah dipastikan; lihat §5).

**Keputusan yang diterapkan:** pengguna MENYETUJUI §9A butir 34 + 35 pada 2026-12-01 14:13 PST (standar `standar-korpus.md` §9A butir 34–35; dossier `hidden_files/ekstraksi-islahi-pair-list.md` §5–§9).

**Sumber yang dibaca penuh sebelum membangun payload:** `ekstraksi-islahi-pair-list.md` (§1–§11 + Lampiran A/B), `standar-korpus.md` §9A butir 34–35 (baris 348–389), dan salinan prototipe `/home/hatch/workspace/ts-spaces/prototipe-geometri-al-qur-an/index.html` (HANYA BACA — diverifikasi mengandung penanda "ringkasan lab — DRAF", 114 kemunculan, jadi salinan mutakhir).

**Ruang lingkup — HANYA butir 34–35, tidak lebih:**
- YANG BERUBAH: isi kartu Lapisan 1 Islahi (`lay1`), pengantar Bagian 3 (`laySub`), catatan kaki Bagian 3 (`layFoot`), dan butir Islahi dalam daftar rujukan (`note2`) — masing-masing di HTML statis + kamus ID/EN/AR.
- YANG TIDAK BERUBAH: `layBadge` (tetap "5 LAPISAN TERVALIDASI … RINCIAN TERTENTU TETAP DRAF" — masih benar, karena LINK tetap DRAF); hitungan model (111); hero; mind map / concept map; `lay1h`, `lay1viz`, `lay1src`; semua lapisan lain; semua model. Entri LINK tetap DRAF — tidak ada perubahan status untuk LINK.
- LARANGAN yang tetap dijaga: label "Farahi–Islahi" untuk QS 51 TIDAK PERNAH dimunculkan (tidak ada dalam payload ini); Islahi 7 kelompok, Farahi 9 kelompok — tidak disamakan.

---

## 1. Peta situs (16 penggantian string)

| # | Kunci | Situs | Baris di salinan |
|---|---|---|---|
| A1 | `lay1` (ID) | HTML statis `<ul data-i18n-html="lay1">` | ~747–750 |
| A2 | `lay1` (ID) | kamus ID `lay1: "` | 1165 |
| A3 | `lay1` (EN) | kamus EN `lay1: "` | 1270 |
| A4 | `lay1` (AR) | kamus AR `lay1: "` | 1375 |
| B1 | `laySub` (ID) | HTML statis `<p data-i18n-html="laySub">` | ~731 |
| B2 | `laySub` (ID) | kamus ID `laySub: "` | 1163 |
| B3 | `laySub` (EN) | kamus EN `laySub: "` | 1268 |
| B4 | `laySub` (AR) | kamus AR `laySub: "` | 1373 |
| C1 | `layFoot` (ID) | HTML statis `<p data-i18n-html="layFoot">` | 1004 |
| C2 | `layFoot` (ID) | kamus ID `layFoot: "` | 1191 |
| C3 | `layFoot` (EN) | kamus EN `layFoot: "` | 1296 |
| C4 | `layFoot` (AR) | kamus AR `layFoot: "` | 1401 |
| D1 | `note2` (ID) | HTML statis `<ul data-i18n-html="note2">` (butir Islahi) | ~1096 |
| D2 | `note2` (ID) | kamus ID `note2: "` (butir Islahi) | 1160 |
| D3 | `note2` (EN) | kamus EN `note2: "` (butir Islahi) | 1265 |
| D4 | `note2` (AR) | kamus AR `note2: "` (butir Islahi) | 1370 |

Catatan anchor: string HTML statis dan string kamus ID adalah IDENTIK (teks default = ID), jadi tiap pasangan A1/A2, B1/B2, C1/C2, D1/D2 memakai string lama/baru yang sama — 2 kemunculan per bahasa ID, 1 kemunculan per bahasa EN/AR. Saat menerapkan dengan `artifact.edit`, bedakan situs ID-statis vs ID-kamus lewat anchor baris di sekitarnya (`<ul data-i18n-html="lay1">` vs `lay1: "`; `<p class="sec-sub" data-i18n-html="laySub">` vs `laySub: "`; `<p class="lay-foot" data-i18n-html="layFoot">` vs `layFoot: "`; `<ul data-i18n-html="note2">` vs `note2: "`). Untuk Entri D, yang diganti hanya KALIMAT tentang daftar pasangan di dalam butir Islahi `note2` (bukan seluruh string `note2` yang 16 ribu karakter) — lihat §5. Semua string baru memakai tanda kutip kurva (“ ” « ») — TIDAK ada tanda kutip lurus `"` di dalamnya, sehingga aman di dalam string JS `"..."`.

Butir `<li>` pertama ("Isi lapisan") dan kedua ("Status: bingkai 7 kelompok + ʿamud TERVALIDASI") pada `lay1` TIDAK diubah. Butir keempat ("Bukan cincin") TIDAK diubah. Yang diganti hanya butir ketiga ("Tetap DRAF") — menjadi tiga butir baru (daftar pasangan TERVALIDASI + koreksi Mir + sisa DRAF).

---

## 2. ENTRI A — Kartu Lapisan 1 (`lay1`): butir "Tetap DRAF" → 3 butir baru

### 2.1 ID — string LAMA (2 kemunculan: HTML statis + kamus ID)

```html
<li><b>Tetap DRAF:</b> daftar pasangan (41 eksplisit + 8 tersirat + 3 pelengkap) sampai diekstrak surah-demi-surah dari berkas terjemahan — baru 1 pasangan dicek verbatim: QS 72 Jinn ↔ QS 71 Nuh («This surah is the counterpart of Surah Nuh the previous surah»); 12 surah tak terjelaskan (46, 47, 48, 54, 55, 56, 57, 60, 63, 64, 83, 84); kelompok Farahi (9 kelompok); dan 5 fase Kelompok VII — elaborasi Ghamidi (<i>Al-Bayan</i>), tidak dinisbatkan ke Islahi.</li>
```

### 2.2 ID — string BARU (pengganti butir lama, 2 kemunculan)

```html
<li><b>Daftar pasangan TERVALIDASI (atribusi edisi Inggris):</b> 41 pasangan eksplisit + 7 suplemen — diekstrak surah-demi-surah dari blok pembuka terjemahan Inggris <i>Tadabbur-i Qur'an</i> (archive.org item islahi_tadabbur_al_quran; Saleem, Kayani untuk Vol. 1), 113 dari 114 surah dibaca langsung (dossier ekstraksi-islahi-pair-list.md §5–§6; §9A butir 34, keputusan pengguna 2026-12-01). Pasangan: 2–3, 6–7, 10–11, 12–13, 16–17, 18–19, 20–21, 22–23, 25–26, 27–28, 29–30, 31–32, 34–35, 36–37, 38–39, 42–43, 44–45, 50–51, 52–53, 56–57, 61–62, 67–68, 69–70, 71–72, 73–74, 75–76, 77–78, 79–80, 81–82, 85–86, 87–88, 89–90, 91–92, 93–94, 95–96, 97–98, 101–102, 103–104, 105–106, 107–108, 113–114. Suplemen: QS 4→3, 24→23, 33→Kelompok IV, 49→48, 63→62, 65+66→64 (bersama), 83→82. QS 1 (al-Fatihah) tetap pengecualian (bukan pasangan). “TERVALIDASI” di sini berarti atribusi terverifikasi dari edisi Inggris yang dibaca langsung, bukan kebenaran teori pasangan. Catatan: (a) korespondensi istilah Urdu tetap DRAF sampai naskah Urdu dibaca; (b) pasangan 29–30 bersaksi satu sisi (QS 29 absen dari set 9 volume ini); (c) pasangan 61–62: kata “counterpart” hanya dari sisi QS 61; (d) penerjemah Vol. 2, 3, 6 belum terverifikasi (diduga Saleem — DRAF); Vol. 1 adalah Kayani, bukan Saleem.</li><li><b>Koreksi terhadap daftar Mir (§9A butir 35):</b> 109–110 bukan pasangan eksplisit (kedua sisi hanya LINK — tetap DRAF sebagai pasangan); 4–5 DITOLAK sebagai pasangan (QS 4 suplemen QS 3, QS 5 tanpa relasi); 65–66 DIREKLASIFIKASI (suplemen bersama QS 64, bukan pasangan); 56–57 pasangan eksplisit (“counterpart”, Vol. 8, hlm. 167); QS 63 suplemen QS 62 dan QS 83 suplemen QS 82; delapan pasangan “tersirat” Mir yang tersisa tetap LINK (DRAF sebagai pasangan): 8–9 (LINK KUAT), 14–15, 40–41, 58–59, 99–100, 111–112 (lemah, lewat kutipan Farahi); kedua belas surah “tak terjelaskan” Mir (46, 47, 48, 54, 55, 56, 57, 60, 63, 64, 83, 84) semuanya memiliki relasi primer — tidak ada yang kosong. Neraca: daftar eksplisit primer = daftar Mir − {109–110} + {56–57} (tetap 41 pasangan).</li><li><b>Tetap DRAF:</b> delapan pasangan “tersirat” Mir sebagai pasangan (LINK di atas); kelompok Farahi (9 kelompok); dan 5 fase Kelompok VII — elaborasi Ghamidi (<i>Al-Bayan</i>), tidak dinisbatkan ke Islahi.</li>
```

### 2.3 EN — string LAMA (1 kemunculan: kamus EN)

```html
<li><b>Still DRAFT:</b> the pair list (41 explicit + 8 implied + 3 complementary) until it is extracted surah by surah from the translation files — only 1 pair has been checked verbatim: QS 72 al-Jinn ↔ QS 71 Nuh (“This surah is the counterpart of Surah Nuh the previous surah”); the 12 unexplained surahs (46, 47, 48, 54, 55, 56, 57, 60, 63, 64, 83, 84); Farahi's groups (9 groups); and the 5 phases of Group VII — Ghamidi's elaboration (<i>Al-Bayan</i>), not to be attributed to Islahi.</li>
```

### 2.4 EN — string BARU (pengganti butir lama, 1 kemunculan)

```html
<li><b>Pair list VALIDATED (English-edition attribution):</b> 41 explicit pairs + 7 supplements — extracted surah by surah from the opening blocks of the English translation of <i>Tadabbur-i Qur'an</i> (archive.org item islahi_tadabbur_al_quran; Saleem, Kayani for Vol. 1), 113 of 114 surahs read directly (dossier ekstraksi-islahi-pair-list.md §5–§6; §9A item 34, user decision 2026-12-01). Pairs: 2–3, 6–7, 10–11, 12–13, 16–17, 18–19, 20–21, 22–23, 25–26, 27–28, 29–30, 31–32, 34–35, 36–37, 38–39, 42–43, 44–45, 50–51, 52–53, 56–57, 61–62, 67–68, 69–70, 71–72, 73–74, 75–76, 77–78, 79–80, 81–82, 85–86, 87–88, 89–90, 91–92, 93–94, 95–96, 97–98, 101–102, 103–104, 105–106, 107–108, 113–114. Supplements: QS 4→3, 24→23, 33→Group IV, 49→48, 63→62, 65+66→64 (joint), 83→82. QS 1 (al-Fatihah) remains an exception (not a pair). “VALIDATED” here means verified attribution from the English edition read directly, not the truth of the pairing theory. Notes: (a) the correspondence with Islahi's Urdu terms remains DRAFT until the Urdu text is read; (b) the 29–30 pair is attested from one side only (QS 29 is absent from this 9-volume set); (c) the 61–62 pair: the word “counterpart” comes only from the QS 61 side; (d) the translators of Vols. 2, 3, 6 are unverified (presumed Saleem — DRAFT); Vol. 1 is Kayani, not Saleem.</li><li><b>Corrections to Mir's list (§9A item 35):</b> 109–110 are not an explicit pair (both sides LINK only — still DRAFT as a pair); 4–5 REJECTED as a pair (QS 4 is a supplement of QS 3, QS 5 has no relation); 65–66 RECLASSIFIED (joint supplements of QS 64, not a pair); 56–57 are an explicit pair (“counterpart”, Vol. 8, p. 167); QS 63 is a supplement of QS 62 and QS 83 a supplement of QS 82; the eight remaining “implied” pairs of Mir stay LINK (DRAFT as pairs): 8–9 (STRONG LINK), 14–15, 40–41, 58–59, 99–100, 111–112 (weak, via a Farahi quotation); all twelve of Mir's “unexplained” surahs (46, 47, 48, 54, 55, 56, 57, 60, 63, 64, 83, 84) have a primary relation — none is empty. Balance: the primary explicit list = Mir's list − {109–110} + {56–57} (still 41 pairs).</li><li><b>Still DRAFT:</b> the eight “implied” pairs of Mir as pairs (the LINKs above); Farahi's groups (9 groups); and the 5 phases of Group VII — Ghamidi's elaboration (<i>Al-Bayan</i>), not attributed to Islahi.</li>
```

### 2.5 AR — string LAMA (1 kemunculan: kamus AR)

```html
<li><b>يبقى مسودة:</b> قائمة الأزواج (41 صريحة + 8 ضمنية + 3 تكميلية) حتى تُستخرج سورةً سورة من ملفات الترجمة — ولم يُتحقق حرفيًا إلا زوج واحد: سورة 72 الجن ↔ سورة 71 نوح («This surah is the counterpart of Surah Nuh the previous surah»)؛ والسور الـ12 غير المشروحة (46، 47، 48، 54، 55، 56، 57، 60، 63، 64، 83، 84)؛ ومجموعات الفراهي (9 مجموعات)؛ ومراحل المجموعة VII الخمس — وهي تطوير الغامدي (<i>Al-Bayan</i>)، لا تُنسب إلى الإصلاحي.</li>
```

### 2.6 AR — string BARU (pengganti butir lama, 1 kemunculan)

```html
<li><b>قائمة الأزواج موثّقة (بنسبة الترجمة الإنجليزية):</b> 41 زوجًا صريحًا + 7 تكميليات — استُخرجت سورةً سورة من الفقرات الافتتاحية للترجمة الإنجليزية لـ<i>Tadabbur-i Qur'an</i> (archive.org item islahi_tadabbur_al_quran؛ سليم، وكاياني للمجلد 1)، وقُرئت 113 سورة من 114 مباشرة (الملف ekstraksi-islahi-pair-list.md §5–§6؛ البند 34 من §9A، قرار المستخدم 2026-12-01). الأزواج: 2–3، 6–7، 10–11، 12–13، 16–17، 18–19، 20–21، 22–23، 25–26، 27–28، 29–30، 31–32، 34–35، 36–37، 38–39، 42–43، 44–45، 50–51، 52–53، 56–57، 61–62، 67–68، 69–70، 71–72، 73–74، 75–76، 77–78، 79–80، 81–82، 85–86، 87–88، 89–90، 91–92، 93–94، 95–96، 97–98، 101–102، 103–104، 105–106، 107–108، 113–114. والتكميليات: 4 تكميلية لـ3، 24 تكميلية لـ23، 33 تكميلية للمجموعة IV، 49 تكميلية لـ48، 63 تكميلية لـ62، 65+66 تكميليتان معًا لـ64، 83 تكميلية لـ82. وتبقى سورة 1 (الفاتحة) استثناءً (ليست زوجًا). و«موثّقة» هنا تعني نسبةً موثقة من الترجمة الإنجليزية المقروءة مباشرة، لا صحة نظرية الأزواج. ملاحظات: (أ) مطابقة المصطلحات الأردية تبقى مسودة حتى تُقرأ النسخة الأردية؛ (ب) زوج 29–30 موثق من طرف واحد فقط (سورة 29 غائبة عن هذه المجموعة التساعية)؛ (ج) زوج 61–62: كلمة «counterpart» من جهة سورة 61 فقط؛ (د) مترجمو المجلدات 2 و3 و6 غير موثقين (يُظن سليم — مسودة)؛ والمجلد 1 لكاياني لا لسليم.</li><li><b>تصحيحات قائمة مير (البند 35 من §9A):</b> 109–110 ليسا زوجًا صريحًا (كلتا الجهتين رابط فقط — ويبقى مسودة كزوج)؛ و4–5 مرفوضان كزوج (سورة 4 تكميلية لسورة 3، وسورة 5 بلا علاقة)؛ و65–66 أُعيد تصنيفهما (تكميليتان معًا لسورة 64، لا زوجًا)؛ و56–57 زوج صريح («counterpart»، المجلد 8، ص 167)؛ وسورة 63 تكميلية لسورة 62 وسورة 83 تكميلية لسورة 82؛ والأزواج «الضمنية» الثمانية الباقية عند مير تبقى روابط (مسودة كأزواج): 8–9 (رابط قوي)، 14–15، 40–41، 58–59، 99–100، 111–112 (ضعيف، عبر اقتباس من الفراهي)؛ والسور الـ12 «غير المشروحة» عند مير (46، 47، 48، 54، 55، 56، 57، 60، 63، 64، 83، 84) لكل منها علاقة أولية — ولا واحدة فارغة. الحصيلة: القائمة الصريحة الأولية = قائمة مير − {109–110} + {56–57} (تبقى 41 زوجًا).</li><li><b>يبقى مسودة:</b> الأزواج «الضمنية» الثمانية عند مير كأزواج (الروابط أعلاه)؛ ومجموعات الفراهي (9 مجموعات)؛ ومراحل المجموعة VII الخمس — وهي تطوير الغامدي (<i>Al-Bayan</i>)، لا تُنسب إلى الإصلاحي.</li>
```

---

## 3. ENTRI B — Pengantar Bagian 3 (`laySub`): daftar pasangan keluar dari daftar DRAF

Alasan: kalimat lama menyebut "(daftar pasangan surah Islahi; …) tetap DRAF". Setelah butir 34, daftar pasangan kini TERVALIDASI (atribusi) — hanya delapan pasangan "tersirat" Mir yang tetap DRAF sebagai pasangan. Yang diganti hanya fragmen parentetis + tambahan klausa; sisa kalimat tidak disentuh.

### 3.1 ID — LAMA (2 kemunculan: HTML statis + kamus ID)

```
(daftar pasangan surah Islahi; isi kaitan Tanasuq (kaitan 113–114 kini sudah diekstrak); pembagian ayat dalam-surah pada hierarki Cuypers) tetap <b>DRAF</b> sebagaimana dicatat pada tiap lapisan.
```

### 3.2 ID — BARU

```
(isi kaitan Tanasuq (kaitan 113–114 kini sudah diekstrak); pembagian ayat dalam-surah pada hierarki Cuypers) tetap <b>DRAF</b> sebagaimana dicatat pada tiap lapisan — sedangkan daftar pasangan surah Islahi kini <b>TERVALIDASI sebagai atribusi edisi Inggris</b> (41 pasangan eksplisit + 7 suplemen; §9A butir 34), dengan delapan pasangan “tersirat” Mir tetap DRAF sebagai pasangan (LINK; §9A butir 35).
```

### 3.3 EN — LAMA (1 kemunculan: kamus EN)

```
(Islahi's surah-pair list; the content of Tanasuq's links (the 113–114 link now extracted); the within-surah verse divisions in Cuypers' hierarchy) remain <b>DRAFT</b>, as recorded on each layer.
```

### 3.4 EN — BARU

```
(the content of Tanasuq's links (the 113–114 link now extracted); the within-surah verse divisions in Cuypers' hierarchy) remain <b>DRAFT</b>, as recorded on each layer — while Islahi's surah-pair list is now <b>VALIDATED as English-edition attribution</b> (41 explicit pairs + 7 supplements; §9A item 34), with Mir's eight “implied” pairs still DRAFT as pairs (LINK; §9A item 35).
```

### 3.5 AR — LAMA (1 kemunculan: kamus AR)

```
(قائمة أزواج سور الإصلاحي؛ ومضمون روابط التناسق (رابطة 113–114 استُخرجت الآن)؛ وتقسيمات الآيات داخل السور في تسلسل كويبرس) تبقى <b>مسودة</b> كما هو مدوّن في كل طبقة.
```

### 3.6 AR — BARU

```
(ومضمون روابط التناسق (رابطة 113–114 استُخرجت الآن)؛ وتقسيمات الآيات داخل السور في تسلسل كويبرس) تبقى <b>مسودة</b> كما هو مدوّن في كل طبقة — بينما قائمة أزواج سور الإصلاحي الآن <b>موثّقة بنسبة الترجمة الإنجليزية</b> (41 زوجًا صريحًا + 7 تكميليات؛ البند 34 من §9A)، مع بقاء الأزواج «الضمنية» الثمانية عند مير مسودةً كأزواج (روابط؛ البند 35 من §9A).
```

---

## 4. ENTRI C — Catatan kaki Bagian 3 (`layFoot`): kalimat Lapisan 1

Alasan: kalimat lama menyebut "yang tetap DRAF di dalamnya: daftar pasangan (41 eksplisit + 8 tersirat + 3 pelengkap) sampai diekstrak surah-demi-surah, 12 surah tak terjelaskan, dan kelompok Farahi (9 kelompok)". Setelah butir 34–35, daftar pasangan + koreksi Mir masuk, dan yang tetap DRAF hanya delapan pasangan "tersirat" + kelompok Farahi. Yang diganti hanya kalimat Lapisan 1 (dari "yang tetap DRAF di dalamnya:" sampai "kelompok Farahi (9 kelompok)."); kalimat-kalimat lain `layFoot` tidak disentuh.

### 4.1 ID — LAMA (2 kemunculan: HTML statis + kamus ID)

```
yang tetap DRAF di dalamnya: daftar pasangan (41 eksplisit + 8 tersirat + 3 pelengkap) sampai diekstrak surah-demi-surah, 12 surah tak terjelaskan, dan kelompok Farahi (9 kelompok).
```

### 4.2 ID — BARU

```
di dalamnya kini TERVALIDASI sebagai atribusi edisi Inggris: daftar pasangan (41 eksplisit + 7 suplemen; §9A butir 34) — dengan catatan (a)–(d) pada kartu — serta koreksi terhadap daftar Mir (§9A butir 35): 109–110 bukan pasangan eksplisit (LINK, tetap DRAF sebagai pasangan), 4–5 ditolak sebagai pasangan, 65–66 suplemen bersama QS 64, 56–57 pasangan eksplisit, QS 63 suplemen QS 62 dan QS 83 suplemen QS 82, dan kedua belas surah “tak terjelaskan” Mir semuanya memiliki relasi primer; yang tetap DRAF di dalamnya: delapan pasangan “tersirat” Mir sebagai pasangan (LINK) dan kelompok Farahi (9 kelompok).
```

### 4.3 EN — LAMA (1 kemunculan: kamus EN)

```
what remains DRAFT within it: the pair list (41 explicit + 8 implicit + 3 complementary) until extracted surah by surah, the 12 unexplained surahs, and Farahi's groups (9 groups).
```

### 4.4 EN — BARU

```
within it the pair list is now VALIDATED as English-edition attribution (41 explicit pairs + 7 supplements; §9A item 34) — with notes (a)–(d) on the card — together with the corrections to Mir's list (§9A item 35): 109–110 are not an explicit pair (LINK, still DRAFT as a pair), 4–5 are rejected as a pair, 65–66 are joint supplements of QS 64, 56–57 are an explicit pair, QS 63 is a supplement of QS 62 and QS 83 a supplement of QS 82, and all twelve of Mir's “unexplained” surahs have a primary relation; what remains DRAFT within it: Mir's eight “implied” pairs as pairs (LINK) and Farahi's groups (9 groups).
```

### 4.5 AR — LAMA (1 kemunculan: kamus AR)

```
ويبقى مسودة فيها: قائمة الأزواج (41 صريحة + 8 ضمنية + 3 تكميلية) حتى تُستخرج سورةً سورة، والسور الـ12 غير المشروحة، ومجموعات الفراهي (9 مجموعات).
```

### 4.6 AR — BARU

```
وفيها الآن قائمة الأزواج موثّقة بنسبة الترجمة الإنجليزية (41 زوجًا صريحًا + 7 تكميليات؛ البند 34 من §9A) — مع الملاحظات (أ)–(د) في البطاقة — مع تصحيحات قائمة مير (البند 35 من §9A): 109–110 ليسا زوجًا صريحًا (رابط فقط، ويبقى مسودة كزوج)، و4–5 مرفوضان كزوج، و65–66 تكميليتان معًا لسورة 64، و56–57 زوج صريح، وسورة 63 تكميلية لسورة 62 وسورة 83 تكميلية لسورة 82، والسور الـ12 «غير المشروحة» عند مير لكل منها علاقة أولية؛ ويبقى مسودة فيها: الأزواج «الضمنية» الثمانية عند مير كأزواج (روابط) ومجموعات الفراهي (9 مجموعات).
```

---

## 5. ENTRI D — Daftar rujukan (`note2`): kalimat daftar pasangan dalam butir Islahi

Ditemukan saat verifikasi: butir Islahi dalam daftar "Sumber rujukan" (`note2`, Bagian 4 — HTML statis baris ~1096 + kamus ID/EN/AR) juga menyebut daftar pasangan sebagai DRAF. Yang diganti hanya KALIMAT tentang daftar pasangan di dalam butir itu; sisa butir (Foreword, batas kelompok, Mir sebagai jalur label lama) tidak disentuh. Perhatian: string `note2` utuh ±16 ribu karakter per bahasa — JANGAN ganti seluruh string; ganti hanya fragmen kalimat di bawah (unik di dalam `note2`).

### 5.1 ID — LAMA (2 kemunculan: HTML statis + kamus ID)

```
Daftar pasangan (41 eksplisit + 8 tersirat + 3 pelengkap), 12 surah tak terjelaskan (46, 47, 48, 54, 55, 56, 57, 60, 63, 64, 83, 84), kelompok Farahi (9 kelompok), dan 5 fase Kelompok VII (elaborasi Ghamidi, <i>Al-Bayan</i>) tetap DRAF.
```

### 5.2 ID — BARU

```
Daftar pasangan kini TERVALIDASI sebagai atribusi edisi Inggris (41 eksplisit + 7 suplemen; §9A butir 34) — dengan koreksi terhadap daftar Mir (§9A butir 35): 109–110 bukan pasangan eksplisit, 4–5 ditolak, 65–66 suplemen bersama QS 64, 56–57 eksplisit, QS 63 suplemen QS 62 dan QS 83 suplemen QS 82; delapan pasangan “tersirat” Mir tetap DRAF sebagai pasangan (LINK); kelompok Farahi (9 kelompok) dan 5 fase Kelompok VII (elaborasi Ghamidi, <i>Al-Bayan</i>) tetap DRAF.
```

### 5.3 EN — LAMA (1 kemunculan: kamus EN)

```
The pair list (41 explicit + 8 implied + 3 complementary), the 12 unexplained surahs (46, 47, 48, 54, 55, 56, 57, 60, 63, 64, 83, 84), Farahi's groups (9 groups), and the 5 phases of Group VII (Ghamidi's elaboration, <i>Al-Bayan</i>) remain DRAFT.
```

### 5.4 EN — BARU

```
The pair list is now VALIDATED as English-edition attribution (41 explicit pairs + 7 supplements; §9A item 34) — with the corrections to Mir's list (§9A item 35): 109–110 are not an explicit pair, 4–5 are rejected, 65–66 are joint supplements of QS 64, 56–57 are an explicit pair, QS 63 is a supplement of QS 62 and QS 83 a supplement of QS 82; Mir's eight “implied” pairs remain DRAFT as pairs (LINK); Farahi's groups (9 groups) and the 5 phases of Group VII (Ghamidi's elaboration, <i>Al-Bayan</i>) remain DRAFT.
```

### 5.5 AR — LAMA (1 kemunculan: kamus AR)

```
وقائمة الأزواج (41 صريحة + 8 ضمنية + 3 تكميلية) والسور الـ12 غير المشروحة (46، 47، 48، 54، 55، 56، 57، 60، 63، 64، 83، 84) ومجموعات الفراهي (9 مجموعات) ومراحل المجموعة VII الخمس (تطوير الغامدي، <i>Al-Bayan</i>) تبقى مسودة.
```

### 5.6 AR — BARU

```
وقائمة الأزواج الآن موثّقة بنسبة الترجمة الإنجليزية (41 زوجًا صريحًا + 7 تكميليات؛ البند 34 من §9A) — مع تصحيحات قائمة مير (البند 35 من §9A): 109–110 ليسا زوجًا صريحًا، و4–5 مرفوضان، و65–66 تكميليتان معًا لسورة 64، و56–57 زوج صريح، وسورة 63 تكميلية لسورة 62 وسورة 83 تكميلية لسورة 82؛ والأزواج «الضمنية» الثمانية عند مير تبقى مسودة كأزواج (روابط)؛ ومجموعات الفراهي (9 مجموعات) ومراحل المجموعة VII الخمس (تطوير الغامدي، <i>Al-Bayan</i>) تبقى مسودة.
```

---

## 6. Verifikasi pada salinan (dilakukan 2026-12-01, salinan `/tmp/index-test-islahi.html`)

Semua perintah verifikasi exit-code-safe (`grep -c ... || true`):

| Pemeriksaan | Hasil |
|---|---|
| Salinan mutakhir: `ringkasan lab — DRAF` | 226 kemunculan pada 114 baris |
| String LAMA §2.1 (ID lay1) | 2 kemunculan sebelum edit → 0 sesudah edit |
| String LAMA §2.3 (EN lay1) | 1 kemunculan sebelum edit → 0 sesudah edit |
| String LAMA §2.5 (AR lay1) | 1 kemunculan sebelum edit → 0 sesudah edit |
| String BARU §2.2 / §2.4 / §2.6 | 2 / 1 / 1 kemunculan sesudah edit |
| String LAMA §3.1 / §3.3 / §3.5 (laySub) | 2 / 1 / 1 sebelum edit → 0 sesudah edit |
| String BARU §3.2 / §3.4 / §3.6 | 2 / 1 / 1 sesudah edit |
| String LAMA §4.1 / §4.3 / §4.5 (layFoot) | 2 / 1 / 1 sebelum edit → 0 sesudah edit |
| String BARU §4.2 / §4.4 / §4.6 | 2 / 1 / 1 sesudah edit |
| String LAMA §5.1 / §5.3 / §5.5 (note2) | 2 / 1 / 1 sebelum edit → 0 sesudah edit |
| String BARU §5.2 / §5.4 / §5.6 | 2 / 1 / 1 sesudah edit |
| Frasa usang sesudah edit: `41 eksplisit + 8 tersirat + 3 pelengkap`, `41 explicit + 8 implied + 3 complementary`, `41 صريحة + 8 ضمنية + 3 تكميلية`, `12 surah tak terjelaskan`, `the 12 unexplained surahs`, `baru 1 pasangan dicek verbatim`, `only 1 pair has been checked verbatim` | 0 kemunculan di semua bahasa |
| `Farahi–Islahi` sesudah edit | 2 kemunculan — keduanya LARANGAN yang sudah ada di catatan model QS 51 (§9A butir 26: "label 'Farahi–Islahi' TIDAK BOLEH dipakai untuk QS 51"), bukan pemakaian label; tidak disentuh |
| String baru TIDAK mengandung tanda kutip lurus `"` | lolos (hanya kutip kurva “ ” « ») |
| `layBadge`, hitungan `111 model`, `lay1h`, `lay1src`, `lay1viz` | tidak berubah (0 edit) |
| Keseimbangan tag `<li>` pada `lay1` (dihitung di dalam string `lay1` saja) | 4 butir sebelum edit → 6 butir sesudah edit (1 Isi + 1 Status + 3 baru + 1 Bukan cincin), seimbang |

---

## 7. Ambiguitas & catatan terbuka (untuk parent — BUKAN pemblokir)

1. **Teks standar masih bertuliskan "DIAJUKAN".** `standar-korpus.md` §9A butir 34–35 (baris 348–389) masih berbunyi "DIAJUKAN 2026-12-01, menunggu keputusan pengguna" — padahal tugas ini menyatakan pengguna sudah MENYETUJUI keduanya 2026-12-01 14:13 PST. Payload ini mengasumsikan persetujuan itu benar; parent sebaiknya memperbarui status butir 34–35 di standar menjadi DISETUJUI/dicatat (dengan tanggal keputusan) saat menerapkan payload, atau mengonfirmasi ulang bila persetujuan itu belum final.
2. **Penomoran lapisan usang di `layFoot` (SUDAH ADA, di luar ruang lingkup).** Kalimat pertama `layFoot` menyebut "Lapisan 2 (Tanasuq), 3 (Marasid), 4 (hierarki Cuypers), dan 5 (rantai al-Biqa'i QS 81–86)" — padahal `laySub` yang sama menyebut Lapisan 6 = rantai al-Gharnathi dan Lapisan 7 = pasangan al-Biqa'i 19↔42, dan kartu Layer 5 yang sebenarnya adalah rantai al-Biqa'i QS 81–86 (bukan "Lapisan 5" dalam penomoran 7 lapisan). Ini inkonsistensi yang sudah ada sebelum payload ini dan TIDAK disentuh di sini (di luar butir 34–35) — dicatat agar tidak dikira payload ini yang menimbulkan.
3. **AR: arah panah suplemen dihindari.** Dalam daftar suplemen AR (§2.6) dipakai rumusan kata ("4 تكميلية لـ3") bukan panah →/←, untuk menghindari ambiguitas arah baca RTL. Bila parent menghendaki panah, ganti dengan pola yang sama di ketiga daftar suplemen AR (§2.6 saja; §4.6 sudah memakai rumusan kata).
4. **Cross-check Gemini belum dijalankan.** Prompt cross-check disiapkan terpisah (`hidden_files/prompt-crosscheck-gemini-fase3-islahi.md`, 25 butir). Urutan yang diinstruksikan tugas: cross-check dulu, penerapan via `artifact.edit` sesudahnya. Payload ini tidak bergantung pada hasil cross-check (keputusan pengguna sudah ada), tetapi bila cross-check menemukan TIDAK COCOK, parent perlu menahan penerapan dan membawa temuan itu ke pengguna.
5. **Tidak ada perubahan pada mind map / Bagian 4.** Daftar pasangan tidak tampil di mind map maupun tabel Lapis Validasi Bagian 4 (khusus 111 model cincin) — konsisten dengan `layFoot` yang menyatakan lapisan tidak tampil di tabel Bagian 4. Bila parent menghendaki cabang mind-map untuk pair-list, itu keputusan terpisah.
