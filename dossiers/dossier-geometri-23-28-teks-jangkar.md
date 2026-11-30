# Dossier Teks Jangkar — Geometri Al-Qur'an: QS 23 (Al-Mu'minun) & QS 28 (Al-Qasas)

**Tujuan:** teks Arab + terjemahan untuk dua model cincin baru Prototipe Geometri Al-Qur'an
(slug `prototipe-geometri-al-qur-an`). Disusun 2026-11-30 oleh tim teks & terjemahan.
Bahasa kerja: Indonesia. Status mengikuti standar lab (`standar-korpus.md`):
**TERVALIDASI** atau **DRAF** — tidak ada yang dikarang.

## 1. Metode & sumber

**Teks Arab — Tanzil Uthmani v1.1.**
Berkas lab `goals/qur-an-corpus-lab/hidden_files/tanzil/quran-uthmani-txt2.txt`,
SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`, 6.236 ayat (QS 23 = 118 ayat, QS 28 = 88 ayat — lengkap, tidak ada yang hilang).
Seluruh teks Arab di bawah ini dibaca **secara programatik dari berkas itu**, bukan diketik dari
ingatan dan bukan disalin dari situs cermin. Tatweel (U+0640) **tidak** disalin dari Quran.com:
QS 23 mengandung 13 tatweel dan QS 28 mengandung 11 tatweel **di dalam berkas Tanzil itu sendiri**;
angka per ayat jangkar tercantum di kolom Tatweel (total pada ayat jangkar: QS 23 = 3,
QS 28 = 3).
Basmalah **bukan** ayat bernomor di kedua surah ini (sesuai standar lab; berbeda dengan
Al-Fatihah). Pada berkas Tanzil, basmalah menempel pada ayat 1 tiap surah; di sini basmalah
dilepas dari 23:1 dan 28:1 dan ditampilkan terpisah di bawah. Total kata ayat jangkar
(dihitung dari teks Tanzil setelah basmalah dilepas, pisah spasi): QS 23 = 343 kata
(41 ayat), QS 28 = 618 kata (35 ayat).

Basmalah (kedua surah, dari berkas Tanzil yang sama):
بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ — "Dengan nama Allah Yang Maha Pengasih, Maha Penyayang."

**Terjemahan Indonesia — Kemenag, Edisi Penyempurnaan 2019.**
Sumber utama: **Bimas Islam Kemenag RI** — `bimasislam.kemenag.go.id/al-quran/al-muminun`
dan `/al-quran/al-qasas` (dibaca langsung 2026-11-30, teks lengkap 118 + 88 ayat).
Saksi kedua: **Mahla Quran** — `mahlaquran.com/surah/al-muminun` dan `/surah/al-qasas`,
yang **berlabel eksplisit "teks Arab dan terjemah Kemenag 2019"** (sumber: *Qur'an Kemenag
in MS Word 3.0*, LPMQ). **Untuk semua 76 ayat jangkar, Bimas dan Mahla cocok
kata-per-kata** (termasuk tanda baca dan sisipan kurung). Karena itu terjemahan tiap ayat
jangkar berstatus **TERVALIDASI (digital, 2 saksi)**. Catatan: label "Edisi Penyempurnaan
2019" tidak eksplisit di laman Bimas (sesuai catatan standar lab); verifikasi akhir ke
PDF/cetakan resmi LPMQ 2019 tetap terbuka — lihat D-GEO-01.

**Peringatan dua redaksi (penting).** Ada **dua kubu cermin yang sama-sama berlabel
"Kemenag" tetapi berbeda redaksi** — pola yang sama seperti yang pernah terjadi pada
QS 12:101 dan 12:3/4/18/19. Kubu pertama (dipakai di sini): Bimas + Mahla + Aplikita +
Rumah Fiqih ("Kemenag RI 2019") — contoh 23:1 *"Sungguh, beruntunglah orang-orang mukmin."*
Kubu kedua: MyIslam / MuslimKita / Quran.com API (berlabel "Kemenag RI" tanpa tahun;
di Quran.com berkode `indonesian_sabiq`) — contoh 23:1 *"Sungguh beruntung orang-orang
yang beriman,"*. **Kubu kedua adalah redaksi lama, BUKAN Edisi Penyempurnaan 2019, dan
tidak boleh dipakai untuk prototipe.** Bukti per ayat ada di §4.

**Struktur cincin — status pemetaan.** Pemetaan A/B/C/D di bawah ini adalah **hipotesis
struktur (DRAF sebagai pemetaan)**, bukan teks. Teks tiap ayatnya TERVALIDASI; apakah
suatu ayat benar menjadi poros/pasangan, itu yang masih DRAF dan harus diputuskan
(pengguna/lab) — lihat D-GEO-02 s.d. D-GEO-05.

## 2. Skema cincin yang dipakai

### 2.1 QS 23 — cincin kecil 23:1-11 (QuranCodex, mengutip Farrin 2014)

> A-B-C-D-C'-B'-A' — A = 23:1 (mukmin beruntung) · B = 23:2 (khusyuk dalam salat) ·
> C = 23:3 (berpaling dari lagwu) · **D = 23:4 (zakat) — poros** · C' = 23:5-7 (menjaga
> kemaluan) · B' = 23:8 (amanat & janji) · A' = 23:9-11 (memelihara salat; pewaris Firdaus).
> Sumber: qurancodex.com/en/arac/halka-kompozisyon ("The Ring of the Successful
> Believers", atribusi: Raymond Farrin, *Structure and Qur'anic Interpretation*,
> White Cloud Press, 2014). **Sengketa poros:** pemetaan populer lain (mis. video
> "The Ring of the Believers" yang beredar di media sosial) menaruh **23:5-7
> (menjaga kemaluan) sebagai pusat**, bukan 23:4. Prototipe harus memilih satu dan
> memberi label DRAF pada alternatifnya — lihat D-GEO-02.

### 2.2 QS 23 — keseluruhan surah (Robinson 2000 / Neuwirth; CEIUK 2026)

- I. Pendahuluan 1-11 (daftar kebajikan I). IIA. Āyāt 12-22 (penciptaan, air, tumbuhan,
  ternak, kapal). IIB. Kisah para rasul 23-50 (Nuh 23-30; rasul tanpa nama 31-41;
  rasul berturut-turut 42-44; Musa-Harun 45-49; Ibn Maryam 50). IIC. Seruan & polemik
  51-77 (51-53 seruan & perpecahan; **54-56 biarkan mereka; 57-61 daftar kebajikan II**;
  62-63 kitab yang berbicara; 64-77 azab & pertanyaan polemik). III. Himne, ancaman,
  tauhid 78-118 (78-80 himne Pencipta; 81-83 penolakan kebangkitan; 84-89 tiga
  pertanyaan & jawaban; 90-92 tauhid; 93-118 doa, maut-barzakh, sangkakala, timbangan,
  pembalikan nasib 109-111, penutup 115-118).
- Sumber: Neal Robinson, "The Structure and Interpretation of Sūrat al-Mu'minūn",
  *Journal of Qur'anic Studies* 2 (2000), struktur Neuwirth yang dikutip di sana
  (I 1-11; IIA 12-22; IIB 23-50; IIC 54-77; III 78-...). CEIUK (2026, Sura Al-Mu'minun):
  "blok narasi pusat (12-108) dibingkai deklarasi pembuka (1-11) dan adegan penutup
  (109-118); **poros tematik di sekitar 54-63**".
- **Inklusio f-l-ḥ:** 23:1 *qad aflaḥa al-mu'minūn* ↔ 23:117 *innahū lā yufliḥu
  al-kāfirūn* (akar f-l-ḥ juga di 23:102 *al-mufliḥūn*). Benang ini terverifikasi dari
  teks Tanzil, bukan dari tafsir.

### 2.3 QS 28 — cincin kisah Musa 1-52 (Heavenly Order; lih. Farrin 2014)

- A Prolog 1-6 ↔ A' Epilog 43-52 (43-46 "engkau tidak hadir" — peralihan ke alamat
  kini; 51-52 firman tersampaikan & penerima kitab sebelumnya beriman).
- B Musa dilempar ke air & hidup 7-13 ↔ B' Fir'aun & bala tentaranya ditenggelamkan
  40 ("Musa selamat dari air, Fir'aun tenggelam di dalamnya").
- C Istri Fir'aun memohon kepada Fir'aun 9 ↔ C' Fir'aun memohon kepada Haman 38
  (bangun menara).
- D Saudari Musa diutus ke Fir'aun, diterima 11-12 ↔ D' Musa diutus ke Fir'aun,
  ditolak 36-37.
- E Musa dikembalikan kepada ibunya 13 ↔ E' Musa diterima mertua (Madyan) 25-28.
- F Musa menolong seorang laki-laki, dua kali, gagal 15, 18-19 ↔ F' Musa menolong
  dua perempuan, berhasil 23-24.
- Sumber: Heavenly Order, *Sūrat al-Qaṣaṣ* Part 1-5 (Substack, 2022) dan ringkasan
  video "Structural Tafseer of Quran" (2026) yang merujuk Heavenly Order. QuranCodex
  mencatat Farrin 2014 menganalisis QS 28, tetapi **tabel segmen Farrin untuk QS 28
  tidak berhasil dibaca langsung dari sumber yang dapat diakses sesi ini** — lihat
  D-GEO-03. Rentang ayat tiap pasangan A-F di atas adalah perkiraan tematik dari
  narasi; **batas ayat persis tiap pasangan belum terverifikasi** dari diagram
  Heavenly Order (diagram berupa gambar, tidak terbaca sebagai teks).
- Tahap narasi (QuranArchitecture, *Surah Al-Qaṣaṣ: Structure and Analysis*):
  1-6 prolog & janji; 7-13 janji lewat perawatan; 14-22 salah, tobat, lari;
  23-28 Madyan & perjanjian; 29-35 misi & saudara; 36-42 Fir'aun & tenggelam;
  43-50 kitab & alamat kini; 51-61 pengakuan & hidayah; 62-75 pertanyaan tentang
  sekutu; 76-82 Qarun; 83-84 negeri akhirat; 85-88 janji kembali & penutup.

### 2.4 QS 28 — Bagian B (51/52-88): sub-cincin N-Y (Heavenly Order Part 5)

- [N]/[N'] 52-55 ↔ 57: "Kami telah beriman" & dua pahala ↔ "jika kami ikut petunjuk
  bersamamu, kami akan diusir" & dua karunia (ḥaram aman + buah-buahan).
- [O]/[O'] orang jahil yang menolak ↔ hidayah hanya dari Allah.
- **[P] PUSAT: 28:56** — *"innaka lā tahdī man aḥbabta"* ("engkau tidak memberi
  petunjuk kepada orang yang engkau kasihi") — dirujuk Heavenly Order kepada Abu Ṭālib.
- [Q]/[Q'] negeri zalim dibinasakan ↔ Allah tidak membinasakan kecuali penduduknya zalim
  (58-59). [R]/[R'] rumah tak berpenghuni ↔ tidak dibinasakan sebelum rasul diutus.
  [S] 58b/…: Allah yang mewarisi. [T]/[T'] 60-61: *matā' al-ḥayāh al-dunyā* ↔
  dihadirkan untuk hukuman. [U]/[U'] 60-61: apa yang di sisi Allah lebih baik & kekal ↔
  janji baik yang akan diperoleh. [V]/[V'] 62, 74 ↔ 68-70: seruan sekutu ↔ Allah yang
  menciptakan sekutu-sekutu itu. [W]/[W'] 64-66 ↔ 67: tobat di hari kiamat (terlambat) ↔
  tobat semasa hidup. [X]/[X'] 64 ↔ 65-66: sekutu tak menjawab ↔ mereka pun tak menjawab.
- **[Y] pusat sub-cincin 62-75 — DRAF:** menurut Part 5, Y merangkum bagian sekitarnya
  ("hukuman itu sebenarnya bisa dihindari seandainya mereka mengikuti petunjuk").
  Ayat yang diajukan di sini sebagai kandidat adalah **28:67** (tobat, iman, amal saleh →
  *mufliḥīn*), tetapi nomor ayat Y **belum terverifikasi** dari diagram — lihat D-GEO-04.

### 2.5 Benang inklusio QS 28 — akar r-d-d (ر-د-د, "kembali")

- 28:7 *innā rādduhu ilayki* (janji: "Kami pasti mengembalikannya kepadamu") →
  28:13 *fa-radadnāhu ilā ummihī* (janji terpenuhi) → 28:85 *la-rādduka ilā ma'ād*
  (janji kepada Nabi: "benar-benar akan mengembalikanmu ke tempat kembali").
  Ketiga lokus terverifikasi dari teks Tanzil. Sumber pembanding: Kitaab Academy,
  "The Promised Return in Surah Al-Qasas" (r-d-d di kedua ujung surah sebagai sinyal
  struktur cincin). Gema penutup: 28:70 *lahu al-ḥukmu wa ilayhi turja'ūn* ≈ 28:88
  (kalimat penutup yang sama).

## 3. Daftar ayat jangkar

### 3.1 QS 23 Al-Mu'minun — 41 ayat jangkar (Juz 18; Makkiyah)

| Ayat | Peran cincin | Arab — Tanzil Uthmani v1.1 (tanpa basmalah) | Terjemahan Kemenag 2019 | Kata | Tatweel | Status |
|---|---|---|---|---|---|---|
| 23:1 | A — pembuka ring: maklumat falaḥ | قَدْ أَفْلَحَ ٱلْمُؤْمِنُونَ | Sungguh, beruntunglah orang-orang mukmin. | 3 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:2 | B — khusyuk dalam salat | ٱلَّذِينَ هُمْ فِى صَلَاتِهِمْ خَٰشِعُونَ | (Yaitu) orang-orang yang khusyuk dalam salatnya, | 5 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:3 | C — berpaling dari lagwu | وَٱلَّذِينَ هُمْ عَنِ ٱللَّغْوِ مُعْرِضُونَ | orang-orang yang meninggalkan (perbuatan dan perkataan) yang tidak berguna, | 5 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:4 | D — POROS ring 23:1-11 (QuranCodex/Farrin): zakat | وَٱلَّذِينَ هُمْ لِلزَّكَوٰةِ فَٰعِلُونَ | orang-orang yang menunaikan zakat, | 4 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:5 | C' — menjaga kemaluan (awal) | وَٱلَّذِينَ هُمْ لِفُرُوجِهِمْ حَٰفِظُونَ | dan orang-orang yang menjaga kemaluannya, | 4 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:6 | C' — pengecualian istri / hamba sahaya | إِلَّا عَلَىٰٓ أَزْوَٰجِهِمْ أَوْ مَا مَلَكَتْ أَيْمَٰنُهُمْ فَإِنَّهُمْ غَيْرُ مَلُومِينَ | kecuali terhadap istri-istri mereka atau hamba sahaya yang mereka miliki. Sesungguhnya mereka tidak tercela (karena menggaulinya). | 10 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:7 | C' — penutup: melampaui batas | فَمَنِ ٱبْتَغَىٰ وَرَآءَ ذَٰلِكَ فَأُو۟لَٰٓئِكَ هُمُ ٱلْعَادُونَ | Maka, siapa yang mencari (pelampiasan syahwat) selain itu, mereka itulah orang-orang yang melampaui batas. | 7 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:8 | B' — amanat dan janji | وَٱلَّذِينَ هُمْ لِأَمَٰنَٰتِهِمْ وَعَهْدِهِمْ رَٰعُونَ | (Sungguh beruntung pula) orang-orang yang memelihara amanat dan janji mereka | 5 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:9 | A' — memelihara salat | وَٱلَّذِينَ هُمْ عَلَىٰ صَلَوَٰتِهِمْ يُحَافِظُونَ | serta orang-orang yang memelihara salat mereka. | 5 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:10 | A' — pewaris | أُو۟لَٰٓئِكَ هُمُ ٱلْوَٰرِثُونَ | Mereka itulah orang-orang yang akan mewarisi. | 3 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:11 | A' — mewarisi Firdaus, kekal | ٱلَّذِينَ يَرِثُونَ ٱلْفِرْدَوْسَ هُمْ فِيهَا خَٰلِدُونَ | (Yaitu) orang-orang yang akan mewarisi (surga) Firdaus. Mereka kekal di dalamnya. | 6 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:12 | IIA awal: penciptaan manusia dari saripati tanah | وَلَقَدْ خَلَقْنَا ٱلْإِنسَٰنَ مِن سُلَٰلَةٍ مِّن طِينٍ | Sungguh, Kami telah menciptakan manusia dari sari pati (yang berasal) dari tanah. | 7 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:17 | IIA: tujuh jalan di atas kamu | وَلَقَدْ خَلَقْنَا فَوْقَكُمْ سَبْعَ طَرَآئِقَ وَمَا كُنَّا عَنِ ٱلْخَلْقِ غَٰفِلِينَ | Sungguh, Kami telah menciptakan tujuh langit di atas kamu dan Kami tidaklah lengah terhadap ciptaan (Kami). | 10 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:23 | IIB awal: Nuh diutus kepada kaumnya | وَلَقَدْ أَرْسَلْنَا نُوحًا إِلَىٰ قَوْمِهِۦ فَقَالَ يَٰقَوْمِ ٱعْبُدُوا۟ ٱللَّهَ مَا لَكُم مِّنْ إِلَٰهٍ غَيْرُهُۥٓ ۖ أَفَلَا تَتَّقُونَ | Sungguh, Kami telah mengutus Nuh kepada kaumnya. Lalu, dia berkata, “Wahai kaumku, sembahlah Allah, tidak ada Tuhan bagimu selain Dia. Apakah kamu tidak bertakwa?” | 17 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:45 | IIB: Musa dan Harun diutus | ثُمَّ أَرْسَلْنَا مُوسَىٰ وَأَخَاهُ هَٰرُونَ بِـَٔايَٰتِنَا وَسُلْطَٰنٍ مُّبِينٍ | Kemudian, Kami utus Musa dan saudaranya, Harun, dengan membawa tanda-tanda (kebesaran) Kami dan bukti yang nyata | 8 | 1 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:50 | IIB penutup: Isa putra Maryam dan ibunya, tanda | وَجَعَلْنَا ٱبْنَ مَرْيَمَ وَأُمَّهُۥٓ ءَايَةً وَءَاوَيْنَٰهُمَآ إِلَىٰ رَبْوَةٍ ذَاتِ قَرَارٍ وَمَعِينٍ | Telah Kami jadikan (Isa) putra Maryam bersama ibunya sebagai tanda (kebesaran Kami) dan Kami lindungi mereka di sebuah dataran tinggi yang tenang untuk ditempati dengan air yang mengalir. | 11 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:51 | IIC awal: seruan kepada para rasul | يَٰٓأَيُّهَا ٱلرُّسُلُ كُلُوا۟ مِنَ ٱلطَّيِّبَٰتِ وَٱعْمَلُوا۟ صَٰلِحًا ۖ إِنِّى بِمَا تَعْمَلُونَ عَلِيمٌ | Allah berfirman, “Wahai para rasul, makanlah dari (makanan) yang baik-baik dan beramalsalehlah. Sesungguhnya Aku Maha Mengetahui apa yang kamu kerjakan. | 12 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:52 | IIC: umat yang satu | وَإِنَّ هَٰذِهِۦٓ أُمَّتُكُمْ أُمَّةً وَٰحِدَةً وَأَنَا۠ رَبُّكُمْ فَٱتَّقُونِ | Sesungguhnya (agama tauhid) inilah agama kamu, agama yang satu, dan Akulah Tuhanmu. Maka, bertakwalah kepada-Ku.” | 8 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:53 | IIC: perpecahan umat menjadi golongan | فَتَقَطَّعُوٓا۟ أَمْرَهُم بَيْنَهُمْ زُبُرًا ۖ كُلُّ حِزْبٍۭ بِمَا لَدَيْهِمْ فَرِحُونَ | Lalu mereka (para pengikut rasul) terpecah belah dalam urusan (agama)-nya menjadi beberapa golongan. Setiap golongan bangga dengan apa yang ada pada mereka (masing-masing). | 10 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:54 | Poros surah — kandidat CEIUK (54-63): biarkan mereka | فَذَرْهُمْ فِى غَمْرَتِهِمْ حَتَّىٰ حِينٍ | Maka, biarkanlah mereka dalam kesesatannya sampai waktu yang ditentukan. | 5 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:57 | Daftar kebajikan II (awal): takut kepada Tuhan | إِنَّ ٱلَّذِينَ هُم مِّنْ خَشْيَةِ رَبِّهِم مُّشْفِقُونَ | Sesungguhnya orang-orang yang sangat berhati-hati karena takut (azab) Tuhannya, | 7 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:58 | Daftar II: beriman pada ayat-ayat Tuhan | وَٱلَّذِينَ هُم بِـَٔايَٰتِ رَبِّهِمْ يُؤْمِنُونَ | orang-orang yang beriman dengan tanda-tanda (kekuasaan) Tuhannya, | 5 | 1 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:59 | Daftar II: tidak menyekutukan Tuhan | وَٱلَّذِينَ هُم بِرَبِّهِمْ لَا يُشْرِكُونَ | orang-orang yang tidak mempersekutukan Tuhannya, | 5 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:60 | Daftar II: memberi dengan hati takut (akan kembali) | وَٱلَّذِينَ يُؤْتُونَ مَآ ءَاتَوا۟ وَّقُلُوبُهُمْ وَجِلَةٌ أَنَّهُمْ إِلَىٰ رَبِّهِمْ رَٰجِعُونَ | dan orang-orang yang melakukan (kebaikan) yang telah mereka kerjakan dengan hati penuh rasa takut (karena mereka tahu) bahwa sesungguhnya mereka akan kembali kepada Tuhannya. | 10 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:61 | Daftar II (penutup): bersegera dalam kebaikan | أُو۟لَٰٓئِكَ يُسَٰرِعُونَ فِى ٱلْخَيْرَٰتِ وَهُمْ لَهَا سَٰبِقُونَ | Mereka itu bersegera dalam (melakukan) kebaikan-kebaikan dan merekalah orang-orang yang lebih dahulu memperolehnya. | 7 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:62 | Batas beban; kitab yang menuturkan dengan benar | وَلَا نُكَلِّفُ نَفْسًا إِلَّا وُسْعَهَا ۖ وَلَدَيْنَا كِتَٰبٌ يَنطِقُ بِٱلْحَقِّ ۚ وَهُمْ لَا يُظْلَمُونَ | Kami tidak membebani seorang pun, kecuali menurut kesanggupannya. Pada Kami ada suatu catatan yang menuturkan dengan sebenarnya dan mereka tidak dizalimi. | 14 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:78 | III awal (Neuwirth): pendengaran, penglihatan, hati | وَهُوَ ٱلَّذِىٓ أَنشَأَ لَكُمُ ٱلسَّمْعَ وَٱلْأَبْصَٰرَ وَٱلْأَفْـِٔدَةَ ۚ قَلِيلًا مَّا تَشْكُرُونَ | Dialah yang telah menciptakan bagimu pendengaran, penglihatan dan hati nurani, tetapi sedikit sekali kamu bersyukur. | 11 | 1 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:79 | III: disebar di bumi, dikumpulkan kepada-Nya | وَهُوَ ٱلَّذِى ذَرَأَكُمْ فِى ٱلْأَرْضِ وَإِلَيْهِ تُحْشَرُونَ | Dialah yang menciptakan dan mengembangbiakkan kamu di bumi dan kepada-Nyalah kamu akan dikumpulkan. | 7 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:80 | III: menghidupkan-mematikan; malam dan siang | وَهُوَ ٱلَّذِى يُحْىِۦ وَيُمِيتُ وَلَهُ ٱخْتِلَٰفُ ٱلَّيْلِ وَٱلنَّهَارِ ۚ أَفَلَا تَعْقِلُونَ | Dialah yang menghidupkan dan mematikan. Bagi-Nyalah (kekuasaan mengatur) pergantian malam dan siang. Apakah kamu tidak mengerti? | 11 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:84 | III: pertanyaan 1 — milik siapa bumi | قُل لِّمَنِ ٱلْأَرْضُ وَمَن فِيهَآ إِن كُنتُمْ تَعْلَمُونَ | Katakanlah (Nabi Muhammad), “Milik siapakah bumi dan semua yang ada di dalamnya jika kamu mengetahui?” | 8 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:89 | III: jawaban 3 — “bagaimana kamu tertipu?” | سَيَقُولُونَ لِلَّهِ ۚ قُلْ فَأَنَّىٰ تُسْحَرُونَ | Mereka akan menjawab, “Milik Allah.” Katakanlah, “(Kalau demikian), bagaimana kamu sampai tertipu?” | 6 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:99 | Penutup: permintaan kembali saat maut datang | حَتَّىٰٓ إِذَا جَآءَ أَحَدَهُمُ ٱلْمَوْتُ قَالَ رَبِّ ٱرْجِعُونِ | (Demikianlah keadaan orang-orang kafir itu) hingga apabila datang kematian kepada seseorang dari mereka, dia berkata, “Ya Tuhanku, kembalikanlah aku (ke dunia) | 8 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:100 | Penutup: barzakh | لَعَلِّىٓ أَعْمَلُ صَٰلِحًا فِيمَا تَرَكْتُ ۚ كَلَّآ ۚ إِنَّهَا كَلِمَةٌ هُوَ قَآئِلُهَا ۖ وَمِن وَرَآئِهِم بَرْزَخٌ إِلَىٰ يَوْمِ يُبْعَثُونَ | agar aku dapat beramal saleh yang telah aku tinggalkan.” Sekali-kali tidak! Sesungguhnya itu adalah dalih yang diucapkannya saja. Di hadapan mereka ada (alam) barzakh sampai pada hari mereka dibangkitkan. | 19 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:101 | Penutup: sangkakala; nasab putus | فَإِذَا نُفِخَ فِى ٱلصُّورِ فَلَآ أَنسَابَ بَيْنَهُمْ يَوْمَئِذٍ وَلَا يَتَسَآءَلُونَ | Apabila sangkakala ditiup, pada hari itu (hari Kiamat) tidak ada lagi pertalian keluarga di antara mereka dan tidak (pula) mereka saling bertanya. | 10 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:102 | Penutup: timbangan berat = mufliḥūn (gema 23:1) | فَمَن ثَقُلَتْ مَوَٰزِينُهُۥ فَأُو۟لَٰٓئِكَ هُمُ ٱلْمُفْلِحُونَ | Siapa yang berat timbangan (kebaikan)-nya, mereka itulah orang-orang beruntung. | 6 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:109 | Penutup: hamba yang diejek itu berdoa | إِنَّهُۥ كَانَ فَرِيقٌ مِّنْ عِبَادِى يَقُولُونَ رَبَّنَآ ءَامَنَّا فَٱغْفِرْ لَنَا وَٱرْحَمْنَا وَأَنتَ خَيْرُ ٱلرَّٰحِمِينَ | Sesungguhnya segolongan dari hamba-hamba-Ku berdoa, “Ya Tuhan kami, kami telah beriman, maka ampunilah kami dan berilah kami rahmat. Engkau adalah sebaik-baik pemberi rahmat.” | 14 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:110 | Penutup: ejekan membuat lupa mengingat-Ku | فَٱتَّخَذْتُمُوهُمْ سِخْرِيًّا حَتَّىٰٓ أَنسَوْكُمْ ذِكْرِى وَكُنتُم مِّنْهُمْ تَضْحَكُونَ | Lalu, kamu jadikan mereka bahan ejekan sehingga itu membuatmu lupa mengingat-Ku dan kamu (selalu) menertawakan mereka. | 8 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:111 | Penutup: balasan atas sabar — fā'izūn | إِنِّى جَزَيْتُهُمُ ٱلْيَوْمَ بِمَا صَبَرُوٓا۟ أَنَّهُمْ هُمُ ٱلْفَآئِزُونَ | Sesungguhnya pada hari ini Aku memberi balasan kepada mereka karena kesabaran mereka. Sesungguhnya mereka itulah orang-orang yang menang. | 8 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:115 | Penutup: apakah dicipta main-main | أَفَحَسِبْتُمْ أَنَّمَا خَلَقْنَٰكُمْ عَبَثًا وَأَنَّكُمْ إِلَيْنَا لَا تُرْجَعُونَ | Apakah kamu mengira bahwa Kami menciptakan kamu main-main (tanpa ada maksud) dan kamu tidak akan dikembalikan kepada Kami? | 8 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:117 | Inklusio f-l-ḥ: lā yufliḥu al-kāfirūn (pasangan 23:1) | وَمَن يَدْعُ مَعَ ٱللَّهِ إِلَٰهًا ءَاخَرَ لَا بُرْهَٰنَ لَهُۥ بِهِۦ فَإِنَّمَا حِسَابُهُۥ عِندَ رَبِّهِۦٓ ۚ إِنَّهُۥ لَا يُفْلِحُ ٱلْكَٰفِرُونَ | Siapa yang menyembah tuhan yang lain bersama Allah, padahal tidak ada suatu bukti pun baginya (yang membenarkan) tentang itu, maka perhitungan (amal)-nya hanya pada Tuhannya. Sesungguhnya orang-orang kafir itu tidak akan beruntung. | 19 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 23:118 | Penutup surah: doa ampunan dan rahmat | وَقُل رَّبِّ ٱغْفِرْ وَٱرْحَمْ وَأَنتَ خَيْرُ ٱلرَّٰحِمِينَ | Katakanlah (Nabi Muhammad), “Ya Tuhanku, berilah ampunan dan rahmat. Engkaulah sebaik-baik pemberi rahmat.” | 7 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |

### 3.2 QS 28 Al-Qasas — 35 ayat jangkar (Makkiyah; juz belum diverifikasi sesi ini — D-GEO-07)

| Ayat | Peran cincin | Arab — Tanzil Uthmani v1.1 (tanpa basmalah) | Terjemahan Kemenag 2019 | Kata | Tatweel | Status |
|---|---|---|---|---|---|---|
| 28:1 | Prolog: Ṭā Sīn Mīm | طسٓمٓ | Ṭā Sīn Mīm. | 1 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:2 | Prolog: ayat-ayat Kitab yang jelas | تِلْكَ ءَايَٰتُ ٱلْكِتَٰبِ ٱلْمُبِينِ | Itulah ayat-ayat Kitab (Al-Qur’an) yang jelas. | 4 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:3 | Prolog: kisah Musa dan Fir‘aun dibacakan | نَتْلُوا۟ عَلَيْكَ مِن نَّبَإِ مُوسَىٰ وَفِرْعَوْنَ بِٱلْحَقِّ لِقَوْمٍ يُؤْمِنُونَ | Kami membacakan kepadamu sebagian dari kisah Musa dan Firʻaun dengan sebenarnya untuk kaum beriman. | 9 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:5 | Prolog: kehendak memuliakan yang tertindas | وَنُرِيدُ أَن نَّمُنَّ عَلَى ٱلَّذِينَ ٱسْتُضْعِفُوا۟ فِى ٱلْأَرْضِ وَنَجْعَلَهُمْ أَئِمَّةً وَنَجْعَلَهُمُ ٱلْوَٰرِثِينَ | Kami berkehendak untuk memberi karunia kepada orang-orang yang tertindas di bumi (Mesir) itu, menjadikan mereka para pemimpin, dan menjadikan mereka orang-orang yang mewarisi (bumi). | 12 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:7 | B: wahyu + janji kembali (r-d-d #1: rādduhu) | وَأَوْحَيْنَآ إِلَىٰٓ أُمِّ مُوسَىٰٓ أَنْ أَرْضِعِيهِ ۖ فَإِذَا خِفْتِ عَلَيْهِ فَأَلْقِيهِ فِى ٱلْيَمِّ وَلَا تَخَافِى وَلَا تَحْزَنِىٓ ۖ إِنَّا رَآدُّوهُ إِلَيْكِ وَجَاعِلُوهُ مِنَ ٱلْمُرْسَلِينَ | Kami mengilhamkan kepada ibu Musa, “Susuilah dia (Musa). Jika engkau khawatir atas (keselamatan)-nya, hanyutkanlah dia ke sungai (Nil dalam sebuah peti yang mengapung). Janganlah engkau takut dan janganlah (pula) bersedih. Sesungguhnya Kami pasti mengembalikannya kepadamu dan menjadikannya sebagai salah seorang rasul.” | 24 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:9 | C: istri Fir‘aun memohon — qurratu ‘ayn | وَقَالَتِ ٱمْرَأَتُ فِرْعَوْنَ قُرَّتُ عَيْنٍ لِّى وَلَكَ ۖ لَا تَقْتُلُوهُ عَسَىٰٓ أَن يَنفَعَنَآ أَوْ نَتَّخِذَهُۥ وَلَدًا وَهُمْ لَا يَشْعُرُونَ | Istri Firʻaun berkata (kepadanya), “(Anak ini) adalah penyejuk hati bagiku dan bagimu. Janganlah kamu membunuhnya. Mudah-mudahan dia memberi manfaat bagi kita atau kita mengambilnya sebagai anak.” Mereka tidak menyadari (bahwa anak itulah, Musa, yang kelak menjadi sebab kebinasaan mereka). | 19 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:13 | E: kembali terpenuhi (r-d-d #2: faradadnāhu) | فَرَدَدْنَٰهُ إِلَىٰٓ أُمِّهِۦ كَىْ تَقَرَّ عَيْنُهَا وَلَا تَحْزَنَ وَلِتَعْلَمَ أَنَّ وَعْدَ ٱللَّهِ حَقٌّ وَلَٰكِنَّ أَكْثَرَهُمْ لَا يَعْلَمُونَ | Lalu, Kami mengembalikan dia (Musa) kepada ibunya agar senang hatinya serta tidak bersedih, dan agar dia mengetahui bahwa janji Allah adalah benar, tetapi kebanyakan mereka tidak mengetahuinya. | 17 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:15 | F: menolong seorang laki-laki, gagal (membunuh) | وَدَخَلَ ٱلْمَدِينَةَ عَلَىٰ حِينِ غَفْلَةٍ مِّنْ أَهْلِهَا فَوَجَدَ فِيهَا رَجُلَيْنِ يَقْتَتِلَانِ هَٰذَا مِن شِيعَتِهِۦ وَهَٰذَا مِنْ عَدُوِّهِۦ ۖ فَٱسْتَغَٰثَهُ ٱلَّذِى مِن شِيعَتِهِۦ عَلَى ٱلَّذِى مِنْ عَدُوِّهِۦ فَوَكَزَهُۥ مُوسَىٰ فَقَضَىٰ عَلَيْهِ ۖ قَالَ هَٰذَا مِنْ عَمَلِ ٱلشَّيْطَٰنِ ۖ إِنَّهُۥ عَدُوٌّ مُّضِلٌّ مُّبِينٌ | Dia (Musa) masuk ke kota ketika penduduknya sedang lengah. Dia mendapati di dalam kota itu dua orang laki-laki yang sedang berkelahi, seorang dari golongannya (Bani Israil) dan seorang (lagi) dari golongan musuhnya (kaum Firʻaun). Orang yang dari golongannya meminta pertolongan kepadanya untuk (mengalahkan) orang yang dari golongan musuhnya. Musa lalu memukulnya dan (tanpa sengaja) membunuhnya. Dia berkata, “Ini termasuk perbuatan setan. Sesungguhnya dia adalah musuh yang jelas-jelas menyesatkan.” | 41 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:21 | Belok ke Madyan: keluar dari kota, doa selamat | فَخَرَجَ مِنْهَا خَآئِفًا يَتَرَقَّبُ ۖ قَالَ رَبِّ نَجِّنِى مِنَ ٱلْقَوْمِ ٱلظَّٰلِمِينَ | Maka, keluarlah dia (Musa) dari kota itu dengan rasa takut dan waspada. Dia berdoa, “Ya Tuhanku, selamatkanlah aku dari kaum yang zalim.” | 11 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:25 | E': undangan + qaṣaṣa (nama surah) | فَجَآءَتْهُ إِحْدَىٰهُمَا تَمْشِى عَلَى ٱسْتِحْيَآءٍ قَالَتْ إِنَّ أَبِى يَدْعُوكَ لِيَجْزِيَكَ أَجْرَ مَا سَقَيْتَ لَنَا ۚ فَلَمَّا جَآءَهُۥ وَقَصَّ عَلَيْهِ ٱلْقَصَصَ قَالَ لَا تَخَفْ ۖ نَجَوْتَ مِنَ ٱلْقَوْمِ ٱلظَّٰلِمِينَ | Lalu, datanglah kepada Musa salah seorang dari keduanya itu sambil berjalan dengan malu-malu. Dia berkata, “Sesungguhnya ayahku mengundangmu untuk memberi balasan sebagai imbalan atas (kebaikan)-mu memberi minum (ternak) kami.” Ketika (Musa) mendatanginya dan menceritakan kepadanya kisah (dirinya), dia berkata, “Janganlah engkau takut! Engkau telah selamat dari orang-orang yang zalim itu.” | 28 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:28 | E' penutup: perjanjian Madyan | قَالَ ذَٰلِكَ بَيْنِى وَبَيْنَكَ ۖ أَيَّمَا ٱلْأَجَلَيْنِ قَضَيْتُ فَلَا عُدْوَٰنَ عَلَىَّ ۖ وَٱللَّهُ عَلَىٰ مَا نَقُولُ وَكِيلٌ | Dia (Musa) berkata, “Itu (perjanjian) antara aku dan engkau. Yang mana saja dari kedua waktu yang ditentukan itu yang aku sempurnakan, maka tidak ada tuntutan atas diriku (lagi). Allah menjadi saksi atas apa yang kita ucapkan.” | 17 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:29 | Misi: masa genap; api di lereng Ṭūr | ۞ فَلَمَّا قَضَىٰ مُوسَى ٱلْأَجَلَ وَسَارَ بِأَهْلِهِۦٓ ءَانَسَ مِن جَانِبِ ٱلطُّورِ نَارًا قَالَ لِأَهْلِهِ ٱمْكُثُوٓا۟ إِنِّىٓ ءَانَسْتُ نَارًا لَّعَلِّىٓ ءَاتِيكُم مِّنْهَا بِخَبَرٍ أَوْ جَذْوَةٍ مِّنَ ٱلنَّارِ لَعَلَّكُمْ تَصْطَلُونَ | Maka, ketika Musa telah menyelesaikan waktu yang ditentukan itu dan berangkat dengan istrinya, dia melihat api di lereng gunung. Dia berkata kepada keluarganya, “Tunggulah (di sini). Sesungguhnya aku melihat api. Mudah-mudahan aku dapat membawa suatu berita kepadamu dari (tempat) api itu atau (membawa) sepercik api agar kamu dapat menghangatkan badan (dekat api).” | 28 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:30 | Misi: panggilan — “Aku Allah, Tuhan semesta alam” | فَلَمَّآ أَتَىٰهَا نُودِىَ مِن شَٰطِئِ ٱلْوَادِ ٱلْأَيْمَنِ فِى ٱلْبُقْعَةِ ٱلْمُبَٰرَكَةِ مِنَ ٱلشَّجَرَةِ أَن يَٰمُوسَىٰٓ إِنِّىٓ أَنَا ٱللَّهُ رَبُّ ٱلْعَٰلَمِينَ | Maka, ketika dia (Musa) mendatangi (api) itu, dia dipanggil dari pinggir lembah di sebelah kanan (Musa) dari (arah) pohon di sebidang tanah yang diberkahi. “Wahai Musa, sesungguhnya Aku adalah Allah, Tuhan semesta alam. | 19 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:35 | Misi: dikuatkan dengan saudara | قَالَ سَنَشُدُّ عَضُدَكَ بِأَخِيكَ وَنَجْعَلُ لَكُمَا سُلْطَٰنًا فَلَا يَصِلُونَ إِلَيْكُمَا ۚ بِـَٔايَٰتِنَآ أَنتُمَا وَمَنِ ٱتَّبَعَكُمَا ٱلْغَٰلِبُونَ | Dia (Allah) berfirman, “Kami akan menguatkanmu dengan saudaramu dan Kami akan berikan kepadamu berdua hujah (mukjizat). Maka, mereka tidak akan dapat mencapaimu. (Berangkatlah kamu berdua) dengan membawa mukjizat Kami. Kamu berdua dan orang yang mengikutimu adalah para pemenang.” | 16 | 1 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:37 | D': jawaban Musa — lā yufliḥu al-ẓālimūn | وَقَالَ مُوسَىٰ رَبِّىٓ أَعْلَمُ بِمَن جَآءَ بِٱلْهُدَىٰ مِنْ عِندِهِۦ وَمَن تَكُونُ لَهُۥ عَٰقِبَةُ ٱلدَّارِ ۖ إِنَّهُۥ لَا يُفْلِحُ ٱلظَّٰلِمُونَ | Musa menjawab, “Tuhanku lebih mengetahui siapa yang (pantas) membawa petunjuk dari sisi-Nya dan siapa yang akan mendapat kesudahan (yang baik) di akhirat. Sesungguhnya orang-orang zalim itu tidak beruntung.” | 19 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:38 | C': Fir‘aun meminta Haman (bangun menara) | وَقَالَ فِرْعَوْنُ يَٰٓأَيُّهَا ٱلْمَلَأُ مَا عَلِمْتُ لَكُم مِّنْ إِلَٰهٍ غَيْرِى فَأَوْقِدْ لِى يَٰهَٰمَٰنُ عَلَى ٱلطِّينِ فَٱجْعَل لِّى صَرْحًا لَّعَلِّىٓ أَطَّلِعُ إِلَىٰٓ إِلَٰهِ مُوسَىٰ وَإِنِّى لَأَظُنُّهُۥ مِنَ ٱلْكَٰذِبِينَ | Firʻaun berkata, “Wahai para pembesar, aku tidak mengetahui ada Tuhan bagimu selainku. Wahai Haman, bakarlah tanah liat untukku (untuk membuat batu bata), kemudian buatkanlah bangunan yang tinggi untukku agar aku dapat naik melihat Tuhannya Musa! Sesungguhnya aku yakin bahwa dia termasuk para pendusta.” | 27 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:40 | B': Fir‘aun ditenggelamkan di yamm | فَأَخَذْنَٰهُ وَجُنُودَهُۥ فَنَبَذْنَٰهُمْ فِى ٱلْيَمِّ ۖ فَٱنظُرْ كَيْفَ كَانَ عَٰقِبَةُ ٱلظَّٰلِمِينَ | Kami menghukum dia (Firʻaun) dan bala tentaranya. Kami menenggelamkan mereka ke dalam laut. Perhatikanlah bagaimana kesudahan orang-orang zalim. | 11 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:43 | A' (epilog): Kitab Musa setelah generasi dibinasakan | وَلَقَدْ ءَاتَيْنَا مُوسَى ٱلْكِتَٰبَ مِنۢ بَعْدِ مَآ أَهْلَكْنَا ٱلْقُرُونَ ٱلْأُولَىٰ بَصَآئِرَ لِلنَّاسِ وَهُدًى وَرَحْمَةً لَّعَلَّهُمْ يَتَذَكَّرُونَ | Sungguh, Kami benar-benar menganugerahkan kepada Musa Kitab (Taurat) setelah Kami membinasakan generasi terdahulu sebagai penerang, petunjuk, dan rahmat bagi manusia agar mereka mendapat pelajaran. | 16 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:44 | A': “engkau tidak berada di sisi barat” | وَمَا كُنتَ بِجَانِبِ ٱلْغَرْبِىِّ إِذْ قَضَيْنَآ إِلَىٰ مُوسَى ٱلْأَمْرَ وَمَا كُنتَ مِنَ ٱلشَّٰهِدِينَ | Engkau (Nabi Muhammad) tidak berada di sebelah barat (lembah suci Tuwa) ketika Kami menyampaikan risalah kepada Musa. Engkau tidak (pula) termasuk orang-orang yang menyaksikan (kejadian itu). | 13 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:46 | A': “engkau tidak berada di sisi Ṭūr” | وَمَا كُنتَ بِجَانِبِ ٱلطُّورِ إِذْ نَادَيْنَا وَلَٰكِن رَّحْمَةً مِّن رَّبِّكَ لِتُنذِرَ قَوْمًا مَّآ أَتَىٰهُم مِّن نَّذِيرٍ مِّن قَبْلِكَ لَعَلَّهُمْ يَتَذَكَّرُونَ | Engkau (Nabi Muhammad) tidak pula berada di dekat gunung (Sinai) ketika Kami memanggil (Musa). Akan tetapi, (engkau mengetahuinya) semata-mata karena rahmat dari Tuhanmu agar engkau memberi peringatan kepada kaum yang belum didatangi oleh seorang pun pemberi peringatan sebelum engkau agar mereka mendapat pelajaran. | 20 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:51 | N: firman disampaikan berkesinambungan | ۞ وَلَقَدْ وَصَّلْنَا لَهُمُ ٱلْقَوْلَ لَعَلَّهُمْ يَتَذَكَّرُونَ | Sungguh, Kami benar-benar telah menurunkan perkataan itu (Al-Qur’an) secara berkesinambungan untuk mereka agar selalu mengingat(-nya). | 7 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:52 | N: penerima kitab sebelumnya beriman | ٱلَّذِينَ ءَاتَيْنَٰهُمُ ٱلْكِتَٰبَ مِن قَبْلِهِۦ هُم بِهِۦ يُؤْمِنُونَ | Orang-orang yang telah Kami anugerahkan kepada mereka Alkitab sebelum Al-Qur’an, mereka beriman (pula) kepadanya (Al-Qur’an). | 8 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:56 | P — PUSAT Bagian B (Heavenly Order): hidayah milik Allah | إِنَّكَ لَا تَهْدِى مَنْ أَحْبَبْتَ وَلَٰكِنَّ ٱللَّهَ يَهْدِى مَن يَشَآءُ ۚ وَهُوَ أَعْلَمُ بِٱلْمُهْتَدِينَ | Sesungguhnya engkau (Nabi Muhammad) tidak (akan dapat) memberi petunjuk kepada orang yang engkau kasihi, tetapi Allah memberi petunjuk kepada siapa yang Dia kehendaki (berdasarkan kesiapannya untuk menerima petunjuk). Dia paling tahu tentang orang-orang yang (mau) menerima petunjuk. | 14 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:57 | N': takut diusir; ḥaram aman + buah-buahan | وَقَالُوٓا۟ إِن نَّتَّبِعِ ٱلْهُدَىٰ مَعَكَ نُتَخَطَّفْ مِنْ أَرْضِنَآ ۚ أَوَلَمْ نُمَكِّن لَّهُمْ حَرَمًا ءَامِنًا يُجْبَىٰٓ إِلَيْهِ ثَمَرَٰتُ كُلِّ شَىْءٍ رِّزْقًا مِّن لَّدُنَّا وَلَٰكِنَّ أَكْثَرَهُمْ لَا يَعْلَمُونَ | Mereka berkata, “Jika mengikuti petunjuk bersama engkau, niscaya kami akan diusir dari negeri kami.” (Allah berfirman,) “Bukankah Kami telah mengukuhkan kedudukan mereka di tanah haram yang aman, yang didatangkan ke tempat itu buah-buahan dari segala macam (tumbuh-tumbuhan) sebagai rezeki (bagimu) dari sisi Kami?” Akan tetapi, kebanyakan mereka tidak mengetahui. | 26 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:60 | T: kesenangan dunia vs apa yang di sisi Allah | وَمَآ أُوتِيتُم مِّن شَىْءٍ فَمَتَٰعُ ٱلْحَيَوٰةِ ٱلدُّنْيَا وَزِينَتُهَا ۚ وَمَا عِندَ ٱللَّهِ خَيْرٌ وَأَبْقَىٰٓ ۚ أَفَلَا تَعْقِلُونَ | Apa pun yang dianugerahkan (Allah) kepadamu, itu adalah kesenangan hidup duniawi dan perhiasannya, sedangkan apa yang di sisi Allah adalah lebih baik dan lebih kekal. Apakah kamu tidak mengerti? | 17 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:61 | U: janji baik vs kesenangan dunia | أَفَمَن وَعَدْنَٰهُ وَعْدًا حَسَنًا فَهُوَ لَٰقِيهِ كَمَن مَّتَّعْنَٰهُ مَتَٰعَ ٱلْحَيَوٰةِ ٱلدُّنْيَا ثُمَّ هُوَ يَوْمَ ٱلْقِيَٰمَةِ مِنَ ٱلْمُحْضَرِينَ | Maka, apakah orang yang Kami janjikan kepadanya janji yang baik (surga) lalu dia memperolehnya sama dengan orang yang Kami berikan kepadanya kesenangan hidup duniawi kemudian pada hari Kiamat dia termasuk orang-orang yang diseret (ke dalam neraka)? | 17 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:67 | Y — kandidat pusat 62-75 (DRAF): tobat → mufliḥīn | فَأَمَّا مَن تَابَ وَءَامَنَ وَعَمِلَ صَٰلِحًا فَعَسَىٰٓ أَن يَكُونَ مِنَ ٱلْمُفْلِحِينَ | Adapun orang yang bertobat, beriman, dan beramal saleh mudah-mudahan termasuk orang-orang yang beruntung. | 11 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:70 | Penutup 62-75: lā ilāha illā Hū; gema 28:88 | وَهُوَ ٱللَّهُ لَآ إِلَٰهَ إِلَّا هُوَ ۖ لَهُ ٱلْحَمْدُ فِى ٱلْأُولَىٰ وَٱلْـَٔاخِرَةِ ۖ وَلَهُ ٱلْحُكْمُ وَإِلَيْهِ تُرْجَعُونَ | Dialah Allah, tidak ada tuhan selain Dia. Bagi-Nya segala puji di dunia dan di akhirat dan bagi-Nya (pula) segala putusan. Hanya kepada-Nya kamu dikembalikan. | 17 | 1 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:76 | Qarun: pembuka kisah | ۞ إِنَّ قَٰرُونَ كَانَ مِن قَوْمِ مُوسَىٰ فَبَغَىٰ عَلَيْهِمْ ۖ وَءَاتَيْنَٰهُ مِنَ ٱلْكُنُوزِ مَآ إِنَّ مَفَاتِحَهُۥ لَتَنُوٓأُ بِٱلْعُصْبَةِ أُو۟لِى ٱلْقُوَّةِ إِذْ قَالَ لَهُۥ قَوْمُهُۥ لَا تَفْرَحْ ۖ إِنَّ ٱللَّهَ لَا يُحِبُّ ٱلْفَرِحِينَ | Sesungguhnya Qarun termasuk kaum Musa, tetapi dia berlaku aniaya terhadap mereka. Kami telah menganugerahkan kepadanya perbendaharaan harta yang kunci-kuncinya sungguh berat dipikul oleh sejumlah orang yang kuat-kuat. (Ingatlah) ketika kaumnya berkata kepadanya, “Janganlah engkau terlalu bangga. Sesungguhnya Allah tidak menyukai orang-orang yang terlalu membanggakan diri.” | 32 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:80 | Qarun: jawaban orang-orang berilmu | وَقَالَ ٱلَّذِينَ أُوتُوا۟ ٱلْعِلْمَ وَيْلَكُمْ ثَوَابُ ٱللَّهِ خَيْرٌ لِّمَنْ ءَامَنَ وَعَمِلَ صَٰلِحًا وَلَا يُلَقَّىٰهَآ إِلَّا ٱلصَّٰبِرُونَ | Orang-orang yang dianugerahi ilmu berkata, “Celakalah kamu! (Ketahuilah bahwa) pahala Allah lebih baik bagi orang-orang yang beriman dan beramal saleh. (Pahala yang besar) itu hanya diperoleh orang-orang yang sabar.” | 16 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:82 | Qarun penutup: lā yufliḥu al-kāfirūn (gema 23:117) | وَأَصْبَحَ ٱلَّذِينَ تَمَنَّوْا۟ مَكَانَهُۥ بِٱلْأَمْسِ يَقُولُونَ وَيْكَأَنَّ ٱللَّهَ يَبْسُطُ ٱلرِّزْقَ لِمَن يَشَآءُ مِنْ عِبَادِهِۦ وَيَقْدِرُ ۖ لَوْلَآ أَن مَّنَّ ٱللَّهُ عَلَيْنَا لَخَسَفَ بِنَا ۖ وَيْكَأَنَّهُۥ لَا يُفْلِحُ ٱلْكَٰفِرُونَ | Orang-orang yang kemarin mengangan-angankan kedudukannya (Qarun) itu berkata, “Aduhai, benarlah Allah melapangkan rezeki bagi siapa yang Dia kehendaki dari para hamba-Nya dan Dia (juga) yang menyempitkan (rezeki bagi mereka). Seandainya Allah tidak melimpahkan karunia-Nya pada kita, tentu Dia telah membenamkan kita pula. Aduhai, benarlah tidak akan beruntung orang-orang yang ingkar (terhadap nikmat).” | 28 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:83 | Qarun → akhirat: negeri akhirat untuk yang tak sombong | تِلْكَ ٱلدَّارُ ٱلْـَٔاخِرَةُ نَجْعَلُهَا لِلَّذِينَ لَا يُرِيدُونَ عُلُوًّا فِى ٱلْأَرْضِ وَلَا فَسَادًا ۚ وَٱلْعَٰقِبَةُ لِلْمُتَّقِينَ | Negeri akhirat itu Kami jadikan untuk orang-orang yang tidak menyombongkan diri dan tidak berbuat kerusakan di bumi. Kesudahan (yang baik, yakni surga) itu (disediakan) bagi orang-orang yang bertakwa. | 15 | 1 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:85 | Inklusio r-d-d #3 + janji kembali: la-rādduka ilā ma‘ād | إِنَّ ٱلَّذِى فَرَضَ عَلَيْكَ ٱلْقُرْءَانَ لَرَآدُّكَ إِلَىٰ مَعَادٍ ۚ قُل رَّبِّىٓ أَعْلَمُ مَن جَآءَ بِٱلْهُدَىٰ وَمَنْ هُوَ فِى ضَلَٰلٍ مُّبِينٍ | Sesungguhnya (Allah) yang mewajibkan engkau (Nabi Muhammad untuk menyampaikan dan berpegang teguh pada) Al-Qur’an benar-benar akan mengembalikanmu ke tempat kembali. Katakanlah (Nabi Muhammad), “Tuhanku paling mengetahui siapa yang membawa petunjuk dan siapa yang berada dalam kesesatan yang nyata.” | 20 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:86 | Penutup: Kitab sebagai rahmat, bukan harapan | وَمَا كُنتَ تَرْجُوٓا۟ أَن يُلْقَىٰٓ إِلَيْكَ ٱلْكِتَٰبُ إِلَّا رَحْمَةً مِّن رَّبِّكَ ۖ فَلَا تَكُونَنَّ ظَهِيرًا لِّلْكَٰفِرِينَ | Engkau tidak pernah mengharap agar Kitab (Al-Qur’an) itu diturunkan kepadamu, tetapi ia (diturunkan) sebagai rahmat dari Tuhanmu. Oleh sebab itu, janganlah engkau sekali-kali menjadi penolong bagi orang-orang kafir. | 16 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |
| 28:88 | Penutup surah: tauhid + segala sesuatu binasa | وَلَا تَدْعُ مَعَ ٱللَّهِ إِلَٰهًا ءَاخَرَ ۘ لَآ إِلَٰهَ إِلَّا هُوَ ۚ كُلُّ شَىْءٍ هَالِكٌ إِلَّا وَجْهَهُۥ ۚ لَهُ ٱلْحُكْمُ وَإِلَيْهِ تُرْجَعُونَ | Jangan (pula) engkau sembah Tuhan yang lain (selain Allah). Tidak ada tuhan selain Dia. Segala sesuatu pasti binasa, kecuali zat-Nya. Segala putusan menjadi wewenang-Nya dan hanya kepada-Nya kamu dikembalikan. | 22 | 0 | Arab TERVALIDASI · Terj. TERVALIDASI (2 saksi) |

## 4. Dua redaksi yang bertentangan — bukti per ayat (kubu lama vs Kemenag 2019)

Yang dipakai prototipe adalah kolom **Kemenag 2019** (§3). Di bawah ini varian kubu lama
(MyIslam / MuslimKita / Quran.com API, berlabel "Kemenag RI" tanpa tahun; di Quran.com
berkode `indonesian_sabiq`) — **jangan dipakai**. Perbedaan ini sistematis, bukan salah
ketik satu ayat; pola yang sama sudah tercatat pada QS 12:101 dan 12:3/4/18/19.

| Ayat | Kemenag 2019 (dipakai) | Kubu lama (jangan dipakai) |
|---|---|---|
| 23:1 | Sungguh, beruntunglah orang-orang mukmin. | Sungguh beruntung orang-orang yang beriman, |
| 23:3 | orang-orang yang meninggalkan (perbuatan dan perkataan) yang tidak berguna, | dan orang yang menjauhkan diri dari (perbuatan dan perkataan) yang tidak berguna, |
| 23:7 | Maka, siapa yang mencari (pelampiasan syahwat) selain itu, mereka itulah orang-orang yang melampaui batas. | Tetapi barang siapa mencari di balik itu (zina, dan sebagainya), maka mereka itulah orang-orang yang melampaui batas. |
| 23:8 | (Sungguh beruntung pula) orang-orang yang memelihara amanat dan janji mereka | Dan (sungguh beruntung) orang yang memelihara amanat-amanat dan janjinya, |
| 23:14 | … Kami jadikan sesuatu yang menggantung (darah). Lalu, sesuatu yang menggantung itu … Maha Suci Allah sebaik-baik pencipta. | … Kami jadikan sesuatu yang melekat, lalu sesuatu yang melekat itu … Mahasuci Allah, Pencipta yang paling baik. |
| 23:17 | Sungguh, Kami telah menciptakan tujuh langit di atas kamu … | Dan sungguh, kami telah menciptakan tujuh (lapis) langit di atas kamu … |
| 23:30 | … Sesungguhnya Kami benar-benar menimpakan cobaan (kepada kaum Nuh itu). | … dan sesungguhnya Kami benar-benar menimpakan siksaan (kepada kaum Nuh). |
| 28:2 | Itulah ayat-ayat Kitab (Al-Qur’an) yang jelas. | Ini ayat-ayat Kitab (Al-Qur`an) yang jelas (dari Allah). |
| 28:3 | Kami membacakan kepadamu sebagian dari kisah Musa dan Firʻaun dengan sebenarnya untuk kaum beriman. | Kami membacakan kepadamu sebagian dari kisah Musa dan Fir'aun dengan sebenarnya untuk orang-orang yang beriman. |
| 28:4 | … Dia menyembelih anak laki-laki mereka dan membiarkan hidup anak perempuannya. Sesungguhnya dia (Firʻaun) termasuk orang-orang yang berbuat kerusakan. | (redaksi lama, readthequran.org) Sesungguhnya Firaun telah berbuat sewenang-wenang di muka bumi dan menjadikan penduduknya berpecah belah, dengan menindas segolongan dari mereka, menyembelih anak laki-laki mereka dan membiarkan hidup anak-anak perempuan mereka. Sesungguhnya Firaun termasuk orang-orang yang berbuat kerusakan. |

