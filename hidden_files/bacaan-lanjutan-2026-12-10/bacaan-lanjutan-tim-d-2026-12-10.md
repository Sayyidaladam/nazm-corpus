# Laporan Tim D — Bacaan Lanjutan QS 108 (+ bonus QS 105/111)

- **Tanggal:** 10 Desember 2026
- **Tim:** D (QS 108 Kawthar + bonus QS 105 Fil, QS 111 Lahab)
- **Sifat:** Riset saja. TIDAK ada perubahan model, standar, atau prototipe. Tidak ada ILL. Tidak ada kontak dengan siapa pun. Tidak ada kueri OpenAlex/Semantic Scholar.
- **Direktori kerja:** `~/workspace/goals/qur-an-corpus-lab/hidden_files/bacaan-lanjutan-2026-12-10/`

## Ringkasan hasil

| # | Teks | Surah | Putusan | Kandidat P-01? |
|---|------|-------|---------|----------------|
| 1 | Sadeqi, Naghizadeh & Tabatabaei 2015 (Halliday) | QS 108 | **tidak dapat dibandingkan** | Bukan |
| 2 | Morami & Aziz Moradi 2017 (formalisme) | QS 108 | **berbeda** | Bukan |
| 3 | Rohman, Kharomen & Muhammad 2026 | QS 105 | **berbeda** | Bukan |
| 4 | Syafirin 2024 (Barthes) | QS 111 | **tidak dapat dibandingkan** | Bukan |

**Hasil utama: 0 kandidat P-01 dari 4 teks.** Tidak satu pun dari keempat teks mengusulkan skema cincin/cermin yang cocok dengan prototipe HO. Tidak satu pun juga secara eksplisit menolak skema cincin (tidak ada putusan "bertentangan") — keempatnya hanya tidak membahas pembagian ayat berbentuk cincin/cermin sama sekali.

**Jawaban pertanyaan kunci (Morami): "pusat semantis" adalah TEMATIS, bukan struktural.** Yang disebut "مرکزیت معنایی" (markaziyyat-e maʿnāyī) adalah pasangan oposisi tematis **امتداد نسل** (kelanjutan keturunan Nabi) vs **قطع نسل** (terputusnya keturunan) — isi ay. 1–2 vs ay. 3. Artikel itu TIDAK menunjuk ay. 2 sebagai poros cincin dan TIDAK mengusulkan skema A/B/A′. Pembagiannya justru biner: ay. 1–2 sebagai satu kutub vs ay. 3 sebagai kutub lawan.

## Tautan yang dicoba + status

| Tautan (verbatim dari brief) | Status |
|---|---|
| https://www.ensani.ir/fa/article/download/348990 | OK (HTTP 200) — PDF 311.976 byte, 22 hlm. |
| https://www.ensani.ir/fa/article/download/372205 | OK (HTTP 200) — PDF 329.896 byte, 17 hlm. |
| https://journals2.ums.ac.id/qist/article/download/14619/5359 | OK (HTTP 200) — PDF 514.148 byte, 20 hlm. |
| http://journal.sadra.ac.id/ojs/index.php/tanzil/article/download/352/234 | OK (HTTP 200) — PDF 721.148 byte, 20 hlm. |

Keempat PDF diunduh langsung dari situs penerbit/jurnal (bukan salinan pihak ketiga), jadi tidak ada caveat provenansi salinan pihak ketiga untuk keempat teks ini.

## Metode baca

- `pdftotext -layout` untuk keempat PDF. Morami, Fil, dan Lahab terekstraksi bersih dan dibaca penuh dari teks hasil ekstraksi.
- **Halliday 2015: ekstraksi rusak** (font Persia berkode kustom — persis seperti dicatat laporan basis data 2026-12-10). Solusi: seluruh 22 halaman di-render ke PNG (`pdftoppm -png -r 150`) dan dibaca secara visual satu per satu (`png-halliday/halliday-01.png` s.d. `halliday-22.png`).
- Gambar pada artikel Fil (Figure 1, hlm. 333; Figure 2, hlm. 336) tidak termuat dalam ekstraksi teks, jadi halaman PDF 9 dan 12 di-render ke PNG dan dibaca visual (`png-fil/fig1-09.png`, `png-fil/fig2-12.png`).
- Pencarian web tambahan hanya untuk verifikasi status peer-review kedua artikel Persia di ensani.ir (keduanya terdaftar sebagai "مقاله علمی وزارت علوم" — artikel ilmiah Kementerian Ilmu Pengetahuan Iran).

