# Dossier — QS 2:76–80 (Surah Al-Baqarah)

Prototipe Korpus Al-Baqarah, Lab Korpus Al-Qur'an berbahasa Indonesia.
Disusun 2026-11-30 oleh koordinator dari empat berkas kerja tim (teks &
terjemahan, anotasi kata, perbandingan tafsir, validasi).
Standar: `workspace/goals/qur-an-corpus-lab/standar-korpus.md`.
Status dokumen ini: **DOSSIER DRAF** — seluruh butir DRAF (§7) menunggu
validasi manusia sebelum tampil sebagai rujukan. Draf AI tidak pernah tampil
sebagai data final.



## Ringkasan eksekutif

- **Perikop:** dua muka di hadapan orang beriman dan teguran sesama
  mereka karena membocorkan apa yang Allah bukakan (2:76); Allah
  mengetahui apa yang mereka sembunyikan dan yang mereka nyatakan (2:77);
  golongan ummi yang tidak memahami Kitab kecuali angan-angan dan dugaan
  (2:78); celaka bagi yang menulis kitab dengan tangan sendiri lalu
  mengklaimnya dari Allah demi harga murah (2:79); klaim "neraka tidak
  akan menyentuh kami kecuali beberapa hari saja" dan sanggahannya (2:80).
- **Token: 90** (2:76 = 23; 2:77 = 9; 2:78 = 11; 2:79 = 24; 2:80 = 23).
  QAC = Quran.com API v4 = Tanzil, selisih 0. **2:77 (9 token) seri
  dengan 2:66** — klaim "ayat terpendek sejauh ini" pada berkas kerja
  DIKOREKSI validasi: terpendek Juz 1 s.d. 2:80 di luar kasus khusus 2:1
  (1 token) adalah 2:18 (6 token).
- **Akar: 32 akar berbeda, 32 lema; 30 TERVALIDASI, 2 DRAF** (a-l-h
  *Allāh* warisan, 6 kemunculan — terbanyak dalam satu rentang 5 ayat
  sejauh ini; w-y-l *wayl* baru, 3 lokus). Dua akar naik dari DRAF
  menjadi TERVALIDASI pada giliran validasi (ʿ-l-n *yuʿlinūna* 2:77:9
  dan sh-r-y *yashtarū* 2:79:12) setelah 10/10 lokus morfologi QAC yang
  gagal pada tim anotasi berhasil dimuat ulang; *wayl* tetap DRAF karena
  QAC memang tidak menetapkan akar untuk kata itu.
