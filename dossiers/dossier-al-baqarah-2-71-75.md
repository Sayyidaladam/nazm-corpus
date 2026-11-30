# Dossier — QS 2:71–75 (Surah Al-Baqarah)

Prototipe Korpus Al-Baqarah, Lab Korpus Al-Qur'an berbahasa Indonesia.
Disusun 2026-11-30 oleh koordinator dari empat berkas kerja tim (teks &
terjemahan, anotasi kata, perbandingan tafsir, validasi).
Standar: `workspace/goals/qur-an-corpus-lab/standar-korpus.md`.
Status dokumen ini: **DOSSIER DRAF** — seluruh butir DRAF (§7) menunggu
validasi manusia sebelum tampil sebagai rujukan. Draf AI tidak pernah tampil
sebagai data final.



## Ringkasan eksekutif

- **Perikop:** penutup kisah sapi betina (2:71 — sapi disembelih setelah
  tiga kali pertanyaan, "hampir saja mereka tidak melaksanakannya");
  pembunuhan seorang manusia dan saling tuduh, lalu mayat dihidupkan
  dengan bagian sapi sebagai tanda (2:72–73); kerasnya hati Bani Israil
  sesudah itu, lebih keras dari batu (2:74); teguran agar tidak terlalu
  berharap: segolongan Ahli Kitab mendengar firman Allah lalu mengubahnya
  setelah memahaminya (2:75).
- **Token: 101** (2:71 = 24; 2:72 = 10; 2:73 = 11; 2:74 = 37; 2:75 = 19).
  QAC = Quran.com API v4 = Tanzil, selisih 0. **2:74 (37 token) adalah
  ayat terpanjang rentang ini**; 2:61 (59 token) tetap terpanjang Juz 1.
- **Akar: 48 akar berbeda, 50 lema; 47 TERVALIDASI, 1 DRAF warisan**
  (a-l-h *Allāh*, 5 kemunculan — terbanyak dalam satu rentang 5 ayat
  sejauh ini). Tidak ada akar DRAF baru pada rentang ini; tidak ada akar
  DRAF karena 429 (semua 61 halaman `wordmorphology.jsp` terbuka HTTP 200).
