# Bacaan lanjutan — Tim A — QS 28 (al-Rubaie 2025): TEKS PENUH dibaca

**Tanggal riset:** 2026-12-10
**Status tugas:** Riset saja. Tidak ada model, standar, atau prototipe yang diubah. Tidak ada ILL yang dimulai. Tidak ada pihak yang dihubungi. Kueri OpenAlex/Semantic Scholar TIDAK dikerjakan (tugas terpisah, sesuai instruksi).

## 1. Sitasi lengkap (terverifikasi)

- **Judul (AR):** تناسب الآيات والسور في القرآن الكريم/سورة القصص أنموذجاً
- **Judul (EN, sesuai PDF):** "Proportionality of Rites and surats in the holy Quran ((Surat of Alqasas as a sample))"
- **Pengarang (sesuai byline PDF hlm. 186):** Saad Farman Mahmoud
- **Jurnal:** College of Basic Education Research Journal (BERJ), University of Mosul
- **Volume/nomor:** Vol. 20, No. 4.1, Februari 2025, hlm. 186–211 (26 halaman)
- **ISSN:** 1992–7452 (tertera di PDF hlm. 186; dikonfirmasi Mandumah)
- **DOI:** 10.33899/berj.2025.186425 (terverifikasi lewat Crossref, 2025-11-02; `page: 186-211`, `volume: 20`, `issue: 4.1`, `published-online: 2025-02-01`, `publisher: University of Mosul`)
- **Riwayat artikel (PDF hlm. 186):** Received: October 6, 2024; Reviewer: November 17, 2024; Accepted: November 17, 2024
- **Kata kunci (PDF hlm. 186):** belum terverifikasi — kolom "Key words" pada PDF tampak kosong/tidak terbaca pada ekstraksi; tidak dikarang.

### Catatan nama pengarang — belum terverifikasi

Nama keluarga "al-Rubaie" (sebagaimana dipakai dalam penugasan dan laporan basis data) **tidak muncul pada byline PDF** (hanya "Saad Farman Mahmoud") dan tidak muncul pada metadata Crossref (family: "Saad farman" — tampak sebagai kesalahan parsing Crossref) maupun Mandumah (المؤلف الرئيسي: محمود، سعد فرمان). Afiliasi pengarang juga tidak tercantum pada PDF. Jadi bentuk nama "Saad Farman Mahmoud al-Rubaie" **belum terverifikasi** dari sumber yang dibaca; yang terverifikasi adalah "Saad Farman Mahmoud". (Catatan terpisah: seorang "Saad Farman Mahmoud al-Rubaie" tercatat di repositori Irak home.iqdr.iq sebagai penulis tesis di Universitas Tikrit — tetapi itu sumber berbeda dan TIDAK dipakai untuk memverifikasi nama pengarang artikel ini.)

## 2. Tautan yang dicoba + status

