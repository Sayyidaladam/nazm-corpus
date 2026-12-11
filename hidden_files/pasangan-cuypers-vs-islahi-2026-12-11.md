# Pasangan antar-surah Cuypers 2018 vs L1 Islahi — analisis + rancangan anotasi

**Tanggal:** 2026-12-11
**Status: ANALISIS + RANCANGAN — belum diterapkan.** Keputusan pengguna
2026-12-11 (Gelombang 17 Q2): pasangan Cuypers sebagai anotasi modelNote
+ cek tumpang tindih vs L1 Islahi, BUKAN model pasangan baru. Berkas ini
tidak mengubah prototipe/standar dan tidak ada push karenanya; penerapan
anotasi menyusul sesudah koordinator bookkeeping selesai.

## 1. Bahan

- **Cuypers 2018** (pratinjau Google Books, halaman terlihat saja;
  `bacaan-pratinjau-cuypers2018-2026-12-11.md`): pasangan 85–86, 87–88,
  89–90, 91–92 dalam dua rangkaian paralel 85–88 dan 89–92 (hlm. 71);
  pasangan 105+106, 107+108, 109+110, 111+112 dalam subrangkaian
  105–108 dan 109–112 (hlm. 253). Rasional pasangan baru terbaca untuk
  109–110 (istilah median 109:6 dan 110:2, hlm. 281); rasional tujuh
  pasangan lain menunggu scan ILL.
- **L1 Islahi** (43 pasangan eksplisit TERVALIDASI atribusi + 7 suplemen):
  41 pasangan awal §9A 34 — termasuk 85–86, 87–88, 89–90, 91–92,
  105–106, 107–108 — ditambah 55–56 (§9A 233) dan 109–110 (§9A 236).
  Pasangan 111–112 di sisi Islahi hanya **LINK lemah** (lewat kutipan
  Farahi), tetap DRAF sebagai pasangan (§9A 35 butir 6); QS 111 tetap
  LINK sesudah §9A 236.

## 2. Perbandingan per pasangan

| Pasangan Cuypers | Di L1 Islahi? | Penilaian |
|---|---|---|
| 85–86 | Ya, eksplisit (§9A 34) | **Sama** — dua sumber independen sepakat |
| 87–88 | Ya, eksplisit (§9A 34; juga saksi badan-teks 87→88, §9A 233) | **Sama** |
| 89–90 | Ya, eksplisit (§9A 34) | **Sama** |
| 91–92 | Ya, eksplisit (§9A 34) | **Sama** |
| 105+106 | Ya, eksplisit (§9A 34) | **Sama** |
| 107+108 | Ya, eksplisit (§9A 34) | **Sama** |
| 109+110 | Ya, TERVALIDASI §9A 236 (satu-sisi dari QS 110) | **Sama** — dan rasional Cuypers (median 109:6/110:2) memberi dasar kedua yang independen |
| 111+112 | Tidak — hanya LINK lemah DRAF (§9A 35) | **Baru di sisi Cuypers** — satu-satunya pasangan Cuypers tanpa pasangan L1; tidak bertentangan, status Islahi-nya memang belum pasangan |

**Bertentangan: tidak ada.** Tidak satu pun pasangan Cuypers memotong
pasangan L1 (mis. 86–87 atau 106–107 tidak diusulkan siapa pun).
7 dari 8 pasangan identik; 1 (111–112) tambahan Cuypers atas LINK lemah
Islahi. Kesepakatan ini sendiri temuan yang layak dicatat: pengelompokan
Juz 'Amma akhir menurut Cuypers 2018 dan Islahi konvergen hampir penuh.

Yang **baru dan belum ada padanannya di L1** adalah tingkat di atas
pasangan: rangkaian 85–88 / 89–92 dan subrangkaian 105–108 / 109–112.
L1 tidak mengelompokkan pasangan menjadi rangkaian; ini lapisan
pengelompokan Cuypers tersendiri. Dicatat sebagai anotasi, bukan model,
sesuai keputusan Q2; putusan desain lapisan sesudah scan ILL.

Catatan kejujuran: kesamaan pasangan tidak berarti kesamaan rasional.
Rasional Islahi (singkat→rinci, premis→pemenuhan) dan rasional Cuypers
(istilah median, kesinambungan komposisi) berbeda jenis; anotasi harus
menyatakan keduanya terpisah, bukan meleburkannya jadi satu klaim.

## 3. Status anotasi yang sudah ada (§9A 256)

Sudah tercatat di modelNote: pasangan 85–86 pada `buruj` + `tariq`,
89–90 pada `fajr`, 91–92 pada `shams`, 109+110 pada `nasr`.
Belum tercatat: sisi QS 87, 88, 90, 92, 105, 106, 107, 108, 109,
111, 112. Rancangan di §4 hanya untuk yang belum tercatat, agar tidak
duplikasi. Kunci model di bawah dari standar; **verifikasi kunci persis
dan anchor dari live sebelum menerapkan** (khusus `fil`, `quraysh`,
`kawthar` — disebut di laporan persiapan tanpa kunci terverifikasi di
berkas ini).

## 4. Rancangan teks anotasi siap terap (belum diterapkan)

Pola kalimat mengikuti label kejujuran §9A 256. Satu templat per
pasangan; terapkan pada model utama surah terkait (dan variannya hanya
bila modelNote varian memang membahas pasangan — putuskan saat penerapan,
jangan duplikasi membabi buta).

