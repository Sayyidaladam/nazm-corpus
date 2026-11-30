# Dossier — QS 2:61–65 (Surah Al-Baqarah)

Prototipe Korpus Al-Baqarah, Lab Korpus Al-Qur'an berbahasa Indonesia.
Disusun 2026-11-30 oleh koordinator dari empat berkas kerja tim (teks &
terjemahan, anotasi kata, perbandingan tafsir, validasi).
Standar: `workspace/goals/qur-an-corpus-lab/standar-korpus.md`.
Status dokumen ini: **DOSSIER DRAF** — seluruh butir DRAF (§7) menunggu
validasi manusia sebelum tampil sebagai rujukan. Draf AI tidak pernah tampil
sebagai data final.

## Ringkasan eksekutif

- **Perikop:** lanjutan kisah Bani Israil sesudah manna-salwa dan air dari
  batu (2:57–60) — permintaan makanan bumi dan teguran Musa, lalu
  kehinaan, kemiskinan, dan kemurkaan Allah (2:61); pintu pahala bagi
  empat golongan yang beriman dan beramal saleh (2:62); perjanjian dan
  gunung yang diangkat (2:63); berpaling sesudah perjanjian (2:64);
  pelanggaran hari Sabat dan hukuman menjadi kera yang hina (2:65).
- **Token: 123** (2:61 = 59; 2:62 = 24; 2:63 = 15; 2:64 = 13; 2:65 = 12).
  QAC = Quran.com API v4 = Tanzil, selisih 0. **2:61 (59 token) adalah
  ayat terpanjang sejauh ini** dalam pekerjaan dossier Juz 1, lebih dari
  dua kali lipat ayat terpanjang sebelumnya (2:60, 28 token).
- **Akar: 61 akar berbeda, 61 lema; 59 TERVALIDASI, 2 DRAF warisan**
  (a-l-h *Allāh*, 4 kemunculan; ʾ-kh-r *al-ākhiri*). Tidak ada akar DRAF
  baru pada rentang ini; tidak ada akar DRAF karena 429 (semua halaman
  QAC terbuka normal). Catatan cakupan verifikasi morfologi: lihat D-47.
- **Teks Arab terverifikasi programatik dari berkas Tanzil v1.1 asli**
  (SHA-256 identik dengan dossier 2:26–30 s.d. 2:56–60). Tatweel 5× —
  terbanyak dalam satu rentang sejauh ini (deret antar-rentang
  0/4/1/1/1/0/0/5). Quran.com `text_uthmani` tidak identik dengan Tanzil
  (+9 tatweel) — jangan salin.
- **Mushaf Madinah: 2:61 hlm. 9; 2:62–65 hlm. 10** (DRAF sampai cek
  cetak). **Rukuk 8 = 2:60–2:61** (hanya 2 ayat — rukuk terpendek sejauh
  ini), terkonfirmasi tiga saksi independen; **rukuk 9 bermula di 2:62**
  (= 2:62–2:71, dua saksi). Rub' ke-4 hizb 1 (dibuka 2:60) berlanjut
  sampai 2:65; rub' berikutnya di 2:75.
- **Waqf Tanzil vs Bimas BERBEDA pada 4 dari 5 ayat** (hanya 2:65 yang
  sepakat) — pertama kalinya sejak 2:41–45 ada selisih posisi pada tiga
  ayat sekaligus. Tanzil memakai U+06D7 ×3 di dalam berkasnya sendiri
  (2:61), membatalkan generalisasi "Tanzil memakai ۖ/ۚ, Bimas memakai ۗ".
- **Tafsir: Hamka lengkap; Kemenag (tahlili) lengkap, Kemenag
  (ringkas/wajiz) hanya 2:61 dan 2:64; Quraish Shihab (Al-Mishbah) teks
  langsung KOSONG/DRAF untuk 2:61, 2:63, 2:64, 2:65 dan hanya poin
  sekunder berlabel untuk 2:62.** Perbandingan pada rentang ini timpang
  dan harus dinyatakan demikian di prototipe.
- **Tiga redaksi Indonesia terbukti beredar:** 2019 (Bimas, baca
  langsung), pra-2019 (AlQuranCloud `id.indonesian`), dan varian B
  (Quran.com resource 33 — redaksi ketiga, BUKAN 2019). Catatan kaki
  Kemenag 2019 no. 29–30 (2:62) terverifikasi dari laman Bimas.
- **Koreksi lintas-dossier (lihat §9.2):** sengketa D-40 dossier 2:56–60
  **diputuskan** — `wordmorphology.jsp` benar, `morphology.jsp` salah,
  `qurandictionary.jsp` rute ketiga yang sah; revisi varian 2:28–2:29
  dossier 2:26–30 **ternyata sudah ada** di §3 dossier itu (butir
  ditutup untuk teks §3); dossier 2:26–30 dan 2:31–35 **tidak** memakai
  resource 33 sebagai saksi 2019 (butir ditutup); catatan kaki no. 12
  pada 2:29 **belum dicatat** di dossier 2:26–30 (tetap terbuka).
- **DRAF gabungan: D-01 s.d. D-47** (§7). Qiraat selain Ḥafṣ seluruhnya
  DRAF, tanpa tabel varian (§6). Kumulatif token Juz 1 s.d. 2:65 =
  **998 token**.

## §1 — Metadata