---

## 1) QS 108 — Sadeqi, Naghizadeh & Tabatabaei 2015 (Halliday)

### Sitasi lengkap

> علی صادقی، حسن نقی‌زاده، سید محمد کاظم طباطبایی، «تفسیر ساختاری سوره کوثر بر پایه نظریه زبان‌شناسی نقش‌گرای نظام‌مند هلیدی»، *فصلنامه علمی ـ پژوهشی مطالعات تفسیری* (Commentary Studies), tahun 6, musim panas 1394/2015, no. 22, hlm. 45–66.
> Ali Sadeqi (mahasiswa doktoral, Universitas Ferdowsi Mashhad — penulis korespondensi), Hasan Naghizadeh (dosen), Seyyed Mohammad Kazem Tabatabaei (profesor). Diterima 1393/1/16; disetujui 1393/9/12. Kata kunci: سوره کوثر، تفسیر ساختاری، زبان‌شناسی نقش‌گرا، نظریه نقش‌گرای نظام‌مند هلیدی.
> DOI: **tidak tercantum dalam PDF — belum terverifikasi.**

### Yang dibaca

- PDF 22 halaman (hlm. jurnal 45–66), dibaca **penuh secara visual** dari 22 render PNG (ekstraksi `pdftotext` rusak total: huruf Persia menjadi kode-kode tak terbaca; berkas `kawthar-halliday-2015.txt` 1.338 baris dipertahankan hanya sebagai arsip ekstraksi yang gagal).
- Struktur artikel: abstrak → طرح مسئله (permasalahan) → کلیات سوره (nama surah, waktu/tempat turun, asbab nuzul — ʿĀṣ bin Wāʾil menyebut Nabi "abtar") → بافت فرهنگی سوره → بافت موقعیتی سوره (gagasan, pelaku, cara wacana) → فرانقش تجربی / ساختار تعدی (metafungsi eksperiensial, sistem transitivitas) → فرانقش بینافردی / ساختار وجهی (metafungsi interpersonal, struktur mood) → فرانقش متنی (metafungsi tekstual: ساخت مبتدا خبری = Tema–Rema; ساخت اطلاعی = struktur informasi; انسجام = kohesi) → نتیجه (kesimpulan 8 butir) → منابع.

### Skema verbatim

**Tidak ada skema pembagian ayat (tidak ada A/B/A′).** Yang ada adalah tabel-tabel analisis klausa, bukan skema surah:

- **Tabel 1 (hlm. 51), "فرایندهای ساخت تعدی":** 7 proses (verba) dalam surah: ابتدأ (verbal), رحم ×2 (material, dari basmalah), أعطی (material), صلّ (behavioral), انحر (behavioral), کان (relational). Statistik: 57% proses utama, 43% proses cabang; proses material 43%.
- **Tabel 2–6 (hlm. 55), "ساخت وجهی بندها":** analisis mood per klausa — basmalah; بند ۲: إنا أعطیناک الکوثر; بند ۳: فصلّ لربک; بند ۴: وانحر; بند ۵: إنّ شانئک هو الأبتر. Jadi artikel menghitung **5 klausa** (basmalah + 4 klausa isi), bukan 3 ayat.
- **Struktur informasi (hlm. 60):** dua hal terpenting: (1) امتنان (anugerah) kepada Nabi lewat pemberian Kawthar dan keabadiannya; (2) keharusan syukur atas nikmat itu.

Kutipan kunci (abstrak, hlm. 45):

> «نگارندگان در این پژوهش، با بهره‌گیری از نظریه زبان‌شناختی هلیدی، سوره کوثر را تفسیر نموده‌اند و با استفاده از ابزاری چون بافت و متغیرهای بافتی، فرانقش تجربی و ساختار تعدی، فرانقش بینافردی و ساختار وجهی، فرانقش متنی و ساختار صوری و اطلاعاتی متن، نکات معناشناسی جدیدی را درباره سوره کوثر به دست داده‌اند.»

Kesimpulan butir 6 (hlm. 65) — satu-satunya pernyataan tentang "pesan terpenting" surah:

> «از نظر ساخت اطلاعی، مهمترین پیام گوینده در این سوره، در آیة نخست آمده و آن جاودانگی پیامبر در پرتو اعطای کوثر است که مبتدای متن قرار گرفته است و بندهای بعدی به‌عنوان خبر، پس از آن آمده‌اند.»

Kesimpulan butir 1 (hlm. 63) menyinggung ilmu munasabat, tetapi hanya sebagai latar, tanpa mengusulkan skema:

> «از دیرباز تاکنون ساختار و انسجام آیات مورد توجه مفسران بوده و در علم مناسبات، شکل ارتباط‌های بین آیه‌ای مورد بررسی قرار گرفته است.»

### Perbandingan vs prototipe HO kawthar (A 1 / B 2 pusat / A′ 3)

| Aspek | Prototipe HO | Halliday 2015 |
|---|---|---|
| Pembagian ayat | 1 / 2 / 3 (cincin) | Tidak ada pembagian ayat; analisis per klausa (5 klausa) |
| Pusat | Ay. 2 (فصلّ لربک وانحر) | Tidak ada pusat; pesan terpenting justru di ay. 1 (keabadian Nabi lewat Kawthar) |
| Pasangan A ↔ A′ | Ay. 1 ↔ ay. 3 | Tidak ada pasangan cermin; ay. 1 = مبتدا (Tema), klausa berikut = خبر |
| Kerangka | Geometri cincin | Tiga metafungsi Halliday (eksperiensial, interpersonal, tekstual) |

**Catatan resonansi lemah (bukan kesesuaian skema):** artikel menempatkan ay. 1 sebagai "fihrist" (indeks) surah dan ay. 3 sebagai informasi baru tentang musuh (abtar). Ini sejalan dengan intuisi bahwa ay. 1 dan ay. 3 memuat dua kutub isi — tetapi artikel tidak memasangkannya sebagai A/A′ dan tidak memberi peran poros pada ay. 2.

### Penilaian ambang P-01

- Peer-review? **Ya** — jurnal *ilmiah-penelitian* (فصلنامه علمی ـ پژوهشی), terdaftar di ensani.ir sebagai "مقاله علمی وزارت علوم".
- Dibaca penuh? **Ya** — 22/22 halaman, visual.
- Skema cocok? **Tidak** — tidak ada skema pembagian ayat sama sekali.
- **Putusan: tidak dapat dibandingkan.** Analisis metafungsional tingkat klausa; bukan pembanding struktur surah.

---

## 2) QS 108 — Morami & Aziz Moradi 2017 (formalisme)

### Sitasi lengkap