### 4.1 Pasangan yang sama dengan L1 (87–88, sisi 90, sisi 92, 105+106, 107+108, sisi 109)

**ID** (contoh 87–88; ganti nomor/halaman per pasangan):
> Pasangan antar-surah: Cuypers 2018 mengelompokkan QS 87–88 sebagai
> pasangan dalam rangkaian 85–88 (hlm. 71; dibaca dari pratinjau Google
> Books, halaman terlihat saja; teks penuh menunggu scan ILL) — sama
> dengan pasangan eksplisit Islahi L1 87–88. Rasional Cuypers untuk
> pasangan ini belum terbaca (menunggu scan).

**EN:**
> Sūrah pairing: Cuypers 2018 groups Q 87–88 as a pair within the
> 85–88 sequence (p. 71; read from the Google Books preview, visible
> pages only; full text awaiting the ILL scan) — the same as Islahi's
> explicit L1 pair 87–88. Cuypers' rationale for this pair has not yet
> been read (awaiting the scan).

**AR:**
> الاقتران بين السور: يجمع كويبرز 2018 السورتين 87–88 زوجًا ضمن سلسلة
> 85–88 (ص 71؛ قُرئ من معاينة Google Books، الصفحات الظاهرة فقط؛ النص
> الكامل بانتظار نسخة الإعارة بين المكتبات) — وهو الزوج الصريح نفسه عند
> إصلاحي في الطبقة L1. تعليل كويبرز لهذا الزوج لم يُقرأ بعد (بانتظار
> النسخة).

Variasi per pasangan:
- Sisi QS 90 (model `balad`): pasangan 89–90, rangkaian 89–92, hlm. 71;
  sisi QS 89 sudah tercatat di `fajr`.
- Sisi QS 92 (model `layl`): pasangan 91–92, rangkaian 89–92, hlm. 71;
  sisi QS 91 sudah tercatat di `shams`.
- 105+106 (model QS 105 `fil` + QS 106 `quraysh`): subrangkaian
  105–108, hlm. 253. Catatan tambahan yang jujur: kesatuan 105+106 juga
  didukung Rozov 2022 (§9A 249) — tiga sumber, rasional berbeda.
- 107+108 (model QS 107 `maun` + QS 108 `kawthar`): subrangkaian
  105–108, hlm. 253.
- Sisi QS 109 (model `kafirun`): pasangan 109+110, subrangkaian
  109–112, hlm. 253; rasional Cuypers terbaca: istilah median 109:6 dan
  110:2 (hlm. 281) — kalimat terakhir templat diganti fakta itu; sisi
  QS 110 sudah tercatat di `nasr`.

### 4.2 Pasangan baru 111+112 (model QS 111 `masad` + QS 112 `ikhlas`/`ikhlasCuypers`)

**ID:**
> Pasangan antar-surah: Cuypers 2018 mengelompokkan QS 111+112 sebagai
> pasangan dalam subrangkaian 109–112 (hlm. 253; dibaca dari pratinjau
> Google Books, halaman terlihat saja; teks penuh menunggu scan ILL).
> Di sisi Islahi, 111–112 hanya LINK lemah (lewat kutipan Farahi),
> tetap DRAF sebagai pasangan — pasangan ini tambahan Cuypers, bukan
> pasangan L1. Rasional Cuypers belum terbaca (analisis QS 111–112 di
> hlm. 282–300, tidak terlihat di pratinjau).

**EN:**
> Sūrah pairing: Cuypers 2018 groups Q 111+112 as a pair within the
> 109–112 sub-sequence (p. 253; read from the Google Books preview,
> visible pages only; full text awaiting the ILL scan). On Islahi's
> side, 111–112 is only a weak LINK (via a Farahi quotation), still
> DRAFT as a pair — this pairing is Cuypers' addition, not an L1 pair.
> Cuypers' rationale has not yet been read (the Q 111–112 analyses at
> pp. 282–300 are not visible in the preview).

**AR:**
> الاقتران بين السور: يجمع كويبرز 2018 السورتين 111+112 زوجًا ضمن
> السلسلة الفرعية 109–112 (ص 253؛ قُرئ من معاينة Google Books، الصفحات
> الظاهرة فقط؛ النص الكامل بانتظار نسخة الإعارة بين المكتبات). أما عند
> إصلاحي فالعلاقة 111–112 مجرد رابط ضعيف (عبر نقل عن الفراهي)، وتبقى
> مسودة بوصفها زوجًا — فهذا الاقتران إضافة من كويبرز، لا زوج في الطبقة
> L1. تعليل كويبرز لم يُقرأ بعد (تحليلا السورتين 111–112 في ص 282–300
> غير ظاهرين في المعاينة).

## 5. Yang belum terverifikasi

- Rasional Cuypers untuk 7 dari 8 pasangan (menunggu scan ILL dua bab).
- Kunci model persis QS 105/106/107/108 dan anchor modelNote live untuk
  semua sasaran anotasi — verifikasi saat penerapan.
- Apakah rangkaian/subrangkaian Cuypers layak jadi lapisan peta
  tersendiri — putusan desain sesudah scan, bukan di berkas ini.
- Teks AR rancangan adalah komposisi lab; periksa gaya AR modelNote
  live sebelum menerapkan.
