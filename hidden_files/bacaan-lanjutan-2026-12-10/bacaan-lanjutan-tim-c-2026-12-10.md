# Laporan Tim C — Bacaan Lanjutan QS 78: Karimi & Fazeli (2022) tentang Neuwirth

**Tanggal riset:** 2026-12-10
**Tim:** C (QS 78 / An-Naba')
**Status:** Riset saja — TIDAK ada perubahan model, standar, atau prototipe; TIDAK ada ILL; TIDAK ada kontak dengan siapa pun; TIDAK ada kueri OpenAlex/Semantic Scholar.

---

## 1. Sitasi lengkap

> Mahmoud Karimi Bonadkooki (Karimi Benadkoki) & Mohammad-Taqi Fazeli (Fazili), "An Analysis of Angelika Neuwirth's View on the Structure of the Quran" (تحلیل دیدگاه آنگلیکا نویورت در باب ساختار قرآن), *Bi-Quarterly Scientific of the Qur'an and Orientalists* (دو فصلنامه علمی قرآن‌پژوهی خاورشناسان / *The Quran from Orientalists Point of View*), Vol. 17, Issue 32, Spring–Summer 2022, hlm. 177–208.
>
> DOI: 10.22034/qkh.2022.7177 (DOI tercantum pada laman jurnal, **tidak** tercetak di dalam teks PDF — lihat §2).
>
> Afiliasi (dari PDF hlm. 177): 1. Faculty Member, Imam Sadiq University dan Islamic University of Ghana (karimii@isu.ac.ir); 2. Ph.D. Scholar, Quran and Orientalism, Al-Mustafa International University, penulis korespondensi (fazili1359@gmail.com).
>
> Riwayat: diterima 21 Januari 2022; revisi 20 Februari 2022; disetujui 22 Mei 2022; terbit 23 Agustus 2022 (tanggal-tanggal dari PDF hlm. 177 dan laman jurnal).
>
> Catatan kaki artikel: "The present article is taken from the doctoral dissertation entitled 'Criticism of Orientalists' Views on the Structure of the Quran with an Emphasis on Neuwirt's Views' which was defended in the year 2021/2022 and at the Al-Mustafa International University under the supervision of Dr. Mahmoud Karimi." (ejaan "Neuwirt" sebagaimana dalam PDF).
>
> Kata kunci: Quran, Structuralism, Neuwirt's Foundations, Literary Structure, Semantic Structure of the Quran.
>
> **Variasi ejaan nama:** PDF memakai "Karimi Benadkoki / Benadkooki", "Muhammad Taqi Fazili / Fazeli", dan "Neuwirt" (tanpa h) di abstrak Inggris; laman jurnal memakai "mahmod Karimi Bandadokuki" dan "mohammad fazili". Laporan ini memakai ejaan dari brief tugas (Karimi Bonadkooki & Fazeli) untuk konsistensi, dengan varian dicatat di sini.

---

## 2. Tautan yang dicoba + status

| # | Tautan | Status (2026-12-10) | Hasil |
|---|--------|---------------------|-------|
| 1 | https://sid.ir/fileserver/jf/5930-478459-x-1946956.pdf (tautan dari brief) | **GAGAL — bukan PDF** | HTTP 200, tetapi isi adalah halaman HTML 6.353 byte: interstitial ArvanCloud "Transferring to the website..." (membutuhkan JavaScript). Disimpan sebagai bukti di `sid-interstitial-2026-12-10.html`. PDF SID.ir **tidak** berhasil diunduh lewat tautan ini. |
| 2 | http://qkh.journals.miu.ac.ir/article_7177_en.html (laman artikel jurnal, dari hasil pencarian web) | **BERHASIL** | Laman artikel + abstrak Inggris + daftar pustaka. Mengonfirmasi volume 17(32), hlm. 177–208, DOI 10.22034/qkh.2022.7177, PDF 677,13 KB. |
| 3 | http://qkh.journals.miu.ac.ir/article_7177_2723ad49bd0d27b97b735e4822085e12.pdf (tautan PDF yang tercantum pada laman artikel jurnal) | **BERHASIL — sumber PDF yang dipakai** | HTTP 200, 693.377 byte (677,13 KB — cocok dengan ukuran yang tercantum di laman jurnal), PDF v1.6, 32 halaman. Disimpan sebagai `karimi-fazeli-neuwirth-2022-qkh.pdf`. **Ini PDF penerbit yang sama (jurnal Al-Mustafa), bukan salinan pihak ketiga** — jadi tidak ada caveat salinan pihak ketiga untuk berkas ini. |
| 4 | https://qkh.journals.miu.ac.ir/article_7177.html?lang=en | **BERHASIL** | Laman artikel versi Persia; dipakai untuk menemukan tautan PDF di atas. Disimpan sebagai `article-page.html`. |

**Berkas kerja di** `~/workspace/goals/qur-an-corpus-lab/hidden_files/bacaan-lanjutan-2026-12-10/`:

- `karimi-fazeli-neuwirth-2022-qkh.pdf` (693.377 byte, 32 hlm.) — PDF artikel, sumber utama.
- `karimi-fazeli-neuwirth-2022.txt` (1.434 baris, 178.831 byte) — ekstraksi `pdftotext -layout`.
- `karimi-fazeli-neuwirth-2022-norm.txt` (1.434 baris, 145.392 byte) — salinan yang dinormalisasi (NFKC + penghapusan tashkīl/tatwil) **hanya untuk keperluan pencarian**; semua kutipan di laporan ini diperiksa terhadap `karimi-fazeli-neuwirth-2022.txt` (hasil ekstraksi mentah).
- `article-page.html` (57.047 byte) — salinan laman artikel jurnal.
- `sid-interstitial-2026-12-10.html` (6.353 byte) — halaman interstitial SID.ir (bukti kegagalan tautan #1).

---

## 3. Jumlah yang dibaca

- **32 halaman PDF dibaca penuh** (hlm. jurnal 177–208): abstrak Inggris (hlm. 177) + abstrak Persia (hlm. 178), pendahuluan, biografi Neuwirth, tinjauan strukturalisme, landasan epistemologis/linguistik Neuwirth, struktur sastra, struktur semantis (Makki + Madani), kesimpulan, dan daftar pustaka (67 entri Persia + 67 entri Inggris).
- **1.434 baris** teks hasil ekstraksi dibaca seluruhnya (dibaca per segmen: baris 1–180, 180–360, 360–540, 540–640, 640–770, 770–860, 860–1040, 1040–1200, 1200–1466 pada berkas normalisasi).
- **Pencarian verifikasi** (exit-code-safe, `grep ... || true`):
  - `نبأ` ("Naba'"): **tepat 3 baris** (baris 574, 576, 590 berkas normalisasi) — semuanya di hlm. 189–190.
  - `۷۸` (angka Persia 78): hanya 2 kemunculan substantif — hlm. 195, "آیات ۷۸-۳۷" (ayat 37–78 **surah ar-Rahman**, QS 55 — bukan QS 78) dan hlm. 186, "التفسیر الکبیر ١٤٢٠ق (۱۷۸/۳۲)" (jilid/halaman Razi). Tidak ada satu pun "78" Latin di luar "1978" (Riffaterre).
  - `۴۰` (angka Persia 40): hanya pada header paginasi "ص ۱۷۷–۲۰۸" di setiap halaman. Tidak ada rentang ayat "17–40" atau "40" sebagai nomor ayat di mana pun.
  - `2019` / `۲۰۱۹`: tidak ada karya Neuwirth 2019 di dalam artikel; daftar pustaka Neuwirth terbaru adalah 2016. Artikel ini **tidak mengutip atau membahas** Neuwirth 2019 §13.3.1 (sumber tripartit QS 78 lab).
  - `مرسلات` (Mursalat, QS 77): 2 baris (hlm. 194–195); `نازعات` (Naziat, QS 79): 1 baris (hlm. 195).

---

## 4. Jawaban pertanyaan kunci: apakah artikel ini membahas pembagian QS 78 Neuwirth?

**TIDAK.** Artikel ini **tidak membahas pembagian QS 78 (An-Naba') secara spesifik sama sekali** — tidak ada skema, tidak ada rentang ayat, tidak ada pusat, tidak ada pembagian tiga bagian untuk QS 78.

Satu-satunya penyebutan QS 78 adalah satu paragraf pendek di **§5.3 "نقش استعاره در تصویر سازی قرآن" (Peran metafora dalam pencitraan Qur'an), hlm. 189–190**, yang membandingkan surah An-Naba' dengan **Mazmur 104** dari segi metafora/citra alam — bukan dari segi struktur atau pembagian surah. Kutipan verbatim (dari ekstraksi mentah; teks Persia, arah RTL; terjemahan Indonesia di bawahnya adalah terjemahan kerja tim ini):

> «برای نمونه در مقام مقایسه بین سوره نبأ و مزمور ١٠٤ آورده است که هر دو متن شماری از پدیده‌های طبیعی همچون ابر، کوه‌ها، خورشید، شب و همچنین ناشی شدن معاش انسان از رشد گیاهان را به‌عنوان هدیه الهی بیان کرده‌اند. سوره نبأ به این ایده که انسان‌ها به‌صورت زوج خلق شده‌اند، اشاره کرده و شب را برای آنها فضایی برای انجام امور جنسی شناخته است. این ایده، در استعاره‌ای کاملا بدیع بیان شده است: زوج انسانی با لباسی کیهانی پوشیده شده‌اند (نبأ/١٠)؛ تشبیه و استعاره‌ای که به جز این مورد تنها در سوره فرقان بدان توجه شده است: وَ هُوَ الَّذِی جَعَلَ لَکُمُ اللَّیلَ لِبَاسًا (فرقان/٤٧) از طرف دیگر در مزمور نیز استعاره مشابهی به کار رفته است، نه درباره انسان، بلکه به منظور ستایش عظمت الهی: "خویشتن را به نور مثل ردا پوشانیده‌ای، آسمان‌ها را مثل پرده پهن ساخته‌ای" (مزمور ٢/١٠٤؛ علیزاده‌موسوی، رابطه قرآن و کتاب مقدس، ١٥٥:١٣٩٩، ١٦٠).»

Terjemahan kerja (Indonesia):

> "Sebagai contoh, dalam membandingkan surah An-Naba' dengan Mazmur 104, [Neuwirth] menyampaikan bahwa kedua teks menyebutkan sejumlah fenomena alam seperti awan, gunung-gunung, matahari, malam, dan juga penghidupan manusia yang berasal dari pertumbuhan tumbuhan, sebagai karunia Ilahi. Surah An-Naba' menyinggung gagasan bahwa manusia diciptakan berpasangan, dan [menyebut] malam sebagai ruang bagi mereka untuk melakukan hubungan seksual. Gagasan ini diungkapkan dalam metafora yang sepenuhnya baru: pasangan manusia diselubungi pakaian kosmik (Naba'/10); sebuah tasybih dan metafora yang selain di sini hanya diperhatikan dalam surah Al-Furqan: 'Dan Dialah yang menjadikan malam untukmu sebagai pakaian' (Furqan/47). Di sisi lain, dalam Mazmur pun dipakai metafora serupa, bukan tentang manusia, melainkan untuk memuji keagungan Ilahi: 'Engkau berselubung terang seperti jubah, membentangkan langit seperti tirai' (Mazmur 104:2; Alizadeh-Mousavi, *Rābiṭah-i Qur'ān va Kitāb-i Muqaddas*, 1399/2020, hlm. 155, 160)."

**Catatan isi:**

- Satu-satunya rujukan ayat QS 78 dalam artikel adalah **(نبأ/١٠) = QS 78:10** ("وَجَعَلْنَا اللَّيْلَ لِبَاسًا" — "Kami menjadikan malam sebagai pakaian"), dipakai sebagai contoh metafora "pakaian", bukan sebagai batas segmen.
- **Caveat rantai kutipan:** paragraf Naba' ini **bukan kutipan langsung Neuwirth**; sumber yang dicantumkan artikel adalah **Alizadeh-Mousavi, *Rābiṭah-i Qur'ān va Kitāb-i Muqaddas* (2020), hlm. 155 dan 160** — jadi pembahasan Naba' di sini adalah tangan kedua (Karimi & Fazeli mengutip Alizadeh-Mousavi yang membaca Neuwirth). Alizadeh-Mousavi 2020 juga tercantum di daftar pustaka artikel (entri Persia no. 32; entri Inggris no. 4).
- Tidak ada penyebutan Mazmur lain untuk Naba', tidak ada "1–5", "6–16", "17–40", tidak ada kata "pusat" (مرکز) untuk QS 78, tidak ada "cincin" (حلقه) untuk QS 78.

---

## 5. Skema verbatim lain dalam artikel (studi kasus surah yang dibahas)

Artikel ini **memang** membahas pembagian/struktur beberapa surah Makki lain — dicatat di sini agar tidak ada klaim "artikel ini tidak membahas skema apa pun". **Tidak satu pun dari skema ini adalah QS 78.**

### 5.1 QS 55 ar-Rahman — SATU-SATUNYA pembagian tiga bagian bernomor ayat eksplisit (hlm. 195)

> «نویورت سوره الرحمن را بر اساس عناصر ساختاری به سه بخش اصلی تقسیم می‌کند: ١. آیات ۱۳-۱: سرود درباره شخصیت الهی بدون تصریح به مخاطب و خطاب آن؛ ٢. آیات ۳۶-۱۴: سرود درباره شخصیت الهی با خطابات شیطان، جن و انسان؛ ٣. آیات ۷۸-۳۷: موضوعات آخرت‌شناسی (نقل از: علیزاده‌موسوی، رابطه قرآن و کتاب مقدس، ١٤١-١٤٠:١٣٩٩).»

Terjemahan kerja: "Neuwirth membagi surah ar-Rahman berdasarkan unsur-unsur struktural menjadi tiga bagian utama: 1. Ayat 1–13: nyanyian tentang kepribadian Ilahi tanpa penyebutan مخاطب (audiens) dan seruan kepadanya; 2. Ayat 14–36: nyanyian tentang kepribadian Ilahi dengan seruan-seruan kepada setan, jin, dan manusia; 3. Ayat 37–78: topik-topik eskatologi (dikutip dari: Alizadeh-Mousavi, *Rābiṭah-i Qur'ān va Kitāb-i Muqaddas*, 1399/2020, hlm. 140–141)."

**Caveat:** skema Rahman ini pun dikutip artikel dari **Alizadeh-Mousavi 2020, hlm. 140–141** (tangan kedua), bukan dari Neuwirth langsung. Skema ini menyangkut QS 55, bukan QS 78, dan tidak dapat dipindahkan ke QS 78.

### 5.2 QS 77 al-Mursalat — analisis pengulangan, tanpa rentang pembagian (hlm. 194–195)

Neuwirth membahas "tablo" angin badai di ayat-ayat pembuka, kesesuaian ayat 7 dengan surah An-Nazi'at, dan refrain «وَیْلٌ یَوْمَئِذٍ لِلْمُکَذِّبِینَ» yang berulang 10 kali di seluruh surah sebagai "jaringan citra" yang menjaga pengaruhnya di seluruh ayat (ayat 16–27 disebut sebagai jeda pembahasan akhirat). **Tidak ada pembagian bernomor ayat** (tidak ada 1–x / y–z).

### 5.3 QS 100 al-'Adiyat — kesatuan dalam (hlm. 192–193)

Lima ayat sumpah pembuka sebagai satu "tablo" (kuda perang menuju kamp musuh), tiga ayat tengah sebagai penghubung (tentang ketidaksyukuran manusia dan akhirat), tiga ayat akhir (ayat 9–11) sebagai gema tablo pembuka. Disebut "lima ayat pertama", "tiga ayat tengah", "tiga ayat akhir" — **tanpa penomoran rentang eksplisit** (implisit 1–5 / 6–8 / 9–11, tetapi artikel tidak menuliskan rentang itu).

### 5.4 QS 93 ad-Duha — oposisi biner (hlm. 194)

Pasangan berlawanan ḍuḥā/layl, dan seterusnya; **tanpa rentang ayat**.

### 5.5 QS 112 al-Ikhlas — anomali gramatikal "aḥad" (hlm. 185–186)

Pembahasan kata, **bukan** pembagian surah.

### 5.6 Surah Madani — tesis umum, tanpa studi kasus (hlm. 197)

Artikel menyatakan Neuwirth menganggap surah Madani "bagian paling rumit dari seluruh Qur'an" yang "tidak memiliki susunan dengan struktur-struktur yang teratur" (mengutip Neuwirth, "Suras", EQ vol. 2, 2006, hlm. 166–177; dan Neuwirth 1996, hlm. 98, yang menyebut Al-Baqarah "sekeranjang ayat-ayat yang terpisah-pisah"), lalu mengkritiknya dengan alasan Neuwirth "tidak memiliki studi kasus tentang surah Madani dan tidak menyajikan artikel atau karya apa pun tentang hal ini". **Tidak ada pembahasan QS 78 di sini.**

### Struktur keseluruhan artikel (untuk konteks)

1. Pendahuluan (hlm. 179); 2. Biografi ilmiah Neuwirth (hlm. 180–181); 3. Tinjauan pustaka strukturalisme (hlm. 181–183); 4. Landasan epistemologis dan linguistik Neuwirth (hlm. 183–185); 5. Pandangan Neuwirth tentang struktur sastra Qur'an (hlm. 185–191): 5.1 anomali gramatikal (Ikhlas), 5.2 kemiripan dengan gaya kahin/penyair, 5.3 peran metafora (**di sinilah QS 78 disebut**, hlm. 189–190), 5.4 peran perumpamaan; 6. Struktur semantis Qur'an (hlm. 191–197): 6.1 surah Makki — a. kesatuan dalam (Adiyat), b. oposisi biner (Duha), c. struktur geometris unsur pengulangan (Mursalat + Rahman), d. intertekstualitas/transtekstualitas (Rahman–Mazmur 136/104); 6.2 surah Madani (hlm. 197); Kesimpulan (hlm. 197–198); Daftar pustaka (hlm. 199–208).

---

## 6. Tabel perbandingan vs prototipe

### 6.1 Tripartit Neuwirth 2019 §13.3.1 (saksi yang sudah ada di lab) vs artikel ini

| Segmen | Neuwirth 2019 §13.3.1 (sudah di lab) | Karimi & Fazeli 2022 | Kecocokan |
|--------|--------------------------------------|----------------------|-----------|
| QS 78: 1–5 | Bagian 1 | — (tidak dibahas) | **Tidak dapat dibandingkan** |
| QS 78: 6–16 | Bagian 2 | — (tidak dibahas) | **Tidak dapat dibandingkan** |
| QS 78: 17–40 | Bagian 3 | — (tidak dibahas) | **Tidak dapat dibandingkan** |
| Pusat / ayat kunci | — (tripartit, tanpa pusat cincin) | — (tidak dibahas) | **Tidak dapat dibandingkan** |

### 6.2 Cincin HO naba (prototipe) vs artikel ini

| Segmen prototipe | Isi prototipe | Karimi & Fazeli 2022 | Kecocokan |
|------------------|---------------|----------------------|-----------|
| A 1–5 | Pembuka (pertanyaan tentang "berita besar") | — (tidak dibahas; hanya QS 78:10 disebut sebagai contoh metafora) | **Tidak dapat dibandingkan** |
| B 6–16 | Tanda-tanda ciptaan (bumi, gunung, malam, siang, dst.) | Disebut **secara tematis, bukan struktural**: artikel mencatat Naba' menyebut fenomena alam (awan, gunung, matahari, malam, tumbuhan) sebagai karunia Ilahi dan penciptaan berpasangan — ini **konsisten secara isi** dengan ayat 6–16, tetapi artikel tidak menggambarkannya sebagai segmen, tidak memberi batas 6–16, dan tidak mengaitkannya dengan struktur surah | Tematis konsisten; struktural **tidak dapat dibandingkan** |
| C 17–20 (pusat) | Pusat cincin | — (tidak dibahas) | **Tidak dapat dibandingkan** |
| B′ 21–36 | Balasan akhirat | — (tidak dibahas) | **Tidak dapat dibandingkan** |
| A′ 37–40 | Penutup | — (tidak dibahas) | **Tidak dapat dibandingkan** |
| Struktur cincin A–B–C–B′–A′ | Ring | Artikel tidak menyebut cincin/ring untuk QS 78 (kata "حلقه" untuk Duha di hlm. 194 merujuk pada "lingkaran" oposisi biner yang kembali ke awal, bukan skema cincin QS 78) | **Tidak dapat dibandingkan** |

**Ringkasan tabel:** tidak ada satu pun batas (1–5, 6–16, 17–20, 21–36, 37–40) maupun pusat yang dikonfirmasi, ditolak, atau diubah oleh artikel ini. Satu-satunya titik singgung adalah **kesesuaian tematis** antara daftar fenomena alam dalam paragraf Naba' (hlm. 189) dan isi segmen B 6–16 — tetapi kesesuaian tematis tanpa batas segmen bukan validasi struktural dan tidak dicatat sebagai saksi.

---

## 7. Penilaian ambang P-01

| Kriteria | Penilaian | Alasan |
|----------|-----------|--------|
| Peer-review? | **Ya (terverifikasi sebagian)** | Jurnal melabeli artikel "مقاله علمی پژوهشی" (artikel ilmiah-penelitian); ada tanggal terima/revisi/setuju (21 Jan / 20 Feb / 22 Mei 2022) dan terbit 23 Agu 2022. Proses review sejawat yang rinci (nama reviewer, laporan) **belum terverifikasi** — hanya label dan tanggal yang terlihat di PDF/laman jurnal. |
| Dibaca penuh? | **Ya** | 32/32 halaman (hlm. 177–208) dibaca; 1.434 baris ekstraksi dibaca seluruhnya; pencarian verifikasi untuk نبأ / ۷۸ / ۴۰ / 2019 dilakukan pada teks yang dinormalisasi dan diperiksa silang dengan ekstraksi mentah. |
| Skema cocok (QS 78)? | **Tidak ada skema** | Artikel tidak memuat pembagian QS 78 apa pun. Tidak ada yang dapat dicocokkan dengan tripartit Neuwirth 1–5/6–16/17–40 maupun cincin HO A–B–C–B′–A′. |
| Independen? | **Tidak relevan** | Bukan saksi independen untuk QS 78 karena tidak ada klaim struktural QS 78 di dalamnya. |
| Primer vs sekunder? | **Sekunder (tangan kedua untuk Naba')** | Artikel ini sekunder atas Neuwirth secara umum; paragraf Naba' spesifiknya bersumber pada Alizadeh-Mousavi 2020, hlm. 155, 160 (dan skema Rahman pada hlm. 140–141 dari sumber yang sama). |

### Keputusan

**TIDAK DAPAT DIBANDINGKAN** — bukan kandidat P-01, bukan pembanding skema, bukan berbeda, bukan bertentangan.

Alasan:

1. **Tidak ada klaim struktural QS 78** dalam artikel: tidak ada pembagian, batas, atau pusat untuk An-Naba'. Karena itu artikel ini tidak dapat menguatkan maupun melemahkan tripartit Neuwirth 2019 (1–5 / 6–16 / 17–40) atau cincin HO naba (A 1–5 / B 6–16 / C 17–20 / B′ 21–36 / A′ 37–40). Kedua saksi independen yang sudah ada (Neuwirth 2019 + Robinson 2003) **tetap tidak berubah** oleh temuan ini.
2. **Bukan "berbeda" atau "bertentangan":** perbedaan/pertentangan mensyaratkan klaim alternatif atas batas/pusat yang sama; artikel ini tidak mengajukan klaim alternatif apa pun atas QS 78.
3. **Bukan kegagalan:** hasil negatif ini adalah hasil riset yang sah — artikel yang dinilai dari abstrak di laporan basis data 2026-12-10 kini terverifikasi isi penuhnya, dan ketiadaan pembahasan QS 78 adalah fakta yang tercatat, bukan kekurangan pencarian (pencarian mencakup seluruh teks, termasuk normalisasi bentuk presentasi Arab).

### Relevansi sebagai pembanding sekunder untuk modelNote naba

**Marjinal — latar belakang metode saja, bukan saksi struktur.** Yang dapat dipakai (bila lab memutuskan mencatatnya) hanyalah:

- Artikel ini mendokumentasikan bahwa Neuwirth **memperlakukan QS 78 sebagai surah Makki awal yang bermakna dan terstruktur secara citra/metafora** (perbandingan dengan Mazmur 104, hlm. 189–190) — konsisten dengan tesis umum artikel bahwa surah-surah Makki memiliki kesinambungan struktur sastra dan makna, sementara surah Madani tidak. Ini mendukung **konteks umum** saksi Neuwirth 2019, tetapi **tidak menambah bukti apa pun** untuk batas 1–5/6–16/17–40 atau untuk cincin HO.
- **Rekomendasi tim:** **jangan** mencatat artikel ini sebagai pembanding/comparator QS 78 di modelNote naba (tidak ada skema untuk dibandingkan); bila dicatat sama sekali, catat hanya sebagai **rujukan latar sekunder atas metode Neuwirth** dengan caveat rantai kutipan tangan kedua (via Alizadeh-Mousavi 2020, hlm. 155, 160) dan dengan pernyataan eksplisit bahwa artikel ini **tidak membahas pembagian QS 78**. Keputusan pencatatan diserahkan kepada koordinator/lab — tim ini tidak merekomendasikan pencatatan sebagai comparator.
- Artikel ini **lebih relevan untuk QS 55 (ar-Rahman)** — skema tripartit 1–13 / 14–36 / 37–78 (hlm. 195, via Alizadeh-Mousavi 2020, hlm. 140–141) — dan untuk QS 77 (Mursalat) serta QS 100 (Adiyat) sebagai studi kasus metode Neuwirth. Itu di luar mandat Tim C (QS 78); diserahkan kepada tim yang menangani surah-surah tersebut bila diperlukan.

---

## 8. Hal yang belum terverifikasi / caveat

1. **DOI 10.22034/qkh.2022.7177** — tercantum pada laman jurnal (dan hasil pencarian), tetapi **tidak tercetak di dalam teks PDF**; belum diverifikasi melalui resolver DOI (di luar mandat; tidak ada klaim DOI yang dikarang).
2. **Proses peer-review rinci** — hanya label "مقاله علمی پژوهشی" dan tanggal terima/revisi/setuju yang terverifikasi dari PDF/laman jurnal; identitas reviewer dan isi laporan review tidak tersedia.
3. **Teks Persia RTL** — kutipan verbatim di §4–§5 disalin dari ekstraksi `pdftotext -layout` yang dinormalisasi NFKC; urutan kata dan tanda baca diperiksa terhadap ekstraksi mentah, tetapi **pengecekan visual halaman PDF per halaman tidak dilakukan** (tidak ada render halaman). Angka ayat Persia (١٠، ٤٧، ١٠٤) dan rujukan halaman Alizadeh-Mousavi (155, 160; 140–141) dibaca dari teks hasil ekstraksi.
4. **Terjemahan Indonesia** atas kutipan Persia adalah **terjemahan kerja tim ini**, bukan terjemahan resmi; kutipan Persia verbatim adalah yang otoritatif.
5. **Tautan SID.ir asli dari brief tetap tidak dapat diakses** sebagai PDF dari lingkungan ini (interstitial JavaScript ArvanCloud); PDF yang dibaca berasal dari situs jurnal penerbit yang sama (qkh.journals.miu.ac.ir), sehingga **tidak ada caveat salinan pihak ketiga** untuk isi artikel. Bila SID.ir dapat diakses di lain waktu, isinya semestinya identik (PDF jurnal yang sama, 677 KB), tetapi itu **belum terverifikasi**.
6. **Ejaan nama penulis** bervariasi antar sumber (Benadkoki / Benadkooki / Bandadokuki; Fazili / Fazeli; "Neuwirt" tanpa h di abstrak Inggris) — dicatat di §1; tidak ada ejaan yang dikarang.

---

## 9. Ringkasan eksekutif (untuk koordinator)

- **Artikel dibaca penuh (32 hlm., 1.434 baris).** PDF diperoleh dari situs jurnal penerbit (tautan SID.ir dari brief mengembalikan interstitial JS, bukan PDF).
- **QS 78 disebut tepat 3 baris (hlm. 189–190)**, hanya sebagai perbandingan metafora dengan Mazmur 104 (malam sebagai "pakaian", QS 78:10) — **tanpa pembagian, batas, atau pusat surah**.
- **Tidak ada skema QS 78** untuk dibandingkan dengan tripartit Neuwirth 2019 (1–5/6–16/17–40) maupun cincin HO naba (A 1–5/B 6–16/C 17–20/B′ 21–36/A′ 37–40). Keputusan: **TIDAK DAPAT DIBANDINGKAN** — bukan P-01, bukan pembanding, bukan berbeda/bertentangan. Saksi Neuwirth 2019 + Robinson 2003 tidak berubah.
- **Satu-satunya skema tripartit bernomor ayat dalam artikel adalah QS 55 ar-Rahman (1–13/14–36/37–78, hlm. 195)** — dicatat untuk tim lain, bukan QS 78.
- **Relevansi modelNote naba: marjinal** (latar metode Neuwirth saja, tangan kedua via Alizadeh-Mousavi 2020); tim tidak merekomendasikan pencatatan sebagai comparator QS 78.
- **Tidak ada perubahan** pada model, standar, atau prototipe yang diusulkan dari riset ini.
