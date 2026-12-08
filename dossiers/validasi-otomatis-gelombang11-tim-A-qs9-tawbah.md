# Validasi Otomatis Gelombang 11 — Tim A: QS 9 at-Tawbah — Model Islahi `taubahIslahi` (2026-12-08)

**Selesai — proposal-only.** TANPA edit prototipe, TANPA perubahan status, TANPA push
GitHub, TANPA email, TANPA Agent37, TANPA ILL, TANPA portal, TANPA main chat.
Mandat koordinator Gelombang 11 (2026-12-08).

**Baseline:** hero **202 model**, hijau **137**, DRAF **63**, SEBAGIAN **2**; §9A
terakhir **230**. Model live `taubah` tidak berubah dalam riset ini.

## §0. Ringkasan eksekutif

| Butir | Objek | Hasil |
|---|---|---|
| **A-1** | QS 9 at-Tawbah — Islahi (26 bagian) | **USULAN model baru `taubahIslahi`, TERVALIDASI (atribusi), sekuensial, tanpa pusat** — Analysis bernomor lengkap, dibaca penuh secara visual (§1–§2); draf butir §9A §3; payload §4 |

**Dampak angka bila A-1 disetujui apa adanya:** hero 202 → **203**; hijau 137 →
**138**; DRAF tetap 63; SEBAGIAN tetap 2. Tidak ada model lama yang berubah
status; tidak ada model yang dihapus; `RING_FOR_SURAH[9]` tetap `taubah`.

**Caveat tombol UI (§9A 142):** rencana tombol pemilih + kunci i18n
`btnTaubahIslahi` tercantum di §5 laporan ini — dirancang agar ditambahkan
**bersama** penerapan lapisan data, sehingga cacat §9A 142 tidak terulang.
Penambahan tombol tetap menunggu persetujuan pengguna atas butir ini.

**Status rute Gelombang 10 Tim C §5 — TERSELESAIKAN:** berkas Tawbah per-surah
yang dulu gagal dibaca (text-fetch gagal, bodi kosong) kini sudah diarsipkan
koordinator sebagai PDF dan berhasil dibaca penuh secara visual. QS 9 bukan
lagi terblokir.

## §1. QS 9 at-Tawbah — 26 bagian, DIBACA PENUH → usulan

### §1.1 Sumber dan cara baca

