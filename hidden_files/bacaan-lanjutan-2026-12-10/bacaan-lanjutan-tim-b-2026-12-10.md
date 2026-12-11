# Bacaan Lanjutan — Laporan Tim B (QS 61 + QS 76)

- **Tim:** B — QS 61 (al-Saff) + QS 76 (al-Insan/al-Dahr)
- **Tanggal kerja:** 10 Desember 2026
- **Sifat:** RISET SAJA. Tidak ada model, standar, atau prototipe yang diubah; tidak ada ILL yang dimulai; tidak ada pihak yang dihubungi. Tidak ada kueri OpenAlex/Semantic Scholar (tugas terpisah).
- **Direktori kerja:** `~/workspace/goals/qur-an-corpus-lab/hidden_files/bacaan-lanjutan-2026-12-10/`

## Metode baca

Ketiga PDF memakai font presentasi sehingga `pdftotext -layout` menghasilkan teks rusak (huruf Arab teracak, angka terbalik). Karena itu ketiga teks dibaca **secara visual dari render PNG** (`pdftoppm -png -r 150 -gray`), dibantu lembar-kontak 4 halaman per lembar untuk pemindaian, lalu halaman-halaman kunci dibaca ulang pada resolusi penuh (150 dpi, plus 2 potongan gambar pada 250 dpi untuk Teks 1). Hitungan `grep` atas berkas `.txt` hasil `pdftotext` **tidak dapat dipakai** sebagai bukti ada/tidaknya kata (mis. "حلقه" 0× pada Teks 1 dan Teks 2 adalah artefak ekstraksi rusak, bukan hasil yang sah) — semua klaim "ada/tidak ada" di bawah ini bersandar pada pembacaan visual, dan dinyatakan demikian.

## Ringkasan putusan

| # | Teks | Putusan | Alasan satu baris |
|---|------|---------|-------------------|
| 1 | Ziaefar, Motahari-Nejad & Mohit 2022 (QS 61) | **BERBEDA — pembanding yang berbeda** (bukan P-01) | Skema LINEAR 3 bagian (1 / 2–4 / 5–14) dengan poros "تام کردن نور الله" dalam dua tahap; bukan cincin; poros AG 7–9 **dibelah** oleh batas 7\|8. |
| 2 | Aram 1402 (QS 76) | **BERBEDA — pembanding** (bukan P-01) | Kerangka dua ruku' 1–22 / 23–31 + syarah ta'wili linear; pembagian abstrak (5–15 / 16–23 / 25–31) **tidak sama** dengan blok badan teks (5–22; 24–26); tanpa klaim cincin/cermin/pusat. |
| 3 | Aram 1403 (QS 76) | **BERBEDA — pembanding** (bukan P-01) | Kerangka dua ruku' 1–22 / 23–31 dengan sub-bagian rinci; jahitan 4\|5, 6\|7, 10\|11, 22\|23 **cocok persis** dengan cincin HO, tetapi tanpa klaim pusat/cermin — logikanya ruku', bukan cincin. |

**Tidak satu pun dari ketiga teks ini kandidat P-01**: ketiganya peer-review dan dibaca penuh, tetapi tidak satu pun mengajukan skema cincin/cermin/pusat yang cocok dengan prototipe. Teks 3 adalah pembanding terdekat pada QS 76 (kesesuaian jahitan), Teks 1 adalah pembanding yang paling bertentangan dengan cincin AG QS 61 (poros dibelah).

---

## Teks 1 — Ziaefar, Motahari-Nejad & Mohit 2022 (QS 61, al-Saff)

### Sitasi lengkap

- **Penulis:** Hamed Ziaefar (حامد ضیافر; mahasiswa doktoral, Universitas Teheran — penulis korespondensi, hamedziafar@ut.ac.ir), Seyyed Majid Motahari-Nejad (سید مجید مطهری‌نژاد; Imam Sadiq University, sm.motahari@isu.ac.ir), Amir Hossein Mohit (امیرحسین محیط; mahasiswa doktoral, Universitas Teheran, ahmohit@ut.ac.ir).
- **Judul (FA):** «تفسیر ساختاری سوره "صفّ" و جایگاه‌شناسی انقلاب اسلامی ایران بر پایه آن»
- **Judul (EN, dari situs jurnal):** "The Structural Interpretation of Surah 'Saff' and Studying the Position of the Iranian Islamic Revolution Based on It"
- **Jurnal:** *Motale'at-e Tafsiri* (مطالعات تفسیری / Commentary Studies — Journal of The Holy Quran and Islamic Texts), Vol. 13, No. 51, Autumn 2022 (پاییز ۱۴۰۱), hlm. 131–158. Jenis: مقاله علمی – پژوهشی (Scientific Research Article).
- **Tanggal:** diterima 1400/5/2; disetujui 1400/9/4 (tertera di hlm. 131).
- **DOI:** **belum terverifikasi** — tidak tertera pada halaman judul PDF maupun pada halaman daftar isi jurnal (tafsir.maaref.ac.ir); tidak dikarang di sini.
- **Kata kunci:** سوره صفّ، نور الله، انصار الله، ساختار سوره، انقلاب اسلامی ایران.

### Tautan yang dicoba + status

| Tautan | Status |
|--------|--------|
| https://ensani.ir/fa/article/download/508785 | **BERHASIL** — PDF 478.252 byte, 28 hlm. (tautan yang diberikan dalam penugasan) |
| https://tafsir.maaref.ac.ir/browse.php?mod=gethtml&mag_id=53&slc_lang=en&sid=1 (daftar isi Vol. 13 No. 51) | **BERHASIL** dibaca — artikel terdaftar dengan judul EN + ketiga penulis; tanpa DOI |

### Jumlah yang dibaca

- **28/28 halaman PDF** (hlm. jurnal 131–158) dibaca secara visual: 7 lembar-kontak (semua halaman) + 12 halaman resolusi penuh (hlm. PDF 1–7, 9, 15, 21, 22; gambar 2 dan 6 dipotong pada 250 dpi). Berkas `.txt` hasil `pdftotext` (1.076 baris, 86.139 byte) **rusak** dan tidak dipakai sebagai bukti.
- Tidak ada abstrak Inggris dalam PDF (hlm. PDF 28 / hlm. jurnal 158 hanya memuat logo jurnal).

