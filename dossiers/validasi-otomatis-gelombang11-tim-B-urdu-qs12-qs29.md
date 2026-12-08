# Validasi Otomatis Gelombang 11 — Tim B: Tamhid Urdu QS 12 (Yusuf) & QS 29 (al-'Ankabut) + QS 29 Inggris (Vol. 5)

**Tim:** B (subagent depth-2, proposal-only) · **Tanggal:** 2026-12-08
**Sesi:** `12a8fe95-7857-408f-bf80-6220331d626b` · **Koordinator/orchestrator:** `01a25760-199f-79b3-bb7c-504c2fa5851f`
**Konteks lab:** prototipe 202 model; baseline hero 202, hijau 137, DRAF 63, SEBAGIAN 2; §9A terakhir 230.
**Sifat dokumen:** PROPOSAL-ONLY. Tanpa edit prototipe, tanpa perubahan status, tanpa push GitHub, tanpa email, tanpa Agent37, tanpa ILL, tanpa portal, tanpa main chat.

---

## 1. Ringkasan eksekutif

| Surah | Pertanyaan | Hasil | Status |
|---|---|---|---|
| QS 12 Yusuf — tamhid **Urdu** | Bernomor atau prosa? | **PROSA tanpa nomor.** Tamhid terdiri dari (الف) عمود (prosa), (ب) مطالب کا تجزیہ (satu paragraf prosa, hanya mengutip Yusuf 90), (ج) daftar bernomor 1–5 berupa **alasan** mengapa kisah Yusuf adalah *aḥsan al-qaṣaṣ* — **bukan** rentang ayat. | **TERBLOKIR** — tidak ada model dari tamhid Urdu (konsisten dengan Analysis Inggris yang juga prosa, Vol. 4 PDF hlm. 144–145). |
| QS 29 al-'Ankabut — tamhid **Urdu** | Bernomor atau prosa? | **BERNOMOR — 8 rentang** pada bagian (ب) مطالب کا تجزیہ: 1–7, 7–13, 14–40, 41–45, 46–52, 53–55, 56–60, 61–69. Bagian (الف) عمود adalah prosa. | **DIUSULKAN model `ankabutIslahi`** (lihat §7). Keputusan koordinator diperlukan untuk ayat 7 (tumpang tindih di dua segmen apa adanya) vs normalisasi 1–6/7–13. |
| QS 29 al-'Ankabut — edisi **Inggris** (tugas tambahan) | Apakah Vol. 5 Inggris memuat QS 29? | **TIDAK. Berakhir di QS 28.** Tafsir terakhir: QS 28 ayat 88 + kolofon 29 Maret 1974. | **TERBLOKIR** — tidak ada Analysis Inggris QS 29 dalam sumber gratis. |

**Koreksi pemetaan volume (temuan penting):** Urdu **Vol. 5 = QS 20–28** (BUKAN 20–29 seperti diduga dari nama berkas Inggris). QS 29 membuka Urdu **Vol. 6 = QS 29–39**. Pemetaan terverifikasi dari daftar isi OCR primer (lihat §3). Ini menjelaskan mengapa QS 29 terlewat di semua gelombang: edisi Inggris memang punya celah di QS 29 (Vol. 5 berakhir QS 28; Vol. 6 mulai QS 30).

**Peringatan kejujuran label (wajib dibaca koordinator/pengguna):** label TERVALIDASI lab selama ini = **atribusi edisi Inggris (Saleem) yang dibaca langsung**. Model `ankabutIslahi` yang diusulkan di sini bersumber dari **edisi Urdu** (bukan Inggris). Atribusi Urdu **butuh putusan pengguna tersendiri** — jangan disajikan sebagai TERVALIDASI atribusi Inggris tanpa putusan itu. Usulan ini diajukan sebagai model **sekuensial, pivotIndex -1**, dengan provenansi Urdu yang dicatat lengkap (§7).

---

## 2. Rute yang dicoba + hasil per rute

