# Dossier — QS 2:56–60 (Surah Al-Baqarah)

Prototipe Korpus Al-Baqarah, Lab Korpus Al-Qur'an berbahasa Indonesia.
Disusun 2026-11-30 oleh tim koordinator dari empat berkas kerja
(teks & terjemahan, anotasi kata, perbandingan tafsir, validasi).
Standar: `workspace/goals/qur-an-corpus-lab/standar-korpus.md`.
Status dokumen ini: **DOSSIER DRAF** — teks Arab terverifikasi dari berkas
Tanzil v1.1 asli; seluruh butir DRAF (§7) menunggu validasi manusia
sebelum tampil sebagai rujukan. Draf AI tidak pernah tampil sebagai data final.

## Ringkasan eksekutif

- **Perikop:** lanjutan kisah Bani Israil sesudah petir (2:55) — kebangkitan
  sesudah mati agar bersyukur (2:56); naungan awan, manna dan salwa (2:57);
  perintah masuk negeri dan ucapan *ḥiṭṭah* (2:58); penggantian perkataan
  dan azab dari langit (2:59); Musa memohon air, dua belas mata air (2:60).
- **Token: 91** (2:56 = 7; 2:57 = 18; 2:58 = 20; 2:59 = 18; 2:60 = 28).
  QAC = Quran.com API v4 = Tanzil, selisih 0. Bayna.co belum terverifikasi.
- **63 token berkonten + 27 token fungsi tanpa akar + 1 nama diri
  (*Mūsā*, 2:60:3) = 91.**
- **49 akar berbeda, 52 lema; 47 TERVALIDASI, 2 DRAF** (a-l-h *Allāh*,
  2:60:23; n-w-s/ʾ-n-s *unās*, 2:60:17 — keduanya DRAF warisan,
  diperdebatkan). Tidak ada akar DRAF baru pada rentang ini; tidak ada
  akar DRAF karena batas 429 (semua halaman QAC word-by-word terbuka normal).
- **Teks Arab terverifikasi programatis dari berkas Tanzil v1.1 asli**
  (SHA-256 identik dengan dossier 2:26–30 s.d. 2:51–55). Tatweel 0× —
  ketiga kalinya 0 (deret antar-rentang 0/4/1/1/1/0/0). Dagger alif 10,
  alif waslah 20, maddah U+0653 2, mīm kecil iqlab U+06E2 ×1, nol kecil 12
  (terbanyak sejauh ini pada satu rentang), ṣilah yā' kecil U+06E6 ×1,
  alif maqṣūrah 6, rub' ۞ ×1 (awal 2:60), waqf ۖ ×5 + ۚ ×1.
- **Mushaf Madinah: 2:56–57 hlm. 8; 2:58–60 hlm. 9** (DRAF sampai cek cetak;
  kedua kalinya satu rentang 5 ayat terbagi dua halaman, setelah 2:46–50).
  **Rukuk 7 berakhir di 2:59 — TERKONFIRMASI dua saksi independen**
  (Bimas 'ain kecil U+08D6 menutup 2:59; AlQuranCloud ruku 8 mulai 2:60);
  **rub' ke-4 hizb 1 dibuka di 2:60** (Tanzil ۞ + Quran.com rub 4 +
  AlQuranCloud hizbQuarter 4) — menutup prediksi dossier 2:51–55.
- **Penutup 2:56 identik byte-per-byte dengan penutup 2:52**
  (*la'allakum tasykurūn*). **Paralelisme 7:160–162 sudah diperiksa
  kata-per-kata dari berkas Tanzil** (lihat §3.6 dan D-21).
- **Ayat 2:60 (28 token) adalah ayat terpanjang sejauh ini** dalam
  pekerjaan dossier Juz 1, melampaui 2:54 (26 token) — mengoreksi klaim
  "terpanjang kedua" di berkas teks/validasi, yang tidak konsisten
  dengan angka-angka itu sendiri (lihat §9).
- **Tafsir: Hamka lengkap; Kemenag (tahlili dan ringkas) lengkap;
  Quraish Shihab (Al-Mishbah) 2:56 lengkap, 2:57 dan 2:60 hanya kutipan
  sekunder (DRAF), 2:58 dan 2:59 KOSONG/DRAF** — tidak diisi dari tafsir
  lain. Perbandingan pada 2:58–59 karena itu timpang dan harus dinyatakan
  demikian di prototipe.
- **Daftar DRAF gabungan: D-01 s.d. D-41** (§7). Qiraat selain Ḥafṣ
  seluruhnya DRAF, tanpa tabel varian (§6).

## §1 — Metadata

| Butir | Isi | Status |
|---|---|---|
| Surah | ke-2, Al-Baqarah (البقرة, "Sapi Betina") | Terverifikasi |
| Klasifikasi | Madaniyah | Terverifikasi |
| Jumlah ayat | 286 | Terverifikasi |
| Juz | Juz 1 (QS 2:56–60; Juz 1 = QS 1:1 s.d. QS 2:141) | Terverifikasi |
| Halaman Mushaf Madinah | 2:56–57 hlm. 8; 2:58–60 hlm. 9 | **DRAF** — Quran.com API `by_page/8` = 2:49–57 dan `by_page/9` = 2:58–61, dikonfirmasi per ayat lewat `by_key` (2:58, 2:59, 2:60 semuanya `page_number` 9); AlQuranCloud sepakat. Saksi digital kedua/ketiga gagal (tartil.id dan muslimkita.id 404 — D-41). Belum diverifikasi ke Mushaf Madinah cetak |
| Penomoran | Mushaf Madinah, riwayat Ḥafṣ 'an 'Āṣim; basmalah pembuka surah BUKAN ayat bernomor | Terverifikasi (Tanzil txt-2) |
| Rub' / hizb | Tanda rub' ۞ (U+06DE) di kepala QS 2:60 (Tanzil, Bimas, Quran.com sepakat); rub' sebelumnya di 2:44; 2:56–59 rub' ke-3 hizb 1, 2:60 rub' ke-4 hizb 1 | Terverifikasi (berkas + laman Bimas + Quran.com API); status penanda pada cetakan tetap DRAF (D-11) |
| Batas rukuk | Rukuk 7 = 2:47–2:59; rukuk 8 bermula di 2:60 | **Terverifikasi dua saksi independen** (Bimas 'ain kecil U+08D6 menutup 2:59; Quran.com API `ruku_number` 8 mulai 2:60; AlQuranCloud `ruku` = 7 untuk 2:56–59, 8 untuk 2:60). Hipotesis D-35 dossier 2:46–50 kini terkonfirmasi untuk instans 2:59; hipotesis umum (semua instans 'ain kecil = akhir rukuk) tetap DRAF sampai cek cetak (D-35) |
| Struktur perikop | 2:56 menutup kisah petir 2:55 (dibuka *thumma*, tanpa *wa-idh* — satu-satunya ayat di 2:51–60 yang tidak dibuka *wa-idh*); 2:57–2:60 satu rangkaian nikmat → perintah → pelanggaran → azab → nikmat air. Batas giliran dossier (2:51–55 | 2:56–60) adalah batas kerja, bukan batas perikop — jangan potong tampilan di antara 2:55 dan 2:56 (D-34) | Terverifikasi (teks) |

## §2 — Standar edisi yang dipakai (eksplisit)

- **Teks Arab Utsmani:** Tanzil Project, *Tanzil Quran Text (Uthmani,
  Version 1.1)*, CC BY 3.0. Berkas `/tmp/tanzil-uthmani.txt` diunduh langsung
  dari
  `https://tanzil.net/pub/download/index.php?quranType=uthmani&outType=txt-2&marks=true&sajdah=true&rub=true&agree=true`
  — SHA-256
  `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`,
  **identik** dengan SHA-256 yang dicatat dossier 2:26–30, 2:31–35, 2:36–40,
  2:41–45, 2:46–50 dan 2:51–55 serta QuranBench untuk URL unduhan Tanzil
  yang sama (`quranbench.com/colophon`). Jumlah baris 6.266 (6.236 ayat +
  basmalah surah 2–114 menempel pada ayat 1 tiap surah, format txt-2).
  Ayat 2:56–60 dibaca dari berkas (baris `2|56` s.d. `2|60`). Kolom Arab
  Tanzil §3 disisipkan secara programatik dari berkas (bukan diketik ulang),
  lalu dicek ulang secara programatik setelah penulisan.
- **Transliterasi & terjemahan Indonesia:** Bimas Islam, Ditjen Bimbingan
  Masyarakat Islam, Kemenag RI — *Al-Qur'an dan Terjemahannya: Edisi
  Penyempurnaan 2019* (LPMQ). Transliterasi mengikuti standar SKB 1987.
  Tanda (a)/(un)/(u)/(n) adalah penanda waqaf Kemenag. **Pembacaan langsung
  laman Bimas** (`bimasislam.kemenag.go.id/al-quran/al-baqarah`, diunduh ulang
  via curl 2026-11-30, 200 OK, 1.081.605 byte; ukuran sama persis dengan
  salinan yang dipakai dossier 2:31–35 s.d. 2:51–55) — kolom Arab Bimas,
  transliterasi, dan terjemahan Indonesia §3 adalah **hasil baca langsung
  Bimas**, bukan rekonstruksi dari sumber turunan; kolom Arab Bimas dan Latin
  dicocokkan ganda lewat ekstraksi teks laman DAN objek JSON terstruktur
  yang tertanam di laman (keduanya cocok kata-per-kata). **Label "Edisi
  Penyempurnaan 2019" tetap tidak tampak eksplisit pada laman yang dibaca**
  (0 kemunculan string "2019") — atribusi edisi 2019 tetap DRAF (D-05)
  sampai dicocokkan ke PDF/cetakan resmi LPMQ 2019.
- **Terjemahan Inggris:** Saheeh International (ejaan "Saheeh" terverifikasi
  dari AlQuran Cloud edisi `en.sahih`, kolom `name` dan `englishName`;
  tahun edisi masih DRAF). Terverifikasi identik kata-per-kata di dua sumber
  independen — AlQuran Cloud API `en.sahih` dan Quran.com API resource 20 —
  kecuali perbedaan penyajian kurung/sisipan (D-63): Quran.com menambahkan
  "[i.e., Jerusalem]" + "[i.e., sins]" + catatan kaki ¹ (2:58),
  "[i.e., plague]" (2:59), "[i.e., tribe]" + "Allāh" bermacron (2:60);
  AlQuran Cloud tanpa sisipan itu.
- **Morfologi:** Quranic Arabic Corpus Leeds (QAC), halaman word-by-word
  (`corpus.quran.com/wordbyword.jsp?chapter=2&verse=56`, `verse=58`,
  `verse=60` — ketiganya terbuka tanpa 429; 2:57 dan 2:59 tercakup dalam
  halaman yang sama), disilang-cek dengan Quran.com API v4
  (`/verses/by_key/2:56…60?words=true`). **Bayna.co belum terverifikasi**
  (pola URL `bayna.co/2/56` 404; lewat fetch teks hanya beranda umpan
  komunitas — D-33). **Halaman morfologi QAC per kata berstatus sengketa
  antar-agen, lihat §9 butir 3 dan D-40** — jangan nyatakan akar apa pun
  TERVALIDASI semata-mata dari halaman word-by-word tanpa catatan itu.
- **Perbandingan tafsir:** Hamka, *Tafsir Al-Azhar*; M. Quraish Shihab,
  *Tafsir Al-Mishbah* Jilid 1 (Lentera Hati); Kemenag, *Al-Qur'an dan
  Tafsirnya* (tahlili sebagai acuan utama; poin yang hanya ada di versi
  ringkas/wajiz dinyatakan terpisah sebagai "Kemenag (ringkas)").
  Ringkasan memakai kata-kata sendiri, bukan kutipan panjang (hak cipta).
  Nomor jilid/halaman persis belum terverifikasi dari edisi cetak = DRAF
  (D-07/D-50). Uraian kosong TIDAK boleh diisi dari tafsir lain.
- **Qiraat:** bacaan acuan Ḥafṣ 'an 'Āṣim; seluruh lapisan qiraat selain
  Ḥafṣ berstatus DRAF; tidak ada tabel varian pada tahap ini (§6, D-10).
- **Asbabun nuzul / urutan turun:** tidak ada klaim dalam dossier ini.
  Kisah Musa di 2:56–60 adalah qiṣaṣ (kisah), bukan sebab turunnya ayat
  (D-08, D-22). Angka "revelation order 87" untuk Al-Baqarah hanya dari
  sumber sekunder dan berlaku per surah, bukan per ayat.

## §3 — Teks per ayat

Kolom Arab (Tanzil) adalah teks otoritatif dossier ini. Kolom Arab (Bimas)
ditampilkan berdampingan sebagai saksi ortografi kedua — **bukan teks
Utsmani Tanzil, tidak boleh disalin ke kolom Arab** (D-02). Transliterasi
adalah bacaan langsung Bimas (SKB 1987, tetap DRAF sampai cetakan — D-04).
Terjemahan Indonesia adalah bacaan langsung Bimas (atribusi 2019 DRAF —
D-05). Sisipan dalam kurung pada terjemahan 2019 — "(Ingatlah)",
"(Baitulmaqdis)", "(berbagai makanan)", "(dari dosa-dosa kami)",
"(karunia)", "(perintah lain)", "(curahan)", "(batu itu)",
"(masing-masing)", "(yang diberikan)" — adalah **tafsir/penjelas, bukan
terjemahan harfiah**; catatan kaki no. 28 juga tafsir, bukan terjemahan
(D-31, D-66).

### §3.1 — QS 2:56

- **Arab (Tanzil Utsmani v1.1):** ثُمَّ بَعَثْنَٰكُم مِّنۢ بَعْدِ مَوْتِكُمْ لَعَلَّكُمْ تَشْكُرُونَ
- **Arab (Bimas, baca langsung):** ثُمَّ بَعَثْنٰكُمْ مِّنْۢ بَعْدِ مَوْتِكُمْ لَعَلَّكُمْ تَشْكُرُوْنَ
- **Transliterasi (Bimas, SKB 1987):** Ṡumma ba‘aṡnākum mim ba‘di mautikum la‘allakum tasykurūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Kemudian, Kami membangkitkan kamu setelah kematianmu agar kamu bersyukur.
- **Terjemahan Inggris (Saheeh International):** Then We revived you after your death that perhaps you would be grateful.
- **Waqf:** tidak ada tanda waqf (Tanzil maupun Bimas).
- **Catatan kesinambungan (D-16, D-34, D-65):** penutup *la'allakum
  tasykurūn* IDENTIK byte-per-byte dengan penutup 2:52
  (ثُمَّ عَفَوْنَا عَنكُم مِّنۢ بَعْدِ ذَٰلِكَ لَعَلَّكُمْ تَشْكُرُونَ) —
  diverifikasi programatik dari berkas Tanzil. Ayat ini menutup kisah
  petir 2:55 (sambaran halilintar → dibangkitkan sesudah mati) dan dibuka
  *thumma* tanpa *wa-idh*. Terjemahan Bimas 2:56 dibuka "Kemudian,"
  (tanpa "(Ingatlah)"), sama seperti Saheeh tanpa "[recall]" — berbeda
  dengan 2:58 dan 2:60 yang dibuka "(Ingatlah) / [recall]".

### §3.2 — QS 2:57

- **Arab (Tanzil Utsmani v1.1):** وَظَلَّلْنَا عَلَيْكُمُ ٱلْغَمَامَ وَأَنزَلْنَا عَلَيْكُمُ ٱلْمَنَّ وَٱلسَّلْوَىٰ ۖ كُلُوا۟ مِن طَيِّبَٰتِ مَا رَزَقْنَٰكُمْ ۖ وَمَا ظَلَمُونَا وَلَٰكِن كَانُوٓا۟ أَنفُسَهُمْ يَظْلِمُونَ
- **Arab (Bimas, baca langsung):** وَظَلَّلْنَا عَلَيْكُمُ الْغَمَامَ وَاَنْزَلْنَا عَلَيْكُمُ الْمَنَّ وَالسَّلْوٰى ۗ كُلُوْا مِنْ طَيِّبٰتِ مَا رَزَقْنٰكُمْ ۗ وَمَا ظَلَمُوْنَا وَلٰكِنْ كَانُوْٓا اَنْفُسَهُمْ يَظْلِمُوْنَ
- **Transliterasi (Bimas, SKB 1987):** Wa ẓallalnā ‘alaikumul-gamāma wa anzalnā ‘alaikumul-manna was-salwā, kulū min ṭayyibāti mā razaqnākum, wa mā ẓalamūnā wa lākin kānū anfusahum yaẓlimūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Kami menaungi kamu dengan awan dan Kami menurunkan kepadamu manna dan salwa. Makanlah (makanan) yang baik-baik dari rezeki yang telah Kami berikan kepadamu. Mereka tidak menzalimi Kami, tetapi justru merekalah yang menzalimi diri sendiri.
- **Terjemahan Inggris (Saheeh International):** And We shaded you with clouds and sent down to you manna and quails, [saying], "Eat from the good things with which We have provided you." And they wronged Us not - but they were [only] wronging themselves.
- **Waqf:** ۖ ×2 (Tanzil) / ۗ ×2 (Bimas) — sesudah *as-salwá* dan sesudah *razaqnākum*; jumlah dan posisi sepakat, tanda berbeda.
- **Catatan kaki Bimas #28 (baca langsung dari JSON laman, teks penjelas —
  bukan terjemahan):** "Manna ialah sejenis madu, sedangkan salwa ialah
  sejenis burung puyuh." Penanda "28)" menempel sesudah "salwa." pada teks
  terjemahan laman (juga pada varian B Quran.com, penanda ¹). Identifikasi
  manna = madu dan salwa = burung puyuh adalah tafsir/penjelas (D-17,
  D-31, D-66). Saheeh menerjemahkan *as-salwā* sebagai "quails" di dalam
  teks terjemahan itu sendiri, sedangkan Bimas mempertahankan "salwa"
  tanpa terjemahan di teks dan menjelaskannya di catatan kaki.

### §3.3 — QS 2:58

- **Arab (Tanzil Utsmani v1.1):** وَإِذْ قُلْنَا ٱدْخُلُوا۟ هَٰذِهِ ٱلْقَرْيَةَ فَكُلُوا۟ مِنْهَا حَيْثُ شِئْتُمْ رَغَدًا وَٱدْخُلُوا۟ ٱلْبَابَ سُجَّدًا وَقُولُوا۟ حِطَّةٌ نَّغْفِرْ لَكُمْ خَطَٰيَٰكُمْ ۚ وَسَنَزِيدُ ٱلْمُحْسِنِينَ
- **Arab (Bimas, baca langsung):** وَاِذْ قُلْنَا ادْخُلُوْا هٰذِهِ الْقَرْيَةَ فَكُلُوْا مِنْهَا حَيْثُ شِئْتُمْ رَغَدًا وَّادْخُلُوا الْبَابَ سُجَّدًا وَّقُوْلُوْا حِطَّةٌ نَّغْفِرْ لَكُمْ خَطٰيٰكُمْ ۗ وَسَنَزِيْدُ الْمُحْسِنِيْنَ
- **Transliterasi (Bimas, SKB 1987):** Wa iż qulnadkhulū hāżihil-qaryata fakulū minhā ḥaiṡu syi'tum ragadaw wadkhulul- bāba sujjadaw wa qūlū ḥiṭṭatun nagfir lakum khaṭāyākum, wa sanazīdul-muḥsinīn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** (Ingatlah) ketika Kami berfirman, "Masuklah ke negeri ini (Baitulmaqdis). Lalu, makanlah dengan nikmat (berbagai makanan) yang ada di sana sesukamu. Masukilah pintu gerbangnya sambil membungkuk dan katakanlah, 'Bebaskanlah kami (dari dosa-dosa kami),' niscaya Kami mengampuni kesalahan-kesalahanmu. Kami akan menambah (karunia) kepada orang-orang yang berbuat kebaikan."
- **Terjemahan Inggris (Saheeh International):** And [recall] when We said, "Enter this city and eat from it wherever you will in [ease and] abundance, and enter the gate bowing humbly and say, 'Relieve us of our burdens.' We will [then] forgive your sins for you, and We will increase the doers of good [in goodness and reward]."
- **Waqf:** ۚ ×1 (Tanzil) / ۗ ×1 (Bimas) — sesudah *khaṭāyākum* (sebelum
  *wa sanazīdu*); satu-satunya kemunculan ۚ pada rentang ini.
- **Catatan redaksi (D-61):** *sujjadan* diterjemahkan Bimas 2019 "sambil
  membungkuk" — redaksi lama memakai "sambil bersujud" (§3.7). Saheeh:
  "bowing humbly". *Ragadan* diterjemahkan "dengan nikmat (berbagai
  makanan)"; redaksi lama "yang banyak lagi enak". Sisipan
  "(Baitulmaqdis)" ditulis satu kata pada 2019 (redaksi lama "(Baitul
  Maqdis)" dua kata; varian B juga "(Baitulmaqdis)"). *Ḥiṭṭah*
  diterjemahkan "Bebaskanlah kami (dari dosa-dosa kami)" — sisipan
  "(dari dosa-dosa kami)" adalah penjelas; Saheeh: "Relieve us of our
  burdens."

### §3.4 — QS 2:59

- **Arab (Tanzil Utsmani v1.1):** فَبَدَّلَ ٱلَّذِينَ ظَلَمُوا۟ قَوْلًا غَيْرَ ٱلَّذِى قِيلَ لَهُمْ فَأَنزَلْنَا عَلَى ٱلَّذِينَ ظَلَمُوا۟ رِجْزًا مِّنَ ٱلسَّمَآءِ بِمَا كَانُوا۟ يَفْسُقُونَ
- **Arab (Bimas, baca langsung):** فَبَدَّلَ الَّذِيْنَ ظَلَمُوْا قَوْلًا غَيْرَ الَّذِيْ قِيْلَ لَهُمْ فَاَنْزَلْنَا عَلَى الَّذِيْنَ ظَلَمُوْا رِجْزًا مِّنَ السَّمَاۤءِ بِمَا كَانُوْا يَفْسُقُوْنَ ࣖ
- **Transliterasi (Bimas, SKB 1987):** Fabaddalal-lażīna ẓalamū qaulan gairal-lażī qīla lahum fa anzalnā ‘alal-lażīna ẓalamū rijzam minas-samā'i bimā kānū yafsuqūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Lalu, orang-orang yang zalim mengganti perintah dengan (perintah lain) yang tidak diperintahkan kepada mereka. Maka, Kami menurunkan malapetaka dari langit kepada orang-orang yang zalim itu karena mereka selalu berbuat fasik.
- **Terjemahan Inggris (Saheeh International):** But those who wronged changed [those words] to a statement other than that which had been said to them, so We sent down upon those who wronged a punishment from the sky because they were defiantly disobeying.
- **Waqf:** tidak ada tanda waqf (Tanzil maupun Bimas). Bimas menutup ayat
  dengan 'ain kecil U+08D6 (ࣖ) — itu penanda akhir rukuk, bukan tanda
  waqf (D-35).
- **Catatan redaksi (D-61):** *rijzan* diterjemahkan 2019 "malapetaka" —
  kata "malapetaka" TIDAK ADA padanannya pada redaksi lama, yang hanya
  menulis "Kami timpakan atas orang-orang yang zalim itu dari langit"
  tanpa objek (§3.7). Saheeh: "a punishment". "Selalu berbuat fasik"
  (2019) vs "berbuat fasik" (lama) — "selalu" adalah tambahan 2019
  (varian B menuliskannya dalam kurung: "(selalu)").

### §3.5 — QS 2:60

- **Arab (Tanzil Utsmani v1.1):** ۞ وَإِذِ ٱسْتَسْقَىٰ مُوسَىٰ لِقَوْمِهِۦ فَقُلْنَا ٱضْرِب بِّعَصَاكَ ٱلْحَجَرَ ۖ فَٱنفَجَرَتْ مِنْهُ ٱثْنَتَا عَشْرَةَ عَيْنًا ۖ قَدْ عَلِمَ كُلُّ أُنَاسٍ مَّشْرَبَهُمْ ۖ كُلُوا۟ وَٱشْرَبُوا۟ مِن رِّزْقِ ٱللَّهِ وَلَا تَعْثَوْا۟ فِى ٱلْأَرْضِ مُفْسِدِينَ
- **Arab (Bimas, baca langsung):** ۞ وَاِذِ اسْتَسْقٰى مُوْسٰى لِقَوْمِهٖ فَقُلْنَا اضْرِبْ بِّعَصَاكَ الْحَجَرَۗ  فَانْفَجَرَتْ مِنْهُ اثْنَتَا عَشْرَةَ عَيْنًا ۗ قَدْ عَلِمَ كُلُّ اُنَاسٍ مَّشْرَبَهُمْ ۗ كُلُوْا وَاشْرَبُوْا مِنْ رِّزْقِ اللّٰهِ وَلَا تَعْثَوْا فِى الْاَرْضِ مُفْسِدِيْنَ
- **Transliterasi (Bimas, SKB 1987):** Wa iżistasqā mūsā liqaumihī faqulnaḍrib bi‘aṣākal-ḥajar(a), fanfajarat minhuṡnatā ‘asyrata ‘ainā(n), qad ‘alima kullu unāsim masyrabahum, kulū wasyrabū mir rizqillāhi wa lā ta‘ṡau fil-arḍi mufsidīn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** (Ingatlah) ketika Musa memohon (curahan) air untuk kaumnya. Lalu, Kami berfirman, "Pukullah batu itu dengan tongkatmu!" Maka, memancarlah darinya (batu itu) dua belas mata air. Setiap suku telah mengetahui tempat minumnya (masing-masing). Makan dan minumlah rezeki (yang diberikan) Allah dan janganlah melakukan kejahatan di bumi dengan berbuat kerusakan.
- **Terjemahan Inggris (Saheeh International):** And [recall] when Moses prayed for water for his people, so We said, "Strike with your staff the stone." And there gushed forth from it twelve springs, and every people knew its watering place. "Eat and drink from the provision of Allah, and do not commit abuse on the earth, spreading corruption."
- **Waqf:** ۖ ×3 (Tanzil) / ۗ ×3 (Bimas) — sesudah *al-ḥajar*, sesudah
  *'aynan*, sesudah *mashrabahum*; Bimas menempelkan satu tanda pada
  *al-ḥajar* tanpa spasi (الْحَجَرَۗ), dua lainnya berdiri sendiri.
- **Catatan redaksi (D-61):** *ta'ṡaw* diterjemahkan 2019 "melakukan
  kejahatan" — redaksi lama memakai "berkeliaran" (§3.7). Saheeh: "do not
  commit abuse … spreading corruption". "Sungguh tiap-tiap suku" (lama)
  → "Setiap suku" (2019). "(curahan)" dan "(batu itu)" adalah sisipan
  penjelas 2019. Tanda rub' ۞ di kepala ayat pada kedua sumber; ayat ini
  membuka rukuk 8 dan rub' el-hizb 4.
- **Catatan kesinambungan (D-65):** lima ayat ini satu rangkaian narasi
  Bani Israil yang berlanjut dari 2:51–55 (dosa → ampunan → tuntutan
  melihat Allah → sambar halilintar → dibangkitkan → dinaungi/diberi
  manna-salwa → perintah masuk negeri → penggantian perintah → azab →
  air dari batu). Prototipe JANGAN menampilkan 2:56–60 sebagai lima ayat
  yang terputus tanpa penanda kesinambungan narasi.

### §3.6 — Paralelisme lintas-surah 7:160–162 (sudah diperiksa kata-per-kata dari berkas Tanzil)