> جلال مرامی و قاسم عزیزی مراد، «خوانشی نو از مکتب فرمالیسم در پرتو رویکرد شکل‌دهی جامعه‌شناسی (پژوهشی زیباشناسانه در حاشیه سوره کوثر)»، *فصلنامه علمی ـ پژوهشی پژوهش‌های ادبی ـ قرآنی* (Universitas Arak), tahun 5, no. 2 (پیاپی 18), musim panas 1396/2017.
> Jalal Morami (dosen, Kelompok Bahasa dan Sastra Arab, Universitas Allameh Tabataba'i) dan Qasem Azizi Moradi (mahasiswa doktoral, penulis korespondensi). Diterima 1395/05/28; disetujui 1396/04/24. Kata kunci: واکاوی زبانی، فرهنگ و زبان، فرمالیست، شکل‌دهی، سوره کوثر.
> **Nomor halaman jurnal belum terverifikasi** (PDF 17 hlm.; nomor halaman jurnal tidak tercetak dalam berkas yang diunduh). DOI: **tidak tercantum dalam PDF — belum terverifikasi.**

### Yang dibaca

- PDF 17 halaman, dibaca **penuh** dari ekstraksi `pdftotext -layout` (`kawthar-morami-2017.txt`, 501 baris — ekstraksi bersih, huruf Persia terbaca; perlu dicatat berkas ini memakai bentuk presentasi Unicode Arab sehingga pencarian teks polos dengan huruf Persia standar tidak cocok — bukan berarti isinya rusak).
- Struktur: چکیده (abstrak) → مقدمه → فرضیه → اهمیت پژوهش → پیشینه → وجه غالب و ایجاد مرکزیت معنایی (teori وجه غالب / "dominant" Jakobson) → فرمالیست، متن و جامعه → فرمالیست و رویکرد شکل‌دهی هنر → واکاوی زبانی سوره کوثر (1. تباین و تنش و ایجاد مرکزیت معنایی: الف. فصل و وصل; ب. ضمیر; 2. آشنایی‌زدایی در سطوح مختلف; 3. تباین و تنش دو مقوله اصلی متن: کوثر dan صلاﺓ) → نتیجه → منابع.

### Skema verbatim — PERTANYAAN KUNCI

**Tidak ada skema A/B/A′.** Yang ada adalah diagram فصل/وصل (hlm. 9) dan pembagian biner dua kutub:

> «إنا أعطيناك الكوثر {فــ} صلّ لربك {و} انحر ////// إنّ شانئك {هو} الأبتر»

Analisisnya (hlm. 9–10): ay. 1–2 tersambung oleh huruf ف dan و (وصل), sedangkan ay. 3 terputus tanpa penghubung (فصل). Dari sini artikel menurunkan dua kategori makna yang saling bertentangan:

- وصل + ضمیر متصل (ay. 1–2) → «امتداد نسل مخاطب» (kelanjutan keturunan sang مخاطب/Nabi);
- فصل + ضمیر فصل «هو» (ay. 3) → «قطع نسل» (terputusnya keturunan).

Kutipan kunci (hlm. 10):

> «بنابراین دو مقوله "قطع و امتداد نسل" وجه غالب معنایی این متن به شمار می‌رود»

Abstrak (tepat seperti dikutip dalam brief, kini terverifikasi dari teks penuh):

> «مقاله حاضر براساس این رویکرد (فرمالیستی و شکل دهی) به تحلیل و بررسی سوره کوثر می‌پردازد و براساس واکاوی مقوله‌های زبانی، سعی در ایجاد مرکزیت معنایی سوره دارد؛ زیرا این پژوهش، وجه غالب فرهنگ اسلامی را متن می‌داند. در پایان مقاله نشان داده شده که براساس رویکرد فرمالیستی و شکل دهی، وجه مسلط و غالب سوره کوثر، آشنایی زدایی در سطح واژگانی و از حیث محتوایی امتداد نسل پیامبر(ص) است.»

Kesimpulan (hlm. 16) — rumusan paling tegas tentang "pusat":

> «براساس همین سازه‌ها وجه غالب سوره در پرتو تحلیل شکل برونه‌ی متن، امتداد نسل پیامبر(ص) در جزء آغازین سوره و قطع نسل ایشان در جزء پایانی سوره است.»

Hipotesis (hlm. 3) — penulis sadar bacaannya menyimpang dari tafsir mayoritas:

> «وجه غالب سوره کوثر امتداد نسل پیامبر است که این خوانش تقارب زیادی با بیشتر تفاسیر ندارد.»

### Jawaban pertanyaan kunci: tematis, bukan struktural

- "مرکزیت معنایی" (pusat semantis) di sini = **وجه غالب** (dominant, dalam pengertian Jakobson/formalisme Rusia): unsur yang mengorganisasi keseluruhan teks dan memberi kesatuan makna. Isinya adalah oposisi **امتداد نسل vs قطع نسل** — tema yang tersebar di seluruh surah (bagian awal vs bagian akhir), **bukan** satu ayat poros di tengah.
- Ay. 2 (فصلّ لربک وانحر) **tidak pernah** disebut sebagai pusat/poros. Ay. 2 justru digabungkan dengan ay. 1 sebagai satu kutub (وصل, ضمیر متصل → امتداد نسل).
- Pembagian artikel adalah **biner** (ay. 1–2 vs ay. 3), bukan **terner cincin** (1 / 2 / 3). Dalam logika artikel ini, ay. 1 dan ay. 3 adalah dua kutub yang saling menolak, bukan pasangan A/A′ yang saling mencerminkan di sekitar pusat.

### Perbandingan vs prototipe HO kawthar (A 1 / B 2 pusat / A′ 3)

| Aspek | Prototipe HO | Morami 2017 |
|---|---|---|
| Pembagian | 1 / 2 / 3 (cincin, pusat ay. 2) | (1–2) vs (3) — dua kutub berlawanan |
| "Pusat" | Ay. 2 sebagai poros struktural | Tidak ada poros ayat; "pusat" = tema امتداد/قطع نسل |
| Relasi ay. 1 ↔ ay. 3 | Pasangan cermin A ↔ A′ | Dua kutub yang saling menolak (تباین و تنش), bukan cermin |
| Peran ay. 2 | Pusat cincin | Bagian dari kutub pertama (bersama ay. 1) |
| Titik temu | Oposisi ay. 1 (pemberian) vs ay. 3 (abtar) | Oposisi yang sama, tetapi dipahami sebagai تباین (ketegangan) dua kutub, bukan sebagai cincin |

**Catatan:** ada resonansi parsial — kedua model sama-sama melihat ay. 1 dan ay. 3 sebagai dua sisi yang berlawanan (pemberian/kelanjutan vs abtar/terputus). Tetapi pengelompokannya berbeda secara tegas: HO memasangkan 1↔3 dengan 2 sebagai pusat; Morami mengelompokkan 1+2 vs 3 tanpa pusat. Karena itu putusannya "berbeda", bukan "pembanding" apalagi kandidat.

### Penilaian ambang P-01

- Peer-review? **Ya** — jurnal *ilmiah-penelitian* (فصلنامه علمی ـ پژوهشی), terdaftar di ensani.ir sebagai "مقاله علمی وزارت علوم".
- Dibaca penuh? **Ya** — 17/17 halaman, 501 baris ekstraksi.
- Skema cocok? **Tidak** — skema biner tematis, bukan cincin; ay. 2 bukan pusat.
- **Putusan: berbeda.** Bukan kandidat P-01. Berguna sebagai pembanding negatif: menunjukkan bahwa "pusat" dalam literatur Persia tentang Kawthar dapat berarti pusat *tematis* (وجه غالب), bukan pusat *struktural* — peringatan metodologis agar klaim "pusat" dari abstrak Persia tidak langsung dibaca sebagai poros cincin.

---

## 3) QS 105 — Rohman, Kharomen & Muhammad 2026 (bonus)

### Sitasi lengkap

> Taufiqur Rohman, Agus Imam Kharomen, Hayim Muhammad, "Contextualization of the meaning of the story of Ashabul Fil in QS. Al-Fil perspective al-Fann al-Qashāṣī Khalafullah", *QiST: Journal of Quran and Tafseer Studies* 5(1), 2026, hlm. 325–344. DOI: 10.23917/qist.v5i1.14619 (tertera dalam PDF, hlm. 325; sesuai brief).
> Ketiganya dari UIN Walisongo, Semarang. Diterima 12-12-2025; direvisi 15-01-2026; disetujui 15-02-2026; terbit 11-03-2026. CC BY 4.0.

### Yang dibaca

- PDF 20 halaman (hlm. jurnal 325–344), dibaca **penuh** dari ekstraksi `pdftotext -layout` (`fil-rohman-2026.txt`, 848 baris) + 2 halaman gambar dibaca visual (Figure 1 hlm. 333, Figure 2 hlm. 336).
- Struktur: abstrak → pendahuluan → metode → 1. konsep al-fann al-qashāṣī → 2. analisis QS al-Fīl (a. analisis naratif tekstual; b. interpretasi simbolik; c. implikasi teologis; d. relevansi kontemporer) → 3. paradigma baru interpretasi kisah → 4. keterbatasan & riset lanjutan → 5. kontribusi → kesimpulan → bibliografi (50 rujukan).

### Skema verbatim

Struktur dramatis **tiga fase linear** (hlm. 330):

> "The dramatic structure unfolds in three major stages: (1) the emergence of threat, (2) divine intervention, and (3) the destruction of tyranny."

Pemetaan ayat dalam prosa (hlm. 330–332):

- Fase 1, ancaman — **ay. 1**: «Alam tara kayfa faʿala rabbuka bi-aṣḥāb al-fīl» (istifhām taqrīrī, membangun ketegangan naratif).
- Fase 2, intervensi ilahi — **ay. 3**: «wa arsala ʿalayhim ṭayran abābīl» — disebut "the dramatic culmination of the story".
- Fase 3, kehancuran musuh — **ay. 5** (terakhir): «fa-jaʿalahum ka-ʿaṣfin maʾkūl» — disebut "a dramatic climax and a moral resolution".

**Ay. 2 dan ay. 4 tidak dipetakan secara eksplisit** ke fase mana pun dalam prosa. Pola alur dirumuskan ulang (hlm. 333) sebagai: *tanshīʾah* (pengenalan ancaman) → *taḥawwul* (perubahan situasi lewat intervensi Tuhan) → *natījah* (hasil: kehancuran musuh).

Figure 1 (hlm. 333), "Dramatic Structure of QS. al-Fīl" — rantai linear 6 kotak (tanpa nomor ayat dalam gambar):

> THREAT (Arrogant Worldly Power) "Aṣḥāb al-Fīl" → Narrative Tension (istifhām taqrīrī – rhetorical engagement) → DIVINE INTERVENTION "Ṭayran Abābīl" "Ḥijārah min Sijjīl" (Symbol of Divine Power) → MORAL CLIMAX — Divine Justice Operates → DESTRUCTION "Ka ʿAṣfin Maʾkūl" (Symbol of Total Collapse of Arrogance) → THEOLOGICAL MESSAGE — Triumph of Tawḥīd over Tyranny

Figure 2 (hlm. 336) adalah model hermeneutik integratif (tafsir historis + tafsir sastra → pembacaan integratif → relevansi etis kontemporer), bukan skema ayat.

Kesimpulan (hlm. 337) mengulang tiga fase yang sama: "the analysis demonstrates that QS. al-Fīl follows a coherent dramatic pattern consisting of threat, divine intervention, and the destruction of tyranny."

### Perbandingan vs prototipe HO fil (A 1 / D 2 pusat / A′ 3–5)

| Aspek | Prototipe HO | Rohman 2026 |
|---|---|---|
| Bentuk | Cincin, pusat ay. 2 | Linear tiga fase (naratif dramatis) |
| Pusat/klimaks | Ay. 2 (ألم يجعل كيدهم في تضليل) | Klimaks di akhir: intervensi ilahi (ay. 3) lalu kehancuran (ay. 5); v. 5 disebut "dramatic climax and moral resolution" |
| Ay. 1 | A (pembuka) | Fase 1: ancaman |
| Ay. 2 | D (pusat) | Tidak dipetakan eksplisit |
| Ay. 3–5 | A′ (penutup cermin) | Ay. 3 = intervensi (klimaks dramatis); ay. 5 = resolusi; ay. 4 tidak dipetakan |
| Arah gerak | Simetris kembali ke awal | Maju linear: ancaman → intervensi → kehancuran → pesan teologis |

**Penilaian:** struktur yang diusulkan tidak hanya berbeda bentuk (linear vs cincin), tetapi pusat gravitasinya berlawanan arah: HO menaruh pusat di ay. 2 (awal), Rohman menaruh klimaks di ay. 3–5 (akhir). Artikel ini tidak membahas cincin dan tidak menolaknya secara eksplisit — karena itu putusannya "berbeda", bukan "bertentangan".

### Penilaian ambang P-01

- Peer-review? **Ya** — QiST vol. 5 no. 1, 2026, DOI terverifikasi dalam PDF.
- Dibaca penuh? **Ya** — 20/20 halaman + 2 gambar dibaca visual.
- Skema cocok? **Tidak** — skema linear 3 fase; ay. 2 bukan pusat; klimaks di akhir.
- **Putusan: berbeda.** Bukan kandidat P-01.

### Catatan & temuan sampingan

1. **Kekeliruan redaksional dalam artikel (hlm. 326):** pendahuluan menulis «QS Story. Al-Fīl (108:1-5)» — jelas keliru; yang dimaksud QS 105:1–5 (108 adalah al-Kawthar). Dicatat sebagai slip artikel, bukan temuan lab.
2. **Tinjauan pustaka (hlm. 326–327)** menyebut "Haris (2022) conducted a semiotic analysis of QS. al-Fīl verses 1,6" — aneh karena al-Fīl hanya 5 ayat; kemungkinan salah ketik/salah rujuk dalam artikel; tidak diverifikasi lebih lanjut.
3. **Tropong lanjutan (bukan tugas tim ini):** bibliografi butir [20] mengutip V. Rozov, "Revision of Internal Structure and Ordering of the Qur'anic sūras 105 al–Fīl and 106 Quraysh: Structural and Rhetorical Analysis", *International Journal for Oriental Manuscript Research*, hlm. 47–51, DOI 10.31250/1238-5018 — ini tampak seperti kajian struktur QS 105/106 yang sesungguhnya dan layak dibaca tim berikutnya (belum dibaca di sini; DOI disalin dari bibliografi artikel, belum diverifikasi).

---

## 4) QS 111 — Syafirin 2024 (bonus)

### Sitasi lengkap

> Muhammad Syafirin, "The Myth of 'Abū Lahab' in Q.S. al-Masad [111]: 1: Analysis of Roland Barthes' Semiotic Theory", *Tanzil: Jurnal Studi al-Qur'an* 7(1), Oktober 2024, hlm. 39–58. DOI: 10.20871/tjsq.v7i1.352 (tertera dalam PDF, hlm. 39; sesuai brief).
> UIN Sunan Kalijaga Yogyakarta. Diterima 24 Juni 2024; direvisi 24 September 2024; disetujui 30 September 2024. CC BY 4.0.

### Yang dibaca

- PDF 20 halaman (hlm. jurnal 39–58; hlm. 58 kosong — "This Page is Intentionally Left Blank"), dibaca **penuh** dari ekstraksi `pdftotext -layout` (`lahab-syafirin-2024.txt`, 838 baris).
- Struktur: abstrak (EN+ID) → pendahuluan → biografi & perjalanan intelektual Barthes → teori semiotika Barthes → pembacaan semiotik atas Abū Lahab (analisis sistem linguistik; korelasi Abī Lahab ↔ dhāta Lahab; analisis sistem mitologis; latar historis) → kesimpulan → referensi.
- **Cakupan eksplisit: hanya ay. 1** (judul: "[111]: 1"). Ay. 2–3 dikutip seperlunya (terjemahan ay. 1–3 pada hlm. 47; pembahasan jinās ay. 1 ↔ ay. 3 pada hlm. 48). Ay. 4–5 tidak dibahas secara struktural.

### Skema verbatim

**Tidak ada skema pembagian surah (tidak ada A/B/C/B′/A′).** Satu-satunya pengamatan struktural antar-ayat adalah korelasi leksikal jinās (hlm. 48):

> "The connection between the words Abī Lahab in the first verse and dhāta Lahab in the third verse, among others, is the jinās (similarity of words), where Abū Lahab is a simile that aims at taṣgīr (belittling) and taḥqīr (humiliating) just like Abū Jahal which means 'fool'."

> "The mention of Abī Lahab in the first verse is an affirmation of Abū Lahab's doom—and it is proven in history, while the mention of dhāta Lahab in the third verse illustrates the doom he will receive in the hereafter."

Satu-satunya pembagian isi surah (hlm. 51) adalah dua fragmen tematis, tanpa pemetaan ayat:

> "Sūrah Al-Masad can be identified as revolving around two main fragments: first, giving a 'warning' (naẓīr) to mankind in general; second, a strong condemnation of Abū Lahab's attitude."

Diagram 2 (hlm. 50), "The Semiology of 'Abū Lahab'", adalah skema semiotik Barthes dua tingkat (signifier/signified → denotative sign → connotative signified → connotative sign), bukan skema ayat.

Kesimpulan (hlm. 53):

> "Abū Lahab is, in fact, anyone who opposes the truth and is intolerant (radical) towards other groups, not hesitating to carry out offensive resistance to them if it is not in line with his personal or group ideology or political interests."

### Perbandingan vs prototipe HO lahab (A 1 / B 2 / C 3 pusat / B′ 4 / A′ 5)

| Aspek | Prototipe HO | Syafirin 2024 |
|---|---|---|
| Cakupan | Seluruh surah 1–5, cermin 5 segmen | Hanya ay. 1 (dengan singgungan ay. 2–3) |
| Pusat | Ay. 3 (سيصلى نارا ذات لهب) | Tidak ada pusat; ay. 3 hanya dibahas sebagai pasangan jinās dari ay. 1 |
| Pasangan | 1↔5, 2↔4, pusat 3 | Hanya gema leksikal ay. 1 ↔ ay. 3 (jinās لهب), bukan pasangan cermin |
| Ay. 2, 4, 5 | B, B′, A′ | Tidak dibahas secara struktural |

**Catatan:** gema leksikal ay. 1 ↔ ay. 3 (kata لهب) memang ada dalam artikel ini, tetapi fungsinya semiotik (penegasan kebinasaan di dunia vs di akhirat), bukan pasangan cermin dalam struktur 5 segmen. Artikel ini tidak mendukung maupun menolak cermin HO.

### Penilaian ambang P-01

- Peer-review? **Ya** — Tanzil vol. 7 no. 1, 2024, DOI terverifikasi dalam PDF.
- Dibaca penuh? **Ya** — 20/20 halaman (hlm. 58 kosong).
- Skema cocok? **Tidak** — tidak ada skema surah; kajian semiotik satu ayat.
- **Putusan: tidak dapat dibandingkan.** Kajian makna kata "Abū Lahab", bukan struktur surah.

---

## Tabel penilaian ambang P-01 (rekap)

P-01 = kandidat validasi cincin/cermin: (a) peer-review, (b) dibaca penuh, (c) skema ayat cocok dengan prototipe HO.

| Teks | (a) Peer-review | (b) Dibaca penuh | (c) Skema cocok | Putusan |
|---|---|---|---|---|
| Halliday 2015 (QS 108) | Ya (jurnal ilmiah-penelitian) | Ya, 22 hlm. visual | Tidak — tanpa skema ayat | tidak dapat dibandingkan |
| Morami 2017 (QS 108) | Ya (jurnal ilmiah-penelitian) | Ya, 17 hlm. | Tidak — skema biner tematis | berbeda |
| Rohman 2026 (QS 105) | Ya (QiST, DOI ✓) | Ya, 20 hlm. + 2 gambar | Tidak — linear 3 fase, klimaks di akhir | berbeda |
| Syafirin 2024 (QS 111) | Ya (Tanzil, DOI ✓) | Ya, 20 hlm. | Tidak — kajian 1 ayat, tanpa skema | tidak dapat dibandingkan |

## Berkas yang dihasilkan/digunakan (di direktori kerja)

- `kawthar-halliday-2015.pdf` + `kawthar-halliday-2015.txt` (ekstraksi rusak — arsip; baca visual)
- `png-halliday/halliday-01.png` … `halliday-22.png` (22 render visual, 150 dpi)
- `kawthar-morami-2017.pdf` + `kawthar-morami-2017.txt` (501 baris)
- `fil-rohman-2026.pdf` + `fil-rohman-2026.txt` (848 baris)
- `png-fil/fig1-09.png`, `png-fil/fig2-12.png` (render Figure 1 & 2; `fil-08.png`, `fil2-11.png`, `fil2-12.png` render halaman sekitarnya)
- `lahab-syafirin-2024.pdf` + `lahab-syafirin-2024.txt` (838 baris)
- Laporan ini: `bacaan-lanjutan-tim-d-2026-12-10.md`

Berkas lain di direktori yang sama (laporan tim A/C/E, PDF Saff, dsb.) adalah milik tim lain dan **tidak disentuh**.

## Caveat & hal yang belum terverifikasi

1. DOI kedua artikel Persia **belum terverifikasi** (tidak tercantum dalam PDF); jangan dikutip sebelum dicek di laman ensani.
2. Nomor halaman jurnal artikel Morami **belum terverifikasi** (PDF 17 hlm.; nomor halaman jurnal tidak tercetak dalam berkas).
3. Kutipan Persia Halliday ditranskripsi dari pembacaan visual PNG (bukan dari teks hasil ekstraksi, karena ekstraksinya rusak). Kutipan Persia Morami dari ekstraksi `pdftotext` yang bersih, tetapi berkasnya memakai bentuk presentasi Unicode sehingga pencarian teks polos standar tidak cocok.
4. Semua PDF diunduh dari situs penerbit/jurnal langsung (ensani.ir, journals2.ums.ac.id, journal.sadra.ac.id) — bukan salinan pihak ketiga; tidak ada caveat provenansi salinan.
5. Slip redaksional dalam artikel Fil (hlm. 326: "Al-Fīl (108:1-5)") dicatat apa adanya; bukan temuan lab.
6. Tidak ada kueri OpenAlex/Semantic Scholar yang dikerjakan (sesuai brief — tugas terpisah).

## Tindak lanjut yang disarankan (untuk koordinator, bukan dikerjakan tim ini)

- Baca Rozov 2022 tentang struktur QS 105/106 (dikutip dalam bibliografi Rohman 2026, butir [20]) — ini satu-satunya rujukan dalam keempat teks yang tampak mengusulkan analisis struktur QS 105 secara langsung.
- Peringatan metodologis dari Morami 2017: istilah "pusat/مرکزیت" dalam literatur Persia tentang Kawthar dapat berarti pusat **tematis** (وجه غالب), bukan poros **struktural** — abstrak yang mengklaim "pusat semantis" tidak boleh langsung dicatat sebagai dukungan cincin tanpa membaca teks penuh.
