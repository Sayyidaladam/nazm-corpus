# Dossier QS 2:121–125 — Surah Al-Baqarah, Juz 1

**Prototipe Korpus Al-Qur'an — Lab Korpus Al-Qur'an berbahasa Indonesia.**
**Tanggal:** 2026-11-30 · **Status:** DRAF (menunggu validasi manusia; lihat §7).
**Berkas kerja tim:** `dossier-teks-terjemahan-qs-2-121-125.md`, `anotasi-al-baqarah-2-121-125.md`,
`tafsir-al-baqarah-2-121-125.md`, `validasi-al-baqarah-2-121-125.md` (folder yang sama).

## Ringkasan eksekutif

- **Token: 85** (2:121 = 15; 2:122 = 11; 2:123 = 18; 2:124 = 19; 2:125 = 22).
  QAC = Quran.com API v4 = Tanzil, selisih 0. Bayna.co belum terverifikasi (404 pada kelima ayat).
  **Kumulatif Juz 1 s.d. 2:125 = 2.197 token** (2.112 s.d. 2:120 + 85).
- **Akar: 44 berbeda, 49 lema; 42 TERVALIDASI, 2 DRAF** (n-w-s *an-nās* 2× dan
  ṣ-l-w *muṣallan* 1×). Tingkat token berkonten: **48 TERVALIDASI, 6 DRAF**.
  Komposisi: 54 berkonten + 26 fungsi + 5 nama diri = 85.
  (**KOREKSI VALIDASI:** lema 49, bukan 48 seperti laporan anotasi — lima baris
  berlema ganda, D-136. Token DRAF 6, bukan 8 — tim validasi membuka ulang kelima
  lokus 2:124 yang gagal pada sesi anotasi: 2:124:4 dan 2:124:9 berisi dan naik ke
  TERVALIDASI tingkat token; 2:124:7, 12, 15 tetap gagal dan tetap DRAF, D-107.)
- **Teks Arab terverifikasi programatis dari berkas Tanzil v1.1 asli** (SHA-256 identik;
  5/5 baris §3 exact byte-per-byte — diverifikasi tim teks, tim anotasi, tim validasi,
  dan koordinator; 26 syaddah, 0 urutan syaddah/harakat tertukar).