- **Teks Arab terverifikasi programatik dari berkas Tanzil v1.1 asli**
  (SHA-256 identik dengan dossier 2:26–30 s.d. 2:66–70; kolom Arab Tanzil
  5/5 cocok byte-per-byte — dicek ulang koordinator, §9.4). Tatweel 1×
  (hanya 2:71 *al-ān*) — deret antar-rentang (sejak 2:26–30)
  0/4/1/1/1/0/0/5/0/**1**. Quran.com `text_uthmani` tidak identik dengan
  Tanzil (+5 tatweel) — jangan salin.
- **Mushaf Madinah: kelima ayat hlm. 11** (DRAF sampai cek cetak).
  **Rukuk 9 = 2:62–2:71** (10 ayat) terkonfirmasi tiga saksi independen;
  **rukuk 10 bermula di 2:72. Rub' 1 hizb 2 dibuka di 2:75**
  (۞ di awal ayat) terkonfirmasi tiga saksi; rub' 4 hizb 1 = 2:60–2:74.
- **Waqf Tanzil vs Bimas BERBEDA pada 4 dari 5 ayat** (hanya 2:75 yang
  sepakat). **Kesalahan transliterasi Bimas 2:72 TERKONFIRMASI** dari
  laman Bimas langsung: Arab قَتَلْتُمْ tapi Latin "Wa iż qultum".
- **Tafsir: Hamka lengkap; Kemenag (tahlili) lengkap, Kemenag (ringkas)
  lengkap; Quraish Shihab (Al-Mishbah) teks langsung lengkap untuk 2:71,
  2:74, 2:75 dan SEBAGIAN untuk 2:72–73** (salinan PDF melompat dari
  2:71 langsung ke 2:74, diduga halaman hilang/rusak; hanya poin sekunder
  berlabel dari tesis UINSA + ekor 2:73). Perbandingan pada 2:72–73
  timpang dan harus dinyatakan demikian di prototipe.
- **Tiga redaksi Indonesia terbukti beredar:** 2019 (Bimas, baca
  langsung), pra-2019 (AlQuranCloud `id.indonesian`), dan varian B
  (Quran.com resource 33 — redaksi ketiga, BUKAN 2019).
- **DRAF gabungan: D-01 s.d. D-48** (§7). Qiraat selain Ḥafṣ seluruhnya
  DRAF, tanpa tabel varian (§6). Kumulatif token Juz 1 s.d. 2:75 =
  **1.186 token** (998 + 87 + 101; angka 87 untuk 2:66–70 diperiksa ke
  tiga berkas 2:66–70, bukan diterima mentah).

## §1 — Metadata

| Butir | Isi | Status |
|---|---|---|
| Surah | ke-2, Al-Baqarah (البقرة, "Sapi Betina") | Terverifikasi |
| Klasifikasi | Madaniyah | Terverifikasi |
| Jumlah ayat | 286 | Terverifikasi |
| Juz | Juz 1 (QS 2:71–75; Juz 1 = QS 1:1 s.d. QS 2:141) | Terverifikasi |
| Halaman Mushaf Madinah | Kelima ayat hlm. 11 | **DRAF** — Quran.com API `by_page/11` = 2:70–2:76 dan `by_key` (`page_number` 11 untuk 2:71–75); AlQuranCloud sepakat (`page` 11 untuk 2:71–75). Belum diverifikasi ke Mushaf Madinah cetak (T-04) |
| Penomoran | Mushaf Madinah, riwayat Ḥafṣ 'an 'Āṣim; basmalah pembuka surah BUKAN ayat bernomor | Terverifikasi (Tanzil txt-2) |
| Rub' / hizb | Rub' 4 hizb 1 (dibuka 2:60) berlanjut 2:71–2:74; **rub' 1 hizb 2 dibuka di 2:75** (tanda rub' ۞ U+06DE di awal ayat pada Tanzil dan Bimas) | Terverifikasi tiga saksi (berkas Tanzil + Quran.com `hizb_number` + AlQuranCloud `hizbQuarter`); status penanda pada cetakan tetap DRAF (T-06) |
| Batas rukuk | Rukuk 9 = 2:62–2:71 (10 ayat); rukuk 10 bermula di 2:72 | **Terkonfirmasi tiga saksi independen** (Bimas 'ain kecil U+08D6 menutup 2:71; Quran.com API `ruku_number` 9 untuk 2:71, 10 untuk 2:72–75; AlQuranCloud `ruku` 9 untuk 2:71, 10 untuk 2:72–75). Hipotesis D-35 dossier 2:46–50 ('ain kecil = akhir rukuk) terkonfirmasi untuk instans 2:71; hipotesis umum tetap DRAF sampai cek cetak (T-05) |
| Struktur perikop | 2:71 menutup kisah sapi betina 2:67–71 (tiga kali pertanyaan, tiga kali jawaban *qāla innahū yaqūlu*, lalu penyembelihan); 2:72–73 satu rangkaian pembunuhan → saling tuduh → mayat dihidupkan; 2:74 komentar atas kerasnya hati sesudah tanda itu; 2:75 beralih alamat bicara kepada kaum muslimin (*afatatmaʿūn* — "apakah kamu mengharapkan…") dan membuka rub' baru. Batas giliran dossier (2:66–70 \| 2:71–75) adalah batas kerja, bukan batas perikop — jangan potong tampilan di antara 2:70 dan 2:71 | Terverifikasi (teks) |

## §2 — Standar edisi yang dipakai (eksplisit)

- **Teks Arab Utsmani:** Tanzil Project, *Tanzil Quran Text (Uthmani,
  Version 1.1)*, CC BY 3.0. Berkas
  `hidden_files/tanzil/quran-uthmani-txt2.txt` — SHA-256
  `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`,
  **identik** dengan SHA-256 yang dicatat dossier 2:26–30 s.d. 2:61–65;
  6.266 baris. Ayat 2:71–75 dibaca dari berkas (baris `2|71` s.d.
  `2|75`). Kolom Arab Tanzil §3 disisipkan secara programatik dari
  berkas (bukan diketik ulang) dan dicek ulang programatik setelah
  penulisan: kelima ayat **identik byte-per-byte** dengan teks yang
  diberikan dalam penugasan (lihat §8).
- **Transliterasi & terjemahan Indonesia:** Bimas Islam, Ditjen Bimbingan
  Masyarakat Islam, Kemenag RI — *Al-Qur'an dan Terjemahannya: Edisi
  Penyempurnaan 2019* (LPMQ). Transliterasi mengikuti standar SKB 1987.
  Tanda (a)/(un)/(u)/(n) adalah penanda waqaf Kemenag. **Pembacaan langsung
  laman Bimas** (`bimasislam.kemenag.go.id/al-quran/al-baqarah`, diunduh
  via curl 2026-11-30, 200 OK, 1.081.605 byte; ukuran sama persis dengan
  salinan yang dipakai dossier 2:31–35 s.d. 2:61–65) — kolom Arab Bimas,
  transliterasi, dan terjemahan Indonesia §3 adalah **hasil baca langsung
  Bimas**, bukan rekonstruksi dari sumber turunan; kolom Arab Bimas dan
  Latin dicocokkan ganda lewat ekstraksi teks laman DAN objek JSON
  terstruktur yang tertanam di laman (keduanya cocok; tiap transliterasi
  muncul 2× di laman — blok HTML render + payload RSC, kecuali
  "Wa iż qultum" 2:72 yang muncul 6× karena frasa itu juga ada pada
  ayat-ayat lain). **Label "Edisi Penyempurnaan 2019" tetap tidak tampak
  eksplisit pada laman yang dibaca** (0 kemunculan string "2019", 0
  "Penyempurnaan", 0 "LPMQ") — atribusi edisi 2019 tetap DRAF (T-01,
  pemetaan D-05) sampai dicocokkan ke PDF/cetakan resmi LPMQ 2019.
- **Terjemahan Inggris:** Saheeh International (ejaan "Saheeh"
  terverifikasi dari AlQuranCloud edisi `en.sahih`, kolom `name` dan
  `englishName`; tahun edisi masih DRAF). Kolom Inggris §3 memakai
  bentuk AlQuranCloud `en.sahih` sebagai dasar; varian penyajian
  Quran.com resource 20 dicatat di §3.7 (T-12).
- **Terjemahan Indonesia pra-2019:** AlQuranCloud edisi `id.indonesian`
  (diambil langsung 2026-11-30, per ayat) — dipakai sebagai saksi redaksi
  lama, bukan sebagai 2019 (§3.7).
- **Varian B (redaksi ketiga):** Quran.com API resource 33 ("Indonesian
  Islamic Affairs Ministry", `author_name` "Unknown") — redaksi ketiga,
  BUKAN 2019 dan bukan redaksi lama; jangan sebut "2019" (T-11).
- **Morfologi (untuk tim lain):** Quranic Arabic Corpus Leeds (QAC),
  halaman word-by-word
  (`corpus.quran.com/wordbyword.jsp?chapter=2&verse=71` s.d. `verse=75` —
  kelimanya terbuka tanpa 429 pada 2026-11-30). Halaman wordbyword
  melayani ayat berpasangan (2:71+2:72 dalam satu halaman, 2:74+2:75
  dalam satu halaman); hitungan token tetap terverifikasi dari penanda
  lokasi per ayat — (2:71:24), (2:72:10), (2:73:11), (2:74:37),
  (2:75:19) — dan disilang-cek dengan Quran.com API v4
  (`by_key/2:71…75?words=true`). **Bayna.co belum terverifikasi** pada
  rentang ini (pola dari dossier sebelumnya, D-33). Hitungan token QAC
  dipakai di §6; penetapan akar/lema diserahkan ke tim morfologi.
- **Qiraat:** bacaan acuan Ḥafṣ 'an 'Āṣim; seluruh lapisan qiraat selain
  Ḥafṣ berstatus DRAF; tidak ada tabel varian pada tahap ini (T-15,
  pemetaan D-10).
- **Asbabun nuzul / urutan turun:** tidak ada klaim dalam berkas ini.
  Kisah sapi dan pembunuhan di 2:71–73 adalah qiṣaṣ (kisah), bukan sebab
  turunnya ayat.

### Catatan encoding (dihitung programatik dari berkas Tanzil)

Dihitung dengan skrip Python langsung dari berkas Tanzil
(baris `2|71` s.d. `2|75`); angka di bawah adalah hitungan codepoint,
bukan perkiraan.

| Tanda | 2:71 | 2:72 | 2:73 | 2:74 | 2:75 | Total |
|---|---|---|---|---|---|---|
| Tatweel U+0640 | 1 | 0 | 0 | 0 | 0 | **1** |
| Dagger alif U+0670 | 1 | 2 | 3 | 3 | 1 | **10** |
| Alif waslah U+0671 | 4 | 2 | 3 | 6 | 1 | **16** |
| Maddah U+0653 | 0 | 0 | 0 | 1 | 0 | **1** |
| Maddah kecil U+06E4 | 0 | 0 | 0 | 0 | 0 | 0 |
| Mīm kecil iqlab U+06E2 | 0 | 0 | 0 | 1 | 1 | **2** |
| Mīm kecil U+06ED | 0 | 0 | 0 | 0 | 0 | 0 |
| Nol kecil U+06DF | 2 | 0 | 0 | 0 | 1 | **3** |
| Ṣilah yā' kecil U+06E6 | 0 | 0 | 1 | 0 | 0 | **1** |
| Ṣilah wāw kecil U+06E5 | 1 | 0 | 0 | 0 | 1 | **2** |
| Hamzah atas U+0654 | 1 | 1 | 0 | 0 | 0 | **2** |
| Hamzah bawah U+0655 | 0 | 0 | 0 | 0 | 0 | 0 |
| Alif maqṣūrah U+0649 | 1 | 0 | 2 | 1 | 0 | **4** |
| Yā' kecil U+06E7 | 0 | 0 | 0 | 0 | 0 | 0 |
| Waqf ۖ U+06D6 | 0 | 1 | 0 | 0 | 0 | **1** |
| Waqf ۗ U+06D7 | 0 | 0 | 0 | 1 | 0 | **1** |
| Waqf ۚ U+06DA | 2 | 0 | 1 | 3 | 0 | **6** |
| Rub' ۞ U+06DE | 0 | 0 | 0 | 0 | 1 | **1** |
| Sajdah | 0 | 0 | 0 | 0 | 0 | 0 |

- **Tatweel 1×** — deret antar-rentang menjadi 0/4/1/1/1/0/0/5/0/**1** [dikoreksi koordinator: entri 2:66–70 (0) hilang pada berkas kerja; lihat §9.1].
  Satu-satunya lokus: 2:71 *al-ān* (ٱلْـَٰٔنَ) — tatweel berdiri
  sebelum hamzah (ـٔ), konsisten dengan pola rentang sebelumnya (kelima
  tatweel 2:61–65 juga pra-hamzah). 2:72–2:75 tanpa tatweel.
- **Dagger alif 10** — lokus: 2:71 *al-ān* (ٱلْـَٰٔنَ); 2:72
  *faddāra'tum* (فَٱدَّٰرَْٰٔتُمْ — dua dagger alif: satu sesudah
  dāl, satu sesudah rā' yang memikul hamzah atas); 2:73 *kadhalika*
  (كَذَٰلِكَ), *al-mawtā* (ٱلْمَوْتَىٰ), *āyātihī* (ءَايَٰتِهِۦ);
  2:74 *dhālika* (ذَٰلِكَ), *al-anhār* (ٱلْأَنْهَٰرُ), *bi-ghāfil*
  (بِغَٰفِلٍ); 2:75 *kalām* (كَلَٰمَ). Lokus kata-per-kata terverifikasi
  programatik.
- **Maddah U+0653 1×:** 2:74 *al-mā'* (ٱلْمَآءُ). Maddah kecil
  U+06E4 0× — tidak ada pada rentang ini.
- **Mīm kecil iqlab U+06E2 2×:** 2:74 *min* (مِّنۢ — tanwin sebelum
  bā' pada *min baʿdi*) dan 2:75 *min* (مِّنْهُمْ — nūn sukūn sebelum
  mīm? tidak: *min* + *baʿdi* pada 2:75 *min baʿdi mā ʿaqalūh* —
  tanwin/nūn sebelum bā'). U+06ED 0×.
- **Nol kecil U+06DF 3×:** 2:71 *qālū* (قَالُوا۟), *kādū*
  (كَادُوا۟); 2:75 *yu'minū* (يُؤْمِنُوا۟) — semuanya alif zaidah
  sesudah wāw jamak (alif fāriqah). 2:72–2:74 0×.
- **Ṣilah yā' kecil U+06E6 1×:** 2:73 *āyātihī* (ءَايَٰتِهِۦ).
  **Ṣilah wāw kecil U+06E5 2×:** 2:71 *innahū* (إِنَّهُۥ),
  2:75 *yuḥarrifūnahū* (يُحَرِّفُونَهُۥ).
- **Hamzah atas U+0654 2×:** 2:71 *al-ān* (ٱلْـَٰٔنَ), 2:72
  *faddāra'tum* (فَٱدَّٰرَْٰٔتُمْ). Hamzah bawah U+0655 0×.
- **Alif maqṣūrah U+0649 4×:** 2:71 *tasqī* (تَسْقِى); 2:73 *yuḥyī*
  (يُحْىِ), *al-mawtā* (ٱلْمَوْتَىٰ); 2:74 *fa-hiya* (فَهِىَ — kata
  ganti *hiya* memakai ى pada ortografi Utsmani). 2:72 dan 2:75 0×.
- **Yā' kecil U+06E7 0×** — tidak ada pada rentang ini.
- **Waqf Tanzil total 8** (ۖ ×1, ۗ ×1, ۚ ×6) — 2:74 sendiri
  menyumbang 4; 2:75 tanpa waqf, hanya ۞.
- **Quran.com `text_uthmani` vs Tanzil (T-07):** tidak identik pada 4
  dari 5 ayat (hanya 2:72 identik) — Quran.com menambah 5 tatweel:
  2:71 +1 (*al-ān* mendapat tatweel kedua: ٱلْـَٔـٰنَ), 2:73 +1
  (*āyātihī*: ءَايَـٰتِهِۦ), 2:74 +2 (*al-anhār*: ٱلْأَنْهَـٰرُ,
  *bi-ghāfil*: بِغَـٰفِلٍ), 2:75 +1 (*kalām*: كَلَـٰمَ). Panjang
  string: Tanzil 207/95/119/317/166 vs Quran.com 208/95/120/319/167.
  Jangan salin tatweel Quran.com ke kolom Arab; kolom Arab otoritatif
  tetap Tanzil.

## §3 — Teks per ayat

Kolom Arab (Tanzil) adalah teks otoritatif berkas ini. Kolom Arab (Bimas)
ditampilkan berdampingan sebagai saksi ortografi kedua — **bukan teks
Utsmani Tanzil, tidak boleh disalin ke kolom Arab** (T-02, pemetaan D-02).
Transliterasi adalah bacaan langsung Bimas (SKB 1987, tetap DRAF sampai
cetakan — T-03, pemetaan D-04). Terjemahan Indonesia adalah bacaan langsung
Bimas (atribusi 2019 DRAF — T-01). Sisipan dalam kurung pada terjemahan 2019
adalah **tafsir/penjelas, bukan terjemahan harfiah**; tidak ada catatan kaki
Bimas pada rentang ini (T-09).

### §3.1 — QS 2:71

- **Arab (Tanzil Utsmani v1.1):** قَالَ إِنَّهُۥ يَقُولُ إِنَّهَا بَقَرَةٌ لَّا ذَلُولٌ تُثِيرُ ٱلْأَرْضَ وَلَا تَسْقِى ٱلْحَرْثَ مُسَلَّمَةٌ لَّا شِيَةَ فِيهَا ۚ قَالُوا۟ ٱلْـَٰٔنَ جِئْتَ بِٱلْحَقِّ ۚ فَذَبَحُوهَا وَمَا كَادُوا۟ يَفْعَلُونَ
- **Arab (Bimas, baca langsung):** قَالَ اِنَّهٗ يَقُوْلُ اِنَّهَا بَقَرَةٌ لَّا ذَلُوْلٌ تُثِيْرُ الْاَرْضَ وَلَا تَسْقِى الْحَرْثَۚ مُسَلَّمَةٌ لَّاشِيَةَ فِيْهَا ۗ قَالُوا الْـٰٔنَ جِئْتَ بِالْحَقِّ فَذَبَحُوْهَا وَمَا كَادُوْا يَفْعَلُوْنَ ࣖ
- **Transliterasi (Bimas, SKB 1987):** Qāla innahū yaqūlu innahā baqaratul lā żalūlun tuṡīrul-arḍa wa lā tasqil-ḥarṡ(a), musallamatul lā syiyata fīhā, qālul-'āna ji'ta bil-ḥaqqi fażabaḥūhā wa mā kādū yaf‘alūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Dia (Musa) menjawab, "Dia (Allah) berfirman bahwa (sapi) itu adalah sapi yang belum pernah dipakai untuk membajak tanah dan tidak (pula) untuk mengairi tanaman, sehat, dan tanpa belang." Mereka berkata, "Sekarang barulah engkau menerangkan (hal) yang sebenarnya." Lalu, mereka menyembelihnya, dan hampir saja mereka tidak melaksanakan (perintah) itu.
- **Terjemahan Inggris (Saheeh International):** He said, "He says, 'It is a cow neither trained to plow the earth nor to irrigate the field, one free from fault with no spot upon her.'" They said, "Now you have come with the truth." So they slaughtered her, but they could hardly do it.
- **Waqf (Tanzil):** ۚ ×2 (sesudah *fīhā*, sesudah *bi-al-ḥaqq*).
  Bimas: ۚ ×1 (sesudah *al-ḥarth* — posisi yang tidak ada waqfnya di
  Tanzil) + ۗ ×1 (sesudah *fīhā* — Tanzil ۚ di posisi itu) + **'ain
  kecil U+08D6 penutup ayat** (T-05, T-08). Bimas tidak memberi waqf
  sesudah *bi-al-ḥaqq* (Tanzil ۚ).
- **Catatan:** ayat penutup kisah sapi (2:67–71). Sisipan kurung 2019:
  "(Musa)" (identifikasi pembicara), "(Allah)", "(sapi)", "(pula)",
  "(hal)", "(perintah)". *Musallamah* diterjemahkan 2019 "sehat"
  (redaksi lama "tidak bercacat", Saheeh "one free from fault") —
  pemetaan leksikal diserahkan ke tim morfologi/tafsir (T-17).
  *Lā shiyata fīhā*: 2019 "tanpa belang" vs varian B "tidak belang"
  vs lama "tidak ada belangnya" (§3.7). Elisi antar-kata pada
  transliterasi Bimas: "baqaratul lā", "qālul-'āna" (T-03). Arab
  Bimas menulis *lā shiyata* menyatu tanpa spasi ("لَّاشِيَةَ") —
  ortografi Bimas, bukan Utsmani (T-02).

### §3.2 — QS 2:72

- **Arab (Tanzil Utsmani v1.1):** وَإِذْ قَتَلْتُمْ نَفْسًا فَٱدَّٰرَْٰٔتُمْ فِيهَا ۖ وَٱللَّهُ مُخْرِجٌ مَّا كُنتُمْ تَكْتُمُونَ
- **Arab (Bimas, baca langsung):** وَاِذْ قَتَلْتُمْ نَفْسًا فَادّٰرَءْتُمْ فِيْهَا ۗ وَاللّٰهُ مُخْرِجٌ مَّا كُنْتُمْ تَكْتُمُوْنَ ۚ
- **Transliterasi (Bimas, SKB 1987):** Wa iż qultum nafsan faddāra'tum fīhā, wallāhu mukhrijum mā kuntum taktumūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** (Ingatlah) ketika kamu membunuh seseorang lalu kamu saling tuduh tentang itu. Akan tetapi, Allah menyingkapkan apa yang selalu kamu sembunyikan.
- **Terjemahan Inggris (Saheeh International):** And [recall] when you slew a man and disputed over it, but Allah was to bring out that which you were concealing.
- **Waqf (Tanzil):** ۖ ×1 (sesudah *fīhā*). Bimas: ۗ ×1 (sesudah
  *fīhā* — tanda berbeda) + ۚ ×1 di akhir ayat (Tanzil tanpa waqf di
  akhir ayat) (T-08).
- **Catatan:** tidak ada sisipan kurung pada terjemahan 2019 ayat ini
  kecuali "(Ingatlah)" pembuka. **Transliterasi Bimas menulis "qultum"
  padahal Arabnya قَتَلْتُمْ (*qataltum*)** — kesalahan pada laman Bimas
  sendiri, terkonfirmasi dari HTML mentah (bukan artefak ekstraksi);
  transliterasi yang benar menurut Arab Bimas adalah "qataltum"
  (T-03). *Faddāra'tum* (dari *iddāra'tum*, bentuk VIII *d-r-ʾ*)
  diterjemahkan 2019 "saling tuduh" (Saheeh "disputed", varian B
  "tuduh-menuduh", lama "saling tuduh menuduh").

### §3.3 — QS 2:73

- **Arab (Tanzil Utsmani v1.1):** فَقُلْنَا ٱضْرِبُوهُ بِبَعْضِهَا ۚ كَذَٰلِكَ يُحْىِ ٱللَّهُ ٱلْمَوْتَىٰ وَيُرِيكُمْ ءَايَٰتِهِۦ لَعَلَّكُمْ تَعْقِلُونَ
- **Arab (Bimas, baca langsung):** فَقُلْنَا اضْرِبُوْهُ بِبَعْضِهَاۗ كَذٰلِكَ يُحْيِ اللّٰهُ الْمَوْتٰى وَيُرِيْكُمْ اٰيٰتِهٖ لَعَلَّكُمْ تَعْقِلُوْنَ
- **Transliterasi (Bimas, SKB 1987):** Faqulnaḍribūhu biba‘ḍihā, każālika yuḥyillāhul-mautā wa yurīkum āyātihī la‘allakum ta‘qilūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Lalu, Kami berfirman, "Pukullah (mayat) itu dengan bagian dari (sapi) itu!" Demikianlah Allah menghidupkan (orang) yang telah mati, dan Dia memperlihatkan kepadamu tanda-tanda (kekuasaan-Nya) agar kamu mengerti.
- **Terjemahan Inggris (Saheeh International):** So, We said, "Strike the slain man with part of it." Thus does Allah bring the dead to life, and He shows you His signs that you might reason.
- **Waqf (Tanzil):** ۚ ×1 (sesudah *bi-baʿḍihā*). Bimas: ۗ ×1 di
  posisi yang sama (tanda berbeda) (T-08).
- **Catatan:** sisipan kurung 2019: "(mayat)", "(sapi)", "(orang)",
  "(kekuasaan-Nya)". Perbedaan Saheeh Quran.com vs AlQuranCloud pada
  ayat ini adalah yang terbesar pada rentang ini: Quran.com "So We
  said, "Strike him [i.e., the slain man] with part of it.""
  + catatan kaki ¹, sedangkan AlQuranCloud "So, We said, "Strike the
  slain man with part of it."" (tanpa kurung siku, tanpa catatan kaki)
  — lihat §3.7 (T-12). *Kadhalika yuḥyi Allāhu al-mawtā* — frasa
  kunci yang unik di seluruh Qur'an (§3.6).

### §3.4 — QS 2:74

- **Arab (Tanzil Utsmani v1.1):** ثُمَّ قَسَتْ قُلُوبُكُم مِّنۢ بَعْدِ ذَٰلِكَ فَهِىَ كَٱلْحِجَارَةِ أَوْ أَشَدُّ قَسْوَةً ۚ وَإِنَّ مِنَ ٱلْحِجَارَةِ لَمَا يَتَفَجَّرُ مِنْهُ ٱلْأَنْهَٰرُ ۚ وَإِنَّ مِنْهَا لَمَا يَشَّقَّقُ فَيَخْرُجُ مِنْهُ ٱلْمَآءُ ۚ وَإِنَّ مِنْهَا لَمَا يَهْبِطُ مِنْ خَشْيَةِ ٱللَّهِ ۗ وَمَا ٱللَّهُ بِغَٰفِلٍ عَمَّا تَعْمَلُونَ
- **Arab (Bimas, baca langsung):** ثُمَّ قَسَتْ قُلُوْبُكُمْ مِّنْۢ بَعْدِ ذٰلِكَ فَهِيَ كَالْحِجَارَةِ اَوْ اَشَدُّ قَسْوَةً ۗ وَاِنَّ مِنَ الْحِجَارَةِ لَمَا يَتَفَجَّرُ مِنْهُ الْاَنْهٰرُ ۗ وَاِنَّ مِنْهَا لَمَا يَشَّقَّقُ فَيَخْرُجُ مِنْهُ الْمَاۤءُ ۗوَاِنَّ مِنْهَا لَمَا يَهْبِطُ مِنْ خَشْيَةِ اللّٰهِ ۗوَمَا اللّٰهُ بِغَافِلٍ عَمَّا تَعْمَلُوْنَ
- **Transliterasi (Bimas, SKB 1987):** Ṡumma qasat qulūbukum mim ba‘di żālika fahiya kal-ḥijārati au asyaddu qaswah(tan), wa inna minal-ḥijārati lamā yatafajjaru minhul-anhār(u), wa inna minhā lamā yasysyaqqaqu fayakhruju minhul-mā'(u), wa inna minhā lamā yahbiṭu min khasy-yatillāh(i), wa mallāhu bigāfilin ‘ammā ta‘malūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Setelah itu, hatimu menjadi keras sehingga ia (hatimu) seperti batu, bahkan lebih keras. Padahal, dari batu-batu itu pasti ada sungai-sungai yang (airnya) memancar. Ada pula yang terbelah, lalu keluarlah mata air darinya, dan ada lagi yang meluncur jatuh karena takut kepada Allah. Allah tidaklah lengah terhadap apa yang kamu kerjakan.
- **Terjemahan Inggris (Saheeh International):** Then your hearts became hardened after that, being like stones or even harder. For indeed, there are stones from which rivers burst forth, and there are some of them that split open and water comes out, and there are some of them that fall down for fear of Allah. And Allah is not unaware of what you do.
- **Waqf (Tanzil):** ۚ ×3 (sesudah *qaswah*, sesudah *al-anhār*,
  sesudah *al-mā'*) + ۗ ×1 (sesudah *min khashyati Allāh*) — total 4,
  terbanyak pada satu ayat dalam rentang ini. Bimas: ۗ ×4 (keempat
  posisi dinormalkan menjadi ۗ) (T-08).
- **Catatan:** ayat terpanjang rentang ini (37 token). Sisipan kurung
  2019: "(hatimu)", "(airnya)". Tiga klausa batu (*yatafajjaru*,
  *yashaqqaqu*, *yahbiṭu*) masing-masing unik di seluruh Qur'an
  (§3.6). Penutup *wa-mā Allāhu bi-ghāfilin ʿammā taʿmalūn* berulang
  di 2:85, 2:140, 2:149, 3:99 — jangan samakan konteksnya (T-14).
  Transliterasi Bimas memakai "sy" untuk ش (*syiyata* 2:71,
  *yasysyaqqaqu* di sini) dan "ṡ" untuk ث — konsisten SKB 1987.

### §3.5 — QS 2:75

- **Arab (Tanzil Utsmani v1.1):** ۞ أَفَتَطْمَعُونَ أَن يُؤْمِنُوا۟ لَكُمْ وَقَدْ كَانَ فَرِيقٌ مِّنْهُمْ يَسْمَعُونَ كَلَٰمَ ٱللَّهِ ثُمَّ يُحَرِّفُونَهُۥ مِنۢ بَعْدِ مَا عَقَلُوهُ وَهُمْ يَعْلَمُونَ
- **Arab (Bimas, baca langsung):** ۞ اَفَتَطْمَعُوْنَ اَنْ يُّؤْمِنُوْا لَكُمْ وَقَدْ كَانَ فَرِيْقٌ مِّنْهُمْ يَسْمَعُوْنَ كَلَامَ اللّٰهِ ثُمَّ يُحَرِّفُوْنَهٗ مِنْۢ بَعْدِ مَا عَقَلُوْهُ وَهُمْ يَعْلَمُوْنَ
- **Transliterasi (Bimas, SKB 1987):** Afa taṭma‘ūna ay yu'minū lakum wa qad kāna farīqum minhum yasma‘ūna kalāmallāhi ṡumma yuḥarrifūnahū mim ba‘di mā ‘aqalūhu wa hum ya‘lamūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Maka, apakah kamu (muslimin) sangat mengharapkan mereka agar percaya kepadamu, sedangkan segolongan mereka mendengar firman Allah lalu mereka mengubahnya setelah memahaminya, padahal mereka mengetahui(-nya)?
- **Terjemahan Inggris (Saheeh International):** Do you covet [the hope, O believers], that they would believe for you while a party of them used to hear the words of Allah and then distort the Torah after they had understood it while they were knowing?
- **Waqf:** tidak ada tanda waqf (Tanzil maupun Bimas) — hanya tanda
  rub' ۞ di awal ayat pada keduanya (T-06).
- **Catatan:** ayat pembuka rub' 1 hizb 2 dan pembuka perikop baru
  (alamat bicara beralih ke kaum muslimin). Sisipan kurung 2019:
  "(muslimin)", "(-nya)" pada "mengetahui(-nya)". Transliterasi Bimas
  menulis *afatatmaʿūn* sebagai dua kata ("Afa taṭma‘ūna") (T-03).
  *Yuḥarrifūnahū* — *hu* merujuk pada *kalām Allāh*; Saheeh
  AlQuranCloud menulis "distort the Torah" (identifikasi *hu* =
  Taurat sebagai terjemahan), sedangkan Quran.com menulis "distort it
  [i.e., the Torah]" (identifikasi sebagai sisipan kurung) — lihat
  §3.7 (T-12).

### §3.6 — Paralelisme lintas-surah (sudah diperiksa kata-per-kata dari berkas Tanzil)

- **2:71 vs 2:68 dan 2:69 (paralel dalam kisah sapi).** Pembuka
  *qāla innahū yaqūlu* **identik dan hanya muncul tiga kali di seluruh
  Qur'an — 2:68, 2:69, dan 2:71** (dicek dari berkas Tanzil). Ketiganya
  adalah jawaban Musa atas pertanyaan Bani Israil yang sama polanya
  (*qālū idʿu lanā rabbaka yubayyin lanā…*). 2:70 memakai pola
  pertanyaan yang sama (*qālū idʿu lanā rabbaka yubayyin lanā mā hiya
  inna al-baqara tashābaha ʿalaynā*) tetapi jawaban Musa baru datang
  di 2:71.
  Penutup 2:71 *fa-dhabaḥūhā wa-mā kādū yafʿalūn* unik (hanya di 2:71).
  Konsekuensi: tafsir 2:71 wajib dibaca sebagai penutup rangkaian
  2:67–71, bukan ayat berdiri sendiri (T-13, pemetaan D-21).
- **2:73 — frasa penghidupan orang mati.** *Kadhalika yuḥyi Allāhu
  al-mawtā* **unik di seluruh Qur'an** (hanya 2:73). Paralel tematik
  (bukan tekstual): 2:259 — kisah orang yang dimatikan Allah seratus
  tahun lalu dihidupkan (*fa-amātahu Allāhu mi'ata ʿām thumma
  baʿathah*), tanpa frasa *kadhalika yuḥyi*. *Wa-yurīkum āyātihī*
  muncul dua kali: 2:73 dan 40:81 (*wa-yurīkum āyātihī fa-ayya
  āyātillāhi tunkirūn* — kelanjutan berbeda). *Laʿallakum taʿqilūn*
  muncul 6×: 2:73, 2:242, 6:151, 24:61, 40:67, 57:17 — penutup yang
  berulang, jangan jadikan ciri khas 2:73 (T-13).
- **2:74 — tiga klausa batu/air.** Ketiganya **unik, masing-masing
  hanya di 2:74**: *yatafajjaru minhu al-anhār* (sungai memancar dari
  batu), *yashaqqaqu fa-yakhruju minhu al-mā'* (batu terbelah lalu air
  keluar), *yahbiṭu min khashyati Allāh* (batu meluncur jatuh karena
  takut kepada Allah). Paralel air-dari-batu (akar dan tema sama, kata
  kerja berbeda): 2:60 *fa-infarajat minhu ithnatā ʿashrata ʿaynā*
  (Musa memukul batu dengan tongkat, dua belas mata air memancar —
  akar f-j-r, bentuk VII) dan 7:160 *fa-inbajasat minhu ithnatā
  ʿashrata ʿaynā* (akar b-j-s, bentuk VII) — jangan samakan ketiga
  kata kerja itu (*tafajjara* vs *infajara* vs *inbajasa*). *Qasat*
  (hati menjadi keras) juga di 6:43 (*fa-qasat qulūbuhum*) dan 57:16
  (*fa-ṭāla ʿalayhim al-amad fa-qasat qulūbuhum*). *Fa-hiya
  ka-al-ḥijārah* (hati seperti batu) hanya di 2:74. Penutup *wa-mā
  Allāhu bi-ghāfilin ʿammā taʿmalūn* muncul 5×: 2:74, 2:85, 2:140,
  2:149, 3:99 (T-14).
- **2:75 — tahrif dan *kalām Allāh*.** *Yuḥarrifūnahū* **unik**
  (hanya 2:75; objek *hu* = *kalām Allāh*). Paralel tahrif dengan
  objek *al-kalimah*: *yuḥarrifūna al-kalima ʿan mawāḍiʿihī* di 4:46
  dan 5:13 (identik sampai *mawāḍiʿihī*), sedangkan 5:41 memakai
  *min baʿdi mawāḍiʿihī* (bukan *ʿan*) dan konteks berbeda (orang
  munafik yang bersegera dalam kekufuran). Perbedaan 2:75 vs
  4:46/5:13/5:41: 2:75 objeknya *kalām Allāh* yang mereka dengar
  lalu ubah *min baʿdi mā ʿaqalūh* (sesudah memahaminya) — unsur
  "sesudah memahami" tidak ada pada ketiga paralel itu; jangan
  samakan (T-13). *Kalām Allāh* muncul 3×: 2:75, 9:6 (*ḥattā
  yasmaʿa kalām Allāh* — musyrik yang meminta perlindungan agar
  mendengar firman Allah) dan 48:15 (*yurīdūna an yubaddilū kalām
  Allāh* — orang yang tertinggal ingin mengubah firman Allah);
  *yasmaʿūna kalām Allāh* hanya di 2:75.
- **2:72 — unik.** *Faddāra'tum* (*iddāra'tum*, bentuk VIII *d-r-ʾ*)
  dan *mukhrijun mā kuntum taktumūn* masing-masing hanya di 2:72;
  tidak ada paralel tekstual lain di berkas Tanzil. Tema "Allah
  menyingkap yang disembunyikan" paralel secara makna dengan 2:72
  sendiri sebagai penutup kisah pembunuhan — dicatat sebagai DRAF
  tematik, bukan paralel tekstual (T-13).

### §3.7 — Perbedaan redaksi terjemahan Indonesia antar sumber

Tiga redaksi terbukti beredar untuk rentang ini (T-11, pemetaan D-05/D-36).
**Redaksi lama (pra-2019)** — AlQuranCloud `id.indonesian`, diambil langsung
2026-11-30 (per ayat):

- 2:71: "Musa berkata: "Sesungguhnya Allah berfirman bahwa sapi betina itu adalah sapi betina yang belum pernah dipakai untuk membajak tanah dan tidak pula untuk mengairi tanaman, tidak bercacat, tidak ada belangnya". Mereka berkata: "Sekarang barulah kamu menerangkan hakikat sapi betina yang sebenarnya". Kemudian mereka menyembelihnya dan hampir saja mereka tidak melaksanakan perintah itu."
- 2:72: "Dan (ingatlah), ketika kamu membunuh seorang manusia lalu kamu saling tuduh menuduh tentang itu. Dan Allah hendak menyingkapkan apa yang selama ini kamu sembunyikan."
- 2:73: "Lalu Kami berfirman: "Pukullah mayat itu dengan sebahagian anggota sapi betina itu!" Demikianlah Allah menghidupkan kembali orang-orang yang telah mati, dam memperlihatkan padamu tanda-tanda kekuasaan-Nya agar kamu mengerti."
- 2:74: "Kemudian setelah itu hatimu menjadi keras seperti batu, bahkan lebih keras lagi. Padahal diantara batu-batu itu sungguh ada yang mengalir sungai-sungai dari padanya dan diantaranya sungguh ada yang terbelah lalu keluarlah mata air dari padanya dan diantaranya sungguh ada yang meluncur jatuh, karena takut kepada Allah. Dan Allah sekali-sekali tidak lengah dari apa yang kamu kerjakan."
- 2:75: "Apakah kamu masih mengharapkan mereka akan percaya kepadamu, padahal segolongan dari mereka mendengar firman Allah, lalu mereka mengubahnya setelah mereka memahaminya, sedang mereka mengetahui?."

**Redaksi 2019** (Bimas baca langsung, §3.1–§3.5) berbeda dari redaksi lama
pada kelima ayat, antara lain: "Musa berkata" → "Dia (Musa) menjawab";
"Sesungguhnya Allah berfirman bahwa sapi betina itu adalah sapi betina"
→ "Dia (Allah) berfirman bahwa (sapi) itu adalah sapi"; "tidak
bercacat, tidak ada belangnya" → "sehat, dan tanpa belang"; "Sekarang
barulah kamu menerangkan hakikat sapi betina yang sebenarnya" →
"Sekarang barulah engkau menerangkan (hal) yang sebenarnya"; "Kemudian
mereka menyembelihnya" → "Lalu, mereka menyembelihnya" (2:71);
"membunuh seorang manusia" → "membunuh seseorang"; "saling tuduh
menuduh" → "saling tuduh"; "Dan Allah hendak menyingkapkan apa yang
selama ini kamu sembunyikan" → "Akan tetapi, Allah menyingkapkan apa
yang selalu kamu sembunyikan" (2:72); "Lalu Kami berfirman:" →
"Lalu, Kami berfirman,"; "Pukullah mayat itu dengan sebahagian anggota
sapi betina itu!" → "Pukullah (mayat) itu dengan bagian dari (sapi)
itu!"; "Demikianlah Allah menghidupkan kembali orang-orang yang telah
mati, dam memperlihatkan padamu" → "Demikianlah Allah menghidupkan
(orang) yang telah mati, dan Dia memperlihatkan kepadamu" — perhatikan
"dam" pada redaksi lama, kemungkinan salah ketik sumber (bukan "dan"),
dicatat sebagai artefak (T-16); "sebahagian" → "bagian" (2:73);
"Kemudian setelah itu" → "Setelah itu,"; "hatimu menjadi keras seperti
batu" → "hatimu menjadi keras sehingga ia (hatimu) seperti batu";
"lebih keras lagi" → "lebih keras"; "Padahal diantara batu-batu itu
sungguh ada yang mengalir sungai-sungai dari padanya" → "Padahal, dari
batu-batu itu pasti ada sungai-sungai yang (airnya) memancar"; "dan
diantaranya sungguh ada yang terbelah" → "Ada pula yang terbelah";
"dan diantaranya sungguh ada yang meluncur jatuh, karena takut kepada
Allah" → "dan ada lagi yang meluncur jatuh karena takut kepada Allah";
"Dan Allah sekali-sekali tidak lengah dari apa yang kamu kerjakan" →
"Allah tidaklah lengah terhadap apa yang kamu kerjakan" (2:74);
"Apakah kamu masih mengharapkan mereka akan percaya kepadamu" →
"Maka, apakah kamu (muslimin) sangat mengharapkan mereka agar percaya
kepadamu"; "padahal segolongan dari mereka" → "sedangkan segolongan
mereka"; "setelah mereka memahaminya, sedang mereka mengetahui?" →
"setelah memahaminya, padahal mereka mengetahui(-nya)?" (2:75).

**Varian B — Quran.com API resource 33 (redaksi ketiga, BUKAN 2019 dan
bukan redaksi lama; jangan sebut "2019")** — berbeda dari 2019 pada
kelima ayat; pola sistematisnya (pembuka "Dan", "diantara" tanpa spasi
pada redaksi lama yang dipertahankan, "nyaris" vs "hampir saja") berlaku
sebagai alat uji: redaksi yang memakai pola itu bukan 2019:

- 2:71 — 2019: "Dia (Musa) menjawab, "Dia (Allah) berfirman bahwa (sapi) itu adalah sapi yang belum pernah dipakai untuk membajak tanah dan tidak (pula) untuk mengairi tanaman, sehat, dan tanpa belang." Mereka berkata, "Sekarang barulah engkau menerangkan (hal) yang sebenarnya." Lalu, mereka menyembelihnya, dan hampir saja mereka tidak melaksanakan (perintah) itu." vs resource 33: "Dia (Musa) menjawab, "Dia (Allah) berfirman, (sapi) itu adalah sapi betina yang belum pernah dipakai untuk membajak tanah dan tidak (pula) untuk mengairi tanaman, sehat, dan tidak belang." Mereka berkata, "Sekarang barulah engkau menerangkan (hal) yang sebenarnya." Lalu mereka menyembelihnya, dan nyaris mereka tidak melaksanakan (perintah) itu." Perbedaan: "berfirman bahwa" (2019) vs "berfirman," (res 33); "(sapi) itu adalah sapi" vs "(sapi) itu adalah sapi betina" (res 33 mempertahankan "betina" dari redaksi lama); "tanpa belang" vs "tidak belang"; "Lalu, mereka" vs "Lalu mereka"; "hampir saja mereka tidak melaksanakan" vs "nyaris mereka tidak melaksanakan".
- 2:72 — 2019: "(Ingatlah) ketika kamu membunuh seseorang lalu kamu saling tuduh tentang itu. Akan tetapi, Allah menyingkapkan apa yang selalu kamu sembunyikan." vs resource 33: "Dan (ingatlah) ketika kamu membunuh seseorang, lalu kamu tuduh-menuduh tentang itu. Tetapi Allah menyingkapkan apa yang kamu sembunyikan." Perbedaan: res 33 mempertahankan "Dan" pembuka (warisan lama); "lalu kamu saling tuduh" vs "lalu kamu tuduh-menuduh"; "Akan tetapi," vs "Tetapi"; "apa yang selalu kamu sembunyikan" vs "apa yang kamu sembunyikan" ("selalu" dihapus res 33).
- 2:73 — 2019: "Lalu, Kami berfirman, "Pukullah (mayat) itu dengan bagian dari (sapi) itu!" Demikianlah Allah menghidupkan (orang) yang telah mati, dan Dia memperlihatkan kepadamu tanda-tanda (kekuasaan-Nya) agar kamu mengerti." vs resource 33: "Lalu Kami berfirman, "Pukullah (mayat) itu dengan bagian dari (sapi) itu!" Demikianlah Allah menghidupkan (orang) yang telah mati, dan Dia memperlihatkan kepadamu tanda-tanda (kekuasaan-Nya) agar kamu mengerti." Perbedaan: **hanya "Lalu," vs "Lalu"** (koma) — redaksi 2:73 paling dekat antara 2019 dan res 33, seperti 2:63 pada rentang sebelumnya.
- 2:74 — 2019: "Setelah itu, hatimu menjadi keras sehingga ia (hatimu) seperti batu, bahkan lebih keras. Padahal, dari batu-batu itu pasti ada sungai-sungai yang (airnya) memancar. Ada pula yang terbelah, lalu keluarlah mata air darinya, dan ada lagi yang meluncur jatuh karena takut kepada Allah. Allah tidaklah lengah terhadap apa yang kamu kerjakan." vs resource 33: "Kemudian setelah itu hatimu menjadi keras, sehingga (hatimu) seperti batu, bahkan lebih keras. Padahal dari batu-batu itu pasti ada sungai-sungai yang (airnya) memancar darinya. Ada pula yang terbelah lalu keluarlah mata air darinya. Dan ada pula yang meluncur jatuh karena takut kepada Allah. Dan Allah tidaklah lengah terhadap apa yang kamu kerjakan." Perbedaan: "Setelah itu," vs "Kemudian setelah itu"; "sehingga ia (hatimu)" vs "sehingga (hatimu)"; "memancar" vs "memancar darinya"; "dan ada lagi" vs "Dan ada pula"; "Allah tidaklah" vs "Dan Allah tidaklah".
- 2:75 — 2019: "Maka, apakah kamu (muslimin) sangat mengharapkan mereka agar percaya kepadamu, sedangkan segolongan mereka mendengar firman Allah lalu mereka mengubahnya setelah memahaminya, padahal mereka mengetahui(-nya)?" vs resource 33: "Maka apakah kamu (muslimin) sangat mengharapkan mereka akan percaya kepadamu, sedangkan segolongan dari mereka mendengar firman Allah, lalu mereka mengubahnya setelah memahaminya, padahal mereka mengetahuinya? ¹" Perbedaan: "Maka," vs "Maka"; "agar percaya" vs "akan percaya"; "segolongan mereka" vs "segolongan dari mereka"; "mengetahui(-nya)?" vs "mengetahuinya?" — plus catatan kaki ¹ (id 134986) yang isinya belum terambil (T-10).

**Saheeh International — AlQuranCloud `en.sahih` vs Quran.com resource 20:**
identik kata-per-kata pada kelima ayat kecuali: Quran.com memakai "Allāh"
bermacron (2:72 ×1, 2:73 ×1, 2:74 ×2, 2:75 ×1; 2:71 tanpa "Allah")
sedangkan AlQuranCloud "Allah"; Quran.com 2:71 menulis `her.'"` tanpa
spasi sedangkan AlQuranCloud `her.' "` (spasi sebelum tanda kutip penutup
— artefak spasi AlQuranCloud); Quran.com 2:72 menambahkan catatan kaki ¹
(id 195958) sesudah "disputed" (AlQuranCloud tanpa catatan kaki); Quran.com
2:73 menulis "So We said, "Strike him [i.e., the slain man] with part of
it."" + catatan kaki ¹ (id 195959), sedangkan AlQuranCloud "So, We said,
"Strike the slain man with part of it."" (koma sesudah "So", tanpa kurung
siku, tanpa catatan kaki); Quran.com 2:75 menulis "distort it [i.e., the
Torah]" sedangkan AlQuranCloud "distort the Torah" (identifikasi *hu*
sebagai "the Torah" ditulis langsung, bukan sebagai sisipan kurung);
selebihnya identik, termasuk sisipan kurung "[recall]", "[the hope, O
believers]" (T-12).

## §4 — Anotasi kata (morfologi)

Sumber: Quranic Arabic Corpus Leeds (QAC), halaman word-by-word dan `wordmorphology.jsp` per kata (bukan `morphology.jsp` — sengketa D-40 dossier 2:56–60 diputuskan: `wordmorphology.jsp` benar), disilang-cek Quran.com API v4. Kolom Arab pada tabel-tabel §4.2–§4.6 mengikuti tampilan QAC/Quran.com dan **bukan** kolom Arab Tanzil yang otoritatif (§3); transliterasi tabel memakai gaya QAC, bukan SKB 1987 (D-04).

- **Sumber morfologi utama:** Quranic Arabic Corpus Leeds (QAC),
  `corpus.quran.com/wordbyword.jsp?chapter=2&verse=71` (memuat 2:71–2:72),
  `...?chapter=2&verse=73` (memuat 2:73 saja),
  `...?chapter=2&verse=74` (memuat 2:74–2:75) — dua ayat per halaman,
  lihat M-03. Ketiga halaman berhasil dibuka langsung dalam sesi ini;
  **tidak ada halaman QAC yang kena batas 429**.
- **Verifikasi akar per lokus:** halaman morfologi per kata QAC
  (`wordmorphology.jsp?location=(2:71:1)` dst.) dibuka langsung untuk
  **seluruh 61 token berkonten** pada rentang ini — semuanya mengembalikan
  HTTP 200, tanpa satu pun 429 atau gagal. Kalimat akar ("The … triliteral
  root is …") berhasil diekstrak dan dicocokkan untuk ke-61 lokus,
  termasuk kelima lokus *Allāh* (2:72:6, 2:73:6, 2:74:32, 2:74:34,
  2:75:11; ʾ-l-h, DRAF warisan). Tautan kamus pada halaman word-by-word
  (`qurandictionary.jsp?q=…`) juga dicocokkan sebagai saksi kedua untuk
  seluruh 61 lokus (kode akar QAC pada tautan sama dengan kalimat akar
  halaman morfologi). **Tidak ada akar yang diklaim TERVALIDASI tanpa
  bukti lokus pada sesi ini.**
- **Silang-cek segmentasi:** Quran.com API v4
  (`/verses/by_key/2:71…75?words=true`) — kelima ayat cocok dengan QAC
  (lihat §2); transliterasi API cocok kata-per-kata dengan transliterasi
  QAC untuk seluruh 101 token. **Bayna.co: tidak terverifikasi dalam sesi
  ini** — `bayna.co/2/71` mengembalikan HTTP 404 (M-02); laman utama
  Bayna mengembalikan 302.
- **Teks Arab:** kolom Arab pada tabel di bawah mengikuti **teks Tanzil
  Utsmani v1.1**, disisipkan dari berkas Tanzil asli
  (`workspace/goals/qur-an-corpus-lab/hidden_files/tanzil/quran-uthmani-txt2.txt`,
  SHA-256
  `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` —
  identik dengan yang dicatat dossier 2:26–30 s.d. 2:61–65), bukan dari
  tampilan QAC/Quran.com. Hitungan pisah-spasi berkas Tanzil tanpa token
  penanda waqf/rub' = 101, sama persis dengan QAC (§2). Tanda ortografi
  Tanzil pada rentang ini: tatweel U+0640 ×1 (2:71:18 *al-āna* — deret
  tatweel antar-rentang Juz 1 sejauh ini: 0/4/1/1/1/0/0/5/0/1), dagger
  alif U+0670 ×10, alif waslah U+0671 ×16, maddah U+0653 ×1 (2:74:25
  *al-mā'*), wāw kecil U+06E5 ×2 (2:71:2 *innahū*, 2:75:13
  *yuḥarrifūnahū* — ṣilah), yā' kecil U+06E6 ×1 (2:73:9 *āyātihī* —
  ṣilah), nūn kecil U+06E2 ×2 (2:74:4 dan 2:75:14 *min*), waqf ۖ ×1 +
  ۚ ×6 + ۗ ×1, serta tanda rub' ۞ ×1 di awal 2:75 (pembuka rub' 1 hizb 2
  — sesuai prediksi dossier 2:61–65 §1).
- **Standar:** `workspace/goals/qur-an-corpus-lab/standar-korpus.md` §3.
  Kata fungsi, pronomina menempel, dan nama diri tidak diberi akar buatan.
  Akar warisan DRAF yang muncul pada rentang ini: **Allāh (a-l-h)** pada
  2:72:6, 2:73:6, 2:74:32, 2:74:34, 2:75:11 — lima kemunculan, terbanyak
  dalam satu rentang 5 ayat sejauh ini (sebelumnya 4 pada 2:61–65).
  Akar warisan DRAF lain (aṣ-ṣirāṭ, ism, aṣ-ṣalāh, qablika, al-ākhirah,
  yūqinūn, an-nās, shayāṭīn, ṭughyān, ʾ-w-l untuk āl) tidak muncul di
  sini. Akar q-w-l dan k-w-n sudah TERVALIDASI (dossier 2:36–40) — q-w-l
  muncul 4×, k-w-n 2× pada rentang ini.
- **Transliterasi:** tabel di bawah memakai **gaya QAC**, mengikuti contoh
  anotasi 2:61–65 (bukan SKB 1987 yang dipakai tim 2:66–70 — lihat M-06).
  Kolom "Posisi" memakai penomoran QAC (ayat:token). Akar ditulis dengan
  transliterasi konsonan (ʾ = hamzah, ʿ = ʿayn).
- **Silang-cek kemunculan pertama (§6):** selain konkordansi QAC, klaim
  diperiksa terhadap seluruh dossier 2:1–65 **dan** berkas anotasi
  2:66–70 tim paralel
  (`hidden_files/anotasi-al-baqarah-2-66-70.md`), sehingga celah
  2:66–70 tertutup.
- **Bukan bagian tugas ini:** nomor halaman tafsir (tidak ditebak) dan tabel
  qiraat (tidak dibuat).

### §4.1 — Hitungan token

| Ayat | QAC | Quran.com API v4* | Bayna.co | Selisih |
|---|---|---|---|---|
| 2:71 | 24 | 24 | — (M-02) | 0 |
| 2:72 | 10 | 10 | — (M-02) | 0 |
| 2:73 | 11 | 11 | — (M-02) | 0 |
| 2:74 | 37 | 37 | — (M-02) | 0 |
| 2:75 | 19 | 19 | — (M-02) | 0 |
| **Total** | **101** | **101** | — | **0** |

\* API v4 mengembalikan 25/11/12/38/20 "words" mentah karena penanda akhir
ayat (٧١…٧٥) ikut terhitung sebagai satu word; dikurangi penanda itu =
24/10/11/37/19, cocok dengan QAC. Hitungan pisah-spasi dari berkas Tanzil
(termasuk token penanda waqf/rub' yang berdiri sendiri): 2:71 = 26,
2:72 = 11, 2:73 = 12, 2:74 = 41, 2:75 = 20; total 110. Tanpa token
penanda (ۚ ×2 pada 2:71; ۖ ×1 pada 2:72; ۚ ×1 pada 2:73; ۚ ×3 + ۗ ×1
pada 2:74; ۞ ×1 pada 2:75): 2:71 = 24, 2:72 = 10, 2:73 = 11, 2:74 = 37,
2:75 = 19; **total 101** — sama persis dengan QAC. Tidak ada selisih
segmentasi jenis *yā ayyuhā* (2:21), *yā Ādamu* (2:33/2:35), atau
pemisahan prefiks (2:40) pada kelima ayat ini. *wa-idh* (2:72:1) satu
token, seperti pada 2:58, 2:60, 2:61, 2:63, 2:67. *qāla innahū yaqūlu
innahā baqaratun* (2:71:1–5) mengulang pola *innahū yaqūlu innahā
baqaratun* dari 2:68:10–13 dan 2:69:10–13 — segmentasi identik di
ketiga ayat. Lompatan nomor id pada API Quran.com (2:71 ×2, 2:72 ×1,
2:73 ×1, 2:74 ×4) bersesuaian dengan token penanda waqf, bukan selisih
segmentasi (M-10); 2:75 tanpa lompatan karena ۞ mendahului ayat.

Kolom transliterasi pada tabel di bawah memakai gaya QAC, bukan SKB 1987
Bimas (§3 dossier memakai SKB 1987) — jangan dicampur (M-06). Kolom
"Posisi" memakai penomoran QAC (ayat:token). Akar ditulis dengan
transliterasi konsonan (ʾ = hamzah, ʿ = ʿayn).

### §4.2 — QS 2:71 (24 token; 16 berkonten + 8 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| قَالَ | qāla | 2:71:1 | q-w-l | (Musa) berkata (māḍī bentuk I, 3ms) | TERVALIDASI |
| إِنَّهُۥ | innahu | 2:71:2 | — (inna + ḍamīr) | sesungguhnya Dia (ism *inna* = hū; khabarnya *yaqūlu*) | fungsi, tanpa akar |
| يَقُولُ | yaqūlu | 2:71:3 | q-w-l | (Dia) berfirman (muḍāriʿ marfūʿ 3ms; khabar *inna*; akar sama dengan *qāla* 2:71:1) | TERVALIDASI |
| إِنَّهَا | innahā | 2:71:4 | — (inna + ḍamīr) | sesungguhnya ia (ism *inna* = hā; khabarnya *baqaratun*) | fungsi, tanpa akar |
| بَقَرَةٌ | baqaratun | 2:71:5 | b-q-r | (adalah) sapi betina (nakirah, marfūʿ; khabar *inna*) | TERVALIDASI |
| لَّا | lā | 2:71:6 | — (ḥarf nafy) | tidak (nafy bagi *dhalūl*) | fungsi, tanpa akar |
| ذَلُولٌ | dhalūlun | 2:71:7 | dh-l-l | jinak / terlatih (untuk membajak) (ṣifah, marfūʿ; ṣifah *baqaratun*) | TERVALIDASI |
| تُثِيرُ | tuthīru | 2:71:8 | th-w-r | (sapi itu) membajak / menggemburkan (muḍāriʿ bentuk IV, 3fs; jumlah fiʿliyyah ṣifah *baqaratun*) | TERVALIDASI |
| ٱلْأَرْضَ | l-arḍa | 2:71:9 | ʾ-r-ḍ | bumi (manṣūb; mafʿūl bih *tuthīru*) | TERVALIDASI |
| وَلَا | walā | 2:71:10 | — (wāw + lā nāfiyah) | dan tidak (wāw ʿāṭifah + *lā* nāfiyah) | fungsi, tanpa akar |
| تَسْقِى | tasqī | 2:71:11 | s-q-y | (sapi itu) mengairi (muḍāriʿ 3fs; maʿṭūf pada *tuthīru*) | TERVALIDASI |
| ٱلْحَرْثَ | l-ḥartha | 2:71:12 | ḥ-r-th | ladang / tanaman (manṣūb; mafʿūl bih *tasqī*) | TERVALIDASI |
| مُسَلَّمَةٌ | musallamatun | 2:71:13 | s-l-m | (sapi) yang selamat / tidak cacat (ism mafʿūl bentuk II, ṣifah, marfūʿ; ṣifah *baqaratun*) | TERVALIDASI |
| لَّا | lā | 2:71:14 | — (ḥarf nafy) | tidak (nafy bagi *shiyah* — *lā* nāfiyah li-l-jins, lihat M-05) | fungsi, tanpa akar |
| شِيَةَ | shiyata | 2:71:15 | w-sh-y | belang / cacat (nakirah, manṣūb; ism *lā* nāfiyah li-l-jins) | TERVALIDASI |
| فِيهَا | fīhā | 2:71:16 | — (fī + ḍamīr) | di dalamnya (khabar *lā* — *fīhā* mutaʿalliq) | fungsi, tanpa akar |
| قَالُوا۟ | qālū | 2:71:17 | q-w-l | mereka berkata (māḍī bentuk I, 3mp; akar sama dengan *qāla* 2:71:1) | TERVALIDASI |
| ٱلْـَٰٔنَ | l-āna | 2:71:18 | — (ẓarf zamān) | sekarang (ẓarf zamān, manṣūb; satu-satunya tatweel rentang ini melekat di sini) | fungsi, tanpa akar |
| جِئْتَ | ji'ta | 2:71:19 | j-y-ʾ | engkau datang (māḍī bentuk I, 2ms) | TERVALIDASI |
| بِٱلْحَقِّ | bil-ḥaqi | 2:71:20 | ḥ-q-q | dengan kebenaran (jār-majrūr; mutaʿalliq *ji'ta*) | TERVALIDASI |
| فَذَبَحُوهَا | fadhabaḥūhā | 2:71:21 | dh-b-ḥ | lalu mereka menyembelihnya (māḍī bentuk I, 3mp + hā mafʿūl; fā' isti'nāfiyyah) | TERVALIDASI |
| وَمَا | wamā | 2:71:22 | — (wāw + mā nāfiyah) | dan tidak (wāw ʿāṭifah + *mā* nāfiyah — menafikan *kādū*) | fungsi, tanpa akar |
| كَادُوا۟ | kādū | 2:71:23 | k-w-d | mereka hampir (tidak) (māḍī 3mp; *kāda* dan saudarinya — khabarnya *yafʿalūna*) | TERVALIDASI |
| يَفْعَلُونَ | yafʿalūna | 2:71:24 | f-ʿ-l | mereka melakukan(nya) (muḍāriʿ marfūʿ 3mp; khabar *kāda*) | TERVALIDASI |

### §4.3 — QS 2:72 (10 token; 7 berkonten + 3 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَإِذْ | wa-idh | 2:72:1 | — (wāw + ẓarf zamān) | dan (ingatlah) ketika (QAC: CONJ — M-09) | fungsi, tanpa akar |
| قَتَلْتُمْ | qataltum | 2:72:2 | q-t-l | kamu membunuh (māḍī bentuk I, 2mp) | TERVALIDASI |
| نَفْسًا | nafsan | 2:72:3 | n-f-s | seseorang (nakirah, manṣūb; mafʿūl bih *qataltum*) | TERVALIDASI |
| فَٱدَّٰرَْٰٔتُمْ | fa-iddāratum | 2:72:4 | d-r-ʾ | lalu kamu saling berbantah / bertengkar (māḍī bentuk VI, 2mp; fā' wāqiʿah fī jawāb asy-syarṭ — QAC: RSLT, lihat M-11) | TERVALIDASI |
| فِيهَا | fīhā | 2:72:5 | — (fī + ḍamīr) | tentang hal itu (fī + ḍamīr 3fs; mutaʿalliq *iddāratum*) | fungsi, tanpa akar |
| وَٱللَّهُ | wal-lahu | 2:72:6 | a-l-h | dan Allah (marfūʿ; mubtada' — *wa-llāhu mukhrijun*) | **DRAF** (akar diperdebatkan, §4) |
| مُخْرِجٌ | mukh'rijun | 2:72:7 | kh-r-j | (Dia-lah) yang menampakkan / mengeluarkan (ism fāʿil bentuk IV, marfūʿ; khabar) | TERVALIDASI |
| مَّا | mā | 2:72:8 | — (ism mawṣūl) | apa (yang) (mafʿūl bih *mukhrij*) | fungsi, tanpa akar |
| كُنتُمْ | kuntum | 2:72:9 | k-w-n | kamu (adalah) (māḍī 3mp; *kāna* — ṣilah *mā*) | TERVALIDASI |
| تَكْتُمُونَ | taktumūna | 2:72:10 | k-t-m | kamu menyembunyikan (muḍāriʿ marfūʿ 2mp; khabar *kāna*) | TERVALIDASI |

### §4.4 — QS 2:73 (11 token; 9 berkonten + 2 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| فَقُلْنَا | faqul'nā | 2:73:1 | q-w-l | lalu Kami berfirman (māḍī bentuk I, 1pl; fā' ʿāṭifah; akar sama dengan *qāla* 2:71:1) | TERVALIDASI |
| ٱضْرِبُوهُ | iḍ'ribūhu | 2:73:2 | ḍ-r-b | pukullah dia (perintah bentuk I, 2mp + hū mafʿūl) | TERVALIDASI |
| بِبَعْضِهَا | bibaʿḍihā | 2:73:3 | b-ʿ-ḍ | dengan sebagiannya (jār-majrūr; + ḍamīr 3fs merujuk *baqarah*) | TERVALIDASI |
| كَذَٰلِكَ | kadhālika | 2:73:4 | — (ka + ism isyārah) | demikianlah (mutaʿalliq *yuḥyī* — "seperti itulah (Allah menghidupkan)") | fungsi, tanpa akar |
| يُحْىِ | yuḥ'yī | 2:73:5 | ḥ-y-y | (Allah) menghidupkan (muḍāriʿ bentuk IV, marfūʿ 3ms; rasm tanpa yā' akhir — M-12) | TERVALIDASI |
| ٱللَّهُ | l-lahu | 2:73:6 | a-l-h | Allah (marfūʿ; fāʿil *yuḥyī*) | **DRAF** (akar diperdebatkan, §4) |
| ٱلْمَوْتَىٰ | l-mawtā | 2:73:7 | m-w-t | orang-orang mati (jamak *mawt*, manṣūb; mafʿūl bih *yuḥyī*) | TERVALIDASI |
| وَيُرِيكُمْ | wayurīkum | 2:73:8 | r-ʾ-y | dan Dia memperlihatkan kepadamu (muḍāriʿ bentuk IV, marfūʿ 3ms + kum mafʿūl) | TERVALIDASI |
| ءَايَٰتِهِۦ | āyātihi | 2:73:9 | ʾ-y-y | tanda-tanda-Nya (jamak *āyah*, manṣūb; mafʿūl bih *yurīkum*; + ḍamīr 3ms) | TERVALIDASI |
| لَعَلَّكُمْ | laʿallakum | 2:73:10 | — (laʿalla + ḍamīr) | agar kamu (ḥarf tarajjī; *kum* ism *laʿalla* manṣūb) | fungsi, tanpa akar |
| تَعْقِلُونَ | taʿqilūna | 2:73:11 | ʿ-q-l | kamu mengerti / memahami (muḍāriʿ marfūʿ 2mp; khabar *laʿalla*) | TERVALIDASI |

### §4.5 — QS 2:74 (37 token; 18 berkonten + 19 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| ثُمَّ | thumma | 2:74:1 | — (ḥarf ʿaṭf) | kemudian (paralel 2:56:1, 2:64:1) | fungsi, tanpa akar |
| قَسَتْ | qasat | 2:74:2 | q-s-w | (hati itu) menjadi keras (māḍī bentuk I, 3fs) | TERVALIDASI |
| قُلُوبُكُم | qulūbukum | 2:74:3 | q-l-b | hati-hati kamu (jamak *qalb*, marfūʿ; fāʿil *qasat*; + ḍamīr 2mp) | TERVALIDASI |
| مِّنۢ | min | 2:74:4 | — (ḥarf jarr) | dari / sesudah (bagian dari *min baʿdi dhālika*) | fungsi, tanpa akar |
| بَعْدِ | baʿdi | 2:74:5 | b-ʿ-d | sesudah (majrūr; muḍāf; akar sama dengan *baʿdi* 2:64:4) | TERVALIDASI |
| ذَٰلِكَ | dhālika | 2:74:6 | — (ism isyārah) | itu (muḍāf ilayh *baʿdi*) | fungsi, tanpa akar |
| فَهِىَ | fahiya | 2:74:7 | — (fā' + ḍamīr) | maka ia (hati-hati itu) (fā' isti'nāfiyyah + ḍamīr munfaṣil 3fs; mubtada') | fungsi, tanpa akar |
| كَٱلْحِجَارَةِ | kal-ḥijārati | 2:74:8 | ḥ-j-r | seperti batu-batu (ka + jamak *ḥajar*, majrūr; khabar *hiya*) | TERVALIDASI |
| أَوْ | aw | 2:74:9 | — (ḥarf ʿaṭf) | atau (ʿaṭf antara dua khabar *hiya*) | fungsi, tanpa akar |
| أَشَدُّ | ashaddu | 2:74:10 | sh-d-d | lebih keras (ism tafḍīl, marfūʿ; khabar kedua *hiya*) | TERVALIDASI |
| قَسْوَةً | qaswatan | 2:74:11 | q-s-w | (dalam) kekerasan (nakirah, manṣūb; tamyīz bagi *ashaddu*; akar sama dengan *qasat* 2:74:2) | TERVALIDASI |
| وَإِنَّ | wa-inna | 2:74:12 | — (wāw + inna) | dan sesungguhnya (wāw isti'nāfiyyah + ḥarf naṣb) | fungsi, tanpa akar |
| مِنَ | mina | 2:74:13 | — (ḥarf jarr) | dari (bagian dari *mina l-ḥijārah*) | fungsi, tanpa akar |
| ٱلْحِجَارَةِ | l-ḥijārati | 2:74:14 | ḥ-j-r | batu-batu (majrūr; ism *inna* mu'akhkhar; akar sama dengan *kal-ḥijārati* 2:74:8) | TERVALIDASI |
| لَمَا | lamā | 2:74:15 | — (lām + mā mawṣūl) | sungguh (ada yang) (lām tawqīd + *mā* mawṣūl; khabar *inna*) | fungsi, tanpa akar |
| يَتَفَجَّرُ | yatafajjaru | 2:74:16 | f-j-r | memancar (muḍāriʿ bentuk V, marfūʿ 3ms; ṣilah *mā*) | TERVALIDASI |
| مِنْهُ | min'hu | 2:74:17 | — (min + ḍamīr) | darinya (mutaʿalliq *yatafajjaru*) | fungsi, tanpa akar |
| ٱلْأَنْهَٰرُ | l-anhāru | 2:74:18 | n-h-r | sungai-sungai (jamak *nahr*, marfūʿ; fāʿil *yatafajjaru*) | TERVALIDASI |
| وَإِنَّ | wa-inna | 2:74:19 | — (wāw + inna) | dan sesungguhnya (wāw ʿāṭifah + *inna*) | fungsi, tanpa akar |
| مِنْهَا | min'hā | 2:74:20 | — (min + ḍamīr) | dari antaranya (bagian dari *minhā lamā…*) | fungsi, tanpa akar |
| لَمَا | lamā | 2:74:21 | — (lām + mā mawṣūl) | sungguh (ada yang) (lām tawqīd + *mā* mawṣūl; khabar *inna*) | fungsi, tanpa akar |
| يَشَّقَّقُ | yashaqqaqu | 2:74:22 | sh-q-q | terbelah (muḍāriʿ bentuk V, marfūʿ 3ms; ṣilah *mā*) | TERVALIDASI |
| فَيَخْرُجُ | fayakhruju | 2:74:23 | kh-r-j | lalu keluar (muḍāriʿ bentuk I, marfūʿ 3ms; fā' ʿāṭifah; maʿṭūf pada *yashaqqaqu*) | TERVALIDASI |
| مِنْهُ | min'hu | 2:74:24 | — (min + ḍamīr) | darinya (mutaʿalliq *yakhruju*) | fungsi, tanpa akar |
| ٱلْمَآءُ | l-māu | 2:74:25 | m-w-h | air (marfūʿ; fāʿil *yakhruju*) | TERVALIDASI |
| وَإِنَّ | wa-inna | 2:74:26 | — (wāw + inna) | dan sesungguhnya (wāw ʿāṭifah + *inna*) | fungsi, tanpa akar |
| مِنْهَا | min'hā | 2:74:27 | — (min + ḍamīr) | dari antaranya (bagian dari *minhā lamā…*) | fungsi, tanpa akar |
| لَمَا | lamā | 2:74:28 | — (lām + mā mawṣūl) | sungguh (ada yang) (lām tawqīd + *mā* mawṣūl; khabar *inna*) | fungsi, tanpa akar |
| يَهْبِطُ | yahbiṭu | 2:74:29 | h-b-ṭ | jatuh / turun (muḍāriʿ bentuk I, marfūʿ 3ms; ṣilah *mā*; akar sama dengan *ihbiṭū* 2:61:31) | TERVALIDASI |
| مِن | min | 2:74:30 | — (ḥarf jarr) | dari (bagian dari *min khashyat Allāh*) | fungsi, tanpa akar |
| خَشْيَةِ | khashyati | 2:74:31 | kh-sh-y | takut (kepada) (majrūr; muḍāf; mutaʿalliq *yahbiṭu*) | TERVALIDASI |
| ٱللَّهِ | l-lahi | 2:74:32 | a-l-h | Allah (majrūr; muḍāf ilayh *khashyah*) | **DRAF** (akar diperdebatkan, §4) |
| وَمَا | wamā | 2:74:33 | — (wāw + mā nāfiyah) | dan tidak (wāw isti'nāfiyyah + *mā* nāfiyah bimanẓilah *laysa* — §5) | fungsi, tanpa akar |
| ٱللَّهُ | l-lahu | 2:74:34 | a-l-h | Allah (marfūʿ; ism *mā*) | **DRAF** (akar diperdebatkan, §4) |
| بِغَٰفِلٍ | bighāfilin | 2:74:35 | gh-f-l | (dalam keadaan) lalai (ism fāʿil bentuk I, majrūr sesudah *bi*; khabar *mā*) | TERVALIDASI |
| عَمَّا | ʿammā | 2:74:36 | — (ʿan + mā mawṣūl) | terhadap apa (yang) (mutaʿalliq *ghāfil*) | fungsi, tanpa akar |
| تَعْمَلُونَ | taʿmalūna | 2:74:37 | ʿ-m-l | kamu kerjakan (muḍāriʿ marfūʿ 2mp; ṣilah *mā*) | TERVALIDASI |

### §4.6 — QS 2:75 (19 token; 11 berkonten + 8 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| أَفَتَطْمَعُونَ | afataṭmaʿūna | 2:75:1 | ṭ-m-ʿ | apakah kamu (masih) berharap (muḍāriʿ marfūʿ 2mp; hamzah istifhām + fā' zā'idah) | TERVALIDASI |
| أَن | an | 2:75:2 | — (ḥarf maṣdarī) | bahwa (menetapkan manṣūb pada *yu'minū*) | fungsi, tanpa akar |
| يُؤْمِنُوا۟ | yu'minū | 2:75:3 | ʾ-m-n | mereka beriman (muḍāriʿ bentuk IV, manṣūb 3mp sesudah *an*) | TERVALIDASI |
| لَكُمْ | lakum | 2:75:4 | — (lām + ḍamīr) | bagimu (mutaʿalliq *yu'minū*) | fungsi, tanpa akar |
| وَقَدْ | waqad | 2:75:5 | — (wāw + qad) | padahal sungguh (wāw ʿāṭifah + *qad* taḥqīq) | fungsi, tanpa akar |
| كَانَ | kāna | 2:75:6 | k-w-n | telah ada (māḍī 3ms; *kāna* — ism-nya *farīqun*, khabarnya *yasmaʿūna*) | TERVALIDASI |
| فَرِيقٌ | farīqun | 2:75:7 | f-r-q | segolongan (nakirah, marfūʿ; ism *kāna*) | TERVALIDASI |
| مِّنْهُمْ | min'hum | 2:75:8 | — (min + ḍamīr) | dari mereka (ṣifah *farīq*) | fungsi, tanpa akar |
| يَسْمَعُونَ | yasmaʿūna | 2:75:9 | s-m-ʿ | mereka mendengar (muḍāriʿ marfūʿ 3mp; khabar *kāna*) | TERVALIDASI |
| كَلَٰمَ | kalāma | 2:75:10 | k-l-m | firman (manṣūb; mafʿūl bih *yasmaʿūna*) | TERVALIDASI |
| ٱللَّهِ | l-lahi | 2:75:11 | a-l-h | Allah (majrūr; muḍāf ilayh *kalām*) | **DRAF** (akar diperdebatkan, §4) |
| ثُمَّ | thumma | 2:75:12 | — (ḥarf ʿaṭf) | kemudian (paralel 2:64:1, 2:74:1) | fungsi, tanpa akar |
| يُحَرِّفُونَهُۥ | yuḥarrifūnahu | 2:75:13 | ḥ-r-f | mereka mengubah / memutarbalikkan(nya) (muḍāriʿ bentuk II, marfūʿ 3mp + hū mafʿūl) | TERVALIDASI |
| مِن | min | 2:75:14 | — (ḥarf jarr) | dari / sesudah (bagian dari *min baʿdi mā*) | fungsi, tanpa akar |
| بَعْدِ | baʿdi | 2:75:15 | b-ʿ-d | sesudah (majrūr; muḍāf; akar sama dengan *baʿdi* 2:74:5) | TERVALIDASI |
| مَا | mā | 2:75:16 | — (ism mawṣūl) | apa (yang) (muḍāf ilayh *baʿdi*) | fungsi, tanpa akar |
| عَقَلُوهُ | ʿaqalūhu | 2:75:17 | ʿ-q-l | mereka memahaminya (māḍī bentuk I, 3mp + hū mafʿūl; ṣilah *mā*; akar sama dengan *taʿqilūna* 2:73:11) | TERVALIDASI |
| وَهُمْ | wahum | 2:75:18 | — (wāw + ḍamīr) | padahal mereka (wāw ḥāliyyah + ḍamīr munfaṣil 3mp; mubtada' — *hum yaʿlamūna*) | fungsi, tanpa akar |
| يَعْلَمُونَ | yaʿlamūna | 2:75:19 | ʿ-l-m | mereka mengetahui (muḍāriʿ marfūʿ 3mp; khabar *hum*; jumlah ḥāliyyah) | TERVALIDASI |

### §4.7 — Daftar akar dan status

**48 akar berbeda, 50 lema; 47 TERVALIDASI, 1 DRAF.**

(Dua akar mencakup dua lema: kh-r-j — *akhraja* (bentuk IV) dan *kharaja*
(bentuk I); q-s-w — *qasā* (fiʿil) dan *qaswah* (nomina) — lihat M-08.
Akar lain masing-masing satu lema.)

| Akar | Lema | Kemunculan | Status |
|---|---|---|---|
| q-w-l | qāla | 2:71:1, 3, 17; 2:73:1 | TERVALIDASI |
| b-q-r | baqarah | 2:71:5 | TERVALIDASI |
| dh-l-l | dhalla (*dhalūl*) | 2:71:7 | TERVALIDASI |
| th-w-r | athāra (bentuk IV) | 2:71:8 | TERVALIDASI |
| ʾ-r-ḍ | arḍ | 2:71:9 | TERVALIDASI |
| s-q-y | saqā | 2:71:11 | TERVALIDASI |
| ḥ-r-th | ḥarth | 2:71:12 | TERVALIDASI |
| s-l-m | sallama (bentuk II) | 2:71:13 | TERVALIDASI |
| w-sh-y | shiyah | 2:71:15 | TERVALIDASI |
| j-y-ʾ | jā'a | 2:71:19 | TERVALIDASI |
| ḥ-q-q | ḥaqq | 2:71:20 | TERVALIDASI |
| dh-b-ḥ | dhabaḥa | 2:71:21 | TERVALIDASI |
| k-w-d | kāda | 2:71:23 | TERVALIDASI |
| f-ʿ-l | faʿala | 2:71:24 | TERVALIDASI |
| q-t-l | qatala | 2:72:2 | TERVALIDASI |
| n-f-s | nafs | 2:72:3 | TERVALIDASI |
| d-r-ʾ | iddāra'a (bentuk VI) | 2:72:4 | TERVALIDASI |
| a-l-h | Allāh | 2:72:6; 2:73:6; 2:74:32, 34; 2:75:11 | **DRAF** |
| kh-r-j | akhraja (bentuk IV) / kharaja (bentuk I) | 2:72:7; 2:74:23 | TERVALIDASI |
| k-w-n | kāna | 2:72:9; 2:75:6 | TERVALIDASI |
| k-t-m | katama | 2:72:10 | TERVALIDASI |
| ḍ-r-b | ḍaraba | 2:73:2 | TERVALIDASI |
| b-ʿ-ḍ | baʿḍ | 2:73:3 | TERVALIDASI |
| ḥ-y-y | aḥyā (bentuk IV) | 2:73:5 | TERVALIDASI |
| m-w-t | mawt (jamak *mawtā*) | 2:73:7 | TERVALIDASI |
| r-ʾ-y | arā (bentuk IV) | 2:73:8 | TERVALIDASI |
| ʾ-y-y | āyah (jamak *āyāt*) | 2:73:9 | TERVALIDASI |
| ʿ-q-l | ʿaqala | 2:73:11; 2:75:17 | TERVALIDASI |
| q-s-w | qasā / qaswah | 2:74:2, 11 | TERVALIDASI |
| q-l-b | qalb (jamak *qulūb*) | 2:74:3 | TERVALIDASI |
| b-ʿ-d | baʿd | 2:74:5; 2:75:15 | TERVALIDASI |
| ḥ-j-r | ḥijārah (jamak *ḥajar*) | 2:74:8, 14 | TERVALIDASI |
| sh-d-d | ashaddu (ism tafḍīl) | 2:74:10 | TERVALIDASI |
| f-j-r | tafajjara (bentuk V) | 2:74:16 | TERVALIDASI |
| n-h-r | nahr (jamak *anhār*) | 2:74:18 | TERVALIDASI |
| sh-q-q | tashaqqaqa (bentuk V) | 2:74:22 | TERVALIDASI |
| m-w-h | mā' | 2:74:25 | TERVALIDASI |
| h-b-ṭ | habaṭa | 2:74:29 | TERVALIDASI |
| kh-sh-y | khashyah | 2:74:31 | TERVALIDASI |
| gh-f-l | ghāfil (ism fāʿil) | 2:74:35 | TERVALIDASI |
| ʿ-m-l | ʿamila | 2:74:37 | TERVALIDASI |
| ṭ-m-ʿ | ṭamaʿa | 2:75:1 | TERVALIDASI |
| ʾ-m-n | āmana (bentuk IV) | 2:75:3 | TERVALIDASI |
| f-r-q | farīq | 2:75:7 | TERVALIDASI |
| s-m-ʿ | samiʿa | 2:75:9 | TERVALIDASI |
| k-l-m | kalām | 2:75:10 | TERVALIDASI |
| ḥ-r-f | ḥarrafa (bentuk II) | 2:75:13 | TERVALIDASI |
| ʿ-l-m | ʿalima | 2:75:19 | TERVALIDASI |

**DRAF akar (1 akar, warisan — bukan baru):**

1. **a-l-h — *Allāh* (2:72:6, 2:73:6, 2:74:32, 2:74:34, 2:75:11): DRAF
   karena akar diperdebatkan** (standar §3, warisan dari dossier
   Al-Fatihah/2:1–5). Halaman morfologi QAC untuk kelima lokus menyatakan
   akar *ʾ-l-h* (hamza-lām-hā) — diverifikasi langsung sesi ini — tetapi
   asal-usul lafaz al-jalālah diperselisihkan, sehingga status DRAF wajib.
   Lima kemunculan adalah yang terbanyak dalam satu rentang 5 ayat sejauh
   ini (sebelumnya 4 pada 2:61–65).

**Token fungsi — tanpa akar (40 token, bukan DRAF):** 2:71 (8): *innahu,
innahā, lā* ×2, *walā, fīhā, l-āna, wamā*; 2:72 (3): *wa-idh, fīhā,
mā*; 2:73 (2): *kadhālika, laʿallakum*; 2:74 (19): *thumma, min* ×2,
*dhālika, fahiya, aw, wa-inna* ×3, *mina, lamā* ×3, *minhu* ×2,
*minhā* ×2, *wamā, ʿammā*; 2:75 (8): *an, lakum, waqad, minhum,
thumma, min, mā, wahum*. **Nama diri — tanpa akar (0 token):** tidak ada
nama diri pada rentang ini (M-13). Kontrol: 61 + 40 + 0 = 101 ✓; per
ayat: 2:71: 16 + 8 + 0 = 24 ✓; 2:72: 7 + 3 + 0 = 10 ✓; 2:73: 9 + 2 + 0
= 11 ✓; 2:74: 18 + 19 + 0 = 37 ✓; 2:75: 11 + 8 + 0 = 19 ✓.

### §4.8 — Catatan morfologi dan iʿrab yang memengaruhi makna

- **Bentuk kata:** bentuk II — *musallamatun* (ism mafʿūl, 2:71:13),
  *yuḥarrifūnahu* (2:75:13); bentuk IV — *tuthīru* (2:71:8),
  *mukhrijun* (ism fāʿil, 2:72:7), *yuḥyī* (2:73:5), *wayurīkum*
  (2:73:8), *yu'minū* (2:75:3); bentuk V — *yatafajjaru* (2:74:16),
  *yashaqqaqu* (2:74:22); bentuk VI — *iddāratum* (2:72:4, satu-satunya
  bentuk VI pada rentang ini — bentuk VI kedua dalam pekerjaan Juz 1
  setelah *tasyābaha* 2:70:11). **Tidak ada bentuk III, VII, VIII, IX,
  atau X** pada rentang ini.
- **Ism fāʿil:** *mukhrijun* (bentuk IV, 2:72:7, khabar *wa-llāhu*),
  *ghāfilin* (bentuk I, 2:74:35, khabar *mā*). **Ism mafʿūl:**
  *musallamatun* (bentuk II, 2:71:13, ṣifah *baqaratun*). **Ism
  tafḍīl:** *ashaddu* (2:74:10, khabar kedua *hiya*). **Tidak ada
  ṣīgah mubālagah** pada rentang ini.
- **Satu muḍāriʿ manṣūb penentu makna:** *yu'minū* (2:75:3, ʾ-m-n)
  manṣūb sesudah *an* maṣdariyyah — isi harapan yang diragukan
  (*a-fa-taṭmaʿūna an yu'minū lakum* — "apakah kamu berharap mereka
  beriman kepadamu"). **Tidak ada muḍāriʿ majzūm pada rentang ini** —
  kontras dengan 2:61–70 yang punya *yubayyin* ×3 majzūm sebagai jawāb
  al-ṭalab (2:68:5, 2:69:5, 2:70:5) dan *yukhrij* majzūm (2:61:12).
  Selain *yu'minū*, semua muḍāriʿ pada rentang ini marfūʿ (*yaqūlu,
  tuthīru, tasqī, taktumūna, yuḥyī, yurīkum, taʿqilūna, yatafajjaru,
  yashaqqaqu, yakhruju, yahbiṭu, taʿmalūna, taṭmaʿūna, yasmaʿūna,
  yuḥarrifūna, yaʿlamūna*). **Tidak ada muḍāriʿ majzūm sesudah *lā*
  nāhiyah** pada rentang ini.
- ***kāda* + khabar fiʿlī (2:71:22–24):** *wa-mā kādū yafʿalūna* —
  *mā* nāfiyah menafikan *kādū* (māḍī 3mp), khabarnya *yafʿalūna*
  (muḍāriʿ marfūʿ 3mp): "mereka hampir tidak melakukannya (menyembelih
  sapi itu)". Tanpa *mā*, maknanya berbalik ("mereka hampir
  melakukannya") — penafian di sini penentu makna ayat.
- ***lā shiyata fīhā* (2:71:14–16):** *lā* nāfiyah li-l-jins yang
  beramal seperti *inna* (QAC: "نافية تعمل عمل «أن»") — *shiyata*
  ism *lā* manṣūb, *fīhā* khabar *lā*: "tidak ada belang apa pun
  padanya". Penafsiran *lā* sebagai li-l-jins (penafian mutlak) vs
  *lā* nāfiyah biasa memengaruhi ketegasan sifat sapi itu (M-05).
- ***fa-iddāratum* (2:72:4):** *fa-* dilabel QAC RSLT (fā' wāqiʿah fī
  jawāb asy-syarṭ) — *fa* pembuka jawāb sesudah klausa *wa-idh
  qataltum nafsan*: pembunuhan itu berujung pada saling berbantah
  (M-11). Bentuk VI *iddāra'a* menandai perbuatan resiprokal ("saling
  menuduh / saling berbantah"), bukan sekadar "berbantah".
- **Dua pola *kāna* + khabar fiʿlī:** *kuntum taktumūna* (2:72:9–10)
  dan *kāna farīqun … yasmaʿūna* (2:75:6–9) — *kāna* + muḍāriʿ marfūʿ
  sebagai khabar, menandai perbuatan yang berlangsung/berulang di masa
  lalu (menyembunyikan sebagai kebiasaan; mendengar kalam Allah sebagai
  kebiasaan segolongan itu). Pola yang sama dengan *kānū yakfurūna*
  (2:61:47–48) dan *kānū yaʿtadūna* (2:61:58–59).
- **Tiga pola *wa-inna mina … lamā* (2:74:12–29):** *wa-inna mina
  l-ḥijārati lamā yatafajjaru minhu l-anhār* dan dua pengulangan dengan
  *minhā* — *inna* + jār-majrūr muqaddam (*mina l-ḥijārah / minhā*)
  sebagai ism *inna* mu'akhkhar, *lamā* (lām tawqīd + *mā* mawṣūl)
  sebagai khabar, dengan tiga ṣilah fiʿliyyah: *yatafajjaru* (bentuk V),
  *yashaqqaqu* (bentuk V), *yahbiṭu* (bentuk I). Tiga perilaku batu
  yang berlawanan dengan hati yang keras: memancarkan sungai, terbelah
  mengeluarkan air, jatuh karena takut kepada Allah.
- ***mā* bimanẓilah *laysa* (2:74:33–35):** *wa-mā llāhu bi-ghāfilin
  ʿammā taʿmalūn* — *mā* nāfiyah seperti *laysa* (QAC: "نافية بمنزلة
  «ليس»"), ism-nya *Allāh* marfūʿ, khabarnya *bi-ghāfilin* (*bi*
  zā'idah, *ghāfil* ism fāʿil): "Allah tidaklah lalai terhadap apa
  yang kamu kerjakan". Tanpa *bi* zā'idah, *ghāfil* akan manṣūb
  sebagai khabar *mā*.
- **Tamyīz (2:74:11):** *qaswatan* manṣūb sebagai tamyīz bagi ism
  tafḍīl *ashaddu* — "lebih keras (dalam hal) kekerasan(nya)".
- **Tidak ada dual** pada rentang ini. **Jamak yang penentu makna:**
  *qulūbukum* (2:74:3, jamak *qalb*), *al-ḥijārah* ×2 (2:74:8, 14,
  jamak *ḥajar*), *al-anhār* (2:74:18, jamak *nahr*), *al-mawtā*
  (2:73:7, jamak *mawt*), *āyātihī* (2:73:9, jamak *āyah*).
- **Mamnūʿ min aṣ-ṣarf:** tidak ada nama diri pada rentang ini;
  *baqaratun* (2:71:5) muṣarrafah bertanwīn, sejajar dengan
  *baqaratun* 2:68:13 dan 2:69:13.
- **Ulangan dan gema kosakata dalam Juz 1:** *qāla innahū yaqūlu
  innahā baqaratun* (2:71:1–5) mengulang frasa *innahū yaqūlu innahā
  baqaratun* dari 2:68:10–13 dan 2:69:10–13, kini dengan ṣifah-ṣifah
  sapi yang baru (*dhalūl, tuthīr, tasqī, musallamah, lā shiyah*);
  *baʿdi* (2:74:5, 2:75:15) mengulang *baʿdi* 2:51:10, 2:56:4, 2:64:4;
  *kalām Allāh* (2:75:10–11) menggema *āyāti llāh* (2:61:49–50);
  *yahbiṭu* (2:74:29) memakai akar h-b-ṭ yang sama dengan perintah
  *ihbiṭū* (2:61:31) — kini muḍāriʿ 3ms tentang batu yang jatuh, bukan
  perintah kepada kaum; *qasat qulūbukum* (2:74:2–3) menutup rangkaian
  *qulūb* yang dibuka 2:7 (*khatama llāhu ʿalā qulūbihim*) dan
  dilanjutkan 2:10 (*fī qulūbihim maraḍ*) — hati yang dikunci, sakit,
  lalu keras.

### §4.9 — Kemunculan pertama dalam urutan mushaf (menurut konkordansi QAC; DRAF bila dipakai di prototipe)

**Kemunculan pertama pada tingkat akar (13 akar, 14 lema):**

*athāra* (th-w-r) 2:71:8; *ḥarth* (ḥ-r-th) 2:71:12; *musallamah*
(s-l-m) 2:71:13; *shiyah* (w-sh-y) 2:71:15 — satu-satunya kemunculan
akar ini dalam Al-Qur'an; *jā'a* (j-y-ʾ) 2:71:19; *iddāra'a* (d-r-ʾ)
2:72:4; *qasā* dan *qaswah* (q-s-w) 2:74:2, 11; *ashaddu* (sh-d-d)
2:74:10; *tashaqqaqa* (sh-q-q) 2:74:22; *khashyah* (kh-sh-y) 2:74:31;
*ghāfil* (gh-f-l) 2:74:35; *ṭamaʿa* (ṭ-m-ʿ) 2:75:1; *ḥarrafa*
(ḥ-r-f) 2:75:13.

**Kemunculan pertama pada tingkat lema — akarnya sudah muncul
sebelumnya (5 lema):** *dhalūl* (dh-l-l; akar di 2:61:39 *dhillah*)
2:71:7; *mukhrij* (kh-r-j; akar di 2:61:12 *akhraja*) 2:72:7;
*al-mawtā* (m-w-t; akar di 2:19 *al-mawt*, 2:28 *amwāt*, 2:56
*mawtikum*) 2:73:7; *tafajjara* (f-j-r; akar di 2:60:12 *infajara*)
2:74:16; *kalām* (k-l-m; akar di 2:37:5 *kalimātin*) 2:75:10.

**Diperiksa dan bukan kemunculan pertama (kemunculan lebih awal):**
*baqarah* (b-q-r) — 2:67:10; *dhabaḥa* (dh-b-ḥ) — 2:49 (*yuḏabbiḥūna*,
bentuk II) dan 2:67:9; *faʿala* (f-ʿ-l) — 2:24:3, 5 (*tafʿalū*);
*qalb* (q-l-b) — 2:7:4 (*qulūbihim*); *habaṭa* (h-b-ṭ) — 2:61:31
(*ihbiṭū*); *baʿd* (b-ʿ-d) — 2:51:10; *kāna* (k-w-n) — 2:34
(*wa-kāna mina l-kāfirīn*); *ʿaqala* (ʿ-q-l) — 2:44 (*a-fa-lā
taʿqilūn*); *ʿalima* (ʿ-l-m) — 2:13 (*lā yaʿlamūn*); *samiʿa*
(s-m-ʿ) — 2:7 (*samʿihim*).

## §5 — Perbandingan tafsir (Hamka / Quraish Shihab / Kemenag)

**Sumber yang dibaca pada sesi ini.**

- **Hamka, *Tafsir Al-Azhar*** (Pustaka Nasional PTE LTD, Singapura).
  2:67–71 dibaca dari Tajdeed.id ("Tafsir Surah Al-Baqarah Ayat 67-74:
  Menyembelih Lembu Betina (1)", reproduksi Tafsir Al-Azhar, terbit
  2021-02-09); 2:71–74 dibaca dari blog harisgudangilmu.blogspot.com
  ("TAFSIR Surat Albaqarah tentang Qurbankanlah Sapi Betina Albaqarah
  AYAT 67 - 74", 2016) — kedua reproduksi ini memuat teks yang sama
  untuk 2:67–71 dengan variasi ejaan/OCR kecil ("sapi pingitan" pada
  Tajdeed vs "sapi peliharaan (pilihan)" pada blog haris); 2:75 dibaca
  dari blog pencerahiman.blogspot.com ("PEMBERITAAN QURAN TERHADAP
  ALKITAB", 2010, reproduksi Tafsir Al-Azhar atas 2:75 dan 2:79).
  Belum diverifikasi ke edisi cetak; nomor jilid/halaman = DRAF (D-01).
  Catatan: tesis UINSA (lihat bawah) mengutip Hamka, *Tafsir Al-Azhar*,
  Juz 1 (Jakarta: Pustaka Panjimas, 2004), hlm. 286 (kisah sapi) dan
  hlm. 289 (ayat 73) — kutipan sekunder, nomor halaman DRAF.
- **Quraish Shihab, *Tafsir Al-Mishbah* Jilid 1 (Lentera Hati).**
  Teks langsung **terbaca untuk 2:71, 2:74, dan 2:75** dari pemindaian
  Jilid 1 di
  `https://storage.googleapis.com/kitab-laduni-id/Tafsir%20Al-Mishbah%20Jilid%2001%20-Dr.%20M.%20Quraish%20Shihab.pdf`
  (640 hlm.; kolofon: Cetakan I Sya'ban 1421/November 2000 s.d. Cetakan V
  Dzulqa'dah 1426/Desember 2005; Jakarta: Lentera Hati, 2002; ISBN
  979-9048-09-5 vol. 1). Yang dibaca: Kelompok IV ayat 67–71 (hlm. cetak
  224–227, PDF hlm. 245–248), ayat 74 (PDF hlm. 249–251), ayat 75
  (hlm. cetak 235–237, PDF hlm. 252–253). **Untuk 2:72–73 teks langsung
  tidak berhasil dibaca penuh**: salinan PDF ini tidak memuat judul
  "AYAT 72-73" — pembahasan melompat dari 67–71 (PDF hlm. 248) langsung
  ke "AYAT 74" (PDF hlm. 249), dan hanya ekor paragraf penutup 2:73
  yang terbaca pada PDF hlm. 249 ("Memang kita dapat berkata bahwa
  kalimat tersebut dapat tertuju kepada siapa pun yang tidak percaya…
  agar kamu berakal"). Diduga satu halaman salinan hilang/rusak
  (pdftotext melaporkan "Kid object (page 283) is wrong type (null)").
  Yang tersedia untuk 2:72–73 ialah poin-poin sekunder berlabel dari
  tesis UINSA Sunan Ampel (digilib.uinsa.ac.id, "Penafsiran Surat
  Al-Baqarah Ayat 72-73", BAB III) yang mengutip Al-Mishbah Vol. 1
  (Lentera Hati, 2002) hlm. 224, 227–231, 233–234 — nomor halaman dari
  tesis, DRAF sampai cek cetak (D-02, D-03).
  Jejak leksikal tambahan: terjemahan Quraish Shihab atas 2:71
  (rumahfiqih.com/r/2/71); kolom "Prof. Quraish Shihab" pada
  rumahfiqih.com/r/2/72, /2/73, dan /2/75 **kosong** pada sesi ini
  (D-14) — itu kekosongan situs tersebut, bukan ketiadaan terjemahan.
- **Kemenag, *Al-Qur'an dan Tafsirnya* (tahlili).** 2:71–75 dibaca dari
  aplikita.com (`aplikita.com/quran/al-baqarah/71` s.d. `/75`, berlabel
  "Sumber: Tafsir Kementerian Agama RI (tafsir tahlili)"), disilang-cek
  dengan tafsir.niadi.net ("Tafsir Lengkap" 2:71–75 — teks tahlili yang
  sama). Belum diverifikasi langsung ke situs resmi quran.kemenag.go.id
  (D-04). Catatan: uraian tahlili 2:74 memuat sisipan panjang di luar
  tafsir ayat (anatomi jantung, komunikasi jantung-otak, medan
  elektromagnetik) — dicatat apa adanya sebagai isi reproduksi, bukan
  sebagai tafsir ayat (lihat §6).
- **Kemenag, *Tafsir Ringkas*.** Kelima ayat terbaca dari
  tafsir.niadi.net ("Tafsir Ringkas" 2:71–75; halaman 2:73 ringkas juga
  memuat paragraf pembuka 2:74, dan halaman 2:74 ringkas mengulang
  paragraf yang sama — teks ringkas 2:74 dikutip dari halaman 2:74).
  Label "Tafsir Ringkas" di niadi.net belum dicocokkan ke edisi resmi
  Tafsir Ringkas Kemenag (D-05). Poin yang hanya ada di versi ringkas
  dinyatakan terpisah sebagai "Kemenag (ringkas)".
- **Latar di luar ketiga tafsir** (dicatat hanya bila perlu, selalu
  berlabel "latar"): *Tafsir al-Jalalayn* (al-Mahalli dan as-Suyuthi)
  sebagaimana dikutip tafsir.niadi.net dan ibnothman.com; *Tafsir
  al-Manar* (Muhammad Abduh/Rasyid Ridha) dan *al-Munir* (Wahbah
  az-Zuhaili) serta aṭ-Ṭabarī, al-Khazin, al-Baghawi sebagaimana dikutip
  Hamka, Al-Mishbah, dan tesis UINSA; Ibnu Abbas dan Mujahid
  sebagaimana dikutip para mufasir; Kitab Ulangan 21:1–9 dan Bilangan
  31:16–17 (Perjanjian Lama) sebagaimana dikutip Hamka dan Kemenag.
- Teks ayat (Tanzil) dibaca dari berkas
  `hidden_files/tanzil/quran-uthmani-txt2.txt` (baris `2|71` s.d.
  `2|75`); verifikasi byte-per-byte adalah tugas lapisan teks, bukan
  berkas ini. Catatan: 2:75 dibuka tanda rub' ۞ (U+06DE) pada berkas
  Tanzil — rub' pertama hizb 2 (lihat dossier 2:61–65 §1).

### §5.1 — Makna leksikal kata kunci (dipisah dari identifikasi tafsir)

- **2:71** — *lā dhalūl* (dh-l-l): tidak jinak/tidak ditundukkan (untuk
  kerja) — sapi yang belum pernah dibebani pekerjaan. *Tuthīr al-arḍ*
  (th-w-r): membalik/membajak tanah. *Tasqī al-ḥarth* (s-q-y; ḥ-r-th):
  mengairi tanaman/ladang (al-ḥarth: tanaman, tanah yang ditanami).
  *Musallamah* (s-l-m): selamat, sehat, bebas dari cacat. *Lā shiyata
  fīhā* (sh-y-ʾ): tidak ada belang/tanda (warna lain) padanya.
  *Al-āna ji'ta bil-ḥaqq* (ʾ-y-n; j-y-ʾ; ḥ-q-q): sekarang (barulah)
  engkau datang/menerangkan dengan kebenaran. *Wa mā kādū yafʿalūn*
  (k-w-d; f-ʿ-l): dan hampir saja mereka tidak melakukannya.
- **2:72** — *Wa-idh qataltum nafsan* (q-t-l; n-f-s): dan (ingatlah)
  ketika kamu membunuh seseorang (satu jiwa). *Faddāra'tum fīhā*
  (d-r-ʾ): asal *fatadāra'tum*, ta' diidgamkan ke dal sehingga dal
  bertasydid — saling menolak/menolak tuduhan, saling tuduh-menuduh,
  bertengkar (menurut ar-Rabi' bin Anas semakna *tadāfaʿtum*;
  menurut Ibnu Abbas: *ikhtalaftum, ikhtaṣamtum*; menurut Abu Ja'far:
  *ikhtalaftum, tanāzaʿtum* — semua dikutip tesis UINSA dari aṭ-Ṭabarī
  dan al-Khazin, latar). *Wa-Allāh mukhrij mā kuntum taktumūn*
  (kh-r-j; k-t-m): dan Allah menyingkapkan/menampakkan apa yang kamu
  sembunyikan (*al-ikhrāj* di sini: *al-iẓhār, al-iʿlān, al-iṭlāʿ*).
- **2:73** — *Fa-qulnā iḍribūhu bi-baʿḍihā* (ḍ-r-b; b-ʿ-ḍ): lalu Kami
  berfirman, pukullah dia (mayat itu) dengan sebagian daripadanya
  (dari sapi itu). *Kadhālika yuḥyī Allāh al-mawtā* (ḥ-y-y; m-w-t):
  demikianlah Allah menghidupkan orang-orang yang telah mati.
  *Wa-yurīkum āyātih* (r-ʾ-y; ʾ-y-y): dan Dia memperlihatkan kepadamu
  tanda-tanda (kekuasaan)-Nya. *Laʿallakum taʿqilūn* (ʿ-q-l): agar kamu
  mengerti/berakal.
- **2:74** — *Thumma qasat qulūbukum* (q-s-w; q-l-b): kemudian hati
  kamu menjadi keras/kesat. *Fa-hiya kal-ḥijārah aw ashaddu qaswah*
  (ḥ-j-r): maka ia seperti batu atau lebih keras lagi.
  *Wa-inna min al-ḥijārah lamā yatafajjar minhu al-anhār* (f-j-r;
  n-h-r): dan sesungguhnya di antara batu itu ada yang memancar
  daripadanya sungai-sungai. *Wa-inna minhā lamā yashshaqqaq
  fa-yakhruj minhu al-māʾ* (sh-q-q; kh-r-j; m-w-h): dan di antaranya
  ada yang terbelah lalu keluarlah air daripadanya. *Wa-inna minhā
  lamā yahbiṭ min khashyat Allāh* (h-b-ṭ; kh-sh-y): dan di antaranya
  ada yang jatuh meluncur karena takut kepada Allah. *Wa-mā Allāh
  bi-ghāfilin ʿammā taʿmalūn* (gh-f-l; ʿ-m-l): dan Allah sekali-kali
  tidak lengah terhadap apa yang kamu kerjakan (ada qiraat *yaʿmalūn*
  — "yang mereka kerjakan", D-16; qiraat seluruhnya DRAF).
- **2:75** — *Afa-taṭmaʿūn* (ṭ-m-ʿ): apakah kamu (masih) mengharapkan
  dengan amat sangat. *An yuʾminū lakum* (ʾ-m-n): bahwa mereka akan
  beriman/percaya kepadamu. *Wa-qad kāna farīq minhum* (f-r-q):
  padahal sungguh telah ada segolongan dari mereka. *Yasmaʿūn kalām
  Allāh* (s-m-ʿ; k-l-m): mereka mendengar firman/kalam Allah.
  *Thumma yuḥarrifūnahu* (ḥ-r-f): kemudian mereka mengubah/
  memutarbalikkannya. *Min baʿdi mā ʿaqalūh* (ʿ-q-l): sesudah mereka
  memahaminya — *ʿaqalūh* adalah satu-satunya bentuk māḍī dari akar
  ʿ-q-l dalam Al-Qur'an (menurut tesis sekunder yang mengutip Hamka,
  D-17). *Wa-hum yaʿlamūn* (ʿ-l-m): sedang mereka mengetahui.

### §5.2 — QS 2:71 — Sifat terakhir sapi; "sekarang engkau datang dengan kebenaran"

**Hamka** (Tajdeed.id; blog harisgudangilmu — reproduksi Tafsir
Al-Azhar): jawaban Musa yang terakhir ini menambah kesukaran mencari
lembu betina: tidak muda lagi, belum tua benar, kuning berkilau-kilau,
belum pernah diambil penarik bajak membuka tanah atau membajak sawah,
tidak ada cacat, tidak ada luka atau parut, dan tidak ada belangnya —
benar-benar seekor sapi pingitan (pilihan). Atas jawaban terakhir itu
mereka bangga dan berkata, "Sekarang engkau telah datang membawa
kebenaran!" — kalau begitu barulah mereka percaya bahwa Musa
sungguh-sungguh seorang nabi yang diutus Allah membawa kebenaran.
"Maka mereka sembelih dia" — yaitu sesudah bekerja keras berhari-hari
lamanya mencari lembu betina dengan syarat-syarat yang demikian:
bertemu lembu berkilau warnanya, sayang bukan kuning; bertemu kuning
berkilau-kilau, tetapi ada cacat bekas luka; bertemu yang tidak luka,
sayang ada belangnya; ada yang bagus, sayang masih terlalu muda; ada
yang belum diambil menenggala, sayang sudah agak tua; dan bermacam-macam
kesukaran lain — sehingga "dan nyarislah mereka itu tidak sanggup
mengerjakan". Hamka lalu menolak kisah-kisah tambahan ahli tafsir tentang
cara mencari sapi itu (sampai ada yang mengatakan sapi itu akhirnya
ditemukan tetapi harus dibayar dengan uang emas sepuluh kulit lembu itu):
karena tambahan itu tidak berdasar hadis yang sahih, ia tidak membawakan
kisah itu; ia mengutip Imam asy-Syaukani dalam *Fathul Qadir* bahwa
hal itu diriwayatkan dengan kisah macam-macam yang tidak ada hubungannya
dengan pokok dan tidak banyak faedahnya.

**Quraish Shihab (Al-Mishbah)** — teks langsung dibaca (PDF Jilid 1,
Kelompok IV ayat 67–71): ayat-ayat ini masih uraian tentang Bani Israil
dengan aneka nikmat Allah serta berbagai kecaman atas sikap buruk
mereka. Kalau ayat-ayat yang lalu adalah uraian tentang kedurhakaan
mereka menyangkut hak-hak Allah secara umum, maka ayat 67–71
menggambarkan kekerasan hati dan kedangkalan pengetahuan mereka tentang
makna keberagamaan serta bagaimana seharusnya sikap terhadap Allah dan
Nabi-Nya. Ada seorang terbunuh yang tidak dikenal pembunuhnya; mereka
ingin tahu siapa pembunuhnya untuk menghilangkan kerisauan dan tuduh
menuduh; mereka bermohon kepada Musa agar berdoa kepada Allah. Inilah
awal kisah al-Baqarah yang menjadi nama surah ini. Perintah "sesungguhnya
Allah menyuruh kamu menyembelih seekor sapi" — sapi apa pun, jantan atau
betina, karena kata *baqarah* menunjuk jenis sapi, bukan sapi betina
secara khusus. Mereka enggan dengan berbagai dalih; mereka tidak percaya
walaupun Musa menegaskan yang memerintah adalah Allah; mereka bahkan
berkata, "Apakah kamu hendak menjadikan kami buah ejekan?" — pertanyaan
yang mengandung keraguan terhadap kekuasaan Allah dan kenabian Musa.
Musa menjawab, "Aku berlindung kepada Allah agar tidak menjadi salah
seorang dari orang-orang yang jahil" — tiada yang menjadikan orang lain
buah ejekan kecuali orang jahil, apalagi berkaitan dengan nyawa manusia
dan atas nama Allah. Bisa jadi alasan Allah memilih sapi ialah untuk
menghilangkan bekas-bekas penghormatan mereka kepada sapi, yang suatu
ketika pernah mereka sembah (2:51), dan untuk menunjukkan kekuasaan
Allah membangkitkan yang mati melalui sesuatu yang mati, serta
membuktikan betapa luas pengetahuan-Nya. Jawaban Musa sebenarnya sudah
cukup; di celah-celahnya ada sindiran bahwa bisa jadi merekalah orang
jahil, karena menduga nabi mereka berolok-olok atau Allah berbuat tanpa
alasan. Namun mereka memunculkan pertanyaan kedua, ketiga, dan keempat
— "Sapi apakah itu? Berapa umurnya? Apa warnanya? Bagaimana
hakikatnya?" — semua pertanyaan yang tidak beralasan, tidak diperlukan
kalau mereka memang tulus melaksanakan perintah; mereka mengajukannya
dengan redaksi yang mengandung pelecehan terhadap Tuhan dan Nabi Musa:
mereka berulang-ulang berkata "Mohonkanlah kepada Tuhanmu", bukan
"Berdoalah kepada Tuhan kita". Perintah Allah seharusnya diterima dan
langsung dilaksanakan; Musa mengisyaratkan agar tidak perlu lagi ada
pertanyaan berikut dengan menyatakan "maka kerjakanlah apa yang
diperintahkan kepada kamu" — sebagai kelonggaran buat mereka, karena
semakin banyak pertanyaan, semakin banyak jawaban yang memberi ciri dan
syarat, dan itu semakin mempersulit. Pertanyaan tentang warna dijawab:
sapi kuning, kuning tua warnanya — maksudnya warna yang lahir dari
campuran antara hitam dan putih, lagi menyenangkan orang yang
memandangnya; konon ia mengkilap bagaikan emas saat terkena sinar
matahari. Pertanyaan keempat tentang hakikat sapi disertai alasan dan
harapan dengan redaksi yang dihiasi aneka penguatan ("sesungguhnya sapi
itu masih samar bagi kami dan sesungguhnya kami insya Allah akan
mendapat petunjuk"). Dengan jawaban berikut, Allah memberi pelajaran
kepada mereka dan umat Islam agar jangan bertanya yang bukan pada
tempatnya: "Allah bukan lupa bila diam atau tidak menjelaskan, tetapi
itu adalah rahmat dan kemudahan" (demikian sabda Nabi saw., dikutip
Quraish Shihab). Pertanyaan yang bukan pada tempatnya bisa mengundang
jawaban yang memberatkan atau menyulitkan pelaksanaannya. Jawaban Allah
kali ini sangat rinci: sapi betina yang tidak jinak — yakni belum pernah
ada yang menuntun atau membebaninya dengan pekerjaan tertentu — yang
belum pernah dipakai untuk membajak tanah dan tidak pula untuk mengairi
tanaman, tidak ada sesuatu padanya, yakni tidak ada tanda pengenalnya
seperti cacat, belang, atau tanda-tanda lainnya. Di sini mereka berhenti
bertanya setelah tidak ada lagi dalih untuk mengelak. Mereka berkata,
"Sekarang barulah engkau menerangkan menyangkut sapi yang sebenarnya"
— jawaban yang memberi kesan bahwa sebelum ini mereka meragukan
kebenaran Nabi Musa. Setelah mereka menyembelih sapi itu, Allah
berkomentar, "Kemudian mereka menyembelihnya dan hampir saja mereka
tidak melaksanakan perintah itu." Quraish Shihab menutup dengan
mengutip Sayyid Quthb: ciri-ciri utama tabiat Bani Israil tercermin
dengan jelas dalam kisah ini, yaitu putusnya hubungan antara jiwa mereka
dengan sumber keimanan kepada yang gaib, kepercayaan kepada Allah, serta
kesiapan untuk memperbenarkan apa yang disampaikan rasul, juga
bermalas-malas dan menunda pemenuhan kewajiban sambil mencari alasan
dan dalih serta kegemaran berolok-olok yang lahir dari kebejatan hati
dan keburukan ucapan. Catatan: terjemahan Quraish Shihab atas ayat ini
dalam PDF berbunyi "tidak ada sesuatu padanya" untuk *lā shiyata
fīhā*, sedangkan terjemahan yang sama yang dikutip rumahfiqih.com
berbunyi "tidak ada aib dan tidak (pula) ada belangnya" (D-14).

**Kemenag (tahlili):** sapi yang diperintahkan disembelih itu ialah
sapi yang belum pernah dipergunakan untuk membajak dan mengangkut air,
sehat, dan tidak cacat sedikit pun. Setelah mendapat keterangan ini,
mereka menyatakan sekarang barulah jelas buat mereka. Akhirnya mereka
pun mendapatkannya dan kemudian menyembelihnya. Hampir-hampir mereka
tidak sanggup mengerjakannya, karena terlalu sukar untuk mendapatkan
sapi yang dimaksud. Dalam suatu hadis disebutkan, "Kalau sekiranya
mereka langsung menyembelih saja seekor sapi betina pada waktu mereka
menerima perintah, cukuplah sudah. Tetapi mereka mengajukan pertanyaan
yang memberatkan mereka sendiri, maka Allah pun memberatkannya"
(riwayat Ibnu Jarir dari Ibnu Abbas). Permintaan Musa atas perintah
Allah kepada kaumnya itu (ayat 67) sederhana sekali: "Sembelihlah
seekor sapi betina" — selesai, tanpa harus banyak bertanya. Tetapi
mereka sudah biasa cerewet dan mengajukan pertanyaan macam-macam
sekitar sapi itu — yang maksudnya hendak mengejek — padahal soalnya
sudah jelas. Karena mereka keras kepala, akibatnya menyulitkan mereka
sendiri, seperti dilukiskan ayat 71 dan dipertegas hadis di atas.
Cara-cara bertanya demikian kemudian menjadi ungkapan dalam bahasa Arab,
ditujukan kepada mereka yang cerewet dengan pertanyaan yang dicari-cari:
*Mā hiya wa mā lawnuhā* ("Yang bagaimana dan apa warnanya?").
Ayat-ayat 67–71 merupakan satu kesatuan. Peristiwanya erat hubungannya
dengan ayat 72 di bawah. Menurut tradisi Yahudi dalam syariat Musa,
apabila terjadi pembunuhan yang tidak diketahui pembunuhnya, para
sesepuh dan hakim harus keluar mengukur jarak ke kota-kota sekeliling
orang yang terbunuh; mereka harus mengambil seekor lembu betina muda
yang belum pernah dipakai membajak; mereka harus mematahkan leher lembu
itu di suatu lembah; semua sesepuh dari kota terdekat harus membasuh
tangannya ke atas lembu muda yang lehernya sudah dipatahkan di lembah
itu, dan menyatakan bahwa tangan mereka tidak mencurahkan darah dan mata
mereka tidak melihatnya; maka diadakan perdamaian dan mereka mengimbaunya
untuk tidak menimpakan darah kepada orang yang tidak bersalah (Kitab
Ulangan 21:1–9).

**Kemenag (ringkas):** karena permintaan-permintaan itu, Musa memohon
kepada Allah agar diberi keterangan lanjutan; sapi itu sapi betina yang
belum pernah dipakai membajak tanah dan tidak pula pernah dipergunakan
mengangkut air untuk mengairi tanaman, badannya sehat tidak berpenyakit,
dan tanpa belang. Sesudah itu mereka berkata, sekarang barulah engkau
menerangkan hal yang sebenarnya tentang sapi itu. Lalu mereka
menyembelihnya setelah menemukan sapi dengan ciri-ciri itu, dan nyaris
mereka tidak dapat melaksanakan perintah itu karena sulitnya menemukan
sapi dengan segala ciri yang mereka tanyakan. Latar belakang perintah
penyembelihan sapi ini adalah terbunuhnya seorang tua yang kaya di
kalangan Bani Israil yang belum terungkap pelakunya (lihat §4).

**Pola (2:71):** ketiga mufasir sepakat intinya: perintah semula sederhana
("sembelihlah seekor sapi"), tetapi pertanyaan mereka yang berulang —
tentang macam, umur, warna, hakikat — mempersulit mereka sendiri sampai
sapi yang dicari nyaris tidak ditemukan. **Hamka** menekankan kerja keras
berhari-hari mencari dan penolakannya terhadap kisah-kisah tambahan
tentang pencarian sapi itu (asy-Syaukani: tidak banyak faedahnya).
**Quraish Shihab** paling rinci soal *mengapa* sapi dipilih
(menghapus penghormatan kepada sapi yang pernah disembah; menunjukkan
kuasa membangkitkan yang mati melalui yang mati; luasnya pengetahuan
Allah), soal redaksi "Tuhanmu" bukan "Tuhan kita" sebagai pelecehan,
dan soal pelajaran jangan bertanya yang bukan pada tempatnya ("Allah
bukan lupa bila diam… itu rahmat dan kemudahan"); ia satu-satunya yang
mengutip Sayyid Quthb tentang tabiat Bani Israil (putusnya hubungan
dengan keimanan kepada yang gaib, bermalas-malas dan menunda kewajiban,
kegemaran berolok-olok). **Kemenag (tahlili)** satu-satunya yang
membawa tradisi Yahudi Ulangan 21:1–9 sebagai latar perintah itu, dan
yang mencatat ungkapan Arab *mā hiya wa mā lawnuhā* sebagai peribahasa
bagi orang yang cerewet bertanya. **Kemenag (ringkas)** menambahkan
latar korban: seorang tua yang kaya. Tentang "sekarang engkau datang
dengan kebenaran": Hamka membacanya sebagai pengakuan kenabian Musa
yang baru muncul saat itu; Quraish Shihab membacanya sebagai kesan
bahwa sebelum ini mereka meragukan kebenaran Musa (D-09).

### §5.3 — QS 2:72 — Pembunuhan misterius; saling tuduh; Allah menyingkap yang disembunyikan

**Hamka** (blog harisgudangilmu — reproduksi Tafsir Al-Azhar): "Sekaranglah
barulah dijelaskan sebab-sebab perintah menyembelih lembu betina itu."
Kedapatan orang mati terbunuh, tetapi tidak terang siapa pembunuhnya.
Maka timbul tolak-menolak, tuduh-menuduh. Maka disembelihlah lembu
betina itu, yang akan digunakan pencari siapa pembunuhnya. Menurut
riwayat yang diterima dari Ubaidah as-Salmani (diriwayatkan Abd bin
Humaid, Ibnu Jarir, Ibnul Mundzir, Ibnu Abi Hatim, dan al-Baihaqi dalam
sunnahnya): dipukulkan bagian badan lembu betina itu ke kubur orang yang
mati terbunuh itu, lalu dia bangkit dari kuburnya, terus bercakap,
"Yang membunuh aku ialah anak saudaraku, karena mengharapkan warisanku,
sebab aku tidak beranak, maka dialah yang berhak menerima waris. Sebab
itulah aku dibunuhnya." Sehabis bercakap itu dia jatuh kembali dalam
keadaan semula, yaitu bangkai, dan langsung dikuburkan kembali. Karena
mendengar keterangan sejelas itu, anak saudaranya itu ditangkap dan
dijalankan hukum qishash atas dirinya. Riwayat ini juga disalin Ibnu
Abid-Dunya dalam kitabnya *Man ʿāsya baʿdal mawt* (orang yang hidup
sesudah mati), dari Ibnu Abbas. Tetapi kedua ayat ini dan riwayat yang
lain, walaupun disalin Imam asy-Syaukani dalam tafsir beliau, beliau
katakan tidak banyak faedahnya (lihat §5 untuk lanjutan Hamka tentang
ayat 73).

**Quraish Shihab (Al-Mishbah):** teks tafsir langsung **tidak berhasil
dibaca penuh pada sesi ini** (D-02) — tidak diisi dari Hamka atau
Kemenag. Yang tersedia ialah poin-poin sekunder berlabel dari tesis
UINSA yang mengutip Al-Mishbah Vol. 1 (Lentera Hati, 2002), hlm. 224,
227–231 (nomor halaman DRAF, D-03):
- Menurut Quraish Shihab, ayat 67–71 masih merupakan runtutan uraian
  tentang Bani Israil dengan aneka nikmat Allah serta berbagai kecaman
  atas sikap buruk mereka; ayat-ayat yang lalu dapat dikatakan uraian
  tentang kedurhakaan mereka menyangkut hak-hak Allah secara umum,
  sedangkan ayat 67–71 menggambarkan kekerasan hati dan kedangkalan
  pengetahuan mereka tentang makna keberagamaan serta bagaimana
  seharusnya sikap terhadap Allah dan Nabi-Nya (Al-Mishbah hlm. 227,
  dikutip tesis; kalimat yang sama terbaca langsung pada PDF hlm. 246).
- Quraish Shihab mengutip al-Biqa'i: kisah sapi mempunyai dua sisi
  dalam menjelaskan dua nikmat Allah — nikmat pemaafan atas sikap
  penundaan pelaksanaan perintah dan nikmat penjelasan tentang siapa
  pembunuh korban — sehingga mereka pun dikecam dengan dua kecaman:
  kecaman terhadap sikap tidak sopan dalam tuduh-menuduh dan pelecehan
  serta penundaan pelaksanaan perintah Allah, dan kecaman terhadap
  pembunuhan yang terjadi. Apabila ayat-ayat ini disusun sesuai jalannya
  kisah, tujuan itu tidak tercapai; oleh karena itu didahulukanlah kisah
  sapi, yang sejalan dengan kisah pelanggaran di hari Sabat
  (Al-Mishbah hlm. 228, dikutip tesis).
- Quraish Shihab mengutip Ṭāhir Ibn ʿĀsyūr: sebenarnya ada dua kisah
  dalam rangkaian ayat ini (kisah sapi 2:67–74); menjadikannya hanya satu
  sambil menempatkan bagian awal kisah pada akhirnya dan sebaliknya
  hanya akan menampakkan kisah itu dalam bentuk yang tidak serasi.
  Salah satu bukti ada dua kisah ialah masing-masing dimulai dengan
  kata *wa-idh* yang mengandung perintah mengingat: kisah pertama pada
  2:67–71 dan kisah kedua pada 2:72–74 (Al-Mishbah hlm. 228, dikutip
  tesis). Sebaliknya, Quraish Shihab juga mengutip al-Biqa'i yang
  berpendapat ayat-ayat itu merupakan satu kisah, bukan dua, dengan
  bukti bahwa pada lafaz *iḍribūhu bi-baʿḍihā* ḍamīr *hā* kembali pada
  lafaz *baqarah*, serta tidak disebutkannya anggota badan sapi yang
  dipukulkan kepada mayat (Al-Mishbah hlm. 230, dikutip tesis).
- Mayoritas ulama berpendapat sapi dipilih karena jenis hewan itu pernah
  dijadikan sesembahan oleh Bani Israil; dalam rangka menghilangkan
  bekas-bekas penghormatan mereka kepada sapi, Allah menjadikan sapi
  sebagai alat untuk menjawab pertanyaan tentang pelaku pembunuhan
  misterius (Al-Mishbah hlm. 224, dikutip tesis; poin yang sama terbaca
  langsung pada PDF hlm. 247).
- Selain poin-poin di atas, uraian langsung Al-Mishbah atas 2:72
  **KOSONG/DRAF pada sesi ini**. Terjemahan Quraish Shihab atas ayat
  ini tidak ditemukan pada rumahfiqih.com (kolomnya kosong, D-14).

**Kemenag (tahlili):** Allah mengungkapkan kejahatan berkenaan dengan
pembunuhan terhadap seseorang, kemudian mereka saling tuduh-menuduh
mengenai pelaku pembunuhan itu sehingga perkara ini menjadi kabur.
Tetapi Allah tidak membiarkan perkara ini tetap kabur dan tertutup.
Untuk membuka rahasia pembunuhan itu Allah memerintahkan mereka agar
menyembelih sapi, sebagaimana disebutkan pada ayat 67 yang lalu. Bila
diperhatikan urutan cerita seperti yang tercantum di awal kelompok ayat
ini, maka ayat 72 terletak di depan ayat 67, sebab peristiwa pembunuhan
inilah yang mengakibatkan adanya perintah Allah untuk menyembelih sapi.
Tetapi di dalam urutan ayat, peristiwa penyembelihan sapi itulah yang
didahulukan, karena yang diperintahkan ialah pengusutan perkara
pembunuhan itu dengan mencari lebih dahulu pembunuhnya dengan jalan
menyembelih sapi.

**Kemenag (ringkas):** latar belakang perintah penyembelihan sapi ini
adalah terbunuhnya seorang tua yang kaya di kalangan Bani Israil yang
belum terungkap pelakunya. Allah mengingatkan mereka: ingatlah ketika
salah seorang dari kamu membunuh seseorang yang tidak bersalah, lalu
kamu tuduh-menuduh tentang peristiwa misterius itu. Akan tetapi, Allah
dengan kehendak-Nya kemudian menyingkapkan apa yang kamu sembunyikan.
Peristiwa ini menunjukkan bahwa Allah Maha Mengetahui apa saja yang
tampak jelas atau yang disembunyikan. (Paragraf ringkas 2:72 berlanjut
ke 2:73; lihat §5.)

**Pola (2:72):** ketiga mufasir sepakat pada kerangka: ayat 72 adalah
latar belakang kisah sapi yang ditempatkan sesudahnya — pembunuhan
misterius menyebabkan saling tuduh, dan perintah menyembelih sapi
adalah jalan pengusutannya. **Hamka** dan **Kemenag (tahlili)**
sama-sama menekankan pembalikan urutan itu (peristiwa pembunuhan
mendahului perintah secara kronologis, tetapi penyembelihan didahulukan
dalam susunan ayat). **Hamka** satu-satunya yang meriwayatkan identitas
korban dan pembunuh secara rinci (orang kaya yang tidak beranak, dibunuh
anak saudaranya karena warisan; mayat diletakkan/dipukul di kubur lalu
bangkit memberi kesaksian, lalu qishash) — dengan catatan asy-Syaukani
bahwa riwayat-riwayat itu tidak banyak faedahnya. **Kemenag (ringkas)**
menyebut korban sebagai "seorang tua yang kaya" dan menekankan sifat
Allah Maha Mengetahui yang tampak dan yang tersembunyi. **Al-Mishbah**
(sejauh terkutip): menekankan struktur dan munasabah — dua nikmat dan
dua kecaman (al-Biqa'i), serta perdebatan satu kisah vs dua kisah (Ibn
ʿĀsyūr vs al-Biqa'i) — dan tidak meriwayatkan identitas korban/pembunuh
dalam kutipan yang tersedia; uraian langsungnya KOSONG/DRAF.
Tentang siapa yang dibunuh: Hamka (riwayat Ubaidah as-Salmani) dan
Kemenag tahlili 2:73 ("si Anu dan si Anu", dua anak paman) berbeda
jumlah pembunuh — lihat §9 butir 1 (D-06).

### §5.4 — QS 2:73 — Memukul mayat dengan sebagian sapi; Allah menghidupkan orang mati

**Hamka** (blog harisgudangilmu — reproduksi Tafsir Al-Azhar): "Pukullah
olehmu dengan sebagian daripadanya!" — apakah bangkai orang yang telah
mati itu dipukul dari sebagian tubuh lembu betina yang telah dipotong
itu? Atau apakah kuburnya? Atau dengan bagian dalam sapi yang mana
dipukul? Kata setengah ahli tafsir dengan ekor lembu betina itu; kata
yang lain dengan tunjang kakinya; dan kata yang setengah dengan
lidahnya. Yang mana yang benar, tidaklah penting — sebab kalau
al-Qur'an sudah menyatakan sebagian daripada tubuhnya, sampailah dia
kepada puncak kecukupan. Yang penting diperhatikan ialah lanjutan sabda
Tuhan: "Demikianlah Allah menghidupkan yang telah mati, dan
memperlihatkan ayat-ayat-Nya supaya kamu berpikir." Hamka lalu
menukilkan penafsiran Syaikh Muhammad Abduh (diriwayatkan muridnya
Sayid Rasyid Ridha dalam *Tafsir al-Manar*) sebagai perbandingan antara
penafsiran yang lebih disandarkan kepada pengumpulan riwayat dengan
penafsiran yang lebih mempergunakan *dirāyah* (analisa): Abduh berkata
agar awas benar dengan kisah-kisah Bani Israil dan jangan lekas percaya
pada apa yang ditambah-tambahkan atas al-Qur'an dari kata-kata ahli
tarikh dan ahli tafsir; penyelidikan sejarah modern sependapat bahwa
tidak boleh dipercaya saja barang sesuatu dari tarikh zaman lampau yang
mereka namai Zaman Gelap, melainkan sesudah penyelidikan mendalam dan
membongkar bekas-bekas kuno yang terpendam; ahli tafsir yang membumbui
kitab tafsir dengan kisah-kisah yang tidak dapat dipercayai itu dapat
dimaafkan karena maksud mereka baik, tetapi kita tidak boleh berpegang
saja kepadanya, bahkan kita larang keras; cukup berpegang saja dengan
nash-nash yang seterang itu dalam al-Qur'an dan tidak melampaui lebih
dari itu. Dengan jalan pikiran ini, Hamka menjelaskan cara menafsirkan
ayat ini: orang yang mati dihidupkan kembali dan Allah memperlihatkan
ayat-ayat-Nya, artinya tanda kekuasaan-Nya. Sayid Rasyid Ridha menilik
kembali hubungan kisah lembu betina ini dari Kitab Taurat yang ada
sekarang, karena Islam pun mengakui bahwa tidak seluruhnya Kitab Taurat
yang ada sekarang ini sudah bikinan tangan manusia; masih banyak
terselip yang harus jadi perhatian. Bertemulah dalam Kitab Ulangan
Pasal 21 tentang peraturan Bani Israil kalau terjadi pembunuhan gelap
dengan menyembelih lembu betina — Hamka menyalin pasal itu panjang
(ayat 1–9): apabila didapati orang kena tikam di negeri, tua-tua dan
hakim keluar mengukur jarak negeri-negeri sekeliling tempat orang yang
dibunuh itu; diambil seekor lembu betina muda yang belum pernah dipakai
pekerjaan dan belum dikenakan kuk; dibawa ke anak sungai yang airnya
mengalir dan tanahnya belum ditanami; di sana disembelihkan anak lembu
itu; imam-imam anak-anak Lewi datang; tua-tua negeri terdekat membasuh
tangannya di atas lembu itu sambil berkata, "Bukannya tangan kami
menumpahkan darah ini dan mata kami pun tiada melihatnya"; diadakan
pengampunan (ghafirat) atas umat Israel. Dengan salinan Taurat itu sudah
terang duduk perkara: ukur jarak, sembelih lembu betina di sungai,
tua-tua membasuh tangan sambil membaca semacam sumpah; mana yang berani
membasuh tangan selamatlah, mana yang tidak mau tandanya bersalah;
hukumpun dilakukan, hutang nyawa dibayar nyawa. Dengan berjalannya
aturan kisah ini, artinya telah dihidupkan orang yang mati — itulah
ayat-ayat Allah; artinya supaya kamu pergunakan pikiranmu menyelidik
rahasia hukum Ilahi dan menerimanya dengan segala kepatuhan. Dengan
penafsiran ini dijelaskan bahwa menghidupkan orang yang mati bukanlah
artinya orang itu bangun dari kubur memberi keterangan bahwa dia dibunuh
anak saudaranya, tetapi dengan berlakunya hukum qishash, artinya orang
yang telah mati dihidupkan kembali, menurut ayat 179 dari surat ini
(2:179, "di dalam qishash itu ada kehidupan bagimu") yang akan
ditafsirkan kelak. Celaan keras pada ayat-ayat ini meninggalkan kesan
mendalam: Tuhan menurunkan perintah dengan perantaraan Rasul-Nya
dengan terang, jitu, dan ringkas; agama tidaklah untuk mempersukar
manusia; sebab itu dilarang keras banyak bertanya, yang kelak akan
menyebabkan itu menjadi berat. Diriwayatkan Ibnu Jarir aṭ-Ṭabarī dengan
riwayat yang sahih dari Ibnu Abbas: "Kalau mereka sembelih saja
sembarang lembu betina yang mana mereka kehendaki, sudahlah diterima.
Tetapi mereka mempersukar atas diri mereka sendiri, sebab itu Allah pun
mempersukar." Dan ada lagi hadis sahih lain, nasihat buat kaum Muslimin:
"Dan dibenci pada kamu konon khabarnya dan kata si anu, dan
membuang-buang harta dan bersibanyak tanya." Agama mudah dijalankan;
yang menukarkannya ialah apabila banyak "kalau begini, kalau begitu".

**Quraish Shihab (Al-Mishbah):** teks tafsir langsung **tidak berhasil
dibaca penuh pada sesi ini** (D-02) — tidak diisi dari Hamka atau
Kemenag. Yang tersedia ialah poin-poin sekunder berlabel dari tesis
UINSA yang mengutip Al-Mishbah Vol. 1, hlm. 228–231, 233–234 (nomor
halaman DRAF, D-03), ditambah ekor paragraf penutup yang terbaca
langsung pada PDF hlm. 249:
- Quraish Shihab menjelaskan cara yang ditempuh Bani Israil dengan
  mengutip Kitab Perjanjian Lama Ulangan 21: apabila terjadi pembunuhan
  yang tidak diketahui pelakunya, para orang tua dan hakim keluar
  mengukur jarak kota-kota di sekeliling orang yang terbunuh; para tetua
  kota terdekat harus mengambil seekor lembu betina muda yang belum
  pernah menghela (menyeret) dengan kuk, membawanya ke lembah berair
  yang belum pernah digunakan atau ditaburi, mematahkan batang leher
  lembu muda itu di sana; semua tetua membasuh tangannya di atas lembu
  itu dan memberi pernyataan, "Tangan kami tidak mencurahkan darah itu
  dan mata kami tidak melihatnya. Adakanlah perdamaian bagi umat-Mu
  Israil yang telah Kau tebus itu, Tuhan, dan janganlah Engkau timpakan
  darah orang yang tidak bersalah ke tengah-tengah umat Israil"
  (Al-Mishbah hlm. 228–229, dikutip tesis).
- Setelah mengutip teknis itu, lafaz *kadhālika yuḥyī Allāh
  al-mawtā* dipahami para penafsir rasional bahwa menghidupkan orang
  yang mati bukan berarti orang itu bangun dari kubur lalu memberi
  keterangan bahwa dia dibunuh anak saudaranya, tetapi dengan berlakunya
  hukum qishash, orang yang telah mati dihidupkan kembali, sebagaimana
  2:179 ("Dan dalam qishash itu ada jaminan kelangsungan hidup bagimu").
  Mufasir rasional menjelaskan maksud menghidupkan orang mati pada
  2:73 ialah Allah melanjutkan hidup sekelompok masyarakat dengan jalan
  menghindarkan mereka dari pembunuhan beruntun, melalui ketetapan dan
  cara-cara seperti yang ditempuh Bani Israil di atas; cara apa pun yang
  diterima adat atau logika hukum suatu masyarakat dalam hal pembunuhan
  merupakan cara yang dapat menjamin kesinambungan hidup seluruh
  masyarakat, karena pembuktian yang tidak diterima dapat mengakibatkan
  pembunuhan-pembunuhan beruntun (Al-Mishbah hlm. 230–231, dikutip
  tesis).
- Menurut Quraish Shihab, mayoritas ulama menolak pendapat mufasir
  rasionalis tersebut. Mayoritas ulama berpendapat bahwa Allah
  memerintahkan agar anggota badan sapi yang telah disembelih dipukulkan
  kepada si mayat, lalu dengan serta-merta mayat itu bangkit hidup dan
  menyampaikan bahwa pembunuhnya adalah anak pamannya sendiri
  (Al-Mishbah, dikutip tesis; halaman persisnya tidak dicantumkan tesis
  pada bagian ini, D-03).
- Ekor yang terbaca langsung (PDF hlm. 249): "Memang kita dapat berkata
  bahwa kalimat tersebut dapat tertuju kepada siapa pun yang tidak
  percaya, seperti kaum musyrik Arab maupun selainnya hingga masa kini.
  Tetapi konteks pengucapannya pertama kali adalah orang-orang Yahudi
  itu. Karena itu pula Allah menutup ayat ini dengan firman-Nya: 'Dia,
  yakni Allah, menunjukkan kepada kamu tanda-tanda kekuasaan dan
  kebesaran-Nya agar kamu berakal,' yakni memahami atau terhalangi dari
  perbuatan keji dan terjerumus dalam kesalahan." Menurut tesis, kalimat
  yang sama dalam Al-Mishbah hlm. 233–234 berbunyi: penutup ayat 73
  ditujukan kepada kaum musyrik Makkah dan kaum yang tidak mempercayai
  keniscayaan hari kiamat, bukan kepada orang Yahudi yang memiliki ajaran
  tentang hari kebangkitan; pendapat itu tidak sepenuhnya dapat dibenarkan,
  karena ada saja agama yang mengajarkan keniscayaan hari kebangkitan
  tetapi penganutnya tidak percaya — oleh karena itu kalimat itu dapat
  tertuju kepada siapa pun yang tidak mengakui keniscayaan hari kiamat.
- Terjemahan Quraish Shihab atas ayat ini tidak ditemukan pada
  rumahfiqih.com (kolomnya kosong, D-14).

**Kemenag (tahlili):** dalam ayat ini Allah memerintahkan agar orang
yang terbunuh itu dipukul dengan sebagian anggota tubuh sapi itu agar
orang itu hidup kembali. Demikianlah Allah menghidupkan kembali
orang-orang yang telah mati, dan menjadi saksi atas kematiannya sehingga
si pembunuh terbongkar sesuai dengan tradisi Israil. Diriwayatkan bahwa
ketika Bani Israil memukul orang yang terbunuh itu, maka dengan izin
Allah berdirilah dia. Urat-urat lehernya mengucurkan darah seraya
berkata, "Saya dibunuh oleh si Anu dan si Anu." Kedua pembunuh itu
adalah anak paman orang yang dibunuh. Kemudian dia pun mati kembali.
Maka kedua pembunuh tersebut ditangkap dan dibunuh. Nabi Musa
menyuruh mereka memukulkan sebagian tubuh sapi itu dan bukan Nabi Musa
sendiri yang melakukannya. Hal itu dilakukan untuk menghindari tuduhan
bahwa ia berbuat sihir. Allah memperlihatkan tanda-tanda kekuasaan-Nya
kepada bangsa Yahudi agar mereka memahami rahasia syariat agama
sehingga mereka tunduk kepada syariat itu, agar mereka mencegah diri
dari mengikuti hawa nafsu dan agar mereka menaati Allah dalam semua
perintah-Nya.

**Kemenag (ringkas):** sesudah sapi yang ditetapkan itu disembelih,
lalu Kami berfirman, "Pukullah mayat itu dengan bagian dari potongan
atau daging sapi itu!" Dengan izin-Nya hiduplah orang yang sudah
terbunuh itu. Demikianlah Allah memperlihatkan kekuasaan-Nya dengan
menghidupkan kembali orang yang telah mati untuk mengungkap pelaku
pembunuhan, dan Dia dengan peristiwa ini memperlihatkan kepadamu
tanda-tanda kekuasaan-Nya agar kamu mengerti dan percaya akan adanya
hari Kebangkitan yang pasti akan terjadi kelak.

**Pola (2:73):** **Hamka** dan **Kemenag (tahlili)** sepakat pada
peristiwa harfiahnya (mayat dipukul dengan sebagian sapi, lalu hidup
dan menyebut pembunuh, lalu mati kembali dan pembunuh dihukum) —
tetapi Hamka kemudian memindahkan bobot penafsirannya ke bacaan
rasional Abduh/Rasyid Ridha (qishash = menghidupkan orang mati;
Ulangan 21 sebagai dasar hukumnya), sedangkan Kemenag tahlili tetap
pada bacaan harfiah dan menambahkan alasan Musa menyuruh orang lain
yang memukul (menghindari tuduhan sihir). **Quraish Shihab** (sejauh
terkutip): menyajikan kedua bacaan itu berdampingan — bacaan rasional
(qishash; Ulangan 21) dan penolakan mayoritas ulama terhadapnya
(mayat benar-benar bangkit dan menyebut anak pamannya) — tanpa
keputusan yang terbaca pada sesi ini; ekornya yang terbaca langsung
menekankan bahwa penutup ayat (*laʿallakum taʿqilūn*) dapat tertuju
kepada siapa pun yang tidak mengakui hari kiamat, bukan hanya Yahudi.
**Kemenag (ringkas)** satu-satunya yang menarik garis eksplisit ke hari
Kebangkitan ("agar kamu mengerti dan percaya akan adanya hari
Kebangkitan yang pasti akan terjadi"). Tentang anggota tubuh sapi yang
dipukulkan: Hamka mencatat tiga pendapat (ekor, tunjang kaki, lidah)
dan menyatakan tidak penting; Kemenag tahlili tidak menyebut anggota
tertentu; latar (tesis UINSA dari al-Baghawi): Ibnu Abbas dan mayoritas
— pangkal tulang rawan telinga; Mujahid dan Sa'id bin Jubair — pangkal
tulang ekor; aḍ-Ḍaḥḥāk — lidah; al-Kalbi dan Ikrimah — paha kanan
(D-07). Tentang jumlah pembunuh: Hamka (satu anak saudara) vs Kemenag
tahlili ("si Anu dan si Anu", dua anak paman) — lihat §9 butir 1
(D-06).

### §5.5 — QS 2:74 — Hati keras seperti batu, bahkan lebih keras; tiga keadaan batu

**Hamka** (blog harisgudangilmu — reproduksi Tafsir Al-Azhar): "Kemudian
telah kesat hati kamu sesudah itu, maka adalah dia laksana batu atau
lebih keras." Lebih keras daripada batu, sebab tidak ada pengajaran yang
bisa masuk ke dalam. "Dan sesungguhnya daripada batu kadang-kadang
terpancarlah dari padanya sungai-sungai" — artinya daripada batu yang
dikatakan keras itu masih juga ada faedah yang diharap; dia dapat
memancarkan sungai. Tapi hati yang keras tak dapat memancarkan faedah
apa-apa. "Dan sesungguhnya setengah daripadanya ada yang belah, maka
keluarlah air dari dalamnya" — dapatlah menjadi minuman orang; berfaedah
juga. "Dan sesungguhnya dari setengahnya pula ada yang runtuh dari
takutnya kepada Allah" — maka kalau hatimu dimisalkan sekeras batu,
padahal daripada batu masih banyak faedah yang diharapkan, dan dari batu
yang runtuh karena takutnya kepada Allah dan tunduk sujudnya kepada
Tuhan, apakah lagi misal yang layak bagi hatimu yang kesat lagi keras
itu? Sungguhpun demikian: "Dan tidaklah Allah lengah dari apa yang kamu
perbuat." Tidaklah Allah akan lengah; tidaklah kamu lepas dari titikan
Tuhan; pasti datang masanya kamu akan membayar sendiri dengan mahal
segala kejahatan hatimu itu. Jika pengajaran yang lunak tidak berbekas
kepada hatimu, karena lebih keras dari batu, maka palu godam azablah
yang akan menimpa dirimu kelak. Waktunya akan datang. Sayangnya hal yang
dimisalkan kepada orang Yahudi ini, lama kelamaan telah bertemu pula
pada orang Islam sendiri: masalahnya tidak ada, lalu diadakan. Hal ini
terdapat dalam kitab-kitab Fiqh Mutaakhirin (zaman terkemudian): panjang
lebar membicarakan hukum istinja', rukun bersuci, dan panjang lebar
memperkatakan niat sembahyang, sehingga kadang timbul yang lucu-lucu.
Dengan cara sangat sederhana Nabi Muhammad mengajarkan sembahyang
dengan perbuatan beliau sendiri — memulai sembahyang dengan membaca
takbir "Allahu Akbar"; semua orang dapat memahamkannya, walaupun anak
kecil atau orang tua, orang awam atau ulama. Tetapi datanglah beberapa
pembahasan dalam setengah kitab Fiqh bahwa hendaklah membaca takbir itu
serentak sekali dengan niat, penuh dalam huruf yang delapan dari takbir
itu, mengandung *qaṣad* (sengaja hati), *taʿyīn* (jelas ditentukan
sembahyang yang mana — Zuhur atau Asar, qabliyah atau ba'diyah, duha
atau tahajud) — setelah disyarati begitu, dia jadi sukar, padahal kalau
dikerjakan saja sebentar sudah selesai. Misalnya pula bagaimana hukumnya
kalau seorang perempuan berjanggut dan tebal janggutnya, apakah wajib
juga menyampaikan air ke urat janggutnya: kata setengah ulama wajib,
kata setengah lagi tidak mengapa — "Di antara 300 juta perempuan Islam
di dunia ini di zaman sekarang, barangkali tidak akan ada barang 3 orang
yang berjanggut. Perlu apa masalah ini diadakan? Dan kalau dia perempuan
cantik lebih baik dicukurnya saja, habis perkara!" Dan berpanjang-panjang
pula soal *taʿlīq* dalam talak (kalau naik ke loteng jatuh talakku, kalau
turun ke bawah jatuh pula talakku — bagaimana perempuan itu harus
mengelak supaya talak jangan jatuh? Kata setengahnya: turun saja dari
jendela!). Kata orang zaman sekarang: "Talak itu tidak akan jatuh sama
sekali, sebab otak laki-laki yang menta'liq itu wajib dioperasi."
Padahal Sayidina Umar bin Khathab, kalau orang datang bertanya suatu
masalah, selalu beliau bertanya pula: yang engkau tanyakan itu pernah
kejadian atau tidak? Kalau tidak, disuruhnya orang itu berhenti bertanya,
karena tidak ada gunanya. (Bagian kritik fiqh mutaakhirin ini terbaca
pada reproduksi blog; perlu cek cetakan apakah ia memang bagian tafsir
ayat 74 — D-15.)

**Quraish Shihab (Al-Mishbah)** — teks langsung dibaca (PDF Jilid 1,
Kelompok IV ayat 74): ayat ini menggambarkan sikap Bani Israil setelah
peristiwa yang diuraikan ayat yang lalu, yaitu bahwa kemudian, setelah
peristiwa itu, hati kamu tidak melemah dan tunduk, tidak juga bukti dan
keterangan yang demikian jelas bermanfaat untuk kamu — tetap hati kamu
menjadi keras sehingga ia menjadi seperti batu, yang sifatnya keras dan
kaku. Ayat ini tidak mempersamakannya dengan besi karena besi dapat
luluh dan mencair — bahkan lebih keras lagi daripada batu. Betapa tidak
dikatakan lebih keras, padahal di antara batu-batu itu sungguh ada yang
mengalir sungai-sungai darinya sehingga bentuknya berubah akibat aliran
air, dan bahkan di antaranya sungguh ada yang terbelah akibat derasnya
air lalu keluarlah mata air darinya, dan di antaranya sungguh ada yang
meluncur jatuh, atas kehendak Allah melalui hukum-hukum sebab dan
akibat yang patuh diikutinya karena takut kepada Allah. Demikian itu
keadaan batu, sedang hati kamu hai Bani Israil tidaklah seperti itu.
"Dan Allah sekali-kali tidak lengah dari apa yang kamu kerjakan."
Kata *qaswah* digunakan untuk menyifati benda maupun hati; maknanya
adalah keberadaan sesuatu dalam satu keadaan yang sama, tidak dapat
berubah ke keadaan yang berbeda dari keadaannya yang lalu. Sebenarnya
kekerasan hati mereka telah terjadi jauh sebelum ini; karena itu kata
*thumma*/kemudian di sini dipahami banyak ulama bukan dalam arti selang
waktu yang lama, tetapi untuk menunjukkan bahwa kekerasan hati
seharusnya telah sirna setelah peristiwa penghidupan kembali si terbunuh
melalui penyembelihan sapi itu. "Sungguh sangat jauh bagi seorang yang
berakal untuk bersikap keras kepala setelah melihat tanda-tanda
kebesaran Allah itu," demikian tulis asy-Syihab al-Khaffaji sebagaimana
dikutip oleh al-Jamal. Tetapi orang-orang Yahudi tidak demikian: hati
mereka lebih membatu dan pikiran mereka semakin keras. Ada di antara
manusia yang taat, yang menilainya "bahkan lebih keras dari batu".
Demikian ibarat keadaan hati mereka yang menolak kebenaran: tidak
sedikit pun celah di hati mereka yang dapat dijadikan pintu masuknya
hidayah, tidak juga ada celah untuk keluarnya rahmat kasih sayang yang
dianugerahkan Allah melalui naluri manusia. Berbeda dengan batu yang
walau keras dan padat, ada di antaranya yang memiliki celah sehingga air
dapat keluar dari celahnya; bahkan ada yang sedemikian besar celahnya
sehingga air yang mengalir di sekelilingnya memancar keluar dengan
deras. Selanjutnya Allah menjelaskan bahwa sungguh ada di antara batu
yang meluncur jatuh karena takut kepada Allah — maksudnya, ada batu
yang meluncur dari ketinggian jatuh ke bawah; hal itu berarti batu itu
taat kepada hukum-hukum alam yang ditetapkan Allah baginya. Bukankah
batu dan segala sesuatu tidak dapat mengelak dari apa yang dinamai
hukum-hukum alam, yang pada hakikatnya adalah hukum-hukum Allah yang
ditetapkan-Nya terhadap alam? Ayat ini menyatakan bahwa ia meluncur
karena takut kepada Allah. Apakah batu takut? Bukankah ia benda mati
dan tak bernyawa? Maka bagaimana ia dapat takut? Dari satu sisi, dapat
dikatakan bahwa dalam pandangan al-Qur'an, segala sesuatu di alam raya
ini hidup dengan kehidupan yang sesuai dengan kondisinya; karena itu
tegas al-Qur'an, "Langit yang tujuh, bumi dan semua yang ada di
dalamnya bertasbih kepada Allah. Dan tak ada sesuatu pun melainkan
bertasbih dengan memuji-Nya, tetapi kamu sekalian tidak mengerti tasbih
mereka" (al-Isrā' 17:44). Jika demikian, segala sesuatu termasuk batu,
"mengerti", tetapi jangan tanya bagaimana mereka mengerti dan takut,
atau bagaimana mereka bertasbih, setelah Allah menegaskan di atas
bahwa "tetapi kamu sekalian tidak mengerti tasbih mereka". Anda dapat
juga berkata bahwa ayat-ayat semacam ini, demikian juga hadis Nabi yang
menunjukkan adanya "rasa" bagi segala sesuatu seperti sabda Nabi saw.,
"Sesungguhnya gunung Uhud mencintai kita dan kita pun mencintainya,"
itu semua dimaksudkan agar manusia memperlakukan benda-benda tak
bernyawa itu seperti benda hidup, yang juga membutuhkan perlakuan baik,
persahabatan, dan kasih sayang; sehingga kalaupun mereka tidak hidup
seperti kehidupan kita, namun ia memiliki "kehidupan" yang sesuai dengan
keadaan mereka. Karena itu, hati-hatilah! Allah sekali-kali tidak lengah
dari apa yang kamu kerjakan. Kembali kepada orang-orang Yahudi yang
kekerasan hatinya dilukiskan ayat ini: kita juga dapat berkata bahwa
hati adalah tempat rahmat dan kasih sayang. Ada yang keras dan tidak
mengenal belas kasihan, ada juga yang tersentuh walau dengan peristiwa
kecil sekalipun. Hati yang tidak diisi dengan zikir akan membatu bahkan
lebih keras dari batu. Hati orang-orang Yahudi lebih keras dari batu.
Bukankah mereka tidak bergeming dengan peringatan-peringatan? Tidak
sesuatu pun yang bermanfaat terpancar dari diri mereka, padahal ada batu
yang memancarkan air. Rupanya sifat-sifat buruk itu diwarisi oleh
sebagian generasi yang lahir sesudah mereka, yang hidup pada masa Nabi
Musa itu, sehingga Allah mengingatkan Nabi Muhammad dan umat Islam
untuk tidak mengharap banyak dari mereka, sebagaimana diungkap oleh
ayat berikut (2:75).

