# Dossier — QS 2:81–85 (Surah Al-Baqarah)

Prototipe Korpus Al-Baqarah, Lab Korpus Al-Qur'an berbahasa Indonesia.
Disusun 2026-11-30 oleh koordinator dari empat berkas kerja tim (teks &
terjemahan, anotasi kata, perbandingan tafsir, validasi).
Standar: `workspace/goals/qur-an-corpus-lab/standar-korpus.md`.
Status dokumen ini: **DOSSIER DRAF** — seluruh butir DRAF (§7) menunggu
validasi manusia sebelum tampil sebagai rujukan. Draf AI tidak pernah tampil
sebagai data final.



## Ringkasan eksekutif

- **Perikop:** sanggahan atas klaim "neraka tidak akan menyentuh kami
  kecuali beberapa hari saja" (2:80) — "bukan demikian!" (2:81);
  pasangan neraka–surga (2:81–82); lalu perikop dua *mīthāq* Bani
  Israil — perjanjian isi (2:83: tauhid, orang tua, kerabat, yatim,
  miskin, ucapan baik, salat, zakat) dan perjanjian larangan (2:84:
  jangan menumpahkan darah, jangan mengusir) — dan pelanggaran
  keduanya di Madinah (2:85: bunuh-membunuh, usir-mengusir, tetapi
  menebus tawanan; beriman kepada sebagian Kitab dan ingkar kepada
  sebagian yang lain). Batas giliran dossier (2:76–80 | 2:81–85)
  adalah batas kerja, bukan batas perikop — jangan potong tampilan
  di antara 2:80 dan 2:81, atau di antara 2:85 dan 2:86.
- **Token: 116** (2:81 = 13; 2:82 = 10; 2:83 = 29; 2:84 = 15;
  2:85 = 49). QAC = Quran.com API v4 = Tanzil, selisih 0. **2:85
  (49 token) adalah ayat terpanjang kedua sejauh ini** dalam
  dossier Juz 1, setelah 2:61 (59 token). Catatan: halaman
  `wordbyword.jsp` QAC menampilkan ayat tetangga bersama ayat yang
  diminta (mis. `verse=81` memuat 2:80–81) — itu perilaku penyajian,
  bukan kesalahan hitungan; hitungan token QAC terverifikasi lewat
  halaman word-by-word dan 35 halaman morfologi (lihat §9.3).
- **Akar: 57 akar berbeda, 58 lema; 50 TERVALIDASI, 7 DRAF** (warisan
  a-l-h *Allāh*, n-w-s *an-nās*, ṣ-l-w *aṣ-ṣalāh*; baru ṣ-ḥ-b
  *aṣḥāb*, kh-z-y *khizy*, r-d-d *yuraddūna*, y-w-m *yawma*).
  116 token = 73 berkonten + 41 fungsi + 2 nama diri. Dua halaman
  morfologi QAC gagal dimuat karena 429 (2:85:35, 2:85:38); 38 lokus
  berkonten lain dinilai dari saksi verifikasi dossier 2:1–80.
- **Teks Arab terverifikasi programatik dari berkas Tanzil v1.1 asli**
  (SHA-256 identik dengan dossier 2:26–30 s.d. 2:76–80; kolom Arab
  Tanzil §3 5/5 cocok byte-per-byte — dicek ulang koordinator,
  §9.3). Tatweel 1× (2:81, pada *khaṭīʾatuhū*) — deret
  antar-rentang 0/4/1/1/1/0/0/5/0/1/0/**1**. Quran.com
  `text_uthmani` tidak identik dengan Tanzil pada satu pun ayat
  (+22 tatweel) — jangan salin.
- **Mushaf Madinah: 2:81–83 hlm. 12; 2:84–85 hlm. 13** (DRAF sampai
  cek cetak; 2:84 membuka hlm. 13). **Rukuk 10 = 2:72–2:82
  terkonfirmasi tiga saksi independen; rukuk 11 = 2:83–2:86
  terkonfirmasi tiga saksi independen** (Bimas 'ain kecil menutup
  2:82 dan 2:86; Quran.com API `ruku_number`; AlQuranCloud `ruku`).
  Rukuk 11 (4 ayat) adalah rukuk terpendek ketiga sejauh ini.
  **Rub' 1 hizb 2** (dibuka 2:75) berlanjut sampai 2:91.
- **Waqf Tanzil vs Bimas BERBEDA pada 5 dari 5 ayat** (Tanzil total
  6, Bimas total 10). Anomali Bimas 2:85: waqf ۖ diikuti sukun
  ("ْۖ") dan ۚ menempel pada kata berikut ("ۚوَيَوْمَ").
- **Tafsir: ketiga mufasir lengkap untuk kelima ayat — rentang
  pertama yang sepenuhnya seimbang di Juz 1 sejauh ini.** Hamka
  teks langsung (pemindaian Al-Azhar Jilid 1, hlm. 232–238);
  Quraish Shihab teks langsung (pemindaian Al-Mishbah Jilid 1,
  Kelompok V–VI, hlm. 245–254); Kemenag tahlili lengkap, Kemenag
  ringkas lengkap. **Anomali atribusi: teks ringkas Kemenag 2:81–85
  hampir verbatim mengikuti Al-Mishbah** — jangan jadikan keduanya
  kesaksian independen (D-25). Perbedaan faktual: aliansi suku
  Yahudi Madinah 2:85 — Hamka (pemindaian) berbeda dengan Kemenag
  dan Al-Mishbah, kemungkinan salah salin/OCR (D-19).
- **Tiga redaksi Indonesia terbukti beredar:** 2019 (Bimas, baca
  langsung), pra-2019 (AlQuranCloud `id.indonesian`), dan varian B
  (Quran.com resource 33 — redaksi ketiga, BUKAN 2019).
- **Koreksi lintas-dossier:** teks Hamka atas **2:80 ditemukan**
  pada sesi ini (pemindaian yang sama) — Hamka 2:80 bukan kosong;
  D-20 dossier 2:76–80 diperbaiki (D-45).
- **DRAF gabungan: D-01 s.d. D-46** (§7). Qiraat selain Ḥafṣ
  seluruhnya DRAF, tanpa tabel varian (§6). Kumulatif token Juz 1
  s.d. 2:85 = **1.392 token** (1.276 + 116). Angka 1.277 pada
  berkas anotasi 2:76–80 §8 SALAH — diputuskan validasi 2:76–80
  (D-40) dan dikonfirmasi ulang giliran ini.

## §1 — Metadata

| Butir | Isi | Status |
|---|---|---|
| Surah | ke-2, Al-Baqarah (البقرة, "Sapi Betina") | Terverifikasi |
| Klasifikasi | Madaniyah | Terverifikasi |
| Jumlah ayat | 286 | Terverifikasi |
| Juz | Juz 1 (QS 2:81–85; Juz 1 = QS 1:1 s.d. QS 2:141) | Terverifikasi |
| Halaman Mushaf Madinah | 2:81–83 hlm. 12; 2:84–85 hlm. 13 (2:84 membuka hlm. 13) | **DRAF** — Quran.com API `by_page/12` = 2:77–83 dan `by_page/13` = 2:84–91, dikonfirmasi per ayat lewat `by_key` (`page_number` 12 untuk 2:81–83, 13 untuk 2:84–85); AlQuranCloud sepakat (`page` 12 untuk 2:81–83, 13 untuk 2:84–85). Belum diverifikasi ke Mushaf Madinah cetak (D-34) |
| Penomoran | Mushaf Madinah, riwayat Ḥafṣ 'an 'Āṣim; basmalah pembuka surah BUKAN ayat bernomor | Terverifikasi (Tanzil txt-2) |
| Rub' / hizb | Tidak ada tanda rub' ۞ (U+06DE) pada 2:81–85; seluruh rentang dalam rub' ke-1 hizb 2 (dibuka 2:75); rub' ke-2 hizb 2 dibuka di 2:92 | Terverifikasi (berkas Tanzil + AlQuranCloud `hizbQuarter` 5 untuk 2:75–91); status penanda pada cetakan tetap DRAF (D-11) |
| Batas rukuk | Rukuk 10 = 2:72–2:82 (11 ayat); rukuk 11 = 2:83–2:86 (4 ayat) | **Terkonfirmasi tiga saksi independen** (Bimas 'ain kecil U+08D6 menutup 2:82 dan 2:86; Quran.com API `ruku_number` 10 untuk 2:72–82, 11 untuk 2:83–86, 12 mulai 2:87; AlQuranCloud `ruku` sepakat). Hipotesis umum ('ain kecil = akhir rukuk) tetap DRAF sampai cek cetak (D-35) |
| Struktur perikop | 2:81–82 pasangan neraka–surga yang menutup sanggahan atas klaim 2:80 ("neraka hanya beberapa hari"); 2:83–84 dua *mīthāq* (isi, lalu larangan); 2:85 pelanggaran keduanya di Madinah, berlanjut ke 2:86 (membeli dunia dengan akhirat). Batas giliran dossier (2:76–80 \| 2:81–85) adalah batas kerja, bukan batas perikop — jangan potong tampilan di antara 2:80 dan 2:81, atau di antara 2:85 dan 2:86 | Terverifikasi (teks) |

## §2 — Standar edisi yang dipakai (eksplisit)

- **Teks Arab Utsmani:** Tanzil Project, *Tanzil Quran Text (Uthmani,
  Version 1.1)*, CC BY 3.0. Berkas
  `~/workspace/goals/qur-an-corpus-lab/hidden_files/tanzil/quran-uthmani-txt2.txt`
  — SHA-256
  `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`,
  **identik** dengan SHA-256 yang dicatat dossier 2:26–30 s.d. 2:76–80
  serta QuranBench untuk URL unduhan Tanzil yang sama
  (`quranbench.com/colophon`). Jumlah baris 6.266 (6.236 ayat +
  basmalah surah 2–114 menempel pada ayat 1 tiap surah, format txt-2).
  Ayat 2:81–85 dibaca dari berkas (baris `2|81` s.d. `2|85`). Kolom Arab
  Tanzil §3 disisipkan secara programatik dari berkas (bukan diketik ulang),
  lalu dicek ulang secara programatik setelah penulisan (lihat §9.3).
- **Transliterasi & terjemahan Indonesia:** Bimas Islam, Ditjen Bimbingan
  Masyarakat Islam, Kemenag RI — *Al-Qur'an dan Terjemahannya: Edisi
  Penyempurnaan 2019* (LPMQ). Transliterasi mengikuti standar SKB 1987.
  Tanda (a)/(un)/(u)/(n) adalah penanda waqaf Kemenag. **Pembacaan langsung
  laman Bimas** (`bimasislam.kemenag.go.id/al-quran/al-baqarah`, diunduh
  via curl 2026-11-30, 200 OK, 1.081.605 byte; ukuran sama persis dengan
  salinan yang dipakai dossier 2:31–35 s.d. 2:76–80) — kolom Arab Bimas,
  transliterasi, dan terjemahan Indonesia §3 adalah **hasil baca langsung
  Bimas**, bukan rekonstruksi dari sumber turunan; kolom Arab Bimas dan Latin
  dicocokkan ganda lewat ekstraksi teks laman DAN objek JSON terstruktur
  yang tertanam di laman (keduanya cocok kata-per-kata). **Label "Edisi
  Penyempurnaan 2019" tetap tidak tampak eksplisit pada laman yang dibaca**
  (0 kemunculan string "2019", 0 "Penyempurnaan", 0 "LPMQ") — atribusi
  edisi 2019 tetap DRAF (D-05) sampai dicocokkan ke PDF/cetakan resmi
  LPMQ 2019.
- **Terjemahan Inggris:** Saheeh International (ejaan "Saheeh" terverifikasi
  dari AlQuranCloud edisi `en.sahih`, kolom `name` dan `englishName`;
  tahun edisi masih DRAF). Terverifikasi identik kata-per-kata di dua sumber
  independen — AlQuranCloud API `en.sahih` dan Quran.com API resource 20 —
  kecuali perbedaan penyajian kurung/sisipan dan "Allāh"/"zakāh" bermacron
  pada resource 20 (D-05).
- **Terjemahan Indonesia pra-2019:** AlQuranCloud edisi `id.indonesian`
  (diambil langsung 2026-11-30, per ayat) — dipakai sebagai saksi redaksi
  lama, bukan sebagai 2019 (§3.7).
- **Varian B (redaksi ketiga):** Quran.com API resource 33 ("Indonesian
  Islamic Affairs Ministry", `author_name` "Unknown") — redaksi ketiga,
  BUKAN 2019 dan bukan redaksi lama; jangan sebut "2019" (D-05).
- **Morfologi:** Quranic Arabic Corpus Leeds (QAC), halaman word-by-word
  (`corpus.quran.com/wordbyword.jsp?chapter=2&verse=81` s.d. `verse=85` —
  halaman menampilkan ayat tetangga bersama ayat yang diminta, lihat
  §9.3), disilang-cek dengan Quran.com API v4 (`by_key/2:81…85?words=true`).
  **Bayna.co belum terverifikasi** pada rentang ini (404, D-32). Pola URL
  yang benar untuk analisis morfologi per kata adalah
  `wordmorphology.jsp?location=(…)`, bukan `morphology.jsp` (D-40
  dossier 2:56–60 diputuskan).
- **Qiraat:** bacaan acuan Ḥafṣ 'an 'Āṣim; seluruh lapisan qiraat selain
  Ḥafṣ berstatus DRAF; tidak ada tabel varian pada tahap ini (D-10).
- **Asbabun nuzul / urutan turun:** tidak ada klaim tervalidasi dalam
  dossier ini. Tidak ada riwayat berantai dalam ketiga tafsir untuk
  2:81–85; pernyataan umum Hamka dan catatan konteks Kemenag (ringkas)
  hanya DRAF (D-08).

### Catatan encoding (dihitung programatik dari berkas Tanzil)

Dihitung dengan skrip Python langsung dari berkas Tanzil
(baris `2|81` s.d. `2|85`); angka di bawah adalah hitungan codepoint,
bukan perkiraan.

| Tanda | 2:81 | 2:82 | 2:83 | 2:84 | 2:85 | Total |
|---|---|---|---|---|---|---|
| Tatweel U+0640 | 1 | 0 | 0 | 0 | 0 | **1** |
| Dagger alif U+0670 | 5 | 5 | 9 | 2 | 13 | **34** |
| Alif waslah U+0671 | 1 | 3 | 7 | 0 | 8 | **19** |
| Maddah U+0653 | 2 | 1 | 2 | 1 | 4 | **10** |
| Maddah kecil U+06E4 | 0 | 0 | 0 | 0 | 0 | 0 |
| Mīm kecil iqlab U+06E2 | 0 | 0 | 0 | 0 | 0 | 0 |
| Mīm kecil U+06ED | 0 | 0 | 0 | 0 | 0 | 0 |
| Nol kecil U+06DF | 1 | 3 | 3 | 0 | 0 | **7** |
| Ṣilah yā' kecil U+06E6 | 1 | 0 | 0 | 0 | 0 | **1** |
| Ṣilah wāw kecil U+06E5 | 1 | 0 | 0 | 0 | 0 | **1** |
| Hamzah atas U+0654 | 1 | 0 | 0 | 0 | 0 | **1** |
| Hamzah bawah U+0655 | 0 | 0 | 0 | 0 | 0 | 0 |
| Alif maqṣūrah U+0649 | 1 | 0 | 4 | 0 | 4 | **9** |
| Yā' kecil U+06E7 | 0 | 0 | 0 | 0 | 0 | 0 |
| Waqf ۖ U+06D6 | 1 | 1 | 0 | 0 | 1 | **3** |
| Waqf ۗ U+06D7 | 0 | 0 | 0 | 0 | 1 | **1** |
| Waqf ۚ U+06DA | 0 | 0 | 0 | 0 | 2 | **2** |
| Rub' ۞ U+06DE | 0 | 0 | 0 | 0 | 0 | 0 |
| Sajdah | 0 | 0 | 0 | 0 | 0 | 0 |

- **Tatweel 1×** — hanya pada 2:81 (*khaṭīʾatuhū*); deret
  antar-rentang menjadi 0/4/1/1/1/0/0/5/0/**1**; pertama kalinya
  tatweel muncul lagi sesudah 0 pada 2:76–80. Quran.com justru
  menambah 22 tatweel pada rentang ini (T-07) — jangan salin.
- **Dagger alif 34** — lokus: 2:81 *balā, wa-aḥāṭat,
  fa-ulāʾika, aṣḥāb, khālidūn*; 2:82 *aṣ-ṣāliḥāt* (×2 dalam satu
  token), *ulāʾika, aṣḥāb, khālidūn*; 2:83 *mītsāq, Isrāʾīl,
  wa-bi-al-wālidayn, al-qurbā, wa-al-yatāmā* (×2 dalam satu token),
  *wa-al-masākīn, aṣ-ṣalāh, az-zakāh*; 2:84 *mītsāqakum,
  diyārikum*; 2:85 *hāʾulāʾi, diyārihim, taẓāharūn,
  wa-al-ʿudwān, usārā* (×2 dalam satu token), *tufādūhum,
  al-kitāb, dhālika, al-ḥayāh, al-qiyāmah, ilā, bi-ghāfil*.
  2:85 adalah ayat dengan dagger alif terbanyak pada rentang ini (13×).
- **Alif waslah 19** — lokus: 2:81 *an-nār*; 2:82 *wa-alladhīna,
  aṣ-ṣāliḥāt, al-jannah*; 2:83 *Allāh, wa-bi-al-wālidayn,
  al-qurbā, al-yatāmā, al-masākīn, aṣ-ṣalāh, az-zakāh*; 2:85
  *bi-al-iṡmi, wa-al-ʿudwān, al-kitāb, al-ḥayāh, ad-dunyā,
  al-qiyāmah, al-ʿadhāb, Allāh*. **2:84 0×** — satu-satunya ayat
  rentang ini tanpa alif waslah.
- **Maddah U+0653 10×:** 2:81 *khaṭīʾatuhū, fa-ulāʾika*; 2:82
  *ulāʾika*; 2:83 *banī, Isrāʾīl*; 2:84 *dimāʾakum*; 2:85
  *hāʾulāʾi* (×2 dalam satu token), *jazāʾu, ilā*. Maddah kecil
  U+06E4 0× pada Tanzil — tetapi Bimas memakai U+06E4 ×7 pada
  rentang ini (T-02).
- **Mīm kecil iqlab U+06E2 0× dan U+06ED 0×** — tidak ada pada rentang
  ini (setelah 3× U+06E2 pada 2:61–65).
- **Nol kecil U+06DF 7×:** 2:81 *fa-ulāʾika*; 2:82 *āmanū,
  wa-ʿamilū, ulāʾika*; 2:83 *wa-qūlū, wa-aqīmū, wa-ātū* —
  semuanya alif zaidah sesudah wāw jamak (alif fāriqah). 2:84 dan
  2:85 0× (tidak ada wāw jamak ber-alif).
- **Ṣilah yā' kecil U+06E6 1×:** 2:81 *bihī*. **Ṣilah wāw kecil
  U+06E5 1×:** 2:81 *khaṭīʾatuhū* (token yang sama juga membawa
  tatweel, hamzah atas, dan maddah). Bimas menulis kedua lokus ini
  dengan U+0656/U+0657 (T-02).
- **Hamzah atas U+0654 1× dan hamzah bawah U+0655 0×** — hamzah
  atas hanya pada 2:81 *khaṭīʾatuhū* (hamzah di atas tatweel).
- **Alif maqṣūrah U+0649 9×:** 2:81 *balā*; 2:83 *banī, wa-dhī,
  al-qurbā, wa-al-yatāmā*; 2:85 *usārā, khizyun, fī, ilā*.
  2:82 dan 2:84 0×.
- **Yā' kecil U+06E7 0×** — tidak ada pada rentang ini.
- **Tidak ada rub' ۞ dan tidak ada sajdah** pada rentang ini.
- **Quran.com `text_uthmani` vs Tanzil (T-07):** tidak identik
  byte-per-byte pada satu pun ayat (0/5); panjang karakter: 2:81 Tanzil 119 vs
  Quran.com 123; 2:82 107 vs 112; 2:83 300 vs 303; 2:84 145 vs 147;
  2:85 486 vs 494. Selisih seluruhnya berupa sisipan tatweel
  Quran.com: 2:81 +4 (*wa-aḥāṭat, fa-ulāʾika, aṣḥāb, khālidūn* —
  Tanzil sendiri sudah punya 1 tatweel pada *khaṭīʾatuhū* sehingga
  Quran.com total 5); 2:82 +5 (*aṣ-ṣāliḥāt* ×2, *ulāʾika, aṣḥāb,
  khālidūn*); 2:83 +3 (*mītsāq, wa-al-yatāmā, wa-al-masākīn*);
  2:84 +2 (*mītsāqakum, diyārikum*); 2:85 +8 (*hāʾulāʾi,
  diyārihim, taẓāharūn, usārā, tufādūhum, al-kitāb, al-qiyāmah,
  bi-ghāfil*). Total +22 tatweel. Jangan salin tatweel Quran.com
  ke kolom Arab; kolom Arab otoritatif tetap Tanzil.

## §3 — Teks per ayat

Kolom Arab (Tanzil) adalah teks otoritatif berkas ini. Kolom Arab (Bimas)
ditampilkan berdampingan sebagai saksi ortografi kedua — **bukan teks
Utsmani Tanzil, tidak boleh disalin ke kolom Arab** (T-02, pemetaan D-02).
Transliterasi adalah bacaan langsung Bimas (SKB 1987, tetap DRAF sampai
cetakan — T-03, pemetaan D-04). Terjemahan Indonesia adalah bacaan langsung
Bimas (atribusi 2019 DRAF — T-01). Sisipan dalam kurung pada terjemahan 2019
adalah **tafsir/penjelas, bukan terjemahan harfiah**.

### §3.1 — QS 2:81

- **Arab (Tanzil Utsmani v1.1):** بَلَىٰ مَن كَسَبَ سَيِّئَةً وَأَحَٰطَتْ بِهِۦ خَطِيٓـَٔتُهُۥ فَأُو۟لَٰٓئِكَ أَصْحَٰبُ ٱلنَّارِ ۖ هُمْ فِيهَا خَٰلِدُونَ
- **Arab (Bimas, baca langsung):** بَلٰى مَنْ كَسَبَ سَيِّئَةً وَّاَحَاطَتْ بِهٖ خَطِيْۤـَٔتُهٗ فَاُولٰۤىِٕكَ اَصْحٰبُ النَّارِ ۚ هُمْ فِيْهَا خٰلِدُوْنَ
- **Transliterasi (Bimas, SKB 1987):** Balā man kasaba sayyi'ataw wa aḥāṭat bihī khaṭī'atuhū fa ulā'ika aṣḥābun-nār(i), hum fīhā khālidūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Bukan demikian! Siapa yang berbuat keburukan dan dosanya telah menenggelamkannya, mereka itulah penghuni neraka. Mereka kekal di dalamnya.
- **Terjemahan Inggris (Saheeh International):** Yes, whoever earns evil and his sin has encompassed him - those are the companions of the Fire; they will abide therein eternally.
- **Waqf (Tanzil):** ۖ ×1 (sesudah *an-nār*). Bimas: ۚ ×1 pada posisi
  yang sama (menormalkan ۖ menjadi ۚ) (T-08).
- **Catatan:** pembuka *balā* ("bukan demikian!") adalah sanggahan
  langsung atas klaim 2:80 — jangan tampilkan 2:81 terputus dari 2:80.
  Ayat ini memuat satu-satunya tatweel rentang ini (pada
  *khaṭīʾatuhū*), dan token *khaṭīʾatuhū* itu sekaligus membawa
  ṣilah wāw kecil U+06E5, hamzah atas U+0654, dan maddah U+0653 —
  token paling padat tanda dalam rentang ini; *bihī* membawa ṣilah
  yā' kecil U+06E6. Bimas menulis kedua lokus ṣilah itu dengan
  U+0656/U+0657 (bukan U+06E6/U+06E5 Tanzil — pola yang sama seperti
  dossier 2:51–55) dan memakai maddah kecil U+06E4 ×2
  (*khaṭīʾatuhū*, *fa-ulāʾika*) yang tidak ada di Tanzil (T-02).
  Tidak ada sisipan kurung pada terjemahan 2019 ayat ini. Bandingkan
  2:275 dan 2:39 (§3.6): ekor *ulāʾika aṣḥāb an-nār hum fīhā
  khālidūn* identik, dengan pembuka yang berbeda.

### §3.2 — QS 2:82

- **Arab (Tanzil Utsmani v1.1):** وَٱلَّذِينَ ءَامَنُوا۟ وَعَمِلُوا۟ ٱلصَّٰلِحَٰتِ أُو۟لَٰٓئِكَ أَصْحَٰبُ ٱلْجَنَّةِ ۖ هُمْ فِيهَا خَٰلِدُونَ
- **Arab (Bimas, baca langsung):** وَالَّذِيْنَ اٰمَنُوْا وَعَمِلُوا الصّٰلِحٰتِ اُولٰۤىِٕكَ اَصْحٰبُ الْجَنَّةِ ۚ هُمْ فِيْهَا خٰلِدُوْنَ ࣖ
- **Transliterasi (Bimas, SKB 1987):** Wal-lażīna āmanū wa ‘amiluṣ-ṣāliḥāti ulā'ika aṣḥābul-jannah(ti), hum fīhā khālidūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Adapun orang-orang yang beriman dan beramal saleh, mereka itulah penghuni surga. Mereka kekal di dalamnya.
- **Terjemahan Inggris (Saheeh International):** But they who believe and do righteous deeds - those are the companions of Paradise; they will abide therein eternally.
- **Waqf (Tanzil):** ۖ ×1 (sesudah *al-jannah*). Bimas: ۚ ×1 pada
  posisi yang sama (menormalkan ۖ menjadi ۚ), **plus 'ain kecil
  U+08D6 di akhir ayat** — penanda penutup rukuk 10 (T-05).
- **Catatan:** pasangan 2:81 (neraka) vs 2:82 (surga) dengan struktur
  paralel: *fa-ulāʾika aṣḥāb an-nār hum fīhā khālidūn* vs
  *ulāʾika aṣḥāb al-jannah hum fīhā khālidūn* — bedanya hanya *fa-*
  dan *an-nār*/*al-jannah*; tim tafsir wajib menulis pasangan ini
  sebagai satu kesatuan. Ayat terpendek rentang ini (10 token).
  Nol kecil U+06DF ×3 (*āmanū, wa-ʿamilū, ulāʾika* — semuanya alif
  fāriqah sesudah wāw jamak). Tidak ada sisipan kurung pada
  terjemahan 2019 ayat ini. Bandingkan 2:25 (§3.6): pembuka 3 token
  identik *āmanū wa-ʿamilū aṣ-ṣāliḥāt* dan penutup yang sama
  *wa-hum fīhā khālidūn*, tetapi 2:25 melanjutkan *anna lahum
  jannātin tajrī min taḥtihā al-anhār* (balasan berupa surga yang
  mengalir sungai), sedangkan 2:82 *ulāʾika aṣḥāb al-jannah*.

### §3.3 — QS 2:83

- **Arab (Tanzil Utsmani v1.1):** وَإِذْ أَخَذْنَا مِيثَٰقَ بَنِىٓ إِسْرَٰٓءِيلَ لَا تَعْبُدُونَ إِلَّا ٱللَّهَ وَبِٱلْوَٰلِدَيْنِ إِحْسَانًا وَذِى ٱلْقُرْبَىٰ وَٱلْيَتَٰمَىٰ وَٱلْمَسَٰكِينِ وَقُولُوا۟ لِلنَّاسِ حُسْنًا وَأَقِيمُوا۟ ٱلصَّلَوٰةَ وَءَاتُوا۟ ٱلزَّكَوٰةَ ثُمَّ تَوَلَّيْتُمْ إِلَّا قَلِيلًا مِّنكُمْ وَأَنتُم مُّعْرِضُونَ
- **Arab (Bimas, baca langsung):** وَاِذْ اَخَذْنَا مِيْثَاقَ بَنِيْٓ اِسْرَاۤءِيْلَ لَا تَعْبُدُوْنَ اِلَّا اللّٰهَ وَبِالْوَالِدَيْنِ اِحْسَانًا وَّذِى الْقُرْبٰى وَالْيَتٰمٰى وَالْمَسٰكِيْنِ وَقُوْلُوْا لِلنَّاسِ حُسْنًا وَّاَقِيْمُوا الصَّلٰوةَ وَاٰتُوا الزَّكٰوةَۗ  ثُمَّ تَوَلَّيْتُمْ اِلَّا قَلِيْلًا مِّنْكُمْ وَاَنْتُمْ مُّعْرِضُوْنَ
- **Transliterasi (Bimas, SKB 1987):** Wa iż akhażnā mīṡāqa banī isrā'īla lā ta‘budūna illallāha wa bil-wālidaini iḥsānaw wa żil-qurbā wal-yatāmā wal-masākīni wa qūlū lin-nāsi ḥusnaw wa aqīmuṣ-ṣalāta wa ātuz-zakāh(ta), ṡumma tawallaitum illā qalīlam minkum wa antum mu‘riḍūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** (Ingatlah) ketika Kami mengambil perjanjian dari Bani Israil, “Janganlah kamu menyembah selain Allah, dan berbuatbaiklah kepada kedua orang tua, kerabat, anak-anak yatim, dan orang-orang miskin. Selain itu, bertutur katalah yang baik kepada manusia, laksanakanlah salat, dan tunaikanlah zakat.” Akan tetapi, kamu berpaling (mengingkarinya), kecuali sebagian kecil darimu, dan kamu (masih menjadi) pembangkang.
- **Terjemahan Inggris (Saheeh International):** And [recall] when We took the covenant from the Children of Israel, [enjoining upon them], "Do not worship except Allah; and to parents do good and to relatives, orphans, and the needy. And speak to people good [words] and establish prayer and give zakah." Then you turned away, except a few of you, and you were refusing.
- **Waqf:** Tanzil **tidak ada** waqf pada ayat ini. Bimas: ۗ ×1
  sesudah *az-zakāh* (menempel pada token, diikuti dua spasi sebelum
  *ṡumma*) (T-08).
- **Catatan:** ayat pembuka rukuk 11 dan pembuka perikop mitsaq
  (2:83–85, berlanjut ke 2:86) — 29 token, terpanjang kedua rentang
  ini. Sisipan kurung 2019: "(mengingkarinya)", "(masih menjadi)".
  **"berbuatbaiklah" pada 2019 tertulis tanpa spasi** — kemungkinan
  salah ketik laman Bimas; resource 33 menulis "berbuat baiklah"
  (T-15, perlu cek cetakan, jangan normalisasi diam-diam).
  Transliterasi Bimas menulis tanwin + wāw sebagai "aw" (*iḥsānaw*,
  *ḥusnaw*) dan *żil-qurbā* (ż untuk ذ). Bimas menulis *mītsāq*
  tanpa dagger alif (مِيْثَاقَ) dan memakai maddah kecil U+06E4
  pada *Isrāʾīl* (T-02). Bandingkan 5:70 dan 2:43/2:110 (§3.6).

### §3.4 — QS 2:84

- **Arab (Tanzil Utsmani v1.1):** وَإِذْ أَخَذْنَا مِيثَٰقَكُمْ لَا تَسْفِكُونَ دِمَآءَكُمْ وَلَا تُخْرِجُونَ أَنفُسَكُم مِّن دِيَٰرِكُمْ ثُمَّ أَقْرَرْتُمْ وَأَنتُمْ تَشْهَدُونَ
- **Arab (Bimas, baca langsung):** وَاِذْ اَخَذْنَا مِيْثَاقَكُمْ لَا تَسْفِكُوْنَ دِمَاۤءَكُمْ وَلَا تُخْرِجُوْنَ اَنْفُسَكُمْ مِّنْ دِيَارِكُمْ ۖ ثُمَّ اَقْرَرْتُمْ وَاَنْتُمْ تَشْهَدُوْنَ
- **Transliterasi (Bimas, SKB 1987):** Wa iż akhażnā mīṡāqakum lā tasfikūna dimā'akum wa lā tukhrijūna anfusakum min diyārikum ṡumma aqrartum wa antum tasyhadūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** (Ingatlah) ketika Kami mengambil perjanjianmu (agar) kamu tidak menumpahkan darahmu (membunuh orang) dan mengusir dirimu (saudara sebangsamu) dari kampung halamanmu. Kemudian, kamu berikrar dan bersaksi.
- **Terjemahan Inggris (Saheeh International):** And [recall] when We took your covenant, [saying], "Do not shed each other's blood or evict one another from your homes." Then you acknowledged [this] while you were witnessing.
- **Waqf:** Tanzil **tidak ada** waqf pada ayat ini. Bimas: ۖ ×1
  sesudah *diyārikum* (berdiri sendiri) (T-08).