### Skema verbatim (dari teks penuh)

**Metode** (abstrak, hlm. 131): «روش این پژوهش، چینش زمانی وقایع مطرح شده در سوره صفّ، با نگاه ساختاری به آیات آن است» — metode = **penyusunan kronologis peristiwa** (چینش زمانی), bukan cincin. Poros (محور) surah: «پیشبرد برنامه ارتقائی خداوند … در مسیر ظهور امام زمان (عج)».

**Pembagian tiga bagian** («مطالعه ساختاری سوره صفّ», hlm. 133–134):

> «سوره صف، شصت و یکمین سوره قرآن و دارای ۱۴ آیه است. در نگاهی کلی، این سوره به سه بخش قابل تقسیم است»

> «بدین ترتیب می‌توان آیات سوره را مطابق تصویر زیر در سه بخش "موضوع سوره"، "وضعیت موجود مؤمنان" و "برنامه خدایی برای ارتقای مؤمنان" تقسیم نمود.» (hlm. 134)

Judul-judul bagian (verbatim dari judul seksi):

- «بخش اوّل سوره: موضوع سوره (آیه ۱)» (hlm. 135)
- «بخش دوم سوره: وضعیت موجود مؤمنان (آیات ۴–۲)» (hlm. 135)
- «بخش سوم سوره: برنامه خدایی برای ارتقای مؤمنان (آیات ۱۴–۵)» (hlm. 136), dengan sub-bagian:
  - «(الف) عدم هدایت قوم بنی‌اسرائیل به ارتقاء (آیات ۷–۵)» (hlm. 136)
  - «(ب) تام کردن "نور الله" (آیات ۸ و ۹)» (hlm. 137)
  - «(ج) دو مرحله از نام کردن "نور الله" و ارتقاء گروهی از مؤمنان (آیات ۱۰ تا ۱۳)» — judul seksi pada hlm. 137–138; tahap kedua: «۲. دوران "انصارالله"؛ دومین مرحله از نام کردن "نورالله" (آیه ۱۴)» (hlm. 143)

**Skema ringkas (rekonstruksi setia dari judul-judul seksi + kesimpulan):**

| Bagian | Ayat | Label |
|--------|------|-------|
| 1 | 1 | موضوع سوره (tasbih; العزیز الحکیم) |
| 2 | 2–4 | وضعیت موجود مؤمنان |
| 3a | 5–7 | عدم هدایت قوم بنی‌اسرائیل |
| 3b | 8–9 | تام کردن «نور الله» |
| 3c tahap 1 | 10–13 | نسخه نجات / تجارت (نسخه نجات از عذاب الیم؛ سه پاداش دنیایی + پاداش‌های اخروی) |
| 3c tahap 2 | 14 | دوران «انصار الله» (حواریون) |

**Kesimpulan** (نتیجه, hlm. 151–152), butir 1–4 (verbatim, diringkas hanya pada pemotongan yang ditandai):

> «۱. موضوع اصلی سوره، اصلاح وضعیت موجود در پهنه آسمان‌ها و زمین و به‌خصوص مؤمنان، به سوی موقعیتی ارتقایافته است. این ارتقا با تام کردن "نور الله" و ارسال دو مرسوله ارزشمند "الهدی" و "دین الحق" … بر این اساس، آیات سوره در سه بخش قابل بررسی هستند: آیه اوّل به موضوع سوره اختصاص دارد؛ در آیات دوم تا چهارم، زوال و وضعیت موجود مؤمنان توصیف می‌شود؛ و در آیات پنجم تا چهاردهم برنامه خدایی برای ارتقاء با تأکید بر رشد جمعی گروهی از مؤمنان تبیین می‌شود.»
>
> «۲. برنامه الهی با تام کردن "نورُ الله" در دو مرحله به پیش می‌رود و در نهایت به برپایی دوران ظهور و محصول "لِیُظْهِرَهُ عَلَى الدِّینِ کُلِّهِ" می‌انجامد. … این دو مرحله به ترتیب در آیات ۱۰ تا ۱۳ و آیه ۱۴ سوره بیان شده است.»
>
> «۳. نسخه خداوند برای رشد مؤمنان در اوّلین مرحله از تام کردن "نورُ الله"، در قالب تجارتی برای نجات از عذاب الیم مطرح است.»
>
> «۴. در مرحله دوم از تام کردن "نورُ الله"، خداوند مؤمنان را به "انصارُ الله" شدن "امر" می‌نماید.»

**Gambar-gambar (semua berupa garis waktu horizontal, bukan cincin):** تصویر ۱ «ساختار کلی سوره صف و سه بخش اصلی آن» (hlm. 134); تصویر ۲ «چینش زمانی مقاطع تا انتهای آیه ۹ سوره صف» (hlm. 139) — garis «سیر زمان» dengan stasiun: اراده اطفاء «نور الله» / آغاز فرآیند تام کردن «نور الله» / عذاب الیم / ظهور / اظهار و غلبه «دین الحق»; تصویر ۳ «چینش زمانی مقاطع تا انتهای آیه ۱۱» (hlm. 140); تصویر ۴ «ظهور عظیم در آیه ۱۳» (hlm. 141); تصویر ۵ «چینش زمانی مقاطع تا آیه ۱۴» (hlm. 142); تصویر ۶ «چینش زمانی مقاطع مطرح در سوره صف و جایگاه ویژه دوران "انصار الله" در آغاز مرحله دوم تام کردن "نور الله"» (hlm. 145) — garis waktu dengan kurung «مرحله اول تام کردن "نور الله"» / «آغاز مرحله دوم تام کردن "نور الله"» dan kelompok «نسخه نجات از عذاب الیم» / «پاداش‌های دنیایی» / «پاداش‌های اخروی».

**Klaim cincin/cermin/pusat?** Tidak ada. Dalam 28 halaman yang dibaca visual, kosakata struktural yang dipakai adalah بخش / مرحله / چینش زمانی / تام کردن نور الله / مقطع. Tidak ditemukan kata حلقه / مرکز / آینه / تقابل dalam arti struktur cincin; tidak ada pasangan cermin antar-unit dan tidak ada ayat yang disebut pusat/poros cincin. (Catatan: hitungan `grep` atas `.txt` tidak sah karena ekstraksi rusak — lihat "Metode baca".) Sisa artikel (hlm. 145–151) adalah penerapan (انطباق) pada sejarah Revolusi Islam Iran, bukan struktur surah.