| # | Rute | Hasil | Keterangan |
|---|---|---|---|
| 1 | `ghamidi.tv/books/tadabbur-e-quran-vol-4-132` (ghamidi.tv, Urdu Vol. 4, Faran Foundation 2016, 769 hlm.) | **Gagal-baca** | Fetch teks hanya mengembalikan metadata laman (judul, 30 Mar 2016, 9012 View) — tidak ada isi. Bukan bukti tidak ada. |
| 2 | `amin-ahsan-islahi.org/urdu-books/` → `/read/tadabbur-e-quran-vol-4/` | **Gagal-baca** | Penampil PDF JS ("Loading the scan…") — fetch teks gagal. |
| 3 | **archive.org item `tadabbur-e-quran`** (Urdu, edisi Faran Foundation 2009) — metadata `https://archive.org/metadata/tadabbur-e-quran` | **BERHASIL — rute primer** | Vol. 1–9 lengkap (PDF + EPUB + `djvu.txt` OCR Tesseract lang-urd + hOCR). Diunduh via pola `https://archive.org/download/tadabbur-e-quran/<nama-berkas>` yang diturunkan dari metadata. Berkas dipakai: `tadabbur-e-quran-vol-4_djvu.txt` (md5 `035576b964135884d6fafaa2d2a0cae3`, 1.429.760 byte, 46.459 baris, 719 hlm. pindaian); `tadabbur-e-quran-vol-5_djvu.txt` (md5 `28294bddda4981817dc915368b6e88f7`, 1.524.897 byte, 50.632 baris, 745 hlm. pindaian); `tadabbur-e-quran-vol-6_djvu.txt` (29.466 baris, 459 hlm. pindaian). |
| 4 | archive.org item `islahi_tadabbur_al_quran` (terjemahan Inggris) — metadata `https://archive.org/metadata/islahi_tadabbur_al_quran` | **Dibaca (daftar isi)** | Vol. 1 (QS 1–2), Vol. 2 (QS 3–5), Vol. 3 (QS 6–9), Vol. 4 (QS 10–19), Vol. 5 (QS 20–29 menurut nama berkas — **salah**, isinya 20–28, lihat §6), Vol. 6 (QS 30–39), Vol. 7 (QS 40–51), dst. |
| 5 | archive.org item `tadabbur_eng` (Inggris per-surah) — metadata `https://archive.org/metadata/tadabbur_eng` | **Dibaca (daftar berkas)** | Tidak ada berkas `29 Surah Ankabut` sama sekali (`Ankabut` = 0 hasil; `29 Surah` = 0 hasil pada daftar berkas) — konfirmasi independen kedua atas celah QS 29 Inggris. |
| 6 | `equranlibrary.com` | **Tidak ada Islahi** | Hasil pencarian hanya menampilkan halaman Tafheem/Fahm/Baseerat/Aasan dengan tab "Surah Introduction" — tidak ada tafsir Tadabbur/Islahi di situs ini. |
| 7 | Rekhta (`rekhta.org`, Tadabbur-e-Quran Vol. 005, Faran Foundation 1983) | **TIDAK dipakai** | Batas 5 halaman gratis/tahun ("You have exhausted 5 free content pages per year. Register…"); registrasi/bayar dilarang oleh tugas. |
| 8 | `islamone.app` (mis. `/quran/29/1`, `/quran/translations/islahi`) | **Tidak memuat tamhid** | Hanya terjemahan Urdu Islahi per ayat + kutipan tafsir per ayat. Halaman QS 29:1 menampilkan kutipan Tadabbur untuk ayat 1–2 ("1۔ الفاظ کی تحقیق اور آیات کی وضاحت" / الم۔ احسب الناس…) — itu tafsir per ayat, **bukan** tamhid/Analysis surah. |
| 9 | `voiceofquran5.com` | **Tidak dipakai** | Pendahuluan Maududi (Tafheem), bukan Islahi. |
| 10 | **Blogspot `urdu-daira-maarif-e-quran.blogspot.com`** — reproduksi verbatim tamhid, mengutip "تدبر قرآن از امین احسن اصلاحی" | **BERHASIL — sumber sekunder untuk digit bersih** | QS 12: `/2017/11/12.html` (66 baris, tamhid lengkap). QS 29: `/2017/11/29.html` (51 baris, tamhid lengkap). Ditriangulasi dengan OCR primer archive.org (prosa cocok verbatim; sebagian digit rentang QS 29 terbaca di OCR primer, lihat §5.3). |
| 11 | Berkas lokal koordinator: `~/workspace/goals/qur-an-corpus-lab/hidden_files/tadabbur-e-quran-vol-5-english.pdf` | **Dibaca penuh (tugas tambahan)** | 580 halaman, md5 `4a27c681ce91bd52e359c2f1e4d5e29c`, 9.273.806 byte, terverifikasi cocok. URL asal: `https://amin-ahsan-islahi.org/pdfs/tadabbur-e-quran-vol-5-english.pdf`. Lihat §6. |

---

## 3. Pemetaan volume Urdu (terverifikasi dari daftar isi OCR primer)

Tugas 3 meminta verifikasi "Urdu Vol. 4 = QS 10–19" — **TERVERIFIKASI**, dan pemetaan dua volume berikutnya ikut terverifikasi (dengan satu koreksi terhadap dugaan awal):