- **Tatweel 4×** (2:123 *shay'an*, 2:124 *Ibrāhīm*, 2:125 *Ibrāhīm* ×2) — deret antar-rentang
  (20 rentang, 2:26–30 s.d. 2:121–125) kini 0/4/1/1/1/0/0/5/0/1/0/1/1/1/0/1/1/1/2/**4** —
  terbanyak dalam satu rentang sejak 2:41–45 (5).
  Tidak ada codepoint baru vs 2:1–120. Dagger alif 18, waslah 14, maddah 10.
- **Rukuk 15 = 2:113–121, BERAKHIR dalam rentang ini (di 2:121) — TERKONFIRMASI tiga saksi**
  (Bimas 'ain kecil U+08D6 sesudah 2:121, Quran.com `ruku_number`, AlQuranCloud `ruku`).
  **Rukuk 16 = 2:122–129** (mulai 2:122, berakhir 2:129; tiga saksi, diverifikasi sesi ini).
  **Rub' ke-4 hizb 2 dibuka 2:124** (Tanzil ۞ + kedua API) — butir lintas-dossier D-23
  tetap **TERTUTUP** (sudah ditutup dossier 2:116–120).
  **Mushaf Madinah: kelima ayat hlm. 19** (dua saksi API; DRAF sampai cek cetak);
  hlm. 19 = 2:120–126, hlm. 20 dibuka 2:127.
- **Catatan kaki Kemenag 2019 no. 37 di 2:125: ISI SUDAH TERBACA — KOREKSI VALIDASI
  (D-92, D-129, DIPUTUSKAN).** Klaim tim teks bahwa isi belum terbaca (field `footnotes`
  `$undefined` di payload RSC) ternyata keliru: daftar `footnotes` pada payload laman
  Bimas yang sama memuat teks no. 37 — "Maqam Ibrahim adalah tempat beliau berdiri saat
  membangun Ka'bah. Namun, ada juga yang memahaminya sebagai Masjidilharam secara umum,
  sebagaimana ada juga yang memahaminya sebagai tempat beliau pernah salat." — kata-per-kata
  sama dengan bacaan litequran tim tafsir. Isi no. 37 kini tercatat sebagai **bacaan
  langsung Bimas**, bukan hanya litequran; butir isi D-52 dossier 2:116–120 **TERTUTUP**.
  **D-104 (D-130) DIPUTUSKAN:** redaksi 2019 Bimas langsung untuk 2:125 adalah
  "Jadikanlah sebagian Maqam Ibrahim sebagai tempat salat" (sama dengan litequran);
  rumusan muslimkita.id "Dan jadikanlah maqam Ibrahim itu tempat salat" sama persis
  dengan resource 33 — bukan redaksi 2019.
- **Tafsir: rentang kesembilan berturut-turut yang sepenuhnya seimbang** (Hamka, Al-Mishbah,
  tahlili, ringkas lengkap 5/5; tidak ada uraian yang kosong). **Pola ringkas KEMBALI,
  sebagian (D-121):** setelah PUTUS pada 2:106–120, pada 2:121–125 ringkas kembali
  menjadi parafrasa dekat Al-Mishbah pada **2:122 (hampir verbatim)** dan **2:123
  (parafrasa dekat)** — sementara **2:121, 2:124, dan 2:125 CAMPURAN** (kerangka/frasa
  kunci sejajar, materi khas Al-Mishbah mayoritas absen). Klasifikasi per ayat, bukan
  per rentang. Temuan DRAF, perlu konfirmasi cetakan *Tafsir Ringkas/Wajiz*.
- **2:122 identik byte-per-byte dengan 2:47** — pengulangan ayat utuh pertama di 2:1–125,
  satu-satunya pasangan ayat identik utuh dalam 2:1–125 (terverifikasi programatis);
  terjemahan 2019 keduanya identik kata-per-kata (silang-cek ke dossier 2:46–50, §9.6).
  **2:123 pasangan dekat 2:48** (8 kata pembuka sama persis; lanjutan berbeda: *'adl*
  didahulukan, *tanfa'uhā shafā'ah* menggantikan *yu'khadhu minhā 'adl*).
  Segmentasi QAC *yā banī* sebagai satu token (2:122:1, sama seperti 2:47:1) dikonfirmasi
  langsung tim validasi dari halaman morfologi QAC (VOC + N, akar b-n-y).
- **Bukti ẓarf baru:** *wa-idhi* (2:124:1, T) **tanpa akar** → fungsi (saksi kesebelas
  klasifikasi ẓarf per lokus); *wa-idh* (2:125:1, T) **tanpa akar** → fungsi (saksi
  kedua belas). *yawman* (2:123:2) berlabel **N** dan berakar y-w-m → berkonten;
  bukan saksi ẓarf bernomor baru.
- **Akar th-w-b naik DRAF → TERVALIDASI** (2:125:4 *mathābatan*; lokus lama 2:103:5
  tetap DRAF tingkat token — dossier 2:101–105 perlu dicatat naik status akarnya).
  **6 akar baru di Juz 1, semuanya TERVALIDASI** (t-m-m, dh-r-r, n-y-l, b-y-t, ṭ-w-f,
  ʿ-k-f). *ṭ-h-r* **bukan** akar baru — sudah ada 2:25:31 (*muṭahharatun*, TERVALIDASI).
  **Ṣ-ḥ-b tidak muncul di rentang ini** — lokus lama 2:39:6, 2:81:9, 2:82:6 tetap DRAF
  tingkat token, berkas lama tidak diubah.
- **D-93 (D-109) ṣ-l-w (*muṣallan*) — DIPERTAHANKAN sebagai DRAF** dan disajikan sebagai
  butir keputusan manusia terbuka: apakah DRAF "aṣ-ṣalāh" mencakup seluruh lema ṣ-l-w
  atau hanya lema *aṣ-ṣalāh*. *Muṣallan* adalah lema ṣ-l-w pertama di Juz 1 yang bukan
  *aṣ-ṣalāh*.
- **Waqf Tanzil vs Bimas berbeda pada 3 dari 5 ayat** (2:121, 2:124, 2:125; sama di 2:122
  dan 2:123 — keduanya tanpa tanda waqf di kedua sumber, pertama kalinya sejak 2:81).
  Bimas tidak memakai ۖ sama sekali di rentang ini (keempat ۖ Tanzil diganti ۗ, ditambah
  dua penambahan ۗ yang tidak ada di Tanzil).
- **Pluralitas terpenting: 2:124, Hamka vs Muhammad Abduh (via tahlili)** — Hamka: imamah
  diberikan SETELAH Ibrahim lulus ujian ("barulah Tuhan memberikan jabatan"); Abduh:
  "innī jāʿiluka…" kalimat mandiri tanpa *'aṭf*, sehingga imamah semata anugerah
  kehendak Allah, BUKAN karena menyelesaikan tugas. Al-Mishbah di tengah: ujian itu
  berat, tetapi *lā yanālu* menunjukkan perolehan kepemimpinan lebih banyak anugerah
  daripada upaya manusia. Disajikan berlabel sumber (§5.7), bukan satu keputusan.
- **Celah sesi ini (D-123, D-124):** silang-cek niadi untuk tahlili dan ringkas 2:122–124
  serta Jalalayn sekunder 2:122–125 tertunda karena pembatasan laju (429) — butir DRAF
  terbuka, bukan kegagalan.
- **Daftar DRAF gabungan: D-91 s.d. D-139** (§7) — 49 butir (16 teks + 10 anotasi +
  19 tafsir + 4 validasi), melanjutkan D-01–D-90.

## §1 — Metadata

| Butir | Isi |
|---|---|
| Surah / ayat | Al-Baqarah (2), ayat 121–125 |
| Juz | 1 |
| Sifat surah | Madaniyah |
| Halaman Mushaf Madinah | Kelima ayat hlm. 19 (Quran.com + AlQuranCloud; DRAF sampai cek cetak); hlm. 19 = 2:120–126, hlm. 20 dibuka 2:127 |
| Rukuk | 15 = 2:113–121 (berakhir di 2:121, tiga saksi); rukuk 16 = 2:122–129 (mulai 2:122) |
| Rub' / hizb | Rub' ke-4 hizb 2 dibuka 2:124 (`rub_el_hizb_number` 8 / `hizbQuarter` 8); 2:121–123 rub' ke-3 (`rub_el_hizb_number` 7) |
| Token (QAC) | 85 (15/11/18/19/22) |
| Teks Arab | Tanzil Uthmani v1.1, SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` |
| Terjemahan | Indonesia: Bimas Kemenag, atribusi Edisi Penyempurnaan 2019 (DRAF); Inggris: Saheeh International |
| Transliterasi | SKB 1987 (bacaan langsung Bimas, DRAF sampai cetakan) |
| Kumulatif Juz 1 | 2.197 token s.d. 2:125 |
| Tanggal | 2026-11-30 |

## §2 — Standar edisi

- **Teks Arab:** Tanzil Project, *Tanzil Quran Text (Uthmani, Version 1.1)*, CC BY 3.0.
  Berkas `hidden_files/tanzil/quran-uthmani-txt2.txt`, SHA-256 terverifikasi identik
  sesi ini oleh keempat tim dan koordinator. Tidak dinormalisasi; tatweel, dagger alif,
  alif waslah, dan tanda kecil dipertahankan apa adanya. Kolom Arab prototipe tetap
  Tanzil — jangan salin tatweel tambahan Quran.com (+12) atau ortografi Bimas yang
  disederhanakan.
- **Terjemahan Indonesia:** Bimas Islam Kemenag, atribusi *Edisi Penyempurnaan 2019*
  (LPMQ) — **DRAF** (D-91): laman Bimas dibaca langsung sesi ini (curl, HTTP 200,
  1.081.605 byte — ukuran sama persis dengan bacaan dossier 2:111–115 dan 2:116–120),
  tetapi label edisi tidak tampak eksplisit pada laman (0 kemunculan "2019"/
  "Penyempurnaan"/"LPMQ"). Terjemahan, transliterasi, Arab Bimas, waqf Bimas, dan
  catatan kaki di dossier ini semuanya bacaan langsung Bimas — bukan cermin.
- **Terjemahan Inggris:** Saheeh International (Quran.com API v4, resource 20);
  ejaan "Saheeh" dan edisinya masih DRAF (D-98). Kelima terjemahan Inggris diverifikasi
  tim validasi kata-per-kata terhadap API (5/5 sama persis, sesudah penanda catatan
  kaki Quran.com dikeluarkan).
- **Transliterasi:** SKB 1987, satu sistem; Latin di §3 adalah Latin Bimas persis
  dari laman (audit tim di §3; anomali dicatat D-93).
- **Morfologi:** Quranic Arabic Corpus Leeds (QAC), halaman word-by-word dan
  `wordmorphology.jsp` per lokus (rute yang benar; `morphology.jsp` SALAH).
  Bayna.co 404 pada kelima ayat — bukan saksi ketiga. Status per akar/lema:
  TERVALIDASI atau DRAF; akar diperdebatkan wajib DRAF.
- **Perbandingan tafsir:** Hamka *Tafsir Al-Azhar*, Quraish Shihab *Tafsir
  Al-Mishbah*, Kemenag *Al-Qur'an dan Tafsirnya* (tahlili acuan utama; ringkas
  dinyatakan terpisah). Nomor jilid/halaman yang belum terverifikasi dari edisi
  cetak = DRAF. Uraian yang kosong TIDAK BOLEH diisi dari tafsir lain.
- **Qiraat dan rasm:** qiraat selain Hafs seluruhnya DRAF (§6); rasm 'Utsmānī vs
  imla'i belum diputuskan satu standar.
- **Redaksi ketiga:** Quran.com API v4 resource 33 ("Indonesian Ministry of
  Religious Affairs") adalah redaksi ketiga — bukan saksi 2019 dan bukan redaksi
  lama (D-105). Pra-2019 dari AlQuranCloud `id.indonesian` (DRAF sampai cek cetakan
  edisi lama).

## §3 — Teks per ayat

Teks Arab di bawah diekstrak programatis dari berkas Tanzil asli dan diverifikasi
byte-per-byte (SHA per ayat di §3.6). Transliterasi dan terjemahan Indonesia adalah
bacaan langsung Bimas (lihat §2). Terjemahan Inggris Saheeh International dari
Quran.com API v4 resource 20 (diverifikasi 5/5 oleh tim validasi).

### §3.1 — QS 2:121 (membaca Kitab dengan sebenar-benar bacaan)

**Arab (Tanzil):** ٱلَّذِينَ ءَاتَيْنَٰهُمُ ٱلْكِتَٰبَ يَتْلُونَهُۥ حَقَّ تِلَاوَتِهِۦٓ أُو۟لَٰٓئِكَ يُؤْمِنُونَ بِهِۦ ۗ وَمَن يَكْفُرْ بِهِۦ فَأُو۟لَٰٓئِكَ هُمُ ٱلْخَٰسِرُونَ

**Transliterasi (Bimas):** *Allażīna ātaināhumul-kitāba yatlūnahū ḥaqqa tilāwatih(ī), ulā'ika yu'minūna bih(ī), wa may yakfur bihī fa ulā'ika humul-khāsirūn(a).*
Audit: *Allażīna* (ż = żāl, SKB 1987); *ā-taināhumul-kitāba* (ātaynāhum + al-kitāb tersambung); *tilāwatih(ī)* — jeda memakai (ī); *wa may yakfur* (wa + man + yakfur: nūn + yā', idgam → *may*); *fa ulā'ika* (fa + ulā'ika ditulis terpisah); *humul-khāsirūn(a)* (hum + al-khāsirūn tersambung).

**Terjemahan 2019 (Bimas langsung):** Orang-orang yang telah Kami beri kitab suci, mereka membacanya sebagaimana mestinya, itulah orang-orang yang beriman padanya. Siapa yang ingkar padanya, merekalah orang-orang yang rugi.

**Saheeh International:** Those to whom We have given the Book recite it with its true recital. They [are the ones who] believe in it. And whoever disbelieves in it - it is they who are the losers.

### §3.2 — QS 2:122 (peringatan nikmat diulangi; = 2:47)

**Arab (Tanzil):** يَٰبَنِىٓ إِسْرَٰٓءِيلَ ٱذْكُرُوا۟ نِعْمَتِىَ ٱلَّتِىٓ أَنْعَمْتُ عَلَيْكُمْ وَأَنِّى فَضَّلْتُكُمْ عَلَى ٱلْعَٰلَمِينَ

**Transliterasi (Bimas):** *Yā banī isrā'īlażkurū ni‘matiyal-latī an‘amtu ‘alaikum wa annī faḍḍaltukum ‘alal-‘ālamīn(a).*
Audit: ***isrā'īlażkurū*** (Isrā'īla + użkurū tersambung penuh; ż = żāl); ***ni‘matiyal-latī*** (ni‘mati + al-latī tersambung); *faḍḍaltukum* (ḍ = ḍād); *‘alal-‘ālamīn(a)* (‘alā + al-‘ālamīn tersambung; jeda memakai (a)).

**Terjemahan 2019 (Bimas langsung):** Wahai Bani Israil, ingatlah nikmat-Ku yang telah Aku anugerahkan kepadamu dan sesungguhnya Aku telah melebihkan kamu daripada semua umat di alam ini (pada masa itu).

**Saheeh International:** O Children of Israel, remember My favor which I have bestowed upon you and that I preferred you over the worlds.

### §3.3 — QS 2:123 (takutlah akan hari yang tiada penolong; ≈ 2:48)

**Arab (Tanzil):** وَٱتَّقُوا۟ يَوْمًا لَّا تَجْزِى نَفْسٌ عَن نَّفْسٍ شَيْـًٔا وَلَا يُقْبَلُ مِنْهَا عَدْلٌ وَلَا تَنفَعُهَا شَفَٰعَةٌ وَلَا هُمْ يُنصَرُونَ

**Transliterasi (Bimas):** *Wattaqū yaumal lā tajzī nafsun ‘an nafsin syai'aw wa lā yuqbalu minhā ‘adluw wa lā tanfa‘uhā syafā‘atuw wa lā hum yunṣarūn(a).*
Audit: ***yaumal lā*** (yawman + lā: tanwin + lām, idgam bilā ghunnah → *yaumal*); ***syai'aw***, ***‘adluw***, ***syafā‘atuw*** (tanwin + wāw, idgam → *-aw* / *-uw* — tiga asimilasi tanwin-wāw dalam satu ayat); *yunṣarūn(a)* — jeda memakai (a).

**Terjemahan 2019 (Bimas langsung):** Takutlah kamu pada hari (ketika) tidak seorang pun dapat menggantikan (membela) orang lain sedikit pun, tebusannya tidak diterima, syafaat tidak berguna baginya, dan mereka tidak akan ditolong.

**Saheeh International:** And fear a Day when no soul will suffice for another soul at all, and no compensation will be accepted from it, nor will any intercession benefit it, nor will they be aided.

### §3.4 — QS 2:124 (ujian Ibrahim; imam bagi manusia)

**Arab (Tanzil):** ۞ وَإِذِ ٱبْتَلَىٰٓ إِبْرَٰهِـۧمَ رَبُّهُۥ بِكَلِمَٰتٍ فَأَتَمَّهُنَّ ۖ قَالَ إِنِّى جَاعِلُكَ لِلنَّاسِ إِمَامًا ۖ قَالَ وَمِن ذُرِّيَّتِى ۖ قَالَ لَا يَنَالُ عَهْدِى ٱلظَّٰلِمِينَ

**Transliterasi (Bimas):** *Wa iżibtalā ibrāhīma rabbuhū bikalimātin fa atammahunn(a), qāla innī jā‘iluka lin-nāsi imāmā(n), qāla wa min żurriyyatī, qāla lā yanālu ‘ahdiẓ-ẓālimīn(a).*
Audit: ***Wa iżibtalā*** (wa + idh + ibtalā tersambung penuh; ż = żāl); *bikalimātin* (bi + kalimātin); *fa atammahunn(a)* (fa + atammahunna ditulis terpisah — bandingkan *wa iżibtalā* yang tersambung); *lin-nāsi* (li + an-nās, syamsiah); *wa min żurriyyatī* (min + dhurriyyatī ditulis terpisah — bandingkan *mim maqāmi* di 2:125); *‘ahdiẓ-ẓālimīn(a)* (ẓ = ẓā').

**Terjemahan 2019 (Bimas langsung):** (Ingatlah) ketika Ibrahim diuji Tuhannya dengan beberapa kalimat, lalu dia melaksanakannya dengan sempurna. Dia (Allah) berfirman, "Sesungguhnya Aku menjadikan engkau sebagai pemimpin bagi seluruh manusia." Dia (Ibrahim) berkata, "(Aku mohon juga) dari sebagian keturunanku." Allah berfirman, "(Doamu Aku kabulkan, tetapi) janji-Ku tidak berlaku bagi orang-orang zalim."

**Saheeh International:** And [mention, O Muḥammad], when Abraham was tried by his Lord with words [i.e., commands] and he fulfilled them. [Allāh] said, "Indeed, I will make you a leader for the people." [Abraham] said, "And of my descendants?" [Allāh] said, "My covenant does not include the wrongdoers."

### §3.5 — QS 2:125 (Ka'bah tempat berkumpul dan aman; Maqam Ibrahim)

**Arab (Tanzil):** وَإِذْ جَعَلْنَا ٱلْبَيْتَ مَثَابَةً لِّلنَّاسِ وَأَمْنًا وَٱتَّخِذُوا۟ مِن مَّقَامِ إِبْرَٰهِـۧمَ مُصَلًّى ۖ وَعَهِدْنَآ إِلَىٰٓ إِبْرَٰهِـۧمَ وَإِسْمَٰعِيلَ أَن طَهِّرَا بَيْتِىَ لِلطَّآئِفِينَ وَٱلْعَٰكِفِينَ وَٱلرُّكَّعِ ٱلسُّجُودِ

**Transliterasi (Bimas):** *Wa iż ja‘alnal-baita maṡābatal lin-nāsi wa amnā(n), wattakhiżū mim maqāmi ibrāhīma muṣallā(n), wa ‘ahidnā ilā ibrāhīma wa ismā‘īla an ṭahhirā baitiya liṭ-ṭā'ifīna  wal-‘ākifīna war-rukka‘is-sujūd(i).*
Audit: *ja‘alnal-baita* (ja‘alnā + al-bayt tersambung); ***maṡābatal lin-nāsi*** (maṡābatan + li: tanwin + lām → *maṡābatal*; ṡ = ṡā' — muncul di rentang ini); ***wattakhiżū mim maqāmi*** (wa + ittakhiżū → *wattakhiżū*; min + maqāmi → *mim*; ż = żāl); *muṣallā(n)* (ṣ = ṣād); ***liṭ-ṭā'ifīna  wal-‘ākifīna*** — **spasi ganda** sesudah *liṭ-ṭā'ifīna* (lihat D-94 — pertama kali spasi ganda muncul di Latin Bimas pada seri ini); ***war-rukka‘is-sujūd(i)*** (wa + ar-rukka‘ + as-sujūd tersambung penuh; jeda memakai (i)).

**Terjemahan 2019 (Bimas langsung):** (Ingatlah) ketika Kami menjadikan rumah itu (Ka‘bah) tempat berkumpul dan tempat yang aman bagi manusia. (Ingatlah ketika Aku katakan,) "Jadikanlah sebagian Maqam Ibrahim sebagai tempat salat." (Ingatlah ketika) Kami wasiatkan kepada Ibrahim dan Ismail, "Bersihkanlah rumah-Ku untuk orang-orang yang tawaf, yang iktikaf, serta yang rukuk dan sujud (salat)!"

**Saheeh International:** And [mention] when We made the House [i.e., the Kaʿbah] a place of return for the people and [a place of] security. And take, [O believers], from the standing place of Abraham a place of prayer. And We charged Abraham and Ishmael, [saying], "Purify My House for those who perform ṭawāf and those who are staying [there] for worship and those who bow and prostrate [in prayer]."

### §3.6 — Verifikasi teks Arab (byte-per-byte)

- **SHA-256 berkas Tanzil:** `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`
  (identik dengan nilai yang dikunci di standar dan dossier-dossier sebelumnya).
- **Hasil exact: True untuk kelima ayat** — teks §3.1–§3.5 di atas cocok persis dengan
  baris Tanzil `2|121|…` s.d. `2|125|…`, diverifikasi tim teks, tim anotasi, tim validasi,
  dan koordinator secara independen (koordinator: 5/5 MATCH, panjang karakter
  156/119/139/181/237).
- **Cek urutan syaddah/harakat (programatis):** 26 syaddah pada rentang ini (2:121 ×2,
  2:122 ×3, 2:123 ×3, 2:124 ×8, 2:125 ×10), semuanya berpola kanonik
  (huruf + syaddah + harakat), **0 pola tertukar**.

| Ayat | Panjang (karakter) | Tanpa spasi | Byte UTF-8 | SHA-256 teks ayat (penuh) |
|---|---|---|---|---|
| 2:121 | 156 | 141 | 297 | `e4335b4c06fbf2833695d442098c2a753790eb49c5605f3389662f27471efee5` |
| 2:122 | 119 | 109 | 228 | `985c1473e1dc1c23056354b159a347ab7faffcaf8ca6ebe028428faa68d24475` |
| 2:123 | 139 | 122 | 261 | `4079b527c4ff01d7b5206edc760a6bcdcfd746a2149808dc7abd695c20d9252b` |
| 2:124 | 181 | 159 | 340 | `d0216909e425250d9d6bcf35cd95e19e96135224b1fa97f59c79c8b8fee54ca4` |
| 2:125 | 237 | 215 | 452 | `1ce1d1489561af868b3c774839b4d9420fbbeed2df0cf3e4431b01b66f5e5a0c` |

### §3.7 — Hitungan token (segmentasi QAC vs Quran.com API v4)

| Ayat | QAC | Quran.com `words` (kata saja) | Quran.com `words` (termasuk penanda `end`) | Token spasi mentah Tanzil | Selisih QAC vs Quran.com (kata) |
|---|---|---|---|---|---|
| 2:121 | 15 | 15 | 16 | 16 | 0 |
| 2:122 | 11 | 11 | 12 | 11 | 0 |
| 2:123 | 18 | 18 | 19 | 18 | 0 |
| 2:124 | 19 | 19 | 20 | 23 | 0 |
| 2:125 | 22 | 22 | 23 | 23 | 0 |
| **Total 2:121–125** | **85** | **85** | **90** | **91** | **0** |

**Kumulatif Juz 1 s.d. 2:125 (basis QAC): 2.112 + 85 = 2.197 token.**

**Penjelasan selisih (bukan selisih segmentasi kata).** QAC vs Quran.com = 0; angka array
Quran.com yang lebih besar 1 per ayat hanyalah satu penanda `end` (simbol akhir ayat) per
ayat. Selisih token spasi mentah Tanzil vs QAC sepenuhnya dijelaskan oleh **tanda waqf
yang berdiri sebagai token spasi tersendiri** dan **tanda rub' ۞**: 2:121: 16 − 1 (ۗ) = 15;
2:122: 11 − 0 = 11; 2:123: 18 − 0 = 18; 2:124: 23 − 3 (ۖ ×3) − 1 (۞) = 19; 2:125:
23 − 1 (ۖ) = 22. **Tidak ada perbedaan segmentasi kata antara QAC dan Quran.com
di rentang ini.** Tidak ada selisih segmentasi jenis *yā ayyuhā* (2:21): *yābanī*
(2:122:1) satu token — dikonfirmasi langsung tim validasi dari halaman morfologi QAC
(VOC + N, akar b-n-y), sama seperti 2:47:1 (D-103); *wa-idhi* (2:124:1), *wa-idh*
(2:125:1), dan *fa-atammahunna* (2:124:6) masing-masing satu token.

**Bayna.co: 404** pada kelima ayat (dicek 2026-11-30) — tidak dapat menjadi saksi ketiga,
sama seperti rentang 2:81–120.

### §3.8 — Halaman mushaf, tanda waqf, dan codepoint khusus

#### Halaman Mushaf Madinah (DRAF sampai cek cetak — D-99)

| Ayat | Quran.com `page_number` | AlQuranCloud `page` | Keterangan |
|---|---|---|---|
| 2:121 | 19 | 19 | — |
| 2:122 | 19 | 19 | — |
| 2:123 | 19 | 19 | — |
| 2:124 | 19 | 19 | — |
| 2:125 | 19 | 19 | **Halaman 19 berakhir pada 2:126** (Quran.com: 2:126 hlm. 19, 2:127 hlm. 20; AlQuranCloud sepakat) |

Kedua saksi API sepakat (19 / 19 / 19 / 19 / 19); tetap DRAF sampai dicek ke cetakan
Mushaf Madinah. **Kelima ayat rentang ini seluruhnya di halaman 19** — halaman yang
dibuka 2:120 (dossier sebelumnya). Halaman 19 = 2:120–2:126; halaman 20 dibuka 2:127
(diverifikasi tim validasi via kedua API sesi ini).

#### Tanda waqf — Tanzil (Madinah) vs Bimas (Mushaf Standar Indonesia, baca langsung)

Arti tanda: ۖ U+06D6 *ṣalā* (boleh berhenti, melanjutkan lebih utama); ۗ U+06D7 *qalā*
(boleh melanjutkan, berhenti lebih utama); ۚ U+06DA *jīm* (berhenti atau lanjut sama
baik — **tidak muncul di rentang ini pada Tanzil maupun Bimas**); ۙ U+06D9 *lā* (jangan
berhenti — **tidak muncul di rentang ini**); ۘ U+06D8 *mīm* (waqf lāzim: harus berhenti —
**tidak muncul di rentang ini**); ࣖ U+08D6 — 'ain kecil, penanda akhir rukuk (hanya pada Bimas).

Arab Bimas (baca langsung, dari laman yang sama dengan §3.1–§3.5) — saksi ortografi kedua,
**bukan teks Utsmani Tanzil, tidak boleh disalin ke kolom Arab**:

- **2:121 Bimas:** اَلَّذِيْنَ اٰتَيْنٰهُمُ الْكِتٰبَ يَتْلُوْنَهٗ حَقَّ تِلَاوَتِهٖۗ اُولٰۤىِٕكَ يُؤْمِنُوْنَ بِهٖ ۗ وَمَنْ يَّكْفُرْ بِهٖ فَاُولٰۤىِٕكَ هُمُ الْخٰسِرُوْنَ ࣖ
- **2:122 Bimas:** يٰبَنِيْٓ اِسْرَاۤءِيْلَ اذْكُرُوْا نِعْمَتِيَ الَّتِيْٓ اَنْعَمْتُ عَلَيْكُمْ وَاَنِّيْ فَضَّلْتُكُمْ عَلَى الْعٰلَمِيْنَ
- **2:123 Bimas:** وَاتَّقُوْا يَوْمًا لَّا تَجْزِيْ نَفْسٌ عَنْ نَّفْسٍ شَيْـًٔا وَّلَا يُقْبَلُ مِنْهَا عَدْلٌ وَّلَا تَنْفَعُهَا شَفَاعَةٌ وَّلَا هُمْ يُنْصَرُوْنَ
- **2:124 Bimas:** ۞ وَاِذِ ابْتَلٰٓى اِبْرٰهٖمَ رَبُّهُٗ بِكَلِمٰتٍ فَاَتَمَّهُنَّ ۗ قَالَ اِنِّيْ جَاعِلُكَ لِلنَّاسِ اِمَامًا ۗ قَالَ وَمِنْ ذُرِّيَّتِيْ ۗ قَالَ لَا يَنَالُ عَهْدِى الظّٰلِمِيْنَ
- **2:125 Bimas:** وَاِذْ جَعَلْنَا الْبَيْتَ مَثَابَةً لِّلنَّاسِ وَاَمْنًاۗ وَاتَّخِذُوْا مِنْ مَّقَامِ اِبْرٰهٖمَ مُصَلًّىۗ  وَعَهِدْنَآ اِلٰٓى اِبْرٰهٖمَ وَاِسْمٰعِيْلَ اَنْ طَهِّرَا بَيْتِيَ لِلطَّاۤىِٕفِيْنَ وَالْعٰكِفِيْنَ وَالرُّكَّعِ السُّجُوْدِ

| Ayat | Tanzil (posisi) | Bimas (posisi) | Selisih |
|---|---|---|---|
| 2:121 | ۗ stl. *bihī* (ke-2, *yu'minūna bihī*) | ۗ menempel stl. *tilāwatihi*; ۗ stl. *bihī*; ࣖ akhir ayat | **Berbeda** — Bimas menambah ۗ stl. *tilāwatihi* |
| 2:122 | — (tanpa waqf) | — (tanpa waqf) | **Sama** |
| 2:123 | — (tanpa waqf) | — (tanpa waqf) | **Sama** |
| 2:124 | ۞ awal; ۖ stl. *fa-atammahunna*; ۖ stl. *imāman*; ۖ stl. *dhurriyyatī* | ۞ awal; ۗ stl. *fa-atammahunna*; ۗ stl. *imāman*; ۗ stl. *dhurriyyatī* | **Berbeda** — ۖ→ۗ ×3 |
| 2:125 | ۖ stl. *muṣallan* | ۗ menempel stl. *amnan*; ۗ menempel stl. *muṣallan* (spasi ganda sesudahnya) | **Berbeda** — Bimas menambah ۗ stl. *amnan*; ۖ→ۗ |

**Waqf berbeda pada 3 dari 5 ayat** (2:121, 2:124, 2:125; sama di 2:122 dan 2:123 — keduanya tanpa tanda waqf sama sekali di kedua sumber). Ini pertama kalinya sejak 2:81 ada ayat yang sama persis waqf-nya karena **kedua sumber sama-sama tanpa waqf**. Pola Bimas di rentang ini searah seperti sebelumnya: **Bimas tidak memakai ۖ (ṣalā) sama sekali** — keempat ۖ Tanzil (2:124 ×3, 2:125 ×1) diganti semua menjadi ۗ — ditambah **dua penambahan** ۗ yang tidak ada di Tanzil (2:121 stl. *tilāwatihi*, 2:125 stl. *amnan*). Bimas di rentang ini selalu "lebih berat" daripada Tanzil, tidak pernah lebih ringan. Kolom waqf prototipe harus per sumber; jangan samakan (D-95). Tanzil tanpa ۚ, ۘ, ۙ di rentang ini; Bimas juga tanpa ketiganya.

**Spasi ganda pada Bimas 2:125 (D-94):** Arab sesudah *muṣallan* ۗ ("ۗ  وَعَهِدْنَآ") **dan** Latin sesudah *liṭ-ṭā'ifīna* ("liṭ-ṭā'ifīna  wal-‘ākifīna"). Spasi ganda di Latin Bimas ini **pertama kali pada seri ini** (spasi ganda Arab sudah tercatat di 2:116 dan 2:118). Kemungkinan artefak penanda waqf pada sumber data Bimas; jangan salin spasi ganda ke prototipe tanpa cek tampilan laman.

**Tidak ada anomali U+06D5 di rentang ini:** Arab Bimas 2:121–125 tidak memuat U+06D5 (ARABIC LETTER AE) — pola "ە + tanda waqf" tetap 6 tempat di Surah 2 (2:10, 2:114, 2:219, 2:235, 2:255, 2:282).

#### Codepoint khusus per ayat (dihitung programatis dari berkas Tanzil)

| Codepoint | Nama (Unicode) | 2:121 | 2:122 | 2:123 | 2:124 | 2:125 | Total |
|---|---|---|---|---|---|---|---|
| U+0640 ـ | ARABIC TATWEEL | 0 | 0 | 1 (`شَيْـًٔا`) | 1 (`إِبْرَٰهِـۧمَ`) | 2 (`إِبْرَٰهِـۧمَ` ×2) | **4** |
| U+0670 ٰ | ARABIC LETTER SUPERSCRIPT ALEF (dagger alif) | 5 | 3 | 1 | 4 | 5 | **18** |
| U+0671 ٱ | ARABIC LETTER ALEF WASLA | 3 | 3 | 1 | 2 | 5 | **14** |
| U+0653 ٓ | ARABIC MADDAH ABOVE | 3 | 3 | 0 | 1 | 3 | **10** |
| U+0654 ٔ | ARABIC HAMZA ABOVE | 0 | 0 | 1 (`شَيْـًٔا`) | 0 | 0 | **1** |
| U+06DF ۟ | ARABIC SMALL HIGH ROUNDED ZERO (nol kecil) | 2 | 1 | 1 | 0 | 1 | **5** |
| U+06E5 ۥ | ARABIC SMALL WAW (ṣilah wāw) | 1 | 0 | 0 | 1 | 0 | **2** |
| U+06E6 ۦ | ARABIC SMALL YEH (ṣilah yā') | 3 | 0 | 0 | 0 | 0 | **3** |
| U+06E7 ۧ | ARABIC SMALL HIGH YEH | 0 | 0 | 0 | 1 (`إِبْرَٰهِـۧمَ`) | 2 (`إِبْرَٰهِـۧمَ` ×2) | **3** |
| U+06D6 ۖ | waqf *ṣalā* | 0 | 0 | 0 | 3 | 1 | **4** |
| U+06D7 ۗ | waqf *qalā* | 1 | 0 | 0 | 0 | 0 | **1** |
| U+06DA ۚ | waqf *jīm* | 0 | 0 | 0 | 0 | 0 | **0** |
| U+06D8 ۘ | waqf *lāzim* | 0 | 0 | 0 | 0 | 0 | **0** |
| U+06D9 ۙ | waqf *lā* | 0 | 0 | 0 | 0 | 0 | **0** |
| U+06DE ۞ | ARABIC START OF RUB EL HIZB | 0 | 0 | 0 | 1 | 0 | **1** |
| U+06DD ۝ | END OF AYAH | 0 di seluruh berkas | — | — | — | — | — |

**Deret tatweel antar-rentang** (20 rentang, 2:26–30 s.d. 2:121–125) kini **0/4/1/1/1/0/0/5/0/1/0/1/1/1/0/1/1/1/2/4** — rentang ini menyumbang **4**, terbanyak dalam satu rentang sejak 2:41–45 (5). Keempat tatweel rentang ini melekat pada hamzah: *shay'an* (2:123) dan *Ibrāhīm* (2:124 ×1, 2:125 ×2) — tatweel + U+06E7 (small high yeh) pada *Ibrāhīm*, tatweel + U+0654 (hamzah atas) pada *shay'an*.

**Tidak ada codepoint baru di rentang ini** (Tanzil): perbandingan programatis himpunan codepoint 2:121–125 terhadap 2:1–120 menghasilkan himpunan kosong. U+06E7 (2:124, 2:125) dan U+06E6 (2:121) sudah ada sebelumnya di 2:1–120.
**Tidak ada** di rentang ini (Tanzil): U+06DA (waqf *jīm*), U+06D8 (waqf *lāzim*), U+06D9 (waqf *lā*), U+06DB (muʿānaqah), U+06DC/U+06EC/U+06ED (ligatur ṣilah), U+06E2 (mīm kecil), U+08F0–U+08F2 (tanwin terbuka), saktah, sajdah, 'ain kecil U+08D6 (penanda rukuk hanya ada pada Bimas).

**Perbedaan encoding Bimas vs Tanzil (di luar waqf, §8.2 — D-96):** Bimas memakai **U+0656 ARABIC SUBSCRIPT ALEF (×6)** — **kemunculan pertama U+0656 pada bacaan Bimas seri ini** (0 di 2:116–120): ṣilah yā' pada 2:121 (`تِلَاوَتِهٖ`, `بِهٖ` ×2 — persis menggantikan U+06E6 Tanzil ×3) dan pada *Ibrāhīm* 2:124–125 (`اِبْرٰهٖمَ` ×3 — menggantikan tatweel + U+06E7 Tanzil). Ṣilah waw Bimas memakai U+0657 ARABIC INVERTED DAMMA (×2: `يَتْلُوْنَهٗ` 2:121, `رَبُّهُٗ` 2:124 — menggantikan U+06E5 Tanzil ×2). Bimas memakai dagger alif U+0670 **lebih sedikit** dari Tanzil di rentang ini (17 vs 18 — pertama kalinya Bimas di bawah Tanzil); tidak memakai waslah U+0671 sama sekali (diganti alif biasa, 0 vs 14 Tanzil); memakai U+0655 ARABIC HAMZA BELOW (×3: `اُولٰۤىِٕكَ` ×2 di 2:121, `لِلطَّاۤىِٕفِيْنَ` di 2:125) dan U+06E4 ARABIC SMALL HIGH MADDA (×4: `اُولٰۤىِٕكَ` ×2 di 2:121, `اِسْرَاۤءِيْلَ` di 2:122, `لِلطَّاۤىِٕفِيْنَ` di 2:125) sebagai pengganti maddah U+0653; dan **menghilangkan tatweel** pada *Ibrāhīm* (×3, 2:124–125) tetapi **mempertahankan tatweel** pada *shay'an* 2:123 (sama seperti pola 2:118/2:119 pada dossier sebelumnya). Ini perbedaan encoding antar-sumber, bukan perbedaan teks; kolom Arab prototipe tetap Tanzil.

Catatan rendering antar-sumber (D-100/D-101): `text_uthmani` Quran.com API **tidak identik** dengan Tanzil pada kelima ayat (0/5), tetapi selisihnya hanya satu pola: Quran.com **menyisipkan satu tatweel U+0640 sebelum dagger alif** di tiap kemunculan pola ini — total **12 sisipan, terbanyak dalam satu rentang sejauh ini** (sebelumnya 9 pada 2:111–115 dan 2:116–120; diverifikasi tim validasi: 2:121 ×5, 2:122 ×2, 2:123 ×1, 2:124 ×2, 2:125 ×2). Itu perbedaan rendering/font Quran.com, bukan perbedaan teks; kolom Arab prototipe tetap memakai berkas Tanzil apa adanya.
AlQuranCloud `quran-uthmani` (edisi eksplisit) **IDENTIK dengan Tanzil pada 2:121 dan 2:122** (2/5 — pertama kalinya ada ayat yang identik dalam satu rentang; diverifikasi tim validasi) dan berbeda pada 2:123–125: tanwin terbuka dikodekan sebagai tanwin biasa + U+06ED ARABIC SMALL LOW MEEM (ۭ) (2:123 ×4, 2:124 ×1, 2:125 ×3), mīm kecil U+06E2 (ۢ) ×1 pada 2:123 dan ×1 pada 2:124, dan ejaan *Ibrāhīm* dengan U+06E6 tanpa tatweel (×1 di 2:124, ×2 di 2:125) vs Tanzil (tatweel + U+06E7). **Waqf AQC sama persis dengan Tanzil pada 5/5 ayat** di rentang ini (termasuk ۞ di 2:124). Jangan pakai AlQuranCloud sebagai saksi teks Arab (D-101). **Peringatan (D-138):** endpoint AlQuranCloud tanpa edisi kini mengembalikan edisi `quran-uthmani-quran-academy` (berbeda pada 5/5 ayat) — tim berikutnya wajib memakai edisi `quran-uthmani` eksplisit untuk perbandingan ini.

### §3.9 — Paralelisme / redaksi — diperiksa kata-per-kata dari berkas Tanzil

Normalisasi: harakat dihapus, ٱ/أ/إ/آ→ا, ى→ي, dagger alif (U+0670)→ا kecuali sesudah
alif maksura (dihapus), tatweel dan tanda waqf/rub' dihapus. Pencarian se-Qur'an
dilakukan programatis atas berkas Tanzil yang sama (bukan dari ingatan).

**Dalam rentang 2:121–125 — irisan kata antar-ayat (ternormalisasi):**
- 2:121 ∩ 2:122: **irisan kosong**.
- 2:121 ∩ 2:123: hanya *hum*.
- 2:121 ∩ 2:124: hanya *wa-man* (satu token gabungan wāw + *man*).
- 2:121 ∩ 2:125: **irisan kosong**.
- 2:122 ∩ 2:123, 2:122 ∩ 2:124, 2:122 ∩ 2:125: **irisan kosong**.
- 2:123 ∩ 2:124: hanya *lā*.
- 2:123 ∩ 2:125: **irisan kosong**.
- 2:124 ∩ 2:125: *Ibrāhīm*, *li-l-nās*, *wa-idh* (3 kata — satu-satunya irisan substansial rentang ini: dua ayat pembuka kisah Ibrahim).
- **Rentang ini nyaris tanpa tumpang-tindih leksikal antar-ayat** — seperti 2:111–115 dan 2:116–120. Yang mengikat 2:121–125 adalah tema (Ahl al-Kitab → seruan Bani Israil → Hari Akhir → kisah Ibrahim), bukan frasa berulang; satu-satunya jembatan leksikal kuat adalah *Ibrāhīm* antara 2:124 dan 2:125.

**Paralelisme dengan ayat lain:**

- **2:121 — *alladhīna ātaynāhum al-kitāb*.** Frasa ini muncul juga di **2:146, 6:20, 6:89, 28:52** (5 tempat). *Yatlu nahu ḥaqqa tilāwatihi* **hanya di 2:121** di seluruh Qur'an. *Ulā'ika yu'minūna bihi* muncul juga di **11:17** (hanya dua tempat ini). *Wa man yakfur bihi fa-ulā'ika hum al-khāsirūn* **hanya di 2:121**.
- **2:122 — SELURUH AYAT identik dengan 2:47.** Teks Tanzil 2:122 **byte-per-byte sama** dengan 2:47. Pencarian programatis atas ayat-ayat ternormalisasi 2:1–125 menunjukkan **inilah satu-satunya pasangan ayat yang identik utuh** dalam 2:1–125 (D-103) — diverifikasi ulang tim validasi atas teks mentah (satu-satunya pasangan identik dalam 2:1–125). Frasa *yā banī Isrā'īl* sendiri tentu muncul di banyak tempat, tetapi ayat utuh ini hanya di 2:47 dan 2:122. Terjemahan 2019 keduanya identik kata-per-kata (silang-cek ke dossier 2:46–50, §9.6).
- **2:123 — pasangan dekat 2:48.** Delapan kata pembuka *ittaqū yawman lā tajzī nafsun 'an nafsin shay'an* sama persis di **2:48 dan 2:123** (hanya dua tempat ini; diverifikasi tim validasi). Lanjutannya berbeda: 2:48: *wa lā yuqbalu minhā shafā'atun wa lā yu'khadhu minhā 'adlun wa lā hum yunṣarūn*; 2:123: *wa lā yuqbalu minhā 'adlun wa lā tanfa'uhā shafā'atun wa lā hum yunṣarūn* — 2:123 mendahulukan *'adl*, memakai *tanfa'uhā shafā'ah* sebagai ganti *yu'khadhu minhā 'adl*. *Wa lā yuqbalu minhā 'adl* **hanya di 2:123**; *wa lā tanfa'uhā shafā'ah* **hanya di 2:123**.
- **2:124 — *wa idh ibtalā Ibrāhīma rabbuhu bi-kalimāt*.** Frasa ini **hanya di 2:124** di seluruh Qur'an. *Innī jā'iluka li-l-nāsi imāman* hanya di 2:124. *Qāla wa min dhurriyyatī* hanya di 2:124. *Qāla lā yanālu 'ahdī al-ẓālimīn* hanya di 2:124.
- **2:125 — *wa idh ja'alnā al-bayta mathābatan li-l-nāsi wa-amnan*.** Frasa ini **hanya di 2:125** di seluruh Qur'an. *Wattakhidhū min maqāmi Ibrāhīma muṣallan* hanya di 2:125. *Wa 'ahidnā ilā Ibrāhīma wa-Ismā'īl* hanya di 2:125. *An ṭahhirā baytiya li-l-ṭā'ifīna wa-l-'ākifīna wa-l-rukka' al-sujūd* hanya di 2:125.
- **Hapax dan frasa unik dalam 2:1–125 (ternormalisasi, kata yang hanya muncul sekali dalam 2:1–125):** 2:121: *ātaynāhum*, *yatlu nahu*, *ḥaqq*, *tilāwatihi*; 2:122: **tidak ada** (seluruh kata sudah muncul di 2:47 — konsekuensi pengulangan ayat utuh); 2:123: *tanfa'uhā*; 2:124: *ibtalā*, *bi-kalimāt*, *fa-atammahunna*, *jā'iluka*, *imāman*, *dhurriyyatī*, *yanālu*, *'ahdī*; 2:125: *ja'alnā*, *al-bayt*, *mathābatan*, *wa-amnan*, *wattakhidhū*, *maqām*, *muṣallan*, *wa-'ahidnā*, *wa-Ismā'īl*, *ṭahhirā*, *baytiya*, *li-l-ṭā'ifīn*, *wa-l-'ākifīn*, *wa-l-rukka'*, *al-sujūd*. (Kata *al-bayt* dan *baytiya* di 2:125 perlu dicatat: keduanya baru muncul di sini dalam 2:1–125 — tidak ada bentuk *bayt*/*buyūt* sebelumnya dalam rentang itu, terverifikasi programatis.)

### §3.10 — Batas rukuk dan rub'

| Ayat | AlQuranCloud `ruku` | Quran.com `ruku_number` | `hizbQuarter` | Keterangan |
|---|---|---|---|---|
| 2:121 | 15 | 15 | 7 | Rukuk 15 — **berakhir di sini** |
| 2:122 | 16 | 16 | 7 | Rukuk 16 — **mulai di sini** |
| 2:123 | 16 | 16 | 7 | Rukuk 16 |
| 2:124 | 16 | 16 | 8 | Rukuk 16; **rub' ke-4 hizb 2 dibuka di sini** |
| 2:125 | 16 | 16 | 8 | Rukuk 16 |