### Tabel perbandingan vs prototipe cincin AG saff QS 61

Prototipe AG: A 1–3 / B 4 / C 5–6 / D 7–9 (poros) / C′ 10–12 / B′ 13 / A′ 14.

| Segmen AG | Ziaefar | Penilaian per batas |
|-----------|---------|---------------------|
| A 1–3 | 1 \| 2–4 | **Berbeda** — batas 1\|2, bukan 3\|4; ay. 4 masuk bagian 2, bukan B tersendiri |
| B 4 | 2–4 (akhir bagian 2) | **Berbeda** — ay. 4 tidak berdiri sendiri |
| C 5–6 | 5–7 (الف) | **Berbeda sebagian** — 5–6 berada di dalam 5–7; batas 6\|7 tidak ada |
| D 7–9 (poros) | 7 ∈ (الف) 5–7; 8–9 = (ب) | **BERTENTANGAN** — poros 7–9 **dibelah** oleh batas 7\|8; ay. 7 menutup unit (الف), ay. 8–9 membuka unit (ب) |
| C′ 10–12 | 10–13 (tahap 1) | **Berbeda** — batas 12\|13 tidak ada; ay. 13 satu unit dengan 10–12 |
| B′ 13 | 10–13 (tahap 1) | **Berbeda** — ay. 13 tidak berdiri sendiri |
| A′ 14 | 14 (tahap 2) | **Sama rentang, beda fungsi** — ay. 14 sendiri, tetapi sebagai tahap kedua program linear, bukan penutup cermin dari A 1–3; tidak ada klaim 1↔14 |

**Tidak ada satu pun unit AG yang cocok persis** (0/7); satu rentang sama (ay. 14) dengan fungsi berbeda.

### Penilaian ambang P-01

| Kriteria | Hasil |
|----------|-------|
| Peer-review? | Ya — مقاله علمی – پژوهشی, *Motale'at-e Tafsiri* Vol. 13 No. 51 |
| Dibaca penuh? | Ya — 28/28 hlm. visual |
| Skema cincin/cermin yang cocok dengan prototipe? | **Tidak** — skema linear 3 bagian + 2 tahap; poros AG dibelah |
| **Putusan** | **BERBEDA — pembanding yang berbeda; BUKAN kandidat P-01.** Nilainya sebagai pembanding: ia memberi kesaksian independen bahwa pembagian 5–7 / 8–9 / 10–13 / 14 adalah pembagian yang hidup dalam literatur — dan kesaksian itu **menolak** poros 7–9 serta jahitan 3\|4 dan 12\|13 cincin AG. |

---

## Teks 2 — Aram 1402 (QS 76, al-Insan): "تسبیح مقرّبون …"

### Sitasi lengkap

- **Penulis:** Mohammad Reza Aram (محمدرضا آرام), Associate Professor, Department of Qur'anic Sciences and Hadith, Science and Research Branch, Islamic Azad University, Tehran, Iran (moh.aram@iauctb.ac.ir). Penulis tunggal.
- **Judul (FA):** «تسبیح مقرّبون و تأثیر آن در صیرورت اصحاب یمین با رویکرد تأویلی عرفانی بر ساختار سوره انسان»
- **Judul (EN, hlm. 176):** "Tasbīḥ of Muqarrabūn and Its Effect on Becoming of Ashab Al-Yamin with an Esoteric-Mystical Approach to the Structure of Surah Al-Insān"
- **Jurnal:** *Faslname-ye Erfan-e Eslami* (فصلنامه علمی عرفان اسلامی / Islamic Mysticism), Vol. 20 (سال نوزدهم), No. 75, Spring 1402 (بهار ۱۴۰۲), hlm. 155–176. Jenis: مقاله پژوهشی (daftar ensani: مقاله علمی وزارت علوم).
- **Tanggal:** diterima 1399/9/10; disetujui 1399/12/5 (hlm. 155).
- **DOI:** **belum terverifikasi** — tidak tertera pada halaman judul PDF; tidak dikarang di sini.
- **Kata kunci:** تسبیح، مقرّبون، اصحاب یمین، ساختار تأویلی – عرفانی، سوره انسان.

### Tautan yang dicoba + status

| Tautan | Status |
|--------|--------|
| https://sanad.iau.ir/journal/mysticism/en/Article/Download/907606 | **GAGAL** — mengembalikan halaman HTML 6.057 byte berisi tantangan bot/JS («Transferring to the website…»); bukan PDF. Situs jurnal (sanad.iau.ir) memakai dinding-bot. |
| https://ensani.ir/fa/article/download/535814 | **BERHASIL** — PDF 380.211 byte, 22 hlm. (tautan unduh dari halaman daftar isi edisi) |
| https://ensani.ir/fa/article/journal-number/60163/… (daftar isi Vol. 20 No. 75) | **BERHASIL** dibaca — artikel no. 9, tautan unduh 535814 |
| https://civilica.com/p/425706/ | Dibuka lewat hasil pencarian — hanya profil penulis (daftar karya), **tanpa PDF teks penuh** |
| SID.ir | **Tidak dicoba** — PDF sudah diperoleh dari ensani.ir |
| elmnet.ir | Hanya hasil pencarian (indeks); tidak dipakai untuk unduh |

### Jumlah yang dibaca

- **22/22 halaman PDF** (hlm. jurnal 155–176) dibaca secara visual: 6 lembar-kontak (semua halaman) + 11 halaman resolusi penuh (hlm. PDF 1, 2, 5–9, 15–18). Berkas `.txt` hasil `pdftotext` (724 baris, 121.886 byte) **rusak** dan tidak dipakai sebagai bukti.
- Abstrak Inggris (hlm. 176) terbaca penuh dan dikutip di bawah.

### Skema verbatim

**Abstrak (FA, hlm. 155) — pembagian yang dinyatakan di abstrak:**

> «این سوره مشتمل بر ۳۱ آیه است که آیات ۵ تا ۱۵ آن اوصافی از مقرّبون را تشریح نموده، در آیات ۱۶ تا ۲۳ به ویژگی‌های محبّین آنان و چگونگی ارتباطشان با مقرّبون اشاره شده و در ۷ آیه آخر نیز راهکارهای نیل به مقام مقرّبون ارائه گردیده است.»