**Kemenag (tahlili):** dalam ayat ini diungkapkan watak orang-orang
Yahudi. Sesudah mereka diberi petunjuk ke jalan yang benar dan sudah
pula memahami kebenaran, hati mereka keras membatu bahkan lebih keras
lagi. Allah mengumpamakan hati orang Yahudi itu dengan batu yang dalam
istilah geologi digunakan untuk menyebut segala macam benda yang
merupakan spesies dari karang, atau materi seperti karang yang bersifat
keras, untuk menunjukkan kekerasan hati mereka untuk menerima petunjuk
Allah. Bahkan mungkin lebih keras lagi. Walaupun batu itu keras, tetapi
pada suatu saat dan oleh suatu sebab dapat terbelah atau retak. Dari
batu yang retak itu memancarlah air, dan kemudian berkumpul menjadi
anak-anak sungai. Kadang-kadang batu-batu itu jatuh dari gunung karena
patuh kepada kekuasaan Allah. Demikianlah halnya hati orang Yahudi
lebih keras dari batu bagaikan tak mengenal retak sedikit pun. Hati
mereka tidak terpengaruh oleh ajaran-ajaran agama ataupun nasihat-nasihat
yang biasanya dapat menembus hati manusia. Namun demikian, di antara
hati yang keras membatu itu terdapat hati yang disinari iman, sehingga
hati itu berubah dari keras menjadi lembut karena takut kepada Allah.
Yang demikian itu banyak disaksikan dalam kehidupan sehari-hari: hati
yang tadinya biasa membangkang menentang agama akhirnya menjadi lembut,
orang yang biasanya berbuat maksiat menjadi orang yang taat berkat
petunjuk Allah. Dalilnya: "Dan sesungguhnya di antara Ahli Kitab ada
yang beriman kepada Allah, dan kepada apa yang diturunkan kepada kamu,
dan yang diturunkan kepada mereka, karena mereka berendah hati kepada
Allah, dan mereka tidak memperjualbelikan ayat-ayat Allah dengan harga
murah. Mereka memperoleh pahala di sisi Tuhannya. Sungguh, Allah sangat
cepat perhitungan-Nya" (Āli ʿImrān 3:199). Demikian pula: "Dan di antara
orang-orang Arab Badui itu, ada yang beriman kepada Allah dan hari
kemudian, dan memandang apa yang diinfakkannya (di jalan Allah) sebagai
jalan mendekatkan diri kepada Allah dan sebagai jalan untuk (memperoleh)
doa Rasul" (at-Taubah 9:99). Menurut saintis, kata "hati" tidak menunjuk
pada organ hati (liver), melainkan umumnya mengacu kepada jantung —
organ bagian dalam di dada sebesar kepalan tangan, terbagi dua sisi dan
empat ruang, berdenyut 70 kali per menit, lebih dari 30 juta kali dalam
setahun, darah mengalir sepanjang 96.000 km dalam 23 detik setiap
putaran. Kata jantung dalam bahasa Arab adalah *qalb*, juga digunakan
untuk maksud perasaan atau kalbu; Nabi saw. bersabda, "Sesungguhnya
dalam diri manusia ada segumpal daging sebesar kunyahan, apabila baik,
baiklah seluruh jasad dan apabila rusak, rusaklah seluruh jasad. Ia
adalah kalbu" (riwayat al-Bukhari melalui Nu'man bin Basyir). Jantung
atau kalbu sering disandingkan dengan "hati", sering disatukan menjadi
"jantung-hati". Dua ayat terkait: "Dan Kami jadikan hati mereka tertutup
dan telinga mereka tersumbat, agar mereka tidak dapat memahaminya. Dan
apabila engkau menyebut Tuhanmu saja dalam Al-Quran, mereka berpaling
ke belakang melarikan diri (karena benci)" (al-Isrā' 17:46), dan
"Sungguh, pada yang demikian itu pasti terdapat peringatan bagi
orang-orang yang mempunyai hati atau yang menggunakan pendengaran,
sedang dia menyangsikannya" (Qāf 50:37). Dalam bahasa Al-Qur'an, hati
yang ditutup menjadikan pemiliknya tidak dapat menerima kebenaran
apalagi mengikutinya; ia hanya dapat mengikuti hawa nafsu. Penutupan
hati yang dilakukan Allah adalah sebagai dampak dari perbuatan mereka
sendiri: mereka enggan menggunakan pendengaran, penglihatan, dan
hatinya, sehingga akhirnya hati berkarat dan tertutup. Secara
tradisional, orang menganggap komunikasi antara kepala/otak (akal) dan
jantung/hati (perasaan) berlangsung satu arah; sekarang terungkap bahwa
komunikasi itu sangat dinamis, terus-menerus, dua arah; hati
berkomunikasi ke otak dalam empat jalan: (1) transmisi melalui syaraf,
(2) secara biokimia melalui hormon dan transmiter syaraf, (3) secara
biofisik melalui gelombang tekanan, dan (4) secara energi melalui
interaksi gelombang elektromagnetik. Medan elektromagnetik hati adalah
medan yang paling kuat yang dimiliki manusia; ia tidak hanya memengaruhi
setiap sel dalam tubuhnya, tetapi juga mencakup segala arah ruang di
sekitarnya; diduga medan elektromagnetik adalah pembawa informasi yang
sangat penting, bahkan dapat dibuktikan bahwa medan elektromagnetik
seseorang dapat memengaruhi cara kerja otak orang lain. (Sisipan
saintifik ini dicatat apa adanya sebagai isi reproduksi tahlili;
relevansinya dengan tafsir ayat 74 adalah DRAF untuk tim validasi.)