| # | Jalur | URL | Status |
|---|-------|-----|--------|
| 1 | Tautan PDF dari penugasan (GAGAL, diketahui) | https://berj.uomosul.edu.iq/article_186425_8f29e4c049d35c243eaa4fe843a99a20.pdf | **Dikonfirmasi gagal.** HTTP 200 tetapi `text/html`, 37.872 byte — halaman portal "University of Mosul Journals System" (daftar jurnal), bukan PDF. `file` = "HTML document". |
| 2 | DOAJ | https://doaj.org/article/3ec36bee02b44e97a714e52b4586e636 | Terbuka; hanya abstrak (AR). Tidak ada tautan teks penuh yang tampak pada halaman yang diambil. |
| 3 | Mandumah (EduSearch) | https://search.mandumah.com/Record/1649859 | Terbuka; metadata lengkap + abstrak AR/EN; **teks penuh tidak tersedia**: "الناشر لهذه المادة لم يسمح بإتاحتها" (penerbit tidak mengizinkan penyediaan materi ini). MD No. 1649859; محكمة: نعم (peer-reviewed: ya). |
| 4 | Crossref API (metadata + link) | https://api.crossref.org/works/10.33899/berj.2025.186425 | HTTP 200, JSON. Memverifikasi DOI/judul/vol/issue/hlm. **Medan `link` Crossref memberikan URL unduhan OJS yang berfungsi** (lihat #6). |
| 5 | Resolver DOI | https://doi.org/10.33899/berj.2025.186425 | HTTP 200; dialihkan ke halaman artikel OJS `.../index.php/berj/ar/article/view/38333`. Catatan: **38333 adalah ID artikel**; angka 186425 pada nama berkas PDF adalah ID galley/berkas, bukan ID artikel — karena itu pola `article/view/186425` mengembalikan 404. |
| 6 | **Halaman artikel OJS + unduhan PDF (BERHASIL)** | Halaman: https://berj.uomosul.edu.iq/index.php/berj/ar/article/view/38333 — Unduhan: https://berj.uomosul.edu.iq/index.php/berj/article/download/38333/38118 | **BERHASIL.** Halaman artikel menampilkan abstrak AR. Unduhan: HTTP 200, `application/pdf`, **574.468 byte, 26 halaman**, PDF 1.7, dibuat Microsoft Word 2019, 2025-02-19. Disimpan sebagai `alrubaie-2025-qs28.pdf` di direktori kerja ini. **Sumber langsung dari situs penerbit (OJS Universitas Mosul) — provenansi baik, bukan salinan pihak ketiga.** |
| 7 | Pola OJS lain (percobaan) | https://berj.uomosul.edu.iq/index.php/berj/article/view/186425 | HTTP 404 (dialihkan ke `/ar/article/view/186425`). |
| 8 | Pola berkas lain (percobaan) | https://berj.uomosul.edu.iq/article_186425.html | HTTP 502. |
| 9 | Pencarian web judul AR | Kueri Arab (judul + nama pengarang) | Hanya menemukan DOAJ, Mandumah, dan hasil tafsir al-Biqa'i yang tidak relevan. Tidak ada salinan teks penuh lain. |
| 10 | Pencarian web DOI + judul EN | `"10.33899/berj.2025.186425"`, `"Proportionality of Rites and surats" Alqasas ResearchGate OR Academia OR CORE` | Tidak menemukan salinan ResearchGate/Academia/CORE. Menemukan **IASJ** (Iraqi Academic Scientific Journals): https://iasj.rdd.edu.iq/journals/journal/issue/15139 — mencantumkan artikel ini pada Vol. 20 Issue 4.1, hlm. 186–211 (konfirmasi metadata independen; teks penuh tidak diambil dari sana karena PDF penerbit sudah diperoleh). |
| 11 | Google Scholar | — | **Tidak dikueri langsung** (tidak ada akses browser live pada subagen ini); tidak ada hasil Scholar yang muncul lewat pencarian web umum. |
| 12 | OpenAlex / Semantic Scholar | — | **Sengaja TIDAK dikerjakan** (tugas terpisah, sesuai instruksi). |

## 3. Jumlah yang dibaca

- **PDF:** 26 halaman (hlm. jurnal 186–211, lengkap — nomor halaman 186 s.d. 211 semuanya terdeteksi pada ekstraksi).
- **Ekstraksi teks:** `alrubaie-2025-qs28.txt` — **1.136 baris, 156.819 byte**, dihasilkan `pdftotext -layout`, dibaca **penuh dari baris 1 sampai 1.137** (sampul/abstract EN hlm. 186, abstrak AR hlm. 187, pendahuluan hlm. 188–189, isi hlm. 190–204, kesimpulan hlm. 205, daftar sumber hlm. 206–211).
- **Caveat ekstraksi:** teks Arab hasil ekstraksi mengandung noise RTL/tata letak (huruf terpisah, tanda baca berpindah, beberapa kata terbalik urutannya). Isi dan kutipan di bawah ini dibaca dari konteks kalimat yang utuh dan dapat dipahami; nomor halaman mengacu pada nomor halaman jurnal yang tercetak pada PDF, bukan nomor halaman PDF.

## 4. Struktur artikel (verbatim — judul bagian)

Artikel dibagi menjadi **tiga mabahith** (pendahuluan hlm. 189 menyatakan pembagian ini):

1. **المبحث الأول** — tiga مطالب:
   - المطلب الأول: تعريف المناسبة (لغة واصطلاحاً) (hlm. 190)
   - المطلب الثاني: بين يدي سورة القصص — penamaan; urutan/ jumlah ayat (88 ayat), kata, huruf; Makki/Madani; tujuan pokok turunnya surah (hlm. 190–191)
   - المطلب الثالث: **محور سورة القصص وتسلسل الأحداث فيها** (hlm. 191–192)
2. **المبحث الثاني: التناسب في سورة القصص** — dua مطالب:
   - المطلب الأول: **تناسب فاتحة سورة القصص مع خاتمتها** (hlm. 192)
   - المطلب الثاني: نماذج على تناسب آيات سورة القصص فيما بينها (hlm. 193–194)
