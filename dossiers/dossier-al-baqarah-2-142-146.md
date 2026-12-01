# Dossier QS 2:142–146 — Surah Al-Baqarah, Juz 2

**Prototipe Korpus Al-Qur'an — Lab Korpus Al-Qur'an berbahasa Indonesia.**
**Tanggal:** 2026-11-30/2026-12-01 · **Status:** DRAF (menunggu validasi manusia; lihat §7).
**Berkas kerja tim:** `dossier-teks-terjemahan-qs-2-142-146.md`, `anotasi-al-baqarah-2-142-146.md`,
`tafsir-al-baqarah-2-142-146.md`, `validasi-al-baqarah-2-142-146.md` (folder yang sama).
**Rentang ini PEMBUKA JUZ 2 (5 ayat).**

## Ringkasan eksekutif

- **Token: 146** (2:142 = 21; 2:143 = 45; 2:144 = 34; 2:145 = 32; 2:146 = 14).
  QAC = Quran.com API v4 = Tanzil, selisih 0. Bayna.co 404 pada kelima ayat.
  **Kumulatif s.d. 2:146 = 2.639 token** (2.493 Juz 1 FINAL + 146) — **Juz 2 berjalan: 146 token**.
- **Akar: 51 berbeda, 54 lema; 48 TERVALIDASI, 3 DRAF** (a-l-h *Allāh* 5×, n-w-s *an-nās* 3×,
  ṣ-r-ṭ *ṣirāṭ* 1×). Tingkat token berkonten: **86 TERVALIDASI, 9 DRAF**. Komposisi:
  95 berkonten + 51 fungsi + **0 nama diri** = 146 — **pertama kalinya satu rentang penuh
  tanpa token nama diri**.