Catatan: ejaan "Fir'aun/Firaun", "mukmin/yang beriman", "cobaan/siksaan",
"menggantung (darah)/melekat" adalah penanda kubu yang paling mudah dikenali.
Situs yang memakai redaksi 2019 (selain Bimas & Mahla): Aplikita, Rumah Fiqih
("Kemenag RI 2019"), Progresif Editorial, SantriOnline (sumber: quran.kemenag.go.id).

## 5. Yang belum disiapkan (cakupan)

Ayat jangkar di §3 **bukan** teks lengkap kedua surah. Rentang yang belum disiapkan
(teks Arab + terjemahannya harus diambil dari sumber yang sama — Tanzil + Bimas/Mahla —
sebelum ditampilkan di prototipe):

- QS 23: 13-16, 18-22, 24-44, 46-49, 55-56, 63-77, 81-83, 85-88, 90-98, 103-108, 112-114, 116.
- QS 28: 4, 6, 8, 10-12, 14, 16-20, 22-24, 26-27, 31-34, 36, 39, 41-42, 45, 47-50,
  53-55, 58-59, 62-66, 68-69, 71-75, 77-79, 81, 84, 87.
- Juz & nomor halaman Mushaf Madinah untuk QS 28 belum diverifikasi sesi ini.
- Transliterasi Latin, morfologi per kata, dan perbandingan tafsir (Hamka / Al-Mishbah /
  Kemenag) **di luar tugas ini** — belum dikerjakan, jangan dianggap ada.