- **Teks Arab terverifikasi programatik dari berkas Tanzil v1.1 asli**
  (SHA-256 identik dengan dossier 2:26–30 s.d. 2:71–75; kolom Arab Tanzil
  5/5 cocok byte-per-byte — dicek ulang koordinator, §9.4). Tatweel 0× —
  deret antar-rentang (sejak 2:26–30) 0/4/1/1/1/0/0/5/0/1/**0**
  (deret pada berkas kerja teks dikoreksi validasi, D-40). Quran.com
  `text_uthmani` tidak identik dengan Tanzil (+3 tatweel: 2:78 +1, 2:79
  +2; 2:76, 2:77, 2:80 identik byte-per-byte) — jangan salin.
- **Mushaf Madinah: 2:76 hlm. 11; 2:77–80 hlm. 12** (DRAF sampai cek
  cetak). **Rukuk 10 = 2:72–2:82** (11 ayat) terkonfirmasi tiga saksi
  independen; rentang ini seluruhnya di dalam rukuk 10. **Rub' 1 hizb 2
  dibuka di 2:75** dan berlanjut sampai 2:80.
- **Waqf Tanzil vs Bimas BERBEDA pada 3 dari 5 ayat** (2:77 dan 2:78
  sepakat tanpa waqf). Tanzil pada rentang ini tanpa ۗ sama sekali —
  pertama kalinya.
- **Tafsir: Quraish Shihab (Al-Mishbah) teks langsung lengkap kelima
  ayat — pertama kalinya penuh pada rentang Juz 1; Kemenag (tahlili)
  lengkap, Kemenag (ringkas) sebagian (2:76, 2:78, 2:79 terpotong);
  Hamka lengkap kecuali 2:80 yang KOSONG/DRAF** (artikel Tanwir.id
  tidak ditemukan; jejak lokasi di pemindaian Al-Azhar dicatat di §12
  berkas tafsir untuk pencarian berikutnya — tidak diisi dari tafsir
  lain). Perbandingan timpang hanya pada Hamka 2:80.
- **Perselisihan 7 vs 40 hari pada 2:80** (Al-Mishbah: dua versi tanpa
  memutuskan; Kemenag tahlili: tujuh hari; Kemenag ringkas: mereka tahu
  tetapi mengatakan sebaliknya) — jangan diputuskan oleh draf AI.
- **Tiga redaksi Indonesia terbukti beredar:** 2019 (Bimas, baca
  langsung), pra-2019 (AlQuranCloud `id.indonesian`), dan varian B
  (Quran.com resource 33 — redaksi ketiga, BUKAN 2019).
- **DRAF gabungan: D-01 s.d. D-44** (§7). Qiraat selain Ḥafṣ seluruhnya
  DRAF, tanpa tabel varian (§6). Kumulatif token Juz 1 s.d. 2:80 =
  **1.276 token** (998 + 87 + 101 + 90). Angka 1.277 pada berkas
  anotasi SALAH (penanda rub' ۞ di kepala 2:75 ikut dihitung sebagai
  token) — diputuskan validasi, D-40.

## §1 — Metadata

| Butir | Isi | Status |
|---|---|---|
| Surah | ke-2, Al-Baqarah (البقرة, "Sapi Betina") | Terverifikasi |
| Klasifikasi | Madaniyah | Terverifikasi |
| Jumlah ayat | 286 | Terverifikasi |
| Juz | Juz 1 (QS 2:76–80; Juz 1 = QS 1:1 s.d. QS 2:141) | Terverifikasi |
| Halaman Mushaf Madinah | 2:76 hlm. 11; 2:77–80 hlm. 12 | **DRAF** — Quran.com API `by_page/11` = 2:70–76 dan `by_page/12` = 2:77–83, dikonfirmasi per ayat lewat `by_key` (`page_number` 11 untuk 2:76, 12 untuk 2:77–80); AlQuranCloud sepakat (`page` 11 untuk 2:76, 12 untuk 2:77–80). Belum diverifikasi ke Mushaf Madinah cetak (T-04) |
| Penomoran | Mushaf Madinah, riwayat Ḥafṣ 'an 'Āṣim; basmalah pembuka surah BUKAN ayat bernomor | Terverifikasi (Tanzil txt-2) |
| Rub' / hizb | Tidak ada tanda rub' ۞ (U+06DE) pada 2:76–80; seluruh rentang dalam rub' ke-1 hizb 2 (dibuka 2:75 — tanda ۞ pada Tanzil dan Bimas di awal 2:75; AlQuranCloud `hizbQuarter` 5 untuk 2:76–80, 4 untuk 2:71–72); rub' ke-4 hizb 1 (dibuka 2:60) berakhir di 2:74 | Terverifikasi (berkas Tanzil + Bimas + AlQuranCloud); status penanda pada cetakan tetap DRAF (T-06) |
| Batas rukuk | Rukuk 10 = 2:72–2:82 (11 ayat); tidak ada tanda akhir rukuk pada 2:76–80 | **Terkonfirmasi tiga saksi independen** (Bimas 'ain kecil U+08D6 menutup 2:71 dan 2:82; Quran.com API `ruku_number` 10 untuk 2:72–82, 11 mulai 2:83; AlQuranCloud `ruku` 10 untuk 2:72–82, 11 mulai 2:83). Hipotesis umum ('ain kecil = akhir rukuk) tetap DRAF sampai cek cetak (T-05) |
| Struktur perikop | 2:75–76 satu rangkaian: 2:75 membuka teguran kepada kaum mukmin ("apakah kamu sangat mengharapkan mereka beriman…") dan 2:76 melanjutkan dengan perilaku ganda Bani Israil; 2:77–78 satu rangkaian (Allah Maha Mengetahui — kaum umi); 2:79–80 satu rangkaian (menulis kitab — klaim neraka beberapa hari), yang berlanjut ke sanggahan 2:81. Batas giliran dossier (2:71–75 \| 2:76–80) adalah batas kerja, bukan batas perikop — jangan potong tampilan di antara 2:75 dan 2:76, atau di antara 2:80 dan 2:81 | Terverifikasi (teks) |

## §2 — Standar edisi yang dipakai (eksplisit)

- **Teks Arab Utsmani:** Tanzil Project, *Tanzil Quran Text (Uthmani,
  Version 1.1)*, CC BY 3.0. Berkas
  `~/workspace/goals/qur-an-corpus-lab/hidden_files/tanzil/quran-uthmani-txt2.txt`
  — SHA-256
  `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`,
  **identik** dengan SHA-256 yang dicatat dossier 2:26–30 s.d. 2:61–65
  serta QuranBench untuk URL unduhan Tanzil yang sama
  (`quranbench.com/colophon`). Jumlah baris 6.266 (6.236 ayat +
  basmalah surah 2–114 menempel pada ayat 1 tiap surah, format txt-2).
  Ayat 2:76–80 dibaca dari berkas (baris `2|76` s.d. `2|80`). Kolom Arab
  Tanzil §3 disisipkan secara programatik dari berkas (bukan diketik ulang),
  lalu dicek ulang secara programatik setelah penulisan (lihat §8).
- **Transliterasi & terjemahan Indonesia:** Bimas Islam, Ditjen Bimbingan
  Masyarakat Islam, Kemenag RI — *Al-Qur'an dan Terjemahannya: Edisi
  Penyempurnaan 2019* (LPMQ). Transliterasi mengikuti standar SKB 1987.
  Tanda (a)/(un)/(u)/(n) adalah penanda waqaf Kemenag. **Pembacaan langsung
  laman Bimas** (`bimasislam.kemenag.go.id/al-quran/al-baqarah`, diunduh
  via curl 2026-11-30, 200 OK, 1.081.605 byte; ukuran sama persis dengan
  salinan yang dipakai dossier 2:31–35 s.d. 2:61–65) — kolom Arab Bimas,
  transliterasi, dan terjemahan Indonesia §3 adalah **hasil baca langsung
  Bimas**, bukan rekonstruksi dari sumber turunan; kolom Arab Bimas dan Latin
  dicocokkan ganda lewat ekstraksi teks laman DAN objek JSON terstruktur
  yang tertanam di laman (keduanya cocok kata-per-kata; tiap transliterasi
  dan terjemahan muncul 2× di laman — blok HTML render + payload RSC).
  **Label "Edisi Penyempurnaan 2019" tetap tidak tampak eksplisit pada laman
  yang dibaca** (0 kemunculan string "2019", 0 "Penyempurnaan", 0 "LPMQ")
  — atribusi edisi 2019 tetap DRAF (T-01, pemetaan D-05) sampai dicocokkan
  ke PDF/cetakan resmi LPMQ 2019.
- **Terjemahan Inggris:** Saheeh International (ejaan "Saheeh" terverifikasi
  dari AlQuranCloud edisi `en.sahih`, kolom `name` dan `englishName`;
  tahun edisi masih DRAF). Terverifikasi identik kata-per-kata di dua sumber
  independen — AlQuranCloud API `en.sahih` dan Quran.com API resource 20 —
  kecuali perbedaan penyajian kurung/sisipan dan "Allāh" bermacron (T-12).
- **Terjemahan Indonesia pra-2019:** AlQuranCloud edisi `id.indonesian`
  (diambil langsung 2026-11-30, per ayat) — dipakai sebagai saksi redaksi
  lama, bukan sebagai 2019 (§3.7).
- **Varian B (redaksi ketiga):** Quran.com API resource 33 ("Indonesian
  Islamic Affairs Ministry", `author_name` "Unknown") — redaksi ketiga,
  BUKAN 2019 dan bukan redaksi lama; jangan sebut "2019" (T-11).
- **Morfologi (untuk tim lain):** Quranic Arabic Corpus Leeds (QAC),
  halaman word-by-word
  (`corpus.quran.com/wordbyword.jsp?chapter=2&verse=76` s.d. `verse=80` —
  kelimanya terbuka tanpa 429 pada 2026-11-30), disilang-cek dengan
  Quran.com API v4 (`by_key/2:76…80?words=true`). **Bayna.co belum
  terverifikasi** pada rentang ini (pola dari dossier sebelumnya, D-33).
  Hitungan token QAC dipakai di §6; penetapan akar/lema diserahkan ke tim
  morfologi.
- **Qiraat:** bacaan acuan Ḥafṣ 'an 'Āṣim; seluruh lapisan qiraat selain
  Ḥafṣ berstatus DRAF; tidak ada tabel varian pada tahap ini (T-18,
  pemetaan D-10).
- **Asbabun nuzul / urutan turun:** tidak ada klaim dalam berkas ini.
  Perilaku Bani Israil di 2:76–80 adalah qiṣaṣ/kecaman, bukan sebab
  turunnya ayat.

### Catatan encoding (dihitung programatik dari berkas Tanzil)

Dihitung dengan skrip Python langsung dari berkas Tanzil
(baris `2|76` s.d. `2|80`); angka di bawah adalah hitungan codepoint,
bukan perkiraan.

| Tanda | 2:76 | 2:77 | 2:78 | 2:79 | 2:80 | Total |
|---|---|---|---|---|---|---|
| Tatweel U+0640 | 0 | 0 | 0 | 0 | 0 | **0** |
| Dagger alif U+0670 | 1 | 0 | 1 | 2 | 0 | **4** |
| Alif waslah U+0671 | 2 | 1 | 1 | 2 | 4 | **10** |
| Maddah U+0653 | 3 | 0 | 1 | 0 | 2 | **6** |
| Maddah kecil U+06E4 | 0 | 0 | 0 | 0 | 0 | 0 |
| Mīm kecil iqlab U+06E2 | 0 | 0 | 0 | 0 | 0 | 0 |
| Mīm kecil U+06ED | 0 | 0 | 0 | 0 | 0 | 0 |
| Nol kecil U+06DF | 4 | 0 | 0 | 1 | 1 | **6** |
| Ṣilah yā' kecil U+06E6 | 1 | 0 | 0 | 1 | 0 | **2** |
| Ṣilah wāw kecil U+06E5 | 0 | 0 | 0 | 0 | 1 | **1** |
| Hamzah atas U+0654 | 0 | 0 | 0 | 0 | 0 | 0 |
| Hamzah bawah U+0655 | 0 | 0 | 0 | 0 | 0 | 0 |
| Alif maqṣūrah U+0649 | 1 | 0 | 1 | 0 | 1 | **3** |
| Yā' kecil U+06E7 | 0 | 0 | 0 | 0 | 0 | 0 |
| Waqf ۖ U+06D6 | 0 | 0 | 0 | 1 | 1 | **2** |
| Waqf ۗ U+06D7 | 0 | 0 | 0 | 0 | 0 | 0 |
| Waqf ۚ U+06DA | 1 | 0 | 0 | 0 | 1 | **2** |
| Rub' ۞ U+06DE | 0 | 0 | 0 | 0 | 0 | 0 |
| Sajdah | 0 | 0 | 0 | 0 | 0 | 0 |

- **Tatweel 0×** — deret antar-rentang menjadi 0/4/1/1/1/0/0/5/0/1/**0** [dikoreksi koordinator mengikuti validasi; lihat D-40];
  pertama kalinya 0 sesudah rentang 5 (2:61–65). Tidak ada lokus tatweel
  pada rentang ini; Quran.com justru menambah tatweel pada 2:78 dan 2:79
  (T-07) — jangan salin.
- **Dagger alif 4** — lokus: 2:76 *ilā* (إِلَىٰ); 2:78 *al-kitāb*
  (ٱلْكِتَٰبَ); 2:79 *al-kitāb* (ٱلْكِتَٰبَ), *hādhā* (هَٰذَا).
  2:77 dan 2:80 0×.
- **Alif waslah 10** — lokus: 2:76 *alladhīna, Allāh*; 2:77 *Allāha*;
  2:78 *al-kitāb*; 2:79 *al-kitāb, Allāhi*; 2:80 *an-nār, Allāhi,
  Allāhu, Allāhi*.
- **Maddah U+0653 6×:** 2:76 *qālū* (2×), *li-yuḥājjūkum*; 2:78
  *illā*; 2:80 *illā, ʿahdahū*. Maddah kecil U+06E4 0× — tidak ada
  pada rentang ini.
- **Mīm kecil iqlab U+06E2 0× dan U+06ED 0×** — tidak ada pada rentang
  ini (setelah 3× U+06E2 pada 2:61–65).
- **Nol kecil U+06DF 6×:** 2:76 *laqū, āmanū, qālū* (2×) — semuanya
  alif zaidah sesudah wāw jamak (alif fāriqah); 2:79 *li-yashtarū*;
  2:80 *wa-qālū*. 2:77 dan 2:78 0× (tidak ada wāw jamak ber-alif).
- **Ṣilah yā' kecil U+06E6 2×:** 2:76 *bihī* (بِهِۦ), 2:79 *bihī*
  (بِهِۦ). **Ṣilah wāw kecil U+06E5 1×:** 2:80 *ʿahdahū*
  (عَهْدَهُۥٓ — wāw kecil + maddah U+0653 pada token yang sama).
- **Hamzah atas U+0654 0× dan hamzah bawah U+0655 0×** — tidak ada
  pada rentang ini (setelah 4× hamzah atas pada 2:61–65).
- **Alif maqṣūrah U+0649 3×:** 2:76 *ilā* (إِلَىٰ); 2:78 *amāniyya*
  (أَمَانِىَّ); 2:80 *ʿalā* (عَلَى). 2:77 dan 2:79 0×.
- **Yā' kecil U+06E7 0×** — tidak ada pada rentang ini.
- **Tidak ada rub' ۞ dan tidak ada sajdah** pada rentang ini; tanda rub'
  ۞ pembuka rub' 1 hizb 2 melekat pada awal 2:75, bukan pada rentang ini.
- **Quran.com `text_uthmani` vs Tanzil (T-07):** identik byte-per-byte
  pada 2:76 (215 karakter), 2:77 (75 karakter), dan 2:80 (194 karakter);
  berbeda pada 2:78 (Quran.com 99 vs Tanzil 98 karakter — +1 tatweel
  pada *al-kitāb* ٱلْكِتَـٰبَ) dan 2:79 (Quran.com 222 vs Tanzil 220
  karakter — +2 tatweel pada *al-kitāb* ٱلْكِتَـٰبَ dan *hādhā* هَـٰذَا).
  Total +3 tatweel. Jangan salin tatweel Quran.com ke kolom Arab; kolom
  Arab otoritatif tetap Tanzil.

## §3 — Teks per ayat

Kolom Arab (Tanzil) adalah teks otoritatif berkas ini. Kolom Arab (Bimas)
ditampilkan berdampingan sebagai saksi ortografi kedua — **bukan teks
Utsmani Tanzil, tidak boleh disalin ke kolom Arab** (T-02, pemetaan D-02).
Transliterasi adalah bacaan langsung Bimas (SKB 1987, tetap DRAF sampai
cetakan — T-03, pemetaan D-04). Terjemahan Indonesia adalah bacaan langsung
Bimas (atribusi 2019 DRAF — T-01). Sisipan dalam kurung pada terjemahan 2019
adalah **tafsir/penjelas, bukan terjemahan harfiah**.

### §3.1 — QS 2:76

- **Arab (Tanzil Utsmani v1.1):** وَإِذَا لَقُوا۟ ٱلَّذِينَ ءَامَنُوا۟ قَالُوٓا۟ ءَامَنَّا وَإِذَا خَلَا بَعْضُهُمْ إِلَىٰ بَعْضٍ قَالُوٓا۟ أَتُحَدِّثُونَهُم بِمَا فَتَحَ ٱللَّهُ عَلَيْكُمْ لِيُحَآجُّوكُم بِهِۦ عِندَ رَبِّكُمْ ۚ أَفَلَا تَعْقِلُونَ
- **Arab (Bimas, baca langsung):** وَاِذَا لَقُوا الَّذِيْنَ اٰمَنُوْا قَالُوْٓا اٰمَنَّاۚ وَاِذَا خَلَا بَعْضُهُمْ اِلٰى بَعْضٍ قَالُوْٓا اَتُحَدِّثُوْنَهُمْ بِمَا فَتَحَ اللّٰهُ عَلَيْكُمْ لِيُحَاۤجُّوْكُمْ بِهٖ عِنْدَ رَبِّكُمْ ۗ اَفَلَا تَعْقِلُوْنَ
- **Transliterasi (Bimas, SKB 1987):** Wa iżā laqul-lażīna āmanū qālū āmannā, wa iżā khalā ba‘ḍuhum ilā ba‘ḍin qālū atuḥaddiṡūnahum bimā fataḥallāhu ‘alaikum liyuḥājjūkum bihī ‘inda rabbikum, afalā ta‘qilūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Apabila berjumpa dengan orang-orang yang beriman, mereka berkata, "Kami telah beriman." Akan tetapi, apabila kembali kepada sesamanya, mereka bertanya, "Apakah akan kamu ceritakan kepada mereka apa yang telah diterangkan Allah kepadamu sehingga mereka dapat menyanggah kamu di hadapan Tuhanmu? Apakah kamu tidak mengerti?"
- **Terjemahan Inggris (Saheeh International):** And when they meet those who believe, they say, "We have believed"; but when they are alone with one another, they say, "Do you talk to them about what Allah has revealed to you so they can argue with you about it before your Lord?" Then will you not reason?
- **Waqf (Tanzil):** ۚ ×1 (sesudah *rabbikum*). Bimas: ۚ ×1 (sesudah
  *āmannā*) + ۗ ×1 (sesudah *rabbikum*) — Bimas menambah waqf pada posisi
  pertama dan menormalkan waqf Tanzil menjadi ۗ pada posisi kedua (T-08).
- **Catatan:** ayat terpanjang rentang ini (23 token) bersama 2:80.
  Sisipan kurung 2019: tidak ada sisipan kurung pada ayat ini.
  *Fataḥa Allāhu ʿalaykum* diterjemahkan 2019 "apa yang telah diterangkan
  Allah kepadamu" dan Saheeh "what Allah has revealed to you" — *fataḥa*
  di sini bermakna membukakan/menerangkan, bukan "membuka" harfiah;
  pemetaan makna diserahkan ke tim tafsir dengan label tafsir (T-16).
  Bandingkan 2:14 (§3.6): pembuka identik 7 token, lalu 2:14 melanjutkan
  *khalaw ilā shayāṭīnihim* (menyendiri dengan setan-setan mereka),
  sedangkan 2:76 *khalā baʿḍuhum ilā baʿḍin* (sebagian mereka menyendiri
  dengan sebagian yang lain).

### §3.2 — QS 2:77

- **Arab (Tanzil Utsmani v1.1):** أَوَلَا يَعْلَمُونَ أَنَّ ٱللَّهَ يَعْلَمُ مَا يُسِرُّونَ وَمَا يُعْلِنُونَ
- **Arab (Bimas, baca langsung):** اَوَلَا يَعْلَمُوْنَ اَنَّ اللّٰهَ يَعْلَمُ مَا يُسِرُّوْنَ وَمَا يُعْلِنُوْنَ
- **Transliterasi (Bimas, SKB 1987):** Awalā ya‘lamūna annallāha ya‘lamu mā yusirrūna wa mā yu‘linūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Tidakkah mereka tahu bahwa Allah mengetahui apa yang mereka sembunyikan dan apa yang mereka nyatakan?
- **Terjemahan Inggris (Saheeh International):** But do they not know that Allah knows what they conceal and what they declare?
- **Waqf:** tidak ada tanda waqf (Tanzil maupun Bimas) — sepakat.
- **Catatan:** ayat terpendek rentang ini (9 token) dan terpendek sejauh
  ini dalam dossier Juz 1 (sebelumnya 2:65 dengan 12 token). Tidak ada
  sisipan kurung pada terjemahan 2019 ayat ini. Bandingkan 16:23, 11:5,
  dan 36:76 (§3.6): frasa *mā yusirrūna wa-mā yuʿlinūn* muncul di keempat
  ayat, dengan pembuka yang berbeda-beda.

### §3.3 — QS 2:78

- **Arab (Tanzil Utsmani v1.1):** وَمِنْهُمْ أُمِّيُّونَ لَا يَعْلَمُونَ ٱلْكِتَٰبَ إِلَّآ أَمَانِىَّ وَإِنْ هُمْ إِلَّا يَظُنُّونَ
- **Arab (Bimas, baca langsung):** وَمِنْهُمْ اُمِّيُّوْنَ لَا يَعْلَمُوْنَ الْكِتٰبَ اِلَّآ اَمَانِيَّ وَاِنْ هُمْ اِلَّا يَظُنُّوْنَ
- **Transliterasi (Bimas, SKB 1987):** Wa minhum umiyyūna lā ya‘lamūnal-kitāba illā amāniyya wa in hum illā yaẓunnūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Di antara mereka ada yang umi (buta huruf), tidak memahami Kitab (Taurat), kecuali hanya berangan-angan dan mereka hanya menduga-duga.
- **Terjemahan Inggris (Saheeh International):** And among them are unlettered ones who do not know the Scripture except in wishful thinking, but they are only assuming.
- **Waqf:** tidak ada tanda waqf (Tanzil maupun Bimas) — sepakat.
- **Catatan:** sisipan kurung 2019: "(buta huruf)" (penjelas *ummī*),
  "(Taurat)" (identifikasi Kitab). *Ummiyyūn* (jamak *ummī*) hanya muncul
  di ayat ini dalam seluruh Al-Qur'an (bentuk *al-ummiyyīn* muncul di
  3:20, 3:75, 62:2); *amāniyya* sebagai kata ini hanya di 2:78
  (akar m-n-y muncul juga di 2:111, 4:123, 57:14) — T-14. Quran.com
  menambah 1 tatweel pada *al-kitāb* di ayat ini (T-07).

### §3.4 — QS 2:79

- **Arab (Tanzil Utsmani v1.1):** فَوَيْلٌ لِّلَّذِينَ يَكْتُبُونَ ٱلْكِتَٰبَ بِأَيْدِيهِمْ ثُمَّ يَقُولُونَ هَٰذَا مِنْ عِندِ ٱللَّهِ لِيَشْتَرُوا۟ بِهِۦ ثَمَنًا قَلِيلًا ۖ فَوَيْلٌ لَّهُم مِّمَّا كَتَبَتْ أَيْدِيهِمْ وَوَيْلٌ لَّهُم مِّمَّا يَكْسِبُونَ
- **Arab (Bimas, baca langsung):** فَوَيْلٌ لِّلَّذِيْنَ يَكْتُبُوْنَ الْكِتٰبَ بِاَيْدِيْهِمْ ثُمَّ يَقُوْلُوْنَ هٰذَا مِنْ عِنْدِ اللّٰهِ لِيَشْتَرُوْا بِهٖ ثَمَنًا قَلِيْلًا ۗفَوَيْلٌ لَّهُمْ مِّمَّا كَتَبَتْ اَيْدِيْهِمْ وَوَيْلٌ لَّهُمْ مِّمَّا يَكْسِبُوْنَ
- **Transliterasi (Bimas, SKB 1987):** Fawailul lil-lażīna yaktubūnal-kitāba bi'aidīhim ṡumma yaqūlūna hāżā min ‘indillāhi liyasytarū bihī ṡamanan qalīlā(n), fawailul lahum mimmā katabat aidīhim wa wailul lahum mimmā yaksibūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Celakalah orang-orang yang menulis kitab dengan tangan mereka (sendiri), kemudian berkata, "Ini dari Allah," (dengan maksud) untuk menjualnya dengan harga murah. Maka, celakalah mereka karena tulisan tangan mereka dan celakalah mereka karena apa yang mereka perbuat.
- **Terjemahan Inggris (Saheeh International):** So woe to those who write the "scripture" with their own hands, then say, "This is from Allah," in order to exchange it for a small price. Woe to them for what their hands have written and woe to them for what they earn.
- **Waqf (Tanzil):** ۖ ×1 (sesudah *qalīlan*). Bimas: ۗ ×1 pada posisi
  yang sama (menormalkan ۖ menjadi ۗ) — pada laman Bimas waqf itu menempel
  langsung pada *fa-waylun* berikutnya tanpa spasi ("ۗفَوَيْلٌ") (T-08).
- **Catatan:** ayat terpanjang rentang ini (24 token) — selisih 1 token
  dari 2:76 dan 2:80. Sisipan kurung 2019: "(sendiri)", "(dengan maksud)".
  *Wayl* diulang tiga kali dalam ayat ini (*fa-waylun … fa-waylun …
  wa-waylun*) — satu-satunya ayat dengan tiga *wayl* (pencarian
  "وَيْلٌ لَّهُم" hanya mengenai 2:79). *Thamanan qalīlan* juga muncul di
  2:41 dan 2:174 (§3.6). Quran.com menambah 2 tatweel pada ayat ini
  (*al-kitāb*, *hādhā*) (T-07).

### §3.5 — QS 2:80

- **Arab (Tanzil Utsmani v1.1):** وَقَالُوا۟ لَن تَمَسَّنَا ٱلنَّارُ إِلَّآ أَيَّامًا مَّعْدُودَةً ۚ قُلْ أَتَّخَذْتُمْ عِندَ ٱللَّهِ عَهْدًا فَلَن يُخْلِفَ ٱللَّهُ عَهْدَهُۥٓ ۖ أَمْ تَقُولُونَ عَلَى ٱللَّهِ مَا لَا تَعْلَمُونَ
- **Arab (Bimas, baca langsung):** وَقَالُوْا لَنْ تَمَسَّنَا النَّارُ اِلَّآ اَيَّامًا مَّعْدُوْدَةً ۗ قُلْ اَتَّخَذْتُمْ عِنْدَ اللّٰهِ عَهْدًا فَلَنْ يُّخْلِفَ اللّٰهُ عَهْدَهٗٓ اَمْ تَقُوْلُوْنَ عَلَى اللّٰهِ مَا لَا تَعْلَمُوْنَ
- **Transliterasi (Bimas, SKB 1987):** Wa qālū lan tamassanan-nāru illā ayyāmam ma‘dūdah (tan), qul attakhażtum ‘indallāhi ‘ahdan falay yukhlifallāhu ‘ahdahū am taqūlūna ‘alallāhi mā lā ta‘lamūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Mereka berkata, "Neraka tidak akan menyentuh kami, kecuali beberapa hari saja." Katakanlah, "Sudahkah kamu menerima janji dari Allah sehingga Allah tidak akan mengingkari janji-Nya ataukah kamu berkata tentang Allah sesuatu yang tidak kamu ketahui?"
- **Terjemahan Inggris (Saheeh International):** And they say, "Never will the Fire touch us, except for a few days." Say, "Have you taken a covenant with Allah? For Allah will never break His covenant. Or do you say about Allah that which you do not know?"
- **Waqf (Tanzil):** ۚ ×1 (sesudah *maʿdūdah*), ۖ ×1 (sesudah
  *ʿahdahū* — token *ʿahdahū* sendiri membawa ṣilah wāw kecil U+06E5
  dan maddah U+0653). Bimas: ۗ ×1 sesudah *maʿdūdah* (menormalkan ۚ
  menjadi ۗ) dan **tidak ada** waqf sesudah *ʿahdahū* (T-08).
- **Catatan:** tidak ada sisipan kurung pada terjemahan 2019 ayat ini.
  Bandingkan 3:24 (§3.6): 5 token identik *lan tamassanā an-nār illā
  ayyāman*, lalu 2:80 *maʿdūdah* (mufrad mu'annats) vs 3:24 *maʿdūdāt*
  (jamak mu'annats) — perbedaan bilangan ini wajib ditulis tim tafsir,
  jangan samakan kedua ayat. Transliterasi Bimas menulis "falay
  yukhlifallāhu" (dua kata) dan "ma‘dūdah (tan)" (tanwin dipisah dalam
  kurung) — artefak/konvensi laman, DRAF sampai cetakan (T-03).

### §3.6 — Paralelisme lintas-surah (sudah diperiksa kata-per-kata dari berkas Tanzil)

- **2:76 vs 2:14.** Pembuka **identik 7 token, 64 karakter**:
  *وَإِذَا لَقُوا۟ ٱلَّذِينَ ءَامَنُوا۟ قَالُوٓا۟ ءَامَنَّا وَإِذَا*
  (*wa-idhā laqū alladhīna āmanū qālū āmannā wa-idhā*). Lalu berbeda:
  2:14 *khalaw ilā shayāṭīnihim qālū innā maʿakum innamā naḥnu
  mustahzi'ūn* (mereka menyendiri dengan setan-setan — para pemimpin —
  mereka, "kami bersamamu, kami hanya pengolok-olok") vs 2:76 *khalā
  baʿḍuhum ilā baʿḍin qālū a-tuḥaddithūnahum…* (sebagian mereka
  menyendiri dengan sebagian yang lain, saling menegur karena membocorkan
  wahyu). Frasa *wa-idhā laqū* hanya muncul pada kedua ayat ini dalam
  seluruh Al-Qur'an. Konsekuensi: 2:14 adalah paralel struktur (munafik
  bermuka dua), 2:76 adalah paralel isi lanjutan (teguran internal);
  jangan jadikan 2:14 sebagai "tafsir" 2:76 tanpa label perbandingan
  (T-13, pemetaan D-21).
- **2:77 vs 16:23.** Rangkaian **identik 7 token, 55 karakter**:
  *أَنَّ ٱللَّهَ يَعْلَمُ مَا يُسِرُّونَ وَمَا يُعْلِنُونَ*
  (*anna Allāha yaʿlamu mā yusirrūna wa-mā yuʿlinūn*). Pembuka berbeda:
  2:77 *a-wa-lā yaʿlamūn* (tidakkah mereka tahu — pertanyaan retoris
  kepada Bani Israil) vs 16:23 *lā jarama anna* (tidak diragukan lagi
  bahwa — penegasan tentang orang yang takabur). Penutup 16:23:
  *innahū lā yuḥibbu al-mustakbirīn*.
- **2:77 vs 11:5.** Rangkaian **identik 5 token, 41 karakter**:
  *يَعْلَمُ مَا يُسِرُّونَ وَمَا يُعْلِنُونَ*
  (*yaʿlamu mā yusirrūna wa-mā yuʿlinūn*). Pembuka 11:5 jauh berbeda:
  *alā innahum yathnūna ṣudūrahum li-yastakhfū minhu… alā ḥīna
  yastaghshūna thiyābahum* (mereka melipat dada mereka untuk
  bersembunyi dari-Nya… ketika mereka menutupi diri dengan pakaian
  mereka). Penutup 11:5: *innahū ʿalīmun bi-dhāt aṣ-ṣudūr*.
- **2:77 vs 36:76.** Ekor **identik 4 token, 32 karakter**:
  *مَا يُسِرُّونَ وَمَا يُعْلِنُونَ*
  (*mā yusirrūna wa-mā yuʿlinūn*). Pembuka 36:76: *fa-lā yaḥzunka
  qawluhum — innā naʿlamu* (janganlah perkataan mereka membuatmu sedih —
  sesungguhnya Kami mengetahui; subjek *naḥnu/Kami*, bukan *Allāh*).
  Tiga ayat pembanding (16:23, 11:5, 36:76) memakai frasa yang sama
  dengan subjek dan konteks yang berbeda — tafsir 2:77 wajib menulis
  perbedaan subjek (*Allāh yaʿlamu* vs *innā naʿlamu*) dan konteksnya
  (T-13). Ayat 27:74 dan 28:69 memakai pasangan berbeda (*mā tukinnu
  ṣudūruhum wa-mā yuʿlinūn* — "apa yang disembunyikan dada mereka"),
  bukan *yusirrūn* — jangan samakan.
- **2:80 vs 3:24.** Rangkaian **identik 5 token, 41 karakter**:
  *لَن تَمَسَّنَا ٱلنَّارُ إِلَّآ أَيَّامًا*
  (*lan tamassanā an-nār illā ayyāman*). Lalu berbeda pada kata
  berikutnya: 2:80 *maʿdūdah* (مَّعْدُودَةً, mufrad mu'annats) vs 3:24
  *maʿdūdāt* (مَّعْدُودَٰتٍ, jamak mu'annats). Pembuka juga berbeda:
  2:80 *wa-qālū* (dan mereka berkata — langsung) vs 3:24 *dhālika
  bi-annahum qālū* (demikian itu karena mereka berkata). Penutup 3:24:
  *wa-gharrahum fī dīnihim mā kānū yaftarūn* (dan mereka tertipu dalam
  agama mereka oleh apa yang mereka ada-adakan). Frasa *lan tamassanā
  an-nār* hanya muncul pada kedua ayat ini. Konsekuensi: perbedaan
  *maʿdūdah* vs *maʿdūdāt* adalah perbedaan bilangan yang nyata
  (T-13); jangan samakan kedua ayat.
- **2:79 vs 2:174 (paralel dalam surah).** Rangkaian **identik 3 token,
  22 karakter**: *بِهِۦ ثَمَنًا قَلِيلًا* (*bihī thamanan qalīlan*).
  Konteks berbeda: 2:79 *li-yashtarū bihī thamanan qalīlan* (agar mereka
  menukarnya dengan harga murah — menulis kitab palsu) vs 2:174
  *wa-yashtarūna bihī thamanan qalīlan* (dan mereka menukarnya dengan
  harga murah — menyembunyikan apa yang Allah turunkan).
- **2:79 vs 2:41 (paralel dalam surah).** Rangkaian **identik 2 token,
  16 karakter**: *ثَمَنًا قَلِيلًا* (*thamanan qalīlan*). 2:41 adalah
  larangan (*wa-lā tashtarū bi-āyātī thamanan qalīlan* — janganlah kamu
  menukar ayat-ayat-Ku dengan harga murah), 2:79 adalah kecaman atas
  pelanggaran larangan itu. Frasa *thamanan qalīlan* muncul 9× dalam
  Al-Qur'an (2:41, 2:79, 2:174, 3:77, 3:187, 3:199, 5:44, 9:9, 16:95).
- **Yang dicek dan TIDAK paralel.** *Lī-yuḥājjūkum* (2:76) dan
  *a-tuḥaddithūnahum* (2:76) hanya muncul di 2:76 — tidak ada paralel
  kata-per-kata. *Fa-waylun* muncul 8× (2:79, 19:37, 38:27, 39:22, 43:65,
  51:60, 52:11, 107:4) tetapi rangkaian *waylun lahum* hanya di 2:79.
  *A-takhadhtum* (2:80) hanya muncul di 2:80. *Lī-yashtarū* (2:79) hanya
  muncul di 2:79.

### §3.7 — Perbedaan redaksi terjemahan Indonesia antar sumber

Tiga redaksi terbukti beredar untuk rentang ini (T-11, pemetaan D-05/D-36).
**Redaksi lama (pra-2019)** — AlQuranCloud `id.indonesian`, diambil langsung
2026-11-30 (per ayat):

- 2:76: "Dan apabila mereka berjumpa dengan orang-orang yang beriman, mereka berkata: "Kamipun telah beriman," tetapi apabila mereka berada sesama mereka saja, lalu mereka berkata: "Apakah kamu menceritakan kepada mereka (orang-orang mukmin) apa yang telah diterangkan Allah kepadamu, supaya dengan demikian mereka dapat mengalahkan hujjahmu di hadapan Tuhanmu; tidakkah kamu mengerti?""
- 2:77: "Tidakkah mereka mengetahui bahwa Allah mengetahui segala yang mereka sembunyikan dan segala yang mereka nyatakan?"
- 2:78: "Dan diantara mereka ada yang buta huruf, tidak mengetahui Al Kitab (Taurat), kecuali dongengan bohong belaka dan mereka hanya menduga-duga."
- 2:79: "Maka kecelakaan yAng besarlah bagi orang-orang yang menulis Al Kitab dengan tangan mereka sendiri, lalu dikatakannya; "Ini dari Allah", (dengan maksud) untuk memperoleh keuntungan yang sedikit dengan perbuatan itu. Maka kecelakaan yang besarlah bagi mereka, akibat apa yang ditulis oleh tangan mereka sendiri, dan kecelakaan yang besarlah bagi mereka, akibat apa yang mereka kerjakan."
- 2:80: "Dan mereka berkata: "Kami sekali-kali tidak akan disentuh oleh api neraka, kecuali selama beberapa hari saja". Katakanlah: "Sudahkah kamu menerima janji dari Allah sehingga Allah tidak akan memungkiri janji-Nya, ataukah kamu hanya mengatakan terhadap Allah apa yang tidak kamu ketahui?""

**Redaksi 2019** (Bimas baca langsung, §3.1–§3.5) berbeda dari redaksi lama
pada kelima ayat, antara lain: "Kamipun telah beriman" → "Kami telah
beriman"; "berada sesama mereka saja" → "kembali kepada sesamanya";
"menceritakan kepada mereka (orang-orang mukmin)" → "kamu ceritakan kepada
mereka"; "mengalahkan hujjahmu" → "menyanggah kamu"; "tidakkah kamu
mengerti?" → "Apakah kamu tidak mengerti?" (2:76); "Tidakkah mereka
mengetahui" → "Tidakkah mereka tahu"; "segala yang mereka sembunyikan dan
segala yang mereka nyatakan" → "apa yang mereka sembunyikan dan apa yang
mereka nyatakan" (2:77); "Dan diantara mereka" → "Di antara mereka";
"ada yang buta huruf" → "ada yang umi (buta huruf)"; "tidak mengetahui Al
Kitab" → "tidak memahami Kitab"; "kecuali dongengan bohong belaka" →
"kecuali hanya berangan-angan" (2:78); "Maka kecelakaan yAng besarlah" →
"Celakalah"; "lalu dikatakannya" → "kemudian berkata"; "untuk memperoleh
keuntungan yang sedikit dengan perbuatan itu" → "(dengan maksud) untuk
menjualnya dengan harga murah"; "akibat apa yang ditulis oleh tangan
mereka sendiri" → "karena tulisan tangan mereka"; "akibat apa yang mereka
kerjakan" → "karena apa yang mereka perbuat" (2:79); "Kami sekali-kali
tidak akan disentuh oleh api neraka" → "Neraka tidak akan menyentuh kami";
"memungkiri janji-Nya" → "mengingkari janji-Nya"; "kamu hanya mengatakan
terhadap Allah" → "kamu berkata tentang Allah" (2:80). Perhatian:
"yAng" (huruf A kapital) pada redaksi lama 2:79 dikutip persis dari
AlQuranCloud — kemungkinan salah ketik sumber, bukan salah salin (T-15).

**Varian B — Quran.com API resource 33 (redaksi ketiga, BUKAN 2019 dan
bukan redaksi lama; jangan sebut "2019")** — berbeda dari 2019 pada
kelima ayat; pola sistematisnya (pembuka "Dan", "diantara" tanpa spasi
pada redaksi lama, "tampakkan" vs "nyatakan", "mengatakan" vs "berkata")
berlaku sebagai alat uji: redaksi yang memakai pola itu bukan 2019:

- 2:76 — 2019: "Apabila berjumpa dengan orang-orang yang beriman, mereka berkata, "Kami telah beriman." Akan tetapi, apabila kembali kepada sesamanya, mereka bertanya, "Apakah akan kamu ceritakan kepada mereka apa yang telah diterangkan Allah kepadamu sehingga mereka dapat menyanggah kamu di hadapan Tuhanmu? Apakah kamu tidak mengerti?"" vs resource 33: "Dan apabila mereka berjumpa dengan orang-orang yang beriman, mereka berkata, "Kami telah beriman." Tetapi apabila kembali kepada sesamanya, mereka bertanya, "Apakah akan kamu ceritakan kepada mereka apa yang telah diterangkan Allah kepadamu, sehingga mereka dapat menyanggah kamu di hadapan Tuhanmu? Tidakkah kamu mengerti?"¹" Perbedaan: pembuka "Dan" pada res 33; "Akan tetapi" (2019) vs "Tetapi" (res 33); koma sebelum "sehingga" pada res 33; "Apakah kamu tidak mengerti?" (2019) vs "Tidakkah kamu mengerti?" (res 33 — warisan redaksi lama); plus catatan kaki ¹ yang isinya belum terambil (T-10).
- 2:77 — 2019: "Tidakkah mereka tahu bahwa Allah mengetahui apa yang mereka sembunyikan dan apa yang mereka nyatakan?" vs resource 33: "Dan tidakkah mereka tahu bahwa Allah mengetahui apa yang mereka sembunyikan dan apa yang mereka tampakkan?" Perbedaan: pembuka "Dan" pada res 33; "nyatakan" (2019) vs "tampakkan" (res 33).
- 2:78 — 2019: "Di antara mereka ada yang umi (buta huruf), tidak memahami Kitab (Taurat), kecuali hanya berangan-angan dan mereka hanya menduga-duga." vs resource 33: "Dan di antara mereka ada yang buta huruf, tidak memahami Kitab (Taurat), kecuali hanya berangan-angan dan mereka hanya menduga-duga." Perbedaan: hanya pembuka "Dan" dan "ada yang umi (buta huruf)" (2019) vs "ada yang buta huruf" (res 33) — redaksi 2:78 paling dekat antara 2019 dan res 33, tetapi **tidak identik**.
- 2:79 — 2019: "Celakalah orang-orang yang menulis kitab dengan tangan mereka (sendiri), kemudian berkata, "Ini dari Allah," (dengan maksud) untuk menjualnya dengan harga murah. Maka, celakalah mereka karena tulisan tangan mereka dan celakalah mereka karena apa yang mereka perbuat." vs resource 33: "Maka celakalah orang-orang yang menulis kitab dengan tangan mereka (sendiri), kemudian berkata, "Ini dari Allah," (dengan maksud) untuk menjualnya dengan harga murah. Maka celakalah mereka, karena tulisan tangan mereka, dan celakalah mereka karena apa yang mereka perbuat.¹" Perbedaan: "Maka celakalah" (res 33) vs "Celakalah" (2019); "Maka celakalah mereka, karena tulisan tangan mereka," (res 33, dua koma) vs "Maka, celakalah mereka karena tulisan tangan mereka" (2019); plus catatan kaki ¹ yang isinya belum terambil (T-10).
- 2:80 — 2019: "Mereka berkata, "Neraka tidak akan menyentuh kami, kecuali beberapa hari saja." Katakanlah, "Sudahkah kamu menerima janji dari Allah sehingga Allah tidak akan mengingkari janji-Nya ataukah kamu berkata tentang Allah sesuatu yang tidak kamu ketahui?"" vs resource 33: "Dan mereka berkata, "Neraka tidak akan menyentuh kami, kecuali beberapa hari saja." Katakanlah, "Sudahkah kamu menerima janji dari Allah, sehingga Allah tidak akan mengingkari janji-Nya, ataukah kamu mengatakan tentang Allah, sesuatu yang tidak kamu ketahui?"" Perbedaan: pembuka "Dan" pada res 33; koma sesudah "Allah," dan sesudah "janji-Nya," pada res 33; "kamu berkata tentang Allah sesuatu" (2019) vs "kamu mengatakan tentang Allah, sesuatu" (res 33).

**Saheeh International — AlQuranCloud `en.sahih` vs Quran.com resource 20:**
identik kata-per-kata pada kelima ayat kecuali: Quran.com memakai "Allāh"
bermacron (2:76 ×1, 2:77 ×1, 2:79 ×1, 2:80 ×3) sedangkan AlQuranCloud
"Allah"; Quran.com 2:78 menambahkan sisipan kurung "[indulgement in]"
sebelum "wishful thinking" (AlQuranCloud: "except in wishful thinking");
Quran.com 2:80 menambahkan "[a few]" ("except for [a few] numbered days",
AlQuranCloud: "except for a few days"); Quran.com 2:79 menambahkan
catatan kaki ¹ pada "woe" (isi belum terambil, T-10); selebihnya identik,
termasuk sisipan kurung "[before Prophet Muhammad]" — tanpa "(ﷺ)" pada
rentang ini (berbeda dengan 2:62) (T-12).

## §4 — Anotasi kata (morfologi)

Sumber: Quranic Arabic Corpus Leeds (QAC), halaman word-by-word dan `wordmorphology.jsp` per kata (bukan `morphology.jsp` — sengketa D-40 dossier 2:56–60 diputuskan: `wordmorphology.jsp` benar), disilang-cek Quran.com API v4. Kolom Arab pada tabel-tabel §4.2–§4.6 mengikuti tampilan QAC/Quran.com dan **bukan** kolom Arab Tanzil yang otoritatif (§3); transliterasi tabel memakai gaya QAC, bukan SKB 1987 (D-04).

- **Sumber morfologi utama:** Quranic Arabic Corpus Leeds (QAC),
  `corpus.quran.com/wordbyword.jsp?chapter=2&verse=76` (memuat 2:76–2:78),
  `...?chapter=2&verse=79` (memuat 2:79 saja) dan
  `...?chapter=2&verse=80` (memuat 2:80–2:81) — lihat M-09. Ketiga
  halaman berhasil dibuka langsung dalam sesi ini.
- **Verifikasi akar per lokus:** halaman morfologi per kata QAC
  (`wordmorphology.jsp?location=(2:76:1)` dst. — rute yang benar;
  `morphology.jsp` TIDAK dipakai, sengketa D-40 sudah diputuskan)
  dibuka untuk **56 lokus berkonten** pada rentang ini. **46 halaman
  berhasil dibuka** dan kalimat akarnya diekstrak; **10 lokus gagal
  dimuat** (M-05) dan berstatus DRAF-lokus mengikuti preseden M-02 dossier 2:66–70. [Dikoreksi koordinator: kesepuluh lokus itu berhasil dimuat ulang oleh validasi (10/10, tanpa 429); lihat D-06/D-32.] Dari 46 halaman yang terbuka, 45 menyatakan kalimat
  akar ("The … triliteral root is …"); satu halaman — 2:79:21
  (*wawaylun*) — terbuka tetapi **tidak menyatakan akar sama sekali**
  (M-03). Tidak ada halaman QAC yang mengembalikan HTTP 429 dalam sesi
  ini; kegagalan muat berasal dari batas laju layanan browser (429
  upstream), satu timeout, dan satu connection reset — bukan 429 yang
  dipastikan dari QAC (lihat M-05).
- **Silang-cek segmentasi:** Quran.com API v4
  (`/verses/by_key/2:76…80?words=true`) — kelima ayat cocok dengan QAC
  (lihat §2). **Bayna.co: tidak terverifikasi dalam sesi ini** —
  `bayna.co/2/76` mengembalikan HTTP 404 (M-07).
- **Teks Arab:** kolom Arab pada tabel di bawah mengikuti **teks Tanzil
  Utsmani v1.1**, disisipkan dari berkas Tanzil asli
  (`hidden_files/tanzil/quran-uthmani-txt2.txt`, SHA-256
  `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` —
  identik dengan yang dicatat dossier 2:26–30 s.d. 2:66–70), bukan dari
  tampilan QAC/Quran.com. Hitungan pisah-spasi berkas Tanzil tanpa token
  penanda waqf = 90, sama persis dengan QAC (§2). Tanda ortografi
  Tanzil pada rentang ini: tatweel U+0640 ×0, dagger alif U+0670 ×4
  (2:76 ×1, 2:78 ×1, 2:79 ×2), alif waslah U+0671 ×10, maddah U+0653 ×6,
  wāw kecil U+06E5 ×1 (2:80:16 *ʿahdahū*), yā' kecil U+06E6 ×2
  (2:76:19 dan 2:79:13 *bihī*), waqf ۚ ×2 (2:76, 2:80) + ۖ ×2 (2:79,
  2:80). Tidak ada nūn kecil U+06E2 atau mīm kecil U+06ED pada rentang
  ini.
- **Standar:** `workspace/goals/qur-an-corpus-lab/standar-korpus.md` §3.
  Kata fungsi, pronomina menempel, dan nama diri tidak diberi akar buatan.
  Akar warisan DRAF yang muncul pada rentang ini: **Allāh (a-l-h)** pada
  2:76:16, 2:77:4, 2:79:11, 2:80:11, 2:80:15, 2:80:20 — enam kemunculan,
  terbanyak dalam satu rentang 5 ayat sejauh ini (melampaui 4 pada
  2:61–65). Akar warisan DRAF lain (aṣ-ṣirāṭ, ism, aṣ-ṣalāh, qablika,
  al-ākhirah ʾ-kh-r, yūqinūn, an-nās n-w-s vs ʾ-n-s, shayāṭīn,
  ṭughyān, ʾ-w-l untuk āl) tidak muncul di sini.
- **Keputusan klasifikasi baru sesi ini (M-06):** *ʿinda/ʿindi*
  (2:76:20, 2:79:10, 2:80:10) dihitung **berkonten** dengan akar ʿ-n-d —
  halaman morfologi QAC 2:76:20 dan 2:80:10 menyatakan akar *ʿayn nūn
  dāl* ("The location adverb's triliteral root is *ʿayn nūn dāl*").
  Ini mengikuti preseden dossier 2:66–70 (*bayna* b-y-n, *khalfa*
  kh-l-f berakar menurut QAC) dan menyimpang dari preseden M-05 dossier
  2:61–65 (*ʿinda*, *fawqa* sebagai fungsi). Perlu keputusan tingkat
  standar; bila standar memutuskan sebaliknya, hitungan berubah menjadi
  53 berkonten, 37 fungsi, 31 akar (kurang ʿ-n-d), total token tetap 90.
- **Bukan bagian tugas ini:** nomor halaman tafsir (tidak ditebak) dan tabel
  qiraat (tidak dibuat).

### §4.1 — Hitungan token

| Ayat | QAC | Quran.com API v4* | Bayna.co | Selisih |
|---|---|---|---|---|
| 2:76 | 23 | 23 | — (M-07) | 0 |
| 2:77 | 9 | 9 | — (M-07) | 0 |
| 2:78 | 11 | 11 | — (M-07) | 0 |
| 2:79 | 24 | 24 | — (M-07) | 0 |
| 2:80 | 23 | 23 | — (M-07) | 0 |
| **Total** | **90** | **90** | — | **0** |

\* API v4 mengembalikan 24/10/12/25/24 "words" mentah karena penanda akhir
ayat (٧٦…٨٠) ikut terhitung sebagai satu word; dikurangi penanda itu =
23/9/11/24/23, cocok dengan QAC. Hitungan pisah-spasi dari berkas Tanzil
(termasuk token penanda waqf yang berdiri sendiri): 2:76 = 24, 2:77 = 9,
2:78 = 11, 2:79 = 25, 2:80 = 25; total 94. Tanpa token penanda (ۚ/ۖ):
2:76 = 23, 2:77 = 9, 2:78 = 11, 2:79 = 24, 2:80 = 23; **total 90** —
sama persis dengan QAC. Tidak ada selisih segmentasi jenis *yā ayyuhā*
(2:21), *yā Ādamu* (2:33/2:35), atau pemisahan prefiks (2:40) pada kelima
ayat ini. *wa-idhā* (2:76:1, 7) masing-masing satu token, seperti
*wa-idh* pada 2:58, 2:60, 2:61, 2:63.

Kolom transliterasi pada tabel di bawah memakai gaya QAC, bukan SKB 1987
Bimas (§3 dossier memakai SKB 1987) — jangan dicampur (M-11). Kolom
"Posisi" memakai penomoran QAC (ayat:token). Akar ditulis dengan
transliterasi konsonan (ʾ = hamzah, ʿ = ʿayn). Lokus bertanda "DRAF-lokus" berarti halaman morfologi QAC untuk lokus itu gagal dimuat sesi ini (M-05); status akar pada lokus itu mengikuti lokus lain yang terverifikasi, kecuali bila akarnya memang belum terverifikasi di mana pun (M-02–M-04). [Dikoreksi koordinator: definisi ini berlaku untuk sesi tim anotasi; validasi memuat ulang kesepuluh lokus itu dan menutup M-05 — lihat D-32.]

### §4.2 — QS 2:76 (23 token; 15 berkonten + 8 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَإِذَا | wa-idhā | 2:76:1 | — (wāw + ẓarf zamān) | dan ketika (QAC: REM isti'nāfiyyah di sini, CONJ di 2:76:7 — M-08) | fungsi, tanpa akar |
| لَقُوا۟ | laqū | 2:76:2 | l-q-y | mereka bertemu (māḍī bentuk I, 3mp) | TERVALIDASI |
| ٱلَّذِينَ | alladhīna | 2:76:3 | — (ism mawṣūl) | orang-orang yang (relatif jamak maskulin; mafʿūl bih *laqū*) | fungsi, tanpa akar |
| ءَامَنُوا۟ | āmanū | 2:76:4 | ʾ-m-n | (yang) beriman (māḍī bentuk IV, 3mp; ṣilah *alladhīna*) | TERVALIDASI |
| قَالُوٓا۟ | qālū | 2:76:5 | q-w-l | mereka berkata (māḍī bentuk I, 3mp) | TERVALIDASI |
| ءَامَنَّا | āmannā | 2:76:6 | ʾ-m-n | kami telah beriman (māḍī bentuk IV, 1pl; akar sama dengan *āmanū* 2:76:4) | TERVALIDASI |
| وَإِذَا | wa-idhā | 2:76:7 | — (wāw + ẓarf zamān) | dan ketika (QAC: CONJ ʿāṭifah di sini, REM di 2:76:1 — M-08) | fungsi, tanpa akar |
| خَلَا | khalā | 2:76:8 | kh-l-w | (sebagian) menyendiri/berdua-duaan (māḍī bentuk I, 3ms) | TERVALIDASI |
| بَعْضُهُمْ | baʿḍuhum | 2:76:9 | b-ʿ-ḍ | sebagian mereka (marfūʿ; fāʿil *khalā*; + ḍamīr 3mp) | TERVALIDASI |
| إِلَىٰ | ilā | 2:76:10 | — (ḥarf jarr) | kepada/dengan (mutaʿalliq *khalā*) | fungsi, tanpa akar |
| بَعْضٍ | baʿḍin | 2:76:11 | b-ʿ-ḍ | sebagian (yang lain) (nakirah, majrūr sesudah *ilā*; akar sama dengan *baʿḍuhum* 2:76:9) | TERVALIDASI |
| قَالُوٓا۟ | qālū | 2:76:12 | q-w-l | mereka berkata (māḍī bentuk I, 3mp; akar sama dengan *qālū* 2:76:5) | TERVALIDASI |
| أَتُحَدِّثُونَهُم | atuḥaddithūnahum | 2:76:13 | ḥ-d-th | apakah kamu menceritakan kepada mereka (muḍāriʿ bentuk II, marfūʿ 2mp; hamzah istifhām + ḍamīr mafʿūl 3mp) | TERVALIDASI |
| بِمَا | bimā | 2:76:14 | — (bi + mā mawṣūl) | dengan apa (yang) (jār-majrūr; mafʿūl bih kedua *tuḥaddithūna*) | fungsi, tanpa akar |
| فَتَحَ | fataḥa | 2:76:15 | f-t-ḥ | (Allah) telah membukakan/mewahyukan (māḍī bentuk I, 3ms; ṣilah *mā*) | TERVALIDASI |
| ٱللَّهُ | l-lahu | 2:76:16 | a-l-h | Allah (marfūʿ; fāʿil *fataḥa*) | **DRAF** (akar diperdebatkan, §4) |
| عَلَيْكُمْ | ʿalaykum | 2:76:17 | — (ʿalā + ḍamīr) | atas kamu (mutaʿalliq *fataḥa*) | fungsi, tanpa akar |
| لِيُحَآجُّوكُم | liyuḥājjūkum | 2:76:18 | ḥ-j-j | agar mereka mendebat kamu (muḍāriʿ bentuk III, manṣūb 3mp sesudah lām taʿlīl; + ḍamīr mafʿūl 2mp) | TERVALIDASI |
| بِهِۦ | bihi | 2:76:19 | — (bi + ḍamīr) | dengannya (mutaʿalliq *yuḥājjūna*) | fungsi, tanpa akar |
| عِندَ | ʿinda | 2:76:20 | ʿ-n-d | di sisi/di hadapan (ẓarf makān, manṣūb; berakar menurut QAC — M-06) | TERVALIDASI |
| رَبِّكُمْ | rabbikum | 2:76:21 | r-b-b | Tuhanmu (majrūr; muḍāf ilayh *ʿinda*; + ḍamīr 2mp) | TERVALIDASI |
| أَفَلَا | afalā | 2:76:22 | — (hamzah + fā' + lā) | maka apakah tidak (hamzah istifhām + fā' zā'idah + *lā* nāfiyah) | fungsi, tanpa akar |
| تَعْقِلُونَ | taʿqilūna | 2:76:23 | ʿ-q-l | kamu memahami/berakal (muḍāriʿ marfūʿ 2mp) | TERVALIDASI |

### §4.3 — QS 2:77 (9 token; 5 berkonten + 4 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| أَوَلَا | awalā | 2:77:1 | — (hamzah + wāw + lā) | apakah tidak (hamzah istifhām + wāw zā'idah + *lā* nāfiyah) | fungsi, tanpa akar |
| يَعْلَمُونَ | yaʿlamūna | 2:77:2 | ʿ-l-m | mereka mengetahui (muḍāriʿ marfūʿ 3mp) | TERVALIDASI |
| أَنَّ | anna | 2:77:3 | — (ḥarf naṣb) | bahwa/sesungguhnya (ism-nya *Allāh* 2:77:4) | fungsi, tanpa akar |
| ٱللَّهَ | l-laha | 2:77:4 | a-l-h | Allah (manṣūb; ism *anna*) | **DRAF** (akar diperdebatkan, §4) |
| يَعْلَمُ | yaʿlamu | 2:77:5 | ʿ-l-m | (Dia) mengetahui (muḍāriʿ marfūʿ 3ms; khabar *anna*; akar sama dengan *yaʿlamūna* 2:77:2) | TERVALIDASI |
| مَا | mā | 2:77:6 | — (ism mawṣūl) | apa (yang) (mafʿūl bih *yaʿlamu*) | fungsi, tanpa akar |
| يُسِرُّونَ | yusirrūna | 2:77:7 | s-r-r | mereka menyembunyikan (muḍāriʿ bentuk IV, marfūʿ 3mp; ṣilah *mā*) | TERVALIDASI |
| وَمَا | wamā | 2:77:8 | — (wāw + ism mawṣūl) | dan apa (yang) (maʿṭūf pada *mā* 2:77:6) | fungsi, tanpa akar |
| يُعْلِنُونَ | yuʿ'linūna | 2:77:9 | ʿ-l-n | mereka menampakkan/mengumumkan (muḍāriʿ bentuk IV, marfūʿ 3mp; ṣilah *mā*) | TERVALIDASI — naik dari DRAF: validasi memuat ulang halaman morfologi QAC 2:77:9 dan halaman itu menyatakan akar ʿ-l-n (D-06/D-32) |

### §4.4 — QS 2:78 (11 token; 5 berkonten + 6 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَمِنْهُمْ | wamin'hum | 2:78:1 | — (wāw + min + ḍamīr) | dan di antara mereka (wāw isti'nāfiyyah; khabar muqaddam *ummiyyūn*) | fungsi, tanpa akar |
| أُمِّيُّونَ | ummiyyūna | 2:78:2 | ʾ-m-m | orang-orang ummi/buta huruf (jamak maskulin, marfūʿ; mubtada' mu'akhkhar) | TERVALIDASI |
| لَا | lā | 2:78:3 | — (ḥarf nafy) | tidak (menafikan *yaʿlamūna*) | fungsi, tanpa akar |
| يَعْلَمُونَ | yaʿlamūna | 2:78:4 | ʿ-l-m | mereka mengetahui (muḍāriʿ marfūʿ 3mp; ṣifah *ummiyyūn*; akar sama dengan 2:77:2, 5) | TERVALIDASI |
| ٱلْكِتَٰبَ | l-kitāba | 2:78:5 | k-t-b | kitab (manṣūb; mafʿūl bih *yaʿlamūna*) | TERVALIDASI |
| إِلَّآ | illā | 2:78:6 | — (adāt istithnā') | kecuali (istithnā' munqaṭiʿ — lihat §5) | fungsi, tanpa akar |
| أَمَانِىَّ | amāniyya | 2:78:7 | m-n-y | angan-angan/khayalan (jamak *umniyyah*, manṣūb; mustathnā) | TERVALIDASI |
| وَإِنْ | wa-in | 2:78:8 | — (wāw + in nāfiyah) | dan tidaklah (wāw isti'nāfiyyah + *in* nāfiyah) | fungsi, tanpa akar |
| هُمْ | hum | 2:78:9 | — (ḍamīr munfaṣil) | mereka (mubtada' — *hum illā yaẓunnūn*) | fungsi, tanpa akar |
| إِلَّا | illā | 2:78:10 | — (adāt istithnā'/ḥaṣr) | kecuali/hanya (ḥaṣr sesudah *in* nāfiyah) | fungsi, tanpa akar |
| يَظُنُّونَ | yaẓunnūna | 2:78:11 | ẓ-n-n | mereka menduga-duga (muḍāriʿ marfūʿ 3mp; khabar *hum*) | TERVALIDASI |

### §4.5 — QS 2:79 (24 token; 15 berkonten + 9 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| فَوَيْلٌ | fawaylun | 2:79:1 | w-y-l | maka celakalah (fā' isti'nāfiyyah + *wayl* marfūʿ nakirah; mubtada' — khabarnya *li-lladhīna*) | **DRAF** (baru — halaman morfologi gagal dimuat, M-03) |
| لِّلَّذِينَ | lilladhīna | 2:79:2 | — (lām + ism mawṣūl) | bagi orang-orang yang (jār-majrūr; khabar *wayl* muqaddam) | fungsi, tanpa akar |
| يَكْتُبُونَ | yaktubūna | 2:79:3 | k-t-b | (yang) menulis (muḍāriʿ marfūʿ 3mp; ṣilah *alladhīna*) | TERVALIDASI (lokus dimuat ulang validasi — M-05 tertutup, D-32) |
| ٱلْكِتَٰبَ | l-kitāba | 2:79:4 | k-t-b | kitab (manṣūb; mafʿūl bih *yaktubūna*; akar sama dengan 2:78:5) | TERVALIDASI (lokus dimuat ulang validasi — M-05 tertutup, D-32) |
| بِأَيْدِيهِمْ | bi-aydīhim | 2:79:5 | y-d-y | dengan tangan-tangan mereka (jār-majrūr; jamak *yad*; + ḍamīr 3mp) | TERVALIDASI (lokus dimuat ulang validasi — M-05 tertutup, D-32) |
| ثُمَّ | thumma | 2:79:6 | — (ḥarf ʿaṭf) | kemudian (paralel 2:56:1, 2:64:1) | fungsi, tanpa akar |
| يَقُولُونَ | yaqūlūna | 2:79:7 | q-w-l | mereka berkata (muḍāriʿ marfūʿ 3mp; maʿṭūf pada *yaktubūna*) | TERVALIDASI (lokus dimuat ulang validasi — M-05 tertutup, D-32) |
| هَٰذَا | hādhā | 2:79:8 | — (ism isyārah) | ini (mubtada' — *hādhā min ʿindi llāhi*) | fungsi, tanpa akar |
| مِنْ | min | 2:79:9 | — (ḥarf jarr) | dari (bagian dari *min ʿindi llāhi*) | fungsi, tanpa akar |
| عِندِ | ʿindi | 2:79:10 | ʿ-n-d | sisi (majrūr sesudah *min*; QAC: N di sini, bukan LOC — M-12) | TERVALIDASI (lokus dimuat ulang validasi — M-05 tertutup, D-32) |
| ٱللَّهِ | l-lahi | 2:79:11 | a-l-h | Allah (majrūr; muḍāf ilayh *ʿindi*) | **DRAF** (akar diperdebatkan, §4; halaman dimuat ulang validasi (M-05 tertutup — D-32)) |
| لِيَشْتَرُوا۟ | liyashtarū | 2:79:12 | sh-r-y | agar mereka menukarkan/membeli (muḍāriʿ bentuk VIII, manṣūb 3mp sesudah lām taʿlīl) | TERVALIDASI — naik dari DRAF: validasi memuat ulang halaman morfologi QAC 2:79:12 dan halaman itu menyatakan akar sh-r-y (D-06/D-32) |
| بِهِۦ | bihi | 2:79:13 | — (bi + ḍamīr) | dengannya (mutaʿalliq *yashtarū*) | fungsi, tanpa akar |
| ثَمَنًا | thamanan | 2:79:14 | th-m-n | harga (manṣūb nakirah; mafʿūl bih kedua *yashtarū*) | TERVALIDASI |
| قَلِيلًا | qalīlan | 2:79:15 | q-l-l | sedikit (ṣifah *thamanan*, manṣūb) | TERVALIDASI |
| فَوَيْلٌ | fawaylun | 2:79:16 | w-y-l | maka celakalah (fā' isti'nāfiyyah + *wayl* marfūʿ nakirah; ulangan kedua) | **DRAF** (baru — halaman morfologi gagal dimuat, M-03) |
| لَّهُم | lahum | 2:79:17 | — (lām + ḍamīr) | bagi mereka (khabar *wayl* muqaddam) | fungsi, tanpa akar |
| مِّمَّا | mimmā | 2:79:18 | — (min + mā mawṣūl) | dari apa (yang) (jār-majrūr; mutaʿalliq *wayl*) | fungsi, tanpa akar |
| كَتَبَتْ | katabat | 2:79:19 | k-t-b | telah menulis (māḍī bentuk I, 3fs; ṣilah *mā*; fāʿil *aydīhim* — lihat §5) | TERVALIDASI |
| أَيْدِيهِمْ | aydīhim | 2:79:20 | y-d-y | tangan-tangan mereka (jamak *yad*, marfūʿ; fāʿil *katabat*; + ḍamīr 3mp; akar sama dengan 2:79:5) | TERVALIDASI |
| وَوَيْلٌ | wawaylun | 2:79:21 | w-y-l | dan celakalah (wāw ʿāṭifah + *wayl* marfūʿ nakirah; ulangan ketiga) | **DRAF** (baru — halaman morfologi TIDAK menyatakan akar, M-03) |
| لَّهُم | lahum | 2:79:22 | — (lām + ḍamīr) | bagi mereka (khabar *wayl* muqaddam) | fungsi, tanpa akar |
| مِّمَّا | mimmā | 2:79:23 | — (min + mā mawṣūl) | dari apa (yang) (jār-majrūr; mutaʿalliq *wayl*) | fungsi, tanpa akar |
| يَكْسِبُونَ | yaksibūna | 2:79:24 | k-s-b | mereka usahakan/peroleh (muḍāriʿ marfūʿ 3mp; ṣilah *mā*) | TERVALIDASI |

### §4.6 — QS 2:80 (23 token; 16 berkonten + 7 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَقَالُوا۟ | waqālū | 2:80:1 | q-w-l | dan mereka berkata (wāw isti'nāfiyyah + māḍī bentuk I, 3mp) | TERVALIDASI |
| لَن | lan | 2:80:2 | — (ḥarf naṣb/nafy) | tidak akan (menetapkan manṣūb pada *tamassanā*) | fungsi, tanpa akar |
| تَمَسَّنَا | tamassanā | 2:80:3 | m-s-s | (api) akan menyentuh kami (muḍāriʿ manṣūb 3fs sesudah *lan*; + ḍamīr mafʿūl 1pl) | TERVALIDASI |
| ٱلنَّارُ | l-nāru | 2:80:4 | n-w-r | api (neraka) (marfūʿ; fāʿil *tamassa*) | TERVALIDASI |
| إِلَّآ | illā | 2:80:5 | — (adāt istithnā') | kecuali (istithnā' dari *lan tamassanā*) | fungsi, tanpa akar |
| أَيَّامًا | ayyāman | 2:80:6 | y-w-m | hari-hari (jamak *yawm*, manṣūb nakirah; ẓarf zamān) | TERVALIDASI |
| مَّعْدُودَةً | maʿdūdatan | 2:80:7 | ʿ-d-d | yang terhitung (ism mafʿūl bentuk I, ṣifah *ayyāman*, manṣūb) | TERVALIDASI |
| قُلْ | qul | 2:80:8 | q-w-l | katakanlah (perintah bentuk I, 2ms; akar sama dengan *qālū* 2:80:1) | TERVALIDASI |
| أَتَّخَذْتُمْ | attakhadhtum | 2:80:9 | ʾ-kh-dh | apakah kamu telah mengambil (māḍī bentuk VIII, 2mp; hamzah istifhām; protasis syarat — lihat §5) | TERVALIDASI |
| عِندَ | ʿinda | 2:80:10 | ʿ-n-d | di sisi (ẓarf makān, manṣūb; berakar menurut QAC — M-06) | TERVALIDASI |
| ٱللَّهِ | l-lahi | 2:80:11 | a-l-h | Allah (majrūr; muḍāf ilayh *ʿinda*) | **DRAF** (akar diperdebatkan, §4) |
| عَهْدًا | ʿahdan | 2:80:12 | ʿ-h-d | perjanjian (manṣūb nakirah; mafʿūl bih *ittakhadhtum*) | TERVALIDASI |
| فَلَن | falan | 2:80:13 | — (fā' + lan) | maka tidak akan (fā' isti'nāfiyyah + *lan* nāfiyah/nāṣibah; jawāb syarat — lihat §5) | fungsi, tanpa akar |
| يُخْلِفَ | yukh'lifa | 2:80:14 | kh-l-f | (Dia) menyalahi (muḍāriʿ bentuk IV, manṣūb 3ms sesudah *lan*) | TERVALIDASI |
| ٱللَّهُ | l-lahu | 2:80:15 | a-l-h | Allah (marfūʿ; fāʿil *yukhlifa*) | **DRAF** (akar diperdebatkan, §4) |
| عَهْدَهُۥٓ | ʿahdahu | 2:80:16 | ʿ-h-d | perjanjian-Nya (manṣūb; mafʿūl bih *yukhlifa*; + ḍamīr 3ms; akar sama dengan *ʿahdan* 2:80:12) | TERVALIDASI |
| أَمْ | am | 2:80:17 | — (ḥarf ʿaṭf) | atau (penghubung dua pertanyaan: *a-ttakhadhtum… am taqūlūna…*) | fungsi, tanpa akar |
| تَقُولُونَ | taqūlūna | 2:80:18 | q-w-l | kamu mengatakan (muḍāriʿ marfūʿ 2mp) | TERVALIDASI |
| عَلَى | ʿalā | 2:80:19 | — (ḥarf jarr) | atas/tentang (mutaʿalliq *taqūlūna*) | fungsi, tanpa akar |
| ٱللَّهِ | l-lahi | 2:80:20 | a-l-h | Allah (majrūr sesudah *ʿalā*) | **DRAF** (akar diperdebatkan, §4) |
| مَا | mā | 2:80:21 | — (ism mawṣūl) | apa (yang) (mafʿūl bih *taqūlūna*) | fungsi, tanpa akar |
| لَا | lā | 2:80:22 | — (ḥarf nafy) | tidak (menafikan *taʿlamūna*) | fungsi, tanpa akar |
| تَعْلَمُونَ | taʿlamūna | 2:80:23 | ʿ-l-m | kamu mengetahui (muḍāriʿ marfūʿ 2mp; ṣilah *mā*; akar sama dengan 2:77:2, 5 dan 2:78:4) | TERVALIDASI |

### §4.7 — Daftar akar dan status

**32 akar berbeda, 32 lema; 30 TERVALIDASI, 2 DRAF.** [Dikoreksi koordinator mengikuti validasi: ʿ-l-n dan sh-r-y naik menjadi TERVALIDASI setelah 10/10 lokus morfologi QAC yang gagal pada tim anotasi berhasil dimuat ulang; w-y-l tetap DRAF karena QAC tidak menetapkan akar untuk *wayl*. Lihat D-06/D-32.]

| Akar | Lema | Kemunculan | Status |
|---|---|---|---|
| l-q-y | laqiya | 2:76:2 | TERVALIDASI |
| ʾ-m-n | āmana (bentuk IV) | 2:76:4, 6 | TERVALIDASI |
| q-w-l | qāla | 2:76:5, 12; 2:79:7; 2:80:1, 8, 18 | TERVALIDASI |
| kh-l-w | khalā | 2:76:8 | TERVALIDASI |
| b-ʿ-ḍ | baʿḍ | 2:76:9, 11 | TERVALIDASI |
| ḥ-d-th | ḥaddatha (bentuk II) | 2:76:13 | TERVALIDASI |
| f-t-ḥ | fataḥa | 2:76:15 | TERVALIDASI |
| a-l-h | Allāh | 2:76:16; 2:77:4; 2:79:11; 2:80:11, 15, 20 | **DRAF** |
| ḥ-j-j | ḥājja (bentuk III) | 2:76:18 | TERVALIDASI |
| ʿ-n-d | ʿinda | 2:76:20; 2:79:10; 2:80:10 | TERVALIDASI |
| r-b-b | rabb | 2:76:21 | TERVALIDASI |
| ʿ-q-l | ʿaqala | 2:76:23 | TERVALIDASI |
| ʿ-l-m | ʿalima | 2:77:2, 5; 2:78:4; 2:80:23 | TERVALIDASI |
| s-r-r | asarra (bentuk IV) | 2:77:7 | TERVALIDASI |
| ʿ-l-n | aʿlana (bentuk IV) | 2:77:9 | TERVALIDASI — naik dari DRAF (validasi, D-06/D-32) |
| ʾ-m-m | ummiyy | 2:78:2 | TERVALIDASI |
| k-t-b | kataba / kitāb | 2:78:5; 2:79:3, 4, 19 | TERVALIDASI |
| m-n-y | amāniyy (jamak *umniyyah*) | 2:78:7 | TERVALIDASI |
| ẓ-n-n | ẓanna | 2:78:11 | TERVALIDASI |
| w-y-l | wayl | 2:79:1, 16, 21 | **DRAF** — QAC tidak menetapkan akar untuk *wayl* (halaman 2:79:1 dan 2:79:16 dimuat ulang validasi dan tidak menyatakan akar; 2:79:21 sama) |
| y-d-y | yad (jamak *aydī*) | 2:79:5, 20 | TERVALIDASI |
| sh-r-y | ishtarā (bentuk VIII) | 2:79:12 | TERVALIDASI — naik dari DRAF (validasi, D-06/D-32) |
| th-m-n | thaman | 2:79:14 | TERVALIDASI |
| q-l-l | qalīl | 2:79:15 | TERVALIDASI |
| k-s-b | kasaba | 2:79:24 | TERVALIDASI |
| m-s-s | massa | 2:80:3 | TERVALIDASI |
| n-w-r | nār | 2:80:4 | TERVALIDASI |
| y-w-m | yawm | 2:80:6 | TERVALIDASI |
| ʿ-d-d | maʿdūd (ism mafʿūl) | 2:80:7 | TERVALIDASI |
| ʾ-kh-dh | ittakhadha (bentuk VIII) | 2:80:9 | TERVALIDASI |
| ʿ-h-d | ʿahd | 2:80:12, 16 | TERVALIDASI |
| kh-l-f | akhlafa (bentuk IV) | 2:80:14 | TERVALIDASI |

**DRAF akar (2 akar: 1 warisan + 1 baru — dikoreksi koordinator mengikuti validasi):**

1. **a-l-h — *Allāh* (2:76:16, 2:77:4, 2:79:11, 2:80:11, 2:80:15,
   2:80:20): DRAF karena akar diperdebatkan** (standar §3, warisan dari
   dossier Al-Fatihah/2:1–5). Halaman morfologi QAC untuk lima dari
   enam lokus menyatakan akar *ʾ-l-h* (hamza-lām-hā) — diverifikasi
   langsung sesi ini (2:76:16, 2:77:4, 2:80:11, 2:80:15, 2:80:20);
   lokus 2:79:11 dimuat ulang oleh validasi dan menyatakan akar ʾ-l-h; status tetap DRAF karena perdebatan menyangkut akar itu sendiri. Karena
   perdebatan menyangkut akar itu sendiri, status DRAF wajib. Enam
   kemunculan pada rentang ini adalah yang terbanyak sejauh ini dalam
   satu rentang 5 ayat (sebelumnya 4 pada 2:61–65).
2. **ʿ-l-n — *yuʿlinūna* (2:77:9): TERVALIDASI — naik dari DRAF pada giliran validasi.** Halaman morfologi QAC 2:77:9 yang gagal dimuat pada tim anotasi (timeout layanan browser) berhasil dimuat ulang oleh validasi dan menyatakan akar ʿ-l-n. [D-06/D-32]

3. **w-y-l — *wayl* (2:79:1, 16, 21): DRAF baru, akar belum
   terverifikasi sesi ini.** Ketiga lokus gagal memberi kalimat akar:
   2:79:1 dan 2:79:16 halamannya gagal dimuat (M-05); 2:79:21
   halamannya terbuka tetapi **tidak menyatakan akar** — tidak ada
   kalimat "triliteral root" dan tidak ada tautan kamus, padahal
   halaman morfologi kata benda lain pada rentang ini selalu
   menyatakannya. Ini menunjukkan QAC kemungkinan memang tidak
   menetapkan akar untuk *wayl* (nomina seru/celaka yang diperlakukan
   sebagai kata seru, bukan turunan triliteral biasa). Jangan klaim akar
   w-y-l sebagai TERVALIDASI sebelum ada bukti QAC atau keputusan
   validasi manusia.
4. **sh-r-y — *yashtarū* (2:79:12): TERVALIDASI — naik dari DRAF pada giliran validasi.** Halaman morfologi QAC 2:79:12 yang gagal dimuat pada tim anotasi berhasil dimuat ulang oleh validasi dan menyatakan akar sh-r-y. [D-06/D-32]

**Token fungsi — tanpa akar (34 token, bukan DRAF):** 2:76 (8):
*wa-idhā* ×2, *alladhīna, ilā, bimā, ʿalaykum, bihi, afalā*; 2:77 (4):
*awalā, anna, mā, wamā*; 2:78 (6): *waminhum, lā, illā* ×2, *wa-in,
hum*; 2:79 (9): *lilladhīna, thumma, hādhā, min, bihi, lahum* ×2,
*mimmā* ×2; 2:80 (7): *lan, illā, falan, am, ʿalā, mā, lā*.
**Nama diri — tanpa akar (0 token):** tidak ada nama diri pada rentang
ini (lafaz al-jalālah dihitung berkonten dengan akar DRAF warisan,
seperti pada dossier-dossier sebelumnya). Kontrol: 56 + 34 + 0 = 90 ✓;
per ayat: 2:76: 15 + 8 + 0 = 23 ✓; 2:77: 5 + 4 + 0 = 9 ✓; 2:78:
5 + 6 + 0 = 11 ✓; 2:79: 15 + 9 + 0 = 24 ✓; 2:80: 16 + 7 + 0 = 23 ✓.

### §4.8 — Catatan morfologi dan iʿrab yang memengaruhi makna

- **Bentuk kata:** bentuk II — *tuḥaddithūna* (2:76:13, satu-satunya
  bentuk II pada rentang ini); bentuk III — *yuḥājjū* (2:76:18,
  satu-satunya bentuk III); bentuk IV — *āmanū/āmannā* (2:76:4, 6),
  *yusirrūna* (2:77:7), *yuʿlinūna* (2:77:9 — TERVALIDASI, naik dari DRAF oleh validasi), *yukhlifa*
  (2:80:14); bentuk VIII — *yashtarū* (2:79:12 — TERVALIDASI, naik dari DRAF oleh validasi),
  *attakhadhtum* (2:80:9). **Tidak ada bentuk V, VI, VII, IX, atau X**
  pada rentang ini.
- **Ism mafʿūl (satu-satunya ṣīgah ism musytaq pada rentang ini):**
  *maʿdūdatan* (2:80:7, ʿ-d-d) — "yang terhitung", ṣifah *ayyāman*.
  **Tidak ada ism fāʿil** pada rentang ini; *ummiyyūna* (2:78:2,
  ʾ-m-m) adalah nomina nisbah, bukan ism fāʿil.
- **Dua muḍāriʿ manṣūb sesudah *lan* (penolakan mutlak):** *tamassanā*
  (2:80:3, m-s-s) — "tidak akan menyentuh kami" (api neraka); dan
  *yukhlifa* (2:80:14, kh-l-f) — "tidak akan menyalahi" (perjanjian).
  *lan* di sini menafikan masa depan secara mutlak, bukan sekadar
  *lā* — klaim kaum itu ("api hanya menyentuh kami beberapa hari")
  dibantah dengan penolakan yang sama mutlaknya ("Allah tidak akan
  menyalahi janji-Nya").
- **Syarat tanya-jawab (2:80:9–14):** *a-ttakhadhtum ʿinda llāhi
  ʿahdan fa-lan yukhlifa llāhu ʿahdahū* — protasis berupa pertanyaan
  dengan fiʿl māḍī (*attakhadhtum*), apodosis dibuka fā' (*falan*)
  dengan muḍāriʿ manṣūb (*yukhlifa*). Struktur ini membuat janji
  Allah bersyarat pada adanya perjanjian; *fa-lan* menegaskan apodosis
  tidak mungkin gagal bila syarat terpenuhi.
- **Dua muḍāriʿ manṣūb sesudah lām taʿlīl:** *liyuḥājjūkum* (2:76:18,
  ḥ-j-j) — tujuan mereka menceritakan wahyu ialah mendebat; dan
  *liyashtarū* (2:79:12, sh-r-y, DRAF) — tujuan mereka menulis kitab
  ialah menukarnya dengan harga murah. Lām taʿlīl pada keduanya
  menyingkap motif, bukan sekadar rangkaian kejadian.
- **Pengulangan *fa-waylun* 3× pada 2:79:** *fawaylun* (2:79:1),
  *fawaylun* (2:79:16), *wawaylun* (2:79:21) — dua yang pertama dibuka
  fā' isti'nāfiyyah, yang ketiga dibuka wāw ʿāṭifah. Tiga celaka itu
  menimpa tiga perbuatan berbeda: menulis kitab palsu (2:79:1–2),
  apa yang ditulis tangan mereka (2:79:16–20), dan apa yang mereka
  usahakan (2:79:21–24). Ketiganya memakai akar w-y-l yang sama dan
  ketiganya berstatus DRAF (M-03).
- **Istithnā' munqaṭiʿ (2:78:6):** *illā amāniyya* — yang dikecualikan
  (*amāniyy*, angan-angan) bukan bagian dari yang dikecualikan darinya
  (*al-kitāb*); mereka tidak mengetahui kitab kecuali (yang mereka
  miliki hanyalah) angan-angan. *illā* di sini bukan pengecualian
  sejati, melainkan penegas ketidaktahuan.
- **Fāʿil jamak dengan fiʿl mu'annath (2:79:19–20):** *katabat
  aydīhim* — fiʿl 3fs (*katabat*) dengan fāʿil jamak tak-berakal
  (*aydī*, jamak *yad*); kesesuaian mu'annath mufrad untuk jamak
  tak-berakal adalah kaidah baku, bukan penyimpangan.
- **Fiʿl 3fs dengan fāʿil mu'annath (2:80:3–4):** *tamassanā n-nār* —
  *tamassa* 3fs karena fāʿilnya *an-nār* (mu'annath), dengan ḍamīr
  mafʿūl *-nā* ("kami") menempel; subjeknya api, objeknya mereka —
  kebalikan dari dugaan pertama bahwa "mereka" yang menyentuh api.
- **Struktur *anna* + khabar fiʿlī (2:77:3–5):** *anna llāha yaʿlamu*
  — *anna* dengan ism *Allāh* (manṣūb) dan khabar berupa jumlah
  fiʿliyyah (*yaʿlamu*); pengetahuan Allah disajikan sebagai khabar
  yang sedang berlangsung (muḍāriʿ), bukan sifat statis.
- **Dua klausa *wa-idhā* sejajar (2:76:1–12):** *wa-idhā laqū…
  qālū…* vs *wa-idhā khalā… qālū…* — dua sikap berlawanan kaum yang
  sama (di hadapan mukmin vs sesama mereka); perbedaan label QAC
  untuk *wa* (REM vs CONJ, M-08) sejajar dengan pola 2:61/2:63.
- **Tidak ada dual** pada rentang ini (dual terakhir *yadayhā* pada
  2:66:5). **Jamak yang penentu makna:** *ummiyyūna* (2:78:2),
  *amāniyya* (2:78:7), *ayyāman* (2:80:6), *aydīhim* (2:79:5, 20).
- **Mamnūʿ min aṣ-ṣarf:** tidak ada pada rentang ini (tidak ada nama
  diri selain lafaz al-jalālah).
- **Perintah:** satu perintah saja pada rentang ini — *qul* (2:80:8,
  2ms, kepada Nabi) — bandingkan perintah jamak pada rentang
  sebelumnya (*ihbiṭū, khudhū, udhkurū, kūnū*). Di sini perintahnya
  tunggal dan berfungsi sebagai sanggahan ("katakanlah…").
- **Ulangan dan gema kosakata dalam Juz 1:** *wa-idhā laqū lladhīna
  āmanū* (2:76:1–4) menggemakan pembuka 2:14 (*wa-idhā laqū lladhīna
  āmanū qālū āmannā* — 2:14 dan 2:76 sama-sama memakai *laqū*,
  *khalā*, dan *qālū*); *afalā taʿqilūn* (2:76:22–23) mengulang
  penutup 2:44; *thamanan qalīlan* (2:79:14–15) mengulang frasa 2:41;
  *lan tamassanā n-nār* (2:80:2–4) mengulang klaim yang dijawab
  kembali di 3:24 (*lan tamassanā n-nāru illā ayyāman maʿdūdāt*).
  *k-t-b* muncul 4× pada rentang ini (2:78:5; 2:79:3, 4, 19) —
  "kitab" yang tidak mereka ketahui (2:78) menjadi "kitab" yang mereka
  tulis sendiri (2:79).

### §4.9 — Kemunculan pertama dalam urutan mushaf (menurut konkordansi QAC; DRAF bila dipakai di prototipe)

*ḥaddatha* (ḥ-d-th) 2:76:13; *fataḥa* (f-t-ḥ) 2:76:15; *ḥājja* (ḥ-j-j)
2:76:18; *aʿlana* (ʿ-l-n) 2:77:9; *ummiyy* (ʾ-m-m) 2:78:2; *amāniyy*
(m-n-y) 2:78:7; *wayl* (w-y-l) 2:79:1; *massa* (m-s-s) 2:80:3.

Delapan lema di atas tidak muncul pada dossier/anotasi 2:1–70 dan tidak
muncul pada teks 2:71–75. Lema lain pada rentang ini sudah muncul
sebelumnya: *laqiya* (l-q-y) 2:14; *khalā* (kh-l-w) 2:14; *baʿḍ*
(b-ʿ-ḍ) 2:26 (*baʿūḍah*) dan 2:36; *ʿaqala* (ʿ-q-l) 2:44;
*ʿalima* (ʿ-l-m) sejak 2:29; *asarra* (s-r-r) — akar s-r-r sudah
muncul 2:69 (*sarra*); *kataba/kitāb* (k-t-b) sejak 2:2; *ẓanna*
(ẓ-n-n) 2:46; *yad* (y-d-y) 2:66; *ishtarā* (sh-r-y) 2:16; *thaman*
(th-m-n) 2:41; *qalīl* (q-l-l) 2:41; *nār* (n-w-r) 2:24; *yawm*
(y-w-m) sejak 2:8; *maʿdūd* (ʿ-d-d) — akar ʿ-d-d sudah muncul 2:24
(*uʿiddat*); *ittakhadha* (ʾ-kh-dh) 2:51; *ʿahd* (ʿ-h-d) 2:27;
*akhlafa* (kh-l-f) — akar kh-l-f sudah muncul 2:30 (*khalīfah*) dan
2:66 (*khalfa*); *ʿinda* (ʿ-n-d) — akar ini sudah muncul 2:62
(*ʿinda*) walaupun di sana dihitung fungsi (M-06).

## §5 — Perbandingan tafsir (Hamka / Quraish Shihab / Kemenag)

**Sumber yang dibaca pada sesi ini.**

- **Hamka, *Tafsir Al-Azhar*** (Pustaka Nasional PTE LTD, Singapura).
  2:76–78 dibaca dari Tanwir.id ("Tafsir Surah Al-Baqarah Ayat 76–78:
  Fanatik Tapi Tak Mengerti", berlabel sumber Tafsir Al-Azhar);
  2:79 dibaca dari Tanwir.id ("Tafsir Surah Al-Baqarah Ayat 79:
  Menulis Kitab Buatan Sendiri", berlabel sumber Tafsir Al-Azhar).
  Belum diverifikasi ke edisi cetak; nomor jilid/halaman = DRAF (D-01).
  Untuk 2:80, artikel Tanwir.id yang bersesuaian tidak ditemukan
  melalui penelusuran pada sesi ini; pemindaian *Tafsir Al-Azhar*
  Jilid 1 (academia.edu, "Tafsir Al-Azhar 01") memang terbuka dan
  penelusuran di dalamnya menemukan satu padanan frasa ("Kalau hanya
  beberapa hari saja di …", sekitar baris 20586 dari 63942), tetapi
  pembacaan konteks di sekitar padanan itu gagal karena batas
  permintaan (429) dan tidak diulang — maka uraian Hamka atas 2:80
  **KOSONG/DRAF** (D-02). Tidak diisi dari tafsir lain.
- **Quraish Shihab, *Tafsir Al-Mishbah* Jilid 1 (Lentera Hati).**
  Teks langsung **dibaca penuh pada sesi ini** dari pemindaian PDF
  (storage.googleapis.com/kitab-laduni-id, "Tafsir Al-Mishbah Jilid 01
  – Dr. M. Quraish Shihab.pdf"; cetakan I Sya'ban 1421/November 2000
  s.d. cetakan V Dzulqa'dah 1426/Desember 2005, Jakarta: Lentera Hati,
  2002, ISBN 979-9048-09-5 (vol. 1), menurut halaman judul PDF).
  Ayat 76–77 pada "Kelompok V ayat 76–77" (hlm. 237–239 menurut
  penomoran pada pemindaian); ayat 78 (hlm. 239–241); ayat 79
  (hlm. 241–243); ayat 80 (hlm. 243–245). Nomor halaman menurut
  pemindaian = DRAF sampai dicek ke cetakan (D-03). Teks PDF adalah
  hasil OCR pemindaian sehingga ada huruf yang garbled; ringkasan di
  bawah ini hanya memakai bagian yang terbaca jelas.
  Sebagai silang-cek, Maktabah Reza Ervani (rezaervani.com, "Tafsir
  al Mishbah Jilid 1 – Halaman 251") menampilkan teks yang sama untuk
  ayat 76–77 (D-03).
- **Kemenag, *Al-Qur'an dan Tafsirnya* (tahlili).** 2:76–80 dibaca dari
  aplikita.com (aplikita.com/quran/al-baqarah/76 s.d. /80, masing-masing
  berlabel "Sumber: Tafsir Kementerian Agama RI (tafsir tahlili)").
  Belum diverifikasi langsung ke situs resmi quran.kemenag.go.id (D-04).
- **Kemenag, *Tafsir Ringkas/Wajiz*.** Dibaca dari app.santrionline.com
  (berlabel "Sumber: Tafsir Ringkas/Wajiz Kementerian Agama RI"):
  2:76 (sebagian — cuplikan terpotong di tengah kalimat "...apa yang
  telah diterangkan..."), 2:77 (lengkap, singkat), 2:78 (sebagian —
  terpotong pada "sebab..."), 2:79 (sebagian besar — terpotong pada
  "karena..."; dilengkapi silang-cek litequran.net/al-baqarah/79 yang
  memuat teks ringkas yang sama sampai kalimat penutup tentang harta
  yang diperoleh), 2:80 (lengkap — disilang-cek litequran.net/
  al-baqarah/80 dan tafsirweb.com yang memuat teks ringkas yang sama).
  Poin yang hanya ada di versi ringkas/wajiz dinyatakan terpisah
  sebagai "Kemenag (ringkas)" (D-05).
- **Latar di luar ketiga tafsir** (dicatat hanya bila perlu, selalu
  berlabel "latar"): *Tafsir al-Muyassar* (Kementerian Agama Saudi
  Arabia) sebagaimana dikutip binbaz.or.id untuk 2:76–80 beserta
  asbabun nuzulnya; Ibnu Katsir sebagaimana dikutip quran.com dan
  tafsirweb.com untuk 2:80 (riwayat empat puluh hari; hadis Khaibar);
  *Tafsir al-Jalalayn* sebagaimana dikutip islamicfinder.org untuk
  2:80 (empat puluh hari = masa penyembahan anak sapi).
- Teks Arab ayat 2:76–80 di bawah ini diambil dari berkas Tanzil
  (`hidden_files/tanzil/quran-uthmani-txt2.txt`, baris `2|76` s.d.
  `2|80`); terjemahan Kemenag 2019 dikutip dari aplikita.com dan
  laman Bimas sebagaimana dibaca tim teks. Verifikasi byte-per-byte
  terhadap berkas Tanzil adalah tugas lapisan teks, bukan berkas ini.

### §5.1 — Makna leksikal kata kunci (dipisah dari identifikasi tafsir)

- **2:76** — *laqū* (l-q-y): mereka berjumpa/bertemu. *Āmannā*
  (ʾ-m-n): kami telah beriman. *Khalā baʿḍuhum ilā baʿḍ* (kh-l-w):
  sebagian mereka menyendiri/berada sendiri dengan sebagian yang lain
  (tanpa kehadiran orang beriman). *Tuḥaddithūnahum* (ḥ-d-th): apakah
  kamu menceritakan/memberitahukan kepada mereka. *Mā fataḥa Allāh
  ʿalaykum* (f-t-ḥ): apa yang telah Allah bukakan/terangkan kepada kamu
  — lihat §9 butir 1. *Li-yuḥājjūkum bihi* (ḥ-j-j): supaya mereka
  mendebat/menyanggah kamu dengannya (menjadikannya hujah melawan kamu).
  *ʿInda rabbikum*: di hadapan/di sisi Tuhan kamu. *A-fa-lā
  taʿqilūn* (ʿ-q-l): apakah kamu tidak berakal/mengerti.
- **2:77** — *A-wa-lā yaʿlamūn* (ʿ-l-m): tidakkah mereka mengetahui.
  *Mā yusirrūn* (s-r-r): apa yang mereka rahasiakan/sembunyikan.
  *Wa mā yuʿlinūn* (ʿ-l-n): dan apa yang mereka nyatakan/tampakkan.
- **2:78** — *Ummiyyūn* (ʾ-m-m): bentuk jamak dari *ummī* — secara
  bahasa dinisbatkan kepada *umm* (ibu); orang yang keadaannya dari segi
  pengetahuan seperti ketika baru dilahirkan ibunya, yakni tidak
  mengetahui kitab suci, atau buta huruf (tidak bisa membaca-menulis);
  lihat §9 butir 2. *Lā yaʿlamūn al-kitāb* (ʿ-l-m; k-t-b): mereka
  tidak mengetahui/mahami Kitab (Taurat). *Illā amāniyy* (m-n-y):
  kecuali angan-angan — *amāniyy* jamak dari *umniyyah*: angan-angan,
  harapan kosong, dongeng, kebohongan, atau bacaan tanpa pemahaman;
  lihat §9 butir 2. *Wa in hum illā yaẓunnūn* (ẓ-n-n): dan mereka
  hanyalah menduga-duga (tidak sampai pada keyakinan).
- **2:79** — *Fa-wayl* (w-y-l): maka celaka/kecelakaan besar —
  *wayl* bermakna kebinasaan, himpunan segala macam siksa, atau nama
  lembah di neraka; lihat §9 butir 3. *Yaktubūn al-kitāb bi-aydīhim*
  (k-t-b; y-d-y): mereka menulis kitab dengan tangan mereka sendiri.
  *Hādhā min ʿindi Allāh* (ʿ-n-d): ini dari sisi Allah. *Li-yashtarū
  bihi thamanan qalīlan* (sh-r-y; th-m-n; q-l-l): supaya mereka
  menjualnya/menukarnya dengan harga yang sedikit/murah. *Mimmā
  katabat aydīhim*: karena apa yang ditulis tangan mereka. *Wa wayl
  lahum mimmā yaksibūn* (k-s-b): dan celaka bagi mereka karena apa yang
  mereka usahakan/peroleh.
- **2:80** — *Lan tamassanā an-nār* (m-s-s; n-w-r): neraka sekali-kali
  tidak akan menyentuh/menimpa kami — *massa* berarti menyentuh
  sedikit saja, bukan menimpa sepenuhnya. *Illā ayyāman maʿdūdah*
  (y-w-m; ʿ-d-d): kecuali beberapa hari yang terhitung/tertentu;
  lihat §9 butir 4. *A-ttakhadhtum ʿinda Allāh ʿahdan* (ʾ-kh-dh;
  ʿ-h-d): sudahkah kamu mengambil/menerima perjanjian di sisi Allah.
  *Fa-lan yukhlifa Allāh ʿahdah* (kh-l-f): sehingga Allah tidak akan
  menyalahi/mengingkari janji-Nya. *Am taqūlūna ʿalā Allāh mā lā
  taʿlamūn* (q-w-l; ʿ-l-m): ataukah kamu berkata tentang Allah apa yang
  tidak kamu ketahui.

### §5.2 — QS 2:76 — Dua muka; teguran sesama mereka

- **Arab (Tanzil Utsmani v1.1):** وَإِذَا لَقُوا۟ ٱلَّذِينَ ءَامَنُوا۟ قَالُوٓا۟ ءَامَنَّا وَإِذَا خَلَا بَعْضُهُمْ إِلَىٰ بَعْضٍ قَالُوٓا۟ أَتُحَدِّثُونَهُم بِمَا فَتَحَ ٱللَّهُ عَلَيْكُمْ لِيُحَآجُّوكُم بِهِۦ عِندَ رَبِّكُمْ ۚ أَفَلَا تَعْقِلُونَ
- **Terjemahan Indonesia (Kemenag 2019, aplikita.com):** "Apabila berjumpa dengan orang-orang yang beriman, mereka berkata, 'Kami telah beriman.' Akan tetapi, apabila kembali kepada sesamanya, mereka bertanya, 'Apakah akan kamu ceritakan kepada mereka apa yang telah diterangkan Allah kepadamu sehingga mereka dapat menyanggah kamu di hadapan Tuhanmu? Apakah kamu tidak mengerti?'"

**Hamka** (Tanwir.id; reproduksi Tafsir Al-Azhar): di sini jelas jiwa
yang mulai lemah dan ragu. Kebenaran Islam dengan semangat yang baru
itu tidak dapat dihalangi lagi, tetapi mereka berat melepaskan yang
lama. Sebab itu terpaksa mereka bermuka manis kepada orang-orang yang
telah beriman kepada Muhammad, dan mengaku beriman pula, untuk menjaga
diri atau melihat angin — sebab tenaga buat menghalanginya tidak ada
lagi. Tetapi apabila bersendiri sebagian mereka dengan sebagian,
timbullah bisik-bisik: meskipun di antara kita telah ada yang mengaku
beriman pula untuk menjaga diri, sekali-kali jangan dibukakan kepada
mereka isi kitab kita yang sebenarnya, yang telah dibukakan Tuhan
kepada kita sejak dahulu — bahwa memang akan ada Nabi Akhir Zaman,
yang kita telah berjanji dengan Tuhan akan mematuhi syariat Nabi itu
jika dia datang. Apakah rahasia itu akan kamu sampaikan kepada mereka?
Bagaimanapun rapat pergaulan dengan pengikut Muhammad itu, rahasia
kitab kita jangan dibuka: kalau mereka tahu hal itu tentu berkata
kepada kita, kalau sudah seterang itu tersebut di dalam Kitab kamu,
mengapa kamu tidak juga benar-benar percaya? Sebab itu hendaklah awas
benar bila berdebat dengan Muhammad dan pengikut-pengikutnya. Apakah
kamu tidak mengerti bahwa kalau rahasia itu terbuka, akan membawa
celaka bagi kita dan meruntuhkan kedaulatan agama kita — pusaka
turun-temurun nenek-moyang kita? Tetapi bagi mereka hal itu dipandang
rahasia; bagi Tuhan tidak ada yang dapat mereka rahasiakan.

**Quraish Shihab (Al-Mishbah)** (teks langsung, Jilid 1, hlm. 237–239
menurut pemindaian): ayat ini bukti lain tentang ketidakwajaran
mengharap terlalu banyak dari mereka — lanjutan dari ayat 75, yang
menurut al-Biqa'i seakan menyatakan bahwa mereka, karena sedemikian
durhakanya kepada Allah sampai berani menyembunyikan kandungan
firman-Nya dan memutarbalikkannya, dan hampir tidak pernah berucap
benar, maka apabila berjumpa dengan orang-orang yang beriman mereka
dengan berpura-pura, dipenuhi kemunafikan, berkata "kami pun telah
beriman sebagaimana umat Islam beriman". Tetapi apabila menyendiri
sesama mereka saja, mereka berkata: apakah kamu menceritakan
berulang-ulang kepada mereka apa yang telah diterangkan Allah kepada
kamu menyangkut kebenaran yang kita ketahui bersama dan yang telah
disampaikan para nabi dan rasul yang diutus kepada kita — apakah kamu
menyampaikan itu supaya umat Muhammad dapat mengalahkan hujah kamu di
hadapan Tuhan kamu? Tidakkah kamu mengerti bahwa yang demikian itu
tidak wajar kamu lakukan? Ayat ini menguraikan bahwa sebagian mereka
yang mengaku memeluk Islam sebenarnya hanya berpura-pura: hanya di
hadapan umat Islam mereka mengaku beriman; tetapi apabila menyendiri
satu dengan yang lain tanpa disaksikan seorang mukmin, ada di antara
orang-orang Yahudi yang tetap menganut kepercayaan mereka yang menegur
dan mengecam orang-orang Yahudi yang masuk Islam, berkata secara
sembunyi-sembunyi: apakah kamu menceritakan kepada kaum muslim apa
yang telah diterangkan Allah kepada kamu — yakni mengapa kalian
menyampaikan bahwa dalam kitab Taurat disebutkan tentang kedatangan
Nabi Muhammad? Ini tidak wajar, lanjut yang mengecam itu, karena
dengan demikian mereka dapat mengalahkan hujah kamu di hadapan Tuhan
kamu; penyampaian hakikat itu memperkuat posisi umat Islam menghadapi
orang-orang Yahudi. Ayat ini juga dapat berarti sebaliknya: orang
Yahudi yang mempertahankan keyakinan agamanya berkata kepada yang
berpura-pura memeluk Islam: apakah kalian menyampaikan kepada
orang-orang Islam sesuatu yang akan membuka kedok serta mempermalukan
kamu kelak di hari Kemudian di hadapan Tuhan — karena ketika itu kaum
muslim akan berkata kepada kamu, bukankah kalian telah menyampaikan
kepada kami apa yang terdapat dalam kitab suci Taurat tentang hakikat
ajaran Islam dan kebenaran Nabi kami? Ini akan menambah malu kalian di
hari Kemudian. Karena tidak sama yang mengakui kebenaran lalu
menutup-nutupinya (menjadi munafik) dengan yang tidak mengakuinya
walaupun dia mengetahui: si munafik berbohong dua kali — sekali
berpura-pura masuk Islam, dan di kali lain tahu kebenaran tetapi tidak
sepenuh hati menerimanya. "Tidakkah kamu berakal?" — yakni tidak adakah
pengetahuan yang kamu miliki yang dapat menghalangi kamu mengucapkan
sesuatu yang dapat memperkuat posisi kaum muslimin dan mempermalukan
kamu kelak di sisi Allah? Demikian kecaman mereka; Allah balik
mengecam, karena seakan-akan mereka tidak sadar bahwa Allah mengetahui
segala sesuatu (lihat 2:77).

**Kemenag (tahlili):** ayat ini memberitakan tentang beberapa watak
orang-orang Yahudi yang tak dapat diharapkan lagi iman mereka; yaitu
watak mereka menyerupai watak orang munafik, dan juga menerangkan
tingkah laku mereka. Apabila orang Yahudi yang bersikap munafik
berjumpa dengan para sahabat Nabi, mereka berkata, "Kami juga beriman
seperti kamu, kami mengakui bahwa kamu dalam kebenaran, dan bahwa
Muhammad itu memang utusan Allah yang telah diterangkan dalam kitab
Taurat." Mereka mengucapkan kata-kata itu dengan maksud untuk
menenteramkan hati orang-orang Aus dan Khazraj yang pernah menjadi
teman sekutu mereka. Tetapi ketika mereka berada di tengah-tengah
kaumnya, mereka dicela oleh kaumnya dengan mengatakan, "Mengapa mereka
memberitahu kepada orang Islam apa yang diterangkan Allah tentang
kedatangan Nabi Muhammad secara khusus di dalam Taurat. Seharusnya
kabar itu dirahasiakan dan tidak boleh seorang pun tahu, karena kalau
rahasia itu dibukakan, berarti orang-orang mukmin mempunyai alasan yang
kuat untuk mengalahkan hujah-hujah mereka sendiri di hadapan Allah."
Tindakan yang demikian dianggap oleh mereka sebagai perbuatan tercela,
tidak diperkirakan sebelumnya akibat buruk yang akan terjadi.

**Kemenag (ringkas):** (sebagian, terpotong) keingkaran kaum Yahudi
tidak saja tecermin pada keingkaran mereka terhadap kerasulan Nabi
Muhammad, tetapi juga pada sikap munafiknya. Karakter ini nyata dan
jelas apabila mereka berjumpa dengan orang-orang yang beriman dari
kelompok sahabat Nabi, mereka berkata, "Kami telah beriman sebagaimana
kalian meyakini kerasulan Muhammad." Tetapi apabila mereka kembali
kepada sesamanya, mereka bertanya kepada kelompoknya, "Apakah akan
kamu ceritakan kepada mereka yang menjadi pengikut Muhammad apa yang
telah diterangkan..." (cuplikan terpotong di sini; D-05).

**Pola (2:76):** ketiga mufasir sepakat intinya ialah dua muka: mengaku
beriman di hadapan orang mukmin, lalu saling menegur sesama mereka
agar tidak membocorkan apa yang Allah bukakan — yakni keterangan
dalam Taurat tentang kedatangan Nabi Muhammad — karena kebocoran itu
akan menjadi hujah kaum muslimin melawan mereka di hadapan Allah.
**Hamka** menekankan jiwa yang lemah dan ragu serta motif menjaga
diri/melihat angin, dan merumuskan yang dibukakan itu sebagai rahasia
kitab tentang Nabi Akhir Zaman dan janji mematuhi syariatnya; ia
satu-satunya yang menegaskan bahwa rahasia itu menyangkut kedaulatan
agama dan pusaka nenek-moyang. **Al-Mishbah** paling rinci: ia
membaca teguran itu dalam dua arah yang mungkin (yang tetap Yahudi
menegur yang berpura-pura masuk Islam, atau sebaliknya), menekankan
bahwa si munafik "berbohong dua kali", dan mengutip al-Biqa'i serta
2:146 (Ahli Kitab mengenal Nabi seperti mengenal anak-anak mereka).
**Kemenag (tahlili)** satu-satunya yang menyebut motif menenteramkan
hati Aus dan Khazraj, bekas sekutu mereka, dan menyebut bahwa
perbuatan membocorkan rahasia itu dianggap tercela oleh kaumnya
sendiri. Tentang *li-yuḥājjūkum bihi ʿinda rabbikum*: Hamka
memahaminya sebagai perdebatan dengan Muhammad dan pengikutnya di
dunia yang berujung pada pengakuan di hadapan Tuhan; Al-Mishbah
memahaminya ganda — mengalahkan hujah di dunia dan mempermalukan di
hari Kemudian; Kemenag memahaminya sebagai alasan kuat kaum mukmin
mengalahkan hujah mereka di hadapan Allah. Lihat §9 butir 1.

### §5.3 — QS 2:77 — Allah mengetahui yang disembunyikan dan yang dinyatakan

- **Arab (Tanzil Utsmani v1.1):** أَوَلَا يَعْلَمُونَ أَنَّ ٱللَّهَ يَعْلَمُ مَا يُسِرُّونَ وَمَا يُعْلِنُونَ
- **Terjemahan Indonesia (Kemenag 2019, aplikita.com):** "Tidakkah mereka tahu bahwa Allah mengetahui apa yang mereka sembunyikan dan apa yang mereka nyatakan?"

**Hamka** (Tanwir.id; reproduksi Tafsir Al-Azhar): banyak hal dapat
disimpulkan dari ayat ini. Pertama, menjadi teranglah bahwa Nabi kita
dan sahabat-sahabatnya tidak pernah terlebih dahulu membaca Kitab
Taurat, sebagaimana didakwakan setengah kaum Orientalis — di antaranya
Goldziher, seorang Orientalis Yahudi. Maka pengetahuan Nabi Muhammad
bahwa dirinya tersebut dalam Taurat adalah semata-mata dari wahyu.
Kesan yang lain ialah bahwa rahasia kecurangan itu dengan ayat ini
telah dibuka: inilah rahasia yang dibuat jadi rahasia oleh ahbar dan
ruhban mereka, yang terus disingkap oleh ayat, sehingga mereka mesti
berhitung benar-benar terlebih dahulu sebelum terus-menerus berbuat
curang. Lain pula halnya dengan para pengikut mereka — yaitu yang keras
fanatik mempertahankan pendirian, tetapi tidak mengerti apa sebenarnya
isi Kitab yang mereka pertahankan itu; mereka disebut pada ayat
seterusnya (2:78).

**Quraish Shihab (Al-Mishbah)** (teks langsung, Jilid 1, hlm. 239
menurut pemindaian): Allah berfirman menyangkut orang-orang munafik
itu: tidakkah mereka mengetahui, baik mereka yang munafik maupun yang
secara tegas menolak beriman, bahwa Allah mengetahui segala yang
mereka sembunyikan dan segala yang mereka nyatakan? Apa yang mereka
rahasiakan dengan apa yang mereka nyatakan sama-sama dalam pengetahuan
Allah; keduanya jelas dan sama tingkat kejelasannya di sisi Allah.
Rahasia adalah apa yang tidak Anda bisikkan kepada orang lain — yang
Anda ketahui tetapi tidak ingin diketahui orang lain; adapun yang nyata
adalah apa yang diketahui orang lain atau yang Anda tidak keberatan
bila diketahui orang lain. Ayat ini menyatakan bahwa Allah mengetahui
yang dirahasiakan dan mengetahui juga apa yang dinyatakan. Di tempat
lain Allah menambahkan juga yang lebih rahasia (Taha 20:7) — yakni
selain yang disebutkan di atas, Allah juga mengetahui apa yang berada
di bawah sadar manusia dan sudah dilupakannya, atau yang belum
dikerjakan dan akan dirahasiakannya.

**Kemenag (tahlili):** ayat ini sebagai celaan dan pukulan bagi orang
Yahudi, terutama bagi para pemalsu yang menyembunyikan sifat-sifat
Nabi Muhammad dan mengubah kitab suci mereka, seolah-olah mereka
hendak menyembunyikan kekufuran dan kedustaan mereka. Tetapi Allah
mengetahui tentang segala yang mereka lahirkan (tampakkan), yaitu
memperlihatkan keimanan dan bermuka manis.

**Kemenag (ringkas):** ayat sebelumnya menguraikan sikap sebagian
orang-orang Yahudi yang menyembunyikan kekafiran dan berpura-pura
memeluk Islam, sedang ayat ini mengingatkan mereka dan siapa pun yang
berperilaku seperti mereka: tidakkah mereka tahu bahwa Allah
mengetahui apa yang mereka sembunyikan dan apa yang mereka nyatakan?

**Pola (2:77):** ketiga mufasir sepakat ayat ini teguran langsung atas
persekongkolan 2:76 — tidak ada rahasia bagi Allah. **Hamka**
satu-satunya yang menarik ayat ini ke pembelaan kenabian: Nabi dan
para sahabat tidak pernah membaca Taurat, sehingga pengetahuan tentang
disebutnya Nabi dalam Taurat semata-mata dari wahyu — jawaban atas
dakwaan Orientalis (ia menyebut Goldziher); ia juga menjadikan ayat
ini jembatan ke 2:78 (para pengikut yang fanatik tetapi tidak
mengerti). **Al-Mishbah** satu-satunya yang menguraikan definisi
*rahasia* vs *nyata* dan memperluas dengan Taha 20:7 (Allah
mengetahui yang lebih rahasia lagi — yang di bawah sadar dan yang
belum dikerjakan). **Kemenag (tahlili)** paling singkat: ayat ini
celaan dan pukulan, terutama bagi para pemalsu yang menyembunyikan
sifat-sifat Nabi dan mengubah kitab; **Kemenag (ringkas)**
satu-satunya yang memperluas sasaran peringatan kepada "siapa pun
yang berperilaku seperti mereka". Ayat ini tidak diberi uraian
panjang oleh satu pun dari ketiganya — semuanya sepakat pada inti
yang sama dengan penekanan yang berbeda.

### §5.4 — QS 2:78 — Golongan ummi: tidak mengetahui Kitab kecuali angan-angan

- **Arab (Tanzil Utsmani v1.1):** وَمِنْهُمْ أُمِّيُّونَ لَا يَعْلَمُونَ ٱلْكِتَٰبَ إِلَّآ أَمَانِىَّ وَإِنْ هُمْ إِلَّا يَظُنُّونَ
- **Terjemahan Indonesia (Kemenag 2019, aplikita.com):** "Di antara mereka ada yang umi (buta huruf), tidak memahami Kitab (Taurat), kecuali hanya berangan-angan dan mereka hanya menduga-duga."

**Hamka** (Tanwir.id; reproduksi Tafsir Al-Azhar): mereka hanya taqlid
kepada guru — apa kata guru, itulah yang benar; menyelidik dan memakai
fikiran sendiri tidak sanggup; bahkan menulis dan membacapun tidak
bisa, apatah lagi akan membaca Kitab Taurat itu. Yang mereka pegang
hanya apa yang diterangkan guru. Maka penuhlah mereka dengan
dongeng-dongeng, khayal, pelajaran yang tidak-tidak dan tidak dekat
sedikit juga dengan kebenaran. Kalau diajak membicarakan yang sekarang,
mereka hanya sanggup menceriterakan yang dahulu. Kalau diajak kepada
kenyataan, mereka lari ke dalam angan-angan. Agama mereka hanya
sangka-sangka, entah ia entah tidak; tetapi bagi mereka angan-angan
itu adalah pegangan teguh, dan mereka tidak boleh ditegur atas
kesalahan mereka. Telah membatu dan membeku faham mereka. Dalam
ketaatan mereka pegang apa yang diajarkan guru dengan tidak memakai
fikiran; mereka berhati sempit dan benci kepada orang lain. Demikianlah
keadaan kaum Bani Israil atau Yahudi seketika syariat Islam mulai
bangkit — agama yang telah tinggal dalam sebutan lidah belaka. Dan
beginilah suasana beragama pada segala zaman, apabila kebebasan
berfikir telah dibendung dan ditutup oleh orang-orang yang disebut
pemimpin agama sendiri. Sebab itu bila membaca ayat yang seperti ini,
seyogianya kita umat Islam yang telah 14 abad jaraknya dari zaman Nabi
berfikir kalau-kalau kita telah ditimpa pula oleh penyakit seperti ini.
Syukurlah agama kita Islam tidak mempunyai kependetaan, yaitu
pemuka-pemuka agama yang wajib dipatuhi walaupun telah jauh terpesong
daripada yang telah digariskan Allah; sungguhpun demikian, dalam
peredaran zaman, gejala-gejala seperti ini pernah juga kejadian.

**Quraish Shihab (Al-Mishbah)** (teks langsung, Jilid 1, hlm. 239–241
menurut pemindaian): kalau ayat sebelum ini mengisyaratkan bahwa
orang-orang yang diuraikan sifatnya itu mengetahui tentang kitab suci,
maka ada lagi kelompok lain. Menurut al-Biqa'i, kelompok ini lebih
buruk dari yang disebut sebelumnya — karena yang sebelumnya adalah
orang-orang yang tahu, sehingga dengan mengingatkan atau menunjukkan
kekeliruannya boleh jadi mereka malu dan memperbaiki diri; adapun
yang dibicarakan ayat ini, mereka adalah orang-orang bodoh, tidak
dapat mengerti, lagi keras kepala dan buruk perangainya. Ayat ini
menyatakan: di antara mereka, yakni orang Yahudi, ada juga kelompok
*ummiyyun* — mereka tidak mengetahui al-Kitab, tetapi *amani*, yakni
angan-angan belaka, yang lahir dari kebohongan yang disampaikan oleh
pendeta-pendeta Yahudi tanpa ada dasarnya — dan mereka hanya
menduga-duga. Kata *ummiyyun* mengandung arti orang-orang yang tidak
memiliki pengetahuan tentang kitab suci, atau bahkan mereka yang buta
huruf; *ummiyyun* terambil dari kata *umm*, yakni ibu — seakan-akan
keadaan mereka dari segi pengetahuan sama dengan keadaannya ketika
baru dilahirkan oleh ibunya. Ayat ini dapat merupakan alasan ketiga
mengapa Nabi dan umat Islam diperingatkan agar jangan mengharap banyak
menyangkut keimanan orang-orang Yahudi: karena ada di antara mereka
yang tidak mengetahui al-Kitab, yakni Taurat dan kandungannya, sehingga
keadaan mereka tidak seperti yang mengetahui dari kitab suci Taurat
bahwa Nabi Muhammad adalah utusan Allah. Jika hanya tidak mengetahui
tentang hal itu, boleh jadi masih memungkinkan mereka beriman. Tetapi
sebenarnya keadaan mereka lebih dari itu: yang mereka ketahui atau
yakini hanyalah *amani*, yakni angan-angan belaka. Kata *amani*
adalah bentuk jamak dari *umniyyah* yang dapat berarti angan-angan,
harapan-harapan kosong, dongeng-dongeng, atau kebohongan; dapat juga
berarti bacaan tanpa upaya pemahaman atau penghayatan. Seorang
berbohong karena dia mengharapkan sesuatu sesuai dengan apa yang
diberitakannya; harapan yang tidak tercapai juga dapat mendorong si
pengharap berbohong atau membohongi dirinya sendiri dengan membayangkan
yang tidak terdapat di dunia nyata. Keyakinan yang batil adalah
kebohongan, atau hal-hal yang dianggap oleh yang bersangkutan sebagai
sesuatu yang hak dan benar padahal dia tidak demikian. Membaca sesuatu
tanpa dipahami atau tanpa dihayati tujuannya sama saja dengan bohong.
Begitulah kata *amani* pada akhirnya mengandung makna kebohongan.
Demikianlah kelompok *ummiyyun* itu hanya memiliki harapan-harapan
kosong yang tidak berdasar — misalnya bahwa yang masuk surga hanya
orang-orang Yahudi, atau bahwa mereka tidak disiksa di neraka kecuali
beberapa hari. Mereka itu hanya percaya dongeng, takhayul, dan khurafat
yang diajarkan oleh pemuka agama mereka. Dalam sebuah riwayat
dikemukakan bahwa sahabat Nabi, Ibn 'Abbas, menafsirkan kata
*ummiyyun* dalam arti tidak mengetahui makna pesan-pesan kitab suci,
walau boleh jadi mereka menghafalnya; mereka hanya berangan-angan,
atau *amani* dalam istilah ayat di atas, yang ditafsirkan oleh Ibn
'Abbas dengan "sekadar membacanya". Keadaan yang demikian itulah yang
disebutkan al-Qur'an seperti keledai yang memikul buku-buku (al-Jumu'ah
62:5). Sebenarnya ketiga sifat tersebut (angan-angan, dongeng, dan
bacaan yang tidak dihayati) dapat dipahami sebagai maksud ayat ini,
karena memang ketiganya merupakan sifat sebagian orang Yahudi — bahkan
sebagian orang beragama termasuk kita umat Islam. Ini tercela; apalagi,
seperti bunyi penutup ayat itu, mereka juga hanya menduga-duga dalam
segala hal yang berkaitan dengan agama. Sifat di atas dapat mengantar
pelakunya kepada kecelakaan, tetapi ayat berikut (2:79) menjelaskan
siapa yang lebih wajar menerima kecelakaan besar.

**Kemenag (tahlili):** dalam ayat ini diberitahukan tentang
orang-orang awam pengikut-pengikut mereka yang mengikuti saja kemauan
pendeta-pendeta yang memutarbalikkan isi Taurat. Baik pemimpin ataupun
pengikutnya, keduanya dalam kesesatan. Di antara orang-orang Yahudi itu
ada golongan ummi, yaitu orang-orang yang buta huruf, tidak dapat
membaca dan menulis. Mereka hanya dapat menghafal Kitab Taurat, tetapi
mereka tidak dapat memahami makna dan kandungan isinya, dan amal
perbuatannya pun tidak dapat mencerminkan apa yang dimaksud oleh isi
Taurat itu. Mereka adalah kaum yang hanya mendasarkan sesuatu kepada
sangkaan saja, tidak sampai kepada martabat keyakinan yang berdasarkan
keterangan-keterangan yang pasti dan tidak meragukan. Orang-orang
Yahudi itu memang banyak ingkar terhadap kebenaran, meskipun kebenaran
itu telah terang dan jelas. Mereka banyak mendustakan ayat-ayat Allah,
dan paling banyak tertipu oleh dirinya sendiri serta suka memakan harta
orang lain dengan cara haram, seperti riba, menipu, dan suap. Mereka
menganggap bahwa mereka adalah orang yang paling utama di antara bangsa
di dunia.

**Kemenag (ringkas):** (sebagian, terpotong) setelah kelakuan kelompok
cendekia dan tokoh agama Yahudi dijelaskan pada ayat-ayat sebelumnya,
ayat-ayat berikut menjelaskan kelompok lain di kalangan Bani Israil,
yaitu bahwa di antara mereka ada yang buta huruf, tidak bisa membaca
dan menulis, atau bodoh dan keras hati, tidak memahami makna dan pesan
Kitab Taurat dengan pemahaman yang penuh penghayatan, kecuali hanya
berangan-angan berupa kebohongan yang disajikan oleh pemuka agama
mereka dan dikatakan sebagai kebenaran, dan mereka hanya menduga-duga,
sebab... (cuplikan terpotong di sini; D-05).

**Pola (2:78):** ketiga mufasir sepakat golongan ini ialah orang awam
yang tidak memahami Taurat dan hanya mengikuti pendeta/guru mereka,
sehingga agamanya hanya sangkaan dan angan-angan. **Hamka**
menekankan taqlid buta dan pembekuan pikiran — mereka tidak sanggup
menyelidik dan memakai fikiran sendiri, hatinya sempit dan benci
kepada orang lain — lalu menariknya ke masa kini: beginilah suasana
beragama pada segala zaman apabila kebebasan berfikir dibendung oleh
pemimpin agama sendiri, dan umat Islam 14 abad sesudah Nabi patut
bercermin apakah penyakit yang sama telah menimpanya; ia satu-satunya
yang menegaskan bahwa Islam tidak mempunyai kependetaan. **Al-Mishbah**
paling analitis soal kata: *ummiyyun* dari *umm* (ibu) — keadaan
pengetahuan seperti bayi baru lahir; *amani* mencakup empat makna
(angan-angan, dongeng, kebohongan, bacaan tanpa pemahaman) yang
bermuara pada kebohongan; ia mengutip al-Biqa'i (kelompok ini lebih
buruk daripada kelompok yang tahu, karena yang tahu masih bisa malu
dan memperbaiki diri), Ibn 'Abbas (*ummiyyun* = tidak tahu makna
pesan kitab walau menghafalnya; *amani* = sekadar membacanya), dan
al-Jumu'ah 62:5 (keledai memikul buku); ia juga satu-satunya yang
menyebut contoh isi angan-angan itu — surga hanya untuk Yahudi, dan
neraka hanya beberapa hari (jembatan ke 2:80). **Kemenag (tahlili)**
satu-satunya yang mencatat bahwa mereka hanya dapat menghafal Taurat
tanpa memahami maknanya, dan menambahkan watak lain: tertipu oleh
diri sendiri, memakan harta haram (riba, tipu, suap), dan menganggap
diri bangsa paling utama. **Kemenag (ringkas)** menambahkan rumusan
"bodoh dan keras hati" serta "pemahaman yang penuh penghayatan" sebagai
tolok ukur. Lihat §9 butir 2.

### §5.5 — QS 2:79 — Celaka bagi penulis kitab dengan tangan mereka

- **Arab (Tanzil Utsmani v1.1):** فَوَيْلٌ لِّلَّذِينَ يَكْتُبُونَ ٱلْكِتَٰبَ بِأَيْدِيهِمْ ثُمَّ يَقُولُونَ هَٰذَا مِنْ عِندِ ٱللَّهِ لِيَشْتَرُوا۟ بِهِۦ ثَمَنًا قَلِيلًا ۖ فَوَيْلٌ لَّهُم مِّمَّا كَتَبَتْ أَيْدِيهِمْ وَوَيْلٌ لَّهُم مِّمَّا يَكْسِبُونَ
- **Terjemahan Indonesia (Kemenag 2019, aplikita.com):** "Celakalah orang-orang yang menulis kitab dengan tangan mereka (sendiri), kemudian berkata, 'Ini dari Allah,' (dengan maksud) untuk menjualnya dengan harga murah. Maka, celakalah mereka karena tulisan tangan mereka dan celakalah mereka karena apa yang mereka perbuat."

**Hamka** (Tanwir.id; reproduksi Tafsir Al-Azhar): salah satu dari
sebab kerusakan yang menimpa Bani Israil itu disebutkan pada ayat yang
selanjutnya. Padahal Kitab Taurat mereka sendiri sudah ada; sekarang
mereka tambah lagi dengan penafsiran sendiri, membuat hukum *ushul*
dan *furu'* — pokok dan ranting. Setelah pekerjaan membuat kitab itu
selesai, mereka berkata bahwa ini adalah dari Tuhan, disamakan dengan
wahyu Ilahi yang tidak boleh diganggu gugat lagi. Orang yang bodoh,
yang ummi, tak tahu tulis baca sebagai tersebut tadi, menerimalah apa
yang beliau-beliau tulis itu sebagai wahyu Ilahi, kata suci yang tidak
boleh dibantah. Orang-orang yang mencari keuntungan untuk diri
berbesar hatilah dan maulah membayar — dibayar dengan uang berbilang
atau dengan pangkat, kedudukan, kebesaran duniawi. Berapapun besar
jumlahnya, atau berapapun tinggi pangkat yang didapat, semuanya adalah
harga yang sedikit; atau lebih tegas lagi, tidak ada harganya. "Celaka
bagi mereka dari apa yang ditulis oleh tangan mereka" — karena yang
ditulis itu adalah palsu, karena mereka akan bertanggungjawab di
hadapan Allah karena berbohong dan menipu manusia; "dan celaka bagi
mereka lantaran penghasilan mereka". Memang orang Yahudi mempunyai lagi
di samping Taurat kitab agama yang bernama Talmud. Akan berapalah
lamanya penghasilan harga yang sedikit itu akan mereka rasai? Padahal
mereka telah memutarbalik kebenaran? Akan berapa lamakah kepalsuan bisa
berlaku? Akan berapa lamakah manusia bisa diperbodoh? Pemeluk agama
yang manapun yang pemimpinnya sudah sampai kepada taraf jual-beli agama
seperti ini, kutuk Tuhan mesti memakan mereka; kecelakaan tidak dapat
dielakkan. Oleh sebab itu ayat ini — yang sebab turunnya ialah Bani
Israil di zaman Rasul — namun kita kaum Muslimin haruslah mengoreksi
diri sendiri dengan dia. Sebab tersebut dalam sebuah hadis yang sahih,
sabda Rasulullah: "Sesungguhnya akan kamu ikuti jejak orang yang
sebelum kamu, sejengkal demi sejengkal dan sehasta demi sehasta."
Ketika menafsirkan ayat ini, janganlah kita tersenyum-senyum membaca
kejahatan Yahudi di zaman Nabi, dan kita lupa kelalaian kita di zaman
sekarang; karena suasana yang sudah sampai ke tingkat inilah maka kita
telah dapat dijajah oleh bangsa-bangsa yang berlainan agama dengan kita
lebih dari 300 tahun lamanya.

**Quraish Shihab (Al-Mishbah)** (teks langsung, Jilid 1, hlm. 241–243
menurut pemindaian): setelah menjelaskan keburukan sifat mereka, ayat
ini menegaskan akibat keburukan itu: kecelakaan yang besar — yakni
himpunan dari segala macam siksa, atau lembah di neraka yang disediakan
bagi orang-orang — baik orang Yahudi itu maupun selain mereka — yang
menulis sesuatu atas dorongan hawa nafsunya di dalam al-Kitab yang
diturunkan Allah, menulisnya dengan tangan mereka sendiri, lalu
dikatakannya "ini, yakni apa yang ditulisnya itu, dari Allah", dengan
maksud memperoleh keuntungan yang sedikit dengan perbuatan itu. Maka
kecelakaan besarlah bagi mereka akibat apa — yakni kebohongan — yang
telah ditulis oleh tangan mereka sendiri, dan kecelakaan besarlah bagi
mereka akibat apa yang (sedang dan akan) mereka kerjakan. Kecelakaan
besar wajar menimpa yang telah menulis kitab suci dengan tangannya
sendiri dan mengubahnya — karena salah satu penyebab utama dari
keengganan sementara orang Yahudi beriman, apalagi *ummiyyun* itu,
adalah para pemuka agama mereka itu, yang mengubah kitab Taurat,
mengajarkan kepercayaan keliru, dan lain-lain sebagainya; mereka tidak
menjalankan fungsi kecendekiawanan dan pengetahuan agama mereka untuk
mengantar umatnya menuju jalan yang benar. Kata *bi-aidīhim* (dengan
tangannya sendiri) mengisyaratkan bahwa perubahan kitab Taurat itu
dilakukan oleh para pemuka agama Yahudi dengan amat sengaja,
bersungguh-sungguh, dan tidak menugaskan orang lain melakukannya, agar
benar-benar sesuai apa yang tertulis dengan keinginan nafsu mereka —
ini karena mereka bermaksud memutarbalikkan fakta dan menyatakan "ini
bersumber dari Allah", padahal kenyataannya tidak demikian. Mereka
lakukan itu dengan tujuan mendapat harga, yakni keuntungan yang sedikit
dengan perbuatannya itu. Kalimat *tsamanan qalīlan* (keuntungan yang
sedikit) artinya kepentingan duniawi berupa pangkat, kedudukan,
pengaruh, dan materi; semua itu dinilai sedikit karena betapapun
besarnya gemerlap duniawi yang mereka peroleh, ia pada hakikatnya
sedikit jika dibanding dengan kerugian dan kebinasaan yang akan menimpa
mereka kelak. Maka kecelakaan besar bagi mereka akibat apa yang mereka
telah tulis dengan tangan mereka sendiri, dan kecelakaan besar pula
akibat apa yang sedang dan akan mereka perbuat itu. Kecelakaan akan
menimpa mereka dua kali: pertama sewaktu menulis pemutarbalikan kitab
suci, dan kedua akibat dosa-dosa yang terus bertumpuk di atas pundak
mereka — ini karena setiap yang melakukan sesuatu yang baru, baik
positif atau negatif, kemudian diikuti oleh orang lain, maka yang
melakukan pertama kali itu akan memperoleh ganjaran atau dosa
perbuatannya ditambah dengan dosa-dosa yang dilakukan orang lain. Nabi
bersabda: "Siapa yang melakukan sesuatu yang buruk dan menjadi
kebiasaan orang banyak, maka dia menanggung dosanya dan dosa-dosa
orang yang melakukannya sampai hari Kiamat." Itulah sebabnya penutup
ayat di atas menggunakan bentuk kata kerja masa lampau ketika berbicara
tentang apa yang mereka telah tulis, dan kata kerja masa kini dan
datang ketika menjelaskan apa yang mereka perbuat itu. Ayat ini
dipahami oleh sementara ulama sebagai isyarat jelas menyangkut apa
yang dialami oleh Bani Isra'il dan kitab suci Taurat setelah
pembumihangusan Bait al-Maqdis tahun 588 SM: ketika itu Taurat
disimpan di satu tempat dan ikut terbakar, padahal ia tidak dihafal
oleh masyarakatnya — apalagi hanya imam-imam Bani Lewi yang bertugas
memeliharanya. Nabi Musa pun — menurut Perjanjian Lama Kitab Ulangan
31:9 — hanya mewajibkan pembacaan hukum Taurat setiap tujuh tahun.
Karena itu, walaupun boleh jadi ada usaha menulisnya kembali ketika
itu, tetapi karena Taurat tidak tersebar luas bahkan tidak dihafal,
maka tentu saja telah terjadi perubahan-perubahan, apalagi ketika itu
telah terjadi kedurhakaan dan penyelewengan agama dari masyarakat
Yahudi. Selanjutnya Bait al-Maqdis dihancurkan lagi oleh Titus tahun
40 M; Taurat yang telah ditulis kembali sebelum ini — dan yang pasti
tidak otentik lagi itu — terbakar lagi. Orang-orang Yahudi pun
bertebaran ke seluruh penjuru melarikan diri dari kekejaman Titus. Ini
menjadikan Taurat semakin jauh dari keasliannya; karena itu para
peneliti agama menjelaskan bahwa Taurat telah mengalami perubahan dan
apa yang ada sekarang bukan lagi asli, paling tidak sebagian di
antaranya. Sementara pakar berkata bahwa Kitab Ulangan dari Perjanjian
Lama ditulis oleh seorang Yahudi yang bermukim di Mesir pada masa raja
Yusyia, salah seorang penguasa Yahudi.

**Kemenag (tahlili):** pada ayat ini dijelaskan siapa orang-orang yang
terlibat dalam pemalsuan kitab suci, yaitu mereka yang menyesatkan
dengan mengada-adakan dusta terhadap Allah dan memakan harta orang lain
dengan cara yang tidak sah. Orang-orang yang bersifat seperti itu akan
celaka, terutama pendeta mereka yang menulis kitab Taurat dengan
menuruti kemauan sendiri, kemudian mengatakan kepada orang awam bahwa
inilah Taurat yang sebenarnya. Mereka berbuat begitu untuk mendapatkan
keuntungan duniawi seperti pangkat, kedudukan, dan harta benda.
Diterangkan bahwa keuntungan yang mereka ambil itu amat sedikit
dibanding dengan kebenaran yang dijualnya yang sebenarnya sangat mahal
dan tinggi nilainya. Kemudian Allah mengulangi ancaman-Nya terhadap
perbuatan pendeta Yahudi itu, bahwa kepada mereka akan ditimpakan
siksaan yang pedih. Pendeta-pendeta Yahudi yang menulis Taurat itu
melakukan tiga kejahatan, yaitu: (1) menyembunyikan sifat-sifat Nabi
yang disebut dalam Taurat; (2) berdusta kepada Allah; (3) mengambil
harta orang lain dengan cara yang tidak sah. Para pendeta itu berkata,
"Kitab ini dari Allah." Padahal Kitab itu sama sekali bukan dari Allah.
Kitab tersebut justru menghambat manusia untuk memperhatikan Kitab
Allah dan petunjuk-petunjuk yang ada di dalamnya. Perbuatan itu hanya
dilakukan oleh: (1) orang yang memang keluar dari agama, yang sengaja
merusak agama dan menyesatkan pengikut-pengikutnya — ia memakai pakaian
agama dan menampakkan diri sebagai orang yang mengadakan perbaikan
untuk menipu manusia agar orang-orang tersebut menerima apa yang dia
tulis dan apa yang dia katakan; (2) orang yang sengaja menakwilkan dan
sengaja membuat tipu muslihat agar mudah bagi manusia menyalahi agama
— orang ini berbuat demikian untuk mencari harta dan kemegahan.

**Kemenag (ringkas):** akibat perbuatan itu, maka celakalah dan
binasalah orang-orang Yahudi dan yang selain mereka yang menulis kitab
Taurat atau lainnya dengan tangan mereka sendiri, kemudian berkata
dengan penuh kebohongan, "Ini adalah kitab suci yang datang dari
Allah." Mereka melakukan itu dengan maksud untuk menjualnya dengan
harga murah, yaitu kesenangan dunia yang murah dengan cara menukar yang
murah itu dengan sesuatu yang mahal, yaitu kebenaran. Maka celakalah
mereka akibat perkataan dusta mereka tentang Allah, karena tulisan
tangan mereka itu penuh kebohongan, penyelewengan, dan penyimpangan,
dan celakalah mereka karena apa, yakni kebohongan, yang mereka perbuat
dengan memalsukan dan mengubah ayat untuk kepentingan dan keuntungan
sesaat, dan celakalah mereka karena harta yang mereka peroleh dari
perbuatan mereka itu. (Bagian akhir setelah "karena..." hanya terbaca
lewat silang-cek litequran.net; D-05.)

**Pola (2:79):** ketiga mufasir sepakat inti kejahatannya tiga lapis —
menulis/mengubah dengan tangan sendiri, mengklaimnya dari Allah, dan
menjualnya demi keuntungan dunia yang sedikit — dan sepakat ancaman
*wayl* diulang tiga kali: atas tulisan, atas perbuatan, dan atas
hasilnya. **Hamka** menekankan bentuk kejahatannya: mereka menambah
Taurat dengan penafsiran sendiri, membuat hukum *ushul* dan *furu'*,
lalu menyamakannya dengan wahyu yang tidak boleh diganggu gugat;
korbannya ialah orang ummi yang menerimanya sebagai kata suci yang
tidak boleh dibantah; ia satu-satunya yang menyebut Talmud sebagai
kitab tambahan di samping Taurat, dan satu-satunya yang menutup dengan
koreksi diri umat Islam — hadis tentang mengikuti jejak umat sebelum
kamu sejengkal demi sejengkal — serta penjajahan lebih dari 300 tahun
sebagai akibat suasana jual-beli agama. **Al-Mishbah** paling rinci
soal bahasa dan struktur: *wayl* = himpunan segala macam siksa atau
lembah di neraka; *bi-aidīhim* menandakan kesengajaan penuh (tidak
menugaskan orang lain); *thamanan qalīlan* = pangkat, kedudukan,
pengaruh, materi; perbedaan bentuk kata kerja (lampau untuk yang
ditulis, kini/datang untuk yang diperbuat) menandakan kecelakaan dua
kali — saat menulis dan akibat dosa yang terus bertumpuk karena diikuti
orang lain (dengan hadis tentang menanggung dosa orang yang mengikuti);
ia satu-satunya yang memberi latar sejarah perubahan Taurat —
pembumihangusan Bait al-Maqdis 588 SM, Taurat yang tidak dihafal
masyarakat dan hanya dipelihara imam Bani Lewi, pembacaan tujuh tahunan
(Ulangan 31:9), penghancuran oleh Titus tahun 40 M — dan mencatat
pendapat bahwa Kitab Ulangan ditulis seorang Yahudi di Mesir pada masa
raja Yusyia. **Kemenag (tahlili)** satu-satunya yang merumuskan tiga
kejahatan pendeta secara bernomor (menyembunyikan sifat Nabi, berdusta
kepada Allah, mengambil harta orang lain dengan cara tidak sah) dan
dua tipe pelakunya (yang keluar dari agama dan sengaja merusak dengan
berpakaian agama; yang menakwil dengan tipu muslihat demi harta dan
kemegahan). **Kemenag (ringkas)** menambahkan rumusan "menukar yang
murah itu dengan sesuatu yang mahal, yaitu kebenaran" dan memperluas
sasaran ancaman kepada "orang-orang Yahudi dan yang selain mereka".
Lihat §9 butir 3.

### §5.6 — QS 2:80 — Klaim neraka hanya beberapa hari

- **Arab (Tanzil Utsmani v1.1):** وَقَالُوا۟ لَن تَمَسَّنَا ٱلنَّارُ إِلَّآ أَيَّامًا مَّعْدُودَةً ۚ قُلْ أَتَّخَذْتُمْ عِندَ ٱللَّهِ عَهْدًا فَلَن يُخْلِفَ ٱللَّهُ عَهْدَهُۥٓ ۖ أَمْ تَقُولُونَ عَلَى ٱللَّهِ مَا لَا تَعْلَمُونَ
- **Terjemahan Indonesia (Kemenag 2019, aplikita.com):** "Mereka berkata, 'Neraka tidak akan menyentuh kami, kecuali beberapa hari saja.' Katakanlah, 'Sudahkah kamu menerima janji dari Allah sehingga Allah tidak akan mengingkari janji-Nya ataukah kamu berkata tentang Allah sesuatu yang tidak kamu ketahui?'"

**Hamka** (Tafsir Al-Azhar): **KOSONG/DRAF pada sesi ini** — tidak
diisi dari Al-Mishbah atau Kemenag (D-02). Artikel reproduksi daring
(Tanwir.id) untuk ayat 80 tidak ditemukan melalui penelusuran pada
sesi ini; pemindaian *Tafsir Al-Azhar* Jilid 1 (academia.edu) memang
terbuka dan penelusuran di dalamnya menemukan satu padanan frasa
("Kalau hanya beberapa hari saja di …"), tetapi pembacaan konteksnya
gagal karena batas permintaan (429) dan tidak diulang. Perbandingan
pada ayat ini karena itu timpang dan harus dinyatakan demikian di
prototipe.

**Quraish Shihab (Al-Mishbah)** (teks langsung, Jilid 1, hlm. 243–245
menurut pemindaian): ayat yang lalu mengandung makna bahwa mereka
telah memutarbalikkan kandungan kitab Taurat, menambah dan
menguranginya sesuai selera mereka; karena itu ayat ini melanjutkan
dengan memberi salah satu contoh pemutarbalikan itu: "Dan mereka juga
berkata, 'Kami sekali-kali tidak akan disentuh oleh api — yakni api
neraka — di akhirat nanti, kecuali beberapa hari saja yang segera akan
berlalu.'" Allah mengajar Nabi Muhammad dan umatnya untuk menjawab
angan-angan mereka itu: katakanlah, hai Muhammad, sambil menolak
anggapan mereka dan mengecamnya — "Sudahkah kamu menerima menyangkut
apa yang kamu katakan itu janji dari Allah, sehingga dengan demikian
Allah tidak akan memungkiri janji-Nya dan kamu benar-benar tidak akan
disentuh api neraka kecuali beberapa hari? Sudah adakah janji itu,
ataukah kamu mengatakan terhadap Allah apa yang tidak kamu ketahui?"
Firman-Nya *lan tamassanā an-nār* (kami sekali-kali tidak akan
disentuh oleh api neraka) adalah ucapan mereka; perhatikanlah
bagaimana mereka berkata *disentuh*, artinya terkena sedikit — yakni
tidak banyak. Itu pun kecuali beberapa hari saja, yakni empat puluh
hari selama kami menyembah sapi, atau tujuh hari sebanyak hari-hari
dalam seminggu. Demikian yang terdengar dari mereka menjelaskan makna
beberapa hari itu. Allah membantah mereka melalui perintah-Nya kepada
Nabi Muhammad: tanyakanlah, sudahkah — yakni pernahkah — kalian
menerima janji dari Allah? Tentu saja kalau janji itu ada, pasti Allah
tidak mengingkari janji-Nya. Ataukah kalian menyatakan atas nama Allah
sesuatu yang tidak kalian ketahui? Perhatikan jawaban yang diajarkan
itu: Nabi bukannya diperintah untuk berkata, "Ataukah kalian berbohong,
membuat-buat ucapan atas nama Allah yang tidak Dia ucapkan?" Yang
berbohong pasti mengetahui bahwa dia membuat-buat ucapan. Redaksi yang
diajarkan untuk ditanyakan kepada mereka itu tidak secara kasar menuduh
mereka berbohong; memang di celahnya ada kesan bahwa ucapan itu tidak
benar, tetapi ketidakbenarannya bukan karena berbohong, melainkan
karena mereka tidak mengetahui. Itulah yang diajarkan Allah untuk
diucapkan oleh Nabi. Sekali lagi, pesan yang dikandungnya sama, tetapi
yang diajarkan untuk diucapkan lebih sopan dan tidak menyinggung
perasaan. Orang-orang Yahudi ketika berkata bahwa mereka hanya beberapa
hari di neraka, mengatakan pula bahwa bila mereka keluar dari neraka,
maka yang akan menempati tempat mereka adalah orang-orang Islam. Imam
Bukhari meriwayatkan melalui Abu Hurairah bahwa ketika Khaibar
dikuasai kaum muslimin, orang-orang Yahudi menghadiahkan kepada Nabi
makanan yang terbuat dari seekor kambing yang beracun. Nabi
memerintahkan agar mengumpulkan semua orang Yahudi yang ada di sekitar
Khaibar, kemudian beliau bersabda: "Saya akan bertanya kepada kalian
tentang sesuatu, apakah kalian akan menjawab dengan benar?" Mereka
mengiayakan. Nabi bertanya, "Siapa ayah kalian?" Mereka menyebut si A,
maka Nabi bersabda, "Kalian berbohong, ayah kalian adalah si Anu."
Mereka berkata, "Engkau berkata benar lagi jujur." Lalu Nabi bertanya,
"Siapakah penghuni neraka?" Mereka menjawab, "Kami akan masuk ke
neraka beberapa saat, kemudian kaum muslimin akan menggantikan tempat
kami." Nabi menjawab, "Terkutuklah kalian di dalamnya. Demi Allah kami
sekali-kali tidak akan menggantikan kalian." Nabi kemudian bertanya
tentang racun yang mereka letakkan di kambing yang disuguhkan pada
beliau; mereka mengaku, sambil berkata: "Jika engkau berbohong dalam
pengakuanmu sebagai nabi, maka kami dapat terhindar darimu, dan bila
benar, maka pasti makanan itu tidak akan berdampak buruk padamu."
(Lanjutan ayat ini, 2:81–82, menurut Al-Mishbah: sebenarnya tidak ada
janji dari Allah; bukan juga karena mereka tidak tahu — sumber
masalahnya adalah sikap pemutarbalikan mereka; yang benar ialah
barangsiapa berbuat dosa, yakni mempersekutukan Allah, dan diliputi
oleh dosanya sehingga seluruh segi kehidupannya tidak mengandung
sedikit ganjaran pun akibat ketiadaan iman kepada Allah, maka mereka
itulah penghuni neraka dan kekal di dalamnya; dan orang-orang yang
beriman serta beramal saleh adalah penghuni surga dan kekal di
dalamnya.)

**Kemenag (tahlili):** dalam ayat ini disebutkan lagi segi lain dari
kedurhakaan orang Yahudi, yaitu mengenai anggapan mereka bahwa mereka
tidak akan dibakar oleh api neraka kecuali hanya beberapa hari saja.
Maksudnya, mereka tidak kekal di dalam neraka karena menganggap diri
mereka adalah putra dan kekasih Allah. Kebanyakan orang Yahudi
berpendapat bahwa mereka dimakan api selama tujuh hari, karena umur
dunia menurut pendapat mereka 7000 tahun, maka siapa di antara mereka
yang tidak memperoleh keselamatan dan kemenangan serta kebahagiaan,
mereka akan mendekam dalam neraka selama 7 hari — sehari untuk tiap
1000 tahun.

**Kemenag (ringkas):** dan di antara bentuk kebohongan dan penyimpangan
yang mereka lakukan, mereka berkata, "Neraka tidak akan menyentuh kami
di akhirat kelak kecuali beberapa hari atau sesaat saja." Itu pun
sekadar sentuhan api, bukan siksaan yang bersifat abadi. Untuk
menjelaskan itu Allah memerintahkan kepada Rasul-Nya, "Katakanlah,
wahai Nabi Muhammad, 'Sudahkah kamu menerima janji dari Allah, Zat
yang mengatur segala urusan, sehingga kamu merasa tenang karena Allah
tidak akan mengingkari janji-Nya, ataukah kamu mengatakan tentang Allah
yang kekuasaan dan ilmu-Nya mencakup segala hal, sesuatu yang tidak
kamu ketahui?'" Keduanya tidak pernah terjadi: tidak ada perjanjian
antara mereka dengan Tuhan soal itu, dan tidak pula mereka mengatakan
itu karena tidak tahu. Mereka tahu, tetapi mengatakan yang sebaliknya.
(Poin "mereka tahu, tetapi mengatakan yang sebaliknya" hanya ada di
versi ringkas; bandingkan Al-Mishbah di atas yang justru menekankan
bahwa redaksi ayat tidak menuduh mereka berbohong melainkan tidak
mengetahui — lihat §9 butir 4.)

**Pola (2:80):** **Al-Mishbah** dan **Kemenag** sepakat klaim ini
contoh lain pemutarbalikan/angan-angan kosong (lanjutan 2:78–79) yang
berakar pada anggapan diri istimewa — putra dan kekasih Allah
(Kemenag). **Perbedaan pokok ada pada dua hal.** Pertama, jumlah hari:
**Kemenag (tahlili)** hanya menyebut pendapat kebanyakan — tujuh hari
(umur dunia 7000 tahun, sehari azab untuk tiap 1000 tahun);
**Al-Mishbah** mencatat dua versi yang terdengar dari mereka — empat
puluh hari selama menyembah sapi, atau tujuh hari sebanyak hari dalam
seminggu — tanpa memutuskan satu. Kedua, soal berbohong vs tidak tahu:
**Al-Mishbah** menekankan kesopanan redaksi ayat — Nabi diajarkan
bertanya "ataukah kamu mengatakan terhadap Allah apa yang tidak kamu
ketahui?" bukan "ataukah kamu berbohong", karena ketidakbenarannya
bukan karena berbohong melainkan karena tidak mengetahui; **Kemenag
(ringkas)** justru menegaskan sebaliknya — keduanya tidak pernah
terjadi, dan "mereka tahu, tetapi mengatakan yang sebaliknya".
**Al-Mishbah** satu-satunya yang menguraikan kata *tamassā* (hanya
disentuh sedikit) dan yang mengutip hadis Bukhari dari Abu Hurairah
tentang Khaibar — klaim bahwa kaum muslimin akan menggantikan tempat
mereka di neraka — serta jawaban Nabi, "Terkutuklah kalian di
dalamnya. Demi Allah kami sekali-kali tidak akan menggantikan
kalian." **Hamka:** uraian langsung KOSONG/DRAF. Lihat §9 butir 4
dan §10.

### §5.7 — Pola umum kelima ayat dan perbedaan penekanan ketiga mufasir

**Pola umum 2:76–80.** Kelima ayat ini satu rangkaian celaan atas
Bani Israil di Madinah sesudah peringatan 2:75 agar jangan terlalu
berharap mereka beriman: dua muka dan persekongkolan menyembunyikan
kebenaran (2:76–77), lalu pembedaan dua golongan di kalangan mereka —
yang tahu tetapi mengubah dan menyembunyikan (2:75–77) dan yang awam
lagi ummi yang hanya berangan-angan (2:78) — kemudian para pemuka yang
menulis kitab palsu dan menjualnya (2:79), dan akhirnya angan-angan
kosong mereka tentang neraka yang hanya beberapa hari (2:80). Ayat
2:80 menutup rangkaian dengan mengembalikan klaim mereka ke akar yang
sama: *amani* (2:78) yang diajarkan oleh para penulis kitab (2:79).
Ketiga mufasir sepakat bahwa yang dicela bukan ketidaktahuan semata,
melainkan sikap: menyembunyikan kebenaran yang diketahui, taqlid buta
kepada guru, menjual agama, dan merasa aman dari azab.

**Perbedaan penekanan ketiga mufasir.**

- **Hamka — jiwa, taqlid, dan cermin masa kini.** Ia membaca 2:76
  sebagai soal jiwa yang lemah dan ragu serta motif menjaga diri;
  2:77 sebagai pembelaan wahyu melawan dakwaan Orientalis (Goldziher)
  dan sebagai jembatan ke golongan pengikut; 2:78 sebagai penyakit
  taqlid buta dan pembekuan pikiran yang berlaku pada segala zaman,
  dengan peringatan agar umat Islam 14 abad sesudah Nabi bercermin —
  Islam tidak mempunyai kependetaan; 2:79 sebagai jual-beli agama
  (penafsiran sendiri disamakan dengan wahyu; Talmud sebagai kitab
  tambahan) yang berujung pada penjajahan lebih dari 300 tahun, dengan
  hadis tentang mengikuti jejak umat sebelum kamu. Ciri khasnya:
  perumpamaan dekat dan penarikan ke masa kini Indonesia.
- **Quraish Shihab — pilihan kata, struktur ayat, dan kesopanan
  redaksi.** Sejauh terbaca langsung pada sesi ini, kekhasannya tampak
  pada analisis kata dan struktur: *ummiyyun* dari *umm* (ibu);
  *amani* bermuara pada kebohongan; *bi-aidīhim* menandakan kesengajaan
  penuh; *thamanan qalīlan* = pangkat, kedudukan, pengaruh, materi;
  bentuk kata kerja lampau vs kini menandakan kecelakaan dua kali;
  *tamassā* = hanya disentuh sedikit; redaksi 2:80 yang tidak menuduh
  berbohong melainkan tidak mengetahui. Ia juga paling banyak mengutip
  rujukan klasik (al-Biqa'i, Ibn 'Abbas, al-Jumu'ah 62:5, Taha 20:7,
  al-Ma'idah 5:19, 2:146, 2:171) dan latar sejarah (588 SM, Titus
  40 M, Ulangan 31:9, hadis Bukhari tentang Khaibar). Arah
  keseluruhannya: penekanan pada makna batin, ketelitian bahasa, dan
  kehati-hatian menuduh.
- **Kemenag (tahlili) — sistematis, faktual, dan bernomor.** Ia paling
  menekankan data dan rumusan yang tegas: motif menenteramkan Aus dan
  Khazraj (2:76); celaan dan pukulan bagi para pemalsu (2:77); hafalan
  tanpa pemahaman, harta haram, dan anggapan bangsa paling utama
  (2:78); tiga kejahatan pendeta dan dua tipe pelaku pemalsuan (2:79);
  tujuh hari berdasarkan umur dunia 7000 tahun (2:80). **Kemenag
  (ringkas)** merumuskan ulang dengan nada yang lebih langsung dan
  menambahkan poin yang hanya ada di versi ringkas: peringatan kepada
  "siapa pun yang berperilaku seperti mereka" (2:77); "bodoh dan keras
  hati" dan "pemahaman yang penuh penghayatan" (2:78); "menukar yang
  murah dengan yang mahal, yaitu kebenaran" (2:79); "mereka tahu, tetapi
  mengatakan yang sebaliknya" (2:80).

### §5.8 — Perbedaan penekanan ketiga mufasir (diringkas koordinator dari pola per ayat)

- **2:76:** ketiga mufasir sepakat intinya ialah dua muka: mengaku beriman di hadapan orang mukmin, lalu saling menegur sesama mereka agar tidak membocorkan apa yang Allah bukakan — yakni keterangan dalam Taurat tentang kedatangan Nabi Muhammad — karena kebocoran itu akan menjadi hujah kaum muslimin melawan mereka di hadapan Allah. **Hamka** menekankan jiwa yang lemah dan ragu serta motif menjaga diri/melihat angin, dan merumuskan yang dibukakan itu sebagai rahasia kitab tentang Nabi Akhir Zaman dan janji mematuhi syariatnya; ia satu-satunya yang menegaskan bahwa rahasia itu menyangkut kedaulatan agama dan pusaka nenek-moyang. **Al-Mishbah** paling rinci: ia membaca teguran itu dalam dua arah yang mungkin (yang tetap Yahudi menegur yang berpura-pura masuk Islam, atau sebaliknya), menekankan bahwa si munafik "berbohong dua kali", dan mengutip al-Biqa'i serta 2:146 (Ahli Kitab mengenal Nabi seperti mengenal anak-anak mereka). **Kemenag (tahlili)** satu-satunya yang menyebut motif menenteramkan hati Aus dan Khazraj, bekas sekutu mereka, dan menyebut bahwa perbuatan membocorkan rahasia itu dianggap tercela oleh kaumnya sendiri. Tentang *li-yuḥājjūkum bihi ʿinda rabbikum*: Hamka memahaminya sebagai perdebatan dengan Muhammad dan pengikutnya di dunia yang berujung pada pengakuan di hadapan Tuhan; Al-Mishbah memahaminya ganda — mengalahkan hujah di dunia dan mempermalukan di hari Kemudian; Kemenag memahaminya sebagai alasan kuat kaum mukmin mengalahkan hujah mereka di hadapan Allah. Lihat §9 butir 1.
- **2:77:** ketiga mufasir sepakat ayat ini teguran langsung atas persekongkolan 2:76 — tidak ada rahasia bagi Allah. **Hamka** satu-satunya yang menarik ayat ini ke pembelaan kenabian: Nabi dan para sahabat tidak pernah membaca Taurat, sehingga pengetahuan tentang disebutnya Nabi dalam Taurat semata-mata dari wahyu — jawaban atas dakwaan Orientalis (ia menyebut Goldziher); ia juga menjadikan ayat ini jembatan ke 2:78 (para pengikut yang fanatik tetapi tidak mengerti). **Al-Mishbah** satu-satunya yang menguraikan definisi *rahasia* vs *nyata* dan memperluas dengan Taha 20:7 (Allah mengetahui yang lebih rahasia lagi — yang di bawah sadar dan yang belum dikerjakan). **Kemenag (tahlili)** paling singkat: ayat ini celaan dan pukulan, terutama bagi para pemalsu yang menyembunyikan sifat-sifat Nabi dan mengubah kitab; **Kemenag (ringkas)** satu-satunya yang memperluas sasaran peringatan kepada "siapa pun yang berperilaku seperti mereka". Ayat ini tidak diberi uraian panjang oleh satu pun dari ketiganya — semuanya sepakat pada inti yang sama dengan penekanan yang berbeda.
- **2:78:** ketiga mufasir sepakat golongan ini ialah orang awam yang tidak memahami Taurat dan hanya mengikuti pendeta/guru mereka, sehingga agamanya hanya sangkaan dan angan-angan. **Hamka** menekankan taqlid buta dan pembekuan pikiran — mereka tidak sanggup menyelidik dan memakai fikiran sendiri, hatinya sempit dan benci kepada orang lain — lalu menariknya ke masa kini: beginilah suasana beragama pada segala zaman apabila kebebasan berfikir dibendung oleh pemimpin agama sendiri, dan umat Islam 14 abad sesudah Nabi patut bercermin apakah penyakit yang sama telah menimpanya; ia satu-satunya yang menegaskan bahwa Islam tidak mempunyai kependetaan. **Al-Mishbah** paling analitis soal kata: *ummiyyun* dari *umm* (ibu) — keadaan pengetahuan seperti bayi baru lahir; *amani* mencakup empat makna (angan-angan, dongeng, kebohongan, bacaan tanpa pemahaman) yang bermuara pada kebohongan; ia mengutip al-Biqa'i (kelompok ini lebih buruk daripada kelompok yang tahu, karena yang tahu masih bisa malu dan memperbaiki diri), Ibn 'Abbas (*ummiyyun* = tidak tahu makna pesan kitab walau menghafalnya; *amani* = sekadar membacanya), dan al-Jumu'ah 62:5 (keledai memikul buku); ia juga satu-satunya yang menyebut contoh isi angan-angan itu — surga hanya untuk Yahudi, dan neraka hanya beberapa hari (jembatan ke 2:80). **Kemenag (tahlili)** satu-satunya yang mencatat bahwa mereka hanya dapat menghafal Taurat tanpa memahami maknanya, dan menambahkan watak lain: tertipu oleh diri sendiri, memakan harta haram (riba, tipu, suap), dan menganggap diri bangsa paling utama. **Kemenag (ringkas)** menambahkan rumusan "bodoh dan keras hati" serta "pemahaman yang penuh penghayatan" sebagai tolok ukur. Lihat §9 butir 2.
- **2:79:** ketiga mufasir sepakat inti kejahatannya tiga lapis — menulis/mengubah dengan tangan sendiri, mengklaimnya dari Allah, dan menjualnya demi keuntungan dunia yang sedikit — dan sepakat ancaman *wayl* diulang tiga kali: atas tulisan, atas perbuatan, dan atas hasilnya. **Hamka** menekankan bentuk kejahatannya: mereka menambah Taurat dengan penafsiran sendiri, membuat hukum *ushul* dan *furu'*, lalu menyamakannya dengan wahyu yang tidak boleh diganggu gugat; korbannya ialah orang ummi yang menerimanya sebagai kata suci yang tidak boleh dibantah; ia satu-satunya yang menyebut Talmud sebagai kitab tambahan di samping Taurat, dan satu-satunya yang menutup dengan koreksi diri umat Islam — hadis tentang mengikuti jejak umat sebelum kamu sejengkal demi sejengkal — serta penjajahan lebih dari 300 tahun sebagai akibat suasana jual-beli agama. **Al-Mishbah** paling rinci soal bahasa dan struktur: *wayl* = himpunan segala macam siksa atau lembah di neraka; *bi-aidīhim* menandakan kesengajaan penuh (tidak menugaskan orang lain); *thamanan qalīlan* = pangkat, kedudukan, pengaruh, materi; perbedaan bentuk kata kerja (lampau untuk yang ditulis, kini/datang untuk yang diperbuat) menandakan kecelakaan dua kali — saat menulis dan akibat dosa yang terus bertumpuk karena diikuti orang lain (dengan hadis tentang menanggung dosa orang yang mengikuti); ia satu-satunya yang memberi latar sejarah perubahan Taurat — pembumihangusan Bait al-Maqdis 588 SM, Taurat yang tidak dihafal masyarakat dan hanya dipelihara imam Bani Lewi, pembacaan tujuh tahunan (Ulangan 31:9), penghancuran oleh Titus tahun 40 M — dan mencatat pendapat bahwa Kitab Ulangan ditulis seorang Yahudi di Mesir pada masa raja Yusyia. **Kemenag (tahlili)** satu-satunya yang merumuskan tiga kejahatan pendeta secara bernomor (menyembunyikan sifat Nabi, berdusta kepada Allah, mengambil harta orang lain dengan cara tidak sah) dan dua tipe pelakunya (yang keluar dari agama dan sengaja merusak dengan berpakaian agama; yang menakwil dengan tipu muslihat demi harta dan kemegahan). **Kemenag (ringkas)** menambahkan rumusan "menukar yang murah itu dengan sesuatu yang mahal, yaitu kebenaran" dan memperluas sasaran ancaman kepada "orang-orang Yahudi dan yang selain mereka". Lihat §9 butir 3.
- **2:80:** **Al-Mishbah** dan **Kemenag** sepakat klaim ini contoh lain pemutarbalikan/angan-angan kosong (lanjutan 2:78–79) yang berakar pada anggapan diri istimewa — putra dan kekasih Allah (Kemenag). **Perbedaan pokok ada pada dua hal.** Pertama, jumlah hari: **Kemenag (tahlili)** hanya menyebut pendapat kebanyakan — tujuh hari (umur dunia 7000 tahun, sehari azab untuk tiap 1000 tahun); **Al-Mishbah** mencatat dua versi yang terdengar dari mereka — empat puluh hari selama menyembah sapi, atau tujuh hari sebanyak hari dalam seminggu — tanpa memutuskan satu. Kedua, soal berbohong vs tidak tahu: **Al-Mishbah** menekankan kesopanan redaksi ayat — Nabi diajarkan bertanya "ataukah kamu mengatakan terhadap Allah apa yang tidak kamu ketahui?" bukan "ataukah kamu berbohong", karena ketidakbenarannya bukan karena berbohong melainkan karena tidak mengetahui; **Kemenag (ringkas)** justru menegaskan sebaliknya — keduanya tidak pernah terjadi, dan "mereka tahu, tetapi mengatakan yang sebaliknya". **Al-Mishbah** satu-satunya yang menguraikan kata *tamassā* (hanya disentuh sedikit) dan yang mengutip hadis Bukhari dari Abu Hurairah tentang Khaibar — klaim bahwa kaum muslimin akan menggantikan tempat mereka di neraka — serta jawaban Nabi, "Terkutuklah kalian di dalamnya. Demi Allah kami sekali-kali tidak akan menggantikan kalian." **Hamka:** uraian langsung KOSONG/DRAF. Lihat §9 butir 4 dan §10.

### §5.9 — Topik sensitif: pluralitas pendapat berlabel sumber

**1. Apa yang dimaksud *mā fataḥa Allāh ʿalaykum* (2:76) — ilmu
Taurat tentang Nabi Muhammad, atau yang lebih umum?**
- *Hamka:* isi kitab yang sebenarnya yang telah dibukakan Tuhan sejak
  dahulu — bahwa akan ada Nabi Akhir Zaman, yang mereka telah berjanji
  akan mematuhi syariatnya jika dia datang.
- *Al-Mishbah:* apa yang telah diterangkan Allah kepada kamu
  menyangkut kebenaran yang kita ketahui bersama dan yang telah
  disampaikan para nabi dan rasul — secara khusus, bahwa dalam kitab
  Taurat disebutkan tentang kedatangan Nabi Muhammad.
- *Kemenag (tahlili):* apa yang diterangkan Allah tentang kedatangan
  Nabi Muhammad secara khusus di dalam Taurat.
- *Latar (bukan ketiga tafsir):* *Tafsir al-Muyassar* (binbaz.or.id)
  — apa yang Allah jelaskan kepada kalian di dalam Taurat terkait
  dengan perkara Muhammad, sehingga mereka mempunyai hujah atas kalian
  di sisi Rabb kalian di hari Kiamat. Ketiganya sepakat pada inti
  (keterangan Taurat tentang Nabi Muhammad); perbedaan hanya pada
  keluasan rumusan. Jangan diputuskan satu rumusan (D-06).

**2. Makna *ummiyyūn* dan *amāniyy* (2:78).**
- *Makna bahasa (Al-Mishbah):* *ummiyyun* dari *umm* (ibu) — keadaan
  pengetahuan seperti bayi baru lahir; dapat berarti tidak memiliki
  pengetahuan tentang kitab suci, atau buta huruf.
- *Hamka:* tidak kenal tulisan; tidak bisa menulis dan membaca,
  apalagi membaca Taurat; hanya taqlid kepada guru.
- *Kemenag (tahlili):* buta huruf, tidak dapat membaca dan menulis;
  hanya dapat menghafal Taurat tanpa memahami makna dan kandungannya.
- *Al-Mishbah (Ibn 'Abbas):* tidak mengetahui makna pesan-pesan kitab
  suci, walau boleh jadi mereka menghafalnya; *amani* = "sekadar
  membacanya".
- *Al-Mishbah (analisis kata):* *amani* jamak dari *umniyyah* —
  angan-angan, harapan kosong, dongeng, kebohongan, atau bacaan tanpa
  pemahaman/penghayatan; ketiganya (angan-angan, dongeng, bacaan yang
  tidak dihayati) dapat dipahami sebagai maksud ayat, dan semuanya
  bermuara pada kebohongan.
- *Latar:* Ibnu Katsir (quran.com, tafsir 2:78) — *ummiyyun* jamak dari
  *ummi*, orang yang tidak menulis (Abu al-'Aliyah, ar-Rabi', Qatadah,
  Ibrahim an-Nakha'i); *amani* menurut Ibn 'Abbas (via aḍ-Ḍaḥḥāk)
  berarti "hanya ucapan dusta yang mereka ucapkan dengan lidah";
  menurut Mujahid, *amani* berarti dusta dan kepalsuan, dan
  *yaẓunnūn* berarti "mereka berdusta"; menurut Qatadah, Abu
  al-'Aliyah, dan ar-Rabi', mereka mempunyai sangkaan-sangkaan buruk
  tentang Allah. Jangan diputuskan satu makna tunggal; prototipe wajib
  menampilkan pluralitas berlabel (D-07).

**3. Makna *wayl* dan apa yang ditulis (2:79).**
- *Al-Mishbah:* *wayl* = himpunan dari segala macam siksa, atau
  lembah di neraka yang disediakan bagi orang-orang itu.
- *Kemenag (tahlili):* celaka dan siksaan yang pedih; ancaman diulangi
  Allah terhadap perbuatan pendeta Yahudi itu.
- *Hamka:* mereka menambah Taurat dengan penafsiran sendiri, membuat
  hukum *ushul* dan *furu'*; orang Yahudi mempunyai lagi di samping
  Taurat kitab agama bernama Talmud.
- *Al-Mishbah:* yang ditulis ialah perubahan atas kitab Taurat —
  menambah dan menguranginya sesuai selera; sementara ulama memahami
  ayat ini sebagai isyarat perubahan Taurat sesudah pembumihangusan
  Bait al-Maqdis 588 SM dan penghancuran oleh Titus 40 M; Kitab
  Ulangan menurut sebagian pakar ditulis seorang Yahudi di Mesir pada
  masa raja Yusyia.
- *Latar:* Ibnu Katsir (quran.com) — *wayl* bermakna kehancuran dan
  kebinasaan, kata yang dikenal dalam bahasa Arab; az-Zuhri meriwayatkan
  dari Ibn 'Abbas bahwa kaum Yahudi mengubah Kitab Allah dan menulis
  kitab lain dengan tangan mereka. Jangan diputuskan satu identifikasi
  kitab yang ditulis (Taurat yang diubah vs kitab baru seperti Talmud)
  (D-08).

**4. Berapa hari *ayyāman maʿdūdah* (2:80) — tujuh atau empat puluh
hari; dan apakah mereka berbohong atau tidak tahu?**
- *Kemenag (tahlili):* kebanyakan orang Yahudi berpendapat tujuh hari
  — umur dunia 7000 tahun, sehari azab untuk tiap 1000 tahun.
- *Al-Mishbah:* dua versi yang terdengar dari mereka — empat puluh
  hari selama menyembah sapi, atau tujuh hari sebanyak hari-hari dalam
  seminggu — tanpa memutuskan satu.
- *Latar:* Ibnu Katsir (quran.com; tafsirweb.com) — dari Ibn 'Abbas
  (al-'Awfi): orang Yahudi berkata api hanya akan menyentuh mereka
  selama empat puluh hari; ada yang menambahkan itu masa penyembahan
  anak sapi; hadis Khaibar (Bukhari, Ahmad, an-Nasa'i) tentang klaim
  kaum muslimin akan menggantikan tempat mereka. *Tafsir al-Jalalayn*
  (islamicfinder.org) — empat puluh hari, yakni selama nenek moyang
  mereka menyembah patung lembu, kemudian siksaan berhenti. Tafsir
  al-Wajiz (tafsirweb.com, latar) — empat puluh hari seperti lamanya
  para pendahulu mereka menyembah anak sapi; pendapat lain tujuh hari
  (dunia 7000 tahun, tiap seribu tahun diazab sehari).
- *Soal berbohong vs tidak tahu:* **Al-Mishbah** — redaksi ayat tidak
  menuduh mereka berbohong; ketidakbenarannya karena mereka tidak
  mengetahui; pesan yang diajarkan lebih sopan dan tidak menyinggung
  perasaan. **Kemenag (ringkas)** — "mereka tahu, tetapi mengatakan
  yang sebaliknya". Jangan diputuskan satu (D-09).
- *Ayat paralel (label perbandingan, bukan tafsir ayat ini):*
  Ali Imran 3:24 — "Hal itu adalah karena mereka berkata, 'Neraka
  tidak akan menyentuh kami kecuali beberapa hari yang terhitung'
  (*ayyāman maʿdūdāt*, jamak mu'annats salim) dan mereka tertipu dalam
  agama mereka oleh apa yang mereka ada-adakan" — klaim yang sama
  dengan redaksi jamak yang berbeda (*maʿdūdah* di 2:80 vs
  *maʿdūdāt* di 3:24). Jangan jadikan 3:24 sebagai "tafsir" 2:80
  tanpa label perbandingan antar-surah (D-10).

**5. Dua muka: 2:76 vs 2:14 (label perbandingan).**
- 2:14 — "Dan apabila mereka berjumpa dengan orang-orang yang
  beriman, mereka berkata, 'Kami telah beriman.' Dan apabila mereka
  kembali kepada setan-setan (para pemimpin) mereka, mereka berkata,
  'Sesungguhnya kami bersama kamu, kami hanyalah orang-orang yang
  mengolok-olok.'" Pola pembuka identik (*wa-idhā laqū alladhīna
  āmanū qālū āmannā*), tetapi lawannya berbeda: 2:14 *syayāṭīn*
  (para pemimpin) dengan ejekan, 2:76 *baʿḍuhum ilā baʿḍ* (sesama
  mereka) dengan teguran agar merahasiakan isi kitab. 2:76 adalah
  tentang Bani Israil/Yahudi Madinah, 2:14 tentang orang-orang munafik
  secara umum — jangan samakan kedua kelompok itu (D-10).

**6. Pemutarbalikan Kitab: 2:79 vs 3:78 (label perbandingan).**
- Ali Imran 3:78 — "Sesungguhnya di antara mereka ada segolongan yang
  memutar-mutar lidahnya membaca Kitab supaya kamu menyangka yang
  dibacanya itu sebagian dari Kitab, padahal ia bukan dari Kitab, dan
  mereka berkata, 'Ia (datang) dari sisi Allah,' padahal ia bukan dari
  sisi Allah; dan mereka berkata dusta terhadap Allah, sedang mereka
  mengetahui." Klaim "dari sisi Allah" yang sama, tetapi caranya
  berbeda: 3:78 memutar lidah saat membaca, 2:79 menulis dengan tangan
  sendiri. Jangan samakan keduanya (D-10).

### §5.10 — Asbabun nuzul

- **2:80 — DRAF (sumber sekunder).** Dua riwayat beredar, keduanya
  hanya sampai melalui sumber sekunder pada sesi ini:
  (a) aṭ-Ṭabarānī dalam *al-Mu'jam al-Kabīr*, Ibnu Jarir, dan Ibnu Abi
  Hatim, dari jalur Ibnu Isḥāq, dari Muḥammad bin Abī Muḥammad, dari
  'Ikrimah atau Sa'īd bin Jubair, dari Ibnu 'Abbās: ketika Rasulullah
  tiba di Madinah, orang-orang Yahudi berkata bahwa usia dunia tujuh
  ribu tahun dan manusia disiksa satu hari (akhirat) untuk tiap seribu
  tahun (dunia), jadi siksanya hanya tujuh hari, setelah itu azab
  berhenti — maka Allah menurunkan ayat 80–81 tentang hal itu
  (dikutip binbaz.or.id dari *Tafsir al-Muyassar* Jilid 1; juga
  asbabunnuzul.com dan asbabunuzul.blogspot.com dengan rantai yang
  sama).
  (b) Ibnu Jarir dari jalur aḍ-Ḍaḥḥāk, dari Ibnu 'Abbās: orang-orang
  Yahudi berkata, "Kami tidak akan masuk neraka kecuali hanya memenuhi
  sumpah Allah — yaitu selama empat puluh hari, sesuai waktu ketika
  kami menyembah patung sapi; setelah itu siksaan pun berhenti" — maka
  turunlah ayat tersebut (dikutip asbabunnuzul.com; juga
  syukronbinmakmur.blogspot.com).
  Kedua riwayat DRAF sampai dicek ke kitab asbabun nuzul primer atau
  edisi cetak (D-11).
- **2:79 — DRAF (sumber sekunder, satu sumber).** An-Nasā'ī
  meriwayatkan dari Ibnu 'Abbās: ayat ini turun pada Ahli Kitab; Ibnu
  Abi Ḥātim meriwayatkan dari jalan 'Ikrimah, dari Ibnu 'Abbās: ayat
  ini turun pada ulama-ulama Yahudi — mereka menemukan sifat-sifat Nabi
  tercantum dalam Taurat (berkelopak mata hitam, berperawakan sedang,
  berambut ikal, berwajah tampan), lalu mereka menghapusnya karena
  hasad dan dengki, dan berkata, "Kami mendapatinya berbadan tinggi,
  berkelopak biru, dan berambut lurus" (dikutip binbaz.or.id dari
  *Tafsir al-Muyassar*; D-11). Hamka sendiri hanya menyatakan secara
  umum bahwa "sebab turunnya ialah Bani Israil di zaman Rasul", tanpa
  riwayat berantai — pernyataan umum itu dicatat apa adanya, bukan
  sebagai riwayat asbab yang tervalidasi (D-11).
- **2:76, 2:77, 2:78 — tidak ada asbabun nuzul.** Tidak satu pun dari
  ketiga tafsir yang dibaca menyebutkan sebab turun untuk ketiga ayat
  ini. Ayat-ayat ini adalah uraian watak dan celaan, bukan sebab turun
  — tidak disajikan sebagai sebab turun.

## §6 — Qiraat (seluruh lapisan selain Ḥafṣ berstatus DRAF, tanpa tabel varian)

**Prinsip (sesuai standar):** semua lapisan qiraat selain Ḥafṣ adalah DRAF.
Daftar ini hanya lokus wajib-periksa ke sumber primer — **bukan tabel varian**.
Tidak ada bacaan alternatif yang dicatat di sini dari ingatan atau agregator.
Sumber primer wajib-periksa: Ibn Mujāhid, *Kitāb al-Sabʿah*; al-Dānī,
*al-Taysīr*; al-Syāṭibī, *al-Syāṭibiyyah*; Ibn al-Jazarī, *al-Nasyr* dan
*al-Ṭayyibah*; mushaf Warsy dan Qālūn cetak. Lokus disusun per ayat mengikuti
urutan teks.

Seluruh lapisan qirā'āt selain Ḥafṣ berstatus DRAF. Daftar di bawah ini adalah
lokus yang wajib diperiksa ke sumber primer bila tim qiraat memintanya —
**bukan tabel varian** (D-10). Disusun dari kata-kata rentang ini yang
mengandung hamzah, madd, alif maqṣūrah, tanwīn, atau bentuk yang lazim
berbeda antar-riwayat; jangan jadikan daftar ini sebagai klaim bahwa
varian itu ada.

- 2:76 — *wa-idhā* (hamzah, madd); *laqū* (wāw jamak, alif fāriqah);
  *āmanū/āmannā* (hamzah, madd, tasydīd); *khalā* (alif maqṣūrah);
  *baʿḍuhum ilā baʿḍin* (tanwīn, hamzah); *a-tuḥaddithūnahum* (bentuk II,
  hamzah istifhām); *fataḥa* (hamzah); *li-yuḥājjūkum* (bentuk III, madd,
  tasydīd); *bihī* (hā' — ṣilah?); *ʿinda rabbikum*; *a-fa-lā taʿqilūn*.
- 2:77 — *a-wa-lā yaʿlamūn* (hamzah); *anna llāha yaʿlamu*;
  *mā yusirrūna wa-mā yuʿlinūn* (bentuk IV, hamzah).
- 2:78 — *ummiyyūn* (tasydīd, hamzah); *lā yaʿlamūn al-kitāb*;
  *illā amāniyya* (madd, alif maqṣūrah); *wa-in hum illā yaẓunnūn*.
- 2:79 — *fa-waylun* (wāw, hamzah); *yaktubūn al-kitāb* (hamzah);
  *bi-aydīhim* (hamzah, yā'); *thumma yaqūlūna*; *hādhā* (madd);
  *min ʿindi llāhi*; *li-yashtarū* (bentuk VIII, hamzah); *bihī thamanan
  qalīlan* (tanwīn); *mimmā katabat aydīhim*; *wa-waylun lahum mimmā
  yaksibūn*.
- 2:80 — *wa-qālū lan tamassanā* (madd, tasydīd); *an-nār* (madd);
  *illā ayyāman maʿdūdah* (tanwīn, madd); *qul a-ttakhadhtum* (bentuk VIII,
  hamzah); *ʿinda llāhi ʿahdan*; *fa-lan yukhlifa llāhu ʿahdahū* (hā' —
  ṣilah?); *am taqūlūna ʿalā llāhi mā lā taʿlamūn*.

## §7 — Daftar butir DRAF bernomor (validasi manusia sebelum publikasi)

**Cara baca:** setiap butir harus diubah menjadi DITELAAH lalu TERVALIDASI
oleh manusia (dengan sumber yang dicatat) sebelum tampil sebagai rujukan.
Selama berstatus DRAF, butir itu tidak boleh dikutip sebagai data final.
Penomoran mengikuti pemetaan dossier sebelumnya: D-01–D-13 standar
(sejajar dossier 2:1–5), D-14 pemenggalan waqf, D-15 i'rāb penentu makna,
D-16–D-20 topik tafsir khusus perikop ini, D-21–D-44 tambahan spesifik
bagian ini. Sumber tiap butir dicantumkan (T- = tim teks, M- = tim anotasi,
D- = tim tafsir, dengan nomor lokalnya). Butir yang **tertutup/diputuskan
pada giliran ini** ditandai demikian dan tidak perlu dibuka kembali kecuali
ada bukti baru.

### D-01 — Encoding Arab: tatweel 0× pada rentang ini; deret antar-rentang dikoreksi (T-17)
Hitungan programatis dari berkas Tanzil asli: tatweel **0×** (0/0/0/0/0) —
deret antar-rentang yang benar untuk 2:26–30 s.d. 2:76–80 adalah
**0/4/1/1/1/0/0/5/0/1/0** (11 rentang); tim teks menulis "0/4/1/1/1/0/0/5/0"
dan menghilangkan entri 2:71–75 (1 tatweel) — lihat D-40. Dagger alif 4,
alif waslah 10, maddah U+0653 6, mīm kecil iqlab U+06E2 ×0, nol kecil 6,
ṣilah yā' kecil U+06E6 ×2 (*bihī* 2:76, 2:79), ṣilah waw kecil U+06E5 ×1
(*ʿahdahū* 2:80), alif maqṣūrah 3, hamzah atas/bawah ×0, yā' kecil U+06E7 ×0,
rub' ×0, waqf U+06D6 ×2 + U+06DA ×2 + U+06D7 ×0. Lokus rawan: *al-kitāb*
(2:78–79, tanpa tatweel di Tanzil — Quran.com menambahkannya, D-26);
*hādhā* (2:79, tanpa tatweel di Tanzil); *bihī* (ṣilah, 2:76/2:79);
*ʿahdahū* (ṣilah + maddah pada token yang sama, 2:80). **Yang harus
dilakukan:** bandingkan hitungan ini dengan Mushaf Madinah cetak; tetapkan
satu teks sumber; larang normalisasi diam-diam; catat deret yang benar
0/4/1/1/1/0/0/5/0/1/0 sebagai bukti ketidakmerataan, bukan sebagai pola.

### D-02 — Rasm 'Utsmānī vs imla'i: pilihan standar tampilan belum diputuskan (T-02)
Seperti pada 2:1–5 s.d. 2:71–75, pilihan ini belum diputuskan di lab — dan
keputusan 2:1–5 harus dipakai konsisten di sini. Pada 2:76–80 perbedaannya
nyata: Bimas menulis *al-kitāb* tanpa dagger alif pada 2:78–79 vs Tanzil
ٱلْكِتَٰبَ; Bimas *bihī* tanpa ṣilah yā' kecil; Bimas *ʿahdahū* 2:80 tanpa
ṣilah waw kecil; sebaliknya Bimas *li-yuḥājjūkum* 2:76 memakai maddah kecil
U+06E4 yang tidak ada di Tanzil. Bila prototipe menampilkan rasm 'Utsmānī di
kartu ayat tetapi imla'i di keping kata / panel detail (atau sebaliknya),
pengguna akan mengira ada dua kata yang berbeda. **Yang harus dilakukan:**
putuskan satu standar (atau dua lapisan berlabel) yang sama dengan 2:1–5;
daftar semua kata 2:76–80 yang ejaannya berbeda antara kedua rasm dari
berkas Tanzil dan laman Bimas, bukan dari ingatan.

### D-03 — Tanda waqf antar mushaf berbeda codepoint-nya; mana yang ditampilkan belum diputuskan (T-08)
Inventarisasi sudah dilakukan pada giliran ini (lihat D-27): posisi waqf Tanzil
dan Bimas **sepakat hanya pada 2:77 dan 2:78 (tanpa waqf), BERBEDA pada 2:76,
2:79, dan 2:80** — Bimas menambah waqf pada 2:76 (sesudah *āmannā*) dan
menormalkan semua waqf menjadi ۗ, serta menghilangkan waqf Tanzil pada 2:80
(sesudah *ʿahdahū*). Codepoint-nya juga berbeda: Tanzil memakai ۖ (U+06D6) ×2
dan ۚ (U+06DA) ×2 — **Tanzil tidak memakai ۗ (U+06D7) sama sekali pada
rentang ini**, pertama kalinya; Bimas memakai ۗ (U+06D7) ×3 dan ۚ (U+06DA) ×1.
Tanda waqf bukan hiasan — ia memengaruhi pemenggalan teguran 2:76, ancaman
2:79, dan sanggahan 2:80; lihat D-14. 'Ain kecil U+08D6 bukan tanda waqf —
lihat D-35. **Yang harus dilakukan:** putuskan lapisan tampilan; bila
keterangan waqf dicantumkan, rujuk kitab waqf; nyatakan status tiap tanda
yang hanya ada di satu mushaf; pisahkan penanda rub' dan penanda 'ain kecil
dari tanda waqf dalam tampilan.

### D-04 — Konsistensi transliterasi: satu sistem Kemenag SKB 1987, jangan campur — transliterasi Bimas sudah diambil, tetap DRAF sampai cetakan (T-03, M-11)
Sistem Kemenag (SKB No. 158/1987 dan No. 0543b/U/1987) memakai Ṡ, Ż, Ṣ, Ḍ,
Ṭ, Ẓ, sy, kh, ', ', ā/ī/ū. Transliterasi Bimas 2:76–80 sudah diambil langsung
dari laman Bimas menurut berkas teks (lihat "Teks acuan") — tetapi tetap DRAF
sampai dicocokkan ke PDF LPMQ 2019. Titik rawan yang sudah terlihat: "falay
yukhlifallāhu" (2:80) dan "ma‘dūdah (tan)" (2:80); "Fawailul" (2:79).
Berkas anotasi memakai gaya QAC (*laqū*, *atuḥaddithūnahum*,
*liyuḥājjūkum*, *yuʿ'linūna*) — jangan dicampur dengan SKB 1987 Bimas.
**Yang harus dilakukan:** audit tiap kata 2:76–80 terhadap tabel SKB 1987
dan cetakan LPMQ 2019; tetapkan bentuk baku; putuskan perangkaian antar-kata
yang tidak konsisten; jangan campur dengan sistem QAC/Quran.com.

### D-05 — Edisi terjemahan: Kemenag 2019 vs pra-2019 vs redaksi ketiga (Quran.com resource 33) — ketiganya terbukti beredar untuk rentang ini (T-01, T-11, T-12)
Bacaan langsung Bimas (2019) berbeda dari Quran.com API resource 33 pada
**kelima ayat** (perbandingan lengkap di §3.7 berkas teks). Pola sistematis
resource 33 (pembuka "Dan", "Tetapi" vs "Akan tetapi" 2:76, "tampakkan" vs
"nyatakan" 2:77, "mengatakan" vs "berkata" 2:80) berlaku sebagai alat uji.
Label "Edisi Penyempurnaan 2019" tidak tampak eksplisit pada laman Bimas yang
dibaca (0 kemunculan "2019", "Penyempurnaan", "LPMQ") — atribusi 2019 tetap
DRAF. Untuk bahasa Inggris, Saheeh International (resource 20) diambil
lengkap; ejaan nama ("Saheeh" vs "Sahih") dan tahun edisi belum terverifikasi;
kurung siku Saheeh pada 2:78 ("[indulgement in]") dan 2:80 ("[a few]") hanya
ada di Quran.com — periksa ke cetakan Saheeh apakah itu bagian dari terjemahan
atau tambahan Quran.com. **Yang harus dilakukan:** verifikasi tiap ayat
terhadap cetakan/PDF resmi Kemenag 2019; verifikasi Saheeh International
langsung ke quran.com/cetakan; tetapkan ejaan dan edisi Saheeh International;
jangan salin terjemahan dari agregator; **jangan sebut Quran.com resource 33
sebagai "2019"**; verifikasi nomor dan bunyi catatan kaki Kemenag 2019 ke
cetakan 2019 (tidak ada catatan kaki pada 2:76–80 — lihat D-31).

### D-06 — Konvensi pencatatan akar: 32 akar, 30 TERVALIDASI, 2 DRAF; w-y-l tetap DRAF karena QAC tidak menetapkan akar (M-01 s.d. M-06, M-12)
Hitungan token final: 90 token = 56 berkonten berakar + 34 fungsi tanpa akar +
0 nama diri. Daftar akar (§F berkas anotasi): **32 akar berbeda, 32 lema;
30 TERVALIDASI, 2 DRAF** — a-l-h (warisan, 6 lokus) dan w-y-l (baru, 3 lokus).
**Perubahan pada giliran ini (TERTUTUP):** ʿ-l-n (2:77:9) dan sh-r-y
(2:79:12) naik menjadi TERVALIDASI sesudah pemuatan ulang halaman morfologi
QAC (D-32). **w-y-l tetap DRAF** — bukan karena halaman gagal dimuat,
melainkan karena ketiga halaman morfologinya (2:79:1, 16, 21) **terbuka dan
semuanya tidak menyatakan akar** (tidak ada kalimat "triliteral root", tidak
ada tautan kamus): QAC memang tidak menetapkan akar untuk *wayl*. Jangan
klaim akar w-y-l sebagai TERVALIDASI sebelum ada bukti QAC atau keputusan
validasi manusia yang menetapkan w-y-l dari kamus lain dengan label sumber.
**a-l-h tetap DRAF warisan** — keenam lokus kini terverifikasi QAC menyatakan
akar ʾ-l-h (2:79:11 oleh giliran ini), tetapi asal-usul lafaz al-jalālah
diperselisihkan, sehingga status DRAF wajib. Perhatian: *ʿindi* (2:79:10)
dilabel QAC **N** (nomina, majrūr sesudah *min*), bukan LOC — berbeda dengan
*ʿinda* 2:76:20 dan 2:80:10 (LOC); akar ʿ-n-d untuk lokus itu terverifikasi
langsung sesi ini. Bila validasi manusia memutuskan *ʿindi* di sini bukan
ẓarf melainkan nomina penuh, iʿrab pada §3.4 berkas anotasi perlu diperbaiki
— hitungan tidak berubah. **Yang harus dilakukan:** tetapkan konvensi akar
(sama dengan 2:1–5, ditambah putusan D-39 untuk ẓarf berakar); catat *Allāh*
sebagai DRAF warisan; putuskan status w-y-l (tetap DRAF, atau tetapkan dari
kamus lain dengan label sumber — jangan dari QAC, karena QAC tidak
menetapkannya).

### D-07 — Nomor jilid / juz / halaman tafsir belum terverifikasi (tafsir D-01, D-03, D-04)
Seperti pada 2:1–5 s.d. 2:71–75, ringkasan perbandingan tafsir (Hamka
*Al-Azhar*, Quraish Shihab *Al-Mishbah*, Kemenag *Al-Qur'an dan Tafsirnya*)
boleh disusun sebagai parafrase, tetapi nomor jilid/halaman persis untuk
2:76–80 belum terverifikasi ke kitab fisik/edisi cetak yang dirujuk. Hamka
dibaca dari reproduksi daring Tanwir.id (tanpa nomor jilid/halaman cetak);
Al-Mishbah dibaca dari pemindaian PDF Jilid 1 (hlm. 237–245 menurut penomoran
pada pemindaian, DRAF sampai dicek ke cetakan Lentera Hati; OCR mengandung
huruf garbled); Kemenag tahlili dibaca dari aplikita.com (berlabel sumber
Kemenag) dan disilang-cek dengan tafsiralquran.id untuk 2:80 — belum
diverifikasi langsung ke quran.kemenag.go.id. Selain itu Kemenag beredar dalam
dua bentuk — tahlili (uraian panjang, acuan utama) dan ringkas/wajiz (uraian
pendek) — dan bila suatu poin hanya ada di versi ringkas, hal itu harus
dinyatakan. **Yang harus dilakukan:** untuk tiap ringkasan ayat 76–80, catat
edisi cetak, jilid/juz, dan halaman persis setelah memeriksa kitab fisik;
bila belum diperiksa, tampilkan label DRAF pada ringkasan itu; nyatakan
tahlili vs ringkas untuk tiap poin Kemenag; jangan isi kekosongan Hamka atau
Quraish Shihab dari tafsir lain bila kosong.

### D-08 — Klaim urutan turun dan asbabun nuzul QS 2:76–80 hanya dari sumber sekunder (tafsir D-11)
Klaim urutan turun yang sama seperti pada 2:1–5 s.d. 2:71–75 berlaku di sini:
angka "revelation order 87" untuk Al-Baqarah muncul di banyak daftar sekunder
yang saling bersesuaian — semuanya sekunder, dan angka itu berlaku per surah,
bukan per ayat; klaim "surah pertama yang diturunkan di Madinah" juga beredar
tanpa rujukan spesifik. Untuk asbabun nuzul, **hanya 2:80 (dan 2:79 menurut
satu sumber sekunder) yang memiliki riwayat beredar, dan hanya melalui sumber
sekunder** — lihat D-41. Yang wajib dibedakan: 2:76–80 mengisahkan perilaku
ganda, kaum umi, penulis kitab palsu, dan klaim neraka beberapa hari — itu
**qiṣaṣ (kisah), celaan, dan ketentuan umum**, bukan sebab turunnya ayat;
menyajikan kisah-kisah itu sebagai "asbabun nuzul 2:76–80" adalah kesalahan
kategori. **Yang harus dilakukan:** tampilkan klaim urutan turun / asbab
hanya dengan rujukan 'ulūm al-Qur'ān spesifik (mis. *al-Itqān*,
*al-Burhān*, *Asbāb al-Nuzūl* al-Wāḥidī dan *Lubāb al-Nuqūl* al-Suyūṭī,
dengan pemeriksaan sanad dan status riwayat); bila hanya ada sumber sekunder,
labeli DRAF atau jangan tampilkan. Jangan tempelkan asbab ayat lain ke 2:76–80.

### D-09 — Topik tafsir khusus perikop ini: *mā fataḥa* (2:76), *ummiyyūn/amāniyy* (2:78), *wayl* (2:79), *ayyāman maʿdūdah* (2:80) — jangan diputuskan oleh draf AI (tafsir D-06 s.d. D-09)
Empat simpul pada perikop ini rawan disajikan secara keliru bila hanya
diterjemahkan harfiah atau bila satu pendapat disajikan sebagai "makna ayat".
(1) *Mā fataḥa Allāh ʿalaykum* (2:76) — apa yang Allah bukakan/terangkan:
keterangan Taurat tentang Nabi Muhammad (ketiga mufasir sepakat intinya,
berbeda keluasan rumusan); lihat D-16. (2) *Ummiyyūn* dan *amāniyy* (2:78) —
buta huruf vs tidak tahu makna kitab walau menghafal; angan-angan vs dongeng
vs kebohongan vs sekadar bacaan; lihat D-17. (3) *Wayl* dan kitab yang
ditulis (2:79) — himpunan siksa vs lembah neraka; Taurat yang diubah vs kitab
baru seperti Talmud vs perubahan pasca-588 SM/40 M; lihat D-18. (4)
*Ayyāman maʿdūdah* (2:80) — tujuh hari vs empat puluh hari; berbohong vs
tidak tahu; lihat D-19. **Yang harus dilakukan:** sajikan keempat simpul
itu sebagai pendapat-pendapat berlabel nama tafsirnya; pisahkan terjemahan
harfiah dari pembahasan tafsir; jangan tulis satu identifikasi sebagai "arti
kata"; jangan jadikan 2:80 dalil tunggal tentang lamanya azab tanpa rujukan
dan label sebagai topik lanjutan.

### D-10 — Qirā'āt selain Ḥafṣ belum diperiksa (seluruh lapisan DRAF) (T-18)
Sama seperti pada 2:1–5 s.d. 2:71–75: seluruh lapisan qirā'āt selain Ḥafṣ
berstatus DRAF sampai ditelaah ke sumber qirā'āt primer. Pencarian giliran ini
tidak menghasilkan daftar varian yang dapat diverifikasi ke sumber primer — yang
ditemukan hanya teks Ḥafṣ (Tanzil, Quran.com API, Bimas) dan terjemahan. Karena
itu lab **tidak** menyajikan tabel varian untuk 2:76–80 pada tahap ini (lihat
bagian (3)). **Yang harus dilakukan:** periksa lokus-lokus bagian (3) ke
sumber primer (*Kitāb al-Sab'ah*, *al-Taysīr*, *al-Syāṭibiyyah*,
*al-Nasyr*, *al-Ṭayyibah*, mushaf Warsy/Qālūn); jangan buat tabel varian dari
ingatan atau agregator.

### D-11 — Metadata, penomoran, dan konsistensi lintas-bahasa (T-04 s.d. T-06, M-09, M-10)
Halaman mushaf (2:76 hlm. 11; 2:77–80 hlm. 12), rukuk 10 = 2:72–82, dan rub'
1 hizb 2 dibuka di 2:75 **sudah terkonfirmasi** lewat Quran.com API v4 dan
AlQuranCloud pada giliran ini (lihat §J) — status tetap DRAF sampai cek cetak.
Halaman word-by-word QAC memuat ayat tidak beraturan: `wordbyword.jsp?chapter=2
&verse=76` memuat 2:76–2:78 (tiga ayat); `…?verse=79` memuat 2:79 saja;
`…?verse=80` memuat 2:80–2:81 — perilaku penyajian QAC, bukan kesalahan
hitungan (M-09). Klaim "kemunculan pertama" (§6 berkas anotasi) DRAF bila
dipakai di prototipe: disusun dari ketiadaan akar pada dossier/anotasi 2:1–70
ditambah pemeriksaan teks 2:71–75; konkordansi QAC tidak dibuka per akar sesi
ini karena pembatasan laju layanan browser (M-10). Klaim "ayat terpendek"
**dikoreksi** (D-38); kumulatif token **diputuskan 1.276** (D-40).
**Yang harus dilakukan:** cek halaman mushaf ke Mushaf Madinah cetak;
verifikasi klaim "kemunculan pertama" ke konkordansi QAC per akar sebelum
dipakai di prototipe.

### D-12 — Glosarium perikop ini: *ummī*, *amāniyy*, *wayl*, *fataḥa* (T-14, T-15, T-16)
*Ummiyyūn* (2:78) hanya muncul di 2:78 dalam seluruh Al-Qur'an (bentuk
*al-ummiyyīn* di 3:20, 3:75, 62:2 — terkonfirmasi dari berkas Tanzil);
*amāniyya* sebagai kata ini hanya di 2:78 (akar m-n-y juga di 2:111
*dalam bentuk amāniyyuhum*, 4:123, 57:14 — presisi: 2:111 bukan bentuk
*amāniyya* yang sama). 2019 "Celakalah" vs lama "Maka kecelakaan yAng
besarlah" — jangan tukar (standar §4); "yAng" dikutip persis dari AlQuranCloud
(kemungkinan salah ketik sumber, bukan salah salin). "Umi (buta huruf)"
(2019) vs "buta huruf" (lama dan res 33) untuk *ummiyyūn* (2:78).
*Fataḥa Allāhu ʿalaykum* (2:76): 2019 "apa yang telah diterangkan Allah
kepadamu", Saheeh "what Allah has revealed to you" — pemetaan makna
*fataḥa* (membukakan/menerangkan/mewahyukan) diserahkan ke tim tafsir
dengan label tafsir, bukan sebagai terjemahan harfiah (lihat D-16).
**Yang harus dilakukan:** tetapkan glosarium perikop ini mengikuti Kemenag
2019 dan KBBI; jangan tukar "Celakalah" dengan "kecelakaan besar"; jangan
jadikan sisipan kurung "(buta huruf)" / "(Taurat)" sebagai terjemahan harfiah.

### D-13 — Paralelisme lintas-surah: sudah diperiksa kata-per-kata, penulisan tafsirnya tetap DRAF (T-13)
Pembuka/ekor identik sudah diverifikasi programatis dari berkas Tanzil pada
giliran ini (D-24): 2:76 vs 2:14; 2:77 vs 16:23/11:5/36:76; 2:80 vs 3:24;
2:79 vs 2:41/2:174. Perbedaan (*maʿdūdah* vs *maʿdūdāt*, subjek *Allāh
yaʿlamu* vs *innā naʿlamu*, *khalaw ilā shayāṭīnihim* vs *khalā baʿḍuhum
ilā baʿḍin*) wajib ditulis tim tafsir; jangan samakan ayat-ayat paralel itu.
Ayat 27:74 dan 28:69 memakai pasangan berbeda (*mā tukinnu ṣudūruhum wa-mā
yuʿlinūn*) — bukan *yusirrūn* — jangan samakan. **Yang harus dilakukan:**
tafsir wajib merujuk paralelisme ini dengan label perbandingan antar-surah,
bukan sebagai "tafsir" ayat ini.

### D-14 — Pemenggalan waqf: posisi Tanzil vs Bimas berbeda pada 3 dari 5 ayat (T-08)
Posisi waqf Tanzil (programatis, terverifikasi): 2:76 ۚ ×1 (sesudah
*rabbikum*); 2:79 ۖ ×1 (sesudah *qalīlan*); 2:80 ۚ ×1 (sesudah *maʿdūdah*)
+ ۖ ×1 (sesudah *ʿahdahū*); 2:77 dan 2:78 tanpa waqf. Posisi waqf Bimas
(menurut berkas teks — belum dibaca ulang sesi ini, D-44): 2:76 menambah ۚ
sesudah *āmannā* dan menormalkan ۚ menjadi ۗ sesudah *rabbikum*; 2:79
menormalkan ۖ menjadi ۗ (menempel pada *fa-waylun* berikutnya tanpa spasi);
2:80 menormalkan ۚ menjadi ۗ sesudah *maʿdūdah* dan menghilangkan ۖ sesudah
*ʿahdahū*. Pemenggalan ini memengaruhi pembacaan teguran 2:76, ancaman 2:79,
dan sanggahan 2:80. **Yang harus dilakukan:** rujuk kitab waqf untuk
keterangan tiap tanda; putuskan lapisan tampilan (D-03); jangan jadikan salah
satu mushaf otoritatif tanpa saksi cetak.

### D-15 — I'rāb penentu makna (M-08 dan §5 berkas anotasi)
(1) Label QAC untuk *wa* pada *wa-idhā* berbeda antar-ayat (2:76:1 REM vs
2:76:7 CONJ) — disengaja atau inkonsistensi anotasi QAC? (2) Istithnā'
munqaṭiʿ (2:78:6): *illā amāniyya* — yang dikecualikan bukan bagian dari
yang dikecualikan darinya; *illā* di sini penegas ketidaktahuan, bukan
pengecualian sejati. (3) Syarat tanya-jawab (2:80:9–14):
*a-ttakhadhtum ʿinda llāhi ʿahdan fa-lan yukhlifa llāhu ʿahdahū* — protasis
pertanyaan dengan fiʿl māḍī, apodosis dibuka fā' dengan muḍāriʿ manṣūb;
struktur ini membuat janji Allah bersyarat pada adanya perjanjian.
(4) Fāʿil jamak dengan fiʿl mu'annath (2:79:19–20): *katabat aydīhim* —
kaidah baku jamak tak-berakal, bukan penyimpangan. (5) *Tamassanā n-nār*
(2:80:3–4): subjeknya api, objeknya mereka — kebalikan dari dugaan pertama.
**Yang harus dilakukan:** periksa kelima simpul ini ke kitab i'rāb
(*I'rāb al-Qur'ān* dan sejenisnya) sebelum tampil sebagai rujukan;
dependency graph QAC belum dibuka.

### D-16 — *Mā fataḥa Allāh ʿalaykum* (2:76): ilmu Taurat tentang Nabi Muhammad, atau yang lebih umum? (tafsir D-06)
- *Hamka:* isi kitab yang sebenarnya yang telah dibukakan Tuhan sejak
  dahulu — bahwa akan ada Nabi Akhir Zaman, yang mereka telah berjanji
  akan mematuhi syariatnya jika dia datang.
- *Al-Mishbah:* apa yang telah diterangkan Allah kepada kamu menyangkut
  kebenaran yang kita ketahui bersama dan yang telah disampaikan para nabi
  dan rasul — secara khusus, bahwa dalam kitab Taurat disebutkan tentang
  kedatangan Nabi Muhammad.
- *Kemenag (tahlili):* apa yang diterangkan Allah tentang kedatangan
  Nabi Muhammad secara khusus di dalam Taurat.
- *Latar (bukan ketiga tafsir):* *Tafsir al-Muyassar* (binbaz.or.id)
  — apa yang Allah jelaskan kepada kalian di dalam Taurat terkait
  dengan perkara Muhammad, sehingga mereka mempunyai hujah atas kalian
  di sisi Rabb kalian di hari Kiamat. Ketiganya sepakat pada inti
  (keterangan Taurat tentang Nabi Muhammad); perbedaan hanya pada
  keluasan rumusan. Jangan diputuskan satu rumusan.

### D-17 — Makna *ummiyyūn* dan *amāniyy* (2:78) (tafsir D-07)
- *Makna bahasa (Al-Mishbah):* *ummiyyun* dari *umm* (ibu) — keadaan
  pengetahuan seperti bayi baru lahir; dapat berarti tidak memiliki
  pengetahuan tentang kitab suci, atau buta huruf.
- *Hamka:* tidak kenal tulisan; tidak bisa menulis dan membaca,
  apalagi membaca Taurat; hanya taqlid kepada guru.
- *Kemenag (tahlili):* buta huruf, tidak dapat membaca dan menulis;
  hanya dapat menghafal Taurat tanpa memahami makna dan kandungannya.
- *Al-Mishbah (Ibn 'Abbas):* tidak mengetahui makna pesan-pesan kitab
  suci, walau boleh jadi mereka menghafalnya; *amani* = "sekadar
  membacanya".
- *Al-Mishbah (analisis kata):* *amani* jamak dari *umniyyah* —
  angan-angan, harapan kosong, dongeng, kebohongan, atau bacaan tanpa
  pemahaman/penghayatan; ketiganya (angan-angan, dongeng, bacaan yang
  tidak dihayati) dapat dipahami sebagai maksud ayat, dan semuanya
  bermuara pada kebohongan.
- *Latar:* Ibnu Katsir (quran.com, tafsir 2:78) — *ummiyyun* jamak dari
  *ummi*, orang yang tidak menulis (Abu al-'Aliyah, ar-Rabi', Qatadah,
  Ibrahim an-Nakha'i); *amani* menurut Ibn 'Abbas (via aḍ-Ḍaḥḥāk)
  berarti "hanya ucapan dusta yang mereka ucapkan dengan lidah";
  menurut Mujahid, *amani* berarti dusta dan kepalsuan, dan
  *yaẓunnūn* berarti "mereka berdusta"; menurut Qatadah, Abu
  al-'Aliyah, dan ar-Rabi', mereka mempunyai sangkaan-sangkaan buruk
  tentang Allah. Jangan diputuskan satu makna tunggal; prototipe wajib
  menampilkan pluralitas berlabel.

### D-18 — Makna *wayl* dan apa yang ditulis (2:79) (tafsir D-08)
- *Al-Mishbah:* *wayl* = himpunan dari segala macam siksa, atau
  lembah di neraka yang disediakan bagi orang-orang itu.
- *Kemenag (tahlili):* celaka dan siksaan yang pedih; ancaman diulangi
  Allah terhadap perbuatan pendeta Yahudi itu.
- *Hamka:* mereka menambah Taurat dengan penafsiran sendiri, membuat
  hukum *ushul* dan *furu'*; orang Yahudi mempunyai lagi di samping
  Taurat kitab agama bernama Talmud.
- *Al-Mishbah:* yang ditulis ialah perubahan atas kitab Taurat —
  menambah dan menguranginya sesuai selera; sementara ulama memahami
  ayat ini sebagai isyarat perubahan Taurat sesudah pembumihangusan
  Bait al-Maqdis 588 SM dan penghancuran oleh Titus 40 M; Kitab
  Ulangan menurut sebagian pakar ditulis seorang Yahudi di Mesir pada
  masa raja Yusyia.
- *Latar:* Ibnu Katsir (quran.com) — *wayl* bermakna kehancuran dan
  kebinasaan, kata yang dikenal dalam bahasa Arab; az-Zuhri meriwayatkan
  dari Ibn 'Abbas bahwa kaum Yahudi mengubah Kitab Allah dan menulis
  kitab lain dengan tangan mereka. Jangan diputuskan satu identifikasi
  kitab yang ditulis (Taurat yang diubah vs kitab baru seperti Talmud).
  Catatan validasi: QAC tidak menetapkan akar untuk *wayl* (D-06) —
  ketidakpastian leksikal ini sejajar dengan pluralitas tafsir di atas,
  jangan ditutup dengan satu keputusan AI.

### D-19 — *Ayyāman maʿdūdah* (2:80): tujuh atau empat puluh hari; dan apakah mereka berbohong atau tidak tahu? (tafsir D-09)
- *Kemenag (tahlili):* kebanyakan orang Yahudi berpendapat tujuh hari
  — umur dunia 7000 tahun, sehari azab untuk tiap 1000 tahun.
- *Al-Mishbah:* dua versi yang terdengar dari mereka — empat puluh
  hari selama menyembah sapi, atau tujuh hari sebanyak hari-hari dalam
  seminggu — tanpa memutuskan satu.
- *Latar:* Ibnu Katsir (quran.com; tafsirweb.com) — dari Ibn 'Abbas
  (al-'Awfi): orang Yahudi berkata api hanya akan menyentuh mereka
  selama empat puluh hari; ada yang menambahkan itu masa penyembahan
  anak sapi; hadis Khaibar (Bukhari, Ahmad, an-Nasa'i) tentang klaim
  kaum muslimin akan menggantikan tempat mereka. *Tafsir al-Jalalayn*
  (islamicfinder.org) — empat puluh hari, yakni selama nenek moyang
  mereka menyembah patung lembu, kemudian siksaan berhenti. Tafsir
  al-Wajiz (tafsirweb.com, latar) — empat puluh hari seperti lamanya
  para pendahulu mereka menyembah anak sapi; pendapat lain tujuh hari
  (dunia 7000 tahun, tiap seribu tahun diazab sehari).
- *Soal berbohong vs tidak tahu:* **Al-Mishbah** — redaksi ayat tidak
  menuduh mereka berbohong; ketidakbenarannya karena mereka tidak
  mengetahui; pesan yang diajarkan lebih sopan dan tidak menyinggung
  perasaan. **Kemenag (ringkas)** — "mereka tahu, tetapi mengatakan
  yang sebaliknya". Jangan diputuskan satu.
- *Ayat paralel (label perbandingan, bukan tafsir ayat ini):*
  Ali Imran 3:24 — klaim yang sama dengan redaksi jamak yang berbeda
  (*ayyāman maʿdūdāt* vs *ayyāman maʿdūdah*). Jangan jadikan 3:24 sebagai
  "tafsir" 2:80 tanpa label perbandingan antar-surah (D-24).

### D-20 — Hamka, uraian atas 2:80 KOSONG/DRAF (tafsir D-02) — BARU
Artikel reproduksi daring (Tanwir.id) untuk ayat 80 tidak ditemukan melalui
penelusuran pada sesi tim tafsir; pemindaian *Tafsir Al-Azhar* Jilid 1
(academia.edu) memang terbuka dan penelusuran di dalamnya menemukan satu
padanan frasa ("Kalau hanya beberapa hari saja di …", sekitar baris 20586
dari 63942), tetapi pembacaan konteksnya gagal karena batas permintaan (429)
dan tidak diulang. Uraian Hamka atas 2:80 **tidak diisi dari Al-Mishbah atau
Kemenag**. Perbandingan pada ayat ini timpang dan harus dinyatakan demikian
di prototipe: kolom Hamka untuk 2:80 menampilkan label KOSONG/DRAF dengan
penjelasan, bukan ringkasan yang disusun dari tafsir lain. Jejak lokasi untuk
pencarian berikutnya: pemindaian *Tafsir Al-Azhar* Jilid 1 (academia.edu,
"Tafsir Al-Azhar 01"), padanan frasa sekitar baris 20586 dari 63942 (OCR).
**Yang harus dilakukan:** baca ulang pemindaian itu (atau edisi cetak) sampai
konteks 2:80 terbaca; jangan isi dari tafsir lain.

### D-21 — Al-Mishbah, teks langsung lengkap kelima ayat; nomor halaman dan kualitas OCR (tafsir D-03)
Teks langsung dibaca dari pemindaian PDF Jilid 1 (storage.googleapis.com/
kitab-laduni-id); nomor halaman (hlm. 237–245) adalah penomoran pada
pemindaian, DRAF sampai dicek ke cetakan Lentera Hati Jilid 1. OCR pemindaian
mengandung huruf yang garbled; ringkasan hanya memakai bagian yang terbaca
jelas. Silang-cek rezaervani.com hanya untuk ayat 76–77 (halaman 251).
**Ini pertama kalinya pada rentang Juz 1 sejauh ini Al-Mishbah terbaca
langsung secara penuh** — perbandingan pada rentang ini karena itu tidak
timpang kecuali pada Hamka 2:80 (D-20). **Yang harus dilakukan:** verifikasi
nomor halaman ke cetakan Lentera Hati Jilid 1; periksa bagian OCR yang garbled
sebelum dikutip; perluas silang-cek rezaervani.com ke 2:78–80 bila tersedia.

### D-22 — Kemenag (ringkas/wajiz) 2:76, 2:78, 2:79 sebagian (tafsir D-05)
Cuplikan di app.santrionline.com terpotong di tengah kalimat untuk 2:76
("...apa yang telah diterangkan..."), 2:78 ("...sebab..."), dan 2:79
("...karena..."; bagian akhir dilengkapi lewat litequran.net/al-baqarah/79).
2:77 dan 2:80 versi ringkas terbaca lengkap. Poin ringkas untuk bagian yang
terpotong masih belum lengkap — jangan diisi dari versi tahlili. Poin yang
hanya ada di versi ringkas (mis. "mereka tahu, tetapi mengatakan yang
sebaliknya" pada 2:80; "bodoh dan keras hati" pada 2:78; "menukar yang murah
dengan yang mahal, yaitu kebenaran" pada 2:79; peringatan kepada "siapa pun
yang berperilaku seperti mereka" pada 2:77) harus dinyatakan terpisah sebagai
"Kemenag (ringkas)". **Yang harus dilakukan:** baca versi ringkas 2:76,
2:78, 2:79 sampai lengkap dari sumber ringkas (bukan tahlili).

### D-23 — Kemenag (tahlili), verifikasi situs resmi (tafsir D-04)
Teks tahlili 2:76–80 dibaca dari aplikita.com (berlabel sumber Kemenag) dan
disilang-cek dengan tafsiralquran.id untuk 2:80 (teks identik); belum
diverifikasi langsung ke quran.kemenag.go.id. **Yang harus dilakukan:**
verifikasi teks tahlili 2:76–80 ke situs resmi Kemenag; catat edisi
*Al-Qur'an dan Tafsirnya* yang dirujuk.

### D-24 — Paralelisme 2:76 vs 2:14; 2:77 vs 16:23/11:5/36:76; 2:80 vs 3:24; 2:79 vs 2:41/2:174 — SUDAH DIPERIKSA (T-13)
Pembuka/ekor identik sudah diverifikasi programatik dari berkas Tanzil pada
giliran ini: 2:76 vs 2:14 (7 token, 64 karakter; *wa-idhā laqū* hanya pada
kedua ayat ini); 2:77 vs 16:23 (7 token, 55 karakter), vs 11:5 (5 token,
41 karakter), vs 36:76 (4 token, 32 karakter); 2:80 vs 3:24 (rangkaian 5
token *lan tamassanā an-nār illā ayyāman*, 41 karakter — dimulai dari token
ke-2 2:80; lalu *maʿdūdah* mufrad vs *maʿdūdāt* jamak); 2:79 vs 2:174
(*bihī thamanan qalīlan*, 3 token, 22 karakter); 2:79 vs 2:41 (*thamanan
qalīlan* — frasa ini muncul 9× di Al-Qur'an: 2:41, 2:79, 2:174, 3:77, 3:187,
3:199, 5:44, 9:9, 16:95). Yang dicek dan TIDAK paralel: *lī-yuḥājjūkum*
dan *a-tuḥaddithūnahum* (2:76) hanya di 2:76; *a-takhadhtum* (2:80) hanya
di 2:80; *lī-yashtarū* (2:79) hanya di 2:79; *fa-waylun* 8× (2:79, 19:37,
38:27, 39:22, 43:65, 51:60, 52:11, 107:4) tetapi rangkaian *waylun lahum*
hanya di 2:79; 2:79 satu-satunya ayat dengan 3× *wayl*. **Tersisa untuk
tafsir:** tulis perbedaan tiap paralel secara eksplisit (D-13); jangan
jadikan ayat paralel sebagai "tafsir" tanpa label perbandingan.

### D-25 — Nama diri dan lafaz al-jalālah: *Allāh* 6×, terbanyak dalam satu rentang 5 ayat (M-01)
Lafaz al-jalālah muncul 6× pada rentang ini (2:76:16, 2:77:4, 2:79:11,
2:80:11, 2:80:15, 2:80:20) — terbanyak dalam satu rentang 5 ayat sejauh ini
(melampaui 4 pada 2:61–65). Tidak ada nama diri lain pada rentang ini
(*Mūsā*, *an-naṣārā*, *aṣ-ṣābi'īn* tidak muncul di sini). Keenam lokus kini
terverifikasi QAC menyatakan akar ʾ-l-h — status tetap DRAF warisan (D-06).
**Yang harus dilakukan:** tidak ada selain menjaga konvensi pencatatan
lafaz al-jalālah konsisten dengan dossier-dossier sebelumnya.

### D-26 — Tatweel tambahan Quran.com: +3 pada rentang ini — SUDAH DIPERIKSA (T-07)
Quran.com `text_uthmani` identik byte-per-byte dengan Tanzil pada 2:76
(215 karakter), 2:77 (75 karakter), dan 2:80 (194 karakter) — pertama
kalinya sejak dossier 2:41–45 ada ayat yang identik; berbeda pada 2:78
(Quran.com 99 vs Tanzil 98 karakter — +1 tatweel pada *al-kitāb*) dan 2:79
(Quran.com 222 vs Tanzil 220 karakter — +2 tatweel pada *al-kitāb* dan
*hādhā*). Total +3 tatweel. Perbedaan pertama terdeteksi pada karakter
ke-46 (2:78) dan ke-40 (2:79): Quran.com menyisipkan tatweel sebelum dagger
alif. Jangan salin tatweel Quran.com ke kolom Arab; jangan pakai Quran.com
sebagai saksi teks Arab; kolom Arab otoritatif tetap Tanzil. **Tersisa:**
tidak ada — butir ini tertutup sebagai temuan terverifikasi; yang DRAF
adalah larangan menyalinnya (standar §1).

### D-27 — Posisi waqf Tanzil vs Bimas (T-08)
Lihat D-03 dan D-14 untuk inventarisasi lengkap. Ringkas: Bimas menambah
waqf pada 2:76, menormalkan semua waqf menjadi ۗ pada 2:76/2:79/2:80, dan
menghilangkan waqf Tanzil pada 2:80 (sesudah *ʿahdahū*). Total keduanya
sama-sama 4 tanda, tetapi posisi dan codepoint-nya berbeda. **Yang harus
dilakukan:** cek cetak Mushaf Madinah untuk memutuskan lapisan tampilan;
sampai saat itu tampilkan keduanya berdampingan dengan label sumber.

### D-28 — Codepoint Bimas baru: maddah kecil U+06E4 pada 2:76 (T-02)
Bimas menulis *li-yuḥājjūkum* 2:76 dengan maddah kecil U+06E4, yang tidak
ada di Tanzil pada rentang ini (Tanzil memakai U+0653 ×6). Ini menambah
bukti bahwa Bimas memakai kedua codepoint maddah di dalam satu surah
(menguatkan temuan dossier 2:61–65 tentang U+06E4 pada 2:61). **Yang harus
dilakukan:** inventarisasi pemakaian U+06E4 vs U+0653 di Bimas untuk seluruh
Juz 1 sebelum memutuskan pemetaan codepoint per mushaf.

### D-29 — Saksi pra-2019 sudah dikumpulkan (T-11, T-15)
AlQuranCloud `id.indonesian` diambil langsung 2026-11-30 (per ayat) menurut
berkas teks §3.7 — dipakai sebagai saksi redaksi lama, bukan sebagai 2019.
Perbedaan 2019 vs lama pada kelima ayat sudah dicatat kata-per-kata di
berkas teks (antara lain "Kamipun telah beriman" → "Kami telah beriman";
"mengalahkan hujjahmu" → "menyanggah kamu"; "kecuali dongengan bohong
belaka" → "kecuali hanya berangan-angan"; "Maka kecelakaan yAng besarlah" →
"Celakalah"; "memungkiri janji-Nya" → "mengingkari janji-Nya").
Perhatian: "yAng" (huruf A kapital) pada redaksi lama 2:79 dikutip persis
dari AlQuranCloud — kemungkinan salah ketik sumber, bukan salah salin.
**Yang harus dilakukan:** verifikasi redaksi lama ke cetakan Kemenag
pra-2019 bila tersedia; jangan jadikan AlQuranCloud `id.indonesian` sebagai
saksi 2019.

### D-30 — Isi catatan kaki Quran.com belum terambil (T-10)
Resource 33: 2:76 catatan ¹ (id 134987), 2:79 catatan ¹ (id 134988); resource
20: 2:79 catatan ¹ pada "woe" (id 195960). Endpoint API footnotes
mengembalikan 404 untuk ketiga id (menurut berkas teks) — isi catatan kaki
tetap DRAF, perlu cek manual di laman. **Yang harus dilakukan:** buka
ketiga catatan kaki di laman Quran.com dan catat isinya; bila tidak dapat
dibuka, nyatakan demikian dan jangan tebak isinya.

### D-31 — Catatan kaki Bimas: tidak ada pada 2:76–80; lompat no. 30 → no. 31 — SUDAH DIPERIKSA SILANG (T-09)
Tidak ada penanda `footnote-ref` pada 2:76–80 di laman Bimas yang dibaca
menurut berkas teks. Penomoran melompat dari no. 30 (2:62) langsung ke no. 31
(**2:67** — "Kata jahil bisa berarti 'bodoh'…", menurut dossier 2:66–70
T-09), lalu ke no. 32 (**2:102**, menurut dossier 2:71–75 T-09). Frasa tim
teks "langsung ke no. 31 (2:66–67)" benar: no. 31 melekat pada 2:67, di dalam
rentang 2:66–70. **Tersisa:** verifikasi ke cetakan 2019 bahwa memang tidak
ada catatan kaki pada 2:76–80 (status cetak tetap DRAF).

### D-32 — Halaman morfologi QAC: 10 lokus gagal pada tim anotasi — TERTUTUP, 10/10 berhasil dimuat ulang (M-05)
Lokus: 2:77:9 (timeout layanan browser); 2:79:1, 3, 4, 5, 7, 10, 11, 12
(delapan lokus sekaligus dalam satu batch — batas laju layanan browser, 429
upstream, bukan 429 yang dipastikan dari QAC); 2:79:16 (connection reset).
**Pemuatan ulang giliran ini (2026-11-30, via `wordmorphology.jsp`): 10/10
terbuka tanpa 429.** Hasil per lokus: 2:77:9 — "The verb's triliteral root
is *ʿayn lām nūn*" → ʿ-l-n TERVALIDASI (M-02 tertutup); 2:79:1 — halaman
terbuka, **tidak menyatakan akar**; 2:79:3 — *kāf tā bā* ✓; 2:79:4 — *kāf
tā bā* ✓; 2:79:5 — *yā dāl yā* ✓; 2:79:7 — *qāf wāw lām* ✓; 2:79:10 —
*ʿayn nūn dāl* ✓ (QAC melabel N, bukan LOC); 2:79:11 — *hamza lām hā* ✓
(dinyatakan QAC; tetap DRAF warisan); 2:79:12 — "The verb's triliteral root
is *shīn rā yā*" → sh-r-y TERVALIDASI (M-04 tertutup); 2:79:16 — halaman
terbuka, **tidak menyatakan akar**. Plus 2:79:21 (*wawaylun*) dibuka ulang:
terbuka, **tidak menyatakan akar** — klaim M-03 tim anotasi terkonfirmasi
persis. **Butir ini tertutup.** Pelajaran: kegagalan muat sesi anotasi
adalah batas laju layanan browser, bukan 429 QAC dan bukan ketiadaan data —
jangan jadikan "gagal dimuat sekali" sebagai bukti ketiadaan akar; muat ulang
dulu sebelum memutuskan DRAF (lihat D-06 untuk w-y-l yang tetap DRAF dengan
alasan berbeda: halamannya terbuka dan memang tanpa akar).

### D-33 — Bayna.co belum terverifikasi (M-07)
`bayna.co/2/76` mengembalikan HTTP 404 — **diperiksa ulang sesi ini**
(2026-11-30; laman muka `bayna.co/` mengembalikan 302); pola URL pembaca
ayat Bayna tidak terekspos — sama seperti M-03 dossier 2:61–65 dan M-04
dossier 2:66–70. Bukan selisih segmentasi — melainkan keterbatasan akses
sesi ini. Perlu pengecekan lewat browser langsung. **Yang harus dilakukan:**
buka Bayna.co lewat browser langsung, temukan pola URL pembaca ayat yang
benar, lalu silang-cek hitungan token 90 dan akar-akar rentang ini.

### D-34 — Batas perikop 2:75/2:76 dan 2:80/2:81
2:75–76 satu rangkaian (teguran 2:75 dilanjutkan perilaku ganda 2:76);
2:79–80 satu rangkaian (menulis kitab — klaim neraka beberapa hari) yang
berlanjut ke sanggahan 2:81. Batas giliran dossier (2:71–75 | 2:76–80)
adalah batas kerja, bukan batas perikop — jangan potong tampilan di antara
2:75 dan 2:76, atau di antara 2:80 dan 2:81. Rukuk 10 (2:72–82) melintasi
batas rub' (2:75) — tampilkan batas rukuk dan batas rub' sebagai dua penanda
yang berbeda, bukan digabung (D-35, D-11).

### D-35 — Rukuk 10 = 2:72–2:82 — TERKONFIRMASI tiga saksi (T-05)
Quran.com API `ruku_number` 10 untuk 2:72–82, 11 mulai 2:83 (diperiksa ulang
sesi ini: 2:71 = 9, 2:72 = 10, 2:76–80 = 10, 2:82 = 10, 2:83 = 11);
AlQuranCloud `ruku` sepakat persis (2:71 = 9, 2:72 = 10, 2:76 = 10, 2:80 =
10, 2:82 = 10, 2:83 = 11); Bimas 'ain kecil U+08D6 menutup 2:71 dan 2:82
(menurut tim teks). Hipotesis umum ('ain kecil = akhir rukuk) **tetap DRAF
sampai cek cetak** — meski makin kuat (pemindaian seluruh laman Bimas
Al-Baqarah menemukan tepat 40 instans 'ain kecil, cocok dengan 40 rukuk
tradisional surah ini, menurut validasi 2:61–65). Rukuk 10 (11 ayat) adalah
rukuk terpanjang kedua setelah rukuk 7 (2:47–59, 13 ayat) dalam pekerjaan
dossier sejauh ini; rukuk 8 (2:60–61, 2 ayat) tetap yang terpendek.
**Tersisa:** konfirmasi cetak untuk 'ain kecil dan hipotesis umumnya.

### D-36 — Redaksi ketiga (Quran.com resource 33) adalah redaksi ketiga, bukan 2019 (T-11)
Resource 33 ("Indonesian Islamic Affairs Ministry", `author_name` "Unknown")
berbeda dari 2019 pada kelima ayat; pola uji: pembuka "Dan", "tampakkan" vs
"nyatakan" (2:77), "mengatakan" vs "berkata" (2:80), "Tetapi" vs "Akan
tetapi" (2:76). Berbeda dengan 2:63 pada dossier 2:61–65 (yang identik dengan
2019), pada rentang ini **tidak ada ayat yang identik** antara resource 33
dan 2019 — 2:78 paling dekat tetapi tetap berbeda (pembuka "Dan" dan "ada
yang umi (buta huruf)" vs "ada yang buta huruf"). Jangan sebut resource 33
sebagai "2019". **Yang harus dilakukan:** tetapkan label resmi redaksi
ketiga ini (bukan "2019", bukan "redaksi lama") di standar korpus; jangan
pakai resource 33 sebagai saksi 2019 di dossier manapun.

### D-37 — Status tafsir ketiga mufasir untuk 2:76–80 (ringkasan)
Hamka: lengkap 2:76–79 (reproduksi Tanwir.id), **2:80 KOSONG/DRAF** (D-20).
Al-Mishbah: teks langsung lengkap kelima ayat (D-21) — pertama kali penuh di
Juz 1; perbandingan tidak timpang kecuali Hamka 2:80. Kemenag tahlili:
lengkap kelima ayat (D-23); Kemenag ringkas: lengkap 2:77 dan 2:80, sebagian
2:76/2:78/2:79 (D-22). **Yang harus dilakukan:** isi Hamka 2:80 dari
sumbernya sendiri (D-20); lengkapi Kemenag ringkas 2:76/2:78/2:79 dari sumber
ringkas (D-22); verifikasi nomor halaman ketiga tafsir ke cetakan (D-07).

### D-38 — Ayat terpendek: klaim "2:77 terpendek sejauh ini" DIKOREKSI pada giliran ini
Tim teks (§ ringkasan, §3.2, §6) dan tim anotasi (§8) menulis "2:77 (9 token)
adalah ayat terpendek sejauh ini dalam pekerjaan dossier Juz 1 (sebelumnya
2:65 dengan 12 token)". **Kedua bagian klaim itu salah**, menurut hitungan
per ayat 2:1–80 dari berkas Tanzil (aturan hitung D-40, QAC = Tanzil):
(a) 2:77 (9 token) **seri dengan 2:66 (9 token)** — dossier 2:66–70 sendiri
menyebut 2:66 "ayat terpendek rentang ini (9 token)"; (b) banyak ayat
sebelumnya lebih pendek dari 9 token: 2:1 = 1 token (ḥurūf muqaṭṭaʿah,
kasus khusus — QAC menghitung 2:1 = 1 token), 2:18 = 6 token, 2:2/2:12/2:15/
2:43/2:53/2:56 = 7 token, 2:3/2:5/2:42/2:45/2:46/2:52 = 8 token;
(c) "sebelumnya 2:65 dengan 12 token" salah — 2:65 hanya terpendek di dalam
rentang 2:61–65. **Yang benar:** 2:77 adalah ayat terpendek **bersama 2:66**
sejak 2:61 (keduanya 9 token); ayat terpendek Juz 1 s.d. 2:80 di luar kasus
khusus 2:1 adalah 2:18 (6 token). Klaim "2:61 (59 token) ayat terpanjang
sejauh ini" **terkonfirmasi** (maksimum 2:1–80 = 59, hanya di 2:61).
**Yang harus dilakukan:** perbaiki klaim "terpendek" di berkas teks dan
berkas anotasi 2:76–80; tetapkan aturan pelaporan rekor: sebutkan cakupan
("sejak 2:61", "dalam rentang ini", "di Juz 1 s.d. 2:80") dan perlakukan
2:1 sebagai kasus khusus yang dinyatakan terpisah.

### D-39 — Putusan klasifikasi *ʿinda*: rekomendasi keputusan standar — ẓarf berakar = berkonten (M-06)
**Bukti baru sesi ini (diputuskan berdasarkan bukti, menunggu penguncian
standar):** halaman morfologi QAC menyatakan akar triliteral untuk
*ʿinda* di **2:62:17** ("The location adverb's triliteral root is *ʿayn
nūn dāl*"), **2:76:20** (ʿ-n-d), **2:79:10** (ʿ-n-d; QAC melabel N di sini),
dan **2:80:10** (ʿ-n-d); untuk *fawqa* di **2:63:5** ("The location
adverb's triliteral root is *fā wāw qāf*"); dan untuk *ḥaythu* di
**2:58:8** ("The location adverb's triliteral root is *ḥā yā thā*").
Premis preseden 2:61–65 ("QAC: LOC adverb tanpa akar" — M-05 dossier
2:61–65, mengikuti preseden *ḥaythu* 2:58:8) **terbukti salah**: tim itu
tidak membuka halaman morfologi untuk lokus-lokus itu; QAC menyatakan akar
untuk ketiganya. Sebaliknya, QAC memang **tidak** menyatakan akar untuk
*al-āna* 2:71:18 (time adverb, tanpa kalimat akar — diperiksa ulang sesi
ini) dan untuk *wayl* (D-06) — jadi aturan "semua ẓarf berakar" juga salah.
**Rekomendasi:** **ẓarf (LOC/T) dihitung berkonten bila dan hanya bila
halaman morfologi QAC menyatakan akar triliteral untuk lokus itu** —
keputusan per lokus berdasarkan bukti QAC, bukan per kelas kata. Aturan ini
memvalidasi praktik 2:66–70 (*bayna* b-y-n, *khalfa* kh-l-f) dan 2:76–80
(*ʿinda/ʿindi* ʿ-n-d) dan mengoreksi 2:61–65. **Dampak bila rekomendasi
diterima:** 2:76–80 **tidak berubah** (56 berkonten, 34 fungsi, 32 akar);
**2:61–65 harus direvisi** — *ʿinda* 2:62:17 → berkonten ʿ-n-d, *fawqa*
2:63:5 → berkonten f-w-q: berkonten 69→71, fungsi 47→45, akar 62→64
(tambah ʿ-n-d dan f-w-q), total token tetap 123. **Dampak bila diputuskan
sebaliknya** (ẓarf selalu fungsi): 2:76–80 menjadi 53 berkonten, 37 fungsi,
31 akar (kurang ʿ-n-d), total token tetap 90; dan 2:66–70 harus direvisi
(menurut M-03 dossier itu: *bayna* fungsi → 54 berkonten, 32 fungsi,
32 akar tetap karena b-y-n sudah muncul pada *bayyana*). **Yang harus
dilakukan:** koordinator mengunci aturan per-lokus ini di standar-korpus.md
§3; terapkan revisi ke dossier/anotasi/validasi 2:61–65 bila diterima.

### D-40 — Koreksi lintas-dossier: kumulatif 101 vs 102 DIPUTUSKAN — 101 yang benar; deret tatweel dikoreksi
**(a) Kumulatif token.** Berkas anotasi 2:76–80 §8 menulis "1.085 s.d. 2:70
+ 102 token 2:71–75 + 90 = 1.277". **Salah.** Hitungan ulang programatis
dari berkas Tanzil untuk seluruh Juz 1 s.d. 2:80 (aturan: token = potongan
pisah-spasi yang mengandung huruf Arab; penanda waqf/rub' yang berdiri
sendiri — ۖ/ۗ/ۚ/ۙ/ۘ/ۛ/۞ — bukan token; basmalah bukan token di 2:1)
**cocok persis dengan klaim tiap dossier** untuk semua 16 rentang:
2:1–5 = 36; 2:6–10 = 56; 2:11–15 = 60; 2:16–20 = 78; 2:21–25 = 101;
2:26–30 = 119; 2:31–35 = 80; 2:36–40 = 70; 2:41–45 = 51; 2:46–50 = 66;
2:51–55 = 67; 2:56–60 = 91; 2:61–65 = 123; 2:66–70 = 87; 2:71–75 = 101;
2:76–80 = 90. Dua selisih semu yang sempat muncul dalam hitungan kasar
sesi ini terjelaskan: 2:1–5 = 42 bila basmalah dihitung (QAC: 2:1 = 1 token)
dan 2:26–30 = 120 bila penanda ۘ (U+06D8) di 2:26 tidak dikecualikan —
keduanya bukan token menurut konvensi lab. **2:75 = 19 token** (rub' ۞ di
kepalanya bukan token — berkas teks 2:71–75 §6 sendiri menulis "Tanpa token
penanda (ۚ/ۖ/ۗ/۞): … 2:75 = 19; total 101"). Tim anotasi 2:76–80 menghitung
102 karena menghitung ۞ sebagai token ("tanpa penanda waqf" — rub' bukan
waqf, tetapi juga bukan token). **Kumulatif token Juz 1 s.d. 2:80 = 1.276**
(998 s.d. 2:65 + 87 s.d. 2:70 = 1.085 + 101 s.d. 2:75 = 1.186 + 90).
Angka 1.277 pada berkas anotasi harus diperbaiki menjadi 1.276.
**(b) Deret tatweel.** Tim teks menulis deret "0/4/1/1/1/0/0/5/0" (9 entri)
untuk 2:26–30 s.d. 2:76–80 — **menghilangkan entri 2:71–75 (1 tatweel, di
*al-ān* 2:71:18)**. Deret yang benar (11 rentang, programatis): **0/4/1/1/1/
0/0/5/0/1/0**. Perbaiki di berkas teks (D-01).
**(c) Ayat terpendek.** Lihat D-38 — klaim "2:77 terpendek sejauh ini"
dikoreksi.
**(d) Catatan kaki Bimas.** Lihat D-31 — lompat no. 30 (2:62) → no. 31
(2:67) → no. 32 (2:102) terkonfirmasi silang; frasa "langsung ke no. 31
(2:66–67)" benar.

### D-41 — Asbabun nuzul 2:79 dan 2:80 (tafsir D-11)
Hanya dari sumber sekunder pada sesi tim tafsir — DRAF sampai dicek ke kitab
asbabun nuzul primer atau edisi cetak. (a) 2:80 — dua riwayat beredar:
aṭ-Ṭabarānī dalam *al-Mu'jam al-Kabīr*, Ibnu Jarir, dan Ibnu Abi Hatim,
dari jalur Ibnu Isḥāq, dari Muḥammad bin Abī Muḥammad, dari 'Ikrimah atau
Sa'īd bin Jubair, dari Ibnu 'Abbās: orang Yahudi berkata usia dunia tujuh
ribu tahun dan manusia disiksa satu hari (akhirat) untuk tiap seribu tahun
(dunia), jadi siksanya hanya tujuh hari — maka Allah menurunkan ayat 80–81
(dikutip binbaz.or.id dari *Tafsir al-Muyassar* Jilid 1; juga
asbabunnuzul.com dan asbabunuzul.blogspot.com dengan rantai yang sama).
(b) Ibnu Jarir dari jalur aḍ-Ḍaḥḥāk, dari Ibnu 'Abbās: orang Yahudi berkata
mereka tidak akan masuk neraka kecuali hanya memenuhi sumpah Allah — yaitu
selama empat puluh hari, sesuai waktu ketika mereka menyembah patung sapi —
maka turunlah ayat tersebut (dikutip asbabunnuzul.com; juga
syukronbinmakmur.blogspot.com). (c) 2:79 — satu sumber sekunder: An-Nasā'ī
meriwayatkan dari Ibnu 'Abbās: ayat ini turun pada Ahli Kitab; Ibnu Abi
Ḥātim meriwayatkan dari jalan 'Ikrimah, dari Ibnu 'Abbās: ayat ini turun pada
ulama-ulama Yahudi — mereka menemukan sifat-sifat Nabi tercantum dalam Taurat
(berkelopak mata hitam, berperawakan sedang, berambut ikal, berwajah tampan),
lalu mereka menghapusnya karena hasad dan dengki (dikutip binbaz.or.id dari
*Tafsir al-Muyassar*). Hamka sendiri hanya menyatakan secara umum bahwa
"sebab turunnya ialah Bani Israil di zaman Rasul", tanpa riwayat berantai —
pernyataan umum itu dicatat apa adanya, bukan sebagai riwayat asbab yang
tervalidasi. **Yang harus dilakukan:** cek kedua riwayat 2:80 dan riwayat
2:79 ke kitab asbabun nuzul primer (*Asbāb al-Nuzūl* al-Wāḥidī,
*Lubāb al-Nuqūl* al-Suyūṭī) dengan pemeriksaan sanad dan status riwayat.

### D-42 — Latar sejarah Al-Mishbah 2:79 (tafsir D-12)
Klaim tentang pembumihangusan Bait al-Maqdis 588 SM, Taurat yang tidak dihafal
masyarakat, pembacaan tujuh tahunan (Ulangan 31:9), penghancuran oleh Titus
tahun 40 M, dan Kitab Ulangan yang ditulis seorang Yahudi di Mesir pada masa
raja Yusyia — semuanya sebagaimana dikutip Al-Mishbah dari "sementara ulama"
dan "para peneliti agama" tanpa nama yang terverifikasi pada sesi tim tafsir;
DRAF sampai dicek ke cetakan dan sumber sejarahnya. **Yang harus dilakukan:**
lacak tiap klaim ke sumber sejarahnya (nama ulama/peneliti, kitab, halaman);
bila tidak terlacak, tampilkan sebagai "menurut Al-Mishbah, dari sumber yang
tidak disebutkan namanya" — jangan sebagai fakta sejarah lab.

### D-43 — Hadis Khaibar (Al-Mishbah 2:80) (tafsir D-13)
Riwayat Bukhari melalui Abu Hurairah tentang kambing beracun dan klaim kaum
muslimin akan menggantikan tempat mereka di neraka — sebagaimana dikutip
Al-Mishbah; nomor hadis dan redaksi lengkap tidak diverifikasi pada sesi tim
tafsir (DRAF). Ibnu Katsir (latar) meriwayatkan hadis yang sama (Bukhari,
Ahmad, an-Nasa'i). **Yang harus dilakukan:** verifikasi nomor hadis
(*Ṣaḥīḥ al-Bukhārī*), redaksi lengkap, dan statusnya sebelum dikutip di
prototipe.

### D-44 — Keterbatasan giliran validasi ini (yang belum diperiksa)
(1) **Bacaan ulang laman Bimas tidak dilakukan sesi ini** — kolom Arab
Bimas, transliterasi, terjemahan Indonesia, dan perbandingan waqf Bimas vs
Tanzil (§C, §D, §E) diambil dari berkas teks tim (bacaan langsung laman
menurut tim itu) dan **tidak dibaca ulang**; subagen validasi tidak memakai
browser langsung. (2) **Isi ketiga berkas tafsir tidak dibaca ulang ke
sumbernya** — status Hamka/Al-Mishbah/Kemenag, kutipan, dan nomor halaman
dilaporkan tim tafsir dan diterima sebagai laporan tim (D-07, D-20–D-23).
(3) Kitab tafsir fisik, cetakan LPMQ 2019, kitab qirā'āt primer, kitab
i'rāb, dan Bayna.co belum diperiksa (D-33). (4) Dependency graph QAC
(`treebank.jsp`) belum dibuka. (5) Isi catatan kaki Quran.com (D-30) belum
terambil (endpoint 404 menurut berkas teks — belum dicoba ulang sesi ini).
Semua yang tercantum di atas tetap DRAF sampai diperiksa.

## §8 — Berkas kerja

Berkas-berkas kerja tim yang menjadi sumber dossier ini (di `workspace/goals/qur-an-corpus-lab/hidden_files/`):

- `dossier-teks-terjemahan-qs-2-76-80.md` — teks & terjemahan (§1–§3, §3.6–§3.7 dossier ini; §4–§8 berkas kerja: catatan encoding, waqf/rukuk, hitungan token, DRAF teks T-01–T-18, jejak verifikasi).
- `anotasi-al-baqarah-2-76-80.md` — anotasi kata/morfologi (§4 dossier ini; §7 berkas kerja: DRAF M-01–M-13, §8 rekap).
- `tafsir-al-baqarah-2-76-80.md` — perbandingan tafsir (§5 dossier ini; §11 berkas kerja: DRAF tafsir, §12 catatan koordinator).
- `validasi-al-baqarah-2-76-80.md` — validasi (§6–§7 dossier ini; (1) daftar periksa A–K, (4) koreksi lintas-dossier, checklist pasca-penulisan, log verifikasi).

Penomoran lokal T- (teks), M- (morfologi), dan D- (tafsir) pada berkas kerja dipetakan ke penomoran D- gabungan §7 oleh tim validasi; pemetaan lengkap tercantum di berkas validasi.

## §9 — Rekonsiliasi antar-berkas kerja + ringkasan eksekutif

### §9.1 — Konflik yang direkonsiliasi koordinator

1. **Kumulatif 101 vs 102 — DIPUTUSKAN: 101 benar (D-40).** Tim anotasi
   menghitung 102 untuk 2:71–75 karena menghitung penanda rub' ۞ di kepala
   2:75 sebagai token; 2:75 = 19 token. Validasi menghitung ulang seluruh
   Juz 1 dari berkas Tanzil dan cocok dengan klaim tiap dossier untuk semua
   16 rentang. **Kumulatif s.d. 2:80 = 1.276** (998 + 87 + 101 + 90); angka
   1.277 pada berkas anotasi salah.
2. **Deret tatweel pada berkas kerja teks salah.** Berkas teks menulis
   "0/4/1/1/1/0/0/5/0" (9 entri) dan menghilangkan entri 2:71–75 (1).
   Deret yang benar sejak 2:26–30: 0/4/1/1/1/0/0/5/0/1/**0** — sudah
   diperbaiki koordinator pada §2 dossier ini.
3. **Klaim "2:77 ayat terpendek sejauh ini" SALAH (D-38).** 2:77 (9 token)
   seri dengan 2:66 (9 token); terpendek Juz 1 s.d. 2:80 di luar kasus
   khusus 2:1 (1 token) adalah 2:18 (6 token). Klaim "2:61 terpanjang (59)"
   terkonfirmasi.
4. **Dua akar naik dari DRAF menjadi TERVALIDASI (D-06/D-32).** Validasi
   memuat ulang 10/10 lokus morfologi QAC yang gagal pada tim anotasi:
   ʿ-l-n (2:77:9) dan sh-r-y (2:79:12) menyatakan akar dan menjadi
   TERVALIDASI; *wayl* tetap DRAF karena halaman 2:79:1 dan 2:79:16 yang
   dimuat ulang sama-sama tidak menyatakan akar — QAC memang tidak
   menetapkan akar untuk *wayl*. Koordinator memperbaiki §4.2–§4.7 dossier
   ini sesuai hasil itu (status, jumlah akar 28→30 TERVALIDASI, dan
   penanda "(DRAF-lokus)" yang sudah tertutup dihapus).
5. **Klasifikasi *ʿinda* — rekomendasi keputusan standar (D-39).**
   Halaman morfologi QAC menyatakan akar ʿ-n-d untuk *ʿinda* di 2:62:17,
   2:76:20, 2:79:10, 2:80:10, f-w-q untuk *fawqa* 2:63:5, dan ḥ-y-th untuk
   *ḥaythu* 2:58:8 — premis preseden 2:61–65 ("LOC tanpa akar") terbukti
   salah. Rekomendasi: **ẓarf = berkonten bila dan hanya bila QAC
   menyatakan akar untuk lokus itu** (per lokus, bukan per kelas; *al-āna*
   2:71:18 yang memang tanpa akar tetap fungsi). Dampak bila diterima:
   2:76–80 tidak berubah; **2:61–65 harus direvisi** (berkonten 69→71,
   fungsi 47→45, akar 62→64). Bila diputuskan sebaliknya, 2:76–80 menjadi
   53 berkonten / 37 fungsi / 31 akar. Revisi dossier 2:61–65 sendiri
   TIDAK dilakukan pada giliran ini — dicatat sebagai koreksi terbuka.
6. **Hamka 2:80 KOSONG/DRAF (D-20).** Artikel Tanwir.id untuk ayat 80
   tidak ditemukan; pemindaian *Tafsir Al-Azhar* menemukan padanan frasa
   tetapi pembacaan konteksnya gagal karena 429 dan tidak diulang. Jejak
   lokasi dicatat di §12 berkas tafsir. Tidak diisi dari tafsir lain.
7. **Bacaan ulang laman Bimas dan isi sumber tafsir tidak dilakukan pada
   giliran validasi** (subagen tanpa browser langsung) — dicatat sebagai
   D-44; status Hamka/Al-Mishbah/Kemenag diterima sebagai laporan tim
   tafsir.

### §9.2 — Koreksi lintas-dossier (dari validasi, bagian (4))

1. **Kumulatif token 101 vs 102 — DIPUTUSKAN: 101 (D-40).** Berkas anotasi
   2:76–80 §8 ("1.085 + 102 + 90 = 1.277") salah; yang benar
   **1.276** (998 + 87 + 101 + 90). Kesalahan: tim anotasi menghitung
   penanda rub' ۞ di kepala 2:75 sebagai token. Bukti: hitungan ulang
   programatis seluruh Juz 1 s.d. 2:80 cocok persis dengan klaim tiap
   dossier untuk semua 16 rentang. **Tindakan:** perbaiki angka 1.277
   menjadi 1.276 di berkas anotasi 2:76–80 §8; tambahkan aturan hitung
   token ke standar-korpus.md §1 (token = potongan pisah-spasi yang
   mengandung huruf Arab; penanda waqf/rub' yang berdiri sendiri bukan
   token; basmalah bukan token di 2:1).
2. **Deret tatweel — dikoreksi (D-01, D-40).** Berkas teks 2:76–80 menulis
   deret "0/4/1/1/1/0/0/5/0" (9 entri) — menghilangkan entri 2:71–75
   (1 tatweel). Deret yang benar: **0/4/1/1/1/0/0/5/0/1/0**. Perbaiki di
   berkas teks.
3. **Ayat terpendek — dikoreksi (D-38).** Klaim berkas teks dan berkas
   anotasi 2:76–80 ("2:77 ayat terpendek sejauh ini, sebelumnya 2:65
   dengan 12 token") salah: 2:77 seri dengan 2:66 (9 token), dan 2:18
   (6 token) serta tujuh ayat 7-token lebih pendek. Perbaiki klaim di
   kedua berkas; tetapkan aturan pelaporan rekor (sebutkan cakupan;
   2:1 kasus khusus).
4. **Catatan kaki Bimas — dikonfirmasi, bukan dikoreksi (D-31).** Lompat
   no. 30 (2:62) → no. 31 (2:67) → no. 32 (2:102) terkonfirmasi silang
   dengan dossier 2:66–70 (T-09: no. 31 pada 2:67) dan dossier 2:71–75
   (T-09: no. 32 pada 2:102). Frasa tim teks "langsung ke no. 31
   (2:66–67)" benar dan tidak perlu diubah.
5. **Klasifikasi ẓarf — preseden 2:61–65 terbukti salah premisnya;
   revisi 2:61–65 diperlukan (D-39).** Halaman morfologi QAC menyatakan
   akar ʿ-n-d untuk *ʿinda* 2:62:17, f-w-q untuk *fawqa* 2:63:5, dan
   ḥ-y-th untuk *ḥaythu* 2:58:8 — ketiganya diklaim "tanpa akar" oleh
   tim 2:61–65. Bila rekomendasi D-39 diterima (ẓarf berakar = berkonten,
   per lokus): revisi dossier/anotasi/validasi 2:61–65 (berkonten 69→71,
   fungsi 47→45, akar 62→64). Praktik 2:66–70 dan 2:76–80 sudah benar dan
   tidak perlu diubah.
6. **Rukuk 9 — naik dari dua saksi menjadi tiga (D-35).** Validasi 2:61–65
   mencatat rukuk 9 = 2:62–71 dengan dua saksi (Bimas 'ain kecil di 2:71 +
   AlQuranCloud); giliran ini menambah saksi ketiga (Quran.com API
   `ruku_number` 9 untuk 2:71, 10 mulai 2:72). Rukuk 9 kini **terkonfirmasi
   tiga saksi**. Rukuk 10 = 2:72–82 juga tiga saksi.
7. **Rub' 1 hizb 2 — dibuka di 2:75, bukan di rentang ini (D-11).**
   Validasi 2:61–65 mencatat (dari AlQuranCloud) bahwa rub' ke-5 hizb 1
   dibuka di 2:75 — penomoran itu keliru secara istilah: `hizbQuarter` 5
   = rub' pertama hizb kedua. Giliran ini mengonfirmasi: tanda ۞ di kepala
   2:75 pada berkas Tanzil + `hizbQuarter` 5 untuk 2:75–83. Rub' ke-4 hizb 1
   (dibuka 2:60) berakhir di 2:74.
8. **Tanzil tanpa ۗ — pertama kalinya (D-01, D-03).** Rentang ini adalah
   yang pertama tanpa satu pun waqf ۗ (U+06D7) di berkas Tanzil, setelah
   dossier 2:61–65 membatalkan generalisasi "Tanzil memakai U+06D6/U+06DA,
   Bimas memakai U+06D7". Pemetaan codepoint per mushaf harus dinyatakan
   per ayat, bukan per mushaf.
9. **Quran.com identik byte-per-byte — pertama kalinya sejak 2:41–45 ada
   ayat yang identik (D-26).** 2:76, 2:77, dan 2:80 identik; 2:78–79
   berbeda (+3 tatweel). Ini memperkuat catatan validasi 2:61–65 bahwa
   Quran.com `text_uthmani` bukan salinan setia Tanzil — jangan pakai
   sebagai saksi teks Arab.
10. **Al-Mishbah penuh — pertama kalinya di Juz 1 (D-21).** Berbeda dengan
    2:61–65 (Al-Mishbah langsung kosong/DRAF untuk 2:61, 2:63, 2:64, 2:65,
    hanya poin sekunder untuk 2:62 — perbandingan timpang), pada rentang
    ini Al-Mishbah terbaca langsung penuh kelima ayat. Yang timpang kini
    ialah Hamka 2:80 (D-20) — kebalikan dari pola 2:61–65.
11. **Tidak ada koreksi yang diperlukan pada dossier 2:26–30 dan 2:31–35
    dari giliran ini.** Aturan hitung token yang dipakai validasi ini
    (D-40) justru **mengonfirmasi** hitungan kedua dossier itu (2:26–30 =
    119 dengan ۘ U+06D8 dikecualikan; 2:31–35 = 80).

### §9.3 — Ringkasan angka akhir (terverifikasi giliran ini)

- Token: **90** (2:76 = 23; 2:77 = 9; 2:78 = 11; 2:79 = 24; 2:80 = 23).
  QAC = Quran.com API v4 = Tanzil, selisih 0. Bayna.co belum terverifikasi (404).
- Akar: **32 akar, 32 lema; 30 TERVALIDASI, 2 DRAF** (a-l-h warisan, 6 lokus;
  w-y-l baru, 3 lokus — QAC tidak menetapkan akar untuk *wayl*).
  Dua akar naik dari DRAF pada giliran validasi (ʿ-l-n, sh-r-y).
- Tatweel: **0×**. Quran.com +3 tatweel vs Tanzil (2:78 +1, 2:79 +2).
- Mushaf Madinah: **2:76 hlm. 11; 2:77–80 hlm. 12**. Rukuk 10 = 2:72–2:82.
  Rub' 1 hizb 2 dibuka di 2:75.
- Waqf Tanzil vs Bimas berbeda pada 3 dari 5 ayat (2:77 dan 2:78 sepakat
  tanpa waqf). Tanzil tanpa ۗ sama sekali pada rentang ini — pertama kalinya.
- Tafsir: Al-Mishbah lengkap kelima ayat (teks langsung); Kemenag tahlili
  lengkap, ringkas sebagian; Hamka lengkap kecuali 2:80 KOSONG/DRAF.
- Kumulatif token Juz 1 s.d. 2:80 = **1.276** (998 + 87 + 101 + 90).

### §9.4 — Log verifikasi sesi ini (2026-11-30, UTC)

- Berkas Tanzil v1.1 asli: SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`, 6.266 baris — identik dengan dossier 2:26–30 s.d. 2:66–70.
- Koordinator memeriksa ulang kolom Arab Tanzil §3 dossier ini terhadap berkas Tanzil asli sesudah penulisan: 5/5 cocok byte-per-byte (2:76–2:80). Hitungan ulang koordinator dari berkas: token 23/9/11/24/23 = 90; tatweel 0×; waqf Tanzil ۖ×2 + ۚ×2 = 4; rub' ۞ 0.
- Dossier ini disusun koordinator dengan menggabungkan keempat berkas kerja (§8) tanpa mengubah isi substantif tim, kecuali perbaikan yang dicatat di §9.1 (deret tatweel; status ʿ-l-n dan sh-r-y pada 2:76–80; penanda "(DRAF-lokus)" yang sudah tertutup).
- Tafsir yang dibaca pada giliran ini berasal dari reproduksi daring dan pemindaian (lihat §5) — nomor halaman cetak tetap DRAF; kitab tafsir fisik, cetakan LPMQ 2019, kitab qirā'āt primer, dan kitab i'rāb belum diperiksa ke kitab fisik/cetakan pada giliran ini.
- OpenClaw/Agent37 tidak dipakai pada giliran ini. Tidak ada tafsir kosong yang diisi dari tafsir lain. Tidak ada tabel qiraat yang dibuat dari ingatan.

---

*Akhir dossier QS 2:76–80. Dokumen ini adalah dossier DRAF internal lab; seluruh butir DRAF di atas harus diselesaikan atau diputuskan sebelum prototipe menyatakan rentang ini TERVALIDASI.*