| Butir | Isi | Status |
|---|---|---|
| Surah | ke-2, Al-Baqarah (البقرة, "Sapi Betina") | Terverifikasi |
| Klasifikasi | Madaniyah | Terverifikasi |
| Jumlah ayat | 286 | Terverifikasi |
| Juz | Juz 1 (QS 2:61–65; Juz 1 = QS 1:1 s.d. QS 2:141) | Terverifikasi |
| Halaman Mushaf Madinah | 2:61 hlm. 9; 2:62–65 hlm. 10 | **DRAF** — Quran.com API `by_page/9` = 2:58–61 dan `by_page/10` = 2:62–69, dikonfirmasi per ayat lewat `by_key` (`page_number` 9 untuk 2:61, 10 untuk 2:62–65); AlQuranCloud sepakat (`page` 9 untuk 2:61, 10 untuk 2:62–65). Belum diverifikasi ke Mushaf Madinah cetak (D-11) |
| Penomoran | Mushaf Madinah, riwayat Ḥafṣ 'an 'Āṣim; basmalah pembuka surah BUKAN ayat bernomor | Terverifikasi (Tanzil txt-2) |
| Rub' / hizb | Tidak ada tanda rub' ۞ (U+06DE) pada 2:61–65; seluruh rentang dalam rub' ke-4 hizb 1 (dibuka 2:60); rub' berikutnya di 2:75 (rub' 1 hizb 2, Tanzil ۞ + AlQuranCloud `hizbQuarter` 4 untuk 2:61–65) | Terverifikasi (berkas Tanzil + AlQuranCloud); status penanda pada cetakan tetap DRAF (D-11) |
| Batas rukuk | Rukuk 8 = 2:60–2:61 (hanya 2 ayat); rukuk 9 bermula di 2:62 (= 2:62–2:71) | **Terkonfirmasi tiga saksi independen** untuk 2:61 (Bimas 'ain kecil U+08D6 menutup 2:61; Quran.com API `ruku_number` 8 untuk 2:61, 9 untuk 2:62–65; AlQuranCloud `ruku` 8 untuk 2:61, 9 untuk 2:62–65). Rukuk 9 = 2:62–2:71 terkonfirmasi dua saksi (Bimas 'ain kecil di akhir 2:71 + AlQuranCloud). Hipotesis umum ('ain kecil = akhir rukuk) tetap DRAF sampai cek cetak (D-35) |
| Struktur perikop | 2:61 menutup rangkaian nikmat/pelanggaran 2:51–60 (manna-salwa 2:57 → tuntutan makanan lain 2:61); 2:62 ayat sisipan/jeda doktrinal yang berdiri sendiri tentang empat golongan (tidak dibuka *wa-idh*); 2:63–64 satu rangkaian perjanjian → berpaling; 2:65 membuka episode Sabat yang berlanjut ke 2:66–67. Batas giliran dossier (2:56–60 \| 2:61–65) adalah batas kerja, bukan batas perikop — jangan potong tampilan di antara 2:60 dan 2:61, atau di antara 2:65 dan 2:66 | Terverifikasi (teks) |

## §2 — Standar edisi yang dipakai (eksplisit)

- **Teks Arab Utsmani:** Tanzil Project, *Tanzil Quran Text (Uthmani,
  Version 1.1)*, CC BY 3.0. Berkas `/tmp/tanzil-uthmani.txt` diunduh langsung
  dari
  `https://tanzil.net/pub/download/index.php?quranType=uthmani&outType=txt-2&marks=true&sajdah=true&rub=true&agree=true`
  — SHA-256
  `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`,
  **identik** dengan SHA-256 yang dicatat dossier 2:26–30, 2:31–35, 2:36–40,
  2:41–45, 2:46–50, 2:51–55 dan 2:56–60 serta QuranBench untuk URL unduhan
  Tanzil yang sama (`quranbench.com/colophon`). Jumlah baris 6.266 (6.236 ayat +
  basmalah surah 2–114 menempel pada ayat 1 tiap surah, format txt-2).
  Ayat 2:61–65 dibaca dari berkas (baris `2|61` s.d. `2|65`). Kolom Arab
  Tanzil §3 disisipkan secara programatik dari berkas (bukan diketik ulang),
  lalu dicek ulang secara programatik setelah penulisan (lihat §9.4).
- **Transliterasi & terjemahan Indonesia:** Bimas Islam, Ditjen Bimbingan
  Masyarakat Islam, Kemenag RI — *Al-Qur'an dan Terjemahannya: Edisi
  Penyempurnaan 2019* (LPMQ). Transliterasi mengikuti standar SKB 1987.
  Tanda (a)/(un)/(u)/(n) adalah penanda waqaf Kemenag. **Pembacaan langsung
  laman Bimas** (`bimasislam.kemenag.go.id/al-quran/al-baqarah`, diunduh ulang
  via curl 2026-11-30, 200 OK, 1.081.605 byte; ukuran sama persis dengan
  salinan yang dipakai dossier 2:31–35 s.d. 2:56–60) — kolom Arab Bimas,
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
  kecuali perbedaan penyajian kurung/sisipan dan "Allāh" bermacron (D-05).
- **Terjemahan Indonesia pra-2019:** AlQuranCloud edisi `id.indonesian`
  (diambil langsung 2026-11-30, per ayat) — dipakai sebagai saksi redaksi
  lama, bukan sebagai 2019 (§3.7).
- **Varian B (redaksi ketiga):** Quran.com API resource 33 ("Indonesian
  Islamic Affairs Ministry", `author_name` "Unknown") — redaksi ketiga,
  BUKAN 2019 dan bukan redaksi lama; jangan sebut "2019" (D-05).
- **Morfologi:** Quranic Arabic Corpus Leeds (QAC), halaman word-by-word
  (`corpus.quran.com/wordbyword.jsp?chapter=2&verse=61` s.d. `verse=65` —
  kelimanya terbuka tanpa 429 pada 2026-11-30), disilang-cek dengan
  Quran.com API v4 (`by_key/2:61…65?words=true`). **Bayna.co belum
  terverifikasi** pada rentang ini (D-33). Pola URL yang benar untuk
  analisis morfologi per kata adalah `wordmorphology.jsp?location=(…)`,
  bukan `morphology.jsp` (D-39 — sengketa D-40 dossier 2:56–60 diputuskan).
- **Qiraat:** bacaan acuan Ḥafṣ 'an 'Āṣim; seluruh lapisan qiraat selain
  Ḥafṣ berstatus DRAF; tidak ada tabel varian pada tahap ini (D-10).
- **Asbabun nuzul / urutan turun:** tidak ada klaim tervalidasi dalam
  dossier ini. Kisah Musa di 2:61–65 adalah qiṣaṣ (kisah), bukan sebab
  turunnya ayat; riwayat asbab untuk 2:62 hanya dari sumber sekunder =
  DRAF (D-08).

## §3 — Teks per ayat

Kolom Arab (Tanzil) adalah teks otoritatif dossier ini. Kolom Arab (Bimas)
ditampilkan berdampingan sebagai saksi ortografi kedua — **bukan teks
Utsmani Tanzil, tidak boleh disalin ke kolom Arab** (D-02).
Transliterasi adalah bacaan langsung Bimas (SKB 1987, tetap DRAF sampai
cetakan — D-04). Terjemahan Indonesia adalah bacaan langsung Bimas (atribusi
2019 DRAF — D-05). Sisipan dalam kurung pada terjemahan 2019 adalah
**tafsir/penjelas, bukan terjemahan harfiah**; catatan kaki no. 29
dan 30 juga tafsir, bukan terjemahan (D-31).

### §3.1 — QS 2:61

- **Arab (Tanzil Utsmani v1.1):** وَإِذْ قُلْتُمْ يَٰمُوسَىٰ لَن نَّصْبِرَ عَلَىٰ طَعَامٍ وَٰحِدٍ فَٱدْعُ لَنَا رَبَّكَ يُخْرِجْ لَنَا مِمَّا تُنۢبِتُ ٱلْأَرْضُ مِنۢ بَقْلِهَا وَقِثَّآئِهَا وَفُومِهَا وَعَدَسِهَا وَبَصَلِهَا ۖ قَالَ أَتَسْتَبْدِلُونَ ٱلَّذِى هُوَ أَدْنَىٰ بِٱلَّذِى هُوَ خَيْرٌ ۚ ٱهْبِطُوا۟ مِصْرًا فَإِنَّ لَكُم مَّا سَأَلْتُمْ ۗ وَضُرِبَتْ عَلَيْهِمُ ٱلذِّلَّةُ وَٱلْمَسْكَنَةُ وَبَآءُو بِغَضَبٍ مِّنَ ٱللَّهِ ۗ ذَٰلِكَ بِأَنَّهُمْ كَانُوا۟ يَكْفُرُونَ بِـَٔايَٰتِ ٱللَّهِ وَيَقْتُلُونَ ٱلنَّبِيِّـۧنَ بِغَيْرِ ٱلْحَقِّ ۗ ذَٰلِكَ بِمَا عَصَوا۟ وَّكَانُوا۟ يَعْتَدُونَ
- **Arab (Bimas, baca langsung):** وَاِذْ قُلْتُمْ يٰمُوْسٰى لَنْ نَّصْبِرَ عَلٰى طَعَامٍ وَّاحِدٍ فَادْعُ لَنَا رَبَّكَ يُخْرِجْ لَنَا مِمَّا تُنْۢبِتُ الْاَرْضُ مِنْۢ بَقْلِهَا وَقِثَّاۤىِٕهَا وَفُوْمِهَا وَعَدَسِهَا وَبَصَلِهَا ۗ قَالَ اَتَسْتَبْدِلُوْنَ الَّذِيْ هُوَ اَدْنٰى بِالَّذِيْ هُوَ خَيْرٌ ۗ اِهْبِطُوْا مِصْرًا فَاِنَّ لَكُمْ مَّا سَاَلْتُمْ ۗ وَضُرِبَتْ عَلَيْهِمُ الذِّلَّةُ وَالْمَسْكَنَةُ وَبَاۤءُوْ بِغَضَبٍ مِّنَ اللّٰهِ ۗ ذٰلِكَ بِاَنَّهُمْ كَانُوْا يَكْفُرُوْنَ بِاٰيٰتِ اللّٰهِ وَيَقْتُلُوْنَ النَّبِيّٖنَ بِغَيْرِ الْحَقِّ ۗ ذٰلِكَ بِمَا عَصَوْا وَّكَانُوْا يَعْتَدُوْنَ ࣖ
- **Transliterasi (Bimas, SKB 1987):** Wa iż qultum yā mūsā lan naṣbira ‘alā ṭa‘āmiw wāḥidin fad‘u lanā rabbaka yukhrij lanā mimmā tumbitul-arḍu mim baqlihā wa qiṡṡā'ihā wa fūmihā wa ‘adasihā wa baṣalihā, qāla atastabdilūnal-lażī huwa adnā bil-lażī huwa khair(un), ihbiṭū miṣran fa inna lakum mā sa'altum, wa ḍuribat ‘alaihimuż-żillatu wal-maskanatu wa bā'ū bigaḍabim minallāh(i), żālika bi'annahum kānū yakfurūna bi'āyātillāhi wa yaqtulūnan- nabiyyīna bi gairil-ḥaqq(i), żālika bimā ‘aṣaw wa kānū ya‘tadūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** (Ingatlah) ketika kamu berkata, "Wahai Musa, kami tidak tahan hanya (makan) dengan satu macam makanan. Maka, mohonkanlah kepada Tuhanmu untuk kami agar Dia memberi kami apa yang ditumbuhkan bumi, seperti sayur-mayur, mentimun, bawang putih, kacang adas, dan bawang merah." Dia (Musa) menjawab, "Apakah kamu meminta sesuatu yang buruk sebagai ganti dari sesuatu yang baik? Pergilah ke suatu kota. Pasti kamu akan memperoleh apa yang kamu minta." Kemudian, mereka ditimpa kenistaan dan kemiskinan, dan mereka (kembali) mendapat kemurkaan dari Allah. Hal itu (terjadi) karena sesungguhnya mereka selalu mengingkari ayat-ayat Allah dan membunuh para nabi tanpa hak (alasan yang benar). Yang demikian itu ditimpakan karena mereka durhaka dan selalu melampaui batas.
- **Terjemahan Inggris (Saheeh International):** And [recall] when you said, "O Moses, we can never endure one [kind of] food. So call upon your Lord to bring forth for us from the earth its green herbs and its cucumbers and its garlic and its lentils and its onions." [Moses] said, "Would you exchange what is better for what is less? Go into [any] settlement and indeed, you will have what you have asked." And they were covered with humiliation and poverty and returned with anger from Allah [upon them]. That was because they [repeatedly] disbelieved in the signs of Allah and killed the prophets without right. That was because they disobeyed and were [habitually] transgressing.
- **Waqf (Tanzil):** ۖ ×1 (sesudah *wa-baṣalihā*), ۚ ×1 (sesudah *khayr*),
  ۗ ×3 (sesudah *sa'altum*, sesudah *min Allāh*, sesudah *bi-ghayr
  al-ḥaqq*) — total 5, terbanyak pada satu ayat sejauh ini dalam dossier
  Juz 1. Bimas: ۗ ×5 (kelima posisi dinormalkan menjadi ۗ) + 'ain kecil
  U+08D6 penutup ayat (D-35, D-03).
- **Catatan:** ayat terpanjang rentang ini (59 token) dan terpanjang sejauh
  ini dalam dossier Juz 1. Sisipan kurung 2019: "(Ingatlah)", "(makan)",
  "(Musa)" (identifikasi pembicara), "(kembali)", "(terjadi)" ×2,
  "(alasan yang benar)". *Miṣran* bertanwin — 2019 "suatu kota"
  (nakirah); identifikasi dengan Mesir atau bukan diserahkan ke tim tafsir
  dengan label tafsir (D-16). *Fūmihā* diterjemahkan 2019 "bawang putih"
  (Saheeh: "garlic"); identifikasi *fūm* = bawang putih vs gandum adalah
  perdebatan leksikal klasik — DRAF untuk tim morfologi/tafsir (D-16).
  Artefak transliterasi "yaqtulūnan- nabiyyīna" (tanda hubung + spasi)
  pada laman Bimas, kemungkinan artefak jeda baris HTML (D-04).

### §3.2 — QS 2:62

- **Arab (Tanzil Utsmani v1.1):** إِنَّ ٱلَّذِينَ ءَامَنُوا۟ وَٱلَّذِينَ هَادُوا۟ وَٱلنَّصَٰرَىٰ وَٱلصَّٰبِـِٔينَ مَنْ ءَامَنَ بِٱللَّهِ وَٱلْيَوْمِ ٱلْـَٔاخِرِ وَعَمِلَ صَٰلِحًا فَلَهُمْ أَجْرُهُمْ عِندَ رَبِّهِمْ وَلَا خَوْفٌ عَلَيْهِمْ وَلَا هُمْ يَحْزَنُونَ
- **Arab (Bimas, baca langsung):** اِنَّ الَّذِيْنَ اٰمَنُوْا وَالَّذِيْنَ هَادُوْا وَالنَّصٰرٰى وَالصَّابِــِٕيْنَ مَنْ اٰمَنَ بِاللّٰهِ وَالْيَوْمِ الْاٰخِرِ وَعَمِلَ صَالِحًا فَلَهُمْ اَجْرُهُمْ عِنْدَ رَبِّهِمْۚ وَلَا خَوْفٌ عَلَيْهِمْ وَلَا هُمْ يَحْزَنُوْنَ
- **Transliterasi (Bimas, SKB 1987):** Innal-lażīna āmanū wal-lażīna hādū wan-naṣārā waṣ-ṣābi'īna man āmana billāhi wal- yaumil-ākhiri wa ‘amila ṣāliḥan fa lahum ajruhum ‘inda rabbihim, wa lā khaufun ‘alaihim wa lā hum yaḥzanūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Sesungguhnya orang-orang yang beriman, orang-orang Yahudi, orang-orang Nasrani, dan orang-orang Sabiin,²⁹⁾ siapa saja (di antara mereka) yang beriman kepada Allah dan hari Akhir serta melakukan kebajikan (pasti) mendapat pahala dari Tuhannya, tidak ada rasa takut yang menimpa mereka dan mereka pun tidak bersedih hati.³⁰⁾
- **Terjemahan Inggris (Saheeh International):** Indeed, those who believed and those who were Jews or Christians or Sabeans [before Prophet Muhammad] - those [among them] who believed in Allah and the Last Day and did righteousness - will have their reward with their Lord, and no fear will there be concerning them, nor will they grieve.
- **Waqf:** tidak ada tanda waqf (Tanzil). Bimas menambah ۚ ×1 sesudah
  *rabbihim* (D-03).
- **Catatan kaki Bimas (baca langsung dari JSON laman, teks penjelas —
  bukan terjemahan):** **no. 29** (penanda menempel sesudah "Sabiin,"):
  "Sabiin adalah umat terdahulu yang percaya kepada Tuhan Yang Maha Esa,
  tetapi tidak memeluk agama tertentu." **no. 30** (penanda di akhir ayat):
  "Ayat ini merupakan ketentuan umum bagi setiap umat pada masa mereka
  masing-masing. Misalnya, umat Yahudi pada masa Nabi Musa a.s. dan umat
  Nasrani pada masa Nabi Isa a.s." Penomoran melanjutkan no. 28 pada 2:57,
  sesuai prediksi dossier 2:56–60 (D-31). Sisipan kurung 2019:
  "(di antara mereka)", "(pasti)". Artefak transliterasi "wal- yaumil-ākhiri"
  (tanda hubung + spasi) pada laman Bimas (D-04). Ayat ini sensitif secara
  teologis (Sabi'in) — tim tafsir wajib menyajikan pluralitas pendapat
  berlabel sumber, bukan satu keputusan AI.

### §3.3 — QS 2:63

- **Arab (Tanzil Utsmani v1.1):** وَإِذْ أَخَذْنَا مِيثَٰقَكُمْ وَرَفَعْنَا فَوْقَكُمُ ٱلطُّورَ خُذُوا۟ مَآ ءَاتَيْنَٰكُم بِقُوَّةٍ وَٱذْكُرُوا۟ مَا فِيهِ لَعَلَّكُمْ تَتَّقُونَ
- **Arab (Bimas, baca langsung):** وَاِذْ اَخَذْنَا مِيْثَاقَكُمْ وَرَفَعْنَا فَوْقَكُمُ الطُّوْرَۗ خُذُوْا مَآ اٰتَيْنٰكُمْ بِقُوَّةٍ وَّاذْكُرُوْا مَا فِيْهِ لَعَلَّكُمْ تَتَّقُوْنَ
- **Transliterasi (Bimas, SKB 1987):** Wa iż akhażnā mīṡāqakum wa rafa‘nā fauqakumuṭ-ṭūr(a), khużū mā ātainākum biquwwatiw ważkurū mā fīhi la‘allakum tattaqūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** (Ingatlah) ketika Kami mengambil janjimu dan Kami angkat gunung (Sinai) di atasmu (seraya berfirman), "Pegang teguhlah apa yang telah Kami berikan kepadamu dan ingatlah apa yang ada di dalamnya agar kamu bertakwa."
- **Terjemahan Inggris (Saheeh International):** And [recall] when We took your covenant, [O Children of Israel, to abide by the Torah] and We raised over you the mount, [saying], "Take what We have given you with determination and remember what is in it that perhaps you may become righteous."
- **Waqf:** tidak ada tanda waqf (Tanzil). Bimas menambah ۗ ×1 sesudah
  *aṭ-ṭūr* (D-03).
- **Catatan:** sisipan kurung 2019: "(Ingatlah)", "(Sinai)",
  "(seraya berfirman)". Bandingkan 7:171 dan 2:93 (§3.6): ekor perintah
  *khużū … tattaqūn* identik dengan 7:171, pembuka identik dengan 2:93
  sampai "wa-".

### §3.4 — QS 2:64

- **Arab (Tanzil Utsmani v1.1):** ثُمَّ تَوَلَّيْتُم مِّنۢ بَعْدِ ذَٰلِكَ ۖ فَلَوْلَا فَضْلُ ٱللَّهِ عَلَيْكُمْ وَرَحْمَتُهُۥ لَكُنتُم مِّنَ ٱلْخَٰسِرِينَ
- **Arab (Bimas, baca langsung):** ثُمَّ تَوَلَّيْتُمْ مِّنْۢ بَعْدِ ذٰلِكَ  فَلَوْلَا فَضْلُ اللّٰهِ عَلَيْكُمْ وَرَحْمَتُهٗ لَكُنْتُمْ مِّنَ الْخٰسِرِيْنَ
- **Transliterasi (Bimas, SKB 1987):** Ṡumma tawallaitum mim ba‘di żālika falau lā faḍlullāhi ‘alaikum wa raḥmatuhū lakuntum minal-khāsirīn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Setelah itu, kamu berpaling. Maka, seandainya bukan karena karunia Allah dan rahmat-Nya kepadamu, pasti kamu termasuk orang yang rugi.
- **Terjemahan Inggris (Saheeh International):** Then you turned away after that. And if not for the favor of Allah upon you and His mercy, you would have been among the losers.
- **Waqf:** ۖ ×1 (Tanzil, sesudah *dhālika*). Bimas: **tidak ada** tanda
  waqf — pada laman Bimas posisi itu hanya spasi ganda (D-03).
- **Catatan:** tidak ada sisipan kurung pada terjemahan 2019 ayat ini.
  *Falau lā* ditulis Bimas sebagai dua kata ("falau lā faḍlullāhi").
  Ṣilah wāw kecil U+06E5 satu-satunya pada rentang ini melekat pada
  *wa-raḥmatuhū*.

### §3.5 — QS 2:65

- **Arab (Tanzil Utsmani v1.1):** وَلَقَدْ عَلِمْتُمُ ٱلَّذِينَ ٱعْتَدَوْا۟ مِنكُمْ فِى ٱلسَّبْتِ فَقُلْنَا لَهُمْ كُونُوا۟ قِرَدَةً خَٰسِـِٔينَ
- **Arab (Bimas, baca langsung):** وَلَقَدْ عَلِمْتُمُ الَّذِيْنَ اعْتَدَوْا مِنْكُمْ فِى السَّبْتِ فَقُلْنَا لَهُمْ كُوْنُوْا قِرَدَةً خٰسِـِٕيْنَ
- **Transliterasi (Bimas, SKB 1987):** Wa laqad ‘alimtumul-lażīna‘tadau minkum fis-sabti faqulnā lahum kūnū qiradatan khāsi'īn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Sungguh, kamu benar-benar telah mengetahui orang-orang yang melakukan pelanggaran di antara kamu pada hari Sabat, lalu Kami katakan kepada mereka, "Jadilah kamu kera yang hina!"
- **Terjemahan Inggris (Saheeh International):** And you had already known about those who transgressed among you concerning the sabbath, and We said to them, "Be apes, despised."
- **Waqf:** tidak ada tanda waqf (Tanzil maupun Bimas).
- **Catatan:** tidak ada sisipan kurung pada terjemahan 2019 ayat ini.
  Bandingkan 7:166 (§3.6): ekor *qulnā lahum kūnū qiradatan khāsi'īn*
  identik; pembuka berbeda (2:65 *wa-laqad ʿalimtum … fī as-sabt*,
  7:166 *fa-lammā ʿataw ʿan mā nuhū ʿanhu* — akar pelanggaran berbeda:
  ʿ-d-w vs ʿ-t-w). Transliterasi Bimas "‘alimtumul-lażīna‘tadau"
  tanpa spasi/tanda hubung antara *lażīna* dan *ʿtadau* (elisi
  antar-kata; kemungkinan artefak jeda baris pada laman Bimas, D-04).

### §3.6 — Paralelisme lintas-surah (sudah diperiksa kata-per-kata dari berkas Tanzil)

- **2:62 vs 5:69.** Pembuka identik sampai *wa-alladhīna hādū*, lalu
  urutan dan iʿrab berbeda: 2:62 *wa-an-Naṣārā wa-aṣ-Ṣābi'īn* (Naṣārā
  dulu, *aṣ-ṣābi'īn* manṣūb/majrūr) vs 5:69 *wa-aṣ-Ṣābi'ūn
  wa-an-Naṣārā* (Ṣābi'ūn dulu, marfūʿ). Tengah identik: *man āmana
  bi-Allāhi wa-al-yawm al-ākhir wa-ʿamila ṣāliḥan*. Penutup: 2:62
  memakai *fa-lahum ajruhum ʿinda rabbihim wa-lā khawfun ʿalayhim
  wa-lā hum yaḥzanūn*, sedangkan 5:69 langsung *fa-lā khawfun
  ʿalayhim wa-lā hum yaḥzanūn* (tanpa klausa pahala). Ekor yang sama
  persis 45 karakter: *َلَا خَوْفٌ عَلَيْهِمْ وَلَا هُمْ يَحْزَنُونَ*
  (dari *lā khawfun* — 2:62 *wa-lā*, 5:69 *fa-lā*). **22:17** adalah
  ayat ketiga yang menyebut Sabi'in: *inna alladhīna āmanū
  wa-alladhīna hādū wa-aṣ-ṣābi'īn wa-an-Naṣārā wa-al-Majūs
  wa-alladhīna ashrakū inna Allāha yafṣilu baynahum yawm
  al-qiyāmah* — urutan ketiga lagi (Ṣābi'īn sebelum Naṣārā, seperti
  5:69) dan kelanjutan berbeda sama sekali (pemisahan di hari kiamat,
  bukan janji pahala). Konsekuensi: jangan samakan ketiga ayat ini;
  tafsir 2:62 wajib menulis perbedaan urutan, iʿrab *ṣābi'īn/ṣābi'ūn*,
  dan ada/tidaknya klausa *falahum ajruhum* (D-21).
- **2:63 vs 7:171.** Ekor **identik byte-per-byte 83 karakter**:
  *خُذُوا۟ مَآ ءَاتَيْنَٰكُم بِقُوَّةٍ وَٱذْكُرُوا۟ مَا فِيهِ لَعَلَّكُمْ تَتَّقُونَ*
  (*khużū mā ātaynākum bi-quwwatin wa-udhkurū mā fīhi laʿallakum
  tattaqūn*). Pembuka berbeda: 2:63 *wa-idh akhadhnā mīthāqakum
  wa-rafaʿnā fawqakum aṭ-ṭūr* (Kami mengambil perjanjianmu dan mengangkat
  gunung/Ṭūr di atasmu) vs 7:171 *۞ wa-idh nataqnā al-jabala fawqahum
  ka-annahu ẓullatun wa-ẓannū annahu wāqiʿun bihim* (Kami mengguncang
  gunung di atas mereka seakan naungan, mereka mengira gunung itu akan
  menimpa mereka; 7:171 dibuka tanda rub' ۞). 2:63 memakai *aṭ-ṭūr*
  (nama gunung), 7:171 memakai *al-jabal* (gunung generik).
- **2:63 vs 2:93 (paralel dalam surah).** Pembuka **identik sampai
  "wa-"** sebelum kata perintah kedua: *wa-idh akhadhnā mīthāqakum
  wa-rafaʿnā fawqakumu aṭ-ṭūr khużū mā ātaynākum bi-quwwatin wa-*,
  lalu 2:63 melanjutkan *udhkurū mā fīhi laʿallakum tattaqūn*
  (ingatlah isinya agar bertakwa) sedangkan 2:93 melanjutkan
  *ismaʿū — qālū samiʿnā wa-ʿaṣaynā…* (dengarkanlah — mereka menjawab
  "kami dengar dan kami durhaka"). Dua respons berlawanan atas pembuka
  yang sama; jangan jadikan 2:93 sebagai kelanjutan 2:63.
- **2:65 vs 7:166.** Ekor **identik byte-per-byte 44 karakter**:
  *قُلْنَا لَهُمْ كُونُوا۟ قِرَدَةً خَٰسِـِٔينَ* (*qulnā lahum kūnū
  qiradatan khāsi'īn*). Pembuka berbeda: 2:65 *wa-laqad ʿalimtum
  alladhīna ʿtadaw minkum fī as-sabt* (sungguh kamu telah mengetahui
  orang-orang yang melanggar di antaramu pada hari Sabat) vs 7:166
  *fa-lammā ʿataw ʿan mā nuhū ʿanhu* (ketika mereka melampaui batas
  terhadap apa yang dilarang bagi mereka). Akar pelanggaran berbeda:
  2:65 ʿ-d-w (*iʿtadā*) vs 7:166 ʿ-t-w (*ʿatā*); dan 2:65 menyebut
  *as-sabt* secara eksplisit, 7:166 tidak. Jangan samakan kedua akar
  itu (D-21).
- **2:61 vs 3:112.** Tiga unsur yang sama dalam urutan berbeda:
  2:61 *wa-ḍuribat ʿalayhim adh-dhillatu wa-al-maskanatu wa-bā'ū
  bi-ghaḍabin min Allāh* (ditimpakan kehinaan dan kemiskinan, mereka
  kembali dengan kemurkaan Allah) vs 3:112 *ḍuribat ʿalayhim
  adh-dhillatu ayna mā thuqifū illā bi-ḥablin min Allāhi wa-ḥablin
  min an-nās wa-bā'ū bi-ghaḍabin min Allāhi wa-ḍuribat ʿalayhim
  al-maskanah* (kehinaan — dengan sisipan pengecualian *ḥabl Allāh*
  dan *ḥabl an-nās* — lalu kemurkaan, lalu kemiskinan dipisah).
  Tengah identik: *dhālika bi-annahum kānū yakfurūna bi-āyāt
  Allāhi wa-yaqtulūn* — lalu 2:61 *an-nabiyyīn bi-ghayr al-ḥaqq*
  vs 3:112 *al-anbiyā' bi-ghayr ḥaqq* (jamak *nabī* vs *anbiyā'*,
  *al-ḥaqq* definit vs *ḥaqq* nakirah). Penutup **identik
  byte-per-byte 46 karakter**: *ذَٰلِكَ بِمَا عَصَوا۟ وَّكَانُوا۟ يَعْتَدُونَ*.
  Konsekuensi: tafsir 2:61 wajib merujuk 3:112 dan menulis perbedaan
  urutan serta bentuk jamak itu; jangan jadikan 3:112 sebagai "tafsir"
  2:61 tanpa label perbandingan antar-surah (D-21).

### §3.7 — Perbedaan redaksi terjemahan Indonesia antar sumber

Tiga redaksi terbukti beredar untuk rentang ini (D-05). **Redaksi lama
(pra-2019)** — AlQuranCloud `id.indonesian`, diambil langsung
2026-11-30 (per ayat):

- 2:61: "Dan (ingatlah), ketika kamu berkata: "Hai Musa, kami tidak bisa sabar (tahan) dengan satu macam makanan saja. Sebab itu mohonkanlah untuk kami kepada Tuhanmu, agar Dia mengeluarkan bagi kami dari apa yang ditumbuhkan bumi, yaitu sayur-mayurnya, ketimunnya, bawang putihnya, kacang adasnya, dan bawang merahnya". Musa berkata: "Maukah kamu mengambil yang rendah sebagai pengganti yang lebih baik? Pergilah kamu ke suatu kota, pasti kamu memperoleh apa yang kamu minta". Lalu ditimpahkanlah kepada mereka nista dan kehinaan, serta mereka mendapat kemurkaan dari Allah. Hal itu (terjadi) karena mereka selalu mengingkari ayat-ayat Allah dan membunuh para Nabi yang memang tidak dibenarkan. Demikian itu (terjadi) karena mereka selalu berbuat durhaka dan melampaui batas."
- 2:62: "Sesungguhnya orang-orang mukmin, orang-orang Yahudi, orang-orang Nasrani dan orang-orang Shabiin, siapa saja diantara mereka yang benar-benar beriman kepada Allah, hari kemudian dan beramal saleh, mereka akan menerima pahala dari Tuhan mereka, tidak ada kekhawatiran kepada mereka, dan tidak (pula) mereka bersedih hati."
- 2:63: "Dan (ingatlah), ketika Kami mengambil janji dari kamu dan Kami angkatkan gunung (Thursina) di atasmu (seraya Kami berfirman): "Peganglah teguh-teguh apa yang Kami berikan kepadamu dan ingatlah selalu apa yang ada didalamnya, agar kamu bertakwa"."
- 2:64: "Kemudian kamu berpaling setelah (adanya perjanjian) itu, maka kalau tidak ada karunia Allah dan rahmat-Nya atasmu, niscaya kamu tergolong orang yang rugi."
- 2:65: "Dan sesungguhnya telah kamu ketahui orang-orang yang melanggar diantaramu pada hari Sabtu, lalu Kami berfirman kepada mereka: "Jadilah kamu kera yang hina"."

**Redaksi 2019** (Bimas baca langsung, §3.1–§3.5) berbeda dari redaksi lama
pada kelima ayat, antara lain: "Hai Musa" → "Wahai Musa"; "tidak bisa
sabar (tahan)" → "tidak tahan"; "keluarkan bagi kami" → "memberi kami";
"sayur-mayurnya, ketimunnya, bawang putihnya, kacang adasnya, dan bawang
merahnya" → "sayur-mayur, mentimun, bawang putih, kacang adas, dan bawang
merah"; "Maukah kamu mengambil yang rendah sebagai pengganti yang lebih
baik?" → "Apakah kamu meminta sesuatu yang buruk sebagai ganti dari
sesuatu yang baik?"; "Pergilah kamu" → "Pergilah"; "Lalu ditimpahkanlah
kepada mereka nista dan kehinaan" → "Kemudian, mereka ditimpa kenistaan
dan kemiskinan"; "membunuh para Nabi yang memang tidak dibenarkan" →
"membunuh para nabi tanpa hak (alasan yang benar)"; "Demikian itu
(terjadi) karena mereka selalu berbuat durhaka" → "Yang demikian itu
ditimpakan karena mereka durhaka dan selalu melampaui batas" (2:61);
"orang-orang mukmin" → "orang-orang yang beriman"; "Shabiin" → "Sabiin";
"hari kemudian" → "hari Akhir"; "beramal saleh" → "melakukan kebajikan";
"tidak ada kekhawatiran kepada mereka" → "tidak ada rasa takut yang
menimpa mereka"; "tidak (pula) mereka bersedih hati" → "mereka pun tidak
bersedih hati" (2:62); "(Thursina)" → "(Sinai)"; "janji dari kamu" →
"janjimu"; "Kami angkatkan" → "Kami angkat"; "Peganglah teguh-teguh" →
"Pegang teguhlah"; "ingatlah selalu" → "ingatlah"; "didalamnya" →
"di dalamnya" (2:63); "(adanya perjanjian)" dihapus; "kalau tidak ada" →
"seandainya bukan karena"; "atasmu" → "kepadamu"; "niscaya kamu tergolong"
→ "pasti kamu termasuk" (2:64); "melanggar diantaramu" → "melakukan
pelanggaran di antara kamu"; "hari Sabtu" → "hari Sabat"; "Kami berfirman"
→ "Kami katakan" (2:65).

**Varian B — Quran.com API resource 33 (redaksi ketiga, BUKAN 2019 dan
bukan redaksi lama; jangan sebut "2019")** — berbeda dari 2019 pada
kelima ayat; pola sistematisnya (pembuka "Dan", "Kami ampuni/turunkan" vs
"Kami mengampuni/menurunkan", "diantara" tanpa spasi, "hari akhir" huruf
kecil) berlaku sebagai alat uji: redaksi yang memakai pola itu bukan 2019:

- 2:61 — 2019: "(Ingatlah) ketika kamu berkata, "Wahai Musa, kami tidak tahan hanya (makan) dengan satu macam makanan. Maka, mohonkanlah kepada Tuhanmu untuk kami, agar Dia memberi kami apa yang ditumbuhkan bumi, seperti sayur-mayur, mentimun, bawang putih, kacang adas, dan bawang merah." Dia (Musa) menjawab, … "Hal itu (terjadi) karena sesungguhnya mereka selalu mengingkari ayat-ayat Allah … Yang demikian itu ditimpakan karena mereka durhaka dan selalu melampaui batas."" vs resource 33: "Dan (ingatlah), ketika kamu berkata, "Wahai Musa! Kami tidak tahan hanya (makan) dengan satu macam makanan saja, maka mohonkanlah kepada Tuhanmu untuk kami, agar Dia memberi kami apa yang ditumbuhkan bumi, seperti: sayur-mayur, mentimun, bawang putih, kacang adas dan bawang merah." Dia (Musa) menjawab, … "Hal itu (terjadi) karena mereka mengingkari ayat-ayat Allah … Yang demikian itu karena mereka durhaka dan melampaui batas."" Perbedaan: "Wahai Musa," (2019) vs "Wahai Musa!" (res 33, tanda seru); "saja" dipertahankan res 33 (warisan lama) padahal 2019 menghapusnya; "seperti:" bertitik dua pada res 33; "sesungguhnya" dan "selalu" (dua kali) dihapus res 33; "ditimpakan" dihapus res 33.
- 2:62 — 2019: "Sesungguhnya orang-orang yang beriman, orang-orang Yahudi, orang-orang Nasrani, dan orang-orang Sabiin,²⁹⁾ siapa saja (di antara mereka) yang beriman kepada Allah dan hari Akhir serta melakukan kebajikan (pasti) mendapat pahala dari Tuhannya, tidak ada rasa takut yang menimpa mereka dan mereka pun tidak bersedih hati.³⁰⁾" vs resource 33: "Sesungguhnya orang-orang yang beriman, orang-orang Yahudi, orang-orang Nasrani dan orang-orang ṣābiīn,¹ siapa saja (diantara mereka) yang beriman kepada Allah dan hari akhir, dan melakukan kebajikan, mereka mendapat pahala dari Tuhannya, tidak ada rasa takut pada mereka, dan mereka tidak bersedih hati." Perbedaan: "Sabiin" (2019) vs "ṣābiīn" transliterasi (res 33) + catatan kaki ¹ yang isinya belum terambil (D-46); "(di antara mereka)" vs "(diantara mereka)"; "hari Akhir" vs "hari akhir"; "(pasti) mendapat pahala" vs "mereka mendapat pahala"; "tidak ada rasa takut yang menimpa mereka" vs "tidak ada rasa takut pada mereka"; "mereka pun tidak bersedih hati" vs "mereka tidak bersedih hati".
- 2:63 — 2019: "(Ingatlah) ketika Kami mengambil janjimu dan Kami angkat gunung (Sinai) di atasmu (seraya berfirman), "Pegang teguhlah apa yang telah Kami berikan kepadamu dan ingatlah apa yang ada di dalamnya agar kamu bertakwa."" vs resource 33: "Dan (ingatlah) ketika Kami mengambil janji kamu dan Kami angkat gunung (Sinai) di atasmu (seraya berfirman), "Pegang teguhlah apa yang telah Kami berikan kepadamu dan ingatlah apa yang ada di dalamnya, agar kamu bertakwa."" Perbedaan: hanya "janjimu" vs "janji kamu", pembuka "Dan", dan koma sebelum "agar" pada res 33 — redaksi 2:63 paling dekat antara 2019 dan res 33. **Koreksi koordinator atas D-45 berkas validasi:** berkas validasi menyatakan 2:63 resource 33 "identik kata-per-kata" dengan 2019; kutipan yang sama dalam berkas itu sendiri menunjukkan tiga perbedaan di atas — maka klaim "identik" itu dikoreksi: 2:63 adalah ayat yang paling dekat antar kedua redaksi, tetapi **tidak identik** (lihat D-45 dan §9.1 butir 5).
- 2:64 — 2019: "Setelah itu, kamu berpaling. Maka, seandainya bukan karena karunia Allah dan rahmat-Nya kepadamu, pasti kamu termasuk orang yang rugi." vs resource 33: "Kemudian setelah itu kamu berpaling. Maka sekiranya bukan karena karunia Allah dan rahmat-Nya kepadamu, pasti kamu termasuk orang yang rugi." Perbedaan: "Setelah itu," vs "Kemudian setelah itu"; "seandainya" vs "sekiranya"; "Maka," vs "Maka" (tanpa koma).
- 2:65 — 2019: "Sungguh, kamu benar-benar telah mengetahui orang-orang yang melakukan pelanggaran di antara kamu pada hari Sabat, lalu Kami katakan kepada mereka, "Jadilah kamu kera yang hina!"" vs resource 33: "Dan sungguh, kamu telah mengetahui orang-orang yang melakukan pelanggaran di antara kamu pada hari Sabat,¹ lalu Kami katakan kepada mereka, "Jadilah kamu kera yang hina!"²" Perbedaan: res 33 mempertahankan "Dan" pembuka (warisan lama) dan menghapus "benar-benar"; plus catatan kaki ¹ dan ² yang isinya belum terambil (D-46).

**Saheeh International — AlQuranCloud `en.sahih` vs Quran.com resource 20:**
identik kata-per-kata pada kelima ayat kecuali: Quran.com memakai "Allāh"
bermacron (2:61 ×2, 2:64 ×1) sedangkan AlQuranCloud "Allah"; Quran.com
2:62 menambahkan "(ﷺ)" pada "[before Prophet Muḥammad (ﷺ)]" (AlQuranCloud:
"[before Prophet Muhammad]") dan catatan kaki ¹ (isi belum terambil,
D-46); selebihnya identik, termasuk sisipan kurung "[recall]", "[kind
of]", "[any]", "[upon them]", "[repeatedly]", "[habitually]",
"[O Children of Israel, to abide by the Torah]", "[saying]" (D-05).

## §4 — Anotasi kata (morfologi)

Sumber: Quranic Arabic Corpus Leeds (QAC), halaman word-by-word 2:61–65
(terbuka tanpa 429 pada 2026-11-30), disilang-cek Quran.com API v4.
Kolom Arab pada tabel-tabel §4.2–§4.6 mengikuti tampilan QAC/Quran.com
dan **bukan** kolom Arab Tanzil yang otoritatif (§3); transliterasi tabel
memakai gaya QAC, bukan SKB 1987 (M-11 → D-04). Penetapan akar mengikuti
konvensi dossier sebelumnya: nama diri tanpa akar dihitung sebagai
kategori sendiri; *Allāh* dihitung berkonten berakar DRAF (lihat §9.1
butir 1–2 untuk varian penghitungan validasi).

### §4.1 — Hitungan token

| Ayat | QAC | Quran.com API v4* | Tanzil (pisah-spasi minus penanda) | Selisih |
|---|---|---|---|---|
| 2:61 | 59 | 59 | 59 | 0 |
| 2:62 | 24 | 24 | 24 | 0 |
| 2:63 | 15 | 15 | 15 | 0 |
| 2:64 | 13 | 13 | 13 | 0 |
| 2:65 | 12 | 12 | 12 | 0 |
| **Total** | **123** | **123** | **123** | **0** |

\* API v4 mengembalikan 60/25/16/14/13 "words" mentah karena penanda akhir
ayat (٦١…٦٥) ikut terhitung sebagai satu word; dikurangi penanda itu =
59/24/15/13/12, cocok dengan QAC. Hitungan pisah-spasi dari berkas
Tanzil (termasuk token penanda yang berdiri sendiri): 2:61 = 64, 2:62 = 24,
2:63 = 15, 2:64 = 14, 2:65 = 12; total 129. Tanpa token penanda (ۖ/ۗ/ۚ):
2:61 = 59, 2:62 = 24, 2:63 = 15, 2:64 = 13, 2:65 = 12; **total 123** —
sama persis dengan QAC dan Quran.com. Tidak ada selisih segmentasi jenis
*yā ayyuhā* (2:21), *yā Ādamu* (2:33/2:35), atau pemisahan prefiks (2:40)
pada kelima ayat ini. **2:61 (59 token) adalah ayat terpanjang sejauh
ini** dalam pekerjaan dossier Juz 1 (sebelumnya 2:60 dengan 28 token).
**Bayna.co belum terverifikasi** pada rentang ini (D-33).

Komposisi: **73 token berkonten + 47 token fungsi tanpa akar + 3 nama
diri** (*Mūsā*, *an-naṣārā*, *aṣ-ṣābi'īn*) = 123. Per ayat: 2:61: 38 +
20 + 1 = 59; 2:62: 12 + 10 + 2 = 24; 2:63: 9 + 6 + 0 = 15; 2:64: 7 + 6 +
0 = 13; 2:65: 7 + 5 + 0 = 12.

### §4.2 — QS 2:61 (59 token; 38 berkonten + 20 fungsi + 1 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَإِذْ | wa-idh | 2:61:1 | — (wāw + ẓarf zamān) | dan (ingatlah) ketika (QAC: CONJ di sini, REM di 2:63:1 — D-15) | fungsi, tanpa akar |
| قُلْتُمْ | qul'tum | 2:61:2 | q-w-l | kamu berkata (māḍī bentuk I, 2mp) | TERVALIDASI |
| يَٰمُوسَىٰ | yāmūsā | 2:61:3 | — (nama diri) | wahai Musa (VOC + PN marfūʿ; mamnūʿ min aṣ-ṣarf, ḍammah muqaddarah; satu token) | nama diri, tanpa akar |
| لَن | lan | 2:61:4 | — (ḥarf naṣb/nafy) | tidak akan (menetapkan manṣūb pada *naṣbira*) | fungsi, tanpa akar |
| نَّصْبِرَ | naṣbira | 2:61:5 | ṣ-b-r | kami bersabar (muḍāriʿ manṣūb 1pl sesudah *lan*) | TERVALIDASI |
| عَلَىٰ | ʿalā | 2:61:6 | — (ḥarf jarr) | atas (mutaʿalliq *naṣbira*) | fungsi, tanpa akar |
| طَعَامٍ | ṭaʿāmin | 2:61:7 | ṭ-ʿ-m | makanan (nakirah, majrūr sesudah *ʿalā*) | TERVALIDASI |
| وَٰحِدٍ | wāḥidin | 2:61:8 | w-ḥ-d | satu (macam) (ṣifah *ṭaʿām*, majrūr) | TERVALIDASI |
| فَٱدْعُ | fa-ud'ʿu | 2:61:9 | d-ʿ-w | maka mohonlah/berdoalah (perintah bentuk I, 2ms; fā' isti'nāfiyyah) | TERVALIDASI |
| لَنَا | lanā | 2:61:10 | — (lām + ḍamīr) | untuk kami (mutaʿalliq *udʿu*) | fungsi, tanpa akar |
| رَبَّكَ | rabbaka | 2:61:11 | r-b-b | Tuhanmu (manṣūb; mafʿūl bih *udʿu*; + ḍamīr 2ms) | TERVALIDASI |
| يُخْرِجْ | yukh'rij | 2:61:12 | kh-r-j | agar Dia mengeluarkan (muḍāriʿ bentuk IV, majzūm 3ms; jawāb al-ṭalab sesudah perintah *udʿu*) | TERVALIDASI |
| لَنَا | lanā | 2:61:13 | — (lām + ḍamīr) | bagi kami (mutaʿalliq *yukhrij*) | fungsi, tanpa akar |
| مِمَّا | mimmā | 2:61:14 | — (min + mā mawṣūl) | dari apa (yang) (jār-majrūr; mafʿūl bih kedua *yukhrij*) | fungsi, tanpa akar |
| تُنۢبِتُ | tunbitu | 2:61:15 | n-b-t | (bumi) menumbuhkan (muḍāriʿ bentuk IV, 3fs; ṣilah *mā*) | TERVALIDASI |
| ٱلْأَرْضُ | l-arḍu | 2:61:16 | ʾ-r-ḍ | bumi (marfūʿ; fāʿil *tunbitu*) | TERVALIDASI |
| مِنۢ | min | 2:61:17 | — (ḥarf jarr) | dari (bagian dari *min baqlihā…*) | fungsi, tanpa akar |
| بَقْلِهَا | baqlihā | 2:61:18 | b-q-l | sayur-mayurnya (majrūr sesudah *min*; + ḍamīr 3fs merujuk *al-arḍ*) | TERVALIDASI |
| وَقِثَّآئِهَا | waqithāihā | 2:61:19 | q-th-ʾ | dan mentimunnya (maʿṭūf pada *baqlihā*; + ḍamīr 3fs) | TERVALIDASI |
| وَفُومِهَا | wafūmihā | 2:61:20 | f-w-m | dan bawang putihnya (maʿṭūf; + ḍamīr 3fs) | TERVALIDASI |
| وَعَدَسِهَا | waʿadasihā | 2:61:21 | ʿ-d-s | dan kacang adasnya (maʿṭūf; + ḍamīr 3fs) | TERVALIDASI |
| وَبَصَلِهَا | wabaṣalihā | 2:61:22 | b-ṣ-l | dan bawang merahnya (maʿṭūf; + ḍamīr 3fs) | TERVALIDASI |
| قَالَ | qāla | 2:61:23 | q-w-l | (Musa) berkata (māḍī bentuk I, 3ms; akar sama dengan *qultum* 2:61:2) | TERVALIDASI |
| أَتَسْتَبْدِلُونَ | atastabdilūna | 2:61:24 | b-d-l | apakah kamu mengganti (muḍāriʿ bentuk X, marfūʿ 2mp; hamzah istifhām) | TERVALIDASI |
| ٱلَّذِى | alladhī | 2:61:25 | — (ism mawṣūl) | yang (relatif maskulin tunggal; mafʿūl bih *tastabdilūna*) | fungsi, tanpa akar |
| هُوَ | huwa | 2:61:26 | — (ḍamīr munfaṣil) | ia (mubtada' — *huwa adnā*) | fungsi, tanpa akar |
| أَدْنَىٰ | adnā | 2:61:27 | d-n-w | lebih rendah (ism tafḍīl, marfūʿ; khabar *huwa*) | TERVALIDASI |
| بِٱلَّذِى | bi-alladhī | 2:61:28 | — (bi + ism mawṣūl) | dengan yang (jār-majrūr; mutaʿalliq *tastabdilūna*) | fungsi, tanpa akar |
| هُوَ | huwa | 2:61:29 | — (ḍamīr munfaṣil) | ia (mubtada' — *huwa khayr*) | fungsi, tanpa akar |
| خَيْرٌ | khayrun | 2:61:30 | kh-y-r | lebih baik (ism tafḍīl, marfūʿ; khabar *huwa*) | TERVALIDASI |
| ٱهْبِطُوا۟ | ih'biṭū | 2:61:31 | h-b-ṭ | turunlah/pergilah kalian (perintah bentuk I, 2mp) | TERVALIDASI |
| مِصْرًا | miṣ'ran | 2:61:32 | m-ṣ-r | (ke) suatu kota (nakirah, manṣūb; mafʿūl bih *ihbiṭū* — tanwīn menandakan nakirah, lihat D-06) | TERVALIDASI |
| فَإِنَّ | fa-inna | 2:61:33 | — (fā' + inna) | maka sesungguhnya (fā' isti'nāfiyyah + ḥarf naṣb) | fungsi, tanpa akar |
| لَكُم | lakum | 2:61:34 | — (lām + ḍamīr) | bagi kamu (khabar *inna* muqaddam) | fungsi, tanpa akar |
| مَّا | mā | 2:61:35 | — (ism mawṣūl) | apa (yang) (ism *inna* mu'akhkhar) | fungsi, tanpa akar |
| سَأَلْتُمْ | sa-altum | 2:61:36 | s-ʾ-l | kamu minta (māḍī bentuk I, 2mp; ṣilah *mā*) | TERVALIDASI |
| وَضُرِبَتْ | waḍuribat | 2:61:37 | ḍ-r-b | dan ditimpakan (māḍī mabnī li-l-majhūl, 3fs; wāw isti'nāfiyyah) | TERVALIDASI |
| عَلَيْهِمُ | ʿalayhimu | 2:61:38 | — (ʿalā + ḍamīr) | atas mereka (mutaʿalliq *ḍuribat*) | fungsi, tanpa akar |
| ٱلذِّلَّةُ | l-dhilatu | 2:61:39 | dh-l-l | kehinaan (marfūʿ; nā'ib al-fāʿil *ḍuribat*) | TERVALIDASI |
| وَٱلْمَسْكَنَةُ | wal-maskanatu | 2:61:40 | s-k-n | dan kemiskinan/kenistaan (maʿṭūf pada *adh-dhillah*, marfūʿ) | TERVALIDASI |
| وَبَآءُو | wabāū | 2:61:41 | b-w-ʾ | dan mereka kembali (dengan membawa) (māḍī bentuk I, 3mp) | TERVALIDASI |
| بِغَضَبٍ | bighaḍabin | 2:61:42 | gh-ḍ-b | dengan kemurkaan (jār-majrūr; mutaʿalliq *bā'ū*) | TERVALIDASI |
| مِّنَ | mina | 2:61:43 | — (ḥarf jarr) | dari (bagian dari *mina llāhi*) | fungsi, tanpa akar |
| ٱللَّهِ | l-lahi | 2:61:44 | a-l-h | Allah (majrūr; muḍāf ilayh *ghaḍab*) | **DRAF** (akar diperdebatkan, §4.7) |
| ذَٰلِكَ | dhālika | 2:61:45 | — (ism isyārah) | demikian itu (mubtada' — *dhālika bi-annahum…*) | fungsi, tanpa akar |
| بِأَنَّهُمْ | bi-annahum | 2:61:46 | — (bi + anna + ḍamīr) | karena sesungguhnya mereka (jār-majrūr; khabar *dhālika*) | fungsi, tanpa akar |
| كَانُوا۟ | kānū | 2:61:47 | k-w-n | mereka adalah (māḍī 3mp; khabar *anna*) | TERVALIDASI |
| يَكْفُرُونَ | yakfurūna | 2:61:48 | k-f-r | mereka mengingkari (muḍāriʿ marfūʿ 3mp; khabar *kāna*) | TERVALIDASI |
| بِـَٔايَٰتِ | biāyāti | 2:61:49 | ʾ-y-y | dengan ayat-ayat (jamak *āyah*, majrūr sesudah *bi*; mutaʿalliq *yakfurūna*) | TERVALIDASI |
| ٱللَّهِ | l-lahi | 2:61:50 | a-l-h | Allah (majrūr; muḍāf ilayh *āyāt*) | **DRAF** (akar diperdebatkan, §4.7) |
| وَيَقْتُلُونَ | wayaqtulūna | 2:61:51 | q-t-l | dan mereka membunuh (muḍāriʿ marfūʿ 3mp; maʿṭūf pada *yakfurūna*) | TERVALIDASI |
| ٱلنَّبِيِّـۧنَ | l-nabiyīna | 2:61:52 | n-b-ʾ | para nabi (jamak *nabī*, manṣūb; mafʿūl bih *yaqtulūna*) | TERVALIDASI |
| بِغَيْرِ | bighayri | 2:61:53 | gh-y-r | dengan tidak (jār-majrūr; ḥāl dari fāʿil *yaqtulūna*) | TERVALIDASI |
| ٱلْحَقِّ | l-ḥaqi | 2:61:54 | ḥ-q-q | hak/kebenaran (majrūr; muḍāf ilayh *ghayr*) | TERVALIDASI |
| ذَٰلِكَ | dhālika | 2:61:55 | — (ism isyārah) | demikian itu (mubtada' kedua — *dhālika bi-mā ʿaṣaw*) | fungsi, tanpa akar |
| بِمَا | bimā | 2:61:56 | — (bi + mā mawṣūl) | karena (apa) (jār-majrūr; khabar *dhālika*) | fungsi, tanpa akar |
| عَصَوا۟ | ʿaṣaw | 2:61:57 | ʿ-ṣ-y | mereka durhaka (māḍī bentuk I, 3mp; ṣilah *mā*) | TERVALIDASI |
| وَّكَانُوا۟ | wakānū | 2:61:58 | k-w-n | dan mereka adalah (māḍī 3mp; akar sama dengan *kānū* 2:61:47) | TERVALIDASI |
| يَعْتَدُونَ | yaʿtadūna | 2:61:59 | ʿ-d-w | mereka melampaui batas (muḍāriʿ bentuk VIII, marfūʿ 3mp; khabar *kāna*) | TERVALIDASI |

### §4.3 — QS 2:62 (24 token; 12 berkonten + 10 fungsi + 2 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| إِنَّ | inna | 2:62:1 | — (ḥarf naṣb) | sesungguhnya (ism-nya *alladhīna*) | fungsi, tanpa akar |
| ٱلَّذِينَ | alladhīna | 2:62:2 | — (ism mawṣūl) | orang-orang yang (relatif jamak maskulin; ism *inna*) | fungsi, tanpa akar |
| ءَامَنُوا۟ | āmanū | 2:62:3 | ʾ-m-n | (yang) beriman (māḍī bentuk IV, 3mp; ṣilah *alladhīna*) | TERVALIDASI |
| وَٱلَّذِينَ | wa-alladhīna | 2:62:4 | — (wāw + ism mawṣūl) | dan orang-orang yang (maʿṭūf pada *alladhīna* 2:62:2) | fungsi, tanpa akar |
| هَادُوا۟ | hādū | 2:62:5 | h-w-d | (yang) menjadi Yahudi (māḍī bentuk I, 3mp; ṣilah) | TERVALIDASI |
| وَٱلنَّصَٰرَىٰ | wal-naṣārā | 2:62:6 | — (nama diri) | dan orang-orang Nasrani (QAC: PN jamak, manṣūb; maʿṭūf — D-06) | nama diri, tanpa akar |
| وَٱلصَّٰبِـِٔينَ | wal-ṣābiīna | 2:62:7 | — (nama diri) | dan orang-orang Sabi'in (QAC: PN, ism fāʿil jamak, manṣūb; maʿṭūf — D-06) | nama diri, tanpa akar |
| مَنْ | man | 2:62:8 | — (ism syarṭ) | siapa (yang) (syarat; mubtada' — *man āmana… fa-lahum…*) | fungsi, tanpa akar |
| ءَامَنَ | āmana | 2:62:9 | ʾ-m-n | (yang) beriman (māḍī bentuk IV, 3ms; fiʿl syarṭ; akar sama dengan *āmanū* 2:62:3) | TERVALIDASI |
| بِٱللَّهِ | bil-lahi | 2:62:10 | a-l-h | kepada Allah (jār-majrūr; mutaʿalliq *āmana*) | **DRAF** (akar diperdebatkan, §4.7) |
| وَٱلْيَوْمِ | wal-yawmi | 2:62:11 | y-w-m | dan hari (maʿṭūf pada *bi-llāhi*, majrūr) | TERVALIDASI |
| ٱلْـَٔاخِرِ | l-ākhiri | 2:62:12 | ʾ-kh-r | akhir (ṣifah *al-yawm*, majrūr) | **DRAF** (akar diperdebatkan, §4.7) |
| وَعَمِلَ | waʿamila | 2:62:13 | ʿ-m-l | dan berbuat (māḍī bentuk I, 3ms; maʿṭūf pada *āmana*) | TERVALIDASI |
| صَٰلِحًا | ṣāliḥan | 2:62:14 | ṣ-l-ḥ | (amal) saleh (ism fāʿil bentuk I, manṣūb; mafʿūl bih *ʿamila*) | TERVALIDASI |
| فَلَهُمْ | falahum | 2:62:15 | — (fā' + lām + ḍamīr) | maka bagi mereka (fā' jawāb syarṭ; khabar *man* muqaddam) | fungsi, tanpa akar |
| أَجْرُهُمْ | ajruhum | 2:62:16 | ʾ-j-r | pahala mereka (marfūʿ; mubtada' mu'akhkhar; + ḍamīr 3mp) | TERVALIDASI |
| عِندَ | ʿinda | 2:62:17 | — (ẓarf makān) | di sisi (QAC: LOC adverb tanpa akar — dihitung fungsi mengikuti preseden *ḥaythu* 2:58:8; bila diputuskan akar ʿ-n-d, hitungan berubah — D-06) | fungsi, tanpa akar |
| رَبِّهِمْ | rabbihim | 2:62:18 | r-b-b | Tuhan mereka (majrūr sesudah *ʿinda*; muḍāf ilayh; akar sama dengan *rabbaka* 2:61:11) | TERVALIDASI |
| وَلَا | walā | 2:62:19 | — (wāw + lā nāfiyah) | dan tidak (ada) (wāw ʿāṭifah + *lā* nāfiyah) | fungsi, tanpa akar |
| خَوْفٌ | khawfun | 2:62:20 | kh-w-f | ketakutan (nakirah, marfūʿ; mubtada' mu'akhkhar) | TERVALIDASI |
| عَلَيْهِمْ | ʿalayhim | 2:62:21 | — (ʿalā + ḍamīr) | atas mereka (khabar *khawf* muqaddam) | fungsi, tanpa akar |
| وَلَا | walā | 2:62:22 | — (wāw + lā nāfiyah) | dan tidak (wāw ʿāṭifah + *lā* nāfiyah) | fungsi, tanpa akar |
| هُمْ | hum | 2:62:23 | — (ḍamīr munfaṣil) | mereka (mubtada' — *hum lā yaḥzanūn*) | fungsi, tanpa akar |
| يَحْزَنُونَ | yaḥzanūna | 2:62:24 | ḥ-z-n | mereka bersedih (muḍāriʿ marfūʿ 3mp; khabar *hum*) | TERVALIDASI |

### §4.4 — QS 2:63 (15 token; 9 berkonten + 6 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَإِذْ | wa-idh | 2:63:1 | — (wāw + ẓarf zamān) | dan (ingatlah) ketika (QAC: REM di sini, CONJ di 2:61:1 — D-15) | fungsi, tanpa akar |
| أَخَذْنَا | akhadhnā | 2:63:2 | ʾ-kh-dh | Kami mengambil (māḍī bentuk I, 1pl) | TERVALIDASI |
| مِيثَٰقَكُمْ | mīthāqakum | 2:63:3 | w-th-q | perjanjianmu (manṣūb; mafʿūl bih *akhadhnā*; + ḍamīr 2mp; pola *mīfʿāl*) | TERVALIDASI |
| وَرَفَعْنَا | warafaʿnā | 2:63:4 | r-f-ʿ | dan Kami mengangkat (māḍī bentuk I, 1pl) | TERVALIDASI |
| فَوْقَكُمُ | fawqakumu | 2:63:5 | — (ẓarf makān) | di atasmu (QAC: LOC adverb tanpa akar — dihitung fungsi mengikuti preseden *ḥaythu* 2:58:8; bila diputuskan akar f-w-q, hitungan berubah — D-06) | fungsi, tanpa akar |
| ٱلطُّورَ | l-ṭūra | 2:63:6 | ṭ-w-r | gunung (Ṭūr) (manṣūb; mafʿūl bih *rafaʿnā*) | TERVALIDASI |
| خُذُوا۟ | khudhū | 2:63:7 | ʾ-kh-dh | peganglah (perintah bentuk I, 2mp; akar sama dengan *akhadhnā* 2:63:2, satu lema) | TERVALIDASI |
| مَآ | mā | 2:63:8 | — (ism mawṣūl) | apa (yang) (mafʿūl bih *khudhū*) | fungsi, tanpa akar |
| ءَاتَيْنَٰكُم | ātaynākum | 2:63:9 | ʾ-t-y | Kami telah memberikan kepadamu (māḍī bentuk IV, 1pl + kum mafʿūl; ṣilah *mā*) | TERVALIDASI |
| بِقُوَّةٍ | biquwwatin | 2:63:10 | q-w-y | dengan kekuatan/teguh (jār-majrūr; ḥāl dari fāʿil *khudhū*) | TERVALIDASI |
| وَٱذْكُرُوا۟ | wa-udh'kurū | 2:63:11 | dh-k-r | dan ingatlah (perintah bentuk I, 2mp) | TERVALIDASI |
| مَا | mā | 2:63:12 | — (ism mawṣūl) | apa (yang) (mafʿūl bih *udhkurū*) | fungsi, tanpa akar |
| فِيهِ | fīhi | 2:63:13 | — (fī + ḍamīr) | di dalamnya (hā' merujuk *mā ātaynākum*; mutaʿalliq *mā* 2:63:12) | fungsi, tanpa akar |
| لَعَلَّكُمْ | laʿallakum | 2:63:14 | — (laʿalla + ḍamīr) | agar kamu (ḥarf tarajjī; *kum* ism *laʿalla* manṣūb) | fungsi, tanpa akar |
| تَتَّقُونَ | tattaqūna | 2:63:15 | w-q-y | kamu bertakwa (muḍāriʿ bentuk VIII, marfūʿ 2mp; khabar *laʿalla*) | TERVALIDASI |

### §4.5 — QS 2:64 (13 token; 7 berkonten + 6 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| ثُمَّ | thumma | 2:64:1 | — (ḥarf ʿaṭf) | kemudian (paralel 2:56:1) | fungsi, tanpa akar |
| تَوَلَّيْتُم | tawallaytum | 2:64:2 | w-l-y | kamu berpaling (māḍī bentuk V, 2mp) | TERVALIDASI |
| مِّنۢ | min | 2:64:3 | — (ḥarf jarr) | dari/sesudah (bagian dari *min baʿdi dhālika*) | fungsi, tanpa akar |
| بَعْدِ | baʿdi | 2:64:4 | b-ʿ-d | sesudah (majrūr; muḍāf; akar sama dengan *baʿdi* 2:56:4) | TERVALIDASI |
| ذَٰلِكَ | dhālika | 2:64:5 | — (ism isyārah) | itu (muḍāf ilayh *baʿdi*) | fungsi, tanpa akar |
| فَلَوْلَا | falawlā | 2:64:6 | — (fā' + lawlā syarṭ) | maka kalau bukan karena (fā' isti'nāfiyyah + *lawlā* syarat) | fungsi, tanpa akar |
| فَضْلُ | faḍlu | 2:64:7 | f-ḍ-l | karunia (marfūʿ; mubtada' sesudah *lawlā*) | TERVALIDASI |
| ٱللَّهِ | l-lahi | 2:64:8 | a-l-h | Allah (majrūr; muḍāf ilayh *faḍl*) | **DRAF** (akar diperdebatkan, §4.7) |
| عَلَيْكُمْ | ʿalaykum | 2:64:9 | — (ʿalā + ḍamīr) | atas kamu (mutaʿalliq *faḍl*) | fungsi, tanpa akar |
| وَرَحْمَتُهُۥ | waraḥmatuhu | 2:64:10 | r-ḥ-m | dan rahmat-Nya (maʿṭūf pada *faḍlu*, marfūʿ; + ḍamīr 3ms) | TERVALIDASI |
| لَكُنتُم | lakuntum | 2:64:11 | k-w-n | niscaya kamu (adalah) (lām tawqīd + māḍī *kāna* 2mp; jawāb *lawlā*) | TERVALIDASI |
| مِّنَ | mina | 2:64:12 | — (ḥarf jarr) | dari (bagian dari *mina l-khāsirīn*) | fungsi, tanpa akar |
| ٱلْخَٰسِرِينَ | l-khāsirīna | 2:64:13 | kh-s-r | orang-orang yang rugi (ism fāʿil bentuk I, jamak maskulin, majrūr; khabar *kuntum*) | TERVALIDASI |

### §4.6 — QS 2:65 (12 token; 7 berkonten + 5 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَلَقَدْ | walaqad | 2:65:1 | — (wāw + lām tawqīd + qad) | dan sungguh (partikel penegas sebelum *ʿalimtum*) | fungsi, tanpa akar |
| عَلِمْتُمُ | ʿalim'tumu | 2:65:2 | ʿ-l-m | kamu telah mengetahui (māḍī bentuk I, 2mp) | TERVALIDASI |
| ٱلَّذِينَ | alladhīna | 2:65:3 | — (ism mawṣūl) | orang-orang yang (relatif jamak maskulin; mafʿūl bih *ʿalimtum*) | fungsi, tanpa akar |
| ٱعْتَدَوْا۟ | iʿ'tadaw | 2:65:4 | ʿ-d-w | (yang) melampaui batas (māḍī bentuk VIII, 3mp; ṣilah; akar sama dengan *yaʿtadūna* 2:61:59, satu lema *iʿtadā*) | TERVALIDASI |
| مِنكُمْ | minkum | 2:65:5 | — (min + ḍamīr) | di antara kamu (jār-majrūr; mutaʿalliq *iʿtadaw*) | fungsi, tanpa akar |
| فِى | fī | 2:65:6 | — (ḥarf jarr) | pada (mutaʿalliq *iʿtadaw*) | fungsi, tanpa akar |
| ٱلسَّبْتِ | l-sabti | 2:65:7 | s-b-t | (hari) Sabat (majrūr sesudah *fī*) | TERVALIDASI |
| فَقُلْنَا | faqul'nā | 2:65:8 | q-w-l | lalu Kami berfirman (māḍī bentuk I, 1pl; fā' sababiyyah; akar sama dengan *qultum/qāla* 2:61:2, 23) | TERVALIDASI |
| لَهُمْ | lahum | 2:65:9 | — (lām + ḍamīr) | kepada mereka (mutaʿalliq *qulnā*) | fungsi, tanpa akar |
| كُونُوا۟ | kūnū | 2:65:10 | k-w-n | jadilah kamu (perintah bentuk I — *kāna* nāqiṣah — 2mp; akar sama dengan *kānū* 2:61:47) | TERVALIDASI |
| قِرَدَةً | qiradatan | 2:65:11 | q-r-d | kera-kera (jamak *qird*, nakirah, manṣūb; khabar *kūnū*) | TERVALIDASI |
| خَٰسِـِٔينَ | khāsiīna | 2:65:12 | kh-s-ʾ | yang hina (ism fāʿil bentuk I, jamak maskulin, manṣūb; ṣifah *qiradatan*) | TERVALIDASI |

### §4.7 — Daftar akar dan status

**61 akar berbeda, 61 lema; 59 TERVALIDASI, 2 DRAF.**

| Akar | Lema | Kemunculan | Status |
|---|---|---|---|
| q-w-l | qāla | 2:61:2, 23; 2:65:8 | TERVALIDASI |
| ṣ-b-r | ṣabara | 2:61:5 | TERVALIDASI |
| ṭ-ʿ-m | ṭaʿām | 2:61:7 | TERVALIDASI |
| w-ḥ-d | wāḥid | 2:61:8 | TERVALIDASI |
| d-ʿ-w | daʿā | 2:61:9 | TERVALIDASI |
| r-b-b | rabb | 2:61:11; 2:62:18 | TERVALIDASI |
| kh-r-j | akhraja (bentuk IV) | 2:61:12 | TERVALIDASI |
| n-b-t | anbata (bentuk IV) | 2:61:15 | TERVALIDASI |
| ʾ-r-ḍ | arḍ | 2:61:16 | TERVALIDASI |
| b-q-l | baql | 2:61:18 | TERVALIDASI |
| q-th-ʾ | qiththā' | 2:61:19 | TERVALIDASI |
| f-w-m | fūm | 2:61:20 | TERVALIDASI |
| ʿ-d-s | ʿadas | 2:61:21 | TERVALIDASI |
| b-ṣ-l | baṣal | 2:61:22 | TERVALIDASI |
| b-d-l | istabdala (bentuk X) | 2:61:24 | TERVALIDASI |
| d-n-w | adnā | 2:61:27 | TERVALIDASI |
| kh-y-r | khayr | 2:61:30 | TERVALIDASI |
| h-b-ṭ | habaṭa | 2:61:31 | TERVALIDASI |
| m-ṣ-r | miṣr | 2:61:32 | TERVALIDASI |
| s-ʾ-l | sa'ala | 2:61:36 | TERVALIDASI |
| ḍ-r-b | ḍaraba | 2:61:37 | TERVALIDASI |
| dh-l-l | dhillah | 2:61:39 | TERVALIDASI |
| s-k-n | maskanah | 2:61:40 | TERVALIDASI |
| b-w-ʾ | bā'a | 2:61:41 | TERVALIDASI |
| gh-ḍ-b | ghaḍab | 2:61:42 | TERVALIDASI |
| a-l-h | Allāh | 2:61:44, 50; 2:62:10; 2:64:8 | **DRAF** |
| k-w-n | kāna | 2:61:47, 58; 2:64:11; 2:65:10 | TERVALIDASI |
| k-f-r | kafara | 2:61:48 | TERVALIDASI |
| ʾ-y-y | āyah (jamak *āyāt*) | 2:61:49 | TERVALIDASI |
| q-t-l | qatala | 2:61:51 | TERVALIDASI |
| n-b-ʾ | nabī (jamak *nabiyyūn*) | 2:61:52 | TERVALIDASI |
| gh-y-r | ghayr | 2:61:53 | TERVALIDASI |
| ḥ-q-q | ḥaqq | 2:61:54 | TERVALIDASI |
| ʿ-ṣ-y | ʿaṣā | 2:61:57 | TERVALIDASI |
| ʿ-d-w | iʿtadā (bentuk VIII) | 2:61:59; 2:65:4 | TERVALIDASI |
| ʾ-m-n | āmana (bentuk IV) | 2:62:3, 9 | TERVALIDASI |
| h-w-d | hāda | 2:62:5 | TERVALIDASI |
| y-w-m | yawm | 2:62:11 | TERVALIDASI |
| ʾ-kh-r | ākhir | 2:62:12 | **DRAF** |
| ʿ-m-l | ʿamila | 2:62:13 | TERVALIDASI |
| ṣ-l-ḥ | ṣāliḥ (ism fāʿil) | 2:62:14 | TERVALIDASI |
| ʾ-j-r | ajr | 2:62:16 | TERVALIDASI |
| kh-w-f | khawf | 2:62:20 | TERVALIDASI |
| ḥ-z-n | ḥazina | 2:62:24 | TERVALIDASI |
| ʾ-kh-dh | akhadha | 2:63:2, 7 | TERVALIDASI |
| w-th-q | mīthāq | 2:63:3 | TERVALIDASI |
| r-f-ʿ | rafaʿa | 2:63:4 | TERVALIDASI |
| ṭ-w-r | ṭūr | 2:63:6 | TERVALIDASI |
| ʾ-t-y | ātā (bentuk IV) | 2:63:9 | TERVALIDASI |
| q-w-y | quwwah | 2:63:10 | TERVALIDASI |
| dh-k-r | dhakara | 2:63:11 | TERVALIDASI |
| w-q-y | ittaqā (bentuk VIII) | 2:63:15 | TERVALIDASI |
| w-l-y | tawallā (bentuk V) | 2:64:2 | TERVALIDASI |
| b-ʿ-d | baʿd | 2:64:4 | TERVALIDASI |
| f-ḍ-l | faḍl | 2:64:7 | TERVALIDASI |
| r-ḥ-m | raḥmah | 2:64:10 | TERVALIDASI |
| kh-s-r | khāsir (ism fāʿil) | 2:64:13 | TERVALIDASI |
| ʿ-l-m | ʿalima | 2:65:2 | TERVALIDASI |
| s-b-t | sabt | 2:65:7 | TERVALIDASI |
| q-r-d | qird (jamak *qiradah*) | 2:65:11 | TERVALIDASI |
| kh-s-ʾ | khāsi' (ism fāʿil) | 2:65:12 | TERVALIDASI |

**DRAF akar (2 akar, keduanya warisan — bukan baru):**

1. **a-l-h — *Allāh* (2:61:44, 2:61:50, 2:62:10, 2:64:8): DRAF karena akar
   diperdebatkan** (standar §3, warisan dari dossier Al-Fatihah/2:1–5).
   Halaman morfologi QAC untuk keempat lokus menyatakan akar *ʾ-l-h*
   (hamza-lām-hā) — diverifikasi langsung sesi ini — tetapi asal-usul kata
   *Allāh* diperselisihkan. Karena perdebatan menyangkut akar itu sendiri,
   status DRAF wajib. Empat kemunculan pada rentang ini adalah yang
   terbanyak sejauh ini dalam satu rentang 5 ayat.
2. **ʾ-kh-r — *al-ākhiri* (2:62:12): DRAF karena akar diperdebatkan**
   (warisan standar). Halaman morfologi QAC 2:62:12 menyatakan akar
   *ʾ-kh-r* (hamza-khā-rā) — diverifikasi langsung sesi ini — tetapi
   statusnya tetap DRAF sesuai keputusan standar, menunggu validasi manusia.

**Token fungsi — tanpa akar (47 token, bukan DRAF):** 2:61 (20): *wa-idh,
lan, ʿalā, lanā* ×2, *mimmā, min, alladhī, huwa* ×2, *bi-alladhī,
fa-inna, lakum, mā, ʿalayhimu, mina, dhālika* ×2, *bi-annahum, bimā*;
2:62 (10): *inna, alladhīna, wa-alladhīna, man, falahum, ʿinda, walā*
×2, *ʿalayhim, hum*; 2:63 (6): *wa-idh, fawqa, mā* ×2, *fīhi,
laʿallakum*; 2:64 (6): *thumma, min, dhālika, falawlā, ʿalaykum, mina*;
2:65 (5): *walaqad, alladhīna, minkum, fī, lahum*. **Nama diri — tanpa
akar (3 token, bukan DRAF):** *Mūsā* (2:61:3), *an-naṣārā* (2:62:6),
*aṣ-ṣābi'īn* (2:62:7). Kontrol: 73 + 47 + 3 = 123 ✓; per ayat: 2:61:
38 + 20 + 1 = 59 ✓; 2:62: 12 + 10 + 2 = 24 ✓; 2:63: 9 + 6 + 0 = 15 ✓;
2:64: 7 + 6 + 0 = 13 ✓; 2:65: 7 + 5 + 0 = 12 ✓.

**Catatan konvensi (lihat D-06 dan §9.1):** *an-naṣārā* dan *aṣ-ṣābi'īn*
dihitung nama diri tanpa akar mengikuti label PN QAC (sejajar dengan
*Mūsā*); bila validasi manusia memutuskan keduanya berkonten berakar
(n-ṣ-r, ṣ-b-ʾ), hitungan berubah menjadi 75 berkonten, 1 nama diri,
63 akar, total token tetap 123. *ʿinda* (2:62:17) dan *fawqa* (2:63:5)
dihitung fungsi tanpa akar mengikuti preseden *ḥaythu* (2:58:8); bila
diputuskan berkonten (ʿ-n-d, f-w-q), hitungan berubah menjadi 75
berkonten, 45 fungsi, 63 akar. Bila kedua keputusan itu diambil
bersama: 77 berkonten, 45 fungsi, 1 nama diri, 65 akar. Validasi (D-06)
menghitung dengan konvensi berbeda — 69 berkonten berakar + 47 fungsi +
7 nama diri (*Mūsā* 1× + *Allāh* 4× + *naṣārā* + *ṣābi'īn*) = 123 —
penjumlahan sama, klasifikasi berbeda; dossier ini memakai konvensi
anotasi (lihat §9.1 butir 1–2).

### §4.8 — Catatan morfologi dan iʿrab yang memengaruhi makna

- **Bentuk kata:** bentuk IV — *yukhrij* (2:61:12), *tunbitu* (2:61:15),
  *āmanū/āmana* (2:62:3, 9), *ātaynākum* (2:63:9); bentuk V —
  *tawallaytum* (2:64:2, satu-satunya bentuk V pada rentang ini); bentuk
  VIII — *yaʿtadūna* (2:61:59), *tattaqūna* (2:63:15), *iʿtadaw*
  (2:65:4); bentuk X — *tastabdilūna* (2:61:24, satu-satunya bentuk X
  pada rentang ini). **Tidak ada bentuk II, III, VI, VII, atau IX** pada
  rentang ini.
- **Ism fāʿil:** *ṣāliḥan* (bentuk I, 2:62:14, mafʿūl bih), *khāsirīna*
  (bentuk I, 2:64:13, khabar *kuntum*), *khāsi'īna* (bentuk I, 2:65:12,
  ṣifah *qiradatan*). *aṣ-ṣābi'īn* (2:62:7) juga ism fāʿil menurut QAC,
  tetapi dihitung nama diri (D-06). **Tidak ada ṣīgah mubālagah** pada
  rentang ini; yang ada ialah dua ism tafḍīl: *adnā* (2:61:27, d-n-w)
  dan *khayr* (2:61:30, kh-y-r) — pasangan "yang lebih rendah" vs "yang
  lebih baik" yang menjadi poros pertanyaan Musa.
- **Satu muḍāriʿ majzūm penentu makna:** *yukhrij* (2:61:12, kh-r-j)
  majzūm sebagai **jawāb al-ṭalab** — pengeluaran hasil bumi dijanjikan
  sebagai balasan atas perintah *udʿu* ("mohonlah … agar Dia
  mengeluarkan"). **Satu muḍāriʿ manṣūb penentu makna:** *naṣbira*
  (2:61:5, ṣ-b-r) manṣūb sesudah *lan* — penolakan mutlak ("kami tidak
  akan bersabar"). Selain keduanya, semua muḍāriʿ pada rentang ini
  marfūʿ (*tastabdilūna, yakfurūna, yaqtulūna, yaʿtadūna, yaḥzanūna,
  tattaqūna*). **Tidak ada muḍāriʿ majzūm sesudah *lā* nāhiyah** pada
  rentang ini.
- **Pasif yang menyembunyikan pelaku (2:61:37):** *ḍuribat* (ḍ-r-b)
  mabnī li-l-majhūl — siapa yang menimpakan kehinaan tidak disebut;
  yang ditekankan adalah hasilnya (*adh-dhillah wa-l-maskanah* sebagai
  nā'ib al-fāʿil). Bandingkan *qīla* (2:59:7) pada rentang sebelumnya.
- **Dua pola *kāna* + khabar fiʿlī:** *kānū yakfurūna* (2:61:47–48) dan
  *kānū yaʿtadūna* (2:61:58–59) — *kāna* + muḍāriʿ marfūʿ sebagai khabar,
  menandai perbuatan yang berlangsung/berulang di masa lalu (kekufuran
  dan pelanggaran sebagai kebiasaan, bukan satu kejadian). Pola yang sama
  dengan *kānū yaẓlimūna* (2:57) dan *kānū yafsuqūna* (2:59).
- **Syarat *man* (2:62:8–15):** *man āmana … fa-lahum ajruhum* — syarat
  dengan jawab yang dibuka fā' (*falahum*); *āmana* (2:62:9) adalah
  fiʿl syarṭ, *ajruhum* (2:62:16) mubtada' mu'akhkhar dari khabar
  *lahum*. Struktur ini menunda penyebutan pahala sampai syarat iman dan
  amal saleh terpenuhi.
- **Jawāb *lawlā* (2:64:6–11):** *falawlā faḍlu llāhi … lakuntum mina
  l-khāsirīn* — *lakuntum* memakai lām tawqīd sebagai penanda jawāb
  *lawlā*; tanpa karunia dan rahmat itu, kerugian mereka pasti.
- **Perintah *kūnū* (2:65:10):** perintah dari *kāna* nāqiṣah dengan
  khabar *qiradatan* (manṣūb) — "jadilah kera"; *khāsi'īna* (2:65:12)
  ṣifah manṣūb dari *qiradatan*, bukan khabar kedua.
- **Tidak ada dual** pada rentang ini. **Jamak yang penentu makna:**
  *āyāti* (2:61:49, jamak *āyah*), *nabiyyīna* (2:61:52, jamak *nabī*),
  *qiradatan* (2:65:11, jamak *qird*), *khāsirīna* (2:64:13),
  *khāsi'īna* (2:65:12).
- **Mamnūʿ min aṣ-ṣarf:** *Mūsā* (2:61:3) tanpa tanwīn, marfūʿ sebagai
  munādā dengan ḍammah muqaddarah. Ini memengaruhi iʿrab, bukan akar.
- **Rangkaian lima makanan (2:61:18–22):** *baql, qiththā', fūm,
  ʿadas, baṣal* — semuanya majrūr sesudah *min*, semuanya dengan ḍamīr
  3fs *-hā* merujuk *al-arḍ*; empat di antaranya didahului wāw ʿāṭifah
  (*wa-qiththā'ihā* dst.), yang pertama (*baqlihā*) tidak. Kelima akar
  (b-q-l, q-th-ʾ, f-w-m, ʿ-d-s, b-ṣ-l) semuanya baru pertama kali muncul
  pada rentang ini (lihat §4.9).
- **Perintah jamak vs mufrad:** perintah jamak (2mp) — *ihbiṭū* (2:61:31),
  *khudhū* (2:63:7), *udhkurū* (2:63:11), *kūnū* (2:65:10); perintah
  mufrad (2ms) — *udʿu* (2:61:9, kepada Musa). Pembagian ini sejajar
  dengan 2:60 (*iḍrib* mufrad kepada Musa vs perintah jamak kepada kaum).
- **Ulangan dan gema kosakata dalam Juz 1:** *wa-idh qultum* (2:61:1–2)
  mengulang pola pembuka *wa-idh* + māḍī dari 2:47, 2:51, 2:54, 2:58,
  2:60, 2:63; *baʿdi* (2:64:4) mengulang *baʿdi* 2:51:10 dan 2:56:4;
  *ʿalā* + ḍamīr dan *yakfurūna* menggema pola 2:57–2:59; *kūnū*
  (2:65:10) memakai akar k-w-n yang sama dengan *kānū* pada ayat-ayat
  sebelumnya, tetapi sebagai perintah, bukan khabar.

### §4.9 — Kemunculan pertama dalam urutan mushaf (menurut konkordansi QAC; DRAF bila dipakai di prototipe — D-11)

*ṣabara* (ṣ-b-r) 2:61:5; *ṭaʿām* (ṭ-ʿ-m) 2:61:7; *wāḥid* (w-ḥ-d) 2:61:8;
*daʿā* (d-ʿ-w) 2:61:9; *akhraja* (kh-r-j) 2:61:12; *anbata* (n-b-t)
2:61:15; *baql* (b-q-l) 2:61:18; *qiththā'* (q-th-ʾ) 2:61:19; *fūm*
(f-w-m) 2:61:20; *ʿadas* (ʿ-d-s) 2:61:21; *baṣal* (b-ṣ-l) 2:61:22;
*istabdala* (b-d-l) 2:61:24; *adnā* (d-n-w) 2:61:27; *khayr* (kh-y-r)
2:61:30; *habaṭa* (h-b-ṭ) 2:61:31; *miṣr* (m-ṣ-r) 2:61:32; *sa'ala*
(s-ʾ-l) 2:61:36; *dhillah* (dh-l-l) 2:61:39; *maskanah* (s-k-n) 2:61:40;
*bā'a* (b-w-ʾ) 2:61:41; *ghaḍab* (gh-ḍ-b) 2:61:42; *kafara* (k-f-r)
2:61:48; *āyah* (ʾ-y-y) 2:61:49; *qatala* (q-t-l) 2:61:51; *nabī*
(n-b-ʾ) 2:61:52; *ʿaṣā* (ʿ-ṣ-y) 2:61:57; *iʿtadā* (ʿ-d-w) 2:61:59;
*hāda* (h-w-d) 2:62:5; *naṣārā* 2:62:6; *ṣābi'īn* 2:62:7; *ʿamila*
(ʿ-m-l) 2:62:13; *ṣāliḥ* (ṣ-l-ḥ) 2:62:14; *ajr* (ʾ-j-r) 2:62:16;
*khawf* (kh-w-f) 2:62:20; *ḥazina* (ḥ-z-n) 2:62:24; *mīthāq* (w-th-q)
2:63:3; *rafaʿa* (r-f-ʿ) 2:63:4; *ṭūr* (ṭ-w-r) 2:63:6; *ātā* (ʾ-t-y)
2:63:9; *quwwah* (q-w-y) 2:63:10; *dhakara* (dh-k-r) 2:63:11;
*tawallā* (w-l-y) 2:64:2; *faḍl* (f-ḍ-l) 2:64:7; *raḥmah* (r-ḥ-m)
2:64:10; *khāsir* (kh-s-r) 2:64:13; *sabt* (s-b-t) 2:65:7; *qird*
(q-r-d) 2:65:11; *khāsi'* (kh-s-ʾ) 2:65:12.

## §5 — Perbandingan tafsir (Hamka / Quraish Shihab / Kemenag)

**Sumber yang dibaca pada sesi ini.** **Hamka, *Tafsir Al-Azhar***
(Pustaka Nasional PTE LTD, Singapura): 2:61 dibaca dari Tanwir.id
("Tafsir Surah Al-Baqarah Ayat 61: Kaum Nabi Musa Tidak Bersyukur",
berlabel sumber Tafsir Al-Azhar); 2:62–66 dibaca dari blog Mutiara Zuhud
("Toleransi beragama", reproduksi Tafsir Al-Azhar atas QS 2:62–66).
Belum diverifikasi ke edisi cetak; nomor jilid/halaman = DRAF (D-07).
**Quraish Shihab, *Tafsir Al-Mishbah* Jilid 1 (Lentera Hati):** teks
langsung **tidak berhasil dibaca pada sesi ini** — pemindaian
(rezaervani.com) yang dipakai dossier sebelumnya tidak terbuka;
penelusuran web hanya menemukan rekaman audio Metro TV 1427 H
(archive.org, "Al Baqarah Ayat 62-65") yang tidak ditranskripsi, dan
buku studi Rumah Fiqih (fliphtml5, "Al-Baqarah 62-63") yang mengutip
Al-Mishbah secara sekunder. Yang dibaca sebagai jejak sekunder berlabel:
terjemahan Quraish Shihab atas 2:61–65 (surahquran.com, berlabel
"Terjemahan – Muhammad Quraish Shihab"; teks yang sama beredar sebagai
"Tafsir Muntakhab – Indonesian" di situs itu — **bukan teks tafsir
Al-Mishbah**, hanya terjemahan); artikel tafsiralquran.id tentang 2:62
yang mengutip Al-Mishbah Jilid I, hlm. 207 (soal kata *yahūd* dari
Ibrani *yahūdz* — nomor halaman DRAF) dan Jilid I, hlm. 216 (soal
surga-neraka sebagai hak prerogatif Allah — dikutip lewat tesis sekunder);
buku studi Rumah Fiqih yang mengutip pandangan Quraish Shihab tentang
*'urf* pemakaian kata *yahūd*; Majalah Bilal ("Hewan") yang menyatakan
Quraish Shihab dalam Al-Mishbah menafsirkan hukuman kera 2:65 sebagai
kiasan sifat (D-37). **Kemenag, *Al-Qur'an dan Tafsirnya* (tahlili):**
2:61–65 dibaca dari aplikita.com (berlabel "Sumber: Tafsir Kementerian
Agama RI (tafsir tahlili)"), disilang-cek dengan artikel tafsiralquran.id
"Tafsir Surat Al Baqarah Ayat 63-65" (teks 2:63–64 identik). Belum
diverifikasi langsung ke situs resmi quran.kemenag.go.id (D-07).
**Kemenag, *Tafsir Ringkas/Wajiz*:** hanya 2:61 (surahquran.com, berlabel
"Tafsir Al-wajiz"; juga cuplikan Tafsir Ringkas di app.santrionline.com)
dan 2:64 (surahquran.com, "Tafsir Al-wajiz") yang terbaca. 2:62, 2:63,
dan 2:65 versi ringkas **tidak terbaca pada sesi ini** (D-07). Poin yang
hanya ada di versi ringkas/wajiz dinyatakan terpisah sebagai "Kemenag
(ringkas)". **Latar di luar ketiga tafsir** (dicatat hanya bila perlu,
selalu berlabel "latar"): *Tafsir al-Jalalayn* (al-Mahalli dan as-Suyuthi)
dan *al-Mukhtaṣar fī Tafsīr al-Qur'ān* sebagaimana dikutip surahquran.com;
Ibnu Katsir sebagaimana dikutip tafsiralquran.id dan Rumah Fiqih; Mujahid
sebagaimana diriwayatkan Ibnu Jarir (dikutip Kemenag tahlili 2:65 dan
Hamka 2:65).

### §5.1 — Makna leksikal kata kunci (dipisah dari identifikasi tafsir)

- **2:61** — *lan naṣbira 'alā ṭa'ām wāḥid* (ṣ-b-r): kami tidak akan sabar
  (tahan) atas satu macam makanan saja. *Baql*: sayur-mayur, tumbuhan hijau
  yang dimakan. *Qitstsā'*: mentimun. *Fūm*: bawang putih (ada bacaan
  *ṡūm* dengan ṡā'). *'Adas*: kacang adas (lentil).
  *Baṣal*: bawang merah. *Atastabdilūn allażī huwa adnā billażī huwa
  khayr* (b-d-l): apakah kamu menukar yang lebih rendah (adnā: lebih
  dekat/rendah, lebih hina) dengan yang lebih baik. *Ihbiṭū miṣran*
  (h-b-ṭ): turunlah/pergilah ke suatu *miṣr* — kata *miṣr* (tanpa kata
  sandang, bertanwin) berarti kota/negeri mana pun; dengan bacaan tanpa
  tanwin (*miṣra*) dipahami sebagai nama negeri Mesir (lihat §5.9).
  *Ḍuribat 'alayhim aż-żillah wa-l-maskanah* (ḍ-r-b; ż-l-l; s-k-n):
  ditimpakan/dipukulkan atas mereka kehinaan (*żillah*: hina, rendah
  diri) dan kemiskinan (*maskanah*: keadaan miskin, papa).
  *Bā'ū bi-ghaḍab min Allāh* (b-w-ʾ; gh-ḍ-b): mereka kembali/pulang
  dengan membawa kemurkaan Allah. *Yakfurūna bi-āyāt Allāh* (k-f-r):
  mereka mengingkari ayat-ayat (tanda-tanda, mukjizat, perintah) Allah.
  *Yaqtulūna an-nabiyyīn bi-ghayr al-ḥaqq* (q-t-l; n-b-ʾ): mereka membunuh
  para nabi tanpa hak (tanpa alasan yang benar). *'Aṣaw wa kānū
  ya'tadūn* ('-ṣ-y; '-d-w): mereka durhaka dan melampaui batas.
- **2:62** — *allażīna āmanū* (ʾ-m-n): orang-orang yang beriman.
  *Allażīna hādū* (h-w-d): orang-orang yang "menjadi Yahudi" — secara
  bahasa dari *hāda* (kembali, bertaubat); lihat §5.9. *An-naṣārā*
  (n-ṣ-r): orang-orang Nasrani, jamak dari *naṣrānī*. *Aṣ-ṣābi'īn*
  (ṣ-b-ʾ): orang-orang Sabi'in — secara bahasa dari *ṣaba'a* (keluar,
  condong dari satu agama ke agama lain); lihat §5.9. *Man āmana
  billāh wa-l-yawm al-ākhir wa 'amila ṣāliḥan* (ʾ-m-n; '-m-l; ṣ-l-ḥ):
  siapa saja yang beriman kepada Allah dan hari akhir serta beramal
  saleh. *Fa-lahum ajruhum 'inda rabbihim* (ʾ-j-r): bagi mereka pahala
  mereka di sisi Tuhan mereka. *Wa lā khawf 'alayhim wa lā hum
  yaḥzanūn* (kh-w-f; ḥ-z-n): tidak ada ketakutan atas mereka dan mereka
  tidak bersedih hati.
- **2:63** — *Akhażnā mīṡāqakum* (ʾ-kh-ż; w-ṡ-q): Kami mengambil perjanjian
  (kuat/mengikat) kamu — *mīṡāq* dari *waṡaqa* (kuat, kokoh).
  *Rafa'nā fawqakum aṭ-ṭūr* (r-f-ʿ; ṭ-w-r): Kami mengangkat/meninggikan
  di atas kamu gunung (*aṭ-ṭūr*: gunung, khususnya Gunung Sinai/Tursina).
  *Khużū mā ātaynākum bi-quwwah* (ʾ-kh-ż; q-w-y): peganglah apa yang
  Kami berikan kepadamu dengan kuat/sungguh-sungguh. *Ważkurū mā fīh*
  (ż-k-r): dan ingatlah apa yang ada di dalamnya. *La'allakum
  tattaqūn* (w-q-y): agar kamu bertakwa (terpelihara).
- **2:64** — *Ṡumma tawallaytum min ba'di żālik* (w-l-y): kemudian kamu
  berpaling sesudah itu. *Falawlā faḍl Allāh 'alaykum wa raḥmatuh*
  (f-ḍ-l; r-ḥ-m): kalau bukan karena karunia Allah atas kamu dan
  rahmat-Nya. *Lakuntum min al-khāsirīn* (kh-s-r): niscaya kamu termasuk
  orang-orang yang rugi.
- **2:65** — *Laqad 'alimtum allażīna i'tadaw minkum fī as-sabt*
  ('-d-w; s-b-t): sungguh kamu telah mengetahui orang-orang yang
  melanggar di antara kamu pada hari Sabat — *as-sabt* dari *sabata*
  (beristirahat, tenang); hari ketujuh, hari istirahat. *Kūnū qiradatan
  khāsi'īn* (q-r-d; kh-s-ʾ): jadilah kamu kera-kera yang hina —
  *qiradah* jamak dari *qird* (kera); *khāsi'* berarti hina, terusir,
  dijauhi, dibenci.

### §5.2 — QS 2:61 — Meminta makanan bumi; kehinaan, kemiskinan, dan kemurkaan

**Hamka** (Tanwir.id; reproduksi Tafsir Al-Azhar): permintaan itu menunjukkan
kekecilan jiwa dan kemanjaan. Mereka sudah dijamin makanan yang baik —
*manna* semanis madu dan daging burung *salwa* yang empuk lezat — di tanah
kering yang tidak subur dan tidak dapat ditanami, sehingga mereka tidak
perlu lagi menyusahkan makanan lain; tetapi mereka tidak tahan dan lupa
dari sebab apa mereka dipindahkan dari Mesir. Perjuangan menuju tempat
bahagia mana yang tidak ditebus dengan kesusahan? Musa menjawab dengan
teguran: makanan yang mereka minta itu makanan hina, makanan zaman
perbudakan di Mesir — mentimun, bawang merah, kacang, bawang putih yang
mereka rindukan dari masa perbudakan — sedangkan makanan yang mereka
tolak itu makanan zaman pembebasan, makanan karena cita-cita. Hamka
membuat perumpamaan dekat: keluhan orang tua-tua yang biasa hidup senang
di zaman penjajah Belanda lalu mengeluh karena kesukaran di zaman
perjuangan kemerdekaan. Perintah "pergilah ke kota besar" adalah teguran
keras: keluar dari kelompok dan menyediakan diri jadi budak kembali, atau
melepaskan cita-cita — laksana pejuang yang tidak tahan menderita lalu
masuk kota, di sana ada mentega, roti, coklat, dan kopi susu; artinya
meninggalkan perjuangan, menghentikan sejarah diri sendiri dalam membina
perjuangan. Hamka mencatat qiraat al-Hasan, Aban bin Taghlib, dan Thalhah
bin Mushrif yang membaca *ihbiṭū miṣra* tanpa tanwin, sehingga artinya
"pulanglah kembali ke Mesir, di sana akan kamu dapati apa yang kamu
minta" — teguran yang lebih keras lagi (lihat §5.9). Tentang penutup ayat:
kehinaan ialah hina akhlak dan hina jiwa, tidak ada cita-cita tinggi —
jatuh harga diri, padam kehormatan diri, jatuh moral — itulah yang dikenal
dengan jiwa budak (*slavengeest*); apabila diri sudah hina niscaya
rendahlah martabat, menjadi miskin; ukuran cita-cita hanya sehingga perut
berisi saja. Membunuh nabi-nabi: sedangkan membunuh manusia biasa saja
tidak patut, apalagi mengangkat senjata membunuh nabi-nabi yang menunjuki
jalan yang benar; menurut riwayat, selama riwayat Bani Israil tidak kurang
dari 70 nabi yang telah mereka bunuh. Itulah akibat jiwa yang telah jahat
karena meninggalkan iman. Durhaka dan melampaui batas: durhaka menjadi
maksiat, dosa pun banyak diperbuat; melampaui batas berarti melanggar
hukum, sehingga peraturan-peraturan dalam Taurat Nabi Musa tidak berjalan
lagi meskipun disebut-sebut juga dengan mulut.

**Quraish Shihab (Al-Mishbah):** teks tafsir langsung **KOSONG/DRAF pada
sesi ini** — tidak diisi dari Hamka atau Kemenag (D-37). Jejak sekunder
yang tersedia hanyalah **terjemahannya** atas ayat ini (surahquran.com,
berlabel "Terjemahan – Muhammad Quraish Shihab"; bukan teks tafsir):
ia membuka dengan "hari ketika keangkuhan menguasai nenek moyang kalian
hingga tidak bersyukur terhadap nikmat Allah", menerjemahkan perintah
*ihbiṭū miṣran* sebagai "turunlah dari Sinai dan masuklah ke salah satu
kota", dan menutup dengan penjelasan bahwa yang membuat mereka berani
melakukan kekufuran dan pembunuhan itu ialah apa yang ada di dalam diri
mereka, berupa kedurhakaan, permusuhan, dan sikap melampaui batas dalam
kemaksiatan. Pilihan kata "keangkuhan" dan "salah satu kota" dicatat
sebagai jejak leksikal, bukan sebagai uraian tafsir (D-37).

**Kemenag (tahlili):** ketika Bani Israil tersesat di padang pasir Sinai,
mereka berkata kepada Musa bahwa mereka tidak tahan terhadap satu jenis
makanan saja, sedang yang ada hanya manna dan salwa (2:57). Mereka berkata
demikian karena keingkaran mereka terhadap Nabi Musa dan kebanggaan
terhadap kehidupan mereka dahulu. Mereka meminta Musa berdoa kepada Tuhan
agar mengeluarkan sayur-sayuran sebagai ganti manna dan salwa; mereka
tidak mau berdoa sendiri, tetapi mengharapkan Musa yang berdoa, karena
mereka memandang Musa orang yang dekat kepada Tuhan dan seorang nabi yang
dapat bermunajat kepada Allah. Sayur-mayur itu banyak terdapat di
kota-kota, tetapi tidak terdapat di padang pasir; sebenarnya permintaan
itu tidak sukar dicari, karena mereka dapat memperolehnya asal saja pergi
ke kota. Musa menolak permintaan itu dengan penuh kekecewaan dan kejengkelan
serta mencela sikap mereka, karena mereka menolak manna dan salwa —
makanan yang sebenarnya mengandung nilai gizi tinggi dan sangat diperlukan
tubuh — diganti dengan sayur-mayur yang lebih rendah gizinya. Musa
menyuruh mereka keluar dari gurun Sinai dan pergi menuju kota; di sana
mereka akan mendapatkan yang mereka inginkan, sebab gurun Sinai — tempat
mereka tinggal sampai batas waktu yang telah ditentukan Allah — tidak dapat
menumbuhkan sayur-sayuran. Mereka tinggal di gurun Sinai itu karena lemah
dan tidak tabah untuk mengalahkan penduduk negeri yang dijanjikan bagi
mereka; mereka akan lepas dari hal yang tidak mereka sukai bilamana
memiliki keberanian memerangi orang-orang di sekitar mereka, yaitu
penduduk bumi yang dijanjikan Allah dan yang Allah jamin memberi
pertolongan kepada mereka. Setelah Allah menceritakan penolakan Musa dan
segala nikmat yang dikaruniakan kepada mereka, ayat ini mengemukakan
beberapa kejahatan keturunan Bani Israil yang datang kemudian: mengingkari
ayat-ayat Allah, membunuh nabi-nabi, dan pelanggaran terhadap hukum Allah;
oleh sebab itu Allah menimpakan kepada mereka kehinaan dan kemiskinan
sebagai wujud kemurkaan-Nya. Sudah semestinya mereka menerima murka Ilahi,
menanggung bencana dan siksaan di dunia dan azab yang pedih di akhirat.
Mereka mendapatkan kehinaan dan kemiskinan karena selalu menolak ayat-ayat
Allah yang telah diberikan kepada Nabi Musa berupa mukjizat yang telah
mereka saksikan sendiri; kedurhakaan dan penolakan mereka terhadap Musa
adalah bukti bahwa ayat-ayat Allah tidak berpengaruh pada jiwa mereka.
Mereka membunuh para nabi dari golongan mereka tanpa alasan yang benar;
memang orang yang berbuat kesalahan kadang meyakini yang diperbuatnya
adalah benar, tetapi perbuatan mereka itu bukan karena salah memahami atau
menafsirkan hukum, melainkan memang dengan sengaja menyalahi hukum-hukum
Allah yang telah disyariatkan dalam agama mereka. Kekufuran terhadap
ayat-ayat Allah dan kelancangan membunuh para nabi itu terjadi karena
mereka banyak melampaui batas ketentuan agama mereka; seharusnya agama
mempunyai pengaruh besar pada jiwa manusia sehingga penganutnya takut
menyalahi perintah Allah; apabila seseorang melampaui peraturan atau
batas-batas agamanya, berarti pengaruh agama pada jiwanya sudah lemah;
semakin sering melanggar, semakin lemah pula pengaruh itu, sampai akhirnya
pelanggaran menjadi kebiasaannya, seolah lupa akan adanya batas-batas
agama, dan akhirnya lenyaplah pengaruh agama dalam hatinya.

**Kemenag (ringkas):** sikap-sikap yang tidak menyenangkan itu: mereka
sudah tidak tahan lagi bila hanya makan dengan satu macam makanan saja
yang tetap dan tidak berubah-ubah, yaitu manna dan salwa; Musa menjawab
dengan nada marah, apakah mereka meminta sesuatu yang buruk sebagai ganti
dari sesuatu yang baik, dengan menukar manna dan salwa yang merupakan
anugerah Allah dengan jenis-jenis makanan yang disebutkan itu; bila itu
yang mereka kehendaki, tinggalkanlah tempat ini dan pergilah ke suatu kota
yang mereka inginkan, pasti di tempat itu mereka memperoleh apa saja sesuai
yang mereka minta. Akibat tidak adanya rasa syukur itu, mereka ditimpa
kenistaan dalam hidup dan kemiskinan dari rezeki atau harta, lalu kembali
mendapat kemurkaan dari Allah yang tidak senang dengan keingkaran mereka.
Kenistaan dan kemiskinan itu terjadi karena mereka tidak mau mensyukuri
nikmat, bahkan sering mengingkari ayat-ayat Allah yang ada di sekitarnya
dan membunuh para nabi tanpa hak. Yang demikian itu akibat sikap dan
tingkah laku yang tidak terpuji, selain karena mereka selalu durhaka dan
melampaui batas dalam segala tindak-tanduknya.

**Pola (2:61):** ketiga mufasir sepakat inti tegurannya ialah menukar yang
lebih baik (manna-salwa, makanan pembebasan yang dijamin Allah) dengan
yang lebih rendah (makanan bumi, makanan masa perbudakan). **Hamka**
menekankan jiwa: kekecilan jiwa, kemanjaan, jiwa budak, dan cita-cita yang
runtuh sampai ke perut; ia satu-satunya yang mencatat qiraat *miṣra*
tanpa tanwin (= Mesir). **Kemenag (tahlili)** menekankan gizi dan
logika permintaan: manna-salwa bergizi tinggi, sayur-mayur lebih rendah
gizinya, dan permintaan itu sebenarnya mudah dipenuhi dengan pergi ke
kota; lalu ia memperluas ke psikologi agama — pelanggaran yang berulang
melemahkan pengaruh agama dalam jiwa sampai lenyap. **Kemenag (ringkas)**
meringkas pola yang sama dengan nada marah Musa dan kenistaan hidup.
**Al-Mishbah:** uraian langsung KOSONG; jejak terjemahannya menekankan
"keangkuhan" sebagai akar sikap itu. Tentang "membunuh para nabi":
Hamka menyebut riwayat 70 nabi yang dibunuh; Kemenag tahlili menyebut
para nabi dari golongan mereka sendiri, dibunuh dengan sengaja menyalahi
hukum (bukan salah tafsir); tidak satu pun dari ketiganya menyebut nama
nabi tertentu pada ayat ini — penyebutan Zakaria dan Yahya hanya ada
dalam *Tafsir al-Jalalayn* (latar, bukan salah satu dari ketiga tafsir).

### §5.3 — QS 2:62 — Orang beriman, Yahudi, Nasrani, dan Sabi'in

**Hamka** (blog Mutiara Zuhud; reproduksi Tafsir Al-Azhar): orang beriman
di sini ialah orang yang memeluk agama Islam, yang telah menyatakan percaya
kepada Nabi Muhammad dan akan tetap menjadi pengikutnya sampai Hari Kiamat.
Tiga golongan lain ialah yang percaya juga kepada Tuhan tetapi dikenal
dengan nama-nama itu. *Yahudi* dibangsakan kepada Yahuda, anak tertua
Nabi Ya'qub — sebab itu mereka disebut juga Bani Israil; nama Yahudi
lebih merupakan agama "keluarga" daripada agama untuk manusia pada
umumnya. *Nasrani* dibangsakan kepada desa tempat Nabi Isa dilahirkan,
Nazaret (Ibrani) atau Nashirah (Arab); menurut riwayat Ibnu Jarir, Qatadah
berpendapat demikian, dan Ibnu Abbas pun menafsirkan demikian.
*Shabi'in*: menurut asal arti kata, orang yang keluar dari agamanya yang
asal dan masuk ke dalam agama lain — sama dengan arti asalnya, murtad;
sebab itu ketika Nabi Muhammad mencela agama nenek-moyangnya yang menyembah
berhala lalu menegakkan paham tauhid, orang Quraisy menuduh beliau telah
*shabi'* dari agama nenek-moyangnya. Menurut riwayat ahli tafsir,
golongan Shabi'in itu satu golongan dari orang-orang yang pada mulanya
memeluk agama Nasrani lalu mendirikan agama sendiri; menurut penyelidikan,
mereka masih berpegang teguh pada cinta-kasih ajaran al-Masih, tetapi di
samping itu mereka mulai menyembah malaikat; kata setengah orang pula,
mereka percaya akan pengaruh bintang-bintang — menunjukkan agama penyembah
bintang-bintang pusaka Yunani memengaruhi perkembangan Shabi'in. Di zaman
sekarang penganut Shabi'in masih terdapat sisa-sisanya di negeri Irak;
mereka menjadi warga negara yang baik dalam Republik Irak. Keempat golongan
dikumpulkan menjadi satu: semuanya tidak merasai ketakutan dan duka-cita
asal saja sudi beriman kepada Allah dan Hari Akhirat, diikuti amal saleh.
Ayat ini tuntunan bagi menegakkan jiwa untuk seluruh orang yang percaya
kepada Allah — baik bernama mukmin/muslim yang telah mengakui kerasulan
Muhammad, atau Yahudi, Nasrani, dan Shabi'in; di sini bertemu syarat yang
mutlak. Syarat pertama: iman kepada Allah dan Hari Pembalasan sebagai inti
ajaran sekalian agama; belum cukup kalau belum dipenuhi syarat kedua, yaitu
beramal saleh — pekerjaan baik yang berfaedah dan bermanfaat, baik untuk
diri sendiri ataupun masyarakat. Mafhum sebaliknya: meskipun dia mengaku
beriman kepada Allah dan mengaku beriman kepada Nabi Muhammad, kalau iman
itu tidak dibuktikannya dengan amal saleh, tidak ada ganjaran dari Tuhan;
demikian juga Yahudi, Nasrani, dan Shabi'in — pengakuan saja, tanpa iman
yang sungguh-sungguh kepada Allah dan Hari Akhirat serta amal saleh, tidak
mendapat ganjaran. Beriman kepada Allah niscaya menyebabkan iman pula
kepada segala wahyu yang diturunkan Allah kepada Rasul-Nya, tidak
membeda-bedakan antara satu rasul dengan rasul yang lain, percaya kepada
keempat kitab yang diturunkan. Dalam sejarah: Abu Bakar, Umar, Usman, Ali,
dan sahabat-sahabat utama telah lebih dahulu menyatakan iman; kemudian
baik di Mekkah maupun setelah berpindah ke Madinah, beberapa orang Yahudi
menyatakan iman pula — Abdullah bin Salam, Ubai bin Ka'ab, dan lain-lain;
orang-orang Nasrani pun menyatakan iman — Tamim ad-Dari, Adi bin Hatim,
kaisar Habsyi (Negus) sendiri, dan beberapa lagi; cuma yang tidak terdengar
riwayatnya ialah orang Shabi'in. Salman al-Farisi pun berpindah dari agama
Majusi, lalu memeluk Nasrani, kemudian menyatakan iman kepada Allah dan
Hari Akhirat dan mengikutinya dengan amal saleh; maka semua yang telah
menyatakan iman dan mengikuti dengan bukti itu, hilanglah rasa takut, cemas,
dan duka-cita. Sebab apabila orang telah berkumpul dalam suasana iman,
dengan sendirinya sengketa akan hilang dan kebenaran dapat dicapai; yang
menimbulkan cemas dan takut ialah apabila pengakuan hanya dalam mulut,
tetapi tidak pernah diamalkan — agama menjadi golongan, bukan dakwah
kebenaran; yang betul hanya aku saja, orang lain salah belaka. Kesan
pertama ayat ini ialah perdamaian dan hidup berdampingan secara damai di
antara pemeluk sekalian agama dalam dunia ini; jangan hanya mengaku Islam,
Yahudi, Nasrani, atau Shabi'in karena keturunan, lalu marah kalau dituduh
kafir, padahal iman kepada Allah dan Hari Akhirat tidak dipupuk dan amal
saleh tidak dikerjakan. Nabi sendiri meninggalkan teladan pergaulan
antaragama yang amat baik: bertetangga dengan orang Yahudi dan beramal
saleh terhadap mereka — pernah beliau menyembelih binatang ternaknya lalu
menyuruh lekas-lekas mengantarkan sebagian daging sembelihannya ke rumah
tetangganya orang Yahudi; ketika utusan Najran Nasrani menghadap beliau ke
Madinah dengan pakaian-pakaian kebesaran agama mereka sehingga terikat
protokol yang memberatkan, beliau suruh tanggalkan saja pakaian itu dan
bercakap lebih bebas; Yahudi dan Nasrani beliau ucapkan dengan kata hormat
*Yā Ahlal Kitāb*. Ayat ini menganjurkan persatuan agama; jangan agama
dipertahankan sebagai golongan, melainkan siapkan jiwa mencari hakikat
kebenaran dengan otak dingin: iman kepada Allah dan Hari Akhirat, diikuti
amal saleh. Kerapkali menjadi kemusykilan: mengapa orang beriman disebut
pertama, lalu Yahudi, Nasrani, dan Shabi'in, kemudian disebutkan semuanya
akan diberi ganjaran apabila beriman lagi? Setengah ahli tafsir mengatakan
yang dimaksud di sini barulah iman pengakuan saja — misalnya mereka telah
mengucapkan dua kalimat syahadat, mengaku dengan mulut, tetapi pengakuan
itu baru pengakuan saja, belum diikuti amalan, belum mengerjakan rukun
Islam yang lima; maka iman mereka itu masih sama saja dengan iman Yahudi,
Nasrani, dan Shabi'in; apalagi orang Islam peta bumi saja atau Islam
turunan. Barulah keempatnya berkumpul menjadi satu apabila semuanya
memperbaharui iman kembali kepada Allah dan Hari Akhirat serta mengikutinya
dengan perbuatan. Apabila telah bersatu mencari kebenaran, pemeluk segala
agama itu akhirnya pasti bertemu pada satu titik kebenaran; ciri khasnya
ialah menyerah diri dengan penuh keikhlasan kepada Allah Yang Satu —
itulah tauhid, itulah ikhlas, dan itulah Islam. Hamka memberi contoh orang
modern yang tadinya Yahudi atau Nasrani lalu pindah ke Islam — Leopold
Weiss (wartawan Austria, kemudian Mohammad Asad), Dr. Clark (ahli ruang
angkasa Amerika, kemudian Dr. Ibrahim Clark), Dr. Barbara Ployer, Malcolm
X — dan sabda Nabi kepada Amr bin al-Ash bahwa Islam menghapuskan
dosa-dosa yang lalu. Hamka menyatakan telah bertahun-tahun mencari tafsir
ayat ini namun belum puas, sampai bertemu riwayat Ibnu Abi Hatim dari
Salman al-Farisi (lihat §5.10) — barulah tafsir ini dirasa puas. Atas dasar
itu ia **menolak** keterangan Ibnu Jarir dan Ibnu Abi Hatim dari Ibnu
Abbas bahwa ayat ini telah mansukh oleh Ali Imran 85 ("barangsiapa mencari
selain Islam sebagai agama, sekali-kali tidak akan diterima daripadanya");
menurut Hamka, Ali Imran 85 bukan menghapus ayat ini melainkan
memperkuatnya, sebab hakikat Islam ialah percaya kepada Allah dan Hari
Akhirat — percaya kepada firman-Nya dan segala rasul-Nya tanpa terkecuali,
termasuk percaya kepada Nabi Muhammad, dan iman itu diikuti amal saleh.
Kalau dikatakan ayat ini dinasikhkan, yang tumbuh ialah fanatik — mengakui
diri Islam walaupun tidak mengamalkannya, dan surga hanya dijamin untuk
kita saja; tetapi kalau dipahami kedua ayat itu lengkap-melengkapi, pintu
dakwah senantiasa terbuka dan kedudukan Islam tetap agama fitrah dalam
kemurniannya. Nabi menegaskan menurut hadis Muslim dari Abu Musa
al-Asy'ari: demi Allah yang diriku dalam genggaman tangan-Nya, tidaklah
mendengar tentang aku seseorang pun dari umat sekarang ini, Yahudi maupun
Nasrani, kemudian tidak mau beriman kepadaku, melainkan masuklah dia ke
dalam neraka. Dengan hadis ini jelas bahwa kedatangan Nabi Muhammad
sebagai penutup sekalian nabi membawa al-Qur'an sebagai penutup sekalian
wahyu; kesatuan umat manusia dengan kesatuan ajaran Allah digenap dan
disempurnakan; kedatangan Islam bukan musuh Yahudi dan Nasrani, melainkan
melanjutkan ajaran yang belum selesai. Maka orang yang mengaku beriman
kepada Allah pasti tidak menolak kedatangan nabi dan rasul penutup itu dan
wahyu yang dibawanya; Yahudi dan Nasrani sudah sepatutnya terlebih dahulu
percaya kepada kerasulan Muhammad apabila keterangan tentang beliau telah
mereka terima; dengan demikian nama mereka telah benar-benar menyerah
(Muslim) kepada Tuhan; tetapi kalau keterangan telah sampai namun mereka
menolak juga, nerakalah tempat mereka kelak, sebab iman mereka kepada
Allah tidak sempurna — mereka menolak kebenaran seorang dari nabi Allah.
Ancaman neraka itu bukan paksaan di dunia, karena bergantung pada
kepercayaan; neraka adalah ancaman di hari akhirat esok karena menolak
kebenaran.

**Quraish Shihab (Al-Mishbah):** teks tafsir langsung **tidak terbaca
penuh pada sesi ini**; yang tersedia ialah poin-poin sekunder berlabel
(D-37), bukan uraian lengkap:
- Menurut artikel tafsiralquran.id yang mengutip Al-Mishbah Jilid I,
  hlm. 207 (nomor halaman DRAF): kata *yahūd* berasal dari bahasa
  Ibrani *yahūdz* (dengan titik di atas huruf *dāl* menjadi *żāl*);
  Quraish Shihab menambahkan bahwa al-Qur'an memakai kata *yahūd*
  dalam konteks kecaman — itulah sebabnya ayat ini, yang menyebut
  mereka dalam konotasi positif, memakai kata *hādū*, bukan *yahūd*.
  Poin yang sama dikutip buku studi Rumah Fiqih ("Menurut Quraish
  Shihab, sudah menjadi *'urf* atau kebiasaan al-Qur'an menyebut mereka
  dengan Yahudi biasanya dalam konotasi yang jelek-jelek, sementara ayat
  ini sedang menyebut mereka dalam konotasi yang positif, sehingga tidak
  menyebut mereka dengan sebutan Yahudi").
- Menurut tesis sekunder (123dok) yang mengutip Al-Mishbah 1:216 (DRAF):
  adanya surga dan neraka merupakan hak prerogatif Allah; setiap kitab
  sudah sempurna pada masanya, jadi seseorang yang menganut kitab sucinya
  pada masanya juga akan menjadi tenang dan bisa masuk surga dengan izin
  Allah; Quraish Shihab mengambil dari az-Zamakhsyari bahwa ayat ini
  mengandung satu makna, dan karena itu bentuk kata *aṣ-ṣābi'ūn* yang
  dipakai di sini bukan *aṣ-ṣābi'īn* seperti pada (ayat lain).
- Terjemahannya atas ayat ini (surahquran.com; bukan teks tafsir):
  "orang-orang Yahudi (yang mengaku beriman kepada Nabi Musa as.),
  orang-orang Nasrani (yang mengaku beriman kepada Nabi Isa as.) dan
  orang-orang Shabi'in (kaum musyrik atau penganut agama dan kepercayaan
  lain)" — glosa "kaum musyrik atau penganut agama dan kepercayaan lain"
  untuk Shabi'in dicatat sebagai jejak leksikal terjemahannya (D-37).
- Selain poin-poin di atas, uraian Al-Mishbah atas 2:62 (khususnya
  pembahasan *man āmana* dan batas berlakunya janji pahala)
  **KOSONG/DRAF pada sesi ini** — tidak diisi dari Hamka atau Kemenag.

**Kemenag (tahlili):** Allah menjelaskan bahwa tiap-tiap umat atau bangsa
pada masa itu yang benar-benar berpegang pada ajaran para nabi mereka
serta beramal saleh akan memperoleh ganjaran di sisi Allah, karena rahmat
dan magfirah-Nya selalu terbuka untuk seluruh hamba-hamba-Nya.
"Orang-orang mukmin" dalam ayat ini ialah orang yang mengaku beriman
kepada Muhammad Rasulullah dan menerima segala yang diajarkannya sebagai
kebenaran dari sisi Allah. *Sabi'in* ialah umat sebelum Nabi Muhammad
yang mengetahui adanya Tuhan Yang Maha Esa dan mempercayai adanya pengaruh
bintang-bintang. Pengertian beriman ialah seperti yang dijelaskan Rasul
ketika Jibril menemuinya: agar kamu beriman kepada Allah,
malaikat-malaikat-Nya, kitab-kitab-Nya, rasul-rasul-Nya, hari Kiamat, dan
kamu percaya qadar baik atau buruk (riwayat Muslim dari Umar). Orang
Yahudi ialah semua orang yang memeluk agama Yahudi; mereka dinamakan
Yahudi karena kebanyakan mereka dari keturunan Yahudi (Yahuda), salah
seorang keturunan Yakub (Israil). Orang-orang Nasrani ialah orang-orang
yang menganut agama Nasrani; kata Nasrani diambil dari nama suatu daerah,
Nasirah (Nazareth) di Palestina, tempat Nabi Isa dilahirkan. Siapa saja di
antara ketiga golongan di atas yang hidup pada zamannya, sebelum kedatangan
Nabi Muhammad, dan benar-benar beragama menurut agama mereka, membenarkan
dengan sepenuh hati akan adanya Allah dan hari Kiamat, mengamalkan segala
tuntutan syariat agamanya, mereka mendapat pahala dari sisi Allah. Sesudah
kedatangan Nabi Muhammad, semua umat manusia diwajibkan beriman kepadanya
dan seluruh ajaran yang dibawanya, yakni dengan menganut Islam.

**Kemenag (ringkas):** **tidak terbaca pada sesi ini** (D-07).

**Pola (2:62):** ketiga mufasir sepakat pada kerangka: janji pahala
diberikan kepada siapa saja — dari keempat golongan yang disebut — yang
memenuhi syarat iman kepada Allah dan hari akhir serta amal saleh; dan
ketiganya sepakat bahwa iman yang dimaksud bukan sekadar pengakuan lisan
atau label golongan. **Perbedaan penekanan:** **Hamka** paling luas dan
paling eksplisit: ia membaca ayat ini sebagai piagam toleransi dan
perdamaian antaragama, menolak nasakh oleh Ali Imran 85, dan menutup
dengan batas yang tegas — iman kepada Allah menuntut iman kepada seluruh
rasul tanpa terkecuali, termasuk Muhammad, sehingga siapa yang keterangan
tentang beliau telah sampai lalu menolak, imannya tidak sempurna; ia juga
satu-satunya yang menguraikan Sabi'in secara panjang (bekas Nasrani yang
mendirikan agama sendiri, menyembah malaikat, percaya pengaruh bintang,
sisa di Irak) dan yang mengangkat soal "mengapa mukmin disebut beriman
lagi" (iman pengakuan vs iman yang dibuktikan amal). **Kemenag
(tahlili)** paling ringkas dan paling tegas soal batas waktu: janji itu
berlaku bagi Yahudi, Nasrani, dan Sabi'in yang hidup **sebelum**
kedatangan Nabi Muhammad dan berpegang pada ajaran nabinya; sesudah
kedatangan beliau, semua manusia diwajibkan beriman kepadanya dengan
menganut Islam; ia mendefinisikan Sabi'in secara singkat sebagai umat
sebelum Nabi Muhammad yang mengetahui Tuhan Yang Maha Esa dan percaya
pengaruh bintang-bintang, dan mendefinisikan iman dengan hadis Jibril
(rukun iman enam). **Al-Mishbah** (sejauh terkutip): menekankan pilihan
kata — *hādū* bukan *yahūd* karena konotasi positif ayat ini — dan
prerogatif Allah atas surga-neraka; uraian lengkapnya KOSONG/DRAF.
Lihat §5.9 untuk pluralitas soal Sabi'in dan cakupan ayat ini.

### §5.4 — QS 2:63 — Perjanjian dan gunung yang diangkat

**Hamka** (blog Mutiara Zuhud; reproduksi Tafsir Al-Azhar): diperingatkan
lagi janji yang telah diikat antara mereka dengan Tuhan: beriman kepada
Allah Yang Tunggal, tidak mempersekutukan dan tidak membuat berhala,
hormat kepada kedua ibu-bapak, jangan berzina dan mencuri. Lalu
diangkatkan gunung ke atas kepala mereka. Setengah ahli tafsir mengatakan
bahwa benar-benar gunung itu diangkat; tetapi setengah penafsiran lagi
menolak penafsiran demikian. Karena Allah Mahakuasa berbuat demikian, dan
itu tidak mustahil bagi Allah; namun yang begitu berisi paksaan — tentu
saja paksaan begitu akan hilang bekasnya kalau gunung itu tidak terangkat
lagi. Tetapi ayat lain, yaitu ayat 171 dari Surat al-A'raf (dalam teks
Hamka tertulis "ayat 170"), memberikan kejelasan apa arti gunung diangkat
di atas mereka itu: "Dan (ingatlah) tatkala Kami angkat gunung itu di atas
mereka, seakan-akan suatu penudung (*ẓullah*), dan mereka sangka bahwa dia
akan jatuh ke atas mereka: ambillah apa yang Kami datangkan kepadamu, dan
ingatlah apa yang ada padanya, supaya kamu terpelihara" (al-A'raf 171).
Ayat ini telah menafsirkan ayat yang tengah diperkatakan: mereka berdiam
di dekat gunung yang tinggi, yang selalu mereka lihat seakan-akan
menudungi mereka dan sewaktu-waktu rasa-rasakan jatuh juga menimpa mereka;
mungkin dari gunung itu selalulah menguap asap, tandanya dia berapi —
menjadi peringatan kepada mereka, demikian pun kepada kita umat manusia
yang tinggal di lereng-lereng gunung berapi, bahwa ancaman Allah selalu
ada; sebab itu peganglah agama yang didatangkan Allah dengan teguh.
Ketahuilah bahwa alam ini selalu mempunyai rahasia-rahasia dan pesawat
(pesawat = alat/tenaga?) yang setiap waktu dapat menghancurkan manusia.
"Dan ingatlah kamu apa yang ada di dalamnya" — yaitu syariat yang tersebut
di dalam Kitab Taurat itu — "supaya kamu semuanya takwa", yakni terpelihara
dari bahaya. Pendeknya, asal betul-betul kamu pegang isi Taurat, pastilah
tidak akan ada selisihmu dengan ajaran Muhammad ini. Peganglah apa yang
Kami berikan kepadamu itu dengan sungguh-sungguh, dengan bersemangat dan
hati-hati; jangan sebagai menggenggam bara panas, terasa hangat dilepaskan;
pegang benar-benar dari hati sanubari, jangan hanya pegangan mulut; ingat
baik-baik apa yang tertulis di dalamnya; jangan hanya mengaku beragama,
padahal isi agama tidak diamalkan. Dengan demikian barulah ada faedahnya
beragama; barulah mereka menjadi orang yang terpelihara atau orang yang
takwa. Ayat ini bagi kaum Muslimin yang telah 14 abad lamanya berjarak
dengan Rasulullah pun dapat diambil bandingan: jangan kita sebagai Bani
Israil di zaman Muhammad mendakwakan diri pengikut Musa, tetapi isi kitab
Musa tidak dipegang sungguh-sungguh; ada janji dengan Tuhan, tetapi janji
itu tidak ditepati. Bukankah kita pun pernah jatuh hina sehingga tanah air
kaum Muslimin dijajah oleh bangsa lain, karena kita tidak lagi memegang isi
al-Qur'an dengan sungguh-sungguh; sehingga ada orang yang lancang menuduh
kemunduran hidup kita karena kita masih saja memegang agama kita, padahal
setelah agama tidak kita pegang sungguh-sungguh lagi baru kita jatuh hina.

**Quraish Shihab (Al-Mishbah):** teks tafsir langsung **KOSONG/DRAF pada
sesi ini** — tidak diisi dari Hamka atau Kemenag (D-37). Jejak sekunder
yang tersedia hanyalah **terjemahannya** atas ayat ini (surahquran.com;
bukan teks tafsir): "Dan (ingatlah), ketika Kami mengambil janji dari kamu
(untuk mengamalkan ajaran Taurat) dan Kami angkatkan (gunung) Thursina di
atas kamu (seraya Kami berfirman): 'Pegang teguhlah apa yang telah Kami
anugerahkan kepada kamu dan ingatlah (amalkan selalu) apa yang ada di
dalamnya supaya kamu bertakwa.'" Dalam terjemahan yang sama pada ayat
paralel, gunung itu digambarkan sebagai naungan ("Kami menjadikan gunung
itu sebagai naungan di atas kalian sampai kalian merasa takut dan tunduk"
— lihat §5.9). Pilihan kata "naungan" dicatat sebagai jejak leksikal,
bukan sebagai uraian tafsir (D-37).

**Kemenag (tahlili):** Allah mengingatkan kembali kesalahan lain dari
nenek moyang orang Yahudi ketika Allah mengambil janji dari mereka, yaitu
bahwa mereka akan beriman dan akan mengamalkan apa yang ada dalam Taurat;
ternyata mereka tidak mengamalkannya, bahkan mengingkarinya. Lalu Allah
mengangkat bukit (Gunung Sinai) ke atas kepala mereka untuk memperlihatkan
kekuasaan-Nya agar mereka beriman kepada-Nya dan berpegang teguh kepada
kitab Taurat itu. Isi perjanjian tersebut berupa perintah Allah kepada
mereka: "Peganglah kitab Taurat dengan sungguh-sungguh dan tetaplah
mengerjakan isinya, pelajarilah Taurat itu, perhatikan isinya dan amalkan
hukum-hukum yang termaktub di dalamnya." Ayat ini memberi pengertian bahwa
orang yang meninggalkan syariat dan meremehkan hukum Allah disamakan
dengan orang yang mengingkari dan menentangnya; maka sudah sepatutnya dia
pada hari Kiamat nanti dikumpulkan dalam keadaan buta — dia tidak dapat
melihat jalan kemenangan dan jalan kebahagiaan (dikutip Taha 20:125–126:
"Ya Tuhanku, mengapa Engkau kumpulkan aku dalam keadaan buta, padahal
dahulu aku dapat melihat?" — "Demikianlah, dahulu telah datang kepadamu
ayat-ayat Kami, dan kamu mengabaikannya, jadi begitu (pula) pada hari ini
kamu diabaikan"). Apabila seseorang mengingkari syariat Allah dan
menyia-nyiakan hukum-Nya, berarti syariat itu tidak mempunyai pengaruh
apa-apa pada jiwanya. Sehubungan dengan pengertian ayat ini dapat
dikatakan bahwa orang-orang yang hanya membaca Al-Qur'an tanpa mengamalkan
isinya tidak mendapat manfaat dari kandungan Al-Qur'an itu; maksud
mengikuti kitab-kitab suci ialah mengamalkan isinya, bukan hanya sekadar
membaca dan melagukannya dengan macam-macam lagu yang merdu. Kemudian
Allah memerintahkan agar Bani Israil berpegang teguh dengan Taurat, selalu
mempelajarinya, dan mengamalkan isinya agar mereka menjadi orang yang
bertakwa.

**Kemenag (ringkas):** **tidak terbaca pada sesi ini** (D-07).

**Pola (2:63):** **Hamka** dan **Kemenag (tahlili)** sepakat isi
perjanjiannya ialah beriman dan mengamalkan Taurat dengan sungguh-sungguh,
bukan sekadar membaca atau mengaku. **Perbedaan pokok ada pada gunung:**
Kemenag tahlili membacanya secara harfiah — Allah mengangkat Gunung Sinai
ke atas kepala mereka untuk memperlihatkan kekuasaan-Nya; Hamka mencatat
kedua pendapat (benar-benar diangkat vs ditolak), lalu memilih penjelasan
lewat al-A'raf 171: gunung itu seakan penudung (*ẓullah*) di atas mereka
yang sewaktu-waktu terasa akan jatuh — ancaman yang terus-menerus, bukan
paksaan sesaat yang bekasnya hilang bila gunung diturunkan; ia menarik
pelajaran kontemporer bagi orang yang tinggal di lereng gunung berapi dan
bagi kaum Muslimin yang tidak lagi memegang al-Qur'an dengan sungguh-sungguh.
**Kemenag** menambahkan konsekuensi akhirat yang spesifik: yang
meninggalkan syariat dan meremehkan hukum Allah disamakan dengan yang
mengingkarinya dan akan dikumpulkan buta pada hari Kiamat (Taha 20:125–126),
serta teguran bahwa membaca al-Qur'an tanpa mengamalkan isinya tidak
memberi manfaat. **Al-Mishbah:** uraian langsung KOSONG; jejak
terjemahannya memakai kata "naungan" untuk gunung itu.

### §5.5 — QS 2:64 — Berpaling sesudah perjanjian; karunia dan rahmat

**Hamka** (blog Mutiara Zuhud; reproduksi Tafsir Al-Azhar): "Kemudian
kamupun berpaling sesudah itu" — janjimu dengan Tuhan telah kamu lupakan;
kesungguhan telah kamu ganti dengan main-main; agama hanya menjadi permainan
mulut, tidak berurat ke hati. "Maka kalau bukan karena karunia Allah dan
belas-kasihan-Nya atas kamu, sesungguhnya telah jadilah kamu dari
orang-orang yang merugi" — belas-kasihan dan karunia Tuhanlah yang
menyebabkan kamu masih ada sekarang, masih ada anak-cucu yang akan
melanjutkan keturunan; kalau tidak, sudah lamalah kamu hancur. Maka selama
kamu sebagai anak-cucu masih ada, keadaan yang telah hancur karena
kesia-siaan nenek moyangmu itu masih dapat kamu perbaiki — yaitu dengan
mengakui kebenaran yang dibawa oleh Muhammad. Sejarah berjalan terus;
undang-undang Tuhan berlaku terus buat umat manusia. Hamka lalu mengaitkan
dengan keadaan kini: Bani Israil telah dapat mendirikan kembali kerajaannya
di tengah Tanah Arab, di Palestina yang telah dipunyai orang Arab Islam
sejak 1.400 tahun dan beratus-ratus tahun sebelumnya dikuasai Romawi dan
Yunani; sudah lebih dari 2.000 tahun orang Yahudi tidak lagi mempunyai
negeri itu, tetapi dengan uang dan pengaruh mereka menguasai pendapat dunia
untuk tidak mengakui negeri Islam itu; tujuh negara Arab kalah berperang
dengan mereka (1948) dan langsung negara Israel berdiri. Ketika ditanya
kepada Presiden Mesir Jamal Abdel Nasser apa sebab tujuh negara Arab dapat
kalah oleh satu negara Israel, Nasser menjawab: "Kami kalah ialah karena
kami pecah jadi tujuh, sedang mereka hanya satu." Pada 1967, ketika buku
*Tafsir Al-Azhar* ini masih dalam cetakan pertama (Juni 1967), Israel
mengadakan serbuan besar-besaran dan dalam enam hari lumpuhlah kekuatan
Arab Islam. Hamka menolak analisa-analisa yang beredar (persenjataan lebih
lengkap, bantuan Barat, nasihat Amerika-Rusia) sebagai sebab utama:
sebab yang utama ialah karena orang Arab khususnya dan orang Islam umumnya
telah lama meninggalkan senjata batin yang jadi sumber kekuatannya — Islam
telah mereka tukar dengan nasionalisme Jahiliyah atau sosialisme ilmiah ala
Marx; bagaimana akan menang orang yang sumber kekuatannya ialah iman, lalu
meninggalkan iman itu; bahkan siapa yang masih mempertahankan ideologi
Islam dituduh reaksioner; nama Nabi Muhammad sebagai pemimpin dan pembangun
bangsa Arab telah lama ditinggalkan, lalu ditonjolkan nama Karl Marx,
seorang Yahudi. Jadi untuk melawan Yahudi mereka buangkan pemimpin mereka
sendiri dan kemukakan pemimpin Yahudi; kesatuan akidah kaum Muslimin telah
dikucar-kacirkan ideologi-ideologi lain, terutama mementingkan bangsa
sendiri. Ahli pikir Islam modern sampai pada kesimpulan bahwa Palestina dan
Baitul Maqdis tidak akan dapat diambil kembali sebelum orang Arab khususnya
dan orang-orang Islam seluruh dunia umumnya mengembalikan pangkalan
pikirannya kepada Islam — sebab baik Yahudi dengan Zionisnya maupun
negara-negara kapitalis dengan Christianismenya, keduanya bergabung
melanjutkan Perang Salib secara modern, bukan menantang Arab karena dia
Arab, melainkan menantang Arab karena dia Islam.

**Quraish Shihab (Al-Mishbah):** teks tafsir langsung **KOSONG/DRAF pada
sesi ini** — tidak diisi dari Hamka atau Kemenag (D-37). Jejak sekunder
yang tersedia hanyalah **terjemahannya** atas ayat ini (surahquran.com;
bukan teks tafsir): "Kemudian, setelah perjanjian itu, kalian berpaling.
Kalau bukan karena karunia dan rahmat Allah, serta penundaan siksa-Nya
yang ditimpakan kepada kalian, tentu kalian akan menjadi orang-orang yang
sesat dan binasa." Glosa "penundaan siksa-Nya" untuk *faḍl* dan *raḥmah*
dicatat sebagai jejak leksikal, bukan sebagai uraian tafsir (D-37).

**Kemenag (tahlili):** sesudah Bani Israil mengambil perjanjian dari Allah
seperti disebutkan pada ayat yang lalu, mereka berpaling dan tidak menepati
perjanjian itu; mereka banyak melanggar ketentuan-ketentuan dalam Taurat,
baik oleh nenek moyang mereka zaman dahulu maupun oleh mereka yang hidup
kemudian. Umpamanya pada zaman mereka hidup di padang pasir yang tandus,
mereka menentang Nabi Musa, menyakitinya, dan melawan segala perintahnya.
Pada masa berikutnya mereka membunuh Nabi Yahya, mengingkari Nabi Isa
bahkan merencanakan akan membunuhnya. Keingkaran mereka terhadap Nabi
Muhammad termasuk bukti penyelewengan mereka dari Taurat. Maka sudah
sewajarnya mereka mendapat azab dari Allah, atau Allah melenyapkan nikmat
dari mereka untuk selama-lamanya. Tetapi Allah tidak berbuat demikian,
karena kasih sayang-Nya: mereka tidak dibinasakan, dan Allah selalu membuka
pintu tobat bagi yang ingin kembali ke jalan yang benar.

**Kemenag (ringkas):** pada awalnya kamu, Bani Israil, taat dengan ajakan
Allah melalui Nabi Musa ini, namun kemudian setelah itu — yaitu pada saat
kamu semua tidak lagi merasakan murka-Nya — kamu berpaling dan tidak lagi
menaati ajaran ini. Maka sekiranya bukan karena karunia Allah berupa
anugerah yang lebih dari semestinya dan bukan pula karena rahmat-Nya
kepadamu dengan selalu membuka pintu tobat, pasti kamu akan langsung diazab
karena keingkaran yang kamu perbuat; bila ini terjadi, sudah pasti kamu
termasuk orang yang rugi di dunia maupun di akhirat. (Poin "rugi di dunia
maupun di akhirat" dan "pada saat tidak lagi merasakan murka-Nya" hanya
ada di versi ringkas.)

**Pola (2:64):** **Hamka** dan **Kemenag** sepakat bahwa berpaling itu
berarti melupakan janji dan melanggar Taurat berulang kali, dan bahwa
mereka selamat dari kebinasaan semata karena karunia dan rahmat Allah.
**Hamka** menekankan kelangsungan keturunan sebagai wujud karunia itu —
selama anak-cucu masih ada, kehancuran masih dapat diperbaiki dengan
mengakui kebenaran yang dibawa Muhammad — lalu menarik pelajaran itu jauh
ke masa kini (kekalahan Arab 1948 dan 1967) sebagai akibat meninggalkan
"senjata batin", yaitu iman. **Kemenag (tahlili)** menekankan daftar
konkret pelanggaran lintas zaman (menentang dan menyakiti Musa di padang
pasir; membunuh Yahya; mengingkari Isa dan merencanakan membunuhnya;
mengingkari Muhammad) dan menekankan pintu tobat yang selalu terbuka
sebagai wujud rahmat. **Kemenag (ringkas)** menambahkan bahwa mereka
berpaling justru ketika tidak lagi merasakan murka Allah, dan bahwa
kerugian itu mencakup dunia maupun akhirat. **Al-Mishbah:** uraian
langsung KOSONG; jejak terjemahannya menafsirkan karunia/rahmat itu
sebagai penundaan siksa.

### §5.6 — QS 2:65 — Pelanggaran hari Sabat; "jadilah kera yang hina"

**Hamka** (blog Mutiara Zuhud; reproduksi Tafsir Al-Azhar): diperingatkan
lagi bagaimana sekumpulan Bani Israil melanggar perintah memuliakan hari
Sabtu — memuliakan hari Sabtu, istirahat bekerja pada hari itu, dan
sediakan diri buat beribadat; memuliakan hari Sabtu adalah salah satu janji
mereka dengan Tuhan. Tetapi mereka mencari helah, memutar hukum dengan
cerdik sekali. Kata setengah ahli tafsir, kejadian ini di danau Thabariyah;
kata setengah di Ailah; kata setengah di Madiyan. Di mana pun tempat
kejadian tidaklah penting, sebab perangai begini bisa saja terjadi di
mana-mana karena hendak menghelah-helah (memutar-mutar) hukum. Menurut
ahli tafsir mereka tinggal di tepi pantai; mereka dilarang mengail atau
memukat di hari Sabtu; segala pekerjaan mesti dihentikan di hari itu.
Mereka dapat akal buruk: mereka pasang lukah hari Jumat petang hari, lalu
mereka bangkitkan pada hari Ahad pagi. Sabtu itu sangat banyak ikan keluar;
rupanya ikan sudah mempunyai naluri bahwa mereka tidak akan dipancing dan
dipukat pada hari Sabtu. Mereka merasa bangga sebab telah dapat
mempermainkan Allah, tetapi mereka tidak tahu bahwa mereka telah celaka
besar lantaran itu. "Maka Kami firmankan: jadilah kamu kera-kera yang
dibenci." Berkata pula ahli tafsir, mereka dikutuk Tuhan sehingga menjadi
kera atau jadi beruk semua; kata setengah penafsir pula, ada yang jadi
babi; kata setengah penafsir pula, ada yang jadi keledai. Tetapi kalau
kita lanjutkan merenungkan ayat itu, jika mereka dikutuk Tuhan menjadi
kera, monyet, beruk, atau babi dan keledai, bukan berarti mesti mereka
bertukar bulu, berubah rupa; tetapi perangai merekalah yang telah berubah
menjadi perangai binatang. Rupa masih rupa manusia, tetapi perangai —
perangai beruk — adalah lebih hina daripada disumpah menjadi beruk
langsung; sebab kalau beruk berperangai beruk, tidaklah heran dan bukanlah
azab; yang azab ialah jika manusia berperangai beruk. Orang tidak benci
kepada beruk berperangai beruk; yang orang benci ialah manusia beruk.
Hamka memberi perumpamaan "beruk tua terpaut" dari Minangkabau (Mubaligh
Duski Samad): beruk yang dipakai menurunkan kelapa, setelah tua dipautkan
di sudut rumah; disuruh memanjat kembali dia tidak kuat lagi, dan belum
juga mati; kerjanya setiap hari hanya mencabuti bulunya sendiri sehingga
tinggal kulit licin seperti baju kaos; tiap orang yang lalu-lintas, walau
Engku Imam atau Engku Lebai sekalipun, selalu dicibirkannya; kalau diberi
makanan, cepat sekali disambutnya; kalau tidak diberi dia menjijir;
berapapun diberikan, disambutnya meskipun perut telah kenyang, namun
makanan itu disimpannya terus dalam lehernya sampai gembung, dan dia masih
saja meminta. Maka penafsir ini (Hamka) tidaklah berpegang pada setengah
ahli tafsir yang menafsirkan bahwa mereka disumpah Tuhan sehingga langsung
bertukar jadi beruk, jalan dengan kaki empat, gigi berganti dengan taring;
tetapi lebih hebatlah azab itu: tubuh tetap tubuh manusia tetapi perangai
sudah menjadi perangai beruk dan kera. Dia datang berkelompok-kelompok ke
ladang orang; bukan saja hasil ladang itu dimakannya sekenyang perut sampai
berlebih dalam lehernya, tetapi batang-batang pisang, ketela, jagung yang
bertemu mereka rusakkan dan patahkan; sesudah hasil mereka ambil, dasar
yang tinggal mereka rusakkan pula sehingga tidak bisa tumbuh lagi; kalau
dikejar mereka pun lari, dan dari tempat jauh mereka menjijir dan mencibir
kepada orang-orang yang mengejarnya; mereka lari dan hilang bersembunyi ke
hutan dengan perut kenyang dengan harta dicuri, lehernya gembung menyimpan
makanan yang dirampok, dan orang yang empunya kebun tinggallah mengutuk dan
menyumpah, karena ditinggalkan dengan dua kerugian — kerugian hasil
ladangnya yang dirampas dan kerugian bekas yang telah hancur rusak, padahal
sudah berbulan-bulan dipelihara karena mengharapkan hasilnya. Bukankah
perangai beruk itu menimbulkan benci? Ada beberapa riwayat penafsiran
tentang Bani Israil yang dikutuk Tuhan menjadi kera atau monyet itu:
menurut riwayat dari Ibnu Ishak, Ibnu Jarir, dan Ibnu Abbas, semua mereka
itu dikutuk sehingga berubah rupa menjadi monyet; tetapi setelah mereka
menjadi monyet itu, mereka tidak bisa makan dan tidak bisa minum, sehingga
tidak sampai tiga hari sesudah perubahan rupa itu, mereka pun mati semua.
Satu riwayat pula dari Ibnul Mundzir, katanya dari Ibnu Abbas juga, bahwa
segala monyet dan segala babi yang ada sekarang ini adalah keturunan
mereka; tetapi pada riwayat Ibnu Mundzir yang diterimanya dari al-Hasan,
keturunan mereka terputus — sebab itu menurut pendapat al-Hasan, kera dan
babi yang ada sekarang tidaklah dari keturunan mereka. Di dalam riwayat
yang lain dari Ibnu Mundzir juga disertai riwayat dari Ibnul Abi Hatim,
yang mereka terima dari Mujahid: "Yang disumpah Tuhan sehingga menjadi kera
dan monyet itu ialah hati mereka, bukan badan mereka" — kejadian ini
sebagai suatu perumpamaan, sebagaimana tersebut dalam ayat "laksana keledai
memikul kitab-kitab" (al-Jumu'ah 5). Maka penafsiran Mujahid yang
diriwayatkan oleh Ibnul Mundzir inilah yang lebih dekat kepada faham saya
(Hamka) sebagai penafsiran sekarang ini.

**Quraish Shihab (Al-Mishbah):** teks tafsir langsung **KOSONG/DRAF pada
sesi ini** — tidak diisi dari Hamka atau Kemenag (D-37). Dua jejak sekunder
berlabel tersedia:
- **Terjemahannya** atas ayat ini (surahquran.com; bukan teks tafsir):
  "Sesungguhnya kalian telah mengetahui orang-orang di antara kelompok
  kalian yang melanggar pada hari Sabtu, yaitu dengan memancing ikan pada
  hari itu. Padahal, hari itu adalah hari libur dan hari raya bagi kalian.
  Kalian tidak boleh bekerja pada hari itu. Kemudian Allah mengganti hati
  orang-orang yang melanggar itu, sehingga mereka menjadi seperti kera
  dalam kecenderungan dan nafsunya. Kami jadikan mereka orang-orang yang
  jauh dari rahmat Allah dan terusir seperti anjing. Mereka akan dijauhi
  dan dihindari orang lain dari pergaulan karena rasa jijik." Pilihan
  "mengganti hati … menjadi seperti kera dalam kecenderungan dan nafsunya"
  dicatat sebagai jejak leksikal yang menunjukkan arah maskh maknawi
  (D-37).
- **Majalah Bilal** (artikel "Hewan") yang menyatakan: mufasir
  kontemporer seperti Quraish Shihab dalam Tafsir Al-Mishbah dan Wahbah
  Zuhayli dalam Tafsir Al-Wajiz menafsirkan hukuman tersebut sebagai
  kiasan sifat — mereka menjadi orang-orang yang hina seperti kera yang
  selalu disingkirkan dan dibenci; sedangkan al-Mahalli dan as-Suyuthi
  dalam Tafsir Jalalayn serta Ibnu Katsir menafsirkan hukuman tersebut
  secara fisik (D-37).

**Kemenag (tahlili):** dalam ketentuan syariat agama Yahudi, pada hari
ketujuh, Sabat (dari bahasa Ibrani *shabbath*, berarti "istirahat"),
orang dilarang mengerjakan apa pun, karena hari itu khusus untuk ibadah;
dalam bahasa Arab *sabt* (Sabtu), dari kata *sabata, yasbitu, sabtan*,
juga berarti "istirahat" atau "tenang". Pada hari itu, setelah "langit,
bumi, dan segala isinya diselesaikan", Tuhan beristirahat; "Lalu Allah
memberkati hari ketujuh itu dan menguduskannya" (Kejadian 2:1–3) — yang
juga dipakai untuk merayakan terbebasnya orang Israil dari perbudakan di
Mesir. Menurut Perjanjian Lama, mereka yang melanggar kekudusan Sabat,
termasuk menangkap ikan pada hari itu, dapat dijatuhi hukuman mati:
"Siapa yang melanggar kekudusan hari Sabat itu pastilah ia dihukum mati,
sebab orang yang melakukan pekerjaan pada hari itu, orang itu harus
dilenyapkan dari antara bangsanya" (Kitab Keluaran 31:14). Pada hari yang
sangat dihormati itu biasanya ikan-ikan bebas bermunculan sehingga menutupi
permukaan air laut, karena hari itu tidak ada orang yang berani mengganggunya;
di luar hari Sabtu ikan-ikan itu menghilang lagi (al-A'raf 7:163). Banyak
mufasir menyebutkan, larangan ini oleh mereka diakali: pada hari-hari
sebelum Sabat mereka membuat kolam besar dan air laut dialirkan ke
dalamnya; pada hari Ahad mereka bekerja mengambil ikan yang sudah terjaring
itu. Tetapi dalam hukum Tuhan mereka tetap melanggar, maka Allah menjatuhkan
hukuman dengan menjadikan mereka kera, sehingga mereka jauh dari kebajikan
serta hina dan rendah. Menurut Mujahid, sebagaimana diriwayatkan oleh Ibnu
Jarir: "Fisik mereka tidak ditukar menjadi kera, tetapi hati, jiwa, dan
sifat merekalah yang dijadikan seperti kera, sehingga mereka tidak dapat
menerima pengajaran dan tidak dapat memahami ancaman." Pada ayat ini mereka
diserupakan dengan kera dan pada ayat lain mereka diserupakan dengan keledai,
sesuai dengan firman Allah: "Perumpamaan orang-orang yang diberi tugas
membawa Taurat, kemudian mereka tidak membawanya (tidak mengamalkannya)
adalah seperti keledai yang membawa kitab-kitab yang tebal" (al-Jumu'ah
62:5). Jumhur ulama berpendapat bahwa mereka benar-benar bertukar wujud
menjadi kera sebagai hukuman terhadap keingkaran mereka. Di dalam riwayat
lain disebutkan bahwa mereka yang diubah menjadi kera tidak beranak, tidak
makan, tidak minum, dan tidak dapat hidup lebih dari tiga hari. Di dalam
Al-Qur'an terdapat ayat yang serupa maksudnya: "Dan di antara mereka (ada)
yang dijadikan kera dan babi dan (orang yang) menyembah Tagut"
(al-Ma'idah 5:60).

**Kemenag (ringkas):** **tidak terbaca pada sesi ini** (D-07).

**Pola (2:65):** ketiga sumber yang tersedia sepakat pada inti kisahnya:
larangan bekerja (menangkap ikan) pada hari Sabat diakali dengan memasang
perangkap sebelum Sabtu dan mengambil hasilnya sesudah Sabtu, dan itu tetap
dihitung pelanggaran. **Perbedaan pokok ada pada hakikat hukuman:**
**Hamka** memilih pendapat Mujahid (hati, bukan badan, yang dijadikan
kera) dan menolak perubahan fisik harfiah — menurutnya azab yang lebih
hebat ialah tubuh tetap manusia tetapi perangai menjadi perangai beruk,
dan ia menguraikan panjang perangai itu lewat perumpamaan "beruk tua
terpaut"; ia juga mencatat riwayat perubahan fisik (Ibnu Ishak, Ibnu
Jarir, Ibnu Abbas: berubah rupa lalu mati dalam tiga hari karena tidak
bisa makan-minum) dan riwayat bahwa kera-babi sekarang adalah keturunan
mereka (ditolak al-Hasan: keturunan terputus). **Kemenag (tahlili)**
menyajikan kedua pendapat secara berdampingan tanpa memutuskan:
Mujahid (fisik tidak ditukar; hati, jiwa, dan sifat dijadikan seperti
kera) dikutip lebih dulu, lalu jumhur ulama (benar-benar bertukar wujud
menjadi kera, tidak beranak, tidak makan-minum, hidup paling tiga hari),
ditambah rujukan al-Ma'idah 5:60; ia juga satu-satunya yang menguraikan
latar Sabat dari Perjanjian Lama (Kejadian 2:1–3, Keluaran 31:14) dan
al-A'raf 7:163. **Al-Mishbah** (jejak sekunder): arahnya maskh maknawi —
terjemahannya berbunyi "Allah mengganti hati … sehingga mereka menjadi
seperti kera dalam kecenderungan dan nafsunya", dan literatur sekunder
menyebutnya menafsirkan hukuman itu sebagai kiasan sifat; teks tafsir
langsungnya KOSONG/DRAF. Tentang tempat kejadian: Hamka mencatat tiga
pendapat (danau Thabariyah, Ailah, Madiyan) dan menyatakan tempat tidak
penting; *Tafsir al-Jalalayn* (latar) menyebut penduduk Eilat/Ayilah dan
kematian sesudah tiga hari. Jangan diputuskan satu (D-20).

### §5.7 — Pola umum kelima ayat (2:61–65)

Kelima ayat ini satu rangkaian dakwah kepada Bani Israil yang hidup pada
masa Nabi Muhammad: diingatkan kembali dosa-dosa nenek moyang (2:61,
2:63–65) lalu dibuka pintu pahala yang sama bagi siapa saja yang memenuhi
syarat (2:62) — pola celaan dan harapan yang berselang-seling. Ayat 2:62
berdiri sebagai jeda di tengah rangkaian celaan: sesudah kehinaan dan
kemurkaan (2:61), sebelum perjanjian yang dikhianati (2:63–64) dan hukuman
Sabat (2:65). Ketiga mufasir sepakat bahwa yang dicela bukan makanan, kota,
atau gunung itu sendiri, melainkan sikap: tidak bersyukur, menukar yang
baik dengan yang rendah, berjanji lalu berpaling, dan menghelah hukum.
Ketiga mufasir juga sepakat bahwa janji pahala 2:62 bersyarat — iman kepada
Allah dan hari akhir yang dibuktikan amal saleh — bukan sekadar label
golongan; dan sepakat bahwa mereka yang melanggar tetap tidak dibinasakan
sekaligus karena karunia dan rahmat Allah (2:64).

### §5.8 — Perbedaan penekanan ketiga mufasir

- **Hamka — jiwa, sejarah, dan masa kini.** Paling panjang dan paling
  retoris. Ia membaca 2:61 sebagai soal jiwa (kekecilan jiwa, kemanjaan,
  jiwa budak, cita-cita yang runtuh sampai ke perut) dan membuat
  perumpamaan dari sejarah Indonesia (zaman penjajah Belanda, perjuangan
  kemerdekaan, pejuang yang masuk kota); 2:62 sebagai piagam toleransi
  dan perdamaian antaragama, dengan penolakan eksplisit terhadap nasakh
  oleh Ali Imran 85 dan penutup yang tegas soal keharusan iman kepada
  seluruh rasul; 2:63–64 sebagai cermin bagi kaum Muslimin sendiri
  (janji tidak ditepati, al-Qur'an tidak dipegang sungguh-sungguh) yang
  ia kaitkan langsung dengan kekalahan Arab 1948 dan 1967; 2:65 sebagai
  soal perangai (manusia beruk lebih hina daripada beruk), dengan
  perumpamaan "beruk tua terpaut" dan pilihan tegas pada pendapat Mujahid
  (maskh maknawi). Ciri khasnya: ia sering mencatat pluralitas pendapat
  lalu menyatakan pilihannya sendiri ("inilah yang lebih dekat kepada
  faham saya").
- **Quraish Shihab — pilihan kata dan kehati-hatian.** Sejauh dapat
  dilacak pada sesi ini, kekhasannya tampak pada pilihan kata: *hādū*
  bukan *yahūd* karena konotasi positif ayat 2:62; *miṣran* sebagai
  "salah satu kota" (2:61); gunung sebagai "naungan" (2:63); *faḍl*
  dan *raḥmah* sebagai "penundaan siksa" (2:64); "Allah mengganti hati
  … menjadi seperti kera dalam kecenderungan dan nafsunya" (2:65).
  Arah keseluruhannya: penekanan pada makna batin dan sikap, bukan pada
  perubahan fisik; dan penegasan bahwa surga-neraka adalah hak
  prerogatif Allah. Namun uraian tafsir langsungnya atas keempat ayat
  (2:61, 2:63, 2:64, 2:65) KOSONG/DRAF pada sesi ini, dan atas 2:62
  hanya tersedia poin-poin sekunder — maka perbandingan ini timpang dan
  tidak boleh disajikan seolah ketiga mufasir terwakili seimbang.
- **Kemenag (tahlili) — sistematis, faktual, dan berjangkauan lintas
  zaman.** Ia paling menekankan data dan sebab-akibat: gizi manna-salwa
  vs sayur-mayur dan logika permintaan yang mudah dipenuhi (2:61);
  batas waktu berlakunya janji 2:62 (sebelum kedatangan Nabi Muhammad vs
  sesudahnya) dan definisi iman lewat hadis Jibril; isi perjanjian dan
  konsekuensi akhirat yang spesifik — dikumpulkan buta pada hari Kiamat
  (2:63, dengan Taha 20:125–126); daftar konkret pelanggaran lintas
  zaman, dari Musa sampai Muhammad, dan pintu tobat yang selalu terbuka
  (2:64); latar Sabat dari Perjanjian Lama dan al-A'raf 7:163 serta
  penyajian dua pendapat tentang kera tanpa memutuskan (2:65). Ia
  satu-satunya yang menguraikan psikologi agama secara sistematis: agama
  yang dilanggar berulang kali kehilangan pengaruhnya dalam jiwa sampai
  lenyap (2:61), dan yang hanya membaca kitab tanpa mengamalkan isinya
  tidak mendapat manfaat (2:63). **Kemenag (ringkas)** merumuskan ulang
  dengan nada yang lebih langsung dan menambahkan dua poin yang hanya ada
  di versi ringkas: berpaling justru ketika tidak lagi merasakan murka
  Allah, dan kerugian di dunia maupun di akhirat (2:64).

### §5.9 — Topik sensitif: pluralitas pendapat berlabel sumber

**1. Siapa Sabi'in (2:62) — dan apakah ayat ini mencakup keselamatan
non-Muslim.**
- *Makna bahasa:* dari *ṣaba'a* — keluar/condong dari satu agama ke
  agama lain; dalam lisan Arab, orang yang masuk Islam disebut *qad
  ṣaba'a* (telah condong dari agama nenek moyangnya). Demikian menurut
  aṭ-Ṭabarī (Juz 1, 444) dan al-Qurṭubī (Juz I, 413), dikutip artikel
  tafsiralquran.id (latar).
- *Hamka:* satu golongan yang pada mulanya memeluk Nasrani lalu
  mendirikan agama sendiri; masih berpegang pada cinta-kasih ajaran
  al-Masih tetapi mulai menyembah malaikat; setengah orang berkata mereka
  percaya pengaruh bintang-bintang (pengaruh agama penyembah bintang
  pusaka Yunani); sisa-sisanya masih ada di Irak.
- *Kemenag (tahlili):* umat sebelum Nabi Muhammad yang mengetahui adanya
  Tuhan Yang Maha Esa dan mempercayai adanya pengaruh bintang-bintang.
- *Terjemahan Quraish Shihab:* "kaum musyrik atau penganut agama dan
  kepercayaan lain" (jejak leksikal, D-37).
- *Latar (bukan ketiga tafsir):* Mujahid dan al-Hasan — sekte yang
  mengambil sebagian ajaran Majusi bercampur Yahudi, bukan Ahli Kitab
  (sembelihan dan wanita mereka tidak halal); Qatadah — menyembah malaikat
  dan salat lima kali sehari kepada matahari; pendapat lain — meyakini
  Allah Pencipta tetapi menyembah bintang-bintang; Ibnu Katsir (dari
  Mujahid) — golongan di antara Majusi, Yahudi, dan Nasrani; Abu
  al-'Aliyah dan Abu Ja'far ar-Razi — menyembah malaikat, membawa Zabur,
  salat menghadap kiblat, menyembah bintang, dan menganggap Allah
  menyerahkan urusan bumi kepada bintang-bintang.
- *Cakupan janji pahala:* **Hamka** — janji berlaku bagi keempat golongan
  yang memenuhi dua syarat (iman kepada Allah dan Hari Akhirat + amal
  saleh), ayat ini bukan mansukh oleh Ali Imran 85 melainkan diperkuat
  olehnya, tetapi iman kepada Allah menuntut iman kepada segala rasul
  tanpa terkecuali termasuk Muhammad; siapa yang keterangan tentang beliau
  telah sampai lalu menolak, imannya tidak sempurna dan nerakalah
  tempatnya (hadis Muslim dari Abu Musa al-Asy'ari). **Kemenag
  (tahlili)** — janji berlaku bagi Yahudi, Nasrani, dan Sabi'in yang hidup
  pada zamannya sebelum kedatangan Nabi Muhammad dan benar-benar beragama
  menurut agamanya; sesudah kedatangan beliau, semua manusia diwajibkan
  beriman kepadanya dengan menganut Islam. **Al-Mishbah** (sekunder) —
  surga dan neraka hak prerogatif Allah; setiap kitab sempurna pada
  masanya (1:216, DRAF). Jangan diputuskan satu (D-17).

**2. Makna "turunlah ke suatu kota" / *ihbiṭū miṣran* (2:61) — kota
tertentu atau sembarang kota.**
- *Hamka:* "pergilah ke kota besar" — teguran keras: keluar dari kelompok,
  menyediakan diri jadi budak kembali, melepaskan cita-cita; ia mencatat
  qiraat al-Hasan, Aban bin Taghlib, dan Thalhah bin Mushrif yang membaca
  *miṣra* tanpa tanwin, sehingga artinya "pulanglah kembali ke Mesir"
  (D-10: qiraat di luar Hafs seluruhnya DRAF; hanya dicatat sebagai lokus
  wajib-periksa).
- *Kemenag (tahlili):* pergi menuju kota (mana pun) — sayur-mayur banyak
  terdapat di kota-kota, tidak di padang pasir; permintaan itu mudah
  dipenuhi asal pergi ke kota. *Kemenag (ringkas):* "pergilah ke suatu
  kota yang mereka inginkan".
- *Terjemahan Quraish Shihab:* "turunlah dari Sinai dan masuklah ke salah
  satu kota" (jejak leksikal, D-37).
- *Latar:* *Tafsir al-Jalalayn* — "pergilah ke salah satu kota di antara
  kota-kota"; *al-Mukhtaṣar* — "keluarlah dari daerah ini ke desa mana
  pun". Jangan diputuskan satu (D-16).

**3. Hakikat pengangkatan gunung (2:63) — harfiah atau kiasan.**
- *Kemenag (tahlili):* harfiah — Allah mengangkat bukit (Gunung Sinai) ke
  atas kepala mereka untuk memperlihatkan kekuasaan-Nya.
- *Hamka:* mencatat kedua pendapat (benar-benar diangkat vs ditolak),
  lalu memilih penjelasan lewat al-A'raf 171 — gunung itu seakan penudung
  (*ẓullah*) di atas mereka yang sewaktu-waktu terasa akan jatuh; ancaman
  yang terus-menerus, bukan paksaan sesaat. Ia menolak paksaan sesaat
  karena bekasnya hilang bila gunung diturunkan.
- *Terjemahan Quraish Shihab:* "Kami menjadikan gunung itu sebagai
  naungan di atas kalian sampai kalian merasa takut dan tunduk" (jejak
  leksikal, D-37).
- *Latar:* *Tafsir al-Jalalayn* — "Kami cabut dari dasarnya untuk
  ditimpakan kepadamu, yakni tatkala kamu tidak mau berikrar";
  *al-Mukhtaṣar* — "Kami angkat gunung itu di atas kalian untuk
  menakut-nakuti dan memperingatkan kalian". Jangan diputuskan satu
  (D-18).

**4. Makna "jadilah kera yang hina" (2:65) — perubahan fisik harfiah vs
kiasan/maskh maknawi.**
- *Hamka:* memilih maskh maknawi — yang dijadikan kera ialah hati mereka,
  bukan badan mereka (Mujahid, diriwayatkan Ibnul Mundzir dan Ibnul Abi
  Hatim); perangai berubah menjadi perangai beruk sedang rupa tetap
  manusia; ia menolak perubahan fisik harfiah sebagai pegangan, sambil
  mencatat riwayat perubahan fisik (Ibnu Ishak, Ibnu Jarir, Ibnu Abbas:
  berubah rupa, lalu mati dalam tiga hari) dan riwayat keturunan kera-babi
  (ditolak al-Hasan).
- *Kemenag (tahlili):* menyajikan keduanya tanpa memutuskan — Mujahid
  (fisik tidak ditukar; hati, jiwa, dan sifat dijadikan seperti kera)
  dikutip lebih dulu, lalu jumhur ulama (benar-benar bertukar wujud menjadi
  kera; tidak beranak, tidak makan-minum, hidup paling tiga hari), ditambah
  al-Ma'idah 5:60.
- *Al-Mishbah* (jejak sekunder): maskh maknawi — terjemahannya "Allah
  mengganti hati … sehingga mereka menjadi seperti kera dalam kecenderungan
  dan nafsunya"; literatur sekunder (Majalah Bilal) menyebutnya kiasan
  sifat. Teks tafsir langsung KOSONG/DRAF (D-37).
- *Latar:* *Tafsir al-Jalalayn* — perubahan fisik harfiah ("jadilah kalian
  kera yang hina" artinya yang terkucil; terlaksana dan setelah tiga hari
  mereka menemui kematian); *al-Mukhtaṣar* — "Allah merubah wujud mereka
  menjadi kera yang hina". Jangan diputuskan satu (D-20).

**5. Apa yang dimaksud "membunuh para nabi" (2:61).**
- *Hamka:* para nabi yang menunjuki mereka jalan yang benar; menurut
  riwayat, tidak kurang dari 70 nabi yang telah mereka bunuh selama riwayat
  Bani Israil.
- *Kemenag (tahlili):* para nabi dari golongan mereka sendiri, dibunuh
  tanpa alasan yang benar dan dengan sengaja menyalahi hukum Allah (bukan
  karena salah memahami hukum); pada 2:64 ia menyebut contoh lintas zaman:
  membunuh Nabi Yahya, mengingkari Nabi Isa dan merencanakan membunuhnya.
- *Al-Mishbah:* uraian langsung KOSONG/DRAF; terjemahannya hanya menyebut
  "membunuh para nabi" tanpa nama (D-37).
- *Latar:* *Tafsir al-Jalalayn* menyebut Nabi Zakaria dan Yahya sebagai
  contoh. Jangan diputuskan satu daftar nama (D-16).

**6. Apa yang dimaksud "melanggar hari Sabat" (2:65).**
- *Hamka:* dilarang mengail atau memukat di hari Sabtu; helahnya memasang
  lukah Jumat petang dan membangkitkannya Ahad pagi; ikan banyak keluar
  pada hari Sabtu; tempat kejadian diperselisihkan (danau Thabariyah, Ailah,
  Madiyan) dan menurutnya tidak penting.
- *Kemenag (tahlili):* larangan bekerja apa pun pada hari Sabat (Ibrani
  *shabbath*, "istirahat"); helahnya membuat kolam besar dan mengalirkan
  air laut ke dalamnya sebelum Sabat, lalu mengambil ikan yang terjaring
  pada hari Ahad; ikan-ikan bebas bermunculan menutupi permukaan air pada
  hari Sabtu dan menghilang di luar Sabtu (al-A'raf 7:163); menurut
  Perjanjian Lama pelanggaran Sabat dapat dihukum mati (Keluaran 31:14).
- *Al-Mishbah* (jejak terjemahan): "memancing ikan pada hari itu", padahal
  hari itu hari libur dan hari raya, tidak boleh bekerja (D-37).
- *Latar:* *Tafsir al-Jalalayn* menyebut penduduk Eilat/Ayilah. Jangan
  diputuskan satu tempat atau satu bentuk helah (D-20).

### §5.10 — Asbabun nuzul

- **2:62 — DRAF (sumber sekunder).** Ibnu Katsir dalam *Tafsir al-Qur'an
  al-Azim* Juz I, hlm. 284 (dikutip artikel tafsiralquran.id) mengutip
  riwayat Ibnu Abi Hatim: Salman al-Farisi bertanya kepada Nabi tentang
  teman-teman seagamanya dahulu — cara salat dan ibadah mereka — lalu
  turunlah ayat ini. As-Saddi menambahkan versi lain: Salman menceritakan
  teman-temannya yang salat, puasa, dan beriman kepada nabi yang kelak
  diutus; Nabi menjawab "Wahai Salman, mereka termasuk ahli neraka";
  jawaban itu memberatkan Salman, lalu turunlah ayat ini. **Hamka
  sendiri** mengutip riwayat Ibnu Abi Hatim dari Salman ini sebagai dasar
  kepuasannya menafsirkan ayat 2:62. Karena seluruh rantai ini hanya
  sampai melalui sumber sekunder pada sesi ini, statusnya **DRAF** dan
  tidak boleh tampil sebagai sebab turun yang tervalidasi (D-08).
- **2:61, 2:63, 2:64, 2:65 — tidak ada asbabun nuzul.** Tidak satu pun
  dari ketiga tafsir yang dibaca menyebutkan sebab turun untuk keempat
  ayat ini. Kisah Musa dan Bani Israil di sini adalah qiṣaṣ (kisah umat
  terdahulu), bukan sebab turun — tidak disajikan sebagai sebab turun.

**Rujukan lintas-surah yang dipakai para mufasir pada rentang ini:**
Ali Imran 85 (Hamka, soal nasakh 2:62); al-A'raf 171 (Hamka, soal
gunung 2:63); Taha 20:125–126 (Kemenag, soal buta di hari Kiamat 2:63);
al-A'raf 7:163 (Kemenag, soal ikan hari Sabtu 2:65); al-Jumu'ah 62:5
(Hamka dan Kemenag, soal keledai memikul kitab 2:65); al-Ma'idah 5:60
(Kemenag, soal kera dan babi 2:65); al-Ma'idah 69 dan al-Hajj 17
(buku Rumah Fiqih, sebagai ayat kembar 2:62 — latar, bukan ketiga
tafsir). Jangan jadikan rujukan lintas-surah itu sebagai "tafsir"
tanpa label perbandingan.

## §6 — Qiraat (seluruh lapisan selain Ḥafṣ berstatus DRAF, tanpa tabel varian)

**Prinsip (sesuai standar):** semua lapisan qiraat selain Ḥafṣ adalah DRAF.
Daftar ini hanya lokus wajib-periksa ke sumber primer — **bukan tabel varian**.
Tidak ada bacaan alternatif yang dicatat di sini dari ingatan atau agregator.
Sumber primer wajib-periksa: Ibn Mujāhid, *Kitāb al-Sabʿah*; al-Dānī,
*al-Taysīr*; al-Syāṭibī, *al-Syāṭibiyyah*; Ibn al-Jazarī, *al-Nasyr* dan
*al-Ṭayyibah*; mushaf Warsy dan Qālūn cetak. Lokus disusun per ayat mengikuti
urutan teks.

### 2:61
1. *lan naṣbira* — *lan* + muḍāriʿ (naṣb) — periksa bacaan perawi pada *naṣbira*
   (vokal akhir dan maddah).
2. *yukhrij lanā mimmā tunbitu al-arḍu* — *tunbitu* muḍāriʿ dengan mīm kecil
   iqlab (U+06E2) pada Tanzil; periksa bacaan iqlab/ikhfā' dan vokal *tunbitu*.
3. *waqiththā'ihā wafūmihā waʿadasihā wabaṣalihā* — maddah kecil U+06E4 pada
   *waqiththā'ihā* di Bimas; periksa maddah dan hamzah pada kelima kata makanan.
4. *atastabdilūna* — hamzah istiʿlām dengan *a-* + *tastabdilūna*; periksa
   bacaan hamzah dan maddah pada *atastabdilūna*.
5. *ihbiṭū miṣran* — *miṣran* nakirah dengan tanwīn; periksa bacaan *miṣran*
   (apakah ada bacaan tanpa tanwīn / nama diri). Hamka mencatat qiraat
   al-Hasan, Aban bin Taghlib, dan Thalhah bin Mushrif membaca *miṣra*
   tanpa tanwin (= Mesir) — hanya lokus wajib-periksa, bukan klaim varian
   tervalidasi (D-10).
6. *waḍuribat ʿalayhim adh-dhillah wal-maskanah* — pasif *waḍuribat*; periksa
   bacaan vokal awal *ḍuribat* dan maddah pada *adh-dhillah*.
7. *wabā'ū bi-ghaḍabin minallāh* — maddah kecil U+06E4 pada *wabā'ū* di Bimas;
   periksa maddah dan hamzah pada *wabā'ū*.
8. *wayaqtulūna an-nabiyyīn bi-ghayri al-ḥaqq* — *an-nabiyyīn* dengan tanda
   U+06E7 pada Tanzil (U+0656 pada Bimas); periksa bacaan *nabiyyīn* (tasydīd
   yā' dan maddah).

### 2:62
9. *wa-an-naṣārā wa-aṣ-ṣābi'īn* — *aṣ-ṣābi'īn* manṣūb dengan tatweel (Tanzil
   ×1; Bimas ×2 — lihat D-43) dan hamzah di atas U+0654; periksa bacaan
   *ṣābi'īn* vs *ṣābi'ūn* (bandingkan 5:69) pada tiap qiraat.
10. *wal-yawmil-ākhir* — *al-ākhir* dengan tatweel dan hamzah di atas U+0654;
    periksa bacaan *ākhir* (maddah dan hamzah).
11. *walā khawfun ʿalayhim walā hum yaḥzanūn* — *khawfun* marfū' dengan tanwīn;
    periksa bacaan *khawfun* dan *yaḥzanūn*.

### 2:63
12. *warafaʿnā fawqakumu aṭ-ṭūr* — *aṭ-ṭūr* dengan maddah U+0653 (*ātaynākum*
    juga); periksa bacaan *ṭūr* (maddah dan vokal).
13. *khudhū mā ātaynākum bi-quwwatin wa-udhkurū mā fīhi* — *ātaynākum* dengan
    maddah U+0653 (Bimas) / U+0653 (Tanzil); periksa bacaan *ātaynākum* dan
    *udhkurū*.

### 2:64
14. *thumma tawallaytum min baʿdi dhālika* — *tawallaytum* bentuk V (tafaʿʿala);
    periksa bacaan *tawallaytum* (tasydīd waw).
15. *falawlā faḍlullāhi ʿalaykum waraḥmatuhū* — *waraḥmatuhū* dengan ṣilah waw
    kecil U+06E5 (Tanzil) / U+0657 (Bimas); periksa ṣilah pada *raḥmatuhū*
    dan bacaan *faḍlullāh*.
16. *lakuntum mina al-khāsirīn* — *al-khāsirīn* dengan tatweel? (Tanzil 2:64
    tatweel ×0; Quran.com ×1) — periksa bacaan *khāsirīn* dan maddah.

### 2:65
17. *walaqad ʿalimtumu alladhīna iʿtadaw minkum fī as-sabt* — *iʿtadaw* bentuk
    VIII; periksa bacaan *iʿtadaw* dan *as-sabt* (tasydīd dan maddah).
18. *faqulnā lahum kūnū qiradatan khāsi'īn* — *khāsi'īn* dengan tatweel dan
    hamzah (U+0654 Tanzil / U+0655 Bimas); periksa bacaan *khāsi'īn* dan
    *qiradah*.

### Lokus lintas-ayat (struktur)
19. **Waqf U+06D7 di dalam Tanzil (2:61 ×3)** — periksa apakah waqf *ṣaḥ* /
    *ja'iz* pada lokus-lokus itu berbeda antar-mushaf (lihat D-42, D-27).
20. **Ṣilah pada *waraḥmatuhū* (2:64) dan *an-nabiyyīn* (2:61)** — periksa
    ṣilah (U+06E5/U+06E6 Tanzil vs U+0656/U+0657 Bimas) pada mushaf Warsy/Qālūn
    (lihat D-28).
21. **Maddah kecil U+06E4 pada *waqiththā'ihā* dan *wabā'ū* (2:61)** — periksa
    apakah maddah ini muncul di mushaf Warsy/Qālūn atau hanya di Bimas (lihat
    D-28).

## §7 — Daftar butir DRAF bernomor (gabungan — validasi manusia sebelum publikasi)

**Cara baca:** setiap butir harus diubah menjadi DITELAAH lalu TERVALIDASI
oleh manusia (dengan sumber yang dicatat) sebelum tampil sebagai rujukan.
Selama berstatus DRAF, butir itu tidak boleh dikutip sebagai data final.
Penomoran mengikuti pemetaan dossier sebelumnya: D-01–D-13 standar
(sejajar dossier 2:1–5), D-14 pemenggalan waqf, D-15 i'rāb penentu makna,
D-16–D-20 topik tafsir khusus perikop ini, D-21–D-36 tambahan spesifik
bagian ini, D-37–D-47 tambahan dari giliran ini dan dari rekonsiliasi koordinator.

### D-01 — Encoding Arab: tatweel 5× pada rentang ini (terbanyak sejauh ini); dagger alif dan alif waslah berbeda posisi dengan Bimas
Hitungan programatis dari berkas Tanzil asli: tatweel **5×** (2:61 ×2, 2:62 ×2,
2:65 ×1) — deret antar-rentang kini 0× (2:26–30) / 4× (2:31–35) / 1× (2:36–40) /
1× (2:41–45) / 1× (2:46–50) / 0× (2:51–55) / 0× (2:56–60) / **5× (2:61–65)** —
distribusi tidak merata, jangan digeneralisasi. Dagger alif 17, alif waslah 25,
maddah U+0653 3, mīm kecil iqlab U+06E2 ×3, nol kecil 10, ṣilah waw kecil U+06E5 ×1,
ṣilah yā' kecil U+06E6 ×0, alif maqṣūrah 7, tanda kecil U+06E7 ×1, rub' ×0,
waqf U+06D6 ×2 + U+06DA ×1 + U+06D7 ×3. Bimas berbeda: alif waslah **0** di semua
ayat (diganti alif biasa), nol kecil **0** (Bimas tidak memakai nol kecil), dagger
alif total 22 (2:61 Bimas 10 vs Tanzil 8 — Bimas menulis *Allāh* dengan dagger
alif), tatweel Bimas 3 (2:62 ×2 dalam satu token, 2:65 ×1; 2:61 ×0 — lihat D-43),
maddah Bimas U+06E4 ×2 + U+0653 ×1 (lihat D-28). Lokus rawan: *bi-āyāti /
an-nabiyyīn* (tatweel + U+06E7, 2:61); *aṣ-ṣābi'īn / al-ākhir* (tatweel, 2:62);
*khāsi'īn* (tatweel + hamzah, 2:65); *tunbitu / min baqlihā / min baʿdi* (mīm
kecil iqlab, 2:61/2:64); *waraḥmatuhū* (ṣilah waw kecil, 2:64); *mīthāqakum /
ātaynākum* (maddah, 2:63). Kelima lokus tatweel Tanzil berdiri sebelum hamzah
(ـٔ) — pola yang konsisten pada rentang ini. **Yang harus dilakukan:**
bandingkan hitungan ini dengan Mushaf Madinah cetak; tetapkan satu teks sumber;
larang normalisasi diam-diam (mis. mengganti dagger alif menjadi alif biasa,
menghapus nol kecil, atau menyalin ortografi Bimas yang disederhanakan ke kolom
Arab); catat hasil hitungan ini berdampingan dengan hitungan rentang sebelumnya
sebagai bukti ketidakmerataan, bukan sebagai pola.

### D-02 — Rasm 'Utsmānī vs imla'i: pilihan standar tampilan belum diputuskan
Seperti pada 2:1–5 s.d. 2:56–60, pilihan ini belum diputuskan di lab — dan
keputusan 2:1–5 harus dipakai konsisten di sini. Pada 2:61–65 perbedaannya nyata:
Bimas menulis *yā mūsā* sebagai يَا مُوْسٰى (2:61) vs Tanzil يَٰمُوسَىٰ; Bimas
menulis *Allāh* dengan dagger alif vs Tanzil tanpa; Bimas 0 alif waslah vs Tanzil
25; Bimas 0 nol kecil vs Tanzil 10; Bimas memakai maddah U+06E4 (2:61) dan ṣilah
U+0656 (2:61) / U+0657 (2:64) di tempat Tanzil memakai U+0653, U+06E7, dan U+06E5;
Bimas menulis *khāsi'īn* (2:65) dengan hamzah di bawah U+0655 vs Tanzil hamzah di
atas U+0654; Bimas menulis *aṣ-ṣābi'īn* (2:62) dengan tatweel ganda dalam satu
token vs Tanzil satu tatweel di *aṣ-ṣābi'īn* dan satu di *al-ākhir*. Bila prototipe
menampilkan rasm 'Utsmānī di kartu ayat tetapi imla'i di keping kata / panel detail
(atau sebaliknya), pengguna akan mengira ada dua kata yang berbeda. Perhatian
khusus: *khāsi'īn* (2:65) vs *khāsi'īn* (7:166) adalah kata yang sama dan harus
dieja selaras; *aṣ-ṣābi'īn* (2:62, manṣūb) vs *aṣ-ṣābi'ūn* (5:69, marfū') adalah
dua i'rāb berbeda untuk kata yang sama — jangan diseragamkan (lihat D-21).
**Yang harus dilakukan:** putuskan satu standar (atau dua lapisan berlabel) yang sama
dengan 2:1–5; daftar semua kata 2:61–65 yang ejaannya berbeda antara kedua rasm
dari berkas Tanzil dan laman Bimas, bukan dari ingatan.

### D-03 — Tanda waqf antar mushaf berbeda codepoint-nya; mana yang ditampilkan belum diputuskan
Inventarisasi sudah dilakukan pada giliran ini (lihat D-27): posisi waqf Tanzil dan
Bimas **sepakat pada 2:61 (5/5) dan 2:65 (0/0), tetapi BERBEDA pada 2:62, 2:63,
dan 2:64** — Bimas menambah waqf pada 2:62 (sesudah *rabbihim*) dan 2:63 (sesudah
*aṭ-ṭūr*) yang tidak ada di Tanzil, dan Bimas tidak memuat waqf Tanzil pada 2:64
(sesudah *dhālika*). Codepoint-nya juga berbeda: Tanzil memakai ۖ (U+06D6) ×2,
ۚ (U+06DA) ×1, dan ۗ (U+06D7) ×3 — Tanzil sendiri memakai U+06D7 (lihat D-42);
Bimas memakai ۗ (U+06D7) ×6 dan ۚ (U+06DA) ×1. Tanda waqf bukan hiasan — ia
memengaruhi pemenggalan perintah 2:61 dan 2:63 serta pemenggalan janji 2:62;
lihat D-14. 'Ain kecil U+08D6 di akhir 2:61 (Bimas) bukan tanda waqf — lihat D-35.
**Yang harus dilakukan:** putuskan lapisan tampilan; bila keterangan waqf
dicantumkan, rujuk kitab waqf; nyatakan status tiap tanda yang hanya ada di satu
mushaf (di sini: waqf Bimas 2:62 dan 2:63, waqf Tanzil 2:64); pisahkan penanda
rub' dan penanda 'ain kecil dari tanda waqf dalam tampilan.

### D-04 — Konsistensi transliterasi: satu sistem Kemenag SKB 1987, jangan campur — transliterasi Bimas sudah diambil, tetap DRAF sampai cetakan
Sistem Kemenag (SKB No. 158/1987 dan No. 0543b/U/1987) memakai Ṡ, Ż, Ṣ, Ḍ,
Ṭ, Ẓ, sy, kh, ', ', ā/ī/ū. Transliterasi Bimas 2:61–65 sudah diambil langsung
dari laman Bimas (lihat §3) — tetapi tetap DRAF sampai dicocokkan ke
PDF LPMQ 2019. Titik rawan yang sudah terlihat: asimilasi antar-kata yang tidak
konsisten ("tumbitul-arḍu" 2:61 — iqlab ditulis *m* — vs "fa inna" memakai spasi
pada 2:61 dan "falau lā" memakai spasi pada 2:64); spasi sesudah hubung pada
"yaqtulūnan- nabiyyīna" 2:61 dan "wal- yaumil-ākhiri" 2:62 (anomali yang sama
seperti "wadkhulul- bāba" 2:58); "(a)"/"(un)" akhir ayat ("khair(un)",
"minallāh(i)", "ya‘tadūn(a)", "yaḥzanūn(a)", "tattaqūn(a)", "minal-khāsirīn(a)",
"khāsi'īn(a)"); penulisan *ż* untuk żāl (*lażīna, żālika*); penulisan *ṡ* untuk
ṡā' (*ṡumma, qiṡṡā'ihā*); penulisan *ṣ* untuk ṣād (*naṣbira, baṣalihā*); hamzah
pada *āyātillāhi* dan *al-ākhir* jangan hilang; "qāla atastabdilūnal-lażī" (2:61)
dan "‘alimtumul-lażīna‘tadau" (2:65) — asimilasi tanpa spasi. Transliterasi
tabel anotasi §4 memakai gaya QAC, bukan SKB 1987 — jangan dicampur; kolom Arab
otoritatif tetap Tanzil (§3). **Yang harus dilakukan:** audit
tiap kata 2:61–65 terhadap tabel SKB 1987 dan cetakan LPMQ 2019; tetapkan bentuk
baku; putuskan perangkaian antar-kata yang tidak konsisten; periksa asimilasi
antar-kata; jangan campur dengan sistem QAC/Quran.com (termasuk *wa-idh* QAC
untuk 2:61 dan 2:63 vs *wa iż* Bimas).

### D-05 — Edisi terjemahan: Kemenag 2019 vs pra-2019 vs redaksi ketiga (Quran.com resource 33) — ketiganya terbukti beredar untuk rentang ini
Bacaan langsung Bimas (2019) berbeda dari Quran.com API resource 33 pada
**2:61, 2:62, 2:64, dan 2:65, dan berbeda kecil pada 2:63** (perbandingan lengkap
di §3.7 dan D-45). Pola sistematis resource 33 (pembuka "Dan", "Kami ampuni/turunkan"
vs "Kami mengampuni/menurunkan", "bagi" vs "kepada", penghilangan "selalu")
berlaku sebagai alat uji di sini — kecuali pada 2:63 yang paling dekat dengan
2019. Label "Edisi Penyempurnaan 2019" tidak tampak eksplisit pada laman Bimas
(0 kemunculan "2019", "Penyempurnaan", "LPMQ") — atribusi 2019 tetap DRAF.
Untuk bahasa Inggris, Saheeh International (resource 20) diambil lengkap; ejaan
nama ("Saheeh" vs "Sahih") dan edisi/revisinya belum terverifikasi; kurung siku
Saheeh pada 2:61–2:63 hanya ada di Quran.com — periksa ke cetakan Saheeh apakah
itu bagian dari terjemahan atau tambahan Quran.com. **Yang harus dilakukan:**
verifikasi tiap ayat terhadap cetakan/PDF resmi Kemenag 2019; verifikasi Saheeh
International langsung ke quran.com/cetakan; tetapkan ejaan dan edisi Saheeh
International; jangan salin terjemahan dari agregator; **jangan sebut Quran.com
resource 33 sebagai "2019"**; verifikasi nomor dan bunyi catatan kaki Kemenag
2019 no. 29–30 ke cetakan 2019 (sudah terverifikasi ke laman Bimas, lihat D-31).

### D-06 — Konvensi pencatatan akar: 61 akar (59 TERVALIDASI, 2 DRAF) + Allāh DRAF + Mūsā PN; cakupan verifikasi morfologi lihat D-47
Hitungan token final: 123 token = 73 berkonten berakar + 47 fungsi tanpa akar +
3 nama diri. Daftar akar (§4.7): **61 akar berbeda, 61 lema; 59 TERVALIDASI +
2 DRAF** (a-l-h, ʾ-kh-r — keduanya warisan, diperdebatkan). Validasi menghitung
dengan konvensi berbeda — 62 akar kandidat (menambah n-ṣ-r dan ṣ-b-ʾ untuk
*an-naṣārā*/*aṣ-ṣābi'īn* yang dihitung nama diri di sini) dan 69 berkonten +
47 fungsi + 7 nama diri = 123 (lihat §9.1 butir 1–2). Perhatian: *an-naṣārā*
(2:62:6) dan *aṣ-ṣābi'īn* (2:62:7) dilabel PN oleh QAC tetapi diberi akar pada
halaman morfologinya (ṣ-b-ʾ terverifikasi; n-ṣ-r kandidat) — putuskan apakah
keduanya dihitung sebagai nama diri (seperti *Mūsā*) atau sebagai berkonten
berakar; bila dihitung berkonten, hitungan berubah menjadi 75 berkonten,
1 nama diri, 63 akar. *Miṣran* (2:61:32) QAC beri akar m-ṣ-r sebagai isim
nakirah — mendukung bacaan "suatu kota" (bukan nama diri Mesir); statusnya
sebagai kata benda umum vs nama diri harus diputuskan bersama D-16.
*Al-ṭūr* (ṭ-w-r terverifikasi) dan *al-sabt* (s-b-t terverifikasi) mungkin kata
serapan (Ibrani/Aram) sehingga pemberian akar Arab bisa artifisial — putuskan
dengan pemeriksaan kamus etimologis. *Fūm* (f-w-m terverifikasi) — QAC
memihak "bawang putih"; perdebatan *fūm* = bawang putih vs gandum tetap urusan
tafsir (D-16). *ʿinda* (2:62:17) dan *fawqa* (2:63:5) dihitung fungsi tanpa
akar mengikuti preseden *ḥaythu* (2:58:8); bila diputuskan berkonten, tambah
ʿ-n-d dan f-w-q (63 akar; bila digabung dengan keputusan *naṣārā*/*ṣābi'īn*:
65 akar). **Yang harus dilakukan:** tetapkan konvensi akar (sama dengan
2:1–5); catat *Mūsā* sebagai nama diri tanpa akar dan *Allāh* sebagai DRAF
warisan; verifikasi tiap akar kandidat ke halaman morfologi QAC
(`wordmorphology.jsp`, bukan `morphology.jsp` — lihat D-39) dan kamus
(*Lisān al-'Arab* dan sejenisnya) sebelum dinyatakan TERVALIDASI; cantumkan
dua pendapat untuk akar yang diperdebatkan bila ada; putuskan status *n-ṣ-r*,
*ṣ-b-ʾ*, *ṭ-w-r*, *s-b-t*, *m-ṣ-r* (akar vs kata serapan/nama diri). Tentang
cakupan verifikasi: lihat D-47 — label TERVALIDASI §4.7 membawa catatan itu.

### D-07 — Nomor jilid / juz / halaman tafsir belum terverifikasi
Seperti pada 2:1–5 s.d. 2:56–60, ringkasan perbandingan tafsir (Hamka *Al-Azhar*,
Quraish Shihab *Al-Mishbah*, Kemenag *Al-Qur'an dan Tafsirnya*) boleh disusun
sebagai parafrase, tetapi nomor jilid/halaman persis untuk 2:61–65 belum
terverifikasi ke kitab fisik/edisi cetak yang dirujuk. Tanpa itu, kutipan akademik
dari prototipe tidak dapat dilacak. Hamka dibaca dari reproduksi daring
(Tanwir.id untuk 2:61; blog Mutiara Zuhud untuk 2:62–65) tanpa nomor
jilid/halaman cetak; Kemenag tahlili dibaca dari aplikita.com (berlabel sumber
Kemenag) dan disilang-cek tafsiralquran.id untuk 2:63–64 — belum diverifikasi
langsung ke quran.kemenag.go.id; Kemenag ringkas/wajiz hanya terbaca untuk
2:61 dan 2:64 — poin ringkas untuk 2:62, 2:63, 2:65 masih kosong dan jangan
diisi dari versi tahlili; terjemahan Hamka atas 2:62–65 dalam reproduksi blog
memakai ejaan lama dan ada kemungkinan salah salin (mis. pengulangan "tidak ada
ketakutan atas mereka" dua kali pada 2:62) — jangan jadikan teks blog sebagai
sumber terjemahan Hamka; cek ke cetakan. Selain itu Kemenag beredar dalam dua
bentuk — tahlili (uraian panjang, acuan utama) dan ringkas/wajiz (uraian pendek)
— dan bila suatu poin hanya ada di versi ringkas, hal itu harus dinyatakan.
Catatan: laman Bimas sendiri memuat muatan tafsir (*tafsirShort* dan
*tafsir_tahlili*) untuk ayat-ayat ini, tetapi isinya belum diekstrak pada giliran
ini (lihat D-24) — jangan jadikan itu pengganti pemeriksaan kitab cetak tanpa
verifikasi edisi. **Yang harus dilakukan:** untuk tiap ringkasan ayat 61–65,
catat edisi cetak, jilid/juz, dan halaman persis setelah memeriksa kitab fisik;
bila belum diperiksa, tampilkan label DRAF pada ringkasan itu; nyatakan tahlili
vs ringkas untuk tiap poin Kemenag; jangan isi kekosongan Hamka atau Quraish
Shihab dari tafsir lain bila kosong.

### D-08 — Klaim urutan turun dan asbabun nuzul QS 2:61–65 hanya dari sumber sekunder — dan tidak ditemukan riwayat asbab per-ayat yang terverifikasi
Klaim urutan turun yang sama seperti pada 2:1–5 s.d. 2:56–60 berlaku di sini:
angka "revelation order 87" untuk Al-Baqarah muncul di banyak daftar sekunder
yang saling bersesuaian — semuanya sekunder, dan angka itu berlaku per surah,
bukan per ayat; klaim "surah pertama yang diturunkan di Madinah" juga beredar
tanpa rujukan spesifik. Untuk asbabun nuzul, **tidak ditemukan riwayat asbab
per-ayat yang terverifikasi untuk 2:61–65 dalam pencarian giliran ini**,
kecuali satu riwayat DRAF untuk 2:62: Ibnu Katsir (*Tafsir al-Qur'an al-Azim*
Juz I, hlm. 284, dikutip tafsiralquran.id) mengutip riwayat Ibnu Abi Hatim
tentang Salman al-Farisi — dan Hamka sendiri mengutip riwayat yang sama
sebagai dasar kepuasannya menafsirkan 2:62. Karena seluruh rantai ini hanya
sampai melalui sumber sekunder, statusnya **DRAF** (lihat §5.10). Yang
wajib dibedakan: 2:61–65 mengisahkan permintaan makanan lain, janji pahala empat
golongan, pengambilan perjanjian, berpaling, dan pelanggaran Sabat — itu **qiṣaṣ
(kisah) dan ketentuan umum**, bukan sebab turunnya ayat; menyajikan kisah
manna-salwa atau pelanggaran Sabat sebagai "asbabun nuzul 2:61–65" adalah
kesalahan kategori (lihat D-22). **Yang harus dilakukan:** tampilkan klaim
urutan turun / asbab hanya dengan rujukan 'ulūm al-Qur'ān spesifik (mis.
*al-Itqān*, *al-Burhān*, *Asbāb al-Nuzūl* al-Wāḥidī dan *Lubāb al-Nuqūl*
al-Suyūṭī, dengan pemeriksaan sanad dan status riwayat); bila hanya ada sumber
sekunder, labeli DRAF atau jangan tampilkan. Jangan tempelkan asbab ayat lain
ke 2:61–65; jangan sajikan kisah Sabat sebagai asbab.

### D-09 — Topik tafsir khusus perikop ini: makanan pengganti (2:61), Sabi'in dan janji pahala (2:62), mīthāq dan Ṭūr (2:63), berpaling dan karunia (2:64), Sabat dan maskh (2:65) — jangan diputuskan oleh draf AI
Lima simpul pada perikop ini rawan disajikan secara keliru bila hanya
diterjemahkan harfiah atau bila satu pendapat disajikan sebagai "makna ayat".
(1) *Wa-idh qultum yā mūsā lan naṣbira ʿalā ṭaʿāmin wāḥidin … ihbiṭū miṣran*
(2:61) — apa kelima makanan itu (*baql, qiththā', fūm, ʿadas, baṣal* — *fūm*
bawang putih atau gandum?); kota mana (*miṣran* — suatu kota mana pun atau
Mesir? QAC membaca isim nakirah berakar m-ṣ-r, lihat D-06/D-16); apa
*ḍuribat ʿalayhim adh-dhillah wal-maskanah* (kehinaan dan kemiskinan — siapa
yang menimpakan?); apa *bā'ū bi-ghaḍabin* (kembali dengan kemurkaan); siapa
nabi-nabi yang dibunuh "tanpa hak"? Lihat D-16. (2) *Inna alladhīna āmanū
wa-alladhīna hādū wa-an-naṣārā wa-aṣ-ṣābi'īn* (2:62) — siapa Sabi'in (catatan
kaki no. 29: umat terdahulu yang percaya kepada Tuhan Yang Maha Esa tetapi
tidak memeluk agama tertentu); siapa yang dicakup janji pahala ini dan
bagaimana cakupannya (catatan kaki no. 30: ketentuan umum bagi setiap umat
pada masa mereka masing-masing); mengapa *man āmana* sesudah menyebut empat
golongan? Lihat D-17. (3) *Wa-idh akhadhnā mīthāqakum warafaʿnā fawqakumu
aṭ-ṭūr* (2:63) — perjanjian apa; gunung apa (*aṭ-ṭūr* — Sinai menurut sisipan
terjemahan — dari mana identifikasi itu?); apakah pengangkatan gunung harfiah;
apa *khudhū mā ātaynākum bi-quwwah* (pegang teguh dengan kekuatan)? Lihat D-18.
(4) *Thumma tawallaytum min baʿdi dhālika falawlā faḍlullāhi ʿalaykum
waraḥmatuhū lakuntum mina al-khāsirīn* (2:64) — berpaling dari apa (perjanjian
2:63?); apa struktur *lawlā* di sini (syarat yang jawabnya *lakuntum*)? Lihat
D-19. (5) *Walaqad ʿalimtumu alladhīna iʿtadaw minkum fī as-sabt faqulnā lahum
kūnū qiradatan khāsi'īn* (2:65) — siapa pelanggar Sabat itu dan apa
pelanggarannya (bandingkan 7:163–166); apa *maskh* menjadi kera — harfiah atau
kiasan?; apa *khāsi'īn* (hina)? Lihat D-20. **Yang harus dilakukan:** sajikan
kelima simpul itu sebagai pendapat-pendapat berlabel nama tafsirnya; pisahkan
terjemahan harfiah dari pembahasan tafsir; jangan tulis satu identifikasi
sebagai "arti kata"; jangan jadikan 2:62 dalil tunggal tentang keselamatan
golongan lain atau 2:65 dalil tunggal tentang maskh tanpa rujukan dan label
sebagai topik lanjutan.

### D-10 — Qirā'āt selain Ḥafṣ belum diperiksa (seluruh lapisan DRAF)
Sama seperti pada 2:1–5 s.d. 2:56–60: seluruh lapisan qirā'āt selain Ḥafṣ
berstatus DRAF sampai ditelaah ke sumber qirā'āt primer. Pencarian giliran ini
tidak menghasilkan daftar varian yang dapat diverifikasi ke sumber primer — yang
ditemukan hanya teks Ḥafṣ (Tanzil, Quran.com API, Bimas) dan terjemahan. Karena
itu lab **tidak** menyajikan tabel varian untuk 2:61–65 pada tahap ini (lihat
§6). Lokus wajib-periksa (bukan klaim varian): hamzah *qultum / naṣbira /
tunbitu* (2:61); *yā mūsā* (madd, imālah?); *ṭaʿām* (madd); *baqlihā /
qiththā'ihā / fūmihā / ʿadasihā / baṣalihā* (hā' — ṣilah?); *atastabdilūna*
(bentuk X, hamzah); *adnā* (alif maqṣūrah, imālah?); *ihbiṭū miṣran* (tanwīn,
hamzah — Hamka mencatat qiraat *miṣra* tanpa tanwin dari al-Hasan, Aban bin
Taghlib, Thalhah bin Mushrif; hanya lokus wajib-periksa); *ḍuribat* (pasif);
*bā'ū* (madd); *āyātillāh* (hamzah, madd);
*an-nabiyyīn* (hamzah, madd, tasydīd); *al-ḥaqq*; *ʿaṣaw* (alif maqṣūrah);
*yaʿtadūna* (bentuk VIII); *āmanū / hādū* (2:62); *an-naṣārā* (alif maqṣūrah,
imālah?); *aṣ-ṣābi'īn* (hamzah — bandingkan *aṣ-ṣābi'ūn* 5:69);
*al-yawm al-ākhir* (hamzah, madd); *ṣāliḥan*; *rabbihim* (hā' — ṣilah?);
*yaḥzanūna*; *akhadhnā / mīthāqakum* (madd, 2:63); *rafaʿnā / fawqakumu*;
*aṭ-ṭūr*; *ātaynākum* (hamzah, madd); *bi-quwwatin*; *tattaqūna* (bentuk VIII);
*tawallaytum* (bentuk V, 2:64); *falawlā*; *faḍlullāh*; *raḥmatuhū* (hā' —
ṣilah?); *al-khāsirīn*; *ʿalimtum* (2:65); *iʿtadaw* (bentuk VIII); *as-sabt*;
*faqulnā*; *kūnū*; *qiradatan*; *khāsi'īn* (hamzah, madd). **Yang harus
dilakukan:** periksa tiap lokus ke kitab qirā'āt primer sebelum tabel apa pun
diterbitkan; sampai saat itu, tampilkan label DRAF pada seluruh lapisan qirā'āt.

### D-11 — Penomoran, basmalah, dan statistik prototipe: sebagian terverifikasi, sebagian belum terkunci
Basmalah bukan ayat bernomor di Al-Baqarah — bila prototipe menyalin pola
Al-Fatihah tanpa penyesuaian, pengguna akan salah mengira basmalah adalah ayat 1
Al-Baqarah. Halaman Mushaf Madinah: **2:61 hlm. 9 dan 2:62–65 hlm. 10** menurut
dua saksi API yang sepakat (Quran.com API `page_number` per ayat dan `by_page/9`
= 2:58–2:61, `by_page/10` = 2:62–2:69; AlQuranCloud `page`) — tetapi status tetap
DRAF sampai diverifikasi ke Mushaf Madinah cetak; saksi digital kedua/ketiga
gagal diperoleh untuk rentang ini (D-41). Batas rukuk: **rukuk 8 berakhir di 2:61
— TERKONFIRMASI tiga saksi independen** (Bimas 'ain kecil U+08D6 di akhir 2:61;
Quran.com API `ruku_number` 8 untuk 2:60–61, 9 mulai 2:62; AlQuranCloud `ruku`
8 untuk 2:60–61, 9 mulai 2:62) — lihat D-35. Rub': **rub' ke-4 hizb 1 berlanjut**
sepanjang rentang ini (Quran.com API `rub_el_hizb_number` = 4; AlQuranCloud
`hizbQuarter` = 4); rub' ke-5 dibuka di 2:75 (AlQuranCloud) — di luar rentang.
Statistik: token QAC 123 = Quran.com 123 = Tanzil 123 (59+24+15+13+12), selisih 0;
akar 61 (59 TERVALIDASI, 2 DRAF) — lihat D-06/D-47; tema belum dihitung — jangan
tampilkan angka tema. Kumulatif token Juz 1 s.d. 2:65 = 998 token (dihitung dari
angka-angka dossier 2:1–5 s.d. 2:56–60 ditambah 123 pada rentang ini — DRAF
sampai dihitung ulang dari teks final). Klaim "kemunculan pertama" (§4.9)
mengikuti konkordansi QAC; belum disilang-cek ke konkordansi independen — DRAF
bila dipakai di prototipe. Catatan metodologis: Quran.com API menambahkan satu
"kata" penanda akhir ayat per ayat (transliterasi kosong, terjemahan "(61)" dst.)
sehingga hitungan mentah 60/25/16/14/13 harus dikurangi 1 per ayat sebelum
dibandingkan dengan QAC/Tanzil. **Yang harus dilakukan:** nyatakan eksplisit
status basmalah; verifikasi halaman mushaf (9 untuk 2:61, 10 untuk 2:62–65),
batas rukuk 8 (berakhir 2:61) dan rukuk 9 (berakhir 2:71) dari Mushaf Madinah
cetak sebelum menampilkan angka apa pun; hitung tema dari teks final; pastikan
tampilan prototipe menaruh 2:61–65 sebagai satu kisah bersambung dengan penanda
batas rukuk yang benar (2:61 menutup rukuk 8, 2:62 membuka rukuk 9); catat
konvensi penghitungan kata Quran.com (kurangi penanda akhir ayat) agar tidak
terulang selisih +1 per ayat.

### D-12 — Makna kata kunci yang sarat tafsir jangan disajikan sebagai makna leksikal
Kata-kata *naṣbira / ṭaʿām wāḥid* (2:61), *baql / qiththā' / fūm / ʿadas /
baṣal* (2:61), *atastabdilūna al-adhā bi-lladhī huwa khayr* (2:61), *miṣran*
(2:61), *aḍ-ḍhillah / al-maskanah* (2:61), *bā'ū bi-ghaḍab* (2:61),
*āyātillāh* (2:61), *an-nabiyyīn* (2:61), *al-ḥaqq* (2:61), *ʿaṣaw /
yaʿtadūna* (2:61), *hādū / an-naṣārā / aṣ-ṣābi'īn* (2:62), *man āmana
billāhi wal-yawmil-ākhir wa ʿamila ṣāliḥan* (2:62), *ajruhum ʿinda rabbihim*
(2:62), *khawf / yaḥzanūna* (2:62), *mīthāq* (2:63), *aṭ-ṭūr* (2:63),
*khudhū mā ātaynākum bi-quwwah* (2:63), *tattaqūna* (2:63), *tawallaytum*
(2:64), *faḍlullāh / raḥmatuhū* (2:64), *al-khāsirīn* (2:64), *iʿtadaw
fī as-sabt* (2:65), *kūnū qiradatan khāsi'īn* (2:65) memiliki cakupan makna yang
diperselisihkan antar-tafsir. Contoh: apakah *miṣran* berarti suatu kota mana pun
atau Mesir (lihat D-16)? Apakah *fūm* berarti bawang putih atau gandum (lihat
D-16)? Apakah *aṣ-ṣābi'īn* berarti satu golongan agama tertentu atau sebutan umum
bagi penyembah bintang/malaikat (lihat D-17)? Apakah *aṭ-ṭūr* berarti Gunung Sinai
atau gunung tertentu lainnya (lihat D-18)? Apakah *kūnū qiradatan khāsi'īn*
berarti perubahan wujud harfiah menjadi kera atau kiasan kehinaan (lihat D-20)?
Bila prototipe menuliskan satu identifikasi tafsir sebagai "makna kata", ia
menyamarkan pendapat sebagai definisi. Hal yang sama berlaku untuk *wa-idh* pada
2:61 dan 2:63 (klausa waktu yang merujuk pada pengingatan nikmat — "dan
(ingatlah) ketika…", bukan peristiwa yang berdiri sendiri) dan *thumma* pada
2:64 (penyambung kisah — "kemudian/setelah itu", bukan awal peristiwa baru).
**Yang harus dilakukan:** pisahkan makna leksikal (kamus) dari identifikasi
tafsir; identifikasi tafsir selalu berlabel nama tafsirnya; frasa *lan naṣbira
ʿalā ṭaʿāmin wāḥidin … ihbiṭū miṣran* (2:61), *inna alladhīna āmanū …
wa-aṣ-ṣābi'īn* (2:62), *akhadhnā mīthāqakum warafaʿnā fawqakumu aṭ-ṭūr* (2:63),
*thumma tawallaytum … falawlā faḍlullāh* (2:64), dan *iʿtadaw … fī as-sabt …
kūnū qiradatan khāsi'īn* (2:65) dibahas sebagai topik tafsir, bukan diterjemahkan
dengan tambahan tafsir di dalam teks terjemahan.

### D-13 — Glosarium Indonesia belum diputuskan (sayur-mayur, Sabiin, kota, kenistaan, perjanjian, gunung, berpaling, kera)
Sumber-sumber yang ditemukan memakai ejaan dan pilihan kata berbeda untuk kata
yang sama: "sayur-mayur" (2019, resource 33) vs "sayur-mayurnya" (pra-2019);
"mentimun" (2019) vs "ketimunnya" (pra-2019); "Sabiin" (2019) vs "ṣābiīn"
(resource 33) vs "Shabiin" (pra-2019); "suatu kota" (2019, resource 33) vs
"suatu kota" (pra-2019, sama) — tetapi identifikasi kota itu (Mesir? kota mana
pun?) belum diputuskan (D-16); "kenistaan dan kemiskinan" (2019, resource 33)
vs "nista dan kehinaan" (pra-2019); "membunuh para nabi tanpa hak (alasan yang
benar)" (2019) vs "membunuh para Nabi yang memang tidak dibenarkan" (pra-2019);
"hari Akhir" (2019) vs "hari akhir" (resource 33) vs "hari kemudian" (pra-2019);
"(pasti) mendapat pahala" (2019) vs "mereka mendapat pahala" (resource 33) vs
"mereka akan menerima pahala" (pra-2019); "gunung (Sinai)" (2019, resource 33)
vs "gunung (Thursina)" (pra-2019); "Pegang teguhlah" (2019, resource 33) vs
"Peganglah teguh-teguh" (pra-2019); "seandainya" (2019) vs "sekiranya"
(resource 33) vs "kalau" (pra-2019); "Sungguh, kamu benar-benar telah mengetahui"
(2019) vs "Dan sungguh, kamu telah mengetahui" (resource 33) vs "Dan sesungguhnya
telah kamu ketahui" (pra-2019); "hari Sabat" (2019, resource 33) vs "hari Sabtu"
(pra-2019). Tanpa glosarium yang diputuskan (mengikuti Kemenag 2019 dan KBBI),
prototipe akan tidak konsisten antara kartu ayat, keping kata, ringkasan tafsir,
dan peta konsep. Istilah warisan tetap berlaku: salat (bukan shalat), gaib (bukan
ghaib), infak, takwa; "orang-orang yang kufur" vs "orang-orang kafir" (jangan
tukar tanpa keputusan). Tambahan perikop ini (lihat D-23): *baql*/sayur-mayur,
*qiththā'*/mentimun, *fūm*/bawang putih, *ʿadas*/kacang adas, *baṣal*/bawang merah,
*miṣr*/kota, *aḍ-ḍhillah*/kenistaan, *al-maskanah*/kemiskinan, *ghaḍab*/kemurkaan,
*aṣ-ṣābi'īn*/Sabiin, *mīthāq*/janji (perjanjian), *aṭ-ṭūr*/gunung, *tawallā*/
berpaling, *al-khāsirīn*/orang yang rugi, *as-sabt*/hari Sabat, *qiradah*/kera,
*khāsi'īn*/hina. **Yang harus dilakukan:** putuskan glosarium mengikuti Kemenag
2019 dan KBBI; catat pilihan "Sabiin" (2019, tanpa ṣ dan tanpa macron) vs "ṣābiīn"
(resource 33) vs "Shabiin" (pra-2019); "hari Akhir" (2019) vs "hari akhir"
(resource 33); "hari Sabat" (2019) vs "hari Sabtu" (pra-2019); "gunung (Sinai)"
(2019) vs "gunung (Thursina)" (pra-2019); pisahkan sisipan tafsir "(Sinai)",
"(seraya berfirman)", "(makan)", "(kembali)", "(terjadi)" dari teks terjemahan
harfiah dalam tampilan.

### D-14 — Pemenggalan waqf yang memengaruhi makna
Tanda waqf pada rentang ini (Tanzil): 2:61 ۖ ×1 + ۚ ×1 + ۗ ×3; 2:62 ×0; 2:63 ×0;
2:64 ۖ ×1; 2:65 ×0. Bimas berbeda posisi pada 2:62 (ۚ sesudah *rabbihim*), 2:63
(ۗ sesudah *aṭ-ṭūr*), dan 2:64 (tanpa tanda). Pemenggalan yang memengaruhi
makna: (a) waqf sesudah *wabaṣalihā* (2:61) memisahkan daftar lima makanan dari
jawaban Musa (*qāla atastabdilūna…*) — tanpa waqf, jawaban itu sambungan langsung
dari permintaan; (b) waqf sesudah *khayrun* (2:61) memisahkan pertanyaan retoris
(*atastabdilūna… khayr*) dari perintah *ihbiṭū miṣran* — tanpa waqf, perintah
itu sambungan langsung dari pertanyaan; (c) waqf sesudah *sa'altum* (2:61)
memisahkan perintah dan janji perolehan (*fa-inna lakum mā sa'altum*) dari
hukuman berikutnya (*waḍuribat ʿalayhim…*) — tanpa waqf, hukuman itu sambungan
langsung dari janji; (d) waqf sesudah *Allāh* pertama (2:61) memisahkan
kemurkaan (*bā'ū bi-ghaḍabin minallāh*) dari penjelas sebabnya (*dhālika
bi-annahum kānū yakfurūn…*) — tanpa waqf, sebab itu satu kalimat dengan
kemurkaan; (e) waqf sesudah *al-ḥaqq* (2:61) memisahkan sebab pertama
(mengingkari ayat dan membunuh nabi) dari sebab kedua (*dhālika bimā ʿaṣaw
wa kānū yaʿtadūn*) — tanpa waqf, keduanya satu penjelasan sebab yang padat;
(f) waqf Bimas sesudah *rabbihim* (2:62, tidak ada di Tanzil) memisahkan janji
pahala (*falahum ajruhum ʿinda rabbihim*) dari penegasan ketiadaan takut dan
sedih — bila dipakai, janji itu berdiri sendiri; bila tidak dipakai, ketiganya
satu janji bersambung; (g) waqf Bimas sesudah *aṭ-ṭūr* (2:63, tidak ada di
Tanzil) memisahkan pengangkatan gunung dari perintah *khudhū* — bila dipakai,
perintah itu berdiri sendiri; (h) waqf Tanzil sesudah *dhālika* (2:64, tidak ada
di Bimas) memisahkan berpaling (*thumma tawallaytum min baʿdi dhālika*) dari
pengecualian karunia (*falawlā faḍlullāh…*) — tanpa waqf, pengecualian itu
sambungan langsung dari berpaling. **Yang harus dilakukan:** untuk tiap waqf,
catat pemenggalan yang dihasilkannya dan apakah ia mengubah pembacaan
perintah/janji; rujuk kitab waqf (mis. *Manār al-Hudá* atau *al-Muqaddimah
al-Jazariyyah* bab waqf) bila keterangan dicantumkan; jangan jadikan posisi waqf
Bimas sebagai posisi Tanzil tanpa pemeriksaan — di sini keduanya BERBEDA posisi
pada tiga ayat, dan itu harus dinyatakan sebagai hasil pemeriksaan, bukan asumsi.

### D-15 — I'rāb penentu makna belum diperiksa ke kitab i'rāb
Konstruksi yang menentukan makna pada rentang ini (bentuk/pola menurut halaman
word-by-word QAC — sudah terverifikasi; i'rāb rinci belum): (a) *wa-idh* (2:61)
vs *wa-idh* (2:63) — QAC melabel *wa* 2:61:1 sebagai 'āṭifah (CONJ) tetapi *wa*
2:63:1 sebagai isti'nāfiyyah (REM); keduanya berbentuk *wa-idh* — apakah
perbedaan label ini disengaja atau inkonsistensi anotasi QAC? Muta'alliq *idh*
pada keduanya (muta'alliq *udhkur* yang maḥdhūf?); (b) *lan naṣbira* (2:61) —
*naṣbira* manṣūb sesudah *lan*; (c) *fadʿu … yukhrij* (2:61) — *yukhrij* majzūm
sebagai jawāb al-ṭalab sesudah perintah *fadʿu*?; (d) *atastabdilūna* (2:61) —
bentuk X, hamzah istifhām; (e) *waḍuribat ʿalayhim* (2:61) — pasif mabnī
li-l-majhūl; nā'ib al-fāʿil-nya apa (*aḍ-ḍhillah wal-maskanah*)?; (f) *dhālika
bi-annahum kānū yakfurūn* (2:61) — *dhālika* mubtada'? *bi-annahum* khabar?;
(g) *man āmana … fa-lahum ajruhum* (2:62) — QAC: *man* COND (ism sharṭ),
*falahum* RSLT (fā' wāqiʿah fī jawāb asy-syarṭ); apakah *man* membatasi keempat
golongan atau hanya menjadi syarat umum?; (h) *khudhū mā ātaynākum bi-quwwah*
(2:63) — *mā* mawṣūl, *bi-quwwah* ḥāl?; (i) *falawlā faḍlullāhi ʿalaykum
waraḥmatuhū lakuntum mina al-khāsirīn* (2:64) — QAC: *falawlā* REM+COND;
*lakuntum* dengan lām tawqīd (EMPH) sebagai jawāb *lawlā*?; (j) *walaqad
ʿalimtum* (2:65) — QAC: CONJ+EMPH+CERT; *ʿalimtum* māḍī dengan mafʿūl
*alladhīna iʿtadaw*?; (k) *kūnū qiradatan khāsi'īn* (2:65) — QAC: *kūnū*
perintah, ism *kāna*; *qiradatan* khabar *kāna* manṣūb, *khāsi'īn* ṣifah
manṣūb. **Yang harus dilakukan:** periksa tiap konstruksi ke kitab i'rāb
(*I'rāb al-Qur'ān* karya al-Da'ās, *al-Jadwal fī I'rāb al-Qur'ān* karya Ṣāfī,
atau *I'rāb al-Qur'ān al-Karīm* karya Muḥyī al-Dīn Darwīsy) sebelum tampil
sebagai penjelasan; bila ada khilaf (terutama (a) dan (g)), catat khilafnya
dengan rujukan; jangan jadikan label QAC (REM/CONJ/COND/RSLT) sebagai putusan
i'rāb final tanpa rujukan kitab. Tambahan: *ʿinda* (2:62:17) QAC label LOC
(ẓarf makān) — periksa ke dependency graph QAC (*treebank.jsp* 2:62) oleh
reviewer i'rāb. Tautan kamus QAC untuk *idh* memakai parameter `q=%3Ci*`
(bukan akar triliteral biasa); berkas ini tidak mengklaim akar apa pun untuk
*idh*.

### D-16 — Makanan pengganti manna-salwa dan kehinaan (2:61): lima makanan, kota, dan dua sebab hukuman
*Wa-idh qultum yā mūsā lan naṣbira ʿalā ṭaʿāmin wāḥidin fadʿu lanā rabbaka
yukhrij lanā mimmā tunbitu al-arḍu min baqlihā waqiththā'ihā wafūmihā
waʿadasihā wabaṣalihā qāla atastabdilūna alladhī huwa adnā bi-lladhī huwa
khayrun ihbiṭū miṣran fa-inna lakum mā sa'altum waḍuribat ʿalayhim
adh-dhillah wal-maskanah wabā'ū bi-ghaḍabin minallāh dhālika bi-annahum
kānū yakfurūna bi-āyātillāh wayaqtulūna an-nabiyyīn bi-ghayri al-ḥaqq
dhālika bimā ʿaṣaw wa kānū yaʿtadūn* — ayat terpanjang sejauh ini (59 token).
Simpul tafsir: lima makanan itu apa (*baql* sayur-mayur? *qiththā'* mentimun?
*fūm* bawang putih atau gandum — perdebatan klasik; *ʿadas* kacang adas?
*baṣal* bawang merah?); kota mana (*miṣran* — suatu kota mana pun atau Mesir?
QAC membaca isim nakirah berakar m-ṣ-r — lihat D-06 — tetapi identifikasi tafsir
harus berlabel); apa *atastabdilūna alladhī huwa adnā bi-lladhī huwa khayr*
(pertukaran yang buruk dengan yang baik — *adnā* rendah/hina, *khayr* baik);
apa *ḍuribat ʿalayhim adh-dhillah wal-maskanah* (kehinaan dan kemiskinan
ditimpakan — pasif, pelaku tidak disebut); apa *bā'ū bi-ghaḍabin* (kembali
dengan kemurkaan); siapa nabi-nabi yang dibunuh "tanpa hak" dan kapan
(peristiwa apa? — Hamka menyebut riwayat 70 nabi tanpa nama; Kemenag tahlili
tidak menyebut nama pada 2:61; Jalalayn (latar) menyebut Zakaria dan Yahya —
jangan susun daftar nama dari gabungan sumber); apa hubungan dua sebab
(*dhālika bi-annahum…* dan *dhālika bimā ʿaṣaw…*) — dua sebab atau satu sebab
dengan dua rumusan? Terjemahan 2019 vs resource 33 berbeda pada ayat ini
(lihat D-05/§3.7): 2019 "kami tidak tahan hanya (makan) dengan satu macam
makanan" vs 33 "…satu macam makanan saja"; 2019 "Pergilah ke suatu kota.
Pasti kamu akan memperoleh apa yang kamu minta." vs 33 "Pergilah ke suatu
kota, pasti kamu memperoleh apa yang kamu minta."; 2019 "mereka selalu
mengingkari" vs 33 "mereka mengingkari"; 2019 "Yang demikian itu ditimpakan
karena mereka durhaka dan selalu melampaui batas." vs 33 "Yang demikian itu
karena mereka durhaka dan melampaui batas." **Yang harus dilakukan:**
tampilkan 2:61 sebagai penutup rangkaian nikmat 2:57–2:60, bukan awal kisah baru;
sajikan simpul tafsir sebagai pendapat berlabel; jangan putuskan satu identifikasi
kota atau satu makna *fūm* sebagai "arti kata".

### D-17 — Sabi'in dan janji pahala (2:62): siapa Sabi'in, siapa yang dicakup janji
*Inna alladhīna āmanū wa-alladhīna hādū wa-an-naṣārā wa-aṣ-ṣābi'īn man āmana
billāhi wal-yawmil-ākhir waʿamila ṣāliḥan fa-lahum ajruhum ʿinda rabbihim
walā khawfun ʿalayhim walā hum yaḥzanūn* — catatan kaki Kemenag 2019 no. 29
(terverifikasi dari JSON laman Bimas): "Sabiin adalah umat terdahulu yang percaya
kepada Tuhan Yang Maha Esa, tetapi tidak memeluk agama tertentu."; no. 30:
"Ayat ini merupakan ketentuan umum bagi setiap umat pada masa mereka
masing-masing. Misalnya, umat Yahudi pada masa Nabi Musa a.s. dan umat Nasrani
pada masa Nabi Isa a.s." Simpul tafsir: siapa Sabi'in (golongan agama tertentu
atau sebutan umum? — catatan kaki no. 29 adalah tafsir Kemenag, bukan definisi
leksikal); siapa yang dicakup janji pahala ini — apakah keempat golongan yang
disebut, atau siapa saja yang memenuhi syarat *man āmana…* (struktur syarat
QAC: *man* COND, *falahum* RSLT — lihat D-15); bagaimana ayat ini dibaca
bersama 5:69 (paralel dengan perbedaan urutan dan i'rāb *ṣābi'ūn* vs *ṣābi'īn*
— lihat D-21) dan bersama ayat-ayat tentang keselamatan (mis. 2:111–113, 3:85);
apa *ajruhum ʿinda rabbihim* (pahala di sisi Tuhan mereka); apa *lā khawfun
ʿalayhim wa-lā hum yaḥzanūn* (tiada takut dan tiada sedih — penutup yang sama
dengan 2:38, 2:112, 2:262, 2:274, 2:277). Terjemahan 2019 vs resource 33 berbeda
besar pada ayat ini (lihat D-05/§3.7): "Sabiin" (2019) vs "ṣābiīn" (33);
"hari Akhir" vs "hari akhir"; "(pasti) mendapat pahala" vs "mereka mendapat
pahala"; "tidak ada rasa takut yang menimpa mereka dan mereka pun tidak bersedih
hati" vs "tidak ada rasa takut pada mereka, dan mereka tidak bersedih hati";
catatan kaki 29–30 ada pada 2019, hanya catatan kaki 1 pada resource 33.
**Yang harus dilakukan:** sajikan simpul tafsir sebagai pendapat berlabel;
tampilkan catatan kaki no. 29–30 sebagai tafsir Kemenag (bukan terjemahan);
tampilkan paralel 5:69 berdampingan dengan perbedaan yang ditandai; jangan
jadikan ayat ini dalil tunggal tentang keselamatan golongan lain tanpa rujukan
dan label sebagai topik lanjutan; jangan samakan *ṣābi'īn* (2:62) dengan
*ṣābi'ūn* (5:69) tanpa mencatat perbedaan i'rābnya.

### D-18 — Mīthāq dan pengangkatan Ṭūr (2:63): perjanjian apa, gunung apa
*Wa-idh akhadhnā mīthāqakum warafaʿnā fawqakumu aṭ-ṭūr khudhū mā ātaynākum
bi-quwwatin wa-udhkurū mā fīhi laʿallakum tattaqūn* — sisipan terjemahan 2019
"(Sinai)" adalah identifikasi tafsir, bukan terjemahan harfiah; dari mana
identifikasi itu (tafsir mana?) belum diverifikasi. Simpul tafsir: perjanjian
apa (*mīthāq* — perjanjian Taurat? perjanjian fitrah? — bandingkan 2:27, 2:83,
2:93); gunung apa (*aṭ-ṭūr* — Sinai menurut sisipan; bandingkan 7:171 yang
memakai *al-jabal* bukan *aṭ-ṭūr*, dan 2:93 yang mengulang 10 kata pertama ayat
ini — lihat D-21); apakah pengangkatan gunung di atas mereka harfiah (gunung
diangkat sungguh-sungguh) atau kiasan ancaman; apa *khudhū mā ātaynākum
bi-quwwah* (pegang teguh dengan kekuatan — kekuatan apa?); apa *udhkurū mā fīhi*
(ingatlah apa yang ada di dalamnya — isi Taurat?); apa *laʿallakum tattaqūn*
(agar bertakwa — tujuan perjanjian). Terjemahan 2019 vs resource 33 berbeda
kecil pada ayat ini — hanya "janjimu" vs "janji kamu", pembuka "Dan", dan koma
sebelum "agar" (lihat D-45) — satu-satunya ayat pada rentang ini yang paling
dekat antar kedua redaksi. Catatan: Hamka menulis "ayat 170 dari Surat
al-A'raf" untuk ayat yang dikutipnya sebagai al-A'raf 171 — selisih penomoran
ini perlu dicek ke cetakan (kemungkinan salah ketik reproduksi).
**Yang harus dilakukan:** verifikasi identifikasi "(Sinai)" ke tafsir yang
dirujuk dan nyatakan sumbernya; sajikan simpul tafsir sebagai pendapat berlabel;
tampilkan paralel 2:93 dan 7:171 berdampingan dengan perbedaan yang ditandai;
jangan tampilkan "(Sinai)" sebagai bagian teks Arab.

### D-19 — Berpaling dan karunia (2:64): berpaling dari apa, struktur *lawlā*
*Thumma tawallaytum min baʿdi dhālika falawlā faḍlullāhi ʿalaykum waraḥmatuhū
lakuntum mina al-khāsirīn* — *thumma* di sini penyambung kisah ("setelah itu"),
bukan awal peristiwa baru. Simpul tafsir: berpaling dari apa (*min baʿdi
dhālika* — sesudah perjanjian 2:63? sesudah pengangkatan gunung?); apa struktur
*falawlā* (syarat *lawlā* dengan jawab *lakuntum* — QAC: REM+COND dan EMPH,
lihat D-15); apa *faḍlullāh* dan *raḥmatuhū* di sini (karunia dan rahmat apa —
pengampunan? penundaan azab?); siapa *al-khāsirīn* (orang-orang yang rugi —
rugi apa? bandingkan *al-khāsirūn* 2:27); mengapa ayat ini pendek (13 token)
sesudah ayat 2:63 yang padat — apakah ia penutup rangkaian perjanjian? Terjemahan
2019 vs resource 33 berbeda pada ayat ini: 2019 "Setelah itu, kamu berpaling.
Maka, seandainya bukan karena karunia Allah…" vs 33 "Kemudian setelah itu kamu
berpaling. Maka sekiranya bukan karena karunia Allah…" ("seandainya" vs
"sekiranya"; "Setelah itu," vs "Kemudian setelah itu"). **Yang harus dilakukan:**
sajikan simpul tafsir sebagai pendapat berlabel; tampilkan 2:63–2:64 sebagai satu
rangkaian perjanjian → pelanggaran; jangan jadikan ayat ini dalil tunggal tentang
*lawlā* tanpa rujukan kitab i'rāb (D-15).

### D-20 — Sabat dan maskh kera (2:65): siapa pelanggarnya, apa maskh itu
*Walaqad ʿalimtumu alladhīna iʿtadaw minkum fī as-sabt faqulnā lahum kūnū
qiradatan khāsi'īn* — *walaqad* (QAC: CONJ+EMPH+CERT) menegaskan bahwa mereka
sudah mengetahui peristiwa ini. Simpul tafsir: siapa pelanggar Sabat itu dan apa
pelanggarannya (bandingkan 7:163–166 — kisah penduduk kota tepi laut yang
melanggar dengan memancing pada hari Sabat; apakah 2:65 merujuk peristiwa yang
sama?); apa *kūnū qiradatan khāsi'īn* (jadilah kera yang hina — perubahan wujud
harfiah menjadi kera [*maskh*] atau kiasan kehinaan dan kerendahan akhlak?);
apa *khāsi'īn* (hina/terusir — dari akar kh-s-ʾ); mengapa ayat ini dibuka
*walaqad ʿalimtum* (pengetahuan mereka dijadikan hujah atas mereka); mengapa
ayat ini singkat (12 token) dan menutup giliran dossier di tengah episode Sabat
— episode berlanjut ke 2:66–2:67 (D-34). Tempat kejadian diperselisihkan
(Thabariyah, Ailah, Madiyan, Eilat) dan bentuk helah ada dua versi (lukah
dipasang Jumat, diambil Ahad — Hamka; kolam besar dialiri air laut — Kemenag) —
jangan diputuskan satu. Terjemahan 2019 vs resource 33 berbeda pada ayat ini:
2019 "Sungguh, kamu benar-benar telah mengetahui…" vs 33 "Dan sungguh, kamu
telah mengetahui…"; 2019 "hari Sabat" vs pra-2019 "hari Sabtu".
**Yang harus dilakukan:** sajikan simpul tafsir sebagai pendapat berlabel;
tampilkan paralel 7:163–166 berdampingan (penutup *qulnā lahum kūnū qiradatan
khāsi'īn* identik kecuali awalan *fa-* — lihat D-21); jangan jadikan ayat ini
dalil tunggal tentang maskh tanpa rujukan dan label sebagai topik lanjutan;
jangan potong tampilan di antara 2:65 dan 2:66.

### D-21 — Paralelisme lintas-surah 5:69, 2:93, 7:171, 7:163–166 — SUDAH DIPERIKSA, tafsir wajib menulis keempatnya terpisah
Diperiksa kata-per-kata dari berkas Tanzil asli pada giliran ini (disilang-cek
dengan transliterasi Quran.com API untuk 5:69, 2:93, 7:171, 7:166):
(a) **5:69 paralel 2:62** dengan perbedaan: urutan *wa-aṣ-ṣābi'ūna
wa-an-naṣārā* (5:69) vs *wa-an-naṣārā wa-aṣ-ṣābi'īna* (2:62);
*aṣ-ṣābi'ūn* marfū' (5:69) vs *aṣ-ṣābi'īn* manṣūb (2:62); 5:69 tanpa
*falahum ajruhum ʿinda rabbihim* (memakai *falā khawfun ʿalayhim* langsung
sesudah *waʿamila ṣāliḥan*); selebihnya identik (*inna alladhīna āmanū
wa-alladhīna hādū … man āmana billāhi wal-yawmil-ākhir waʿamila ṣāliḥan …
walā khawfun ʿalayhim walā hum yaḥzanūn*). (b) **2:93 paralel 2:63:**
10 kata pertama identik (*wa-idh akhadhnā mīthāqakum warafaʿnā fawqakumu
aṭ-ṭūr khudhū mā ātaynākum bi-quwwah*), lalu 2:93 berlanjut *wa-ismaʿū
qālū samiʿnā waʿaṣaynā wa-ushribū fī qulūbihimu al-ʿijla bikufrihim…*
sedangkan 2:63 berlanjut *wa-udhkurū mā fīhi laʿallakum tattaqūn*.
(c) **7:171 paralel 2:63:** 7:171 memakai *wa-idh nataqnā al-jabala
fawqahum ka-annahu ẓullatun waẓannū annahu wāqiʿun bihim* (bukan
*akhadhnā mīthāqakum warafaʿnā fawqakumu aṭ-ṭūr*), lalu penutup identik
(*khudhū mā ātaynākum bi-quwwatin wa-udhkurū mā fīhi laʿallakum
tattaqūn*). (d) **7:163–166 paralel 2:65:** 7:166 menutup dengan *qulnā
lahum kūnū qiradatan khāsi'īn* yang **identik** dengan penutup 2:65
kecuali awalan *fa-* (2:65: *faqulnā*); 7:163–165 menguraikan kisah
pelanggaran Sabat yang hanya disinggung 2:65. Tambahan: **22:17** ayat
ketiga yang menyebut Sabi'in (urutan Ṣābi'īn sebelum Naṣārā seperti 5:69;
kelanjutan pemisahan di hari kiamat, bukan janji pahala) dan **3:112**
paralel 2:61 (tiga unsur kehinaan/kemiskinan/kemurkaan dalam urutan
berbeda; tengah identik; penutup 46 karakter identik — lihat §3.6).
**Yang harus dilakukan:** tafsir perikop ini wajib merujuk 5:69, 2:93, 7:171,
dan 7:163–166 dan menulis perbedaan di atas secara eksplisit; jangan samakan
*ṣābi'īn* dengan *ṣābi'ūn*, jangan samakan *nataqnā al-jabala* dengan
*rafaʿnā aṭ-ṭūr*, atau *faqulnā* dengan *qulnā* tanpa mencatat awalan *fa-*;
jangan jadikan 5:69 / 2:93 / 7:171 / 7:163–166 sebagai "tafsir" 2:62–2:65 tanpa
label perbandingan antar-surah.

### D-22 — Qiṣaṣ Musa bukan asbabun nuzul
Sama seperti D-22 dossier 2:51–55 dan 2:56–60: 2:61–65 mengisahkan permintaan
makanan lain, janji pahala empat golongan, pengambilan perjanjian, berpaling,
dan pelanggaran Sabat — itu **qiṣaṣ (kisah) dan ketentuan umum**, bukan sebab
turunnya ayat. Menyajikan kisah manna-salwa, pelanggaran Sabat, atau maskh kera
sebagai "asbabun nuzul 2:61–65" adalah kesalahan kategori. Paralel 5:69, 2:93,
7:171, dan 7:163–166 adalah perbandingan antar-surah, bukan asbab.
**Yang harus dilakukan:** jangan tampilkan label "asbabun nuzul" untuk perikop
ini kecuali ada riwayat asbab per-ayat yang terverifikasi ke kitab asbab primer
(lihat D-08); tampilkan perikop ini sebagai kisah (qiṣaṣ) dalam struktur surah.

### D-23 — Glosarium perikop ini
Istilah yang memerlukan keputusan glosarium (mengikuti Kemenag 2019 dan KBBI):
*baql*/sayur-mayur, *qiththā'*/mentimun, *fūm*/bawang putih, *ʿadas*/kacang adas,
*baṣal*/bawang merah, *miṣr*/kota, *adnā*/buruk (rendah), *khayr*/baik,
*aḍ-ḍhillah*/kenistaan, *al-maskanah*/kemiskinan, *ghaḍab*/kemurkaan,
*an-nabiyyīn*/para nabi, *al-ḥaqq*/hak (alasan yang benar), *hādū*/Yahudi,
*an-naṣārā*/Nasrani, *aṣ-ṣābi'īn*/Sabiin, *al-yawm al-ākhir*/hari Akhir,
*ṣāliḥ*/kebajikan, *ajr*/pahala, *khawf*/rasa takut, *mīthāq*/janji (perjanjian),
*aṭ-ṭūr*/gunung, *quwwah*/(dengan) teguh, *tawallā*/berpaling, *faḍl*/karunia,
*raḥmah*/rahmat, *al-khāsirīn*/orang yang rugi, *as-sabt*/hari Sabat,
*qiradah*/kera, *khāsi'īn*/hina. Pilihan yang belum diputuskan: "Sabiin" vs
"ṣābiīn" vs "Shabiin" untuk *aṣ-ṣābi'īn*; "hari Akhir" vs "hari akhir" untuk
*al-yawm al-ākhir*; "hari Sabat" vs "hari Sabtu" untuk *as-sabt*; "gunung
(Sinai)" vs "gunung (Thursina)" untuk *aṭ-ṭūr*; "suatu kota" vs "Mesir" untuk
*miṣran*; "seandainya" vs "sekiranya" untuk *lawlā*; "kenistaan dan kemiskinan"
vs "nista dan kehinaan" untuk *aḍ-ḍhillah wal-maskanah*. **Yang harus
dilakukan:** putuskan tiap istilah mengikuti Kemenag 2019 dan KBBI; catat pilihan
"Sabiin" (2019), "hari Akhir" (2019), "hari Sabat" (2019), "gunung (Sinai)"
(2019); pakai satu bentuk di kartu ayat, keping kata, ringkasan tafsir, dan peta
konsep.

### D-24 — Muatan tafsir di laman Bimas belum diekstrak (tafsirShort dan tafsir_tahlili)
Laman Bimas yang diunduh giliran ini memuat, untuk tiap ayat 2:61–65, medan
`tafsirShort` dan `tafsir_tahlili` di dalam muatan JSON-nya (tafsir tahlili
sebagai referensi malas `$...`, belum diurai). Isi tafsir itu belum dibaca pada
giliran ini — bukan tugas validasi — tetapi keberadaannya adalah temuan yang
relevan bagi subagen tafsir: ada sumber tafsir Kemenag yang dapat diakses langsung
dari laman yang sama dengan terjemahannya. Kepala `tafsirShort` yang sempat
terekam: 2:62 "Ayat ini menunjukkan betapa Allah Maha Pengampun lagi Maha
Pemberi rahmat bagi semua manusia…"; 2:63 "Pada ayat yang lalu dijelaskan
tentang pahala bagi orang yang beriman. Selanjutnya pada ayat-ayat ini
diterangkan tentang pelanggaran Bani Israil terhadap perjanjian…"; 2:64 "Pada
awalnya kamu, Bani Israil, taat dengan ajakan Allah melalui Nabi Musa ini,
namun kemudian setelah itu…"; 2:65 "Ayat ini menjelaskan tentang sikap dan
keingkaran Bani Israil. Sejalan dengan hal itu, Allah menegur dan memurkai
mereka. Sungguh, kamu, wahai Bani Israil, telah mengetahui hukuman yang
diterima oleh…". Status edisi tafsir daring itu (apakah sama dengan cetakan
*Al-Qur'an dan Tafsirnya*?) belum diverifikasi. **Yang harus dilakukan:** subagen
tafsir mengekstrak `tafsirShort` dan `tafsir_tahlili` untuk 2:61–65 dari laman
Bimas dan memverifikasi edisinya terhadap cetakan sebelum menggunakannya sebagai
ringkasan; jangan salin nomor halaman dari muatan daring tanpa pemeriksaan kitab
fisik (lihat D-07). Catatan: medan `arab` pada JSON yang sama TIDAK sama dengan
teks Arab HTML yang dirender (lihat D-44) — jangan pakai JSON sebagai saksi
ortografi.

### D-25 — Nama diri dan lafaz al-jalālah: Mūsā 1× dan Allāh 4×
*Mūsā* muncul 1× di rentang ini (2:61:3, *yā mūsā*) — pertama kalinya sejak
2:60, absen di 2:62–65. Lafaz *Allāh* muncul 4× (2:61:44 *minallāh*, 2:61:50
*bi-āyātillāh*, 2:62:10 *billāhi*, 2:64:8 *faḍlullāhi*) — terbanyak sejak 2:26–30.
Akar a-l-h tetap **DRAF warisan** (diperdebatkan); *Mūsā* nama diri tanpa akar.
QAC melabel ketiganya PN (proper noun) — *l-lahi* "لفظ الجلالة مجرور" (2:61:44,
2:61:50, 2:64:8). *An-naṣārā* (2:62:6) dan *aṣ-ṣābi'īn* (2:62:7) juga dilabel PN
oleh QAC — tetapi *ṣābi'īn* diberi akar ṣ-b-ʾ pada halaman morfologinya (lihat
D-06); konvensi pencatatan keduanya harus diputuskan. **Yang harus dilakukan:**
catat *Mūsā* sebagai nama diri tanpa akar dan *Allāh* sebagai DRAF warisan;
jangan beri akar buatan; pastikan tampilan prototipe tidak mengosongkan kolom
akar untuk ketiganya tanpa penjelasan; putuskan konvensi *naṣārā* / *ṣābi'īn*
(PN tanpa akar, atau PN berakar).

### D-26 — Quran.com menambah tatweel pada teks Utsmani (2:61–65); jangan salin
Quran.com API `text_uthmani` **tidak identik byte-per-byte** dengan berkas
Tanzil pada kelima ayat — Quran.com menyisipkan tatweel (U+0640) tambahan:
2:61 +2 (tatweel 4 vs Tanzil 2), 2:62 +3 (5 vs 2), 2:63 +2 (2 vs 0), 2:64 +1
(1 vs 0), 2:65 +1 (2 vs 1). Total +9 tatweel. Lokus tambahan: 2:61 *yā-Mūsā*,
*bi-āyāti* (tatweel kedua); 2:62 *an-Naṣārā*, *aṣ-ṣābi'īn* (tatweel kedua),
*ṣāliḥan*; 2:63 *mīthāqakum, ātaynākum*; 2:64 *al-khāsirīn*; 2:65 *khāsi'īn*
(tatweel kedua). Panjang string: Tanzil 554/227/144/120/110 vs Quran.com
556/230/146/121/111. Temuan ini mengulang pola yang sudah dicatat dossier
2:36–40 dan 2:56–60 (Quran.com menambah tatweel) — dan kini terbukti lagi untuk
rentang ini, termasuk pada ayat yang tatweel Tanzil-nya 0 (2:63, 2:64).
**Yang harus dilakukan:** jangan salin teks Arab dari Quran.com API ke kolom Arab
prototipe; kolom Arab hanya dari berkas Tanzil asli; bila Quran.com dipakai
sebagai saksi, catat bahwa teksnya memakai tatweel tambahan.

### D-27 — Posisi waqf Tanzil vs Bimas TIDAK sepakat 100% pada rentang ini (hanya 2:61 dan 2:65 yang sepakat)
Inventarisasi giliran ini: 2:61 posisi sepakat 5/5 (Tanzil U+06D6 ×1 + U+06DA ×1
+ U+06D7 ×3 vs Bimas U+06D7 ×5); 2:62 Bimas menambah ۚ ×1 sesudah *rabbihim*
(Tanzil ×0); 2:63 Bimas menambah ۗ ×1 sesudah *aṭ-ṭūr* (Tanzil ×0); 2:64 Tanzil
memakai ۖ ×1 sesudah *dhālika* (Bimas ×0); 2:65 sepakat tanpa tanda. Ini
**pertama kalinya sejak 2:41–45 ada selisih posisi waqf antar-mushaf pada tiga
ayat sekaligus** (bandingkan 2:56–60: sepakat 100%; 2:54 pada dossier 2:51–55:
Tanzil 1 tanda vs Bimas 3 tanda). Perhatian: Bimas 2:61 menutup ayat dengan 'ain
kecil U+08D6 sebagai token ke-65 sesudah *yaʿtadūn* — itu penanda akhir rukuk,
bukan tanda waqf (D-35); Bimas 2:62 menempelkan waqf pada *rabbihim* tanpa spasi
("رَبِّهِمْۚ") dan Bimas 2:63 menempelkan waqf pada *aṭ-ṭūr* tanpa spasi, sehingga
hitungan pisah-spasi Bimas sama dengan Tanzil (24 dan 15) — bukan perbedaan kata.
**Yang harus dilakukan:** catat selisih posisi ini sebagai hasil pemeriksaan
(menarik karena berbeda dengan 2:56–60); putuskan codepoint tampilan (lihat
D-03); jangan jadikan kesepakatan posisi 2:56–60 sebagai pola umum — rentang ini
terbukti berbeda; untuk tiap waqf yang hanya ada di satu mushaf, nyatakan
statusnya (D-03, D-14).

### D-28 — Codepoint Bimas: maddah U+06E4 (2:61) dan ṣilah U+0656/U+0657 (2:61, 2:64)
Codepoint Bimas yang sudah dicatat di dossier sebelumnya, kini dengan instans
baru: (a) Bimas menulis *waqiththā'ihā* dan *wabā'ū* (2:61) dengan maddah kecil
**U+06E4** (ۤ), sedangkan Tanzil memakai maddah **U+0653** (ٓ) — tetapi Bimas
menulis *ātaynākum* (2:63) dengan maddah **U+0653**, jadi Bimas memakai **kedua**
codepoint maddah (U+0653 dan U+06E4) di dalam satu surah — jangan diasumsikan
satu codepoint per mushaf; (b) Bimas menulis *an-nabiyyīn* (2:61) dengan
**U+0656** (ٖ, subscript alef) di tempat Tanzil memakai tanda kecil **U+06E7**,
dan menulis *waraḥmatuhū* (2:64) dengan **U+0657** (ٗ) di tempat Tanzil memakai
waw kecil **U+06E5** (ۥ) — menguatkan pola yang sudah dicatat (Bimas memakai
U+0656/U+0657 untuk ṣilah, Tanzil U+06E6/U+06E5), kini dengan instans baru di
2:61 dan 2:64; (c) Bimas menulis *khāsi'īn* (2:65) dengan hamzah di bawah
**U+0655** di tempat Tanzil memakai hamzah di atas **U+0654** — pasangan
codepoint baru untuk hamzah sesudah tatweel. **Yang harus dilakukan:** tambahkan
U+06E7 (Tanzil, pada *an-nabiyyīn*) dan pasangan U+0654/U+0655 (hamzah
*khāsi'īn*) ke pemetaan codepoint Bimas vs Tanzil; jangan normalisasi codepoint
maddah/ṣilah/hamzah diam-diam saat menyalin teks Bimas.

### D-29 — Saksi pra-2019 untuk 2:61–65: SUDAH dikumpulkan (AlQuranCloud `id.indonesian`), saksi kedua masih terbuka
**Berbeda dengan dossier 2:56–60 (D-29: belum dikumpulkan), saksi pra-2019 untuk
rentang ini sudah dikumpulkan pada giliran ini** — AlQuranCloud `id.indonesian`,
diambil langsung 2026-11-30 (teks lengkap di §3.7). Perbedaan paling tajam
terhadap 2019: "Hai Musa" vs "Wahai Musa"; "kami tidak bisa sabar (tahan)" vs
"kami tidak tahan"; "mohonkanlah untuk kami kepada Tuhanmu, agar Dia mengeluarkan
bagi kami" vs "mohonkanlah kepada Tuhanmu untuk kami agar Dia memberi kami";
"sayur-mayurnya, ketimunnya, … bawang merahnya" vs "sayur-mayur, mentimun, …
bawang merah"; "Musa berkata: "Maukah kamu mengambil yang rendah sebagai
pengganti yang lebih baik?"" vs "Dia (Musa) menjawab, "Apakah kamu meminta
sesuatu yang buruk sebagai ganti dari sesuatu yang baik?""; "Lalu ditimpahkanlah
kepada mereka nista dan kehinaan" vs "Kemudian, mereka ditimpa kenistaan dan
kemiskinan"; "membunuh para Nabi yang memang tidak dibenarkan" vs "membunuh para
nabi tanpa hak (alasan yang benar)"; "orang-orang mukmin" vs "orang-orang yang
beriman"; "Shabiin" vs "Sabiin"; "hari kemudian" vs "hari Akhir"; "Kami angkatkan
gunung (Thursina)" vs "Kami angkat gunung (Sinai)"; "Peganglah teguh-teguh" vs
"Pegang teguhlah"; "kalau tidak ada karunia Allah" vs "seandainya bukan karena
karunia Allah"; "hari Sabtu" vs "hari Sabat". Resource 33 tetap bukan saksi
pra-2019 — ia redaksi ketiga (D-05). **Yang harus dilakukan:** kumpulkan saksi
pra-2019 kedua untuk 2:61–65 (alquranalhadi.com atau cetakan Depag lama),
bandingkan kata-per-kata dengan 2019 dan dengan `id.indonesian`; jangan jadikan
resource 33 sebagai pengganti saksi pra-2019.

### D-30 — abdihq.my.id / kamusbahasa.id / tartil.id / muslimkita.id untuk rentang ini belum terverifikasi
Upaya membuka abdihq.my.id dan kamusbahasa.id tidak dilakukan pada giliran ini
(bukan prioritas; dossier 2:56–60 mencatat abdihq 403 pada rentang sebelumnya).
Upaya membuka tartil.id (`/quran/surah/2`) menghasilkan **404** dan muslimkita.id
(`/quran/2`) menghasilkan **308** (pengalihan, tidak diikuti) — tidak dapat
diverifikasi apakah keduanya menampilkan redaksi resource 33 atau pemetaan
halaman untuk 2:61–65. Karena itu tidak ada klaim baru tentang keempat situs itu
untuk rentang ini; klaim lama (abdihq memakai resource 33 verbatim sampai 2:55)
tetap berlaku untuk rentang yang sudah diperiksa, bukan untuk rentang ini.
**Yang harus dilakukan:** coba lagi keempat situs itu untuk 2:61–65 pada sesi
terpisah (mungkin lewat peramban, bukan curl); bila berhasil, bandingkan
kata-per-kata dengan resource 33 dan 2019; bila tetap diblokir, catat sebagai
tidak terverifikasi — jangan jadikan keempatnya saksi 2019.

### D-31 — Catatan kaki Kemenag 2019 no. 29–30 terverifikasi ke laman Bimas; status cetak tetap DRAF
Catatan kaki no. 29 (2:62: "Sabiin adalah umat terdahulu yang percaya kepada
Tuhan Yang Maha Esa, tetapi tidak memeluk agama tertentu.") dan no. 30 (2:62:
"Ayat ini merupakan ketentuan umum bagi setiap umat pada masa mereka
masing-masing. Misalnya, umat Yahudi pada masa Nabi Musa a.s. dan umat Nasrani
pada masa Nabi Isa a.s.") **terverifikasi dari JSON laman Bimas sendiri**
(bukan hanya dari cermin) — nomor dan bunyi cocok dengan penanda pada ayat 2:62
di laman. Penomoran melanjutkan no. 28 (2:57) dengan benar. Tidak ada catatan
kaki pada 2:61, 2:63, 2:64, 2:65. Yang belum terverifikasi: bunyi dan nomor
catatan kaki terhadap **cetakan** LPMQ 2019 (label edisi tidak tampak di laman).
**Yang harus dilakukan:** verifikasi no. 29–30 ke cetakan/PDF resmi Kemenag 2019;
catat catatan kaki sebagai tafsir, bukan terjemahan; jangan jadikan penomoran
catatan Depag lama sebagai penomoran 2019 (peringatan dari dossier 2:51–55
tentang qurai.rhadzor.id).

### D-32 — Halaman morfologi QAC per kata: 7 lokus terverifikasi langsung oleh validasi; sisanya lihat D-47
Halaman word-by-word QAC untuk 2:61, 2:62, 2:63, 2:64, dan 2:65 **terbuka tanpa
429** pada sesi ini — bentuk kata, wazan, dan label sintaksis (CONJ/V/P/N/REL/
PN/DEM/COND/RSLT/LOC/EMPH/CERT/dll.) sudah terverifikasi. Halaman morfologi per
kata **terverifikasi langsung oleh tim validasi untuk 7 lokus** via
`wordmorphology.jsp` (lihat D-39): (2:61:2) q-w-l; (2:62:7) ṣ-b-ʾ; (2:61:52)
n-b-ʾ; (2:61:32) m-ṣ-r; (2:61:20) f-w-m; (2:63:6) ṭ-w-r; (2:65:7) s-b-t.
Tim anotasi mengklaim ke-73 halaman morfologi per kata berhasil dibuka — klaim
itu berselisih dengan cakupan pemeriksaan validasi; lihat D-47 (rekonsiliasi
koordinator). **Yang harus dilakukan:** verifikasi tiap akar kandidat lewat
`wordmorphology.jsp?location=(2:…:…)` (pola yang benar — lihat D-39) atau lewat
tautan kata pada halaman word-by-word QAC (yang mengarah ke
`qurandictionary.jsp?q=<akar>#(lokasi)`), satu per satu dengan jeda (jangan
paralel banyak sekaligus — pelajaran dari 429 pada dossier 2:36–40); bila halaman
morfologi tetap tidak terbuka, catat sebagai tidak terverifikasi dan jangan
nyatakan akar apa pun TERVALIDASI dari word-by-word saja (word-by-word memastikan
bentuk/wazan, bukan akar leksikal).

### D-33 — Bayna.co belum terverifikasi
Upaya membuka Bayna.co untuk 2:61 (`bayna.co/2/61`) menghasilkan **404** (pola
URL itu salah); pola URL Bayna yang benar tidak diketahui pada giliran ini.
Tidak ada hitungan token Bayna untuk 2:61–65. Status sama dengan dossier
2:26–30 s.d. 2:56–60 (Bayna belum terverifikasi di semua rentang itu).
**Yang harus dilakukan:** cari pola URL Bayna yang benar (mis. lewat pencarian
web atau tautan dari situs Bayna sendiri), lalu silang-cek hitungan token 2:61–65
(QAC 123 = Quran.com 123 = Tanzil 123); bila Bayna tidak dapat dibuka, catat
sebagai tidak terverifikasi — jangan jadikan ketiadaan Bayna sebagai selisih.

### D-34 — Batas perikop: 2:61 menutup rangkaian nikmat, 2:62 jeda doktrinal, 2:65 membuka episode Sabat
2:61 dibuka *wa-idh* (seperti 2:58 dan 2:60) dan merujuk kembali ke manna-salwa
yang diminta diganti — ayat ini menutup rangkaian nikmat 2:57–2:60 (awan,
manna-salwa, negeri, air) dengan hukuman kehinaan/kemiskinan/kemurkaan, sekaligus
membuka rangkaian pelanggaran berikutnya. Bila prototipe memotong perikop di
antara 2:60 dan 2:61 (mis. karena giliran dossier berganti di 2:61), pengguna akan
kehilangan sambungan "air dari batu → minta makanan lain → hukuman". 2:62 adalah
jeda doktrinal di tengah kisah (janji umum empat golongan) — tidak dibuka *wa-idh*
dan tidak melanjutkan narasi Bani Israil secara langsung; prototipe jangan
menampilkannya sebagai lanjutan kisah tanpa penanda jeda. 2:63–2:64 satu rangkaian
perjanjian → pelanggaran; 2:65 membuka episode Sabat yang berlanjut ke 2:66–2:67
(hukuman dan sapi betina) — jangan potong tampilan di antara 2:65 dan 2:66.
**Yang harus dilakukan:** tampilkan 2:60–2:61 sebagai satu sambungan narasi
(nikmat air → minta makanan lain → hukuman); beri penanda jeda pada 2:62;
tampilkan 2:63–2:64 sebagai satu rangkaian; jangan potong perikop di antara
2:65 dan 2:66 dalam tampilan prototipe; catat bahwa batas giliran dossier
(2:56–60 | 2:61–65) adalah batas kerja, bukan batas perikop.

### D-35 — 'Ain kecil U+08D6 di akhir 2:61 — TERKONFIRMASI sebagai penanda akhir rukuk 8; instans 2:71 juga terkonfirmasi dua saksi
Bacaan langsung laman Bimas pada giliran ini: ayat 2:61 ditutup dengan 'ain kecil
**U+08D6 (ࣖ)** sesudah *yaʿtadūn* — **terkonfirmasi**. Ini menutup rukuk 8
(2:60–2:61) dengan tiga saksi independen: Bimas 'ain kecil + Quran.com API
`ruku_number` (8 untuk 2:60–61, 9 mulai 2:62) + AlQuranCloud `ruku` (8 untuk
2:60–61, 9 mulai 2:62). **Rukuk 8 = 2:60–2:61 — hanya 2 ayat, rukuk terpendek
sejauh ini dalam Juz 1 yang sudah didossierkan.** Bukti penguat tambahan dari
giliran ini: pemindaian seluruh laman Bimas Al-Baqarah menemukan 'ain kecil
U+08D6 di akhir tepat **40 ayat**: 7, 20, 29, 39, 46, 59, 61, 71, 82, 86, 96, 103,
112, 121, 129, 141, 147, 152, 163, 167, 176, 182, 188, 196, 210, 216, 221, 228,
231, 235, 242, 248, 253, 257, 260, 266, 273, 281, 283, 286 — **tepat 40 instans,
cocok dengan 40 rukuk tradisional surah Al-Baqarah**, dan instans 2:71 cocok
dengan AlQuranCloud (ruku 9 s.d. 2:71, ruku 10 mulai 2:72) sehingga **rukuk 9 =
2:62–2:71 terkonfirmasi dua saksi** (Bimas + AlQuranCloud; Quran.com belum dicek
untuk 2:71). Tanzil txt-2 tidak memuat U+08D6 sama sekali (0× di seluruh berkas)
— penanda ini hanya ada di Bimas. Status hipotesis umum (semua 40 instans adalah
penanda akhir rukuk) tetap DRAF sampai dicek ke Mushaf Madinah cetak; tetapi
untuk instans 2:61 dan 2:71, korespondensi 'ain-kecil ↔ akhir-rukuk kini
terverifikasi dua/tiga saksi independen. **Yang harus dilakukan:** catat 2:61
sebagai akhir rukuk 8 yang terverifikasi dan 2:71 sebagai akhir rukuk 9 yang
terverifikasi dua saksi; verifikasi instans lain (terutama 2:7, 2:20, 2:29, 2:39,
2:46, 2:59 — sudah terverifikasi untuk 2:59) ke Mushaf Madinah cetak sebelum
hipotesis umum dinyatakan TERVALIDASI; pisahkan penanda ini dari tanda waqf dalam
tampilan (ia penanda struktur, bukan tanda baca).

### D-36 — Redaksi ketiga: tidak ada tipografi keliru yang mencolok pada 2:61–65; bukti pemisah tetap pola sistematis
Berbeda dengan 2:60 ("memacarlah"), resource 33 pada 2:61–65 tidak memuat salah
ketik yang jelas keliru. Bukti pemisah resource 33 dari 2019 pada rentang ini
tetap pola sistematisnya: pembuka "Dan" (2:61, 2:63, 2:65), "Kami ampuni/turunkan"
tidak muncul di sini, penghilangan "selalu" (2:61, dua kali), "bagi" vs "kepada"
tidak muncul di sini, "Sabiin" ditulis "ṣābiīn" dengan ṣ dan macron (2:62),
"hari Akhir" ditulis "hari akhir" (2:62), "(pasti)" dihilangkan (2:62),
"seandainya" ditulis "sekiranya" (2:64), "Sungguh, kamu benar-benar telah
mengetahui" ditulis "Dan sungguh, kamu telah mengetahui" (2:65), dan catatan
kaki 1–2 pada 2:62 dan 2:65 (bukan 29–30). **Yang harus dilakukan:** catat pola
ini sebagai alat uji redaksi ketiga untuk rentang ini; jangan perbaiki diam-diam
bila mengutip resource 33 (kutip apa adanya dengan label); jangan jadikan redaksi
yang memuat pola ini sebagai saksi 2019; ingat pengecualian 2:63 (lihat D-45).

### D-37 — Status tafsir ketiga mufasir untuk 2:61–65: Hamka dan Kemenag lengkap, Al-Mishbah timpang
Teks langsung Hamka (*Tafsir Al-Azhar*) dan Kemenag (*Al-Qur'an dan Tafsirnya*
tahlili) untuk 2:61–65 **dibaca** pada sesi ini (dari reproduksi daring — nomor
jilid/halaman tetap DRAF, lihat D-07); Kemenag ringkas/wajiz hanya terbaca
untuk 2:61 dan 2:64. Teks langsung Quraish Shihab (*Tafsir Al-Mishbah*)
**tidak berhasil dibaca** pada sesi ini: uraian langsung atas 2:61, 2:63, 2:64,
2:65 **KOSONG/DRAF**; atas 2:62 hanya tersedia poin-poin sekunder berlabel
(*hādū* vs *yahūd*, Al-Mishbah 1:207; surga-neraka hak prerogatif Allah, 1:216 —
keduanya DRAF) dan jejak terjemahannya (surahquran.com, bukan teks tafsir).
Atribusi "Tafsir Quraish Shihab dkk" (webquran.net) dan "Tafsir Muntakhab"
(surahquran.com) beredar untuk teks terjemahan Quraish Shihab yang sama; jangan
samakan teks terjemahan itu dengan teks tafsir *Al-Mishbah* — perlu dipastikan
apakah "Tafsir Muntakhab" di surahquran.com memang terjemahan Quraish Shihab
atau karya lain. Muatan `tafsirShort`/`tafsir_tahlili` di laman Bimas belum
diekstrak (D-24). **Yang harus dilakukan:** tim tafsir membaca Al-Mishbah
langsung untuk 2:61–65 dan mencatat edisi cetak/jilid/halaman; sampai saat itu
perbandingan pada keempat ayat itu dinyatakan **timpang** (bukan lengkap) di
prototipe, dan kolom Al-Mishbah untuk 2:61, 2:63, 2:64, 2:65 menampilkan label
KOSONG/DRAF dengan penjelasan, bukan ringkasan yang disusun dari Hamka/Kemenag.

### D-38 — Ayat terpanjang: 2:61 (59 token) melampaui 2:60 (28 token); klaim dossier 2:56–60 perlu pembaruan cakupan
2:61 = **59 token** (QAC = Quran.com API = Tanzil, selisih 0) — lebih dari dua
kali lipat ayat terpanjang sebelumnya (2:60, 28 token) dan ayat terpanjang sejauh
ini dalam pekerjaan dossier Juz 1 (2:1–2:65). Klaim dossier 2:56–60 §9.3 ("2:60
(28 token) ayat terpanjang sejauh ini di Juz 1 yang sudah didossierkan") kini
kedaluwarsa cakupannya — benar sampai 2:60, salah bila dibaca sampai 2:65.
Kumulatif token Juz 1 s.d. 2:65 = 998 token (36+56+60+78+101+119+80+70+51+66+67+
91+123). **Yang harus dilakukan:** koordinator memperbarui klaim "ayat
terpanjang" di dossier 2:56–60 (atau mencatat cakupannya "sampai 2:60");
prototipe yang menampilkan statistik panjang ayat harus memakai angka 59 untuk
2:61; jangan jadikan panjang 2:61 sebagai pola (ayat berikutnya 2:62–2:65 hanya
24/15/13/12 token).

### D-39 — Putusan sengketa D-40 dossier 2:56–60: `wordmorphology.jsp` BENAR, `morphology.jsp` SALAH, `qurandictionary.jsp` rute ketiga yang sah
Sengketa antar-agen pada dossier 2:56–60 (D-40): agen anotasi melaporkan 20 lokus
morfologi QAC terbuka langsung (`wordmorphology.jsp`); agen validasi melaporkan
`morphology.jsp` mengembalikan halaman muka QAC. **Diputuskan pada giliran ini
dengan uji langsung tiga pola URL pada lokus yang sama (2:61:2):**
(a) `corpus.quran.com/wordmorphology.jsp?location=(2:61:2)` — **TERBUKA dan
memuat analisis morfologi per kata**: "The second word of verse (2:61) is divided
into 2 morphological segments. A verb and subject pronoun. … The verb's triliteral
root is *qāf wāw lām* (ق و ل)." Enam lokus uji tambahan semuanya terbuka tanpa
429 dan menyatakan akarnya: (2:62:7) ṣ-b-ʾ; (2:61:52) n-b-ʾ; (2:61:32) m-ṣ-r;
(2:61:20) f-w-m; (2:63:6) ṭ-w-r; (2:65:7) s-b-t. (b)
`corpus.quran.com/morphology.jsp?location=(2:61:2)` — **mengembalikan halaman
muka QAC** (sambutan "Welcome to the Quranic Arabic Corpus…", tanpa analisis
kata) — pola URL ini memang salah; laporan agen validasi sebelumnya benar tentang
pola ini. (c) Tautan kata pada halaman word-by-word mengarah ke
`corpus.quran.com/qurandictionary.jsp?q=<akar>#(lokasi)` — diverifikasi untuk
(2:61:2): `qurandictionary.jsp?q=qwl#(2:61:2)` membuka halaman kamus akar q-w-l
("occurs 1722 times in the Quran, in six derived forms") dengan jangkar ke
(2:61:2) dalam daftar — rute ketiga yang sah menuju akar, meskipun bukan halaman
analisis per kata. **Kesimpulan:** kedua agen sebelumnya benar tentang pola URL
yang mereka pakai; yang salah adalah nama polanya. Pola yang benar untuk analisis
morfologi per kata adalah **`wordmorphology.jsp?location=(…)`, bukan
`morphology.jsp?location=(…)`**. **Yang harus dilakukan:** tim anotasi memakai
`wordmorphology.jsp` (atau tautan kata word-by-word → `qurandictionary.jsp`)
untuk verifikasi akar; jangan memakai `morphology.jsp` untuk lokus per kata;
koordinator mencatat putusan ini di D-40 dossier 2:56–60 (sengketa ditutup untuk
pola URL; verifikasi 116 token tersisa pada rentang ini tetap tugas anotasi —
lihat D-32/D-47).

### D-40 — Koreksi lintas-dossier (dari validasi, bagian (4))
1. **Revisi varian 2:28–2:29 dossier 2:26–30 menurut bacaan langsung Bimas —
   TERNYATA SUDAH ADA di §3 dossier itu.** Bacaan langsung laman Bimas pada
   giliran ini (2:28: "Bagaimana kamu ingkar kepada Allah, padahal kamu (tadinya)
   mati, lalu Dia menghidupkan kamu, kemudian Dia akan mematikan kamu, Dia akan
   menghidupkan kamu kembali, dan kepada-Nyalah kamu dikembalikan?"; 2:29:
   "Dialah (Allah) yang menciptakan segala yang ada di bumi untukmu, kemudian Dia
   menuju ke langit, lalu Dia menyempurnakannya menjadi tujuh langit. Dia Maha
   Mengetahui segala sesuatu.") **identik kata-per-kata** dengan §3 dossier
   2:26–30 — termasuk "akan" dua kali dan tanda tanya penutup pada 2:28, serta
   "untukmu" (bukan "untuk kalian") dan "Dia Maha Mengetahui" tanpa "Dan" pada
   2:29. Dossier 2:26–30 baris 200 bahkan menyatakan sendiri: "2:29 "untukmu" vs
   "untuk kalian": redaksi utama §3 mengikuti bacaan langsung Bimas ("untukmu")".
   Maka catatan "masih belum diterapkan" yang dibawa dossier 2:51–55 (§9.2 butir
   c) dan dossier 2:56–60 (§9.2 butir 3) **kedaluwarsa** — butir itu dapat
   **ditutup untuk teks §3**. Yang tersisa: (i) varian "untuk kalian" tetap
   tercatat di D-05 dossier 2:26–30 sebagai mikro-varian antar-sumber — itu
   disengaja, bukan kesalahan; (ii) catatan kaki no. 12 pada 2:29 (lihat butir 2
   di bawah) belum dicatat di dossier itu.
2. **Catatan kaki no. 12 pada 2:29 belum dicatat di dossier 2:26–30.**
   Bacaan langsung laman Bimas menunjukkan penanda "12" pada terjemahan 2:29
   (sesudah "tujuh langit."), dengan bunyi (dari JSON laman): "Langit yang
   bermakna ruang di luar bumi dengan segala isinya (bulan, planet, komet,
   bintang, galaksi) yang jumlahnya tidak berhingga (disimbolkan dengan ungkapan
   tujuh langit) sesungguhnya terus berevolusi. Banyak bintang yang mati, namun
   banyak juga bintang yang lahir. Adapun yang dimaksud dengan menyempurnakan
   adalah terus berlangsungnya proses pembentukan bintang-bintang baru sejak
   pembentukan…" Pencarian pada dossier 2:26–30 menghasilkan **0 kemunculan**
   "no. 12" / "catatan kaki 12" — dossier itu tidak mencatat catatan kaki ini.
   Koordinator: tambahkan catatan kaki no. 12 (2:29) ke dossier 2:26–30 sebagai
   tafsir, bukan terjemahan; verifikasi ke cetakan 2019.
3. **Dossier 2:31–35 TIDAK memakai resource 33 sebagai saksi 2019 — tidak ada
   perbaikan yang diperlukan.** Dossier itu sudah berlabel eksplisit: "Quran.com
   API resource 33 (varian B) berbeda sistematis dari Bimas langsung; tahun
   edisinya belum terverifikasi — jangan disebut "2019"" (catatan redaksi §3.7)
   dan D-18: "Divergensi sistematis Quran.com API resource 33 vs Bimas langsung
   — putuskan sumber teks utama (Bimas langsung sebagai acuan)". Butir
   bersyarat "perbaiki bila memakai resource 33 sebagai saksi 2019" **tidak
   terpenuhi** untuk dossier 2:31–35 — dapat ditutup untuk dossier itu.
4. **Dossier 2:26–30 juga TIDAK memakai resource 33 sebagai saksi 2019.**
   Pencarian pada dossier itu menghasilkan **0 kemunculan** "resource 33";
   D-19-nya sudah membedakan tiga redaksi (varian A 2019; varian B resource 33;
   varian ketiga blogspot). Butir bersyarat yang sama **tidak terpenuhi** untuk
   dossier 2:26–30 — dapat ditutup untuk dossier itu.
5. **Klaim "ayat terpanjang" dossier 2:56–60 perlu pembaruan cakupan** (lihat
   D-38): 2:61 (59 token) melampaui 2:60 (28 token).
6. **Hipotesis 'ain kecil U+08D6 (D-35 dossier 2:46–50) makin kuat** (lihat
   D-35): 40 instans di seluruh laman Bimas Al-Baqarah, cocok dengan 40 rukuk
   tradisional; instans 2:61 dan 2:71 terverifikasi dua/tiga saksi pada giliran
   ini. Hipotesis umum tetap DRAF sampai cek cetak.
7. **Dossier 2:56–60 D-40 (sengketa pola URL morfologi QAC) — DIPUTUSKAN**
   (lihat D-39): `wordmorphology.jsp` benar; `morphology.jsp` salah;
   `qurandictionary.jsp?q=<akar>#(lokasi)` rute ketiga yang sah.
8. **Deret tatweel lintas-rentang** diperbarui: **0/4/1/1/1/0/0/5**
   (2:26–30 s.d. 2:61–65). 2:61–65 = 5 tatweel — terbanyak per rentang sejauh ini.
9. **Dossier 2:56–60 D-27/D-29 (catatan kaki, saksi pra-2019):** saksi pra-2019
   untuk 2:61–65 **sudah dikumpulkan** pada giliran ini (`id.indonesian`, lihat
   D-29); catatan kaki no. 29–30 **terverifikasi** dari JSON laman Bimas (lihat
   D-31).
10. **Pola waqf lintas-mushaf:** kesepakatan posisi waqf 100% pada 2:56–60
    **tidak berlanjut** — rentang ini selisih pada 2:62, 2:63, 2:64 (lihat D-27).
11. **Pola codepoint waqf:** generalisasi "Tanzil memakai U+06D6/U+06DA, Bimas
    memakai U+06D7" **batal** — Tanzil 2:61 memakai U+06D7 ×3 (lihat D-42).
12. **Pola tatweel Quran.com:** Quran.com menambah tatweel lagi (2:61 +2, 2:62
    +3, 2:63 +2, 2:64 +1, 2:65 +1 vs Tanzil) — termasuk pada ayat yang tatweel
    Tanzil-nya 0 (lihat D-26).

### D-41 — Saksi halaman digital kedua/ketiga gagal (tartil.id 404, muslimkita.id 308)
Pemetaan halaman mushaf 2:61 hlm. 9, 2:62–65 hlm. 10 bersandar pada dua saksi
API yang sepakat (Quran.com API `by_key` + `by_page`, AlQuranCloud `page`),
tetapi tartil.id GAGAL diakses sebagai saksi ketiga pada tugas ini (rute
`/quran/surah/2` → 404) dan muslimkita.id menghasilkan **308** (pengalihan,
tidak diikuti — konten tidak terverifikasi). BUKAN bukti bahwa pemetaan Quran.com
salah — hanya berarti saksi kedua/ketiga belum diperoleh. **Yang harus
dilakukan:** cari saksi digital kedua (atau cek cetak) sebelum halaman ini
dinyatakan TERVALIDASI; prototipe harus menampilkan halaman per ayat, bukan satu
nilai per rentang.

### D-42 — Waqf U+06D7 (ۗ) muncul di dalam berkas Tanzil sendiri (2:61 ×3)
Berkas Tanzil 2:61 memuat waqf **U+06D7 ×3** (sesudah *sa'altum*, sesudah
*Allāh* pertama, sesudah *al-ḥaqq*) di samping U+06D6 ×1 dan U+06DA ×1.
Ini membatalkan generalisasi implisit dossier-dossier sebelumnya yang
menggambarkan Tanzil sebagai pemakai U+06D6/U+06DA dan Bimas sebagai pemakai
U+06D7: **codepoint U+06D7 muncul di dalam berkas Tanzil sendiri**.
Pemetaan codepoint waqf harus dinyatakan per ayat (atau per lokus), bukan per
mushaf. **Yang harus dilakukan:** perbarui pemetaan codepoint lintas-dossier
dengan temuan ini; periksa apakah U+06D7 muncul juga di ayat lain berkas Tanzil
(mis. pada rentang 2:66–70) pada pemeriksaan lintas-dossier berikutnya; jangan
tulis "Tanzil memakai ۖ/ۚ, Bimas memakai ۗ" sebagai pernyataan umum.

### D-43 — Tatweel ganda Bimas pada 2:62 (satu token, dua tatweel)
Bimas menulis token *waṣ-ṣābi'īn* (2:62:7) dengan **tatweel ×2 di dalam satu
token** (render: "وَٱلصَّابِــِٕينَ"), sedangkan Tanzil menulis token yang sama
dengan tatweel ×1 dan menaruh tatweel keduanya pada *al-ākhir* (2:62:12).
Total tatweel Bimas 2:62 = 2 (sama dengan Tanzil 2), tetapi distribusinya
berbeda: Bimas 2+0, Tanzil 1+1. Bimas 2:61 menghapus kedua tatweel Tanzil
(*bi-āyāti*, *an-nabiyyīn*), sedangkan Bimas 2:65 mempertahankan tatweel
*khāsi'īn* (×1, sama dengan Tanzil). **Yang harus dilakukan:** catat distribusi
tatweel Bimas per token (bukan hanya per ayat) pada pemeriksaan ortografi
berikutnya; jangan samakan hitungan tatweel per ayat dengan hitungan per token;
jangan salin ejaan Bimas *aṣ-ṣābi'īn* bertatweel ganda ke kolom Arab.

### D-44 — Medan `arab` JSON laman Bimas ≠ teks Arab HTML yang dirender
Muatan JSON laman Bimas (di dalam skrip `self.__next_f`) memuat medan `arab`
per ayat — tetapi medan itu **tidak sama** dengan teks Arab pada elemen HTML
`<p class="bi-ayat-arab">` yang dirender: medan JSON tidak memuat tanda waqf
dan 'ain kecil (hitungan waqf 0 dan 'ain 0 untuk 2:61–65 pada medan JSON,
berbanding 7 waqf + 1 'ain pada HTML), dan pendekodean `unicode_escape` atas
skrip itu merusak rangkaian UTF-8 (mojibake pada transliterasi Latin).
Sebaliknya, medan `translationId`, `latin`, dan `footnotes` pada JSON yang sama
**cocok** dengan HTML yang dirender (catatan kaki no. 29–30 dan terjemahan 2:61–65
terverifikasi dari JSON). **Yang harus dilakukan:** pakai teks Arab HTML yang
dirender (`<p class="bi-ayat-arab">`) sebagai saksi ortografi Bimas, bukan medan
`arab` JSON; medan JSON boleh dipakai untuk terjemahan, transliterasi, catatan
kaki, dan `tafsirShort`; catat perbedaan ini agar giliran berikutnya tidak
salah memakai medan JSON sebagai saksi ortografi.

### D-45 — Keterbatasan alat uji redaksi ketiga: 2:63 resource 33 PALING DEKAT dengan 2019, tetapi tidak identik (koreksi koordinator)
Quran.com API resource 33 untuk 2:63 — "Dan (ingatlah) ketika Kami mengambil
janji kamu dan Kami angkat gunung (Sinai) di atasmu (seraya berfirman), "Pegang
teguhlah apa yang telah Kami berikan kepadamu dan ingatlah apa yang ada di
dalamnya, agar kamu bertakwa."" — **berbeda dari bacaan langsung Bimas (2019)
pada tiga titik kecil**: pembuka "Dan" (2019 tanpa "Dan"), "janji kamu" (2019
"janjimu"), dan koma sebelum "agar" (2019 tanpa koma). Berkas validasi
menyatakan kedua redaksi itu "identik kata-per-kata" untuk 2:63; pernyataan
itu **dikoreksi koordinator** karena kutipan resource 33 yang sama dalam
berkas itu sendiri menunjukkan ketiga perbedaan di atas (lihat §3.7 dan
§9.1 butir 5). Yang tetap benar dari D-45 berkas validasi: 2:63 adalah
satu-satunya ayat pada rentang ini yang paling dekat antar kedua redaksi,
dan pola sistematis resource 33 (pembuka "Dan", "Kami ampuni/turunkan",
"bagi" vs "kepada", penghilangan "selalu") adalah alat uji yang **tidak
berlaku universal**: pada ayat yang redaksinya memang hampir sama, kedua
redaksi tidak dapat dibedakan dari substansi teksnya. **Yang harus dilakukan:**
jangan nyatakan suatu redaksi sebagai 2019 semata-mata karena cocok dengan
resource 33 pada satu ayat (khususnya 2:63); pembedaan redaksi harus memakai
sumber (Bimas langsung vs Quran.com API resource 33), bukan kemiripan teks;
catat 2:63 sebagai ayat yang paling dekat — bukan identik — antara kedua
redaksi itu.

### D-46 — Isi catatan kaki Quran.com (resource 33 dan resource 20) belum terambil
Resource 33: 2:62 catatan ¹ (sesudah "ṣābiīn"), 2:65 catatan ¹ dan ²; resource
20: 2:62 catatan ¹. Endpoint API footnotes mengembalikan 404 untuk keempat id
catatan kaki (134982, 134983, 134984, 195957) dan teks laman quran.com tidak
memuat isi catatan — perlu cek manual di laman. **Yang harus dilakukan:**
ambil isi keempat catatan kaki itu secara manual dari laman quran.com; jangan
jadikan penomoran catatan Quran.com (1–2) sebagai penomoran Kemenag 2019
(29–30).

### D-47 — Konflik cakupan verifikasi morfologi: anotasi mengklaim ke-73 halaman morfologi terbuka, validasi hanya memverifikasi 7 lokus langsung (rekonsiliasi koordinator)
Tim anotasi (§8 berkas kerja) mengklaim ke-73 halaman morfologi per kata
berhasil dibuka dengan HTTP 200 pada sesi ini dan menetapkan 59 akar sebagai
TERVALIDASI atas dasar itu. Tim validasi (D-32/D-39) hanya membuka langsung
7 lokus via `wordmorphology.jsp` — (2:61:2) q-w-l, (2:62:7) ṣ-b-ʾ, (2:61:52)
n-b-ʾ, (2:61:32) m-ṣ-r, (2:61:20) f-w-m, (2:63:6) ṭ-w-r, (2:65:7) s-b-t —
dan menyatakan 116 token lainnya belum dibuka halaman morfologinya satu per
satu. Kedua klaim tidak dapat didamaikan dari berkas-berkas yang ada: anotasi
tidak menyertakan kutipan per lokus untuk ke-73 halaman itu, dan validasi
tidak menguji lokus-lokus di luar ketujuh itu. **Keputusan koordinator:**
dossier mempertahankan tabel akar §4.7 beserta statusnya (59 TERVALIDASI,
2 DRAF), tetapi label TERVALIDASI pada 59 akar itu membawa catatan sengketa
cakupan ini dan **tidak boleh dikutip sebagai putusan final morfologi per
kata** sebelum manusia memverifikasi ulang lokus-lokus itu lewat tautan kata
pada halaman word-by-word QAC atau `wordmorphology.jsp`, satu per satu
dengan jeda. Sengketa pola URL-nya sendiri sudah diputuskan (D-39) dan
tidak lagi diperselisihkan; yang tersisa ialah cakupan pemeriksaan.

## §8 — Berkas kerja

- `workspace/goals/qur-an-corpus-lab/hidden_files/dossier-teks-terjemahan-qs-2-61-65.md`
  (593 baris) — teks Arab Tanzil + Bimas, transliterasi, terjemahan 2019 /
  pra-2019 / varian B / Saheeh, waqf, encoding, paralelisme, sumber; DRAF
  lokal T-01–T-18.
- `workspace/goals/qur-an-corpus-lab/hidden_files/anotasi-al-baqarah-2-61-65.md`
  (508 baris) — anotasi per token (123 token), daftar akar (61 akar, 61
  lema), catatan morfologi/i'rāb, kemunculan pertama; DRAF lokal M-01–M-11.
- `workspace/goals/qur-an-corpus-lab/hidden_files/tafsir-al-baqarah-2-61-65.md`
  (1.156 baris) — makna leksikal, perbandingan tafsir per ayat, pola umum,
  perbedaan penekanan, topik sensitif, asbabun nuzul; DRAF lokal D-01–D-15.
- `workspace/goals/qur-an-corpus-lab/hidden_files/validasi-al-baqarah-2-61-65.md`
  (1.503 baris) — daftar periksa A–K, daftar DRAF D-01–D-45, qiraat,
  koreksi lintas-dossier, log verifikasi sesi ini.

**Pemetaan nomor DRAF lokal ke daftar gabungan §7:**

| Berkas kerja | Nomor lokal | Nomor gabungan §7 |
|---|---|---|
| Teks | T-01 | D-05 |
| Teks | T-02 | D-02 |
| Teks | T-03 | D-04 |
| Teks | T-04 | D-11 |
| Teks | T-05 | D-35 |
| Teks | T-06 | D-11 |
| Teks | T-07 | D-26 |
| Teks | T-08 | D-03 / D-27 |
| Teks | T-09 | D-31 |
| Teks | T-10 | D-46 |
| Teks | T-11 | D-05 / D-36 |
| Teks | T-12 | D-05 |
| Teks | T-13 | D-21 |
| Teks | T-14 | D-21 |
| Teks | T-15 | D-16 |
| Teks | T-16 | D-16 |
| Teks | T-17 | D-13 |
| Teks | T-18 | D-10 |
| Anotasi | M-01, M-02 | D-06 |
| Anotasi | M-03 | D-33 |
| Anotasi | M-04, M-05 | D-06 / D-11 |
| Anotasi | M-06 | D-15 |
| Anotasi | M-07 | D-11 |
| Anotasi | M-08 | D-06 |
| Anotasi | M-09 | D-11 |
| Anotasi | M-10 | D-15 |
| Anotasi | M-11 | D-04 |
| Tafsir | D-01 | D-07 |
| Tafsir | D-02, D-03 | D-37 |
| Tafsir | D-04, D-05 | D-07 |
| Tafsir | D-06 | D-10 |
| Tafsir | D-07 | D-20 |
| Tafsir | D-08 | D-17 |
| Tafsir | D-09 | D-16 |
| Tafsir | D-10 | D-18 |
| Tafsir | D-11 | D-16 |
| Tafsir | D-12 | D-20 |
| Tafsir | D-13 | D-08 |
| Tafsir | D-14 | D-37 |
| Tafsir | D-15 | D-07 |
| Validasi | D-01–D-45 | D-01–D-45 (sama) |
| Koordinator | — | D-46 (dari T-10), D-47 (baru) |

## §9 — Rekonsiliasi antar-berkas kerja + ringkasan eksekutif

### §9.1 — Konflik yang direkonsiliasi koordinator

1. **Hitungan token berkonten: 73 vs 69.** Anotasi menghitung 73 berkonten
   + 47 fungsi + 3 nama diri (*Mūsā*, *an-naṣārā*, *aṣ-ṣābi'īn*) = 123;
   validasi (D-06) menghitung 69 berkonten berakar + 47 fungsi + 7 nama diri
   (*Mūsā* 1× + *Allāh* 4× + *naṣārā* + *ṣābi'īn*) = 123, karena validasi
   memasukkan *Allāh* (4×) dan *naṣārā*/*ṣābi'īn* ke nama diri. Penjumlahan
   sama (123); klasifikasi berbeda. **Keputusan:** dossier ini memakai
   konvensi anotasi — 73 + 47 + 3 = 123 — karena *Allāh* dihitung berkonten
   berakar DRAF (seperti dossier-dossier sebelumnya) dan nama diri tanpa akar
   dipisah sebagai kategori sendiri. Angka "69" validasi dicatat di D-06
   sebagai varian penghitungan yang sama, bukan selisih.
2. **Jumlah akar: 61 vs 62.** Anotasi §4.7: 61 akar berbeda (59 TERVALIDASI,
   2 DRAF), 61 lema. Validasi D-06: "62 akar kandidat + Allāh DRAF + Mūsā PN"
   — angka 62 itu **menambah n-ṣ-r dan ṣ-b-ʾ** untuk *an-naṣārā* dan
   *aṣ-ṣābi'īn*, yang dihitung nama diri tanpa akar oleh anotasi.
   **Keputusan:** dossier memakai 61 akar / 61 lema / 59 TERVALIDASI /
   2 DRAF. Tidak ada perbedaan substansi — hanya konvensi pencatatan
   *naṣārā*/*ṣābi'īn* (lihat D-06 untuk hitungan alternatif 63/65 akar).
3. **Verifikasi halaman morfologi QAC: ke-73 halaman terbuka vs 7 lokus
   terverifikasi langsung.** Anotasi (§8) mengklaim ke-73 halaman morfologi
   per kata berhasil dibuka dengan HTTP 200. Validasi (D-32/D-39) hanya
   membuka langsung 7 lokus via `wordmorphology.jsp` dan menyatakan 116
   token lainnya belum dibuka satu per satu. **Keputusan:** sengketa pola
   URL-nya (D-40 dossier 2:56–60) **diputuskan** — `wordmorphology.jsp`
   benar (D-39) — tetapi sengketa cakupannya dicatat sebagai butir DRAF baru
   **D-47**: label TERVALIDASI pada 59 akar §4.7 tidak boleh dikutip sebagai
   putusan final morfologi per kata sebelum manusia memverifikasi ulang
   lokus-lokus itu.
4. **Kolom Arab anotasi belum diverifikasi byte-per-byte vs
   teks/validasi sudah memverifikasi dari berkas Tanzil asli.** Anotasi
   menyatakan kolom Arab tabelnya mengikuti tampilan QAC/Quran.com dan
   transliterasinya memakai gaya QAC (M-11). Teks dan validasi pada giliran
   ini berhasil mengunduh ulang berkas Tanzil v1.1 (SHA-256 identik) dan
   memverifikasi teks secara programatis. **Keputusan:** kolom Arab otoritatif
   dossier ini adalah §3 (Tanzil, disisipkan programatik dari berkas asli);
   tabel anotasi §4 dipertahankan apa adanya dengan catatan ini. Perbedaan
   ortografi yang teramati (Quran.com menambah tatweel pada kelima ayat,
   D-26) tidak boleh disalin ke kolom Arab.
5. **Klaim "2:63 resource 33 identik kata-per-kata dengan 2019" (validasi
   D-45) — DIKOREKSI.** Kutipan resource 33 yang sama dalam berkas validasi
   itu sendiri ("Dan (ingatlah) ketika Kami mengambil janji kamu…") berbeda
   dari bacaan langsung Bimas 2019 ("(Ingatlah) ketika Kami mengambil
   janjimu…") pada tiga titik: pembuka "Dan", "janji kamu" vs "janjimu",
   dan koma sebelum "agar" (lihat §3.7). **Keputusan (koreksi koordinator):**
   2:63 adalah ayat yang **paling dekat** antar kedua redaksi, tetapi
   **tidak identik**. D-45 dalam daftar gabungan §7 ditulis ulang dengan
   koreksi ini; kesimpulan umumnya tetap berlaku — alat uji redaksi ketiga
   tidak berlaku universal untuk substansi ayat itu.
6. **Saksi pra-2019: "belum dikumpulkan" (pola dossier 2:56–60) vs sudah
   dikumpulkan (teks §3.7).** Berkas teks mengumpulkan dan membandingkan
   saksi pra-2019 — AlQuranCloud `id.indonesian` — untuk kelima ayat.
   **Keputusan:** D-29 dalam daftar gabungan §7 berbunyi baru: satu saksi
   pra-2019 sudah ada, saksi kedua (alquranalhadi.com / cetakan Depag
   lama) masih terbuka.
7. **Klaim "ayat terpanjang" dossier 2:56–60.** Berkas teks dan validasi
   sepakat: 2:61 (59 token) melampaui 2:60 (28 token) lebih dari dua kali
   lipat. **Keputusan:** 2:61 adalah **ayat terpanjang sejauh ini** dalam
   pekerjaan dossier Juz 1; klaim dossier 2:56–60 §9.3 perlu pembaruan
   cakupan ("sampai 2:60") — lihat D-38 dan §9.2 butir 5.

### §9.2 — Koreksi lintas-dossier (dari validasi, bagian (4))

| # | Sasaran | Temuan giliran ini | Status |
|---|---------|-------------------|--------|
| 1 | Dossier 2:26–30 §3 (varian 2:28–2:29) | Bacaan langsung Bimas 2:28–2:29 **identik kata-per-kata** dengan §3 dossier itu (termasuk "untukmu", "akan" ×2, tanda tanya 2:28). Catatan "masih belum diterapkan" di dossier 2:51–55 §9.2c dan 2:56–60 §9.2.3 **kedaluwarsa** — butir ditutup untuk teks §3. | Tutup (§3). Sisa: varian "untuk kalian" tetap tercatat sebagai mikro-varian (disengaja). |
| 2 | Dossier 2:26–30 (catatan kaki 2:29) | Catatan kaki no. 12 pada 2:29 ("Langit yang bermakna ruang di luar bumi…") **tidak dicatat** di dossier itu (0 kemunculan). | Terbuka — tambahkan sebagai tafsir; verifikasi ke cetakan 2019. |
| 3 | Dossier 2:31–35 (resource 33 sebagai saksi 2019?) | **Tidak** memakai resource 33 sebagai saksi 2019 — sudah berlabel "varian B" dan larangan menyebutnya "2019". | Tutup — tidak ada perbaikan. |
| 4 | Dossier 2:26–30 (resource 33 sebagai saksi 2019?) | **Tidak** memakai resource 33 sama sekali (0 kemunculan); D-19 sudah membedakan tiga redaksi. | Tutup — tidak ada perbaikan. |
| 5 | Dossier 2:56–60 §9.3 ("ayat terpanjang") | Klaim "2:60 (28 token) ayat terpanjang sejauh ini" kedaluwarsa cakupannya — 2:61 = 59 token. | Terbuka — perbarui cakupan ("sampai 2:60"). |
| 6 | Dossier 2:46–50 D-35 (hipotesis 'ain kecil) | Makin kuat: 40 instans di seluruh laman Bimas Al-Baqarah = 40 rukuk tradisional; 2:61 dan 2:71 terverifikasi dua/tiga saksi pada giliran ini. Hipotesis umum tetap DRAF sampai cek cetak. | Terbuka (hipotesis umum) — penguat baru dicatat. |
| 7 | Dossier 2:56–60 D-40 (sengketa pola URL morfologi QAC) | **Diputuskan:** `wordmorphology.jsp` benar (7 lokus terbuka, akar dinyatakan); `morphology.jsp` mengembalikan halaman muka (salah); `qurandictionary.jsp?q=<akar>#(lokasi)` rute ketiga yang sah. | Tutup (pola URL). Sisa: verifikasi 116 token tersisa rentang ini (D-32/D-47). |
| 8 | Deret tatweel lintas-rentang | Seri diperbarui: **0/4/1/1/1/0/0/5** (2:26–30 s.d. 2:61–65). 2:61–65 = 5 tatweel — terbanyak per rentang sejauh ini. | Dicatat — perbarui deret di dossier berikutnya. |
| 9 | Dossier 2:56–60 D-27/D-29 (catatan kaki, saksi pra-2019) | Saksi pra-2019 untuk 2:61–65 **sudah dikumpulkan** pada giliran ini (`id.indonesian`, lihat D-29); catatan kaki no. 29–30 **terverifikasi** dari JSON laman Bimas (lihat D-31). | Dicatat — pola D-29 dossier 2:56–60 tidak berlaku lagi untuk rentang ini. |
| 10 | Pola waqf lintas-mushaf | Kesepakatan posisi waqf 100% pada 2:56–60 **tidak berlanjut** — rentang ini selisih pada 2:62, 2:63, 2:64 (lihat D-27). | Dicatat — jangan generalisasi dari 2:56–60. |
| 11 | Pola codepoint waqf | Generalisasi "Tanzil memakai U+06D6/U+06DA, Bimas memakai U+06D7" **batal** — Tanzil 2:61 memakai U+06D7 ×3 (lihat D-42). | Terbuka — perbarui pemetaan codepoint lintas-dossier. |
| 12 | Pola tatweel Quran.com | Quran.com menambah tatweel lagi (2:61 +2, 2:62 +3, 2:63 +2, 2:64 +1, 2:65 +1 vs Tanzil) — termasuk pada ayat yang tatweel Tanzil-nya 0 (lihat D-26). | Dicatat — jangan salin teks Arab Quran.com. |

**Bukan koreksi — pengulangan pola yang sudah dicatat (tidak mengubah
dossier lain):** (a) Quran.com menambah tatweel pada teks Utsmani — sudah
dicatat dossier 2:36–40, terulang di sini (D-26); (b) distribusi tatweel
tidak merata antar-rentang (5× di sini) — sudah dicatat, deret kini
0/4/1/1/1/0/0/5; (c) resource 33 adalah redaksi ketiga, bukan 2019 —
sudah dicatat, bukti baru: pola sistematis pada 2:61–65 kecuali 2:63 yang
paling dekat (D-36, D-45); (d) *q-w-l* dan *k-w-n* TERVALIDASI, *a-l-h*
dan *ʾ-kh-r* DRAF warisan — sudah diputuskan dossier-dossier sebelumnya,
dipakai di sini tanpa perubahan.

### §9.3 — Ringkasan angka akhir (terverifikasi giliran ini)

- Token: QAC 123 = Quran.com API v4 123 = Tanzil 123 (59+24+15+13+12),
  selisih 0; Bayna.co belum terverifikasi (D-33).
- Token berkonten 73; token fungsi tanpa akar 47; nama diri 3 (*Mūsā*,
  *an-naṣārā*, *aṣ-ṣābi'īn*).
- Akar berbeda 61; lema berbeda 61; **59 TERVALIDASI, 2 DRAF** (a-l-h,
  ʾ-kh-r — keduanya warisan). Tidak ada akar DRAF baru; tidak ada akar
  DRAF karena 429. Catatan cakupan verifikasi: D-47.
- Encoding Tanzil (programatis dari berkas asli): tatweel 5, dagger alif
  17, alif waslah 25, maddah U+0653 3, mīm kecil iqlab U+06E2 ×3, nol kecil
  10, ṣilah wāw kecil U+06E5 ×1, ṣilah yā' kecil U+06E6 ×0, alif maqṣūrah 7,
  hamzah atas U+0654 ×4, yā' kecil U+06E7 ×1, rub' ۞ ×0, waqf ۖ ×2 + ۗ ×3
  + ۚ ×1 = 6. Bimas: dagger alif 22, alif waslah 0, maddah U+06E4 ×2 +
  U+0653 ×1, nol kecil 0, tatweel 3, waqf ۗ ×6 + ۚ ×1, 'ain kecil U+08D6 ×1
  (akhir 2:61).
- Waqf (posisi BERBEDA Tanzil vs Bimas pada 2:62, 2:63, 2:64; sepakat pada
  2:61 dan 2:65): 2:61 ×5, 2:62 ×0 (Bimas +1), 2:63 ×0 (Bimas +1),
  2:64 ×1 (Bimas 0), 2:65 ×0.
- Mushaf: 2:61 hlm. 9; 2:62–65 hlm. 10 (DRAF). Rukuk 8 = 2:60–2:61
  (terkonfirmasi tiga saksi); rukuk 9 bermula 2:62 (= 2:62–2:71, dua saksi);
  rub' ke-4 hizb 1 berlanjut (dibuka 2:60); rub' berikutnya di 2:75.
- *Mūsā* 1× (hanya 2:61), lafaz *Allāh* 4× (2:61 ×2, 2:62 ×1, 2:64 ×1).
- 2:61 (59 token) ayat terpanjang sejauh ini di Juz 1 yang sudah
  didossierkan (melampaui 2:60, 28 token).
- Tafsir: Hamka lengkap; Kemenag tahlili lengkap, Kemenag ringkas hanya
  2:61 dan 2:64; Al-Mishbah teks langsung KOSONG/DRAF untuk 2:61, 2:63,
  2:64, 2:65 dan hanya poin sekunder berlabel untuk 2:62.
- DRAF gabungan: **D-01 s.d. D-47** (§7). Qiraat selain Ḥafṣ seluruhnya
  DRAF, tanpa tabel varian (§6).

### §9.4 — Log verifikasi sesi ini (2026-11-30, UTC)

- Tanzil v1.1: unduh ulang via curl dari tanzil.net (txt-2, marks/rub/sajdah
  true); SHA-256
  `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` —
  identik dengan dossier 2:26–30 s.d. 2:56–60; 6.266 baris. Hitungan
  encoding dan token programatis dari berkas asli. Kolom Arab Tanzil §3
  disisipkan programatik dari berkas dan dicek ulang programatik setelah
  penulisan (teks worker: 10/10 baris Arab cocok byte-per-byte;
  transliterasi 5/5 cocok; terjemahan Indonesia 5/5 cocok isi — tanda
  kutip dinormalkan ke tanda kutip lurus mengikuti konvensi dossier
  2:56–60; terjemahan Inggris Saheeh 5/5 cocok dengan AlQuranCloud
  `en.sahih`). Koordinator memeriksa ulang kolom Arab Tanzil §3 dossier
  ini terhadap berkas Tanzil asli sesudah penulisan (lihat catatan akhir
  berkas).
- Bimas: `bimasislam.kemenag.go.id/al-quran/al-baqarah`, diunduh ulang via
  curl 2026-11-30 (200 OK, 1.081.605 byte, sama persis dengan salinan
  dossier 2:31–35 s.d. 2:56–60); Arab, Latin, terjemahan, dan catatan kaki
  no. 29–30 diekstrak langsung dari laman (termasuk JSON muatan laman).
  Atribusi Edisi 2019 tetap DRAF. Medan `arab` JSON ≠ HTML yang dirender
  (D-44).
- QAC word-by-word: `corpus.quran.com/wordbyword.jsp?chapter=2&verse=61`
  s.d. `verse=65` — kelimanya terbuka tanpa 429 (halaman 2:62 memuat
  2:62+2:63; halaman 2:64 memuat 2:64+2:65). Bentuk kata, wazan, dan label
  sintaksis 123 token terverifikasi.
- QAC morfologi per kata: `wordmorphology.jsp?location=(…)` — 7 lokus
  dibuka langsung tanpa 429 (D-39); `morphology.jsp` mengembalikan halaman
  muka (D-39); `qurandictionary.jsp?q=qwl#(2:61:2)` membuka halaman kamus
  akar q-w-l dengan jangkar ke (2:61:2). Cakupan verifikasi: lihat D-47.
- Quran.com API v4: `by_key/2:61` s.d. `by_key/2:65` (`words=true`,
  `translations=20,33`, `fields=text_uthmani`) — semua 200; terjemahan
  Saheeh (20) dan resource 33; hitungan token 123 (selisih 0 dengan QAC
  dan Tanzil); halaman mushaf; `ruku_number` 8 (2:60–61) → 9 (2:62–);
  tatweel Quran.com vs Tanzil tercatat (D-26). `by_page/9` dan `by_page/10`
  — hlm. 9 = 2:58–2:61; hlm. 10 = 2:62–2:69. Paralel lintas-surah
  `by_key/5:69`, `by_key/2:93`, `by_key/7:171`, `by_key/7:166` disilang-cek
  (D-21).
- AlQuranCloud: `v1/surah/2` (teks, `page`, `ruku`, `hizbQuarter`) — 200;
  halaman 2:61 hlm. 9, 2:62–65 hlm. 10; ruku 8 (2:60–61) → 9 (2:62–71) →
  10 (2:72–); rub' 4 hizb 1 s.d. 2:74, rub' 5 mulai 2:75. `v1/surah/2/
  id.indonesian` — 200; saksi pra-2019 untuk 2:61–65 dikumpulkan (D-29).
  `v1/surah/2/en.sahih` — 200; Saheeh Inggris identik dengan resource 20
  kecuali "Allāh" vs "Allah" dan "[before Prophet Muḥammad (ﷺ)]" vs
  "[before Prophet Muhammad]".
- Bayna.co: `bayna.co/2/61` → **404** — pola URL salah; pola yang benar
  tidak diketahui (D-33).
- tartil.id: `/quran/surah/2` → **404**; muslimkita.id: `/quran/2` →
  **308** (pengalihan, tidak diikuti) (D-30/D-41).
- Bimas — bacaan langsung 2:28–2:29 (untuk koreksi lintas-dossier):
  2:28 dan 2:29 **identik kata-per-kata** dengan §3 dossier 2:26–30;
  catatan kaki no. 12 pada 2:29 ditemukan tetapi tidak tercatat di dossier
  itu (D-40 butir 1–2).
- Berkas-berkas dossier sebelumnya (2:26–30, 2:31–35, 2:51–55, 2:56–60):
  pencarian teks — dossier 2:26–30: 0 kemunculan "resource 33"; dossier
  2:31–35: resource 33 sudah berlabel "varian B" (bukan saksi 2019);
  dossier 2:26–30: 0 kemunculan catatan kaki no. 12 (D-40 butir 2–4).
- Tafsir (Hamka, Quraish Shihab, Kemenag), kitab tafsir fisik, cetakan
  LPMQ 2019, kitab qirā'āt primer, dan kitab i'rāb: **belum diperiksa
  ke kitab fisik/cetakan pada giliran ini** — lihat D-07, D-08, D-10,
  D-15, D-24. Tafsir yang dibaca pada giliran ini berasal dari reproduksi
  daring (Tanwir.id, blog Mutiara Zuhud, aplikita.com, tafsiralquran.id,
  surahquran.com, fliphtml5, Majalah Bilal, archive.org) — nomor halaman
  cetak tetap DRAF.

---

*Akhir dossier QS 2:61–65. Dokumen ini adalah dossier DRAF internal lab;
seluruh butir DRAF di atas harus diselesaikan atau diputuskan sebelum prototipe
menyatakan rentang ini TERVALIDASI.*