## 6. Butir DRAF

- **D-GEO-01 — Verifikasi akhir terjemahan ke PDF/cetakan LPMQ 2019.** Terjemahan di §3
  TERVALIDASI digital (Bimas + Mahla, cocok kata-per-kata), tetapi cek akhir ke
  *Al-Qur'an dan Terjemahannya: Edisi Penyempurnaan 2019* (cetakan/PDF resmi) belum
  dilakukan sesi ini. Tindakan: cocokkan 76 ayat jangkar ke PDF LPMQ 2019 sebelum rilis.
- **D-GEO-02 — Poros ring 23:1-11.** QuranCodex/Farrin: 23:4 (zakat). Pemetaan populer
  lain: 23:5-7 (menjaga kemaluan). Belum diputuskan; prototipe harus menampilkan satu
  poros sebagai DRAF dan menyebut alternatifnya.
- **D-GEO-03 — Skema Farrin untuk QS 28.** QuranCodex menyatakan Farrin 2014
  menganalisis QS 28, tetapi tabel segmennya tidak berhasil dibaca langsung sesi ini
  (buku tidak tersedia sebagai teks yang dapat dibaca). Yang dipakai: Heavenly Order
  (A-F, 1-52) + QuranArchitecture (tahap). Jangan menampilkan skema QS 28 sebagai
  "skema Farrin" sebelum buku diperiksa langsung.