- **Catatan:** pembuka identik 3 token dengan 2:63 dan 2:93
  (*wa-idh akhadhnā mītsāqakum*, §3.6) — ketiganya membuka adegan
  pengambilan mitsaq yang berbeda isinya; jangan samakan. Sisipan
  kurung 2019: "(agar)", "(membunuh orang)", "(saudara sebangsamu)".
  Bimas memakai maddah kecil U+06E4 pada *dimāʾakum* dan menulis
  *mītsāqakum* tanpa dagger alif (T-02). **Ayat ini membuka halaman
  13 Mushaf Madinah** (T-04). Tidak ada alif waslah U+0671 pada ayat
  ini — satu-satunya ayat rentang ini dengan 0 alif waslah.

### §3.5 — QS 2:85

- **Arab (Tanzil Utsmani v1.1):** ثُمَّ أَنتُمْ هَٰٓؤُلَآءِ تَقْتُلُونَ أَنفُسَكُمْ وَتُخْرِجُونَ فَرِيقًا مِّنكُم مِّن دِيَٰرِهِمْ تَظَٰهَرُونَ عَلَيْهِم بِٱلْإِثْمِ وَٱلْعُدْوَٰنِ وَإِن يَأْتُوكُمْ أُسَٰرَىٰ تُفَٰدُوهُمْ وَهُوَ مُحَرَّمٌ عَلَيْكُمْ إِخْرَاجُهُمْ ۚ أَفَتُؤْمِنُونَ بِبَعْضِ ٱلْكِتَٰبِ وَتَكْفُرُونَ بِبَعْضٍ ۚ فَمَا جَزَآءُ مَن يَفْعَلُ ذَٰلِكَ مِنكُمْ إِلَّا خِزْىٌ فِى ٱلْحَيَوٰةِ ٱلدُّنْيَا ۖ وَيَوْمَ ٱلْقِيَٰمَةِ يُرَدُّونَ إِلَىٰٓ أَشَدِّ ٱلْعَذَابِ ۗ وَمَا ٱللَّهُ بِغَٰفِلٍ عَمَّا تَعْمَلُونَ
- **Arab (Bimas, baca langsung):** ثُمَّ اَنْتُمْ هٰٓؤُلَاۤءِ تَقْتُلُوْنَ اَنْفُسَكُمْ وَتُخْرِجُوْنَ فَرِيْقًا مِّنْكُمْ مِّنْ دِيَارِهِمْۖ تَظٰهَرُوْنَ عَلَيْهِمْ بِالْاِثْمِ وَالْعُدْوَانِۗ وَاِنْ يَّأْتُوْكُمْ اُسٰرٰى تُفٰدُوْهُمْ وَهُوَ مُحَرَّمٌ عَلَيْكُمْ اِخْرَاجُهُمْ ۗ اَفَتُؤْمِنُوْنَ بِبَعْضِ الْكِتٰبِ وَتَكْفُرُوْنَ بِبَعْضٍۚ  فَمَا جَزَاۤءُ مَنْ يَّفْعَلُ ذٰلِكَ مِنْكُمْ اِلَّا خِزْيٌ فِى الْحَيٰوةِ الدُّنْيَا ۚوَيَوْمَ الْقِيٰمَةِ يُرَدُّوْنَ اِلٰٓى  اَشَدِّ الْعَذَابِۗ وَمَا اللّٰهُ بِغَافِلٍ عَمَّا تَعْمَلُوْنَ
- **Transliterasi (Bimas, SKB 1987):** Ṡumma antum hā'ulā'i taqtulūna anfusakum wa tukhrijūna farīqam minkum min diyārihim taẓāharūna ‘alaihim bil-iṡmi wal-‘udwān(i), wa iy ya'tūkum usārā tufādūhum wa huwa muḥarramun ‘alaikum ikhrājuhum, afa tu'minūna biba‘ḍil-kitābi wa takfurūna bi ba‘ḍ(in), famā jazā'u may yaf‘alu żālika minkum illā khizyun fil-ḥayātid-dun-yā, wa yaumal-qiyāmati yuraddūna ilā asyaddil-‘ażāb(i), wa mallāhu bigāfilin ‘ammā ta‘malūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Kemudian, kamu (Bani Israil) membunuh dirimu (sesamamu) dan mengusir segolongan darimu dari kampung halamannya. Kamu saling membantu (menghadapi) mereka dalam kejahatan dan permusuhan. Jika mereka datang kepadamu sebagai tawanan, kamu tebus mereka, padahal kamu dilarang mengusir mereka. Apakah kamu beriman pada sebagian Kitab (Taurat) dan ingkar pada sebagian (yang lain)? Maka, tidak ada balasan (yang pantas) bagi orang yang berbuat demikian di antaramu, selain kenistaan dalam kehidupan dunia dan pada hari Kiamat mereka dikembalikan pada azab yang paling berat. Allah tidak lengah terhadap apa yang kamu kerjakan.
- **Terjemahan Inggris (Saheeh International):** Then, you are those [same ones who are] killing one another and evicting a party of your people from their homes, cooperating against them in sin and aggression. And if they come to you as captives, you ransom them, although their eviction was forbidden to you. So do you believe in part of the Scripture and disbelieve in part? Then what is the recompense for those who do that among you except disgrace in worldly life; and on the Day of Resurrection they will be sent back to the severest of punishment. And Allah is not unaware of what you do.
- **Waqf (Tanzil):** ۚ ×2 (sesudah *ikhrājuhum*, sesudah
  *bi-baʿḍin*), ۖ ×1 (sesudah *ad-dunyā*), ۗ ×1 (sesudah
  *al-ʿadhāb*) = 4. Bimas: ۖ ×1 (sesudah *diyārihim*, menempel
  pada token **dan diikuti sukun — "ْۖ"**), ۗ ×3 (sesudah
  *al-ʿudwān* menempel, sesudah *ikhrājuhum* berdiri sendiri,
  sesudah *al-ʿadhāb* menempel), ۚ ×2 (sesudah *bi-baʿḍin*
  menempel, sesudah *ad-dunyā* menempel pada kata berikutnya
  "ۚوَيَوْمَ") = 6 (T-08).
- **Catatan:** ayat terpanjang rentang ini (49 token) dan terpanjang
  kedua sejauh ini dalam dossier Juz 1 (setelah 2:61, 59 token).
  Sisipan kurung 2019: "(Bani Israil)", "(sesamamu)",
  "(menghadapi)", "(Taurat)", "(yang lain)", "(yang pantas)".
  Transliterasi Bimas memuat beberapa artefak/konvensi laman (T-03):
  "wa iy ya'tūkum" (*in* ditulis "iy"), "afa tu'minūna"
  (*a-fa-tuʾminūna* ditulis "afa"), "bi ba‘ḍ(in)" (spasi) vs
  "biba‘ḍil-kitābi" (rapat), "fil-ḥayātid-dun-yā" ("dun-yā"
  dipenggal), "wa mallāhu bigāfilin" (*mā Allāhu* ditulis
  "mallāhu"). Bimas memakai maddah kecil U+06E4 ×2 (*hāʾulāʾi*,
  *jazāʾu*) dan menulis spasi ganda sesudah *bi-baʿḍin* dan
  sesudah *ilā* (T-02). Ayat ini menutup perikop mitsaq; lanjutannya
  2:86 (*ulāʾika alladhīna ishtarawu al-ḥayāh ad-dunyā bil-ākhirah*)
  adalah vonis atas perilaku 2:85 — jangan potong 2:85 dari 2:86.
  Bandingkan 2:74/2:140/2:149/3:99 (§3.6): penutup *wa-mā Allāhu
  bi-ghāfilin ʿammā taʿmalūn* identik 5 token.

### §3.6 — Paralelisme lintas-surah (sudah diperiksa kata-per-kata dari berkas Tanzil)

- **2:81 vs 2:275.** Ekor **identik 6 token, 56 karakter**:
  *فَأُو۟لَٰٓئِكَ أَصْحَٰبُ ٱلنَّارِ هُمْ فِيهَا خَٰلِدُونَ*
  (*fa-ulāʾika aṣḥāb an-nār hum fīhā khālidūn*). Konteks berbeda:
  2:81 penutup sanggahan atas klaim "neraka beberapa hari" (dosa
  yang menenggelamkan pelakunya) vs 2:275 penutup ayat riba (*wa-man
  ʿāda* — siapa yang kembali mengambil riba). Tanda waqf di tengah
  rangkaian berbeda: 2:81 ۖ sesudah *an-nār*, 2:275 ۖ sesudah
  *an-nār* juga — sama; tetapi 2:275 didahului *wa-man ʿāda*,
  2:81 didahului *wa-aḥāṭat bihī khaṭīʾatuhū*.
- **2:81 vs 2:39 (dan 8 ayat lain).** Rangkaian **identik 5 token,
  41 karakter**: *أَصْحَٰبُ ٱلنَّارِ هُمْ فِيهَا خَٰلِدُونَ*
  (*aṣḥāb an-nār hum fīhā khālidūn*) — muncul **10×** dalam
  Al-Qur'an: 2:39, 2:81, 2:217, 2:257, 2:275, 3:116, 7:36, 10:27,
  13:5, 58:17. Pembuka 2:39 berbeda: *wa-alladhīna kafarū
  wa-kadhdhabū bi-āyātinā* (orang-orang yang kufur dan mendustakan
  ayat-ayat Kami) vs 2:81 *balā man kasaba sayyiʾatan wa-aḥāṭat
  bihī khaṭīʾatuhū* (siapa yang berbuat keburukan dan dosanya
  menenggelamkannya). Jangan jadikan 2:39 sebagai "tafsir" 2:81
  tanpa label perbandingan (T-13, pemetaan D-21).
- **2:81 — frasa unik.** *Balā man kasaba* (1×), *man kasaba
  sayyiʾatan* (1×), *wa-aḥāṭat bihī khaṭīʾatuhū* (1×) — hanya
  muncul di 2:81. Kata *balā* sendiri muncul 18× dalam Al-Qur'an;
  pola pembuka dua token *balā man* juga muncul di 2:112 (*balā
  man aslama wajhahu lillāh* — "bukan demikian! siapa yang
  menyerahkan wajahnya kepada Allah") — paralel struktur sanggahan,
  isi berlawanan (2:81 ancaman, 2:112 janji).
- **2:82 vs 7:42, 10:26, 11:23.** Ekor **identik 6 token, 56 karakter**:
  *أُو۟لَٰٓئِكَ أَصْحَٰبُ ٱلْجَنَّةِ هُمْ فِيهَا خَٰلِدُونَ*
  (*ulāʾika aṣḥāb al-jannah hum fīhā khālidūn*). Rangkaian
  *aṣḥāb al-jannah hum fīhā khālidūn* (5 token) muncul **4×**:
  2:82, 7:42, 10:26, 11:23.
- **2:82 vs 2:25 (paralel dalam surah).** Pembuka **identik 3 token**:
  *ءَامَنُوا۟ وَعَمِلُوا۟ ٱلصَّٰلِحَٰتِ*
  (*āmanū wa-ʿamilū aṣ-ṣāliḥāt*) — frasa ini muncul **50×** dalam
  Al-Qur'an; dengan *wa-alladhīna* di depannya 11× (2:82, 4:57,
  4:122, 7:42, 29:7, 29:9, 29:58, 35:7, 40:58, 42:22, 47:2).
  Kedua ayat juga ditutup *wa-hum fīhā khālidūn*. Bedanya: 2:25
  melanjutkan *anna lahum jannātin tajrī min taḥtihā al-anhār*
  (balasan berupa surga yang mengalir sungai-sungai) sedangkan 2:82
  *ulāʾika aṣḥāb al-jannah* (mereka itulah penghuni surga).
- **2:83 vs 5:70.** Rangkaian **identik 4 token, 39 karakter**:
  *أَخَذْنَا مِيثَٰقَ بَنِىٓ إِسْرَٰٓءِيلَ*
  (*akhadhnā mītsāqa Banī Isrāʾīl*). Pembuka berbeda: 2:83
  *wa-idh* (dan ketika — awal kisah perjanjian) vs 5:70 *la-qad*
  (sungguh — penegasan). Penutup 5:70: *wa-arsalnā ilayhim rusulan*
  (dan Kami utus kepada mereka rasul-rasul). Rangkaian 3 token
  *mītsāqa Banī Isrāʾīl* juga muncul di 5:12 (*wa-la-qad akhadha
  Allāhu mītsāqa Banī Isrāʾīl*). Frasa *wa-idh akhadhnā mītsāqa*
  (tanpa *Banī Isrāʾīl*) hanya muncul di 2:83 — 1×.
- **2:83 vs 2:43, 2:110, 4:77, 24:56, 73:20.** Rangkaian **identik
  4 token, 47 karakter**: *وَأَقِيمُوا۟ ٱلصَّلَوٰةَ وَءَاتُوا۟ ٱلزَّكَوٰةَ*
  (*wa-aqīmū aṣ-ṣalāh wa-ātū az-zakāh*) — muncul **6×**. Rangkaian
  3 token *al-qurbā wa-al-yatāmā wa-al-masākīn* juga muncul di 4:36,
  8:41, 59:7. Frasa *wa-qūlū li-an-nāsi ḥusnan* (1×), *lā taʿbudūna
  illā Allāh* (1×), dan *ṡumma tawallaytum illā qalīlan minkum*
  (1×) hanya muncul di 2:83.
- **2:84 vs 2:63, 2:93.** Pembuka **identik 3 token, 29 karakter**:
  *وَإِذْ أَخَذْنَا مِيثَٰقَكُمْ* (*wa-idh akhadhnā mītsāqakum*) —
  muncul **3×** (2:63, 2:84, 2:93), ketiganya membuka adegan
  pengambilan mitsaq dengan isi yang berbeda: 2:63 dan 2:93
  dilanjutkan *wa-rafaʿnā fawqakum aṭ-ṭūr* (dan Kami angkat
  gunung Ṭūr di atasmu), sedangkan 2:84 dilanjutkan larangan
  menumpahkan darah dan mengusir. Frasa *lā tasfikūna dimāʾakum*
  (1×), *wa-lā tukhrijūna anfusakum min diyārikum* (1×), dan
  *ṡumma aqrartum wa-antum tasyhadūn* (1×) hanya muncul di 2:84.
- **2:85 vs 2:74, 2:140, 2:149, 3:99.** Penutup **identik 5 token,
  42 karakter**: *وَمَا ٱللَّهُ بِغَٰفِلٍ عَمَّا تَعْمَلُونَ*
  (*wa-mā Allāhu bi-ghāfilin ʿammā taʿmalūn*) — muncul **5×**
  (2:74, 2:85, 2:140, 2:149, 3:99). Perhatian: 2:144 memakai
  rangkaian 4 token yang sama tetapi ditutup *yaʿmalūn* (orang
  ketiga — "apa yang mereka kerjakan") bukan *taʿmalūn* (orang
  kedua — "apa yang kamu kerjakan"); jangan samakan. Rangkaian
  4 token *fī al-ḥayāh ad-dunyā wa-yawma* juga muncul di 40:51.
  *Bi-al-iṡmi wa-al-ʿudwān* muncul 3× (2:85, 58:8, 58:9).
- **2:85 — frasa unik (masing-masing 1×).** *Ṡumma antum hāʾulāʾi*,
  *wa-tukhrijūna farīqan minkum*, *min diyārihim*, *tufādūhum*,
  *usārā*, *wa-huwa muḥarramun ʿalaykum ikhrājuhum*,
  *a-fa-tuʾminūna bi-baʿḍ al-kitāb*, *wa-takfurūna bi-baʿḍ*,
  *fa-mā jazāʾu man yafʿalu dhālika*, *illā khizyun*,
  *khizyun fī al-ḥayāh ad-dunyā*, *yuraddūna ilā asyadd
  al-ʿadhāb*, *asyadd al-ʿadhāb* — semuanya hanya muncul di 2:85
  (T-14).
- **Yang dicek dan TIDAK paralel.** *Mītsāqa Banī Isrāʾīl* tidak
  muncul di 2:40 (*yā Banī Isrāʾīla udhkurū niʿmatiya* — seruan,
  bukan pengambilan mitsaq). 2:85 vs 2:86 tidak berbagi rangkaian
  ≥3 token — 2:86 (*ulāʾika alladhīna ishtarawu al-ḥayāh ad-dunyā
  bil-ākhirah*) adalah vonis lanjutan, bukan pengulangan.

### §3.7 — Perbedaan redaksi terjemahan Indonesia antar sumber

Tiga redaksi terbukti beredar untuk rentang ini (T-11, pemetaan D-05/D-36).
**Redaksi lama (pra-2019)** — AlQuranCloud `id.indonesian`, diambil langsung
2026-11-30 (per ayat):

- 2:81: "(Bukan demikian), yang benar: barangsiapa berbuat dosa dan ia telah diliputi oleh dosanya, mereka itulah penghuni neraka, mereka kekal di dalamnya."
- 2:82: "Dan orang-orang yang beriman serta beramal saleh, mereka itu penghuni surga; mereka kekal di dalamnya."
- 2:83: "Dan (ingatlah), ketika Kami mengambil janji dari Bani Israil (yaitu): Janganlah kamu menyembah selain Allah, dan berbuat kebaikanlah kepada ibu bapa, kaum kerabat, anak-anak yatim, dan orang-orang miskin, serta ucapkanlah kata-kata yang baik kepada manusia, dirikanlah shalat dan tunaikanlah zakat. Kemudian kamu tidak memenuhi janji itu, kecuali sebahagian kecil daripada kamu, dan kamu selalu berpaling."
- 2:84: "Dan (ingatlah), ketika Kami mengambil janji dari kamu (yaitu): kamu tidak akan menumpahkan darahmu (membunuh orang), dan kamu tidak akan mengusir dirimu (saudaramu sebangsa) dari kampung halamanmu, kemudian kamu berikrar (akan memenuhinya) sedang kamu mempersaksikannya."
- 2:85: "Kemudian kamu (Bani Israil) membunuh dirimu (saudaramu sebangsa) dan mengusir segolongan daripada kamu dari kampung halamannya, kamu bantu membantu terhadap mereka dengan membuat dosa dan permusuhan; tetapi jika mereka datang kepadamu sebagai tawanan, kamu tebus mereka, padahal mengusir mereka itu (juga) terlarang bagimu. Apakah kamu beriman kepada sebahagian Al Kitab (Taurat) dan ingkar terhadap sebahagian yang lain? Tiadalah balasan bagi orang yang berbuat demikian daripadamu, melainkan kenistaan dalam kehidupan dunia, dan pada hari kiamat mereka dikembalikan kepada siksa yang sangat berat. Allah tidak lengah dari apa yang kamu perbuat."

**Redaksi 2019** (Bimas baca langsung, §3.1–§3.5) berbeda dari redaksi lama
pada kelima ayat, antara lain: "(Bukan demikian), yang benar:
barangsiapa berbuat dosa dan ia telah diliputi oleh dosanya" →
"Bukan demikian! Siapa yang berbuat keburukan dan dosanya telah
menenggelamkannya" (2:81); "Dan orang-orang yang beriman serta
beramal saleh, mereka itu penghuni surga; mereka kekal di dalamnya"
→ "Adapun orang-orang yang beriman dan beramal saleh, mereka itulah
penghuni surga. Mereka kekal di dalamnya." (2:82); "ketika Kami
mengambil janji dari Bani Israil (yaitu)" → "ketika Kami mengambil
perjanjian dari Bani Israil"; "berbuat kebaikanlah kepada ibu bapa"
→ "berbuatbaiklah kepada kedua orang tua"; "ucapkanlah kata-kata
yang baik kepada manusia, dirikanlah shalat dan tunaikanlah zakat"
→ "bertutur katalah yang baik kepada manusia, laksanakanlah salat,
dan tunaikanlah zakat"; "Kemudian kamu tidak memenuhi janji itu,
kecuali sebahagian kecil daripada kamu, dan kamu selalu berpaling"
→ "Akan tetapi, kamu berpaling (mengingkarinya), kecuali sebagian
kecil darimu, dan kamu (masih menjadi) pembangkang" (2:83); "ketika
Kami mengambil janji dari kamu (yaitu): kamu tidak akan menumpahkan
darahmu (membunuh orang), dan kamu tidak akan mengusir dirimu
(saudaramu sebangsa) dari kampung halamanmu, kemudian kamu berikrar
(akan memenuhinya) sedang kamu mempersaksikannya" → "(Ingatlah)
ketika Kami mengambil perjanjianmu (agar) kamu tidak menumpahkan
darahmu (membunuh orang) dan mengusir dirimu (saudara sebangsamu)
dari kampung halamanmu. Kemudian, kamu berikrar dan bersaksi."
(2:84); "kamu bantu membantu terhadap mereka dengan membuat dosa dan
permusuhan; tetapi jika mereka datang kepadamu sebagai tawanan" →
"Kamu saling membantu (menghadapi) mereka dalam kejahatan dan
permusuhan. Jika mereka datang kepadamu sebagai tawanan"; "Tiadalah
balasan bagi orang yang berbuat demikian daripadamu, melainkan
kenistaan dalam kehidupan dunia, dan pada hari kiamat mereka
dikembalikan kepada siksa yang sangat berat. Allah tidak lengah dari
apa yang kamu perbuat" → "Maka, tidak ada balasan (yang pantas) bagi
orang yang berbuat demikian di antaramu, selain kenistaan dalam
kehidupan dunia dan pada hari Kiamat mereka dikembalikan pada azab
yang paling berat. Allah tidak lengah terhadap apa yang kamu
kerjakan." (2:85). Ejaan lama yang hilang pada 2019: "barangsiapa",
"shalat", "sebahagian", "daripada", "Al Kitab", "Tiadalah",
"ibu bapa".

**Varian B — Quran.com API resource 33 (redaksi ketiga, BUKAN 2019 dan
bukan redaksi lama; jangan sebut "2019")** — berbeda dari 2019 pada
kelima ayat; pola sistematisnya (pembuka "Dan", "janji" vs "perjanjian",
"mengerjakan kebajikan" vs "beramal saleh", "kepada" vs "pada",
"di antara" vs "di antara"+"mu") berlaku sebagai alat uji: redaksi yang
memakai pola itu bukan 2019:

- 2:81 — 2019: "Bukan demikian! Siapa yang berbuat keburukan dan dosanya telah menenggelamkannya, mereka itulah penghuni neraka. Mereka kekal di dalamnya." vs resource 33: "Tidaklah demikian! Barang siapa berbuat keburukan dan dosanya telah menenggelamkannya, maka mereka itu penghuni neraka. Mereka kekal di dalamnya." Perbedaan: "Bukan demikian!" (2019) vs "Tidaklah demikian!" (res 33); "Siapa yang berbuat keburukan" (2019) vs "Barang siapa berbuat keburukan" (res 33); "mereka itulah penghuni neraka" (2019) vs "maka mereka itu penghuni neraka" (res 33).
- 2:82 — 2019: "Adapun orang-orang yang beriman dan beramal saleh, mereka itulah penghuni surga. Mereka kekal di dalamnya." vs resource 33: "Dan orang-orang yang beriman dan mengerjakan kebajikan, mereka itu penghuni surga. Mereka kekal di dalamnya." Perbedaan: pembuka "Adapun" (2019) vs "Dan" (res 33); "beramal saleh" (2019) vs "mengerjakan kebajikan" (res 33); "mereka itulah" (2019) vs "mereka itu" (res 33).
- 2:83 — 2019: "(Ingatlah) ketika Kami mengambil perjanjian dari Bani Israil, “Janganlah kamu menyembah selain Allah, dan berbuatbaiklah kepada kedua orang tua, kerabat, anak-anak yatim, dan orang-orang miskin. Selain itu, bertutur katalah yang baik kepada manusia, laksanakanlah salat, dan tunaikanlah zakat.” Akan tetapi, kamu berpaling (mengingkarinya), kecuali sebagian kecil darimu, dan kamu (masih menjadi) pembangkang." vs resource 33: "Dan (ingatlah) ketika Kami mengambil janji dari Bani Israil, "Janganlah kamu menyembah selain Allah, dan berbuat baiklah kepada kedua orang tua, kerabat, anak-anak yatim, dan orang-orang miskin. Dan bertutur katalah yang baik kepada manusia, laksanakan salat dan tunaikanlah zakat." Tetapi kemudian kamu berpaling (mengingkari), kecuali sebagian kecil dari kamu, dan kamu (masih menjadi) pembangkang." Perbedaan: pembuka "Dan" pada res 33; "perjanjian" (2019) vs "janji" (res 33); "berbuatbaiklah" tanpa spasi (2019, kemungkinan salah ketik laman) vs "berbuat baiklah" (res 33); "Selain itu, bertutur katalah" (2019) vs "Dan bertutur katalah" (res 33); "laksanakanlah salat, dan tunaikanlah zakat" (2019) vs "laksanakan salat dan tunaikanlah zakat" (res 33 — tanpa "-lah" dan tanpa koma); "Akan tetapi, kamu berpaling" (2019) vs "Tetapi kemudian kamu berpaling" (res 33); "sebagian kecil darimu" (2019) vs "sebagian kecil dari kamu" (res 33).
- 2:84 — 2019: "(Ingatlah) ketika Kami mengambil perjanjianmu (agar) kamu tidak menumpahkan darahmu (membunuh orang) dan mengusir dirimu (saudara sebangsamu) dari kampung halamanmu. Kemudian, kamu berikrar dan bersaksi." vs resource 33: "Dan (ingatlah) ketika Kami mengambil janji kamu, "Janganlah kamu menumpahkan darahmu (membunuh orang), dan mengusir dirimu (saudara sebangsamu) dari kampung halamanmu." kemudian kamu berikrar dan bersaksi." Perbedaan: pembuka "Dan" pada res 33; "perjanjianmu (agar)" (2019) vs "janji kamu" (res 33); res 33 memakai tanda kutip langsung ("Janganlah kamu menumpahkan…") sedangkan 2019 tanpa kutip; "Kemudian, kamu berikrar dan bersaksi." (2019) vs "kemudian kamu berikrar dan bersaksi." (res 33 — "kemudian" huruf kecil sesudah titik, kemungkinan salah ketik sumber).
- 2:85 — 2019: "Kemudian, kamu (Bani Israil) membunuh dirimu (sesamamu) dan mengusir segolongan darimu dari kampung halamannya. Kamu saling membantu (menghadapi) mereka dalam kejahatan dan permusuhan. Jika mereka datang kepadamu sebagai tawanan, kamu tebus mereka, padahal kamu dilarang mengusir mereka. Apakah kamu beriman pada sebagian Kitab (Taurat) dan ingkar pada sebagian (yang lain)? Maka, tidak ada balasan (yang pantas) bagi orang yang berbuat demikian di antaramu, selain kenistaan dalam kehidupan dunia dan pada hari Kiamat mereka dikembalikan pada azab yang paling berat. Allah tidak lengah terhadap apa yang kamu kerjakan." vs resource 33: "Kemudian kamu (Bani Israil) membunuh dirimu (sesamamu), dan mengusir segolongan dari kamu dari kampung halamannya. Kamu saling membantu (menghadapi) mereka dalam kejahatan dan permusuhan. Dan jika mereka datang kepadamu sebagai tawanan, kamu tebus mereka, padahal kamu dilarang mengusir mereka. Apakah kamu beriman kepada sebagian Kitab (Taurat) dan ingkar kepada sebagian (yang lain)? Maka tidak ada balasan (yang pantas) bagi orang yang berbuat demikian di antara kamu selain kenistaan dalam kehidupan dunia, dan pada hari Kiamat mereka dikembalikan kepada azab yang paling berat. Dan Allah tidak lengah terhadap apa yang kamu kerjakan.1" Perbedaan: "Kemudian," (2019) vs "Kemudian" tanpa koma (res 33); "segolongan darimu" (2019) vs "segolongan dari kamu" (res 33); "Dan jika" (res 33) vs "Jika" (2019); "pada sebagian Kitab" (2019) vs "kepada sebagian Kitab" (res 33); "di antaramu" (2019) vs "di antara kamu" (res 33); "dikembalikan pada azab" (2019) vs "dikembalikan kepada azab" (res 33); "Allah tidak lengah" (2019) vs "Dan Allah tidak lengah" (res 33); plus catatan kaki ¹ pada res 33 yang isinya belum terambil (T-10).

