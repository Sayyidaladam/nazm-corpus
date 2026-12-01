# Audit al-Gharnathi / Ibn al-Zubayr — *al-Burhan fi Tanasub Suwar al-Qur'an*
## Dossier riset (RISET SAJA — prototipe tidak disentuh)

**Status dossier:** Audit primer QS 1–10 selesai dari teks Shamela edisi Sha'bani.
**Tanggal audit:** 1 Desember 2026.
**Auditor:** tim riset geometri (subagent).

### Konvensi label (standar lab)

- **TERVALIDASI** = klaim terverifikasi dari primer yang dibaca langsung (teks Shamela edisi Sha'bani,
  atau Tanzil v1.1 untuk nomor ayat). Di sini label ini berarti **atribusi terverifikasi**
  (benar bahwa al-Gharnathi berkata demikian), BUKAN penilaian bahwa kaitan itu benar secara
  tafsir/struktural.
- **DRAF** = belum dibaca dari primer; hanya dari daftar isi atau sumber sekunder.
- Nomor halaman = edisi Sha'bani (Wizarah al-Awqaf, Maroko, 1410 H/1990 M) menurut penomoran
  Shamela `[ترقيم الكتاب موافق للمطبوع]`. Hlm. awal tiap bab TERVALIDASI (penanda `***(1/NNN)***`
  terlihat langsung sebelum judul bab); hlm. akhir bab = turunan (hlm. awal bab berikut − 1).

---

## 1. Sumber primer yang dibaca langsung

| # | Sumber | Yang dibaca | Status |
|---|--------|-------------|--------|
| 1 | Teks Shamela, cermin `arabic-books.amuslim.org` (buku 1388) — `https://arabic-books.amuslim.org/علوم القرآن/Web/1388/001.htm` | Muqaddimah, Bab al-Ta'rif, bab QS 1–10 lengkap (baris 1–1225 dari 5004 baris) | **TERVALIDASI** — dibaca langsung |
| 2 | Cermin Shamela Sunniah `alsunniah.com/book/1978` | Daftar isi lengkap + metadata edisi | **TERVALIDASI** — dibaca langsung |
| 3 | Teks Tanzil v1.1 `hidden_files/tanzil/quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6…22e26f`, 6.236 ayat — hash cocok) | Verifikasi nomor ayat yang dikutip al-Gharnathi | **TERVALIDASI** — dicek per ayat, lihat §5 |
| 4 | Salinan PDF cetakan Dar Ibn al-Jawzi di archive.org (`0202Pdf`) | Kata pengantar + muqaddimah tahqiq (edisi ke-2) | **TERVALIDASI** (pendahuluan saja); teks isi OCR-nya terlalu rusak untuk verifikasi — lihat §5.3 |

### 1.1 Identitas kitab — TERVALIDASI

- **Judul:** *al-Burhan fi Tanasub Suwar al-Qur'an* (البرهان في تناسب سور القرآن)،
  disebut juga *al-Burhan fi Tartib Suwar al-Qur'an* (البرهان في ترتيب سور القرآن).
  Header Shamela: «الكتاب: البرهان فى تناسب سور القرآن (ويسمى: البرهان فى ترتيب سور القرآن)».
- **Pengarang:** Ahmad b. Ibrahim b. al-Zubayr al-Thaqafi al-Gharnathi, Abu Ja'far
  (أحمد بن إبراهيم بن الزبير الثقفي الغرناطي، أبو جعفر)، w. **708 H** (header Shamela + kata
  pengantar edisi Ibn al-Jawzi: «المتوفى سنة 708هـ»).
  Nama lengkap menurut muqaddimah tahqiq edisi Ibn al-Jawzi: Ahmad b. Ibrahim b. al-Zubayr
  b. Muhammad b. Ibrahim b. al-Zubayr … al-Thaqafi al-'Asimi al-Gharnathi.
  Tahun lahir 627 H hanya dari sumber sekunder (Wikipedia/artikel IQS) — **DRAF**, belum
  diverifikasi dari primer.
- **Edisi yang dibaca (primer):** tahqiq Muhammad Sha'bani, Wizarah al-Awqaf wa al-Shu'un
  al-Islamiyyah, Maroko, **1410 H / 1990 M**, 1 jilid, 386 hlm. (metadata alsunniah.com +
  header Shamela — keduanya cocok).
- **Edisi kedua (terverifikasi dari pendahuluannya saja):** tahqiq Dr. Sa'id b. Jum'ah
  al-Fallah, Dar Ibn al-Jawzi, cet. ke-2 (cet. ke-1: 1408 H, Universitas Islam Imam Muhammad
  b. Saud). Tahqiq memakai 2 naskah: (n1) Perpustakaan Nasional Tunis, 48 hlm., disalin
  12 Muharram 856 H; (n2) Khizanah 'Ammah, Rabat. Paginasi edisi ini **belum** dipetakan
  ke edisi Sha'bani — celah, lihat §6.

### 1.2 Pernyataan tujuan pengarang — TERVALIDASI (Muqaddimah, hlm. 180)

> «ثم قطعت بى قواطع الأيام عن تتميم رومى من ذلك وعملي، فاقتصرت بحكم الاضطرار في هذا
> الاختصار على توجيه ترتيب السور، وإن لم أر في هذا الضرب شيئا لمن تقدم وغبر، وإنما بدر
> لبعضهم توجيه ارتباط آيات في مواضع مفترقات، وذلك في الباب أوضح، ومجال الكلام فيه أفسح
> وأسرخ. أما تعلق السور على ما ترتب في الإمام، واتفق عليه الصحابة الأعلام فمما لم يتعرض
> له فيما أعلم، ولا قرع أحد هذا الباب ممن تأخر أو تقدم…»

Artinya: pengarang semula berencana membahas kaitan ayat dan surah secara luas, lalu
mempersempit (karena «قواطع الأيام») hanya pada **tawjih tartib al-suwar** — penjelasan
mengapa surah-surah tersusun dalam urutan mushaf seperti sekarang. Ia mengklaim belum
ada yang menulis tentang kaitan antar-surah dalam urutan mushaf sebelum dia.

### 1.3 Bab pendahuluan tentang tartib — TERVALIDASI (hlm. 181–185)

Bab «التعريف بترتيب السور: وهل ذلك بتوقيف من الشارع ﷺ أم هو من فعل الصحابة؟» membahas
apakah urutan surah tawqifi atau ijtihad sahabat (malik/jumhur: ijtihad; satu kelompok:
tawqifi), dan menegaskan bahwa dalam kedua pendapat pun «لابد من رعي التناسب، والتفات
التواصل والتجاذب». Contoh-contoh pasangan yang kaitannya «jelas» menurut pengarang
(hlm. 184) — TERVALIDASI:

> «وتدبر بعقلك وضوح ذلك في عدة سور كالأنفال وبراءة، والطلاق والتحريم، والتكوير
> والانفطار، والضحى وألم نشرح، والفيل وقريش، والمعوذتين إلى غير هذه السور مما لا
> يتوقف في وضوحه من له أدنى نظر.»