- **D-GEO-04 — Pusat Y sub-cincin QS 28 (62-75).** Heavenly Order Part 5 menyebut Y
  sebagai pusat yang merangkum ("hukuman bisa dihindari seandainya mengikuti petunjuk")
  tanpa nomor ayat yang terbaca sebagai teks. Kandidat 28:67 di §3.2 adalah ajuan tim,
  DRAF.
- **D-GEO-05 — Poros keseluruhan QS 23.** Tiga kandidat belum diputuskan: CEIUK 54-63;
  daftar kebajikan II 57-61; titik tengah aritmetik surah (±59-60, jatuh di dalam 57-61).
  Jangan menampilkan satu poros surah sebagai TERVALIDASI.
- **D-GEO-06 — Cakupan ayat.** Hanya 76 ayat jangkar yang disiapkan (§5). Ayat di antara
  jangkar belum disiapkan dan tidak boleh diisi dari ingatan atau dari kubu redaksi lama.
- **D-GEO-07 — Juz & halaman mushaf QS 28.** Juz 18 untuk QS 23 terverifikasi
  (Aplikita/MyIslam: QS 23:1 Juz 18). Juz dan halaman Mushaf Madinah QS 28 belum
  diverifikasi sesi ini.
- **D-GEO-08 — Berkas Tanzil.** SHA-256 berkas tercatat di §1; berkas ini adalah salinan
  lab yang dipakai sejak dossier QS 2:1-30. Unduh-ulang dan cocokkan ke Tanzil v1.1
  upstream belum dilakukan sesi ini; lakukan sebelum rilis bila memungkinkan.

