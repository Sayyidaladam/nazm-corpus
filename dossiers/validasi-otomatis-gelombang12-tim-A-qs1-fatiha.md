# Gelombang 12 — Tim A: QS 1 lewat booklet Fatiha (proposal-only, RISET)

**Tanggal:** 2026-12-08 (PST) · **Tim:** A — Gelombang 12, Lab Geometri Al-Qur'an
**Tugas:** uji apakah booklet Fatiha (archive.org `isbn_9780954585907`, al-Kitāb 2003, 83 hlm., terj. Kayani) memuat pembagian bernomor / *Analysis* QS 1, dan apakah isinya cocok dengan 8 judul esai QS 1 dari daftar isi Vol. 1 (temuan Gelombang 11 Tim C).
**Status tugas:** RISET proposal-only. Tidak ada yang diubah selain laporan ini. Prototipe (`prototipe-geometri-al-qur-an`), `standar-korpus.md`, GitHub, email, Agent37/OpenClaw, Gemini, ILL/PTIQ, portal geometryqu — semuanya TIDAK disentuh.

---

## 1. Ringkasan eksekutif

**Booklet itu sendiri TIDAK berhasil dibaca.** Item archive.org `isbn_9780954585907` adalah item **lending-only / akses-terbatas** (`"access-restricted-item":"true"`, koleksi `inlibrary` + `printdisabled`): seluruh turunan teks — `djvu.txt`, PDF, EPUB, hOCR — bertanda `"private":"true"` dalam metadata API. Halaman item hanya mengembalikan spanduk donasi (10 baris, tanpa metadata isi); pengambilan langsung `djvu.txt` gagal di hulu (*upstream_fetch_failed*, 1 percobaan, tidak diulang). **Tidak ada satu baris pun teks booklet yang dibaca langsung dari archive.org.**

**Bukti sekunder yang berhasil dibaca:** salinan teks lengkap karya yang sama di Scribd (`Tadabbur 001 Surah Al Fatiha`, 1.298 baris, di-crawl 2026-12-08 22:47 UTC) — **provenansi tak terverifikasi** (unggahan pengguna, tanpa halaman judul/daftar isi, dan paginasi cetaknya berjalan sampai hlm. 87, tidak cocok dengan booklet 83 hlm. — jadi salinan ini **tidak terbukti sebagai booklet itu sendiri**, kemungkinan besar adalah bagian QS 1 dari Vol. 1 IBT). Di salinan ini:

- **Tidak ada pembagian bernomor QS 1 sama sekali.** Kata `Analysis` muncul **0×**; tidak ada segmen bernomor, tidak ada rentang ayat (1–x, x–y) sebagai pembagian surah. Satu-satunya penomoran adalah nomor ayat 1–7 di dalam parafrasa dan komentar kata-per-kata.
- **6 dari 8 judul esai Vol. 1 terkonfirmasi sebagai judul bagian harfiah** (ditambah `THEME` yang hadir tapi OCR-nya garbled): `TAFSIR SURAH AL-FATIHAH` + `THEME`, `RATIONALE OF THE SURAH`, `THE NEED FOR PROPHETHOOD`, `A SUPPLICATION`, `AN INTRODUCTION TO THE QUR'AN`, `RELATIONSHIP WITH SUBSEQUENT SURAHS`. **Tidak terkonfirmasi sebagai judul:** `Style` (hanya muncul 1× sebagai kata biasa di dalam kalimat) dan `Word study and explanation` (0× — tetapi isinya hadir: komentar kata-per-kata ayat 1–7 di hlm. cetak 69–77).
- **Kecocokan struktural kuat dengan temuan Gelombang 11:** isi QS 1 Kayani adalah tafsir Basmalah + komentar ayat-per-ayat Fatihah + esai-esai tematik — bukan pembagian segmen. Ketiadaan pembagian bernomor QS 1 konsisten dengan ciri buku itu sendiri, bukan cacat salinan.