---

## 2. Sifat karya: RANTAI SEKUENSIAL antar-surah, BUKAN cincin intra-surah

**TERVALIDASI dari struktur kitab yang dibaca langsung.** Kitab ini:

1. Berjalan **surah demi surah mengikuti urutan mushaf** (QS 1 → 2 → 3 → … → 114).
2. Tiap bab surah **dibuka dengan kaitan surah itu dengan surah sebelumnya**
   («اتصالها بسورة…», «لما تضمنت سورة…», «لما قال تعالى…»).
3. Tidak ada satu pun skema cincin (A–B–C–B′–A′), pusat (pivot), atau pasangan cermin
   intra-surah di QS 1–10. Yang ada adalah **rantai maju**: akhir satu surah menyiapkan
   awal surah berikut; kadang satu bab merangkum blok yang sudah lewat (mis. penutup
   QS 10 → pembuka QS 11, lihat §4.10).
4. Karena itu untuk lab geometri: materi ini hanya boleh dipakai sebagai **lapis rantai
   antar-surah** («rantai Gharnathi»), terpisah dari model-model cincin intra-surah.
   **Jangan** memaksakan kaitan-kaitan ini menjadi pusat/pivot cincin.

Metode tiap bab surah menurut pengarang (terlihat langsung di QS 1–10): (a) menyebut
maksud/isi pokok surah secara ringkas; (b) mengaitkannya dengan isi surah sebelumnya;
(c) kadang memberi lebih dari satu wajah kaitan (mis. Ali 'Imran: tiga wajah; al-Anfal:
beberapa wajah). Klaim metode «menyebut juga kaitan akhir surah dengan awalnya»
hanya dikenal dari ringkasan sekunder (Wikipedia) — **DRAF**, belum diverifikasi
sendiri dari primer di luar QS 1–10.

---

## 3. Daftar bab lengkap — TERVALIDASI (judul bab, dari daftar isi Shamela)

Total **116 entri**: Muqaddimah + Bab al-Ta'rif + **114 bab surah** (QS 1–114).
Judul bab ditulis apa adanya seperti tercetak di daftar isi Shamela; nama standar
dalam kurung bila judul bab memakai nama lain. Isi bab QS 11–114 **DRAF**
(hanya judulnya yang terverifikasi; isinya belum dibaca).