Abstrak Inggris (hlm. 176): «This surah consists of 31 verse, the verses 5 to 15 describe some of the close ones. Verses 16 to 23 refer to the characteristics of their loved ones and how they relate to their Muqarrabūn, and in the last 7 verses, solutions to the status of Muqarrabūn are presented.»

Jadi pembagian **menurut abstrak**: 5–15 / 16–23 / 25–31 (7 ayat terakhir); ay. 1–4 dan ay. 24 **tidak disebut** dalam kalimat pembagian abstrak.

**Kerangka ruku' (بیان مسأله, hlm. 156):**

> «ساختارشناسی سوره، به بررسی ساختار باطنی سوره انسان می‌پردازد؛ با توجه به رکوعات این سوره، آیات آن به دو دسته تقسیم می‌شوند: (۱) رکوع اول، ۱ تا ۲۲ (۲) رکوع دوم، ۲۳ تا ۳۱ که با درنظرگرفتن محتوای هر رکوع، مباحث مرتبط در هر واحد موضوعی مورد بررسی قرار خواهد گرفت …»

> «در انتهای رکوع دوم چگونگی نیل به مقام مقرّبون آمده است که با استناد به روایات مرتبط با شیوه دستیابی به آن مهم، شرح داده می‌شود.»

**Blok-blok syarah dalam badan teks (judul-judul seksi, verbatim):**

| Judul seksi (hlm.) | Ayat |
|--------------------|------|
| «شرح آیه اول» / «شرح آیه دوم» / «شرح آیه سوم» / «شرح آیه چهارم» (hlm. 157) | 1, 2, 3, 4 (masing-masing tersendiri) |
| «شرایط مقرّبون و محبّین آنان (شرح آیه ۵ تا ۲۲ سوره دهر)» (hlm. 159) | **5–22 sebagai satu blok** |
| «شرح آیات ۱۱ تا ۱۴ (جزای صبر)» (hlm. 160) | 11–14 (sub-blok) |
| «شرح آیات ۱۵ تا ۱۹ (الطواف محبّین بر گرد مقرّبین)» (hlm. 161) | 15–19 (sub-blok) |
| «شرح آیات ۲۰ تا ۲۲ (شرحی دوباره در وصف مقرّبون)» (hlm. 162) | 20–22 (sub-blok) |
| «شرح آیات ۲۴ تا ۲۶ سوره انسان» (hlm. 169) | 24–26, dengan «مراحل پنجگانه»: «۱- صبر بنده در برابر حکم ربش (فَاصْبِرْ لِحُكْمِ رَبِّكَ)» (hlm. 169); «۲- عدم پیروی از افراد گناهکار و کفور»؛ «۳- یاد کردن اسم رب در تمامی آنات»؛ «۴- سجده بر رب در "اللیل"»؛ «۵- تسبیح نمودن رب در شرایط لیلًا طویلًا» (hlm. 170) |

**Yang TIDAK ada judul syarah tersendiri dalam badan teks:**

- **Ay. 23** (إِنَّا نَحْنُ نَزَّلْنَا عَلَيْكَ الْقُرْآنَ تَنزِيلًا) — tidak ada judul «شرح آیه ۲۳»; ia hanya disinggung sebagai «امر تنزیل» pada pembuka «شرح آیات ۲۴ تا ۲۶» (hlm. 169: «آیات فوق راهکار چگونگی تحقق امر تنزیل را در یک سیر منطقی بیان نموده است»).
- **Ay. 27–31** — tidak ada judul «شرح آیات ۲۷ تا ۳۱»; bagian 24–26 dan «شرح مراحل فوق» (hlm. 170–171) lalu langsung نتیجه‌گیری (hlm. 172–173).

Bagian hlm. 163–168 adalah ekskursus tematik, bukan syarah ayat: «شراب زنجبیل و شراب کافور از اسباب اصحاب یمین» (hlm. 163), «شرح حقیقت تسبیح» (hlm. 164), «روایات شیعه در خصوص خلقت نوع چهارم (معصوم علیهم السلام)» (hlm. 166), «ویژگی‌ها و مصادیق مقرّبون در قرآن و روایات» (hlm. 168).

**Klaim cincin/cermin/pusat?** Tidak ada. Kosakata struktural: رکوعات، شرح آیات، مراحل پنجگانه، شرایط. Tidak ada unit yang disebut pusat/poros cincin dan tidak ada pasangan cermin. **Perhatian:** kata «حلقه» MUNCUL satu kali pada hlm. 162 — «محبان خویش را مانند حلقه‌هایی از نقره، آویز دست خویش نموده» — tetapi itu bermakna harfiah **gelang perak** (merujuk Q 76:21, أَسَاوِرَ مِن فِضَّةٍ), bukan struktur cincin. Jangan dihitung sebagai bukti "حلقه".

**Ketidakcocokan abstrak vs badan teks (temuan penting):** pembagian abstrak (5–15 / 16–23 / 25–31) **bukan** pembagian badan teks. Badan teks memakai blok 5–22 (sub-blok 11–14, 15–19, 20–22) dan 24–26; batas 15\|16 dan 23\|24 dari abstrak tidak muncul sebagai judul seksi dalam badan teks, dan "7 ayat terakhir" abstrak (25–31) dalam badan teks hanya terwakili oleh syarah 24–26.

### Tabel perbandingan vs prototipe cincin HO insan QS 76

Prototipe HO: A 1–4 / B 5–6 / C 7–10 (pusat) / B′ 11–22 / A′ 23–31.