- **7:160 paralel 2:57 dan 2:60.** Memuat *qad 'alima kullu unāsin
  mashrabahum* yang **identik** dengan 2:60, dan hampir seluruh 2:57
  dengan perbedaan: *'alayhim* (7:160) vs *'alaykum* (2:57);
  *fanbajasat* (7:160) vs *fanfajarat* (2:60); *ithnatay 'ashrata
  asbāṭan umaman* (7:160) vs *ithnatā 'ashrata 'aynan* (2:60);
  *wa-anzalnā 'alayhim al-manna wa as-salwá* identik kecuali pronomina;
  *wa mā ẓalamūnā wa lākin kānū anfusahum yaẓlimūn* identik.
- **7:161 paralel 2:58** dengan perbedaan: *uskunū* (7:161) vs
  *udkhulū* (2:58); urutan *wa qūlū ḥiṭṭatun wa-udkhulū al-bāba
  sujjadan* (7:161) vs *wa-udkhulū al-bāba sujjadan wa qūlū ḥiṭṭatun*
  (2:58); 7:161 tanpa *raghadan* dan tanpa *fa-kulū* terpisah (memakai
  *wa kulū*); *khaṭī'ātikum* (7:161) vs *khaṭāyākum* (2:58);
  *sanazīdu* (7:161) vs *wa sanazīdu* (2:58).
- **7:162 paralel 2:59** dengan perbedaan: *minhum* tambahan (7:162);
  *fa-arsalnā 'alayhim* (7:162) vs *fa-anzalnā 'alā alladhīna ẓalamū*
  (2:59); *bimā kānū yaẓlimūn* (7:162) vs *bimā kānū yafsuqūn* (2:59).
- **Konsekuensi:** tafsir perikop ini wajib merujuk 7:160–162 dan menulis
  perbedaan di atas secara eksplisit; jangan samakan *fanbajasat* dengan
  *fanfajarat*, *uskunū* dengan *udkhulū*, atau *yafsuqūn* dengan
  *yaẓlimūn*; jangan jadikan 7:160–162 sebagai "tafsir" 2:57–2:60 tanpa
  label perbandingan antar-surah (D-21).

### §3.7 — Perbedaan redaksi terjemahan Indonesia antar sumber

Tiga redaksi terbukti beredar untuk rentang ini (D-05). **Redaksi lama
(pra-2019)** — AlQuran Cloud `id.indonesian`, diambil langsung 2026-11-30
(teks agent; koreksi atas klaim validasi D-29 — lihat §9 butir 5):

- 2:56: "Setelah itu Kami bangkitkan kamu sesudah kamu mati, supaya kamu bersyukur."
- 2:57: "Dan Kami naungi kamu dengan awan, dan Kami turunkan kepadamu "manna" dan "salwa". Makanlah dari makanan yang baik-baik yang telah Kami berikan kepadamu; dan tidaklah mereka menganiaya Kami; akan tetapi merekalah yang menganiaya diri mereka sendiri."
- 2:58: "Dan (ingatlah), ketika Kami berfirman: "Masuklah kamu ke negeri ini (Baitul Maqdis), dan makanlah dari hasil buminya, yang banyak lagi enak dimana yang kamu sukai, dan masukilah pintu gerbangnya sambil bersujud, dan katakanlah: "Bebaskanlah kami dari dosa", niscaya Kami ampuni kesalahan-kesalahanmu, dan kelak Kami akan menambah (pemberian Kami) kepada orang-orang yang berbuat baik"."
- 2:59: "Lalu orang-orang yang zalim mengganti perintah dengan (mengerjakan) yang tidak diperintahkan kepada mereka. Sebab itu Kami timpakan atas orang-orang yang zalim itu dari langit, karena mereka berbuat fasik."
- 2:60: "Dan (ingatlah) ketika Musa memohon air untuk kaumnya, lalu Kami berfirman: "Pukullah batu itu dengan tongkatmu". Lalu memancarlah daripadanya dua belas mata air. Sungguh tiap-tiap suku telah mengetahui tempat minumnya (masing-masing). Makan dan minumlah rezeki (yang diberikan) Allah, dan janganlah kamu berkeliaran di muka bumi dengan berbuat kerusakan."

**Redaksi 2019** (Bimas baca langsung, §3.1–§3.5) berbeda dari redaksi lama
pada kelima ayat, antara lain: "Setelah itu Kami bangkitkan … supaya" →
"Kemudian, Kami membangkitkan … agar" (2:56); "Dan Kami naungi … dan Kami
turunkan … "manna" dan "salwa" … menganiaya" → "Kami menaungi … dan Kami
menurunkan … manna dan salwa … menzalimi" (2:57); "Masuklah kamu …
(Baitul Maqdis) … sambil bersujud … "Bebaskanlah kami dari dosa" …
Kami ampuni … kelak Kami akan menambah (pemberian Kami)" →
"Masuklah … (Baitulmaqdis). Lalu, makanlah dengan nikmat … sambil
membungkuk … 'Bebaskanlah kami (dari dosa-dosa kami),' … Kami
mengampuni … Kami akan menambah (karunia)" (2:58); tanpa objek *rijz* →
"malapetaka" sebagai objek; "berbuat fasik" → "selalu berbuat fasik"
(2:59); "berkeliaran di muka bumi" → "melakukan kejahatan di bumi",
"Sungguh tiap-tiap suku" → "Setiap suku" (2:60).

**Varian B — Quran.com API resource 33 (redaksi ketiga, BUKAN 2019 dan
bukan redaksi lama; jangan sebut "2019")** — berbeda dari 2019 pada
kelima ayat; pola sistematisnya (pembuka "Dan", "Kami ampuni/turunkan" vs
"Kami mengampuni/menurunkan", "bagi" vs "kepada") berlaku sebagai alat
uji: redaksi yang memakai pola itu bukan 2019:

- 2:56 — 2019: "Kemudian, Kami membangkitkan kamu setelah kematianmu agar kamu bersyukur." vs resource 33: "Kemudian, Kami membangkitkan kamu setelah kamu mati, agar kamu bersyukur."
- 2:57 — 2019: "Kami menaungi kamu dengan awan dan Kami menurunkan kepadamu manna dan salwa.²⁸⁾ …" vs resource 33: "Dan Kami menaungi kamu dengan awan, dan Kami menurunkan kepadamu manna dan salwa. …" (tanpa nomor catatan kaki).
- 2:58 — 2019: "(Ingatlah) ketika Kami berfirman, "Masuklah ke negeri ini (Baitulmaqdis). Lalu, makanlah … niscaya Kami mengampuni … Kami akan menambah (karunia) kepada orang-orang yang berbuat kebaikan."" vs resource 33: "Dan (ingatlah) ketika Kami berfirman, "Masuklah kamu ke negeri ini (Baitulmaqdis), maka makanlah … niscaya Kami ampuni … Dan Kami akan menambah (karunia) bagi orang-orang yang berbuat kebaikan.""
- 2:59 — 2019: "Lalu, orang-orang yang zalim mengganti perintah dengan (perintah lain) yang tidak diperintahkan kepada mereka. Maka, Kami menurunkan malapetaka dari langit kepada orang-orang yang zalim itu karena mereka selalu berbuat fasik." vs resource 33: "Lalu orang-orang yang zalim mengganti perintah dengan (perintah lain) yang tidak diperintahkan kepada mereka. Maka Kami turunkan malapetaka dari langit kepada orang-orang yang zalim itu, karena mereka (selalu) berbuat fasik."
- 2:60 — 2019: "(Ingatlah) ketika Musa memohon (curahan) air untuk kaumnya. Lalu, Kami berfirman, "Pukullah batu itu dengan tongkatmu!" Maka, memancarlah darinya (batu itu) dua belas mata air. … Makan dan minumlah rezeki (yang diberikan) Allah dan janganlah melakukan kejahatan di bumi dengan berbuat kerusakan." vs resource 33: "Dan (ingatlah) ketika Musa memohon air untuk kaumnya, lalu Kami berfirman, "Pukullah batu itu dengan tongkatmu!" Maka memacarlah darinya dua belas mata air. … Makan dan minumlah dari rezeki (yang diberikan) Allah, dan janganlah kamu melakukan kejahatan di bumi dengan berbuat kerusakan." — **"memacarlah" bukan kata bahasa Indonesia yang benar** (seharusnya "memancarlah"); salah ketik ini adalah bukti tambahan bahwa resource 33 adalah redaksi ketiga yang berdiri sendiri (D-36, D-62).

## §4 — Anotasi kata (morfologi)

Sumber: Quranic Arabic Corpus Leeds (QAC), halaman word-by-word
(`wordbyword.jsp?chapter=2&verse=56/58/60`; 2:57 dan 2:59 tercakup dalam
halaman yang sama), disilang-cek dengan Quran.com API v4
(`by_key/2:56…60?words=true`). Kolom Arab pada tabel di bawah mengikuti
tampilan QAC/Quran.com; **kolom Arab otoritatif adalah §3 (Tanzil)** —
bila ada selisih ortografi (mis. tatweel tambahan Quran.com, D-26),
§3 yang berlaku. Kolom transliterasi pada tabel ini memakai gaya QAC,
bukan SKB 1987 Bimas (§3 memakai SKB 1987) — jangan dicampur (D-04).
Kolom "Posisi" memakai penomoran QAC (ayat:token). Akar ditulis dengan
transliterasi konsonan (ʾ = hamzah, ʿ = ʿayn).

### §4.1 — Hitungan token

| Ayat | QAC | Quran.com API v4* | Bayna.co | Selisih |
|---|---|---|---|---|
| 2:56 | 7 | 7 | — (D-33) | 0 |
| 2:57 | 18 | 18 | — (D-33) | 0 |
| 2:58 | 20 | 20 | — (D-33) | 0 |
| 2:59 | 18 | 18 | — (D-33) | 0 |
| 2:60 | 28 | 28 | — (D-33) | 0 |
| **Total** | **91** | **91** | — | **0** |

\* API v4 mengembalikan 8/19/21/19/29 "words" mentah karena penanda akhir
ayat (٥٦…٦٠) ikut terhitung sebagai satu word; dikurangi penanda itu =
7/18/20/18/28, cocok dengan QAC (D-11). Hitungan pisah-spasi dari berkas
Tanzil (termasuk token penanda yang berdiri sendiri): 2:56 = 7, 2:57 = 20,
2:58 = 21, 2:59 = 18, 2:60 = 32; total 98. Tanpa token penanda (ۖ/ۚ/۞):
2:56 = 7, 2:57 = 18, 2:58 = 20, 2:59 = 18, 2:60 = 28; **total 91** —
sama persis dengan QAC. Bimas: 98 termasuk token, **91 tanpa token** —
sama persis dengan Tanzil. Tidak ada selisih segmentasi jenis *yā
ayyuhā* (2:21), *yā Ādamu* (2:33/2:35), atau pemisahan prefiks (2:40)
pada kelima ayat ini. *wa-idhi* (2:60:1) dihitung QAC dan Quran.com
sebagai **satu** token; QAC 2:60:1 menampilkan penanda awal bagian
(section mark) sebelum *wa-idhi*.

### §4.2 — QS 2:56 (7 token)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| ثُمَّ | thumma | 2:56:1 | — (ḥarf ʿaṭf) | kemudian | fungsi, tanpa akar |
| بَعَثْنَٰكُم | baʿathnākum | 2:56:2 | b-ʿ-th | Kami telah membangkitkan kamu (māḍī bentuk I, 1pl + kum mafʿūl; *baʿatha* di sini = membangkitkan sesudah mati) | TERVALIDASI |
| مِن | min | 2:56:3 | — (ḥarf jarr) | dari/sesudah (bagian dari *min baʿdi mawtikum*) | fungsi, tanpa akar |
| بَعْدِ | baʿdi | 2:56:4 | b-ʿ-d | sesudah (majrūr; muḍāf; akar sama dengan *baʿdihi* 2:51:10) | TERVALIDASI |
| مَوْتِكُمْ | mawtikum | 2:56:5 | m-w-t | kematianmu (majrūr; muḍāf ilayh *baʿdi*; + ḍamīr 2mp) | TERVALIDASI |
| لَعَلَّكُمْ | laʿallakum | 2:56:6 | — (laʿalla + ḍamīr) | agar/supaya kamu (ḥarf tarajjī; *kum* ism *laʿalla* manṣūb) | fungsi, tanpa akar |
| تَشْكُرُونَ | tashkurūna | 2:56:7 | sh-k-r | kamu bersyukur (muḍāriʿ marfūʿ 2mp; khabar *laʿalla*; akar sama dengan *tashkurūna* 2:52:8) | TERVALIDASI |