**Kemenag (ringkas):** ayat-ayat berikut menerangkan respons kaum
Yahudi pada masa Nabi Muhammad tentang kisah kakek moyangnya. Kemudian
setelah kamu, kaum Yahudi, mendengar kisah dan mengetahui sikap mereka
itu, hatimu menjadi keras, sehingga menjadi seperti batu, atau bahkan
lebih keras dari batu. Ungkapan ini mengisyaratkan bahwa mereka tetap
tidak mau beriman walaupun telah mengetahui bukti-bukti kekuasaan Allah,
seperti yang disebutkan pada ayat sebelumnya, bahkan mereka justru
bertambah ingkar kepada Tuhan. Padahal, dari batu-batu itu pasti ada
sungai-sungai yang airnya memancar daripadanya, sementara dari celah
hatimu tidak ada setitik cahaya ketakwaan yang memancar. Di antara batu
itu ada pula yang terbelah lalu keluarlah mata air daripadanya, tetapi
hatimu tertutup rapat sehingga tidak ada cahaya Ilahi yang terserap. Dan
ada pula di antara batu itu yang meluncur jatuh karena tunduk dan takut
kepada azab Allah, sedangkan hatimu semakin menunjukkan kesombongan
yang tampak dari sikap dan tingkah lakumu. Bila kamu tidak mengubah
sikap dan terus dalam keangkuhan, ketahuilah bahwa Allah tidaklah lengah
atau lalai terhadap apa yang kamu kerjakan. Allah pasti mengetahui semua
yang kamu perbuat, karena Dia selalu mengawasimu setiap saat.