- **Urdu Vol. 4 = QS 10–19** — Yunus, Hud, Yusuf, Ra'd, Ibrahim, Hijr, Nahl, Bani Isra'il, Kahf, Maryam. Bukti: fihrist `tadabbur-e-quran-vol-4_djvu.txt` baris 80–99. (Edisi ghamidi.tv 2016: 769 hlm.; edisi Faran Foundation 2009 di archive.org: 719 hlm. pindaian — paginasi berbeda, isi sama.)
- **Urdu Vol. 5 = QS 20–28** (BUKAN 20–29). Bukti: tafsir Qasas berakhir ~baris 47747 (`مضمون آیات 85–88`, teks Arab 28:84–88, kolofon ~1974); daftar isi rinci mulai baris 47759: Taha, Anbiya (48111), Hajj, Mu'minun, Nur (49086), Furqan (49521), Shu'ara (49779), Naml, Qasas (50321); berkas berakhir baris 50632 dengan entri Qasas (Musa, Fir'aun, Qarun) **tanpa judul Ankabut**. `عنکبوت` = 0 hasil, `مکڑی` = 0 hasil, `نکب` = 4 hasil (noise).
- **Urdu Vol. 6 = QS 29–39** — Ankabut 29, Rum 30, Luqman 31, Sajdah 32, Ahzab 33, Saba 34, Fatir 35, Ya-Sin 36, Saffat 37, Sad 38, Zumar 39. Bukti: fihrist `tadabbur-e-quran-vol-6_djvu.txt` baris 74–100.

**Konsekuensi:** QS 30+ sudah punya model Inggris (dari Inggris Vol. 6 — Gelombang 9: `rumIslahi`, `luqmanIslahi`, `fatirIslahi`, `yasinIslahi`, `saffatIslahi`, `sadIslahi`, `zumarIslahi`), QS 28 masuk di Gelombang 8 (`qasasIslahi`, dari Inggris Vol. 5) — QS 29 adalah satu-satunya surah di rentang 28–39 yang terlewat, persis karena celah edisi Inggris. Tamhid Urdu Vol. 6 menutup celah itu.

---

## 4. QS 12 Yusuf — tamhid Urdu: PROSA TANPA NOMOR (TERBLOKIR)

### 4.1 Sumber

Reproduksi bersih (sekunder, verbatim): `https://urdu-daira-maarif-e-quran.blogspot.com/2017/11/12.html` — "12۔ سورہ یوسف: تعارف، مضامین اور مطالب کا تجزیہ - مولانا امین احسن اصلاحی", sumber dikutip di akhir halaman: "(حوالہ: تدبر قرآن از امین احسن اصلاحی)".
Silang primer: OCR Urdu Vol. 4, wilayah baris 10970–11239 (Hud berakhir ~10960; footer Yusuf "لیوسٹ ٣" di baris 11239; pembahasan mimpi Yusuf di 11411+) — prosa berkesinambungan, tidak ada daftar rentang yang terbaca.

### 4.2 Struktur tamhid (tiga bagian, semuanya prosa)

**(الف) سورۃ کا عمود** — prosa. Mengutip tamhid Yunus (kelompok surah Yunus–Nur): "سورتوں کا یہ گروپ سورۃ یونس سے شروع ہوا ہے۔ ہم اس پورے گروپ کے عمود پر، سورۃ یونس کی تفسیر کی تمہید میں، ایک جامع تبصرہ کرچکے ہیں…" — lalu mengutip kembali 'amud kelompok itu (pertarungan hak–batil berakhir dengan kemenangan Nabi dan kaum mukminin, kehinaan Quraisy; dsb.). **Tidak ada rentang ayat.**

**(ب) سورۃ کے مطالب کا تجزیہ** — SATU paragraf prosa. Kutipan kunci (awal dan akhir):

> "بعینہ یہی مقصد اس سرگزشت کا بھی ہے جو سورۃ یوسف میں مذکور ہوئی ہے۔ بس یہ فرق ہے کہ پچھلی سورتوں میں متعدد انبیاء کی سرگزشتیں سنائی گئی ہیں، اس میں ایک ہی سرگزشت نے پوری سورۃ کو گھیر لیا ہے اور اس کو احسن القصص (بہترین سرگزشت) سے تعبیر فرمایا گیا ہے اور آخر میں خلاصۂ سرگزشت ان الفاظ میں سامنے آیا ہے۔ 'انہ من یتق ویصبر فان اللہ لا یضیع اجر المحسنین : بے شک جو تقوی اختیار کریں گے اور ثابت قدم رہیں گے تو اللہ ایسے خوب کاروں کے اجر کو ضائع نہیں کرے گا' (یوسف :90)۔"

Satu-satunya rujukan ayat dalam bagian ini adalah **Yusuf 90** (khulasah kisah) — bukan pembagian rentang. **Tidak ada pembagian bernomor.**

**(ج) قصہ یوسف کے احسن القصص ہونے کے بعض وجوہ** — daftar bernomor **1–5** yang WAJIB TIDAK disalahartikan sebagai pembagian rentang. Judulnya sendiri berkata "بعض وجوہ" (sebagian alasan/sebab), dan isinya adalah **lima alasan** mengapa kisah Yusuf disebut *aḥsan al-qaṣaṣ*, masing-masing berupa prosa panjang, contoh:

> "1۔ یوں تو قرآن میں حضرت انبیاء علیہم السلام اور ان کی قوموں کے درمیان کشمکش کے جتنے واقعات بھی بیان ہوئے ہیں سب ہی عبرت و رہنمائی کے لیے بیان ہوئے ہیں… لیکن خاص طور پر حضرت یوسف (علیہ السلام) اور ان کے بھائیوں کی یہ سرگزشت تو گویا ایک آئینہ ہے جس میں آنحضرت (صلی اللہ علیہ وآلہ وسلم) کو پہلے سے وہ تمام حالات دکھا دیے گئے جو آپ کی قوم کے ہاتھوں آپ کو پیش آنے تھے۔"

Alasan 2–5 (ringkas, glos Tim B — DRAF): (2) musuh Nabi pun dapat melihat nasib mereka dalam cermin kisah ini; (3) kisah ini memuat keindahan cinta namun tetap menjaga akhlak dan menampilkan karakter luhur Yusuf; (4) peristiwa-peristiwa menakjubkan namun tetap runtut dan wajar; (5) Yusuf menghimpun keindahan lahir–batin, kecerdasan, kesucian, kenabian, kekuasaan, kesucian diri, dan pemaafan. **Tidak satu pun dari lima butir ini memuat rentang ayat.**

### 4.3 Triangulasi

- **OCR primer Vol. 4** (baris 10970–11239): konsisten prosa; namun OCR Urdu rusak berat sehingga pencarian eksak gagal (`یوسف` = 0 hasil, `تمہید` = 0 hasil, `تہید` = 0 hasil; `لیوسٹ`/`وسف` hanya footer/fragmen). Ketidakhadiran angka yang terbaca di OCR **bukan bukti mutlak** — tetapi triangulasi dengan (a) teks bersih blogspot yang lengkap dan (b) Analysis Inggris (prosa, Vol. 4 PDF hlm. 144–145) konsisten: **QS 12 = prosa di kedua edisi**.
- **DILARANG dan TIDAK dilakukan:** menurunkan rentang dari judul bagian tafsir Inggris QS 12 (I 1–6 … VI 102–111) — itu judul bagian tafsir, bukan Analysis.

### 4.4 Status QS 12

**TERBLOKIR — tidak ada model Islahi dari tamhid Urdu QS 12.** Tidak ada pembagian bernomor yang dapat diusulkan; tidak ada ubin yang dapat diverifikasi. Satu-satunya jalan ke depan untuk QS 12 adalah sumber lain di luar tamhid (bukan tugas Tim B ini).

---

## 5. QS 29 al-'Ankabut — tamhid Urdu: BERNOMOR, 8 RENTANG (DIUSULKAN)

### 5.1 Sumber

- **Primer:** `tadabbur-e-quran-vol-6_djvu.txt` (archive.org item `tadabbur-e-quran`, OCR Tesseract lang-urd), baris 201–316. Judul: "[۲۹] العنکبوت". Bagian ا "سورۃ کا عمود اور سابق سورۃ سے تعلق" (baris 211); bagian ب "سورۃ کے مطالب کا تجزیہ" (baris 245) dengan 8 rentang bernomor.
- **Sekunder (digit bersih):** `https://urdu-daira-maarif-e-quran.blogspot.com/2017/11/29.html` — "29۔ سورہ العنکبوت: تعارف، مضامین اور مطالب کا تجزیہ", mengutip "تدبر قرآن از امین احسن اصلاحی". Prosa blogspot cocok verbatim dengan OCR primer pada bagian yang terbaca.

### 5.2 Bagian (الف): prosa (عمود + hubungan dengan surah sebelumnya)

Kutipan awal (blogspot, cocok dengan OCR primer baris 211+):

> "اس سورۃ کا آغاز ان لوگوں کو مخاطب کرکے ہوا ہے جو نبی (صلی اللہ علیہ وآلہ وسلم) پر ایمان لانے کے جرم میں ستائے جا رہے تھے۔ خاص کر نوجوان اور غلام، سورۃ کے نزول کے دور میں، اپنے باپوں اور آقائوں کے ہاتھوں بڑی سخت آزمائش کے دور سے گزر رہے تھے۔"

Juga memuat isyarat hijrah dan hubungan dengan surah sebelumnya (Qasas): "پچھلی سورۃ میں اہل کتاب کی مخالفت کی طرف بعض اشارات گزرے ہیں۔ اس سورۃ میں ان کی مخالفت کھل کر سامنے آگئی ہے…" — **prosa, bukan pembagian.**

### 5.3 Bagian (ب): 8 rentang bernomor — bukti kutipan

Delapan rentang, digit bersih dari blogspot; keterangan keterbacaan di OCR primer dicatat per baris. (Digit Urdu: ١=1, ٧=7, ٣=3, ٤=4, ٥=5, ٦=6, ٩=9, ٠=0.)

| # | Rentang (digit Urdu → Latin) | Tema — kutipan Urdu (awal kalimat) + glos Tim B [DRAF, terjemahan kerja — bukan kutipan] | OCR primer |
|---|---|---|---|
| 1 | (١۔ ٧) **1–7** | "اس حقیقت کی طرف اشارہ کہ حق کی راہ میں آزمائشیں لازماً پیش آتی ہیں۔ یہی پہلے بھی ہوا ہے اور یہی آئندہ بھی ہوگا۔ یہ اللہ تعالیٰ کی مقرر کردہ سنت ہے۔ اسی سے مومن و منافق میں امتیاز ہوتا ہے۔" — [Glos: ujian di jalan kebenaran adalah sunnah Allah yang ditetapkan; pemisah mukmin–munafik; para penindas tak lepas dari genggaman Allah.] | digit rusak sebagian (baris 249) |
| 2 | (٧۔ ١٣) **7–13** | "والدین اور بزرگوں کی اطاعت کے حددد کی وضاحت کہ ان کی اطاعت خدا کی اطاعت کے تحت ہے اس وجہ سے اگر کسی کے ماں باپ اس سے خدا کی نافرمانی کا مطالبہ کریں توا س معاملے میں ان کی اطاعت جائز نہیں ہے۔ خدا کے ہاں کوئی دوسرے کے اعمال کا ذمہ دار نہ ہوگا۔" — [Glos: batas ketaatan kepada orang tua/pembesar — di bawah ketaatan kepada Allah; tiap orang bertanggung jawab atas amalnya sendiri.] | digit rusak sebagian (baris 260) |
| 3 | (١٤۔ ٤٠) **14–40** | "حضرت نوح (علیہ السلام)، حضرت ابراہیم (علیہ السلام)، حضرت لوط (علیہ السلام) اور مدین، عاد، ثمود، قارون، فرعون اور ہامان کے واقعات کی طرف اجمالی اشارہ جس سے مقصود انہی باتوں کی تاریخ کی روشنی میں مدلل کرنا ہے جو تمہید میں مذکورہ ہوئی ہیں۔" — diikuti 3 butir pokok: "حق کی راہ میں امتحان کے مراحل سے گزرنا اللہ تعالیٰ کی ایک مقرر کردہ سنت ہے" / "حق کے مقابل میں رشتوں، قرابتوں کی کوئی اہمیت نہیں ہے۔ سب سے بڑا حق اللہ کا ہے" / "جو لوگ اللہ کے بندوں اور بندیوں کو فتنوں میں ڈالتے ہیں وہ خدا کی گرفت سے باہر نہیں جاسکتے۔" — [Glos: kisah Nuh, Ibrahim, Lut, Madyan, 'Ad, Thamud, Qarun, Fir'aun, Haman sebagai dalil sejarah bagi pokok-pokok tamhid.] | **terbaca** (baris 270: "(م۱۔ ۰م)" = 14–40) |
| 4 | (٤١۔ ٤٥) **41–45** | "ان لوگوں کے زور و اثر کی تمثیل جو دوسرے سہاروں کے بل پر خدا کے حریف بن کر اٹھ کھڑے ہوئے تھے۔ فرمایا کہ ان لوگوں کی تمام سعی و تدبیر کی مثال مکڑی کے جالے کی ہے جس سے زیادہ کمزور اور بے بنیاد تعمیر کوئی بھی نہیں ہے۔" — [Glos: perumpamaan sarang laba-laba; perintah menyampaikan Kitab dan menegakkan salat sebagai benteng dari kejahatan.] | digit sebagian terbaca |
| 5 | (٤٦۔ ٥٢) **46–52** | "آنحضرت (صلی اللہ علیہ وآلہ وسلم) کی رسالت پر اہل کتاب کے بعض اعتراضات کو جواب۔ ان کے ساتھ بحث میں مسلمانوں کو جو روش اختیار کرنی چاہیے اس کی ہدایت۔ اچھے اہل کتاب کی تحسین۔ جو لوگ کسی معجزہ کا مطالبہ کر رہے تھے ان کو جواب۔" — [Glos: jawaban atas keberatan Ahlul Kitab; adab berdebat; jawaban bagi penuntut mukjizat.] | digit sebagian terbaca |
| 6 | (٥٣۔ ٥٥) **53–55** | "عذاب کے لئے جلدی مچانے والوں جو جواب اور اس بات میں اللہ تعالیٰ کی سنت ہے اس کی وضاحت۔" — [Glos: jawaban bagi yang tergesa meminta azab; sunnah Allah dalam hal itu.] | **terbaca** (baris 298: "(۵۔ھ ۵)" = 53–55) |
| 7 | (٥٦۔ ٦٠) **56–60** | "جو مسلمان ایمان لانے کے جرم میں کفار کے ہاتھوں ستائے جا رہے تھے ان کو ہجرت کی ہدایت اور دنیا وآخرت دونوں میں ان کو فوز و فلاح کی بشارت۔" — [Glos: arahan hijrah bagi mukmin yang tertindas; kabar gembira kemenangan dunia–akhirat.] | digit sebagian terbaca |
| 8 | (٦١۔ ٦٩) **61–69** | "خاتمۂ سورۃ جس میں خود مشرکین کے مسلّمات سے ان پر توحید کے باب میں حجّت قائم کی گئی ہے اور ساتھ ہی ان کی ملامت کی گئی ہے کہ اس سرزمین میں تمہیں امن و رفاہیت تو خدا کے حرم کی بدولت حاصل ہوئی لیکن تم خدا کی نعمت ک ناشکری کر رہے ہو…" — [Glos: penutup surah — hujah tauhid dari pengakuan musyrikin sendiri; celaan atas kufur nikmat di Tanah Haram; kabar gembira pertolongan Allah bagi ahlul haq.] | digit sebagian terbaca |

**Catatan kejujuran digit:** angka bersih (Latin) di atas berasal dari reproduksi blogspot; OCR primer mengonfirmasi struktur (judul, bagian ا/ب, prosa yang cocok verbatim) dan **dua dari delapan rentang terbaca legibel** (14–40 di baris 270; 53–55 di baris 298), selebihnya digitnya rusak sebagian di OCR. Blogspot adalah reproduksi sekunder — verifikasi visual halaman cetak Vol. 6 (mis. via BookReader archive.org oleh agen dengan akses browser) disarankan sebagai langkah penguat sebelum penetapan status akhir, tetapi tidak menghalangi pengajuan proposal ini.

### 5.4 Verifikasi ubin programatik vs Tanzil

Sumber Arab: `~/workspace/goals/qur-an-corpus-lab/hidden_files/tanzil/quran-uthmani-txt2.txt` (1.384.612 byte). Hasil (dijalankan ulang dalam sesi ini, Python, pencocokan `surah|ayah|teks`):

- **QS 12 = 111 ayat; QS 29 = 69 ayat** (sesuai Tanzil).
- **Rentang apa adanya** (1–7, 7–13, 14–40, 41–45, 46–52, 53–55, 56–60, 61–69): cakupan 1–69, **TIDAK ADA celah**, tumpang tindih hanya **ayat 7** (di segmen 1 dan 2). Ubin eksak: **tidak** (karena tumpang 1 ayat).
- **Rentang ternormalisasi** (1–6, 7–13, 14–40, 41–45, 46–52, 53–55, 56–60, 61–69): cakupan 1–69, **TIDAK ADA celah, TIDAK ADA tumpang** — **ubin eksak: YA**, sekuensial.

**Keputusan yang diperlukan koordinator/pengguna:** pertahankan apa adanya (ayat 7 di dua segmen, mengikuti cetakan persis) atau normalisasi ke 1–6/7–13 (ubin eksak). **Rekomendasi Tim B: normalisasi (varian B)** — konsisten dengan preseden Gelombang 9 "6 koreksi label cetak Islahi" (mis. QS 10: 59–66 + 67–70; QS 11: 100–123), di mana label cetak yang tumpang/keliru dikoreksi demi ubin yang bersih; tetapi cetakan asli (7 di kedua segmen) harus dicatat di metode/catatan model agar koreksi itu auditable. Keputusan akhir di tangan koordinator/pengguna.

---

## 6. QS 29 Inggris — Vol. 5 Inggris: BERAKHIR DI QS 28 (TERBLOKIR) [tugas tambahan]

### 6.1 Berkas yang diperiksa

- Berkas: `~/workspace/goals/qur-an-corpus-lab/hidden_files/tadabbur-e-quran-vol-5-english.pdf` — **580 halaman, md5 `4a27c681ce91bd52e359c2f1e4d5e29c`, 9.273.806 byte**, terverifikasi cocok (md5 sama dengan yang dicatat koordinator).
- URL asal: `https://amin-ahsan-islahi.org/pdfs/tadabbur-e-quran-vol-5-english.pdf`.
- Metadata: Title `Microsoft Word - 20 Surah Taha _2_.doc`, Author Dell, Creator PScript5.dll 5.2.2, Producer GPL Ghostscript 9.06, CreationDate 2022-04-27. Lapis teks **ada** (tidak perlu baca visual).
- Teks diekstrak ke `/tmp/vol5-en.txt` (2.845.981 byte, 36.147 baris).

### 6.2 Bukti: tidak ada QS 29

- `grep -c -i "ankab"` pada teks yang diekstrak = **4**, semuanya **rujukan silang saja** (baris 15376, 15460, 28467, 35035) — bukan bagian QS 29.
- **Akhir berkas:** tafsir **QS 28 ayat 88** (ayat terakhir al-Qasas), lalu kolofon:

> "With the grace of God today, Friday, at 10 am I come to the end of this sūrah's exegesis… Raḥmānābad, 29 March 1974"

- Header berjalan di halaman-halaman akhir: **"Surah al-Qaṣaṣ (28)"**.
- Tidak ada judul, Analysis, atau tafsir QS 29 di bagian mana pun berkas.

### 6.3 Jebakan penamaan (wajib dicatat agar tidak menyesatkan gelombang berikut)

- Halaman judul berkas berbunyi **"Sūrah Ṭāhā (20) – Surah al-Qaṣaṣ (29)"** — angka "(29)" itu **KESALAHAN sumber**: al-Qaṣaṣ adalah **QS 28**, bukan 29.
- Nama berkas archive.org `_vol_5_sura_20_through_29.pdf` mengandung kesalahan yang sama ("through_29").
- Item archive.org `islahi_tadabbur_al_quran` juga memuat `_vol_6_sura_30_through_39.pdf` (Inggris Vol. 6 mulai QS 30) — jadi edisi Inggris memang **melompati QS 29**: Vol. 5 berakhir QS 28, Vol. 6 mulai QS 30.
- **Konfirmasi independen ketiga:** item archive.org `tadabbur_eng` (Inggris per-surah) tidak memuat berkas QS 29 sama sekali (rute 5, §2).

### 6.4 Status QS 29 Inggris

**TERBLOKIR — tidak ada Analysis Inggris QS 29 dalam sumber gratis.** Tidak ada label "Verses (x-y)" yang dapat diekstrak; tidak ada usulan model dari jalur Inggris. Satu-satunya jalur model QS 29 adalah tamhid **Urdu** (§5/§7).

---

## 7. Usulan §9A — model `ankabutIslahi` (QS 29) [label: Tim B — Gelombang 11]

**Nomor §9A: diisi koordinator.** Status yang diusulkan: **model baru, sekuensial** — status validasi akhir (TERVALIDASI/DRAF) **diputuskan pengguna** setelah putusan soal atribusi Urdu (lihat peringatan §1).

### 7.1 Spesifikasi model (standar tugas QS 9)

| Bidang | Nilai |
|---|---|
| `id` | `ankabutIslahi` |
| Surah | 29 (al-'Ankabut), 69 ayat |
| Jenis | Sekuensial (8 segmen, mengikuti urutan ayat) |
| `pivotIndex` | **-1** (tidak ada pivot — model sekuensial, bukan cincin) |
| Segmen (varian yang diusulkan — lihat §7.2) | 1–6, 7–13, 14–40, 41–45, 46–52, 53–55, 56–60, 61–69 |
| Label segmen | ID: glos Tim B (§5.3, DRAF — terjemahan kerja, bukan kutipan verbatim); EN/AR: **kosong untuk saat ini** (menunggu penerjemah/koordinator) |
| `trans` (terjemahan ayat) | **Kosong untuk saat ini** |
| Provenansi | Tadabbur-e-Quran, Amin Ahsan Islahi — **edisi Urdu Vol. 6** (Faran Foundation 2009; archive.org item `tadabbur-e-quran`, `tadabbur-e-quran-vol-6_djvu.txt` baris 201–316, tamhid QS 29 bagian ب "سورۃ کے مطالب کا تجزیہ"); digit bersih dari reproduksi blogspot `urdu-daira-maarif-e-quran.blogspot.com/2017/11/29.html` (mengutip "تدبر قرآن از امین احسن اصلاحی") |
| Rencana tombol pemilih | Tambahkan tombol `ankabutIslahi` pada pemilih model QS 29 (mengikuti perbaikan 84 tombol Islahi 2026-12-08: 82 Islahi + shamsAlsulaimi + muzzammilSRA) |
| Rencana i18n | Kunci i18n `ankabutIslahi` (ID/EN/AR) mengikuti pola model Islahi lain; label ID dari glos Tim B (DRAF), EN/AR kosong/menunggu |
| Catatan koreksi label | Cetakan asli menulis segmen 1 = 1–7 dan segmen 2 = 7–13 (ayat 7 di dua segmen). Usulan menormalisasi segmen 1 menjadi 1–6 demi ubin eksak — preseden: koreksi label cetak Islahi Gelombang 9. Koreksi ini harus tercatat di metode/catatan model. Bila koordinator memilih varian apa adanya, segmen 1 tetap 1–7 dengan tumpang ayat 7 yang dicatat. |

### 7.2 Dua varian segmen (keputusan koordinator)

- **Varian A (apa adanya, mengikuti cetakan):** 1–7, 7–13, 14–40, 41–45, 46–52, 53–55, 56–60, 61–69 — cakupan penuh 1–69, tanpa celah, **tumpang ayat 7**.
- **Varian B (ternormalisasi — DIREKOMENDASIKAN Tim B):** 1–6, 7–13, 14–40, 41–45, 46–52, 53–55, 56–60, 61–69 — **ubin eksak**, tanpa celah/tumpang, sekuensial.

### 7.3 Yang TIDAK diusulkan

- Tidak ada model `yusufIslahi` dari tamhid (QS 12 TERBLOKIR, §4).
- Tidak ada model `ankabutIslahi` dari jalur Inggris (QS 29 Inggris TERBLOKIR, §6).
- Tidak ada perubahan status model lain; tidak ada perubahan pada prototipe/portal.

---

## 8. Status akhir per surah

| Surah | Jalur | Hasil | Tindak lanjut |
|---|---|---|---|
| QS 12 Yusuf | Urdu | PROSA — TERBLOKIR (§4) | Tidak ada model dari tamhid. Bila suatu saat diperlukan, cari sumber di luar tamhid (bukan tugas ini). |
| QS 12 Yusuf | Inggris | PROSA — sudah diketahui (Analysis Vol. 4 hlm. 144–145) | — |
| QS 29 al-'Ankabut | **Urdu** | **BERNOMOR 8 rentang — DIUSULKAN `ankabutIslahi` (§7)** | Koordinator: isi nomor §9A; putuskan varian A/B; pengguna: putuskan status atribusi Urdu. |
| QS 29 al-'Ankabut | Inggris | TERBLOKIR — Vol. 5 berakhir QS 28 (§6) | Tidak ada jalur Inggris; jangan ulangi pencarian Vol. 5. |

---

## 9. Batasan & kejujuran

1. **OCR Urdu rusak.** OCR Tesseract lang-urd pada `djvu.txt` archive.org sering kehilangan/mengacaukan digit dan huruf. Untuk QS 12, pencarian eksak di OCR gagal total — kesimpulan "prosa" bertumpu pada teks bersih blogspot + triangulasi Analysis Inggris, bukan pada ketidakhadiran di OCR semata. Untuk QS 29, struktur + prosa dikonfirmasi OCR primer; 2 dari 8 rentang terbaca legibel di OCR; 6 rentang lainnya mengandalkan digit bersih blogspot.
2. **Blogspot adalah reproduksi sekunder.** `urdu-daira-maarif-e-quran.blogspot.com` mengutip "تدبر قرآن از امین احسن اصلاحی" dan teksnya cocok verbatim dengan OCR primer pada bagian yang dapat diperiksa — tetapi tetap reproduksi, bukan pindaian cetakan. Verifikasi visual halaman cetak Vol. 6 (BookReader archive.org, oleh agen dengan akses browser) disarankan sebagai penguat sebelum penetapan status akhir.
3. **Glos Indonesia adalah terjemahan kerja Tim B (DRAF).** Semua glos tema segmen QS 29 dan alasan QS 12 dalam laporan ini adalah terjemahan kerja Tim B, **bukan kutipan verbatim** dan bukan dasar model — dasar model adalah **angka rentang** (bahasa-independen, terverifikasi ubin) dan **kutipan Urdu verbatim** yang ditandai sebagai kutipan. Label ID/EN/AR final menunggu koordinator/penerjemah.
4. **Atribusi Urdu ≠ atribusi Inggris.** Label TERVALIDASI lab selama ini = atribusi edisi Inggris (Saleem) yang dibaca langsung. Model `ankabutIslahi` bersumber dari edisi Urdu — **jangan** disajikan sebagai TERVALIDASI atribusi Inggris. Status akhirnya butuh putusan pengguna tersendiri.
5. **Kegagalan fetch dicatat sebagai gagal-baca.** ghamidi.tv dan penampil PDF amin-ahsan-islahi.org tidak dapat dibaca lewat text-fetch — itu bukan bukti isi tidak ada.
6. **Tidak ada verifikasi terhadap cetakan Urdu Vol. 6 halaman demi halaman.** Yang diverifikasi: fihrist Vol. 6, wilayah tamhid QS 29 (baris 201–316), dan reproduksi blogspot. Isi tafsir per ayat QS 29 Urdu tidak dibaca (di luar tugas tamhid).
7. **Angka-angka yang dipakai:** QS 12 = 111 ayat, QS 29 = 69 ayat — dari Tanzil `quran-uthmani-txt2.txt` (1.384.612 byte), diverifikasi programatik ulang dalam sesi ini. Arab hanya dari Tanzil; tidak dipakai AlQuranCloud quran-uthmani; tidak disalin tatweel dari Quran.com.

---

## 10. Tindak lanjut yang disarankan (untuk koordinator — bukan dilakukan Tim B)

1. Isi nomor §9A untuk usulan `ankabutIslahi`; putuskan varian A (apa adanya) vs B (ternormalisasi 1–6/7–13) — rekomendasi Tim B: B.
2. Minta putusan pengguna: apakah atribusi **Urdu** (yang dibaca langsung dari edisi Urdu) dapat menyandang label yang sama dengan atribusi Inggris, atau perlu label/status tersendiri (mis. DRAF hingga diputuskan). **Jangan** tetapkan TERVALIDASI sebelum putusan ini.
3. Penguat opsional: verifikasi visual halaman tamhid QS 29 pada pindaian Vol. 6 (BookReader archive.org) oleh agen dengan akses browser — terutama digit rentang 1–7, 7–13, 41–45, 46–52, 56–60, 61–69.
4. Bila disetujui: bangun payload model (tombol pemilih + kunci i18n; trans kosong) mengikuti standar tugas QS 9; label segmen ID dari glos Tim B ditandai DRAF hingga diverifikasi penerjemah; EN/AR menyusul.
5. Catat koreksi pemetaan volume di standar: Urdu Vol. 5 = QS 20–28; Urdu Vol. 6 = QS 29–39 (bukan 20–29). Perbaiki juga catatan penamaan berkas Inggris Vol. 5 ("through_29" adalah kesalahan sumber).
6. QS 12 tetap TERBLOKIR untuk jalur Islahi-tamhid; jangan ulangi rute yang sama tanpa sumber baru.

---

*— Laporan Tim B, Gelombang 11. Proposal-only; tidak ada berkas prototipe/portal yang diubah.*