**Penilaian:** model `fatihahIslahi` **TIDAK dibuat** (kondisi pemicunya — booklet memuat pembagian bernomor — tidak terjadi, bahkan pada bukti sekunder). Label yang diusulkan untuk §9A 234: **TERBLOKIR** — primer (booklet) belum dibaca langsung; bukti sekunder hanya menguatkan, tidak menggantikan, pembacaan primer. Rute live-browser yang tersisa dirinci di §5.

**Verifikasi ubin Tanzil (programatik, lokal):** QS 1 = **7 ayat, kontigu 1–7** (`hidden_files/tanzil/quran-uthmani-txt2.txt`, `grep -c "^1|"` = 7; baris `1|1` s.d. `1|7`). Tidak ada ubin model yang perlu diverifikasi karena tidak ada pembagian yang ditemukan. Teks Arab di bawah ini hanya dari Tanzil lokal, bukan dari AlQuranCloud/Quran.com.

---

## 2. Rute yang dicoba + hasil masing-masing

### Rute 1 — Halaman item archive.org (browser.open)
- **URL:** `https://archive.org/details/isbn_9780954585907`
- **Hasil:** halaman ter-crawl 2026-12-02 05:07 UTC, **hanya 10 baris — seluruhnya spanduk donasi** Internet Archive (`"Please Don't Scroll Past This"`, dst.). Judul item terbaca di judul halaman: *"Pondering Over The Qur'an: Tadabbur-e-Qur'an: The Tafsir of Bismillahi-r Rahmani-r Rahim and Sirah al-Fatihah : Amin Ahsan Islahi : Free Download, Borrow, and Streaming : Internet Archive"* — tetapi **tidak ada metadata, daftar berkas, deskripsi, atau status peminjaman yang terbaca** dari halaman ini.
- **Kesimpulan rute:** gagal memperoleh isi; bukan bukti ketiadaan — hanya bukti bahwa fetch teks halaman item tidak mengembalikan badan halaman.

### Rute 2 — Berkas teks penuh `djvu.txt` (browser.open)
- **URL:** `https://archive.org/download/isbn_9780954585907/isbn_9780954585907_djvu.txt`
- **Hasil:** **GAGAL** — `browser_open source fetch failed without a source HTTP status` (`upstream_fetch_failed`, 1 percobaan). **Tidak diulang** (sesuai instruksi: satu kegagalan fetch tidak diulangi lewat endpoint lain).
- **Konteks yang menjelaskan kegagalan:** metadata API (Rute 3) menunjukkan berkas ini `"private":"true"` — kegagalan konsisten dengan pembatasan akses, bukan dengan ketiadaan berkas (berkas ADA, ukuran 132.918 byte, md5 `42da35f47b354fb58b13235d3f5acffc`).

### Rute 3 — API metadata archive.org (browser.open)
- **URL:** `https://archive.org/metadata/isbn_9780954585907`
- **Hasil:** **BERHASIL** — JSON metadata lengkap (41 baris, di-crawl 2026-12-08 22:47 UTC). Inilah satu-satunya sumber primer-terverifikasi tentang booklet dalam ronde ini. Bukti persis di §3.1.
- **Temuan kunci:** `access-restricted-item: true`; koleksi `internetarchivebooks`, `inlibrary`, `printdisabled`; `imagecount: 94`; `notes: "cut off text"`; `files_count: 27`; **semua turunan teks bertanda `private: true`** (`djvu.txt`, `pdf`, `epub`, `chocr.html.gz`, `hocr.html`, `jp2.zip`, `orig_jp2.tar`, `page_numbers.json`, dst.); hanya `meta.xml`, `files.xml`, `scandata.xml`, `meta.sqlite`, dan sejumlah log yang tidak bertanda privat.

### Rute 4 — Berkas `meta.xml` (browser.open)
- **URL:** `https://archive.org/download/isbn_9780954585907/isbn_9780954585907_meta.xml`
- **Hasil:** **BERHASIL** — 6 baris, mengonfirmasi metadata yang sama (judul, pencipta, 2003, 94 gambar, `"cut off text"`, akses-terbatas `true`). Tidak mengandung isi buku. Bukti persis di §3.1.