## 7. Sumber (dibaca 2026-11-30)

- **Arab:** Tanzil Project, *Tanzil Quran Text (Uthmani, Version 1.1)* — berkas lab
  (SHA-256 di §1). Basmalah dilepas dari ayat 1 tiap surah sesuai standar lab.
- **Terjemahan:** Bimas Islam Kemenag RI, Al-Qur'an Digital —
  bimasislam.kemenag.go.id/al-quran/al-muminun dan /al-quran/al-qasas (teks lengkap,
  dibaca langsung); Mahla Quran — mahlaquran.com/surah/al-muminun dan /surah/al-qasas
  (berlabel "terjemah Kemenag 2019"; sumber: *Qur'an Kemenag in MS Word 3.0*, LPMQ).
- **Kubu lama (pembanding, jangan dipakai):** myislam.org/id/surat-al-muminun/ dan
  /id/surat-al-qasas/ ("Kemenag RI", via Quran.com API); readthequran.org
  (Indonesian); muslimkita.id (via Quran.com API).
- **Struktur QS 23:** QuranCodex, "Hidden Architecture — Ring Composition"
  (qurancodex.com/en/arac/halka-kompozisyon); Neal Robinson, "The Structure and
  Interpretation of Sūrat al-Mu'minūn", *Journal of Qur'anic Studies* 2 (2000)
  (via almuslih.org); CEIUK, "2026 – Sura Al-Mu'minun (Q. 23)" (ceiuk.com);
  TafsirLab, *Sūrat al-Mu'minūn Commentary* (tafsirlab.com/en/sura/23).
- **Struktur QS 28:** Heavenly Order, *Sūrat al-Qaṣaṣ* Part 5 (Substack, 2022-07-15)
  dan ringkasan cincin 1-52 (A-F) via "Structural Tafseer of Quran" (Facebook/Instagram,
  Okt 2026, merujuk Heavenly Order); QuranArchitecture, *Surah Al-Qaṣaṣ (28):
  Structure and Analysis* (quranarchitecture.com/en/structures/al-qasas/);
  Kitaab Academy, "The Promised Return in Surah Al-Qasas"
  (kitaab.academy/the-promised-return-in-surah-al-qasas/).
- **Edisi 2019:** LPMQ, Pengantar *Al-Qur'an dan Terjemahannya Edisi Penyempurnaan
  2019* (via archive.org); Rumah Fiqih, Juz 18 ("Kemenag RI 2019", rumahfiqih.com).