3. **المبحث الثالث** — dua مطالب:
   - المطلب الأول: تناسب وترابط آيات سورة القصص مع ما قبلها من سور القرآن الكريم (hlm. 194–201)
   - المطلب الثاني: تناسب وترابط آيات سورة القصص مع ما بعدها من سور القرآن الكريم (hlm. 202–204)
4. **الخاتمة**: hasil + rekomendasi (hlm. 205); **المصادر والمراجع**: hlm. 206–211 (113 referensi berangka Romawi i–cxiii, sebagian besar kitab tafsir klasik dan karya munasabah).

## 5. Skema — TIDAK ADA pembagian rentang ayat, TIDAK ADA pusat, TIDAK ADA cincin/cermin

### 5.1 Verifikasi kata kunci (grep atas teks ekstraksi, exit-code-safe)

| Istilah | Jumlah | Keterangan |
|---|---|---|
| مركز (pusat) | 0 | — |
| حلقة (cincin/ring) | 0 | — |
| دائرة (lingkaran) | 0 | — |
| مرآة (cermin) | 0 | — |
| تقابل / تناظر (korespondensi simetris) | 0 / 0 | — |
| بنية / هيكل (struktur) | 0 / 0 | — |
| منتصف (tengah) | 0 | — |
| محور (poros/tema sentral) | 4 | Hanya sebagai "poros tematik" surah (lihat §5.2); bukan pusat ayat. |
| تقسيم (pembagian) | 1 | Pada pendahuluan, tentang kitab lain yang "dibangun atas مقدمات ومباحث… أو أبواب وفصول… تقسيمات" — bukan pembagian QS 28. |
| مقطع (bagian/penggal) | 1 | "حروف مقطعة طسم" — bukan segmen surah. |
| وسط (tengah) | 1 | Metafora "ريحانة زكية تنبت وسط الأشواك" — bukan pusat struktur. |
| Angka "53" | 0 pada isi | Hanya muncul sebagai nomor halaman referensi (hlm. 353/1 dsb.). Tidak ada ayat 53 yang disebut sebagai batas/pusat. |

### 5.2 Yang ADA: "محور السورة" — poros TEMATIK, bukan pusat struktural

Kutipan (hlm. 191, Muthalib 3):

> "وبذلك نجد إن محور سورة القصص يدور حول فكرة (الحق) و(الباطل) ومنطق الإذعان والطغيان، وتصور قصة الصراع بين جند الرحمن وجند الشيطان، وقد ساقت في سبيل ذلك قصتين: أوالهما قصة الطغيان بالحكم والسلطان، ممثلة في قصة فرعون… والثانية: قصة الاستعلاء والطغيان بالثروة والمال ممثلة في (قارون)…"

Artinya: poros surah adalah tema **haqq vs batil** yang diwujudkan dalam **dua kisah** — Fir'aun (tirani kekuasaan) di awal surah dan Qarun (tirani harta) di akhir surah. Ini adalah **rangkaian linear dua kisah** (Fir'aun → … → Qarun), bukan pembagian tripartit dan bukan pusat. Tidak ada rentang ayat yang diberikan untuk kedua kisah itu.

Urutan peristiwa yang dinarasikan (hlm. 191–192) bersifat **kronologis/linear**: keangkuhan Fir'aun (ay. 4) → kelahiran Musa → ibu Musa → Musa dewasa → membunuh orang Qibti → hijrah ke Madyan → menikah → kembali ke Mesir → menghadapi Fir'aun → tenggelam → kuffar Makkah → Qarun (ay. 76) → penutup tentang jalan iman. Tidak ada pemetaan segmen.

### 5.3 Yang ADA: korespondensi fatiha ↔ khatima (hlm. 192) — SATU gema tematik, bukan cermin segmen

Muthalib 1 Mabahith 2 menghubungkan **awal** surah (kisah Musa; ay. 17: "فَلَنْ أَكُونَ ظَهِيرًا لِلْمُجْرِمِينَ") dengan **akhir** surah (perintah kepada Nabi Muhammad; ay. 85–88, antara lain "فَلَا تَكُونَنَّ ظَهِيرًا لِلْكَافِرِينَ" ay. 86 dan "وَلَا يَصُدُّنَّكَ عَنْ آيَاتِ اللَّهِ" ay. 87). Penutup bagian ini mengutip al-Biqa'i, *Nazm al-Durar* 5/532:

> "فقد انطبق آخر السورة على أولها، وانشرح مجملها بمفصلها"

