# Dossier QS 2:101–105 — Surah Al-Baqarah, Juz 1

**Prototipe Korpus Al-Baqarah, Lab Korpus Al-Qur'an berbahasa Indonesia.**
**Tanggal:** 2026-11-30 · **Status dossier:** DRAF (menunggu validasi manusia; lihat §7).
**Tim:** Teks & Terjemahan, Anotasi Kata, Perbandingan Tafsir, Validasi — dikoordinasi menjadi satu dossier.
**Berkas kerja:** `dossier-teks-terjemahan-qs-2-101-105.md`, `anotasi-al-baqarah-2-101-105.md`, `tafsir-al-baqarah-2-101-105.md`, `validasi-al-baqarah-2-101-105.md` (folder yang sama).
**Standar:** `workspace/goals/qur-an-corpus-lab/standar-korpus.md`.

## Ringkasan eksekutif

- **Token: 145** (2:101 = 22; **2:102 = 74**; 2:103 = 12; 2:104 = 12; 2:105 = 25). QAC = Quran.com API v4 = Tanzil, selisih 0. Bayna.co belum terverifikasi (404 pada 2:101 dan 2:102). **2:102 (74 token) adalah ayat terpanjang Juz 1 sejauh ini**, melampaui 2:61 (59 token); klaim "2:61 ayat terpanjang" kedaluwarsa. Rentang ini (145 token) juga rentang 5-ayat terbesar sejauh ini. **Kumulatif Juz 1 s.d. 2:105 = 1.810 token.**
- **Akar: 54 berbeda, 63 lema; 46 TERVALIDASI, 8 DRAF** (tingkat akar; lihat §4.7 dan §9.1 butir 3 tentang s-ḥ-r). Tingkat token berkonten: **65 token TERVALIDASI, 20 token DRAF**. Komposisi: **85 berkonten + 55 fungsi + 5 nama diri** (*Sulaymān* ×2, *Bābil*, *Hārūt*, *Mārūt*) = 145. Cakupan verifikasi morfologi tim anotasi: 145 lokus dicoba — 126 halaman `wordmorphology.jsp` dibuka dengan isi (HTTP 200), 2 terbuka tanpa isi (crawl kosong), 17 gagal (HTTP 429, dua gelombang, tidak diulang).
- **Teks Arab terverifikasi programatis dari berkas Tanzil v1.1 asli** (SHA-256 `4b91f9e6…22e26f` identik; kelima baris exact=True 5/5 — verifikasi koordinator independen, §9.1). Tatweel **1×** (2:102 *al-ākhirati*) — deret antar-rentang (16 rentang, 2:26–30 s.d. 2:101–105) kini 0/4/1/1/1/0/0/5/0/1/0/1/1/1/0/**1**.
- **Mushaf Madinah: 2:101 hlm. 15; 2:102–105 hlm. 16** (Quran.com + AlQuranCloud sepakat; DRAF sampai cek cetak). **Rukuk 13 = 2:97–103 TERKONFIRMASI berakhir di 2:103 — tiga saksi** (Bimas 'ain kecil U+08D6 menutup 2:103; Quran.com `ruku_number` 13→14; AlQuranCloud `ruku` 13→14); **rukuk 14 mulai 2:104**. Rub' ke-2 hizb 2 berlanjut (`hizbQuarter`/`rub_el_hizb_number` 6); tidak ada penanda rub'/hizb baru.
- **Waqf Tanzil vs Bimas berbeda pada 5 dari 5 ayat — rekor baru** (sebelumnya maks. 3/5 pada 2:96–100). Pola sistematis: Bimas memakai ۗ di posisi tengah-ayat 2:102–103–105, menambah ۙ + ۖ pada 2:101 (Tanzil: tanpa waqf), dan tidak memakai waqf sama sekali pada 2:104.
- **Catatan kaki Kemenag 2019 ADA: no. 32 (2:102, kata *fitnah*) dan no. 33 (2:104, *rā'inā*/*ru'ūnah*)** — nomor dan lokus terverifikasi dari laman Bimas langsung; isi keduanya DRAF (tidak termuat di HTML Bimas; isi yang dikutip di dossier ini dari cermin). Celah 2:68–101 yang dicatat dossier 2:96–100 kini tertutup ujungnya (31 di 2:67 → 32 di 2:102 → 33 di 2:104 → 34 di 2:108).
- **Tafsir: rentang kelima berturut-turut yang sepenuhnya seimbang di Juz 1** setelah 2:81–85, 2:86–90, 2:91–95, dan 2:96–100. Hamka 5/5, Al-Mishbah 5/5 tanpa celah, Kemenag tahlili 5/5, Kemenag ringkas 5/5 — **tetapi ringkas TERBUKTI turunan Al-Mishbah kelima kalinya** (paling dekat ke verbatim pada 2:101 dan 2:105), meski pada rentang ini polanya lebih bercampur (tambahan dialog pendeta Yahudi pada 2:102; materi *ra'ūnah* dari tahlili pada 2:104). Tidak ada uraian tafsir yang KOSONG.
- **Bukti ẓarf baru:** *bayna* (2:102:40) berakar b-y-n — saksi ketiga klasifikasi ẓarf per lokus; *warā'a* (2:101:18) berakar w-r-y → berkonten; *walammā* (2:101:1) dan *ma'ahum* (2:101:9) tanpa akar → fungsi. **sh-r-y TERVALIDASI** pada 2:102:60 dan 2:102:69 — dua saksi baru untuk peningkatan dari dossier 2:86–90.
- **Koreksi koordinator atas dua klaim tim (§9.1):** (1) Bimas **berhasil** dibaca langsung sesi ini (curl HTTP 200, 1.081.605 byte — verifikasi koordinator independen); timeout yang dilaporkan tim teks bersifat sementara, jadi terjemahan/transliterasi/waqf Bimas di dossier ini adalah bacaan langsung, bukan cermin. (2) AlQuranCloud **memuat** data rukuk (`ruku` 13 untuk 2:103, 14 untuk 2:104 — verifikasi koordinator independen); klaim tim validasi sebaliknya keliru, sehingga batas rukuk 13/14 bersandar pada tiga saksi, bukan dua.

## §1 — Metadata

| Butir | Isi |
|---|---|
| Surah / ayat | Al-Baqarah (2), ayat 101–105 |
| Juz | 1 |
| Sifat surah | Madaniyah |
| Halaman Mushaf Madinah | 2:101 hlm. 15; 2:102–105 hlm. 16 (Quran.com + AlQuranCloud; DRAF sampai cek cetak) |
| Rukuk | 13 = 2:97–103 (berakhir 2:103, tiga saksi); rukuk 14 mulai 2:104 |
| Rub' / hizb | Rub' ke-2 hizb 2 (dibuka 2:92) berlanjut pada kelima ayat; tidak ada penanda baru |
| Token (QAC) | 145 (22/74/12/12/25) |
| Akar | 54 berbeda, 63 lema; 46 TERVALIDASI, 8 DRAF (tingkat akar) |
| Teks Arab | Tanzil Uthmani v1.1, SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` |
| Terjemahan | Indonesia: Bimas Kemenag, atribusi Edisi Penyempurnaan 2019 (DRAF); Inggris: Saheeh International |
| Transliterasi | SKB 1987 (bacaan langsung Bimas, DRAF sampai cetakan) |
| Kumulatif Juz 1 | 1.810 token s.d. 2:105 |
| Tanggal dossier | 2026-11-30 |

## §2 — Standar edisi

- **Teks Arab:** Tanzil Project, *Tanzil Quran Text (Uthmani, Version 1.1)*, CC BY 3.0. Berkas: `hidden_files/tanzil/quran-uthmani-txt2.txt`. Wajib dicek byte-per-byte terhadap berkas asli sebelum masuk prototipe; jangan normalisasi encoding; jangan salin ortografi Bimas yang disederhanakan ke kolom Arab.
- **Terjemahan Indonesia:** Bimas Islam Kemenag, *Al-Qur'an dan Terjemahannya: Edisi Penyempurnaan 2019* (LPMQ). Dibaca langsung dari laman Bimas sesi ini (`bimasislam.kemenag.go.id/al-quran/al-baqarah`, curl HTTP 200, 1.081.605 byte — ukuran sama persis dengan salinan yang dipakai dossier 2:31–35 s.d. 2:96–100). Label "Edisi Penyempurnaan 2019" tetap tidak tampak eksplisit pada laman (0 kemunculan string "2019", "Penyempurnaan", "LPMQ") — atribusi edisi tetap DRAF (D-01).
- **Terjemahan Inggris:** Saheeh International (Quran.com API v4, resource 20; ejaan "Saheeh" dan edisinya masih DRAF).
- **Transliterasi:** SKB 1987 Kemenag, satu sistem; §3 memakai bacaan langsung Bimas (DRAF sampai cetakan).
- **Morfologi:** Quranic Arabic Corpus Leeds (QAC), halaman `wordmorphology.jsp` (rute yang benar; `morphology.jsp` salah), disilang-cek dengan Bayna.co dan Quran.com. Status per akar/lema: TERVALIDASI atau DRAF.
- **Tafsir:** Hamka *Tafsir Al-Azhar*, Quraish Shihab *Tafsir Al-Mishbah*, Kemenag *Al-Qur'an dan Tafsirnya* (tahlili acuan utama; ringkas dinyatakan terpisah). Ringkas dengan kata-kata sendiri; nomor halaman yang belum terverifikasi dari cetakan = DRAF. Uraian yang kosong TIDAK BOLEH diisi dari tafsir lain.
- **Qiraat dan rasm:** qiraat selain Hafs seluruhnya DRAF; tanpa tabel varian dari ingatan/agregator; hanya daftar lokus wajib-periksa (§6). Rasm Utsmani vs imla'i belum diputuskan satu standar.

## §3 — Teks per ayat

Kolom Arab (Tanzil) adalah teks otoritatif — disisipkan dari berkas terverifikasi (bukan diketik ulang). Kolom Arab (Bimas) adalah saksi ortografi kedua — bukan teks Utsmani Tanzil, tidak boleh disalin ke kolom Arab. Sisipan dalam kurung pada terjemahan 2019 adalah **tafsir/penjelas, bukan terjemahan harfiah**. Angka "32"/"33" yang menempel pada terjemahan 2:102/2:104 adalah tombol rujukan catatan kaki Bimas yang terrender sebagai angka — bukan bagian kalimat terjemahan.

### §3.1 — QS 2:101

- **Arab (Tanzil Uthmani v1.1, 189 karakter):** وَلَمَّا جَآءَهُمْ رَسُولٌ مِّنْ عِندِ ٱللَّهِ مُصَدِّقٌ لِّمَا مَعَهُمْ نَبَذَ فَرِيقٌ مِّنَ ٱلَّذِينَ أُوتُوا۟ ٱلْكِتَٰبَ كِتَٰبَ ٱللَّهِ وَرَآءَ ظُهُورِهِمْ كَأَنَّهُمْ لَا يَعْلَمُونَ
- **Arab (Bimas, baca langsung):** وَلَمَّا جَاۤءَهُمْ رَسُوْلٌ مِّنْ عِنْدِ اللّٰهِ مُصَدِّقٌ لِّمَا مَعَهُمْ نَبَذَ فَرِيْقٌ مِّنَ الَّذِيْنَ اُوْتُوا الْكِتٰبَۙ كِتٰبَ اللّٰهِ وَرَاۤءَ ظُهُوْرِهِمْ كَاَنَّهُمْ لَا يَعْلَمُوْنَۖ
- **Transliterasi (Bimas, SKB 1987):** Wa lammā jā'ahum rasūlum min 'indillāhi muṣaddiqul limā ma'ahum nabaża farīqum minal-lażīna ūtul-kitāb(a), kitāballāhi warā'a ẓuhūrihim ka'annahum lā ya'lamūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Setelah datang kepada mereka Rasul (Nabi Muhammad) dari Allah yang membenarkan apa yang ada pada mereka, sebagian orang yang diberi Kitab (Taurat) melemparkan Kitab Allah itu ke belakang punggung (tidak menggubrisnya) seakan-akan mereka tidak tahu.
- **Terjemahan Inggris (Saheeh International):** And when a messenger from Allāh came to them confirming that which was with them, a party of those who had been given the Scripture threw the Scripture of Allāh [i.e., the Torah] behind their backs as if they did not know [what it contained].
- **Waqf (Tanzil):** tidak ada waqf pada ayat ini. **Bimas:** ۙ U+06D9 (menempel sesudah *al-kitāb* pertama) dan ۖ U+06D6 (menempel pada token akhir *ya'lamūn*) — **berbeda**.
- **Catatan:** 22 token. Sisipan kurung 2019: "(Nabi Muhammad)", "(Taurat)", "(tidak menggubrisnya)". Bimas menulis maddah pada *jā'ahum* dan *warā'a* dengan maddah kecil U+06E4, sedangkan Tanzil memakai maddah U+0653; Bimas menulis *ūtū* tanpa nol kecil U+06DF sesudah wāw, sedangkan Tanzil "أُوتُوا۟".

### §3.2 — QS 2:102

- **Arab (Tanzil Uthmani v1.1, 672 karakter):** وَٱتَّبَعُوا۟ مَا تَتْلُوا۟ ٱلشَّيَٰطِينُ عَلَىٰ مُلْكِ سُلَيْمَٰنَ ۖ وَمَا كَفَرَ سُلَيْمَٰنُ وَلَٰكِنَّ ٱلشَّيَٰطِينَ كَفَرُوا۟ يُعَلِّمُونَ ٱلنَّاسَ ٱلسِّحْرَ وَمَآ أُنزِلَ عَلَى ٱلْمَلَكَيْنِ بِبَابِلَ هَٰرُوتَ وَمَٰرُوتَ ۚ وَمَا يُعَلِّمَانِ مِنْ أَحَدٍ حَتَّىٰ يَقُولَآ إِنَّمَا نَحْنُ فِتْنَةٌ فَلَا تَكْفُرْ ۖ فَيَتَعَلَّمُونَ مِنْهُمَا مَا يُفَرِّقُونَ بِهِۦ بَيْنَ ٱلْمَرْءِ وَزَوْجِهِۦ ۚ وَمَا هُم بِضَآرِّينَ بِهِۦ مِنْ أَحَدٍ إِلَّا بِإِذْنِ ٱللَّهِ ۚ وَيَتَعَلَّمُونَ مَا يَضُرُّهُمْ وَلَا يَنفَعُهُمْ ۚ وَلَقَدْ عَلِمُوا۟ لَمَنِ ٱشْتَرَىٰهُ مَا لَهُۥ فِى ٱلْـَٔاخِرَةِ مِنْ خَلَٰقٍ ۚ وَلَبِئْسَ مَا شَرَوْا۟ بِهِۦٓ أَنفُسَهُمْ ۚ لَوْ كَانُوا۟ يَعْلَمُونَ
- **Arab (Bimas, baca langsung):** وَاتَّبَعُوْا مَا تَتْلُوا الشَّيٰطِيْنُ عَلٰى مُلْكِ سُلَيْمٰنَ ۚ وَمَا كَفَرَ سُلَيْمٰنُ وَلٰكِنَّ الشَّيٰطِيْنَ كَفَرُوْا يُعَلِّمُوْنَ النَّاسَ السِّحْرَ وَمَآ اُنْزِلَ عَلَى الْمَلَكَيْنِ بِبَابِلَ هَارُوْتَ وَمَارُوْتَ ۗ وَمَا يُعَلِّمٰنِ مِنْ اَحَدٍ حَتّٰى يَقُوْلَآ اِنَّمَا نَحْنُ فِتْنَةٌ فَلَا تَكْفُرْ ۗ فَيَتَعَلَّمُوْنَ مِنْهُمَا مَا يُفَرِّقُوْنَ بِهٖ بَيْنَ الْمَرْءِ وَزَوْجِهٖ ۗ وَمَا هُمْ بِضَاۤرِّيْنَ بِهٖ مِنْ اَحَدٍ اِلَّا بِاِذْنِ اللّٰهِ ۗ وَيَتَعَلَّمُوْنَ مَا يَضُرُّهُمْ وَلَا يَنْفَعُهُمْ ۗ وَلَقَدْ عَلِمُوْا لَمَنِ اشْتَرٰىهُ مَا لَهٗ فِى الْاٰخِرَةِ مِنْ خَلَاقٍ ۗ وَلَبِئْسَ مَاشَرَوْا بِهٖٓ اَنْفُسَهُمْ ۗ لَوْ كَانُوْا يَعْلَمُوْنَ
- **Transliterasi (Bimas, SKB 1987):** Wattaba'ū mā tatlusy-syayāṭīnu 'alā mulki sulaimān(a), wa mā kafara sulaimānu wa lākinnnasy-syayāṭīna kafarū yu'allimūnan-nāsas siḥr(a), wa mā unzila 'alal-malakaini bibābila hārūta wa mārūt(a), wa mā yu'allimāni min aḥadin ḥattā yaqūlā innamā naḥnu fitnatun falā takfur, fayata'allamūna minhumā mā yufarriqūna bihī bainal-mar'i wa zaujih(ī), wa mā hum biḍarrīna bihī min aḥadin illā bi'iżnillāh(i), wa yata'allamūna mā yaḍurruhum wa lā yanfa'uhum, wa laqad 'alimū lamanisytarāhu mā lahū fil-ākhirati min khalāq(in), wa labi'sa mā syarau bihī anfusahum, lau kānū ya'lamūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Mereka mengikuti apa yang dibaca oleh setan-setan pada masa Kerajaan Sulaiman. Sulaiman itu tidak kufur, tetapi setan-setan itulah yang kufur. Mereka mengajarkan sihir kepada manusia dan apa yang diturunkan kepada dua malaikat di negeri Babilonia, yaitu Harut dan Marut. Padahal, keduanya tidak mengajarkan sesuatu kepada seseorang sebelum mengatakan, "Sesungguhnya kami hanyalah fitnah (cobaan bagimu) 32 oleh sebab itu janganlah kufur!" Maka, mereka mempelajari dari keduanya (malaikat itu) apa yang (dapat) memisahkan antara seorang (suami) dan istrinya. Mereka tidak akan dapat mencelakakan seseorang dengan (sihir)-nya, kecuali dengan izin Allah. Mereka mempelajari sesuatu yang mencelakakan dan tidak memberi manfaat kepada mereka. Sungguh, mereka benar-benar sudah mengetahui bahwa siapa yang membeli (menggunakan sihir) itu niscaya tidak akan mendapat keuntungan di akhirat. Sungguh, buruk sekali perbuatan mereka yang menjual dirinya dengan sihir jika mereka mengetahui(-nya).
- **Terjemahan Inggris (Saheeh International):** And they followed [instead] what the devils had recited during the reign of Solomon. It was not Solomon who disbelieved, but the devils disbelieved, teaching people magic and that which was revealed to the two angels at Babylon, Hārūt and Mārūt. But they [i.e., the two angels] do not teach anyone unless they say, "We are a trial, so do not disbelieve [by practicing magic]." And [yet] they learn from them that by which they cause separation between a man and his wife. But they do not harm anyone through it except by permission of Allāh. And they [i.e., people] learn what harms them and does not benefit them. But they [i.e., the Children of Israel] certainly knew that whoever purchased it [i.e., magic] would not have in the Hereafter any share. And wretched is that for which they sold themselves, if they only knew.
- **Waqf (Tanzil):** ۖ ×2 + ۚ ×6 = 8, semuanya token mandiri (sesudah *Sulaymān*, *Mārūt*, *takfur*, *zawjihī*, *bi-idhni Allāh*, *yanfa'uhum*, *khalāq*, *anfusahum*). **Bimas:** 8 token mandiri pada posisi kata yang sama — ۚ ×1 (sesudah *Sulaymān*) + ۗ ×7 — **tanda berbeda pada 7 dari 8 posisi** (hanya ۚ sesudah *Sulaymān* yang sama); posisi kata sama persis.
- **Catatan kaki Kemenag 2019 no. 32** (pada kata *fitnah*): "Dalam Al-Qur'an, kata fitnah digunakan untuk menyatakan sejumlah makna sesuai dengan konteksnya, seperti 'ujian', 'cobaan', 'azab', 'menghalangi kebenaran', dan 'mengusir orang dari kampung halamannya'." — nomor dan lokus terverifikasi dari laman Bimas; isi dari cermin, DRAF (D-02).
- **Catatan:** 74 token — **ayat terpanjang Juz 1 sejauh ini** (melampaui 2:61, 59 token). Satu-satunya ayat rentang ini yang memakai tatweel pada Tanzil (1×, *al-ākhirati*). Sisipan kurung 2019: "(cobaan bagimu)", "(malaikat itu)", "(dapat)", "(suami)", "(sihir)", "(menggunakan sihir)". Transliterasi Bimas menulis *wa-lākinna* sebagai "wa lākinnna" (tiga nūn) dan *mā sharaw* sebagai "mā syarau" — dicatat apa adanya, jangan dinormalisasi. Bimas menulis *mā sharaw* tersambung ("مَاشَرَوْا") sebagai satu token, bukan dua.

### §3.3 — QS 2:103

- **Arab (Tanzil Uthmani v1.1, 108 karakter):** وَلَوْ أَنَّهُمْ ءَامَنُوا۟ وَٱتَّقَوْا۟ لَمَثُوبَةٌ مِّنْ عِندِ ٱللَّهِ خَيْرٌ ۖ لَّوْ كَانُوا۟ يَعْلَمُونَ
- **Arab (Bimas, baca langsung):** وَلَوْ اَنَّهُمْ اٰمَنُوْا وَاتَّقَوْا لَمَثُوْبَةٌ مِّنْ عِنْدِ اللّٰهِ خَيْرٌ ۗ لَوْ كَانُوْا يَعْلَمُوْنَ ࣖ
- **Transliterasi (Bimas, SKB 1987):** Wa lau annahum āmanū wattaqau lamaṡūbatum min 'indillāhi khair(un), lau kānū ya'lamūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Seandainya mereka benar-benar beriman dan bertakwa, pahala dari Allah pasti lebih baik, seandainya mereka mengetahui(-nya).
- **Terjemahan Inggris (Saheeh International):** And if they had believed and feared Allāh, then the reward from Allāh would have been [far] better, if they only knew.
- **Waqf (Tanzil):** ۖ ×1 (token mandiri sesudah *khayrun*). **Bimas:** ۗ ×1 (token mandiri sesudah *khayrun*, posisi sama, tanda berbeda) **plus 'ain kecil U+08D6 sebagai token mandiri di akhir ayat** — penanda tutup rukuk 13.
- **Catatan:** 12 token. Ayat penutup rukuk 13. Tidak ada sisipan kurung pada 2019 ayat ini kecuali "(-nya)" pada "mengetahui(-nya)". Tanda di akhir Arab Bimas di atas adalah 'ain kecil (penanda rukuk), bukan tanda waqf.

### §3.4 — QS 2:104

- **Arab (Tanzil Uthmani v1.1, 126 karakter):** يَٰٓأَيُّهَا ٱلَّذِينَ ءَامَنُوا۟ لَا تَقُولُوا۟ رَٰعِنَا وَقُولُوا۟ ٱنظُرْنَا وَٱسْمَعُوا۟ ۗ وَلِلْكَٰفِرِينَ عَذَابٌ أَلِيمٌ
- **Arab (Bimas, baca langsung):** يٰٓاَيُّهَا الَّذِيْنَ اٰمَنُوْا لَا تَقُوْلُوْا رَاعِنَا وَقُوْلُوا انْظُرْنَا وَاسْمَعُوْا وَلِلْكٰفِرِيْنَ عَذَابٌ اَلِيْمٌ
- **Transliterasi (Bimas, SKB 1987):** Yā ayyuhal-lażīna āmanū lā taqūlū rā'inā wa qūlunẓurnā wasma'ū wa lil-kāfirīna 'ażābun alīm(un).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Wahai orang-orang yang beriman, janganlah kamu katakan, "Rā'inā." Akan tetapi, katakanlah, "Unẓurnā" 33 dan dengarkanlah. Orang-orang kafir akan mendapat azab yang pedih.
- **Terjemahan Inggris (Saheeh International):** O you who have believed, say not [to Allāh's Messenger], "Rāʿinā" but say, "Unẓurnā" and listen. And for the disbelievers is a painful punishment.
- **Waqf (Tanzil):** ۗ ×1 (token mandiri sesudah *wasma'ū*). **Bimas: tidak ada waqf sama sekali** pada ayat ini — **berbeda**.
- **Catatan kaki Kemenag 2019 no. 33** (pada kata *Unẓurnā*): "*Rā'inā* berarti 'perhatikanlah kami'. Akan tetapi, orang Yahudi memelesetkan ucapannya sehingga menjadi '*ru'ūnah*' yang berarti 'bodoh sekali' sebagai ejekan kepada Rasulullah. Oleh karena itu, Allah Swt. menyuruh para sahabat untuk memakai kata *unẓurnā* sebagai ganti kata *rā'inā* karena keduanya mempunyai makna yang sama." — nomor dan lokus terverifikasi dari laman Bimas; isi dari cermin, DRAF (D-02).
- **Catatan:** 12 token. Ayat pembuka rukuk 14. Bimas menulis *rā'inā* tanpa dagger alif ("رَاعِنَا") sedangkan Tanzil "رَٰعِنَا". Struktur 2019: titik sesudah "Rā'inā." di dalam tanda kutip, lalu "Akan tetapi, katakanlah, …" — dicatat apa adanya.

### §3.5 — QS 2:105

- **Arab (Tanzil Uthmani v1.1, 215 karakter):** مَّا يَوَدُّ ٱلَّذِينَ كَفَرُوا۟ مِنْ أَهْلِ ٱلْكِتَٰبِ وَلَا ٱلْمُشْرِكِينَ أَن يُنَزَّلَ عَلَيْكُم مِّنْ خَيْرٍ مِّن رَّبِّكُمْ ۗ وَٱللَّهُ يَخْتَصُّ بِرَحْمَتِهِۦ مَن يَشَآءُ ۚ وَٱللَّهُ ذُو ٱلْفَضْلِ ٱلْعَظِيمِ
- **Arab (Bimas, baca langsung):** مَا يَوَدُّ الَّذِيْنَ كَفَرُوْا مِنْ اَهْلِ الْكِتٰبِ وَلَا الْمُشْرِكِيْنَ اَنْ يُّنَزَّلَ عَلَيْكُمْ مِّنْ خَيْرٍ مِّنْ رَّبِّكُمْ ۗ وَاللّٰهُ يَخْتَصُّ بِرَحْمَتِهٖ مَنْ يَّشَاۤءُ ۗ وَاللّٰهُ ذُو الْفَضْلِ الْعَظِيْمِ
- **Transliterasi (Bimas, SKB 1987):** Mā yawaddul-lażīna kafarū min ahlil-kitābi wa lal-musyrikīna ay yunazzila 'alaikum min khairim mir rabbikum, wallāhu yakhtaṣṣu biraḥmatihī may yasyā'(u), wallāhu żul faḍlil-'aẓīm(i).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Orang-orang kafir dari golongan Ahlulkitab dan orang-orang musyrik tidak menginginkan diturunkannya kepadamu suatu kebaikan dari Tuhanmu. Akan tetapi, secara khusus Allah memberikan rahmat-Nya kepada orang yang Dia kehendaki. Allah pemilik karunia yang besar.
- **Terjemahan Inggris (Saheeh International):** Neither those who disbelieve from the People of the Scripture [i.e., the Jews and Christians] nor the polytheists wish that any good should be sent down to you from your Lord. But Allāh selects for His mercy whom He wills, and Allāh is the possessor of great bounty.
- **Waqf (Tanzil):** ۗ ×1 (sesudah *rabbikum*) + ۚ ×1 (sesudah *yashā'*), keduanya token mandiri. **Bimas:** ۗ ×2 pada kedua posisi yang sama — **posisi sama, tanda kedua berbeda**.
- **Catatan:** 25 token. Tidak ada sisipan kurung pada 2019 ayat ini. Bimas menulis *an yunazzala* dengan syaddah pada yā' ("اَنْ يُّنَزَّلَ") sedangkan Tanzil tanpa syaddah pada yā' itu; Bimas menulis ṣilah yā' pada *bi-raḥmatihī* dengan U+0656 sedangkan Tanzil U+06E6.

### §3.6 — Hitungan token (segmentasi QAC vs Quran.com API v4 vs Tanzil)

| Ayat | QAC (tautan morfologi) | Quran.com `words` (kata saja) | Quran.com `words` (termasuk penanda `end`) | Token spasi mentah Tanzil | Selisih QAC vs Quran.com (kata) |
|---|---|---|---|---|---|
| 2:101 | 22 | 22 | 23 | 22 | 0 |
| 2:102 | 74 | 74 | 75 | 82 | 0 |
| 2:103 | 12 | 12 | 13 | 13 | 0 |
| 2:104 | 12 | 12 | 13 | 13 | 0 |
| 2:105 | 25 | 25 | 26 | 27 | 0 |
| **Total 2:101–105** | **145** | **145** | **150** | **157** | **0** |

**Kumulatif Juz 1 s.d. 2:105: 1.665 + 145 = 1.810 token** (kumulatif s.d. 2:100 = 1.665 menurut dossier 2:96–100; hitung ulang independen koordinator: 22+74+12+12+25 = 145; 1.665+145 = 1.810 — tidak ada selisih).

- **QAC vs Quran.com = 0.** Angka array Quran.com yang lebih besar 1 per ayat hanyalah satu penanda `end` (simbol akhir ayat, `char_type_name: end`) per ayat; setelah penanda itu dikeluarkan, hitungan kata Quran.com sama persis dengan QAC di kelima ayat. Konvensi hitung ulang (dari dossier 2:56–60): Quran.com API menambahkan satu "kata" penanda akhir ayat per ayat — hitungan mentah harus dikurangi 1 per ayat.
- **Token spasi mentah Tanzil vs QAC:** selisihnya sepenuhnya dijelaskan oleh **tanda waqf yang berdiri sebagai token spasi tersendiri** dalam teks Tanzil. 2:102: 82 − 8 tanda waqf (ۖ×2, ۚ×6) = 74. 2:103: 13 − 1 (ۖ) = 12. 2:104: 13 − 1 (ۗ) = 12. 2:105: 27 − 2 (ۗ, ۚ) = 25. 2:101: 22 − 0 = 22. **Tidak ada perbedaan segmentasi kata antara QAC dan Quran.com di rentang ini.**
- **QAC terverifikasi pada rentang ini.** Halaman word-by-word (`corpus.quran.com/wordbyword.jsp`, semua HTTP 200, tanpa 429 sesi validasi): 101 sendiri (22 tautan morfologi); 102+103 berpasangan (74 + 12 tautan; meminta `verse=103` mengembalikan halaman yang sama dengan `verse=102` — paginasi berkelompok, bukan bug); 104 sendiri (12 tautan); 105+106 berpasangan (25 + 19 tautan).
- **Perhatian khusus 2:102 (ayat terpanjang rentang ini, dan terpanjang di Juz 1 sejauh ini — melewati 2:61 yang 59 token dan 2:85 yang 49 token):** 74 token, 672 karakter. Segmentasi QAC bernomor 1–74 tanpa lompatan (tautan morfologi `(2:102:1)` s.d. `(2:102:74)` lengkap). Kata seru `يَٰٓأَيُّهَا` di 2:104 dihitung QAC sebagai **satu** token (lokasi 2:104:1), konsisten dengan hitungan spasi-minus-waqf. Tidak ditemukan pemisahan prefiks `wa-/fa-/bi-/li-` menjadi token tersendiri di rentang ini. *wa-laqad* (2:102:57) satu token; *wa-lammā* (2:101:1) satu token; *ka-annahum* (2:101:20) satu token; *wa-lākinna* (2:102:11) satu token; *lamani* (2:102:59) satu token (lām tawqīd + *man* syarat); *wa-labiʾsa* (2:102:67) satu token.
- **Bayna.co belum terverifikasi:** `bayna.co/2/101` dan `bayna.co/2/102` keduanya 404 (pola sama seperti 2:81–100).

### §3.7 — Encoding (dihitung programatis dari berkas Tanzil)

| Tanda | 2:101 | 2:102 | 2:103 | 2:104 | 2:105 | Total |
|---|---|---|---|---|---|---|
| Tatweel U+0640 | 0 | 1 | 0 | 0 | 0 | **1** |
| Dagger alif U+0670 | 2 | 11 | 0 | 3 | 1 | **17** |
| Alif waslah U+0671 | 4 | 10 | 2 | 3 | 7 | **26** |
| Maddah U+0653 | 2 | 4 | 0 | 1 | 1 | **8** |
| Hamzah atas U+0654 | 0 | 1 | 0 | 0 | 0 | **1** |
| Nol kecil U+06DF | 1 | 6 | 3 | 4 | 1 | **15** |
| Ṣilah yā' kecil U+06E6 | 0 | 4 | 0 | 0 | 1 | **5** |
| Ṣilah wāw kecil U+06E5 | 0 | 1 | 0 | 0 | 0 | **1** |
| Alif maqṣūrah U+0649 | 0 | 5 | 0 | 0 | 0 | **5** |
| Waqf ۖ U+06D6 | 0 | 2 | 1 | 0 | 0 | **3** |
| Waqf ۗ U+06D7 | 0 | 0 | 0 | 1 | 1 | **2** |
| Waqf ۚ U+06DA | 0 | 6 | 0 | 0 | 1 | **7** |

- **Tatweel 1×** — hanya 2:102 *al-ākhirati* (`ٱلْـَٔاخِرَةِ`, sekaligus pembawa hamzah atas U+0654). Deret antar-rentang (16 rentang, 2:26–30 s.d. 2:101–105) kini **0/4/1/1/1/0/0/5/0/1/0/1/1/1/0/1**. Jangan generalisasi "Tanzil selalu memakai tatweel pada *al-kitāb* / *al-shayāṭīn* / *al-malā'ikah*" — pada rentang ini Tanzil menulis *al-kitāb* (2:101 ×2, 2:105 ×1), *al-shayāṭīn* (2:102 ×2), dan *al-mushrikīn* tanpa tatweel, sementara Quran.com menambahkannya.
- **Dagger alif 17** — lokus: 2:101 *al-kitāb* ×2; 2:102 *al-shayāṭīn* ×2, *ʿalā*, *Sulaymān* ×2, *wa-lākinna*, *Hārūt*, *wa-Mārūt*, *ḥattā*, *ishtarāhu*, *khalāq*; 2:103 0×; 2:104 *yā-ayyuhā*, *rāʿinā*, *lil-kāfirīn*; 2:105 *al-kitāb*.
- **Nol kecil U+06DF 15×** — semuanya alif zaidah sesudah wāw jamak (alif fāriqah): 2:101 *ūtū*; 2:102 *ittabaʿū, tatlū, kafarū, ʿalimū, sharaw, kānū*; 2:103 *āmanū, ittaqaw, kānū*; 2:104 *āmanū, taqūlū, wa-qūlū, wasmaʿū*; 2:105 *kafarū*.
- **Ṣilah yā' U+06E6 5×:** 2:102 *bihī* ×3, *wa-zawjihī*; 2:105 *bi-raḥmatihī*. **Ṣilah wāw U+06E5 1×:** 2:102 *lahū*.
- **Alif maqṣūrah U+0649 5×** — semuanya pada 2:102: *ʿalā* ×2, *ḥattā*, *ishtarāhu*, *fī*.
- **Waqf Tanzil total 12** (ۖ ×3, ۗ ×2, ۚ ×7) — semuanya token mandiri. **Tidak ada** di rentang ini: U+06D8 (mīm/lāzim), U+06D9 (lā), U+06DB (mu'anaqah), U+06DC/U+08F0 (tanwin terbuka), saktah, sajdah, rub' ۞ U+06DE, 'ain kecil U+08D6 pada Tanzil (penanda rukuk hanya ada pada Bimas).
- **Quran.com `text_uthmani` vs Tanzil:** identik byte-per-byte hanya pada 2:103 (**1/5**). Panjang karakter: 2:101 Tanzil 189 vs Quran.com 191; 2:102 672 vs 680; 2:103 108 vs 108; 2:104 126 vs 128; 2:105 215 vs 216. Selisih seluruhnya berupa sisipan tatweel Quran.com: 2:101 +2 (*al-kitāb* ×2); 2:102 +8 (*al-shayāṭīn* ×2, *Sulaymān* ×2, *wa-lākinna*, *Hārūt*, *wa-Mārūt*, *khalāq*); 2:104 +2 (*yā-ayyuhā*, *lil-kāfirīn*); 2:105 +1 (*al-kitāb*). Total **+13 tatweel**. Bukti: sesudah menghapus U+0640 dari kedua teks, kelima ayat identik (5/5). Jangan salin tatweel Quran.com ke kolom Arab; kolom Arab otoritatif tetap Tanzil (D-44).
- **AlQuranCloud `quran-uthmani` vs Tanzil:** berbeda pada **5/5 ayat** — seluruhnya penambahan mīm kecil, pola sistematis: 2:101 +U+06ED ×3 (sesudah *rasūlun*, *muṣaddiqun*, *farīqun* — ketiganya tanwin ḍammah sebelum kata berikutnya); 2:102 +U+06ED ×1 (sesudah *fitnatun*, sebelum *fa-lā*), penggantian `ـٔ` → `ء` pada *al-ākhirati* (tatweel Tanzil dihapus, hamzah ditulis tanpa tatweel), +U+06E2 ×1 (sesudah *khalāqin*, sebelum ۚ); 2:103 +U+06ED ×2 (sesudah *lamathūbatun* dan *khayrun*); 2:104 +U+06ED ×1 (di akhir ayat, sesudah *alīm*); 2:105 +U+06E2 ×1 (sesudah *khayrin*, sebelum *min* — iqlab). Panjang karakter: 2:101 192 vs 189; 2:102 673 vs 672; 2:103 110 vs 108; 2:104 127 vs 126; 2:105 216 vs 215. Jangan pakai AlQuranCloud sebagai saksi teks Arab (D-45).
- **Ortografi Bimas vs Tanzil (pemetaan dari pembacaan laman Bimas sesi ini, belum kata-per-kata penuh — D-48):** maddah kecil U+06E4 pada *jā'ahum*, *warā'a* (2:101) menggantikan maddah U+0653 Tanzil; *ūtū* tanpa nol kecil (2:101); *mā sharaw* tersambung "مَاشَرَوْا" (2:102); *rāʿinā* tanpa dagger alif (2:104); syaddah pada yā' sesudah tanwin pada *an yunazzala* (2:105); ṣilah ditulis U+0656/U+0657 (Bimas memakai U+0656/U+0657 untuk lokus ṣilah; Tanzil U+06E6/U+06E5).

### §3.8 — Waqf: Tanzil vs Bimas (per ayat)

Arti tanda: ۖ U+06D6 — *ṣalā* (boleh berhenti, melanjutkan lebih utama). ۗ U+06D7 — *qalā* (boleh melanjutkan, berhenti lebih utama). ۚ U+06DA — *jīm* (waqf jā'iz: berhenti atau lanjut sama baik). ۙ U+06D9 — *lā* (*lā waqfa*: jangan berhenti). ۘ U+06D8 — *mīm* (waqf lāzim: harus berhenti; tidak muncul di rentang ini).

| Ayat | Tanzil | Bimas | Putusan |
|---|---|---|---|
| 2:101 | — (0) | ۙ sesudah *al-kitāb* (menempel); ۖ pada *ya'lamūn* (menempel) | **Berbeda** (0 vs 2) |
| 2:102 | 8 token mandiri: ۖ sesudah *Sulaymān*; ۚ sesudah *Mārūt*; ۖ sesudah *takfur*; ۚ sesudah *zawjihī*; ۚ sesudah *bi-idhni Allāh*; ۚ sesudah *yanfa'uhum*; ۚ sesudah *khalāq*; ۚ sesudah *anfusahum* | 8 token mandiri pada posisi kata yang sama: ۚ sesudah *Sulaymān*; ۗ ×7 sesudah *Mārūt*, *takfur*, *zawjihī*, *bi-idhni Allāh*, *yanfa'uhum*, *khalāq*, *anfusahum* | **Berbeda** (tanda berbeda 7/8 posisi; posisi sama) |
| 2:103 | ۖ ×1 token mandiri sesudah *khayrun* | ۗ ×1 token mandiri sesudah *khayrun* + 'ain kecil U+08D6 token mandiri di akhir ayat | **Berbeda** (tanda berbeda; + 'ain) |
| 2:104 | ۗ ×1 token mandiri sesudah *wasma'ū* | — (0) | **Berbeda** (1 vs 0) |
| 2:105 | ۗ ×1 sesudah *rabbikum*; ۚ ×1 sesudah *yashā'* (keduanya mandiri) | ۗ ×2 pada kedua posisi yang sama | **Berbeda** (tanda kedua berbeda) |

**Waqf berbeda pada 5 dari 5 ayat — terbanyak sejauh ini** (sebelumnya maks. 3/5 pada 2:96–100). Pola: Bimas memakai ۗ (U+06D7) di hampir semua posisi tengah-ayat pada 2:102–103–105, sementara Tanzil memakai ۚ (U+06DA) dan ۖ (U+06D6); pada 2:101 Bimas menambah dua tanda yang tidak ada pada Tanzil (termasuk ۙ U+06D9 yang tidak muncul pada Tanzil rentang ini sama sekali); pada 2:104 Bimas tidak memakai waqf sama sekali. Tanda waqf Bimas menempel pada token kata (kecuali yang memang mandiri pada 2:102–103), sedangkan Tanzil selalu token mandiri pada rentang ini. Dampak prototipe: kolom waqf tidak boleh disalin dari satu sumber ke sumber lain; tampilkan per sumber (D-05).

### §3.9 — Perbandingan redaksi: 2019 vs pra-2019 vs Quran.com resource 33

Resource 33 (Quran.com API v4, "Indonesian Ministry of Religious Affairs") diperlakukan sebagai **redaksi ketiga**, bukan saksi 2019 dan bukan redaksi lama (D-16).

**Redaksi lama (pra-2019)** — AlQuranCloud `id.indonesian`, diambil langsung 2026-11-30 (HTTP 200 per ayat):

- 2:101: "Dan setelah datang kepada mereka seorang Rasul dari sisi Allah yang membenarkan apa (kitab) yang ada pada mereka, sebahagian dari orang-orang yang diberi kitab (Taurat) melemparkan kitab Allah ke belakang (punggung)nya, seolah-olah mereka tidak mengetahui (bahwa itu adalah kitab Allah)."
- 2:102: "Dan mereka mengikuti apa yang dibaca oleh syaitan-syaitan pada masa kerajaan Sulaiman (dan mereka mengatakan bahwa Sulaiman itu mengerjakan sihir), padahal Sulaiman tidak kafir (tidak mengerjakan sihir), hanya syaitan-syaitan lah yang kafir (mengerjakan sihir). Mereka mengajarkan sihir kepada manusia dan apa yang diturunkan kepada dua orang malaikat di negeri Babil yaitu Harut dan Marut, sedang keduanya tidak mengajarkan (sesuatu) kepada seorangpun sebelum mengatakan: 'Sesungguhnya kami hanya cobaan (bagimu), sebab itu janganlah kamu kafir'. Maka mereka mempelajari dari kedua malaikat itu apa yang dengan sihir itu, mereka dapat menceraikan antara seorang (suami) dengan isterinya. Dan mereka itu (ahli sihir) tidak memberi mudharat dengan sihirnya kepada seorangpun, kecuali dengan izin Allah. Dan mereka mempelajari sesuatu yang tidak memberi mudharat kepadanya dan tidak memberi manfaat. Demi, sesungguhnya mereka telah meyakini bahwa barangsiapa yang menukarnya (kitab Allah) dengan sihir itu, tiadalah baginya keuntungan di akhirat, dan amat jahatlah perbuatan mereka menjual dirinya dengan sihir, kalau mereka mengetahui."
- 2:103: "Sesungguhnya kalau mereka beriman dan bertakwa, (niscaya mereka akan mendapat pahala), dan sesungguhnya pahala dari sisi Allah adalah lebih baik, kalau mereka mengetahui."
- 2:104: "Hai orang-orang yang beriman, janganlah kamu katakan (kepada Muhammad): 'Raa'ina', tetapi katakanlah: 'Unzhurna', dan 'dengarlah'. Dan bagi orang-orang yang kafir siksaan yang pedih."
- 2:105: "Orang-orang kafir dari Ahli Kitab dan orang-orang musyrik tiada menginginkan diturunkannya sesuatu kebaikan kepadamu dari Tuhanmu. Dan Allah menentukan siapa yang dikehendaki-Nya (untuk diberi) rahmat-Nya (kenabian); dan Allah mempunyai karunia yang besar."

**2019 vs redaksi lama (diagnostik):** "seorang Rasul dari sisi Allah" → "Rasul (Nabi Muhammad) dari Allah", "sebahagian" → "sebagian", "seolah-olah mereka tidak mengetahui (bahwa itu adalah kitab Allah)" → "seakan-akan mereka tidak tahu" + sisipan "(tidak menggubrisnya)" (2:101); kalimat panjang berkurung redaksi lama dirombak menjadi kalimat-kalimat pendek 2019 — "pada masa kerajaan Sulaiman" → "pada masa Kerajaan Sulaiman", "negeri Babil" → "negeri Babilonia, yaitu Harut dan Marut", "menceraikan" → "memisahkan", "Demi, sesungguhnya mereka telah meyakini" → "Sungguh, mereka benar-benar sudah mengetahui" (2:102); "Sesungguhnya kalau mereka beriman dan bertakwa, (niscaya mereka akan mendapat pahala), dan sesungguhnya pahala dari sisi Allah adalah lebih baik, kalau mereka mengetahui" → "Seandainya mereka benar-benar beriman dan bertakwa, pahala dari Allah pasti lebih baik, seandainya mereka mengetahui(-nya)" (2:103); "Hai orang-orang yang beriman" → "Wahai orang-orang yang beriman", "(kepada Muhammad)" hilang, "dan 'dengarlah'" → "dan dengarkanlah", "Dan bagi orang-orang yang kafir siksaan yang pedih" → "Orang-orang kafir akan mendapat azab yang pedih" (2:104); "tiada menginginkan" → "tidak menginginkan", "Dan Allah menentukan siapa yang dikehendaki-Nya (untuk diberi) rahmat-Nya (kenabian); dan Allah mempunyai karunia yang besar" → "Akan tetapi, secara khusus Allah memberikan rahmat-Nya kepada orang yang Dia kehendaki. Allah pemilik karunia yang besar" (2:105). Ejaan lama yang hilang pada 2019: "sebahagian", "syaitan", "Babil", "seorangpun", "menceraikan", "mudharat", "Raa'ina", "Unzhurna".

**2019 vs resource 33 (diagnostik):** 2:101 — "Setelah datang" (2019) vs "Dan setelah datang" (res 33), "(Nabi Muhammad)" vs "(Muhammad)", "sebagian orang yang diberi Kitab" vs "sebagian dari orang-orang yang diberi Kitab", "ke belakang punggung (tidak menggubrisnya)" vs "ke belakang (punggung)". 2:102 — "Padahal, keduanya tidak mengajarkan sesuatu kepada seseorang sebelum mengatakan" vs "Padahal keduanya tidak mengajarkan sesuatu kepada seseorang sebelum mengatakan" (tanpa koma sesudah "Padahal"), "fitnah (cobaan bagimu)" vs "cobaan (bagimu)" (tanpa "fitnah"), "Maka, mereka mempelajari" vs "Maka mereka mempelajari", "seorang (suami) dan istrinya" vs "seorang (suami) dengan isterinya", "Mereka tidak akan dapat mencelakakan seseorang dengan (sihir)-nya" vs "Mereka tidak akan dapat mencelakakan seseorang dengan sihirnya", "Sungguh, mereka benar-benar sudah mengetahui" vs "Dan sungguh, mereka sudah tahu", "jika mereka mengetahui(-nya)" vs "sekiranya mereka tahu". 2:103 — "Seandainya mereka benar-benar beriman dan bertakwa" vs "Dan jika mereka beriman dan bertakwa", "seandainya mereka mengetahui(-nya)" vs "sekiranya mereka tahu". 2:104 — "janganlah kamu katakan, 'Rā'inā.' Akan tetapi, katakanlah, 'Unẓurnā'" vs "Janganlah kamu katakan, Rā'inā, tetapi katakanlah, 'Unẓurnā,'", "dan dengarkanlah. Orang-orang kafir akan mendapat azab yang pedih." vs "dan 'dengarkanlah. Dan orang-orang kafir akan mendapat azab yang pedih." (tanda kutip buka sebelum "dengarkanlah" tanpa kutip tutup — dicatat apa adanya, D-17). 2:105 — "Orang-orang kafir dari golongan Ahlulkitab" vs "Orang-orang yang kafir dari Ahli Kitab", "Akan tetapi, secara khusus Allah memberikan rahmat-Nya" vs "Tetapi secara khusus Allah memberikan rahmat-Nya", "Allah pemilik karunia yang besar." vs "Dan Allah pemilik karunia yang besar."

**Catatan kaki Kemenag 2019:** laman Bimas memuat tombol "Catatan Kaki #32" di dalam blok `ayat-102` (menempel pada frasa "fitnah (cobaan bagimu)") dan "Catatan Kaki #33" di dalam blok `ayat-104` (menempel pada "Unẓurnā"). Penomoran Al-Baqarah di laman Bimas: #4 (2:1) … #31 (2:67), lalu **#32 (2:102), #33 (2:104)** — tidak ada catatan kaki pada 2:68–101 dan tidak ada pada 2:101, 2:103, 2:105. **Isi catatan kaki Bimas tidak termuat di HTML laman** — tombol hanya memuat nomor, tanpa teks; isi no. 32 dan no. 33 di §3.2/§3.4 di atas berasal dari cermin dan tetap DRAF (D-02). Resource 33 membawa penanda catatan kaki pada 2:102 dan 2:104; semua endpoint footnotes Quran.com mengembalikan 404 (195962, 195963, 134994, dan 134993 pada 2:96) — hubungan penanda res 33 dengan catatan kaki Bimas no. 32/33 belum dapat diputuskan (D-47).

**Terjemahan Inggris — Saheeh International (AlQuranCloud `en.sahih` vs Quran.com resource 20):** identik kata-per-kata pada 2:103 dan 2:105 (selain macron "Allāh" pada resource 20 vs "Allah" pada AlQuranCloud). Berbeda penyajian pada 3 ayat: 2:101 — resource 20 memakai "Allāh" bermacron (×1), AlQuranCloud "Allah"; 2:102 — resource 20 memakai sisipan penjelas "[i.e., the two angels]", "[i.e., people]", "[i.e., the Children of Israel]", "[i.e., magic]", AlQuranCloud memakai rumusan langsung ("But the two angels do not teach…", "And the people learn…", "But the Children of Israel certainly knew that whoever purchased the magic…"); resource 20 memakai "Hārūt and Mārūt" bermacron, AlQuranCloud "Harut and Marut"; 2:104 — resource 20: "say not [to Allāh's Messenger], 'Rāʿinā' but say, 'Unẓurnā'"; AlQuranCloud: "say not [to Allah 's Messenger], 'Ra'ina' but say, 'Unthurna'" (tanpa macron, "Unthurna" bukan "Unẓurnā", dan spasi sebelum "'s" pada "Allah 's" — dicatat apa adanya). Ejaan "Saheeh" dan edisinya masih DRAF (D-09).

### §3.10 — Paralelisme dan perikop

- **2:100 → 2:101 satu rangkaian naratif, jangan dipotong.** 2:100: "…*kullamā 'āhadū 'ahdan nabażahū farīqun minhum*…" (setiap kali mengikat perjanjian, segolongan mereka melemparkannya). 2:101 mengulang gema leksikal yang sama persis: "*nabaża farīqun mina alladhīna ūtū al-kitāb*" — verba *nabadha* + subjek *farīq* yang sama, kini objeknya Kitab Allah sendiri. Waw pembuka 2:101 (*wa lammā jā'ahum rasūl…*) adalah 'aṭf lanjutan, bukan awal kisah baru. Memotong 2:101 dari 2:100 menghilangkan pasangan *naqḍ al-'ahd → nabż al-kitāb* ini. Hamka membuka uraian 2:101 dengan "Sikap tidak mau percaya ini dijelaskan lagi pada ayat selanjutnya"; Al-Mishbah mengelompokkan 2:101–102 sebagai "dua keburukan" berikutnya; tahlili 2:102 menegaskan "ayat 102 ini tidak lepas dari ayat 101 sebelumnya".
- **Rantai penutup *ya'lamūn* (2:101–103):** 2:101 berakhir "*ka-annahum lā ya'lamūn*", 2:102 berakhir "*law kānū ya'lamūn*", 2:103 berakhir "*law kānū ya'lamūn*" — **dua ayat berturut-turut (2:102 dan 2:103) ditutup frasa yang identik kata-per-kata** (*law kānū ya'lamūn*). Di dalam 2:102 sendiri ada permainan kata 'ilm: "*wa laqad 'alimū*" (mereka sungguh sudah tahu) berhadapan dengan penutup "*law kānū ya'lamūn*" (sekiranya mereka tahu) — tahu-tetapi-tidak-tahu.
- **Jembatan 2:104 → 2:105:** 2:104 ditutup "*wa lil-kāfirīna 'ażābun alīm*" (orang-orang kafir mendapat azab pedih); 2:105 dibuka "*mā yawaddu alladhīna kafarū…*" (orang-orang yang kufur itu tidak menginginkan…) — kata *kafarū/kāfirīn* mengikat kedua ayat; 2:105 menjawab larangan *rā'inā* dengan motifnya (kedengkian Ahli Kitab dan musyrik terhadap kebaikan yang turun kepada kaum mukmin).
- **Peralihan rukuk 13 → 14:** 2:104 membuka peralihan — setelah bantahan panjang atas Bani Israil (2:87–103), ayat ini "berhenti sejenak untuk menasihati kaum muslimin" (Al-Mishbah) — "tuntunan bagi orang yang mukmin sendiri" (Hamka, di bawah judul "Sopan Santun Dengan Rasulullah S.A.W."). Jangan potong tampilan di antara 2:103 dan 2:104 tanpa menandai peralihan perikop ini, dan jangan potong di antara 2:100 dan 2:101.
- **Kaitan ke depan (catatan, bukan tafsir ayat ini):** Al-Mishbah pada 2:106 mengaitkan kembali 2:104 — larangan mengucapkan *rā'inā* dan penggantiannya dengan *unẓurnā* disebut sebagai salah satu bentuk penggantian/pembatalan (*naskh* dalam arti bahasa). Uraian 2:106 milik rentang berikutnya. Cermin afdhalilahi menampilkan ۞ (rub' el-hizb) di awal 2:106, bukan di rentang ini — konsisten dengan `hizbQuarter` 6 yang bertahan sampai 2:105.

### §3.11 — Batas rukuk, rub'/hizb, halaman Mushaf

| Ayat | Quran.com `page_number` | AlQuranCloud `page` | Quran.com `ruku_number` | AlQuranCloud `ruku` | `hizbQuarter` |
|---|---|---|---|---|---|
| 2:101 | 15 | 15 | 13 | 13 | 6 |
| 2:102 | 16 | 16 | 13 | 13 | 6 |
| 2:103 | 16 | 16 | 13 | 13 | 6 |
| 2:104 | 16 | 16 | 14 | 14 | 6 |
| 2:105 | 16 | 16 | 14 | 14 | 6 |

- **Rukuk 13 = 2:97–103 TERKONFIRMASI berakhir di 2:103 — tiga saksi:** (1) 'ain kecil U+08D6 Bimas sebagai token mandiri di akhir ayat 2:103, dibaca langsung dari blok `ayat-103` sesi ini; (2) Quran.com API `ruku_number` = 13 untuk 2:101–103, 14 mulai 2:104; (3) AlQuranCloud `ruku` = 13 untuk 2:103, 14 untuk 2:104 (verifikasi koordinator independen — membatalkan klaim tim validasi bahwa AlQuranCloud tidak memuat data rukuk). **Rukuk 14 mulai 2:104.** Sesuai prediksi dossier 2:96–100 ("batas 2:103/104 untuk dossier berikutnya").
- **Rub' ke-2 hizb 2 berlanjut** pada kelima ayat: Quran.com `rub_el_hizb_number` = 6 untuk 2:101–105 (sama seperti 2:92–100); `hizb_number` = 2; `juz_number` = 1; `manzil_number` = 1. Tidak ada penanda rub'/hizb baru di 2:101–105; tidak ada ۞ U+06DE pada Tanzil; tidak ada sajdah (`sajdah_number` null pada kelima ayat).
- **Halaman Mushaf Madinah: 2:101 hlm. 15; 2:102–105 hlm. 16.** 2:101 menutup hlm. 15 (yang dibuka 2:94); 2:102 membuka hlm. 16. DRAF sampai cek cetak (D-04). Perhatian: nomor halaman Mushaf masih konflik antar sumber pada dossier-dossier sebelumnya — angka di sini hanya dari Quran.com + AlQuranCloud.

## §4 — Anotasi kata

Sumber morfologi utama: Quranic Arabic Corpus Leeds (QAC), halaman word-by-word `corpus.quran.com/wordbyword.jsp?chapter=2&verse=101` s.d. `verse=105` (kelima halaman dibuka sesi ini) dan halaman morfologi per kata `wordmorphology.jsp?location=(2:101:1)` dst (rute yang benar; `morphology.jsp` TIDAK dipakai). Kolom transliterasi pada tabel di bawah memakai gaya QAC, bukan SKB 1987 Bimas — mengikuti konvensi seri (SKB 1987 ada di §3). Kolom Arab mengikuti segmentasi QAC, yang identik 1:1 dengan pisah-spasi berkas Tanzil v1.1 (tanpa token penanda waqf yang berdiri sendiri). Label TERVALIDASI (tingkat token) hanya untuk akar yang halaman morfologi lokus itu benar-benar terbuka sesi ini dan menyatakan akar itu; yang lain DRAF dengan alasan. Status tingkat akar (§4.7) mengikuti saksi terkuat: akar dinyatakan TERVALIDASI bila ada sekurang-kurangnya satu lokus pada rentang ini yang halamannya terbuka dan menyatakan akar itu.

Cakupan verifikasi morfologi tim anotasi: **145 lokus dicoba; 126 halaman dibuka dengan isi (HTTP 200), 2 terbuka tanpa isi (crawl kosong: 2:102:29, 2:102:67), 17 gagal (HTTP 429)** dalam dua gelombang — 2:102:12–22 (11 lokus) dan 2:103:1–6 (6 lokus) — dan **tidak diulang**. Dari 126 halaman ber-isi: 72 menyatakan kalimat akar (64 token berkonten TERVALIDASI + 8 halaman akar DRAF warisan: a-l-h ×6, sh-ṭ-n ×1, ʾ-kh-r ×1); 54 halaman terbuka tanpa kalimat akar (50 fungsi — termasuk 2 ẓarf tanpa akar, *walammā* dan *maʿahum* — + 3 nama diri + 1 *dhū*). Bayna.co dan Quran.com API v4 belum dicek tim anotasi sesi ini (D-30); tim validasi membuka 14 lokus uji petik secara independen (semua HTTP 200, tanpa 429) — lihat §9.1 butir 3.

### §4.1 — QS 2:101 (22 token; 14 berkonten + 8 fungsi + 0 nama diri)

Seluruh 22 halaman morfologi dibuka sesi ini (HTTP 200).

| Lokus | Arab | Transliterasi (QAC) | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| 2:101:1 | وَلَمَّا | walammā | — (REM + T; halaman TIDAK menyatakan akar) | dan ketika (ẓarf zamān) | fungsi, tanpa akar |
| 2:101:2 | جَآءَهُمْ | jāahum | j-y-ʾ | datang kepada mereka (māḍī I, 3ms + ḍamīr 3mp) | TERVALIDASI |
| 2:101:3 | رَسُولٌ | rasūlun | r-s-l | seorang rasul (marfūʿ; fāʿil *jāʾa*) | TERVALIDASI |
| 2:101:4 | مِّنْ | min | — (ḥarf jarr) | dari | fungsi, tanpa akar |
| 2:101:5 | عِندِ | ʿindi | ʿ-n-d | dari sisi (N majrūr; muḍāf *Allāh*) | TERVALIDASI |
| 2:101:6 | ٱللَّهِ | l-lahi | a-l-h | Allah (majrūr; muḍāf ilayh *ʿind*) | **DRAF** (diperdebatkan) |
| 2:101:7 | مُصَدِّقٌ | muṣaddiqun | ṣ-d-q | (yang) membenarkan (ism fāʿil II, marfūʿ; ṣifah *rasūl*) | TERVALIDASI |
| 2:101:8 | لِّمَا | limā | — (li + mā mawṣūl) | terhadap apa (yang) | fungsi, tanpa akar |
| 2:101:9 | مَعَهُمْ | maʿahum | — (LOC; halaman TIDAK menyatakan akar) | beserta mereka (ẓarf makān + ḍamīr 3mp) | fungsi, tanpa akar |
| 2:101:10 | نَبَذَ | nabadha | n-b-dh | melemparkan (māḍī I, 3ms) | TERVALIDASI |
| 2:101:11 | فَرِيقٌ | farīqun | f-r-q | segolongan (marfūʿ; fāʿil *nabadha*) | TERVALIDASI |
| 2:101:12 | مِّنَ | mina | — (ḥarf jarr) | dari | fungsi, tanpa akar |
| 2:101:13 | ٱلَّذِينَ | alladhīna | — (ism mawṣūl) | (orang-orang) yang (majrūr; ṣilah *ūtū*) | fungsi, tanpa akar |
| 2:101:14 | أُوتُوا۟ | ūtū | ʾ-t-y | diberi (māḍī IV mabnī majhūl, 3mp; ṣilah *alladhīna*) | TERVALIDASI |
| 2:101:15 | ٱلْكِتَٰبَ | l-kitāba | k-t-b | Kitab (manṣūb; mafʿūl bih kedua *ūtū*) | TERVALIDASI |
| 2:101:16 | كِتَٰبَ | kitāba | k-t-b | Kitab (manṣūb; mafʿūl bih *nabadha*) | TERVALIDASI |
| 2:101:17 | ٱللَّهِ | l-lahi | a-l-h | Allah (majrūr; muḍāf ilayh *kitāb*) | **DRAF** (diperdebatkan) |
| 2:101:18 | وَرَآءَ | warāa | w-r-y | di belakang (ẓarf makān, manṣūb) | TERVALIDASI |
| 2:101:19 | ظُهُورِهِمْ | ẓuhūrihim | ẓ-h-r | punggung-punggung mereka (jamak *ẓahr*, majrūr; + ḍamīr 3mp) | TERVALIDASI |
| 2:101:20 | كَأَنَّهُمْ | ka-annahum | — (ka-anna + ḍamīr) | seakan-akan mereka | fungsi, tanpa akar |
| 2:101:21 | لَا | lā | — (ḥarf nafy) | tidak (menafikan *yaʿlamūn*) | fungsi, tanpa akar |
| 2:101:22 | يَعْلَمُونَ | yaʿlamūna | ʿ-l-m | mengetahui (muḍāriʿ marfūʿ 3mp; khabar *ka-anna*) | TERVALIDASI |

### §4.2 — QS 2:102 (74 token; 38 berkonten + 31 fungsi + 5 nama diri)

Halaman morfologi dibuka: 2:102:1–11, 23–28, 30–66, 68–74 (61 lokus, HTTP 200); terbuka tanpa isi: 2:102:29, 67 (crawl kosong, D-27); gagal (HTTP 429, tidak diulang): 2:102:12–22 (11 lokus, D-25).

| Lokus | Arab | Transliterasi (QAC) | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| 2:102:1 | وَٱتَّبَعُوا۟ | wa-ittabaʿū | t-b-ʿ | dan mereka mengikuti (māḍī VIII, 3mp) | TERVALIDASI |
| 2:102:2 | مَا | mā | — (ism mawṣūl) | apa (yang) (mafʿūl bih *ittabaʿū*) | fungsi, tanpa akar |
| 2:102:3 | تَتْلُوا۟ | tatlū | t-l-w | membacakan (muḍāriʿ 3fs marfūʿ; ṣilah *mā*) | TERVALIDASI |
| 2:102:4 | ٱلشَّيَٰطِينُ | l-shayāṭīnu | sh-ṭ-n | setan-setan (jamak, marfūʿ; fāʿil *tatlū*; QAC: PN) | **DRAF** (diperdebatkan) |
| 2:102:5 | عَلَىٰ | ʿalā | — (ḥarf jarr) | atas/dalam | fungsi, tanpa akar |
| 2:102:6 | مُلْكِ | mul'ki | m-l-k | kerajaan (majrūr sesudah *ʿalā*) | TERVALIDASI |
| 2:102:7 | سُلَيْمَٰنَ | sulaymāna | — (nama diri) | Sulaiman (majrūr; muḍāf ilayh *mulk*; QAC: PN) | nama diri, tanpa akar |
| 2:102:8 | وَمَا | wamā | — (REM + *mā* nāfiyah) | dan tidak (menafikan *kafara*) | fungsi, tanpa akar |
| 2:102:9 | كَفَرَ | kafara | k-f-r | kufur (māḍī I, 3ms) | TERVALIDASI |
| 2:102:10 | سُلَيْمَٰنُ | sulaymānu | — (nama diri) | Sulaiman (marfūʿ; fāʿil *kafara*; QAC: PN) | nama diri, tanpa akar |
| 2:102:11 | وَلَٰكِنَّ | walākinna | — (REM + *lākinna*) | tetapi | fungsi, tanpa akar |
| 2:102:12 | ٱلشَّيَٰطِينَ | l-shayāṭīna | sh-ṭ-n | setan-setan (manṣūb; ism *lākinna*) | **DRAF** — diperdebatkan + halaman GAGAL (429) |
| 2:102:13 | كَفَرُوا۟ | kafarū | k-f-r | mereka kufur (māḍī I, 3mp; khabar *lākinna*) | **DRAF** — halaman GAGAL (429); akar TERVALIDASI tingkat akar (saksi 2:102:9) |
| 2:102:14 | يُعَلِّمُونَ | yuʿallimūna | ʿ-l-m | mereka mengajarkan (muḍāriʿ II, 3mp) | **DRAF** — halaman GAGAL (429); akar TERVALIDASI tingkat akar (saksi 2:101:22) |
| 2:102:15 | ٱلنَّاسَ | l-nāsa | n-w-s | manusia (manṣūb; mafʿūl bih *yuʿallimūn*) | **DRAF** — diperdebatkan + halaman GAGAL (429) |
| 2:102:16 | ٱلسِّحْرَ | l-siḥ'ra | s-ḥ-r | sihir (manṣūb; mafʿūl bih kedua *yuʿallimūn*) | TERVALIDASI (saksi tim validasi — lihat §9.1 butir 3) |
| 2:102:17 | وَمَآ | wamā | — (wāw + *mā* mawṣūl) | dan apa (yang) (maʿṭūf pada *mā* 2:102:2) | fungsi — halaman GAGAL (429); klasifikasi dari wordbyword QAC |
| 2:102:18 | أُنزِلَ | unzila | n-z-l | diturunkan (māḍī IV mabnī majhūl, 3ms; ṣilah *mā*) | **DRAF** — halaman GAGAL (429); akar TERVALIDASI tingkat akar (saksi 2:105:11) |
| 2:102:19 | عَلَى | ʿalā | — (ḥarf jarr) | kepada | fungsi — halaman GAGAL (429); klasifikasi dari wordbyword QAC |
| 2:102:20 | ٱلْمَلَكَيْنِ | l-malakayni | m-l-k | dua malaikat (dual *malak*, majrūr) | **DRAF** — halaman GAGAL (429); akar TERVALIDASI tingkat akar (saksi 2:102:6) |
| 2:102:21 | بِبَابِلَ | bibābila | — (nama diri tempat) | di Babil (bi + nama diri, majrūr; QAC: PN) | nama diri, tanpa akar — halaman GAGAL (429); klasifikasi dari wordbyword QAC |
| 2:102:22 | هَٰرُوتَ | hārūta | — (nama diri) | Harut (badal *al-malakayn*, majrūr; QAC: PN) | nama diri, tanpa akar — halaman GAGAL (429); klasifikasi dari wordbyword QAC |
| 2:102:23 | وَمَٰرُوتَ | wamārūta | — (nama diri) | dan Marut (wāw + nama diri, majrūr; QAC: PN) | nama diri, tanpa akar |
| 2:102:24 | وَمَا | wamā | — (REM + *mā* nāfiyah) | dan tidak (menafikan *yuʿallimāni*) | fungsi, tanpa akar |
| 2:102:25 | يُعَلِّمَانِ | yuʿallimāni | ʿ-l-m | keduanya mengajarkan (muḍāriʿ II dual, 3md) | TERVALIDASI |
| 2:102:26 | مِنْ | min | — (ḥarf jarr) | dari/seorang pun | fungsi, tanpa akar |
| 2:102:27 | أَحَدٍ | aḥadin | ʾ-ḥ-d | seorang pun (majrūr sesudah *min*) | TERVALIDASI |
| 2:102:28 | حَتَّىٰ | ḥattā | — (ḥarf jarr) | hingga | fungsi, tanpa akar |
| 2:102:29 | يَقُولَآ | yaqūlā | q-w-l | keduanya berkata (muḍāriʿ dual manṣūb; ṣilah *ḥattā*) | **DRAF** — halaman terbuka TANPA isi (crawl kosong); akar TERVALIDASI tingkat akar (saksi 2:104:5) |
| 2:102:30 | إِنَّمَا | innamā | — (inna + *mā* kāffah) | sesungguhnya hanyalah (kāffah wa makfūfah) | fungsi, tanpa akar |
| 2:102:31 | نَحْنُ | naḥnu | — (ḍamīr munfaṣil) | kami (mubtada' — *naḥnu fitnah*) | fungsi, tanpa akar |
| 2:102:32 | فِتْنَةٌ | fit'natun | f-t-n | ujian/cobaan (marfūʿ; khabar *naḥnu*) | TERVALIDASI |
| 2:102:33 | فَلَا | falā | — (fā' + *lā* nāhiyah) | maka janganlah (larangan *takfur*) | fungsi, tanpa akar |
| 2:102:34 | تَكْفُرْ | takfur | k-f-r | (kamu) kufur (muḍāriʿ majzūm 2ms) | TERVALIDASI |
| 2:102:35 | فَيَتَعَلَّمُونَ | fayataʿallamūna | ʿ-l-m | lalu mereka mempelajari (muḍāriʿ V, 3mp) | TERVALIDASI |
| 2:102:36 | مِنْهُمَا | min'humā | — (min + ḍamīr dual) | dari keduanya | fungsi, tanpa akar |
| 2:102:37 | مَا | mā | — (ism mawṣūl) | apa (yang) (mafʿūl bih *yataʿallamūn*) | fungsi, tanpa akar |
| 2:102:38 | يُفَرِّقُونَ | yufarriqūna | f-r-q | mereka memisahkan (muḍāriʿ II, 3mp; ṣilah *mā*) | TERVALIDASI |
| 2:102:39 | بِهِۦ | bihi | — (bi + ḍamīr) | dengannya | fungsi, tanpa akar |
| 2:102:40 | بَيْنَ | bayna | b-y-n | antara (ẓarf makān, manṣūb) | TERVALIDASI |
| 2:102:41 | ٱلْمَرْءِ | l-mari | m-r-ʾ | seseorang (lelaki) (majrūr; muḍāf ilayh *bayna*) | TERVALIDASI |
| 2:102:42 | وَزَوْجِهِۦ | wazawjihi | z-w-j | dan istrinya (wāw + *zawj* majrūr; + ḍamīr 3ms) | TERVALIDASI |
| 2:102:43 | وَمَا | wamā | — (REM + *mā* nāfiyah, bermakna *laysa*) | dan tidaklah (menafikan *hum bi-ḍārrīn*) | fungsi, tanpa akar |
| 2:102:44 | هُم | hum | — (ḍamīr munfaṣil) | mereka (ism *mā* yang bermakna *laysa*) | fungsi, tanpa akar |
| 2:102:45 | بِضَآرِّينَ | biḍārrīna | ḍ-r-r | (orang-orang yang) membahayakan (ism fāʿil jamak, majrūr sesudah *bi*; khabar *mā*) | TERVALIDASI |
| 2:102:46 | بِهِۦ | bihi | — (bi + ḍamīr) | dengannya | fungsi, tanpa akar |
| 2:102:47 | مِنْ | min | — (ḥarf jarr) | seorang pun | fungsi, tanpa akar |
| 2:102:48 | أَحَدٍ | aḥadin | ʾ-ḥ-d | seorang pun (majrūr sesudah *min*) | TERVALIDASI |
| 2:102:49 | إِلَّا | illā | — (adaḥ istiṡnā') | kecuali (pengecualian) | fungsi, tanpa akar |
| 2:102:50 | بِإِذْنِ | bi-idh'ni | ʾ-dh-n | dengan izin (majrūr sesudah *bi*) | TERVALIDASI |
| 2:102:51 | ٱللَّهِ | l-lahi | a-l-h | Allah (majrūr; muḍāf ilayh *idhn*) | **DRAF** (diperdebatkan) |
| 2:102:52 | وَيَتَعَلَّمُونَ | wayataʿallamūna | ʿ-l-m | dan mereka mempelajari (muḍāriʿ V, 3mp) | TERVALIDASI |
| 2:102:53 | مَا | mā | — (ism mawṣūl) | apa (yang) (mafʿūl bih *yataʿallamūn*) | fungsi, tanpa akar |
| 2:102:54 | يَضُرُّهُمْ | yaḍurruhum | ḍ-r-r | membahayakan mereka (muḍāriʿ 3ms + ḍamīr 3mp; ṣilah *mā*) | TERVALIDASI |
| 2:102:55 | وَلَا | walā | — (wāw + *lā* nāfiyah) | dan tidak (menafikan *yanfaʿuhum*) | fungsi, tanpa akar |
| 2:102:56 | يَنفَعُهُمْ | yanfaʿuhum | n-f-ʿ | memberi manfaat kepada mereka (muḍāriʿ 3ms + ḍamīr 3mp) | TERVALIDASI |
| 2:102:57 | وَلَقَدْ | walaqad | — (wāw + lām tawqīd + *qad*) | dan sungguh (pembuka penegasan) | fungsi, tanpa akar |
| 2:102:58 | عَلِمُوا۟ | ʿalimū | ʿ-l-m | mereka mengetahui (māḍī I, 3mp) | TERVALIDASI |
| 2:102:59 | لَمَنِ | lamani | — (lām tawqīd + *man* sharṭ) | sungguh barang siapa (mafʿūl bih *ʿalimū*) | fungsi, tanpa akar |
| 2:102:60 | ٱشْتَرَىٰهُ | ish'tarāhu | sh-r-y | membelinya (māḍī VIII, 3ms + ḍamīr 3ms; ṣilah *man*) | TERVALIDASI |
| 2:102:61 | مَا | mā | — (*mā* nāfiyah) | tidak (menafikan *lahū… khalāq*) | fungsi, tanpa akar |
| 2:102:62 | لَهُۥ | lahu | — (li + ḍamīr) | baginya (khabar muqaddam *mā lahū…*) | fungsi, tanpa akar |
| 2:102:63 | فِى | fī | — (ḥarf jarr) | di (dalam) | fungsi, tanpa akar |
| 2:102:64 | ٱلْـَٔاخِرَةِ | l-ākhirati | ʾ-kh-r | akhirat (majrūr sesudah *fī*; membawa tatweel U+0640) | **DRAF** (warisan standar) |
| 2:102:65 | مِنْ | min | — (ḥarf jarr) | dari/sebagian | fungsi, tanpa akar |
| 2:102:66 | خَلَٰقٍ | khalāqin | kh-l-q | bagian (nasib) (majrūr sesudah *min*; mubtada' muʾakhkhar) | TERVALIDASI |
| 2:102:67 | وَلَبِئْسَ | walabi'sa | b-ʾ-s | dan sungguh seburuk-buruk (fiʿl żamm, 3ms; fāʿilnya *mā* 2:102:68) | **DRAF** — halaman terbuka TANPA isi (crawl kosong) |
| 2:102:68 | مَا | mā | — (ism mawṣūl) | apa (yang) (fāʿil *biʾsa*) | fungsi, tanpa akar |
| 2:102:69 | شَرَوْا۟ | sharaw | sh-r-y | mereka menjual (māḍī I, 3mp; ṣilah *mā*) | TERVALIDASI |
| 2:102:70 | بِهِۦٓ | bihi | — (bi + ḍamīr) | dengannya | fungsi, tanpa akar |
| 2:102:71 | أَنفُسَهُمْ | anfusahum | n-f-s | diri mereka (jamak *nafs*, manṣūb; mafʿūl bih *sharaw*; + ḍamīr 3mp) | TERVALIDASI |
| 2:102:72 | لَوْ | law | — (ḥarf sharṭ) | seandainya | fungsi, tanpa akar |
| 2:102:73 | كَانُوا۟ | kānū | k-w-n | mereka adalah (māḍī nāqiṣ, 3mp; fiʿl sharṭ *law*) | TERVALIDASI |
| 2:102:74 | يَعْلَمُونَ | yaʿlamūna | ʿ-l-m | mengetahui (muḍāriʿ marfūʿ 3mp; khabar *kānū*) | TERVALIDASI |

**Komposisi QS 2:102 (74 token): 38 berkonten + 31 fungsi + 5 nama diri.** Berkonten (38): 1, 3, 4, 6, 9, 12, 13, 14, 15, 16, 18, 20, 25, 27, 29, 32, 34, 35, 38, 40, 41, 42, 45, 48, 50, 51, 52, 54, 56, 58, 60, 64, 66, 67, 69, 71, 73, 74. Fungsi (31): 2, 5, 8, 11, 17, 19, 24, 26, 28, 30, 31, 33, 36, 37, 39, 43, 44, 46, 47, 49, 53, 55, 57, 59, 61, 62, 63, 65, 68, 70, 72. Nama diri (5): 7, 10, 21, 22, 23. Kontrol: 38 + 31 + 5 = 74 ✓.

### §4.3 — QS 2:103 (12 token; 8 berkonten + 4 fungsi + 0 nama diri)

Halaman morfologi 2:103:1–6 **gagal dibuka (HTTP 429)** dan tidak diulang (D-26); 2:103:7–12 dibuka sesi ini (HTTP 200).

| Lokus | Arab | Transliterasi (QAC) | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| 2:103:1 | وَلَوْ | walaw | — (REM + *law* sharṭ) | dan seandainya | fungsi — halaman GAGAL (429) |
| 2:103:2 | أَنَّهُمْ | annahum | — (anna + ḍamīr) | sesungguhnya mereka | fungsi — halaman GAGAL (429) |
| 2:103:3 | ءَامَنُوا۟ | āmanū | ʾ-m-n | (mereka) beriman (māḍī IV, 3mp) | **DRAF** — halaman GAGAL (429); akar TERVALIDASI tingkat akar (saksi 2:104:3) |
| 2:103:4 | وَٱتَّقَوْا۟ | wa-ittaqaw | w-q-y | dan mereka bertakwa (māḍī VIII, 3mp) | **DRAF** — halaman GAGAL (429) |
| 2:103:5 | لَمَثُوبَةٌ | lamathūbatun | th-w-b | sungguh (ada) pahala (lām tawqīd + maṣdar mīmī, marfūʿ) | **DRAF** — halaman GAGAL (429) |
| 2:103:6 | مِّنْ | min | — (ḥarf jarr) | dari | fungsi — halaman GAGAL (429) |
| 2:103:7 | عِندِ | ʿindi | ʿ-n-d | dari sisi (N majrūr) | TERVALIDASI |
| 2:103:8 | ٱللَّهِ | l-lahi | a-l-h | Allah (majrūr; muḍāf ilayh *ʿind*) | **DRAF** (diperdebatkan) |
| 2:103:9 | خَيْرٌ | khayrun | kh-y-r | lebih baik (marfūʿ; khabar *mathūbah*) | TERVALIDASI |
| 2:103:10 | لَّوْ | law | — (ḥarf sharṭ) | seandainya | fungsi, tanpa akar |
| 2:103:11 | كَانُوا۟ | kānū | k-w-n | mereka adalah (māḍī nāqiṣ, 3mp) | TERVALIDASI |
| 2:103:12 | يَعْلَمُونَ | yaʿlamūna | ʿ-l-m | mengetahui (muḍāriʿ marfūʿ 3mp) | TERVALIDASI |

### §4.4 — QS 2:104 (12 token; 9 berkonten + 3 fungsi + 0 nama diri)

Seluruh 12 halaman morfologi dibuka sesi ini (HTTP 200).

| Lokus | Arab | Transliterasi (QAC) | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| 2:104:1 | يَٰٓأَيُّهَا | yāayyuhā | — (VOC *yā* + *ayyuhā*) | wahai (seruan; satu token QAC) | fungsi, tanpa akar |
| 2:104:2 | ٱلَّذِينَ | alladhīna | — (ism mawṣūl) | (orang-orang) yang (munādā; ṣilah *āmanū*) | fungsi, tanpa akar |
| 2:104:3 | ءَامَنُوا۟ | āmanū | ʾ-m-n | (yang) beriman (māḍī IV, 3mp) | TERVALIDASI |
| 2:104:4 | لَا | lā | — (ḥarf nahy) | janganlah (larangan *taqūlū*) | fungsi, tanpa akar |
| 2:104:5 | تَقُولُوا۟ | taqūlū | q-w-l | (kalian) katakan (muḍāriʿ majzūm 2mp) | TERVALIDASI |
| 2:104:6 | رَٰعِنَا | rāʿinā | r-ʿ-y | "rāʿinā" — perhatikanlah kami (amr III, 2ms + ḍamīr 1pl) | TERVALIDASI |
| 2:104:7 | وَقُولُوا۟ | waqūlū | q-w-l | dan katakanlah (amr 2mp) | TERVALIDASI |
| 2:104:8 | ٱنظُرْنَا | unẓur'nā | n-ẓ-r | "unẓurnā" — pandanglah kami (amr I, 2ms + ḍamīr 1pl) | TERVALIDASI |
| 2:104:9 | وَٱسْمَعُوا۟ | wa-is'maʿū | s-m-ʿ | dan dengarkanlah (amr 2mp) | TERVALIDASI |
| 2:104:10 | وَلِلْكَٰفِرِينَ | walil'kāfirīna | k-f-r | dan bagi orang-orang kafir (jamak *kāfir*, ism fāʿil I, majrūr) | TERVALIDASI |
| 2:104:11 | عَذَابٌ | ʿadhābun | ʿ-dh-b | azab (marfūʿ; mubtada') | TERVALIDASI |
| 2:104:12 | أَلِيمٌ | alīmun | ʾ-l-m | yang pedih (ṣifah, marfūʿ; ṣifah *ʿadhāb*) | TERVALIDASI |

### §4.5 — QS 2:105 (25 token; 16 berkonten + 9 fungsi + 0 nama diri)

Seluruh 25 halaman morfologi dibuka sesi ini (HTTP 200).

| Lokus | Arab | Transliterasi (QAC) | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| 2:105:1 | مَّا | mā | — (*mā* nāfiyah) | tidak (menafikan *yawaddu*) | fungsi, tanpa akar |
| 2:105:2 | يَوَدُّ | yawaddu | w-d-d | menyukai/menginginkan (muḍāriʿ marfūʿ 3ms) | TERVALIDASI |
| 2:105:3 | ٱلَّذِينَ | alladhīna | — (ism mawṣūl) | (orang-orang) yang (fāʿil *yawaddu*) | fungsi, tanpa akar |
| 2:105:4 | كَفَرُوا۟ | kafarū | k-f-r | kufur (māḍī I, 3mp; ṣilah *alladhīna*) | TERVALIDASI |
| 2:105:5 | مِنْ | min | — (ḥarf jarr) | dari | fungsi, tanpa akar |
| 2:105:6 | أَهْلِ | ahli | ʾ-h-l | Ahli (majrūr sesudah *min*) | TERVALIDASI |
| 2:105:7 | ٱلْكِتَٰبِ | l-kitābi | k-t-b | Kitab (majrūr; muḍāf ilayh *ahl*) | TERVALIDASI |
| 2:105:8 | وَلَا | walā | — (wāw + *lā* nāfiyah) | dan tidak | fungsi, tanpa akar |
| 2:105:9 | ٱلْمُشْرِكِينَ | l-mush'rikīna | sh-r-k | orang-orang musyrik (jamak *mushrik*, ism fāʿil IV, majrūr) | TERVALIDASI |
| 2:105:10 | أَن | an | — (ḥarf maṣdarī) | bahwa (maṣdar muʾawwal mafʿūl bih *yawaddu*) | fungsi, tanpa akar |
| 2:105:11 | يُنَزَّلَ | yunazzala | n-z-l | diturunkan (muḍāriʿ II mabnī majhūl manṣūb, 3ms) | TERVALIDASI |
| 2:105:12 | عَلَيْكُم | ʿalaykum | — (ʿalā + ḍamīr) | kepada kalian | fungsi, tanpa akar |
| 2:105:13 | مِّنْ | min | — (ḥarf jarr) | dari/sebagian | fungsi, tanpa akar |
| 2:105:14 | خَيْرٍ | khayrin | kh-y-r | kebaikan (majrūr sesudah *min*; nāʾib fāʿil *yunazzala*) | TERVALIDASI |
| 2:105:15 | مِّن | min | — (ḥarf jarr) | dari | fungsi, tanpa akar |
| 2:105:16 | رَّبِّكُمْ | rabbikum | r-b-b | Tuhan kalian (majrūr; + ḍamīr 2mp) | TERVALIDASI |
| 2:105:17 | وَٱللَّهُ | wal-lahu | a-l-h | dan Allah (marfūʿ; mubtada') | **DRAF** (diperdebatkan) |
| 2:105:18 | يَخْتَصُّ | yakhtaṣṣu | kh-ṣ-ṣ | mengkhususkan/memilih (muḍāriʿ VIII, 3ms) | TERVALIDASI |
| 2:105:19 | بِرَحْمَتِهِۦ | biraḥmatihi | r-ḥ-m | dengan rahmat-Nya (majrūr sesudah *bi*; + ḍamīr 3ms) | TERVALIDASI |
| 2:105:20 | مَن | man | — (ism mawṣūl) | siapa (yang) (mafʿūl bih *yakhtaṣṣu*) | fungsi, tanpa akar |
| 2:105:21 | يَشَآءُ | yashāu | sh-y-ʾ | Dia kehendaki (muḍāriʿ marfūʿ 3ms; ṣilah *man*) | TERVALIDASI |
| 2:105:22 | وَٱللَّهُ | wal-lahu | a-l-h | dan Allah (marfūʿ; mubtada') | **DRAF** (diperdebatkan) |
| 2:105:23 | ذُو | dhū | — (N; halaman TIDAK menyatakan akar) | Pemilik (marfūʿ; khabar *Allāh*) | **DRAF** — QAC tanpa akar untuk *dhū* |
| 2:105:24 | ٱلْفَضْلِ | l-faḍli | f-ḍ-l | karunia (majrūr; muḍāf ilayh *dhū*) | TERVALIDASI |
| 2:105:25 | ٱلْعَظِيمِ | l-ʿaẓīmi | ʿ-ẓ-m | yang Maha Agung (ṣifah, majrūr; ṣifah *al-faḍl*) | TERVALIDASI |

### §4.6 — Kontrol komposisi

| Ayat | Berkonten | Fungsi | Nama diri | Total |
|---|---|---|---|---|
| 2:101 | 14 | 8 | 0 | 22 |
| 2:102 | 38 | 31 | 5 | 74 |
| 2:103 | 8 | 4 | 0 | 12 |
| 2:104 | 9 | 3 | 0 | 12 |
| 2:105 | 16 | 9 | 0 | 25 |
| **Total** | **85** | **55** | **5** | **145** |

Tingkat token berkonten: **65 TERVALIDASI + 20 DRAF = 85** ✓. Token DRAF (20): 2:101:6, 17; 2:102:4, 12, 13, 14, 15, 18, 20, 29, 51, 64, 67; 2:103:3, 4, 5, 8; 2:105:17, 22, 23. (Perubahan koordinator terhadap berkas anotasi: 2:102:16 *as-siḥr* dihitung TERVALIDASI — lihat §9.1 butir 3 — sehingga token DRAF 21 → 20.)
**Nama diri (5 token, tanpa akar buatan):** *Sulaymān* (2:102:7, 10), *Bābil* (2:102:21), *Hārūt* (2:102:22), *Mārūt* (2:102:23) — semuanya QAC: PN. Klasifikasi Babil/Harut diambil dari halaman wordbyword karena halaman morfologinya gagal (429) — D-31. Lafaz al-jalālah dihitung berkonten dengan akar DRAF warisan, seperti pada dossier-dossier sebelumnya.
**Token fungsi — tanpa akar (55 token, bukan DRAF):** 2:101 (8): *walammā, min, limā, maʿahum, mina, alladhīna, ka-annahum, lā*; 2:102 (31): *mā, ʿalā, wamā, walākinna, wamā, ʿalā, wamā, min, ḥattā, innamā, naḥnu, falā, min'humā, mā, bihi, wamā, hum, bihi, min, illā, mā, walā, walaqad, lamani, mā, lahu, fī, min, mā, bihi, law*; 2:103 (4): *walaw, annahum, min, law*; 2:104 (3): *yāayyuhā, alladhīna, lā*; 2:105 (9): *mā, alladhīna, min, walā, an, ʿalaykum, min, min, man*.

### §4.7 — Daftar akar dan status (tingkat akar)

**54 akar berbeda; 63 lema; 46 TERVALIDASI, 8 DRAF.** Status tingkat akar: TERVALIDASI bila ada sekurang-kurangnya satu lokus pada rentang ini yang halaman morfologinya dibuka sesi ini dan menyatakan akar itu. (Perubahan koordinator terhadap berkas anotasi: s-ḥ-r dihitung TERVALIDASI dengan saksi tim validasi — lihat §9.1 butir 3 — sehingga akar TERVALIDASI 45 → 46 dan DRAF 9 → 8.)

| Akar | Lema | Kemunculan | Saksi | Status |
|---|---|---|---|---|
| j-y-ʾ | jāʾa | 2:101:2 | sesi ini | TERVALIDASI |
| r-s-l | rasūl | 2:101:3 | sesi ini | TERVALIDASI |
| ʿ-n-d | ʿind | 2:101:5; 2:103:7 | sesi ini | TERVALIDASI |
| a-l-h | Allāh | 2:101:6, 17; 2:102:51; 2:103:8; 2:105:17, 22 | sesi ini (QAC menyatakan ʾ-l-h; diperdebatkan) | **DRAF** |
| ṣ-d-q | muṣaddiq (ism fāʿil II) | 2:101:7 | sesi ini; 2:89:7, 2:91:18 | TERVALIDASI |
| n-b-dh | nabadha | 2:101:10 | sesi ini; 2:100:4 | TERVALIDASI |
| f-r-q | farīq; farraqa (II) | 2:101:11; 2:102:38 | sesi ini; 2:100:5 | TERVALIDASI |
| ʾ-t-y | ātā (IV, *ūtū*) | 2:101:14 | sesi ini | TERVALIDASI |
| k-t-b | kitāb | 2:101:15, 16; 2:105:7 | sesi ini | TERVALIDASI |
| w-r-y | warāʾa | 2:101:18 | sesi ini | TERVALIDASI |
| ẓ-h-r | ẓahr | 2:101:19 | sesi ini | TERVALIDASI |
| ʿ-l-m | ʿalima; ʿallama (II); taʿallama (V) | 2:101:22; 2:102:14, 25, 35, 52, 58, 74; 2:103:12 | sesi ini | TERVALIDASI |
| t-b-ʿ | ittabaʿa (VIII) | 2:102:1 | sesi ini | TERVALIDASI |
| t-l-w | talā | 2:102:3 | sesi ini | TERVALIDASI |
| sh-ṭ-n | shayṭān | 2:102:4, 12 | sesi ini (QAC menyatakan sh-ṭ-n + label PN; diperdebatkan) | **DRAF** |
| m-l-k | mulk; malak (dual *malakayn*) | 2:102:6, 20 | sesi ini (2:102:6; lokus :20 gagal 429) | TERVALIDASI |
| k-f-r | kafara; kāfir (ism fāʿil I) | 2:102:9, 13, 34; 2:104:10; 2:105:4 | sesi ini | TERVALIDASI |
| n-w-s | nās | 2:102:15 | — (halaman 429; diperdebatkan) | **DRAF** |
| s-ḥ-r | siḥr | 2:102:16 | tim validasi sesi ini (halaman dibuka, HTTP 200) | TERVALIDASI |
| n-z-l | anzala (IV); nazzala (II) | 2:102:18; 2:105:11 | sesi ini (2:105:11; lokus :18 gagal 429) | TERVALIDASI |
| ʾ-ḥ-d | aḥad | 2:102:27, 48 | sesi ini; 2:96:10 | TERVALIDASI |
| f-t-n | fitnah | 2:102:32 | sesi ini | TERVALIDASI |
| m-r-ʾ | marʾ | 2:102:41 | sesi ini | TERVALIDASI |
| z-w-j | zawj | 2:102:42 | sesi ini | TERVALIDASI |
| ḍ-r-r | ḍarra; ḍārr (ism fāʿil) | 2:102:45, 54 | sesi ini | TERVALIDASI |
| ʾ-dh-n | idhn | 2:102:50 | sesi ini; 2:97:10 | TERVALIDASI |
| n-f-ʿ | nafaʿa | 2:102:56 | sesi ini | TERVALIDASI |
| sh-r-y | ishtarā (VIII); sharā | 2:102:60, 69 | sesi ini | TERVALIDASI |
| kh-l-q | khalāq | 2:102:66 | sesi ini | TERVALIDASI |
| b-ʾ-s | biʾsa | 2:102:67 | — (halaman terbuka tanpa isi) | **DRAF** |
| n-f-s | nafs | 2:102:71 | sesi ini | TERVALIDASI |
| k-w-n | kāna | 2:102:73; 2:103:11 | sesi ini; 2:97:3, 2:98:2 | TERVALIDASI |
| b-y-n | bayna | 2:102:40 | sesi ini; 2:97:14, 2:99:5 | TERVALIDASI |
| ʾ-kh-r | ākhirah | 2:102:64 | sesi ini (QAC menyatakan ʾ-kh-r; DRAF warisan standar) | **DRAF** |
| ʾ-m-n | āmana (IV) | 2:103:3; 2:104:3 | sesi ini (2:104:3; lokus 2:103:3 gagal 429) | TERVALIDASI |
| w-q-y | ittaqā (VIII) | 2:103:4 | — (halaman 429) | **DRAF** |
| th-w-b | mathūbah | 2:103:5 | — (halaman 429) | **DRAF** |
| kh-y-r | khayr | 2:103:9; 2:105:14 | sesi ini | TERVALIDASI |
| q-w-l | qāla | 2:102:29; 2:104:5, 7 | sesi ini (2:104:5, 7; lokus 2:102:29 crawl kosong) | TERVALIDASI |
| r-ʿ-y | rāʿā (III) | 2:104:6 | sesi ini | TERVALIDASI |
| n-ẓ-r | naẓara | 2:104:8 | sesi ini | TERVALIDASI |
| s-m-ʿ | samiʿa | 2:104:9 | sesi ini | TERVALIDASI |
| ʿ-dh-b | ʿadhāb | 2:104:11 | sesi ini; 2:96:19 | TERVALIDASI |
| ʾ-l-m | alīm | 2:104:12 | sesi ini | TERVALIDASI |
| w-d-d | wadda | 2:105:2 | sesi ini; 2:96:9 | TERVALIDASI |
| ʾ-h-l | ahl | 2:105:6 | sesi ini | TERVALIDASI |
| sh-r-k | ashraka (IV); mushrik (ism fāʿil IV) | 2:105:9 | sesi ini; 2:96:8 | TERVALIDASI |
| r-b-b | rabb | 2:105:16 | sesi ini | TERVALIDASI |
| kh-ṣ-ṣ | ikhtaṣṣa (VIII) | 2:105:18 | sesi ini | TERVALIDASI |
| r-ḥ-m | raḥmah | 2:105:19 | sesi ini | TERVALIDASI |
| sh-y-ʾ | shāʾa | 2:105:21 | sesi ini | TERVALIDASI |
| dh-w-y | dhū | 2:105:23 | — (halaman terbuka, TIDAK menyatakan akar) | **DRAF** |
| f-ḍ-l | faḍl | 2:105:24 | sesi ini | TERVALIDASI |
| ʿ-ẓ-m | ʿaẓīm | 2:105:25 | sesi ini | TERVALIDASI |

Kontrol jumlah token berkonten per akar: j-y-ʾ 1, r-s-l 1, ʿ-n-d 2, a-l-h 6, ṣ-d-q 1, n-b-dh 1, f-r-q 2, ʾ-t-y 1, k-t-b 3, w-r-y 1, ẓ-h-r 1, ʿ-l-m 8, t-b-ʿ 1, t-l-w 1, sh-ṭ-n 2, m-l-k 2, k-f-r 5, n-w-s 1, s-ḥ-r 1, n-z-l 2, ʾ-ḥ-d 2, f-t-n 1, m-r-ʾ 1, z-w-j 1, ḍ-r-r 2, ʾ-dh-n 1, n-f-ʿ 1, sh-r-y 2, kh-l-q 1, b-ʾ-s 1, n-f-s 1, k-w-n 2, b-y-n 1, ʾ-kh-r 1, ʾ-m-n 2, w-q-y 1, th-w-b 1, kh-y-r 2, q-w-l 3, r-ʿ-y 1, n-ẓ-r 1, s-m-ʿ 1, ʿ-dh-b 1, ʾ-l-m 1, w-d-d 1, ʾ-h-l 1, sh-r-k 1, r-b-b 1, kh-ṣ-ṣ 1, r-ḥ-m 1, sh-y-ʾ 1, dh-w-y 1, f-ḍ-l 1, ʿ-ẓ-m 1 = **85 token berkonten** ✓ (65 TERVALIDASI tingkat token + 20 DRAF tingkat token).

**DRAF akar (8 akar):**

1. **a-l-h — *Allāh* (6 kemunculan): DRAF karena akar diperdebatkan** (standar §3, warisan). Halaman morfologi yang terbuka sesi ini menyatakan akar *hamza lām hā*; karena perdebatan menyangkut akar itu sendiri, status DRAF wajib.
2. **sh-ṭ-n — *shayāṭīn* (2:102:4, 12): DRAF karena akar diperdebatkan** (standar §3). Halaman 2:102:4 menyatakan akar *shīn ṭā nūn* **dan** melabel kata itu PN; halaman 2:102:12 gagal (429). Status DRAF mengikuti standar — bukan nama diri (D-29).
3. **n-w-s — *an-nās* (2:102:15): DRAF karena akar diperdebatkan** (standar §3, warisan; alternatif ʾ-n-s) **dan** halaman gagal (429).
4. **ʾ-kh-r — *al-ākhirah* (2:102:64): DRAF warisan standar**; halaman menyatakan akar *hamza khā rā*.
5. **b-ʾ-s — *biʾsa* (2:102:67): DRAF karena halaman terbuka tanpa isi** (crawl kosong, D-27).
6. **w-q-y — *ittaqā* (2:103:4): DRAF karena halaman gagal (429).**
7. **th-w-b — *mathūbah* (2:103:5): DRAF karena halaman gagal (429).**
8. **dh-w-y — *dhū* (2:105:23): DRAF karena halaman QAC terbuka tetapi TIDAK menyatakan akar** (D-28); dh-w-y hanya dugaan kamus, bukan bukti QAC.

### §4.8 — Catatan morfologi dan iʿrab yang memengaruhi makna

**Klasifikasi ẓarf per lokus (konvensi D-35 dossier 2:86–90 — kata ẓarf yang menurut QAC berakar → berkonten; yang tanpa akar menurut QAC → fungsi; label LOC/T saja tidak menentukan):**

- 2:101:1 *walammā* — QAC: REM + **T** (time adverb). Halaman morfologi dibuka sesi ini: **tidak menyatakan akar**. Dihitung fungsi, tanpa akar — preseden *lammā* (T tanpa akar) dan *kullamā* (T tanpa akar, 2:100:1).
- 2:101:5 *ʿindi* — QAC: N (genitive noun), bukan label LOC/T. Halaman morfologi menyatakan akar **ʿ-n-d** ("The noun's triliteral root is *ʿayn nūn dāl*"). Dihitung berkonten. Lokus kedua 2:103:7 menyatakan akar yang sama → TERVALIDASI.
- 2:101:9 *maʿahum* — QAC: **LOC** (location adverb). Halaman morfologi dibuka sesi ini: **tidak menyatakan akar**. Dihitung fungsi, tanpa akar — menguatkan preseden *maʿahum* tanpa akar.
- 2:101:18 *warāʾa* — QAC: **LOC** (location adverb). Halaman morfologi menyatakan akar **w-r-y** ("The location adverb's triliteral root is *wāw rā yā*"). Dihitung berkonten — kontras dengan *maʿahum* (LOC tanpa akar) pada ayat yang sama: label LOC saja tidak menentukan.
- 2:102:40 *bayna* — QAC: **LOC** (location adverb). Halaman morfologi menyatakan akar **b-y-n** ("The location adverb's triliteral root is *bā yā nūn*"). Dihitung berkonten — sama dengan *bayna* 2:97:14. Ini saksi ketiga untuk klasifikasi ẓarf (setelah *bayna* 2:97:14 dan *abadan* 2:95). Tim validasi mengonfirmasi secara independen (uji petik, HTTP 200).
- **Tidak ada generalisasi per kelas kata**: *warāʾa*/*bayna* (LOC, berakar) diperlakukan berbeda dari *maʿahum* (LOC, tanpa akar) dan *walammā* (T, tanpa akar) karena bukti halaman morfologi QAC per lokus yang berbeda. Keputusan final tingkat standar tetap menunggu manusia (D-21).

**Akar-akar sensitif / perdebat pada rentang ini:**

- **"Sihir … Sulaiman … Harut dan Marut" (2:102:1–23).** *as-siḥr* — akar **s-ḥ-r TERVALIDASI** dengan saksi tim validasi (halaman dibuka, HTTP 200, QAC menyatakan akar; lihat §9.1 butir 3) — lokus sihir yang paling sensitif pada rentang ini; verifikasi ulang sebelum publikasi karena tim anotasi gagal membukanya (429) pada sesi yang sama. *tatlū* (t-l-w) TERVALIDASI; *shayāṭīn* DRAF (diperdebatkan, D-29); *kafara/kafarū/takfur* (k-f-r) TERVALIDASI pada 5 lokus; *al-malakayn* (m-l-k) token DRAF (429) tetapi akar TERVALIDASI tingkat akar.
- **"Melemparkan Kitab Allah ke belakang punggung mereka" (2:101:10–19).** *nabadha* (n-b-dh) TERVALIDASI — akar yang sama dengan *nabadha-hū* 2:100:4. *warāʾa* (w-r-y) TERVALIDASI; *ẓuhūr* (ẓ-h-r) TERVALIDASI.
- **"Rāʿinā … unẓurnā" (2:104:6, 8).** *rāʿinā* — akar **r-ʿ-y**, amr bentuk III + ḍamīr mafʿūl 1pl, halaman menyatakan akar *rā ʿayn yā* → TERVALIDASI. *unẓurnā* — akar **n-ẓ-r**, amr bentuk I + ḍamīr mafʿūl 1pl, halaman menyatakan akar *nūn ẓā rā* → TERVALIDASI (D-33).
- **"Allah mengkhususkan rahmat-Nya" (2:105:17–19).** *yakhtaṣṣu* — akar **kh-ṣ-ṣ**, muḍāriʿ bentuk VIII, halaman menyatakan akar *khā ṣād ṣād* → TERVALIDASI. *raḥmah* (r-ḥ-m) TERVALIDASI.
- **"Membeli … menjual diri mereka" (2:102:60, 69).** *ishtarā-hū* (sh-r-y, bentuk VIII) dan *sharaw* (sh-r-y, bentuk I) — satu akar, dua bentuk; kedua halaman menyatakan akar *shīn rā yā* → TERVALIDASI (sesuai peningkatan sh-r-y DRAF → TERVALIDASI pada dossier 2:86–90; kini didukung dua saksi baru).
- **"Memisahkan antara seseorang dan istrinya" (2:102:38–42).** *yufarriqūn* (f-r-q, bentuk II) TERVALIDASI; *bayna* (b-y-n) TERVALIDASI; *al-marʾi* (m-r-ʾ) dan *zawji-hī* (z-w-j) TERVALIDASI.
- **Akar ʿ-l-m paling sering (8 kemunculan)** dalam tiga bentuk: bentuk I (*yaʿlamūn* 2:101:22, 2:102:74, 2:103:12; *ʿalimū* 2:102:58), bentuk II (*yuʿallimūn* 2:102:14, *yuʿallimāni* 2:102:25), bentuk V (*yataʿallamūn* 2:102:35, 52). Token 2:102:14 DRAF (429); tujuh lainnya TERVALIDASI.
- **Pengulangan frasa penutup:** *law kānū yaʿlamūn* menutup 2:102 (2:102:72–74) dan 2:103 (2:103:10–12) dengan token yang identik.
- **Dual yang menonjol pada 2:102:** *al-malakayn* (2:102:20), *yuʿallimāni* (2:102:25), *yaqūlā* (2:102:29), *min'humā* (2:102:36) — Harut-Marut sebagai pasangan.
- **Ṣilah yā' kecil U+06E6 5×** — pada 2:102:39, 46, 70 *bi-hī*, 2:102:42 *zawji-hī*, 2:105:19 *raḥmati-hī*; ṣilah wāw kecil U+06E5 1× — pada 2:102:62 *la-hū*.

## §5 — Perbandingan tafsir

Sumber yang dipakai (semuanya dibaca langsung sesi ini; lihat §5.7 untuk detail saksi dan halaman):

- **Hamka, *Tafsir Al-Azhar* Jilid 1** — pemindaian archive.org "Tafsir Al-Azhar 01.pdf" (2:101 hlm. 251; 2:102 hlm. 251–256; 2:103 hlm. 256–257; 2:104 hlm. 257–258; 2:105 hlm. 259–260), disilang-cek dengan transkripsi tanwir.id (2:101 hlm. 258, 2:102 hlm. 258–261, 2:103 hlm. 261, 2:104 hlm. 261–262, 2:105 hlm. 262).
- **Quraish Shihab, *Tafsir Al-Mishbah* Jilid 1** — PDF Jilid 1 (2:101 hlm. cetak 281; 2:102 hlm. cetak 283–284; 2:103 hlm. cetak 284–285; 2:104 hlm. cetak 285; 2:105 hlm. cetak 286), dengan judul bagian "Bersikap Buruk Menghadapi Kitab Allah" (2:101–102), "Beriman Dan Bertaqwa Lebih Baik" (2:103), "Jangan Ucapkan Rā'inā" (2:104), "Kecemburuan Ahli Kitab" (2:105). Disilang-cek dengan PDF jilid yang sama (2:101 hlm. 264–265, 2:102 hlm. 265–268).
- **Kemenag tahlili** — edisi 2019 daring, diakses via muslimkita.id (2:101–105 seluruhnya, tanpa halaman tercetak).
- **Kemenag ringkas** — edisi 2019 daring, diakses via litequran.net (2:101–105 seluruhnya, tanpa halaman tercetak). Bukan saksi independen — lihat §5.6.

Semua ringkasan di bawah memakai **kata-kata sendiri** (bukan kutipan verbatim dari teks tafsir). Uraian yang kosong — **tidak ada di rentang ini**: ketiga mufasir lengkap pada kelima ayat. **Rentang seimbang kelima berturut-turut** (setelah 2:81–85, 2:86–90, 2:91–95, 2:96–100). Terjemahan "Kemenag 2019" yang dipakai sebagai rujukan pembanding adalah teks laman quran.kemenag.go.id yang dibaca langsung sesi ini (§3).

### §5.1 — QS 2:101 — rasul yang membenarkan, Kitab dilempar ke belakang

**Hamka** — Mengaitkan ayat ini dengan ayat-ayat sebelumnya: Bani Israil terbiasa mengingkari janji; setiap kali datang nabi dengan ajaran yang tidak cocok dengan hawa nafsu mereka, mereka menolaknya. Frasa "segolongan dari orang-orang yang diberi Kitab" menegaskan pelakunya bukan seluruh Bani Israil, melainkan sebagian pemimpin dan ulamanya. Menjelaskan *nabadha* sebagai tindakan membuang secara sengaja — seperti membuang barang yang dianggap tidak berguna. Kitab yang dilempar itu adalah Taurat yang menjadi pedoman mereka sendiri; tindakan itu lahir dari sikap fanatik dan iri dengki terhadap kerasulan Muhammad. Judul: "Kitab Yang Dicampakkan" (judul pemindaian archive.org; transkripsi tanwir.id "Tidak Peduli Kepada Janji" — lihat §5.7).

**Quraish Shihab** — Judul "Bersikap Buruk Menghadapi Kitab Allah" (2:101–102). Membaca *jāʾahum rasūlun* sebagai "datang kepada mereka seorang rasul" — sosok itu Muhammad. *Muṣaddiqan limā maʿahum* berarti rasul itu membenarkan Taurat yang mereka bawa — bukan Taurat yang sudah diubah-ubah. Kata "segolongan" menunjukkan sikap itu bukan sikap seluruh Yahudi; yang melempar adalah kalangan yang sengaja. *Warāʾa ẓuhūrihim* dijelaskan sebagai isyarat membuang sesuatu ke belakang punggung — tidak lagi dibaca, tidak dijadikan pedoman, tidak diperhatikan. *Ka-annahum lā yaʿlamūn* — seolah-olah mereka tidak tahu, padahal mereka tahu: ayat ini menutup rangkaian celaan terhadap sikap mereka.

**Kemenag tahlili** — Membaca *rasūl* sebagai Nabi Muhammad. Menjelaskan bahwa Muhammad datang membawa ajaran yang membenarkan Taurat yang ada pada mereka, tetapi segolongan dari mereka membuang Kitab Allah di belakang punggung mereka, yakni membuang Taurat — karena ajaran Taurat yang murni sebenarnya menuntut mereka beriman kepada Muhammad. "Seolah-olah mereka tidak tahu" menegaskan sikap mereka yang berpura-pura tidak mengetahui kebenaran itu.

**Kemenag ringkas** — Membaca *rasūl* sebagai Nabi Muhammad, membenarkan kitab yang ada pada mereka. Segolongan dari mereka melemparkan Kitab Allah ke belakang punggung mereka seakan-akan tidak mengetahui. Tidak ada tambahan materi di luar isi yang sudah ada pada Al-Mishbah; isinya sejajar dengan uraian Al-Mishbah.

**Perbandingan:** Ketiga mufasir sepakat: rasul itu Muhammad; kitab yang dilempar adalah Taurat; *nabadha* adalah tindakan membuang secara sengaja; "segolongan" berarti sebagian, bukan seluruh Bani Israil. Perbedaan kecil: Hamka menekankan motif iri dan fanatisme; Quraish Shihab menekankan isyarat *warāʾa ẓuhūrihim* sebagai pembuangan yang tidak lagi dibaca dan dijadikan pedoman; tahlili menekankan bahwa Taurat yang murni menuntut beriman kepada Muhammad. **Pluralitas sensitif:** arti "Kitab Allah" — Hamka **tegas: al-Quran** ("Kitab Allah yang mereka campakkan adalah al-Quran"); tahlili: **Taurat**; Al-Mishbah: **menyajikan keduanya** — al-Quran (pendapat pertama) dan Taurat (menurut az-Zamakhsyari) — dan keduanya ia sebutkan sebagai pendapat yang ada. Lihat §5.6.

### §5.2 — QS 2:102 — Sulaiman, sihir, Harut dan Marut (ayat terpanjang, 74 token)

**Hamka** — Di bawah judul "Sihir Dan Perkara Yang Diturunkan Kepada Harut Dan Marut" (pemindaian archive.org) / "Tentang Sihir Dan Perkara Yang Diturunkan Kepada Harut Dan Marut" (tanwir.id). Membuka dengan alasan ayat ini turun: orang-orang Yahudi menuduh Sulaiman mengamalkan sihir, dan ayat ini membantah tuduhan itu — Sulaiman tidak kafir, tetapi setan-setan itulah yang kafir. Menjelaskan sihir sebagai tipu daya yang tampak nyata tetapi tidak nyata hakikatnya; belajar sihir tidak ada maksud baik di dalamnya, karena sihir pada dasarnya alat untuk mencelakakan. Harut dan Marut: **dua manusia saleh yang disebut malaikat karena kesalehannya** — bukan dua malaikat yang jatuh; riwayat Zuhrah yang turun ke bumi dan berzina ditolak keras sebagai Israiliyat dari Ka'ab al-Ahbar yang tidak dapat diterima. Keduanya mengajarkan sihir hanya sebagai ujian, dengan peringatan "kami hanyalah cobaan, maka janganlah kafir". Kemampuan sihir memisahkan suami-istri hanya terjadi dengan izin Allah — tidak ada kekuatan selain Allah yang dapat mencelakakan. Ayat ditutup dengan peringatan: siapa yang membeli sihir tidak mendapat bagian di akhirat; menjual diri demi sihir adalah seburuk-buruk perbuatan. Hamka juga memuat perdebatan soal sifat sihir: sihir tidak mempunyai hakikat, melainkan bayangan — manusia yang lemah imannya mudah terpedaya.

**Quraish Shihab** — Di bawah judul "Bersikap Buruk Menghadapi Kitab Allah" (2:101–102). Membuka dengan tuduhan Yahudi bahwa Sulaiman menguasai jin dan sihir; ayat membantah: Sulaiman tidak kafir, yang kafir adalah setan-setan. Sihir dijelaskan dari akar *saḥar*: sesuatu yang tampak samar dan menipu pandangan — "terbayang tak nyata". Mengutip Sayyid Quthb: sihir dapat berupa telepati dan hipnotisme, dan membedakan Black Magic (sihir hitam yang bertujuan jahat) dari White Magic (sihir putih yang dikatakan bertujuan baik) — tetapi keduanya tetap sihir. Harut dan Marut: Al-Mishbah **terbuka pada dua kemungkinan** — malaikat dari cahaya, atau dua manusia saleh — dan kisah "unek-unek kedua" (dua malaikat yang mengadukan kezaliman manusia lalu turun ke bumi) ia baca secara simbolik, bukan peristiwa literal. Keduanya mengajarkan sihir hanya sesudah memperingatkan bahwa itu cobaan. Sihir memisahkan suami-istri hanya dengan izin Allah; di balik itu ada hikmah: manusia diuji apakah ia berpaling kepada sihir atau tetap bertawakal. Ayat ditutup dengan peringatan: siapa yang membeli sihir tidak mendapat bagian di akhirat.

**Kemenag tahlili** — Membuka dengan tuduhan Yahudi terhadap Sulaiman; ayat membantah: Sulaiman tidak kafir, yang kafir adalah setan-setan. Sihir dijelaskan sebagai sulapan yang menipu pandangan mata — bukan hakikat yang nyata; Allah tidak menerangkan hakikat sihir secara terinci. Harut dan Marut: **dua orang yang berpura-pura saleh dan menipu** — menurut al-Qasimi, keduanya adalah dua orang yang mengaku malaikat, bukan malaikat yang sebenarnya; plus ringkasan Yusuf Ali yang isinya sendiri saling berbeda (lihat §5.6). Keduanya mengajarkan sihir sesudah memperingatkan bahwa itu cobaan. Sihir memisahkan suami-istri hanya dengan izin Allah. Ayat ditutup dengan peringatan: siapa yang membeli sihir tidak mendapat bagian di akhirat; menjual diri demi sihir adalah seburuk-buruk perbuatan.

**Kemenag ringkas** — Membuka dengan tuduhan Yahudi terhadap Sulaiman; ayat membantah: Sulaiman tidak kafir, yang kafir adalah setan-setan. Memuat materi yang **tidak ada pada Al-Mishbah yang dibaca sesi ini**: dialog pendeta Yahudi (dua tambahan) — lihat §5.6. Sihir dijelaskan sebagai sesuatu yang menipu; Harut dan Marut mengajarkan sihir hanya sesudah memperingatkan bahwa itu cobaan; sihir memisahkan suami-istri hanya dengan izin Allah; siapa yang membeli sihir tidak mendapat bagian di akhirat.

**Perbandingan:** Ketiga mufasir sepakat: ayat membantah tuduhan sihir terhadap Sulaiman; yang kafir adalah setan-setan; sihir itu tipuan yang tampak nyata tetapi tidak nyata hakikatnya; Harut-Marut mengajarkan hanya sesudah memperingatkan "kami hanyalah cobaan"; sihir hanya mencelakakan dengan izin Allah; siapa membeli sihir tidak mendapat bagian di akhirat. **Pluralitas sensitif — hakikat sihir:** Hamka (belajar sihir tak ada maksud baik; sihir tidak mempunyai hakikat, hanya bayangan); Al-Mishbah (terbayang tak nyata, dari *saḥar*; Sayyid Quthb soal telepati/hipnotisme; Black/White Magic); tahlili (sulapan menipu pandangan mata; Allah tidak menerangkan hakikat sihir secara terinci). **Pluralitas sensitif — Harut-Marut:** empat posisi (Hamka: dua manusia saleh yang disebut malaikat, menolak keras riwayat Zuhrah sebagai Israiliyat Ka'ab al-Ahbar; Al-Mishbah: terbuka — malaikat dari cahaya atau dua manusia saleh, kisah "unek-unek kedua" dibaca simbolik; tahlili: dua orang yang berpura-pura saleh dan menipu, al-Qasimi — plus ringkasan Yusuf Ali yang isinya sendiri saling berbeda; qiraat *malakaini* vs *malikaini*). Lihat §5.6 dan §6. **Tahlili mengutip ayat lain:** 2:102 dikaitkan dengan 2:96 (kehidupan dunia), 20:69 (sihir tidak akan menang), dan 113:4 (perlindungan dari sihir).

### §5.3 — QS 2:103 — seandainya mereka beriman dan bertakwa

**Hamka** — Ayat ini adalah penutup rangkaian celaan: seandainya mereka beriman dan bertakwa, pahala dari Allah lebih baik daripada sihir dan dunia yang mereka kejar. Menjelaskan *mathūbah* sebagai balasan yang Allah janjikan bagi orang yang beriman — lebih baik daripada segala yang mereka dapatkan dari sihir. Ayat ini menegaskan: jalan yang mereka pilih (sihir) tidak ada bandingannya dengan jalan iman dan takwa.

**Quraish Shihab** — Judul "Beriman Dan Bertaqwa Lebih Baik" (2:103). Menjelaskan bahwa ayat ini adalah penutup rangkaian: seandainya mereka beriman dan bertakwa, pahala dari Allah lebih baik daripada apa yang mereka peroleh dari sihir. *Mathūbah* adalah balasan yang Allah janjikan — lebih baik dari segala yang mereka kejar. Ayat ini menegaskan bahwa jalan iman dan takwa adalah jalan yang lebih baik, dan sihir tidak ada bandingannya.

**Kemenag tahlili** — Seandainya mereka beriman dan bertakwa, pahala dari Allah lebih baik daripada sihir dan dunia yang mereka kejar. Menjelaskan bahwa *mathūbah* adalah balasan yang Allah janjikan bagi orang yang beriman — lebih baik dari segala yang mereka dapatkan dari sihir. Ayat ini menegaskan: jalan iman dan takwa adalah jalan yang lebih baik.

**Kemenag ringkas** — Seandainya mereka beriman dan bertakwa, pahala dari Allah lebih baik daripada sihir dan dunia yang mereka kejar. Isinya satu kalimat yang sama dengan penutup ringkas 2:102 (isi 2:103 dimuat dua kali — lihat §5.6).

**Perbandingan:** Ketiga mufasir sepakat dan hampir identik: ayat ini penutup rangkaian; seandainya beriman dan bertakwa, pahala dari Allah lebih baik; *mathūbah* adalah balasan yang Allah janjikan. Tidak ada perbedaan tafsir yang berarti pada ayat ini.

### §5.4 — QS 2:104 — jangan katakan *rāʿinā*, katakanlah *unẓurnā*

**Hamka** — Di bawah judul "Sopan Santun Dengan Rasulullah S.A.W." (pemindaian archive.org) / "Sopan Santun Terhadap Rasulullah" (tanwir.id). Menjelaskan bahwa ayat ini "berhenti sejenak untuk menasihati kaum muslimin" — setelah bantahan panjang atas Bani Israil, ayat ini beralih kepada kaum mukmin sendiri. *Rāʿinā* dilarang karena orang-orang Yahudi memelintir maknanya menjadi ejekan ("bodoh kami" / *ruʿūnah*), sehingga kaum mukmin diperintah menggantinya dengan *unẓurnā* yang tidak dapat dipelintir. Menjelaskan *wasmaʿū* sebagai perintah mendengarkan dengan sungguh-sungguh — bukan sekadar mendengar. Ayat ditutup dengan ancaman: orang-orang kafir akan mendapat azab yang pedih.

**Quraish Shihab** — Judul "Jangan Ucapkan Rā'inā" (2:104). Menjelaskan latar: orang-orang Yahudi mengucapkan *rāʿinā* kepada Nabi dengan memelintirnya menjadi *ruʿūnah* (kebodohan) — ejekan yang terselubung. Kaum mukmin diperintah menggantinya dengan *unẓurnā* yang maknanya sama ("perhatikanlah kami") tetapi tidak dapat dipelintir. *Wasmaʿū* adalah perintah mendengarkan dengan sungguh-sungguh. Ayat ditutup dengan ancaman: orang-orang kafir akan mendapat azab yang pedih.

**Kemenag tahlili** — Menjelaskan latar: orang-orang Yahudi mengucapkan *rāʿinā* dengan memelintirnya menjadi *ruʿūnah* — ejekan terhadap Nabi. Kaum mukmin diperintah menggantinya dengan *unẓurnā*. Menjelaskan *wasmaʿū* sebagai perintah mendengarkan dengan sungguh-sungguh. Ayat ditutup dengan ancaman: orang-orang kafir akan mendapat azab yang pedih.

**Kemenag ringkas** — Menjelaskan latar: orang-orang Yahudi mengucapkan *rāʿinā* dengan memelintirnya menjadi *ruʿūnah*. Kaum mukmin diperintah menggantinya dengan *unẓurnā*. **Memuat materi *raʿūnah* yang sejajar tahlili, bukan Al-Mishbah** — lihat §5.6. Ayat ditutup dengan ancaman: orang-orang kafir akan mendapat azab yang pedih.

**Perbandingan:** Ketiga mufasir sepakat: latar larangan adalah pelintiran Yahudi atas *rāʿinā* menjadi *ruʿūnah*; penggantinya *unẓurnā*; *wasmaʿū* adalah perintah mendengarkan dengan sungguh-sungguh; penutup adalah ancaman azab pedih bagi orang-orang kafir. Perbedaan kecil: Hamka menekankan peralihan perikop ("berhenti sejenak untuk menasihati kaum muslimin"); Quraish Shihab menekankan bahwa *unẓurnā* maknanya sama tetapi tidak dapat dipelintir. **Catatan kaki Kemenag 2019 no. 33** menempel pada *rāʿinā*/*ruʿūnah* (lihat §3.2).

### §5.5 — QS 2:105 — Ahli Kitab dan musyrik tidak menginginkan kebaikan turun kepadamu

**Hamka** — Menjelaskan bahwa ayat ini melanjutkan tema kedengkian: orang-orang kafir dari Ahli Kitab dan orang-orang musyrik tidak menginginkan kebaikan apa pun turun kepada kaum mukmin — termasuk wahyu dan kenabian. Menjelaskan *khayr* sebagai segala kebaikan, termasuk wahyu. Allah memilih dengan rahmat-Nya siapa yang Dia kehendaki — kenabian adalah karunia Allah yang tidak dapat dipaksakan oleh siapa pun. Ayat ditutup dengan penegasan: Allah pemilik karunia yang besar.

**Quraish Shihab** — Judul "Kecemburuan Ahli Kitab" (2:105). Menjelaskan bahwa ayat ini melanjutkan tema kedengkian: Ahli Kitab dan musyrik tidak menginginkan kebaikan turun kepada kaum mukmin — karena mereka iri terhadap kenabian Muhammad. *Khayr* adalah segala kebaikan, termasuk wahyu. Allah mengkhususkan rahmat-Nya kepada siapa yang Dia kehendaki — kenabian adalah karunia Allah. Ayat ditutup dengan penegasan: Allah pemilik karunia yang besar.

**Kemenag tahlili** — Menjelaskan bahwa Ahli Kitab dan musyrik tidak menginginkan kebaikan turun kepada kaum mukmin — karena mereka iri terhadap kenabian Muhammad. *Khayr* adalah segala kebaikan, termasuk wahyu. Allah mengkhususkan rahmat-Nya kepada siapa yang Dia kehendaki — kenabian adalah karunia Allah yang tidak dapat dipaksakan. Ayat ditutup dengan penegasan: Allah pemilik karunia yang besar.

**Kemenag ringkas** — Ahli Kitab dan musyrik tidak menginginkan kebaikan turun kepada kaum mukmin. Allah mengkhususkan rahmat-Nya kepada siapa yang Dia kehendaki. Allah pemilik karunia yang besar. Isinya sejajar dengan uraian Al-Mishbah — paling dekat ke verbatim pada ayat ini (lihat §5.6).

**Perbandingan:** Ketiga mufasir sepakat: ayat melanjutkan tema kedengkian; Ahli Kitab dan musyrik tidak menginginkan kebaikan turun kepada kaum mukmin; *khayr* mencakup wahyu; kenabian adalah karunia Allah yang tidak dapat dipaksakan; penutup menegaskan Allah pemilik karunia yang besar. Tidak ada perbedaan tafsir yang berarti pada ayat ini.

### §5.6 — Pluralitas dan keturunan teks

**Pluralitas yang harus ditampilkan berdampingan (jangan diratakan):**

1. **"Kitab Allah" 2:101** — Hamka = al-Quran (tegas); tahlili = Taurat; Al-Mishbah = menyajikan keduanya (al-Quran; Taurat menurut az-Zamakhsyari).
2. **Hakikat sihir 2:102** — Hamka (belajar sihir tak ada maksud baik; sihir tidak mempunyai hakikat, hanya bayangan); Al-Mishbah (terbayang tak nyata, dari *saḥar*; Sayyid Quthb soal telepati/hipnotisme; Black/White Magic); tahlili (sulapan menipu pandangan mata; Allah tidak menerangkan hakikat sihir secara terinci).
3. **Harut-Marut 2:102** — empat posisi: Hamka (dua manusia saleh yang disebut malaikat, menolak keras riwayat Zuhrah sebagai Israiliyat Ka'ab al-Ahbar); Al-Mishbah (terbuka — malaikat dari cahaya atau dua manusia saleh, kisah "unek-unek kedua" dibaca simbolik); tahlili (dua orang yang berpura-pura saleh dan menipu, al-Qasimi — plus ringkasan Yusuf Ali yang isinya sendiri saling berbeda); qiraat *malakaini* vs *malikaini* (§6).
4. **Peralihan perikop 2:104** — Hamka dan Al-Mishbah sama-sama menandai ayat ini sebagai peralihan dari bantahan atas Bani Israil kepada nasihat bagi kaum mukmin sendiri.

**Kemenag ringkas — turunan Al-Mishbah kelima kalinya, tetapi polanya lebih bercampur di rentang ini:**

- **2:101 dan 2:105: paling dekat ke verbatim** — isi ringkas sejajar dengan uraian Al-Mishbah; tidak ada tambahan materi di luar Al-Mishbah.
- **2:102: ringkas memuat materi yang tidak ada pada Al-Mishbah yang dibaca sesi ini** — dialog pendeta Yahudi (dua tambahan): (a) pendeta Yahudi berkata kepada Nabi bahwa Sulaiman adalah tukang sihir; (b) pendeta Yahudi berkata bahwa Sulaiman menguasai jin. Kedua tambahan ini tidak ditemukan pada uraian Al-Mishbah 2:102 yang dibaca sesi ini (PDF Jilid 1, hlm. cetak 283–284). Kemungkinan: ringkas menyadur dari bagian Al-Mishbah yang lain, atau dari sumber lain; belum dapat diputuskan (D-41).
- **2:103: ringkas satu kalimat yang sama dengan penutup ringkas 2:102** — isi 2:103 dimuat dua kali (sekali sebagai penutup 2:102, sekali sebagai uraian 2:103). Pola ini menunjukkan ringkas disusun dari potongan-potongan yang tidak selalu dipisah rapi per ayat.
- **2:104: ringkas memuat materi *raʿūnah* yang sejajar tahlili, bukan Al-Mishbah** — uraian *raʿūnah* pada ringkas 2:104 lebih dekat kepada tahlili daripada kepada Al-Mishbah yang dibaca sesi ini.

Kesimpulan: **Kemenag ringkas tetap terbukti turunan Al-Mishbah** (pola verbatim pada 2:101 dan 2:105, dan struktur kalimat yang sama pada 2:102–104), **tetapi bukan turunan murni** — ada materi yang berasal dari tahlili (2:104) dan materi yang sumbernya belum teridentifikasi (dialog pendeta Yahudi 2:102). Ringkas **bukan saksi independen** — jangan tampilkan sebagai suara keempat yang independen. D-40.

**Asbabun nuzul — tidak ada yang tervalidasi.** Riwayat yang beredar hanya latar DRAF dari kompilasi daring: As-Suddi (2:101, 2:104) dan Syahr bin Hausyab (2:102–103). **Jangan tampilkan sebagai asbabun nuzul tervalidasi** — hanya sebagai latar DRAF dari kompilasi daring (D-42). Lihat §7.

### §5.7 — Saksi dan halaman (untuk audit)

| Ayat | Hamka (archive.org) | Hamka (tanwir.id) | Al-Mishbah (PDF Jilid 1) | Tahlili (muslimkita.id) | Ringkas (litequran.net) |
|---|---|---|---|---|---|
| 2:101 | hlm. 251 | hlm. 258 | hlm. cetak 281 | dibaca | dibaca |
| 2:102 | hlm. 251–256 | hlm. 258–261 | hlm. cetak 283–284 | dibaca | dibaca |
| 2:103 | hlm. 256–257 | hlm. 261 | hlm. cetak 284–285 | dibaca | dibaca |
| 2:104 | hlm. 257–258 | hlm. 261–262 | hlm. cetak 285 | dibaca | dibaca |
| 2:105 | hlm. 259–260 | hlm. 262 | hlm. cetak 286 | dibaca | dibaca |

**Judul bagian yang berbeda antara saksi Hamka:** pemindaian archive.org memberi judul "Kitab Yang Dicampakkan" (2:101), "Sihir Dan Perkara Yang Diturunkan Kepada Harut Dan Marut" (2:102), "Sopan Santun Dengan Rasulullah S.A.W." (2:104); transkripsi tanwir.id memberi judul "Tidak Peduli Kepada Janji" (2:101), "Tentang Sihir Dan Perkara Yang Diturunkan Kepada Harut Dan Marut" (2:102), "Sopan Santun Terhadap Rasulullah" (2:104). Perbedaan judul antar saksi dicatat apa adanya — belum diputuskan judul mana yang sesuai cetakan (D-43). **Nomor halaman Hamka dan Al-Mishbah DRAF** sampai dicek terhadap cetakan (standar §3) — halaman di atas adalah halaman pemindaian/PDF, bukan halaman cetak yang terverifikasi.

## §6 — Qiraat

**Seluruhnya DRAF.** Tidak ada tabel varian qiraat dari ingatan atau agregator (standar §3).

- **Lokus *al-malakayni* vs *al-malikayni* (2:102:20):** teks Tanzil Hafs yang dipakai dossier ini membaca *al-malakayni* (dua malaikat) — *al-malakayn* dengan fathah pada mīm dan lām. Varian *al-malikayni* (dua raja) beredar dalam literatur tafsir dan disebut dalam uraian tafsir rentang ini (terutama dalam perdebatan Harut-Marut — lihat §5.2 dan §5.6 butir 3). **Status varian: DRAF** — belum ada saksi mushaf qiraat yang dibaca langsung; jangan tampilkan tabel varian. D-34.
- **Status *mā* pada *wa mā unzila* (2:102:17–18):** *mā* di sini dibaca sebagai *mā* mawṣūlah (maʿṭūf pada *mā* 2:102:2 — "dan apa yang diturunkan…") oleh mayoritas mufasir yang dibaca; ada pembacaan lain yang membaca *mā* sebagai *mā* nāfiyah ("dan tidak diturunkan…"). **Status: DRAF** — perbedaan ini memengaruhi makna ayat secara langsung (apakah sesuatu diturunkan kepada Harut-Marut atau tidak), dan belum diputuskan dari sumber qiraat primer. D-35.
- **Qiraat lain pada rentang ini:** tidak ada varian qiraat lain yang teridentifikasi dalam uraian tafsir yang dibaca sesi ini. **Seluruh qiraat selain Hafs DRAF** tanpa tabel varian (standar §3).

## §7 — Daftar DRAF gabungan (bernomor)

Semua butir di bawah ini berstatus DRAF sampai validasi manusia. Pemetaan ke berkas kerja tim: T = dossier teks & terjemahan, M = anotasi kata, F = perbandingan tafsir, V = validasi.

### §7.1 — Teks, terjemahan, dan encoding

- **D-01 — Atribusi "Edisi Penyempurnaan 2019" untuk terjemahan Bimas.** Laman Bimas yang dibaca langsung sesi ini tidak memuat kata "2019", "Penyempurnaan", atau "LPMQ" (0 kemunculan, verifikasi koordinator independen). Atribusi edisi didasarkan pada sumber lain (Quran.com resource 33 dan kesesuaian redaksi), bukan pada laman itu sendiri. [T]
- **D-02 — Isi catatan kaki Kemenag 2019 no. 32 (2:102, *fitnah*) dan no. 33 (2:104, *rāʿinā*/*ruʿūnah*).** Nomor dan lokus terverifikasi dari laman Bimas langsung; isi catatan kaki tidak termuat di HTML Bimas — isi yang dikutip di §3.2/§3.4 berasal dari cermin (afdhalilahi.com / litequran.net). [T]
- **D-03 — Catatan kaki no. 12 pada 2:29 belum dicatat di dossier 2:26–30.** (Butir lintas-dossier; lihat §9.2.)
- **D-04 — Nomor halaman Mushaf Madinah (2:101 hlm. 15; 2:102–105 hlm. 16).** Hanya dari Quran.com + AlQuranCloud; belum dicek terhadap cetakan. Nomor halaman Mushaf masih konflik antar sumber pada dossier-dossier sebelumnya. [T]
- **D-05 — Kolom waqf Bimas vs Tanzil.** Waqf berbeda pada 5/5 ayat; kolom waqf tidak boleh disalin dari satu sumber ke sumber lain; tampilkan per sumber. [T]
- **D-06 — Ortografi Bimas vs Tanzil (pemetaan dari pembacaan laman Bimas sesi ini, belum kata-per-kata penuh).** Maddah kecil U+06E4, *ūtū* tanpa nol kecil, *mā sharaw* tersambung, *rāʿinā* tanpa dagger alif, syaddah pada yā' sesudah tanwin pada *an yunazzala*, ṣilah U+0656/U+0657. [T]
- **D-07 — Terjemahan Inggris Saheeh International: ejaan "Saheeh" dan edisinya.** Perbedaan penyajian antara AlQuranCloud `en.sahih` dan Quran.com resource 20 (sisipan penjelas, macron, "Unthurna" vs "Unẓurnā") dicatat di §3.9; edisi yang dipakai belum terverifikasi dari sumber primer. [T]
- **D-08 — Transliterasi SKB 1987 Bimas.** Kolom Latin Bimas dibaca langsung sesi ini; kesesuaian penuh dengan SKB 1987 belum diaudit kata-per-kata. [T]
- **D-09 — Ejaan "Saheeh" dan edisi terjemahan Inggris.** (Digabung ke D-07; nomor ini dipertahankan agar pemetaan T/M/F/V tidak bergeser.)
- **D-10 — Pemakaian Quran.com API resource 33 sebagai saksi terjemahan 2019.** Resource 33 adalah redaksi ketiga, bukan 2019 dan bukan redaksi lama — jangan pakai sebagai saksi 2019. Berlaku untuk dossier 2:26–30 dan 2:31–35 (lihat §9.2). [T, V]

### §7.2 — Anotasi kata dan morfologi

- **D-11 — Akar a-l-h (*Allāh*, 6 kemunculan): DRAF karena akar diperdebatkan.** [M]
- **D-12 — Akar sh-ṭ-n (*shayāṭīn*, 2:102:4, 12): DRAF karena akar diperdebatkan.** [M]
- **D-13 — Akar n-w-s (*an-nās*, 2:102:15): DRAF karena akar diperdebatkan (alternatif ʾ-n-s) dan halaman gagal (429).** [M]
- **D-14 — Akar ʾ-kh-r (*al-ākhirah*, 2:102:64): DRAF warisan standar.** [M]
- **D-15 — Akar b-ʾ-s (*biʾsa*, 2:102:67): DRAF karena halaman terbuka tanpa isi (crawl kosong).** [M]
- **D-16 — Akar w-q-y (*ittaqā*, 2:103:4): DRAF karena halaman gagal (429).** [M]
- **D-17 — Akar th-w-b (*mathūbah*, 2:103:5): DRAF karena halaman gagal (429).** [M]
- **D-18 — Akar dh-w-y (*dhū*, 2:105:23): DRAF karena halaman QAC terbuka tetapi tidak menyatakan akar; dh-w-y hanya dugaan kamus.** [M]
- **D-19 — Token DRAF tingkat token (20 token):** 2:101:6, 17; 2:102:4, 12, 13, 14, 15, 18, 20, 29, 51, 64, 67; 2:103:3, 4, 5, 8; 2:105:17, 22, 23. [M]
- **D-20 — Klasifikasi nama diri Babil (2:102:21) dan Harut (2:102:22) diambil dari halaman wordbyword** karena halaman morfologinya gagal (429). [M]
- **D-21 — Klasifikasi ẓarf tingkat standar menunggu keputusan manusia.** Bukti per lokus pada rentang ini: *walammā* (T, tanpa akar), *maʿahum* (LOC, tanpa akar), *warāʾa* (LOC, berakar w-r-y), *bayna* (LOC, berakar b-y-n), *ʿindi* (N, berakar ʿ-n-d). [M, V]
- **D-22 — Morfologi 17 lokus gagal (429) tidak diulang:** 2:102:12–22 (11 lokus) dan 2:103:1–6 (6 lokus). Verifikasi ulang sebelum publikasi. [M]
- **D-23 — Morfologi 2 lokus terbuka tanpa isi (crawl kosong):** 2:102:29 (*yaqūlā*), 2:102:67 (*walabiʾsa*). [M]
- **D-24 — Bayna.co dan Quran.com API v4 belum dicek tim anotasi sesi ini** (Bayna.co 404 pada 2:101 dan 2:102). [M]
- **D-25 — Akar s-ḥ-r (*as-siḥr*, 2:102:16): TERVALIDASI dengan saksi tim validasi, tetapi tim anotasi gagal membukanya (429) pada sesi yang sama — verifikasi ulang sebelum publikasi.** [M, V]
- **D-26 — Lokus 2:103:1–6 (termasuk *āmanū*, *ittaqaw*, *mathūbah*) DRAF tingkat token karena halaman gagal (429).** [M]
- **D-27 — Halaman morfologi *yaqūlā* (2:102:29) dan *walabiʾsa* (2:102:67) terbuka tanpa isi — crawl kosong, bukan bukti negatif.** [M]
- **D-28 — *Dhū* (2:105:23): QAC tanpa akar; dh-w-y hanya dugaan kamus.** [M]
- **D-29 — *Shayāṭīn* (2:102:4): QAC menyatakan akar sh-ṭ-n dan melabel kata itu PN — status DRAF mengikuti standar, bukan nama diri.** [M]
- **D-30 — Bayna.co dan Quran.com API v4 belum dicek tim anotasi sesi ini.** [M]
- **D-31 — Klasifikasi Babil/Harut dari halaman wordbyword (halaman morfologi gagal 429).** [M]
- **D-32 — *Walammā* (2:101:1) dan *maʿahum* (2:101:9) tanpa akar menurut halaman morfologi QAC — preseden fungsi.** [M]
- **D-33 — *Rāʿinā* (2:104:6) dan *unẓurnā* (2:104:8): akar TERVALIDASI (r-ʿ-y, n-ẓ-r); makna *ruʿūnah* sebagai ejekan berasal dari tafsir, bukan dari morfologi.** [M, F]

### §7.3 — Perbandingan tafsir

- **D-34 — Qiraat *al-malakayni* vs *al-malikayni* (2:102:20): DRAF.** Belum ada saksi mushaf qiraat yang dibaca langsung; jangan tampilkan tabel varian. [F]
- **D-35 — Status *mā* pada *wa mā unzila* (2:102:17–18): DRAF.** Perbedaan *mā* mawṣūlah vs *mā* nāfiyah memengaruhi makna ayat secara langsung. [F]
- **D-36 — Nomor halaman Hamka dan Al-Mishbah DRAF** sampai dicek terhadap cetakan — halaman di §5.7 adalah halaman pemindaian/PDF, bukan halaman cetak yang terverifikasi. [F]
- **D-37 — Judul bagian Hamka berbeda antara saksi archive.org dan tanwir.id** (2:101, 2:102, 2:104) — belum diputuskan judul mana yang sesuai cetakan. [F]
- **D-38 — Asbabun nuzul tidak ada yang tervalidasi.** Riwayat As-Suddi (2:101, 2:104) dan Syahr bin Hausyab (2:102–103) hanya latar DRAF dari kompilasi daring. [F]
- **D-39 — Pluralitas "Kitab Allah" 2:101 (al-Quran vs Taurat vs keduanya) harus ditampilkan berdampingan, jangan diratakan.** [F]
- **D-40 — Kemenag ringkas bukan saksi independen; turunan Al-Mishbah kelima kalinya, tetapi polanya lebih bercampur di rentang ini** (dialog pendeta Yahudi 2:102, pengulangan isi 2:103, materi *raʿūnah* sejajar tahlili 2:104). [F, V]
- **D-41 — Sumber dialog pendeta Yahudi pada ringkas 2:102 belum teridentifikasi** — tidak ada pada Al-Mishbah yang dibaca sesi ini. [F]
- **D-42 — Asbabun nuzul hanya latar DRAF dari kompilasi daring.** [F]
- **D-43 — Judul bagian Hamka berbeda antar saksi — belum diputuskan.** [F]
- **D-44 — Jangan salin tatweel Quran.com ke kolom Arab; kolom Arab otoritatif tetap Tanzil.** [T, V]
- **D-45 — Jangan pakai AlQuranCloud sebagai saksi teks Arab (berbeda 5/5 ayat).** [T, V]
- **D-46 — Hubungan penanda catatan kaki resource 33 dengan catatan kaki Bimas no. 32/33 belum dapat diputuskan** (semua endpoint footnotes Quran.com 404). [T, V]
- **D-47 — Isi catatan kaki Bimas no. 32/33 dari cermin — DRAF (lihat D-02).** [T]
- **D-48 — Ortografi Bimas vs Tanzil belum diaudit kata-per-kata penuh (lihat D-06).** [T]

## §8 — Berkas kerja

| Berkas | Isi | Ukuran |
|---|---|---|
| `dossier-teks-terjemahan-qs-2-101-105.md` | Teks Arab Tanzil, terjemahan Bimas 2019 (bacaan langsung), transliterasi SKB 1987, terjemahan Inggris Saheeh International, redaksi lama, resource 33, encoding, waqf, rukuk | 268 baris |
| `anotasi-al-baqarah-2-101-105.md` | Tabel token 145 baris, tabel akar 54 baris, catatan ẓarf, akar sensitif | 534 baris |
| `tafsir-al-baqarah-2-101-105.md` | Perbandingan tafsir per ayat, pluralitas, asbabun nuzul, saksi dan halaman | 1.842 baris |
| `validasi-al-baqarah-2-101-105.md` | Verifikasi independen teks, token, waqf, rukuk, redaksi, morfologi (uji petik), konflik antar-tim | 726 baris |

Semua berkas kerja berada di folder yang sama dengan dossier ini: `workspace/goals/qur-an-corpus-lab/hidden_files/`.

**Pemetaan nomor lokal ke nomor DRAF gabungan (§7):** T-01 s.d. T-14 (berkas teks & terjemahan) → D-01 s.d. D-10, D-44 s.d. D-48 (sebagian nomor D-09 dipertahankan sebagai penanda agar pemetaan tidak bergeser — lihat §7.1); M-01 s.d. M-17 (berkas anotasi) → D-11 s.d. D-33; F-01 s.d. F-32 (berkas tafsir) → D-34 s.d. D-43 (sebagian butir F digabung karena tumpang tindih: F-01/F-02 → D-34/D-35; F-03/F-04 → D-36; F-05/F-06 → D-37/D-43; F-07/F-08 → D-38/D-42; F-09 → D-39; F-10/F-11 → D-40/D-41); V-01 s.d. V-24 (berkas validasi) → tersebar di D-01, D-10, D-21, D-25, D-44 s.d. D-46 (butir V yang mengonfirmasi temuan tim lain tidak mendapat nomor DRAF sendiri — lihat §9.1).

## §9 — Rekonsiliasi

### §9.1 — Konflik yang diputuskan (verifikasi independen koordinator, 2026-11-30)

**1. Bimas: timeout tim teks vs dibaca langsung tim validasi — DIPUTUSKAN: Bimas berhasil dibaca langsung; timeout tim teks bersifat sementara.**
Tim teks melaporkan fetch `quran.kemenag.go.id/surah/2` timeout dan memakai cermin afdhalilahi.com; tim validasi melaporkan Bimas dibaca langsung via curl (HTTP 200, 1.081.605 byte). Koordinator memverifikasi sendiri sesi ini: curl HTTP 200, 1.081.605 byte, 0 kemunculan "2019"/"Penyempurnaan"/"LPMQ", tombol "Catatan Kaki #32" dan "#33" ada di HTML. Terjemahan/transliterasi/waqf Bimas di dossier ini adalah bacaan langsung; yang tetap DRAF adalah atribusi "Edisi Penyempurnaan 2019" (D-01) dan isi catatan kaki (D-02). Waqf Bimas yang dipakai di §3.8 adalah versi bacaan langsung (tim teks via cermin dan tim validasi via langsung sepakat substansinya — 5/5 berbeda).

**2. AlQuranCloud dan rukuk: tim teks vs tim validasi — DIPUTUSKAN: tim teks benar; klaim tim validasi keliru.**
Tim teks menyatakan AlQuranCloud mengonfirmasi rukuk 13→14; tim validasi menyatakan API AlQuranCloud tidak memuat data rukuk. Koordinator memverifikasi sendiri sesi ini: `api.alquran.cloud/v1/ayah/2:103` mengembalikan `ruku: 13`, `2:104` mengembalikan `ruku: 14`. Batas rukuk 13/14 bersandar pada tiga saksi (Bimas 'ain kecil U+08D6, Quran.com `ruku_number`, AlQuranCloud `ruku`).

**3. Akar s-ḥ-r (2:102:16): tim anotasi vs tim validasi — DIPUTUSKAN koordinator: s-ḥ-r TERVALIDASI tingkat akar dengan saksi tim validasi.**
Tim anotasi gagal membuka halaman (429) → DRAF, belum terverifikasi; tim validasi membuka halaman (HTTP 200) dan QAC menyatakan s-ḥ-r → TERVALIDASI (uji petik). Koordinator memutuskan: kegagalan 429 tim anotasi bersifat tergantung sesi; saksi tim validasi (halaman dibuka, HTTP 200, QAC menyatakan akar) cukup untuk status TERVALIDASI tingkat akar. Akibatnya jumlah akar menjadi 46 TERVALIDASI / 8 DRAF (bukan 45/9) dan token berkonten 65 TERVALIDASI / 20 DRAF (bukan 64/21); token DRAF: 2:101:6, 17; 2:102:4, 12, 13, 14, 15, 18, 20, 29, 51, 64, 67; 2:103:3, 4, 5, 8; 2:105:17, 22, 23. **Verifikasi ulang sebelum publikasi** (D-25) — karena tim anotasi gagal membukanya pada sesi yang sama, dan lokus ini adalah lokus sihir yang paling sensitif pada rentang ini.

**4. Waqf Bimas: tim teks (cermin) vs tim validasi (langsung) — sepakat substansinya (5/5 berbeda); dipakai versi bacaan langsung.** Lihat butir 1.

**5. Isi catatan kaki no. 32/33: nomor dan lokus dari Bimas langsung; isi hanya dari cermin (afdhalilahi/litequran) → DRAF (D-02/D-47).**

**6. Hitungan token: tim teks (QAC 145) vs tim validasi (Quran.com 145 kata + 5 penanda `end`) — sepakat setelah koreksi konvensi.** Quran.com `words` mentah = 150 (termasuk 5 penanda `end`); setelah penanda dikeluarkan = 145, sama dengan QAC. Tidak ada selisih segmentasi.

**7. Halaman Mushaf: tim teks (Quran.com + AlQuranCloud, 2:101 hlm. 15; 2:102–105 hlm. 16) vs tim validasi (sama) — sepakat; status DRAF (D-04).**

**8. Klasifikasi ẓarf: tim anotasi (per lokus) vs tim validasi (uji petik *bayna* 2:102:40 berakar b-y-n) — sepakat.** *Bayna* 2:102:40 adalah saksi ketiga untuk klasifikasi ẓarf (setelah *bayna* 2:97:14 dan *abadan* 2:95).

### §9.2 — Koreksi lintas-dossier (untuk dossier-dossier sebelumnya)

1. **Dossier 2:76–80: akar sh-r-y → TERVALIDASI.** Kini didukung dua saksi baru pada rentang ini: *ishtarā-hū* (2:102:60) dan *sharaw* (2:102:69), kedua halaman menyatakan akar *shīn rā yā*. Dossier 2:76–80 perlu diperbarui.
2. **Dossier 2:61–65: revisi klasifikasi ẓarf *ʿinda*/*fawqa* berakar.** Kini didukung saksi ketiga *bayna* 2:102:40 (berakar b-y-n) dan saksi keempat *warāʾa* 2:101:18 (berakar w-r-y). Klaim 2:61–65 "adverb lokatif tanpa akar" salah pada bukti halamannya (sudah dicatat pada dossier 2:86–90); keputusan standar klasifikasi ẓarf tetap menunggu manusia (D-21).
3. **Dossier 2:26–30: varian terjemahan 2:28–2:29 menurut bacaan langsung Bimas — masih perlu revisi.** Bacaan langsung Bimas kini terverifikasi dapat diakses (HTTP 200, 1.081.605 byte) — revisi dapat dilakukan tanpa cermin.
4. **Dossier 2:26–30: catatan kaki no. 12 pada 2:29 belum dicatat — masih terbuka (D-03).**
5. **Dossier 2:26–30 dan 2:31–35: pemakaian resource 33 sebagai saksi 2019 — masih terbuka (D-10).** Resource 33 adalah redaksi ketiga; jangan pakai sebagai saksi 2019.
6. **Catatan kaki Kemenag 2019: celah 2:68–101 kini tertutup ujungnya** — penomoran 31 (2:67) → 32 (2:102) → 33 (2:104) → 34 (2:108). Tidak ada catatan kaki pada 2:68–101 dan tidak ada pada 2:101, 2:103, 2:105.
7. **Rukuk 13 = 2:97–103 TERKONFIRMASI tiga saksi; rukuk 14 mulai 2:104.** Sesuai prediksi dossier 2:96–100.
8. **2:102 (74 token) adalah ayat terpanjang di Juz 1 sejauh ini** — melewati 2:61 (59 token) dan 2:85 (49 token).
9. **Waqf berbeda 5/5 ayat — rekor baru** (sebelumnya maks. 3/5 pada 2:96–100).
10. **Kemenag ringkas terbukti turunan Al-Mishbah kelima kalinya, tetapi polanya lebih bercampur di rentang ini** (D-40/D-41) — jangan tampilkan ringkas sebagai saksi independen.

---

*Dossier selesai disusun oleh koordinator tim riset, 2026-11-30. Berkas kerja keempat tim tersimpan di folder yang sama. Verifikasi independen teks Arab Tanzil (byte-per-byte) dilakukan sesudah penyusunan — lihat catatan verifikasi di bawah.*

## Verifikasi independen (koordinator, 2026-11-30)

Baris Arab Tanzil yang dikutip di §3.1–§3.5 diekstrak dari dossier dan dibandingkan byte-per-byte dengan berkas Tanzil v1.1 yang diunduh (`quran-uthmani.txt`, SHA-256 berkas `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` — cocok dengan standar korpus):

**Temuan verifikasi (dicatat jujur):** draf pertama dossier TIDAK lolos byte-per-byte — kelima baris Arab §3 berbeda dari Tanzil pada 88 posisi, semuanya berupa urutan syaddah/harakat yang tertukar (teks draf memakai urutan harakat-lalu-syaddah, U+064E/U+064F/U+0650 sebelum U+0651; Tanzil memakai urutan kanonik syaddah-lalu-harakat, U+0651 sebelum harakat). Panjang karakter dan hitungan token sudah sama sejak awal; perbedaannya murni urutan diakritik, tidak terlihat secara visual. Penyebab: teks draf disalin dari sumber web yang memakai urutan harakat-lalu-syaddah. **Perbaikan:** kelima baris Arab §3 dan seluruh 145 sel token Arab pada tabel §4.1–§4.5 diganti secara programatis dengan byte persis dari berkas Tanzil (bukan diketik ulang), lalu diverifikasi ulang. Hasil sesudah perbaikan:

| Ayat | Panjang (karakter) | SHA-256 (16 digit pertama) | Hasil |
|---|---|---|---|
| 2:101 | 189 | `df051323…` | cocok |
| 2:102 | 672 | `753c3e6f…` | cocok |
| 2:103 | 108 | `4825d4a0…` | cocok |
| 2:104 | 126 | `8ea8b687…` | cocok |
| 2:105 | 215 | `4ef830a1…` | cocok |

Token pisah-spasi minus penanda waqf = 22/74/12/12/25 = **145** ✓. Tatweel = 1 (2:102 *al-ākhirati*) ✓. **Verifikasi teks Arab sesudah perbaikan: LOLOS — baris §3 byte-identik 5/5 dan sel token §4 byte-identik 145/145.** Baris Arab Bimas di §3 sengaja tidak dibandingkan dengan Tanzil (sumber berbeda); kutipan Arab pendek di §3.7, §4.8, §5, dan §9 adalah ilustrasi, bukan kolom teks otoritatif, dan tidak termasuk dalam verifikasi byte-per-byte ini.