### Rute 5 — Salinan sekunder Scribd (browser.open + browser.find)
- **URL:** `https://www.scribd.com/document/439142554/Tadabbur-001-Surah-Al-Fatiha` (hasil pencarian web verbatim; BUKAN agregator spam — dokumen teks yang diunggah pengguna)
- **Hasil:** **BERHASIL dibaca penuh** — 1.298 baris teks OCR, di-crawl 2026-12-08 22:47 UTC. Judul dokumen: *"Tadabbur 001 Surah Al Fatiha | PDF | Quran | Islam"*. Isi: tafsir Basmalah + tafsir Surah al-Fatihah ayat-per-ayat + esai-esai, dengan kop berjalan *"PONDERING OVER THE QUR'AN"* / *"SURAH AL-FATIHAH"* dan nomor halaman cetak 62–87.
- **Pencarian di dalam dokumen (browser.find, verbatim):**
  | Istilah | Hasil |
  |---|---|
  | `Analysis` | **0×** — tidak ada bagian "Analysis" |
  | `Contents` | **0×** — tidak ada halaman daftar isi dalam salinan ini |
  | `Word study` / `Word Study` | **0×** — tidak ada judul itu |
  | `STYLE` | **1×, hanya kata biasa** (L1157, di dalam kalimat — bukan judul) |
  | `RATIONALE OF THE SURAH` | 1× — judul bagian (L477) |
  | `THE NEED FOR PROPHETHOOD` | 1× — judul bagian (L887) |
  | `A SUPPLICATION` | 1× — judul bagian (L953) |
  | `AN INTRODUCTION TO THE QUR'AN` | 1× — judul bagian (L1159) |
  | `RELATIONSHIP WITH SUBSEQUENT SURAHS` | 1× — judul bagian (L1227, bagian penutup) |
  | `THEME` | 1× — menyatu dengan parafrasa ayat, OCR garbled (L174) |
  | `explanation` | 2× — hanya kata biasa (L181, L525), bukan judul |
- **Kesimpulan rute:** struktur isi terpetakan lengkap (§3.2). Status bukti: **sekunder, provenansi tak terverifikasi** — lihat caveat paginasi di §4.

### Rute 6 — Pencarian web (browser.search)
- **Kueri:** `"Pondering Over The Qur'an" Islahi Kayani Fatihah "Bismillahi-r Rahmani-r Rahim" contents`
- **Hasil:** 5 hasil; yang relevan: (0) dokumen Scribd di atas; (2) `hudalibrary.com/en/tafsir-books` — hanya mencantumkan judul + pengarang (*"Pondering Over The Qur'an: Tadabbur-e-Qur'an: The Tafsir of Bismillahi-r Rahmani-r Rahim and Sirah al-Fatihah — Amin Ahsan Islahi adapted by Mohammad Saleem Kayani"*), tanpa isi; (1), (3), (4) tidak relevan (tafsir Ahmadiyah, Instagram, terjemahan Saheeh). **Tidak ada sumber lain yang memuat daftar isi atau teks booklet.**

### Rute 7 — Verifikasi Tanzil lokal (exec, exit-code-safe)
- **Perintah:** `grep -c "^1|" hidden_files/tanzil/quran-uthmani-txt2.txt` → **7**; `grep "^1|" ...` → baris `1|1` s.d. `1|7`, kontigu.
- **Hasil:** QS 1 = 7 ayat, 1–7, tanpa celah. (Tidak ada ubin model yang diuji karena tidak ada pembagian yang ditemukan.)

### Rute yang TIDAK dicoba (di luar wewenang subagen / dilarang)
- Live browser + login archive.org + BookReader (perlu agen browser; dirinci di §5).
- Pengunduhan berkas privat lewat endpoint lain (dilarang mengulangi fetch yang gagal; berkas privat memerlukan sesi login).
- Gemini / OpenClaw / ILL / PTIQ (dilarang dalam brief).

---

## 3. Bukti persis

### 3.1 Metadata item archive.org (primer, dibaca langsung via API + meta.xml)

Judul, pencipta, penerbit, tahun — verbatim dari `https://archive.org/metadata/isbn_9780954585907` (L34–L41):