| No. | Bab (seperti tercetak) | No. | Bab (seperti tercetak) |
|-----|------------------------|-----|------------------------|
| — | المقدمة (hlm. 178) | 58 | سورة المجادلة |
| — | باب التعريف بترتيب السور (hlm. 181) | 59 | سورة الحشر |
| 1 | سورة أم القرآن | 60 | سورة الممتحنة |
| 2 | سورة البقرة | 61 | سورة الصف |
| 3 | سورة آل عمران | 62 | سورة الجمعة |
| 4 | سورة النساء | 63 | سورة المنافقون |
| 5 | سورة المائدة | 64 | سورة التغابن |
| 6 | سورة الأنعام | 65 | سورة الطلاق |
| 7 | سورة الأعراف | 66 | سورة التحريم |
| 8 | سورة الأنفال | 67 | سورة الملك |
| 9 | سورة براءة (at-Tawbah) | 68 | سورة ن (al-Qalam) |
| 10 | سورة يونس | 69 | سورة الحاقة |
| 11 | سورة هود | 70 | سورة المعارج |
| 12 | سورة يوسف | 71 | سورة نوح |
| 13 | سورة الرعد | 72 | سورة الجن |
| 14 | سورة إبراهيم | 73 | سورة المزمل |
| 15 | سورة الحجر | 74 | سورة المدثر |
| 16 | سورة النحل | 75 | سورة القيامة |
| 17 | سورة الإسراء | 76 | سورة الإنسان |
| 18 | سورة الكهف | 77 | سورة المرسلات |
| 19 | سورة مريم | 78 | سورة عم (an-Naba') |
| 20 | سورة طه | 79 | سورة النازعات |
| 21 | سورة الأنبياء | 80 | سورة عبس |
| 22 | سورة الحج | 81 | سورة التكوير |
| 23 | سورة المؤمنين | 82 | سورة الانفطار |
| 24 | سورة النور | 83 | سورة التطفيف |
| 25 | سورة الفرقان | 84 | سورة الانشقاق |
| 26 | سورة الشعراء | 85 | سورة البروج |
| 27 | سورة النمل | 86 | سورة الطارق |
| 28 | سووة القصص [sic — salah cetak di TOC Shamela; maksudnya سورة القصص] | 87 | سورة الأعلى |
| 29 | سورة العنكبوت | 88 | سورة الغاشية |
| 30 | سورة الروم | 89 | سورة الفجر |
| 31 | سورة لقمان | 90 | سورة البلد |
| 32 | سورة السجدة | 91 | سورة الشمس |
| 33 | سورة الأحزاب | 92 | سورة الليل |
| 34 | سورة سبأ | 93 | سورة الضحى |
| 35 | سورة فاطر | 94 | سورة الشرح |
| 36 | سورة يس | 95 | سورة التين |
| 37 | سورة الصافات | 96 | سورة العلق |
| 38 | سورة ص | 97 | سورة القدر |
| 39 | سورة الزمر | 98 | سورة البينة |
| 40 | سورة المؤمن (Ghafir) | 99 | سورة الزلزلة |
| 41 | سورة حم السجدة (Fussilat) | 100 | سورة العاديات |
| 42 | سورة الشورى | 101 | سورة القارعة |
| 43 | سورة الزخرف | 102 | سورة التكاثر |
| 44 | سورة الدخان | 103 | سورة العصر |
| 45 | سورة الشريعة (al-Jathiyah) | 104 | سورة الهمزة |
| 46 | سورة الأحقاف | 105 | سورة الفيل |
| 47 | سورة القتال (Muhammad) | 106 | سورة قريش |
| 48 | سورة الفتح | 107 | سورة الماعون |
| 49 | سورة الحجرات | 108 | سورة الكوثر |
| 50 | سورة ق | 109 | سورة الكافرون |
| 51 | سورة الذاريات | 110 | سورة النصر |
| 52 | سورة الطور | 111 | سورة المسد |
| 53 | سورة والنجم (an-Najm) | 112 | سورة الإخلاص |
| 54 | سورة القمر | 113 | سورة الفلق |
| 55 | سورة الرحمن | 114 | سورة الناس |
| 56 | سورة الواقعة | | |
| 57 | سورة الحديد | | |

Catatan judul: pengarang memakai nama-nama lama/alternatif untuk sejumlah surah
(Mu'min, Ha Mim al-Sajdah, al-Shari'ah, al-Qital, Nun, 'Amma, Wa'l-Najm). Ini
judul bab menurut pengarang, bukan kekeliruan — TERVALIDASI dari daftar isi.

---

## 4. Ekstraksi pilot QS 1–10 (9 pasangan berurutan)

Setiap entri: kutipan pembuka bab (teks Arab seperti tercetak di Shamela), ringkasan
Indonesia, rujukan halaman edisi Sha'bani, label. Kutipan Qur'an di dalam teks
al-Gharnathi dikutip **seperti tercetak** (ortografi Shamela, kadang disingkat);
nomor ayat yang ia sebut dicek ke Tanzil — bila berbeda, dicatat di §5.

Hlm. awal bab (TERVALIDASI dari penanda Shamela):
Fatihah 186 · Baqarah 189 · Ali 'Imran 194 · Nisa' 197 · Ma'idah 199 · An'am 202 ·
A'raf 209 · Anfal 213 · Bara'ah 219 · Yunus 220 · Hud 222 (pembanding).

### 4.0 Bab QS 1 al-Fatihah — mengapa ia di depan (hlm. 186–188) — TERVALIDASI

> «قد ذكر الناس كيفية تضمنها مجملا لما تفصل في الكتاب العزيز بجملته. وهو أوضح وجه في
> تقدمها سوره الكريمة. ثم هي مما يلزم المسلمين حفظه، ولابد للمصلين من قرائتها، ثم
> افتتاحها بحمد الله سبحانه. وقد شرع في ابتداءات الأمور… وفيها تعقيب الحمد لله سبحانه
> بذكر صفاته الحسنى والإشارة إلى إرسال الرسل في قوله، "اهدنا" وقوله "صراط الذين أنعمت
> عليهم "… وذكر افتراق الخلق بذكر المهتدين، وذكر المغضوب عليهم ولا الضالين، وإن ملاك
> الهدى بيده، "وإياك نستعين " وهذا كله أشفى شيء في بيان التقديم.»

Ringkasan: al-Fatihah memuat secara ringkas (mujmal) apa yang dirinci seluruh
Kitab; wajib dihafal dan dibaca dalam salat; dibuka dengan hamdalah; menyebut
pengutusan rasul («اهدنا», «صراط الذين أنعمت عليهم»), perpecahan manusia
(مهتدون / مغضوب عليهم / ضالون), dan bahwa kendali hidayah di tangan Allah
(«وإياك نستعين»). Inilah alasan ia mendahului semua surah.

### 4.1 QS 1 → 2 (al-Fatihah → al-Baqarah), hlm. 189–193 — TERVALIDASI

Pembuka bab al-Baqarah:

> «لما قال العبد بتوفيق ربه "اهدنا الصراط المستقيم " قيل له: "ذلك الكتاب لا ريب فيه "
> (آية 2) هو مطلوبك وفيه أربك، وهو الصراط المستقيم "هدى للمتقين " (آية 2) القائلين
> اهدنا الصراط المستقيم والخائفين من حال الفريقين المغضوب عليهم ولا الضالين، فاتخذوا
> وقاية من العذاب خوف ربهم وتقواه بامتثال أمره ونهيه…»

Ringkasan: doa «اهدنا الصراط المستقيم» (1:6) dijawab oleh pembuka al-Baqarah
«ذَٰلِكَ الْكِتَابُ لَا رَيْبَ فِيهِ ۛ هُدًى لِّلْمُتَّقِينَ» (2:2): Kitab inilah
yang diminta, dan ia adalah al-sirat al-mustaqim itu. Lanjutan bab: al-Baqarah
memerinci siapa salik al-sirat (muttaqin: iman gaib, salat, infak — 2:3), siapa
yang menyimpang (tiga golongan: Yahudi, Nasrani, musyrik — dirinci hingga 2:176),
lalu kewajiban-kewajiban muttaqin mulai 2:177 («ليس البر») sampai penutup
«آمن الرسول» — berlawanan dengan ucapan Bani Israil «سمعنا وعصينا».
Penutup bab (hlm. 193–194): «فحصل من هذه السورة بأسرها بيان الصراط المستقيم على
الاستيفاء والكمال… وكأن العباد لما عُلِّموا (أن يقولوا) اهدنا الصراط المستقيم…
قيل لهم عليكم بالكتاب إجابة لسؤالهم…» — al-Baqarah = jawaban atas doa Fatihah,
dan pemetaan «المغضوب عليهم = اليهود» / «الضالون = النصارى» ditegaskan di sini.

### 4.2 QS 2 → 3 (al-Baqarah → Ali 'Imran), hlm. 194–196 — TERVALIDASI

Pembuka bab (tiga wajah kaitan, dinyatakan eksplisit):

> «اتصالها بسورة البقرة والله أعلم من جهات: إحداها ما تبين في صدر السورة مما هو
> إحالة على ما ضمن في سورة البقرة بأسرها. ثانيها الإشارة في صدر السورة أيضا إلى أن
> الصراط المستقيم قد بين شأنه لمن تقدم في كتبهم، وأن هذا (الكتاب) جاء مصدقا لها
> (نَزَّلَ عَلَيْكَ الْكِتَابَ بِالْحَقِّ مُصَدِّقًا لِمَا بَيْنَ يَدَيْهِ وَأَنْزَلَ
> التَّوْرَاةَ وَالْإِنْجِيلَ (3) مِنْ قَبْلُ هُدًى لِلنَّاسِ) ليبين لأمة محمد ﷺ،
> أن من تقدمهم قد بين لهم "وما كنا معذبين حتى نبعث رسولا". والثالثة قصة عيسى عليه
> السلام، وابتداء أمره من غير أب والاعتبار به نظير الاعتبار بآدم عليه السلام، ولهذا
> أشار قوله تعالى: "إن مثل عيسى عند الله كمثل آدم (آل عمران: 39)" [teks Shamela:
> 39 — ayatnya 3:59 per Tanzil, lihat §5].»

Ringkasan: (1) pembuka Ali 'Imran merujuk (ihalah) pada seluruh isi al-Baqarah;
(2) al-sirat al-mustaqim sudah dijelaskan kepada umat terdahulu dalam kitab mereka,
dan Qur'an datang membenarkan kitab-kitab itu (3:3–4); (3) kisah 'Isa tanpa ayah
adalah pasangan i'tibar bagi kisah Adam (3:59), sebagaimana kisah Adam dalam
al-Baqarah diikuti penyebutan Bani Israil, kisah 'Isa diikuti penyebutan Hawariyyin
dan Nasrani sampai ayat mubahalah. Lanjutan bab: 3:5 («إن الله لا يخفى عليه شيء»)
merujuk pada rincian perbuatan mereka di al-Baqarah; pembahasan muhkam–mutasyabih
menjelaskan «يضل به كثيرا ويهدى به كثيرا» (2:26).

### 4.3 QS 3 → 4 (Ali 'Imran → al-Nisa'), hlm. 197–198 — TERVALIDASI

> «لما تضمنت سورة البقرة ابتداء الخلق وإيجاد آدم عليه السلام من غير أب ولا أم،
> وأعقبت بسورة آل عمران لتضمنها - مع ما ذكر في صدرها - أمر عيسى عليه السلام وأنه
> كمثل آدم في (عدم) الافتقار إلى أب، وعلم الموقنون من ذلك أنه تعالى لو شاء لكانت
> سنة فيمن بعد آدم عليه السلام، (فكان سائر الحيوان لا يتوقف على أبوين، أو كان
> يكون) عيسى عليه السلام لا يتوقف إلا على أم فقط، أعلم سبحانه أن من عدا المذكورين
> عليهم السلام من ذرية آدم سبيلهم سبيل الأبوين فقال تعالى: "يَا أَيُّهَا النَّاسُ
> اتَّقُوا رَبَّكُمُ الَّذِي خَلَقَكُمْ مِنْ نَفْسٍ وَاحِدَةٍ وَخَلَقَ مِنْهَا
> زَوْجَهَا وَبَثَّ مِنْهُمَا رِجَالًا كَثِيرًا وَنِسَاءً".»

Ringkasan: al-Baqarah (Adam tanpa ayah–ibu) → Ali 'Imran ('Isa tanpa ayah, seperti
Adam) → al-Nisa' menegaskan kaidah umum: selain Adam dan 'Isa, keturunan Adam
lahir lewat dua orang tua (4:1). Maka al-Nisa' memerinci hukum yang lahir dari
kaidah itu: nikah, rahim, waris, mahram, islah suami-istri — dengan penekanan
tawasul/ulfah («اتقوا ربكم… واتقوا الله الذي تساءلون به والأرحام»). Karena
bangunannya adalah tawasul, hukum talak tidak disebut di sini (sudah lewat di
al-Baqarah). Surah ditutup dengan kalalah, kembali ke mawaris di awalnya.
Kaitan sampingan yang dicatat pengarang di akhir bab al-Anfal (hlm. 218–219,
TERVALIDASI): Ali 'Imran menyebut kejahatan Bani Israil (mis. «هؤلاء أهدى من
الذين آمنوا سبيلا», «إن الله فقير ونحن أغنياء»), karena itu seruan pembuka
beralih dari «يا أيها الذين آمنوا» menjadi «يا أيها الناس» — lebih menakutkan
dan lebih tepat susunannya.