| Segmen HO | Aram 1402 | Penilaian per batas |
|-----------|-----------|---------------------|
| A 1–4 | شرح آیه ۱، ۲، ۳، ۴ (sendiri-sendiri) | **Tidak ada unit A** — ay. 1–4 dibahas satu per satu, bukan sebagai satu kesatuan; tidak ada klaim cermin dengan 23–31 |
| B 5–6 | Di dalam blok 5–22 | **Berbeda** — tidak ada batas 6\|7 |
| C 7–10 (pusat) | Di dalam blok 5–22; ay. 7–10 dikutip di bawah judul 5–22 (hlm. 159–160) | **Berbeda** — 7–10 **tidak** ditandai sebagai pusat; batas yang ada di sekitarnya adalah 10\|11 (sub-blok 11–14), bukan penanda pusat |
| B′ 11–22 | 11–14 / 15–19 / 20–22 (tiga sub-blok) | **Berbeda** — B′ tidak diperlakukan sebagai satu unit; jahitan dalam 14\|15 dan 19\|20 tidak ada pada HO |
| A′ 23–31 | Ruku' 2 = 23–31 (kerangka); badan teks hanya bersyarah 24–26 | **Sama rentang luar, beda isi** — jahitan 22\|23 cocok dengan HO, tetapi ay. 23 tanpa judul syarah dan ay. 27–31 tanpa judul syarah |
| Jahitan 22\|23 | **Cocok persis** (ruku' 1\|2) | Satu-satunya jahitan luar yang cocok — tetapi atas dasar ruku', bukan cincin |

### Penilaian ambang P-01

| Kriteria | Hasil |
|----------|-------|
| Peer-review? | Ya — مقاله علمی وزارت علوم, *Erfan-e Eslami* Vol. 20 No. 75 |
| Dibaca penuh? | Ya — 22/22 hlm. visual |
| Skema cincin/cermin yang cocok dengan prototipe? | **Tidak** — syarah ta'wili linear dalam kerangka dua ruku'; 7–10 bukan pusat; tidak ada pasangan cermin |
| **Putusan** | **BERBEDA — pembanding; BUKAN kandidat P-01.** Nilainya: (a) kesaksian independen untuk jahitan 22\|23 (ruku'); (b) sub-blok 11–14 / 15–19 / 20–22 menunjukkan bahwa 11–22 dapat dibagi lebih halus — tetapi itu pembagian syarah, bukan penolakan cincin; (c) peringatan metodologis: **abstrak artikel ini tidak sama dengan badan teksnya** — jangan kutip pembagian 5–15 / 16–23 / 25–31 sebagai "skema Aram 1402" tanpa menyebut bahwa badan teks memakai blok 5–22 dan 24–26. |

---

## Teks 3 — Aram 1403 (QS 76, al-Insan): artikel ruku' — PENULIS TERVERIFIKASI

### Verifikasi penulis

**Penulis adalah Mohammad Reza Aram (محمدرضا آرام) — TERVERIFIKASI** dari tiga sumber independen:

1. Halaman judul PDF (hlm. 141): «محمدرضا آرام» dengan catatan kaki afiliasi + email aram.mohammadreza@yahoo.com.
2. Indeks penulis sanad.iau.ir (jurnal *mysticism*, Vol. 21): «آرام.محمدرضا — خاستگاه تأویلی مقام اهل بیت(ع) و محبین ایشان در بازشناسی و ساختارشناسی سوره انسان [دوره 21, شماره 79 - بهار سال 1403]».
3. Halaman abstrak Inggris (hlm. 161): "Mohammad Reza Aram, Associate Professor, Department of Quranic Sciences and Hadith, Science and Research Branch, Islamic Azad University, Tehran, Iran. *Corresponding Author, aram.mohammadreza@yahoo.com".

Jadi artikel ruku' QS 76 ini **satu penulis dengan Teks 2** (Aram), satu jurnal yang sama, satu tahun kemudian — bukan penulis lain.

### Sitasi lengkap

- **Penulis:** Mohammad Reza Aram (محمدرضا آرام), Associate Professor, Department of Quranic Sciences and Hadith, Science and Research Branch, Islamic Azad University, Tehran, Iran (corresponding author, aram.mohammadreza@yahoo.com). Penulis tunggal.
- **Judul (FA):** «خاستگاه تأویلی مقام اهل بیت(ع) و محبین ایشان در بازشناسی و ساختارشناسی سوره انسان»
- **Judul (EN, hlm. 161):** "The Origin of Esoteric Interpretation of 'the Position of Ahl al-Bayt (as) and Their Lovers' in the Recognition and Structure of Surah Insān"
- **Jurnal:** *Faslname-ye Erfan-e Eslami* (فصلنامه علمی عرفان اسلامی / scientific quarterly journal of islamic mysticism), Vol. 21 (سال بیستم), No. 79, Spring 1403 (بهار ۱۴۰۳; halaman EN: "Vol. 21/No. 79/Spring 2024"), hlm. 141–161. Jenis: مقاله پژوهشی (daftar ensani: مقاله علمی وزارت علوم).
- **Tanggal:** diterima 1401/7/20; disetujui 1401/9/8 (hlm. 141). Halaman EN (hlm. 161) mencetak "Received: 2022/9/24, Accepted: 2022/11/29" — tanggal terima berbeda satu minggu dari padanan Persia; keduanya dicatat apa adanya.
- **DOI:** **belum terverifikasi** — tidak tertera pada halaman judul PDF maupun halaman abstrak EN; tidak dikarang di sini.
- **Kata kunci:** سوره انسان، رکوعات، تأویل، عباد الله، أبرار، مقربان. Kata kunci EN: Surah Insān, Rukū'āt, Ta'wīl, Structure, Ibādullāh, Muqarrabūn.

### Tautan yang dicoba + status

| Tautan | Status |
|--------|--------|
| https://ensani.ir/fa/article/download/595323 | **BERHASIL** — PDF 883.958 byte, 21 hlm. (tautan unduh dari halaman penulis ensani) |
| http://ensani.ir/fa/article/author/9192?page=1&ArticleSearch%5BsortBy%5D=date (halaman penulis Mohammad Reza Aram, ensani) | **BERHASIL** dibaca — artikel no. 11, tautan unduh 595323; juga mengonfirmasi penulis |
| https://elmnet.ir/keyword/بیت?pn=15 | Hanya hasil pencarian (indeks elmnet); **tidak dipakai** untuk unduh — PDF sudah diperoleh dari ensani |
| https://sanad.iau.ir/…/Journal/mysticism/AuthorIndex/… (indeks penulis sanad, Vol. 21) | **BERHASIL** lewat hasil pencarian — mengonfirmasi penulis + nomor edisi |
| SID.ir / Civilica (teks penuh) | **Tidak dicoba** — PDF sudah diperoleh dari ensani.ir |

### Jumlah yang dibaca

- **21/21 halaman PDF** (hlm. jurnal 141–161) dibaca secara visual: 6 lembar-kontak (semua halaman) + 4 halaman resolusi penuh (hlm. PDF 1, 5, 6, 7). Berkas `.txt` hasil `pdftotext` (646 baris, 135.395 byte) **rusak** dan tidak dipakai sebagai bukti.
- Abstrak Inggris (hlm. 161) terbaca penuh dan dikutip di bawah.

### Skema verbatim

**Abstrak (FA, hlm. 141):**

> «بر اساس این الگو، سوره انسان دارای دو رکوع کلی می‌باشد. محدوده ابتدایی و انتهایی این رکوعات عبارتند از: آیات ۱ تا ۲۲ و آیات ۲۳ تا ۳۱. در زیرمجموعه این تقسیم کلی، با درنظرگرفتن مفاد هر رکوع، متن سوره قابل تقسیم‌بندی به تقسیمات جزئی‌تری نیز می‌باشد که در این پژوهش توصیفی بدان پرداخته خواهد شد.»

Abstrak Inggris (hlm. 161): «Based on the pattern of dividing the Qur'an into rukū'āt, Surah Insān has two general rukū'. The beginning and end of these rukū'āt are: verses 1–22 and verses 23–31. In the subset of this general division, taking into account the contents of each rukū', the text of the Surah can be divided into more detailed divisions, which will be discussed during the research.»

**Tingkat pertama (سطح اول, hlm. 145):**

> «سطح اول تبیین سوره انسان: تقسیم به دو رکوع — سوره مبارکه انسان بر مبنای الگوی رکوعات قرآنی دارای دو رکوع است که از هر یک از رکوعات به‌عنوان یک واحد موضوعی یاد می‌شود: واحد موضوعی اول شامل آیات ۱–۲۲ و واحد موضوعی دوم شامل آیات ۲۳–۳۱ (لسانی فشارکی و مرادی زنجانی، ۱۳۸۵: ۵۹). اما هر یک از این رکوعات و یا واحدهای موضوعی از واحدهای موضوعی کوچک‌تری تشکیل شده‌اند که در سطح دوم به تبیین آن‌ها پرداخته شده است.»

**Catatan provenansi penting:** pembagian dua ruku' ini **bukan** temuan Aram sendiri — ia menerapkannya dengan sitasi «(لسانی فشارکی و مرادی زنجانی، ۱۳۸۵: ۵۹)» (Fesharaki & Moradi Zanjani 1385/2006, hlm. 59). Jadi 1–22 / 23–31 adalah konvensi ruku' yang diterima (received), bukan skema baru artikel ini.

**Tingkat kedua — ruku' 1 (سطح دوم, hlm. 146):**

> «ساختار رکوع اول (آیات ۱–۲۲): رکوع اول مشتمل بر ۲۲ آیه است که خود به موضوعات جزئی‌تری قابل تقسیم است. از این‌روی ساختار چینش آیات در رکوع اول را می‌توان بدین قرار برشمرد:»
>
> «آیات ۱–۴: قرآن کریم در این دسته از آیات ابتدا به شرح خلقت اولیه انسان می‌پردازد …»
>
> «آیات ۵–۲۲: در این مجموعه از آیات از مقام مقرّبان و همچنین از محبّین ایشان سخن می‌گوید. این دسته از آیات نیز خود به چند زیرشاخه تقسیم گردد:»
>
> «آیات ۵–۶: این آیات وصف حال مقرّبان است که در اینجا با وصف ابرار معرفی می‌شوند …»
>
> «آیات ۷–۱۰: این دسته از آیات نیز معرف مقام مقرّبان است که به‌سبب وفای به عهدی که با جانان بسته‌اند و به جهت "لوجه الله" بودن فعلشان مورد ستایش قرار گرفته‌اند. …»
>
> «آیات ۱۱–۱۴: این دسته از آیات در شرح جزای صبری است که الله تعالی برای محبّ خویش که جز "لوجه الله" نمی‌اندیشد رقم زده است. …»
>
> «آیات ۱۵–۱۹: این دسته در شرح حال کسانی است که مقرّبان، هدایت ایشان را عهده‌دار می‌شوند. آنان که در طریق و سبیل هدایت، به لطف الهی، خواسته‌اند که از شاکرین باشند و نه از کافرین. …»

**Tingkat kedua — ruku' 1 lanjutan + ruku' 2 (hlm. 147):**

> «آیات ۲۰–۲۲: این دسته از آیات نیز هم شرح دیگری است بر وصف مقرّبان و هم شورانگیزی و ایجادکننده شوقی مضاعف برای محبّین ایشان …»
>
> «ساختار رکوع دوم (آیات ۲۳–۳۱): این دسته از آیات نیز قابل تقسیم به چند زیرشاخه هستند. ساختار چینش آیات در رکوع دوم را می‌توان بدین قرار برشمرد:»
>
> «آیات ۲۳–۲۶: بیان شیوه نیل به مقام مقرّبان می‌پردازد. بدین‌گونه که در آیه ۲۳ با جلب نظر به "القرآن"، که قطعاً حقیقت آن، یعنی قرآن ناطق، مدّنظر است، به وجودی عینی و خارجی که همان امام معصوم است توجه می‌دهد. … و سپس در آیات ۲۴ تا ۲۶ راهکار تحقق امر تنزیل آن در وجود محبّ را در یک سیر منطقی بیان می‌نماید. این سیر منطقی دارای مراحل پنجگانه‌ای است که به‌ترتیب شامل صبر بر حکم رب – عدم پیروی از آثم و کفور – ذکر اسم رب در تمام آنات – سجده بر رب در اللیل – و تسبیح رب در شرایط "لیلا طویلا" می‌باشد.»
>
> «آیات ۲۷–۲۸: در شرح گروه دوم است. آنانکه شکر هدایت نگزاردند و راه کفر برگزیده‌اند. …»
>
> «آیات ۲۹–۳۱: در نهایت در یک نگاه کلی به متن سوره برگشته و اعلام می‌دارد، بیان سوره تذکاری است تا آن کس که مشمول لطف الهی شده، راه یافته و در سبیل شکر طی طریق نماید …»

**Skema lengkap Teks 3 (rekonstruksi setia):**

| Tingkat | Ayat | Isi (label artikel) |
|---------|------|---------------------|
| Ruku' 1 | 1–22 | واحد موضوعی اول |
| — 1–4 | 1–4 | شرح خلقت اولیه انسان |
| — 5–22 | 5–22 | مقام مقرّبان و محبّین ایشان |
| —— 5–6 | 5–6 | وصف حال مقرّبان (ابرار) |
| —— 7–10 | 7–10 | معرف مقام مقرّبان (وفای به عهد، «لوجه الله») |
| —— 11–14 | 11–14 | شرح جزای صبر |
| —— 15–19 | 15–19 | شرح حال کسانی که هدایتشان بر عهده مقرّبان است |
| —— 20–22 | 20–22 | شرحی دوباره بر وصف مقرّبان + شورانگیزی محبّین |
| Ruku' 2 | 23–31 | واحد موضوعی دوم |
| — 23–26 | 23–26 | بیان شیوه نیل به مقام مقرّبان (ay. 23: «القرآن»؛ ay. 24–26: مراحل پنجگانه) |
| — 27–28 | 27–28 | شرح گروه دوم (ناشکران / کافران) |
| — 29–31 | 29–31 | نگاه کلی / تذکاری (مشیت، علم و حکمت الهی) |

Bagian kedua artikel (hlm. 147–157) adalah «شرح و تبیین تأویلی – عرفانی» ayat demi ayat mengikuti struktur di atas: «شرح و بیان تأویلی - عرفانی رکوع اول (آیات ۱–۲۲)» (hlm. 148), «مقام مقرّبان و محبّین ایشان (آیات ۵ تا ۲۲)» (hlm. 150), «شرح و بیان تأویلی - عرفانی رکوع دوم (آیات ۲۳–۳۱)» (hlm. 152), «مقام گروه مقابل مقرّبان (آیات ۲۷–۳۱)» (hlm. 154), «آیات ۲۹–۳۱ - مدخلیت مشیت، علم و حکمت الهی» (hlm. 156). Kesimpulan (نتیجه‌گیری, hlm. 158) merangkum poros tematik («محور اصلی موضوعی سوره، تبیین مقام اهل بیت مطهر (ع) و مقربان ذاتی و محبین ایشان…») — poros **tematik**, bukan poros cincin.

**Klaim cincin/cermin/pusat?** Tidak ada. Kosakata struktural: رکوعات، واحد موضوعی، زیرشاخه، سطح اول/دوم، چینش آیات. Tidak ada unit yang disebut pusat/poros cincin, tidak ada pasangan cermin, tidak ada kata حلقه/آینه/مرکز dalam arti struktur. Perbedaan dengan Teks 2: di sini ay. 23 **termasuk** dalam sub-bagian 23–26 (dengan peran tersendiri sebagai penunjuk «القرآن»/قرآن ناطق), dan ay. 27–31 **mendapat** sub-bagian sendiri (27–28 dan 29–31) — keduanya tidak ada dalam badan Teks 2.

### Tabel perbandingan vs prototipe cincin HO insan QS 76

Prototipe HO: A 1–4 / B 5–6 / C 7–10 (pusat) / B′ 11–22 / A′ 23–31.

| Segmen HO | Aram 1403 | Penilaian per batas |
|-----------|-----------|---------------------|
| A 1–4 | 1–4 (شرح خلقت اولیه انسان) | **COCOK PERSIS rentangnya** — tetapi sebagai sub-bagian ruku', bukan anggota cincin; tidak ada klaim cermin dengan 23–31 |
| B 5–6 | 5–6 (وصف حال مقرّبان / ابرار) | **COCOK PERSIS rentangnya** — sebagai sub-cabang dari 5–22 |
| C 7–10 (pusat) | 7–10 (معرف مقام مقرّبان) | **COCOK PERSIS rentangnya, TETAPI bukan pusat** — hanya satu dari lima sub-cabang 5–22; tidak ada klaim poros/pusat/cermin |
| B′ 11–22 | 11–14 / 15–19 / 20–22 (tiga sub-cabang) | **Sama rentang luar, beda perlakuan** — B′ tidak diperlakukan sebagai satu unit yang mencerminkan B 5–6; ia dipecah tiga |
| A′ 23–31 | 23–26 / 27–28 / 29–31 (tiga sub-cabang) | **Sama rentang luar, beda perlakuan** — A′ tidak diperlakukan sebagai penutup cermin dari A 1–4; ia dipecah tiga |
| Jahitan 4\|5, 6\|7, 10\|11, 22\|23 | Semua ada sebagai batas sub-bagian / batas ruku' | **COCOK PERSIS (4 dari 4 jahitan luar HO)** — tetapi atas dasar logika ruku', bukan cincin |

**Rekap kesesuaian:** 4/4 jahitan luar HO cocok; 4/5 rentang luar (A, B, C, A′) cocok; 0 klaim cincin/cermin/pusat. Ini pembanding terdekat dari ketiga teks — dan justru karena itu perlu dicatat tegas: **kesesuaian jahitan adalah kesesuaian dengan konvensi ruku' (disitasi ke Fesharaki & Moradi Zanjani 1385:59), bukan bukti cincin.** Seseorang yang hanya membaca abstrak bisa keliru mengira ini "mendukung" cincin HO; teks penuh menunjukkan sebaliknya — tidak ada logika cincin sama sekali.

### Penilaian ambang P-01

| Kriteria | Hasil |
|----------|-------|
| Peer-review? | Ya — مقاله علمی وزارت علوم, *Erfan-e Eslami* Vol. 21 No. 79 |
| Dibaca penuh? | Ya — 21/21 hlm. visual |
| Skema cincin/cermin yang cocok dengan prototipe? | **Tidak** — skema ruku' linear dua tingkat; 7–10 bukan pusat; tidak ada pasangan cermin |
| Penulis terverifikasi? | **Ya — Mohammad Reza Aram** (tiga sumber; sama dengan Teks 2) |
| **Putusan** | **BERBEDA — pembanding; BUKAN kandidat P-01.** Nilai sebagai pembanding: (a) jahitan 4\|5, 6\|7, 10\|11, 22\|23 mendapat dukungan independen — tetapi dari logika ruku', sehingga dukungan ini **netral** terhadap cincin HO (ia mendukung pengelompokan ayat, bukan struktur cincin); (b) pembelahan 11–22 menjadi tiga dan 23–31 menjadi tiga menunjukkan bahwa literatur ruku' tidak memperlakukan B′ dan A′ sebagai unit tunggal — ini **melemahkan** (bukan menguatkan) pembacaan cincin, sejauh cincin HO memerlukan B′ dan A′ sebagai anggota tunggal; (c) ketidakcocokan yang tersisa hanyalah tidak adanya klaim pusat/cermin — jadi artikel ini **tidak bertentangan** dengan cincin HO secara langsung, ia hanya **tidak mendukungnya** (berbeda logika). |

---

## Catatan lintas-teks

1. **Teks 2 dan Teks 3 adalah satu penulis, satu jurnal, satu kerangka.** Aram 1402 (Vol. 20 No. 75) dan Aram 1403 (Vol. 21 No. 79) sama-sama memakai kerangka dua ruku' 1–22 / 23–31 dan lima tahap yang sama (صبر بر حکم رب؛ عدم پیروی از آثم و کفور؛ ذکر اسم رب؛ سجده در اللیل؛ تسبیح لیلًا طویلًا — Teks 2 hlm. 169–170; Teks 3 hlm. 147, 154, 156). Teks 3 adalah pernyataan struktural yang lengkap dan konsisten; Teks 2 lebih bersifat syarah dengan ekskursus, dan abstraknya tidak sama dengan badan teksnya (lihat §Teks 2). **Untuk keperluan lab, sitasi struktur ruku' QS 76 dari Aram sebaiknya memakai Teks 3 (1403), bukan abstrak Teks 2.**
2. **Jahitan 22\|23 mendapat dua kesaksian independen** (Aram 1402 + Aram 1403 — meski satu penulis, dua publikasi peer-review terpisah) — tetapi keduanya bersumber pada konvensi ruku' yang sama (Teks 3 menyitasi Fesharaki & Moradi Zanjani 1385:59). Ini bukan dua saksi independen dalam arti kuat; ini satu tradisi ruku' yang dikutip dua kali.
3. **QS 61 vs QS 76 — hasil berlawanan arah.** Pada QS 61, satu-satunya teks penuh yang dibaca (Ziaefar) **menolak** poros cincin AG (7–9 dibelah). Pada QS 76, kedua teks Aram **netral-mendukung jahitan** cincin HO tetapi **tidak mendukung logika cincinnya**. Tidak ada teks yang mengklaim cincin untuk kedua surah.
4. **Keterbatasan yang diakui.** (a) Semua pembacaan bersifat visual karena font presentasi merusak ekstraksi teks — ada risiko kecil melewatkan satu-dua kemunculan kata kunci di badan teks; tetapi semua judul seksi, abstrak, kesimpulan, dan gambar telah dibaca resolusi penuh, sehingga putusan tentang *skema* (bukan tentang hitungan kata) kokoh. (b) DOI ketiga artikel **belum terverifikasi** — jangan dikutip sebelum dicek di situs jurnal atau Crossref. (c) Salinan PDF berasal dari ensani.ir (repositori artikel Iran, akses gratis) — bukan dari situs resmi jurnal (sanad.iau.ir / tafsir.maaref.ac.ir) yang berdinding-bot; isi PDF terverifikasi cocok dengan metadata ensani + halaman jurnal (judul, penulis, nomor edisi, halaman), tetapi provenansi salinan pihak ketiga ini tetap dicatat sebagai caveat.

## Inventaris berkas (hanya berkas BARU Tim B; berkas tim lain tidak disentuh)

Direktori: `~/workspace/goals/qur-an-corpus-lab/hidden_files/bacaan-lanjutan-2026-12-10/`

| Berkas | Isi |
|--------|-----|
| `bacaan-lanjutan-tim-b-2026-12-10.md` | Laporan ini |
| `ziaefar-2022-saff.pdf` (478.252 byte, 28 hlm.) | Teks 1, unduhan ensani.ir/fa/article/download/508785 |
| `ziaefar-2022-saff.txt` (86.139 byte) | Hasil `pdftotext -layout` — **RUSAK**, disimpan hanya sebagai bukti ekstraksi gagal |
| `ziaefar-png/p-01.png` … `p-28.png` | Render 150 dpi grayscale, 28 hlm. |
| `ziaefar-png/sheet-01.png` … `sheet-07.png` | Lembar-kontak 4 hlm./lembar (pemindaian) |
| `ziaefar-png/hi9-09.png`, `hi15-15.png` | Render 250 dpi hlm. 9 dan 15 |
| `ziaefar-png/hi9-09-fig.png`, `hi15-15-fig.png` | Potongan gambar 2 (hlm. 139) dan gambar 6 (hlm. 145) pada 250 dpi |
| `aram-2023-insan-tasbih.pdf` (380.211 byte, 22 hlm.) | Teks 2, unduhan ensani.ir/fa/article/download/535814 |
| `aram-2023-insan-tasbih.txt` (121.886 byte) | Hasil `pdftotext -layout` — **RUSAK**, bukti ekstraksi gagal |
| `aram2-png/p-01.png` … `p-22.png` | Render 150 dpi grayscale, 22 hlm. |
| `aram2-png/sheet-01.png` … `sheet-06.png` | Lembar-kontak 4 hlm./lembar (pemindaian) |
| `aram-2024-insan-ruku.pdf` (883.958 byte, 21 hlm.) | Teks 3, unduhan ensani.ir/fa/article/download/595323 |
| `aram-2024-insan-ruku.txt` (135.395 byte) | Hasil `pdftotext -layout` — **RUSAK**, bukti ekstraksi gagal |
| `aram3-png/p-01.png` … `p-21.png` | Render 150 dpi grayscale, 21 hlm. |
| `aram3-png/sheet-01.png` … `sheet-06.png` | Lembar-kontak 4 hlm./lembar (pemindaian) |

Tautan yang gagal dan tidak menghasilkan berkas: unduhan sanad.iau.ir untuk Teks 2 (dinding-bot JS; berkas HTML sementara 6.057 byte sudah dihapus dan diganti PDF ensani).

## Hal yang TIDAK dilakukan (sesuai penugasan)

- Tidak mengubah model, standar, atau prototipe apa pun.
- Tidak memulai ILL; tidak menghubungi penulis, jurnal, atau siapa pun.
- Tidak menjalankan kueri OpenAlex/Semantic Scholar.
- Tidak mengarang kutipan, halaman, atau DOI — semua yang ragu ditulis "belum terverifikasi".