> `"title":"Pondering Over The Qur'an: Tadabbur-e-Qur'an: The Tafsir of Bismillahi-r Rahmani-r Rahim and Sirah al-Fatihah"`, `"creator":["Amin Ahsan Islahi","adapted by Mohammad Saleem Kayani"]`, `"publisher":"Al-Kitab Publications"`, `"date":"2003"`, `"isbn":"9780954585907"`, `"publicdate":"2021-04-17 04:59:00"`, `"imagecount":"94"`, `"notes":"cut off text"`, `"collection":["internetarchivebooks","inlibrary","printdisabled"]`, `"access-restricted-item":"true"`, `"identifier-ark":"ark:/13960/t5n97z30r"`, `"files_count":27`, `"item_size":172683329`

Status privat turunan teks — verbatim (L2, L4–L6, L10):

> `"name":"isbn_9780954585907.epub", … "format":"EPUB", … "private":"true"`; `"name":"isbn_9780954585907.pdf", … "format":"Text PDF", … "private":"true"`; `"name":"isbn_9780954585907_djvu.txt", … "format":"DjVuTXT", … "private":"true"`; `"name":"isbn_9780954585907_hocr.html", … "private":"true"`; `"name":"isbn_9780954585907_jp2.zip", … "private":"true"`, `"filecount":"94"`

`meta.xml` mengonfirmasi potongan yang sama (termasuk `true` untuk akses-terbatas, `94`, `cut off text`, `2003`, `Amin Ahsan Islahi / adapted by Mohammad Saleem Kayani / Al-Kitab Publications`).

### 3.2 Struktur isi salinan sekunder Scribd (dibaca langsung, 1.298 baris)

Urutan bagian beserta nomor halaman cetak yang terbaca di OCR (kop berjalan *"PONDERING OVER THE QUR'AN"* / *"SURAH AL-FATIHAH"*):

1. **Tafsir Basmalah** — judul pembuka verbatim (L2–L7):
   > "Tafsir of the verse / Bismillahi-r Rahmani-r Rahim / In the name of Allah, the Most Gracious, / the Ever Merciful"
   Sub-judul: `HISTORICAL BACKGROUND` (L14), `A PRAYER` (L52), `THE BLESSINGS OF BISMILLAH` (L102). Nomor halaman cetak yang terlihat: 62 (L88), 63 (L148), 64 (L161).
2. **Tafsir Surah al-Fatihah, ayat-per-ayat + THEME** (hlm. cetak 69; L172–L174, OCR garbled):
   > "tafsir surah al-fatihah sorahal-fatinah 69 meccan sorah thanks belong alone, owner sustainer creation; (1) gracious, ever merciful. (2) day recompense. 3) worship, call help. ) guide straight (6) have favoured, incurred displeasure, gone astray. (7) theme sirah expresses our passionate feeling gratitude overwhelms, ought overwhelm, sensible willing reflect providence infinite compassion, justice manifest diverse forms manners universe around us."
   Dilanjutkan komentar kata-per-kata: `hamd` (L181), `rabb` / `al-'alamin` (L191–L195), `ar-Rahman` / `ar-Rahim` (L165–L171, L195), `malik` / `din` (L195–L204), `'ibadah` (L206), `ihdina` (L249), `as-sirat` (L265–L301), `ni'mah` / tiga golongan (L347–L353). Nomor halaman cetak: 69–77 (70 di L178, 71 di L191, 72 di L196, 73 di L208, 74 di L221, 75 di L301, 77 di L463).
3. **RATIONALE OF THE SURAH** (L477):
   > "RATIONALE OF THE SURAH / Arguments for tawhid (belief in the oneness of God)"
   Sub-judul: `Arguments for belief in al-Akhirah (the life Hereafter)` (L539), `Sense of gratitude is the basis of religion` (L729), `Fallacy of taking fear as the basis of religion` (L767). Hlm. cetak 78–82 (78 di L543, 79 di L617, 81 di L789, 82 di L873).
4. **THE NEED FOR PROPHETHOOD** (L887):
   > "'THE NEED FOR PROPHETHOOD / The manner in which the supplication begins is an acknowledgement and recognition of Allah's glory and mercy."