### 4.4 QS 4 → 5 (al-Nisa' → al-Ma'idah), hlm. 199–201 — TERVALIDASI

> «لما بين تعالى حالة أهل الصراط المستقيم ومن تنكب عن نهجهم، ومآل الفريقين من
> المغضوب عليهم ولا الضالين، وبين لعباده المتقين ما فيه هداهم وبه خلاصهم أخذا
> وتركا… وكان النقض كل مخالفة، قال الله تعالى: لعباده المؤمنين: "يا أيها الذين
> آمنوا أوفوا بالعقود" لأن اليهود والنصارى إنما أتي عليهم من عدم الوفاء ونقض
> العهود فحذر المؤمنين. ولهذا الغرض والله أعلم ذكر هنا العهد المشار إليه في قوله
> تعالى: "وأوفوا بعهدي " (البقرة: 40) فقال تعالى: " ولقد أخذ الله ميثاق بني
> إسرائيل " إلى قوله: "فقد ضل سواء السبيل " (المائدة: 12).»

Ringkasan: poros al-Ma'idah adalah **al-wafa' bi al-'uhud** (memenuhi janji).
Setelah QS 2–4 menjelaskan siapa yang menyimpang dan mengapa (paling buruk:
orang yang dilaknat karena membangkang dan **melanggar janji** — «فبما نقضهم
ميثاقهم لعناهم»), al-Ma'idah dibuka dengan perintah «أوفوا بالعقود» (5:1)
sebagai peringatan agar mukmin tidak meniru mereka. Bab ini lalu menguraikan
mitsaq Bani Israil (5:12) dan Nasrani (5:14), rincian pelanggaran mereka,
peringatan soal pertanyaan yang tidak perlu (5:101 — «لا تسألوا عن أشياء»),
dan ditutup dengan kisah 'Isa (5:116–120): «هذا يوم ينفع الصادقين صدقهم» —
buah bagi orang yang menepati janji. Catatan pengarang di akhir bab (hlm. 201–202):
«فحصل من جملتها الأمر بالوفاء فيما تقدمها وحال من حاد ونقض، وعاقبة من وفى وأنهم
الصادقون، وقد أمرنا أن نكون معهم "يَا أَيُّهَا الَّذِينَ آمَنُوا اتَّقُوا اللَّهَ
وَكُونُوا مَعَ الصَّادِقِينَ (119)"» — kutipan 9:119, dipakai sebagai penutup
tematik (bukan dari al-Ma'idah).
Kaitan sampingan (hlm. 218–219, TERVALIDASI): al-Nisa' menyebut «فبظلم من الذين
هادوا حرمنا عليهم طيبات أحلت لهم» (4:160) sampai «وأكلهم أموال الناس بالباطل»,
maka al-Ma'idah menyusul dengan «أوفوا بالعقود» lalu rincian halal-haram agar
mukmin waspada terhadap apa yang menimpa mereka.

### 4.5 QS 5 → 6 (al-Ma'idah → al-An'am), hlm. 202–208 — TERVALIDASI

> «لما بين سبحانه وتعالى لعباده حال المتقين وهو الصراط المستقيم وأوضح تعالى ما
> يحذرون من جانبي الأخذ والترك، وبين حال من تنكب عنه ممن كان قد يلمحه وهم اليهود
> والنصارى وكونهم لم يلتزموا الوفاء، وحادوا عما أنهج لهم، وانقضى أمر الفريقين ذما
> لحالهم وبيانا لنقضهم وتحذيرا للمتقين أن يصيبهم ما أصابهم، وختم ذلك ببيان حال
> الموقنين في القيامة "يوم ينفع الصادقين صدقهم ". وقد كان انجرَّ مع ذلك ذكر مشركي
> العرب وصممهم عن الداعى، وعماهم عن الآيات فكانوا أشبه بالهائم منهم بالأناسي،
> أعقب ذلك تعالى بالإشارة إلى طائفة أومأت إلى النظر والاعتبار، فلم توفق لإصابة
> الحق، وقصرت عن الاستضاءة بأنوار الهدى وليسوا ممن يرجع إلى شريعة قد حرفت وغيرت،
> بل هم في صورة من هم أن يهتدى بهدى الفطرة، ويستدل بما بسط الله تعالى في
> المخلوقات، فلم يمعن النظر ولم يوفق فضل وهم المجوس وسائر الثنويه ممن كان قصارى
> أمره نسبة الفعل إلى النور والإظلام ولم يكن تقدم لهؤلاء ذكر ولا أخبار بحال فقال
> تعالى: (الْحَمْدُ لِلَّهِ الَّذِي خَلَقَ السَّمَاوَاتِ وَالْأَرْضَ وَجَعَلَ
> الظُّلُمَاتِ وَالنُّورَ).»

Ringkasan: QS 2–5 menuntaskan golongan menyimpang yang bersandar pada kitab
yang diubah (Yahudi, Nasrani) dan musyrik Arab yang buta terhadap ayat. Yang
belum disebut: golongan yang berpedoman pada **fitrah dan penalaran atas
makhluk** tetapi gagal — Majusi dan kaum dualis (tsanawiyyah) yang menisbatkan
perbuatan kepada Cahaya dan Kegelapan. Al-An'am dibuka untuk mereka:
«الحمد لله الذي خلق السماوات والأرض وجعل الظلمات والنور» (6:1) — Cahaya dan
Kegelapan itu makhluk, ada karena langit-bumi; begitu pula manusia dari tanah
(6:2). Bab ini lalu mengembangkan tema i'tibar (kisah Ibrahim 6:74–83 sebagai
teladan orang yang «mendengar sejak pandangan pertama»), tiga golongan manusia
(6:36 «إنما يستجيب الذين يسمعون», 6:122 «أومن كان ميتا فأحييناه»), dan penutup
tentang tegaknya hujah (6:149 «قل فلله الحجة البالغة», 6:157–158). Penutup bab
(hlm. 209): «وحصل من السور الأربع بيان أهل الصراط المستقيم وطبقاتهم في سلوكهم…
وبيان حال المتنكبين عن سلوكه من اليهود والنصارى وعبدة الأوثان والمجوس» —
**empat surah pertama setelah Fatihah (QS 2–5) + QS 6** menuntaskan peta
salik vs. menyimpang.