**Saheeh International — AlQuranCloud `en.sahih` vs Quran.com resource 20:**
identik kata-per-kata pada 2:82 saja; berbeda penyajian pada 4 ayat
(T-12): 2:81 — resource 20 menambahkan "[on the contrary]" sesudah
"Yes," (AlQuranCloud: "Yes, whoever earns evil…"); 2:83 — resource 20
memakai "Allāh" bermacron (×1) dan "zakāh" bermacron, sedangkan
AlQuranCloud "Allah" dan "zakah"; 2:84 — resource 20 "Do not shed your
[i.e., each other's] blood" sedangkan AlQuranCloud "Do not shed each
other's blood"; 2:85 — resource 20 memakai "Allāh" bermacron (×1),
sedangkan AlQuranCloud "Allah". Selebihnya identik, termasuk sisipan
kurung "[recall]", "[enjoining upon them]", "[words]", "[saying]",
"[this]", "[same ones who are]" pada kedua sumber.

### Waqf dan penanda rukuk/rub'

| Ayat | Waqf Tanzil | Waqf Bimas | Keterangan |
|---|---|---|---|
| 2:81 | ۖ ×1 (sesudah *an-nār*) | ۚ ×1 (posisi sama) | Bimas menormalkan ۖ menjadi ۚ |
| 2:82 | ۖ ×1 (sesudah *al-jannah*) | ۚ ×1 (posisi sama) + 'ain kecil U+08D6 di akhir ayat | Bimas menormalkan ۖ menjadi ۚ; 'ain kecil = penutup rukuk 10 |
| 2:83 | — (tidak ada) | ۗ ×1 (sesudah *az-zakāh*, menempel pada token) | Bimas menambah waqf |
| 2:84 | — (tidak ada) | ۖ ×1 (sesudah *diyārikum*, berdiri sendiri) | Bimas menambah waqf |
| 2:85 | ۚ ×2 (sesudah *ikhrājuhum*, *bi-baʿḍin*), ۖ ×1 (sesudah *ad-dunyā*), ۗ ×1 (sesudah *al-ʿadhāb*) | ۖ ×1 (sesudah *diyārihim*, menempel + sukun "ْۖ"), ۗ ×3 (sesudah *al-ʿudwān*, *ikhrājuhum*, *al-ʿadhāb*), ۚ ×2 (sesudah *bi-baʿḍin*, *ad-dunyā* menempel pada *wa-yawma* "ۚوَيَوْمَ") | Bimas menambah 2 waqf (sesudah *diyārihim*, *al-ʿudwān*) dan menormalkan ۚ menjadi ۗ (sesudah *ikhrājuhum*) serta ۖ menjadi ۚ (sesudah *ad-dunyā*) |

- **Total waqf Tanzil pada rentang ini: 6** (ۖ ×3, ۗ ×1, ۚ ×2).
  Total waqf Bimas pada rentang ini: 10 (ۖ ×2, ۗ ×4, ۚ ×4).
- **Perbedaan Tanzil vs Bimas pada 5 dari 5 ayat** (T-08).
  Pola Bimas: (a) normalisasi ۖ menjadi ۚ pada
  posisi yang sama (2:81, 2:82); (b) penambahan waqf pada ayat yang
  tanpa waqf di Tanzil (2:83, 2:84); (c) penambahan + normalisasi
  ganda pada 2:85. Mana yang mengikuti Mushaf Madinah cetak perlu
  cek cetak — jangan jadikan salah satunya otoritatif tanpa saksi
  cetak.
- **Anomali ortografi Bimas pada 2:85 (T-02):** waqf ۖ sesudah
  *diyārihim* diikuti sukun ("دِيَارِهِمْۖ" — ۖ + U+0652); waqf ۚ
  sesudah *ad-dunyā* menempel pada kata berikutnya tanpa spasi
  ("ۚوَيَوْمَ"); spasi ganda sesudah *bi-baʿḍin* dan sesudah *ilā*.
  Ketiganya kemungkinan artefak rendering laman — DRAF sampai cetakan.
- **Rukuk:** rukuk 10 = 2:72–2:82 (11 ayat) berakhir di 2:82;
  rukuk 11 = 2:83–2:86 (4 ayat) dibuka di 2:83 (T-05). Peta rukuk
  Quran.com satu surah sekaligus mengonfirmasi batas-batas rukuk
  sebelumnya: rukuk 2 = 2:1–7, 3 = 2:8–20, 4 = 2:21–29, 5 = 2:30–39,
  6 = 2:40–46, 7 = 2:47–59, 8 = 2:60–61, 9 = 2:62–71 — semuanya
  cocok dengan dossier-dossier sebelumnya.
- **Rub':** rub' ke-1 hizb 2 (dibuka 2:75) untuk seluruh rentang ini
  (T-06). Rukuk 10 melintasi batas rub' itu (2:72–74 masih rub' 4
  hizb 1, 2:75–82 rub' 1 hizb 2); rukuk 11 (2:83–86) seluruhnya
  dalam rub' 1 hizb 2.

## §4 — Anotasi kata (morfologi)

Sumber: Quranic Arabic Corpus Leeds (QAC), halaman word-by-word
(`corpus.quran.com/wordbyword.jsp?chapter=2&verse=81` s.d. `verse=85`),
disilang-cek dengan Quran.com API v4. Verifikasi akar per lokus lewat
35 halaman morfologi QAC (`wordmorphology.jsp?location=(…)`); 33
menyatakan kalimat akar, 2 halaman terbuka tanpa menyatakan akar
(2:83:1, 2:84:1 *wa-idh* dan 2:83:12 *dhī* — lihat M-03/M-04), 2 halaman
gagal dimuat karena 429 (2:85:35, 2:85:38 — M-05), 38 lokus berkonten
lain dinilai dari saksi verifikasi dossier 2:1–80. Bayna.co belum
terverifikasi (404, M-07). Kolom Arab pada tabel-tabel §4.2–§4.6
mengikuti tampilan QAC/Quran.com dan **bukan** kolom Arab Tanzil yang
otoritatif (§3); transliterasi tabel memakai gaya QAC, bukan SKB 1987
(M-11 → D-04). Penetapan akar mengikuti konvensi dossier sebelumnya:
nama diri tanpa akar dihitung sebagai kategori sendiri; *Allāh*
dihitung berkonten berakar DRAF.

### §4.1 — Hitungan token

| Ayat | QAC | Quran.com API v4* | Bayna.co | Selisih |
|---|---|---|---|---|
| 2:81 | 13 | 13 | — (M-07) | 0 |
| 2:82 | 10 | 10 | — (M-07) | 0 |
| 2:83 | 29 | 29 | — (M-07) | 0 |
| 2:84 | 15 | 15 | — (M-07) | 0 |
| 2:85 | 49 | 49 | — (M-07) | 0 |
| **Total** | **116** | **116** | — | **0** |

\* API v4 mengembalikan 14/11/30/16/50 "words" mentah karena penanda akhir
ayat (٨١…٨٥) ikut terhitung sebagai satu word; dikurangi penanda itu =
13/10/29/15/49, cocok dengan QAC. Hitungan pisah-spasi dari berkas Tanzil
(termasuk token penanda waqf yang berdiri sendiri): 2:81 = 14, 2:82 = 11,
2:83 = 29, 2:84 = 15, 2:85 = 53; total 122. Tanpa token penanda (ۖ/ۚ/ۗ):
2:81 = 13, 2:82 = 10, 2:83 = 29, 2:84 = 15, 2:85 = 49; **total 116** —
sama persis dengan QAC. Tidak ada selisih segmentasi jenis *yā ayyuhā*
(2:21), *yā Ādamu* (2:33/2:35), atau pemisahan prefiks (2:40) pada kelima
ayat ini. *wa-idh* (2:83:1, 2:84:1) masing-masing satu token, seperti
*wa-idhā* pada 2:76 dan *wa-idh* pada 2:58, 2:60, 2:61, 2:63.
*wa-in* (2:85:15) satu token; *afatu'minūna* (2:85:23) satu token
(hamzah + fā' + fiʿl); *famā* (2:85:28) satu token (fā' + *mā*).

Kolom transliterasi pada tabel di bawah memakai gaya QAC, bukan SKB 1987
Bimas (§3 dossier memakai SKB 1987) — jangan dicampur (M-11). Kolom
"Posisi" memakai penomoran QAC (ayat:token). Akar ditulis dengan
transliterasi konsonan (ʾ = hamzah, ʿ = ʿayn). Lokus bertanda
"DRAF-lokus" berarti halaman morfologi QAC untuk lokus itu tidak dibuka
atau gagal dimuat sesi ini (M-05); status akar pada lokus itu mengikuti
saksi verifikasi pada lokus/dossier lain, kecuali bila akarnya memang
belum terverifikasi di mana pun (M-02).

### Tabel anotasi per token

### §4.2 — QS 2:81 (13 token; 7 berkonten + 6 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| بَلَىٰ | balā | 2:81:1 | — (ḥarf jawāb) | ya/benar (jawaban atas sanggahan 2:80) | fungsi, tanpa akar |
| مَن | man | 2:81:2 | — (ism syarṭ) | barang siapa (syarat; mubtada') | fungsi, tanpa akar |
| كَسَبَ | kasaba | 2:81:3 | k-s-b | (yang) mengerjakan/memperoleh (māḍī bentuk I, 3ms; fiʿl syarat) | TERVALIDASI (DRAF-lokus; saksi 2:79:24) |
| سَيِّئَةً | sayyi-atan | 2:81:4 | s-w-ʾ | kejahatan (manṣūb nakirah; mafʿūl bih *kasaba*) | TERVALIDASI |
| وَأَحَٰطَتْ | wa-aḥāṭat | 2:81:5 | ḥ-w-ṭ | dan (dosanya) telah meliputi (māḍī bentuk IV, 3fs; maʿṭūf pada *kasaba*) | TERVALIDASI |
| بِهِۦ | bihi | 2:81:6 | — (bi + ḍamīr) | dengannya/dengan dia (mutaʿalliq *aḥāṭat*) | fungsi, tanpa akar |
| خَطِيٓـَٔتُهُۥ | khaṭīatuhu | 2:81:7 | kh-ṭ-ʾ | dosanya (marfūʿ; fāʿil *aḥāṭat*; + ḍamīr 3ms) | TERVALIDASI |
| فَأُو۟لَٰٓئِكَ | fa-ulāika | 2:81:8 | — (fā' + ism isyārah) | maka mereka itulah (fā' jawāb syarat + demonstratif jamak; mubtada') | fungsi, tanpa akar |
| أَصْحَٰبُ | aṣḥābu | 2:81:9 | ṣ-ḥ-b | penghuni/teman-teman (marfūʿ; khabar *ulāika*) | **DRAF** (baru — belum terverifikasi sesi ini, M-02) |
| ٱلنَّارِ | l-nāri | 2:81:10 | n-w-r | (dari) api (neraka) (majrūr; muḍāf ilayh *aṣḥāb*) | TERVALIDASI (DRAF-lokus; saksi 2:80:4) |
| هُمْ | hum | 2:81:11 | — (ḍamīr munfaṣil) | mereka (mubtada' — *hum fīhā khālidūn*) | fungsi, tanpa akar |
| فِيهَا | fīhā | 2:81:12 | — (fī + ḍamīr) | di dalamnya (khabar muqaddam *khālidūn*) | fungsi, tanpa akar |
| خَٰلِدُونَ | khālidūna | 2:81:13 | kh-l-d | (yang) kekal (ism fāʿil bentuk I, jamak maskulin, marfūʿ; khabar *hum*) | TERVALIDASI |

### §4.3 — QS 2:82 (10 token; 5 berkonten + 4 fungsi + 1 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَٱلَّذِينَ | wa-alladhīna | 2:82:1 | — (wāw + ism mawṣūl) | dan orang-orang yang (maʿṭūf pada *man kasaba* 2:81:2; mubtada') | fungsi, tanpa akar |
| ءَامَنُوا۟ | āmanū | 2:82:2 | ʾ-m-n | (yang) beriman (māḍī bentuk IV, 3mp; ṣilah *alladhīna*) | TERVALIDASI (DRAF-lokus; saksi 2:76:4, 6) |
| وَعَمِلُوا۟ | waʿamilū | 2:82:3 | ʿ-m-l | dan (yang) mengerjakan (māḍī bentuk I, 3mp; maʿṭūf pada *āmanū*) | TERVALIDASI (DRAF-lokus; saksi 2:62:13, 2:74:37) |
| ٱلصَّٰلِحَٰتِ | l-ṣāliḥāti | 2:82:4 | ṣ-l-ḥ | kebajikan-kebajikan (ism fāʿil bentuk I, jamak feminin, manṣūb; mafʿūl bih *ʿamilū*) | TERVALIDASI |
| أُو۟لَٰٓئِكَ | ulāika | 2:82:5 | — (ism isyārah) | mereka itulah (mubtada') | fungsi, tanpa akar |
| أَصْحَٰبُ | aṣḥābu | 2:82:6 | ṣ-ḥ-b | penghuni/teman-teman (marfūʿ; khabar *ulāika*; akar sama dengan 2:81:9) | **DRAF** (baru — belum terverifikasi sesi ini, M-02) |
| ٱلْجَنَّةِ | l-janati | 2:82:7 | — (nama diri) | (dari) surga (majrūr; muḍāf ilayh *aṣḥāb*; QAC: PN) | nama diri, tanpa akar |
| هُمْ | hum | 2:82:8 | — (ḍamīr munfaṣil) | mereka (mubtada' — *hum fīhā khālidūn*, sejajar 2:81:11) | fungsi, tanpa akar |
| فِيهَا | fīhā | 2:82:9 | — (fī + ḍamīr) | di dalamnya (khabar muqaddam *khālidūn*) | fungsi, tanpa akar |
| خَٰلِدُونَ | khālidūna | 2:82:10 | kh-l-d | (yang) kekal (ism fāʿil bentuk I, jamak maskulin, marfūʿ; khabar *hum*; akar sama dengan 2:81:13) | TERVALIDASI (DRAF-lokus; saksi 2:81:13) |

### §4.4 — QS 2:83 (29 token; 21 berkonten + 7 fungsi + 1 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَإِذْ | wa-idh | 2:83:1 | — (wāw + ẓarf zamān; QAC tidak memberi akar — M-04) | dan (ingatlah) ketika (QAC: REM + T; mafʿūl fīh *akhadhnā*) | fungsi, tanpa akar |
| أَخَذْنَا | akhadhnā | 2:83:2 | ʾ-kh-dh | Kami telah mengambil (māḍī bentuk I, 1pl) | TERVALIDASI (DRAF-lokus; saksi 2:80:9) |
| مِيثَٰقَ | mīthāqa | 2:83:3 | w-th-q | perjanjian (manṣūb; mafʿūl bih *akhadhnā*; pola *mīfʿāl*) | TERVALIDASI |
| بَنِىٓ | banī | 2:83:4 | b-n-y | anak-anak (jamak *ibn*, majrūr; muḍāf pada *Isrā'īl*) | TERVALIDASI |
| إِسْرَٰٓءِيلَ | is'rāīla | 2:83:5 | — (nama diri) | Israil (majrūr dengan fatḥah, mamnūʿ min aṣ-ṣarf; muḍāf ilayh *banī*; QAC: PN) | nama diri, tanpa akar |
| لَا | lā | 2:83:6 | — (ḥarf nafy) | jangan/tidak (menafikan *taʿbudūna*; isi perjanjian) | fungsi, tanpa akar |
| تَعْبُدُونَ | taʿbudūna | 2:83:7 | ʿ-b-d | kamu menyembah (muḍāriʿ marfūʿ 2mp) | TERVALIDASI (DRAF-lokus; saksi 2:21:3, 2:23:8) |
| إِلَّا | illā | 2:83:8 | — (adāt ḥaṣr) | kecuali/hanya (ḥaṣr sesudah *lā* nāfiyah) | fungsi, tanpa akar |
| ٱللَّهَ | l-laha | 2:83:9 | a-l-h | Allah (manṣūb; mustathnā) | **DRAF** (akar diperdebatkan, §4) |
| وَبِٱلْوَٰلِدَيْنِ | wabil-wālidayni | 2:83:10 | w-l-d | dan kepada kedua orang tua (dual, majrūr sesudah *bi*; maʿṭūf pada isi perjanjian) | TERVALIDASI |
| إِحْسَانًا | iḥ'sānan | 2:83:11 | ḥ-s-n | kebaikan (maṣdar bentuk IV, manṣūb nakirah; mafʿūl muṭlaq/ḥāl makna "berbuat baiklah") | TERVALIDASI |
| وَذِى | wadhī | 2:83:12 | — (QAC tidak menetapkan akar — M-03) | dan kepada yang mempunyai (majrūr; maʿṭūf pada *al-wālidayn*) | **DRAF** (baru — QAC tidak menetapkan akar) |
| ٱلْقُرْبَىٰ | l-qur'bā | 2:83:13 | q-r-b | kekerabatan/kerabat dekat (majrūr; muḍāf ilayh *dhī*) | TERVALIDASI |
| وَٱلْيَتَٰمَىٰ | wal-yatāmā | 2:83:14 | y-t-m | dan anak-anak yatim (jamak *yatīm*, majrūr) | TERVALIDASI |
| وَٱلْمَسَٰكِينِ | wal-masākīni | 2:83:15 | s-k-n | dan orang-orang miskin (jamak *miskīn*, majrūr) | TERVALIDASI |
| وَقُولُوا۟ | waqūlū | 2:83:16 | q-w-l | dan ucapkanlah (perintah bentuk I, 2mp) | TERVALIDASI (DRAF-lokus; saksi 2:76:5, 12; 2:80:1, 8, 18) |
| لِلنَّاسِ | lilnnāsi | 2:83:17 | n-w-s | kepada manusia (jamak *insān/nās*, majrūr sesudah *li*; QAC menyatakan n-w-s, diperdebatkan vs ʾ-n-s) | **DRAF** (akar diperdebatkan, §4) |
| حُسْنًا | ḥus'nan | 2:83:18 | ḥ-s-n | (perkataan) yang baik (manṣūb nakirah; mafʿūl bih *qūlū*; akar sama dengan *iḥsānan* 2:83:11) | TERVALIDASI (DRAF-lokus; saksi 2:83:11) |
| وَأَقِيمُوا۟ | wa-aqīmū | 2:83:19 | q-w-m | dan dirikanlah (perintah bentuk IV, 2mp) | TERVALIDASI (DRAF-lokus; saksi 2:54:4, 5) |
| ٱلصَّلَوٰةَ | l-ṣalata | 2:83:20 | ṣ-l-w | salat (manṣūb; mafʿūl bih *aqīmū*) | **DRAF** (akar diperdebatkan, §4) |
| وَءَاتُوا۟ | waātū | 2:83:21 | ʾ-t-y | dan tunaikanlah (perintah bentuk IV, 2mp) | TERVALIDASI (DRAF-lokus; saksi 2:53:2, 2:63:9) |
| ٱلزَّكَوٰةَ | l-zakata | 2:83:22 | z-k-w | zakat (manṣūb; mafʿūl bih *ātū*) | TERVALIDASI |
| ثُمَّ | thumma | 2:83:23 | — (ḥarf ʿaṭf) | kemudian (paralel 2:79:6, 2:83:23, 2:84:12, 2:85:1) | fungsi, tanpa akar |
| تَوَلَّيْتُمْ | tawallaytum | 2:83:24 | w-l-y | kamu berpaling (māḍī bentuk V, 2mp) | TERVALIDASI |
| إِلَّا | illā | 2:83:25 | — (adāt istithnā') | kecuali (istithnā' dari *tawallaytum*) | fungsi, tanpa akar |
| قَلِيلًا | qalīlan | 2:83:26 | q-l-l | sedikit (manṣūb nakirah; mustathnā/ḥāl — "kecuali sedikit (dari) kamu") | TERVALIDASI (DRAF-lokus; saksi 2:79:15) |
| مِّنكُمْ | minkum | 2:83:27 | — (min + ḍamīr) | dari kamu (mutaʿalliq *qalīlan*) | fungsi, tanpa akar |
| وَأَنتُم | wa-antum | 2:83:28 | — (wāw + ḍamīr) | dan kamu (wāw ḥāliyyah + ḍamīr munfaṣil 2mp; mubtada') | fungsi, tanpa akar |
| مُّعْرِضُونَ | muʿ'riḍūna | 2:83:29 | ʿ-r-ḍ | (yang) berpaling/menolak (ism fāʿil bentuk IV, jamak maskulin, marfūʿ; khabar *antum*) | TERVALIDASI |

### §4.5 — QS 2:84 (15 token; 9 berkonten + 6 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَإِذْ | wa-idh | 2:84:1 | — (wāw + ẓarf zamān; QAC tidak memberi akar — M-04) | dan (ingatlah) ketika (QAC: REM + T; mafʿūl fīh *akhadhnā*; sejajar 2:83:1) | fungsi, tanpa akar |
| أَخَذْنَا | akhadhnā | 2:84:2 | ʾ-kh-dh | Kami telah mengambil (māḍī bentuk I, 1pl; akar sama dengan 2:83:2) | TERVALIDASI (DRAF-lokus; saksi 2:80:9) |
| مِيثَٰقَكُمْ | mīthāqakum | 2:84:3 | w-th-q | perjanjianmu (manṣūb; mafʿūl bih *akhadhnā*; + ḍamīr 2mp; akar sama dengan 2:83:3) | TERVALIDASI (DRAF-lokus; saksi 2:83:3) |
| لَا | lā | 2:84:4 | — (ḥarf nafy) | jangan/tidak (menafikan *tasfikūna*; isi perjanjian) | fungsi, tanpa akar |
| تَسْفِكُونَ | tasfikūna | 2:84:5 | s-f-k | kamu menumpahkan (muḍāriʿ marfūʿ 2mp) | TERVALIDASI |
| دِمَآءَكُمْ | dimāakum | 2:84:6 | d-m-w | darahmu (jamak *dam*, manṣūb; mafʿūl bih *tasfikūna*; + ḍamīr 2mp) | TERVALIDASI |
| وَلَا | walā | 2:84:7 | — (wāw + lā) | dan jangan (maʿṭūf pada *lā tasfikūna*) | fungsi, tanpa akar |
| تُخْرِجُونَ | tukh'rijūna | 2:84:8 | kh-r-j | kamu mengusir (muḍāriʿ bentuk IV, marfūʿ 2mp) | TERVALIDASI (DRAF-lokus; saksi 2:61:12, 2:72:7) |
| أَنفُسَكُم | anfusakum | 2:84:9 | n-f-s | dirimu (jamak *nafs*, manṣūb; mafʿūl bih *tukhrijūna*; + ḍamīr 2mp) | TERVALIDASI |
| مِّن | min | 2:84:10 | — (ḥarf jarr) | dari (mutaʿalliq *tukhrijūna*) | fungsi, tanpa akar |
| دِيَٰرِكُمْ | diyārikum | 2:84:11 | d-w-r | rumah-rumahmu (jamak *dār*, majrūr sesudah *min*; + ḍamīr 2mp) | TERVALIDASI |
| ثُمَّ | thumma | 2:84:12 | — (ḥarf ʿaṭf) | kemudian (paralel 2:83:23) | fungsi, tanpa akar |
| أَقْرَرْتُمْ | aqrartum | 2:84:13 | q-r-r | kamu telah mengakui/membenarkan (māḍī bentuk IV, 2mp) | TERVALIDASI |
| وَأَنتُمْ | wa-antum | 2:84:14 | — (wāw + ḍamīr) | dan kamu (wāw ḥāliyyah + ḍamīr munfaṣil 2mp; mubtada'; sejajar 2:83:28) | fungsi, tanpa akar |
| تَشْهَدُونَ | tashhadūna | 2:84:15 | sh-h-d | kamu menyaksikan (muḍāriʿ marfūʿ 2mp; khabar *antum*) | TERVALIDASI |

### §4.6 — QS 2:85 (49 token; 31 berkonten + 18 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| ثُمَّ | thumma | 2:85:1 | — (ḥarf ʿaṭf) | kemudian (pembuka ayat; paralel 2:83:23, 2:84:12) | fungsi, tanpa akar |
| أَنتُمْ | antum | 2:85:2 | — (ḍamīr munfaṣil) | kamu (mubtada' — *antum hā'ulā'i taqtulūna…*) | fungsi, tanpa akar |
| هَٰٓؤُلَآءِ | hāulāi | 2:85:3 | — (ism isyārah) | mereka itulah (badal/ta'kīd *antum*) | fungsi, tanpa akar |
| تَقْتُلُونَ | taqtulūna | 2:85:4 | q-t-l | kamu membunuh (muḍāriʿ marfūʿ 2mp; khabar *antum*) | TERVALIDASI (DRAF-lokus; saksi 2:54:14, 2:61:51) |
| أَنفُسَكُمْ | anfusakum | 2:85:5 | n-f-s | dirimu (jamak *nafs*, manṣūb; mafʿūl bih *taqtulūna*; akar sama dengan 2:84:9) | TERVALIDASI (DRAF-lokus; saksi 2:84:9) |
| وَتُخْرِجُونَ | watukh'rijūna | 2:85:6 | kh-r-j | dan kamu mengusir (muḍāriʿ bentuk IV, marfūʿ 2mp; maʿṭūf pada *taqtulūna*) | TERVALIDASI (DRAF-lokus; saksi 2:61:12, 2:72:7) |
| فَرِيقًا | farīqan | 2:85:7 | f-r-q | segolongan (manṣūb nakirah; mafʿūl bih *tukhrijūna*) | TERVALIDASI |
| مِّنكُم | minkum | 2:85:8 | — (min + ḍamīr) | dari kamu (ṣifah *farīqan*) | fungsi, tanpa akar |
| مِّن | min | 2:85:9 | — (ḥarf jarr) | dari (mutaʿalliq *tukhrijūna*) | fungsi, tanpa akar |
| دِيَٰرِهِمْ | diyārihim | 2:85:10 | d-w-r | rumah-rumah mereka (jamak *dār*, majrūr sesudah *min*; + ḍamīr 3mp; akar sama dengan 2:84:11) | TERVALIDASI (DRAF-lokus; saksi 2:84:11) |
| تَظَٰهَرُونَ | taẓāharūna | 2:85:11 | ẓ-h-r | kamu saling membantu (muḍāriʿ bentuk VI, marfūʿ 2mp) | TERVALIDASI |
| عَلَيْهِم | ʿalayhim | 2:85:12 | — (ʿalā + ḍamīr) | atas/terhadap mereka (mutaʿalliq *taẓāharūna*) | fungsi, tanpa akar |
| بِٱلْإِثْمِ | bil-ith'mi | 2:85:13 | ʾ-th-m | dalam dosa (majrūr sesudah *bi*; mutaʿalliq *taẓāharūna*) | TERVALIDASI |
| وَٱلْعُدْوَٰنِ | wal-ʿud'wāni | 2:85:14 | ʿ-d-w | dan permusuhan (majrūr; maʿṭūf pada *al-ithm*) | TERVALIDASI |
| وَإِن | wa-in | 2:85:15 | — (wāw + in syarṭiyyah) | dan jika (syarat; protasis *ya'tūkum… tufādūhum*) | fungsi, tanpa akar |
| يَأْتُوكُمْ | yatūkum | 2:85:16 | ʾ-t-y | mereka datang kepadamu (muḍāriʿ marfūʿ 3mp; + ḍamīr mafʿūl 2mp; fiʿl syarat) | TERVALIDASI (DRAF-lokus; saksi 2:53:2, 2:63:9) |
| أُسَٰرَىٰ | usārā | 2:85:17 | ʾ-s-r | (sebagai) tawanan (jamak *asīr*, manṣūb; ḥāl *ya'tūkum*) | TERVALIDASI |
| تُفَٰدُوهُمْ | tufādūhum | 2:85:18 | f-d-y | kamu menebus mereka (muḍāriʿ bentuk III, marfūʿ 2mp; + ḍamīr mafʿūl 3mp; jawāb syarat) | TERVALIDASI |
| وَهُوَ | wahuwa | 2:85:19 | — (wāw + ḍamīr) | padahal itu (wāw ḥāliyyah + ḍamīr 3ms; mubtada') | fungsi, tanpa akar |
| مُحَرَّمٌ | muḥarramun | 2:85:20 | ḥ-r-m | (yang) diharamkan (ism mafʿūl bentuk II, marfūʿ nakirah; khabar *huwa*) | TERVALIDASI |
| عَلَيْكُمْ | ʿalaykum | 2:85:21 | — (ʿalā + ḍamīr) | atas kamu (mutaʿalliq *muḥarram*) | fungsi, tanpa akar |
| إِخْرَاجُهُمْ | ikh'rājuhum | 2:85:22 | kh-r-j | pengusiran mereka (maṣdar bentuk IV, marfūʿ; badal *huwa*; + ḍamīr 3mp; akar sama dengan *tukhrijūna* 2:84:8, 2:85:6) | TERVALIDASI (DRAF-lokus; saksi 2:61:12, 2:72:7) |
| أَفَتُؤْمِنُونَ | afatu'minūna | 2:85:23 | ʾ-m-n | apakah kamu beriman (muḍāriʿ bentuk IV, marfūʿ 2mp; hamzah istifhām + fā' zā'idah) | TERVALIDASI (DRAF-lokus; saksi 2:76:4, 6) |
| بِبَعْضِ | bibaʿḍi | 2:85:24 | b-ʿ-ḍ | kepada sebagian (majrūr sesudah *bi*; mafʿūl bih *tu'minūna*) | TERVALIDASI (DRAF-lokus; saksi 2:76:9, 11) |
| ٱلْكِتَٰبِ | l-kitābi | 2:85:25 | k-t-b | kitab (majrūr; muḍāf ilayh *baʿḍ*) | TERVALIDASI (DRAF-lokus; saksi 2:78:5; 2:79:3, 4, 19) |
| وَتَكْفُرُونَ | watakfurūna | 2:85:26 | k-f-r | dan kamu mengingkari (muḍāriʿ marfūʿ 2mp; maʿṭūf pada *tu'minūna*) | TERVALIDASI (DRAF-lokus; saksi 2:61:48) |
| بِبَعْضٍ | bibaʿḍin | 2:85:27 | b-ʿ-ḍ | kepada sebagian (yang lain) (majrūr nakirah sesudah *bi*; akar sama dengan 2:85:24) | TERVALIDASI (DRAF-lokus; saksi 2:76:9, 11) |
| فَمَا | famā | 2:85:28 | — (fā' + mā nāfiyah) | maka apakah (fā' isti'nāfiyyah + *mā* nāfiyah bimanzilah *laysa*; mubtada' *jazā'*) | fungsi, tanpa akar |
| جَزَآءُ | jazāu | 2:85:29 | j-z-y | balasan (marfūʿ; khabar *mā* — *famā jazā'u man yafʿalu…*) | TERVALIDASI |
| مَن | man | 2:85:30 | — (ism mawṣūl) | (bagi) orang yang (muḍāf ilayh *jazā'*) | fungsi, tanpa akar |
| يَفْعَلُ | yafʿalu | 2:85:31 | f-ʿ-l | (yang) melakukan (muḍāriʿ marfūʿ 3ms; ṣilah *man*) | TERVALIDASI (DRAF-lokus; saksi 2:68:21, 2:71:24) |
| ذَٰلِكَ | dhālika | 2:85:32 | — (ism isyārah) | itu (mafʿūl bih *yafʿalu*) | fungsi, tanpa akar |
| مِنكُمْ | minkum | 2:85:33 | — (min + ḍamīr) | dari kamu (mutaʿalliq *yafʿalu*) | fungsi, tanpa akar |
| إِلَّا | illā | 2:85:34 | — (adāt ḥaṣr) | kecuali/hanya (ḥaṣr sesudah *mā* nāfiyah) | fungsi, tanpa akar |
| خِزْىٌ | khiz'yun | 2:85:35 | kh-z-y | kehinaan (marfūʿ nakirah; mustathnā/khabar *jazā'*) | **DRAF** (baru — halaman morfologi gagal dimuat 429, M-02/M-05) |
| فِى | fī | 2:85:36 | — (ḥarf jarr) | di/dalam (mutaʿalliq *khizy*) | fungsi, tanpa akar |
| ٱلْحَيَوٰةِ | l-ḥayati | 2:85:37 | ḥ-y-y | kehidupan (majrūr sesudah *fī*) | TERVALIDASI (DRAF-lokus; saksi 2:49:11, 2:73:5) |
| ٱلدُّنْيَا | l-dun'yā | 2:85:38 | d-n-w | dunia (ṣifah *al-ḥayāh*, majrūr; mu'annath *adnā*) | TERVALIDASI (DRAF-lokus; saksi 2:61:27; halaman 2:85:38 gagal dimuat 429, M-05) |
| وَيَوْمَ | wayawma | 2:85:39 | y-w-m | dan (pada) hari (ẓarf zamān, manṣūb; berakar menurut QAC — M-06) | **DRAF** (klasifikasi ẓarf DRAF, §4/§5) |
| ٱلْقِيَٰمَةِ | l-qiyāmati | 2:85:40 | q-w-m | kebangkitan (majrūr; muḍāf ilayh *yawm*) | TERVALIDASI (DRAF-lokus; saksi 2:54:4, 5) |
| يُرَدُّونَ | yuraddūna | 2:85:41 | r-d-d | mereka dikembalikan (muḍāriʿ mabnī majhūl, marfūʿ 3mp; nā'ib fāʿil wāw) | **DRAF** (baru — belum terverifikasi sesi ini, M-02) |
| إِلَىٰٓ | ilā | 2:85:42 | — (ḥarf jarr) | kepada (mutaʿalliq *yuraddūna*) | fungsi, tanpa akar |
| أَشَدِّ | ashaddi | 2:85:43 | sh-d-d | paling keras (ism tafḍīl, majrūr; muḍāf pada *al-ʿadhāb*) | TERVALIDASI (DRAF-lokus; saksi 2:74:10) |
| ٱلْعَذَابِ | l-ʿadhābi | 2:85:44 | ʿ-dh-b | azab (majrūr; muḍāf ilayh *ashadd*) | TERVALIDASI (DRAF-lokus; saksi 2:49:8) |
| وَمَا | wamā | 2:85:45 | — (wāw + mā nāfiyah) | dan tidaklah (wāw isti'nāfiyyah + *mā* nāfiyah bimanzilah *laysa*) | fungsi, tanpa akar |
| ٱللَّهُ | l-lahu | 2:85:46 | a-l-h | Allah (marfūʿ; ism *mā*) | **DRAF** (akar diperdebatkan, §4) |
| بِغَٰفِلٍ | bighāfilin | 2:85:47 | gh-f-l | lalai (ism fāʿil bentuk I, majrūr sesudah *bi* zā'idah; khabar *mā*) | TERVALIDASI (DRAF-lokus; saksi 2:74:35) |
| عَمَّا | ʿammā | 2:85:48 | — (ʿan + mā mawṣūl) | dari apa (yang) (mutaʿalliq *ghāfil*) | fungsi, tanpa akar |
| تَعْمَلُونَ | taʿmalūna | 2:85:49 | ʿ-m-l | kamu kerjakan (muḍāriʿ marfūʿ 2mp; ṣilah *mā*; akar sama dengan *ʿamilū* 2:82:3) | TERVALIDASI (DRAF-lokus; saksi 2:62:13, 2:74:37) |

### §4.7 — Daftar akar dan status

**57 akar berbeda + 1 lema tanpa akar (*dhī*); 58 lema; 50 TERVALIDASI, 7 DRAF.**
Kolom "Saksi" menunjukkan di mana kalimat akar QAC diverifikasi: "sesi ini"
= halaman morfologi dibuka dan kalimat akar diekstrak 2026-11-30; "dossier
…" = akar itu berstatus TERVALIDASI pada berkas anotasi/dossier yang dirujuk.

| Akar | Lema | Kemunculan | Saksi | Status |
|---|---|---|---|---|
| k-s-b | kasaba | 2:81:3 | dossier 2:76–80 (2:79:24) | TERVALIDASI |
| s-w-ʾ | sayyi'ah | 2:81:4 | sesi ini | TERVALIDASI |
| ḥ-w-ṭ | aḥāṭa (bentuk IV) | 2:81:5 | sesi ini | TERVALIDASI |
| kh-ṭ-ʾ | khaṭī'ah | 2:81:7 | sesi ini | TERVALIDASI |
| ṣ-ḥ-b | ṣāḥib (jamak *aṣḥāb*) | 2:81:9; 2:82:6 | — (tidak ada) | **DRAF** |
| n-w-r | nār | 2:81:10 | dossier 2:76–80 (2:80:4) | TERVALIDASI |
| kh-l-d | khālid (ism fāʿil) | 2:81:13; 2:82:10 | sesi ini (2:81:13) | TERVALIDASI |
| ʾ-m-n | āmana (bentuk IV) | 2:82:2; 2:85:23 | dossier 2:76–80 (2:76:4, 6) | TERVALIDASI |
| ʿ-m-l | ʿamila | 2:82:3; 2:85:49 | dossier 2:61–65 (2:62:13); 2:71–75 (2:74:37) | TERVALIDASI |
| ṣ-l-ḥ | ṣāliḥ (ism fāʿil) | 2:82:4 | sesi ini | TERVALIDASI |
| ʾ-kh-dh | akhadha | 2:83:2; 2:84:2 | dossier 2:76–80 (2:80:9) | TERVALIDASI |
| w-th-q | mīthāq | 2:83:3; 2:84:3 | sesi ini (2:83:3) | TERVALIDASI |
| b-n-y | banū (jamak *ibn*) | 2:83:4 | sesi ini | TERVALIDASI |
| ʿ-b-d | ʿabada | 2:83:7 | dossier 2:21–25 (2:21:3, 2:23:8) | TERVALIDASI |
| a-l-h | Allāh | 2:83:9; 2:85:46 | sesi ini (QAC menyatakan ʾ-l-h; diperdebatkan) | **DRAF** |
| w-l-d | wālid | 2:83:10 | sesi ini | TERVALIDASI |
| ḥ-s-n | iḥsān (maṣdar bentuk IV); ḥasan | 2:83:11, 18 | sesi ini (2:83:11) | TERVALIDASI |
| — | dhī | 2:83:12 | sesi ini (QAC tidak menetapkan akar) | **DRAF** (tanpa akar) |
| q-r-b | qurbā | 2:83:13 | sesi ini | TERVALIDASI |
| y-t-m | yatīm | 2:83:14 | sesi ini | TERVALIDASI |
| s-k-n | miskīn | 2:83:15 | sesi ini | TERVALIDASI |
| q-w-l | qāla | 2:83:16 | dossier 2:76–80 (2:76:5, 12; 2:80:1, 8, 18) | TERVALIDASI |
| n-w-s | nās | 2:83:17 | sesi ini (QAC menyatakan n-w-s; diperdebatkan vs ʾ-n-s) | **DRAF** |
| q-w-m | qawm; qiyāmah | 2:83:19; 2:85:40 | dossier 2:51–55 (2:54:4, 5) | TERVALIDASI |
| ṣ-l-w | ṣalāh | 2:83:20 | sesi ini (QAC menyatakan ṣ-l-w; diperdebatkan) | **DRAF** |
| ʾ-t-y | ātā (bentuk IV) | 2:83:21; 2:85:16 | dossier 2:51–55 (2:53:2); 2:61–65 (2:63:9) | TERVALIDASI |
| z-k-w | zakāh | 2:83:22 | sesi ini | TERVALIDASI |
| w-l-y | tawallā (bentuk V) | 2:83:24 | sesi ini | TERVALIDASI |
| q-l-l | qalīl | 2:83:26 | dossier 2:76–80 (2:79:15) | TERVALIDASI |
| ʿ-r-ḍ | muʿriḍ (ism fāʿil bentuk IV) | 2:83:29 | sesi ini | TERVALIDASI |
| s-f-k | safaka | 2:84:5 | sesi ini | TERVALIDASI |
| d-m-w | dam (jamak *dimā'*) | 2:84:6 | sesi ini | TERVALIDASI |
| kh-r-j | akhraja (bentuk IV) | 2:84:8; 2:85:6, 22 | dossier 2:61–65 (2:61:12); 2:71–75 (2:72:7) | TERVALIDASI |
| n-f-s | nafs | 2:84:9; 2:85:5 | sesi ini (2:84:9) | TERVALIDASI |
| d-w-r | dār (jamak *diyār*) | 2:84:11; 2:85:10 | sesi ini (2:84:11) | TERVALIDASI |
| q-r-r | aqarra (bentuk IV) | 2:84:13 | sesi ini | TERVALIDASI |
| sh-h-d | shahida | 2:84:15 | sesi ini | TERVALIDASI |
| q-t-l | qatala | 2:85:4 | dossier 2:51–55 (2:54:14); 2:61–65 (2:61:51) | TERVALIDASI |
| f-r-q | farīq | 2:85:7 | sesi ini | TERVALIDASI |
| ẓ-h-r | taẓāhara (bentuk VI) | 2:85:11 | sesi ini | TERVALIDASI |
| ʾ-th-m | ithm | 2:85:13 | sesi ini | TERVALIDASI |
| ʿ-d-w | ʿudwān | 2:85:14 | sesi ini | TERVALIDASI |
| ʾ-s-r | asīr (jamak *usārā*) | 2:85:17 | sesi ini | TERVALIDASI |
| f-d-y | fādā (bentuk III) | 2:85:18 | sesi ini | TERVALIDASI |
| ḥ-r-m | muḥarram (ism mafʿūl bentuk II) | 2:85:20 | sesi ini | TERVALIDASI |
| k-t-b | kitāb | 2:85:25 | dossier 2:76–80 (2:78:5; 2:79:3, 4, 19) | TERVALIDASI |
| b-ʿ-ḍ | baʿḍ | 2:85:24, 27 | dossier 2:76–80 (2:76:9, 11) | TERVALIDASI |
| k-f-r | kafara | 2:85:26 | dossier 2:61–65 (2:61:48) | TERVALIDASI |
| j-z-y | jazā' | 2:85:29 | sesi ini | TERVALIDASI |
| f-ʿ-l | faʿala | 2:85:31 | dossier 2:66–70 (2:68:21); 2:71–75 (2:71:24) | TERVALIDASI |
| kh-z-y | khizy | 2:85:35 | — (tidak ada; halaman 429) | **DRAF** |
| ḥ-y-y | ḥayāh | 2:85:37 | dossier 2:46–50 (2:49:11); 2:71–75 (2:73:5) | TERVALIDASI |
| d-n-w | dunyā | 2:85:38 | dossier 2:61–65 (2:61:27) | TERVALIDASI |
| y-w-m | yawm | 2:85:39 | sesi ini (QAC menyatakan y-w-m; klasifikasi DRAF) | **DRAF** |
| r-d-d | radda | 2:85:41 | — (tidak ada) | **DRAF** |
| sh-d-d | ashadd (ism tafḍīl) | 2:85:43 | dossier 2:71–75 (2:74:10) | TERVALIDASI |
| ʿ-dh-b | ʿadhāb | 2:85:44 | dossier 2:46–50 (2:49:8) | TERVALIDASI |
| gh-f-l | ghāfil (ism fāʿil) | 2:85:47 | dossier 2:71–75 (2:74:35) | TERVALIDASI |

**DRAF akar (7 akar + 1 lema tanpa akar):**

1. **a-l-h — *Allāh* (2:83:9, 2:85:46): DRAF karena akar diperdebatkan**
   (standar §3, warisan dari dossier Al-Fatihah/2:1–5). QAC menetapkan
   akar ʾ-l-h; karena perdebatan menyangkut akar itu sendiri, status
   DRAF wajib.
2. **n-w-s — *an-nās* (2:83:17): DRAF karena akar diperdebatkan**
   (standar §3). Halaman morfologi QAC 2:83:17 dibuka sesi ini dan
   menyatakan akar *nūn wāw sīn* — tetapi asal-usul *nās* diperselisihkan
   (n-w-s vs ʾ-n-s), sehingga status DRAF wajib.
3. **ṣ-l-w — *aṣ-ṣalāh* (2:83:20): DRAF karena akar diperdebatkan**
   (standar §3). Halaman morfologi QAC 2:83:20 dibuka sesi ini dan
   menyatakan akar *ṣād lām wāw*; status DRAF mengikuti standar.
4. **y-w-m — *yawma* (2:85:39): DRAF klasifikasi ẓarf (baru).**
   Halaman morfologi QAC 2:85:39 dibuka sesi ini dan menyatakan:
   "The time adverb's triliteral root is *yā wāw mīm*". Akarnya
   terverifikasi dari QAC, tetapi klasifikasinya (ẓarf = berkonten
   atau fungsi) adalah pertanyaan terbuka tingkat standar (M-06) —
   berkas ini TIDAK memutuskan. Bila standar memutuskan ẓarf =
   fungsi, hitungan berubah menjadi 72 berkonten, 42 fungsi, 56 akar
   (kurang y-w-m), total token tetap 116.
5. **— — *dhī* (2:83:12): DRAF baru, QAC tidak menetapkan akar.**
   Halaman morfologi QAC 2:83:12 dibuka sesi ini: tidak ada kalimat
   akar dan tidak ada tautan kamus — mengikuti preseden M-03 dossier
   2:76–80 (*wayl*). Jangan klaim akar dh-w-y sebagai TERVALIDASI
   sebelum ada bukti QAC atau keputusan validasi manusia.
6. **ṣ-ḥ-b — *aṣḥāb* (2:81:9, 2:82:6): DRAF baru, akar belum
   terverifikasi sesi ini.** Halaman morfologi kedua lokus tidak dibuka
   (batas laju 429, M-05) dan tidak ada saksi verifikasi pada
   dossier/anotasi 2:46–80 — dossier 2:36–40 sendiri mencatat ṣ-ḥ-b
   sebagai DRAF karena 429, bukan perdebatan leksikal. Perlu pemuatan
   ulang halaman morfologi di sesi berikutnya.
7. **kh-z-y — *khizy* (2:85:35): DRAF baru, akar belum terverifikasi
   sesi ini.** Halaman morfologi QAC 2:85:35 gagal dimuat (429
   upstream, M-05). Satu-satunya lokus akar ini pada rentang ini.
   Perlu pemuatan ulang halaman morfologi di sesi berikutnya.
8. **r-d-d — *yuraddūna* (2:85:41): DRAF baru, akar belum
   terverifikasi sesi ini.** Halaman morfologi lokus ini tidak dibuka
   (batas laju 429, M-05) dan akar ini tidak muncul pada
   dossier/anotasi 2:46–80. Bentuk (muḍāriʿ mabnī majhūl 3mp)
   terkonfirmasi dari halaman word-by-word; kalimat akar QAC-nya
   belum. Perlu pemuatan ulang halaman morfologi di sesi berikutnya.

**Token fungsi — tanpa akar (41 token, bukan DRAF):** 2:81 (6): *balā,
man, bihi, fa-ulāika, hum, fīhā*; 2:82 (4): *wa-alladhīna, ulāika,
hum, fīhā*; 2:83 (7): *wa-idh, lā, illā* ×2, *thumma, minkum,
wa-antum*; 2:84 (6): *wa-idh, lā, walā, min, thumma, wa-antum*;
2:85 (18): *thumma, antum, hāulāi, minkum, min, ʿalayhim, wa-in,
wahuwa, ʿalaykum, famā, man, dhālika, minkum, illā, fī, wamā, ilā,
ʿammā*.
**Nama diri — tanpa akar (2 token):** *al-jannah* (2:82:7, QAC: PN)
dan *Isrā'īl* (2:83:5, QAC: PN, mamnūʿ min aṣ-ṣarf). Lafaz
al-jalālah dihitung berkonten dengan akar DRAF warisan, seperti pada
dossier-dossier sebelumnya. Kontrol: 73 + 41 + 2 = 116 ✓; per ayat:
2:81: 7 + 6 + 0 = 13 ✓; 2:82: 5 + 4 + 1 = 10 ✓; 2:83: 21 + 7 + 1 =
29 ✓; 2:84: 9 + 6 + 0 = 15 ✓; 2:85: 31 + 18 + 0 = 49 ✓.

### §4.8 — Catatan morfologi dan iʿrab yang memengaruhi makna

- **Catatan ẓarf per lokus (M-06 — jawaban atas pertanyaan standar
  terbuka dossier 2:76–80):**
  - 2:83:1 *wa-idh* — QAC: T (time adverb). Halaman morfologi dibuka
    sesi ini: **tidak menyatakan akar** (tidak ada kalimat akar,
    tidak ada tautan kamus). Dihitung fungsi, tanpa akar.
  - 2:84:1 *wa-idh* — QAC: T (time adverb). Halaman morfologi dibuka
    sesi ini: **tidak menyatakan akar**. Dihitung fungsi, tanpa akar.
  - 2:85:39 *wa-yawma* — QAC: T (accusative masculine time adverb).
    Halaman morfologi dibuka sesi ini dan menyatakan akar
    **y-w-m** ("The time adverb's triliteral root is *yā wāw mīm*").
    Dihitung berkonten dengan akar y-w-m, tetapi klasifikasinya
    ditandai **DRAF** (pertanyaan terbuka, menunggu validasi manusia).
  - Tidak ada ẓarf lain pada rentang ini: *ʿinda*, *fawqa*, *bayna*,
    *khalfa*, *haythu* tidak muncul di 2:81–85. **Tidak ada
    generalisasi per kelas kata**: *idh* (tanpa akar) dan *yawma*
    (berakar) diperlakukan berbeda karena bukti QAC per lokus yang
    berbeda — persis seperti yang diminta penugasan.
- **Bentuk kata:** bentuk II — *muḥarramun* (2:85:20, ism mafʿūl,
  satu-satunya bentuk II pada rentang ini); bentuk III — *tufādūhum*
  (2:85:18, satu-satunya bentuk III); bentuk IV — *āmanū* (2:82:2),
  *aḥāṭat* (2:81:5), *iḥsānan* (2:83:11), *aqīmū* (2:83:19), *ātū*
  (2:83:21), *muʿriḍūna* (2:83:29), *tukhrijūna* (2:84:8, 2:85:6),
  *aqrartum* (2:84:13), *tu'minūna* (2:85:23), *ikhrājuhum*
  (2:85:22, maṣdar); bentuk V — *tawallaytum* (2:83:24,
  satu-satunya bentuk V); bentuk VI — *taẓāharūna* (2:85:11,
  satu-satunya bentuk VI — pertama pada rentang anotasi 2:46–85;
  dossier 2:1–45 tidak diperiksa ulang sesi ini). **Tidak ada bentuk
  VII, IX, atau X** pada rentang ini.
- **Ism fāʿil (6):** *khālidūna* (2:81:13, 2:82:10), *ṣāliḥāti*
  (2:82:4), *muʿriḍūna* (2:83:29), *ghāfil* (2:85:47, dengan *bi*
  zā'idah). **Ism mafʿūl (1):** *muḥarramun* (2:85:20, bentuk II).
  **Ism tafḍīl (1):** *ashaddi* (2:85:43). **Maṣdar (3):**
  *iḥsānan* (2:83:11, bentuk IV), *ikhrājuhum* (2:85:22, bentuk IV).
- **Dua penutup sejajar *hum fīhā khālidūn* (2:81:11–13 dan
  2:82:8–10):** frasa penutup yang identik untuk dua nasib berlawanan
  — penghuni neraka (2:81) dan penghuni surga (2:82). *khālidūna*
  memakai akar kh-l-d yang sama; simetri ini hilang bila kedua ayat
  dibaca terpisah.
- **Syarat *man kasaba… fa-ulāika* (2:81:2–8):** *man* syarat dengan
  fiʿl māḍī (*kasaba*, *aḥāṭat*) dan jawāb dibuka fā' (*fa-ulāika*).
  Fāʿil *aḥāṭat* (3fs) adalah *khaṭī'atuhū* — dosanya yang meliputi
  dia, bukan dia yang meliputi dosanya; subjek-objeknya terbalik dari
  dugaan pertama, sejajar pola *tamassanā n-nār* (2:80:3–4).
- **Dua *wa-idh akhadhnā mīthāq* sejajar (2:83:1–3 dan 2:84:1–3):**
  pembuka yang sama untuk dua perjanjian berbeda — 2:83 perjanjian
  dengan Banī Isrā'īl (isi: tauhid, bakti orang tua/kerabat/yatim/
  miskin, ucapan baik, salat, zakat), 2:84 perjanjian dengan "kamu"
  (isi: jangan menumpahkan darah, jangan mengusir). *mīthāqakum*
  (2:84:3) memakai ḍamīr *-kum* yang tidak ada pada *mīthāqa*
  (2:83:3).
- **Perintah jamak (5):** *qūlū* (2:83:16), *aqīmū* (2:83:19),
  *ātū* (2:83:21) — ketiganya isi perjanjian 2:83 — bandingkan satu
  perintah tunggal *qul* pada 2:80. Tidak ada perintah pada 2:81,
  2:82, 2:84, 2:85.
- **Syarat *wa-in ya'tūkum… tufādūhum* (2:85:15–18):** protasis
  *ya'tūkum usārā* (mereka datang sebagai tawanan) dijawab
  *tufādūhum* (kamu menebus mereka) — lalu disanggah *wa-huwa
  muḥarramun ʿalaykum ikhrājuhum* (padahal pengusiran mereka
  diharamkan atas kamu): menebus tawanan yang mereka usir sendiri
  adalah kontradiksi yang disorot ayat.
- **Pertanyaan retoris *a-fa-tu'minūna bi-baʿḍi l-kitābi wa-takfurūna
  bi-baʿḍin* (2:85:23–27):** *bi-baʿḍi* diulang dua kali dengan akar
  b-ʿ-ḍ yang sama — beriman kepada sebagian, kufur kepada sebagian
  (yang lain). *famā jazā'u man yafʿalu dhālika… illā khizyun*
  (2:85:28–35) memakai *mā* nāfiyah bimanzilah *laysa* dengan
  *illā* ḥaṣr, sejajar struktur 2:83:6–8 (*lā taʿbudūna illā llāh*).
- **Mabnī majhūl (1):** *yuraddūna* (2:85:41, r-d-d, DRAF) — mereka
  "dikembalikan" kepada azab yang paling keras; pelakunya tidak
  disebut.
- **Dual (1):** *al-wālidayni* (2:83:10, w-l-d) — satu-satunya dual
  pada rentang ini (dual terakhir *yadayhā* pada 2:66:5, lalu tidak
  ada dual pada 2:76–80). **Mamnūʿ min aṣ-ṣarf (1):** *Isrā'īl*
  (2:83:5, majrūr dengan fatḥah).
- **Ulangan dan gema kosakata dalam Juz 1:** *aṣḥābu n-nār / aṣḥābu
  l-jannah* (2:81:9–10, 2:82:6–7) menggemakan 2:39 (*aṣḥābu n-nār*);
  *lan tamassanā n-nār*-nya 2:80 dijawab *balā* (2:81:1); *mīthāq*
  mengulang 2:63:3; *thamanan qalīlan* (2:79) bergema dalam
  *tufādūhum* (2:85:18, tebusan); *wa-mā llāhu bi-ghāfilin ʿammā
  taʿmalūn* (2:85:45–49) mengulang penutup 2:74:35–37 dan 2:77
  (*anna llāha yaʿlamu*). *kh-r-j* muncul 3× (2:84:8; 2:85:6, 22) —
  pengusiran yang dilarang (2:84) menjadi pengusiran yang dilakukan
  (2:85). *n-f-s* muncul 2× (2:84:9; 2:85:5) — "dirimu" yang tidak
  boleh diusir menjadi "dirimu" yang dibunuh.

### §4.9 — Kemunculan pertama dalam urutan mushaf (menurut berkas anotasi 2:46–80; DRAF bila dipakai di prototipe — M-10)

Akar baru pada rentang ini (tidak muncul pada anotasi 2:46–80):
*w-l-d* (*wālid*, 2:83:10); *q-r-b* (*qurbā*, 2:83:13); *y-t-m*
(*yatīm*, 2:83:14); *z-k-w* (*zakāh*, 2:83:22); *ʿ-r-ḍ* (*muʿriḍ*,
2:83:29); *s-f-k* (*safaka*, 2:84:5); *d-m-w* (*dam*, 2:84:6);
*q-r-r* (*aqarra*, 2:84:13); *ẓ-h-r* (*taẓāhara* bentuk VI, 2:85:11);
*ʾ-th-m* (*ithm*, 2:85:13); *ʾ-s-r* (*usārā*, 2:85:17); *f-d-y*
(*fādā* bentuk III, 2:85:18); *ḥ-r-m* (*muḥarram*, 2:85:20);
*kh-z-y* (*khizy*, 2:85:35, DRAF); *r-d-d* (*radda*, 2:85:41, DRAF);
*ḥ-w-ṭ* (*aḥāṭa* bentuk IV, 2:81:5). Lema tanpa akar *dhī* (2:83:12)
juga baru. Enam belas akar baru + 1 lema tanpa akar.

Akar lain pada rentang ini sudah muncul sebelumnya: *k-s-b* (2:79);
*s-w-ʾ* (2:49, *sū'*); *kh-ṭ-ʾ* (2:58, *khaṭāyā*); *ṣ-ḥ-b* (disebut
pada dossier 2:36–40, DRAF karena 429); *n-w-r* (2:24); *kh-l-d*
(2:25/2:36–40); *ʾ-m-n* (sejak 2:3); *ʿ-m-l* (2:62); *ṣ-l-ḥ*
(2:62); *ʾ-kh-dh* (2:51); *w-th-q* (2:63); *b-n-y* (2:36–40);
*ʿ-b-d* (2:21); *a-l-h* (sejak 1:1); *ḥ-s-n* (2:58); *q-w-l*
(sejak 2:11); *n-w-s* (2:36–40, DRAF); *q-w-m* (2:54); *ṣ-l-w*
(sejak 2:3); *ʾ-t-y* (2:53); *w-l-y* (2:64); *q-l-l* (2:41);
*s-k-n* (2:61, *maskanah*); *f-r-q* (2:50); *ʿ-d-w* (2:61);
*k-t-b* (sejak 2:2); *b-ʿ-ḍ* (2:26, 2:36); *k-f-r* (sejak 2:6);
*j-z-y* (2:48); *f-ʿ-l* (2:68); *ḥ-y-y* (2:49); *d-n-w* (2:61,
*adnā*); *y-w-m* (sejak 2:8); *sh-d-d* (2:74); *ʿ-dh-b* (2:49);
*gh-f-l* (2:74); *kh-r-j* (2:61); *n-f-s* (2:36–40); *d-w-r*
(2:36–40); *sh-h-d* (2:36–40).

## §5 — Perbandingan tafsir (Hamka / Quraish Shihab / Kemenag)

Sumber yang dibaca langsung pada sesi ini: Hamka, *Tafsir Al-Azhar*
Jilid 1 (pemindaian, academia.edu, edisi lux Pustaka Nasional);
Quraish Shihab, *Tafsir Al-Mishbah* Jilid 1 (pemindaian, Kelompok V–VI);
Kemenag, *Al-Qur'an dan Tafsirnya* (tahlili, via aplikita.com) dan
*Al-Qur'an dan Tafsirnya* (ringkas/wajiz, via litequran.net dan
app.santrionline.com). Ringkasan ditulis dengan kata-kata sendiri,
bukan kutipan panjang; makna leksikal dipisah dari identifikasi tafsir
berlabel nama tafsirnya.

### §5.1 — Makna leksikal kata kunci (dipisah dari identifikasi tafsir)

- **2:81** — *Balā* (b-l-y): bukan demikian / tidak begitu — kata
  bantahan yang membatalkan sangkaan sebelumnya. *Man kasaba*
  (k-s-b): barangsiapa mengusahakan/memperoleh — *kasaba* biasanya
  dipakai untuk perolehan yang menguntungkan; lihat §9 butir 1.
  *Sayyi'ah* (s-w-'): keburukan, dosa. *Aḥāṭat bihi khaṭī'atuhu*
  (ḥ-w-ṭ; kh-ṭ-'): dosanya telah melingkungi/mengepungnya.
  *Aṣḥāb an-nār*: penghuni neraka. *Khālidūn* (kh-l-d): kekal.
- **2:82** — *Āmanū* (ʾ-m-n): beriman. *ʿAmilū aṣ-ṣāliḥāt*
  (ʿ-m-l; ṣ-l-ḥ): mengerjakan amal-amal saleh/kebajikan.
  *Aṣḥāb al-jannah*: penghuni surga.
- **2:83** — *Mīthāq* (w-th-q): perjanjian yang teguh/kuat.
  *Lā taʿbudūn illā Allāh* (ʿ-b-d): kamu tidak menyembah selain
  Allah — berbentuk berita, bukan larangan tegas; lihat §9 butir 3.
  *Bi-l-wālidayn iḥsānan* (ḥ-s-n): berbuat baik (ihsan) kepada kedua
  orang tua. *Dhī al-qurbā* (q-r-b): kerabat. *Al-yatāmā*
  (y-t-m): anak-anak yatim. *Al-masākīn* (s-k-n): orang-orang miskin.
  *Qūlū li-n-nās ḥusnan* (ḥ-s-n): ucapkanlah kata-kata yang baik
  kepada manusia. *Aqīmū aṣ-ṣalāh; ātū az-zakāh*: laksanakan salat;
  tunaikan zakat. *Tawallaytum* (w-l-y): kemudian kamu berpaling.
  *Muʿriḍūn* (ʿ-r-ḍ): orang-orang yang berpaling/membangkang.
- **2:84** — *Lā tasfikūn dimā'akum* (s-f-k; d-m-w): kamu tidak
  menumpahkan darahmu. *Wa lā tukhrijūn anfusakum min diyārikum*
  (kh-r-j; d-y-r): dan tidak mengusir dirimu (saudaramu sebangsa)
  dari kampung halamanmu. *Aqrartum* (q-r-r): kemudian kamu berikrar
  (mengakui). *Wa antum tasyhadūn* (sh-h-d): sedang kamu
  menyaksikannya/mempersaksikannya; lihat §9 butir 5.
- **2:85** — *Taqtulūn anfusakum* (q-t-l): kamu membunuh dirimu
  (sesamamu). *Tukhrijūn farīqan minkum min diyārihim*: mengusir
  segolongan darimu dari kampung halamannya. *Taẓāharūn ʿalayhim*
  (ẓ-h-r): kamu saling membantu (menghadapi) mereka. *Bi-l-ithm
  wa-l-ʿudwān* (ʾ-th-m; ʿ-d-w): dengan dosa dan permusuhan/agresi.
  *Usārā* (ʾ-s-r): tawanan. *Tufādūhum* (f-d-y): kamu tebus mereka.
  *Wa huwa muḥarram ʿalaykum ikhrājuhum* (ḥ-r-m; kh-r-j): padahal
  mengusir mereka itu terlarang bagimu. *A-fa-tu'minūna bi-baʿḍ
  al-kitāb wa takfurūna bi-baʿḍ* (ʾ-m-n; k-f-r): apakah kamu beriman
  kepada sebagian Kitab dan ingkar terhadap sebagian yang lain.
  *Khizy* (kh-z-y): kenistaan/kehinaan. *Asyadd al-ʿadhāb*: azab
  yang paling berat. *Wa mā Allāh bi-ghāfil ʿammā taʿmalūn*
  (gh-f-l): Allah tidak lengah terhadap apa yang kamu kerjakan.

### §5.2 — QS 2:81–82 — Bantahan klaim neraka beberapa hari: tolok ukur neraka dan surga

- **Arab (Tanzil Utsmani v1.1), 2:81:** بَلَىٰ مَن كَسَبَ سَيِّئَةً وَأَحَٰطَتْ بِهِۦ خَطِيٓـَٔتُهُۥ فَأُو۟لَٰٓئِكَ أَصْحَٰبُ ٱلنَّارِ ۖ هُمْ فِيهَا خَٰلِدُونَ
- **Arab (Tanzil Utsmani v1.1), 2:82:** وَٱلَّذِينَ ءَامَنُوا۟ وَعَمِلُوا۟ ٱلصَّٰلِحَٰتِ أُو۟لَٰٓئِكَ أَصْحَٰبُ ٱلْجَنَّةِ ۖ هُمْ فِيهَا خَٰلِدُونَ
- **Terjemahan Indonesia (Kemenag 2019, aplikita.com), 2:81:** "Bukan demikian! Siapa yang berbuat keburukan dan dosanya telah menenggelamkannya, mereka itulah penghuni neraka. Mereka kekal di dalamnya."
- **Terjemahan Indonesia (Kemenag 2019, aplikita.com), 2:82:** "Adapun orang-orang yang beriman dan beramal saleh, mereka itulah penghuni surga. Mereka kekal di dalamnya."

**Hamka** (teks langsung, pemindaian *Tafsir Al-Azhar* Jilid 1,
hlm. 232 menurut pemindaian): bantahan Allah adalah keras —
"Tidak begitu!" (pangkal ayat 81). Yang sebenarnya: barangsiapa
berusaha jahat, sedang dosanya telah meliputinya. Orang yang
usahanya selalu jahat, tidak ada lagi nilai yang baik, dan dosa
telah mencengkeram mereka meliputi mereka, sehingga tidak ada lagi
upaya mereka melepaskan diri daripadanya. "Maka mereka itu adalah
penghuni neraka." Peraturan itu berlaku sekalian manusia, sebab
dikatakan barangsiapa — tidak peduli apakah dia mengaku Yahudi,
Nasrani atau Islam. "Mereka akan kekal di dalamnya" (ujung ayat
81). Keadilan dan hukum Ilahi berlaku buat semua orang. Di sini
disebut dua hal yang menyebabkan kekal di neraka: pertama,
kejahatan sudah menjadi usaha; kedua, kesalahan itu sudah mengepung
dan meliputi diri, sehingga tidak ada lagi jalan keluar dari
kepungan kejahatan (frasa OCR "Tidak ada kekerasan hati lagi buat
membebaskan diri" — garbled, D-14). Dan puncak dari segala
kejahatan ialah mempersekutukan Tuhan dengan yang lain. Segala dosa
pangkalnya ialah karena mempersekutukan Tuhan — di antaranya ialah
mempersekutukan Tuhan dengan hawa nafsu dan dengan syaitan.
Sebaliknya: "Dan orang-orang yang beriman dan beramal sholih-sholih,
mereka itu adalah penghuni syurga; mereka pun akan kekal di
dalamnya" (ayat 82). Tidak pandang apakah dia Yahudi, atau Nasrani
atau Islam — sebagai yang telah diterangkan pada ayat 62 yang lalu.
Lalu Hamka menariknya ke kaum Muslimin: dapatkah kita tertegun
sejenak memikirkan ayat ini? Yang sebab turunnya ialah Bani Israil
di Madinah, tetapi ayatnya telah terlukis tetap di dalam al-Qur'an;
siapa yang membaca ayat ini sekarang, apakah kita atau Bani Israil?
Bagaimana orang yang mengaku dirinya Islam atau keturunan Islam,
tetapi seluruh usaha hidupnya dipengaruhi oleh nafsu-nafsu jahat,
dan dia tidak lagi dapat membebaskan diri dari kepungan dosa?
Bagaimana dengan orang yang berkeyakinan apabila dia membaca
*Qul Huwallahu Ahad* 1.000 kali atau membaca Syahadat 10.000 kali,
atau membaca Surah Yasin malam Jum'at, atau membaca Ayat Kursi
seketika akan tidur, dijamin pasti masuk syurga? Kelak kita akan
berjumpa dengan ayat 2:214 (OCR pemindaian membaca "274" — D-12)
yang berkata bahwa jangan mengira-ngira mudah saja masuk ke dalam
syurga, sebelum sanggup menderita sebagai yang diderita oleh
orang-orang yang dahulu-dahulu — ditimpa berbagai kesulitan,
kesukaran, kemelaratan, sampai digoncangkan oleh berbagai cobaan,
sehingga Rasul dan orang-orang yang beriman sampai mengeluh memohon
kepada Tuhan, mana pertolongan yang telah dijanjikan. Dengan
demikian orang diuji, dan jika lulus ujian itu baru masuk syurga.
Mengapa kamu sangka masuk syurga hanya dengan membaca
*Qul Huwallahu Ahad* sekian ratus kali? Bahkan ada pula yang
berkata bahwa kita orang Islam tidak akan lama dalam neraka —
persis sebagai kata orang Yahudi itu. Apakah sudah ada janji kita
dengan Tuhan dalam perkara ini? Atau apakah kita bercakap dengan
tidak berpengalaman, dan membicarakan soal Allah tidak dengan
pengetahuan?

**Quraish Shihab (Al-Mishbah)** (teks langsung, Jilid 1, Kelompok V
ayat 81–82, hlm. 245–246 menurut pemindaian): sebenarnya tidak ada
janji dari Allah. Bukan juga karena mereka tidak tahu. Sumber
masalahnya adalah sikap pemutarbalikan mereka. Tetapi yang benar
adalah barangsiapa berbuat dosa, yakni mempersekutukan Allah, dan
ia diliputi oleh dosanya, sehingga seluruh segi kehidupannya tidak
mengandung sedikit ganjaran pun akibat ketiadaan iman kepada Allah,
maka mereka itulah penghuni neraka dan mereka kekal di dalamnya.
Dan orang-orang yang beriman dengan iman yang benar sebagaimana
diajarkan oleh nabi-nabi mereka serta beramal saleh sesuai dengan
tuntunan Allah dan rasul, maka mereka itu penghuni surga dan mereka
juga kekal di dalamnya. Firman-Nya *kasaba sayyi'atan* (berbuat
dosa): biasanya kata *kasaba* digunakan untuk perolehan atau
perbuatan yang menguntungkan, atau untuk sesuatu yang bermanfaat
buat pelakunya (lihat uraian tentang hal ini pada QS. al-Baqarah
2:286). Jika demikian, redaksi ini mengisyaratkan bahwa dosa-dosa
yang mereka lakukan itu telah meresap dalam jiwa mereka, sehingga
mereka melakukannya dengan mudah dan menganggapnya suatu perolehan
yang menguntungkan. Ini adalah ulah setan yang memperindah
keburukan di mata orang-orang durhaka. Mereka yang keadaannya
seperti itu, lebih jauh dilukiskan ayat di atas sebagai telah
diliputi oleh dosanya. Firman-Nya *aḥāṭat bihi khaṭī'atuhu* (ia
telah diliputi oleh dosanya): ia berada dalam satu lingkaran yang
menjadikan ia tidak dapat melepaskan diri, dan tidak pula terdapat
dalam aktivitasnya sesuatu yang dapat diberi ganjaran. Atas dasar
ini sekian banyak ulama memahaminya dalam arti yang bersangkutan
tidak memiliki iman dan hidup dalam kekufuran — karena hanya
kekufuran yang menjadikan seluruh amal baik, sekalipun, tidak
diterima Allah, berdasar firman-Nya: "Dan Kami hadapi segala amal
yang mereka kerjakan, lalu Kami jadikan amal itu (sia-sia bagaikan)
debu yang berterbangan" (QS. al-Furqan 25:23). Melalui ayat ini
Allah menetapkan tolok ukur pasti, adil, dan berlaku umum tentang
keberadaan di neraka. Nanti di tempat lain kita akan baca tolok
ukur pasti yang sama menyangkut keberadaan di surga. Selanjutnya
ayat-ayat berikutnya mengingatkan semua pihak tentang perjanjian
yang dijalin oleh Allah dengan Bani Isra'il.

**Kemenag (tahlili) 2:81:** pada ayat ini dengan tegas Allah
menyatakan tidak benar sama sekali apa yang mereka katakan itu.
Bahkan api akan membakar diri mereka dan orang-orang lain dalam
waktu yang lama sesuai dengan dosa mereka. Dosa di sini ialah dosa
mempersekutukan Allah. Maka orang yang mempersekutukan Allah dan
orang-orang kafir kekal di dalam neraka. Sebagian ulama berpendapat
bahwa yang dimaksud dengan dosa di sini ialah kesalahan pada
umumnya. Mereka berpendapat bahwa yang dimaksud dengan kekal di
sini ialah mendekam dalam neraka dalam waktu yang lama sampai batas
waktu yang telah dikehendaki Allah. Orang yang berbuat maksiat dan
mengerjakan dosa-dosa besar, dia mendekam di dalam neraka beberapa
lama waktunya, kemudian keluar dari neraka, kapan Allah
menghendakinya. Apabila manusia bertobat dengan jujur atas segala
macam dosa dan meninggalkan dengan sungguh-sungguh dosa-dosanya
itu, maka dirinya tidak akan diliputi oleh kesalahan-kesalahan dan
jiwanya tidak akan berkarat dengan kesalahan-kesalahan itu.

**Kemenag (tahlili) 2:82:** ayat ini menjanjikan kepada orang yang
beramal saleh akan mendapat ganjaran berupa surga. Biasanya ayat
ancaman selalu diikuti dengan ayat janji baik (harapan). Faedahnya
antara lain sebagai berikut: (1) untuk menunjukkan keadilan Ilahi —
bilamana Allah menetapkan azab yang abadi bagi orang yang
terus-menerus dalam kekafiran, maka Allah juga menetapkan pahala
abadi (surga) bagi mereka yang terus-menerus dalam iman; (2) bahwa
janji baik (harapan) dan janji buruk (ancaman) dari Allah itu
menanamkan rasa harap dan cemas yang seimbang ke dalam jiwa orang
mukmin; (3) bahwa Allah dengan janji baik-Nya menunjukkan
kesempurnaan rahmat-Nya dan dengan ancaman-Nya Allah menunjukkan
kesempurnaan keadilan-Nya. Semua orang yang membenarkan Allah dan
Rasul-Nya dan beriman kepada hari akhirat serta mengerjakan
perbuatan baik, menunaikan kewajiban-kewajiban dan menjauhkan diri
dari maksiat, mereka itulah yang pantas masuk surga sebagai balasan
yang setimpal terhadap ketundukan mereka kepada Allah dan
keikhlasan mereka kepada-Nya, baik secara rahasia maupun nyata. Di
dalam ayat ini jelas terbukti bahwa masuk surga itu dikaitkan dengan
iman yang benar dan amal saleh seperti tersebut di dalam hadis:
Nabi saw bersabda kepada Sufyan bin Abdillah as-Saqafi, tatkala
Sufyan bertanya kepada Rasul, "Ya Rasulullah, terangkanlah kepadaku
mengenai Islam, suatu petunjuk yang tidak perlu lagi saya bertanya
tentang hal itu kepada orang lain." Nabi menjawab, "Katakanlah,
saya beriman kepada Allah, kemudian istiqamahlah kamu." (Riwayat
Muslim dari Sufyan bin Abdillah as-Saqafi.)

**Kemenag (ringkas) 2:81 dan 2:82:** kedua ayat memuat teks
gabungan yang sama (bukan uraian tersendiri per ayat): "Sebenarnya
tidak ada janji dari Allah, bukan juga karena mereka tidak tahu.
Sumber masalahnya adalah sikap mereka yang memutarbalikkan
ayat-ayat Allah. Bukan demikian, yang benar adalah barang siapa
berbuat keburukan, yaitu mempersekutukan Allah, dan dosanya telah
menenggelamkannya, yakni ia diliputi oleh dosanya sehingga seluruh
kehidupannya tidak mengandung sedikit pun kebaikan akibat ketiadaan
iman kepada Allah, maka mereka itu penghuni neraka. Mereka kekal di
dalamnya. Sedangkan orang-orang yang beriman dengan benar
sebagaimana diajarkan nabi-nabi mereka dan mengerjakan kebajikan
sesuai tuntunan Allah dan Rasul, maka mereka itu penghuni surga.
Mereka juga kekal di dalamnya." (D-04, D-05: rumusan ini identik
dengan pembuka uraian Al-Mishbah atas 81–82.)

**Pola (2:81–82):** ketiga mufasir sepakat ayat ini bantahan tegas
atas klaim 2:80 dan tolok ukur yang berlaku umum (*barangsiapa*),
dengan *sayyi'ah* yang diliputi dosa diartikan terutama sebagai
syirk. **Hamka** satu-satunya yang merumuskan dua hal yang
menyebabkan kekal di neraka (kejahatan sudah menjadi usaha; dosa
sudah mengepung dan meliputi diri), yang memperluas syirk sampai
kepada mempersekutukan Tuhan dengan hawa nafsu dan syaitan, dan
yang menarik ayat ini menjadi cermin bagi kaum Muslimin — kritik
atas keyakinan dijamin masuk surga dengan hitungan zikir tertentu
dan atas ucapan "orang Islam tidak akan lama dalam neraka" yang
persis seperti kata orang Yahudi; ia merujuk 2:62 (untuk 2:82) dan
2:214 (ujian sebelum surga). **Al-Mishbah** satu-satunya yang
menganalisis kata *kasaba* (perolehan yang menguntungkan — dosa
meresap dalam jiwa, dilakukan dengan mudah, diperindah setan) dan
*aḥāṭat* (lingkaran yang tak dapat dilepaskan, tanpa satu pun
aktivitas yang dapat diberi ganjaran), serta yang mengutip
al-Furqan 25:23 (amal dijadikan debu berterbangan) untuk
menjelaskan mengapa yang diliputi dosa itu dipahami sebagai orang
yang tidak beriman. **Kemenag (tahlili)** satu-satunya yang
mencatat pluralitas internal soal *khulūd*: pendapat utama syirk
→ kekal di neraka, dan pendapat sebagian ulama — dosa di sini
kesalahan pada umumnya, kekal berarti mendekam lama sampai batas
yang dikehendaki Allah, pelaku maksiat/dosa besar keluar kapan
Allah menghendaki, dan tobat yang jujur mencegah diri diliputi
kesalahan. Untuk 2:82, **Kemenag (tahlili)** paling sistematis
(tiga faedah pasangan ancaman–janji; hadis Sufyan tentang iman lalu
istiqamah), **Hamka** paling reflektif (2:62; 2:214), **Al-Mishbah**
paling ringkas — ia menggabungkan 81–82 dalam satu uraian dan
menekankan "iman yang benar sebagaimana diajarkan oleh nabi-nabi
mereka". Lihat §9 butir 1–2.

### §5.3 — QS 2:83 — Perjanjian isi: tauhid, orang tua, kerabat, yatim, miskin, ucapan baik, salat, zakat

- **Arab (Tanzil Utsmani v1.1):** وَإِذْ أَخَذْنَا مِيثَٰقَ بَنِىٓ إِسْرَٰٓءِيلَ لَا تَعْبُدُونَ إِلَّا ٱللَّهَ وَبِٱلْوَٰلِدَيْنِ إِحْسَانًا وَذِى ٱلْقُرْبَىٰ وَٱلْيَتَٰمَىٰ وَٱلْمَسَٰكِينِ وَقُولُوا۟ لِلنَّاسِ حُسْنًا وَأَقِيمُوا۟ ٱلصَّلَوٰةَ وَءَاتُوا۟ ٱلزَّكَوٰةَ ثُمَّ تَوَلَّيْتُمْ إِلَّا قَلِيلًا مِّنكُمْ وَأَنتُم مُّعْرِضُونَ
- **Terjemahan Indonesia (Kemenag 2019, aplikita.com):** "(Ingatlah) ketika Kami mengambil perjanjian dari Bani Israil, "Janganlah kamu menyembah selain Allah, dan berbuatbaiklah kepada kedua orang tua, kerabat, anak-anak yatim, dan orang-orang miskin. Selain itu, bertutur katalah yang baik kepada manusia, laksanakanlah salat, dan tunaikanlah zakat." Akan tetapi, kamu berpaling (mengingkarinya), kecuali sebagian kecil darimu, dan kamu (masih menjadi) pembangkang."

**Hamka** (teks langsung, pemindaian *Tafsir Al-Azhar* Jilid 1,
hlm. 232–234 menurut pemindaian): diingatkan lagi janji Bani
Israil dengan Allah yang sehendaknya mereka pegang teguh, tetapi
telah mereka mungkiri. Adapun ayat ini sudah khusus dihadapkan
kepada Rasulullah saw sendiri, untuk mengetahui betapa janji itu
telah diikat dengan mereka, supaya Rasulullah saw lebih mengetahui
lagi betapa telah jauhnya mereka sekarang daripada janji itu.
"Dan (ingatlah) tatkala Kami membuat janji dengan Bani Israil,
supaya jangan mereka menyembah melainkan kepada Allah" (pangkal
ayat 83). Inilah pokok pertama janji, dipusatkan kepada Tauhid,
yang sampai sekarang masih terpancang dengan teguhnya dalam yang
dinamai Hukum Sepuluh di dalam Taurat. "Dan terhadap kedua
ibu-bapa hendaklah berbuat baik." Inilah janji yang kedua; yakni
sesudah menyembah Allah hendaklah berkhidmat, berbuat baik kepada
kedua ibu-bapa. Karena dengan rahmat dan kurnia Allah, kedua
ibu-bapa telah menumpahkan kasih kepada anak, mendidik dan
mengasuh — terutama di waktu belum dewasa, tidaklah sanggup si anak
menempuh hidup dalam dunia ini kalau tidaklah kasih-sayang
dianugerahkan Allah kepada ayah dan bunda. "Dan juga kepada
keluarga yang hampir" — yaitu saudara, paman, saudara ayah dan
saudara ibu, nenek laki-laki dan nenek perempuan, pendeknya semua
yang bertali darah. Di bawah perlindungan Allah, seorang anak telah
hidup dalam asuhan ibu-bapa, di dalam rumahtangga yang berbahagia.
Dan rumahtangga itu tali-bertali dengan keluarga yang lain,
sehingga timbullah kekeluargaan besar, yang berupa suku, kabilah
dan kaum. Maka tidaklah bisa seorang hidup sendiri dan hidup hanya
dengan ibu-bapa atau dengan anak dan isteri saja. Semua ada
pertaliannya. Itulah yang membentuk masyarakat besar, berupa negeri
dan negara. Maka memelihara hubungan yang baik dengan keluarga itu
pun menjadi salah satu janji penting Bani Israil dengan Tuhan.
"Dan anak-anak yatim dan orang-orang miskin." Anak yatim, yakni
anak yang telah kematian ayah di waktu ia masih kecil, hendaklah
pula dikasihi, diperlakukan dengan baik, diasuh dan dididik. Karena
dengan kematian ayahnya, tidaklah sanggup ibunya saja mengasuhnya
sendiri, apatah lagi bila ibu itu telah bersuami yang lain pula.
Seorang yang beragama hendaklah turut memikirkan anak yatim, turut
memelihara dan mendidiknya. Kalau dia menerima waris kekayaan besar
dari ayahnya, maka tolonglah pelihara sehingga kekayaan pusakanya
itu dapat dipergunakannya dengan baik setelah dia dewasa. Apatah
lagi kalau dia miskin; sudilah berkurban buat dia. Orang miskin pun
janganlah sampai dibiarkan melarat. Hendaklah yang kaya memikirkan
nasibnya, menolongnya. Tolonglah usahakan dan carikan jalan supaya
dia dapat berusaha pula melepaskan dirinya dari kemiskinan. "Dan
hendaklah mengucapkan perkataan yang baik kepada sesama manusia."
Maka selain daripada sikap baik kepada ibu-bapa, kaum keluarga,
anak-yatim dan fakir-miskin, bercakaplah yang baik kepada sesama
manusia. Bercakap yang baik bukanlah berarti bermulut manis saja.
Itulah sebagian dari yang baik. Tetapi yang baik adalah lebih sangat
luas dari itu. Hendaklah menanam jasa kepada sesama manusia, memberi
nasihat dan pengajaran; amar ma'ruf, nahi munkar. Menyuruh berbuat
baik, melarang berbuat munkar, menegur mana yang salah. Kalau sudah
nampak perbuatan yang salah, jangan didiamkan saja, tetapi tegurlah
dengan pantas. Yang berpengalaman hendaklah mengajar yang bodoh.
Yang kurang ilmu hendaklah menuntut kepada yang pandai. Sehingga
bersama-sama mencapai masyarakat yang lebih baik. "Dan dirikanlah
sembahyang." Untuk merapatkan hubungan dengan Tuhan Allah yang
disembah itu, sebab sembahyang adalah ibadat. Sembahyang adalah satu
usaha mematuhkan diri mendekati Tuhan, dan dengan sebab sembahyang
maka segala janji-janji yang tersebut tadi dapatlah dipegang teguh.
"Dan keluarkanlah zakat." Jangan bakhil. Sebab zakat artinya ialah
pembersihan. Membersihkan hati sanubari daripada penyakit bakhil,
membersihkan jiwa daripada diperbudak harta, dan membersihkan
hubungan di antara yang kaya dengan yang miskin, sehingga timbul
kasih-sayang yang mampu atas yang miskin dan timbul pula kasih-sayang
dan cinta yang miskin kepada yang mampu. Hapus rasa benci dari si
kaya dan hilang rasa dendam dari si miskin. Semua itulah janji yang
telah diikat di antara Allah dengan Bani Israil, tercatat di dalam
Kitab Taurat, diperingatkan berulang-ulang oleh Nabi Musa dan Harun
sebelum mereka meninggal dan diteruskan memperingatkannya oleh Nabi
Yusya' seketika dia telah dilantik Tuhan meneruskan pimpinan Bani
Israil setelah kedua Nabi yang berwibawa itu meninggal. Tetapi
"kemudian berpaling kamu" — satu demi satu janji itu kamu mungkiri.
Perintah Allah dilanggar. Dia dipersekutukan dengan yang lain,
kadang-kadang dengan harta dan kekayaan, pangkat dan kedudukan.
Anak-anak telah banyak yang mendurhakai orang tua, kaum keluarga
dekat sudah tidak diperdulikan, sehingga silaturrahmi menjadi
putus. Anak yatim dibiarkan terlantar, fakir-miskin dibiarkan
kelaparan, nasihat-menasihati di antara sesama manusia tidak
diperdulikan lagi, sehingga maksiat memuncak, sembahyang dilalaikan,
zakat tidak keluar. "Kecuali sedikit di antara kamu" — artinya
sebagaimana juga terdapat dalam setiap agama, di antara golongan
durhaka masih ada yang insaf, tetapi sedikit. Katanya tak didengar
orang lagi, malahan kadang-kadang dicemuhkan karena tidak pandai
menyesuaikan diri; "padahal kamu tidak memperdulikan" (ujung ayat
83). Sehingga kebesaran agama itu telah hilang, hanya tinggal
namanya. Inilah yang diperingatkan Tuhan kepada Nabi kita Muhammad
saw, yaitu pada dasarnya agama yang dibawa Nabi Musa kepada Bani
Israil itu adalah agama yang murni dan baik. Tuhan tidak
menyia-nyiakan mereka, segala yang patut dikerjakan sudah dibuat
menjadi janji. Maka jika sekarang, yaitu di zaman ayat turun, Bani
Israil itu banyak yang ingkar, bukanlah karena agama mereka yang
tidak lengkap, tetapi merekalah yang telah meninggalkan segala janji
itu. Niscaya ayat ini pun menjadi kesan pulalah bagi kita ummat
Muhammad. Sebab janji Tuhan dengan Bani Israil itu, janji itu juga
yang diulang kembali dengan kita. Intisari Agama Islam pun adalah
itu: menyembah Allah Yang Tunggal, menghormati ibu-bapa, membela
keluarga, membela anak-yatim dan fakir-miskin, bersikap baik kepada
sesama manusia, sembahyang dan berzakat. Dapatlah kiranya kita
membanding-banding dengan hidup kita sendiri; sudahkah agaknya
peringatan Tuhan tentang Bani Israil ini patut dijadikan peringatan
bagi kita? Apakah bukan kita telah berpaling? Dan hanya tinggal
sedikit yang setia memegang janji? Marilah kita camkan. Supaya
jangan seenaknya saja membawanya untuk Bani Israil, padahal ayatnya
tinggal menjadi pusaka pedoman hidup kita.

**Quraish Shihab (Al-Mishbah)** (teks langsung, Jilid 1, Kelompok VI
ayat 83, hlm. 247–250 menurut pemindaian): ayat ini merupakan
uraian tentang kedurhakaan mereka yang menjadi bukti bahwa mereka
benar-benar — seperti bunyi ayat yang lalu — telah diliputi oleh
dosa mereka masing-masing. Ayat ini memerintahkan: cobalah ingat
dan renungkan keadaan mereka secara umum dan ingat dan renungkan
pula secara khusus ketika Kami Yang Maha Kuasa melalui utusan Kami
mengambil janji dari Bani Isra'il, yaitu bahwa kamu tidak menyembah
sesuatu apa pun dan dalam bentuk apa pun selain Allah Yang Maha
Esa, dan dalam perjanjian itu Kami memerintahkan juga mereka
berbuat baik dalam kehidupan dunia ini kepada ibu bapak dengan
kebaikan yang sempurna, walaupun mereka kafir, demikian juga kaum
kerabat, yakni mereka yang mempunyai hubungan dengan kedua orang
tua, serta kepada anak-anak yatim, yakni mereka yang belum balig
sedang ayahnya telah wafat, juga kepada orang-orang miskin, yakni
mereka yang membutuhkan uluran tangan. Karena tidak semua orang
dapat memberi bantuan kepada yang disebut di atas, maka perintah
tersebut disusul dengan perintah: serta ucapkanlah kata-kata yang
baik kepada manusia seluruhnya, tanpa kecuali. Setelah memerintahkan
hal-hal yang dapat memperkukuh solidaritas mereka, disusulkannya
perintah itu dengan sesuatu yang terpenting dalam hubungan dengan
Allah, yaitu laksanakanlah sebaik mungkin dan berkesinambungan
salat dan tunaikanlah zakat dengan sempurna. Itulah perjanjian yang
mereka sepakati dengan Allah, tetapi ternyata, kemudian kamu wahai
Bani Isra'il tidak memenuhi janji itu, kecuali sebagian kecil dari
kamu, dan kamu selalu berpaling. Firman-Nya *lā taʿbudūna illā
Allāh* (kamu tidak menyembah selain Allah): ada yang menerjemahkan
kalimat ini dengan "janganlah kamu menyembah selain Allah".
Terjemahan itu tidak sesuai dengan redaksi ayat, walau keduanya
sesuai dengan satu qiraat, yaitu *lā taʿbudū illā Allāh*.
Terjemahan penulis mengandung penekanan yang lebih dalam, karena
suatu larangan yang dikemukakan dalam bentuk berita lebih tinggi
penekanannya daripada yang secara tegas berbentuk larangan. Yang
berbentuk berita menunjukkan bahwa ia telah dilaksanakan, sedang
yang berbentuk perintah boleh jadi tidak dilaksanakan. Secara
sedikit rinci hal ini akan diuraikan lebih jauh ketika menjelaskan
QS. al-Baqarah 2:228. Perintah beribadah hanya kepada Allah swt.
disusul dengan perintah berbakti kepada orang tua. Memang,
mengabdi kepada Allah harus ditempatkan pada tempat pertama, karena
Dia adalah sumber wujud manusia dan sumber sarana kehidupannya.
Setelah itu, baru kepada kedua orang tua yang menjadi perantara bagi
kehidupan seseorang serta memeliharanya hingga dapat berdiri
sendiri. Ayat itu dilanjutkan dengan sanak kerabat, karena mereka
berhubungan erat dengan kedua orang tua. Demikian seterusnya ayat
di atas yang menyusun prioritas bakti dan pengabdian. Ketika
menafsirkan QS. al-Baqarah 2:58 penulis telah kemukakan pendapat
al-Harrali tentang makna ihsan. Pendapat lain dikemukakan oleh
ar-Raghib al-Ashfahani. Menurutnya, kata *iḥsān* digunakan untuk
dua hal: pertama, memberi nikmat kepada pihak lain, dan kedua,
perbuatan baik. Karena itu, kata ihsan lebih luas dari sekadar
"memberi nikmat atau nafkah". Maknanya bahkan lebih tinggi dari
kandungan makna "adil", karena adil adalah memperlakukan orang lain
sama dengan perlakuannya kepada diri Anda. Sedangkan ihsan adalah
memperlakukannya lebih baik dari perlakuannya terhadap Anda. Adil
adalah mengambil semua hak Anda dan/atau memberi semua hak orang
lain, sedangkan ihsan adalah memberi lebih banyak daripada yang
harus Anda beri dan mengambil lebih sedikit dari yang seharusnya
Anda ambil. "Engkau dan hartamu adalah untuk (milik) ayahmu
(orang tuamu)" (HR. Abu Daud). Setelah memerintahkan berbuat ihsan
kepada kedua orang tua, kerabat, anak yatim — yakni yang ayahnya
meninggal dan masih belum dewasa — serta orang yang butuh secara
umum, ayat ini melanjutkan uraiannya tentang isi perjanjian Allah
dengan Bani Isra'il, yaitu bahwa mereka juga diperintahkan untuk
mengucapkan kata-kata yang baik, yang dilukiskan oleh ayat ini
dengan kata *ḥusnan*. Kata *ḥusnan* mencakup "segala sesuatu yang
menggembirakan dan disenangi". Ucapan yang disifati seperti itu
adalah ucapan yang kandungannya benar, sesuai dengan pesan yang
akan disampaikan lagi indah, bukan saja redaksinya tetapi juga
kandungannya. Kata ini dapat mencakup perintah berbuat baik dan
larangan berbuat munkar. Bahwa kepada semua orang diperintahkan
untuk mengucapkan yang baik, karena dengan mengucapkan yang baik
akan terjalin hubungan yang harmonis. Apalagi bila disadari bahwa
al-Qur'an memerintahkan manusia untuk berucap yang benar. Bila
suatu ucapan baik dan benar, maka ini pertanda ketulusan dan
kejujuran, sehingga seandainya ucapan itu pun merupakan kebenaran
yang pahit, namun karena disampaikan dengan baik dan bijaksana,
maka diharapkan pesan tersebut akan diterima dengan baik pula oleh
mitra bicara dan pendengarnya. Di samping itu, para leluhur Bani
Isra'il yang hidup pada masa Nabi Muhammad saw itu juga menerima
butir selanjutnya dari perjanjian tersebut, yaitu melaksanakan salat
secara berkesinambungan dan menunaikan zakat dengan sempurna. Anda
lihat bahwa ajaran salat dan zakat telah diwajibkan Allah terhadap
umat-umat terdahulu, termasuk terhadap Bani Isra'il yang dibicarakan
ayat ini. Memang, semua prinsip-prinsip akidah seperti percaya
kepada Allah dan hari Kemudian, para malaikat dan para nabi,
prinsip-prinsip syari'at seperti salat, zakat, puasa dan haji serta
prinsip-prinsip akhlak seperti berbakti kepada kedua orang tua,
berbuat baik kepada yang butuh, serta berucap yang baik dan benar,
semuanya diajarkan oleh nabi-nabi yang diutus Allah sejak Adam as.
hingga Muhammad saw. Bani Isra'il pada mulanya menerima baik
perjanjian itu dan bersedia mengamalkannya. Tetapi kemudian, seperti
bunyi ayat di atas yang ditujukan kepada mereka, kamu tidak memenuhi
janji itu kecuali sebagian kecil dari kamu, dan kamu selalu berpaling.
Terdapat tiga kali kata "kamu" pada penggalan ayat ini. Sebagian
ulama memahami kata "kamu" yang pertama dan kedua ditujukan kepada
leluhur Bani Isra'il yang menerima perjanjian itu. Sedang kata
"kamu" yang ketiga ditujukan kepada mereka yang hidup pada masa Nabi
Muhammad saw. Di atas, sekali lagi terlihat bagaimana al-Qur'an
tidak mengecam mereka semua dengan menekankan bahwa "kecuali
sebagian kecil dari kamu" yang menepati janjinya. Sebagian kecil
itu, sejak dahulu ketika perjanjian dijalin pada zaman Nabi Musa as.,
juga pada masa turunnya al-Qur'an di masa Nabi Muhammad saw., bahkan
hingga kini pun demikian.

**Kemenag (tahlili):** Allah mengingatkan Nabi Muhammad saw, ketika
Dia menetapkan atas Bani Israil akan janji yang harus mereka
penuhi, yaitu bahwa mereka tidak akan menyembah sesuatu selain
Allah. Allah melarang mereka beribadah kepada selain Allah, biarpun
berupa manusia atau berhala dan lain-lain, karena hal itu berarti
mempersekutukan Allah dengan benda-benda tersebut. Menyembah kepada
selain Allah adakalanya dengan perbuatan-perbuatan yang lain yang
berupa mengagungkan sesuatu yang disembah itu. Agama Allah yang
dibawa oleh para utusan-Nya semua menekankan untuk menyembah Allah
yang Maha Esa dan tidak mempersekutukan-Nya dengan suatu apa pun,
seperti firman Allah: "Dan sembahlah Allah dan janganlah kamu
mempersekutukan-Nya dengan sesuatu apa pun" (an-Nisa'/4:36). Janji
dari Bani Israil ini diawali dengan janji memenuhi hak Allah, hak
yang tertinggi dan terbesar, yaitu hanya Dia semata-mata yang berhak
disembah, tidak ada sesuatu pun yang disekutukan dengan Dia. Semua
makhluk diperintahkan menyembah-Nya dan untuk tugas inilah
sebenarnya mereka diciptakan. Sesudah menyebutkan hak Allah, disusul
dengan perintah berbuat kebajikan kepada orang tua, suatu amal
kebajikan yang tertinggi. Karena melalui kedua orang tualah Allah
menciptakan manusia. Allah berfirman: "Dan berbuatbaiklah kepada
kedua orang tua, ..." (an-Nisa'/4:36). Berbuat kebajikan kepada
orang tua ialah dengan mengasihi, memelihara dan menjaganya dengan
sempurna serta menuruti kemauannya selama tidak menyalahi perintah
Allah. Adapun hikmah berbakti kepada ibu dan bapak ialah karena ibu
bapak itu telah berkorban untuk kepentingan anaknya pada waktu masih
kecil dengan perhatian yang penuh dan belas kasihan. Mereka
mendidiknya dan mengurus segala kepentingan anaknya itu ketika masih
lemah, belum dapat mengambil suatu manfaat dan belum dapat pula
menghindar dari suatu bahaya. Selain dari itu, orang tua memberikan
kasih sayang yang tidak ada tandingannya. Apakah tidak wajib bagi
anak memberikan balasan kepada ibu-bapaknya sebagai imbalan atas
budi baiknya? "Tidak ada balasan untuk kebaikan selain kebaikan
(pula)." (ar-Rahman/55:60). Kecintaan kedua orang tua kepada
anaknya disebabkan: (1) rasa cinta kasih yang dianugerahkan Allah
kepada keduanya untuk menyempurnakan nikmat-Nya demi terpeliharanya
jenis manusia; (2) rasa syukur terhadap anak-anaknya; (3) harapan
pada masa depan anaknya untuk dapat menolongnya baik dengan harta
maupun dengan tenaga dalam kehidupan; (4) dapat melanjutkan misi
kedua orang tuanya. Sesudah Allah menyebutkan hak kedua orang tua,
disebutkan pula hak kerabat (kaum keluarga), yaitu berbuat kebajikan
terhadap mereka, karena berbuat kebajikan kepada karib kerabat adalah
faktor yang memperkuat tali persaudaraan di antara kaum kerabat itu.
Suatu umat ini terdiri atas keluarga dan rumah tangga. Maka kebaikan
dan keburukan umat tergantung kepada kebaikan dan keburukan keluarga
dan rumah tangga. Orang yang tidak membina rumah tangga berarti dia
tidak ikut membina unsur umat. Kemudian setiap rumah tangga itu
hendaklah menghubungkan tali persaudaraan dengan rumah tangga
lainnya berdasarkan tali keturunan, keagamaan ataupun kebangsaan.
Dengan demikian akan terbinalah suatu bangsa dan umat yang kuat.
Mengadakan hubungan erat sesama keluarga adalah sesuai dengan fitrah
manusia. Agama Islam, agama fitrah, memberi jalan yang baik bagi
pertumbuhan ikatan kerabat ini. Kemudian Allah menyebutkan pula hak
orang-orang yang memerlukan bantuan, yaitu hak orang miskin. Berbuat
baik kepada anak yatim ialah mendidiknya dengan baik dan memelihara
segala hak-haknya. Al-Qur'an dan Sunah sangat menganjurkan agar
memperhatikan anak yatim walaupun ia kaya, karena yang dipandang
ialah keyatimannya. Mereka telah kehilangan orang yang menjadi tempat
mereka mengadu. Allah mewasiatkan anak-anak yatim kepada masyarakat
agar menganggap mereka itu sebagai anak sendiri, untuk memberikan
pendidikan. Jika mereka terlantar, mereka dapat menimbulkan kerusakan
pada anak-anak lainnya, dan akibatnya lebih besar pada bangsa dan
negara. Berbuat ihsan kepada orang miskin ialah memberikan bantuan
kepada mereka terutama pada waktu mereka ditimpa kesulitan. Nabi
bersabda: "Orang yang menolong janda dan orang miskin, seperti orang
yang berjuang di jalan Allah." (Riwayat Muslim dari Abu Hurairah.)
Allah mendahulukan menyebut anak yatim daripada orang miskin karena
orang miskin itu dapat berusaha sendiri untuk mencari makan, sedang
anak yatim, dikarenakan masih kecil, belum sanggup berusaha sendiri.
Sesudah mendapat perintah berbuat kebaikan kepada kedua orang tua,
kaum keluarga, anak-anak yatim dan orang-orang miskin, kemudian
perintah mengucapkan kata-kata yang baik kepada sesama manusia.
Bilamana kebajikan itu telah dikerjakan berarti ketinggian dan
kemajuan masyarakat telah tercapai. Allah selanjutnya memerintahkan
kepada Bani Israil untuk melaksanakan salat dan zakat seperti yang
digariskan Allah untuk mereka. Salat pada tiap agama bertujuan
memperbaiki jiwa, membersihkannya dari kerendahan budi dan menghiasi
jiwa dengan rupa-rupa keutamaan. Ruh salat ialah ikhlas kepada Allah,
tunduk kepada kebesaran dan kekuasaan-Nya. Apabila salat itu kosong
dari ruh tersebut, tidak akan memberi faedah apa pun. Bani Israil
selalu mengabaikan ruh salat itu sejak dahulu sampai waktu Al-Qur'an
diturunkan dan bahkan sampai sekarang. Zakat juga diperintahkan
kepada mereka, karena zakat mengandung maslahat bagi masyarakat.
Orang-orang Yahudi dahulu mempunyai beberapa macam kewajiban zakat.
Tetapi Bani Israil berpaling dari perintah-perintah itu, tidak
menjalankannya, bahkan menghindarinya. Termasuk penyelewengan mereka
ialah menganggap pendeta-pendeta mereka sebagai Tuhan yang
menetapkan hukum halal dan haram, menambah upacara-upacara agama
menurut keinginan mereka, meninggalkan nafkah terhadap kerabat,
melalaikan zakat, tidak melakukan amar makruf nahi mungkar serta
perbuatan lain yang meruntuhkan agama. Hanya sebagian kecil dari
mereka pada zaman Musa a.s. atau pada tiap zaman yang taat pada
perintah Allah. Pada tiap zaman, pada tiap bangsa atau umat selalu ada
golongan orang yang ikhlas berjuang memelihara kebenaran sesuai
dengan keyakinan dan kemampuan mereka. Namun demikian bila
kemungkaran telah menyebar pada umat itu, kehadiran orang-orang
ikhlas itu tidaklah mencegah turunnya azab Allah. Di akhir ayat ini
Allah berfirman, "Dan kamu (hai Bani Israil) selalu berpaling." Ayat
ini menunjukkan kebiasaan dan kesukaan mereka tidak menaati petunjuk
dan perintah Ilahi, sehingga tersebarlah kemungkaran dan turunlah
azab kepada mereka.

**Kemenag (ringkas):** ingatlah dan renungkanlah keadaan mereka
ketika Kami, melalui rasul Kami, mengambil janji dari Bani Israil
yaitu bahwa, "Janganlah kamu menyembah sesuatu pun dan dalam bentuk
apa pun selain Allah Yang Maha Esa, dan berbuat baiklah dalam
kehidupan dunia ini kepada kedua orang tua dengan kebaikan yang
sempurna, walaupun mereka kafir; demikian juga kepada kerabat, yaitu
mereka yang mempunyai hubungan dengan kedua orang tua, serta kepada
anak-anak yatim yakni mereka yang belum balig sedang ayahnya telah
wafat, dan juga kepada orang-orang miskin, yaitu mereka yang
membutuhkan uluran tangan. Dan bertuturkatalah yang baik kepada
manusia seluruhnya tanpa kecuali." Setelah memerintahkan hal-hal yang
dapat memperkuat hubungan kekeluargaan dan hubungan sosial lainnya,
Allah menyusulinya dengan sesuatu yang terpenting dalam hubungan
dengan Allah, "Laksanakanlah salat sebaik mungkin dan secara
istikamah, dan tunaikanlah zakat dengan sempurna." Itulah perjanjian
yang mereka sepakati dengan Allah, wahai Bani Israil, tetapi kemudian
kamu berpaling dengan mengingkari janji itu, kecuali sebagian kecil
dari kamu, dan kamu masih menjadi pembangkang. Betapa objektif
Al-Qur'an dalam menilai manusia; salah satu buktinya tampak pada
ayat ini. Di sini dinyatakan bahwa tidak semua individu Bani Israil
mengingkari perjanjian, seperti diisyaratkan dengan kalimat "kecuali
sebagian kecil dari kamu." Ini menunjukkan bahwa dalam setiap periode
kehidupan Bani Israil atau bangsa-bangsa lain selalu saja ada
sekelompok kecil yang tetap berjalan lurus dengan mengikuti suara
hati nuraninya untuk selalu berbuat baik, seperti dapat dibaca pada
Surah Ali Imran/3:113. (D-05: rumusan awal bagian ini mengikuti
Al-Mishbah hampir verbatim; poin tentang objektivitas Al-Qur'an dan
rujukan Ali Imran 3:113 hanya ada di versi ringkas.)

**Pola (2:83):** ketiga mufasir sepakat urutan isi perjanjian —
tauhid, lalu orang tua, kerabat, yatim dan miskin, ucapan baik,
salat, zakat — dan sepakat penutupnya: mereka berpaling kecuali
sebagian kecil. **Hamka** paling luas soal keluarga sebagai dasar
masyarakat dan negara (rumah tangga → suku, kabilah, kaum →
negeri dan negara), paling rinci soal yatim (termasuk memelihara
harta warisnya) dan soal zakat sebagai pembersih hubungan kaya–
miskin (hapus benci si kaya, hilang dendam si miskin), dan
satu-satunya yang menutup dengan pernyataan bahwa janji yang sama
diulang kembali dengan umat Muhammad — sehingga ayat ini menjadi
pusaka pedoman hidup kita, bukan sekadar kisah Bani Israil; ia
juga satu-satunya yang menyebut "Hukum Sepuluh" dalam Taurat dan
peringatan Musa, Harun, dan Yusya'. **Al-Mishbah** paling analitis
soal bahasa dan struktur: *lā taʿbudūna* berbentuk berita (lebih
menekankan daripada larangan tegas; sesuai satu qiraat *lā
taʿbudū*); *iḥsān* menurut ar-Raghib lebih tinggi dari adil;
*ḥusnan* mencakup segala yang menggembirakan dan disenangi,
termasuk amar makruf nahi munkar; prioritas bakti tersusun (Allah
→ orang tua → kerabat); tiga "kamu" di penutup (dua pertama
leluhur, ketiga generasi masa Nabi); dan prinsip bahwa akidah,
syariat, dan akhlak yang sama diajarkan para nabi sejak Adam hingga
Muhammad. **Kemenag (tahlili)** paling sistematis dan paling
panjang: empat sebab kecintaan orang tua kepada anak; hadis
menolong janda dan miskin (Muslim, Abu Hurairah); alasan yatim
didahulukan dari miskin; ruh salat (ikhlas dan tunduk — bila kosong
darinya salat tak memberi faedah); daftar penyelewengan mereka
(pendeta sebagai Tuhan penentu halal-haram, upacara tambahan,
nafkah kerabat ditinggalkan, zakat dilalaikan, amar makruf nahi
mungkar ditinggalkan); dan penegasan bahwa golongan ikhlas yang
sedikit itu tidak mencegah turunnya azab bila kemungkaran telah
menyebar. **Kemenag (ringkas)** menambahkan poin objektivitas
Al-Qur'an dan rujukan Ali Imran 3:113. Lihat §9 butir 3–5.

### §5.4 — QS 2:84 — Perjanjian larangan: jangan menumpahkan darah, jangan mengusir

- **Arab (Tanzil Utsmani v1.1):** وَإِذْ أَخَذْنَا مِيثَٰقَكُمْ لَا تَسْفِكُونَ دِمَآءَكُمْ وَلَا تُخْرِجُونَ أَنفُسَكُم مِّن دِيَارِكُمْ ثُمَّ أَقْرَرْتُمْ وَأَنتُمْ تَشْهَدُونَ
- **Terjemahan Indonesia (Kemenag 2019, aplikita.com):** "(Ingatlah) ketika Kami mengambil perjanjianmu (agar) kamu tidak menumpahkan darahmu (membunuh orang) dan mengusir dirimu (saudara sebangsamu) dari kampung halamanmu. Kemudian, kamu berikrar dan bersaksi."

**Hamka** (teks langsung, pemindaian *Tafsir Al-Azhar* Jilid 1,
hlm. 235–236 menurut pemindaian): dibuka lagi suatu pemungkiran
janji dari Bani Israil, yaitu janji mereka dengan Tuhan sebagai
pelaksanaan dari janji yang tersebut tadi. Janji hidup rukun
sekeluarga dan sekaum. Kalau terjadi selisih hendaklah diselesaikan
dan didamaikan dengan baik: "Dan (ingatlah) tatkala Kami perbuat
perjanjian dengan kamu: Tidak boleh kamu menumpahkan darah kamu"
(pangkal ayat 84). Demikian padatnya janji itu, sehingga jika ada
darah tertumpah karena aniaya, tidak adalah darah kamu juga. Darah
saudaramu adalah darah kamu sendiri, tidak boleh kamu tumpahkan,
tidak boleh kamu bunuh. "Dan tidak boleh kamu mengeluarkan
diri-diri kamu dari kampung halaman kamu." Jika timbul sengketa dan
permusuhan, sehingga ada anak saudaramu yang kamu usir, itu adalah
diri kamu sendiri juga. Demikianlah janji yang telah mereka ikat
dengan sepengetahuan kesaksian Tuhan sendiri: "Kemudian telah ikrar
kamu." Artinya janji itu telah kamu ikrarkan akan dipegang
teguh-teguh, tidak akan diubah-ubah lagi; "dan kamu pun
menyaksikan" (ujung ayat 84). Artinya pemuka-pemuka yang ada waktu
itu turut menyaksikan ketika janji diperbuat. Untuk mengetahui bunyi
perjanjian-perjanjian ini, pokok dan uraiannya bertemu di dalam
Kitab Perjanjian Lama yang bernama Kitab Ulangan. Seluruh isi
perjanjian itu ada termaktub di dalamnya. Terutama
peringatan-peringatan agar mereka sesama mereka hidup bersatu dan
berdamaian, agar kuat mereka menghadapi musuh-musuh pada negeri yang
akan mereka diami sesudah keluar dari Mesir itu.

**Quraish Shihab (Al-Mishbah)** (teks langsung, Jilid 1, Kelompok VI
ayat 84, hlm. 250–251 menurut pemindaian): kalau ayat yang lalu
berkaitan dengan hal-hal yang harus mereka kerjakan, maka ayat ini
mengingatkan isi perjanjian menyangkut hal-hal yang harus mereka
tinggalkan. Ayat ini memerintahkan lagi: dan ingat juga ketika Kami,
yakni Allah swt., melalui Nabi Musa as., mengambil janji dari
leluhur kamu hai Bani Isra'il, yaitu kamu tidak akan menumpahkan
darah kamu, yakni membunuh orang lain tanpa hak, dan juga kamu
tidak akan mengusir diri kamu sendiri, yakni saudara sesama manusia
dari kampung halaman kamu. Selanjutnya mereka juga diingatkan bahwa
kemudian kamu berikrar di depan umum akan memenuhinya, sedang kamu
— wahai yang mendengar ayat al-Qur'an ini dan yang hidup pada masa
Nabi Muhammad saw. — menyaksikannya bahwa perjanjian itu memang
pernah dilakukan oleh orang tua kalian. Ada juga yang
menerjemahkan kata terakhir ayat ini dengan "mempersaksikannya",
dalam arti: kamu yang mengikat perjanjian itu dengan Allah
mempersaksikan diri kamu sendiri bahwa ketika itu kamu mengakuinya
tanpa paksaan. Atau ia bermakna: kamu wahai leluhur Bani Isra'il
menyaksikan bukti-bukti yang amat jelas sehingga kamu dengan penuh
kesadaran ketika itu mengakui isi perjanjian itu. Bukti-bukti yang
dimaksud adalah keadaan bukit Thur yang telah diuraikan pada ayat
63 yang lalu. Ayat ini sekaligus mengingatkan perlunya persatuan
dan kesatuan antar manusia. Ini dipahami dari penggunaan kata
"darah kamu"/"diri kamu sendiri", dan "kampung halaman kamu",
padahal yang dimaksud adalah orang lain. Ini karena dalam pandangan
Allah, seluruh manusia yang hidup di dunia ini pada hakikatnya
adalah saudara seketurunan. Demikian juga, apa yang menimpa saudara
seketurunan sewajarnya dirasakan sebagai menimpa diri sendiri.
Perjanjian ini pun tidak sepenuhnya mereka laksanakan sebagaimana
informasi ayat berikut.

**Kemenag (tahlili):** dalam ayat ini Allah telah mengambil janji
dari Bani Israil agar mereka benar-benar menjauhi pertumpahan darah
di antara mereka, dan tidak saling mengusir dari negeri
masing-masing. Mereka hendaklah merupakan kesatuan bangsa karena
satu agama dan satu keturunan. Masing-masing hendaklah merasa bahwa
diri dan darahnya adalah diri dan darah kaumnya. Ayat ini juga
mengandung larangan mengerjakan kejahatan-kejahatan yang dapat
dijatuhi hukuman mati (qisas), atau pengusiran dari kampung halaman
yang berarti "membunuh diri sendiri". Bilamana mengerjakan suatu
kesalahan yang dapat dijatuhi hukuman mati, maka berarti membunuh
dirinya sendiri. Pada akhir ayat ini Allah menyatakan bahwa orang
Yahudi pada zaman Rasul saw mengaku menerima janji itu, bahkan
mereka menjadi saksi atas janji itu.

**Kemenag (ringkas):** bila ayat-ayat yang lalu berkaitan dengan
hal-hal yang harus mereka kerjakan, maka ayat ini mengingatkan isi
perjanjian menyangkut hal-hal yang harus mereka tinggalkan. Ayat
ini memerintahkan lagi; dan ingatlah juga ketika Kami, melalui Nabi
Musa, mengambil janji dari leluhur kamu, wahai Bani Israil,
"Janganlah kamu menumpahkan darahmu, yakni membunuh orang lain
tanpa hak, dan jangan pula kamu mengusir dirimu, saudara
sebangsamu, dari kampung halamanmu, apalagi kampung halaman mereka
sendiri." Selanjutnya, mereka juga diingatkan, "Kemudian kamu
berikrar di depan umum akan memenuhinya, wahai yang mendengar ayat
Al-Qur'an ini dan yang hidup pada masa Nabi Muhammad, dan bersaksi
bahwa perjanjian itu memang pernah dilakukan oleh nenek moyang
kalian." Ayat ini mengingatkan dan menegaskan pentingnya persatuan
dan kesatuan antarmanusia. Isyarat ini diperoleh dari penggunaan
kata "darahmu", "dirimu sendiri" dan "kampung halamanmu", padahal
yang dimaksud adalah orang lain. Ini karena dalam pandangan Allah
seorang manusia pada hakikatnya merupakan saudara seketurunan
manusia yang lain. Dapat juga dikatakan bahwa jika seseorang berbuat
buruk kepada orang lain maka pada hakikatnya ia berbuat buruk kepada
diri sendiri, seperti dinyatakan dalam Surah al-Hujurat/49:11.
(D-05: rumusan awal bagian ini mengikuti Al-Mishbah hampir verbatim;
rujukan al-Hujurat 49:11 hanya ada di versi ringkas.)

**Pola (2:84):** ketiga mufasir sepakat "darah kamu" dan "diri
kamu" berarti saudara sebangsa/seketurunan, dan sepakat ayat ini
tentang persatuan — membunuh atau mengusir saudara sama dengan
membunuh dan mengusir diri sendiri. **Hamka** satu-satunya yang
merujuk Kitab Ulangan (Perjanjian Lama) sebagai tempat seluruh isi
perjanjian termaktub — terutama peringatan hidup bersatu dan
berdamai agar kuat menghadapi musuh di negeri yang akan didiami
sesudah keluar dari Mesir — dan yang menafsirkan *tasyhadūn*
sebagai para pemuka waktu itu yang turut menyaksikan ketika janji
diperbuat, serta menekankan ikrar yang "tidak akan diubah-ubah
lagi". **Al-Mishbah** satu-satunya yang memberi tiga kemungkinan
makna *tasyhadūn* (generasi masa Nabi menyaksikan bahwa leluhur
pernah berjanji; yang mengikat perjanjian mempersaksikan dirinya
sendiri tanpa paksaan; leluhur menyaksikan bukti-bukti yang amat
jelas — bukit Thur, 2:63) dan yang membedakan dua "kamu" (leluhur
vs generasi masa Nabi). **Kemenag (tahlili)** satu-satunya yang
mengaitkan ayat ini dengan qisas — mengerjakan kejahatan yang dapat
dijatuhi hukuman mati berarti "membunuh diri sendiri" — dan yang
mencatat bahwa orang Yahudi pada zaman Rasul mengaku menerima janji
itu dan menjadi saksi atasnya. **Kemenag (ringkas)** menambahkan
rujukan al-Hujurat 49:11 (berbuat buruk kepada orang lain sama
dengan berbuat buruk kepada diri sendiri). Lihat §9 butir 5.

### §5.5 — QS 2:85 — Pelanggaran perjanjian di Madinah: beriman kepada sebagian Kitab

- **Arab (Tanzil Utsmani v1.1):** ثُمَّ أَنتُمْ هَٰٓؤُلَآءِ تَقْتُلُونَ أَنفُسَكُمْ وَتُخْرِجُونَ فَرِيقًا مِّنكُم مِّن دِيَارِهِمْ تَظَٰهَرُونَ عَلَيْهِم بِٱلْإِثْمِ وَٱلْعُدْوَٰنِ وَإِن يَأْتُوكُمْ أُسَٰرَىٰ تُفَٰدُوهُمْ وَهُوَ مُحَرَّمٌ عَلَيْكُمْ إِخْرَاجُهُمْ ۚ أَفَتُؤْمِنُونَ بِبَعْضِ ٱلْكِتَٰبِ وَتَكْفُرُونَ بِبَعْضٍ ۚ فَمَا جَزَآءُ مَن يَفْعَلُ ذَٰلِكَ مِنكُمْ إِلَّا خِزْىٌ فِى ٱلْحَيَوٰةِ ٱلدُّنْيَا ۖ وَيَوْمَ ٱلْقِيَٰمَةِ يُرَدُّونَ إِلَىٰٓ أَشَدِّ ٱلْعَذَابِ ۗ وَمَا ٱللَّهُ بِغَٰفِلٍ عَمَّا تَعْمَلُونَ
- **Terjemahan Indonesia (Kemenag 2019, aplikita.com):** "Kemudian, kamu (Bani Israil) membunuh dirimu (sesamamu) dan mengusir segolongan darimu dari kampung halamannya. Kamu saling membantu (menghadapi) mereka dalam kejahatan dan permusuhan. Jika mereka datang kepadamu sebagai tawanan, kamu tebus mereka, padahal kamu dilarang mengusir mereka. Apakah kamu beriman pada sebagian Kitab (Taurat) dan ingkar pada sebagian (yang lain)? Maka, tidak ada balasan (yang pantas) bagi orang yang berbuat demikian di antaramu, selain kenistaan dalam kehidupan dunia dan pada hari Kiamat mereka dikembalikan pada azab yang paling berat. Allah tidak lengah terhadap apa yang kamu kerjakan."

**Hamka** (teks langsung, pemindaian *Tafsir Al-Azhar* Jilid 1,
hlm. 235–238 menurut pemindaian): janji termaktub dalam kitab
mereka, tetapi sebagai janji yang di atas tadi juga. Termaktub
dalam kitab, mereka akui kebenarannya, tetapi mereka langgar dengan
semena-mena; ini dijelaskan dalam ayat selanjutnya: "Kemudian itu
kamu, merekapun" (pangkal ayat 85). Artinya di antara golongan
mereka yang telah berpecah-belah dan bermusuhan. "Kamu bunuh
diri-diri kamu dan kamu keluarkan sebagian daripada kamu dari
kampung halaman mereka." Inilah yang menjadi kenyataan di antara
Bani Israil sendiri di zaman Rasulullah di negeri Madinah itu.
Bani Qainuqa Yahudi membuat perjanjian persahabatan dengan suku Aus
dari Arab Madinah. Bani Quraizhah membuat pula perjanjian
persahabatan dengan suku Khazraj. Bani Nadhir akhirnya mengikat
persahabatan pula dengan suku Khazraj. Oleh karena di antara Aus
dengan Khazraj di zaman jahiliyah bermusuhan, sampai
berperang-perangan, maka pihak Yahudi yang berpecah itu mengambil
persahabatan dengan masing-masing pihak untuk menghantam lawannya.
Setelah Agama Islam datang, Aus dan Khazraj bersatu kembali di
bawah pimpinan Rasulullah, namun Bani Israil tetap berpecah. Setelah
di zaman jahiliyah itu pernah terjadi peperangan, maka terjadilah
tawan-menawan, dan terjadi pengusiran dari kampung halaman.
Terjadilah bunuh-membunuh sesama keturunan, itu sebab disebut kamu
bunuh diri kamu; karena membunuh teman sedarah sama dengan membunuh
diri sendiri. "Berbantu-bantuan kamu atas mencelakakan mereka
dengan dosa dan permusuhan." Maka kalau orang lain berbantu-bantuan
atas berbuat kebajikan dan takwa, kamu berbantu-bantuan pula, tetapi
atas dosa dan permusuhan. Maka janji yang telah kamu ikrarkan di
muka Allah dan dengan penuh kesaksian itu telah kamu injak-injak
sendiri. "Padahal jika mereka datang kepada kamu sebagai
orang-orang tawanan, kamu tebus mereka." Setelah terjadi peperangan
Bani Quraizha dengan Bani Qainuqa' yang kedua-belah pihaknya
bersekutu dengan kabilah Arab yang bermusuhan pula, yaitu Aus dan
Khazraj, kalau ada orang Bani Israil tertawan oleh pihak Arab,
segera kamu tebus mereka dari dalam tawanan. Jika ditanya mengapa
ditebus? Kamu jawab, tidaklah pantas seorang keturunan darah Bani
Israil menjadi tawanan. Sebab yang demikian itu sangat hina dalam
pandangan Taurat. Itulah maksud ayat: "Padahal telah diharamkan
atas kamu mengeluarkan mereka." Artinya, mengapa dalam hal menebus
mereka dari tawanan itu kamu kembali memegang isi Taurat? Padahal
mengeluarkan mereka dari kampung halaman mereka dan memerangi
mereka pun diharamkan atas kamu oleh Kitab Taurat itu juga?
Seketika menebus kamu berpegang teguh pada Taurat, tetapi
sebab-sebab mengapa mereka tertawan, yaitu perpecahan di antara kamu
tidak kamu ingat. Hendaknya tutuplah pangkal perpecahan sesama
sendiri ini sejak bermula, jangan hanya di ujung saja memegang
Taurat, sedang di pangkal telah bocor. "Apakah kamu mempercayai
sebagian Kitab dan kamu kafir dengan yang sebagian?" Kamu tebus
saudaramu dari tawanan, karena beriman kepada sebagian daripada isi
kitab; sedang yang sebagian lagi, yaitu supaya jangan bunuh-membunuh
dan usir-mengusir tidak kamu jalankan. Kemudian dijelaskan Tuhanlah
akibat kecelakaan bagi mereka karena memegang isi kitab dengan
timpang itu: "Maka tidaklah ada ganjaran bagi orang-orang yang
berbuat demikian daripada kamu, melainkan kehinaan dalam kehidupan
dunia ini." Sebab isi kitab tidak lagi kamu pegang dengan
sungguh-sungguh dan janji dengan Tuhan telah kamu permurah-murah.
Kehinaan akan menimpa kamu di dunia ini, sebab kesatuanmu telah
pecah. Tuhan mempunyai undang-undang sendiri terhadap pergaulan
manusia di dunia ini. Masyarakat yang sudah seperti demikian tidak
diharap akan dapat mengangkat muka lagi. Mereka akan jatuh hina. Dan
dalam masa sepuluh tahun Nabi kita saw di Madinah, memang satu demi
satu hancur kekuatan Bani Israil itu karena salah mereka sendiri.
"Dan pada hari kiamat akan dikembalikan mereka kepada
sesangat-sangat azab" — karena segala janji dimungkiri, Kitab Suci
diubah-ubah, perintah-Nya tidak dijalankan dan di antara sesama
sendiri bermusuh-musuhan. "Dan tidaklah Allah lengah daripada apa
yang kamu kerjakan" (ujung ayat 85). Peringatan di ujung ayat ini
adalah bayangan dari Tuhan terhadap mereka tentang nasib yang akan
mereka terima lantaran segala kesalahan itu. Bani Nadhir
kesudahannya diusir habis (Surat al-Hasyr), Bani Quraizhah disapu
bersih (Surat al-Ahzab), karena mengkhianati janji dengan
Rasulullah, dan benteng Khaibar dimusnahkan. (Sebagai jembatan ke
ayat 86, Hamka melanjutkan: "Mereka itulah orang-orang yang telah
membeli kehidupan dunia dengan akhirat." Alangkah tepat ungkapan
ini! Untuk merebut hidup dan kemegahan dunia yang fana, kedudukan
pendeta-pendeta, ketinggian dalam pandangan masyarakat pengikut
yang bodoh-bodoh, mereka lemparkan isi Taurat mereka oleh karena
kalau dituruti isi Taurat pegangan itu sebenar-benarnya niscaya
mereka terpaksa menerima al-Quran dan mengakui Nabi saw. Kalau isi
Taurat dan al-Quran itu mereka ikuti, selamatlah mereka dunia dan
akhirat. Tetapi mereka tidak mau menerima kebahagiaan akhirat itu,
untuk mempertahankan kemegahan dunia. Akhirnya akhirat tidak dapat,
dunia yang dipertahankan itu hilang pula dari tangan. "Maka tidaklah
akan diringankan bagi mereka siksaan itu." Baik siksaan dunia dengan
kekalahan mereka yang berturut-turut, sehingga akhirnya di zaman
Khalifah Umar bin Khathab, sisa-sisa mereka yang tinggal pun disapu
bersih, tidak boleh seorang juapun tinggal di Jazirah Arab. Padahal
tidaklah mereka dipaksa sekali juga masuk Islam, bahkan mereka
diberi kehormatan sebagai "Ahlul Kitab". Di akhirat pun niscaya azab
itu tidak juga akan diringankan, "dan tidaklah mereka akan
ditolong" (ujung ayat 86). Penolong yang sebenarnya di dalam
kesusahan manusia hanyalah Tuhan. Tetapi kalau Tuhan yang
didurhakai, siapa orang lain yang akan sanggup menolong?) Lalu
Hamka menutup uraian ini dengan refleksi ke masa kini: orang Yahudi
di seluruh dunia di zaman sekarang hanyalah kira-kira 15 juta
banyaknya, sedangkan kaum Muslimin menurut catatan setengah
pencatat telah mencatat jumlah sampai 500 juta (angka terikat waktu
penulisan — D-11). Berapa kali pula mereka telah berpecah sesama
sendiri? Bukankah seketika orang Islam dikeluarkan dari Spanyol
habis-habisan setelah kekalahan Kerajaan Bani Ahmar di Granada,
tidak ada orang Islam dari negeri lain yang sungguh-sungguh membela?
Bukankah peperangan hebat terjadi 300 tahun yang lalu di antara
Kerajaan Islam Turki dengan Kerajaan Islam Persia (Iran) karena
pertentangan mazhab pada lahirnya dan perebutan tanah kuasa pada
batinnya? Dan di saat-saat itu pulalah mulai berkembang penjajahan
negara-negara Barat kepada negara-negara Islam. Moga-moga ayat yang
dimulai untuk orang Bani Israil ini yang tinggal tertulis untuk
kita, menjadi i'tibar dan perbandingan bagi kita. Karena hukum
perjalanan sejarah di dunia ini telah diatur oleh Allah dalam satu
aturan yang adil, sebagaimana yang banyak ditulis oleh seorang ahli
filsafat sejarah Islam sendiri, Allamah Ibnu Khaldun. Moga-moga kita
bangkit kembali dengan berpedoman kepada al-Quran.

**Quraish Shihab (Al-Mishbah)** (teks langsung, Jilid 1, Kelompok VI
ayat 85, hlm. 251–254 menurut pemindaian): karena apa yang mereka
lakukan itu sungguh jauh dari pandangan akal sehat, maka ayat ini
menggunakan kata "kemudian" yang mengandung arti kejauhan sambil
menyatakan bahwa: kemudian kamu hai Bani Isra'il adalah mereka yang
membunuh diri kamu, tanpa menghiraukan perjanjian Allah, dan
mengusir segolongan dari saudara-saudara kamu sekemanusiaan dari
kampung halaman mereka; kamu memaksakan diri bantu-membantu dengan
kelompok-kelompok kamu terhadap mereka dengan membuat dosa baik
dalam bentuk ucapan, maupun perbuatan dan permusuhan yakni agresi
yang melampaui batas. Itu sikap kamu terhadap mereka. Tetapi jika
mereka, yakni kamu saling bantu-membantu dengannya itu, datang
kepada kamu sebagai tawanan, kamu tebus mereka dengan berbagai
jalan, padahal mengusir mereka yang kamu bekerja sama menghadapinya
itu juga terlarang bagi kamu. Apakah kamu beriman kepada sebagian
al-Kitab yakni percaya dan mengamalkan sebagian kandungan Taurat
yaitu menebus mereka dan ingkar yakni enggan terhadap sebagian yang
lain sehingga mengusir yang lain? Tiadalah balasan bagi orang yang
berbuat demikian daripada kamu, melainkan kenistaan dalam kehidupan
dunia walau kalian menduga dan berusaha memperoleh kemuliaan. Dan
pada hari Kiamat mereka dikembalikan dengan membangkitkan mereka
setelah kematian kepada siksa yang sangat berat. Ini karena Allah
mengetahui apa yang kamu kerjakan, mengetahui pula motif kamu, dan
Allah tidak lengah dari apa yang kamu perbuat, sehingga Dia memberi
balasan yang setimpal kepada kamu. Kata *hā'ulā'i* (mereka) pada
Firman-Nya *tsumma antum hā'ulā'i* (kemudian kamu hai Bani Isra'il
adalah mereka) dipahami oleh al-Biqāʿī sebagai mengandung makna
penghinaan. Ulama itu mengomentarinya dengan berkata: "Kamu adalah
mereka orang-orang yang hina lagi dikuasai dan tidak dikenal, tidak
juga diketahui dengan nama apa mereka dipanggil." Dapat juga kata
tersebut berarti kamu adalah mereka yang hidup pada masa kini yakni
masa turunnya al-Qur'an. Jika makna ini diterima, maka penggalan
ayat tersebut berbicara tentang kelompok orang-orang Yahudi yang
hidup pada masa Nabi Muhammad saw. Mereka membunuh dan mengusir
sekelompok manusia dari kampung halaman mereka dengan saling
membantu mencelakakan mereka yang tidak sekelompok atau seagama,
serta berbuat dosa dan agresi. Apa yang mereka lakukan terbatas
hanya menebus saudara-saudara sekelompok mereka yang ditawan musuh,
tetapi pengusiran terhadap orang lain tetap mereka lakukan, padahal
ini juga terlarang bagi mereka. Sebelum Nabi Muhammad saw.
berhijrah ke Madinah, di sana terdapat dua kelompok Arab yang saling
bermusuhan; kelompok Aus dan Khazraj. Sebagian orang Yahudi yakni
kelompok Bani an-Nadhir dan Qainuqa' memihak kepada Khazraj dan
sebagian lainnya yakni Bani Quraizah memihak kepada Aus. Bila ada
orang-orang Yahudi yang menjadi tawanan-tawanan perang, mereka
dibebaskan. Padahal, ketika perang berkecamuk mereka tidak
segan-segan membunuhnya. Bani Quraizah membantu membebaskan
orang-orang Yahudi dari Bani an-Nadhir dan Qainuqa' yang tadinya
memihak kelompok Khazraj yang mereka perangi, dan demikian juga
sebaliknya. Ketika ditanya mengapa mereka melakukan hal tersebut,
mereka menjawab, "Kami terlarang memerangi orang-orang Yahudi.
Bahkan kami diperintahkan menebus yang tertawan dari mereka. Tetapi
kami terpaksa berperang melawan orang Yahudi, karena kami malu
untuk tidak membantu suku yang terikat perjanjian bela-membela
antara kami dengan mereka (suku Aus bagi kelompok Bani Quraizah dan
suku Khazraj bagi Bani an-Nadhir)." Allah mengecam mereka dengan
firman-Nya: Apakah kalian beriman kepada sebagian al-Kitab dan
ingkar terhadap sebagiannya (yang lain), yakni melaksanakan perintah
menebus tawanan dan mengabaikan perintah lainnya seperti berperang,
mengusir, dan bantu-membantu dalam kejahatan? Kedurhakaan mereka
dinamai kekufuran, karena kata kufur tidak selalu berarti keluar
dari keimanan. Tidak melaksanakan perintah Allah juga dinamai
kekufuran, bahkan tidak mensyukuri nikmat Allah atau kikir dan
enggan membantu pun terkadang dinamai kekufuran oleh al-Qur'an. Itu
sebabnya, kata syukur diperhadapkan dengan kufur dalam Firman-Nya:
"Sesungguhnya jika kamu bersyukur, pasti Kami akan menambah (nikmat)
kepada kamu, dan jika kamu kufur maka sesungguhnya azab-Ku sangat
pedih" (QS. Ibrahim 14:7). Atau, mungkin juga kekufuran orang-orang
Yahudi yang dimaksud oleh ayat ini adalah kekufuran dalam arti tidak
mempercayai tuntunan-tuntunan Ilahi itu di lubuk hati mereka.
Karena, kekufuran dapat saja terjadi walau seseorang percaya kepada
Allah tetapi tidak mempercayai kewajiban yang ditetapkan-Nya. Kalau
itu yang terjadi dan berlanjut, siapa pun pelakunya, ia pasti tidak
akan mendapat buah dari sikapnya itu kecuali kehinaan dalam
kehidupan dunia. Sekali lagi, siapa pun pelakunya, termasuk umat
Islam, kapan dan di mana pun mereka berada. Ancaman Allah ini
dialami oleh orang-orang Yahudi yang hidup pada masa Nabi Muhammad
saw. Pada tahun ketiga Hijrah setelah peperangan al-Ahzab, sekitar
tujuh ratus orang dari kelompok Yahudi Bani Quraizah terbunuh dalam
sehari. Sedangkan sebelum itu, kelompok Bani an-Nadhir diasingkan
dari tempat kediaman mereka. Siksa yang diperoleh di dunia tidak
mengurangi siksa di akhirat kelak, sebagaimana diinformasikan oleh
lanjutan ayat bahwa pada hari Kiamat mereka dikembalikan kepada
siksa yang sangat berat. Allah tidak lengah dari apa yang kamu
perbuat. Mengapa mereka masih harus mendapat siksa di akhirat?
Sebenarnya kenistaan yang mereka peroleh di dunia bukan siksa,
tetapi buah amal mereka. Ayat di atas pun tidak menamainya siksa,
tetapi "balasan". Di sisi lain, sanksi yang diterima di dunia baru
dapat menghapus sanksi akhirat bila sanksi duniawi itu berupa
*ḥadd* atau ketetapan hukum yang ditetapkan langsung kadar dan
syaratnya oleh Allah dan/atau Rasul-Nya, seperti sanksi hukum
terhadap pezina, peminum, atau pencuri dan perampok. Sedangkan
akibat perbuatan aniaya yang tidak ditetapkan kadar sanksinya adalah
buah perbuatan. Karena itu, sanksi pelanggaran akan diterima di
akhirat kelak. Itu sebabnya, lanjutan ayat ini menegaskan seperti
terbaca di atas. Memang, Allah tidak sedikit dan sesaat pun lengah
terhadap yang kamu semua kerjakan.

**Kemenag (tahlili):** dalam ayat ini disebutkan kenyataan tentang
pelanggaran orang Yahudi terhadap larangan Allah itu. Di Medinah
sejak sebelum Nabi Muhammad saw terdapat tiga suku Yahudi yaitu
Bani Qainuqa, Bani Nadir, Bani Quraizah. Ketiga suku itu terlibat
dalam perang saudara yang terjadi antara kabilah Aus dan Khazraj;
keduanya penduduk asli kota Medinah. Bani Qainuqa dan Bani Nadir
adalah sekutu kabilah Khazraj, sedangkan Bani Quraizah adalah sekutu
kabilah Aus. Dengan demikian terjadilah peperangan dan usir-mengusir
antara sesama kaum Yahudi sendiri. Ayat ini menerangkan bahwa
sesudah menerima janji yang kuat itu, mereka merusaknya dengan
membunuh saudara-saudara mereka sendiri, mereka saling membunuh
sebagaimana yang telah dilakukan oleh orang-orang terhadap mereka,
sedangkan mereka mengaku bahwa janji Allah itu juga dikenakan pada
mereka. Sebagian orang Yahudi membantu orang-orang Arab yang telah
menjadi sekutu mereka dengan membuat dosa seperti pembunuhan dan
peperangan, dan membantu mereka di dalam permusuhan seperti
pengusiran dari kampung halaman. Bilamana ada yang tertawan, baik
orang Arab ataupun orang Yahudi yang bermusuhan, maka untuk
melepaskannya mereka meminta uang tebusan. Masing-masing golongan
Yahudi menebus bangsanya yang menjadi tawanan itu, walaupun tawanan
itu musuhnya. Mereka mengemukakan alasan bahwa kitab suci mereka
memerintahkan agar mereka menebus tawanan-tawanan bangsa yang suci
itu. Jika mereka benar-benar beriman kepada kitabnya seperti yang
mereka katakan, mengapa mereka mengusir saudara-saudaranya dari
kampungnya, sedangkan Taurat melarang mereka berbuat begitu? Kalau
demikian, bukankah itu berarti mengejek agama? Mengapa mereka
beriman pada sebagian Kitab dan ingkar terhadap sebagian yang lain?
Allah telah membuat janji dengan Bani Israil di dalam Taurat, agar
tidak saling membunuh dan mengusir di antara sesamanya. Dalam Taurat
disebutkan, "Siapa saja hamba lelaki atau perempuan dari Bani Israil
yang kamu dapati, bayarlah harganya dan merdekakanlah dia." Namun
mereka tetap saling membunuh di antara sesamanya dan tetap saling
mengusir. Mereka menyalahi janji mereka kepada Allah. Apabila ada
yang ditawan, mereka menebusnya, sebagai ketaatan mereka kepada
janji. Hal itu menunjukkan bahwa mereka mengimani sebagian isi Kitab
dan tidak percaya kepada bagian yang lain. Pembalasan terhadap para
pelanggar ketentuan-ketentuan di atas ialah kebinasaan di dunia dan
azab yang pedih di akhirat. Kenyataan telah menunjukkan bahwa umat
yang berlaku curang terhadap perintah Allah dan melempar agama ke
belakang, mereka akan bercerai-berai dan akan ditimpa azab kehinaan
sebagai pembalasan terhadap kerusakan akhlak dan kejahatannya.
Adapun orang-orang yang tetap berlaku benar, menyucikan dirinya dan
baik keadaannya, akan memperoleh nikmat di sisi Tuhannya. Allah
sekali-kali tidak lengah terhadap apa-apa yang mereka kerjakan. Dia
akan memberi balasan terhadap segala perbuatan manusia.

**Kemenag (ringkas):** kemudian kamu, wahai Bani Israil, membunuh
dirimu, yakni sesamamu, tanpa menghiraukan perjanjian Allah tadi,
dan mengusir segolongan dari saudara-saudara kamu sesama manusia
dari kampung halamannya. Kamu memaksakan diri saling membantu dengan
kelompok-kelompok kamu dalam menghadapi mereka dalam kejahatan,
yakni dengan membuat dosa, baik dalam bentuk ucapan maupun
perbuatan, dan permusuhan, yakni agresi yang melampaui batas. Itulah
sikapmu terhadap mereka. Dan jika mereka yang kamu usir itu datang
kepadamu sebagai tawanan, maka kamu tebus mereka dengan berbagai
cara, padahal kamu dilarang mengusir mereka. Apakah kamu beriman
kepada sebagian Kitab, yakni percaya dan mengamalkan sebagian
kandungan Taurat dengan menebus mereka, dan ingkar kepada sebagian
yang lain sehingga kamu mengusir mereka? Maka tidak ada balasan yang
pantas bagi orang yang berbuat demikian di antara kamu selain
kenistaan dalam kehidupan dunia walau kamu menduga dan berusaha
memperoleh kemuliaan. Dan pada hari Kiamat mereka dikembalikan dan
dibangkitkan setelah kematian kepada azab yang paling berat. Allah
mengetahui motif perbuatan kamu, dan Allah tidak lengah terhadap apa
yang kamu kerjakan. Oleh karena itu, Dia akan memberi balasan yang
setimpal kepada kamu. Ayat ini turun berkaitan dengan peristiwa yang
terjadi di Madinah sebelum Rasulullah diutus. Ada tiga suku Yahudi
di Madinah, yaitu Bani Qainuqa, Bani Nadir dan Bani Quraidhah.
Ketiganya terlibat dalam perang saudara antara Kabilah Aus dan
Khazraj; penduduk asli Madinah. Bani Qainuqa dan Bani Nadir memihak
Kabilah Khazraj, sedangkan Bani Quraidhah memihak Suku Aus.
Seringkali terjadi peperangan di antara mereka, bahkan di antara
sesama Yahudi pun mereka saling menyerang dan membunuh. Mereka tahu
bahwa hal itu melanggar perjanjian dengan Allah, namun mereka
berdalih bahwa hal itu merupakan bagian dari ketaatan terhadap isi
kitab suci. (D-05: rumusan awal bagian ini mengikuti Al-Mishbah
hampir verbatim; aliansi suku di bagian akhir ini sama dengan
Kemenag tahlili dan Al-Mishbah; kalimat "Mereka tahu bahwa hal itu
melanggar perjanjian... namun mereka berdalih bahwa hal itu
merupakan bagian dari ketaatan terhadap isi kitab suci" hanya ada
di versi ringkas.)

**Pola (2:85):** ketiga mufasir sepakat inti celaannya — mereka
memegang Taurat secara timpang: menebus tawanan ditaati, larangan
membunuh dan mengusir dilanggar — dan sepakat balasannya kenistaan
di dunia dan azab yang paling berat di akhirat, serta Allah tidak
lengah. **Hamka** satu-satunya yang merumuskan celaan itu sebagai
"pangkal bocor, ujung dipegang" (tutuplah pangkal perpecahan sejak
bermula, jangan hanya di ujung memegang Taurat), yang menjelaskan
kehinaan dunia sebagai hukum sejarah (kesatuan pecah → masyarakat
tak dapat mengangkat muka lagi), dan yang merinci nasib historis
ketiga suku (Bani Nadhir diusir habis — al-Hasyr; Bani Quraizah
disapu bersih — al-Ahzab; Khaibar dimusnahkan; sisa-sisa di zaman
Umar disapu bersih dari Jazirah Arab) serta menutup dengan refleksi
ke umat Islam kini (Spanyol/Granada, perang Turki–Persia, penjajahan
Barat, Ibnu Khaldun). **Al-Mishbah** paling analitis: kata
*tsumma* mengandung arti kejauhan (betapa jauh dari akal sehat);
*hā'ulā'i* menurut al-Biqāʿī bermakna penghinaan, atau berarti
"mereka yang hidup pada masa kini"; dua kemungkinan makna *kufur*
(tidak melaksanakan perintah Allah vs tidak mempercayai tuntunan
Ilahi di lubuk hati — keduanya berlaku umum, termasuk umat Islam);
pembedaan *khizy* dunia sebagai buah amal, bukan siksa, dan
*ḥadd* sebagai satu-satunya sanksi dunia yang menghapus sanksi
akhirat; serta data "sekitar tujuh ratus orang Bani Quraizah
terbunuh dalam sehari" (D-10). **Kemenag (tahlili)** satu-satunya
yang mengutip perintah Taurat tentang menebus hamba ("Siapa saja
hamba lelaki atau perempuan dari Bani Israil yang kamu dapati,
bayarlah harganya dan merdekakanlah dia" — D-15), yang mencatat
bahwa tebusan diminta bahkan untuk tawanan yang musuh dan bahwa
tebusan juga diminta untuk tawanan Arab, dan yang menegaskan
penutupnya: umat yang melempar agama ke belakang akan bercerai-berai
dan ditimpa azab kehinaan, sedang orang yang tetap berlaku benar
akan memperoleh nikmat di sisi Tuhannya. **Kemenag (ringkas)**
menambahkan dalih mereka: tahu melanggar perjanjian, tetapi
berdalih bahwa hal itu bagian dari ketaatan terhadap isi kitab suci.
**Perbedaan faktual yang harus dicatat:** aliansi suku-suku Yahudi
— **Hamka (pemindaian)**: Bani Qainuqa–Aus, Bani Quraizah–Khazraj,
Bani Nadir–Khazraj; **Kemenag (tahlili dan ringkas) dan Al-Mishbah**:
Bani Qainuqa dan Bani Nadir–Khazraj, Bani Quraizah–Aus. Jangan
diputuskan satu; cek cetakan *Tafsir Al-Azhar* (kemungkinan salah
salin atau OCR) — D-09. Lihat §9 butir 6–8.

### §5.6 — Pola umum kelima ayat dan perbedaan penekanan ketiga mufasir

**Pola umum 2:81–85.** Kelima ayat ini satu rangkaian: bantahan atas
klaim 2:80 dengan tolok ukur balasan yang berlaku umum (2:81–82 —
neraka bagi yang diliputi dosa, surga bagi yang beriman dan beramal
saleh), lalu pengingat perjanjian Bani Israil sebagai bukti mereka
memang telah diliputi dosa (2:83–84: isi perjanjian dan larangan
perjanjian), dan akhirnya pelanggaran nyata perjanjian itu di Madinah
(2:85: bunuh-membunuh dan usir-mengusir sesama Yahudi, tetapi menebus
tawanan — beriman kepada sebagian Kitab dan ingkar kepada sebagian
yang lain). Ayat 2:81–82 menutup rukuk 10 (2:72–82, menurut dossier
2:76–80); ayat 2:83 membuka rangkaian perjanjian yang baru. Ketiga
mufasir sepakat bahwa yang dicela bukan ketidaktahuan, melainkan
sikap: menganggap ringan azab, mengingkari janji yang sudah diikrar
dan disaksikan, dan memegang kitab secara timpang.

**Perbedaan penekanan ketiga mufasir.**

- **Hamka — keadilan yang berlaku umum, keluarga dan masyarakat,
  serta cermin masa kini.** Ia membaca 2:81 sebagai peraturan yang
  berlaku sekalian manusia (barangsiapa — Yahudi, Nasrani, Islam)
  dengan dua syarat kekal (kejahatan menjadi usaha; dosa mengepung
  dan meliputi) dan puncak kejahatan berupa syirk, termasuk syirk
  dengan hawa nafsu dan syaitan; 2:82 sebagai peringatan bagi kaum
  Muslimin sendiri (kritik atas jaminan masuk surga lewat hitungan
  zikir; rujukan 2:62 dan 2:214); 2:83 sebagai janji yang sama yang
  diulang kembali dengan umat Muhammad, dengan keluarga sebagai dasar
  masyarakat dan negara dan zakat sebagai pembersih hubungan
  kaya–miskin; 2:84 sebagai janji rukun sekeluarga dan sekaum yang
  termaktub dalam Kitab Ulangan; 2:85 sebagai "pangkal bocor, ujung
  dipegang" dengan kehinaan dunia sebagai hukum sejarah dan nasib
  ketiga suku Yahudi Madinah, ditutup dengan refleksi ke umat Islam
  kini (Spanyol, Turki–Persia, penjajahan Barat, Ibnu Khaldun). Ciri
  khasnya: perumpamaan dekat dan penarikan ke masa kini Indonesia.
- **Quraish Shihab — pilihan kata, struktur ayat, dan keluasan
  makna.** Kekhasannya tampak pada analisis kata dan struktur:
  *kasaba* (perolehan yang menguntungkan — dosa meresap dalam jiwa);
  *aḥāṭat* (lingkaran yang tak dapat dilepaskan); *lā taʿbudūna*
  berbentuk berita (lebih menekankan daripada larangan; qiraat *lā
  taʿbudū*); *iḥsān* lebih tinggi dari adil (ar-Raghib); *ḥusnan*
  mencakup segala yang menggembirakan dan disenangi; *tsumma*
  2:85 mengandung arti kejauhan; *hā'ulā'i* menurut al-Biqāʿī
  bermakna penghinaan. Ia juga paling banyak mengutip rujukan
  (al-Furqan 25:23; Ibrahim 14:7; al-Biqāʿī; ar-Raghib; al-Harrali;
  hadis Abu Daud tentang harta orang tua) dan paling hati-hati
  menawarkan dua kemungkinan makna (*tasyhadūn* 2:84; *kufur*
  2:85) tanpa memutuskan satu, dengan penegasan bahwa keduanya
  berlaku umum, termasuk bagi umat Islam.
- **Kemenag (tahlili) — sistematis, faktual, dan bernomor.** Ia
  paling menekankan data dan rumusan yang tegas: dua pendapat soal
  *sayyi'ah*/*khulūd* 2:81 (syirk → kekal; kesalahan umum → mendekam
  lama lalu keluar; tobat mencegah diliputi); tiga faedah pasangan
  ancaman–janji dan hadis Sufyan 2:82; empat sebab kecintaan orang
  tua, hadis menolong janda dan miskin, ruh salat, dan daftar
  penyelewengan 2:83; qisas sebagai "membunuh diri sendiri" 2:84;
  kutipan perintah Taurat tentang menebus hamba dan penutup tentang
  umat yang melempar agama ke belakang 2:85. **Kemenag (ringkas)**
  merumuskan ulang mengikuti Al-Mishbah hampir verbatim, dengan poin
  yang hanya ada di versi ringkas: objektivitas Al-Qur'an dan Ali
  Imran 3:113 (2:83); al-Hujurat 49:11 (2:84); dalih "ketaatan
  terhadap isi kitab suci" dan catatan "ayat ini turun berkaitan
  dengan peristiwa di Madinah" (2:85).

### §5.7 — Topik sensitif: pluralitas pendapat berlabel sumber

**1. *Sayyi'ah* 2:81 — syirk atau kesalahan pada umumnya; dan
*khulūd* — kekal mutlak atau mendekam lama lalu keluar?**
- *Hamka:* puncak segala kejahatan ialah mempersekutukan Tuhan
  dengan yang lain — termasuk dengan hawa nafsu dan syaitan; dua
  hal menyebabkan kekal: kejahatan sudah menjadi usaha, dan dosa
  sudah mengepung dan meliputi diri.
- *Al-Mishbah:* berbuat dosa yakni mempersekutukan Allah, dan
  diliputi oleh dosanya sehingga seluruh segi kehidupannya tidak
  mengandung sedikit ganjaran pun akibat ketiadaan iman; sekian
  banyak ulama memahaminya sebagai tidak memiliki iman dan hidup
  dalam kekufuran (al-Furqan 25:23).
- *Kemenag (tahlili):* pendapat utama — dosa di sini ialah
  mempersekutukan Allah; musyrik dan kafir kekal di neraka.
  Sebagian ulama berpendapat dosa di sini ialah kesalahan pada
  umumnya, dan kekal berarti mendekam lama sampai batas yang
  dikehendaki Allah; pelaku maksiat/dosa besar keluar kapan Allah
  menghendaki; tobat yang jujur mencegah diri diliputi kesalahan.
- *Latar (bukan ketiga tafsir):* *Tafsir al-Jalalayn*
  (ibnothman.com) — *sayyi'ah* = syirk; *aḥāṭat* = dosa meliputi
  dari segala penjuru karena mati dalam keadaan musyrik.
  Jangan diputuskan satu (D-06).

**2. Siapa yang kekal di surga 2:82 — berlaku umum atau khusus
mukmin?**
- *Hamka:* tidak pandang apakah dia Yahudi, atau Nasrani atau
  Islam — sebagai yang telah diterangkan pada ayat 62 yang lalu.
- *Al-Mishbah:* orang-orang yang beriman dengan iman yang benar
  sebagaimana diajarkan oleh nabi-nabi mereka serta beramal saleh
  sesuai dengan tuntunan Allah dan rasul.
- *Kemenag (tahlili):* semua orang yang membenarkan Allah dan
  Rasul-Nya dan beriman kepada hari akhirat serta mengerjakan
  perbuatan baik, menunaikan kewajiban-kewajiban dan menjauhkan diri
  dari maksiat; hadis Sufyan — "Katakanlah, saya beriman kepada
  Allah, kemudian istiqamahlah kamu" (Muslim).
- Jangan diputuskan satu; prototipe wajib menampilkan ketiga
  rumusan berdampingan (D-07).

**3. *Lā taʿbudūna* 2:83 — berita atau larangan; qiraat *lā
taʿbudū*.**
- *Al-Mishbah:* terjemahan "janganlah kamu menyembah" tidak sesuai
  redaksi ayat, walau keduanya sesuai dengan satu qiraat, yaitu
  *lā taʿbudū illā Allāh*. Larangan dalam bentuk berita lebih tinggi
  penekanannya daripada larangan tegas; bentuk berita menunjukkan
  ia telah dilaksanakan. Akan diuraikan lebih jauh pada 2:228.
- *Hamka* dan *Kemenag (tahlili)* tidak membahas butir ini.
  DRAF sampai dicek ke sumber qiraat primer (D-08).

**4. *Iḥsān* 2:83 — sekadar memberi nafkah, atau lebih tinggi dari
adil?**
- *Al-Mishbah (ar-Raghib al-Ashfahani):* *iḥsān* dipakai untuk dua
  hal — memberi nikmat kepada pihak lain, dan perbuatan baik; lebih
  luas dari sekadar "memberi nikmat atau nafkah" dan lebih tinggi
  dari adil. Adil = memperlakukan orang lain sama dengan
  perlakuannya kepada diri Anda; ihsan = memperlakukannya lebih baik
  dari perlakuannya terhadap Anda.
- *Hamka:* berkhidmat, berbuat baik kepada kedua ibu-bapa —
  mengasihi, memelihara, menuruti kemauan selama tidak bertentangan
  dengan perintah Allah.
- *Kemenag (tahlili):* berbuat kebajikan kepada orang tua ialah
  mengasihi, memelihara dan menjaganya dengan sempurna serta menuruti
  kemauannya selama tidak menyalahi perintah Allah.
- Jangan diputuskan satu rumusan; tampilkan ketiganya berlabel
  (D-07).

**5. Siapa "kamu" (2:83) dan makna *tasyhadūn* (2:84) — leluhur,
generasi masa Nabi, atau keduanya?**
- *Al-Mishbah (2:83):* tiga kali kata "kamu" — sebagian ulama:
  kata pertama dan kedua ditujukan kepada leluhur Bani Isra'il yang
  menerima perjanjian; kata ketiga kepada mereka yang hidup pada
  masa Nabi Muhammad saw.
- *Al-Mishbah (2:84), tiga kemungkinan makna tasyhadūn:*
  (a) generasi masa Nabi menyaksikan bahwa perjanjian itu memang
  pernah dilakukan oleh orang tua kalian; (b) yang mengikat
  perjanjian mempersaksikan dirinya sendiri bahwa ketika itu ia
  mengakuinya tanpa paksaan; (c) leluhur menyaksikan bukti-bukti
  yang amat jelas (bukit Thur, 2:63) sehingga mengakui dengan penuh
  kesadaran.
- *Hamka (2:84):* pemuka-pemuka yang ada waktu itu turut
  menyaksikan ketika janji diperbuat.
- *Kemenag (tahlili) (2:84):* orang Yahudi pada zaman Rasul saw
  mengaku menerima janji itu, bahkan mereka menjadi saksi atas janji
  itu.
- Jangan diputuskan satu (D-07).

**6. Aliansi suku-suku Yahudi Madinah 2:85 — siapa bersekutu dengan
siapa?**
- *Hamka (pemindaian):* Bani Qainuqa–Aus; Bani Quraizah–Khazraj;
  Bani Nadir–Khazraj.
- *Kemenag (tahlili):* Bani Qainuqa dan Bani Nadir sekutu Khazraj;
  Bani Quraizah sekutu Aus.
- *Kemenag (ringkas):* sama dengan tahlili — Bani Qainuqa dan Bani
  Nadir memihak Khazraj; Bani Quraizah memihak Aus.
- *Al-Mishbah:* sama dengan Kemenag — Bani an-Nadhir dan Qainuqa'
  memihak Khazraj; Bani Quraizah memihak Aus.
- *Latar:* Ibnu Katsir (tafsir.learn-quran.co) — sama dengan
  Kemenag dan Al-Mishbah (Qainuqa' dan Nadir teman sekutu Khazraj;
  Quraizah teman sekutu Aus).
- Jangan diputuskan satu; cek cetakan *Tafsir Al-Azhar*
  (kemungkinan salah salin atau OCR) — D-09.

**7. *Kufur* 2:85 — keluar dari keimanan, atau tidak melaksanakan
perintah?**
- *Al-Mishbah:* kedurhakaan mereka dinamai kekufuran, karena kata
  kufur tidak selalu berarti keluar dari keimanan. Tidak melaksanakan
  perintah Allah juga dinamai kekufuran, bahkan tidak mensyukuri
  nikmat atau kikir dan enggan membantu pun terkadang dinamai
  kekufuran (Ibrahim 14:7 — syukur diperhadapkan dengan kufur).
  Atau mungkin kekufuran di sini adalah tidak mempercayai
  tuntunan-tuntunan Ilahi di lubuk hati, walau percaya kepada Allah
  tetapi tidak mempercayai kewajiban yang ditetapkan-Nya. Keduanya
  berlaku umum, termasuk umat Islam, kapan dan di mana pun.
- *Hamka:* merumuskannya sebagai "mempercayai sebagian Kitab dan
  kafir dengan yang sebagian" — menebus tawanan ditaati, larangan
  bunuh-membunuh dan usir-mengusir tidak dijalankan.
- *Kemenag (tahlili):* mengimani sebagian isi Kitab dan tidak
  percaya kepada bagian yang lain; mengejek agama.
- Jangan diputuskan satu (D-07).

**8. *Khizy* dunia 2:85 — siksa, atau buah amal? Dan apakah sanksi
dunia menghapus sanksi akhirat?**
- *Al-Mishbah:* kenistaan di dunia bukan siksa, tetapi buah amal
  mereka; ayat tidak menamainya siksa, tetapi "balasan". Sanksi
  dunia baru dapat menghapus sanksi akhirat bila sanksi duniawi itu
  berupa *ḥadd* — ketetapan hukum yang ditetapkan langsung kadar
  dan syaratnya oleh Allah dan/atau Rasul-Nya (pezina, peminum,
  pencuri, perampok). Akibat aniaya yang tidak ditetapkan kadar
  sanksinya adalah buah perbuatan; sanksi pelanggaran akan diterima
  di akhirat.
- *Kemenag (tahlili):* pembalasannya kebinasaan di dunia dan azab
  yang pedih di akhirat; umat yang melempar agama ke belakang akan
  bercerai-berai dan ditimpa azab kehinaan.
- *Hamka:* kehinaan menimpa di dunia sebab kesatuan telah pecah;
  Tuhan mempunyai undang-undang sendiri terhadap pergaulan manusia
  di dunia; dalam sepuluh tahun Nabi di Madinah, satu demi satu
  hancur kekuatan Bani Israil karena salah mereka sendiri.
- Jangan diputuskan satu (D-07).

**9. Ayat paralel (label perbandingan, bukan tafsir ayat ini).**
- 2:62 — "Sesungguhnya orang-orang yang beriman, orang-orang Yahudi,
  orang-orang Nasrani, dan orang-orang Sabi'in, siapa saja (di antara
  mereka) yang beriman kepada Allah dan hari Akhir dan beramal saleh,
  mereka mendapat pahala dari Tuhannya" — dirujuk Hamka untuk 2:82
  ("tidak pandang Yahudi, Nasrani atau Islam"). Jangan jadikan 2:62
  sebagai "tafsir" 2:82 tanpa label perbandingan antar-ayat.
- 2:63 — bukit Thur diangkat di atas mereka — dirujuk Al-Mishbah
  sebagai bukti yang disaksikan leluhur untuk 2:84.
- 2:214 — jangan mengira mudah masuk surga sebelum menderita seperti
  orang dahulu — dirujuk Hamka untuk 2:82 (OCR "274" — D-12).
- Ali Imran 3:113 — sekelompok kecil Ahli Kitab yang tetap berjalan
  lurus — dirujuk Kemenag (ringkas) untuk 2:83. Al-Hujurat 49:11 —
  berbuat buruk kepada orang lain sama dengan berbuat buruk kepada
  diri sendiri — dirujuk Kemenag (ringkas) untuk 2:84. Ibrahim 14:7 —
  syukur diperhadapkan dengan kufur — dirujuk Al-Mishbah untuk 2:85.
  Al-Furqan 25:23 — amal dijadikan debu berterbangan — dirujuk
  Al-Mishbah untuk 2:81. Jangan jadikan rujukan lintas-surah itu
  sebagai "tafsir" tanpa label perbandingan (D-07).

### §5.8 — Asbabun nuzul

- **2:81–82 — pernyataan umum Hamka, bukan riwayat berantai
  (DRAF).** Hamka menyatakan "Yang sebab turunnya ialah Bani Israil
  di Madinah" — pernyataan umum, sama jenisnya dengan pernyataan
  umumnya atas 2:79 pada berkas sebelumnya ("sebab turunnya ialah
  Bani Israil di zaman Rasul"). Bukan riwayat berantai; jangan
  tampilkan sebagai asbabun nuzul tervalidasi (D-13).
- **2:83–84 — tidak ada asbabun nuzul.** Tidak satu pun dari ketiga
  tafsir yang dibaca menyebutkan sebab turun untuk kedua ayat ini.
  Ayat-ayat ini adalah pengingat perjanjian, bukan sebab turun —
  tidak disajikan sebagai sebab turun.
- **2:85 — catatan konteks Kemenag (ringkas), bukan riwayat
  berantai (DRAF).** Kemenag (ringkas) menutup uraian 2:85 dengan:
  "Ayat ini turun berkaitan dengan peristiwa yang terjadi di Madinah
  sebelum Rasulullah diutus. Ada tiga suku Yahudi di Madinah..."
  — catatan konteks sejarah tanpa rantai periwayatan; DRAF sampai
  dicek ke kitab asbabun nuzul primer atau edisi cetak (D-13).
  Al-Mishbah menjelaskan latar Madinah yang sama (Aus–Khazraj dan
  tiga suku Yahudi) sebagai konteks sejarah, tanpa menyebutnya
  sebagai sebab turun.

## §6 — Qiraat (seluruh lapisan selain Ḥafṣ berstatus DRAF, tanpa tabel varian)

Seluruh lapisan qirā'āt selain Ḥafṣ berstatus DRAF. Daftar di bawah ini adalah
lokus yang wajib diperiksa ke sumber primer bila tim qiraat memintanya —
**bukan tabel varian** (D-10). Disusun dari kata-kata rentang ini yang
mengandung hamzah, madd, alif maqṣūrah, tanwīn, atau bentuk yang lazim
berbeda antar-riwayat; jangan jadikan daftar ini sebagai klaim bahwa
varian itu ada.

- 2:81 — *balā* (alif maqṣūrah, madd); *man kasaba sayyiʾatan* (hamzah,
  tanwīn); *wa-aḥāṭat* (hamzah, bentuk IV); *bihī* (hā' — ṣilah?);
  *khaṭīʾatuhū* (hamzah, tatweel, ṣilah waw); *fa-ulāʾika* (hamzah,
  madd); *aṣḥābu an-nār* (madd); *hum fīhā khālidūn* (madd).
- 2:82 — *wa-lladhīna āmanū* (hamzah, madd, bentuk IV); *wa-ʿamilū
  aṣ-ṣāliḥāti* (hamzah); *ulāʾika aṣḥābu al-jannah* (hamzah, madd);
  *hum fīhā khālidūn*.
- 2:83 — *wa-idh akhadhnā* (hamzah, madd); *mīthāqa banī isrāʾīl*
  (madd, hamzah); *lā taʿbudūna illā Allāh* (madd); *wa-bi-l-wālidayn
  iḥsānan* (hamzah, tanwīn, bentuk IV); *wa-dhī al-qurbā* (alif
  maqṣūrah); *wa-l-yatāmā wa-l-masākīn* (madd, alif maqṣūrah);
  *wa-qūlū li-l-nās ḥusnan* (tanwīn); *wa-aqīmū aṣ-ṣalāh wa-ātū
  az-zakāh* (hamzah, bentuk IV); *thumma tawallaytum* (bentuk V);
  *ʾillā qalīlan minkum wa-antum muʿriḍūn* (tanwīn, hamzah).
- 2:84 — *wa-idh akhadhnā mīthāqakum* (hamzah, madd); *lā tasfikūna
  dimāʾakum* (hamzah, madd); *wa-lā tukhrijūna anfusakum min
  diyārikum* (hamzah, bentuk IV); *thumma aqrartum wa-antum
  tashhadūn* (bentuk IV, hamzah).
- 2:85 — *thumma antum hāʾulāʾi* (hamzah, madd); *taqtulūna
  anfusakum* (hamzah); *wa-tukhrijūna farīqan minkum min diyārihim*
  (bentuk IV, tanwīn); *taẓāharūna ʿalayhim bi-l-ithm wa-l-ʿudwān*
  (bentuk VI, hamzah); *wa-in yaʾtūkum usārā tufādūhum* (hamzah,
  bentuk III, alif maqṣūrah); *wa-huwa muḥarramun ʿalaykum
  ʾikhrājuhum* (bentuk II pasif, hamzah, bentuk IV); *a-fa-tuʾminūna
  bi-baʿḍ al-kitāb wa-takfurūna bi-baʿḍ* (hamzah, bentuk IV);
  *fa-mā jazāʾu man yafʿalu dhālika minkum ʾillā khizyun fī
  al-ḥayāh ad-dunyā* (hamzah, tanwīn, alif maqṣūrah); *wa-yawm
  al-qiyāmah yuraddūna ʾilā ashadd al-ʿadhāb* (hamzah, madd);
  *wa-mā Allāhu bi-ghāfilin ʿammā taʿmalūn* (madd, hamzah).

## §7 — Daftar butir DRAF bernomor (validasi manusia sebelum publikasi)

Pemetaan: T = berkas teks & terjemahan (T-01 s.d. T-19); M = berkas anotasi
(M-01 s.d. M-11); tafsir D = berkas tafsir (D-01 s.d. D-16); V = berkas
validasi (D-01 s.d. D-58). Butir yang sudah diperiksa dan diputuskan pada
giliran ini ditandai SUDAH DIPERIKSA; sisanya menunggu validasi manusia.

### D-01 — Encoding Arab: tatweel 1× pada rentang ini; deret antar-rentang diperpanjang (T-17, V D-01)
Tatweel U+0640 muncul 1× pada rentang ini (*khaṭīʾatuhū* 2:81:7).
Deret antar-rentang (2:26–30 s.d. 2:81–85, 12 rentang) kini
0/4/1/1/1/0/0/5/0/1/0/**1**. Dihitung programatik dari berkas Tanzil.

### D-02 — Rasm 'Utsmānī vs imla'i: pilihan standar tampilan belum diputuskan (T-02)
Kolom Arab Bimas memakai ortografi yang disederhanakan (mis. maddah kecil
U+06E4 ×7, ṣilah U+0656/U+0657) dan bukan teks Utsmani Tanzil. Jangan salin
ortografi Bimas ke kolom Arab. Standar tampilan rasm vs imla'i belum
diputuskan satu atau dua lapisan berlabel (standar §6).

### D-03 — Tanda waqf antar mushaf berbeda codepoint-nya; mana yang ditampilkan belum diputuskan (T-08)
Waqf Tanzil vs Bimas berbeda pada 5 dari 5 ayat (Tanzil total 6, Bimas
total 10). Lihat D-14.

### D-04 — Konsistensi transliterasi: satu sistem Kemenag SKB 1987, jangan campur (T-03, M-11)
Transliterasi Bimas sudah diambil langsung, tetap DRAF sampai cetakan.
Artefak laman ("berbuatbaiklah" tanpa spasi, T-15) dan tabel anotasi yang
memakai gaya QAC dicatat terpisah — jangan campur gaya QAC dengan SKB 1987.

### D-05 — Edisi terjemahan: Kemenag 2019 vs pra-2019 vs redaksi ketiga (T-01, T-11, T-12)
Ketiga redaksi terbukti beredar untuk rentang ini (§3.7). Label "Edisi
Penyempurnaan 2019" tidak tampak eksplisit pada laman Bimas (0 kemunculan
"2019", "Penyempurnaan", "LPMQ") — atribusi 2019 tetap DRAF sampai
dicocokkan ke PDF/cetakan resmi LPMQ 2019. Saheeh International: resource 20
menambah "[on the contrary]" (2:81), "[i.e., each other's]" (2:84), dan
"Allāh"/"zakāh" bermacron (2:83, 2:85) — tahun edisi masih DRAF.

### D-06 — Konvensi pencatatan akar: 57 akar, 50 TERVALIDASI, 7 DRAF (M-01 s.d. M-06)
Warisan DRAF: a-l-h *Allāh* (2:83:9, 2:85:46), n-w-s *an-nās* (2:83:17 —
QAC menyatakan n-w-s, diperdebatkan vs ʾ-n-s), ṣ-l-w *aṣ-ṣalāh* (2:83:20).
Baru DRAF: ṣ-ḥ-b *aṣḥāb* (2:81:9, 2:82:6 — belum terverifikasi sesi ini,
tanpa saksi di dossier 2:46–80), kh-z-y *khizy* (2:85:35 — halaman
morfologi gagal dimuat, 429), r-d-d *yuraddūna* (2:85:41 — belum
terverifikasi sesi ini), y-w-m *yawma* (2:85:39 — akar terverifikasi
langsung, klasifikasi DRAF; lihat D-39). Lema tanpa akar: *dhī* (2:83:12)
— halaman morfologi QAC tidak menyatakan akar sama sekali, mengikuti
preseden *wayl* di dossier 2:76–80; akar dh-w-y TIDAK diklaim.

### D-07 — Nomor jilid / juz / halaman tafsir belum terverifikasi (tafsir D-01, D-02)
Hamka: hlm. 232–238 menurut penomoran pada pemindaian (edisi lux Pustaka
Nasional). Al-Mishbah: Kelompok V hlm. 245–246, Kelompok VI hlm. 247–254
menurut pemindaian. Keduanya DRAF sampai dicek ke cetakan; OCR pemindaian
mengandung huruf garbled.

### D-08 — Klaim urutan turun dan asbabun nuzul QS 2:81–85 hanya dari sumber sekunder (tafsir D-13)
Tidak ada riwayat berantai dalam ketiga tafsir. Pernyataan umum Hamka
("sebab turunnya ialah Bani Israil di Madinah") dan catatan konteks Kemenag
(ringkas) 2:85 adalah DRAF; jangan tampilkan sebagai asbabun nuzul
tervalidasi.

### D-09 — Topik tafsir khusus perikop ini: *man kasaba sayyiʾah* (2:81), pasangan kontras 2:81–82, dua *mīthāq* (2:83–84), *tuʾminūna bi-baʿḍ al-kitāb* (2:85) — jangan diputuskan oleh draf AI (tafsir D-06 s.d. D-09, V D-45 s.d. D-48)
Berbeda dengan catatan validasi, laporan tim tafsir SUDAH tersedia pada
giliran ini (§5); topik-topik ini disajikan sebagai pluralitas berlabel
sumber, bukan satu keputusan.

### D-10 — Qirā'āt selain Ḥafṣ belum diperiksa (seluruh lapisan DRAF) (T-18, V D-10)
Hanya daftar lokus wajib-periksa di §6, tanpa tabel varian dari ingatan.

### D-11 — Metadata, penomoran, dan konsistensi lintas-bahasa (T-04 s.d. T-06, M-09, M-10, V D-11)
Halaman mushaf, batas rukuk, rub' — dua saksi API + Bimas sepakat, tetap
DRAF sampai cek cetak. Rub' 1 hizb 2 berlanjut s.d. 2:91; rub' 2 dibuka 2:92.

### D-12 — Glosarium perikop ini: *sayyiʾah/khaṭīʾah*, *mīthāq*, *ḥusnā*, *khizyun* (V D-12)
Makna leksikal dipisah dari identifikasi tafsir (§5.1). *Mītsāq* (T-16):
perjanjian yang mengikat; *ḥusnā* 2:83; *khizyun* 2:85 (lihat D-17).

### D-13 — Paralelisme lintas-surah: sudah diperiksa kata-per-kata, penulisan tafsirnya tetap DRAF (T-13, V D-52)
2:81 vs 2:275 (6 token) dan vs 2:39 (5 token); 2:82 vs 7:42/10:26/11:23
(6 token); 2:83 vs 5:70 (4 token) dan vs 2:43/2:110 (4 token);
2:84 tanpa paralel ≥4 token; 2:85 vs 2:74/2:140/2:149/3:99 (5 token).
2:82 tidak identik dengan 2:25; 2:83 vs 2:63 hanya berbagi *wa-idh
akhadhnā*.

### D-14 — Pemenggalan waqf: posisi Tanzil vs Bimas berbeda pada 5 dari 5 ayat (T-08, V D-14/D-27/D-55)
Tanzil total 6 (2:81 ۖ ×1; 2:82 ۖ ×1; 2:83–84 ×0; 2:85 ۚ ×2 + ۖ ×1 +
ۗ ×1). Bimas total 10 (ۖ ×2, ۗ ×4, ۚ ×4). Anomali Bimas 2:85: waqf ۖ
diikuti sukun ("ْۖ") dan ۚ menempel pada kata berikut ("ۚوَيَوْمَ").
Posisi Bimas dibaca langsung dari laman Bimas pada giliran ini (berkas
teks §5) — D-55 validasi ("Bimas belum") TERTUTUP oleh berkas teks.

### D-15 — I'rāb penentu makna (M-08, V D-15)
Antara lain: *lā taʿbudūna* 2:83 (berita vs larangan, D-18); *fāʾ*
zāʾidah 2:85:23; bentuk VI *taẓāharūna* 2:85:11 (bentuk VI pertama pada
rentang anotasi 2:46–85); dual *al-wālidayni* 2:83:10.

### D-16 — *Sayyiʾah* dan *khulūd* (2:81) (tafsir D-06)
Pluralitas: syirk (Hamka; Al-Mishbah; pendapat utama Kemenag tahlili)
vs kesalahan pada umumnya dengan kekal = mendekam lama lalu keluar
(sebagian ulama menurut Kemenag tahlili). Jangan diputuskan satu;
prototipe wajib menampilkan pluralitas berlabel.

### D-17 — Pluralitas yang jangan diputuskan satu (tafsir D-07)
Universalitas janji surga 2:82 (Hamka merujuk 2:62 vs Al-Mishbah/Kemenag:
iman yang benar + amal saleh + istiqamah); *iḥsān* vs adil 2:83; siapa
"kamu" dan makna *tasyhadūn* 2:83–84; dua makna *kufur* 2:85; *khizy*
dunia sebagai siksa vs buah amal dan soal *ḥadd* 2:85.

### D-18 — *Lā taʿbudūna* dan qiraat *lā taʿbudū* (2:83) (tafsir D-08)
Hanya dibahas Al-Mishbah (berita lebih menekankan daripada larangan;
sesuai satu qiraat). DRAF sampai dicek ke sumber qiraat primer
(*Kitāb al-Sabʿah*, *al-Taysīr*, *al-Syāṭibiyyah*, *al-Nasyr*,
mushaf Warsy/Qālūn).

### D-19 — Aliansi suku-suku Yahudi Madinah (2:85) (tafsir D-09)
Hamka (pemindaian): Qainuqa–Aus, Quraizah–Khazraj, Nadir–Khazraj.
Kemenag (tahlili dan ringkas), Al-Mishbah, dan latar Ibnu Katsir:
Qainuqa dan Nadir–Khazraj, Quraizah–Aus. Jangan diputuskan satu;
cek cetakan *Tafsir Al-Azhar* — kemungkinan salah salin atau
kesalahan OCR pada pemindaian.

### D-20 — Angka dan penanggalan Al-Mishbah (2:85) (tafsir D-10)
"Pada tahun ketiga Hijrah setelah peperangan al-Ahzab, sekitar tujuh
ratus orang dari kelompok Yahudi Bani Quraizah terbunuh dalam sehari."
Penanggalan "tahun ketiga Hijrah setelah peperangan al-Ahzab" perlu
dicek (perang al-Ahzab umumnya didata 5 H); angka tujuh ratus juga
DRAF sampai dicek ke cetakan dan sumber sejarahnya.

### D-21 — Angka demografi dan penanggalan Hamka (2:85–86) (tafsir D-11)
"Orang Yahudi di seluruh dunia di zaman sekarang hanyalah kira-kira
15 juta... kaum Muslimin ... sampai 500 juta" dan "peperangan hebat
terjadi 300 tahun yang lalu di antara Kerajaan Islam Turki dengan
Kerajaan Islam Persia" — terikat waktu penulisan; DRAF, jangan dikutip
sebagai data kini.

### D-22 — Rujukan ayat Hamka (2:82) (tafsir D-12)
OCR pemindaian membaca "ayat 274 dari Surat al-Baqarah ini", padahal isi
yang diuraikan cocok dengan 2:214. DRAF — kemungkinan salah baca OCR
(214 → 274); cek cetakan.

### D-23 — Frasa garbled Hamka (2:81) (tafsir D-14)
OCR pemindaian membaca "Tidak ada kekerasan hati lagi buat membebaskan
diri dari kepungan kejahatan" — frasa janggal, kemungkinan salah baca
OCR; ringkasan memparafrasakannya sebagai "tidak ada lagi jalan keluar
dari kepungan kejahatan". DRAF sampai dicek ke cetakan.

### D-24 — Kutipan Taurat Kemenag (tahlili) 2:85 (tafsir D-15)
"Siapa saja hamba lelaki atau perempuan dari Bani Israil yang kamu
dapati, bayarlah harganya dan merdekakanlah dia" — sumber Taurat tidak
dirujuk edisi/pasalnya pada sesi ini; DRAF.

### D-25 — Anomali atribusi: teks ringkas Kemenag hampir verbatim mengikuti Al-Mishbah (tafsir D-05)
Teks ringkas 2:81–85 hampir verbatim mengikuti uraian Al-Mishbah
(pembuka 81–82 identik; 83, 84, 85 mengikuti kalimat-kalimat Al-Mishbah
dengan sedikit penyesuaian). Jangan jadikan ringkas dan Al-Mishbah dua
kesaksian independen atas poin-poin yang sama; verifikasi ke cetakan
*Tafsir Ringkas/Wajiz* masih diperlukan. Poin yang hanya ada di versi
ringkas (Ali Imran 3:113 pada 2:83; al-Hujurat 49:11 pada 2:84; dalih
"ketaatan terhadap isi kitab suci" dan catatan "ayat ini turun berkaitan
dengan peristiwa di Madinah" pada 2:85) dicatat terpisah sebagai
"Kemenag (ringkas)".

### D-26 — Kemenag (tahlili), verifikasi situs resmi (tafsir D-03)
Teks tahlili 2:81–85 dibaca dari aplikita.com (berlabel sumber Kemenag);
disilang-cek dengan tafsiralquran.id untuk 2:81–82 dan quranmazid/
owrite.id untuk 2:83; belum diverifikasi langsung ke quran.kemenag.go.id.

### D-27 — Kemenag (ringkas/wajiz) 2:81, 2:82, 2:84 sebagian (tafsir D-04)
Cuplikan di app.santrionline.com terpotong di tengah kalimat untuk 2:81
dan 2:84; bagian yang terpotong dilengkapi lewat litequran.net. 2:81 dan
2:82 memuat teks gabungan 81–82 yang sama — bukan uraian tersendiri per
ayat; jangan dihitung sebagai dua uraian independen.

### D-28 — Tatweel tambahan Quran.com: +22 pada rentang ini — SUDAH DIPERIKSA (T-07, V D-50)
Quran.com `text_uthmani` tidak identik dengan Tanzil pada satu pun ayat
(2:81 +4, 2:82 +5, 2:83 +3, 2:84 +2, 2:85 +8; satu-satunya codepoint
berbeda adalah U+0640). Jangan salin tatweel Quran.com ke kolom Arab.
Catatan: string `text_uthmani` per kata Quran.com juga memuat mīm kecil
U+06ED dan menempelkan tanda waqf pada kata sebelumnya — artefak
segmentasi kata, tidak ada pada string per ayat maupun Tanzil.

### D-29 — Isi catatan kaki Quran.com belum terambil (T-10)
Catatan kaki resource 33 untuk 2:85 (id 134989) belum terambil (endpoint
404).

### D-30 — Catatan kaki Bimas: tidak ada pada 2:81–85 (T-09, V D-31)
Penanda catatan kaki Bimas melompat dari no. 31 (2:67) langsung ke no. 32
(2:102) — tidak ada catatan kaki pada 2:68–101. SUDAH DIPERIKSA.

### D-31 — Halaman morfologi QAC gagal dimuat karena 429 (M-05)
2:85:35 (*khiz'yun*) dan 2:85:38 (*l-dun'yā*) gagal dimuat; 38 lokus
berkonten lain tidak dibuka sesi ini karena batas laju yang sama.
Akar-akar itu dinilai dari saksi verifikasi dossier 2:1–80; hanya akar
tanpa saksi mana pun yang ikut DRAF (M-02).

### D-32 — Bayna.co belum terverifikasi (M-07, V D-57)
`bayna.co/2/81` mengembalikan HTTP 404 (diperiksa ulang sesi ini).

### D-33 — Batas perikop 2:80/2:81, 2:81/2:82, dan 2:85/2:86 (V D-53)
2:81–82 pasangan neraka–surga menutup sanggahan klaim 2:80; 2:85
berlanjut ke 2:86. Batas giliran dossier adalah batas kerja, bukan
batas perikop — jangan potong tampilan di antara ayat-ayat ini.

### D-34 — Halaman mushaf 2:81–83 hlm. 12; 2:84–85 hlm. 13 — dua saksi sepakat, tetap DRAF sampai cetak (T-04, V D-54)
Quran.com API `by_key` `page_number` dan AlQuranCloud `page` sepakat.

### D-35 — Rukuk 10 = 2:72–82 dan rukuk 11 = 2:83–86 — TERKONFIRMASI tiga saksi (T-05, V D-49 diperbarui)
Berbeda dengan catatan validasi ("saksi Bimas belum"), berkas teks
memverifikasi saksi ketiga: Bimas 'ain kecil U+08D6 menutup 2:82 dan
2:86. Rukuk 11 (4 ayat) adalah rukuk terpendek ketiga sejauh ini
(setelah rukuk 8, 2 ayat). Klaim D-35 dossier 2:76–80 ("rukuk 10
terpanjang kedua") tidak berubah.

### D-36 — Redaksi ketiga (Quran.com resource 33) adalah redaksi ketiga, bukan 2019 (T-11, V D-36)
Pola uji: pembuka "Dan", "janji" vs "perjanjian", "mengerjakan kebajikan"
vs "beramal saleh".

### D-37 — Status tafsir ketiga mufasir untuk 2:81–85: seimbang penuh (tafsir §11)
Hamka, Al-Mishbah, dan Kemenag (tahlili + ringkas) lengkap untuk kelima
ayat — rentang pertama yang sepenuhnya seimbang di Juz 1 sejauh ini.
Di prototipe, ketiga kolom dapat ditampilkan penuh untuk 2:81–85.

### D-38 — Ayat terpanjang: 2:85 (49 token) ayat terpanjang kedua sejauh ini; 2:61 (59 token) tetap terpanjang Juz 1 (V D-11)
Ayat terpendek rentang ini 2:82 (10 token); terpendek Juz 1 s.d. 2:85
tetap 2:1 (1 token, kasus khusus ḥurūf muqaṭṭaʿah), lalu 2:18 (6 token).

### D-39 — Putusan klasifikasi *ʿinda*: rekomendasi keputusan standar — ẓarf berakar = berkonten, per lokus (M-06, V D-51)
Bukti baru dari rentang ini: *ʾidh* ×2 (2:83:1, 2:84:1) — halaman
morfologi QAC berhasil dimuat dan TIDAK menyatakan akar ("divided into
2 morphological segments. A resumption particle and time adverb");
*yawma* 2:85:39 — QAC memberi akar y-w-m ("The time adverb's triliteral
root is *yā wāw mīm*"), terverifikasi langsung oleh tim anotasi DAN
dicek ulang koordinator dari halaman QAC yang sama (§9.3). Tidak ada
lokus *ʿinda/fawqa/ḥaythu* pada rentang ini. Rekomendasi validasi
(ẓarf berakar = berkonten, per lokus, bukan per kelas) TIDAK BERUBAH
oleh rentang ini; *ʾidh* di sini adalah contoh ẓarf tanpa akar di QAC,
sejajar *al-āna* 2:71:18. **Keputusan final tetap menunggu validasi
manusia** — dossier 2:61–65 mungkin perlu revisi bila rekomendasi ini
diterima (berkonten 69→71, fungsi 47→45, akar 62→64); bila diputuskan
sebaliknya, 2:76–80 menjadi 53 berkonten / 37 fungsi / 31 akar.
Hitungan dossier ini (73 berkonten / 41 fungsi / 57 akar) memakai
*yawma* sebagai berkonten dengan klasifikasi DRAF — bila standar
memutuskan ẓarf = fungsi, hitungan menjadi 72 berkonten / 42 fungsi /
56 akar.

### D-40 — Koreksi lintas-dossier: kumulatif 101 vs 102 DIPUTUSKAN — 101 yang benar; kumulatif s.d. 2:85 = 1.392 (V D-40)
Hitungan ulang programatis seluruh Juz 1 s.d. 2:85 cocok persis dengan
klaim tiap dossier untuk semua 17 rentang
(36/56/60/78/101/119/80/70/51/66/67/91/123/87/101/90/116). Angka 1.276
s.d. 2:80 terkonfirmasi; tambah 116 = **1.392**. Angka 1.277 pada berkas
anotasi 2:76–80 §8 SALAH (penanda rub' ۞ di kepala 2:75 ikut dihitung
sebagai token).

### D-41 — QAC `wordbyword.jsp` menampilkan ayat tetangga — perilaku penyajian, bukan kesalahan hitungan (T-19, V D-11 butir 7)
`verse=81` memuat 2:80–81; `verse=82` memuat 2:82 saja; `verse=84`
memuat 2:83–84; `verse=85` memuat 2:85–86. Hitungan token QAC
terverifikasi lewat halaman-halaman itu dan 35 halaman morfologi, dan
cocok dengan Quran.com API v4 dan Tanzil (116). Klaim T-19 ("QAC belum
terverifikasi") DIKOREKSI pada giliran ini.

### D-42 — Artefak transliterasi Bimas (T-15, T-16)
"berbuatbaiklah" tanpa spasi pada 2:83 (artefak jeda baris laman Bimas);
*mītsāq* — ejaan dan pemenggalan pada transliterasi Bimas.

### D-43 — Label QAC yang perlu perhatian (V D-56, anotasi §5)
*al-jannah* 2:82:7 = PN (nama diri) vs *an-nār* = N; bentuk VI
*taẓāharūna* 2:85:11 (bentuk VI pertama pada rentang anotasi 2:46–85);
*fāʾ* zāʾidah 2:85:23; dual tunggal *al-wālidayni* 2:83:10; penutup
sejajar identik *hum fīhā khālidūn* di 2:81 dan 2:82.

### D-44 — Keterbatasan giliran ini (V D-58)
Yang TIDAK diperiksa sesi ini: Bimas (Arab/transliterasi/terjemahan/label
2019/waqf/catatan kaki) oleh tim validasi — tetapi dibaca langsung oleh
tim teks pada giliran ini (berkas teks §3, §5); isi ketiga tafsir oleh tim
validasi — tetapi dibaca langsung oleh tim tafsir (§5); kitab qirā'āt
primer, kitab i'rāb, cetakan LPMQ 2019; dan daftar akar/klasifikasi
berkonten-fungsi rentang ini oleh tim validasi — tugas tim anotasi (§4).

### D-45 — Koreksi lintas-dossier: teks Hamka atas 2:80 DITEMUKAN — D-20 dossier 2:76–80 diperbaiki (tafsir D-16)
Pada sesi ini teks Hamka atas 2:80 ditemukan pada pemindaian yang sama
(sekitar baris 20580–20590: "Perkataan yang mereka karang-karangkan itu
menyebabkan agama diperingan-ringan oleh pengikut mereka. Kalau hanya
beberapa hari saja di neraka, apa salahnya kalau dibuat dosa banyak-banyak...").
Hamka 2:80 bukan kosong, melainkan belum terbaca pada sesi sebelumnya
karena batas permintaan (429). D-20 dossier 2:76–80 ("Hamka, uraian atas
2:80 KOSONG/DRAF") dapat ditutup atau diperbaiki pada validasi manusia.
Klaim validasi giliran ini ("tidak ada koreksi yang diperlukan pada
dossier 2:76–80") DIKOREKSI oleh temuan tim tafsir ini.

### D-46 — Jembatan ke 2:86–90: Hamka 2:86 sudah terbaca sebagian (tafsir §11)
Hamka dan Al-Mishbah sama-sama melanjutkan uraian 2:85 ke 2:86 (membeli
dunia dengan akhirat); Hamka menguraikan 2:86 cukup panjang (hlm. 237–238
menurut pemindaian). Tim 2:86–90 dapat memakai uraian itu sebagai titik
awal — tetapi tetap harus dibaca ulang langsung pada gilirannya.

## §8 — Berkas kerja

- Teks & terjemahan: `dossier-teks-terjemahan-qs-2-81-85.md`
- Anotasi kata: `anotasi-al-baqarah-2-81-85.md`
- Perbandingan tafsir: `tafsir-al-baqarah-2-81-85.md`
- Validasi: `validasi-al-baqarah-2-81-85.md`
- Dossier ini: `dossier-al-baqarah-2-81-85.md`
- Seluruh berkas di `workspace/goals/qur-an-corpus-lab/hidden_files/`.

## §9 — Rekonsiliasi antar-berkas kerja + verifikasi koordinator

### §9.1 — Selisih antar-berkas kerja dan putusannya

1. **Kumulatif 1.392 vs 1.277 — DIPUTUSKAN: 1.392 benar.** Berkas
   anotasi memakai 1.277 s.d. 2:80 (mengutip berkas anotasi 2:76–80
   §8). Validasi menghitung ulang programatis seluruh Juz 1 dan
   cocok dengan klaim tiap dossier (36/56/60/78/101/119/80/70/51/66/
   67/91/123/87/101/90/116); 1.276 + 116 = 1.392. Angka 1.277 salah
   (penanda rub' ۞ ikut dihitung sebagai token). D-40.
2. **Akar y-w-m *yawma* (2:85:39) — DIPUTUSKAN: akar terverifikasi,
   klasifikasi tetap DRAF.** Tim anotasi mengklaim halaman morfologi
   QAC dibuka sesi ini dan menyatakan akar y-w-m; tim validasi
   mendapati halaman yang sama 429 pada percobaan ulangnya dan
   mencatatnya belum terverifikasi. Koordinator memeriksa langsung
   halaman `wordmorphology.jsp?location=(2:85:39)`: "The time
   adverb's triliteral root is *yā wāw mīm* (ي و م)" — akar
   terverifikasi oleh dua pembacaan independen (tim anotasi +
   koordinator). Yang tetap DRAF adalah KLASIFIKASINYA (berkonten
   vs fungsi), sebagai pertanyaan standar terbuka (D-39). Dampak
   hitungan bila standar memutuskan ẓarf = fungsi: 72 berkonten /
   42 fungsi / 56 akar (bukan 73/41/57).
3. **QAC `wordbyword.jsp` "mengembalikan ayat yang salah" — DIJELASKAN,
   bukan kesalahan.** Tim teks mencatat `verse=81` → halaman 2:80
   dan `verse=84` → 2:83 secara deterministik. Validasi mencatat
   perilaku yang sama (`verse=81` memuat 2:80–81; `verse=84` memuat
   2:83–84) dan menyimpulkan itu penyajian halaman yang memuat ayat
   tetangga, bukan kesalahan hitungan. Hitungan token QAC cocok
   dengan Quran.com API v4 dan Tanzil (116). Klaim T-19 ("QAC belum
   terverifikasi") dikoreksi. D-41.
4. **Saksi Bimas untuk rukuk 11 — DITUTUP oleh berkas teks.** Validasi
   mencatat saksi ketiga (Bimas 'ain kecil) belum terverifikasi
   (D-49). Berkas teks memverifikasi 'ain kecil U+08D6 menutup 2:82
   dan 2:86 dari laman Bimas — rukuk 10 dan rukuk 11 kini
   terkonfirmasi TIGA saksi. D-35.
5. **Waqf Bimas — DITUTUP oleh berkas teks.** Validasi mencatat
   perbandingan waqf Bimas belum dapat dilakukan (D-55). Berkas teks
   membaca waqf Bimas langsung (total 10, berbeda pada 5/5 ayat).
   D-14.
6. **Topik tafsir D-45–D-48 validasi — DITUTUP oleh berkas tafsir.**
   Validasi menulis topik-topik itu "tanpa laporan tim tafsir".
   Laporan tim tafsir tersedia pada giliran ini (§5); topik disajikan
   sebagai pluralitas berlabel. D-09.
7. **"Tidak ada koreksi pada dossier 2:76–80" (validasi) — DIKOREKSI.**
   Tim tafsir menemukan teks Hamka atas 2:80 (D-45). D-20 dossier
   2:76–80 diperbaiki.

### §9.2 — Koreksi lintas-dossier

- Kumulatif Juz 1 s.d. 2:85 = **1.392** (D-40).
- Deret tatweel 0/4/1/1/1/0/0/5/0/1/0/**1** (D-01).
- Rukuk 10 = 2:72–82; rukuk 11 = 2:83–86 (4 ayat, terpendek ketiga);
  rukuk 12 mulai 2:87 (D-35).
- Rub' 1 hizb 2 berlanjut s.d. 2:91; rub' 2 dibuka 2:92 (D-11).
- Quran.com `text_uthmani` bukan salinan setia Tanzil — diperkuat
  lagi: +22 tatweel pada rentang ini, 0/5 ayat identik (D-28).
- Hamka 2:80 ditemukan — D-20 dossier 2:76–80 diperbaiki (D-45).
- Hamka 2:86 sudah terbaca sebagian — titik awal tim 2:86–90 (D-46).

### §9.3 — Verifikasi koordinator atas teks Arab (pasca-penulisan)

Koordinator mengekstrak ulang baris `2|81` s.d. `2|85` dari berkas
Tanzil dan membandingkannya dengan kolom Arab Tanzil §3 dossier ini:
**5/5 cocok byte-per-byte** (119/107/300/145/486 karakter).
SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`
cocok. Hitungan ulang koordinator: token 13/10/29/15/49 = 116;
tatweel 1×; waqf Tanzil 6 (ۖ ×3, ۚ ×2, ۗ ×1). Semua cocok dengan
klaim tim teks dan tim validasi.

### §9.4 — Catatan akhir koordinator

- Cross-check eksternal dossier ini (OpenClaw) dikerjakan tim lain
  secara terpisah dan bukan bagian dossier ini, sesuai penugasan.
  Gemini TIDAK dipakai untuk cross-check dossier ini.
- Gaya transliterasi: tabel anotasi memakai gaya QAC, dossier 2:81–85
  (dan berkas teks) memakai SKB 1987 sesuai standar §2; rekomendasi
  dossier 2:76–80 (SKB 1987 sebagai gaya tunggal) diteruskan.
- Perbandingan tafsir rentang ini seimbang penuh — pertama di Juz 1.
  Di prototipe, ketiga kolom dapat ditampilkan penuh untuk 2:81–85,
  dengan label D-25 pada kolom Kemenag (ringkas) dan Al-Mishbah.