- **Rukuk 15 = 2:113–2:121, BERAKHIR dalam rentang ini (di 2:121).** Tiga saksi: (1) Bimas: 'ain kecil U+08D6 sebagai token mandiri sesudah blok `ayat-121` (dibaca langsung sesi ini) — 'ain kecil Bimas di Surah 2 sebelumnya ada di 2:112 (akhir rukuk 14), lalu berikutnya 2:121. (2) Quran.com: `ruku_number` 15 untuk 2:121, 16 mulai 2:122. (3) AlQuranCloud: `ruku` 15 untuk 2:121, 16 untuk 2:122. Jadi **rukuk 15 berakhir di 2:121** dan **rukuk 16 mulai di 2:122**. Cek ke cetakan Mushaf tetap DRAF (D-97). Tim validasi memverifikasi ulang sesi ini: pindaian laman Bimas menunjukkan 'ain kecil sesudah blok 2:121 lalu berikutnya sesudah blok 2:129 — konsisten.
- **Rukuk 16 = 2:122–2:129** (tambahan di luar rentang, terverifikasi sesi ini): Bimas 'ain kecil berikutnya sesudah 2:129; Quran.com `ruku_number` 16 untuk 2:129, 17 mulai 2:130; AlQuranCloud sama (`ruku` 16 untuk 2:129, 17 untuk 2:130). Diverifikasi ulang tim validasi via kedua API sesi ini.
- **Rub' ke-4 hizb 2 dibuka di 2:124** — baris Tanzil `2|124|…` diawali ۞ (diverifikasi programatis sesi ini); Quran.com beralih `rub_el_hizb_number` 7 → 8 pada 2:124; AlQuranCloud beralih `hizbQuarter` 7 → 8 pada 2:124. Konsisten dengan daftar ۞ Surah 2 (2:26, 2:44, 2:60, 2:75, 2:92, 2:106, **2:124**).
- Tidak ada sajdah (`sajdah_number` null pada kelima ayat, Quran.com; `sajdah` null, AlQuranCloud).

### §3.11 — Perbandingan redaksi: 2019 vs pra-2019 vs Quran.com resource 33

Resource 33 diperlakukan sebagai **redaksi ketiga**, bukan saksi 2019 dan bukan redaksi
lama (D-105). Teks R33 diambil langsung dari API pada 2026-11-30. Teks pra-2019 dari
AlQuranCloud `id.indonesian` (diambil langsung 2026-11-30) — DRAF sampai cek cetakan
edisi lama (D-91). Tidak ada artefak soft hyphen U+00AD pada R33 rentang ini (0/5 ayat —
berbeda dengan 2:119 pada dossier sebelumnya). Terjemahan Inggris Saheeh pada §3.1–§3.5
memuat penanda catatan kaki Quran.com (`<sup foot_note=…>`) pada 2:121, 2:123, dan 2:125 —
itu catatan kaki Quran.com atas Saheeh, **bukan** bagian terjemahan dan **bukan** catatan
kaki Kemenag (D-98).

**2:121**
- R33: "Orang-orang yang telah Kami beri Kitab, mereka membacanya sebagaimana mestinya, mereka itulah yang beriman kepadanya. Dan barang siapa ingkar kepadanya, mereka itulah orang-orang yang rugi."
- 2019 (Bimas langsung): "Orang-orang yang telah Kami beri kitab suci, mereka membacanya sebagaimana mestinya, itulah orang-orang yang beriman padanya. Siapa yang ingkar padanya, merekalah orang-orang yang rugi."
- Beda 2019 vs R33: "Kitab" → **"kitab suci"**; "mereka itulah yang beriman kepadanya" → "itulah orang-orang yang beriman padanya"; "Dan barang siapa ingkar kepadanya, mereka itulah orang-orang yang rugi" → "Siapa yang ingkar padanya, merekalah orang-orang yang rugi".
- Pra-2019: "Orang-orang yang telah Kami berikan Al Kitab kepadanya, mereka membacanya dengan bacaan yang sebenarnya, mereka itu beriman kepadanya. Dan barangsiapa yang ingkar kepadanya, maka mereka itulah orang-orang yang rugi."
- Beda 2019 vs pra-2019: "Kami berikan Al Kitab kepadanya" → "Kami beri kitab suci"; "dengan bacaan yang sebenarnya" → "sebagaimana mestinya"; "mereka itu beriman kepadanya" → "itulah orang-orang yang beriman padanya"; "Dan barangsiapa … maka mereka itulah" → "Siapa … merekalah".
- **Catatan diagnostik:** pada "sebagaimana mestinya" ini, 2019 sejalan dengan R33 melawan pra-2019 ("dengan bacaan yang sebenarnya"); pada "kitab suci" ini, 2019 menyimpang dari R33 ("Kitab") DAN pra-2019 ("Al Kitab").

**2:122**
- R33: "Wahai Bani Israil! Ingatlah nikmat-Ku yang telah Aku berikan kepadamu dan Aku telah melebihkan kamu dari semua umat yang lain di alam ini (pada masa itu)."
- 2019 (Bimas langsung): "Wahai Bani Israil, ingatlah nikmat-Ku yang telah Aku anugerahkan kepadamu dan sesungguhnya Aku telah melebihkan kamu daripada semua umat di alam ini (pada masa itu)."
- Beda 2019 vs R33: "Bani Israil!" → "Bani Israil,"; "yang telah Aku berikan kepadamu" → **"yang telah Aku anugerahkan kepadamu"**; "dan Aku telah melebihkan kamu dari semua umat yang lain" → "dan sesungguhnya Aku telah melebihkan kamu daripada semua umat".
- Pra-2019: "Hai Bani Israil, ingatlah akan nikmat-Ku yang telah Ku-anugerahkan kepadamu dan Aku telah melabihkan kamu atas segala umat."
- Beda 2019 vs pra-2019: "Hai" → "Wahai"; "ingatlah akan nikmat-Ku yang telah Ku-anugerahkan" → "ingatlah nikmat-Ku yang telah Aku anugerahkan"; "Aku telah melabihkan kamu atas segala umat" → "sesungguhnya Aku telah melebihkan kamu daripada semua umat di alam ini (pada masa itu)".
- **Catatan diagnostik:** pada "Aku anugerahkan" ini, 2019 sejalan dengan pra-2019 melawan R33 ("Aku berikan"); "(pada masa itu)" ada di 2019 dan R33, absen di pra-2019. Terjemahan 2019 untuk 2:122 ini **identik kata-per-kata dengan terjemahan 2:47** pada dossier 2:46–50 (silang-cek tim validasi, §9.6) — konsisten dengan Arab keduanya yang identik.

**2:123**
- R33: "Dan takutlah kamu pada hari, (ketika) tidak seorangpun dapat menggantikan (membela) orang lain sedikit pun, tebusan tidak diterima, bantuan tidak berguna baginya, dan mereka tidak akan ditolong."
- 2019 (Bimas langsung): "Takutlah kamu pada hari (ketika) tidak seorang pun dapat menggantikan (membela) orang lain sedikit pun, tebusannya tidak diterima, syafaat tidak berguna baginya, dan mereka tidak akan ditolong."
- Beda 2019 vs R33: "Dan takutlah kamu pada hari," → "Takutlah kamu pada hari"; "tidak seorangpun" → "tidak seorang pun"; "tebusan tidak diterima, bantuan tidak berguna baginya" → **"tebusannya tidak diterima, syafaat tidak berguna baginya"**.
- Pra-2019: "Dan takutlah kamu kepada suatu hari di waktu seseorang tidak dapat menggantikan seseorang lain sedikitpun dan tidak akan diterima suatu tebusan daripadanya dan tidak akan memberi manfaat sesuatu syafa'at kepadanya dan tidak (pula) mereka akan ditolong."
- Beda 2019 vs pra-2019: "kepada suatu hari di waktu seseorang tidak dapat menggantikan seseorang lain sedikitpun" → "pada hari (ketika) tidak seorang pun dapat menggantikan (membela) orang lain sedikit pun"; "tidak akan diterima suatu tebusan daripadanya" → "tebusannya tidak diterima"; "tidak akan memberi manfaat sesuatu syafa'at kepadanya" → "syafaat tidak berguna baginya".
- **Catatan diagnostik:** pada "(membela)" ini, 2019 sejalan dengan R33 melawan pra-2019 (tanpa sisipan); pada "syafaat tidak berguna baginya" ini, 2019 sejalan dengan pra-2019 ("syafa'at") melawan R33 ("bantuan tidak berguna baginya") — R33 di sini lebih jauh dari keduanya.

**2:124**
- R33: "Dan (ingatlah), ketika Ibrahim diuji Tuhannya dengan beberapa kalimat, lalu dia melaksanakannya dengan sempurna. Dia (Allah) berfirman, "Sesungguhnya Aku menjadikan engkau sebagai pemimpin bagi seluruh manusia." Dia (Ibrahim) berkata, "Dan (juga) dari anak cucuku?" Allah berfirman, "(Benar, tetapi) janji-Ku tidak berlaku bagi orang-orang zalim.""
- 2019 (Bimas langsung): "(Ingatlah) ketika Ibrahim diuji Tuhannya dengan beberapa kalimat, lalu dia melaksanakannya dengan sempurna. Dia (Allah) berfirman, "Sesungguhnya Aku menjadikan engkau sebagai pemimpin bagi seluruh manusia." Dia (Ibrahim) berkata, "(Aku mohon juga) dari sebagian keturunanku." Allah berfirman, "(Doamu Aku kabulkan, tetapi) janji-Ku tidak berlaku bagi orang-orang zalim.""
- Beda 2019 vs R33: "Dan (ingatlah), ketika" → "(Ingatlah) ketika"; "Dan (juga) dari anak cucuku?" → **"(Aku mohon juga) dari sebagian keturunanku."**; "(Benar, tetapi)" → **"(Doamu Aku kabulkan, tetapi)"**.
- Pra-2019: "Dan (ingatlah), ketika Ibrahim diuji Tuhannya dengan beberapa kalimat (perintah dan larangan), lalu Ibrahim menunaikannya. Allah berfirman: "Sesungguhnya Aku akan menjadikanmu imam bagi seluruh manusia". Ibrahim berkata: "(Dan saya mohon juga) dari keturunanku". Allah berfirman: "Janji-Ku (ini) tidak mengenai orang yang zalim"."
- Beda 2019 vs pra-2019: "(perintah dan larangan)" dibuang; "lalu Ibrahim menunaikannya" → "lalu dia melaksanakannya dengan sempurna"; "Aku akan menjadikanmu imam" → **"Aku menjadikan engkau sebagai pemimpin"**; "(Dan saya mohon juga) dari keturunanku" → "(Aku mohon juga) dari sebagian keturunanku."; "Janji-Ku (ini) tidak mengenai orang yang zalim" → "(Doamu Aku kabulkan, tetapi) janji-Ku tidak berlaku bagi orang-orang zalim."
- **Catatan diagnostik:** pada "sebagai pemimpin bagi seluruh manusia" ini, 2019 sejalan dengan R33 melawan pra-2019 ("imam"); pada "dengan sempurna" ini, 2019 sejalan dengan R33 melawan pra-2019 ("menunaikannya" tanpa "dengan sempurna").

**2:125**
- R33: "Dan (ingatlah), ketika Kami menjadikan rumah (Ka'bah) tempat berkumpul dan tempat yang aman bagi manusia. Dan jadikanlah maqam Ibrahim itu tempat salat. Dan telah Kami perintahkan kepada Ibrahim dan Ismail, "Bersihkanlah rumah-Ku untuk orang-orang yang tawaf, orang yang itikaf, orang yang rukuk dan orang yang sujud!""
- 2019 (Bimas langsung): "(Ingatlah) ketika Kami menjadikan rumah itu (Ka‘bah) tempat berkumpul dan tempat yang aman bagi manusia. (Ingatlah ketika Aku katakan,) "Jadikanlah sebagian Maqam Ibrahim sebagai tempat salat." (Ingatlah ketika) Kami wasiatkan kepada Ibrahim dan Ismail, "Bersihkanlah rumah-Ku untuk orang-orang yang tawaf, yang iktikaf, serta yang rukuk dan sujud (salat)!""
- Beda 2019 vs R33: "Dan (ingatlah), ketika Kami menjadikan rumah (Ka'bah)" → "(Ingatlah) ketika Kami menjadikan rumah itu (Ka‘bah)"; "Dan jadikanlah maqam Ibrahim itu tempat salat" → "(Ingatlah ketika Aku katakan,) "Jadikanlah sebagian Maqam Ibrahim sebagai tempat salat.""; "Dan telah Kami perintahkan" → **"(Ingatlah ketika) Kami wasiatkan"**; "orang yang itikaf, orang yang rukuk dan orang yang sujud!" → "yang iktikaf, serta yang rukuk dan sujud (salat)!".
- Pra-2019: "Dan (ingatlah), ketika Kami menjadikan rumah itu (Baitullah) tempat berkumpul bagi manusia dan tempat yang aman. Dan jadikanlah sebahagian maqam Ibrahim tempat shalat. Dan telah Kami perintahkan kepada Ibrahim dan Ismail: "Bersihkanlah rumah-Ku untuk orang-orang yang thawaf, yang i'tikaf, yang ruku' dan yang sujud"."
- Beda 2019 vs pra-2019: "(Baitullah)" → "(Ka‘bah)"; "tempat berkumpul bagi manusia dan tempat yang aman" → "tempat berkumpul dan tempat yang aman bagi manusia"; "sebahagian maqam Ibrahim tempat shalat" → "sebagian Maqam Ibrahim sebagai tempat salat"; "telah Kami perintahkan" → "Kami wasiatkan"; "thawaf … i'tikaf … ruku' … sujud" → "tawaf … iktikaf … rukuk dan sujud (salat)".
- **Catatan diagnostik:** pada "(Ka‘bah)" ini, 2019 sejalan dengan R33 melawan pra-2019 ("(Baitullah)"); pada "sebagian Maqam Ibrahim" ini, 2019 sejalan dengan pra-2019 ("sebahagian") melawan R33 ("maqam Ibrahim itu" tanpa "sebagian"); "Kami wasiatkan" adalah pilihan 2019 yang khas (R33 + pra-2019 "telah Kami perintahkan"). Penanda `<sup foot_note=134996>1</sup>` pada R33 adalah catatan kaki Quran.com atas R33, bukan catatan kaki Kemenag.

**Sisipan kurung penjelas dalam terjemahan 2019 (D-102)** — dicatat sebagai sisipan
penjelas/tafsir, bukan terjemahan harfiah: "(pada masa itu)" (2:122); "(membela)" (2:123);
"(Allah)", "(Ibrahim)", "(Aku mohon juga)", "(Doamu Aku kabulkan, tetapi)" (2:124);
"(Ka‘bah)", "(Ingatlah ketika Aku katakan,)", "(Ingatlah ketika)", "(salat)" (2:125).

**Catatan kaki Kemenag 2019 di rentang ini — SATU (no. 37, di 2:125) — ISI TERBACA (D-92, D-129, DIPUTUSKAN).**
- **Satu-satunya catatan kaki pada rentang ini adalah no. 37 pada 2:125.** Pada HTML laman Bimas,
  tombol catatan kaki (`<button class="bi-footnote-ref" title="Catatan Kaki #37">37</button>`)
  tampak pada paragraf terjemahan 2:125, tepat sesudah frasa "Maqam Ibrahim". Tidak ada tombol
  catatan kaki pada paragraf terjemahan 2:121, 2:122, 2:123, dan 2:124.
- **Penomoran terkonfirmasi berurutan:** no. 36 (2:115) → **tidak ada catatan kaki di 2:116–124**
  → **no. 37 (2:125)** → no. 38 (2:129). Jeda 2:115 → 2:125 (10 ayat) sama dengan jeda yang
  dicatat dossier sebelumnya; jeda terpanjang antar-catatan-kaki sejauh ini di Juz 1 tetap
  2:67 → 2:102 (35 ayat).
- **Isi no. 37 — TERBACA DARI BIMAS LANGSUNG (koreksi validasi atas klaim tim teks).**
  Tim teks menyatakan isi belum terbaca karena field `footnotes` bernilai `$undefined`
  di payload RSC laman. Tim validasi memeriksa ulang payload laman Bimas yang sama
  (1.081.605 byte) dan menemukan daftar `footnotes` memuat teks untuk no. 4 s.d. 82 —
  termasuk no. 37: **"Maqam Ibrahim adalah tempat beliau berdiri saat membangun Ka'bah.
  Namun, ada juga yang memahaminya sebagai Masjidilharam secara umum, sebagaimana ada
  juga yang memahaminya sebagai tempat beliau pernah salat."** Teks ini kata-per-kata
  sama dengan bacaan litequran.net yang dilaporkan tim tafsir — sehingga bacaan
  litequran itu **terkonfirmasi oleh bacaan langsung Bimas**. Butir isi D-52 dossier
  2:116–120 **TERTUTUP**. Yang `$undefined` (559 kemunculan) adalah field lain pada
  payload RSC, bukan daftar isi catatan kaki.
- Pencarian seluruh tombol catatan kaki laman: no. 4 s.d. 82 (79 tombol pada HTML tampak —
  sama seperti dossier sebelumnya).

## §4 — Anotasi kata

Sumber morfologi utama: QAC Leeds, halaman word-by-word dan `wordmorphology.jsp` per
lokus. Kolom transliterasi memakai gaya QAC, bukan SKB 1987 Bimas — mengikuti konvensi
seri. Status di bawah adalah status **setelah koreksi tim validasi**: tim validasi
membuka ulang kelima lokus 2:124 yang gagal pada sesi anotasi — 2:124:4 dan 2:124:9
berisi dan naik ke TERVALIDASI tingkat token; 2:124:7, 12, 15 tetap gagal dan tetap
DRAF tingkat token (D-107).
Cakupan verifikasi morfologi: tim anotasi membuka 51 halaman `wordmorphology.jsp`
berisi (49 lokus berkonten + 2 lokus ẓarf), 5 halaman 2:124 gagal dan tidak diulang
(D-107, kini sebagian tertutup oleh validasi), **24 lokus fungsi** diklasifikasi dari
label POS halaman word-by-word QAC (HTTP 200) — **KOREKSI VALIDASI: 24, bukan 26**
seperti ringkasan anotasi (D-137) — dan 5 lokus nama diri tidak dibuka halamannya
(nama diri tidak diberi akar buatan). Total lintas sesi: 53 lokus berisi + 3 gagal +
24 dari label POS + 5 nama diri = 85 (D-139).

### §4.1 — QS 2:121 (15 token; 8 berkonten + 7 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| ٱلَّذِينَ | alladhīna | 2:121:1 | — (REL) | orang-orang yang (ism mawṣūl jamak) | fungsi, tanpa akar |
| ءَاتَيْنَٰهُمُ | ātaynāhumu | 2:121:2 | ʾ-t-y | Kami telah berikan kepada mereka (māḍī bentuk IV, 1mp + ḍamīr fāʿil + ḍamīr mafʿūl 3mp) | TERVALIDASI (sesi ini) |
| ٱلْكِتَٰبَ | l-kitāba | 2:121:3 | k-t-b | Kitab (itu) (manṣūb) | TERVALIDASI (sesi ini) |
| يَتْلُونَهُۥ | yatlūnahu | 2:121:4 | t-l-w | mereka membacanya (muḍāriʿ 3mp marfūʿ + ḍamīr fāʿil + ḍamīr mafʿūl 3ms) | TERVALIDASI (sesi ini) |
| حَقَّ | ḥaqqa | 2:121:5 | ḥ-q-q | (dengan) sebenar-benar (manṣūb) | TERVALIDASI (sesi ini) |
| تِلَاوَتِهِۦٓ | tilāwatihi | 2:121:6 | t-l-w | bacaannya (maṣdar, majrūr; + ḍamīr 3ms) | TERVALIDASI (sesi ini) |
| أُو۟لَٰٓئِكَ | ulāika | 2:121:7 | — (DEM) | mereka itulah (ism isyārah jamak) | fungsi, tanpa akar |
| يُؤْمِنُونَ | yu'minūna | 2:121:8 | ʾ-m-n | (mereka) beriman (muḍāriʿ bentuk IV, 3mp marfūʿ + ḍamīr fāʿil) | TERVALIDASI (sesi ini) |
| بِهِۦ | bihi | 2:121:9 | — (P + PRON) | kepadanya (*bi* + ḍamīr 3ms) | fungsi, tanpa akar |
| وَمَن | waman | 2:121:10 | — (REM + COND) | dan barangsiapa (wāw + ism sharṭ) | fungsi, tanpa akar |
| يَكْفُرْ | yakfur | 2:121:11 | k-f-r | (dia) kufur/ingkar (muḍāriʿ 3ms majzūm) | TERVALIDASI (sesi ini) |
| بِهِۦ | bihi | 2:121:12 | — (P + PRON) | kepadanya (*bi* + ḍamīr 3ms) | fungsi, tanpa akar |
| فَأُو۟لَٰٓئِكَ | fa-ulāika | 2:121:13 | — (RSLT + DEM) | maka mereka itulah (*fa* + ism isyārah) | fungsi, tanpa akar |
| هُمُ | humu | 2:121:14 | — (PRON) | mereka (ḍamīr munfaṣil 3mp) | fungsi, tanpa akar |
| ٱلْخَٰسِرُونَ | l-khāsirūna | 2:121:15 | kh-s-r | orang-orang yang rugi (ism fāʿil jamak, marfūʿ) | TERVALIDASI (sesi ini) |

### §4.2 — QS 2:122 (11 token; 6 berkonten + 4 fungsi + 1 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| يَٰبَنِىٓ | yābanī | 2:122:1 | b-n-y | wahai anak-anak (nidā' *yā* + *banī* jamak, manṣūb) | TERVALIDASI (sesi ini; dikonfirmasi ulang tim validasi: satu token, VOC + N) |
| إِسْرَٰٓءِيلَ | is'rāīla | 2:122:2 | — (nama diri) | Israil (PN, majrūr) | nama diri, tanpa akar |
| ٱذْكُرُوا۟ | udh'kurū | 2:122:3 | dh-k-r | ingatlah (kalian) (amr 2mp + ḍamīr fāʿil) | TERVALIDASI (sesi ini) |
| نِعْمَتِىَ | niʿ'matiya | 2:122:4 | n-ʿ-m | nikmat-Ku (manṣūb; + ḍamīr 1ms) | TERVALIDASI (sesi ini) |
| ٱلَّتِىٓ | allatī | 2:122:5 | — (REL) | yang (ism mawṣūl fs) | fungsi, tanpa akar |
| أَنْعَمْتُ | anʿamtu | 2:122:6 | n-ʿ-m | Aku telah anugerahkan (māḍī bentuk IV, 1ms + ḍamīr fāʿil) | TERVALIDASI (sesi ini) |
| عَلَيْكُمْ | ʿalaykum | 2:122:7 | — (P + PRON) | atas kalian (*ʿalā* + ḍamīr 2mp) | fungsi, tanpa akar |
| وَأَنِّى | wa-annī | 2:122:8 | — (CONJ + ACC + PRON) | dan bahwa Aku (wāw + *anna* + ḍamīr 1ms) | fungsi, tanpa akar |
| فَضَّلْتُكُمْ | faḍḍaltukum | 2:122:9 | f-ḍ-l | Aku telah melebihkan kalian (māḍī bentuk II, 1ms + ḍamīr fāʿil + ḍamīr mafʿūl 2mp) | TERVALIDASI (sesi ini) |
| عَلَى | ʿalā | 2:122:10 | — (P) | atas (ḥarf jarr) | fungsi, tanpa akar |
| ٱلْعَٰلَمِينَ | l-ʿālamīna | 2:122:11 | ʿ-l-m | seluruh alam (jamak *ʿālam*, majrūr) | TERVALIDASI (sesi ini) |