- Sumber: *Tadabbur-i Qur'an*, terj. Inggris, Sūrah al-Tawbah (9) — PDF
  per-surah `hidden_files/tadabbur-e-quran-vol-3-surah-tawbah-09.pdf`,
  **110 hlm., 79.279.685 byte, md5 `85f1f79a94c549a1596a0698bb1d3307`**,
  diunduh 2026-12-08 via curl langsung dari
  `https://amin-ahsan-islahi.org/pdfs/tadabbur-e-quran-vol-3-surah-tawbah-09.pdf`
  (situs resmi amin-ahsan-islahi.org, daftar English Books: "Tadabbur e Quran
  Vol.3 [Surah Tawbah (09)]").
- Bagian "Analysis of Meanings": **PDF hlm. 1–5, cetak hlm. 1–5** (pendahuluan
  + Analysis di hlm. 1–2; Analysis bernomor berlanjut hlm. 2–5; Analysis
  ditutup hlm. 5 dengan kalimat "A glance at this analysis shows that each
  section of this sūrah is coherently and meaningfully arranged and is related
  to one other in a very natural way from the very beginning to the end."
  lalu "With God's help and grace, I now begin with the explanation of the
  sūrah." dan tafsir "Section 1: (1-28)" dimulai).
- **Berkas tanpa lapis teks — pindaian gambar.** `pdftotext` hlm. 1–5
  mengembalikan hanya karakter form-feed (0 karakter teks); hlm. 1–2
  mengembalikan 2 byte. Dibaca **penuh secara visual**: seluruh Analysis
  (hlm. 1–5) dirender `pdftoppm` 150 dpi dan dibaca sebagai gambar, pola
  pembacaan visual QS 3 Gelombang 10. Hlm. 6, 13, 109–110 ikut dibaca visual
  sebagai cek silang (teks Arab tafsir + kolofon).
- **Tanpa OCR.** `tesseract`, `ocrmypdf`, `gs` tidak tersedia di VM ini
  (`which` hanya menemukan `pdftoppm`, `pdftotext`, `python3`, `node`); tidak
  ada pustaka OCR Python. Tidak ada bagian laporan ini yang bergantung pada
  OCR — semua label "Verses (x-y)" dibaca mata dari render 150 dpi, dan
  rentangnya diverifikasi programatik (§2).
- Perbandingan gaya dengan materi Saleem yang dikenal: Analysis QS 8 di Vol. 3
  lokal (`hidden_files/islahi-pdfs/_vol_3_sura_06_through_09.pdf`, PDF hlm.
  322–326, md5 `97c26bc3f3240c9caa4dea7f3e4ccfb9`) — pola label "Verses (x-y)"
  yang sama, kosakata yang sama ("(sws)", "jihād", "zakāh", "Nasi'",
  "sābiqūn", "muhājirūn and anṣār", "Darār mosque", "dhimmīs", "jizyah"),
  dan **baris kaki hak cipta yang identik kata demi kata** (lihat §1.3).

### §1.2 Dua puluh enam bagian (tema diringkas dalam bahasa Indonesia dari teks Islahi langsung)

1. **1–4** — Deklarasi pembebasan (bara'ah) dari musyrik pelanggar perjanjian;
   tenggang empat bulan; pengumuman saat haji; pengecualian bagi musyrik yang
   menepati perjanjian.
2. **5–6** — Perintah memerangi musyrik setelah bulan-bulan haram berlalu;
   suaka bagi yang meminta perlindungan agar mendengar firman Allah.
3. **7–16** — Tidak ada perjanjian baru dengan musyrik; alasan-alasannya;
   perjanjian Quraisy di Masjidil Haram tetap berlaku selama mereka
   menepatinya; kejahatan Quraisy; kabar gembira jangan takut.
4. **17–22** — Musyrik Quraisy tak berhak menjadi pemelihara Baitullah; hanya
   orang beriman yang berhak; memberi minum jamaah haji dan memakmurkan masjid
   tidak menggantikan iman dan jihad.
5. **23–28** — Peringatan agar tidak mengutamakan ikatan keluarga atas iman;
   pelajaran dari perang-perang sebelumnya dan Hunayn; musyrik itu najis,
   dilarang mendekati Masjidil Haram; Allah mengganti kerugian harta.
6. **29–35** — Perintah memerangi Ahli Kitab hingga tunduk dan membayar jizyah;
   keburukan akidah dan akhlak mereka; permusuhan ulama dan rahib terhadap
   Islam.
7. **36–37** — Perang melawan musyrik harus kolektif, tanpa konsesi pada
   kelompok mana pun; hormati bulan-bulan haram; bid'ah nasi' menggeser bulan
   dari kalender lunar.
8. **38–42** — Peringatan bagi munafik yang mengelak dari jihad; Allah dapat
   mengganti mereka; kisah gua (hijrah) sebagai pengingat; contoh munafik
   dengan sumpah palsu.
9. **43–46** — Teguran lembut kepada Nabi karena menerima alasan palsu orang
   yang minta izin tidak ikut jihad.
10. **47–52** — Jaminan bagi Rasul: munafik yang tidak ikut jihad justru
    menguntungkan; mereka akan menyebar kerusakan; mereka mengharap musibah
    menimpa kaum muslimin.
11. **53–57** — Infak munafik tidak bernilai di sisi Allah; salat dan infak
    mereka hanya pura-pura; Nabi diperintah tidak menghiraukan harta dan
    pengikut mereka.
12. **58–60** — Kelompok munafik yang bersama Nabi selama mendapat bagian harta
    sedekah; penerima zakat yang sebenarnya.
13. **61–66** — Para pendurhaka di kalangan munafik yang menyebar propaganda
    terhadap Nabi, menuduhnya mudah percaya, mengejek; sumpah palsu dan alasan
    menggelikan.
14. **67–70** — Watak munafik laki-laki dan perempuan beserta nasib mereka di
    dunia dan akhirat.
15. **71–72** — Watak mukmin laki-laki dan perempuan beserta kesuksesan mereka
    di akhirat.
16. **73–78** — Perintah bersikap tegas terhadap munafik seperti terhadap
    kafir; mereka menyembunyikan kekufuran di balik sumpah palsu; ingkar janji
    menambah kemunafikan.
17. **79–84** — Ejekan munafik terhadap mukmin yang berinfak dan terhadap yang
    berangkat jihad dengan alasan cuaca; peringatan Allah; Nabi dilarang
    memohonkan ampun bagi mereka.
18. **85–96** — Alasan-alasan palsu orang yang enggan mengikuti tuntutan agama;
    watak mukmin sejati; orang yang alasannya dapat diterima dirinci; yang
    beralasan pincang diancam.
19. **97–101** — Munafik di kalangan Badui dan orang ikhlas di antara mereka;
    as-sabiqun dan pengikut mereka dipuji; munafik Badui dan Madinah
    diperingatkan.
20. **102–106** — Kabar gembira diterimanya tobat orang yang berubah sikap;
    Nabi diperintah melatih dan mendoakan mereka; ampunan sebagian ditangguhkan.
21. **107–110** — Peringatan keras bagi pembangun Masjid Dirar; Nabi dilarang
    salat di dalamnya.
22. **111–113** — Penjelasan perjanjian antara Allah dan mukmin serta
    syarat-syaratnya.
23. **114–116** — Nabi dan mukmin dilarang memohonkan ampun bagi musyrik yang
    mati, walau kerabat dekat; sifat istighfar Ibrahim untuk ayahnya dijelaskan.
24. **117–118** — Kabar gembira diterimanya tobat secara umum bagi Nabi dan
    semua muhajirin dan ansar yang ikhlas; tobat tiga orang yang ditangguhkan
    (di ayat 106) kini diterima.
25. **119–122** — Seruan kepada penduduk Madinah dan Badui agar mengikuti Nabi
    dengan ikhlas, bahkan mengorbankan nyawa; setiap kesusahan berbuah pahala;
    utusan tiap kelompok untuk belajar dan mengajar.
26. **123–129** — Arahan umum: perangi kafir di wilayah sekitar; orang yang
    berpaling dari Al-Qur'an dan Nabi; Nabi sebagai rahmat besar; perintah
    bertawakal hanya kepada Allah.

### §1.3 Provenansi — Saleem terverifikasi (dengan satu caveat yang dicatat)

**Caveat (dicatat jujur, bukan disembunyikan).** Metadata PDF: Title
"Microsoft Word - 09 Surah Tawbah _2__azeem.doc", Author "Azeem Ayub",
Creator PScript5.dll Version 5.2.2, Producer GPL Ghostscript 9.06,
CreationDate 2023-06-21. Ini **kompilasi ulang 2023, bukan typeset asli
Saleem/Al-Mawrid**, dan berkas per-surah ini **tanpa halaman judul** sehingga
kredit penerjemah tidak tercetak di dalamnya. Nama "Saleem" tidak muncul
di berkas ini.

**Bukti konvergen bahwa teksnya adalah terjemahan Saleem** (lima jalur,
saling menguatkan):

1. **Baris kaki hak cipta identik dengan Vol. 3 lokal edisi Saleem.**
   Setiap halaman berkas Tawbah (termasuk hlm. 1) membawa: © "All rights of
   this book are reserved for the publisher and the author. This copy is for
   reading purpose only. This copy cannot be uploaded on any website except
   those of the publisher and the author." — kata demi kata sama dengan baris
   kaki Vol. 3 lokal (`_vol_3_sura_06_through_09.pdf`, diverifikasi via
   `pdftotext` hlm. 322), yang dipakai lab untuk QS 8 sebagai edisi Saleem.
2. **Konvensi yang sama.** Judul bagian "Analysis of Meanings", label
   "Verses (x-y)" bernomor, "(sws)" di setiap penyebutan Nabi, transliterasi
   "sūrah / jihād / zakāh / Nasi' / sābiqūn / muhājirūn / anṣār / Darār /
   dhimmīs / jizyah" — persis pola Analysis QS 8 (Vol. 3 lokal, hlm.
   322–326: "Verses (1-4)", "Verses (5-8)", … "Verses (71-75)").
3. **Salinan dokumen yang sama di Scribd** ("Tadabbur e Quran Vol.3 (Surah
   Tawbah (09))", scribd.com/document/654450713) mencantumkan Author: Amin
   Ahsan Islahi, memuat kalimat penutup Analysis yang sama ("A glance at this
   analysis shows that each section of this sūrah is coherently and
   meaningfully arranged…"), baris kaki yang sama, dan daftar isi tafsir yang
   sama (Section 1: (1-28) … Section XI: (113-129)).
4. **Kolofon Islahi sendiri menutup berkas** (PDF hlm. 110, dibaca visual):
   "This brings me to an end to the explanation of this sūrah today, Friday,
   at 9 am. May God forgive our blemishes and make a place of the truth in our
   hearts … Lahore, 15 August 1969" — ciri khas naskah Tadabbur.
5. **Dihos di situs resmi** amin-ahsan-islahi.org sebagai "Tadabbur e Quran
   Vol.3 [Surah Tawbah (09)]" di daftar English Books.

**Penilaian Tim A:** bukti konvergen ini lebih kuat daripada kasus QS 4
Gelombang 10 (Vol. 2 tanpa halaman judul, yang tetap direkomendasikan
TERVALIDASI (atribusi) dengan putusan-dalam-putusan dan disetujui pengguna
dalam §9A 223–230). **Rekomendasi: TERVALIDASI (atribusi).** Caveat
kompilasi-ulang 2023 dicatat di dalam `modelNote` payload dan di draf §9A
(§3) agar pengguna memutuskan dengan mata terbuka; bila pengguna menahan,
model masuk sebagai DRAF (bukan gugur — rentangnya tetap Islahi, hanya
saksinya yang ditahan).

### §1.4 Catatan pasangan QS 8↔QS 9 (dari pendahuluan, PDF hlm. 1)

Pendahuluan QS 9 menyatakan sendiri hubungan pasangan dengan QS 8:

> "This sūrah is the last one of chapter 2. Its relationship with Sūrah
> al-Anfāl, the previous sūrah is the same as what a text has with its
> explanation or what a premise has with its real objective. … The first of
> these is directed entirely to the Muslims and the second primarily to the
> Idolaters, People of the Book and the Hypocrites. The first one prepares the
> Muslims for war and the second gives an ultimatum for war and declares it."

Juga: "This sūrah is the last one of chapter 2" — konsisten dengan Bab 2 =
QS 6–9 (bandingkan catatan penomoran bab di payload `anfalIslahi`: QS 8
adalah surah ketiga Bab 2; QS 9 surah keempat/terakhir Bab 2). Klaim pasangan
ini dicatat sebagai pernyataan Islahi sendiri, bukan invensi lab; tidak ada
klaim pasangan cermin (mirror) di dalam QS 9.

### §1.5 Catatan penomoran tafsir (silang, bukan dasar model)

Tafsir sendiri membagi QS 9 menjadi **11 bagian**: Section 1: (1-28)
(**terverifikasi di berkas**, PDF hlm. 5); II: (29-35); III: (36-37); IV:
(38-42); V: (42-60); VI: (61-72); VII: (73-80); VIII: (81-89); IX: (90-99);
X: (100-112); XI: (113-129) — II–XI per daftar isi Scribd dari dokumen yang
sama, belum dicek visual satu per satu. Dua hal dicatat:

- "Section V" terdaftar sebagai **(42-60)**, sehingga bertumpang tindih
  dengan Section IV (38-42) pada ayat 42 — pengelompokan tafsir saja, bukan
  cacat rentang Analysis (Analysis S8 = 38–42 dan S9 = 43–46 bersih).
- Silang yang terverifikasi: tafsir Section 1 (1–28) sama persis dengan
  gabungan Analysis S1–S5 (1–4, 5–6, 7–16, 17–22, 23–28) — koroborasi
  internal bahwa Analysis dan tafsir memakai batas yang sama di awal surah.

Dasar model tetap **26 label Analysis**, bukan 11 judul tafsir.

## §2. Verifikasi ubin programatik vs Tanzil

Skrip: `hidden_files/gen-payload-gel11-taubahIslahi.py` (juga generator
payload; Arab diambil programatik dari Tanzil, bukan diketik ulang).

- Rentang: 1–4, 5–6, 7–16, 17–22, 23–28, 29–35, 36–37, 38–42, 43–46, 47–52,
  53–57, 58–60, 61–66, 67–70, 71–72, 73–78, 79–84, 85–96, 97–101, 102–106,
  107–110, 111–113, 114–116, 117–118, 119–122, 123–129.
- **26 segmen, kontigu 1–129, tanpa celah/tumpang tindih, tanpa koreksi
  label.** Tanzil (`hidden_files/tanzil/quran-uthmani-txt2.txt`) QS 9 = **129
  ayat** — cocok.
- Arab ayat pertama tiap segmen: **26/26 byte-identik dengan Tanzil**
  (dicek ulang dari payload yang ditulis, bukan dari memori skrip).
- **Catatan basmalah:** QS 9 tanpa basmalah; `ar` S1 langsung 9:1 tanpa
  basmalah — berbeda dari payload lain (yang mengawali S1 dengan basmalah);
  0 kemunculan "بِسْمِ" di payload — benar dan disengaja. `ar` S22 (9:111)
  mempertahankan penanda ۞ dari Tanzil, seperti payload `anfalIslahi` S11
  (8:41).

## §3. Draf butir §9A (lengkap, gaya §9A; nomor diisi koordinator)

> **§9A 23X. Model sekuensial Islahi baru `taubahIslahi` QS 9 — TERVALIDASI
> (atribusi), BUKAN cincin (DIAJUKAN 2026-12-08; Gelombang 11 Tim A —
> menunggu putusan pengguna).** Sumber: Amīn Aḥsan Iṣlāḥī, *Tadabbur-i
> Qur'ān*, terj. Inggris (Saleem), Sūrah al-Tawbah — "Analysis of Meanings",
> PDF hlm. 1–5, cetak hlm. 1–5 — dibaca penuh 2026-12-08 secara visual dari
> PDF per-surah (hidden_files/tadabbur-e-quran-vol-3-surah-tawbah-09.pdf, 110
> hlm., md5 `85f1f79a94c549a1596a0698bb1d3307`; berkas tanpa lapis teks —
> pindaian gambar; unduhan langsung dari amin-ahsan-islahi.org, daftar English
> Books: "Tadabbur e Quran Vol.3 [Surah Tawbah (09)]"); edisi yang sama dengan
> yang dipakai lab untuk QS 8 (Vol. 3 lokal, md5
> `97c26bc3f3240c9caa4dea7f3e4ccfb9`; item archive.org tadabbur_eng /
> islahi_tadabbur_al_quran). 26 bagian: (1) 1–4 deklarasi pembebasan dari
> musyrik pelanggar perjanjian; (2) 5–6 perangi musyrik, suaka bagi peminta
> perlindungan; (3) 7–16 tiada perjanjian baru, kejahatan Quraisy; (4) 17–22
> musyrik tak berhak memelihara Baitullah; (5) 23–28 jangan utamakan keluarga
> atas iman, pelajaran Hunayn; (6) 29–35 perangi Ahli Kitab hingga membayar
> jizyah; (7) 36–37 perang kolektif, bulan haram, bid'ah nasi'; (8) 38–42
> peringatan munafik pengelak jihad, kisah gua; (9) 43–46 teguran lembut kepada
> Nabi; (10) 47–52 jaminan: ketiadaan munafik menguntungkan; (11) 53–57 infak
> munafik tak bernilai; (12) 58–60 munafik pemburu sedekah, penerima zakat;
> (13) 61–66 pendurhaka munafik: propaganda dan sumpah palsu; (14) 67–70 watak
> munafik; (15) 71–72 watak mukmin; (16) 73–78 bersikap tegas terhadap
> munafik; (17) 79–84 ejekan atas infak dan jihad, larangan memohonkan ampun;
> (18) 85–96 alasan palsu, watak mukmin sejati; (19) 97–101 munafik Badui,
> as-sabiqun dipuji; (20) 102–106 tobat yang berubah sikap; (21) 107–110
> Masjid Dirar; (22) 111–113 perjanjian Allah dengan mukmin; (23) 114–116
> larangan memohonkan ampun bagi musyrik, istighfar Ibrahim; (24) 117–118
> tobat umum diterima; (25) 119–122 ikuti Nabi dengan ikhlas, utusan belajar;
> (26) 123–129 arahan umum, Nabi rahmat besar, tawakal. **Ubin terverifikasi
> programatik vs Tanzil: 26 segmen, 129 ayat, kontigu 1–129, tanpa koreksi
> label.** **Provenansi (dicatat jujur):** metadata PDF (Word "09 Surah
> Tawbah _2__azeem.doc", Author Azeem Ayub, PScript5.dll + GPL Ghostscript
> 9.06, dibuat 2023-06-21) menunjukkan kompilasi ulang, bukan typeset asli;
> tanpa halaman judul sehingga kredit penerjemah tidak tercetak di berkas.
> Bukti konvergen Saleem: (1) baris kaki hak cipta identik dengan Vol. 3
> lokal edisi Saleem untuk QS 8; (2) konvensi "Analysis of Meanings", label
> "Verses (x-y)", dan "(sws)" yang sama; (3) salinan dokumen yang sama di
> Scribd mencantumkan Author Amin Ahsan Islahi dan kalimat Analysis yang sama;
> (4) kolofon Islahi "Lahore, 15 August 1969" menutup berkas (PDF hlm. 110);
> (5) dihos di amin-ahsan-islahi.org sebagai "Tadabbur e Quran Vol.3 [Surah
> Tawbah (09)]". **Catatan pasangan:** pendahuluan QS 9 menyatakan sendiri
> hubungan pasangan QS 8↔QS 9 — "the same as what a text has with its
> explanation or what a premise has with its real objective"; QS 8 seluruhnya
> untuk kaum muslimin, QS 9 terutama untuk musyrik, Ahli Kitab, dan munafik;
> QS 8 mempersiapkan perang, QS 9 memberi ultimatum perang. **Catatan
> penomoran tafsir:** tafsir sendiri 11 bagian (Section 1: 1–28 terverifikasi
> di berkas; II–XI per daftar isi Scribd dari dokumen yang sama); "Section V"
> terdaftar (42–60) sehingga bertumpang tindih dengan Section IV (38–42)
> pada ayat 42 — pengelompokan tafsir saja, bukan cacat rentang Analysis.
> **Catatan basmalah:** QS 9 tanpa basmalah; ar S1 langsung 9:1.
> **Tidak berubah:** model `taubah` (TERVALIDASI) tetap model utama QS 9;
> RING_FOR_SURAH[9] tetap `taubah`. **Terjemahan:** KOSONG — pengisian
> menunggu verifikasi ke cetakan Kemenag 2019 / Saheeh International; jangan
> mengarang. **Penerapan prototipe (lapisan data):** blok RING_MODELS
> (setelah `taubah`) + entri MODEL_NAMES + tombol pemilih `btnTaubahIslahi`
> (§5 laporan Tim A Gelombang 11) agar cacat §9A 142 tidak terulang.
> **Verifikasi pasca-penerapan (wajib):** kunci `taubahIslahi` 1× per objek;
> tiling 26/26 (129 ayat); Arab 26/26 byte-identik Tanzil; `node --check`
> lolos; hero 202 → 203.

## §4. Payload + verifikasi

- Berkas: `hidden_files/payload-gel11-taubahIslahi.txt` (50.481 byte) —
  model `taubahIslahi`, pola payload Gelombang 9 (`anfalIslahi` sebagai
  templat format; source artefak prototipe TIDAK dibaca).
- Isi: `mapStatus: "validatedAttr"`, `pivotIndex: -1`, judul/sumber/modelNote
  trilingual (ID/EN/AR), 26 segmen (`pair`/`lab` S1–S26, `ref` "9:x–y",
  `mirror: -1`), `ar` ayat pertama tiap segmen dari Tanzil,
  `trans: { id:"", en:"", ar:"" }` kosong 26/26 (pengisian terjemahan
  gelombang terpisah).
- Generator (dapat diulang): `hidden_files/gen-payload-gel11-taubahIslahi.py`
  — Arab diambil programatik dari Tanzil; tema/catatan adalah ringkasan lab
  atas Analysis Inggris; `theme.ar`/`note.ar` adalah komposisi lab (pola
  Gelombang 9), bukan kutipan Saleem — dicatat juga di `modelNote`.
- Hasil verifikasi (skrip generator, 2026-12-08):
  | Cek | Hasil |
  |---|---|
  | Ubin 26 segmen kontigu 1–129 vs Tanzil (129 ayat) | **lolos** |
  | Arab 26/26 byte-identik Tanzil (cek ulang dari payload) | **lolos** |
  | `trans` kosong 26/26 | **lolos** |
  | `node --check` berkas JS rakitan (`const RING_MODELS = { … };`) | **lolos** |
  | Kunci `taubahIslahi` 1×; segmen 26×; `mirror:-1` 26× | **lolos** |
  | Basmalah: 0 kemunculan (benar untuk QS 9); ۞ di S22 dipertahankan | **lolos** |

## §5. Rencana tombol pemilih + kunci i18n (anti-§9A 142)

Agar model baru ini tidak mengulang cacat §9A 142 (model masuk data tetapi
tidak dapat dipilih di UI), terapkan **bersama** lapisan data bila butir ini
disetujui:

1. **Kunci model:** `taubahIslahi` — blok RING_MODELS (setelah `taubah`) +
   entri MODEL_NAMES.
2. **Kunci i18n tombol:** `btnTaubahIslahi` — mengikuti konvensi
   `btn<ModelKey>` yang dipakai tombol Islahi lain (`btnNisaIslahi`,
   `btnAnfalIslahi`, `btnNaziatIslahi`).
3. **Label tombol (draf — samakan polanya):** ID "Islahi", EN "Islahi", AR
   "إصلاحي". **Langkah verifikasi wajib saat penerapan:** salin persis pola
   label dari satu tombol Islahi yang sudah live (mis. `btnAnfalIslahi`,
   perbaikan 2026-12-08) sebelum menulis label — jangan mengarang varian
   label baru. Bila pola live berbeda dari draf di atas, pola live yang
   menang dan dicatat di laporan penerapan.
4. **Penempatan:** tombol pemilih QS 9, berdampingan dengan tombol model
   `taubah` yang sudah ada. `RING_FOR_SURAH[9]` tetap `taubah` (model utama
   tidak berubah; tombol baru hanya menambah pilihan).
5. **Verifikasi pasca-penerapan (wajib, di luar cek §4):** tombol muncul di
   UI QS 9; mengkliknya mengaktifkan `taubahIslahi` dan menampilkan 26
   segmen; kunci `btnTaubahIslahi` 1× per objek i18n (ID/EN/AR); audit render
   DOM mengonfirmasi tombol ke-4 QS 9 (atau sesuai hitungan saat itu).

## §6. Dampak angka (bila disetujui)

| Metrik | Sebelum | Sesudah |
|---|---|---|
| Hero (total model) | 202 | **203** |
| Hijau (TERVALIDASI) | 137 | **138** |
| DRAF | 63 | 63 |
| SEBAGIAN | 2 | 2 |
| §9A terakhir | 230 | 231 (nomor diisi koordinator) |

Model `taubah` (TERVALIDASI) tidak berubah; tidak ada model yang dihapus.

## §7. Yang tidak dilakukan, batasan, dan butir terbuka

- **Tidak dilakukan (sesuai brief):** edit prototipe, perubahan status, push
  GitHub, email, Agent37, ILL, portal, main chat.
- **Batasan baca:** tanpa OCR (alat tidak tersedia); seluruh Analysis dibaca
  mata dari render 150 dpi. Risiko salah baca satu angka rentang dimitigasi
  oleh verifikasi ubin programatik: 26 label yang dibaca mengubin 1–129
  tanpa celah — satu angka yang salah baca akan memecah ubin dan ketahuan.
- **Daftar isi tafsir II–XI (Section V (42–60) dkk.)** bersumber dari daftar
  isi Scribd dokumen yang sama, belum dicek visual satu per satu di berkas —
  dicatat sebagai silang sekunder, bukan dasar model. Bila koordinator
  memerlukan, cek visual Section II–XI dapat dilakukan ronde berikut.
- **Terjemahan model tetap kosong** — pengisian gelombang terpisah dengan
  verifikasi ke cetakan Kemenag 2019 / Saheeh International.
- **Label tombol (§5 butir 3)** masih draf — pola live wajib disalin saat
  penerapan.
- **Putusan pengguna yang ditunggu:** (a) terima TERVALIDASI (atribusi)
  dengan caveat provenansi §1.3, atau tahan ke DRAF; (b) persetujuan
  penerapan lapisan data + tombol `btnTaubahIslahi` bersamaan.

## Lampiran — bukti visual (halaman yang dibaca)

- PDF hlm. 1: judul "Sūrah al-Tawbah"; pendahuluan ("This sūrah is the last
  one of chapter 2…"); awal "Analysis of Meanings" (prosa tiga kelompok:
  musyrik → Ahli Kitab → munafik).
- PDF hlm. 2: "Verses (1-4)", "(5-6)", "(7-16)", "(17-22)", "(23-28)".
- PDF hlm. 3: "Verses (29-35)", "(36-37)", "(38-42)", "(43-46)",
  "(47-52)", "(53-57)", "(58-60)", "(61-66)".
- PDF hlm. 4: "Verses (67-70)", "(71-72)", "(73-78)", "(79-84)",
  "(85-96)", "(97-101)", "(102-106)", "(107-110)", "(111-113)",
  "(114-116)", "(117-118)".
- PDF hlm. 5: "Verses (119-122)", "(123-129)"; kalimat penutup Analysis;
  "Section 1: (1-28)" + "Text and Translation" (teks Arab 9:1 dst.).
- PDF hlm. 6, 13: lanjutan tafsir Section 1 (teks Arab + terjemahan
  Inggris berangka catatan kaki).
- PDF hlm. 109–110: akhir tafsir; kolofon "Lahore, 15 August 1969".
- Render sementara di `/tmp/tawbah09/` (pg-001 s.d. pg-012, s2-013,
  end-109, end-110) — bukan deliverable; dapat dihapus.