5. **A SUPPLICATION** (L953):
   > "A SUPPLICATION / As a supplication, the significance of this short sitrah is evident from the fact that it is the indispensable part of our most important form of worship. the Salah or Prayer."
   Sub-judul: `The efficacy of the siirah` (L965), `The excellence of the supplication` (L1021), `The opening of this supplication is equally significant` (L1061), `The ending of this supplication also forms a strong recommendation for its acceptance` (L1115). Hlm. cetak 85 (L1123).
6. **AN INTRODUCTION TO THE QUR'AN** (L1159):
   > "AN INTRODUCTION TO THE QUR'AN / 'This sarah occupies the prime place in the Qur'an as its preamble and the opening chapter. It is described in ahadith by various titles that reinforce its significance. For instance, itis called faitatu-!kitab or "the introduction to the Qur'an'…"
   Sub-judul: `The origin of religion and the basis of Divine law` (L1177). Hlm. cetak 87 (L1205).
7. **RELATIONSHIP WITH SUBSEQUENT SURAHS** (L1227) — bagian penutup dokumen:
   > "RELATIONSHIP WITH SUBSEQUENT SURAHS / From the above, the relationship of this sirab with the Qur'an as a whole should he quite clear. However, how does it relate co the sirah that follows it ~ sarah al-Baqarah? / Looking at the end of sfrah al-Fatibah and the opening of sarah al-Bagarah. we find that the relationship beeween the two sfirahs is very much similar to a supplication and the response it evokes…"
   Dokumen berakhir di L1289 (*"…they both elucidate che acceptance of the supplication made in al-Fatihah and further elaborate on what is succinctly alluded to in its last portion"*), dilanjutkan metadata Scribd (`Additional Details`, deskripsi Tadabbur-i-Qur'an, rating 5.0).

**Tidak ada satu pun rentang bernomor pembagian surah** (mis. `1–3 / 4–7` atau `Section 1: Verses (x–y)`) di seluruh 1.298 baris. Penomoran yang ada hanyalah nomor ayat 1–7 dalam parafrasa/penjelasan kata dan penomoran sub-poin (i)/(ii)/(iii) di dalam esai.

### 3.3 Tanzil lokal — QS 1 (programatik)

`hidden_files/tanzil/quran-uthmani-txt2.txt`, `grep "^1|"` — 7 baris, kontigu 1–7:

> `1|1|بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ` · `1|2|ٱلْحَمْدُ لِلَّهِ رَبِّ ٱلْعَٰلَمِينَ` · `1|3|ٱلرَّحْمَٰنِ ٱلرَّحِيمِ` · `1|4|مَٰلِكِ يَوْمِ ٱلدِّينِ` · `1|5|إِيَّاكَ نَعْبُدُ وَإِيَّاكَ نَسْتَعِينُ` · `1|6|ٱهْدِنَا ٱلصِّرَٰطَ ٱلْمُسْتَقِيمَ` · `1|7|صِرَٰطَ ٱلَّذِينَ أَنْعَمْتَ عَلَيْهِمْ غَيْرِ ٱلْمَغْضُوبِ عَلَيْهِمْ وَلَا ٱلضَّآلِّينَ`

---

## 4. Penilaian

### 4.1 Yang terbukti
- **Booklet adalah item lending-only.** Metadata API (primer, dibaca langsung) membuktikan `access-restricted-item: true`, koleksi `inlibrary`/`printdisabled`, dan semua turunan teks `private: true`. Kegagalan fetch `djvu.txt` konsisten dengan fakta ini.
- **Identitas bibliografis booklet terkonfirmasi:** Islahi, terj./adaptasi Kayani, Al-Kitab Publications 2003, ISBN 9780954585907, 94 citra pindaian, catatan `"cut off text"` (teks pindaian berpotensi terpotong di tepi — caveat untuk pembacaan visual nanti).
- **Tidak ada pembagian bernomor QS 1 dalam teks Kayani yang tersalin di Scribd** (0× `Analysis`, 0× `Contents`, tidak ada segmen bernomor). Ini temuan negatif yang kuat pada salinan sekunder — tetapi BUKAN pembacaan primer booklet.
- **6 dari 8 judul esai Vol. 1 hadir sebagai judul bagian harfiah** dalam salinan tersebut (Rationale, Need for Prophethood, A Supplication, An Introduction, Relationship, + Theme garbled-OCR); isi `Word study and explanation` hadir sebagai komentar kata-per-kata ayat 1–7 (hlm. 69–77), meski judulnya tidak ditemukan; `Style` tidak ditemukan sebagai judul.

### 4.2 Yang TIDAK terbukti / caveat
- **Booklet itu sendiri belum dibaca satu baris pun.** Semua kesimpulan isi di atas berasal dari salinan Scribd (sekunder). Label apa pun tentang booklet harus tetap **TERBLOKIR** sampai pembacaan primer.
- **Diskrepansi paginasi — caveat terbesar.** Salinan Scribd menampilkan nomor halaman cetak sampai **87** (`SORAMALSATINAH 87`, L1205), sementara booklet disebut **83 hlm.** Bila angka 83 benar, salinan Scribd **bukan** booklet al-Kitāb 2003, melainkan bagian QS 1 dari Vol. 1 IBT (2006/2007) atau cetakan lain dengan paginasi berbeda. Akibatnya salinan ini menguatkan temuan Gelombang 11 tentang *teks Kayani QS 1 secara umum*, tetapi **tidak membuktikan** isi booklet 83-hlm. itu sendiri.
- **Salinan Scribd tidak memuat halaman depan.** Dokumen dimulai langsung pada tafsir Basmalah; nomor halaman cetak pertama yang terlihat adalah 62. Halaman judul, daftar isi, kata pengantar penerjemah, dan hlm. cetak 1–~61 tidak ada dalam salinan ini — sehingga judul `Style` / `Word study and explanation` (bila memang berupa judul di dalam buku) bisa saja berada di bagian yang tidak tersalin, atau merupakan parafrasa daftar isi, bukan judul dalam teks.
- **Kualitas OCR Scribd buruk** (galat eja di mana-mana: `sitrah`, `sirab`, `che`, `Allsh`, `Meccan` → `meccan`, dsb.). Judul `THEME` hanya terbaca lewat konteks garbled (L174); kemungkinan judul lain yang pendek juga hilang dalam OCR tidak dapat dikesampingkan sepenuhnya — tetapi `Analysis` (kata yang dicari, 8 huruf, khas) 0× pada teks sepanjang 1.298 baris adalah bukti negatif yang cukup kuat.
- **Catatan metadata `"cut off text"`** berarti pindaian archive.org sendiri berpotensi memotong teks di tepi halaman; pembacaan visual BookReader nanti harus memeriksa tepi halaman.

### 4.3 Kesimpulan
Temuan Gelombang 11 (Tim C) **teruji dan menguat**: ketiadaan pembagian bernomor QS 1 adalah ciri teks Kayani itu sendiri — tafsir QS 1 disusun sebagai Basmalah + komentar ayat-per-ayat + 8 esai tematik, bukan sebagai *Analysis* bersegmen seperti QS 2. **Tidak ada dasar untuk model `fatihahIslahi`** dari rute ini; draf model tidak disiapkan karena kondisi pemicunya tidak terjadi. Yang tersisa hanyalah pembacaan primer booklet (BookReader, live browser + login) sebagai penutup formal — untuk memastikan booklet 83-hlm. memang memuat teks yang sama (dan memeriksa halaman depan + judul `Style`/`Word study`).

---

## 5. Rute live-browser yang tersisa (bila ada)

**Blokir struktural:** seluruh teks booklet berada di balik *controlled digital lending* archive.org. Dibutuhkan agen dengan live browser + akun archive.org yang login.

1. **Login** ke `archive.org` (akun yang sudah ada; bila belum ada, pendaftaran gratis — bukan registrasi berbayar).
2. **Buka halaman item** `https://archive.org/details/isbn_9780954585907` → klik **Borrow** (peminjaman 1 jam, dapat diperpanjang) → buka **BookReader** (baca visual per halaman).
3. **Yang harus dicek, berurutan:**
   a. **Halaman judul + halaman hak cipta** — konfirmasi edisi (Al-Kitab 2003, Kayani) dan jumlah halaman akhir (apakah benar 83?).
   b. **Daftar isi (bila ada)** — apakah 8 judul esai tercantum? Apakah ada judul `Style` dan `Word study and explanation`? Foto/catat nomor halamannya.
   c. **Halaman depan (hlm. 1–~56)** — apa isinya sebelum tafsir Basmalah dimulai (yang menurut salinan Scribd dimulai sekitar hlm. cetak 57–62)? Apakah ada pendahuluan umum?
   d. **Awal tafsir Basmalah** — nomor halaman cetak pertama; bandingkan dengan salinan Scribd (hlm. 62).
   e. **Bagian Tafsir Surah al-Fatihah (hlm. ~69–77)** — cari judul `THEME`, `Style`, `Word study` secara visual; pastikan tidak ada judul `Analysis` / segmen bernomor yang lolos dari OCR Scribd.
   f. **Bagian esai (hlm. ~77–83)** — verifikasi visual keempat judul `RATIONALE OF THE SURAH`, `THE NEED FOR PROPHETHOOD`, `A SUPPLICATION`, `AN INTRODUCTION TO THE QUR'AN`, `RELATIONSHIP WITH SUBSEQUENT SURAHS`.
   g. **Halaman terakhir** — apakah buku berakhir pada `RELATIONSHIP WITH SUBSEQUENT SURAHS`? Periksa tepi halaman (catatan `"cut off text"`).
4. **Kriteria selesai:** bila BookReader mengonfirmasi (i) tidak ada `Analysis`/segmen bernomor dan (ii) daftar isi/judul cocok dengan §3.2, maka §9A 234 dapat ditingkatkan dari TERBLOKIR menjadi catatan penutup (tetap tanpa model); bila ternyata ada pembagian bernomor, catat rentang lengkap + verifikasi ubin vs Tanzil (§3.3) + siapkan draf `fatihahIslahi`.

**Alternatif tanpa login (bila BookReader gagal):** tidak ada — seluruh turunan teks privat; unduhan langsung memerlukan sesi terautentikasi. Salinan Scribd sudah dimanfaatkan maksimal sebagai bukti sekunder.

---

## 6. Draf butir §9A 234 (untuk putusan pengguna)

**234. QS 1 lewat booklet Fatiha — TERBLOKIR, primer belum dibaca langsung; bukti sekunder menguatkan ketiadaan pembagian bernomor (DIUSULKAN — menunggu putusan pengguna; Gelombang 12 Tim A).** Sumber yang dituju: Amīn Aḥsan Iṣlāḥī, *Pondering Over The Qur'an: Tadabbur-e-Qur'an: The Tafsir of Bismillahi-r Rahmani-r Rahim and Sirah al-Fatihah*, terj./adaptasi Mohammad Saleem Kayani, Al-Kitab Publications 2003, ISBN 9780954585907 — item archive.org `isbn_9780954585907` (94 citra pindaian; `"publicdate":"2021-04-17 04:59:00"`; `"notes":"cut off text"`). **Bukti akses (primer, dibaca langsung 2026-12-08 via API metadata):** `"access-restricted-item":"true"`, `"collection":["internetarchivebooks","inlibrary","printdisabled"]`, dan seluruh turunan teks `"private":"true"` (`isbn_9780954585907_djvu.txt` 132.918 byte, PDF, EPUB, hOCR, JP2) — item lending-only; halaman item hanya mengembalikan spanduk donasi (10 baris); pengambilan langsung `djvu.txt` gagal di hulu (`upstream_fetch_failed`, 1 percobaan, tidak diulang). **Tidak satu baris pun teks booklet dibaca langsung.** **Bukti sekunder (dibaca penuh 2026-12-08, provenansi tak terverifikasi):** salinan teks Scribd `Tadabbur 001 Surah Al Fatiha` (https://www.scribd.com/document/439142554/Tadabbur-001-Surah-Al-Fatiha, 1.298 baris) — `Analysis` 0×, `Contents` 0×, `Word study` 0×, tidak ada segmen bernomor/rentang ayat sebagai pembagian surah; judul bagian harfiah yang terkonfirmasi: `TAFSIR SURAH AL-FATIHAH` + `THEME` (OCR garbled, hlm. 69), `RATIONALE OF THE SURAH` (hlm. ~77), `THE NEED FOR PROPHETHOOD`, `A SUPPLICATION`, `AN INTRODUCTION TO THE QUR'AN`, `RELATIONSHIP WITH SUBSEQUENT SURAHS` (penutup); isi `Word study and explanation` hadir sebagai komentar kata-per-kata ayat 1–7 (hlm. 69–77: *hamd, rabb, ar-Rahman/ar-Rahim, malik, din, 'ibadah, ihdina, as-sirat, ni'mah*); `Style` hanya 1× sebagai kata biasa (*"in a style so magnificent"*) — bukan judul. **Penilaian bukti:** temuan Gelombang 11 (Tim C) — QS 1 hanya terdiri dari 8 judul esai tanpa pembagian bernomor, sementara QS 2 dalam jilid yang sama punya segmen bernomor — **teruji dan menguat** pada teks Kayani yang tersalin; ketiadaan pembagian bernomor adalah ciri buku itu sendiri, bukan cacat salinan. **Caveat:** (a) salinan Scribd menampilkan nomor halaman cetak sampai 87, tidak cocok dengan booklet 83 hlm. — salinan itu kemungkinan bagian QS 1 Vol. 1 IBT, bukan booklet al-Kitāb 2003, sehingga tidak membuktikan isi booklet; (b) salinan Scribd tanpa halaman depan (hlm. cetak pertama yang terlihat: 62) — judul `Style`/`Word study` bisa berada di bagian yang tidak tersalin; (c) OCR Scribd buruk; (d) metadata booklet mencatat `"cut off text"` (tepi pindaian berpotensi terpotong). **Tanzil (programatik, lokal):** QS 1 = 7 ayat, kontigu 1–7 (`grep -c "^1|"` = 7) — tidak ada ubin model yang diuji karena tidak ada pembagian yang ditemukan. **Label: TERBLOKIR** — model `fatihahIslahi` **TIDAK dibuat** (kondisi pemicu — pembagian bernomor dalam booklet — tidak terjadi bahkan pada bukti sekunder). **Tidak berubah:** hero 204 model, hijau 139, DRAF 63, SEBAGIAN 2, L1 42 pasangan; tidak ada model QS 1 yang berubah. **Tindak lanjut (bukan prasyarat label lain):** pembacaan visual BookReader via live browser + login archive.org (pinjam 1 jam) — cek halaman judul, daftar isi, hlm. depan 1–~56, judul `Style`/`Word study`, dan halaman terakhir; bila mengonfirmasi ketiadaan `Analysis`, butir ini menjadi catatan penutup tanpa model; bila ternyata ada pembagian bernomor, catat rentang lengkap + verifikasi ubin vs Tanzil + siapkan draf `fatihahIslahi`. **Status penerapan: BELUM DITERAPKAN — menunggu putusan pengguna atas label TERBLOKIR ini.**

---

## 7. Catatan kepatuhan

- Tidak ada edit prototipe, standar, atau berkas lain — hanya laporan ini.
- Teks Arab hanya dari Tanzil lokal (`hidden_files/tanzil/quran-uthmani-txt2.txt`); tidak ada salinan dari AlQuranCloud/Quran.com.
- Perintah verifikasi exit-code-safe (`grep -c … || true`; penilaian dari output, bukan exit code).
- Pembedaan jujur: **dibaca langsung** (metadata API archive.org, meta.xml, teks Scribd, Tanzil lokal) vs **sekunder** (isi Scribd sebagai cermin teks Kayani — provenansi tak terverifikasi) vs **tidak terverifikasi** (isi booklet itu sendiri).
- Tidak ada pembelian, langganan, registrasi berbayar, email, atau tautan agregator spam yang dibuka.