- **5 akar baru di Al-Baqarah, semuanya TERVALIDASI:** w-s-ṭ (*wasaṭ*), sh-ṭ-r (*shaṭr*),
  r-ʾ-f (*ra'ūf*), ḍ-y-ʿ (*aḍāʿa*), ʿ-q-b (*ʿaqib*). **Akar Baqarah kini 258
  (249 TERVALIDASI, 9 DRAF).** ṣ-r-ṭ BUKAN akar baru (sudah Fatihah 1:6) — pertama di
  Al-Baqarah dan tetap DRAF. **Tidak ada akar naik status** sesi ini.
- **Teks Arab terverifikasi programatis dari berkas Tanzil v1.1** (SHA-256 identik; 5/5
  baris byte-per-byte — koordinator mengecek ulang sendiri terhadap berkas Tanzil);
  50 syaddah, 0 tertukar; **tatweel 0** — rentang pertama tanpa tatweel sama sekali
  sejak 2:96–100; tidak ada codepoint baru vs 2:1–141. **0 lokus gagal sesi ini**
  (146/146 halaman `wordmorphology.jsp` berisi, HTTP 200 lewat curl langsung).
- **2:142 IDENTIK dengan `text_uthmani` Quran.com** — ayat identik kelima dalam seri ini
  (setelah 2:128, 2:134, 2:137, 2:141). **Tidak ada ayat 2:142–146 yang identik utuh**
  dengan ayat mana pun di 2:1–141 — pasangan identik utuh dalam seri tetap hanya dua
  (2:47 = 2:122; 2:134 = 2:141).
- **Rukuk 18 mulai 2:142 (= 2:142–147, tiga saksi); halaman 22 = 2:142–145 (4 ayat),
  halaman 23 dibuka 2:146; rub' ke-1 hizb 3 (rub 9) dibuka 2:142; Juz 2 dibuka 2:142.**
- **Waqf berbeda 5/5 ayat; sama 0/5.** Bimas memakai ۘ (lāzim) di akhir 2:145 — BUKAN
  pertama dalam seri (koreksi atas T-299: Bimas ۘ juga di 2:8 dan 2:26; 2:145 pertama
  sejak 2:26 / pertama di Juz 2). Tanzil ۙ di 2:145 adalah yang ketiga di Surah 2.
  Bimas 2:144 menukar dua waqf pertama (ۖ↔ۚ).
- **Catatan kaki Kemenag 2019: TIGA di rentang ini — no. 40 di 2:143, no. 41 di 2:144,
  no. 42 di 2:146** — nomor DAN isi ADA di payload Bimas langsung; penomoran
  37 (2:125) → 38 (2:129) → 39 (2:138) → **40 (2:143) → 41 (2:144) → 42 (2:146)**.
- **Tafsir: rentang ketiga belas berturut-turut yang sepenuhnya seimbang** (Hamka,
  Al-Mishbah, tahlili, ringkas lengkap 5/5; tidak ada uraian kosong). **Pola ringkas
  BERLANJUT PENUH: 5/5 TURUNAN DEKAT (SEBAGIAN)** — rentang ketiga berturut-turut yang
  seluruh ayatnya dekat (setelah 5/5 di 2:131–135 dan 6/6 di 2:136–141). Tetap DRAF
  sampai konfirmasi cetakan *Tafsir Ringkas/Wajiz*.
- **Pluralitas terpenting 2:143:** apa *ummatan wasaṭan* — Hamka (jalan tengah tiga agama
  + Yunani–India) vs Al-Mishbah (moderat-teladan / pertengahan Tuhan–dunia / saksi masa
  datang) vs tahlili (adil-pilihan) vs ringkas (umat terbaik) + catatan kaki no. 40 —
  disajikan berlabel, tidak diputuskan.
- **Peringatan D-138 DIVERIFIKASI ULANG SECARA KONKLUSIF, ketiga kalinya** (V-303/T-297):
  endpoint AlQuranCloud tanpa edisi masih mengembalikan `quran-uthmani-quran-academy`.
  **Catatan host:** `api.alqurancloud.com` gagal total sesi ini (HTTP 000),
  `api.alquran.cloud` berhasil (HTTP 200) — sama seperti sesi 2:136–141.
  **AlQuranCloud `quran-uthmani` eksplisit vs Tanzil: 0/5 identik** — pertama kalinya
  dalam seri ini tidak ada satu pun ayat AQC yang identik (13 sisipan U+06E2/U+06ED
  sesudah tanwin); waqf AQC sama persis dengan Tanzil 5/5. Jangan pakai AlQuranCloud
  sebagai saksi teks Arab.
- **Tidak ada kesalahan negasi seperti R33 2:135 pada rentang ini.** Diagnostik utama:
  "(berdasarkan kesiapannya untuk menerima petunjuk)" hanya di 2019 (2:142);
  "umat yang adil dan pilihan" (pra) vs "umat pertengahan" (2019/R33) (2:143);
  "kamu sekalian" jamak (2019) vs "engkau" mufrad (R33) (2:144); "-- kalau begitu --"
  hanya di pra (2:145); "telah Kami anugerahi" hanya di 2019 (2:146).
- **Ẓarf saksi 20 dan 21:** *shaṭra* (2:144:12, LOC, sh-ṭ-r) dan *shaṭrahu* (2:144:20,
  LOC, sh-ṭ-r), keduanya berakar → berkonten, TERVALIDASI. D-48 (revisi ẓarf 2:61–65)
  tetap KONFLIK, tidak diubah.
- **Daftar DRAF gabungan: 43 butir, D-290 s.d. D-332** (§7). **Tidak ada butir
  lintas-dossier yang tertutup sesi ini.**

## §1 — Metadata

| Butir | Isi |
|---|---|
| Surah / ayat | Al-Baqarah (2), ayat 142–146 |
| Juz | 2 (pembuka; 2:141 masih Juz 1) |
| Sifat surah | Madaniyah |
| Halaman Mushaf Madinah | 2:142–145 hlm. 22; 2:146 membuka hlm. 23 (Quran.com + AlQuranCloud; DRAF sampai cek cetak); hlm. 23 = 2:146–153 |
| Rukuk | 18 = 2:142–147 (tiga saksi), mulai di rentang ini; rukuk 17 = 2:130–141 berakhir di 2:141 |
| Rub' / hizb | Rub' ke-1 hizb 3 (rub 9) dibuka 2:142; rub' ke-4 hizb 2 (rub 8) berakhir di 2:141 |
| Token (QAC) | 146 (21/45/34/32/14) |
| Teks Arab | Tanzil Uthmani v1.1, SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` |
| Terjemahan | Indonesia: Bimas Kemenag, atribusi Edisi Penyempurnaan 2019 (DRAF); Inggris: Saheeh International |
| Transliterasi | SKB 1987 (bacaan langsung Bimas, DRAF sampai cetakan) |
| Kumulatif | Juz 2 s.d. 2:146 = 146 token; keseluruhan s.d. 2:146 = 2.639 token (2.493 Juz 1 FINAL + 146) |
| Tanggal | 2026-11-30/2026-12-01 |

## §2 — Standar edisi

- **Teks Arab:** Tanzil Project, *Tanzil Quran Text (Uthmani, Version 1.1)*, CC BY 3.0.
  Berkas `hidden_files/tanzil/quran-uthmani-txt2.txt`, SHA-256 terverifikasi identik
  sesi ini oleh keempat tim dan koordinator. Tidak dinormalisasi; tatweel, dagger alif,
  alif waslah, dan tanda kecil dipertahankan apa adanya. Kolom Arab prototipe tetap
  Tanzil — jangan salin tatweel tambahan Quran.com (+8) atau ortografi Bimas yang
  disederhanakan.
- **Terjemahan Indonesia:** Bimas Islam Kemenag, atribusi *Edisi Penyempurnaan 2019*
  (LPMQ) — **DRAF** (D-290): laman Bimas dibaca langsung sesi ini (curl, HTTP 200,
  1.081.605 byte — ukuran sama persis dengan bacaan dossier 2:111–115 s.d. 2:136–141),
  tetapi label edisi tidak tampak eksplisit pada laman (0 kemunculan
  "2019"/"Penyempurnaan"/"LPMQ"). **Catatan sesi ini:** Bimas `quran.kemenag.go.id`
  kini hanya shell Angular (4.999 byte) — sumber Bimas yang dipakai tetap
  `bimasislam.kemenag.go.id` seperti dossier-dossier sebelumnya. Terjemahan,
  transliterasi, Arab Bimas, waqf Bimas, dan catatan kaki di dossier ini semuanya
  bacaan langsung Bimas — bukan cermin.
- **Terjemahan Inggris:** Saheeh International (Quran.com API v4, resource 20);
  ejaan "Saheeh" dan edisinya masih DRAF (D-293). Penanda catatan kaki Quran.com atas
  Saheeh ada pada 2:142 (×2), 2:143 (×1), 2:144 (×1), 2:146 (×1) — bukan catatan
  kaki Kemenag.
- **Transliterasi:** SKB 1987, satu sistem; Latin di §3 adalah Latin Bimas persis
  dari laman (audit tim di §3; anomali dicatat D-303, D-304).
- **Morfologi:** Quranic Arabic Corpus Leeds (QAC), halaman word-by-word dan
  `wordmorphology.jsp` per lokus (rute yang benar; `morphology.jsp` SALAH).
  Bayna.co 404 pada kelima ayat — bukan saksi ketiga. Status per akar/lema:
  TERVALIDASI atau DRAF; akar diperdebatkan wajib DRAF. **Pelajaran sesi ini
  (D-310):** curl langsung ke QAC dengan jeda ±0,7 detik memberi 146/146 halaman
  berisi tanpa 429 — lebih stabil daripada pengambilan lewat browser. **Anomali
  halaman bersama (D-294):** `wordbyword.jsp` untuk 2:145 dan 2:146 mengembalikan
  halaman yang byte-identik berisi kedua ayat; hitungan 2:146 diverifikasi lewat
  tautan di halaman bersama + pemeriksaan langsung `wordmorphology.jsp` + Quran.com.
- **Perbandingan tafsir:** Hamka *Tafsir Al-Azhar*, Quraish Shihab *Tafsir Al-Mishbah*,
  Kemenag *Al-Qur'an dan Tafsirnya* (tahlili acuan utama; ringkas dinyatakan
  terpisah). Nomor jilid/halaman yang belum terverifikasi dari edisi cetak = DRAF.
  Uraian yang kosong TIDAK BOLEH diisi dari tafsir lain.
- **Qiraat dan rasm:** qiraat selain Hafs seluruhnya DRAF (§6); rasm 'Utsmānī vs
  imla'i belum diputuskan satu standar.
- **Redaksi ketiga:** Quran.com API v4 resource 33 ("Indonesian Ministry of
  Religious Affairs") adalah redaksi ketiga — bukan saksi 2019 dan bukan redaksi
  lama. **Pra-2019 tersedia sesi ini** (AlQuranCloud via host `.cloud`, HTTP 200
  kelima ayat) — perbandingan tiga redaksi di §3.8 lengkap. **Peringatan D-138
  terverifikasi ulang secara konklusif, ketiga kalinya** (D-298): endpoint tanpa
  edisi masih mengembalikan `quran-uthmani-quran-academy`; host
  `api.alqurancloud.com` gagal total sesi ini (HTTP 000), host `api.alquran.cloud`
  berhasil.

## §3 — Teks per ayat

Teks Arab di bawah diekstrak programatis dari berkas Tanzil asli dan diverifikasi
byte-per-byte (SHA-256 berkas identik; 5/5 ayat exact — koordinator mengecek ulang
sendiri). Transliterasi dan terjemahan Indonesia adalah bacaan langsung Bimas
(SKB 1987; atribusi 2019 DRAF — D-290). Terjemahan Inggris Saheeh International
dari Quran.com API v4 (resource 20).

### §3.1 — QS 2:142 (21 token)

۞ سَيَقُولُ ٱلسُّفَهَآءُ مِنَ ٱلنَّاسِ مَا وَلَّىٰهُمْ عَن قِبْلَتِهِمُ ٱلَّتِى كَانُوا۟ عَلَيْهَا ۚ قُل لِّلَّهِ ٱلْمَشْرِقُ وَٱلْمَغْرِبُ ۚ يَهْدِى مَن يَشَآءُ إِلَىٰ صِرَٰطٍ مُّسْتَقِيمٍ

**Transliterasi (Bimas):** *Sayaqūlus-sufahā'u minan-nāsi mā wallāhum ‘an qiblatihimul-latī kānū ‘alaihā, qul lillāhil-masyriqu wal-magrib(u), yahdī may yasyā'u ilā ṣirāṭim mustaqīm(in).*
Audit: *Sayaqūlus-sufahā'u* (sa + yaqūlu + s-sufahā' — asimilasi *al-*); *minan-nāsi* (min + an-nās → *minan-*); *qiblatihimul-latī* (qiblatihim + al-latī → *-mul-latī*); *lillāhil-masyriqu* (li + llāhi + l-masyriqu tersambung penuh); *may yasyā'u* (man + yasyā'u — spasi dipertahankan); *ṣirāṭim mustaqīm(in)* (ṣirāṭin + mustaqīm → *ṣirāṭim*, spasi dipertahankan).

**Terjemahan 2019 (Bimas):** "Orang-orang yang kurang akal di antara manusia akan berkata, “Apakah yang memalingkan mereka (kaum muslim) dari kiblat yang dahulu mereka (berkiblat) kepadanya?” Katakanlah (Nabi Muhammad), “Milik Allahlah timur dan barat. Dia memberi petunjuk kepada siapa yang Dia kehendaki ke jalan yang lurus (berdasarkan kesiapannya untuk menerima petunjuk).”"

**Saheeh International:** The foolish among the people will say, "What has turned them away from their qiblah,¹ which they used to face?"² Say, "To Allāh belongs the east and the west. He guides whom He wills to a straight path." (¹² penanda catatan kaki Quran.com atas Saheeh, bukan catatan kaki Kemenag.)

### §3.2 — QS 2:143 (45 token)

وَكَذَٰلِكَ جَعَلْنَٰكُمْ أُمَّةً وَسَطًا لِّتَكُونُوا۟ شُهَدَآءَ عَلَى ٱلنَّاسِ وَيَكُونَ ٱلرَّسُولُ عَلَيْكُمْ شَهِيدًا ۗ وَمَا جَعَلْنَا ٱلْقِبْلَةَ ٱلَّتِى كُنتَ عَلَيْهَآ إِلَّا لِنَعْلَمَ مَن يَتَّبِعُ ٱلرَّسُولَ مِمَّن يَنقَلِبُ عَلَىٰ عَقِبَيْهِ ۚ وَإِن كَانَتْ لَكَبِيرَةً إِلَّا عَلَى ٱلَّذِينَ هَدَى ٱللَّهُ ۗ وَمَا كَانَ ٱللَّهُ لِيُضِيعَ إِيمَٰنَكُمْ ۚ إِنَّ ٱللَّهَ بِٱلنَّاسِ لَرَءُوفٌ رَّحِيمٌ

**Transliterasi (Bimas):** *Wa każālika ja‘alnākum  ummataw wasaṭal litakūnū syuhadā'a ‘alan-nāsi wa yakūnar-rasūlu ‘alaikum syahīdā(n), wa mā ja‘alnal-qiblatal-latī kunta ‘alaihā illā lina‘lama may yattabi‘ur-rasūla mimmay yanqalibu ‘alā ‘aqibaih(i), wa in kānat lakabīratan illā ‘alal-lażīna hadallāh(u), wa mā kānallāhu liyuḍī‘a īmānakum, innallāha bin-nāsi lara'ūfur raḥīm(un).*
Audit: **spasi ganda sesudah *ja‘alnākum*** — `ja‘alnākum  ummataw` (D-304); *ummataw wasaṭal* (ummatan + wa → *ummataw*; wasaṭan + li → *wasaṭal*); *litakūnū* (li + takūnū tersambung); *syuhadā'a*; *‘alan-nāsi*; *wa yakūnar-rasūlu*; *ja‘alnal-qiblatal-latī*; *lina‘lama*; *may yattabi‘ur-rasūla*; *mimmay yanqalibu* (min + man → *mimmay*); *‘alal-lażīna hadallāh(u)* (hadā + Allāh → *hadallāh*); *wa mā kānallāhu liyuḍī‘a* (kāna + Allāh → *kānallāhu*); *innallāha bin-nāsi*; *lara'ūfur raḥīm(un)* (la + ra'ūfun + r → *lara'ūfur*).

**Terjemahan 2019 (Bimas):** "Demikian pula Kami telah menjadikan kamu (umat Islam) umat pertengahan40 agar kamu menjadi saksi atas (perbuatan) manusia dan agar Rasul (Nabi Muhammad) menjadi saksi atas (perbuatan) kamu. Kami tidak menetapkan kiblat (Baitulmaqdis) yang (dahulu) kamu berkiblat kepadanya, kecuali agar Kami mengetahui (dalam kenyataan) siapa yang mengikuti Rasul dan siapa yang berbalik ke belakang. Sesungguhnya (pemindahan kiblat) itu sangat berat, kecuali bagi orang yang telah diberi petunjuk oleh Allah. Allah tidak akan menyia-nyiakan imanmu. Sesungguhnya Allah benar-benar Maha Pengasih lagi Maha Penyayang kepada manusia."

**Saheeh International:** And thus We have made you a median [i.e., just] community that you will be witnesses over the people and the Messenger will be a witness over you. And We did not make the qiblah which you used to face except that We might make evident who would follow the Messenger from who would turn back on his heels.¹ And indeed, it is difficult except for those whom Allāh has guided. And never would Allāh have caused you to lose your faith [i.e., your previous prayers]. Indeed Allāh is, to the people, Kind and Merciful.

### §3.3 — QS 2:144 (34 token)

قَدْ نَرَىٰ تَقَلُّبَ وَجْهِكَ فِى ٱلسَّمَآءِ ۖ فَلَنُوَلِّيَنَّكَ قِبْلَةً تَرْضَىٰهَا ۚ فَوَلِّ وَجْهَكَ شَطْرَ ٱلْمَسْجِدِ ٱلْحَرَامِ ۚ وَحَيْثُ مَا كُنتُمْ فَوَلُّوا۟ وُجُوهَكُمْ شَطْرَهُۥ ۗ وَإِنَّ ٱلَّذِينَ أُوتُوا۟ ٱلْكِتَٰبَ لَيَعْلَمُونَ أَنَّهُ ٱلْحَقُّ مِن رَّبِّهِمْ ۗ وَمَا ٱللَّهُ بِغَٰفِلٍ عَمَّا يَعْمَلُونَ

**Transliterasi (Bimas):** *Qad narā taqallubaka wajhika fis-samā'(i), fa lanuwalliyannaka qiblatan tarḍāhā, fawalli wajhaka syaṭral-masjidil-ḥarām(i), wa ḥaiṡumā kuntum fawallū wujūhakum syaṭrah(ū), wa innal-lażīna ūtul-kitāba laya‘lamūna annahul-ḥaqqu mir rabbihim, wa mallāhu bigāfilin ‘ammā ya‘malūn(a).*
Audit: **anomali *taqallubaka* (D-303):** Latin menulis *taqallubaka wajhika*, padahal Arabnya تَقَلُّبَ وَجْهِكَ (*taqalluba wajhika*) — ada suku *ka* tambahan tanpa padanan pada kata *taqalluba*; perlu cek cetakan 2019 (DRAF, bukan kesalahan yang dipastikan). *fis-samā'(i)* (fī + s-samā' → *fis-*); *fa lanuwalliyannaka* (fa + la + nuwalliyannaka — spasi sesudah *fa*, bandingkan *fawalli* yang tersambung penuh); *syaṭral-masjidil-ḥarām(i)* (shaṭra + l-masjidi + l-ḥarām); *wa ḥaiṡumā* (wa + ḥaythumā — spasi dipertahankan); *syaṭrah(ū)*; *innal-lażīna ūtul-kitāba*; *annahul-ḥaqqu* (anna + hu + l-ḥaqqu); *mir rabbihim* (min + rabb → *mir*); *wa mallāhu bigāfilin* (wa + mā + Allāh → *wa mallāhu*; bi + ghāfil → *bigāfilin*).

**Terjemahan 2019 (Bimas):** "Sungguh, Kami melihat wajahmu (Nabi Muhammad) sering menengadah ke langit. Maka, pasti akan Kami palingkan engkau ke kiblat yang engkau sukai. Lalu, hadapkanlah wajahmu ke arah Masjidilharam. Di mana pun kamu sekalian berada, hadapkanlah wajahmu ke arah itu. Sesungguhnya orang-orang yang diberi kitab41 benar-benar mengetahui bahwa (pemindahan kiblat ke Masjidilharam) itu adalah kebenaran dari Tuhan mereka. Allah tidak lengah terhadap apa yang mereka kerjakan."

**Saheeh International:** We have certainly seen the turning of your face, [O Muḥammad], toward the heaven, and We will surely turn you to a qiblah with which you will be pleased. So turn your face [i.e., yourself] toward al-Masjid al-Ḥarām.¹ And wherever you [believers] are, turn your faces [i.e., yourselves] toward it [in prayer]. Indeed, those who have been given the Scripture [i.e., the Jews and the Christians] well know that it is the truth from their Lord. And Allāh is not unaware of what they do.

### §3.4 — QS 2:145 (32 token)

وَلَئِنْ أَتَيْتَ ٱلَّذِينَ أُوتُوا۟ ٱلْكِتَٰبَ بِكُلِّ ءَايَةٍ مَّا تَبِعُوا۟ قِبْلَتَكَ ۚ وَمَآ أَنتَ بِتَابِعٍ قِبْلَتَهُمْ ۚ وَمَا بَعْضُهُم بِتَابِعٍ قِبْلَةَ بَعْضٍ ۚ وَلَئِنِ ٱتَّبَعْتَ أَهْوَآءَهُم مِّنۢ بَعْدِ مَا جَآءَكَ مِنَ ٱلْعِلْمِ ۙ إِنَّكَ إِذًا لَّمِنَ ٱلظَّٰلِمِينَ

**Transliterasi (Bimas):** *Wa la'in ataital-lażīna ūtul-kitāba bikulli āyatim mā tabi‘ū qiblatak(a), wa mā anta bitābi‘in qiblatahum, wa mā ba‘ḍuhum bitābi‘in qiblata ba‘ḍ(in), wa la'inittaba‘ta ahwā'ahum mim ba‘di mā jā'aka minal-‘ilm(i), innaka iżal laminaẓ-ẓālimīn(a).*
Audit: **inkonsistensi spasi *la'in* (D-304):** *Wa la'in* (spasi) pada awal ayat vs *wa la'inittaba‘ta* (tersambung penuh) pada kemunculan kedua dalam ayat yang sama; *ataital-lażīna* (ātayta + l-ladhīna); *ūtul-kitāba*; *bikulli āyatim*; *qiblatak(a)*; *bitābi‘in*; *qiblata ba‘ḍ(in)* (spasi, tanpa asimilasi); *mim ba‘di* (min + ba‘di → *mim*, spasi dipertahankan); *minal-‘ilm(i)*; *iżal laminaẓ-ẓālimīn(a)* (idhan + la → *iżal*; la + mina + ẓ-ẓālimīn).

**Terjemahan 2019 (Bimas):** "Sungguh, jika engkau (Nabi Muhammad) mendatangkan ayat-ayat (keterangan) kepada orang-orang yang diberi kitab itu, mereka tidak akan mengikuti kiblatmu. Engkau pun tidak akan mengikuti kiblat mereka. Sebagian mereka (pun) tidak akan mengikuti kiblat sebagian yang lain. Sungguh, jika engkau mengikuti keinginan mereka setelah sampai ilmu kepadamu, niscaya engkau termasuk orang-orang zalim."

**Saheeh International:** And if you brought to those who were given the Scripture every sign, they would not follow your qiblah. Nor will you be a follower of their qiblah. Nor would they be followers of one another's qiblah. So if you were to follow their desires after what has come to you of knowledge, indeed, you would then be among the wrongdoers.

### §3.5 — QS 2:146 (14 token)

ٱلَّذِينَ ءَاتَيْنَٰهُمُ ٱلْكِتَٰبَ يَعْرِفُونَهُۥ كَمَا يَعْرِفُونَ أَبْنَآءَهُمْ ۖ وَإِنَّ فَرِيقًا مِّنْهُمْ لَيَكْتُمُونَ ٱلْحَقَّ وَهُمْ يَعْلَمُونَ

**Transliterasi (Bimas):** *Allażīna ātaināhumul-kitāba ya‘rifūnahū kamā ya‘rifūna abnā'ahum, wa inna farīqam minhum layaktumūnal-ḥaqqa wa hum ya‘lamūn(a).*
Audit: *Allażīna* (al-ladhīna → *allażīna*); *ātaināhumul-kitāba*; *ya‘rifūnahū*; *abnā'ahum*; *farīqam minhum* (spasi, tanpa asimilasi); *layaktumūnal-ḥaqqa*.

**Terjemahan 2019 (Bimas):** "Orang-orang yang telah Kami anugerahi Kitab (Taurat dan Injil) mengenalnya (Nabi Muhammad)42 seperti mereka mengenal anak-anak mereka sendiri. Sesungguhnya sekelompok dari mereka pasti menyembunyikan kebenaran, sedangkan mereka mengetahui(-nya)."

**Saheeh International:** Those to whom We gave the Scripture know him [i.e., Prophet Muḥammad (ﷺ)] as they know their own sons. But indeed, a party of them conceal the truth while they know [it].

### §3.6 — Verifikasi teks Arab dan hitungan token

| Ayat | Panjang (karakter) | Tanpa spasi | Byte UTF-8 | SHA-256 teks ayat (penuh) |
|---|---|---|---|---|
| 2:142 | 191 | 168 | 359 | `17aab241456e8e890bd0833a7a744bbd3bbeaa4fa0807c5663ae4615e0854670` |
| 2:143 | 411 | 363 | 774 | `9e0f1a10e203ac8bf6244049fa116183360333027df2c22f26deb54b18503047` |
| 2:144 | 324 | 286 | 610 | `ece71f9b83cbcdf71787aac16302a3d069641de7fe4c5a68ab21d769e8d12aed` |
| 2:145 | 286 | 251 | 537 | `8fdaff384cc24e1c958906905c130221e14eb05e549dd42567a9cbce7c6be48b` |
| 2:146 | 154 | 140 | 294 | `404c3139ec8748761a0c71f2868c5e6af47422db0ec4d7307c9e551314228c4e` |

| Ayat | QAC | Quran.com (kata saja) | Quran.com (termasuk `end`) | Token spasi mentah Tanzil | Selisih QAC vs Quran.com |
|---|---|---|---|---|---|
| 2:142 | 21 | 21 | 22 | 24 | 0 |
| 2:143 | 45 | 45 | 46 | 49 | 0 |
| 2:144 | 34 | 34 | 35 | 39 | 0 |
| 2:145 | 32 | 32 | 33 | 36 | 0 |
| 2:146 | 14 | 14 | 15 | 15 | 0 |
| **Total** | **146** | **146** | **151** | **163** | **0** |

**Kumulatif s.d. 2:146 = 2.493 + 146 = 2.639 token** (153 ayat: Fatihah 7 + Baqarah 146).

Selisih token spasi mentah vs QAC sepenuhnya dijelaskan tanda yang berdiri sebagai
token spasi tersendiri (17 tanda): 2:142: 24 − 3 (۞ ×1 + ۚ ×2) = 21; 2:143: 49 − 4
(ۗ ×2 + ۚ ×2) = 45; 2:144: 39 − 5 (ۖ ×1 + ۚ ×2 + ۗ ×2) = 34; 2:145: 36 − 4
(ۚ ×3 + ۙ ×1) = 32; 2:146: 15 − 1 (ۖ ×1) = 14. Tidak ada perbedaan segmentasi kata
antara QAC dan Quran.com di rentang ini.
QAC: halaman word-by-word kelima ayat HTTP 200 via curl langsung (jeda ±0,7 detik,
tanpa 429). **Anomali halaman bersama (D-294):** `wordbyword.jsp` untuk 2:145 dan
2:146 mengembalikan halaman yang **byte-identik** (49.309 byte) berisi tautan
morfologi kedua ayat sekaligus (2:145 ×32 + 2:146 ×14 = 46 tautan); halaman
word-by-word 2:146 yang berdiri sendiri **tidak dapat diambil terpisah** sesi ini.
Hitungan 2:146 (14) disilang-cek lewat tautan di halaman bersama + pemeriksaan
langsung `wordmorphology.jsp?location=(2:146:1)`, `(2:146:7)`, `(2:146:14)` —
ketiganya HTTP 200 dengan lokasi yang benar — serta Quran.com (kata saja = 14).
**۞ bukan token (D-308):** ۞ di awal 2:142 adalah penanda rubʿ, bukan kata — kata
pertama QAC dan Quran.com adalah *sayqūlu* (2:142:1).

- **50 syaddah** (2:142 ×7, 2:143 ×17, 2:144 ×14, 2:145 ×8, 2:146 ×4), semuanya
  berpola kanonik (huruf + syaddah), **0 pola tertukar** — diperiksa programatis
  per posisi syaddah.
- **Tatweel 0** di seluruh rentang (D-309). Total tatweel 2:1–141 = 39; rentang ini
  tidak menyumbang tatweel.
- **Tidak ada codepoint baru** vs 2:1–141 (perbandingan programatis himpunan
  codepoint 2:142–146 terhadap 2:1–141 menghasilkan himpunan kosong). Codepoint
  yang ada di 2:1–141 tetapi tidak muncul di rentang ini: tatweel U+0640, hamzah
  atas U+0654, waqf lāzim U+06D8, yeh kecil U+06E6, yeh tinggi kecil U+06E7,
  mīm rendah kecil U+06ED. **Tanzil rentang ini memuat U+06E2 (mīm kecil, 2:145 ×1)
  dan U+06D9 (waqf *lā*, 2:145 ×1).**

### §3.7 — Catatan kaki Kemenag 2019

- **Catatan kaki no. 40 ADA di 2:143 (DI DALAM rentang ini).** Tombol
  (`<button class="bi-footnote-ref" title="Catatan Kaki #40">40</button>`) tampak pada
  paragraf terjemahan 2:143, menempel sesudah "umat pertengahan".
- **Isi no. 40 ADA DI PAYLOAD BIMAS LANGSUNG** (D-291) — daftar `footnotes` pada
  payload laman Bimas yang sama (79 entri, no. 4–82) memuat teks no. 40; payload
  2:143 memuat "umat pertengahan40)". Teks isi, **DRAF sampai validasi manusia/cetakan**:
  > "Umat pertengahan berarti umat pilihan, terbaik, adil, dan seimbang, baik dalam keyakinan, pikiran, sikap, maupun perilaku."
  Isi ini sama kata-per-kata dengan yang dikutip dossier 2:136–141 sebagai saksi lokus
  dari payload yang sama.
- **Catatan kaki no. 41 ADA di 2:144.** Tombol menempel sesudah "orang-orang yang
  diberi kitab". Isi dari payload Bimas, **DRAF sampai validasi manusia/cetakan**:
  > "Orang-orang yang diberi kitab adalah kaum Yahudi dengan kitab Tauratnya dan Kaum Nasrani dengan kitab Injilnya (lihat surah al-Baqarah [2]: 105)."
- **Catatan kaki no. 42 ADA di 2:146.** Tombol menempel sesudah "mengenalnya (Nabi
  Muhammad)". Isi dari payload Bimas, **DRAF sampai validasi manusia/cetakan**:
  > "Orang-orang Yahudi dan Nasrani sangat mengenal kenabian dan sifat-sifat Nabi Muhammad saw. karena telah disebutkan secara gamblang dalam Taurat dan Injil."
- **Tidak ada catatan kaki pada 2:142 dan 2:145.**
- **Penomoran terkonfirmasi berurutan:** no. 37 (2:125) → no. 38 (2:129) → no. 39
  (2:138) → **no. 40 (2:143) → no. 41 (2:144) → no. 42 (2:146)**.

### §3.8 — Perbandingan redaksi: 2019 vs Quran.com resource 33 vs pra-2019

Resource 33 (Quran.com API v4, "Indonesian Ministry of Religious Affairs")
diperlakukan sebagai **redaksi ketiga**, bukan saksi 2019 dan bukan redaksi lama.
Teks R33 diambil langsung dari API pada 2026-12-01. **Pra-2019 tersedia sesi ini**
— AlQuranCloud `id.indonesian`, HTTP 200 kelima ayat (via host `.cloud`). Tidak ada
artefak soft hyphen U+00AD pada R33 rentang ini (0/5 ayat). **Tidak ada kesalahan
negasi seperti R33 2:135 pada rentang ini** (D-306). Tidak ada varian redaksi pada
2:142–146 yang membalik makna ayat.

**2:142.** Beda diagnostik: "(kaum muslim)" (2019) vs "(muslim)" (R33) vs "(umat
Islam)" (pra); "(Nabi Muhammad)" (2019) vs "(Muhammad)" (R33) vs tanpa sisipan (pra);
"Milik Allahlah" (2019) vs "Milik Allah-lah" (R33) vs "Kepunyaan Allah-lah" (pra);
"(Baitul Maqdis)" hanya di pra; **"(berdasarkan kesiapannya untuk menerima
petunjuk)" hanya di 2019** — sisipan tafsir yang tidak ada di R33 maupun pra (D-305);
";" (R33, pra) vs "." (2019) sesudah "barat"; "Dia kehendaki" (2019/R33) vs
"dikehendaki-Nya" (pra).

**2:143.** Beda diagnostik: "umat pertengahan" (2019/R33) vs **"umat yang adil dan
pilihan"** (pra) — 2019 mengikuti R33 di sini, bukan pra; "(Baitulmaqdis)" hanya di
2019 (D-306); "Kami tidak menetapkan kiblat" (2019/pra) vs "Kami tidak menjadikan
kiblat" (R33); "(dalam kenyataan)" hanya di 2019 vs "(supaya nyata)" (pra) vs tanpa
sisipan (R33); "berbalik ke belakang" (2019/R33) vs **"membelot"** (pra) (D-306);
"benar-benar" hanya di 2019; "kamu (umat Islam)" sama di ketiganya; "Rasul (Nabi
Muhammad)" (2019) vs "Rasul (Muhammad)" (R33/pra); R33 memakai penanda catatan kaki
Quran.com pada "umat pertengahan" (bukan catatan kaki Kemenag).

**2:144.** Beda diagnostik: "Sungguh," + "Maka, pasti" (2019) vs tanpa "Sungguh"
(R33) vs "Sungguh Kami (sering)" (pra); "(Nabi Muhammad)" (2019) vs "(Muhammad)"
(R33) vs tanpa sisipan (pra); "wajahmu" (2019/R33) vs **"mukamu"** (pra);
**"Di mana pun kamu sekalian berada" (2019, jamak) vs "di mana saja engkau berada"
(R33, mufrad)** vs "dimana saja kamu berada" (pra) (D-306); "Lalu, hadapkanlah"
(2019) vs "Maka hadapkanlah" (R33) vs "Palingkanlah" (pra); "(pemindahan kiblat ke
Masjidilharam)" (2019) vs "(pemindahan kiblat)" (R33) vs "berpaling ke Masjidil
Haram itu adalah benar" (pra); "benar-benar mengetahui" (2019) vs "tahu" (R33) vs
"memang mengetahui" (pra); "Allah tidak lengah" (2019/R33) vs "Allah sekali-kali
tidak lengah" (pra).

**2:145.** Beda diagnostik: **"Sungguh, jika" (2019) vs "Dan walaupun" (R33) vs "Dan
sesungguhnya jika" (pra)** — 2019 membuang "Dan" dan "walaupun" (D-306); "mendatangkan
ayat-ayat" (2019/pra) vs "memberikan semua ayat" (R33); "Engkau pun" (2019, tanpa
"dan") vs "dan engkau pun" (R33/pra); "(pun)" hanya di 2019; "setelah sampai ilmu
kepadamu" (2019/R33) vs "setelah datang ilmu kepadamu" (pra); **"-- kalau begitu --"
hanya di pra-2019** (D-306); "engkau" (2019/R33) vs "kamu" (pra).

**2:146.** Beda diagnostik: **"telah Kami anugerahi" (2019) vs "telah Kami beri"
(R33/pra)** (D-306); "mengenalnya (Nabi Muhammad)" (2019) vs "mengenalnya (Muhammad)"
(R33) vs "mengenal Muhammad" (pra, tanpa "nya"); **"sekelompok dari mereka" (2019)
vs "sebagian mereka" (R33) vs "sebahagian diantara mereka" (pra)** (D-306);
"sedangkan mereka mengetahui(-nya)" (2019) vs "padahal mereka mengetahui(nya)" (R33)
vs "padahal mereka mengetahui" (pra); "Sesungguhnya" (2019/R33) vs "Dan sesungguhnya"
(pra); "anak-anak mereka sendiri" (2019/R33) vs "anak-anaknya sendiri" (pra); R33
memakai penanda catatan kaki Quran.com pada "mengenalnya (Muhammad)" (bukan catatan
kaki Kemenag).

### §3.9 — Halaman mushaf, tanda waqf, dan codepoint khusus

#### §3.9.1 Halaman Mushaf Madinah (DRAF sampai cek cetak — mengikuti konvensi seri)

| Ayat | Quran.com `page_number` | AlQuranCloud `page` | Keterangan |
|---|---|---|---|
| 2:142 | 22 | 22 | Halaman 22 dibuka 2:142 |
| 2:143 | 22 | 22 | Halaman 22 berlanjut |
| 2:144 | 22 | 22 | Halaman 22 berlanjut |
| 2:145 | 22 | 22 | Halaman 22 berakhir di 2:145 |
| 2:146 | 23 | 23 | Halaman 23 dibuka 2:146 |

**Halaman 22 = 2:142–145 (4 ayat)** — Quran.com `by_page/22` = 4 ayat: 2:142, 2:143,
2:144, 2:145; AlQuranCloud sama. **Halaman 23 dibuka 2:146** — Quran.com
`by_page/23` = 8 ayat: 2:146–153. Premis dossier 2:136–141 terkonfirmasi: halaman 22
dibuka 2:142, dan halaman 21 = 2:135–141.

#### §3.9.2 Tanda waqf — Tanzil (Madinah) vs Bimas (Mushaf Standar Indonesia, baca langsung)

Arti tanda: ۖ U+06D6 *ṣalā*; ۗ U+06D7 *qalā*; ۚ U+06DA *jīm*; ۙ U+06D9 *lā* (jangan
berhenti); ۘ U+06D8 *mīm* (waqf lāzim).

| Ayat | Tanzil (posisi) | Bimas (posisi) | Selisih |
|---|---|---|---|
| 2:142 | ۚ stl. *ʿalayhā* (mandiri); ۚ stl. *al-maghrib* (mandiri) | ۗ stl. *ʿalayhā* (mandiri); ۗ menempel stl. *al-maghrib* | **Berbeda** — ۚ→ۗ ×2 |
| 2:143 | ۗ stl. *shahīdā* (mandiri); ۚ stl. *ʿaqibayh* (mandiri); ۗ stl. *hadā Allāh* (mandiri); ۚ stl. *īmānakum* (mandiri) | ۗ stl. *shahīdā* (mandiri); ۗ menempel stl. *ʿaqibayh*; ۗ menempel "ۗوَمَا" stl. *Allāh*; ۗ stl. *īmānakum* (mandiri) | **Berbeda** — ۚ→ۗ ×2 |
| 2:144 | ۖ stl. *al-samā'* (mandiri); ۚ stl. *tarḍāhā* (mandiri); ۚ stl. *al-ḥarām* (mandiri); ۗ stl. *shaṭrahu* (mandiri); ۗ stl. *rabbihim* (mandiri) | ۚ menempel stl. *al-samā'*; ۖ stl. *tarḍāhā* (mandiri); ۗ stl. *al-ḥarām* (mandiri); ۗ stl. *shaṭrahu* (mandiri); ۗ stl. *rabbihim* (mandiri) | **Berbeda** — posisi 1 ۖ→ۚ, posisi 2 ۚ→ۖ (tertuckar, D-299), posisi 3 ۚ→ۗ |
| 2:145 | ۚ stl. *qiblataka* (mandiri); ۚ stl. *qiblatahum* (mandiri); ۚ stl. *baʿḍ* (mandiri); ۙ stl. *al-ʿilm* (mandiri) | ۚ stl. *qiblataka* (mandiri); ۚ stl. *qiblatahum* (mandiri); ۗ menempel stl. *baʿḍ*; ۙ stl. *al-ʿilm* (mandiri); + ۘ di akhir ayat stl. *al-ẓālimīn* | **Berbeda** — ۚ→ۗ ×1 + Bimas menambah ۘ akhir (D-299) |
| 2:146 | ۖ stl. *abnā'ahum* (mandiri) | ۗ stl. *abnā'ahum* (mandiri) | **Berbeda** — ۖ→ۗ ×1 |

**Waqf berbeda pada 5 dari 5 ayat; sama pada 0 ayat** (D-299) — tidak ada ayat yang
sama seperti 2:140 pada rentang lalu. Pola Bimas di rentang ini: ۗ ×11, ۚ ×3, ۖ ×1,
**ۙ ×1 (2:145), ۘ ×1 (2:145, akhir ayat)**. Tanzil di rentang ini: ۚ ×9, ۗ ×4, ۖ ×2,
**ۙ ×1 (2:145)**; Tanzil tanpa ۘ.
- **ۘ lāzim Bimas BUKAN pertama dalam seri (koreksi D-299):** tim teks mengklaim 2:145
  sebagai kemunculan pertama ۘ Bimas dalam seri; tim validasi mengoreksi — Bimas
  memakai ۘ juga pada 2:8 dan 2:26 (hitungan programatis atas laman Bimas). 2:145
  adalah yang pertama sejak 2:26 / pertama di Juz 2. Tanzil ۘ di Surah 2 s.d. 2:146
  hanya ada di 2:26 dan 2:118 (tim teks); tim validasi mencatat Tanzil ۘ di 2:26,
  2:118, 2:212, 2:253.
- **Tanzil ۙ di 2:145 adalah yang ketiga di Surah 2 (D-300):** sesudah 2:25 dan 2:120
  (pemeriksaan programatis atas berkas Tanzil; hitungan 2:1–141 = 2).
- **Anomali waqf menempel tanpa spasi (D-304):** "وَالْمَغْرِبُۗ" (2:142),
  "السَّمَاۤءِۚ" (2:144), "بَعْضٍۗ" (2:145), "عَقِبَيْهِۗ" dan "ۗوَمَا" (2:143) —
  pola sama seperti "ۚوَاِنْ" di Bimas 2:137 dan "ۗوَمَا" di Bimas 2:135. Kemungkinan
  artefak sumber data Bimas; jangan salin ke prototipe tanpa cek tampilan laman.
- **Anomali spasi ganda pada Arab Bimas 2:143 (D-304):** "…عَقِبَيْهِۗ  وَاِنْ…" dan
  "…اللّٰهُ  ۗوَمَا…" — dua spasi sesudah waqf / sesudah *Allāh*.
- **Anomali "مَاجَاۤءَكَ" menyatu tanpa spasi pada Arab Bimas 2:145 (D-304):** *mā* +
  *jā'aka* tertulis satu token; Latin Bimas memisah ("mā jā'aka") dan Tanzil memisah.
  Kemungkinan artefak sumber data Bimas.
- **Tidak ada anomali U+06D4 di rentang ini.** (U+06D4 di seluruh laman Bimas Surah 2
  tetap 4×: blok display 2:141 dan 2:252 + 2× di payload RSC — tidak berubah dari
  dossier 2:136–141.)
- **Tidak ada 'ain kecil (U+08D6) pada Bimas 2:142–146**; 'ain kecil Bimas berikutnya
  ada di 2:147 (akhir rukuk 18) — lihat §3.11.

#### §3.9.3 Codepoint khusus per ayat (dihitung programatis dari berkas Tanzil)

| Codepoint | Nama (Unicode) | 2:142 | 2:143 | 2:144 | 2:145 | 2:146 | Total |
|---|---|---|---|---|---|---|---|
| U+0640 | ARABIC TATWEEL | 0 | 0 | 0 | 0 | 0 | **0** |
| U+0670 | ARABIC LETTER SUPERSCRIPT ALEF | 3 | 4 | 4 | 2 | 2 | 15 |
| U+0671 | ARABIC LETTER ALEF WASLA | 5 | 10 | 7 | 5 | 3 | 30 |
| U+0653 | ARABIC MADDAH ABOVE | 2 | 2 | 1 | 3 | 1 | 9 |
| U+0654 | ARABIC HAMZA ABOVE | 0 | 0 | 0 | 0 | 0 | 0 |
| U+06DF | ARABIC SMALL HIGH ROUNDED ZERO | 1 | 1 | 2 | 2 | 0 | 6 |
| U+06E5 | ARABIC SMALL WAW | 0 | 0 | 1 | 0 | 1 | 2 |
| U+06E6 | ARABIC SMALL YEH | 0 | 0 | 0 | 0 | 0 | 0 |
| U+06E7 | ARABIC SMALL HIGH YEH | 0 | 0 | 0 | 0 | 0 | 0 |
| U+06E2 | ARABIC SMALL HIGH MEEM | 0 | 0 | 1 | 0 | 0 | 1 |
| U+06D6 ۖ | waqf ṣalā | 0 | 0 | 1 | 0 | 1 | 2 |
| U+06D7 ۗ | waqf qalā | 0 | 2 | 2 | 0 | 0 | 4 |
| U+06DA ۚ | waqf jīm | 2 | 2 | 2 | 3 | 0 | 9 |
| U+06D8 ۘ | waqf lāzim | 0 | 0 | 0 | 0 | 0 | 0 |
| U+06D9 ۙ | waqf lā | 0 | 0 | 1 | 0 | 0 | 1 |
| U+06DE ۞ | ARABIC START OF RUB EL HIZB | 1 | 0 | 0 | 0 | 0 | 1 |
| U+0651 | ARABIC SHADDA | 7 | 17 | 14 | 8 | 4 | **50** |

**Perbedaan encoding Bimas vs Tanzil (D-302):** Bimas memakai U+0657 ARABIC INVERTED
DAMMA (×2: 2:144, 2:146) dan U+06E4 madda kecil (×7); dagger alif Bimas 19 vs Tanzil
15; tanpa waslah U+0671 (0 vs 30 Tanzil); maddah U+0653 ×2 (vs 9 Tanzil); **tanpa
tatweel** (0 vs 0 Tanzil — sama-sama 0 di rentang ini); tanpa nol kecil U+06DF (0 vs
6 Tanzil) dan tanpa ṣilah U+06E5 (0 vs 2 Tanzil); mīm kecil U+06E2 ×1 (2:145, sama
dengan Tanzil ×1); syaddah Bimas 54 vs Tanzil 50, **berbeda per ayat** (2:142: Bimas
8 vs Tanzil 7; 2:143: Bimas 20 vs Tanzil 17; 2:144–146 sama). Ini perbedaan encoding
antar-sumber, bukan perbedaan teks; kolom Arab prototipe tetap Tanzil.

**Quran.com `text_uthmani` (D-296):** **2:142 IDENTIK dengan Tanzil** — ayat identik
kelima `text_uthmani` Quran.com dalam seri ini (setelah 2:128, 2:134, 2:137, 2:141).
Selisih pada 4 ayat lain: satu pola — Quran.com **menyisipkan satu tatweel U+0640
sebelum dagger alif** — total **8 sisipan** (2:143 ×2: *jaʿalnā*kum*, *īmānakum*;
2:144 ×2: *al-kitāb*, *bi-ghāfil*; 2:145 ×2: *al-kitāb*, *al-ẓālimīn*; 2:146 ×2:
*ātaynāhum*, *al-kitāb*). Itu perbedaan rendering/font Quran.com, bukan perbedaan
teks.

**AlQuranCloud `quran-uthmani` eksplisit vs Tanzil (D-297):** **0/5 ayat identik
dengan Tanzil** — pertama kalinya dalam seri ini tidak ada satu pun ayat AQC yang
identik (rentang lalu 2:139 identik). Selisih pada kelima ayat: satu pola — AQC
**menyisipkan U+06E2 (mīm kecil, ×5) atau U+06ED (mīm rendah kecil, ×8) sesudah
tanwin** — total **13 sisipan** (2:142 ×2 U+06E2: *ṣirāṭin*, *mustaqīm*; 2:143 ×5
U+06ED: *ummatan*, *wasaṭan*, *shahīdan*, *ra'ūfun*, *raḥīm*; 2:144 ×1 U+06ED:
*qiblatan*; 2:145 ×3 U+06E2: *āyatin*, *bi-tābiʿin*, *baʿḍin* + ×1 U+06ED: *idhan*;
2:146 ×1 U+06ED: *farīqan*). **Waqf AQC sama persis dengan Tanzil pada 5/5 ayat.**
Jangan pakai AlQuranCloud sebagai saksi teks Arab.

**Peringatan D-138 DIVERIFIKASI ULANG (D-298):** endpoint AlQuranCloud **tanpa edisi**
masih mengembalikan edisi `quran-uthmani-quran-academy` (`GET /v1/ayah/2:142` →
`edition.identifier = quran-uthmani-quran-academy`). **Catatan host:**
`api.alqurancloud.com` gagal total sesi ini (HTTP 000), sementara `api.alquran.cloud`
berhasil (HTTP 200) — sama seperti sesi 2:136–141; tim berikutnya: coba `.cloud`
bila `.com` gagal; selalu edisi eksplisit.

### §3.10 — Paralelisme

Normalisasi: harakat dihapus, ٱ/أ/إ/آ→ا, ى→ي, dagger alif dihapus, tatweel dan tanda
waqf/rubʿ dihapus. Pencarian se-Qur'an dilakukan programatis atas berkas Tanzil yang
sama (bukan dari ingatan).

- **2:142 — *sayqūlu s-sufahā'u mina n-nās* hanya di 2:142** di seluruh Qur'an.
  *Mā wallāhum ʿan qiblatihim* **hanya di 2:142**. *Qul lillāhi l-mashriqu
  wa-l-maghrib* ada di **2:115 dan 2:142** — satu-satunya paralel frasa ini.
- **2:143 — *wa-kadhālika jaʿalnākum ummatan wasaṭan* hanya di 2:143.**
  *Li-takūnū shuhadā'a ʿalā n-nās* ada di **2:143 dan 22:78**. *Man yattabiʿi
  r-rasūl* **hanya di 2:143**. *Wa-in kānat la-kabīratan* **hanya di 2:143**.
  *Wa-mā kāna llāhu li-yuḍīʿa īmānakum* **hanya di 2:143**. *Inna llāha bi-n-nāsi
  la-ra'ūfun raḥīm* ada di **2:143 dan 22:65**.
- **2:144 — *qad narā taqalluba wajhika fī s-samā'* hanya di 2:144.** *Fa-walli
  wajhaka shaṭra l-masjidi l-ḥarām* ada di **2:144, 2:149, 2:150**. *Wa-ḥaythu mā
  kuntum fa-wallū wujūhakum shaṭrahu* ada di **2:144 dan 2:150**. ***Wa-mā llāhu
  bi-ghāfilin ʿammā yaʿmalūn* (persona ketiga) ada di 2:144 dan 6:132** — bedakan
  dari rangkaian persona kedua *ʿammā taʿmalūn* (2:74, 2:85, 2:140, 2:149, 3:99;
  di luar Al-Baqarah juga 11:123, 27:93).
- **2:145 — *wa-la'ini t-tabaʿta ahwā'ahum* ada di 2:120, 2:145, dan 13:37** —
  2:145 adalah kemunculan kedua di Al-Baqarah sesudah 2:120. *Innaka idhan
  la-mina ẓ-ẓālimīn* **hanya di 2:145**. Seluruh rangkaian *wa-la'ini atayta
  lladhīna ūtū l-kitāba bi-kulli āyah* **hanya di 2:145**.
- **2:146 — *alladhīna ātaynāhumu l-kitāba yaʿrifūnahu kamā yaʿrifūna abnā'ahum*
  ada di 2:146 dan 6:20** — pembuka ayat yang sama persis (ternormalisasi) di dua
  surah. *Wa-inna farīqan minhum la-yaktumūna l-ḥaqq* **hanya di 2:146**;
  bandingkan 2:42 (*wa-taktumū l-ḥaqqa wa-antum taʿlamūn*) dan 3:71 — kemiripan
  lafaz, bukan frasa identik.
- **Tidak ada ayat 2:142–146 yang identik utuh** dengan ayat mana pun di 2:1–141
  (mentah maupun ternormalisasi) — pasangan identik utuh dalam seri tetap hanya dua:
  2:47 = 2:122 dan 2:134 = 2:141.
- **2:142:16–21 — *yahdī man yashāʾu ilā ṣirāṭin mustaqīm* ada di 2:142, 2:213,
  10:25, 24:46** (pola penutup yang berulang).
- **2:144:30–34 — *wa-mā llāhu bi-ghāfilin ʿammā yaʿmalūn* (ḍamīr 3mp) HANYA di
  2:144** di seluruh Qur'an; rumusan 2mp *ʿammā taʿmalūn* ada di 2:74, 2:85, 2:140,
  2:149, 3:99 — pasangan dekat yang membedakan persona, bukan pengulangan.

### §3.11 — Batas rukuk dan rub'

| Ayat | Quran.com `ruku_number` | AlQuranCloud `ruku` | `rub_el_hizb_number` | Keterangan |
|---|---|---|---|---|
| 2:142 | 18 | 18 | 9 | Rukuk 18 mulai; rubʿ ke-1 hizb 3; Juz 2 |
| 2:143 | 18 | 18 | 9 | Rukuk 18; rubʿ ke-1 hizb 3 |
| 2:144 | 18 | 18 | 9 | Rukuk 18; rubʿ ke-1 hizb 3 |
| 2:145 | 18 | 18 | 9 | Rukuk 18; rubʿ ke-1 hizb 3 |
| 2:146 | 18 | 18 | 9 | Rukuk 18; rubʿ ke-1 hizb 3 |

- **Rukuk 18 MULAI di rentang ini (di 2:142).** Tiga saksi: (1) Quran.com:
  `ruku_number` 17 untuk 2:136–141, 18 mulai 2:142 (dan 18 untuk 2:147 — dicek
  langsung). (2) AlQuranCloud: `ruku` 18 untuk 2:142–146. (3) Bimas: **tidak ada
  'ain kecil pada 2:142–146**; 'ain kecil Bimas di Surah 2 sebelumnya ada di 2:141
  (akhir rukuk 17), lalu berikutnya **2:147** — sehingga **rukuk 18 = 2:142–147**.
  Cek ke cetakan Mushaf tetap DRAF.
- **Rubʿ ke-1 hizb 3 (rub 9) DIBUKA 2:142** — Quran.com `rub_el_hizb_number` 9
  untuk kelima ayat; AlQuranCloud `hizbQuarter` 9; ۞ U+06DE di awal Arab Tanzil
  2:142 (dan di awal Arab Bimas 2:142). Rubʿ ke-4 hizb 2 (rub 8) berakhir di 2:141.
- **Juz 2 DIBUKA 2:142** (Quran.com `juz_number` 2 untuk 2:142–146; AlQuranCloud
  `juz` 2). Juz 1 berakhir di 2:141.
- **Halaman 22 dibuka 2:142; halaman 23 dibuka 2:146** (lihat §3.9.1).
- Tidak ada sajdah (`sajdah_number` null pada kelima ayat, Quran.com).

## §4 — Anotasi kata

Akar mengikuti halaman morfologi QAC (`wordmorphology.jsp`) per lokus; label POS
mengikuti halaman word-by-word QAC; angka sesudah lema adalah jumlah kemunculan
lema dalam rentang ini. Semua hitungan kata mengikuti segmentasi QAC (total 146
kata: 95 berkonten + 51 fungsi + 0 nama diri).
**Catatan metode (D-310):** halaman word-by-word QAC untuk 2:145 dan 2:146 adalah
satu halaman bersama yang byte-identik (berisi tautan morfologi kedua ayat
sekaligus); kolom kata di sini mengikuti morfologi per lokus yang telah diperiksa
langsung. **Konvensi lema (D-320):** lema dihitung 54 dengan konvensi nomina vs
fiʿil dipisah, bentuk fiʿil turunan berbeda (bentuk I vs VIII) dihitung lema
terpisah, dan ism fāʿil/ṣifah digabung ke lema dasarnya (yakni: ʿ-l-m 2 lema —
ʿalima/ʿilm; t-b-ʿ 2 lema — tabiʿa/ittabaʿa; q-l-b 2 lema — inqalaba/taqallub);
bila 1 lema per akar, totalnya 51 lema; bila *tābiʿ* dipisah dari *tabiʿa* dan
*mustaqīm* dipisah dari *istaqāma*, totalnya 56. D-288 tetap terbuka; konvensi
lema untuk Juz 2 menunggu keputusan manusia.

### §4.1 — QS 2:142 (21 token: 13 berkonten + 8 fungsi)

| No. | Token QAC | Transliterasi | Morfologi (QAC) | POS | Akar | Status |
|---|---|---|---|---|---|---|
| 1 | سَيَقُولُ | sa-yaqūlu | V-IMPF | V | q-w-l | TERVALIDASI |
| 2 | ٱلسُّفَهَآءُ | as-sufahā'u | N | N | s-f-h | TERVALIDASI |
| 3 | مِنَ | mina | P | P | — | fungsi |
| 4 | ٱلنَّاسِ | an-nās | N | N | n-w-s | DRAF |
| 5 | مَا | mā | REL | REL | — | fungsi |
| 6 | وَلَّىٰهُمْ | wallāhum | V + PRON | V | w-l-y | TERVALIDASI |
| 7 | عَن | ʿan | P | P | — | fungsi |
| 8 | قِبْلَتِهِمُ | qiblatihim | N + PRON | N | q-b-l | TERVALIDASI |
| 9 | ٱلَّتِى | al-latī | REL | REL | — | fungsi |
| 10 | كَانُوا۟ | kānū | V + PRON | V | k-w-n | TERVALIDASI |
| 11 | عَلَيْهَا | ʿalayhā | P + PRON | P | — | fungsi |
| 12 | قُل | qul | V-IMP | V | q-w-l | TERVALIDASI |
| 13 | لِّلَّهِ | lillāhi | P + PN | P | a-l-h | DRAF |
| 14 | ٱلْمَشْرِقُ | al-mashriqu | N | N | sh-r-q | TERVALIDASI |
| 15 | وَٱلْمَغْرِبُ | wa-l-maghrib | CONJ + N | N | gh-r-b | TERVALIDASI |
| 16 | يَهْدِى | yahdī | V-IMPF | V | h-d-y | TERVALIDASI |
| 17 | مَن | man | REL | REL | — | fungsi |
| 18 | يَشَآءُ | yashā'u | V-IMPF | V | sh-y-ʾ | TERVALIDASI |
| 19 | إِلَىٰ | ilā | P | P | — | fungsi |
| 20 | صِرَٰطٍ | ṣirāṭin | N | N | ṣ-r-ṭ | DRAF |
| 21 | مُّسْتَقِيمٍ | mustaqīm | N | N | q-w-m | TERVALIDASI |

Ringkasan: **13 berkonten** (11 TERVALIDASI + 2 DRAF: *an-nās*, *ṣirāṭ*) + **8 fungsi**
= 21. **Catatan:** 2:142:20 *ṣirāṭin* — lema *ṣirāṭ* (nakirah) DRAF, mengikuti
preseden lema-spesifik (D-312; keputusan koordinator §9.2).

### §4.2 — QS 2:143 (45 token: 32 berkonten + 13 fungsi)

| No. | Token QAC | Transliterasi | Morfologi (QAC) | POS | Akar | Status |
|---|---|---|---|---|---|---|
| 1 | وَكَذَٰلِكَ | wa-kadhālika | DEM | DEM | — | fungsi |
| 2 | جَعَلْنَٰكُمْ | jaʿalnākum | V + PRON | V | j-ʿ-l | TERVALIDASI |
| 3 | أُمَّةً | ummatan | N | N | ʾ-m-m | TERVALIDASI |
| 4 | وَسَطًا | wasaṭan | ADJ | ADJ | w-s-ṭ | TERVALIDASI |
| 5 | لِّتَكُونُوا۟ | li-takūnū | P + V | V | k-w-n | TERVALIDASI |
| 6 | شُهَدَآءَ | shuhadā'a | N | N | sh-h-d | TERVALIDASI |
| 7 | عَلَى | ʿalā | P | P | — | fungsi |
| 8 | ٱلنَّاسِ | an-nās | N | N | n-w-s | DRAF |
| 9 | وَيَكُونَ | wa-yakūna | CONJ + V | V | k-w-n | TERVALIDASI |
| 10 | ٱلرَّسُولُ | ar-rasūl | N | N | r-s-l | TERVALIDASI |
| 11 | عَلَيْكُمْ | ʿalaykum | P + PRON | P | — | fungsi |
| 12 | شَهِيدًا | shahīdan | N | N | sh-h-d | TERVALIDASI |
| 13 | وَمَا | wa-mā | CONJ + NEG | NEG | — | fungsi |
| 14 | جَعَلْنَا | jaʿalnā | V + PRON | V | j-ʿ-l | TERVALIDASI |
| 15 | ٱلْقِبْلَةَ | al-qiblah | N | N | q-b-l | TERVALIDASI |
| 16 | ٱلَّتِى | al-latī | REL | REL | — | fungsi |
| 17 | كُنتَ | kunta | V + PRON | V | k-w-n | TERVALIDASI |
| 18 | عَلَيْهَآ | ʿalayhā | P + PRON | P | — | fungsi |
| 19 | إِلَّا | illā | RES | RES | — | fungsi |
| 20 | لِنَعْلَمَ | li-naʿlama | P + V | V | ʿ-l-m | TERVALIDASI |
| 21 | مَن | man | REL | REL | — | fungsi |
| 22 | يَتَّبِعُ | yattabiʿu | V-IMPF | V | t-b-ʿ | TERVALIDASI |
| 23 | ٱلرَّسُولَ | ar-rasūl | N | N | r-s-l | TERVALIDASI |
| 24 | مِمَّن | mimman | P + REL | P | — | fungsi |
| 25 | يَنقَلِبُ | yanqalibu | V-IMPF | V | q-l-b | TERVALIDASI |
| 26 | عَلَىٰ | ʿalā | P | P | — | fungsi |
| 27 | عَقِبَيْهِ | ʿaqibayh | N + PRON | N | ʿ-q-b | TERVALIDASI |
| 28 | وَإِن | wa-in | CONJ + ACC | ACC | — | fungsi |
| 29 | كَانَتْ | kānat | V + PRON | V | k-w-n | TERVALIDASI |
| 30 | لَكَبِيرَةً | la-kabīratan | EMPH + ADJ | ADJ | k-b-r | TERVALIDASI |
| 31 | إِلَّا | illā | RES | RES | — | fungsi |
| 32 | عَلَى | ʿalā | P | P | — | fungsi |
| 33 | ٱلَّذِينَ | al-ladhīna | REL | REL | — | fungsi |
| 34 | هَدَى | hadā | V-PERF | V | h-d-y | TERVALIDASI |
| 35 | ٱللَّهُ | Allāh | PN | PN | a-l-h | DRAF |
| 36 | وَمَا | wa-mā | CONJ + NEG | NEG | — | fungsi |
| 37 | كَانَ | kāna | V-PERF | V | k-w-n | TERVALIDASI |
| 38 | ٱللَّهُ | Allāh | PN | PN | a-l-h | DRAF |
| 39 | لِيُضِيعَ | li-yuḍīʿa | P + V | V | ḍ-y-ʿ | TERVALIDASI |
| 40 | إِيمَٰنَكُمْ | īmānakum | N + PRON | N | ʾ-m-n | TERVALIDASI |
| 41 | إِنَّ | inna | ACC | ACC | — | fungsi |
| 42 | ٱللَّهَ | Allāha | PN | PN | a-l-h | DRAF |
| 43 | بِٱلنَّاسِ | bi-n-nās | P + N | N | n-w-s | DRAF |
| 44 | لَرَءُوفٌ | la-ra'ūfun | EMPH + ADJ | ADJ | r-ʾ-f | TERVALIDASI |
| 45 | رَّحِيمٌ | raḥīmun | ADJ | ADJ | r-ḥ-m | TERVALIDASI |

Ringkasan: **32 berkonten** (29 TERVALIDASI + 3 DRAF: *Allāh* ×2, *an-nās* ×1) +
**13 fungsi** = 45. *Kawna* 5× (2:143:5, 9, 17, 29, 37). 2:143:9 *wa-yakūna*
dihitung berkonten (fiʿil) meski diawali *wa-*; 2:143:4 *wasaṭan* adalah kemunculan
pertama akar w-s-ṭ di Al-Baqarah — TERVALIDASI.

### §4.3 — QS 2:144 (34 token: 22 berkonten + 12 fungsi)

| No. | Token QAC | Transliterasi | Morfologi (QAC) | POS | Akar | Status |
|---|---|---|---|---|---|---|
| 1 | قَدْ | qad | CERT | CERT | — | fungsi |
| 2 | نَرَىٰ | narā | V-IMPF | V | r-ʾ-y | TERVALIDASI |
| 3 | تَقَلُّبَ | taqalluba | N | N | q-l-b | TERVALIDASI |
| 4 | وَجْهِكَ | wajhika | N + PRON | N | w-j-h | TERVALIDASI |
| 5 | فِى | fī | P | P | — | fungsi |
| 6 | ٱلسَّمَآءِ | as-samā' | N | N | s-m-w | TERVALIDASI |
| 7 | فَلَنُوَلِّيَنَّكَ | fa-la-nuwalliyannaka | CONJ + EMPH + V + PRON | V | w-l-y | TERVALIDASI |
| 8 | قِبْلَةً | qiblatan | N | N | q-b-l | TERVALIDASI |
| 9 | تَرْضَىٰهَا | tarḍāhā | V + PRON | V | r-ḍ-w | TERVALIDASI |
| 10 | فَوَلِّ | fa-walli | CONJ + V-IMP | V | w-l-y | TERVALIDASI |
| 11 | وَجْهَكَ | wajhaka | N + PRON | N | w-j-h | TERVALIDASI |
| 12 | شَطْرَ | shaṭra | N | LOC | sh-ṭ-r | TERVALIDASI |
| 13 | ٱلْمَسْجِدِ | al-masjid | N | N | s-j-d | TERVALIDASI |
| 14 | ٱلْحَرَامِ | al-ḥarām | ADJ | ADJ | ḥ-r-m | TERVALIDASI |
| 15 | وَحَيْثُ | wa-ḥaythu | CONJ + REM+COND | REM+COND | — | fungsi |
| 16 | مَا | mā | COND | COND | — | fungsi |
| 17 | كُنتُمْ | kuntum | V + PRON | V | k-w-n | TERVALIDASI |
| 18 | فَوَلُّوا۟ | fa-wallū | CONJ + V-IMP | V | w-l-y | TERVALIDASI |
| 19 | وُجُوهَكُمْ | wujūhakum | N + PRON | N | w-j-h | TERVALIDASI |
| 20 | شَطْرَهُۥ | shaṭrahu | N + PRON | LOC | sh-ṭ-r | TERVALIDASI |
| 21 | وَإِنَّ | wa-inna | CONJ + ACC | ACC | — | fungsi |
| 22 | ٱلَّذِينَ | al-ladhīna | REL | REL | — | fungsi |
| 23 | أُوتُوا۟ | ūtū | V + PRON | V | ʾ-t-y | TERVALIDASI |
| 24 | ٱلْكِتَٰبَ | al-kitāb | N | N | k-t-b | TERVALIDASI |
| 25 | لَيَعْلَمُونَ | la-yaʿlamūn | EMPH + V | V | ʿ-l-m | TERVALIDASI |
| 26 | أَنَّهُ | annahu | ACC + PRON | ACC | — | fungsi |
| 27 | ٱلْحَقُّ | al-ḥaqq | N | N | ḥ-q-q | TERVALIDASI |
| 28 | مِن | min | P | P | — | fungsi |
| 29 | رَّبِّهِمْ | rabbihim | N + PRON | N | r-b-b | TERVALIDASI |
| 30 | وَمَا | wa-mā | CONJ + NEG | NEG | — | fungsi |
| 31 | ٱللَّهُ | Allāh | PN | PN | a-l-h | DRAF |
| 32 | بِغَٰفِلٍ | bi-ghāfilin | P + ADJ | ADJ | gh-f-l | TERVALIDASI |
| 33 | عَمَّا | ʿammā | P + REL | P | — | fungsi |
| 34 | يَعْمَلُونَ | yaʿmalūn | V-IMPF | V | ʿ-m-l | TERVALIDASI |

Ringkasan: **22 berkonten** (21 TERVALIDASI + 1 DRAF: *Allāh*) + **12 fungsi** = 34.
*W-l-y* 3× (2:144:7, 10, 18); *w-j-h* 3× (4, 11, 19); *sh-ṭ-r* 2× (12, 20).
2:144:15 *wa-ḥaythu* — tanpa akar → fungsi, label QAC `REM+COND` (bukan `LOC`/`T`);
2:144:12 dan 2:144:20 — saksi ẓarf 20 dan 21 (lihat §4.7).

### §4.4 — QS 2:145 (32 token: 19 berkonten + 13 fungsi)

| No. | Token QAC | Transliterasi | Morfologi (QAC) | POS | Akar | Status |
|---|---|---|---|---|---|---|
| 1 | وَلَئِنْ | wa-la'in | CONJ + COND | COND | — | fungsi |
| 2 | أَتَيْتَ | atayta | V + PRON | V | ʾ-t-y | TERVALIDASI |
| 3 | ٱلَّذِينَ | al-ladhīna | REL | REL | — | fungsi |
| 4 | أُوتُوا۟ | ūtū | V + PRON | V | ʾ-t-y | TERVALIDASI |
| 5 | ٱلْكِتَٰبَ | al-kitāb | N | N | k-t-b | TERVALIDASI |
| 6 | بِكُلِّ | bi-kulli | P + N | N | k-l-l | TERVALIDASI |
| 7 | ءَايَةٍ | āyatin | N | N | ʾ-y-y | TERVALIDASI |
| 8 | مَّا | mā | NEG | NEG | — | fungsi |
| 9 | تَبِعُوا۟ | tabiʿū | V + PRON | V | t-b-ʿ | TERVALIDASI |
| 10 | قِبْلَتَكَ | qiblataka | N + PRON | N | q-b-l | TERVALIDASI |
| 11 | وَمَآ | wa-mā | CONJ + NEG | NEG | — | fungsi |
| 12 | أَنتَ | anta | PRON | PRON | — | fungsi |
| 13 | بِتَابِعٍ | bi-tābiʿin | P + N | N | t-b-ʿ | TERVALIDASI |
| 14 | قِبْلَتَهُمْ | qiblatahum | N + PRON | N | q-b-l | TERVALIDASI |
| 15 | وَمَا | wa-mā | CONJ + NEG | NEG | — | fungsi |
| 16 | بَعْضُهُم | baʿḍuhum | N + PRON | N | b-ʿ-ḍ | TERVALIDASI |
| 17 | بِتَابِعٍ | bi-tābiʿin | P + N | N | t-b-ʿ | TERVALIDASI |
| 18 | قِبْلَةَ | qiblata | N | N | q-b-l | TERVALIDASI |
| 19 | بَعْضٍ | baʿḍin | N | N | b-ʿ-ḍ | TERVALIDASI |
| 20 | وَلَئِنِ | wa-la'ini | CONJ + COND | COND | — | fungsi |
| 21 | ٱتَّبَعْتَ | ittabaʿta | V + PRON | V | t-b-ʿ | TERVALIDASI |
| 22 | أَهْوَآءَهُم | ahwā'ahum | N + PRON | N | h-w-y | TERVALIDASI |
| 23 | مِّنۢ | min | P | P | — | fungsi |
| 24 | بَعْدِ | baʿdi | N | N | b-ʿ-d | TERVALIDASI |
| 25 | مَا | mā | REL | REL | — | fungsi |
| 26 | جَآءَكَ | jā'aka | V + PRON | V | j-y-ʾ | TERVALIDASI |
| 27 | مِنَ | mina | P | P | — | fungsi |
| 28 | ٱلْعِلْمِ | al-ʿilm | N | N | ʿ-l-m | TERVALIDASI |
| 29 | إِنَّكَ | innaka | ACC + PRON | ACC | — | fungsi |
| 30 | إِذًا | idhan | SUB | SUB | — | fungsi |
| 31 | لَّمِنَ | la-mina | EMPH + P | P | — | fungsi |
| 32 | ٱلظَّٰلِمِينَ | aẓ-ẓālimīn | N | N | ẓ-l-m | TERVALIDASI |

Ringkasan: **19 berkonten** (19 TERVALIDASI + 0 DRAF) + **13 fungsi** = 32. *Q-b-l*
3× (10, 14, 18); *t-b-ʿ* 4× (9, 13, 17, 21); *b-ʿ-ḍ* 2× (16, 19); *b-ʿ-d* 1× (24);
*ʾ-t-y* 2× (2, 4). **Catatan:** tidak ada `END` pada 2:145 — QAC menutup ayat 2:145 tanpa
menandai penutup ayat (di halaman bersama, 2:145 dan 2:146 tercantum di halaman
yang sama); 2:145:24 *baʿdi* diklasifikasi berkonten (bukan ẓarf) karena halaman
morfologinya menyatakan label `N` dan QAC menyertakan akar b-ʿ-ḍ; 2:145:31
*la-mina* dihitung satu token (EMP + P) dan bukan dua token fungsi.

### §4.5 — QS 2:146 (14 token: 9 berkonten + 5 fungsi)

| No. | Token QAC | Transliterasi | Morfologi (QAC) | POS | Akar | Status |
|---|---|---|---|---|---|---|
| 1 | ٱلَّذِينَ | al-ladhīna | REL | REL | — | fungsi |
| 2 | ءَاتَيْنَٰهُمُ | ātaynāhumu | V + PRON | V | ʾ-t-y | TERVALIDASI |
| 3 | ٱلْكِتَٰبَ | al-kitāb | N | N | k-t-b | TERVALIDASI |
| 4 | يَعْرِفُونَهُۥ | yaʿrifūnahu | V + PRON | V | ʿ-r-f | TERVALIDASI |
| 5 | كَمَا | kamā | SUB | SUB | — | fungsi |
| 6 | يَعْرِفُونَ | yaʿrifūn | V-IMPF | V | ʿ-r-f | TERVALIDASI |
| 7 | أَبْنَآءَهُمْ | abnā'ahum | N + PRON | N | b-n-y | TERVALIDASI |
| 8 | وَإِنَّ | wa-inna | CONJ + ACC | ACC | — | fungsi |
| 9 | فَرِيقًا | farīqan | N | N | f-r-q | TERVALIDASI |
| 10 | مِّنْهُمْ | minhum | P + PRON | P | — | fungsi |
| 11 | لَيَكْتُمُونَ | la-yaktumūn | EMPH + V | V | k-t-m | TERVALIDASI |
| 12 | ٱلْحَقَّ | al-ḥaqq | N | N | ḥ-q-q | TERVALIDASI |
| 13 | وَهُمْ | wa-hum | CONJ + PRON | PRON | — | fungsi |
| 14 | يَعْلَمُونَ | yaʿlamūn | V-IMPF | V | ʿ-l-m | TERVALIDASI |

Ringkasan: **9 berkonten** (9 TERVALIDASI + 0 DRAF) + **5 fungsi** = 14. *ʿ-r-f*
2× (4, 6). **Catatan:** hitungan 2:146 disilang-cek lewat halaman bersama QAC
(2:145+2:146) + `wordmorphology.jsp?location=(2:146:1)`, `(2:146:7)`, `(2:146:14)`
+ Quran.com API v4 (14 kata saja); **tidak ada** `END` terpisah untuk 2:146 di
halaman bersama — penutup ayat tidak ditandai, berbeda dengan kelima ayat yang
menyertakan END (2:142, 2:143, 2:144) — anomali ini mungkin akibat struktur
halaman bersama dan tidak memengaruhi hitungan kata.

### §4.6 — Daftar akar rentang ini (51 akar, 54 lema; 48 TERVALIDASI, 3 DRAF)

| Akar | Lema | Lokasi | Status | Keterangan |
|---|---|---|---|---|
| a-l-h | Allāh (5) | 2:142:13, 2:143:35, 2:143:38, 2:143:42, 2:144:31 | DRAF | DRAF lema-spesifik *Allāh* (preseden D-209); *ilāh* tidak muncul |
| ʾ-m-m | ummatan | 2:143:3 | TERVALIDASI | |
| ʾ-m-n | īmānakum | 2:143:40 | TERVALIDASI | |
| ʾ-t-y | atayta, ūtū, ātaynāhumu | 2:144:23, 2:145:2, 2:145:4, 2:146:2 | TERVALIDASI | 4× |
| ʾ-y-y | āyatin | 2:145:7 | TERVALIDASI | |
| b-ʿ-ḍ | baʿḍ | 2:145:16, 2:145:19 | TERVALIDASI | 2× |
| b-ʿ-d | baʿd | 2:145:24 | TERVALIDASI | |
| b-n-y | abnā'ahum | 2:146:7 | TERVALIDASI | |
| ḍ-y-ʿ | yuḍīʿa | 2:143:39 | TERVALIDASI | **BARU** (sesi ini) |
| f-r-q | farīqan | 2:146:9 | TERVALIDASI | |
| gh-f-l | ghāfilin | 2:144:32 | TERVALIDASI | |
| gh-r-b | maghrib | 2:142:15 | TERVALIDASI | |
| h-d-y | yahdī, hadā | 2:142:16, 2:143:34 | TERVALIDASI | 2× |
| ḥ-q-q | al-ḥaqq | 2:144:27, 2:146:12 | TERVALIDASI | 2× |
| ḥ-r-m | al-ḥarām | 2:144:14 | TERVALIDASI | Bukan akar baru (sudah 2:85) |
| h-w-y | ahwā'ahum | 2:145:22 | TERVALIDASI | (naik TERVALIDASI di dossier 2:116–120) |
| j-ʿ-l | jaʿalnākum, jaʿalnā | 2:143:2, 2:143:14 | TERVALIDASI | 2× |
| j-y-ʾ | jā'aka | 2:145:26 | TERVALIDASI | |
| k-b-r | kabīratan | 2:143:30 | TERVALIDASI | |
| k-l-l | kulli | 2:145:6 | TERVALIDASI | |
| k-t-b | al-kitāb | 2:144:24, 2:145:5, 2:146:3 | TERVALIDASI | 3× |
| k-t-m | yaktumūn | 2:146:11 | TERVALIDASI | |
| k-w-n | kāna, kunta, kuntum, yakūna, takūnū | 2:142:10, 2:143:5, 2:143:9, 2:143:17, 2:143:29, 2:143:37, 2:144:17 | TERVALIDASI | 7×; ʾal-kā'in tidak muncul |
| n-w-s | an-nās (3) | 2:142:4, 2:143:8, 2:143:43 | DRAF | DRAF lema-spesifik (warisan) |
| ʿ-l-m | ʿalima, ʿilm (2 lema) | 2:143:20, 2:144:25, 2:145:28, 2:146:14 | TERVALIDASI | 4× |
| ʿ-m-l | yaʿmalūn | 2:144:34 | TERVALIDASI | |
| ʿ-q-b | ʿaqibayh | 2:143:27 | TERVALIDASI | **BARU** (sesi ini) |
| q-b-l | qiblah | 2:142:8, 2:143:15, 2:144:8, 2:145:10, 2:145:14, 2:145:18 | TERVALIDASI | 6×; terapkan D-71: q-b-l TERVALIDASI, DRAF hanya untuk lema *qablika* (2:144:9 *tarḍāhā* bukan *qablika*) |
| q-l-b | inqalaba, taqallub (2 lema) | 2:143:25, 2:144:3 | TERVALIDASI | 2× |
| q-w-l | yaqūlu, qul | 2:142:1, 2:142:12 | TERVALIDASI | 2× |
| q-w-m | mustaqīm | 2:142:21 | TERVALIDASI | |
| r-ʾ-f | ra'ūfun | 2:143:44 | TERVALIDASI | **BARU** (sesi ini) |
| r-ʾ-y | narā | 2:144:2 | TERVALIDASI | |
| r-b-b | rabbihim | 2:144:29 | TERVALIDASI | |
| r-ḍ-w | tarḍāhā | 2:144:9 | TERVALIDASI | Bukan akar baru (sudah 2:105) |
| r-ḥ-m | raḥīm | 2:143:45 | TERVALIDASI | |
| r-s-l | ar-rasūl | 2:143:10, 2:143:23 | TERVALIDASI | 2× |
| s-f-h | as-sufahā' | 2:142:2 | TERVALIDASI | Bukan akar baru (sudah 2:13, 2:130) |
| s-j-d | al-masjid | 2:144:13 | TERVALIDASI | |
| sh-h-d | shuhadā', shahīd | 2:143:6, 2:143:12 | TERVALIDASI | 2× |
| sh-r-q | al-mashriq | 2:142:14 | TERVALIDASI | |
| sh-ṭ-r | shaṭra | 2:144:12, 2:144:20 | TERVALIDASI | **BARU** (sesi ini); 2×; juga saksi ẓarf 20–21 |
| sh-y-ʾ | yashā'u | 2:142:18 | TERVALIDASI | |
| s-m-w | as-samā' | 2:144:6 | TERVALIDASI | (preseden s-m-w: samā' TERVALIDASI) |
| ṣ-r-ṭ | ṣirāṭin | 2:142:20 | DRAF | Warisan Fatihah 1:6; pertama di Al-Baqarah; BUKAN akar baru (D-312) |
| t-b-ʿ | tabiʿa, ittabaʿa (2 lema) | 2:143:22, 2:145:9, 2:145:13, 2:145:17, 2:145:21 | TERVALIDASI | 5× |
| w-j-h | wajh | 2:144:4, 2:144:11, 2:144:19 | TERVALIDASI | 3× |
| w-l-y | wallāhum, nuwalliyannaka, walli, wallū | 2:142:6, 2:144:7, 2:144:10, 2:144:18 | TERVALIDASI | 4× |
| w-s-ṭ | wasaṭan | 2:143:4 | TERVALIDASI | **BARU** (sesi ini) |
| ẓ-l-m | aẓ-ẓālimīn | 2:145:32 | TERVALIDASI | |
| ʿ-r-f | yaʿrifūn | 2:146:4, 2:146:6 | TERVALIDASI | 2× |

**Rekap akar:** 51 akar berbeda; 54 lema (konvensi D-320); 48 TERVALIDASI; 3 DRAF
(a-l-h, n-w-s, ṣ-r-ṭ). **Tingkat token berkonten: 86 TERVALIDASI + 9 DRAF = 95.**
Komposisi: 95 berkonten + 51 fungsi + **0 nama diri** = 146.

**Akar baru di Al-Baqarah sesi ini (5, semua TERVALIDASI):** w-s-ṭ, sh-ṭ-r, r-ʾ-f,
ḍ-y-ʿ, ʿ-q-b. **Total akar Al-Baqarah kini 258 (249 TERVALIDASI, 9 DRAF)** — 8 DRAF
warisan Juz 1 (a-l-h, n-w-s, y-q-n, ʾ-kh-r, ʾ-w-l, dh-w-y, w-y-l, ʿ-l-n) + ṣ-r-ṭ.
**Tidak ada akar naik status sesi ini.**

### §4.7 — Ẓarf per lokus

Saksi ẓarf dalam seri ini: **saksi 20 dan 21, keduanya pada 2:144.**

- **Saksi 20:** *shaṭra* (2:144:12, LOC, sh-ṭ-r) — berakar → berkonten, TERVALIDASI.
- **Saksi 21:** *shaṭrahu* (2:144:20, LOC, sh-ṭ-r) — berakar → berkonten, TERVALIDASI.
- **Bukan ẓarf:** *wa-ḥaythu* (2:144:15) tanpa akar → fungsi (QAC `REM+COND`, bukan
  `LOC`/`T`); *baʿdi* (2:145:24) label `N`, berakar → berkonten (bukan ẓarf).

**D-48 tetap KONFLIK — tidak diubah (D-332):** saksi ẓarf 20–21 adalah pasangan yang
berakar (dua kali berakar dari dua saksi), sehingga mendukung sisi revisi yang
menghitung *ʿinda* dan *fawqa* sebagai berkonten, tetapi tidak menutup sengketa:
revisi 2:61–65 masih menunggu keputusan manusia; klasifikasi ẓarf per lokus tetap
berlaku, dan dua saksi baru ini mengikuti klasifikasi per lokus yang sudah
ditetapkan (berakar → berkonten; tidak berakar → fungsi).

### §4.8 — Catatan morfologi

1. **Cakupan:** 146/146 halaman `wordmorphology.jsp` berisi, HTTP 200, 0 lokus
   gagal, 0 respons 429 (D-310) — curl langsung, jeda ±0,7 detik. Hitungan 146
   kata (95 berkonten + 51 fungsi) diverifikasi dengan validasi kedua lewat
   Quran.com API v4 (146 kata saja).
2. **Tanpa akar pada halaman morfologi QAC: 51 lokus** — daftar per jenis:
   *CONJ* 6, *REL* 7, *PRON* 3, *NEG* 6, *P* 16, *ACC* 5, *COND* 4, *DEM* 1,
   *RES* 2, *CERT* 1, *SUB* 1 (2:145:30 *idhan*; 2:146:5 *kamā* = SUB tanpa akar),
   *REM+COND* 1 (2:144:15 *wa-ḥaythu*), dan *P+PRON* (lokasi spesifik: 2:143:24
   *mimman* (P + REL, 1), 2:144:18 *fa-wallū* (CONJ + V-IMP, 1) — diperiksa dua
   sumber, tetap tanpa akar). **Catatan:** 2:144:31 *Allāh* berakar (a-l-h) dan
   masuk DRAF, bukan fungsi. 2:142:20 *ṣirāṭin* berakar (ṣ-r-ṭ) dan masuk DRAF.
   *Wa-ḥaythu* (2:144:15) tanpa akar → fungsi, label QAC `REM+COND` (bukan
   `LOC`/`T`).
3. **Lema menurut konvensi D-320:** 54 lema (bila 1 lema per akar → 51; bila
   *tābiʿ* dipisah dari *tabiʿa* dan *mustaqīm* dipisah dari *istaqāma* → 56).
4. **Bentuk fiʿil turunan pada akar yang sama dihitung lema terpisah:** *tābiʿ*
   (ism fāʿil) digabung ke lema dasar *tabiʿa*; *mustaqīm* (ism fāʿil bentuk X)
   digabung ke lema dasar *istaqāma*; *taqallub* (maṣdar bentuk V) dihitung lema
   terpisah dari *inqalaba* (bentuk VII); *ʿalima* (fiʿil) dihitung lema terpisah
   dari *ʿilm* (nomina); *ittabaʿa* (bentuk VIII) dihitung lema terpisah dari
   *tabiʿa* (bentuk I).
5. **Tidak ada nama diri pada rentang ini (D-319):** pertama kalinya satu rentang
   penuh tanpa token nama diri (0 dari 146 token). Rentang sebelumnya selalu
   memuat setidaknya satu nama diri (*Allāh* diklasifikasi PN oleh QAC tetapi
   dikecualikan sebagai nama diri di sini — *Allāh* adalah nama Allah, bukan
   nama diri manusia/tempat; preseden seri ini).
6. **Ṣ-l-w tidak muncul** (D-317): tidak ada lokus *aṣ-ṣalāh* pada 2:142–146;
   D-93/D-109 (keputusan manusia soal ṣ-l-w) tetap terbuka.
7. **D-209 tidak tersentuh** (D-318): tidak ada lema *ilāh* pada rentang ini.
8. **Tatweel 0; syaddah 50; 0 pola tertukar** (lihat §3.6).
9. **Bayna.co 404** pada kelima ayat (D-295) — bukan saksi ketiga; QAC = Quran.com
   selisih 0.

## §5 — Perbandingan tafsir

Sumber yang dibaca tim (untuk §5; nomor halaman DRAF — D-321, D-322):
- **Hamka, *Tafsir Al-Azhar* Jilid 1** (archive.org item `tafsiralazhar08_201912`):
  Muqaddimah Juz 2 hlm. 325–328; "Dari Hal Kiblat I" hlm. 328–335 (2:142 hlm.
  330–332; 2:143 hlm. 332–335); "Dari Hal Kiblat II" hlm. 336–339 (2:144 hlm.
  336–337; 2:145 hlm. 337–338; 2:146 hlm. 338–339).
- **Al-Mishbah Jilid 1** (PDF storage.googleapis.com, 653 hlm.): Kelompok IX dibuka
  hlm. cetak 344; 2:142 hlm. 345–346; 2:143 hlm. 346–349; 2:144 hlm. 349–351;
  2:145 hlm. 351–353; 2:146 hlm. 353–354 (rumus cetak = PDF − 15, DRAF).
- **Kemenag tahlili** via surahquran.com 5/5; **ringkas** via litequran.net 5/5,
  disilang-cek surahquran.com "Al-wajiz" 5/5 teks sama. **Jalalayn 5/5** via
  surahquran.com tetap sekunder. **Muslimkita.id belum dicek sesi ini** (D-330).
- **PERINGATAN untuk tim 2:147–151 (D-328):** pada ekstraksi teks PDF Al-Mishbah,
  judul "AYAT 147" mengutip terjemahan 2:148 dan "AYAT 148" mengutip terjemahan
  2:147 — kepala uraian tampak tertukar; tim 2:147–151 harus memeriksa langsung
  pada PDF/cetakan, jangan mengandalkan ekstraksi ini.
- **Koreksi Hamka (D-329):** Hamka (hlm. 339, sebagaimana terbaca pada pemindaian)
  menulis Mongol menghancurkan Baghdad tahun "1286" (historis 1258) — kemungkinan
  salah baca OCR atau kekeliruan penulis; verifikasi ke cetakan.

### §5.1 — QS 2:142

**Hamka (hlm. 330–332, "Dari Hal Kiblat I")** — *As-sufahā'* adalah orang-orang
yang bodoh, ringan akal, dan tidak sanggup memahami hikmah perpindahan kiblat —
meliputi orang Yahudi, orang Nasrani, dan orang munafik. Mereka memperolok
perpindahan kiblat sebagai bukti Nabi Muhammad tidak konsisten. Pertanyaan
"*mā wallāhum*" adalah pertanyaan ejekan yang dijawab Allah dengan perintah
"*qul*": Timur dan Barat milik Allah — arah mana pun sama di sisi-Nya. Perpindahan
kiblat adalah ujian ketaatan, bukan soal arah. Hamka mencatat dua pendapat soal
nasikh-mansukh kiblat: (1) perintah baru membatalkan perintah lama; (2) perintah
lama tidak dibatalkan melainkan dilengkapi dan disempurnakan oleh perintah baru —
ia condong ke pendapat kedua. Hamka mengutip hadis Ibn Abbas dan Jalalayn
(sekunder) tentang orang yang meninggal sebelum kiblat beralih.

**Al-Mishbah (hlm. 345–346)** — *As-sufahā'* adalah orang-orang yang dangkal
pikirannya, yang menilai agama dari lahirnya saja — meliputi kaum Yahudi yang
menuduh Nabi tidak tetap pendirian dan kaum munafik yang ikut mengejek. Perpindahan
kiblat adalah ujian keimanan: siapa yang taat mengikuti perintah baru, dan siapa
yang terikat pada kebiasaan lama. "*Qul lillāhi l-mashriqu wa-l-maghrib*" menegaskan
seluruh arah milik Allah; yang penting bukan arahnya melainkan ketaatan kepada
perintah-Nya. Al-Mishbah mencatat: perubahan kiblat terjadi 16 atau 17 bulan
sesudah hijrah (Rajab tahun ke-2 Hijriah), dan Nabi menunggu wahyu dengan menengadah
ke langit (lihat 2:144).

**Tahlili** — Orang-orang yang kurang akal (Yahudi, Nasrani, munafik) bertanya dengan
nada mengejek mengapa kiblat dipindah dari Baitulmaqdis ke Ka'bah. Jawabannya:
Timur dan Barat milik Allah; Dia memberi petunjuk kepada siapa yang dikehendaki
ke jalan yang lurus. Perpindahan kiblat adalah ujian dan perintah Allah yang
wajib ditaati; arah tidak menentukan nilai ibadah, ketaatanlah yang menentukan.

**Ringkas** — Orang-orang bodoh (Yahudi dan munafik) mempertanyakan perpindahan
kiblat dari Baitulmaqdis. Jawabannya: Timur dan Barat milik Allah; Dia memberi
petunjuk kepada siapa yang Dia kehendaki ke jalan yang lurus. Ringkas menyisipkan
"16 sampai 17 bulan" dan "Rajab tahun ke-2 Hijriah" — pinjaman tahlili yang jelas
(D-324).

**Perbandingan** — Ketiganya sepakat: *as-sufahā'* = Yahudi/Nasrani/munafik yang
mengejek; perpindahan kiblat adalah ujian ketaatan, bukan soal arah. Hamka paling
luas (dua pendapat nasikh-mansukh; hadis Ibn Abbas). Al-Mishbah menekankan ujian
keimanan dan menunggu wahyu. **Pluralitas (D-325):** siapa tepatnya *as-sufahā'* —
Hamka menyebut Yahudi, Nasrani, dan munafik; Al-Mishbah Yahudi dan munafik;
tahlili/ringkas Yahudi dan munafik.

### §5.2 — QS 2:143

**Hamka (hlm. 332–335)** — *Ummatan wasaṭan* adalah umat yang berada di jalan
tengah: tidak seperti Yahudi yang berlebih-lebihan dalam hukum dan Nasrani yang
berlebih-lebihan dalam keyakinan, dan tidak seperti Yunani yang mengutamakan akal
dan India yang mengutamakan rohani — umat Islam mengambil jalan tengah antara
keduanya. Umat ini menjadi saksi atas manusia di hari kiamat, dan Rasul menjadi
saksi atas umat ini. Perpindahan kiblat adalah ujian untuk membedakan pengikut
Rasul yang sejati dari yang berbalik. Hamka mencatat perdebatan panjang soal
nasikh-mansukh dan mengutip hadis tentang salat orang yang meninggal sebelum
kiblat beralih (Ibnu Abbas + Jalalayn sekunder). "*Wa-mā kāna llāhu li-yuḍīʿa
īmānakum*" — Allah tidak menyia-nyiakan iman (salat) mereka yang salat menghadap
Baitulmaqdis sebelum perpindahan. Penutup: Allah Maha Pengasih lagi Maha
Penyayang kepada manusia.

**Al-Mishbah (hlm. 346–349)** — *Ummatan wasaṭan* ditafsirkan tiga lapis: (1)
umat yang moderat dan menjadi teladan — adil dan seimbang dalam keyakinan,
pikiran, sikap, dan perilaku (sejalan dengan catatan kaki Kemenag no. 40);
(2) umat pertengahan antara Tuhan dan dunia — tidak mengutamakan akhirat
sampai melupakan dunia, tidak pula sebaliknya; (3) umat yang menjadi saksi atas
manusia di hari kiamat, dan Rasul menjadi saksi atas mereka. Al-Mishbah
menekankan *li-naʿlama* (agar Kami mengetahui) sebagai pengetahuan dalam
kenyataan — Allah mengetahui sejak azali, tetapi ujian menampakkan siapa yang
taat dan siapa yang berbalik. "*La-kabīratan*" — perpindahan kiblat itu berat,
kecuali bagi yang diberi petunjuk. "*Wa-mā kāna llāhu li-yuḍīʿa īmānakum*" —
Allah tidak menyia-nyiakan iman/salat mereka yang telah salat ke arah
Baitulmaqdis; salat mereka tetap diterima. Penutup menegaskan kasih sayang
Allah kepada manusia.

**Tahlili** — Umat Islam dijadikan umat yang adil dan pilihan (umat pertengahan)
agar menjadi saksi atas manusia, dan Rasul menjadi saksi atas mereka. Kiblat
lama ditetapkan hanya sebagai ujian untuk mengetahui siapa yang mengikuti Rasul
dan siapa yang berbalik. Perpindahan kiblat itu berat kecuali bagi yang diberi
petunjuk Allah. Allah tidak menyia-nyiakan iman (salat) mereka. Allah Maha
Pengasih lagi Maha Penyayang kepada manusia.

**Ringkas** — Umat Islam dijadikan umat terbaik (umat pertengahan) agar menjadi
saksi atas manusia, dan Rasul menjadi saksi atas mereka. Kiblat lama hanya ujian
untuk membedakan pengikut Rasul dari yang berbalik. Perpindahan kiblat itu berat
kecuali bagi yang diberi petunjuk. Allah tidak menyia-nyiakan iman mereka. Allah
Maha Pengasih lagi Maha Penyayang kepada manusia. Ringkas menyisipkan kontras
"ajaran yang baku" vs "kebijakan Allah" dan pembuka Ibrahim yang unik (D-324).

**Perbandingan** — **Pluralitas terpenting rentang ini (D-325): apa *ummatan
wasaṭan*.** Hamka: jalan tengah tiga agama + jalan tengah Yunani (akal) dan India
(rohani). Al-Mishbah: tiga lapis — moderat-teladan; pertengahan Tuhan–dunia; saksi
di hari kiamat. Tahlili: adil-pilihan, saksi atas keingkaran kafir. Ringkas: umat
terbaik. Catatan kaki Kemenag no. 40 (D-291): "umat pilihan, terbaik, adil, dan
seimbang, baik dalam keyakinan, pikiran, sikap, maupun perilaku." Ketiganya
sepakat soal *li-naʿlama* sebagai ujian yang menampakkan ketaatan dalam kenyataan,
dan soal *īmānakum* = salat mereka yang telah dikerjakan ke arah Baitulmaqdis
tetap diterima Allah.

### §5.3 — QS 2:144

**Hamka (hlm. 336–337)** — *Qad narā taqalluba wajhika* — Nabi sering menengadah
ke langit menunggu wahyu tentang kiblat; beliau merindukan Ka'bah tetapi tidak
meminta dengan lisan, hanya dengan wajah yang menengadah. Allah memalingkan
beliau ke kiblat yang beliau sukai — Ka'bah. Perintah "*fa-walli wajhaka*" berlaku
untuk seluruh umat: di mana pun berada, hadapkanlah wajah ke arah Masjidilharam.
Hamka mencatat: Ahlul Kitab mengetahui kebenaran perpindahan kiblat ini dari
kitab mereka — Taurat dan Injil menyebut sifat-sifat Nabi dan kiblatnya — tetapi
sebagian menyembunyikannya. "*Wa-mā llāhu bi-ghāfilin ʿammā yaʿmalūn*" — Allah
tidak lengah terhadap apa yang mereka kerjakan.

**Al-Mishbah (hlm. 349–351)** — *Qad* di sini bermakna penegasan: sungguh Kami
telah melihat Nabi menengadah ke langit, mengharapkan kiblat Ka'bah. Allah
memalingkan beliau ke kiblat yang beliau ridai. Perintah menghadap Masjidilharam
berlaku di mana pun kaum muslim berada — kiblat adalah arah, bukan tempat yang
harus didatangi. Al-Mishbah mencatat pandangan sufi: yang dimaksud "wajah"
bukan hanya wajah lahir, melainkan hati yang menghadap Allah (D-325). Ahlul
Kitab — Yahudi dan Nasrani — mengetahui kebenaran ini dari kitab mereka, tetapi
menyembunyikannya. Penutup: Allah tidak lengah terhadap perbuatan mereka.

**Tahlili** — Allah melihat Nabi sering menengadah ke langit; maka Allah
palingkan beliau ke kiblat yang beliau sukai. Hadapkanlah wajah ke arah
Masjidilharam; di mana pun berada, hadapkanlah wajah ke arah itu. Orang-orang
yang diberi kitab (Yahudi dan Nasrani) benar-benar mengetahui bahwa pemindahan
kiblat itu kebenaran dari Tuhan mereka. Allah tidak lengah terhadap apa yang
mereka kerjakan.

**Ringkas** — Allah melihat Nabi menengadah ke langit; maka Allah palingkan
beliau ke kiblat yang beliau sukai. Hadapkanlah wajah ke arah Masjidilharam; di
mana pun berada, hadapkanlah wajah ke arah itu. Orang-orang yang diberi kitab
mengetahui kebenaran pemindahan kiblat. Allah tidak lengah terhadap perbuatan
mereka. Ringkas menyisipkan "Baitulmakdis sudah tidak lagi menjadi kiblat salat
yang sah" — frasa yang tidak ada di tahlili (D-324).

**Perbandingan** — Ketiganya sepakat: Nabi menengadah menunggu wahyu; Ka'bah
adalah kiblat yang beliau sukai; perintah berlaku di mana pun; Ahlul Kitab
mengetahui kebenaran ini tetapi menyembunyikannya. **Pluralitas (D-325):** makna
*qad* (penegasan vs waktu lampau) dan pandangan sufi soal "wajah" vs "hati"
(hanya Al-Mishbah).

### §5.4 — QS 2:145

**Hamka (hlm. 337–338)** — Sekalipun didatangkan segala ayat (keterangan) kepada
Ahlul Kitab, mereka tidak akan mengikuti kiblat kaum muslim — karena yang mereka
ikuti adalah hawa nafsu, bukan kebenaran. Nabi pun tidak akan mengikuti kiblat
mereka, dan sebagian mereka tidak akan mengikuti kiblat sebagian yang lain —
Yahudi tidak mengikuti kiblat Nasrani dan sebaliknya. Peringatan keras: jika Nabi
mengikuti keinginan mereka setelah ilmu datang kepadanya, niscaya beliau termasuk
orang-orang zalim — peringatan ini ditujukan kepada umat, bukan kepada Nabi yang
ma'shum. Hamka mencatat: Ahlul Kitab masing-masing bersikeras pada kiblatnya
sendiri.

**Al-Mishbah (hlm. 351–353)** — Ayat ini menegaskan keteguhan: bukti sebanyak
apa pun tidak akan mengubah pendirian Ahlul Kitab yang telah terikat hawa nafsu.
Nabi tidak akan mengikuti kiblat mereka, dan mereka pun tidak saling mengikuti
kiblat satu sama lain — masing-masing bertahan pada arahnya (ringkas menyisipkan
"Nasrani bertahan ke arah terbitnya matahari" — sumber belum terverifikasi,
D-324). Peringatan "*wa-la'ini t-tabaʿta ahwā'ahum*" adalah peringatan kepada
umat melalui Nabi: siapa pun yang mengikuti hawa nafsu setelah ilmu datang,
termasuk orang-orang zalim.

**Tahlili** — Uraian paling ringkas di rentang ini (empat kalimat saja, D-327):
jika didatangkan ayat-ayat kepada orang-orang yang diberi kitab, mereka tidak
akan mengikuti kiblat Nabi; Nabi tidak akan mengikuti kiblat mereka; sebagian
mereka tidak akan mengikuti kiblat sebagian yang lain; jika mengikuti keinginan
mereka setelah ilmu datang, niscaya termasuk orang-orang zalim.

**Ringkas** — Sama dengan tahlili, dengan sisipan "Nasrani bertahan ke arah
terbitnya matahari" (sumber belum terverifikasi — D-324) dan penekanan bahwa
kiblat masing-masing dipertahankan karena hawa nafsu, bukan kebenaran.

**Perbandingan** — Ketiganya sepakat: Ahlul Kitab tidak akan mengikuti kiblat
kaum muslim; Nabi tidak akan mengikuti kiblat mereka; mereka tidak saling
mengikuti; peringatan mengikuti hawa nafsu ditujukan kepada umat melalui Nabi.
**Pluralitas (D-325):** sikap Ahlul Kitab — Hamka menekankan hawa nafsu sebagai
penyebab; Al-Mishbah menekankan keteguhan pendirian yang telah terikat;
ringkas menambahkan detail arah terbit matahari untuk Nasrani (sumber belum
terverifikasi).

### §5.5 — QS 2:146

**Hamka (hlm. 338–339)** — Orang-orang yang diberi kitab mengenal Nabi Muhammad
seperti mengenal anak-anak mereka sendiri — sifat-sifatnya tertulis gamblang
dalam Taurat dan Injil — tetapi sekelompok dari mereka menyembunyikan kebenaran
itu, sedangkan mereka mengetahuinya. Hamka mencatat: penyembunyian ini dilakukan
"hanya untuk kepentingan duniawi" (frasa yang juga muncul di ringkas, D-324) dan
karena takut kehilangan kedudukan. Ia mengutip kisah Abdullah bin Salam yang
mengakui kebenaran Nabi. Hamka menutup dengan catatan sejarah: Mongol
menghancurkan Baghdad tahun "1286" (sebagaimana terbaca pada pemindaian; historis
1258 — D-329).

**Al-Mishbah (hlm. 353–354)** — Ahlul Kitab mengenal Nabi seperti mengenal
anak-anak mereka — pengenalan yang pasti dan tidak diragukan, karena sifat-sifat
Nabi disebut dalam kitab mereka. Namun sekelompok dari mereka menyembunyikan
kebenaran itu padahal mereka mengetahuinya — penyembunyian yang disengaja,
bukan karena tidak tahu. Al-Mishbah menekankan: pengenalan itu begitu jelas
sehingga penyembunyian mereka adalah kezaliman yang nyata.

**Tahlili** — Orang-orang yang diberi kitab (Yahudi dan Nasrani) mengenal Nabi
Muhammad seperti mengenal anak-anak mereka sendiri. Sesungguhnya sekelompok
dari mereka menyembunyikan kebenaran, sedangkan mereka mengetahuinya.

**Ringkas** — Sama dengan tahlili, dengan sisipan "hanya untuk kepentingan
duniawi" dan "dibenci Allah" (D-324).

**Perbandingan** — Ketiganya sepakat: Ahlul Kitab mengenal Nabi dengan pasti
dari kitab mereka; penyembunyian dilakukan dengan sadar, bukan karena tidak
tahu. **Pluralitas (D-325):** motif penyembunyian — Hamka: kepentingan duniawi
dan takut kehilangan kedudukan; Al-Mishbah: kezaliman yang disengaja; ringkas:
kepentingan duniawi + "dibenci Allah".

### §5.6 — Pola ringkas (status Kemenag ringkas per ayat)

| Ayat | Kategori | Bukti (frasa kunci) |
|---|---|---|
| 2:142 | TURUNAN DEKAT (SEBAGIAN) | "16 sampai 17 bulan" + "Rajab tahun ke-2 Hijriah" (pinjaman tahlili yang jelas) — tetapi ringkas 2:142 juga menyisipkan materi yang tidak ada di tahlili ("orang-orang bodoh (Yahudi dan munafik)") |
| 2:143 | TURUNAN DEKAT (SEBAGIAN) | "umat terbaik" + kontras "ajaran yang baku" vs "kebijakan Allah" + pembuka Ibrahim (hanya di ringkas) — tetapi rangka dan susunan mengikuti Al-Mishbah |
| 2:144 | TURUNAN DEKAT (SEBAGIAN) | "Baitulmakdis sudah tidak lagi menjadi kiblat salat yang sah" (hanya di ringkas) — tetapi rangka mengikuti Al-Mishbah |
| 2:145 | TURUNAN DEKAT (SEBAGIAN) | "Nasrani bertahan ke arah terbitnya matahari" (sumber belum terverifikasi) — tetapi rangka mengikuti Al-Mishbah |
| 2:146 | TURUNAN DEKAT (SEBAGIAN) | "hanya untuk kepentingan duniawi" + "dibenci Allah" (hanya di ringkas) — tetapi rangka mengikuti Al-Mishbah |

**Pola ringkas BERLANJUT PENUH: 5/5 TURUNAN DEKAT (SEBAGIAN) (D-323)** — rentang
ketiga berturut-turut yang seluruh ayatnya dekat (setelah 5/5 di 2:131–135 dan 6/6
di 2:136–141). Pola panjang: turunan Al-Mishbah pada 2:81–105, PUTUS pada 2:106–110,
kembali sebagian pada 2:121–130, kembali penuh pada 2:131–141, berlanjut penuh
pada 2:142–146. Status tetap **DRAF sampai konfirmasi cetakan *Tafsir Ringkas/Wajiz***.
Satu pinjaman tahlili jelas: ringkas 2:142 ("16 sampai 17 bulan"; "Rajab tahun
ke-2 Hijriah").

### §5.7 — Pluralitas (disajikan berlabel, tidak diputuskan)

1. **Siapa *as-sufahā'* (2:142)** — Hamka: Yahudi, Nasrani, munafik; Al-Mishbah:
   Yahudi dan munafik; tahlili/ringkas: Yahudi dan munafik.
2. **Apa *ummatan wasaṭan* (2:143)** — Hamka: jalan tengah tiga agama + Yunani–India;
   Al-Mishbah: moderat-teladan / pertengahan Tuhan–dunia / saksi masa datang;
   tahlili: adil-pilihan, saksi atas keingkaran kafir; ringkas: umat terbaik;
   catatan kaki no. 40: "umat pilihan, terbaik, adil, dan seimbang".
3. **Hikmah/ujian peralihan kiblat + sengketa nasikh-mansukh (2:142–143)** —
   Hamka mencatat dua pendapat (membatalkan vs melengkapi); Al-Mishbah dan
   tahlili menekankan ujian keimanan tanpa membahas sengketa nasikh-mansukh.
4. **Sikap Ahlul Kitab (2:145–146)** — Hamka: hawa nafsu dan kepentingan duniawi;
   Al-Mishbah: keteguhan pendirian yang disengaja; ringkas: detail arah terbit
   matahari (Nasrani) yang sumbernya belum terverifikasi.
5. **Makna *qad* 2:144 dan pandangan sufi (wajah vs hati)** — Al-Mishbah: *qad*
   sebagai penegasan; "wajah" mencakup hati yang menghadap Allah; Hamka dan
   tahlili tidak mencatat pandangan sufi ini.

### §5.8 — Asbabun nuzul (§9 tafsir; semua DRAF dari sumber sekunder — D-326)

Hanya tiga butir, semua DRAF — rujukan al-Wahidi/al-Suyuti belum dicek:

1. **Rajab 2 H (2:142):** perpindahan kiblat terjadi 16 atau 17 bulan sesudah
   hijrah, pada Rajab tahun ke-2 Hijriah (tahlili; ringkas menyisipkan angka yang
   sama).
2. **Pertanyaan tentang orang yang meninggal sebelum kiblat beralih (2:143):**
   sahabat bertanya tentang nasib salat orang yang meninggal sebelum perpindahan
   kiblat — Hamka via Ibnu Abbas + Jalalayn (sekunder); dijawab "*wa-mā kāna
   llāhu li-yuḍīʿa īmānakum*".
3. **Tempat turun Masjid Bani Salamah / Zu Kiblataini (2:144):** peristiwa
   perpindahan kiblat terjadi di Masjid Bani Salamah (Masjid Zu Kiblataini) —
   DRAF, sumber sekunder.

## §6 — Qiraat dan rasm

### §6.1 — Rasm Utsmani vs imla'i

Belum diputuskan satu standar (standar §6). Kolom Arab dossier ini memakai rasm
Tanzil Uthmani v1.1 apa adanya. Varian ortografi yang tercatat sesi ini (bukan
putusan): Bimas memakai U+0657 ARABIC INVERTED DAMMA (×2) dan U+06E4 madda kecil
(×7) yang tidak ada di Tanzil; dagger alif Bimas 19 vs Tanzil 15; Bimas tanpa
waslah U+0671 (0 vs 30 Tanzil); maddah U+0653 ×2 (vs 9 Tanzil); syaddah Bimas 54
vs Tanzil 50 (lihat §3.9.3). Tidak ada tatweel pada kedua sumber di rentang ini.

### §6.2 — Variasi qiraat yang mungkin perlu diperiksa pada rentang ini (DRAF, belum diperiksa)

Seluruh lapisan qiraat selain Hafs DRAF; tidak dibuat tabel varian (sesuai standar
§6 dan instruksi tugas). Tidak ada catatan qiraat khusus dari tim tafsir pada
rentang ini. Catatan metode (D-276, dibawa dari dossier 2:136–141): "Terjemahan –
Muhammad Quraish Shihab" (Tafsir Muntakhab) di surahquran.com BUKAN Tafsir
Al-Mishbah dan tidak dipakai sebagai saksi Al-Mishbah.

### §6.3 — Catatan waqf (dari §3.9.2)

Waqf berbeda 5/5 ayat antara Tanzil dan Bimas (D-299); sama 0/5 — memutus rentetan
5/6 berbeda pada rentang lalu (2:140 sama). Bimas memakai ۙ ×1 (2:145) dan ۘ ×1
(akhir 2:145); ۘ Bimas BUKAN pertama dalam seri (koreksi: juga di 2:8 dan 2:26).
Kolom waqf prototipe harus per sumber; jangan samakan.

## §7 — Daftar DRAF gabungan

Penomoran D-290 s.d. D-332 (43 butir) — rekonsiliasi koordinator atas nomor lokal
keempat tim (T-290 s.d. T-325, A-290 s.d. A-303, F-290 s.d. F-310, V-290 s.d.
V-313). Status: **DRAF 22 · DIPUTUSKAN 5 · TERVALIDASI 8 · TERBACA 1 · Catatan 6 ·
Pluralitas 1**. Butir TERVALIDASI dicantumkan bila merupakan temuan yang perlu
dicatat dalam daftar ini; fakta verifikasi lainnya ada di §9.1.

| No. | Butir | Status |
|---|---|---|
| D-290 | Atribusi terjemahan Indonesia "Edisi Penyempurnaan 2019" — label edisi tidak tampak eksplisit pada laman Bimas (0 kemunculan "2019"/"Penyempurnaan"/"LPMQ"); atribusi tetap DRAF. | DRAF |
| D-291 | Catatan kaki Kemenag 2019 no. 40 (2:143), no. 41 (2:144), no. 42 (2:146) — nomor DAN isi TERBACA dari payload Bimas langsung (daftar `footnotes`, 79 entri no. 4–82). Isi tetap DRAF sampai validasi manusia/cetakan. | TERBACA |
| D-292 | Halaman mushaf (hlm. 22 = 2:142–145; hlm. 23 dibuka 2:146), rukuk 18 = 2:142–147, rub' 9 dibuka 2:142 — DRAF sampai cek cetakan Mushaf. | DRAF |
| D-293 | Ejaan "Saheeh" dan edisi Saheeh International DRAF; penanda catatan kaki Quran.com atas Saheeh (2:142 ×2, 2:143 ×1, 2:144 ×1, 2:146 ×1) dan atas R33 (2:143 ×1, 2:146 ×1) bukan catatan kaki Kemenag. | DRAF |
| D-294 | QAC wordbyword 2:145/2:146 halaman bersama byte-identik (49.309 byte); hitungan 2:146 diverifikasi via tautan + `wordmorphology.jsp` + Quran.com. Catatan metode. | DRAF |
| D-295 | Bayna.co 404 pada kelima ayat (QAC = Quran.com selisih 0); bukan saksi ketiga. | DRAF |
| D-296 | Quran.com `text_uthmani`: 2:142 IDENTIK (kelima dalam seri); 2:143–146 masing-masing +2 tatweel sebelum dagger alif (total 8). | TERVALIDASI |
| D-297 | AlQuranCloud `quran-uthmani` eksplisit vs Tanzil: 0/5 identik — pertama kalinya tidak ada ayat AQC yang identik (13 sisipan U+06E2 ×5 / U+06ED ×8 sesudah tanwin); waqf AQC sama persis dengan Tanzil 5/5. | TERVALIDASI |
| D-298 | Peringatan D-138 terverifikasi ulang secara konklusif, ketiga kalinya: endpoint tanpa edisi mengembalikan `quran-uthmani-quran-academy`; host `api.alqurancloud.com` gagal total (HTTP 000), `api.alquran.cloud` berhasil (HTTP 200). | DIPUTUSKAN |
| D-299 | Waqf berbeda 5/5 ayat; Bimas ۘ di akhir 2:145 BUKAN pertama dalam seri (koreksi atas T-299: Bimas ۘ juga di 2:8 dan 2:26; 2:145 pertama sejak 2:26 / pertama di Juz 2); Bimas 2:144 menukar dua waqf pertama (ۖ↔ۚ). | DIPUTUSKAN |
| D-300 | Tanzil ۙ di 2:145 adalah yang ketiga di Surah 2 (sesudah 2:25, 2:120) — hitungan programatis atas berkas Tanzil. | TERVALIDASI |
| D-301 | Koreksi ordinal ۙ Bimas pada dossier 2:131–135 ("pertama kalinya") dan 2:136–141 ("ketiga kalinya"): bertentangan dengan catatan seri (ۙ Bimas tercatat 2:101, 2:113, 2:116, 2:119, 2:120; hitungan programatis atas laman Bimas). Konvensi yang ditetapkan koordinator: hitung SEMUA kemunculan ۙ pada teks display Bimas. Berkas lama tidak diubah. | DIPUTUSKAN |
| D-302 | Perbedaan encoding Bimas vs Tanzil (U+0657 ×2, U+06E4 ×7, dagger alif 19 vs 15, waslah 0 vs 30, maddah 2 vs 9, syaddah 54 vs 50) — perbedaan encoding antar-sumber, bukan perbedaan teks. | DRAF |
| D-303 | Latin Bimas 2:144 *taqallubaka* — suku *ka* tambahan tanpa padanan pada Arab تَقَلُّبَ; perlu cek cetakan 2019. | DRAF |
| D-304 | Anomali Bimas: spasi ganda Latin 2:143 (`ja‘alnākum  ummataw`); spasi ganda + "ۗوَمَا" menempel Arab 2:143; "مَاجَاۤءَكَ" menyatu Arab 2:145; inkonsistensi spasi *la'in* 2:145; waqf menempel tanpa spasi (2:142, 2:143, 2:144, 2:145). Kemungkinan artefak sumber data Bimas. | DRAF |
| D-305 | Sisipan 2019 2:142 "(berdasarkan kesiapannya untuk menerima petunjuk)" — hanya di 2019; litequran memuatnya, surahquran.com tidak; perlu cek cetakan. | DRAF |
| D-306 | Diagnostik redaksi utama 2:143–146: "umat yang adil dan pilihan" (pra) vs "umat pertengahan" (2019/R33); "kamu sekalian" (2019 jamak) vs "engkau" (R33 mufrad); "-- kalau begitu --" hanya pra; "telah Kami anugerahi" hanya 2019; "(Baitulmaqdis)" hanya 2019; "membelot" (pra) vs "berbalik ke belakang". | DRAF |
| D-307 | Paralelisme programatis: 2:142↔2:115; 2:143↔22:78, 22:65; 2:144↔2:149/2:150 + 6:132 (*yaʿmalūn* vs *taʿmalūn*); 2:145↔2:120, 13:37; 2:146↔6:20; penutup 2:144 *yaʿmalūn* hanya di 2:144. | TERVALIDASI |
| D-308 | ۞ awal 2:142 bukan token — penanda rubʿ, bukan kata; kata pertama QAC dan Quran.com adalah *sayqūlu*. | Catatan |
| D-309 | Tatweel 0 di seluruh rentang; deret tatweel …/4/5/4/3/0; total tatweel 2:1–141 = 39. | Catatan |
| D-310 | Cakupan morfologi: 146/146 halaman `wordmorphology.jsp` berisi (curl langsung, jeda ±0,7 detik, tanpa 429); tim anotasi membuka 96 halaman (95 berakar + 1 tanpa kalimat akar) dan mengklasifikasi 50 fungsi dari label POS — konsisten, bukan selisih. | TERVALIDASI |
| D-311 | Tiga akar DRAF warisan, 9 lokus: a-l-h *Allāh* 5×, n-w-s *an-nās* 3×, ṣ-r-ṭ *ṣirāṭ* 1×; tingkat token berkonten 86 TERVALIDASI + 9 DRAF. | DRAF |
| D-312 | ṣ-r-ṭ DRAF lema-spesifik; pertama di Al-Baqarah; BUKAN akar baru (Fatihah 1:6). Keputusan koordinator (§9.2): DRAF mencakup bentuk nakirah *ṣirāṭin* (lema yang sama); pertanyaan lema-spesifik tetap terbuka untuk manusia. | DIPUTUSKAN |
| D-313 | Lima akar baru di Al-Baqarah, semua TERVALIDASI: w-s-ṭ, sh-ṭ-r, r-ʾ-f, ḍ-y-ʿ, ʿ-q-b. Akar Baqarah kini 258 (249 TERVALIDASI, 9 DRAF). | TERVALIDASI |
| D-314 | Bukan akar baru: s-f-h (sudah 2:13, 2:130), ḥ-r-m (2:85), b-ʿ-ḍ (2:26, 2:36, 2:73), r-ḍ-w (2:105) — dan b-ʿ-d (sudah 2:51–55 dst.) serta b-n-y (sudah 2:46–50 dst.) juga bukan akar baru. | DIPUTUSKAN |
| D-315 | Ẓarf saksi 20–21: *shaṭra* (2:144:12, LOC, sh-ṭ-r) dan *shaṭrahu* (2:144:20, LOC, sh-ṭ-r), keduanya berakar → berkonten, TERVALIDASI. | TERVALIDASI |
| D-316 | *wa-ḥaythu* (2:144:15) tanpa akar → fungsi (QAC `REM+COND`, bukan `LOC`/`T`); *baʿdi* (2:145:24) label `N`, berakar → berkonten. | TERVALIDASI |
| D-317 | ṣ-l-w tidak muncul pada rentang ini; D-93/D-109 (keputusan manusia soal ṣ-l-w) tetap terbuka. | DRAF |
| D-318 | Tidak ada lema *ilāh* pada rentang ini; D-209 tidak tersentuh. | Catatan |
| D-319 | Tidak ada nama diri pada rentang ini — pertama kalinya satu rentang penuh tanpa nama diri (0 dari 146 token). | Catatan |
| D-320 | Konvensi lema 54 (ʿ-l-m 2, t-b-ʿ 2, q-l-b 2); bila 1 lema per akar → 51; bila *tābiʿ* dan *mustaqīm* dipisah → 56. D-288 tetap terbuka; butir untuk manusia. | DRAF |
| D-321 | Nomor halaman Hamka (hlm. 330–339, "Dari Hal Kiblat I–II") DRAF. | DRAF |
| D-322 | Nomor halaman cetak Al-Mishbah DRAF; rumus PDF − 15 terverifikasi satu titik (PDF hlm. 361 = cetak hlm. 346). | DRAF |
| D-323 | Pola ringkas BERLANJUT PENUH 5/5 TURUNAN DEKAT (SEBAGIAN) — rentang ketiga berturut-turut; tetap DRAF sampai konfirmasi cetakan *Tafsir Ringkas/Wajiz*. | DRAF |
| D-324 | Ringkas-only / pinjaman tahlili: 2:142 "16 sampai 17 bulan" + "Rajab tahun ke-2 Hijriah" (tahlili); 2:143 "umat terbaik", kontras ajaran baku vs kebijakan Allah, pembuka Ibrahim; 2:144 "Baitulmakdis sudah tidak lagi menjadi kiblat salat yang sah"; 2:145 "Nasrani bertahan ke arah terbitnya matahari" (sumber belum terverifikasi); 2:146 "hanya untuk kepentingan duniawi", "dibenci Allah". | DRAF |
| D-325 | Pluralitas utama (disajikan berlabel, tidak diputuskan): *as-sufahā'* (2:142); *ummatan wasaṭan* (2:143); hikmah/ujian + nasikh-mansukh (2:142–143); sikap Ahlul Kitab (2:145–146); makna *qad* 2:144 + wajah vs hati (sufi). | Pluralitas |
| D-326 | Asbabun nuzul DRAF (sumber sekunder; al-Wahidi/al-Suyuti belum dicek): Rajab 2 H (2:142); pertanyaan orang meninggal sebelum kiblat beralih (2:143); Masjid Bani Salamah / Zu Kiblataini (2:144). | DRAF |
| D-327 | Tahlili 2:145 paling ringkas di rentang ini (empat kalimat). | Catatan |
| D-328 | PERINGATAN untuk tim 2:147–151: kepala "AYAT 147" pada ekstraksi Al-Mishbah mengutip terjemahan 2:148 dan sebaliknya; periksa langsung PDF/cetakan. | DRAF |
| D-329 | Hamka "1286" vs 1258 historis (hlm. 339, sebagaimana terbaca pada pemindaian) — kemungkinan salah baca OCR atau kekeliruan penulis; verifikasi ke cetakan. | DRAF |
| D-330 | Tahlili: muslimkita.id belum dicek sesi ini; Jalalayn 5/5 via surahquran.com tetap sekunder. | DRAF |
| D-331 | Tidak ada uraian kosong — rentang ke-13 berturut-turut sepenuhnya seimbang (Hamka, Al-Mishbah, tahlili, ringkas lengkap 5/5). | Catatan |
| D-332 | Lintas-dossier: D-48 tetap KONFLIK; D-43, D-46, sengketa 7 vs 40 hari (2:80), ṣ-l-w, n-w-r tetap terbuka; tidak ada yang tertutup sesi ini. | DRAF |

## §8 — Berkas kerja

| Berkas | Isi | Baris |
|---|---|---|
| `dossier-teks-terjemahan-qs-2-142-146.md` | Teks Arab (ekstraksi programatis Tanzil), transliterasi, terjemahan 2019, Saheeh, catatan kaki, perbandingan redaksi, halaman/waqf/codepoint, paralelisme, rukuk/rub' | 356 |
| `anotasi-al-baqarah-2-142-146.md` | Anotasi kata per lokus (146), daftar akar, ẓarf, catatan morfologi | 707 |
| `tafsir-al-baqarah-2-142-146.md` | Perbandingan tafsir per ayat (Hamka, Al-Mishbah, tahlili, ringkas), pola ringkas, pluralitas, asbabun nuzul | 1.340 |
| `validasi-al-baqarah-2-142-146.md` | Validasi independen: teks Arab, token, akar, ẓarf, rukuk, catatan kaki, waqf, D-138, paralelisme, lintas-dossier | 862 |

Semua berkas di folder yang sama (`workspace/goals/qur-an-corpus-lab/hidden_files/`).
Dossier ini adalah berkas utama; berkas kerja adalah bukti kerja tim.

## §9 — Putusan koordinator

### §9.1 — Rekonsiliasi antar-tim (semua tim sepakat; tidak ada konflik angka)

| Butir | Teks | Anotasi | Tafsir | Validasi | Keputusan |
|---|---|---|---|---|---|
| Token | 146 | 146 | — | 146 | **146 TERVALIDASI** |
| Kumulatif | 2.639 | 2.639 | — | 2.639 | **2.639 TERVALIDASI** |
| Akar | — | 51 (48 T, 3 D) | — | 51 (48 T, 3 D) | **51 TERVALIDASI** |
| Lema | — | 54 (konvensi A-303) | — | 54 (konvensi V-312) | **54, konvensi D-320** |
| Token berkonten | — | 95 (86 T + 9 D) | — | 95 (86 T + 9 D) | **95 TERVALIDASI** |
| Akar baru | — | 5 (w-s-ṭ, sh-ṭ-r, r-ʾ-f, ḍ-y-ʿ, ʿ-q-b) | — | 5, sama | **5 TERVALIDASI** |
| ṣ-r-ṭ | — | DRAF, pertama di Baqarah | — | Bukan akar baru | **D-312** |
| Ẓarf | — | saksi 20–21 | — | saksi 20–21 | **TERVALIDASI** |
| Rukuk 18 | 2:142–147 | — | — | 2:142–147 | **TERVALIDASI** |
| Halaman | 22 = 2:142–145; 23 dibuka 2:146 | — | — | sama | **TERVALIDASI (dua saksi); DRAF sampai cetak** |
| Catatan kaki | 40/41/42 di payload | — | 40/41/42 di litequran | 40/41/42 di payload | **TERBACA (D-291)** |
| Waqf | 5/5 berbeda | — | — | 5/5 berbeda | **TERVALIDASI** |
| D-138 | terverifikasi ulang | — | — | terverifikasi ulang | **DIPUTUSKAN (D-298)** |
| Pola ringkas | — | — | 5/5 dekat | — | **DRAF (D-323)** |
| Tafsir seimbang | — | — | 5/5 lengkap | — | **Catatan (D-331)** |
| Syaddah | 50, 0 tertukar | 50 | — | 50 | **TERVALIDASI** |
| Tatweel | 0 | 0 | — | 0 | **TERVALIDASI** |

**Dua angka yang tampak berbeda tetapi konsisten (bukan selisih):**
1. **Cakupan halaman morfologi:** tim anotasi membuka **96 halaman** (95 berisi
   kalimat akar + 1 tanpa kalimat akar, 2:144:15 *wa-ḥaythu*); tim validasi membuka
   **146/146 halaman** `wordmorphology.jsp` (95 berakar + 51 tanpa akar). Keduanya
   konsisten: 95 berkonten + 1 tanpa akar + 50 fungsi label-POS = 146. Tidak ada
   lokus yang gagal.
2. **Konvensi lema 54:** tim anotasi dan tim validasi sama-sama menghitung 54,
   tetapi dengan rincian pemisahan yang sedikit berbeda (anotasi: t-b-ʿ 2 lema =
   *tabiʿa*/*ittabaʿa*; validasi: t-b-ʿ 2 lema = *ittabaʿa*/*tābiʿ*). Total sama
   (54); rincian mengikuti konvensi yang dinyatakan di §4 (D-320); D-288 tetap
   terbuka untuk keputusan manusia soal standar lema Juz 2.

**Teks Arab diverifikasi koordinator secara independen:** koordinator membaca
berkas Tanzil v1.1 dengan Python, mengekstrak 5 ayat 2:142–146, dan membandingkannya
byte-per-byte dengan teks di berkas tim teks — **5/5 exact**; SHA-256 berkas identik
dengan nilai kunci; 50 syaddah, 0 tertukar; tatweel 0. Kolom Arab §3 di dossier ini
diambil dari berkas tim teks (yang sudah terverifikasi).

### §9.2 — Putusan koordinator atas butir terbuka dari tim

1. **Ṣ-r-ṭ DRAF lema-spesifik (A-292 → D-312, DIPUTUSKAN sebagai tafsir koordinator).**
   Tim anotasi memakai tafsir luas (DRAF mencakup nakirah *ṣirāṭin* 2:142:20) sebagai
   pilihan aman dan bertanya apakah DRAF lema *ṣirāṭ* mencakup bentuk nakirah atau
   hanya bentuk maʿrifah *aṣ-ṣirāṭ* (sejajar preseden lema-spesifik q-b-l dan s-m-w).
   **Putusan:** DRAF mencakup lema *ṣirāṭ* dalam kedua bentuk (maʿrifah dan nakirah),
   karena yang berstatus DRAF adalah lema itu sendiri — bentuk maʿrifah *aṣ-ṣirāṭ*
   hanyalah bentuk sitasi lema, dan bentuk nakirah *ṣirāṭin* adalah lema yang sama.
   Preseden q-b-l berbeda kasusnya: di sana DRAF melekat pada lema *qablika*
   (bentuk spesifik), bukan pada lema *qiblah*. Pertanyaan lema-spesifik secara umum
   tetap terbuka untuk manusia (D-288, D-320); putusan ini dapat diubah oleh manusia.
2. **Koreksi ordinal ۙ Bimas (V-308 → D-301, DIPUTUSKAN sebagai koreksi).** Klaim
   dossier 2:131–135 ("Bimas memakai ۙ ×2 — pertama kalinya pada seri ini") dan
   dossier 2:136–141 ("ketiga kalinya" untuk 2:139) bertentangan dengan catatan seri
   sendiri (ۙ Bimas tercatat 2:101, 2:113, 2:116, 2:119, 2:120; hitungan programatis
   atas laman Bimas mengonfirmasi ۙ pada 2:2, 2:3, 2:5, 2:10, 2:11, 2:14, 2:18,
   2:20, 2:21, 2:25, 2:26, 2:33, 2:45, 2:70, 2:89, 2:101, 2:113, 2:116, 2:119,
   2:120, 2:131, 2:133, 2:139, 2:145). **Putusan:** konvensi hitungan yang
   ditetapkan adalah **semua kemunculan** ۙ pada teks display Bimas (per ayat, sesuai
   hitungan programatis); klaim ordinal pada kedua dossier lama dicatat sebagai
   keliru di dossier ini dan **berkas lama tidak diubah** (koreksi dicatat di sini,
   bukan dengan mengedit dossier lama). Untuk rentang ini: Bimas ۙ ×1 (2:145), tanpa
   klaim ordinal. **Catatan:** hitungan Tanzil ۙ di 2:145 sebagai "ketiga di Surah 2"
   (D-300) memakai hitungan programatis atas berkas Tanzil dan berdiri sendiri —
   itu hitungan sumber yang berbeda.
3. **ۘ Bimas di 2:145 BUKAN pertama di seri (V-302 → D-299, DIPUTUSKAN sebagai
   koreksi).** Klaim tim teks (T-299) "pertama dalam seri" salah; Bimas memakai ۘ
   juga di 2:8 dan 2:26. **Putusan:** 2:145 adalah yang pertama sejak 2:26 / pertama
   di Juz 2. Tanzil ۘ di Surah 2: 2:26, 2:118, 2:212, 2:253 (tim validasi).
4. **D-138 terverifikasi ulang (V-303/T-297 → D-298, DIPUTUSKAN).** Ketiga kalinya
   secara konklusif: endpoint tanpa edisi mengembalikan `quran-uthmani-quran-academy`;
   host `api.alqurancloud.com` gagal total sesi ini, `api.alquran.cloud` berhasil.
   **Putusan:** peringatan D-138 tetap berdiri sebagai aturan kerja yang mengikat;
   tim berikutnya memakai host `.cloud` bila `.com` gagal dan selalu edisi eksplisit.
5. **Konvensi lema 54 (A-303/V-312 → D-320, DRAF).** Putusan koordinator: lema
   dihitung 54 dengan konvensi yang dinyatakan di §4 (nomina vs fiʿil dipisah;
   bentuk fiʿil turunan berbeda dihitung lema terpisah; ism fāʿil digabung ke
   dasarnya). Rincian pemisahan mengikuti validasi (V-312): ʿ-l-m 2 (ʿalima/ʿilm),
   t-b-ʿ 2 (ittabaʿa/tābiʿ), q-l-b 2 (inqalaba/taqallub). Alternatif 56 (bila
   *tābiʿ* dan *mustaqīm* dipisah) dicatat; D-288 tetap terbuka untuk manusia.

### §9.3 — Butir lintas-dossier

| Butir | Status sesi ini |
|---|---|
| D-48 (revisi ẓarf 2:61–65) | **Tetap KONFLIK** — saksi ẓarf 20–21 mendukung sisi revisi tetapi tidak menutupnya; menunggu keputusan manusia. |
| D-43 (ʾ-w-l untuk *āl*) | Tetap terbuka — tidak tersentuh sesi ini. |
| D-46 (catatan kaki no. 12 pada 2:29) | Tetap terbuka — revisi dossier 2:26–30 masih tertunda. |
| Sengketa 7 vs 40 hari (2:80) | Tetap terbuka. |
| ṣ-l-w (D-93/D-109) | Tetap terbuka — ṣ-l-w tidak muncul pada rentang ini (D-317). |
| n-w-r (lema-spesifik) | Tetap terbuka. |
| D-71 (q-b-l TERVALIDASI) | **Diterapkan sesi ini** (V-298) — q-b-l 6× TERVALIDASI; DRAF hanya untuk lema *qablika*. |
| D-209 (a-l-h lema-spesifik) | Tidak tersentuh sesi ini (D-318). |
| D-195/D-285 (U+06D4) | Tetap berdiri — U+06D4 hanya di 2:141 dan 2:252. |
| D-138 | **Diverifikasi ulang secara konklusif, ketiga kalinya** (D-298). |

**Tidak ada butir lintas-dossier yang tertutup sesi ini.**

### §9.4 — Catatan untuk dossier berikutnya (QS 2:147–151)

- Rukuk 18 berakhir di 2:147 (Bimas 'ain kecil berikutnya di 2:147, lalu 2:152).
- Halaman 23 = 2:146–153 (Quran.com `by_page/23`).
- Catatan kaki Kemenag berikutnya setelah no. 42 (2:146) belum dicek.
- Hamka "Dari Hal Kiblat III" mulai hlm. 340; Al-Mishbah Kelompok IX berlanjut
  2:142–158 (hlm. cetak 344–...).
- **PERINGATAN (D-328):** kepala "AYAT 147" pada ekstraksi Al-Mishbah mengutip
  terjemahan 2:148 dan "AYAT 148" mengutip terjemahan 2:147 — periksa langsung
  pada PDF/cetakan, jangan mengandalkan ekstraksi ini.
- D-46 (revisi dossier 2:26–30) dan D-48 (KONFLIK) masih menunggu keputusan manusia.
- QAC: coba curl langsung dengan jeda ±0,7 detik (lebih stabil daripada browser);
  waspadai halaman word-by-word bersama seperti 2:145/2:146.