("Akhir surah tepat menutup atas awalnya, dan yang global darinya dijelaskan oleh yang rinci.")

Ini adalah klaim **kesesuaian awal–akhir** pada tataran tema/perintah tunggal (jangan menjadi penolong bagi para pendosa/kafir), **bukan** klaim bahwa segmen A (1–52) mencerminkan segmen A′ (69–88), dan bukan klaim adanya pusat di antaranya. Tidak ada pasangan ayat-per-ayat, tidak ada tabel segmen.

### 5.4 Yang ADA: contoh-contoh tanasub ANTAR-ayat di dalam QS 28 (hlm. 193–194)

Hanya dua contoh yang dikembangkan:

1. **Ay. 71–73** (malam/siang yang abadi) dihubungkan dengan **ay. 70** sebelumnya ("وَهُوَ اللَّهُ لَا إِلَٰهَ إِلَّا هُوَ لَهُ الْحَمْدُ فِي الْأُولَىٰ وَالْآخِرَةِ") — munasabah urutan (ijmal → tafsil) dan retorika *al-laff wa al-nashr* pada ay. 73 (malam → "لِتَسْكُنُوا فِيهِ", siang → "وَلِتَبْتَغُوا مِنْ فَضْلِهِ").
2. **Ay. 76–82** (kisah Qarun: kesombongan → nasihat kaumnya → "إِنَّمَا أُوتِيتُهُ عَلَىٰ عِلْمٍ عِنْدِي" → keluar dengan perhiasan → khusf) — munasabah urutan sebab-akibat di dalam satu perikop.

Keduanya adalah munasabah **lokal dan berurutan** (ayat n dengan ayat n±1, atau di dalam satu perikop), bukan pemetaan struktural seluruh surah.

### 5.5 Yang ADA: tanasub QS 28 dengan surah sebelum/sesudahnya (hlm. 194–204)

Semua bersifat **antar-surah** (sebagian besar dikutip dari al-Biqa'i, al-Alusi, al-Suyuti, al-Zuhayli, al-Shinqiti, dan *al-Tafsir al-Qur'ani li al-Qur'an* karya 'Abd al-Karim al-Khatib), antara lain:

- Khatima al-Naml (27:93, "سَيُرِيكُمْ آيَاتِهِ فَتَعْرِفُونَهَا") ↔ fatiha al-Qasas (28:2, "تِلْكَ آيَاتُ الْكِتَابِ الْمُبِينِ").
- Al-Qasas sebagai **tafṣīl** (perincian) atas ijmal kisah Musa pada al-Syu'ara' (26:18–21) dan al-Naml (27:7); urutan turun al-Syu'ara' → Ṭā Sīn (al-Naml) → al-Qasas menurut riwayat Ibn 'Abbas/Jabir b. Zayd.
- Perbandingan tiga versi adegan "api" Musa: al-Naml 27:7, Ṭā Hā 20:10, al-Qasas 28:29 (hlm. 196–198) — dibahas sebagai **tiga penggambaran satu adegan** dengan nuansa psikologis berbeda, bukan sebagai pasangan cermin.
- 28:59 ("وَمَا كُنَّا مُعَذِّبِينَ حَتَّىٰ نَبْعَثَ رَسُولًا") ↔ al-Isra' 17:15, al-Nisa' 4:165, Ṭā Hā 20:134, dan 28:47.
- 28:71–73 (pergantian malam/siang) ↔ al-Mu'minun 23:80, Yunus 10:6.
- 28:5 ("وَنُرِيدُ أَنْ نَمُنَّ عَلَى الَّذِينَ اسْتُضْعِفُوا… وَنَجْعَلَهُمُ الْوَارِثِينَ") ↔ al-A'raf 7:137.
- Kabar gembira kepada ibu Musa (28:7) ↔ kabar kepada Maryam ('Ali 'Imran 3:45), Zakariyya (3:39), Ibrahim; serta mimpi Aminah — deretan tematik "bisyara kepada ibu para nabi".
- Tantangan (tahaddi) 28:49 ↔ al-Isra' 17:88, Yunus 10:38, al-Baqarah 2:23.
- Dengan surah **sesudahnya** (al-'Ankabut): tema ujian/kesabaran kaum mukmin Makkah (28:4 Fir'aun ↔ 29:2–3 fitnah); isyarat hijrah pada khatima al-Qasas (28:85, "لَرَادُّكَ إِلَىٰ مَعَادٍ") ↔ khatima al-'Ankabut (29:56, "أَرْضِي وَاسِعَةٌ فَإِيَّايَ فَاعْبُدُونِ"); akhir al-Qasas (28:83, "تِلْكَ الدَّارُ الْآخِرَةُ نَجْعَلُهَا لِلَّذِينَ لَا يُرِيدُونَ عُلُوًّا" dan 28:88, "كُلُّ شَيْءٍ هَالِكٌ إِلَّا وَجْهَهُ") ↔ awal al-'Ankabut (29:1–2).
- 28:62–64 (seruan kepada sekutu pada hari kiamat) ↔ al-Kahf 18:52; 28:63 ↔ al-Ṣaffat 37:31–32; 28:43 (Taurat sebagai "بَصَائِرَ لِلنَّاسِ وَهُدًى وَرَحْمَةً") ↔ al-Jathiyah 45:20.