**Pola (2:74):** ketiga mufasir sepakat pada perbandingan terbaliknya:
batu yang keras masih bermanfaat (memancarkan sungai, mengeluarkan air,
jatuh karena takut kepada Allah), sedangkan hati mereka tidak memancarkan
faedah apa pun — karena itu lebih keras dari batu. **Hamka** menekankan
ketidakmampuan pengajaran masuk ke hati yang kesat, ancaman "palu godam
azab", dan menarik pelajaran ke masa kini yang paling jauh: masalah
fiqh yang diada-adakan (istinja', niat, perempuan berjanggut, ta'liq
talak) sebagai cermin kebiasaan banyak bertanya seperti Bani Israil,
dengan teladan Umar yang bertanya "pernah kejadian atau tidak?".
**Quraish Shihab** paling analitis: definisi *qaswah* (tetap dalam satu
keadaan, tidak dapat berubah), *thumma* bukan selang waktu yang lama
melainkan penanda kekerasan hati seharusnya sudah sirna sesudah mukjizat
itu, perbandingan dengan besi yang dapat luluh, dan pembahasan panjang
apakah batu "takut" — dijawab dua arah: segala sesuatu hidup dan
bertasbih sesuai kondisinya (17:44), dan ungkapan "rasa" pada benda
dimaksudkan agar manusia memperlakukan benda seperti benda hidup; ia
menutup dengan hati sebagai tempat rahmat dan kasih sayang, dan hati
yang tidak diisi zikir akan membatu. **Kemenag (tahlili)** satu-satunya
yang memberi pengecualian eksplisit: di antara hati yang keras membatu
itu ada hati yang disinari iman sehingga menjadi lembut (Āli ʿImrān
3:199; at-Taubah 9:99), dan yang menguraikan penutupan hati sebagai
dampak perbuatan mereka sendiri (enggan memakai pendengaran, penglihatan,
hati) — tetapi juga memuat sisipan saintifik jantung-otak yang panjang
dan tidak ada pada kedua mufasir lain. **Kemenag (ringkas)** merumuskan
perbandingan itu dalam bahasa cahaya: dari celah hati mereka tidak ada
setitik cahaya ketakwaan yang memancar, hati tertutup rapat sehingga
tidak ada cahaya Ilahi yang terserap — poin yang hanya ada di versi
ringkas. Tentang "takut kepada Allah" pada batu: Hamka membacanya
sebagai tunduk sujud; Quraish Shihab menyajikan dua penjelasan (tasbih
hakiki vs maksud pedagogis); Kemenag tahlili sebagai patuh kepada
kekuasaan Allah — jangan diputuskan satu (D-10).

### §5.6 — QS 2:75 — Jangan terlalu berharap mereka beriman; tahrif sesudah memahami

**Hamka** (blog pencerahiman — reproduksi Tafsir Al-Azhar): hal ini
diperingatkan kepada Nabi Muhammad dan umatnya, khusus kepada
sahabat-sahabat beliau yang hidup ketika ayat diturunkan, yang sangat
mengharap moga-moga lantaran selalu mendapat seruan, orang Yahudi itu
akan berbondong masuk Islam. Ayat ini memperingatkan jangan terlalu
diharap, sebab mengubah-ubah ayat atau isi maksud ayat, dan
menafsirkannya secara lain, sudahlah menjadi kebiasaan mereka, bahkan
sudah sejak zaman Musa lagi sudah demikian. Mereka dengar Kalam Allah,
sabda Taurat; mereka akui itu memang Kalam Allah, tetapi kemudian mana
yang mereka rasa berat mereka ubah dengan sengaja. Bahkan ini terasa
sendiri oleh Nabi Musa ketika beliau masih hidup dan telah dekat kepada
ajalnya, sehingga diperintahkannya menulis segala isi Taurat untuk
diingat oleh anak cucu. Namun demikian, seketika dia dipanggil menghadap
oleh Allah bersama Yusya' yang akan meneruskan pimpinannya atas Bani
Israil, jika beliau meninggal, Tuhan pun telah memperingatkan kepada
Musa bahwa sepeninggal Musa kelak kaumnya ini akan menyembah dewa-dewa
dan meninggalkan Allah (lihat Kitab Bilangan, Taurat, Pasal 31, ayat 16
dan 17). Sebab itu meskipun seketika Taurat tertulis lengkap, lagi
berani mereka mengubah maksudnya menurut kehendak mereka, apatah lagi
Taurat yang ditulis di zaman Nabi Muhammad, sampai ke zaman kita
sekarang, bukan lagi Taurat yang ditulis di zaman Musa itu. "Padahal
mereka mengetahui" (ujung ayat 75): bunyi ayat ini memperjelas lagi
bahwa penafsiran yang salah, atau menyalahkan penafsiran, adalah mereka
lakukan dengan sengaja dan dengan sadar. Sedangkan sebelum timbul Nabi
Muhammad dan belum timbul gerakan Islam ini di Madinah, mengubah isi
Kalam Allah menurut kemauan mereka dan untuk menjaga martabat mereka,
mereka lagi mau, apatah lagi setelah kekuatan Nabi Muhammad sudah bangkit
demikian rupa dan mereka mulai terdesak — niscaya mengubah-ubah maksud
itu akan kejadian lagi.