### 4.6 QS 6 → 7 (al-An'am → al-A'raf), hlm. 209–212 — TERVALIDASI

> «لما قال تعالى ابتداء بالاعتبار (أَلَمْ يَرَوْا كَمْ أَهْلَكْنَا مِنْ قَبْلِهِمْ مِنْ
> قَرْنٍ مَكَّنَّاهُمْ فِي الْأَرْضِ مَا لَمْ نُمَكِّنْ لَكُمْ وَأَرْسَلْنَا السَّمَاءَ
> عَلَيْهِمْ مِدْرَارًا وَجَعَلْنَا الْأَنْهَارَ تَجْرِي مِنْ تَحْتِهِمْ فَأَهْلَكْنَاهُمْ
> بِذُنُوبِهِمْ وَأَنْشَأْنَا مِنْ بَعْدِهِمْ قَرْنًا آخَرِينَ (6) ثم قال تعالى:
> (وَلَقَدِ اسْتُهْزِئَ بِرُسُلٍ مِنْ قَبْلِكَ فَحَاقَ بِالَّذِينَ سَخِرُوا مِنْهُمْ مَا
> كَانُوا بِهِ يَسْتَهْزِئُونَ (10) ثم قال تعالى: (قُلْ سِيرُوا فِي الْأَرْضِ ثُمَّ
> انْظُرُوا كَيْفَ كَانَ عَاقِبَةُ الْمُكَذِّبِينَ (11) ثم قال تعالى: (ولقد كذب رسل
> من قبلك فصبروا على ما كذبوا.... الآية " (الأنعام: 36) وقال تعالى: "ولقد أرسلنا
> إلى أمم من قبلك فأخذناهم بالبأساء والضراء...... الآية (الأنعام: 42) وقال تعالى:
> "يَا مَعْشَرَ الْجِنِّ وَالْإِنْسِ أَلَمْ يَأْتِكُمْ رُسُلٌ مِنْكُمْ يَقُصُّونَ
> عَلَيْكُمْ آيَاتِي" فوقعت الإحالة في هذه الآي على الاعتبار بالأمم السالفة وما كان
> منهم حين كذبوا أنبياءهم وهلاك تلك القرون بتكذيبهم وعتوهم وتسلية رسول الله ﷺ
> بجريان ما جرى له لمن تقدمه من الرسل (قَدْ نَعْلَمُ إِنَّهُ لَيَحْزُنُكَ الَّذِي
> يَقُولُونَ) فاستدعت الإحالة والتسلية بسط أخبار الأمم السالفة وهلاك تلك القرون
> الماضية، والإعلام بصبر الرسل عليهم السلام وتلطفهم في دعائهم ولم يقع في السور
> الأربع قبل سورة الأنعام مثل هذه الإحالة والتسلية، وقد تكررت في سورة الأنعام…»

Ringkasan: al-An'am berulang kali **merujuk (ihalah)** pada umat-umat terdahulu
yang dibinasakan karena mendustakan rasul (6:6, 6:10, 6:11, 6:34, 6:42, 6:130)
serta menghibur Nabi dengan nasib rasul sebelumnya. Rujukan dan hiburan itu
**menuntut** dibentangkannya kisah-kisah umat tersebut — maka datanglah
al-A'raf (dan surah-surah kisah sesudahnya sampai akhir Hud, 11:120:
«وكلا نقص عليك من أنباء الرسل ما نثبت به فؤادك»). Pembuka al-A'raf
«المص كتاب أنزل إليك فلا يكن في صدرك حرج منه» dibaca pengarang sebagai isyarat
bahwa Kitab ini mengandung kisah-kisah yang menghibur dan melapangkan dada.
Al-A'raf juga membentangkan kisah Adam dan kisah Bani Israil lebih rinci
daripada al-Baqarah (mis. hasad Iblis, penundaan, was-was — 7:11–25), dan
ditutup dengan perintah memaafkan (7:199 «خذ العفو») sebagaimana al-Baqarah
ditutup dengan perintah yang sama (2:109 «فاعفوا واصفحوا»).

### 4.7 QS 7 → 8 (al-A'raf → al-Anfal), hlm. 213–218 — TERVALIDASI

Wajah pertama (hlm. 213–214):

> «لما قص سبحانه على نبيه عليه السلام في سورة الأعراف أخبار الأمم وقطع المومنين
> من مجموع ذلك بأنه لا يكون الهدى إلا بسابقة السعادة لافتتاح السورة من ذكر
> الأشقياء بقصة إبليس وختمها بقصة بلعام، وكلاهما كفر على علم، ولم ينفعه ما قد
> كان حصل عليه، ونبه تعالى عباده على الباب الذي أتي منه على بلعام بقوله سبحانه
> "ولكنه أخلد إلى الأرض واتبع هواه " (الأعراف: 176) فأشار سبحانه إلى أن اتباع
> الأهواء أصل كل ضلال، نبهوا على ما فيه الحزم من ترك الأهواء جلة فقال تعالى:
> (يَسْأَلُونَكَ عَنِ الْأَنْفَالِ قُلِ الْأَنْفَالُ لِلَّهِ وَالرَّسُولِ) فكأن قد
> قيل لهم اتركوا ما ترون أنه حق واجب لكم وفوضوا في أمره لله وللرسول فذلك أسلم
> وأحزم في ردع أغراضكم وقمع شهواتكم، وترك أهوائكم…»

Ringkasan: al-A'raf dibuka dengan Iblis dan ditutup dengan Bal'am — dua orang
yang **kafir di atas ilmu**; pintu kebinasaan keduanya adalah **ittiba' al-hawa**
(7:176 «ولكنه أخلد إلى الأرض واتبع هواه»). Maka al-Anfal dibuka dengan soal
ghanimah Badar (8:1): serahkan urusan harta rampasan kepada Allah dan Rasul —
latihan menanggalkan hawa dan tafwidh — karena memaksakan «hak» atas harta itu
adalah jalan yang sama yang membinasakan Iblis dan Bal'am. Ini juga bab
«hasm al-dzara'i» (menutup jalan menuju hawa).
Wajah kedua (hlm. 217): al-A'raf 7:204 («وإذا قرىء القرآن فاستمعوا له»)
dijelaskan oleh al-Anfal 8:2 («إنما المؤمنون الذين إذا ذكر الله وجلت قلوبهم
وإذا تليت عليهم آياته زادتهم إيمانا») — beginilah cara mendengar yang benar,
bukan sekadar mendengar dengan telinga.
Wajah ketiga (hlm. 218–219): kisah Bani Israil dalam al-A'raf diakhiri wasiat
takwa («إن الذين اتقوا إذا مسهم طائف من الشيطان تذكروا», 7:201), lalu al-Anfal
membuka dengan memalingkan mukmin dari harta yang mereka perebutkan — penutup
yang sama polanya dengan al-Baqarah → Ali 'Imran (lihat §4.3).

### 4.8 QS 8 → 9 (al-Anfal → Bara'ah/at-Tawbah), hlm. 219 — TERVALIDASI

> «اتصالها بالأنفال أوضح من أن يتكلف توجيهه، حتى أن شدة المشابهة والالتئام - مع
> أن الشارع عليه السلام لم يكن بَيَّنَ انفصالهما - أوْجَبَ أن لا يفصل بينهما ببسم
> الله الرحمن الرحيم، وذلك أن الأنفال قد تضمنت الأمر بالقتال (وقاتلوهم حتى لا
> تكون فتنة) وبين أحكام الفرار من الزحف وحكم النسبة المطلوبة فيها بالثبوت ولحوق
> التأثيم للفار، وأنها على الضعف، وحكم الأسرى، وحكم ولاية المؤمنين ومن يدخل تحت
> هذه الولاية، ومن يخرج عنها، ثم ذكر في السورة الأخرى من عهد إليه من المشركين،
> والبراءة منهم إذا لم يوفوا، وحكم من استجار منهم إلى ما يتعلق بهذا وكله باب واحد،
> وأحكام متواردة على قضية واحدة وهو تحرير حكم المخالف، فالتحمت السورتان أعظم
> التحام ثم عاد الكلام إلى حكم المنافقين وهتك أسرارهم.»

Ringkasan: kaitan paling jelas dari sembilan pasangan ini — saking menyatunya
sampai keduanya tidak dipisah basmalah. Al-Anfal mengatur jihad (perintah
perang, hukum lari dari medan, tawanan, wala' mukmin); Bara'ah melanjutkan
bab yang sama: perjanjian dengan musyrik, pemutusan (bara'ah) bila mereka
tidak menepati, hukum musta'jir — semuanya «satu bab, hukum-hukum yang
berurutan atas satu perkara: menetapkan hukum terhadap penentang». Lalu
kembali ke hukum munafik dan pembongkaran rahasia mereka. Bab ini yang
terpendek di pilot (satu halaman, 219).

### 4.9 QS 9 → 10 (Bara'ah → Yunus), hlm. 220–221 — TERVALIDASI

> «لما تضمنت سورة براءة قوله تعالى: "إلاتنصروه فقد نصره الله " وقوله: "عفا الله
> عنك لم أذنت لهم " وقوله: (وَرَحْمَةٌ لِلَّذِينَ آمَنُوا مِنْكُمْ وَالَّذِينَ
> يُؤْذُونَ رَسُولَ اللَّهِ لَهُمْ عَذَابٌ أَلِيمٌ (61) " وقوله (لَقَدْ جَاءَكُمْ
> رَسُولٌ) إلى آخر السورة، إلى ما تخلل أثناء آى هذه السورة الكريمة مما شهد لرسول
> الله ﷺ بتخصيصه بمزايا السبق والقرب والاختصاص والملاطفة في الخطاب، ووصفه
> بالرأفة والرحمة، هذا مع ما انطوت عليه هي والأنفال من قهره أعداءه وتأييده ونصره
> عليهم وظهور دينه، وعلو دعوته وإعلاء لكلمته إلى غير هذا من نعم الله سبحانه عليه،
> كان ذلك كله مظنة لتعجب المرتاب وتوقف الشاك، ومثيرا لتحرك ساكن الحسد من العدو
> العظيم، ما مُنحه عليه السلام قال تعالى في هذه السورة: "أَكَانَ لِلنَّاسِ عَجَبًا
> أَنْ أَوْحَيْنَا إِلَى رَجُلٍ مِنْهُمْ أَنْ أَنْذِرَ النَّاسَ وَبَشِّرِ الَّذِينَ
> آمَنُوا أَنَّ لَهُمْ قَدَمَ صِدْقٍ عِنْدَ رَبِّهِمْ قَالَ الْكَافِرُونَ إِنَّ هَذَا
> لَسَاحِرٌ مُبِينٌ (2)».»

Ringkasan: Bara'ah (bersama al-Anfal) penuh dengan pujian dan keistimewaan
untuk Nabi: pertolongan Allah (9:40), pemaafan yang lembut (9:43), sifat
ra'uf–rahim (9:128), kemenangan atas musuh dan keunggulan dakwahnya.
Keistimewaan sebesar itu wajar menimbulkan **takjub dan sangkaan** orang yang
ragu («bagaimana mungkin seorang manusia biasa diberi wahyu?») — maka Yunus
dibuka dengan pertanyaan itu sendiri: «أكان للناس عجبا أن أوحينا إلى رجل منهم»
(10:2), lalu dijawab dengan penegasan rububiyyah Allah semata (10:3 dst.):
Dialah Pencipta–Pengatur, maka Dia berbuat di kerajaan-Nya sekehendak-Nya.
Yunus juga mengulang pola sangkaan umat terdahulu («ما أنتم إلا بشر مثلنا»)
dan ancaman bagi yang lalai dari ayat-ayat Allah.

### 4.10 Konteks penutup pilot: QS 10 → 11 (Yunus → Hud), hlm. 222–226 — TERVALIDASI

Bukan pasangan pilot, tetapi dicatat karena pengarang sendiri menutup blok QS 1–10
di sini. Pembuka bab Hud:

> «لما كانت سورة يونس عليه السلام قد تضمنت من آي التنبيه والتحريك للنظر، ومن
> العظات والتخويف والتهديد والترهيب والترغيب وتقريع المشركين والجاحدين والقطع بهم
> والإعلام بالجريان على حكم السوابق ووجوب التفويض والتسليم ما لم تشتمل على مثله
> سورة لتكرر هذه الأغراض فيها، وسبب تكرر ذلك فيها والله أعلم، أنها أعقبت بها
> السبع الطوال… فحصل من سورة الأعراف والأنفال وبراءة ويونس تفصيل ما كان أجمل فيما
> تقدمها، كما حصل مما تقدم تفصيل أحوال السالكين والمتنكبين، فلما تقرر هذا كله،
> أتبع المجموع بقوله: " كِتَابٌ أُحْكِمَتْ آيَاتُهُ ثُمَّ فُصِّلَتْ مِنْ لَدُنْ
> حَكِيمٍ خَبِيرٍ ".»

Dan (hlm. 225–226):

> «فلما تقدم هذا كله في السبع الطوال وما تلاها، أعقب ذلك بقوله: " كِتَابٌ أُحْكِمَتْ
> آيَاتُهُ ثُمَّ فُصِّلَتْ مِنْ لَدُنْ حَكِيمٍ خَبِيرٍ" ثم أتبع هذا بالايماء إلى فصول
> ثلاثة عليها مدار آى الكتاب، وهي فصل الإلهية وفصل الرسالة وفصل التكاليف. أما
> الأول فأشار إليه قوله: "أَلَّا تَعْبُدُوا إِلَّا اللَّهَ" وأما فصل الرسالة فأشار
> إليه سبحانه: "إِنَّنِي لَكُمْ مِنْهُ نَذِيرٌ وَبَشِيرٌ" وأما فصل التكاليف فأشار
> إليه قوله سبحانه: "وَأَنِ اسْتَغْفِرُوا رَبَّكُمْ ثُمَّ تُوبُوا إِلَيْهِ"…»

Ringkasan: menurut pengarang, Yunus adalah surah peringatan yang paling padat
(mengulang nasihat, ancaman, dan celaan terhadap musyrik) justru karena ia
datang **sesudah as-Sab' al-Tiwal** (tujuh surah panjang) — penegasan sesudah
penjelasan tuntas. QS 7–10 (A'raf, Anfal, Bara'ah, Yunus) memerinci apa yang
masih ringkas sebelumnya. Setelah semua itu ditegakkan, Hud dibuka dengan
«كتاب أحكمت آياته ثم فصلت» (11:1) sebagai meterai atas keseluruhan blok, lalu
merangkum tiga poros seluruh Kitab: uluhiyyah, risalah, taklif.

### Tabel ringkas 9 kaitan (pilot)

| Pasangan | Inti kaitan menurut al-Gharnathi | Hlm. |
|----------|----------------------------------|------|
| 1 → 2 | Doa «اهدنا» (1:6) dijawab «ذلك الكتاب… هدى للمتقين» (2:2) | 189 |
| 2 → 3 | Tiga wajah: ihalah ke isi Baqarah; Qur'an membenarkan kitab terdahulu (3:3–4); 'Isa–Adam (3:59) | 194 |
| 3 → 4 | Adam tanpa ayah–ibu → 'Isa tanpa ayah → kaidah umum: manusia lahir dari dua orang tua (4:1); hukum nikah/waris | 197 |
| 4 → 5 | Setelah rincian penyimpangan karena naqd al-'ahd, Ma'idah dibuka «أوفوا بالعقود» (5:1) — poros wafa' | 199 |
| 5 → 6 | Golongan yang belum dibahas: Majusi/dualis (fitrah gagal) — An'am dibuka «الحمد لله… وجعل الظلمات والنور» (6:1) | 202 |
| 6 → 7 | Ihalah An'am ke umat terdahulu menuntut dibentangkannya kisah mereka — A'raf dst. | 209 |
| 7 → 8 | Iblis & Bal'am kafir di atas ilmu karena hawa (7:176) → Anfal melatih tafwidh soal ghanimah (8:1) | 213 |
| 8 → 9 | Satu bab jihad yang sama; saking menyatu sampai tanpa basmalah pemisah | 219 |
| 9 → 10 | Pujian/keistimewaan Nabi di 8–9 menimbulkan takjub → Yunus dibuka «أكان للناس عجبا…» (10:2) | 220 |

---

## 5. Catatan keandalan teks (temuan audit)

### 5.1 Nomor ayat dalam teks Shamela: 10 selisih terverifikasi — TERVALIDASI (cek Tanzil)

Kutipan lafaz ayatnya cocok dengan Tanzil, tetapi **nomor ayat yang tercetak di
Shamela kadang salah** (pola konsisten: kekeliruan digit — kemungkinan OCR atau
cetakan; tidak dapat diputuskan dari Shamela saja, lihat §5.3). Semua nomor di
bawah ini sudah dicek langsung ke Tanzil v1.1:

| Teks Shamela (seperti tercetak) | Yang benar per Tanzil | Lokasi di Shamela |
|--------------------------------|-----------------------|-------------------|
| «إن مثل عيسى عند الله كمثل آدم (آل عمران: 39)» | 3:59 | bab Ali 'Imran, hlm. 194 |
| «أولئك الذين هدى الله فبهداهم اقتده (الأنعام 95)» | 6:90 | bab Fatihah, hlm. 187 |
| «إن الصلاة تنهى عن الفحشاء والمنكر (العنكبوت 43)» | 29:45 | bab Baqarah, hlm. 189 |
| «فقد جاءكم بينة من ربكم وهدى ورحمة (آية: 137)» | 6:157 | bab An'am, hlm. 209 |
| «هل ينظرون إلا أن تأتيهم الملائكة… (الآية: 138)» | 6:158 | bab An'am, hlm. 209 |
| «واتل عليهم نبأ الذي آتيناه آياتنا… (الأعراف: 173)» | 7:175 | bab A'raf, hlm. 211 |
| «لا تحرموا طيبات ما أحل الله لكم ولا تعتدوا (آية: 89)» | 5:87 | bab Ma'idah, hlm. 201 |
| «إنما الخمر والميسر والأنصاب والأزلام… (آية: 95)» | 5:90 | bab Ma'idah, hlm. 201 |
| «لا تسألوا عن أشياء إن تبد لكم تسؤكم (آية: 151)» | 5:101 | bab Ma'idah, hlm. 202 |
| «يا أيها الذين آمنوا عليكم أنفسكم (آية: 103)» | 5:105 | bab Ma'idah, hlm. 202 |

Nomor-nomor lain yang dikutip pengarang dan dicek ke Tanzil ternyata **cocok**:
2:2, 2:26, 2:124, 2:140, 2:163, 2:177, 2:255; 3:3, 3:5, 3:100; 4:1, 4:160;
5:1, 5:12, 5:13, 5:82, 5:97, 5:102; 6:1, 6:6, 6:10, 6:11, 6:34, 6:36, 6:42,
6:122, 6:130, 6:149; 7:176, 7:199, 7:201, 7:204; 8:1, 8:2, 8:7, 8:21, 8:39;
9:40, 9:43, 9:61, 9:128; 10:2, 10:57, 10:108; 11:1, 11:120.
Catatan: nomor 6:34 benar, tetapi lafaznya dalam teks Shamela («ولقد كذب رسل من قبلك»)
sedikit berbeda dari Tanzil («وَلَقَدْ كُذِّبَتْ رُسُلٌ مِّن قَبْلِكَ») — dikutip seperti
tercetak, bukan parafrasa auditor.
Juga: «كونوا مع الصادقين» yang dikutip di akhir bab Ma'idah dengan «(119)» adalah
9:119 (at-Tawbah), bukan ayat al-Ma'idah — pengarang memakainya sebagai penutup
tematik, bukan sebagai kutipan dari surah itu.

**Konsekuensi:** dalam dossier ini nomor ayat mengikuti Tanzil bila sudah dicek;
bila belum dicek, nomor ditulis «seperti tercetak» dan tidak dijamin. Kutipan Arab
di §4 disalin seperti tercetak di Shamela (termasuk singkatan «…الآية» dan
ejaan «المومنين» tanpa hamzah) — bukan teks Tanzil byte-identik.

### 5.2 Celah penanda halaman di cermin Shamela

- Penanda `***(1/188)***` tidak tampak di teks cermin (lompat dari 187 ke 189);
  penanda `***(1/215)***` tidak tampak (lompat dari 214 ke 216, bab al-Anfal).
  Ini celah tampilan cermin, bukan celah isi — teks babnya berkesinambungan.
- Penanda `***(1/178)***` (awal Muqaddimah) sampai `***(1/229)***` (bab Yusuf)
  terlihat berurutan selebihnya di rentang yang dibaca.

### 5.3 Edisi Ibn al-Jawzi (archive.org): OCR isi tidak dapat dipakai

Salinan PDF cetakan ke-2 Dar Ibn al-Jawzi ditemukan di archive.org (item `0202Pdf`).
Kata pengantar penerbit, muqaddimah tahqiq, dan daftar naskah **terbaca** dan
mengonfirmasi: pengarang w. 708 H; tahqiq Sa'id b. Jum'ah al-Fallah; cet. 1 tahun
1408 H; dua naskah (Tunis + Rabat). Namun **teks isi hasil OCR-nya rusak berat**
(huruf terbalik/teracak, mis. judul «رالغرآن ناسو») sehingga tidak dapat dipakai
untuk memverifikasi nomor ayat §5.1 atau memetakan paginasi edisi ini.
Pertanyaan apakah selisih nomor ayat §5.1 berasal dari cetakan Sha'bani, dari
OCR Shamela, atau dari naskah — **belum terjawab**, perlu cek cetakan langsung.

---

## 6. Celah yang tersisa (jangan diisi dari sekunder)

1. **Isi bab QS 11–114 belum dibaca.** Hanya judul babnya yang TERVALIDASI dari
   daftar isi (§3). Ekstraksi rantai QS 10→11 s.d. 113→114 masih terbuka.
   Perkiraan volume: ~160 hlm. lagi (hlm. 222–386 edisi Sha'bani).
2. **Paginasi edisi Ibn al-Jawzi belum dipetakan** ke edisi Sha'bani (butuh baca
   cetakan/PDF langsung, bukan OCR).
3. **Tradisi naskah:** klaim sekunder (artikel Persia, Salmizadeh, IQS) bahwa satu
   naskah hanya memuat kaitan sampai antara al-Qamar dan an-Najm, dan bahwa
   al-Biqa'i menyalin isi *al-Burhan* secara penuh dalam *Nazm al-Durar* — keduanya
   **DRAF/sekunder**, belum diverifikasi; jangan dipakai sebagai fakta lab sebelum
   dicek ke *Nazm al-Durar* atau ke muqaddimah tahqiq.
4. **Tahun lahir 627 H** — sekunder saja (Wikipedia/artikel IQS), belum dari primer.
5. **Metode «akhir surah ↔ awal surah»** di dalam satu surah (disebut ringkasan
   sekunder) — belum diverifikasi sendiri dari primer; di QS 1–10 tidak ditemukan
   contoh eksplisitnya sebagai pola tetap.
6. **Kutipan hadis di dalam bab** (mis. hadis Hudhayfah tentang «الإسلام ثمانية
   أسهم» di bab Ma'idah, hlm. 199–200) — disalin seperti tercetak; takhrij dan
   keabsahannya tidak diaudit di sini.

---

## 7. Implikasi untuk lab geometri (rekomendasi riset, bukan keputusan)

1. **Gunakan sebagai lapis rantai antar-surah, bukan model cincin.** Sembilan kaitan
   QS 1–10 di §4 adalah klaim sekuensial yang terverifikasi atribusinya; bila kelak
   masuk prototipe, tempatnya adalah lapis «rantai antar-surah (Gharnathi)»,
   terpisah dari model cincin intra-surah.
2. **Jangan jadikan kaitan ini pivot.** Tidak satu pun dari sembilan kaitan itu
   menyebut pusat/poros surah. Memaksakannya menjadi cincin melanggar sifat sumber.
3. **Kaitan 8→9 (Anfal–Bara'ah)** adalah yang paling kuat secara tekstual
   («التحمت السورتان أعظم التحام») dan satu-satunya yang pengarang sendiri
   nyatakan «أوضح من أن يتكلف توجيهه» — kandidat pertama bila lapis rantai
   dibangun.
4. **Kaitan 6→7 (An'am→A'raf)** relevan dengan lab: ia menjelaskan mengapa blok
   kisah umat (A'raf–Hud) datang sesudah blok penetapan jalan (Baqarah–An'am) —
   berguna sebagai konteks blok, bukan sebagai cincin QS 7.
5. **Langkah lanjut yang disarankan:** (a) lanjutkan ekstraksi QS 11–114 dari teks
   Shamela yang sama (metode sudah terbukti); (b) cek cetakan Ibn al-Jawzi
   langsung untuk menjawab §5.1/§5.3; (c) bandingkan rantai Gharnathi dengan
   rantai al-Biqa'i (*Nazm al-Durar*) dan as-Suyuti (*Tanasuq al-Durar*) untuk
   QS 1–10 sebelum lapis rantai diputuskan masuk prototipe.

---

## Sumber (yang dibaca langsung)

- Ibn al-Zubayr al-Gharnathi, *al-Burhan fi Tanasub Suwar al-Qur'an*, tahqiq
  Muhammad Sha'bani, Wizarah al-Awqaf, Maroko, 1410 H — teks Shamela (cermin
  arabic-books.amuslim.org, buku 1388; cermin alsunniah.com/book/1978).
  Diakses 1 Desember 2026.
- Ibn al-Zubayr al-Gharnathi, *al-Burhan fi Tanasub Suwar al-Qur'an*, tahqiq
  Sa'id b. Jum'ah al-Fallah, Dar Ibn al-Jawzi, cet. 2 — salinan PDF archive.org
  (item `0202Pdf`); hanya pendahuluan yang terbaca.
- Tanzil v1.1 `quran-uthmani-txt2.txt` (SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`)
  untuk verifikasi nomor ayat §5.1.

## Sumber sekunder (hanya untuk konteks, TIDAK dipakai sebagai fakta)

- Artikel Wikipedia Arab «البرهان في تناسب سور القرآن» (daftar edisi; ringkasan
  metode — termasuk poin «akhir surah ↔ awal surah» yang belum terverifikasi).
- Salmizadeh, «البرهان في ترتيب سور القرآن» (IQS, Univ. Isfahan) — klaim tradisi
  naskah (satu naskah berhenti di al-Qamar/an-Najm; penyalinan penuh oleh
  al-Biqa'i). **DRAF.**