Tidak satu pun dari hubungan ini dinyatakan sebagai pasangan cermin, segmen paralel, atau struktur cincin.

### 5.6 Kesimpulan (hlm. 205)

Empat hasil, semuanya pada tataran munasabah umum:

1. QS 28 "امتازت… بالترابط والتناسق بين آياتها بل وتناسبت في مقاطعها بين أولها وآخرها وفي ترابط وتناسب مع ما قبلها وما بعدها" — "surah ini menonjol karena keterkaitan dan keserasian antar-ayatnya, bahkan bagian-bagiannya saling bersesuaian antara awal dan akhirnya, serta terkait dengan surah sebelum dan sesudahnya." (**"مقاطعها" di sini tidak pernah dirinci menjadi rentang ayat.**)
2. Ilmu munasabah adalah ilmu agung tentang penghubung antar-surah dan antar-ayat.
3. Mengetahui munasabah membantu penafsiran yang baik.
4. Ilmu munasabah menampakkan keindahan dan i'jaz Al-Qur'an.

Tidak ada hasil tentang pembagian surah, pusat, atau struktur geometris apa pun.

## 6. Tabel perbandingan vs prototipe qasas QS 28

Prototipe (menurut penugasan): makro **A 1–52 / B 53–68 (pusat) / A′ 69–88**.