**Quraish Shihab (Al-Mishbah)** — teks langsung dibaca (PDF Jilid 1,
Kelompok V ayat 75, hlm. cetak 235–237): ayat ini tidak hanya menunjuk
kepada keadaan Bani Israil yang membangkang setelah uraian yang
dikandung kisah sapi di atas, tetapi menunjuk kepada keadaan mereka yang
diuraikan sejak firman-Nya "ketika Kami mengambil janji dari kamu dan
Kami angkatkan gunung (Thursina) di atas kamu" pada ayat 63 dan hingga
ayat yang lalu — karena itu penulis menjadikannya satu kelompok
tersendiri. Di sisi lain, kalau ayat-ayat yang lalu mengingatkan Bani
Israil aneka nikmat Allah serta menguraikan kecaman Allah terhadap
mereka, maka kini uraian ayat ini tetap menyangkut Bani Israil tetapi
ditujukan kepada kaum muslimin. Uraian kali ini membuka kedok sekelompok
dari mereka, agar kaum muslimin tidak terpedaya dengan ulah dan tipu
daya mereka, tidak juga menaruh harapan terlalu banyak dari mereka.
Allah memulai: apakah kamu masih tamak — yakni mengharapkan dengan amat
sangat atas sesuatu yang bukan pada tempatnya — (yaitu) bahwa mereka
akan percaya kepada kamu, yakni mengakui kerasulanmu dan kebenaran
agama kamu, wahai kaum muslimin? Tidak wajar engkau berharap terlalu
banyak dari mereka. Mengharap atau tamak dalam istilah ayat di atas
hanya wajar menyangkut apa yang kira-kira ada di dalam kemampuanmu;
kalau mengharap sesuatu yang berada di luar kemampuan, maka engkau
merugikan diri sendiri, bahkan merugikan orang lain. Engkau, wahai
Muhammad dan umat Islam, tidak akan mampu meyakinkan orang-orang Yahudi
itu. Karena itu, apakah wajar kamu mengharap, padahal segolongan dari
mereka mendengar firman Allah, lalu mereka mengubahnya setelah mereka
memahaminya, sedang mereka mengetahui? Memang Nabi Muhammad sangat
ingin agar seluruh manusia beriman kepada Allah; usaha beliau sedemikian
keras, sampai-sampai Allah berfirman menggambarkan kasih-Nya, "Boleh
jadi engkau (dinilai orang hai Muhammad) akan membinasakan dirimu,
karena mereka tidak beriman" (asy-Syuʿarā' 26:3). Kata *lakum*/kepada
kamu pada ayat ini sepintas tidak diperlukan, tetapi sebenarnya ia
dicantumkan untuk menjadikan kata *yuʾminū*/percaya mengandung makna
mengakui. Dari sini dapat dikatakan bahwa penggalan ayat ini
mengisyaratkan bahwa sebenarnya mereka percaya kepada Rasul dan percaya
kebenaran ajaran Islam, hanya saja mereka enggan mengakuinya karena
dengki dan iri hati. Makna ini sejalan dengan firman-Nya: "Ahli Kitab
(orang Yahudi dan Nasrani) mengenalnya (Nabi Muhammad) seperti mereka
mengenal anak-anak mereka sendiri. Dan sesungguhnya sebagian di antara
mereka menyembunyikan kebenaran, padahal mereka mengetahui" (2:146).
Lihat obyektivitas al-Qur'an pada kata "segolongan dari mereka", bukan
semua: yakni bukan semua mereka mengubah, tetapi hanya orang-orang yang
iri hati dari pemuka-pemuka agama mereka. Namun demikian, larangan
berharap terlalu besar tetap dinasihatkan serta berlaku terhadap semua
orang Yahudi, karena yang segolongan ini boleh jadi lebih kuat
pengaruhnya atau lebih pandai mengemas kebatilan daripada muslimin
dalam mengemas kebenaran dan keindahan Islam. Apalagi yang segolongan
itu melakukan dosa berganda: mereka mendengar firman Allah lalu mereka
mengubahnya — itu mereka lakukan setelah mereka mengetahui. Itu satu
bukti ketidakwajaran mengharap terlalu banyak. Bahwa ayat ini melarang
untuk mengharap terlalu banyak, bukan berarti memerintahkan untuk
berhenti berdakwah, mengajak mereka kepada kebenaran. Ajakan harus
tetap dilanjutkan, karena salah satu tujuannya adalah menutup dalih yang
boleh jadi mereka ucapkan di akhirat nanti bahwa "kami tidak tahu
tentang ajaran Islam karena tidak ada yang menyampaikan kepada kami".
Ini sejalan dengan firman-Nya: "Hai Ahli Kitab, sesungguhnya telah
datang kepada kamu Rasul Kami, menjelaskan (syari'at Kami) kepadamu
ketika terputus (pengiriman) rasul-rasul, agar kamu tidak mengatakan:
'Tidak datang kepada kami baik seorang pembawa berita gembira maupun
seorang pemberi peringatan'. Sesungguhnya telah datang kepadamu pembawa
berita gembira dan pemberi peringatan. Allah Maha Kuasa atas segala
sesuatu" (al-Mā'idah 5:19).

**Kemenag (tahlili):** dalam ayat ini Allah mengarahkan kembali
firman-Nya kepada orang-orang mukmin agar mereka jangan terlalu banyak
mengharapkan akan berimannya orang-orang Yahudi, karena watak mereka
tidaklah jauh berbeda dengan watak nenek moyang mereka. Hal yang
demikian itu disebabkan adanya pendeta-pendeta Yahudi pada zaman dahulu
yang mempelajari Taurat dan memahaminya kemudian mengubah pengertiannya,
bahkan mengganti ayat-ayatnya dengan sengaja, terutama yang berkenaan
dengan kedatangan Nabi Muhammad. Mereka sebenarnya menyadari bahwa
mereka telah melakukan penyelewengan dengan memutarbalikkan isi Taurat
itu. Pelajaran agama yang sudah diputarbalikkan itulah yang diajarkan
kepada keturunannya. Orang Yahudi pada zaman Rasul berpegang teguh
dengan ajaran nenek moyang mereka yang keliru. Keinginan yang besar
dari Nabi dan kaum Muslimin agar orang Yahudi beriman dan mengikuti
ajaran Islam, sebab agama mereka paling dekat dengan Islam.

**Kemenag (ringkas):** sesudah menjelaskan sikap orang Yahudi, Allah
mengingatkan Nabi Muhammad dan umat Islam dengan mengajukan pertanyaan:
apakah kamu, kaum muslim, sangat mengharapkan mereka akan percaya
kepadamu, meyakini kerasulan Nabi Muhammad, dan beriman pada petunjuk
Al-Qur'an? Hal seperti ini mustahil dapat terwujud, sedangkan segolongan
dari mereka sudah mendengar dan mengetahui firman Allah yang terdapat
pada kitab Taurat lalu mereka mengubahnya setelah memahaminya dan
menafsirkannya sekehendak hati, padahal mereka, yaitu kaum Yahudi
Madinah, mengetahuinya bahwa Taurat itu berisi petunjuk bagi mereka.
Keingkaran kaum Yahudi tidak saja tecermin pada keingkaran mereka
terhadap kerasulan Nabi Muhammad, tetapi juga pada sikap munafiknya.
Karakter ini nyata dan jelas apabila mereka berjumpa dengan orang-orang
yang beriman dari kelompok sahabat Nabi, mereka berkata, "Kami telah
beriman sebagaimana kalian meyakini kerasulan Muhammad." Tetapi apabila
mereka kembali kepada sesamanya, mereka bertanya kepada kelompoknya,
"Apakah akan kamu ceritakan kepada mereka yang menjadi pengikut Muhammad
apa yang telah diterangkan Allah kepadamu di dalam Taurat tentang akan
datangnya seorang rasul yang bernama Ahmad — nama lain Nabi Muhammad —
sehingga mereka atau umat Islam itu dapat menyanggah kamu dan menyalahkanmu
di hadapan Tuhanmu, karena kerasulan Muhammad itu memang benar dan
tercantum dalam Taurat. Karena itu tidakkah kamu mengerti bahwa bila ini
terjadi, yaitu penjelasan tentang kerasulan Muhammad, berarti kamu telah
melakukan hal yang bodoh?" Ayat ini turun untuk menegaskan bahwa kaum
Yahudi pada dasarnya mengakui kenabian Muhammad, namun mereka tidak
mengimaninya. (Poin "ayat ini turun untuk menegaskan…" dan uraian
kemunafikan dengan 2:76 adalah tambahan versi ringkas; kalimat "ayat ini
turun" di sini bukan riwayat asbabun nuzul yang tervalidasi — lihat
D-12.)

**Pola (2:75):** ketiga mufasir sepakat pada kerangka: ayat ini
menegur harapan kaum mukmin (dan Nabi) agar Yahudi beriman, karena
segolongan pemuka mereka telah mendengar kalam Allah lalu mengubahnya
sesudah memahaminya, dengan sadar. **Hamka** menekankan kebiasaan
tahrif itu sudah berlangsung sejak zaman Musa (dengan rujukan Bilangan
31:16–17 sebagai peringatan Allah kepada Musa menjelang wafatnya) dan
menarik kesimpulan tentang Taurat yang ada sekarang bukan lagi Taurat
yang ditulis di zaman Musa; ia menekankan unsur sengaja/sadar pada
*wa-hum yaʿlamūn* dan motif menjaga martabat. **Quraish Shihab**
paling rinci: analisis kata *ṭamaʿ* (mengharap sesuatu yang bukan pada
tempatnya/di luar kemampuan merugikan diri sendiri dan orang lain),
analisis kata *lakum* (percaya di sini bermakna mengakui — mereka
sebenarnya percaya tetapi enggan mengaku karena dengki dan iri hati,
sejalan 2:146), penekanan obyektivitas al-Qur'an pada kata *farīq*
(segolongan, bukan semua — hanya pemuka yang iri hati), dan penegasan
bahwa larangan berharap terlalu banyak bukan perintah berhenti berdakwah
(al-Mā'idah 5:19 — menutup dalih di akhirat). **Kemenag (tahlili)**
paling ringkas: pendeta Yahudi dahulu mengubah pengertian Taurat bahkan
mengganti ayat-ayatnya, terutama tentang kedatangan Nabi Muhammad, dan
mengajarkannya kepada keturunan; ia menekankan kedekatan agama Yahudi
dengan Islam sebagai alasan besarnya keinginan Nabi dan kaum Muslimin.
**Kemenag (ringkas)** menambahkan dua poin yang hanya ada di versi
ringkas: watak munafik mereka (beriman di hadapan sahabat, menegur
sesama yang menceritakan Taurat tentang Ahmad — merujuk 2:76) dan
penegasan bahwa kaum Yahudi pada dasarnya mengakui kenabian Muhammad
namun tidak mengimaninya. Tentang tahrif lafaz vs makna: Hamka
menyebut "mengubah-ubah ayat atau isi maksud ayat, dan menafsirkannya
secara lain"; Kemenag tahlili menyebut "mengubah pengertiannya, bahkan
mengganti ayat-ayatnya"; Quraish Shihab menyebut "mendengar firman
Allah lalu mereka mengubahnya" tanpa membedakan lafaz dan makna secara
terminologis — tidak satu pun dari ketiganya memutuskan tahrif itu
semata lafaz atau semata makna; jangan diputuskan satu (D-11).

### §5.7 — Pola umum kelima ayat dan perbedaan penekanan ketiga mufasir

**Pola umum 2:71–75.** Kelima ayat ini menutup kisah sapi (2:67–74)
dan membuka kelompok baru (2:75): perintah yang semula sederhana
dipersulit oleh pertanyaan yang berulang (2:71); latar belakang kisah
itu — pembunuhan misterius dan saling tuduh — baru diungkap sesudahnya
(2:72); mukjizat penghidupan kembali si terbunuh sebagai bukti kuasa
Allah dan bukti hari kebangkitan (2:73); hati yang tetap keras sesudah
semua bukti itu, lebih keras dari batu yang masih bermanfaat (2:74);
dan kesimpulan dakwahnya — jangan terlalu berharap mereka beriman,
sebab segolongan mereka mengubah kalam Allah sesudah memahaminya
(2:75). Pola yang berulang: bukti demi bukti diperlihatkan, tetapi
sikap batin (keras kepala, banyak bertanya, menunda, mengubah) tidak
berubah.

**Perbedaan penekanan ketiga mufasir.**

- **Hamka — jiwa, sejarah, dan masa kini.** Ia membaca 2:71 sebagai
  soal kerja keras mencari dan penolakan terhadap kisah tambahan yang
  tidak sahih; 2:72–73 sebagai soal riwayat (identitas korban dan
  pembunuh) yang lalu ia timbang dengan *dirāyah* Abduh/Rasyid Ridha
  (qishash sebagai "menghidupkan orang mati", Ulangan 21 sebagai dasar
  hukum) dan dengan hadis tentang larangan banyak bertanya; 2:74
  sebagai cermin bagi kaum Muslimin sendiri (fiqh mutaakhirin yang
  mengada-adakan masalah, teladan Umar); 2:75 sebagai peringatan yang
  sudah berlaku sejak zaman Musa (Bilangan 31:16–17) tentang Taurat yang
  diubah maksudnya. Ciri khasnya: ia sering mencatat pluralitas pendapat
  lalu menyatakan mana yang tidak penting ("yang mana yang benar,
  tidaklah penting") dan mana yang ia tolak (kisah tambahan yang tidak
  sahih).
- **Quraish Shihab — pilihan kata, struktur, dan kehati-hatian.**
  Kekhasannya tampak pada analisis kata: *baqarah* sebagai jenis sapi
  (bukan betina secara khusus); *dhalūl* sebagai "tidak jinak"; redaksi
  "Tuhanmu" bukan "Tuhan kita" sebagai pelecehan; *qaswah* sebagai
  ketetapan dalam satu keadaan; *thumma* bukan selang waktu; *ṭamaʿ*
  sebagai harapan di luar kemampuan; *lakum* yang menjadikan *yuʾminū*
  bermakna mengakui; *farīq* sebagai obyektivitas al-Qur'an (segolongan,
  bukan semua). Ia juga paling memperhatikan struktur: dua nikmat dan
  dua kecaman (al-Biqa'i), satu kisah vs dua kisah (Ibn ʿĀsyūr vs
  al-Biqa'i), dan penempatan 2:75 sebagai pembuka kelompok baru (2:75–82)
  yang merangkum keadaan sejak 2:63. Namun uraian langsungnya atas
  2:72–73 tidak terbaca penuh pada sesi ini (hanya sekunder + ekor),
  sehingga perbandingan pada kedua ayat itu timpang.
- **Kemenag (tahlili) — sistematis, faktual, dan berjangkauan lintas
  zaman.** Ia paling menekankan sebab-akibat dan data: hadis Ibnu Jarir
  dari Ibnu Abbas tentang pertanyaan yang memberatkan diri sendiri
  (2:71); tradisi Yahudi Ulangan 21:1–9 (2:71); urutan kronologis vs
  urutan ayat (2:72); alasan Musa menyuruh orang lain yang memukul
  (menghindari tuduhan sihir) dan korban yang menyebut dua pembunuh
  (2:73); pengecualian hati yang disinari iman sehingga menjadi lembut
  (Āli ʿImrān 3:199; at-Taubah 9:99) dan penutupan hati sebagai dampak
  perbuatan sendiri (2:74); watak nenek moyang yang diwarisi dan
  kedekatan agama Yahudi dengan Islam sebagai alasan harapan Nabi
  (2:75). **Kemenag (ringkas)** merumuskan ulang dengan bahasa yang
  lebih langsung dan menambahkan poin yang hanya ada di versi ringkas:
  korban sebagai "seorang tua yang kaya" (2:71–72), garis ke hari
  Kebangkitan (2:73), hati yang tidak memancarkan "setitik cahaya
  ketakwaan" (2:74), dan watak munafik serta pengakuan kenabian Muhammad
  yang tidak disertai iman (2:75).

### §5.8 — Perbedaan penekanan ketiga mufasir (diringkas koordinator dari pola per ayat)

- **2:71:** ketiga mufasir sepakat intinya: perintah semula sederhana ("sembelihlah seekor sapi"), tetapi pertanyaan mereka yang berulang — tentang macam, umur, warna, hakikat — mempersulit mereka sendiri sampai sapi yang dicari nyaris tidak ditemukan. **Hamka** menekankan kerja keras berhari-hari mencari dan penolakannya terhadap kisah-kisah tambahan tentang pencarian sapi itu (asy-Syaukani: tidak banyak faedahnya). **Quraish Shihab** paling rinci soal *mengapa* sapi dipilih (menghapus penghormatan kepada sapi yang pernah disembah; menunjukkan kuasa membangkitkan yang mati melalui yang mati; luasnya pengetahuan Allah), soal redaksi "Tuhanmu" bukan "Tuhan kita" sebagai pelecehan, dan soal pelajaran jangan bertanya yang bukan pada tempatnya ("Allah bukan lupa bila diam… itu rahmat dan kemudahan"); ia satu-satunya yang mengutip Sayyid Quthb tentang tabiat Bani Israil (putusnya hubungan dengan keimanan kepada yang gaib, bermalas-malas dan menunda kewajiban, kegemaran berolok-olok). **Kemenag (tahlili)** satu-satunya yang membawa tradisi Yahudi Ulangan 21:1–9 sebagai latar perintah itu, dan yang mencatat ungkapan Arab *mā hiya wa mā lawnuhā* sebagai peribahasa bagi orang yang cerewet bertanya. **Kemenag (ringkas)** menambahkan latar korban: seorang tua yang kaya. Tentang "sekarang engkau datang dengan kebenaran": Hamka membacanya sebagai pengakuan kenabian Musa yang baru muncul saat itu; Quraish Shihab membacanya sebagai kesan bahwa sebelum ini mereka meragukan kebenaran Musa (D-09).
- **2:72:** ketiga mufasir sepakat pada kerangka: ayat 72 adalah latar belakang kisah sapi yang ditempatkan sesudahnya — pembunuhan misterius menyebabkan saling tuduh, dan perintah menyembelih sapi adalah jalan pengusutannya. **Hamka** dan **Kemenag (tahlili)** sama-sama menekankan pembalikan urutan itu (peristiwa pembunuhan mendahului perintah secara kronologis, tetapi penyembelihan didahulukan dalam susunan ayat). **Hamka** satu-satunya yang meriwayatkan identitas korban dan pembunuh secara rinci (orang kaya yang tidak beranak, dibunuh anak saudaranya karena warisan; mayat diletakkan/dipukul di kubur lalu bangkit memberi kesaksian, lalu qishash) — dengan catatan asy-Syaukani bahwa riwayat-riwayat itu tidak banyak faedahnya. **Kemenag (ringkas)** menyebut korban sebagai "seorang tua yang kaya" dan menekankan sifat Allah Maha Mengetahui yang tampak dan yang tersembunyi. **Al-Mishbah** (sejauh terkutip): menekankan struktur dan munasabah — dua nikmat dan dua kecaman (al-Biqa'i), serta perdebatan satu kisah vs dua kisah (Ibn ʿĀsyūr vs al-Biqa'i) — dan tidak meriwayatkan identitas korban/pembunuh dalam kutipan yang tersedia; uraian langsungnya KOSONG/DRAF. Tentang siapa yang dibunuh: Hamka (riwayat Ubaidah as-Salmani) dan Kemenag tahlili 2:73 ("si Anu dan si Anu", dua anak paman) berbeda jumlah pembunuh — lihat §9 butir 1 (D-06).
- **2:73:** **Hamka** dan **Kemenag (tahlili)** sepakat pada peristiwa harfiahnya (mayat dipukul dengan sebagian sapi, lalu hidup dan menyebut pembunuh, lalu mati kembali dan pembunuh dihukum) — tetapi Hamka kemudian memindahkan bobot penafsirannya ke bacaan rasional Abduh/Rasyid Ridha (qishash = menghidupkan orang mati; Ulangan 21 sebagai dasar hukumnya), sedangkan Kemenag tahlili tetap pada bacaan harfiah dan menambahkan alasan Musa menyuruh orang lain yang memukul (menghindari tuduhan sihir). **Quraish Shihab** (sejauh terkutip): menyajikan kedua bacaan itu berdampingan — bacaan rasional (qishash; Ulangan 21) dan penolakan mayoritas ulama terhadapnya (mayat benar-benar bangkit dan menyebut anak pamannya) — tanpa keputusan yang terbaca pada sesi ini; ekornya yang terbaca langsung menekankan bahwa penutup ayat (*laʿallakum taʿqilūn*) dapat tertuju kepada siapa pun yang tidak mengakui hari kiamat, bukan hanya Yahudi. **Kemenag (ringkas)** satu-satunya yang menarik garis eksplisit ke hari Kebangkitan ("agar kamu mengerti dan percaya akan adanya hari Kebangkitan yang pasti akan terjadi"). Tentang anggota tubuh sapi yang dipukulkan: Hamka mencatat tiga pendapat (ekor, tunjang kaki, lidah) dan menyatakan tidak penting; Kemenag tahlili tidak menyebut anggota tertentu; latar (tesis UINSA dari al-Baghawi): Ibnu Abbas dan mayoritas — pangkal tulang rawan telinga; Mujahid dan Sa'id bin Jubair — pangkal tulang ekor; aḍ-Ḍaḥḥāk — lidah; al-Kalbi dan Ikrimah — paha kanan (D-07). Tentang jumlah pembunuh: Hamka (satu anak saudara) vs Kemenag tahlili ("si Anu dan si Anu", dua anak paman) — lihat §9 butir 1 (D-06).
- **2:74:** ketiga mufasir sepakat pada perbandingan terbaliknya: batu yang keras masih bermanfaat (memancarkan sungai, mengeluarkan air, jatuh karena takut kepada Allah), sedangkan hati mereka tidak memancarkan faedah apa pun — karena itu lebih keras dari batu. **Hamka** menekankan ketidakmampuan pengajaran masuk ke hati yang kesat, ancaman "palu godam azab", dan menarik pelajaran ke masa kini yang paling jauh: masalah fiqh yang diada-adakan (istinja', niat, perempuan berjanggut, ta'liq talak) sebagai cermin kebiasaan banyak bertanya seperti Bani Israil, dengan teladan Umar yang bertanya "pernah kejadian atau tidak?". **Quraish Shihab** paling analitis: definisi *qaswah* (tetap dalam satu keadaan, tidak dapat berubah), *thumma* bukan selang waktu yang lama melainkan penanda kekerasan hati seharusnya sudah sirna sesudah mukjizat itu, perbandingan dengan besi yang dapat luluh, dan pembahasan panjang apakah batu "takut" — dijawab dua arah: segala sesuatu hidup dan bertasbih sesuai kondisinya (17:44), dan ungkapan "rasa" pada benda dimaksudkan agar manusia memperlakukan benda seperti benda hidup; ia menutup dengan hati sebagai tempat rahmat dan kasih sayang, dan hati yang tidak diisi zikir akan membatu. **Kemenag (tahlili)** satu-satunya yang memberi pengecualian eksplisit: di antara hati yang keras membatu itu ada hati yang disinari iman sehingga menjadi lembut (Āli ʿImrān 3:199; at-Taubah 9:99), dan yang menguraikan penutupan hati sebagai dampak perbuatan mereka sendiri (enggan memakai pendengaran, penglihatan, hati) — tetapi juga memuat sisipan saintifik jantung-otak yang panjang dan tidak ada pada kedua mufasir lain. **Kemenag (ringkas)** merumuskan perbandingan itu dalam bahasa cahaya: dari celah hati mereka tidak ada setitik cahaya ketakwaan yang memancar, hati tertutup rapat sehingga tidak ada cahaya Ilahi yang terserap — poin yang hanya ada di versi ringkas. Tentang "takut kepada Allah" pada batu: Hamka membacanya sebagai tunduk sujud; Quraish Shihab menyajikan dua penjelasan (tasbih hakiki vs maksud pedagogis); Kemenag tahlili sebagai patuh kepada kekuasaan Allah — jangan diputuskan satu (D-10).
- **2:75:** ketiga mufasir sepakat pada kerangka: ayat ini menegur harapan kaum mukmin (dan Nabi) agar Yahudi beriman, karena segolongan pemuka mereka telah mendengar kalam Allah lalu mengubahnya sesudah memahaminya, dengan sadar. **Hamka** menekankan kebiasaan tahrif itu sudah berlangsung sejak zaman Musa (dengan rujukan Bilangan 31:16–17 sebagai peringatan Allah kepada Musa menjelang wafatnya) dan menarik kesimpulan tentang Taurat yang ada sekarang bukan lagi Taurat yang ditulis di zaman Musa; ia menekankan unsur sengaja/sadar pada *wa-hum yaʿlamūn* dan motif menjaga martabat. **Quraish Shihab** paling rinci: analisis kata *ṭamaʿ* (mengharap sesuatu yang bukan pada tempatnya/di luar kemampuan merugikan diri sendiri dan orang lain), analisis kata *lakum* (percaya di sini bermakna mengakui — mereka sebenarnya percaya tetapi enggan mengaku karena dengki dan iri hati, sejalan 2:146), penekanan obyektivitas al-Qur'an pada kata *farīq* (segolongan, bukan semua — hanya pemuka yang iri hati), dan penegasan bahwa larangan berharap terlalu banyak bukan perintah berhenti berdakwah (al-Mā'idah 5:19 — menutup dalih di akhirat). **Kemenag (tahlili)** paling ringkas: pendeta Yahudi dahulu mengubah pengertian Taurat bahkan mengganti ayat-ayatnya, terutama tentang kedatangan Nabi Muhammad, dan mengajarkannya kepada keturunan; ia menekankan kedekatan agama Yahudi dengan Islam sebagai alasan besarnya keinginan Nabi dan kaum Muslimin. **Kemenag (ringkas)** menambahkan dua poin yang hanya ada di versi ringkas: watak munafik mereka (beriman di hadapan sahabat, menegur sesama yang menceritakan Taurat tentang Ahmad — merujuk 2:76) dan penegasan bahwa kaum Yahudi pada dasarnya mengakui kenabian Muhammad namun tidak mengimaninya. Tentang tahrif lafaz vs makna: Hamka menyebut "mengubah-ubah ayat atau isi maksud ayat, dan menafsirkannya secara lain"; Kemenag tahlili menyebut "mengubah pengertiannya, bahkan mengganti ayat-ayatnya"; Quraish Shihab menyebut "mendengar firman Allah lalu mereka mengubahnya" tanpa membedakan lafaz dan makna secara terminologis — tidak satu pun dari ketiganya memutuskan tahrif itu semata lafaz atau semata makna; jangan diputuskan satu (D-11).

### §5.9 — Topik sensitif: pluralitas pendapat berlabel sumber

**1. Siapa yang dibunuh dan berapa pembunuhnya (2:72–73).**
- *Hamka* (riwayat Ubaidah as-Salmani via Abd bin Humaid, Ibnu Jarir,
  Ibnul Mundzir, Ibnu Abi Hatim, al-Baihaqi): korban seorang laki-laki
  kaya dari Bani Israil yang mandul/tidak beranak dan berharta banyak;
  **satu** pembunuh — anak saudaranya (keponakannya), yang mengharapkan
  warisan; mayat diletakkan di depan pintu orang lain lalu dituduhkan
  kepada mereka (versi tesis UINSA dari riwayat yang sama: jasad
  diletakkan di depan pintu kota, lalu para keponakan menuntut denda).
  Setelah kesaksian mayat, anak saudaranya ditangkap dan di-qishash.
- *Kemenag (tahlili) 2:73:* mayat berkata, "Saya dibunuh oleh si Anu
  dan si Anu" — **dua** pembunuh, keduanya anak paman korban; keduanya
  ditangkap dan dibunuh.
- *Latar (Tafsir al-Jalalayn, dikutip ibnothman.com):* mayat dipukul
  dengan lidah atau pangkal ekor sapi, lalu hidup dan berkata,
  "Qatalanī fulān wa-fulān li-ibnay ʿammih" — "Fulan dan Fulan
  membunuhku, dua anak pamanku" — lalu mati kembali; keduanya diharamkan
  dari warisan dan dibunuh.
- *Latar (tesis UINSA dari al-Baghawi/al-Khazin):* versi Ṭanṭāwī
  Jawharī — orang saleh menitipkan anak sapi untuk putranya yang
  berbakti kepada ibunya; sapi itu dijual dengan harga emas sepenuh
  kulitnya; korban seorang tua kaya tanpa anak, dibunuh anak-anak
  saudaranya (jamak) karena warisan.
- Jangan diputuskan satu jumlah atau satu nama (D-06). Yang disepakati
  semua sumber: motifnya warisan, dan mayat memberi kesaksian lalu
  pembunuh dihukum.

**2. Anggota tubuh sapi mana yang dipukulkan (2:73).**
- *Hamka:* ekor, tunjang kaki, atau lidah — "yang mana yang benar,
  tidaklah penting".
- *Kemenag (tahlili):* tidak menyebut anggota tertentu ("sebagian
  anggota tubuh sapi").
- *Al-Mishbah* (sekunder, via tesis): al-Biqa'i — bukti satu kisah
  ialah tidak disebutkannya anggota badan yang dipukulkan.
- *Latar (tesis UINSA dari al-Baghawi):* Ibnu Abbas dan mayoritas —
  pangkal tulang rawan telinga; Mujahid dan Sa'id bin Jubair — pangkal
  tulang ekor; aḍ-Ḍaḥḥāk — lidah; al-Kalbi dan Ikrimah — paha kanan.
- Jangan diputuskan satu (D-07).

**3. "Menghidupkan orang mati" harfiah vs qishash-rasional (2:73).**
- *Hamka:* menyajikan keduanya — riwayat harfiah (mayat bangkit,
  memberi kesaksian, lalu qishash) dan bacaan Abduh/Rasyid Ridha
  (qishash = menghidupkan orang mati; Ulangan 21 sebagai dasar hukum;
  2:179) — dengan penekanan pada bacaan kedua sebagai penjelasan
  "bagaimana cara menafsirkan ayat ini" menurut jalan pikiran Abduh.
- *Quraish Shihab* (sekunder, via tesis): menyajikan bacaan rasional
  (qishash; Ulangan 21; kesinambungan hidup masyarakat) dan mencatat
  mayoritas ulama menolaknya — mayoritas berpendapat mayat benar-benar
  bangkit dan menyebut anak pamannya. Keputusan Quraish Shihab sendiri
  tidak terbaca pada sesi ini (D-03).
- *Kemenag (tahlili):* harfiah — mayat dipukul, berdiri, urat lehernya
  mengucurkan darah, menyebut pembunuh, lalu mati kembali.
- *Kemenag (ringkas):* harfiah, dengan garis ke hari Kebangkitan.
- Jangan diputuskan satu (D-08).

**4. "Sekarang engkau datang dengan kebenaran" (2:71) — keraguan
terhadap kenabian Musa?**
- *Hamka:* barulah mereka percaya Musa sungguh-sungguh nabi yang
  diutus Allah membawa kebenaran.
- *Quraish Shihab:* jawaban mereka memberi kesan bahwa sebelum ini
  mereka meragukan kebenaran Nabi Musa.
- *Kemenag (tahlili):* "sekarang barulah jelas buat mereka" — tanpa
  penilaian tentang keraguan sebelumnya.
- Jangan diputuskan satu nuansa (D-09).

**5. Batu yang "takut kepada Allah" (2:74) — hakiki atau kiasan?**
- *Hamka:* batu runtuh karena takutnya kepada Allah dan tunduk sujud
  kepada Tuhan — dibaca sebagai ketundukan.
- *Quraish Shihab:* dua penjelasan — (a) segala sesuatu hidup dan
  bertasbih sesuai kondisinya (17:44), jadi batu "mengerti" dan takut
  dengan cara yang tidak kita ketahui; (b) ungkapan "rasa" pada benda
  dimaksudkan agar manusia memperlakukan benda seperti benda hidup.
- *Kemenag (tahlili):* batu jatuh dari gunung karena patuh kepada
  kekuasaan Allah.
- *Kemenag (ringkas):* batu meluncur jatuh karena tunduk dan takut
  kepada azab Allah.
- Jangan diputuskan satu (D-10).

**6. Tahrif 2:75 — lafaz, makna, atau keduanya?**
- *Hamka:* mengubah-ubah ayat atau isi maksud ayat, dan menafsirkannya
  secara lain — sudah menjadi kebiasaan sejak zaman Musa; yang berat
  mereka ubah dengan sengaja; motif menjaga martabat.
- *Quraish Shihab:* mendengar firman Allah lalu mengubahnya setelah
  memahaminya, sedang mereka mengetahui — dosa berganda; hanya
  segolongan pemuka yang iri hati, bukan semua; mereka sebenarnya percaya
  tetapi enggan mengaku karena dengki dan iri hati.
- *Kemenag (tahlili):* pendeta Yahudi dahulu mempelajari Taurat dan
  memahaminya, kemudian mengubah pengertiannya, bahkan mengganti
  ayat-ayatnya dengan sengaja, terutama tentang kedatangan Nabi Muhammad;
  ajaran yang diputarbalikkan itu diajarkan kepada keturunan.
- *Kemenag (ringkas):* mengubah Taurat setelah memahaminya dan
  menafsirkannya sekehendak hati; ditambah watak munafik (2:76).
- *Latar (bukan ketiga tafsir):* pendapat Ibnu Abbas (dikutip
  sunnah.me, sekunder) — *farīq* di sini ialah 70 orang yang dipilih
  Musa untuk naik ke Bukit Tur dan mendengar langsung kalam Allah;
  pendapat as-Sa'di (dikutip sunnah.me, sekunder) — mereka mendengar
  Taurat, memahaminya, lalu sengaja mengubah makna-maknanya.
- Jangan diputuskan satu (D-11, D-13).

**7. Satu kisah atau dua kisah (2:67–74)?**
- *Quraish Shihab* (sekunder, via tesis): mengutip Ibn ʿĀsyūr — dua
  kisah (67–71 dan 72–74), bukti: masing-masing dibuka *wa-idh*;
  mengutip al-Biqa'i — satu kisah, bukti: ḍamīr *hā* pada *bi-baʿḍihā*
  kembali pada *baqarah* dan anggota badan tidak disebutkan.
- *Kemenag (tahlili):* ayat 67–71 satu kesatuan; ayat 72 terletak di
  depan ayat 67 secara kronologis — implisit satu kisah dengan urutan
  yang dibalik.
- *Hamka:* tidak membahas soal satu/dua kisah; ia menjelaskan 2:72
  sebagai "sebab-sebab perintah menyembelih lembu betina" — implisit
  satu kisah.
- Jangan diputuskan satu (D-03).

### §5.10 — Asbabun nuzul

- **2:71, 2:72, 2:73, 2:74 — tidak ada asbabun nuzul.** Tidak satu pun
  dari ketiga tafsir yang dibaca menyebutkan sebab turun untuk keempat
  ayat ini. Kisah sapi dan pembunuhan misterius adalah qiṣaṣ (kisah
  umat terdahulu), bukan sebab turun. Catatan Hamka bahwa "sekaranglah
  barulah dijelaskan sebab-sebab perintah menyembelih lembu betina itu"
  (2:72) adalah sebab kisah (*sabab al-qiṣṣah*), bukan asbabun nuzul
  ayat — jangan disajikan sebagai sebab turun (D-12).
- **2:75 — bukan asbabun nuzul teknis.** Hamka menyebut ayat ini
  diperingatkan kepada Nabi dan sahabat yang hidup ketika ayat
  diturunkan dan sangat mengharap Yahudi berbondong masuk Islam; itu
  konteks turunnya ayat, bukan riwayat asbab dengan sanad. Kemenag
  (ringkas) menulis "ayat ini turun untuk menegaskan bahwa kaum Yahudi
  pada dasarnya mengakui kenabian Muhammad, namun mereka tidak
  mengimaninya" — kalimat "ayat ini turun" di sini adalah penjelasan
  maksud, bukan kutipan riwayat asbab; statusnya DRAF sampai dicek ke
  kitab asbabun nuzul primer (D-12).
- **Urutan turun:** tidak ada klaim urutan turun dalam berkas ini.

## §6 — Qiraat (seluruh lapisan selain Ḥafṣ berstatus DRAF, tanpa tabel varian)

**Prinsip (sesuai standar):** semua lapisan qiraat selain Ḥafṣ adalah DRAF.
Daftar ini hanya lokus wajib-periksa ke sumber primer — **bukan tabel varian**.
Tidak ada bacaan alternatif yang dicatat di sini dari ingatan atau agregator.
Sumber primer wajib-periksa: Ibn Mujāhid, *Kitāb al-Sabʿah*; al-Dānī,
*al-Taysīr*; al-Syāṭibī, *al-Syāṭibiyyah*; Ibn al-Jazarī, *al-Nasyr* dan
*al-Ṭayyibah*; mushaf Warsy dan Qālūn cetak. Lokus disusun per ayat mengikuti
urutan teks.

Seluruh lapisan qirā'āt selain Ḥafṣ berstatus DRAF. Daftar lokus di bawah ini
adalah tempat yang wajib diperiksa ke sumber primer, **bukan** daftar varian
— tidak ada satu pun varian yang diklaim pada giliran ini:

- Hamzah dan madd: *qultum / qataltum* (2:72 — hamzah dan huruf kedua yang
  membedakan *q-w-l* dari *q-t-l*); *qāla / yaqūlu* (2:71); *al-ān* (madd,
  hamzah); *ji'ta* (hamzah); *āyātihī* (hamzah, madd, 2:73); *al-mawtā*
  (madd, alif maqṣūrah); *kalām* (madd, 2:75); *yu'minū* (hamzah, 2:75).
- *yā mūsā* tidak ada pada rentang ini; *baqarah* (tanwīn, tā' marbūṭah,
  2:71); *dhalūl* (madd); *tuthīru / tasqī* (muḍāriʿ, 2:71); *musallamah*
  (tasydīd, bentuk II); *shiyah* (hamzah, 2:71); *faddāra'tum* (iddighām
  tā' ke dāl, bentuk VI, 2:72); *iḍribūhu* (hamzah waṣl, perintah, 2:73);
  *yuḥyī* (rasm tanpa yā' akhir, 2:73); *qasat / qulūbukum* (2:74);
  *al-ḥijārah* (alif maqṣūrah? tidak — jamak *ḥajar*); *al-anhār* (madd);
  *al-mā'* (maddah, hamzah); *yahbiṭu* (bentuk I, 2:74); *bi-ghāfilin*
  (madd); *taʿmalūn* vs *yaʿmalūn* (2:74 — qiraat *yaʿmalūn* dicatat
  *Tafsir al-Jalalayn*, iltifat dari khitab; tafsir D-16); *afa-taṭmaʿūna*
  (hamzah istifhām + fā', 2:75); *yasmaʿūna kalām Allāh* (2:75);
  *yuḥarrifūnahū* (bentuk II, ḍamīr *hū* — ṣilah?); *ʿaqalūhū* (ḍamīr *hū*);
  *yaʿlamūna* (2:75).
- Hā' ḍamīr — ṣilah?: *fīhā* (2:71, 2:72); *āyātihī* (2:73);
  *yuḥarrifūnahū* (2:75); *ʿaqalūhū* (2:75); *rabbihim* tidak ada pada
  rentang ini.

## §7 — Daftar butir DRAF bernomor (validasi manusia sebelum publikasi)

**Cara baca:** setiap butir harus diubah menjadi DITELAAH lalu TERVALIDASI
oleh manusia (dengan sumber yang dicatat) sebelum tampil sebagai rujukan.
Selama berstatus DRAF, butir itu tidak boleh dikutip sebagai data final.
Penomoran mengikuti pemetaan dossier sebelumnya: D-01–D-13 standar
(sejajar dossier 2:1–5), D-14 pemenggalan waqf, D-15 i'rāb penentu makna,
D-16–D-20 topik tafsir khusus perikop ini, D-21–D-48 tambahan spesifik
bagian ini dan dari rekonsiliasi koordinator.

### D-01 — Encoding Arab: tatweel 1× pada rentang ini; dagger alif dan alif waslah berbeda posisi dengan Bimas
Hitungan programatis dari berkas Tanzil asli: tatweel **1×** (2:71 *al-ān* saja)
— deret antar-rentang kini 0× (2:26–30) / 4× (2:31–35) / 1× (2:36–40) /
1× (2:41–45) / 1× (2:46–50) / 0× (2:51–55) / 0× (2:56–60) / 5× (2:61–65) /
0× (2:66–70) / **1× (2:71–75)** — distribusi tidak merata, jangan
digeneralisasi. Dagger alif 10, alif waslah 16, maddah U+0653 1, mīm kecil iqlab
U+06E2 ×2, nol kecil 3, ṣilah yā' kecil U+06E6 ×1, ṣilah waw kecil U+06E5 ×2,
hamzah atas U+0654 ×2, alif maqṣūrah 4, waqf U+06D6 ×1 + U+06D7 ×1 + U+06DA ×6,
rub' ×1. Bimas berbeda: alif waslah **0** di semua ayat (diganti alif biasa),
tatweel Bimas 2:71 ×1 (sama dengan Tanzil), *yuḥyī* Bimas dengan yā' (2:73) vs
Tanzil tanpa yā' akhir. Lokus rawan: *al-ān* (tatweel + hamzah, 2:71);
*faddāra'tum* (dua dagger alif, 2:72); *yuḥyī* (rasm tanpa yā', 2:73);
*al-mā'* (maddah, 2:74); *min baʿdi* ×2 (mīm kecil iqlab, 2:74/2:75);
*innahū* dan *yuḥarrifūnahū* (ṣilah waw kecil, 2:71/2:75); *āyātihī* (ṣilah yā'
kecil, 2:73). **Yang harus dilakukan:** bandingkan hitungan ini dengan Mushaf
Madinah cetak; tetapkan satu teks sumber; larang normalisasi diam-diam; catat
hasil hitungan ini berdampingan dengan hitungan rentang sebelumnya sebagai bukti
ketidakmerataan, bukan sebagai pola.

### D-02 — Rasm 'Utsmānī vs imla'i: pilihan standar tampilan belum diputuskan
Seperti pada 2:1–5 s.d. 2:66–70, pilihan ini belum diputuskan di lab — dan
keputusan 2:1–5 harus dipakai konsisten di sini. Pada 2:71–75 perbedaannya nyata:
Bimas menulis *lā shiyata* menyatu (2:71); Bimas menulis *yuḥyī* dengan yā'
(2:73) vs Tanzil يُحْىِ tanpa yā' akhir (M-12); Bimas 0 alif waslah vs Tanzil 16;
Bimas memakai ۗ untuk semua waqfnya. Bila prototipe menampilkan rasm 'Utsmānī di
kartu ayat tetapi imla'i di keping kata / panel detail (atau sebaliknya),
pengguna akan mengira ada dua kata yang berbeda. **Yang harus dilakukan:**
putuskan satu standar (atau dua lapisan berlabel) yang sama dengan 2:1–5; daftar
semua kata 2:71–75 yang ejaannya berbeda antara kedua rasm dari berkas Tanzil
dan laman Bimas, bukan dari ingatan.

### D-03 — Tanda waqf antar mushaf berbeda codepoint-nya; mana yang ditampilkan belum diputuskan
Inventarisasi sudah dilakukan pada giliran ini (lihat D-27): posisi waqf Tanzil
dan Bimas **sepakat hanya pada 2:75 (0/0), BERBEDA pada 2:71, 2:72, 2:73, dan
2:74** — Bimas menambah waqf pada 2:71 (sesudah *al-ḥarth*) dan 2:72 (akhir
ayat), menghilangkan waqf Tanzil pada 2:71 (sesudah *bi-al-ḥaqq*), dan mengubah
tanda ۚ→ۗ / ۖ→ۗ. Codepoint-nya juga berbeda: Tanzil memakai ۖ (U+06D6) ×1,
ۗ (U+06D7) ×1, dan ۚ (U+06DA) ×6; Bimas memakai ۗ (U+06D7) ×7 dan ۚ (U+06DA)
×1. Tanda waqf bukan hiasan — ia memengaruhi pemenggalan perintah 2:73 dan
pemenggalan tiga klausa batu 2:74; lihat D-14. 'Ain kecil U+08D6 di akhir 2:71
(Bimas) bukan tanda waqf — lihat D-35. **Yang harus dilakukan:** putuskan
lapisan tampilan; bila keterangan waqf dicantumkan, rujuk kitab waqf; nyatakan
status tiap tanda yang hanya ada di satu mushaf; pisahkan penanda rub' dan
penanda 'ain kecil dari tanda waqf dalam tampilan.

### D-04 — Konsistensi transliterasi: satu sistem Kemenag SKB 1987, jangan campur — kesalahan "qultum" 2:72 TERKONFIRMASI; gaya QAC vs SKB terbelah
Sistem Kemenag (SKB No. 158/1987 dan No. 0543b/U/1987) memakai Ṡ, Ż, Ṣ, Ḍ, Ṭ,
Ẓ, sy, kh, ', ', ā/ī/ū. Transliterasi Bimas 2:71–75 sudah diambil langsung dari
laman Bimas (lihat "Teks acuan") — tetapi tetap DRAF sampai dicocokkan ke PDF
LPMQ 2019. **(a) Kesalahan pada laman Bimas: "Wa iż qultum" (2:72) —
TERKONFIRMASI sesi ini dari HTML mentah laman** (blok render + payload RSC
JSON); Arabnya قَتَلْتُمْ (*qataltum*); "qataltum" 0× di seluruh laman;
kesalahan khusus 2:72 (2:55 dan 2:61 memang *qultum*). Transliterasi yang benar
menurut Arab Bimas sendiri adalah "qataltum" — dan jangan jadikan "qultum"
dasar akar q-w-l untuk قَتَلْتُمْ. **(b)** Elisi antar-kata ("baqaratul lā",
"qālul-'āna" 2:71; "Faqulnaḍribūhu" 2:73); *afatatmaʿūn* ditulis dua kata ("Afa
taṭma‘ūna", 2:75). **(c) Gaya transliterasi tabel anotasi terbelah (M-06):**
anotasi 2:71–75 memakai gaya QAC (*yuḥ'yī*, *l-āna*), anotasi 2:66–70 memakai
SKB 1987 (*yuḥyī*, *al-āna*), mengikuti contoh anotasi 2:61–65. Standar §2
mengunci SKB 1987 untuk transliterasi. **Yang harus dilakukan:** audit tiap kata
2:71–75 terhadap tabel SKB 1987 dan cetakan LPMQ 2019; tetapkan bentuk baku;
putuskan perangkaian antar-kata yang tidak konsisten; **putuskan satu gaya
untuk semua tabel anotasi prototipe (rekomendasi validasi: SKB 1987 sesuai
standar §2; kolom gaya QAC bila dipertahankan harus diberi label eksplisit
"bukan SKB 1987")**; jangan campur dengan sistem QAC/Quran.com (termasuk
*wa-idh* QAC untuk 2:72 vs *wa iż* Bimas).

### D-05 — Edisi terjemahan: Kemenag 2019 vs pra-2019 vs redaksi ketiga (Quran.com resource 33) — ketiganya terbukti beredar untuk rentang ini
Bacaan langsung Bimas (2019) berbeda dari Quran.com API resource 33 pada
**kelima ayat, tetapi pada 2:73 perbedaannya hanya "Lalu," vs "Lalu"** (koma) —
redaksi 2:73 paling dekat antara 2019 dan resource 33, seperti 2:63 pada rentang
sebelumnya (D-36). Pola sistematis resource 33 (pembuka "Dan", "nyaris" vs
"hampir saja", "tidak belang" vs "tanpa belang", "tuduh-menuduh" vs "saling
tuduh", "segolongan dari mereka" vs "segolongan mereka") berlaku sebagai alat
uji di sini. Untuk bahasa Inggris, Saheeh International (resource 20) diambil
lengkap menurut tim teks; ejaan nama ("Saheeh" vs "Sahih") dan edisi/revisinya
belum terverifikasi; kurung siku Saheeh pada 2:73 dan 2:75 hanya ada di
Quran.com — periksa ke cetakan Saheeh apakah itu bagian dari terjemahan atau
tambahan Quran.com. **Catatan sesi ini:** silang-cek Saheeh dan saksi pra-2019
melawan AlQuranCloud **tidak dapat diverifikasi ulang** karena AlQuranCloud
tidak terjangkau (D-41). **Yang harus dilakukan:** verifikasi tiap ayat terhadap
cetakan/PDF resmi Kemenag 2019; verifikasi Saheeh International langsung ke
quran.com/cetakan; tetapkan ejaan dan edisi Saheeh International; jangan salin
terjemahan dari agregator; **jangan sebut Quran.com resource 33 sebagai "2019"**.

### D-06 — Konvensi pencatatan akar: 48 akar, 47 TERVALIDASI + Allāh DRAF; 2 lokus morfologi diperiksa langsung sesi ini
Hitungan token final: 101 token = 61 berkonten berakar + 40 fungsi tanpa akar +
0 nama diri. Daftar akar (§F berkas anotasi): **48 akar berbeda, 50 lema; 47
TERVALIDASI + 1 DRAF (a-l-h, 5 lokus)** — hitungan ulang dari tabel tim anotasi
cocok (48 baris, 47 TERVALIDASI + 1 DRAF). Dua lokus diperiksa langsung sesi ini
via `wordmorphology.jsp` (D-32): d-r-ʾ (2:72:4) dan w-sh-y (2:71:15) — cocok.
Selebihnya diterima sebagai klaim tim anotasi (ke-61 halaman morfologi dibuka
dengan HTTP 200 menurut tim anotasi). Perhatian: *wa-idh* (2:72:1) dan *l-āna*
(2:71:18) dihitung fungsi tanpa akar (M-04) — keduanya ẓarf zamān tanpa akar
pada halaman word-by-word QAC; bila validasi manusia memutuskan *idh* berakar,
hitungan fungsi berubah (40 → 39) dan total token tetap 101. Dua akar berlema
ganda (M-08): kh-r-j (*akhraja* bentuk IV / *kharaja* bentuk I) dan q-s-w
(*qasā* fiʿil / *qaswah* nomina) — bila tim dossier menghitung lema per akar
(satu lema per akar), hitungan lema menjadi 48; total token dan akar tidak
berubah. *Al-ṭūr*/*al-sabt* bukan pada rentang ini; tidak ada nama diri pada
rentang ini (M-13) — bila validasi manusia memutuskan *Allāh* sebagai nama diri,
hitungan berubah menjadi 56 berkonten, 40 fungsi, 5 nama diri, dan 47 akar
(tanpa a-l-h); total token tetap 101. **Yang harus dilakukan:** tetapkan konvensi
akar (sama dengan 2:1–5); catat *Allāh* sebagai DRAF warisan; verifikasi tiap
akar kandidat ke halaman morfologi QAC (`wordmorphology.jsp`, bukan
`morphology.jsp` — lihat D-39) dan kamus (*Lisān al-'Arab* dan sejenisnya)
sebelum dinyatakan TERVALIDASI; putuskan status *idh*/*al-āna* dan konvensi
*Allāh* (berkonten DRAF vs nama diri) bersama D-25 dan D-45.

### D-07 — Nomor jilid / juz / halaman tafsir belum terverifikasi
Seperti pada 2:1–5 s.d. 2:66–70, ringkasan perbandingan tafsir (Hamka *Al-Azhar*,
Quraish Shihab *Al-Mishbah*, Kemenag *Al-Qur'an dan Tafsirnya*) boleh disusun
sebagai parafrase, tetapi nomor jilid/halaman persis untuk 2:71–75 belum
terverifikasi ke kitab fisik/edisi cetak yang dirujuk. Tanpa itu, kutipan akademik
dari prototipe tidak dapat dilacak. Selain itu Kemenag beredar dalam dua bentuk —
tahlili (uraian panjang, acuan utama) dan ringkas/wajiz (uraian pendek) — dan bila
suatu poin hanya ada di versi ringkas, hal itu harus dinyatakan. Rincian dari
berkas tafsir: Hamka dari reproduksi daring (Tajdeed.id, blog harisgudangilmu,
blog pencerahiman) tanpa nomor jilid/halaman cetak (tafsir D-01); Al-Mishbah dari
pemindaian Jilid 1 (Lentera Hati, 2002; hlm. cetak 224–227, 235–237 untuk 2:71
dan 2:75; 2:72–73 dari tesis UINSA, hlm. 224, 227–231, 233–234 — tafsir D-02,
D-03); Kemenag tahlili dari aplikita.com, belum diverifikasi ke
quran.kemenag.go.id (tafsir D-04); Kemenag ringkas dari tafsir.niadi.net, label
belum dicocokkan ke edisi resmi (tafsir D-05). **Yang harus dilakukan:** untuk
tiap ringkasan ayat 71–75, catat edisi cetak, jilid/juz, dan halaman persis setelah
memeriksa kitab fisik; bila belum diperiksa, tampilkan label DRAF pada ringkasan
itu; nyatakan tahlili vs ringkas untuk tiap poin Kemenag; jangan isi kekosongan
Hamka atau Quraish Shihab dari tafsir lain bila kosong.

### D-08 — Klaim urutan turun dan asbabun nuzul QS 2:71–75 hanya dari sumber sekunder — dan tidak ditemukan riwayat asbab per-ayat yang terverifikasi
Klaim urutan turun yang sama seperti pada 2:1–5 s.d. 2:66–70 berlaku di sini:
angka "revelation order 87" untuk Al-Baqarah muncul di banyak daftar sekunder
yang saling bersesuaian — semuanya sekunder, dan angka itu berlaku per surah,
bukan per ayat. Untuk asbabun nuzul, **tidak ditemukan riwayat asbab per-ayat
yang terverifikasi untuk 2:71–75 dalam ketiga tafsir yang dibaca** (berkas
tafsir §10). Yang wajib dibedakan: 2:71–74 mengisahkan sapi, pembunuhan, dan
kerasnya hati — itu **qiṣaṣ (kisah)**, bukan sebab turunnya ayat; konteks Madinah
pada 2:75 (harapan sahabat agar Yahudi masuk Islam) adalah konteks, bukan
riwayat asbab; kalimat "ayat ini turun" pada Kemenag ringkas 2:75 adalah
penjelasan maksud, bukan kutipan riwayat asbab (tafsir D-12). **Yang harus
dilakukan:** tampilkan klaim urutan turun / asbab hanya dengan rujukan 'ulūm
al-Qur'ān spesifik (mis. *al-Itqān*, *al-Burhān*, *Asbāb al-Nuzūl* al-Wāḥidī
dan *Lubāb al-Nuqūl* al-Suyūṭī, dengan pemeriksaan sanad dan status riwayat);
bila hanya ada sumber sekunder, labeli DRAF atau jangan tampilkan. Jangan
tempelkan asbab ayat lain ke 2:71–75; jangan sajikan kisah sapi/pembunuhan
sebagai asbab.

### D-09 — Topik tafsir khusus perikop ini: sifat terakhir sapi (2:71), pembunuhan misterius (2:72), penghidupan orang mati (2:73), hati keras seperti batu (2:74), tahrif sesudah memahami (2:75) — jangan diputuskan oleh draf AI
Lima simpul pada perikop ini rawan disajikan secara keliru bila hanya
diterjemahkan harfiah atau bila satu pendapat disajikan sebagai "makna ayat".
(1) *Qāla innahū yaqūlu innahā baqaratun lā dhalūlun tuthīr al-arḍa wa-lā tasqī
al-ḥartha musallamatun lā shiyata fīhā* (2:71) — apa kelima sifat terakhir itu
(*dhalūl, tuthīr, tasqī, musallamah, lā shiyah*); apa "sekarang engkau datang
dengan kebenaran" — keraguan terhadap kenabian Musa sebelumnya? Lihat D-16.
(2) *Wa-idh qataltum nafsan faddāra'tum fīhā* (2:72) — siapa yang dibunuh dan
berapa pembunuhnya (satu anak saudara vs dua anak paman)? Lihat D-17. (3)
*Fa-qulnā iḍribūhu bi-baʿḍihā kadhālika yuḥyī Allāh al-mawtā* (2:73) — anggota
tubuh sapi mana yang dipukulkan; "menghidupkan orang mati" harfiah vs
qishash-rasional (Abduh/Rasyid Ridha; 2:179)? Lihat D-18. (4) *Thumma qasat
qulūbukum fa-hiya kal-ḥijārah aw ashaddu qaswah* (2:74) — batu yang "takut
kepada Allah" hakiki vs tunduk pada hukum alam? Lihat D-19. (5)
*Afa-taṭmaʿūna an yu'minū lakum wa-qad kāna farīqun minhum yasmaʿūna kalām
Allāh thumma yuḥarrifūnahū min baʿdi mā ʿaqalūh* (2:75) — tahrif lafaz,
makna, atau keduanya? Siapa *farīq* itu? Lihat D-20. **Yang harus dilakukan:**
sajikan kelima simpul itu sebagai pendapat-pendapat berlabel nama tafsirnya;
pisahkan terjemahan harfiah dari pembahasan tafsir; jangan tulis satu
identifikasi sebagai "arti kata"; jangan jadikan 2:73 dalil tunggal tentang
qishash atau 2:75 dalil tunggal tentang tahrif tanpa rujukan dan label sebagai
topik lanjutan.

### D-10 — Qirā'āt selain Ḥafṣ belum diperiksa (seluruh lapisan DRAF)
Sama seperti pada 2:1–5 s.d. 2:66–70: seluruh lapisan qirā'āt selain Ḥafṣ
berstatus DRAF sampai ditelaah ke sumber qirā'āt primer. Pencarian giliran ini
tidak menghasilkan daftar varian yang dapat diverifikasi ke sumber primer — yang
ditemukan hanya teks Ḥafṣ (Tanzil, Quran.com API, Bimas) dan terjemahan. Karena
itu lab **tidak** menyajikan tabel varian untuk 2:71–75 pada tahap ini (lihat
bagian (3)). Satu lokus yang dicatat tim tafsir dari *Tafsir al-Jalalayn* (via
tafsir.niadi.net): ada qiraat dengan *yaʿmalūn* ("yang mereka kerjakan") pada
2:74, sehingga terjadi iltifat dari khitab — hanya lokus wajib-periksa, bukan
klaim varian (tafsir D-16). **Yang harus dilakukan:** telaah tiap lokus bagian
(3) ke sumber primer (*Kitāb al-Sab'ah*, *al-Taysīr*, *al-Syāṭibiyyah*,
*al-Nasyr*, *al-Ṭayyibah*, mushaf Warsy/Qālūn) sebelum satu pun varian
ditampilkan.

### D-11 — Penomoran, basmalah, dan statistik prototipe: sebagian terverifikasi, sebagian belum terkunci
Halaman Mushaf Madinah hlm. 11 untuk kelima ayat (Quran.com `by_key` dan
`by_page/11` = 2:70–2:76; AlQuranCloud sepakat menurut tim teks) — DRAF sampai
cek cetak (T-04). Rukuk 9 = 2:62–2:71 dan rukuk 10 bermula 2:72 — TERKONFIRMASI
(Quran.com + Bimas 'ain; T-05, D-35). Rub' 1 hizb 2 dibuka di 2:75 —
TERKONFIRMASI (Tanzil ۞ + Quran.com `hizb_number` + Bimas ۞; T-06). Basmalah
bukan ayat bernomor di Al-Baqarah. Halaman word-by-word QAC berpasangan (M-03):
`verse=71` memuat 2:71–2:72, `verse=74` memuat 2:74–2:75 — tim yang membuka
tautan 2:72/2:75 harus menggulir ke ayat kedua pada halaman itu; bukan kesalahan
hitungan. Lompatan nomor id Quran.com API (M-10) bersesuaian dengan token
penanda waqf, bukan selisih segmentasi. Label QAC untuk *wa* pada *wa-idh*
berbeda antar-ayat (CONJ di 2:72:1 vs REM di 2:63:1 — M-09) dan *fa-* pada
*fa-iddāratum* sebagai RSLT (M-11) — perlu pemeriksaan kitab i'rāb, lihat D-15.
**Yang harus dilakukan:** verifikasi halaman mushaf ke cetakan; kunci penomoran
rukuk/rub' di prototipe (rukuk 9 = 2:62–2:71, rub' baru di 2:75); jangan
tampilkan klaim "kemunculan pertama" tanpa label DRAF (D-12).

### D-12 — Makna kata kunci yang sarat tafsir jangan disajikan sebagai makna leksikal
*Musallamah* (2:71:13): 2019 "sehat" vs lama "tidak bercacat" vs Saheeh "one
free from fault" (T-17) — pemetaan kata-per-kata diserahkan ke tim morfologi/
tafsir. *Lā shiyata fīhā*: 2019 "tanpa belang" vs varian B "tidak belang" vs lama
"tidak ada belangnya". *Faddāra'tum* (2:72:4): "saling tuduh" (2019) vs
"tuduh-menuduh" (varian B) vs "saling tuduh menuduh" (lama) — bentuk VI
menandai perbuatan resiprokal. *Kadhālika yuḥyī Allāh al-mawtā* (2:73): frasa
kunci yang unik — jangan jadikan terjemahan harfiahnya sebagai keputusan
tafsir (lihat D-18). *Ṭamaʿ* dan *lakum* (2:75): Quraish Shihab menganalisis
*ṭamaʿ* sebagai harapan di luar kemampuan dan *lakum* yang menjadikan *yu'minū*
bermakna "mengakui" — analisis kata, bukan terjemahan harfiah. Klaim
"kemunculan pertama" (M-07): 13 akar (14 lema) tingkat akar + 5 lema baru yang
akarnya sudah muncul — mengikuti konkordansi QAC, disilang-cek terhadap seluruh
dossier 2:1–65 dan anotasi 2:66–70; belum disilang-cek ke konkordansi independen;
DRAF bila dipakai di prototipe. **Yang harus dilakukan:** pisahkan makna leksikal
dari identifikasi tafsir berlabel nama tafsirnya; verifikasi klaim kemunculan
pertama ke konkordansi independen sebelum tampil sebagai data final.

### D-13 — Glosarium Indonesia belum diputuskan (sapi pingitan/pilihan, sehat/tidak bercacat, saling tuduh, menghidupkan, keras hati, mengubah/memutarbalikkan)
Seperti pada 2:61–65, glosarium Indonesia (mengikuti Kemenag 2019 dan KBBI)
belum diputuskan untuk kata-kata perikop ini: *musallamah* ("sehat" vs "tidak
bercacat"), *lā shiyata fīhā* ("tanpa belang" vs "tidak belang" vs "tidak ada
belangnya"), *faddāra'tum* ("saling tuduh" vs "tuduh-menuduh"), *yuḥyī al-mawtā*
("menghidupkan orang yang telah mati"), *qasat qulūbukum* ("hatimu menjadi
keras"), *yuḥarrifūnahū* ("mengubahnya" vs "memutarbalikkannya"). **Yang harus
dilakukan:** tetapkan satu padanan baku per kata kunci (mengikuti Kemenag 2019
dan KBBI), catat varian redaksi lain sebagai varian, bukan sebagai baku;
sinkronkan dengan D-23.

### D-14 — Pemenggalan waqf yang memengaruhi makna
Waqf Tanzil pada rentang ini: 2:71 ۚ ×2, 2:72 ۖ ×1, 2:73 ۚ ×1, 2:74 ۚ ×3 +
ۗ ×1, 2:75 ×0. Waqf Bimas berbeda posisi/tanda pada 4 dari 5 ayat (D-27).
Pemenggalan yang terdampak: perintah 2:73 (*iḍribūhu bi-baʿḍihā* — waqf sesudah
*bi-baʿḍihā* memisahkan perintah dari penjelasan *kadhālika yuḥyī…*); tiga
klausa batu 2:74 (waqf sesudah *qaswah*, *al-anhār*, *al-mā'* memisahkan ketiga
keadaan batu satu dari yang lain, dan waqf sesudah *min khashyati Allāh*
memisahkan ketiganya dari penutup *wa-mā Allāhu bi-ghāfilin…*); 2:71 (waqf
sesudah *fīhā* dan sesudah *bi-al-ḥaqq* memisahkan sifat-sifat sapi dari
tanggapan "sekarang engkau datang dengan kebenaran" dan dari penyembelihan).
**Yang harus dilakukan:** rujuk kitab waqf untuk keterangan tiap tanda; putuskan
lapisan tampilan (D-03); jangan jadikan pemenggalan salah satu mushaf sebagai
pemenggalan makna tanpa saksi kitab waqf.

### D-15 — I'rāb penentu makna belum diperiksa ke kitab i'rāb
Butir-butir dari tim anotasi yang memengaruhi makna dan belum diperiksa ke kitab
i'rāb: (a) *lā shiyata fīhā* (2:71:14–16) — *lā* nāfiyah li-l-jins yang beramal
seperti *inna* menurut label QAC (M-05); bila kitab i'rāb memutuskan *lā* di sini
*lā* nāfiyah biasa, i'rāb *shiyata* berubah. (b) *wa* pada *wa-idh* dilabel CONJ
di 2:72:1 tetapi REM di 2:63:1 (M-09) — disengaja atau inkonsistensi anotasi QAC?
(c) *fa-* pada *fa-iddāratum* (2:72:4) dilabel RSLT, fā' wāqiʿah fī jawāb
asy-syarṭ (M-11) — jawāb syarṭ dari klausa *wa-idh* vs *fa* ʿāṭifah biasa?
(d) *yu'minū* (2:75:3) manṣūb sesudah *an* maṣdariyyah — isi harapan yang
diragukan. (e) *mā* bimanẓilah *laysa* (2:74:33–35) dan *bi* zā'idah pada
*bi-ghāfilin*. (f) Tiga pola *wa-inna mina … lamā* (2:74:12–29) — *inna* +
jār-majrūr muqaddam sebagai ism *inna* mu'akhkhar, *lamā* sebagai khabar.
(g) *qaswatan* (2:74:11) sebagai tamyīz bagi *ashaddu*. **Yang harus dilakukan:**
periksa tiap butir ke kitab i'rāb; dependency graph QAC (`treebank.jsp`) belum
dibuka pada giliran ini.

### D-16 — Sifat terakhir sapi dan penyembelihan (2:71): lima sifat, "sekarang engkau datang dengan kebenaran", dan penolakan kisah tambahan
Ketiga mufasir sepakat intinya: perintah semula sederhana ("sembelihlah seekor
sapi"), tetapi pertanyaan yang berulang mempersulit mereka sendiri sampai sapi
yang dicari nyaris tidak ditemukan. **Hamka** menekankan kerja keras berhari-hari
mencari dan penolakannya terhadap kisah-kisah tambahan tentang pencarian sapi itu
(asy-Syaukani: tidak banyak faedahnya). **Quraish Shihab** paling rinci soal
*mengapa* sapi dipilih (menghapus penghormatan kepada sapi yang pernah disembah,
2:51; menunjukkan kuasa membangkitkan yang mati melalui yang mati; luasnya
pengetahuan Allah), soal redaksi "Tuhanmu" bukan "Tuhan kita" sebagai pelecehan,
dan soal pelajaran jangan bertanya yang bukan pada tempatnya; ia satu-satunya
yang mengutip Sayyid Quthb tentang tabiat Bani Israil. **Kemenag (tahlili)**
satu-satunya yang membawa tradisi Yahudi Ulangan 21:1–9 sebagai latar perintah
itu, dan yang mencatat ungkapan Arab *mā hiya wa mā lawnuhā* sebagai peribahasa.
**Kemenag (ringkas)** menambahkan latar korban: seorang tua yang kaya. Tentang
"sekarang engkau datang dengan kebenaran": Hamka membacanya sebagai pengakuan
kenabian Musa yang baru muncul saat itu; Quraish Shihab membacanya sebagai kesan
bahwa sebelum ini mereka meragukan kebenaran Musa (tafsir D-09). **Yang harus
dilakukan:** sajikan pluralitas berlabel; jangan putuskan satu nuansa; jangan
jadikan kisah tambahan tentang pencarian sapi sebagai tafsir ayat ini.

### D-17 — Pembunuhan misterius (2:72): siapa yang dibunuh dan berapa pembunuhnya
**Hamka** (riwayat Ubaidah as-Salmani): korban seorang laki-laki kaya yang tidak
beranak; **satu** pembunuh — anak saudaranya (keponakannya), yang mengharapkan
warisan; mayat bangkit memberi kesaksian, lalu qishash — dengan catatan
asy-Syaukani bahwa riwayat-riwayat itu tidak banyak faedahnya. **Kemenag
(tahlili) 2:73:** mayat berkata, "Saya dibunuh oleh si Anu dan si Anu" —
**dua** pembunuh, keduanya anak paman korban. **Latar** (*Tafsir al-Jalalayn*):
dua anak paman ("Fulan dan Fulan"). **Al-Mishbah** (sejauh terkutip dari tesis
UINSA): menekankan struktur dan munasabah — dua nikmat dan dua kecaman
(al-Biqa'i), serta perdebatan satu kisah vs dua kisah (Ibn ʿĀsyūr vs al-Biqa'i)
— dan tidak meriwayatkan identitas korban/pembunuh dalam kutipan yang tersedia;
uraian langsungnya KOSONG/DRAF (tafsir D-06). **Yang harus dilakukan:** jangan
susun satu daftar nama; tampilkan pluralitas berlabel; yang disepakati semua
sumber: motifnya warisan, dan mayat memberi kesaksian lalu pembunuh dihukum.

### D-18 — Penghidupan orang mati (2:73): harfiah vs qishash-rasional; anggota tubuh sapi mana
**Hamka** dan **Kemenag (tahlili)** sepakat pada peristiwa harfiahnya (mayat
dipukul dengan sebagian sapi, lalu hidup dan menyebut pembunuh, lalu mati
kembali dan pembunuh dihukum) — tetapi Hamka kemudian memindahkan bobot
penafsirannya ke bacaan rasional Abduh/Rasyid Ridha (qishash = menghidupkan
orang mati; Ulangan 21 sebagai dasar hukum; 2:179), sedangkan Kemenag tahlili
tetap pada bacaan harfiah dan menambahkan alasan Musa menyuruh orang lain yang
memukul (menghindari tuduhan sihir). **Quraish Shihab** (sejauh terkutip):
menyajikan kedua bacaan itu berdampingan — bacaan rasional (qishash; Ulangan 21)
dan penolakan mayoritas ulama terhadapnya (mayat benar-benar bangkit dan menyebut
anak pamannya) — tanpa keputusan yang terbaca pada sesi ini. **Kemenag
(ringkas)** satu-satunya yang menarik garis eksplisit ke hari Kebangkitan.
Tentang anggota tubuh sapi yang dipukulkan: Hamka mencatat tiga pendapat (ekor,
tunjang kaki, lidah) dan menyatakan tidak penting; Kemenag tahlili tidak menyebut
anggota tertentu; latar (tesis UINSA dari al-Baghawi): pangkal tulang rawan
telinga (Ibnu Abbas dan mayoritas), pangkal tulang ekor (Mujahid, Sa'id bin
Jubair), lidah (aḍ-Ḍaḥḥāk), paha kanan (al-Kalbi, Ikrimah) — tafsir D-07.
**Yang harus dilakukan:** tampilkan ketiga posisi berdampingan dan jangan jadikan
satu posisi sebagai keputusan lab; jangan putuskan satu anggota tubuh.

### D-19 — Hati keras seperti batu (2:74): batu yang "takut kepada Allah" hakiki atau kiasan?
Ketiga mufasir sepakat pada perbandingan terbaliknya: batu yang keras masih
bermanfaat (memancarkan sungai, mengeluarkan air, jatuh karena takut kepada
Allah), sedangkan hati mereka tidak memancarkan faedah apa pun — karena itu
lebih keras dari batu. **Hamka** menekankan ketidakmampuan pengajaran masuk ke
hati yang kesat, ancaman "palu godam azab", dan menarik pelajaran ke masa kini
(fiqh mutaakhirin yang mengada-adakan masalah — bagian ini hanya bersumber pada
satu reproduksi blog; cek ke cetakan apakah ia memang bagian tafsir ayat 74,
tafsir D-15). **Quraish Shihab** paling analitis: definisi *qaswah* (tetap dalam
satu keadaan), *thumma* bukan selang waktu yang lama, perbandingan dengan besi
yang dapat luluh, dan pembahasan panjang apakah batu "takut" — dua penjelasan:
(a) segala sesuatu hidup dan bertasbih sesuai kondisinya (17:44); (b) ungkapan
"rasa" pada benda dimaksudkan agar manusia memperlakukan benda seperti benda
hidup. **Kemenag (tahlili)** satu-satunya yang memberi pengecualian eksplisit
(hati yang disinari iman sehingga menjadi lembut — Āli ʿImrān 3:199; at-Taubah
9:99) — tetapi juga memuat sisipan saintifik jantung-otak yang panjang dan tidak
ada pada kedua mufasir lain (tafsir D-18; relevansi dan keakuratan faktualnya
DRAF). **Kemenag (ringkas)** merumuskan perbandingan itu dalam bahasa cahaya
("setitik cahaya ketakwaan"). Tentang "takut kepada Allah" pada batu: Hamka
(tunduk sujud), Quraish Shihab (dua penjelasan), Kemenag tahlili (patuh kepada
kekuasaan Allah) — jangan diputuskan satu (tafsir D-10). **Yang harus dilakukan:**
sajikan pluralitas berlabel; pisahkan sisipan saintifik Kemenag dari tafsir ayat.

### D-20 — Tahrif sesudah memahami (2:75): lafaz, makna, atau keduanya?
Ketiga mufasir sepakat pada kerangka: ayat ini menegur harapan kaum mukmin (dan
Nabi) agar Yahudi beriman, karena segolongan pemuka mereka telah mendengar kalam
Allah lalu mengubahnya sesudah memahaminya, dengan sadar. **Hamka** menekankan
kebiasaan tahrif sudah berlangsung sejak zaman Musa (Bilangan 31:16–17) dan
Taurat yang ada sekarang bukan lagi Taurat yang ditulis di zaman Musa; motif
menjaga martabat. **Quraish Shihab** paling rinci: analisis *ṭamaʿ* (mengharap
sesuatu yang bukan pada tempatnya), analisis *lakum* (percaya = mengakui —
mereka sebenarnya percaya tetapi enggan mengaku karena dengki, sejalan 2:146),
penekanan obyektivitas al-Qur'an pada kata *farīq* (segolongan, bukan semua),
dan penegasan bahwa larangan berharap terlalu banyak bukan perintah berhenti
berdakwah (al-Mā'idah 5:19). **Kemenag (tahlili)** paling ringkas: pendeta Yahudi
dahulu mengubah pengertian Taurat bahkan mengganti ayat-ayatnya, terutama tentang
kedatangan Nabi Muhammad. **Kemenag (ringkas)** menambahkan watak munafik (2:76)
dan penegasan bahwa kaum Yahudi pada dasarnya mengakui kenabian Muhammad namun
tidak mengimaninya. Tentang tahrif lafaz vs makna: Hamka ("mengubah-ubah ayat
atau isi maksud ayat"), Kemenag tahlili ("mengubah pengertian, bahkan mengganti
ayat-ayatnya"), Quraish Shihab ("mengubahnya sesudah memahami") — tidak satu pun
dari ketiganya membedakan lafaz dan makna secara terminologis; jangan diputuskan
satu (tafsir D-11). Pendapat Ibnu Abbas bahwa *farīq* ialah 70 orang pilihan Musa
dan pendapat as-Sa'di dikutip dari sunnah.me (sekunder, bukan ketiga tafsir) —
DRAF (tafsir D-13, D-48). **Yang harus dilakukan:** tampilkan pluralitas
lafaz/makna dengan label sumber yang lengkap, termasuk catatan bahwa tidak satu
pun dari ketiga mufasir yang membedakan keduanya secara terminologis.

### D-21 — Paralelisme lintas-surah — SUDAH DIPERIKSA kata-per-kata dari berkas Tanzil
Hasil pemeriksaan sesi ini (pencarian substring atas seluruh 6.236 ayat berkas
Tanzil): *qāla innahū yaqūlu* hanya di 2:68, 2:69, 2:71 (tepat 3×);
*kadhalika yuḥyi Allāhu al-mawtā* hanya di 2:73; ketiga klausa batu 2:74 unik
(*yatafajjaru minhu al-anhār*, *yashaqqaqu fa-yakhruju minhu al-mā'*,
*yahbiṭu min khashyati Allāh* — masing-masing hanya di 2:74; paralel tematik
air-dari-batu di 2:60 *fanfajarat* dan 7:160 *fanbajasat* — jangan samakan ketiga
kata kerja itu); *yuḥarrifūnahū* hanya di 2:75 (vs *yuḥarrifūna al-kalima*
4:46/5:13 identik sampai *mawāḍiʿihī*, 5:41 memakai *min baʿdi mawāḍiʿihī*);
*kalām Allāh* di 3 ayat (2:75, 9:6, 48:15); *wa-yurīkum āyātihī* di 2 ayat
(2:73, 40:81); *laʿallakum taʿqilūn* di 6 ayat (2:73, 2:242, 6:151, 24:61,
40:67, 57:17); frasa lengkap *wa-mā Allāhu bi-ghāfilin ʿammā taʿmalūn* di tepat
5 ayat (2:74, 2:85, 2:140, 2:149, 3:99). Penutup 2:71 *fa-dhabaḥūhā wa-mā kādū
yafʿalūn* unik (hanya di 2:71). *Qasat* (hati menjadi keras) juga di 6:43 dan
57:16. **Yang harus dilakukan:** tafsir wajib merujuk paralel-paralel itu dan
menulis perbedaannya secara eksplisit; jangan samakan paralel yang berbeda kata
kerja atau objeknya; jangan jadikan penutup berulang (*laʿallakum taʿqilūn*,
*wa-mā Allāhu bi-ghāfilin…*) sebagai ciri khas ayat ini (T-14).

### D-22 — Qiṣaṣ Musa bukan asbabun nuzul
Kisah sapi dan pembunuhan misterius di 2:71–73 adalah qiṣaṣ (kisah umat
terdahulu), bukan sebab turunnya ayat. Catatan Hamka bahwa "sekaranglah barulah
dijelaskan sebab-sebab perintah menyembelih lembu betina itu" (2:72) adalah
sebab kisah (*sabab al-qiṣṣah*), bukan asbabun nuzul ayat — jangan disajikan
sebagai sebab turun (tafsir D-12, D-08). Konteks Madinah pada 2:75 dan kalimat
"ayat ini turun" pada Kemenag ringkas 2:75 bukan riwayat asbab tervalidasi.
**Yang harus dilakukan:** jangan tampilkan klaim asbab untuk 2:71–75 tanpa
rujukan kitab asbabun nuzul primer; tampilkan kisah sebagai qiṣaṣ.

### D-23 — Glosarium perikop ini
Padanan baku yang dipakai tim teks/tafsir pada rentang ini (mengikuti Kemenag
2019; tetap DRAF sampai diputuskan lab — lihat D-13): *musallamah* "sehat";
*lā shiyata fīhā* "tanpa belang"; *faddāra'tum* "saling tuduh";
*kadhālika yuḥyī Allāh al-mawtā* "demikianlah Allah menghidupkan (orang) yang
telah mati"; *qasat qulūbukum* "hatimu menjadi keras"; *yuḥarrifūnahū*
"mengubahnya". Varian redaksi lain (lama, varian B, Saheeh) dicatat sebagai
varian, bukan baku. **Yang harus dilakukan:** kunci glosarium perikop ini
bersama D-13; sinkronkan dengan glosarium rentang 2:61–70 (*baqarah*,
*dhabḥ*, *tasyābaha*) agar satu kata tidak berganti padanan antar-rentang.

### D-24 — Muatan tafsir di laman Bimas belum diekstrak (tafsirShort dan tafsir_tahlili)
Laman Bimas memuat muatan tafsir (*tafsirShort* dan *tafsir_tahlili*) untuk
ayat-ayat ini, tetapi isinya belum diekstrak pada giliran tim teks maupun
giliran validasi ini. Laman Bimas yang diunduh sesi ini (961.646 byte) memuat
payload tafsir tersebut — ekstraksi belum dilakukan. **Yang harus dilakukan:**
ekstrak dan bandingkan muatan tafsir laman Bimas dengan ringkasan Kemenag
tahlili/ringkas pada berkas tafsir; jangan jadikan muatan laman sebagai pengganti
pemeriksaan kitab cetak tanpa verifikasi edisi; catat bila muatan laman memuat
sisipan (seperti sisipan saintifik 2:74, tafsir D-18) yang tidak ada di cetakan.

### D-25 — Nama diri dan lafaz al-jalālah: 0 nama diri; Allāh 5×
Tidak ada nama diri pada rentang ini (M-13): *Mūsā* tidak muncul pada 2:71–75
(terakhir di 2:67:3 menurut anotasi 2:66–70; *Mūsā* 2:71:1 adalah *qāla* —
pembicara Musa diidentifikasi dari konteks, bukan dari nama yang disebut).
Lafaz *Allāh* muncul **5×** (2:72:6, 2:73:6, 2:74:32, 2:74:34, 2:75:11) —
terbanyak dalam satu rentang 5 ayat sejauh ini (sebelumnya 4 pada 2:61–65).
*Allāh* dihitung berkonten dengan akar DRAF (a-l-h) mengikuti konvensi dossier
2:61–65; bila validasi manusia memutuskan *Allāh* sebagai nama diri, hitungan
berubah menjadi 56 berkonten, 40 fungsi, 5 nama diri, dan 47 akar (tanpa a-l-h)
— total token tetap 101 (M-13, D-06). **Yang harus dilakukan:** putuskan
konvensi *Allāh* (berkonten DRAF vs nama diri) satu kali untuk seluruh Juz 1
bersama D-06 dan D-45; jangan ubah konvensi per rentang.

### D-26 — Quran.com menambah tatweel pada teks Utsmani (2:71–75); jangan salin — TERKONFIRMASI
Teks Arab Quran.com (`text_uthmani`, via API v4 sesi ini) tidak identik dengan
Tanzil pada 4 dari 5 ayat — hanya 2:72 yang identik (panjang sama, 95 karakter).
Quran.com menambah 5 tatweel: 2:71 +1 (*al-ān* mendapat tatweel kedua), 2:73 +1
(*āyātihī*), 2:74 +2 (*al-anhār*, *bi-ghāfil*), 2:75 +1 (*kalām*). Panjang
string: Tanzil 207/95/119/317/166 vs Quran.com 208/95/120/319/167 — cocok dengan
klaim tim teks (T-07). **Yang harus dilakukan:** jangan salin tatweel Quran.com
ke kolom Arab; jangan pakai Quran.com sebagai saksi teks Arab; kolom Arab
otoritatif tetap Tanzil.

### D-27 — Posisi waqf Tanzil vs Bimas TIDAK sepakat pada 4 dari 5 ayat — TERKONFIRMASI dari laman Bimas langsung
Inventarisasi sesi ini (Tanzil programatis + blok Arab Bimas dari laman yang
diunduh sesi ini): 2:71 — Bimas menambah waqf sesudah *al-ḥarth*, mengubah
*fīhā* menjadi ۗ, menghilangkan waqf sesudah *bi-al-ḥaqq*; 2:72 — Bimas mengubah
tanda *fīhā* (ۖ→ۗ) dan menambah waqf akhir ayat; 2:73 — tanda berbeda di posisi
yang sama (ۚ→ۗ); 2:74 — keempat waqf Bimas dinormalkan menjadi ۗ (Tanzil
ۚ ×3 + ۗ ×1). Hanya 2:75 yang sepakat (tanpa waqf, hanya ۞). Total waqf Tanzil
8; total waqf Bimas 7 (+ 1 'ain kecil penutup). Kesepakatan posisi 100% pada
2:56–60 ternyata bukan pola umum — sudah terpatahkan pada 2:61–65 dan kembali
terpatahkan di sini. **Yang harus dilakukan:** nyatakan status tiap tanda yang
hanya ada di satu mushaf; rujuk kitab waqf (D-14); jangan jadikan salah satu
mushaf otoritatif tanpa saksi cetak.

### D-28 — Codepoint Bimas: tidak ada yang baru pada rentang ini; U+06D9 (2:70) masih DRAF warisan
Pada rentang ini tidak ditemukan codepoint Bimas baru: blok Arab Bimas 2:71–75
tidak memuat U+06D9 (lām kecil) maupun codepoint baru lainnya; waqf Bimas hanya
memakai U+06D7 dan U+06DA. Codepoint baru yang masih terbuka dari rentang
sebelumnya: U+06D9 (lām kecil) di Bimas 2:70, diduga *lā taqif*, belum
terverifikasi (dossier 2:66–70) — tetap DRAF dan bukan bagian rentang ini.
**Yang harus dilakukan:** verifikasi U+06D9 di 2:70 ke cetakan/Mushaf Madinah
pada giliran dossier 2:66–70; catat codepoint baru apa pun yang muncul pada
rentang berikutnya dengan lokus dan fungsi yang diduga.

### D-29 — Saksi pra-2019 untuk 2:71–75: SUDAH dikumpulkan tim teks, TIDAK dapat diverifikasi ulang sesi ini
Tim teks mengumpulkan saksi pra-2019 (AlQuranCloud `id.indonesian`) untuk kelima
ayat pada 2026-11-30 (§3.7 berkas teks): perbedaan 2019 vs lama antara lain
"Musa berkata" → "Dia (Musa) menjawab", "tidak bercacat, tidak ada belangnya"
→ "sehat, dan tanpa belang", "saling tuduh menuduh" → "saling tuduh", "dam
memperlihatkan" (kemungkinan salah ketik sumber untuk "dan", T-16) → "dan Dia
memperlihatkan", "sebahagian" → "bagian", "diantara" tanpa spasi → "di antara".
**AlQuranCloud tidak terjangkau dari VM ini sesi ini (HTTP 000), sehingga teks
pra-2019 tersebut tidak dapat diverifikasi ulang dan tetap berstatus klaim tim
teks** (D-41). **Yang harus dilakukan:** verifikasi ulang saksi pra-2019 ke
AlQuranCloud atau ke cetakan terjemahan lama pada giliran berikutnya; jangan
salin artefak redaksi lama ("dam", "sebahagian", "diantara") ke terjemahan 2019.

### D-30 — Saksi halaman digital kedua/ketiga (abdihq / kamusbahasa / tartil / muslimkita) belum diperiksa untuk rentang ini
Saksi halaman digital kedua/ketiga (abdihq.my.id, kamusbahasa.id, tartil.id,
muslimkita.id) belum diperiksa untuk 2:71–75. Pada dossier 2:61–65, saksi kedua/
ketiga gagal (tartil.id 404, muslimkita.id 308) — pola kegagalan itu belum tentu
berlaku di sini. **Yang harus dilakukan:** periksa keempat saksi untuk rentang
ini pada giliran berikutnya; bila gagal, catat sebagai saksi yang tidak tersedia
dan jangan jadikan ketiadaannya sebagai bukti selisih. Lihat juga D-41
(AlQuranCloud tidak terjangkau sesi ini).

### D-31 — Catatan kaki Kemenag 2019: tidak ada pada 2:71–75; no. 31 di 2:67 — TERKONFIRMASI
Tidak ada catatan kaki Bimas pada 2:71–75 — terkonfirmasi dari laman Bimas sesi
ini (tidak ada `footnote-ref` di blok ayat 2:71–75). No. 31 melekat pada 2:67
("Kata jahil bisa berarti 'bodoh', 'meyakini sesuatu yang tidak benar', atau
'melakukan perbuatan yang tidak layak dikerjakan'.") — terkonfirmasi silang dua
arah: dossier 2:66–70 (D-31) mencatat no. 31 di 2:67, dan laman Bimas sesi ini
menampilkan tombol "Catatan Kaki #31" pada ayat 2:67. No. 32 baru pada 2:102
menurut tim teks (tidak diperiksa ulang sesi ini). Penomoran melompat dari 31
(2:67) ke 32 (2:102). **Yang harus dilakukan:** verifikasi nomor dan bunyi
catatan kaki no. 31–32 ke cetakan 2019; catat catatan kaki sebagai tafsir,
bukan terjemahan; periksa apakah ada catatan kaki yang terlewat di antara 2:67
dan 2:102 pada giliran dossier berikutnya.

### D-32 — Halaman morfologi QAC per kata: 61 lokus diklaim tim anotasi; 2 diperiksa langsung sesi ini
Tim anotasi membuka halaman morfologi per kata QAC (`wordmorphology.jsp`) untuk
seluruh 61 token berkonten — semuanya HTTP 200 tanpa 429 menurut tim anotasi —
dan mencocokkan tautan kamus (`qurandictionary.jsp`) sebagai saksi kedua.
**Dua lokus diperiksa ulang sesi ini (HTTP 200, kalimat akar cocok):** 2:72:4
akar d-r-ʾ dan 2:71:15 akar w-sh-y. Sisa 59 lokus diterima sebagai klaim tim.
Rute yang benar tetap `wordmorphology.jsp` (lihat D-39); `morphology.jsp`
mengembalikan halaman muka QAC, bukan analisis kata. **Yang harus dilakukan:**
buka sisa lokus satu per satu oleh tim anotasi dengan jeda (jangan paralel banyak
sekaligus — pelajaran dari 429 pada dossier 2:36–40) sebelum akar dinyatakan
TERVALIDASI di prototipe; catat lokus yang sudah dibuka langsung vs yang masih
kandidat.

### D-33 — Bayna.co belum terverifikasi
`bayna.co/2/71` mengembalikan HTTP 404 pada sesi tim anotasi (laman utama 302);
pola URL pembaca ayat Bayna tidak terekspos. Bukan selisih segmentasi — melainkan
keterbatasan akses sesi ini (M-02). **Yang harus dilakukan:** pengecekan lewat
browser langsung; bila Bayna tidak dapat diakses, catat sebagai saksi yang
tidak tersedia untuk Juz 1 dan jangan jadikan ketiadaannya sebagai bukti
selisih.

### D-34 — Batas perikop: 2:71 menutup kisah sapi, 2:72–73 satu rangkaian, 2:75 membuka rub' dan kelompok baru
**2:71 menutup kisah sapi 2:67–71** (tiga kali *qāla innahū yaqūlu*, lalu
penyembelihan); batas giliran dossier (2:66–70 | 2:71–75) adalah batas kerja,
bukan batas perikop — jangan potong tampilan di antara 2:70 dan 2:71.
**2:72–73 satu rangkaian** pembunuhan → saling tuduh → mayat dihidupkan; urutan
kronologis (pembunuhan mendahului perintah) berbeda dari urutan ayat
(penyembelihan didahulukan) — tampilkan keduanya tanpa menyamakannya.
**2:74 komentar atas kerasnya hati; 2:75 beralih alamat bicara** ke kaum
muslimin, membuka rub' 1 hizb 2 dan Kelompok V Al-Mishbah (2:75–82) — jangan
potong tampilan di antara 2:74 dan 2:75 tanpa menandai pergantian
kelompok/perikop ini. **Yang harus dilakukan:** beri penanda kesinambungan
narasi di prototipe pada batas 2:70/2:71 dan penanda pergantian perikop pada
2:74/2:75.

### D-35 — 'Ain kecil U+08D6 di akhir 2:71 — TERKONFIRMASI sebagai penanda akhir rukuk 9
Bacaan langsung laman Bimas sesi ini: 'ain kecil U+08D6 ×1 di blok ayat 2:71;
Quran.com API `ruku_number` 9 untuk 2:71 dan 10 untuk 2:72–75. **Rukuk 9 =
2:62–2:71 (10 ayat) terkonfirmasi; rukuk 10 bermula di 2:72.** Ini menaikkan
status klaim validasi 2:61–65 (yang mencatat akhir rukuk 9 di 2:71 baru dengan
dua saksi) menjadi tiga saksi menurut tim teks — dua di antaranya diverifikasi
ulang sesi ini (Quran.com + Bimas); kesaksian AlQuranCloud tidak terverifikasi
ulang sesi ini (D-41). Hipotesis umum D-35 dossier 2:46–50 (semua instans 'ain
kecil = akhir rukuk) makin kuat — pemindaian seluruh laman Bimas Al-Baqarah
pada dossier 2:61–65 menemukan tepat 40 instans 'ain kecil, cocok dengan 40
rukuk tradisional surah ini; laman Bimas sesi ini memuat 80 kemunculan U+08D6
(40 ayat × 2 salinan HTML + RSC, konsisten dengan hitungan itu) — tetapi status
hipotesis umum tetap DRAF sampai cek cetak. **Yang harus dilakukan:** verifikasi
ke Mushaf Madinah cetak; jangan tampilkan 'ain kecil sebagai tanda waqf.

### D-36 — Redaksi ketiga: 2:73 hanya berbeda koma dari 2019; alat uji pola sistematis tetap berlaku
Perbandingan tim teks (2019 vs Quran.com resource 33): berbeda pada kelima ayat;
pola sistematis resource 33 (pembuka "Dan", "nyaris" vs "hampir saja", "tidak
belang" vs "tanpa belang", "tuduh-menuduh" vs "saling tuduh", "segolongan dari
mereka" vs "segolongan mereka") berlaku sebagai alat uji — kecuali pada 2:73
yang hanya berbeda "Lalu," vs "Lalu" (koma), seperti 2:63 pada rentang sebelumnya
(D-45 dossier 2:61–65). **Yang harus dilakukan:** jangan gunakan alat uji pola
sistematis untuk memutuskan redaksi 2:73; putuskan redaksi 2:73 dari cetakan
2019 langsung; jangan sebut resource 33 sebagai "2019".

### D-37 — Status tafsir ketiga mufasir untuk 2:71–75: Hamka dan Kemenag lengkap (reproduksi daring); Al-Mishbah 2:72–73 SEBAGIAN
**Hamka lengkap** (2:71–75) dari reproduksi *Tafsir Al-Azhar* (Tajdeed.id,
blog harisgudangilmu, blog pencerahiman) — belum diverifikasi ke edisi cetak;
nomor jilid/halaman = DRAF (tafsir D-01). Bagian kritik fiqh mutaakhirin pada
2:74 hanya bersumber pada satu reproduksi blog — cek ke cetakan apakah ia memang
bagian tafsir ayat 74 (tafsir D-15). **Kemenag (tahlili) lengkap** dari
aplikita.com, disilang-cek tafsir.niadi.net — belum diverifikasi ke
quran.kemenag.go.id (tafsir D-04); sisipan saintifik jantung-otak pada 2:74
dicatat apa adanya sebagai isi reproduksi, relevansi dan keakuratan faktualnya
DRAF (tafsir D-18). **Kemenag (ringkas)** terbaca untuk kelima ayat — label
belum dicocokkan ke edisi resmi (tafsir D-05). **Quraish Shihab (Al-Mishbah):
teks langsung terbaca untuk 2:71, 2:74, dan 2:75; untuk 2:72–73 teks langsung
TIDAK berhasil dibaca penuh** — salinan PDF Jilid 1 melompat dari pembahasan
67–71 (PDF hlm. 248) langsung ke "AYAT 74" (PDF hlm. 249); hanya ekor paragraf
penutup 2:73 yang terbaca; diduga satu halaman salinan hilang/rusak (pdftotext:
"Kid object (page 283) is wrong type (null)"). Yang tersedia untuk 2:72–73
ialah poin-poin sekunder berlabel dari tesis UINSA (hlm. 224, 227–231, 233–234
— nomor halaman DRAF; tafsir D-02, D-03). **Perbandingan pada 2:72–73 timpang
dan harus dinyatakan demikian di prototipe** — kolom Al-Mishbah untuk 2:72–73
harus menampilkan label KOSONG/DRAF-sebagian dengan penjelasan, bukan ringkasan
yang disusun dari Hamka/Kemenag. **Yang harus dilakukan:** cek Al-Mishbah
2:72–73 ke salinan/cetakan lain (mis. rezaervani.com atau Lentera Hati);
verifikasi ketiga tafsir ke edisi cetak; jangan isi kekosongan dari tafsir lain.

### D-38 — Ayat terpanjang: 2:74 (37 token) terpanjang rentang ini; 2:61 (59 token) tetap terpanjang Juz 1
2:74 (37 token) adalah ayat terpanjang rentang ini, diikuti 2:71 (24 token).
Keduanya jauh di bawah 2:61 (59 token), ayat terpanjang sejauh ini dalam
pekerjaan dossier Juz 1. Klaim "ayat terpanjang" dossier 2:56–60 (2:60, 28 token)
sudah diperbarui cakupannya oleh 2:61 pada validasi 2:61–65; tidak ada pembaruan
lagi pada giliran ini. **Yang harus dilakukan:** perbarui klaim "terpanjang"
bila ada ayat berikutnya yang melampaui 59 token; catat cakupan klaim
("sejauh ini dalam pekerjaan dossier Juz 1") setiap kali.

### D-39 — Putusan sengketa D-40 dossier 2:56–60: `wordmorphology.jsp` BENAR — dikonfirmasi ulang sesi ini
Sengketa D-40 dossier 2:56–60 sudah diputuskan pada validasi 2:61–65:
`wordmorphology.jsp?location=(2:61:2)` terbuka dan memuat analisis morfologi
per kata; `morphology.jsp?location=(2:61:2)` mengembalikan halaman muka QAC.
**Dikonfirmasi ulang sesi ini:** `wordmorphology.jsp?location=(2:72:4)` dan
`?location=(2:71:15)` keduanya HTTP 200 dan memuat kalimat akar eksplisit
(d-r-ʾ dan w-sh-y) — cocok dengan klaim tim anotasi. **Yang harus dilakukan:**
jangan buka lagi sengketa ini; gunakan `wordmorphology.jsp` (atau tautan kamus
`qurandictionary.jsp?q=<akar>`) sebagai rute verifikasi akar; catat rute yang
dipakai tiap lokus.

### D-40 — Koreksi lintas-dossier (dari validasi, bagian (4))
Lihat bagian (4) di bawah. Butir-butirnya: (a) catatan kaki no. 31 di 2:67 —
klaim tim teks terkonfirmasi silang (dossier 2:66–70 + laman Bimas); (b)
kumulatif token 87 untuk 2:66–70 terverifikasi — kumulatif s.d. 2:75 = 1.186;
(c) sengketa D-40 tetap tertutup (D-39); (d) klasifikasi ʿinda — soal standar
baru yang dibuka tim 2:76–80, berdampak retroaktif pada 2:61–65 (D-45);
(e) gaya transliterasi tabel anotasi terbelah QAC vs SKB 1987 (D-04);
(f) prediksi rub' 1 hizb 2 di 2:75 dari dossier 2:61–65 terkonfirmasi;
(g) akhir rukuk 9 di 2:71 naik dari dua saksi menjadi tiga saksi menurut tim
teks (D-35); (h) AlQuranCloud tidak terjangkau sesi ini — klaim bersaksi
tunggalnya tidak terverifikasi ulang (D-41); (i) U+06D9 (2:70) masih DRAF
warisan (D-28); (j) Quran.com 2:72 identik dengan Tanzil — hanya 2:72 pada
rentang ini (bandingkan 2:68 pada rentang 2:66–70).

### D-41 — AlQuranCloud & saksi halaman digital kedua/ketiga tidak terjangkau sesi ini
AlQuranCloud (`api.alqurancloud.com/v1/ayah/2:71` dan `/v1/ayah/2:71/en.sahih`,
dua kali percobaan) tidak terjangkau dari VM ini sesi ini (HTTP 000 — koneksi
gagal, bukan 404 isi). Akibatnya klaim-klaim tim teks yang bersaksi tunggal
atau bersaksi ganda dengan AlQuranCloud **tidak dapat diverifikasi ulang sesi
ini** dan tetap berstatus klaim tim teks: teks pra-2019 `id.indonesian` (§3.7),
varian `en.sahih`, `ruku` 9→10, `hizbQuarter` 4→5, `page` 11. Metadata yang
sama (rukuk, halaman, hizb) **terkonfirmasi independen via Quran.com API**,
jadi kesimpulan rukuk/rub'/halaman tidak bergantung pada AlQuranCloud; yang
tidak terkonfirmasi ulang hanyalah teks-teks terjemahan dan kesaksian
AlQuranCloud itu sendiri. Saksi halaman digital kedua/ketiga lihat D-30.
**Yang harus dilakukan:** verifikasi ulang AlQuranCloud dari jaringan lain
atau pada giliran berikutnya; bila AlQuranCloud tetap tidak terjangkau, cari
saksi pra-2019 dan `en.sahih` pengganti; periksa saksi digital kedua/ketiga
untuk rentang ini.

### D-42 — Waqf U+06D7 (ۗ) muncul di dalam berkas Tanzil sendiri (2:74 ×1)
Menguatkan D-42 dossier 2:61–65: generalisasi "Tanzil memakai U+06D6/U+06DA,
Bimas memakai U+06D7" sudah batal — Tanzil sendiri memakai U+06D7 (1× pada
2:74; 3× pada 2:61). Pemetaan codepoint per mushaf harus dinyatakan per ayat,
bukan per mushaf. **Yang harus dilakukan:** nyatakan codepoint waqf per ayat
pada prototipe; jangan tulis generalisasi per mushaf.

### D-43 — Tatweel Bimas vs Tanzil pada rentang ini: sepakat (2:71 ×1, sisanya 0)
Berbeda dengan 2:61–65 (Bimas 2:62 tatweel ganda dalam satu token), pada rentang
ini tatweel Bimas dan Tanzil sepakat: 2:71 ×1 (*al-ān*), 2:72–2:75 ×0 — dihitung
dari blok Arab Bimas laman sesi ini. Tidak ada tatweel ganda Bimas pada rentang
ini. **Yang harus dilakukan:** catat kesepakatan ini sebagai pengecualian dari
pola 2:61–65; jangan generalisasi pola tatweel ganda Bimas ke seluruh surah.

### D-44 — Medan `arab` JSON laman Bimas vs teks Arab HTML yang dirender
Pada dossier 2:61–65, medan `arab` JSON laman Bimas ≠ teks Arab HTML yang
dirender. Pada rentang ini, blok Arab HTML Bimas yang diekstrak sesi ini cocok
dengan kolom Arab Bimas pada berkas kerja tim teks (2:71–2:75, termasuk 'ain
kecil penutup 2:71 dan ۞ di 2:75); payload RSC JSON laman memuat Latin yang sama
dengan blok HTML (termasuk "Wa iż qultum" 2:72 — kesalahan yang sama di kedua
salinan). Perbandingan medan `arab` JSON vs HTML belum dilakukan terpisah sesi
ini. Ukuran laman Bimas yang diunduh sesi ini 961.646 byte, berbeda dari
1.081.605 byte yang dicatat tim teks (kemungkinan perbedaan cara unduh atau
perubahan laman) — isi yang relevan dengan rentang ini cocok; perbedaan ukuran
dicatat, bukan dijadikan bukti perubahan isi. **Yang harus dilakukan:**
bandingkan medan `arab` JSON vs HTML per ayat pada giliran berikutnya; catat
ukuran dan tanggal unduh laman setiap kali.

### D-45 — Klasifikasi ʿinda (ẓarf makān berakar vs fungsi): REKOMENDASI standar — keputusan di tangan lab, jangan diputuskan sepihak di sini
**Fakta.** (a) Tim anotasi 2:76–80 (M-06 mereka) menghitung *ʿinda/ʿindi*
(2:76:20, 2:79:10, 2:80:10) **berkonten** dengan akar ʿ-n-d — halaman morfologi
QAC 2:76:20 dan 2:80:10 menyatakan eksplisit akar *ʿayn nūn dāl* ("The location
adverb's triliteral root is *ʿayn nūn dāl*"). (b) Preseden 2:66–70: *bayna*
(b-y-n) dan *khalfa* (kh-l-f) berakar menurut halaman morfologinya dan dihitung
berkonten. (c) Preseden 2:61–65 (M-05 mereka): *ʿinda* (2:62:17) dan *fawqa*
(2:63:5) dihitung **fungsi**. (d) **Rentang 2:71–75 sendiri tidak memuat ʿinda**
(0 kemunculan) — hitungan rentang ini (61 berkonten + 40 fungsi) **tidak berubah
apa pun keputusan lab nanti**. (e) *ʿinda* sudah muncul di 2:62 (*ʿinda rabbihim*)
walaupun di sana dihitung fungsi — jadi soal ini adalah soal konsistensi
lintas-rentang, bukan soal rentang ini.
**Rekomendasi validasi (bukan putusan):** adopsi aturan **"ẓarf yang halaman
morfologi QAC-nya menyatakan akar triliteral secara eksplisit dihitung
berkonten; ẓarf tanpa pernyataan akar eksplisit tetap fungsi"** — karena aturan
ini mengikuti bukti lokus (bukan label kategori semata), konsisten dengan
preseden 2:66–70 (*bayna*, *khalfa*) dan 2:76–80 (*ʿinda*), dan dapat diuji
per lokus. **Dampak bila aturan ini diputuskan:** dossier 2:61–65 perlu revisi
— *ʿinda* 2:62:17 menjadi berkonten (+1 akar ʿ-n-d); *fawqa* 2:63:5 **hanya**
bila halaman morfologinya menyatakan akar eksplisit (periksa dulu — jangan
revisi tanpa bukti lokus); hitungan 2:61–65 berubah dari 69 berkonten + 47
fungsi + 7 nama diri menjadi 70 (+1) atau 71 (+2) berkonten, 46 atau 45 fungsi,
62 → 63 atau 64 akar; total token tetap 123. Bila lab memutuskan sebaliknya
(ẓarf selalu fungsi), maka anotasi 2:76–80 harus direvisi (53 berkonten, 37
fungsi, 31 akar menurut M-06 mereka) dan preseden 2:66–70 (*bayna*, *khalfa*)
ikut terbuka. **Yang harus dilakukan:** lab memutuskan aturan ini satu kali
untuk seluruh Juz 1 (dengan bukti halaman morfologi QAC per lokus yang
diputuskan); sampai diputuskan, keempat berkas (2:61–65, 2:66–70, 2:71–75,
2:76–80) menyimpan status quo masing-masing dengan label DRAF pada butir ini;
jangan ubah hitungan rentang mana pun sepihak.

### D-46 — Isi catatan kaki Quran.com belum terambil (T-10)
Resource 20: 2:72 catatan ¹ (id 195958), 2:73 catatan ¹ (id 195959); resource 33:
2:75 catatan ¹ (id 134986). Endpoint API `api.quran.com/api/v4/footnotes/{id}`
mengembalikan 404 untuk ketiga id menurut tim teks — isi catatan tetap DRAF.
**Yang harus dilakukan:** ambil isi ketiga catatan kaki lewat endpoint atau
tampilan web Quran.com; catat apakah catatan itu bagian dari terjemahan atau
tambahan Quran.com; jangan tampilkan nomor catatan tanpa isinya.

### D-47 — Terjemahan Quraish Shihab di rumahfiqih.com: kolom kosong dan redaksi 2:71 berbeda (tafsir D-14)
Terjemahan Quraish Shihab atas 2:71 terisi di rumahfiqih.com; kolom "Prof.
Quraish Shihab" untuk 2:72, 2:73, dan 2:75 **kosong** pada sesi tim tafsir.
Itu kekosongan situs tersebut, bukan ketiadaan terjemahan. Selain itu,
terjemahan 2:71 dalam PDF Al-Mishbah ("tidak ada sesuatu padanya") berbeda
redaksi dengan yang dikutip rumahfiqih.com ("tidak ada aib dan tidak (pula) ada
belangnya") untuk *lā shiyata fīhā*. **Yang harus dilakukan:** cek mana yang
sesuai cetakan Al-Mishbah; jangan jadikan kekosongan situs sebagai bukti
ketiadaan terjemahan; jangan kutip terjemahan Quraish Shihab dari rumahfiqih.com
tanpa verifikasi cetakan.

### D-48 — Klaim sekunder di luar ketiga tafsir: "70 orang" untuk *farīq* dan "*ʿaqalūh* satu-satunya māḍī ʿ-q-l" (tafsir D-13, D-17)
Pendapat Ibnu Abbas bahwa *farīq* (2:75) ialah 70 orang yang dipilih Musa untuk
naik ke Bukit Tur dan pendapat as-Sa'di dikutip dari sunnah.me (sekunder, bukan
ketiga tafsir) — DRAF; jangan dimasukkan sebagai tafsir ayat ini tanpa label
sekunder. Klaim bahwa *ʿaqalūh* (2:75:17) adalah satu-satunya bentuk māḍī dari
akar ʿ-q-l dalam Al-Qur'an dikutip dari tesis sekunder (123dok) yang mengutip
Hamka (*Tafsir Al-Azhar*, hlm. 171 menurut tesis itu) — DRAF sampai dicek
langsung ke cetakan Al-Azhar dan ke konkordansi. **Yang harus dilakukan:**
verifikasi kedua klaim ke sumber primer/cetakan dan konkordansi; bila tidak
terverifikasi, jangan tampilkan.

## §8 — Berkas kerja

Berkas-berkas kerja tim yang menjadi sumber dossier ini (di `workspace/goals/qur-an-corpus-lab/hidden_files/`):

- `dossier-teks-terjemahan-qs-2-71-75.md` — teks & terjemahan (§1–§3, §3.6–§3.7 dossier ini; §4–§8 berkas kerja: catatan encoding, waqf/rukuk, hitungan token, DRAF teks T-01–T-18, jejak verifikasi).
- `anotasi-al-baqarah-2-71-75.md` — anotasi kata/morfologi (§4 dossier ini; §7 berkas kerja: DRAF M-01–M-13, §8 rekap).
- `tafsir-al-baqarah-2-71-75.md` — perbandingan tafsir (§5 dossier ini; §11 berkas kerja: DRAF tafsir, §12 catatan koordinator).
- `validasi-al-baqarah-2-71-75.md` — validasi (§6–§7 dossier ini; (1) daftar periksa A–K, (4) koreksi lintas-dossier, checklist pasca-penulisan, log verifikasi).

Penomoran lokal T- (teks), M- (morfologi), dan D- (tafsir) pada berkas kerja dipetakan ke penomoran D- gabungan §7 oleh tim validasi; pemetaan lengkap tercantum di berkas validasi.

## §9 — Rekonsiliasi antar-berkas kerja + ringkasan eksekutif

### §9.1 — Konflik yang direkonsiliasi koordinator

1. **Hitungan token dan akar — tidak ada selisih antar berkas.** Teks,
   anotasi, dan validasi sama-sama 101 token (24/10/11/37/19); komposisi 61
   berkonten + 40 fungsi + 0 nama diri; 48 akar, 50 lema, 47 TERVALIDASI +
   1 DRAF warisan a-l-h (5 lokus). Koordinator menghitung ulang dari berkas
   Tanzil: 101 — cocok.
2. **Deret tatweel pada berkas kerja teks salah satu entri.** Berkas teks
   menulis deret "0/4/1/1/1/0/0/5/1" dan menghilangkan entri 2:66–70 (0).
   Deret yang benar sejak 2:26–30: 0/4/1/1/1/0/0/5/0/**1** — sudah
   diperbaiki koordinator pada §2 dossier ini.
3. **Kesalahan transliterasi Bimas 2:72 TERKONFIRMASI.** Validasi membaca
   ulang laman Bimas sesi ini: Arab قَتَلْتُمْ tapi Latin "Wa iż qultum"
   (HTML dan payload RSC JSON; "qataltum" 0× di seluruh laman). Kesalahan
   khusus 2:72 — 2:55 dan 2:61 memang *qultum*.
4. **AlQuranCloud tidak terjangkau pada giliran validasi** (HTTP 000, dua
   kali). Klaim yang hanya bersaksi tunggal AlQuranCloud (teks pra-2019,
   `en.sahih`, `ruku`/`hizbQuarter`/`page`) tetap klaim tim teks dan tidak
   dapat diverifikasi ulang sesi ini (D-41); kesimpulan rukuk/rub'/halaman
   tidak bergantung padanya karena Quran.com mengonfirmasi independen.
5. **Gaya transliterasi terbelah** (D-04): tabel anotasi memakai gaya QAC
   (2:61–65, 2:71–75) sedangkan dossier 2:66–70 memakai SKB 1987.
   Rekomendasi validasi: SKB 1987 sesuai standar §2 — keputusan menunggu
   validasi manusia; dossier ini tidak mengubah gaya tabel anotasi.
6. **Klasifikasi *ʿinda* (D-45): rentang ini tidak terdampak** (0
   kemunculan). Rekomendasi validasi — "ẓarf dengan pernyataan akar
   eksplisit di halaman morfologi QAC dihitung berkonten" — dicatat untuk
   keputusan standar; dampaknya pada 2:61–65 (+1 akar ʿ-n-d) dan 2:76–80
   dicatat di dossier masing-masing.
7. **Al-Mishbah 2:72–73 SEBAGIAN (D-37).** Salinan PDF Al-Mishbah melompat
   dari 2:71 langsung ke 2:74 (diduga halaman hilang/rusak); hanya ekor
   2:73 dan poin sekunder berlabel dari tesis UINSA yang tersedia.
   Perbandingan 2:72–73 timpang dan wajib dilabel demikian di prototipe.

### §9.2 — Koreksi lintas-dossier (dari validasi, bagian (4))

**(a) Catatan kaki no. 31 di 2:67 — klaim tim teks TERKONFIRMASI silang,
tidak ada koreksi.** Tim teks 2:71–75 menyebut no. 31 melekat pada 2:67;
dossier 2:66–70 (D-31) mencatat hal yang sama ("Kata jahil bisa berarti
'bodoh'…"), dan laman Bimas sesi ini menampilkan tombol "Catatan Kaki #31"
pada ayat 2:67. Silang-cek yang diminta penugasan **tertutup**: tidak ada
selisih. No. 32 baru pada 2:102 (klaim tim teks; belum diperiksa ulang sesi
ini — lihat D-31).

**(b) Kumulatif token 87 untuk 2:66–70 TERVERIFIKASI — kumulatif s.d. 2:75 =
1.186.** Angka 87 yang ditulis tim anotasi 2:71–75 **tidak diterima mentah**:
diperiksa ke tiga berkas 2:66–70 — dossier (`Hitungan token final: 87 token`),
berkas teks (tabel total 87), dan anotasi (`Total token: 87`, 2:66 = 9; 2:67 =
20; 2:68 = 23; 2:69 = 18; 2:70 = 17) — ketiganya sepakat; dossier 2:66–70 juga
mencatat deret penjumlahan 1+119+80+70+51+66+67+91+123+87 = 1.085. Maka
kumulatif Juz 1: 998 (s.d. 2:65) + 87 (2:66–70) + 101 (2:71–75) = **1.186
token s.d. 2:75**. Angka ini juga tercatat di MEMORY.md (dossier 2:66–70:
kumulatif 1.085 s.d. 2:70) — konsisten.

**(c) Sengketa D-40 dossier 2:56–60 tetap TERTUTUP.** Putusan validasi 2:61–65
(`wordmorphology.jsp` benar, `morphology.jsp` salah) dikonfirmasi ulang sesi
ini dengan dua lokus (D-39). Tidak ada sengketa rute QAC baru pada rentang ini.

**(d) Klasifikasi ʿinda — soal standar BARU yang dibuka tim 2:76–80,
berdampak retroaktif pada 2:61–65 (D-45).** Tim anotasi 2:76–80 menghitung
ʿinda berkonten berakar ʿ-n-d mengikuti pernyataan eksplisit halaman morfologi
QAC; preseden 2:61–65 menghitung *ʿinda* (2:62:17) dan *fawqa* (2:63:5) sebagai
fungsi. Rekomendasi validasi: adopsi aturan "ẓarf dengan pernyataan akar
eksplisit di halaman morfologi QAC dihitung berkonten" — keputusan di tangan
lab. Sampai diputuskan, tidak ada hitungan rentang mana pun yang diubah.
Rentang 2:71–75 tidak memuat ʿinda, jadi tidak terdampak.

**(e) Gaya transliterasi tabel anotasi terbelah (D-04).** Anotasi 2:61–65 dan
2:71–75 memakai gaya QAC; anotasi 2:66–70 memakai SKB 1987. Standar §2
mengunci SKB 1987. Rekomendasi validasi: SKB 1987 untuk prototipe; kolom gaya
QAC bila dipertahankan harus diberi label eksplisit. Perbedaan pada rentang ini
kecil (*yuḥ'yī* vs *yuḥyī*, *l-āna* vs *al-āna*) tetapi harus diputuskan satu
kali untuk seluruh Juz 1.

**(f) Prediksi rub' 1 hizb 2 di 2:75 dari dossier 2:61–65 TERKONFIRMASI.**
Dossier 2:61–65 §1 memprediksi rub' ke-5 hizb 1 (rub' 1 hizb 2) dibuka di 2:75
menurut AlQuranCloud; giliran ini mengonfirmasinya tiga saksi (Tanzil ۞,
Quran.com `hizb_number`, Bimas ۞) — AlQuranCloud sendiri tidak terverifikasi
ulang sesi ini (D-41).

**(g) Akhir rukuk 9 di 2:71 naik dari dua saksi menjadi tiga saksi menurut tim
teks (D-35).** Validasi 2:61–65 mencatat akhir rukuk 9 di 2:71 dengan dua saksi
(Bimas 'ain kecil + AlQuranCloud); giliran ini menambah Quran.com API
(`ruku_number` 9 untuk 2:71, 10 untuk 2:72) — diverifikasi ulang sesi ini —
sehingga klaim "tiga saksi" kini berdiri dengan dua saksi terverifikasi ulang
dan satu saksi tim teks.

**(h) AlQuranCloud tidak terjangkau sesi ini (D-41).** Semua klaim tim teks
yang bersaksi tunggal AlQuranCloud (teks pra-2019, varian `en.sahih`) tidak
dapat diverifikasi ulang dan tetap klaim tim teks. Ini bukan bukti klaim itu
salah — hanya batas sesi ini. Giliran berikutnya wajib memverifikasi ulang
dari jaringan lain atau mencari saksi pengganti.

**(i) U+06D9 (lām kecil) di Bimas 2:70 masih DRAF warisan (D-28).** Codepoint
baru dari dossier 2:66–70 (diduga *lā taqif*) belum terverifikasi; tidak ada
codepoint baru pada rentang 2:71–75.

**(j) Quran.com 2:72 identik byte-per-byte dengan Tanzil — hanya 2:72 pada
rentang ini.** Bandingkan dengan rentang 2:66–70 yang mencatat Quran.com 2:68
identik byte-per-byte (pertama kalinya dalam pekerjaan dossier Juz 1). Pada
rentang ini 4 dari 5 ayat berbeda karena tatweel tambahan Quran.com (D-26).
Jangan jadikan "identik" sebagai pola umum Quran.com.

**(k) Revisi varian 2:28–2:29 menurut bacaan langsung Bimas — tidak ada
perubahan.** Catatan validasi 2:61–65 bahwa revisi itu ternyata sudah ada di §3
dossier 2:26–30 tetap berlaku; tidak ada butir baru yang dibuka giliran ini.
Catatan kaki no. 12 pada 2:29 (belum dicatat di dossier 2:26–30) tetap terbuka
dari validasi 2:61–65 dan bukan bagian rentang ini.

**(l) Dossier 2:31–35 dan 2:26–30 tidak memakai resource 33 sebagai saksi 2019
— tidak ada perbaikan yang diperlukan** (sudah diputuskan pada validasi
2:61–65; ditegaskan kembali karena resource 33 kembali muncul pada rentang
ini sebagai redaksi ketiga).

### DRAF yang tertutup / diputuskan pada sesi ini

Butir-butir berikut **diputuskan atau terkonfirmasi pada giliran ini** dan
tidak perlu dibuka lagi kecuali ada bukti baru dari cetakan/sumber primer:

1. **Rukuk 9 = 2:62–2:71; rukuk 10 bermula 2:72** — terkonfirmasi (Quran.com
   API + Bimas 'ain kecil di 2:71). Sisa DRAF: hipotesis umum 'ain kecil =
   akhir rukuk, dan status penanda pada cetakan.
2. **Rub' 1 hizb 2 dibuka di 2:75** — terkonfirmasi (Tanzil ۞ + Quran.com
   `hizb_number` + Bimas ۞). Sisa DRAF: status penanda pada cetakan.
3. **Halaman mushaf hlm. 11 untuk kelima ayat** — terkonfirmasi via Quran.com
   (`by_key` + `by_page/11` = 2:70–2:76). Sisa DRAF: cek cetak.
4. **Kesalahan transliterasi Bimas 2:72 ("Wa iż qultum")** — terkonfirmasi
   dari laman Bimas langsung (HTML + RSC JSON); yang benar "qataltum".
   Sisa DRAF: audit transliterasi tiap kata ke cetakan LPMQ 2019.
5. **Quran.com menambah 5 tatweel pada rentang ini** — terkonfirmasi via API
   (panjang 208/95/120/319/167 vs Tanzil 207/95/119/317/166); 2:72 identik.
6. **Waqf Bimas berbeda dari Tanzil pada 4 dari 5 ayat** — terkonfirmasi dari
   laman Bimas langsung (posisi dan tanda cocok dengan klaim tim teks).
7. **Tidak ada catatan kaki Bimas pada 2:71–75; no. 31 di 2:67** —
   terkonfirmasi (laman Bimas + dossier 2:66–70). Sisa DRAF: cek cetakan
   untuk no. 31–32.
8. **Paralelisme §3.6 tim teks** — diperiksa kata-per-kata dari berkas Tanzil
   dan cocok (D-21). Sisa DRAF: implikasi tafsirnya (urusan tim tafsir).
9. **Kumulatif token 87 untuk 2:66–70** — terverifikasi dari tiga berkas
   2:66–70; kumulatif s.d. 2:75 = 1.186.
10. **Sengketa D-40 (rute QAC)** — tetap tertutup; dikonfirmasi ulang dengan
    dua lokus (D-39).
11. **Tatweel Bimas vs Tanzil sepakat pada rentang ini** (2:71 ×1, sisanya 0)
    — tidak ada tatweel ganda Bimas seperti pada 2:62 (D-43).

### §9.3 — Ringkasan angka akhir (terverifikasi giliran ini)

- Token: **101** (2:71 = 24; 2:72 = 10; 2:73 = 11; 2:74 = 37; 2:75 = 19).
  QAC = Quran.com API v4 = Tanzil, selisih 0. Bayna.co belum terverifikasi (404).
- Akar: **48 akar, 50 lema; 47 TERVALIDASI, 1 DRAF** (a-l-h warisan, 5 lokus).
  Tidak ada akar DRAF baru.
- Tatweel: **1×** (2:71 *al-ān*). Quran.com +5 tatweel vs Tanzil.
- Mushaf Madinah: **hlm. 11** (kelima ayat). Rukuk 9 = 2:62–2:71; rukuk 10
  bermula 2:72. Rub' 1 hizb 2 dibuka di 2:75; rub' 4 hizb 1 = 2:60–2:74.
- Waqf Tanzil vs Bimas berbeda pada 4 dari 5 ayat (hanya 2:75 sepakat).
- Tafsir: Hamka lengkap; Kemenag tahlili + ringkas lengkap; Al-Mishbah
  lengkap 2:71/74/75, sebagian 2:72–73.
- Kumulatif token Juz 1 s.d. 2:75 = **1.186** (998 + 87 + 101).

### §9.4 — Log verifikasi sesi ini (2026-11-30, UTC)

- Berkas Tanzil v1.1 asli: SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`, 6.266 baris — identik dengan dossier 2:26–30 s.d. 2:66–70.
- Koordinator memeriksa ulang kolom Arab Tanzil §3 dossier ini terhadap berkas Tanzil asli sesudah penulisan: 5/5 cocok byte-per-byte (2:71–2:75). Hitungan ulang koordinator dari berkas: token 24/10/11/37/19 = 101; tatweel 1× (2:71); waqf Tanzil ۖ×1 + ۗ×1 + ۚ×6 = 8; rub' ۞ 1 (2:75).
- Dossier ini disusun koordinator dengan menggabungkan keempat berkas kerja (§8) tanpa mengubah isi substantif tim, kecuali perbaikan yang dicatat di §9.1 (deret tatweel; status ʿ-l-n dan sh-r-y pada 2:76–80; penanda "(DRAF-lokus)" yang sudah tertutup).
- Tafsir yang dibaca pada giliran ini berasal dari reproduksi daring dan pemindaian (lihat §5) — nomor halaman cetak tetap DRAF; kitab tafsir fisik, cetakan LPMQ 2019, kitab qirā'āt primer, dan kitab i'rāb belum diperiksa ke kitab fisik/cetakan pada giliran ini.
- OpenClaw/Agent37 tidak dipakai pada giliran ini. Tidak ada tafsir kosong yang diisi dari tafsir lain. Tidak ada tabel qiraat yang dibuat dari ingatan.

---

*Akhir dossier QS 2:71–75. Dokumen ini adalah dossier DRAF internal lab; seluruh butir DRAF di atas harus diselesaikan atau diputuskan sebelum prototipe menyatakan rentang ini TERVALIDASI.*