### §4.3 — QS 2:57 (18 token)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَظَلَّلْنَا | waẓallalnā | 2:57:1 | ẓ-l-l | dan Kami telah menaungi (māḍī bentuk II, 1pl; *ẓallala* = memberi naungan) | TERVALIDASI |
| عَلَيْكُمُ | ʿalaykumu | 2:57:2 | — (ʿalā + ḍamīr) | atas kamu (mutaʿalliq *ẓallalnā*) | fungsi, tanpa akar |
| ٱلْغَمَامَ | l-ghamāma | 2:57:3 | gh-m-m | awan (manṣūb; mafʿūl bih *ẓallalnā*) | TERVALIDASI |
| وَأَنزَلْنَا | wa-anzalnā | 2:57:4 | n-z-l | dan Kami telah menurunkan (māḍī bentuk IV, 1pl) | TERVALIDASI |
| عَلَيْكُمُ | ʿalaykumu | 2:57:5 | — (ʿalā + ḍamīr) | kepadamu (mutaʿalliq *anzalnā*) | fungsi, tanpa akar |
| ٱلْمَنَّ | l-manna | 2:57:6 | m-n-n | manna (manṣūb; mafʿūl bih *anzalnā*; kata serapan yang QAC beri akar m-n-n — status akar lihat D-06/D-17) | TERVALIDASI |
| وَٱلسَّلْوَىٰ | wal-salwā | 2:57:7 | s-l-w | dan salwa / burung puyuh (manṣūb; maʿṭūf pada *l-manna*) | TERVALIDASI |
| كُلُوا۟ | kulū | 2:57:8 | ʾ-k-l | makanlah (perintah bentuk I, 2mp; awal jumlah maqūl yang tersirat) | TERVALIDASI |
| مِن | min | 2:57:9 | — (ḥarf jarr) | dari | fungsi, tanpa akar |
| طَيِّبَٰتِ | ṭayyibāti | 2:57:10 | ṭ-y-b | (makanan) yang baik-baik (jamak feminin, majrūr sesudah *min*) | TERVALIDASI |
| مَا | mā | 2:57:11 | — (ism mawṣūl) | yang (relatif; naʿt *ṭayyibāti*) | fungsi, tanpa akar |
| رَزَقْنَٰكُمْ | razaqnākum | 2:57:12 | r-z-q | Kami telah memberi rezeki kepadamu (māḍī bentuk I, 1pl + kum mafʿūl; ṣilah *mā*) | TERVALIDASI |
| وَمَا | wamā | 2:57:13 | — (wāw + mā nāfiyah) | dan tidak (wāw isti'nāfiyyah + *mā* nāfiyah) | fungsi, tanpa akar |
| ظَلَمُونَا | ẓalamūnā | 2:57:14 | ẓ-l-m | mereka menzalimi Kami (māḍī bentuk I, 3mp + *nā* mafʿūl) | TERVALIDASI |
| وَلَٰكِن | walākin | 2:57:15 | — (ḥarf istidrāk) | tetapi (wāw isti'nāfiyyah + *lākin*) | fungsi, tanpa akar |
| كَانُوٓا۟ | kānū | 2:57:16 | k-w-n | mereka adalah (māḍī 3mp; ism *kāna* = ḍamīr wāw) | TERVALIDASI |
| أَنفُسَهُمْ | anfusahum | 2:57:17 | n-f-s | diri mereka (jamak *nafs*, manṣūb; mafʿūl bih *yaẓlimūna*) | TERVALIDASI |
| يَظْلِمُونَ | yaẓlimūna | 2:57:18 | ẓ-l-m | mereka menzalimi (muḍāriʿ marfūʿ 3mp; khabar *kāna*; akar sama dengan 2:57:14) | TERVALIDASI |

### §4.4 — QS 2:58 (20 token)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَإِذْ | wa-idh | 2:58:1 | — (wāw + ẓarf zamān) | dan (ingatlah) ketika (paralel 2:51:1) | fungsi, tanpa akar |
| قُلْنَا | qulnā | 2:58:2 | q-w-l | Kami berfirman (māḍī bentuk I, 1pl) | TERVALIDASI |
| ٱدْخُلُوا۟ | udkhulū | 2:58:3 | d-kh-l | masuklah (perintah bentuk I, 2mp) | TERVALIDASI |
| هَٰذِهِ | hādhihi | 2:58:4 | — (ism isyārah) | ini (feminin; naʿt/badal bagi *al-qaryata* — D-15) | fungsi, tanpa akar |
| ٱلْقَرْيَةَ | l-qaryata | 2:58:5 | q-r-y | negeri/kota ini (manṣūb; mafʿūl bih *udkhulū*) | TERVALIDASI |
| فَكُلُوا۟ | fakulū | 2:58:6 | ʾ-k-l | lalu makanlah (perintah bentuk I, 2mp; fā' ʿāṭifah; akar sama dengan *kulū* 2:57:8) | TERVALIDASI |
| مِنْهَا | minhā | 2:58:7 | — (min + ḍamīr) | darinya (hā' merujuk *al-qaryah*; mutaʿalliq *kulū*) | fungsi, tanpa akar |
| حَيْثُ | ḥaythu | 2:58:8 | — (ẓarf makān) | di mana pun (QAC: LOC adverb tanpa akar — dihitung fungsi; bila diputuskan akar ḥ-y-th, hitungan berubah menjadi 64 berkonten, 26 fungsi, 50 akar — D-06) | fungsi, tanpa akar |
| شِئْتُمْ | shi'tum | 2:58:9 | sh-y-ʾ | kamu kehendaki (māḍī bentuk I, 2mp; muḍāf ilayh *ḥaythu*) | TERVALIDASI |
| رَغَدًا | raghadan | 2:58:10 | r-gh-d | dengan nikmat / berlimpah (nakirah, manṣūb; ḥāl; akar sama dengan *raghadan* 2:35:10) | TERVALIDASI |
| وَٱدْخُلُوا۟ | wa-udkhulū | 2:58:11 | d-kh-l | dan masuklah (perintah bentuk I, 2mp; akar sama dengan 2:58:3) | TERVALIDASI |
| ٱلْبَابَ | l-bāba | 2:58:12 | b-w-b | pintu gerbang (manṣūb; mafʿūl bih *udkhulū*) | TERVALIDASI |
| سُجَّدًا | sujjadan | 2:58:13 | s-j-d | sambil bersujud (ism fāʿil bentuk I, jamak maskulin, manṣūb; ḥāl) | TERVALIDASI |
| وَقُولُوا۟ | waqūlū | 2:58:14 | q-w-l | dan katakanlah (perintah bentuk I, 2mp; akar sama dengan *qulnā* 2:58:2) | TERVALIDASI |
| حِطَّةٌ | ḥiṭṭatun | 2:58:15 | ḥ-ṭ-ṭ | "(bebaskanlah / gugurkanlah dosa kami)" (nakirah feminin, marfūʿ; maqūl al-qawl — iʿrab marfūʿ-nya lihat D-15) | TERVALIDASI |
| نَّغْفِرْ | naghfir | 2:58:16 | gh-f-r | niscaya Kami ampuni (muḍāriʿ majzūm 1pl; jawāb al-ṭalab sesudah perintah *qūlū*) | TERVALIDASI |
| لَكُمْ | lakum | 2:58:17 | — (lām + ḍamīr) | bagimu (mutaʿalliq *naghfir*) | fungsi, tanpa akar |
| خَطَٰيَٰكُمْ | khaṭāyākum | 2:58:18 | kh-ṭ-ʾ | kesalahan-kesalahanmu (jamak *khaṭī'ah*, manṣūb; mafʿūl bih *naghfir*) | TERVALIDASI |
| وَسَنَزِيدُ | wasanazīdu | 2:58:19 | z-y-d | dan Kami akan menambah (muḍāriʿ marfūʿ 1pl dengan *sa-* mustaqbal; wāw isti'nāfiyyah) | TERVALIDASI |
| ٱلْمُحْسِنِينَ | l-muḥsinīna | 2:58:20 | ḥ-s-n | orang-orang yang berbuat baik (ism fāʿil bentuk IV, jamak maskulin, manṣūb; mafʿūl bih *nāzīdu*) | TERVALIDASI |

### §4.5 — QS 2:59 (18 token)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| فَبَدَّلَ | fabaddala | 2:59:1 | b-d-l | lalu mengganti (māḍī bentuk II, 3ms; fā' isti'nāfiyyah) | TERVALIDASI |
| ٱلَّذِينَ | alladhīna | 2:59:2 | — (ism mawṣūl) | orang-orang yang (relatif jamak maskulin; fāʿil *baddala*) | fungsi, tanpa akar |
| ظَلَمُوا۟ | ẓalamū | 2:59:3 | ẓ-l-m | (yang) menzalimi (māḍī bentuk I, 3mp; ṣilah *alladhīna*) | TERVALIDASI |
| قَوْلًا | qawlan | 2:59:4 | q-w-l | perkataan (maṣdar/ism, manṣūb; mafʿūl bih *baddala*; lema *qawl* — beda lema dengan *qāla*) | TERVALIDASI |
| غَيْرَ | ghayra | 2:59:5 | gh-y-r | selain/lain (manṣūb; ṣifah *qawlan*) | TERVALIDASI |
| ٱلَّذِى | alladhī | 2:59:6 | — (ism mawṣūl) | yang (relatif maskulin tunggal; muḍāf ilayh *ghayra*) | fungsi, tanpa akar |
| قِيلَ | qīla | 2:59:7 | q-w-l | dikatakan (māḍī mabnī li-l-majhūl, 3ms; ṣilah *alladhī*; fāʿil disembunyikan) | TERVALIDASI |
| لَهُمْ | lahum | 2:59:8 | — (lām + ḍamīr) | kepada mereka (mutaʿalliq *qīla*) | fungsi, tanpa akar |
| فَأَنزَلْنَا | fa-anzalnā | 2:59:9 | n-z-l | lalu Kami turunkan (māḍī bentuk IV, 1pl; fā' sababiyyah; akar sama dengan *anzalnā* 2:57:4) | TERVALIDASI |
| عَلَى | ʿalā | 2:59:10 | — (ḥarf jarr) | atas/kepada (mutaʿalliq *anzalnā*) | fungsi, tanpa akar |
| ٱلَّذِينَ | alladhīna | 2:59:11 | — (ism mawṣūl) | orang-orang yang (relatif; majrūr sesudah *ʿalā*) | fungsi, tanpa akar |
| ظَلَمُوا۟ | ẓalamū | 2:59:12 | ẓ-l-m | (yang) menzalimi (māḍī bentuk I, 3mp; ṣilah; akar sama dengan 2:59:3) | TERVALIDASI |
| رِجْزًا | rijzan | 2:59:13 | r-j-z | azab/malapetaka (nakirah, manṣūb; mafʿūl bih *anzalnā*) | TERVALIDASI |
| مِّنَ | mina | 2:59:14 | — (ḥarf jarr) | dari (bagian dari *mina s-samā'i*) | fungsi, tanpa akar |
| ٱلسَّمَآءِ | l-samā'i | 2:59:15 | s-m-w | langit (majrūr sesudah *min*) | TERVALIDASI |
| بِمَا | bimā | 2:59:16 | — (bi + mā mawṣūl) | karena (apa) (jār-majrūr; sebab *anzalnā*) | fungsi, tanpa akar |
| كَانُوا۟ | kānū | 2:59:17 | k-w-n | mereka adalah (māḍī 3mp; akar sama dengan *kānū* 2:57:16) | TERVALIDASI |
| يَفْسُقُونَ | yafsuqūna | 2:59:18 | f-s-q | mereka berbuat fasik (muḍāriʿ marfūʿ 3mp; khabar *kāna*) | TERVALIDASI |

### §4.6 — QS 2:60 (28 token)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَإِذِ | wa-idhi | 2:60:1 | — (wāw + ẓarf zamān) | dan (ingatlah) ketika (paralel 2:58:1; kasrah pada *idh* sebelum hamzah waṣl) | fungsi, tanpa akar |
| ٱسْتَسْقَىٰ | is'tasqā | 2:60:2 | s-q-y | (Musa) memohon air (māḍī bentuk X, 3ms; *istasqā* = meminta air/minum) | TERVALIDASI |
| مُوسَىٰ | mūsā | 2:60:3 | — (nama diri) | Musa (marfūʿ; fāʿil *istasqā*; mamnūʿ min aṣ-ṣarf) | nama diri, tanpa akar |
| لِقَوْمِهِۦ | liqawmihi | 2:60:4 | q-w-m | untuk kaumnya (jār-majrūr; *qawm* + ḍamīr 3ms) | TERVALIDASI |
| فَقُلْنَا | faqulnā | 2:60:5 | q-w-l | lalu Kami berfirman (māḍī bentuk I, 1pl; fā' sababiyyah) | TERVALIDASI |
| ٱضْرِب | iḍrib | 2:60:6 | ḍ-r-b | pukullah (perintah bentuk I, 2ms — satu-satunya perintah mufrad pada rentang ini) | TERVALIDASI |
| بِعَصَاكَ | biʿaṣāka | 2:60:7 | ʿ-ṣ-w | dengan tongkatmu (jār-majrūr; *ʿaṣā* + ḍamīr 2ms) | TERVALIDASI |
| ٱلْحَجَرَ | l-ḥajara | 2:60:8 | ḥ-j-r | batu (manṣūb; mafʿūl bih *iḍrib*) | TERVALIDASI |
| فَٱنفَجَرَتْ | fa-infajarat | 2:60:9 | f-j-r | lalu memancarlah (māḍī bentuk VII, 3fs; fā' isti'nāfiyyah; feminin karena fāʿil *ithnatā ʿashrata ʿaynan* — bilangan feminin) | TERVALIDASI |
| مِنْهُ | minhu | 2:60:10 | — (min + ḍamīr) | darinya (hā' merujuk *al-ḥajar*; mutaʿalliq *infajarat*) | fungsi, tanpa akar |
| ٱثْنَتَا | ithnatā | 2:60:11 | th-n-y | dua (dual feminin, marfūʿ; fāʿil *infajarat*; bagian pertama bilangan gabungan 12) | TERVALIDASI |
| عَشْرَةَ | ʿashrata | 2:60:12 | ʿ-sh-r | sepuluh (bagian kedua bilangan gabungan 12; QAC: nomina feminin majrūr) | TERVALIDASI |
| عَيْنًا | ʿaynan | 2:60:13 | ʿ-y-n | mata air (nakirah feminin, manṣūb; tamyīz bagi *ithnatā ʿashrata*) | TERVALIDASI |
| قَدْ | qad | 2:60:14 | — (ḥarf taḥqīq) | sungguh (partikel penegas sebelum *ʿalima*) | fungsi, tanpa akar |
| عَلِمَ | ʿalima | 2:60:15 | ʿ-l-m | telah mengetahui (māḍī bentuk I, 3ms) | TERVALIDASI |
| كُلُّ | kullu | 2:60:16 | k-l-l | setiap/semua (marfūʿ; fāʿil *ʿalima*) | TERVALIDASI |
| أُنَاسٍ | unāsin | 2:60:17 | n-w-s / ʾ-n-s | manusia/kaum (jamak, majrūr; muḍāf ilayh *kulli*) | **DRAF** (akar diperdebatkan, §4.7) |
| مَّشْرَبَهُمْ | mashrabahum | 2:60:18 | sh-r-b | tempat minumnya (ism makān/maṣdar mīmī, manṣūb; mafʿūl bih *ʿalima*; + ḍamīr 3mp) | TERVALIDASI |
| كُلُوا۟ | kulū | 2:60:19 | ʾ-k-l | makanlah (perintah bentuk I, 2mp; akar sama dengan *kulū* 2:57:8) | TERVALIDASI |
| وَٱشْرَبُوا۟ | wa-ishrabū | 2:60:20 | sh-r-b | dan minumlah (perintah bentuk I, 2mp; akar sama dengan *mashrab* 2:60:18, beda lema) | TERVALIDASI |
| مِن | min | 2:60:21 | — (ḥarf jarr) | dari | fungsi, tanpa akar |
| رِّزْقِ | rizqi | 2:60:22 | r-z-q | rezeki (majrūr sesudah *min*; muḍāf; lema *rizq* — beda lema dengan *razaqa* 2:57:12, satu akar) | TERVALIDASI |
| ٱللَّهِ | l-lahi | 2:60:23 | a-l-h | Allah (majrūr; muḍāf ilayh *rizqi*) | **DRAF** (akar diperdebatkan, §4.7) |
| وَلَا | walā | 2:60:24 | — (wāw + lā nāhiyah) | dan janganlah (larangan) | fungsi, tanpa akar |
| تَعْثَوْا۟ | taʿthaw | 2:60:25 | ʿ-th-w | kamu berbuat kerusakan (muḍāriʿ majzūm 2mp sesudah *lā* nāhiyah) | TERVALIDASI |
| فِى | fī | 2:60:26 | — (ḥarf jarr) | di (mutaʿalliq *taʿthaw*) | fungsi, tanpa akar |
| ٱلْأَرْضِ | l-arḍi | 2:60:27 | ʾ-r-ḍ | bumi (majrūr sesudah *fī*) | TERVALIDASI |
| مُفْسِدِينَ | mufsidīna | 2:60:28 | f-s-d | sambil berbuat kerusakan (ism fāʿil bentuk IV, jamak maskulin, manṣūb; ḥāl dari fāʿil *taʿthaw*) | TERVALIDASI |

### §4.7 — Daftar akar dan status

**49 akar berbeda, 52 lema; 47 TERVALIDASI, 2 DRAF.**

| Akar | Lema | Kemunculan | Status |
|---|---|---|---|
| b-ʿ-th | baʿatha | 2:56:2 | TERVALIDASI |
| b-ʿ-d | baʿd | 2:56:4 | TERVALIDASI |
| m-w-t | mawt | 2:56:5 | TERVALIDASI |
| sh-k-r | shakara | 2:56:7 | TERVALIDASI |
| ẓ-l-l | ẓallala (bentuk II) | 2:57:1 | TERVALIDASI |
| gh-m-m | ghamām | 2:57:3 | TERVALIDASI |
| n-z-l | anzala (bentuk IV) | 2:57:4; 2:59:9 | TERVALIDASI |
| m-n-n | mann | 2:57:6 | TERVALIDASI |
| s-l-w | salwā | 2:57:7 | TERVALIDASI |
| ʾ-k-l | akala | 2:57:8; 2:58:6; 2:60:19 | TERVALIDASI |
| ṭ-y-b | ṭayyib | 2:57:10 | TERVALIDASI |
| r-z-q | razaqa; rizq | 2:57:12; 2:60:22 | TERVALIDASI |
| ẓ-l-m | ẓalama | 2:57:14, 18; 2:59:3, 12 | TERVALIDASI |
| k-w-n | kāna | 2:57:16; 2:59:17 | TERVALIDASI |
| n-f-s | nafs | 2:57:17 | TERVALIDASI |
| q-w-l | qāla; qawl | 2:58:2, 14; 2:59:4, 7; 2:60:5 | TERVALIDASI |
| d-kh-l | dakhala | 2:58:3, 11 | TERVALIDASI |
| q-r-y | qaryah | 2:58:5 | TERVALIDASI |
| sh-y-ʾ | shā'a | 2:58:9 | TERVALIDASI |
| r-gh-d | raghad | 2:58:10 | TERVALIDASI |
| b-w-b | bāb | 2:58:12 | TERVALIDASI |
| s-j-d | sajada (ism fāʿil *sājid*) | 2:58:13 | TERVALIDASI |
| ḥ-ṭ-ṭ | ḥiṭṭah | 2:58:15 | TERVALIDASI |
| gh-f-r | ghafara | 2:58:16 | TERVALIDASI |
| kh-ṭ-ʾ | khaṭī'ah (jamak *khaṭāyā*) | 2:58:18 | TERVALIDASI |
| z-y-d | zāda | 2:58:19 | TERVALIDASI |
| ḥ-s-n | aḥsana (bentuk IV; ism fāʿil *muḥsin*) | 2:58:20 | TERVALIDASI |
| b-d-l | baddala (bentuk II) | 2:59:1 | TERVALIDASI |
| gh-y-r | ghayr | 2:59:5 | TERVALIDASI |
| r-j-z | rijz | 2:59:13 | TERVALIDASI |
| s-m-w | samā' | 2:59:15 | TERVALIDASI |
| f-s-q | fasaqa | 2:59:18 | TERVALIDASI |
| s-q-y | istasqā (bentuk X) | 2:60:2 | TERVALIDASI |
| q-w-m | qawm | 2:60:4 | TERVALIDASI |
| ḍ-r-b | ḍaraba | 2:60:6 | TERVALIDASI |
| ʿ-ṣ-w | ʿaṣā | 2:60:7 | TERVALIDASI |
| ḥ-j-r | ḥajar | 2:60:8 | TERVALIDASI |
| f-j-r | infajara (bentuk VII) | 2:60:9 | TERVALIDASI |
| th-n-y | ithnatān (dual) | 2:60:11 | TERVALIDASI |
| ʿ-sh-r | ʿasharah | 2:60:12 | TERVALIDASI |
| ʿ-y-n | ʿayn | 2:60:13 | TERVALIDASI |
| ʿ-l-m | ʿalima | 2:60:15 | TERVALIDASI |
| k-l-l | kull | 2:60:16 | TERVALIDASI |
| n-w-s / ʾ-n-s | nās / unās | 2:60:17 | **DRAF** |
| sh-r-b | shariba; mashrab | 2:60:18, 20 | TERVALIDASI |
| a-l-h | Allāh | 2:60:23 | **DRAF** |
| ʿ-th-w | ʿathā | 2:60:25 | TERVALIDASI |
| ʾ-r-ḍ | arḍ | 2:60:27 | TERVALIDASI |
| f-s-d | afsada (bentuk IV; ism fāʿil *mufsid*) | 2:60:28 | TERVALIDASI |

**DRAF akar (2 akar, keduanya warisan — bukan baru):**

1. **a-l-h — *Allāh* (2:60:23): DRAF karena akar diperdebatkan**
   (standar §3, warisan dari dossier Al-Fatihah/2:1–5). QAC menetapkan
   akar *ʾ-l-h* untuk lafaz al-jalālah, tetapi asal-usul kata *Allāh*
   diperselisihkan. Karena perdebatan menyangkut akar itu sendiri, status
   DRAF wajib.
2. **n-w-s vs ʾ-n-s — *unāsin* (2:60:17): DRAF karena akar diperdebatkan**
   (warisan standar). QAC menetapkan akar *ʾ-n-s* (hamzah-nūn-sīn) untuk
   *unāsin*, sedangkan tradisi leksikal lain menurunkan *nās/unās* dari
   *n-w-s*. Karena perdebatan menyangkut akar itu sendiri (bukan sekadar
   makna), status DRAF wajib — apa pun pihak yang dipilih QAC. Perlu
   keputusan validasi manusia dengan merujuk *Lisān al-ʿArab* /
   *Tāj al-ʿArūs* (entri *n-w-s* dan *ʾ-n-s*).

**Catatan status akar yang perlu dijaga:**

- *samā'* (2:59:15) **TERVALIDASI** dengan akar s-m-w, bukan DRAF.
  Perdebatan s-m-w vs w-s-m menyangkut kata *ism*, bukan *samā'*; QAC
  menetapkan s-m-w untuk *samā'*. Jangan tandai *samā'* DRAF hanya karena
  huruf akarnya sama dengan perdebatan *ism*.
- *al-mann* (m-n-n) dan *as-salwá* (s-l-w): keduanya nama benda yang
  mungkin kata serapan (Ibrani/asing) sehingga pemberian akar Arab bisa
  artifisial; status akar keduanya tetap diputuskan manusia dengan
  pemeriksaan kamus etimologis (D-06, D-17). Pada tabel di atas keduanya
  dicatat TERVALIDASI mengikuti penetapan QAC, dengan catatan keraguan ini.
- *q-w-l* dan *k-w-n* TERVALIDASI warisan (dossier 2:36–40) — dipakai di
  sini tanpa perubahan; *q-w-l* muncul 5×, *k-w-n* 2× pada rentang ini.

**Token fungsi — tanpa akar (27 token, bukan DRAF):** 2:56 (3): *thumma,
min, laʿallakum*; 2:57 (6): *ʿalaykumu* ×2, *min, mā, wamā, walākin*;
2:58 (5): *wa-idh, hādhihi, minhā, ḥaythu, lakum*; 2:59 (7):
*alladhīna* ×2, *alladhī, lahum, ʿalā, mina, bimā*; 2:60 (6):
*wa-idhi, minhu, qad, min, walā, fī*. **Nama diri — tanpa akar (1 token,
bukan DRAF):** *Mūsā* (2:60:3). Kontrol: 63 + 27 + 1 = 91 ✓; per ayat:
2:56: 4 + 3 + 0 = 7 ✓; 2:57: 12 + 6 + 0 = 18 ✓; 2:58: 15 + 5 + 0 = 20 ✓;
2:59: 11 + 7 + 0 = 18 ✓; 2:60: 21 + 6 + 1 = 28 ✓.

### §4.8 — Catatan morfologi dan iʿrab yang memengaruhi makna

- **Bentuk kata:** bentuk II — *ẓallalnā* (2:57:1), *baddala* (2:59:1);
  bentuk IV — *anzalnā* (2:57:4 dan 2:59:9, dua kali bentuk yang sama),
  *muḥsinīna* ism fāʿil (2:58:20), *mufsidīna* ism fāʿil (2:60:28);
  bentuk VII — *infajarat* (2:60:9); bentuk X — *istasqā* (2:60:2).
  **Tidak ada bentuk III, V, atau VIII** pada rentang ini.
- **Satu akar, dua lema (3 akar):** r-z-q (*razaqa* 2:57:12, *rizq*
  2:60:22), q-w-l (*qāla* 2:58:2, 2:58:14, 2:60:5; *qawl* 2:59:4; plus
  *qīla* pasif 2:59:7 dari lema *qāla*), sh-r-b (*mashrab* 2:60:18,
  *shariba* dalam perintah *ishrabū* 2:60:20) — jangan disatukan menjadi
  satu lema.
- **Ism fāʿil:** *sujjadan* (bentuk I, 2:58:13, ḥāl), *muḥsinīna*
  (bentuk IV, 2:58:20), *mufsidīna* (bentuk IV, 2:60:28, ḥāl).
  **Tidak ada ṣīgah mubālagah** pada rentang ini.
- **Dua muḍāriʿ majzūm penentu makna:** *naghfir* (2:58:16, gh-f-r)
  majzūm sebagai **jawāb al-ṭalab** — ampunan dijanjikan sebagai balasan
  atas perintah *qūlū ḥiṭṭah*; dan *taʿthaw* (2:60:25, ʿ-th-w) majzūm
  sesudah **lā nāhiyah** (larangan). Selain keduanya, semua muḍāriʿ
  pada rentang ini marfūʿ (*tashkurūna, yaẓlimūna, yafsuqūna,
  wasanazīdu* dengan *sa-* mustaqbal). **Tidak ada muḍāriʿ manṣūb**
  pada rentang ini.
- **Dual — satu-satunya pada rentang ini:** *ithnatā* (2:60:11, th-n-y),
  bagian pertama bilangan gabungan 12 (*ithnatā ʿashrata*); *ʿaynan*
  (2:60:13) tamyīz manṣūb bagi bilangan itu. Iʿrab *ʿashrata* sebagai
  bagian bilangan gabungan (QAC: nomina feminin majrūr) agar dikonfirmasi
  reviewer iʿrab ke dependency graph QAC (D-15).
- **Dua pola *kāna* + khabar fiʿlī:** *kānū … yaẓlimūna* (2:57:16–18)
  dan *kānū yafsuqūna* (2:59:17–18) — *kāna* + muḍāriʿ marfūʿ sebagai
  khabar, menandai perbuatan yang berlangsung/berulang di masa lalu
  (kezaliman dan kefasikan sebagai kebiasaan, bukan satu kejadian).
- **Pasif yang menyembunyikan pelaku (2:59:7):** *qīla* (q-w-l) mabnī
  li-l-majhūl — siapa yang mengatakan perintah asal (*ḥiṭṭah*) tidak
  disebut; yang ditekankan adalah pergantian perkataannya (*baddala
  qawlan ghayra alladhī qīla lahum*).
- **Paralel pembuka *wa-idh*:** 2:58 dan 2:60 dibuka *wa-idh/wa-idhi*
  dengan fiʿil māḍī (*qulnā, istasqā*); 2:56 dibuka *thumma* (lanjutan
  kebangkitan sesudah 2:55), 2:57 dibuka wāw ʿāṭifah (*waẓallalnā*),
  2:59 dibuka fā' isti'nāfiyyah (*fabaddala*). QAC melabel *wa* 2:58:1
  sebagai 'āṭifah (CONJ) tetapi *wa* 2:60:1 sebagai isti'nāfiyyah (REM)
  — apakah perbedaan label ini disengaja (2:60 pembuka rub'/rukuk baru)
  atau inkonsistensi anotasi QAC? Perlu pemeriksaan ke kitab iʿrab (D-15).
- **Ulangan dan gema kosakata dalam Juz 1:** *kulū … raghadan …
  ḥaythu shi'tum* (2:58:6–10) mengulang kosakata 2:35 (*kulā minhā
  raghadan ḥaythu shi'tumā*) dengan perintah jamak dan konteks negeri
  baru; *anfusahum yaẓlimūna* (2:57:17–18) menggema *ẓalamtum
  anfusakum* (2:54:7–8); *mufsidīna* (2:60:28) mengulang akar f-s-d
  dari *al-mufsidūn* (2:12); *tashkurūna* (2:56:7) mengulang kata yang
  sama pada 2:52:8. Akar-akar ini TERVALIDASI; yang perlu dijaga tim
  tafsir adalah jangan menyamakan maknanya diam-diam antar-konteks.
- ***istasqā* bentuk X (2:60:2):** bentuk X menandai permintaan — Musa
  *meminta* air (untuk kaumnya), bukan sekadar "mencari air";
  *liqawmihi* (2:60:4) menyatakan pihak yang dimintakan.
- ***infajarat* bentuk VII (2:60:9):** bentuk VII menandai peristiwa
  yang terjadi dengan sendirinya / muṭāwaʿah — mata air "memancar"
  sebagai akibat perintah *iḍrib*; feminin karena fāʿilnya bilangan
  feminin (*ithnatā ʿashrata ʿaynan*).
- ***mashrab* (2:60:18):** ism makān / maṣdar mīmī dari sh-r-b —
  "tempat minum (masing-masing suku)"; lema berbeda dari *shariba*
  (2:60:20), satu akar.
- **Perintah mufrad vs jamak:** *iḍrib* (2:60:6) adalah satu-satunya
  perintah mufrad (2ms, kepada Musa) pada rentang ini; perintah lainnya
  jamak (2mp): *kulū* (2:57:8, 2:60:19), *udkhulū* (2:58:3, 11),
  *fakulū* (2:58:6), *waqūlū* (2:58:14), *wa-ishrabū* (2:60:20).
- **Mamnūʿ min aṣ-ṣarf:** *Mūsā* (2:60:3) tanpa tanwīn, marfūʿ sebagai
  fāʿil *istasqā* dengan ḍammah muqaddarah. Ini memengaruhi iʿrab,
  bukan akar.
- **Kemunculan pertama dalam urutan mushaf (menurut konkordansi QAC,
  untuk rujukan silang; DRAF bila dipakai di prototipe — D-11):**
  *baʿatha* (b-ʿ-th) 2:56:2; *ẓallala* (ẓ-l-l) 2:57:1; *ghamām*
  (gh-m-m) 2:57:3; *mann* (m-n-n) 2:57:6; *salwā* (s-l-w) 2:57:7;
  *dakhala* (d-kh-l) 2:58:3; *qaryah* (q-r-y) 2:58:5; *bāb* (b-w-b)
  2:58:12; *ḥiṭṭah* (ḥ-ṭ-ṭ) 2:58:15; *ghafara* (gh-f-r) 2:58:16;
  *khaṭī'ah* (kh-ṭ-ʾ) 2:58:18; *baddala* (b-d-l) 2:59:1; *rijz*
  (r-j-z) 2:59:13; *istasqā* (s-q-y) 2:60:2; *ʿaṣā* (ʿ-ṣ-w) 2:60:7;
  *infajara* (f-j-r) 2:60:9; *ithnatā ʿashrata* (th-n-y, ʿ-sh-r)
  2:60:11–12; *ʿayn* sebagai mata air (ʿ-y-n) 2:60:13; *mashrab* /
  *shariba* (sh-r-b) 2:60:18–20.

## §5 — Perbandingan tafsir (Hamka / Quraish Shihab / Kemenag)

Ringkasan dengan kata-kata sendiri, bukan kutipan panjang. Sumber yang
dibaca pada sesi ini: Hamka, *Tafsir Al-Azhar* (Pustaka Nasional PTE LTD,
Singapura) — 2:57–58 dan 2:59–60 dibaca dari Tanwir.id (bersumber
Al-Azhar); 2:56 diambil dari dossier 2:51–55 §6 (pemindaian archive.org
`Tafsir Al-Azhar 01.pdf`, hlm. buku 194–195, DRAF). Quraish Shihab,
*Tafsir Al-Mishbah* Jilid 1 (Lentera Hati) — teks langsung **tidak berhasil
dibaca penuh pada sesi ini**: 2:56 dari dossier sebelumnya (pemindaian
rezaervani.com, hlm. 219–220, DRAF); 2:57 dan 2:60 hanya kutipan sekunder
yang mengutip Al-Mishbah (diberi label di bawah); **2:58–59 KOSONG/DRAF**
— teks Al-Mishbah untuk kedua ayat ini tidak ditemukan; bagian Al-Mishbah
di qurano.com (2:59) kosong saat dibaca. Kemenag, *Al-Qur'an dan
Tafsirnya* (tahlili) — 2:56–58 dan 2:59–60 dibaca dari reproduksi
tafsiralquran.id (berlabel "Tafsir Kemenag"), disilang-cek quranweb.id
dan quranmazid.com; belum diverifikasi langsung ke situs resmi
quran.kemenag.go.id (DRAF). Kemenag, *Tafsir Ringkas* — 2:56–60 dibaca
dari litequran.net (berlabel sumber quran.kemenag.go.id); poin yang hanya
ada di versi ringkas dinyatakan terpisah. Teks ayat diverifikasi sendiri
dari reproduksi afdhalilahi.com dan disilang-cek litequran.net dan
quranweb.id; verifikasi byte-per-byte terhadap berkas Tanzil adalah tugas
lapisan teks (§3), bukan dossier ini.

**Asbabun nuzul:** tidak satu pun dari ketiga tafsir yang dibaca
menyebutkan asbabun nuzul untuk 2:56–60. Kisah Musa di sini adalah qiṣaṣ
(kisah umat terdahulu), bukan sebab turun — tidak disajikan sebagai sebab
turun (D-08, D-22).

### §5.1 — Makna leksikal kata kunci (dipisah dari identifikasi tafsir)

- **2:56** — *ṡumma ba'aṡnākum* (b-'-ṡ): kemudian Kami membangkitkan /
  menghidupkan kembali kamu. *Ba'aṡa* secara bahasa berarti membangkitkan,
  mengutus, membangunkan dari tidur/mati. *min ba'di mawtikum*: sesudah
  kematian kamu. *la'allakum tasykurūn*: agar kamu bersyukur — penutup
  yang sama persis dengan 2:52.
- **2:57** — *ẓallalnā 'alaykum al-gamām* (ẓ-l-l): Kami menaungi kamu
  dengan awan (*al-gamām*: awan, khususnya awan putih yang menaungi).
  *al-mann*: secara harfiah kurnia/anugerah yang diperoleh tanpa usaha;
  *as-salwā*: secara harfiah dapat berarti penawar hati/penghibur.
  *Ṭayyibāt*: yang baik, halal dan bermanfaat. *wa-mā ẓalamūnā wa-lākin
  kānū anfusahum yaẓlimūn*: mereka tidak menzalimi Kami, tetapi mereka
  menzalimi diri mereka sendiri (ẓ-l-m: menempatkan sesuatu bukan pada
  tempatnya).
- **2:58** — *udkhulū hāżihi al-qaryah* (q-r-y): masuklah ke negeri/kota
  ini (*al-qaryah*: negeri, kota, kampung — bukan "desa" dalam arti
  sempit). *ragad*: nikmat, lapang, berlimpah. *sujjad*: jamak dari
  *sājid*, orang yang bersujud; di sini dipahami sebagai sikap tunduk
  merendah. *ḥiṭṭah*: dari akar ḥ-ṭ-ṭ (menggugurkan, menghapuskan) —
  permohonan agar dosa-dosa digugurkan/dihapuskan, "bebaskanlah kami
  dari dosa". *khaṭāyā*: jamak dari *khaṭī'ah*, kesalahan/dosa.
  *muḥsinīn*: orang-orang yang berbuat ihsan/kebaikan.
- **2:59** — *fa-baddala allażīna ẓalamū qawlan gayra allażī qīla lahum*
  (b-d-l): lalu orang-orang yang zalim mengganti perkataan dengan
  perkataan lain dari yang dikatakan kepada mereka. *rijz*: azab,
  siksaan, malapetaka; dibedakan dari *rijs* yang berarti najis/kotor
  (pembedaan ini dicatat dalam tafsir Utsaimin, bukan salah satu dari
  ketiga tafsir). *fisq*: keluar dari ketaatan.
- **2:60** — *wa-iż istasqā Mūsā li-qawmih* (s-q-y): dan (ingatlah) ketika
  Musa memohon air untuk kaumnya (*istasqā*: meminta diberi minum/air;
  dari situlah istilah salat *istisqā'*, salat minta hujan).
  *iḍrib*: perintah memukul dalam arti sesungguhnya di sini; *'aṣā*:
  tongkat; *al-ḥajar*: batu — dengan kata sandang tertentu, "batu itu".
  *fa-infajarat minhu iṡnatā 'asyrata 'aynan* (f-j-r): maka memancarlah
  darinya dua belas mata air (*infajara*: terbelah/memancar dengan deras
  dan luas, seperti pecahnya bendungan; *'ayn*: secara harfiah "mata",
  di sini mata air). *unās*: manusia/kelompok; *masyrab*: tempat minum.
  *wa-lā ta'ṡaw fī al-arḍ mufsidīn* ('-ṡ-w, f-s-d): janganlah kamu
  berbuat kerusakan di bumi sebagai orang-orang yang berbuat kerusakan
  (*ta'ṡaw* dipahami sebagian ulama sebagai "berjalan/berkeliaran
  berbuat kerusakan").

### §5.2 — QS 2:56 — Kami membangkitkan mereka sesudah mati agar bersyukur

**Hamka** (dossier 2:51–55 §6; pemindaian hlm. 194–195, DRAF): tiga
pemahaman tentang kebangkitan sesudah sambaran petir 2:55 — (a) ada
riwayat setengah ahli tafsir bahwa orang-orang yang mati dihantam gempa
atau nyala api itu dihidupkan kembali, maka bersyukurlah mereka; (b)
ada tafsir yang mengatakan mereka mati betul-betul — tetapi sudah hampir
mau mati, mungkin karena kontak listrik dari bumi yang menimbulkan gempa
dahsyat; setelah gempa berhenti mereka berangsur dibangunkan dan
bersyukur karena dihidupkan untuk bertaubat kembali — Hamka menghubungkan
dengan Musa yang *ṣa'iqan* (pingsan) di QS 7:143, sehingga sebagian ahli
tafsir berpendapat mereka bukan terus mati, melainkan pingsan/setengah
mati lalu siuman; (c) ada lagi tafsir bahwa yang mati karena gempa itu
telah terus mati — mereka musnah — tetapi Bani Israil dihidupkan kembali,
tidak sampai musnah, karena anak-cucu mereka berkembang: angkatan baru
menggantikan angkatan lama, sehingga di zaman Nabi Muhammad mereka masih
ada sebagai Bani Israil; mereka patut bersyukur karena dapat melanjutkan
hidup nenek moyang mereka. Ketiga bacaan disajikan Hamka sebagai
pluralitas; tidak diputuskan satu.

**Quraish Shihab (Al-Mishbah)** (dossier 2:51–55 §6; pemindaian hlm.
219–220, DRAF): menegaskan lanjutan ayat 2:55 — "Kemudian Kami bangkitkan
kamu setelah kematian kamu" — yakni setelah peristiwa halilintar itu
mereka dibangkitkan dengan kebangkitan yang terjadi di dunia ini, agar
mereka bersyukur. Apakah sambaran halilintar mengakibatkan tercabutnya
nyawa mereka atau hilangnya semangat hidup mereka, ataukah menjadikan
mereka jatuh pingsan tidak sadarkan diri hingga keadaan mereka serupa
dengan orang mati atau tidur — itu semua adalah aneka pendapat para ulama
dalam memahami maksud ayat ini. Yang jelas, setelah peristiwa itu Allah
masih mencurahkan rahmat-Nya. Al-Mishbah juga mencatat hakikat
*aṣ-ṣā'iqah* (2:55) dalam tiga kemungkinan: api yang membakar akibat
pertemuan listrik positif dan negatif di awan; udara yang tercemar akibat
halilintar; atau suara halilintar.

**Kemenag (tahlili):** Allah mengingatkan Bani Israil yang ada pada masa
Nabi Muhammad saw bahwa setelah banyak di antara mereka itu mati karena
azab tersebut di atas, maka keturunan mereka yang masih tinggal kembali
berkembang biak, padahal tadinya mereka mengira jumlah mereka akan
semakin berkurang. Allah telah menakdirkan mereka berkembang kembali,
agar mereka dapat mengambil pelajaran dari pengalaman yang pahit itu,
sehingga mereka mau mensyukuri nikmat-nikmat Allah. Allah menceritakan
hal itu dengan menghadapkan pembicaraan kepada Bani Israil yang ada
ketika datangnya Nabi Muhammad saw untuk menunjukkan bahwa umat manusia
ini pada hakikatnya adalah satu: segala cobaan, berupa kebaikan atau
musibah, nikmat atau kesengsaraan, semuanya merupakan pelajaran bagi
umat yang datang kemudian, agar manusia mengetahui bahwa semua bangsa
mempunyai tanggung jawab terhadap sesamanya.

**Kemenag (ringkas):** peristiwa disambar halilintar itu adalah peristiwa
dahsyat sehingga layak sekali bila dikatakan itu adalah peristiwa
kematian yang dapat menghancurkan kehidupan generasi mereka secara
keseluruhan. Namun Allah masih tetap mencurahkan rahmat-Nya: sesudah
peristiwa halilintar itu, generasi kaum Bani Israil masih dibangkitkan
lagi di dunia ini oleh Allah — "yakni generasi yang selamat dari
peristiwa, setelah sebagian besar dari kamu mati, agar kamu bersyukur
atas nikmat Allah tersebut."

**Kaitan 2:56 dengan 2:52 (penutup yang sama):** kedua ayat ditutup dengan
*la'allakum tasykurūn* ("agar kamu bersyukur"). Pada 2:52 penutup itu
mengikuti pengampunan (*'afawnā*) sesudah penyembahan anak sapi; pada
2:56 penutup itu mengikuti kebangkitan (*ba'aṡnā*) sesudah sambaran petir.
Ketiga mufasir membaca kedua penutup itu dengan fungsi yang sama: tujuan
nikmat/rahmat itu ialah syukur dan perbaikan diri, bukan keistimewaan
suku. Hamka pada 2:52 menegaskan maaf itu bukan karena mereka umat
istimewa, melainkan karena kebodohan mereka dan karena Taurat belum
datang; pada 2:56 ia menekankan kelangsungan hidup melalui angkatan baru
sebagai alasan syukur. Al-Mishbah pada 2:52 menyebut penggalan itu tujuan
utama uraian ayat (luasnya ampunan); pada 2:56 ia menekankan rahmat yang
berulang sesudah azab. Kemenag pada keduanya menekankan pelajaran bagi
generasi kemudian: cobaan dan nikmat umat terdahulu adalah pelajaran
bagi umat yang datang kemudian. Tidak ada pertentangan pokok di antara
ketiganya tentang fungsi penutup ini; perbedaannya hanya pada penekanan.

**Pluralitas yang dicatat (2:56):** apakah yang disambar itu mati lalu
dihidupkan kembali di dunia, pingsan/setengah mati lalu siuman, atau mati
dan digantikan angkatan baru (tiga bacaan Hamka; beberapa pendapat ulama
menurut Al-Mishbah; "sebagian besar mati, generasi selamat dibangkitkan"
menurut Kemenag ringkas; "keturunan yang masih tinggal kembali berkembang
biak" menurut Kemenag tahlili). Jangan diputuskan (D-16, D-54).

### §5.3 — QS 2:57 — Awan, manna dan salwa; kezaliman kembali ke diri sendiri

**Hamka:** diperingatkan nikmat lain: "Dan telah Kami teduhi atas kamu
dengan awan dan telah Kami turunkan kepada kamu manna dan salwa." Empat
puluh tahun lamanya mereka tertahan di padang *Tih*, sebagai hukuman
karena mereka tidak berani masuk ke negeri yang dijanjikan itu. Tetapi
sungguhpun 40 tahun di padang belantara kering itu, mereka selalu
ditudungi dengan awan; kalau tidak ada tudungan awan niscaya habis
matilah mereka karena teriknya panas di padang pasir. Inilah suatu rahmat
Tuhan lagi yang mereka terima, meskipun mereka di padang *Tih* itu sedang
dihukum — patutlah mereka mensyukurinya. Menilik arti saja, *manna*
ialah kurnia, *salwa* boleh diartikan penawar hati; tetapi yang dimaksud
ialah dua macam makanan enak yang dianugerahkan Tuhan kepada mereka.
Menurut riwayat Ibnul Mundzir dan Ibnu Abi Hatim dari Ibnu Abbas,
*manna* adalah suatu makanan manis, berwarna putih yang mereka dapati
tiap-tiap pagi telah melekat pada batu-batu dan daun-daun kayu; rasanya
manis dan enak, semanis madu, sehingga ada penafsir yang memberinya arti
madu. Apabila dimakan, mereka kenyang; mereka boleh membawa keranjang
setiap pagi untuk memungutinya. Adapun *salwa* ialah burung putih sebesar
burung puyuh; terbang berbondong-bondong dan mudah mereka tangkap;
dagingnya gurih dan empuk; sewaktu-waktu burung itu datang berbondong,
sehingga mereka tidak kekurangan daging. "Makanlah dari yang baik-baik
yang telah Kami anugerahkan kepada kamu" — artinya semuanya itu
dianugerahkan Allah dengan penuh rasa rahmat, sebab itu memakannya pun
haruslah dengan baik. "Dan tidaklah mereka yang menganiaya Kami, akan
tetapi adalah mereka menganiaya diri mereka sendiri": tegasnya, jika
Allah mendatangkan suatu perintah dan menurunkan agama, bukanlah Tuhan
menyia-nyiakan jaminan hidup bagi manusia, bahkan diberi-Nya perlindungan
dan makanan cukup; maka sebagai tanda syukur patutlah mereka beribadat
kepada-Nya. Kalau nikmat Tuhan tidak disyukuri, sengsaralah yang akan
menimpa. Maka kalau sengsara menimpa, janganlah Tuhan disesali, tetapi
sesalilah diri sendiri. Tuhan tidaklah akan teraniaya oleh perbuatan
manusia: jikapun manusia durhaka kepada Allah, tidaklah Allah akan celaka
lantaran kedurhakaan itu, melainkan manusialah yang mencelakakan dirinya.

**Quraish Shihab (Al-Mishbah):** teks langsung **tidak terbaca pada sesi
ini**; yang ada ialah kutipan sekunder yang mengutip Al-Mishbah — dicatat
berlabel, DRAF (D-37). Menurut kutipan tersebut, Quraish Shihab
menjelaskan *al-mann* adalah butiran-butiran warna merah yang terhimpun
pada dedaunan, yang biasanya turun saat fajar, menjelang terbitnya
matahari; sampai saat ini — menurut Syekh Mutawalli asy-Sya'rawi —
*al-mann* masih ditemukan di Irak, di mana orang keluar di pagi hari
membawa kain putih lebar, meletakkannya di bawah pohon yang dedaunannya
dihinggapi butir-butir merah itu, lalu menggerakkannya sehingga
butir-butir tersebut berjatuhan di atas kain (kutipan dalam skripsi/tesis
yang merujuk Tafsir Al-Mishbah dan Tafsir asy-Sya'rawi; juga dikutip dalam
Irsyad al-Fatwa Jabatan Mufti Wilayah Persekutuan siri 275). Hadis yang
dikutip dalam rangkaian yang sama: dari Sa'id bin Zaid, Nabi saw bersabda
cendawan (*kam'ah*) adalah sebagian dari *mann* yang diturunkan Allah
kepada Musa, dan airnya bisa menyembuhkan sakit mata. Selain poin ini,
uraian Al-Mishbah atas 2:57 (awan, *ṭayyibāt*, kezaliman terhadap diri
sendiri) **KOSONG/DRAF pada sesi ini** — tidak diisi dari Hamka atau
Kemenag.

**Kemenag (tahlili):** Allah mengingatkan lagi nikmat-Nya yang lain
kepada nenek moyang mereka: Allah telah menaungi mereka dengan awan
mendung dari terik panas matahari. Hal ini terjadi ketika mereka
meninggalkan Mesir dan menyeberangi Laut Merah; mereka sampai ke gurun
pasir dan ditimpa panas terik yang amat sangat, lalu mereka mengadu
kepada Musa; begitu Musa berdoa memohon pertolongan, Allah mengirim awan
mendung untuk menaungi mereka hingga mereka dapat berjalan sampai ke
negeri yang mereka tuju. Di samping itu Allah mengaruniakan pula makanan:
*mann* yang manis seperti madu, yang turun terus-menerus sejak terbit
fajar sampai matahari terbenam, serta *salwa*, yaitu semacam burung
puyuh; masing-masing mereka mengambil secukupnya untuk makan sampai
keesokan harinya. Menghadapi suhu udara yang sangat panas di tengah gurun
pasir, orang mudah terkuras habis energi dan tenaganya; karena itu sebagai
pengganti energi yang hilang diperlukan makanan dan minuman yang banyak
mengandung zat gula. *Mann* adalah sejenis makanan yang manis atau minuman
berenergi seperti madu yang sangat dibutuhkan di daerah gurun pasir;
makanan bergula tinggi meningkatkan energi, memberi dampak rasa senang,
dan membuat orang lebih bersemangat. Di samping makanan bergula tinggi
juga dibutuhkan daging yang mengandung protein dan lemak; *salwa* adalah
sejenis burung puyuh yang dagingnya memiliki kandungan protein dan lemak
yang sangat tinggi, makanan yang dibutuhkan oleh orang-orang yang berada
di gurun pasir yang panas sekali. Allah Mahamengetahui dan Mahabijaksana
dengan memberikan makanan *mann* dan *salwa* kepada Bani Israil yang
melakukan perjalanan panjang dan berat dari Mesir ke Syria. Allah
memerintahkan agar mereka memakan makanan yang baik, dari rezeki yang
telah dilimpahkan-Nya; makanan yang baik ialah makanan yang halal dan
bermanfaat bagi kesehatan dan pertumbuhan badan. Ini menunjukkan bahwa
apa pun yang diperintahkan Allah kepada manusia, manfaatnya adalah untuk
diri mereka sendiri, bukan untuk-Nya; sebaliknya, apa pun yang dilarang-Nya,
semua itu untuk menyelamatkan mereka sendiri dari malapetaka. Catatan
kaki Terjemahan Kemenag 2019 no. 28 (bukan teks tahlili): "*Manna* ialah
sejenis madu, sedangkan *salwa* ialah sejenis burung puyuh." Tambahan
dalam reproduksi tafsiralquran.id (belum dipastikan bagian tahlili atau
tambahan redaksi situs — D-38): seorang ahli kimia bahan alam dari
Belgia, Dr. Errera (1893), menduga *manna* merupakan jenis tumbuhan
rendah, lumut kerak (*lichenes*) dari golongan *unattached lichens*,
kemungkinan spesies *Aspicilia esculenta*, yang mudah terbawa angin atau
badai sehingga tampak seolah diturunkan dari langit; lumut kerak ini
mempunyai kandungan gizi tinggi dan zat antibiotika (*ṭayyib*, makanan
yang baik-baik); sedangkan *salwa* kemungkinan besar adalah burung puyuh.
Penutup tambahan itu: *wallāhu a'lam biṣ-ṣawāb*.

**Kemenag (ringkas):** generasi tersisa Bani Israil yang dibangkitkan itu
diriwayatkan tersesat selama 40 tahun di padang pasir dataran Sinai yang
sangat panas; mereka tersesat karena enggan memerangi orang-orang yang
durhaka di Syam. "Dan Kami menaungi kamu dengan awan, sehingga kamu tidak
merasa kepanasan lagi di tengah padang pasir yang terik itu, dan Kami
menurunkan kepadamu *mann*, makanan sejenis madu, dan *salwa*, burung
kecil sejenis puyuh yang dapat dibakar untuk dimakan. Makanlah (makanan)
yang baik-baik dari rezeki yang telah Kami berikan kepadamu sehingga kamu
tidak perlu lagi bersusah-payah mencari bahan makanan di padang pasir
itu." Kedurhakaan Bani Israil itu sedikit pun tidak mencederai Allah;
mereka tidak menzalimi Kami dan sedikit pun tidak menodai keagungan
Allah. Ditaati atau tidak ditaati, didurhakai atau tidak didurhakai,
Allah tetap Allah dengan Kemahaagungan-Nya. Oleh sebab itu, bukan Allah
yang teraniaya, tetapi justru merekalah yang menzalimi diri sendiri
karena merekalah yang akan menanggung akibat kedurhakaan mereka itu.

**Makna "manna dan salwa" — perdebatan (pluralitas berlabel):**

- *Mann* — (a) Hamka, meriwayatkan Ibnu Abbas (Ibnul Mundzir, Ibnu Abi
  Hatim): makanan manis berwarna putih, melekat pada batu dan daun kayu
  tiap pagi, semanis madu; (b) Al-Mishbah (kutipan sekunder): butiran-
  butiran warna merah yang terhimpun pada dedaunan, turun saat fajar;
  (c) Kemenag tahlili: makanan manis seperti madu, turun sejak fajar
  sampai matahari terbenam; Kemenag ringkas dan catatan kaki 2019 no. 28:
  sejenis madu; (d) pendapat-pendapat klasik yang dicatat dalam literatur
  sekunder (bukan salah satu dari ketiga tafsir — dicatat sebagai latar):
  Ibnu Abbas juga meriwayatkan *mann* turun pada pohon lalu dimakan
  sekehendaknya; Mujahid: getah; Ikrimah: seperti hujan gerimis; as-Suddi:
  jatuh pada pohon jahe; Qatadah: seperti salju, lebih putih dari susu,
  lebih manis dari madu; ar-Rabi' bin Anas: minuman seperti madu yang
  dicampur air; Wahb bin Munabbih: roti tipis; asy-Sya'bi: madu masa kini
  adalah satu dari tujuh puluh bagian *mann*. Kesimpulan yang dicatat
  Ibnu Katsir (literatur sekunder): ungkapan para ahli tafsir tentang
  hakikat *mann* berdekatan dan tidak terlalu jauh — ada yang
  menafsirkannya sebagai makanan, ada sebagai minuman; pada pokoknya ia
  adalah anugerah yang diperoleh tanpa usaha dan keletihan. (e) Dugaan
  ilmiah modern dalam reproduksi Kemenag (Errera 1893, *Aspicilia
  esculenta*) — status D-38.
- *Salwa* — (a) Hamka: burung putih sebesar burung puyuh, datang
  berbondong-bondong, mudah ditangkap, daging gurih dan empuk; (b)
  Kemenag tahlili dan ringkas serta catatan kaki 2019 no. 28: sejenis
  burung puyuh; (c) Al-Mishbah: **KOSONG/DRAF pada sesi ini** untuk uraian
  langsungnya; dalam literatur sekunder, Ibnu Abbas meriwayatkan *salwa*
  adalah burung yang mirip *summani* (puyuh); ada pendapat minor yang
  menyebut *salwa* sebagai madu (al-Huzali, dalam bait syairnya) yang
  ditolak oleh mayoritas mufasir. Jangan diputuskan satu identifikasi
  ilmiah modern untuk *mann* (D-17).

**Perbedaan penekanan (2:57):** Hamka menekankan rahmat di tengah hukuman
(awan dan makanan tetap diberikan selama 40 tahun di padang *Tih*
sekalipun mereka sedang dihukum) dan pelajaran moral bahwa durhaka tidak
mencederai Allah; Kemenag menekankan kesesuaian fisiologis nikmat itu
dengan kebutuhan gurun (gula untuk energi, protein-lemak dari daging
puyuh) dan bahwa perintah serta larangan Allah manfaatnya kembali kepada
manusia sendiri; Al-Mishbah — sejauh terkutip — menekankan identifikasi
bendawi *mann* (butiran merah di dedaunan saat fajar, masih ditemukan di
Irak menurut asy-Sya'rawi) dan hadis *kam'ah*. Ketiganya sepakat *mann*
itu manis seperti madu dan *salwa* itu burung sebangsa puyuh, dan sepakat
kezaliman mereka tidak merugikan Allah sedikit pun.

### §5.4 — QS 2:58 — Masuklah ke negeri ini; pintu gerbang, sujud, dan *ḥiṭṭah*

**Hamka:** "Dan (ingatlah) seketika Kami berkata: Masuklah kamu ke dalam
negeri ini, maka makanlah daripadanya sebagaimana yang kamu kehendaki
dengan puas, dan masukilah pintu itu dengan merendah diri dan ucapkanlah
kata permohonan ampun, niscaya akan Kami ampuni kesalahan-kesalahan kamu,
dan akan Kami tambah (nikmat) kepada orang-orang yang berbuat baik."
Setelah mereka dikeluarkan dari tempat perhambaan di Mesir itu dan
dijanjikan kepada mereka tanah-tanah pusaka nenek-moyang mereka, yaitu
bumi Kanaan atau tanah-tanah Mesopotamia yang sekarang ini: Palestina,
sekeliling Sungai Yordania. Tetapi masuk ke sana itu tidaklah secara
melenggang saja, melainkan dengan perjuangan. Kepada mereka diberikan
perintah bagaimana cara menaklukkan sebuah negeri; hasil bumi negeri itu
boleh dimakan, sebab sudah menjadi hak mereka; sebab itu boleh kamu makan
dia dengan puas dan gembira. Dan ketika masuk ke dalam negeri itu
hendaklah dengan budi yang baik, dengan sikap yang runduk, jangan
menyombong, jangan membangkitkan sakit hati pada orang lain, dan
bersyukurlah kepada Allah atas nikmat yang telah dikurniakan-Nya dan
kemenangan yang telah diberikan-Nya, dan ucapkanlah perkataan yang
mengandung semangat mohon ampun kepada Ilahi. Kalau perintah ini mereka
turuti, niscaya jikapun ada kesalahan mereka dalam peperangan atau dalam
hal yang lain akan diampuni oleh Tuhan, dan kepada orang-orang yang sudi
berbuat baik akan dilipatgandakan Tuhan nikmat-Nya. Untuk teladan tentang
menaklukkan dan memasuki negeri musuh dengan jalan begini, ialah teladan
Nabi Muhammad sendiri seketika beliau memasuki Makkah, setelah 10 tahun
beliau diusir dari negeri itu: beliau masuk dengan muka tunduk, sampai
tercecah kepala beliau kepada leher untanya yang bernama al-Qashwa',
tidak ada sikap angkuh dan sombong.

**Quraish Shihab (Al-Mishbah):** **KOSONG/DRAF pada sesi ini.** Teks
langsung Al-Mishbah untuk 2:58 tidak ditemukan dalam penelusuran sesi ini.
Tidak diisi dari Hamka atau Kemenag (D-37). Yang dapat dicatat — bukan
sebagai uraian Al-Mishbah — ialah terjemahan Quraish Shihab atas ayat-ayat
sekitarnya yang beredar dalam sumber sekunder, yang tidak sama dengan teks
tafsirnya.

**Kemenag (tahlili):** pada permulaan ayat ini, Allah swt memerintahkan
Bani Israil untuk memasuki suatu daerah (Baitul Maqdis) dan menikmati
makanan-makanan yang ada di sana dan mensyukuri nikmat-Nya, karena mereka
telah diselamatkan dari pengejaran musuh dalam perjalanan yang amat sulit.
Mereka diperintahkan untuk mengucapkan doa kepada Allah, agar mereka
diampuni dari segala dosa yang telah mereka lakukan. Allah menegaskan
bahwa jika mereka mematuhi perintah tersebut, Dia akan mengampuni semua
kesalahan mereka, dan akan memberikan tambahan pahala dan karunia kepada
orang-orang yang berbuat kebajikan.

**Kemenag (ringkas):** ayat-ayat sebelumnya menjelaskan beragam anugerah
yang terlimpah kepada Bani Israil, sedang ayat ini menerangkan
nikmat-nikmat yang lain. Ingatlah juga ketika Kami berfirman kepada Bani
Israil, "Masuklah ke negeri ini, yaitu Baitulmaqdis setelah dapat
mengalahkan lawan-lawanmu. Sesudah itu maka makanlah dengan nikmat
berbagai makanan yang ada di sana sesukamu. Dan selanjutnya masukilah
pintu gerbangnya sambil membungkuk sebagai tanda kerendahan hati dan
penyesalan atas semua dosa yang telah diperbuat masa lalu, dan kemudian
katakanlah dengan penuh harap, 'Bebaskanlah kami dari dosa-dosa kami yang
demikian banyak.' Bila hal ini kamu lakukan dengan penuh kesadaran,
niscaya Kami ampuni dosa-dosa dan kesalahan-kesalahanmu. Dan selain dari
yang telah dianugerahkan, Kami juga akan menambah karunia dan nikmat,
baik ketika di dunia maupun di akhirat kelak, bagi orang-orang yang
benar-benar selalu berbuat kebaikan." Poin "dunia maupun akhirat" hanya
ada di versi ringkas.

**"Negeri ini" — pluralitas (berlabel sumber):**

- Hamka: bumi Kanaan / tanah-tanah Mesopotamia yang sekarang ini —
  Palestina, sekeliling Sungai Yordania; tanah pusaka nenek moyang.
- Kemenag (tahlili dan ringkas): Baitul Maqdis.
- Al-Mishbah: **KOSONG/DRAF pada sesi ini.**
- Latar klasik (bukan salah satu dari ketiga tafsir — dicatat sebagai
  latar, D-18): pendapat yang disebut paling sahih dalam literatur Ibnu
  Katsir ialah Baitul Maqdis (as-Suddi, ar-Rabi' bin Anas, Qatadah, Abu
  Muslim al-Asfahani); pendapat lain: Ariha (Yerikho), diriwayatkan dari
  Ibnu Abbas dan Abdur Rahman bin Zayd; pendapat yang lebih jauh lagi:
  negeri Mesir, diriwayatkan ar-Razi. Pintu yang dimaksud, menurut
  riwayat-riwayat klasik itu, adalah pintu *Ḥiṭṭah* di Iliya'
  (Yerusalem), dan *sujud* diartikan Ibnu Abbas sebagai rukuk/membungkuk
  melalui pintu yang kecil, atau sebagai ketundukan hati karena sujud
  sesungguhnya tidak mungkin dilakukan sambil berjalan masuk. Jangan
  diputuskan satu identifikasi di prototipe (D-18).

**Makna *ḥiṭṭah* — apa yang diminta diucapkan dan mengapa:**

- Secara leksikal (§5.1): *ḥiṭṭah* adalah permohonan agar dosa-dosa
  digugurkan/dihapuskan — "bebaskanlah kami dari dosa".
- Hamka: ucapan itu adalah perkataan yang mengandung semangat mohon ampun
  kepada Ilahi, diucapkan bersama sikap runduk dan syukur atas kemenangan;
  jika ditaati, kesalahan dalam peperangan atau hal lain akan diampuni
  dan nikmat dilipatgandakan bagi yang berbuat baik.
- Kemenag (tahlili): mereka diperintahkan mengucapkan doa agar diampuni
  dari segala dosa yang telah mereka lakukan; ketaatan mendatangkan
  ampunan dan tambahan pahala/karunia. Kemenag (ringkas): ucapkan dengan
  penuh harap, "Bebaskanlah kami dari dosa-dosa kami yang demikian
  banyak", sebagai tanda kerendahan hati dan penyesalan atas dosa masa
  lalu, dilakukan dengan penuh kesadaran.
- Al-Mishbah: **KOSONG/DRAF pada sesi ini.**
- Latar klasik (bukan salah satu dari ketiga tafsir): Ibnu Abbas
  menafsirkan *ḥiṭṭah* sebagai "mohonlah ampunan Allah"; al-Hasan dan
  Qatadah: "bebaskanlah kami dari kesalahan kami"; sebagian menyebut
  maknanya adalah kalimat *lā ilāha illallāh* atau kalimat istigfar.
  Mengapa diminta: sebagai pengakuan dosa dan permohonan ampun pada saat
  kemenangan — kemenangan dan masuk negeri tidak boleh dirayakan dengan
  kesombongan, melainkan dengan kerendahan hati dan istigfar. Jangan
  disajikan satu pemaknaan *ḥiṭṭah* sebagai keputusan (D-18).

### §5.5 — QS 2:59 — Orang zalim mengganti perkataan; azab dari langit

**Hamka:** "Maka menggantilah orang-orang yang durhaka dengan kata-kata
yang tidak diperintahkan kepada mereka." Kata *ḥiṭṭah* yang berarti
permohonan ampun kepada Ilahi, mereka ganti dengan kata lain, yaitu
*hinṭah* yang berarti minta gandum kepada Ilahi. Artinya bukanlah mereka
merundukkan kepala dengan segala kerendahan hati kepada Tuhan, sebab
negeri itu telah dapat ditaklukkan, melainkan hanya mengingat berapa
puluh karung gandumkah yang akan mereka dapat dengan merampas kekayaan
penduduk yang ditaklukkan. Meskipun memang demikian ditulis oleh setengah
penafsir, tetapi yang terang ialah bahwa tidak mereka lakukan sebagai
yang diperintahkan, melainkan mereka ubah perintah Tuhan sekehendak hati,
tidak sebenar-benar patuh jiwa mereka kepada disiplin Tuhan; ada rupanya
yang membuat langkah-langkah dan cara yang lain. "Lalu Kami turunkanlah
atas orang-orang yang zalim itu siksaan dari langit, oleh karena mereka
melanggar perintah." Maksud ayat ini sudah tegas: ada dalam kalangan
mereka yang tidak setia menjalankan apa yang diperintahkan; tidak menurut
sebagaimana yang diinstruksikan. Disuruh tunduk, mereka menyombong.
Disuruh memakai kata-kata yang berisi memohon ampun, mereka minta gandum.
Disuruh makan baik-baik, mereka makan dengan rakus — padahal itulah
pantang besar dalam perjuangan, karena tentara adalah alat semata-mata
dari panglima yang memegang komando. Oleh karena mereka merubah-rubah
perintah, maka yang merubah itu, atau yang zalim itu, mendapatlah siksaan
dari langit. Dengan peringatan ini kembali kepada Bani Israil di zaman
Nabi, terbukalah rahasia kebiasaan mereka, yaitu tidak tulus menjalankan
perintah; bagi Nabi saw sendiri pun menjadi peringatan bahwa keras kepala
adalah bawaan mereka sejak dari nenek-moyang mereka. Kalau kita lihat
catatan sejarah Bani Israil ketika dibawa dan dibimbing Nabi Musa itu, ia
sendiripun kerapkali mencela mereka dengan memberikan cap keras kepala,
keras tengkuk dan sebagainya. Dan siksaan yang datang pun sudah
bermacam-macam terhadap yang salah: kadang-kadang ditenggelamkan,
kadang-kadang disapu oleh bahaya sampar.

**Quraish Shihab (Al-Mishbah):** **KOSONG/DRAF pada sesi ini.** Teks
langsung Al-Mishbah untuk 2:59 tidak ditemukan dalam penelusuran sesi ini.
Tidak diisi dari Hamka atau Kemenag (D-37). Yang dapat dicatat — bukan
sebagai uraian Al-Mishbah — ialah terjemahan Quraish Shihab atas 2:59 yang
beredar di surahquran.com ("Tetapi orang-orang yang lalim dan melanggar
perintah Tuhan, lalu mengatakan apa-apa yang tidak diperintahkan untuk
dikatakannya sebagai sikap melecehkan dan durhaka, maka Allah akan
menurunkan siksa dari atas mereka sebagai ganjaran atas kefasikan dan
ketidaktaatan mereka kepada perintah Allah") — itu adalah redaksi
terjemahan, bukan uraian tafsir, dan status kutipannya DRAF.

**Kemenag (tahlili):** dalam ayat ini diterangkan bahwa Bani Israil tidak
mau melaksanakan perintah dan petunjuk-petunjuk Allah, bahkan sebaliknya
mereka melakukan hal-hal yang bertentangan dengan perintah-perintah
tersebut, seolah-olah mereka tidak mengakui adanya segala perintah itu.
Mereka mengatakan bahwa hal-hal sebaliknyalah yang diperintahkan kepada
mereka. Demikianlah orang yang fasik dengan mudah memutarbalikkan
kenyataan. Orang-orang yang durhaka senantiasa menyalahi perintah,
apabila mereka ditugaskan melakukan pekerjaan yang terasa berat bagi
mereka. Pada akhir ayat ini dijelaskan bahwa karena sikap mereka yang
ingkar dan tidak mematuhi perintah itu, Allah menurunkan azab kepada
mereka. **Dalam ayat ini tidak dijelaskan macam azab yang diturunkan
itu.** Allah menguji Bani Israil dengan bermacam-macam cobaan setiap kali
mereka melakukan kefasikan dan kezaliman.

**Kemenag (ringkas):** setelah mengenyam berbagai kenikmatan itu, ternyata
Bani Israil tetap ingkar kepada Allah. Sebagai balasan dari beragam
anugerah tersebut, lalu orang-orang yang zalim itu bahkan mengganti
perintah Allah yang disyariatkan untuk kebaikan mereka dengan mengerjakan
sesuatu yang justru tidak diperintahkan kepada mereka. Di antara perbuatan
yang mereka lakukan adalah mengganti perintah sujud dengan mengangkat
kepala, tunduk sebagai bukti ketaatan dengan pembangkangan, dan rendah
hati dengan sikap angkuh serta sombong. Maka, akibat dari keingkaran dan
kesombongan ini, Allah menegaskan, "Kami, melalui para malaikat atau
bencana, turunkan malapetaka yang merupakan siksa yang amat pedih dari
langit yang datangnya tidak terduga kepada orang-orang yang zalim itu."
Hal yang sedemikian ini karena mereka selalu berbuat fasik, yaitu tidak
pernah bersyukur dan selalu menyiratkan pembangkangan dan kesombongan.
Frasa "melalui para malaikat atau bencana" dan "siksa yang amat pedih …
datangnya tidak terduga" hanya ada di versi ringkas.

**Siapa yang disambar/dihukum di 2:59 dan sifat azabnya:**

- Yang dihukum ialah *allażīna ẓalamū* — orang-orang yang zalim di antara
  mereka, yaitu yang mengganti perintah itu — bukan seluruh Bani Israil
  tanpa kecuali. Ketiga tafsir yang terbaca (Hamka dan Kemenag; Al-Mishbah
  KOSONG) tidak menyatakan azab itu menimpa semua orang; redaksi ayat
  sendiri mengulang *allażīna ẓalamū* dua kali, sebagai penegasan dan
  kecaman.
- Sifat azabnya: ayat menyebut *rijz mina as-samā'* (azab/malapetaka dari
  langit) karena kefasikan mereka (*bi-mā kānū yafsuqūn*). Kemenag tahlili
  menegaskan macam azabnya **tidak dijelaskan dalam ayat ini**, dan Allah
  menguji mereka dengan bermacam-macam cobaan setiap kali mereka berbuat
  fasik dan zalim. Kemenag ringkas merumuskannya sebagai malapetaka/siksa
  yang amat pedih dari langit, melalui para malaikat atau bencana, yang
  datangnya tidak terduga. Hamka menyebut siksaan dari langit tanpa
  menentukan satu bentuknya, dan mencontohkan siksaan-siksaan yang
  bermacam-macam terhadap yang bersalah dalam sejarah mereka
  (ditenggelamkan, disapu bahaya sampar) — contoh-contoh itu adalah uraian
  Hamka, bukan penentuan macam azab 2:59.
- Latar klasik (bukan salah satu dari ketiga tafsir — D-19): hadis Bukhari
  dari Abu Hurairah meriwayatkan Bani Israil diperintah masuk sambil
  bersujud dan mengucapkan *ḥiṭṭah*, tetapi mereka masuk dengan mengesot
  di atas pantat mereka dan menggantinya dengan *ḥabbah fī sya'rah* (biji
  dalam sebutir gandum/jelai); Jalalain (via surahquran.com) menyebut
  siksa itu berupa penyakit taun, dan dalam waktu satu jam ada 70 ribu
  orang atau mendekati jumlah itu di antara mereka yang mati. Angka dan
  bentuk taun ini **bukan** isi Hamka, Al-Mishbah, maupun Kemenag yang
  dibaca — jangan disajikan sebagai isi ketiga tafsir itu (D-19).

**Pluralitas yang dicatat (2:59):** apa yang diganti — (a) perkataan
*ḥiṭṭah* (permohonan ampun) diganti *hinṭah/ḥabbah* (minta gandum/biji)
— Hamka (*hinṭah* = minta gandum) dan hadis Bukhari dalam literatur
klasik (*ḥabbah fī sya'rah*); (b) sikap sujud diganti dengan mengangkat
kepala dan masuk dengan membelakangi/mengesot — Kemenag ringkas dan
literatur klasik; (c) perintah Allah secara umum diganti dengan
mengerjakan yang tidak diperintahkan — Kemenag tahlili. Hamka sendiri
mencatat: "meskipun memang demikian ditulis oleh setengah penafsir"
tentang *hinṭah*, yang terang ialah mereka mengubah perintah sekehendak
hati. Jangan diputuskan satu bentuk penggantian (D-19).

### §5.6 — QS 2:60 — Musa memohon air; dua belas mata air dari batu

**Hamka:** "Dan (ingatlah) seketika Musa memohonkan air untuk kaumnya,
lalu Kami katakan: Pukullah dengan tongkatmu itu akan batu." Dalam
perjalanan jauh itu tentu bertemu juga dengan padang belantara yang kering
dari air. Kalau berjumpa dengan keadaan yang demikian, Bani Israil itu
sudah ribut, mengomel dan melepaskan kata-kata yang menunjukkan jiwa yang
kecil kepada Nabi Musa. Tiba di tempat yang kering kurang air, mereka
mengomel: mengapa kami dibawa ke tempat ini; mengapa kehidupan kami yang
senang cukup air di Mesir disuruh meninggalkan dan dibawa ke tempat yang
kering ini; apa kami disuruh mati? Musa pun memohonlah kepada Tuhan agar
mereka diberi air. Maka disuruh Tuhan kepada Musa memukul batu dengan
tongkat: "Maka memancarlah daripadanya dua belas mata air," sebanyak
suku-suku Bani Israil, "yang sesungguhnya telah tahu tiap-tiap golongan
akan tempat minum mereka." Dan sebagaimana rahmat turunnya *manna* dan
*salwa*, disuruhkan juga kepada mereka agar nikmat ini diterima dengan
syukur. Kalau bukanlah dengan mu'jizat dan kurnia Ilahi tidaklah mereka
akan mendapat air di tempat sekering itu, padang pasir yang tandus. Sebab
itu Tuhan bersabda: "Makanlah dan minumlah dari kurnia Allah, dan
janganlah kamu mengacau dan membuat kerusakan di bumi." Ini diingatkan
kembali kepada Bani Israil, demikian besar nikmat Tuhan atas mereka. Dan
diperingatkan juga kepada manusia umumnya: janganlah sampai setelah nikmat
bertimpa-timpa datang, lalu lupa kepada yang memberikan nikmat, lalu
berbuat kekacauan dan kerusakan. Jangan hanya mengomel menggerutu ketika
kekeringan nikmat, lalu mengacau dan menyombong setelah nikmat ada.

**Quraish Shihab (Al-Mishbah):** teks langsung **tidak terbaca pada sesi
ini**; yang ada ialah kutipan sekunder yang mengutip Al-Mishbah dan
sintesis Rumah Fiqih yang merujuknya — dicatat berlabel, DRAF (D-37).
Menurut kutipan-kutipan itu: (a) ayat 2:60 nampaknya bukan lanjutan
peristiwa dari ayat sebelumnya — di dua ayat sebelumnya dikisahkan Bani
Israil masuk ke Baitul Maqdis dan makan banyak makanan enak, tetapi ayat
ini malah menceritakan mereka kekurangan air di tengah gurun; boleh jadi
ini semacam *flash-back*, kisahnya kembali ke belakang; aḍ-Ḍaḥḥāk
meriwayatkan dari Ibnu Abbas bahwa permintaan air itu kejadiannya bukan
setelah mereka masuk Baitul Maqdis, melainkan ketika mereka masih tersesat
dalam kurun 40 tahun di Gurun Sinai; al-Fakhr ar-Razi dalam *Mafātīḥ
al-Gaib* mendukungnya dengan dua alasan: tidak masuk akal meminta air
ketika sudah berada di dalam Baitul Maqdis, dan batu yang dipukul lebih
relevan bila batunya ada di gurun, bukan di dalam kota — namun ar-Razi
juga menyebutkan ada pendapat yang menyatakan kejadiannya bukan di Gurun
Sinai tetapi di waktu yang lain (sintesis Rumah Fiqih, *60702 —
Al-Baqarah 60-61*, yang mengutip Al-Mishbah pada 2:61 untuk riwayat
Perjanjian Lama); (b) dalam kutipan tesis yang merujuk Al-Mishbah, Quraish
Shihab menyentuh ayat 59 lalu menekankan pada 2:60 nikmat air yang
diberikan kepada suku-suku Bani Israil — pemberian nikmat air ini bersifat
umum dan boleh terjadi pada mana-mana tempat dan bila-bila waktu sahaja;
Allah mengabulkan permintaan Musa dengan cepat dan tanpa penantian, seperti
difahami melalui penggunaan huruf *fa'* (maka) dan bukannya *ṡumma*
(kemudian); didahulukannya kata tongkat pada pangkal ayat ini
mengisyaratkan tongkat tersebut memiliki keistimewaan sebagai mukjizat
Musa. Kedua kutipan ini berstatus sekunder — bukan teks Al-Mishbah yang
dibaca langsung — dan tidak boleh disajikan sebagai uraian Al-Mishbah yang
terverifikasi (D-37).

**Kemenag (tahlili):** pada permulaan ayat ini, Allah swt mengisahkan
bagaimana Nabi Musa a.s. berdoa kepada Allah untuk mendapatkan air minum
bagi para pengikutnya yang terdiri dari dua belas suku. Allah mengabulkan
doa tersebut, lalu memerintahkan Nabi Musa memukulkan tongkatnya ke sebuah
batu besar yang ada di padang pasir itu. Tiba-tiba memancarlah air dari
batu itu sebanyak dua belas sumber, sehingga masing-masing suku dari kaum
Nabi Musa itu mendapatkan air minum secukupnya. Kejadian ini merupakan
mukjizat bagi Musa untuk membuktikan kerasulannya, dan untuk menunjukkan
kekuasaan Allah. Sesungguhnya Allah kuasa memancarkan air dari batu,
tanpa dipukul dengan tongkat lebih dahulu, tetapi Allah hendak
memperlihatkan kepada hamba-Nya hubungan sebab dengan akibat: apabila
mereka menginginkan sesuatu harus berusaha dan bekerja untuk mendapatkannya
sesuai proses hubungan antara sebab dan akibat. Allah telah menyediakan
rezeki untuk setiap makhluk-Nya yang hidup di bumi ini, tetapi rezeki itu
tidak datang sendiri, melainkan harus diusahakan dan harus ditempuh
cara-caranya; siapa yang malas berusaha tentu tidak akan mendapatkan rezeki
yang diperlukan. Di samping itu Allah telah menciptakan manusia mempunyai
pikiran dan perasaan yang terbatas, sehingga dia hanya dapat memahami yang
berada dalam daerah jangkauan indera, pikiran, dan perasaannya; apabila dia
melihat adanya sesuatu yang berada di luar kemampuannya, dia berusaha
mengembalikan persoalannya kepada yang telah diketahuinya; bila dia tidak
dapat memahaminya sama sekali, dia menjadi bingung, apalagi hal itu terjadi
di hadapannya berulang kali. Maka Allah memperlihatkan mukjizat melalui
para nabi sesuai dengan keadaan umat pada masa nabi itu. Allah menyuruh
mereka makan dan minum dari rezeki yang telah dilimpahkan kepada mereka,
dan mereka dilarang untuk berbuat kezaliman.

**Kemenag (ringkas):** pada ayat-ayat sebelumnya dijelaskan tentang beragam
anugerah yang dilimpahkan kepada Bani Israil. Selanjutnya pada ayat ini
diingatkan pula tentang nikmat lain yang merupakan mukjizat Nabi Musa,
yaitu ketersediaan air yang sangat diperlukan semua makhluk hidup.
Ingatlah ketika Musa memohon air untuk kaumnya pada saat mereka sedang
kehausan di gurun Sinai, lalu Kami berfirman kepadanya, "Pukullah batu
yang ada di hadapanmu itu dengan tongkatmu yang merupakan mukjizatmu!"
Maka seketika itu memancarlah daripadanya dua belas mata air, sesuai
dengan jumlah suku yang ada pada Bani Israil, yang merupakan keturunan
dari dua belas anak Nabi Yakub. Setiap suku telah mengetahui tempat
minumnya masing-masing, seperti yang disebutkan dalam Surah al-A'raf/7:160,
yaitu bahwa setiap suku dari 12 suku dari Bani Israil mengetahui mata air
mana yang menjadi bagian mereka. Karena itu, makanlah dari anugerah Allah
yang berupa *al-mann* dan *as-salwa*, dan minumlah air yang memancar dari
batu sebagai rezeki yang diberikan Allah kepada kamu semua, dan janganlah
kamu berkeliaran di bumi dengan tanpa tujuan yang jelas, apalagi dengan
berbuat kerusakan yang akan mengakibatkan kerugian dan hal-hal negatif
bagi makhluk lainnya. Identifikasi "12 suku = keturunan 12 anak Nabi
Yakub" dan rujukan QS 7:160 hanya ada di versi ringkas.

**Dua belas mata air — kaitan dengan dua belas suku:**

- Hamka: dua belas mata air itu "sebanyak suku-suku Bani Israil", tiap
  golongan telah tahu tempat minum mereka.
- Kemenag (tahlili): dua belas sumber, sehingga masing-masing suku
  mendapatkan air minum secukupnya. Kemenag (ringkas): dua belas mata air
  sesuai dengan jumlah suku, keturunan dari dua belas anak Nabi Yakub,
  dengan rujukan QS 7:160.
- Al-Mishbah: teks langsung **KOSONG/DRAF pada sesi ini**; dalam sintesis
  sekunder, *unās* dimaknai sebagai 12 klan Bani Israil yang asalnya dari
  12 anak Nabi Ya'qub, dan disebutkan batu itu punya empat sisi dengan
  masing-masing tiga sumber mata air, sehingga total 12 titik — rincian
  "empat sisi × tiga mata air" dan ukuran batu "sebesar kepala
  manusia/sapi" serta batu yang dibawa-bawa selama 40 tahun adalah catatan
  para mufasir dalam literatur sekunder (sintesis Rumah Fiqih), bukan isi
  ketiga tafsir yang dibaca — DRAF (D-20).
- Urutan peristiwa 2:60 — *flash-back* atau lanjutan: hanya Al-Mishbah
  (kutipan sekunder) yang membahasnya secara eksplisit (kemungkinan
  *flash-back* ke masa 40 tahun di Gurun Sinai, dengan dua alasan ar-Razi
  dan pendapat tandingan yang dicatat ar-Razi sendiri); Hamka
  menempatkannya sebagai episode perjalanan di padang belantara tanpa
  label kronologis; Kemenag tahlili mengisahkannya sebagai doa Musa tanpa
  membahas urutan terhadap 2:58–59, sedangkan Kemenag ringkas
  menempatkannya "pada saat mereka sedang kehausan di gurun Sinai".
  Jangan diputuskan satu penempatan kronologis (D-20).

**Perbedaan penekanan (2:60):** Hamka menekankan watak mengomel kaum itu
(menggerutu saat kekurangan, menyombong setelah nikmat ada) dan peringatan
umum bagi manusia; Kemenag menekankan mukjizat sebagai bukti kerasulan
dan kekuasaan Allah, serta pelajaran sebab-akibat (rezeki harus
diusahakan, mukjizat sesuai dengan keadaan umat pada masa nabi itu);
Al-Mishbah — sejauh terkutip sekunder — menekankan analisis bahasa dan
munasabah (huruf *fa'* sebagai tanda pengabulan yang cepat, tongkat
didahulukan sebagai isyarat mukjizat, dan kemungkinan *flash-back*).

### §5.7 — Pola umum kelima ayat (2:56–60)

1. **Rahmat yang berulang sesudah azab, lalu pelanggaran yang berulang
   sesudah rahmat.** 2:56 (kebangkitan sesudah petir) → 2:57 (awan dan
   makanan di tengah hukuman 40 tahun) → 2:58 (perintah masuk negeri
   dengan kerendahan hati) → 2:59 (penggantian perintah dan azab) → 2:60
   (air dari batu). Pola "azab → rahmat → pelanggaran → azab → rahmat"
   ini dibaca ketiga mufasir sebagai sejarah pembangkangan yang berulang,
   bukan satu peristiwa tunggal. Hamka merumuskannya sebagai keras kepala
   bawaan sejak nenek moyang; Kemenag sebagai ujian yang berulang setiap
   kali mereka berbuat fasik dan zalim; Al-Mishbah (2:55–56) sebagai
   rahmat yang dicurahkan lagi sesudah setiap peristiwa.
2. **Syukur sebagai tujuan yang dinyatakan, dan sebagai ukuran.** 2:56
   ditutup *la'allakum tasykurūn* (sama dengan 2:52); 2:57 memerintahkan
   makan dari yang baik-baik; 2:60 memerintahkan makan-minum dari rezeki
   Allah. Ketiga mufasir sepakat: syukur bukan sekadar ucapan, melainkan
   ketaatan — Hamka: ibadat dan tidak menyalahkan Tuhan saat sengsara;
   Al-Mishbah (2:56): syukur sebagai wujud taat sesudah dihidupkan untuk
   bertaubat; Kemenag: syukur sebagai pelajaran bagi generasi kemudian
   dan sebagai pengakuan bahwa perintah Allah manfaatnya kembali kepada
   manusia.
3. **Nikmat jasmani yang menuntut sikap ruhani.** Awan, *manna*, *salwa*,
   hasil bumi negeri, dan air dari batu semuanya nikmat jasmani; tetapi
   perintah yang menyertainya bersifat ruhani: masuklah dengan sujud dan
   *ḥiṭṭah* (2:58), jangan berbuat kerusakan (2:60). Kegagalan mereka —
   menurut Hamka dan Kemenag — justru pada sikap: disuruh tunduk mereka
   menyombong, disuruh mohon ampun mereka minta gandum, disuruh makan
   baik-baik mereka makan dengan rakus.
4. **Kezaliman yang kembali kepada pelakunya.** 2:57 menegaskan mereka
   tidak menzalimi Allah, melainkan menzalimi diri sendiri; 2:59
   menegaskan azab menimpa *allażīna ẓalamū* karena kefasikan mereka
   sendiri. Hamka merumuskannya sebagai: Tuhan tidak teraniaya oleh
   durhaka manusia, manusialah yang mencelakakan dirinya; Kemenag
   (ringkas 2:57) merumuskannya sebagai: ditaati atau tidak, Allah tetap
   Allah dengan Kemahaagungan-Nya.
5. **Perintah yang mudah diputarbalikkan oleh orang fasik.** Kemenag
   tahlili 2:59 merumuskan kaidahnya: orang fasik dengan mudah
   memutarbalikkan kenyataan dan menyalahi perintah apabila tugas itu
   terasa berat. Hamka menambahkan dimensi disiplin perjuangan: tentara
   adalah alat panglima; mengubah perintah sekehendak hati adalah pangkal
   siksaan.

### §5.8 — Perbedaan penekanan ketiga mufasir

- **Hamka (Al-Azhar):** paling naratif, paling keras nada kecamannya, dan
  paling banyak memberi teladan sejarah. Menekankan rahmat di tengah
  hukuman 40 tahun di padang *Tih* (2:57); negeri sebagai tanah pusaka
  Kanaan/Palestina dan perjuangan memasukinya, dengan teladan masuknya
  Nabi Muhammad ke Makkah yang tunduk (2:58); penggantian *ḥiṭṭah*
  menjadi *hinṭah* (minta gandum) sebagai gambaran kerakusan rampasan dan
  tidak tulus menjalankan perintah, serta keras kepala sebagai bawaan
  sejak nenek moyang (2:59); watak mengomel kaum itu dan peringatan umum
  jangan menggerutu saat kekurangan lalu menyombong setelah nikmat ada
  (2:60); serta tiga bacaan atas kebangkitan 2:56. Paling banyak merujuk
  riwayat Ibnu Abbas dan Kitab Perjanjian Lama.
- **Quraish Shihab (Al-Mishbah):** paling analitis-bahasa dan paling
  eksplisit menyajikan pluralitas — sejauh terbaca. Pada 2:56: tiga
  kemungkinan hakikat *aṣ-ṣā'iqah* dan beberapa pendapat atas mati/pingsan;
  pada 2:57 (kutipan sekunder): identifikasi bendawi *mann* sebagai
  butiran merah di dedaunan saat fajar; pada 2:60 (kutipan sekunder):
  analisis huruf *fa'*, pendahuluan tongkat sebagai isyarat mukjizat, dan
  kemungkinan *flash-back* ke Gurun Sinai. **Untuk 2:58–59 teksnya
  KOSONG/DRAF pada sesi ini**, dan untuk 2:57 serta 2:60 hanya tersedia
  kutipan sekunder — sehingga perbandingan pada ayat-ayat itu timpang dan
  harus dinyatakan demikian, bukan diratakan.
- **Kemenag (tahlili):** paling ringkas dan paling bersifat pengajaran
  resmi. Menekankan kebangkitan sebagai pelajaran kesatuan umat manusia
  dan tanggung jawab antargenerasi (2:56); kesesuaian fisiologis *mann*
  dan *salwa* dengan kebutuhan gurun dan kaidah bahwa perintah/larangan
  Allah manfaatnya kembali kepada manusia (2:57); Baitul Maqdis dan
  ampunan bagi yang patuh (2:58); penegasan bahwa macam azab 2:59 **tidak
  dijelaskan dalam ayat**, serta kaidah orang fasik memutarbalikkan
  kenyataan (2:59); dan mukjizat sebagai bukti kerasulan plus pelajaran
  sebab-akibat (2:60). Kemenag (ringkas) menambahkan poin-poin yang tidak
  ada di tahlili: "sebagian besar mati, generasi selamat dibangkitkan"
  (2:56), 40 tahun tersesat karena enggan memerangi orang durhaka di Syam
  (2:57), tambahan karunia "baik di dunia maupun di akhirat" (2:58), azab
  "melalui para malaikat atau bencana … datangnya tidak terduga" (2:59),
  dan 12 suku sebagai keturunan 12 anak Yakub dengan rujukan QS 7:160
  (2:60).

**Tidak ada pertentangan pokok akidah** di antara ketiga mufasir pada
2:56–60 sejauh yang terbaca: ketiganya sepakat Allah membangkitkan
sesudah mati sebagai rahmat di dunia, menganugerahkan awan/*manna*/
*salwa*/air sebagai nikmat yang menuntut syukur, memerintahkan masuk
negeri dengan kerendahan hati dan istigfar, menghukum orang-orang zalim
yang mengganti perintah karena kefasikan mereka, dan melarang berbuat
kerusakan. Perbedaan yang ada adalah perbedaan penekanan, identifikasi
bendawi (*mann*, "negeri ini", macam azab), dan penempatan kronologis
(2:60) — semuanya disajikan sebagai pluralitas berlabel, bukan sebagai
pertentangan akidah.

## §6 — Qiraat (seluruh lapisan selain Ḥafṣ berstatus DRAF, tanpa tabel varian)

Bacaan acuan: Ḥafṣ 'an 'Āṣim. Tidak ada tabel varian qiraat yang diterbitkan
untuk 2:56–60 pada tahap ini. Lokus wajib-periksa ke sumber primer
(*Kitāb al-Sab'ah*, *al-Taysīr*, *al-Syāṭibiyyah*, *al-Nasyr*,
*al-Ṭayyibah*, mushaf Warsy/Qālūn) — **daftar lokus, bukan klaim varian**
(D-10):

- 2:56 — hamzah *ba'atha*; *min ba'di* (iqlab); *mawtikum*; *tashkurūn*.
- 2:57 — *ẓallalnā* (bentuk II); *al-ghamām*; *anzalnā* (bentuk IV);
  *al-mann / as-salwá* (alif maqṣūrah); *ṭayyibāti*; *razaqnākum*;
  *ẓalamūnā / yaẓlimūn*; *lākin* (madd); *anfusahum*.
- 2:58 — *wa-idh qulnā*; *udkhulū*; *hādhihi* (hā' — ṣilah?); *al-qaryah*;
  *ḥaythu shi'tum*; *raghadan*; *al-bāb*; *sujjadan*; *ḥiṭṭatun*;
  *naghfir* (jussive); *khaṭāyākum* (madd); *sanazīdu*; *al-muḥsinīn*.
- 2:59 — *baddala* (bentuk II); *alladhīna ẓalamū* (2×); *qawlan ghayra*;
  *qīla* (mabnī majhūl); *anzalnā*; *rijzan*; *as-samā'* (hamzah, madd);
  *yafsuqūn*.
- 2:60 — *wa-idhi istasqá* (bentuk X); *mūsá* (madd, imālah?); *liqawmihī*
  (hā' kināyah — ṣilah?); *iḍrib bi'aṣāka*; *al-ḥajar*; *infajarat*
  (bentuk VII — bandingkan *inbajasat* 7:160); *ithnatā 'ashrata 'aynan*
  (bilangan); *qad 'alima*; *kullu unāsin mashrabahum*; *kulū wa-ishrabū*;
  *rizqillāh* (madd); *ta'thaw*; *al-arḍi*; *mufsidīn* (bentuk IV).

## §7 — Daftar butir DRAF bernomor (gabungan — validasi manusia sebelum publikasi)

**Cara baca:** setiap butir harus diubah menjadi DITELAAH lalu TERVALIDASI
oleh manusia (dengan sumber yang dicatat) sebelum tampil sebagai rujukan.
Selama berstatus DRAF, butir itu tidak boleh dikutip sebagai data final.
Penomoran mengikuti pemetaan dossier sebelumnya: D-01–D-13 standar
(sejajar dossier 2:1–5), D-14 pemenggalan waqf, D-15 i'rāb penentu makna,
D-16–D-20 topik tafsir khusus perikop ini, D-21–D-36 tambahan spesifik
bagian ini, D-37–D-41 tambahan dari berkas tafsir/teks/anotasi dan dari
rekonsiliasi koordinator. Pemetaan nomor lokal berkas kerja ke daftar ini
ada di §8.

### D-01 — Encoding Arab: tatweel 0× pada rentang ini; dagger alif dan alif waslah berbeda posisi dengan Bimas
Hitungan programatis dari berkas Tanzil asli: tatweel **0×** (2:56–60) —
ketiga kalinya 0 sejak 2:26–30; deret antar-rentang kini 0× (2:26–30) / 4×
(2:31–35) / 1× (2:36–40) / 1× (2:41–45) / 1× (2:46–50) / 0× (2:51–55) /
**0× (2:56–60)** — distribusi tidak merata, jangan digeneralisasi. Dagger
alif 10, alif waslah 20, maddah 2, mīm kecil U+06E2 ×1, nol kecil 12,
yā' kecil 1, waw kecil 0, alif maqṣūrah 6, rub' ×1, waqf U+06D6 ×5 +
U+06DA ×1. Bimas berbeda: alif waslah **0** di semua ayat (diganti alif
biasa), nol kecil **0** (Bimas tidak memakai nol kecil), dagger alif
total 11 (2:60 Bimas 3 vs Tanzil 2 — Bimas menulis *Allāh* dengan dagger
alif), alif maqṣūrah 2:59 Bimas 1 vs Tanzil 2, maddah Bimas memakai U+06E4
pada *as-samā'* 2:59 (lihat D-28). Lokus rawan: *ba'athnākum* (dagger
alif, 2:56); *as-salwá / ṭayyibāti / razaqnākum / lākin* (dagger alif,
2:57); *hādhihi / khaṭāyākum* (dagger alif, 2:58); *as-samā'* (maddah,
2:59); *istasqá / mūsá* (dagger alif, 2:60); *liqawmihī* (yā' kecil,
2:60); *rizqillāh* (2:60). **Yang harus dilakukan:** bandingkan hitungan
ini dengan Mushaf Madinah cetak; tetapkan satu teks sumber; larang
normalisasi diam-diam (mis. mengganti dagger alif menjadi alif biasa,
menghapus nol kecil, atau menyalin ortografi Bimas yang disederhanakan ke
kolom Arab); catat hasil hitungan ini berdampingan dengan hitungan rentang
sebelumnya sebagai bukti ketidakmerataan, bukan sebagai pola.

### D-02 — Rasm 'Utsmānī vs imla'i: pilihan standar tampilan belum diputuskan
Seperti pada 2:1–5, 2:31–35, 2:36–40, 2:41–45, 2:46–50, dan 2:51–55,
pilihan ini belum diputuskan di lab — dan keputusan 2:1–5 harus dipakai
konsisten di sini. Pada 2:56–60 perbedaannya nyata: Bimas menulis *mūsá*
sebagai مُوْسٰى (2:60) vs Tanzil مُوسَىٰ; Bimas menulis *Allāh* dengan
dagger alif vs Tanzil tanpa; Bimas 0 alif waslah vs Tanzil 20; Bimas 0 nol
kecil vs Tanzil 12; Bimas memakai maddah U+06E4 (2:59) dan ṣilah U+0656
(2:60) di tempat Tanzil memakai U+0653 dan yā' kecil U+06E6. Bila prototipe
menampilkan rasm 'Utsmānī di kartu ayat tetapi imla'i di keping kata /
panel detail (atau sebaliknya), pengguna akan mengira ada dua kata yang
berbeda. Perhatian khusus: *khaṭāyākum* (2:58) vs *khaṭī'ātikum* (7:161)
adalah dua ejaan berbeda untuk kata yang berakar sama — jangan diseragamkan
(lihat D-21); *qad 'alima kullu unāsin mashrabahum* (2:60) identik dengan
7:160 dan harus dieja selaras. **Yang harus dilakukan:** putuskan satu
standar (atau dua lapisan berlabel) yang sama dengan 2:1–5; daftar semua
kata 2:56–60 yang ejaannya berbeda antara kedua rasm dari berkas Tanzil
dan laman Bimas, bukan dari ingatan.

### D-03 — Tanda waqf antar mushaf berbeda codepoint-nya; mana yang ditampilkan belum diputuskan
Inventarisasi sudah dilakukan pada giliran ini (lihat D-27): posisi waqf
Tanzil dan Bimas **sepakat 100%** (2:57 ×2, 2:58 ×1, 2:60 ×3; 2:56 dan
2:59 tanpa tanda), tetapi codepoint-nya berbeda — Tanzil memakai ۖ
(U+06D6) ×5 dan ۚ (U+06DA) ×1, Bimas memakai ۗ (U+06D7) ×6 untuk semua
posisi. Tanda waqf bukan hiasan — ia memengaruhi pemenggalan perintah
2:58 dan 2:60; lihat D-14. 'Ain kecil U+08D6 di akhir 2:59 (Bimas) bukan
tanda waqf — lihat D-35. **Yang harus dilakukan:** putuskan lapisan
tampilan; bila keterangan waqf dicantumkan, rujuk kitab waqf; nyatakan
status tiap tanda yang hanya ada di satu mushaf (di sini: tidak ada —
semua posisi sepakat, hanya codepoint berbeda); pisahkan penanda rub'
(awal 2:60) dan penanda 'ain kecil (akhir 2:59) dari tanda waqf dalam
tampilan.

### D-04 — Konsistensi transliterasi: satu sistem Kemenag SKB 1987, jangan campur — transliterasi Bimas sudah diambil, tetap DRAF sampai cetakan
Sistem Kemenag (SKB No. 158/1987 dan No. 0543b/U/1987) memakai Ṡ, Ż, Ṣ, Ḍ,
Ṭ, Ẓ, sy, kh, ', ', ā/ī/ū. Transliterasi Bimas 2:56–60 sudah diambil
langsung dari laman Bimas (lihat §3) — tetapi tetap DRAF sampai dicocokkan
ke PDF LPMQ 2019. Titik rawan yang sudah terlihat: asimilasi antar-kata
yang tidak konsisten ("faqulnaḍrib", "minhuṡnatā", "unāsim masyrabahum",
"mir rizqillāhi", "fil-arḍi", "Wa iżistasqā" pada 2:60 vs "fa anzalnā"
memakai spasi pada 2:59 dan "minhā ḥaiṡu" tanpa asimilasi pada 2:58);
spasi sesudah hubung pada "wadkhulul- bāba" 2:58 (anomali yang sama seperti
"'alal- 'ālamīn" 2:47 dan "bittikhāżikumul- 'ijla" 2:54); "(a)"/"(u)"/"(n)"
akhir ayat ("tasykurūn(a)", "yaẓlimūn(a)", "sanazīdul-muḥsinīn(a)",
"yafsuqūn(a)", "'ainā(n)", "mufsidīn(a)"); penulisan *ż* untuk żāl
(*lażīna, gairal-lażī* 2:59) jangan tukar dengan *z*; penulisan *ṡ* untuk
ṡā' (*ṡumma, ba'aṡnākum, syi'tum, ta'ṡau*); penulisan *ṣ* untuk ṣād
(*bi'aṣāka* 2:60); hamzah pada *samā'i* (2:59) jangan hilang; "ragadaw"
dan "sujjadaw" (2:58) — waw yang berasimilasi dengan kata berikut.
**Yang harus dilakukan:** audit tiap kata 2:56–60 terhadap tabel SKB 1987
dan cetakan LPMQ 2019; tetapkan bentuk baku; putuskan perangkaian
antar-kata yang tidak konsisten; periksa asimilasi antar-kata; jangan
campur dengan sistem QAC/Quran.com (termasuk *wa-idh* vs *wa-idhi* QAC
untuk 2:58 vs 2:60).

### D-05 — Edisi terjemahan: Kemenag 2019 vs pra-2019 vs redaksi ketiga (Quran.com resource 33) — ketiganya terbukti beredar untuk rentang ini
Bacaan langsung Bimas (2019) berbeda dari Quran.com API resource 33 pada
**kelima** ayat (perbandingan lengkap di §3.7). Pola sistematis resource 33
(pembuka "Dan", "Kami ampuni/turunkan" vs "Kami mengampuni/menurunkan",
"bagi" vs "kepada") berlaku sebagai alat uji di sini — bila suatu redaksi
2:56–60 memakai pola itu, ia bukan 2019. Untuk bahasa Inggris, Saheeh
International (resource 20) diambil lengkap; ejaan nama ("Saheeh" vs
"Sahih") dan edisi/revisinya belum terverifikasi; kurung siku Saheeh pada
2:58 dan 2:60 hanya ada di Quran.com — periksa ke cetakan Saheeh apakah
itu bagian dari terjemahan atau tambahan Quran.com. **Yang harus
dilakukan:** verifikasi tiap ayat terhadap cetakan/PDF resmi Kemenag 2019;
verifikasi Saheeh International langsung ke quran.com/cetakan; tetapkan
ejaan dan edisi Saheeh International; jangan salin terjemahan dari
agregator; **jangan sebut Quran.com resource 33 sebagai "2019"**;
verifikasi nomor dan bunyi catatan kaki Kemenag 2019 no. 28 ke cetakan
2019 (sudah terverifikasi ke laman Bimas, lihat D-31).

### D-06 — Konvensi pencatatan akar: 49 akar (47 TERVALIDASI, 2 DRAF) + Allāh DRAF + Mūsā PN; halaman morfologi QAC berstatus sengketa
Hitungan token final: 91 token = 63 berkonten + 27 fungsi tanpa akar + 1
nama diri (*Mūsā*). Daftar akar §4.7: 49 akar berbeda, 52 lema; 47
TERVALIDASI, 2 DRAF (a-l-h, n-w-s/ʾ-n-s). Perhatian: *al-mann* (m-n-n?)
dan *as-salwá* (s-l-w?) — keduanya nama benda yang mungkin kata serapan
(Ibrani/asing) sehingga pemberian akar Arab bisa artifisial; jangan
tetapkan akar tanpa pemeriksaan kamus etimologis. *ẓ-l-m* muncul di 2:57
(2 token) dan 2:59 (2 token) — satu akar, jangan hitung ganda. *n-z-l*
muncul di 2:57 dan 2:59. *r-z-q* muncul di 2:57 dan 2:60. *'-k-l* muncul
di 2:57, 2:58, 2:60. *q-w-l* muncul di 2:58, 2:59, 2:60. *ḥaythu*
(2:58:8) dihitung fungsi tanpa akar mengikuti QAC (LOC adverb); bila tim
memutuskan akar ḥ-y-th, hitungan berubah menjadi 64 berkonten, 26 fungsi,
50 akar. **Yang harus dilakukan:** tetapkan konvensi akar (sama dengan
2:1–5); catat *Mūsā* sebagai nama diri tanpa akar dan *Allāh* sebagai DRAF
warisan; verifikasi tiap akar kandidat ke halaman morfologi QAC dan kamus
(*Lisān al-'Arab* dan sejenisnya) sebelum dinyatakan TERVALIDASI;
cantumkan dua pendapat untuk akar yang diperdebatkan bila ada; putuskan
status *m-n-n* dan *s-l-w* (akar vs kata serapan tanpa akar). **Sengketa
verifikasi morfologi (D-40):** agen anotasi melaporkan 20 lokus morfologi
QAC terbuka langsung (wordmorphology.jsp); agen validasi melaporkan
morphology.jsp mengembalikan halaman muka QAC, bukan analisis kata.
Sampai sengketa ini diputuskan manusia, label TERVALIDASI pada akar
membawa catatan ini.

### D-07 — Nomor jilid / juz / halaman tafsir belum terverifikasi
Seperti pada 2:1–5, 2:31–35, 2:36–40, 2:41–45, 2:46–50, dan 2:51–55,
ringkasan perbandingan tafsir (Hamka *Al-Azhar*, Quraish Shihab
*Al-Mishbah*, Kemenag *Al-Qur'an dan Tafsirnya*) boleh disusun sebagai
parafrase, tetapi nomor jilid/halaman persis untuk 2:56–60 belum
terverifikasi ke kitab fisik/edisi cetak yang dirujuk. Tanpa itu, kutipan
akademik dari prototipe tidak dapat dilacak. Semua nomor yang ada: Hamka
2:56 hlm. 194–195 (penanda halaman pemindaian archive.org, OCR) dan
Al-Mishbah 2:56 hlm. 219–220 (penomoran pemindaian rezaervani.com) — dari
dossier sebelumnya; Hamka 2:57–60 dibaca dari Tanwir.id tanpa nomor halaman
cetak; Kemenag tahlili dibaca dari reproduksi tafsiralquran.id/quranweb.id/
quranmazid.com, belum dari quran.kemenag.go.id langsung; Kemenag ringkas
dibaca dari litequran.net yang berlabel sumber quran.kemenag.go.id.
Selain itu Kemenag beredar dalam dua bentuk — tahlili (uraian panjang,
acuan utama) dan ringkas/wajiz (uraian pendek) — dan bila suatu poin hanya
ada di versi ringkas, hal itu harus dinyatakan. Catatan: laman Bimas sendiri
memuat muatan tafsir (*tafsirShort* dan *tafsir_tahlili*) untuk ayat-ayat
ini, tetapi isinya belum diekstrak pada giliran ini (lihat D-24) — jangan
jadikan itu pengganti pemeriksaan kitab cetak tanpa verifikasi edisi.
**Yang harus dilakukan:** untuk tiap ringkasan ayat 56–60, catat edisi
cetak, jilid/juz, dan halaman persis setelah memeriksa kitab fisik; bila
belum diperiksa, tampilkan label DRAF pada ringkasan itu; nyatakan tahlili
vs ringkas untuk tiap poin Kemenag; jangan isi kekosongan Hamka atau
Quraish Shihab dari tafsir lain bila kosong.

### D-08 — Klaim urutan turun dan asbabun nuzul QS 2:56–60 hanya dari sumber sekunder — dan tidak ditemukan riwayat asbab per-ayat yang terverifikasi
Klaim urutan turun yang sama seperti pada 2:1–5, 2:36–40, 2:41–45, 2:46–50,
dan 2:51–55 berlaku di sini: angka "revelation order 87" untuk Al-Baqarah
muncul di banyak daftar sekunder yang saling bersesuaian — semuanya
sekunder, dan angka itu berlaku per surah, bukan per ayat; klaim "surah
pertama yang diturunkan di Madinah" juga beredar tanpa rujukan spesifik.
Untuk asbabun nuzul, **tidak ditemukan riwayat asbab per-ayat yang
terverifikasi untuk 2:56–60 dalam pencarian giliran ini**. Yang wajib
dibedakan: 2:56–60 mengisahkan kebangkitan sesudah petir, manna-salwa,
perintah masuk negeri, dan dua belas mata air — itu **qiṣaṣ (kisah)**,
bukan sebab turunnya ayat; menyajikan kisah Musa–manna-salwa sebagai
"asbabun nuzul 2:56–60" adalah kesalahan kategori (lihat D-22).
**Yang harus dilakukan:** tampilkan klaim urutan turun / asbab hanya dengan
rujukan 'ulūm al-Qur'ān spesifik (mis. *al-Itqān*, *al-Burhān*, *Asbāb
al-Nuzūl* al-Wāḥidī dan *Lubāb al-Nuqūl* al-Suyūṭī, dengan pemeriksaan
sanad dan status riwayat); bila hanya ada sumber sekunder, labeli DRAF
atau jangan tampilkan. Jangan tempelkan asbab ayat lain ke 2:56–60; jangan
sajikan kisah manna-salwa atau dua belas mata air sebagai asbab.

### D-09 — Topik tafsir khusus perikop ini: kebangkitan sesudah mati (2:56), manna dan salwa (2:57), masuk negeri dan *ḥiṭṭah* (2:58), penggantian perkataan dan *rijz* (2:59), dua belas mata air (2:60) — jangan diputuskan oleh draf AI
Lima simpul pada perikop ini rawan disajikan secara keliru bila hanya
diterjemahkan harfiah atau bila satu pendapat disajikan sebagai "makna
ayat". (1) *Thumma ba'athnākum min ba'di mawtikum la'allakum tashkurūn*
(2:56) — mati yang mana (mati karena petir 2:55?); apakah kebangkitan ini
harfiah atau kiasan; mengapa penutupnya sama dengan 2:52? Lihat D-16.
(2) *Wa ẓallalnā 'alaykum al-ghamāma wa anzalnā 'alaykum al-manna wa
as-salwá* (2:57) — apa *al-mann* dan *as-salwá* (catatan kaki no. 28:
madu dan burung puyuh); mengapa rezeki ini diturunkan di padang; apa makna
*wa mā ẓalamūnā wa lākin kānū anfusahum yaẓlimūn*? Lihat D-17. (3)
*Wa-idh qulnā udkhulū hādhihi al-qaryata … wa qūlū ḥiṭṭatun naghfir
lakum khaṭāyākum* (2:58) — negeri mana (Baitulmaqdis menurut sisipan
terjemahan — dari mana identifikasi itu?); apa *ḥiṭṭah* (permohonan
ampun?); mengapa *sujjadan* (bersujud/membungkuk)? Lihat D-18. (4)
*Fabaddala alladhīna ẓalamū qawlan ghayra alladhī qīla lahum fa-anzalnā
'alayhim rijzan mina as-samā'* (2:59) — perkataan apa yang diganti dengan
apa (bandingkan 7:162); apa *rijz* (malapetaka/wabah/azab?); apa
*yafsuqūn*? Lihat D-19. (5) *Wa-idhi istasqá mūsá liqawmihī …
fanfajarat minhu ithnatā 'ashrata 'aynan* (2:60) — mengapa dua belas (dua
belas suku?); apa *mashrab* tiap suku; apa *ta'thaw fī al-arḍi
mufsidīn* (larangan berbuat kerusakan sesudah nikmat)? Lihat D-20.
**Yang harus dilakukan:** sajikan kelima simpul itu sebagai
pendapat-pendapat berlabel nama tafsirnya; pisahkan terjemahan harfiah
dari pembahasan tafsir; jangan tulis satu identifikasi sebagai "arti
kata"; jangan jadikan 2:58 dalil tunggal tentang *ḥiṭṭah* atau 2:60
dalil tunggal tentang dua belas suku tanpa rujukan dan label sebagai
topik lanjutan.

### D-10 — Qirā'āt selain Ḥafṣ belum diperiksa (seluruh lapisan DRAF)
Sama seperti pada 2:1–5, 2:31–35, 2:36–40, 2:41–45, 2:46–50, dan 2:51–55:
seluruh lapisan qirā'āt selain Ḥafṣ berstatus DRAF sampai ditelaah ke
sumber qirā'āt primer. Pencarian giliran ini tidak menghasilkan daftar
varian yang dapat diverifikasi ke sumber primer — yang ditemukan hanya teks
Ḥafṣ (Tanzil, Quran.com API, Bimas) dan terjemahan. Karena itu lab
**tidak** menyajikan tabel varian untuk 2:56–60 pada tahap ini (lihat §6).
Lokus wajib-periksa (bukan klaim varian): hamzah *ba'atha / anzalnā /
qulnā* (2:56–2:58); *mūsá* (madd, imālah?); *as-salwá* (alif maqṣūrah);
*hādhihi* (hā' — ṣilah?); *ḥiṭṭah* (2:58); *khaṭāyākum* (madd);
*as-samā'* (hamzah, madd, 2:59); *istasqá* (bentuk X, 2:60); hā' kināyah
*liqawmihī* (2:60) — ṣilah?; *bi'aṣāka* (2:60); *ithnatā 'ashrata*
(bilangan); *rizqillāh* (2:60, madd); *ta'thaw* (2:60); *mufsidīn* (2:60).
**Yang harus dilakukan:** periksa tiap lokus ke kitab qirā'āt primer
sebelum tabel apa pun diterbitkan; sampai saat itu, tampilkan label DRAF
pada seluruh lapisan qirā'āt.

### D-11 — Penomoran, basmalah, dan statistik prototipe: sebagian terverifikasi, sebagian belum terkunci
Basmalah bukan ayat bernomor di Al-Baqarah — bila prototipe menyalin pola
Al-Fatihah tanpa penyesuaian, pengguna akan salah mengira basmalah adalah
ayat 1 Al-Baqarah. Halaman Mushaf Madinah: **2:56–57 hlm. 8 dan 2:58–60
hlm. 9** menurut dua saksi sekunder yang sepakat (Quran.com API
`page_number` dan AlQuranCloud `page`) — tetapi status tetap DRAF sampai
diverifikasi ke Mushaf Madinah cetak. Ini kedua kalinya satu rentang 5 ayat
terbagi dua halaman (setelah 2:46–50: 7/8). Batas rukuk: **rukuk 7 berakhir
di 2:59 — TERKONFIRMASI** (Bimas 'ain kecil U+08D6 di akhir 2:59;
AlQuranCloud `ruku` = 7 untuk 2:56–59, 8 untuk 2:60 — lihat D-35). Rub':
**rub' ke-4 hizb 1 dibuka di 2:60** (penanda ۞ di awal 2:60 pada Tanzil;
Quran.com API `rub_el_hizb_number` = 4; AlQuranCloud `hizbQuarter` = 4) —
2:56–59 di rub' ke-3. Statistik: token QAC 91 = Quran.com 91 (selisih 0);
akar 49 (47 TERVALIDASI, 2 DRAF) + Mūsā PN (D-06, D-32/D-40); tema belum
dihitung — jangan tampilkan angka tema. Catatan metodologis: Quran.com API
menambahkan satu "kata" penanda akhir ayat per ayat (transliterasi kosong,
terjemahan "(56)" dst.) sehingga hitungan mentah 8/19/21/19/29 harus
dikurangi 1 per ayat sebelum dibandingkan dengan QAC/Tanzil. Klaim
"kemunculan pertama" (§4.8 akhir) mengikuti konkordansi QAC — DRAF bila
dipakai di prototipe. **Yang harus dilakukan:** nyatakan eksplisit status
basmalah; verifikasi halaman mushaf (8 untuk 2:56–57, 9 untuk 2:58–60),
batas rukuk 7 (berakhir 2:59) dan rub' ke-4 (dibuka 2:60) dari Mushaf
Madinah cetak sebelum menampilkan angka apa pun; hitung tema dari teks
final; pastikan tampilan prototipe menaruh 2:56–60 sebagai satu kisah
bersambung dengan penanda batas rukuk/rub' yang benar; catat konvensi
penghitungan kata Quran.com (kurangi penanda akhir ayat) agar tidak
terulang selisih +1 per ayat.

### D-12 — Makna kata kunci yang sarat tafsir jangan disajikan sebagai makna leksikal
Kata-kata *ba'atha* (2:56), *mawt* (2:56), *shakara* (2:56), *ẓallala /
al-ghamām* (2:57), *al-mann / as-salwá* (2:57), *ṭayyibāt* (2:57),
*ẓalama anfusahum* (2:57), *al-qaryah* (2:58), *raghad* (2:58), *sujjad*
(2:58), *ḥiṭṭah* (2:58), *ghafara / khaṭāyā* (2:58), *al-muḥsinīn*
(2:58), *baddala* (2:59), *rijz* (2:59), *fasaqa* (2:59), *istasqá*
(2:60), *'aṣā / al-ḥajar* (2:60), *infajarat* (2:60), *mashrab* (2:60),
*rizq* (2:60), *ta'thaw / mufsidīn* (2:60) memiliki cakupan makna yang
diperselisihkan antar-tafsir. Contoh: apakah *ba'atha* berarti
"membangkitkan" (dari mati) atau "mengutus/membangunkan" (lihat D-16)?
Apakah *al-mann* berarti madu, embun manis, atau rezeki yang tidak
diusahakan (lihat D-17 dan catatan kaki no. 28)? Apakah *al-qaryah*
berarti Baitulmaqdis, Ariha, atau negeri yang tidak ditentukan namanya
(lihat D-18)? Apakah *ḥiṭṭah* berarti "bebaskanlah kami", "ampunilah
kami", atau "gugurkanlah dosa kami" (lihat D-18)? Apakah *rijz* berarti
malapetaka, wabah, atau azab (lihat D-19)? Apakah *mashrab* berarti
tempat minum fisik atau jatah air tiap suku (lihat D-20)? Bila prototipe
menuliskan satu identifikasi tafsir sebagai "makna kata", ia menyamarkan
pendapat sebagai definisi. Hal yang sama berlaku untuk *thumma* pada 2:56
(penyambung kisah — "kemudian", bukan awal peristiwa baru) dan *wa-idh*
pada 2:58 dan 2:60 (klausa waktu yang merujuk pada pengingatan nikmat —
"dan (ingatlah) ketika…", bukan peristiwa yang berdiri sendiri).
**Yang harus dilakukan:** pisahkan makna leksikal (kamus) dari identifikasi
tafsir; identifikasi tafsir selalu berlabel nama tafsirnya; frasa *thumma
ba'athnākum min ba'di mawtikum* (2:56), *wa ẓallalnā 'alaykum al-ghamāma
wa anzalnā 'alaykum al-manna wa as-salwá* (2:57), *udkhulū hādhihi
al-qaryata … wa qūlū ḥiṭṭatun* (2:58), *fabaddala alladhīna ẓalamū
qawlan* (2:59), dan *istasqá mūsá liqawmihī … fanfajarat minhu ithnatā
'ashrata 'aynan* (2:60) dibahas sebagai topik tafsir, bukan diterjemahkan
dengan tambahan tafsir di dalam teks terjemahan.

### D-13 — Glosarium Indonesia belum diputuskan (manna/salwa, malapetaka, Baitulmaqdis, suku, memancarlah)
Sumber-sumber yang ditemukan memakai ejaan dan pilihan kata berbeda untuk
kata yang sama: "manna dan salwa" (2019, resource 33) vs "manna dan salwa"
dengan catatan kaki "sejenis madu … sejenis burung puyuh" (2019, no. 28);
"malapetaka" (2019, resource 33) vs "azab/petir/wabah" dalam tafsir (lihat
D-19); "(Baitulmaqdis)" (2019, resource 33) — sisipan yang sama, tetapi
statusnya sebagai identifikasi tafsir harus dinyatakan (lihat D-18); "suku"
(2019, resource 33) vs "kaum/kelompok" dalam terjemahan lain untuk *unās*
(2:60); "memancarlah" (2019) vs "memacarlah" (resource 33 — salah ketik,
lihat D-36); "Makan dan minumlah rezeki (yang diberikan) Allah" (2019) vs
"Makan dan minumlah dari rezeki (yang diberikan) Allah" (resource 33);
"janganlah melakukan kejahatan" (2019) vs "janganlah kamu melakukan
kejahatan" (resource 33); "Kami mengampuni" (2019) vs "Kami ampuni"
(resource 33); "setelah kematianmu" (2019) vs "setelah kamu mati"
(resource 33); "orang-orang yang zalim" (2019, 2:59) vs "orang-orang yang
zalim itu" (2019, 2:59 — dengan penunjuk "itu"). Tanpa glosarium yang
diputuskan (mengikuti Kemenag 2019 dan KBBI), prototipe akan tidak konsisten
antara kartu ayat, keping kata, ringkasan tafsir, dan peta konsep. Istilah
warisan tetap berlaku: salat (bukan shalat), gaib (bukan ghaib), infak,
takwa; "orang-orang yang kufur" vs "orang-orang kafir" (jangan tukar tanpa
keputusan). Tambahan perikop ini (lihat D-23): *al-mann*/manna,
*as-salwá*/salwa, *rijz*/malapetaka, *al-qaryah*/negeri, *ḥiṭṭah*,
*mashrab*/tempat minum, *unās*/suku. **Yang harus dilakukan:** putuskan
glosarium mengikuti Kemenag 2019 dan KBBI; catat pilihan "memancarlah"
(bukan "memacarlah"), "malapetaka" (bukan "azab" sebagai terjemahan *rijz*
tanpa label), dan "suku" untuk *unās* 2:60; pisahkan sisipan tafsir
"(Baitulmaqdis)", "(curahan)", "(batu itu)" dari teks terjemahan harfiah
dalam tampilan.

### D-14 — Pemenggalan waqf yang memengaruhi makna
Tanda waqf pada rentang ini (Tanzil): 2:57 ۖ ×2 (sesudah *as-salwá*,
sesudah *razaqnākum*); 2:58 ۚ ×1 (sesudah *khaṭāyākum*); 2:60 ۖ ×3
(sesudah *al-ḥajar*, sesudah *'aynan*, sesudah *mashrabahum*). Posisi
Bimas sama persis, hanya codepoint berbeda (D-27). Pemenggalan yang
memengaruhi makna: (a) waqf sesudah *as-salwá* (2:57) memisahkan pemberian
manna-salwa dari perintah *makanlah* — tanpa waqf, perintah itu sambungan
langsung dari pemberian; (b) waqf sesudah *razaqnākum* (2:57) memisahkan
perintah makan dari penegasan *mereka tidak menzalimi Kami* — tanpa waqf,
kalimat itu satu kesatuan penjelasan; (c) waqf sesudah *khaṭāyākum* (2:58)
memisahkan janji ampunan (*naghfir lakum khaṭāyākum*) dari janji tambahan
(*wa sanazīdu al-muḥsinīn*) — tanpa waqf, keduanya satu janji bersambung;
(d) tiga waqf 2:60 memisahkan pukulan batu → pancaran mata air →
pengetahuan tempat minum → perintah makan-minum — tanpa waqf, keempatnya
satu rangkaian sebab-akibat yang padat. QAC melabel *wa* pada 2:60:1
(*wa-idhi*) sebagai isti'nāfiyyah (REM), yang menguatkan pembacaan 2:60
sebagai awal segmen baru (rub' ke-4, rukuk 8) — lihat D-15 dan D-35.
**Yang harus dilakukan:** untuk tiap waqf, catat pemenggalan yang
dihasilkannya dan apakah ia mengubah pembacaan perintah/janji; rujuk kitab
waqf (mis. *Manār al-Hudá* atau *al-Muqaddimah al-Jazariyyah* bab waqf)
bila keterangan dicantumkan; jangan jadikan posisi waqf Bimas (U+06D7)
sebagai posisi Tanzil tanpa pemeriksaan — di sini keduanya sepakat, tetapi
itu harus dinyatakan sebagai hasil pemeriksaan, bukan asumsi.

### D-15 — I'rāb penentu makna belum diperiksa ke kitab i'rāb
Konstruksi yang menentukan makna pada rentang ini (bentuk/pola menurut
halaman word-by-word QAC — sudah terverifikasi; i'rāb rinci belum): (a)
*thumma ba'athnākum min ba'di mawtikum* (2:56) — *thumma* 'aṭf pada apa
(kalimat sebelumnya 2:55?); *min ba'di mawtikum* muta'alliq *ba'atha*;
(b) *wa-idh* (2:58) vs *wa-idhi* (2:60) — QAC melabel *wa* 2:58:1 sebagai
'āṭifah (CONJ) tetapi *wa* 2:60:1 sebagai isti'nāfiyyah (REM); keduanya
berbentuk *wa-idh* — apakah perbedaan label ini disengaja (2:60 pembuka
rub'/rukuk baru) atau inkonsistensi anotasi QAC? Muta'alliq *idh* pada
keduanya (muta'alliq *udhkur* yang maḥdhūf?); (c) *wa mā ẓalamūnā wa
lākin kānū anfusahum yaẓlimūn* (2:57) — QAC: *wamā* REM+NEG (*waw*
isti'nāfiyyah + *mā* nāfiyah), *walākin* REM+AMD; *anfusahum* maf'ūl
muqaddam atas *yaẓlimūn*?; (d) *ḥiṭṭatun* (2:58) — QAC: ism marfū';
marfū' sebagai apa (khabar mubtada' maḥdhūf? *mas'alatunā ḥiṭṭah*?);
(e) *naghfir* (2:58) — QAC: fi'il muḍāri' majzūm; majzūm sebagai jawab
amr (*qūlū*)?; (f) *fabaddala alladhīna ẓalamū qawlan ghayra alladhī qīla
lahum* (2:59) — *qawlan* maf'ūl bih *baddala*?; *ghayra* ṣifah atas
*qawlan* atau ḥāl?; *qīla* mabnī majhūl; (g) *fa-anzalnā* (2:59) — QAC:
*fā'* sababiyyah (CAUS); (h) *istasqá mūsá liqawmihī* (2:60) — bentuk X
*istasqá*, maf'ūlnya apa (*al-mā'* maḥdhūf?); (i) *ithnatā 'ashrata
'aynan* (2:60) — QAC: *ithnatā* ism marfū' (dual), *'ashrata* ism
majrūr, *'aynan* ism manṣūb — *'aynan* tamyīz atas bilangan; (j) *qad
'alima kullu unāsin mashrabahum* (2:60) — *qad* ḥarf taḥqīq (CERT),
*kullu* marfū'; (k) *wa lā ta'thaw fī al-arḍi mufsidīn* (2:60) — QAC:
*ta'thaw* muḍāri' majzūm (nahy), *mufsidīn* ism manṣūb bentuk IV — ḥāl
atas fā'il *ta'thaw*? **Yang harus dilakukan:** periksa tiap konstruksi
ke kitab i'rāb (*I'rāb al-Qur'ān* karya al-Da'ās, *al-Jadwal fī I'rāb
al-Qur'ān* karya Ṣāfī, atau *I'rāb al-Qur'ān al-Karīm* karya Muḥyī
al-Dīn Darwīsy) sebelum tampil sebagai penjelasan; bila ada khilaf
(terutama (b) dan (d)), catat khilafnya dengan rujukan; jangan jadikan
label QAC (REM/CONJ/CAUS) sebagai putusan i'rāb final tanpa rujukan kitab.
Tambahan: *hādhihi* (2:58:4) dibaca sebagai naʿt/badal bagi *al-qaryata*;
pembacaan alternatif sebagai mafʿūl tersendiri tidak mengubah hitungan
token. Iʿrab *ʿashrata* sebagai bagian bilangan gabungan agar dikonfirmasi
ke dependency graph QAC (*treebank.jsp* 2:60) oleh reviewer iʿrab.

### D-16 — Kebangkitan sesudah mati dan syukur (2:56): penutup identik dengan 2:52
*Thumma ba'athnākum min ba'di mawtikum la'allakum tashkurūn* — penutup
*la'allakum tashkurūn* **identik byte-per-byte** dengan penutup 2:52
(terverifikasi dari berkas Tanzil). Ayat ini menutup kisah petir 2:55
(kebangkitan sesudah mati karena petir) dan dibuka *thumma* tanpa *wa-idh*
— satu-satunya ayat di 2:51–60 yang tidak dibuka *wa-idh*. Terjemahan
2019 "setelah kematianmu" vs resource 33 "setelah kamu mati" (lihat D-05).
Simpul tafsir: mati yang mana (mati karena petir 2:55?); apakah kebangkitan
ini harfiah; mengapa penutupnya sama dengan 2:52 (pengampunan sesudah anak
sapi) — apakah keduanya satu pola "pelanggaran → pengampunan/kebangkitan →
syukur"? Lihat D-09. **Yang harus dilakukan:** tampilkan 2:56 sebagai
penutup kisah 2:55, bukan awal kisah baru; tampilkan paralelisme penutup
dengan 2:52 secara eksplisit; jangan satukan 2:52 dan 2:56 menjadi satu
ayat; sajikan simpul tafsir sebagai pendapat berlabel.

### D-17 — Manna dan salwa (2:57): catatan kaki no. 28 dan status kata serapan
*Wa ẓallalnā 'alaykum al-ghamāma wa anzalnā 'alaykum al-manna wa as-salwá*
— catatan kaki Kemenag 2019 no. 28 (terverifikasi dari JSON laman Bimas):
"Manna ialah sejenis madu, sedangkan salwa ialah sejenis burung puyuh."
Status kata: *al-mann* dan *as-salwá* diduga kata serapan (Ibrani/asing)
— pemberian akar m-n-n dan s-l-w masih **ragu** (lihat D-06). Terjemahan
2019 vs resource 33 berbeda pada pembuka ("Kami" vs "Dan Kami") dan koma
(lihat D-05). Simpul tafsir: apa *al-mann* (madu? embun manis? rezeki
tanpa usaha?); apa *as-salwá* (burung puyuh? burung apa?); mengapa awan
sebagai naungan; apa makna *wa mā ẓalamūnā wa lākin kānū anfusahum
yaẓlimūn* (penegasan bahwa kezaliman kembali pada diri sendiri). Paralel
7:160 memuat hampir seluruh ayat ini (lihat D-21). **Yang harus
dilakukan:** verifikasi catatan kaki no. 28 ke cetakan 2019 (sudah
terverifikasi ke laman Bimas); putuskan status akar *m-n-n* dan *s-l-w*
(lihat D-06); sajikan simpul tafsir sebagai pendapat berlabel; tampilkan
paralel 7:160 berdampingan dengan perbedaan yang ditandai.

### D-18 — Masuk negeri dan *ḥiṭṭah* (2:58): identifikasi negeri dan makna *ḥiṭṭah*
*Wa-idh qulnā udkhulū hādhihi al-qaryata fa-kulū minhā ḥaythu shi'tum
raghadan wa-udkhulū al-bāba sujjadan wa qūlū ḥiṭṭatun naghfir lakum
khaṭāyākum* — sisipan terjemahan 2019 "(Baitulmaqdis)" adalah identifikasi
tafsir, bukan terjemahan harfiah; dari mana identifikasi itu (tafsir mana?)
belum diverifikasi. Simpul tafsir: negeri mana (*al-qaryah* —
Baitulmaqdis? Ariha? tidak ditentukan?); apa *ḥiṭṭah* ("bebaskanlah kami"?
"ampunilah kami"? "gugurkanlah dosa kami"? — QAC: ism marfū', lihat D-15);
apa *sujjadan* (bersujud? membungkuk? — terjemahan 2019: "sambil
membungkuk", Saheeh: "bowing humbly"); apa *raghadan* (nikmat berlimpah?);
apa hubungan janji ampunan dengan janji tambahan (*wa sanazīdu
al-muḥsinīn*). Paralel 7:161 memakai urutan berbeda dan *uskunū* bukan
*udkhulū* (lihat D-21). Terjemahan 2019 vs resource 33 berbeda besar pada
ayat ini (lihat D-05). **Yang harus dilakukan:** verifikasi identifikasi
"(Baitulmaqdis)" ke tafsir yang dirujuk dan nyatakan sumbernya; sajikan
simpul tafsir sebagai pendapat berlabel; tampilkan paralel 7:161
berdampingan dengan perbedaan yang ditandai; jangan tampilkan
"(Baitulmaqdis)" sebagai bagian teks Arab.

### D-19 — Penggantian perkataan dan *rijz* (2:59): perkataan apa, azab apa
*Fabaddala alladhīna ẓalamū qawlan ghayra alladhī qīla lahum fa-anzalnā
'alā alladhīna ẓalamū rijzan mina as-samā' bimā kānū yafsuqūn* —
*alladhīna ẓalamū* muncul 2× dalam satu ayat. Simpul tafsir: perkataan
apa yang diganti dengan apa (tafsir menyebut *ḥiṭṭah* diganti *ḥinṭah* /
*ḥabbah fī sha'rah* — dari riwayat, bukan dari ayat ini; bandingkan 7:162
yang memakai *fa-arsalnā* dan *bimā kānū yaẓlimūn*); apa *rijz*
(malapetaka? wabah? azab? — terjemahan 2019: "malapetaka", Saheeh:
"punishment [i.e., plague]"); apa *yafsuqūn* (fasik sebagai sebab azab).
Terjemahan 2019 vs resource 33 berbeda pada "Kami menurunkan" vs "Kami
turunkan" dan "selalu" vs "(selalu)" (lihat D-05). Ayat ini menutup rukuk
7 ('ain kecil U+08D6 — lihat D-35). **Yang harus dilakukan:** sajikan
simpul tafsir sebagai pendapat berlabel dengan rujukan riwayat yang
diperiksa sanadnya; tampilkan paralel 7:162 berdampingan dengan perbedaan
yang ditandai; jangan jadikan satu riwayat tentang *ḥinṭah* sebagai "arti
ayat" tanpa label; nyatakan status ayat ini sebagai penutup rukuk 7.
Bentuk taun dan angka 70 ribu mati (Jalalain via surahquran.com) bukan isi
ketiga tafsir yang dibaca — jangan disajikan sebagai isi Hamka, Al-Mishbah,
atau Kemenag.

### D-20 — Dua belas mata air (2:60): bilangan, suku, dan larangan kerusakan
*Wa-idhi istasqá mūsá liqawmihī fa-qulnā iḍrib bi'aṣāka al-ḥajara
fa-infajarat minhu ithnatā 'ashrata 'aynan qad 'alima kullu unāsin
mashrabahum kulū wa-ishrabū min rizqillāhi wa lā ta'thaw fī al-arḍi
mufsidīn* — ayat terpanjang di rentang ini (28 token) dan satu-satunya ayat
di rentang ini yang memuat *Mūsā* dan lafaz *Allāh*. Simpul tafsir: mengapa
dua belas (dua belas suku Bani Israil? — *unās* di sini diterjemahkan 2019
sebagai "suku", Saheeh "[i.e., tribe]"); apa *mashrab* tiap suku (tempat
minum fisik? jatah air?); apa *infajarat* vs *inbajasat* (7:160 memakai
*fanbajasat* — lihat D-21); apa *ta'thaw fī al-arḍi mufsidīn* (larangan
berbuat kerusakan sesudah nikmat air — penutup yang mengikat perintah
makan-minum). Terjemahan 2019 vs resource 33 berbeda besar, termasuk salah
ketik "memacarlah" pada resource 33 (lihat D-05, D-36). Ayat ini membuka
rub' ke-4 hizb 1 dan rukuk 8 (lihat D-11, D-35). **Yang harus dilakukan:**
sajikan simpul tafsir sebagai pendapat berlabel; tampilkan paralel 7:160
berdampingan (*fanbajasat* vs *fanfajarat*, *ithnatay* vs *ithnatā*);
nyatakan status ayat ini sebagai pembuka rub' dan rukuk baru; verifikasi
bilangan dua belas dan pembagian suku ke tafsir yang dirujuk. Rincian batu
(empat sisi × tiga mata air, ukuran sebesar kepala manusia/sapi, batu
dibawa-bawa 40 tahun) adalah catatan para mufasir dalam literatur sekunder,
bukan isi ketiga tafsir yang dibaca — jangan jadikan fakta korpus.

### D-21 — Paralelisme lintas-surah 7:160–162 — SUDAH DIPERIKSA, tafsir wajib menulis ketiganya terpisah
Diperiksa kata-per-kata dari berkas Tanzil asli pada giliran ini (lihat
§3.6): (a) 7:160 memuat *qad 'alima kullu unāsin mashrabahum* yang
**identik** dengan 2:60, dan hampir seluruh 2:57 dengan perbedaan:
*'alayhim* (7:160) vs *'alaykum* (2:57); *fanbajasat* (7:160) vs
*fanfajarat* (2:60); *ithnatay 'ashrata asbāṭan umaman* (7:160) vs
*ithnatā 'ashrata 'aynan* (2:60); *wa-anzalnā 'alayhim al-manna wa
as-salwá* identik kecuali pronomina; *wa mā ẓalamūnā wa lākin kānū
anfusahum yaẓlimūn* identik. (b) 7:161 paralel 2:58 dengan perbedaan:
*uskunū* (7:161) vs *udkhulū* (2:58); urutan *wa qūlū ḥiṭṭatun
wa-udkhulū al-bāba sujjadan* (7:161) vs *wa-udkhulū al-bāba sujjadan wa
qūlū ḥiṭṭatun* (2:58); 7:161 tanpa *raghadan* dan tanpa *fa-kulū*
terpisah (memakai *wa kulū*); *khaṭī'ātikum* (7:161) vs *khaṭāyākum*
(2:58); *sanazīdu* (7:161) vs *wa sanazīdu* (2:58). (c) 7:162 paralel
2:59 dengan perbedaan: *minhum* tambahan (7:162); *fa-arsalnā 'alayhim*
(7:162) vs *fa-anzalnā 'alā alladhīna ẓalamū* (2:59); *bimā kānū
yaẓlimūn* (7:162) vs *bimā kānū yafsuqūn* (2:59). **Yang harus
dilakukan:** tafsir perikop ini wajib merujuk 7:160–162 dan menulis
perbedaan di atas secara eksplisit; jangan samakan *fanbajasat* dengan
*fanfajarat*, *uskunū* dengan *udkhulū*, atau *yafsuqūn* dengan
*yaẓlimūn*; jangan jadikan 7:160–162 sebagai "tafsir" 2:57–2:60 tanpa
label perbandingan antar-surah.

### D-22 — Qiṣaṣ Musa bukan asbabun nuzul
Sama seperti D-22 dossier 2:51–55: 2:56–60 mengisahkan kebangkitan,
manna-salwa, perintah masuk negeri, dan dua belas mata air — itu **qiṣaṣ
(kisah)**, bukan sebab turunnya ayat. Menyajikan kisah Musa–manna-salwa
atau kisah dua belas mata air sebagai "asbabun nuzul 2:56–60" adalah
kesalahan kategori. Paralel 7:160–162 adalah perbandingan antar-surah,
bukan asbab. **Yang harus dilakukan:** jangan tampilkan label "asbabun
nuzul" untuk perikop ini kecuali ada riwayat asbab per-ayat yang
terverifikasi ke kitab asbab primer (lihat D-08); tampilkan perikop ini
sebagai kisah (qiṣaṣ) dalam struktur surah.

### D-23 — Glosarium perikop ini
Istilah yang memerlukan keputusan glosarium (mengikuti Kemenag 2019 dan
KBBI): *al-mann*/manna (dengan catatan kaki no. 28: sejenis madu),
*as-salwá*/salwa (sejenis burung puyuh), *al-ghamām*/awan,
*ṭayyibāt*/(makanan) yang baik-baik, *al-qaryah*/negeri (dengan sisipan
"(Baitulmaqdis)" sebagai identifikasi tafsir), *raghad*/dengan nikmat,
*sujjad*/sambil membungkuk, *ḥiṭṭah*/"Bebaskanlah kami (dari dosa-dosa
kami)", *khaṭāyā*/kesalahan-kesalahan, *al-muḥsinīn*/orang-orang yang
berbuat kebaikan, *rijz*/malapetaka, *yafsuqūn*/berbuat fasik,
*istasqá*/memohon (curahan) air, *'aṣā*/tongkat, *al-ḥajar*/batu,
*infajarat*/memancarlah, *'ayn*/mata air, *unās*/suku,
*mashrab*/tempat minum, *rizq*/rezeki, *ta'thaw/mufsidīn*/melakukan
kejahatan dengan berbuat kerusakan. Pilihan yang belum diputuskan:
"malapetaka" vs "azab" untuk *rijz*; "suku" vs "kaum" untuk *unās* 2:60;
"membungkuk" vs "bersujud" untuk *sujjad* 2:58. **Yang harus dilakukan:**
putuskan tiap istilah mengikuti Kemenag 2019 dan KBBI; catat pilihan
"memancarlah" (bukan "memacarlah"), "malapetaka" (bukan "azab" sebagai
terjemahan *rijz* tanpa label), dan "suku" untuk *unās* 2:60; pakai satu
bentuk di kartu ayat, keping kata, ringkasan tafsir, dan peta konsep.

### D-24 — Muatan tafsir di laman Bimas belum diekstrak (tafsirShort dan tafsir_tahlili)
Laman Bimas yang diunduh giliran ini memuat, untuk tiap ayat 2:56–60,
medan `tafsirShort` dan `tafsir_tahlili` di dalam muatan JSON-nya (tafsir
tahlili sebagai referensi malas `$...`, belum diurai). Isi tafsir itu belum
dibaca pada giliran ini — bukan tugas validasi — tetapi keberadaannya
adalah temuan yang relevan bagi subagen tafsir: ada sumber tafsir Kemenag
yang dapat diakses langsung dari laman yang sama dengan terjemahannya.
Status edisi tafsir daring itu (apakah sama dengan cetakan *Al-Qur'an dan
Tafsirnya*?) belum diverifikasi. **Yang harus dilakukan:** subagen tafsir
mengekstrak `tafsirShort` dan `tafsir_tahlili` untuk 2:56–60 dari laman
Bimas dan memverifikasi edisinya terhadap cetakan sebelum menggunakannya
sebagai ringkasan; jangan salin nomor halaman dari muatan daring tanpa
pemeriksaan kitab fisik (lihat D-07).

### D-25 — Nama diri dan lafaz al-jalālah: Mūsā 1× dan Allāh 1×, keduanya hanya di 2:60
*Mūsā* muncul 1× di rentang ini (2:60:3) — pertama kalinya sejak 2:55,
absen di 2:56–59. Lafaz *Allāh* muncul 1× (2:60:23, *min rizqillāh*) —
pertama kalinya sejak 2:55, absen di 2:56–59. Akar a-l-h tetap **DRAF
warisan** (diperdebatkan); *Mūsā* nama diri tanpa akar. QAC melabel
keduanya PN (proper noun) — *l-lahi* "لفظ الجلالة مجرور" (2:60:23).
**Yang harus dilakukan:** catat *Mūsā* sebagai nama diri tanpa akar dan
*Allāh* sebagai DRAF warisan; jangan beri akar buatan; pastikan tampilan
prototipe tidak mengosongkan kolom akar untuk keduanya tanpa penjelasan.

### D-26 — Quran.com menambah tatweel pada teks Utsmani (2:56–58); jangan salin
Quran.com API `text_uthmani` **tidak identik byte-per-byte** dengan berkas
Tanzil pada 2:56 (tatweel 1), 2:57 (tatweel 3), dan 2:58 (tatweel 3) —
Quran.com menyisipkan tatweel (U+0640) pada kata-kata seperti
*ba'athnākum, ṭayyibāti, wa lākin, hādhihi, khaṭāyākum*; Tanzil 0 tatweel
pada ketiganya. 2:59 dan 2:60 identik (tatweel 0 di kedua sumber). Temuan
ini mengulang pola yang sudah dicatat dossier 2:36–40 (Quran.com menambah
tatweel) — dan kini terbukti lagi untuk rentang ini. **Yang harus
dilakukan:** jangan salin teks Arab dari Quran.com API ke kolom Arab
prototipe; kolom Arab hanya dari berkas Tanzil asli; bila Quran.com dipakai
sebagai saksi, catat bahwa teksnya memakai tatweel tambahan.

### D-27 — Posisi waqf Tanzil vs Bimas sepakat 100% pada rentang ini (hanya codepoint berbeda)
Inventarisasi giliran ini: 2:57 ۖ ×2, 2:58 ۚ ×1, 2:60 ۖ ×3 — posisi yang
sama persis di Tanzil dan Bimas; 2:56 dan 2:59 sepakat tanpa tanda waqf.
Yang berbeda hanya codepoint-nya: Tanzil memakai ۖ (U+06D6) ×5 dan ۚ
(U+06DA) ×1, Bimas memakai ۗ (U+06D7) ×6 untuk semua posisi. Ini pertama
kalinya sejak 2:41–45 tidak ada selisih posisi waqf antar-mushaf
(bandingkan 2:54 pada dossier 2:51–55: Tanzil 1 tanda vs Bimas 3 tanda).
Perhatian: Bimas 2:60 menempelkan satu waqf pada *al-ḥajar* tanpa spasi
("الْحَجَرَۗ"), sehingga hitungan pisah-spasi Bimas 31 vs Tanzil 32 —
bukan perbedaan kata. **Yang harus dilakukan:** catat kesepakatan posisi
ini sebagai hasil pemeriksaan (menarik karena berbeda dengan 2:54);
putuskan codepoint tampilan (lihat D-03); jangan jadikan kesepakatan posisi
ini sebagai pola umum — rentang lain terbukti berbeda.

### D-28 — Codepoint Bimas baru: maddah U+06E4 (2:59) dan ṣilah U+0656 (2:60)
Dua codepoint Bimas yang belum dicatat di dossier sebelumnya: (a) Bimas
menulis *as-samā'* (2:59) dengan maddah kecil **U+06E4** (ۤ) di atas alif,
sedangkan Tanzil memakai maddah **U+0653** (ٓ) — codepoint maddah yang
berbeda untuk tanda yang sama; (b) Bimas menulis *liqawmihī* (2:60) dengan
**U+0656** (ٖ, subscript alef) pada hā', sedangkan Tanzil memakai yā'
kecil **U+06E6** (ۦ) — menguatkan pola yang sudah dicatat (Bimas memakai
U+0656/U+0657 untuk ṣilah, Tanzil U+06E6/U+06E5), kini dengan instans baru
di 2:60. Perhatian: Bimas 2:57 memakai maddah U+0653 (*kānū*), jadi Bimas
memakai **kedua** codepoint maddah (U+0653 dan U+06E4) di dalam satu surah
— jangan diasumsikan satu codepoint per mushaf. **Yang harus dilakukan:**
tambahkan U+06E4 ke pemetaan codepoint Bimas vs Tanzil; periksa apakah
U+06E4 muncul juga di ayat lain (mis. *as-samāwāt* 2:29, 2:33) pada
pemeriksaan lintas-dossier berikutnya; jangan normalisasi codepoint
maddah/ṣilah diam-diam saat menyalin teks Bimas.

### D-29 — Saksi pra-2019 untuk 2:56–60: satu saksi sudah dikumpulkan (AlQuran Cloud `id.indonesian`), saksi kedua masih terbuka
**Koreksi atas klaim awal validasi:** berkas teks (§3.7) ternyata SUDAH
mengumpulkan dan membandingkan saksi pra-2019 — AlQuran Cloud
`id.indonesian`, diambil langsung 2026-11-30 — dan mencatat perbedaannya
terhadap 2019 pada kelima ayat (mis. "bangkitkan" → "membangkitkan",
"menganiaya" → "menzalimi", "bersujud" → "membungkuk", "berkeliaran" →
"melakukan kejahatan", tanpa objek *rijz* → "malapetaka"). Yang masih
terbuka: verifikasi terhadap saksi pra-2019 kedua (alquranalhadi.com atau
cetakan Depag lama) dan terhadap cetakan — karena `id.indonesian`
AlQuranCloud sendiri belum dipastikan identik dengan cetakan Depag lama.
Resource 33 tetap bukan saksi pra-2019 — ia redaksi ketiga (D-05).
**Yang harus dilakukan:** kumpulkan saksi pra-2019 kedua untuk 2:56–60,
bandingkan kata-per-kata dengan 2019 dan dengan `id.indonesian`; jangan
jadikan resource 33 sebagai pengganti saksi pra-2019.

### D-30 — abdihq.my.id / kamusbahasa.id untuk rentang ini belum terverifikasi (403)
Upaya membuka abdihq.my.id untuk 2:56 pada giliran ini menghasilkan
**403** (diblokir) — tidak dapat diverifikasi apakah abdihq menampilkan
redaksi resource 33 untuk 2:56–60 seperti yang terbukti untuk 2:51–55.
kamusbahasa.id tidak dibuka pada giliran ini. Karena itu tidak ada klaim
baru tentang kedua situs itu untuk rentang ini; klaim lama (keduanya
memakai resource 33) tetap berlaku untuk rentang yang sudah diperiksa,
bukan untuk rentang ini. **Yang harus dilakukan:** coba lagi abdihq.my.id
dan kamusbahasa.id untuk 2:56–60 pada sesi terpisah (mungkin lewat
peramban, bukan curl); bila berhasil, bandingkan kata-per-kata dengan
resource 33 dan 2019; bila tetap diblokir, catat sebagai tidak
terverifikasi — jangan jadikan keduanya saksi 2019.

### D-31 — Catatan kaki Kemenag 2019 no. 28 terverifikasi ke laman Bimas; status cetak tetap DRAF
Catatan kaki no. 28 (2:57: "Manna ialah sejenis madu, sedangkan salwa
ialah sejenis burung puyuh.") **terverifikasi dari JSON laman Bimas
sendiri** (bukan hanya dari cermin) — nomor dan bunyi cocok dengan penanda
pada ayat 2:57 di laman. Penomoran melanjutkan no. 25–27 pada 2:51–55
dengan benar. Tidak ada catatan kaki pada 2:56, 2:58, 2:59, 2:60. Yang
belum terverifikasi: bunyi dan nomor catatan kaki terhadap **cetakan**
LPMQ 2019 (label edisi tidak tampak di laman). **Yang harus dilakukan:**
verifikasi no. 28 ke cetakan/PDF resmi Kemenag 2019; catat catatan kaki
sebagai tafsir, bukan terjemahan (lihat D-66); jangan jadikan penomoran
catatan Depag lama sebagai penomoran 2019 (peringatan dari dossier
2:51–55 tentang qurai.rhadzor.id).

### D-32 — Halaman morfologi QAC per kata belum terverifikasi (lihat D-40)
Halaman word-by-word QAC untuk 2:56, 2:58, dan 2:60 **terbuka tanpa 429**
pada sesi ini (2:57 dan 2:59 tercakup dalam halaman yang sama) — bentuk
kata, wazan, dan label sintaksis (CONJ/V/P/N/REL/dll.) sudah terverifikasi.
Tetapi verifikasi halaman morfologi per kata berstatus sengketa antar-agen
(D-40): agen validasi melaporkan `morphology.jsp?location=(2:56:2)`
mengembalikan halaman muka QAC, bukan analisis kata. **Yang harus
dilakukan:** verifikasi tiap akar kandidat lewat tautan kata pada halaman
word-by-word QAC (klik kata → halaman morfologi), satu per satu dengan jeda
(jangan paralel 5 sekaligus — pelajaran dari 429 pada dossier 2:36–40);
bila halaman morfologi tetap tidak terbuka, catat sebagai tidak
terverifikasi dan jangan nyatakan akar apa pun TERVALIDASI dari word-by-word
saja (word-by-word memastikan bentuk/wazan, bukan akar leksikal).

### D-33 — Bayna.co belum terverifikasi
Upaya membuka Bayna.co untuk 2:56 (`bayna.co/2/56`) menghasilkan **404**
(pola URL itu salah); pola URL Bayna yang benar tidak diketahui pada
giliran ini. Lewat fetch teks, Bayna.co hanya menampilkan beranda umpan
komunitas (aplikasi JS). Tidak ada hitungan token Bayna untuk 2:56–60.
Status sama dengan dossier 2:26–30 s.d. 2:51–55 (Bayna belum terverifikasi
di semua rentang itu). **Yang harus dilakukan:** cari pola URL Bayna yang
benar (mis. lewat pencarian web atau tautan dari situs Bayna sendiri),
lalu silang-cek hitungan token 2:56–60 (QAC 91 = Quran.com 91); bila Bayna
tidak dapat dibuka, catat sebagai tidak terverifikasi — jangan jadikan
ketiadaan Bayna sebagai selisih.

### D-34 — Batas perikop: 2:56 menutup kisah petir, bukan membuka kisah baru
2:56 dibuka *thumma* tanpa *wa-idh* — satu-satunya ayat di 2:51–60 yang
tidak dibuka *wa-idh* — dan penutupnya identik dengan 2:52. Ayat ini
menutup kisah petir 2:55 (kebangkitan sesudah mati karena petir) dan
sekaligus membuka rangkaian nikmat berikutnya (manna-salwa 2:57). Bila
prototipe memotong perikop di antara 2:55 dan 2:56 (mis. karena giliran
dossier berganti di 2:56), pengguna akan kehilangan sambungan "petir →
kebangkitan → syukur". Kalimat 2:55–2:56 bersambung secara naratif; jangan
tampilkan 2:56 sebagai ayat yang berdiri sendiri. **Yang harus dilakukan:**
tampilkan 2:55–2:56 sebagai satu sambungan naratif (petir → kebangkitan);
jangan potong perikop di antara 2:55 dan 2:56 dalam tampilan prototipe;
catat bahwa batas giliran dossier (2:51–55 | 2:56–60) adalah batas kerja,
bukan batas perikop.

### D-35 — 'Ain kecil U+08D6 di akhir 2:59 — TERKONFIRMASI sebagai penanda akhir rukuk 7
Bacaan langsung laman Bimas pada giliran ini: ayat 2:59 ditutup dengan
'ain kecil **U+08D6 (ࣖ)** sesudah *yafsuqūn* — **terkonfirmasi**. Ini
menutup hipotesis D-35 dossier 2:46–50 (pola yang sama pada 2:7, 2:20,
2:29, 2:39, 2:46, 2:59 — diduga penanda akhir rukuk) untuk instans 2:59.
Bukti penguat independen: AlQuranCloud `ruku` = 7 untuk 2:56–59 dan
`ruku` = 8 untuk 2:60 — rukuk 7 berakhir tepat di 2:59, tempat 'ain kecil
itu berada. Tanzil txt-2 tidak memuat U+08D6 sama sekali (0× di seluruh
berkas) — penanda ini hanya ada di Bimas. Status hipotesis umum (semua
instans 2:7, 2:20, 2:29, 2:39, 2:46, 2:59 adalah penanda akhir rukuk)
tetap DRAF sampai dicek ke Mushaf Madinah cetak; tetapi untuk instans
2:59, korespondensi 'ain-kecil ↔ akhir-rukuk kini **terverifikasi dua
saksi independen** (Bimas + AlQuranCloud). **Yang harus dilakukan:** catat
2:59 sebagai akhir rukuk 7 yang terverifikasi; verifikasi instans lain
(2:7, 2:20, 2:29, 2:39, 2:46) ke Mushaf Madinah cetak sebelum hipotesis
umum dinyatakan TERVALIDASI; pisahkan penanda ini dari tanda waqf dalam
tampilan (ia penanda struktur, bukan tanda baca).

### D-36 — Tipografi redaksi ketiga: "memacarlah" pada resource 33 (2:60)
Quran.com API resource 33 menulis 2:60 sebagai "Maka memacarlah darinya
dua belas mata air" — **"memacarlah" bukan kata bahasa Indonesia yang
benar** (seharusnya "memancarlah", seperti pada 2019). Salah ketik ini
adalah bukti tambahan yang kuat bahwa resource 33 adalah redaksi ketiga
yang berdiri sendiri, dengan proses penyuntingan yang berbeda dari 2019 —
bukan sekadar varian ejaan. Bersama pola sistematisnya (pembuka "Dan",
"Kami ampuni/turunkan", "bagi" vs "kepada" — lihat D-05), tipografi ini
dapat dipakai sebagai alat uji cepat: redaksi yang memuat "memacarlah"
bukan 2019. **Yang harus dilakukan:** catat "memacarlah" sebagai penanda
redaksi ketiga; jangan perbaiki diam-diam bila mengutip resource 33
(kutip apa adanya dengan label); jangan jadikan redaksi yang memuat
tipografi ini sebagai saksi 2019.

### D-37 — Al-Mishbah: 2:58–59 KOSONG, 2:57 dan 2:60 hanya kutipan sekunder
Teks langsung Al-Mishbah untuk 2:57, 2:58, 2:59, 2:60 tidak terbaca pada
sesi ini. 2:57 dan 2:60 hanya tersedia sebagai kutipan sekunder
(skripsi/tesis yang mengutip Al-Mishbah; Irsyad al-Fatwa Jabatan Mufti
Wilayah Persekutuan siri 275; sintesis Rumah Fiqih *60702 — Al-Baqarah
60-61*). 2:58–59 KOSONG. Bagian Al-Mishbah di qurano.com (2:59) kosong
saat dibaca. Semua poin Al-Mishbah di luar 2:56 berstatus DRAF sampai
dibaca langsung dari cetakan Lentera Hati / pemindaian Jilid 1.
**Yang harus dilakukan:** baca Al-Mishbah Jilid 1 langsung untuk 2:57–60
dan catat jilid/halaman cetak; sampai saat itu perbandingan pada 2:58–59
dinyatakan timpang (Hamka + Kemenag saja) di prototipe, bukan diratakan
seolah ketiga mufasir sudah terbaca.

### D-38 — Dugaan Errera (1893) tentang *manna* sebagai lumut kerak — statusnya belum dipastikan
Dugaan ahli kimia bahan alam Belgia, Dr. Errera (1893), bahwa *manna*
merupakan lumut kerak *Aspicilia esculenta* muncul dalam reproduksi
tafsiralquran.id sesudah uraian tahlili 2:57 — belum dipastikan apakah itu
bagian dari teks tahlili Kemenag atau tambahan redaksi situs. **Yang harus
dilakukan:** verifikasi ke cetakan/situs resmi Kemenag; jangan jadikan isi
tahlili sebelum verifikasi.

### D-39 — Koreksi situs: "dua belas suku pengikut Nabi Isa as"
Pengantar reproduksi tafsiralquran.id untuk 2:59–60 menulis "dua belas
suku pengikut Nabi Isa as" — jelas salah ketik redaksi situs; yang
dimaksud Nabi Musa as. Bukan isi tafsir; jangan disalin ke prototipe.

### D-40 — Sengketa verifikasi halaman morfologi QAC per kata (rekonsiliasi koordinator)
Agen anotasi melaporkan 20 lokus morfologi QAC terbuka langsung
(`wordmorphology.jsp?location=(2:…:…)`) dan dipakai untuk menetapkan
akar-akar §4.7; agen validasi melaporkan `morphology.jsp?location=(2:56:2)`
mengembalikan halaman muka QAC, bukan analisis kata, sehingga menurut
validasi seluruh 48 akar tetap kandidat. Kedua agen memakai pola URL yang
berbeda dan memperoleh hasil yang berbeda; sengketa ini belum diputuskan.
**Yang harus dilakukan:** manusia memverifikasi ulang 20 lokus itu lewat
tautan kata pada halaman word-by-word QAC (bukan lewat tebakan pola URL),
satu per satu dengan jeda; sampai diputuskan, label TERVALIDASI pada akar
§4.7 membawa catatan sengketa ini dan tidak boleh dikutip sebagai putusan
final morfologi per kata.

### D-41 — Saksi halaman digital kedua gagal (tartil.id / muslimkita.id 404)
Pemetaan halaman mushaf 2:56–57 hlm. 8, 2:58–60 hlm. 9 bersandar pada
Quran.com API (didukung AlQuranCloud), tetapi tartil.id dan muslimkita.id
GAGAL diakses sebagai saksi kedua/ketiga pada tugas ini (rute
`/surah/2`, `/surah/al-baqarah`, `/quran/surah/2` semuanya 404; rute
`/quran/2` muslimkita.id 200 tetapi tidak menampilkan pemetaan halaman per
ayat yang dapat diekstrak). BUKAN bukti bahwa pemetaan Quran.com salah —
hanya berarti saksi kedua/ketiga belum diperoleh. **Yang harus dilakukan:**
cari saksi digital kedua (atau cek cetak) sebelum halaman ini dinyatakan
TERVALIDASI; prototipe harus menampilkan halaman per ayat, bukan satu
nilai per rentang.

## §8 — Berkas kerja

- `workspace/goals/qur-an-corpus-lab/hidden_files/dossier-teks-terjemahan-qs-2-56-60.md`
  (765 baris) — teks Arab Tanzil + Bimas, transliterasi, terjemahan 2019 /
  pra-2019 / varian B / Saheeh, waqf, encoding, glosarium, sumber; DRAF
  lokal D-55–D-66.
- `workspace/goals/qur-an-corpus-lab/hidden_files/anotasi-al-baqarah-2-56-60.md`
  (459 baris) — anotasi per token (91 token), daftar akar (49 akar, 52
  lema), catatan morfologi/i'rāb; DRAF lokal M-01–M-08.
- `workspace/goals/qur-an-corpus-lab/hidden_files/tafsir-al-baqarah-2-56-60.md`
  (990 baris) — makna leksikal, perbandingan tafsir per ayat, pola umum,
  perbedaan penekanan; DRAF lokal D-50–D-61.
- `workspace/goals/qur-an-corpus-lab/hidden_files/validasi-al-baqarah-2-56-60.md`
  (986 baris) — daftar periksa A–K, daftar DRAF D-01–D-36, qiraat, koreksi
  lintas-dossier, log verifikasi sesi ini.

**Pemetaan nomor DRAF lokal ke daftar gabungan §7:**

| Berkas kerja | Nomor lokal | Nomor gabungan §7 |
|---|---|---|
| Teks | D-55 | D-41 |
| Teks | D-56 | D-35 |
| Teks | D-57 | D-11 |
| Teks | D-58 | D-03 / D-27 |
| Teks | D-59 | D-01 / D-28 |
| Teks | D-60 | D-02 / D-28 |
| Teks | D-61 | D-05 |
| Teks | D-62 | D-05 / D-36 |
| Teks | D-63 | D-05 |
| Teks | D-64 | D-04 |
| Teks | D-65 | D-16 / D-34 |
| Teks | D-66 | D-31 |
| Teks | D-01–D-13 | D-01–D-13 (sama) |
| Anotasi | M-01, M-02 | D-06 |
| Anotasi | M-03 | D-33 |
| Anotasi | M-04 | D-11 / D-26 |
| Anotasi | M-05 | D-06 |
| Anotasi | M-06 | D-06 |
| Anotasi | M-07 | D-15 |
| Anotasi | M-08 | D-11 |
| Tafsir | D-50 | D-07 |
| Tafsir | D-51 | D-08 / D-22 |
| Tafsir | D-52 | D-37 |
| Tafsir | D-53 | D-12 |
| Tafsir | D-54 | D-09 / D-16 |
| Tafsir | D-55 | D-38 |
| Tafsir | D-56 | D-17 |
| Tafsir | D-57 | D-18 |
| Tafsir | D-58 | D-18 / D-19 |
| Tafsir | D-59 | D-19 |
| Tafsir | D-60 | D-20 |
| Tafsir | D-61 | D-39 |
| Validasi | D-01–D-36 | D-01–D-36 (sama) |

## §9 — Rekonsiliasi antar-berkas kerja + ringkasan eksekutif

### §9.1 — Konflik yang direkonsiliasi koordinator

1. **Hitungan token berkonten: 63 vs 64.** Anotasi menghitung 63 berkonten
   + 27 fungsi + 1 nama diri (*Mūsā*) = 91; validasi (D-06) menghitung 64
   berkonten + 27 fungsi = 91, karena validasi memasukkan *Mūsā* ke
   berkonten. Penjumlahan sama (91); klasifikasi berbeda. **Keputusan:**
   dossier ini memakai konvensi anotasi — 63 + 27 + 1 = 91 — karena
   memisahkan nama diri tanpa akar sebagai kategori sendiri, konsisten
   dengan dossier-dossier sebelumnya. Angka "64" validasi dicatat di sini
   sebagai varian penghitungan yang sama, bukan selisih.
2. **Jumlah akar: 49 vs 48.** Anotasi §5: 49 akar berbeda (47 TERVALIDASI,
   2 DRAF), 52 lema. Validasi D-06: "48 akar kandidat + Allāh DRAF + Mūsā
   PN" — angka 48 itu **tidak menghitung a-l-h** dalam daftar kandidat,
   sedangkan anotasi menghitungnya sebagai salah satu dari 49 (sebagai
   DRAF). 48 + 1 (a-l-h) = 49; *unās* (n-w-s/ʾ-n-s) termasuk di kedua
   hitungan. **Keputusan:** dossier memakai 49 akar / 52 lema / 47
   TERVALIDASI / 2 DRAF. Tidak ada perbedaan substansi — hanya konvensi
   pencatatan a-l-h.
3. **Verifikasi halaman morfologi QAC: terbuka vs gagal dimuat.**
   Anotasi melaporkan 20 lokus morfologi QAC terbuka langsung
   (`wordmorphology.jsp?location=(2:…:…)`). Validasi (D-32) melaporkan
   `morphology.jsp?location=(2:56:2)` mengembalikan halaman muka QAC,
   bukan analisis kata, sehingga menurut validasi seluruh akar tetap
   kandidat. Kedua agen memakai pola URL yang berbeda. **Keputusan:**
   dossier mempertahankan tabel akar §4.7 beserta statusnya, tetapi
   sengketa ini dicatat sebagai butir DRAF baru **D-40** dan sebagai
   catatan pada D-06/D-32: manusia harus memverifikasi ulang 20 lokus
   itu lewat tautan kata pada halaman word-by-word QAC sebelum label
   TERVALIDASI pada akar dikutip sebagai putusan final.
4. **Kolom Arab anotasi belum diverifikasi byte-per-byte (M-04) vs
   teks/validasi sudah memverifikasi dari berkas Tanzil asli.** Anotasi
   menyatakan kolom Arab tabelnya mengikuti tampilan QAC/Quran.com dan
   bukan kolom Arab Tanzil (unduhan Tanzil dilaporkan 404 pada dossier
   sebelumnya). Teks dan validasi pada giliran ini berhasil mengunduh
   ulang berkas Tanzil v1.1 (SHA-256 identik) dan memverifikasi teks
   secara programatis. **Keputusan:** kolom Arab otoritatif dossier ini
   adalah §3 (Tanzil, disisipkan programatik dari berkas asli); tabel
   anotasi §4 dipertahankan apa adanya dengan catatan ini. Perbedaan
   ortografi yang teramati (Quran.com menambah tatweel pada 2:56–58,
   D-26) tidak boleh disalin ke kolom Arab.
5. **Saksi pra-2019: "belum dikumpulkan" (validasi D-29) vs sudah
   dikumpulkan (teks §10a).** Berkas teks ternyata mengumpulkan dan
   membandingkan saksi pra-2019 — AlQuran Cloud `id.indonesian` — untuk
   kelima ayat (§3.7). **Keputusan:** klaim "belum dikumpulkan" pada D-29
   dikoreksi; D-29 dalam daftar gabungan §7 berbunyi baru: satu saksi
   pra-2019 sudah ada, saksi kedua (alquranalhadi.com / cetakan Depag
   lama) masih terbuka.
6. **Klaim "ayat terpanjang kedua" untuk 2:60.** Berkas teks (§9 butir 12)
   dan ringkasan validasi menyebut 2:60 (28 kata) sebagai "ayat terpanjang
   kedua … sesudah 2:54 (26 kata)". Angka-angka itu sendiri bertentangan
   dengan klaim tersebut: 28 > 26. **Keputusan (koreksi koordinator):**
   2:60 (28 token) adalah **ayat terpanjang sejauh ini** dalam pekerjaan
   dossier Juz 1, melampaui 2:54 (26 token) — dengan catatan kedua
   hitungan memakai definisi yang sama (token QAC tanpa penanda).
   Perbandingan memakai definisi yang sama: 2:60 = 28 kata, 2:54 = 26 kata.

### §9.2 — Koreksi lintas-dossier (dari validasi, bagian (4))

1. **Hipotesis 'ain kecil U+08D6 (D-35 dossier 2:46–50) TERKONFIRMASI
   untuk 2:59.** Dossier 2:46–50 mencatat hipotesis: Bimas memakai 'ain
   kecil U+08D6 di akhir ayat yang diduga penanda akhir rukuk (pola 2:7,
   2:20, 2:29, 2:39, 2:46, 2:59). Pada giliran ini, bacaan langsung laman
   Bimas **mengonfirmasi** 2:59 ditutup U+08D6, dan AlQuranCloud
   mengonfirmasi secara independen bahwa ruku 7 berakhir di 2:59 (ruku 8
   mulai 2:60). Status untuk instans 2:59 naik dari DRAF/hipotesis menjadi
   **terverifikasi dua saksi independen**; status hipotesis umum (semua
   instans adalah penanda akhir rukuk) tetap DRAF sampai cek cetak.
   Dossier 2:46–50 tidak diubah (bukan tugas giliran ini) — koreksi ini
   dicatat di sini dan dirujuk dari D-35.
2. **Rub' ke-4 hizb 1 dibuka di 2:60 (prediksi dossier 2:51–55
   terkonfirmasi).** Dossier 2:51–55 mencatat penanda ۞ berikutnya sesudah
   2:44 ada di 2:60. Giliran ini mengonfirmasi dari tiga saksi: berkas
   Tanzil (U+06DE di awal 2:60), Quran.com API (`rub_el_hizb_number` = 4),
   AlQuranCloud (`hizbQuarter` = 4). Rub' ke-3 hizb 1 mencakup 2:44–2:59;
   rub' ke-4 dibuka 2:60. Tidak ada perubahan pada kesimpulan dossier
   2:51–55 — hanya penutup prediksinya.
3. **Butir terbuka dossier 2:26–30 tetap terbuka.** Dossier 2:26–30 masih
   perlu revisi varian terjemahan 2:28–2:29 menurut bacaan langsung Bimas.
   Giliran ini tidak memperbaiki berkas dossier lain (bukan tugasnya) —
   butir itu dicatat ulang di sini sebagai **masih terbuka**, bukan sebagai
   temuan baru.
4. **Pemetaan codepoint Bimas bertambah: maddah U+06E4.** Dossier-dossier
   sebelumnya memetakan codepoint Bimas vs Tanzil untuk ṣilah
   (U+0656/U+0657 vs U+06E6/U+06E5), mīm kecil iqlab (U+06E2 vs U+06ED),
   dan 'ain kecil (U+08D6). Giliran ini menambahkan: Bimas memakai maddah
   **U+06E4** pada *as-samā'* (2:59), sedangkan Tanzil memakai U+0653 —
   dan Bimas memakai **kedua** codepoint maddah (U+0653 pada 2:57, U+06E4
   pada 2:59) di dalam satu surah. Pemetaan codepoint lintas-dossier perlu
   diperbarui dengan temuan ini pada pemeriksaan berikutnya; berkas dossier
   lain tidak diubah di sini.
5. **Konvensi hitungan kata Quran.com API: kurangi penanda akhir ayat.**
   Giliran ini menemukan bahwa Quran.com API menambahkan satu "kata"
   penanda akhir ayat per ayat (transliterasi kosong, terjemahan "(56)"
   dst.), sehingga hitungan mentah 8/19/21/19/29 harus dikurangi 1 per ayat
   menjadi 7/18/20/18/28 sebelum dibandingkan dengan QAC/Tanzil.
   Dossier-dossier sebelumnya tidak mencatat konvensi ini secara eksplisit
   (hitungan mereka sudah cocok, jadi kemungkinan mereka sudah
   mengecualikannya tanpa mencatatnya, atau endpoint yang dipakai tidak
   menyertakan penanda itu). Dicatat di sini sebagai konvensi metodologis
   (lihat D-11) agar giliran berikutnya tidak salah melaporkan selisih +1
   per ayat.

**Bukan koreksi — pengulangan pola yang sudah dicatat (tidak mengubah
dossier lain):** (a) Quran.com menambah tatweel pada teks Utsmani
(2:56–58) — sudah dicatat dossier 2:36–40, terulang di sini (D-26); (b)
distribusi tatweel tidak merata antar-rentang (0× lagi di sini) — sudah
dicatat, deret kini 0/4/1/1/1/0/0; (c) resource 33 adalah redaksi ketiga,
bukan 2019 — sudah dicatat, bukti baru "memacarlah" (D-36); (d) *q-w-l*
dan *k-w-n* TERVALIDASI, *s-m-w* DRAF warisan — sudah diputuskan dossier
2:36–40/2:31–35, dipakai di sini tanpa perubahan.

### §9.3 — Ringkasan angka akhir (terverifikasi giliran ini)

- Token: QAC 91 = Quran.com API v4 91 = Tanzil 91 (7+18+20+18+28),
  selisih 0; Bayna.co belum terverifikasi (D-33).
- Token berkonten 63; token fungsi tanpa akar 27; nama diri 1 (*Mūsā*).
- Akar berbeda 49; lema berbeda 52; **47 TERVALIDASI, 2 DRAF** (a-l-h,
  n-w-s/ʾ-n-s — keduanya warisan). Tidak ada akar DRAF baru; tidak ada
  akar DRAF karena 429.
- Encoding Tanzil (programatis dari berkas asli): tatweel 0, dagger alif
  10, alif waslah 20, maddah U+0653 2, mīm kecil iqlab U+06E2 ×1, nol kecil
  12, ṣilah yā' kecil U+06E6 ×1, waw kecil 0, alif maqṣūrah 6, hamzah
  atas/bawah 0, rub' ۞ ×1, waqf ۖ ×5 + ۚ ×1. Bimas: dagger 11, waslah 0,
  maddah U+0653 ×1 + U+06E4 ×1, nol kecil 0, alif maqṣūrah 5, ṣilah
  U+0656 ×1, waqf ۗ ×6, 'ain kecil U+08D6 ×1 (akhir 2:59).
- Waqf (jumlah dan posisi sepakat Tanzil vs Bimas; hanya codepoint
  berbeda): 2:56 ×0, 2:57 ×2, 2:58 ×1, 2:59 ×0, 2:60 ×3.
- Mushaf: 2:56–57 hlm. 8; 2:58–60 hlm. 9 (DRAF). Rukuk 7 berakhir 2:59
  (terkonfirmasi); rukuk 8 bermula 2:60; rub' ke-4 hizb 1 dibuka 2:60.
- *Mūsā* 1× (hanya 2:60), lafaz *Allāh* 1× (hanya 2:60).
- 2:60 (28 token) ayat terpanjang sejauh ini di Juz 1 yang sudah
  didossierkan (melampaui 2:54, 26 token).
- Tafsir: Hamka lengkap; Kemenag tahlili + ringkas lengkap; Al-Mishbah
  2:56 lengkap, 2:57 + 2:60 kutipan sekunder (DRAF), 2:58 + 2:59 KOSONG.
- DRAF gabungan: **D-01 s.d. D-41** (§7). Qiraat selain Ḥafṣ seluruhnya
  DRAF, tanpa tabel varian (§6).

### §9.4 — Log verifikasi sesi ini (2026-11-30, UTC)

- Tanzil v1.1: unduh ulang, SHA-256
  `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` —
  identik; 6.266 baris. Hitungan encoding dan token programatis dari berkas
  asli.
- Bimas: `bimasislam.kemenag.go.id/al-quran/al-baqarah`, unduh 2026-11-30
  07:47 UTC; Arab, Latin, terjemahan, dan catatan kaki no. 28 diekstrak
  langsung dari laman (termasuk JSON muatan laman). Atribusi Edisi 2019
  tetap DRAF.
- QAC word-by-word: `corpus.quran.com/wordbyword.jsp?chapter=2&verse=56`,
  `verse=58`, `verse=60` — ketiganya terbuka tanpa 429 (2:57 dan 2:59
  tercakup dalam halaman yang sama). Bentuk kata, wazan, dan label
  sintaksis terverifikasi.
- QAC morfologi per kata: berstatus sengketa (D-40) — lihat §9.1 butir 3.
- Quran.com API v4: `verses/by_chapter/2` (terjemahan 20 dan 33;
  `words=true`) — 200; teks Utsmani, terjemahan, dan hitungan kata
  terverifikasi; penanda akhir ayat dicatat (D-11); tatweel tambahan
  dicatat (D-26).
- AlQuranCloud: `api.alquran.cloud/v1/surah/2` — 200; halaman, ruku,
  hizbQuarter untuk 2:56–60 terverifikasi (ruku 7 → 2:59, ruku 8 → 2:60;
  hlm. 8/9). Edisi `en.sahih` dan `id.indonesian` diambil langsung.
- Bayna.co: `bayna.co/2/56` → **404** (pola URL salah) — **tidak
  terverifikasi** (D-33).
- abdihq.my.id: `abdihq.my.id/quran/2/56` → **403** — **tidak
  terverifikasi** (D-30).
- Paralelisme: 2:52 vs 2:56 (penutup identik), 7:160–162 vs 2:57–2:60 —
  diperiksa kata-per-kata dari berkas Tanzil (D-21).
- Tafsir (Hamka, Quraish Shihab, Kemenag), kitab tafsir fisik, cetakan
  LPMQ 2019, kitab qirā'āt primer, dan kitab i'rāb: **belum diperiksa
  pada giliran ini** (bukan tugas validasi) — lihat D-07, D-08, D-10,
  D-15, D-24. Tafsir yang dibaca pada giliran ini berasal dari reproduksi
  daring (Tanwir.id, tafsiralquran.id, litequran.net, quranweb.id,
  quranmazid.com, rezaervani.com, archive.org) — nomor halaman cetak
  tetap DRAF.