| Unsur prototipe | Ada pada al-Rubaie 2025? | Bukti / catatan |
|---|---|---|
| Segmen A 1–52 | **Tidak** | Tidak ada rentang 1–52; tidak ada batas pada ay. 52/53. Ay. 53 tidak pernah disebut. |
| Segmen pusat B 53–68 | **Tidak** | Tidak ada rentang 53–68; kata "مركز" 0×; "وسط/منتصف" struktural 0×. Ay. 53–68 tidak diperlakukan sebagai satu kesatuan. |
| Segmen A′ 69–88 | **Tidak** | Tidak ada rentang 69–88; tidak ada batas pada ay. 68/69. |
| Pasangan cermin A ↔ A′ | **Tidak sebagai segmen** | Hanya ada SATU gema awal–akhir (ay. 17 ↔ ay. 85–88, tema "jangan menjadi ẓahīr bagi pendosa/kafir", hlm. 192) — granularitas ayat tunggal, bukan cermin segmen. |
| Pusat sebagai poros makna | **Tidak** | "محور السورة" (hlm. 191) adalah tema haqq vs batil dalam dua kisah linear (Fir'aun, Qarun) — bukan pusat ayat dan bukan pembagian. |
| Pembagian tripartit apa pun | **Tidak** | Struktur artikel adalah 3 mabahith tematik tentang munasabah, bukan 3 segmen surah. |
| Tanasub antar-ayat lokal | Ya (sebagian) | Ay. 70 ↔ 71–73; ay. 76–82 (Qarun). Keduanya munasabah urutan lokal, tidak menguji batas segmen prototipe. |
| Tanasub antar-surah | Ya | Al-Naml/Syu'ara' ↔ Qasas; Qasas ↔ 'Ankabut; dll. — relevan dengan konteks inter-surah, tetapi bukan pembanding skema intra-surah. |
| Fatiha ↔ khatima | Ya (longgar) | Kompatibel secara longgar dengan intuisi A↔A′ (awal–akhir saling menjawab), tetapi pada tataran satu tema, tanpa segmen dan tanpa pusat — **tidak menguji** skema prototipe. |

## 7. Penilaian ambang P-01

| Kriteria | Penilaian | Dasar |
|---|---|---|
| Peer-review? | **Ya** | Jurnal BERJ adalah jurnal mahkamah (peer-reviewed); Mandumah mencatat "محكمة: نعم"; riwayat review tercantum pada PDF (reviewer 17 Nov 2024, diterima 17 Nov 2024). |
| Dibaca penuh? | **Ya** | Teks penuh 26 hlm. (186–211) diperoleh dari OJS penerbit dan dibaca seluruhnya (1.136 baris ekstraksi). Bukan lagi penilaian dari abstrak. |
| Skema cocok dengan prototipe? | **Tidak** | Tidak ada pembagian rentang ayat, tidak ada pusat, tidak ada klaim cincin/cermin/paralel. |
| **Putusan** | **BERBEDA — bukan kandidat P-01; bukan pembanding skema** | Artikel ini adalah studi **munasabah** (ilmu kesesuaian antar-ayat dan antar-surah) dalam tradisi al-Biqa'i/al-Suyuti, bukan studi struktur geometris surah. Kategori yang tepat: **berbeda** (tidak dapat dibandingkan sebagai skema). Satu-satunya titik singgung — korespondensi fatiha↔khatima (ay. 17 ↔ 85–88) — adalah gema tematik ayat-tunggal yang **tidak menguji** tripartit 1–52 / 53–68 / 69–88; paling jauh ia dapat dicatat sebagai observasi latar netral tentang koherensi awal–akhir, bukan sebagai pembanding (comparator) bagi model cincin. |

**Rekomendasi pencatatan (untuk koordinator, bukan perubahan yang dilakukan di sini):** jangan naikkan status qasas; jangan catat al-Rubaie 2025 sebagai pembanding skema. Bila lab ingin mencatatnya, tempat yang jujur adalah sebagai **rujukan munasabah latar** untuk QS 28 (khususnya fatiha↔khatima dan Qasas↔Naml/'Ankabut), dengan label eksplisit "bukan skema struktural; tidak menguji pusat 53–68".

## 8. Caveat dan hal yang belum terverifikasi

- **Provenansi baik:** PDF diperoleh langsung dari OJS penerbit (berj.uomosul.edu.iq) lewat tautan unduhan yang tercantum pada metadata Crossref; bukan salinan pihak ketiga. Metadata PDF: Author "Dr. Mohammed", Creator/Producer Microsoft Word 2019, CreationDate 2025-02-19.
- **Nama "al-Rubaie":** belum terverifikasi (lihat §1).
- **Kata kunci artikel:** belum terverifikasi (kolom kosong pada ekstraksi).
- **Kutipan Arab:** disalin dari teks hasil ekstraksi `pdftotext -layout`; ejaan dirapikan seperlunya dari noise RTL, tetapi nomor halaman dan isi kalimat diverifikasi terhadap konteks. Ayat-ayat Qur'an yang dikutip di dalam artikel TIDAK dipakai sebagai sumber Arab lab (lab hanya memakai berkas Tanzil) — di sini dikutip semata sebagai isi artikel.
- **Hasil pencarian lain yang tidak relevan dan TIDAK dipakai:** sebuah video Instagram (Talha Ghannam, 2025-12-10) tentang "ring structure" QS 28 muncul pada pencarian web — itu bukan artikel al-Rubaie, bukan sumber akademik, dan tidak dipakai dalam penilaian ini.
- **Tidak dilakukan:** kueri OpenAlex/Semantic Scholar (tugas terpisah); kueri Google Scholar langsung; ILL; kontak dengan pengarang/penerbit.

## 9. Berkas yang dihasilkan (hanya berkas BARU di direktori kerja)

Direktori: `~/workspace/goals/qur-an-corpus-lab/hidden_files/bacaan-lanjutan-2026-12-10/`

- `alrubaie-2025-qs28.pdf` — teks penuh dari OJS penerbit (574.468 byte, 26 hlm., PDF 1.7).
- `alrubaie-2025-qs28.txt` — ekstraksi teks `pdftotext -layout` (1.136 baris, 156.819 byte).
- `bacaan-lanjutan-tim-a-2026-12-10.md` — laporan ini.

Tidak ada berkas yang sudah ada yang diubah. (Berkas lain di direktori yang sama — mis. `fil-rohman-2026.pdf`, `karimi-fazeli-neuwirth-2022-*`, `kawthar-*`, `lahab-*`, `ziaefar-*`, `search-buruj.html` — adalah milik tim lain dan tidak disentuh. Berkas percobaan unduh yang gagal, `alrubaie-2025-qs28-attempt1.pdf` (HTML portal), sudah dihapus setelah verifikasi.)