### §4.3 — QS 2:123 (18 token; 11 berkonten + 7 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَٱتَّقُوا۟ | wa-ittaqū | 2:123:1 | w-q-y | dan takutlah (kalian) (amr bentuk VIII, 2mp + ḍamīr fāʿil; CONJ + V) | TERVALIDASI (sesi ini) |
| يَوْمًا | yawman | 2:123:2 | y-w-m | (akan) suatu hari (manṣūb nakirah; ẓarf makna, label QAC N) | TERVALIDASI (sesi ini) |
| لَّا | lā | 2:123:3 | — (NEG) | tidak (ḥarf nāfiyah) | fungsi, tanpa akar |
| تَجْزِى | tajzī | 2:123:4 | j-z-y | (dapat) menggantikan/mencukupi (muḍāriʿ 3fs marfūʿ) | TERVALIDASI (sesi ini) |
| نَفْسٌ | nafsun | 2:123:5 | n-f-s | seseorang (marfūʿ nakirah) | TERVALIDASI (sesi ini) |
| عَن | ʿan | 2:123:6 | — (P) | dari (ḥarf jarr) | fungsi, tanpa akar |
| نَّفْسٍ | nafsin | 2:123:7 | n-f-s | seseorang (lain) (majrūr nakirah) | TERVALIDASI (sesi ini) |
| شَيْـًٔا | shayan | 2:123:8 | sh-y-ʾ | sesuatu pun (manṣūb nakirah) | TERVALIDASI (sesi ini) |
| وَلَا | walā | 2:123:9 | — (CONJ + NEG) | dan tidak (wāw + *lā* nāfiyah) | fungsi, tanpa akar |
| يُقْبَلُ | yuq'balu | 2:123:10 | q-b-l | akan diterima (muḍāriʿ mabnī majhūl, 3ms marfūʿ) | TERVALIDASI (sesi ini) |
| مِنْهَا | min'hā | 2:123:11 | — (P + PRON) | darinya (*min* + ḍamīr 3fs) | fungsi, tanpa akar |
| عَدْلٌ | ʿadlun | 2:123:12 | ʿ-d-l | tebusan (marfūʿ nakirah) | TERVALIDASI (sesi ini) |
| وَلَا | walā | 2:123:13 | — (CONJ + NEG) | dan tidak (wāw + *lā* nāfiyah) | fungsi, tanpa akar |
| تَنفَعُهَا | tanfaʿuhā | 2:123:14 | n-f-ʿ | akan memberi manfaat kepadanya (muḍāriʿ 3fs marfūʿ + ḍamīr mafʿūl 3fs) | TERVALIDASI (sesi ini) |
| شَفَٰعَةٌ | shafāʿatun | 2:123:15 | sh-f-ʿ | syafaat (marfūʿ nakirah) | TERVALIDASI (sesi ini) |
| وَلَا | walā | 2:123:16 | — (CONJ + NEG) | dan tidak (wāw + *lā* nāfiyah) | fungsi, tanpa akar |
| هُمْ | hum | 2:123:17 | — (PRON) | mereka (ḍamīr munfaṣil 3mp) | fungsi, tanpa akar |
| يُنصَرُونَ | yunṣarūna | 2:123:18 | n-ṣ-r | (akan) ditolong (muḍāriʿ mabnī majhūl, 3mp marfūʿ + ḍamīr nā'ib fāʿil) | TERVALIDASI (sesi ini) |

### §4.4 — QS 2:124 (19 token; 14 berkonten + 4 fungsi + 1 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَإِذِ | wa-idhi | 2:124:1 | — (CONJ + T) | dan (ingatlah) ketika (wāw + ẓarf zamān; halaman morfologi TIDAK menyatakan akar) | fungsi, tanpa akar |
| ٱبْتَلَىٰٓ | ib'talā | 2:124:2 | b-l-w | (Dia) menguji (māḍī bentuk VIII, 3ms) | TERVALIDASI (sesi ini) |
| إِبْرَٰهِـۧمَ | ib'rāhīma | 2:124:3 | — (nama diri) | Ibrahim (PN, manṣūb) | nama diri, tanpa akar |
| رَبُّهُۥ | rabbuhu | 2:124:4 | r-b-b | Tuhannya (marfūʿ; + ḍamīr 3ms) | TERVALIDASI (naik tingkat token, saksi validasi: halaman menyatakan akar r-b-b) |
| بِكَلِمَٰتٍ | bikalimātin | 2:124:5 | k-l-m | dengan (beberapa) kalimat (majrūr; *bi* + jamak *kalimah*) | TERVALIDASI (sesi ini) |
| فَأَتَمَّهُنَّ | fa-atammahunna | 2:124:6 | t-m-m | lalu dia menyempurnakannya (māḍī bentuk IV, 3ms + ḍamīr mafʿūl 3fp; CONJ + V) | TERVALIDASI (sesi ini) |
| قَالَ | qāla | 2:124:7 | q-w-l | (Dia) berfirman (māḍī 3ms) | **DRAF** — halaman TANPA ISI (sesi anotasi dan buka-ulang validasi); akar q-w-l TERVALIDASI tingkat akar |
| إِنِّى | innī | 2:124:8 | — (ACC + PRON) | sesungguhnya Aku (*inna* + ḍamīr 1ms) | fungsi, tanpa akar |
| جَاعِلُكَ | jāʿiluka | 2:124:9 | j-ʿ-l | (akan) menjadikanmu (ism fāʿil, marfūʿ; + ḍamīr 2ms) | TERVALIDASI (naik tingkat token, saksi validasi: halaman menyatakan akar j-ʿ-l) |
| لِلنَّاسِ | lilnnāsi | 2:124:10 | n-w-s | bagi manusia (majrūr; *li* + N) | **DRAF** (akar diperdebatkan, §4.6) |
| إِمَامًا | imāman | 2:124:11 | ʾ-m-m | (sebagai) pemimpin (manṣūb nakirah) | TERVALIDASI (sesi ini) |
| قَالَ | qāla | 2:124:12 | q-w-l | (dia) berkata (māḍī 3ms) | **DRAF** — halaman TANPA ISI pada buka-ulang validasi (timeout pada sesi anotasi); akar q-w-l TERVALIDASI tingkat akar |
| وَمِن | wamin | 2:124:13 | — (REM + P) | dan dari (wāw + *min* ḥarf jarr) | fungsi, tanpa akar |
| ذُرِّيَّتِى | dhurriyyatī | 2:124:14 | dh-r-r | keturunanku (majrūr; + ḍamīr 1ms) | TERVALIDASI (sesi ini) |
| قَالَ | qāla | 2:124:15 | q-w-l | (Dia) berfirman (māḍī 3ms) | **DRAF** — halaman TANPA ISI (sesi anotasi dan buka-ulang validasi); akar q-w-l TERVALIDASI tingkat akar |
| لَا | lā | 2:124:16 | — (NEG) | tidak (ḥarf nāfiyah) | fungsi, tanpa akar |
| يَنَالُ | yanālu | 2:124:17 | n-y-l | (akan) mencapai (muḍāriʿ 3ms marfūʿ) | TERVALIDASI (sesi ini) |
| عَهْدِى | ʿahdī | 2:124:18 | ʿ-h-d | janji-Ku (marfūʿ; + ḍamīr 1ms) | TERVALIDASI (sesi ini) |
| ٱلظَّٰلِمِينَ | l-ẓālimīna | 2:124:19 | ẓ-l-m | orang-orang yang zalim (ism fāʿil jamak, manṣūb) | TERVALIDASI (sesi ini) |

### §4.5 — QS 2:125 (22 token; 15 berkonten + 4 fungsi + 3 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَإِذْ | wa-idh | 2:125:1 | — (CONJ + T) | dan (ingatlah) ketika (wāw + ẓarf zamān; halaman morfologi TIDAK menyatakan akar) | fungsi, tanpa akar |
| جَعَلْنَا | jaʿalnā | 2:125:2 | j-ʿ-l | Kami jadikan (māḍī 1mp + ḍamīr fāʿil) | TERVALIDASI (sesi ini) |
| ٱلْبَيْتَ | l-bayta | 2:125:3 | b-y-t | Bait (itu) (manṣūb) | TERVALIDASI (sesi ini) |
| مَثَابَةً | mathābatan | 2:125:4 | th-w-b | tempat kembali (manṣūb nakirah) | TERVALIDASI (sesi ini; naik dari DRAF, D-110) |
| لِّلنَّاسِ | lilnnāsi | 2:125:5 | n-w-s | bagi manusia (majrūr; *li* + N) | **DRAF** (akar diperdebatkan, §4.6) |
| وَأَمْنًا | wa-amnan | 2:125:6 | ʾ-m-n | dan (tempat) aman (manṣūb nakirah; CONJ + N) | TERVALIDASI (sesi ini) |
| وَٱتَّخِذُوا۟ | wa-ittakhidhū | 2:125:7 | ʾ-kh-dh | dan jadikanlah (kalian) (amr bentuk VIII, 2mp + ḍamīr fāʿil; CONJ + V) | TERVALIDASI (sesi ini) |
| مِن | min | 2:125:8 | — (P) | dari (ḥarf jarr) | fungsi, tanpa akar |
| مَّقَامِ | maqāmi | 2:125:9 | q-w-m | tempat berdirinya (majrūr) | TERVALIDASI (sesi ini) |
| إِبْرَٰهِـۧمَ | ib'rāhīma | 2:125:10 | — (nama diri) | Ibrahim (PN, majrūr) | nama diri, tanpa akar |
| مُصَلًّى | muṣallan | 2:125:11 | ṣ-l-w | (sebagai) tempat salat (manṣūb nakirah) | **DRAF** (akar diperdebatkan, §4.6; D-109) |
| وَعَهِدْنَآ | waʿahid'nā | 2:125:12 | ʿ-h-d | dan Kami berpesan (māḍī bentuk III, 1mp + ḍamīr fāʿil; CONJ + V) | TERVALIDASI (sesi ini) |
| إِلَىٰٓ | ilā | 2:125:13 | — (P) | kepada (ḥarf jarr) | fungsi, tanpa akar |
| إِبْرَٰهِـۧمَ | ib'rāhīma | 2:125:14 | — (nama diri) | Ibrahim (PN, majrūr) | nama diri, tanpa akar |
| وَإِسْمَٰعِيلَ | wa-is'māʿīla | 2:125:15 | — (nama diri) | dan Ismail (PN, majrūr; CONJ + PN) | nama diri, tanpa akar |
| أَن | an | 2:125:16 | — (INT) | bahwa (ḥarf tafsīr) | fungsi, tanpa akar |
| طَهِّرَا | ṭahhirā | 2:125:17 | ṭ-h-r | sucikanlah (kalian berdua) (amr bentuk II, 2md + ḍamīr fāʿil) | TERVALIDASI (sesi ini) |
| بَيْتِىَ | baytiya | 2:125:18 | b-y-t | rumah-Ku (manṣūb; + ḍamīr 1ms) | TERVALIDASI (sesi ini) |
| لِلطَّآئِفِينَ | lilṭṭāifīna | 2:125:19 | ṭ-w-f | bagi orang-orang yang tawaf (ism fāʿil jamak, majrūr; *li* + N) | TERVALIDASI (sesi ini) |
| وَٱلْعَٰكِفِينَ | wal-ʿākifīna | 2:125:20 | ʿ-k-f | dan orang-orang yang iktikaf (ism fāʿil jamak, majrūr; CONJ + N) | TERVALIDASI (sesi ini) |
| وَٱلرُّكَّعِ | wal-rukaʿi | 2:125:21 | r-k-ʿ | dan orang-orang yang rukuk (ism fāʿil jamak, majrūr; CONJ + N) | TERVALIDASI (sesi ini) |
| ٱلسُّجُودِ | l-sujūdi | 2:125:22 | s-j-d | (dan) orang-orang yang sujud (jamak *sājid*, majrūr; ṣifah) | TERVALIDASI (sesi ini) |

### §4.6 — Daftar akar dan status (tingkat akar)

**44 akar berbeda; 49 lema; 42 TERVALIDASI, 2 DRAF.** Status tingkat akar:
TERVALIDASI bila ada sekurang-kurangnya satu lokus pada rentang ini yang
halaman morfologinya dibuka sesi ini dan menyatakan akar itu, atau bila
saksi dossier sebelumnya sudah menyatakannya TERVALIDASI. Status tingkat
token dapat berbeda: token yang halamannya sendiri gagal tetap DRAF pada
tingkat token meski akarnya TERVALIDASI.
(**KOREKSI VALIDASI, D-136:** lema 49, bukan 48 seperti laporan anotasi —
lima baris berlema ganda: t-l-w, ʾ-m-n, n-ʿ-m, j-ʿ-l, ʿ-h-d; 44 + 5 = 49.)

| Akar | Lema | Kemunculan | Status |
|---|---|---|---|
| ʾ-t-y | ātā (bentuk IV) | 2:121:2 | TERVALIDASI |
| k-t-b | kitāb | 2:121:3 | TERVALIDASI |
| t-l-w | talā; tilāwah (maṣdar) | 2:121:4, 6 | TERVALIDASI |
| ḥ-q-q | ḥaqq | 2:121:5 | TERVALIDASI |
| ʾ-m-n | āmana (bentuk IV); amn | 2:121:8; 2:125:6 | TERVALIDASI |
| k-f-r | kafara | 2:121:11 | TERVALIDASI |
| kh-s-r | khāsir (ism fāʿil) | 2:121:15 | TERVALIDASI |
| b-n-y | banū (jamak *ibn*) | 2:122:1 | TERVALIDASI |
| dh-k-r | dhakara (amr: *udhkur*) | 2:122:3 | TERVALIDASI |
| n-ʿ-m | niʿmah; anʿama (bentuk IV) | 2:122:4, 6 | TERVALIDASI |
| f-ḍ-l | faḍḍala (bentuk II) | 2:122:9 | TERVALIDASI |
| ʿ-l-m | ʿālam (jamak *ʿālamīn*) | 2:122:11 | TERVALIDASI |
| w-q-y | ittaqā (bentuk VIII) | 2:123:1 | TERVALIDASI |
| y-w-m | yawm | 2:123:2 | TERVALIDASI |
| j-z-y | jazā | 2:123:4 | TERVALIDASI |
| n-f-s | nafs | 2:123:5, 7 | TERVALIDASI |
| sh-y-ʾ | shayʾ | 2:123:8 | TERVALIDASI |
| q-b-l | qabala (mabnī majhūl: *yuqbalu*) | 2:123:10 | TERVALIDASI |
| ʿ-d-l | ʿadl | 2:123:12 | TERVALIDASI |
| n-f-ʿ | nafaʿa | 2:123:14 | TERVALIDASI |
| sh-f-ʿ | shafāʿah | 2:123:15 | TERVALIDASI |
| n-ṣ-r | naṣara (mabnī majhūl: *yunṣaru*) | 2:123:18 | TERVALIDASI |
| b-l-w | ibtalā (bentuk VIII) | 2:124:2 | TERVALIDASI |
| r-b-b | rabb | 2:124:4 | TERVALIDASI |
| k-l-m | kalimah (jamak *kalimāt*) | 2:124:5 | TERVALIDASI |
| t-m-m | atamma (bentuk IV) | 2:124:6 | TERVALIDASI |
| q-w-l | qāla | 2:124:7, 12, 15 | TERVALIDASI |
| j-ʿ-l | jaʿala; jāʿil (ism fāʿil) | 2:124:9; 2:125:2 | TERVALIDASI |
| n-w-s | nās | 2:124:10; 2:125:5 | **DRAF** |
| ʾ-m-m | imām | 2:124:11 | TERVALIDASI |
| dh-r-r | dhurriyyah | 2:124:14 | TERVALIDASI |
| n-y-l | nāla | 2:124:17 | TERVALIDASI |
| ʿ-h-d | ʿahd; ʿāhada (bentuk III) | 2:124:18; 2:125:12 | TERVALIDASI |
| ẓ-l-m | ẓālim (ism fāʿil) | 2:124:19 | TERVALIDASI |
| b-y-t | bayt | 2:125:3, 18 | TERVALIDASI |
| th-w-b | mathābah | 2:125:4 | TERVALIDASI |
| ʾ-kh-dh | ittakhadha (bentuk VIII) | 2:125:7 | TERVALIDASI |
| q-w-m | maqām | 2:125:9 | TERVALIDASI |
| ṣ-l-w | muṣallā | 2:125:11 | **DRAF** |
| ṭ-h-r | ṭahhara (bentuk II) | 2:125:17 | TERVALIDASI |
| ṭ-w-f | ṭāʾif (ism fāʿil) | 2:125:19 | TERVALIDASI |
| ʿ-k-f | ʿākif (ism fāʿil) | 2:125:20 | TERVALIDASI |
| r-k-ʿ | rākiʿ (ism fāʿil) | 2:125:21 | TERVALIDASI |
| s-j-d | sājid (ism fāʿil; jamak *sujūd*) | 2:125:22 | TERVALIDASI |

Kontrol jumlah token berkonten per akar: ʾ-t-y 1, k-t-b 1, t-l-w 2, ḥ-q-q 1,
ʾ-m-n 2, k-f-r 1, kh-s-r 1, b-n-y 1, dh-k-r 1, n-ʿ-m 2, f-ḍ-l 1, ʿ-l-m 1,
w-q-y 1, y-w-m 1, j-z-y 1, n-f-s 2, sh-y-ʾ 1, q-b-l 1, ʿ-d-l 1, n-f-ʿ 1,
sh-f-ʿ 1, n-ṣ-r 1, b-l-w 1, r-b-b 1, k-l-m 1, t-m-m 1, q-w-l 3, j-ʿ-l 2,
n-w-s 2, ʾ-m-m 1, dh-r-r 1, n-y-l 1, ʿ-h-d 2, ẓ-l-m 1, b-y-t 2, th-w-b 1,
ʾ-kh-dh 1, q-w-m 1, ṣ-l-w 1, ṭ-h-r 1, ṭ-w-f 1, ʿ-k-f 1, r-k-ʿ 1, s-j-d 1 =
**54 token berkonten** (48 TERVALIDASI tingkat token + 6 DRAF tingkat
token, sesudah koreksi validasi).

**DRAF akar (2 akar):**
1. **n-w-s — *an-nās* (2 kemunculan): DRAF karena akar diperdebatkan**
   (standar §3, warisan; preseden 2:102:15). Halaman morfologi 2:124:10
   dan 2:125:5 dibuka sesi ini dan menyatakan akar *nūn wāw sīn*,
   tetapi status tetap DRAF mengikuti standar — bukti halaman saja tidak
   menaikkan status tanpa keputusan manusia (D-108).
2. **ṣ-l-w — *muṣallan* (2:125:11): DRAF karena akar diperdebatkan**
   (ṣ-l-w vs ṣ-l-y — alasan DRAF warisan "aṣ-ṣalāh" di standar §3).
   Halaman morfologi dibuka sesi ini dan menyatakan akar *ṣād lām wāw*,
   tetapi status DRAF dipertahankan sampai manusia memutuskan apakah
   DRAF "aṣ-ṣalāh" hanya mencakup lema *aṣ-ṣalāh* atau seluruh lema
   berakar ṣ-l-w (D-109). *Muṣallan* adalah lema ṣ-l-w pertama di Juz 1
   yang bukan *aṣ-ṣalāh* — semua kemunculan ṣ-l-w sebelumnya (2:3, 2:43,
   2:45, 2:83, 2:110) adalah lema *aṣ-ṣalāh* itu sendiri.

**Token DRAF tingkat token (6, sesudah koreksi validasi):** 2:124:7, 10, 12, 15;
2:125:5, 11. (Sebelumnya 8: 2:124:4 dan 2:124:9 naik ke TERVALIDASI pada
buka-ulang validasi, D-107.)

**Token fungsi — tanpa akar (26 token, bukan DRAF):** 2:121 (7):
*alladhīna, ulāika, bihi, waman, bihi, fa-ulāika, humu*; 2:122 (4):
*allatī, ʿalaykum, wa-annī, ʿalā*; 2:123 (7): *lā, ʿan, walā, min'hā,
walā, walā, hum*; 2:124 (4): *wa-idhi, innī, wamin, lā*; 2:125 (4):
*wa-idh, min, ilā, an*.
**Nama diri — tanpa akar (5 token, bukan DRAF):** *Isrāʾīl* (2:122:2),
*Ibrāhīm* (2:124:3; 2:125:10, 14), *Ismāʿīl* (2:125:15).
Kontrol: 54 + 26 + 5 = 85; per ayat: 2:121: 8 + 7 + 0 = 15; 2:122:
6 + 4 + 1 = 11; 2:123: 11 + 7 + 0 = 18; 2:124: 14 + 4 + 1 = 19; 2:125:
15 + 4 + 3 = 22.

**Akar baru di Juz 1 (6, semuanya TERVALIDASI):** t-m-m (*atamma*,
2:124:6), dh-r-r (*dhurriyyah*, 2:124:14), n-y-l (*nāla*, 2:124:17),
b-y-t (*bayt*, 2:125:3, 18), ṭ-w-f (*ṭāʾif*, 2:125:19), ʿ-k-f
(*ʿākif*, 2:125:20). Verifikasi kebaruan: pencarian ke seluruh berkas
anotasi dan dossier 2:1–120 tidak menemukan keenam akar ini (diverifikasi
ulang tim validasi dengan grep atas berkas dossier dan anotasi 2:1–120).
*ṭ-h-r* **bukan** akar baru (2:25:31 *muṭahharatun*, TERVALIDASI — diverifikasi
tim validasi dari dossier 2:21–25). *ʾ-m-m* bukan akar baru (2:78:2 *ummiyyūn*);
*th-w-b* bukan akar baru (2:103:5 *mathūbah*, DRAF — kini naik, D-110).

### §4.7 — Catatan morfologi dan iʿrab yang memengaruhi makna

**Klasifikasi ẓarf per lokus (konvensi D-35 dossier 2:86–90):** kata ẓarf yang
menurut QAC berakar → berkonten; yang tanpa akar menurut QAC → fungsi.
**Tidak ada generalisasi per kelas kata**: label LOC/T saja tidak
menentukan; yang menentukan adalah ada-tidaknya akar pada halaman
morfologi QAC per lokus.

- 2:124:1 *wa-idhi* — QAC: CONJ + **T** (ẓarf zamān). Halaman morfologi
  **tidak menyatakan akar** (tidak ada kalimat akar dan tidak ada tautan
  kamus). Dihitung fungsi — sama seperti *idh* 2:93:1 dan *idhā* 2:76:1,
  2:91:1, 2:117:4. **Saksi kesebelas** klasifikasi ẓarf per lokus (D-112).
- 2:125:1 *wa-idh* — QAC: CONJ + **T** (ẓarf zamān). Halaman morfologi
  **tidak menyatakan akar** (tidak ada kalimat akar dan tidak ada tautan
  kamus). Dihitung fungsi — sama seperti *idh* 2:93:1. **Saksi kedua
  belas** klasifikasi ẓarf per lokus (D-112).
- 2:123:2 *yawman* — QAC: **N** (manṣūb nakirah), **bukan T**. Halaman
  morfologi menyatakan akar **y-w-m**. Dihitung berkonten. Bukan saksi
  ẓarf bernomor baru karena labelnya N, bukan T — dicatat sebagai
  observasi (D-113): *yawman* di sini berfungsi sebagai mafʿūl fīh
  (keterangan waktu) tetapi QAC melabelinya N; klasifikasi seri ini
  mengikuti ada-tidaknya akar, bukan fungsi sintaksisnya.

**Catatan morfologi dan paralelisme:**
- **"Orang-orang yang diberi Kitab" (2:121:1–8).** *ātaynāhumu* (ʾ-t-y,
  bentuk IV) TERVALIDASI; *l-kitāba* (k-t-b) TERVALIDASI; *yatlūnahu*
  dan *tilāwatihi* (t-l-w) TERVALIDASI — akar t-l-w ketiga kalinya di
  Juz 1 setelah 2:102:3 dan 2:113:14; *yuʾminūna* (ʾ-m-n, bentuk IV)
  TERVALIDASI.
- **"Wahai Bani Israil" (2:122:1–11) — hampir identik dengan 2:47.**
  Pembuka *yā banī isrāʾīla udhkurū niʿmatiya llatī anʿamtu ʿalaykum
  wa-annī faḍḍaltukum ʿalā l-ʿālamīn* sama dengan 2:47:1–11; yang
  membedakan hanya lanjutannya (2:47:12 s.d. vs 2:122 berakhir di sini).
  *yābanī* (b-n-y) TERVALIDASI mengikuti preseden 2:47:1 — dan Arab
  kedua ayat identik byte-per-byte (§3.9).
- **"Takutlah akan suatu hari" (2:123) — hampir identik dengan 2:48.**
  Rangkaian *wattaqū yawman lā tajzī nafsun ʿan nafsin shayʾan* sama
  persis dengan 2:48:1–8; sesudahnya 2:123 menukar urutan (*ʿadlun*
  sebelum *shafāʿatun*) dan menghilangkan *yuʾkhadhu minhā* yang ada
  pada 2:48. Kesembilan akar pada rangkaian bersama itu TERVALIDASI
  sesi ini (w-q-y, y-w-m, j-z-y, n-f-s, sh-y-ʾ, q-b-l, ʿ-d-l, n-f-ʿ,
  sh-f-ʿ) — *w-q-y* mengikuti preseden TERVALIDASI 2:48:1 (lokus
  2:103:4 yang DRAF karena 429 tetap DRAF tingkat token).
- **"Ketika Tuhan menguji Ibrahim" (2:124:1–6).** *ibtalā* (b-l-w, bentuk
  VIII) TERVALIDASI — akar b-l-w kedua kalinya setelah *balāʾun*
  2:49:15; *fa-atammahunna* (t-m-m, bentuk IV) TERVALIDASI —
  kemunculan pertama akar t-m-m di Juz 1; *rabbuhu* (r-b-b) **naik ke
  TERVALIDASI tingkat token** pada buka-ulang validasi (D-107).
- **"Aku jadikan engkau imam bagi manusia" (2:124:7–19).** Ketiga *qāla*
  (2:124:7, 12, 15) **DRAF tingkat token** — ketiganya gagal dibuka
  (tanpa isi / tanpa isi / tanpa isi pada buka-ulang); akar q-w-l
  TERVALIDASI tingkat akar. *jāʿiluka* (j-ʿ-l) **naik ke TERVALIDASI
  tingkat token** pada buka-ulang validasi (D-107); *lilnnāsi* (n-w-s)
  **DRAF** warisan. *imāman* (ʾ-m-m) TERVALIDASI — akar ʾ-m-m sudah ada
  lewat *ummiyyūn* 2:78:2, jadi *imām* bukan akar baru. *dhurriyyatī*
  (dh-r-r) dan *yanālu* (n-y-l) TERVALIDASI — keduanya kemunculan
  pertama di Juz 1.
- **"Kami jadikan Bait itu tempat kembali" (2:125:1–11).** *jaʿalnā*
  (j-ʿ-l) TERVALIDASI; *l-bayta* dan *baytiya* (b-y-t) TERVALIDASI —
  kemunculan pertama akar b-y-t di Juz 1; *mathābatan* (th-w-b)
  TERVALIDASI — **naik dari DRAF** (D-110); *muṣallan* (ṣ-l-w) **DRAF**
  (D-109); *wa-ittakhidhū* (ʾ-kh-dh, bentuk VIII) TERVALIDASI.
- **"Sucikanlah rumah-Ku" (2:125:12–22).** *waʿahidnā* (ʿ-h-d, bentuk
  III) TERVALIDASI; *ṭahhirā* (ṭ-h-r, bentuk II, dual) TERVALIDASI —
  akar ṭ-h-r sudah ada (2:25:31); *lilṭṭāifīna* (ṭ-w-f) dan
  *wal-ʿākifīna* (ʿ-k-f) TERVALIDASI — keduanya kemunculan pertama di
  Juz 1; *wal-rukaʿi* (r-k-ʿ) TERVALIDASI mengikuti preseden 2:43;
  *l-sujūdi* (s-j-d) TERVALIDASI mengikuti preseden 2:34.
- **Akar q-w-l muncul 3×** (terbanyak rentang ini, ketiganya DRAF tingkat
  token); n-w-s, b-y-t, n-ʿ-m, n-f-s, t-l-w, j-ʿ-l, ʿ-h-d masing-masing 2×.
- **2:125 — ayat terpanjang rentang ini (22 token)**; 2:122 (11 token)
  adalah ayat terpendek rentang ini.
- **Nama diri:** *Isrāʾīl* (2:122:2), *Ibrāhīm* (2:124:3; 2:125:10, 14),
  *Ismāʿīl* (2:125:15). *Ibrāhīm* muncul pertama kali di Juz 1 (dan
  dalam urutan mushaf) pada 2:124 — penanda dimulainya kisah Ibrahim
  di Al-Baqarah.

## §5 — Perbandingan tafsir

Sumber yang dibaca sesi ini: Hamka langsung dari pemindaian archive.org
`Tafsir Al-Azhar 01.pdf` (710 hlm., item `tafsiralazhar08_201912`): 2:121 dalam tajuk
"Ayat 119–123" hlm. 283–288 (uraian 121 hlm. 288–290); 2:122–123 hlm. 290–291;
2:124–125 dalam tajuk "Perjuangan Nabi Ibrahim" hlm. 293–298 (uraian 124 hlm. 293–295;
uraian 125 hlm. 295–298) — nomor halaman DRAF (D-117); Al-Mishbah langsung dari PDF
storage.googleapis.com Jilid 01 (2:121 penutup Kelompok VII, hlm. cetak ±311–312;
2:122–123 hlm. cetak ±312–313; 2:124–125 pembuka Kelompok VIII, hlm. cetak ±315–317
dan ±319–321 — interpolasi dari penanda cetak "312", "317", "319", "322", DRAF, D-118);
tahlili dari muslimkita.id, disilang-cek niadi "Tafsir Lengkap" (2:121 dan 2:125 dicek
penuh, sama; silang-cek 2:122–124 tertunda karena 429, D-123); ringkas dari
litequran.net, disilang-cek niadi "Tafsir Ringkas" (2:121 dan 2:125 dicek penuh, sama;
silang-cek 2:122–124 tertunda karena 429, D-123). Jalalayn hanya sebagai pembanding
sekunder via niadi (2:121 terbaca; 2:122–125 tertunda karena 429, D-124).

**Tidak ada uraian tafsir yang KOSONG pada rentang ini.** Hamka 5/5, Al-Mishbah 5/5,
tahlili 5/5, ringkas 5/5 — **rentang kesembilan yang sepenuhnya seimbang di Juz 1**
setelah 2:81–85, 2:86–90, 2:91–95, 2:96–100, 2:101–105, 2:106–110, 2:111–115, dan
2:116–120. Tidak ada uraian yang diisi dari tafsir lain.

### §5.1 — QS 2:121 (membaca Kitab dengan sebenar-benar bacaan)

**Hamka (hlm. 288–290).** Ayat ini memberi kejelasan kepada kaum Muslimin: apabila
mereka membaca Kitab Al-Qur'an dengan sebenar-benar membaca, yaitu difahamkan isinya
dan diikuti, orang yang semacam itulah yang akan merasai nikmat iman kepadanya. Kalau
disambungkan dengan ayat sebelumnya — Yahudi dan Nasrani tidak bersenang hati sebelum
orang Islam mengikuti agama mereka — maka orang Islam yang tidak memperhatikan, membaca
dan mengikuti Al-Qur'an itulah yang akan dapat mengikut agama yang lain itu. Setengah
ahli tafsir mengartikan *yatlūnahu* dengan membaca, dan setengah lagi mengartikannya
mengikutinya; kedua arti itu dapat digabungkan, membaca dan mengikuti. Jangan hanya
semata-mata dibaca, padahal tidak diikuti. Orang yang langsung mempelajari Kitab dengan
akal yang bebas — jangan mendengar penafsiran pendeta-pendeta mereka yang telah
mengandung maksud lain — mereka itulah yang diharapkan beriman kepada kebenaran Nabi
Muhammad. "Dan barangsiapa yang tidak mahu percaya kepadanya" — yaitu pemuka-pemuka
mereka sendiri, pendeta-pendeta mereka, yang telah membuat tafsiran lain karena maksud
tertentu — "itulah orang-orang yang merugi". Rugilah mereka karena tidak mendapat
kebahagiaan hidayat; gelaplah mereka di dalam selubung hawa nafsu dan kedustaan. Ini pun
menjadi i'tibar bagi kaum Muslimin: kemunduran kaum Muslimin ialah setelah Al-Qur'an
hanya untuk dibaca-baca cari pahala, tetapi tidak faham apa yang ditulis di dalamnya;
apalagi setelah timbul gejala bahwa penafsiran orang yang dinamai ulama lah yang wajib
diperhatikan. Mengajarkan arti dan maksud Al-Qur'an kepada orang Islam yang belum
mengerti bahasa Arab adalah kewajiban bagi orang Islam yang mengerti bahasa itu.

**Al-Mishbah (hlm. cetak ±311–312).** Obyektivitas Al-Qur'an terhadap Ahl al-Kitab
mencapai puncaknya pada ayat berikut, setelah ayat 120 mengancam siapa di antara Ahl
al-Kitab yang wajar diperingati: di sini dijelaskan kelompok yang wajar mendapat berita
gembira. Mereka adalah orang-orang yang telah Kami berikan al-Kitab, yakni Taurat atau
Taurat dan Injil; mereka membacanya dengan bacaan yang sebenarnya, yakni mengikuti
tuntunannya secara baik dan sempurna serta sesuai dengan apa yang diturunkan Allah tanpa
melakukan atau mempercayai perubahan yang ada; mereka itu beriman kepadanya. Dan barang
siapa yang ingkar kepadanya, maka mereka itulah orang-orang yang benar-benar rugi.
Al-Qur'an tidak menggeneralisir. Ada kelompok di antara Ahl al-Kitab yang sikapnya tidak
seperti yang digambarkan oleh ayat sebelum ini. Memang kelompok ini tidak banyak,
sebagaimana diisyaratkan pada ayat-ayat yang lalu, misalnya ayat 100. Tetapi, betapapun
kecilnya, mereka ada. Kalimat *yatlūnahu ḥaqqa tilāwatihi* — yakni membaca al-Kitab,
Taurat atau Injil, redaksi asli kitab suci itu, dengan tekun sambil mempelajari secara
sungguh-sungguh kandungannya, lalu mengikuti bacaan itu dengan pengamalan yang benar.
Ini dipahami demikian karena kata kerja *yatlu* pada mulanya berarti mengikuti; yang
membaca mengikuti apa yang dibacanya huruf demi huruf. Penafsiran di atas menggabung
kedua makna tersebut, dan hal ini tidak bertentangan karena — dalam pandangan ulama —
tidak ada salahnya menggabung sekian makna yang berbeda selama makna-makna itu tidak
bertentangan.

**Tahlili.** Di antara Ahli Kitab ada orang Yahudi yang mengikuti Taurat, orang Nasrani
mengikuti Injil. Mereka benar-benar membaca kitab yang diturunkan kepada mereka dengan
bacaan yang benar, tidak diikuti oleh keinginan dan hawa nafsu mereka. Menurut Ibnu
Mas'ud dan Ibnu 'Abbas, membaca dengan bacaan yang sebenarnya ialah menghalalkan yang
dihalalkannya, mengharamkan yang diharamkannya, membacanya seperti yang diturunkan
Allah, tidak mengubah-ubah atau memalingkan perkataan dari tempat yang semestinya dan
tidak menakwilkan sesuatu dari kitab itu dengan takwil yang bukan semestinya. Dari
ayat-ayat yang dikutip (al-Isra'/17:107; Yusuf/12:111; an-Nisa'/4:82; Muhammad/47:24)
dipahami bahwa membaca kitab-kitab Allah dengan bacaan yang sebenarnya wajib dilakukan
oleh manusia. Membaca Kitab tidak dengan bacaan yang sebenarnya, tidak mengamalkan apa
yang dibaca, itu berarti memperolok-olokkan kitab-kitab Allah dan menantang Allah.

**Ringkas.** Orang-orang Yahudi dan Nasrani yang telah Kami beri Kitab Suci, yakni Taurat
dan Injil, mereka membacanya dan mengikuti ajarannya sebagaimana mestinya. Mereka tidak
melakukan perubahan apa pun terhadap Kitab Suci itu. Mereka itulah orang-orang yang
beriman kepadanya, yakni kitab suci sebelum mengalami perubahan, dengan iman yang
sebenar-benarnya, di antaranya iman kepada para nabi, termasuk nabi terakhir, Muhammad.
Adapun mereka yang mengubah Kitab Suci dan tidak mengimani kerasulan Nabi Muhammad,
mereka itulah orang-orang yang ingkar. Dan barang siapa ingkar kepadanya, mereka itulah
orang-orang yang rugi dan celaka dalam pandangan Allah.

**Jalalayn (sekunder, via niadi).** Ayat ini diturunkan menceritakan segolongan orang yang
datang dari Abessinia lalu masuk Islam (D-125). *Ḥaqqa* mendapat baris di atas sebagai
*maṣdar* atau *mafʿūl muṭlaq*.

**Perbandingan.** Keempat uraian sepakat: ada segolongan Ahl al-Kitab yang membaca Kitab
(Taurat/Injil) dengan sebenar-benarnya — memahami, tidak mengubah, tidak menakwilkan
menurut hawa nafsu — dan mereka itulah yang beriman; siapa yang ingkar (mengubah Kitab)
itulah yang rugi. Perbedaannya pada kepada SIAPA ayat ini diterapkan dan pada apa yang
ditekankan dari "sebenar-benar bacaan". Hamka satu-satunya yang menerapkan ayat ini
langsung kepada kaum Muslimin dan Al-Qur'an — dan mengembangkannya menjadi seruan panjang
tentang kewajiban memahami Al-Qur'an (bukan sekadar membaca cari pahala) dan kritik
terhadap monopoli penafsiran. Al-Mishbah satu-satunya yang membingkai ayat ini sebagai
puncak obyektivitas Al-Qur'an setelah ancaman 2:120 — Al-Qur'an tidak menggeneralisir;
kelompok yang benar itu ada, betapapun kecilnya — dan satu-satunya yang menguraikan
*yatlu* secara leksikal. Tahlili satu-satunya yang mengutip definisi Ibnu Mas'ud dan Ibnu
'Abbas dan merumuskan kewajiban membaca sebenar-benarnya sebagai kewajiban universal.
Ringkas satu-satunya yang merumuskan iman itu mencakup "iman kepada para nabi, termasuk
nabi terakhir, Muhammad" serta membedakan "kitab suci sebelum mengalami perubahan".

### §5.2 — QS 2:122 (peringatan nikmat diulangi; = 2:47)

**Hamka (hlm. 290–291).** Pada permulaan peringatan yang dikhususkan kepada Bani Israil
di ayat 40 dahulu, yang mula-mula dikatakan kepada mereka ialah supaya mereka ingat
betapa besarnya nikmat yang telah dikurniakan Tuhan Allah kepada mereka. 81 ayat
banyaknya (D-133), adalah peringatan yang sebagian besar tertuju kepada mereka. Sekarang
peringatan itu dikuncikan lagi dengan mengulangi peringatan kurnia Tuhan itu sekali lagi.
Dari perbudakan dan penindasan kamu Aku bebaskan. Kepada tanah yang mulia pusaka nenek
moyangmu, kamu Aku antarkan. Makan dan minummu Aku sediakan. Aku beri kamu pemimpin besar
yang tabah dan gagah berani, itulah Musa. "Dan bahwasanya telah Aku muliakan kamu atas
bangsa-bangsa." Sebab-sebab kemuliaan itu ialah karena ajaran yang kamu pegang — bukan
karena darah keturunan, bukan karena kamu menjadi bangsa pilihan. Kemudian yang diberikan
kepadamu melebihi bangsa-bangsa yang lain akan tanggal dari diri kamu apabila intisari
ajaran Musa itu tidak kamu pegang teguh lagi, melainkan kamu campuradukkan dengan
peraturan lain yang dibikin-bikin oleh pemuka-pemuka dan pemimpin-pemimpin kamu.

**Al-Mishbah (hlm. cetak ±312).** Ayat ini membuktikan bahwa Allah sangat kasih kepada
hamba-hamba-Nya. Yang berulang-ulang durhaka pun tetap diajak, dan diberi nikmat. Bani
Isra'il yang dianugerahi aneka nikmat tetap diajak. Semoga dengan ajakan ini mereka dapat
insaf dan beriman kepada Nabi Muhammad. Selanjutnya ayat 123 mengingatkan mereka dan
semua orang agar mempersiapkan diri menghadapi hari Kemudian. Ayat ini sama persis dengan
firman-Nya ayat 47 surah ini. Rujuklah ke sana untuk memahami kandungan dan
pesan-pesannya. Ia diulangi dalam konteks yang berbeda. Ayat 47 itu dikemukakan dalam
konteks mengingatkan tentang nikmat-Nya, agar lebih mendorong mereka untuk bersyukur,
sekaligus untuk mengaitkan penyebutan nikmat ini dengan kecaman dan ancaman-Nya yang akan
disebut dalam ayat sesudahnya. Sedang di sini dikemukakan dalam konteks penutup sehingga
bertemu pembukaan dan penutupnya, dan diharapkan dengan menyebutnya kembali mereka
menyadari kesalahan-kesalahan mereka. Al-Harrālī menulis sebagaimana dikutip oleh
al-Biqāʿī bahwa karena ayat 47 itu sudah cukup jauh (tempatnya dengan ayat ini) Allah
mengulangi untuk menunjukkan keterpaduan antara akhir uraian dan awalnya, agar hal ini
menjadi pengajaran dan menjadi dasar bagi pemahaman ayat-ayat serupa.

**Tahlili.** Ayat ini mengingatkan lagi kepada Bani Israil akan nikmat yang pernah diberikan
Allah kepada nenek moyang mereka. Allah telah melebihkan mereka dari bangsa-bangsa lain
yang semasa dengan mereka. Nikmat yang diberikan Allah itu adalah karena mereka — selain
berpegang kepada ajaran Allah, kepada keadilan dan kebenaran — mempunyai sifat-sifat dan
cita-cita yang mulia dan menjauhi sifat yang buruk dan mengekang keinginan dan hawa nafsu.

**Ringkas.** Wahai Bani Israil! Ingatlah nikmat-nikmat-Ku yang telah Aku berikan kepadamu,
yakni nenek moyangmu dahulu, di antaranya nikmat berupa kebebasan dari kejaran Firaun,
diutusnya banyak rasul, dan diturunkannya kitab-kitab suci; dan di antara nikmat-nikmat
itu Aku telah melebihkan kamu dari semua umat yang lain di alam ini pada masa itu dengan
banyaknya para nabi yang diutus kepada kamu. Ini menunjukkan bahwa Allah benar-benar
sangat menyayangi hamba-Nya. Meskipun Bani Israil telah berkali-kali melakukan
pelanggaran, mereka tetap saja diajak dengan harapan mereka dapat percaya kepada Nabi
Muhammad. Selanjutnya, ayat 123 mengingatkan mereka dan semua orang untuk mempersiapkan
diri menghadapi hari Kiamat.

**Perbandingan.** Keempat uraian sepakat: ayat ini pengulangan peringatan nikmat kepada
Bani Israil (sama dengan 2:47) dan penutup rangkaian kecaman. Perbedaannya pada apa yang
ditekankan dari pengulangan itu. Hamka paling menekankan fungsi kunci/penutup dan syarat
kemuliaan itu: karena ajaran yang dipegang, bukan karena darah keturunan atau status
bangsa pilihan. Al-Mishbah satu-satunya yang menjelaskan MENGAPA ayat ini diulangi persis
(konteks penutup vs konteks pembuka pada 2:47; keterpaduan akhir dan awal; mengutip
al-Harrālī via al-Biqāʿī) dan satu-satunya yang merumuskan ayat ini sebagai bukti kasih
Allah ("Yang berulang-ulang durhaka pun tetap diajak"). Tahlili paling ringkas dan
satu-satunya yang menjelaskan sebab nikmat itu (sifat dan cita-cita mulia, menjauhi sifat
buruk, mengekang hawa nafsu). Ringkas paling dekat dengan Al-Mishbah pada ayat ini
(lihat §5.6): penutupnya adalah parafrasa hampir verbatim Al-Mishbah.

### §5.3 — QS 2:123 (takutlah akan hari yang tiada penolong; ≈ 2:48)

**Hamka (hlm. 291).** "Dan takutlah kamu akan hari yang tidak akan dapat melepaskan satu
diri daripada diri yang lain sesuatupun." Kemuliaan di sisi Allah hanyalah karena iman
dan amal. Orang yang kosong imannya tidaklah dapat dilepaskan oleh temannya yang lain,
baik ayah bundanya atau gurunya sekalipun, dari azab yang akan dideritanya. "Dan tidak
diterima daripadanya penebusan." Tidaklah dapat ditebus atau dibayar, berapapun banyak
uang tebusan, walau sebanyak isi bumi dan langit — karena harta kekayaan buat menebus
tidak ada: orang pulang ke akhirat tidaklah membawa hartabenda untuk penebus diri.
"Dan tidak bermanfaat padanya satu syafaatpun." Persangkaan mereka bahwa nabi-nabi mereka
akan dapat menolong, menjadi permintaan syafaat kepada Allah, minta diringankan, sebagai
memintakan grasi atau abolisi kepada Tuhan Allah, sebagai teradat di atas dunia ini,
tidaklah akan berlaku di sana. "Dan tidaklah mereka akan ditolong." Tidak ada yang akan
menolong karena semua manusia dan semua malaikat, dan semua jin dan syaitan pada waktu
itu adalah mempertanggungjawabkan dosa atau jasa mereka sendiri-sendiri. Dengan ini
tertolak pulalah kepercayaan bahwa Isa Almasih menebus dosa manusia dengan mati di kayu
salib. Penolong satu-satunya hanya Allah.

**Al-Mishbah (hlm. cetak ±312–313).** Ayat ini mengingatkan Bani Isra'il yang telah
dianugerahi aneka nikmat dan diberi kelebihan atas umat yang lain pada masanya — bahkan
mengingatkan setiap orang — agar jangan menduga bahwa kenikmatan dan keistimewaan yang
diraih oleh seseorang atau suatu masyarakat merupakan jaminan kecintaan Allah terhadap
mereka. Jangan duga bahwa yang demikian itu adalah jaminan surga. Betapapun banyak
limpahan nikmat Allah di dunia, itu sama sekali bukan bukti bahwa di akhirat pun akan
demikian. Ayat ini pun hampir serupa dengan ayat 48 surah al-Baqarah. Di sana, kata
syafa'ah didahulukan sebelum kata ʿadl/tebusan, sedangkan di sini, kata tebusan
didahulukan, dan kata syafa'at disebut sesudahnya. Mengapa demikian? Kedua ayat ini
berbicara tentang dua jiwa, yakni dua orang. Ada yang menebus dan ada pula yang ditebus.
Ayat 48 berbicara tentang jiwa yang bermaksud memberi syafa'at, sehingga wajar jika kata
syafa'at didahulukan. Adapun ayat 123, yang mendahulukan kata tebusan; ia berbicara
tentang jiwa yang ingin ditolong (diberi syafa'at). Karena yang bersangkutan bergelimang
dosa, maka untuk menghindar dari siksa, ia menyatakan kesediaannya untuk membayar
tebusan. Setelah ditolak, dia mencari jalan lain — seseorang yang dia anggap dapat
memberinya syafa'at. Dengan perbedaan itu, tercakuplah uraian menyangkut semua jiwa yang
mengharap menerima dan yang berusaha memberi. Akhir rangkaian ayat-ayat tentang Ahl
al-Kitab ditutup sebagaimana awalnya dimulai (2:40–48).

**Tahlili.** Bani Israil diperingatkan agar selalu mengikuti agama Allah. Hendaklah mereka
ingat akan kedatangan suatu hari, yang pada hari itu tidak ada sesuatu pun yang dapat
menolong kecuali Allah. Pada hari itu seseorang tidak dapat menolong orang lain menghindari
diri dari azab Allah, tiap-tiap orang bertanggung jawab atas segala perbuatan yang pernah
dilakukannya. Seseorang tidak dapat menebus dosanya dengan harta apa pun, dan seseorang
tidak dapat menggantikan orang lain memikul azab. Ayat ini memperingatkan orang-orang
yang beriman agar selalu menjaga diri dari azab hari Kiamat dengan melaksanakan semua
perintah dan menghentikan larangan Allah.

**Ringkas.** Dan takutlah kamu dengan cara menjaga diri agar tidak mendapat siksa pada
keadaan yang sangat mengerikan di hari Kiamat, yaitu ketika tidak seorang pun dapat
menggantikan atau membela orang lain sedikit pun. Pada hari itu, tebusan dalam bentuk apa
pun untuk menghindari siksa tidak akan diterima, dan bantuan maupun perantara tidak
berguna baginya, dan mereka tidak akan ditolong. Ini mengisyaratkan bahwa berbagai
kenikmatan di dunia yang Allah berikan kepada Bani Israil dan umat lain tidak menjamin
hal serupa akan Allah berikan kepada mereka di akhirat.

**Perbandingan.** Keempat uraian sepakat: pada hari Kiamat tidak ada yang dapat
menggantikan, menebus, memberi syafaat, atau menolong — tiap jiwa bertanggung jawab atas
perbuatannya sendiri; dan ayat ini penutup rangkaian tentang Ahl al-Kitab yang sejajar
dengan 2:40–48. Perbedaannya pada penekanan dan pada analisis redaksi. Hamka paling
konkret-ekonomis (tebusan walau sebanyak isi bumi dan langit mustahil karena harta sudah
kembali kepada Allah) dan paling polemis: dengan ayat ini "tertolak pulalah kepercayaan
bahwa Isa Almasih menebus dosa manusia dengan mati di kayu salib". Al-Mishbah satu-satunya
yang menganalisis PERTUKARAN susunan kata antara 2:48 dan 2:123 (syafa'at didahulukan
pada 2:48 karena berbicara tentang jiwa yang memberi syafa'at; tebusan didahulukan pada
2:123 karena berbicara tentang jiwa yang ingin ditolong) dan satu-satunya yang merumuskan
pesan pokok ayat ini sebagai peringatan bahwa kenikmatan dunia bukan jaminan kecintaan
Allah atau jaminan surga. Tahlili paling ringkas dan paling imperatif. Ringkas paling
dekat dengan Al-Mishbah pada ayat ini (lihat §5.6): penutupnya adalah parafrasa dekat
rumusan pokok Al-Mishbah.

### §5.4 — QS 2:124 (ujian Ibrahim; imam bagi manusia; janji tidak sampai kepada yang zalim)

**Hamka (hlm. 293–295).** Setelah menyampaikan peringatan-peringatan yang semacam itu —
82 ayat banyaknya terlebih dikhususkan kepada Bani Israil (D-133) — maka dengan ayat
yang akan datang ini, di antara Bani Ismail (Arab) dipertemukan dengan Bani Israil pada
pokok asal, yaitu Nabi Ibrahim. "Dan (ingatlah) tatkala telah diuji Ibrahim oleh
TuhanNya dengan beberapa kalimat." Itulah seorang besar yang telah lulus dari berbagai
ujian: menentang orang negerinya dan ayahnya sendiri yang menyembah berhala; dibakar
orang; meninggalkan kampung halaman karena menegakkan keyakinan; sampai tua tidak
beroleh putera; setelah tua mendapat putera yang diharapkan, disuruh menyembelih
puteranya yang dicintainya itu. Diriwayatkan oleh Ibnu Ishaq dan Ibnu Abi Hatim dari
Ibnu Abbas: kalimat-kalimat itu antara lain memisah dari kaumnya, perdebatan dengan
raja Namrudz, kesabaran tatkala dilemparkan ke dalam api, hijrah, ujian tetamu (kaum
Luth), dan menyuruh menyembelih puteranya. Dalam riwayat Abd bin Humaid dan Ibnu Jarir
dan Ibnu Abi Hatim dari al-Hasan: Ibrahim diuji dengan kelap-kelipnya bintang, bulan,
matahari, hijrah, dan menyembelih anak kandungnya sendiri — padahal usianya telah 80
tahun (D-127). "Diapun berfirman: Sesungguhnya Aku hendak menjadikan engkau Imam bagi
manusia." Setelah beliau lulus dalam berbagai ragam ujian yang berat itu dan diatasinya
segala ujian itu dengan jaya, **barulah Tuhan memberikan jabatan kepadanya**, yaitu
menjadi Imam bagi manusia. Imam ialah orang yang diikut, orang yang menjadi pelopor,
yang patut ditiru diteladan, baik berkenaan dengan agama dan ibadat, atau akhlak.
Ibrahim pun memohon: "Dan juga dari antara anak cucuku." Permohonan itu disambut:
"Tidaklah akan mencapai perjanjianKu itu kepada orang-orang yang zalim." Keutamaan
budi, ketinggian agama dan ibadat bukanlah didapat karena keturunan. Yang akan mendapat
hanyalah orang yang sanggup menghadapi ujian, sebagaimana Ibrahim juga. Imam yang
dimaksud di sini adalah Imamat Agama, bukan kerajaan dan bukan dinasti yang dapat
diturunkan kepada anak. Keturunan Ibrahim terbagi dua, yaitu Bani Ismail dan Bani
Israil; terakhir sekali Muhammad, Imam Dunia dari keturunan Ismail. Hamka mengutip
pula Surat 32, as-Sajdah, ayat 34 untuk pengangkatan imam dari pengikut Musa — nomor
ayat perlu dicek (D-135).

**Al-Mishbah (hlm. cetak ±315–317).** Kelompok ayat-ayat ini berbicara tentang Nabi
Ibrahim, salah seorang putra Adam yang paling utama, serta leluhur Bani Isra'il — dan
ayat-ayat lalu berbicara tentang perbedaan keyakinan antara Bani Isra'il, kaum musyrikin
dengan umat Islam, padahal mereka semua sama-sama mengagungkan Nabi Ibrahim. Pengagungan
yang sama itu, bahkan seharusnya dapat menjadi titik temu antar mereka semua. Ayat ini
dapat dihubungkan ke kisah manusia pada 2:30 (*wa* pada awal ayat sebagai penghubung:
"Dan ingatlah pula kisah berikut"). Nabi Ibrahim digelar dengan *khalīlullāh*/kekasih
Allah. Ada yang berpendapat nama itu dari *ab* (ayah) + *raḥīm* (penuh kasih); ada yang
berpendapat dari bahasa Ibrani *Abram* (ayah kelompok manusia yang banyak). Sejarawan
berpendapat — seperti dikemukakan Thahir Ibn 'Asyur — bahwa beliau lahir di wilayah
Kasdim atau Kaldan tahun sekitar 4000 tahun yang lalu, yakni pada 1996 sebelum Masehi,
kemudian pindah bersama ayahnya ke Harran, berkunjung ke Mesir, dan wafat tahun 1773 SM
(D-131). Firman-Nya *wa idhi ibtalā ibrāhīma rabbuhu bi-kalimātin fa-atammahunna* —
"dan ingatlah pula, ketika Nabi Ibrahim diuji Tuhannya dengan beberapa kalimat" —
**tidak dijelaskan oleh penggalan ayat ini apa makna kalimat-kalimat itu. Tidak
diketahui juga melalui ayat-ayat ini dan atau melalui Sunnah yang shahih bagaimana cara
Allah mengujinya.** Memang ada sejumlah pendapat ulama tentang jenis ujian-ujian
tersebut: ada yang menyebutnya sepuluh macam ujian, bahkan ada yang mengatakan empat
puluh; sepuluh di antaranya disebut dalam QS. at-Taubah [9]:112, al-Ahzab [33]:35, dan
al-Ma'arij [70]:22–34. Betapapun terdapat perbedaan pendapat, diduga kuat bahwa
kalimat-kalimat itu merupakan perintah-perintah dan larangan-larangan tertentu. Redaksi
*fa-atammahunna*/maka dia menyempurnakannya memberi kesan bahwa perintah dan larangan
itu cukup berat, dan beliau tidak menunda-nunda pemenuhan perintah itu. Karena
keberhasilan itu Allah berfirman, "Sesungguhnya Aku akan menjadikanmu imam bagi seluruh
manusia" — sebagaimana Adam menjadi patron bagi seluruh manusia. Nabi Musa adalah Nabi
dan Rasul, sedangkan Nabi Harun adalah Nabi yang membantu beliau; kendati demikian,
risalah kenabian di kalangan Bani Isra'il tidak berlanjut pada keturunan Nabi Musa,
tetapi pada keturunan Harun. Ayat ini juga mengisyaratkan bahwa kepemimpinan dan
keteladanan harus berdasarkan kepada keimanan dan ketakwaan, pengetahuan, dan keberhasilan
dalam aneka ujian. Islam menilai kepemimpinan bukan hanya sekadar kontrak sosial, tetapi
harus terjalin hubungan yang harmonis antara yang diberi wewenang memimpin dengan Tuhan.
Firman-Nya *lā yanālu ʿahdī al-ẓālimīn* menunjukkan bahwa perolehan kepemimpinan lebih
banyak merupakan anugerah, bukan upaya manusia — ayat itu tidak menyatakan "janji-Ku
tidak diperoleh oleh orang-orang zalim", tetapi justru janji yang menjadi pelaku
(subjek), yang tidak menemui atau mendapatkan mereka.

**Tahlili.** Ibrahim diuji Tuhan dengan beberapa kalimat dengan menugaskan perintah dan
larangan, seperti membangun Ka'bah, membersihkannya dari segala macam kemusyrikan,
mengorbankan anaknya Ismail, menghadapi raja Namrud, dan sebagainya. Menurut Mahmud
Zahram, Ibrahim telah diberi bermacam-macam pengalaman ujian dan cobaan. Allah tidak
menerangkan macam-macam kalimat yang telah ditugaskan kepada Nabi Ibrahim — hal ini
memberi petunjuk bahwa tugas itu besar, berat dan banyak. Perkataan "Sesungguhnya Aku
akan menjadikan kamu imam bagi seluruh manusia," tidak ada hubungannya dengan kalimat
yang sebelumnya, karena tidak ada kata penghubung (*ʿaṭf*) pada permulaan kalimat
tersebut. Menurut Muhammad Abduh, kalimat tersebut adalah kalimat yang berdiri sendiri,
tidak ada hubungannya dengan kalimat yang sebelumnya (D-128). Maksudnya ialah bahwa
pangkat imam (nabi dan rasul) adalah semata-mata pangkat yang dianugerahkan oleh Allah
dan hanya Dia sendiri yang menetapkan kepada siapa pangkat itu akan diberikan-Nya. Tidak
semua manusia dapat mencapainya sekalipun dia telah melaksanakan segala perintah dan
menghentikan segala larangan Allah. Setelah dianugerahi pangkat "imam" itu, Nabi Ibrahim
berdoa agar pangkat itu dianugerahkan pula kepada keturunannya — doa yang sesuai dengan
sunatullah dan terbukti dikabulkan (semua rasul sesudahnya berasal dari keturunannya).
Dari firman "Janji-Ku (ini) tidak mengenai orang-orang yang zalim" dapat dipahami bahwa
di antara keturunan Nabi Ibrahim itu ada orang-orang zalim (as-Saffat/37:113;
az-Zukhruf/43:28). "Zalim" itu bermacam-macam: terhadap diri sendiri dan terhadap
makhluk. Bagi seorang imam tidak boleh ada sifat zalim.

**Ringkas.** Dan ingatlah juga, wahai Nabi Muhammad, kisah ketika Nabi Ibrahim diuji oleh
Tuhannya dengan beberapa kalimat, yakni sejumlah tugas dan kewajiban, lalu dia
melaksanakannya dengan sangat baik dan sempurna. Dia, Allah, berfirman, "Sesungguhnya
Aku menjadikan engkau sebagai pemimpin dan teladan bagi seluruh manusia." Dia, Ibrahim,
berkata, "Dan apakah janji-Mu itu berlaku juga bagi sebagian dari anak cucuku?" Allah
berfirman, "Benar, tetapi janji-Ku itu tidak berlaku bagi orang-orang zalim."

**Perbandingan — lihat §5.7.3.** Keempat uraian sepakat: Ibrahim diuji dengan beberapa
kalimat (perintah/ketentuan) dan melaksanakannya dengan sempurna, lalu diangkat menjadi
imam bagi seluruh manusia; beliau memohon agar keturunannya juga dijadikan imam; Allah
menjawab janji itu tidak sampai kepada orang-orang yang zalim; kepemimpinan tidak
diwariskan oleh darah. Perbedaannya justru pada APA isi ujian itu dan APA hubungan ujian
dengan pengangkatan. Hamka paling merinci ujian itu sebagai daftar peristiwa dengan dua
riwayat berantai dan paling tegas pada logika "setelah lulus... barulah Tuhan memberikan
jabatan" — imamah adalah imbalan atas kelulusan ujian; imamah di sini adalah imamat
agama, bukan kerajaan/dinasti. Al-Mishbah paling menahan diri: makna kalimat-kalimat itu
TIDAK dijelaskan ayat dan TIDAK diketahui pula melalui Sunnah yang shahih; pendapat
ulama berkisar sepuluh sampai empat puluh; dan ia paling menekankan dimensi
historis-biografis serta teori kepemimpinan Islam (bukan kontrak sosial; *lā yanālu*
menunjukkan janji sebagai subjek). Tahlili paling sistematis dan satu-satunya yang
mengutip Muhammad Abduh: kalimat "innī jāʿiluka…" berdiri sendiri tanpa *ʿaṭf*,
sehingga pangkat imam adalah semata anugerah kehendak Allah, BUKAN karena Ibrahim
menyelesaikan tugas (D-128) — bertolak belakang secara halus dengan logika "imbalan
atas kelulusan" pada Hamka. Ringkas paling ringkas: hanya menyebut "sejumlah tugas dan
kewajiban" dan memakai rumusan Al-Mishbah "pemimpin dan teladan".

### §5.5 — QS 2:125 (Ka'bah tempat berkumpul dan aman; Maqam Ibrahim; perintah membersihkan Baitullah)

**Hamka (hlm. 295–298).** "Dan (ingatlah) tatkala telah Kami jadikan rumah itu tempat
berhimpun bagi manusia." Allah telah menyuruhkan kepada Ibrahim menjadikan rumah itu,
yaitu Ka'bah atau Masjidil Haram, menjadi tempat berhimpun manusia untuk beribadat,
supaya mereka dapat berkumpul ke sana mengerjakan haji setiap tahun. "Dan (tempat)
aman." Tempat itu pun dijadikan tempat yang aman sentosa — barangsiapa yang masuk ke
dalam pekarangan Masjidil Haram itu, terjaminlah keamanannya, bukan saja manusia, bahkan
juga binatang-binatang perburuan (ali Imran 3:97). Demikianlah peraturan mensucikan tanah
itu yang dimulai oleh Nabi Ibrahim, telah dipelihara turun-temurun oleh bangsa Arab,
walaupun dalam masa-masa mereka telah bertolak kepada menyembah berhala. "Dan jadikanlah
sebagian dari makam Ibrahim menjadi tempat sembahyang." Makam Ibrahim, yang berarti
tempat berdiri Ibrahim, ialah sebuah batu tempat Nabi Ibrahim berdiri ketika beliau
membangun Ka'bah; bilamana bertambah tinggi dinding Ka'bah itu, datanglah Ismail
puteranya mengantarkan batu-batu bangunan ke tangan beliau, dan naiklah pula Ismail ke
atas batu itu (riwayat Bukhari). Menurut riwayat dari Ibnu Abbas, dahulu batu Makam
Ibrahim itu termasuk menjadi dinding Ka'bah. Menurut riwayat dari al-Baihaqi dari Abdul
Razzaq, Umar bin Khathablah yang membawa batu itu dari Ka'bah dan membinanya di tempat
tersendiri. Menurut Ibnu Abi Hatim dari Hadis Jabir, seketika Rasulullah mengerjakan haji
dan tawaf, Umar bertanya kepada Rasulullah: "Makam Ibrahim?" Rasulullah menjawab: "Ya!"
Menurut Hadis Muslim, setelah selesai tawaf, beliau sembahyang dua rakaat di belakang
Makam Ibrahim itu. Menurut riwayat dari Tabi'in Mujahid, yang dikatakan Makam Ibrahim
itu ialah seluruh pekarangan Masjidil Haram itu. Hamka mencatat pula sejarah modern:
usaha Raja Saud (1958) merombak dan memperbesar Masjidil Haram; pada bulan Rajab 1387
(1967) Raja Faisal merombak bangunan yang melingkungi makam yang lama, menggantinya
dengan satu bangunan kecil memakai keranda tembaga dan kaca pembesaran; di zaman
raja-raja dahulu bekas jejak kaki Nabi Ibrahim diberi pertanda dengan perak (D-126).
"Dan telah Kami perintahkan kepada Ibrahim dan Ismail supaya mereka berdua membersihkan
rumahKu itu untuk orang-orang bertawaf, dan orang-orang yang i'tikaf dan orang-orang
yang ruku' serta sujud." Tuhan menyebut rumah itu sebagai RumahKu, sehingga disebut
Baitullah, untuk mengangkat kehormatan rumah itu. Ayat ini diturunkan di Madinah, setelah
Nabi Muhammad diusir oleh kaumnya dari Makkah — keterangan kontekstual, bukan sabab
berantai (§5.8). Ketika ayat ini turun, Ka'bah telah kotor karena di sana telah
ditegakkan 360 berhala, dan orang musyrikin mengerjakan tawaf dengan kotor. Setelah 17
bulan Rasulullah pindah ke Madinah, datanglah perintah memutarkan kembali Kiblat dari
Baitul Maqdis kepada Ka'bah; tahun kedelapan Hijriyah Makkah ditaklukkan; tahun kesembilan
Abu Bakar menjadi Amirul-Haj; tahun kesepuluh beliau memimpin sendiri Haji Wada'. Menurut
Hadis Bukhari, Allah telah menjadikan Tanah Makkah itu Tanah Haram sejak Tuhan menjadikan
semua langit dan bumi, dan akan tetap menjadi Tanah Haram sampai Hari Kiamat.

**Al-Mishbah (hlm. cetak ±319–321).** Setelah ayat lalu menjelaskan satu sisi dari
keutamaan Nabi Ibrahim, kini dijelaskan sisi lainnya, yaitu keterlibatan beliau bersama
putranya membangun kembali dan membersihkan Ka'bah, rumah peribadatan pertama yang
dibangun untuk manusia. Karena kepemimpinan dan keteladanannya itu, ratusan juta manusia
sejak dahulu hingga kini meneladani beliau — yang paling jelas adalah melaksanakan haji
di Baitullah, Mekah. "Dan (ingatlah) pula, ketika Kami Yang Maha Kuasa menjadikan rumah
yang dibangun kembali oleh Nabi mulia itu yakni Baitullah di Mekah sebagai *mathābatan*,
yakni tempat berkumpul bagi manusia sehingga setiap mereka berpencar mereka menjadikannya
patokan, dari saat ke saat mereka rindu untuk kembali mengunjunginya, dan di samping itu
Dia Yang Maha Kuasa menjadikannya pula tempat yang aman." Kata *mathābatan* adalah tempat
berkumpul atau berlindung, atau tempat memperoleh ganjaran pahala atas ibadah haji, umrah,
atau ibadah lainnya dengan ganjaran berlipat ganda, yang mencapai seratus ribu kali lipat,
dibanding dengan ibadah di tempat lain (D-132). Ka'bah dinamai *bait* yang berarti rumah,
karena rumah adalah tempat kembali untuk beristirahat. Baitullah itu dilukiskan sebagai
*amnan*. Kata *amn* bermakna keamanan. Ini bukan berarti bahwa Ka'bah yang memberi
keamanan, tetapi perintah kepada manusia untuk memberi rasa aman kepada siapa yang
berkunjung dan masuk ke Ka'bah. Ka'bah yang dilukiskan sebagai *amnan* memberi kesan
bahwa keamanan itu bukan saja menyatu dengan Ka'bah, tetapi wujudnya sendiri adalah
keamanan. Selanjutnya, seluruh manusia yang berkunjung ke sana, diajak: jadikanlah Maqam
Ibrahim tempat shalat. *Maqām* adalah tempat berdiri. Maqam Ibrahim adalah tempat beliau
berdiri ketika membangun Ka'bah. Ada yang memahami bahwa Maqam Ibrahim adalah seluruh
arah di mana Ka'bah itu mengarah / seluruh Mesjid al-Haram. Ada juga yang memahami
istilah itu sebagai satu tempat yang ditandai oleh sebuah batu bekas telapak kedua kaki
Ibrahim, di mana beliau pernah shalat. Batu tersebut kini diletakkan di dalam sebuah
bejana kaca. Dahulu, batu itu diletakkan berdempet dengan Ka'bah, kemudian Umar
menempatkannya di tempat yang sekarang ia berada. Banyak ulama memahami bahwa Maqam
Ibrahim yang dimaksud oleh ayat ini adalah keseluruhan arah batu itu. Dahulu, kaum
muslimin enggan shalat di belakang maqam; Umar mengusulkan kepada Nabi agar arah di mana
Maqam itu berada dibenarkan pula untuk menjadi tempat shalat. Usul Umar itu diperkenankan
Allah, maka turunlah perintah menjadikan Maqam Ibrahim sebagai tempat shalat. Lanjutan
ayat memerintahkan: "Bersihkanlah rumah-Ku untuk orang-orang yang thawaf, dan yang
i'tikaf, serta yang ruku' sujud" — dari segala macam najis lahir dan batin. Dua bentuk
kegiatan terakhir ini tidak disertai dengan kata "dan" (ruku' dan sujud), agar tidak
dipahami sebagai dua kegiatan yang berbeda — keduanya satu kegiatan, yaitu salat.

**Tahlili.** Diperintahkan kepada Nabi Muhammad dan kaum Muslimin agar mengingat ketika
Allah menjadikan Ka'bah sebagai tempat berkumpul manusia, tempat yang aman, dan menjadikan
Maqam Ibrahim sebagai tempat salat. Maqam Ibrahim ialah tempat berpijak bagi Ibrahim
ketika membangun Ka'bah. Ada dua faedah yang dapat diambil sehubungan dengan didirikannya
Ka'bah: Pertama, tempat berkumpul bagi manusia untuk ibadah — sejak zaman dahulu sampai
saat ini Ka'bah atau Mekah telah menjadi tempat berkumpul manusia dari segala penjuru
dalam rangka menghormati dan melaksanakan ibadah haji; hati mereka merasa tenteram tinggal
di sekitar Ka'bah, dan setelah kembali ke tanah air, hati dan jiwa mereka senantiasa
tertarik kepadanya. Kedua, Allah menjadikannya sebagai tempat yang aman — orang-orang
Arab terkenal dengan sifat suka menuntut bela, kecuali bila mereka menemui orang itu di
Tanah Haram, mereka tidak mengganggu sedikit pun; banyak usaha untuk menguasai Tanah
Haram atau merusak Ka'bah selalu digagalkan Allah, seperti usaha Abrahah (al-Fil/105:1–5;
al-'Ankabut/29:67). Allah memerintahkan agar Maqam Ibrahim dijadikan sebagai tempat
salat — faedahnya ialah untuk menghadirkan perintah itu di dalam pikiran; maksud ayat
ialah: orang-orang dahulu yang beriman kepada Ibrahim diperintahkan agar menjadikan
sebagian Maqam Ibrahim sebagai tempat salat, dan perintah itu ditujukan pula kepada
orang-orang yang datang kemudian. Allah memerintahkan Nabi Ibrahim membersihkannya dalam
arti yang sebenarnya (dari najis) dan dalam arti kiasan (dari syirik dan perbuatan
terlarang). Allah menamakan Ka'bah yang didirikan itu dengan "Rumah Allah" (Baitullah) —
bukan berarti Allah tinggal di dalam atau di sekitar Ka'bah, melainkan agar manusia
merasa dirinya dapat langsung menyampaikan pujian, syukur, permohonan pertolongan dan doa
kepada Allah; dengan adanya tempat dan arah tertentu, manusia dapat menambah imannya
setiap saat.

**Ringkas.** Dan ingatlah, wahai Nabi Muhammad, ketika Kami menjadikan rumah ini, yakni
Kakbah, sebagai tempat berkumpul yang sering dikunjungi, baik pada hari-hari biasa maupun
pada musim umrah dan haji, dan juga tempat yang aman bagi manusia. Dan jadikanlah maqam
Ibrahim itu, yakni pijakan Ibrahim ketika membangun Kakbah, sebagai tempat salat. Dan
telah Kami perintahkan kepada Ibrahim dan Ismail, "Bersihkanlah rumah-Ku dari segala
bentuk najis, kemusyrikan, dan hal-hal yang tidak pantas diletakkan dan dilakukan di sana
sesuai tuntunan agama untuk orang-orang yang tawaf, orang yang iktikaf, orang yang salat
yang selalu melakukan rukuk dan sujud!"

**Perbandingan.** Keempat uraian sepakat: Ka'bah dijadikan tempat berkumpul manusia dan
tempat yang aman; Maqam Ibrahim dijadikan tempat salat; Ibrahim dan Ismail diperintahkan
membersihkan Baitullah untuk orang-orang yang tawaf, iktikaf, rukuk dan sujud.
Perbedaannya pada kedalaman uraian tiap frasa. Hamka paling historis-naratif: Ka'bah
sebagai Tanah Haram yang disucikan sejak Ibrahim dan dipelihara turun-temurun oleh bangsa
Arab walau mereka menyembah berhala; Maqam Ibrahim diuraikan dengan rantai riwayat
(Bukhari, Ibn Abbas, al-Baihaqi/Abdul Razzaq, Jabir, Muslim) plus pendapat Mujahid
(seluruh pekarangan Masjidilharam) plus sejarah modern (1958, 1967 — D-126); dan ia
satu-satunya yang mengaitkan ayat ini ke konteks Madinah (turun setelah Nabi diusir dari
Makkah; 360 berhala; perintah kiblat 17 bulan setelah hijrah; Fath Makkah tahun 8 H;
Haji Wada' tahun 10 H). Al-Mishbah paling leksikal-teologis: tiga makna *mathābah*
(termasuk ganjaran 100.000 kali lipat — D-132); *bait* sebagai rumah tempat kembali
beristirahat; *amnan* sebagai keamanan itu sendiri (bukan sekadar tempat memperoleh
keamanan); dua pendapat tentang Maqam Ibrahim; kisah Umar mengusulkan salat di arah
Maqam; analisis rukuk dan sujud tanpa kata "dan" sebagai satu kegiatan (salat). Tahlili
paling sistematis-pastoral: dua faedah Ka'bah; faedah perintah Maqam Ibrahim
(menghadirkan perintah di dalam pikiran); membersihkan dalam arti hakiki dan kiasan;
hikmah penamaan Baitullah. Ringkas paling ringkas dan CAMPURAN terhadap Al-Mishbah
(lihat §5.6).

### §5.6 — Pola Kemenag ringkas terhadap Al-Mishbah (D-121)

**Temuan: pola 2:81–105 (ringkas = parafrasa dekat Al-Mishbah) KEMBALI pada 2:122–123,
dan CAMPURAN pada 2:121, 2:124, 2:125.** Setelah PUTUS pada 2:106–120 (pola campuran
yang berlanjut, materi khas Al-Mishbah absen total pada 2:116–119), rentang 2:121–125
menunjukkan kembalinya kedekatan ringkas–Al-Mishbah — paling kuat pada 2:122, kuat pada
2:123, dan longgar pada 2:121, 2:124, 2:125. Bukti kata-per-kata per ayat:

- **2:121 — CAMPURAN.** Yang sama antara ringkas dan Al-Mishbah: identifikasi
  Yahudi–Nasrani sebagai penerima Kitab (Taurat dan Injil) dan gagasan "membaca dan
  mengikuti ajarannya sebagaimana mestinya" — sejajar dengan gabungan makna *yatlu*
  (membaca + mengikuti) pada Al-Mishbah — serta "tidak melakukan perubahan apa pun
  terhadap Kitab Suci itu", yang sejajar dengan "tanpa melakukan atau mempercayai
  perubahan yang ada" pada Al-Mishbah. Materi khas Al-Mishbah TIDAK MUNCUL pada
  ringkas: bingkai "obyektivitas Al-Qur'an mencapai puncaknya" setelah ancaman 2:120;
  penegasan "Al-Qur'an tidak menggeneralisir" dan kelompok yang benar itu "tidak banyak"
  (mengaitkan ke ayat 100); uraian leksikal *yatlu*; ajakan Allah pada akhir kelompok
  yang mengulang ajakan awal (2:40). Materi yang hanya ada pada ringkas: "yakni kitab
  suci sebelum mengalami perubahan"; "dengan iman yang sebenar-benarnya, di antaranya
  iman kepada para nabi, termasuk nabi terakhir, Muhammad"; "mereka itulah orang-orang
  yang ingkar"; "rugi dan celaka dalam pandangan Allah".
- **2:122 — TURUNAN DEKAT (hampir verbatim).** Paragraf penutup ringkas adalah parafrasa
  dekat Al-Mishbah, hampir kata-per-kata: Al-Mishbah: "Ayat ini membuktikan bahwa Allah
  sangat kasih kepada hamba-hamba-Nya. Yang berulang-ulang durhaka pun tetap diajak, dan
  diberi nikmat. Bani Isra'il yang dianugerahi aneka nikmat tetap diajak. Semoga dengan
  ajakan ini mereka dapat insaf dan beriman kepada Nabi Muhammad saw. Selanjutnya ayat
  123 mengingatkan mereka dan semua orang agar mempersiapkan diri menghadapi hari
  Kemudian." Ringkas: "Ini menunjukkan bahwa Allah benar-benar sangat menyayangi
  hamba-Nya. Meskipun Bani Israil telah berkali-kali melakukan pelanggaran, mereka tetap
  saja diajak dengan harapan mereka dapat percaya kepada Nabi Muhammad. Selanjutnya, ayat
  123 mengingatkan mereka dan semua orang untuk mempersiapkan diri menghadapi hari
  Kiamat." Korespondensi: "membuktikan" → "menunjukkan"; "sangat kasih kepada
  hamba-hamba-Nya" → "benar-benar sangat menyayangi hamba-Nya"; "Yang berulang-ulang
  durhaka pun tetap diajak" → "Meskipun Bani Israil telah berkali-kali melakukan
  pelanggaran, mereka tetap saja diajak"; "Semoga dengan ajakan ini mereka dapat insaf
  dan beriman kepada Nabi Muhammad saw" → "dengan harapan mereka dapat percaya kepada
  Nabi Muhammad"; "Selanjutnya ayat 123 mengingatkan mereka dan semua orang agar
  mempersiapkan diri menghadapi hari Kemudian" → "Selanjutnya, ayat 123 mengingatkan
  mereka dan semua orang untuk mempersiapkan diri menghadapi hari Kiamat". Materi yang
  hanya ada pada ringkas: rincian nikmat "kebebasan dari kejaran Firaun, diutusnya
  banyak rasul, dan diturunkannya kitab-kitab suci" dan "dengan banyaknya para nabi yang
  diutus kepada kamu". Materi khas Al-Mishbah yang absen pada ringkas: analisis mengapa
  2:122 sama persis dengan 2:47 (konteks penutup vs pembuka) dan kutipan al-Harrālī via
  al-Biqāʿī. Meski demikian, ini adalah ayat dengan kedekatan ringkas–Al-Mishbah
  terkuat sejak 2:101–105.
- **2:123 — TURUNAN DEKAT (parafrasa).** Penutup ringkas adalah parafrasa dekat rumusan
  pokok Al-Mishbah: Al-Mishbah: "Ayat ini mengingatkan Bani Isra'il... agar jangan
  menduga bahwa kenikmatan dan keistimewaan yang diraih oleh seseorang atau suatu
  masyarakat merupakan jaminan kecintaan Allah terhadap mereka. Jangan duga bahwa yang
  demikian itu adalah jaminan surga. Betapapun banyak limpahan nikmat Allah di dunia, itu
  sama sekali bukan bukti bahwa di akhirat pun akan demikian." Ringkas: "Ini
  mengisyaratkan bahwa berbagai kenikmatan di dunia yang Allah berikan kepada Bani Israil
  dan umat lain tidak menjamin hal serupa akan Allah berikan kepada mereka di akhirat."
  Materi khas Al-Mishbah TIDAK MUNCUL pada ringkas: analisis pertukaran susunan
  ʿadl/syafa'ah antara 2:48 dan 2:123 dan penutup "akhir rangkaian ditutup sebagaimana
  awalnya dimulai" (2:40–48). Materi yang hanya ada pada ringkas: "keadaan yang sangat
  mengerikan di hari Kiamat" dan "tebusan dalam bentuk apa pun".
- **2:124 — CAMPURAN.** Yang sama: "beberapa kalimat, yakni sejumlah tugas dan
  kewajiban" (sejajar dengan Al-Mishbah: "perintah-perintah dan larangan-larangan
  tertentu") dan — yang paling khas — "pemimpin dan teladan bagi seluruh manusia"
  (persis rumusan Al-Mishbah: "Imam adalah pemimpin atau teladan"). Materi khas
  Al-Mishbah TIDAK MUNCUL pada ringkas: penjelasan bahwa makna kalimat-kalimat itu
  tidak dijelaskan ayat dan tidak diketahui melalui Sunnah yang shahih; pendapat
  sepuluh sampai empat puluh ujian (9:112, 33:35, 70:22–34); biografi Ibrahim (nama
  *khalīlullāh*, *ab* + *raḥīm*, *Abram*, lahir ~1996 SM, wafat 1773 SM); contoh
  Musa–Harun; teori kepemimpinan bukan kontrak sosial; analisis *lā yanālu* (janji
  sebagai subjek). Materi yang hanya ada pada ringkas: rumusan permohonan Ibrahim
  sebagai pertanyaan ("Dan apakah janji-Mu itu berlaku juga bagi sebagian dari anak
  cucuku?") dan jawaban "Benar, tetapi janji-Ku itu tidak berlaku bagi orang-orang
  zalim."
- **2:125 — CAMPURAN.** Yang sama: "tempat berkumpul yang sering dikunjungi, baik pada
  hari-hari biasa maupun pada musim umrah dan haji" (sejajar dengan Al-Mishbah: "dari
  saat ke saat mereka rindu untuk kembali mengunjunginya"); "pijakan Ibrahim ketika
  membangun Kakbah" (sejajar dengan Al-Mishbah: "tempat beliau berdiri ketika membangun
  Ka'bah"); "Bersihkanlah rumah-Ku dari segala bentuk najis, kemusyrikan" (sejajar
  dengan Al-Mishbah: "dari segala kekotoran lahir dan batin"). Materi khas Al-Mishbah
  TIDAK MUNCUL pada ringkas: tiga makna *mathābah* (termasuk ganjaran 100.000 kali
  lipat); *bait* sebagai rumah tempat kembali beristirahat; *amnan* sebagai keamanan
  itu sendiri; dua pendapat tentang Maqam Ibrahim; kisah Umar mengusulkan salat di arah
  Maqam; analisis rukuk dan sujud tanpa kata "dan" sebagai satu kegiatan; seruan
  universal "wahai manusia seluruhnya, berkunjunglah ke sana". Materi yang hanya ada
  pada ringkas: "baik pada hari-hari biasa maupun pada musim umrah dan haji" dan
  "hal-hal yang tidak pantas diletakkan dan dilakukan di sana sesuai tuntunan agama".

**Kesimpulan.** (a) Klaim "ringkas = parafrasa/padatan Al-Mishbah" yang PUTUS pada
2:106–120 **KEMBALI pada 2:122–123** — 2:122 adalah parafrasa hampir verbatim, 2:123
parafrasa dekat pada rumusan pokoknya. (b) Pada 2:121, 2:124, dan 2:125 hubungan
ringkas–Al-Mishbah tetap CAMPURAN: kerangka dan frasa kunci sejajar, tetapi materi khas
Al-Mishbah mayoritas absen dan ringkas membawa rumusan sendiri. (c) Pola rentang ini
dengan demikian TIDAK seragam: turunan dekat pada dua ayat tengah, campuran pada tiga
ayat lainnya — berbeda dari 2:81–105 (turunan dekat merata) maupun 2:106–120 (campuran
merata). (d) Ringkas tetap BUKAN saksi independen — ia merangkum dari kumpulan sumber
yang sama (termasuk Al-Mishbah, tahlili, dan Jalalayn) — tetapi derajat kedekatannya
dengan Al-Mishbah pada 2:122–123 jauh lebih tinggi daripada 2:116–120. (e) Temuan ini
DRAF (D-121): perlu konfirmasi ke cetakan *Tafsir Ringkas/Wajiz* sebelum dijadikan
kesimpulan final dossier. Kemungkinan yang perlu dicek: apakah kembalinya pola turunan
pada 2:122–123 menandai pergantian sumber/penyusun ringkas pada Kelompok VIII, atau
hanya kebetulan pemadatan.

### §5.7 — Pluralitas sensitif (pendapat berlabel sumber, bukan satu keputusan)

- **§5.7.1 — Siapa "orang-orang yang diberi Kitab" dan apa "sebenar-benar bacaan"
  (2:121).** Hamka: ayat ini diterapkan kepada kaum Muslimin dan Al-Qur'an — siapa yang
  membaca Al-Qur'an dengan sebenar-benarnya (difahamkan dan diikuti) itulah yang beriman;
  *yatlu* = membaca dan mengikuti (gabungan dua pendapat ahli tafsir). Al-Mishbah:
  segolongan Ahl al-Kitab (Taurat atau Taurat dan Injil) yang membaca redaksi asli
  kitabnya dengan tekun, mempelajari kandungannya, dan mengamalkannya; *yatlu* pada
  mulanya berarti mengikuti — gabungan makna membaca + mengikuti. Tahlili: Yahudi
  (Taurat) dan Nasrani (Injil); definisi Ibnu Mas'ud dan Ibnu 'Abbas: menghalalkan yang
  dihalalkannya, mengharamkan yang diharamkannya, tidak memalingkan perkataan dari
  tempatnya. Ringkas: Yahudi-Nasrani yang membaca tanpa perubahan; iman itu mencakup
  iman kepada para nabi, termasuk Nabi Muhammad; yang dimaksud "kitab suci sebelum
  mengalami perubahan". Jalalayn (sekunder): ayat turun tentang rombongan dari Abessinia
  yang masuk Islam (D-125). Disajikan berlabel; dossier tidak memutuskan.
- **§5.7.2 — Mengapa 2:122–123 mengulangi 2:47–48 (2:122–123).** Hamka: 2:122 adalah
  kunci/penutup atas 81 ayat peringatan sejak 2:40 (D-133); kemuliaan Bani Israil karena
  ajaran yang dipegang, bukan darah keturunan. Al-Mishbah: pengulangan menunjukkan
  keterpaduan akhir dan awal (al-Harrālī via al-Biqāʿī); 2:47 konteks pembuka, 2:122
  konteks penutup; pertukaran susunan ʿadl/syafa'ah pada 2:123 vs 2:48 karena sudut
  pandang jiwa yang berbeda (memberi vs ingin ditolong). Tahlili: 2:122 karena sifat dan
  cita-cita mulia mereka; 2:123 peringatan menjaga diri dengan perintah dan larangan.
  Ringkas: 2:122 karena banyaknya nabi yang diutus kepada mereka; 2:123 karena
  kenikmatan dunia tidak menjamin akhirat. Disajikan berlabel; dossier tidak memutuskan.
- **§5.7.3 — Apa "kalimat-kalimat" ujian Ibrahim; apakah imamah imbalan atau anugerah
  (2:124).** Hamka: kalimat-kalimat itu adalah ketentuan-ketentuan Tuhan yang dapat
  dirinci (menentang ayah/kaum, dibakar, hijrah, tua tak berputra, perintah menyembelih
  putra) dengan dua riwayat berantai (Ibn Abbas; al-Hasan — bintang, bulan, matahari,
  hijrah, menyembelih, usia 80 tahun, D-127); imamah diberikan SETELAH lulus ujian
  ("barulah Tuhan memberikan jabatan"). Al-Mishbah: makna kalimat-kalimat itu TIDAK
  dijelaskan ayat dan TIDAK diketahui melalui Sunnah yang shahih; pendapat ulama sepuluh
  sampai empat puluh (sepuluh di antaranya pada 9:112, 33:35, 70:22–34); diduga kuat itu
  perintah dan larangan tertentu; dan *lā yanālu* menunjukkan perolehan kepemimpinan
  lebih banyak anugerah daripada upaya manusia. Tahlili: kalimat-kalimat itu perintah dan
  larangan (membangun Ka'bah, membersihkannya, mengorbankan Ismail, menghadapi Namrud;
  menurut Mahmud Zahram termasuk perjalanan Syam–Hijaz); mengutip Muhammad Abduh bahwa
  "innī jāʿiluka…" adalah kalimat mandiri tanpa *ʿaṭf* — pangkat imam semata anugerah
  kehendak Allah, BUKAN karena Ibrahim menyelesaikan tugas (D-128). Ringkas: "sejumlah
  tugas dan kewajiban" — tidak merinci. Disajikan berlabel; dossier tidak memutuskan.
  Perbedaan Hamka vs Abduh (via tahlili) adalah pluralitas terpenting pada ayat ini:
  imamah sebagai imbalan kelulusan ujian vs imamah sebagai anugerah murni.
- **§5.7.4 — Apa batas Maqam Ibrahim (2:125).** Hamka: batu tempat Ibrahim berdiri
  ketika membangun Ka'bah (riwayat Bukhari; Ismail naik ke atasnya pula); menurut Ibn
  Abbas dulu bagian dinding Ka'bah; menurut al-Baihaqi/Abdul Razzaq, Umar yang
  memindahkannya ke tempat tersendiri; menurut Mujahid, Maqam Ibrahim ialah seluruh
  pekarangan Masjidilharam (D-126 untuk sejarah modern 1958/1967). Al-Mishbah: Maqam
  Ibrahim adalah tempat beliau berdiri ketika membangun Ka'bah; ada yang memahami
  sebagai seluruh arah di mana Ka'bah mengarah / seluruh Masjidilharam; ada juga yang
  memahami sebagai satu tempat yang ditandai batu bekas telapak kedua kaki Ibrahim
  (kini dalam bejana kaca; dahulu berdempet dengan Ka'bah, kemudian Umar menempatkannya
  di tempat sekarang); banyak ulama memahami yang dimaksud adalah keseluruhan arah batu
  itu; kisah Umar mengusulkan salat di arah Maqam lalu diperkenankan. Tahlili: Maqam
  Ibrahim ialah tempat berpijak bagi Ibrahim ketika membangun Ka'bah; perintah itu
  ditujukan kepada orang dahulu yang beriman kepada Ibrahim dan kepada orang-orang yang
  datang kemudian. Ringkas: "pijakan Ibrahim ketika membangun Kakbah". Catatan kaki
  Kemenag 2019 no. 37 (bacaan langsung Bimas, §3.11): "Maqam Ibrahim adalah tempat
  beliau berdiri saat membangun Ka'bah. Namun, ada juga yang memahaminya sebagai
  Masjidilharam secara umum, sebagaimana ada juga yang memahaminya sebagai tempat beliau
  pernah salat." Disajikan berlabel; dossier tidak memutuskan.
- **§5.7.5 — Apakah kepemimpinan dapat diwariskan (2:124).** Keempat uraian sepakat:
  tidak — janji Allah tidak sampai kepada yang zalim; keutamaan bukan karena keturunan.
  Hamka: imamat agama, bukan kerajaan/dinasti; keturunan yang zalim justru memikul dosa
  berlipat ganda. Al-Mishbah: kepemimpinan bersumber dari Allah, berdasarkan keimanan,
  ketakwaan, pengetahuan, dan keberhasilan dalam ujian; ketaatan kepada pemimpin tidak
  dibenarkan bila bertentangan dengan nilai Ilahi. Tahlili: mustahil pangkat imam
  diberikan kepada orang yang kotor jiwanya; zalim ada macam-macam (terhadap diri sendiri
  dan terhadap makhluk). Ringkas: tidak membahas waris kepemimpinan; hanya menegaskan
  janji tidak berlaku bagi yang zalim.

### §5.8 — Asbabun nuzul (D-125)

Tidak ada riwayat asbabun nuzul berantai yang tervalidasi dalam ketiga tafsir pada sesi
ini untuk 2:121–125. Yang ada hanya DRAF:

- Jalalayn (sekunder, via niadi) pada 2:121: ayat ini diturunkan menceritakan segolongan
  orang yang datang dari Abessinia lalu masuk Islam — tanpa sanad yang dikutip pada laman
  niadi (D-125). Jangan ditampilkan sebagai sabab tervalidasi.
- Hamka pada 2:125: ayat ini diturunkan di Madinah, setelah Nabi Muhammad diusir oleh
  kaumnya dari Makkah — keterangan kontekstual (tempat dan keadaan turun), bukan riwayat
  sabab berantai. Jangan ditampilkan sebagai sabab tervalidasi.
- Tidak ada atribusi sabab pada ringkas 2:121–125 (berbeda dengan ringkas 2:116 yang
  memberi atribusi sabab tanpa sanad).

## §6 — Qiraat dan rasm

Seluruh bagian ini DRAF. **Tidak ada lokus qiraat yang diidentifikasi dari sumber primer
sesi ini.** Tidak ada tabel varian qiraat yang disusun dari ingatan atau agregator.

### §6.1 — Rasm Utsmani vs imla'i

Teks Arab yang dipakai adalah rasm Utsmani Tanzil v1.1 (riwayat Hafs 'an 'Asim), diverifikasi programatis per ayat (lihat §3.6). Catatan yang masih DRAF: (a) rasm Utsmani vs imla'i belum diputuskan sebagai standar tampilan; (b) spasi ganda pada Bimas 2:125 Arab dan Latin (D-94) belum jelas apakah artefak platform atau ciri cetakan; (c) tidak ada anomali U+06D5 pada rentang ini — berbeda dengan 2:114 pada dossier sebelumnya.

### §6.2 — Variasi qiraat yang mungkin perlu diperiksa pada rentang ini (DRAF, belum diperiksa)

- Tidak ada lokus yang diidentifikasi sesi ini dari sumber primer. Jalalayn sekunder
  untuk 2:122–125 belum dibaca sesi ini (D-124) — bila dibaca pada sesi berikut, lokus
  qiraat yang mungkin disebut di sana dicatat di sini, bukan disusun dari ingatan.
- Lokus-lokus lain yang relevan pada rentang ini belum diidentifikasi; daftar lokus
  wajib-periksa ke sumber primer (*Kitāb al-Sab'ah*, *al-Taysīr*, *al-Syāṭibiyyah*,
  *al-Nasyr*, *al-Ṭayyibah*, mushaf Warsy/Qālūn) belum disusun untuk 2:121–125.

### §6.3 — Catatan waqf (dari §3.8)

Selisih waqf Tanzil vs Bimas: 3/5 ayat berbeda (2:121, 2:124, 2:125; sama di 2:122 dan
2:123 — keduanya tanpa waqf di kedua sumber). Selisih ini dicatat sebagai data, bukan
sebagai varian qiraat — keduanya sama-sama riwayat Hafs, perbedaannya pada sistem
tanda waqf, bukan pada bacaan.

## §7 — Daftar DRAF gabungan

49 butir (D-91 s.d. D-139), melanjutkan D-01–D-90 dossier 2:116–120. Nomor gabungan
ini adalah satu-satunya penomoran yang dipakai dalam dossier utama; pemetaan nomor
lokal ketiga tim → nomor gabungan ada di berkas validasi
(`validasi-al-baqarah-2-121-125.md` §2). Status akhir: **42 DRAF, 3 DIPUTUSKAN
(D-92, D-129, D-130), 1 NAIK (D-110), 1 SEBAGIAN TERTUTUP (D-107), 2 DIKOREKSI
(D-136, D-137)** pada daftar ini (butir lintas-dossier lama yang masih terbuka
dicatat pada §9 dengan nomor aslinya).

| # | Butir | Sumber | Status |
|---|---|---|---|
| D-91 | Atribusi terjemahan Indonesia 2019 (Bimas) vs redaksi ketiga (resource 33) — perlu pengecekan langsung ke PDF/cetakan resmi Kemenag 2019 | T-01 | DRAF |
| D-92 | Catatan kaki Kemenag 2019 no. 37 di 2:125 — **ISI SUDAH TERBACA dari Bimas langsung** (koreksi validasi atas klaim tim teks "belum dibaca"; teks no. 37 ada pada daftar `footnotes` payload laman Bimas, kata-per-kata sama dengan bacaan litequran; butir isi D-52 dossier 2:116–120 TERTUTUP) | T-02 | DIPUTUSKAN |
| D-93 | Transliterasi SKB 1987 — audit pilihan Latin Bimas: *isrā'īlażkurū* (2:122); *ni‘matiyal-latī* (2:122); *yaumal lā* (2:123); *syai'aw / ‘adluw / syafā‘atuw* (2:123); *wa iżibtalā* vs *fa atammahunn(a)* vs *wa min żurriyyatī* (2:124); *maṡābatal lin-nāsi*, *wattakhiżū mim maqāmi*, *war-rukka‘is-sujūd(i)* (2:125); *wa may yakfur*, *fa ulā'ika* (2:121) | T-03 | DRAF |
| D-94 | Spasi ganda pada Bimas 2:125: Arab sesudah *muṣallan* ۗ dan Latin sesudah *liṭ-ṭā'ifīna* — spasi ganda di Latin Bimas pertama kali pada seri ini; kemungkinan artefak penanda waqf | T-04 | DRAF |
| D-95 | Tanda waqf Bimas vs Tanzil berbeda pada 3/5 ayat (2:121, 2:124, 2:125; sama di 2:122 dan 2:123 — keduanya tanpa waqf di kedua sumber). Bimas tidak memakai ۖ sama sekali di rentang ini; keempat ۖ Tanzil diganti ۗ; ditambah dua penambahan ۗ yang tidak ada di Tanzil | T-05 | DRAF |
| D-96 | Perbedaan encoding Bimas vs Tanzil: Bimas memakai U+0656 ARABIC SUBSCRIPT ALEF (×6 — kemunculan pertama pada bacaan Bimas seri ini); ṣilah waw U+0657 (×2); dagger alif Bimas 17 vs Tanzil 18 (pertama kalinya Bimas di bawah Tanzil); Bimas tanpa waslah U+0671 (0 vs 14); U+0655 hamzah bawah (×3) dan U+06E4 madda kecil (×4); Bimas menghilangkan tatweel *Ibrāhīm* (×3) tetapi mempertahankan tatweel *shay'an* 2:123 | T-06 | DRAF |
| D-97 | Rukuk 15 = 2:113–121; rukuk 16 = 2:122–129; rub' ke-4 hizb 2 dibuka 2:124 — tiga saksi, belum cek cetakan Mushaf | T-07 | DRAF |
| D-98 | Ejaan "Saheeh" dan edisi Saheeh International — perlu audit terhadap edisi yang dipakai | T-08 | DRAF |
| D-99 | Halaman Mushaf Madinah (kelima ayat hlm. 19; hlm. 19 = 2:120–126, hlm. 20 dibuka 2:127). Dua saksi API sepakat, tetapi tetap DRAF sampai cek cetak | T-09 | DRAF |
| D-100 | Quran.com `text_uthmani` menyisipkan tatweel U+0640 sebelum dagger alif (12 tempat: 2:121 ×5, 2:122 ×2, 2:123 ×1, 2:124 ×2, 2:125 ×2 — terbanyak dalam satu rentang sejauh ini) — perbedaan rendering, bukan teks; kolom Arab prototipe tetap Tanzil | T-10 | DRAF |
| D-101 | AlQuranCloud `quran-uthmani` IDENTIK dengan Tanzil pada 2:121 dan 2:122 (pertama kalinya ada ayat identik dalam satu rentang), berbeda pada 2:123–125 (tanwin terbuka U+06ED, mīm kecil U+06E2, ejaan *Ibrāhīm* U+06E6 tanpa tatweel; waqf sama dengan Tanzil 5/5). Jangan pakai AlQuranCloud sebagai saksi teks Arab | T-11 | DRAF |
| D-102 | Sisipan kurung penjelas dalam terjemahan 2019 ("(pada masa itu)" 2:122; "(membela)" 2:123; "(Allah)", "(Ibrahim)", "(Aku mohon juga)", "(Doamu Aku kabulkan, tetapi)" 2:124; "(Ka‘bah)", "(Ingatlah ketika Aku katakan,)", "(Ingatlah ketika)", "(salat)" 2:125) dicatat sebagai sisipan penjelas/tafsir, bukan terjemahan harfiah | T-12 | DRAF |
| D-103 | 2:122 identik byte-per-byte dengan 2:47 (pengulangan ayat utuh pertama di 2:1–125, terverifikasi programatis; satu-satunya pasangan ayat identik utuh dalam 2:1–125). 2:123 adalah pasangan dekat 2:48 (8 kata pembuka sama, lanjutan berbeda). Segmentasi QAC *yā banī* sebagai satu token (2:122:1, sama seperti 2:47:1) dikonfirmasi tim validasi | T-13 | DRAF |
| D-104 | Tidak ada anomali U+06D5 di rentang ini: Arab Bimas 2:121–125 tidak memuat U+06D5 — pola "ە + tanda waqf" tetap 6 tempat di Surah 2 (2:10, 2:114, 2:219, 2:235, 2:255, 2:282) | T-14 | DRAF |
| D-105 | R33 rentang ini tanpa artefak soft hyphen (0/5 ayat, U+00AD tidak ditemukan) — berbeda dengan 2:119 pada dossier sebelumnya. R33 tetap redaksi ketiga, bukan saksi 2019 | T-15 | DRAF |
| D-106 | Lokus untuk tim lain: *ḥaqqa tilāwatihi* (2:121), ujian Ibrahim dengan *kalimāt* dan imamah (2:124), Maqam Ibrahim sebagai muṣallā (2:125) — diserahkan ke tim Tafsir; tim teks tidak memutuskan | T-16 | DRAF |
| D-107 | Lima lokus 2:124 gagal dibuka pada sesi anotasi dan tidak diulang — **SEBAGIAN TERTUTUP oleh buka-ulang validasi**: 2:124:4 (429) dan 2:124:9 (429) berisi dan naik ke TERVALIDASI tingkat token (akar r-b-b dan j-ʿ-l); 2:124:7, 2:124:12, 2:124:15 tetap gagal (halaman tanpa isi pada buka-ulang) dan tetap DRAF tingkat token | M-01 | SEBAGIAN TERTUTUP |
| D-108 | *n-w-s* (an-nās) DRAF warisan, 2 kemunculan (2:124:10, 2:125:5). Kedua halaman morfologi dibuka sesi ini dan menyatakan akar n-w-s, tetapi status tetap DRAF mengikuti standar §3 — bukti halaman saja tidak menaikkan status tanpa keputusan manusia. Preseden: 2:102:15 | M-02 | DRAF |
| D-109 | *ṣ-l-w* (*muṣallan*, 2:125:11) DRAF; perlu keputusan manusia. Halaman morfologi dibuka sesi ini dan menyatakan akar ṣ-l-w, tetapi akar ṣ-l-w diperdebatkan (ṣ-l-w vs ṣ-l-y) — itulah alasan DRAF warisan "aṣ-ṣalāh" di standar §3. Pertanyaan untuk manusia: apakah DRAF "aṣ-ṣalāh" hanya mencakup lema *aṣ-ṣalāh* itu sendiri (seperti preseden DRAF *qablika* yang tidak meluas ke seluruh akar q-b-l) atau mencakup seluruh lema berakar ṣ-l-w, termasuk *muṣallan*? Sampai diputuskan, *muṣallan* tetap DRAF. *Muṣallan* adalah lema ṣ-l-w pertama di Juz 1 yang bukan *aṣ-ṣalāh* | M-03 | DRAF |
| D-110 | *th-w-b* naik DRAF → TERVALIDASI. *mathābatan* (2:125:4) halaman morfologinya dibuka sesi ini dan menyatakan akar th-w-b; sebelumnya DRAF di 2:103:5 (*mathūbah*, halaman gagal 429). Lokus 2:103:5 tetap DRAF pada tingkat token — dossier 2:101–105 perlu dicatat naik status akarnya, bukan lokusnya | M-04 | NAIK |
| D-111 | *ṣ-ḥ-b* tidak muncul di rentang ini. Tidak ada lokus ṣ-ḥ-b pada 2:121–125, sehingga tidak ada pencatatan baru; status akar TERVALIDASI dari 2:119:9 tetap berlaku, dan lokus lama 2:39:6, 2:81:9, 2:82:6 tetap DRAF tingkat token (jangan ubah berkas dossier lama) | M-05 | DRAF |
| D-112 | Klasifikasi ẓarf per lokus, saksi 11 dan 12. *wa-idhi* (2:124:1, T, tanpa akar) → fungsi (saksi kesebelas); *wa-idh* (2:125:1, T, tanpa akar) → fungsi (saksi kedua belas). Keduanya konsisten dengan *idh* 2:93:1 dan *idhā* 2:76:1, 2:91:1, 2:117:4. Revisi ẓarf D-48 (2:61–65) **tidak diubah** — masih KONFLIK dan menunggu keputusan manusia | M-06 | DRAF |
| D-113 | *yawman* (2:123:2): label N, bukan T. QAC melabeli *yawman* sebagai N (manṣūb nakirah) dengan akar y-w-m → berkonten. Bukan saksi ẓarf bernomor baru karena labelnya N; dicatat sebagai observasi bahwa label T/N QAC tidak selalu sejalan dengan fungsi mafʿūl fīh — klasifikasi seri ini tetap mengikuti ada-tidaknya akar | M-07 | DRAF |
| D-114 | Bayna.co 404. Kelima ayat (2:121–125) mengembalikan 404, sama seperti rentang 2:71–120 — bukan saksi ketiga sesi ini | M-08 | DRAF |
| D-115 | Rub' ۞ di awal 2:124. Baris Tanzil `2|124|…` diawali ۞ — rub' ke-4 hizb 2 dibuka di sini. ۞ bukan token QAC: hitungan 2:124 adalah 23 token spasi − 3 penanda waqf − 1 rub' = 19. Quran.com menempelkan ۞ pada kata pertama, sehingga hitungan `words`-nya tetap 19 | M-09 | DRAF |
| D-116 | Tatweel U+0640 ×4 rentang ini. 2:123:8 *shayʾan*, 2:124:3 *Ibrāhīm*, 2:125:10 dan 2:125:14 *Ibrāhīm*. Deret tatweel antar-rentang (20 rentang) kini 0/4/1/1/1/0/0/5/0/1/0/1/1/1/0/1/1/1/2/**4** — rentang ini menyumbang 4, terbanyak kedua setelah 2:66–70 (5). Tidak ada codepoint baru vs 2:1–120 (U+06E7 pada *Ibrāhīm* sudah ada di 2:61) | M-10 | DRAF |
| D-117 | Nomor halaman Hamka Jilid 1: 2:121 hlm. 288–290; 2:122–123 hlm. 290–291; 2:124 hlm. 293–295; 2:125 hlm. 295–298 (penomoran pemindaian archive.org) — perlu cek cetakan | F-01 | DRAF |
| D-118 | Nomor halaman cetak Al-Mishbah Jilid 1: 2:121 ±311–312; 2:122–123 ±312–313; 2:124 ±315–317; 2:125 ±319–321 (interpolasi dari penanda cetak "312", "317", "319", "322") — perlu cek cetakan | F-02 | DRAF |
| D-119 | Tahlili belum diverifikasi langsung ke situs resmi quran.kemenag.go.id (dibaca via muslimkita.id; silang-cek niadi hanya 2:121 dan 2:125) | F-03 | DRAF |
| D-120 | Ringkas belum diverifikasi ke cetakan *Tafsir Ringkas/Wajiz* (dibaca via litequran.net; silang-cek niadi hanya 2:121 dan 2:125) | F-04 | DRAF |
| D-121 | Pola ringkas vs Al-Mishbah: KEMBALI pada 2:122–123 (turunan dekat), CAMPURAN pada 2:121, 2:124, 2:125 — perlu konfirmasi cetakan *Tafsir Ringkas/Wajiz* | F-05 | DRAF |
| D-122 | Artefak litequran: teks ringkas 2:121 di litequran.net berlanjut melewati batas ayat ("Wahai Bani Israil! Ingatlah nikmat-nikmat-Ku… di antaranya nikmat berupa kebebasan dari ke…"); niadi memotong ringkas 2:121 pada "…celaka dalam pandangan Allah." Batas sebenarnya perlu cek cetakan | F-06 | DRAF |
| D-123 | Silang-cek niadi untuk tahlili dan ringkas 2:122, 2:123, 2:124 belum dilakukan sesi ini (browser 429 saat membuka halaman niadi) | F-07 | DRAF |
| D-124 | Jalalayn sekunder untuk 2:122–125 belum dibaca sesi ini (browser 429); hanya 2:121 yang terbaca via niadi | F-08 | DRAF |
| D-125 | Asbabun nuzul 2:121 (rombongan dari Abessinia masuk Islam) hanya dari Jalalayn sekunder via niadi, tanpa sanad — jangan tampilkan sebagai sabab tervalidasi | F-09 | DRAF |
| D-126 | Klaim Hamka 2:125 tentang sejarah Maqam Ibrahim: pemindahan oleh Umar; renovasi Raja Saud 1958; perombakan Raja Faisal Rajab 1387/1967, keranda tembaga dan kaca pembesaran; pertanda perak pada bekas telapak kaki — perlu cek sumber sejarah | F-10 | DRAF |
| D-127 | Daftar ujian Ibrahim menurut Hamka (riwayat Ibn Ishaq/Ibn Abi Hatim dari Ibn Abbas; al-Hasan: bintang, bulan, matahari, hijrah, menyembelih anak, usia 80 tahun) vs Al-Mishbah (tidak dijelaskan Qur'an/Sunnah sahih; pendapat 10 s.d. 40) — pluralitas, perlu cek periwayatan | F-11 | DRAF |
| D-128 | Pembacaan Muhammad Abduh (via tahlili 2:124) bahwa "innī jāʿiluka…" kalimat mandiri tanpa ʿaṭf sehingga imamah semata anugerah — atribusi sekunder dalam tahlili, belum dicek ke Abduh langsung | F-12 | DRAF |
| D-129 | Isi catatan kaki Kemenag 2019 no. 37 pada 2:125 (Maqam Ibrahim) terbaca via litequran.net — **terkonfirmasi oleh bacaan langsung Bimas** (koreksi validasi; lihat D-92). Status edisi terjemahan litequran tetap DRAF | F-13 | DIPUTUSKAN |
| D-130 | Perbedaan terjemahan 2:125 antara muslimkita.id ("Dan jadikanlah maqam Ibrahim itu tempat salat") dan litequran.net ("Jadikanlah sebagian Maqam Ibrahim sebagai tempat salat") — **DIPUTUSKAN oleh bacaan langsung Bimas**: redaksi 2019 adalah "Jadikanlah sebagian Maqam Ibrahim sebagai tempat salat" (sama dengan litequran); rumusan muslimkita sama persis dengan resource 33 | F-14 | DIPUTUSKAN |
| D-131 | Al-Mishbah 2:124: Ibrahim lahir ~1996 SM (Kasdim/Kaldan, via Thahir Ibn 'Asyur) dan wafat 1773 SM — klaim historis, belum dicek sumbernya | F-15 | DRAF |
| D-132 | Al-Mishbah 2:125: ganjaran ibadah di Baitullah mencapai seratus ribu kali lipat — klaim hadis, sanad dan matan belum dicek sesi ini | F-16 | DRAF |
| D-133 | Hamka 2:122: "81 ayat banyaknya" peringatan Bani Israil sejak 2:40 — hitungan perlu dicek (2:40 s.d. 2:121 = 82 ayat; 2:40 s.d. 2:120 = 81 ayat); Hamka 2:124 menyebut "82 ayat" | F-17 | DRAF |
| D-134 | Rukuk 16 mulai 2:122 dan rub' ke-4 hizb 2 dibuka 2:124 — dari dossier 2:116–120 (tiga saksi), tetap DRAF sampai cek cetakan Mushaf | F-18 | DRAF |
| D-135 | Hamka 2:124 mengutip "Surat 32, as-Sajdah, ayat 34" untuk pengangkatan imam dari pengikut Musa — nomor ayat perlu dicek (as-Sajdah 32:24 yang lazim dirujuk untuk imamah) | F-19 | DRAF |
| D-136 | **Koreksi validasi: lema 49, bukan 48.** Hitung ulang tabel §4.6: 44 akar, lima baris berlema ganda (t-l-w, ʾ-m-n, n-ʿ-m, j-ʿ-l, ʿ-h-d) → 44 + 5 = 49 lema | V-01 | DIKOREKSI |
| D-137 | **Koreksi validasi: 24, bukan 26, lokus fungsi diklasifikasi dari label POS.** 26 lokus fungsi total, dikurangi 2 lokus ẓarf yang halamannya dibuka (2:124:1, 2:125:1) = 24. Hitungan yang benar: 51 dibuka + 5 gagal + 24 dari label POS + 5 nama diri (tidak dibuka) = 85 | V-02 | DIKOREKSI |
| D-138 | **Peringatan validasi: edisi default AlQuranCloud berubah.** Endpoint `/v1/ayah` tanpa edisi kini mengembalikan edisi `quran-uthmani-quran-academy` (berbeda pada 5/5 ayat vs Tanzil) — tim berikutnya wajib memakai edisi `quran-uthmani` eksplisit untuk perbandingan teks Arab | V-03 | DRAF |
| D-139 | Cakupan morfologi validasi sesi ini: 6 lokus dibuka (5 buka-ulang 2:124 + 2:122:1 segmentasi) — 3 berisi dan naik/terkonfirmasi, 3 tetap gagal; total lokus berisi lintas sesi 53/85. Label TERVALIDASI tetap bukan putusan final sebelum verifikasi ulang manusia | V-04 | DRAF |

## §8 — Berkas kerja

- `workspace/goals/qur-an-corpus-lab/hidden_files/dossier-teks-terjemahan-qs-2-121-125.md` — teks Arab (Tanzil v1.1, diverifikasi programatis), terjemahan Kemenag 2019 (bacaan langsung Bimas), Inggris Saheeh International, transliterasi SKB 1987, hitungan token, verifikasi SHA per ayat, redaksi, mushaf/waqf/codepoint, paralelisme, rukuk/rub'.
- `workspace/goals/qur-an-corpus-lab/hidden_files/anotasi-al-baqarah-2-121-125.md` — anotasi kata per token (85 token), daftar akar (44 akar, 49 lema setelah koreksi), klasifikasi berkonten/fungsi/nama diri, catatan morfologi (zarf per lokus, akar baru, naik status).
- `workspace/goals/qur-an-corpus-lab/hidden_files/tafsir-al-baqarah-2-121-125.md` — perbandingan tafsir Hamka / Al-Mishbah / Kemenag tahlili / Kemenag ringkas per ayat, pluralitas, asbabun nuzul, pola ringkas vs Al-Mishbah.
- `workspace/goals/qur-an-corpus-lab/hidden_files/validasi-al-baqarah-2-121-125.md` — validasi silang keempat tim: verifikasi token, akar, lema, klasifikasi, tafsir, DRAF; buka-ulang 5 lokus 2:124; rekonsiliasi catatan kaki no. 37; pemetaan nomor DRAF lokal → gabungan; koreksi atas angka tim.

## §9 — Rekonsiliasi

### §9.1 — Koreksi tim validasi atas berkas anotasi (D-136, D-137)

1. Ringkasan anotasi "48 lema" — **DIKOREKSI menjadi 49**. Hitung ulang tabel §4.6:
   44 akar; lima baris berlema ganda (t-l-w: *talā* + *tilāwah*; ʾ-m-n: *āmana* +
   *amn*; n-ʿ-m: *niʿmah* + *anʿama*; j-ʿ-l: *jaʿala* + *jāʿil*; ʿ-h-d: *ʿahd* +
   *ʿāhada*) → 44 + 5 = 49. Tidak memengaruhi total token, komposisi, atau status akar.
2. Ringkasan anotasi "26 lokus kata fungsi diklasifikasi dari label POS" — **DIKOREKSI
   menjadi 24**. 26 lokus fungsi total dikurangi 2 lokus ẓarf yang halamannya dibuka
   (2:124:1, 2:125:1) = 24. Hitungan yang benar: 51 dibuka + 5 gagal + 24 dari label
   POS + 5 nama diri (tidak dibuka) = 85. Tidak memengaruhi total token, komposisi,
   atau status akar. (Kesalahan sejenis dengan D-88 dossier 2:116–120.)

### §9.2 — Koreksi status oleh tim validasi (D-107, D-110)

Tim validasi membuka ulang kelima lokus QAC 2:124 yang gagal pada sesi anotasi.
Hasilnya: 2:124:4 (*rabbuhu*, dulu 429) berisi — halaman menyatakan akar r-b-b;
2:124:9 (*jāʿiluka*, dulu 429) berisi — halaman menyatakan akar j-ʿ-l; keduanya naik
ke TERVALIDASI tingkat token. 2:124:7, 2:124:12, 2:124:15 tetap gagal (halaman tanpa
isi pada buka-ulang) dan tetap DRAF tingkat token; akar q-w-l tetap TERVALIDASI
tingkat akar. **th-w-b naik DRAF → TERVALIDASI** (2:125:4 *mathābatan*; lokus lama
2:103:5 tetap DRAF tingkat token). Status akhir: **44 akar, 49 lema, 42 TERVALIDASI /
2 DRAF** (n-w-s, ṣ-l-w); token berkonten **48 TERVALIDASI / 6 DRAF**; komposisi
54+26+5 = 85. Akar baru Juz 1 menjadi **6 TERVALIDASI** (t-m-m, dh-r-r, n-y-l, b-y-t,
ṭ-w-f, ʿ-k-f).
Lokus lama ṣ-ḥ-b (2:39:6, 2:81:9, 2:82:6) tetap DRAF tingkat token — dossier 2:36–40
dan 2:81–85 perlu dicatat naik status akarnya (sudah dicatat dossier 2:116–120),
bukan lokusnya; berkas lama tidak diubah.

### §9.3 — Rekonsiliasi catatan kaki no. 37 dan varian terjemahan 2:125 (D-92, D-129, D-130)

Tim teks menyatakan isi no. 37 BELUM dibaca (field `footnotes` `$undefined` di payload
RSC Bimas); tim tafsir menyatakan isinya SUDAH dibaca via litequran (Maqam Ibrahim).
Tim validasi memeriksa ulang payload laman Bimas yang sama (1.081.605 byte) dan
menemukan daftar `footnotes` memuat teks untuk no. 4 s.d. 82 — termasuk no. 37, yang
teksnya kata-per-kata sama dengan bacaan litequran. **Putusan: isi no. 37 TERBACA dari
Bimas langsung** — bacaan litequran terkonfirmasi, bukan sekadar DRAF bersumber
litequran; klaim tim teks "belum dibaca" dikoreksi. Butir isi D-52 dossier 2:116–120
**TERTUTUP**. Yang `$undefined` (559 kemunculan) adalah field lain pada payload RSC,
bukan daftar isi catatan kaki.
Varian terjemahan 2:125 (D-130): bacaan langsung Bimas adalah "Jadikanlah sebagian
Maqam Ibrahim sebagai tempat salat" — sama dengan litequran; rumusan muslimkita.id
"Dan jadikanlah maqam Ibrahim itu tempat salat" sama persis dengan resource 33.
**Putusan: redaksi 2019 = "sebagian Maqam Ibrahim"; muslimkita pada ayat ini membawa
rumusan redaksi ketiga.** D-130 DIPUTUSKAN. Atribusi edisi 2019 secara umum tetap
DRAF (D-91) sampai cek PDF/cetakan resmi.

### §9.4 — Butir lintas-dossier yang TERTUTUP

- D-23: rub' berikutnya dibuka 2:124 — **tetap TERTUTUP** (sudah ditutup dossier
  2:116–120; dikonfirmasi ulang tiga saksi sesi ini).
- D-52 (dossier 2:116–120): isi catatan kaki no. 37 — **TERTUTUP** (terbaca dari Bimas
  langsung, §9.3).
- D-47 (resource 33 pada 2:26–30/2:31–35) dan D-49 (sh-r-y → TERVALIDASI di 2:76–80):
  tetap **TERTUTUP**; tidak ada temuan baru ronde ini.

### §9.5 — Butir lintas-dossier yang MASIH TERBUKA

- **D-48 — Revisi klasifikasi ẓarf dossier 2:61–65: MASIH KONFLIK, tidak disentuh
  tim mana pun ronde ini.** Tidak ada tim 2:121–125 yang mengubah klasifikasi 2:61–65
  secara diam-diam. Saksi kesebelas (*wa-idhi* tanpa akar → fungsi) dan kedua belas
  (*wa-idh* tanpa akar → fungsi) dari rentang ini **memperkuat arah revisi yang sama**
  (keputusan per lokus berdasarkan ada-tidaknya akar), tetapi dossier 2:61–65 sendiri
  belum direvisi; hitungan lamanya (69 berkonten + 47 fungsi) tetap harus ditampilkan
  dengan catatan konflik ini. Menunggu keputusan manusia.
- **D-43 — ʾ-w-l untuk *āl* (dossier 2:46–50): MASIH TERBUKA**, tidak disentuh ronde
  ini.
- **D-46 — Catatan kaki no. 12 pada 2:29: MASIH TERBUKA.** Nomor dan lokus
  TERKONFIRMASI dari Bimas langsung, isi DRAF. Dossier 2:26–30 **belum mencatat**
  catatan kaki ini — perlu revisi dossier 2:26–30. (Catatan: temuan ronde ini bahwa
  daftar `footnotes` pada payload Bimas memuat isi no. 4 s.d. 82 berarti isi no. 12
  kemungkinan juga dapat dibaca dari payload yang sama pada revisi itu.)
- **Sengketa 7 vs 40 hari pada 2:80: MASIH TERBUKA**, tidak disentuh ronde ini.
- **Revisi dossier 2:26–30** (varian terjemahan 2:28–2:29 menurut bacaan langsung
  Bimas + catatan kaki no. 12) masih tertunda.
- **D-109 (ṣ-l-w / *muṣallan*): MASIH TERBUKA** — butir keputusan manusia: apakah
  DRAF "aṣ-ṣalāh" mencakup seluruh lema ṣ-l-w atau hanya lema *aṣ-ṣalāh*.
- **D-123/D-124: silang-cek niadi 2:122–124 dan Jalalayn sekunder 2:122–125: MASIH
  TERBUKA** (tertunda karena 429).
- **Dossier 2:101–105** perlu dicatat naik status akar th-w-b (lokus 2:103:5 tetap
  DRAF tingkat token) — mengikuti pola pencatatan ṣ-ḥ-b pada dossier 2:116–120.

### §9.6 — Silang-cek 2:47 vs 2:122 (terjemahan) — TERTUTUP

Tim teks menyerahkan perbandingan terjemahan 2:122 dengan 2:47 ke luar tugasnya.
Tim validasi memeriksanya: terjemahan 2019 pada dossier 2:46–50 untuk 2:47 adalah
"Wahai Bani Israil, ingatlah nikmat-Ku yang telah Aku anugerahkan kepadamu dan
sesungguhnya Aku telah melebihkan kamu daripada semua umat di alam ini (pada masa
itu)." — **identik kata-per-kata** dengan terjemahan 2:122 pada dossier ini.
Konsisten dengan Arab keduanya yang identik byte-per-byte. Catatan kecil: dossier
2:46–50 mencatat Latin Bimas 2:47 dengan spasi yang diduga salah ketik laman
("'alal- 'ālamīn"), sedangkan Latin Bimas 2:122 yang dibaca sesi ini adalah
"‘alal-‘ālamīn(a)" tanpa spasi itu — perbedaan satu spasi pada Latin laman, bukan
pada teks Arab; dicatat di berkas validasi.

### §9.7 — Konvensi anotasi yang dipakai (keputusan koordinator)

Konvensi yang dipakai dalam dossier ini: 44 akar berbeda, 49 lema, 42 TERVALIDASI,
2 DRAF (n-w-s, ṣ-l-w); komposisi 54 berkonten + 26 fungsi + 5 nama diri = 85; token
berkonten 48 TERVALIDASI + 6 DRAF. *Isrāʾīl*, *Ibrāhīm*, dan *Ismāʿīl* dihitung nama
diri, konsisten dengan konvensi dossier 2:111–115 dan 2:116–120. Keputusan akhir
tentang konvensi nama kelompok dan tentang cakupan DRAF "aṣ-ṣalāh" diserahkan kepada
anotator manusia.

---

*Dossier selesai. Kumulatif Juz 1 s.d. 2:125 = 2.197 token. Rentang berikutnya: QS 2:126–130 (perhatikan: rukuk 16 berakhir di 2:129, rukuk 17 mulai 2:130, halaman 20 dibuka 2:127, catatan kaki Kemenag no. 38 ada di 2:129).*
